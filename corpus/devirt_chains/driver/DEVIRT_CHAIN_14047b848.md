# Devirtualized pseudocode — chain driver_14047b848

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047b848` |
| seed | `0x4418a91e7b0c3594` |
| insns_emulated | `3727` |
| expected_insns | `1055` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1464` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 974 |
| raw mem_writes | 6527 |
| stmts after lifting | 2365 |
| constant-only writes before fold | 1306 |
| constant-only writes after fold  | 1306 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 689 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1466
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3505)
    t2 = zext<?>(v3508)
    t3 = zext<?>(v3516)
    t4 = zext<?>(v3519)
    t5 = (v3527 >> 0x1a)
    t6 = zext<?>(v3536)
    t7 = zext<?>(v3539)
    t8 = zext<?>(v3555)
    t9 = (v3556 << 0x1a)
   t10 = (v3520 | v3577)
   t11 = zext<?>(v3591)
   t12 = (v3599 >> 0x34)
   t13 = concat(extract<63:16>(v3601), (extract<15:0>(v3601) + zext<?>(v3610)))
   t14 = zext<?>(v3625)
   t15 = (v3626 << 0x34)
   t16 = (v3584 & v3635)
   t17 = (v3637 - v2914)
   t18 = (v3644 + v3628)
   t19 = (v4092 & v4090)
   t20 = (v4063 & v4090)
   t21 = (v4119 >> 0x29)
   t22 = (v4044 >> 0x28)
   t23 = zext<?>(v4270)
   t24 = (v4065 & v4287)
   t25 = (v4304 << 0x29)
   t26 = (v4312 | v4289)
   t27 = (v4337 - v4319)
   t28 = (v4370 ^ v4366)
   t29 = (v4372 * v4366)
   t30 = (v4383 >> 0x3c)
   t31 = (v4392 >> 0x20)
   t32 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t33 = (v4408 + v4345)
   t34 = (v4401 ^ v4379)
   t35 = (v4418 * v4366)
   t36 = (v4431 ^ v4429)
   t37 = (v4433 * v4429)
   t38 = (v4444 >> 0x3c)
   t39 = (v4453 >> 0x20)
   t40 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t41 = (v4462 ^ v4440)
   t42 = (v4469 * v4429)
   t43 = (v4425 ^ v4476)
   t44 = (v4489 ^ v4487)
   t45 = (v4491 * v4487)
   t46 = (v4502 >> 0x3c)
   t47 = (v4511 >> 0x20)
   t48 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t49 = (v4527 + v4480)
   t50 = (v4520 ^ v4498)
   t51 = (v4537 * v4487)
   t52 = (v4544 ^ v4476)
   t53 = (v4557 ^ v4555)
   t54 = (v4559 * v4555)
   t55 = (v4570 >> 0x3c)
   t56 = (v4579 >> 0x20)
   t57 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t58 = (v4595 ^ v4548)
   t59 = (v4588 ^ v4566)
   t60 = (v4604 * v4555)
   t61 = (v4611 ^ v4476)
   t62 = (v4622 ^ v4615)
   t63 = (v4624 | v4597)
   t64 = concat(0x0, ((v4666 == 1) ? 0x1 : 0x0))
   t65 = (v4672 ^ v4670)
   t66 = (v4674 * v4670)
   t67 = (v4685 >> 0x3c)
   t68 = (v4694 >> 0x20)
   t69 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t70 = (v4703 ^ v4681)
   t71 = (v4710 * v4670)
   t72 = (v4717 ^ v4476)
   t73 = concat(0x0, ((v4743 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4747)
   t75 = (v4748 * v4529)
   t76 = (v5093 - v4755)
   t77 = (v5095 + 0x72fe2)
   t78 = (v5224 + v4755)
   t79 = (v4755 + v5111)
   t80 = (v5253 - v5245)
   t81 = (v5263 + v5255)
   t82 = (v5520 - v5512)
   t83 = (v5712 - v5512)
   t84 = (v5746 + v5738)
   t85 = (v5760 ^ v5756)
   t86 = (v5762 * v5756)
   t87 = (v5773 >> 0x3c)
   t88 = (v5782 >> 0x20)
   t89 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t90 = (v5815 - v5512)
   t91 = (v5791 ^ v5769)
   t92 = (v5833 * v5756)
   t93 = (v5846 ^ v5844)
   t94 = (v5850 * v5844)
   t95 = (v5861 >> 0x3c)
   t96 = (v5870 >> 0x20)
   t97 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
   t98 = (v5879 ^ v5857)
   t99 = (v5886 * v5844)
  t100 = (v5893 ^ v5840)
  t101 = (v5904 ^ v5897)
  t102 = (v5915 ^ v5913)
  t103 = (v5917 * v5913)
  t104 = (v5928 >> 0x3c)
  t105 = (v5937 >> 0x20)
  t106 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
  t107 = (v5946 ^ v5924)
  t108 = (v5953 * v5913)
  t109 = (v5960 ^ v5840)
  t110 = (v5973 ^ v5971)
  t111 = (v5975 * v5971)
  t112 = (v5986 >> 0x3c)
  t113 = (v5995 >> 0x20)
  t114 = (v5997 >> (zext<64>(extract<7:0>(v5988)) & 0x3f))
  t115 = (v6011 ^ v5964)
  t116 = (v6013 | v5906)
  t117 = (v6004 ^ v5982)
  t118 = (v6027 * v5971)
  t119 = (v6034 ^ v5840)
  t120 = (v6045 ^ v6038)
  t121 = (v6047 | v6020)
  t122 = concat(0x0, ((v6089 == 1) ? 0x1 : 0x0))
  t123 = (v6117 ^ v6115)
  t124 = (v6121 * v6115)
  t125 = (v6132 >> 0x3c)
  t126 = (v6141 >> 0x20)
  t127 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t128 = (v6150 ^ v6128)
  t129 = (v6157 * v6115)
  t130 = (v6164 ^ v5840)
  t131 = (v6186 - v5512)
  t132 = (v6220 + v6212)
  t133 = (v5111 + v5226)
  t134 = (v6262 + v6254)
  t135 = zext<?>(v6405)
  t136 = zext<?>(v6408)
  t137 = zext<?>(v6416)
  t138 = zext<?>(v6427)
  t139 = zext<?>(v6432)
  t140 = zext<?>(v6440)
  t141 = zext<?>(v6449)
  t142 = zext<?>(v6452)
  t143 = zext<?>(v6461)
  t144 = (v6469 >> 0x1a)
  t145 = (v6478 >> 0x19)
  t146 = zext<?>(v6487)
  t147 = concat(0x0, ((v6504 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((~(v6521) & ~(v6525)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6529)
  t150 = zext<?>(v6540)
  t151 = zext<?>(v6545)
  t152 = zext<?>(v6554)
  t153 = (v6555 << 0x1a)
  t154 = (v6462 | v6565)
  t155 = zext<?>(v6581)
  t156 = zext<?>(v6589)
  t157 = (v6597 >> 0x34)
  t158 = (v6403 >> 0x33)
  t159 = zext<?>(v6613)
  t160 = concat(0x0, ((v6630 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, ((v6650 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6654)
  t163 = zext<?>(v6662)
  t164 = zext<?>(v6670)
  t165 = zext<?>(v6679)
  t166 = concat(0x0, ((v6700 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v6704)
  t168 = concat(0x0, (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6729)
  t170 = zext<?>(v6737)
  t171 = zext<?>(v6746)
  t172 = zext<?>(v6755)
  t173 = zext<?>(v6764)
  t174 = (v6765 << 0x34)
  t175 = (v6572 & v6780)
  t176 = (v6797 + v6773)
  t177 = (v6906 - v6908)
  t178 = (v7004 - v7006)
  t179 = (v7052 + v7006)
  t180 = -(v7077)
  t181 = (v7469 - v7476)
  t182 = (v7478 + v7460)
  t183 = (v7549 - v7551)
  t184 = concat(extract<63:8>(v7510), 0x1)
  t185 = concat(extract<63:8>(v7538), 0x1)
  t186 = (v7667 + v7551)
  t187 = (v7690 - v7692)
  t188 = (v7702 + v7692)
  t189 = (v8011 + v6168)
  t190 = (v8061 + v8059)
  t191 = (v8116 + v5226)
  t192 = (v8271 + v6276)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2818)
  t278 = extract<55:48>(v2818)
  t279 = extract<47:40>(v2818)
  t280 = extract<39:32>(v2818)
  t281 = extract<31:24>(v2818)
  t282 = extract<23:16>(v2818)
  t283 = extract<15:8>(v2818)
  t284 = extract<63:56>(v2831)
  t285 = extract<55:48>(v2831)
  t286 = extract<47:40>(v2831)
  t287 = extract<39:32>(v2831)
  t288 = extract<31:24>(v2831)
  t289 = extract<23:16>(v2831)
  t290 = extract<15:8>(v2831)
  t291 = extract<63:56>(v2942)
  t292 = extract<55:48>(v2942)
  t293 = extract<47:40>(v2942)
  t294 = extract<39:32>(v2942)
  t295 = extract<31:24>(v2942)
  t296 = extract<23:16>(v2942)
  t297 = extract<15:8>(v2942)
  t298 = extract<63:56>(v2959)
  t299 = extract<55:48>(v2959)
  t300 = extract<47:40>(v2959)
  t301 = extract<39:32>(v2959)
  t302 = extract<31:24>(v2959)
  t303 = extract<23:16>(v2959)
  t304 = extract<15:8>(v2959)
  t305 = extract<63:56>(v2998)
  t306 = extract<55:48>(v2998)
  t307 = extract<47:40>(v2998)
  t308 = extract<39:32>(v2998)
  t309 = extract<31:24>(v2998)
  t310 = extract<23:16>(v2998)
  t311 = extract<15:8>(v2998)
  t312 = extract<63:56>(v3011)
  t313 = extract<55:48>(v3011)
  t314 = extract<47:40>(v3011)
  t315 = extract<39:32>(v3011)
  t316 = extract<31:24>(v3011)
  t317 = extract<23:16>(v3011)
  t318 = extract<15:8>(v3011)
  t319 = extract<63:56>(v3026)
  t320 = extract<55:48>(v3026)
  t321 = extract<47:40>(v3026)
  t322 = extract<39:32>(v3026)
  t323 = extract<31:24>(v3026)
  t324 = extract<23:16>(v3026)
  t325 = extract<15:8>(v3026)
  t326 = extract<63:56>(v3039)
  t327 = extract<55:48>(v3039)
  t328 = extract<47:40>(v3039)
  t329 = extract<39:32>(v3039)
  t330 = extract<31:24>(v3039)
  t331 = extract<23:16>(v3039)
  t332 = extract<15:8>(v3039)
  t333 = extract<63:56>(v3052)
  t334 = extract<55:48>(v3052)
  t335 = extract<47:40>(v3052)
  t336 = extract<39:32>(v3052)
  t337 = extract<31:24>(v3052)
  t338 = extract<23:16>(v3052)
  t339 = extract<15:8>(v3052)
  t340 = extract<63:56>(v3024)
  t341 = extract<55:48>(v3024)
  t342 = extract<47:40>(v3024)
  t343 = extract<39:32>(v3024)
  t344 = extract<31:24>(v3024)
  t345 = extract<23:16>(v3024)
  t346 = extract<15:8>(v3024)
  t347 = extract<63:56>(v3374)
  t348 = extract<55:48>(v3374)
  t349 = extract<47:40>(v3374)
  t350 = extract<39:32>(v3374)
  t351 = extract<31:24>(v3374)
  t352 = extract<23:16>(v3374)
  t353 = extract<15:8>(v3374)
  t354 = extract<31:0>(v3503)
  t355 = (v3505 & 0x3ffffff)
  t356 = extract<31:0>((0xc80 + v3503))
  t357 = (v3516 & 0x3ffffff)
  t358 = extract<31:0>(v3529)
  t359 = (v3536 & 0x3ffffff)
  t360 = (v3519 - v3508)
  t361 = (extract<31:0>(v3529) + zext<?>(v3549))
  t362 = (v3555 & 0x3ffffff)
  t363 = (v3591 - v3539)
  t364 = (extract<15:0>(v3601) + zext<?>(v3610))
  t365 = zext<?>(v3624)
  t366 = (v4101 - v4094)
  t367 = (extract<31:0>(v4121) + zext<?>(v4264))
  t368 = extract<63:56>(v4319)
  t369 = extract<55:48>(v4319)
  t370 = extract<47:40>(v4319)
  t371 = extract<39:32>(v4319)
  t372 = extract<31:24>(v4319)
  t373 = extract<23:16>(v4319)
  t374 = extract<15:8>(v4319)
  t375 = extract<63:56>(v4635)
  t376 = extract<55:48>(v4635)
  t377 = extract<47:40>(v4635)
  t378 = extract<39:32>(v4635)
  t379 = extract<31:24>(v4635)
  t380 = extract<23:16>(v4635)
  t381 = extract<15:8>(v4635)
  t382 = (v4721 - v4728)
  t383 = (extract<31:0>(v4745) & extract<31:0>(v4668))
  t384 = extract<63:56>(v5226)
  t385 = extract<55:48>(v5226)
  t386 = extract<47:40>(v5226)
  t387 = extract<39:32>(v5226)
  t388 = extract<31:24>(v5226)
  t389 = extract<23:16>(v5226)
  t390 = extract<15:8>(v5226)
  t391 = extract<63:56>(v6168)
  t392 = extract<55:48>(v6168)
  t393 = extract<47:40>(v6168)
  t394 = extract<39:32>(v6168)
  t395 = extract<31:24>(v6168)
  t396 = extract<23:16>(v6168)
  t397 = extract<15:8>(v6168)
  t398 = extract<63:56>(v6276)
  t399 = extract<55:48>(v6276)
  t400 = extract<47:40>(v6276)
  t401 = extract<39:32>(v6276)
  t402 = extract<31:24>(v6276)
  t403 = extract<23:16>(v6276)
  t404 = extract<15:8>(v6276)
  t405 = extract<31:0>(v6403)
  t406 = (v6405 & 0x7d4cd0)
  t407 = (v6408 + v6408)
  t408 = extract<31:0>((v6403 + v6425))
  t409 = (v6427 & 0x3ffffff)
  t410 = -(v6416)
  t411 = extract<31:0>((v6403 + v6441))
  t412 = (v6449 + 0x27d4cd0)
  t413 = (v6452 & 0x3ffffff)
  t414 = (extract<31:0>(v6480) & 0x27bc905)
  t415 = (v6432 - 0x27d4cd0)
  t416 = (v6461 - v6432)
  t417 = (extract<31:0>(v6471) + extract<31:0>(v6510))
  t418 = extract<31:0>((v6530 + v6538))
  t419 = (v6540 - v6487)
  t420 = (v6545 - extract<31:0>(v6527))
  t421 = (v6540 & 0x3ffffff)
  t422 = (v6554 & 0x3ffffff)
  t423 = (extract<31:0>(v6606) & 0x805)
  t424 = (v6581 - 0x33de482)
  t425 = (v6529 & 0x3ffffff)
  t426 = (extract<31:0>(v6652) & extract<31:0>(v6510))
  t427 = (v6654 | extract<31:0>(v6636))
  t428 = (v6487 + extract<31:0>(v6527))
  t429 = -(v6670)
  t430 = (v6679 & 0x3ffffff)
  t431 = (extract<31:0>(v6702) & extract<31:0>(v6527))
  t432 = (v6589 - v6581)
  t433 = (extract<31:0>(v6727) | v6704)
  t434 = (v6729 + v6613)
  t435 = (v6662 + extract<31:0>(v6599))
  t436 = (v6746 - v6737)
  t437 = (v6755 + 0xc02)
  t438 = extract<63:56>(v7056)
  t439 = extract<55:48>(v7056)
  t440 = extract<47:40>(v7056)
  t441 = extract<39:32>(v7056)
  t442 = extract<31:24>(v7056)
  t443 = extract<23:16>(v7056)
  t444 = extract<15:8>(v7056)
  t445 = extract<63:56>(v7079)
  t446 = extract<55:48>(v7079)
  t447 = extract<47:40>(v7079)
  t448 = extract<39:32>(v7079)
  t449 = extract<31:24>(v7079)
  t450 = extract<23:16>(v7079)
  t451 = extract<15:8>(v7079)
  t452 = extract<63:56>(v7102)
  t453 = extract<55:48>(v7102)
  t454 = extract<47:40>(v7102)
  t455 = extract<39:32>(v7102)
  t456 = extract<31:24>(v7102)
  t457 = extract<23:16>(v7102)
  t458 = extract<15:8>(v7102)
  t459 = extract<63:56>(v7392)
  t460 = extract<55:48>(v7392)
  t461 = extract<47:40>(v7392)
  t462 = extract<39:32>(v7392)
  t463 = extract<31:24>(v7392)
  t464 = extract<23:16>(v7392)
  t465 = extract<15:8>(v7392)
  t466 = extract<63:56>(v7581)
  t467 = extract<55:48>(v7581)
  t468 = extract<47:40>(v7581)
  t469 = extract<39:32>(v7581)
  t470 = extract<31:24>(v7581)
  t471 = extract<23:16>(v7581)
  t472 = extract<15:8>(v7581)
  t473 = extract<63:56>(v6996)
  t474 = extract<55:48>(v6996)
  t475 = extract<47:40>(v6996)
  t476 = extract<39:32>(v6996)
  t477 = extract<31:24>(v6996)
  t478 = extract<23:16>(v6996)
  t479 = extract<15:8>(v6996)
  t480 = extract<63:56>(v7618)
  t481 = extract<55:48>(v7618)
  t482 = extract<47:40>(v7618)
  t483 = extract<39:32>(v7618)
  t484 = extract<31:24>(v7618)
  t485 = extract<23:16>(v7618)
  t486 = extract<15:8>(v7618)
  t487 = extract<63:56>(v7538)
  t488 = extract<55:48>(v7538)
  t489 = extract<47:40>(v7538)
  t490 = extract<39:32>(v7538)
  t491 = extract<31:24>(v7538)
  t492 = extract<23:16>(v7538)
  t493 = extract<15:8>(v7538)
  t494 = extract<63:56>(v7671)
  t495 = extract<55:48>(v7671)
  t496 = extract<47:40>(v7671)
  t497 = extract<39:32>(v7671)
  t498 = extract<31:24>(v7671)
  t499 = extract<23:16>(v7671)
  t500 = extract<15:8>(v7671)
  t501 = extract<63:56>(v7706)
  t502 = extract<55:48>(v7706)
  t503 = extract<47:40>(v7706)
  t504 = extract<39:32>(v7706)
  t505 = extract<31:24>(v7706)
  t506 = extract<23:16>(v7706)
  t507 = extract<15:8>(v7706)
  t508 = extract<63:56>(v8124)
  t509 = extract<55:48>(v8124)
  t510 = extract<47:40>(v8124)
  t511 = extract<39:32>(v8124)
  t512 = extract<31:24>(v8124)
  t513 = extract<23:16>(v8124)
  t514 = extract<15:8>(v8124)
  t515 = extract<7:0>(v8345)
  t516 = (0x2 * extract<7:0>(v8345))
  t517 = (0x3 * extract<7:0>(v8345))
  t518 = (0x4 * extract<7:0>(v8345))
  t519 = (0x5 * extract<7:0>(v8345))
  t520 = (0x6 * extract<7:0>(v8345))
  t521 = (0x7 * extract<7:0>(v8345))
  t522 = (0x8 * extract<7:0>(v8345))
  t523 = (0x9 * extract<7:0>(v8345))
  t524 = (0xa * extract<7:0>(v8345))
  t525 = (0xb * extract<7:0>(v8345))
  t526 = (0xc * extract<7:0>(v8345))
  t527 = (0xd * extract<7:0>(v8345))
  t528 = (0xe * extract<7:0>(v8345))
  t529 = (0xf * extract<7:0>(v8345))
  t530 = (0x10 * extract<7:0>(v8345))
  t531 = (0x11 * extract<7:0>(v8345))
  t532 = (0x12 * extract<7:0>(v8345))
  t533 = (0x13 * extract<7:0>(v8345))
  t534 = (0x14 * extract<7:0>(v8345))
  t535 = (0x15 * extract<7:0>(v8345))
  t536 = (0x16 * extract<7:0>(v8345))
  t537 = (0x17 * extract<7:0>(v8345))
  t538 = (0x18 * extract<7:0>(v8345))
  t539 = (0x19 * extract<7:0>(v8345))
  t540 = (0x1a * extract<7:0>(v8345))
  t541 = (0x1b * extract<7:0>(v8345))
  t542 = (0x1c * extract<7:0>(v8345))
  t543 = (0x1d * extract<7:0>(v8345))
  t544 = (0x1e * extract<7:0>(v8345))
  t545 = (0x1f * extract<7:0>(v8345))
  t546 = (0x20 * extract<7:0>(v8345))
  t547 = (0x21 * extract<7:0>(v8345))
  t548 = (0x22 * extract<7:0>(v8345))
  t549 = (0x23 * extract<7:0>(v8345))
  t550 = (0x24 * extract<7:0>(v8345))
  t551 = (0x25 * extract<7:0>(v8345))
  t552 = (0x26 * extract<7:0>(v8345))
  t553 = (0x27 * extract<7:0>(v8345))
  t554 = (0x28 * extract<7:0>(v8345))
  t555 = (0x29 * extract<7:0>(v8345))
  t556 = (0x2a * extract<7:0>(v8345))
  t557 = (0x2b * extract<7:0>(v8345))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eb2a26: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14221ed42: mov rbp, rsp
    rbp = v2783;

    // 0x14221ed4c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14221ed57: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14221ed63: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14221ed78: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x14221eda4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14221edd7: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x14221ede7: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14221edf6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14221ee05: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14221ee11: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14221ee1d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14221ee2c: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x14221ee34: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14221ee40: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14221ee4f: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14221ee5b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x14221eed9: mov r13, qword ptr [rbp - 0x10]
    r13 = v2844;

    // 0x14221ef71: mov rax, qword ptr [rbp - 0x68]
    rax = v3026;

    // 0x14221ef90: mov r14, qword ptr [rbp - 0x18]
    r14 = v2892;

    // 0x14221efb4: mov rax, r8
    rax = v3408;

    // 0x14221efe6: mov r15, rdi
    r15 = v2890;

    // 0x14221efee: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2818;

    // 0x14221eff5: mov ecx, edi
    rcx = t1;

    // 0x14221eff7: and ecx, edx
    rcx = t2;

    // 0x14221eff9: lea r9d, [rdi + 0xc80]
    r9 = t3;

    // 0x14221f000: and r9d, edx
    r9 = t4;

    // 0x14221f003: mov r10, rdi
    r10 = v3503;

    // 0x14221f006: shr r10, 0x1a
    r10 = t5;

    // 0x14221f00a: mov ebx, r10d
    rbx = t6;

    // 0x14221f00d: and ebx, edx
    rbx = t7;

    // 0x14221f012: adc r10d, 0
    r10 = t8;

    // 0x14221f01a: mov eax, r10d
    rax = t8;

    // 0x14221f01d: shl r10, 0x1a
    r10 = t9;

    // 0x14221f021: or r9, r10
    r9 = t10;

    // 0x14221f024: and eax, edx
    rax = t11;

    // 0x14221f026: mov rcx, rdi
    rcx = v3503;

    // 0x14221f029: shr rcx, 0x34
    rcx = t12;

    // 0x14221f02f: adc cx, 0
    rcx = t13;

    // 0x14221f033: movzx eax, cx
    rax = t14;

    // 0x14221f036: shl rax, 0x34
    rax = t15;

    // 0x14221f044: and r9, rcx
    r9 = t16;

    // 0x14221f047: sub r9, rsi
    r9 = t17;

    // 0x14221f04a: add r9, rax
    r9 = t18;

    // 0x14221f055: mov rax, qword ptr [r9 + rsi]
    rax = v3408;

    // 0x14221f0ed: sub rax, rcx
    rax = v3837;

    // 0x14221f100: add rdi, rcx
    rdi = v3863;

    // 0x14221f107: add rdi, rsi
    rdi = v3871;

    // 0x14221f116: mov rax, r13
    rax = v3204;

    // 0x14221f11c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2985;

    // 0x14221f120: mov rdi, r9
    rdi = v3913;

    // 0x14221f126: mov rcx, r13
    rcx = v3204;

    // 0x14221f137: mov rdx, r13
    rdx = v3204;

    // 0x14221f145: mov r15, rdi
    r15 = v3917;

    // 0x14221f150: mov rdx, r15
    rdx = v3984;

    // 0x14221f157: add rdx, rdi
    rdx = v3980;

    // 0x14221f15a: mov r13, r9
    r13 = v3947;

    // 0x14221f161: mov rsi, r13
    rsi = v4007;

    // 0x14221f168: add rsi, rdx
    rsi = v3997;

    // 0x14221f17b: mov r10, qword ptr [rbp - 0x50]
    r10 = v2998;

    // 0x14221f17f: lea r11, [rsi + r10]
    r11 = v4044;

    // 0x14221f186: add rsi, rsi
    rsi = v4048;

    // 0x14221f189: mov r14, r11
    r14 = v4046;

    // 0x14221f18c: sub r11, rsi
    r11 = v4046;

    // 0x14221f193: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2985;

    // 0x14221f1a8: mov r8, r10
    r8 = v4044;

    // 0x14221f1ab: and r8, rax
    r8 = t19;

    // 0x14221f1ae: and r14, rax
    r14 = t20;

    // 0x14221f1b8: mov r12, r10
    r12 = v4044;

    // 0x14221f1bb: shr r12, 0x29
    r12 = t21;

    // 0x14221f1bf: mov rsi, rbx
    rsi = v4037;

    // 0x14221f1d6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3963;

    // 0x14221f1f6: shr r10, 0x28
    r10 = t22;

    // 0x14221f203: adc esi, r12d
    rsi = t23;

    // 0x14221f206: add esi, ecx
    rsi = t23;

    // 0x14221f212: and r11, rax
    r11 = t24;

    // 0x14221f218: sbb esi, ebx
    rsi = t23;

    // 0x14221f21a: shl rsi, 0x29
    rsi = t25;

    // 0x14221f21e: or rsi, r11
    rsi = t26;

    // 0x14221f22b: mov r14, qword ptr [rbp - 0x78]
    r14 = v2857;

    // 0x14221f239: sub rax, rsi
    rax = t27;

    // 0x14221f23c: mov rbx, rsi
    rbx = v4319;

    // 0x14221f24d: mov r8, qword ptr [rbp - 0x80]
    r8 = v3052;

    // 0x14221f251: mov rdi, r8
    rdi = v4368;

    // 0x14221f254: xor rdi, rsi
    rdi = t28;

    // 0x14221f257: imul rdi, rsi
    rdi = t29;

    // 0x14221f25b: mov rcx, rdi
    rcx = v4379;

    // 0x14221f25e: shr rcx, 0x3c
    rcx = t30;

    // 0x14221f262: mov rdx, rdi
    rdx = v4379;

    // 0x14221f265: shr rdx, 0x20
    rdx = t31;

    // 0x14221f269: shr rdx, cl
    rdx = t32;

    // 0x14221f276: add r11, rax
    r11 = t33;

    // 0x14221f279: xor rdx, rdi
    rdx = t34;

    // 0x14221f27c: imul rdx, rsi
    rdx = t35;

    // 0x14221f28a: mov rdi, r8
    rdi = v4368;

    // 0x14221f28d: xor rdi, rsi
    rdi = t36;

    // 0x14221f290: imul rdi, rsi
    rdi = t37;

    // 0x14221f294: mov rcx, rdi
    rcx = v4440;

    // 0x14221f297: shr rcx, 0x3c
    rcx = t38;

    // 0x14221f29b: mov rax, rdi
    rax = v4440;

    // 0x14221f29e: shr rax, 0x20
    rax = t39;

    // 0x14221f2a2: shr rax, cl
    rax = t40;

    // 0x14221f2a5: xor rax, rdi
    rax = t41;

    // 0x14221f2a8: imul rax, rsi
    rax = t42;

    // 0x14221f2ac: xor rdx, rax
    rdx = t43;

    // 0x14221f2b9: mov r10, r8
    r10 = v4368;

    // 0x14221f2bc: xor r10, rsi
    r10 = t44;

    // 0x14221f2bf: imul r10, rsi
    r10 = t45;

    // 0x14221f2c3: mov rcx, r10
    rcx = v4498;

    // 0x14221f2c6: shr rcx, 0x3c
    rcx = t46;

    // 0x14221f2ca: mov rdi, r10
    rdi = v4498;

    // 0x14221f2cd: shr rdi, 0x20
    rdi = t47;

    // 0x14221f2d1: shr rdi, cl
    rdi = t48;

    // 0x14221f2de: add r9, rdx
    r9 = t49;

    // 0x14221f2e1: xor rdi, r10
    rdi = t50;

    // 0x14221f2e4: imul rdi, rsi
    rdi = t51;

    // 0x14221f2e8: xor rdi, rax
    rdi = t52;

    // 0x14221f2f5: mov rsi, r8
    rsi = v4368;

    // 0x14221f2f8: xor rsi, rdx
    rsi = t53;

    // 0x14221f2fb: imul rsi, rdx
    rsi = t54;

    // 0x14221f2ff: mov rcx, rsi
    rcx = v4566;

    // 0x14221f302: shr rcx, 0x3c
    rcx = t55;

    // 0x14221f306: mov r10, rsi
    r10 = v4566;

    // 0x14221f309: shr r10, 0x20
    r10 = t56;

    // 0x14221f30d: shr r10, cl
    r10 = t57;

    // 0x14221f31a: xor rcx, rdi
    rcx = t58;

    // 0x14221f31d: xor r10, rsi
    r10 = t59;

    // 0x14221f320: imul r10, rdx
    r10 = t60;

    // 0x14221f324: xor r10, rax
    r10 = t61;

    // 0x14221f331: xor rdx, r10
    rdx = t62;

    // 0x14221f339: add r11, rbx
    r11 = v4353;

    // 0x14221f345: or rdx, rcx
    rdx = t63;

    // 0x14221f348: sete dil
    rdi = t64;

    // 0x14221f356: mov rsi, r8
    rsi = v4368;

    // 0x14221f359: xor rsi, rdx
    rsi = t65;

    // 0x14221f35c: imul rsi, rdx
    rsi = t66;

    // 0x14221f360: mov rcx, rsi
    rcx = v4681;

    // 0x14221f363: shr rcx, 0x3c
    rcx = t67;

    // 0x14221f367: mov r10, rsi
    r10 = v4681;

    // 0x14221f36a: shr r10, 0x20
    r10 = t68;

    // 0x14221f36e: shr r10, cl
    r10 = t69;

    // 0x14221f371: xor r10, rsi
    r10 = t70;

    // 0x14221f374: imul r10, rdx
    r10 = t71;

    // 0x14221f378: xor r10, rax
    r10 = t72;

    // 0x14221f38a: sete dl
    rdx = t73;

    // 0x14221f38d: and edx, edi
    rdx = t74;

    // 0x14221f38f: imul rdx, r9
    rdx = t75;

    // 0x14221f39d: mov r9, qword ptr [rbp - 0x30]
    r9 = v2985;

    // 0x14221f3a1: mov rdi, r9
    rdi = v4761;

    // 0x14221f3a4: xor rdi, rsi
    rdi = v4759;

    // 0x14221f3ab: mov rcx, rdi
    rcx = v4772;

    // 0x14221f3b2: mov rax, rdi
    rax = v4772;

    // 0x14221f3c9: mov r10, r9
    r10 = v4761;

    // 0x14221f3cc: mov r8, r9
    r8 = v4761;

    // 0x14221f3cf: xor r10, rdi
    r10 = v4808;

    // 0x14221f3d6: mov rcx, r10
    rcx = v4821;

    // 0x14221f3dd: mov r9, r10
    r9 = v4821;

    // 0x14221f3ff: mov rdi, r8
    rdi = v4812;

    // 0x14221f402: xor rdi, rsi
    rdi = v4872;

    // 0x14221f409: mov rcx, rdi
    rcx = v4883;

    // 0x14221f410: mov r10, rdi
    r10 = v4883;

    // 0x14221f427: mov r11, rcx
    r11 = v4914;

    // 0x14221f448: mov r10, rax
    r10 = v4954;

    // 0x14221f45c: mov rsi, r8
    rsi = v4812;

    // 0x14221f45f: xor rsi, rax
    rsi = v4974;

    // 0x14221f466: mov rcx, rsi
    rcx = v4985;

    // 0x14221f46d: mov rdi, rsi
    rdi = v4985;

    // 0x14221f48e: mov rsi, rax
    rsi = v5034;

    // 0x14221f498: mov rax, r14
    rax = v4328;

    // 0x14221f4a5: mov r13, r14
    r13 = v4328;

    // 0x14221f4be: sub r12, rdx
    r12 = t76;

    // 0x14221f4c1: add r12, 0x72fe2
    r12 = t77;

    // 0x14221f4c8: imul r12, rcx
    r12 = v5103;

    // 0x14221f4cc: mov rcx, r10
    rcx = v4961;

    // 0x14221f4df: mov rbx, rcx
    rbx = v5135;

    // 0x14221f4f0: mov rdi, r8
    rdi = v4812;

    // 0x14221f4f3: xor rdi, rsi
    rdi = v5155;

    // 0x14221f4fa: mov rcx, rdi
    rcx = v5166;

    // 0x14221f501: mov r8, rdi
    r8 = v5166;

    // 0x14221f508: shr r8, cl
    r8 = v5181;

    // 0x14221f51c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x14221f523: add rcx, rdx
    rcx = t78;

    // 0x14221f52a: add rdx, r12
    rdx = t79;

    // 0x14221f52d: mov rcx, r8
    rcx = v5206;

    // 0x14221f530: sub rcx, rdx
    rcx = t80;

    // 0x14221f53d: add r15, rcx
    r15 = t81;

    // 0x14221f54a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3065;

    // 0x14221f551: mov r8, r9
    r8 = v5275;

    // 0x14221f55b: mov rcx, r8
    rcx = v5286;

    // 0x14221f562: mov rsi, r8
    rsi = v5286;

    // 0x14221f576: mov r11, r9
    r11 = v5275;

    // 0x14221f579: mov r14, r9
    r14 = v5275;

    // 0x14221f583: mov rcx, r11
    rcx = v5328;

    // 0x14221f58a: mov r9, r11
    r9 = v5328;

    // 0x14221f5b2: mov r10, rcx
    r10 = v5388;

    // 0x14221f5c6: mov rdi, r14
    rdi = v5319;

    // 0x14221f5d0: mov rcx, rdi
    rcx = v5419;

    // 0x14221f5d7: mov r8, rdi
    r8 = v5419;

    // 0x14221f60f: add rdx, r15
    rdx = v5245;

    // 0x14221f61c: sub rsi, rdx
    rsi = t82;

    // 0x14221f62a: mov rcx, r10
    rcx = v5395;

    // 0x14221f63e: mov r8, r14
    r8 = v5319;

    // 0x14221f648: mov rcx, r8
    rcx = v5569;

    // 0x14221f64f: mov r11, r8
    r11 = v5569;

    // 0x14221f689: mov r8, r14
    r8 = v5319;

    // 0x14221f693: mov rcx, r8
    rcx = v5663;

    // 0x14221f69a: mov r11, r8
    r11 = v5663;

    // 0x14221f6b4: sub r11, rdx
    r11 = t83;

    // 0x14221f6bb: sub r11, rsi
    r11 = v5719;

    // 0x14221f6c8: add r8, r11
    r8 = t84;

    // 0x14221f6d5: mov r11, qword ptr [rbp - 0x88]
    r11 = v2818;

    // 0x14221f6dc: mov r10, r11
    r10 = v5758;

    // 0x14221f6df: xor r10, rdi
    r10 = t85;

    // 0x14221f6e2: imul r10, rdi
    r10 = t86;

    // 0x14221f6e6: mov rcx, r10
    rcx = v5769;

    // 0x14221f6e9: shr rcx, 0x3c
    rcx = t87;

    // 0x14221f6ed: mov r13, r10
    r13 = v5769;

    // 0x14221f6f0: shr r13, 0x20
    r13 = t88;

    // 0x14221f6f4: shr r13, cl
    r13 = t89;

    // 0x14221f70d: sub rsi, rdx
    rsi = t90;

    // 0x14221f710: sub rsi, rax
    rsi = v5817;

    // 0x14221f713: xor r13, r10
    r13 = t91;

    // 0x14221f716: imul r13, rdi
    r13 = t92;

    // 0x14221f724: mov r10, r11
    r10 = v5758;

    // 0x14221f727: mov rax, r11
    rax = v5758;

    // 0x14221f72a: xor r10, rdi
    r10 = t93;

    // 0x14221f72d: imul r10, rdi
    r10 = t94;

    // 0x14221f731: mov rcx, r10
    rcx = v5857;

    // 0x14221f734: shr rcx, 0x3c
    rcx = t95;

    // 0x14221f738: mov r11, r10
    r11 = v5857;

    // 0x14221f73b: shr r11, 0x20
    r11 = t96;

    // 0x14221f73f: shr r11, cl
    r11 = t97;

    // 0x14221f742: xor r11, r10
    r11 = t98;

    // 0x14221f745: imul r11, rdi
    r11 = t99;

    // 0x14221f749: xor r11, r13
    r11 = t100;

    // 0x14221f756: xor r10, r11
    r10 = t101;

    // 0x14221f763: mov r14, rax
    r14 = v5848;

    // 0x14221f766: xor r14, r11
    r14 = t102;

    // 0x14221f769: imul r14, r11
    r14 = t103;

    // 0x14221f76d: mov rcx, r14
    rcx = v5924;

    // 0x14221f770: shr rcx, 0x3c
    rcx = t104;

    // 0x14221f774: mov rdi, r14
    rdi = v5924;

    // 0x14221f777: shr rdi, 0x20
    rdi = t105;

    // 0x14221f77b: shr rdi, cl
    rdi = t106;

    // 0x14221f77e: xor rdi, r14
    rdi = t107;

    // 0x14221f781: imul rdi, r11
    rdi = t108;

    // 0x14221f785: xor rdi, r13
    rdi = t109;

    // 0x14221f792: mov r14, rax
    r14 = v5848;

    // 0x14221f795: xor r14, r11
    r14 = t110;

    // 0x14221f798: imul r14, r11
    r14 = t111;

    // 0x14221f79c: mov rcx, r14
    rcx = v5982;

    // 0x14221f79f: shr rcx, 0x3c
    rcx = t112;

    // 0x14221f7a3: mov r15, r14
    r15 = v5982;

    // 0x14221f7a6: shr r15, 0x20
    r15 = t113;

    // 0x14221f7aa: shr r15, cl
    r15 = t114;

    // 0x14221f7b7: xor rcx, rdi
    rcx = t115;

    // 0x14221f7ba: or rcx, r10
    rcx = t116;

    // 0x14221f7bd: xor r15, r14
    r15 = t117;

    // 0x14221f7c0: imul r15, r11
    r15 = t118;

    // 0x14221f7c4: xor r15, r13
    r15 = t119;

    // 0x14221f7d1: xor rdi, r15
    rdi = t120;

    // 0x14221f7d4: mov r11, qword ptr [rbp - 0x28]
    r11 = v3499;

    // 0x14221f7db: mov r14, qword ptr [rbp - 0x78]
    r14 = v2857;

    // 0x14221f7f1: or rdi, rcx
    rdi = t121;

    // 0x14221f7f9: sete cl
    rcx = t122;

    // 0x14221f7ff: mov r15, rcx
    r15 = v6095;

    // 0x14221f810: mov r10, rax
    r10 = v5848;

    // 0x14221f813: mov r9, rax
    r9 = v5848;

    // 0x14221f816: xor r10, rdi
    r10 = t123;

    // 0x14221f819: imul r10, rdi
    r10 = t124;

    // 0x14221f81d: mov rcx, r10
    rcx = v6128;

    // 0x14221f820: shr rcx, 0x3c
    rcx = t125;

    // 0x14221f824: mov r11, r10
    r11 = v6128;

    // 0x14221f827: shr r11, 0x20
    r11 = t126;

    // 0x14221f82b: shr r11, cl
    r11 = t127;

    // 0x14221f82e: xor r11, r10
    r11 = t128;

    // 0x14221f831: imul r11, rdi
    r11 = t129;

    // 0x14221f835: xor r11, r13
    r11 = t130;

    // 0x14221f83f: mov rcx, r11
    rcx = v6168;

    // 0x14221f842: sub rcx, rdx
    rcx = t131;

    // 0x14221f845: sub rcx, qword ptr [rbp - 0x38]
    rcx = v6188;

    // 0x14221f849: sub rcx, r8
    rcx = v6196;

    // 0x14221f84c: sub rcx, rsi
    rcx = v6204;

    // 0x14221f859: add rdx, rcx
    rdx = t132;

    // 0x14221f85c: add r12, qword ptr [rbp - 0x60]
    r12 = t133;

    // 0x14221f860: add r12, qword ptr [rbp - 0x18]
    r12 = v6230;

    // 0x14221f864: add r12, qword ptr [rbp - 0x20]
    r12 = v6238;

    // 0x14221f868: add r12, rsi
    r12 = v6246;

    // 0x14221f875: add rcx, r12
    rcx = t134;

    // 0x14221f87c: add rcx, rdx
    rcx = v6264;

    // 0x14221f883: or rbx, qword ptr [rbp - 0x48]
    rbx = v5530;

    // 0x14221f8ba: or r15, qword ptr [rbp - 0x58]
    r15 = v3802;

    // 0x14221f8be: or r15, qword ptr [rbp - 0x50]
    r15 = v5135;

    // 0x14221f8c2: or r15, rbx
    r15 = v6295;

    // 0x14221f8c5: lea r14, [rax + r9]
    r14 = v6119;

    // 0x14221f8c9: mov r12, r15
    r12 = v6388;

    // 0x14221f8d0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3052;

    // 0x14221f8d4: mov eax, ecx
    rax = t135;

    // 0x14221f8d6: and eax, 0x7d4cd0
    rax = t136;

    // 0x14221f8db: add eax, eax
    rax = t137;

    // 0x14221f8e2: lea ebx, [rcx + rdi]
    rbx = t138;

    // 0x14221f8ea: and ebx, esi
    rbx = t139;

    // 0x14221f8ec: neg eax
    rax = t140;

    // 0x14221f8ee: lea edx, [rcx + rax]
    rdx = t141;

    // 0x14221f8f1: add edx, 0x27d4cd0
    rdx = t142;

    // 0x14221f8f7: and edx, esi
    rdx = t143;

    // 0x14221f8f9: mov r8, rcx
    r8 = v6403;

    // 0x14221f8fc: shr r8, 0x1a
    r8 = t144;

    // 0x14221f900: mov rsi, rcx
    rsi = v6403;

    // 0x14221f903: shr rsi, 0x19
    rsi = t145;

    // 0x14221f907: and esi, 0x27bc905
    rsi = t146;

    // 0x14221f912: setb r9b
    r9 = t147;

    // 0x14221f91a: seta dil
    rdi = t148;

    // 0x14221f91e: add r8d, r9d
    r8 = t149;

    // 0x14221f927: lea eax, [r8 + r10]
    rax = t150;

    // 0x14221f92b: mov ebx, eax
    rbx = t150;

    // 0x14221f92d: sub eax, esi
    rax = t151;

    // 0x14221f92f: sub eax, edi
    rax = t152;

    // 0x14221f931: mov r11d, eax
    r11 = t152;

    // 0x14221f934: shl rax, 0x1a
    rax = t153;

    // 0x14221f938: or rdx, rax
    rdx = t154;

    // 0x14221f940: and ebx, eax
    rbx = t155;

    // 0x14221f942: and r11d, eax
    r11 = t156;

    // 0x14221f945: mov r13, rcx
    r13 = v6403;

    // 0x14221f948: shr r13, 0x34
    r13 = t157;

    // 0x14221f94c: shr rcx, 0x33
    rcx = t158;

    // 0x14221f950: and ecx, 0x805
    rcx = t159;

    // 0x14221f95b: setb al
    rax = t160;

    // 0x14221f968: sete r10b
    r10 = t161;

    // 0x14221f96c: and r10d, r9d
    r10 = t162;

    // 0x14221f96f: or r10d, eax
    r10 = t163;

    // 0x14221f972: add esi, edi
    rsi = t164;

    // 0x14221f974: neg esi
    rsi = t165;

    // 0x14221f97e: sete al
    rax = t166;

    // 0x14221f981: and eax, edi
    rax = t167;

    // 0x14221f988: seta sil
    rsi = t168;

    // 0x14221f98c: or esi, eax
    rsi = t169;

    // 0x14221f98e: add esi, ecx
    rsi = t170;

    // 0x14221f990: add r10d, r13d
    r10 = t171;

    // 0x14221f993: sub r10d, esi
    r10 = t172;

    // 0x14221f996: add r10d, 0xc02
    r10 = t173;

    // 0x14221f99d: shl r10, 0x34
    r10 = t174;

    // 0x14221f9ab: and rdx, rax
    rdx = t175;

    // 0x14221f9ae: add rdx, qword ptr [rbp - 0x48]
    rdx = v6782;

    // 0x14221f9b2: sub rdx, r12
    rdx = v6789;

    // 0x14221f9b5: add rdx, r10
    rdx = t176;

    // 0x14221f9ca: mov r8, qword ptr [rbp - 0x98]
    r8 = v6067;

    // 0x14221f9d5: sub r14, r12
    r14 = v6395;

    // 0x14221f9d8: sub r14, rdx
    r14 = v6840;

    // 0x14221f9db: add r12, rax
    r12 = v6815;

    // 0x14221f9de: add r12, rdx
    r12 = v6836;

    // 0x14221f9e1: mov r10, qword ptr [rbp - 0x28]
    r10 = v6095;

    // 0x14221f9e9: add r12, r14
    r12 = v6874;

    // 0x14221f9f3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5034;

    // 0x14221fa01: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2831;

    // 0x14221fa08: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2942;

    // 0x14221fa0f: sub rdx, rsi
    rdx = t177;

    // 0x14221fa12: mov r9, qword ptr [rbp - 0x40]
    r9 = v6354;

    // 0x14221fa19: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3802;

    // 0x14221fa2f: mov rax, r8
    rax = v6834;

    // 0x14221fa32: or rax, r10
    rax = v6872;

    // 0x14221fa39: mov r8, qword ptr [rbp - 0x20]
    r8 = v6295;

    // 0x14221fa3d: or r8, rax
    r8 = v6956;

    // 0x14221fa43: or r8, rax
    r8 = v6983;

    // 0x14221fa4a: add r8, rsi
    r8 = v6908;

    // 0x14221fa4d: mov rax, qword ptr [rbp - 0x90]
    rax = v2959;

    // 0x14221fa54: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2818;

    // 0x14221fa5b: sub rax, rdx
    rax = t178;

    // 0x14221fa6a: or rcx, r10
    rcx = v7027;

    // 0x14221fa71: imul rax, rcx
    rax = v7008;

    // 0x14221fa75: add rax, rdx
    rax = t179;

    // 0x14221fa7f: mov r11, qword ptr [rbp - 0x30]
    r11 = v2985;

    // 0x14221fa83: mov rax, qword ptr [rbp - 0x10]
    rax = v4319;

    // 0x14221fa87: sub r11, rax
    r11 = t180;

    // 0x14221fa92: add rax, r11
    rax = v7077;

    // 0x14221fa99: mov r12, qword ptr [rbp - 0x68]
    r12 = v3675;

    // 0x14221fabf: mov r13, r12
    r13 = v7121;

    // 0x14221fad1: mov rcx, r12
    rcx = v7121;

    // 0x14221fb0e: mov rsi, r12
    rsi = v7121;

    // 0x14221fb4b: mov r12, qword ptr [rbp - 0x118]
    r12 = v3883;

    // 0x14221fb52: mov r13, qword ptr [rbp - 0x100]
    r13 = v4635;

    // 0x14221fb89: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7102;

    // 0x14221fb8d: sub rax, rdx
    rax = t181;

    // 0x14221fb90: add rax, rcx
    rax = t182;

    // 0x14221fb93: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7079;

    // 0x14221fb97: sub rcx, r11
    rcx = v7494;

    // 0x14221fb9a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6067;

    // 0x14221fba5: add rdx, rax
    rdx = v7476;

    // 0x14221fba8: sub rcx, rax
    rcx = v7496;

    // 0x14221fbb0: add rcx, rdx
    rcx = v7510;

    // 0x14221fbb3: mov rax, rcx
    rax = v7530;

    // 0x14221fbb6: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5632;

    // 0x14221fbc4: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3011;

    // 0x14221fbcb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3065;

    // 0x14221fbd2: sub rcx, rdi
    rcx = t183;

    // 0x14221fbd5: mov dl, byte ptr [rbp - 1]
    rdx = t184;

    // 0x14221fbd8: mov r13, qword ptr [rbp - 0x40]
    r13 = v6354;

    // 0x14221fbe6: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x14221fbed: mov r11, qword ptr [rbp - 0x18]
    r11 = v6276;

    // 0x14221fbf5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6878;

    // 0x14221fc06: mov r8, qword ptr [rbp - 0x90]
    r8 = v7056;

    // 0x14221fc1d: setne al
    rax = t185;

    // 0x14221fc20: or al, dl
    rax = t185;

    // 0x14221fc22: and al, r13b
    rax = t185;

    // 0x14221fc28: or rax, qword ptr [rbp - 0x58]
    rax = v7658;

    // 0x14221fc2c: imul rax, rcx
    rax = v7553;

    // 0x14221fc30: add rax, rdi
    rax = t186;

    // 0x14221fc3b: mov rax, qword ptr [rbp - 0x130]
    rax = v3039;

    // 0x14221fc42: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3052;

    // 0x14221fc46: sub rax, rcx
    rax = t187;

    // 0x14221fc49: imul rax, qword ptr [rbp - 0x70]
    rax = v7694;

    // 0x14221fc4e: add rax, rcx
    rax = t188;

    // 0x14221fc5c: mov rax, qword ptr [rbp - 0x68]
    rax = v3675;

    // 0x14221fc68: mov r8, qword ptr [rbp - 0x48]
    r8 = v6335;

    // 0x14221fc6c: add rcx, r8
    rcx = v7692;

    // 0x14221fc73: mov r9, rcx
    r9 = v7753;

    // 0x14221fccf: mov rdx, r8
    rdx = v7751;

    // 0x14221fcd2: sub rdx, r15
    rdx = v7904;

    // 0x14221fcd5: add rdx, rax
    rdx = v7897;

    // 0x14221fcdf: sub r9, r15
    r9 = v7765;

    // 0x14221fce2: add r15, qword ptr [rbp - 0x38]
    r15 = v6815;

    // 0x14221fce6: mov r10, rbx
    r10 = v7504;

    // 0x14221fced: sub r9, rdx
    r9 = v7937;

    // 0x14221fcf0: add r15, rdx
    r15 = v7955;

    // 0x14221fcf3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6095;

    // 0x14221fcfb: add r15, r9
    r15 = v7977;

    // 0x14221fd14: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2805;

    // 0x14221fd32: add rdx, qword ptr [rbp - 0xc0]
    rdx = t189;

    // 0x14221fd39: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5135;

    // 0x14221fd41: sub rdx, rcx
    rdx = v8037;

    // 0x14221fd44: mov rsi, rdx
    rsi = v8051;

    // 0x14221fd51: add rdx, rsi
    rdx = t190;

    // 0x14221fd54: add rcx, rax
    rcx = v8002;

    // 0x14221fd68: add rax, rdx
    rax = v8081;

    // 0x14221fd7d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2972;

    // 0x14221fd87: add rax, qword ptr [rbp - 0x60]
    rax = t191;

    // 0x14221fd9d: mov r9, qword ptr [rbp - 0x108]
    r9 = v5075;

    // 0x14221fda4: imul rax, r9
    rax = v8143;

    // 0x14221fdb2: imul r9, rcx
    r9 = v8151;

    // 0x14221fdc8: sub r9, rdx
    r9 = v8153;

    // 0x14221fddd: sub r9, rsi
    r9 = v8165;

    // 0x14221fdf1: sub r9, rdi
    r9 = v8187;

    // 0x14221fdfe: add rax, rdx
    rax = v8229;

    // 0x14221fe01: add rax, rsi
    rax = v8237;

    // 0x14221fe04: add rax, rdi
    rax = v8245;

    // 0x14221fe07: add rax, r9
    rax = v8253;

    // 0x14221fe17: add rcx, qword ptr [rbp - 0x18]
    rcx = t192;

    // 0x14221fe22: pop rbp
    rbp = v2057;

    // 0x1404004ff: mov rsp, r12
    rsp = v7579;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7594;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6996;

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
    rsi = v7618;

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
    rax = v7538;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7671;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7706;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7981;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040050f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x14047b85f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eb2a37: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eb2a45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141eb2a5a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14221ed41: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14221ed50: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xcd;
    *(uint8_t*)0x7fff001fed86 = 0x32;
    *(uint8_t*)0x7fff001fed85 = 0xdd;
    *(uint8_t*)0x7fff001fed84 = 0xfe;
    *(uint8_t*)0x7fff001fed83 = 0x4;
    *(uint8_t*)0x7fff001fed82 = 0x45;
    *(uint8_t*)0x7fff001fed81 = 0xf6;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x14221ed5c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t277;
    *(uint8_t*)0x7fff001fedae = t278;
    *(uint8_t*)0x7fff001fedad = t279;
    *(uint8_t*)0x7fff001fedac = t280;
    *(uint8_t*)0x7fff001fedab = t281;
    *(uint8_t*)0x7fff001fedaa = t282;
    *(uint8_t*)0x7fff001feda9 = t283;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x14221ed68: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t284;
    *(uint8_t*)0x7fff001fed0e = t285;
    *(uint8_t*)0x7fff001fed0d = t286;
    *(uint8_t*)0x7fff001fed0c = t287;
    *(uint8_t*)0x7fff001fed0b = t288;
    *(uint8_t*)0x7fff001fed0a = t289;
    *(uint8_t*)0x7fff001fed09 = t290;
    *(uint64_t*)0x7fff001fed08 = v2831;

    // 0x14221ed74: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2844;

    // 0x14221ed8a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaa6b611fdf7da373;

    // 0x14221ed9d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaa6b611fdf7da374;

    // 0x14221edac: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x14221eddc: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t291;
    *(uint8_t*)0x7fff001fed16 = t292;
    *(uint8_t*)0x7fff001fed15 = t293;
    *(uint8_t*)0x7fff001fed14 = t294;
    *(uint8_t*)0x7fff001fed13 = t295;
    *(uint8_t*)0x7fff001fed12 = t296;
    *(uint8_t*)0x7fff001fed11 = t297;
    *(uint64_t*)0x7fff001fed10 = v2942;

    // 0x14221edef: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t298;
    *(uint8_t*)0x7fff001feda6 = t299;
    *(uint8_t*)0x7fff001feda5 = t300;
    *(uint8_t*)0x7fff001feda4 = t301;
    *(uint8_t*)0x7fff001feda3 = t302;
    *(uint8_t*)0x7fff001feda2 = t303;
    *(uint8_t*)0x7fff001feda1 = t304;
    *(uint64_t*)0x7fff001feda0 = v2959;

    // 0x14221edfe: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2972;

    // 0x14221ee0d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2985;

    // 0x14221ee19: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t305;
    *(uint8_t*)0x7fff001fede6 = t306;
    *(uint8_t*)0x7fff001fede5 = t307;
    *(uint8_t*)0x7fff001fede4 = t308;
    *(uint8_t*)0x7fff001fede3 = t309;
    *(uint8_t*)0x7fff001fede2 = t310;
    *(uint8_t*)0x7fff001fede1 = t311;
    *(uint64_t*)0x7fff001fede0 = v2998;

    // 0x14221ee25: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t312;
    *(uint8_t*)0x7fff001fecfe = t313;
    *(uint8_t*)0x7fff001fecfd = t314;
    *(uint8_t*)0x7fff001fecfc = t315;
    *(uint8_t*)0x7fff001fecfb = t316;
    *(uint8_t*)0x7fff001fecfa = t317;
    *(uint8_t*)0x7fff001fecf9 = t318;
    *(uint64_t*)0x7fff001fecf8 = v3011;

    // 0x14221ee3c: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t319;
    *(uint8_t*)0x7fff001fedce = t320;
    *(uint8_t*)0x7fff001fedcd = t321;
    *(uint8_t*)0x7fff001fedcc = t322;
    *(uint8_t*)0x7fff001fedcb = t323;
    *(uint8_t*)0x7fff001fedca = t324;
    *(uint8_t*)0x7fff001fedc9 = t325;
    *(uint64_t*)0x7fff001fedc8 = v3026;

    // 0x14221ee48: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t326;
    *(uint8_t*)0x7fff001fed06 = t327;
    *(uint8_t*)0x7fff001fed05 = t328;
    *(uint8_t*)0x7fff001fed04 = t329;
    *(uint8_t*)0x7fff001fed03 = t330;
    *(uint8_t*)0x7fff001fed02 = t331;
    *(uint8_t*)0x7fff001fed01 = t332;
    *(uint64_t*)0x7fff001fed00 = v3039;

    // 0x14221ee57: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t333;
    *(uint8_t*)0x7fff001fedb6 = t334;
    *(uint8_t*)0x7fff001fedb5 = t335;
    *(uint8_t*)0x7fff001fedb4 = t336;
    *(uint8_t*)0x7fff001fedb3 = t337;
    *(uint8_t*)0x7fff001fedb2 = t338;
    *(uint8_t*)0x7fff001fedb1 = t339;
    *(uint64_t*)0x7fff001fedb0 = v3052;

    // 0x14221ee63: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x1c;
    *(uint8_t*)0x7fff001fed96 = 0x21;
    *(uint8_t*)0x7fff001fed95 = 0x8d;
    *(uint8_t*)0x7fff001fed94 = 0x32;
    *(uint8_t*)0x7fff001fed93 = 0xec;
    *(uint8_t*)0x7fff001fed92 = 0x19;
    *(uint8_t*)0x7fff001fed91 = 0xc1;
    *(uint64_t*)0x7fff001fed90 = v3065;

    // 0x14221ee6a: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = t312;
    *(uint8_t*)0x7fff001fecf6 = t313;
    *(uint8_t*)0x7fff001fecf5 = t314;
    *(uint8_t*)0x7fff001fecf4 = t315;
    *(uint8_t*)0x7fff001fecf3 = t316;
    *(uint8_t*)0x7fff001fecf2 = t317;
    *(uint8_t*)0x7fff001fecf1 = t318;
    *(uint64_t*)0x7fff001fecf0 = v3011;

    // 0x14221ee8f: mov qword ptr [rcx + rsi], r13
    *(uint8_t*)0x7fff001fecf7 = t291;
    *(uint8_t*)0x7fff001fecf6 = t292;
    *(uint8_t*)0x7fff001fecf5 = t293;
    *(uint8_t*)0x7fff001fecf4 = t294;
    *(uint8_t*)0x7fff001fecf3 = t295;
    *(uint8_t*)0x7fff001fecf2 = t296;
    *(uint8_t*)0x7fff001fecf1 = t297;
    *(uint64_t*)0x7fff001fecf0 = v2942;

    // 0x14221eeb4: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fecf7 = t305;
    *(uint8_t*)0x7fff001fecf6 = t306;
    *(uint8_t*)0x7fff001fecf5 = t307;
    *(uint8_t*)0x7fff001fecf4 = t308;
    *(uint8_t*)0x7fff001fecf3 = t309;
    *(uint8_t*)0x7fff001fecf2 = t310;
    *(uint8_t*)0x7fff001fecf1 = t311;
    *(uint64_t*)0x7fff001fecf0 = v2998;

    // 0x14221eedd: mov qword ptr [rcx + rsi], r13
    *(uint64_t*)0x7fff001fecf0 = v3204;

    // 0x14221ef02: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001fecf7 = t298;
    *(uint8_t*)0x7fff001fecf6 = t299;
    *(uint8_t*)0x7fff001fecf5 = t300;
    *(uint8_t*)0x7fff001fecf4 = t301;
    *(uint8_t*)0x7fff001fecf3 = t302;
    *(uint8_t*)0x7fff001fecf2 = t303;
    *(uint8_t*)0x7fff001fecf1 = t304;
    *(uint64_t*)0x7fff001fecf0 = v2959;

    // 0x14221ef27: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fecf7 = t326;
    *(uint8_t*)0x7fff001fecf6 = t327;
    *(uint8_t*)0x7fff001fecf5 = t328;
    *(uint8_t*)0x7fff001fecf4 = t329;
    *(uint8_t*)0x7fff001fecf3 = t330;
    *(uint8_t*)0x7fff001fecf2 = t331;
    *(uint8_t*)0x7fff001fecf1 = t332;
    *(uint64_t*)0x7fff001fecf0 = v3039;

    // 0x14221ef4c: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001fecf7 = t340;
    *(uint8_t*)0x7fff001fecf6 = t341;
    *(uint8_t*)0x7fff001fecf5 = t342;
    *(uint8_t*)0x7fff001fecf4 = t343;
    *(uint8_t*)0x7fff001fecf3 = t344;
    *(uint8_t*)0x7fff001fecf2 = t345;
    *(uint8_t*)0x7fff001fecf1 = t346;
    *(uint64_t*)0x7fff001fecf0 = v3024;

    // 0x14221ef75: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = t347;
    *(uint8_t*)0x7fff001fecf6 = t348;
    *(uint8_t*)0x7fff001fecf5 = t349;
    *(uint8_t*)0x7fff001fecf4 = t350;
    *(uint8_t*)0x7fff001fecf3 = t351;
    *(uint8_t*)0x7fff001fecf2 = t352;
    *(uint8_t*)0x7fff001fecf1 = t353;
    *(uint64_t*)0x7fff001fecf0 = v3374;

    // 0x14221efbe: mov qword ptr [rax + rsi], rcx
    *(uint64_t*)0x7fff001fecf0 = v3427;

    // 0x14221eff5: mov ecx, edi
    *(bytes<0>*)<sym> = t354;

    // 0x14221eff7: and ecx, edx
    *(bytes<0>*)<sym> = t355;

    // 0x14221eff9: lea r9d, [rdi + 0xc80]
    *(bytes<0>*)<sym> = t356;

    // 0x14221f000: and r9d, edx
    *(bytes<0>*)<sym> = t357;

    // 0x14221f00a: mov ebx, r10d
    *(bytes<0>*)<sym> = t358;

    // 0x14221f00d: and ebx, edx
    *(bytes<0>*)<sym> = t359;

    // 0x14221f00f: cmp r9d, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x14221f012: adc r10d, 0
    *(bytes<0>*)<sym> = t361;

    // 0x14221f016: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001fecf7 = 0x5c;
    *(uint8_t*)0x7fff001fecf6 = 0xe5;
    *(uint8_t*)0x7fff001fecf5 = 0x3f;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0x98;
    *(uint8_t*)0x7fff001fecf2 = 0xd;
    *(uint8_t*)0x7fff001fecf1 = 0xa7;
    *(uint64_t*)0x7fff001fecf0 = v3408;

    // 0x14221f024: and eax, edx
    *(bytes<0>*)<sym> = t362;

    // 0x14221f02d: cmp eax, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x14221f033: movzx eax, cx
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x14221f04d: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3499;

    // 0x14221f059: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x5c;
    *(uint8_t*)0x7fff001fedce = 0xe5;
    *(uint8_t*)0x7fff001fedcd = 0x3f;
    *(uint8_t*)0x7fff001fedcc = 0x82;
    *(uint8_t*)0x7fff001fedcb = 0x98;
    *(uint8_t*)0x7fff001fedca = 0xd;
    *(uint8_t*)0x7fff001fedc9 = 0xa7;
    *(uint64_t*)0x7fff001fedc8 = v3675;

    // 0x14221f087: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe04c43b19c28dc6d;

    // 0x14221f08a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14221f098: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe04c43b19c28dc6e;

    // 0x14221f0ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x139b411e61113490;

    // 0x14221f0b4: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x14221f0c1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x139b411e6111348f;

    // 0x14221f0c4: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x57;
    *(uint8_t*)0x7fff001fedbe = 0x7c;
    *(uint8_t*)0x7fff001fedbd = 0x66;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0xd1;
    *(uint8_t*)0x7fff001fedba = 0xb6;
    *(uint8_t*)0x7fff001fedb9 = 0xc8;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x14221f0d0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3802;

    // 0x14221f10a: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xfb;
    *(uint8_t*)0x7fff001fed1e = 0xad;
    *(uint8_t*)0x7fff001fed1d = 0x91;
    *(uint8_t*)0x7fff001fed1c = 0x34;
    *(uint8_t*)0x7fff001fed1b = 0x1a;
    *(uint8_t*)0x7fff001fed1a = 0x35;
    *(uint8_t*)0x7fff001fed19 = 0x8f;
    *(uint64_t*)0x7fff001fed18 = v3883;

    // 0x14221f141: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3963;

    // 0x14221f1b1: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14221f1d0: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3980;

    // 0x14221f1e5: cmp rbx, rdx
    *(bytes<0>*)<sym> = v4037;

    // 0x14221f200: cmp r14, r8
    *(bytes<0>*)<sym> = t366;

    // 0x14221f203: adc esi, r12d
    *(bytes<0>*)<sym> = t367;

    // 0x14221f215: cmp r14, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221f23f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
    *(uint64_t*)0x7fff001fee20 = v4319;

    // 0x14221f33c: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t375;
    *(uint8_t*)0x7fff001fed36 = t376;
    *(uint8_t*)0x7fff001fed35 = t377;
    *(uint8_t*)0x7fff001fed34 = t378;
    *(uint8_t*)0x7fff001fed33 = t379;
    *(uint8_t*)0x7fff001fed32 = t380;
    *(uint8_t*)0x7fff001fed31 = t381;
    *(uint64_t*)0x7fff001fed30 = v4635;

    // 0x14221f387: cmp r10, rax
    *(bytes<0>*)<sym> = t382;

    // 0x14221f38d: and edx, edi
    *(bytes<0>*)<sym> = t383;

    // 0x14221f42a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x9f;
    *(uint8_t*)0x7fff001fed5e = 0xd9;
    *(uint8_t*)0x7fff001fed5d = 0xa9;
    *(uint8_t*)0x7fff001fed5c = 0x25;
    *(uint8_t*)0x7fff001fed5b = 0xd0;
    *(uint8_t*)0x7fff001fed5a = 0x5e;
    *(uint8_t*)0x7fff001fed59 = 0xb2;
    *(uint64_t*)0x7fff001fed58 = v4914;

    // 0x14221f44b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xa1;
    *(uint8_t*)0x7fff001fed66 = 0xc9;
    *(uint8_t*)0x7fff001fed65 = 0xb3;
    *(uint8_t*)0x7fff001fed64 = 0x80;
    *(uint8_t*)0x7fff001fed63 = 0x28;
    *(uint8_t*)0x7fff001fed62 = 0x32;
    *(uint8_t*)0x7fff001fed61 = 0xd4;
    *(uint64_t*)0x7fff001fed60 = v4954;

    // 0x14221f491: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x5;
    *(uint8_t*)0x7fff001fed6e = 0x4e;
    *(uint8_t*)0x7fff001fed6d = 0xbb;
    *(uint8_t*)0x7fff001fed6c = 0x1a;
    *(uint8_t*)0x7fff001fed6b = 0x17;
    *(uint8_t*)0x7fff001fed6a = 0xee;
    *(uint8_t*)0x7fff001fed69 = 0x6b;
    *(uint64_t*)0x7fff001fed68 = v5034;

    // 0x14221f4ad: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5075;

    // 0x14221f4e2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5135;

    // 0x14221f515: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x5a;
    *(uint8_t*)0x7fff001fed3e = 0xa1;
    *(uint8_t*)0x7fff001fed3d = 0x46;
    *(uint8_t*)0x7fff001fed3c = 0x59;
    *(uint8_t*)0x7fff001fed3b = 0xd2;
    *(uint8_t*)0x7fff001fed3a = 0x18;
    *(uint8_t*)0x7fff001fed39 = 0x8d;
    *(uint64_t*)0x7fff001fed38 = v5206;

    // 0x14221f526: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t384;
    *(uint8_t*)0x7fff001fedd6 = t385;
    *(uint8_t*)0x7fff001fedd5 = t386;
    *(uint8_t*)0x7fff001fedd4 = t387;
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint64_t*)0x7fff001fedd0 = v5226;

    // 0x14221f5b5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x82;
    *(uint8_t*)0x7fff001fed4e = 0x53;
    *(uint8_t*)0x7fff001fed4d = 0x8f;
    *(uint8_t*)0x7fff001fed4c = 0x1b;
    *(uint8_t*)0x7fff001fed4b = 0x38;
    *(uint8_t*)0x7fff001fed4a = 0x28;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v5388;

    // 0x14221f5f8: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xa8;
    *(uint8_t*)0x7fff001fed46 = 0x5e;
    *(uint8_t*)0x7fff001fed45 = 0xc8;
    *(uint8_t*)0x7fff001fed44 = 0xca;
    *(uint8_t*)0x7fff001fed43 = 0x78;
    *(uint8_t*)0x7fff001fed42 = 0xc5;
    *(uint8_t*)0x7fff001fed41 = 0x9a;
    *(uint64_t*)0x7fff001fed40 = v5468;

    // 0x14221f603: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5486;

    // 0x14221f622: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5530;

    // 0x14221f675: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x50;
    *(uint8_t*)0x7fff001fed56 = 0xf2;
    *(uint8_t*)0x7fff001fed55 = 0xb8;
    *(uint8_t*)0x7fff001fed54 = 0x6a;
    *(uint8_t*)0x7fff001fed53 = 0x9e;
    *(uint8_t*)0x7fff001fed52 = 0x4a;
    *(uint8_t*)0x7fff001fed51 = 0x13;
    *(uint64_t*)0x7fff001fed50 = v5632;

    // 0x14221f6b7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5543;

    // 0x14221f6ff: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5802;

    // 0x14221f7e6: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6067;

    // 0x14221f802: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6095;

    // 0x14221f838: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t391;
    *(uint8_t*)0x7fff001fed76 = t392;
    *(uint8_t*)0x7fff001fed75 = t393;
    *(uint8_t*)0x7fff001fed74 = t394;
    *(uint8_t*)0x7fff001fed73 = t395;
    *(uint8_t*)0x7fff001fed72 = t396;
    *(uint8_t*)0x7fff001fed71 = t397;
    *(uint64_t*)0x7fff001fed70 = v6168;

    // 0x14221f87f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v6276;

    // 0x14221f887: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6295;

    // 0x14221f898: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6315;

    // 0x14221f8a9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6335;

    // 0x14221f8b2: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6354;

    // 0x14221f8d4: mov eax, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x14221f8d6: and eax, 0x7d4cd0
    *(bytes<0>*)<sym> = t406;

    // 0x14221f8db: add eax, eax
    *(bytes<0>*)<sym> = t407;

    // 0x14221f8e2: lea ebx, [rcx + rdi]
    *(bytes<0>*)<sym> = t408;

    // 0x14221f8ea: and ebx, esi
    *(bytes<0>*)<sym> = t409;

    // 0x14221f8ec: neg eax
    *(bytes<0>*)<sym> = t410;

    // 0x14221f8ee: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t411;

    // 0x14221f8f1: add edx, 0x27d4cd0
    *(bytes<0>*)<sym> = t412;

    // 0x14221f8f7: and edx, esi
    *(bytes<0>*)<sym> = t413;

    // 0x14221f907: and esi, 0x27bc905
    *(bytes<0>*)<sym> = t414;

    // 0x14221f910: cmp ebx, edi
    *(bytes<0>*)<sym> = t415;

    // 0x14221f918: cmp edx, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x14221f91e: add r8d, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x14221f927: lea eax, [r8 + r10]
    *(bytes<0>*)<sym> = t418;

    // 0x14221f92d: sub eax, esi
    *(bytes<0>*)<sym> = t419;

    // 0x14221f92f: sub eax, edi
    *(bytes<0>*)<sym> = t420;

    // 0x14221f940: and ebx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x14221f942: and r11d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x14221f950: and ecx, 0x805
    *(bytes<0>*)<sym> = t423;

    // 0x14221f958: cmp ebx, r10d
    *(bytes<0>*)<sym> = t424;

    // 0x14221f961: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t425;

    // 0x14221f96c: and r10d, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x14221f96f: or r10d, eax
    *(bytes<0>*)<sym> = t427;

    // 0x14221f972: add esi, edi
    *(bytes<0>*)<sym> = t428;

    // 0x14221f974: neg esi
    *(bytes<0>*)<sym> = t429;

    // 0x14221f978: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t430;

    // 0x14221f981: and eax, edi
    *(bytes<0>*)<sym> = t431;

    // 0x14221f985: cmp r11d, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x14221f98c: or esi, eax
    *(bytes<0>*)<sym> = t433;

    // 0x14221f98e: add esi, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14221f990: add r10d, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x14221f993: sub r10d, esi
    *(bytes<0>*)<sym> = t436;

    // 0x14221f996: add r10d, 0xc02
    *(bytes<0>*)<sym> = t437;

    // 0x14221f9c6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6815;

    // 0x14221f9ec: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6878;

    // 0x14221fa35: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6956;

    // 0x14221fa6d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7034;

    // 0x14221fa78: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t438;
    *(uint8_t*)0x7fff001feda6 = t439;
    *(uint8_t*)0x7fff001feda5 = t440;
    *(uint8_t*)0x7fff001feda4 = t441;
    *(uint8_t*)0x7fff001feda3 = t442;
    *(uint8_t*)0x7fff001feda2 = t443;
    *(uint8_t*)0x7fff001feda1 = t444;
    *(uint64_t*)0x7fff001feda0 = v7056;

    // 0x14221fa8a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t445;
    *(uint8_t*)0x7fff001fee06 = t446;
    *(uint8_t*)0x7fff001fee05 = t447;
    *(uint8_t*)0x7fff001fee04 = t448;
    *(uint8_t*)0x7fff001fee03 = t449;
    *(uint8_t*)0x7fff001fee02 = t450;
    *(uint8_t*)0x7fff001fee01 = t451;
    *(uint64_t*)0x7fff001fee00 = v7079;

    // 0x14221fa95: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
    *(uint64_t*)0x7fff001fee20 = v7102;

    // 0x14221fae4: cmp esi, edx
    *(bytes<0>*)<sym> = 0xf24942;

    // 0x14221faf2: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffd7c;

    // 0x14221fb32: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x1c50e07;

    // 0x14221fb3b: cmp edx, r13d
    *(bytes<0>*)<sym> = 0xfd75fff4;

    // 0x14221fb59: mov qword ptr [rdx + r12], r13
    *(uint8_t*)0x7fff001ff00f = t459;
    *(uint8_t*)0x7fff001ff00e = t460;
    *(uint8_t*)0x7fff001ff00d = t461;
    *(uint8_t*)0x7fff001ff00c = t462;
    *(uint8_t*)0x7fff001ff00b = t463;
    *(uint8_t*)0x7fff001ff00a = t464;
    *(uint8_t*)0x7fff001ff009 = t465;
    *(uint64_t*)0x7fff001ff008 = v7392;

    // 0x14221fb63: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x175fff4;

    // 0x14221fbf1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t466;
    *(uint8_t*)0x7fff001fee46 = t467;
    *(uint8_t*)0x7fff001fee45 = t468;
    *(uint8_t*)0x7fff001fee44 = t469;
    *(uint8_t*)0x7fff001fee43 = t470;
    *(uint8_t*)0x7fff001fee42 = t471;
    *(uint8_t*)0x7fff001fee41 = t472;
    *(uint64_t*)0x7fff001fee40 = v7581;

    // 0x14221fbfc: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7594;

    // 0x14221fc01: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t473;
    *(uint8_t*)0x7fff001fee76 = t474;
    *(uint8_t*)0x7fff001fee75 = t475;
    *(uint8_t*)0x7fff001fee74 = t476;
    *(uint8_t*)0x7fff001fee73 = t477;
    *(uint8_t*)0x7fff001fee72 = t478;
    *(uint8_t*)0x7fff001fee71 = t479;
    *(uint64_t*)0x7fff001fee70 = v6996;

    // 0x14221fc0d: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t480;
    *(uint8_t*)0x7fff001feece = t481;
    *(uint8_t*)0x7fff001feecd = t482;
    *(uint8_t*)0x7fff001feecc = t483;
    *(uint8_t*)0x7fff001feecb = t484;
    *(uint8_t*)0x7fff001feeca = t485;
    *(uint8_t*)0x7fff001feec9 = t486;
    *(uint64_t*)0x7fff001feec8 = v7618;

    // 0x14221fc15: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v7538;

    // 0x14221fc33: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
    *(uint64_t*)0x7fff001fef40 = v7671;

    // 0x14221fc51: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v7706;

    // 0x14221fc7b: cmp eax, 0x3a68be2
    *(bytes<0>*)<sym> = 0xfcffee20;

    // 0x14221fca0: cmp edx, 0x23af1f9
    *(bytes<0>*)<sym> = 0x8aeea2;

    // 0x14221fcae: cmp r14d, 0x2debaae
    *(bytes<0>*)<sym> = 0x8aeea2;

    // 0x14221fcfe: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7981;

    // 0x14221fd6b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xdb;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0xb;
    *(uint8_t*)0x7fff001fefdc = 0x8c;
    *(uint8_t*)0x7fff001fefdb = 0x31;
    *(uint8_t*)0x7fff001fefda = 0x5e;
    *(uint8_t*)0x7fff001fefd9 = 0xd6;
    *(uint64_t*)0x7fff001fefd8 = v8093;

    // 0x14221fd8b: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t508;
    *(uint8_t*)0x7fff001fefe6 = t509;
    *(uint8_t*)0x7fff001fefe5 = t510;
    *(uint8_t*)0x7fff001fefe4 = t511;
    *(uint8_t*)0x7fff001fefe3 = t512;
    *(uint8_t*)0x7fff001fefe2 = t513;
    *(uint8_t*)0x7fff001fefe1 = t514;
    *(uint64_t*)0x7fff001fefe0 = v8124;

    // 0x140400502: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x140400507;

    // 0x14040050f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x140400513;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;
```
