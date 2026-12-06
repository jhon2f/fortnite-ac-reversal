# Devirtualized pseudocode — chain bdll_1803c5d05

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c5d05` |
| seed | `0xe10e0a261d5cd307` |
| insns_emulated | `3631` |
| expected_insns | `1565` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 6435 |
| stmts after lifting | 2223 |
| constant-only writes before fold | 1132 |
| constant-only writes after fold  | 1132 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b24
```

## CSE common sub-expressions

```
    t1 = (v3291 ^ v3289)
    t2 = (v3293 * v3289)
    t3 = (v3304 >> 0x3c)
    t4 = (v3313 >> 0x20)
    t5 = (v3315 >> (zext<64>(extract<7:0>(v3306)) & 0x3f))
    t6 = (v3322 ^ v3300)
    t7 = (v3339 * v3289)
    t8 = (v3352 ^ v3350)
    t9 = (v3354 * v3350)
   t10 = (v3365 >> 0x3c)
   t11 = (v3374 >> 0x20)
   t12 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t13 = (v3383 ^ v3361)
   t14 = (v3394 * v3350)
   t15 = (v3346 ^ v3401)
   t16 = (v3412 ^ v3405)
   t17 = concat(0x0, ((v3426 == 0) ? 0x1 : 0x0))
   t18 = (v3443 ^ v3441)
   t19 = (v3445 * v3441)
   t20 = (v3456 >> 0x3c)
   t21 = (v3465 >> 0x20)
   t22 = (v3467 >> (zext<64>(extract<7:0>(v3458)) & 0x3f))
   t23 = (v3474 ^ v3452)
   t24 = (v3481 * v3441)
   t25 = (v3488 ^ v3401)
   t26 = (v3499 ^ v3492)
   t27 = concat(0x0, ((v3513 == 0) ? 0x1 : 0x0))
   t28 = (v3530 ^ v3528)
   t29 = (v3545 * v3528)
   t30 = (v3556 >> 0x3c)
   t31 = (v3565 >> 0x20)
   t32 = (v3567 >> (zext<64>(extract<7:0>(v3558)) & 0x3f))
   t33 = (v3574 ^ v3552)
   t34 = (v3581 * v3528)
   t35 = (v3588 ^ v3401)
   t36 = (v3599 ^ v3592)
   t37 = concat(0x0, ((v3613 == 0) ? 0x1 : 0x0))
   t38 = (v3508 | v3421)
   t39 = (v3628 | v3608)
   t40 = concat(0x0, ((v3640 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3646)
   t42 = (v3669 ^ v3667)
   t43 = (v3671 * v3667)
   t44 = (v3682 >> 0x3c)
   t45 = (v3691 >> 0x20)
   t46 = (v3693 >> (zext<64>(extract<7:0>(v3684)) & 0x3f))
   t47 = (v3700 ^ v3678)
   t48 = (v3707 * v3667)
   t49 = (v3714 ^ v3401)
   t50 = (v3718 - v3725)
   t51 = (v3741 + v3733)
   t52 = (v3743 * v3654)
   t53 = (v3751 + v3725)
   t54 = (v3799 ^ v3797)
   t55 = (v3801 * v3797)
   t56 = (v3812 >> 0x3c)
   t57 = (v3821 >> 0x20)
   t58 = (v3823 >> (zext<64>(extract<7:0>(v3814)) & 0x3f))
   t59 = (v3830 ^ v3808)
   t60 = (v3846 ^ v3844)
   t61 = (v3848 * v3844)
   t62 = (v3859 >> 0x3c)
   t63 = (v3868 >> 0x20)
   t64 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t65 = (v3837 * v3797)
   t66 = (v3877 ^ v3855)
   t67 = (v3888 * v3844)
   t68 = (v3884 ^ v3895)
   t69 = (v3908 ^ v3906)
   t70 = (v3910 * v3906)
   t71 = (v3921 >> 0x3c)
   t72 = (v3930 >> 0x20)
   t73 = (v3932 >> (zext<64>(extract<7:0>(v3923)) & 0x3f))
   t74 = (v3946 ^ v3899)
   t75 = (v3939 ^ v3917)
   t76 = (v3955 * v3906)
   t77 = (v3962 ^ v3895)
   t78 = (v3973 ^ v3966)
   t79 = (v3975 | v3948)
   t80 = (v3991 ^ v3989)
   t81 = (v4004 * v3989)
   t82 = (v4015 >> 0x3c)
   t83 = (v4024 >> 0x20)
   t84 = (v4026 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
   t85 = (v4033 ^ v4011)
   t86 = (v4040 * v3989)
   t87 = (v4047 ^ v3895)
   t88 = (v4058 ^ v4051)
   t89 = (v4085 - v3774)
   t90 = (v4060 | v3982)
   t91 = concat(0x0, ((v4111 == 1) ? 0x1 : 0x0))
   t92 = (v4119 ^ v4117)
   t93 = (v4121 * v4117)
   t94 = (v4132 >> 0x3c)
   t95 = (v4141 >> 0x20)
   t96 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t97 = (v4150 ^ v4128)
   t98 = (v4175 * v4117)
   t99 = (v4182 ^ v3895)
  t100 = (v4204 - v3774)
  t101 = (v4222 + v4214)
  t102 = (v4492 - v4484)
  t103 = (v4683 - v3774)
  t104 = (v4733 + v4725)
  t105 = (v4484 + v4745)
  t106 = (v4774 + v4766)
  t107 = (v4899 * v4881)
  t108 = (v4905 + v4901)
  t109 = (v4928 - v4919)
  t110 = (v4938 + v4930)
  t111 = (v4964 | v4957)
  t112 = (v4940 * v4988)
  t113 = (v4980 + v5006)
  t114 = (v5022 ^ v5018)
  t115 = (v5024 * v5018)
  t116 = (v5035 >> 0x3c)
  t117 = (v5044 >> 0x20)
  t118 = (v5046 >> (zext<64>(extract<7:0>(v5037)) & 0x3f))
  t119 = (v5053 ^ v5031)
  t120 = (v5020 ^ v5067)
  t121 = (v5069 * v5067)
  t122 = (v5080 >> 0x3c)
  t123 = (v5089 >> 0x20)
  t124 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
  t125 = (v5060 * v5018)
  t126 = (v5098 ^ v5076)
  t127 = (v5109 * v5067)
  t128 = (v5116 ^ v5105)
  t129 = (v5127 ^ v5120)
  t130 = (v5136 + v5129)
  t131 = zext<?>(v5148)
  t132 = zext<?>(v5151)
  t133 = zext<?>(v5159)
  t134 = zext<?>(v5177)
  t135 = (v4915 * v2055)
  t136 = zext<?>(v5203)
  t137 = zext<?>(v5206)
  t138 = zext<?>(v5214)
  t139 = zext<?>(v5222)
  t140 = zext<?>(v5230)
  t141 = (v5138 >> 0x1f)
  t142 = zext<?>(v5245)
  t143 = zext<?>(v5248)
  t144 = zext<?>(v5256)
  t145 = zext<?>(v5259)
  t146 = concat(0x0, (((~(v5276) & ~(v5280)) == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (((~(v5293) & ~(v5297)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5301)
  t149 = zext<?>(v5312)
  t150 = zext<?>(v5320)
  t151 = zext<?>(v5329)
  t152 = zext<?>(v5338)
  t153 = (v5330 << 0x1f)
  t154 = (v5223 | v5346)
  t155 = concat(extract<63:8>(v5249), (((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5370)
  t157 = concat(extract<63:8>(v5371), ((v5377 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v5276) & ~(v5280)) == 1) ? 0x1 : 0x0) & ((v5377 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v5276) & ~(v5280)) == 1) ? 0x1 : 0x0) & ((v5377 == 1) ? 0x1 : 0x0)) | (((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v5526), (((~(v5397) & ~(v5401)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5552)
  t162 = zext<?>(v5561)
  t163 = concat(extract<63:8>(v5562), ((v5575 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((((~(v5293) & ~(v5297)) == 1) ? 0x1 : 0x0) & ((v5575 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, (((((~(v5293) & ~(v5297)) == 1) ? 0x1 : 0x0) & ((v5575 == 1) ? 0x1 : 0x0)) | (((~(v5397) & ~(v5401)) == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, ((((((~(v5276) & ~(v5280)) == 1) ? 0x1 : 0x0) & ((v5377 == 1) ? 0x1 : 0x0)) | (((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0)) - (((((~(v5293) & ~(v5297)) == 1) ? 0x1 : 0x0) & ((v5575 == 1) ? 0x1 : 0x0)) | (((~(v5397) & ~(v5401)) == 1) ? 0x1 : 0x0))))
  t167 = (v5601 & v5353)
  t168 = zext<?>(v5611)
  t169 = (v5612 << 0x3e)
  t170 = (v5603 | v5614)
  t171 = (v5628 | v5630)
  t172 = concat(0x0, (((v3513 == 0) ? 0x1 : 0x0) | ((v3613 == 0) ? 0x1 : 0x0)))
  t173 = (v5659 | v5632)
  t174 = (v5403 - v5621)
  t175 = (v5700 * v5693)
  t176 = (v5708 + v5621)
  t177 = (v5418 - v5731)
  t178 = (v5733 * v5693)
  t179 = (v5741 + v5731)
  t180 = (v5764 - v5766)
  t181 = (v5420 + v5810)
  t182 = (v5826 ^ v5120)
  t183 = (v5828 + v5810)
  t184 = (v5835 - v5854)
  t185 = (v5866 + v5858)
  t186 = (v5818 - v5854)
  t187 = (v5886 + v5854)
  t188 = (v5868 * v5906)
  t189 = (v5890 - v5908)
  t190 = (v5898 + v5908)
  t191 = (v5995 * v4881)
  t192 = (v6001 + v5997)
  t193 = (v6003 * v3795)
  t194 = concat(extract<63:8>(v5120), (extract<7:0>(v5120) ^ 0xc2))
  t195 = concat(extract<63:8>(v5120), ((extract<7:0>(v5120) ^ 0xc2) + 0xa5))
  t196 = zext<?>(v6045)
  t197 = (v6043 >> (zext<64>(((extract<7:0>(v5120) ^ 0xc2) + 0xa5)) & 0x3f))
  t198 = (v6055 - v6048)
  t199 = (v6057 * v5693)
  t200 = (v6065 + v6048)
  t201 = concat(0x0, (((v3426 == 0) ? 0x1 : 0x0) | v5656))
  t202 = concat(0x0, ((((v3426 == 0) ? 0x1 : 0x0) | v5656) & 0xa0))
  t203 = (v6124 - v6122)
  t204 = zext<?>(v6135)
  t205 = (v6138 * v6126)
  t206 = (v6145 + v6122)
  t207 = (v6170 + v6168)
  t208 = (v6048 + v6168)
  t209 = (v6172 + v6192)
  t210 = (v6192 - v6204)
  t211 = (v6180 + v6208)
  t212 = (v6216 * v5906)
  t213 = (v6196 - v6224)
  t214 = (v6230 - v6204)
  t215 = (v6204 + v6252)
  t216 = (v6256 + v6224)
  t217 = (v6272 + v6264)
  t218 = (v6438 * v4988)
  t219 = (v6452 + v6446)
  t220 = (v6747 * v6228)
  t221 = (v6737 - v6755)
  t222 = (v6778 + v6770)
  t223 = (v6802 + v6794)
  t224 = (v6824 + v6816)
  t225 = (v6846 + v6838)
  t226 = (v7019 + v4186)
  t227 = (v7065 - v7037)
  t228 = (v7091 + v7083)
  t229 = (v7286 + v6755)
  t230 = (v7334 + v7326)
  t231 = (v7336 + v4788)
  t232 = (v7556 * v7554)
  t233 = (v7562 >> 0x20)
  t234 = (v7571 >> 0x3c)
  t235 = zext<?>(v7582)
  t236 = (v7580 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
  t237 = (v7585 ^ v7558)
  t238 = (v7592 * v7554)
  t239 = (v7599 ^ v7552)
  t240 = (v7550 << 0x9)
  t241 = (v7610 | v7386)
  t242 = zext<?>(v7625)
  t243 = (v7564 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
  t244 = (v7558 ^ v7628)
  t245 = (v7635 * v7554)
  t246 = (v7642 ^ v7552)
  t247 = (v7653 * v7603)
  t248 = -(v7655)
  t249 = (v7671 * v7603)
  t250 = -(v7673)
  t251 = (v7689 * v7603)
  t252 = -(v7691)
  t253 = (v7707 * v7603)
  t254 = -(v7709)
  t255 = (v7725 * v7646)
  t256 = (v7731 ^ v7552)
  t257 = (v7733 ^ v7727)
  t258 = (v7747 * v7603)
  t259 = (v7753 - v7749)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2048)
  t282 = extract<55:48>(v2048)
  t283 = extract<47:40>(v2048)
  t284 = extract<39:32>(v2048)
  t285 = extract<31:24>(v2048)
  t286 = extract<23:16>(v2048)
  t287 = extract<15:8>(v2048)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2247)
  t317 = extract<55:48>(v2247)
  t318 = extract<47:40>(v2247)
  t319 = extract<39:32>(v2247)
  t320 = extract<31:24>(v2247)
  t321 = extract<23:16>(v2247)
  t322 = extract<15:8>(v2247)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2057)
  t338 = extract<55:48>(v2057)
  t339 = extract<47:40>(v2057)
  t340 = extract<39:32>(v2057)
  t341 = extract<31:24>(v2057)
  t342 = extract<23:16>(v2057)
  t343 = extract<15:8>(v2057)
  t344 = extract<63:56>(v3149)
  t345 = extract<55:48>(v3149)
  t346 = extract<47:40>(v3149)
  t347 = extract<39:32>(v3149)
  t348 = extract<31:24>(v3149)
  t349 = extract<23:16>(v3149)
  t350 = extract<15:8>(v3149)
  t351 = (extract<31:0>(v3644) & 0x1)
  t352 = extract<63:56>(v3647)
  t353 = extract<55:48>(v3647)
  t354 = extract<47:40>(v3647)
  t355 = extract<39:32>(v3647)
  t356 = extract<31:24>(v3646)
  t357 = extract<23:16>(v3646)
  t358 = extract<15:8>(v3646)
  t359 = extract<63:56>(v3795)
  t360 = extract<55:48>(v3795)
  t361 = extract<47:40>(v3795)
  t362 = extract<39:32>(v3795)
  t363 = extract<31:24>(v3795)
  t364 = extract<23:16>(v3795)
  t365 = extract<15:8>(v3795)
  t366 = extract<63:56>(v4186)
  t367 = extract<55:48>(v4186)
  t368 = extract<47:40>(v4186)
  t369 = extract<39:32>(v4186)
  t370 = extract<31:24>(v4186)
  t371 = extract<23:16>(v4186)
  t372 = extract<15:8>(v4186)
  t373 = extract<63:56>(v4788)
  t374 = extract<55:48>(v4788)
  t375 = extract<47:40>(v4788)
  t376 = extract<39:32>(v4788)
  t377 = extract<31:24>(v4788)
  t378 = extract<23:16>(v4788)
  t379 = extract<15:8>(v4788)
  t380 = extract<63:56>(v4881)
  t381 = extract<55:48>(v4881)
  t382 = extract<47:40>(v4881)
  t383 = extract<39:32>(v4881)
  t384 = extract<63:56>(v4988)
  t385 = extract<55:48>(v4988)
  t386 = extract<47:40>(v4988)
  t387 = extract<39:32>(v4988)
  t388 = extract<31:24>(v4988)
  t389 = extract<23:16>(v4988)
  t390 = extract<15:8>(v4988)
  t391 = extract<31:0>(v5138)
  t392 = (v5148 | extract<31:0>(v5146))
  t393 = extract<31:0>((v5138 + v5146))
  t394 = extract<63:56>(v5146)
  t395 = extract<55:48>(v5146)
  t396 = extract<47:40>(v5146)
  t397 = extract<39:32>(v5146)
  t398 = extract<31:24>(v5146)
  t399 = extract<23:16>(v5146)
  t400 = extract<15:8>(v5146)
  t401 = (v5159 - v5151)
  t402 = extract<63:56>(v5186)
  t403 = extract<55:48>(v5186)
  t404 = extract<47:40>(v5186)
  t405 = extract<39:32>(v5186)
  t406 = extract<31:24>(v5186)
  t407 = extract<23:16>(v5186)
  t408 = extract<15:8>(v5186)
  t409 = (v5203 & 0x7fffffff)
  t410 = (v5159 & 0x7fffffff)
  t411 = (v5177 & 0x7fffffff)
  t412 = (extract<31:0>(v5162) >> 0x1f)
  t413 = extract<31:0>(v5238)
  t414 = (v5245 & 0x7fffffff)
  t415 = extract<31:0>((v5231 + v5238))
  t416 = (extract<31:0>(v5238) | v5230)
  t417 = (v5206 - v5214)
  t418 = (v5222 - v5214)
  t419 = (v5256 + extract<31:0>(v5282))
  t420 = (v5301 & 0x7fffffff)
  t421 = (v5301 - v5259)
  t422 = (v5320 - extract<31:0>(v5299))
  t423 = (0x7fffffff & v5329)
  t424 = (v5248 - v5312)
  t425 = (v5230 + extract<31:0>(v5282))
  t426 = (v5338 - v5312)
  t427 = extract<63:56>(v5422)
  t428 = extract<55:48>(v5422)
  t429 = extract<47:40>(v5422)
  t430 = extract<39:32>(v5422)
  t431 = extract<31:24>(v5422)
  t432 = extract<23:16>(v5422)
  t433 = extract<15:8>(v5422)
  t434 = extract<63:56>(v5435)
  t435 = extract<55:48>(v5435)
  t436 = extract<47:40>(v5435)
  t437 = extract<39:32>(v5435)
  t438 = extract<31:24>(v5435)
  t439 = extract<23:16>(v5435)
  t440 = extract<15:8>(v5435)
  t441 = extract<63:56>(v5526)
  t442 = extract<55:48>(v5526)
  t443 = extract<47:40>(v5526)
  t444 = extract<39:32>(v5526)
  t445 = extract<31:24>(v5526)
  t446 = extract<23:16>(v5526)
  t447 = extract<15:8>(v5526)
  t448 = extract<63:56>(v5010)
  t449 = extract<55:48>(v5010)
  t450 = extract<47:40>(v5010)
  t451 = extract<39:32>(v5010)
  t452 = extract<31:24>(v5010)
  t453 = extract<23:16>(v5010)
  t454 = extract<15:8>(v5010)
  t455 = (v5259 + extract<31:0>(v5299))
  t456 = -(v5552)
  t457 = (v5561 & 0x7fffffff)
  t458 = ((((((~(v5276) & ~(v5280)) == 1) ? 0x1 : 0x0) & ((v5377 == 1) ? 0x1 : 0x0)) | (((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0)) - (((((~(v5293) & ~(v5297)) == 1) ? 0x1 : 0x0) & ((v5575 == 1) ? 0x1 : 0x0)) | (((~(v5397) & ~(v5401)) == 1) ? 0x1 : 0x0)))
  t459 = zext<?>(v5610)
  t460 = extract<63:56>(v5712)
  t461 = extract<55:48>(v5712)
  t462 = extract<47:40>(v5712)
  t463 = extract<39:32>(v5712)
  t464 = extract<31:24>(v5712)
  t465 = extract<23:16>(v5712)
  t466 = extract<15:8>(v5712)
  t467 = extract<63:56>(v5745)
  t468 = extract<55:48>(v5745)
  t469 = extract<47:40>(v5745)
  t470 = extract<39:32>(v5745)
  t471 = extract<31:24>(v5745)
  t472 = extract<23:16>(v5745)
  t473 = extract<15:8>(v5745)
  t474 = extract<63:56>(v5963)
  t475 = extract<55:48>(v5963)
  t476 = extract<47:40>(v5963)
  t477 = extract<39:32>(v5963)
  t478 = extract<31:24>(v5963)
  t479 = extract<23:16>(v5963)
  t480 = extract<15:8>(v5963)
  t481 = extract<63:56>(v5982)
  t482 = extract<55:48>(v5982)
  t483 = extract<47:40>(v5982)
  t484 = extract<39:32>(v5982)
  t485 = extract<31:24>(v5982)
  t486 = extract<23:16>(v5982)
  t487 = extract<15:8>(v5982)
  t488 = extract<63:56>(v6011)
  t489 = extract<55:48>(v6011)
  t490 = extract<47:40>(v6011)
  t491 = extract<39:32>(v6011)
  t492 = extract<31:24>(v6011)
  t493 = extract<23:16>(v6011)
  t494 = extract<15:8>(v6011)
  t495 = extract<31:0>(v6033)
  t496 = extract<63:56>(v6069)
  t497 = extract<55:48>(v6069)
  t498 = extract<47:40>(v6069)
  t499 = extract<39:32>(v6069)
  t500 = extract<31:24>(v6069)
  t501 = extract<23:16>(v6069)
  t502 = extract<15:8>(v6069)
  t503 = ((((v3426 == 0) ? 0x1 : 0x0) | v5656) & 0xa0)
  t504 = zext<?>(v6134)
  t505 = extract<63:56>(v6149)
  t506 = extract<55:48>(v6149)
  t507 = extract<47:40>(v6149)
  t508 = extract<39:32>(v6149)
  t509 = extract<31:24>(v6149)
  t510 = extract<23:16>(v6149)
  t511 = extract<15:8>(v6149)
  t512 = extract<63:56>(v6282)
  t513 = extract<55:48>(v6282)
  t514 = extract<47:40>(v6282)
  t515 = extract<39:32>(v6282)
  t516 = extract<31:24>(v6282)
  t517 = extract<23:16>(v6282)
  t518 = extract<15:8>(v6282)
  t519 = extract<63:56>(v6456)
  t520 = extract<55:48>(v6456)
  t521 = extract<47:40>(v6456)
  t522 = extract<39:32>(v6456)
  t523 = extract<31:24>(v6456)
  t524 = extract<23:16>(v6456)
  t525 = extract<15:8>(v6456)
  t526 = extract<63:56>(v6755)
  t527 = extract<55:48>(v6755)
  t528 = extract<47:40>(v6755)
  t529 = extract<39:32>(v6755)
  t530 = extract<31:24>(v6755)
  t531 = extract<23:16>(v6755)
  t532 = extract<15:8>(v6755)
  t533 = extract<63:56>(v7402)
  t534 = extract<55:48>(v7402)
  t535 = extract<47:40>(v7402)
  t536 = extract<39:32>(v7402)
  t537 = extract<31:24>(v7402)
  t538 = extract<23:16>(v7402)
  t539 = extract<15:8>(v7402)
  t540 = extract<63:56>(v7406)
  t541 = extract<55:48>(v7406)
  t542 = extract<47:40>(v7406)
  t543 = extract<39:32>(v7406)
  t544 = extract<31:24>(v7406)
  t545 = extract<23:16>(v7406)
  t546 = extract<15:8>(v7406)
  t547 = extract<63:56>(v7426)
  t548 = extract<55:48>(v7426)
  t549 = extract<47:40>(v7426)
  t550 = extract<39:32>(v7426)
  t551 = extract<31:24>(v7426)
  t552 = extract<23:16>(v7426)
  t553 = extract<15:8>(v7426)
  t554 = extract<63:56>(v7422)
  t555 = extract<55:48>(v7422)
  t556 = extract<47:40>(v7422)
  t557 = extract<39:32>(v7422)
  t558 = extract<31:24>(v7422)
  t559 = extract<23:16>(v7422)
  t560 = extract<15:8>(v7422)
  t561 = extract<63:56>(v7380)
  t562 = extract<55:48>(v7380)
  t563 = extract<47:40>(v7380)
  t564 = extract<39:32>(v7380)
  t565 = extract<31:24>(v7380)
  t566 = extract<23:16>(v7380)
  t567 = extract<15:8>(v7380)
  t568 = extract<63:56>(v7414)
  t569 = extract<55:48>(v7414)
  t570 = extract<47:40>(v7414)
  t571 = extract<39:32>(v7414)
  t572 = extract<31:24>(v7414)
  t573 = extract<23:16>(v7414)
  t574 = extract<15:8>(v7414)
  t575 = extract<31:0>(v7573)
  t576 = extract<7:0>(v7749)
  t577 = (0x2 * extract<7:0>(v7749))
  t578 = (0x3 * extract<7:0>(v7749))
  t579 = (0x4 * extract<7:0>(v7749))
  t580 = (0x5 * extract<7:0>(v7749))
  t581 = (0x6 * extract<7:0>(v7749))
  t582 = (0x7 * extract<7:0>(v7749))
  t583 = (0x8 * extract<7:0>(v7749))
  t584 = (0x9 * extract<7:0>(v7749))
  t585 = (0xa * extract<7:0>(v7749))
  t586 = (0xb * extract<7:0>(v7749))
  t587 = (0xc * extract<7:0>(v7749))
  t588 = (0xd * extract<7:0>(v7749))
  t589 = (0xe * extract<7:0>(v7749))
  t590 = (0xf * extract<7:0>(v7749))
  t591 = (0x10 * extract<7:0>(v7749))
  t592 = (0x11 * extract<7:0>(v7749))
  t593 = (0x12 * extract<7:0>(v7749))
  t594 = (0x13 * extract<7:0>(v7749))
  t595 = (0x14 * extract<7:0>(v7749))
  t596 = (0x15 * extract<7:0>(v7749))
  t597 = (0x16 * extract<7:0>(v7749))
  t598 = (0x17 * extract<7:0>(v7749))
  t599 = (0x18 * extract<7:0>(v7749))
  t600 = (0x19 * extract<7:0>(v7749))
  t601 = (0x1a * extract<7:0>(v7749))
  t602 = (0x1b * extract<7:0>(v7749))
  t603 = (0x1c * extract<7:0>(v7749))
  t604 = (0x1d * extract<7:0>(v7749))
  t605 = (0x1e * extract<7:0>(v7749))
  t606 = (0x1f * extract<7:0>(v7749))
  t607 = (0x20 * extract<7:0>(v7749))
  t608 = (0x21 * extract<7:0>(v7749))
  t609 = (0x22 * extract<7:0>(v7749))
  t610 = (0x23 * extract<7:0>(v7749))
  t611 = (0x24 * extract<7:0>(v7749))
  t612 = (0x25 * extract<7:0>(v7749))
  t613 = (0x26 * extract<7:0>(v7749))
  t614 = (0x27 * extract<7:0>(v7749))
  t615 = (0x28 * extract<7:0>(v7749))
  t616 = (0x29 * extract<7:0>(v7749))
  t617 = (0x2a * extract<7:0>(v7749))
  t618 = (0x2b * extract<7:0>(v7749))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1802140fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c56e35: mov rdi, rdx
    rdi = v2829;

    // 0x180c56e38: xor rdi, rax
    rdi = v2831;

    // 0x180c56e3f: mov rcx, rdi
    rcx = v2842;

    // 0x180c56e46: mov rsi, rdi
    rsi = v2842;

    // 0x180c56e61: mov rdi, rdx
    rdi = v2829;

    // 0x180c56e64: xor rdi, rax
    rdi = v2882;

    // 0x180c56e6b: mov rcx, rdi
    rcx = v2893;

    // 0x180c56e72: mov r8, rdi
    r8 = v2893;

    // 0x180c56ea5: mov r8, rdx
    r8 = v2829;

    // 0x180c56ea8: xor r8, rdi
    r8 = v2961;

    // 0x180c56eaf: mov rcx, r8
    rcx = v2972;

    // 0x180c56eb6: mov r9, r8
    r9 = v2972;

    // 0x180c56ede: mov r10, rdx
    r10 = v2829;

    // 0x180c56ee1: xor r10, rdi
    r10 = v3021;

    // 0x180c56ee8: mov rcx, r10
    rcx = v3032;

    // 0x180c56eef: mov r11, r10
    r11 = v3032;

    // 0x180c56f26: xor rdx, r8
    rdx = v3111;

    // 0x180c56f2d: mov rcx, rdx
    rcx = v3120;

    // 0x180c56f34: mov r9, rdx
    r9 = v3120;

    // 0x180c56f3e: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180c56f6c: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x180c56fa9: mov r14, rcx
    r14 = v3258;

    // 0x180c56fae: mov r11, rdx
    r11 = v3269;

    // 0x180c56fc0: mov r8, rbx
    r8 = v3149;

    // 0x180c56fc3: xor r8, rdi
    r8 = t1;

    // 0x180c56fc6: imul r8, rdi
    r8 = t2;

    // 0x180c56fca: mov rcx, r8
    rcx = v3300;

    // 0x180c56fcd: shr rcx, 0x3c
    rcx = t3;

    // 0x180c56fd1: mov r9, r8
    r9 = v3300;

    // 0x180c56fd4: shr r9, 0x20
    r9 = t4;

    // 0x180c56fd8: shr r9, cl
    r9 = t5;

    // 0x180c56fe5: sub rdx, rax
    rdx = v3329;

    // 0x180c56fe8: xor r9, r8
    r9 = t6;

    // 0x180c56feb: imul r9, rdi
    r9 = t7;

    // 0x180c56ff9: mov r10, rbx
    r10 = v3149;

    // 0x180c56ffc: xor r10, r8
    r10 = t8;

    // 0x180c56fff: imul r10, r8
    r10 = t9;

    // 0x180c57003: mov rcx, r10
    rcx = v3361;

    // 0x180c57006: shr rcx, 0x3c
    rcx = t10;

    // 0x180c5700a: mov rdi, r10
    rdi = v3361;

    // 0x180c5700d: shr rdi, 0x20
    rdi = t11;

    // 0x180c57011: shr rdi, cl
    rdi = t12;

    // 0x180c57014: imul rdx, r11
    rdx = v3331;

    // 0x180c57018: xor rdi, r10
    rdi = t13;

    // 0x180c5701b: imul rdi, r8
    rdi = t14;

    // 0x180c5701f: xor r9, rdi
    r9 = t15;

    // 0x180c5702e: xor r8, r9
    r8 = t16;

    // 0x180c57031: setne cl
    rcx = t17;

    // 0x180c57046: mov r10, rbx
    r10 = v3149;

    // 0x180c57049: xor r10, r9
    r10 = t18;

    // 0x180c5704c: imul r10, r9
    r10 = t19;

    // 0x180c57050: mov rcx, r10
    rcx = v3452;

    // 0x180c57053: shr rcx, 0x3c
    rcx = t20;

    // 0x180c57057: mov r11, r10
    r11 = v3452;

    // 0x180c5705a: shr r11, 0x20
    r11 = t21;

    // 0x180c5705e: shr r11, cl
    r11 = t22;

    // 0x180c57061: xor r11, r10
    r11 = t23;

    // 0x180c57064: imul r11, r9
    r11 = t24;

    // 0x180c57068: xor r11, rdi
    r11 = t25;

    // 0x180c57077: xor r9, r11
    r9 = t26;

    // 0x180c5707a: setne cl
    rcx = t27;

    // 0x180c5708c: mov r11, rbx
    r11 = v3149;

    // 0x180c5708f: mov r13, rbx
    r13 = v3149;

    // 0x180c57097: xor r11, r10
    r11 = t28;

    // 0x180c5709a: imul r11, r10
    r11 = t29;

    // 0x180c5709e: mov rcx, r11
    rcx = v3552;

    // 0x180c570a1: shr rcx, 0x3c
    rcx = t30;

    // 0x180c570a5: mov rbx, r11
    rbx = v3552;

    // 0x180c570a8: shr rbx, 0x20
    rbx = t31;

    // 0x180c570ac: shr rbx, cl
    rbx = t32;

    // 0x180c570af: xor rbx, r11
    rbx = t33;

    // 0x180c570b2: imul rbx, r10
    rbx = t34;

    // 0x180c570b6: xor rbx, rdi
    rbx = t35;

    // 0x180c570c6: xor rcx, rbx
    rcx = t36;

    // 0x180c570c9: setne r10b
    r10 = t37;

    // 0x180c570d2: or r9, r8
    r9 = t38;

    // 0x180c570d5: or r9, rcx
    r9 = t39;

    // 0x180c570dd: sete cl
    rcx = t40;

    // 0x180c570e0: and ecx, esi
    rcx = t41;

    // 0x180c570e2: mov r10, rcx
    r10 = v3647;

    // 0x180c570f4: mov r8, r13
    r8 = v3532;

    // 0x180c570f7: xor r8, rsi
    r8 = t42;

    // 0x180c570fa: imul r8, rsi
    r8 = t43;

    // 0x180c570fe: mov rcx, r8
    rcx = v3678;

    // 0x180c57101: shr rcx, 0x3c
    rcx = t44;

    // 0x180c57105: mov r9, r8
    r9 = v3678;

    // 0x180c57108: shr r9, 0x20
    r9 = t45;

    // 0x180c5710c: shr r9, cl
    r9 = t46;

    // 0x180c5710f: xor r9, r8
    r9 = t47;

    // 0x180c57112: imul r9, rsi
    r9 = t48;

    // 0x180c57116: xor r9, rdi
    r9 = t49;

    // 0x180c57119: add rdx, rax
    rdx = v3390;

    // 0x180c5711c: sub r9, rdx
    r9 = t50;

    // 0x180c57129: add r13, r9
    r13 = t51;

    // 0x180c5712c: imul r13, r10
    r13 = t52;

    // 0x180c57143: add r13, rdx
    r13 = t53;

    // 0x180c57146: mov r11, r12
    r11 = v2673;

    // 0x180c5714e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180c57160: mov rdi, rax
    rdi = v3795;

    // 0x180c57163: xor rdi, r8
    rdi = t54;

    // 0x180c57166: imul rdi, r8
    rdi = t55;

    // 0x180c5716a: mov rcx, rdi
    rcx = v3808;

    // 0x180c5716d: shr rcx, 0x3c
    rcx = t56;

    // 0x180c57171: mov rdx, rdi
    rdx = v3808;

    // 0x180c57174: shr rdx, 0x20
    rdx = t57;

    // 0x180c57178: shr rdx, cl
    rdx = t58;

    // 0x180c5717b: xor rdx, rdi
    rdx = t59;

    // 0x180c57188: mov r10, rax
    r10 = v3795;

    // 0x180c5718b: xor r10, r9
    r10 = t60;

    // 0x180c5718e: imul r10, r9
    r10 = t61;

    // 0x180c57192: mov rcx, r10
    rcx = v3855;

    // 0x180c57195: shr rcx, 0x3c
    rcx = t62;

    // 0x180c57199: mov rdi, r10
    rdi = v3855;

    // 0x180c5719c: shr rdi, 0x20
    rdi = t63;

    // 0x180c571a0: shr rdi, cl
    rdi = t64;

    // 0x180c571a3: imul rdx, r8
    rdx = t65;

    // 0x180c571a7: xor rdi, r10
    rdi = t66;

    // 0x180c571aa: imul rdi, r9
    rdi = t67;

    // 0x180c571ae: xor rdx, rdi
    rdx = t68;

    // 0x180c571bb: mov r9, rax
    r9 = v3795;

    // 0x180c571be: xor r9, r8
    r9 = t69;

    // 0x180c571c1: imul r9, r8
    r9 = t70;

    // 0x180c571c5: mov rcx, r9
    rcx = v3917;

    // 0x180c571c8: shr rcx, 0x3c
    rcx = t71;

    // 0x180c571cc: mov r10, r9
    r10 = v3917;

    // 0x180c571cf: shr r10, 0x20
    r10 = t72;

    // 0x180c571d3: shr r10, cl
    r10 = t73;

    // 0x180c571e0: xor rcx, rdx
    rcx = t74;

    // 0x180c571e3: xor r10, r9
    r10 = t75;

    // 0x180c571e6: imul r10, r8
    r10 = t76;

    // 0x180c571ea: xor r10, rdi
    r10 = t77;

    // 0x180c571f7: xor r8, r10
    r8 = t78;

    // 0x180c571fa: or r8, rcx
    r8 = t79;

    // 0x180c57207: mov r9, rax
    r9 = v3795;

    // 0x180c5720f: xor r9, rdx
    r9 = t80;

    // 0x180c57212: imul r9, rdx
    r9 = t81;

    // 0x180c57216: mov rcx, r9
    rcx = v4011;

    // 0x180c57219: shr rcx, 0x3c
    rcx = t82;

    // 0x180c5721d: mov r10, r9
    r10 = v4011;

    // 0x180c57220: shr r10, 0x20
    r10 = t83;

    // 0x180c57224: shr r10, cl
    r10 = t84;

    // 0x180c57227: xor r10, r9
    r10 = t85;

    // 0x180c5722a: imul r10, rdx
    r10 = t86;

    // 0x180c5722e: xor r10, rdi
    r10 = t87;

    // 0x180c5723b: xor rcx, r10
    rcx = t88;

    // 0x180c57250: sub r12, r13
    r12 = t89;

    // 0x180c5725a: or rcx, r8
    rcx = t90;

    // 0x180c5725d: sete r9b
    r9 = t91;

    // 0x180c57261: mov rdx, r9
    rdx = v4113;

    // 0x180c5726e: mov r9, rax
    r9 = v3795;

    // 0x180c57271: xor r9, r8
    r9 = t92;

    // 0x180c57274: imul r9, r8
    r9 = t93;

    // 0x180c57278: mov rcx, r9
    rcx = v4128;

    // 0x180c5727b: shr rcx, 0x3c
    rcx = t94;

    // 0x180c5727f: mov r10, r9
    r10 = v4128;

    // 0x180c57282: shr r10, 0x20
    r10 = t95;

    // 0x180c57286: shr r10, cl
    r10 = t96;

    // 0x180c57290: xor r10, r9
    r10 = t97;

    // 0x180c57293: imul r10, r8
    r10 = t98;

    // 0x180c57297: xor r10, rdi
    r10 = t99;

    // 0x180c572a2: mov rcx, r10
    rcx = v4186;

    // 0x180c572a5: sub rcx, r13
    rcx = t100;

    // 0x180c572a8: sub rcx, r12
    rcx = v4206;

    // 0x180c572b5: add rsi, rcx
    rsi = t101;

    // 0x180c572ce: mov rdx, qword ptr [r11 + 0x170]
    rdx = v2411;

    // 0x180c572df: mov r10, rdx
    r10 = v4255;

    // 0x180c572e2: xor r10, r9
    r10 = v4257;

    // 0x180c572e9: mov rcx, r10
    rcx = v4268;

    // 0x180c572f0: mov r8, r10
    r8 = v4268;

    // 0x180c57304: mov rbx, rdx
    rbx = v4255;

    // 0x180c57307: xor rbx, r11
    rbx = v4297;

    // 0x180c5730e: mov rcx, rbx
    rcx = v4308;

    // 0x180c57315: mov rdi, rbx
    rdi = v4308;

    // 0x180c57347: mov r9, rdx
    r9 = v4255;

    // 0x180c5734a: xor r9, r8
    r9 = v4375;

    // 0x180c57351: mov rcx, r9
    rcx = v4386;

    // 0x180c57358: mov r11, r9
    r11 = v4386;

    // 0x180c57396: add r8, r13
    r8 = v3774;

    // 0x180c573a3: sub r9, r8
    r9 = t102;

    // 0x180c573c7: mov r14, rdx
    r14 = v4255;

    // 0x180c573d2: xor r14, r11
    r14 = v4528;

    // 0x180c573d9: mov rcx, r14
    rcx = v4550;

    // 0x180c573e0: mov r15, r14
    r15 = v4550;

    // 0x180c5740b: mov r15, r11
    r15 = v4621;

    // 0x180c57418: xor rdx, r11
    rdx = v4625;

    // 0x180c5741f: mov rcx, rdx
    rcx = v4634;

    // 0x180c57426: mov r14, rdx
    r14 = v4634;

    // 0x180c57449: sub r14, r13
    r14 = t103;

    // 0x180c5744c: sub r14, r12
    r14 = v4701;

    // 0x180c5744f: sub r14, rsi
    r14 = v4709;

    // 0x180c57452: sub r14, r9
    r14 = v4717;

    // 0x180c5745f: add rax, r14
    rax = t104;

    // 0x180c57462: mov r12, qword ptr [rsp + 0x38]
    r12 = v2673;

    // 0x180c57467: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180c57470: add r8, rcx
    r8 = t105;

    // 0x180c57473: add r8, r9
    r8 = v4758;

    // 0x180c57480: add rcx, r8
    rcx = t106;

    // 0x180c57487: add rcx, rax
    rcx = v4776;

    // 0x180c57492: mov r14, rbp
    r14 = v4502;

    // 0x180c57495: or r14, qword ptr [rsp + 0x30]
    r14 = v4067;

    // 0x180c574a8: or rax, qword ptr [rsp + 0x10]
    rax = v3224;

    // 0x180c574ad: or rax, r14
    rax = v4809;

    // 0x180c574b0: mov r8, qword ptr [rsp + 0x48]
    r8 = v4157;

    // 0x180c574b5: or rax, r8
    rax = v4850;

    // 0x180c574b8: mov rdi, qword ptr [rsp + 0x50]
    rdi = v3647;

    // 0x180c574bd: mov rcx, rdi
    rcx = v4859;

    // 0x180c574c0: or rcx, r15
    rcx = v4861;

    // 0x180c574c8: or rcx, rax
    rcx = v4863;

    // 0x180c574dd: imul rax, rcx
    rax = t107;

    // 0x180c574eb: add rcx, rax
    rcx = t108;

    // 0x180c574ee: mov r10, rcx
    r10 = v4907;

    // 0x180c57500: mov rbp, qword ptr [rsp + 0x60]
    rbp = v3149;

    // 0x180c57505: mov rcx, rbp
    rcx = v4926;

    // 0x180c57508: sub rcx, rax
    rcx = t109;

    // 0x180c57515: add rdx, rcx
    rdx = t110;

    // 0x180c57518: mov rcx, r14
    rcx = v4809;

    // 0x180c5751b: or rcx, qword ptr [rsp + 0x28]
    rcx = v3269;

    // 0x180c57520: or rcx, r8
    rcx = v4950;

    // 0x180c57523: or rdi, qword ptr [rsp]
    rdi = v4859;

    // 0x180c57527: or rdi, rcx
    rdi = t111;

    // 0x180c57537: or rdi, r15
    rdi = v4971;

    // 0x180c57542: imul rdx, rdi
    rdx = t112;

    // 0x180c57546: add r11, rdx
    r11 = t113;

    // 0x180c57553: mov rdi, rbp
    rdi = v4926;

    // 0x180c57556: mov rdx, rbp
    rdx = v4926;

    // 0x180c57559: xor rdx, rax
    rdx = t114;

    // 0x180c5755c: imul rdx, rax
    rdx = t115;

    // 0x180c57560: mov rcx, rdx
    rcx = v5031;

    // 0x180c57563: shr rcx, 0x3c
    rcx = t116;

    // 0x180c57567: mov rsi, rdx
    rsi = v5031;

    // 0x180c5756a: shr rsi, 0x20
    rsi = t117;

    // 0x180c5756e: shr rsi, cl
    rsi = t118;

    // 0x180c57571: xor rsi, rdx
    rsi = t119;

    // 0x180c5757e: xor rdi, rdx
    rdi = t120;

    // 0x180c57581: imul rdi, rdx
    rdi = t121;

    // 0x180c57585: mov rcx, rdi
    rcx = v5076;

    // 0x180c57588: shr rcx, 0x3c
    rcx = t122;

    // 0x180c5758c: mov r8, rdi
    r8 = v5076;

    // 0x180c5758f: shr r8, 0x20
    r8 = t123;

    // 0x180c57593: shr r8, cl
    r8 = t124;

    // 0x180c57596: imul rsi, rax
    rsi = t125;

    // 0x180c5759a: xor r8, rdi
    r8 = t126;

    // 0x180c5759d: imul r8, rdx
    r8 = t127;

    // 0x180c575a1: xor r8, rsi
    r8 = t128;

    // 0x180c575ae: xor rax, r8
    rax = t129;

    // 0x180c575bb: add r9, rax
    r9 = t130;

    // 0x180c575be: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c575c6: mov eax, r9d
    rax = t131;

    // 0x180c575c9: or eax, ecx
    rax = t132;

    // 0x180c575cb: lea edx, [r9 + rcx]
    rdx = t133;

    // 0x180c575cf: mov rdi, rcx
    rdi = v5146;

    // 0x180c575da: mov r15d, edx
    r15 = t133;

    // 0x180c575dd: sub edx, eax
    rdx = t134;

    // 0x180c575df: imul r10, qword ptr [r12 + 0xa0]
    r10 = t135;

    // 0x180c575f5: mov ecx, r9d
    rcx = t136;

    // 0x180c575f8: and ecx, esi
    rcx = t137;

    // 0x180c575fa: and r15d, esi
    r15 = t138;

    // 0x180c575fd: and edx, esi
    rdx = t139;

    // 0x180c575ff: shr edi, 0x1f
    rdi = t140;

    // 0x180c57602: shr r9, 0x1f
    r9 = t141;

    // 0x180c57606: mov ebx, r9d
    rbx = t142;

    // 0x180c57609: and ebx, esi
    rbx = t143;

    // 0x180c5760b: lea r13d, [rdi + r9]
    r13 = t144;

    // 0x180c5760f: or r9d, edi
    r9 = t145;

    // 0x180c57617: seta al
    rax = t146;

    // 0x180c5761f: seta cl
    rcx = t147;

    // 0x180c57622: add r13d, eax
    r13 = t148;

    // 0x180c57625: mov r15d, r13d
    r15 = t148;

    // 0x180c57628: and r15d, esi
    r15 = t149;

    // 0x180c5762b: sub r13d, r9d
    r13 = t150;

    // 0x180c5762e: sub r13d, ecx
    r13 = t151;

    // 0x180c57631: and esi, r13d
    rsi = t152;

    // 0x180c57634: shl r13, 0x1f
    r13 = t153;

    // 0x180c57638: or rdx, r13
    rdx = t154;

    // 0x180c5763e: seta bl
    rbx = t155;

    // 0x180c57641: add edi, eax
    rdi = t156;

    // 0x180c57643: sete dil
    rdi = t157;

    // 0x180c57647: and al, dil
    rax = t158;

    // 0x180c5764a: or al, bl
    rax = t159;

    // 0x180c5764f: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180c57654: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180c5765e: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x180c57663: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x180c5766b: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180c5767b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180c576ab: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x180c576bb: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x180c576c8: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x180c576e8: mov rbx, qword ptr [rsp + 0x98]
    rbx = v4788;

    // 0x180c576f4: seta bl
    rbx = t160;

    // 0x180c576fc: add r9d, ecx
    r9 = t161;

    // 0x180c576ff: neg r9d
    r9 = t162;

    // 0x180c57709: sete r9b
    r9 = t163;

    // 0x180c5770d: and cl, r9b
    rcx = t164;

    // 0x180c57710: or cl, bl
    rcx = t165;

    // 0x180c57712: sub al, cl
    rax = t166;

    // 0x180c5771e: and r9, rdx
    r9 = t167;

    // 0x180c57721: movzx eax, al
    rax = t168;

    // 0x180c57724: shl rax, 0x3e
    rax = t169;

    // 0x180c57728: or r9, rax
    r9 = t170;

    // 0x180c5772b: mov rax, qword ptr [rsp + 0x90]
    rax = v3428;

    // 0x180c57733: mov rcx, qword ptr [rsp + 8]
    rcx = v3515;

    // 0x180c57738: or rax, rcx
    rax = t171;

    // 0x180c5773b: mov r11, qword ptr [rsp + 0x18]
    r11 = v3615;

    // 0x180c57740: or cl, r11b
    rcx = t172;

    // 0x180c57748: or r11, r14
    r11 = v5639;

    // 0x180c5774b: or r11, rax
    r11 = t173;

    // 0x180c5774e: mov rbp, qword ptr [rsp + 0x10]
    rbp = v3224;

    // 0x180c57753: or r11, rbp
    r11 = v5666;

    // 0x180c57756: mov rsi, qword ptr [rsp + 0x48]
    rsi = v4157;

    // 0x180c5775b: or r11, rsi
    r11 = v5675;

    // 0x180c5775e: mov r13, qword ptr [rsp + 0x40]
    r13 = v4665;

    // 0x180c57763: or r11, r13
    r11 = v5684;

    // 0x180c57766: sub rdi, r9
    rdi = t174;

    // 0x180c57769: imul rdi, r11
    rdi = t175;

    // 0x180c5776d: add rdi, r9
    rdi = t176;

    // 0x180c57775: mov rcx, qword ptr [rsp + 0x70]
    rcx = v3795;

    // 0x180c5777a: sub r15, rcx
    r15 = t177;

    // 0x180c5777d: imul r15, r11
    r15 = t178;

    // 0x180c57781: add r15, rcx
    r15 = t179;

    // 0x180c57789: mov rax, r10
    rax = v5420;

    // 0x180c5778c: mov rdi, qword ptr [rsp + 0x68]
    rdi = v5487;

    // 0x180c57791: sub rax, rdi
    rax = t180;

    // 0x180c57794: mov r15, qword ptr [rsp + 0x80]
    r15 = v5500;

    // 0x180c577b2: mov rdx, rdi
    rdx = v5766;

    // 0x180c577b5: mov r9, rdi
    r9 = v5766;

    // 0x180c577c0: add rcx, rdx
    rcx = v5802;

    // 0x180c577c3: add r10, rcx
    r10 = t181;

    // 0x180c577d0: xor rdx, r8
    rdx = t182;

    // 0x180c577d3: add rdx, rcx
    rdx = t183;

    // 0x180c577d6: mov rdi, qword ptr [rsp]
    rdi = v3183;

    // 0x180c577da: or rdi, qword ptr [rsp + 0x28]
    rdi = v3269;

    // 0x180c577df: mov rcx, rdi
    rcx = v5845;

    // 0x180c577e2: imul rcx, r10
    rcx = v5818;

    // 0x180c577e6: sub rdx, rcx
    rdx = t184;

    // 0x180c577f3: add rbx, rdx
    rbx = t185;

    // 0x180c577f6: add rax, r9
    rax = v5800;

    // 0x180c57807: sub r10, rcx
    r10 = t186;

    // 0x180c5780a: add rdx, rcx
    rdx = t187;

    // 0x180c5780d: mov r9, qword ptr [rsp + 0x50]
    r9 = v3647;

    // 0x180c57812: imul rbx, r9
    rbx = t188;

    // 0x180c57816: sub r10, rbx
    r10 = t189;

    // 0x180c57819: add rdx, rbx
    rdx = t190;

    // 0x180c5781c: or r14, r13
    r14 = v5691;

    // 0x180c57824: mov rbx, r13
    rbx = v5691;

    // 0x180c57827: mov rax, r14
    rax = v5928;

    // 0x180c5782a: or rax, rsi
    rax = v5682;

    // 0x180c5782d: mov r13, rsi
    r13 = v5682;

    // 0x180c57834: add rdx, r10
    rdx = v5920;

    // 0x180c5783f: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v5186;

    // 0x180c57859: imul rcx, qword ptr [rsp + 0xd8]
    rcx = t191;

    // 0x180c5786c: add rdx, rcx
    rdx = t192;

    // 0x180c5786f: imul rdx, qword ptr [rsp + 0x70]
    rdx = t193;

    // 0x180c5787d: xor r8b, 0xc2
    r8 = t194;

    // 0x180c57881: add r8b, 0xa5
    r8 = t195;

    // 0x180c57885: mov r14, qword ptr [rsp + 0xb8]
    r14 = v5146;

    // 0x180c5788d: mov rsi, r14
    rsi = v6041;

    // 0x180c57890: mov ecx, r8d
    rcx = t196;

    // 0x180c57893: shr rsi, cl
    rsi = t197;

    // 0x180c57896: mov rcx, qword ptr [rsp + 0xa0]
    rcx = v5422;

    // 0x180c5789e: sub rcx, rsi
    rcx = t198;

    // 0x180c578a1: imul rcx, r11
    rcx = t199;

    // 0x180c578a5: add rcx, rsi
    rcx = t200;

    // 0x180c578b0: mov rcx, rbp
    rcx = v5673;

    // 0x180c578b3: mov r8, qword ptr [rsp + 0xe0]
    r8 = v4816;

    // 0x180c578be: mov rdx, qword ptr [rsp + 0x90]
    rdx = v3428;

    // 0x180c578c6: or dl, cl
    rdx = t17;

    // 0x180c578c8: or dl, byte ptr [rsp + 8]
    rdx = t201;

    // 0x180c578cc: and dl, r8b
    rdx = t202;

    // 0x180c578cf: mov r8, qword ptr [rsp + 0x60]
    r8 = v3149;

    // 0x180c578d4: mov r11, qword ptr [rsp + 0xa8]
    r11 = v5435;

    // 0x180c578dc: sub r11, r8
    r11 = t203;

    // 0x180c578df: movzx ecx, dl
    rcx = t204;

    // 0x180c578e2: or rcx, rax
    rcx = v6136;

    // 0x180c578e5: imul rcx, r11
    rcx = t205;

    // 0x180c578e9: add rcx, r8
    rcx = t206;

    // 0x180c578fe: mov r8, r14
    r8 = v6041;

    // 0x180c57901: add r8, rcx
    r8 = t207;

    // 0x180c57904: add rsi, rcx
    rsi = t208;

    // 0x180c57911: mov rdx, qword ptr [rsp + 0x58]
    rdx = v5405;

    // 0x180c5791a: add r8, rcx
    r8 = t209;

    // 0x180c5791d: imul rdi, r8
    rdi = v6196;

    // 0x180c57921: sub rcx, rdi
    rcx = t210;

    // 0x180c57924: add rsi, rcx
    rsi = t211;

    // 0x180c57927: imul rsi, r9
    rsi = t212;

    // 0x180c5792b: mov r14, r9
    r14 = v5906;

    // 0x180c5792e: sub r8, rsi
    r8 = t213;

    // 0x180c57931: sub r8, rdi
    r8 = t214;

    // 0x180c57946: add rdi, rax
    rdi = t215;

    // 0x180c57949: add rdi, rsi
    rdi = t216;

    // 0x180c57956: add rax, rdi
    rax = t217;

    // 0x180c57959: add rax, r8
    rax = v6274;

    // 0x180c57964: mov rax, qword ptr [rsp + 0xf0]
    rax = v4253;

    // 0x180c57972: mov r9, qword ptr [rsp + 0xc0]
    r9 = v5448;

    // 0x180c5797a: mov rcx, r9
    rcx = v6317;

    // 0x180c57981: mov r8, rax
    r8 = v6310;

    // 0x180c5798e: mov rax, rcx
    rax = v6321;

    // 0x180c579a2: mov rcx, qword ptr [rsp + 0xc8]
    rcx = v5461;

    // 0x180c579b2: add rsi, rdx
    rsi = v6332;

    // 0x180c579b5: add rsi, rdi
    rsi = v6338;

    // 0x180c579b8: add rax, r9
    rax = v6317;

    // 0x180c579ce: mov rdx, qword ptr [rsp + 0xf8]
    rdx = v4255;

    // 0x180c579d6: mov rax, rdx
    rax = v6406;

    // 0x180c579d9: mov rsi, qword ptr [rsp + 0xd0]
    rsi = v5474;

    // 0x180c579e8: add rax, rsi
    rax = v6410;

    // 0x180c579f9: add rcx, rdx
    rcx = v6434;

    // 0x180c579fc: imul rcx, qword ptr [rsp + 0xe8]
    rcx = t218;

    // 0x180c57a13: add rdx, rcx
    rdx = t219;

    // 0x180c57a1e: mov rax, qword ptr [rsp + 0x20]
    rax = v4745;

    // 0x180c57a23: mov rcx, rax
    rcx = v6475;

    // 0x180c57a29: mov r9, rcx
    r9 = v6479;

    // 0x180c57a33: mov rdx, rsi
    rdx = v6410;

    // 0x180c57a39: mov rbx, rax
    rbx = v6475;

    // 0x180c57a53: mov r8, qword ptr [rsp]
    r8 = v3183;

    // 0x180c57a6d: sub r9, r8
    r9 = v6487;

    // 0x180c57a80: mov rax, qword ptr [rsp + 0x28]
    rax = v3269;

    // 0x180c57a85: imul r10, rax
    r10 = v6552;

    // 0x180c57a8f: sub rdx, r8
    rdx = v6516;

    // 0x180c57a95: add r8, rbx
    r8 = v6512;

    // 0x180c57a9b: mov rsi, rcx
    rsi = v6582;

    // 0x180c57a9e: mov rbp, qword ptr [rsp + 0x30]
    rbp = v4067;

    // 0x180c57aa7: sub rdx, rsi
    rdx = v6598;

    // 0x180c57aaa: sub rcx, rsi
    rcx = v6582;

    // 0x180c57aad: add r8, rsi
    r8 = v6614;

    // 0x180c57ab0: mov r15, r13
    r15 = v5957;

    // 0x180c57ab7: sub rcx, rdx
    rcx = v6638;

    // 0x180c57aba: add r8, rdx
    r8 = v6646;

    // 0x180c57aca: mov r8, qword ptr [rsp + 0x88]
    r8 = v4502;

    // 0x180c57ae3: add r9, rdx
    r9 = v6692;

    // 0x180c57af8: add r10, r11
    r10 = v6710;

    // 0x180c57afb: imul r10, rax
    r10 = v6712;

    // 0x180c57b03: mov rdx, rax
    rdx = v6568;

    // 0x180c57b16: imul rax, r14
    rax = t220;

    // 0x180c57b1f: sub r11, rax
    r11 = t221;

    // 0x180c57b2c: add r12, r11
    r12 = t222;

    // 0x180c57b33: mov rsi, rbp
    rsi = v6624;

    // 0x180c57b36: sub r11, r12
    r11 = v6770;

    // 0x180c57b43: add r10, r11
    r10 = t223;

    // 0x180c57b4a: sub r11, r10
    r11 = v6794;

    // 0x180c57b57: add r14, r11
    r14 = t224;

    // 0x180c57b5e: sub r11, r14
    r11 = v6816;

    // 0x180c57b6b: add rbp, r11
    rbp = t225;

    // 0x180c57b6e: mov r11, qword ptr [rsp + 0x40]
    r11 = v4665;

    // 0x180c57b7b: or r11, r8
    r11 = v6686;

    // 0x180c57b82: add rbx, rcx
    rbx = v6678;

    // 0x180c57b85: mov r13, qword ptr [rsp + 0x38]
    r13 = v2673;

    // 0x180c57b9b: mov r8, qword ptr [rsp + 0x68]
    r8 = v5487;

    // 0x180c57ba3: imul rcx, rdx
    rcx = v6902;

    // 0x180c57baa: mov rbx, r8
    rbx = v6914;

    // 0x180c57bb0: mov rax, rbx
    rax = v6924;

    // 0x180c57bb7: add r8, rax
    r8 = v6914;

    // 0x180c57bba: add rcx, rax
    rcx = v6910;

    // 0x180c57bbd: sub rbx, rax
    rbx = v6924;

    // 0x180c57bc3: mov rsi, r15
    rsi = v6654;

    // 0x180c57bca: add r8, rcx
    r8 = v6938;

    // 0x180c57bcd: sub rbx, rcx
    rbx = v6954;

    // 0x180c57bd4: add rbx, r8
    rbx = v6976;

    // 0x180c57bde: mov rax, qword ptr [rsp + 0x20]
    rax = v4745;

    // 0x180c57be3: mov r8, qword ptr [rsp + 0x80]
    r8 = v5500;

    // 0x180c57bfb: imul rcx, rdx
    rcx = v7029;

    // 0x180c57bff: mov r15, qword ptr [rsp + 0x100]
    r15 = v5513;

    // 0x180c57c0d: mov rbx, r15
    rbx = v7051;

    // 0x180c57c16: add rax, qword ptr [rsp + 0x110]
    rax = t226;

    // 0x180c57c22: sub rax, rcx
    rax = t227;

    // 0x180c57c25: sub rax, rbx
    rax = v7075;

    // 0x180c57c32: add rcx, rax
    rcx = t228;

    // 0x180c57c39: add rdx, rbx
    rdx = v7073;

    // 0x180c57c3c: sub r15, rbx
    r15 = v7051;

    // 0x180c57c3f: add rdx, rcx
    rdx = v7105;

    // 0x180c57c42: sub r15, rcx
    r15 = v7113;

    // 0x180c57c49: add r15, rdx
    r15 = v7121;

    // 0x180c57c53: mov rcx, qword ptr [rsp + 0x118]
    rcx = v2933;

    // 0x180c57c5b: mov rdx, qword ptr [rsp + 8]
    rdx = v6479;

    // 0x180c57c76: mov r11, qword ptr [rsp + 0x20]
    r11 = v4745;

    // 0x180c57c7e: mov rdx, rcx
    rdx = v7188;

    // 0x180c57c8e: add rcx, rax
    rcx = v7200;

    // 0x180c57ca4: mov rcx, qword ptr [rsp + 0x58]
    rcx = v5405;

    // 0x180c57cac: add r11, rax
    r11 = v7233;

    // 0x180c57cbc: add rax, r9
    rax = v7251;

    // 0x180c57cc6: add rdi, rcx
    rdi = v7231;

    // 0x180c57ccd: add rdi, qword ptr [rsp + 0x10]
    rdi = t229;

    // 0x180c57cd2: add rdi, r12
    rdi = v7294;

    // 0x180c57cd5: add rdi, r10
    rdi = v7302;

    // 0x180c57cd8: add rdi, r14
    rdi = v7310;

    // 0x180c57cdb: add rdi, rbp
    rdi = v7318;

    // 0x180c57ce8: add rax, rdi
    rax = t230;

    // 0x180c57ceb: add rax, qword ptr [rsp + 0x98]
    rax = t231;

    // 0x180c57cf3: mov r12, r13
    r12 = v6885;

    // 0x180c57cfd: pop rbp
    rbp = v2057;

    // 0x1803e2304: mov rsp, r12
    rsp = v7352;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5010;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5712;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5745;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5963;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5982;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6011;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6069;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6149;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6282;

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
    rax = v6456;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v7408;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7394;

    // 0x180185f57: mov r15, rcx
    r15 = v7394;

    // 0x180185f5a: imul r15, r14
    r15 = t232;

    // 0x180185f5e: mov r13, r15
    r13 = v7558;

    // 0x180185f61: shr r13, 0x20
    r13 = t233;

    // 0x180185f65: mov rbx, r15
    rbx = v7558;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t234;

    // 0x180185f6c: mov r12, r13
    r12 = v7564;

    // 0x180185f6f: mov ecx, ebx
    rcx = t235;

    // 0x180185f71: shr r12, cl
    r12 = t236;

    // 0x180185f74: xor r12, r15
    r12 = t237;

    // 0x180185f77: imul r12, r14
    r12 = t238;

    // 0x180185f7b: xor r12, rdi
    r12 = t239;

    // 0x180185f7e: shl rsi, 9
    rsi = t240;

    // 0x180185f82: or rsi, r8
    rsi = t241;

    // 0x180185f97: mov ecx, ebx
    rcx = t242;

    // 0x180185f99: shr r13, cl
    r13 = t243;

    // 0x180185f9c: xor r15, r13
    r15 = t244;

    // 0x180185f9f: imul r15, r14
    r15 = t245;

    // 0x180185fa3: xor r15, rdi
    r15 = t246;

    // 0x180185fb0: imul rax, r12
    rax = t247;

    // 0x180185fbb: neg rax
    rax = t248;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t249;

    // 0x180185fd7: neg rax
    rax = t250;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t251;

    // 0x180185ff3: neg rax
    rax = t252;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t253;

    // 0x18018600f: neg rax
    rax = t254;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t255;

    // 0x18018602e: xor r8, rdi
    r8 = t256;

    // 0x180186031: xor r8, rax
    r8 = t257;

    // 0x18018603e: imul rax, r12
    rax = t258;

    // 0x180186049: sub r9, rax
    r9 = t259;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee7f = t267;
    *(uint8_t*)0x7fff001fee7e = t268;
    *(uint8_t*)0x7fff001fee7d = t269;
    *(uint8_t*)0x7fff001fee7c = t270;
    *(uint8_t*)0x7fff001fee7b = t271;
    *(uint8_t*)0x7fff001fee7a = t272;
    *(uint8_t*)0x7fff001fee79 = t273;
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
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001feebf = t281;
    *(uint8_t*)0x7fff001feebe = t282;
    *(uint8_t*)0x7fff001feebd = t283;
    *(uint8_t*)0x7fff001feebc = t284;
    *(uint8_t*)0x7fff001feebb = t285;
    *(uint8_t*)0x7fff001feeba = t286;
    *(uint8_t*)0x7fff001feeb9 = t287;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t288;
    *(uint8_t*)0x7fff001feec6 = t289;
    *(uint8_t*)0x7fff001feec5 = t290;
    *(uint8_t*)0x7fff001feec4 = t291;
    *(uint8_t*)0x7fff001feec3 = t292;
    *(uint8_t*)0x7fff001feec2 = t293;
    *(uint8_t*)0x7fff001feec1 = t294;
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
    *(uint8_t*)0x7fff001feee7 = t295;
    *(uint8_t*)0x7fff001feee6 = t296;
    *(uint8_t*)0x7fff001feee5 = t297;
    *(uint8_t*)0x7fff001feee4 = t298;
    *(uint8_t*)0x7fff001feee3 = t299;
    *(uint8_t*)0x7fff001feee2 = t300;
    *(uint8_t*)0x7fff001feee1 = t301;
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
    *(uint8_t*)0x7fff001feeff = t302;
    *(uint8_t*)0x7fff001feefe = t303;
    *(uint8_t*)0x7fff001feefd = t304;
    *(uint8_t*)0x7fff001feefc = t305;
    *(uint8_t*)0x7fff001feefb = t306;
    *(uint8_t*)0x7fff001feefa = t307;
    *(uint8_t*)0x7fff001feef9 = t308;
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
    *(uint8_t*)0x7fff001fef0f = t309;
    *(uint8_t*)0x7fff001fef0e = t310;
    *(uint8_t*)0x7fff001fef0d = t311;
    *(uint8_t*)0x7fff001fef0c = t312;
    *(uint8_t*)0x7fff001fef0b = t313;
    *(uint8_t*)0x7fff001fef0a = t314;
    *(uint8_t*)0x7fff001fef09 = t315;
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
    *(uint8_t*)0x7fff001fef37 = t316;
    *(uint8_t*)0x7fff001fef36 = t317;
    *(uint8_t*)0x7fff001fef35 = t318;
    *(uint8_t*)0x7fff001fef34 = t319;
    *(uint8_t*)0x7fff001fef33 = t320;
    *(uint8_t*)0x7fff001fef32 = t321;
    *(uint8_t*)0x7fff001fef31 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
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
    *(uint8_t*)0x7fff001fef7f = t330;
    *(uint8_t*)0x7fff001fef7e = t331;
    *(uint8_t*)0x7fff001fef7d = t332;
    *(uint8_t*)0x7fff001fef7c = t333;
    *(uint8_t*)0x7fff001fef7b = t334;
    *(uint8_t*)0x7fff001fef7a = t335;
    *(uint8_t*)0x7fff001fef79 = t336;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t337;
    *(uint8_t*)0x7fff001fefbe = t338;
    *(uint8_t*)0x7fff001fefbd = t339;
    *(uint8_t*)0x7fff001fefbc = t340;
    *(uint8_t*)0x7fff001fefbb = t341;
    *(uint8_t*)0x7fff001fefba = t342;
    *(uint8_t*)0x7fff001fefb9 = t343;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c5d1c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021410c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021411a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18021412c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18021413e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180214153: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180c56e1b: push rbp
    *(uint8_t*)0x7fff001fee37 = t337;
    *(uint8_t*)0x7fff001fee36 = t338;
    *(uint8_t*)0x7fff001fee35 = t339;
    *(uint8_t*)0x7fff001fee34 = t340;
    *(uint8_t*)0x7fff001fee33 = t341;
    *(uint8_t*)0x7fff001fee32 = t342;
    *(uint8_t*)0x7fff001fee31 = t343;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c56e86: mov qword ptr [rsp + 0x118], r8
    *(uint8_t*)0x7fff001fee2f = 0xa4;
    *(uint8_t*)0x7fff001fee2e = 0xb4;
    *(uint8_t*)0x7fff001fee2d = 0xfd;
    *(uint8_t*)0x7fff001fee2c = 0xaf;
    *(uint8_t*)0x7fff001fee2b = 0x7a;
    *(uint8_t*)0x7fff001fee2a = 0x45;
    *(uint8_t*)0x7fff001fee29 = 0x47;
    *(uint64_t*)0x7fff001fee28 = v2933;

    // 0x180c56f57: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe579c1c47feaff0f;

    // 0x180c56f64: mov qword ptr [rsp], rdx
    *(uint64_t*)0x7fff001fed10 = v3183;

    // 0x180c56f80: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1233f42a267902e9;

    // 0x180c56f86: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fed20 = v3224;

    // 0x180c56f97: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1233f42a267902ea;

    // 0x180c56fb1: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3269;

    // 0x180c57034: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3428;

    // 0x180c5707d: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed18 = v3515;

    // 0x180c57092: mov qword ptr [rsp + 0x60], rbx
    *(uint8_t*)0x7fff001fed77 = t344;
    *(uint8_t*)0x7fff001fed76 = t345;
    *(uint8_t*)0x7fff001fed75 = t346;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint8_t*)0x7fff001fed73 = t348;
    *(uint8_t*)0x7fff001fed72 = t349;
    *(uint8_t*)0x7fff001fed71 = t350;
    *(uint64_t*)0x7fff001fed70 = v3149;

    // 0x180c570cd: mov qword ptr [rsp + 0x18], r10
    *(uint64_t*)0x7fff001fed28 = v3615;

    // 0x180c570e0: and ecx, esi
    *(bytes<0>*)<sym> = t351;

    // 0x180c570e5: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fed67 = t352;
    *(uint8_t*)0x7fff001fed66 = t353;
    *(uint8_t*)0x7fff001fed65 = t354;
    *(uint8_t*)0x7fff001fed64 = t355;
    *(uint8_t*)0x7fff001fed63 = t356;
    *(uint8_t*)0x7fff001fed62 = t357;
    *(uint8_t*)0x7fff001fed61 = t358;
    *(uint64_t*)0x7fff001fed60 = v3647;

    // 0x180c5713c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfc8020b64c883902;

    // 0x180c57149: mov qword ptr [rsp + 0x38], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180c5720a: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fed87 = t359;
    *(uint8_t*)0x7fff001fed86 = t360;
    *(uint8_t*)0x7fff001fed85 = t361;
    *(uint8_t*)0x7fff001fed84 = t362;
    *(uint8_t*)0x7fff001fed83 = t363;
    *(uint8_t*)0x7fff001fed82 = t364;
    *(uint8_t*)0x7fff001fed81 = t365;
    *(uint64_t*)0x7fff001fed80 = v3795;

    // 0x180c57241: mov qword ptr [rsp + 0x30], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4067;

    // 0x180c5728b: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4157;

    // 0x180c5729a: mov qword ptr [rsp + 0x110], r10
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
    *(uint64_t*)0x7fff001fee20 = v4186;

    // 0x180c572c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbb0d9b5b3574eaac;

    // 0x180c57379: mov qword ptr [rsp + 0x78], r15
    *(uint8_t*)0x7fff001fed8f = 0x70;
    *(uint8_t*)0x7fff001fed8e = 0x2f;
    *(uint8_t*)0x7fff001fed8d = 0x52;
    *(uint8_t*)0x7fff001fed8c = 0xce;
    *(uint8_t*)0x7fff001fed8b = 0xec;
    *(uint8_t*)0x7fff001fed8a = 0x70;
    *(uint8_t*)0x7fff001fed89 = 0x97;
    *(uint64_t*)0x7fff001fed88 = v3205;

    // 0x180c57387: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4253;

    // 0x180c573ae: mov qword ptr [rsp + 0x88], rbp
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4502;

    // 0x180c573ca: mov qword ptr [rsp + 0xf8], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4255;

    // 0x180c57404: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x22b0fe5e6dde0978;

    // 0x180c57441: mov qword ptr [rsp + 0x108], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0xd8;
    *(uint8_t*)0x7fff001fee1d = 0x37;
    *(uint8_t*)0x7fff001fee1c = 0x65;
    *(uint8_t*)0x7fff001fee1b = 0x3b;
    *(uint8_t*)0x7fff001fee1a = 0x87;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint64_t*)0x7fff001fee18 = v4683;

    // 0x180c5746b: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed37 = 0x64;
    *(uint8_t*)0x7fff001fed36 = 0xb;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0x94;
    *(uint8_t*)0x7fff001fed33 = 0xf8;
    *(uint8_t*)0x7fff001fed32 = 0x34;
    *(uint8_t*)0x7fff001fed31 = 0xb;
    *(uint64_t*)0x7fff001fed30 = v4745;

    // 0x180c5748a: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fedaf = t373;
    *(uint8_t*)0x7fff001fedae = t374;
    *(uint8_t*)0x7fff001fedad = t375;
    *(uint8_t*)0x7fff001fedac = t376;
    *(uint8_t*)0x7fff001fedab = t377;
    *(uint8_t*)0x7fff001fedaa = t378;
    *(uint8_t*)0x7fff001feda9 = t379;
    *(uint64_t*)0x7fff001feda8 = v4788;

    // 0x180c5749d: mov qword ptr [rsp + 0xe0], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4816;

    // 0x180c574c3: mov qword ptr [rsp + 0x40], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4665;

    // 0x180c574cb: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fedef = t380;
    *(uint8_t*)0x7fff001fedee = t381;
    *(uint8_t*)0x7fff001feded = t382;
    *(uint8_t*)0x7fff001fedec = t383;
    *(uint8_t*)0x7fff001fedeb = t356;
    *(uint8_t*)0x7fff001fedea = t357;
    *(uint8_t*)0x7fff001fede9 = t358;
    *(uint64_t*)0x7fff001fede8 = v4881;

    // 0x180c5753a: mov qword ptr [rsp + 0xe8], rdi
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v4988;

    // 0x180c575c6: mov eax, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x180c575c9: or eax, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x180c575cb: lea edx, [r9 + rcx]
    *(bytes<0>*)<sym> = t393;

    // 0x180c575d2: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v5146;

    // 0x180c575dd: sub edx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x180c575e8: mov qword ptr [rsp + 0xb0], r10
    *(uint8_t*)0x7fff001fedc7 = t402;
    *(uint8_t*)0x7fff001fedc6 = t403;
    *(uint8_t*)0x7fff001fedc5 = t404;
    *(uint8_t*)0x7fff001fedc4 = t405;
    *(uint8_t*)0x7fff001fedc3 = t406;
    *(uint8_t*)0x7fff001fedc2 = t407;
    *(uint8_t*)0x7fff001fedc1 = t408;
    *(uint64_t*)0x7fff001fedc0 = v5186;

    // 0x180c575f5: mov ecx, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x180c575f8: and ecx, esi
    *(bytes<0>*)<sym> = t409;

    // 0x180c575fa: and r15d, esi
    *(bytes<0>*)<sym> = t410;

    // 0x180c575fd: and edx, esi
    *(bytes<0>*)<sym> = t411;

    // 0x180c575ff: shr edi, 0x1f
    *(bytes<0>*)<sym> = t412;

    // 0x180c57606: mov ebx, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x180c57609: and ebx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x180c5760b: lea r13d, [rdi + r9]
    *(bytes<0>*)<sym> = t415;

    // 0x180c5760f: or r9d, edi
    *(bytes<0>*)<sym> = t416;

    // 0x180c57614: cmp ecx, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x180c5761c: cmp edx, r15d
    *(bytes<0>*)<sym> = t418;

    // 0x180c57622: add r13d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x180c57628: and r15d, esi
    *(bytes<0>*)<sym> = t420;

    // 0x180c5762b: sub r13d, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x180c5762e: sub r13d, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x180c57631: and esi, r13d
    *(bytes<0>*)<sym> = t423;

    // 0x180c5763b: cmp ebx, r15d
    *(bytes<0>*)<sym> = t424;

    // 0x180c57641: add edi, eax
    *(bytes<0>*)<sym> = t425;

    // 0x180c5764c: cmp esi, r15d
    *(bytes<0>*)<sym> = t426;

    // 0x180c57659: mov qword ptr [rsp + 0x58], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v5405;

    // 0x180c57673: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v5422;

    // 0x180c57683: mov qword ptr [rsp + 0xa8], rsi
    *(uint8_t*)0x7fff001fedbf = t434;
    *(uint8_t*)0x7fff001fedbe = t435;
    *(uint8_t*)0x7fff001fedbd = t436;
    *(uint8_t*)0x7fff001fedbc = t437;
    *(uint8_t*)0x7fff001fedbb = t438;
    *(uint8_t*)0x7fff001fedba = t439;
    *(uint8_t*)0x7fff001fedb9 = t440;
    *(uint64_t*)0x7fff001fedb8 = v5435;

    // 0x180c57693: mov qword ptr [rsp + 0xc0], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5448;

    // 0x180c576a3: mov qword ptr [rsp + 0xc8], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5461;

    // 0x180c576b3: mov qword ptr [rsp + 0xd0], rsi
    *(uint8_t*)0x7fff001fede7 = 0x3c;
    *(uint8_t*)0x7fff001fede6 = 0xad;
    *(uint8_t*)0x7fff001fede5 = 0xf5;
    *(uint8_t*)0x7fff001fede4 = 0x9b;
    *(uint8_t*)0x7fff001fede3 = 0x3;
    *(uint8_t*)0x7fff001fede2 = 0x7f;
    *(uint8_t*)0x7fff001fede1 = 0x80;
    *(uint64_t*)0x7fff001fede0 = v5474;

    // 0x180c576c3: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0x5;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0x81;
    *(uint8_t*)0x7fff001fed7b = 0xe1;
    *(uint8_t*)0x7fff001fed7a = 0x1c;
    *(uint8_t*)0x7fff001fed79 = 0x3b;
    *(uint64_t*)0x7fff001fed78 = v5487;

    // 0x180c576d0: mov qword ptr [rsp + 0x80], rsi
    *(uint8_t*)0x7fff001fed97 = 0x4;
    *(uint8_t*)0x7fff001fed96 = 0xb6;
    *(uint8_t*)0x7fff001fed95 = 0xc7;
    *(uint8_t*)0x7fff001fed94 = 0x26;
    *(uint8_t*)0x7fff001fed93 = 0x49;
    *(uint8_t*)0x7fff001fed92 = 0x3e;
    *(uint8_t*)0x7fff001fed91 = 0xb8;
    *(uint64_t*)0x7fff001fed90 = v5500;

    // 0x180c576e0: mov qword ptr [rsp + 0x100], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5513;

    // 0x180c576f0: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t441;
    *(uint8_t*)0x7fff001fee46 = t442;
    *(uint8_t*)0x7fff001fee45 = t443;
    *(uint8_t*)0x7fff001fee44 = t444;
    *(uint8_t*)0x7fff001fee43 = t445;
    *(uint8_t*)0x7fff001fee42 = t446;
    *(uint8_t*)0x7fff001fee41 = t447;
    *(uint64_t*)0x7fff001fee40 = v5526;

    // 0x180c576f7: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
    *(uint64_t*)0x7fff001fee48 = v5010;

    // 0x180c576fc: add r9d, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x180c576ff: neg r9d
    *(bytes<0>*)<sym> = t456;

    // 0x180c57702: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t457;

    // 0x180c57721: movzx eax, al
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x180c57743: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed18 = v5641;

    // 0x180c57770: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t460;
    *(uint8_t*)0x7fff001fee7e = t461;
    *(uint8_t*)0x7fff001fee7d = t462;
    *(uint8_t*)0x7fff001fee7c = t463;
    *(uint8_t*)0x7fff001fee7b = t464;
    *(uint8_t*)0x7fff001fee7a = t465;
    *(uint8_t*)0x7fff001fee79 = t466;
    *(uint64_t*)0x7fff001fee78 = v5712;

    // 0x180c57784: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t467;
    *(uint8_t*)0x7fff001feebe = t468;
    *(uint8_t*)0x7fff001feebd = t469;
    *(uint8_t*)0x7fff001feebc = t470;
    *(uint8_t*)0x7fff001feebb = t471;
    *(uint8_t*)0x7fff001feeba = t472;
    *(uint8_t*)0x7fff001feeb9 = t473;
    *(uint64_t*)0x7fff001feeb8 = v5745;

    // 0x180c5781f: mov qword ptr [rsp + 0x18], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5928;

    // 0x180c57837: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t474;
    *(uint8_t*)0x7fff001feec6 = t475;
    *(uint8_t*)0x7fff001feec5 = t476;
    *(uint8_t*)0x7fff001feec4 = t477;
    *(uint8_t*)0x7fff001feec3 = t478;
    *(uint8_t*)0x7fff001feec2 = t479;
    *(uint8_t*)0x7fff001feec1 = t480;
    *(uint64_t*)0x7fff001feec0 = v5963;

    // 0x180c57847: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t481;
    *(uint8_t*)0x7fff001feee6 = t482;
    *(uint8_t*)0x7fff001feee5 = t483;
    *(uint8_t*)0x7fff001feee4 = t484;
    *(uint8_t*)0x7fff001feee3 = t485;
    *(uint8_t*)0x7fff001feee2 = t486;
    *(uint8_t*)0x7fff001feee1 = t487;
    *(uint64_t*)0x7fff001feee0 = v5982;

    // 0x180c57875: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t488;
    *(uint8_t*)0x7fff001feefe = t489;
    *(uint8_t*)0x7fff001feefd = t490;
    *(uint8_t*)0x7fff001feefc = t491;
    *(uint8_t*)0x7fff001feefb = t492;
    *(uint8_t*)0x7fff001feefa = t493;
    *(uint8_t*)0x7fff001feef9 = t494;
    *(uint64_t*)0x7fff001feef8 = v6011;

    // 0x180c57890: mov ecx, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x180c578a8: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t496;
    *(uint8_t*)0x7fff001fef0e = t497;
    *(uint8_t*)0x7fff001fef0d = t498;
    *(uint8_t*)0x7fff001fef0c = t499;
    *(uint8_t*)0x7fff001fef0b = t500;
    *(uint8_t*)0x7fff001fef0a = t501;
    *(uint8_t*)0x7fff001fef09 = t502;
    *(uint64_t*)0x7fff001fef08 = v6069;

    // 0x180c578df: movzx ecx, dl
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x180c578ec: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t505;
    *(uint8_t*)0x7fff001fef36 = t506;
    *(uint8_t*)0x7fff001fef35 = t507;
    *(uint8_t*)0x7fff001fef34 = t508;
    *(uint8_t*)0x7fff001fef33 = t509;
    *(uint8_t*)0x7fff001fef32 = t510;
    *(uint8_t*)0x7fff001fef31 = t511;
    *(uint64_t*)0x7fff001fef30 = v6149;

    // 0x180c5795c: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t512;
    *(uint8_t*)0x7fff001fef66 = t513;
    *(uint8_t*)0x7fff001fef65 = t514;
    *(uint8_t*)0x7fff001fef64 = t515;
    *(uint8_t*)0x7fff001fef63 = t516;
    *(uint8_t*)0x7fff001fef62 = t517;
    *(uint8_t*)0x7fff001fef61 = t518;
    *(uint64_t*)0x7fff001fef60 = v6282;

    // 0x180c579be: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6376;

    // 0x180c579c6: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6368;

    // 0x180c57a16: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
    *(uint64_t*)0x7fff001fefb0 = v6456;

    // 0x180c57a2c: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed1f = 0x9b;
    *(uint8_t*)0x7fff001fed1e = 0xf4;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x6b;
    *(uint8_t*)0x7fff001fed1b = 0x7;
    *(uint8_t*)0x7fff001fed1a = 0xcb;
    *(uint8_t*)0x7fff001fed19 = 0xf4;
    *(uint64_t*)0x7fff001fed18 = v6479;

    // 0x180c57aff: mov qword ptr [rsp], r10
    *(uint8_t*)0x7fff001fed17 = 0x9e;
    *(uint8_t*)0x7fff001fed16 = 0xde;
    *(uint8_t*)0x7fff001fed15 = 0x32;
    *(uint8_t*)0x7fff001fed14 = 0x45;
    *(uint8_t*)0x7fff001fed13 = 0x71;
    *(uint8_t*)0x7fff001fed12 = 0x5a;
    *(uint8_t*)0x7fff001fed11 = 0x76;
    *(uint64_t*)0x7fff001fed10 = v6720;

    // 0x180c57b1a: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed27 = t526;
    *(uint8_t*)0x7fff001fed26 = t527;
    *(uint8_t*)0x7fff001fed25 = t528;
    *(uint8_t*)0x7fff001fed24 = t529;
    *(uint8_t*)0x7fff001fed23 = t530;
    *(uint8_t*)0x7fff001fed22 = t531;
    *(uint8_t*)0x7fff001fed21 = t532;
    *(uint64_t*)0x7fff001fed20 = v6755;

    // 0x180c57b8a: mov qword ptr [r13 + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v6877;

    // 0x180c57bd7: mov qword ptr [r13 + 0x1a0], rbx
    *(uint64_t*)0x7fff001fefe0 = v6996;

    // 0x180c57c4c: mov qword ptr [r13 + 0x1a8], r15
    *(uint64_t*)0x7fff001fefe8 = v7141;

    // 0x180c57c91: mov qword ptr [r13 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7208;

    // 0x180c57cbf: mov qword ptr [r13 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v7259;

    // 0x1803e2307: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1803e230c;

    // 0x1803e2314: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1803e2319;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t533;
    *(uint8_t*)0x7fff001feff6 = t534;
    *(uint8_t*)0x7fff001feff5 = t535;
    *(uint8_t*)0x7fff001feff4 = t536;
    *(uint8_t*)0x7fff001feff3 = t537;
    *(uint8_t*)0x7fff001feff2 = t538;
    *(uint8_t*)0x7fff001feff1 = t539;
    *(uint64_t*)0x7fff001feff0 = v7402;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t540;
    *(uint8_t*)0x7fff001fefee = t541;
    *(uint8_t*)0x7fff001fefed = t542;
    *(uint8_t*)0x7fff001fefec = t543;
    *(uint8_t*)0x7fff001fefeb = t544;
    *(uint8_t*)0x7fff001fefea = t545;
    *(uint8_t*)0x7fff001fefe9 = t546;
    *(uint64_t*)0x7fff001fefe8 = v7406;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t547;
    *(uint8_t*)0x7fff001fefe6 = t548;
    *(uint8_t*)0x7fff001fefe5 = t549;
    *(uint8_t*)0x7fff001fefe4 = t550;
    *(uint8_t*)0x7fff001fefe3 = t551;
    *(uint8_t*)0x7fff001fefe2 = t552;
    *(uint8_t*)0x7fff001fefe1 = t553;
    *(uint64_t*)0x7fff001fefe0 = v7426;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7416;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t554;
    *(uint8_t*)0x7fff001fefd6 = t555;
    *(uint8_t*)0x7fff001fefd5 = t556;
    *(uint8_t*)0x7fff001fefd4 = t557;
    *(uint8_t*)0x7fff001fefd3 = t558;
    *(uint8_t*)0x7fff001fefd2 = t559;
    *(uint8_t*)0x7fff001fefd1 = t560;
    *(uint64_t*)0x7fff001fefd0 = v7422;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t561;
    *(uint8_t*)0x7fff001fefce = t562;
    *(uint8_t*)0x7fff001fefcd = t563;
    *(uint8_t*)0x7fff001fefcc = t564;
    *(uint8_t*)0x7fff001fefcb = t565;
    *(uint8_t*)0x7fff001fefca = t566;
    *(uint8_t*)0x7fff001fefc9 = t567;
    *(uint64_t*)0x7fff001fefc8 = v7380;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t568;
    *(uint8_t*)0x7fff001fefc6 = t569;
    *(uint8_t*)0x7fff001fefc5 = t570;
    *(uint8_t*)0x7fff001fefc4 = t571;
    *(uint8_t*)0x7fff001fefc3 = t572;
    *(uint8_t*)0x7fff001fefc2 = t573;
    *(uint8_t*)0x7fff001fefc1 = t574;
    *(uint64_t*)0x7fff001fefc0 = v7414;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t575;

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
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;
```
