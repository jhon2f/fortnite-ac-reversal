# Devirtualized pseudocode — chain driver_140495fd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140495fd7` |
| seed | `0x752844746b205351` |
| insns_emulated | `4000` |
| expected_insns | `1162` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1101 |
| raw mem_writes | 6697 |
| stmts after lifting | 2330 |
| constant-only writes before fold | 1214 |
| constant-only writes after fold  | 1214 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.03 |

## Final register state (meta.final_regs)

```
   rax = 0x58
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15b2
```

## CSE common sub-expressions

```
    t1 = (0x20 + v2792)
    t2 = (v2792 >> 0x29)
    t3 = (v2805 & v2814)
    t4 = zext<?>(v2831)
    t5 = (v2832 << 0x29)
    t6 = (v2842 | v2816)
    t7 = (v2942 - v2849)
    t8 = (v2988 - v2849)
    t9 = (v2992 + v2979)
   t10 = (v2849 + v2952)
   t11 = (v3000 - v2952)
   t12 = (v3024 + v3016)
   t13 = (v3279 + v2990)
   t14 = (v3281 + v3272)
   t15 = (v3330 - v3196)
   t16 = (v3323 + v3332)
   t17 = (v3359 + v3351)
   t18 = (v3386 - v3394)
   t19 = (v3406 + v3398)
   t20 = (v3427 + v3394)
   t21 = zext<?>(v3448)
   t22 = zext<?>(v3464)
   t23 = zext<?>(v3473)
   t24 = zext<?>(v3486)
   t25 = zext<?>(v3495)
   t26 = (v3431 + v2782)
   t27 = (v3504 + 0xffffffffffffffe0)
   t28 = -(v3431)
   t29 = (v3643 - v3609)
   t30 = (v3668 + v3658)
   t31 = (v3675 - v3600)
   t32 = (v3683 - v3639)
   t33 = (v3699 + v3691)
   t34 = (v3795 + v3645)
   t35 = -(v3802)
   t36 = (v3804 + v2782)
   t37 = (v3812 + 0xfffffffffffffed0)
   t38 = (v3828 + v3820)
   t39 = (v3795 + v3658)
   t40 = zext<?>(v3846)
   t41 = (v3830 * v3847)
   t42 = (v3838 - v3739)
   t43 = (v3869 + v3854)
   t44 = (v3877 - v3789)
   t45 = (v3893 + v3885)
   t46 = (v4098 * v3847)
   t47 = (v4116 + v4108)
   t48 = (v4287 + v3332)
   t49 = (v4302 + v4294)
   t50 = (v4314 + v4272)
   t51 = (v4326 - v4318)
   t52 = (v4338 + v4318)
   t53 = (v4453 - v4342)
   t54 = (v4462 * v4478)
   t55 = (v4480 + v4470)
   t56 = (v4615 * v4478)
   t57 = (v4627 + v4623)
   t58 = (v4635 - v4643)
   t59 = (v4655 + v4647)
   t60 = (v5205 * v3103)
   t61 = (v5213 ^ v5211)
   t62 = (v5217 * v5211)
   t63 = (v5228 >> 0x3c)
   t64 = (v5237 >> 0x20)
   t65 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t66 = (v5246 ^ v5224)
   t67 = (v5273 * v5211)
   t68 = (v5286 ^ v5284)
   t69 = (v5288 * v5284)
   t70 = (v5299 >> 0x3c)
   t71 = (v5308 >> 0x20)
   t72 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t73 = (v5317 ^ v5295)
   t74 = (v5324 * v5284)
   t75 = (v5280 ^ v5331)
   t76 = (v5342 ^ v5335)
   t77 = (v5366 ^ v5364)
   t78 = (v5368 * v5364)
   t79 = (v5379 >> 0x3c)
   t80 = (v5388 >> 0x20)
   t81 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
   t82 = (v5397 ^ v5375)
   t83 = (v5404 * v5364)
   t84 = (v5411 ^ v5331)
   t85 = (v5424 ^ v5422)
   t86 = (v5437 * v5422)
   t87 = (v5448 >> 0x3c)
   t88 = (v5457 >> 0x20)
   t89 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
   t90 = (v5473 ^ v5415)
   t91 = (v5466 ^ v5444)
   t92 = (v5493 * v5422)
   t93 = (v5500 ^ v5331)
   t94 = (v5511 ^ v5504)
   t95 = (v5475 | v5351)
   t96 = (v5575 | v5520)
   t97 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5593)
   t99 = (v5616 ^ v5614)
  t100 = (v5618 * v5614)
  t101 = (v5629 >> 0x3c)
  t102 = (v5638 >> 0x20)
  t103 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
  t104 = (v5647 ^ v5625)
  t105 = (v5654 * v5614)
  t106 = (v5661 ^ v5331)
  t107 = (v5665 - v5672)
  t108 = (v5688 + v5680)
  t109 = (v5690 * v5601)
  t110 = (v5698 + v5672)
  t111 = (v5993 - v5702)
  t112 = (v6112 - v5702)
  t113 = (v6114 - v6016)
  t114 = (v6134 ^ v6130)
  t115 = (v6136 * v6130)
  t116 = (v6147 >> 0x3c)
  t117 = (v6156 >> 0x20)
  t118 = (v6158 >> (zext<64>(extract<7:0>(v6149)) & 0x3f))
  t119 = (v6172 + v6122)
  t120 = (v6165 ^ v6143)
  t121 = (v6182 * v6130)
  t122 = (v6195 ^ v6193)
  t123 = (v6199 * v6193)
  t124 = (v6210 >> 0x3c)
  t125 = (v6219 >> 0x20)
  t126 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t127 = (v6228 ^ v6206)
  t128 = (v6235 * v6193)
  t129 = (v6242 ^ v6189)
  t130 = (v6253 ^ v6246)
  t131 = (v6132 ^ v6262)
  t132 = (v6264 * v6262)
  t133 = (v6275 >> 0x3c)
  t134 = (v6284 >> 0x20)
  t135 = (v6286 >> (zext<64>(extract<7:0>(v6277)) & 0x3f))
  t136 = (v6293 ^ v6271)
  t137 = (v6300 * v6262)
  t138 = (v6307 ^ v6189)
  t139 = (v6320 ^ v6318)
  t140 = (v6322 * v6318)
  t141 = (v6333 >> 0x3c)
  t142 = (v6342 >> 0x20)
  t143 = (v6344 >> (zext<64>(extract<7:0>(v6335)) & 0x3f))
  t144 = (v6358 ^ v6311)
  t145 = (v6360 | v6255)
  t146 = (v6351 ^ v6329)
  t147 = (v6374 * v6318)
  t148 = (v6381 ^ v6189)
  t149 = (v6392 ^ v6385)
  t150 = concat(extract<63:8>(v6403), 0x0)
  t151 = (v5702 + v6016)
  t152 = (v6446 - v6438)
  t153 = (v6394 | v6367)
  t154 = concat(0x0, ((v6485 == 0) ? 0x1 : 0x0))
  t155 = (v6519 - v6511)
  t156 = (v5702 + v3051)
  t157 = (v6529 + v6016)
  t158 = (v6561 + v6553)
  t159 = (v6616 ^ v3157)
  t160 = (v6650 * v6652)
  t161 = (v6652 - v6643)
  t162 = -(v6700)
  t163 = (v6700 + v6716)
  t164 = (v6658 - v6728)
  t165 = (v6654 - v6720)
  t166 = (v6744 * v5594)
  t167 = (v6752 + v6720)
  t168 = -(v6720)
  t169 = (v6758 - v6752)
  t170 = (v6736 - v6752)
  t171 = (v6635 + v6766)
  t172 = (v6756 + v6790)
  t173 = (v6774 - v6790)
  t174 = (v6766 - v6790)
  t175 = (v7183 + v7193)
  t176 = (v7225 + v7216)
  t177 = -(v7298)
  t178 = (v7312 * v7298)
  t179 = (v7314 - v7308)
  t180 = (v7318 * v7326)
  t181 = (v7328 + v7308)
  t182 = (v7332 + v7298)
  t183 = -(v7332)
  t184 = (v7350 - v7298)
  t185 = (v7362 + v2990)
  t186 = zext<?>(v7377)
  t187 = (v7378 + v7352)
  t188 = (v7369 + v7352)
  t189 = (v7340 + v7398)
  t190 = (v7342 - v7398)
  t191 = (v7388 - v7398)
  t192 = (v7442 + v7434)
  t193 = (v7502 | v5475)
  t194 = concat(extract<63:8>(v7472), 0xce)
  t195 = (v7504 | v5344)
  t196 = concat(extract<63:8>(v7533), ((v7538 == 0) ? 0x1 : 0x0))
  t197 = concat(0x0, (0xce & ((v7538 == 0) ? 0x1 : 0x0)))
  t198 = zext<?>(v7557)
  t199 = (v7558 | v7578)
  t200 = (v7592 * v3103)
  t201 = (v7594 * v7585)
  t202 = (v7598 + v5215)
  t203 = (v7623 - v7625)
  t204 = (v7635 | v7326)
  t205 = (v7627 * v7644)
  t206 = (v7651 + v7625)
  t207 = (v7749 * v7742)
  t208 = (v7757 - v7751)
  t209 = (v7732 - v7751)
  t210 = (v7765 + v7789)
  t211 = (v7801 - v7789)
  t212 = -(v7872)
  t213 = -(v7910)
  t214 = -(v7949)
  t215 = (v7986 * v7644)
  t216 = (v8017 * v8019)
  t217 = (v8019 - v8025)
  t218 = -(v8041)
  t219 = (v8041 + v8059)
  t220 = (v8027 - v8071)
  t221 = (v8021 - v8063)
  t222 = (v8087 * v5594)
  t223 = (v8063 + v8095)
  t224 = -(v8063)
  t225 = (v8101 - v8095)
  t226 = (v8079 - v8095)
  t227 = (v8125 + v8109)
  t228 = (v8099 + v8135)
  t229 = (v8117 - v8135)
  t230 = (v8437 - v8135)
  t231 = (v8439 + v8430)
  t232 = (v8462 + v8455)
  t233 = (v8626 * v5594)
  t234 = (v8616 - v8634)
  t235 = (v8646 + v8638)
  t236 = (v8638 - v8656)
  t237 = (v8668 + v8660)
  t238 = (v8690 + v8682)
  t239 = (v8712 + v8704)
  t240 = (v8734 + v8634)
  t241 = (v8742 + v8656)
  t242 = (v8782 + v8774)
  t243 = (v8784 + v6575)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2792)
  t329 = extract<55:48>(v2792)
  t330 = extract<47:40>(v2792)
  t331 = extract<39:32>(v2792)
  t332 = extract<31:24>(v2792)
  t333 = extract<23:16>(v2792)
  t334 = extract<15:8>(v2792)
  t335 = (v2816 - 0x20)
  t336 = (extract<31:0>(v2807) + zext<?>(v2825))
  t337 = extract<63:56>(v3064)
  t338 = extract<55:48>(v3064)
  t339 = extract<47:40>(v3064)
  t340 = extract<39:32>(v3064)
  t341 = extract<31:24>(v3064)
  t342 = extract<23:16>(v3064)
  t343 = extract<15:8>(v3064)
  t344 = extract<63:56>(v3077)
  t345 = extract<55:48>(v3077)
  t346 = extract<47:40>(v3077)
  t347 = extract<39:32>(v3077)
  t348 = extract<31:24>(v3077)
  t349 = extract<23:16>(v3077)
  t350 = extract<15:8>(v3077)
  t351 = extract<63:56>(v3103)
  t352 = extract<55:48>(v3103)
  t353 = extract<47:40>(v3103)
  t354 = extract<39:32>(v3103)
  t355 = extract<31:24>(v3103)
  t356 = extract<23:16>(v3103)
  t357 = extract<15:8>(v3103)
  t358 = extract<63:56>(v3131)
  t359 = extract<55:48>(v3131)
  t360 = extract<47:40>(v3131)
  t361 = extract<39:32>(v3131)
  t362 = extract<31:24>(v3131)
  t363 = extract<23:16>(v3131)
  t364 = extract<15:8>(v3131)
  t365 = extract<63:56>(v3157)
  t366 = extract<55:48>(v3157)
  t367 = extract<47:40>(v3157)
  t368 = extract<39:32>(v3157)
  t369 = extract<31:24>(v3157)
  t370 = extract<23:16>(v3157)
  t371 = extract<15:8>(v3157)
  t372 = extract<63:56>(v3172)
  t373 = extract<55:48>(v3172)
  t374 = extract<47:40>(v3172)
  t375 = extract<39:32>(v3172)
  t376 = extract<31:24>(v3172)
  t377 = extract<23:16>(v3172)
  t378 = extract<15:8>(v3172)
  t379 = extract<63:56>(v3289)
  t380 = extract<55:48>(v3289)
  t381 = extract<47:40>(v3289)
  t382 = extract<39:32>(v3289)
  t383 = extract<31:24>(v3289)
  t384 = extract<23:16>(v3289)
  t385 = extract<15:8>(v3289)
  t386 = extract<63:56>(v3332)
  t387 = extract<55:48>(v3332)
  t388 = extract<47:40>(v3332)
  t389 = extract<39:32>(v3332)
  t390 = extract<31:24>(v3332)
  t391 = extract<23:16>(v3332)
  t392 = extract<15:8>(v3332)
  t393 = extract<31:0>(v3170)
  t394 = extract<63:56>(v3170)
  t395 = extract<55:48>(v3170)
  t396 = extract<47:40>(v3170)
  t397 = extract<39:32>(v3170)
  t398 = extract<31:24>(v3170)
  t399 = extract<23:16>(v3170)
  t400 = extract<15:8>(v3170)
  t401 = (v3448 - 0x4ff65bff)
  t402 = (v3464 + 0xddfb6189)
  t403 = (0x4ff65bff + v3473)
  t404 = (v3486 + 0x22049e77)
  t405 = extract<31:24>(v3495)
  t406 = extract<23:16>(v3495)
  t407 = extract<15:8>(v3495)
  t408 = extract<7:0>(v3495)
  t409 = extract<63:56>(v2990)
  t410 = extract<55:48>(v2990)
  t411 = extract<47:40>(v2990)
  t412 = extract<39:32>(v2990)
  t413 = extract<31:24>(v2990)
  t414 = extract<23:16>(v2990)
  t415 = extract<15:8>(v2990)
  t416 = (extract<31:0>(v3451) >> 0x1f)
  t417 = extract<63:56>(v3847)
  t418 = extract<55:48>(v3847)
  t419 = extract<47:40>(v3847)
  t420 = extract<39:32>(v3847)
  t421 = extract<31:24>(v3846)
  t422 = extract<23:16>(v3846)
  t423 = extract<15:8>(v3846)
  t424 = extract<63:56>(v5344)
  t425 = extract<55:48>(v5344)
  t426 = extract<47:40>(v5344)
  t427 = extract<39:32>(v5344)
  t428 = extract<31:24>(v5344)
  t429 = extract<23:16>(v5344)
  t430 = extract<15:8>(v5344)
  t431 = extract<63:56>(v5215)
  t432 = extract<55:48>(v5215)
  t433 = extract<47:40>(v5215)
  t434 = extract<39:32>(v5215)
  t435 = extract<31:24>(v5215)
  t436 = extract<23:16>(v5215)
  t437 = extract<15:8>(v5215)
  t438 = extract<63:56>(v5475)
  t439 = extract<55:48>(v5475)
  t440 = extract<47:40>(v5475)
  t441 = extract<39:32>(v5475)
  t442 = extract<31:24>(v5475)
  t443 = extract<23:16>(v5475)
  t444 = extract<15:8>(v5475)
  t445 = extract<63:56>(v5513)
  t446 = extract<55:48>(v5513)
  t447 = extract<47:40>(v5513)
  t448 = extract<39:32>(v5513)
  t449 = extract<31:24>(v5513)
  t450 = extract<23:16>(v5513)
  t451 = extract<15:8>(v5513)
  t452 = (extract<31:0>(v5591) & 0x1)
  t453 = extract<63:56>(v5594)
  t454 = extract<55:48>(v5594)
  t455 = extract<47:40>(v5594)
  t456 = extract<39:32>(v5594)
  t457 = extract<31:24>(v5593)
  t458 = extract<23:16>(v5593)
  t459 = extract<15:8>(v5593)
  t460 = extract<63:56>(v6575)
  t461 = extract<55:48>(v6575)
  t462 = extract<47:40>(v6575)
  t463 = extract<39:32>(v6575)
  t464 = extract<31:24>(v6575)
  t465 = extract<23:16>(v6575)
  t466 = extract<15:8>(v6575)
  t467 = extract<63:56>(v7277)
  t468 = extract<55:48>(v7277)
  t469 = extract<47:40>(v7277)
  t470 = extract<39:32>(v7277)
  t471 = extract<31:24>(v7277)
  t472 = extract<23:16>(v7277)
  t473 = extract<15:8>(v7277)
  t474 = (0xce & ((v7538 == 0) ? 0x1 : 0x0))
  t475 = zext<?>(v7556)
  t476 = extract<63:56>(v7602)
  t477 = extract<55:48>(v7602)
  t478 = extract<47:40>(v7602)
  t479 = extract<39:32>(v7602)
  t480 = extract<31:24>(v7602)
  t481 = extract<23:16>(v7602)
  t482 = extract<15:8>(v7602)
  t483 = extract<63:56>(v7815)
  t484 = extract<55:48>(v7815)
  t485 = extract<47:40>(v7815)
  t486 = extract<39:32>(v7815)
  t487 = extract<31:24>(v7815)
  t488 = extract<23:16>(v7815)
  t489 = extract<15:8>(v7815)
  t490 = extract<63:56>(v7930)
  t491 = extract<55:48>(v7930)
  t492 = extract<47:40>(v7930)
  t493 = extract<39:32>(v7930)
  t494 = extract<31:24>(v7930)
  t495 = extract<23:16>(v7930)
  t496 = extract<15:8>(v7930)
  t497 = extract<63:56>(v7963)
  t498 = extract<55:48>(v7963)
  t499 = extract<47:40>(v7963)
  t500 = extract<39:32>(v7963)
  t501 = extract<31:24>(v7963)
  t502 = extract<23:16>(v7963)
  t503 = extract<15:8>(v7963)
  t504 = extract<63:56>(v7998)
  t505 = extract<55:48>(v7998)
  t506 = extract<47:40>(v7998)
  t507 = extract<39:32>(v7998)
  t508 = extract<31:24>(v7998)
  t509 = extract<23:16>(v7998)
  t510 = extract<15:8>(v7998)
  t511 = extract<63:56>(v8265)
  t512 = extract<55:48>(v8265)
  t513 = extract<47:40>(v8265)
  t514 = extract<39:32>(v8265)
  t515 = extract<31:24>(v8265)
  t516 = extract<23:16>(v8265)
  t517 = extract<15:8>(v8265)
  t518 = extract<63:56>(v8280)
  t519 = extract<55:48>(v8280)
  t520 = extract<47:40>(v8280)
  t521 = extract<39:32>(v8280)
  t522 = extract<31:24>(v8280)
  t523 = extract<23:16>(v8280)
  t524 = extract<15:8>(v8280)
  t525 = extract<63:56>(v7494)
  t526 = extract<55:48>(v7494)
  t527 = extract<47:40>(v7494)
  t528 = extract<39:32>(v7494)
  t529 = extract<31:24>(v7494)
  t530 = extract<23:16>(v7494)
  t531 = extract<15:8>(v7494)
  t532 = extract<63:56>(v8304)
  t533 = extract<55:48>(v8304)
  t534 = extract<47:40>(v8304)
  t535 = extract<39:32>(v8304)
  t536 = extract<31:24>(v8304)
  t537 = extract<23:16>(v8304)
  t538 = extract<15:8>(v8304)
  t539 = extract<63:56>(v7655)
  t540 = extract<55:48>(v7655)
  t541 = extract<47:40>(v7655)
  t542 = extract<39:32>(v7655)
  t543 = extract<31:24>(v7655)
  t544 = extract<23:16>(v7655)
  t545 = extract<15:8>(v7655)
  t546 = extract<63:56>(v8328)
  t547 = extract<55:48>(v8328)
  t548 = extract<47:40>(v8328)
  t549 = extract<39:32>(v8328)
  t550 = extract<31:24>(v8328)
  t551 = extract<23:16>(v8328)
  t552 = extract<15:8>(v8328)
  t553 = extract<63:56>(v8341)
  t554 = extract<55:48>(v8341)
  t555 = extract<47:40>(v8341)
  t556 = extract<39:32>(v8341)
  t557 = extract<31:24>(v8341)
  t558 = extract<23:16>(v8341)
  t559 = extract<15:8>(v8341)
  t560 = extract<63:56>(v8354)
  t561 = extract<55:48>(v8354)
  t562 = extract<47:40>(v8354)
  t563 = extract<39:32>(v8354)
  t564 = extract<31:24>(v8354)
  t565 = extract<23:16>(v8354)
  t566 = extract<15:8>(v8354)
  t567 = extract<63:56>(v8367)
  t568 = extract<55:48>(v8367)
  t569 = extract<47:40>(v8367)
  t570 = extract<39:32>(v8367)
  t571 = extract<31:24>(v8367)
  t572 = extract<23:16>(v8367)
  t573 = extract<15:8>(v8367)
  t574 = extract<63:56>(v8514)
  t575 = extract<55:48>(v8514)
  t576 = extract<47:40>(v8514)
  t577 = extract<39:32>(v8514)
  t578 = extract<31:24>(v8514)
  t579 = extract<23:16>(v8514)
  t580 = extract<15:8>(v8514)
  t581 = extract<7:0>(v8858)
  t582 = (0x2 * extract<7:0>(v8858))
  t583 = (0x3 * extract<7:0>(v8858))
  t584 = (0x4 * extract<7:0>(v8858))
  t585 = (0x5 * extract<7:0>(v8858))
  t586 = (0x6 * extract<7:0>(v8858))
  t587 = (0x7 * extract<7:0>(v8858))
  t588 = (0x8 * extract<7:0>(v8858))
  t589 = (0x9 * extract<7:0>(v8858))
  t590 = (0xa * extract<7:0>(v8858))
  t591 = (0xb * extract<7:0>(v8858))
  t592 = (0xc * extract<7:0>(v8858))
  t593 = (0xd * extract<7:0>(v8858))
  t594 = (0xe * extract<7:0>(v8858))
  t595 = (0xf * extract<7:0>(v8858))
  t596 = (0x10 * extract<7:0>(v8858))
  t597 = (0x11 * extract<7:0>(v8858))
  t598 = (0x12 * extract<7:0>(v8858))
  t599 = (0x13 * extract<7:0>(v8858))
  t600 = (0x14 * extract<7:0>(v8858))
  t601 = (0x15 * extract<7:0>(v8858))
  t602 = (0x16 * extract<7:0>(v8858))
  t603 = (0x17 * extract<7:0>(v8858))
  t604 = (0x18 * extract<7:0>(v8858))
  t605 = (0x19 * extract<7:0>(v8858))
  t606 = (0x1a * extract<7:0>(v8858))
  t607 = (0x1b * extract<7:0>(v8858))
  t608 = (0x1c * extract<7:0>(v8858))
  t609 = (0x1d * extract<7:0>(v8858))
  t610 = (0x1e * extract<7:0>(v8858))
  t611 = (0x1f * extract<7:0>(v8858))
  t612 = (0x20 * extract<7:0>(v8858))
  t613 = (0x21 * extract<7:0>(v8858))
  t614 = (0x22 * extract<7:0>(v8858))
  t615 = (0x23 * extract<7:0>(v8858))
  t616 = (0x24 * extract<7:0>(v8858))
  t617 = (0x25 * extract<7:0>(v8858))
  t618 = (0x26 * extract<7:0>(v8858))
  t619 = (0x27 * extract<7:0>(v8858))
  t620 = (0x28 * extract<7:0>(v8858))
  t621 = (0x29 * extract<7:0>(v8858))
  t622 = (0x2a * extract<7:0>(v8858))
  t623 = (0x2b * extract<7:0>(v8858))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223f4a0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14258ad2f: mov rbp, rsp
    rbp = v2770;

    // 0x14258ad39: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14258ad48: lea rax, [rcx + 0x20]
    rax = t1;

    // 0x14258ad4c: shr rcx, 0x29
    rcx = t2;

    // 0x14258ad5a: and rax, rdx
    rax = t3;

    // 0x14258ad61: adc ecx, 0
    rcx = t4;

    // 0x14258ad64: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14258ad6c: shl rcx, 0x29
    rcx = t5;

    // 0x14258ad70: or rcx, rax
    rcx = t6;

    // 0x14258adcc: sub rdx, rcx
    rdx = t7;

    // 0x14258adcf: imul rdx, rbx
    rdx = v2944;

    // 0x14258ade6: mov r10, rdi
    r10 = v2973;

    // 0x14258adf6: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14258adfe: mov rdi, r9
    rdi = v2986;

    // 0x14258ae01: mov r11, r9
    r11 = v2986;

    // 0x14258ae04: sub rdi, rcx
    rdi = t8;

    // 0x14258ae07: add rdi, rsi
    rdi = t9;

    // 0x14258ae0a: add rcx, rdx
    rcx = t10;

    // 0x14258ae0d: sub rdi, rdx
    rdi = t11;

    // 0x14258ae1a: add rsi, rdi
    rsi = t12;

    // 0x14258ae21: mov r14, r10
    r14 = v2975;

    // 0x14258ae2b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14258ae36: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14258ae3f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14258ae54: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14258ae5d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14258ae65: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14258ae74: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14258ae83: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14258ae8f: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14258ae9e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14258aea6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14258aeca: mov rsi, r12
    rsi = v3196;

    // 0x14258aecd: mov rdx, rdi
    rdx = v3116;

    // 0x14258aef0: mov rdi, rdx
    rdi = v3200;

    // 0x14258aef7: add rcx, rax
    rcx = v3241;

    // 0x14258af11: add rsi, r11
    rsi = t13;

    // 0x14258af14: add rsi, rax
    rsi = t14;

    // 0x14258af39: mov rdx, r11
    rdx = v2990;

    // 0x14258af3c: sub rdx, r12
    rdx = t15;

    // 0x14258af43: add rax, rdx
    rax = t16;

    // 0x14258af50: add rsi, rax
    rsi = t17;

    // 0x14258af66: imul rsi, r8
    rsi = v3361;

    // 0x14258af6a: sub rdi, rsi
    rdi = t18;

    // 0x14258af77: add rax, rdi
    rax = t19;

    // 0x14258af7e: imul rax, r13
    rax = v3408;

    // 0x14258af82: add rax, rsi
    rax = t20;

    // 0x14258af8e: mov edi, r10d
    rdi = t21;

    // 0x14258af91: mov r12, r10
    r12 = v3170;

    // 0x14258af98: sub edi, esi
    rdi = t22;

    // 0x14258af9a: add edi, 0xddfb6189
    rdi = t23;

    // 0x14258afa0: imul edi, r13d
    rdi = t23;

    // 0x14258afa4: add esi, edi
    rsi = t24;

    // 0x14258afa6: add esi, 0x22049e77
    rsi = t25;

    // 0x14258afac: lea rdi, [rax + rbp]
    rdi = t26;

    // 0x14258afb0: add rdi, -0x20
    rdi = t27;

    // 0x14258afb4: neg rax
    rax = t28;

    // 0x14258afbb: mov r13, r14
    r13 = v3038;

    // 0x14258afc5: mov r14, r9
    r14 = v3185;

    // 0x14258afd6: lea rsi, [r9 + rax]
    rsi = v3555;

    // 0x14258b009: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3118;

    // 0x14258b013: mov rax, r8
    rax = v3611;

    // 0x14258b026: imul rdi, rbx
    rdi = v3631;

    // 0x14258b02a: mov rsi, r11
    rsi = v2990;

    // 0x14258b02d: mov rcx, r11
    rcx = v2990;

    // 0x14258b037: sub rsi, rdx
    rsi = t29;

    // 0x14258b047: add rax, rsi
    rax = t30;

    // 0x14258b04a: sub rax, r10
    rax = t31;

    // 0x14258b04d: sub rax, rdi
    rax = t32;

    // 0x14258b05a: add r9, rax
    r9 = t33;

    // 0x14258b067: add r10, r9
    r10 = v3717;

    // 0x14258b095: imul r11, rbx
    r11 = v3766;

    // 0x14258b099: imul rdi, rbx
    rdi = v3756;

    // 0x14258b0aa: lea r9, [r8 + rcx]
    r9 = t34;

    // 0x14258b0ae: neg r9
    r9 = t35;

    // 0x14258b0b1: add r9, rbp
    r9 = t36;

    // 0x14258b0b4: add r9, -0x130
    r9 = t37;

    // 0x14258b0c5: add rbx, r9
    rbx = t38;

    // 0x14258b0c8: add r8, rsi
    r8 = t39;

    // 0x14258b0cb: shr r12d, 0x1f
    r12 = t40;

    // 0x14258b0cf: imul rbx, r12
    rbx = t41;

    // 0x14258b0d7: sub r8, rax
    r8 = t42;

    // 0x14258b0da: add r8, rbx
    r8 = t43;

    // 0x14258b0dd: sub r8, rdi
    r8 = t44;

    // 0x14258b0ea: add rsi, r8
    rsi = t45;

    // 0x14258b0f7: add rax, rsi
    rax = v3911;

    // 0x14258b0ff: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3185;

    // 0x14258b10f: mov rbx, rcx
    rbx = v3933;

    // 0x14258b12a: or rdi, rsi
    rdi = v3946;

    // 0x14258b130: mov rsi, rcx
    rsi = v3933;

    // 0x14258b17d: or rdi, r8
    rdi = v4080;

    // 0x14258b187: mov rax, r10
    rax = v4094;

    // 0x14258b194: imul rax, r12
    rax = t46;

    // 0x14258b198: add rax, rdi
    rax = t47;

    // 0x14258b19f: mov r12, r13
    r12 = v3526;

    // 0x14258b1bd: mov r9, rdx
    r9 = v4069;

    // 0x14258b1e8: mov r9, rdx
    r9 = v4069;

    // 0x14258b200: mov rdx, rcx
    rdx = v4078;

    // 0x14258b21b: add rax, qword ptr [rbp - 0x40]
    rax = t48;

    // 0x14258b229: add rcx, rax
    rcx = t49;

    // 0x14258b22c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2904;

    // 0x14258b230: imul rcx, r9
    rcx = v4304;

    // 0x14258b234: add rcx, r8
    rcx = t50;

    // 0x14258b237: mov rax, qword ptr [rbp - 0x50]
    rax = v3103;

    // 0x14258b23b: sub rax, rcx
    rax = t51;

    // 0x14258b23e: mov r13, qword ptr [rbp - 0x48]
    r13 = v2885;

    // 0x14258b242: imul rax, r13
    rax = v4328;

    // 0x14258b246: add rax, rcx
    rax = t52;

    // 0x14258b249: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3185;

    // 0x14258b25e: mov r8, rbx
    r8 = v4384;

    // 0x14258b265: or rcx, r8
    rcx = v4360;

    // 0x14258b282: or rcx, r8
    rcx = v4446;

    // 0x14258b285: mov rsi, r10
    rsi = v4094;

    // 0x14258b28b: sub rcx, rax
    rcx = t53;

    // 0x14258b28e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3847;

    // 0x14258b292: imul rsi, rdx
    rsi = t54;

    // 0x14258b296: add rsi, rcx
    rsi = t55;

    // 0x14258b2d2: mov rbx, r9
    rbx = v4312;

    // 0x14258b2d5: imul rax, r9
    rax = v4537;

    // 0x14258b306: mov r9, qword ptr [rbp - 0x18]
    r9 = v3200;

    // 0x14258b31d: imul rdi, rdx
    rdi = t56;

    // 0x14258b324: add rsi, rdi
    rsi = t57;

    // 0x14258b327: imul rcx, r13
    rcx = v4578;

    // 0x14258b32b: sub rsi, rcx
    rsi = t58;

    // 0x14258b338: add rdi, rsi
    rdi = t59;

    // 0x14258b345: add rax, rdi
    rax = v4673;

    // 0x14258b372: imul rsi, rbx
    rsi = v4721;

    // 0x14258b379: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3118;

    // 0x14258b383: mov rdx, r8
    rdx = v4496;

    // 0x14258b3a6: imul rdi, r13
    rdi = v4763;

    // 0x14258b3ce: add rcx, rsi
    rcx = v4828;

    // 0x14258b3e9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3144;

    // 0x14258b3ed: mov rsi, r9
    rsi = v4855;

    // 0x14258b3f0: xor rsi, rax
    rsi = v4853;

    // 0x14258b3f7: mov rcx, rsi
    rcx = v4866;

    // 0x14258b3fe: mov rdx, rsi
    rdx = v4866;

    // 0x14258b405: shr rdx, cl
    rdx = v4881;

    // 0x14258b415: mov r8, r9
    r8 = v4855;

    // 0x14258b418: xor r8, rdi
    r8 = v4902;

    // 0x14258b41f: mov rcx, r8
    rcx = v4913;

    // 0x14258b426: mov rsi, r8
    rsi = v4913;

    // 0x14258b448: mov r8, r9
    r8 = v4855;

    // 0x14258b44b: mov r10, r9
    r10 = v4855;

    // 0x14258b44e: xor r8, rdi
    r8 = v4964;

    // 0x14258b455: mov rcx, r8
    rcx = v4977;

    // 0x14258b45c: mov r9, r8
    r9 = v4977;

    // 0x14258b494: mov r8, r10
    r8 = v4968;

    // 0x14258b497: xor r8, rsi
    r8 = v5043;

    // 0x14258b49e: mov rcx, r8
    rcx = v5054;

    // 0x14258b4a5: mov r9, r8
    r9 = v5054;

    // 0x14258b4d9: mov r8, r10
    r8 = v4968;

    // 0x14258b4dc: xor r8, rdi
    r8 = v5126;

    // 0x14258b4e3: mov rcx, r8
    rcx = v5137;

    // 0x14258b4ea: mov r9, r8
    r9 = v5137;

    // 0x14258b510: mov r9, rdx
    r9 = v5201;

    // 0x14258b51d: imul rcx, qword ptr [rbp - 0x50]
    rcx = t60;

    // 0x14258b52c: mov r8, rcx
    r8 = v5207;

    // 0x14258b52f: mov r11, rcx
    r11 = v5207;

    // 0x14258b532: xor r8, rdx
    r8 = t61;

    // 0x14258b535: imul r8, rdx
    r8 = t62;

    // 0x14258b539: mov rcx, r8
    rcx = v5224;

    // 0x14258b53c: shr rcx, 0x3c
    rcx = t63;

    // 0x14258b540: mov rdi, r8
    rdi = v5224;

    // 0x14258b543: shr rdi, 0x20
    rdi = t64;

    // 0x14258b547: shr rdi, cl
    rdi = t65;

    // 0x14258b54d: mov r10, r9
    r10 = v5253;

    // 0x14258b554: xor rdi, r8
    rdi = t66;

    // 0x14258b557: imul rdi, rdx
    rdi = t67;

    // 0x14258b565: mov r8, r11
    r8 = v5215;

    // 0x14258b568: xor r8, rsi
    r8 = t68;

    // 0x14258b56b: imul r8, rsi
    r8 = t69;

    // 0x14258b56f: mov rcx, r8
    rcx = v5295;

    // 0x14258b572: shr rcx, 0x3c
    rcx = t70;

    // 0x14258b576: mov rdx, r8
    rdx = v5295;

    // 0x14258b579: shr rdx, 0x20
    rdx = t71;

    // 0x14258b57d: shr rdx, cl
    rdx = t72;

    // 0x14258b580: xor rdx, r8
    rdx = t73;

    // 0x14258b583: imul rdx, rsi
    rdx = t74;

    // 0x14258b587: xor rdi, rdx
    rdi = t75;

    // 0x14258b594: xor rcx, rdi
    rcx = t76;

    // 0x14258b597: mov r14, rcx
    r14 = v5344;

    // 0x14258b5ab: mov r8, r11
    r8 = v5215;

    // 0x14258b5ae: xor r8, rdi
    r8 = t77;

    // 0x14258b5b1: imul r8, rdi
    r8 = t78;

    // 0x14258b5b5: mov rcx, r8
    rcx = v5375;

    // 0x14258b5b8: shr rcx, 0x3c
    rcx = t79;

    // 0x14258b5bc: mov rsi, r8
    rsi = v5375;

    // 0x14258b5bf: shr rsi, 0x20
    rsi = t80;

    // 0x14258b5c3: shr rsi, cl
    rsi = t81;

    // 0x14258b5c6: xor rsi, r8
    rsi = t82;

    // 0x14258b5c9: imul rsi, rdi
    rsi = t83;

    // 0x14258b5cd: xor rsi, rdx
    rsi = t84;

    // 0x14258b5da: mov r8, r11
    r8 = v5215;

    // 0x14258b5e4: xor r8, rdi
    r8 = t85;

    // 0x14258b5e7: imul r8, rdi
    r8 = t86;

    // 0x14258b5eb: mov rcx, r8
    rcx = v5444;

    // 0x14258b5ee: shr rcx, 0x3c
    rcx = t87;

    // 0x14258b5f2: mov r9, r8
    r9 = v5444;

    // 0x14258b5f5: shr r9, 0x20
    r9 = t88;

    // 0x14258b5f9: shr r9, cl
    r9 = t89;

    // 0x14258b606: xor rax, rsi
    rax = t90;

    // 0x14258b610: xor r9, r8
    r9 = t91;

    // 0x14258b613: imul r9, rdi
    r9 = t92;

    // 0x14258b617: xor r9, rdx
    r9 = t93;

    // 0x14258b624: xor rcx, r9
    rcx = t94;

    // 0x14258b627: mov r8, rcx
    r8 = v5513;

    // 0x14258b635: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2904;

    // 0x14258b648: sub rsi, rbx
    rsi = v5548;

    // 0x14258b652: imul rsi, rcx
    rsi = v5550;

    // 0x14258b656: or rax, r14
    rax = t95;

    // 0x14258b659: or rax, r8
    rax = t96;

    // 0x14258b661: sete cl
    rcx = t97;

    // 0x14258b664: and ecx, edi
    rcx = t98;

    // 0x14258b666: mov rax, rcx
    rax = v5594;

    // 0x14258b677: mov r8, r11
    r8 = v5215;

    // 0x14258b67a: xor r8, rdi
    r8 = t99;

    // 0x14258b67d: imul r8, rdi
    r8 = t100;

    // 0x14258b681: mov rcx, r8
    rcx = v5625;

    // 0x14258b684: shr rcx, 0x3c
    rcx = t101;

    // 0x14258b688: mov r9, r8
    r9 = v5625;

    // 0x14258b68b: shr r9, 0x20
    r9 = t102;

    // 0x14258b68f: shr r9, cl
    r9 = t103;

    // 0x14258b692: xor r9, r8
    r9 = t104;

    // 0x14258b695: imul r9, rdi
    r9 = t105;

    // 0x14258b699: xor r9, rdx
    r9 = t106;

    // 0x14258b69c: add rsi, rbx
    rsi = v5571;

    // 0x14258b69f: sub r9, rsi
    r9 = t107;

    // 0x14258b6ac: add rdx, r9
    rdx = t108;

    // 0x14258b6af: imul rdx, rax
    rdx = t109;

    // 0x14258b6b3: add rdx, rsi
    rdx = t110;

    // 0x14258b6c0: mov r11, qword ptr [rbp - 0x38]
    r11 = v3090;

    // 0x14258b6c4: mov rdi, r11
    rdi = v5712;

    // 0x14258b6ce: mov rcx, rdi
    rcx = v5723;

    // 0x14258b6d5: mov rax, rdi
    rax = v5723;

    // 0x14258b6e9: mov r9, r11
    r9 = v5712;

    // 0x14258b6f3: mov rcx, r9
    rcx = v5763;

    // 0x14258b6fa: mov r10, r9
    r10 = v5763;

    // 0x14258b72c: mov r8, r11
    r8 = v5712;

    // 0x14258b736: mov rcx, r8
    rcx = v5841;

    // 0x14258b73d: mov r9, r8
    r9 = v5841;

    // 0x14258b768: mov r9, r11
    r9 = v5712;

    // 0x14258b772: mov rcx, r9
    rcx = v5908;

    // 0x14258b779: mov r10, r9
    r10 = v5908;

    // 0x14258b7b6: sub rsi, rdx
    rsi = t111;

    // 0x14258b7c1: imul rsi, r8
    rsi = v5995;

    // 0x14258b7d9: mov r8, r11
    r8 = v5712;

    // 0x14258b7e3: mov rcx, r8
    rcx = v6047;

    // 0x14258b7ea: mov r11, r8
    r11 = v6047;

    // 0x14258b808: mov rdi, r11
    rdi = v6094;

    // 0x14258b80b: sub rdi, rdx
    rdi = t112;

    // 0x14258b80e: sub rdi, rsi
    rdi = t113;

    // 0x14258b81b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2792;

    // 0x14258b822: mov r9, r10
    r9 = v6132;

    // 0x14258b825: xor r9, r8
    r9 = t114;

    // 0x14258b828: imul r9, r8
    r9 = t115;

    // 0x14258b82c: mov rcx, r9
    rcx = v6143;

    // 0x14258b82f: shr rcx, 0x3c
    rcx = t116;

    // 0x14258b833: mov r11, r9
    r11 = v6143;

    // 0x14258b836: shr r11, 0x20
    r11 = t117;

    // 0x14258b83a: shr r11, cl
    r11 = t118;

    // 0x14258b847: add rax, rdi
    rax = t119;

    // 0x14258b84a: xor r11, r9
    r11 = t120;

    // 0x14258b84d: imul r11, r8
    r11 = t121;

    // 0x14258b85b: mov r8, r10
    r8 = v6132;

    // 0x14258b85e: mov rbx, r10
    rbx = v6132;

    // 0x14258b861: xor r8, rdi
    r8 = t122;

    // 0x14258b864: imul r8, rdi
    r8 = t123;

    // 0x14258b868: mov rcx, r8
    rcx = v6206;

    // 0x14258b86b: shr rcx, 0x3c
    rcx = t124;

    // 0x14258b86f: mov r9, r8
    r9 = v6206;

    // 0x14258b872: shr r9, 0x20
    r9 = t125;

    // 0x14258b876: shr r9, cl
    r9 = t126;

    // 0x14258b879: xor r9, r8
    r9 = t127;

    // 0x14258b87c: imul r9, rdi
    r9 = t128;

    // 0x14258b880: xor r9, r11
    r9 = t129;

    // 0x14258b88d: xor rdi, r9
    rdi = t130;

    // 0x14258b89a: xor r10, r9
    r10 = t131;

    // 0x14258b89d: imul r10, r9
    r10 = t132;

    // 0x14258b8a1: mov rcx, r10
    rcx = v6271;

    // 0x14258b8a4: shr rcx, 0x3c
    rcx = t133;

    // 0x14258b8a8: mov r8, r10
    r8 = v6271;

    // 0x14258b8ab: shr r8, 0x20
    r8 = t134;

    // 0x14258b8af: shr r8, cl
    r8 = t135;

    // 0x14258b8b2: xor r8, r10
    r8 = t136;

    // 0x14258b8b5: imul r8, r9
    r8 = t137;

    // 0x14258b8b9: xor r8, r11
    r8 = t138;

    // 0x14258b8c6: mov r10, rbx
    r10 = v6197;

    // 0x14258b8c9: xor r10, r9
    r10 = t139;

    // 0x14258b8cc: imul r10, r9
    r10 = t140;

    // 0x14258b8d0: mov rcx, r10
    rcx = v6329;

    // 0x14258b8d3: shr rcx, 0x3c
    rcx = t141;

    // 0x14258b8d7: mov rbx, r10
    rbx = v6329;

    // 0x14258b8da: shr rbx, 0x20
    rbx = t142;

    // 0x14258b8de: shr rbx, cl
    rbx = t143;

    // 0x14258b8eb: xor rcx, r8
    rcx = t144;

    // 0x14258b8ee: or rcx, rdi
    rcx = t145;

    // 0x14258b8f1: xor rbx, r10
    rbx = t146;

    // 0x14258b8f4: imul rbx, r9
    rbx = t147;

    // 0x14258b8f8: xor rbx, r11
    rbx = t148;

    // 0x14258b905: xor rdi, rbx
    rdi = t149;

    // 0x14258b908: mov r8, r12
    r8 = v4132;

    // 0x14258b90b: mov r10, qword ptr [rbp - 0x30]
    r10 = v3847;

    // 0x14258b90f: and r10b, r8b
    r10 = t150;

    // 0x14258b920: lea r8, [rdx + rsi]
    r8 = t151;

    // 0x14258b924: add r8, rax
    r8 = v6436;

    // 0x14258b931: sub r9, r8
    r9 = t152;

    // 0x14258b945: or rdi, rcx
    rdi = t153;

    // 0x14258b948: setne bl
    rbx = t154;

    // 0x14258b951: mov rdi, rcx
    rdi = v6491;

    // 0x14258b958: add r8, r9
    r8 = v6438;

    // 0x14258b965: sub rcx, r8
    rcx = t155;

    // 0x14258b968: add rdx, qword ptr [rbp - 0xb8]
    rdx = t156;

    // 0x14258b96f: add rdx, rsi
    rdx = t157;

    // 0x14258b972: add rdx, rax
    rdx = v6537;

    // 0x14258b975: add rdx, r9
    rdx = v6545;

    // 0x14258b982: add rax, rdx
    rax = t158;

    // 0x14258b989: add rax, rcx
    rax = v6563;

    // 0x14258b9cb: xor r13, qword ptr [rbp - 0xb0]
    r13 = t159;

    // 0x14258b9dc: mov r12, qword ptr [rbp - 0x28]
    r12 = v3064;

    // 0x14258b9e0: imul rax, r12
    rax = t160;

    // 0x14258b9e4: sub r12, r13
    r12 = t161;

    // 0x14258b9e7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5253;

    // 0x14258b9f8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4044;

    // 0x14258b9fc: mov rsi, rdi
    rsi = v6689;

    // 0x14258ba02: add r13, rdx
    r13 = v6643;

    // 0x14258ba05: sub rsi, r13
    rsi = t162;

    // 0x14258ba08: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6708;

    // 0x14258ba0d: add r13, rsi
    r13 = t163;

    // 0x14258ba10: add rsi, rdx
    rsi = v6716;

    // 0x14258ba13: sub r12, rsi
    r12 = t164;

    // 0x14258ba16: sub rax, r13
    rax = t165;

    // 0x14258ba19: imul rax, qword ptr [rbp - 0x10]
    rax = t166;

    // 0x14258ba1e: lea r11, [rax + r13]
    r11 = t167;

    // 0x14258ba22: neg r13
    r13 = t168;

    // 0x14258ba25: sub r13, rax
    r13 = t169;

    // 0x14258ba28: sub r12, rax
    r12 = t170;

    // 0x14258ba2b: add r10, r13
    r10 = t171;

    // 0x14258ba2e: imul r10, qword ptr [rbp - 0x78]
    r10 = v6782;

    // 0x14258ba33: add r11, r10
    r11 = t172;

    // 0x14258ba36: sub r12, r10
    r12 = t173;

    // 0x14258ba39: mov rax, r12
    rax = v6802;

    // 0x14258ba44: add r11, rax
    r11 = v6794;

    // 0x14258ba47: mov rdx, rdi
    rdx = v6689;

    // 0x14258ba71: mov rax, rdx
    rax = v6835;

    // 0x14258ba78: mov r14, rdx
    r14 = v6835;

    // 0x14258baba: mov r8, rdx
    r8 = v6835;

    // 0x14258bb0b: sub r13, r10
    r13 = t174;

    // 0x14258bb1b: add r13, r15
    r13 = t175;

    // 0x14258bb27: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6812;

    // 0x14258bb2b: sub r13, rcx
    r13 = v7200;

    // 0x14258bb2e: add r13, rax
    r13 = t176;

    // 0x14258bb31: sub r12, rcx
    r12 = v6802;

    // 0x14258bb34: mov r10, qword ptr [rbp - 0x98]
    r10 = v6456;

    // 0x14258bb3f: add r11, r13
    r11 = v6827;

    // 0x14258bb42: sub r12, r13
    r12 = v7241;

    // 0x14258bb45: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6491;

    // 0x14258bb4d: add r12, r11
    r12 = v7255;

    // 0x14258bb54: mov rax, qword ptr [rbp - 0xa8]
    rax = v4496;

    // 0x14258bb5b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3077;

    // 0x14258bb62: sub rax, rsi
    rax = t177;

    // 0x14258bb65: imul rax, qword ptr [rbp - 0x18]
    rax = v7300;

    // 0x14258bb74: imul rcx, rsi
    rcx = t178;

    // 0x14258bb78: sub rcx, rax
    rcx = t179;

    // 0x14258bb7b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5594;

    // 0x14258bb7f: imul rcx, r9
    rcx = t180;

    // 0x14258bb83: add rcx, rax
    rcx = t181;

    // 0x14258bb86: lea rax, [rcx + rsi]
    rax = t182;

    // 0x14258bb8a: neg rcx
    rcx = t183;

    // 0x14258bb8d: mov rdx, rcx
    rdx = v7342;

    // 0x14258bb90: sub rdx, rsi
    rdx = t184;

    // 0x14258bba4: add rsi, qword ptr [rbp - 0xf8]
    rsi = t185;

    // 0x14258bbab: mov edi, dword ptr [rbp - 0x68]
    rdi = t186;

    // 0x14258bbae: add rdi, rdx
    rdi = t187;

    // 0x14258bbb1: add rsi, rdx
    rsi = t188;

    // 0x14258bbb4: mov r12, qword ptr [rbp - 0x78]
    r12 = v6003;

    // 0x14258bbb8: imul rdi, r12
    rdi = v7380;

    // 0x14258bbbc: add rax, rdi
    rax = t189;

    // 0x14258bbbf: sub rcx, rdi
    rcx = t190;

    // 0x14258bbc2: sub rsi, rdi
    rsi = t191;

    // 0x14258bbc5: mov rdx, rcx
    rdx = v7410;

    // 0x14258bbc8: mov r8, qword ptr [rbp - 0x38]
    r8 = v6076;

    // 0x14258bbd0: sub rsi, rdx
    rsi = v7418;

    // 0x14258bbdd: add rdi, rsi
    rdi = t192;

    // 0x14258bbe0: add rax, rdx
    rax = v7402;

    // 0x14258bbe3: sub rcx, rdx
    rcx = v7410;

    // 0x14258bbea: add rax, rdi
    rax = v7452;

    // 0x14258bbed: sub rcx, rdi
    rcx = v7460;

    // 0x14258bbf0: mov rdi, rbx
    rdi = v7271;

    // 0x14258bbf7: add rcx, rax
    rcx = v7472;

    // 0x14258bbfa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5513;

    // 0x14258bc01: or rdx, qword ptr [rbp - 0xd0]
    rdx = t193;

    // 0x14258bc0b: mov al, byte ptr [rbp - 1]
    rax = t194;

    // 0x14258bc0e: or al, bl
    rax = t194;

    // 0x14258bc1a: or rdx, qword ptr [rbp - 0xd8]
    rdx = t195;

    // 0x14258bc21: setne dl
    rdx = t196;

    // 0x14258bc24: or dl, bl
    rdx = t196;

    // 0x14258bc26: and al, dl
    rax = t197;

    // 0x14258bc28: movzx eax, al
    rax = t198;

    // 0x14258bc2b: or rdi, r10
    rdi = v7249;

    // 0x14258bc2e: mov r14, rdi
    r14 = v7560;

    // 0x14258bc31: or r14, r8
    r14 = v7428;

    // 0x14258bc34: mov rsi, r14
    rsi = v7569;

    // 0x14258bc37: or rsi, r12
    rsi = v7396;

    // 0x14258bc3a: or rax, rsi
    rax = t199;

    // 0x14258bc47: imul rdx, qword ptr [rbp - 0x50]
    rdx = t200;

    // 0x14258bc4c: imul rdx, rax
    rdx = t201;

    // 0x14258bc50: add rdx, qword ptr [rbp - 0xe0]
    rdx = t202;

    // 0x14258bc5b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2792;

    // 0x14258bc62: mov r13, rbx
    r13 = v7621;

    // 0x14258bc65: mov rax, qword ptr [rbp - 0x100]
    rax = v3591;

    // 0x14258bc6c: sub r13, rax
    r13 = t203;

    // 0x14258bc6f: or rsi, r15
    rsi = v7578;

    // 0x14258bc72: mov rdx, r9
    rdx = v7326;

    // 0x14258bc75: or rsi, r9
    rsi = t204;

    // 0x14258bc78: imul r13, rsi
    r13 = t205;

    // 0x14258bc7c: add r13, rax
    r13 = t206;

    // 0x14258bc7f: mov r10, qword ptr [rbp - 0x58]
    r10 = v4044;

    // 0x14258bc83: mov rax, r10
    rax = v7663;

    // 0x14258bcab: or r8, rax
    r8 = v7707;

    // 0x14258bcae: mov r11, qword ptr [rbp - 0x88]
    r11 = v3131;

    // 0x14258bcb5: sub r11, r8
    r11 = v7730;

    // 0x14258bcb8: mov r9, r8
    r9 = v7723;

    // 0x14258bcbb: or r15, rdx
    r15 = v7642;

    // 0x14258bcbe: mov rax, r11
    rax = v7732;

    // 0x14258bcc1: imul rax, r15
    rax = t207;

    // 0x14258bcc5: mov r8, rbx
    r8 = v7621;

    // 0x14258bcc8: sub r8, r9
    r8 = v7755;

    // 0x14258bccb: add r9, rax
    r9 = v7751;

    // 0x14258bcce: sub r8, rax
    r8 = t208;

    // 0x14258bcd1: sub r11, rax
    r11 = t209;

    // 0x14258bcd4: imul r8, r12
    r8 = v7773;

    // 0x14258bcd8: add r9, r8
    r9 = t210;

    // 0x14258bcdb: mov rax, r11
    rax = v7781;

    // 0x14258bcde: sub rax, r8
    rax = t211;

    // 0x14258bce5: add rax, r9
    rax = v7793;

    // 0x14258bcef: mov rax, qword ptr [rbp - 0x60]
    rax = v3144;

    // 0x14258bcf3: mov r9, qword ptr [rbp - 0x80]
    r9 = v3185;

    // 0x14258bcf7: sub rax, r9
    rax = v7834;

    // 0x14258bcfe: mov r8, qword ptr [rbp - 0x120]
    r8 = v3289;

    // 0x14258bd05: sub r8, r9
    r8 = v7850;

    // 0x14258bd08: sub r8, r15
    r8 = v7852;

    // 0x14258bd0b: imul r8, r12
    r8 = v7860;

    // 0x14258bd0f: add r8, r15
    r8 = v7868;

    // 0x14258bd12: add r9, r8
    r9 = v7872;

    // 0x14258bd15: sub rax, r8
    rax = t212;

    // 0x14258bd18: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6076;

    // 0x14258bd20: add r9, rax
    r9 = v7880;

    // 0x14258bd23: add rax, r8
    rax = v7872;

    // 0x14258bd26: neg rax
    rax = t213;

    // 0x14258bd2d: add rax, r9
    rax = v7902;

    // 0x14258bd34: mov rax, qword ptr [rbp - 0xb0]
    rax = v3157;

    // 0x14258bd3b: sub r10, rax
    r10 = t214;

    // 0x14258bd42: add r10, rax
    r10 = v7949;

    // 0x14258bd49: mov rax, qword ptr [rbp - 0x68]
    rax = v3170;

    // 0x14258bd4d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4029;

    // 0x14258bd54: sub rax, rdi
    rax = v7982;

    // 0x14258bd57: imul rax, rsi
    rax = t215;

    // 0x14258bd5b: add rax, rdi
    rax = v7994;

    // 0x14258bd6c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3172;

    // 0x14258bd73: imul rax, rsi
    rax = t216;

    // 0x14258bd77: mov r15, qword ptr [rbp - 0x50]
    r15 = v3103;

    // 0x14258bd7b: sub rsi, r15
    rsi = t217;

    // 0x14258bd7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5253;

    // 0x14258bd86: add r15, rdi
    r15 = v8025;

    // 0x14258bd89: mov r8, qword ptr [rbp - 0x108]
    r8 = v4069;

    // 0x14258bd90: sub r8, r15
    r8 = t218;

    // 0x14258bd93: imul r8, qword ptr [rbp - 0x18]
    r8 = v8051;

    // 0x14258bd98: add r15, r8
    r15 = t219;

    // 0x14258bd9b: add r8, rdi
    r8 = v8059;

    // 0x14258bd9e: sub rsi, r8
    rsi = t220;

    // 0x14258bda1: sub rax, r15
    rax = t221;

    // 0x14258bda4: imul rax, qword ptr [rbp - 0x10]
    rax = t222;

    // 0x14258bda9: lea rdi, [r15 + rax]
    rdi = t223;

    // 0x14258bdad: neg r15
    r15 = t224;

    // 0x14258bdb0: sub r15, rax
    r15 = t225;

    // 0x14258bdb3: sub rsi, rax
    rsi = t226;

    // 0x14258bdb6: mov r11, rbx
    r11 = v7621;

    // 0x14258bdb9: add r11, r15
    r11 = t227;

    // 0x14258bdbc: imul r11, r12
    r11 = v8127;

    // 0x14258bdc0: add rdi, r11
    rdi = t228;

    // 0x14258bdc3: sub rsi, r11
    rsi = t229;

    // 0x14258bdc6: mov r14, rsi
    r14 = v8147;

    // 0x14258bdcd: add rdi, r14
    rdi = v8139;

    // 0x14258bdd6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4496;

    // 0x14258bdea: mov r8, rdx
    r8 = v8171;

    // 0x14258be1a: mov r9, qword ptr [rbp - 0x30]
    r9 = v6575;

    // 0x14258be1e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x14258be29: mov r9, qword ptr [rbp - 0x28]
    r9 = v7277;

    // 0x14258be37: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7602;

    // 0x14258be48: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7815;

    // 0x14258be57: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7930;

    // 0x14258be63: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7963;

    // 0x14258be6f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7998;

    // 0x14258bea5: mov rdx, r15
    rdx = v8109;

    // 0x14258bea8: sub rdx, r11
    rdx = t230;

    // 0x14258beab: add rdx, rax
    rdx = t231;

    // 0x14258beb2: sub rdx, r14
    rdx = v8447;

    // 0x14258beb5: add rdx, rcx
    rdx = t232;

    // 0x14258beb8: sub rsi, r14
    rsi = v8147;

    // 0x14258bebb: mov r10, qword ptr [rbp - 0x98]
    r10 = v6456;

    // 0x14258bec6: add rdi, rdx
    rdi = v8161;

    // 0x14258bec9: sub rsi, rdx
    rsi = v8478;

    // 0x14258becc: mov r11, qword ptr [rbp - 0x48]
    r11 = v6491;

    // 0x14258bed4: add rsi, rdi
    rsi = v8492;

    // 0x14258bee9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6094;

    // 0x14258befa: mov rdx, rcx
    rdx = v8545;

    // 0x14258bf0e: add rcx, rax
    rcx = v8557;

    // 0x14258bf23: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5253;

    // 0x14258bf43: add rcx, rdx
    rcx = v8602;

    // 0x14258bf46: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8604;

    // 0x14258bf5b: imul rsi, qword ptr [rbp - 0x10]
    rsi = t233;

    // 0x14258bf60: sub rdx, rsi
    rdx = t234;

    // 0x14258bf6d: add rdi, rdx
    rdi = t235;

    // 0x14258bf70: imul rdi, qword ptr [rbp - 0x78]
    rdi = v8648;

    // 0x14258bf75: sub rdx, rdi
    rdx = t236;

    // 0x14258bf82: add r8, rdx
    r8 = t237;

    // 0x14258bf8a: sub rdx, r8
    rdx = v8660;

    // 0x14258bf97: add r9, rdx
    r9 = t238;

    // 0x14258bf9e: sub rdx, r9
    rdx = v8682;

    // 0x14258bfab: add r10, rdx
    r10 = t239;

    // 0x14258bfb2: add rax, qword ptr [rbp - 0x90]
    rax = v3118;

    // 0x14258bfbc: add rax, rsi
    rax = t240;

    // 0x14258bfbf: add rax, rdi
    rax = t241;

    // 0x14258bfc2: add rax, r8
    rax = v8750;

    // 0x14258bfc5: add rax, r9
    rax = v8758;

    // 0x14258bfc8: add rax, r10
    rax = v8766;

    // 0x14258bfd5: add rcx, rax
    rcx = t242;

    // 0x14258bfd8: add rcx, qword ptr [rbp - 0x30]
    rcx = t243;

    // 0x14258bfe3: pop rbp
    rbp = v2057;

    // 0x14040c18f: mov rsp, r12
    rsp = v8267;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8280;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7494;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8304;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7655;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8328;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8341;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8354;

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
    rdi = v8367;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8514;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040c19f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x140495fee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223f4b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223f4c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14258ad2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14258ad41: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t328;
    *(uint8_t*)0x7fff001fed96 = t329;
    *(uint8_t*)0x7fff001fed95 = t330;
    *(uint8_t*)0x7fff001fed94 = t331;
    *(uint8_t*)0x7fff001fed93 = t332;
    *(uint8_t*)0x7fff001fed92 = t333;
    *(uint8_t*)0x7fff001fed91 = t334;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14258ad5d: cmp rax, 0x20
    *(bytes<0>*)<sym> = t335;

    // 0x14258ad61: adc ecx, 0
    *(bytes<0>*)<sym> = t336;

    // 0x14258ad7d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2fcbd9f0a1322361;

    // 0x14258ad90: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x2fcbd9f0a1322362;

    // 0x14258ada4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x490044cac73e621a;

    // 0x14258adab: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x14258adb9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x490044cac73e6219;

    // 0x14258addf: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe4f2683694725fda;

    // 0x14258ae24: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x14258ae2f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x6d;
    *(uint8_t*)0x7fff001fed7e = 0x3a;
    *(uint8_t*)0x7fff001fed7d = 0xb3;
    *(uint8_t*)0x7fff001fed7c = 0x1c;
    *(uint8_t*)0x7fff001fed7b = 0xe6;
    *(uint8_t*)0x7fff001fed7a = 0x4b;
    *(uint8_t*)0x7fff001fed79 = 0xf3;
    *(uint64_t*)0x7fff001fed78 = v3051;

    // 0x14258ae3b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t337;
    *(uint8_t*)0x7fff001fee0e = t338;
    *(uint8_t*)0x7fff001fee0d = t339;
    *(uint8_t*)0x7fff001fee0c = t340;
    *(uint8_t*)0x7fff001fee0b = t341;
    *(uint8_t*)0x7fff001fee0a = t342;
    *(uint8_t*)0x7fff001fee09 = t343;
    *(uint64_t*)0x7fff001fee08 = v3064;

    // 0x14258ae44: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t344;
    *(uint8_t*)0x7fff001fed1e = t345;
    *(uint8_t*)0x7fff001fed1d = t346;
    *(uint8_t*)0x7fff001fed1c = t347;
    *(uint8_t*)0x7fff001fed1b = t348;
    *(uint8_t*)0x7fff001fed1a = t349;
    *(uint8_t*)0x7fff001fed19 = t350;
    *(uint64_t*)0x7fff001fed18 = v3077;

    // 0x14258ae50: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3090;

    // 0x14258ae59: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t351;
    *(uint8_t*)0x7fff001fede6 = t352;
    *(uint8_t*)0x7fff001fede5 = t353;
    *(uint8_t*)0x7fff001fede4 = t354;
    *(uint8_t*)0x7fff001fede3 = t355;
    *(uint8_t*)0x7fff001fede2 = t356;
    *(uint8_t*)0x7fff001fede1 = t357;
    *(uint64_t*)0x7fff001fede0 = v3103;

    // 0x14258ae6d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3118;

    // 0x14258ae7c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t358;
    *(uint8_t*)0x7fff001fedae = t359;
    *(uint8_t*)0x7fff001fedad = t360;
    *(uint8_t*)0x7fff001fedac = t361;
    *(uint8_t*)0x7fff001fedab = t362;
    *(uint8_t*)0x7fff001fedaa = t363;
    *(uint8_t*)0x7fff001feda9 = t364;
    *(uint64_t*)0x7fff001feda8 = v3131;

    // 0x14258ae8b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3144;

    // 0x14258ae97: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t365;
    *(uint8_t*)0x7fff001fed86 = t366;
    *(uint8_t*)0x7fff001fed85 = t367;
    *(uint8_t*)0x7fff001fed84 = t368;
    *(uint8_t*)0x7fff001fed83 = t369;
    *(uint8_t*)0x7fff001fed82 = t370;
    *(uint8_t*)0x7fff001fed81 = t371;
    *(uint64_t*)0x7fff001fed80 = v3157;

    // 0x14258aeae: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t372;
    *(uint8_t*)0x7fff001fed0e = t373;
    *(uint8_t*)0x7fff001fed0d = t374;
    *(uint8_t*)0x7fff001fed0c = t375;
    *(uint8_t*)0x7fff001fed0b = t376;
    *(uint8_t*)0x7fff001fed0a = t377;
    *(uint8_t*)0x7fff001fed09 = t378;
    *(uint64_t*)0x7fff001fed08 = v3172;

    // 0x14258aef3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3200;

    // 0x14258af17: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t379;
    *(uint8_t*)0x7fff001fed16 = t380;
    *(uint8_t*)0x7fff001fed15 = t381;
    *(uint8_t*)0x7fff001fed14 = t382;
    *(uint8_t*)0x7fff001fed13 = t383;
    *(uint8_t*)0x7fff001fed12 = t384;
    *(uint8_t*)0x7fff001fed11 = t385;
    *(uint64_t*)0x7fff001fed10 = v3289;

    // 0x14258af28: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff02f = t379;
    *(uint8_t*)0x7fff001ff02e = t380;
    *(uint8_t*)0x7fff001ff02d = t381;
    *(uint8_t*)0x7fff001ff02c = t382;
    *(uint8_t*)0x7fff001ff02b = t383;
    *(uint8_t*)0x7fff001ff02a = t384;
    *(uint8_t*)0x7fff001ff029 = t385;
    *(uint64_t*)0x7fff001ff028 = v3289;

    // 0x14258af3f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t386;
    *(uint8_t*)0x7fff001fedf6 = t387;
    *(uint8_t*)0x7fff001fedf5 = t388;
    *(uint8_t*)0x7fff001fedf4 = t389;
    *(uint8_t*)0x7fff001fedf3 = t390;
    *(uint8_t*)0x7fff001fedf2 = t391;
    *(uint8_t*)0x7fff001fedf1 = t392;
    *(uint64_t*)0x7fff001fedf0 = v3332;

    // 0x14258af7a: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x14258af8e: mov edi, r10d
    *(bytes<0>*)<sym> = t393;

    // 0x14258af94: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v3170;

    // 0x14258af98: sub edi, esi
    *(bytes<0>*)<sym> = t401;

    // 0x14258af9a: add edi, 0xddfb6189
    *(bytes<0>*)<sym> = t402;

    // 0x14258afa4: add esi, edi
    *(bytes<0>*)<sym> = t403;

    // 0x14258afa6: add esi, 0x22049e77
    *(bytes<0>*)<sym> = t404;

    // 0x14258afbe: mov dword ptr [rax + rdi], esi
    *(uint8_t*)0x7fff001ff023 = t405;
    *(uint8_t*)0x7fff001ff022 = t406;
    *(uint8_t*)0x7fff001ff021 = t407;
    *(uint8_t*)0x7fff001ff020 = t408;
    *(uint32_t*)0x7fff001ff020 = v3495;

    // 0x14258afc1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3185;

    // 0x14258afe7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b030: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x14258b08e: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x43;
    *(uint8_t*)0x7fff001fed36 = 0xf7;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0x79;
    *(uint8_t*)0x7fff001fed33 = 0xa2;
    *(uint8_t*)0x7fff001fed32 = 0x67;
    *(uint8_t*)0x7fff001fed31 = 0x94;
    *(uint64_t*)0x7fff001fed30 = v3591;

    // 0x14258b0cb: shr r12d, 0x1f
    *(bytes<0>*)<sym> = t416;

    // 0x14258b0d3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v3847;

    // 0x14258b11c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x88;

    // 0x14258b137: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b13e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4029;

    // 0x14258b153: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4044;

    // 0x14258b1c0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4069;

    // 0x14258b1d1: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x1bb53c;

    // 0x14258b1ef: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x21f588;

    // 0x14258b20a: mov qword ptr [rax + r8], rdi
    *(uint8_t*)0x7fff001fee17 = 0x4c;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xd0;
    *(uint8_t*)0x7fff001fee14 = 0xfa;
    *(uint8_t*)0x7fff001fee13 = 0xc4;
    *(uint8_t*)0x7fff001fee12 = 0x1b;
    *(uint8_t*)0x7fff001fee11 = 0xb5;
    *(uint64_t*)0x7fff001fee10 = v4265;

    // 0x14258b255: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b26b: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b2a1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4496;

    // 0x14258b3db: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4832;

    // 0x14258b50a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3905b04bb394532d;

    // 0x14258b550: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5253;

    // 0x14258b59a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t424;
    *(uint8_t*)0x7fff001fed5e = t425;
    *(uint8_t*)0x7fff001fed5d = t426;
    *(uint8_t*)0x7fff001fed5c = t427;
    *(uint8_t*)0x7fff001fed5b = t428;
    *(uint8_t*)0x7fff001fed5a = t429;
    *(uint8_t*)0x7fff001fed59 = t430;
    *(uint64_t*)0x7fff001fed58 = v5344;

    // 0x14258b5dd: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t431;
    *(uint8_t*)0x7fff001fed56 = t432;
    *(uint8_t*)0x7fff001fed55 = t433;
    *(uint8_t*)0x7fff001fed54 = t434;
    *(uint8_t*)0x7fff001fed53 = t435;
    *(uint8_t*)0x7fff001fed52 = t436;
    *(uint8_t*)0x7fff001fed51 = t437;
    *(uint64_t*)0x7fff001fed50 = v5215;

    // 0x14258b609: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t438;
    *(uint8_t*)0x7fff001fed66 = t439;
    *(uint8_t*)0x7fff001fed65 = t440;
    *(uint8_t*)0x7fff001fed64 = t441;
    *(uint8_t*)0x7fff001fed63 = t442;
    *(uint8_t*)0x7fff001fed62 = t443;
    *(uint8_t*)0x7fff001fed61 = t444;
    *(uint64_t*)0x7fff001fed60 = v5475;

    // 0x14258b62a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t445;
    *(uint8_t*)0x7fff001fed6e = t446;
    *(uint8_t*)0x7fff001fed6d = t447;
    *(uint8_t*)0x7fff001fed6c = t448;
    *(uint8_t*)0x7fff001fed6b = t449;
    *(uint8_t*)0x7fff001fed6a = t450;
    *(uint8_t*)0x7fff001fed69 = t451;
    *(uint64_t*)0x7fff001fed68 = v5513;

    // 0x14258b64e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5558;

    // 0x14258b664: and ecx, edi
    *(bytes<0>*)<sym> = t452;

    // 0x14258b669: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v5594;

    // 0x14258b7a3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xce;

    // 0x14258b7bd: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6003;

    // 0x14258b801: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x99;
    *(uint8_t*)0x7fff001fed4e = 0x4b;
    *(uint8_t*)0x7fff001fed4d = 0x99;
    *(uint8_t*)0x7fff001fed4c = 0x5c;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0x81;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v6094;

    // 0x14258b919: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6076;

    // 0x14258b938: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6456;

    // 0x14258b954: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6491;

    // 0x14258b98c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t460;
    *(uint8_t*)0x7fff001fee06 = t461;
    *(uint8_t*)0x7fff001fee05 = t462;
    *(uint8_t*)0x7fff001fee04 = t463;
    *(uint8_t*)0x7fff001fee03 = t464;
    *(uint8_t*)0x7fff001fee02 = t465;
    *(uint8_t*)0x7fff001fee01 = t466;
    *(uint64_t*)0x7fff001fee00 = v6575;

    // 0x14258b99a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x99;
    *(uint8_t*)0x7fff001fed76 = 0xe2;
    *(uint8_t*)0x7fff001fed75 = 0x97;
    *(uint8_t*)0x7fff001fed74 = 0x37;
    *(uint8_t*)0x7fff001fed73 = 0xe5;
    *(uint8_t*)0x7fff001fed72 = 0x6d;
    *(uint8_t*)0x7fff001fed71 = 0xbf;
    *(uint64_t*)0x7fff001fed70 = v2840;

    // 0x14258ba40: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6812;

    // 0x14258ba88: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258ba90: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bacd: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bade: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258baed: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bafb: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bb50: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t467;
    *(uint8_t*)0x7fff001fee0e = t468;
    *(uint8_t*)0x7fff001fee0d = t469;
    *(uint8_t*)0x7fff001fee0c = t470;
    *(uint8_t*)0x7fff001fee0b = t471;
    *(uint8_t*)0x7fff001fee0a = t472;
    *(uint8_t*)0x7fff001fee09 = t473;
    *(uint64_t*)0x7fff001fee08 = v7277;

    // 0x14258bbab: mov edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t393;

    // 0x14258bc28: movzx eax, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x14258bc57: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t476;
    *(uint8_t*)0x7fff001fedc6 = t477;
    *(uint8_t*)0x7fff001fedc5 = t478;
    *(uint8_t*)0x7fff001fedc4 = t479;
    *(uint8_t*)0x7fff001fedc3 = t480;
    *(uint8_t*)0x7fff001fedc2 = t481;
    *(uint8_t*)0x7fff001fedc1 = t482;
    *(uint64_t*)0x7fff001fedc0 = v7602;

    // 0x14258bce8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t483;
    *(uint8_t*)0x7fff001fedae = t484;
    *(uint8_t*)0x7fff001fedad = t485;
    *(uint8_t*)0x7fff001fedac = t486;
    *(uint8_t*)0x7fff001fedab = t487;
    *(uint8_t*)0x7fff001fedaa = t488;
    *(uint8_t*)0x7fff001feda9 = t489;
    *(uint64_t*)0x7fff001feda8 = v7815;

    // 0x14258bd30: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t490;
    *(uint8_t*)0x7fff001fedd6 = t491;
    *(uint8_t*)0x7fff001fedd5 = t492;
    *(uint8_t*)0x7fff001fedd4 = t493;
    *(uint8_t*)0x7fff001fedd3 = t494;
    *(uint8_t*)0x7fff001fedd2 = t495;
    *(uint8_t*)0x7fff001fedd1 = t496;
    *(uint64_t*)0x7fff001fedd0 = v7930;

    // 0x14258bd45: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v7963;

    // 0x14258bd5e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t504;
    *(uint8_t*)0x7fff001fedce = t505;
    *(uint8_t*)0x7fff001fedcd = t506;
    *(uint8_t*)0x7fff001fedcc = t507;
    *(uint8_t*)0x7fff001fedcb = t508;
    *(uint8_t*)0x7fff001fedca = t509;
    *(uint8_t*)0x7fff001fedc9 = t510;
    *(uint64_t*)0x7fff001fedc8 = v7998;

    // 0x14258bdf3: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258be17: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258be25: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t511;
    *(uint8_t*)0x7fff001fee46 = t512;
    *(uint8_t*)0x7fff001fee45 = t513;
    *(uint8_t*)0x7fff001fee44 = t514;
    *(uint8_t*)0x7fff001fee43 = t515;
    *(uint8_t*)0x7fff001fee42 = t516;
    *(uint8_t*)0x7fff001fee41 = t517;
    *(uint64_t*)0x7fff001fee40 = v8265;

    // 0x14258be2d: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
    *(uint64_t*)0x7fff001fee48 = v8280;

    // 0x14258be32: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t525;
    *(uint8_t*)0x7fff001fee76 = t526;
    *(uint8_t*)0x7fff001fee75 = t527;
    *(uint8_t*)0x7fff001fee74 = t528;
    *(uint8_t*)0x7fff001fee73 = t529;
    *(uint8_t*)0x7fff001fee72 = t530;
    *(uint8_t*)0x7fff001fee71 = t531;
    *(uint64_t*)0x7fff001fee70 = v7494;

    // 0x14258be3b: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t532;
    *(uint8_t*)0x7fff001fee96 = t533;
    *(uint8_t*)0x7fff001fee95 = t534;
    *(uint8_t*)0x7fff001fee94 = t535;
    *(uint8_t*)0x7fff001fee93 = t536;
    *(uint8_t*)0x7fff001fee92 = t537;
    *(uint8_t*)0x7fff001fee91 = t538;
    *(uint64_t*)0x7fff001fee90 = v8304;

    // 0x14258be40: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
    *(uint64_t*)0x7fff001feec8 = v7655;

    // 0x14258be4f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v8328;

    // 0x14258be5b: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t553;
    *(uint8_t*)0x7fff001fef36 = t554;
    *(uint8_t*)0x7fff001fef35 = t555;
    *(uint8_t*)0x7fff001fef34 = t556;
    *(uint8_t*)0x7fff001fef33 = t557;
    *(uint8_t*)0x7fff001fef32 = t558;
    *(uint8_t*)0x7fff001fef31 = t559;
    *(uint64_t*)0x7fff001fef30 = v8341;

    // 0x14258be67: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t560;
    *(uint8_t*)0x7fff001fef46 = t561;
    *(uint8_t*)0x7fff001fef45 = t562;
    *(uint8_t*)0x7fff001fef44 = t563;
    *(uint8_t*)0x7fff001fef43 = t564;
    *(uint8_t*)0x7fff001fef42 = t565;
    *(uint8_t*)0x7fff001fef41 = t566;
    *(uint64_t*)0x7fff001fef40 = v8354;

    // 0x14258be73: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v8367;

    // 0x14258be81: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bed7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v8514;

    // 0x14258bf11: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x4c;
    *(uint8_t*)0x7fff001fefde = 0xca;
    *(uint8_t*)0x7fff001fefdd = 0x9b;
    *(uint8_t*)0x7fff001fefdc = 0x5d;
    *(uint8_t*)0x7fff001fefdb = 0x7e;
    *(uint8_t*)0x7fff001fefda = 0x4b;
    *(uint8_t*)0x7fff001fefd9 = 0x1;
    *(uint64_t*)0x7fff001fefd8 = v8569;

    // 0x14040c192: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x14040c197;

    // 0x14040c19f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x14040c1a3;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x58 = t581;
    *(uint8_t*)0x58 = t581;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x58 = t582;
    *(uint8_t*)0x58 = t582;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x58 = t583;
    *(uint8_t*)0x58 = t583;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x58 = t584;
    *(uint8_t*)0x58 = t584;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x58 = t585;
    *(uint8_t*)0x58 = t585;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x58 = t586;
    *(uint8_t*)0x58 = t586;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x58 = t587;
    *(uint8_t*)0x58 = t587;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x58 = t588;
    *(uint8_t*)0x58 = t588;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x58 = t589;
    *(uint8_t*)0x58 = t589;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x58 = t590;
    *(uint8_t*)0x58 = t590;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x58 = t591;
    *(uint8_t*)0x58 = t591;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x58 = t592;
    *(uint8_t*)0x58 = t592;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x58 = t593;
    *(uint8_t*)0x58 = t593;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t594;
    *(uint8_t*)0x58 = t594;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t595;
    *(uint8_t*)0x58 = t595;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t596;
    *(uint8_t*)0x58 = t596;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x58 = t597;
    *(uint8_t*)0x58 = t597;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x58 = t598;
    *(uint8_t*)0x58 = t598;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x58 = t599;
    *(uint8_t*)0x58 = t599;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x58 = t600;
    *(uint8_t*)0x58 = t600;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x58 = t601;
    *(uint8_t*)0x58 = t601;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t602;
    *(uint8_t*)0x58 = t602;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t603;
    *(uint8_t*)0x58 = t603;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t604;
    *(uint8_t*)0x58 = t604;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x58 = t605;
    *(uint8_t*)0x58 = t605;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x58 = t606;
    *(uint8_t*)0x58 = t606;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x58 = t607;
    *(uint8_t*)0x58 = t607;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x58 = t608;
    *(uint8_t*)0x58 = t608;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x58 = t609;
    *(uint8_t*)0x58 = t609;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t610;
    *(uint8_t*)0x58 = t610;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t611;
    *(uint8_t*)0x58 = t611;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t612;
    *(uint8_t*)0x58 = t612;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x58 = t613;
    *(uint8_t*)0x58 = t613;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x58 = t614;
    *(uint8_t*)0x58 = t614;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x58 = t615;
    *(uint8_t*)0x58 = t615;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x58 = t616;
    *(uint8_t*)0x58 = t616;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x58 = t617;
    *(uint8_t*)0x58 = t617;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x58 = t618;
    *(uint8_t*)0x58 = t618;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x58 = t619;
    *(uint8_t*)0x58 = t619;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x58 = t620;
    *(uint8_t*)0x58 = t620;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x58 = t621;
    *(uint8_t*)0x58 = t621;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x58 = t622;
    *(uint8_t*)0x58 = t622;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x58 = t623;
    *(uint8_t*)0x58 = t623;
```
