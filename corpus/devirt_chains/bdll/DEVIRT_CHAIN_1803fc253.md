# Devirtualized pseudocode — chain bdll_1803fc253

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fc253` |
| seed | `0xd479e845c392d12e` |
| insns_emulated | `3525` |
| expected_insns | `813` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16c2639fc1aa7948` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 811 |
| raw mem_writes | 6371 |
| stmts after lifting | 2052 |
| constant-only writes before fold | 1025 |
| constant-only writes after fold  | 1025 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 503 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x26a5a5b2
   rcx = 0x1a575aa
   rdx = 0x26a5a5b2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x16c2639fc1aa794a
```

## CSE common sub-expressions

```
    t1 = (v3105 & v3064)
    t2 = (v3328 * v3077)
    t3 = (v3401 * v3077)
    t4 = (v3077 * v3399)
    t5 = (v3403 + v3169)
    t6 = (v3391 + v3422)
    t7 = (v3440 + v3422)
    t8 = (v3459 - v3455)
    t9 = (v3447 - v3455)
   t10 = (v3455 + v3334)
   t11 = (v3477 + v3479)
   t12 = (v3469 - v3479)
   t13 = (v3510 + v3502)
   t14 = (v3911 ^ v3909)
   t15 = (v3913 * v3909)
   t16 = (v3924 >> 0x3c)
   t17 = (v3933 >> 0x20)
   t18 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t19 = (v3951 ^ v3949)
   t20 = (v3953 * v3949)
   t21 = (v3964 >> 0x3c)
   t22 = (v3973 >> 0x20)
   t23 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t24 = (v3942 ^ v3920)
   t25 = (v3989 * v3909)
   t26 = (v3982 ^ v3960)
   t27 = (v4000 * v3949)
   t28 = (v3996 ^ v4007)
   t29 = (v4018 ^ v4011)
   t30 = (v4042 ^ v4040)
   t31 = (v4044 * v4040)
   t32 = (v4055 >> 0x3c)
   t33 = (v4064 >> 0x20)
   t34 = (v4066 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
   t35 = (v4073 ^ v4051)
   t36 = (v4080 * v4040)
   t37 = (v4087 ^ v4007)
   t38 = (v4098 ^ v4091)
   t39 = (v4120 ^ v4118)
   t40 = (v4122 * v4118)
   t41 = (v4133 >> 0x3c)
   t42 = (v4142 >> 0x20)
   t43 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t44 = (v4151 ^ v4129)
   t45 = (v4158 * v4118)
   t46 = (v4165 ^ v4007)
   t47 = (v4176 ^ v4169)
   t48 = (v4236 | v4027)
   t49 = (v4238 | v4185)
   t50 = concat(0x0, ((v4257 == 1) ? 0x1 : 0x0))
   t51 = (v3036 ^ v4263)
   t52 = (v4265 * v4263)
   t53 = (v4276 >> 0x3c)
   t54 = (v4285 >> 0x20)
   t55 = (v4287 >> (zext<64>(extract<7:0>(v4278)) & 0x3f))
   t56 = zext<?>(v4316)
   t57 = (v4294 ^ v4272)
   t58 = (v4335 * v4263)
   t59 = (v4342 ^ v4007)
   t60 = (v4346 - v4353)
   t61 = (v4369 + v4361)
   t62 = (v4371 * v4317)
   t63 = (v4379 + v4353)
   t64 = (v4395 ^ v4391)
   t65 = (v4397 * v4391)
   t66 = (v4408 >> 0x3c)
   t67 = (v4417 >> 0x20)
   t68 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t69 = (v4426 ^ v4404)
   t70 = (v4442 ^ v4440)
   t71 = (v4446 * v4440)
   t72 = (v4457 >> 0x3c)
   t73 = (v4466 >> 0x20)
   t74 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
   t75 = (v4433 * v4391)
   t76 = (v4475 ^ v4453)
   t77 = (v4486 * v4440)
   t78 = (v4482 ^ v4493)
   t79 = (v4506 ^ v4504)
   t80 = (v4510 * v4504)
   t81 = (v4521 >> 0x3c)
   t82 = (v4530 >> 0x20)
   t83 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t84 = (v4546 ^ v4497)
   t85 = (v4539 ^ v4517)
   t86 = (v4555 * v4504)
   t87 = (v4562 ^ v4493)
   t88 = (v4573 ^ v4566)
   t89 = (v4595 - v4383)
   t90 = (v4575 | v4548)
   t91 = concat(extract<63:8>(v4622), ((v4627 == 1) ? 0x1 : 0x0))
   t92 = (v4633 ^ v4631)
   t93 = (v4637 * v4631)
   t94 = (v4648 >> 0x3c)
   t95 = (v4657 >> 0x20)
   t96 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t97 = concat(extract<63:8>(v4622), (((v4627 == 1) ? 0x1 : 0x0) & 0x1))
   t98 = (v4666 ^ v4644)
   t99 = (v4697 * v4631)
  t100 = (v4704 ^ v4493)
  t101 = concat(0x0, ((v4723 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4736)
  t103 = zext<?>(v4739)
  t104 = (v4760 ^ v4758)
  t105 = (v4762 * v4758)
  t106 = (v4773 >> 0x3c)
  t107 = (v4782 >> 0x20)
  t108 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
  t109 = (v4791 ^ v4769)
  t110 = (v4798 * v4758)
  t111 = (v4805 ^ v4493)
  t112 = (v4827 - v4383)
  t113 = (v4829 - v4618)
  t114 = (v4845 + v4837)
  t115 = (v4847 * v4740)
  t116 = (v4618 + v5044)
  t117 = (v5059 + v4383)
  t118 = (v5069 - v5061)
  t119 = (v5289 - v4383)
  t120 = (v5291 - v4618)
  t121 = (v5299 - v5044)
  t122 = (v5307 - v5092)
  t123 = (v5323 + v5315)
  t124 = (v5061 + v2792)
  t125 = (v5333 + v5092)
  t126 = (v5349 + v5341)
  t127 = (v5414 - v5433)
  t128 = (v5445 | v5447)
  t129 = (v5435 * v5449)
  t130 = (v5433 + v5456)
  t131 = (v5468 - v5460)
  t132 = (v5456 + v5480)
  t133 = (v5507 >> 0x2d)
  t134 = (v5527 - v5460)
  t135 = (v5529 - v5480)
  t136 = (v5480 + v5460)
  t137 = -(v5484)
  t138 = (v5561 * v5563)
  t139 = (v5537 - v5565)
  t140 = (v5553 - v5565)
  t141 = (v5545 + v5565)
  t142 = (v5577 - v5595)
  t143 = (v5585 + v5595)
  t144 = -(v5631)
  t145 = (v5641 | v5443)
  t146 = (v5633 * v5648)
  t147 = (v5659 * v5631)
  t148 = (v5661 - v5655)
  t149 = (v5665 * v5563)
  t150 = (v5673 + v5655)
  t151 = (v5677 + v5631)
  t152 = -(v5677)
  t153 = (v5695 - v5631)
  t154 = (v5697 + v3310)
  t155 = (v5685 + v5713)
  t156 = (v5687 - v5713)
  t157 = (v5749 - v5747)
  t158 = (v5751 * v5449)
  t159 = (v5765 | v5563)
  t160 = (v5767 | v5648)
  t161 = (v5790 * v5783)
  t162 = (v5796 + v5792)
  t163 = (v5806 + v5759)
  t164 = (v5798 * v5816)
  t165 = (v5816 - v5808)
  t166 = (v5759 + v5830)
  t167 = -(v5808)
  t168 = (v5842 - v5830)
  t169 = (v5830 + v5808)
  t170 = -(v5834)
  t171 = (v5874 * v5563)
  t172 = (v5850 - v5876)
  t173 = (v5866 - v5876)
  t174 = (v5858 + v5876)
  t175 = (v5888 - v5904)
  t176 = (v5896 + v5904)
  t177 = (v5962 - v5960)
  t178 = (v5964 - v5953)
  t179 = (v5982 + v5980)
  t180 = (v6056 | v4020)
  t181 = (v6065 - v5404)
  t182 = (v6067 + v6075)
  t183 = (v6058 | v4100)
  t184 = concat(extract<63:8>(v5941), ((v6099 == 0) ? 0x1 : 0x0))
  t185 = (v6173 - v5404)
  t186 = (v6215 * v4317)
  t187 = concat(extract<63:8>(v5941), (((v6099 == 0) ? 0x1 : 0x0) & 0xb6))
  t188 = (v6205 - v6223)
  t189 = (v6249 + v6241)
  t190 = concat(0x0, (0x1 | (((v6099 == 0) ? 0x1 : 0x0) & 0xb6)))
  t191 = zext<?>(v6273)
  t192 = (v6274 | v6276)
  t193 = (v6278 * v6077)
  t194 = (v6291 - v6287)
  t195 = (v6293 + v6301)
  t196 = (v6285 - v6287)
  t197 = (v6287 + v5414)
  t198 = (v6311 - v6327)
  t199 = (v6319 + v6327)
  t200 = (v6372 * v5783)
  t201 = (v6374 + v3330)
  t202 = (v6450 + v4809)
  t203 = (v6452 + v6488)
  t204 = (v6496 * v6276)
  t205 = (v6488 - v6504)
  t206 = (v6516 + v6508)
  t207 = (v6518 + v5271)
  t208 = (v6534 + v6504)
  t209 = (v6550 + v6542)
  t210 = (v6241 - v6261)
  t211 = (v6678 + v6686)
  t212 = (v6688 * v6276)
  t213 = (v6678 - v6690)
  t214 = (v6702 + v6694)
  t215 = (v6694 - v6712)
  t216 = (v6716 + v6686)
  t217 = (v6744 + v6223)
  t218 = (v6752 + v6261)
  t219 = (v6760 + v6690)
  t220 = (v6768 + v6712)
  t221 = (v6792 + v6784)
  t222 = (v6794 + v5363)
  t223 = (v6992 * v6990)
  t224 = (v6998 >> 0x20)
  t225 = (v7007 >> 0x3c)
  t226 = (v7000 >> (zext<64>(extract<7:0>(v7009)) & 0x3f))
  t227 = (v7016 ^ v6994)
  t228 = (v7023 * v6990)
  t229 = (v7030 ^ v6854)
  t230 = (v6986 << 0x2d)
  t231 = (v7041 | v6988)
  t232 = (v7066 * v7034)
  t233 = (v6854 ^ v7072)
  t234 = (v7074 ^ v7068)
  t235 = (v7088 & v7081)
  t236 = (v7081 >> 0x27)
  t237 = (v7104 * v7034)
  t238 = (v7110 - v7106)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2247)
  t296 = extract<55:48>(v2247)
  t297 = extract<47:40>(v2247)
  t298 = extract<39:32>(v2247)
  t299 = extract<31:24>(v2247)
  t300 = extract<23:16>(v2247)
  t301 = extract<15:8>(v2247)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2805)
  t324 = extract<55:48>(v2805)
  t325 = extract<47:40>(v2805)
  t326 = extract<39:32>(v2805)
  t327 = extract<31:24>(v2805)
  t328 = extract<23:16>(v2805)
  t329 = extract<15:8>(v2805)
  t330 = extract<63:56>(v2907)
  t331 = extract<55:48>(v2907)
  t332 = extract<47:40>(v2907)
  t333 = extract<39:32>(v2907)
  t334 = extract<31:24>(v2907)
  t335 = extract<23:16>(v2907)
  t336 = extract<15:8>(v2907)
  t337 = extract<63:56>(v3010)
  t338 = extract<55:48>(v3010)
  t339 = extract<47:40>(v3010)
  t340 = extract<39:32>(v3010)
  t341 = extract<31:24>(v3010)
  t342 = extract<23:16>(v3010)
  t343 = extract<15:8>(v3010)
  t344 = extract<63:56>(v3023)
  t345 = extract<55:48>(v3023)
  t346 = extract<47:40>(v3023)
  t347 = extract<39:32>(v3023)
  t348 = extract<31:24>(v3023)
  t349 = extract<23:16>(v3023)
  t350 = extract<15:8>(v3023)
  t351 = extract<63:56>(v3038)
  t352 = extract<55:48>(v3038)
  t353 = extract<47:40>(v3038)
  t354 = extract<39:32>(v3038)
  t355 = extract<31:24>(v3038)
  t356 = extract<23:16>(v3038)
  t357 = extract<15:8>(v3038)
  t358 = extract<63:56>(v3051)
  t359 = extract<55:48>(v3051)
  t360 = extract<47:40>(v3051)
  t361 = extract<39:32>(v3051)
  t362 = extract<31:24>(v3051)
  t363 = extract<23:16>(v3051)
  t364 = extract<15:8>(v3051)
  t365 = extract<63:56>(v3064)
  t366 = extract<55:48>(v3064)
  t367 = extract<47:40>(v3064)
  t368 = extract<39:32>(v3064)
  t369 = extract<31:24>(v3064)
  t370 = extract<23:16>(v3064)
  t371 = extract<15:8>(v3064)
  t372 = extract<63:56>(v3092)
  t373 = extract<55:48>(v3092)
  t374 = extract<47:40>(v3092)
  t375 = extract<39:32>(v3092)
  t376 = extract<31:24>(v3092)
  t377 = extract<23:16>(v3092)
  t378 = extract<15:8>(v3092)
  t379 = extract<63:56>(v3310)
  t380 = extract<55:48>(v3310)
  t381 = extract<47:40>(v3310)
  t382 = extract<39:32>(v3310)
  t383 = extract<31:24>(v3310)
  t384 = extract<23:16>(v3310)
  t385 = extract<15:8>(v3310)
  t386 = extract<63:56>(v3330)
  t387 = extract<55:48>(v3330)
  t388 = extract<47:40>(v3330)
  t389 = extract<39:32>(v3330)
  t390 = extract<31:24>(v3330)
  t391 = extract<23:16>(v3330)
  t392 = extract<15:8>(v3330)
  t393 = extract<63:56>(v3407)
  t394 = extract<55:48>(v3407)
  t395 = extract<47:40>(v3407)
  t396 = extract<39:32>(v3407)
  t397 = extract<31:24>(v3407)
  t398 = extract<23:16>(v3407)
  t399 = extract<15:8>(v3407)
  t400 = extract<63:56>(v3483)
  t401 = extract<55:48>(v3483)
  t402 = extract<47:40>(v3483)
  t403 = extract<39:32>(v3483)
  t404 = extract<31:24>(v3483)
  t405 = extract<23:16>(v3483)
  t406 = extract<15:8>(v3483)
  t407 = extract<63:56>(v3760)
  t408 = extract<55:48>(v3760)
  t409 = extract<47:40>(v3760)
  t410 = extract<39:32>(v3760)
  t411 = extract<31:24>(v3760)
  t412 = extract<23:16>(v3760)
  t413 = extract<15:8>(v3760)
  t414 = extract<63:56>(v4020)
  t415 = extract<55:48>(v4020)
  t416 = extract<47:40>(v4020)
  t417 = extract<39:32>(v4020)
  t418 = extract<31:24>(v4020)
  t419 = extract<23:16>(v4020)
  t420 = extract<15:8>(v4020)
  t421 = extract<63:56>(v4100)
  t422 = extract<55:48>(v4100)
  t423 = extract<47:40>(v4100)
  t424 = extract<39:32>(v4100)
  t425 = extract<31:24>(v4100)
  t426 = extract<23:16>(v4100)
  t427 = extract<15:8>(v4100)
  t428 = extract<63:56>(v4178)
  t429 = extract<55:48>(v4178)
  t430 = extract<47:40>(v4178)
  t431 = extract<39:32>(v4178)
  t432 = extract<31:24>(v4178)
  t433 = extract<23:16>(v4178)
  t434 = extract<15:8>(v4178)
  t435 = (extract<31:0>(v4261) & 0x1)
  t436 = extract<63:56>(v4317)
  t437 = extract<55:48>(v4317)
  t438 = extract<47:40>(v4317)
  t439 = extract<39:32>(v4317)
  t440 = extract<31:24>(v4316)
  t441 = extract<23:16>(v4316)
  t442 = extract<15:8>(v4316)
  t443 = (v4708 - v4715)
  t444 = (((v4627 == 1) ? 0x1 : 0x0) & 0x1)
  t445 = zext<?>(v4735)
  t446 = (extract<31:0>(v4733) & v4736)
  t447 = extract<63:56>(v4740)
  t448 = extract<55:48>(v4740)
  t449 = extract<47:40>(v4740)
  t450 = extract<39:32>(v4740)
  t451 = extract<31:24>(v4739)
  t452 = extract<23:16>(v4739)
  t453 = extract<15:8>(v4739)
  t454 = extract<63:56>(v4809)
  t455 = extract<55:48>(v4809)
  t456 = extract<47:40>(v4809)
  t457 = extract<39:32>(v4809)
  t458 = extract<31:24>(v4809)
  t459 = extract<23:16>(v4809)
  t460 = extract<15:8>(v4809)
  t461 = extract<63:56>(v5363)
  t462 = extract<55:48>(v5363)
  t463 = extract<47:40>(v5363)
  t464 = extract<39:32>(v5363)
  t465 = extract<31:24>(v5363)
  t466 = extract<23:16>(v5363)
  t467 = extract<15:8>(v5363)
  t468 = extract<63:56>(v5509)
  t469 = extract<55:48>(v5509)
  t470 = extract<47:40>(v5509)
  t471 = extract<39:32>(v5509)
  t472 = extract<31:24>(v5509)
  t473 = extract<23:16>(v5509)
  t474 = extract<15:8>(v5509)
  t475 = extract<63:56>(v6103)
  t476 = extract<55:48>(v6103)
  t477 = extract<47:40>(v6103)
  t478 = extract<39:32>(v6103)
  t479 = extract<31:24>(v6103)
  t480 = extract<23:16>(v6103)
  t481 = extract<15:8>(v6103)
  t482 = extract<63:56>(v5619)
  t483 = extract<55:48>(v5619)
  t484 = extract<47:40>(v5619)
  t485 = extract<39:32>(v5619)
  t486 = extract<31:24>(v5619)
  t487 = extract<23:16>(v5619)
  t488 = extract<15:8>(v5619)
  t489 = extract<63:56>(v5739)
  t490 = extract<55:48>(v5739)
  t491 = extract<47:40>(v5739)
  t492 = extract<39:32>(v5739)
  t493 = extract<31:24>(v5739)
  t494 = extract<23:16>(v5739)
  t495 = extract<15:8>(v5739)
  t496 = extract<63:56>(v5941)
  t497 = extract<55:48>(v5941)
  t498 = extract<47:40>(v5941)
  t499 = extract<39:32>(v5941)
  t500 = extract<31:24>(v5941)
  t501 = extract<23:16>(v5941)
  t502 = extract<15:8>(v5941)
  t503 = extract<63:56>(v5818)
  t504 = extract<55:48>(v5818)
  t505 = extract<47:40>(v5818)
  t506 = extract<39:32>(v5818)
  t507 = extract<31:24>(v5818)
  t508 = extract<23:16>(v5818)
  t509 = extract<15:8>(v5818)
  t510 = (0x1 | (((v6099 == 0) ? 0x1 : 0x0) & 0xb6))
  t511 = zext<?>(v6272)
  t512 = extract<63:56>(v6353)
  t513 = extract<55:48>(v6353)
  t514 = extract<47:40>(v6353)
  t515 = extract<39:32>(v6353)
  t516 = extract<31:24>(v6353)
  t517 = extract<23:16>(v6353)
  t518 = extract<15:8>(v6353)
  t519 = extract<63:56>(v6378)
  t520 = extract<55:48>(v6378)
  t521 = extract<47:40>(v6378)
  t522 = extract<39:32>(v6378)
  t523 = extract<31:24>(v6378)
  t524 = extract<23:16>(v6378)
  t525 = extract<15:8>(v6378)
  t526 = extract<63:56>(v6564)
  t527 = extract<55:48>(v6564)
  t528 = extract<47:40>(v6564)
  t529 = extract<39:32>(v6564)
  t530 = extract<31:24>(v6564)
  t531 = extract<23:16>(v6564)
  t532 = extract<15:8>(v6564)
  t533 = extract<63:56>(v6860)
  t534 = extract<55:48>(v6860)
  t535 = extract<47:40>(v6860)
  t536 = extract<39:32>(v6860)
  t537 = extract<31:24>(v6860)
  t538 = extract<23:16>(v6860)
  t539 = extract<15:8>(v6860)
  t540 = extract<63:56>(v6864)
  t541 = extract<55:48>(v6864)
  t542 = extract<47:40>(v6864)
  t543 = extract<39:32>(v6864)
  t544 = extract<31:24>(v6864)
  t545 = extract<23:16>(v6864)
  t546 = extract<15:8>(v6864)
  t547 = extract<63:56>(v6880)
  t548 = extract<55:48>(v6880)
  t549 = extract<47:40>(v6880)
  t550 = extract<39:32>(v6880)
  t551 = extract<31:24>(v6880)
  t552 = extract<23:16>(v6880)
  t553 = extract<15:8>(v6880)
  t554 = extract<63:56>(v6838)
  t555 = extract<55:48>(v6838)
  t556 = extract<47:40>(v6838)
  t557 = extract<39:32>(v6838)
  t558 = extract<31:24>(v6838)
  t559 = extract<23:16>(v6838)
  t560 = extract<15:8>(v6838)
  t561 = extract<63:56>(v6872)
  t562 = extract<55:48>(v6872)
  t563 = extract<47:40>(v6872)
  t564 = extract<39:32>(v6872)
  t565 = extract<31:24>(v6872)
  t566 = extract<23:16>(v6872)
  t567 = extract<15:8>(v6872)
  t568 = extract<7:0>(v7090)
  t569 = (0x2 * extract<7:0>(v7090))
  t570 = (0x3 * extract<7:0>(v7090))
  t571 = (0x4 * extract<7:0>(v7090))
  t572 = (0x5 * extract<7:0>(v7090))
  t573 = (0x6 * extract<7:0>(v7090))
  t574 = (0x7 * extract<7:0>(v7090))
  t575 = (0x8 * extract<7:0>(v7090))
  t576 = (0x9 * extract<7:0>(v7090))
  t577 = (0xa * extract<7:0>(v7090))
  t578 = (0xb * extract<7:0>(v7090))
  t579 = (0xc * extract<7:0>(v7090))
  t580 = (0xd * extract<7:0>(v7090))
  t581 = (0xe * extract<7:0>(v7090))
  t582 = (0xf * extract<7:0>(v7090))
  t583 = (0x10 * extract<7:0>(v7090))
  t584 = (0x11 * extract<7:0>(v7090))
  t585 = (0x12 * extract<7:0>(v7090))
  t586 = (0x13 * extract<7:0>(v7090))
  t587 = (0x14 * extract<7:0>(v7090))
  t588 = (0x15 * extract<7:0>(v7090))
  t589 = (0x16 * extract<7:0>(v7090))
  t590 = (0x17 * extract<7:0>(v7090))
  t591 = (0x18 * extract<7:0>(v7090))
  t592 = (0x19 * extract<7:0>(v7090))
  t593 = (0x1a * extract<7:0>(v7090))
  t594 = (0x1b * extract<7:0>(v7090))
  t595 = (0x1c * extract<7:0>(v7090))
  t596 = (0x1d * extract<7:0>(v7090))
  t597 = (0x1e * extract<7:0>(v7090))
  t598 = (0x1f * extract<7:0>(v7090))
  t599 = (0x20 * extract<7:0>(v7090))
  t600 = (0x21 * extract<7:0>(v7090))
  t601 = (0x22 * extract<7:0>(v7090))
  t602 = (0x23 * extract<7:0>(v7090))
  t603 = (0x24 * extract<7:0>(v7090))
  t604 = (0x25 * extract<7:0>(v7090))
  t605 = (0x26 * extract<7:0>(v7090))
  t606 = (0x27 * extract<7:0>(v7090))
  t607 = (0x28 * extract<7:0>(v7090))
  t608 = (0x29 * extract<7:0>(v7090))
  t609 = (0x2a * extract<7:0>(v7090))
  t610 = (0x2b * extract<7:0>(v7090))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811fc996: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18154c49e: mov rbp, rsp
    rbp = v2770;

    // 0x18154c4a8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18154c4b0: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18154c4b9: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18154c4c1: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18154c4e0: mov rcx, rax
    rcx = v2833;

    // 0x18154c518: mov r10, r8
    r10 = v2892;

    // 0x18154c51f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18154c550: mov r8, rdi
    r8 = v2820;

    // 0x18154c55c: imul rsi, rcx
    rsi = v2853;

    // 0x18154c563: mov r10, r9
    r10 = v2818;

    // 0x18154c569: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18154c57e: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18154c58a: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18154c599: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x18154c5a1: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18154c5b0: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18154c5bf: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x18154c5cb: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x18154c5d3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18154c5df: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18154c5ee: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x18154c611: mov rdx, rax
    rdx = v2833;

    // 0x18154c624: imul rdi, rcx
    rdi = v3149;

    // 0x18154c62b: mov rsi, r10
    rsi = v2985;

    // 0x18154c66c: imul rdi, rcx
    rdi = v3228;

    // 0x18154c688: mov r10, r8
    r10 = v2960;

    // 0x18154c69f: and r14, r13
    r14 = t1;

    // 0x18154c6b3: imul rax, rbx
    rax = t2;

    // 0x18154c6b7: mov rdx, rax
    rdx = v3330;

    // 0x18154c70e: imul r8, rbx
    r8 = t3;

    // 0x18154c712: imul rbx, rdi
    rbx = t4;

    // 0x18154c71d: add r8, rsi
    r8 = t5;

    // 0x18154c720: add rcx, r8
    rcx = t6;

    // 0x18154c730: add rdi, r8
    rdi = t7;

    // 0x18154c733: imul rcx, r13
    rcx = v3430;

    // 0x18154c737: mov r8, rbx
    r8 = v3407;

    // 0x18154c73a: sub r8, rcx
    r8 = t8;

    // 0x18154c73d: sub rdi, rcx
    rdi = t9;

    // 0x18154c740: lea rax, [rcx + rdx]
    rax = t10;

    // 0x18154c744: imul r8, r11
    r8 = v3461;

    // 0x18154c748: add rax, r8
    rax = t11;

    // 0x18154c74f: sub rdi, r8
    rdi = t12;

    // 0x18154c75c: add rax, rdi
    rax = t13;

    // 0x18154c75f: mov rsi, rax
    rsi = v3512;

    // 0x18154c76c: mov rax, qword ptr [rbp - 0x78]
    rax = v3079;

    // 0x18154c770: mov r8, rax
    r8 = v3524;

    // 0x18154c773: xor r8, rdi
    r8 = v3522;

    // 0x18154c77a: mov rcx, r8
    rcx = v3535;

    // 0x18154c781: mov rdx, r8
    rdx = v3535;

    // 0x18154c798: mov rbx, rax
    rbx = v3524;

    // 0x18154c79b: xor rbx, r8
    rbx = v3571;

    // 0x18154c7a2: mov rcx, rbx
    rcx = v3582;

    // 0x18154c7a9: mov r11, rbx
    r11 = v3582;

    // 0x18154c7c8: mov r8, rax
    r8 = v3524;

    // 0x18154c7cb: xor r8, rdi
    r8 = v3626;

    // 0x18154c7d2: mov rcx, r8
    rcx = v3637;

    // 0x18154c7d9: mov r14, r8
    r14 = v3637;

    // 0x18154c804: mov r8, rax
    r8 = v3524;

    // 0x18154c807: xor r8, rdi
    r8 = v3693;

    // 0x18154c80e: mov rcx, r8
    rcx = v3704;

    // 0x18154c815: mov r14, r8
    r14 = v3704;

    // 0x18154c836: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3520;

    // 0x18154c869: xor rax, r8
    rax = v3819;

    // 0x18154c870: mov rcx, rax
    rcx = v3828;

    // 0x18154c877: mov rbx, rax
    rbx = v3828;

    // 0x18154c8a2: mov rsi, rax
    rsi = v3889;

    // 0x18154c8b6: mov r8, r9
    r8 = v3036;

    // 0x18154c8b9: xor r8, rbx
    r8 = t14;

    // 0x18154c8bc: imul r8, rbx
    r8 = t15;

    // 0x18154c8c0: mov rcx, r8
    rcx = v3920;

    // 0x18154c8c3: shr rcx, 0x3c
    rcx = t16;

    // 0x18154c8c7: mov rdi, r8
    rdi = v3920;

    // 0x18154c8ca: shr rdi, 0x20
    rdi = t17;

    // 0x18154c8ce: shr rdi, cl
    rdi = t18;

    // 0x18154c8db: mov r11, r9
    r11 = v3036;

    // 0x18154c8de: xor r11, rdx
    r11 = t19;

    // 0x18154c8e1: imul r11, rdx
    r11 = t20;

    // 0x18154c8e5: mov rcx, r11
    rcx = v3960;

    // 0x18154c8e8: shr rcx, 0x3c
    rcx = t21;

    // 0x18154c8ec: mov rax, r11
    rax = v3960;

    // 0x18154c8ef: shr rax, 0x20
    rax = t22;

    // 0x18154c8f3: shr rax, cl
    rax = t23;

    // 0x18154c8f6: xor rdi, r8
    rdi = t24;

    // 0x18154c8f9: imul rdi, rbx
    rdi = t25;

    // 0x18154c8fd: xor rax, r11
    rax = t26;

    // 0x18154c900: imul rax, rdx
    rax = t27;

    // 0x18154c904: xor rdi, rax
    rdi = t28;

    // 0x18154c911: xor rcx, rdi
    rcx = t29;

    // 0x18154c914: mov r11, rcx
    r11 = v4020;

    // 0x18154c928: mov rdi, r9
    rdi = v3036;

    // 0x18154c92b: xor rdi, rdx
    rdi = t30;

    // 0x18154c92e: imul rdi, rdx
    rdi = t31;

    // 0x18154c932: mov rcx, rdi
    rcx = v4051;

    // 0x18154c935: shr rcx, 0x3c
    rcx = t32;

    // 0x18154c939: mov r8, rdi
    r8 = v4051;

    // 0x18154c93c: shr r8, 0x20
    r8 = t33;

    // 0x18154c940: shr r8, cl
    r8 = t34;

    // 0x18154c943: xor r8, rdi
    r8 = t35;

    // 0x18154c946: imul r8, rdx
    r8 = t36;

    // 0x18154c94a: xor r8, rax
    r8 = t37;

    // 0x18154c957: xor rdx, r8
    rdx = t38;

    // 0x18154c96b: mov rdi, r9
    rdi = v3036;

    // 0x18154c96e: xor rdi, rbx
    rdi = t39;

    // 0x18154c971: imul rdi, rbx
    rdi = t40;

    // 0x18154c975: mov rcx, rdi
    rcx = v4129;

    // 0x18154c978: shr rcx, 0x3c
    rcx = t41;

    // 0x18154c97c: mov r8, rdi
    r8 = v4129;

    // 0x18154c97f: shr r8, 0x20
    r8 = t42;

    // 0x18154c983: shr r8, cl
    r8 = t43;

    // 0x18154c986: xor r8, rdi
    r8 = t44;

    // 0x18154c989: imul r8, rbx
    r8 = t45;

    // 0x18154c98d: xor r8, rax
    r8 = t46;

    // 0x18154c99a: xor rcx, r8
    rcx = t47;

    // 0x18154c99d: mov rdi, rcx
    rdi = v4178;

    // 0x18154c9bf: sub rbx, r14
    rbx = v4222;

    // 0x18154c9c2: imul rbx, rcx
    rbx = v4224;

    // 0x18154c9c6: mov rcx, rdx
    rcx = v4100;

    // 0x18154c9c9: or rcx, r11
    rcx = t48;

    // 0x18154c9ce: or rcx, rdi
    rcx = t49;

    // 0x18154c9d1: sete dl
    rdx = t50;

    // 0x18154c9d4: mov rsi, rdx
    rsi = v4259;

    // 0x18154c9e1: xor r9, rdx
    r9 = t51;

    // 0x18154c9e4: imul r9, rdx
    r9 = t52;

    // 0x18154c9e8: mov rcx, r9
    rcx = v4272;

    // 0x18154c9eb: shr rcx, 0x3c
    rcx = t53;

    // 0x18154c9ef: mov rdi, r9
    rdi = v4272;

    // 0x18154c9f2: shr rdi, 0x20
    rdi = t54;

    // 0x18154c9f6: shr rdi, cl
    rdi = t55;

    // 0x18154ca03: mov r8, qword ptr [rbp - 0x28]
    r8 = v3190;

    // 0x18154ca0b: and esi, r13d
    rsi = t56;

    // 0x18154ca12: xor rdi, r9
    rdi = t57;

    // 0x18154ca15: imul rdi, rdx
    rdi = t58;

    // 0x18154ca19: xor rdi, rax
    rdi = t59;

    // 0x18154ca1c: add rbx, r14
    rbx = v4232;

    // 0x18154ca1f: sub rdi, rbx
    rdi = t60;

    // 0x18154ca2c: add r13, rdi
    r13 = t61;

    // 0x18154ca2f: imul r13, rsi
    r13 = t62;

    // 0x18154ca33: add r13, rbx
    r13 = t63;

    // 0x18154ca40: mov r8, qword ptr [rbp - 0x50]
    r8 = v3064;

    // 0x18154ca44: mov rdx, r8
    rdx = v4393;

    // 0x18154ca47: xor rdx, rdi
    rdx = t64;

    // 0x18154ca4a: imul rdx, rdi
    rdx = t65;

    // 0x18154ca4e: mov rcx, rdx
    rcx = v4404;

    // 0x18154ca51: shr rcx, 0x3c
    rcx = t66;

    // 0x18154ca55: mov rax, rdx
    rax = v4404;

    // 0x18154ca58: shr rax, 0x20
    rax = t67;

    // 0x18154ca5c: shr rax, cl
    rax = t68;

    // 0x18154ca5f: xor rax, rdx
    rax = t69;

    // 0x18154ca6c: mov rsi, r8
    rsi = v4393;

    // 0x18154ca6f: mov r9, r8
    r9 = v4393;

    // 0x18154ca72: xor rsi, rdx
    rsi = t70;

    // 0x18154ca75: imul rsi, rdx
    rsi = t71;

    // 0x18154ca79: mov rcx, rsi
    rcx = v4453;

    // 0x18154ca7c: shr rcx, 0x3c
    rcx = t72;

    // 0x18154ca80: mov r8, rsi
    r8 = v4453;

    // 0x18154ca83: shr r8, 0x20
    r8 = t73;

    // 0x18154ca87: shr r8, cl
    r8 = t74;

    // 0x18154ca8a: imul rax, rdi
    rax = t75;

    // 0x18154ca8e: xor r8, rsi
    r8 = t76;

    // 0x18154ca91: imul r8, rdx
    r8 = t77;

    // 0x18154ca95: xor rax, r8
    rax = t78;

    // 0x18154caa2: mov rsi, r9
    rsi = v4444;

    // 0x18154caa5: mov r11, r9
    r11 = v4444;

    // 0x18154caa8: xor rsi, rdx
    rsi = t79;

    // 0x18154caab: imul rsi, rdx
    rsi = t80;

    // 0x18154caaf: mov rcx, rsi
    rcx = v4517;

    // 0x18154cab2: shr rcx, 0x3c
    rcx = t81;

    // 0x18154cab6: mov rdi, rsi
    rdi = v4517;

    // 0x18154cab9: shr rdi, 0x20
    rdi = t82;

    // 0x18154cabd: shr rdi, cl
    rdi = t83;

    // 0x18154caca: xor rcx, rax
    rcx = t84;

    // 0x18154cacd: xor rdi, rsi
    rdi = t85;

    // 0x18154cad0: imul rdi, rdx
    rdi = t86;

    // 0x18154cad4: xor rdi, r8
    rdi = t87;

    // 0x18154cae1: xor rax, rdi
    rax = t88;

    // 0x18154cae4: mov r9, r10
    r9 = v3280;

    // 0x18154caea: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2937;

    // 0x18154cafa: sub rdi, r13
    rdi = t89;

    // 0x18154cb04: imul rdi, rdx
    rdi = v4597;

    // 0x18154cb08: or rax, rcx
    rax = t90;

    // 0x18154cb0b: sete al
    rax = t91;

    // 0x18154cb18: mov rsi, r11
    rsi = v4508;

    // 0x18154cb1b: mov r14, r11
    r14 = v4508;

    // 0x18154cb1e: xor rsi, rdx
    rsi = t92;

    // 0x18154cb21: imul rsi, rdx
    rsi = t93;

    // 0x18154cb25: mov rcx, rsi
    rcx = v4644;

    // 0x18154cb28: shr rcx, 0x3c
    rcx = t94;

    // 0x18154cb2c: mov r11, rsi
    r11 = v4644;

    // 0x18154cb2f: shr r11, 0x20
    r11 = t95;

    // 0x18154cb33: shr r11, cl
    r11 = t96;

    // 0x18154cb40: mov r15, qword ptr [rbp - 0x20]
    r15 = v3291;

    // 0x18154cb44: mov r10, qword ptr [rbp - 0x30]
    r10 = v3259;

    // 0x18154cb4c: and al, bl
    rax = t97;

    // 0x18154cb4e: xor r11, rsi
    r11 = t98;

    // 0x18154cb51: imul r11, rdx
    r11 = t99;

    // 0x18154cb55: xor r11, r8
    r11 = t100;

    // 0x18154cb65: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3483;

    // 0x18154cb69: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3760;

    // 0x18154cb76: sete cl
    rcx = t101;

    // 0x18154cb79: movzx eax, al
    rax = t102;

    // 0x18154cb7c: and ecx, eax
    rcx = t103;

    // 0x18154cb8c: mov rdx, r14
    rdx = v4635;

    // 0x18154cb8f: xor rdx, rax
    rdx = t104;

    // 0x18154cb92: imul rdx, rax
    rdx = t105;

    // 0x18154cb96: mov rcx, rdx
    rcx = v4769;

    // 0x18154cb99: shr rcx, 0x3c
    rcx = t106;

    // 0x18154cb9d: mov rsi, rdx
    rsi = v4769;

    // 0x18154cba0: shr rsi, 0x20
    rsi = t107;

    // 0x18154cba4: shr rsi, cl
    rsi = t108;

    // 0x18154cba7: xor rsi, rdx
    rsi = t109;

    // 0x18154cbaa: imul rsi, rax
    rsi = t110;

    // 0x18154cbae: xor rsi, r8
    rsi = t111;

    // 0x18154cbb5: mov rax, rsi
    rax = v4809;

    // 0x18154cbb8: sub rax, r13
    rax = t112;

    // 0x18154cbbb: sub rax, rdi
    rax = t113;

    // 0x18154cbc8: add rdx, rax
    rdx = t114;

    // 0x18154cbd5: mov rsi, rbx
    rsi = v4729;

    // 0x18154cbd8: xor rsi, rax
    rsi = v4855;

    // 0x18154cbdf: mov rcx, rsi
    rcx = v4866;

    // 0x18154cbe6: mov r10, rsi
    r10 = v4866;

    // 0x18154cbfa: mov r11, rbx
    r11 = v4729;

    // 0x18154cbfd: mov r14, rbx
    r14 = v4729;

    // 0x18154cc00: xor r11, r8
    r11 = v4895;

    // 0x18154cc07: mov rcx, r11
    rcx = v4908;

    // 0x18154cc0e: mov rbx, r11
    rbx = v4908;

    // 0x18154cc40: mov r8, r14
    r8 = v4899;

    // 0x18154cc43: mov r15, r14
    r15 = v4899;

    // 0x18154cc46: xor r8, rsi
    r8 = v4975;

    // 0x18154cc4d: mov rcx, r8
    rcx = v4988;

    // 0x18154cc54: mov r11, r8
    r11 = v4988;

    // 0x18154cc75: imul rdx, qword ptr [rbp - 0x18]
    rdx = t115;

    // 0x18154cc7d: mov r11, qword ptr [rbp - 0x10]
    r11 = v2892;

    // 0x18154cc84: lea rsi, [rdi + rdx]
    rsi = t116;

    // 0x18154cc88: add rsi, r13
    rsi = t117;

    // 0x18154cc95: sub rbx, rsi
    rbx = t118;

    // 0x18154cca0: imul rbx, r8
    rbx = v5071;

    // 0x18154ccbb: xor r14, r8
    r14 = v5112;

    // 0x18154ccc2: mov rcx, r14
    rcx = v5132;

    // 0x18154ccc9: mov r11, r14
    r11 = v5132;

    // 0x18154ccf8: mov r12, r8
    r12 = v5207;

    // 0x18154cd05: mov r8, r15
    r8 = v4979;

    // 0x18154cd08: xor r8, r11
    r8 = v5211;

    // 0x18154cd0f: mov rcx, r8
    rcx = v5222;

    // 0x18154cd16: mov r14, r8
    r14 = v5222;

    // 0x18154cd34: mov rax, r14
    rax = v5271;

    // 0x18154cd37: sub rax, r13
    rax = t119;

    // 0x18154cd3a: sub rax, rdi
    rax = t120;

    // 0x18154cd3d: sub rax, rdx
    rax = t121;

    // 0x18154cd40: sub rax, rbx
    rax = t122;

    // 0x18154cd4d: add rcx, rax
    rcx = t123;

    // 0x18154cd50: add rsi, qword ptr [rbp - 0x80]
    rsi = t124;

    // 0x18154cd54: add rsi, rbx
    rsi = t125;

    // 0x18154cd61: add rax, rsi
    rax = t126;

    // 0x18154cd68: add rax, rcx
    rax = v5351;

    // 0x18154cd79: mov rcx, r9
    rcx = v4582;

    // 0x18154cd9b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2907;

    // 0x18154cda2: sub rax, rdx
    rax = t127;

    // 0x18154cda5: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4317;

    // 0x18154cda9: mov r10, rbx
    r10 = v5443;

    // 0x18154cdac: mov r8, qword ptr [rbp - 0x68]
    r8 = v4204;

    // 0x18154cdb0: or r10, r8
    r10 = t128;

    // 0x18154cdb3: imul rax, r10
    rax = t129;

    // 0x18154cdb7: add rdx, rax
    rdx = t130;

    // 0x18154cdba: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x18154cdbe: sub r14, rdx
    r14 = t131;

    // 0x18154cdc1: mov r9, qword ptr [rbp - 0x28]
    r9 = v4605;

    // 0x18154cdc5: imul r14, r9
    r14 = v5470;

    // 0x18154cdc9: add rax, r14
    rax = t132;

    // 0x18154cdd2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3064;

    // 0x18154cdd6: shr rsi, cl
    rsi = t133;

    // 0x18154cddd: mov rcx, rsi
    rcx = v5509;

    // 0x18154cde0: sub rcx, rdx
    rcx = t134;

    // 0x18154cde3: sub rcx, r14
    rcx = t135;

    // 0x18154cde6: add r14, rdx
    r14 = t136;

    // 0x18154cde9: neg rax
    rax = t137;

    // 0x18154cdec: mov rdx, rax
    rdx = v5553;

    // 0x18154cdef: mov r13, qword ptr [rbp - 0x18]
    r13 = v4740;

    // 0x18154cdf3: imul rdx, r13
    rdx = t138;

    // 0x18154cdf7: sub rcx, rdx
    rcx = t139;

    // 0x18154cdfa: sub rax, rdx
    rax = t140;

    // 0x18154cdfd: add r14, rdx
    r14 = t141;

    // 0x18154ce00: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5079;

    // 0x18154ce04: imul rcx, rdx
    rcx = v5569;

    // 0x18154ce08: sub rax, rcx
    rax = t142;

    // 0x18154ce0b: add r14, rcx
    r14 = t143;

    // 0x18154ce12: add r14, rax
    r14 = v5607;

    // 0x18154ce15: mov r11, qword ptr [rbp - 0x30]
    r11 = v4899;

    // 0x18154ce19: mov rcx, r11
    rcx = v5627;

    // 0x18154ce1c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3010;

    // 0x18154ce23: sub rcx, rsi
    rcx = t144;

    // 0x18154ce26: or r8, r9
    r8 = v5447;

    // 0x18154ce29: or r8, rbx
    r8 = t145;

    // 0x18154ce2c: imul rcx, r8
    rcx = t146;

    // 0x18154ce3a: imul rax, rsi
    rax = t147;

    // 0x18154ce3e: sub rax, rcx
    rax = t148;

    // 0x18154ce41: imul rax, r13
    rax = t149;

    // 0x18154ce45: add rax, rcx
    rax = t150;

    // 0x18154ce48: lea rcx, [rax + rsi]
    rcx = t151;

    // 0x18154ce4c: neg rax
    rax = t152;

    // 0x18154ce4f: mov rdi, rax
    rdi = v5687;

    // 0x18154ce52: sub rdi, rsi
    rdi = t153;

    // 0x18154ce55: add rdi, qword ptr [rbp - 0xc0]
    rdi = t154;

    // 0x18154ce5c: imul rdi, rdx
    rdi = v5705;

    // 0x18154ce60: add rcx, rdi
    rcx = t155;

    // 0x18154ce63: sub rax, rdi
    rax = t156;

    // 0x18154ce6a: mov rdi, r12
    rdi = v5253;

    // 0x18154ce6d: add rax, rcx
    rax = v5717;

    // 0x18154ce70: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3023;

    // 0x18154ce77: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3092;

    // 0x18154ce7e: sub rcx, r9
    rcx = t157;

    // 0x18154ce81: imul rcx, r10
    rcx = t158;

    // 0x18154ce85: mov r12, rdx
    r12 = v5593;

    // 0x18154ce88: mov rsi, rdx
    rsi = v5593;

    // 0x18154ce8b: or rsi, r13
    rsi = t159;

    // 0x18154ce8e: or rsi, r8
    rsi = t160;

    // 0x18154ce91: mov r10, rdi
    r10 = v5737;

    // 0x18154ce94: or rsi, rdi
    rsi = v5774;

    // 0x18154cea1: imul rdi, rsi
    rdi = t161;

    // 0x18154ceaf: add rdx, rdi
    rdx = t162;

    // 0x18154ceb2: mov rdi, r9
    rdi = v5747;

    // 0x18154ceb5: add rdi, rcx
    rdi = t163;

    // 0x18154ceb8: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3051;

    // 0x18154cebf: imul rdx, rbx
    rdx = t164;

    // 0x18154cec3: sub rbx, rdi
    rbx = t165;

    // 0x18154cec6: imul rbx, qword ptr [rbp - 0x28]
    rbx = v5822;

    // 0x18154cecb: add rcx, rbx
    rcx = t166;

    // 0x18154cece: sub r11, rdi
    r11 = t167;

    // 0x18154ced1: sub r11, rbx
    r11 = t168;

    // 0x18154ced4: add rbx, rdi
    rbx = t169;

    // 0x18154ced7: neg rcx
    rcx = t170;

    // 0x18154ceda: mov r8, rcx
    r8 = v5866;

    // 0x18154cedd: imul r8, r13
    r8 = t171;

    // 0x18154cee1: sub r11, r8
    r11 = t172;

    // 0x18154cee4: sub rcx, r8
    rcx = t173;

    // 0x18154cee7: add rbx, r8
    rbx = t174;

    // 0x18154ceea: imul r11, r12
    r11 = v5880;

    // 0x18154ceee: sub rcx, r11
    rcx = t175;

    // 0x18154cef1: add rbx, r11
    rbx = t176;

    // 0x18154cef8: mov r9, r10
    r9 = v5781;

    // 0x18154cf02: add rbx, rcx
    rbx = v5916;

    // 0x18154cf0f: mov r11, qword ptr [rbp - 0x58]
    r11 = v4582;

    // 0x18154cf16: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2985;

    // 0x18154cf1a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3038;

    // 0x18154cf21: sub r8, rcx
    r8 = t177;

    // 0x18154cf24: sub r8, rdi
    r8 = t178;

    // 0x18154cf27: mov r10, r8
    r10 = v5972;

    // 0x18154cf34: add r8, r10
    r8 = t179;

    // 0x18154cf4d: or r11, r9
    r11 = v5928;

    // 0x18154cf64: add r8, r11
    r8 = v6040;

    // 0x18154cf67: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4178;

    // 0x18154cf6e: or rcx, qword ptr [rbp - 0xa8]
    rcx = t180;

    // 0x18154cf75: mov r11, qword ptr [rbp - 0x50]
    r11 = v3064;

    // 0x18154cf79: sub r11, r15
    r11 = t181;

    // 0x18154cf86: add r11, rdi
    r11 = t182;

    // 0x18154cf90: or rcx, qword ptr [rbp - 0xb0]
    rcx = t183;

    // 0x18154cf97: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x18154cf9e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5363;

    // 0x18154cfc3: setne bl
    rbx = t184;

    // 0x18154cfc6: mov rax, qword ptr [rbp - 0x48]
    rax = v5509;

    // 0x18154cfca: sub rax, r15
    rax = t185;

    // 0x18154cfd7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3889;

    // 0x18154cfec: add r15, rdx
    r15 = v6191;

    // 0x18154cfef: imul r15, qword ptr [rbp - 0x68]
    r15 = v6193;

    // 0x18154d004: imul r14, qword ptr [rbp - 0x60]
    r14 = t186;

    // 0x18154d009: or bl, dil
    rbx = t184;

    // 0x18154d00c: and bl, r10b
    rbx = t187;

    // 0x18154d00f: sub rdx, r14
    rdx = t188;

    // 0x18154d01c: add r9, rdx
    r9 = t189;

    // 0x18154d01f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4605;

    // 0x18154d023: imul r9, rdi
    r9 = v6251;

    // 0x18154d027: or dil, bl
    rdi = t190;

    // 0x18154d02a: movzx edi, dil
    rdi = t191;

    // 0x18154d02e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4740;

    // 0x18154d032: or rdi, r12
    rdi = t192;

    // 0x18154d035: mov r8, r11
    r8 = v6077;

    // 0x18154d038: imul rdi, r11
    rdi = t193;

    // 0x18154d03c: mov r10, rax
    r10 = v6175;

    // 0x18154d03f: sub r10, rdi
    r10 = t194;

    // 0x18154d04c: add r10, rax
    r10 = t195;

    // 0x18154d04f: sub r8, rdi
    r8 = t196;

    // 0x18154d052: add rdi, qword ptr [rbp - 0x98]
    rdi = t197;

    // 0x18154d059: imul r10, qword ptr [rbp - 0x20]
    r10 = v6303;

    // 0x18154d05e: sub r8, r10
    r8 = t198;

    // 0x18154d061: add rdi, r10
    rdi = t199;

    // 0x18154d064: mov rax, qword ptr [rbp - 0x88]
    rax = v5781;

    // 0x18154d06f: add rdi, r8
    rdi = v6339;

    // 0x18154d079: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3407;

    // 0x18154d080: imul rdi, rsi
    rdi = t200;

    // 0x18154d084: add rdi, qword ptr [rbp - 0x100]
    rdi = t201;

    // 0x18154d092: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3079;

    // 0x18154d096: mov r8, qword ptr [rbp - 0x30]
    r8 = v4899;

    // 0x18154d09a: sub rdi, r8
    rdi = v6397;

    // 0x18154d09d: or rsi, rcx
    rsi = v5783;

    // 0x18154d0a0: mov r10, rcx
    r10 = v6185;

    // 0x18154d0a7: add rsi, r8
    rsi = v6399;

    // 0x18154d0c9: add rdi, qword ptr [rbp - 0x40]
    rdi = t202;

    // 0x18154d0de: mov rsi, r10
    rsi = v6416;

    // 0x18154d0e1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x18154d0e5: mov r10, rbx
    r10 = v6476;

    // 0x18154d0eb: sub r10, r8
    r10 = v6480;

    // 0x18154d0ee: add rdi, r10
    rdi = t203;

    // 0x18154d0f1: imul rdi, r12
    rdi = t204;

    // 0x18154d0f5: sub r10, rdi
    r10 = t205;

    // 0x18154d102: add r11, r10
    r11 = t206;

    // 0x18154d105: add r11, qword ptr [rbp - 0x38]
    r11 = t207;

    // 0x18154d109: add r8, rcx
    r8 = v6443;

    // 0x18154d10c: add r8, rdi
    r8 = t208;

    // 0x18154d119: add rcx, r8
    rcx = t209;

    // 0x18154d120: add rcx, r11
    rcx = v6552;

    // 0x18154d137: mov r11, qword ptr [rbp - 0x110]
    r11 = v2995;

    // 0x18154d160: add r10, r8
    r10 = v6609;

    // 0x18154d197: sub rdx, r9
    rdx = t210;

    // 0x18154d1a4: lea r8, [rdx + rdi]
    r8 = t211;

    // 0x18154d1a8: imul r8, r12
    r8 = t212;

    // 0x18154d1ac: sub rdx, r8
    rdx = t213;

    // 0x18154d1b9: add r10, rdx
    r10 = t214;

    // 0x18154d1bc: imul r10, qword ptr [rbp - 0x20]
    r10 = v6704;

    // 0x18154d1c1: sub rdx, r10
    rdx = t215;

    // 0x18154d1c4: add rdx, rdi
    rdx = t216;

    // 0x18154d1cb: add rcx, r11
    rcx = v6593;

    // 0x18154d1d1: add rcx, r14
    rcx = t217;

    // 0x18154d1d4: add rcx, r9
    rcx = t218;

    // 0x18154d1d7: add rcx, r8
    rcx = t219;

    // 0x18154d1da: add rcx, r10
    rcx = t220;

    // 0x18154d1dd: add rcx, rdx
    rcx = v6776;

    // 0x18154d1ea: add rax, rcx
    rax = t221;

    // 0x18154d1ed: add rax, qword ptr [rbp - 0x10]
    rax = t222;

    // 0x18154d1f1: mov r12, r13
    r12 = v6101;

    // 0x18154d1fb: pop rbp
    rbp = v2057;

    // 0x1803d7132: mov rsp, r12
    rsp = v6810;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5619;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5739;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5941;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6048;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5818;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6353;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6378;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6422;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180085221: mov rsi, r9
    rsi = v6866;

    // 0x180085224: mov rdi, r8
    rdi = v6844;

    // 0x180085227: mov rax, rcx
    rax = v6852;

    // 0x180085234: mov r9, rdx
    r9 = v6854;

    // 0x180085237: imul r9, r8
    r9 = t223;

    // 0x18008523b: mov r15, r9
    r15 = v6994;

    // 0x18008523e: shr r15, 0x20
    r15 = t224;

    // 0x180085242: mov rcx, r9
    rcx = v6994;

    // 0x180085245: shr rcx, 0x3c
    rcx = t225;

    // 0x180085249: shr r15, cl
    r15 = t226;

    // 0x18008524c: xor r15, r9
    r15 = t227;

    // 0x18008524f: imul r15, r8
    r15 = t228;

    // 0x180085253: xor r15, rdx
    r15 = t229;

    // 0x180085256: shl rdi, 0x2d
    rdi = t230;

    // 0x18008525a: or rdi, rax
    rdi = t231;

    // 0x18008525d: mov rbx, qword ptr [rsi + 8]
    rbx = 0x0;

    // 0x1800852d8: imul rax, r15
    rax = t232;

    // 0x1800852e6: xor rdx, rcx
    rdx = t233;

    // 0x1800852e9: xor rdx, rax
    rdx = t234;

    // 0x1800852f6: and rax, rdx
    rax = t235;

    // 0x1800852f9: shr rdx, 0x27
    rdx = t236;

    // 0x180085307: imul rcx, r15
    rcx = t237;

    // 0x180085312: sub r10, rcx
    r10 = t238;

    // 0x18008531a: mov rcx, rdx
    rcx = v7097;

    // 0x18008531d: mov rdx, rax
    rdx = v7090;

    // 0x180085320: mov r8, rsi
    r8 = v6984;

    // 0x180085323: mov r9, rdi
    r9 = v7048;

    // 0x180085326: call r10
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee7f = t246;
    *(uint8_t*)0x7fff001fee7e = t247;
    *(uint8_t*)0x7fff001fee7d = t248;
    *(uint8_t*)0x7fff001fee7c = t249;
    *(uint8_t*)0x7fff001fee7b = t250;
    *(uint8_t*)0x7fff001fee7a = t251;
    *(uint8_t*)0x7fff001fee79 = t252;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001feebf = t260;
    *(uint8_t*)0x7fff001feebe = t261;
    *(uint8_t*)0x7fff001feebd = t262;
    *(uint8_t*)0x7fff001feebc = t263;
    *(uint8_t*)0x7fff001feebb = t264;
    *(uint8_t*)0x7fff001feeba = t265;
    *(uint8_t*)0x7fff001feeb9 = t266;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t267;
    *(uint8_t*)0x7fff001feec6 = t268;
    *(uint8_t*)0x7fff001feec5 = t269;
    *(uint8_t*)0x7fff001feec4 = t270;
    *(uint8_t*)0x7fff001feec3 = t271;
    *(uint8_t*)0x7fff001feec2 = t272;
    *(uint8_t*)0x7fff001feec1 = t273;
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
    *(uint8_t*)0x7fff001feee7 = t274;
    *(uint8_t*)0x7fff001feee6 = t275;
    *(uint8_t*)0x7fff001feee5 = t276;
    *(uint8_t*)0x7fff001feee4 = t277;
    *(uint8_t*)0x7fff001feee3 = t278;
    *(uint8_t*)0x7fff001feee2 = t279;
    *(uint8_t*)0x7fff001feee1 = t280;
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
    *(uint8_t*)0x7fff001feeff = t281;
    *(uint8_t*)0x7fff001feefe = t282;
    *(uint8_t*)0x7fff001feefd = t283;
    *(uint8_t*)0x7fff001feefc = t284;
    *(uint8_t*)0x7fff001feefb = t285;
    *(uint8_t*)0x7fff001feefa = t286;
    *(uint8_t*)0x7fff001feef9 = t287;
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
    *(uint8_t*)0x7fff001fef0f = t288;
    *(uint8_t*)0x7fff001fef0e = t289;
    *(uint8_t*)0x7fff001fef0d = t290;
    *(uint8_t*)0x7fff001fef0c = t291;
    *(uint8_t*)0x7fff001fef0b = t292;
    *(uint8_t*)0x7fff001fef0a = t293;
    *(uint8_t*)0x7fff001fef09 = t294;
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
    *(uint8_t*)0x7fff001fef37 = t295;
    *(uint8_t*)0x7fff001fef36 = t296;
    *(uint8_t*)0x7fff001fef35 = t297;
    *(uint8_t*)0x7fff001fef34 = t298;
    *(uint8_t*)0x7fff001fef33 = t299;
    *(uint8_t*)0x7fff001fef32 = t300;
    *(uint8_t*)0x7fff001fef31 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef7f = t309;
    *(uint8_t*)0x7fff001fef7e = t310;
    *(uint8_t*)0x7fff001fef7d = t311;
    *(uint8_t*)0x7fff001fef7c = t312;
    *(uint8_t*)0x7fff001fef7b = t313;
    *(uint8_t*)0x7fff001fef7a = t314;
    *(uint8_t*)0x7fff001fef79 = t315;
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
    *(uint8_t*)0x7fff001fefbf = t316;
    *(uint8_t*)0x7fff001fefbe = t317;
    *(uint8_t*)0x7fff001fefbd = t318;
    *(uint8_t*)0x7fff001fefbc = t319;
    *(uint8_t*)0x7fff001fefbb = t320;
    *(uint8_t*)0x7fff001fefba = t321;
    *(uint8_t*)0x7fff001fefb9 = t322;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fc26a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811fc9a7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811fc9b8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18154c49d: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18154c4ac: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x6c;
    *(uint8_t*)0x7fff001fedb6 = 0xc1;
    *(uint8_t*)0x7fff001fedb5 = 0xb8;
    *(uint8_t*)0x7fff001fedb4 = 0x1c;
    *(uint8_t*)0x7fff001fedb3 = 0x69;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0xbc;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x18154c4b5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t323;
    *(uint8_t*)0x7fff001fedee = t324;
    *(uint8_t*)0x7fff001feded = t325;
    *(uint8_t*)0x7fff001fedec = t326;
    *(uint8_t*)0x7fff001fedeb = t327;
    *(uint8_t*)0x7fff001fedea = t328;
    *(uint8_t*)0x7fff001fede9 = t329;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18154c4fd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xded1d8941644c41;

    // 0x18154c500: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18154c511: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xded1d8941644c42;

    // 0x18154c51b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x18154c524: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t330;
    *(uint8_t*)0x7fff001fed6e = t331;
    *(uint8_t*)0x7fff001fed6d = t332;
    *(uint8_t*)0x7fff001fed6c = t333;
    *(uint8_t*)0x7fff001fed6b = t334;
    *(uint8_t*)0x7fff001fed6a = t335;
    *(uint8_t*)0x7fff001fed69 = t336;
    *(uint64_t*)0x7fff001fed68 = v2907;

    // 0x18154c538: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x718b1efbaecfcd2a;

    // 0x18154c53f: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2937;

    // 0x18154c54d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x718b1efbaecfcd29;

    // 0x18154c56e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v2995;

    // 0x18154c583: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t337;
    *(uint8_t*)0x7fff001fed66 = t338;
    *(uint8_t*)0x7fff001fed65 = t339;
    *(uint8_t*)0x7fff001fed64 = t340;
    *(uint8_t*)0x7fff001fed63 = t341;
    *(uint8_t*)0x7fff001fed62 = t342;
    *(uint8_t*)0x7fff001fed61 = t343;
    *(uint64_t*)0x7fff001fed60 = v3010;

    // 0x18154c592: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t344;
    *(uint8_t*)0x7fff001fed56 = t345;
    *(uint8_t*)0x7fff001fed55 = t346;
    *(uint8_t*)0x7fff001fed54 = t347;
    *(uint8_t*)0x7fff001fed53 = t348;
    *(uint8_t*)0x7fff001fed52 = t349;
    *(uint8_t*)0x7fff001fed51 = t350;
    *(uint64_t*)0x7fff001fed50 = v3023;

    // 0x18154c5a9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t351;
    *(uint8_t*)0x7fff001fed46 = t352;
    *(uint8_t*)0x7fff001fed45 = t353;
    *(uint8_t*)0x7fff001fed44 = t354;
    *(uint8_t*)0x7fff001fed43 = t355;
    *(uint8_t*)0x7fff001fed42 = t356;
    *(uint8_t*)0x7fff001fed41 = t357;
    *(uint64_t*)0x7fff001fed40 = v3038;

    // 0x18154c5b8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t358;
    *(uint8_t*)0x7fff001fed4e = t359;
    *(uint8_t*)0x7fff001fed4d = t360;
    *(uint8_t*)0x7fff001fed4c = t361;
    *(uint8_t*)0x7fff001fed4b = t362;
    *(uint8_t*)0x7fff001fed4a = t363;
    *(uint8_t*)0x7fff001fed49 = t364;
    *(uint64_t*)0x7fff001fed48 = v3051;

    // 0x18154c5c7: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t365;
    *(uint8_t*)0x7fff001fede6 = t366;
    *(uint8_t*)0x7fff001fede5 = t367;
    *(uint8_t*)0x7fff001fede4 = t368;
    *(uint8_t*)0x7fff001fede3 = t369;
    *(uint8_t*)0x7fff001fede2 = t370;
    *(uint8_t*)0x7fff001fede1 = t371;
    *(uint64_t*)0x7fff001fede0 = v3064;

    // 0x18154c5db: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3079;

    // 0x18154c5e7: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t372;
    *(uint8_t*)0x7fff001fed5e = t373;
    *(uint8_t*)0x7fff001fed5d = t374;
    *(uint8_t*)0x7fff001fed5c = t375;
    *(uint8_t*)0x7fff001fed5b = t376;
    *(uint8_t*)0x7fff001fed5a = t377;
    *(uint8_t*)0x7fff001fed59 = t378;
    *(uint64_t*)0x7fff001fed58 = v3092;

    // 0x18154c600: movups xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x18154c64b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3190;

    // 0x18154c673: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2985;

    // 0x18154c67a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3259;

    // 0x18154c69b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3291;

    // 0x18154c6a2: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t379;
    *(uint8_t*)0x7fff001fed76 = t380;
    *(uint8_t*)0x7fff001fed75 = t381;
    *(uint8_t*)0x7fff001fed74 = t382;
    *(uint8_t*)0x7fff001fed73 = t383;
    *(uint8_t*)0x7fff001fed72 = t384;
    *(uint8_t*)0x7fff001fed71 = t385;
    *(uint64_t*)0x7fff001fed70 = v3310;

    // 0x18154c6ba: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t386;
    *(uint8_t*)0x7fff001fed36 = t387;
    *(uint8_t*)0x7fff001fed35 = t388;
    *(uint8_t*)0x7fff001fed34 = t389;
    *(uint8_t*)0x7fff001fed33 = t390;
    *(uint8_t*)0x7fff001fed32 = t391;
    *(uint8_t*)0x7fff001fed31 = t392;
    *(uint64_t*)0x7fff001fed30 = v3330;

    // 0x18154c6cb: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc00e607abbe520e7;

    // 0x18154c6ce: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18154c6df: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc00e607abbe520e8;

    // 0x18154c716: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t393;
    *(uint8_t*)0x7fff001fed2e = t394;
    *(uint8_t*)0x7fff001fed2d = t395;
    *(uint8_t*)0x7fff001fed2c = t396;
    *(uint8_t*)0x7fff001fed2b = t397;
    *(uint8_t*)0x7fff001fed2a = t398;
    *(uint8_t*)0x7fff001fed29 = t399;
    *(uint64_t*)0x7fff001fed28 = v3407;

    // 0x18154c74b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t400;
    *(uint8_t*)0x7fff001fee1e = t401;
    *(uint8_t*)0x7fff001fee1d = t402;
    *(uint8_t*)0x7fff001fee1c = t403;
    *(uint8_t*)0x7fff001fee1b = t404;
    *(uint8_t*)0x7fff001fee1a = t405;
    *(uint8_t*)0x7fff001fee19 = t406;
    *(uint64_t*)0x7fff001fee18 = v3483;

    // 0x18154c83b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t407;
    *(uint8_t*)0x7fff001fedfe = t408;
    *(uint8_t*)0x7fff001fedfd = t409;
    *(uint8_t*)0x7fff001fedfc = t410;
    *(uint8_t*)0x7fff001fedfb = t411;
    *(uint8_t*)0x7fff001fedfa = t412;
    *(uint8_t*)0x7fff001fedf9 = t413;
    *(uint64_t*)0x7fff001fedf8 = v3760;

    // 0x18154c842: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xaf;
    *(uint8_t*)0x7fff001fed3e = 0x1d;
    *(uint8_t*)0x7fff001fed3d = 0x22;
    *(uint8_t*)0x7fff001fed3c = 0x48;
    *(uint8_t*)0x7fff001fed3b = 0x7c;
    *(uint8_t*)0x7fff001fed3a = 0xe9;
    *(uint8_t*)0x7fff001fed39 = 0xab;
    *(uint64_t*)0x7fff001fed38 = v3775;

    // 0x18154c895: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x90d0a7c6c64806ff;

    // 0x18154c8a5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3889;

    // 0x18154c917: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v4020;

    // 0x18154c95a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t421;
    *(uint8_t*)0x7fff001fed86 = t422;
    *(uint8_t*)0x7fff001fed85 = t423;
    *(uint8_t*)0x7fff001fed84 = t424;
    *(uint8_t*)0x7fff001fed83 = t425;
    *(uint8_t*)0x7fff001fed82 = t426;
    *(uint8_t*)0x7fff001fed81 = t427;
    *(uint64_t*)0x7fff001fed80 = v4100;

    // 0x18154c9a0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t432;
    *(uint8_t*)0x7fff001fed92 = t433;
    *(uint8_t*)0x7fff001fed91 = t434;
    *(uint64_t*)0x7fff001fed90 = v4178;

    // 0x18154c9b1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4204;

    // 0x18154ca07: mov qword ptr [rcx + r15], r8
    *(uint64_t*)0x7fff001fed10 = v4303;

    // 0x18154ca0b: and esi, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x18154ca0e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v4317;

    // 0x18154cb00: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4605;

    // 0x18154cb48: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fed17 = 0xac;
    *(uint8_t*)0x7fff001fed16 = 0xa0;
    *(uint8_t*)0x7fff001fed15 = 0xa8;
    *(uint8_t*)0x7fff001fed14 = 0xa5;
    *(uint8_t*)0x7fff001fed13 = 0xc6;
    *(uint8_t*)0x7fff001fed12 = 0xce;
    *(uint8_t*)0x7fff001fed11 = 0xcb;
    *(uint64_t*)0x7fff001fed10 = v4675;

    // 0x18154cb62: cmp r11, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x18154cb79: movzx eax, al
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x18154cb7c: and ecx, eax
    *(bytes<0>*)<sym> = t446;

    // 0x18154cb7e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t447;
    *(uint8_t*)0x7fff001fee1e = t448;
    *(uint8_t*)0x7fff001fee1d = t449;
    *(uint8_t*)0x7fff001fee1c = t450;
    *(uint8_t*)0x7fff001fee1b = t451;
    *(uint8_t*)0x7fff001fee1a = t452;
    *(uint8_t*)0x7fff001fee19 = t453;
    *(uint64_t*)0x7fff001fee18 = v4740;

    // 0x18154cbb1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t454;
    *(uint8_t*)0x7fff001fedf6 = t455;
    *(uint8_t*)0x7fff001fedf5 = t456;
    *(uint8_t*)0x7fff001fedf4 = t457;
    *(uint8_t*)0x7fff001fedf3 = t458;
    *(uint8_t*)0x7fff001fedf2 = t459;
    *(uint8_t*)0x7fff001fedf1 = t460;
    *(uint64_t*)0x7fff001fedf0 = v4809;

    // 0x18154cc9c: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5079;

    // 0x18154ccb7: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4899;

    // 0x18154cce7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x18154ccf1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3adf57751a56ab12;

    // 0x18154cd30: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x1;
    *(uint8_t*)0x7fff001fedfe = 0xd0;
    *(uint8_t*)0x7fff001fedfd = 0x39;
    *(uint8_t*)0x7fff001fedfc = 0xc9;
    *(uint8_t*)0x7fff001fedfb = 0xcf;
    *(uint8_t*)0x7fff001fedfa = 0xc9;
    *(uint8_t*)0x7fff001fedf9 = 0xac;
    *(uint64_t*)0x7fff001fedf8 = v5271;

    // 0x18154cd6b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
    *(uint64_t*)0x7fff001fee20 = v5363;

    // 0x18154cd7c: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xef;
    *(uint8_t*)0x7fff001fedde = 0xeb;
    *(uint8_t*)0x7fff001feddd = 0xa6;
    *(uint8_t*)0x7fff001feddc = 0xd6;
    *(uint8_t*)0x7fff001feddb = 0xfd;
    *(uint8_t*)0x7fff001fedda = 0xa3;
    *(uint8_t*)0x7fff001fedd9 = 0x91;
    *(uint64_t*)0x7fff001fedd8 = v4582;

    // 0x18154cd94: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x7c;
    *(uint8_t*)0x7fff001fed9e = 0xdc;
    *(uint8_t*)0x7fff001fed9d = 0xf;
    *(uint8_t*)0x7fff001fed9c = 0xcb;
    *(uint8_t*)0x7fff001fed9b = 0xd2;
    *(uint8_t*)0x7fff001fed9a = 0x1d;
    *(uint8_t*)0x7fff001fed99 = 0xab;
    *(uint64_t*)0x7fff001fed98 = v5414;

    // 0x18154cdd9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t468;
    *(uint8_t*)0x7fff001fedee = t469;
    *(uint8_t*)0x7fff001feded = t470;
    *(uint8_t*)0x7fff001fedec = t471;
    *(uint8_t*)0x7fff001fedeb = t472;
    *(uint8_t*)0x7fff001fedea = t473;
    *(uint8_t*)0x7fff001fede9 = t474;
    *(uint64_t*)0x7fff001fede8 = v5509;

    // 0x18154cefb: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5781;

    // 0x18154cfa2: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t475;
    *(uint8_t*)0x7fff001fee46 = t476;
    *(uint8_t*)0x7fff001fee45 = t477;
    *(uint8_t*)0x7fff001fee44 = t478;
    *(uint8_t*)0x7fff001fee43 = t479;
    *(uint8_t*)0x7fff001fee42 = t480;
    *(uint8_t*)0x7fff001fee41 = t481;
    *(uint64_t*)0x7fff001fee40 = v6103;

    // 0x18154cfa6: mov qword ptr [r13 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t482;
    *(uint8_t*)0x7fff001fee7e = t483;
    *(uint8_t*)0x7fff001fee7d = t484;
    *(uint8_t*)0x7fff001fee7c = t485;
    *(uint8_t*)0x7fff001fee7b = t486;
    *(uint8_t*)0x7fff001fee7a = t487;
    *(uint8_t*)0x7fff001fee79 = t488;
    *(uint64_t*)0x7fff001fee78 = v5619;

    // 0x18154cfaa: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t489;
    *(uint8_t*)0x7fff001feebe = t490;
    *(uint8_t*)0x7fff001feebd = t491;
    *(uint8_t*)0x7fff001feebc = t492;
    *(uint8_t*)0x7fff001feebb = t493;
    *(uint8_t*)0x7fff001feeba = t494;
    *(uint8_t*)0x7fff001feeb9 = t495;
    *(uint64_t*)0x7fff001feeb8 = v5739;

    // 0x18154cfae: mov qword ptr [r13 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t496;
    *(uint8_t*)0x7fff001feec6 = t497;
    *(uint8_t*)0x7fff001feec5 = t498;
    *(uint8_t*)0x7fff001feec4 = t499;
    *(uint8_t*)0x7fff001feec3 = t500;
    *(uint8_t*)0x7fff001feec2 = t501;
    *(uint8_t*)0x7fff001feec1 = t502;
    *(uint64_t*)0x7fff001feec0 = v5941;

    // 0x18154cfb5: mov qword ptr [r13 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v6048;

    // 0x18154cfbc: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = t507;
    *(uint8_t*)0x7fff001fef32 = t508;
    *(uint8_t*)0x7fff001fef31 = t509;
    *(uint64_t*)0x7fff001fef30 = v5818;

    // 0x18154d02a: movzx edi, dil
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x18154d072: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t512;
    *(uint8_t*)0x7fff001fef66 = t513;
    *(uint8_t*)0x7fff001fef65 = t514;
    *(uint8_t*)0x7fff001fef64 = t515;
    *(uint8_t*)0x7fff001fef63 = t516;
    *(uint8_t*)0x7fff001fef62 = t517;
    *(uint8_t*)0x7fff001fef61 = t518;
    *(uint64_t*)0x7fff001fef60 = v6353;

    // 0x18154d08b: mov qword ptr [r13 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t519;
    *(uint8_t*)0x7fff001fef7e = t520;
    *(uint8_t*)0x7fff001fef7d = t521;
    *(uint8_t*)0x7fff001fef7c = t522;
    *(uint8_t*)0x7fff001fef7b = t523;
    *(uint8_t*)0x7fff001fef7a = t524;
    *(uint8_t*)0x7fff001fef79 = t525;
    *(uint64_t*)0x7fff001fef78 = v6378;

    // 0x18154d0aa: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6422;

    // 0x18154d123: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t526;
    *(uint8_t*)0x7fff001fefde = t527;
    *(uint8_t*)0x7fff001fefdd = t528;
    *(uint8_t*)0x7fff001fefdc = t529;
    *(uint8_t*)0x7fff001fefdb = t530;
    *(uint8_t*)0x7fff001fefda = t531;
    *(uint8_t*)0x7fff001fefd9 = t532;
    *(uint64_t*)0x7fff001fefd8 = v6564;

    // 0x18154d163: mov qword ptr [r13 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v6621;

    // 0x18154d174: mov qword ptr [r13 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v6640;

    // 0x18154d182: mov qword ptr [r13 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v6653;

    // 0x1803d7135: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x1803d713a;

    // 0x1803d7142: call 0x180085216
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1803d7147;

    // 0x180085216: push r15
    *(uint8_t*)0x7fff001feff7 = t533;
    *(uint8_t*)0x7fff001feff6 = t534;
    *(uint8_t*)0x7fff001feff5 = t535;
    *(uint8_t*)0x7fff001feff4 = t536;
    *(uint8_t*)0x7fff001feff3 = t537;
    *(uint8_t*)0x7fff001feff2 = t538;
    *(uint8_t*)0x7fff001feff1 = t539;
    *(uint64_t*)0x7fff001feff0 = v6860;

    // 0x180085218: push r14
    *(uint8_t*)0x7fff001fefef = t540;
    *(uint8_t*)0x7fff001fefee = t541;
    *(uint8_t*)0x7fff001fefed = t542;
    *(uint8_t*)0x7fff001fefec = t543;
    *(uint8_t*)0x7fff001fefeb = t544;
    *(uint8_t*)0x7fff001fefea = t545;
    *(uint8_t*)0x7fff001fefe9 = t546;
    *(uint64_t*)0x7fff001fefe8 = v6864;

    // 0x18008521a: push rsi
    *(uint8_t*)0x7fff001fefe7 = t547;
    *(uint8_t*)0x7fff001fefe6 = t548;
    *(uint8_t*)0x7fff001fefe5 = t549;
    *(uint8_t*)0x7fff001fefe4 = t550;
    *(uint8_t*)0x7fff001fefe3 = t551;
    *(uint8_t*)0x7fff001fefe2 = t552;
    *(uint8_t*)0x7fff001fefe1 = t553;
    *(uint64_t*)0x7fff001fefe0 = v6880;

    // 0x18008521b: push rdi
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v6838;

    // 0x18008521c: push rbx
    *(uint8_t*)0x7fff001fefd7 = t561;
    *(uint8_t*)0x7fff001fefd6 = t562;
    *(uint8_t*)0x7fff001fefd5 = t563;
    *(uint8_t*)0x7fff001fefd4 = t564;
    *(uint8_t*)0x7fff001fefd3 = t565;
    *(uint8_t*)0x7fff001fefd2 = t566;
    *(uint8_t*)0x7fff001fefd1 = t567;
    *(uint64_t*)0x7fff001fefd0 = v6872;

    // 0x180085261: cmp rbx, qword ptr [rsi + 0x10]
    *(bytes<0>*)<sym> = v7055;

    // 0x180085315: mov qword ptr [rsp + 0x20], rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7055;

    // 0x180085326: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x8;
    *(uint8_t*)0x7fff001fef99 = 0x53;
    *(uint64_t*)0x7fff001fef98 = 0x180085329;

    // 0x16c2639fc1aa64ea: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t568;
    *(uint8_t*)0x26a5a5b2 = t568;

    // 0x16c2639fc1aa64ec: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t569;
    *(uint8_t*)0x26a5a5b2 = t569;

    // 0x16c2639fc1aa64ee: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t570;
    *(uint8_t*)0x26a5a5b2 = t570;

    // 0x16c2639fc1aa64f0: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t571;
    *(uint8_t*)0x26a5a5b2 = t571;

    // 0x16c2639fc1aa64f2: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t572;
    *(uint8_t*)0x26a5a5b2 = t572;

    // 0x16c2639fc1aa64f4: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t573;
    *(uint8_t*)0x26a5a5b2 = t573;

    // 0x16c2639fc1aa64f6: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t574;
    *(uint8_t*)0x26a5a5b2 = t574;

    // 0x16c2639fc1aa64f8: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t575;
    *(uint8_t*)0x26a5a5b2 = t575;

    // 0x16c2639fc1aa64fa: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t576;
    *(uint8_t*)0x26a5a5b2 = t576;

    // 0x16c2639fc1aa64fc: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t577;
    *(uint8_t*)0x26a5a5b2 = t577;

    // 0x16c2639fc1aa64fe: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t578;
    *(uint8_t*)0x26a5a5b2 = t578;

    // 0x16c2639fc1aa6500: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t579;
    *(uint8_t*)0x26a5a5b2 = t579;

    // 0x16c2639fc1aa6502: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t580;
    *(uint8_t*)0x26a5a5b2 = t580;

    // 0x16c2639fc1aa6504: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t581;
    *(uint8_t*)0x26a5a5b2 = t581;

    // 0x16c2639fc1aa6506: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t582;
    *(uint8_t*)0x26a5a5b2 = t582;

    // 0x16c2639fc1aa6508: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t583;
    *(uint8_t*)0x26a5a5b2 = t583;

    // 0x16c2639fc1aa650a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t584;
    *(uint8_t*)0x26a5a5b2 = t584;

    // 0x16c2639fc1aa650c: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t585;
    *(uint8_t*)0x26a5a5b2 = t585;

    // 0x16c2639fc1aa650e: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t586;
    *(uint8_t*)0x26a5a5b2 = t586;

    // 0x16c2639fc1aa6510: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t587;
    *(uint8_t*)0x26a5a5b2 = t587;

    // 0x16c2639fc1aa6512: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t588;
    *(uint8_t*)0x26a5a5b2 = t588;

    // 0x16c2639fc1aa6514: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t589;
    *(uint8_t*)0x26a5a5b2 = t589;

    // 0x16c2639fc1aa6516: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t590;
    *(uint8_t*)0x26a5a5b2 = t590;

    // 0x16c2639fc1aa6518: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t591;
    *(uint8_t*)0x26a5a5b2 = t591;

    // 0x16c2639fc1aa651a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t592;
    *(uint8_t*)0x26a5a5b2 = t592;

    // 0x16c2639fc1aa651c: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t593;
    *(uint8_t*)0x26a5a5b2 = t593;

    // 0x16c2639fc1aa651e: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t594;
    *(uint8_t*)0x26a5a5b2 = t594;

    // 0x16c2639fc1aa6520: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t595;
    *(uint8_t*)0x26a5a5b2 = t595;

    // 0x16c2639fc1aa6522: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t596;
    *(uint8_t*)0x26a5a5b2 = t596;

    // 0x16c2639fc1aa6524: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t597;
    *(uint8_t*)0x26a5a5b2 = t597;

    // 0x16c2639fc1aa6526: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t598;
    *(uint8_t*)0x26a5a5b2 = t598;

    // 0x16c2639fc1aa6528: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t599;
    *(uint8_t*)0x26a5a5b2 = t599;

    // 0x16c2639fc1aa652a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t600;
    *(uint8_t*)0x26a5a5b2 = t600;

    // 0x16c2639fc1aa652c: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t601;
    *(uint8_t*)0x26a5a5b2 = t601;

    // 0x16c2639fc1aa652e: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t602;
    *(uint8_t*)0x26a5a5b2 = t602;

    // 0x16c2639fc1aa6530: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t603;
    *(uint8_t*)0x26a5a5b2 = t603;

    // 0x16c2639fc1aa6532: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t604;
    *(uint8_t*)0x26a5a5b2 = t604;

    // 0x16c2639fc1aa6534: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t605;
    *(uint8_t*)0x26a5a5b2 = t605;

    // 0x16c2639fc1aa6536: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t606;
    *(uint8_t*)0x26a5a5b2 = t606;

    // 0x16c2639fc1aa6538: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t607;
    *(uint8_t*)0x26a5a5b2 = t607;

    // 0x16c2639fc1aa653a: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t608;
    *(uint8_t*)0x26a5a5b2 = t608;

    // 0x16c2639fc1aa653c: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t609;
    *(uint8_t*)0x26a5a5b2 = t609;

    // 0x16c2639fc1aa653e: add byte ptr [rax], al
    *(uint8_t*)0x26a5a5b2 = t610;
    *(uint8_t*)0x26a5a5b2 = t610;
```
