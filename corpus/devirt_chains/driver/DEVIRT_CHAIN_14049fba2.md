# Devirtualized pseudocode — chain driver_14049fba2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049fba2` |
| seed | `0x2a9548ea29186216` |
| insns_emulated | `4000` |
| expected_insns | `865` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xef53a66e142cc198` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 869 |
| raw mem_writes | 7083 |
| stmts after lifting | 1952 |
| constant-only writes before fold | 1105 |
| constant-only writes after fold  | 1105 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 549 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.96 |

## Final register state (meta.final_regs)

```
   rax = 0xef53a66e142ca9d4
   rcx = 0x5483420587683052
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xef53a66e142cc19a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x0)
    t2 = (v3292 - v3279)
    t3 = (v3313 + v3294)
    t4 = (v3478 ^ v3476)
    t5 = (v3482 * v3476)
    t6 = (v3493 >> 0x3c)
    t7 = (v3502 >> 0x3a)
    t8 = zext<?>(v3513)
    t9 = (v3506 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t10 = (v3516 ^ v3489)
   t11 = (v3523 * v3476)
   t12 = (v3536 ^ v3534)
   t13 = (v3538 * v3534)
   t14 = (v3549 >> 0x3c)
   t15 = (v3558 >> 0x3a)
   t16 = zext<?>(v3569)
   t17 = (v3562 >> (zext<64>(extract<7:0>(v3551)) & 0x3f))
   t18 = (v3572 ^ v3545)
   t19 = (v3579 * v3534)
   t20 = (v3530 ^ v3586)
   t21 = (v3597 ^ v3590)
   t22 = (v3608 ^ v3606)
   t23 = (v3612 * v3606)
   t24 = (v3623 >> 0x3c)
   t25 = (v3632 >> 0x3a)
   t26 = zext<?>(v3643)
   t27 = (v3636 >> (zext<64>(extract<7:0>(v3625)) & 0x3f))
   t28 = (v3646 ^ v3619)
   t29 = (v3653 * v3606)
   t30 = (v3660 ^ v3586)
   t31 = (v3671 ^ v3664)
   t32 = (v3673 | v3599)
   t33 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t34 = (v3702 ^ v3700)
   t35 = (v3715 * v3700)
   t36 = (v3726 >> 0x3c)
   t37 = (v3735 >> 0x3a)
   t38 = zext<?>(v3746)
   t39 = (v3739 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
   t40 = (v3749 ^ v3722)
   t41 = (v3756 * v3700)
   t42 = (v3763 ^ v3586)
   t43 = concat(0x0, ((v3782 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3788)
   t45 = (v3811 ^ v3809)
   t46 = (v3813 * v3809)
   t47 = (v3824 >> 0x3c)
   t48 = (v3833 >> 0x3a)
   t49 = zext<?>(v3844)
   t50 = (v3837 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t51 = (v3847 ^ v3820)
   t52 = (v3854 * v3809)
   t53 = (v3861 ^ v3586)
   t54 = (v3906 + v3885)
   t55 = (v3908 * v3796)
   t56 = (v4166 - v3920)
   t57 = (v4372 - v3920)
   t58 = (v4374 - v4176)
   t59 = (v4401 + v4393)
   t60 = (v4417 ^ v4415)
   t61 = (v4419 * v4415)
   t62 = (v4430 >> 0x3c)
   t63 = (v4469 >> 0x2e)
   t64 = zext<?>(v4480)
   t65 = (v4473 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
   t66 = (v4494 + v3920)
   t67 = (v4526 - v4518)
   t68 = (v4540 ^ v4538)
   t69 = (v4542 * v4538)
   t70 = (v4553 >> 0x3c)
   t71 = (v4562 >> 0x2e)
   t72 = zext<?>(v4573)
   t73 = (v4566 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t74 = (v4483 ^ v4426)
   t75 = (v4583 * v4415)
   t76 = (v4576 ^ v4549)
   t77 = (v4594 * v4538)
   t78 = (v4601 ^ v4590)
   t79 = (v4614 ^ v4612)
   t80 = (v4616 * v4612)
   t81 = (v4627 >> 0x3c)
   t82 = (v4636 >> 0x2e)
   t83 = zext<?>(v4647)
   t84 = (v4640 >> (zext<64>(extract<7:0>(v4629)) & 0x3f))
   t85 = (v4657 ^ v4605)
   t86 = (v4650 ^ v4623)
   t87 = (v4666 * v4612)
   t88 = (v4673 ^ v4590)
   t89 = (v4684 ^ v4677)
   t90 = (v4686 | v4659)
   t91 = concat(extract<63:8>(v4623), ((v4739 == 1) ? 0x1 : 0x0))
   t92 = (v4745 ^ v4743)
   t93 = (v4747 * v4743)
   t94 = (v4758 >> 0x3c)
   t95 = (v4767 >> 0x2e)
   t96 = zext<?>(v4778)
   t97 = (v4771 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
   t98 = (v4781 ^ v4754)
   t99 = (v4788 * v4743)
  t100 = concat(extract<63:8>(v4623), 0x0)
  t101 = (v4795 ^ v4590)
  t102 = concat(0x0, ((v4828 == 1) ? 0x1 : 0x0))
  t103 = (v4834 ^ v4832)
  t104 = (v4836 * v4832)
  t105 = (v4847 >> 0x3c)
  t106 = (v4856 >> 0x2e)
  t107 = zext<?>(v4867)
  t108 = (v4860 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
  t109 = (v4870 ^ v4843)
  t110 = (v4897 * v4832)
  t111 = (v4904 ^ v4590)
  t112 = (v4926 - v3920)
  t113 = (v4928 - v4176)
  t114 = (v4960 + v4952)
  t115 = (v5349 - v3920)
  t116 = (v5351 - v4176)
  t117 = (v5393 + v5385)
  t118 = (v3920 + v5405)
  t119 = (v5418 + v4494)
  t120 = (v5442 + v5465)
  t121 = (v5496 & v5494)
  t122 = (v5498 + v5498)
  t123 = (v5494 + v4413)
  t124 = (v5513 - v5505)
  t125 = (v5533 & v5531)
  t126 = (v5521 & v5531)
  t127 = (v5549 >> 0x28)
  t128 = (v4413 >> 0x27)
  t129 = zext<?>(v5565)
  t130 = (v5523 & v5531)
  t131 = concat(0x0, (((~(v5589) & ~(v5593)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5597)
  t133 = zext<?>(v5613)
  t134 = zext<?>(v5622)
  t135 = zext<?>(v5631)
  t136 = (v5632 << 0x28)
  t137 = (v5640 | v5573)
  t138 = (v5706 - v5647)
  t139 = (v5821 - v5993)
  t140 = (v6263 + v3279)
  t141 = (v6273 - v6256)
  t142 = (v6265 + v6256)
  t143 = (v6314 + v3610)
  t144 = (v6316 - v6256)
  t145 = (v6081 * v6365)
  t146 = (v6373 - v6371)
  t147 = (v6383 - v6371)
  t148 = (v6393 - v6367)
  t149 = (v6357 + v6403)
  t150 = (v6403 + v5342)
  t151 = (v6449 - v6433)
  t152 = (v6471 + v6463)
  t153 = (v6489 + v6481)
  t154 = (v6524 * v6365)
  t155 = (v6536 - v6532)
  t156 = (v6546 + v6532)
  t157 = (v6579 + v6375)
  t158 = (v6581 * v6365)
  t159 = (v6593 - v6589)
  t160 = (v6603 + v6595)
  t161 = (v6395 + v6589)
  t162 = (v6621 + v6613)
  t163 = (v6678 * v6365)
  t164 = -(v6686)
  t165 = (v6698 + v6690)
  t166 = (v6690 - v6708)
  t167 = (v6720 + v6712)
  t168 = (v6742 + v6734)
  t169 = (v6764 + v6756)
  t170 = (v6786 + v6778)
  t171 = (v6800 + v6686)
  t172 = (v6808 + v6708)
  t173 = (v6856 + v6848)
  t174 = (v6858 + v5475)
  t175 = (v7044 * v7042)
  t176 = (v7050 >> 0x20)
  t177 = (v7059 >> 0x3c)
  t178 = (v7052 >> (zext<64>(extract<7:0>(v7061)) & 0x3f))
  t179 = (v7068 ^ v7046)
  t180 = (v7075 * v7042)
  t181 = (v7082 ^ v7038)
  t182 = (v7106 * v7086)
  t183 = (v7112 ^ v7038)
  t184 = (v7114 ^ v7108)
  t185 = (v7086 * v7040)
  t186 = (v7132 - v7128)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2054)
  t202 = extract<55:48>(v2054)
  t203 = extract<47:40>(v2054)
  t204 = extract<39:32>(v2054)
  t205 = extract<31:24>(v2054)
  t206 = extract<23:16>(v2054)
  t207 = extract<15:8>(v2054)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2053)
  t230 = extract<55:48>(v2053)
  t231 = extract<47:40>(v2053)
  t232 = extract<39:32>(v2053)
  t233 = extract<31:24>(v2053)
  t234 = extract<23:16>(v2053)
  t235 = extract<15:8>(v2053)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v2403)
  t251 = extract<55:48>(v2403)
  t252 = extract<47:40>(v2403)
  t253 = extract<39:32>(v2403)
  t254 = extract<31:24>(v2403)
  t255 = extract<23:16>(v2403)
  t256 = extract<15:8>(v2403)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v3279)
  t272 = extract<55:48>(v3279)
  t273 = extract<47:40>(v3279)
  t274 = extract<39:32>(v3279)
  t275 = extract<31:24>(v3279)
  t276 = extract<23:16>(v3279)
  t277 = extract<15:8>(v3279)
  t278 = extract<63:56>(v3294)
  t279 = extract<55:48>(v3294)
  t280 = extract<47:40>(v3294)
  t281 = extract<39:32>(v3294)
  t282 = extract<31:24>(v3294)
  t283 = extract<23:16>(v3294)
  t284 = extract<15:8>(v3294)
  t285 = extract<63:56>(v3315)
  t286 = extract<55:48>(v3315)
  t287 = extract<47:40>(v3315)
  t288 = extract<39:32>(v3315)
  t289 = extract<31:24>(v3315)
  t290 = extract<23:16>(v3315)
  t291 = extract<15:8>(v3315)
  t292 = extract<31:0>(v3495)
  t293 = extract<31:0>(v3551)
  t294 = extract<31:0>(v3625)
  t295 = extract<63:56>(v3610)
  t296 = extract<55:48>(v3610)
  t297 = extract<47:40>(v3610)
  t298 = extract<39:32>(v3610)
  t299 = extract<31:24>(v3610)
  t300 = extract<23:16>(v3610)
  t301 = extract<15:8>(v3610)
  t302 = extract<31:0>(v3728)
  t303 = (v3767 - v3774)
  t304 = (extract<31:0>(v3786) & extract<31:0>(v3698))
  t305 = extract<63:56>(v3789)
  t306 = extract<55:48>(v3789)
  t307 = extract<47:40>(v3789)
  t308 = extract<39:32>(v3789)
  t309 = extract<31:24>(v3788)
  t310 = extract<23:16>(v3788)
  t311 = extract<15:8>(v3788)
  t312 = extract<31:0>(v3826)
  t313 = extract<63:56>(v3865)
  t314 = extract<55:48>(v3865)
  t315 = extract<47:40>(v3865)
  t316 = extract<39:32>(v3865)
  t317 = extract<31:24>(v3865)
  t318 = extract<23:16>(v3865)
  t319 = extract<15:8>(v3865)
  t320 = extract<63:56>(v4176)
  t321 = extract<55:48>(v4176)
  t322 = extract<47:40>(v4176)
  t323 = extract<39:32>(v4176)
  t324 = extract<31:24>(v4176)
  t325 = extract<23:16>(v4176)
  t326 = extract<15:8>(v4176)
  t327 = extract<31:0>(v4432)
  t328 = extract<63:56>(v4494)
  t329 = extract<55:48>(v4494)
  t330 = extract<47:40>(v4494)
  t331 = extract<39:32>(v4494)
  t332 = extract<31:24>(v4494)
  t333 = extract<23:16>(v4494)
  t334 = extract<15:8>(v4494)
  t335 = extract<31:0>(v4555)
  t336 = extract<31:0>(v4629)
  t337 = extract<31:0>(v4760)
  t338 = (v4806 - v4813)
  t339 = extract<31:0>(v4849)
  t340 = extract<63:56>(v4908)
  t341 = extract<55:48>(v4908)
  t342 = extract<47:40>(v4908)
  t343 = extract<39:32>(v4908)
  t344 = extract<31:24>(v4908)
  t345 = extract<23:16>(v4908)
  t346 = extract<15:8>(v4908)
  t347 = extract<63:56>(v5475)
  t348 = extract<55:48>(v5475)
  t349 = extract<47:40>(v5475)
  t350 = extract<39:32>(v5475)
  t351 = extract<31:24>(v5475)
  t352 = extract<23:16>(v5475)
  t353 = extract<15:8>(v5475)
  t354 = (extract<31:0>(v5558) & 0x82e9f0)
  t355 = (v5573 - v5542)
  t356 = (extract<31:0>(v5595) | v5565)
  t357 = (v5542 - v5535)
  t358 = (extract<31:0>(v5551) + zext<?>(v5607))
  t359 = (v5613 - v5597)
  t360 = (v5622 + 0x4174f8)
  t361 = extract<63:56>(v5720)
  t362 = extract<55:48>(v5720)
  t363 = extract<47:40>(v5720)
  t364 = extract<39:32>(v5720)
  t365 = extract<31:24>(v5720)
  t366 = extract<23:16>(v5720)
  t367 = extract<15:8>(v5720)
  t368 = extract<63:56>(v6295)
  t369 = extract<55:48>(v6295)
  t370 = extract<47:40>(v6295)
  t371 = extract<39:32>(v6295)
  t372 = extract<31:24>(v6295)
  t373 = extract<23:16>(v6295)
  t374 = extract<15:8>(v6295)
  t375 = extract<63:56>(v6336)
  t376 = extract<55:48>(v6336)
  t377 = extract<47:40>(v6336)
  t378 = extract<39:32>(v6336)
  t379 = extract<31:24>(v6336)
  t380 = extract<23:16>(v6336)
  t381 = extract<15:8>(v6336)
  t382 = extract<63:56>(v6503)
  t383 = extract<55:48>(v6503)
  t384 = extract<47:40>(v6503)
  t385 = extract<39:32>(v6503)
  t386 = extract<31:24>(v6503)
  t387 = extract<23:16>(v6503)
  t388 = extract<15:8>(v6503)
  t389 = extract<63:56>(v6560)
  t390 = extract<55:48>(v6560)
  t391 = extract<47:40>(v6560)
  t392 = extract<39:32>(v6560)
  t393 = extract<31:24>(v6560)
  t394 = extract<23:16>(v6560)
  t395 = extract<15:8>(v6560)
  t396 = extract<63:56>(v6635)
  t397 = extract<55:48>(v6635)
  t398 = extract<47:40>(v6635)
  t399 = extract<39:32>(v6635)
  t400 = extract<31:24>(v6635)
  t401 = extract<23:16>(v6635)
  t402 = extract<15:8>(v6635)
  t403 = extract<63:56>(v6914)
  t404 = extract<55:48>(v6914)
  t405 = extract<47:40>(v6914)
  t406 = extract<39:32>(v6914)
  t407 = extract<31:24>(v6914)
  t408 = extract<23:16>(v6914)
  t409 = extract<15:8>(v6914)
  t410 = extract<63:56>(v6922)
  t411 = extract<55:48>(v6922)
  t412 = extract<47:40>(v6922)
  t413 = extract<39:32>(v6922)
  t414 = extract<31:24>(v6922)
  t415 = extract<23:16>(v6922)
  t416 = extract<15:8>(v6922)
  t417 = extract<63:56>(v6954)
  t418 = extract<55:48>(v6954)
  t419 = extract<47:40>(v6954)
  t420 = extract<39:32>(v6954)
  t421 = extract<31:24>(v6954)
  t422 = extract<23:16>(v6954)
  t423 = extract<15:8>(v6954)
  t424 = extract<63:56>(v6952)
  t425 = extract<55:48>(v6952)
  t426 = extract<47:40>(v6952)
  t427 = extract<39:32>(v6952)
  t428 = extract<31:24>(v6952)
  t429 = extract<23:16>(v6952)
  t430 = extract<15:8>(v6952)
  t431 = extract<7:0>(v7134)
  t432 = (0x2 * extract<7:0>(v7134))
  t433 = (0x3 * extract<7:0>(v7134))
  t434 = (0x4 * extract<7:0>(v7134))
  t435 = (0x5 * extract<7:0>(v7134))
  t436 = (0x6 * extract<7:0>(v7134))
  t437 = (0x7 * extract<7:0>(v7134))
  t438 = (0x8 * extract<7:0>(v7134))
  t439 = (0x9 * extract<7:0>(v7134))
  t440 = (0xa * extract<7:0>(v7134))
  t441 = (0xb * extract<7:0>(v7134))
  t442 = (0xc * extract<7:0>(v7134))
  t443 = (0xd * extract<7:0>(v7134))
  t444 = (0xe * extract<7:0>(v7134))
  t445 = (0xf * extract<7:0>(v7134))
  t446 = (0x10 * extract<7:0>(v7134))
  t447 = (0x11 * extract<7:0>(v7134))
  t448 = (0x12 * extract<7:0>(v7134))
  t449 = (0x13 * extract<7:0>(v7134))
  t450 = (0x14 * extract<7:0>(v7134))
  t451 = (0x15 * extract<7:0>(v7134))
  t452 = (0x16 * extract<7:0>(v7134))
  t453 = (0x17 * extract<7:0>(v7134))
  t454 = (0x18 * extract<7:0>(v7134))
  t455 = (0x19 * extract<7:0>(v7134))
  t456 = (0x1a * extract<7:0>(v7134))
  t457 = (0x1b * extract<7:0>(v7134))
  t458 = (0x1c * extract<7:0>(v7134))
  t459 = (0x1d * extract<7:0>(v7134))
  t460 = (0x1e * extract<7:0>(v7134))
  t461 = (0x1f * extract<7:0>(v7134))
  t462 = (0x20 * extract<7:0>(v7134))
  t463 = (0x21 * extract<7:0>(v7134))
  t464 = (0x22 * extract<7:0>(v7134))
  t465 = (0x23 * extract<7:0>(v7134))
  t466 = (0x24 * extract<7:0>(v7134))
  t467 = (0x25 * extract<7:0>(v7134))
  t468 = (0x26 * extract<7:0>(v7134))
  t469 = (0x27 * extract<7:0>(v7134))
  t470 = (0x28 * extract<7:0>(v7134))
  t471 = (0x29 * extract<7:0>(v7134))
  t472 = (0x2a * extract<7:0>(v7134))
  t473 = (0x2b * extract<7:0>(v7134))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14116c610: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427afe6d: mov rbp, rsp
    rbp = v2796;

    // 0x1427afe77: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1427afe86: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2757;

    // 0x1427afea8: seta sil
    rsi = t1;

    // 0x1427afec3: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2742;

    // 0x1427aff07: add rsi, rax
    rsi = v2902;

    // 0x1427aff28: mov r10, rbx
    r10 = v2877;

    // 0x1427aff32: mov rdx, r10
    rdx = v2975;

    // 0x1427aff3c: mov r13, r8
    r13 = v2831;

    // 0x1427aff43: mov r8, r10
    r8 = v2975;

    // 0x1427aff78: mov r9, rbx
    r9 = v2877;

    // 0x1427aff82: mov rdx, r9
    rdx = v3078;

    // 0x1427aff89: mov r10, r9
    r10 = v3078;

    // 0x1427aff96: xor r10, r9
    r10 = v3078;

    // 0x1427aff9d: mov r14, r10
    r14 = v3118;

    // 0x1427affaa: mov r9, rbx
    r9 = v2877;

    // 0x1427affb4: mov rdx, r9
    rdx = v3135;

    // 0x1427affbb: mov r10, r9
    r10 = v3135;

    // 0x1427affc8: xor r10, r9
    r10 = v3135;

    // 0x1427affe9: mov r10, rbx
    r10 = v2877;

    // 0x1427affec: mov r15, rbx
    r15 = v2877;

    // 0x1427afffd: mov rdx, r10
    rdx = v3219;

    // 0x1427b0004: mov r11, r10
    r11 = v3219;

    // 0x1427b0011: xor r11, r10
    r11 = v3219;

    // 0x1427b0028: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1427b0041: sub rdx, rsi
    rdx = t2;

    // 0x1427b004b: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1427b0053: add rsi, rdx
    rsi = t3;

    // 0x1427b0086: mov r10, r15
    r10 = v3199;

    // 0x1427b0090: mov rdx, r10
    rdx = v3389;

    // 0x1427b0097: mov r11, r10
    r11 = v3389;

    // 0x1427b00c5: mov r14, rcx
    r14 = v3454;

    // 0x1427b00cf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1427b00e1: mov r10, rcx
    r10 = v3474;

    // 0x1427b00e4: mov rbx, rcx
    rbx = v3474;

    // 0x1427b00e7: xor r10, r8
    r10 = t4;

    // 0x1427b00ea: imul r10, r8
    r10 = t5;

    // 0x1427b00ee: mov rdx, r10
    rdx = v3489;

    // 0x1427b00f1: shr rdx, 0x3c
    rdx = t6;

    // 0x1427b00f5: mov r9, r10
    r9 = v3489;

    // 0x1427b00fa: shr r9, cl
    r9 = t7;

    // 0x1427b00fd: mov ecx, edx
    rcx = t8;

    // 0x1427b00ff: shr r9, cl
    r9 = t9;

    // 0x1427b0102: xor r9, r10
    r9 = t10;

    // 0x1427b0105: imul r9, r8
    r9 = t11;

    // 0x1427b0113: mov r11, rbx
    r11 = v3480;

    // 0x1427b0116: xor r11, r10
    r11 = t12;

    // 0x1427b0119: imul r11, r10
    r11 = t13;

    // 0x1427b011d: mov rdx, r11
    rdx = v3545;

    // 0x1427b0120: shr rdx, 0x3c
    rdx = t14;

    // 0x1427b0124: mov r8, r11
    r8 = v3545;

    // 0x1427b0129: shr r8, cl
    r8 = t15;

    // 0x1427b012c: mov ecx, edx
    rcx = t16;

    // 0x1427b012e: shr r8, cl
    r8 = t17;

    // 0x1427b0131: xor r8, r11
    r8 = t18;

    // 0x1427b0134: imul r8, r10
    r8 = t19;

    // 0x1427b0138: xor r9, r8
    r9 = t20;

    // 0x1427b0145: xor r10, r9
    r10 = t21;

    // 0x1427b0152: mov r11, rbx
    r11 = v3480;

    // 0x1427b0155: mov r15, rbx
    r15 = v3480;

    // 0x1427b0158: xor r11, r9
    r11 = t22;

    // 0x1427b015b: imul r11, r9
    r11 = t23;

    // 0x1427b015f: mov rdx, r11
    rdx = v3619;

    // 0x1427b0162: shr rdx, 0x3c
    rdx = t24;

    // 0x1427b0166: mov rbx, r11
    rbx = v3619;

    // 0x1427b016b: shr rbx, cl
    rbx = t25;

    // 0x1427b016e: mov ecx, edx
    rcx = t26;

    // 0x1427b0170: shr rbx, cl
    rbx = t27;

    // 0x1427b0173: xor rbx, r11
    rbx = t28;

    // 0x1427b0176: imul rbx, r9
    rbx = t29;

    // 0x1427b017a: xor rbx, r8
    rbx = t30;

    // 0x1427b0187: xor rcx, rbx
    rcx = t31;

    // 0x1427b0190: or rcx, r10
    rcx = t32;

    // 0x1427b0193: sete bl
    rbx = t33;

    // 0x1427b01a0: mov r10, r15
    r10 = v3610;

    // 0x1427b01aa: xor r10, r9
    r10 = t34;

    // 0x1427b01ad: imul r10, r9
    r10 = t35;

    // 0x1427b01b1: mov rdx, r10
    rdx = v3722;

    // 0x1427b01b4: shr rdx, 0x3c
    rdx = t36;

    // 0x1427b01b8: mov r11, r10
    r11 = v3722;

    // 0x1427b01bd: shr r11, cl
    r11 = t37;

    // 0x1427b01c0: mov ecx, edx
    rcx = t38;

    // 0x1427b01c2: shr r11, cl
    r11 = t39;

    // 0x1427b01c5: xor r11, r10
    r11 = t40;

    // 0x1427b01c8: imul r11, r9
    r11 = t41;

    // 0x1427b01cc: xor r11, r8
    r11 = t42;

    // 0x1427b01e1: sete cl
    rcx = t43;

    // 0x1427b01e4: and ecx, ebx
    rcx = t44;

    // 0x1427b01e6: mov rbx, rcx
    rbx = v3789;

    // 0x1427b01f7: mov r10, r15
    r10 = v3610;

    // 0x1427b01fa: xor r10, r9
    r10 = t45;

    // 0x1427b01fd: imul r10, r9
    r10 = t46;

    // 0x1427b0201: mov rdx, r10
    rdx = v3820;

    // 0x1427b0204: shr rdx, 0x3c
    rdx = t47;

    // 0x1427b0208: mov r11, r10
    r11 = v3820;

    // 0x1427b020d: shr r11, cl
    r11 = t48;

    // 0x1427b0210: mov ecx, edx
    rcx = t49;

    // 0x1427b0212: shr r11, cl
    r11 = t50;

    // 0x1427b0215: xor r11, r10
    r11 = t51;

    // 0x1427b0218: imul r11, r9
    r11 = t52;

    // 0x1427b021c: xor r11, r8
    r11 = t53;

    // 0x1427b0226: mov rax, r11
    rax = v3865;

    // 0x1427b0229: sub rax, rsi
    rax = v3883;

    // 0x1427b022c: mov rcx, r12
    rcx = v2673;

    // 0x1427b023d: add r12, rax
    r12 = t54;

    // 0x1427b0240: imul r12, rbx
    r12 = t55;

    // 0x1427b0244: add r12, rsi
    r12 = v3916;

    // 0x1427b0255: mov r10, rsi
    r10 = v3928;

    // 0x1427b025f: mov rdx, r10
    rdx = v3941;

    // 0x1427b026d: mov r8, r10
    r8 = v3941;

    // 0x1427b028b: mov r10, rsi
    r10 = v3928;

    // 0x1427b0295: mov rdx, r10
    rdx = v4013;

    // 0x1427b029c: mov r11, r10
    r11 = v4013;

    // 0x1427b02ca: mov r11, rsi
    r11 = v3928;

    // 0x1427b02d4: mov rdx, r11
    rdx = v4084;

    // 0x1427b02db: mov rbx, r11
    rbx = v4084;

    // 0x1427b0318: sub r15, r12
    r15 = t56;

    // 0x1427b031b: imul r15, rdx
    r15 = v4168;

    // 0x1427b032f: mov r10, rsi
    r10 = v3928;

    // 0x1427b0339: mov rdx, r10
    rdx = v4200;

    // 0x1427b0340: mov r14, r10
    r14 = v4200;

    // 0x1427b036c: mov r10, rdx
    r10 = v4275;

    // 0x1427b0384: mov rdx, rsi
    rdx = v4290;

    // 0x1427b038b: mov r11, rsi
    r11 = v4290;

    // 0x1427b039b: mov r14, r10
    r14 = v4323;

    // 0x1427b03b0: mov rax, r11
    rax = v4354;

    // 0x1427b03b3: sub rax, r12
    rax = t57;

    // 0x1427b03ba: sub rax, r15
    rax = t58;

    // 0x1427b03c7: add r9, rax
    r9 = t59;

    // 0x1427b03ca: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x1427b03ce: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x1427b03df: mov r10, rdx
    r10 = v4413;

    // 0x1427b03e2: xor r10, r8
    r10 = t60;

    // 0x1427b03e5: imul r10, r8
    r10 = t61;

    // 0x1427b03e9: mov rax, r10
    rax = v4426;

    // 0x1427b03ec: shr rax, 0x3c
    rax = t62;

    // 0x1427b03f0: mov rsi, r13
    rsi = v2990;

    // 0x1427b03ff: mov rdi, r10
    rdi = v4426;

    // 0x1427b0404: shr rdi, cl
    rdi = t63;

    // 0x1427b0407: mov ecx, eax
    rcx = t64;

    // 0x1427b0409: shr rdi, cl
    rdi = t65;

    // 0x1427b0410: lea rax, [r15 + r9]
    rax = v4176;

    // 0x1427b041c: add rax, r12
    rax = t66;

    // 0x1427b0429: sub rcx, rax
    rcx = t67;

    // 0x1427b042c: mov r11, rcx
    r11 = v4528;

    // 0x1427b0439: mov r13, rdx
    r13 = v4413;

    // 0x1427b043c: xor r13, r14
    r13 = t68;

    // 0x1427b043f: imul r13, r14
    r13 = t69;

    // 0x1427b0443: mov rax, r13
    rax = v4549;

    // 0x1427b0446: shr rax, 0x3c
    rax = t70;

    // 0x1427b044a: mov r15, r13
    r15 = v4549;

    // 0x1427b044f: shr r15, cl
    r15 = t71;

    // 0x1427b0452: mov ecx, eax
    rcx = t72;

    // 0x1427b0454: shr r15, cl
    r15 = t73;

    // 0x1427b0457: xor rdi, r10
    rdi = t74;

    // 0x1427b045a: imul rdi, r8
    rdi = t75;

    // 0x1427b045e: xor r15, r13
    r15 = t76;

    // 0x1427b0461: imul r15, r14
    r15 = t77;

    // 0x1427b0465: xor r15, rdi
    r15 = t78;

    // 0x1427b0472: mov r10, rdx
    r10 = v4413;

    // 0x1427b0475: xor r10, r8
    r10 = t79;

    // 0x1427b0478: imul r10, r8
    r10 = t80;

    // 0x1427b047c: mov rax, r10
    rax = v4623;

    // 0x1427b047f: shr rax, 0x3c
    rax = t81;

    // 0x1427b0483: mov r14, r10
    r14 = v4623;

    // 0x1427b0488: shr r14, cl
    r14 = t82;

    // 0x1427b048b: mov ecx, eax
    rcx = t83;

    // 0x1427b048d: shr r14, cl
    r14 = t84;

    // 0x1427b049a: xor rax, r15
    rax = t85;

    // 0x1427b049d: xor r14, r10
    r14 = t86;

    // 0x1427b04a0: imul r14, r8
    r14 = t87;

    // 0x1427b04a4: xor r14, rdi
    r14 = t88;

    // 0x1427b04b1: xor rcx, r14
    rcx = t89;

    // 0x1427b04c6: mov r13, r11
    r13 = v4536;

    // 0x1427b04d1: or rcx, rax
    rcx = t90;

    // 0x1427b04d4: sete r10b
    r10 = t91;

    // 0x1427b04e2: mov r14, rdx
    r14 = v4413;

    // 0x1427b04e5: xor r14, r8
    r14 = t92;

    // 0x1427b04e8: imul r14, r8
    r14 = t93;

    // 0x1427b04ec: mov rax, r14
    rax = v4754;

    // 0x1427b04ef: shr rax, 0x3c
    rax = t94;

    // 0x1427b04f3: mov r15, r14
    r15 = v4754;

    // 0x1427b04f8: shr r15, cl
    r15 = t95;

    // 0x1427b04fb: mov ecx, eax
    rcx = t96;

    // 0x1427b04fd: shr r15, cl
    r15 = t97;

    // 0x1427b0500: xor r15, r14
    r15 = t98;

    // 0x1427b0503: imul r15, r8
    r15 = t99;

    // 0x1427b0507: and r10b, sil
    r10 = t100;

    // 0x1427b050a: xor r15, rdi
    r15 = t101;

    // 0x1427b051d: sete r11b
    r11 = t102;

    // 0x1427b052b: mov r15, rdx
    r15 = v4413;

    // 0x1427b052e: xor r15, r8
    r15 = t103;

    // 0x1427b0531: imul r15, r8
    r15 = t104;

    // 0x1427b0535: mov rax, r15
    rax = v4843;

    // 0x1427b0538: shr rax, 0x3c
    rax = t105;

    // 0x1427b053c: mov r14, r15
    r14 = v4843;

    // 0x1427b0541: shr r14, cl
    r14 = t106;

    // 0x1427b0544: mov ecx, eax
    rcx = t107;

    // 0x1427b0546: shr r14, cl
    r14 = t108;

    // 0x1427b0554: xor r14, r15
    r14 = t109;

    // 0x1427b0557: imul r14, r8
    r14 = t110;

    // 0x1427b055b: xor r14, rdi
    r14 = t111;

    // 0x1427b0562: mov rax, r14
    rax = v4908;

    // 0x1427b0565: sub rax, r12
    rax = t112;

    // 0x1427b0568: sub rax, qword ptr [rbp - 0x10]
    rax = t113;

    // 0x1427b056c: sub rax, r9
    rax = v4936;

    // 0x1427b056f: sub rax, r13
    rax = v4944;

    // 0x1427b057c: add rsi, rax
    rsi = t114;

    // 0x1427b057f: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x1427b0583: mov r9, qword ptr [rax + 0x198]
    r9 = v2729;

    // 0x1427b0594: mov r15, r9
    r15 = v4972;

    // 0x1427b059e: mov rax, r15
    rax = v4985;

    // 0x1427b05a5: mov rdi, r15
    rdi = v4985;

    // 0x1427b05c3: mov r13, r9
    r13 = v4972;

    // 0x1427b05cd: mov rax, r13
    rax = v5040;

    // 0x1427b05d4: mov r15, r13
    r15 = v5040;

    // 0x1427b0602: mov rax, r9
    rax = v4972;

    // 0x1427b060c: mov r10, rax
    r10 = v5111;

    // 0x1427b0613: mov r13, rax
    r13 = v5111;

    // 0x1427b064d: mov r10, r9
    r10 = v4972;

    // 0x1427b065b: mov rax, r10
    rax = v5206;

    // 0x1427b0662: mov r13, r10
    r13 = v5206;

    // 0x1427b0698: mov r13, rcx
    r13 = v5280;

    // 0x1427b06ac: mov rax, r9
    rax = v5298;

    // 0x1427b06b3: mov r14, r9
    r14 = v5298;

    // 0x1427b06ca: mov rax, r14
    rax = v5342;

    // 0x1427b06cd: sub rax, r12
    rax = t115;

    // 0x1427b06d0: sub rax, qword ptr [rbp - 0x10]
    rax = t116;

    // 0x1427b06d4: sub rax, qword ptr [rbp - 0x58]
    rax = v5359;

    // 0x1427b06d8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4719;

    // 0x1427b06dc: sub rax, rdi
    rax = v5367;

    // 0x1427b06df: sub rax, rsi
    rax = v5377;

    // 0x1427b06ec: add rcx, rax
    rcx = t117;

    // 0x1427b06ef: mov r11, qword ptr [rbp - 0x20]
    r11 = v2673;

    // 0x1427b06f3: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x1427b06fa: add r12, rax
    r12 = t118;

    // 0x1427b06fd: add r12, qword ptr [rbp - 0x70]
    r12 = t119;

    // 0x1427b0701: add r12, rdi
    r12 = v5426;

    // 0x1427b0704: add r12, rsi
    r12 = v5434;

    // 0x1427b0719: add r12, rax
    r12 = t120;

    // 0x1427b071c: add r12, rcx
    r12 = v5467;

    // 0x1427b072d: mov rax, rdx
    rax = v4413;

    // 0x1427b0730: and rax, rcx
    rax = t121;

    // 0x1427b0733: add rax, rax
    rax = t122;

    // 0x1427b0736: add rcx, rdx
    rcx = t123;

    // 0x1427b0739: mov rsi, rcx
    rsi = v5513;

    // 0x1427b073c: sub rcx, rax
    rcx = t124;

    // 0x1427b0749: mov rdi, rdx
    rdi = v4413;

    // 0x1427b074c: and rdi, r8
    rdi = t125;

    // 0x1427b074f: and rsi, r8
    rsi = t126;

    // 0x1427b0752: mov rax, rdx
    rax = v4413;

    // 0x1427b0755: shr rax, 0x28
    rax = t127;

    // 0x1427b0759: shr rdx, 0x27
    rdx = t128;

    // 0x1427b075d: and edx, 0x82e9f0
    rdx = t129;

    // 0x1427b0763: and rcx, r8
    rcx = t130;

    // 0x1427b076c: seta r9b
    r9 = t131;

    // 0x1427b0770: or r9d, edx
    r9 = t132;

    // 0x1427b0776: adc eax, 0
    rax = t133;

    // 0x1427b0779: sub eax, r9d
    rax = t134;

    // 0x1427b077c: add eax, 0x4174f8
    rax = t135;

    // 0x1427b0781: shl rax, 0x28
    rax = t136;

    // 0x1427b0785: or rax, rcx
    rax = t137;

    // 0x1427b0788: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2990;

    // 0x1427b0791: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4704;

    // 0x1427b079d: or rcx, r13
    rcx = v5287;

    // 0x1427b07a0: mov r9, qword ptr [rbp - 0x38]
    r9 = v4323;

    // 0x1427b07a4: or r9, qword ptr [rbp - 0x28]
    r9 = v4879;

    // 0x1427b07a8: or r9, rcx
    r9 = v5683;

    // 0x1427b07ab: mov r15, qword ptr [r11 + 8]
    r15 = v2048;

    // 0x1427b07af: sub r15, rax
    r15 = t138;

    // 0x1427b07b6: add r15, rax
    r15 = v5647;

    // 0x1427b07b9: mov r10, qword ptr [r11 + 0xf0]
    r10 = v2406;

    // 0x1427b07c0: mov rsi, r10
    rsi = v5728;

    // 0x1427b07d1: mov rax, rsi
    rax = v5732;

    // 0x1427b07d7: mov rdi, rax
    rdi = v5743;

    // 0x1427b0806: mov rcx, rax
    rcx = v5790;

    // 0x1427b080c: add rcx, rdi
    rcx = v5748;

    // 0x1427b0811: mov rdi, qword ptr [r11 + 0x30]
    rdi = v2050;

    // 0x1427b081f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2936;

    // 0x1427b0826: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3037;

    // 0x1427b083b: lea rsi, [rcx + rax]
    rsi = v5840;

    // 0x1427b084c: add rax, rax
    rax = v5846;

    // 0x1427b084f: mov r13, rsi
    r13 = v5842;

    // 0x1427b0852: sub rsi, rax
    rsi = v5842;

    // 0x1427b0858: mov rax, rcx
    rax = v5805;

    // 0x1427b0899: sub rdi, rax
    rdi = t139;

    // 0x1427b08a0: add rdi, rax
    rdi = v5993;

    // 0x1427b08b1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4972;

    // 0x1427b08b5: mov r15, rsi
    r15 = v6033;

    // 0x1427b08bf: mov rax, r15
    rax = v6044;

    // 0x1427b08c6: mov r11, r15
    r11 = v6044;

    // 0x1427b08dd: mov rax, rsi
    rax = v6033;

    // 0x1427b08f4: mov rsi, rax
    rsi = v6098;

    // 0x1427b08fb: mov rdi, rax
    rdi = v6098;

    // 0x1427b0934: sub rax, r10
    rax = v6162;

    // 0x1427b0944: mov r11, qword ptr [rbp - 0x28]
    r11 = v4879;

    // 0x1427b094c: sub rcx, r10
    rcx = v6171;

    // 0x1427b0953: sub rcx, rsi
    rcx = v6199;

    // 0x1427b0963: mov r12, qword ptr [rbp - 0x68]
    r12 = v5287;

    // 0x1427b096b: add rsi, rax
    rsi = v6207;

    // 0x1427b096e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2673;

    // 0x1427b0991: add rcx, qword ptr [rbp - 0xb8]
    rcx = t140;

    // 0x1427b0998: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3315;

    // 0x1427b099f: sub rsi, rax
    rsi = t141;

    // 0x1427b09a6: add rcx, rax
    rcx = t142;

    // 0x1427b09a9: add rsi, rcx
    rsi = v6287;

    // 0x1427b09b3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3294;

    // 0x1427b09ba: add rsi, qword ptr [rbp - 0x88]
    rsi = t143;

    // 0x1427b09c1: sub rsi, rax
    rsi = t144;

    // 0x1427b09c8: add rsi, rcx
    rsi = v6287;

    // 0x1427b09e0: mov r10, qword ptr [rbp - 0x80]
    r10 = v3789;

    // 0x1427b09e4: imul rdx, r10
    rdx = t145;

    // 0x1427b09e8: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3334;

    // 0x1427b09ef: mov r9, qword ptr [rbp - 0x98]
    r9 = v3865;

    // 0x1427b09f6: sub r9, rdi
    r9 = t146;

    // 0x1427b09f9: mov r15, qword ptr [rbp - 0x48]
    r15 = v4908;

    // 0x1427b09fd: sub r15, rdi
    r15 = t147;

    // 0x1427b0a00: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5405;

    // 0x1427b0a07: sub rcx, rdx
    rcx = t148;

    // 0x1427b0a0a: add rax, rcx
    rax = t149;

    // 0x1427b0a0d: add rcx, r14
    rcx = t150;

    // 0x1427b0a10: mov r8, qword ptr [rbp - 0x38]
    r8 = v4323;

    // 0x1427b0a18: add rdx, rax
    rdx = v6367;

    // 0x1427b0a1b: sub rcx, rax
    rcx = v6419;

    // 0x1427b0a28: sub rax, rdx
    rax = t151;

    // 0x1427b0a2f: sub rcx, rax
    rcx = v6441;

    // 0x1427b0a3c: add rsi, rcx
    rsi = t152;

    // 0x1427b0a3f: add rax, rdx
    rax = v6433;

    // 0x1427b0a4c: add rcx, rax
    rcx = t153;

    // 0x1427b0a53: add rcx, rsi
    rcx = v6491;

    // 0x1427b0a6e: imul rax, r10
    rax = t154;

    // 0x1427b0a7c: sub rcx, rax
    rcx = t155;

    // 0x1427b0a89: add rdx, rax
    rdx = t156;

    // 0x1427b0a90: add rdx, rcx
    rdx = v6548;

    // 0x1427b0aa4: add rax, r9
    rax = t157;

    // 0x1427b0aa7: imul rax, r10
    rax = t158;

    // 0x1427b0aab: mov rdx, r15
    rdx = v6385;

    // 0x1427b0aae: sub rdx, rax
    rdx = t159;

    // 0x1427b0abb: add rcx, rdx
    rcx = t160;

    // 0x1427b0abe: add rdi, rax
    rdi = t161;

    // 0x1427b0acb: add rax, rdi
    rax = t162;

    // 0x1427b0ad2: add rax, rcx
    rax = v6623;

    // 0x1427b0ae6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3454;

    // 0x1427b0b09: add rcx, rdx
    rcx = v6668;

    // 0x1427b0b13: imul rcx, r10
    rcx = t163;

    // 0x1427b0b17: sub rdx, rcx
    rdx = t164;

    // 0x1427b0b24: add rsi, rdx
    rsi = t165;

    // 0x1427b0b27: imul rsi, qword ptr [rbp - 0x90]
    rsi = v6700;

    // 0x1427b0b2f: sub rdx, rsi
    rdx = t166;

    // 0x1427b0b3c: add rdi, rdx
    rdi = t167;

    // 0x1427b0b43: sub rdx, rdi
    rdx = v6712;

    // 0x1427b0b50: add r8, rdx
    r8 = t168;

    // 0x1427b0b58: sub rdx, r8
    rdx = v6734;

    // 0x1427b0b65: add r9, rdx
    r9 = t169;

    // 0x1427b0b6c: sub rdx, r9
    rdx = v6756;

    // 0x1427b0b79: add r10, rdx
    r10 = t170;

    // 0x1427b0b80: add rax, qword ptr [rbp - 0xe0]
    rax = v2818;

    // 0x1427b0b87: add rax, rcx
    rax = t171;

    // 0x1427b0b8a: add rax, rsi
    rax = t172;

    // 0x1427b0b8d: add rax, rdi
    rax = v6816;

    // 0x1427b0b90: add rax, r8
    rax = v6824;

    // 0x1427b0b93: add rax, r9
    rax = v6832;

    // 0x1427b0b96: add rax, r10
    rax = v6840;

    // 0x1427b0ba3: add rcx, rax
    rcx = t173;

    // 0x1427b0ba6: add rcx, qword ptr [rbp - 0x10]
    rcx = t174;

    // 0x1427b0baa: mov r12, rbx
    r12 = v6241;

    // 0x1427b0bb4: pop rbp
    rbp = v2057;

    // 0x14038db43: mov rsp, r12
    rsp = v6874;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5720;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6012;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6233;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6295;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6336;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v6958;

    // 0x14001603c: mov rax, rcx
    rax = v6902;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v6902;

    // 0x140016056: imul r10, r9
    r10 = t175;

    // 0x14001605a: mov rbx, r10
    rbx = v7046;

    // 0x14001605d: shr rbx, 0x20
    rbx = t176;

    // 0x140016061: mov rcx, r10
    rcx = v7046;

    // 0x140016064: shr rcx, 0x3c
    rcx = t177;

    // 0x140016068: shr rbx, cl
    rbx = t178;

    // 0x14001606b: xor rbx, r10
    rbx = t179;

    // 0x14001606e: imul rbx, r9
    rbx = t180;

    // 0x140016072: xor rbx, rax
    rbx = t181;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t182;

    // 0x140016099: xor rdi, rax
    rdi = t183;

    // 0x14001609c: xor rdi, rcx
    rdi = t184;

    // 0x14001609f: imul rbx, rdx
    rbx = t185;

    // 0x1400160aa: sub rax, rbx
    rax = t186;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7121;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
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
    *(uint8_t*)0x7fff001fee97 = t201;
    *(uint8_t*)0x7fff001fee96 = t202;
    *(uint8_t*)0x7fff001fee95 = t203;
    *(uint8_t*)0x7fff001fee94 = t204;
    *(uint8_t*)0x7fff001fee93 = t205;
    *(uint8_t*)0x7fff001fee92 = t206;
    *(uint8_t*)0x7fff001fee91 = t207;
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
    *(uint8_t*)0x7fff001feecf = t208;
    *(uint8_t*)0x7fff001feece = t209;
    *(uint8_t*)0x7fff001feecd = t210;
    *(uint8_t*)0x7fff001feecc = t211;
    *(uint8_t*)0x7fff001feecb = t212;
    *(uint8_t*)0x7fff001feeca = t213;
    *(uint8_t*)0x7fff001feec9 = t214;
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
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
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

    // 0x14049fbb9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14116c621: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14116c62f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14116c641: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14116c656: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1427afe6c: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427afe7f: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1427afea5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfd5cd1e37c0c0c0e;

    // 0x1427afebc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x94fdb4795d7a07e;

    // 0x1427afed5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x94fdb4795d7a07d;

    // 0x1427afedb: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1427aff0a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xb7;
    *(uint8_t*)0x7fff001fed8e = 0x75;
    *(uint8_t*)0x7fff001fed8d = 0xc7;
    *(uint8_t*)0x7fff001fed8c = 0xa7;
    *(uint8_t*)0x7fff001fed8b = 0xfc;
    *(uint8_t*)0x7fff001fed8a = 0x2d;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2936;

    // 0x1427aff60: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x1;
    *(uint8_t*)0x7fff001fed91 = 0x60;
    *(uint64_t*)0x7fff001fed90 = v3037;

    // 0x1427affef: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x69;
    *(uint8_t*)0x7fff001fed5e = 0xde;
    *(uint8_t*)0x7fff001fed5d = 0xf6;
    *(uint8_t*)0x7fff001fed5c = 0x1d;
    *(uint8_t*)0x7fff001fed5b = 0xcb;
    *(uint8_t*)0x7fff001fed5a = 0xf4;
    *(uint8_t*)0x7fff001fed59 = 0x97;
    *(uint64_t*)0x7fff001fed58 = v2877;

    // 0x1427b0030: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t271;
    *(uint8_t*)0x7fff001fed7e = t272;
    *(uint8_t*)0x7fff001fed7d = t273;
    *(uint8_t*)0x7fff001fed7c = t274;
    *(uint8_t*)0x7fff001fed7b = t275;
    *(uint8_t*)0x7fff001fed7a = t276;
    *(uint8_t*)0x7fff001fed79 = t277;
    *(uint64_t*)0x7fff001fed78 = v3279;

    // 0x1427b0044: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t278;
    *(uint8_t*)0x7fff001fed76 = t279;
    *(uint8_t*)0x7fff001fed75 = t280;
    *(uint8_t*)0x7fff001fed74 = t281;
    *(uint8_t*)0x7fff001fed73 = t282;
    *(uint8_t*)0x7fff001fed72 = t283;
    *(uint8_t*)0x7fff001fed71 = t284;
    *(uint64_t*)0x7fff001fed70 = v3294;

    // 0x1427b0056: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t285;
    *(uint8_t*)0x7fff001fed86 = t286;
    *(uint8_t*)0x7fff001fed85 = t287;
    *(uint8_t*)0x7fff001fed84 = t288;
    *(uint8_t*)0x7fff001fed83 = t289;
    *(uint8_t*)0x7fff001fed82 = t290;
    *(uint8_t*)0x7fff001fed81 = t291;
    *(uint64_t*)0x7fff001fed80 = v3315;

    // 0x1427b0060: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x1d;
    *(uint8_t*)0x7fff001fed66 = 0x9d;
    *(uint8_t*)0x7fff001fed65 = 0x1d;
    *(uint8_t*)0x7fff001fed64 = 0x8d;
    *(uint8_t*)0x7fff001fed63 = 0x4b;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0x96;
    *(uint64_t*)0x7fff001fed60 = v3334;

    // 0x1427b00b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc57949fa5dd17023;

    // 0x1427b00c8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3454;

    // 0x1427b00fd: mov ecx, edx
    *(bytes<0>*)<sym> = t292;

    // 0x1427b012c: mov ecx, edx
    *(bytes<0>*)<sym> = t293;

    // 0x1427b016e: mov ecx, edx
    *(bytes<0>*)<sym> = t294;

    // 0x1427b01a3: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t295;
    *(uint8_t*)0x7fff001fedae = t296;
    *(uint8_t*)0x7fff001fedad = t297;
    *(uint8_t*)0x7fff001fedac = t298;
    *(uint8_t*)0x7fff001fedab = t299;
    *(uint8_t*)0x7fff001fedaa = t300;
    *(uint8_t*)0x7fff001feda9 = t301;
    *(uint64_t*)0x7fff001feda8 = v3610;

    // 0x1427b01c0: mov ecx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x1427b01d9: cmp r11, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x1427b01e4: and ecx, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x1427b01e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t305;
    *(uint8_t*)0x7fff001fedb6 = t306;
    *(uint8_t*)0x7fff001fedb5 = t307;
    *(uint8_t*)0x7fff001fedb4 = t308;
    *(uint8_t*)0x7fff001fedb3 = t309;
    *(uint8_t*)0x7fff001fedb2 = t310;
    *(uint8_t*)0x7fff001fedb1 = t311;
    *(uint64_t*)0x7fff001fedb0 = v3789;

    // 0x1427b0210: mov ecx, edx
    *(bytes<0>*)<sym> = t312;

    // 0x1427b021f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v3865;

    // 0x1427b022f: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x1427b0307: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4153;

    // 0x1427b0366: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd479ae1ec2271d9d;

    // 0x1427b039e: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4323;

    // 0x1427b03ac: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x64;
    *(uint8_t*)0x7fff001fedbe = 0x80;
    *(uint8_t*)0x7fff001fedbd = 0xa3;
    *(uint8_t*)0x7fff001fedbc = 0xce;
    *(uint8_t*)0x7fff001fedbb = 0x45;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xd9;
    *(uint64_t*)0x7fff001fedb8 = v4354;

    // 0x1427b03b6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v4176;

    // 0x1427b03f3: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x3f;
    *(uint8_t*)0x7fff001fee06 = 0x6a;
    *(uint8_t*)0x7fff001fee05 = 0xe7;
    *(uint8_t*)0x7fff001fee04 = 0x5d;
    *(uint8_t*)0x7fff001fee03 = 0x50;
    *(uint8_t*)0x7fff001fee02 = 0xc6;
    *(uint8_t*)0x7fff001fee01 = 0x8d;
    *(uint64_t*)0x7fff001fee00 = v2990;

    // 0x1427b0407: mov ecx, eax
    *(bytes<0>*)<sym> = t327;

    // 0x1427b0414: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t328;
    *(uint8_t*)0x7fff001fedc6 = t329;
    *(uint8_t*)0x7fff001fedc5 = t330;
    *(uint8_t*)0x7fff001fedc4 = t331;
    *(uint8_t*)0x7fff001fedc3 = t332;
    *(uint8_t*)0x7fff001fedc2 = t333;
    *(uint8_t*)0x7fff001fedc1 = t334;
    *(uint64_t*)0x7fff001fedc0 = v4494;

    // 0x1427b0418: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4490;

    // 0x1427b0452: mov ecx, eax
    *(bytes<0>*)<sym> = t335;

    // 0x1427b048b: mov ecx, eax
    *(bytes<0>*)<sym> = t336;

    // 0x1427b04c2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4704;

    // 0x1427b04cd: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4719;

    // 0x1427b04fb: mov ecx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x1427b051a: cmp r15, rax
    *(bytes<0>*)<sym> = t338;

    // 0x1427b0544: mov ecx, eax
    *(bytes<0>*)<sym> = t339;

    // 0x1427b0550: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4879;

    // 0x1427b055e: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t340;
    *(uint8_t*)0x7fff001fedee = t341;
    *(uint8_t*)0x7fff001feded = t342;
    *(uint8_t*)0x7fff001fedec = t343;
    *(uint8_t*)0x7fff001fedeb = t344;
    *(uint8_t*)0x7fff001fedea = t345;
    *(uint8_t*)0x7fff001fede9 = t346;
    *(uint64_t*)0x7fff001fede8 = v4908;

    // 0x1427b0650: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x76;
    *(uint8_t*)0x7fff001fedd6 = 0x8d;
    *(uint8_t*)0x7fff001fedd5 = 0xaa;
    *(uint8_t*)0x7fff001fedd4 = 0x6c;
    *(uint8_t*)0x7fff001fedd3 = 0xb1;
    *(uint8_t*)0x7fff001fedd2 = 0xb;
    *(uint8_t*)0x7fff001fedd1 = 0x6e;
    *(uint64_t*)0x7fff001fedd0 = v4972;

    // 0x1427b0687: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6de414b7151c2007;

    // 0x1427b06f6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x9;
    *(uint8_t*)0x7fff001fee1e = 0x5;
    *(uint8_t*)0x7fff001fee1d = 0x13;
    *(uint8_t*)0x7fff001fee1c = 0x2a;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x62;
    *(uint8_t*)0x7fff001fee19 = 0x65;
    *(uint64_t*)0x7fff001fee18 = v5405;

    // 0x1427b070b: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5287;

    // 0x1427b071f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v5475;

    // 0x1427b075d: and edx, 0x82e9f0
    *(bytes<0>*)<sym> = t354;

    // 0x1427b0769: cmp rcx, rsi
    *(bytes<0>*)<sym> = t355;

    // 0x1427b0770: or r9d, edx
    *(bytes<0>*)<sym> = t356;

    // 0x1427b0773: cmp rsi, rdi
    *(bytes<0>*)<sym> = t357;

    // 0x1427b0776: adc eax, 0
    *(bytes<0>*)<sym> = t358;

    // 0x1427b0779: sub eax, r9d
    *(bytes<0>*)<sym> = t359;

    // 0x1427b077c: add eax, 0x4174f8
    *(bytes<0>*)<sym> = t360;

    // 0x1427b082d: mov qword ptr [rax + rsi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5827;

    // 0x1427b0878: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b0881: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427b0886: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t347;
    *(uint8_t*)0x7fff001fee46 = t348;
    *(uint8_t*)0x7fff001fee45 = t349;
    *(uint8_t*)0x7fff001fee44 = t350;
    *(uint8_t*)0x7fff001fee43 = t351;
    *(uint8_t*)0x7fff001fee42 = t352;
    *(uint8_t*)0x7fff001fee41 = t353;
    *(uint64_t*)0x7fff001fee40 = v5475;

    // 0x1427b0889: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v5720;

    // 0x1427b08a3: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v6012;

    // 0x1427b0972: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6233;

    // 0x1427b09ac: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
    *(uint64_t*)0x7fff001fef98 = v6295;

    // 0x1427b09cb: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v6336;

    // 0x1427b0a56: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t382;
    *(uint8_t*)0x7fff001fefde = t383;
    *(uint8_t*)0x7fff001fefdd = t384;
    *(uint8_t*)0x7fff001fefdc = t385;
    *(uint8_t*)0x7fff001fefdb = t386;
    *(uint8_t*)0x7fff001fefda = t387;
    *(uint8_t*)0x7fff001fefd9 = t388;
    *(uint64_t*)0x7fff001fefd8 = v6503;

    // 0x1427b0a93: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t389;
    *(uint8_t*)0x7fff001fefe6 = t390;
    *(uint8_t*)0x7fff001fefe5 = t391;
    *(uint8_t*)0x7fff001fefe4 = t392;
    *(uint8_t*)0x7fff001fefe3 = t393;
    *(uint8_t*)0x7fff001fefe2 = t394;
    *(uint8_t*)0x7fff001fefe1 = t395;
    *(uint64_t*)0x7fff001fefe0 = v6560;

    // 0x1427b0ad5: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t396;
    *(uint8_t*)0x7fff001fefee = t397;
    *(uint8_t*)0x7fff001fefed = t398;
    *(uint8_t*)0x7fff001fefec = t399;
    *(uint8_t*)0x7fff001fefeb = t400;
    *(uint8_t*)0x7fff001fefea = t401;
    *(uint8_t*)0x7fff001fefe9 = t402;
    *(uint64_t*)0x7fff001fefe8 = v6635;

    // 0x14038db46: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x14038db4b;

    // 0x14038db53: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x14038db57;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t403;
    *(uint8_t*)0x7fff001feff6 = t404;
    *(uint8_t*)0x7fff001feff5 = t405;
    *(uint8_t*)0x7fff001feff4 = t406;
    *(uint8_t*)0x7fff001feff3 = t407;
    *(uint8_t*)0x7fff001feff2 = t408;
    *(uint8_t*)0x7fff001feff1 = t409;
    *(uint64_t*)0x7fff001feff0 = v6914;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t410;
    *(uint8_t*)0x7fff001fefee = t411;
    *(uint8_t*)0x7fff001fefed = t412;
    *(uint8_t*)0x7fff001fefec = t413;
    *(uint8_t*)0x7fff001fefeb = t414;
    *(uint8_t*)0x7fff001fefea = t415;
    *(uint8_t*)0x7fff001fefe9 = t416;
    *(uint64_t*)0x7fff001fefe8 = v6922;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t417;
    *(uint8_t*)0x7fff001fefe6 = t418;
    *(uint8_t*)0x7fff001fefe5 = t419;
    *(uint8_t*)0x7fff001fefe4 = t420;
    *(uint8_t*)0x7fff001fefe3 = t421;
    *(uint8_t*)0x7fff001fefe2 = t422;
    *(uint8_t*)0x7fff001fefe1 = t423;
    *(uint64_t*)0x7fff001fefe0 = v6954;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t424;
    *(uint8_t*)0x7fff001fefde = t425;
    *(uint8_t*)0x7fff001fefdd = t426;
    *(uint8_t*)0x7fff001fefdc = t427;
    *(uint8_t*)0x7fff001fefdb = t428;
    *(uint8_t*)0x7fff001fefda = t429;
    *(uint8_t*)0x7fff001fefd9 = t430;
    *(uint64_t*)0x7fff001fefd8 = v6952;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x287 = 0x71;
    *(uint8_t*)0x286 = 0x61;
    *(uint8_t*)0x285 = 0x44;
    *(uint8_t*)0x284 = 0xb5;
    *(uint8_t*)0x283 = 0xf2;
    *(uint8_t*)0x282 = 0xef;
    *(uint8_t*)0x281 = 0xe4;
    *(uint64_t*)0x280 = v6908;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xef53a66e142ca9d4: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t431;
    *(uint8_t*)0xef53a66e142ca9d4 = t431;

    // 0xef53a66e142ca9d6: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t432;
    *(uint8_t*)0xef53a66e142ca9d4 = t432;

    // 0xef53a66e142ca9d8: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t433;
    *(uint8_t*)0xef53a66e142ca9d4 = t433;

    // 0xef53a66e142ca9da: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t434;
    *(uint8_t*)0xef53a66e142ca9d4 = t434;

    // 0xef53a66e142ca9dc: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t435;
    *(uint8_t*)0xef53a66e142ca9d4 = t435;

    // 0xef53a66e142ca9de: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t436;
    *(uint8_t*)0xef53a66e142ca9d4 = t436;

    // 0xef53a66e142ca9e0: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t437;
    *(uint8_t*)0xef53a66e142ca9d4 = t437;

    // 0xef53a66e142ca9e2: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t438;
    *(uint8_t*)0xef53a66e142ca9d4 = t438;

    // 0xef53a66e142ca9e4: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t439;
    *(uint8_t*)0xef53a66e142ca9d4 = t439;

    // 0xef53a66e142ca9e6: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t440;
    *(uint8_t*)0xef53a66e142ca9d4 = t440;

    // 0xef53a66e142ca9e8: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t441;
    *(uint8_t*)0xef53a66e142ca9d4 = t441;

    // 0xef53a66e142ca9ea: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t442;
    *(uint8_t*)0xef53a66e142ca9d4 = t442;

    // 0xef53a66e142ca9ec: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t443;
    *(uint8_t*)0xef53a66e142ca9d4 = t443;

    // 0xef53a66e142ca9ee: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t444;
    *(uint8_t*)0xef53a66e142ca9d4 = t444;

    // 0xef53a66e142ca9f0: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t445;
    *(uint8_t*)0xef53a66e142ca9d4 = t445;

    // 0xef53a66e142ca9f2: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t446;
    *(uint8_t*)0xef53a66e142ca9d4 = t446;

    // 0xef53a66e142ca9f4: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t447;
    *(uint8_t*)0xef53a66e142ca9d4 = t447;

    // 0xef53a66e142ca9f6: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t448;
    *(uint8_t*)0xef53a66e142ca9d4 = t448;

    // 0xef53a66e142ca9f8: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t449;
    *(uint8_t*)0xef53a66e142ca9d4 = t449;

    // 0xef53a66e142ca9fa: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t450;
    *(uint8_t*)0xef53a66e142ca9d4 = t450;

    // 0xef53a66e142ca9fc: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t451;
    *(uint8_t*)0xef53a66e142ca9d4 = t451;

    // 0xef53a66e142ca9fe: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t452;
    *(uint8_t*)0xef53a66e142ca9d4 = t452;

    // 0xef53a66e142caa00: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t453;
    *(uint8_t*)0xef53a66e142ca9d4 = t453;

    // 0xef53a66e142caa02: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t454;
    *(uint8_t*)0xef53a66e142ca9d4 = t454;

    // 0xef53a66e142caa04: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t455;
    *(uint8_t*)0xef53a66e142ca9d4 = t455;

    // 0xef53a66e142caa06: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t456;
    *(uint8_t*)0xef53a66e142ca9d4 = t456;

    // 0xef53a66e142caa08: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t457;
    *(uint8_t*)0xef53a66e142ca9d4 = t457;

    // 0xef53a66e142caa0a: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t458;
    *(uint8_t*)0xef53a66e142ca9d4 = t458;

    // 0xef53a66e142caa0c: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t459;
    *(uint8_t*)0xef53a66e142ca9d4 = t459;

    // 0xef53a66e142caa0e: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t460;
    *(uint8_t*)0xef53a66e142ca9d4 = t460;

    // 0xef53a66e142caa10: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t461;
    *(uint8_t*)0xef53a66e142ca9d4 = t461;

    // 0xef53a66e142caa12: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t462;
    *(uint8_t*)0xef53a66e142ca9d4 = t462;

    // 0xef53a66e142caa14: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t463;
    *(uint8_t*)0xef53a66e142ca9d4 = t463;

    // 0xef53a66e142caa16: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t464;
    *(uint8_t*)0xef53a66e142ca9d4 = t464;

    // 0xef53a66e142caa18: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t465;
    *(uint8_t*)0xef53a66e142ca9d4 = t465;

    // 0xef53a66e142caa1a: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t466;
    *(uint8_t*)0xef53a66e142ca9d4 = t466;

    // 0xef53a66e142caa1c: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t467;
    *(uint8_t*)0xef53a66e142ca9d4 = t467;

    // 0xef53a66e142caa1e: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t468;
    *(uint8_t*)0xef53a66e142ca9d4 = t468;

    // 0xef53a66e142caa20: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t469;
    *(uint8_t*)0xef53a66e142ca9d4 = t469;

    // 0xef53a66e142caa22: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t470;
    *(uint8_t*)0xef53a66e142ca9d4 = t470;

    // 0xef53a66e142caa24: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t471;
    *(uint8_t*)0xef53a66e142ca9d4 = t471;

    // 0xef53a66e142caa26: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t472;
    *(uint8_t*)0xef53a66e142ca9d4 = t472;

    // 0xef53a66e142caa28: add byte ptr [rax], al
    *(uint8_t*)0xef53a66e142ca9d4 = t473;
    *(uint8_t*)0xef53a66e142ca9d4 = t473;
```
