# Devirtualized pseudocode — chain driver_1403ac268

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac268` |
| seed | `0x193d8a5a06a2894` |
| insns_emulated | `3425` |
| expected_insns | `939` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc42d99ed9ea1708c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 919 |
| raw mem_writes | 5988 |
| stmts after lifting | 2205 |
| constant-only writes before fold | 1121 |
| constant-only writes after fold  | 1121 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.95 |

## Final register state (meta.final_regs)

```
   rax = 0xc42d99ed9ea15dda
   rcx = 0x5f7dc89fcd07a0a9
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc42d99ed9ea1708e
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2792)
    t2 = (v2807 - v2798)
    t3 = (v2845 + v2837)
    t4 = (v2798 + v2792)
    t5 = (v2964 + v2960)
    t6 = (v3304 ^ v3302)
    t7 = (v3306 * v3302)
    t8 = (v3317 >> 0x3c)
    t9 = (v3326 >> 0x20)
   t10 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t11 = (v3335 ^ v3313)
   t12 = (v3342 * v3302)
   t13 = (v3355 ^ v3353)
   t14 = (v3357 * v3353)
   t15 = (v3368 >> 0x3c)
   t16 = (v3377 >> 0x20)
   t17 = (v3379 >> (zext<64>(extract<7:0>(v3370)) & 0x3f))
   t18 = (v3386 ^ v3364)
   t19 = (v3393 * v3353)
   t20 = (v3400 ^ v3349)
   t21 = concat(extract<63:8>(v3349), ((v3450 == 1) ? 0x1 : 0x0))
   t22 = (v3460 ^ v3458)
   t23 = (v3473 * v3458)
   t24 = (v3484 >> 0x3c)
   t25 = (v3493 >> 0x20)
   t26 = (v3495 >> (zext<64>(extract<7:0>(v3486)) & 0x3f))
   t27 = (v3502 ^ v3480)
   t28 = (v3509 * v3458)
   t29 = (v3516 ^ v3440)
   t30 = concat(0x0, ((v3546 == 1) ? 0x1 : 0x0))
   t31 = (v3300 ^ v3554)
   t32 = (v3556 * v3554)
   t33 = (v3567 >> 0x3c)
   t34 = (v3576 >> 0x20)
   t35 = (v3578 >> (zext<64>(extract<7:0>(v3569)) & 0x3f))
   t36 = (v3585 ^ v3563)
   t37 = (v3592 * v3554)
   t38 = (v3599 ^ v3440)
   t39 = concat(extract<63:8>(v3569), ((v3618 == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, (((v3546 == 1) ? 0x1 : 0x0) & ((v3450 == 1) ? 0x1 : 0x0)))
   t41 = concat(0x0, ((((v3546 == 1) ? 0x1 : 0x0) & ((v3450 == 1) ? 0x1 : 0x0)) & ((v3618 == 1) ? 0x1 : 0x0)))
   t42 = zext<?>(v3682)
   t43 = (v3645 ^ v2057)
   t44 = (v3968 + v4028)
   t45 = (v4137 + v2792)
   t46 = (v4155 + v4119)
   t47 = (v4183 + v4175)
   t48 = (v4260 * v3300)
   t49 = zext<?>(v4268)
   t50 = zext<?>(v4271)
   t51 = zext<?>(v4281)
   t52 = zext<?>(v4284)
   t53 = (v4301 >> 0x19)
   t54 = zext<?>(v4310)
   t55 = zext<?>(v4313)
   t56 = concat(0x0, (((~(v4330) & ~(v4334)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4338)
   t58 = zext<?>(v4347)
   t59 = zext<?>(v4356)
   t60 = (v4348 << 0x19)
   t61 = (v4285 | v4364)
   t62 = (v4262 >> 0x32)
   t63 = zext<?>(v4394)
   t64 = concat(0x0, (((~(v4412) & ~(v4416)) == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((v4432 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4436)
   t67 = zext<?>(v4444)
   t68 = zext<?>(v4452)
   t69 = (v4461 & v4371)
   t70 = (v4453 << 0x32)
   t71 = (v4463 | v4470)
   t72 = (v4477 - v4495)
   t73 = (v4511 + v4503)
   t74 = (v4569 - v4560)
   t75 = (v4579 + v4571)
   t76 = (v4560 + v4595)
   t77 = (v4597 + v4591)
   t78 = (v4633 - v4626)
   t79 = (v4643 + v4635)
   t80 = (v4626 + v4595)
   t81 = (v4657 + v4653)
   t82 = (v4686 ^ v4684)
   t83 = (v4688 * v4684)
   t84 = (v4699 >> 0x3c)
   t85 = (v4708 >> 0x20)
   t86 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
   t87 = (v4717 ^ v4695)
   t88 = (v4735 ^ v4733)
   t89 = (v4737 * v4733)
   t90 = (v4748 >> 0x3c)
   t91 = (v4757 >> 0x20)
   t92 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
   t93 = (v4731 * v4684)
   t94 = (v4766 ^ v4744)
   t95 = (v4777 * v4733)
   t96 = (v4790 ^ v4788)
   t97 = (v4792 * v4788)
   t98 = (v4803 >> 0x3c)
   t99 = (v4812 >> 0x20)
  t100 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
  t101 = (v4821 ^ v4799)
  t102 = (v4828 * v4788)
  t103 = (v4835 ^ v4784)
  t104 = (v4846 ^ v4839)
  t105 = (v4857 ^ v4855)
  t106 = (v4859 * v4855)
  t107 = (v4870 >> 0x3c)
  t108 = (v4879 >> 0x20)
  t109 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
  t110 = (v4888 ^ v4866)
  t111 = (v4895 * v4855)
  t112 = (v4902 ^ v4784)
  t113 = (v4913 ^ v4906)
  t114 = (v4773 ^ v4784)
  t115 = (v4940 + v4922)
  t116 = (v4915 | v4848)
  t117 = concat(0x0, ((v4962 == 1) ? 0x1 : 0x0))
  t118 = (v4968 ^ v4966)
  t119 = (v4970 * v4966)
  t120 = (v4981 >> 0x3c)
  t121 = (v4990 >> 0x20)
  t122 = (v4992 >> (zext<64>(extract<7:0>(v4983)) & 0x3f))
  t123 = (v4999 ^ v4977)
  t124 = (v5006 * v4966)
  t125 = (v5013 ^ v4784)
  t126 = concat(0x0, ((v5032 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5038)
  t128 = (v5048 ^ v5046)
  t129 = (v5050 * v5046)
  t130 = (v5061 >> 0x3c)
  t131 = (v5070 >> 0x20)
  t132 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
  t133 = (v5079 ^ v5057)
  t134 = (v5095 ^ v5093)
  t135 = (v5097 * v5093)
  t136 = (v5108 >> 0x3c)
  t137 = (v5117 >> 0x20)
  t138 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
  t139 = (v5086 * v5046)
  t140 = (v5126 ^ v5104)
  t141 = (v5137 * v5093)
  t142 = (v5133 ^ v5144)
  t143 = (v5157 ^ v5155)
  t144 = (v5159 * v5155)
  t145 = (v5170 >> 0x3c)
  t146 = (v5179 >> 0x20)
  t147 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
  t148 = (v5195 ^ v5148)
  t149 = (v5188 ^ v5166)
  t150 = (v5204 * v5155)
  t151 = (v5211 ^ v5144)
  t152 = (v5222 ^ v5215)
  t153 = (v4942 * v5039)
  t154 = (v5248 - v5231)
  t155 = (v5224 | v5197)
  t156 = concat(extract<63:8>(v5275), ((v5280 == 1) ? 0x1 : 0x0))
  t157 = (v5286 ^ v5284)
  t158 = (v5288 * v5284)
  t159 = (v5299 >> 0x3c)
  t160 = (v5308 >> 0x20)
  t161 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t162 = concat(extract<63:8>(v5275), 0x0)
  t163 = (v5317 ^ v5295)
  t164 = (v5331 * v5284)
  t165 = (v5338 ^ v5144)
  t166 = concat(0x0, ((v5364 == 1) ? 0x1 : 0x0))
  t167 = (v3914 ^ v5370)
  t168 = (v5372 * v5370)
  t169 = (v5383 >> 0x3c)
  t170 = (v5403 >> 0x20)
  t171 = (v5405 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
  t172 = (v5412 ^ v5379)
  t173 = (v5430 * v5370)
  t174 = (v5437 ^ v5144)
  t175 = (v5467 - v5459)
  t176 = (v5477 + v5469)
  t177 = (v5581 - v5544)
  t178 = (v5563 - v5544)
  t179 = (v5626 ^ v5624)
  t180 = (v5628 * v5624)
  t181 = (v5639 >> 0x3c)
  t182 = (v5648 >> 0x20)
  t183 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
  t184 = (v5664 + v5616)
  t185 = (v5657 ^ v5635)
  t186 = (v5674 * v5624)
  t187 = (v5681 ^ v3440)
  t188 = (v5708 - v5544)
  t189 = (v5734 - v5700)
  t190 = (v5756 + v5748)
  t191 = (v5700 + v3823)
  t192 = (v5794 * v5796)
  t193 = (v5802 * v5798)
  t194 = (v5804 + v5796)
  t195 = (v5816 - v5796)
  t196 = (v5826 * v5798)
  t197 = (v5828 + v5818)
  t198 = concat(0xe81685f2f32f83, v4621)
  t199 = (0x19354 + (v6119 + v5786))
  t200 = (v6196 * v5039)
  t201 = (v6202 * v6198)
  t202 = (v6204 + v6189)
  t203 = (v6216 - v6189)
  t204 = (v6226 * v6198)
  t205 = (v6228 + v6218)
  t206 = (v6283 * v5039)
  t207 = (v6295 + v6297)
  t208 = (v6299 - v6291)
  t209 = (v6307 + v6315)
  t210 = (v6325 * v6297)
  t211 = (v6327 + v4028)
  t212 = (v6331 - v6291)
  t213 = (v6291 + v6415)
  t214 = (v6466 * v6470)
  t215 = (v6476 * v6472)
  t216 = (v6482 * v6472)
  t217 = (v6478 + v6470)
  t218 = (v6496 * v6470)
  t219 = (v6498 + v6484)
  t220 = (v6530 - v6470)
  t221 = (v6540 * v6542)
  t222 = (v6544 + v6532)
  t223 = (v6532 + v6542)
  t224 = concat(0x0, v4621)
  t225 = (v6679 * v6677)
  t226 = (v6766 * v6768)
  t227 = (v6780 * v6776)
  t228 = (v6782 + v6770)
  t229 = (v6794 * v6768)
  t230 = (v6776 * v6764)
  t231 = (v6800 + v6796)
  t232 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((v3618 == 1) ? 0x1 : 0x0) & ((v3546 == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, ((((v3618 == 1) ? 0x1 : 0x0) & ((v3546 == 1) ? 0x1 : 0x0)) & ((v3450 == 1) ? 0x1 : 0x0)))
  t235 = zext<?>(v6865)
  t236 = zext<?>(v6870)
  t237 = (v6986 * v6468)
  t238 = (v7000 - v6996)
  t239 = (v6996 + v6415)
  t240 = (v7126 - v7128)
  t241 = (v7152 - v7144)
  t242 = (v7162 + v7154)
  t243 = (v7186 - v7178)
  t244 = (v7202 - v7178)
  t245 = (v5685 - v7178)
  t246 = (v7248 + v7240)
  t247 = (v7178 + v3823)
  t248 = (v7286 + v7278)
  t249 = (v7315 * v6994)
  t250 = (v7321 * v6994)
  t251 = (v7327 + v7323)
  t252 = (v7349 + v7341)
  t253 = (v7371 + v7363)
  t254 = (v7393 + v7385)
  t255 = (v7415 + v7407)
  t256 = (v7317 + v3875)
  t257 = (v7477 + v7469)
  t258 = (v7479 + v6121)
  t259 = (v7663 * v7661)
  t260 = (v7669 >> 0x20)
  t261 = (v7678 >> 0x3c)
  t262 = (v7671 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
  t263 = (v7687 ^ v7665)
  t264 = (v7694 * v7661)
  t265 = (v7701 ^ v7657)
  t266 = (v7725 * v7705)
  t267 = (v7731 ^ v7657)
  t268 = (v7733 ^ v7727)
  t269 = (v7705 * v7659)
  t270 = (v7751 - v7747)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2054)
  t286 = extract<55:48>(v2054)
  t287 = extract<47:40>(v2054)
  t288 = extract<39:32>(v2054)
  t289 = extract<31:24>(v2054)
  t290 = extract<23:16>(v2054)
  t291 = extract<15:8>(v2054)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2051)
  t307 = extract<55:48>(v2051)
  t308 = extract<47:40>(v2051)
  t309 = extract<39:32>(v2051)
  t310 = extract<31:24>(v2051)
  t311 = extract<23:16>(v2051)
  t312 = extract<15:8>(v2051)
  t313 = extract<63:56>(v2053)
  t314 = extract<55:48>(v2053)
  t315 = extract<47:40>(v2053)
  t316 = extract<39:32>(v2053)
  t317 = extract<31:24>(v2053)
  t318 = extract<23:16>(v2053)
  t319 = extract<15:8>(v2053)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v2403)
  t335 = extract<55:48>(v2403)
  t336 = extract<47:40>(v2403)
  t337 = extract<39:32>(v2403)
  t338 = extract<31:24>(v2403)
  t339 = extract<23:16>(v2403)
  t340 = extract<15:8>(v2403)
  t341 = extract<63:56>(v2059)
  t342 = extract<55:48>(v2059)
  t343 = extract<47:40>(v2059)
  t344 = extract<39:32>(v2059)
  t345 = extract<31:24>(v2059)
  t346 = extract<23:16>(v2059)
  t347 = extract<15:8>(v2059)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = extract<63:56>(v2807)
  t356 = extract<55:48>(v2807)
  t357 = extract<47:40>(v2807)
  t358 = extract<39:32>(v2807)
  t359 = extract<31:24>(v2807)
  t360 = extract<23:16>(v2807)
  t361 = extract<15:8>(v2807)
  t362 = extract<63:56>(v2792)
  t363 = extract<55:48>(v2792)
  t364 = extract<47:40>(v2792)
  t365 = extract<39:32>(v2792)
  t366 = extract<31:24>(v2792)
  t367 = extract<23:16>(v2792)
  t368 = extract<15:8>(v2792)
  t369 = (v3433 - v3442)
  t370 = ((v3450 == 1) ? 0x1 : 0x0)
  t371 = extract<63:56>(v3300)
  t372 = extract<55:48>(v3300)
  t373 = extract<47:40>(v3300)
  t374 = extract<39:32>(v3300)
  t375 = extract<31:24>(v3300)
  t376 = extract<23:16>(v3300)
  t377 = extract<15:8>(v3300)
  t378 = extract<63:56>(v3440)
  t379 = extract<55:48>(v3440)
  t380 = extract<47:40>(v3440)
  t381 = extract<39:32>(v3440)
  t382 = extract<31:24>(v3440)
  t383 = extract<23:16>(v3440)
  t384 = extract<15:8>(v3440)
  t385 = (v3520 - v3538)
  t386 = ((v3546 == 1) ? 0x1 : 0x0)
  t387 = (v3603 - v3610)
  t388 = ((v3618 == 1) ? 0x1 : 0x0)
  t389 = ((((v3546 == 1) ? 0x1 : 0x0) & ((v3450 == 1) ? 0x1 : 0x0)) & ((v3618 == 1) ? 0x1 : 0x0))
  t390 = zext<?>(v3681)
  t391 = extract<63:56>(v3790)
  t392 = extract<55:48>(v3790)
  t393 = extract<47:40>(v3790)
  t394 = extract<39:32>(v3790)
  t395 = extract<31:24>(v3790)
  t396 = extract<23:16>(v3790)
  t397 = extract<15:8>(v3790)
  t398 = extract<63:56>(v3836)
  t399 = extract<55:48>(v3836)
  t400 = extract<47:40>(v3836)
  t401 = extract<39:32>(v3836)
  t402 = extract<31:24>(v3836)
  t403 = extract<23:16>(v3836)
  t404 = extract<15:8>(v3836)
  t405 = extract<63:56>(v3849)
  t406 = extract<55:48>(v3849)
  t407 = extract<47:40>(v3849)
  t408 = extract<39:32>(v3849)
  t409 = extract<31:24>(v3849)
  t410 = extract<23:16>(v3849)
  t411 = extract<15:8>(v3849)
  t412 = extract<63:56>(v3862)
  t413 = extract<55:48>(v3862)
  t414 = extract<47:40>(v3862)
  t415 = extract<39:32>(v3862)
  t416 = extract<31:24>(v3862)
  t417 = extract<23:16>(v3862)
  t418 = extract<15:8>(v3862)
  t419 = extract<63:56>(v3901)
  t420 = extract<55:48>(v3901)
  t421 = extract<47:40>(v3901)
  t422 = extract<39:32>(v3901)
  t423 = extract<31:24>(v3901)
  t424 = extract<23:16>(v3901)
  t425 = extract<15:8>(v3901)
  t426 = extract<63:56>(v4047)
  t427 = extract<55:48>(v4047)
  t428 = extract<47:40>(v4047)
  t429 = extract<39:32>(v4047)
  t430 = extract<31:24>(v4047)
  t431 = extract<23:16>(v4047)
  t432 = extract<15:8>(v4047)
  t433 = extract<31:0>(v4262)
  t434 = (v4268 & 0x1ffffff)
  t435 = extract<31:0>((v3972 + v4262))
  t436 = (v4281 & 0x1ffffff)
  t437 = extract<31:0>(v4303)
  t438 = (v4310 & 0x1ffffff)
  t439 = (v4271 - v4284)
  t440 = (0x300000 + extract<31:0>(v4336))
  t441 = (extract<31:0>(v4303) + v4338)
  t442 = (0x1ffffff & v4347)
  t443 = extract<31:0>(v4387)
  t444 = (v4313 - v4356)
  t445 = (v4338 & 0x1ffffff)
  t446 = (extract<31:0>(v4434) & extract<31:0>(v4336))
  t447 = (v4436 | extract<31:0>(v4418))
  t448 = (v4444 + v4394)
  t449 = extract<63:56>(v4477)
  t450 = extract<55:48>(v4477)
  t451 = extract<47:40>(v4477)
  t452 = extract<39:32>(v4477)
  t453 = extract<31:24>(v4477)
  t454 = extract<23:16>(v4477)
  t455 = extract<15:8>(v4477)
  t456 = extract<31:24>(v4615)
  t457 = extract<23:16>(v4615)
  t458 = extract<15:8>(v4615)
  t459 = extract<31:0>(v4615)
  t460 = extract<63:56>(v4665)
  t461 = extract<55:48>(v4665)
  t462 = extract<47:40>(v4665)
  t463 = extract<39:32>(v4665)
  t464 = extract<31:24>(v4665)
  t465 = extract<23:16>(v4665)
  t466 = extract<15:8>(v4665)
  t467 = extract<63:56>(v4922)
  t468 = extract<55:48>(v4922)
  t469 = extract<47:40>(v4922)
  t470 = extract<39:32>(v4922)
  t471 = extract<31:24>(v4922)
  t472 = extract<23:16>(v4922)
  t473 = extract<15:8>(v4922)
  t474 = (v5017 - v5024)
  t475 = (extract<31:0>(v5036) & extract<31:0>(v4964))
  t476 = (v5342 - v5349)
  t477 = extract<63:56>(v5441)
  t478 = extract<55:48>(v5441)
  t479 = extract<47:40>(v5441)
  t480 = extract<39:32>(v5441)
  t481 = extract<31:24>(v5441)
  t482 = extract<23:16>(v5441)
  t483 = extract<15:8>(v5441)
  t484 = extract<63:56>(v6121)
  t485 = extract<55:48>(v6121)
  t486 = extract<47:40>(v6121)
  t487 = extract<39:32>(v6121)
  t488 = extract<31:24>(v6121)
  t489 = extract<23:16>(v6121)
  t490 = extract<15:8>(v6121)
  t491 = extract<63:56>(v5887)
  t492 = extract<55:48>(v5887)
  t493 = extract<47:40>(v5887)
  t494 = extract<39:32>(v5887)
  t495 = extract<31:24>(v5887)
  t496 = extract<23:16>(v5887)
  t497 = extract<15:8>(v5887)
  t498 = extract<63:56>(v6244)
  t499 = extract<55:48>(v6244)
  t500 = extract<47:40>(v6244)
  t501 = extract<39:32>(v6244)
  t502 = extract<31:24>(v6244)
  t503 = extract<23:16>(v6244)
  t504 = extract<15:8>(v6244)
  t505 = extract<63:56>(v6447)
  t506 = extract<55:48>(v6447)
  t507 = extract<47:40>(v6447)
  t508 = extract<39:32>(v6447)
  t509 = extract<31:24>(v6447)
  t510 = extract<23:16>(v6447)
  t511 = extract<15:8>(v6447)
  t512 = extract<63:56>(v6652)
  t513 = extract<55:48>(v6652)
  t514 = extract<47:40>(v6652)
  t515 = extract<39:32>(v6652)
  t516 = extract<31:24>(v6652)
  t517 = extract<23:16>(v6652)
  t518 = extract<15:8>(v6652)
  t519 = extract<63:56>(v6816)
  t520 = extract<55:48>(v6816)
  t521 = extract<47:40>(v6816)
  t522 = extract<39:32>(v6816)
  t523 = extract<31:24>(v6816)
  t524 = extract<23:16>(v6816)
  t525 = extract<15:8>(v6816)
  t526 = ((((v3618 == 1) ? 0x1 : 0x0) & ((v3546 == 1) ? 0x1 : 0x0)) & ((v3450 == 1) ? 0x1 : 0x0))
  t527 = zext<?>(v6864)
  t528 = (0xbfbcc5d5 | v6865)
  t529 = extract<63:56>(v7022)
  t530 = extract<55:48>(v7022)
  t531 = extract<47:40>(v7022)
  t532 = extract<39:32>(v7022)
  t533 = extract<31:24>(v7022)
  t534 = extract<23:16>(v7022)
  t535 = extract<15:8>(v7022)
  t536 = extract<63:56>(v7296)
  t537 = extract<55:48>(v7296)
  t538 = extract<47:40>(v7296)
  t539 = extract<39:32>(v7296)
  t540 = extract<31:24>(v7296)
  t541 = extract<23:16>(v7296)
  t542 = extract<15:8>(v7296)
  t543 = extract<63:56>(v7533)
  t544 = extract<55:48>(v7533)
  t545 = extract<47:40>(v7533)
  t546 = extract<39:32>(v7533)
  t547 = extract<31:24>(v7533)
  t548 = extract<23:16>(v7533)
  t549 = extract<15:8>(v7533)
  t550 = extract<63:56>(v7541)
  t551 = extract<55:48>(v7541)
  t552 = extract<47:40>(v7541)
  t553 = extract<39:32>(v7541)
  t554 = extract<31:24>(v7541)
  t555 = extract<23:16>(v7541)
  t556 = extract<15:8>(v7541)
  t557 = extract<63:56>(v7573)
  t558 = extract<55:48>(v7573)
  t559 = extract<47:40>(v7573)
  t560 = extract<39:32>(v7573)
  t561 = extract<31:24>(v7573)
  t562 = extract<23:16>(v7573)
  t563 = extract<15:8>(v7573)
  t564 = extract<63:56>(v7571)
  t565 = extract<55:48>(v7571)
  t566 = extract<47:40>(v7571)
  t567 = extract<39:32>(v7571)
  t568 = extract<31:24>(v7571)
  t569 = extract<23:16>(v7571)
  t570 = extract<15:8>(v7571)
  t571 = extract<63:56>(v7527)
  t572 = extract<55:48>(v7527)
  t573 = extract<47:40>(v7527)
  t574 = extract<39:32>(v7527)
  t575 = extract<31:24>(v7527)
  t576 = extract<23:16>(v7527)
  t577 = extract<15:8>(v7527)
  t578 = extract<7:0>(v7753)
  t579 = (0x2 * extract<7:0>(v7753))
  t580 = (0x3 * extract<7:0>(v7753))
  t581 = (0x4 * extract<7:0>(v7753))
  t582 = (0x5 * extract<7:0>(v7753))
  t583 = (0x6 * extract<7:0>(v7753))
  t584 = (0x7 * extract<7:0>(v7753))
  t585 = (0x8 * extract<7:0>(v7753))
  t586 = (0x9 * extract<7:0>(v7753))
  t587 = (0xa * extract<7:0>(v7753))
  t588 = (0xb * extract<7:0>(v7753))
  t589 = (0xc * extract<7:0>(v7753))
  t590 = (0xd * extract<7:0>(v7753))
  t591 = (0xe * extract<7:0>(v7753))
  t592 = (0xf * extract<7:0>(v7753))
  t593 = (0x10 * extract<7:0>(v7753))
  t594 = (0x11 * extract<7:0>(v7753))
  t595 = (0x12 * extract<7:0>(v7753))
  t596 = (0x13 * extract<7:0>(v7753))
  t597 = (0x14 * extract<7:0>(v7753))
  t598 = (0x15 * extract<7:0>(v7753))
  t599 = (0x16 * extract<7:0>(v7753))
  t600 = (0x17 * extract<7:0>(v7753))
  t601 = (0x18 * extract<7:0>(v7753))
  t602 = (0x19 * extract<7:0>(v7753))
  t603 = (0x1a * extract<7:0>(v7753))
  t604 = (0x1b * extract<7:0>(v7753))
  t605 = (0x1c * extract<7:0>(v7753))
  t606 = (0x1d * extract<7:0>(v7753))
  t607 = (0x1e * extract<7:0>(v7753))
  t608 = (0x1f * extract<7:0>(v7753))
  t609 = (0x20 * extract<7:0>(v7753))
  t610 = (0x21 * extract<7:0>(v7753))
  t611 = (0x22 * extract<7:0>(v7753))
  t612 = (0x23 * extract<7:0>(v7753))
  t613 = (0x24 * extract<7:0>(v7753))
  t614 = (0x25 * extract<7:0>(v7753))
  t615 = (0x26 * extract<7:0>(v7753))
  t616 = (0x27 * extract<7:0>(v7753))
  t617 = (0x28 * extract<7:0>(v7753))
  t618 = (0x29 * extract<7:0>(v7753))
  t619 = (0x2a * extract<7:0>(v7753))
  t620 = (0x2b * extract<7:0>(v7753))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d9bc2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ad6a43: mov rbp, rsp
    rbp = v2770;

    // 0x140ad6a4d: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140ad6a55: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140ad6a71: sub rcx, rdi
    rcx = t1;

    // 0x140ad6a7c: sub rcx, r13
    rcx = t2;

    // 0x140ad6a89: add rax, rcx
    rax = t3;

    // 0x140ad6ab6: mov r8, rsi
    r8 = v2893;

    // 0x140ad6ad4: mov rcx, rsi
    rcx = v2925;

    // 0x140ad6ad7: or rcx, rdx
    rcx = v2938;

    // 0x140ad6ade: mov rbx, rdx
    rbx = v2872;

    // 0x140ad6ae1: imul rax, rcx
    rax = v2847;

    // 0x140ad6ae5: add r13, rdi
    r13 = t4;

    // 0x140ad6ae8: add r13, rax
    r13 = t5;

    // 0x140ad6af5: mov rsi, r9
    rsi = v2874;

    // 0x140ad6aff: mov rcx, rsi
    rcx = v2991;

    // 0x140ad6b06: mov rax, rsi
    rax = v2991;

    // 0x140ad6b1d: mov rdi, r9
    rdi = v2874;

    // 0x140ad6b27: mov rcx, rdi
    rcx = v3038;

    // 0x140ad6b2e: mov r10, rdi
    r10 = v3038;

    // 0x140ad6b50: mov rsi, r9
    rsi = v2874;

    // 0x140ad6b5e: mov rcx, rsi
    rcx = v3111;

    // 0x140ad6b65: mov rdi, rsi
    rdi = v3111;

    // 0x140ad6ba4: mov rsi, r9
    rsi = v2874;

    // 0x140ad6bae: mov rcx, rsi
    rcx = v3205;

    // 0x140ad6bb5: mov rdi, rsi
    rdi = v3205;

    // 0x140ad6bd6: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140ad6bed: mov rdi, rdx
    rdi = v3296;

    // 0x140ad6bf0: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140ad6c02: mov rdx, r15
    rdx = v3300;

    // 0x140ad6c05: xor rdx, rax
    rdx = t6;

    // 0x140ad6c08: imul rdx, rax
    rdx = t7;

    // 0x140ad6c0c: mov rcx, rdx
    rcx = v3313;

    // 0x140ad6c0f: shr rcx, 0x3c
    rcx = t8;

    // 0x140ad6c13: mov r14, rdx
    r14 = v3313;

    // 0x140ad6c16: shr r14, 0x20
    r14 = t9;

    // 0x140ad6c1a: shr r14, cl
    r14 = t10;

    // 0x140ad6c1d: xor r14, rdx
    r14 = t11;

    // 0x140ad6c20: imul r14, rax
    r14 = t12;

    // 0x140ad6c2e: mov rdx, r15
    rdx = v3300;

    // 0x140ad6c31: xor rdx, rax
    rdx = t13;

    // 0x140ad6c34: imul rdx, rax
    rdx = t14;

    // 0x140ad6c38: mov rcx, rdx
    rcx = v3364;

    // 0x140ad6c3b: shr rcx, 0x3c
    rcx = t15;

    // 0x140ad6c3f: mov rsi, rdx
    rsi = v3364;

    // 0x140ad6c42: shr rsi, 0x20
    rsi = t16;

    // 0x140ad6c46: shr rsi, cl
    rsi = t17;

    // 0x140ad6c49: xor rsi, rdx
    rsi = t18;

    // 0x140ad6c4c: imul rsi, rax
    rsi = t19;

    // 0x140ad6c57: mov r8, rbx
    r8 = v2958;

    // 0x140ad6c60: xor rsi, r14
    rsi = t20;

    // 0x140ad6c63: mov rbx, r14
    rbx = v3349;

    // 0x140ad6c73: sete r14b
    r14 = t21;

    // 0x140ad6c85: mov rdx, r15
    rdx = v3300;

    // 0x140ad6c8c: xor rdx, rax
    rdx = t22;

    // 0x140ad6c8f: imul rdx, rax
    rdx = t23;

    // 0x140ad6c93: mov rcx, rdx
    rcx = v3480;

    // 0x140ad6c96: shr rcx, 0x3c
    rcx = t24;

    // 0x140ad6c9a: mov rsi, rdx
    rsi = v3480;

    // 0x140ad6c9d: shr rsi, 0x20
    rsi = t25;

    // 0x140ad6ca1: shr rsi, cl
    rsi = t26;

    // 0x140ad6ca4: xor rsi, rdx
    rsi = t27;

    // 0x140ad6ca7: imul rsi, rax
    rsi = t28;

    // 0x140ad6cab: xor rsi, rbx
    rsi = t29;

    // 0x140ad6cc2: sete dil
    rdi = t30;

    // 0x140ad6cd4: xor r15, rax
    r15 = t31;

    // 0x140ad6cd7: imul r15, rax
    r15 = t32;

    // 0x140ad6cdb: mov rcx, r15
    rcx = v3563;

    // 0x140ad6cde: shr rcx, 0x3c
    rcx = t33;

    // 0x140ad6ce2: mov rsi, r15
    rsi = v3563;

    // 0x140ad6ce5: shr rsi, 0x20
    rsi = t34;

    // 0x140ad6ce9: shr rsi, cl
    rsi = t35;

    // 0x140ad6cec: xor rsi, r15
    rsi = t36;

    // 0x140ad6cef: imul rsi, rax
    rsi = t37;

    // 0x140ad6cf3: xor rsi, rbx
    rsi = t38;

    // 0x140ad6d03: sete cl
    rcx = t39;

    // 0x140ad6d23: mov rsi, rdx
    rsi = v3637;

    // 0x140ad6d31: or rdx, qword ptr [rbp - 0x38]
    rdx = v2925;

    // 0x140ad6d35: and dil, r14b
    rdi = t40;

    // 0x140ad6d38: and dil, cl
    rdi = t41;

    // 0x140ad6d3b: movzx ecx, dil
    rcx = t42;

    // 0x140ad6d49: mov rdi, r8
    rdi = v3422;

    // 0x140ad6d5e: or rcx, rax
    rcx = v3716;

    // 0x140ad6d65: or rdx, qword ptr [rbp - 0x58]
    rdx = v3660;

    // 0x140ad6d70: mov rax, rcx
    rax = v3729;

    // 0x140ad6d73: or rax, rdx
    rax = v3747;

    // 0x140ad6d80: imul rcx, rax
    rcx = v3774;

    // 0x140ad6d91: xor rsi, qword ptr [r12 + 0x120]
    rsi = t43;

    // 0x140ad6db0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ad6dbb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ad6dc7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ad6dd3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140ad6ddf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140ad6deb: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ad6df7: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140ad6e06: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x140ad6e4a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140ad6e5c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2874;

    // 0x140ad6e75: mov rdx, r10
    rdx = v3274;

    // 0x140ad6e96: add rcx, rax
    rcx = t44;

    // 0x140ad6ebf: mov rdx, rcx
    rdx = v4092;

    // 0x140ad6ef1: add rcx, qword ptr [rbp - 0x10]
    rcx = t45;

    // 0x140ad6ef5: add rcx, r10
    rcx = t46;

    // 0x140ad6efc: sub rcx, rdx
    rcx = v4163;

    // 0x140ad6f09: add rsi, rcx
    rsi = t47;

    // 0x140ad6f0c: sub rax, rdx
    rax = v4127;

    // 0x140ad6f13: add r8, rdx
    r8 = v4201;

    // 0x140ad6f16: mov r15, qword ptr [rbp - 0x30]
    r15 = v2893;

    // 0x140ad6f1e: sub rax, rsi
    rax = v4193;

    // 0x140ad6f21: add r8, rsi
    r8 = v4209;

    // 0x140ad6f28: add r8, rax
    r8 = v4231;

    // 0x140ad6f42: imul rax, qword ptr [rbp - 0x50]
    rax = t48;

    // 0x140ad6f4c: mov edx, eax
    rdx = t49;

    // 0x140ad6f4e: and edx, ecx
    rdx = t50;

    // 0x140ad6f50: mov r13, rbx
    r13 = v3972;

    // 0x140ad6f53: lea edi, [rbx + rax]
    rdi = t51;

    // 0x140ad6f56: and edi, ecx
    rdi = t52;

    // 0x140ad6f58: mov rsi, rbx
    rsi = v3972;

    // 0x140ad6f5f: mov r11, rax
    r11 = v4262;

    // 0x140ad6f62: shr r11, 0x19
    r11 = t53;

    // 0x140ad6f66: mov r9d, r11d
    r9 = t54;

    // 0x140ad6f69: and r9d, ecx
    r9 = t55;

    // 0x140ad6f70: seta bl
    rbx = t56;

    // 0x140ad6f73: add esi, ebx
    rsi = t57;

    // 0x140ad6f75: add r11d, esi
    r11 = t58;

    // 0x140ad6f78: and ecx, r11d
    rcx = t59;

    // 0x140ad6f7b: shl r11, 0x19
    r11 = t60;

    // 0x140ad6f7f: or rdi, r11
    rdi = t61;

    // 0x140ad6f82: mov rdx, r13
    rdx = v4279;

    // 0x140ad6f89: shr rax, 0x32
    rax = t62;

    // 0x140ad6f8d: add eax, edx
    rax = t63;

    // 0x140ad6f94: seta dl
    rdx = t64;

    // 0x140ad6f9f: sete cl
    rcx = t65;

    // 0x140ad6fa2: and ecx, ebx
    rcx = t66;

    // 0x140ad6fa4: or ecx, edx
    rcx = t67;

    // 0x140ad6fa6: add ecx, eax
    rcx = t68;

    // 0x140ad6fb2: and rax, rdi
    rax = t69;

    // 0x140ad6fb5: shl rcx, 0x32
    rcx = t70;

    // 0x140ad6fb9: or rax, rcx
    rax = t71;

    // 0x140ad6fc7: sub rax, r10
    rax = t72;

    // 0x140ad6fd4: add rcx, rax
    rcx = t73;

    // 0x140ad6fe8: add rax, rcx
    rax = v4523;

    // 0x140ad7003: mov r10, qword ptr [rbp - 0x68]
    r10 = v2794;

    // 0x140ad700a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2807;

    // 0x140ad700e: mov rcx, rdi
    rcx = v4567;

    // 0x140ad7011: sub rcx, rax
    rcx = t74;

    // 0x140ad701e: add rdx, rcx
    rdx = t75;

    // 0x140ad7021: mov r8, qword ptr [rbp - 0x18]
    r8 = v2940;

    // 0x140ad7025: imul rdx, r8
    rdx = v4581;

    // 0x140ad7029: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2792;

    // 0x140ad702d: add rax, rsi
    rax = t76;

    // 0x140ad7030: add rax, rdx
    rax = t77;

    // 0x140ad703d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3862;

    // 0x140ad7054: mov rdx, rdi
    rdx = v4567;

    // 0x140ad7057: sub rdx, rcx
    rdx = t78;

    // 0x140ad7064: add rax, rdx
    rax = t79;

    // 0x140ad7067: imul rax, r8
    rax = v4645;

    // 0x140ad706b: add rcx, rsi
    rcx = t80;

    // 0x140ad706e: add rcx, rax
    rcx = t81;

    // 0x140ad7082: mov rdx, r14
    rdx = v3914;

    // 0x140ad7085: xor rdx, rax
    rdx = t82;

    // 0x140ad7088: imul rdx, rax
    rdx = t83;

    // 0x140ad708c: mov rcx, rdx
    rcx = v4695;

    // 0x140ad708f: shr rcx, 0x3c
    rcx = t84;

    // 0x140ad7093: mov rsi, rdx
    rsi = v4695;

    // 0x140ad7096: shr rsi, 0x20
    rsi = t85;

    // 0x140ad709a: shr rsi, cl
    rsi = t86;

    // 0x140ad709d: xor rsi, rdx
    rsi = t87;

    // 0x140ad70a0: mov r8, rsi
    r8 = v4724;

    // 0x140ad70ad: mov rsi, r14
    rsi = v3914;

    // 0x140ad70b0: xor rsi, rdx
    rsi = t88;

    // 0x140ad70b3: imul rsi, rdx
    rsi = t89;

    // 0x140ad70b7: mov rcx, rsi
    rcx = v4744;

    // 0x140ad70ba: shr rcx, 0x3c
    rcx = t90;

    // 0x140ad70be: mov r9, rsi
    r9 = v4744;

    // 0x140ad70c1: shr r9, 0x20
    r9 = t91;

    // 0x140ad70c5: shr r9, cl
    r9 = t92;

    // 0x140ad70c8: imul r8, rax
    r8 = t93;

    // 0x140ad70cc: xor r9, rsi
    r9 = t94;

    // 0x140ad70cf: imul r9, rdx
    r9 = t95;

    // 0x140ad70dd: mov rdx, r14
    rdx = v3914;

    // 0x140ad70e0: xor rdx, rax
    rdx = t96;

    // 0x140ad70e3: imul rdx, rax
    rdx = t97;

    // 0x140ad70e7: mov rcx, rdx
    rcx = v4799;

    // 0x140ad70ea: shr rcx, 0x3c
    rcx = t98;

    // 0x140ad70ee: mov rsi, rdx
    rsi = v4799;

    // 0x140ad70f1: shr rsi, 0x20
    rsi = t99;

    // 0x140ad70f5: shr rsi, cl
    rsi = t100;

    // 0x140ad70f8: xor rsi, rdx
    rsi = t101;

    // 0x140ad70fb: imul rsi, rax
    rsi = t102;

    // 0x140ad70ff: xor rsi, r9
    rsi = t103;

    // 0x140ad710c: xor rdx, rsi
    rdx = t104;

    // 0x140ad7119: mov rsi, r14
    rsi = v3914;

    // 0x140ad711c: xor rsi, rax
    rsi = t105;

    // 0x140ad711f: imul rsi, rax
    rsi = t106;

    // 0x140ad7123: mov rcx, rsi
    rcx = v4866;

    // 0x140ad7126: shr rcx, 0x3c
    rcx = t107;

    // 0x140ad712a: mov rdi, rsi
    rdi = v4866;

    // 0x140ad712d: shr rdi, 0x20
    rdi = t108;

    // 0x140ad7131: shr rdi, cl
    rdi = t109;

    // 0x140ad7134: xor rdi, rsi
    rdi = t110;

    // 0x140ad7137: imul rdi, rax
    rdi = t111;

    // 0x140ad713b: xor rdi, r9
    rdi = t112;

    // 0x140ad7148: xor rcx, rdi
    rcx = t113;

    // 0x140ad714b: xor r8, r9
    r8 = t114;

    // 0x140ad715f: add rdi, r8
    rdi = t115;

    // 0x140ad7164: or rcx, rdx
    rcx = t116;

    // 0x140ad7167: sete al
    rax = t117;

    // 0x140ad7174: mov rsi, r14
    rsi = v3914;

    // 0x140ad7177: xor rsi, rdx
    rsi = t118;

    // 0x140ad717a: imul rsi, rdx
    rsi = t119;

    // 0x140ad717e: mov rcx, rsi
    rcx = v4977;

    // 0x140ad7181: shr rcx, 0x3c
    rcx = t120;

    // 0x140ad7185: mov r8, rsi
    r8 = v4977;

    // 0x140ad7188: shr r8, 0x20
    r8 = t121;

    // 0x140ad718c: shr r8, cl
    r8 = t122;

    // 0x140ad718f: xor r8, rsi
    r8 = t123;

    // 0x140ad7192: imul r8, rdx
    r8 = t124;

    // 0x140ad7196: xor r8, r9
    r8 = t125;

    // 0x140ad71ac: sete r15b
    r15 = t126;

    // 0x140ad71b0: and r15d, eax
    r15 = t127;

    // 0x140ad71bd: mov rsi, r14
    rsi = v3914;

    // 0x140ad71c0: xor rsi, rdx
    rsi = t128;

    // 0x140ad71c3: imul rsi, rdx
    rsi = t129;

    // 0x140ad71c7: mov rcx, rsi
    rcx = v5057;

    // 0x140ad71ca: shr rcx, 0x3c
    rcx = t130;

    // 0x140ad71ce: mov rax, rsi
    rax = v5057;

    // 0x140ad71d1: shr rax, 0x20
    rax = t131;

    // 0x140ad71d5: shr rax, cl
    rax = t132;

    // 0x140ad71d8: xor rax, rsi
    rax = t133;

    // 0x140ad71e5: mov r8, r14
    r8 = v3914;

    // 0x140ad71e8: xor r8, rsi
    r8 = t134;

    // 0x140ad71eb: imul r8, rsi
    r8 = t135;

    // 0x140ad71ef: mov rcx, r8
    rcx = v5104;

    // 0x140ad71f2: shr rcx, 0x3c
    rcx = t136;

    // 0x140ad71f6: mov r9, r8
    r9 = v5104;

    // 0x140ad71f9: shr r9, 0x20
    r9 = t137;

    // 0x140ad71fd: shr r9, cl
    r9 = t138;

    // 0x140ad7200: imul rax, rdx
    rax = t139;

    // 0x140ad7204: xor r9, r8
    r9 = t140;

    // 0x140ad7207: imul r9, rsi
    r9 = t141;

    // 0x140ad720b: xor rax, r9
    rax = t142;

    // 0x140ad7218: mov rsi, r14
    rsi = v3914;

    // 0x140ad721b: xor rsi, rdx
    rsi = t143;

    // 0x140ad721e: imul rsi, rdx
    rsi = t144;

    // 0x140ad7222: mov rcx, rsi
    rcx = v5166;

    // 0x140ad7225: shr rcx, 0x3c
    rcx = t145;

    // 0x140ad7229: mov r8, rsi
    r8 = v5166;

    // 0x140ad722c: shr r8, 0x20
    r8 = t146;

    // 0x140ad7230: shr r8, cl
    r8 = t147;

    // 0x140ad723d: xor rcx, rax
    rcx = t148;

    // 0x140ad7240: xor r8, rsi
    r8 = t149;

    // 0x140ad7243: imul r8, rdx
    r8 = t150;

    // 0x140ad7247: xor r8, r9
    r8 = t151;

    // 0x140ad7254: xor rax, r8
    rax = t152;

    // 0x140ad7257: imul rdi, r15
    rdi = t153;

    // 0x140ad725b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4092;

    // 0x140ad7264: mov r11, r10
    r11 = v4558;

    // 0x140ad7271: sub r10, rdi
    r10 = t154;

    // 0x140ad7280: or rax, rcx
    rax = t155;

    // 0x140ad7283: sete al
    rax = t156;

    // 0x140ad7290: mov rsi, r14
    rsi = v3914;

    // 0x140ad7293: xor rsi, rdx
    rsi = t157;

    // 0x140ad7296: imul rsi, rdx
    rsi = t158;

    // 0x140ad729a: mov rcx, rsi
    rcx = v5295;

    // 0x140ad729d: shr rcx, 0x3c
    rcx = t159;

    // 0x140ad72a1: mov r8, rsi
    r8 = v5295;

    // 0x140ad72a4: shr r8, 0x20
    r8 = t160;

    // 0x140ad72a8: shr r8, cl
    r8 = t161;

    // 0x140ad72ab: and al, bl
    rax = t162;

    // 0x140ad72ad: xor r8, rsi
    r8 = t163;

    // 0x140ad72b0: imul r8, rdx
    r8 = t164;

    // 0x140ad72b4: xor r8, r9
    r8 = t165;

    // 0x140ad72c6: sete dl
    rdx = t166;

    // 0x140ad72c9: mov rsi, rdx
    rsi = v5366;

    // 0x140ad72d6: xor r14, rdx
    r14 = t167;

    // 0x140ad72d9: imul r14, rdx
    r14 = t168;

    // 0x140ad72dd: mov rcx, r14
    rcx = v5379;

    // 0x140ad72e0: shr rcx, 0x3c
    rcx = t169;

    // 0x140ad72eb: mov rbx, r14
    rbx = v5379;

    // 0x140ad72ee: shr rbx, 0x20
    rbx = t170;

    // 0x140ad72f2: shr rbx, cl
    rbx = t171;

    // 0x140ad72fa: mov r8, rsi
    r8 = v5421;

    // 0x140ad72fd: xor rbx, r14
    rbx = t172;

    // 0x140ad7300: imul rbx, rdx
    rbx = t173;

    // 0x140ad7304: xor rbx, r9
    rbx = t174;

    // 0x140ad730b: add r10, rdi
    r10 = v5231;

    // 0x140ad730e: mov rax, rbx
    rax = v5441;

    // 0x140ad7311: sub rax, r10
    rax = t175;

    // 0x140ad731e: add r9, rax
    r9 = t176;

    // 0x140ad732b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2874;

    // 0x140ad7336: mov rcx, rsi
    rcx = v5498;

    // 0x140ad733d: mov rax, rsi
    rax = v5498;

    // 0x140ad734b: mov rbx, r8
    rbx = v5428;

    // 0x140ad7352: add r9, r10
    r9 = v5459;

    // 0x140ad7360: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2893;

    // 0x140ad7374: sub rdx, r9
    rdx = t177;

    // 0x140ad737b: mov r8, rcx
    r8 = v5579;

    // 0x140ad7382: sub rax, r9
    rax = t178;

    // 0x140ad7385: sub rax, rdx
    rax = v5608;

    // 0x140ad7392: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3300;

    // 0x140ad7396: xor rdi, rsi
    rdi = t179;

    // 0x140ad7399: imul rdi, rsi
    rdi = t180;

    // 0x140ad739d: mov rcx, rdi
    rcx = v5635;

    // 0x140ad73a0: shr rcx, 0x3c
    rcx = t181;

    // 0x140ad73a4: mov r11, rdi
    r11 = v5635;

    // 0x140ad73a7: shr r11, 0x20
    r11 = t182;

    // 0x140ad73ab: shr r11, cl
    r11 = t183;

    // 0x140ad73b8: add rcx, rax
    rcx = t184;

    // 0x140ad73bb: xor r11, rdi
    r11 = t185;

    // 0x140ad73be: imul r11, rsi
    r11 = t186;

    // 0x140ad73c2: xor r11, qword ptr [rbp - 0xc8]
    r11 = t187;

    // 0x140ad73c9: mov r14, qword ptr [rbp - 0x58]
    r14 = v3404;

    // 0x140ad73d5: add rdi, r9
    rdi = v5544;

    // 0x140ad73d8: mov rax, r11
    rax = v5685;

    // 0x140ad73db: sub rax, r9
    rax = t188;

    // 0x140ad73de: sub rax, rdx
    rax = v5710;

    // 0x140ad73e1: sub rax, rcx
    rax = v5718;

    // 0x140ad73ee: sub rcx, rdi
    rcx = t189;

    // 0x140ad73f9: sub rax, rcx
    rax = v5726;

    // 0x140ad7406: add rdx, rax
    rdx = t190;

    // 0x140ad7409: add rdi, qword ptr [rbp - 0x90]
    rdi = t191;

    // 0x140ad7410: add rdi, rcx
    rdi = v5766;

    // 0x140ad741b: add rdi, rdx
    rdi = v5774;

    // 0x140ad741e: mov rax, r15
    rax = v5039;

    // 0x140ad7421: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3790;

    // 0x140ad7428: imul rax, rcx
    rax = t192;

    // 0x140ad7436: imul rdx, rax
    rdx = t193;

    // 0x140ad743a: add rdx, rcx
    rdx = t194;

    // 0x140ad743d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3836;

    // 0x140ad7444: sub r9, rcx
    r9 = t195;

    // 0x140ad7451: imul rcx, rax
    rcx = t196;

    // 0x140ad7455: add rcx, r9
    rcx = t197;

    // 0x140ad7458: or r13, r8
    r13 = v5595;

    // 0x140ad745b: or r13, r14
    r13 = v5692;

    // 0x140ad745e: mov r10, qword ptr [rbp - 0x78]
    r10 = v3729;

    // 0x140ad7462: or r13, r10
    r13 = v5854;

    // 0x140ad7465: or r13, rbx
    r13 = v5531;

    // 0x140ad746c: mov r8, r13
    r8 = v5863;

    // 0x140ad7473: add rcx, rdx
    rcx = v5808;

    // 0x140ad7476: mov r12, qword ptr [rbp - 0x70]
    r12 = v3888;

    // 0x140ad747a: mov rsi, r12
    rsi = v5895;

    // 0x140ad748b: mov rax, rsi
    rax = v5899;

    // 0x140ad7491: mov r9, rax
    r9 = v5910;

    // 0x140ad74c1: add rax, r9
    rax = v5915;

    // 0x140ad74d0: lea r9, [rax + rbx]
    r9 = v5986;

    // 0x140ad74d7: add rbx, rbx
    rbx = v5990;

    // 0x140ad74da: mov rsi, r9
    rsi = v5988;

    // 0x140ad74dd: sub r9, rbx
    r9 = v5988;

    // 0x140ad74e3: mov r13, rax
    r13 = v5970;

    // 0x140ad74f7: mov rbx, rax
    rbx = v5970;

    // 0x140ad7523: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4665;

    // 0x140ad752a: mov al, byte ptr [rax + rsi]
    rax = t198;

    // 0x140ad753a: lea rax, [rax + rdi + 0x19354]
    rax = t199;

    // 0x140ad7546: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x140ad756b: mov rcx, r13
    rcx = v6189;

    // 0x140ad756e: imul rcx, r15
    rcx = t200;

    // 0x140ad757c: imul rdx, rcx
    rdx = t201;

    // 0x140ad7580: add rdx, r13
    rdx = t202;

    // 0x140ad7583: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3849;

    // 0x140ad758a: sub rsi, r13
    rsi = t203;

    // 0x140ad7597: imul rdi, rcx
    rdi = t204;

    // 0x140ad759b: add rdi, rsi
    rdi = t205;

    // 0x140ad75a2: add rdi, rdx
    rdi = v6208;

    // 0x140ad75b4: mov r13, qword ptr [rbp - 0x60]
    r13 = v3261;

    // 0x140ad75bc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3987;

    // 0x140ad75d0: imul rdx, r15
    rdx = t206;

    // 0x140ad75d4: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4007;

    // 0x140ad75db: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3862;

    // 0x140ad75e2: add rbx, rcx
    rbx = t207;

    // 0x140ad75e5: sub rbx, rdx
    rbx = t208;

    // 0x140ad75f2: add rbx, rdi
    rbx = t209;

    // 0x140ad75ff: imul rdi, rcx
    rdi = t210;

    // 0x140ad7603: add rdi, qword ptr [rbp - 0xf0]
    rdi = t211;

    // 0x140ad760a: mov r8, qword ptr [rbp - 0x18]
    r8 = v5428;

    // 0x140ad760e: mov r9, r8
    r9 = v6339;

    // 0x140ad7611: mov rax, qword ptr [rbp - 0x20]
    rax = v5258;

    // 0x140ad7615: or r9, rax
    r9 = v6343;

    // 0x140ad761c: sub rdi, rdx
    rdi = t212;

    // 0x140ad761f: sub rdi, r9
    rdi = v6356;

    // 0x140ad7627: mov rcx, r10
    rcx = v5854;

    // 0x140ad762a: or rcx, r14
    rcx = v5692;

    // 0x140ad762d: sub rbx, r9
    rbx = v6317;

    // 0x140ad7630: sub rbx, rdi
    rbx = v6385;

    // 0x140ad7647: add rdx, r10
    rdx = t213;

    // 0x140ad764a: add rdx, r9
    rdx = v6423;

    // 0x140ad764d: add rdx, rdi
    rdx = v6431;

    // 0x140ad7650: add rdx, rbx
    rdx = v6439;

    // 0x140ad7658: mov r9, r15
    r9 = v5039;

    // 0x140ad765b: mov r13, r15
    r13 = v5039;

    // 0x140ad765e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3300;

    // 0x140ad7662: imul r9, rbx
    r9 = t214;

    // 0x140ad7670: imul rdx, r9
    rdx = t215;

    // 0x140ad767e: imul rdi, r9
    rdi = t216;

    // 0x140ad7682: add rdx, rbx
    rdx = t217;

    // 0x140ad768f: imul r9, rbx
    r9 = t218;

    // 0x140ad7693: add r9, rdi
    r9 = t219;

    // 0x140ad769a: add rdx, r9
    rdx = v6488;

    // 0x140ad769d: sub rdi, r9
    rdi = v6484;

    // 0x140ad76a0: mov r9, rdi
    r9 = v6522;

    // 0x140ad76a3: sub r9, rbx
    r9 = t220;

    // 0x140ad76b0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4477;

    // 0x140ad76b7: imul rbx, rcx
    rbx = t221;

    // 0x140ad76bb: add rbx, r9
    rbx = t222;

    // 0x140ad76be: add r9, rcx
    r9 = t223;

    // 0x140ad76c1: mov r14, rdi
    r14 = v6522;

    // 0x140ad76c8: sub rbx, r14
    rbx = v6548;

    // 0x140ad76cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5579;

    // 0x140ad76d3: sub r9, r14
    r9 = v6556;

    // 0x140ad76d6: add r14, rbx
    r14 = v6580;

    // 0x140ad76d9: sub r9, rbx
    r9 = v6584;

    // 0x140ad76dc: add rdx, r14
    rdx = v6514;

    // 0x140ad76df: sub rdi, r14
    rdi = v6522;

    // 0x140ad76e2: mov r14, qword ptr [rbp - 0x58]
    r14 = v3404;

    // 0x140ad76ea: add rdx, r9
    rdx = v6608;

    // 0x140ad76ed: sub rdi, r9
    rdi = v6616;

    // 0x140ad76f0: mov r15, qword ptr [rbp - 0x78]
    r15 = v3729;

    // 0x140ad76f8: add rdi, rdx
    rdi = v6630;

    // 0x140ad7703: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3888;

    // 0x140ad7707: mov rdx, rsi
    rdx = v6671;

    // 0x140ad770a: mov al, byte ptr [rbp - 0x48]
    rax = t224;

    // 0x140ad770d: mov dl, al
    rdx = t224;

    // 0x140ad7719: imul rax, rdx
    rax = t225;

    // 0x140ad771d: sub rax, rsi
    rax = v6681;

    // 0x140ad7724: sub rdx, rsi
    rdx = v6677;

    // 0x140ad7727: sub rdx, rax
    rdx = v6697;

    // 0x140ad772e: add rdx, rax
    rdx = v6693;

    // 0x140ad7731: add rsi, rdx
    rsi = v6717;

    // 0x140ad773b: add rdx, rsi
    rdx = v6725;

    // 0x140ad7754: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3901;

    // 0x140ad775b: imul rdx, rsi
    rdx = t226;

    // 0x140ad775f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3747;

    // 0x140ad7766: imul rcx, rsi
    rcx = v6768;

    // 0x140ad7774: imul rdi, rcx
    rdi = t227;

    // 0x140ad7778: add rdi, rdx
    rdi = t228;

    // 0x140ad7785: imul rdx, rsi
    rdx = t229;

    // 0x140ad7789: imul rcx, rax
    rcx = t230;

    // 0x140ad778d: add rcx, rdx
    rcx = t231;

    // 0x140ad7794: add rcx, rdi
    rcx = v6786;

    // 0x140ad779f: mov rax, qword ptr [rbp - 0x110]
    rax = v3808;

    // 0x140ad77ae: mov al, byte ptr [rbp - 1]
    rax = t232;

    // 0x140ad77b1: and al, byte ptr [rbp - 2]
    rax = t233;

    // 0x140ad77b4: and al, byte ptr [rbp - 3]
    rax = t234;

    // 0x140ad77b7: movzx eax, al
    rax = t235;

    // 0x140ad77ba: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2794;

    // 0x140ad77be: or ebx, eax
    rbx = t236;

    // 0x140ad77c6: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3916;

    // 0x140ad77cd: mov rax, rsi
    rax = v6885;

    // 0x140ad77ef: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3929;

    // 0x140ad77fe: add r9, rdx
    r9 = v6902;

    // 0x140ad7801: add r9, rdi
    r9 = v6895;

    // 0x140ad7804: add rax, rsi
    rax = v6885;

    // 0x140ad783a: mov r8, r13
    r8 = v6468;

    // 0x140ad783d: imul rdi, r13
    rdi = t237;

    // 0x140ad7841: mov rax, qword ptr [rbp - 0x128]
    rax = v4047;

    // 0x140ad7848: sub rax, rdi
    rax = t238;

    // 0x140ad7850: add rdi, r10
    rdi = t239;

    // 0x140ad7853: add rdi, rax
    rdi = v7014;

    // 0x140ad7856: mov r13, qword ptr [rbp - 0x130]
    r13 = v3942;

    // 0x140ad785d: mov rax, r13
    rax = v7030;

    // 0x140ad787f: mov r10, qword ptr [rbp - 0x138]
    r10 = v3955;

    // 0x140ad788e: add r9, rdx
    r9 = v7047;

    // 0x140ad7891: add r9, rcx
    r9 = v7040;

    // 0x140ad7894: add rax, r13
    rax = v7030;

    // 0x140ad78bc: mov rax, qword ptr [rbp - 0xd8]
    rax = v4922;

    // 0x140ad78c3: sub rcx, rax
    rcx = t240;

    // 0x140ad78c6: mov r9, qword ptr [rbp - 0x20]
    r9 = v5258;

    // 0x140ad78ce: add rcx, rax
    rcx = v7128;

    // 0x140ad78d1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5441;

    // 0x140ad78d5: sub rdx, rcx
    rdx = t241;

    // 0x140ad78e2: add rax, rdx
    rax = t242;

    // 0x140ad78e5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5428;

    // 0x140ad78ed: add rax, rcx
    rax = v7144;

    // 0x140ad78fa: sub rcx, rax
    rcx = t243;

    // 0x140ad78fd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5579;

    // 0x140ad790f: sub rdi, rax
    rdi = t244;

    // 0x140ad7912: sub rdi, rcx
    rdi = v7204;

    // 0x140ad791d: sub r11, rax
    r11 = t245;

    // 0x140ad7920: sub r11, rcx
    r11 = v7224;

    // 0x140ad7923: sub r11, rdi
    r11 = v7232;

    // 0x140ad7930: add rdx, r11
    rdx = t246;

    // 0x140ad793b: add rax, qword ptr [rbp - 0x90]
    rax = t247;

    // 0x140ad7942: add rax, rcx
    rax = v7262;

    // 0x140ad7945: add rax, rdi
    rax = v7270;

    // 0x140ad7952: add rcx, rax
    rcx = t248;

    // 0x140ad7955: add rcx, rdx
    rcx = v7288;

    // 0x140ad796a: imul rax, r8
    rax = t249;

    // 0x140ad7978: imul rcx, r8
    rcx = t250;

    // 0x140ad7986: add r10, rcx
    r10 = t251;

    // 0x140ad798d: sub rcx, r10
    rcx = v7323;

    // 0x140ad799a: add rdx, rcx
    rdx = t252;

    // 0x140ad79a1: sub rcx, rdx
    rcx = v7341;

    // 0x140ad79ae: add rdi, rcx
    rdi = t253;

    // 0x140ad79b5: sub rcx, rdi
    rcx = v7363;

    // 0x140ad79c2: add r8, rcx
    r8 = t254;

    // 0x140ad79c9: sub rcx, r8
    rcx = v7385;

    // 0x140ad79d6: add r9, rcx
    r9 = t255;

    // 0x140ad79dd: add rax, qword ptr [rbp - 0x38]
    rax = t256;

    // 0x140ad79e1: add rax, r10
    rax = v7429;

    // 0x140ad79e4: add rax, rdx
    rax = v7437;

    // 0x140ad79e7: add rax, rdi
    rax = v7445;

    // 0x140ad79ea: add rax, r8
    rax = v7453;

    // 0x140ad79ed: add rax, r9
    rax = v7461;

    // 0x140ad79fa: add rcx, rax
    rcx = t257;

    // 0x140ad79fd: add rcx, qword ptr [rbp - 0x30]
    rcx = t258;

    // 0x140ad7a08: pop rbp
    rbp = v2057;

    // 0x1403d671a: mov rsp, r12
    rsp = v6134;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5887;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6244;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6447;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6652;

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
    rax = v6745;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6816;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6835;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7022;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7577;

    // 0x14001603c: mov rax, rcx
    rax = v7521;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7521;

    // 0x140016056: imul r10, r9
    r10 = t259;

    // 0x14001605a: mov rbx, r10
    rbx = v7665;

    // 0x14001605d: shr rbx, 0x20
    rbx = t260;

    // 0x140016061: mov rcx, r10
    rcx = v7665;

    // 0x140016064: shr rcx, 0x3c
    rcx = t261;

    // 0x140016068: shr rbx, cl
    rbx = t262;

    // 0x14001606b: xor rbx, r10
    rbx = t263;

    // 0x14001606e: imul rbx, r9
    rbx = t264;

    // 0x140016072: xor rbx, rax
    rbx = t265;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t266;

    // 0x140016099: xor rdi, rax
    rdi = t267;

    // 0x14001609c: xor rdi, rcx
    rdi = t268;

    // 0x14001609f: imul rbx, rdx
    rbx = t269;

    // 0x1400160aa: sub rax, rbx
    rax = t270;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7740;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee77 = t278;
    *(uint8_t*)0x7fff001fee76 = t279;
    *(uint8_t*)0x7fff001fee75 = t280;
    *(uint8_t*)0x7fff001fee74 = t281;
    *(uint8_t*)0x7fff001fee73 = t282;
    *(uint8_t*)0x7fff001fee72 = t283;
    *(uint8_t*)0x7fff001fee71 = t284;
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
    *(uint8_t*)0x7fff001fee97 = t285;
    *(uint8_t*)0x7fff001fee96 = t286;
    *(uint8_t*)0x7fff001fee95 = t287;
    *(uint8_t*)0x7fff001fee94 = t288;
    *(uint8_t*)0x7fff001fee93 = t289;
    *(uint8_t*)0x7fff001fee92 = t290;
    *(uint8_t*)0x7fff001fee91 = t291;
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
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001fef2f = t306;
    *(uint8_t*)0x7fff001fef2e = t307;
    *(uint8_t*)0x7fff001fef2d = t308;
    *(uint8_t*)0x7fff001fef2c = t309;
    *(uint8_t*)0x7fff001fef2b = t310;
    *(uint8_t*)0x7fff001fef2a = t311;
    *(uint8_t*)0x7fff001fef29 = t312;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t313;
    *(uint8_t*)0x7fff001fef3e = t314;
    *(uint8_t*)0x7fff001fef3d = t315;
    *(uint8_t*)0x7fff001fef3c = t316;
    *(uint8_t*)0x7fff001fef3b = t317;
    *(uint8_t*)0x7fff001fef3a = t318;
    *(uint8_t*)0x7fff001fef39 = t319;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t320;
    *(uint8_t*)0x7fff001fef46 = t321;
    *(uint8_t*)0x7fff001fef45 = t322;
    *(uint8_t*)0x7fff001fef44 = t323;
    *(uint8_t*)0x7fff001fef43 = t324;
    *(uint8_t*)0x7fff001fef42 = t325;
    *(uint8_t*)0x7fff001fef41 = t326;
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
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t334;
    *(uint8_t*)0x7fff001fef96 = t335;
    *(uint8_t*)0x7fff001fef95 = t336;
    *(uint8_t*)0x7fff001fef94 = t337;
    *(uint8_t*)0x7fff001fef93 = t338;
    *(uint8_t*)0x7fff001fef92 = t339;
    *(uint8_t*)0x7fff001fef91 = t340;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t341;
    *(uint8_t*)0x7fff001fef9e = t342;
    *(uint8_t*)0x7fff001fef9d = t343;
    *(uint8_t*)0x7fff001fef9c = t344;
    *(uint8_t*)0x7fff001fef9b = t345;
    *(uint8_t*)0x7fff001fef9a = t346;
    *(uint8_t*)0x7fff001fef99 = t347;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t348;
    *(uint8_t*)0x7fff001fefb6 = t349;
    *(uint8_t*)0x7fff001fefb5 = t350;
    *(uint8_t*)0x7fff001fefb4 = t351;
    *(uint8_t*)0x7fff001fefb3 = t352;
    *(uint8_t*)0x7fff001fefb2 = t353;
    *(uint8_t*)0x7fff001fefb1 = t354;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403ac27f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d9bc40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d9bc51: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ad6a42: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ad6a74: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x140ad6a78: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140ad6a98: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x17846304b6ef4bb8;

    // 0x140ad6aaf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x268346c7399d27a8;

    // 0x140ad6ab9: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2893;

    // 0x140ad6ac9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x268346c7399d27a7;

    // 0x140ad6ad0: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2925;

    // 0x140ad6ada: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x140ad6b53: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2874;

    // 0x140ad6b86: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x9;
    *(uint8_t*)0x7fff001fedee = 0x95;
    *(uint8_t*)0x7fff001feded = 0x2b;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x45;
    *(uint8_t*)0x7fff001fedea = 0xc9;
    *(uint8_t*)0x7fff001fede9 = 0xaa;
    *(uint64_t*)0x7fff001fede8 = v3078;

    // 0x140ad6bde: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3261;

    // 0x140ad6c53: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3404;

    // 0x140ad6c70: cmp rsi, rax
    *(bytes<0>*)<sym> = t369;

    // 0x140ad6c77: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t370;
    *(uint8_t*)0x7fff001fee2d = t370;

    // 0x140ad6c88: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t371;
    *(uint8_t*)0x7fff001fede6 = t372;
    *(uint8_t*)0x7fff001fede5 = t373;
    *(uint8_t*)0x7fff001fede4 = t374;
    *(uint8_t*)0x7fff001fede3 = t375;
    *(uint8_t*)0x7fff001fede2 = t376;
    *(uint8_t*)0x7fff001fede1 = t377;
    *(uint64_t*)0x7fff001fede0 = v3300;

    // 0x140ad6cae: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t378;
    *(uint8_t*)0x7fff001fed6e = t379;
    *(uint8_t*)0x7fff001fed6d = t380;
    *(uint8_t*)0x7fff001fed6c = t381;
    *(uint8_t*)0x7fff001fed6b = t382;
    *(uint8_t*)0x7fff001fed6a = t383;
    *(uint8_t*)0x7fff001fed69 = t384;
    *(uint64_t*)0x7fff001fed68 = v3440;

    // 0x140ad6cbf: cmp rsi, rax
    *(bytes<0>*)<sym> = t385;

    // 0x140ad6cc6: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t386;
    *(uint8_t*)0x7fff001fee2e = t386;

    // 0x140ad6d00: cmp rsi, rax
    *(bytes<0>*)<sym> = t387;

    // 0x140ad6d06: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t388;
    *(uint8_t*)0x7fff001fee2f = t388;

    // 0x140ad6d3b: movzx ecx, dil
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x140ad6d42: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3685;

    // 0x140ad6d4c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3422;

    // 0x140ad6d57: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3716;

    // 0x140ad6d61: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3729;

    // 0x140ad6d69: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3747;

    // 0x140ad6d99: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t391;
    *(uint8_t*)0x7fff001fed7e = t392;
    *(uint8_t*)0x7fff001fed7d = t393;
    *(uint8_t*)0x7fff001fed7c = t394;
    *(uint8_t*)0x7fff001fed7b = t395;
    *(uint8_t*)0x7fff001fed7a = t396;
    *(uint8_t*)0x7fff001fed79 = t397;
    *(uint64_t*)0x7fff001fed78 = v3790;

    // 0x140ad6da9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3808;

    // 0x140ad6db4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x8c;
    *(uint8_t*)0x7fff001feda6 = 0xb0;
    *(uint8_t*)0x7fff001feda5 = 0x8a;
    *(uint8_t*)0x7fff001feda4 = 0x87;
    *(uint8_t*)0x7fff001feda3 = 0x26;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0x2e;
    *(uint64_t*)0x7fff001feda0 = v3823;

    // 0x140ad6dc0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t398;
    *(uint8_t*)0x7fff001fed76 = t399;
    *(uint8_t*)0x7fff001fed75 = t400;
    *(uint8_t*)0x7fff001fed74 = t401;
    *(uint8_t*)0x7fff001fed73 = t402;
    *(uint8_t*)0x7fff001fed72 = t403;
    *(uint8_t*)0x7fff001fed71 = t404;
    *(uint64_t*)0x7fff001fed70 = v3836;

    // 0x140ad6dcc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t405;
    *(uint8_t*)0x7fff001fed56 = t406;
    *(uint8_t*)0x7fff001fed55 = t407;
    *(uint8_t*)0x7fff001fed54 = t408;
    *(uint8_t*)0x7fff001fed53 = t409;
    *(uint8_t*)0x7fff001fed52 = t410;
    *(uint8_t*)0x7fff001fed51 = t411;
    *(uint64_t*)0x7fff001fed50 = v3849;

    // 0x140ad6dd8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t412;
    *(uint8_t*)0x7fff001fedae = t413;
    *(uint8_t*)0x7fff001fedad = t414;
    *(uint8_t*)0x7fff001fedac = t415;
    *(uint8_t*)0x7fff001fedab = t416;
    *(uint8_t*)0x7fff001fedaa = t417;
    *(uint8_t*)0x7fff001feda9 = t418;
    *(uint64_t*)0x7fff001feda8 = v3862;

    // 0x140ad6de7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3875;

    // 0x140ad6df3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3888;

    // 0x140ad6dff: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t419;
    *(uint8_t*)0x7fff001fed36 = t420;
    *(uint8_t*)0x7fff001fed35 = t421;
    *(uint8_t*)0x7fff001fed34 = t422;
    *(uint8_t*)0x7fff001fed33 = t423;
    *(uint8_t*)0x7fff001fed32 = t424;
    *(uint8_t*)0x7fff001fed31 = t425;
    *(uint64_t*)0x7fff001fed30 = v3901;

    // 0x140ad6e16: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3916;

    // 0x140ad6e25: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3929;

    // 0x140ad6e34: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3942;

    // 0x140ad6e43: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3955;

    // 0x140ad6e60: mov qword ptr [rax + r13], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3972;

    // 0x140ad6e71: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x83;
    *(uint8_t*)0x7fff001fedb6 = 0x5;
    *(uint8_t*)0x7fff001fedb5 = 0xf8;
    *(uint8_t*)0x7fff001fedb4 = 0x72;
    *(uint8_t*)0x7fff001fedb3 = 0x98;
    *(uint8_t*)0x7fff001fedb2 = 0x4a;
    *(uint8_t*)0x7fff001fedb1 = 0x99;
    *(uint64_t*)0x7fff001fedb0 = v3987;

    // 0x140ad6e7b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x7c;
    *(uint8_t*)0x7fff001fed4e = 0xf9;
    *(uint8_t*)0x7fff001fed4d = 0x87;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x67;
    *(uint8_t*)0x7fff001fed4a = 0x95;
    *(uint8_t*)0x7fff001fed49 = 0x76;
    *(uint64_t*)0x7fff001fed48 = v4007;

    // 0x140ad6e8f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0x80;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xe0;
    *(uint8_t*)0x7fff001fed41 = 0xf;
    *(uint64_t*)0x7fff001fed40 = v4028;

    // 0x140ad6e99: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t426;
    *(uint8_t*)0x7fff001fed0e = t427;
    *(uint8_t*)0x7fff001fed0d = t428;
    *(uint8_t*)0x7fff001fed0c = t429;
    *(uint8_t*)0x7fff001fed0b = t430;
    *(uint8_t*)0x7fff001fed0a = t431;
    *(uint8_t*)0x7fff001fed09 = t432;
    *(uint64_t*)0x7fff001fed08 = v4047;

    // 0x140ad6eb9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf74f5b341f5e58d4;

    // 0x140ad6ec2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4092;

    // 0x140ad6eed: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xc;
    *(uint8_t*)0x7fff001fedce = 0xd;
    *(uint8_t*)0x7fff001fedcd = 0x2a;
    *(uint8_t*)0x7fff001fedcc = 0x2e;
    *(uint8_t*)0x7fff001fedcb = 0xbf;
    *(uint8_t*)0x7fff001fedca = 0xbc;
    *(uint8_t*)0x7fff001fedc9 = 0xc5;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140ad6f4c: mov edx, eax
    *(bytes<0>*)<sym> = t433;

    // 0x140ad6f4e: and edx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x140ad6f53: lea edi, [rbx + rax]
    *(bytes<0>*)<sym> = t435;

    // 0x140ad6f56: and edi, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x140ad6f66: mov r9d, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x140ad6f69: and r9d, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x140ad6f6e: cmp edx, edi
    *(bytes<0>*)<sym> = t439;

    // 0x140ad6f73: add esi, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x140ad6f75: add r11d, esi
    *(bytes<0>*)<sym> = t441;

    // 0x140ad6f78: and ecx, r11d
    *(bytes<0>*)<sym> = t442;

    // 0x140ad6f8d: add eax, edx
    *(bytes<0>*)<sym> = t443;

    // 0x140ad6f91: cmp r9d, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x140ad6f99: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t445;

    // 0x140ad6fa2: and ecx, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x140ad6fa4: or ecx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140ad6fa6: add ecx, eax
    *(bytes<0>*)<sym> = t448;

    // 0x140ad6fbc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t449;
    *(uint8_t*)0x7fff001fed66 = t450;
    *(uint8_t*)0x7fff001fed65 = t451;
    *(uint8_t*)0x7fff001fed64 = t452;
    *(uint8_t*)0x7fff001fed63 = t453;
    *(uint8_t*)0x7fff001fed62 = t454;
    *(uint8_t*)0x7fff001fed61 = t455;
    *(uint64_t*)0x7fff001fed60 = v4477;

    // 0x140ad6ff5: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4535;

    // 0x140ad7044: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fecf3 = t456;
    *(uint8_t*)0x7fff001fecf2 = t457;
    *(uint8_t*)0x7fff001fecf1 = t458;
    *(uint32_t*)0x7fff001fecf0 = t459;

    // 0x140ad7071: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t460;
    *(uint8_t*)0x7fff001fed86 = t461;
    *(uint8_t*)0x7fff001fed85 = t462;
    *(uint8_t*)0x7fff001fed84 = t463;
    *(uint8_t*)0x7fff001fed83 = t464;
    *(uint8_t*)0x7fff001fed82 = t465;
    *(uint8_t*)0x7fff001fed81 = t466;
    *(uint64_t*)0x7fff001fed80 = v4665;

    // 0x140ad714e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t467;
    *(uint8_t*)0x7fff001fed5e = t468;
    *(uint8_t*)0x7fff001fed5d = t469;
    *(uint8_t*)0x7fff001fed5c = t470;
    *(uint8_t*)0x7fff001fed5b = t471;
    *(uint8_t*)0x7fff001fed5a = t472;
    *(uint8_t*)0x7fff001fed59 = t473;
    *(uint64_t*)0x7fff001fed58 = v4922;

    // 0x140ad71a3: cmp r8, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x140ad71b0: and r15d, eax
    *(bytes<0>*)<sym> = t475;

    // 0x140ad727c: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5258;

    // 0x140ad72c3: cmp r8, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x140ad72e4: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140ad7307: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t477;
    *(uint8_t*)0x7fff001fedf6 = t478;
    *(uint8_t*)0x7fff001fedf5 = t479;
    *(uint8_t*)0x7fff001fedf4 = t480;
    *(uint8_t*)0x7fff001fedf3 = t481;
    *(uint8_t*)0x7fff001fedf2 = t482;
    *(uint8_t*)0x7fff001fedf1 = t483;
    *(uint64_t*)0x7fff001fedf0 = v5441;

    // 0x140ad734e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5428;

    // 0x140ad737e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5579;

    // 0x140ad746f: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5863;

    // 0x140ad750e: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad7516: cmp rsi, rbx
    *(bytes<0>*)<sym> = v6049;

    // 0x140ad7542: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t484;
    *(uint8_t*)0x7fff001fee06 = t485;
    *(uint8_t*)0x7fff001fee05 = t486;
    *(uint8_t*)0x7fff001fee04 = t487;
    *(uint8_t*)0x7fff001fee03 = t488;
    *(uint8_t*)0x7fff001fee02 = t489;
    *(uint8_t*)0x7fff001fee01 = t490;
    *(uint64_t*)0x7fff001fee00 = v6121;

    // 0x140ad754d: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t484;
    *(uint8_t*)0x7fff001fee46 = t485;
    *(uint8_t*)0x7fff001fee45 = t486;
    *(uint8_t*)0x7fff001fee44 = t487;
    *(uint8_t*)0x7fff001fee43 = t488;
    *(uint8_t*)0x7fff001fee42 = t489;
    *(uint8_t*)0x7fff001fee41 = t490;
    *(uint64_t*)0x7fff001fee40 = v6121;

    // 0x140ad7551: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v5887;

    // 0x140ad75a5: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v6244;

    // 0x140ad7653: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v6447;

    // 0x140ad76fb: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t512;
    *(uint8_t*)0x7fff001feece = t513;
    *(uint8_t*)0x7fff001feecd = t514;
    *(uint8_t*)0x7fff001feecc = t515;
    *(uint8_t*)0x7fff001feecb = t516;
    *(uint8_t*)0x7fff001feeca = t517;
    *(uint8_t*)0x7fff001feec9 = t518;
    *(uint64_t*)0x7fff001feec8 = v6652;

    // 0x140ad773e: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6745;

    // 0x140ad7797: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t519;
    *(uint8_t*)0x7fff001fef3e = t520;
    *(uint8_t*)0x7fff001fef3d = t521;
    *(uint8_t*)0x7fff001fef3c = t522;
    *(uint8_t*)0x7fff001fef3b = t523;
    *(uint8_t*)0x7fff001fef3a = t524;
    *(uint8_t*)0x7fff001fef39 = t525;
    *(uint64_t*)0x7fff001fef38 = v6816;

    // 0x140ad77a6: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6835;

    // 0x140ad77b7: movzx eax, al
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x140ad77be: or ebx, eax
    *(bytes<0>*)<sym> = t528;

    // 0x140ad780a: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v6940;

    // 0x140ad7812: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6932;

    // 0x140ad789a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v7022;

    // 0x140ad78a2: mov qword ptr [r12 + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7085;

    // 0x140ad78aa: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7077;

    // 0x140ad7958: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t536;
    *(uint8_t*)0x7fff001fefde = t537;
    *(uint8_t*)0x7fff001fefdd = t538;
    *(uint8_t*)0x7fff001fefdc = t539;
    *(uint8_t*)0x7fff001fefdb = t540;
    *(uint8_t*)0x7fff001fefda = t541;
    *(uint8_t*)0x7fff001fefd9 = t542;
    *(uint64_t*)0x7fff001fefd8 = v7296;

    // 0x1403d671d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6722;

    // 0x1403d672a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1403d672e;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v7533;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t550;
    *(uint8_t*)0x7fff001fefee = t551;
    *(uint8_t*)0x7fff001fefed = t552;
    *(uint8_t*)0x7fff001fefec = t553;
    *(uint8_t*)0x7fff001fefeb = t554;
    *(uint8_t*)0x7fff001fefea = t555;
    *(uint8_t*)0x7fff001fefe9 = t556;
    *(uint64_t*)0x7fff001fefe8 = v7541;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v7573;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v7571;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0c7 = t571;
    *(uint8_t*)0x7fff001ff0c6 = t572;
    *(uint8_t*)0x7fff001ff0c5 = t573;
    *(uint8_t*)0x7fff001ff0c4 = t574;
    *(uint8_t*)0x7fff001ff0c3 = t575;
    *(uint8_t*)0x7fff001ff0c2 = t576;
    *(uint8_t*)0x7fff001ff0c1 = t577;
    *(uint64_t*)0x7fff001ff0c0 = v7527;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xc42d99ed9ea15dda: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t578;
    *(uint8_t*)0xc42d99ed9ea15dda = t578;

    // 0xc42d99ed9ea15ddc: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t579;
    *(uint8_t*)0xc42d99ed9ea15dda = t579;

    // 0xc42d99ed9ea15dde: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t580;
    *(uint8_t*)0xc42d99ed9ea15dda = t580;

    // 0xc42d99ed9ea15de0: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t581;
    *(uint8_t*)0xc42d99ed9ea15dda = t581;

    // 0xc42d99ed9ea15de2: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t582;
    *(uint8_t*)0xc42d99ed9ea15dda = t582;

    // 0xc42d99ed9ea15de4: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t583;
    *(uint8_t*)0xc42d99ed9ea15dda = t583;

    // 0xc42d99ed9ea15de6: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t584;
    *(uint8_t*)0xc42d99ed9ea15dda = t584;

    // 0xc42d99ed9ea15de8: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t585;
    *(uint8_t*)0xc42d99ed9ea15dda = t585;

    // 0xc42d99ed9ea15dea: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t586;
    *(uint8_t*)0xc42d99ed9ea15dda = t586;

    // 0xc42d99ed9ea15dec: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t587;
    *(uint8_t*)0xc42d99ed9ea15dda = t587;

    // 0xc42d99ed9ea15dee: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t588;
    *(uint8_t*)0xc42d99ed9ea15dda = t588;

    // 0xc42d99ed9ea15df0: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t589;
    *(uint8_t*)0xc42d99ed9ea15dda = t589;

    // 0xc42d99ed9ea15df2: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t590;
    *(uint8_t*)0xc42d99ed9ea15dda = t590;

    // 0xc42d99ed9ea15df4: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t591;
    *(uint8_t*)0xc42d99ed9ea15dda = t591;

    // 0xc42d99ed9ea15df6: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t592;
    *(uint8_t*)0xc42d99ed9ea15dda = t592;

    // 0xc42d99ed9ea15df8: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t593;
    *(uint8_t*)0xc42d99ed9ea15dda = t593;

    // 0xc42d99ed9ea15dfa: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t594;
    *(uint8_t*)0xc42d99ed9ea15dda = t594;

    // 0xc42d99ed9ea15dfc: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t595;
    *(uint8_t*)0xc42d99ed9ea15dda = t595;

    // 0xc42d99ed9ea15dfe: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t596;
    *(uint8_t*)0xc42d99ed9ea15dda = t596;

    // 0xc42d99ed9ea15e00: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t597;
    *(uint8_t*)0xc42d99ed9ea15dda = t597;

    // 0xc42d99ed9ea15e02: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t598;
    *(uint8_t*)0xc42d99ed9ea15dda = t598;

    // 0xc42d99ed9ea15e04: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t599;
    *(uint8_t*)0xc42d99ed9ea15dda = t599;

    // 0xc42d99ed9ea15e06: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t600;
    *(uint8_t*)0xc42d99ed9ea15dda = t600;

    // 0xc42d99ed9ea15e08: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t601;
    *(uint8_t*)0xc42d99ed9ea15dda = t601;

    // 0xc42d99ed9ea15e0a: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t602;
    *(uint8_t*)0xc42d99ed9ea15dda = t602;

    // 0xc42d99ed9ea15e0c: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t603;
    *(uint8_t*)0xc42d99ed9ea15dda = t603;

    // 0xc42d99ed9ea15e0e: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t604;
    *(uint8_t*)0xc42d99ed9ea15dda = t604;

    // 0xc42d99ed9ea15e10: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t605;
    *(uint8_t*)0xc42d99ed9ea15dda = t605;

    // 0xc42d99ed9ea15e12: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t606;
    *(uint8_t*)0xc42d99ed9ea15dda = t606;

    // 0xc42d99ed9ea15e14: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t607;
    *(uint8_t*)0xc42d99ed9ea15dda = t607;

    // 0xc42d99ed9ea15e16: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t608;
    *(uint8_t*)0xc42d99ed9ea15dda = t608;

    // 0xc42d99ed9ea15e18: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t609;
    *(uint8_t*)0xc42d99ed9ea15dda = t609;

    // 0xc42d99ed9ea15e1a: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t610;
    *(uint8_t*)0xc42d99ed9ea15dda = t610;

    // 0xc42d99ed9ea15e1c: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t611;
    *(uint8_t*)0xc42d99ed9ea15dda = t611;

    // 0xc42d99ed9ea15e1e: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t612;
    *(uint8_t*)0xc42d99ed9ea15dda = t612;

    // 0xc42d99ed9ea15e20: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t613;
    *(uint8_t*)0xc42d99ed9ea15dda = t613;

    // 0xc42d99ed9ea15e22: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t614;
    *(uint8_t*)0xc42d99ed9ea15dda = t614;

    // 0xc42d99ed9ea15e24: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t615;
    *(uint8_t*)0xc42d99ed9ea15dda = t615;

    // 0xc42d99ed9ea15e26: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t616;
    *(uint8_t*)0xc42d99ed9ea15dda = t616;

    // 0xc42d99ed9ea15e28: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t617;
    *(uint8_t*)0xc42d99ed9ea15dda = t617;

    // 0xc42d99ed9ea15e2a: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t618;
    *(uint8_t*)0xc42d99ed9ea15dda = t618;

    // 0xc42d99ed9ea15e2c: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t619;
    *(uint8_t*)0xc42d99ed9ea15dda = t619;

    // 0xc42d99ed9ea15e2e: add byte ptr [rax], al
    *(uint8_t*)0xc42d99ed9ea15dda = t620;
    *(uint8_t*)0xc42d99ed9ea15dda = t620;
```
