# Devirtualized pseudocode — chain driver_1404069db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404069db` |
| seed | `0xb6ff7c27219e8288` |
| insns_emulated | `3485` |
| expected_insns | `823` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a18` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 811 |
| raw mem_writes | 6308 |
| stmts after lifting | 2077 |
| constant-only writes before fold | 1057 |
| constant-only writes after fold  | 1057 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a1a
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2807)
    t2 = zext<?>(v2832)
    t3 = (v2824 * v2833)
    t4 = concat(extract<63:8>(v2403), 0x0)
    t5 = zext<?>(v3096)
    t6 = concat(extract<63:8>(v3097), 0x0)
    t7 = (v3106 - v2807)
    t8 = (v3108 - v2851)
    t9 = (v3426 ^ v3413)
   t10 = (v3428 * v3413)
   t11 = (v3439 >> 0x3c)
   t12 = (v3467 >> 0x20)
   t13 = zext<?>(v3478)
   t14 = (v3471 >> (zext<64>(extract<7:0>(v3441)) & 0x3f))
   t15 = (v3508 ^ v3506)
   t16 = (v3510 * v3506)
   t17 = (v3521 >> 0x3c)
   t18 = (v3530 >> 0x20)
   t19 = zext<?>(v3541)
   t20 = (v3534 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t21 = (v3481 ^ v3435)
   t22 = (v3551 * v3413)
   t23 = (v3544 ^ v3517)
   t24 = (v3562 * v3506)
   t25 = (v3569 ^ v3558)
   t26 = (v3582 ^ v3580)
   t27 = (v3584 * v3580)
   t28 = (v3595 >> 0x3c)
   t29 = (v3604 >> 0x20)
   t30 = zext<?>(v3615)
   t31 = (v3608 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t32 = (v3625 ^ v3573)
   t33 = (v3618 ^ v3591)
   t34 = (v3634 * v3580)
   t35 = (v3641 ^ v3558)
   t36 = (v3652 ^ v3645)
   t37 = (v3654 | v3627)
   t38 = (v3670 ^ v3668)
   t39 = (v3672 * v3668)
   t40 = (v3683 >> 0x3c)
   t41 = (v3692 >> 0x20)
   t42 = zext<?>(v3703)
   t43 = (v3696 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
   t44 = (v3706 ^ v3679)
   t45 = (v3713 * v3668)
   t46 = (v3720 ^ v3558)
   t47 = (v3731 ^ v3724)
   t48 = concat(0x0, (0x1 & v2848))
   t49 = (v3733 | v3661)
   t50 = concat(0x0, ((v3783 == 0) ? 0x1 : 0x0))
   t51 = zext<?>(v3788)
   t52 = zext<?>(v3791)
   t53 = (v4142 + v4140)
   t54 = (v4172 & v3411)
   t55 = (v4185 + v4185)
   t56 = (v4200 + v3411)
   t57 = (v4202 - v4192)
   t58 = (v4222 & v4220)
   t59 = (v4210 & v4220)
   t60 = (v4238 >> 0x23)
   t61 = (v3411 >> 0x22)
   t62 = zext<?>(v4254)
   t63 = zext<?>(v4270)
   t64 = (v4212 & v4220)
   t65 = zext<?>(v4294)
   t66 = (v4344 | v3792)
   t67 = (v4358 * v4351)
   t68 = (v4364 + v4360)
   t69 = (v4366 * v2055)
   t70 = (v4534 * v4536)
   t71 = (v4552 - v4538)
   t72 = (v4568 + v4538)
   t73 = (v4632 * v4536)
   t74 = (v4640 - v4648)
   t75 = (v4664 + v4648)
   t76 = (v4762 * v4536)
   t77 = (v4795 + v4770)
   t78 = (v4826 - v4813)
   t79 = (v4842 + v4834)
   t80 = (v4852 + v4813)
   t81 = zext<?>(v5008)
   t82 = concat(extract<63:8>(v4874), 0x68)
   t83 = (v5009 << 0x23)
   t84 = (v5063 | v4279)
   t85 = (v5192 * v3792)
   t86 = (v5206 - v5200)
   t87 = (v5259 - v5200)
   t88 = (v5283 + v5275)
   t89 = (v5293 + v5200)
   t90 = (v5317 + v5309)
   t91 = -(v5070)
   t92 = (v4486 + v5370)
   t93 = (v5449 >> 0x6)
   t94 = (v5386 - v5469)
   t95 = (v5370 + v5451)
   t96 = (v5481 - v5469)
   t97 = (v5378 + v5469)
   t98 = (v5505 * v5507)
   t99 = (v5489 - v5509)
  t100 = (v5473 - v5509)
  t101 = (v5497 + v5509)
  t102 = zext<?>(v5590)
  t103 = zext<?>(v5593)
  t104 = (v5610 - v5612)
  t105 = concat(extract<63:8>(v5447), 0x0)
  t106 = concat(extract<63:8>(v5447), 0x8c)
  t107 = (v5649 * v5614)
  t108 = (v5594 - v5612)
  t109 = (v5672 + v5612)
  t110 = (v5676 - v5672)
  t111 = (v5614 - v5672)
  t112 = (v5749 * v5665)
  t113 = (v5780 * v4351)
  t114 = (v5786 + v5782)
  t115 = (v5788 * v4430)
  t116 = (v5874 * v5665)
  t117 = (v5919 * v5665)
  t118 = (v5933 + v5927)
  t119 = -(v6009)
  t120 = (v6019 + v6009)
  t121 = (v6009 - v6042)
  t122 = (v6052 + v6042)
  t123 = (v6064 - v6023)
  t124 = (v6085 * v6066)
  t125 = zext<?>(v6095)
  t126 = zext<?>(v6098)
  t127 = zext<?>(v6106)
  t128 = zext<?>(v6115)
  t129 = zext<?>(v6120)
  t130 = zext<?>(v6128)
  t131 = zext<?>(v6137)
  t132 = zext<?>(v6140)
  t133 = zext<?>(v6149)
  t134 = (v6157 >> 0x19)
  t135 = (v6166 >> 0x18)
  t136 = zext<?>(v6175)
  t137 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((~(v6209) & ~(v6213)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6217)
  t140 = zext<?>(v6228)
  t141 = zext<?>(v6233)
  t142 = zext<?>(v6241)
  t143 = zext<?>(v6250)
  t144 = zext<?>(v6259)
  t145 = (v6251 << 0x19)
  t146 = (v6150 | v6267)
  t147 = (v6281 >> 0x32)
  t148 = (v6093 >> 0x31)
  t149 = zext<?>(v6297)
  t150 = concat(0x0, ((v6317 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6321)
  t152 = concat(0x0, ((v6340 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6348)
  t154 = concat(0x0, (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6508)
  t156 = concat(0x0, ((v6514 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6518)
  t158 = zext<?>(v6526)
  t159 = zext<?>(v6534)
  t160 = zext<?>(v6543)
  t161 = zext<?>(v6552)
  t162 = (v6561 & v6274)
  t163 = zext<?>(v6570)
  t164 = (v6571 << 0x32)
  t165 = (v6563 - v6586)
  t166 = (v6588 + v6579)
  t167 = (v6586 + v6087)
  t168 = (v6596 - v6087)
  t169 = (v6614 - v6087)
  t170 = (v6675 * v6683)
  t171 = (v6691 - v6685)
  t172 = (v6709 + v6707)
  t173 = (v6719 + v6685)
  t174 = (v6739 + v6731)
  t175 = (v6806 * v6683)
  t176 = (v6796 - v6808)
  t177 = (v6820 + v6812)
  t178 = (v6834 + v6804)
  t179 = (v6862 + v6808)
  t180 = (v6886 + v6373)
  t181 = (v6902 + v6894)
  t182 = (v7078 * v7076)
  t183 = (v7084 >> 0x20)
  t184 = (v7093 >> 0x3c)
  t185 = (v7086 >> (zext<64>(extract<7:0>(v7095)) & 0x3f))
  t186 = (v7102 ^ v7080)
  t187 = (v7111 * v7076)
  t188 = (v7118 ^ v7072)
  t189 = (v7074 << 0x30)
  t190 = (v7129 | v6968)
  t191 = (v7143 * v7122)
  t192 = -(v7145)
  t193 = (v7161 * v7122)
  t194 = (v7167 ^ v7072)
  t195 = (v7169 ^ v7163)
  t196 = (v7183 * v7122)
  t197 = (v7189 - v7185)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2794)
  t283 = extract<55:48>(v2794)
  t284 = extract<47:40>(v2794)
  t285 = extract<39:32>(v2794)
  t286 = extract<31:24>(v2794)
  t287 = extract<23:16>(v2794)
  t288 = extract<15:8>(v2794)
  t289 = extract<63:56>(v2807)
  t290 = extract<55:48>(v2807)
  t291 = extract<47:40>(v2807)
  t292 = extract<39:32>(v2807)
  t293 = extract<31:24>(v2807)
  t294 = extract<23:16>(v2807)
  t295 = extract<15:8>(v2807)
  t296 = (extract<31:0>(v2794) >> 0x1f)
  t297 = extract<63:56>(v2833)
  t298 = extract<55:48>(v2833)
  t299 = extract<47:40>(v2833)
  t300 = extract<39:32>(v2833)
  t301 = extract<31:24>(v2832)
  t302 = extract<23:16>(v2832)
  t303 = extract<15:8>(v2832)
  t304 = extract<63:56>(v2851)
  t305 = extract<55:48>(v2851)
  t306 = extract<47:40>(v2851)
  t307 = extract<39:32>(v2851)
  t308 = extract<31:24>(v2851)
  t309 = extract<23:16>(v2851)
  t310 = extract<15:8>(v2851)
  t311 = extract<31:0>(v2961)
  t312 = extract<31:0>(v3441)
  t313 = extract<31:0>(v3523)
  t314 = extract<31:0>(v3597)
  t315 = extract<31:0>(v3685)
  t316 = (0x1 & v2848)
  t317 = zext<?>(v3787)
  t318 = (v3788 & extract<31:0>(v3785))
  t319 = extract<63:56>(v3792)
  t320 = extract<55:48>(v3792)
  t321 = extract<47:40>(v3792)
  t322 = extract<39:32>(v3792)
  t323 = extract<31:24>(v3791)
  t324 = extract<23:16>(v3791)
  t325 = extract<15:8>(v3791)
  t326 = extract<63:56>(v3411)
  t327 = extract<55:48>(v3411)
  t328 = extract<47:40>(v3411)
  t329 = extract<39:32>(v3411)
  t330 = extract<31:24>(v3411)
  t331 = extract<23:16>(v3411)
  t332 = extract<15:8>(v3411)
  t333 = (extract<31:0>(v4247) & 0x117dcfdf)
  t334 = (v4231 - v4224)
  t335 = (extract<31:0>(v4240) + zext<?>(v4264))
  t336 = (v4231 - v4279)
  t337 = (v4270 - (v4254 + zext<?>(v4288)))
  t338 = extract<63:56>(v4376)
  t339 = extract<55:48>(v4376)
  t340 = extract<47:40>(v4376)
  t341 = extract<39:32>(v4376)
  t342 = extract<31:24>(v4376)
  t343 = extract<23:16>(v4376)
  t344 = extract<15:8>(v4376)
  t345 = extract<63:56>(v4404)
  t346 = extract<55:48>(v4404)
  t347 = extract<47:40>(v4404)
  t348 = extract<39:32>(v4404)
  t349 = extract<31:24>(v4404)
  t350 = extract<23:16>(v4404)
  t351 = extract<15:8>(v4404)
  t352 = extract<63:56>(v4417)
  t353 = extract<55:48>(v4417)
  t354 = extract<47:40>(v4417)
  t355 = extract<39:32>(v4417)
  t356 = extract<31:24>(v4417)
  t357 = extract<23:16>(v4417)
  t358 = extract<15:8>(v4417)
  t359 = extract<63:56>(v4434)
  t360 = extract<55:48>(v4434)
  t361 = extract<47:40>(v4434)
  t362 = extract<39:32>(v4434)
  t363 = extract<31:24>(v4434)
  t364 = extract<23:16>(v4434)
  t365 = extract<15:8>(v4434)
  t366 = extract<63:56>(v4460)
  t367 = extract<55:48>(v4460)
  t368 = extract<47:40>(v4460)
  t369 = extract<39:32>(v4460)
  t370 = extract<31:24>(v4460)
  t371 = extract<23:16>(v4460)
  t372 = extract<15:8>(v4460)
  t373 = extract<63:56>(v4473)
  t374 = extract<55:48>(v4473)
  t375 = extract<47:40>(v4473)
  t376 = extract<39:32>(v4473)
  t377 = extract<31:24>(v4473)
  t378 = extract<23:16>(v4473)
  t379 = extract<15:8>(v4473)
  t380 = (v4294 + 0x8bee7ef)
  t381 = extract<63:56>(v5333)
  t382 = extract<55:48>(v5333)
  t383 = extract<47:40>(v5333)
  t384 = extract<39:32>(v5333)
  t385 = extract<31:24>(v5333)
  t386 = extract<23:16>(v5333)
  t387 = extract<15:8>(v5333)
  t388 = extract<63:56>(v5451)
  t389 = extract<55:48>(v5451)
  t390 = extract<47:40>(v5451)
  t391 = extract<39:32>(v5451)
  t392 = extract<31:24>(v5451)
  t393 = extract<23:16>(v5451)
  t394 = extract<15:8>(v5451)
  t395 = extract<31:0>(v5447)
  t396 = (v5590 & 0x51234879)
  t397 = extract<63:56>(v5726)
  t398 = extract<55:48>(v5726)
  t399 = extract<47:40>(v5726)
  t400 = extract<39:32>(v5726)
  t401 = extract<31:24>(v5726)
  t402 = extract<23:16>(v5726)
  t403 = extract<15:8>(v5726)
  t404 = extract<63:56>(v5761)
  t405 = extract<55:48>(v5761)
  t406 = extract<47:40>(v5761)
  t407 = extract<39:32>(v5761)
  t408 = extract<31:24>(v5761)
  t409 = extract<23:16>(v5761)
  t410 = extract<15:8>(v5761)
  t411 = extract<63:56>(v5796)
  t412 = extract<55:48>(v5796)
  t413 = extract<47:40>(v5796)
  t414 = extract<39:32>(v5796)
  t415 = extract<31:24>(v5796)
  t416 = extract<23:16>(v5796)
  t417 = extract<15:8>(v5796)
  t418 = extract<63:56>(v5886)
  t419 = extract<55:48>(v5886)
  t420 = extract<47:40>(v5886)
  t421 = extract<39:32>(v5886)
  t422 = extract<31:24>(v5886)
  t423 = extract<23:16>(v5886)
  t424 = extract<15:8>(v5886)
  t425 = extract<63:56>(v5988)
  t426 = extract<55:48>(v5988)
  t427 = extract<47:40>(v5988)
  t428 = extract<39:32>(v5988)
  t429 = extract<31:24>(v5988)
  t430 = extract<23:16>(v5988)
  t431 = extract<15:8>(v5988)
  t432 = extract<63:56>(v6023)
  t433 = extract<55:48>(v6023)
  t434 = extract<47:40>(v6023)
  t435 = extract<39:32>(v6023)
  t436 = extract<31:24>(v6023)
  t437 = extract<23:16>(v6023)
  t438 = extract<15:8>(v6023)
  t439 = extract<63:56>(v6066)
  t440 = extract<55:48>(v6066)
  t441 = extract<47:40>(v6066)
  t442 = extract<39:32>(v6066)
  t443 = extract<31:24>(v6066)
  t444 = extract<23:16>(v6066)
  t445 = extract<15:8>(v6066)
  t446 = extract<31:0>(v6093)
  t447 = (v6095 & 0xad0575)
  t448 = (v6098 + v6098)
  t449 = extract<31:0>((v6093 + v6091))
  t450 = (v6115 & 0x1ffffff)
  t451 = -(v6106)
  t452 = extract<31:0>((v6093 + v6129))
  t453 = (v6137 + 0xad0575)
  t454 = (v6140 & 0x1ffffff)
  t455 = (extract<31:0>(v6168) & 0x2bd1a2)
  t456 = (v6120 - 0xad0575)
  t457 = (v6149 - v6120)
  t458 = (extract<31:0>(v6159) + extract<31:0>(v6198))
  t459 = extract<31:0>((v6218 + v6226))
  t460 = (v6228 & 0x1ffffff)
  t461 = (v6228 - v6175)
  t462 = (v6241 - extract<31:0>(v6215))
  t463 = (0x1ffffff & v6250)
  t464 = (extract<31:0>(v6290) & 0x3747)
  t465 = (v6217 & 0x1ffffff)
  t466 = (extract<31:0>(v6319) & extract<31:0>(v6198))
  t467 = (v6233 - 0x115e8d1)
  t468 = (extract<31:0>(v6346) | v6321)
  t469 = (v6259 - v6233)
  t470 = extract<63:56>(v6373)
  t471 = extract<55:48>(v6373)
  t472 = extract<47:40>(v6373)
  t473 = extract<39:32>(v6373)
  t474 = extract<31:24>(v6373)
  t475 = extract<23:16>(v6373)
  t476 = extract<15:8>(v6373)
  t477 = extract<63:56>(v5565)
  t478 = extract<55:48>(v5565)
  t479 = extract<47:40>(v5565)
  t480 = extract<39:32>(v5565)
  t481 = extract<31:24>(v5565)
  t482 = extract<23:16>(v5565)
  t483 = extract<15:8>(v5565)
  t484 = extract<63:56>(v6397)
  t485 = extract<55:48>(v6397)
  t486 = extract<47:40>(v6397)
  t487 = extract<39:32>(v6397)
  t488 = extract<31:24>(v6397)
  t489 = extract<23:16>(v6397)
  t490 = extract<15:8>(v6397)
  t491 = extract<63:56>(v6410)
  t492 = extract<55:48>(v6410)
  t493 = extract<47:40>(v6410)
  t494 = extract<39:32>(v6410)
  t495 = extract<31:24>(v6410)
  t496 = extract<23:16>(v6410)
  t497 = extract<15:8>(v6410)
  t498 = extract<63:56>(v6423)
  t499 = extract<55:48>(v6423)
  t500 = extract<47:40>(v6423)
  t501 = extract<39:32>(v6423)
  t502 = extract<31:24>(v6423)
  t503 = extract<23:16>(v6423)
  t504 = extract<15:8>(v6423)
  t505 = extract<63:56>(v6436)
  t506 = extract<55:48>(v6436)
  t507 = extract<47:40>(v6436)
  t508 = extract<39:32>(v6436)
  t509 = extract<31:24>(v6436)
  t510 = extract<23:16>(v6436)
  t511 = extract<15:8>(v6436)
  t512 = extract<63:56>(v5941)
  t513 = extract<55:48>(v5941)
  t514 = extract<47:40>(v5941)
  t515 = extract<39:32>(v5941)
  t516 = extract<31:24>(v5941)
  t517 = extract<23:16>(v5941)
  t518 = extract<15:8>(v5941)
  t519 = extract<63:56>(v6460)
  t520 = extract<55:48>(v6460)
  t521 = extract<47:40>(v6460)
  t522 = extract<39:32>(v6460)
  t523 = extract<31:24>(v6460)
  t524 = extract<23:16>(v6460)
  t525 = extract<15:8>(v6460)
  t526 = extract<63:56>(v6473)
  t527 = extract<55:48>(v6473)
  t528 = extract<47:40>(v6473)
  t529 = extract<39:32>(v6473)
  t530 = extract<31:24>(v6473)
  t531 = extract<23:16>(v6473)
  t532 = extract<15:8>(v6473)
  t533 = extract<63:56>(v6056)
  t534 = extract<55:48>(v6056)
  t535 = extract<47:40>(v6056)
  t536 = extract<39:32>(v6056)
  t537 = extract<31:24>(v6056)
  t538 = extract<23:16>(v6056)
  t539 = extract<15:8>(v6056)
  t540 = (v6175 | extract<31:0>(v6215))
  t541 = (extract<31:0>(v6516) & extract<31:0>(v6215))
  t542 = (v6518 | extract<31:0>(v6499))
  t543 = (v6526 + v6297)
  t544 = (v6348 + extract<31:0>(v6283))
  t545 = (v6543 - v6534)
  t546 = (v6552 + 0x3ba3)
  t547 = extract<63:56>(v6652)
  t548 = extract<55:48>(v6652)
  t549 = extract<47:40>(v6652)
  t550 = extract<39:32>(v6652)
  t551 = extract<31:24>(v6652)
  t552 = extract<23:16>(v6652)
  t553 = extract<15:8>(v6652)
  t554 = extract<63:56>(v6749)
  t555 = extract<55:48>(v6749)
  t556 = extract<47:40>(v6749)
  t557 = extract<39:32>(v6749)
  t558 = extract<31:24>(v6749)
  t559 = extract<23:16>(v6749)
  t560 = extract<15:8>(v6749)
  t561 = extract<63:56>(v6950)
  t562 = extract<55:48>(v6950)
  t563 = extract<47:40>(v6950)
  t564 = extract<39:32>(v6950)
  t565 = extract<31:24>(v6950)
  t566 = extract<23:16>(v6950)
  t567 = extract<15:8>(v6950)
  t568 = extract<63:56>(v6958)
  t569 = extract<55:48>(v6958)
  t570 = extract<47:40>(v6958)
  t571 = extract<39:32>(v6958)
  t572 = extract<31:24>(v6958)
  t573 = extract<23:16>(v6958)
  t574 = extract<15:8>(v6958)
  t575 = extract<63:56>(v6990)
  t576 = extract<55:48>(v6990)
  t577 = extract<47:40>(v6990)
  t578 = extract<39:32>(v6990)
  t579 = extract<31:24>(v6990)
  t580 = extract<23:16>(v6990)
  t581 = extract<15:8>(v6990)
  t582 = extract<63:56>(v6988)
  t583 = extract<55:48>(v6988)
  t584 = extract<47:40>(v6988)
  t585 = extract<39:32>(v6988)
  t586 = extract<31:24>(v6988)
  t587 = extract<23:16>(v6988)
  t588 = extract<15:8>(v6988)
  t589 = extract<7:0>(v7136)
  t590 = (0x2 * extract<7:0>(v7136))
  t591 = (0x3 * extract<7:0>(v7136))
  t592 = (0x4 * extract<7:0>(v7136))
  t593 = (0x5 * extract<7:0>(v7136))
  t594 = (0x6 * extract<7:0>(v7136))
  t595 = (0x7 * extract<7:0>(v7136))
  t596 = (0x8 * extract<7:0>(v7136))
  t597 = (0x9 * extract<7:0>(v7136))
  t598 = (0xa * extract<7:0>(v7136))
  t599 = (0xb * extract<7:0>(v7136))
  t600 = (0xc * extract<7:0>(v7136))
  t601 = (0xd * extract<7:0>(v7136))
  t602 = (0xe * extract<7:0>(v7136))
  t603 = (0xf * extract<7:0>(v7136))
  t604 = (0x10 * extract<7:0>(v7136))
  t605 = (0x11 * extract<7:0>(v7136))
  t606 = (0x12 * extract<7:0>(v7136))
  t607 = (0x13 * extract<7:0>(v7136))
  t608 = (0x14 * extract<7:0>(v7136))
  t609 = (0x15 * extract<7:0>(v7136))
  t610 = (0x16 * extract<7:0>(v7136))
  t611 = (0x17 * extract<7:0>(v7136))
  t612 = (0x18 * extract<7:0>(v7136))
  t613 = (0x19 * extract<7:0>(v7136))
  t614 = (0x1a * extract<7:0>(v7136))
  t615 = (0x1b * extract<7:0>(v7136))
  t616 = (0x1c * extract<7:0>(v7136))
  t617 = (0x1d * extract<7:0>(v7136))
  t618 = (0x1e * extract<7:0>(v7136))
  t619 = (0x1f * extract<7:0>(v7136))
  t620 = (0x20 * extract<7:0>(v7136))
  t621 = (0x21 * extract<7:0>(v7136))
  t622 = (0x22 * extract<7:0>(v7136))
  t623 = (0x23 * extract<7:0>(v7136))
  t624 = (0x24 * extract<7:0>(v7136))
  t625 = (0x25 * extract<7:0>(v7136))
  t626 = (0x26 * extract<7:0>(v7136))
  t627 = (0x27 * extract<7:0>(v7136))
  t628 = (0x28 * extract<7:0>(v7136))
  t629 = (0x29 * extract<7:0>(v7136))
  t630 = (0x2a * extract<7:0>(v7136))
  t631 = (0x2b * extract<7:0>(v7136))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023fb18: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14259164a: mov rbp, rsp
    rbp = v2770;

    // 0x142591659: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142591668: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142591674: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142591683: sub r15, rcx
    r15 = t1;

    // 0x142591686: shr eax, 0x1f
    rax = t2;

    // 0x14259168d: imul r15, rax
    r15 = t3;

    // 0x1425916e5: setb bl
    rbx = t4;

    // 0x142591700: mov rdi, r14
    rdi = v2792;

    // 0x14259170a: mov rdx, rdi
    rdx = v2995;

    // 0x142591711: mov r8, rdi
    r8 = v2995;

    // 0x142591722: mov r9, r8
    r9 = v3028;

    // 0x14259172f: mov r8, r14
    r8 = v2792;

    // 0x142591739: mov rdx, r8
    rdx = v3048;

    // 0x142591740: mov r10, r8
    r10 = v3048;

    // 0x142591759: mov ecx, ebx
    rcx = t5;

    // 0x14259175b: or cl, r11b
    rcx = t6;

    // 0x142591765: sub rdx, qword ptr [rbp - 0x10]
    rdx = t7;

    // 0x142591769: sub rdx, r15
    rdx = t8;

    // 0x14259179e: mov r8, r14
    r8 = v2792;

    // 0x1425917a8: mov rdx, r8
    rdx = v3199;

    // 0x1425917af: mov r10, r8
    r10 = v3199;

    // 0x1425917f9: mov rdi, r14
    rdi = v2792;

    // 0x142591803: mov rdx, rdi
    rdx = v3321;

    // 0x14259180a: mov r8, rdi
    r8 = v3321;

    // 0x14259183d: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142591856: mov r12, r11
    r12 = v3411;

    // 0x142591859: xor r12, r8
    r12 = t9;

    // 0x14259185c: imul r12, r8
    r12 = t10;

    // 0x142591860: mov rsi, r12
    rsi = v3435;

    // 0x142591863: shr rsi, 0x3c
    rsi = t11;

    // 0x142591867: mov r9, qword ptr [rbp - 0x18]
    r9 = v2820;

    // 0x142591874: mov rdi, r12
    rdi = v3435;

    // 0x142591879: shr rdi, cl
    rdi = t12;

    // 0x14259187c: mov ecx, esi
    rcx = t13;

    // 0x14259187e: shr rdi, cl
    rdi = t14;

    // 0x142591895: mov rsi, r11
    rsi = v3411;

    // 0x142591898: xor rsi, r13
    rsi = t15;

    // 0x14259189b: imul rsi, r13
    rsi = t16;

    // 0x14259189f: mov rax, rsi
    rax = v3517;

    // 0x1425918a2: shr rax, 0x3c
    rax = t17;

    // 0x1425918a6: mov r10, rsi
    r10 = v3517;

    // 0x1425918ab: shr r10, cl
    r10 = t18;

    // 0x1425918ae: mov ecx, eax
    rcx = t19;

    // 0x1425918b0: shr r10, cl
    r10 = t20;

    // 0x1425918b3: xor rdi, r12
    rdi = t21;

    // 0x1425918b6: imul rdi, r8
    rdi = t22;

    // 0x1425918ba: xor r10, rsi
    r10 = t23;

    // 0x1425918bd: imul r10, r13
    r10 = t24;

    // 0x1425918c1: xor r10, rdi
    r10 = t25;

    // 0x1425918ce: mov r8, r11
    r8 = v3411;

    // 0x1425918d1: xor r8, rax
    r8 = t26;

    // 0x1425918d4: imul r8, rax
    r8 = t27;

    // 0x1425918d8: mov rsi, r8
    rsi = v3591;

    // 0x1425918db: shr rsi, 0x3c
    rsi = t28;

    // 0x1425918df: mov r12, r8
    r12 = v3591;

    // 0x1425918e4: shr r12, cl
    r12 = t29;

    // 0x1425918e7: mov ecx, esi
    rcx = t30;

    // 0x1425918e9: shr r12, cl
    r12 = t31;

    // 0x1425918f6: xor rcx, r10
    rcx = t32;

    // 0x1425918f9: xor r12, r8
    r12 = t33;

    // 0x1425918fc: imul r12, rax
    r12 = t34;

    // 0x142591900: xor r12, rdi
    r12 = t35;

    // 0x14259190d: xor r8, r12
    r8 = t36;

    // 0x142591910: or r8, rcx
    r8 = t37;

    // 0x14259191d: mov r10, r11
    r10 = v3411;

    // 0x142591920: xor r10, rax
    r10 = t38;

    // 0x142591923: imul r10, rax
    r10 = t39;

    // 0x142591927: mov rsi, r10
    rsi = v3679;

    // 0x14259192a: shr rsi, 0x3c
    rsi = t40;

    // 0x14259192e: mov r12, r10
    r12 = v3679;

    // 0x142591933: shr r12, cl
    r12 = t41;

    // 0x142591936: mov ecx, esi
    rcx = t42;

    // 0x142591938: shr r12, cl
    r12 = t43;

    // 0x14259193b: xor r12, r10
    r12 = t44;

    // 0x14259193e: imul r12, rax
    r12 = t45;

    // 0x142591942: xor r12, rdi
    r12 = t46;

    // 0x14259194f: xor rax, r12
    rax = t47;

    // 0x142591955: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2927;

    // 0x142591961: and cl, byte ptr [rbp - 0x58]
    rcx = t48;

    // 0x142591966: or rax, r8
    rax = t49;

    // 0x142591969: setne dl
    rdx = t50;

    // 0x14259196c: movzx r15d, cl
    r15 = t51;

    // 0x142591970: and r15d, edx
    r15 = t52;

    // 0x142591981: mov r10, r14
    r10 = v2792;

    // 0x142591984: mov r8, r14
    r8 = v2792;

    // 0x14259198e: mov rsi, r8
    rsi = v3823;

    // 0x14259199e: mov r14, r8
    r14 = v3823;

    // 0x1425919bc: mov r8, r10
    r8 = v3812;

    // 0x1425919bf: mov rdi, r10
    rdi = v3812;

    // 0x1425919c9: mov rsi, r8
    rsi = v3897;

    // 0x1425919d0: mov r10, r8
    r10 = v3897;

    // 0x1425919fe: mov r10, rdi
    r10 = v3888;

    // 0x142591a0c: mov rsi, r10
    rsi = v3979;

    // 0x142591a13: mov r12, r10
    r12 = v3979;

    // 0x142591a3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2897;

    // 0x142591a5c: mov rsi, rdi
    rsi = v4072;

    // 0x142591a63: mov r12, rdi
    r12 = v4072;

    // 0x142591a8a: mov rax, qword ptr [rbp - 0x10]
    rax = v2807;

    // 0x142591a8e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2851;

    // 0x142591a92: lea rcx, [rcx + rax]
    rcx = t53;

    // 0x142591aa5: mov rdi, rsi
    rdi = v4152;

    // 0x142591ac0: and rsi, r11
    rsi = t54;

    // 0x142591ac3: add rsi, rsi
    rsi = t55;

    // 0x142591ad0: add rax, r11
    rax = t56;

    // 0x142591ad3: mov r8, rax
    r8 = v4202;

    // 0x142591ad6: sub rax, rsi
    rax = t57;

    // 0x142591ae3: mov rsi, r11
    rsi = v3411;

    // 0x142591ae6: and rsi, rdx
    rsi = t58;

    // 0x142591ae9: and r8, rdx
    r8 = t59;

    // 0x142591aec: mov r10, r11
    r10 = v3411;

    // 0x142591aef: shr r10, 0x23
    r10 = t60;

    // 0x142591af3: shr r11, 0x22
    r11 = t61;

    // 0x142591af7: and r11d, 0x117dcfdf
    r11 = t62;

    // 0x142591b01: adc r10d, 0
    r10 = t63;

    // 0x142591b05: and rax, rdx
    rax = t64;

    // 0x142591b0b: sbb r10d, r11d
    r10 = t65;

    // 0x142591b19: or r11, qword ptr [rbp - 0x70]
    r11 = v3744;

    // 0x142591b21: or r11, qword ptr [rbp - 0x30]
    r11 = v4323;

    // 0x142591b29: or r11, rdi
    r11 = v4337;

    // 0x142591b2c: or r11, r15
    r11 = t66;

    // 0x142591b39: imul rsi, r11
    rsi = t67;

    // 0x142591b47: add r8, rsi
    r8 = t68;

    // 0x142591b4a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x142591b51: imul r8, qword ptr [rdx + 0x100]
    r8 = t69;

    // 0x142591b60: mov r8, qword ptr [rdx]
    r8 = v2710;

    // 0x142591b67: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x142591b6f: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x142591b7a: mov r13, qword ptr [rdx + 0xa8]
    r13 = v2315;

    // 0x142591b81: mov r9, qword ptr [rdx + 0xc0]
    r9 = v2390;

    // 0x142591b88: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x142591b93: mov rsi, qword ptr [rdx + 0xf0]
    rsi = v2406;

    // 0x142591ba1: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x142591bac: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x142591bb7: mov rbx, qword ptr [rdx + 8]
    rbx = v2048;

    // 0x142591bbb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3137;

    // 0x142591bd4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2820;

    // 0x142591bf6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2833;

    // 0x142591bfa: imul r8, rdx
    r8 = t70;

    // 0x142591c0b: sub rsi, r8
    rsi = t71;

    // 0x142591c11: add rcx, r8
    rcx = t72;

    // 0x142591c14: mov r8, qword ptr [rbp - 0x28]
    r8 = v3124;

    // 0x142591c1c: add rcx, rsi
    rcx = v4576;

    // 0x142591c51: imul r15, rdx
    r15 = t73;

    // 0x142591c55: sub rsi, r15
    rsi = t74;

    // 0x142591c66: add rcx, r15
    rcx = t75;

    // 0x142591c69: add rcx, rsi
    rcx = v4683;

    // 0x142591cb0: imul r8, rdx
    r8 = t76;

    // 0x142591cc1: mov rdx, rdi
    rdx = v4505;

    // 0x142591cd4: add r15, r8
    r15 = t77;

    // 0x142591cd7: mov r12, qword ptr [rbp - 0x48]
    r12 = v2927;

    // 0x142591cdb: imul r15, r12
    r15 = v4803;

    // 0x142591cef: sub rsi, r15
    rsi = t78;

    // 0x142591cfc: add r8, rsi
    r8 = t79;

    // 0x142591d02: add rcx, r15
    rcx = t80;

    // 0x142591d05: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2897;

    // 0x142591d0d: add rcx, r8
    rcx = v4860;

    // 0x142591d3a: imul r15, r12
    r15 = v4910;

    // 0x142591d75: add r8, r12
    r8 = v4979;

    // 0x142591d86: add r10d, 0x8bee7ef
    r10 = t81;

    // 0x142591d97: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3888;

    // 0x142591d9b: mov r15, rdx
    r15 = v5019;

    // 0x142591da5: mov rsi, r15
    rsi = v5030;

    // 0x142591dac: mov rdi, r15
    rdi = v5030;

    // 0x142591daf: mov cl, byte ptr [rbp - 2]
    rcx = t82;

    // 0x142591dba: shl r10, 0x23
    r10 = t83;

    // 0x142591dbe: or r10, rax
    r10 = t84;

    // 0x142591ddd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3488;

    // 0x142591df2: sub r9, rax
    r9 = v5122;

    // 0x142591df5: mov r13, qword ptr [rbp - 0x70]
    r13 = v3744;

    // 0x142591df9: imul r9, r13
    r9 = v5124;

    // 0x142591dfd: add r9, rax
    r9 = v5134;

    // 0x142591e0a: mov r8, rdx
    r8 = v5019;

    // 0x142591e14: mov rax, r8
    rax = v5157;

    // 0x142591e1b: mov rdx, r8
    rdx = v5157;

    // 0x142591e36: imul rax, qword ptr [rbp - 0x80]
    rax = t85;

    // 0x142591e48: sub rdi, rax
    rdi = t86;

    // 0x142591e59: mov r14, qword ptr [rbp - 0x90]
    r14 = v4303;

    // 0x142591e64: mov rcx, rdx
    rcx = v5233;

    // 0x142591e6a: sub rcx, rax
    rcx = t87;

    // 0x142591e6d: sub rcx, rdi
    rcx = v5267;

    // 0x142591e7a: add rdx, rcx
    rdx = t88;

    // 0x142591e81: add r9, rax
    r9 = t89;

    // 0x142591e84: add r9, rdi
    r9 = v5301;

    // 0x142591e91: add rax, r9
    rax = t90;

    // 0x142591e94: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4152;

    // 0x142591e9f: add rax, rdx
    rax = v5319;

    // 0x142591ea6: mov rax, r15
    rax = v5116;

    // 0x142591ec9: sub r9, r10
    r9 = t91;

    // 0x142591ecc: add r12, r10
    r12 = v5070;

    // 0x142591ecf: add rbx, r9
    rbx = t92;

    // 0x142591ed2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2820;

    // 0x142591ede: mov rax, qword ptr [rbp - 0x50]
    rax = v4600;

    // 0x142591ee5: add rax, r9
    rax = v5370;

    // 0x142591ef0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4460;

    // 0x142591ef4: mov r8, rdx
    r8 = v5447;

    // 0x142591ef7: shr r8, cl
    r8 = t93;

    // 0x142591efe: imul rax, r13
    rax = v5422;

    // 0x142591f02: sub rbx, rax
    rbx = t94;

    // 0x142591f05: add r9, r8
    r9 = t95;

    // 0x142591f08: sub r9, rax
    r9 = t96;

    // 0x142591f0b: add r12, rax
    r12 = t97;

    // 0x142591f0e: mov rax, rbx
    rax = v5473;

    // 0x142591f11: mov r8, qword ptr [rbp - 0x80]
    r8 = v3792;

    // 0x142591f15: imul rax, r8
    rax = t98;

    // 0x142591f19: sub r9, rax
    r9 = t99;

    // 0x142591f1c: sub rbx, rax
    rbx = t100;

    // 0x142591f1f: add r12, rax
    r12 = t101;

    // 0x142591f26: mov r13, r14
    r13 = v5251;

    // 0x142591f29: sub rbx, r9
    rbx = v5521;

    // 0x142591f2c: add r12, r9
    r12 = v5529;

    // 0x142591f33: mov r9, rsi
    r9 = v5327;

    // 0x142591f36: add r12, rbx
    r12 = v5551;

    // 0x142591f45: mov ecx, edx
    rcx = t102;

    // 0x142591f47: and ecx, eax
    rcx = t103;

    // 0x142591f56: mov r15, qword ptr [rbp - 0x20]
    r15 = v4404;

    // 0x142591f5a: mov rax, qword ptr [rbp - 0xc0]
    rax = v4417;

    // 0x142591f61: sub r15, rax
    r15 = t104;

    // 0x142591f68: mov dl, byte ptr [rbp - 3]
    rdx = t105;

    // 0x142591f6b: or dl, dil
    rdx = t106;

    // 0x142591f74: mov r14, r8
    r14 = v5507;

    // 0x142591f77: or rsi, r8
    rsi = v5507;

    // 0x142591f7a: mov rdx, r13
    rdx = v5541;

    // 0x142591f7d: or rdx, r9
    rdx = v5563;

    // 0x142591f80: or rdx, rsi
    rdx = v5649;

    // 0x142591f83: imul rsi, r15
    rsi = t107;

    // 0x142591f87: sub rcx, rax
    rcx = t108;

    // 0x142591f8a: lea r8, [rsi + rax]
    r8 = t109;

    // 0x142591f8e: sub rcx, rsi
    rcx = t110;

    // 0x142591f91: sub r15, rsi
    r15 = t111;

    // 0x142591f98: add r8, rcx
    r8 = v5684;

    // 0x142591f9b: sub r15, rcx
    r15 = v5694;

    // 0x142591fa2: add r15, r8
    r15 = v5706;

    // 0x142591fa9: mov rax, qword ptr [rbp - 0x68]
    rax = v3888;

    // 0x142591fad: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4490;

    // 0x142591fb4: sub rax, rsi
    rax = v5745;

    // 0x142591fb7: imul rax, rdx
    rax = t112;

    // 0x142591fbb: add rax, rsi
    rax = v5757;

    // 0x142591fcc: imul rcx, r11
    rcx = t113;

    // 0x142591fda: add rax, rcx
    rax = t114;

    // 0x142591fdd: imul rax, qword ptr [rbp - 0xb8]
    rax = t115;

    // 0x142591fe9: mov rax, qword ptr [rbp - 0x50]
    rax = v4600;

    // 0x142591fed: mov rcx, rax
    rcx = v5811;

    // 0x142592012: or rax, rcx
    rax = v5858;

    // 0x142592015: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4434;

    // 0x142592019: sub rcx, rax
    rcx = v5872;

    // 0x14259201c: imul rcx, rdx
    rcx = t116;

    // 0x142592020: add rcx, rax
    rcx = v5882;

    // 0x142592027: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4447;

    // 0x14259202e: mov rcx, r8
    rcx = v5905;

    // 0x142592041: imul rsi, rdx
    rsi = t117;

    // 0x142592052: add r13, rsi
    r13 = t118;

    // 0x14259205c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2794;

    // 0x142592063: sub rdx, rcx
    rdx = v5958;

    // 0x14259206d: or rax, r9
    rax = v5970;

    // 0x142592070: imul rdx, rax
    rdx = v5960;

    // 0x142592074: add rdx, rcx
    rdx = v5984;

    // 0x14259207e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4701;

    // 0x142592082: mov r11, qword ptr [rbp - 0x40]
    r11 = v4460;

    // 0x142592086: sub rcx, r11
    rcx = t119;

    // 0x142592089: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6011;

    // 0x14259208e: add rcx, r11
    rcx = t120;

    // 0x142592095: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5451;

    // 0x142592099: sub r11, rdx
    r11 = t121;

    // 0x14259209c: imul r11, rax
    r11 = v6044;

    // 0x1425920a0: add r11, rdx
    r11 = t122;

    // 0x1425920a3: mov rax, qword ptr [rbp - 0x10]
    rax = v4473;

    // 0x1425920a7: sub rax, rcx
    rax = t123;

    // 0x1425920ae: mov r15, r14
    r15 = v5647;

    // 0x1425920b1: imul r15, rax
    r15 = t124;

    // 0x1425920ba: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3411;

    // 0x1425920c1: mov eax, r8d
    rax = t125;

    // 0x1425920c4: and eax, ecx
    rax = t126;

    // 0x1425920c6: add eax, eax
    rax = t127;

    // 0x1425920c8: lea edi, [r8 + rcx]
    rdi = t128;

    // 0x1425920d2: and edi, r14d
    rdi = t129;

    // 0x1425920d5: neg eax
    rax = t130;

    // 0x1425920d7: lea r10d, [r8 + rax]
    r10 = t131;

    // 0x1425920db: add r10d, 0xad0575
    r10 = t132;

    // 0x1425920e2: and r10d, r14d
    r10 = t133;

    // 0x1425920e5: mov rax, r8
    rax = v6093;

    // 0x1425920e8: shr rax, 0x19
    rax = t134;

    // 0x1425920ec: mov rbx, r8
    rbx = v6093;

    // 0x1425920ef: shr rbx, 0x18
    rbx = t135;

    // 0x1425920f3: and ebx, 0x2bd1a2
    rbx = t136;

    // 0x1425920fd: setb sil
    rsi = t137;

    // 0x142592107: seta r9b
    r9 = t138;

    // 0x14259210b: add eax, esi
    rax = t139;

    // 0x142592112: lea edi, [rax + rcx]
    rdi = t140;

    // 0x142592115: mov edx, edi
    rdx = t140;

    // 0x142592117: and edx, r14d
    rdx = t141;

    // 0x14259211a: sub edi, ebx
    rdi = t142;

    // 0x14259211c: sub edi, r9d
    rdi = t143;

    // 0x14259211f: and r14d, edi
    r14 = t144;

    // 0x142592122: shl rdi, 0x19
    rdi = t145;

    // 0x142592126: or r10, rdi
    r10 = t146;

    // 0x142592129: mov rdi, r8
    rdi = v6093;

    // 0x14259212c: shr rdi, 0x32
    rdi = t147;

    // 0x142592130: shr r8, 0x31
    r8 = t148;

    // 0x142592134: and r8d, 0x3747
    r8 = t149;

    // 0x142592142: sete cl
    rcx = t150;

    // 0x142592145: and ecx, esi
    rcx = t151;

    // 0x142592150: setb al
    rax = t152;

    // 0x142592153: or eax, ecx
    rax = t153;

    // 0x14259215a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x142592161: mov r14, qword ptr [rbp - 0x38]
    r14 = v5333;

    // 0x14259216c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5726;

    // 0x142592174: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5761;

    // 0x14259217c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5796;

    // 0x142592187: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5886;

    // 0x142592199: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4376;

    // 0x1425921a7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5988;

    // 0x1425921bc: mov r12, rdx
    r12 = v6371;

    // 0x1425921bf: seta cl
    rcx = t154;

    // 0x1425921c4: or ebx, r9d
    rbx = t155;

    // 0x1425921c7: sete dl
    rdx = t156;

    // 0x1425921ca: and edx, r9d
    rdx = t157;

    // 0x1425921cd: or edx, ecx
    rdx = t158;

    // 0x1425921cf: add edx, r8d
    rdx = t159;

    // 0x1425921d2: add eax, edi
    rax = t160;

    // 0x1425921d4: sub eax, edx
    rax = t161;

    // 0x1425921e0: and rcx, r10
    rcx = t162;

    // 0x1425921e3: add eax, 0x3ba3
    rax = t163;

    // 0x1425921e8: shl rax, 0x32
    rax = t164;

    // 0x1425921ec: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6023;

    // 0x1425921f0: sub rcx, rdx
    rcx = t165;

    // 0x1425921f3: add rcx, rax
    rcx = t166;

    // 0x1425921f6: lea rax, [rdx + r15]
    rax = t167;

    // 0x1425921fa: sub rcx, r15
    rcx = t168;

    // 0x1425921fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6066;

    // 0x142592201: sub rdx, r15
    rdx = t169;

    // 0x142592204: mov r10, qword ptr [rbp - 0x90]
    r10 = v4303;

    // 0x14259220f: add rax, rcx
    rax = v6604;

    // 0x142592212: sub rdx, rcx
    rdx = v6616;

    // 0x142592215: mov r9, qword ptr [rbp - 0x98]
    r9 = v4152;

    // 0x142592220: add rdx, rax
    rdx = v6630;

    // 0x142592235: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5088;

    // 0x14259223c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3792;

    // 0x142592240: imul rax, r8
    rax = t170;

    // 0x142592244: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5233;

    // 0x14259224b: sub rcx, rax
    rcx = t171;

    // 0x14259224e: mov rsi, rcx
    rsi = v6699;

    // 0x14259225b: add rcx, rsi
    rcx = t172;

    // 0x142592266: add rdx, rax
    rdx = t173;

    // 0x142592273: add rax, rdx
    rax = t174;

    // 0x142592276: add rax, rcx
    rax = v6741;

    // 0x14259228b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3488;

    // 0x1425922ae: add rdx, rcx
    rdx = v6782;

    // 0x1425922b1: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6784;

    // 0x1425922c7: imul rdi, r8
    rdi = t175;

    // 0x1425922cb: sub rcx, rdi
    rcx = t176;

    // 0x1425922d8: add r8, rcx
    r8 = t177;

    // 0x1425922df: sub rcx, r8
    rcx = v6812;

    // 0x1425922e2: add rcx, rsi
    rcx = t178;

    // 0x1425922e9: add rax, qword ptr [rbp - 0xe0]
    rax = v4432;

    // 0x1425922f3: add rax, rdi
    rax = t179;

    // 0x1425922f6: add rax, r8
    rax = v6870;

    // 0x1425922f9: add rax, rcx
    rax = v6878;

    // 0x1425922fc: add rax, r14
    rax = t180;

    // 0x142592309: add rcx, rax
    rcx = t181;

    // 0x142592313: pop rbp
    rbp = v2057;

    // 0x1403c296c: mov rsp, r12
    rsp = v6497;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5565;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6397;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6410;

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
    r9 = v6436;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5941;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6460;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6473;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6056;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6652;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6944;

    // 0x14014ff7b: mov rax, rcx
    rax = v6938;

    // 0x14014ff88: mov r10, rsi
    r10 = v7072;

    // 0x14014ff8b: imul r10, r8
    r10 = t182;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7080;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t183;

    // 0x14014ff96: mov rcx, r10
    rcx = v7080;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t184;

    // 0x14014ff9d: shr rbx, cl
    rbx = t185;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6994;

    // 0x14014ffa3: xor rbx, r10
    rbx = t186;

    // 0x14014ffa6: imul rbx, r8
    rbx = t187;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t188;

    // 0x14014ffad: shl rax, 0x30
    rax = t189;

    // 0x14014ffb1: or rax, r9
    rax = t190;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t191;

    // 0x14014ffc9: neg rcx
    rcx = t192;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t193;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t194;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t195;

    // 0x14014fff8: imul rdx, rbx
    rdx = t196;

    // 0x140150003: sub r9, rdx
    r9 = t197;

    // 0x140150006: mov rdx, rax
    rdx = v7136;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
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
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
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

    // 0x1404069f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023fb29: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023fb3a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142591649: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142591661: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t282;
    *(uint8_t*)0x7fff001fedae = t283;
    *(uint8_t*)0x7fff001fedad = t284;
    *(uint8_t*)0x7fff001fedac = t285;
    *(uint8_t*)0x7fff001fedab = t286;
    *(uint8_t*)0x7fff001fedaa = t287;
    *(uint8_t*)0x7fff001feda9 = t288;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x142591670: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x142591686: shr eax, 0x1f
    *(bytes<0>*)<sym> = t296;

    // 0x142591689: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t297;
    *(uint8_t*)0x7fff001fedde = t298;
    *(uint8_t*)0x7fff001feddd = t299;
    *(uint8_t*)0x7fff001feddc = t300;
    *(uint8_t*)0x7fff001feddb = t301;
    *(uint8_t*)0x7fff001fedda = t302;
    *(uint8_t*)0x7fff001fedd9 = t303;
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x142591691: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t304;
    *(uint8_t*)0x7fff001fedf6 = t305;
    *(uint8_t*)0x7fff001fedf5 = t306;
    *(uint8_t*)0x7fff001fedf4 = t307;
    *(uint8_t*)0x7fff001fedf3 = t308;
    *(uint8_t*)0x7fff001fedf2 = t309;
    *(uint8_t*)0x7fff001fedf1 = t310;
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x14259169f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcb2e9d75eaf62edd;

    // 0x1425916a2: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1425916b3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcb2e9d75eaf62ede;

    // 0x1425916ba: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x1425916ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x18812ac0962bcbf2;

    // 0x1425916d0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2927;

    // 0x1425916de: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x18812ac0962bcbf1;

    // 0x1425916e1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x1425916e8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142591759: mov ecx, ebx
    *(bytes<0>*)<sym> = t311;

    // 0x14259176f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3124;

    // 0x142591777: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3137;

    // 0x142591790: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3175;

    // 0x1425917b2: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x68;

    // 0x1425917cb: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3081;

    // 0x1425917e1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3281;

    // 0x142591830: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb0a9dcc001e58afd;

    // 0x142591836: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3396;

    // 0x14259184f: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14259187c: mov ecx, esi
    *(bytes<0>*)<sym> = t312;

    // 0x142591884: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3488;

    // 0x1425918ae: mov ecx, eax
    *(bytes<0>*)<sym> = t313;

    // 0x1425918e7: mov ecx, esi
    *(bytes<0>*)<sym> = t314;

    // 0x142591936: mov ecx, esi
    *(bytes<0>*)<sym> = t315;

    // 0x14259195b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3744;

    // 0x14259196c: movzx r15d, cl
    *(bytes<0>*)<sym> = t316;
    *(bytes<0>*)<sym> = t317;

    // 0x142591970: and r15d, edx
    *(bytes<0>*)<sym> = t318;

    // 0x142591973: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t319;
    *(uint8_t*)0x7fff001fedb6 = t320;
    *(uint8_t*)0x7fff001fedb5 = t321;
    *(uint8_t*)0x7fff001fedb4 = t322;
    *(uint8_t*)0x7fff001fedb3 = t323;
    *(uint8_t*)0x7fff001fedb2 = t324;
    *(uint8_t*)0x7fff001fedb1 = t325;
    *(uint64_t*)0x7fff001fedb0 = v3792;

    // 0x142591a01: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3888;

    // 0x142591a18: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x9a;

    // 0x142591a87: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1c24c35203c42655;

    // 0x142591aa8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4152;

    // 0x142591ab9: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t326;
    *(uint8_t*)0x7fff001fed5e = t327;
    *(uint8_t*)0x7fff001fed5d = t328;
    *(uint8_t*)0x7fff001fed5c = t329;
    *(uint8_t*)0x7fff001fed5b = t330;
    *(uint8_t*)0x7fff001fed5a = t331;
    *(uint8_t*)0x7fff001fed59 = t332;
    *(uint64_t*)0x7fff001fed58 = v3411;

    // 0x142591af7: and r11d, 0x117dcfdf
    *(bytes<0>*)<sym> = t333;

    // 0x142591afe: cmp r8, rsi
    *(bytes<0>*)<sym> = t334;

    // 0x142591b01: adc r10d, 0
    *(bytes<0>*)<sym> = t335;

    // 0x142591b08: cmp r8, rax
    *(bytes<0>*)<sym> = t336;

    // 0x142591b0b: sbb r10d, r11d
    *(bytes<0>*)<sym> = t337;

    // 0x142591b12: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4303;

    // 0x142591b59: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t338;
    *(uint8_t*)0x7fff001fed4e = t339;
    *(uint8_t*)0x7fff001fed4d = t340;
    *(uint8_t*)0x7fff001fed4c = t341;
    *(uint8_t*)0x7fff001fed4b = t342;
    *(uint8_t*)0x7fff001fed4a = t343;
    *(uint8_t*)0x7fff001fed49 = t344;
    *(uint64_t*)0x7fff001fed48 = v4376;

    // 0x142591b63: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xdf;
    *(uint8_t*)0x7fff001fedd6 = 0x41;
    *(uint8_t*)0x7fff001fedd5 = 0x2d;
    *(uint8_t*)0x7fff001fedd4 = 0xf4;
    *(uint8_t*)0x7fff001fedd3 = 0xed;
    *(uint8_t*)0x7fff001fedd2 = 0x3;
    *(uint8_t*)0x7fff001fedd1 = 0xa2;
    *(uint64_t*)0x7fff001fedd0 = v4391;

    // 0x142591b6b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t345;
    *(uint8_t*)0x7fff001fee16 = t346;
    *(uint8_t*)0x7fff001fee15 = t347;
    *(uint8_t*)0x7fff001fee14 = t348;
    *(uint8_t*)0x7fff001fee13 = t349;
    *(uint8_t*)0x7fff001fee12 = t350;
    *(uint8_t*)0x7fff001fee11 = t351;
    *(uint64_t*)0x7fff001fee10 = v4404;

    // 0x142591b73: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t352;
    *(uint8_t*)0x7fff001fed76 = t353;
    *(uint8_t*)0x7fff001fed75 = t354;
    *(uint8_t*)0x7fff001fed74 = t355;
    *(uint8_t*)0x7fff001fed73 = t356;
    *(uint8_t*)0x7fff001fed72 = t357;
    *(uint8_t*)0x7fff001fed71 = t358;
    *(uint64_t*)0x7fff001fed70 = v4417;

    // 0x142591b8f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t359;
    *(uint8_t*)0x7fff001fee06 = t360;
    *(uint8_t*)0x7fff001fee05 = t361;
    *(uint8_t*)0x7fff001fee04 = t362;
    *(uint8_t*)0x7fff001fee03 = t363;
    *(uint8_t*)0x7fff001fee02 = t364;
    *(uint8_t*)0x7fff001fee01 = t365;
    *(uint64_t*)0x7fff001fee00 = v4434;

    // 0x142591b9a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4447;

    // 0x142591ba8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v4460;

    // 0x142591bb3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v4473;

    // 0x142591bc3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4490;

    // 0x142591c2d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4600;

    // 0x142591c5f: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v4432;

    // 0x142591c7a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4701;

    // 0x142591c8b: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v4430;

    // 0x142591d82: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4987;

    // 0x142591d86: add r10d, 0x8bee7ef
    *(bytes<0>*)<sym> = t380;

    // 0x142591dcc: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x51;
    *(uint8_t*)0x7fff001fedde = 0x53;
    *(uint8_t*)0x7fff001feddd = 0x14;
    *(uint8_t*)0x7fff001feddc = 0xdd;
    *(uint8_t*)0x7fff001feddb = 0x9b;
    *(uint8_t*)0x7fff001fedda = 0xb1;
    *(uint8_t*)0x7fff001fedd9 = 0x38;
    *(uint64_t*)0x7fff001fedd8 = v5088;

    // 0x142591e55: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xe9;
    *(uint8_t*)0x7fff001fedee = 0x74;
    *(uint8_t*)0x7fff001feded = 0x5;
    *(uint8_t*)0x7fff001fedec = 0xc3;
    *(uint8_t*)0x7fff001fedeb = 0x56;
    *(uint8_t*)0x7fff001fedea = 0x73;
    *(uint8_t*)0x7fff001fede9 = 0xe0;
    *(uint64_t*)0x7fff001fede8 = v5233;

    // 0x142591ea2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t381;
    *(uint8_t*)0x7fff001fedfe = t382;
    *(uint8_t*)0x7fff001fedfd = t383;
    *(uint8_t*)0x7fff001fedfc = t384;
    *(uint8_t*)0x7fff001fedfb = t385;
    *(uint8_t*)0x7fff001fedfa = t386;
    *(uint8_t*)0x7fff001fedf9 = t387;
    *(uint64_t*)0x7fff001fedf8 = v5333;

    // 0x142591efa: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t388;
    *(uint8_t*)0x7fff001fedbe = t389;
    *(uint8_t*)0x7fff001fedbd = t390;
    *(uint8_t*)0x7fff001fedbc = t391;
    *(uint8_t*)0x7fff001fedbb = t392;
    *(uint8_t*)0x7fff001fedba = t393;
    *(uint8_t*)0x7fff001fedb9 = t394;
    *(uint64_t*)0x7fff001fedb8 = v5451;

    // 0x142591f45: mov ecx, edx
    *(bytes<0>*)<sym> = t395;

    // 0x142591f47: and ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x142591fa5: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t397;
    *(uint8_t*)0x7fff001fee16 = t398;
    *(uint8_t*)0x7fff001fee15 = t399;
    *(uint8_t*)0x7fff001fee14 = t400;
    *(uint8_t*)0x7fff001fee13 = t401;
    *(uint8_t*)0x7fff001fee12 = t402;
    *(uint8_t*)0x7fff001fee11 = t403;
    *(uint64_t*)0x7fff001fee10 = v5726;

    // 0x142591fbe: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t404;
    *(uint8_t*)0x7fff001fedce = t405;
    *(uint8_t*)0x7fff001fedcd = t406;
    *(uint8_t*)0x7fff001fedcc = t407;
    *(uint8_t*)0x7fff001fedcb = t408;
    *(uint8_t*)0x7fff001fedca = t409;
    *(uint8_t*)0x7fff001fedc9 = t410;
    *(uint64_t*)0x7fff001fedc8 = v5761;

    // 0x142591fe5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t411;
    *(uint8_t*)0x7fff001fee1e = t412;
    *(uint8_t*)0x7fff001fee1d = t413;
    *(uint8_t*)0x7fff001fee1c = t414;
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint64_t*)0x7fff001fee18 = v5796;

    // 0x142592023: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v5886;

    // 0x142592077: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t425;
    *(uint8_t*)0x7fff001fedae = t426;
    *(uint8_t*)0x7fff001fedad = t427;
    *(uint8_t*)0x7fff001fedac = t428;
    *(uint8_t*)0x7fff001fedab = t429;
    *(uint8_t*)0x7fff001fedaa = t430;
    *(uint8_t*)0x7fff001feda9 = t431;
    *(uint64_t*)0x7fff001feda8 = v5988;

    // 0x142592091: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t432;
    *(uint8_t*)0x7fff001fee0e = t433;
    *(uint8_t*)0x7fff001fee0d = t434;
    *(uint8_t*)0x7fff001fee0c = t435;
    *(uint8_t*)0x7fff001fee0b = t436;
    *(uint8_t*)0x7fff001fee0a = t437;
    *(uint8_t*)0x7fff001fee09 = t438;
    *(uint64_t*)0x7fff001fee08 = v6023;

    // 0x1425920aa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
    *(uint64_t*)0x7fff001fee20 = v6066;

    // 0x1425920c1: mov eax, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x1425920c4: and eax, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1425920c6: add eax, eax
    *(bytes<0>*)<sym> = t448;

    // 0x1425920c8: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t449;

    // 0x1425920d2: and edi, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x1425920d5: neg eax
    *(bytes<0>*)<sym> = t451;

    // 0x1425920d7: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t452;

    // 0x1425920db: add r10d, 0xad0575
    *(bytes<0>*)<sym> = t453;

    // 0x1425920e2: and r10d, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x1425920f3: and ebx, 0x2bd1a2
    *(bytes<0>*)<sym> = t455;

    // 0x1425920fb: cmp edi, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x142592104: cmp r10d, edi
    *(bytes<0>*)<sym> = t457;

    // 0x14259210b: add eax, esi
    *(bytes<0>*)<sym> = t458;

    // 0x142592112: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t459;

    // 0x142592117: and edx, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x14259211a: sub edi, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x14259211c: sub edi, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x14259211f: and r14d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x142592134: and r8d, 0x3747
    *(bytes<0>*)<sym> = t464;

    // 0x14259213d: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t465;

    // 0x142592145: and ecx, esi
    *(bytes<0>*)<sym> = t466;

    // 0x14259214e: cmp edx, esi
    *(bytes<0>*)<sym> = t467;

    // 0x142592153: or eax, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x142592157: cmp r14d, edx
    *(bytes<0>*)<sym> = t469;

    // 0x142592165: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t470;
    *(uint8_t*)0x7fff001fee46 = t471;
    *(uint8_t*)0x7fff001fee45 = t472;
    *(uint8_t*)0x7fff001fee44 = t473;
    *(uint8_t*)0x7fff001fee43 = t474;
    *(uint8_t*)0x7fff001fee42 = t475;
    *(uint8_t*)0x7fff001fee41 = t476;
    *(uint64_t*)0x7fff001fee40 = v6373;

    // 0x142592168: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
    *(uint64_t*)0x7fff001fee48 = v5565;

    // 0x142592170: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t484;
    *(uint8_t*)0x7fff001fee76 = t485;
    *(uint8_t*)0x7fff001fee75 = t486;
    *(uint8_t*)0x7fff001fee74 = t487;
    *(uint8_t*)0x7fff001fee73 = t488;
    *(uint8_t*)0x7fff001fee72 = t489;
    *(uint8_t*)0x7fff001fee71 = t490;
    *(uint64_t*)0x7fff001fee70 = v6397;

    // 0x142592178: mov qword ptr [rdx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t491;
    *(uint8_t*)0x7fff001fee8e = t492;
    *(uint8_t*)0x7fff001fee8d = t493;
    *(uint8_t*)0x7fff001fee8c = t494;
    *(uint8_t*)0x7fff001fee8b = t495;
    *(uint8_t*)0x7fff001fee8a = t496;
    *(uint8_t*)0x7fff001fee89 = t497;
    *(uint64_t*)0x7fff001fee88 = v6410;

    // 0x142592180: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t498;
    *(uint8_t*)0x7fff001feeee = t499;
    *(uint8_t*)0x7fff001feeed = t500;
    *(uint8_t*)0x7fff001feeec = t501;
    *(uint8_t*)0x7fff001feeeb = t502;
    *(uint8_t*)0x7fff001feeea = t503;
    *(uint8_t*)0x7fff001feee9 = t504;
    *(uint64_t*)0x7fff001feee8 = v6423;

    // 0x14259218b: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t505;
    *(uint8_t*)0x7fff001fef2e = t506;
    *(uint8_t*)0x7fff001fef2d = t507;
    *(uint8_t*)0x7fff001fef2c = t508;
    *(uint8_t*)0x7fff001fef2b = t509;
    *(uint8_t*)0x7fff001fef2a = t510;
    *(uint8_t*)0x7fff001fef29 = t511;
    *(uint64_t*)0x7fff001fef28 = v6436;

    // 0x142592192: mov qword ptr [rdx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t512;
    *(uint8_t*)0x7fff001fef36 = t513;
    *(uint8_t*)0x7fff001fef35 = t514;
    *(uint8_t*)0x7fff001fef34 = t515;
    *(uint8_t*)0x7fff001fef33 = t516;
    *(uint8_t*)0x7fff001fef32 = t517;
    *(uint8_t*)0x7fff001fef31 = t518;
    *(uint64_t*)0x7fff001fef30 = v5941;

    // 0x1425921a0: mov qword ptr [rdx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t519;
    *(uint8_t*)0x7fff001fef46 = t520;
    *(uint8_t*)0x7fff001fef45 = t521;
    *(uint8_t*)0x7fff001fef44 = t522;
    *(uint8_t*)0x7fff001fef43 = t523;
    *(uint8_t*)0x7fff001fef42 = t524;
    *(uint8_t*)0x7fff001fef41 = t525;
    *(uint64_t*)0x7fff001fef40 = v6460;

    // 0x1425921ae: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t526;
    *(uint8_t*)0x7fff001fef66 = t527;
    *(uint8_t*)0x7fff001fef65 = t528;
    *(uint8_t*)0x7fff001fef64 = t529;
    *(uint8_t*)0x7fff001fef63 = t530;
    *(uint8_t*)0x7fff001fef62 = t531;
    *(uint8_t*)0x7fff001fef61 = t532;
    *(uint64_t*)0x7fff001fef60 = v6473;

    // 0x1425921b5: mov qword ptr [rdx + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t533;
    *(uint8_t*)0x7fff001fef96 = t534;
    *(uint8_t*)0x7fff001fef95 = t535;
    *(uint8_t*)0x7fff001fef94 = t536;
    *(uint8_t*)0x7fff001fef93 = t537;
    *(uint8_t*)0x7fff001fef92 = t538;
    *(uint8_t*)0x7fff001fef91 = t539;
    *(uint64_t*)0x7fff001fef90 = v6056;

    // 0x1425921c4: or ebx, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x1425921ca: and edx, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x1425921cd: or edx, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1425921cf: add edx, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x1425921d2: add eax, edi
    *(bytes<0>*)<sym> = t544;

    // 0x1425921d4: sub eax, edx
    *(bytes<0>*)<sym> = t545;

    // 0x1425921e3: add eax, 0x3ba3
    *(bytes<0>*)<sym> = t546;

    // 0x142592223: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v6652;

    // 0x142592279: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v6749;

    // 0x1403c296f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403c2974;

    // 0x1403c297c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403c2980;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t561;
    *(uint8_t*)0x7fff001feff6 = t562;
    *(uint8_t*)0x7fff001feff5 = t563;
    *(uint8_t*)0x7fff001feff4 = t564;
    *(uint8_t*)0x7fff001feff3 = t565;
    *(uint8_t*)0x7fff001feff2 = t566;
    *(uint8_t*)0x7fff001feff1 = t567;
    *(uint64_t*)0x7fff001feff0 = v6950;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t568;
    *(uint8_t*)0x7fff001fefee = t569;
    *(uint8_t*)0x7fff001fefed = t570;
    *(uint8_t*)0x7fff001fefec = t571;
    *(uint8_t*)0x7fff001fefeb = t572;
    *(uint8_t*)0x7fff001fefea = t573;
    *(uint8_t*)0x7fff001fefe9 = t574;
    *(uint64_t*)0x7fff001fefe8 = v6958;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t575;
    *(uint8_t*)0x7fff001fefe6 = t576;
    *(uint8_t*)0x7fff001fefe5 = t577;
    *(uint8_t*)0x7fff001fefe4 = t578;
    *(uint8_t*)0x7fff001fefe3 = t579;
    *(uint8_t*)0x7fff001fefe2 = t580;
    *(uint8_t*)0x7fff001fefe1 = t581;
    *(uint64_t*)0x7fff001fefe0 = v6990;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t582;
    *(uint8_t*)0x7fff001fefde = t583;
    *(uint8_t*)0x7fff001fefdd = t584;
    *(uint8_t*)0x7fff001fefdc = t585;
    *(uint8_t*)0x7fff001fefdb = t586;
    *(uint8_t*)0x7fff001fefda = t587;
    *(uint8_t*)0x7fff001fefd9 = t588;
    *(uint64_t*)0x7fff001fefd8 = v6988;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;
```
