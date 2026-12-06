# Devirtualized pseudocode — chain driver_14048ba1e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048ba1e` |
| seed | `0x2ac05912740ff24e` |
| insns_emulated | `3616` |
| expected_insns | `1004` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4ae031fc73f0d164` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 997 |
| raw mem_writes | 6279 |
| stmts after lifting | 2370 |
| constant-only writes before fold | 1165 |
| constant-only writes after fold  | 1165 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 566 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.96 |

## Final register state (meta.final_regs)

```
   rax = 0x2eec98067822a5b5
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001ff040
   r13 = 0x33b9f404e988ca9d
   rsp = 0x7fff001fef88
   rip = 0x4ae031fc73f0d166
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2805)
    t2 = (v3426 ^ v3422)
    t3 = (v3428 * v3422)
    t4 = (v3439 >> 0x3c)
    t5 = (v3448 >> 0x20)
    t6 = (v3450 >> (zext<64>(extract<7:0>(v3441)) & 0x3f))
    t7 = (v3457 ^ v3435)
    t8 = (v3464 * v3422)
    t9 = (v3477 ^ v3475)
   t10 = (v3479 * v3475)
   t11 = (v3490 >> 0x3c)
   t12 = (v3510 >> 0x20)
   t13 = (v3512 >> (zext<64>(extract<7:0>(v3492)) & 0x3f))
   t14 = (v3519 ^ v3486)
   t15 = (v3526 * v3475)
   t16 = (v3533 ^ v3471)
   t17 = concat(0x0, ((v3581 == 1) ? 0x1 : 0x0))
   t18 = (v3598 ^ v3596)
   t19 = (v3600 * v3596)
   t20 = (v3611 >> 0x3c)
   t21 = (v3620 >> 0x20)
   t22 = (v3622 >> (zext<64>(extract<7:0>(v3613)) & 0x3f))
   t23 = (v3629 ^ v3607)
   t24 = (v3636 * v3596)
   t25 = (v3643 ^ v3564)
   t26 = concat(0x18f4a754ae6267, ((v3675 == 1) ? 0x1 : 0x0))
   t27 = (v3685 ^ v3683)
   t28 = (v3687 * v3683)
   t29 = (v3698 >> 0x3c)
   t30 = (v3707 >> 0x20)
   t31 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t32 = (v3716 ^ v3694)
   t33 = (v3723 * v3683)
   t34 = zext<?>(v3734)
   t35 = concat(extract<63:8>(v3735), (((v3581 == 1) ? 0x1 : 0x0) & ((v3675 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v3735), 0x0)
   t37 = (v3730 ^ v3654)
   t38 = concat(0x0, ((v3773 == 1) ? 0x1 : 0x0))
   t39 = (v3906 + v2055)
   t40 = (v4091 + v3424)
   t41 = (v3892 * v3424)
   t42 = (v4126 & v4124)
   t43 = (v4135 & v4124)
   t44 = (v4120 >> 0x22)
   t45 = zext<?>(v4166)
   t46 = (v4167 << 0x22)
   t47 = (v4175 | v4137)
   t48 = (v4191 ^ v4189)
   t49 = (v4193 * v4189)
   t50 = (v4204 >> 0x3c)
   t51 = (v4213 >> 0x20)
   t52 = (v4215 >> (zext<64>(extract<7:0>(v4206)) & 0x3f))
   t53 = (v4222 ^ v4200)
   t54 = (v4238 ^ v4236)
   t55 = (v4240 * v4236)
   t56 = (v4251 >> 0x3c)
   t57 = (v4260 >> 0x20)
   t58 = (v4262 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t59 = (v4229 * v4189)
   t60 = (v4269 ^ v4247)
   t61 = (v4280 * v4236)
   t62 = (v4276 ^ v4287)
   t63 = (v4298 ^ v4291)
   t64 = concat(0x0, ((v4312 == 0) ? 0x1 : 0x0))
   t65 = (v4329 ^ v4327)
   t66 = (v4331 * v4327)
   t67 = (v4342 >> 0x3c)
   t68 = (v4351 >> 0x20)
   t69 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t70 = (v4360 ^ v4338)
   t71 = (v4367 * v4327)
   t72 = (v4374 ^ v4287)
   t73 = (v4385 ^ v4378)
   t74 = concat(0x0, ((v4399 == 0) ? 0x1 : 0x0))
   t75 = (v4394 | v4307)
   t76 = concat(0x0, ((v4426 == 1) ? 0x1 : 0x0))
   t77 = (v4432 ^ v4430)
   t78 = (v4434 * v4430)
   t79 = (v4445 >> 0x3c)
   t80 = (v4454 >> 0x20)
   t81 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t82 = (v4463 ^ v4441)
   t83 = (v4470 * v4430)
   t84 = (v4477 ^ v4287)
   t85 = concat(0x0, ((v4510 == 0) ? 0x1 : 0x0))
   t86 = concat(0x0, ((v4510 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4527)
   t88 = (v4537 * v4528)
   t89 = (v4553 - v4539)
   t90 = (v4571 + v4539)
   t91 = (v4633 * v4528)
   t92 = (v4639 - v4635)
   t93 = (v4635 + v4597)
   t94 = (v4701 * v4528)
   t95 = (v4707 - v4703)
   t96 = (v4727 + v4703)
   t97 = (v4770 * v4528)
   t98 = (v4797 + v4805)
   t99 = (v4823 - v4819)
  t100 = (v4839 + v4831)
  t101 = (v4849 + v4819)
  t102 = (v4958 ^ v4954)
  t103 = (v4960 * v4954)
  t104 = (v4971 >> 0x3c)
  t105 = (v4980 >> 0x20)
  t106 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
  t107 = (v4998 ^ v4996)
  t108 = (v5002 * v4996)
  t109 = (v5013 >> 0x3c)
  t110 = (v5022 >> 0x20)
  t111 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
  t112 = (v4989 ^ v4967)
  t113 = (v5038 * v4954)
  t114 = (v5031 ^ v5009)
  t115 = (v5049 * v4996)
  t116 = (v5056 ^ v5045)
  t117 = (v5067 + v5060)
  t118 = (v5079 ^ v5077)
  t119 = (v5081 * v5077)
  t120 = (v5092 >> 0x3c)
  t121 = (v5101 >> 0x20)
  t122 = (v5103 >> (zext<64>(extract<7:0>(v5094)) & 0x3f))
  t123 = (v5110 ^ v5088)
  t124 = (v5117 * v5077)
  t125 = (v5124 ^ v5045)
  t126 = (v5135 ^ v5128)
  t127 = (v5146 ^ v5144)
  t128 = (v5148 * v5144)
  t129 = (v5159 >> 0x3c)
  t130 = (v5168 >> 0x20)
  t131 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
  t132 = (v5177 ^ v5155)
  t133 = (v5184 * v5144)
  t134 = (v5191 ^ v5045)
  t135 = (v5202 ^ v5195)
  t136 = (v5204 | v5137)
  t137 = concat(0x0, ((v5223 == 1) ? 0x1 : 0x0))
  t138 = (v5229 ^ v5227)
  t139 = (v5231 * v5227)
  t140 = (v5242 >> 0x3c)
  t141 = (v5251 >> 0x20)
  t142 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
  t143 = (v5260 ^ v5238)
  t144 = (v5282 * v5227)
  t145 = (v5289 ^ v5045)
  t146 = concat(0x0, ((v5315 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5319)
  t148 = (v5320 * v5069)
  t149 = (v5353 - v5327)
  t150 = (v5355 + 0x5390e)
  t151 = (v5371 + v5327)
  t152 = (v5385 ^ v5383)
  t153 = (v5387 * v5383)
  t154 = (v5398 >> 0x3c)
  t155 = (v5407 >> 0x20)
  t156 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
  t157 = (v5416 ^ v5394)
  t158 = (v5423 * v5383)
  t159 = (v5430 ^ v4287)
  t160 = (v5452 - v5375)
  t161 = (v5502 + v5454)
  t162 = zext<?>(v5543)
  t163 = (v5504 * v5544)
  t164 = (v5566 - v5375)
  t165 = (v5568 - v5562)
  t166 = (v5584 + v5576)
  t167 = (v5612 ^ v5610)
  t168 = (v5614 * v5610)
  t169 = (v5625 >> 0x3c)
  t170 = (v5634 >> 0x20)
  t171 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
  t172 = (v5676 - v5674)
  t173 = (v5678 - v5375)
  t174 = (v5643 ^ v5621)
  t175 = (v5694 * v5610)
  t176 = (v5701 ^ v3564)
  t177 = (v5712 - v5375)
  t178 = (v5714 - v5562)
  t179 = (v5750 + v5742)
  t180 = (v5375 + v3948)
  t181 = (v5760 + v5674)
  t182 = (v5784 + v5776)
  t183 = zext<?>(v5821)
  t184 = zext<?>(v5824)
  t185 = zext<?>(v5834)
  t186 = zext<?>(v5837)
  t187 = zext<?>(v5845)
  t188 = zext<?>(v5854)
  t189 = zext<?>(v5863)
  t190 = zext<?>(v5871)
  t191 = zext<?>(v5880)
  t192 = zext<?>(v5883)
  t193 = zext<?>(v5892)
  t194 = (v5900 >> 0x16)
  t195 = zext<?>(v5909)
  t196 = zext<?>(v5912)
  t197 = (v5920 >> 0x15)
  t198 = zext<?>(v5929)
  t199 = concat(0x0, (((~(v5946) & ~(v5950)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v5962)
  t201 = zext<?>(v5973)
  t202 = zext<?>(v5982)
  t203 = (v5983 << 0x16)
  t204 = (v5893 | v5993)
  t205 = zext<?>(v6007)
  t206 = zext<?>(v6015)
  t207 = (v6023 >> 0x2c)
  t208 = (v6032 >> 0x2b)
  t209 = zext<?>(v6041)
  t210 = concat(0x0, (((~(v6058) & ~(v6062)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6081)
  t212 = zext<?>(v6089)
  t213 = concat(0x0, ((v6110 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6114)
  t215 = zext<?>(v6122)
  t216 = zext<?>(v6130)
  t217 = zext<?>(v6147)
  t218 = zext<?>(v6156)
  t219 = (v6165 & v6000)
  t220 = zext<?>(v6174)
  t221 = (v6175 << 0x2c)
  t222 = (v6167 | v6183)
  t223 = (v6210 ^ v5819)
  t224 = (v6218 - v6190)
  t225 = (v6235 + v6190)
  t226 = (v6247 * v6249)
  t227 = (v6251 - v6239)
  t228 = (v6255 * v6263)
  t229 = (v6249 - v6239)
  t230 = (v6277 - v6239)
  t231 = (v6239 + v6265)
  t232 = (v6269 - v6265)
  t233 = (v6279 - v6265)
  t234 = (v6407 - v6409)
  t235 = (v6423 * v6409)
  t236 = (v6429 * v6409)
  t237 = (v6409 + v6419)
  t238 = (v6425 - v6419)
  t239 = (v6443 * v6263)
  t240 = (v6419 + v6451)
  t241 = (v6451 + v6435)
  t242 = (v6431 - v6455)
  t243 = -(v6485)
  t244 = (v6565 - v6558)
  t245 = (v6575 + v6567)
  t246 = (v6614 + v6620)
  t247 = (v6658 - v6651)
  t248 = (v6668 + v6660)
  t249 = (v6670 * v6704)
  t250 = (v6696 + v6713)
  t251 = (v6740 ^ v6738)
  t252 = (v6742 * v6738)
  t253 = (v6753 >> 0x3c)
  t254 = (v6762 >> 0x20)
  t255 = (v6764 >> (zext<64>(extract<7:0>(v6755)) & 0x3f))
  t256 = (v6771 ^ v6749)
  t257 = (v6778 * v6738)
  t258 = (v4182 ^ v6789)
  t259 = (v6791 * v6789)
  t260 = (v6802 >> 0x3c)
  t261 = (v6811 >> 0x20)
  t262 = (v6813 >> (zext<64>(extract<7:0>(v6804)) & 0x3f))
  t263 = (v6820 ^ v6798)
  t264 = (v6827 * v6789)
  t265 = (v6834 ^ v6785)
  t266 = (v6845 ^ v6838)
  t267 = (v6854 + v6847)
  t268 = (v6866 & v6868)
  t269 = (v6856 + v6864)
  t270 = (v6877 & v6868)
  t271 = -(v6912)
  t272 = (v6932 >> 0x22)
  t273 = (v6856 >> 0x22)
  t274 = zext<?>(v6956)
  t275 = (v6957 << 0x22)
  t276 = (v6965 | v6879)
  t277 = (v6979 * v6972)
  t278 = (v6981 + v6924)
  t279 = (v6985 * v6711)
  t280 = (v6912 + v7012)
  t281 = -(v7016)
  t282 = (v7012 + v6916)
  t283 = (v6717 * v3914)
  t284 = (v7095 + v4597)
  t285 = (v6620 - v6864)
  t286 = zext<?>(v7216)
  t287 = concat(extract<63:8>(v7217), (((v3773 == 1) ? 0x1 : 0x0) & ((v3675 == 1) ? 0x1 : 0x0)))
  t288 = concat(extract<63:8>(v7217), 0x0)
  t289 = (v7312 | v4401)
  t290 = (v7314 | v7305)
  t291 = (v7328 * v7321)
  t292 = (v7334 * v7336)
  t293 = extract<127:64>((zext<?>(v7334) * 0x7fb6900698fa7580))
  t294 = (v7339 + v7330)
  t295 = (v7338 + v7351)
  t296 = ((v7361 + v7343) + zext<?>(v7355))
  t297 = (v7454 & 0xffffffffffffff00)
  t298 = (v7456 - v7463)
  t299 = (v7465 + v7473)
  t300 = (v7485 + v7463)
  t301 = (v7509 * v7452)
  t302 = (v7452 - v7489)
  t303 = (v7525 * v7010)
  t304 = (v7010 * v7515)
  t305 = (v7511 - v7489)
  t306 = (v7489 + v7531)
  t307 = (v7535 - v7531)
  t308 = (v7515 - v7531)
  t309 = (v7614 - v7612)
  t310 = (v7624 + v7616)
  t311 = (v7612 + v7640)
  t312 = (v7638 + v7640)
  t313 = (v7652 - v7650)
  t314 = (v7680 + v7670)
  t315 = (v5705 - v7638)
  t316 = (v7718 + v7710)
  t317 = (v7744 + v7736)
  t318 = (v7800 - v7527)
  t319 = (v7810 + v7802)
  t320 = (v7832 + v7824)
  t321 = (v7846 + v7523)
  t322 = (v7662 + v7527)
  t323 = (v7898 + v7890)
  t324 = (v7900 + v5798)
  t325 = zext<?>(v8130)
  t326 = (v8143 * v8141)
  t327 = (v8149 >> 0x20)
  t328 = (v8158 >> 0x3c)
  t329 = (v8151 >> (zext<64>(extract<7:0>(v8160)) & 0x3f))
  t330 = (v8167 ^ v8145)
  t331 = (v8178 * v8141)
  t332 = (v8185 ^ v8133)
  t333 = (v8207 * v8189)
  t334 = -(v8209)
  t335 = (v8225 * v8189)
  t336 = -(v8227)
  t337 = (v8243 * v8174)
  t338 = (v8249 ^ v8137)
  t339 = (v8251 ^ v8245)
  t340 = (v8281 * v8139)
  t341 = (v8287 - v8283)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2050)
  t350 = extract<55:48>(v2050)
  t351 = extract<47:40>(v2050)
  t352 = extract<39:32>(v2050)
  t353 = extract<31:24>(v2050)
  t354 = extract<23:16>(v2050)
  t355 = extract<15:8>(v2050)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2058)
  t364 = extract<55:48>(v2058)
  t365 = extract<47:40>(v2058)
  t366 = extract<39:32>(v2058)
  t367 = extract<31:24>(v2058)
  t368 = extract<23:16>(v2058)
  t369 = extract<15:8>(v2058)
  t370 = extract<63:56>(v2056)
  t371 = extract<55:48>(v2056)
  t372 = extract<47:40>(v2056)
  t373 = extract<39:32>(v2056)
  t374 = extract<31:24>(v2056)
  t375 = extract<23:16>(v2056)
  t376 = extract<15:8>(v2056)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2055)
  t392 = extract<55:48>(v2055)
  t393 = extract<47:40>(v2055)
  t394 = extract<39:32>(v2055)
  t395 = extract<31:24>(v2055)
  t396 = extract<23:16>(v2055)
  t397 = extract<15:8>(v2055)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2403)
  t406 = extract<55:48>(v2403)
  t407 = extract<47:40>(v2403)
  t408 = extract<39:32>(v2403)
  t409 = extract<31:24>(v2403)
  t410 = extract<23:16>(v2403)
  t411 = extract<15:8>(v2403)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v2805)
  t427 = extract<55:48>(v2805)
  t428 = extract<47:40>(v2805)
  t429 = extract<39:32>(v2805)
  t430 = extract<31:24>(v2805)
  t431 = extract<23:16>(v2805)
  t432 = extract<15:8>(v2805)
  t433 = (v3557 - v3566)
  t434 = extract<63:56>(v3564)
  t435 = extract<55:48>(v3564)
  t436 = extract<47:40>(v3564)
  t437 = extract<39:32>(v3564)
  t438 = extract<31:24>(v3564)
  t439 = extract<23:16>(v3564)
  t440 = extract<15:8>(v3564)
  t441 = (v3647 - v3667)
  t442 = ((v3675 == 1) ? 0x1 : 0x0)
  t443 = extract<31:0>(v3583)
  t444 = (v3751 - v3758)
  t445 = ((v3773 == 1) ? 0x1 : 0x0)
  t446 = extract<31:0>(v3775)
  t447 = extract<63:56>(v3914)
  t448 = extract<55:48>(v3914)
  t449 = extract<47:40>(v3914)
  t450 = extract<39:32>(v3914)
  t451 = extract<31:24>(v3914)
  t452 = extract<23:16>(v3914)
  t453 = extract<15:8>(v3914)
  t454 = extract<63:56>(v3961)
  t455 = extract<55:48>(v3961)
  t456 = extract<47:40>(v3961)
  t457 = extract<39:32>(v3961)
  t458 = extract<31:24>(v3961)
  t459 = extract<23:16>(v3961)
  t460 = extract<15:8>(v3961)
  t461 = extract<63:56>(v3974)
  t462 = extract<55:48>(v3974)
  t463 = extract<47:40>(v3974)
  t464 = extract<39:32>(v3974)
  t465 = extract<31:24>(v3974)
  t466 = extract<23:16>(v3974)
  t467 = extract<15:8>(v3974)
  t468 = extract<63:56>(v4000)
  t469 = extract<55:48>(v4000)
  t470 = extract<47:40>(v4000)
  t471 = extract<39:32>(v4000)
  t472 = extract<31:24>(v4000)
  t473 = extract<23:16>(v4000)
  t474 = extract<15:8>(v4000)
  t475 = extract<63:56>(v4026)
  t476 = extract<55:48>(v4026)
  t477 = extract<47:40>(v4026)
  t478 = extract<39:32>(v4026)
  t479 = extract<31:24>(v4026)
  t480 = extract<23:16>(v4026)
  t481 = extract<15:8>(v4026)
  t482 = extract<63:56>(v4039)
  t483 = extract<55:48>(v4039)
  t484 = extract<47:40>(v4039)
  t485 = extract<39:32>(v4039)
  t486 = extract<31:24>(v4039)
  t487 = extract<23:16>(v4039)
  t488 = extract<15:8>(v4039)
  t489 = extract<63:56>(v4078)
  t490 = extract<55:48>(v4078)
  t491 = extract<47:40>(v4078)
  t492 = extract<39:32>(v4078)
  t493 = extract<31:24>(v4078)
  t494 = extract<23:16>(v4078)
  t495 = extract<15:8>(v4078)
  t496 = extract<63:56>(v4093)
  t497 = extract<55:48>(v4093)
  t498 = extract<47:40>(v4093)
  t499 = extract<39:32>(v4093)
  t500 = extract<31:24>(v4093)
  t501 = extract<23:16>(v4093)
  t502 = extract<15:8>(v4093)
  t503 = extract<31:0>(v4151)
  t504 = (v4481 - v4488)
  t505 = (extract<31:0>(v4525) & extract<31:0>(v4428))
  t506 = extract<63:56>(v5269)
  t507 = extract<55:48>(v5269)
  t508 = extract<47:40>(v5269)
  t509 = extract<39:32>(v5269)
  t510 = extract<31:24>(v5269)
  t511 = extract<23:16>(v5269)
  t512 = extract<15:8>(v5269)
  t513 = (v5293 - v5300)
  t514 = (extract<31:0>(v5317) & extract<31:0>(v5225))
  t515 = extract<63:56>(v5434)
  t516 = extract<55:48>(v5434)
  t517 = extract<47:40>(v5434)
  t518 = extract<39:32>(v5434)
  t519 = extract<31:24>(v5434)
  t520 = extract<23:16>(v5434)
  t521 = extract<15:8>(v5434)
  t522 = (v4527 & 0x1)
  t523 = extract<63:56>(v5544)
  t524 = extract<55:48>(v5544)
  t525 = extract<47:40>(v5544)
  t526 = extract<39:32>(v5544)
  t527 = extract<31:24>(v5543)
  t528 = extract<23:16>(v5543)
  t529 = extract<15:8>(v5543)
  t530 = extract<63:56>(v5798)
  t531 = extract<55:48>(v5798)
  t532 = extract<47:40>(v5798)
  t533 = extract<39:32>(v5798)
  t534 = extract<31:24>(v5798)
  t535 = extract<23:16>(v5798)
  t536 = extract<15:8>(v5798)
  t537 = extract<31:0>(v5819)
  t538 = (v5821 & 0x3fffff)
  t539 = (v5834 & 0x13d752)
  t540 = (v5837 + v5837)
  t541 = (0x13d752 + extract<31:0>(v5819))
  t542 = (v5854 & 0x3fffff)
  t543 = -(v5845)
  t544 = extract<31:0>((v5819 + v5872))
  t545 = (v5880 + 0x13d752)
  t546 = (v5883 & 0x3fffff)
  t547 = extract<31:0>(v5902)
  t548 = (v5909 & 0x3fffff)
  t549 = (extract<31:0>(v5922) & 0x33a762)
  t550 = (v5892 - v5863)
  t551 = (v5863 - v5824)
  t552 = ((extract<31:0>(v5902) + 0x39d3b1) + zext<?>(v5956))
  t553 = (v5962 - v5929)
  t554 = (v5973 - extract<31:0>(v5952))
  t555 = (v5982 & 0x3fffff)
  t556 = (v5962 & 0x3fffff)
  t557 = (extract<31:0>(v6034) & 0x52ad)
  t558 = (v6007 - v6015)
  t559 = (v5929 | extract<31:0>(v5952))
  t560 = -(v6081)
  t561 = (v6089 & 0x3fffff)
  t562 = (extract<31:0>(v6112) & extract<31:0>(v5952))
  t563 = (v6114 | extract<31:0>(v6064))
  t564 = (v6122 + v6041)
  t565 = (v6015 - v5912)
  t566 = (extract<31:0>(v6025) + zext<?>(v6141))
  t567 = (v6147 - v6130)
  t568 = (v6156 + 0x82956)
  t569 = extract<63:56>(v6383)
  t570 = extract<55:48>(v6383)
  t571 = extract<47:40>(v6383)
  t572 = extract<39:32>(v6383)
  t573 = extract<31:24>(v6383)
  t574 = extract<23:16>(v6383)
  t575 = extract<15:8>(v6383)
  t576 = extract<63:56>(v6373)
  t577 = extract<55:48>(v6373)
  t578 = extract<47:40>(v6373)
  t579 = extract<39:32>(v6373)
  t580 = extract<31:24>(v6373)
  t581 = extract<23:16>(v6373)
  t582 = extract<15:8>(v6373)
  t583 = extract<63:56>(v6533)
  t584 = extract<55:48>(v6533)
  t585 = extract<47:40>(v6533)
  t586 = extract<39:32>(v6533)
  t587 = extract<31:24>(v6533)
  t588 = extract<23:16>(v6533)
  t589 = extract<15:8>(v6533)
  t590 = extract<63:56>(v6628)
  t591 = extract<55:48>(v6628)
  t592 = extract<47:40>(v6628)
  t593 = extract<39:32>(v6628)
  t594 = extract<31:24>(v6628)
  t595 = extract<23:16>(v6628)
  t596 = extract<15:8>(v6628)
  t597 = extract<63:56>(v6719)
  t598 = extract<55:48>(v6719)
  t599 = extract<47:40>(v6719)
  t600 = extract<39:32>(v6719)
  t601 = extract<31:24>(v6719)
  t602 = extract<23:16>(v6719)
  t603 = extract<15:8>(v6719)
  t604 = (v6879 - v6870)
  t605 = ((extract<31:0>(v6941) + extract<31:0>(v6934)) + zext<?>(v6950))
  t606 = extract<63:56>(v7074)
  t607 = extract<55:48>(v7074)
  t608 = extract<47:40>(v7074)
  t609 = extract<39:32>(v7074)
  t610 = extract<31:24>(v7074)
  t611 = extract<23:16>(v7074)
  t612 = extract<15:8>(v7074)
  t613 = extract<63:56>(v7099)
  t614 = extract<55:48>(v7099)
  t615 = extract<47:40>(v7099)
  t616 = extract<39:32>(v7099)
  t617 = extract<31:24>(v7099)
  t618 = extract<23:16>(v7099)
  t619 = extract<15:8>(v7099)
  t620 = extract<63:56>(v7197)
  t621 = extract<55:48>(v7197)
  t622 = extract<47:40>(v7197)
  t623 = extract<39:32>(v7197)
  t624 = extract<31:24>(v7197)
  t625 = extract<23:16>(v7197)
  t626 = extract<15:8>(v7197)
  t627 = extract<63:56>(v7593)
  t628 = extract<55:48>(v7593)
  t629 = extract<47:40>(v7593)
  t630 = extract<39:32>(v7593)
  t631 = extract<31:24>(v7593)
  t632 = extract<23:16>(v7593)
  t633 = extract<15:8>(v7593)
  t634 = extract<63:56>(v7760)
  t635 = extract<55:48>(v7760)
  t636 = extract<47:40>(v7760)
  t637 = extract<39:32>(v7760)
  t638 = extract<31:24>(v7760)
  t639 = extract<23:16>(v7760)
  t640 = extract<15:8>(v7760)
  t641 = extract<63:56>(v7980)
  t642 = extract<55:48>(v7980)
  t643 = extract<47:40>(v7980)
  t644 = extract<39:32>(v7980)
  t645 = extract<31:24>(v7980)
  t646 = extract<23:16>(v7980)
  t647 = extract<15:8>(v7980)
  t648 = extract<63:56>(v7956)
  t649 = extract<55:48>(v7956)
  t650 = extract<47:40>(v7956)
  t651 = extract<39:32>(v7956)
  t652 = extract<31:24>(v7956)
  t653 = extract<23:16>(v7956)
  t654 = extract<15:8>(v7956)
  t655 = extract<63:56>(v7978)
  t656 = extract<55:48>(v7978)
  t657 = extract<47:40>(v7978)
  t658 = extract<39:32>(v7978)
  t659 = extract<31:24>(v7978)
  t660 = extract<23:16>(v7978)
  t661 = extract<15:8>(v7978)
  t662 = extract<63:56>(v7964)
  t663 = extract<55:48>(v7964)
  t664 = extract<47:40>(v7964)
  t665 = extract<39:32>(v7964)
  t666 = extract<31:24>(v7964)
  t667 = extract<23:16>(v7964)
  t668 = extract<15:8>(v7964)
  t669 = extract<63:56>(v7996)
  t670 = extract<55:48>(v7996)
  t671 = extract<47:40>(v7996)
  t672 = extract<39:32>(v7996)
  t673 = extract<31:24>(v7996)
  t674 = extract<23:16>(v7996)
  t675 = extract<15:8>(v7996)
  t676 = extract<63:56>(v7986)
  t677 = extract<55:48>(v7986)
  t678 = extract<47:40>(v7986)
  t679 = extract<39:32>(v7986)
  t680 = extract<31:24>(v7986)
  t681 = extract<23:16>(v7986)
  t682 = extract<15:8>(v7986)
  t683 = extract<63:56>(v7994)
  t684 = extract<55:48>(v7994)
  t685 = extract<47:40>(v7994)
  t686 = extract<39:32>(v7994)
  t687 = extract<31:24>(v7994)
  t688 = extract<23:16>(v7994)
  t689 = extract<15:8>(v7994)
  t690 = extract<31:0>(v8000)
  t691 = extract<7:0>(v8283)
  t692 = (0x2 * extract<7:0>(v8283))
  t693 = (0x3 * extract<7:0>(v8283))
  t694 = (0x4 * extract<7:0>(v8283))
  t695 = (0x5 * extract<7:0>(v8283))
  t696 = (0x6 * extract<7:0>(v8283))
  t697 = (0x7 * extract<7:0>(v8283))
  t698 = (0x8 * extract<7:0>(v8283))
  t699 = (0x9 * extract<7:0>(v8283))
  t700 = (0xa * extract<7:0>(v8283))
  t701 = (0xb * extract<7:0>(v8283))
  t702 = (0xc * extract<7:0>(v8283))
  t703 = (0xd * extract<7:0>(v8283))
  t704 = (0xe * extract<7:0>(v8283))
  t705 = (0xf * extract<7:0>(v8283))
  t706 = (0x10 * extract<7:0>(v8283))
  t707 = (0x11 * extract<7:0>(v8283))
  t708 = (0x12 * extract<7:0>(v8283))
  t709 = (0x13 * extract<7:0>(v8283))
  t710 = (0x14 * extract<7:0>(v8283))
  t711 = (0x15 * extract<7:0>(v8283))
  t712 = (0x16 * extract<7:0>(v8283))
  t713 = (0x17 * extract<7:0>(v8283))
  t714 = (0x18 * extract<7:0>(v8283))
  t715 = (0x19 * extract<7:0>(v8283))
  t716 = (0x1a * extract<7:0>(v8283))
  t717 = (0x1b * extract<7:0>(v8283))
  t718 = (0x1c * extract<7:0>(v8283))
  t719 = (0x1d * extract<7:0>(v8283))
  t720 = (0x1e * extract<7:0>(v8283))
  t721 = (0x1f * extract<7:0>(v8283))
  t722 = (0x20 * extract<7:0>(v8283))
  t723 = (0x21 * extract<7:0>(v8283))
  t724 = (0x22 * extract<7:0>(v8283))
  t725 = (0x23 * extract<7:0>(v8283))
  t726 = (0x24 * extract<7:0>(v8283))
  t727 = (0x25 * extract<7:0>(v8283))
  t728 = (0x26 * extract<7:0>(v8283))
  t729 = (0x27 * extract<7:0>(v8283))
  t730 = (0x28 * extract<7:0>(v8283))
  t731 = (0x29 * extract<7:0>(v8283))
  t732 = (0x2a * extract<7:0>(v8283))
  t733 = (0x2b * extract<7:0>(v8283))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a9c5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a8ed38: mov rbp, rsp
    rbp = v2770;

    // 0x142a8ed42: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142a8ed51: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142a8ed5d: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142a8ed8d: sub rcx, rdi
    rcx = t1;

    // 0x142a8ed90: mov r13, rcx
    r13 = v2860;

    // 0x142a8ede6: mov r8, rdx
    r8 = v2966;

    // 0x142a8edfa: mov rsi, r10
    rsi = v2792;

    // 0x142a8edfd: xor rsi, rdx
    rsi = v2981;

    // 0x142a8ee04: mov rcx, rsi
    rcx = v2992;

    // 0x142a8ee0b: mov r11, rsi
    r11 = v2992;

    // 0x142a8ee37: mov rdx, r10
    rdx = v2792;

    // 0x142a8ee3a: xor rdx, rax
    rdx = v3053;

    // 0x142a8ee41: mov rcx, rdx
    rcx = v3064;

    // 0x142a8ee48: mov r9, rdx
    r9 = v3064;

    // 0x142a8ee5f: mov rsi, r10
    rsi = v2792;

    // 0x142a8ee62: xor rsi, rdx
    rsi = v3100;

    // 0x142a8ee69: mov rcx, rsi
    rcx = v3111;

    // 0x142a8ee70: mov rdi, rsi
    rdi = v3111;

    // 0x142a8ee8f: mov rdx, r10
    rdx = v2792;

    // 0x142a8ee92: xor rdx, rax
    rdx = v3155;

    // 0x142a8ee99: mov rcx, rdx
    rcx = v3166;

    // 0x142a8eea0: mov r10, rdx
    r10 = v3166;

    // 0x142a8eeb1: or r8, rbx
    r8 = v2917;

    // 0x142a8eeca: mov rsi, r14
    rsi = v2818;

    // 0x142a8ef50: mov r14, qword ptr [rbp - 0x68]
    r14 = v2805;

    // 0x142a8ef54: mov r10, r14
    r10 = v3424;

    // 0x142a8ef57: xor r10, r9
    r10 = t2;

    // 0x142a8ef5a: imul r10, r9
    r10 = t3;

    // 0x142a8ef5e: mov rcx, r10
    rcx = v3435;

    // 0x142a8ef61: shr rcx, 0x3c
    rcx = t4;

    // 0x142a8ef65: mov rax, r10
    rax = v3435;

    // 0x142a8ef68: shr rax, 0x20
    rax = t5;

    // 0x142a8ef6c: shr rax, cl
    rax = t6;

    // 0x142a8ef6f: xor rax, r10
    rax = t7;

    // 0x142a8ef72: imul rax, r9
    rax = t8;

    // 0x142a8ef80: mov r10, r14
    r10 = v3424;

    // 0x142a8ef83: xor r10, r9
    r10 = t9;

    // 0x142a8ef86: imul r10, r9
    r10 = t10;

    // 0x142a8ef8a: mov rcx, r10
    rcx = v3486;

    // 0x142a8ef8d: shr rcx, 0x3c
    rcx = t11;

    // 0x142a8ef95: mov r12, r10
    r12 = v3486;

    // 0x142a8ef98: shr r12, 0x20
    r12 = t12;

    // 0x142a8ef9c: shr r12, cl
    r12 = t13;

    // 0x142a8ef9f: xor r12, r10
    r12 = t14;

    // 0x142a8efa2: imul r12, r9
    r12 = t15;

    // 0x142a8efb3: xor r12, rax
    r12 = t16;

    // 0x142a8efb6: mov rdi, rax
    rdi = v3471;

    // 0x142a8efc9: sete r8b
    r8 = t17;

    // 0x142a8efde: mov rax, r14
    rax = v3424;

    // 0x142a8efe1: xor rax, r10
    rax = t18;

    // 0x142a8efe4: imul rax, r10
    rax = t19;

    // 0x142a8efe8: mov rcx, rax
    rcx = v3607;

    // 0x142a8efeb: shr rcx, 0x3c
    rcx = t20;

    // 0x142a8efef: mov r12, rax
    r12 = v3607;

    // 0x142a8eff2: shr r12, 0x20
    r12 = t21;

    // 0x142a8eff6: shr r12, cl
    r12 = t22;

    // 0x142a8eff9: xor r12, rax
    r12 = t23;

    // 0x142a8effc: imul r12, r10
    r12 = t24;

    // 0x142a8f000: xor r12, rdi
    r12 = t25;

    // 0x142a8f003: mov r13, rdi
    r13 = v3564;

    // 0x142a8f01a: sete al
    rax = t26;

    // 0x142a8f02a: mov r10, r14
    r10 = v3424;

    // 0x142a8f02d: xor r10, rdi
    r10 = t27;

    // 0x142a8f030: imul r10, rdi
    r10 = t28;

    // 0x142a8f034: mov rcx, r10
    rcx = v3694;

    // 0x142a8f037: shr rcx, 0x3c
    rcx = t29;

    // 0x142a8f03b: mov r12, r10
    r12 = v3694;

    // 0x142a8f03e: shr r12, 0x20
    r12 = t30;

    // 0x142a8f042: shr r12, cl
    r12 = t31;

    // 0x142a8f045: xor r12, r10
    r12 = t32;

    // 0x142a8f048: imul r12, rdi
    r12 = t33;

    // 0x142a8f04c: mov ecx, r8d
    rcx = t34;

    // 0x142a8f04f: and cl, al
    rcx = t35;

    // 0x142a8f051: and cl, bl
    rcx = t36;

    // 0x142a8f053: xor r12, r13
    r12 = t37;

    // 0x142a8f065: sete sil
    rsi = t38;

    // 0x142a8f074: mov rdi, rax
    rdi = v3784;

    // 0x142a8f077: or rdi, qword ptr [rbp - 0xb0]
    rdi = v2966;

    // 0x142a8f085: or rdx, rdi
    rdx = v3397;

    // 0x142a8f08c: or rdx, r11
    rdx = v3824;

    // 0x142a8f098: or rdx, rax
    rdx = v3831;

    // 0x142a8f0a5: imul rax, rdx
    rax = v3865;

    // 0x142a8f0d1: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x142a8f0d5: mov rdi, qword ptr [rax + 0xa8]
    rdi = v2315;

    // 0x142a8f0dc: mov rdx, r15
    rdx = v3274;

    // 0x142a8f0e2: add rdx, qword ptr [rax + 0x100]
    rdx = t39;

    // 0x142a8f0ff: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142a8f109: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142a8f114: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142a8f127: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x142a8f132: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x142a8f140: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142a8f14e: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142a8f178: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142a8f186: mov r8, qword ptr [rbp - 0x28]
    r8 = v3023;

    // 0x142a8f18a: lea rax, [r8 + r14]
    rax = t40;

    // 0x142a8f195: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3224;

    // 0x142a8f1a7: imul r12, r14
    r12 = t41;

    // 0x142a8f1b5: mov rcx, r12
    rcx = v4120;

    // 0x142a8f1b8: and rcx, rsi
    rcx = t42;

    // 0x142a8f1bb: lea r9, [r12 + rax]
    r9 = v4120;

    // 0x142a8f1bf: and r9, rsi
    r9 = t43;

    // 0x142a8f1c6: shr r12, 0x22
    r12 = t44;

    // 0x142a8f1cd: adc r12d, eax
    r12 = t45;

    // 0x142a8f1d0: shl r12, 0x22
    r12 = t46;

    // 0x142a8f1d4: or r12, r9
    r12 = t47;

    // 0x142a8f1e1: mov r11, r12
    r11 = v4182;

    // 0x142a8f1e4: xor r11, rax
    r11 = t48;

    // 0x142a8f1e7: imul r11, rax
    r11 = t49;

    // 0x142a8f1eb: mov rcx, r11
    rcx = v4200;

    // 0x142a8f1ee: shr rcx, 0x3c
    rcx = t50;

    // 0x142a8f1f2: mov r9, r11
    r9 = v4200;

    // 0x142a8f1f5: shr r9, 0x20
    r9 = t51;

    // 0x142a8f1f9: shr r9, cl
    r9 = t52;

    // 0x142a8f1fc: xor r9, r11
    r9 = t53;

    // 0x142a8f209: mov r10, r12
    r10 = v4182;

    // 0x142a8f20c: xor r10, r11
    r10 = t54;

    // 0x142a8f20f: imul r10, r11
    r10 = t55;

    // 0x142a8f213: mov rcx, r10
    rcx = v4247;

    // 0x142a8f216: shr rcx, 0x3c
    rcx = t56;

    // 0x142a8f21a: mov r14, r10
    r14 = v4247;

    // 0x142a8f21d: shr r14, 0x20
    r14 = t57;

    // 0x142a8f221: shr r14, cl
    r14 = t58;

    // 0x142a8f224: imul r9, rax
    r9 = t59;

    // 0x142a8f228: xor r14, r10
    r14 = t60;

    // 0x142a8f22b: imul r14, r11
    r14 = t61;

    // 0x142a8f22f: xor r9, r14
    r9 = t62;

    // 0x142a8f23e: xor rax, r9
    rax = t63;

    // 0x142a8f241: setne cl
    rcx = t64;

    // 0x142a8f252: mov r10, r12
    r10 = v4182;

    // 0x142a8f255: xor r10, r9
    r10 = t65;

    // 0x142a8f258: imul r10, r9
    r10 = t66;

    // 0x142a8f25c: mov rcx, r10
    rcx = v4338;

    // 0x142a8f25f: shr rcx, 0x3c
    rcx = t67;

    // 0x142a8f263: mov r11, r10
    r11 = v4338;

    // 0x142a8f266: shr r11, 0x20
    r11 = t68;

    // 0x142a8f26a: shr r11, cl
    r11 = t69;

    // 0x142a8f26d: xor r11, r10
    r11 = t70;

    // 0x142a8f270: imul r11, r9
    r11 = t71;

    // 0x142a8f274: xor r11, r14
    r11 = t72;

    // 0x142a8f283: xor rcx, r11
    rcx = t73;

    // 0x142a8f286: setne sil
    rsi = t74;

    // 0x142a8f294: or rcx, rax
    rcx = t75;

    // 0x142a8f297: sete r9b
    r9 = t76;

    // 0x142a8f2a5: mov r10, r12
    r10 = v4182;

    // 0x142a8f2a8: xor r10, rax
    r10 = t77;

    // 0x142a8f2ab: imul r10, rax
    r10 = t78;

    // 0x142a8f2af: mov rcx, r10
    rcx = v4441;

    // 0x142a8f2b2: shr rcx, 0x3c
    rcx = t79;

    // 0x142a8f2b6: mov r11, r10
    r11 = v4441;

    // 0x142a8f2b9: shr r11, 0x20
    r11 = t80;

    // 0x142a8f2bd: shr r11, cl
    r11 = t81;

    // 0x142a8f2c0: xor r11, r10
    r11 = t82;

    // 0x142a8f2c3: imul r11, rax
    r11 = t83;

    // 0x142a8f2c7: xor r11, r14
    r11 = t84;

    // 0x142a8f2dc: setne cl
    rcx = t85;

    // 0x142a8f2e6: sete r13b
    r13 = t86;

    // 0x142a8f2ea: and r13d, r9d
    r13 = t87;

    // 0x142a8f2ed: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2831;

    // 0x142a8f2f5: imul rax, r13
    rax = t88;

    // 0x142a8f306: sub rcx, rax
    rcx = t89;

    // 0x142a8f309: mov r9, rcx
    r9 = v4561;

    // 0x142a8f30f: add r8, rax
    r8 = t90;

    // 0x142a8f327: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3206;

    // 0x142a8f337: imul rax, r13
    rax = t91;

    // 0x142a8f33e: sub r15, rax
    r15 = t92;

    // 0x142a8f345: mov r8, rsi
    r8 = v4616;

    // 0x142a8f348: add rax, rcx
    rax = t93;

    // 0x142a8f359: mov r15, qword ptr [rbp - 0x48]
    r15 = v2818;

    // 0x142a8f371: imul rcx, r13
    rcx = t94;

    // 0x142a8f378: sub rax, rcx
    rax = t95;

    // 0x142a8f382: add rsi, rcx
    rsi = t96;

    // 0x142a8f385: add rsi, rax
    rsi = v4735;

    // 0x142a8f3c2: imul rcx, r13
    rcx = t97;

    // 0x142a8f3c6: add rdx, rcx
    rdx = t98;

    // 0x142a8f3c9: mov r8, qword ptr [rbp - 0x70]
    r8 = v2936;

    // 0x142a8f3cd: imul rdx, r8
    rdx = v4809;

    // 0x142a8f3d4: sub r11, rdx
    r11 = t99;

    // 0x142a8f3e1: add rax, r11
    rax = t100;

    // 0x142a8f3e7: add r9, rdx
    r9 = t101;

    // 0x142a8f3f2: add r9, rax
    r9 = v4857;

    // 0x142a8f433: imul rdx, r8
    rdx = v4905;

    // 0x142a8f44b: mov r11, qword ptr [rbp - 0x88]
    r11 = v4000;

    // 0x142a8f452: mov rdx, r11
    rdx = v4956;

    // 0x142a8f455: xor rdx, rax
    rdx = t102;

    // 0x142a8f458: imul rdx, rax
    rdx = t103;

    // 0x142a8f45c: mov rcx, rdx
    rcx = v4967;

    // 0x142a8f45f: shr rcx, 0x3c
    rcx = t104;

    // 0x142a8f463: mov rdi, rdx
    rdi = v4967;

    // 0x142a8f466: shr rdi, 0x20
    rdi = t105;

    // 0x142a8f46a: shr rdi, cl
    rdi = t106;

    // 0x142a8f477: mov r10, r11
    r10 = v4956;

    // 0x142a8f47a: mov rbx, r11
    rbx = v4956;

    // 0x142a8f47d: xor r10, r8
    r10 = t107;

    // 0x142a8f480: imul r10, r8
    r10 = t108;

    // 0x142a8f484: mov rcx, r10
    rcx = v5009;

    // 0x142a8f487: shr rcx, 0x3c
    rcx = t109;

    // 0x142a8f48b: mov r11, r10
    r11 = v5009;

    // 0x142a8f48e: shr r11, 0x20
    r11 = t110;

    // 0x142a8f492: shr r11, cl
    r11 = t111;

    // 0x142a8f495: xor rdi, rdx
    rdi = t112;

    // 0x142a8f498: imul rdi, rax
    rdi = t113;

    // 0x142a8f49c: xor r11, r10
    r11 = t114;

    // 0x142a8f49f: imul r11, r8
    r11 = t115;

    // 0x142a8f4a3: xor r11, rdi
    r11 = t116;

    // 0x142a8f4b0: add r8, r11
    r8 = t117;

    // 0x142a8f4bd: mov rdx, rbx
    rdx = v5000;

    // 0x142a8f4c0: xor rdx, rax
    rdx = t118;

    // 0x142a8f4c3: imul rdx, rax
    rdx = t119;

    // 0x142a8f4c7: mov rcx, rdx
    rcx = v5088;

    // 0x142a8f4ca: shr rcx, 0x3c
    rcx = t120;

    // 0x142a8f4ce: mov r10, rdx
    r10 = v5088;

    // 0x142a8f4d1: shr r10, 0x20
    r10 = t121;

    // 0x142a8f4d5: shr r10, cl
    r10 = t122;

    // 0x142a8f4d8: xor r10, rdx
    r10 = t123;

    // 0x142a8f4db: imul r10, rax
    r10 = t124;

    // 0x142a8f4df: xor r10, rdi
    r10 = t125;

    // 0x142a8f4ec: xor rdx, r10
    rdx = t126;

    // 0x142a8f4f9: mov r10, rbx
    r10 = v5000;

    // 0x142a8f4fc: xor r10, rax
    r10 = t127;

    // 0x142a8f4ff: imul r10, rax
    r10 = t128;

    // 0x142a8f503: mov rcx, r10
    rcx = v5155;

    // 0x142a8f506: shr rcx, 0x3c
    rcx = t129;

    // 0x142a8f50a: mov r11, r10
    r11 = v5155;

    // 0x142a8f50d: shr r11, 0x20
    r11 = t130;

    // 0x142a8f511: shr r11, cl
    r11 = t131;

    // 0x142a8f514: xor r11, r10
    r11 = t132;

    // 0x142a8f517: imul r11, rax
    r11 = t133;

    // 0x142a8f51b: xor r11, rdi
    r11 = t134;

    // 0x142a8f528: xor rcx, r11
    rcx = t135;

    // 0x142a8f52d: or rcx, rdx
    rcx = t136;

    // 0x142a8f530: sete al
    rax = t137;

    // 0x142a8f53d: mov r10, rbx
    r10 = v5000;

    // 0x142a8f540: xor r10, rdx
    r10 = t138;

    // 0x142a8f543: imul r10, rdx
    r10 = t139;

    // 0x142a8f547: mov rcx, r10
    rcx = v5238;

    // 0x142a8f54a: shr rcx, 0x3c
    rcx = t140;

    // 0x142a8f54e: mov r11, r10
    r11 = v5238;

    // 0x142a8f551: shr r11, 0x20
    r11 = t141;

    // 0x142a8f555: shr r11, cl
    r11 = t142;

    // 0x142a8f562: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2805;

    // 0x142a8f56a: xor r11, r10
    r11 = t143;

    // 0x142a8f56d: imul r11, rdx
    r11 = t144;

    // 0x142a8f571: xor r11, rdi
    r11 = t145;

    // 0x142a8f583: sete dl
    rdx = t146;

    // 0x142a8f586: and edx, eax
    rdx = t147;

    // 0x142a8f588: imul rdx, r8
    rdx = t148;

    // 0x142a8f58f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2936;

    // 0x142a8f5a3: sub r11, rdx
    r11 = t149;

    // 0x142a8f5a6: add r11, 0x5390e
    r11 = t150;

    // 0x142a8f5ad: imul r11, rax
    r11 = v5363;

    // 0x142a8f5b1: add r11, rdx
    r11 = t151;

    // 0x142a8f5be: mov rdx, r12
    rdx = v4182;

    // 0x142a8f5c1: xor rdx, rax
    rdx = t152;

    // 0x142a8f5c4: imul rdx, rax
    rdx = t153;

    // 0x142a8f5c8: mov rcx, rdx
    rcx = v5394;

    // 0x142a8f5cb: shr rcx, 0x3c
    rcx = t154;

    // 0x142a8f5cf: mov rsi, rdx
    rsi = v5394;

    // 0x142a8f5d2: shr rsi, 0x20
    rsi = t155;

    // 0x142a8f5d6: shr rsi, cl
    rsi = t156;

    // 0x142a8f5d9: xor rsi, rdx
    rsi = t157;

    // 0x142a8f5dc: imul rsi, rax
    rsi = t158;

    // 0x142a8f5e0: xor rsi, r14
    rsi = t159;

    // 0x142a8f5e7: mov rax, rsi
    rax = v5434;

    // 0x142a8f5ea: sub rax, r11
    rax = t160;

    // 0x142a8f5f7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2792;

    // 0x142a8f5fe: xor rsi, rdx
    rsi = v5462;

    // 0x142a8f605: mov rcx, rsi
    rcx = v5473;

    // 0x142a8f60c: mov r8, rsi
    r8 = v5473;

    // 0x142a8f620: add r15, rax
    r15 = t161;

    // 0x142a8f635: mov rsi, rdi
    rsi = v5333;

    // 0x142a8f638: and r13d, esi
    r13 = t162;

    // 0x142a8f642: imul r15, r13
    r15 = t163;

    // 0x142a8f646: mov rcx, r8
    rcx = v5523;

    // 0x142a8f649: sub rcx, r11
    rcx = t164;

    // 0x142a8f64c: sub rcx, r15
    rcx = t165;

    // 0x142a8f659: add rax, rcx
    rax = t166;

    // 0x142a8f672: mov r10, rbx
    r10 = v5269;

    // 0x142a8f675: xor r10, rsi
    r10 = t167;

    // 0x142a8f678: imul r10, rsi
    r10 = t168;

    // 0x142a8f67c: mov rcx, r10
    rcx = v5621;

    // 0x142a8f67f: shr rcx, 0x3c
    rcx = t169;

    // 0x142a8f683: mov r14, r10
    r14 = v5621;

    // 0x142a8f686: shr r14, 0x20
    r14 = t170;

    // 0x142a8f68a: shr r14, cl
    r14 = t171;

    // 0x142a8f69b: lea rcx, [r15 + rax]
    rcx = v5562;

    // 0x142a8f6a9: sub rbx, rcx
    rbx = t172;

    // 0x142a8f6ac: sub rbx, r11
    rbx = t173;

    // 0x142a8f6af: xor r14, r10
    r14 = t174;

    // 0x142a8f6b2: imul r14, rsi
    r14 = t175;

    // 0x142a8f6b6: xor r14, qword ptr [rbp - 0xe0]
    r14 = t176;

    // 0x142a8f6bd: mov rdx, r14
    rdx = v5705;

    // 0x142a8f6c0: sub rdx, r11
    rdx = t177;

    // 0x142a8f6c3: sub rdx, r15
    rdx = t178;

    // 0x142a8f6c6: sub rdx, rax
    rdx = v5722;

    // 0x142a8f6ce: sub rdx, rbx
    rdx = v5730;

    // 0x142a8f6db: add rax, rdx
    rax = t179;

    // 0x142a8f6de: add r11, qword ptr [rbp - 0xc0]
    r11 = t180;

    // 0x142a8f6e5: add r11, rcx
    r11 = t181;

    // 0x142a8f6e8: add r11, rbx
    r11 = v5768;

    // 0x142a8f6f5: add rcx, r11
    rcx = t182;

    // 0x142a8f6fd: add rcx, rax
    rcx = v5786;

    // 0x142a8f70a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4039;

    // 0x142a8f711: mov edx, edi
    rdx = t183;

    // 0x142a8f713: and edx, r15d
    rdx = t184;

    // 0x142a8f71b: mov ecx, edi
    rcx = t185;

    // 0x142a8f71d: and ecx, eax
    rcx = t186;

    // 0x142a8f71f: add ecx, ecx
    rcx = t187;

    // 0x142a8f721: add eax, edi
    rax = t188;

    // 0x142a8f723: and eax, r15d
    rax = t189;

    // 0x142a8f726: neg ecx
    rcx = t190;

    // 0x142a8f728: lea esi, [rdi + rcx]
    rsi = t191;

    // 0x142a8f72b: add esi, 0x13d752
    rsi = t192;

    // 0x142a8f731: and esi, r15d
    rsi = t193;

    // 0x142a8f734: mov r11, rdi
    r11 = v5819;

    // 0x142a8f737: shr r11, 0x16
    r11 = t194;

    // 0x142a8f73b: mov ebx, r11d
    rbx = t195;

    // 0x142a8f73e: and ebx, r15d
    rbx = t196;

    // 0x142a8f741: mov r13, rdi
    r13 = v5819;

    // 0x142a8f744: shr r13, 0x15
    r13 = t197;

    // 0x142a8f748: and r13d, 0x33a762
    r13 = t198;

    // 0x142a8f753: seta cl
    rcx = t199;

    // 0x142a8f758: adc r11d, 0x39d3b1
    r11 = t200;

    // 0x142a8f75f: mov eax, r11d
    rax = t200;

    // 0x142a8f762: sub eax, r13d
    rax = t201;

    // 0x142a8f765: sub eax, ecx
    rax = t202;

    // 0x142a8f767: mov edx, eax
    rdx = t202;

    // 0x142a8f769: shl rax, 0x16
    rax = t203;

    // 0x142a8f76d: or rsi, rax
    rsi = t204;

    // 0x142a8f770: and edx, r15d
    rdx = t205;

    // 0x142a8f773: and r11d, r15d
    r11 = t206;

    // 0x142a8f776: mov r15, rdi
    r15 = v5819;

    // 0x142a8f779: shr r15, 0x2c
    r15 = t207;

    // 0x142a8f77d: mov rax, rdi
    rax = v5819;

    // 0x142a8f780: shr rax, 0x2b
    rax = t208;

    // 0x142a8f784: and eax, 0x52ad
    rax = t209;

    // 0x142a8f78f: seta r10b
    r10 = t210;

    // 0x142a8f79d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4935;

    // 0x142a8f7a8: or r13d, ecx
    r13 = t211;

    // 0x142a8f7ab: neg r13d
    r13 = t212;

    // 0x142a8f7b7: sete dl
    rdx = t213;

    // 0x142a8f7ba: and edx, ecx
    rdx = t214;

    // 0x142a8f7bc: or edx, r10d
    rdx = t215;

    // 0x142a8f7bf: add edx, eax
    rdx = t216;

    // 0x142a8f7c4: adc r15d, 0
    r15 = t217;

    // 0x142a8f7c8: sub r15d, edx
    r15 = t218;

    // 0x142a8f7d5: and rcx, rsi
    rcx = t219;

    // 0x142a8f7d8: add r15d, 0x82956
    r15 = t220;

    // 0x142a8f7df: shl r15, 0x2c
    r15 = t221;

    // 0x142a8f7e3: or rcx, r15
    rcx = t222;

    // 0x142a8f7f0: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2818;

    // 0x142a8f804: xor rax, rdi
    rax = t223;

    // 0x142a8f807: sub rax, rcx
    rax = t224;

    // 0x142a8f80a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5335;

    // 0x142a8f80e: imul rax, rdi
    rax = v6225;

    // 0x142a8f812: add rax, rcx
    rax = t225;

    // 0x142a8f81f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3961;

    // 0x142a8f826: imul rcx, rsi
    rcx = t226;

    // 0x142a8f82a: sub rcx, rax
    rcx = t227;

    // 0x142a8f82d: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5544;

    // 0x142a8f834: imul rcx, r11
    rcx = t228;

    // 0x142a8f838: sub rsi, rax
    rsi = t229;

    // 0x142a8f83b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4078;

    // 0x142a8f842: sub rdx, rax
    rdx = t230;

    // 0x142a8f845: add rax, rcx
    rax = t231;

    // 0x142a8f848: sub rsi, rcx
    rsi = t232;

    // 0x142a8f84b: sub rdx, rcx
    rdx = t233;

    // 0x142a8f84e: mov rcx, rsi
    rcx = v6295;

    // 0x142a8f851: mov r8, qword ptr [rbp - 0x28]
    r8 = v5652;

    // 0x142a8f859: add rax, rcx
    rax = v6287;

    // 0x142a8f85c: sub rdx, rcx
    rdx = v6303;

    // 0x142a8f85f: sub rsi, rcx
    rsi = v6295;

    // 0x142a8f862: mov r15, qword ptr [rbp - 0x50]
    r15 = v3784;

    // 0x142a8f86a: add rax, rdx
    rax = v6319;

    // 0x142a8f86d: mov rcx, rsi
    rcx = v6335;

    // 0x142a8f870: sub rcx, rdx
    rcx = v6357;

    // 0x142a8f873: mov r10, qword ptr [rbp - 0x10]
    r10 = v3840;

    // 0x142a8f87b: add rcx, rax
    rcx = v6349;

    // 0x142a8f87e: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x142a8f882: mov rax, qword ptr [rbp - 0x38]
    rax = v5798;

    // 0x142a8f88e: mov rax, qword ptr [rbp - 0x40]
    rax = v4597;

    // 0x142a8f892: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3974;

    // 0x142a8f896: sub rax, rsi
    rax = t234;

    // 0x142a8f899: imul rax, rdi
    rax = v6411;

    // 0x142a8f8a7: imul rcx, rsi
    rcx = t235;

    // 0x142a8f8b5: imul rdx, rsi
    rdx = t236;

    // 0x142a8f8b9: add rsi, rax
    rsi = t237;

    // 0x142a8f8bc: sub rcx, rax
    rcx = t238;

    // 0x142a8f8bf: imul rcx, r11
    rcx = t239;

    // 0x142a8f8c3: add rax, rcx
    rax = t240;

    // 0x142a8f8c6: add rcx, rsi
    rcx = t241;

    // 0x142a8f8c9: sub rdx, rax
    rdx = t242;

    // 0x142a8f8cc: mov r9, r8
    r9 = v6313;

    // 0x142a8f8d3: add rax, rdx
    rax = v6455;

    // 0x142a8f8d6: add rcx, rdx
    rcx = v6463;

    // 0x142a8f8d9: mov rdx, r10
    rdx = v6367;

    // 0x142a8f8dc: or rdx, r15
    rdx = v6343;

    // 0x142a8f8e3: neg rax
    rax = t243;

    // 0x142a8f8ea: add rcx, rax
    rcx = v6493;

    // 0x142a8f8ed: mov r8, r13
    r8 = v6381;

    // 0x142a8f8fe: mov r13, rbx
    r13 = v6199;

    // 0x142a8f904: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4000;

    // 0x142a8f90b: sub rcx, rdx
    rcx = t244;

    // 0x142a8f918: add rax, rcx
    rax = t245;

    // 0x142a8f926: or rcx, r10
    rcx = v6367;

    // 0x142a8f929: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2887;

    // 0x142a8f930: or rsi, rcx
    rsi = v6605;

    // 0x142a8f933: imul rsi, rax
    rsi = v6577;

    // 0x142a8f944: add rsi, rdi
    rsi = t246;

    // 0x142a8f94b: mov r10, r8
    r10 = v6541;

    // 0x142a8f95b: mov rax, qword ptr [rbp - 0xf8]
    rax = v4026;

    // 0x142a8f962: sub rax, rdx
    rax = t247;

    // 0x142a8f96f: add rsi, rax
    rsi = t248;

    // 0x142a8f972: mov r8, qword ptr [rbp - 0x100]
    r8 = v3799;

    // 0x142a8f979: or r8, r9
    r8 = v6479;

    // 0x142a8f97c: or r8, rcx
    r8 = v6598;

    // 0x142a8f98c: or r8, r11
    r8 = v6263;

    // 0x142a8f98f: mov r13, r11
    r13 = v6263;

    // 0x142a8f992: imul rsi, r8
    rsi = t249;

    // 0x142a8f996: mov r9, r8
    r9 = v6704;

    // 0x142a8f999: add rcx, rsi
    rcx = t250;

    // 0x142a8f9ad: mov rsi, r12
    rsi = v4182;

    // 0x142a8f9b0: xor rsi, rdx
    rsi = t251;

    // 0x142a8f9b3: imul rsi, rdx
    rsi = t252;

    // 0x142a8f9b7: mov rcx, rsi
    rcx = v6749;

    // 0x142a8f9ba: shr rcx, 0x3c
    rcx = t253;

    // 0x142a8f9be: mov r10, rsi
    r10 = v6749;

    // 0x142a8f9c1: shr r10, 0x20
    r10 = t254;

    // 0x142a8f9c5: shr r10, cl
    r10 = t255;

    // 0x142a8f9c8: xor r10, rsi
    r10 = t256;

    // 0x142a8f9cb: imul r10, rdx
    r10 = t257;

    // 0x142a8f9d9: xor r12, rdx
    r12 = t258;

    // 0x142a8f9dc: imul r12, rdx
    r12 = t259;

    // 0x142a8f9e0: mov rcx, r12
    rcx = v6798;

    // 0x142a8f9e3: shr rcx, 0x3c
    rcx = t260;

    // 0x142a8f9e7: mov rsi, r12
    rsi = v6798;

    // 0x142a8f9ea: shr rsi, 0x20
    rsi = t261;

    // 0x142a8f9ee: shr rsi, cl
    rsi = t262;

    // 0x142a8f9f1: xor rsi, r12
    rsi = t263;

    // 0x142a8f9f4: imul rsi, rdx
    rsi = t264;

    // 0x142a8f9f8: xor rsi, r10
    rsi = t265;

    // 0x142a8fa05: xor rcx, rsi
    rcx = t266;

    // 0x142a8fa12: add r11, rcx
    r11 = t267;

    // 0x142a8fa15: mov r12, qword ptr [rbp - 0x68]
    r12 = v2805;

    // 0x142a8fa19: mov rsi, r12
    rsi = v6864;

    // 0x142a8fa26: and rsi, rax
    rsi = t268;

    // 0x142a8fa29: lea r10, [r11 + r12]
    r10 = t269;

    // 0x142a8fa2d: and r10, rax
    r10 = t270;

    // 0x142a8fa3a: mov r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x142a8fa4f: mov rbx, r8
    rbx = v6888;

    // 0x142a8fa56: mov rax, qword ptr [rbp - 0x108]
    rax = v4093;

    // 0x142a8fa5d: add rax, rbx
    rax = v6902;

    // 0x142a8fa60: imul rax, qword ptr [rbp - 0x18]
    rax = v6904;

    // 0x142a8fa65: add rdx, rax
    rdx = v6912;

    // 0x142a8fa68: sub rbx, rax
    rbx = t271;

    // 0x142a8fa6b: mov r15, r12
    r15 = v6864;

    // 0x142a8fa6e: shr r15, 0x22
    r15 = t272;

    // 0x142a8fa72: shr r11, 0x22
    r11 = t273;

    // 0x142a8fa79: adc r11d, r15d
    r11 = t274;

    // 0x142a8fa7c: shl r11, 0x22
    r11 = t275;

    // 0x142a8fa80: or r11, r10
    r11 = t276;

    // 0x142a8fa8d: imul r10, r11
    r10 = t277;

    // 0x142a8fa91: add r10, rbx
    r10 = t278;

    // 0x142a8faa9: mov r15, r13
    r15 = v6711;

    // 0x142a8faac: imul r10, r13
    r10 = t279;

    // 0x142a8fab0: add rax, r10
    rax = t280;

    // 0x142a8fab3: sub rsi, rax
    rsi = t281;

    // 0x142a8fab6: sub rcx, rax
    rcx = t281;

    // 0x142a8fab9: add r10, rdx
    r10 = t282;

    // 0x142a8fabc: mov r8, qword ptr [rbp - 0x28]
    r8 = v5652;

    // 0x142a8fac4: sub rcx, rsi
    rcx = v7032;

    // 0x142a8fac7: add r10, rsi
    r10 = v7040;

    // 0x142a8facf: add r10, rcx
    r10 = v7062;

    // 0x142a8fad2: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x142a8fadd: imul r9, qword ptr [rbp - 0x120]
    r9 = t283;

    // 0x142a8fae5: add r9, qword ptr [rbp - 0x40]
    r9 = t284;

    // 0x142a8faf0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3933;

    // 0x142a8fafe: mov rcx, r8
    rcx = v7048;

    // 0x142a8fb21: add rdx, r12
    rdx = v6864;

    // 0x142a8fb24: sub rdi, r12
    rdi = t285;

    // 0x142a8fb27: add rdi, rsi
    rdi = v7157;

    // 0x142a8fb2f: add rdx, rdi
    rdx = v7149;

    // 0x142a8fb32: sub rsi, rdi
    rsi = v7145;

    // 0x142a8fb3a: add rsi, rdx
    rsi = v7177;

    // 0x142a8fb44: mov ecx, dword ptr [rbp - 0x7c]
    rcx = t286;

    // 0x142a8fb47: and cl, byte ptr [rbp - 2]
    rcx = t287;

    // 0x142a8fb4a: mov rax, qword ptr [rbp - 0x90]
    rax = v2917;

    // 0x142a8fb51: and cl, al
    rcx = t288;

    // 0x142a8fb53: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2818;

    // 0x142a8fb59: or rax, qword ptr [rbp - 0xb0]
    rax = v2966;

    // 0x142a8fb63: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3583;

    // 0x142a8fb78: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3384;

    // 0x142a8fb81: or rdx, rax
    rdx = v7244;

    // 0x142a8fb84: or rdx, rsi
    rdx = v7255;

    // 0x142a8fb87: mov rax, qword ptr [rbp - 0x60]
    rax = v4314;

    // 0x142a8fb8b: or rax, rdx
    rax = v7303;

    // 0x142a8fb8e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4512;

    // 0x142a8fb95: or rdx, qword ptr [rbp - 0x118]
    rdx = t289;

    // 0x142a8fb9c: or rdx, rax
    rdx = t290;

    // 0x142a8fba9: imul rcx, rdx
    rcx = t291;

    // 0x142a8fbad: mov rax, rdx
    rax = v7321;

    // 0x142a8fbba: mul rdx
    rax = t292;
    rdx = t293;

    // 0x142a8fbbd: add rdx, rcx
    rdx = t294;

    // 0x142a8fbca: add rax, rcx
    rax = t295;

    // 0x142a8fbd7: adc rcx, rdx
    rcx = t296;

    // 0x142a8fbda: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4065;

    // 0x142a8fbe5: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4052;

    // 0x142a8fbf3: add rdx, rsi
    rdx = v7379;

    // 0x142a8fbf6: add rdx, rcx
    rdx = v7373;

    // 0x142a8fc11: mov rcx, rdi
    rcx = v7235;

    // 0x142a8fc1d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4078;

    // 0x142a8fc24: mov rbx, r10
    rbx = v7452;

    // 0x142a8fc27: and rbx, 0xffffffffffffff00
    rbx = t297;

    // 0x142a8fc2e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3987;

    // 0x142a8fc35: sub rbx, rdx
    rbx = t298;

    // 0x142a8fc3b: add rbx, rcx
    rbx = t299;

    // 0x142a8fc3e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5335;

    // 0x142a8fc42: imul rbx, r13
    rbx = v7475;

    // 0x142a8fc46: add rbx, rdx
    rbx = t300;

    // 0x142a8fc53: imul rcx, r13
    rcx = v7497;

    // 0x142a8fc61: imul r13, rdx
    r13 = v7503;

    // 0x142a8fc6f: imul rsi, r10
    rsi = t301;

    // 0x142a8fc73: sub r10, rbx
    r10 = t302;

    // 0x142a8fc84: imul rdx, r15
    rdx = t303;

    // 0x142a8fc88: imul r15, r10
    r15 = t304;

    // 0x142a8fc8c: sub rsi, rbx
    rsi = t305;

    // 0x142a8fc8f: add rbx, r15
    rbx = t306;

    // 0x142a8fc92: sub rsi, r15
    rsi = t307;

    // 0x142a8fc95: sub r10, r15
    r10 = t308;

    // 0x142a8fc98: mov r15, r8
    r15 = v7048;

    // 0x142a8fc9f: add rbx, rsi
    rbx = v7543;

    // 0x142a8fca2: sub r10, rsi
    r10 = v7559;

    // 0x142a8fcaa: add r10, rbx
    r10 = v7573;

    // 0x142a8fcb4: mov r8, qword ptr [rbp - 0x58]
    r8 = v5434;

    // 0x142a8fcb8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5523;

    // 0x142a8fcbf: sub rsi, r8
    rsi = t309;

    // 0x142a8fccc: add r9, rsi
    r9 = t310;

    // 0x142a8fcd3: lea r10, [r8 + r9]
    r10 = v7612;

    // 0x142a8fcd7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3948;

    // 0x142a8fcde: add r8, rdi
    r8 = t311;

    // 0x142a8fce1: lea rsi, [r10 + rdi]
    rsi = t312;

    // 0x142a8fce5: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4013;

    // 0x142a8fcf2: sub rbx, rsi
    rbx = t313;

    // 0x142a8fd02: add rsi, rbx
    rsi = t314;

    // 0x142a8fd05: sub r14, r10
    r14 = t315;

    // 0x142a8fd08: mov r10, qword ptr [rbp - 0x50]
    r10 = v3784;

    // 0x142a8fd10: sub r14, rsi
    r14 = v7696;

    // 0x142a8fd1d: add rax, r14
    rax = t316;

    // 0x142a8fd20: add r8, r9
    r8 = v7642;

    // 0x142a8fd23: add r8, rsi
    r8 = v7728;

    // 0x142a8fd30: add rsi, r8
    rsi = t317;

    // 0x142a8fd33: mov r8, qword ptr [rbp - 0x10]
    r8 = v3840;

    // 0x142a8fd3b: add rsi, rax
    rsi = v7746;

    // 0x142a8fd59: mov rdi, r13
    rdi = v7505;

    // 0x142a8fd5c: sub rdi, rdx
    rdi = t318;

    // 0x142a8fd69: add rax, rdi
    rax = t319;

    // 0x142a8fd70: sub rdi, rax
    rdi = v7802;

    // 0x142a8fd7d: add rsi, rdi
    rsi = t320;

    // 0x142a8fd84: sub rdi, rsi
    rdi = v7824;

    // 0x142a8fd87: add rdi, r12
    rdi = t321;

    // 0x142a8fd8e: add rcx, rdx
    rcx = t322;

    // 0x142a8fd91: add rcx, rax
    rcx = v7866;

    // 0x142a8fd94: add rcx, rsi
    rcx = v7874;

    // 0x142a8fd97: add rcx, rdi
    rcx = v7882;

    // 0x142a8fda4: add rax, rcx
    rax = t323;

    // 0x142a8fda7: add rax, qword ptr [rbp - 0x38]
    rax = t324;

    // 0x142a8fdab: mov r12, r11
    r12 = v7082;

    // 0x142a8fdb5: pop rbp
    rbp = v2057;

    // 0x14041ca1c: mov rsp, r12
    rsp = v7916;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6373;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6533;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6628;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6719;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7074;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7099;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7118;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7197;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7593;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004f02e: mov r15, r9
    r15 = v7974;

    // 0x14004f031: mov r14, r8
    r14 = v7950;

    // 0x14004f034: mov ebx, edx
    rbx = t325;

    // 0x14004f036: mov rdi, rcx
    rdi = v7944;

    // 0x14004f039: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5269;

    // 0x14004f05f: mov rdx, rcx
    rdx = v7944;

    // 0x14004f062: imul rdx, rax
    rdx = t326;

    // 0x14004f066: mov r13, rdx
    r13 = v8145;

    // 0x14004f069: shr r13, 0x20
    r13 = t327;

    // 0x14004f06d: mov rcx, rdx
    rcx = v8145;

    // 0x14004f070: shr rcx, 0x3c
    rcx = t328;

    // 0x14004f074: shr r13, cl
    r13 = t329;

    // 0x14004f077: movabs rbp, 0x35240ca0d0e0dfab
    rbp = 0x35240ca0d0e0dfab;

    // 0x14004f081: movabs r11, 0xffffffffffff
    r11 = 0xffffffffffff;

    // 0x14004f08b: xor r13, rdx
    r13 = t330;

    // 0x14004f08e: imul r13, rax
    r13 = t331;

    // 0x14004f092: xor r13, rdi
    r13 = t332;

    // 0x14004f095: mov r12, qword ptr [r8 + 8]
    r12 = v4597;

    // 0x14004f170: imul rax, r13
    rax = t333;

    // 0x14004f17b: neg rax
    rax = t334;

    // 0x14004f18c: imul rax, r13
    rax = t335;

    // 0x14004f197: neg rax
    rax = t336;

    // 0x14004f19a: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x14004f19e: mov rax, r13
    rax = v8189;

    // 0x14004f1a1: imul rax, rbp
    rax = t337;

    // 0x14004f1a5: mov r8, rdi
    r8 = v8133;

    // 0x14004f1a8: xor r8, r9
    r8 = t338;

    // 0x14004f1ab: xor r8, rax
    r8 = t339;

    // 0x14004f1ae: mov r9, rcx
    r9 = v8223;

    // 0x14004f1b1: and r9, r11
    r9 = 0x0;

    // 0x14004f1b4: shr rcx, 0x30
    rcx = 0x0;

    // 0x14004f1b8: mov rax, r13
    rax = v8189;

    // 0x14004f1bb: imul rax, r10
    rax = t340;

    // 0x14004f1c6: sub r10, rax
    r10 = t341;

    // 0x14004f1c9: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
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
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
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
    *(uint8_t*)0x7fff001fee97 = t356;
    *(uint8_t*)0x7fff001fee96 = t357;
    *(uint8_t*)0x7fff001fee95 = t358;
    *(uint8_t*)0x7fff001fee94 = t359;
    *(uint8_t*)0x7fff001fee93 = t360;
    *(uint8_t*)0x7fff001fee92 = t361;
    *(uint8_t*)0x7fff001fee91 = t362;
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
    *(uint8_t*)0x7fff001feecf = t363;
    *(uint8_t*)0x7fff001feece = t364;
    *(uint8_t*)0x7fff001feecd = t365;
    *(uint8_t*)0x7fff001feecc = t366;
    *(uint8_t*)0x7fff001feecb = t367;
    *(uint8_t*)0x7fff001feeca = t368;
    *(uint8_t*)0x7fff001feec9 = t369;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t384;
    *(uint8_t*)0x7fff001fef3e = t385;
    *(uint8_t*)0x7fff001fef3d = t386;
    *(uint8_t*)0x7fff001fef3c = t387;
    *(uint8_t*)0x7fff001fef3b = t388;
    *(uint8_t*)0x7fff001fef3a = t389;
    *(uint8_t*)0x7fff001fef39 = t390;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t391;
    *(uint8_t*)0x7fff001fef46 = t392;
    *(uint8_t*)0x7fff001fef45 = t393;
    *(uint8_t*)0x7fff001fef44 = t394;
    *(uint8_t*)0x7fff001fef43 = t395;
    *(uint8_t*)0x7fff001fef42 = t396;
    *(uint8_t*)0x7fff001fef41 = t397;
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
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048ba35: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a9c6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a9c7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a8ed37: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a8ed4a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x142a8ed59: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x142a8ed7f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x142a8ed9f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x946974fb5e76c9cb;

    // 0x142a8eda5: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2887;

    // 0x142a8edb8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x946974fb5e76c9cc;

    // 0x142a8edca: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc4beb0fcab94954;

    // 0x142a8edd0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2936;

    // 0x142a8ede0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc4beb0fcab94953;

    // 0x142a8ede9: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2966;

    // 0x142a8ee22: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3023;

    // 0x142a8eeb4: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3206;

    // 0x142a8eebc: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3224;

    // 0x142a8eecd: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x2e;
    *(uint8_t*)0x7fff001fedee = 0xf5;
    *(uint8_t*)0x7fff001feded = 0xaf;
    *(uint8_t*)0x7fff001fedec = 0xe8;
    *(uint8_t*)0x7fff001fedeb = 0x78;
    *(uint8_t*)0x7fff001fedea = 0xab;
    *(uint8_t*)0x7fff001fede9 = 0x40;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x142a8eed4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3254;

    // 0x142a8eee5: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3049;

    // 0x142a8ef00: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2684d79a02eeb2d;

    // 0x142a8ef06: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x142a8ef0c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3347;

    // 0x142a8ef1e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x36ecd42f0dacfb0e;

    // 0x142a8ef24: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3384;

    // 0x142a8ef3b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2cf864772a30b120;

    // 0x142a8ef42: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142a8ef91: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x142a8efa9: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2917;

    // 0x142a8efc6: cmp r12, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x142a8efcd: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3583;

    // 0x142a8f006: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t434;
    *(uint8_t*)0x7fff001fed56 = t435;
    *(uint8_t*)0x7fff001fed55 = t436;
    *(uint8_t*)0x7fff001fed54 = t437;
    *(uint8_t*)0x7fff001fed53 = t438;
    *(uint8_t*)0x7fff001fed52 = t439;
    *(uint8_t*)0x7fff001fed51 = t440;
    *(uint64_t*)0x7fff001fed50 = v3564;

    // 0x142a8f017: cmp r12, rax
    *(bytes<0>*)<sym> = t441;

    // 0x142a8f01d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t442;
    *(uint8_t*)0x7fff001fee2e = t442;

    // 0x142a8f04c: mov ecx, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x142a8f062: cmp r12, rax
    *(bytes<0>*)<sym> = t444;

    // 0x142a8f069: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t445;
    *(uint32_t*)0x7fff001fedb4 = t446;

    // 0x142a8f070: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3784;

    // 0x142a8f07e: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3799;

    // 0x142a8f094: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3840;

    // 0x142a8f0e9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t447;
    *(uint8_t*)0x7fff001fed16 = t448;
    *(uint8_t*)0x7fff001fed15 = t449;
    *(uint8_t*)0x7fff001fed14 = t450;
    *(uint8_t*)0x7fff001fed13 = t451;
    *(uint8_t*)0x7fff001fed12 = t452;
    *(uint8_t*)0x7fff001fed11 = t453;
    *(uint64_t*)0x7fff001fed10 = v3914;

    // 0x142a8f0f8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3933;

    // 0x142a8f102: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x4c;
    *(uint8_t*)0x7fff001fed76 = 0x59;
    *(uint8_t*)0x7fff001fed75 = 0x1a;
    *(uint8_t*)0x7fff001fed74 = 0x83;
    *(uint8_t*)0x7fff001fed73 = 0xd6;
    *(uint8_t*)0x7fff001fed72 = 0xc4;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3948;

    // 0x142a8f10d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t454;
    *(uint8_t*)0x7fff001fed4e = t455;
    *(uint8_t*)0x7fff001fed4d = t456;
    *(uint8_t*)0x7fff001fed4c = t457;
    *(uint8_t*)0x7fff001fed4b = t458;
    *(uint8_t*)0x7fff001fed4a = t459;
    *(uint8_t*)0x7fff001fed49 = t460;
    *(uint64_t*)0x7fff001fed48 = v3961;

    // 0x142a8f118: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v3974;

    // 0x142a8f120: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3987;

    // 0x142a8f12b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t468;
    *(uint8_t*)0x7fff001fedae = t469;
    *(uint8_t*)0x7fff001fedad = t470;
    *(uint8_t*)0x7fff001fedac = t471;
    *(uint8_t*)0x7fff001fedab = t472;
    *(uint8_t*)0x7fff001fedaa = t473;
    *(uint8_t*)0x7fff001feda9 = t474;
    *(uint64_t*)0x7fff001feda8 = v4000;

    // 0x142a8f139: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v4013;

    // 0x142a8f147: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t475;
    *(uint8_t*)0x7fff001fed3e = t476;
    *(uint8_t*)0x7fff001fed3d = t477;
    *(uint8_t*)0x7fff001fed3c = t478;
    *(uint8_t*)0x7fff001fed3b = t479;
    *(uint8_t*)0x7fff001fed3a = t480;
    *(uint8_t*)0x7fff001fed39 = t481;
    *(uint64_t*)0x7fff001fed38 = v4026;

    // 0x142a8f155: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t482;
    *(uint8_t*)0x7fff001fed5e = t483;
    *(uint8_t*)0x7fff001fed5d = t484;
    *(uint8_t*)0x7fff001fed5c = t485;
    *(uint8_t*)0x7fff001fed5b = t486;
    *(uint8_t*)0x7fff001fed5a = t487;
    *(uint8_t*)0x7fff001fed59 = t488;
    *(uint64_t*)0x7fff001fed58 = v4039;

    // 0x142a8f163: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4052;

    // 0x142a8f171: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4065;

    // 0x142a8f17f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t489;
    *(uint8_t*)0x7fff001fed96 = t490;
    *(uint8_t*)0x7fff001fed95 = t491;
    *(uint8_t*)0x7fff001fed94 = t492;
    *(uint8_t*)0x7fff001fed93 = t493;
    *(uint8_t*)0x7fff001fed92 = t494;
    *(uint8_t*)0x7fff001fed91 = t495;
    *(uint64_t*)0x7fff001fed90 = v4078;

    // 0x142a8f18e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t496;
    *(uint8_t*)0x7fff001fed2e = t497;
    *(uint8_t*)0x7fff001fed2d = t498;
    *(uint8_t*)0x7fff001fed2c = t499;
    *(uint8_t*)0x7fff001fed2b = t500;
    *(uint8_t*)0x7fff001fed2a = t501;
    *(uint8_t*)0x7fff001fed29 = t502;
    *(uint64_t*)0x7fff001fed28 = v4093;

    // 0x142a8f1ca: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a8f1cd: adc r12d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x142a8f244: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4314;

    // 0x142a8f28a: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4401;

    // 0x142a8f2d9: cmp r11, rax
    *(bytes<0>*)<sym> = t504;

    // 0x142a8f2df: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4512;

    // 0x142a8f2ea: and r13d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x142a8f323: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v4597;

    // 0x142a8f32f: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x7f;
    *(uint8_t*)0x7fff001ff04c = 0xff;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x1f;
    *(uint8_t*)0x7fff001ff049 = 0xf0;
    *(uint64_t*)0x7fff001ff048 = v4597;

    // 0x142a8f34b: mov qword ptr [r15 + rax], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x7f;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x1f;
    *(uint8_t*)0x7fff001ff041 = 0xf0;
    *(uint64_t*)0x7fff001ff040 = v4597;

    // 0x142a8f43a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x4;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v4935;

    // 0x142a8f566: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff027 = t506;
    *(uint8_t*)0x7fff001ff026 = t507;
    *(uint8_t*)0x7fff001ff025 = t508;
    *(uint8_t*)0x7fff001ff024 = t509;
    *(uint8_t*)0x7fff001ff023 = t510;
    *(uint8_t*)0x7fff001ff022 = t511;
    *(uint8_t*)0x7fff001ff021 = t512;
    *(uint64_t*)0x7fff001ff020 = v5269;

    // 0x142a8f580: cmp r11, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x142a8f586: and edx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x142a8f595: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5335;

    // 0x142a8f5e3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t515;
    *(uint8_t*)0x7fff001fedde = t516;
    *(uint8_t*)0x7fff001feddd = t517;
    *(uint8_t*)0x7fff001feddc = t518;
    *(uint8_t*)0x7fff001feddb = t519;
    *(uint8_t*)0x7fff001fedda = t520;
    *(uint8_t*)0x7fff001fedd9 = t521;
    *(uint64_t*)0x7fff001fedd8 = v5434;

    // 0x142a8f62e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x38;
    *(uint8_t*)0x7fff001fed46 = 0x5a;
    *(uint8_t*)0x7fff001fed45 = 0xdf;
    *(uint8_t*)0x7fff001fed44 = 0x4e;
    *(uint8_t*)0x7fff001fed43 = 0x4;
    *(uint8_t*)0x7fff001fed42 = 0x29;
    *(uint8_t*)0x7fff001fed41 = 0x78;
    *(uint64_t*)0x7fff001fed40 = v5523;

    // 0x142a8f638: and r13d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x142a8f63b: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t523;
    *(uint8_t*)0x7fff001fed6e = t524;
    *(uint8_t*)0x7fff001fed6d = t525;
    *(uint8_t*)0x7fff001fed6c = t526;
    *(uint8_t*)0x7fff001fed6b = t527;
    *(uint8_t*)0x7fff001fed6a = t528;
    *(uint8_t*)0x7fff001fed69 = t529;
    *(uint64_t*)0x7fff001fed68 = v5544;

    // 0x142a8f693: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5652;

    // 0x142a8f700: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v5798;

    // 0x142a8f711: mov edx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x142a8f713: and edx, r15d
    *(bytes<0>*)<sym> = t538;

    // 0x142a8f71b: mov ecx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x142a8f71d: and ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x142a8f71f: add ecx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x142a8f721: add eax, edi
    *(bytes<0>*)<sym> = t541;

    // 0x142a8f723: and eax, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x142a8f726: neg ecx
    *(bytes<0>*)<sym> = t543;

    // 0x142a8f728: lea esi, [rdi + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x142a8f72b: add esi, 0x13d752
    *(bytes<0>*)<sym> = t545;

    // 0x142a8f731: and esi, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x142a8f73b: mov ebx, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x142a8f73e: and ebx, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x142a8f748: and r13d, 0x33a762
    *(bytes<0>*)<sym> = t549;

    // 0x142a8f751: cmp esi, eax
    *(bytes<0>*)<sym> = t550;

    // 0x142a8f756: cmp eax, edx
    *(bytes<0>*)<sym> = t551;

    // 0x142a8f758: adc r11d, 0x39d3b1
    *(bytes<0>*)<sym> = t552;

    // 0x142a8f762: sub eax, r13d
    *(bytes<0>*)<sym> = t553;

    // 0x142a8f765: sub eax, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x142a8f770: and edx, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x142a8f773: and r11d, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x142a8f784: and eax, 0x52ad
    *(bytes<0>*)<sym> = t557;

    // 0x142a8f78c: cmp edx, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x142a8f7a4: mov qword ptr [rdx + r9], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xf0;
    *(uint64_t*)0x7fff001ff008 = v6068;

    // 0x142a8f7a8: or r13d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x142a8f7ab: neg r13d
    *(bytes<0>*)<sym> = t560;

    // 0x142a8f7b0: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = t561;

    // 0x142a8f7ba: and edx, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x142a8f7bc: or edx, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x142a8f7bf: add edx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x142a8f7c1: cmp r11d, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x142a8f7c4: adc r15d, 0
    *(bytes<0>*)<sym> = t566;

    // 0x142a8f7c8: sub r15d, edx
    *(bytes<0>*)<sym> = t567;

    // 0x142a8f7d8: add r15d, 0x82956
    *(bytes<0>*)<sym> = t568;

    // 0x142a8f886: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t569;
    *(uint8_t*)0x7fff001fee46 = t570;
    *(uint8_t*)0x7fff001fee45 = t571;
    *(uint8_t*)0x7fff001fee44 = t572;
    *(uint8_t*)0x7fff001fee43 = t573;
    *(uint8_t*)0x7fff001fee42 = t574;
    *(uint8_t*)0x7fff001fee41 = t575;
    *(uint64_t*)0x7fff001fee40 = v6383;

    // 0x142a8f88a: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v6373;

    // 0x142a8f8df: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6503;

    // 0x142a8f8f0: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t583;
    *(uint8_t*)0x7fff001fee76 = t584;
    *(uint8_t*)0x7fff001fee75 = t585;
    *(uint8_t*)0x7fff001fee74 = t586;
    *(uint8_t*)0x7fff001fee73 = t587;
    *(uint8_t*)0x7fff001fee72 = t588;
    *(uint8_t*)0x7fff001fee71 = t589;
    *(uint64_t*)0x7fff001fee70 = v6533;

    // 0x142a8f947: mov qword ptr [r8 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t590;
    *(uint8_t*)0x7fff001fee96 = t591;
    *(uint8_t*)0x7fff001fee95 = t592;
    *(uint8_t*)0x7fff001fee94 = t593;
    *(uint8_t*)0x7fff001fee93 = t594;
    *(uint8_t*)0x7fff001fee92 = t595;
    *(uint8_t*)0x7fff001fee91 = t596;
    *(uint64_t*)0x7fff001fee90 = v6628;

    // 0x142a8f99c: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t597;
    *(uint8_t*)0x7fff001fef2e = t598;
    *(uint8_t*)0x7fff001fef2d = t599;
    *(uint8_t*)0x7fff001fef2c = t600;
    *(uint8_t*)0x7fff001fef2b = t601;
    *(uint8_t*)0x7fff001fef2a = t602;
    *(uint8_t*)0x7fff001fef29 = t603;
    *(uint64_t*)0x7fff001fef28 = v6719;

    // 0x142a8fa76: cmp r10, rsi
    *(bytes<0>*)<sym> = t604;

    // 0x142a8fa79: adc r11d, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x142a8fad6: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t606;
    *(uint8_t*)0x7fff001fef36 = t607;
    *(uint8_t*)0x7fff001fef35 = t608;
    *(uint8_t*)0x7fff001fef34 = t609;
    *(uint8_t*)0x7fff001fef33 = t610;
    *(uint8_t*)0x7fff001fef32 = t611;
    *(uint8_t*)0x7fff001fef31 = t612;
    *(uint64_t*)0x7fff001fef30 = v7074;

    // 0x142a8fae9: mov qword ptr [r11 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t613;
    *(uint8_t*)0x7fff001fef46 = t614;
    *(uint8_t*)0x7fff001fef45 = t615;
    *(uint8_t*)0x7fff001fef44 = t616;
    *(uint8_t*)0x7fff001fef43 = t617;
    *(uint8_t*)0x7fff001fef42 = t618;
    *(uint8_t*)0x7fff001fef41 = t619;
    *(uint64_t*)0x7fff001fef40 = v7099;

    // 0x142a8faf7: mov qword ptr [r11 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7118;

    // 0x142a8fb3d: mov qword ptr [r11 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t620;
    *(uint8_t*)0x7fff001fef96 = t621;
    *(uint8_t*)0x7fff001fef95 = t622;
    *(uint8_t*)0x7fff001fef94 = t623;
    *(uint8_t*)0x7fff001fef93 = t624;
    *(uint8_t*)0x7fff001fef92 = t625;
    *(uint8_t*)0x7fff001fef91 = t626;
    *(uint64_t*)0x7fff001fef90 = v7197;

    // 0x142a8fb44: mov ecx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t446;

    // 0x142a8fbf9: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7396;

    // 0x142a8fc00: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7383;

    // 0x142a8fcad: mov qword ptr [r11 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t627;
    *(uint8_t*)0x7fff001fefb6 = t628;
    *(uint8_t*)0x7fff001fefb5 = t629;
    *(uint8_t*)0x7fff001fefb4 = t630;
    *(uint8_t*)0x7fff001fefb3 = t631;
    *(uint8_t*)0x7fff001fefb2 = t632;
    *(uint8_t*)0x7fff001fefb1 = t633;
    *(uint64_t*)0x7fff001fefb0 = v7593;

    // 0x142a8fd3e: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t634;
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint64_t*)0x7fff001fefd8 = v7760;

    // 0x142a8fd52: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7781;

    // 0x14041ca1f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x14041ca24;

    // 0x14041ca2c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x14041ca30;

    // 0x14004f01e: push r15
    *(uint8_t*)0x7fff001feff7 = t641;
    *(uint8_t*)0x7fff001feff6 = t642;
    *(uint8_t*)0x7fff001feff5 = t643;
    *(uint8_t*)0x7fff001feff4 = t644;
    *(uint8_t*)0x7fff001feff3 = t645;
    *(uint8_t*)0x7fff001feff2 = t646;
    *(uint8_t*)0x7fff001feff1 = t647;
    *(uint64_t*)0x7fff001feff0 = v7980;

    // 0x14004f020: push r14
    *(uint8_t*)0x7fff001fefef = t648;
    *(uint8_t*)0x7fff001fefee = t649;
    *(uint8_t*)0x7fff001fefed = t650;
    *(uint8_t*)0x7fff001fefec = t651;
    *(uint8_t*)0x7fff001fefeb = t652;
    *(uint8_t*)0x7fff001fefea = t653;
    *(uint8_t*)0x7fff001fefe9 = t654;
    *(uint64_t*)0x7fff001fefe8 = v7956;

    // 0x14004f022: push r13
    *(uint8_t*)0x7fff001fefe7 = t655;
    *(uint8_t*)0x7fff001fefe6 = t656;
    *(uint8_t*)0x7fff001fefe5 = t657;
    *(uint8_t*)0x7fff001fefe4 = t658;
    *(uint8_t*)0x7fff001fefe3 = t659;
    *(uint8_t*)0x7fff001fefe2 = t660;
    *(uint8_t*)0x7fff001fefe1 = t661;
    *(uint64_t*)0x7fff001fefe0 = v7978;

    // 0x14004f024: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7954;

    // 0x14004f026: push rsi
    *(uint8_t*)0x7fff001fefd7 = t662;
    *(uint8_t*)0x7fff001fefd6 = t663;
    *(uint8_t*)0x7fff001fefd5 = t664;
    *(uint8_t*)0x7fff001fefd4 = t665;
    *(uint8_t*)0x7fff001fefd3 = t666;
    *(uint8_t*)0x7fff001fefd2 = t667;
    *(uint8_t*)0x7fff001fefd1 = t668;
    *(uint64_t*)0x7fff001fefd0 = v7964;

    // 0x14004f027: push rdi
    *(uint8_t*)0x7fff001fefcf = t669;
    *(uint8_t*)0x7fff001fefce = t670;
    *(uint8_t*)0x7fff001fefcd = t671;
    *(uint8_t*)0x7fff001fefcc = t672;
    *(uint8_t*)0x7fff001fefcb = t673;
    *(uint8_t*)0x7fff001fefca = t674;
    *(uint8_t*)0x7fff001fefc9 = t675;
    *(uint64_t*)0x7fff001fefc8 = v7996;

    // 0x14004f028: push rbp
    *(uint8_t*)0x7fff001fefc7 = t676;
    *(uint8_t*)0x7fff001fefc6 = t677;
    *(uint8_t*)0x7fff001fefc5 = t678;
    *(uint8_t*)0x7fff001fefc4 = t679;
    *(uint8_t*)0x7fff001fefc3 = t680;
    *(uint8_t*)0x7fff001fefc2 = t681;
    *(uint8_t*)0x7fff001fefc1 = t682;
    *(uint64_t*)0x7fff001fefc0 = v7986;

    // 0x14004f029: push rbx
    *(uint8_t*)0x7fff001fefbf = t683;
    *(uint8_t*)0x7fff001fefbe = t684;
    *(uint8_t*)0x7fff001fefbd = t685;
    *(uint8_t*)0x7fff001fefbc = t686;
    *(uint8_t*)0x7fff001fefbb = t687;
    *(uint8_t*)0x7fff001fefba = t688;
    *(uint8_t*)0x7fff001fefb9 = t689;
    *(uint64_t*)0x7fff001fefb8 = v7994;

    // 0x14004f034: mov ebx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x14004f099: cmp byte ptr [rsi + 0x3d], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004f1c9: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0xf1;
    *(uint64_t*)0x7fff001fef88 = 0x14004f1cc;

    // 0x4ae031fc73f0bde6: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t691;
    *(uint8_t*)0x2eec98067822a5b5 = t691;

    // 0x4ae031fc73f0bde8: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t692;
    *(uint8_t*)0x2eec98067822a5b5 = t692;

    // 0x4ae031fc73f0bdea: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t693;
    *(uint8_t*)0x2eec98067822a5b5 = t693;

    // 0x4ae031fc73f0bdec: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t694;
    *(uint8_t*)0x2eec98067822a5b5 = t694;

    // 0x4ae031fc73f0bdee: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t695;
    *(uint8_t*)0x2eec98067822a5b5 = t695;

    // 0x4ae031fc73f0bdf0: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t696;
    *(uint8_t*)0x2eec98067822a5b5 = t696;

    // 0x4ae031fc73f0bdf2: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t697;
    *(uint8_t*)0x2eec98067822a5b5 = t697;

    // 0x4ae031fc73f0bdf4: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t698;
    *(uint8_t*)0x2eec98067822a5b5 = t698;

    // 0x4ae031fc73f0bdf6: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t699;
    *(uint8_t*)0x2eec98067822a5b5 = t699;

    // 0x4ae031fc73f0bdf8: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t700;
    *(uint8_t*)0x2eec98067822a5b5 = t700;

    // 0x4ae031fc73f0bdfa: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t701;
    *(uint8_t*)0x2eec98067822a5b5 = t701;

    // 0x4ae031fc73f0bdfc: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t702;
    *(uint8_t*)0x2eec98067822a5b5 = t702;

    // 0x4ae031fc73f0bdfe: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t703;
    *(uint8_t*)0x2eec98067822a5b5 = t703;

    // 0x4ae031fc73f0be00: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t704;
    *(uint8_t*)0x2eec98067822a5b5 = t704;

    // 0x4ae031fc73f0be02: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t705;
    *(uint8_t*)0x2eec98067822a5b5 = t705;

    // 0x4ae031fc73f0be04: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t706;
    *(uint8_t*)0x2eec98067822a5b5 = t706;

    // 0x4ae031fc73f0be06: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t707;
    *(uint8_t*)0x2eec98067822a5b5 = t707;

    // 0x4ae031fc73f0be08: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t708;
    *(uint8_t*)0x2eec98067822a5b5 = t708;

    // 0x4ae031fc73f0be0a: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t709;
    *(uint8_t*)0x2eec98067822a5b5 = t709;

    // 0x4ae031fc73f0be0c: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t710;
    *(uint8_t*)0x2eec98067822a5b5 = t710;

    // 0x4ae031fc73f0be0e: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t711;
    *(uint8_t*)0x2eec98067822a5b5 = t711;

    // 0x4ae031fc73f0be10: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t712;
    *(uint8_t*)0x2eec98067822a5b5 = t712;

    // 0x4ae031fc73f0be12: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t713;
    *(uint8_t*)0x2eec98067822a5b5 = t713;

    // 0x4ae031fc73f0be14: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t714;
    *(uint8_t*)0x2eec98067822a5b5 = t714;

    // 0x4ae031fc73f0be16: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t715;
    *(uint8_t*)0x2eec98067822a5b5 = t715;

    // 0x4ae031fc73f0be18: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t716;
    *(uint8_t*)0x2eec98067822a5b5 = t716;

    // 0x4ae031fc73f0be1a: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t717;
    *(uint8_t*)0x2eec98067822a5b5 = t717;

    // 0x4ae031fc73f0be1c: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t718;
    *(uint8_t*)0x2eec98067822a5b5 = t718;

    // 0x4ae031fc73f0be1e: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t719;
    *(uint8_t*)0x2eec98067822a5b5 = t719;

    // 0x4ae031fc73f0be20: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t720;
    *(uint8_t*)0x2eec98067822a5b5 = t720;

    // 0x4ae031fc73f0be22: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t721;
    *(uint8_t*)0x2eec98067822a5b5 = t721;

    // 0x4ae031fc73f0be24: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t722;
    *(uint8_t*)0x2eec98067822a5b5 = t722;

    // 0x4ae031fc73f0be26: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t723;
    *(uint8_t*)0x2eec98067822a5b5 = t723;

    // 0x4ae031fc73f0be28: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t724;
    *(uint8_t*)0x2eec98067822a5b5 = t724;

    // 0x4ae031fc73f0be2a: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t725;
    *(uint8_t*)0x2eec98067822a5b5 = t725;

    // 0x4ae031fc73f0be2c: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t726;
    *(uint8_t*)0x2eec98067822a5b5 = t726;

    // 0x4ae031fc73f0be2e: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t727;
    *(uint8_t*)0x2eec98067822a5b5 = t727;

    // 0x4ae031fc73f0be30: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t728;
    *(uint8_t*)0x2eec98067822a5b5 = t728;

    // 0x4ae031fc73f0be32: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t729;
    *(uint8_t*)0x2eec98067822a5b5 = t729;

    // 0x4ae031fc73f0be34: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t730;
    *(uint8_t*)0x2eec98067822a5b5 = t730;

    // 0x4ae031fc73f0be36: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t731;
    *(uint8_t*)0x2eec98067822a5b5 = t731;

    // 0x4ae031fc73f0be38: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t732;
    *(uint8_t*)0x2eec98067822a5b5 = t732;

    // 0x4ae031fc73f0be3a: add byte ptr [rax], al
    *(uint8_t*)0x2eec98067822a5b5 = t733;
    *(uint8_t*)0x2eec98067822a5b5 = t733;
```
