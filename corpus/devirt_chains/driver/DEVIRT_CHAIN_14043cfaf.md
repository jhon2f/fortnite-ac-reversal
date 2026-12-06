# Devirtualized pseudocode — chain driver_14043cfaf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043cfaf` |
| seed | `0xe2b92332492aae52` |
| insns_emulated | `3492` |
| expected_insns | `823` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x78fdfd127c0b033c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 803 |
| raw mem_writes | 6320 |
| stmts after lifting | 2051 |
| constant-only writes before fold | 1054 |
| constant-only writes after fold  | 1054 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 568 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0xcb3104fa20940ac0
   rcx = 0xbcb60a0888b59455
   rdx = 0x78fdfd127c0aef18
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x78fdfd127c0b033e
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2807)
    t2 = zext<?>(v2832)
    t3 = (v2824 * v2833)
    t4 = concat(extract<63:8>(v2403), 0x0)
    t5 = zext<?>(v3096)
    t6 = concat(extract<63:8>(v3097), 0x1)
    t7 = (v3106 - v2807)
    t8 = (v3108 - v2851)
    t9 = (v3426 ^ v3413)
   t10 = (v3428 * v3413)
   t11 = (v3439 >> 0x3c)
   t12 = (v3467 >> 0x26)
   t13 = zext<?>(v3478)
   t14 = (v3471 >> (zext<64>(extract<7:0>(v3441)) & 0x3f))
   t15 = (v3508 ^ v3506)
   t16 = (v3510 * v3506)
   t17 = (v3521 >> 0x3c)
   t18 = (v3530 >> 0x26)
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
   t29 = (v3604 >> 0x26)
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
   t41 = (v3692 >> 0x26)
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
   t73 = (v4576 + v4586)
   t74 = (v4632 * v4536)
   t75 = (v4640 - v4648)
   t76 = (v4664 + v4648)
   t77 = (v4683 + v4660)
   t78 = (v4762 * v4536)
   t79 = (v4795 + v4770)
   t80 = (v4826 - v4813)
   t81 = (v4842 + v4834)
   t82 = (v4852 + v4813)
   t83 = (v4860 + v4870)
   t84 = zext<?>(v5008)
   t85 = concat(extract<63:8>(v4874), 0xd2)
   t86 = (v5009 << 0x23)
   t87 = (v5063 | v4279)
   t88 = (v5192 * v3792)
   t89 = (v5206 - v5200)
   t90 = (v5259 - v5200)
   t91 = (v5267 - v5253)
   t92 = (v5283 + v5275)
   t93 = (v5293 + v5200)
   t94 = (v5301 + v5253)
   t95 = (v5317 + v5309)
   t96 = -(v5070)
   t97 = (v4486 + v5370)
   t98 = (v5449 >> 0x1c)
   t99 = (v5386 - v5469)
  t100 = (v5370 + v5451)
  t101 = (v5481 - v5469)
  t102 = (v5378 + v5469)
  t103 = (v5505 * v5507)
  t104 = (v5489 - v5509)
  t105 = (v5473 - v5509)
  t106 = (v5497 + v5509)
  t107 = (v5521 - v5537)
  t108 = (v5529 + v5537)
  t109 = zext<?>(v5590)
  t110 = zext<?>(v5593)
  t111 = (v5610 - v5612)
  t112 = concat(extract<63:8>(v5447), 0x0)
  t113 = concat(extract<63:8>(v5447), 0x16)
  t114 = (v5658 | v5649)
  t115 = (v5649 * v5614)
  t116 = (v5594 - v5612)
  t117 = (v5672 + v5612)
  t118 = (v5676 - v5672)
  t119 = (v5614 - v5672)
  t120 = (v5684 + v5702)
  t121 = (v5694 - v5702)
  t122 = (v5749 * v5665)
  t123 = (v5780 * v4351)
  t124 = (v5786 + v5782)
  t125 = (v5788 * v4430)
  t126 = (v5874 * v5665)
  t127 = (v5919 * v5665)
  t128 = (v5933 + v5927)
  t129 = -(v6009)
  t130 = (v6019 + v6009)
  t131 = (v6009 - v6042)
  t132 = (v6064 - v6023)
  t133 = (v6085 * v6066)
  t134 = zext<?>(v6095)
  t135 = zext<?>(v6098)
  t136 = zext<?>(v6106)
  t137 = zext<?>(v6115)
  t138 = zext<?>(v6120)
  t139 = zext<?>(v6128)
  t140 = zext<?>(v6137)
  t141 = zext<?>(v6140)
  t142 = zext<?>(v6149)
  t143 = (v6157 >> 0x19)
  t144 = (v6166 >> 0x18)
  t145 = zext<?>(v6175)
  t146 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (((~(v6209) & ~(v6213)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6217)
  t149 = zext<?>(v6228)
  t150 = zext<?>(v6233)
  t151 = zext<?>(v6241)
  t152 = zext<?>(v6250)
  t153 = zext<?>(v6259)
  t154 = (v6251 << 0x19)
  t155 = (v6150 | v6267)
  t156 = (v6281 >> 0x32)
  t157 = (v6093 >> 0x31)
  t158 = zext<?>(v6297)
  t159 = concat(0x0, ((v6317 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6321)
  t161 = concat(0x0, ((v6340 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6348)
  t163 = concat(0x0, (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6508)
  t165 = concat(0x0, ((v6514 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6518)
  t167 = zext<?>(v6526)
  t168 = zext<?>(v6534)
  t169 = zext<?>(v6543)
  t170 = zext<?>(v6552)
  t171 = (v6561 & v6274)
  t172 = zext<?>(v6570)
  t173 = (v6571 << 0x32)
  t174 = (v6563 - v6586)
  t175 = (v6588 + v6579)
  t176 = (v6586 + v6087)
  t177 = (v6596 - v6087)
  t178 = (v6614 - v6087)
  t179 = (v6604 + v6626)
  t180 = (v6616 - v6626)
  t181 = (v6675 * v6683)
  t182 = (v6691 - v6685)
  t183 = (v6709 + v6707)
  t184 = (v6719 + v6685)
  t185 = (v6739 + v6731)
  t186 = (v6806 * v6683)
  t187 = (v6796 - v6808)
  t188 = (v6820 + v6812)
  t189 = (v6812 - v6830)
  t190 = (v6834 + v6804)
  t191 = (v6862 + v6808)
  t192 = (v6870 + v6830)
  t193 = (v6886 + v6373)
  t194 = (v6902 + v6894)
  t195 = (v7052 * v7050)
  t196 = (v7058 >> 0x20)
  t197 = (v7067 >> 0x3c)
  t198 = (v7060 >> (zext<64>(extract<7:0>(v7069)) & 0x3f))
  t199 = (v7076 ^ v7054)
  t200 = (v7083 * v7050)
  t201 = (v7090 ^ v6994)
  t202 = (v7048 << 0x1c)
  t203 = (v7101 | v6944)
  t204 = concat(extract<63:8>(v6988), 0x0)
  t205 = (v7119 * v7094)
  t206 = (v7125 ^ v6994)
  t207 = (v7127 ^ v7121)
  t208 = (v7141 * v7094)
  t209 = (v7147 - v7143)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v2794)
  t295 = extract<55:48>(v2794)
  t296 = extract<47:40>(v2794)
  t297 = extract<39:32>(v2794)
  t298 = extract<31:24>(v2794)
  t299 = extract<23:16>(v2794)
  t300 = extract<15:8>(v2794)
  t301 = extract<63:56>(v2807)
  t302 = extract<55:48>(v2807)
  t303 = extract<47:40>(v2807)
  t304 = extract<39:32>(v2807)
  t305 = extract<31:24>(v2807)
  t306 = extract<23:16>(v2807)
  t307 = extract<15:8>(v2807)
  t308 = (extract<31:0>(v2794) >> 0x1f)
  t309 = extract<63:56>(v2833)
  t310 = extract<55:48>(v2833)
  t311 = extract<47:40>(v2833)
  t312 = extract<39:32>(v2833)
  t313 = extract<31:24>(v2832)
  t314 = extract<23:16>(v2832)
  t315 = extract<15:8>(v2832)
  t316 = extract<63:56>(v2851)
  t317 = extract<55:48>(v2851)
  t318 = extract<47:40>(v2851)
  t319 = extract<39:32>(v2851)
  t320 = extract<31:24>(v2851)
  t321 = extract<23:16>(v2851)
  t322 = extract<15:8>(v2851)
  t323 = extract<31:0>(v2961)
  t324 = extract<63:56>(v3137)
  t325 = extract<55:48>(v3137)
  t326 = extract<47:40>(v3137)
  t327 = extract<39:32>(v3137)
  t328 = extract<31:24>(v3137)
  t329 = extract<23:16>(v3137)
  t330 = extract<15:8>(v3137)
  t331 = extract<31:0>(v3441)
  t332 = extract<31:0>(v3523)
  t333 = extract<31:0>(v3597)
  t334 = extract<31:0>(v3685)
  t335 = (0x1 & v2848)
  t336 = zext<?>(v3787)
  t337 = (v3788 & extract<31:0>(v3785))
  t338 = extract<63:56>(v3792)
  t339 = extract<55:48>(v3792)
  t340 = extract<47:40>(v3792)
  t341 = extract<39:32>(v3792)
  t342 = extract<31:24>(v3791)
  t343 = extract<23:16>(v3791)
  t344 = extract<15:8>(v3791)
  t345 = extract<63:56>(v3411)
  t346 = extract<55:48>(v3411)
  t347 = extract<47:40>(v3411)
  t348 = extract<39:32>(v3411)
  t349 = extract<31:24>(v3411)
  t350 = extract<23:16>(v3411)
  t351 = extract<15:8>(v3411)
  t352 = (extract<31:0>(v4247) & 0x117dcfdf)
  t353 = (v4231 - v4224)
  t354 = (extract<31:0>(v4240) + zext<?>(v4264))
  t355 = (v4231 - v4279)
  t356 = (v4270 - (v4254 + zext<?>(v4288)))
  t357 = extract<63:56>(v4376)
  t358 = extract<55:48>(v4376)
  t359 = extract<47:40>(v4376)
  t360 = extract<39:32>(v4376)
  t361 = extract<31:24>(v4376)
  t362 = extract<23:16>(v4376)
  t363 = extract<15:8>(v4376)
  t364 = extract<63:56>(v4404)
  t365 = extract<55:48>(v4404)
  t366 = extract<47:40>(v4404)
  t367 = extract<39:32>(v4404)
  t368 = extract<31:24>(v4404)
  t369 = extract<23:16>(v4404)
  t370 = extract<15:8>(v4404)
  t371 = extract<63:56>(v4417)
  t372 = extract<55:48>(v4417)
  t373 = extract<47:40>(v4417)
  t374 = extract<39:32>(v4417)
  t375 = extract<31:24>(v4417)
  t376 = extract<23:16>(v4417)
  t377 = extract<15:8>(v4417)
  t378 = extract<63:56>(v4434)
  t379 = extract<55:48>(v4434)
  t380 = extract<47:40>(v4434)
  t381 = extract<39:32>(v4434)
  t382 = extract<31:24>(v4434)
  t383 = extract<23:16>(v4434)
  t384 = extract<15:8>(v4434)
  t385 = extract<63:56>(v4460)
  t386 = extract<55:48>(v4460)
  t387 = extract<47:40>(v4460)
  t388 = extract<39:32>(v4460)
  t389 = extract<31:24>(v4460)
  t390 = extract<23:16>(v4460)
  t391 = extract<15:8>(v4460)
  t392 = extract<63:56>(v4473)
  t393 = extract<55:48>(v4473)
  t394 = extract<47:40>(v4473)
  t395 = extract<39:32>(v4473)
  t396 = extract<31:24>(v4473)
  t397 = extract<23:16>(v4473)
  t398 = extract<15:8>(v4473)
  t399 = (v4294 + 0x8bee7ef)
  t400 = extract<63:56>(v5333)
  t401 = extract<55:48>(v5333)
  t402 = extract<47:40>(v5333)
  t403 = extract<39:32>(v5333)
  t404 = extract<31:24>(v5333)
  t405 = extract<23:16>(v5333)
  t406 = extract<15:8>(v5333)
  t407 = extract<63:56>(v5451)
  t408 = extract<55:48>(v5451)
  t409 = extract<47:40>(v5451)
  t410 = extract<39:32>(v5451)
  t411 = extract<31:24>(v5451)
  t412 = extract<23:16>(v5451)
  t413 = extract<15:8>(v5451)
  t414 = extract<31:0>(v5447)
  t415 = (v5590 & 0xfffffff)
  t416 = extract<63:56>(v5726)
  t417 = extract<55:48>(v5726)
  t418 = extract<47:40>(v5726)
  t419 = extract<39:32>(v5726)
  t420 = extract<31:24>(v5726)
  t421 = extract<23:16>(v5726)
  t422 = extract<15:8>(v5726)
  t423 = extract<63:56>(v5761)
  t424 = extract<55:48>(v5761)
  t425 = extract<47:40>(v5761)
  t426 = extract<39:32>(v5761)
  t427 = extract<31:24>(v5761)
  t428 = extract<23:16>(v5761)
  t429 = extract<15:8>(v5761)
  t430 = extract<63:56>(v5796)
  t431 = extract<55:48>(v5796)
  t432 = extract<47:40>(v5796)
  t433 = extract<39:32>(v5796)
  t434 = extract<31:24>(v5796)
  t435 = extract<23:16>(v5796)
  t436 = extract<15:8>(v5796)
  t437 = extract<63:56>(v5886)
  t438 = extract<55:48>(v5886)
  t439 = extract<47:40>(v5886)
  t440 = extract<39:32>(v5886)
  t441 = extract<31:24>(v5886)
  t442 = extract<23:16>(v5886)
  t443 = extract<15:8>(v5886)
  t444 = extract<63:56>(v6023)
  t445 = extract<55:48>(v6023)
  t446 = extract<47:40>(v6023)
  t447 = extract<39:32>(v6023)
  t448 = extract<31:24>(v6023)
  t449 = extract<23:16>(v6023)
  t450 = extract<15:8>(v6023)
  t451 = extract<63:56>(v6066)
  t452 = extract<55:48>(v6066)
  t453 = extract<47:40>(v6066)
  t454 = extract<39:32>(v6066)
  t455 = extract<31:24>(v6066)
  t456 = extract<23:16>(v6066)
  t457 = extract<15:8>(v6066)
  t458 = extract<31:0>(v6093)
  t459 = (v6095 & 0xad0575)
  t460 = (v6098 + v6098)
  t461 = extract<31:0>((v6093 + v6091))
  t462 = (v6115 & 0x1ffffff)
  t463 = -(v6106)
  t464 = extract<31:0>((v6093 + v6129))
  t465 = (v6137 + 0xad0575)
  t466 = (v6140 & 0x1ffffff)
  t467 = (extract<31:0>(v6168) & 0x2bd1a2)
  t468 = (v6120 - 0xad0575)
  t469 = (v6149 - v6120)
  t470 = (extract<31:0>(v6159) + extract<31:0>(v6198))
  t471 = extract<31:0>((v6218 + v6226))
  t472 = (v6228 & 0x1ffffff)
  t473 = (v6228 - v6175)
  t474 = (v6241 - extract<31:0>(v6215))
  t475 = (0x1ffffff & v6250)
  t476 = (extract<31:0>(v6290) & 0x3747)
  t477 = (v6217 & 0x1ffffff)
  t478 = (extract<31:0>(v6319) & extract<31:0>(v6198))
  t479 = (v6233 - 0x115e8d1)
  t480 = (extract<31:0>(v6346) | v6321)
  t481 = (v6259 - v6233)
  t482 = extract<63:56>(v6373)
  t483 = extract<55:48>(v6373)
  t484 = extract<47:40>(v6373)
  t485 = extract<39:32>(v6373)
  t486 = extract<31:24>(v6373)
  t487 = extract<23:16>(v6373)
  t488 = extract<15:8>(v6373)
  t489 = extract<63:56>(v5565)
  t490 = extract<55:48>(v5565)
  t491 = extract<47:40>(v5565)
  t492 = extract<39:32>(v5565)
  t493 = extract<31:24>(v5565)
  t494 = extract<23:16>(v5565)
  t495 = extract<15:8>(v5565)
  t496 = extract<63:56>(v6397)
  t497 = extract<55:48>(v6397)
  t498 = extract<47:40>(v6397)
  t499 = extract<39:32>(v6397)
  t500 = extract<31:24>(v6397)
  t501 = extract<23:16>(v6397)
  t502 = extract<15:8>(v6397)
  t503 = extract<63:56>(v6410)
  t504 = extract<55:48>(v6410)
  t505 = extract<47:40>(v6410)
  t506 = extract<39:32>(v6410)
  t507 = extract<31:24>(v6410)
  t508 = extract<23:16>(v6410)
  t509 = extract<15:8>(v6410)
  t510 = extract<63:56>(v6423)
  t511 = extract<55:48>(v6423)
  t512 = extract<47:40>(v6423)
  t513 = extract<39:32>(v6423)
  t514 = extract<31:24>(v6423)
  t515 = extract<23:16>(v6423)
  t516 = extract<15:8>(v6423)
  t517 = extract<63:56>(v6436)
  t518 = extract<55:48>(v6436)
  t519 = extract<47:40>(v6436)
  t520 = extract<39:32>(v6436)
  t521 = extract<31:24>(v6436)
  t522 = extract<23:16>(v6436)
  t523 = extract<15:8>(v6436)
  t524 = extract<63:56>(v5941)
  t525 = extract<55:48>(v5941)
  t526 = extract<47:40>(v5941)
  t527 = extract<39:32>(v5941)
  t528 = extract<31:24>(v5941)
  t529 = extract<23:16>(v5941)
  t530 = extract<15:8>(v5941)
  t531 = extract<63:56>(v6460)
  t532 = extract<55:48>(v6460)
  t533 = extract<47:40>(v6460)
  t534 = extract<39:32>(v6460)
  t535 = extract<31:24>(v6460)
  t536 = extract<23:16>(v6460)
  t537 = extract<15:8>(v6460)
  t538 = extract<63:56>(v6056)
  t539 = extract<55:48>(v6056)
  t540 = extract<47:40>(v6056)
  t541 = extract<39:32>(v6056)
  t542 = extract<31:24>(v6056)
  t543 = extract<23:16>(v6056)
  t544 = extract<15:8>(v6056)
  t545 = (v6175 | extract<31:0>(v6215))
  t546 = (extract<31:0>(v6516) & extract<31:0>(v6215))
  t547 = (v6518 | extract<31:0>(v6499))
  t548 = (v6526 + v6297)
  t549 = (v6348 + extract<31:0>(v6283))
  t550 = (v6543 - v6534)
  t551 = (v6552 + 0x3ba3)
  t552 = extract<63:56>(v6652)
  t553 = extract<55:48>(v6652)
  t554 = extract<47:40>(v6652)
  t555 = extract<39:32>(v6652)
  t556 = extract<31:24>(v6652)
  t557 = extract<23:16>(v6652)
  t558 = extract<15:8>(v6652)
  t559 = extract<63:56>(v6749)
  t560 = extract<55:48>(v6749)
  t561 = extract<47:40>(v6749)
  t562 = extract<39:32>(v6749)
  t563 = extract<31:24>(v6749)
  t564 = extract<23:16>(v6749)
  t565 = extract<15:8>(v6749)
  t566 = extract<63:56>(v6958)
  t567 = extract<55:48>(v6958)
  t568 = extract<47:40>(v6958)
  t569 = extract<39:32>(v6958)
  t570 = extract<31:24>(v6958)
  t571 = extract<23:16>(v6958)
  t572 = extract<15:8>(v6958)
  t573 = extract<63:56>(v6988)
  t574 = extract<55:48>(v6988)
  t575 = extract<47:40>(v6988)
  t576 = extract<39:32>(v6988)
  t577 = extract<31:24>(v6988)
  t578 = extract<23:16>(v6988)
  t579 = extract<15:8>(v6988)
  t580 = extract<7:0>(v7143)
  t581 = (0x2 * extract<7:0>(v7143))
  t582 = (0x3 * extract<7:0>(v7143))
  t583 = (0x4 * extract<7:0>(v7143))
  t584 = (0x5 * extract<7:0>(v7143))
  t585 = (0x6 * extract<7:0>(v7143))
  t586 = (0x7 * extract<7:0>(v7143))
  t587 = (0x8 * extract<7:0>(v7143))
  t588 = (0x9 * extract<7:0>(v7143))
  t589 = (0xa * extract<7:0>(v7143))
  t590 = (0xb * extract<7:0>(v7143))
  t591 = (0xc * extract<7:0>(v7143))
  t592 = (0xd * extract<7:0>(v7143))
  t593 = (0xe * extract<7:0>(v7143))
  t594 = (0xf * extract<7:0>(v7143))
  t595 = (0x10 * extract<7:0>(v7143))
  t596 = (0x11 * extract<7:0>(v7143))
  t597 = (0x12 * extract<7:0>(v7143))
  t598 = (0x13 * extract<7:0>(v7143))
  t599 = (0x14 * extract<7:0>(v7143))
  t600 = (0x15 * extract<7:0>(v7143))
  t601 = (0x16 * extract<7:0>(v7143))
  t602 = (0x17 * extract<7:0>(v7143))
  t603 = (0x18 * extract<7:0>(v7143))
  t604 = (0x19 * extract<7:0>(v7143))
  t605 = (0x1a * extract<7:0>(v7143))
  t606 = (0x1b * extract<7:0>(v7143))
  t607 = (0x1c * extract<7:0>(v7143))
  t608 = (0x1d * extract<7:0>(v7143))
  t609 = (0x1e * extract<7:0>(v7143))
  t610 = (0x1f * extract<7:0>(v7143))
  t611 = (0x20 * extract<7:0>(v7143))
  t612 = (0x21 * extract<7:0>(v7143))
  t613 = (0x22 * extract<7:0>(v7143))
  t614 = (0x23 * extract<7:0>(v7143))
  t615 = (0x24 * extract<7:0>(v7143))
  t616 = (0x25 * extract<7:0>(v7143))
  t617 = (0x26 * extract<7:0>(v7143))
  t618 = (0x27 * extract<7:0>(v7143))
  t619 = (0x28 * extract<7:0>(v7143))
  t620 = (0x29 * extract<7:0>(v7143))
  t621 = (0x2a * extract<7:0>(v7143))
  t622 = (0x2b * extract<7:0>(v7143))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c2656f: mov rax, qword ptr [r12]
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

    // 0x142591773: imul rdx, rax
    rdx = v3116;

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
    r11 = v4303;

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

    // 0x142591c18: imul rsi, r8
    rsi = v4560;

    // 0x142591c1c: add rcx, rsi
    rcx = t73;

    // 0x142591c51: imul r15, rdx
    r15 = t74;

    // 0x142591c55: sub rsi, r15
    rsi = t75;

    // 0x142591c58: imul rsi, r8
    rsi = v4652;

    // 0x142591c66: add rcx, r15
    rcx = t76;

    // 0x142591c69: add rcx, rsi
    rcx = t77;

    // 0x142591cb0: imul r8, rdx
    r8 = t78;

    // 0x142591cc1: mov rdx, rdi
    rdx = v4505;

    // 0x142591cd4: add r15, r8
    r15 = t79;

    // 0x142591cd7: mov r12, qword ptr [rbp - 0x48]
    r12 = v2927;

    // 0x142591cdb: imul r15, r12
    r15 = v4803;

    // 0x142591cef: sub rsi, r15
    rsi = t80;

    // 0x142591cfc: add r8, rsi
    r8 = t81;

    // 0x142591d02: add rcx, r15
    rcx = t82;

    // 0x142591d05: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2897;

    // 0x142591d09: imul r8, rdi
    r8 = v4844;

    // 0x142591d0d: add rcx, r8
    rcx = t83;

    // 0x142591d3a: imul r15, r12
    r15 = v4910;

    // 0x142591d5e: imul r12, rdi
    r12 = v4949;

    // 0x142591d86: add r10d, 0x8bee7ef
    r10 = t84;

    // 0x142591d97: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3888;

    // 0x142591d9b: mov r15, rdx
    r15 = v5019;

    // 0x142591da5: mov rsi, r15
    rsi = v5030;

    // 0x142591dac: mov rdi, r15
    rdi = v5030;

    // 0x142591daf: mov cl, byte ptr [rbp - 2]
    rcx = t85;

    // 0x142591dba: shl r10, 0x23
    r10 = t86;

    // 0x142591dbe: or r10, rax
    r10 = t87;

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
    rax = t88;

    // 0x142591e48: sub rdi, rax
    rdi = t89;

    // 0x142591e59: mov r14, qword ptr [rbp - 0x90]
    r14 = v4303;

    // 0x142591e60: imul rdi, r14
    rdi = v5214;

    // 0x142591e64: mov rcx, rdx
    rcx = v5233;

    // 0x142591e6a: sub rcx, rax
    rcx = t90;

    // 0x142591e6d: sub rcx, rdi
    rcx = t91;

    // 0x142591e7a: add rdx, rcx
    rdx = t92;

    // 0x142591e81: add r9, rax
    r9 = t93;

    // 0x142591e84: add r9, rdi
    r9 = t94;

    // 0x142591e91: add rax, r9
    rax = t95;

    // 0x142591e94: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4152;

    // 0x142591e9f: add rax, rdx
    rax = v5319;

    // 0x142591ea6: mov rax, r15
    rax = v5116;

    // 0x142591ec9: sub r9, r10
    r9 = t96;

    // 0x142591ecc: add r12, r10
    r12 = v5070;

    // 0x142591ecf: add rbx, r9
    rbx = t97;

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
    r8 = t98;

    // 0x142591efe: imul rax, r13
    rax = v5422;

    // 0x142591f02: sub rbx, rax
    rbx = t99;

    // 0x142591f05: add r9, r8
    r9 = t100;

    // 0x142591f08: sub r9, rax
    r9 = t101;

    // 0x142591f0b: add r12, rax
    r12 = t102;

    // 0x142591f0e: mov rax, rbx
    rax = v5473;

    // 0x142591f11: mov r8, qword ptr [rbp - 0x80]
    r8 = v3792;

    // 0x142591f15: imul rax, r8
    rax = t103;

    // 0x142591f19: sub r9, rax
    r9 = t104;

    // 0x142591f1c: sub rbx, rax
    rbx = t105;

    // 0x142591f1f: add r12, rax
    r12 = t106;

    // 0x142591f22: imul r9, r14
    r9 = v5513;

    // 0x142591f26: mov r13, r14
    r13 = v5251;

    // 0x142591f29: sub rbx, r9
    rbx = t107;

    // 0x142591f2c: add r12, r9
    r12 = t108;

    // 0x142591f33: mov r9, rsi
    r9 = v5327;

    // 0x142591f36: add r12, rbx
    r12 = v5551;

    // 0x142591f45: mov ecx, edx
    rcx = t109;

    // 0x142591f47: and ecx, eax
    rcx = t110;

    // 0x142591f56: mov r15, qword ptr [rbp - 0x20]
    r15 = v4404;

    // 0x142591f5a: mov rax, qword ptr [rbp - 0xc0]
    rax = v4417;

    // 0x142591f61: sub r15, rax
    r15 = t111;

    // 0x142591f68: mov dl, byte ptr [rbp - 3]
    rdx = t112;

    // 0x142591f6b: or dl, dil
    rdx = t113;

    // 0x142591f74: mov r14, r8
    r14 = v5507;

    // 0x142591f77: or rsi, r8
    rsi = v5507;

    // 0x142591f7a: mov rdx, r13
    rdx = v5541;

    // 0x142591f7d: or rdx, r9
    rdx = v5656;

    // 0x142591f80: or rdx, rsi
    rdx = t114;

    // 0x142591f83: imul rsi, r15
    rsi = t115;

    // 0x142591f87: sub rcx, rax
    rcx = t116;

    // 0x142591f8a: lea r8, [rsi + rax]
    r8 = t117;

    // 0x142591f8e: sub rcx, rsi
    rcx = t118;

    // 0x142591f91: sub r15, rsi
    r15 = t119;

    // 0x142591f94: imul rcx, r13
    rcx = v5686;

    // 0x142591f98: add r8, rcx
    r8 = t120;

    // 0x142591f9b: sub r15, rcx
    r15 = t121;

    // 0x142591fa2: add r15, r8
    r15 = v5706;

    // 0x142591fa9: mov rax, qword ptr [rbp - 0x68]
    rax = v3888;

    // 0x142591fad: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4490;

    // 0x142591fb4: sub rax, rsi
    rax = v5745;

    // 0x142591fb7: imul rax, rdx
    rax = t122;

    // 0x142591fbb: add rax, rsi
    rax = v5757;

    // 0x142591fcc: imul rcx, r11
    rcx = t123;

    // 0x142591fda: add rax, rcx
    rax = t124;

    // 0x142591fdd: imul rax, qword ptr [rbp - 0xb8]
    rax = t125;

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
    rcx = t126;

    // 0x142592020: add rcx, rax
    rcx = v5882;

    // 0x142592027: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4447;

    // 0x14259202e: mov rcx, r8
    rcx = v5905;

    // 0x142592041: imul rsi, rdx
    rsi = t127;

    // 0x142592052: add r13, rsi
    r13 = t128;

    // 0x14259205c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2794;

    // 0x142592063: sub rdx, rcx
    rdx = v5958;

    // 0x14259206d: or rax, r9
    rax = v5563;

    // 0x142592074: add rdx, rcx
    rdx = v5956;

    // 0x14259207e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4701;

    // 0x142592082: mov r11, qword ptr [rbp - 0x40]
    r11 = v4460;

    // 0x142592086: sub rcx, r11
    rcx = t129;

    // 0x142592089: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6011;

    // 0x14259208e: add rcx, r11
    rcx = t130;

    // 0x142592095: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5451;

    // 0x142592099: sub r11, rdx
    r11 = t131;

    // 0x1425920a0: add r11, rdx
    r11 = v6042;

    // 0x1425920a3: mov rax, qword ptr [rbp - 0x10]
    rax = v4473;

    // 0x1425920a7: sub rax, rcx
    rax = t132;

    // 0x1425920ae: mov r15, r14
    r15 = v5647;

    // 0x1425920b1: imul r15, rax
    r15 = t133;

    // 0x1425920ba: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3411;

    // 0x1425920c1: mov eax, r8d
    rax = t134;

    // 0x1425920c4: and eax, ecx
    rax = t135;

    // 0x1425920c6: add eax, eax
    rax = t136;

    // 0x1425920c8: lea edi, [r8 + rcx]
    rdi = t137;

    // 0x1425920d2: and edi, r14d
    rdi = t138;

    // 0x1425920d5: neg eax
    rax = t139;

    // 0x1425920d7: lea r10d, [r8 + rax]
    r10 = t140;

    // 0x1425920db: add r10d, 0xad0575
    r10 = t141;

    // 0x1425920e2: and r10d, r14d
    r10 = t142;

    // 0x1425920e5: mov rax, r8
    rax = v6093;

    // 0x1425920e8: shr rax, 0x19
    rax = t143;

    // 0x1425920ec: mov rbx, r8
    rbx = v6093;

    // 0x1425920ef: shr rbx, 0x18
    rbx = t144;

    // 0x1425920f3: and ebx, 0x2bd1a2
    rbx = t145;

    // 0x1425920fd: setb sil
    rsi = t146;

    // 0x142592107: seta r9b
    r9 = t147;

    // 0x14259210b: add eax, esi
    rax = t148;

    // 0x142592112: lea edi, [rax + rcx]
    rdi = t149;

    // 0x142592115: mov edx, edi
    rdx = t149;

    // 0x142592117: and edx, r14d
    rdx = t150;

    // 0x14259211a: sub edi, ebx
    rdi = t151;

    // 0x14259211c: sub edi, r9d
    rdi = t152;

    // 0x14259211f: and r14d, edi
    r14 = t153;

    // 0x142592122: shl rdi, 0x19
    rdi = t154;

    // 0x142592126: or r10, rdi
    r10 = t155;

    // 0x142592129: mov rdi, r8
    rdi = v6093;

    // 0x14259212c: shr rdi, 0x32
    rdi = t156;

    // 0x142592130: shr r8, 0x31
    r8 = t157;

    // 0x142592134: and r8d, 0x3747
    r8 = t158;

    // 0x142592142: sete cl
    rcx = t159;

    // 0x142592145: and ecx, esi
    rcx = t160;

    // 0x142592150: setb al
    rax = t161;

    // 0x142592153: or eax, ecx
    rax = t162;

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
    rcx = t163;

    // 0x1425921c4: or ebx, r9d
    rbx = t164;

    // 0x1425921c7: sete dl
    rdx = t165;

    // 0x1425921ca: and edx, r9d
    rdx = t166;

    // 0x1425921cd: or edx, ecx
    rdx = t167;

    // 0x1425921cf: add edx, r8d
    rdx = t168;

    // 0x1425921d2: add eax, edi
    rax = t169;

    // 0x1425921d4: sub eax, edx
    rax = t170;

    // 0x1425921e0: and rcx, r10
    rcx = t171;

    // 0x1425921e3: add eax, 0x3ba3
    rax = t172;

    // 0x1425921e8: shl rax, 0x32
    rax = t173;

    // 0x1425921ec: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6023;

    // 0x1425921f0: sub rcx, rdx
    rcx = t174;

    // 0x1425921f3: add rcx, rax
    rcx = t175;

    // 0x1425921f6: lea rax, [rdx + r15]
    rax = t176;

    // 0x1425921fa: sub rcx, r15
    rcx = t177;

    // 0x1425921fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6066;

    // 0x142592201: sub rdx, r15
    rdx = t178;

    // 0x142592204: mov r10, qword ptr [rbp - 0x90]
    r10 = v4303;

    // 0x14259220b: imul rcx, r10
    rcx = v6606;

    // 0x14259220f: add rax, rcx
    rax = t179;

    // 0x142592212: sub rdx, rcx
    rdx = t180;

    // 0x142592215: mov r9, qword ptr [rbp - 0x98]
    r9 = v4152;

    // 0x142592220: add rdx, rax
    rdx = v6630;

    // 0x142592235: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5088;

    // 0x14259223c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3792;

    // 0x142592240: imul rax, r8
    rax = t181;

    // 0x142592244: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5233;

    // 0x14259224b: sub rcx, rax
    rcx = t182;

    // 0x14259224e: mov rsi, rcx
    rsi = v6699;

    // 0x14259225b: add rcx, rsi
    rcx = t183;

    // 0x142592266: add rdx, rax
    rdx = t184;

    // 0x142592273: add rax, rdx
    rax = t185;

    // 0x142592276: add rax, rcx
    rax = v6741;

    // 0x14259228b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3488;

    // 0x1425922ae: add rdx, rcx
    rdx = v6782;

    // 0x1425922b1: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6784;

    // 0x1425922c7: imul rdi, r8
    rdi = t186;

    // 0x1425922cb: sub rcx, rdi
    rcx = t187;

    // 0x1425922d8: add r8, rcx
    r8 = t188;

    // 0x1425922db: imul r8, r10
    r8 = v6822;

    // 0x1425922df: sub rcx, r8
    rcx = t189;

    // 0x1425922e2: add rcx, rsi
    rcx = t190;

    // 0x1425922e9: add rax, qword ptr [rbp - 0xe0]
    rax = v4432;

    // 0x1425922f3: add rax, rdi
    rax = t191;

    // 0x1425922f6: add rax, r8
    rax = t192;

    // 0x1425922f9: add rax, rcx
    rax = v6878;

    // 0x1425922fc: add rax, r14
    rax = t193;

    // 0x142592309: add rcx, rax
    rcx = t194;

    // 0x142592313: pop rbp
    rbp = v2057;

    // 0x14038fa41: mov rsp, r12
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

    // 0x14008ed4e: mov rax, rcx
    rax = v6938;

    // 0x14008ed51: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008ed5b: mov r10, rdx
    r10 = v6994;

    // 0x14008ed5e: imul r10, r9
    r10 = t195;

    // 0x14008ed62: mov r11, r10
    r11 = v7054;

    // 0x14008ed65: shr r11, 0x20
    r11 = t196;

    // 0x14008ed69: mov rcx, r10
    rcx = v7054;

    // 0x14008ed6c: shr rcx, 0x3c
    rcx = t197;

    // 0x14008ed70: shr r11, cl
    r11 = t198;

    // 0x14008ed73: xor r11, r10
    r11 = t199;

    // 0x14008ed76: imul r11, r9
    r11 = t200;

    // 0x14008ed7a: xor r11, rdx
    r11 = t201;

    // 0x14008ed7d: shl rax, 0x1c
    rax = t202;

    // 0x14008ed81: or rax, r8
    rax = t203;

    // 0x14008ed84: mov bl, byte ptr [rax + 8]
    rbx = t204;

    // 0x14008ed87: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008ed9a: imul rax, r11
    rax = t205;

    // 0x14008eda8: xor rcx, rdx
    rcx = t206;

    // 0x14008edab: xor rcx, rax
    rcx = t207;

    // 0x14008edb8: imul rax, r11
    rax = t208;

    // 0x14008edc3: sub rdx, rax
    rdx = t209;

    // 0x14008edc6: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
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
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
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

    // 0x14043cfc6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c26580: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c26591: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142591649: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142591661: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t294;
    *(uint8_t*)0x7fff001fedae = t295;
    *(uint8_t*)0x7fff001fedad = t296;
    *(uint8_t*)0x7fff001fedac = t297;
    *(uint8_t*)0x7fff001fedab = t298;
    *(uint8_t*)0x7fff001fedaa = t299;
    *(uint8_t*)0x7fff001feda9 = t300;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x142591670: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x142591686: shr eax, 0x1f
    *(bytes<0>*)<sym> = t308;

    // 0x142591689: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t309;
    *(uint8_t*)0x7fff001fedde = t310;
    *(uint8_t*)0x7fff001feddd = t311;
    *(uint8_t*)0x7fff001feddc = t312;
    *(uint8_t*)0x7fff001feddb = t313;
    *(uint8_t*)0x7fff001fedda = t314;
    *(uint8_t*)0x7fff001fedd9 = t315;
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x142591691: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t316;
    *(uint8_t*)0x7fff001fedf6 = t317;
    *(uint8_t*)0x7fff001fedf5 = t318;
    *(uint8_t*)0x7fff001fedf4 = t319;
    *(uint8_t*)0x7fff001fedf3 = t320;
    *(uint8_t*)0x7fff001fedf2 = t321;
    *(uint8_t*)0x7fff001fedf1 = t322;
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x14259169f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x23b212eba60f5667;

    // 0x1425916a2: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1425916b3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x23b212eba60f5668;

    // 0x1425916ba: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x1425916ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7104a0365144f37c;

    // 0x1425916d0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2927;

    // 0x1425916de: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7104a0365144f37b;

    // 0x1425916e1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x1425916e8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142591759: mov ecx, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x14259176f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3124;

    // 0x142591777: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t324;
    *(uint8_t*)0x7fff001fede6 = t325;
    *(uint8_t*)0x7fff001fede5 = t326;
    *(uint8_t*)0x7fff001fede4 = t327;
    *(uint8_t*)0x7fff001fede3 = t328;
    *(uint8_t*)0x7fff001fede2 = t329;
    *(uint8_t*)0x7fff001fede1 = t330;
    *(uint64_t*)0x7fff001fede0 = v3137;

    // 0x142591790: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3175;

    // 0x1425917b2: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0xd2;

    // 0x1425917cb: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3081;

    // 0x1425917e1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3281;

    // 0x142591830: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb3f11aceb996bc9e;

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
    *(bytes<0>*)<sym> = t331;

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
    *(bytes<0>*)<sym> = t332;

    // 0x1425918e7: mov ecx, esi
    *(bytes<0>*)<sym> = t333;

    // 0x142591936: mov ecx, esi
    *(bytes<0>*)<sym> = t334;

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
    *(bytes<0>*)<sym> = t335;
    *(bytes<0>*)<sym> = t336;

    // 0x142591970: and r15d, edx
    *(bytes<0>*)<sym> = t337;

    // 0x142591973: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t338;
    *(uint8_t*)0x7fff001fedb6 = t339;
    *(uint8_t*)0x7fff001fedb5 = t340;
    *(uint8_t*)0x7fff001fedb4 = t341;
    *(uint8_t*)0x7fff001fedb3 = t342;
    *(uint8_t*)0x7fff001fedb2 = t343;
    *(uint8_t*)0x7fff001fedb1 = t344;
    *(uint64_t*)0x7fff001fedb0 = v3792;

    // 0x142591a01: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3888;

    // 0x142591a18: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x142591a87: cmp r12, rax
    *(bytes<0>*)<sym> = 0x46c6252f0daac28c;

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
    *(uint8_t*)0x7fff001fed5f = t345;
    *(uint8_t*)0x7fff001fed5e = t346;
    *(uint8_t*)0x7fff001fed5d = t347;
    *(uint8_t*)0x7fff001fed5c = t348;
    *(uint8_t*)0x7fff001fed5b = t349;
    *(uint8_t*)0x7fff001fed5a = t350;
    *(uint8_t*)0x7fff001fed59 = t351;
    *(uint64_t*)0x7fff001fed58 = v3411;

    // 0x142591af7: and r11d, 0x117dcfdf
    *(bytes<0>*)<sym> = t352;

    // 0x142591afe: cmp r8, rsi
    *(bytes<0>*)<sym> = t353;

    // 0x142591b01: adc r10d, 0
    *(bytes<0>*)<sym> = t354;

    // 0x142591b08: cmp r8, rax
    *(bytes<0>*)<sym> = t355;

    // 0x142591b0b: sbb r10d, r11d
    *(bytes<0>*)<sym> = t356;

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
    *(uint8_t*)0x7fff001fed4f = t357;
    *(uint8_t*)0x7fff001fed4e = t358;
    *(uint8_t*)0x7fff001fed4d = t359;
    *(uint8_t*)0x7fff001fed4c = t360;
    *(uint8_t*)0x7fff001fed4b = t361;
    *(uint8_t*)0x7fff001fed4a = t362;
    *(uint8_t*)0x7fff001fed49 = t363;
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
    *(uint8_t*)0x7fff001fee17 = t364;
    *(uint8_t*)0x7fff001fee16 = t365;
    *(uint8_t*)0x7fff001fee15 = t366;
    *(uint8_t*)0x7fff001fee14 = t367;
    *(uint8_t*)0x7fff001fee13 = t368;
    *(uint8_t*)0x7fff001fee12 = t369;
    *(uint8_t*)0x7fff001fee11 = t370;
    *(uint64_t*)0x7fff001fee10 = v4404;

    // 0x142591b73: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t371;
    *(uint8_t*)0x7fff001fed76 = t372;
    *(uint8_t*)0x7fff001fed75 = t373;
    *(uint8_t*)0x7fff001fed74 = t374;
    *(uint8_t*)0x7fff001fed73 = t375;
    *(uint8_t*)0x7fff001fed72 = t376;
    *(uint8_t*)0x7fff001fed71 = t377;
    *(uint64_t*)0x7fff001fed70 = v4417;

    // 0x142591b8f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t378;
    *(uint8_t*)0x7fff001fee06 = t379;
    *(uint8_t*)0x7fff001fee05 = t380;
    *(uint8_t*)0x7fff001fee04 = t381;
    *(uint8_t*)0x7fff001fee03 = t382;
    *(uint8_t*)0x7fff001fee02 = t383;
    *(uint8_t*)0x7fff001fee01 = t384;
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
    *(uint8_t*)0x7fff001fedf7 = t385;
    *(uint8_t*)0x7fff001fedf6 = t386;
    *(uint8_t*)0x7fff001fedf5 = t387;
    *(uint8_t*)0x7fff001fedf4 = t388;
    *(uint8_t*)0x7fff001fedf3 = t389;
    *(uint8_t*)0x7fff001fedf2 = t390;
    *(uint8_t*)0x7fff001fedf1 = t391;
    *(uint64_t*)0x7fff001fedf0 = v4460;

    // 0x142591bb3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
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
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v4987;

    // 0x142591d86: add r10d, 0x8bee7ef
    *(bytes<0>*)<sym> = t399;

    // 0x142591dcc: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x7c;
    *(uint8_t*)0x7fff001fedde = 0x8b;
    *(uint8_t*)0x7fff001feddd = 0xdb;
    *(uint8_t*)0x7fff001feddc = 0x20;
    *(uint8_t*)0x7fff001feddb = 0x67;
    *(uint8_t*)0x7fff001fedda = 0xe5;
    *(uint8_t*)0x7fff001fedd9 = 0x4c;
    *(uint64_t*)0x7fff001fedd8 = v5088;

    // 0x142591e55: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x7b;
    *(uint8_t*)0x7fff001fedee = 0xa8;
    *(uint8_t*)0x7fff001feded = 0x43;
    *(uint8_t*)0x7fff001fedec = 0xa1;
    *(uint8_t*)0x7fff001fedeb = 0x95;
    *(uint8_t*)0x7fff001fedea = 0x79;
    *(uint8_t*)0x7fff001fede9 = 0x4e;
    *(uint64_t*)0x7fff001fede8 = v5233;

    // 0x142591ea2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint64_t*)0x7fff001fedf8 = v5333;

    // 0x142591efa: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v5451;

    // 0x142591f45: mov ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x142591f47: and ecx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x142591fa5: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t416;
    *(uint8_t*)0x7fff001fee16 = t417;
    *(uint8_t*)0x7fff001fee15 = t418;
    *(uint8_t*)0x7fff001fee14 = t419;
    *(uint8_t*)0x7fff001fee13 = t420;
    *(uint8_t*)0x7fff001fee12 = t421;
    *(uint8_t*)0x7fff001fee11 = t422;
    *(uint64_t*)0x7fff001fee10 = v5726;

    // 0x142591fbe: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t423;
    *(uint8_t*)0x7fff001fedce = t424;
    *(uint8_t*)0x7fff001fedcd = t425;
    *(uint8_t*)0x7fff001fedcc = t426;
    *(uint8_t*)0x7fff001fedcb = t427;
    *(uint8_t*)0x7fff001fedca = t428;
    *(uint8_t*)0x7fff001fedc9 = t429;
    *(uint64_t*)0x7fff001fedc8 = v5761;

    // 0x142591fe5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t430;
    *(uint8_t*)0x7fff001fee1e = t431;
    *(uint8_t*)0x7fff001fee1d = t432;
    *(uint8_t*)0x7fff001fee1c = t433;
    *(uint8_t*)0x7fff001fee1b = t434;
    *(uint8_t*)0x7fff001fee1a = t435;
    *(uint8_t*)0x7fff001fee19 = t436;
    *(uint64_t*)0x7fff001fee18 = v5796;

    // 0x142592023: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v5886;

    // 0x142592077: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5988;

    // 0x142592091: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v6023;

    // 0x1425920aa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
    *(uint64_t*)0x7fff001fee20 = v6066;

    // 0x1425920c1: mov eax, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x1425920c4: and eax, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1425920c6: add eax, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1425920c8: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t461;

    // 0x1425920d2: and edi, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x1425920d5: neg eax
    *(bytes<0>*)<sym> = t463;

    // 0x1425920d7: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t464;

    // 0x1425920db: add r10d, 0xad0575
    *(bytes<0>*)<sym> = t465;

    // 0x1425920e2: and r10d, r14d
    *(bytes<0>*)<sym> = t466;

    // 0x1425920f3: and ebx, 0x2bd1a2
    *(bytes<0>*)<sym> = t467;

    // 0x1425920fb: cmp edi, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x142592104: cmp r10d, edi
    *(bytes<0>*)<sym> = t469;

    // 0x14259210b: add eax, esi
    *(bytes<0>*)<sym> = t470;

    // 0x142592112: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t471;

    // 0x142592117: and edx, r14d
    *(bytes<0>*)<sym> = t472;

    // 0x14259211a: sub edi, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x14259211c: sub edi, r9d
    *(bytes<0>*)<sym> = t474;

    // 0x14259211f: and r14d, edi
    *(bytes<0>*)<sym> = t475;

    // 0x142592134: and r8d, 0x3747
    *(bytes<0>*)<sym> = t476;

    // 0x14259213d: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t477;

    // 0x142592145: and ecx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x14259214e: cmp edx, esi
    *(bytes<0>*)<sym> = t479;

    // 0x142592153: or eax, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x142592157: cmp r14d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x142592165: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t482;
    *(uint8_t*)0x7fff001fee46 = t483;
    *(uint8_t*)0x7fff001fee45 = t484;
    *(uint8_t*)0x7fff001fee44 = t485;
    *(uint8_t*)0x7fff001fee43 = t486;
    *(uint8_t*)0x7fff001fee42 = t487;
    *(uint8_t*)0x7fff001fee41 = t488;
    *(uint64_t*)0x7fff001fee40 = v6373;

    // 0x142592168: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v5565;

    // 0x142592170: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t496;
    *(uint8_t*)0x7fff001fee76 = t497;
    *(uint8_t*)0x7fff001fee75 = t498;
    *(uint8_t*)0x7fff001fee74 = t499;
    *(uint8_t*)0x7fff001fee73 = t500;
    *(uint8_t*)0x7fff001fee72 = t501;
    *(uint8_t*)0x7fff001fee71 = t502;
    *(uint64_t*)0x7fff001fee70 = v6397;

    // 0x142592178: mov qword ptr [rdx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t503;
    *(uint8_t*)0x7fff001fee8e = t504;
    *(uint8_t*)0x7fff001fee8d = t505;
    *(uint8_t*)0x7fff001fee8c = t506;
    *(uint8_t*)0x7fff001fee8b = t507;
    *(uint8_t*)0x7fff001fee8a = t508;
    *(uint8_t*)0x7fff001fee89 = t509;
    *(uint64_t*)0x7fff001fee88 = v6410;

    // 0x142592180: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t510;
    *(uint8_t*)0x7fff001feeee = t511;
    *(uint8_t*)0x7fff001feeed = t512;
    *(uint8_t*)0x7fff001feeec = t513;
    *(uint8_t*)0x7fff001feeeb = t514;
    *(uint8_t*)0x7fff001feeea = t515;
    *(uint8_t*)0x7fff001feee9 = t516;
    *(uint64_t*)0x7fff001feee8 = v6423;

    // 0x14259218b: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t517;
    *(uint8_t*)0x7fff001fef2e = t518;
    *(uint8_t*)0x7fff001fef2d = t519;
    *(uint8_t*)0x7fff001fef2c = t520;
    *(uint8_t*)0x7fff001fef2b = t521;
    *(uint8_t*)0x7fff001fef2a = t522;
    *(uint8_t*)0x7fff001fef29 = t523;
    *(uint64_t*)0x7fff001fef28 = v6436;

    // 0x142592192: mov qword ptr [rdx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t524;
    *(uint8_t*)0x7fff001fef36 = t525;
    *(uint8_t*)0x7fff001fef35 = t526;
    *(uint8_t*)0x7fff001fef34 = t527;
    *(uint8_t*)0x7fff001fef33 = t528;
    *(uint8_t*)0x7fff001fef32 = t529;
    *(uint8_t*)0x7fff001fef31 = t530;
    *(uint64_t*)0x7fff001fef30 = v5941;

    // 0x1425921a0: mov qword ptr [rdx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t531;
    *(uint8_t*)0x7fff001fef46 = t532;
    *(uint8_t*)0x7fff001fef45 = t533;
    *(uint8_t*)0x7fff001fef44 = t534;
    *(uint8_t*)0x7fff001fef43 = t535;
    *(uint8_t*)0x7fff001fef42 = t536;
    *(uint8_t*)0x7fff001fef41 = t537;
    *(uint64_t*)0x7fff001fef40 = v6460;

    // 0x1425921ae: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6473;

    // 0x1425921b5: mov qword ptr [rdx + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t538;
    *(uint8_t*)0x7fff001fef96 = t539;
    *(uint8_t*)0x7fff001fef95 = t540;
    *(uint8_t*)0x7fff001fef94 = t541;
    *(uint8_t*)0x7fff001fef93 = t542;
    *(uint8_t*)0x7fff001fef92 = t543;
    *(uint8_t*)0x7fff001fef91 = t544;
    *(uint64_t*)0x7fff001fef90 = v6056;

    // 0x1425921c4: or ebx, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x1425921ca: and edx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1425921cd: or edx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x1425921cf: add edx, r8d
    *(bytes<0>*)<sym> = t548;

    // 0x1425921d2: add eax, edi
    *(bytes<0>*)<sym> = t549;

    // 0x1425921d4: sub eax, edx
    *(bytes<0>*)<sym> = t550;

    // 0x1425921e3: add eax, 0x3ba3
    *(bytes<0>*)<sym> = t551;

    // 0x142592223: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t552;
    *(uint8_t*)0x7fff001fefb6 = t553;
    *(uint8_t*)0x7fff001fefb5 = t554;
    *(uint8_t*)0x7fff001fefb4 = t555;
    *(uint8_t*)0x7fff001fefb3 = t556;
    *(uint8_t*)0x7fff001fefb2 = t557;
    *(uint8_t*)0x7fff001fefb1 = t558;
    *(uint64_t*)0x7fff001fefb0 = v6652;

    // 0x142592279: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t559;
    *(uint8_t*)0x7fff001fefde = t560;
    *(uint8_t*)0x7fff001fefdd = t561;
    *(uint8_t*)0x7fff001fefdc = t562;
    *(uint8_t*)0x7fff001fefdb = t563;
    *(uint8_t*)0x7fff001fefda = t564;
    *(uint8_t*)0x7fff001fefd9 = t565;
    *(uint64_t*)0x7fff001fefd8 = v6749;

    // 0x14038fa44: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14038fa49;

    // 0x14038fa51: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x14038fa55;

    // 0x14008ed48: push rsi
    *(uint8_t*)0x7fff001feff7 = t566;
    *(uint8_t*)0x7fff001feff6 = t567;
    *(uint8_t*)0x7fff001feff5 = t568;
    *(uint8_t*)0x7fff001feff4 = t569;
    *(uint8_t*)0x7fff001feff3 = t570;
    *(uint8_t*)0x7fff001feff2 = t571;
    *(uint8_t*)0x7fff001feff1 = t572;
    *(uint64_t*)0x7fff001feff0 = v6958;

    // 0x14008ed49: push rbx
    *(uint8_t*)0x7fff001fefef = t573;
    *(uint8_t*)0x7fff001fefee = t574;
    *(uint8_t*)0x7fff001fefed = t575;
    *(uint8_t*)0x7fff001fefec = t576;
    *(uint8_t*)0x7fff001fefeb = t577;
    *(uint8_t*)0x7fff001fefea = t578;
    *(uint8_t*)0x7fff001fefe9 = t579;
    *(uint64_t*)0x7fff001fefe8 = v6988;

    // 0x14008edc6: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xed;
    *(uint64_t*)0x7fff001fefb8 = 0x14008edc8;

    // 0x78fdfd127c0aef18: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t580;
    *(uint8_t*)0xcb3104fa20940ac0 = t580;

    // 0x78fdfd127c0aef1a: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t581;
    *(uint8_t*)0xcb3104fa20940ac0 = t581;

    // 0x78fdfd127c0aef1c: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t582;
    *(uint8_t*)0xcb3104fa20940ac0 = t582;

    // 0x78fdfd127c0aef1e: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t583;
    *(uint8_t*)0xcb3104fa20940ac0 = t583;

    // 0x78fdfd127c0aef20: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t584;
    *(uint8_t*)0xcb3104fa20940ac0 = t584;

    // 0x78fdfd127c0aef22: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t585;
    *(uint8_t*)0xcb3104fa20940ac0 = t585;

    // 0x78fdfd127c0aef24: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t586;
    *(uint8_t*)0xcb3104fa20940ac0 = t586;

    // 0x78fdfd127c0aef26: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t587;
    *(uint8_t*)0xcb3104fa20940ac0 = t587;

    // 0x78fdfd127c0aef28: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t588;
    *(uint8_t*)0xcb3104fa20940ac0 = t588;

    // 0x78fdfd127c0aef2a: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t589;
    *(uint8_t*)0xcb3104fa20940ac0 = t589;

    // 0x78fdfd127c0aef2c: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t590;
    *(uint8_t*)0xcb3104fa20940ac0 = t590;

    // 0x78fdfd127c0aef2e: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t591;
    *(uint8_t*)0xcb3104fa20940ac0 = t591;

    // 0x78fdfd127c0aef30: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t592;
    *(uint8_t*)0xcb3104fa20940ac0 = t592;

    // 0x78fdfd127c0aef32: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t593;
    *(uint8_t*)0xcb3104fa20940ac0 = t593;

    // 0x78fdfd127c0aef34: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t594;
    *(uint8_t*)0xcb3104fa20940ac0 = t594;

    // 0x78fdfd127c0aef36: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t595;
    *(uint8_t*)0xcb3104fa20940ac0 = t595;

    // 0x78fdfd127c0aef38: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t596;
    *(uint8_t*)0xcb3104fa20940ac0 = t596;

    // 0x78fdfd127c0aef3a: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t597;
    *(uint8_t*)0xcb3104fa20940ac0 = t597;

    // 0x78fdfd127c0aef3c: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t598;
    *(uint8_t*)0xcb3104fa20940ac0 = t598;

    // 0x78fdfd127c0aef3e: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t599;
    *(uint8_t*)0xcb3104fa20940ac0 = t599;

    // 0x78fdfd127c0aef40: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t600;
    *(uint8_t*)0xcb3104fa20940ac0 = t600;

    // 0x78fdfd127c0aef42: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t601;
    *(uint8_t*)0xcb3104fa20940ac0 = t601;

    // 0x78fdfd127c0aef44: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t602;
    *(uint8_t*)0xcb3104fa20940ac0 = t602;

    // 0x78fdfd127c0aef46: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t603;
    *(uint8_t*)0xcb3104fa20940ac0 = t603;

    // 0x78fdfd127c0aef48: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t604;
    *(uint8_t*)0xcb3104fa20940ac0 = t604;

    // 0x78fdfd127c0aef4a: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t605;
    *(uint8_t*)0xcb3104fa20940ac0 = t605;

    // 0x78fdfd127c0aef4c: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t606;
    *(uint8_t*)0xcb3104fa20940ac0 = t606;

    // 0x78fdfd127c0aef4e: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t607;
    *(uint8_t*)0xcb3104fa20940ac0 = t607;

    // 0x78fdfd127c0aef50: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t608;
    *(uint8_t*)0xcb3104fa20940ac0 = t608;

    // 0x78fdfd127c0aef52: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t609;
    *(uint8_t*)0xcb3104fa20940ac0 = t609;

    // 0x78fdfd127c0aef54: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t610;
    *(uint8_t*)0xcb3104fa20940ac0 = t610;

    // 0x78fdfd127c0aef56: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t611;
    *(uint8_t*)0xcb3104fa20940ac0 = t611;

    // 0x78fdfd127c0aef58: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t612;
    *(uint8_t*)0xcb3104fa20940ac0 = t612;

    // 0x78fdfd127c0aef5a: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t613;
    *(uint8_t*)0xcb3104fa20940ac0 = t613;

    // 0x78fdfd127c0aef5c: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t614;
    *(uint8_t*)0xcb3104fa20940ac0 = t614;

    // 0x78fdfd127c0aef5e: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t615;
    *(uint8_t*)0xcb3104fa20940ac0 = t615;

    // 0x78fdfd127c0aef60: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t616;
    *(uint8_t*)0xcb3104fa20940ac0 = t616;

    // 0x78fdfd127c0aef62: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t617;
    *(uint8_t*)0xcb3104fa20940ac0 = t617;

    // 0x78fdfd127c0aef64: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t618;
    *(uint8_t*)0xcb3104fa20940ac0 = t618;

    // 0x78fdfd127c0aef66: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t619;
    *(uint8_t*)0xcb3104fa20940ac0 = t619;

    // 0x78fdfd127c0aef68: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t620;
    *(uint8_t*)0xcb3104fa20940ac0 = t620;

    // 0x78fdfd127c0aef6a: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t621;
    *(uint8_t*)0xcb3104fa20940ac0 = t621;

    // 0x78fdfd127c0aef6c: add byte ptr [rax], al
    *(uint8_t*)0xcb3104fa20940ac0 = t622;
    *(uint8_t*)0xcb3104fa20940ac0 = t622;
```
