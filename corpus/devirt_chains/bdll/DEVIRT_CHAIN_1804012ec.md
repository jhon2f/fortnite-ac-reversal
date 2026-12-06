# Devirtualized pseudocode — chain bdll_1804012ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804012ec` |
| seed | `0x25cf2d6336aec9bc` |
| insns_emulated | `4000` |
| expected_insns | `982` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1718` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 903 |
| raw mem_writes | 7350 |
| stmts after lifting | 8253 |
| constant-only writes before fold | 7202 |
| constant-only writes after fold  | 7202 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 6484 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xc7056d7d4112bcfe
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x171a
```

## CSE common sub-expressions

```
    t1 = (v2953 + v2835)
    t2 = (v2955 + v2946)
    t3 = (v3162 - v2835)
    t4 = (v3172 - v3155)
    t5 = (v3195 + v3187)
    t6 = (v3138 ^ v3036)
    t7 = (v3155 + v2835)
    t8 = (v3229 + v3286)
    t9 = (v3450 - v2835)
   t10 = (v3463 + v3443)
   t11 = (v3471 - v3155)
   t12 = (v3495 + v3487)
   t13 = concat(0x0, 0x0, 0x0, 0x0, v3435, v3436, v3437, v3438)
   t14 = (0x78 + v3589)
   t15 = (v3604 & v3602)
   t16 = (v3613 >> 0x29)
   t17 = zext<?>(v3630)
   t18 = (v3631 << 0x29)
   t19 = (v3606 - v2835)
   t20 = (v3646 + v3639)
   t21 = (v2835 - v2881)
   t22 = (v3672 + v3662)
   t23 = (v3687 + v3679)
   t24 = (v3748 + v3662)
   t25 = (v3763 + v3755)
   t26 = (v3786 + v3662)
   t27 = (v3801 + v3793)
   t28 = (v3900 + v3662)
   t29 = (v3915 + v3907)
   t30 = zext<?>(v4000)
   t31 = (v4005 ^ v4003)
   t32 = (v4007 * v4003)
   t33 = (v4018 >> 0x3c)
   t34 = (v4027 >> 0x20)
   t35 = (v4029 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t36 = (v4045 ^ v4043)
   t37 = (v4047 * v4043)
   t38 = (v4058 >> 0x3c)
   t39 = (v4067 >> 0x20)
   t40 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t41 = (v4036 ^ v4014)
   t42 = (v4083 * v4003)
   t43 = (v4076 ^ v4054)
   t44 = (v4094 * v4043)
   t45 = (v4101 ^ v4090)
   t46 = concat(extract<63:8>(v4287), ((v4302 == 1) ? 0x1 : 0x0))
   t47 = (v4323 ^ v4310)
   t48 = (v4325 * v4310)
   t49 = (v4336 >> 0x3c)
   t50 = (v4345 >> 0x20)
   t51 = (v4347 >> (zext<64>(extract<7:0>(v4338)) & 0x3f))
   t52 = (v4354 ^ v4332)
   t53 = (v4361 * v4310)
   t54 = (v4368 ^ v4090)
   t55 = concat(extract<63:8>(v4054), ((v4398 == 1) ? 0x1 : 0x0))
   t56 = (v4001 ^ v4406)
   t57 = (v4408 * v4406)
   t58 = (v4419 >> 0x3c)
   t59 = (v4428 >> 0x20)
   t60 = (v4430 >> (zext<64>(extract<7:0>(v4421)) & 0x3f))
   t61 = (v4437 ^ v4415)
   t62 = (v4444 * v4406)
   t63 = zext<?>(v4455)
   t64 = concat(extract<63:8>(v4456), (((v4398 == 1) ? 0x1 : 0x0) & ((v4302 == 1) ? 0x1 : 0x0)))
   t65 = (v4451 ^ v4090)
   t66 = concat(0x0, ((v4487 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4519)
   t68 = zext<?>(v4522)
   t69 = (v3992 * v4523)
   t70 = (v4516 + v4583)
   t71 = (v4948 ^ v4944)
   t72 = (v4950 * v4944)
   t73 = (v4961 >> 0x3c)
   t74 = (v4970 >> 0x20)
   t75 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t76 = (v4979 ^ v4957)
   t77 = (v4995 ^ v4993)
   t78 = (v4997 * v4993)
   t79 = (v5008 >> 0x3c)
   t80 = (v5017 >> 0x20)
   t81 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t82 = (v4986 * v4944)
   t83 = (v5026 ^ v5004)
   t84 = (v5037 * v4993)
   t85 = (v5033 ^ v5044)
   t86 = (v5057 ^ v5055)
   t87 = (v5059 * v5055)
   t88 = (v5070 >> 0x3c)
   t89 = (v5079 >> 0x20)
   t90 = (v5081 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
   t91 = (v5095 ^ v5048)
   t92 = (v5088 ^ v5066)
   t93 = (v5117 * v5055)
   t94 = (v5124 ^ v5044)
   t95 = (v5135 ^ v5128)
   t96 = (v5197 | v5137)
   t97 = concat(extract<63:8>(v5104), ((v5204 == 1) ? 0x1 : 0x0))
   t98 = (v5210 ^ v5208)
   t99 = (v5212 * v5208)
  t100 = (v5223 >> 0x3c)
  t101 = (v5232 >> 0x20)
  t102 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
  t103 = (v5241 ^ v5219)
  t104 = (v5248 * v5208)
  t105 = (v5255 ^ v5044)
  t106 = (v5275 ^ v5268)
  t107 = concat(0x0, ((v5289 == 1) ? 0x1 : 0x0))
  t108 = (v5297 ^ v5295)
  t109 = (v5299 * v5295)
  t110 = (v5310 >> 0x3c)
  t111 = (v5319 >> 0x20)
  t112 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
  t113 = (v5328 ^ v5306)
  t114 = (v5355 * v5295)
  t115 = (v5362 ^ v5044)
  t116 = (v5402 + v5394)
  t117 = (v5420 ^ v5416)
  t118 = (v5422 * v5416)
  t119 = (v5433 >> 0x3c)
  t120 = (v5442 >> 0x20)
  t121 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
  t122 = (v5451 ^ v5429)
  t123 = (v5476 * v5416)
  t124 = (v5489 ^ v5487)
  t125 = (v5491 * v5487)
  t126 = (v5502 >> 0x3c)
  t127 = (v5511 >> 0x20)
  t128 = (v5513 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
  t129 = (v5520 ^ v5498)
  t130 = (v5527 * v5487)
  t131 = (v5483 ^ v5534)
  t132 = (v5547 ^ v5545)
  t133 = (v5549 * v5545)
  t134 = (v5560 >> 0x3c)
  t135 = (v5569 >> 0x20)
  t136 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
  t137 = (v5585 ^ v5538)
  t138 = (v5578 ^ v5556)
  t139 = (v5605 * v5545)
  t140 = (v5612 ^ v5534)
  t141 = (v5625 ^ v5623)
  t142 = (v5627 * v5623)
  t143 = (v5638 >> 0x3c)
  t144 = (v5647 >> 0x20)
  t145 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
  t146 = (v5663 ^ v5616)
  t147 = (v5656 ^ v5634)
  t148 = (v5683 * v5623)
  t149 = (v5690 ^ v5534)
  t150 = (v5701 ^ v5694)
  t151 = (v5749 | v5587)
  t152 = (v5751 | v5710)
  t153 = concat(0x0, ((v5770 == 1) ? 0x1 : 0x0))
  t154 = (v5776 ^ v5774)
  t155 = (v5780 * v5774)
  t156 = (v5791 >> 0x3c)
  t157 = (v5800 >> 0x20)
  t158 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t159 = (v5809 ^ v5787)
  t160 = (v5816 * v5774)
  t161 = (v5823 ^ v5534)
  t162 = (v5860 ^ v5858)
  t163 = (v5862 * v5858)
  t164 = (v5873 >> 0x3c)
  t165 = (v5882 >> 0x20)
  t166 = (v5884 >> (zext<64>(extract<7:0>(v5875)) & 0x3f))
  t167 = (v5898 + v5850)
  t168 = (v5891 ^ v5869)
  t169 = (v5908 * v5858)
  t170 = (v5915 ^ v4090)
  t171 = (v5969 + v5961)
  t172 = (v5284 | v5097)
  t173 = (v6064 | v5137)
  t174 = zext<?>(v6171)
  t175 = concat(0x0, ((v6148 == 0) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v6148 == 0) ? 0x1 : 0x0) | 0x1))
  t177 = concat(0x0, ((((v6148 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3))
  t178 = (v6292 - v6299)
  t179 = (v6309 + v6301)
  t180 = (v6334 - v6341)
  t181 = (v6359 ^ v6357)
  t182 = (v6361 * v6357)
  t183 = (v6372 >> 0x3c)
  t184 = (v6381 >> 0x20)
  t185 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
  t186 = (v6397 + v6349)
  t187 = (v6299 ^ v6407)
  t188 = (v6409 * v6407)
  t189 = (v6420 >> 0x3c)
  t190 = (v6429 >> 0x20)
  t191 = (v6431 >> (zext<64>(extract<7:0>(v6422)) & 0x3f))
  t192 = (v6390 ^ v6368)
  t193 = (v6445 * v6357)
  t194 = (v6438 ^ v6416)
  t195 = (v6456 * v6407)
  t196 = (v6463 ^ v6452)
  t197 = (v6480 - v6341)
  t198 = (v6515 ^ v6467)
  t199 = (v6517 - v6341)
  t200 = (v6548 + v6540)
  t201 = (v6598 >> 0x2f)
  t202 = (v6600 - v6596)
  t203 = (v6571 & v6596)
  t204 = (v6627 + v6645)
  t205 = (v6665 * v6667)
  t206 = (v6669 + v6645)
  t207 = (v6645 + v6667)
  t208 = (v6689 ^ v6467)
  t209 = (v6724 + v6691)
  t210 = (v6774 + v6766)
  t211 = (v6792 * v6794)
  t212 = (v6796 - v6619)
  t213 = (v6794 - v6619)
  t214 = (v6834 - v6619)
  t215 = zext<?>(v6885)
  t216 = (v6888 * v6084)
  t217 = (v7074 * v7076)
  t218 = (v7082 * v7076)
  t219 = (v7084 + v3036)
  t220 = (v7096 + v7078)
  t221 = zext<?>(v7108)
  t222 = extract<63:0>(v6171)
  t223 = extract<63:0>(v7108)
  t224 = (v7121 - zext<?>(v7115))
  t225 = zext<?>(v7148)
  t226 = concat(extract<63:8>(v7149), (((v4487 == 1) ? 0x1 : 0x0) & ((v4302 == 1) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v7149), ((((v4487 == 1) ? 0x1 : 0x0) & ((v4302 == 1) ? 0x1 : 0x0)) & ((v4398 == 1) ? 0x1 : 0x0)))
  t228 = zext<?>(v7166)
  t229 = (v7185 | v5665)
  t230 = (v7187 | v5587)
  t231 = concat(extract<63:8>(v7032), ((v7199 == 0) ? 0x1 : 0x0))
  t232 = concat(0x0, (0x1 | ((v7199 == 0) ? 0x1 : 0x0)))
  t233 = zext<?>(v7307)
  t234 = (v7459 + v3099)
  t235 = (v7473 + v7469)
  t236 = zext<?>(v7483)
  t237 = extract<63:0>(v7483)
  t238 = (v7498 - zext<?>(v7492))
  t239 = (v7569 - v7567)
  t240 = (v7579 + v7571)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2048)
  t263 = extract<55:48>(v2048)
  t264 = extract<47:40>(v2048)
  t265 = extract<39:32>(v2048)
  t266 = extract<31:24>(v2048)
  t267 = extract<23:16>(v2048)
  t268 = extract<15:8>(v2048)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2247)
  t298 = extract<55:48>(v2247)
  t299 = extract<47:40>(v2247)
  t300 = extract<39:32>(v2247)
  t301 = extract<31:24>(v2247)
  t302 = extract<23:16>(v2247)
  t303 = extract<15:8>(v2247)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2057)
  t319 = extract<55:48>(v2057)
  t320 = extract<47:40>(v2057)
  t321 = extract<39:32>(v2057)
  t322 = extract<31:24>(v2057)
  t323 = extract<23:16>(v2057)
  t324 = extract<15:8>(v2057)
  t325 = extract<63:56>(v2807)
  t326 = extract<55:48>(v2807)
  t327 = extract<47:40>(v2807)
  t328 = extract<39:32>(v2807)
  t329 = extract<31:24>(v2807)
  t330 = extract<23:16>(v2807)
  t331 = extract<15:8>(v2807)
  t332 = extract<63:56>(v2820)
  t333 = extract<55:48>(v2820)
  t334 = extract<47:40>(v2820)
  t335 = extract<39:32>(v2820)
  t336 = extract<31:24>(v2820)
  t337 = extract<23:16>(v2820)
  t338 = extract<15:8>(v2820)
  t339 = extract<63:56>(v2984)
  t340 = extract<55:48>(v2984)
  t341 = extract<47:40>(v2984)
  t342 = extract<39:32>(v2984)
  t343 = extract<31:24>(v2984)
  t344 = extract<23:16>(v2984)
  t345 = extract<15:8>(v2984)
  t346 = extract<63:56>(v2997)
  t347 = extract<55:48>(v2997)
  t348 = extract<47:40>(v2997)
  t349 = extract<39:32>(v2997)
  t350 = extract<31:24>(v2997)
  t351 = extract<23:16>(v2997)
  t352 = extract<15:8>(v2997)
  t353 = extract<63:56>(v3010)
  t354 = extract<55:48>(v3010)
  t355 = extract<47:40>(v3010)
  t356 = extract<39:32>(v3010)
  t357 = extract<31:24>(v3010)
  t358 = extract<23:16>(v3010)
  t359 = extract<15:8>(v3010)
  t360 = extract<63:56>(v3036)
  t361 = extract<55:48>(v3036)
  t362 = extract<47:40>(v3036)
  t363 = extract<39:32>(v3036)
  t364 = extract<31:24>(v3036)
  t365 = extract<23:16>(v3036)
  t366 = extract<15:8>(v3036)
  t367 = extract<63:56>(v3099)
  t368 = extract<55:48>(v3099)
  t369 = extract<47:40>(v3099)
  t370 = extract<39:32>(v3099)
  t371 = extract<31:24>(v3099)
  t372 = extract<23:16>(v3099)
  t373 = extract<15:8>(v3099)
  t374 = extract<63:56>(v2963)
  t375 = extract<55:48>(v2963)
  t376 = extract<47:40>(v2963)
  t377 = extract<39:32>(v2963)
  t378 = extract<31:24>(v2963)
  t379 = extract<23:16>(v2963)
  t380 = extract<15:8>(v2963)
  t381 = extract<63:56>(v3164)
  t382 = extract<55:48>(v3164)
  t383 = extract<47:40>(v3164)
  t384 = extract<39:32>(v3164)
  t385 = extract<31:24>(v3164)
  t386 = extract<23:16>(v3164)
  t387 = extract<15:8>(v3164)
  t388 = extract<63:56>(v3205)
  t389 = extract<55:48>(v3205)
  t390 = extract<47:40>(v3205)
  t391 = extract<39:32>(v3205)
  t392 = extract<31:24>(v3205)
  t393 = extract<23:16>(v3205)
  t394 = extract<15:8>(v3205)
  t395 = extract<31:0>(v3010)
  t396 = extract<31:24>(v3432)
  t397 = extract<23:16>(v3432)
  t398 = extract<15:8>(v3432)
  t399 = extract<31:0>(v3432)
  t400 = extract<63:56>(v2835)
  t401 = extract<55:48>(v2835)
  t402 = extract<47:40>(v2835)
  t403 = extract<39:32>(v2835)
  t404 = extract<31:24>(v2835)
  t405 = extract<23:16>(v2835)
  t406 = extract<15:8>(v2835)
  t407 = (v3606 - 0x78)
  t408 = (extract<31:0>(v3615) + zext<?>(v3624))
  t409 = extract<63:56>(v3689)
  t410 = extract<55:48>(v3689)
  t411 = extract<47:40>(v3689)
  t412 = extract<39:32>(v3689)
  t413 = extract<31:24>(v3689)
  t414 = extract<23:16>(v3689)
  t415 = extract<15:8>(v3689)
  t416 = extract<63:56>(v3765)
  t417 = extract<55:48>(v3765)
  t418 = extract<47:40>(v3765)
  t419 = extract<39:32>(v3765)
  t420 = extract<31:24>(v3765)
  t421 = extract<23:16>(v3765)
  t422 = extract<15:8>(v3765)
  t423 = extract<63:56>(v3803)
  t424 = extract<55:48>(v3803)
  t425 = extract<47:40>(v3803)
  t426 = extract<39:32>(v3803)
  t427 = extract<31:24>(v3803)
  t428 = extract<23:16>(v3803)
  t429 = extract<15:8>(v3803)
  t430 = extract<63:56>(v4119)
  t431 = extract<55:48>(v4119)
  t432 = extract<47:40>(v4119)
  t433 = extract<39:32>(v4119)
  t434 = extract<31:24>(v4119)
  t435 = extract<23:16>(v4119)
  t436 = extract<15:8>(v4119)
  t437 = (v4287 - v4294)
  t438 = ((v4302 == 1) ? 0x1 : 0x0)
  t439 = extract<63:56>(v4001)
  t440 = extract<55:48>(v4001)
  t441 = extract<47:40>(v4001)
  t442 = extract<39:32>(v4001)
  t443 = extract<63:56>(v4090)
  t444 = extract<55:48>(v4090)
  t445 = extract<47:40>(v4090)
  t446 = extract<39:32>(v4090)
  t447 = extract<31:24>(v4090)
  t448 = extract<23:16>(v4090)
  t449 = extract<15:8>(v4090)
  t450 = (v4372 - v4390)
  t451 = ((v4398 == 1) ? 0x1 : 0x0)
  t452 = extract<31:0>(v4400)
  t453 = (v4465 - v4472)
  t454 = ((v4487 == 1) ? 0x1 : 0x0)
  t455 = extract<31:0>(v4489)
  t456 = (((v4398 == 1) ? 0x1 : 0x0) & ((v4302 == 1) ? 0x1 : 0x0))
  t457 = zext<?>(v4518)
  t458 = (v4519 & extract<31:0>(v4489))
  t459 = extract<63:56>(v4523)
  t460 = extract<55:48>(v4523)
  t461 = extract<47:40>(v4523)
  t462 = extract<39:32>(v4523)
  t463 = extract<31:24>(v4522)
  t464 = extract<23:16>(v4522)
  t465 = extract<15:8>(v4522)
  t466 = extract<63:56>(v5097)
  t467 = extract<55:48>(v5097)
  t468 = extract<47:40>(v5097)
  t469 = extract<39:32>(v5097)
  t470 = extract<31:24>(v5097)
  t471 = extract<23:16>(v5097)
  t472 = extract<15:8>(v5097)
  t473 = extract<63:56>(v5137)
  t474 = extract<55:48>(v5137)
  t475 = extract<47:40>(v5137)
  t476 = extract<39:32>(v5137)
  t477 = extract<31:24>(v5137)
  t478 = extract<23:16>(v5137)
  t479 = extract<15:8>(v5137)
  t480 = extract<63:56>(v5366)
  t481 = extract<55:48>(v5366)
  t482 = extract<47:40>(v5366)
  t483 = extract<39:32>(v5366)
  t484 = extract<31:24>(v5366)
  t485 = extract<23:16>(v5366)
  t486 = extract<15:8>(v5366)
  t487 = extract<63:56>(v5587)
  t488 = extract<55:48>(v5587)
  t489 = extract<47:40>(v5587)
  t490 = extract<39:32>(v5587)
  t491 = extract<31:24>(v5587)
  t492 = extract<23:16>(v5587)
  t493 = extract<15:8>(v5587)
  t494 = extract<63:56>(v5665)
  t495 = extract<55:48>(v5665)
  t496 = extract<47:40>(v5665)
  t497 = extract<39:32>(v5665)
  t498 = extract<31:24>(v5665)
  t499 = extract<23:16>(v5665)
  t500 = extract<15:8>(v5665)
  t501 = extract<63:56>(v5703)
  t502 = extract<55:48>(v5703)
  t503 = extract<47:40>(v5703)
  t504 = extract<39:32>(v5703)
  t505 = extract<31:24>(v5703)
  t506 = extract<23:16>(v5703)
  t507 = extract<15:8>(v5703)
  t508 = extract<63:56>(v6084)
  t509 = extract<55:48>(v6084)
  t510 = extract<47:40>(v6084)
  t511 = extract<39:32>(v6084)
  t512 = extract<31:24>(v6084)
  t513 = extract<23:16>(v6084)
  t514 = extract<15:8>(v6084)
  t515 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3435, v3436, v3437, v3438)
  t516 = ((((v6148 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3)
  t517 = zext<?>(v6884)
  t518 = extract<63:56>(v6923)
  t519 = extract<55:48>(v6923)
  t520 = extract<47:40>(v6923)
  t521 = extract<39:32>(v6923)
  t522 = concat(extract<31:0>((v6171 >> 0x60)), extract<31:0>((v6171 >> 0x40)), extract<31:0>((v6171 >> 0x60)), extract<31:0>((v6171 >> 0x40)))
  t523 = ((((v4487 == 1) ? 0x1 : 0x0) & ((v4302 == 1) ? 0x1 : 0x0)) & ((v4398 == 1) ? 0x1 : 0x0))
  t524 = zext<?>(v7165)
  t525 = extract<63:56>(v6899)
  t526 = extract<55:48>(v6899)
  t527 = extract<47:40>(v6899)
  t528 = extract<39:32>(v6899)
  t529 = extract<31:24>(v6899)
  t530 = extract<23:16>(v6899)
  t531 = extract<15:8>(v6899)
  t532 = extract<63:56>(v7227)
  t533 = extract<55:48>(v7227)
  t534 = extract<47:40>(v7227)
  t535 = extract<39:32>(v7227)
  t536 = extract<63:56>(v6958)
  t537 = extract<55:48>(v6958)
  t538 = extract<47:40>(v6958)
  t539 = extract<39:32>(v6958)
  t540 = extract<31:24>(v6958)
  t541 = extract<23:16>(v6958)
  t542 = extract<15:8>(v6958)
  t543 = extract<63:56>(v7032)
  t544 = extract<55:48>(v7032)
  t545 = extract<47:40>(v7032)
  t546 = extract<39:32>(v7032)
  t547 = extract<31:24>(v7032)
  t548 = extract<23:16>(v7032)
  t549 = extract<15:8>(v7032)
  t550 = extract<63:56>(v7100)
  t551 = extract<55:48>(v7100)
  t552 = extract<47:40>(v7100)
  t553 = extract<39:32>(v7100)
  t554 = extract<31:24>(v7100)
  t555 = extract<23:16>(v7100)
  t556 = extract<15:8>(v7100)
  t557 = (0x1 | ((v7199 == 0) ? 0x1 : 0x0))
  t558 = zext<?>(v7306)
  t559 = extract<63:56>(v7475)
  t560 = extract<55:48>(v7475)
  t561 = extract<47:40>(v7475)
  t562 = extract<39:32>(v7475)
  t563 = extract<31:24>(v7475)
  t564 = extract<23:16>(v7475)
  t565 = extract<15:8>(v7475)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18176b8b7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808d4273: mov rbp, rsp
    rbp = v2770;

    // 0x1808d427d: mov rsi, r12
    rsi = v2673;

    // 0x1808d4280: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808d428b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1808d4294: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808d429d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1808d42a5: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1808d42ad: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1808d42ed: mov rcx, r12
    rcx = v2881;

    // 0x1808d4307: mov r14, rdi
    r14 = v2879;

    // 0x1808d4311: add rax, rdx
    rax = v2928;

    // 0x1808d432b: add rdx, r11
    rdx = t1;

    // 0x1808d432e: add rdx, rcx
    rdx = t2;

    // 0x1808d4331: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x1808d433c: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x1808d4347: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x1808d4355: mov rbx, qword ptr [rsi + 0xb8]
    rbx = v2054;

    // 0x1808d4371: mov rdi, qword ptr [rsi + 0x138]
    rdi = v2053;

    // 0x1808d439b: mov r9, qword ptr [rsi + 0x170]
    r9 = v2411;

    // 0x1808d43b0: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x1808d43da: mov rsi, qword ptr [rsi + 0x120]
    rsi = v2058;

    // 0x1808d43fc: mov rcx, r12
    rcx = v2881;

    // 0x1808d43ff: sub rcx, r11
    rcx = t3;

    // 0x1808d4402: mov rdx, rcx
    rdx = v3164;

    // 0x1808d4405: mov r15, rcx
    r15 = v3164;

    // 0x1808d440c: sub rdx, rax
    rdx = t4;

    // 0x1808d4419: add rcx, rdx
    rcx = t5;

    // 0x1808d441c: xor rsi, rdi
    rsi = t6;

    // 0x1808d442a: lea rsi, [rax + r11]
    rsi = t7;

    // 0x1808d442e: add rsi, rcx
    rsi = v3227;

    // 0x1808d4469: lea rdx, [rsi + rdi]
    rdx = t8;

    // 0x1808d4495: mov rsi, rdi
    rsi = v3311;

    // 0x1808d44b0: mov rdi, r8
    rdi = v2833;

    // 0x1808d44b3: mov r9, r8
    r9 = v2833;

    // 0x1808d44f2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x1808d4507: mov r8, r9
    r8 = v3362;

    // 0x1808d4511: sub r8, r11
    r8 = t9;

    // 0x1808d4514: add r8, rsi
    r8 = t10;

    // 0x1808d4517: sub r8, rax
    r8 = t11;

    // 0x1808d451a: sub r8, rcx
    r8 = v3479;

    // 0x1808d4527: add rax, r8
    rax = t12;

    // 0x1808d4535: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3023;

    // 0x1808d455f: imul rax, r15
    rax = v3174;

    // 0x1808d456a: mov rdx, qword ptr [rax + r11]
    rdx = t13;

    // 0x1808d4572: lea rax, [rdx + 0x78]
    rax = t14;

    // 0x1808d4580: and rsi, rax
    rsi = t15;

    // 0x1808d4583: mov rax, rdx
    rax = v3589;

    // 0x1808d4586: shr rax, 0x29
    rax = t16;

    // 0x1808d458e: adc eax, 0
    rax = t17;

    // 0x1808d4591: shl rax, 0x29
    rax = t18;

    // 0x1808d4595: sub rsi, r11
    rsi = t19;

    // 0x1808d4598: add rsi, rax
    rsi = t20;

    // 0x1808d459b: sub r11, r12
    r11 = t21;

    // 0x1808d45ab: add rcx, r11
    rcx = t22;

    // 0x1808d45b8: add rdx, rcx
    rdx = t23;

    // 0x1808d45ed: add rcx, r11
    rcx = t24;

    // 0x1808d45fa: add rdx, rcx
    rdx = t25;

    // 0x1808d460e: add rcx, r11
    rcx = t26;

    // 0x1808d461b: add rdx, rcx
    rdx = t27;

    // 0x1808d4671: add rcx, r11
    rcx = t28;

    // 0x1808d467e: add r14, rcx
    r14 = t29;

    // 0x1808d46cc: mov r15d, dword ptr [rbp - 0xb0]
    r15 = t30;

    // 0x1808d46dd: mov r8, r15
    r8 = v4001;

    // 0x1808d46e0: xor r8, r10
    r8 = t31;

    // 0x1808d46e3: imul r8, r10
    r8 = t32;

    // 0x1808d46e7: mov rcx, r8
    rcx = v4014;

    // 0x1808d46ea: shr rcx, 0x3c
    rcx = t33;

    // 0x1808d46ee: mov rax, r8
    rax = v4014;

    // 0x1808d46f1: shr rax, 0x20
    rax = t34;

    // 0x1808d46f5: shr rax, cl
    rax = t35;

    // 0x1808d4702: mov r11, r15
    r11 = v4001;

    // 0x1808d4705: xor r11, r9
    r11 = t36;

    // 0x1808d4708: imul r11, r9
    r11 = t37;

    // 0x1808d470c: mov rcx, r11
    rcx = v4054;

    // 0x1808d470f: shr rcx, 0x3c
    rcx = t38;

    // 0x1808d4713: mov rbx, r11
    rbx = v4054;

    // 0x1808d4716: shr rbx, 0x20
    rbx = t39;

    // 0x1808d471a: shr rbx, cl
    rbx = t40;

    // 0x1808d471d: xor rax, r8
    rax = t41;

    // 0x1808d4720: imul rax, r10
    rax = t42;

    // 0x1808d4724: xor rbx, r11
    rbx = t43;

    // 0x1808d4727: imul rbx, r9
    rbx = t44;

    // 0x1808d4730: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3164;

    // 0x1808d4734: sub rcx, rsi
    rcx = v4109;

    // 0x1808d4737: add rsi, qword ptr [rbp - 0xa8]
    rsi = v2835;

    // 0x1808d4745: mov r10, qword ptr [rbp - 0x90]
    r10 = v3284;

    // 0x1808d4754: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3689;

    // 0x1808d4760: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3727;

    // 0x1808d476c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3765;

    // 0x1808d4778: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3803;

    // 0x1808d4784: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3841;

    // 0x1808d47b1: mov r14, r10
    r14 = v4138;

    // 0x1808d47b4: xor rbx, rax
    rbx = t45;

    // 0x1808d47c4: sete bl
    rbx = t46;

    // 0x1808d47db: mov r8, r15
    r8 = v4001;

    // 0x1808d47de: xor r8, rsi
    r8 = t47;

    // 0x1808d47e1: imul r8, rsi
    r8 = t48;

    // 0x1808d47e5: mov rcx, r8
    rcx = v4332;

    // 0x1808d47e8: shr rcx, 0x3c
    rcx = t49;

    // 0x1808d47ec: mov r9, r8
    r9 = v4332;

    // 0x1808d47ef: shr r9, 0x20
    r9 = t50;

    // 0x1808d47f3: shr r9, cl
    r9 = t51;

    // 0x1808d47f6: xor r9, r8
    r9 = t52;

    // 0x1808d47f9: imul r9, rsi
    r9 = t53;

    // 0x1808d47fd: xor r9, rax
    r9 = t54;

    // 0x1808d4811: sete r11b
    r11 = t55;

    // 0x1808d4823: xor r15, rsi
    r15 = t56;

    // 0x1808d4826: imul r15, rsi
    r15 = t57;

    // 0x1808d482a: mov rcx, r15
    rcx = v4415;

    // 0x1808d482d: shr rcx, 0x3c
    rcx = t58;

    // 0x1808d4831: mov r9, r15
    r9 = v4415;

    // 0x1808d4834: shr r9, 0x20
    r9 = t59;

    // 0x1808d4838: shr r9, cl
    r9 = t60;

    // 0x1808d483b: xor r9, r15
    r9 = t61;

    // 0x1808d483e: imul r9, rsi
    r9 = t62;

    // 0x1808d4842: mov ecx, r11d
    rcx = t63;

    // 0x1808d4845: and cl, bl
    rcx = t64;

    // 0x1808d4847: xor r9, rax
    r9 = t65;

    // 0x1808d4859: sete bl
    rbx = t66;

    // 0x1808d4870: mov r9, rsi
    r9 = v4508;

    // 0x1808d4873: movzx eax, cl
    rax = t67;

    // 0x1808d4876: and eax, ebx
    rax = t68;

    // 0x1808d4886: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3290;

    // 0x1808d488d: mov rsi, r10
    rsi = v4543;

    // 0x1808d4890: xor rsi, rdx
    rsi = v4541;

    // 0x1808d4897: mov rcx, rsi
    rcx = v4554;

    // 0x1808d489e: mov r8, rsi
    r8 = v4554;

    // 0x1808d48a8: imul r12, rax
    r12 = t69;

    // 0x1808d48ac: add r9, r12
    r9 = t70;

    // 0x1808d48af: mov rbx, r9
    rbx = v4587;

    // 0x1808d48b9: mov r11, r8
    r11 = v4604;

    // 0x1808d48c6: mov rsi, r10
    rsi = v4543;

    // 0x1808d48c9: xor rsi, rax
    rsi = v4610;

    // 0x1808d48d0: mov rcx, rsi
    rcx = v4621;

    // 0x1808d48d7: mov rdx, rsi
    rdx = v4621;

    // 0x1808d48de: shr rdx, cl
    rdx = v4636;

    // 0x1808d48eb: mov r8, r10
    r8 = v4543;

    // 0x1808d48ee: xor r8, rdi
    r8 = v4650;

    // 0x1808d48f5: mov rcx, r8
    rcx = v4661;

    // 0x1808d48fc: mov r9, r8
    r9 = v4661;

    // 0x1808d492e: mov rsi, r10
    rsi = v4543;

    // 0x1808d4931: xor rsi, rax
    rsi = v4728;

    // 0x1808d4938: mov rcx, rsi
    rcx = v4739;

    // 0x1808d493f: mov r8, rsi
    r8 = v4739;

    // 0x1808d4995: xor r10, rdi
    r10 = v4854;

    // 0x1808d499c: mov rcx, r10
    rcx = v4863;

    // 0x1808d49a3: mov r9, r10
    r9 = v4863;

    // 0x1808d49ce: mov r10, rcx
    r10 = v4924;

    // 0x1808d49e2: mov r15, qword ptr [rbp - 0x38]
    r15 = v3589;

    // 0x1808d49e6: mov rsi, r15
    rsi = v4946;

    // 0x1808d49e9: xor rsi, rdi
    rsi = t71;

    // 0x1808d49ec: imul rsi, rdi
    rsi = t72;

    // 0x1808d49f0: mov rcx, rsi
    rcx = v4957;

    // 0x1808d49f3: shr rcx, 0x3c
    rcx = t73;

    // 0x1808d49f7: mov rdx, rsi
    rdx = v4957;

    // 0x1808d49fa: shr rdx, 0x20
    rdx = t74;

    // 0x1808d49fe: shr rdx, cl
    rdx = t75;

    // 0x1808d4a01: xor rdx, rsi
    rdx = t76;

    // 0x1808d4a0e: mov r9, r15
    r9 = v4946;

    // 0x1808d4a11: xor r9, r8
    r9 = t77;

    // 0x1808d4a14: imul r9, r8
    r9 = t78;

    // 0x1808d4a18: mov rcx, r9
    rcx = v5004;

    // 0x1808d4a1b: shr rcx, 0x3c
    rcx = t79;

    // 0x1808d4a1f: mov rsi, r9
    rsi = v5004;

    // 0x1808d4a22: shr rsi, 0x20
    rsi = t80;

    // 0x1808d4a26: shr rsi, cl
    rsi = t81;

    // 0x1808d4a29: imul rdx, rdi
    rdx = t82;

    // 0x1808d4a2d: xor rsi, r9
    rsi = t83;

    // 0x1808d4a30: imul rsi, r8
    rsi = t84;

    // 0x1808d4a34: xor rdx, rsi
    rdx = t85;

    // 0x1808d4a41: mov r8, r15
    r8 = v4946;

    // 0x1808d4a44: xor r8, rdi
    r8 = t86;

    // 0x1808d4a47: imul r8, rdi
    r8 = t87;

    // 0x1808d4a4b: mov rcx, r8
    rcx = v5066;

    // 0x1808d4a4e: shr rcx, 0x3c
    rcx = t88;

    // 0x1808d4a52: mov r11, r8
    r11 = v5066;

    // 0x1808d4a55: shr r11, 0x20
    r11 = t89;

    // 0x1808d4a59: shr r11, cl
    r11 = t90;

    // 0x1808d4a66: xor rcx, rdx
    rcx = t91;

    // 0x1808d4a69: mov rbx, rcx
    rbx = v5097;

    // 0x1808d4a70: xor r11, r8
    r11 = t92;

    // 0x1808d4a73: imul r11, rdi
    r11 = t93;

    // 0x1808d4a77: xor r11, rsi
    r11 = t94;

    // 0x1808d4a84: xor rdx, r11
    rdx = t95;

    // 0x1808d4a92: mov r13, qword ptr [rbp - 0x88]
    r13 = v2837;

    // 0x1808d4a9c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2879;

    // 0x1808d4ab1: sub rdi, rax
    rdi = v5183;

    // 0x1808d4ab8: mov rcx, rbx
    rcx = v5104;

    // 0x1808d4abb: or rcx, rdx
    rcx = t96;

    // 0x1808d4abe: sete bl
    rbx = t97;

    // 0x1808d4acb: mov r8, r15
    r8 = v4946;

    // 0x1808d4ace: xor r8, rdx
    r8 = t98;

    // 0x1808d4ad1: imul r8, rdx
    r8 = t99;

    // 0x1808d4ad5: mov rcx, r8
    rcx = v5219;

    // 0x1808d4ad8: shr rcx, 0x3c
    rcx = t100;

    // 0x1808d4adc: mov r11, r8
    r11 = v5219;

    // 0x1808d4adf: shr r11, 0x20
    r11 = t101;

    // 0x1808d4ae3: shr r11, cl
    r11 = t102;

    // 0x1808d4ae6: xor r11, r8
    r11 = t103;

    // 0x1808d4ae9: imul r11, rdx
    r11 = t104;

    // 0x1808d4af0: mov rbx, r9
    rbx = v5259;

    // 0x1808d4af3: xor r11, rsi
    r11 = t105;

    // 0x1808d4b02: xor r9, r11
    r9 = t106;

    // 0x1808d4b05: sete cl
    rcx = t107;

    // 0x1808d4b08: mov r10, rcx
    r10 = v5291;

    // 0x1808d4b15: mov r11, r15
    r11 = v4946;

    // 0x1808d4b18: xor r11, rdx
    r11 = t108;

    // 0x1808d4b1b: imul r11, rdx
    r11 = t109;

    // 0x1808d4b1f: mov rcx, r11
    rcx = v5306;

    // 0x1808d4b22: shr rcx, 0x3c
    rcx = t110;

    // 0x1808d4b26: mov r8, r11
    r8 = v5306;

    // 0x1808d4b29: shr r8, 0x20
    r8 = t111;

    // 0x1808d4b2d: shr r8, cl
    r8 = t112;

    // 0x1808d4b3a: xor r8, r11
    r8 = t113;

    // 0x1808d4b3d: imul r8, rdx
    r8 = t114;

    // 0x1808d4b41: xor r8, rsi
    r8 = t115;

    // 0x1808d4b4b: add rdi, rax
    rdi = v5155;

    // 0x1808d4b4e: mov rax, r8
    rax = v5366;

    // 0x1808d4b51: sub rax, rdi
    rax = v5392;

    // 0x1808d4b5e: add r8, rax
    r8 = t116;

    // 0x1808d4b6f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2807;

    // 0x1808d4b73: mov rbx, r10
    rbx = v5418;

    // 0x1808d4b76: xor rbx, rax
    rbx = t117;

    // 0x1808d4b79: imul rbx, rax
    rbx = t118;

    // 0x1808d4b7d: mov rcx, rbx
    rcx = v5429;

    // 0x1808d4b80: shr rcx, 0x3c
    rcx = t119;

    // 0x1808d4b84: mov r11, rbx
    r11 = v5429;

    // 0x1808d4b87: shr r11, 0x20
    r11 = t120;

    // 0x1808d4b8b: shr r11, cl
    r11 = t121;

    // 0x1808d4b98: sub rsi, rdi
    rsi = v5458;

    // 0x1808d4b9b: sub rsi, r8
    rsi = v5460;

    // 0x1808d4b9e: xor r11, rbx
    r11 = t122;

    // 0x1808d4ba1: imul r11, rax
    r11 = t123;

    // 0x1808d4baf: mov r15, r10
    r15 = v5418;

    // 0x1808d4bb2: xor r15, rbx
    r15 = t124;

    // 0x1808d4bb5: imul r15, rbx
    r15 = t125;

    // 0x1808d4bb9: mov rcx, r15
    rcx = v5498;

    // 0x1808d4bbc: shr rcx, 0x3c
    rcx = t126;

    // 0x1808d4bc0: mov rdx, r15
    rdx = v5498;

    // 0x1808d4bc3: shr rdx, 0x20
    rdx = t127;

    // 0x1808d4bc7: shr rdx, cl
    rdx = t128;

    // 0x1808d4bca: xor rdx, r15
    rdx = t129;

    // 0x1808d4bcd: imul rdx, rbx
    rdx = t130;

    // 0x1808d4bd1: xor r11, rdx
    r11 = t131;

    // 0x1808d4bde: mov rax, r10
    rax = v5418;

    // 0x1808d4be1: xor rax, r15
    rax = t132;

    // 0x1808d4be4: imul rax, r15
    rax = t133;

    // 0x1808d4be8: mov rcx, rax
    rcx = v5556;

    // 0x1808d4beb: shr rcx, 0x3c
    rcx = t134;

    // 0x1808d4bef: mov rbx, rax
    rbx = v5556;

    // 0x1808d4bf2: shr rbx, 0x20
    rbx = t135;

    // 0x1808d4bf6: shr rbx, cl
    rbx = t136;

    // 0x1808d4c03: xor r12, r11
    r12 = t137;

    // 0x1808d4c0d: xor rbx, rax
    rbx = t138;

    // 0x1808d4c10: imul rbx, r15
    rbx = t139;

    // 0x1808d4c14: xor rbx, rdx
    rbx = t140;

    // 0x1808d4c21: mov r11, r10
    r11 = v5418;

    // 0x1808d4c24: xor r11, rax
    r11 = t141;

    // 0x1808d4c27: imul r11, rax
    r11 = t142;

    // 0x1808d4c2b: mov rcx, r11
    rcx = v5634;

    // 0x1808d4c2e: shr rcx, 0x3c
    rcx = t143;

    // 0x1808d4c32: mov r15, r11
    r15 = v5634;

    // 0x1808d4c35: shr r15, 0x20
    r15 = t144;

    // 0x1808d4c39: shr r15, cl
    r15 = t145;

    // 0x1808d4c46: xor rcx, rbx
    rcx = t146;

    // 0x1808d4c50: xor r15, r11
    r15 = t147;

    // 0x1808d4c53: imul r15, rax
    r15 = t148;

    // 0x1808d4c57: xor r15, rdx
    r15 = t149;

    // 0x1808d4c64: xor rax, r15
    rax = t150;

    // 0x1808d4c67: mov r11, rax
    r11 = v5703;

    // 0x1808d4c82: mov rax, rcx
    rax = v5665;

    // 0x1808d4c85: or rax, r12
    rax = t151;

    // 0x1808d4c8a: or rax, r11
    rax = t152;

    // 0x1808d4c8d: sete bl
    rbx = t153;

    // 0x1808d4c9a: mov r15, r10
    r15 = v5418;

    // 0x1808d4c9d: mov r12, r10
    r12 = v5418;

    // 0x1808d4ca0: xor r15, rax
    r15 = t154;

    // 0x1808d4ca3: imul r15, rax
    r15 = t155;

    // 0x1808d4ca7: mov rcx, r15
    rcx = v5787;

    // 0x1808d4caa: shr rcx, 0x3c
    rcx = t156;

    // 0x1808d4cae: mov r11, r15
    r11 = v5787;

    // 0x1808d4cb1: shr r11, 0x20
    r11 = t157;

    // 0x1808d4cb5: shr r11, cl
    r11 = t158;

    // 0x1808d4cb8: xor r11, r15
    r11 = t159;

    // 0x1808d4cbb: imul r11, rax
    r11 = t160;

    // 0x1808d4cbf: xor r11, rdx
    r11 = t161;

    // 0x1808d4cc2: sub r11, rdi
    r11 = v5827;

    // 0x1808d4cc5: sub r11, r8
    r11 = v5834;

    // 0x1808d4cc8: sub r11, rsi
    r11 = v5842;

    // 0x1808d4cd5: mov rax, qword ptr [rbp - 0x98]
    rax = v4001;

    // 0x1808d4cdc: xor rax, rdx
    rax = t162;

    // 0x1808d4cdf: imul rax, rdx
    rax = t163;

    // 0x1808d4ce3: mov rcx, rax
    rcx = v5869;

    // 0x1808d4ce6: shr rcx, 0x3c
    rcx = t164;

    // 0x1808d4cea: mov r15, rax
    r15 = v5869;

    // 0x1808d4ced: shr r15, 0x20
    r15 = t165;

    // 0x1808d4cf1: shr r15, cl
    r15 = t166;

    // 0x1808d4cfe: add rcx, r11
    rcx = t167;

    // 0x1808d4d01: xor r15, rax
    r15 = t168;

    // 0x1808d4d04: imul r15, rdx
    r15 = t169;

    // 0x1808d4d08: xor r15, qword ptr [rbp - 0x40]
    r15 = t170;

    // 0x1808d4d13: sub r15, rdi
    r15 = v5919;

    // 0x1808d4d16: sub r15, r8
    r15 = v5937;

    // 0x1808d4d19: sub r15, rsi
    r15 = v5945;

    // 0x1808d4d1c: sub r15, rcx
    r15 = v5953;

    // 0x1808d4d29: add rax, r15
    rax = t171;

    // 0x1808d4d2c: add rdi, qword ptr [rbp - 0xe8]
    rdi = v2794;

    // 0x1808d4d33: add rdi, r8
    rdi = v5979;

    // 0x1808d4d36: add rdi, rsi
    rdi = v5987;

    // 0x1808d4d39: add rdi, rcx
    rdi = v5995;

    // 0x1808d4d49: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4523;

    // 0x1808d4d58: add rdx, rax
    rdx = v6013;

    // 0x1808d4d5f: or r9, qword ptr [rbp - 0x48]
    r9 = t172;

    // 0x1808d4d70: sub r12, rax
    r12 = v5778;

    // 0x1808d4d8d: or r9, qword ptr [rbp - 0x100]
    r9 = t173;

    // 0x1808d4d94: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4119;

    // 0x1808d4d9b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4140;

    // 0x1808d4dae: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4157;

    // 0x1808d4db2: movups xmm0, xmmword ptr [rdx + rsi]
    zmm0 = t174;

    // 0x1808d4db6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4174;

    // 0x1808d4dbe: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4191;

    // 0x1808d4dc2: movups xmm0, xmmword ptr [rdx + rsi]
    zmm0 = t174;

    // 0x1808d4dc6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4208;

    // 0x1808d4dca: movdqu xmm1, xmmword ptr [rdx + rsi]
    zmm1 = t174;

    // 0x1808d4dcf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4225;

    // 0x1808d4dd7: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4240;

    // 0x1808d4de3: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4255;

    // 0x1808d4dea: movdqu xmm0, xmmword ptr [rdx + rsi]
    zmm0 = t174;

    // 0x1808d4def: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4270;

    // 0x1808d4dfb: setne dl
    rdx = t175;

    // 0x1808d4dfe: or dl, cl
    rdx = t176;

    // 0x1808d4e00: and dl, al
    rdx = t177;

    // 0x1808d4e12: mov r8, qword ptr [rbp - 0x98]
    r8 = v4001;

    // 0x1808d4e19: sub rax, r8
    rax = t178;

    // 0x1808d4e26: add r11, rax
    r11 = t179;

    // 0x1808d4e29: mov r9, qword ptr [rbp - 0x10]
    r9 = v5337;

    // 0x1808d4e2d: or r9, qword ptr [rbp - 0x30]
    r9 = v5165;

    // 0x1808d4e42: add r11, r8
    r11 = v6299;

    // 0x1808d4e45: sub rdx, r11
    rdx = t180;

    // 0x1808d4e52: mov rdi, r8
    rdi = v6299;

    // 0x1808d4e55: xor rdi, rax
    rdi = t181;

    // 0x1808d4e58: imul rdi, rax
    rdi = t182;

    // 0x1808d4e5c: mov rcx, rdi
    rcx = v6368;

    // 0x1808d4e5f: shr rcx, 0x3c
    rcx = t183;

    // 0x1808d4e63: mov rsi, rdi
    rsi = v6368;

    // 0x1808d4e66: shr rsi, 0x20
    rsi = t184;

    // 0x1808d4e6a: shr rsi, cl
    rsi = t185;

    // 0x1808d4e77: add r15, rdx
    r15 = t186;

    // 0x1808d4e84: xor r8, rdx
    r8 = t187;

    // 0x1808d4e87: imul r8, rdx
    r8 = t188;

    // 0x1808d4e8b: mov rcx, r8
    rcx = v6416;

    // 0x1808d4e8e: shr rcx, 0x3c
    rcx = t189;

    // 0x1808d4e92: mov r10, r8
    r10 = v6416;

    // 0x1808d4e95: shr r10, 0x20
    r10 = t190;

    // 0x1808d4e99: shr r10, cl
    r10 = t191;

    // 0x1808d4e9c: xor rsi, rdi
    rsi = t192;

    // 0x1808d4e9f: imul rsi, rax
    rsi = t193;

    // 0x1808d4ea3: xor r10, r8
    r10 = t194;

    // 0x1808d4ea6: imul r10, rdx
    r10 = t195;

    // 0x1808d4eaa: xor r10, rsi
    r10 = t196;

    // 0x1808d4ead: mov r12, qword ptr [rbp - 0x38]
    r12 = v5732;

    // 0x1808d4eb5: mov rax, qword ptr [rbp - 0x78]
    rax = v2820;

    // 0x1808d4eb9: sub rax, r11
    rax = t197;

    // 0x1808d4ebc: sub rax, r15
    rax = v6482;

    // 0x1808d4ec3: mov rcx, rax
    rcx = v6498;

    // 0x1808d4ed4: xor rax, r10
    rax = t198;

    // 0x1808d4ed7: sub rax, r11
    rax = t199;

    // 0x1808d4eda: sub rax, r15
    rax = v6524;

    // 0x1808d4edd: sub rax, rcx
    rax = v6532;

    // 0x1808d4eea: add rcx, rax
    rcx = t200;

    // 0x1808d4eed: mov r14, rcx
    r14 = v6550;

    // 0x1808d4f13: mov rax, qword ptr [rbp - 0xa8]
    rax = v2835;

    // 0x1808d4f1a: mov rsi, rax
    rsi = v6596;

    // 0x1808d4f1d: shr rsi, cl
    rsi = t201;

    // 0x1808d4f20: sub rsi, rax
    rsi = t202;

    // 0x1808d4f27: add rsi, rax
    rsi = v6596;

    // 0x1808d4f2a: and rdi, rax
    rdi = t203;

    // 0x1808d4f47: add rdi, rcx
    rdi = t204;

    // 0x1808d4f58: mov r8, qword ptr [rbp - 0x160]
    r8 = v2997;

    // 0x1808d4f5f: imul rdx, r8
    rdx = t205;

    // 0x1808d4f63: add rdx, rcx
    rdx = t206;

    // 0x1808d4f66: add rcx, r8
    rcx = t207;

    // 0x1808d4f73: xor r9, r10
    r9 = t208;

    // 0x1808d4f76: sub rdx, rdi
    rdx = v6673;

    // 0x1808d4f79: sub rcx, rdi
    rcx = v6681;

    // 0x1808d4f7c: add rdi, rax
    rdi = v6636;

    // 0x1808d4f7f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3362;

    // 0x1808d4f89: add r10, r9
    r10 = t209;

    // 0x1808d4f8c: mov rax, r12
    rax = v6474;

    // 0x1808d4f93: sub rcx, rdx
    rcx = v6706;

    // 0x1808d4f9a: sub r10, rdx
    r10 = v6732;

    // 0x1808d4f9d: sub r10, rcx
    r10 = v6758;

    // 0x1808d4faa: add r8, r10
    r8 = t210;

    // 0x1808d4fad: mov r12, qword ptr [rbp - 0x50]
    r12 = v6023;

    // 0x1808d4fb5: mov r13, r14
    r13 = v6786;

    // 0x1808d4fc2: mov r9, qword ptr [rbp - 0x168]
    r9 = v2984;

    // 0x1808d4fc9: imul r10, r9
    r10 = t211;

    // 0x1808d4fcd: sub r10, rsi
    r10 = t212;

    // 0x1808d4fd4: mov r14, rax
    r14 = v6740;

    // 0x1808d4fd7: sub r9, rsi
    r9 = t213;

    // 0x1808d4fda: sub r9, r10
    r9 = v6814;

    // 0x1808d4fe1: mov rax, qword ptr [rbp - 0xf0]
    rax = v3099;

    // 0x1808d4fe8: sub rax, rsi
    rax = t214;

    // 0x1808d4feb: sub rax, r10
    rax = v6836;

    // 0x1808d4fee: sub rax, r9
    rax = v6844;

    // 0x1808d4ff9: or r12, rbx
    r12 = v5926;

    // 0x1808d4ffc: mov rbx, r12
    rbx = v6868;

    // 0x1808d4fff: or rbx, r14
    rbx = v6812;

    // 0x1808d5002: movzx r14d, byte ptr [rbp - 0x28]
    r14 = t215;

    // 0x1808d5007: or r14, rbx
    r14 = v6886;

    // 0x1808d500a: imul r14, qword ptr [rbp - 0x18]
    r14 = t216;

    // 0x1808d500f: add r14, qword ptr [rbp - 0xf8]
    r14 = v6895;

    // 0x1808d5016: add r15, r11
    r15 = v6341;

    // 0x1808d5019: add r15, qword ptr [rbp - 0x78]
    r15 = v6907;

    // 0x1808d501d: add r15, r13
    r15 = v6915;

    // 0x1808d5024: add r10, rsi
    r10 = v6619;

    // 0x1808d5027: add r10, r9
    r10 = v6942;

    // 0x1808d502a: add r10, rax
    r10 = v6950;

    // 0x1808d502d: add rdi, rdx
    rdi = v6714;

    // 0x1808d5030: add rdi, rcx
    rdi = v6966;

    // 0x1808d5040: add rdx, r8
    rdx = v6984;

    // 0x1808d5043: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3254;

    // 0x1808d504a: or rsi, qword ptr [rbp - 0x48]
    rsi = v7000;

    // 0x1808d504e: or rsi, r12
    rsi = v7002;

    // 0x1808d505b: imul rax, rsi
    rax = v7016;

    // 0x1808d506c: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v3010;

    // 0x1808d5074: mov rax, qword ptr [rbp - 0xc0]
    rax = v3023;

    // 0x1808d507b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3290;

    // 0x1808d5082: sub rax, rdi
    rax = v7036;

    // 0x1808d5085: or rbx, qword ptr [rbp - 0x30]
    rbx = v5165;

    // 0x1808d5089: or rbx, qword ptr [rbp - 0x10]
    rbx = v5337;

    // 0x1808d5091: add rbx, rdi
    rbx = v7038;

    // 0x1808d509e: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3205;

    // 0x1808d50a5: imul rax, rdi
    rax = t217;

    // 0x1808d50b3: imul r8, rdi
    r8 = t218;

    // 0x1808d50b7: add r8, qword ptr [rbp - 0x180]
    r8 = t219;

    // 0x1808d50be: imul r8, rsi
    r8 = v7088;

    // 0x1808d50c2: add r8, rax
    r8 = t220;

    // 0x1808d50c5: pshufd xmm2, xmm1, 0xee
    zmm2 = t221;

    // 0x1808d50ca: movq rax, xmm1
    rax = t222;

    // 0x1808d50cf: sub rax, qword ptr [rbp - 0xd0]
    rax = v7111;

    // 0x1808d50d6: movq rdi, xmm2
    rdi = t223;

    // 0x1808d50db: sbb rdi, qword ptr [rbp - 0xd8]
    rdi = t224;

    // 0x1808d50e2: mov r9, qword ptr [rbp - 0x170]
    r9 = v3311;

    // 0x1808d50e9: mov r11, qword ptr [rbp - 0x148]
    r11 = v4795;

    // 0x1808d50fb: mov r9d, dword ptr [rbp - 0x7c]
    r9 = t225;

    // 0x1808d50ff: and r9b, byte ptr [rbp - 2]
    r9 = t226;

    // 0x1808d5103: and r9b, byte ptr [rbp - 3]
    r9 = t227;

    // 0x1808d5107: movzx r11d, r9b
    r11 = t228;

    // 0x1808d510b: mov r15, qword ptr [rbp - 0x90]
    r15 = v3284;

    // 0x1808d511c: mov r9, qword ptr [rbp - 0x108]
    r9 = v5703;

    // 0x1808d5123: or r9, qword ptr [rbp - 0x110]
    r9 = t229;

    // 0x1808d512a: or r9, qword ptr [rbp - 0x118]
    r9 = t230;

    // 0x1808d5131: mov r9, qword ptr [rbp - 0x188]
    r9 = v2792;

    // 0x1808d5138: mov r13, qword ptr [rbp - 0x40]
    r13 = v6045;

    // 0x1808d5143: mov r14, qword ptr [rbp - 0x18]
    r14 = v6923;

    // 0x1808d516b: setne cl
    rcx = t231;

    // 0x1808d516e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3254;

    // 0x1808d5175: or dl, cl
    rdx = t232;

    // 0x1808d5177: movzx ecx, dl
    rcx = t233;

    // 0x1808d5187: or rdi, rdx
    rdi = v7325;

    // 0x1808d518a: add rax, qword ptr [rbp - 0xd0]
    rax = v3062;

    // 0x1808d51b8: mov r8, qword ptr [rbp - 0x20]
    r8 = v6154;

    // 0x1808d51bc: sub rax, r8
    rax = v7380;

    // 0x1808d51cc: mov r10, qword ptr [rbp - 0x38]
    r10 = v5732;

    // 0x1808d51d4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3075;

    // 0x1808d51db: sub rdi, r8
    rdi = v7410;

    // 0x1808d51de: sub rdi, rdx
    rdi = v7412;

    // 0x1808d51e5: add rdi, rdx
    rdi = v7406;

    // 0x1808d51e8: add rdi, r8
    rdi = v7384;

    // 0x1808d51fc: add rax, qword ptr [rbp - 0xf0]
    rax = t234;

    // 0x1808d5203: imul rax, rsi
    rax = v7461;

    // 0x1808d5211: add rdx, rax
    rdx = t235;

    // 0x1808d5214: pshufd xmm1, xmm0, 0xee
    zmm1 = t236;

    // 0x1808d5219: movq rax, xmm0
    rax = t222;

    // 0x1808d521e: mov r8, qword ptr [rbp - 0x190]
    r8 = v3125;

    // 0x1808d5225: sub rax, r8
    rax = v7486;

    // 0x1808d5228: movq rsi, xmm1
    rsi = t237;

    // 0x1808d522d: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3112;

    // 0x1808d5234: sbb rsi, rdi
    rsi = t238;

    // 0x1808d5246: add rax, r8
    rax = v7488;

    // 0x1808d525a: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4810;

    // 0x1808d5261: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5366;

    // 0x1808d5268: sub rdx, rcx
    rdx = t239;

    // 0x1808d5275: add rax, rdx
    rax = t240;

    // 0x1808d5278: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5337;

    // 0x1808d5280: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2794;

    // 0x1808d528a: add rcx, rax
    rcx = v7597;

    // 0x1808d529a: mov rsi, rcx
    rsi = v7605;

    // 0x1808d52ae: add rcx, rax
    rcx = v7627;

    // 0x1808d52d6: mov rax, qword ptr [rbp - 0x150]
    rax = v4924;

    // 0x1808d52e1: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v2971;

    // 0x1808d5300: add rax, rdx
    rax = v7701;

    // 0x1808d5308: sub rdx, rax
    rdx = v7697;

    // 0x1808d5315: add rsi, rdx
    rsi = v7723;

    // 0x1808d531c: sub rdx, rsi
    rdx = v7715;

    // 0x1808d5329: add rdi, rdx
    rdi = v7745;

    // 0x1808d5330: sub rdx, rdi
    rdx = v7737;

    // 0x1808d533d: add r8, rdx
    r8 = v7767;

    // 0x1808d5344: add rax, rcx
    rax = v7687;

    // 0x1808d5347: add rax, rsi
    rax = v7781;

    // 0x1808d534a: add rax, rdi
    rax = v7789;

    // 0x1808d534d: add rax, r8
    rax = v7797;

    // 0x1808d5361: mov r12, r9
    r12 = v7201;

    // 0x1808d536b: pop rbp
    rbp = v2057;

    // 0x1803b9815: mov rsp, r12
    rsp = v7831;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6899;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7227;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6958;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6992;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7032;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7066;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7100;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7440;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7475;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b9825: call qword ptr [rax + 0x80]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee7f = t248;
    *(uint8_t*)0x7fff001fee7e = t249;
    *(uint8_t*)0x7fff001fee7d = t250;
    *(uint8_t*)0x7fff001fee7c = t251;
    *(uint8_t*)0x7fff001fee7b = t252;
    *(uint8_t*)0x7fff001fee7a = t253;
    *(uint8_t*)0x7fff001fee79 = t254;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001feebf = t262;
    *(uint8_t*)0x7fff001feebe = t263;
    *(uint8_t*)0x7fff001feebd = t264;
    *(uint8_t*)0x7fff001feebc = t265;
    *(uint8_t*)0x7fff001feebb = t266;
    *(uint8_t*)0x7fff001feeba = t267;
    *(uint8_t*)0x7fff001feeb9 = t268;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t269;
    *(uint8_t*)0x7fff001feec6 = t270;
    *(uint8_t*)0x7fff001feec5 = t271;
    *(uint8_t*)0x7fff001feec4 = t272;
    *(uint8_t*)0x7fff001feec3 = t273;
    *(uint8_t*)0x7fff001feec2 = t274;
    *(uint8_t*)0x7fff001feec1 = t275;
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
    *(uint8_t*)0x7fff001feee7 = t276;
    *(uint8_t*)0x7fff001feee6 = t277;
    *(uint8_t*)0x7fff001feee5 = t278;
    *(uint8_t*)0x7fff001feee4 = t279;
    *(uint8_t*)0x7fff001feee3 = t280;
    *(uint8_t*)0x7fff001feee2 = t281;
    *(uint8_t*)0x7fff001feee1 = t282;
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
    *(uint8_t*)0x7fff001feeff = t283;
    *(uint8_t*)0x7fff001feefe = t284;
    *(uint8_t*)0x7fff001feefd = t285;
    *(uint8_t*)0x7fff001feefc = t286;
    *(uint8_t*)0x7fff001feefb = t287;
    *(uint8_t*)0x7fff001feefa = t288;
    *(uint8_t*)0x7fff001feef9 = t289;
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
    *(uint8_t*)0x7fff001fef0f = t290;
    *(uint8_t*)0x7fff001fef0e = t291;
    *(uint8_t*)0x7fff001fef0d = t292;
    *(uint8_t*)0x7fff001fef0c = t293;
    *(uint8_t*)0x7fff001fef0b = t294;
    *(uint8_t*)0x7fff001fef0a = t295;
    *(uint8_t*)0x7fff001fef09 = t296;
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
    *(uint8_t*)0x7fff001fef37 = t297;
    *(uint8_t*)0x7fff001fef36 = t298;
    *(uint8_t*)0x7fff001fef35 = t299;
    *(uint8_t*)0x7fff001fef34 = t300;
    *(uint8_t*)0x7fff001fef33 = t301;
    *(uint8_t*)0x7fff001fef32 = t302;
    *(uint8_t*)0x7fff001fef31 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef7f = t311;
    *(uint8_t*)0x7fff001fef7e = t312;
    *(uint8_t*)0x7fff001fef7d = t313;
    *(uint8_t*)0x7fff001fef7c = t314;
    *(uint8_t*)0x7fff001fef7b = t315;
    *(uint8_t*)0x7fff001fef7a = t316;
    *(uint8_t*)0x7fff001fef79 = t317;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t318;
    *(uint8_t*)0x7fff001fefbe = t319;
    *(uint8_t*)0x7fff001fefbd = t320;
    *(uint8_t*)0x7fff001fefbc = t321;
    *(uint8_t*)0x7fff001fefbb = t322;
    *(uint8_t*)0x7fff001fefba = t323;
    *(uint8_t*)0x7fff001fefb9 = t324;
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

    // 0x180401303: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18176b8c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18176b8d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808d4272: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808d4284: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xb9;
    *(uint8_t*)0x7fff001fed4e = 0x95;
    *(uint8_t*)0x7fff001fed4d = 0xe4;
    *(uint8_t*)0x7fff001fed4c = 0x92;
    *(uint8_t*)0x7fff001fed4b = 0x5f;
    *(uint8_t*)0x7fff001fed4a = 0xa6;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x1808d4290: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t325;
    *(uint8_t*)0x7fff001fee1e = t326;
    *(uint8_t*)0x7fff001fee1d = t327;
    *(uint8_t*)0x7fff001fee1c = t328;
    *(uint8_t*)0x7fff001fee1b = t329;
    *(uint8_t*)0x7fff001fee1a = t330;
    *(uint8_t*)0x7fff001fee19 = t331;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x1808d4299: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t332;
    *(uint8_t*)0x7fff001fedbe = t333;
    *(uint8_t*)0x7fff001fedbd = t334;
    *(uint8_t*)0x7fff001fedbc = t335;
    *(uint8_t*)0x7fff001fedbb = t336;
    *(uint8_t*)0x7fff001fedba = t337;
    *(uint8_t*)0x7fff001fedb9 = t338;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x1808d42cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcb4cdd5c422b1eef;

    // 0x1808d42cf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1808d42df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcb4cdd5c422b1ef0;

    // 0x1808d430a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1808d4335: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v2971;

    // 0x1808d4340: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t339;
    *(uint8_t*)0x7fff001fecce = t340;
    *(uint8_t*)0x7fff001feccd = t341;
    *(uint8_t*)0x7fff001feccc = t342;
    *(uint8_t*)0x7fff001feccb = t343;
    *(uint8_t*)0x7fff001fecca = t344;
    *(uint8_t*)0x7fff001fecc9 = t345;
    *(uint64_t*)0x7fff001fecc8 = v2984;

    // 0x1808d434e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t346;
    *(uint8_t*)0x7fff001fecd6 = t347;
    *(uint8_t*)0x7fff001fecd5 = t348;
    *(uint8_t*)0x7fff001fecd4 = t349;
    *(uint8_t*)0x7fff001fecd3 = t350;
    *(uint8_t*)0x7fff001fecd2 = t351;
    *(uint8_t*)0x7fff001fecd1 = t352;
    *(uint64_t*)0x7fff001fecd0 = v2997;

    // 0x1808d435c: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v3010;

    // 0x1808d436a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x1808d4378: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t360;
    *(uint8_t*)0x7fff001fecb6 = t361;
    *(uint8_t*)0x7fff001fecb5 = t362;
    *(uint8_t*)0x7fff001fecb4 = t363;
    *(uint8_t*)0x7fff001fecb3 = t364;
    *(uint8_t*)0x7fff001fecb2 = t365;
    *(uint8_t*)0x7fff001fecb1 = t366;
    *(uint64_t*)0x7fff001fecb0 = v3036;

    // 0x1808d4386: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3049;

    // 0x1808d4394: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3062;

    // 0x1808d43a2: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3075;

    // 0x1808d43a9: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x1808d43b7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t367;
    *(uint8_t*)0x7fff001fed46 = t368;
    *(uint8_t*)0x7fff001fed45 = t369;
    *(uint8_t*)0x7fff001fed44 = t370;
    *(uint8_t*)0x7fff001fed43 = t371;
    *(uint8_t*)0x7fff001fed42 = t372;
    *(uint8_t*)0x7fff001fed41 = t373;
    *(uint64_t*)0x7fff001fed40 = v3099;

    // 0x1808d43c5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3112;

    // 0x1808d43d3: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3125;

    // 0x1808d43eb: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff04f = t374;
    *(uint8_t*)0x7fff001ff04e = t375;
    *(uint8_t*)0x7fff001ff04d = t376;
    *(uint8_t*)0x7fff001ff04c = t377;
    *(uint8_t*)0x7fff001ff04b = t378;
    *(uint8_t*)0x7fff001ff04a = t379;
    *(uint8_t*)0x7fff001ff049 = t380;
    *(uint64_t*)0x7fff001ff048 = v2963;

    // 0x1808d4408: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t381;
    *(uint8_t*)0x7fff001fee16 = t382;
    *(uint8_t*)0x7fff001fee15 = t383;
    *(uint8_t*)0x7fff001fee14 = t384;
    *(uint8_t*)0x7fff001fee13 = t385;
    *(uint8_t*)0x7fff001fee12 = t386;
    *(uint8_t*)0x7fff001fee11 = t387;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x1808d441f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t388;
    *(uint8_t*)0x7fff001fecbe = t389;
    *(uint8_t*)0x7fff001fecbd = t390;
    *(uint8_t*)0x7fff001fecbc = t391;
    *(uint8_t*)0x7fff001fecbb = t392;
    *(uint8_t*)0x7fff001fecba = t393;
    *(uint8_t*)0x7fff001fecb9 = t394;
    *(uint64_t*)0x7fff001fecb8 = v3205;

    // 0x1808d443d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x73b69359f6943013;

    // 0x1808d4444: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3254;

    // 0x1808d4458: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x73b69359f6943014;

    // 0x1808d448e: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0xec;
    *(uint8_t*)0x7fff001fecc6 = 0x56;
    *(uint8_t*)0x7fff001fecc5 = 0xf7;
    *(uint8_t*)0x7fff001fecc4 = 0xce;
    *(uint8_t*)0x7fff001fecc3 = 0xda;
    *(uint8_t*)0x7fff001fecc2 = 0x50;
    *(uint8_t*)0x7fff001fecc1 = 0x81;
    *(uint64_t*)0x7fff001fecc0 = v3311;

    // 0x1808d44cd: mov dword ptr [r8 + r12], ebx
    *(uint8_t*)0x7fff001fec83 = t357;
    *(uint8_t*)0x7fff001fec82 = t358;
    *(uint8_t*)0x7fff001fec81 = t359;
    *(uint32_t*)0x7fff001fec80 = t395;

    // 0x1808d44f6: mov dword ptr [r8 + r12], esi
    *(uint8_t*)0x7fff001fec83 = t396;
    *(uint8_t*)0x7fff001fec82 = t397;
    *(uint8_t*)0x7fff001fec81 = t398;
    *(uint32_t*)0x7fff001fec80 = t399;

    // 0x1808d450a: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3362;

    // 0x1808d452a: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3290;

    // 0x1808d453e: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3284;

    // 0x1808d4553: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x1;
    *(uint32_t*)0x18 = 0x1;

    // 0x1808d4563: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t400;
    *(uint8_t*)0x7fff001fed8e = t401;
    *(uint8_t*)0x7fff001fed8d = t402;
    *(uint8_t*)0x7fff001fed8c = t403;
    *(uint8_t*)0x7fff001fed8b = t404;
    *(uint8_t*)0x7fff001fed8a = t405;
    *(uint8_t*)0x7fff001fed89 = t406;
    *(uint64_t*)0x7fff001fed88 = v2835;

    // 0x1808d456e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedfb = v3435;
    *(uint8_t*)0x7fff001fedfa = v3436;
    *(uint8_t*)0x7fff001fedf9 = v3437;
    *(uint64_t*)0x7fff001fedf8 = v3589;

    // 0x1808d458a: cmp rsi, 0x78
    *(bytes<0>*)<sym> = t407;

    // 0x1808d458e: adc eax, 0
    *(bytes<0>*)<sym> = t408;

    // 0x1808d45bb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v3689;

    // 0x1808d45dc: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3727;

    // 0x1808d45fd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v3765;

    // 0x1808d461e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t423;
    *(uint8_t*)0x7fff001fedc6 = t424;
    *(uint8_t*)0x7fff001fedc5 = t425;
    *(uint8_t*)0x7fff001fedc4 = t426;
    *(uint8_t*)0x7fff001fedc3 = t427;
    *(uint8_t*)0x7fff001fedc2 = t428;
    *(uint8_t*)0x7fff001fedc1 = t429;
    *(uint64_t*)0x7fff001fedc0 = v3803;

    // 0x1808d463f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3841;

    // 0x1808d4653: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3364;

    // 0x1808d468b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x36;
    *(uint8_t*)0x7fff001fedae = 0x3;
    *(uint8_t*)0x7fff001fedad = 0xe4;
    *(uint8_t*)0x7fff001fedac = 0xec;
    *(uint8_t*)0x7fff001fedab = 0x74;
    *(uint8_t*)0x7fff001fedaa = 0x58;
    *(uint8_t*)0x7fff001feda9 = 0x95;
    *(uint64_t*)0x7fff001feda8 = v2837;

    // 0x1808d46cc: mov r15d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t395;

    // 0x1808d473e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t430;
    *(uint8_t*)0x7fff001fecfe = t431;
    *(uint8_t*)0x7fff001fecfd = t432;
    *(uint8_t*)0x7fff001fecfc = t433;
    *(uint8_t*)0x7fff001fecfb = t434;
    *(uint8_t*)0x7fff001fecfa = t435;
    *(uint8_t*)0x7fff001fecf9 = t436;
    *(uint64_t*)0x7fff001fecf8 = v4119;

    // 0x1808d4750: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4140;

    // 0x1808d475c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4157;

    // 0x1808d4768: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4174;

    // 0x1808d4774: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4191;

    // 0x1808d4780: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4208;

    // 0x1808d478c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4225;

    // 0x1808d4794: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4240;

    // 0x1808d479f: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4255;

    // 0x1808d47aa: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4270;

    // 0x1808d47c1: cmp rbx, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x1808d47c7: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t438;
    *(uint8_t*)0x7fff001fee2e = t438;

    // 0x1808d47d4: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t439;
    *(uint8_t*)0x7fff001fed9e = t440;
    *(uint8_t*)0x7fff001fed9d = t441;
    *(uint8_t*)0x7fff001fed9c = t442;
    *(uint8_t*)0x7fff001fed9b = t357;
    *(uint8_t*)0x7fff001fed9a = t358;
    *(uint8_t*)0x7fff001fed99 = t359;
    *(uint64_t*)0x7fff001fed98 = v4001;

    // 0x1808d4800: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t443;
    *(uint8_t*)0x7fff001fedf6 = t444;
    *(uint8_t*)0x7fff001fedf5 = t445;
    *(uint8_t*)0x7fff001fedf4 = t446;
    *(uint8_t*)0x7fff001fedf3 = t447;
    *(uint8_t*)0x7fff001fedf2 = t448;
    *(uint8_t*)0x7fff001fedf1 = t449;
    *(uint64_t*)0x7fff001fedf0 = v4090;

    // 0x1808d480e: cmp r9, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x1808d4815: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t451;
    *(uint8_t*)0x7fff001fee2d = t451;

    // 0x1808d4842: mov ecx, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x1808d4856: cmp r9, rsi
    *(bytes<0>*)<sym> = t453;

    // 0x1808d485c: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t454;
    *(uint32_t*)0x7fff001fedb4 = t455;

    // 0x1808d4873: movzx eax, cl
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x1808d4876: and eax, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x1808d4878: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t459;
    *(uint8_t*)0x7fff001fede6 = t460;
    *(uint8_t*)0x7fff001fede5 = t461;
    *(uint8_t*)0x7fff001fede4 = t462;
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint64_t*)0x7fff001fede0 = v4523;

    // 0x1808d4964: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4795;

    // 0x1808d496e: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x83;
    *(uint8_t*)0x7fff001fecde = 0xac;
    *(uint8_t*)0x7fff001fecdd = 0xb8;
    *(uint8_t*)0x7fff001fecdc = 0xf7;
    *(uint8_t*)0x7fff001fecdb = 0x54;
    *(uint8_t*)0x7fff001fecda = 0x3f;
    *(uint8_t*)0x7fff001fecd9 = 0xc7;
    *(uint64_t*)0x7fff001fecd8 = v4810;

    // 0x1808d49c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xde43686700daae82;

    // 0x1808d49d1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4924;

    // 0x1808d4a6c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t466;
    *(uint8_t*)0x7fff001fedee = t467;
    *(uint8_t*)0x7fff001feded = t468;
    *(uint8_t*)0x7fff001fedec = t469;
    *(uint8_t*)0x7fff001fedeb = t470;
    *(uint8_t*)0x7fff001fedea = t471;
    *(uint8_t*)0x7fff001fede9 = t472;
    *(uint64_t*)0x7fff001fede8 = v5097;

    // 0x1808d4a87: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t473;
    *(uint8_t*)0x7fff001fed36 = t474;
    *(uint8_t*)0x7fff001fed35 = t475;
    *(uint8_t*)0x7fff001fed34 = t476;
    *(uint8_t*)0x7fff001fed33 = t477;
    *(uint8_t*)0x7fff001fed32 = t478;
    *(uint8_t*)0x7fff001fed31 = t479;
    *(uint64_t*)0x7fff001fed30 = v5137;

    // 0x1808d4aa3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5165;

    // 0x1808d4b36: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5337;

    // 0x1808d4b44: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t480;
    *(uint8_t*)0x7fff001fecf6 = t481;
    *(uint8_t*)0x7fff001fecf5 = t482;
    *(uint8_t*)0x7fff001fecf4 = t483;
    *(uint8_t*)0x7fff001fecf3 = t484;
    *(uint8_t*)0x7fff001fecf2 = t485;
    *(uint8_t*)0x7fff001fecf1 = t486;
    *(uint64_t*)0x7fff001fecf0 = v5366;

    // 0x1808d4c06: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t487;
    *(uint8_t*)0x7fff001fed1e = t488;
    *(uint8_t*)0x7fff001fed1d = t489;
    *(uint8_t*)0x7fff001fed1c = t490;
    *(uint8_t*)0x7fff001fed1b = t491;
    *(uint8_t*)0x7fff001fed1a = t492;
    *(uint8_t*)0x7fff001fed19 = t493;
    *(uint64_t*)0x7fff001fed18 = v5587;

    // 0x1808d4c49: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t494;
    *(uint8_t*)0x7fff001fed26 = t495;
    *(uint8_t*)0x7fff001fed25 = t496;
    *(uint8_t*)0x7fff001fed24 = t497;
    *(uint8_t*)0x7fff001fed23 = t498;
    *(uint8_t*)0x7fff001fed22 = t499;
    *(uint8_t*)0x7fff001fed21 = t500;
    *(uint64_t*)0x7fff001fed20 = v5665;

    // 0x1808d4c6a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t501;
    *(uint8_t*)0x7fff001fed2e = t502;
    *(uint8_t*)0x7fff001fed2d = t503;
    *(uint8_t*)0x7fff001fed2c = t504;
    *(uint8_t*)0x7fff001fed2b = t505;
    *(uint8_t*)0x7fff001fed2a = t506;
    *(uint8_t*)0x7fff001fed29 = t507;
    *(uint64_t*)0x7fff001fed28 = v5703;

    // 0x1808d4c7a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5732;

    // 0x1808d4d50: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6023;

    // 0x1808d4d5b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xea;
    *(uint8_t*)0x7fff001fedf6 = 0x40;
    *(uint8_t*)0x7fff001fedf5 = 0x5b;
    *(uint8_t*)0x7fff001fedf4 = 0x5a;
    *(uint8_t*)0x7fff001fedf3 = 0x29;
    *(uint8_t*)0x7fff001fedf2 = 0x43;
    *(uint8_t*)0x7fff001fedf1 = 0x7a;
    *(uint64_t*)0x7fff001fedf0 = v6045;

    // 0x1808d4d69: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6071;

    // 0x1808d4d73: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t508;
    *(uint8_t*)0x7fff001fee1e = t509;
    *(uint8_t*)0x7fff001fee1d = t510;
    *(uint8_t*)0x7fff001fee1c = t511;
    *(uint8_t*)0x7fff001fee1b = t512;
    *(uint8_t*)0x7fff001fee1a = t513;
    *(uint8_t*)0x7fff001fee19 = t514;
    *(uint64_t*)0x7fff001fee18 = v6084;

    // 0x1808d4d84: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6116;

    // 0x1808d4da3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6154;

    // 0x1808d4db2: movups xmm0, xmmword ptr [rdx + rsi]
    *(bytes<0>*)<sym> = t515;

    // 0x1808d4dba: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec83 = v3435;
    *(uint8_t*)0x7fff001fec82 = v3436;
    *(uint8_t*)0x7fff001fec81 = v3437;
    *(uint128_t*)0x7fff001fec80 = v6171;

    // 0x1808d4dd3: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec83 = v3435;
    *(uint8_t*)0x7fff001fec82 = v3436;
    *(uint8_t*)0x7fff001fec81 = v3437;
    *(uint128_t*)0x7fff001fec80 = v6171;

    // 0x1808d4dde: movdqu xmmword ptr [rdx + rsi], xmm1
    *(uint8_t*)0x7fff001fec83 = v3435;
    *(uint8_t*)0x7fff001fec82 = v3436;
    *(uint8_t*)0x7fff001fec81 = v3437;
    *(uint128_t*)0x7fff001fec80 = v6171;

    // 0x1808d4df6: movdqu xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec83 = v3435;
    *(uint8_t*)0x7fff001fec82 = v3436;
    *(uint8_t*)0x7fff001fec81 = v3437;
    *(uint128_t*)0x7fff001fec80 = v6171;

    // 0x1808d4ec6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6498;

    // 0x1808d5002: movzx r14d, byte ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x1808d5020: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t518;
    *(uint8_t*)0x7fff001fee1e = t519;
    *(uint8_t*)0x7fff001fee1d = t520;
    *(uint8_t*)0x7fff001fee1c = t521;
    *(uint8_t*)0x7fff001fee1b = t357;
    *(uint8_t*)0x7fff001fee1a = t358;
    *(uint8_t*)0x7fff001fee19 = t359;
    *(uint64_t*)0x7fff001fee18 = v6923;

    // 0x1808d50c5: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t522;

    // 0x1808d50f7: mov qword ptr [r11 + r15], r9
    *(uint8_t*)0x7fff001fec87 = 0xec;
    *(uint8_t*)0x7fff001fec86 = 0x56;
    *(uint8_t*)0x7fff001fec85 = 0xf7;
    *(uint8_t*)0x7fff001fec84 = 0xce;
    *(uint8_t*)0x7fff001fec83 = 0xda;
    *(uint8_t*)0x7fff001fec82 = 0x50;
    *(uint8_t*)0x7fff001fec81 = 0x81;
    *(uint64_t*)0x7fff001fec80 = v7131;

    // 0x1808d50fb: mov r9d, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t455;

    // 0x1808d5107: movzx r11d, r9b
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1808d513c: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = 0xea;
    *(uint8_t*)0x7fff001fee46 = 0x40;
    *(uint8_t*)0x7fff001fee45 = 0x5b;
    *(uint8_t*)0x7fff001fee44 = 0x5a;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0x43;
    *(uint8_t*)0x7fff001fee41 = 0x7a;
    *(uint64_t*)0x7fff001fee40 = v7203;

    // 0x1808d513f: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v6899;

    // 0x1808d5147: mov qword ptr [r9 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t532;
    *(uint8_t*)0x7fff001fee7e = t533;
    *(uint8_t*)0x7fff001fee7d = t534;
    *(uint8_t*)0x7fff001fee7c = t535;
    *(uint8_t*)0x7fff001fee7b = t357;
    *(uint8_t*)0x7fff001fee7a = t358;
    *(uint8_t*)0x7fff001fee79 = t359;
    *(uint64_t*)0x7fff001fee78 = v7227;

    // 0x1808d514b: mov qword ptr [r9 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t536;
    *(uint8_t*)0x7fff001feebe = t537;
    *(uint8_t*)0x7fff001feebd = t538;
    *(uint8_t*)0x7fff001feebc = t539;
    *(uint8_t*)0x7fff001feebb = t540;
    *(uint8_t*)0x7fff001feeba = t541;
    *(uint8_t*)0x7fff001feeb9 = t542;
    *(uint64_t*)0x7fff001feeb8 = v6958;

    // 0x1808d514f: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0xc7;
    *(uint8_t*)0x7fff001feec6 = 0x5;
    *(uint8_t*)0x7fff001feec5 = 0x6d;
    *(uint8_t*)0x7fff001feec4 = 0x7d;
    *(uint8_t*)0x7fff001feec3 = 0x41;
    *(uint8_t*)0x7fff001feec2 = 0x12;
    *(uint8_t*)0x7fff001feec1 = 0xbc;
    *(uint64_t*)0x7fff001feec0 = v6992;

    // 0x1808d5156: mov qword ptr [r9 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t543;
    *(uint8_t*)0x7fff001feefe = t544;
    *(uint8_t*)0x7fff001feefd = t545;
    *(uint8_t*)0x7fff001feefc = t546;
    *(uint8_t*)0x7fff001feefb = t547;
    *(uint8_t*)0x7fff001feefa = t548;
    *(uint8_t*)0x7fff001feef9 = t549;
    *(uint64_t*)0x7fff001feef8 = v7032;

    // 0x1808d515d: mov qword ptr [r9 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7066;

    // 0x1808d5164: mov qword ptr [r9 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t550;
    *(uint8_t*)0x7fff001fef7e = t551;
    *(uint8_t*)0x7fff001fef7d = t552;
    *(uint8_t*)0x7fff001fef7c = t553;
    *(uint8_t*)0x7fff001fef7b = t554;
    *(uint8_t*)0x7fff001fef7a = t555;
    *(uint8_t*)0x7fff001fef79 = t556;
    *(uint64_t*)0x7fff001fef78 = v7100;

    // 0x1808d5177: movzx ecx, dl
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x1808d5198: mov qword ptr [r9 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7340;

    // 0x1808d519f: mov qword ptr [r9 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7348;

    // 0x1808d51eb: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7440;

    // 0x1808d5214: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t522;

    // 0x1808d5237: mov qword ptr [r9 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t559;
    *(uint8_t*)0x7fff001fefbe = t560;
    *(uint8_t*)0x7fff001fefbd = t561;
    *(uint8_t*)0x7fff001fefbc = t562;
    *(uint8_t*)0x7fff001fefbb = t563;
    *(uint8_t*)0x7fff001fefba = t564;
    *(uint8_t*)0x7fff001fefb9 = t565;
    *(uint64_t*)0x7fff001fefb8 = v7475;

    // 0x1808d524c: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7529;

    // 0x1808d5253: mov qword ptr [r9 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7537;

    // 0x1808d52b1: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3e;
    *(uint8_t*)0x7fff001fefde = 0xdc;
    *(uint8_t*)0x7fff001fefdd = 0xa4;
    *(uint8_t*)0x7fff001fefdc = 0x8d;
    *(uint8_t*)0x7fff001fefdb = 0xaf;
    *(uint8_t*)0x7fff001fefda = 0x6d;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v7639;

    // 0x1808d52c5: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x16;
    *(uint8_t*)0x7fff001fefe6 = 0x9e;
    *(uint8_t*)0x7fff001fefe5 = 0xed;
    *(uint8_t*)0x7fff001fefe4 = 0x76;
    *(uint8_t*)0x7fff001fefe3 = 0x4a;
    *(uint8_t*)0x7fff001fefe2 = 0x2c;
    *(uint8_t*)0x7fff001fefe1 = 0x89;
    *(uint64_t*)0x7fff001fefe0 = v7660;

    // 0x1803b9818: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1803b981d;

    // 0x1803b9825: call qword ptr [rax + 0x80]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1803b982b;

    // 0x18: add dword ptr [rax], eax
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x1718: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
