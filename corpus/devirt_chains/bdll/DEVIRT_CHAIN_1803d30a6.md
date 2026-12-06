# Devirtualized pseudocode — chain bdll_1803d30a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d30a6` |
| seed | `0x76753f487fcc9468` |
| insns_emulated | `4000` |
| expected_insns | `784` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15fecebbe888d1c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 774 |
| raw mem_writes | 7521 |
| stmts after lifting | 8295 |
| constant-only writes before fold | 7178 |
| constant-only writes after fold  | 7178 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 6671 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x175bd992931
   rdx = 0x6287f
   r12 = 0xfe3cfff
   r13 = 0x15fecebbe888b98c
   rsp = 0x7fff001fef28
   rip = 0x15fecebbe888d1c2
```

## CSE common sub-expressions

```
    t1 = (v3049 ^ v3047)
    t2 = (v3051 * v3047)
    t3 = (v3062 >> 0x3c)
    t4 = (v3071 >> 0x20)
    t5 = (v3073 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
    t6 = (v3080 ^ v3058)
    t7 = (v3098 ^ v3096)
    t8 = (v3100 * v3096)
    t9 = (v3111 >> 0x3c)
   t10 = (v3120 >> 0x20)
   t11 = (v3122 >> (zext<64>(extract<7:0>(v3113)) & 0x3f))
   t12 = (v3094 * v3047)
   t13 = (v3129 ^ v3107)
   t14 = (v3140 * v3096)
   t15 = (v3147 ^ v3136)
   t16 = concat(0x0, ((v3173 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3177)
   t18 = (v3189 ^ v3187)
   t19 = (v3191 * v3187)
   t20 = (v3202 >> 0x3c)
   t21 = (v3211 >> 0x20)
   t22 = (v3213 >> (zext<64>(extract<7:0>(v3204)) & 0x3f))
   t23 = (v3220 ^ v3198)
   t24 = (v3227 * v3187)
   t25 = (v3234 ^ v3136)
   t26 = concat(extract<63:8>(v3136), ((v3266 == 1) ? 0x1 : 0x0))
   t27 = (v3276 ^ v3274)
   t28 = (v3278 * v3274)
   t29 = (v3289 >> 0x3c)
   t30 = (v3298 >> 0x20)
   t31 = (v3300 >> (zext<64>(extract<7:0>(v3291)) & 0x3f))
   t32 = (v3307 ^ v3285)
   t33 = (v3314 * v3274)
   t34 = zext<?>(v3325)
   t35 = concat(extract<63:8>(v3326), (((v3266 == 1) ? 0x1 : 0x0) & ((v3173 == 1) ? 0x1 : 0x0)))
   t36 = (v3321 ^ v3245)
   t37 = concat(0x0, ((v3357 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3361)
   t39 = (v3375 ^ v3373)
   t40 = (v3379 * v3373)
   t41 = (v3390 >> 0x3c)
   t42 = (v3399 >> 0x20)
   t43 = (v3401 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t44 = (v3417 ^ v3415)
   t45 = (v3419 * v3415)
   t46 = (v3430 >> 0x3c)
   t47 = (v3439 >> 0x20)
   t48 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t49 = (v3408 ^ v3386)
   t50 = (v3455 * v3373)
   t51 = (v3448 ^ v3426)
   t52 = (v3466 * v3415)
   t53 = zext<?>(v3478)
   t54 = zext<?>(v3481)
   t55 = (v3473 ^ v3462)
   t56 = (v3531 ^ v3524)
   t57 = concat(extract<63:8>(v3426), ((v3538 == 1) ? 0x1 : 0x0))
   t58 = (v3570 ^ v3557)
   t59 = (v3572 * v3557)
   t60 = (v3583 >> 0x3c)
   t61 = (v3592 >> 0x20)
   t62 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t63 = (v3601 ^ v3579)
   t64 = (v3608 * v3557)
   t65 = (v3615 ^ v3462)
   t66 = (v3637 ^ v3619)
   t67 = concat(0x0, ((v3651 == 1) ? 0x1 : 0x0))
   t68 = (v3681 ^ v3679)
   t69 = (v3683 * v3679)
   t70 = (v3694 >> 0x3c)
   t71 = (v3703 >> 0x20)
   t72 = (v3705 >> (zext<64>(extract<7:0>(v3696)) & 0x3f))
   t73 = (v3712 ^ v3690)
   t74 = (v3719 * v3679)
   t75 = zext<?>(v3730)
   t76 = concat(extract<63:8>(v3731), (((v3538 == 1) ? 0x1 : 0x0) & ((v3651 == 1) ? 0x1 : 0x0)))
   t77 = concat(extract<63:8>(v3731), ((((v3538 == 1) ? 0x1 : 0x0) & ((v3651 == 1) ? 0x1 : 0x0)) & 0x1))
   t78 = (v3726 ^ v3462)
   t79 = (v3754 ^ v3747)
   t80 = concat(0x0, ((v3768 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v3783)
   t82 = (v3795 ^ v3793)
   t83 = (v3797 * v3793)
   t84 = (v3808 >> 0x3c)
   t85 = (v3817 >> 0x20)
   t86 = (v3819 >> (zext<64>(extract<7:0>(v3810)) & 0x3f))
   t87 = (v3835 ^ v3833)
   t88 = (v3837 * v3833)
   t89 = (v3848 >> 0x3c)
   t90 = (v3857 >> 0x20)
   t91 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t92 = (v3826 ^ v3804)
   t93 = (v3873 * v3793)
   t94 = (v3866 ^ v3844)
   t95 = (v3886 * v3833)
   t96 = zext<?>(v3898)
   t97 = zext<?>(v3901)
   t98 = (v3893 ^ v3884)
   t99 = concat(extract<63:8>(v3933), ((v3950 == 1) ? 0x1 : 0x0))
  t100 = (v3971 ^ v3958)
  t101 = (v3973 * v3958)
  t102 = (v3984 >> 0x3c)
  t103 = (v3993 >> 0x20)
  t104 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
  t105 = (v4002 ^ v3980)
  t106 = (v4009 * v3958)
  t107 = (v4016 ^ v3940)
  t108 = concat(extract<63:8>(v3747), ((v4046 == 1) ? 0x1 : 0x0))
  t109 = (v3045 ^ v4054)
  t110 = (v4056 * v4054)
  t111 = (v4067 >> 0x3c)
  t112 = (v4076 >> 0x20)
  t113 = (v4078 >> (zext<64>(extract<7:0>(v4069)) & 0x3f))
  t114 = (v4085 ^ v4063)
  t115 = (v4092 * v4054)
  t116 = (v4099 ^ v3940)
  t117 = concat(0x6c8ee74e729d13, ((v4118 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v4126)
  t119 = concat(extract<63:8>(v4127), (((v4046 == 1) ? 0x1 : 0x0) & ((v3950 == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v4127), ((((v4046 == 1) ? 0x1 : 0x0) & ((v3950 == 1) ? 0x1 : 0x0)) & ((v4118 == 1) ? 0x1 : 0x0)))
  t121 = zext<?>(v4144)
  t122 = (v4209 | v4196)
  t123 = (v4211 | v3909)
  t124 = (v4232 * v4225)
  t125 = (v4238 + v4234)
  t126 = (v4240 * v2057)
  t127 = (v4355 - v4353)
  t128 = (v4390 - v4353)
  t129 = (v4392 - v4367)
  t130 = (v4408 + v4400)
  t131 = (v4367 + v4353)
  t132 = (v4741 - v4734)
  t133 = (v4751 + v4743)
  t134 = (v4380 - v4353)
  t135 = (v4770 + v4763)
  t136 = (v4778 - v4734)
  t137 = (v4792 - v4788)
  t138 = (v4808 + v4800)
  t139 = (v4734 + v4353)
  t140 = (v4818 + v4788)
  t141 = (v4357 - v4910)
  t142 = (v4925 + v4917)
  t143 = (v4910 + v4353)
  t144 = (v4935 + v4943)
  t145 = (v4985 ^ v4981)
  t146 = (v4987 * v4981)
  t147 = (v4998 >> 0x3c)
  t148 = (v5007 >> 0x20)
  t149 = (v5009 >> (zext<64>(extract<7:0>(v5000)) & 0x3f))
  t150 = (v5016 ^ v4994)
  t151 = (v5023 * v4981)
  t152 = (v5030 ^ v3136)
  t153 = (v5045 ^ v5041)
  t154 = (v5047 * v5041)
  t155 = (v5058 >> 0x3c)
  t156 = (v5067 >> 0x20)
  t157 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
  t158 = (v5083 + v5034)
  t159 = (v5076 ^ v5054)
  t160 = (v5093 * v5041)
  t161 = (v5100 ^ v3462)
  t162 = (v5085 * v3482)
  t163 = (v5126 - v5122)
  t164 = (v5138 + v5122)
  t165 = (v5150 - v5142)
  t166 = (v5160 + v5152)
  t167 = (v5162 * v5170)
  t168 = (v5176 - v5142)
  t169 = (v5178 - v5172)
  t170 = (v5196 ^ v5194)
  t171 = (v5198 * v5194)
  t172 = (v5209 >> 0x3c)
  t173 = (v5218 >> 0x20)
  t174 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
  t175 = (v5227 ^ v5205)
  t176 = (v5234 * v5194)
  t177 = (v5241 ^ v3940)
  t178 = (v5256 - v5142)
  t179 = (v5258 - v5172)
  t180 = (v5282 + v5274)
  t181 = (v5142 + v4506)
  t182 = (v5292 + v5172)
  t183 = (v5316 + v5308)
  t184 = (v5358 - v5351)
  t185 = (v5368 + v5360)
  t186 = (v5378 | v3533)
  t187 = (v5380 | v3763)
  t188 = concat(0xf8ac59, ((v5416 == 0) ? 0x1 : 0x0))
  t189 = concat(0xf8ac59, (((v5416 == 0) ? 0x1 : 0x0) & 0xae))
  t190 = zext<?>(v5435)
  t191 = (v5440 * v5370)
  t192 = (v5453 + v5447)
  t193 = (v5471 - v5469)
  t194 = (v5481 | v5136)
  t195 = (v5485 * v5473)
  t196 = (v5498 - v5469)
  t197 = (v5469 + v5492)
  t198 = (v5505 - v5492)
  t199 = (v5529 + v5521)
  t200 = (v5562 - v5568)
  t201 = (v5570 + v5553)
  t202 = (v5586 + v5578)
  t203 = (v5564 - v5568)
  t204 = (v5600 - v5596)
  t205 = (v5616 + v5608)
  t206 = (v5618 * v5170)
  t207 = (v5626 + v5596)
  t208 = (v5568 + v5630)
  t209 = -(v5630)
  t210 = zext<?>(v5670)
  t211 = zext<?>(v5673)
  t212 = zext<?>(v5681)
  t213 = zext<?>(v5690)
  t214 = zext<?>(v5695)
  t215 = zext<?>(v5703)
  t216 = zext<?>(v5712)
  t217 = zext<?>(v5721)
  t218 = zext<?>(v5730)
  t219 = (v5738 >> 0x16)
  t220 = (v5747 >> 0x15)
  t221 = zext<?>(v5756)
  t222 = concat(0x0, ((v5773 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((~(v5790) & ~(v5794)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v5798)
  t225 = zext<?>(v5809)
  t226 = zext<?>(v5814)
  t227 = zext<?>(v5822)
  t228 = zext<?>(v5831)
  t229 = zext<?>(v5840)
  t230 = (v5832 << 0x16)
  t231 = (v5731 | v5848)
  t232 = (v5862 >> 0x2c)
  t233 = (v5668 >> 0x2b)
  t234 = zext<?>(v5878)
  t235 = concat(0x0, ((v5898 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v5902)
  t237 = concat(0x0, ((v5921 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v5929)
  t239 = zext<?>(v5937)
  t240 = zext<?>(v5945)
  t241 = concat(0x0, ((v5966 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v5970)
  t243 = concat(0x0, (((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v6045)
  t245 = zext<?>(v6053)
  t246 = zext<?>(v6062)
  t247 = zext<?>(v6071)
  t248 = (v6080 & v5855)
  t249 = zext<?>(v6089)
  t250 = (v6090 << 0x2c)
  t251 = (v6082 | v6098)
  t252 = (v6112 * v6105)
  t253 = (v6105 - v6118)
  t254 = (v6114 - v6118)
  t255 = (v6134 - v6130)
  t256 = (v6142 * v6150)
  t257 = (v6152 + v6130)
  t258 = (v6164 * v6118)
  t259 = (v6118 + v6156)
  t260 = (v6166 - v6156)
  t261 = -(v6200)
  t262 = concat(extract<63:8>(v6156), 0xae)
  t263 = concat(extract<63:8>(v6156), 0xaf)
  t264 = concat(extract<63:8>(v6291), ((v4118 == 1) ? 0x1 : 0x0))
  t265 = concat(extract<63:8>(v6291), (((v4118 == 1) ? 0x1 : 0x0) & ((v4046 == 1) ? 0x1 : 0x0)))
  t266 = concat(extract<63:8>(v6291), ((((v4118 == 1) ? 0x1 : 0x0) & ((v4046 == 1) ? 0x1 : 0x0)) & ((v3950 == 1) ? 0x1 : 0x0)))
  t267 = zext<?>(v6320)
  t268 = zext<?>(v6333)
  t269 = zext<?>(v6368)
  t270 = concat(extract<63:8>(v6369), (((v3357 == 1) ? 0x1 : 0x0) & ((v3266 == 1) ? 0x1 : 0x0)))
  t271 = zext<?>(v6379)
  t272 = zext<?>(v6382)
  t273 = zext<?>(v6385)
  t274 = zext<?>(v6393)
  t275 = zext<?>(v6408)
  t276 = concat(extract<63:8>(v6409), (((v3768 == 1) ? 0x1 : 0x0) & ((v3538 == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, (0x1 & (((v3768 == 1) ? 0x1 : 0x0) & ((v3538 == 1) ? 0x1 : 0x0))))
  t278 = zext<?>(v6428)
  t279 = zext<?>(v6433)
  t280 = zext<?>(v6441)
  t281 = (v6442 * v4286)
  t282 = extract<127:64>((zext<?>(v6442) * 0xe2e842eff2bf2eb6))
  t283 = (v6456 * v6449)
  t284 = (v6452 + v6458)
  t285 = (v6451 + v4453)
  t286 = (v6462 + zext<?>(v6472))
  t287 = (v6512 * v6150)
  t288 = (v6524 - v6520)
  t289 = (v5245 - v6520)
  t290 = (v6554 + v6546)
  t291 = (v6520 + v6510)
  t292 = (v6580 + v6572)
  t293 = (v6615 + v5104)
  t294 = (v6642 * v6644)
  t295 = (v6650 * v6644)
  t296 = (v6656 + v6652)
  t297 = (v6652 - v6666)
  t298 = (v6678 + v6670)
  t299 = (v6680 * v6150)
  t300 = (v6670 - v6688)
  t301 = (v6700 + v6692)
  t302 = (v6646 + v4532)
  t303 = (v6726 + v6666)
  t304 = (v6734 + v6688)
  t305 = (v6766 + v6758)
  t306 = (v6768 + v5995)
  t307 = zext<?>(v6868)
  t308 = (v7021 * v7019)
  t309 = (v7027 >> 0x20)
  t310 = (v7036 >> 0x3c)
  t311 = (v7029 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t312 = (v7045 ^ v7023)
  t313 = (v7052 * v7019)
  t314 = (v7059 ^ v6838)
  t315 = (0xe58 + v7015)
  t316 = zext<?>(v7083)
  t317 = zext<?>(v7088)
  t318 = (v7096 * v7063)
  t319 = (v7102 ^ v6838)
  t320 = (v7115 ^ v7098)
  t321 = zext<?>(v7129)
  t322 = zext<?>(v7132)
  t323 = (v7122 >> 0x16)
  t324 = (v7147 * v7063)
  t325 = (v7153 ^ v7149)
  t326 = (v7162 * v7063)
  t327 = (v7168 * v7063)
  t328 = (v7185 - v7181)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2048)
  t351 = extract<55:48>(v2048)
  t352 = extract<47:40>(v2048)
  t353 = extract<39:32>(v2048)
  t354 = extract<31:24>(v2048)
  t355 = extract<23:16>(v2048)
  t356 = extract<15:8>(v2048)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2247)
  t386 = extract<55:48>(v2247)
  t387 = extract<47:40>(v2247)
  t388 = extract<39:32>(v2247)
  t389 = extract<31:24>(v2247)
  t390 = extract<23:16>(v2247)
  t391 = extract<15:8>(v2247)
  t392 = extract<63:56>(v2058)
  t393 = extract<55:48>(v2058)
  t394 = extract<47:40>(v2058)
  t395 = extract<39:32>(v2058)
  t396 = extract<31:24>(v2058)
  t397 = extract<23:16>(v2058)
  t398 = extract<15:8>(v2058)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2057)
  t407 = extract<55:48>(v2057)
  t408 = extract<47:40>(v2057)
  t409 = extract<39:32>(v2057)
  t410 = extract<31:24>(v2057)
  t411 = extract<23:16>(v2057)
  t412 = extract<15:8>(v2057)
  t413 = (v3151 - v3158)
  t414 = extract<31:0>(v3175)
  t415 = ((v3173 == 1) ? 0x1 : 0x0)
  t416 = extract<63:56>(v3136)
  t417 = extract<55:48>(v3136)
  t418 = extract<47:40>(v3136)
  t419 = extract<39:32>(v3136)
  t420 = extract<31:24>(v3136)
  t421 = extract<23:16>(v3136)
  t422 = extract<15:8>(v3136)
  t423 = (v3238 - v3258)
  t424 = ((v3266 == 1) ? 0x1 : 0x0)
  t425 = extract<31:0>(v3268)
  t426 = (v3335 - v3342)
  t427 = extract<31:0>(v3359)
  t428 = ((v3357 == 1) ? 0x1 : 0x0)
  t429 = (((v3266 == 1) ? 0x1 : 0x0) & ((v3173 == 1) ? 0x1 : 0x0))
  t430 = zext<?>(v3477)
  t431 = (v3478 & v3361)
  t432 = extract<63:56>(v3482)
  t433 = extract<55:48>(v3482)
  t434 = extract<47:40>(v3482)
  t435 = extract<39:32>(v3482)
  t436 = extract<31:24>(v3481)
  t437 = extract<23:16>(v3481)
  t438 = extract<15:8>(v3481)
  t439 = extract<63:56>(v3533)
  t440 = extract<55:48>(v3533)
  t441 = extract<47:40>(v3533)
  t442 = extract<39:32>(v3533)
  t443 = extract<31:24>(v3533)
  t444 = extract<23:16>(v3533)
  t445 = extract<15:8>(v3533)
  t446 = ((v3538 == 1) ? 0x1 : 0x0)
  t447 = extract<63:56>(v3377)
  t448 = extract<55:48>(v3377)
  t449 = extract<47:40>(v3377)
  t450 = extract<39:32>(v3377)
  t451 = extract<31:24>(v3377)
  t452 = extract<23:16>(v3377)
  t453 = extract<15:8>(v3377)
  t454 = extract<63:56>(v3462)
  t455 = extract<55:48>(v3462)
  t456 = extract<47:40>(v3462)
  t457 = extract<39:32>(v3462)
  t458 = extract<31:24>(v3462)
  t459 = extract<23:16>(v3462)
  t460 = extract<15:8>(v3462)
  t461 = extract<63:56>(v3646)
  t462 = extract<55:48>(v3646)
  t463 = extract<47:40>(v3646)
  t464 = extract<39:32>(v3646)
  t465 = extract<31:24>(v3646)
  t466 = extract<23:16>(v3646)
  t467 = extract<15:8>(v3646)
  t468 = extract<31:0>(v3551)
  t469 = extract<63:56>(v3763)
  t470 = extract<55:48>(v3763)
  t471 = extract<47:40>(v3763)
  t472 = extract<39:32>(v3763)
  t473 = extract<31:24>(v3763)
  t474 = extract<23:16>(v3763)
  t475 = extract<15:8>(v3763)
  t476 = extract<31:0>(v3781)
  t477 = ((v3768 == 1) ? 0x1 : 0x0)
  t478 = ((((v3538 == 1) ? 0x1 : 0x0) & ((v3651 == 1) ? 0x1 : 0x0)) & 0x1)
  t479 = zext<?>(v3897)
  t480 = (v3898 & v3783)
  t481 = extract<63:56>(v3902)
  t482 = extract<55:48>(v3902)
  t483 = extract<47:40>(v3902)
  t484 = extract<39:32>(v3902)
  t485 = extract<31:24>(v3901)
  t486 = extract<23:16>(v3901)
  t487 = extract<15:8>(v3901)
  t488 = (v3933 - v3942)
  t489 = ((v3950 == 1) ? 0x1 : 0x0)
  t490 = extract<63:56>(v3045)
  t491 = extract<55:48>(v3045)
  t492 = extract<47:40>(v3045)
  t493 = extract<39:32>(v3045)
  t494 = extract<31:24>(v3045)
  t495 = extract<23:16>(v3045)
  t496 = extract<15:8>(v3045)
  t497 = extract<63:56>(v3940)
  t498 = extract<55:48>(v3940)
  t499 = extract<47:40>(v3940)
  t500 = extract<39:32>(v3940)
  t501 = extract<31:24>(v3940)
  t502 = extract<23:16>(v3940)
  t503 = extract<15:8>(v3940)
  t504 = (v4031 - v4038)
  t505 = ((v4046 == 1) ? 0x1 : 0x0)
  t506 = (v4103 - v4110)
  t507 = ((v4118 == 1) ? 0x1 : 0x0)
  t508 = extract<31:0>(v4048)
  t509 = ((((v4046 == 1) ? 0x1 : 0x0) & ((v3950 == 1) ? 0x1 : 0x0)) & ((v4118 == 1) ? 0x1 : 0x0))
  t510 = zext<?>(v4143)
  t511 = extract<63:56>(v4269)
  t512 = extract<55:48>(v4269)
  t513 = extract<47:40>(v4269)
  t514 = extract<39:32>(v4269)
  t515 = extract<31:24>(v4269)
  t516 = extract<23:16>(v4269)
  t517 = extract<15:8>(v4269)
  t518 = extract<63:56>(v4519)
  t519 = extract<55:48>(v4519)
  t520 = extract<47:40>(v4519)
  t521 = extract<39:32>(v4519)
  t522 = extract<31:24>(v4519)
  t523 = extract<23:16>(v4519)
  t524 = extract<15:8>(v4519)
  t525 = extract<63:56>(v4545)
  t526 = extract<55:48>(v4545)
  t527 = extract<47:40>(v4545)
  t528 = extract<39:32>(v4545)
  t529 = extract<31:24>(v4545)
  t530 = extract<23:16>(v4545)
  t531 = extract<15:8>(v4545)
  t532 = extract<63:56>(v4558)
  t533 = extract<55:48>(v4558)
  t534 = extract<47:40>(v4558)
  t535 = extract<39:32>(v4558)
  t536 = extract<31:24>(v4558)
  t537 = extract<23:16>(v4558)
  t538 = extract<15:8>(v4558)
  t539 = extract<63:56>(v4571)
  t540 = extract<55:48>(v4571)
  t541 = extract<47:40>(v4571)
  t542 = extract<39:32>(v4571)
  t543 = extract<31:24>(v4571)
  t544 = extract<23:16>(v4571)
  t545 = extract<15:8>(v4571)
  t546 = extract<63:56>(v4584)
  t547 = extract<55:48>(v4584)
  t548 = extract<47:40>(v4584)
  t549 = extract<39:32>(v4584)
  t550 = extract<31:24>(v4584)
  t551 = extract<23:16>(v4584)
  t552 = extract<15:8>(v4584)
  t553 = extract<63:56>(v5104)
  t554 = extract<55:48>(v5104)
  t555 = extract<47:40>(v5104)
  t556 = extract<39:32>(v5104)
  t557 = extract<31:24>(v5104)
  t558 = extract<23:16>(v5104)
  t559 = extract<15:8>(v5104)
  t560 = extract<63:56>(v5330)
  t561 = extract<55:48>(v5330)
  t562 = extract<47:40>(v5330)
  t563 = extract<39:32>(v5330)
  t564 = extract<31:24>(v5330)
  t565 = extract<23:16>(v5330)
  t566 = extract<15:8>(v5330)
  t567 = (((v5416 == 0) ? 0x1 : 0x0) & 0xae)
  t568 = zext<?>(v5434)
  t569 = extract<31:0>(v5668)
  t570 = (v5670 & 0x164080)
  t571 = (v5673 + v5673)
  t572 = extract<31:0>((v5043 + v5666))
  t573 = (v5690 & 0x3fffff)
  t574 = -(v5681)
  t575 = (extract<31:0>(v5043) + v5703)
  t576 = (v5712 + 0x164080)
  t577 = (v5721 & 0x3fffff)
  t578 = (extract<31:0>(v5749) & 0x1bad34)
  t579 = (v5695 - 0x164080)
  t580 = (v5730 - v5695)
  t581 = (extract<31:0>(v5740) + extract<31:0>(v5779))
  t582 = extract<31:0>((v5799 + v5807))
  t583 = (v5809 & 0x3fffff)
  t584 = (v5809 - v5756)
  t585 = (v5822 - extract<31:0>(v5796))
  t586 = (0x3fffff & v5831)
  t587 = (extract<31:0>(v5871) & 0xf532f)
  t588 = (v5798 & 0x3fffff)
  t589 = (extract<31:0>(v5900) & extract<31:0>(v5779))
  t590 = (v5814 - 0x2dd69a)
  t591 = (extract<31:0>(v5927) | v5902)
  t592 = (v5756 | extract<31:0>(v5796))
  t593 = -(v5937)
  t594 = (v5945 & 0x3fffff)
  t595 = (extract<31:0>(v5968) & extract<31:0>(v5796))
  t596 = (v5840 - v5814)
  t597 = extract<63:56>(v5995)
  t598 = extract<55:48>(v5995)
  t599 = extract<47:40>(v5995)
  t600 = extract<39:32>(v5995)
  t601 = extract<31:24>(v5995)
  t602 = extract<23:16>(v5995)
  t603 = extract<15:8>(v5995)
  t604 = extract<63:56>(v5461)
  t605 = extract<55:48>(v5461)
  t606 = extract<47:40>(v5461)
  t607 = extract<39:32>(v5461)
  t608 = extract<31:24>(v5461)
  t609 = extract<23:16>(v5461)
  t610 = extract<15:8>(v5461)
  t611 = extract<63:56>(v5543)
  t612 = extract<55:48>(v5543)
  t613 = extract<47:40>(v5543)
  t614 = extract<39:32>(v5543)
  t615 = extract<31:24>(v5543)
  t616 = extract<23:16>(v5543)
  t617 = extract<15:8>(v5543)
  t618 = extract<63:56>(v5658)
  t619 = extract<55:48>(v5658)
  t620 = extract<47:40>(v5658)
  t621 = extract<39:32>(v5658)
  t622 = extract<31:24>(v5658)
  t623 = extract<23:16>(v5658)
  t624 = extract<15:8>(v5658)
  t625 = (extract<31:0>(v6043) | v5970)
  t626 = (v6045 + v5878)
  t627 = (v5929 + extract<31:0>(v5864))
  t628 = (v6062 - v6053)
  t629 = (v6071 + 0xfa997)
  t630 = extract<63:56>(v6222)
  t631 = extract<55:48>(v6222)
  t632 = extract<47:40>(v6222)
  t633 = extract<39:32>(v6222)
  t634 = extract<31:24>(v6222)
  t635 = extract<23:16>(v6222)
  t636 = extract<15:8>(v6222)
  t637 = extract<63:56>(v6291)
  t638 = extract<55:48>(v6291)
  t639 = extract<47:40>(v6291)
  t640 = extract<39:32>(v6291)
  t641 = extract<31:24>(v6291)
  t642 = extract<23:16>(v6291)
  t643 = extract<15:8>(v6291)
  t644 = extract<31:0>(v6313)
  t645 = ((((v4118 == 1) ? 0x1 : 0x0) & ((v4046 == 1) ? 0x1 : 0x0)) & ((v3950 == 1) ? 0x1 : 0x0))
  t646 = zext<?>(v6332)
  t647 = (((v3357 == 1) ? 0x1 : 0x0) & ((v3266 == 1) ? 0x1 : 0x0))
  t648 = zext<?>(v6378)
  t649 = (v6382 & v6379)
  t650 = (v6385 | 0x1)
  t651 = (0x1 & (((v3768 == 1) ? 0x1 : 0x0) & ((v3538 == 1) ? 0x1 : 0x0)))
  t652 = zext<?>(v6427)
  t653 = (extract<31:0>(v6431) & v6428)
  t654 = (v6433 | v6393)
  t655 = extract<63:56>(v6478)
  t656 = extract<55:48>(v6478)
  t657 = extract<47:40>(v6478)
  t658 = extract<39:32>(v6478)
  t659 = extract<31:24>(v6478)
  t660 = extract<23:16>(v6478)
  t661 = extract<15:8>(v6478)
  t662 = extract<63:56>(v6470)
  t663 = extract<55:48>(v6470)
  t664 = extract<47:40>(v6470)
  t665 = extract<39:32>(v6470)
  t666 = extract<31:24>(v6470)
  t667 = extract<23:16>(v6470)
  t668 = extract<15:8>(v6470)
  t669 = extract<63:56>(v6594)
  t670 = extract<55:48>(v6594)
  t671 = extract<47:40>(v6594)
  t672 = extract<39:32>(v6594)
  t673 = extract<31:24>(v6594)
  t674 = extract<23:16>(v6594)
  t675 = extract<15:8>(v6594)
  t676 = extract<63:56>(v6623)
  t677 = extract<55:48>(v6623)
  t678 = extract<47:40>(v6623)
  t679 = extract<39:32>(v6623)
  t680 = extract<31:24>(v6623)
  t681 = extract<23:16>(v6623)
  t682 = extract<15:8>(v6623)
  t683 = concat(v6487, v6488, v6489, v6490, v6491, v6492, v6493, v6494, v6498, v6499, v6500, v6501, v6502, v6503, v6504, v6505)
  t684 = extract<63:56>(v6832)
  t685 = extract<55:48>(v6832)
  t686 = extract<47:40>(v6832)
  t687 = extract<39:32>(v6832)
  t688 = extract<31:24>(v6832)
  t689 = extract<23:16>(v6832)
  t690 = extract<15:8>(v6832)
  t691 = extract<63:56>(v6836)
  t692 = extract<55:48>(v6836)
  t693 = extract<47:40>(v6836)
  t694 = extract<39:32>(v6836)
  t695 = extract<31:24>(v6836)
  t696 = extract<23:16>(v6836)
  t697 = extract<15:8>(v6836)
  t698 = extract<63:56>(v6856)
  t699 = extract<55:48>(v6856)
  t700 = extract<47:40>(v6856)
  t701 = extract<39:32>(v6856)
  t702 = extract<31:24>(v6856)
  t703 = extract<23:16>(v6856)
  t704 = extract<15:8>(v6856)
  t705 = extract<63:56>(v6852)
  t706 = extract<55:48>(v6852)
  t707 = extract<47:40>(v6852)
  t708 = extract<39:32>(v6852)
  t709 = extract<31:24>(v6852)
  t710 = extract<23:16>(v6852)
  t711 = extract<15:8>(v6852)
  t712 = extract<63:56>(v6810)
  t713 = extract<55:48>(v6810)
  t714 = extract<47:40>(v6810)
  t715 = extract<39:32>(v6810)
  t716 = extract<31:24>(v6810)
  t717 = extract<23:16>(v6810)
  t718 = extract<15:8>(v6810)
  t719 = extract<63:56>(v6866)
  t720 = extract<55:48>(v6866)
  t721 = extract<47:40>(v6866)
  t722 = extract<39:32>(v6866)
  t723 = extract<31:24>(v6866)
  t724 = extract<23:16>(v6866)
  t725 = extract<15:8>(v6866)
  t726 = extract<63:56>(v6844)
  t727 = extract<55:48>(v6844)
  t728 = extract<47:40>(v6844)
  t729 = extract<39:32>(v6844)
  t730 = extract<31:24>(v6844)
  t731 = extract<23:16>(v6844)
  t732 = extract<15:8>(v6844)
  t733 = extract<63:56>(v6816)
  t734 = extract<55:48>(v6816)
  t735 = extract<47:40>(v6816)
  t736 = extract<39:32>(v6816)
  t737 = extract<31:24>(v6816)
  t738 = extract<23:16>(v6816)
  t739 = extract<15:8>(v6816)
  t740 = extract<63:56>(v6826)
  t741 = extract<55:48>(v6826)
  t742 = extract<47:40>(v6826)
  t743 = extract<39:32>(v6826)
  t744 = extract<31:24>(v6826)
  t745 = extract<23:16>(v6826)
  t746 = extract<15:8>(v6826)
  t747 = extract<63:56>(v7015)
  t748 = extract<55:48>(v7015)
  t749 = extract<47:40>(v7015)
  t750 = extract<39:32>(v7015)
  t751 = extract<31:24>(v7015)
  t752 = extract<23:16>(v7015)
  t753 = extract<15:8>(v7015)
  t754 = (extract<31:0>(v7063) * 0x3b9e6440)
  t755 = (v7083 ^ 0x5b5eeeff)
  t756 = extract<63:56>(v6838)
  t757 = extract<55:48>(v6838)
  t758 = extract<47:40>(v6838)
  t759 = extract<39:32>(v6838)
  t760 = extract<31:24>(v6838)
  t761 = extract<23:16>(v6838)
  t762 = extract<15:8>(v6838)
  t763 = extract<31:0>(v7122)
  t764 = (v7129 & 0x3fffff)
  t765 = extract<63:56>(v7063)
  t766 = extract<55:48>(v7063)
  t767 = extract<47:40>(v7063)
  t768 = extract<39:32>(v7063)
  t769 = extract<31:24>(v7063)
  t770 = extract<23:16>(v7063)
  t771 = extract<15:8>(v7063)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816489af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18052330d: mov rbp, rsp
    rbp = v2770;

    // 0x180523317: mov r11, r12
    r11 = v2673;

    // 0x18052331a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180523329: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180523355: mov rdi, rsi
    rdi = v2840;

    // 0x180523366: mov rsi, rcx
    rsi = v2794;

    // 0x1805233aa: mov r10, rcx
    r10 = v2937;

    // 0x1805233e8: add rdx, rcx
    rdx = v2963;

    // 0x1805233f7: adc rcx, rax
    rcx = v2984;

    // 0x1805233fe: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x18052340d: mov rdx, r12
    rdx = v3045;

    // 0x180523410: xor rdx, rax
    rdx = t1;

    // 0x180523413: imul rdx, rax
    rdx = t2;

    // 0x180523417: mov rcx, rdx
    rcx = v3058;

    // 0x18052341a: shr rcx, 0x3c
    rcx = t3;

    // 0x18052341e: mov rsi, rdx
    rsi = v3058;

    // 0x180523421: shr rsi, 0x20
    rsi = t4;

    // 0x180523425: shr rsi, cl
    rsi = t5;

    // 0x180523428: xor rsi, rdx
    rsi = t6;

    // 0x18052342b: mov r8, rsi
    r8 = v3087;

    // 0x180523438: mov rsi, r12
    rsi = v3045;

    // 0x18052343b: xor rsi, rdx
    rsi = t7;

    // 0x18052343e: imul rsi, rdx
    rsi = t8;

    // 0x180523442: mov rcx, rsi
    rcx = v3107;

    // 0x180523445: shr rcx, 0x3c
    rcx = t9;

    // 0x180523449: mov rdi, rsi
    rdi = v3107;

    // 0x18052344c: shr rdi, 0x20
    rdi = t10;

    // 0x180523450: shr rdi, cl
    rdi = t11;

    // 0x180523453: imul r8, rax
    r8 = t12;

    // 0x180523457: xor rdi, rsi
    rdi = t13;

    // 0x18052345a: imul rdi, rdx
    rdi = t14;

    // 0x18052345e: xor rdi, r8
    rdi = t15;

    // 0x180523470: sete cl
    rcx = t16;

    // 0x180523473: mov edi, ecx
    rdi = t17;

    // 0x180523482: mov rdx, r12
    rdx = v3045;

    // 0x180523485: xor rdx, rax
    rdx = t18;

    // 0x180523488: imul rdx, rax
    rdx = t19;

    // 0x18052348c: mov rcx, rdx
    rcx = v3198;

    // 0x18052348f: shr rcx, 0x3c
    rcx = t20;

    // 0x180523493: mov rsi, rdx
    rsi = v3198;

    // 0x180523496: shr rsi, 0x20
    rsi = t21;

    // 0x18052349a: shr rsi, cl
    rsi = t22;

    // 0x18052349d: xor rsi, rdx
    rsi = t23;

    // 0x1805234a0: imul rsi, rax
    rsi = t24;

    // 0x1805234a4: xor rsi, r8
    rsi = t25;

    // 0x1805234a7: mov r9, r8
    r9 = v3136;

    // 0x1805234bb: sete r8b
    r8 = t26;

    // 0x1805234cd: mov rdx, r12
    rdx = v3045;

    // 0x1805234d0: xor rdx, rax
    rdx = t27;

    // 0x1805234d3: imul rdx, rax
    rdx = t28;

    // 0x1805234d7: mov rcx, rdx
    rcx = v3285;

    // 0x1805234da: shr rcx, 0x3c
    rcx = t29;

    // 0x1805234de: mov rsi, rdx
    rsi = v3285;

    // 0x1805234e1: shr rsi, 0x20
    rsi = t30;

    // 0x1805234e5: shr rsi, cl
    rsi = t31;

    // 0x1805234e8: xor rsi, rdx
    rsi = t32;

    // 0x1805234eb: imul rsi, rax
    rsi = t33;

    // 0x1805234ef: mov eax, r8d
    rax = t34;

    // 0x1805234f2: and al, dil
    rax = t35;

    // 0x1805234f5: xor rsi, r9
    rsi = t36;

    // 0x180523507: sete dl
    rdx = t37;

    // 0x18052350a: mov r13d, edx
    r13 = t38;

    // 0x180523510: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2058;

    // 0x180523521: mov rsi, rcx
    rsi = v3371;

    // 0x180523524: mov r9, rcx
    r9 = v3371;

    // 0x180523527: xor rsi, rdx
    rsi = t39;

    // 0x18052352a: imul rsi, rdx
    rsi = t40;

    // 0x18052352e: mov rcx, rsi
    rcx = v3386;

    // 0x180523531: shr rcx, 0x3c
    rcx = t41;

    // 0x180523535: mov r14, rsi
    r14 = v3386;

    // 0x180523538: shr r14, 0x20
    r14 = t42;

    // 0x18052353c: shr r14, cl
    r14 = t43;

    // 0x180523549: mov r8, r9
    r8 = v3377;

    // 0x18052354c: xor r8, rdi
    r8 = t44;

    // 0x18052354f: imul r8, rdi
    r8 = t45;

    // 0x180523553: mov rcx, r8
    rcx = v3426;

    // 0x180523556: shr rcx, 0x3c
    rcx = t46;

    // 0x18052355a: mov r15, r8
    r15 = v3426;

    // 0x18052355d: shr r15, 0x20
    r15 = t47;

    // 0x180523561: shr r15, cl
    r15 = t48;

    // 0x180523564: xor r14, rsi
    r14 = t49;

    // 0x180523567: imul r14, rdx
    r14 = t50;

    // 0x18052356b: xor r15, r8
    r15 = t51;

    // 0x18052356e: imul r15, rdi
    r15 = t52;

    // 0x180523572: movzx eax, al
    rax = t53;

    // 0x180523575: and eax, r13d
    rax = t54;

    // 0x180523588: xor r15, r14
    r15 = t55;

    // 0x180523595: xor rax, r15
    rax = t56;

    // 0x18052359c: sete r8b
    r8 = t57;

    // 0x1805235b5: mov rsi, r9
    rsi = v3377;

    // 0x1805235b8: xor rsi, rdx
    rsi = t58;

    // 0x1805235bb: imul rsi, rdx
    rsi = t59;

    // 0x1805235bf: mov rcx, rsi
    rcx = v3579;

    // 0x1805235c2: shr rcx, 0x3c
    rcx = t60;

    // 0x1805235c6: mov rdi, rsi
    rdi = v3579;

    // 0x1805235c9: shr rdi, 0x20
    rdi = t61;

    // 0x1805235cd: shr rdi, cl
    rdi = t62;

    // 0x1805235d0: xor rdi, rsi
    rdi = t63;

    // 0x1805235d3: imul rdi, rdx
    rdi = t64;

    // 0x1805235d7: xor rdi, r14
    rdi = t65;

    // 0x1805235ed: xor rax, rdi
    rax = t66;

    // 0x1805235f7: sete cl
    rcx = t67;

    // 0x1805235fa: mov r15, rcx
    r15 = v3664;

    // 0x18052360e: mov rsi, r9
    rsi = v3377;

    // 0x180523611: xor rsi, rdx
    rsi = t68;

    // 0x180523614: imul rsi, rdx
    rsi = t69;

    // 0x180523618: mov rcx, rsi
    rcx = v3690;

    // 0x18052361b: shr rcx, 0x3c
    rcx = t70;

    // 0x18052361f: mov rdi, rsi
    rdi = v3690;

    // 0x180523622: shr rdi, 0x20
    rdi = t71;

    // 0x180523626: shr rdi, cl
    rdi = t72;

    // 0x180523629: xor rdi, rsi
    rdi = t73;

    // 0x18052362c: imul rdi, rdx
    rdi = t74;

    // 0x180523630: mov edx, r8d
    rdx = t75;

    // 0x180523633: and dl, r15b
    rdx = t76;

    // 0x180523636: and dl, r10b
    rdx = t77;

    // 0x180523639: xor rdi, r14
    rdi = t78;

    // 0x180523648: xor rax, rdi
    rax = t79;

    // 0x180523652: sete cl
    rcx = t80;

    // 0x180523655: mov eax, ecx
    rax = t81;

    // 0x180523664: mov r8, r12
    r8 = v3045;

    // 0x180523667: xor r8, rsi
    r8 = t82;

    // 0x18052366a: imul r8, rsi
    r8 = t83;

    // 0x18052366e: mov rcx, r8
    rcx = v3804;

    // 0x180523671: shr rcx, 0x3c
    rcx = t84;

    // 0x180523675: mov r9, r8
    r9 = v3804;

    // 0x180523678: shr r9, 0x20
    r9 = t85;

    // 0x18052367c: shr r9, cl
    r9 = t86;

    // 0x180523689: mov r10, r12
    r10 = v3045;

    // 0x18052368c: xor r10, r15
    r10 = t87;

    // 0x18052368f: imul r10, r15
    r10 = t88;

    // 0x180523693: mov rcx, r10
    rcx = v3844;

    // 0x180523696: shr rcx, 0x3c
    rcx = t89;

    // 0x18052369a: mov r13, r10
    r13 = v3844;

    // 0x18052369d: shr r13, 0x20
    r13 = t90;

    // 0x1805236a1: shr r13, cl
    r13 = t91;

    // 0x1805236a4: xor r9, r8
    r9 = t92;

    // 0x1805236a7: imul r9, rsi
    r9 = t93;

    // 0x1805236ab: mov rsi, r9
    rsi = v3880;

    // 0x1805236ae: xor r13, r10
    r13 = t94;

    // 0x1805236b1: imul r13, r15
    r13 = t95;

    // 0x1805236b5: movzx ecx, dl
    rcx = t96;

    // 0x1805236b8: and ecx, eax
    rcx = t97;

    // 0x1805236ba: mov r9, rcx
    r9 = v3902;

    // 0x1805236c1: mov r15, qword ptr [rbp - 0x90]
    r15 = v2840;

    // 0x1805236cd: xor r13, rsi
    r13 = t98;

    // 0x1805236d0: mov rax, rsi
    rax = v3884;

    // 0x1805236e0: sete r13b
    r13 = t99;

    // 0x1805236f9: mov r8, r12
    r8 = v3045;

    // 0x1805236fc: xor r8, rsi
    r8 = t100;

    // 0x1805236ff: imul r8, rsi
    r8 = t101;

    // 0x180523703: mov rcx, r8
    rcx = v3980;

    // 0x180523706: shr rcx, 0x3c
    rcx = t102;

    // 0x18052370a: mov r10, r8
    r10 = v3980;

    // 0x18052370d: shr r10, 0x20
    r10 = t103;

    // 0x180523711: shr r10, cl
    r10 = t104;

    // 0x180523714: xor r10, r8
    r10 = t105;

    // 0x180523717: imul r10, rsi
    r10 = t106;

    // 0x180523722: xor r10, rax
    r10 = t107;

    // 0x180523732: sete dil
    rdi = t108;

    // 0x180523744: xor r12, rsi
    r12 = t109;

    // 0x180523747: imul r12, rsi
    r12 = t110;

    // 0x18052374b: mov rcx, r12
    rcx = v4063;

    // 0x18052374e: shr rcx, 0x3c
    rcx = t111;

    // 0x180523752: mov r10, r12
    r10 = v4063;

    // 0x180523755: shr r10, 0x20
    r10 = t112;

    // 0x180523759: shr r10, cl
    r10 = t113;

    // 0x18052375c: xor r10, r12
    r10 = t114;

    // 0x18052375f: imul r10, rsi
    r10 = t115;

    // 0x180523763: xor r10, rax
    r10 = t116;

    // 0x180523773: sete sil
    rsi = t117;

    // 0x18052377b: mov ecx, edi
    rcx = t118;

    // 0x18052377d: and cl, r13b
    rcx = t119;

    // 0x180523780: and cl, sil
    rcx = t120;

    // 0x180523783: movzx r13d, cl
    r13 = t121;

    // 0x18052379b: or r13, rax
    r13 = v4165;

    // 0x1805237ad: mov rax, qword ptr [rbp - 0x50]
    rax = v3482;

    // 0x1805237b1: or rax, rcx
    rax = t122;

    // 0x1805237b4: or rax, r9
    rax = t123;

    // 0x1805237b7: or rax, r13
    rax = v4218;

    // 0x1805237c4: imul rcx, rax
    rcx = t124;

    // 0x1805237d2: add rax, rcx
    rax = t125;

    // 0x1805237df: add rcx, qword ptr [r11 + 0x170]
    rcx = v4248;

    // 0x1805237ed: imul rax, qword ptr [r11 + 0x178]
    rax = t126;

    // 0x1805237fc: mov rax, qword ptr [rbp - 0x60]
    rax = v2963;

    // 0x180523800: add rax, qword ptr [r11 + 0x180]
    rax = v4284;

    // 0x18052380b: mov rax, qword ptr [rbp - 0x58]
    rax = v2984;

    // 0x18052380f: adc rax, qword ptr [r11 + 0x188]
    rax = v4305;

    // 0x180523824: mov rcx, rbx
    rcx = v2807;

    // 0x180523832: mov rbx, qword ptr [r11 + 0xf0]
    rbx = v2247;

    // 0x180523840: sub r9, rbx
    r9 = t127;

    // 0x180523843: mov rax, qword ptr [rbp - 0x48]
    rax = v2939;

    // 0x180523847: imul rax, r9
    rax = v4357;

    // 0x180523858: mov r14, qword ptr [rbp - 0x88]
    r14 = v2794;

    // 0x180523862: mov r10, rdi
    r10 = v4382;

    // 0x180523865: sub r10, rbx
    r10 = t128;

    // 0x180523868: sub r10, rax
    r10 = t129;

    // 0x180523875: add r8, r10
    r8 = t130;

    // 0x180523878: add rax, rbx
    rax = t131;

    // 0x18052387b: mov r13, r15
    r13 = v3922;

    // 0x180523882: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3026;

    // 0x18052388a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3005;

    // 0x1805238aa: mov r12, rdx
    r12 = v4472;

    // 0x1805238c3: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x1805238ca: mov rdx, qword ptr [r11 + 0x38]
    rdx = v2050;

    // 0x1805238d5: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2234;

    // 0x1805238dd: mov r15, qword ptr [r11 + 0x78]
    r15 = v2048;

    // 0x1805238e8: mov r15, qword ptr [r11 + 0x80]
    r15 = v2049;

    // 0x1805238f6: mov r15, qword ptr [r11 + 0xa0]
    r15 = v2055;

    // 0x180523904: mov r15, qword ptr [r11 + 0xc8]
    r15 = v2051;

    // 0x180523919: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2905;

    // 0x180523925: add rcx, r10
    rcx = v4453;

    // 0x180523949: mov r15, qword ptr [rbp - 0x80]
    r15 = v2807;

    // 0x180523993: mov rax, r9
    rax = v4357;

    // 0x180523996: sub rax, r11
    rax = t132;

    // 0x1805239a3: add r8, rax
    r8 = t133;

    // 0x1805239b3: sub r14, rbx
    r14 = t134;

    // 0x1805239b6: add r14, rax
    r14 = t135;

    // 0x1805239b9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2939;

    // 0x1805239bd: imul r8, rdx
    r8 = v4753;

    // 0x1805239c1: sub r14, r11
    r14 = t136;

    // 0x1805239c4: sub r14, r8
    r14 = t137;

    // 0x1805239d1: add rax, r14
    rax = t138;

    // 0x1805239d4: add r11, rbx
    r11 = t139;

    // 0x1805239d7: add r11, r8
    r11 = t140;

    // 0x1805239de: add r11, rax
    r11 = v4826;

    // 0x180523a0f: add rcx, r8
    rcx = v4875;

    // 0x180523a2d: sub r9, rax
    r9 = t141;

    // 0x180523a3a: add rcx, r9
    rcx = t142;

    // 0x180523a3d: add rax, rbx
    rax = t143;

    // 0x180523a40: imul rcx, rdx
    rcx = v4927;

    // 0x180523a44: add rax, rcx
    rax = t144;

    // 0x180523a6d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3045;

    // 0x180523a74: mov rsi, r11
    rsi = v4983;

    // 0x180523a77: xor rsi, rdx
    rsi = t145;

    // 0x180523a7a: imul rsi, rdx
    rsi = t146;

    // 0x180523a7e: mov rcx, rsi
    rcx = v4994;

    // 0x180523a81: shr rcx, 0x3c
    rcx = t147;

    // 0x180523a85: mov rax, rsi
    rax = v4994;

    // 0x180523a88: shr rax, 0x20
    rax = t148;

    // 0x180523a8c: shr rax, cl
    rax = t149;

    // 0x180523a8f: xor rax, rsi
    rax = t150;

    // 0x180523a92: imul rax, rdx
    rax = t151;

    // 0x180523a96: xor rax, qword ptr [rbp - 0x20]
    rax = t152;

    // 0x180523aa4: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3377;

    // 0x180523aab: mov rsi, r10
    rsi = v5043;

    // 0x180523aae: xor rsi, rdx
    rsi = t153;

    // 0x180523ab1: imul rsi, rdx
    rsi = t154;

    // 0x180523ab5: mov rcx, rsi
    rcx = v5054;

    // 0x180523ab8: shr rcx, 0x3c
    rcx = t155;

    // 0x180523abc: mov rdi, rsi
    rdi = v5054;

    // 0x180523abf: shr rdi, 0x20
    rdi = t156;

    // 0x180523ac3: shr rdi, cl
    rdi = t157;

    // 0x180523ad0: add rcx, rax
    rcx = t158;

    // 0x180523ad3: xor rdi, rsi
    rdi = t159;

    // 0x180523ad6: imul rdi, rdx
    rdi = t160;

    // 0x180523ada: xor rdi, qword ptr [rbp - 0xe0]
    rdi = t161;

    // 0x180523ae5: imul rcx, qword ptr [rbp - 0x50]
    rcx = t162;

    // 0x180523af4: sub rax, rcx
    rax = t163;

    // 0x180523af7: mov r9, qword ptr [rbp - 0x10]
    r9 = v4196;

    // 0x180523afb: imul rax, r9
    rax = v5128;

    // 0x180523aff: add rax, rcx
    rax = t164;

    // 0x180523b02: mov rcx, rdi
    rcx = v5104;

    // 0x180523b05: sub rcx, rax
    rcx = t165;

    // 0x180523b12: add rdx, rcx
    rdx = t166;

    // 0x180523b15: mov r14, qword ptr [rbp - 0x78]
    r14 = v3902;

    // 0x180523b19: imul rdx, r14
    rdx = t167;

    // 0x180523b27: sub rsi, rax
    rsi = t168;

    // 0x180523b2a: sub rsi, rdx
    rsi = t169;

    // 0x180523b37: mov rdi, r11
    rdi = v4983;

    // 0x180523b3a: xor rdi, r8
    rdi = t170;

    // 0x180523b3d: imul rdi, r8
    rdi = t171;

    // 0x180523b41: mov rcx, rdi
    rcx = v5205;

    // 0x180523b44: shr rcx, 0x3c
    rcx = t172;

    // 0x180523b48: mov r11, rdi
    r11 = v5205;

    // 0x180523b4b: shr r11, 0x20
    r11 = t173;

    // 0x180523b4f: shr r11, cl
    r11 = t174;

    // 0x180523b52: xor r11, rdi
    r11 = t175;

    // 0x180523b55: imul r11, r8
    r11 = t176;

    // 0x180523b59: xor r11, qword ptr [rbp - 0xc8]
    r11 = t177;

    // 0x180523b68: mov rcx, r11
    rcx = v5245;

    // 0x180523b6b: sub rcx, rax
    rcx = t178;

    // 0x180523b6e: sub rcx, rdx
    rcx = t179;

    // 0x180523b71: sub rcx, rsi
    rcx = v5266;

    // 0x180523b7e: add rdi, rcx
    rdi = t180;

    // 0x180523b81: add rax, qword ptr [rbp - 0x18]
    rax = t181;

    // 0x180523b85: add rax, rdx
    rax = t182;

    // 0x180523b88: add rax, rsi
    rax = v5300;

    // 0x180523b95: add rcx, rax
    rcx = t183;

    // 0x180523ba0: add rcx, rdi
    rcx = v5318;

    // 0x180523bb4: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4519;

    // 0x180523bbb: sub rdx, rax
    rdx = t184;

    // 0x180523bc8: add rcx, rdx
    rcx = t185;

    // 0x180523bcb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3646;

    // 0x180523bd2: or rsi, qword ptr [rbp - 0x30]
    rsi = t186;

    // 0x180523be7: or rsi, qword ptr [rbp - 0x100]
    rsi = t187;

    // 0x180523bee: setne bl
    rbx = t188;

    // 0x180523bf1: or bl, dil
    rbx = t188;

    // 0x180523bf4: and bl, dl
    rbx = t189;

    // 0x180523bf6: movzx edx, bl
    rdx = t190;

    // 0x180523bf9: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4178;

    // 0x180523c00: or rdx, r8
    rdx = v5436;

    // 0x180523c03: imul rdx, rcx
    rdx = t191;

    // 0x180523c14: add r12, rdx
    r12 = t192;

    // 0x180523c17: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4545;

    // 0x180523c1e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4571;

    // 0x180523c25: sub rcx, rdx
    rcx = t193;

    // 0x180523c28: mov rax, r14
    rax = v5170;

    // 0x180523c2b: mov rdi, r9
    rdi = v5136;

    // 0x180523c2e: or rax, r9
    rax = t194;

    // 0x180523c31: imul rax, rcx
    rax = t195;

    // 0x180523c42: sub rcx, rdx
    rcx = t196;

    // 0x180523c45: add rdx, rax
    rdx = t197;

    // 0x180523c48: sub rcx, rax
    rcx = t198;

    // 0x180523c55: add r9, rcx
    r9 = t199;

    // 0x180523c5c: add r9, rdx
    r9 = v5513;

    // 0x180523c76: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2794;

    // 0x180523c81: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4558;

    // 0x180523c88: sub rdx, rbx
    rdx = t200;

    // 0x180523c8b: add rdx, rax
    rdx = t201;

    // 0x180523c98: add rax, rdx
    rax = t202;

    // 0x180523c9b: imul rax, rdi
    rax = v5588;

    // 0x180523c9f: sub rcx, rbx
    rcx = t203;

    // 0x180523ca2: sub rcx, rax
    rcx = t204;

    // 0x180523caf: add rdx, rcx
    rdx = t205;

    // 0x180523cb2: imul rdx, r14
    rdx = t206;

    // 0x180523cb6: add rdx, rax
    rdx = t207;

    // 0x180523cb9: add rbx, rdx
    rbx = t208;

    // 0x180523cbc: neg rdx
    rdx = t209;

    // 0x180523cc3: add rdx, rbx
    rdx = v5638;

    // 0x180523ccb: mov r8, r10
    r8 = v5043;

    // 0x180523cce: mov eax, r8d
    rax = t210;

    // 0x180523cd1: and eax, ecx
    rax = t211;

    // 0x180523cd3: add eax, eax
    rax = t212;

    // 0x180523cd5: lea ebx, [r10 + rcx]
    rbx = t213;

    // 0x180523cdf: and ebx, r14d
    rbx = t214;

    // 0x180523ce2: neg eax
    rax = t215;

    // 0x180523ce4: add r10d, eax
    r10 = t216;

    // 0x180523ce7: add r10d, 0x164080
    r10 = t217;

    // 0x180523cee: and r10d, r14d
    r10 = t218;

    // 0x180523cf1: mov rax, r8
    rax = v5668;

    // 0x180523cf4: shr rax, 0x16
    rax = t219;

    // 0x180523cf8: mov r15, r8
    r15 = v5668;

    // 0x180523cfb: shr r15, 0x15
    r15 = t220;

    // 0x180523cff: and r15d, 0x1bad34
    r15 = t221;

    // 0x180523d0a: setb sil
    rsi = t222;

    // 0x180523d14: seta r13b
    r13 = t223;

    // 0x180523d18: add eax, esi
    rax = t224;

    // 0x180523d1f: lea ebx, [rax + rcx]
    rbx = t225;

    // 0x180523d22: mov edi, ebx
    rdi = t225;

    // 0x180523d24: and edi, r14d
    rdi = t226;

    // 0x180523d27: sub ebx, r15d
    rbx = t227;

    // 0x180523d2a: sub ebx, r13d
    rbx = t228;

    // 0x180523d2d: and r14d, ebx
    r14 = t229;

    // 0x180523d30: shl rbx, 0x16
    rbx = t230;

    // 0x180523d34: or r10, rbx
    r10 = t231;

    // 0x180523d37: mov rbx, r8
    rbx = v5668;

    // 0x180523d3a: shr rbx, 0x2c
    rbx = t232;

    // 0x180523d3e: shr r8, 0x2b
    r8 = t233;

    // 0x180523d42: and r8d, 0xf532f
    r8 = t234;

    // 0x180523d50: sete cl
    rcx = t235;

    // 0x180523d53: and ecx, esi
    rcx = t236;

    // 0x180523d5e: setb al
    rax = t237;

    // 0x180523d61: or eax, ecx
    rax = t238;

    // 0x180523d63: or r15d, r13d
    r15 = t239;

    // 0x180523d66: neg r15d
    r15 = t240;

    // 0x180523d72: sete cl
    rcx = t241;

    // 0x180523d75: and ecx, r13d
    rcx = t242;

    // 0x180523d7d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x180523d84: mov r14, qword ptr [rbp - 0x20]
    r14 = v5330;

    // 0x180523d9a: mov r12, rdi
    r12 = v5993;

    // 0x180523d9d: seta sil
    rsi = t243;

    // 0x180523da1: or esi, ecx
    rsi = t244;

    // 0x180523da3: add esi, r8d
    rsi = t245;

    // 0x180523da6: add eax, ebx
    rax = t246;

    // 0x180523da8: sub eax, esi
    rax = t247;

    // 0x180523db4: and rcx, r10
    rcx = t248;

    // 0x180523db7: add eax, 0xfa997
    rax = t249;

    // 0x180523dbc: shl rax, 0x2c
    rax = t250;

    // 0x180523dc0: or rcx, rax
    rcx = t251;

    // 0x180523dcd: imul rax, rcx
    rax = t252;

    // 0x180523dd1: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4584;

    // 0x180523dd8: sub rcx, rdx
    rcx = t253;

    // 0x180523ddb: mov r10, qword ptr [rbp - 0x10]
    r10 = v4196;

    // 0x180523ddf: imul rcx, r10
    rcx = v6120;

    // 0x180523de3: sub rax, rdx
    rax = t254;

    // 0x180523de6: sub rax, rcx
    rax = t255;

    // 0x180523de9: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3902;

    // 0x180523ded: imul rax, rbx
    rax = t256;

    // 0x180523df1: add rax, rcx
    rax = t257;

    // 0x180523dfe: imul rcx, rdx
    rcx = t258;

    // 0x180523e02: add rdx, rax
    rdx = t259;

    // 0x180523e05: sub rcx, rax
    rcx = t260;

    // 0x180523e08: mov r9, qword ptr [rbp - 0x98]
    r9 = v4165;

    // 0x180523e13: add rdx, rcx
    rdx = v6170;

    // 0x180523e16: add rcx, rax
    rcx = v6156;

    // 0x180523e19: neg rcx
    rcx = t261;

    // 0x180523e1c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4147;

    // 0x180523e27: add rcx, rdx
    rcx = v6192;

    // 0x180523e31: mov al, byte ptr [rbp - 0x30]
    rax = t262;

    // 0x180523e34: or al, byte ptr [rbp - 7]
    rax = t263;

    // 0x180523e3d: or rax, r8
    rax = v6252;

    // 0x180523e40: imul rax, qword ptr [rbp - 0x118]
    rax = v4250;

    // 0x180523e5c: mov rax, qword ptr [rbp - 0x120]
    rax = v4269;

    // 0x180523e6a: mov al, byte ptr [rbp - 2]
    rax = t264;

    // 0x180523e6d: and al, byte ptr [rbp - 3]
    rax = t265;

    // 0x180523e70: and al, byte ptr [rbp - 4]
    rax = t266;

    // 0x180523e73: mov ecx, eax
    rcx = t267;

    // 0x180523e75: mov rax, qword ptr [rbp - 0x80]
    rax = v2807;

    // 0x180523e7c: movzx edi, cl
    rdi = t268;

    // 0x180523e7f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2840;

    // 0x180523e8a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2939;

    // 0x180523e92: mov ecx, dword ptr [rbp - 0x68]
    rcx = t269;

    // 0x180523e95: and cl, byte ptr [rbp - 6]
    rcx = t270;

    // 0x180523e98: movzx ecx, cl
    rcx = t271;

    // 0x180523e9b: mov esi, dword ptr [rbp - 0x6c]
    rsi = t272;

    // 0x180523e9e: and esi, ecx
    rsi = t273;

    // 0x180523ea0: or esi, eax
    rsi = t274;

    // 0x180523ea2: or edi, esi
    rdi = t274;

    // 0x180523ea4: mov eax, dword ptr [rbp - 0x64]
    rax = t275;

    // 0x180523ea7: and al, byte ptr [rbp - 5]
    rax = t276;

    // 0x180523eaa: mov rcx, rdx
    rcx = v6352;

    // 0x180523ead: and cl, al
    rcx = t277;

    // 0x180523eaf: movzx ecx, cl
    rcx = t278;

    // 0x180523eb2: mov rax, qword ptr [rbp - 0x130]
    rax = v3664;

    // 0x180523eb9: and eax, ecx
    rax = t279;

    // 0x180523ebb: or eax, edi
    rax = t280;

    // 0x180523ebd: mov rsi, rax
    rsi = v6442;

    // 0x180523ec0: mul qword ptr [rbp - 0x60]
    rax = t281;
    rdx = t282;

    // 0x180523ec4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4307;

    // 0x180523ec8: imul rcx, rsi
    rcx = t283;

    // 0x180523ecc: add rdx, rcx
    rdx = t284;

    // 0x180523ecf: add rax, qword ptr [rbp - 0x38]
    rax = t285;

    // 0x180523ed3: adc rdx, qword ptr [rbp - 0x128]
    rdx = t286;

    // 0x180523ef4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4506;

    // 0x180523efb: imul rax, rbx
    rax = t287;

    // 0x180523f09: sub rcx, rax
    rcx = t288;

    // 0x180523f10: sub r11, rax
    r11 = t289;

    // 0x180523f13: sub r11, rcx
    r11 = v6538;

    // 0x180523f20: add rdx, r11
    rdx = t290;

    // 0x180523f23: add rax, rsi
    rax = t291;

    // 0x180523f26: add rax, rcx
    rax = v6564;

    // 0x180523f33: add rcx, rax
    rcx = t292;

    // 0x180523f3a: add rcx, rdx
    rcx = v6582;

    // 0x180523f52: add rax, qword ptr [rbp - 0x28]
    rax = t293;

    // 0x180523f68: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3482;

    // 0x180523f6c: imul rax, rdx
    rax = t294;

    // 0x180523f7a: imul rcx, rdx
    rcx = t295;

    // 0x180523f88: add rdx, rcx
    rdx = t296;

    // 0x180523f8b: imul rdx, r10
    rdx = v6658;

    // 0x180523f8f: sub rcx, rdx
    rcx = t297;

    // 0x180523f9c: add rsi, rcx
    rsi = t298;

    // 0x180523f9f: imul rsi, rbx
    rsi = t299;

    // 0x180523fa3: sub rcx, rsi
    rcx = t300;

    // 0x180523fb0: add rdi, rcx
    rdi = t301;

    // 0x180523fb7: sub rcx, rdi
    rcx = v6692;

    // 0x180523fbe: add rax, qword ptr [rbp - 0x40]
    rax = t302;

    // 0x180523fc2: add rax, rdx
    rax = t303;

    // 0x180523fc5: add rax, rsi
    rax = t304;

    // 0x180523fc8: add rax, rdi
    rax = v6742;

    // 0x180523fcb: add rax, rcx
    rax = v6750;

    // 0x180523fd8: add rcx, rax
    rcx = t305;

    // 0x180523fdb: add rcx, r14
    rcx = t306;

    // 0x180523fe5: pop rbp
    rbp = v2057;

    // 0x1803c258e: mov rsp, r12
    rsp = v6041;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5461;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5543;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5658;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6222;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6272;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6291;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t307;

    // 0x1801f79f3: mov r8, rcx
    r8 = v6824;

    // 0x1801f79f6: movabs r10, 0x4b15b964dddbb844
    r10 = 0x4b15b964dddbb844;

    // 0x1801f7a0a: mov rdx, r9
    rdx = v6838;

    // 0x1801f7a0d: imul rdx, rax
    rdx = t308;

    // 0x1801f7a11: mov r11, rdx
    r11 = v7023;

    // 0x1801f7a14: shr r11, 0x20
    r11 = t309;

    // 0x1801f7a18: mov rcx, rdx
    rcx = v7023;

    // 0x1801f7a1b: shr rcx, 0x3c
    rcx = t310;

    // 0x1801f7a1f: shr r11, cl
    r11 = t311;

    // 0x1801f7a22: xor r11, rdx
    r11 = t312;

    // 0x1801f7a25: imul r11, rax
    r11 = t313;

    // 0x1801f7a29: xor r11, r9
    r11 = t314;

    // 0x1801f7a31: lea rbx, [r8 + 0xe58]
    rbx = t315;

    // 0x1801f7a38: imul r12d, r11d, 0x3b9e6440
    r12 = t316;

    // 0x1801f7a3f: xor r12d, 0x5b5eeeff
    r12 = t317;

    // 0x1801f7a50: imul rax, r11
    rax = t318;

    // 0x1801f7a63: xor r14, r9
    r14 = t319;

    // 0x1801f7a66: xor r14, rax
    r14 = t320;

    // 0x1801f7a69: mov r15d, r14d
    r15 = t321;

    // 0x1801f7a6c: and r15d, 0x3fffff
    r15 = t322;

    // 0x1801f7a73: shr r14, 0x16
    r14 = t323;

    // 0x1801f7a81: imul rax, r11
    rax = t324;

    // 0x1801f7a8f: xor rsi, rax
    rsi = t325;

    // 0x1801f7a9c: imul rdi, r11
    rdi = t326;

    // 0x1801f7aaf: imul rax, r11
    rax = t327;

    // 0x1801f7aba: sub r13, rax
    r13 = t328;

    // 0x1801f7abd: mov rbp, rsi
    rbp = v7155;

    // 0x1801f7ac0: mov eax, dword ptr [rbx]
    rax = 0x0;

    // 0x1801f7ad0: mov rcx, r14
    rcx = v7140;

    // 0x1801f7ad3: mov rdx, r15
    rdx = v7133;

    // 0x1801f7ad6: mov r8, rbx
    r8 = v7081;

    // 0x1801f7ad9: call r13
    rsp = 0x7fff001fef28;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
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
    *(uint8_t*)0x7fff001fee7f = t336;
    *(uint8_t*)0x7fff001fee7e = t337;
    *(uint8_t*)0x7fff001fee7d = t338;
    *(uint8_t*)0x7fff001fee7c = t339;
    *(uint8_t*)0x7fff001fee7b = t340;
    *(uint8_t*)0x7fff001fee7a = t341;
    *(uint8_t*)0x7fff001fee79 = t342;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001feebf = t350;
    *(uint8_t*)0x7fff001feebe = t351;
    *(uint8_t*)0x7fff001feebd = t352;
    *(uint8_t*)0x7fff001feebc = t353;
    *(uint8_t*)0x7fff001feebb = t354;
    *(uint8_t*)0x7fff001feeba = t355;
    *(uint8_t*)0x7fff001feeb9 = t356;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t357;
    *(uint8_t*)0x7fff001feec6 = t358;
    *(uint8_t*)0x7fff001feec5 = t359;
    *(uint8_t*)0x7fff001feec4 = t360;
    *(uint8_t*)0x7fff001feec3 = t361;
    *(uint8_t*)0x7fff001feec2 = t362;
    *(uint8_t*)0x7fff001feec1 = t363;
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
    *(uint8_t*)0x7fff001feee7 = t364;
    *(uint8_t*)0x7fff001feee6 = t365;
    *(uint8_t*)0x7fff001feee5 = t366;
    *(uint8_t*)0x7fff001feee4 = t367;
    *(uint8_t*)0x7fff001feee3 = t368;
    *(uint8_t*)0x7fff001feee2 = t369;
    *(uint8_t*)0x7fff001feee1 = t370;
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
    *(uint8_t*)0x7fff001feeff = t371;
    *(uint8_t*)0x7fff001feefe = t372;
    *(uint8_t*)0x7fff001feefd = t373;
    *(uint8_t*)0x7fff001feefc = t374;
    *(uint8_t*)0x7fff001feefb = t375;
    *(uint8_t*)0x7fff001feefa = t376;
    *(uint8_t*)0x7fff001feef9 = t377;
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
    *(uint8_t*)0x7fff001fef0f = t378;
    *(uint8_t*)0x7fff001fef0e = t379;
    *(uint8_t*)0x7fff001fef0d = t380;
    *(uint8_t*)0x7fff001fef0c = t381;
    *(uint8_t*)0x7fff001fef0b = t382;
    *(uint8_t*)0x7fff001fef0a = t383;
    *(uint8_t*)0x7fff001fef09 = t384;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t385;
    *(uint8_t*)0x7fff001fef36 = t386;
    *(uint8_t*)0x7fff001fef35 = t387;
    *(uint8_t*)0x7fff001fef34 = t388;
    *(uint8_t*)0x7fff001fef33 = t389;
    *(uint8_t*)0x7fff001fef32 = t390;
    *(uint8_t*)0x7fff001fef31 = t391;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t399;
    *(uint8_t*)0x7fff001fef7e = t400;
    *(uint8_t*)0x7fff001fef7d = t401;
    *(uint8_t*)0x7fff001fef7c = t402;
    *(uint8_t*)0x7fff001fef7b = t403;
    *(uint8_t*)0x7fff001fef7a = t404;
    *(uint8_t*)0x7fff001fef79 = t405;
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
    *(uint8_t*)0x7fff001fefbf = t406;
    *(uint8_t*)0x7fff001fefbe = t407;
    *(uint8_t*)0x7fff001fefbd = t408;
    *(uint8_t*)0x7fff001fefbc = t409;
    *(uint8_t*)0x7fff001fefbb = t410;
    *(uint8_t*)0x7fff001fefba = t411;
    *(uint8_t*)0x7fff001fefb9 = t412;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d30bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816489c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816489d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18052330c: push rbp
    *(uint8_t*)0x7fff001fee37 = t406;
    *(uint8_t*)0x7fff001fee36 = t407;
    *(uint8_t*)0x7fff001fee35 = t408;
    *(uint8_t*)0x7fff001fee34 = t409;
    *(uint8_t*)0x7fff001fee33 = t410;
    *(uint8_t*)0x7fff001fee32 = t411;
    *(uint8_t*)0x7fff001fee31 = t412;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180523322: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x18052333b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8551b708f5df8e87;

    // 0x18052333e: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x18052334e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8551b708f5df8e88;

    // 0x180523358: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2840;

    // 0x18052336c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2859;

    // 0x180523391: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2905;

    // 0x1805233a4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x43ce48731e24440;

    // 0x1805233ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2943;

    // 0x1805233cb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2963;

    // 0x1805233dc: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2984;

    // 0x1805233eb: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3005;

    // 0x1805233fa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3026;

    // 0x18052346d: cmp rdi, rax
    *(bytes<0>*)<sym> = t413;

    // 0x180523473: mov edi, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x180523475: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t415;
    *(uint32_t*)0x7fff001fedc4 = t414;

    // 0x1805234aa: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t416;
    *(uint8_t*)0x7fff001fee16 = t417;
    *(uint8_t*)0x7fff001fee15 = t418;
    *(uint8_t*)0x7fff001fee14 = t419;
    *(uint8_t*)0x7fff001fee13 = t420;
    *(uint8_t*)0x7fff001fee12 = t421;
    *(uint8_t*)0x7fff001fee11 = t422;
    *(uint64_t*)0x7fff001fee10 = v3136;

    // 0x1805234b8: cmp rsi, rax
    *(bytes<0>*)<sym> = t423;

    // 0x1805234bf: mov byte ptr [rbp - 6], r8b
    *(uint8_t*)0x7fff001fee2a = t424;
    *(uint8_t*)0x7fff001fee2a = t424;

    // 0x1805234ef: mov eax, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x180523504: cmp rsi, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x18052350a: mov r13d, edx
    *(bytes<0>*)<sym> = t427;

    // 0x18052350d: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t428;
    *(uint32_t*)0x7fff001fedc8 = t427;

    // 0x180523572: movzx eax, al
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x180523575: and eax, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x180523578: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t432;
    *(uint8_t*)0x7fff001fede6 = t433;
    *(uint8_t*)0x7fff001fede5 = t434;
    *(uint8_t*)0x7fff001fede4 = t435;
    *(uint8_t*)0x7fff001fede3 = t436;
    *(uint8_t*)0x7fff001fede2 = t437;
    *(uint8_t*)0x7fff001fede1 = t438;
    *(uint64_t*)0x7fff001fede0 = v3482;

    // 0x18052357c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2939;

    // 0x180523598: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t439;
    *(uint8_t*)0x7fff001fee06 = t440;
    *(uint8_t*)0x7fff001fee05 = t441;
    *(uint8_t*)0x7fff001fee04 = t442;
    *(uint8_t*)0x7fff001fee03 = t443;
    *(uint8_t*)0x7fff001fee02 = t444;
    *(uint8_t*)0x7fff001fee01 = t445;
    *(uint64_t*)0x7fff001fee00 = v3533;

    // 0x1805235a0: mov byte ptr [rbp - 5], r8b
    *(uint8_t*)0x7fff001fee2b = t446;
    *(uint8_t*)0x7fff001fee2b = t446;

    // 0x1805235ae: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t447;
    *(uint8_t*)0x7fff001fed4e = t448;
    *(uint8_t*)0x7fff001fed4d = t449;
    *(uint8_t*)0x7fff001fed4c = t450;
    *(uint8_t*)0x7fff001fed4b = t451;
    *(uint8_t*)0x7fff001fed4a = t452;
    *(uint8_t*)0x7fff001fed49 = t453;
    *(uint64_t*)0x7fff001fed48 = v3377;

    // 0x1805235da: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t454;
    *(uint8_t*)0x7fff001fed56 = t455;
    *(uint8_t*)0x7fff001fed55 = t456;
    *(uint8_t*)0x7fff001fed54 = t457;
    *(uint8_t*)0x7fff001fed53 = t458;
    *(uint8_t*)0x7fff001fed52 = t459;
    *(uint8_t*)0x7fff001fed51 = t460;
    *(uint64_t*)0x7fff001fed50 = v3462;

    // 0x1805235f0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t461;
    *(uint8_t*)0x7fff001fed2e = t462;
    *(uint8_t*)0x7fff001fed2d = t463;
    *(uint8_t*)0x7fff001fed2c = t464;
    *(uint8_t*)0x7fff001fed2b = t465;
    *(uint8_t*)0x7fff001fed2a = t466;
    *(uint8_t*)0x7fff001fed29 = t467;
    *(uint64_t*)0x7fff001fed28 = v3646;

    // 0x1805235fd: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3664;

    // 0x180523630: mov edx, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x18052364b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t469;
    *(uint8_t*)0x7fff001fed36 = t470;
    *(uint8_t*)0x7fff001fed35 = t471;
    *(uint8_t*)0x7fff001fed34 = t472;
    *(uint8_t*)0x7fff001fed33 = t473;
    *(uint8_t*)0x7fff001fed32 = t474;
    *(uint8_t*)0x7fff001fed31 = t475;
    *(uint64_t*)0x7fff001fed30 = v3763;

    // 0x180523655: mov eax, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x180523657: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t477;
    *(uint32_t*)0x7fff001fedcc = t476;

    // 0x1805236b5: movzx ecx, dl
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x1805236b8: and ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1805236bd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t481;
    *(uint8_t*)0x7fff001fedbe = t482;
    *(uint8_t*)0x7fff001fedbd = t483;
    *(uint8_t*)0x7fff001fedbc = t484;
    *(uint8_t*)0x7fff001fedbb = t485;
    *(uint8_t*)0x7fff001fedba = t486;
    *(uint8_t*)0x7fff001fedb9 = t487;
    *(uint64_t*)0x7fff001fedb8 = v3902;

    // 0x1805236dd: cmp r13, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x1805236e4: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t489;
    *(uint8_t*)0x7fff001fee2c = t489;

    // 0x1805236f2: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t490;
    *(uint8_t*)0x7fff001fed8e = t491;
    *(uint8_t*)0x7fff001fed8d = t492;
    *(uint8_t*)0x7fff001fed8c = t493;
    *(uint8_t*)0x7fff001fed8b = t494;
    *(uint8_t*)0x7fff001fed8a = t495;
    *(uint8_t*)0x7fff001fed89 = t496;
    *(uint64_t*)0x7fff001fed88 = v3045;

    // 0x18052371b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t497;
    *(uint8_t*)0x7fff001fed6e = t498;
    *(uint8_t*)0x7fff001fed6d = t499;
    *(uint8_t*)0x7fff001fed6c = t500;
    *(uint8_t*)0x7fff001fed6b = t501;
    *(uint8_t*)0x7fff001fed6a = t502;
    *(uint8_t*)0x7fff001fed69 = t503;
    *(uint64_t*)0x7fff001fed68 = v3940;

    // 0x18052372f: cmp r10, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x180523736: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t505;
    *(uint8_t*)0x7fff001fee2d = t505;

    // 0x180523770: cmp r10, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x180523777: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t507;
    *(uint8_t*)0x7fff001fee2e = t507;

    // 0x18052377b: mov ecx, edi
    *(bytes<0>*)<sym> = t508;

    // 0x180523783: movzx r13d, cl
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x18052378a: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4147;

    // 0x180523794: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4165;

    // 0x18052379e: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4178;

    // 0x1805237a9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4196;

    // 0x1805237e6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xdd;
    *(uint8_t*)0x7fff001fed1e = 0x1f;
    *(uint8_t*)0x7fff001fed1d = 0x8a;
    *(uint8_t*)0x7fff001fed1c = 0x46;
    *(uint8_t*)0x7fff001fed1b = 0x6b;
    *(uint8_t*)0x7fff001fed1a = 0xbe;
    *(uint8_t*)0x7fff001fed19 = 0x8;
    *(uint64_t*)0x7fff001fed18 = v4250;

    // 0x1805237f5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t511;
    *(uint8_t*)0x7fff001fed16 = t512;
    *(uint8_t*)0x7fff001fed15 = t513;
    *(uint8_t*)0x7fff001fed14 = t514;
    *(uint8_t*)0x7fff001fed13 = t515;
    *(uint8_t*)0x7fff001fed12 = t516;
    *(uint8_t*)0x7fff001fed11 = t517;
    *(uint64_t*)0x7fff001fed10 = v4269;

    // 0x180523807: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xe2;
    *(uint8_t*)0x7fff001fedd6 = 0xe8;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0xef;
    *(uint8_t*)0x7fff001fedd3 = 0xf2;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0x2e;
    *(uint64_t*)0x7fff001fedd0 = v4286;

    // 0x180523816: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v4307;

    // 0x180523827: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x7e;
    *(uint8_t*)0x7fff001fedb6 = 0x2b;
    *(uint8_t*)0x7fff001fedb5 = 0x1f;
    *(uint8_t*)0x7fff001fedb4 = 0x52;
    *(uint8_t*)0x7fff001fedb3 = 0xf8;
    *(uint8_t*)0x7fff001fedb2 = 0xac;
    *(uint8_t*)0x7fff001fedb1 = 0x59;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x18052382b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x43ce48731e2443f;

    // 0x18052382e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1805238a2: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x1d;
    *(uint8_t*)0x7fff001fedfe = 0x17;
    *(uint8_t*)0x7fff001fedfd = 0xbd;
    *(uint8_t*)0x7fff001fedfc = 0x10;
    *(uint8_t*)0x7fff001fedfb = 0xd;
    *(uint8_t*)0x7fff001fedfa = 0x40;
    *(uint8_t*)0x7fff001fedf9 = 0xd1;
    *(uint64_t*)0x7fff001fedf8 = v4453;

    // 0x1805238ad: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4472;

    // 0x1805238b4: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1805238c6: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x81;
    *(uint8_t*)0x7fff001fee1e = 0x4b;
    *(uint8_t*)0x7fff001fee1d = 0xc1;
    *(uint8_t*)0x7fff001fee1c = 0xa4;
    *(uint8_t*)0x7fff001fee1b = 0x86;
    *(uint8_t*)0x7fff001fee1a = 0x7d;
    *(uint8_t*)0x7fff001fee19 = 0x20;
    *(uint64_t*)0x7fff001fee18 = v4506;

    // 0x1805238ce: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t518;
    *(uint8_t*)0x7fff001fed86 = t519;
    *(uint8_t*)0x7fff001fed85 = t520;
    *(uint8_t*)0x7fff001fed84 = t521;
    *(uint8_t*)0x7fff001fed83 = t522;
    *(uint8_t*)0x7fff001fed82 = t523;
    *(uint8_t*)0x7fff001fed81 = t524;
    *(uint64_t*)0x7fff001fed80 = v4519;

    // 0x1805238d9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v4532;

    // 0x1805238e1: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t525;
    *(uint8_t*)0x7fff001fed76 = t526;
    *(uint8_t*)0x7fff001fed75 = t527;
    *(uint8_t*)0x7fff001fed74 = t528;
    *(uint8_t*)0x7fff001fed73 = t529;
    *(uint8_t*)0x7fff001fed72 = t530;
    *(uint8_t*)0x7fff001fed71 = t531;
    *(uint64_t*)0x7fff001fed70 = v4545;

    // 0x1805238ef: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t532;
    *(uint8_t*)0x7fff001fed66 = t533;
    *(uint8_t*)0x7fff001fed65 = t534;
    *(uint8_t*)0x7fff001fed64 = t535;
    *(uint8_t*)0x7fff001fed63 = t536;
    *(uint8_t*)0x7fff001fed62 = t537;
    *(uint8_t*)0x7fff001fed61 = t538;
    *(uint64_t*)0x7fff001fed60 = v4558;

    // 0x1805238fd: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t539;
    *(uint8_t*)0x7fff001fed7e = t540;
    *(uint8_t*)0x7fff001fed7d = t541;
    *(uint8_t*)0x7fff001fed7c = t542;
    *(uint8_t*)0x7fff001fed7b = t543;
    *(uint8_t*)0x7fff001fed7a = t544;
    *(uint8_t*)0x7fff001fed79 = t545;
    *(uint64_t*)0x7fff001fed78 = v4571;

    // 0x18052390b: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t546;
    *(uint8_t*)0x7fff001fed26 = t547;
    *(uint8_t*)0x7fff001fed25 = t548;
    *(uint8_t*)0x7fff001fed24 = t549;
    *(uint8_t*)0x7fff001fed23 = t550;
    *(uint8_t*)0x7fff001fed22 = t551;
    *(uint8_t*)0x7fff001fed21 = t552;
    *(uint64_t*)0x7fff001fed20 = v4584;

    // 0x180523939: movdqu xmmword ptr [r8 + rax], xmm1
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x1d17bd100d40d14a;

    // 0x180523982: mov qword ptr [r8 + r11], r10
    *(uint64_t*)0x7fff001fecf0 = v4709;

    // 0x180523a1c: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x23;
    *(uint8_t*)0x7fff001fecf6 = 0x28;
    *(uint8_t*)0x7fff001fecf5 = 0x3e;
    *(uint8_t*)0x7fff001fecf4 = 0xb0;
    *(uint64_t*)0x7fff001fecf0 = v4887;

    // 0x180523a60: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x5;
    *(uint8_t*)0x7fff001fecf2 = 0x3e;
    *(uint8_t*)0x7fff001fecf1 = 0xd1;
    *(uint32_t*)0x7fff001fecf0 = 0x53ed136;

    // 0x180523ae1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t553;
    *(uint8_t*)0x7fff001fee0e = t554;
    *(uint8_t*)0x7fff001fee0d = t555;
    *(uint8_t*)0x7fff001fee0c = t556;
    *(uint8_t*)0x7fff001fee0b = t557;
    *(uint8_t*)0x7fff001fee0a = t558;
    *(uint8_t*)0x7fff001fee09 = t559;
    *(uint64_t*)0x7fff001fee08 = v5104;

    // 0x180523ba3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t560;
    *(uint8_t*)0x7fff001fee16 = t561;
    *(uint8_t*)0x7fff001fee15 = t562;
    *(uint8_t*)0x7fff001fee14 = t563;
    *(uint8_t*)0x7fff001fee13 = t564;
    *(uint8_t*)0x7fff001fee12 = t565;
    *(uint8_t*)0x7fff001fee11 = t566;
    *(uint64_t*)0x7fff001fee10 = v5330;

    // 0x180523bf6: movzx edx, bl
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x180523cce: mov eax, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x180523cd1: and eax, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x180523cd3: add eax, eax
    *(bytes<0>*)<sym> = t571;

    // 0x180523cd5: lea ebx, [r10 + rcx]
    *(bytes<0>*)<sym> = t572;

    // 0x180523cdf: and ebx, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x180523ce2: neg eax
    *(bytes<0>*)<sym> = t574;

    // 0x180523ce4: add r10d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x180523ce7: add r10d, 0x164080
    *(bytes<0>*)<sym> = t576;

    // 0x180523cee: and r10d, r14d
    *(bytes<0>*)<sym> = t577;

    // 0x180523cff: and r15d, 0x1bad34
    *(bytes<0>*)<sym> = t578;

    // 0x180523d08: cmp ebx, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x180523d11: cmp r10d, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x180523d18: add eax, esi
    *(bytes<0>*)<sym> = t581;

    // 0x180523d1f: lea ebx, [rax + rcx]
    *(bytes<0>*)<sym> = t582;

    // 0x180523d24: and edi, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x180523d27: sub ebx, r15d
    *(bytes<0>*)<sym> = t584;

    // 0x180523d2a: sub ebx, r13d
    *(bytes<0>*)<sym> = t585;

    // 0x180523d2d: and r14d, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x180523d42: and r8d, 0xf532f
    *(bytes<0>*)<sym> = t587;

    // 0x180523d4b: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t588;

    // 0x180523d53: and ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x180523d5c: cmp edi, esi
    *(bytes<0>*)<sym> = t590;

    // 0x180523d61: or eax, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x180523d63: or r15d, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x180523d66: neg r15d
    *(bytes<0>*)<sym> = t593;

    // 0x180523d6b: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t594;

    // 0x180523d75: and ecx, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x180523d7a: cmp r14d, edi
    *(bytes<0>*)<sym> = t596;

    // 0x180523d88: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = t597;
    *(uint8_t*)0x7fff001fee46 = t598;
    *(uint8_t*)0x7fff001fee45 = t599;
    *(uint8_t*)0x7fff001fee44 = t600;
    *(uint8_t*)0x7fff001fee43 = t601;
    *(uint8_t*)0x7fff001fee42 = t602;
    *(uint8_t*)0x7fff001fee41 = t603;
    *(uint64_t*)0x7fff001fee40 = v5995;

    // 0x180523d8b: mov qword ptr [rdi + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t604;
    *(uint8_t*)0x7fff001fee7e = t605;
    *(uint8_t*)0x7fff001fee7d = t606;
    *(uint8_t*)0x7fff001fee7c = t607;
    *(uint8_t*)0x7fff001fee7b = t608;
    *(uint8_t*)0x7fff001fee7a = t609;
    *(uint8_t*)0x7fff001fee79 = t610;
    *(uint64_t*)0x7fff001fee78 = v5461;

    // 0x180523d8f: mov qword ptr [rdi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t611;
    *(uint8_t*)0x7fff001feebe = t612;
    *(uint8_t*)0x7fff001feebd = t613;
    *(uint8_t*)0x7fff001feebc = t614;
    *(uint8_t*)0x7fff001feebb = t615;
    *(uint8_t*)0x7fff001feeba = t616;
    *(uint8_t*)0x7fff001feeb9 = t617;
    *(uint64_t*)0x7fff001feeb8 = v5543;

    // 0x180523d93: mov qword ptr [rdi + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t618;
    *(uint8_t*)0x7fff001feec6 = t619;
    *(uint8_t*)0x7fff001feec5 = t620;
    *(uint8_t*)0x7fff001feec4 = t621;
    *(uint8_t*)0x7fff001feec3 = t622;
    *(uint8_t*)0x7fff001feec2 = t623;
    *(uint8_t*)0x7fff001feec1 = t624;
    *(uint64_t*)0x7fff001feec0 = v5658;

    // 0x180523da1: or esi, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x180523da3: add esi, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x180523da6: add eax, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x180523da8: sub eax, esi
    *(bytes<0>*)<sym> = t628;

    // 0x180523db7: add eax, 0xfa997
    *(bytes<0>*)<sym> = t629;

    // 0x180523e2a: mov qword ptr [rdi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t630;
    *(uint8_t*)0x7fff001fef0e = t631;
    *(uint8_t*)0x7fff001fef0d = t632;
    *(uint8_t*)0x7fff001fef0c = t633;
    *(uint8_t*)0x7fff001fef0b = t634;
    *(uint8_t*)0x7fff001fef0a = t635;
    *(uint8_t*)0x7fff001fef09 = t636;
    *(uint64_t*)0x7fff001fef08 = v6222;

    // 0x180523e55: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6272;

    // 0x180523e63: mov qword ptr [rdi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t637;
    *(uint8_t*)0x7fff001fefbe = t638;
    *(uint8_t*)0x7fff001fefbd = t639;
    *(uint8_t*)0x7fff001fefbc = t640;
    *(uint8_t*)0x7fff001fefbb = t641;
    *(uint8_t*)0x7fff001fefba = t642;
    *(uint8_t*)0x7fff001fefb9 = t643;
    *(uint64_t*)0x7fff001fefb8 = v6291;

    // 0x180523e73: mov ecx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x180523e7c: movzx edi, cl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x180523e92: mov ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t427;

    // 0x180523e98: movzx ecx, cl
    *(bytes<0>*)<sym> = t647;
    *(bytes<0>*)<sym> = t648;

    // 0x180523e9b: mov esi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t414;

    // 0x180523e9e: and esi, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x180523ea0: or esi, eax
    *(bytes<0>*)<sym> = t650;

    // 0x180523ea4: mov eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t476;

    // 0x180523eaf: movzx ecx, cl
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x180523eb9: and eax, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x180523ebb: or eax, edi
    *(bytes<0>*)<sym> = t654;

    // 0x180523eda: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t655;
    *(uint8_t*)0x7fff001fefce = t656;
    *(uint8_t*)0x7fff001fefcd = t657;
    *(uint8_t*)0x7fff001fefcc = t658;
    *(uint8_t*)0x7fff001fefcb = t659;
    *(uint8_t*)0x7fff001fefca = t660;
    *(uint8_t*)0x7fff001fefc9 = t661;
    *(uint64_t*)0x7fff001fefc8 = v6478;

    // 0x180523ee2: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t662;
    *(uint8_t*)0x7fff001fefc6 = t663;
    *(uint8_t*)0x7fff001fefc5 = t664;
    *(uint8_t*)0x7fff001fefc4 = t665;
    *(uint8_t*)0x7fff001fefc3 = t666;
    *(uint8_t*)0x7fff001fefc2 = t667;
    *(uint8_t*)0x7fff001fefc1 = t668;
    *(uint64_t*)0x7fff001fefc0 = v6470;

    // 0x180523f3d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v6594;

    // 0x180523f56: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t676;
    *(uint8_t*)0x7fff001fefe6 = t677;
    *(uint8_t*)0x7fff001fefe5 = t678;
    *(uint8_t*)0x7fff001fefe4 = t679;
    *(uint8_t*)0x7fff001fefe3 = t680;
    *(uint8_t*)0x7fff001fefe2 = t681;
    *(uint8_t*)0x7fff001fefe1 = t682;
    *(uint64_t*)0x7fff001fefe0 = v6623;

    // 0x1803c2591: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1803c2596;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t683;

    // 0x1803c259e: call 0x1801f79d6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1803c25a3;

    // 0x1801f79d6: push r15
    *(uint8_t*)0x7fff001feff7 = t684;
    *(uint8_t*)0x7fff001feff6 = t685;
    *(uint8_t*)0x7fff001feff5 = t686;
    *(uint8_t*)0x7fff001feff4 = t687;
    *(uint8_t*)0x7fff001feff3 = t688;
    *(uint8_t*)0x7fff001feff2 = t689;
    *(uint8_t*)0x7fff001feff1 = t690;
    *(uint64_t*)0x7fff001feff0 = v6832;

    // 0x1801f79d8: push r14
    *(uint8_t*)0x7fff001fefef = t691;
    *(uint8_t*)0x7fff001fefee = t692;
    *(uint8_t*)0x7fff001fefed = t693;
    *(uint8_t*)0x7fff001fefec = t694;
    *(uint8_t*)0x7fff001fefeb = t695;
    *(uint8_t*)0x7fff001fefea = t696;
    *(uint8_t*)0x7fff001fefe9 = t697;
    *(uint64_t*)0x7fff001fefe8 = v6836;

    // 0x1801f79da: push r13
    *(uint8_t*)0x7fff001fefe7 = t698;
    *(uint8_t*)0x7fff001fefe6 = t699;
    *(uint8_t*)0x7fff001fefe5 = t700;
    *(uint8_t*)0x7fff001fefe4 = t701;
    *(uint8_t*)0x7fff001fefe3 = t702;
    *(uint8_t*)0x7fff001fefe2 = t703;
    *(uint8_t*)0x7fff001fefe1 = t704;
    *(uint64_t*)0x7fff001fefe0 = v6856;

    // 0x1801f79dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6846;

    // 0x1801f79de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t705;
    *(uint8_t*)0x7fff001fefd6 = t706;
    *(uint8_t*)0x7fff001fefd5 = t707;
    *(uint8_t*)0x7fff001fefd4 = t708;
    *(uint8_t*)0x7fff001fefd3 = t709;
    *(uint8_t*)0x7fff001fefd2 = t710;
    *(uint8_t*)0x7fff001fefd1 = t711;
    *(uint64_t*)0x7fff001fefd0 = v6852;

    // 0x1801f79df: push rdi
    *(uint8_t*)0x7fff001fefcf = t712;
    *(uint8_t*)0x7fff001fefce = t713;
    *(uint8_t*)0x7fff001fefcd = t714;
    *(uint8_t*)0x7fff001fefcc = t715;
    *(uint8_t*)0x7fff001fefcb = t716;
    *(uint8_t*)0x7fff001fefca = t717;
    *(uint8_t*)0x7fff001fefc9 = t718;
    *(uint64_t*)0x7fff001fefc8 = v6810;

    // 0x1801f79e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t719;
    *(uint8_t*)0x7fff001fefc6 = t720;
    *(uint8_t*)0x7fff001fefc5 = t721;
    *(uint8_t*)0x7fff001fefc4 = t722;
    *(uint8_t*)0x7fff001fefc3 = t723;
    *(uint8_t*)0x7fff001fefc2 = t724;
    *(uint8_t*)0x7fff001fefc1 = t725;
    *(uint64_t*)0x7fff001fefc0 = v6866;

    // 0x1801f79e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t726;
    *(uint8_t*)0x7fff001fefbe = t727;
    *(uint8_t*)0x7fff001fefbd = t728;
    *(uint8_t*)0x7fff001fefbc = t729;
    *(uint8_t*)0x7fff001fefbb = t730;
    *(uint8_t*)0x7fff001fefba = t731;
    *(uint8_t*)0x7fff001fefb9 = t732;
    *(uint64_t*)0x7fff001fefb8 = v6844;

    // 0x1801f79e9: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef5f = t733;
    *(uint8_t*)0x7fff001fef5e = t734;
    *(uint8_t*)0x7fff001fef5d = t735;
    *(uint8_t*)0x7fff001fef5c = t736;
    *(uint8_t*)0x7fff001fef5b = t737;
    *(uint8_t*)0x7fff001fef5a = t738;
    *(uint8_t*)0x7fff001fef59 = t739;
    *(uint64_t*)0x7fff001fef58 = v6816;

    // 0x1801f79ee: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fef7f = t740;
    *(uint8_t*)0x7fff001fef7e = t741;
    *(uint8_t*)0x7fff001fef7d = t742;
    *(uint8_t*)0x7fff001fef7c = t743;
    *(uint8_t*)0x7fff001fef7b = t744;
    *(uint8_t*)0x7fff001fef7a = t745;
    *(uint8_t*)0x7fff001fef79 = t746;
    *(uint64_t*)0x7fff001fef78 = v6826;

    // 0x1801f7a2c: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fef6f = t747;
    *(uint8_t*)0x7fff001fef6e = t748;
    *(uint8_t*)0x7fff001fef6d = t749;
    *(uint8_t*)0x7fff001fef6c = t750;
    *(uint8_t*)0x7fff001fef6b = t751;
    *(uint8_t*)0x7fff001fef6a = t752;
    *(uint8_t*)0x7fff001fef69 = t753;
    *(uint64_t*)0x7fff001fef68 = v7015;

    // 0x1801f7a38: imul r12d, r11d, 0x3b9e6440
    *(bytes<0>*)<sym> = t754;

    // 0x1801f7a3f: xor r12d, 0x5b5eeeff
    *(bytes<0>*)<sym> = t755;

    // 0x1801f7a5e: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fef57 = t756;
    *(uint8_t*)0x7fff001fef56 = t757;
    *(uint8_t*)0x7fff001fef55 = t758;
    *(uint8_t*)0x7fff001fef54 = t759;
    *(uint8_t*)0x7fff001fef53 = t760;
    *(uint8_t*)0x7fff001fef52 = t761;
    *(uint8_t*)0x7fff001fef51 = t762;
    *(uint64_t*)0x7fff001fef50 = v6838;

    // 0x1801f7a69: mov r15d, r14d
    *(bytes<0>*)<sym> = t763;

    // 0x1801f7a6c: and r15d, 0x3fffff
    *(bytes<0>*)<sym> = t764;

    // 0x1801f7aaa: mov qword ptr [rsp + 0x30], r11
    *(uint8_t*)0x7fff001fef67 = t765;
    *(uint8_t*)0x7fff001fef66 = t766;
    *(uint8_t*)0x7fff001fef65 = t767;
    *(uint8_t*)0x7fff001fef64 = t768;
    *(uint8_t*)0x7fff001fef63 = t769;
    *(uint8_t*)0x7fff001fef62 = t770;
    *(uint8_t*)0x7fff001fef61 = t771;
    *(uint64_t*)0x7fff001fef60 = v7063;

    // 0x1801f7ac2: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f7ad9: call r13
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0x7a;
    *(uint64_t*)0x7fff001fef28 = 0x1801f7adc;

    // 0x15fecebbe888d1c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
