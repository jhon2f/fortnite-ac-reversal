# Devirtualized pseudocode — chain driver_140422089

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140422089` |
| seed | `0x9a32b5df6ed4545d` |
| insns_emulated | `3497` |
| expected_insns | `817` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x19806e17f63adf2a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 812 |
| raw mem_writes | 6260 |
| stmts after lifting | 1984 |
| constant-only writes before fold | 1022 |
| constant-only writes after fold  | 1022 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x75efd640afd2103c
   rcx = 0x6c6321cb8e9d5f9d
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x1bf22ef30609dd1f
   rsp = 0x7fff001fefb8
   rip = 0x19806e17f63adf2c
```

## CSE common sub-expressions

```
    t1 = (v2865 + v2057)
    t2 = (v3849 ^ v3845)
    t3 = (v3851 * v3845)
    t4 = (v3862 >> 0x3c)
    t5 = (v3871 >> 0x20)
    t6 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
    t7 = (v3880 ^ v3858)
    t8 = (v3910 * v3845)
    t9 = (v3923 ^ v3921)
   t10 = (v3925 * v3921)
   t11 = (v3936 >> 0x3c)
   t12 = (v3945 >> 0x20)
   t13 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t14 = (v3954 ^ v3932)
   t15 = (v3961 * v3921)
   t16 = (v3917 ^ v3968)
   t17 = (v3981 ^ v3979)
   t18 = (v3983 * v3979)
   t19 = (v3994 >> 0x3c)
   t20 = (v4003 >> 0x20)
   t21 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t22 = (v4019 ^ v3972)
   t23 = (v4012 ^ v3990)
   t24 = (v4028 * v3979)
   t25 = (v4035 ^ v3968)
   t26 = (v4046 ^ v4039)
   t27 = (v4048 | v4021)
   t28 = concat(extract<63:8>(v4181), ((v4186 == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4181), (((v4186 == 1) ? 0x1 : 0x0) & 0x1))
   t30 = (v4199 ^ v4197)
   t31 = (v4201 * v4197)
   t32 = (v4212 >> 0x3c)
   t33 = (v4221 >> 0x20)
   t34 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
   t35 = (v4230 ^ v4208)
   t36 = (v4237 * v4197)
   t37 = (v4244 ^ v3968)
   t38 = concat(0x0, ((v4263 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4270)
   t40 = zext<?>(v4273)
   t41 = (v4296 ^ v4294)
   t42 = (v4298 * v4294)
   t43 = (v4309 >> 0x3c)
   t44 = (v4318 >> 0x20)
   t45 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
   t46 = (v4327 ^ v4305)
   t47 = (v4334 * v4294)
   t48 = (v4341 ^ v3968)
   t49 = (v4363 - v4179)
   t50 = (v4390 ^ v4386)
   t51 = (v4392 * v4386)
   t52 = (v4403 >> 0x3c)
   t53 = (v4412 >> 0x20)
   t54 = (v4414 >> (zext<64>(extract<7:0>(v4405)) & 0x3f))
   t55 = (v4428 + v4365)
   t56 = (v4421 ^ v4399)
   t57 = (v4438 * v4386)
   t58 = (v4451 ^ v4449)
   t59 = (v4453 * v4449)
   t60 = (v4464 >> 0x3c)
   t61 = (v4473 >> 0x20)
   t62 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t63 = (v4482 ^ v4460)
   t64 = (v4489 * v4449)
   t65 = (v4496 ^ v4445)
   t66 = (v4509 ^ v4507)
   t67 = (v4511 * v4507)
   t68 = (v4522 >> 0x3c)
   t69 = (v4531 >> 0x20)
   t70 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t71 = (v4547 ^ v4500)
   t72 = (v4540 ^ v4518)
   t73 = (v4556 * v4507)
   t74 = (v4563 ^ v4445)
   t75 = (v4574 ^ v4567)
   t76 = (v4576 | v4549)
   t77 = (v4592 ^ v4590)
   t78 = (v4594 * v4590)
   t79 = (v4605 >> 0x3c)
   t80 = (v4614 >> 0x20)
   t81 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t82 = (v4623 ^ v4601)
   t83 = (v4630 * v4590)
   t84 = (v4637 ^ v4445)
   t85 = (v4648 ^ v4641)
   t86 = (v4430 * v4281)
   t87 = (v4657 + v4373)
   t88 = -(v4672)
   t89 = (v4684 + v4676)
   t90 = (v4650 | v4583)
   t91 = concat(0x0, ((v4723 == 1) ? 0x1 : 0x0))
   t92 = (v4388 ^ v4727)
   t93 = (v4729 * v4727)
   t94 = (v4740 >> 0x3c)
   t95 = (v4749 >> 0x20)
   t96 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t97 = (v4758 ^ v4736)
   t98 = (v4765 * v4727)
   t99 = (v4772 ^ v4445)
  t100 = (v4783 - v4179)
  t101 = (v4791 - v4657)
  t102 = (v4799 - v4707)
  t103 = (v4815 + v4807)
  t104 = zext<?>(v4825)
  t105 = (v4817 * v4826)
  t106 = (v4676 - v4707)
  t107 = (v4848 - v4844)
  t108 = (v4864 + v4856)
  t109 = (v4882 + v4672)
  t110 = (v4890 + v4707)
  t111 = (v4898 + v4844)
  t112 = (v4914 + v4906)
  t113 = (v5176 ^ v3053)
  t114 = (v5191 - v5184)
  t115 = (v5184 + v5232)
  t116 = (v5312 - v5236)
  t117 = (v5421 + v5414)
  t118 = (v5232 + v5439)
  t119 = (v5451 - v5443)
  t120 = (v5501 & 0xffffffffffffff00)
  t121 = (v5510 | v5503)
  t122 = (v5512 * v5536)
  t123 = (v5472 ^ v5558)
  t124 = (v5567 + v5550)
  t125 = (v5588 * v5499)
  t126 = (v5550 + v5499)
  t127 = (v5590 + v5550)
  t128 = (v5550 + v5560)
  t129 = (v5560 - v5236)
  t130 = (v5236 + v5439)
  t131 = (v5623 - v5439)
  t132 = (v5649 * v5651)
  t133 = (v5631 + v5653)
  t134 = (v5639 - v5653)
  t135 = (v5647 - v5653)
  t136 = (v5657 + v5683)
  t137 = (v5673 - v5683)
  t138 = (v5754 * v5651)
  t139 = (v5744 - v5762)
  t140 = (v5785 + v5777)
  t141 = (v5777 - v5797)
  t142 = (v5831 + v5812)
  t143 = (v5833 * v5841)
  t144 = (v5695 * v5858)
  t145 = (v5865 + v5687)
  t146 = (v5918 ^ v5558)
  t147 = (v5971 - v5926)
  t148 = (v5981 | v5651)
  t149 = (v5990 | v5858)
  t150 = (v5997 * v5973)
  t151 = (v6004 + v5926)
  t152 = (v6037 * v6035)
  t153 = (v6177 + v6173)
  t154 = (v6211 - v6231)
  t155 = (v6235 * v5651)
  t156 = (v6219 - v6231)
  t157 = (v6231 + v6243)
  t158 = (v6247 - v6243)
  t159 = (v6193 + v6255)
  t160 = (v6203 - v6255)
  t161 = (v6271 + v6287)
  t162 = (v6279 - v6287)
  t163 = (v6299 * v5858)
  t164 = (v6307 + v6291)
  t165 = (v6437 - v6429)
  t166 = (v6453 + v6445)
  t167 = (v6475 - v6491)
  t168 = (v6503 + v6495)
  t169 = (v6491 + v6513)
  t170 = (v6467 - v6519)
  t171 = (v6535 * v6539)
  t172 = (v5944 - v6517)
  t173 = (v6545 - v6513)
  t174 = (v6553 - v6541)
  t175 = (v6569 + v6561)
  t176 = (v6579 | v6539)
  t177 = (v6585 | v5858)
  t178 = (v6455 * v6592)
  t179 = (v6613 + v6599)
  t180 = (v6517 + v6513)
  t181 = (v6640 + v6541)
  t182 = (v6650 - v6541)
  t183 = (v6642 + v6581)
  t184 = (v6652 - v6581)
  t185 = (v6668 * v5858)
  t186 = (v6676 + v6660)
  t187 = (v6717 + v6707)
  t188 = (v6719 * v6539)
  t189 = (v6739 - v6731)
  t190 = (v6731 + v2792)
  t191 = (v6757 + v6749)
  t192 = (v6794 - v6792)
  t193 = (v6804 + v6796)
  t194 = (v6828 + v5762)
  t195 = (v6836 + v5797)
  t196 = (v6844 + v6792)
  t197 = (v6868 + v6860)
  t198 = (v6870 + v4948)
  t199 = (v7040 * v7038)
  t200 = (v7046 >> 0x20)
  t201 = (v7055 >> 0x3c)
  t202 = (v7048 >> (zext<64>(extract<7:0>(v7057)) & 0x3f))
  t203 = (v7064 ^ v7042)
  t204 = (v7071 * v7038)
  t205 = (v7078 ^ v7036)
  t206 = (v7089 * v7082)
  t207 = (v7095 ^ v7036)
  t208 = (v7097 ^ v7091)
  t209 = (v7111 * v7082)
  t210 = (v7117 ^ v7113)
  t211 = (v7126 * v7082)
  t212 = (v7132 - v7128)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2805)
  t298 = extract<55:48>(v2805)
  t299 = extract<47:40>(v2805)
  t300 = extract<39:32>(v2805)
  t301 = extract<31:24>(v2805)
  t302 = extract<23:16>(v2805)
  t303 = extract<15:8>(v2805)
  t304 = extract<63:56>(v2975)
  t305 = extract<55:48>(v2975)
  t306 = extract<47:40>(v2975)
  t307 = extract<39:32>(v2975)
  t308 = extract<31:24>(v2975)
  t309 = extract<23:16>(v2975)
  t310 = extract<15:8>(v2975)
  t311 = extract<63:56>(v2988)
  t312 = extract<55:48>(v2988)
  t313 = extract<47:40>(v2988)
  t314 = extract<39:32>(v2988)
  t315 = extract<31:24>(v2988)
  t316 = extract<23:16>(v2988)
  t317 = extract<15:8>(v2988)
  t318 = extract<63:56>(v3027)
  t319 = extract<55:48>(v3027)
  t320 = extract<47:40>(v3027)
  t321 = extract<39:32>(v3027)
  t322 = extract<31:24>(v3027)
  t323 = extract<23:16>(v3027)
  t324 = extract<15:8>(v3027)
  t325 = extract<63:56>(v3040)
  t326 = extract<55:48>(v3040)
  t327 = extract<47:40>(v3040)
  t328 = extract<39:32>(v3040)
  t329 = extract<31:24>(v3040)
  t330 = extract<23:16>(v3040)
  t331 = extract<15:8>(v3040)
  t332 = extract<63:56>(v3053)
  t333 = extract<55:48>(v3053)
  t334 = extract<47:40>(v3053)
  t335 = extract<39:32>(v3053)
  t336 = extract<31:24>(v3053)
  t337 = extract<23:16>(v3053)
  t338 = extract<15:8>(v3053)
  t339 = extract<63:56>(v3066)
  t340 = extract<55:48>(v3066)
  t341 = extract<47:40>(v3066)
  t342 = extract<39:32>(v3066)
  t343 = extract<31:24>(v3066)
  t344 = extract<23:16>(v3066)
  t345 = extract<15:8>(v3066)
  t346 = extract<63:56>(v3079)
  t347 = extract<55:48>(v3079)
  t348 = extract<47:40>(v3079)
  t349 = extract<39:32>(v3079)
  t350 = extract<31:24>(v3079)
  t351 = extract<23:16>(v3079)
  t352 = extract<15:8>(v3079)
  t353 = (v4248 - v4255)
  t354 = (((v4186 == 1) ? 0x1 : 0x0) & 0x1)
  t355 = zext<?>(v4269)
  t356 = (extract<31:0>(v4267) & v4270)
  t357 = extract<63:56>(v4274)
  t358 = extract<55:48>(v4274)
  t359 = extract<47:40>(v4274)
  t360 = extract<39:32>(v4274)
  t361 = extract<31:24>(v4273)
  t362 = extract<23:16>(v4273)
  t363 = extract<15:8>(v4273)
  t364 = extract<63:56>(v4345)
  t365 = extract<55:48>(v4345)
  t366 = extract<47:40>(v4345)
  t367 = extract<39:32>(v4345)
  t368 = extract<31:24>(v4345)
  t369 = extract<23:16>(v4345)
  t370 = extract<15:8>(v4345)
  t371 = (extract<31:0>(v4725) & 0x1)
  t372 = extract<63:56>(v4826)
  t373 = extract<55:48>(v4826)
  t374 = extract<47:40>(v4826)
  t375 = extract<39:32>(v4826)
  t376 = extract<31:24>(v4825)
  t377 = extract<23:16>(v4825)
  t378 = extract<15:8>(v4825)
  t379 = extract<63:56>(v4948)
  t380 = extract<55:48>(v4948)
  t381 = extract<47:40>(v4948)
  t382 = extract<39:32>(v4948)
  t383 = extract<31:24>(v4948)
  t384 = extract<23:16>(v4948)
  t385 = extract<15:8>(v4948)
  t386 = extract<63:56>(v5193)
  t387 = extract<55:48>(v5193)
  t388 = extract<47:40>(v5193)
  t389 = extract<39:32>(v5193)
  t390 = extract<31:24>(v5193)
  t391 = extract<23:16>(v5193)
  t392 = extract<15:8>(v5193)
  t393 = extract<63:56>(v5512)
  t394 = extract<55:48>(v5512)
  t395 = extract<47:40>(v5512)
  t396 = extract<39:32>(v5512)
  t397 = extract<31:24>(v5512)
  t398 = extract<23:16>(v5512)
  t399 = extract<15:8>(v5512)
  t400 = extract<63:56>(v5569)
  t401 = extract<55:48>(v5569)
  t402 = extract<47:40>(v5569)
  t403 = extract<39:32>(v5569)
  t404 = extract<31:24>(v5569)
  t405 = extract<23:16>(v5569)
  t406 = extract<15:8>(v5569)
  t407 = extract<63:56>(v5594)
  t408 = extract<55:48>(v5594)
  t409 = extract<47:40>(v5594)
  t410 = extract<39:32>(v5594)
  t411 = extract<31:24>(v5594)
  t412 = extract<23:16>(v5594)
  t413 = extract<15:8>(v5594)
  t414 = extract<63:56>(v5762)
  t415 = extract<55:48>(v5762)
  t416 = extract<47:40>(v5762)
  t417 = extract<39:32>(v5762)
  t418 = extract<31:24>(v5762)
  t419 = extract<23:16>(v5762)
  t420 = extract<15:8>(v5762)
  t421 = extract<63:56>(v5797)
  t422 = extract<55:48>(v5797)
  t423 = extract<47:40>(v5797)
  t424 = extract<39:32>(v5797)
  t425 = extract<31:24>(v5797)
  t426 = extract<23:16>(v5797)
  t427 = extract<15:8>(v5797)
  t428 = extract<63:56>(v5812)
  t429 = extract<55:48>(v5812)
  t430 = extract<47:40>(v5812)
  t431 = extract<39:32>(v5812)
  t432 = extract<31:24>(v5812)
  t433 = extract<23:16>(v5812)
  t434 = extract<15:8>(v5812)
  t435 = extract<63:56>(v5843)
  t436 = extract<55:48>(v5843)
  t437 = extract<47:40>(v5843)
  t438 = extract<39:32>(v5843)
  t439 = extract<31:24>(v5843)
  t440 = extract<23:16>(v5843)
  t441 = extract<15:8>(v5843)
  t442 = extract<63:56>(v5879)
  t443 = extract<55:48>(v5879)
  t444 = extract<47:40>(v5879)
  t445 = extract<39:32>(v5879)
  t446 = extract<31:24>(v5879)
  t447 = extract<23:16>(v5879)
  t448 = extract<15:8>(v5879)
  t449 = extract<63:56>(v5869)
  t450 = extract<55:48>(v5869)
  t451 = extract<47:40>(v5869)
  t452 = extract<39:32>(v5869)
  t453 = extract<31:24>(v5869)
  t454 = extract<23:16>(v5869)
  t455 = extract<15:8>(v5869)
  t456 = extract<63:56>(v6008)
  t457 = extract<55:48>(v6008)
  t458 = extract<47:40>(v6008)
  t459 = extract<39:32>(v6008)
  t460 = extract<31:24>(v6008)
  t461 = extract<23:16>(v6008)
  t462 = extract<15:8>(v6008)
  t463 = extract<63:56>(v6311)
  t464 = extract<55:48>(v6311)
  t465 = extract<47:40>(v6311)
  t466 = extract<39:32>(v6311)
  t467 = extract<31:24>(v6311)
  t468 = extract<23:16>(v6311)
  t469 = extract<15:8>(v6311)
  t470 = extract<63:56>(v6621)
  t471 = extract<55:48>(v6621)
  t472 = extract<47:40>(v6621)
  t473 = extract<39:32>(v6621)
  t474 = extract<31:24>(v6621)
  t475 = extract<23:16>(v6621)
  t476 = extract<15:8>(v6621)
  t477 = extract<63:56>(v6680)
  t478 = extract<55:48>(v6680)
  t479 = extract<47:40>(v6680)
  t480 = extract<39:32>(v6680)
  t481 = extract<31:24>(v6680)
  t482 = extract<23:16>(v6680)
  t483 = extract<15:8>(v6680)
  t484 = extract<63:56>(v6773)
  t485 = extract<55:48>(v6773)
  t486 = extract<47:40>(v6773)
  t487 = extract<39:32>(v6773)
  t488 = extract<31:24>(v6773)
  t489 = extract<23:16>(v6773)
  t490 = extract<15:8>(v6773)
  t491 = extract<63:56>(v6932)
  t492 = extract<55:48>(v6932)
  t493 = extract<47:40>(v6932)
  t494 = extract<39:32>(v6932)
  t495 = extract<31:24>(v6932)
  t496 = extract<23:16>(v6932)
  t497 = extract<15:8>(v6932)
  t498 = extract<63:56>(v6964)
  t499 = extract<55:48>(v6964)
  t500 = extract<47:40>(v6964)
  t501 = extract<39:32>(v6964)
  t502 = extract<31:24>(v6964)
  t503 = extract<23:16>(v6964)
  t504 = extract<15:8>(v6964)
  t505 = extract<63:56>(v6962)
  t506 = extract<55:48>(v6962)
  t507 = extract<47:40>(v6962)
  t508 = extract<39:32>(v6962)
  t509 = extract<31:24>(v6962)
  t510 = extract<23:16>(v6962)
  t511 = extract<15:8>(v6962)
  t512 = extract<7:0>(v7128)
  t513 = (0x2 * extract<7:0>(v7128))
  t514 = (0x3 * extract<7:0>(v7128))
  t515 = (0x4 * extract<7:0>(v7128))
  t516 = (0x5 * extract<7:0>(v7128))
  t517 = (0x6 * extract<7:0>(v7128))
  t518 = (0x7 * extract<7:0>(v7128))
  t519 = (0x8 * extract<7:0>(v7128))
  t520 = (0x9 * extract<7:0>(v7128))
  t521 = (0xa * extract<7:0>(v7128))
  t522 = (0xb * extract<7:0>(v7128))
  t523 = (0xc * extract<7:0>(v7128))
  t524 = (0xd * extract<7:0>(v7128))
  t525 = (0xe * extract<7:0>(v7128))
  t526 = (0xf * extract<7:0>(v7128))
  t527 = (0x10 * extract<7:0>(v7128))
  t528 = (0x11 * extract<7:0>(v7128))
  t529 = (0x12 * extract<7:0>(v7128))
  t530 = (0x13 * extract<7:0>(v7128))
  t531 = (0x14 * extract<7:0>(v7128))
  t532 = (0x15 * extract<7:0>(v7128))
  t533 = (0x16 * extract<7:0>(v7128))
  t534 = (0x17 * extract<7:0>(v7128))
  t535 = (0x18 * extract<7:0>(v7128))
  t536 = (0x19 * extract<7:0>(v7128))
  t537 = (0x1a * extract<7:0>(v7128))
  t538 = (0x1b * extract<7:0>(v7128))
  t539 = (0x1c * extract<7:0>(v7128))
  t540 = (0x1d * extract<7:0>(v7128))
  t541 = (0x1e * extract<7:0>(v7128))
  t542 = (0x1f * extract<7:0>(v7128))
  t543 = (0x20 * extract<7:0>(v7128))
  t544 = (0x21 * extract<7:0>(v7128))
  t545 = (0x22 * extract<7:0>(v7128))
  t546 = (0x23 * extract<7:0>(v7128))
  t547 = (0x24 * extract<7:0>(v7128))
  t548 = (0x25 * extract<7:0>(v7128))
  t549 = (0x26 * extract<7:0>(v7128))
  t550 = (0x27 * extract<7:0>(v7128))
  t551 = (0x28 * extract<7:0>(v7128))
  t552 = (0x29 * extract<7:0>(v7128))
  t553 = (0x2a * extract<7:0>(v7128))
  t554 = (0x2b * extract<7:0>(v7128))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b7c9b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aef974: mov rbp, rsp
    rbp = v2770;

    // 0x141aef97e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141aef989: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141aef992: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141aef99e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141aef9ce: mov rax, rbx
    rax = v2853;

    // 0x141aef9d4: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x141aefa19: sub rcx, rax
    rcx = v2947;

    // 0x141aefa1c: add rax, rdi
    rax = v2861;

    // 0x141aefa1f: imul rcx, rdx
    rcx = v2955;

    // 0x141aefa23: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141aefa2f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141aefa38: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141aefa47: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141aefa56: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141aefa62: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141aefa71: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141aefa80: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141aefa8c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141aefaa2: mov rax, rdi
    rax = v3094;

    // 0x141aefab2: mov r14, rdx
    r14 = v3092;

    // 0x141aefab5: xor r14, r11
    r14 = v3112;

    // 0x141aefabc: mov rcx, r14
    rcx = v3123;

    // 0x141aefac3: mov r8, r14
    r8 = v3123;

    // 0x141aefaeb: mov r14, rdx
    r14 = v3092;

    // 0x141aefaee: xor r14, r11
    r14 = v3173;

    // 0x141aefaf5: mov rcx, r14
    rcx = v3184;

    // 0x141aefafc: mov rax, r14
    rax = v3184;

    // 0x141aefb1a: mov r14, rdx
    r14 = v3092;

    // 0x141aefb21: xor r14, r11
    r14 = v3231;

    // 0x141aefb28: mov rcx, r14
    rcx = v3253;

    // 0x141aefb2f: mov r15, r14
    r15 = v3253;

    // 0x141aefb36: shr r15, cl
    r15 = v3268;

    // 0x141aefb6b: or r14, rcx
    r14 = v3284;

    // 0x141aefb7c: xor rdx, r14
    rdx = v3354;

    // 0x141aefb83: mov rcx, rdx
    rcx = v3363;

    // 0x141aefb91: mov r12, rdx
    r12 = v3363;

    // 0x141aefbc9: or rcx, rdx
    rcx = v3435;

    // 0x141aefbcc: imul rcx, r10
    rcx = v3154;

    // 0x141aefbf0: mov r10, qword ptr [rbp - 0x10]
    r10 = v2932;

    // 0x141aefbf4: imul r8, r10
    r8 = v3504;

    // 0x141aefc30: add r11, r14
    r11 = v3564;

    // 0x141aefc43: mov r12, rdx
    r12 = v3594;

    // 0x141aefc81: imul r8, r10
    r8 = v3667;

    // 0x141aefc92: mov r9, r13
    r9 = v2831;

    // 0x141aefcca: imul rdi, r15
    rdi = v3719;

    // 0x141aefcd8: mov r11, qword ptr [rbp - 0x80]
    r11 = v3092;

    // 0x141aefcdc: xor r11, r8
    r11 = v3768;

    // 0x141aefce3: mov rcx, r11
    rcx = v3779;

    // 0x141aefcea: mov rsi, r11
    rsi = v3779;

    // 0x141aefd0f: mov r13, qword ptr [rbp - 0x18]
    r13 = v3066;

    // 0x141aefd13: mov r8, r13
    r8 = v3847;

    // 0x141aefd16: xor r8, rdi
    r8 = t2;

    // 0x141aefd19: imul r8, rdi
    r8 = t3;

    // 0x141aefd1d: mov rcx, r8
    rcx = v3858;

    // 0x141aefd20: shr rcx, 0x3c
    rcx = t4;

    // 0x141aefd24: mov rax, r8
    rax = v3858;

    // 0x141aefd27: shr rax, 0x20
    rax = t5;

    // 0x141aefd2b: shr rax, cl
    rax = t6;

    // 0x141aefd3b: mov rdx, rcx
    rdx = v3889;

    // 0x141aefd45: xor rax, r8
    rax = t7;

    // 0x141aefd48: imul rax, rdi
    rax = t8;

    // 0x141aefd56: mov rdi, r13
    rdi = v3847;

    // 0x141aefd59: xor rdi, rsi
    rdi = t9;

    // 0x141aefd5c: imul rdi, rsi
    rdi = t10;

    // 0x141aefd60: mov rcx, rdi
    rcx = v3932;

    // 0x141aefd63: shr rcx, 0x3c
    rcx = t11;

    // 0x141aefd67: mov r11, rdi
    r11 = v3932;

    // 0x141aefd6a: shr r11, 0x20
    r11 = t12;

    // 0x141aefd6e: shr r11, cl
    r11 = t13;

    // 0x141aefd71: xor r11, rdi
    r11 = t14;

    // 0x141aefd74: imul r11, rsi
    r11 = t15;

    // 0x141aefd78: xor rax, r11
    rax = t16;

    // 0x141aefd85: mov rdi, r13
    rdi = v3847;

    // 0x141aefd88: xor rdi, rsi
    rdi = t17;

    // 0x141aefd8b: imul rdi, rsi
    rdi = t18;

    // 0x141aefd8f: mov rcx, rdi
    rcx = v3990;

    // 0x141aefd92: shr rcx, 0x3c
    rcx = t19;

    // 0x141aefd96: mov r8, rdi
    r8 = v3990;

    // 0x141aefd99: shr r8, 0x20
    r8 = t20;

    // 0x141aefd9d: shr r8, cl
    r8 = t21;

    // 0x141aefdaa: xor rcx, rax
    rcx = t22;

    // 0x141aefdad: xor r8, rdi
    r8 = t23;

    // 0x141aefdb0: imul r8, rsi
    r8 = t24;

    // 0x141aefdb4: xor r8, r11
    r8 = t25;

    // 0x141aefdc1: xor r14, r8
    r14 = t26;

    // 0x141aefdc4: imul r12, r15
    r12 = v3602;

    // 0x141aefdde: mov rax, qword ptr [rbp - 0x30]
    rax = v2835;

    // 0x141aefdf0: mov rdi, rax
    rdi = v4082;

    // 0x141aefdf7: mov r15, qword ptr [rbp - 0x38]
    r15 = v3435;

    // 0x141aefe0e: mov rdx, r10
    rdx = v3512;

    // 0x141aefe17: sub rdi, rax
    rdi = v4092;

    // 0x141aefe24: add r8, rdi
    r8 = v4152;

    // 0x141aefe32: imul r8, rax
    r8 = v4154;

    // 0x141aefe36: mov r9, r8
    r9 = v4175;

    // 0x141aefe39: or r14, rcx
    r14 = t27;

    // 0x141aefe3c: sete r14b
    r14 = t28;

    // 0x141aefe40: and r14b, dl
    r14 = t29;

    // 0x141aefe4d: mov r15, r13
    r15 = v3847;

    // 0x141aefe50: xor r15, rbx
    r15 = t30;

    // 0x141aefe53: imul r15, rbx
    r15 = t31;

    // 0x141aefe57: mov rcx, r15
    rcx = v4208;

    // 0x141aefe5a: shr rcx, 0x3c
    rcx = t32;

    // 0x141aefe5e: mov r12, r15
    r12 = v4208;

    // 0x141aefe61: shr r12, 0x20
    r12 = t33;

    // 0x141aefe65: shr r12, cl
    r12 = t34;

    // 0x141aefe68: xor r12, r15
    r12 = t35;

    // 0x141aefe6b: imul r12, rbx
    r12 = t36;

    // 0x141aefe6f: xor r12, r11
    r12 = t37;

    // 0x141aefe84: sete al
    rax = t38;

    // 0x141aefe87: movzx ecx, r14b
    rcx = t39;

    // 0x141aefe8b: and eax, ecx
    rax = t40;

    // 0x141aefe8d: mov rdx, rax
    rdx = v4274;

    // 0x141aefe9e: mov r8, r13
    r8 = v3847;

    // 0x141aefea1: xor r8, rbx
    r8 = t41;

    // 0x141aefea4: imul r8, rbx
    r8 = t42;

    // 0x141aefea8: mov rcx, r8
    rcx = v4305;

    // 0x141aefeab: shr rcx, 0x3c
    rcx = t43;

    // 0x141aefeaf: mov rax, r8
    rax = v4305;

    // 0x141aefeb2: shr rax, 0x20
    rax = t44;

    // 0x141aefeb6: shr rax, cl
    rax = t45;

    // 0x141aefeb9: xor rax, r8
    rax = t46;

    // 0x141aefebc: imul rax, rbx
    rax = t47;

    // 0x141aefec0: xor rax, r11
    rax = t48;

    // 0x141aefeca: lea rbx, [rdi + rax]
    rbx = v4345;

    // 0x141aefece: sub rbx, r9
    rbx = t49;

    // 0x141aefed1: mov r13, r9
    r13 = v4179;

    // 0x141aefee2: mov r9, qword ptr [rbp - 0x20]
    r9 = v2988;

    // 0x141aefee6: mov r15, r9
    r15 = v4388;

    // 0x141aefee9: xor r15, r14
    r15 = t50;

    // 0x141aefeec: imul r15, r14
    r15 = t51;

    // 0x141aefef0: mov rcx, r15
    rcx = v4399;

    // 0x141aefef3: shr rcx, 0x3c
    rcx = t52;

    // 0x141aefef7: mov r11, r15
    r11 = v4399;

    // 0x141aefefa: shr r11, 0x20
    r11 = t53;

    // 0x141aefefe: shr r11, cl
    r11 = t54;

    // 0x141aeff0b: add r10, rbx
    r10 = t55;

    // 0x141aeff0e: xor r11, r15
    r11 = t56;

    // 0x141aeff11: imul r11, r14
    r11 = t57;

    // 0x141aeff1f: mov r15, r9
    r15 = v4388;

    // 0x141aeff22: xor r15, r14
    r15 = t58;

    // 0x141aeff25: imul r15, r14
    r15 = t59;

    // 0x141aeff29: mov rcx, r15
    rcx = v4460;

    // 0x141aeff2c: shr rcx, 0x3c
    rcx = t60;

    // 0x141aeff30: mov rbx, r15
    rbx = v4460;

    // 0x141aeff33: shr rbx, 0x20
    rbx = t61;

    // 0x141aeff37: shr rbx, cl
    rbx = t62;

    // 0x141aeff3a: xor rbx, r15
    rbx = t63;

    // 0x141aeff3d: imul rbx, r14
    rbx = t64;

    // 0x141aeff41: xor rbx, r11
    rbx = t65;

    // 0x141aeff4e: mov r12, r9
    r12 = v4388;

    // 0x141aeff51: xor r12, r14
    r12 = t66;

    // 0x141aeff54: imul r12, r14
    r12 = t67;

    // 0x141aeff58: mov rcx, r12
    rcx = v4518;

    // 0x141aeff5b: shr rcx, 0x3c
    rcx = t68;

    // 0x141aeff5f: mov r15, r12
    r15 = v4518;

    // 0x141aeff62: shr r15, 0x20
    r15 = t69;

    // 0x141aeff66: shr r15, cl
    r15 = t70;

    // 0x141aeff73: xor rcx, rbx
    rcx = t71;

    // 0x141aeff76: xor r15, r12
    r15 = t72;

    // 0x141aeff79: imul r15, r14
    r15 = t73;

    // 0x141aeff7d: xor r15, r11
    r15 = t74;

    // 0x141aeff8a: xor r12, r15
    r12 = t75;

    // 0x141aeff8d: or r12, rcx
    r12 = t76;

    // 0x141aeff9a: mov r14, r9
    r14 = v4388;

    // 0x141aeff9d: xor r14, rbx
    r14 = t77;

    // 0x141aeffa0: imul r14, rbx
    r14 = t78;

    // 0x141aeffa4: mov rcx, r14
    rcx = v4601;

    // 0x141aeffa7: shr rcx, 0x3c
    rcx = t79;

    // 0x141aeffab: mov r15, r14
    r15 = v4601;

    // 0x141aeffae: shr r15, 0x20
    r15 = t80;

    // 0x141aeffb2: shr r15, cl
    r15 = t81;

    // 0x141aeffb5: xor r15, r14
    r15 = t82;

    // 0x141aeffb8: imul r15, rbx
    r15 = t83;

    // 0x141aeffbc: xor r15, r11
    r15 = t84;

    // 0x141aeffc9: xor rcx, r15
    rcx = t85;

    // 0x141aeffcc: imul r10, rdx
    r10 = t86;

    // 0x141aeffd0: mov r8, qword ptr [rbp - 0x40]
    r8 = v3535;

    // 0x141aeffdd: lea rbx, [r10 + r13]
    rbx = t87;

    // 0x141aeffe1: mov r15, rdi
    r15 = v4144;

    // 0x141aeffe4: sub r15, rbx
    r15 = t88;

    // 0x141aefff1: add r14, r15
    r14 = t89;

    // 0x141aefffe: imul r14, rax
    r14 = v4686;

    // 0x141af0005: or rcx, r12
    rcx = t90;

    // 0x141af0008: sete r13b
    r13 = t91;

    // 0x141af0016: xor r9, rdx
    r9 = t92;

    // 0x141af0019: imul r9, rdx
    r9 = t93;

    // 0x141af001d: mov rcx, r9
    rcx = v4736;

    // 0x141af0020: shr rcx, 0x3c
    rcx = t94;

    // 0x141af0024: mov r12, r9
    r12 = v4736;

    // 0x141af0027: shr r12, 0x20
    r12 = t95;

    // 0x141af002b: shr r12, cl
    r12 = t96;

    // 0x141af002e: xor r12, r9
    r12 = t97;

    // 0x141af0031: imul r12, rdx
    r12 = t98;

    // 0x141af0035: xor r12, r11
    r12 = t99;

    // 0x141af0038: add r12, rdi
    r12 = v4776;

    // 0x141af003b: sub r12, qword ptr [rbp - 0x68]
    r12 = t100;

    // 0x141af003f: sub r12, r10
    r12 = t101;

    // 0x141af0042: sub r12, r14
    r12 = t102;

    // 0x141af004f: add rax, r12
    rax = t103;

    // 0x141af0052: and r13d, r8d
    r13 = t104;

    // 0x141af0059: imul rax, r13
    rax = t105;

    // 0x141af005d: sub r15, r14
    r15 = t106;

    // 0x141af0060: sub r15, rax
    r15 = t107;

    // 0x141af006d: add rcx, r15
    rcx = t108;

    // 0x141af0070: add rsi, qword ptr [rbp - 0xc0]
    rsi = v2792;

    // 0x141af0077: add rsi, qword ptr [rbp - 0x48]
    rsi = v4874;

    // 0x141af007b: add rsi, rbx
    rsi = t109;

    // 0x141af007e: add rsi, r14
    rsi = t110;

    // 0x141af0081: add rsi, rax
    rsi = t111;

    // 0x141af008e: add rax, rsi
    rax = t112;

    // 0x141af00a1: add rax, rcx
    rax = v4916;

    // 0x141af00ad: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141af00b1: mov rcx, rdx
    rcx = v4969;

    // 0x141af00b7: mov rbx, rdx
    rbx = v4969;

    // 0x141af00ba: mov r14, rdx
    r14 = v4969;

    // 0x141af00d2: mov rdx, rcx
    rdx = v5002;

    // 0x141af00e0: mov rax, r8
    rax = v5015;

    // 0x141af00e7: add rax, r10
    rax = v4998;

    // 0x141af00ea: mov r11, rax
    r11 = v5028;

    // 0x141af00ed: add rax, rdx
    rax = v5008;

    // 0x141af010a: mov r9, rax
    r9 = v5038;

    // 0x141af0110: add r9, r9
    r9 = v5066;

    // 0x141af0113: add rax, rsi
    rax = v5062;

    // 0x141af0116: mov rdi, rax
    rdi = v5081;

    // 0x141af0119: sub rax, r9
    rax = v5081;

    // 0x141af0148: mov r12, qword ptr [rbp - 0x88]
    r12 = v2831;

    // 0x141af0163: xor rcx, qword ptr [rbp - 0xa0]
    rcx = t113;

    // 0x141af016a: mov rsi, qword ptr [rbp - 8]
    rsi = v2805;

    // 0x141af016e: sub rsi, rcx
    rsi = t114;

    // 0x141af0175: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3453;

    // 0x141af0179: or rbx, qword ptr [rbp - 0x38]
    rbx = v5212;

    // 0x141af0181: imul rbx, rsi
    rbx = v5193;

    // 0x141af0185: add rcx, rbx
    rcx = t115;

    // 0x141af0195: mov r14, rdx
    r14 = v5055;

    // 0x141af01a6: mov r10, qword ptr [rbp - 0x60]
    r10 = v3620;

    // 0x141af01aa: mov r13, qword ptr [rbp - 0x58]
    r13 = v3808;

    // 0x141af01ae: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4055;

    // 0x141af0202: sub rax, rcx
    rax = t116;

    // 0x141af0205: add rax, r14
    rax = t117;

    // 0x141af0208: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4162;

    // 0x141af020f: imul rax, rdi
    rax = v5429;

    // 0x141af0213: add rbx, rax
    rbx = t118;

    // 0x141af0216: mov r13, qword ptr [rbp - 8]
    r13 = v5193;

    // 0x141af021a: sub r13, rbx
    r13 = t119;

    // 0x141af023a: mov r9, r12
    r9 = v5154;

    // 0x141af0243: mov r11, qword ptr [rbp - 0x78]
    r11 = v3027;

    // 0x141af0247: mov rsi, r11
    rsi = v5499;

    // 0x141af024a: and rsi, 0xffffffffffffff00
    rsi = t120;

    // 0x141af0255: or r8, rsi
    r8 = t121;

    // 0x141af0258: mov rbx, r8
    rbx = v5512;

    // 0x141af026e: imul r8, rsi
    r8 = t122;

    // 0x141af0284: add r10, r8
    r10 = v5538;

    // 0x141af0287: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3053;

    // 0x141af028e: xor rdx, r8
    rdx = t123;

    // 0x141af029b: add rsi, r10
    rsi = t124;

    // 0x141af02ac: imul r14, r11
    r14 = t125;

    // 0x141af02b0: lea rsi, [r10 + r11]
    rsi = t126;

    // 0x141af02bb: add r14, r10
    r14 = t127;

    // 0x141af02be: add r10, rdx
    r10 = t128;

    // 0x141af02c1: sub rdx, rcx
    rdx = t129;

    // 0x141af02c4: add rcx, rax
    rcx = t130;

    // 0x141af02c7: sub rdx, rax
    rdx = t131;

    // 0x141af02ca: mov rsi, r13
    rsi = v5453;

    // 0x141af02cd: mov rax, r13
    rax = v5453;

    // 0x141af02d0: mov r15, qword ptr [rbp - 0x10]
    r15 = v4274;

    // 0x141af02d4: imul rax, r15
    rax = t132;

    // 0x141af02d8: add rcx, rax
    rcx = t133;

    // 0x141af02db: sub rdx, rax
    rdx = t134;

    // 0x141af02de: sub rsi, rax
    rsi = t135;

    // 0x141af02e1: mov r11, qword ptr [rbp - 0x98]
    r11 = v4694;

    // 0x141af02e8: imul rdx, r11
    rdx = v5665;

    // 0x141af02ec: add rcx, rdx
    rcx = t136;

    // 0x141af02ef: sub rsi, rdx
    rsi = t137;

    // 0x141af0304: imul rax, qword ptr [rbp - 0x28]
    rax = v5707;

    // 0x141af0316: imul rdx, rdi
    rdx = v5721;

    // 0x141af032e: imul rdx, r15
    rdx = t138;

    // 0x141af0336: sub rax, rdx
    rax = t139;

    // 0x141af0343: add rdx, rax
    rdx = t140;

    // 0x141af0346: mov rdi, r11
    rdi = v5681;

    // 0x141af0349: imul rdx, r11
    rdx = v5787;

    // 0x141af0351: sub rax, rdx
    rax = t141;

    // 0x141af0362: add rdx, rax
    rdx = t142;

    // 0x141af0365: mov r11, qword ptr [rbp - 0x68]
    r11 = v4826;

    // 0x141af0369: imul rdx, r11
    rdx = t143;

    // 0x141af0371: or r11, qword ptr [rbp - 0x18]
    r11 = v5841;

    // 0x141af0375: imul rsi, r11
    rsi = t144;

    // 0x141af0379: add rsi, rcx
    rsi = t145;

    // 0x141af037c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141af0383: mov rax, qword ptr [rbp - 0x20]
    rax = v4948;

    // 0x141af0390: mov rsi, r12
    rsi = v5877;

    // 0x141af039d: mov rdx, r9
    rdx = v5482;

    // 0x141af03b0: xor rcx, r8
    rcx = t146;

    // 0x141af03d7: or rax, qword ptr [rbp - 0xe8]
    rax = v2902;

    // 0x141af03de: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2975;

    // 0x141af03e5: sub rdx, rcx
    rdx = t147;

    // 0x141af03e8: or rax, rdi
    rax = v5795;

    // 0x141af03eb: mov r12, rdi
    r12 = v5795;

    // 0x141af03ee: or rax, r15
    rax = t148;

    // 0x141af03f1: or rax, r11
    rax = t149;

    // 0x141af03f4: imul rax, rdx
    rax = t150;

    // 0x141af03f8: add rax, rcx
    rax = t151;

    // 0x141af041b: mov rcx, qword ptr [rbp - 8]
    rcx = v5512;

    // 0x141af041f: imul rcx, rax
    rcx = t152;

    // 0x141af0423: add rsi, rcx
    rsi = v6039;

    // 0x141af0430: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3092;

    // 0x141af0434: mov r13, rdx
    r13 = v6053;

    // 0x141af0437: xor r13, rbx
    r13 = v6051;

    // 0x141af043e: mov rcx, r13
    rcx = v6064;

    // 0x141af0445: mov rax, r13
    rax = v6064;

    // 0x141af0452: mov r13, rdx
    r13 = v6053;

    // 0x141af045f: xor r13, rdi
    r13 = v6102;

    // 0x141af0466: mov rcx, r13
    rcx = v6111;

    // 0x141af046d: mov rdx, r13
    rdx = v6111;

    // 0x141af04a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5569;

    // 0x141af04a4: add rcx, rax
    rcx = t153;

    // 0x141af04a7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4098;

    // 0x141af04af: add rsi, rcx
    rsi = v6043;

    // 0x141af04b2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5594;

    // 0x141af04b9: sub r13, rcx
    r13 = v6201;

    // 0x141af04bc: sub r14, rcx
    r14 = v5607;

    // 0x141af04bf: sub r10, rcx
    r10 = v5615;

    // 0x141af04c2: mov rax, r13
    rax = v6203;

    // 0x141af04c5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4162;

    // 0x141af04cc: imul rax, rbx
    rax = v6227;

    // 0x141af04d0: sub r14, rax
    r14 = t154;

    // 0x141af04d3: imul r14, r15
    r14 = t155;

    // 0x141af04d7: sub r10, rax
    r10 = t156;

    // 0x141af04da: add rax, r14
    rax = t157;

    // 0x141af04dd: sub r10, r14
    r10 = t158;

    // 0x141af04e0: add rsi, rax
    rsi = t159;

    // 0x141af04e3: sub r13, rax
    r13 = t160;

    // 0x141af04e6: imul r10, r12
    r10 = v6263;

    // 0x141af04ea: add rsi, r10
    rsi = t161;

    // 0x141af04ed: sub r13, r10
    r13 = t162;

    // 0x141af04f0: imul r13, r11
    r13 = t163;

    // 0x141af04f4: add r13, rsi
    r13 = t164;

    // 0x141af04f7: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141af0534: sub rcx, rsi
    rcx = v6357;

    // 0x141af054f: mov r15, rdi
    r15 = v6187;

    // 0x141af0552: mov rdx, r8
    rdx = v6379;

    // 0x141af0555: sub rdx, rsi
    rdx = v6393;

    // 0x141af0558: sub rdx, rax
    rdx = v6395;

    // 0x141af0568: add rax, rsi
    rax = v6342;

    // 0x141af056b: imul rcx, rbx
    rcx = v6413;

    // 0x141af056f: mov r13, rbx
    r13 = v6229;

    // 0x141af0572: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3040;

    // 0x141af0579: sub rdx, rax
    rdx = v6435;

    // 0x141af057c: sub rdx, rcx
    rdx = t165;

    // 0x141af0589: add rdi, rdx
    rdi = t166;

    // 0x141af058c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3079;

    // 0x141af0593: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3092;

    // 0x141af0597: sub r10, rbx
    r10 = v6463;

    // 0x141af059a: sub r8, rbx
    r8 = v6379;

    // 0x141af05a7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5214;

    // 0x141af05ab: imul r14, rdx
    r14 = v6483;

    // 0x141af05af: imul rdx, r10
    rdx = v6467;

    // 0x141af05b3: sub r8, rdx
    r8 = t167;

    // 0x141af05c0: add rsi, r8
    rsi = t168;

    // 0x141af05c3: imul rsi, r13
    rsi = v6505;

    // 0x141af05c7: lea r8, [rdx + rbx]
    r8 = v6491;

    // 0x141af05cb: add rdx, rsi
    rdx = t169;

    // 0x141af05ce: sub r10, rdx
    r10 = t170;

    // 0x141af05d1: mov rdx, r10
    rdx = v6527;

    // 0x141af05d4: mov rbx, r10
    rbx = v6527;

    // 0x141af05d7: mov r13, qword ptr [rbp - 0x10]
    r13 = v4274;

    // 0x141af05db: imul rdx, r13
    rdx = t171;

    // 0x141af05df: sub r9, r8
    r9 = t172;

    // 0x141af05e2: sub r9, rsi
    r9 = t173;

    // 0x141af05e5: sub r9, rdx
    r9 = t174;

    // 0x141af05f2: add r10, r9
    r10 = t175;

    // 0x141af05f5: mov r9, qword ptr [rbp - 0x98]
    r9 = v4694;

    // 0x141af05fc: imul r10, r9
    r10 = v6571;

    // 0x141af0600: or r9, r13
    r9 = t176;

    // 0x141af0603: or r9, r11
    r9 = t177;

    // 0x141af0606: imul rdi, r9
    rdi = t178;

    // 0x141af060a: add rax, rcx
    rax = v6429;

    // 0x141af061a: add rcx, rdi
    rcx = t179;

    // 0x141af0625: lea rax, [r8 + rsi]
    rax = t180;

    // 0x141af0629: add rax, rdx
    rax = t181;

    // 0x141af062c: mov rcx, rbx
    rcx = v6537;

    // 0x141af062f: sub rcx, rdx
    rcx = t182;

    // 0x141af0632: add rax, r10
    rax = t183;

    // 0x141af0635: sub rcx, r10
    rcx = t184;

    // 0x141af0638: imul rcx, r11
    rcx = t185;

    // 0x141af063c: add rcx, rax
    rcx = t186;

    // 0x141af0647: mov rax, qword ptr [rbp - 0xd8]
    rax = v3889;

    // 0x141af0652: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4345;

    // 0x141af0659: sub rdx, rax
    rdx = v6705;

    // 0x141af065c: mov rcx, rax
    rcx = v6701;

    // 0x141af0669: add rax, rdx
    rax = t187;

    // 0x141af066c: imul rax, r13
    rax = t188;

    // 0x141af0670: add rax, rcx
    rax = v6727;

    // 0x141af067d: sub rcx, rax
    rcx = t189;

    // 0x141af0680: add rax, qword ptr [rbp - 0xc0]
    rax = t190;

    // 0x141af0691: add rdx, rax
    rdx = t191;

    // 0x141af0694: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4931;

    // 0x141af069c: add rdx, rcx
    rdx = v6759;

    // 0x141af06a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5843;

    // 0x141af06ab: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5812;

    // 0x141af06af: sub rcx, rdx
    rcx = t192;

    // 0x141af06bc: add rax, rcx
    rax = t193;

    // 0x141af06c3: mov rcx, r14
    rcx = v6487;

    // 0x141af06d1: add rcx, qword ptr [rbp - 0x58]
    rcx = t194;

    // 0x141af06d5: add rcx, qword ptr [rbp - 0x50]
    rcx = t195;

    // 0x141af06d9: add rcx, rdx
    rcx = t196;

    // 0x141af06dc: add rcx, rax
    rcx = v6852;

    // 0x141af06e9: add rax, rcx
    rax = t197;

    // 0x141af06ec: add rax, qword ptr [rbp - 0x20]
    rax = t198;

    // 0x141af06f7: pop rbp
    rbp = v2057;

    // 0x1403e60ba: mov rsp, r12
    rsp = v6319;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5869;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6008;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6311;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6621;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6680;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v6968;

    // 0x1401b0888: mov rdi, rcx
    rdi = v6912;

    // 0x1401b0895: mov rdx, rcx
    rdx = v6912;

    // 0x1401b0898: imul rdx, rax
    rdx = t199;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7042;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t200;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7042;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t201;

    // 0x1401b08aa: shr rbx, cl
    rbx = t202;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t203;

    // 0x1401b08b0: imul rbx, rax
    rbx = t204;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t205;

    // 0x1401b08c1: imul rax, rbx
    rax = t206;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t207;

    // 0x1401b08d2: xor rcx, rax
    rcx = t208;

    // 0x1401b08df: imul rax, rbx
    rax = t209;

    // 0x1401b08ed: xor r8, rax
    r8 = t210;

    // 0x1401b08fa: imul rax, rbx
    rax = t211;

    // 0x1401b0905: sub r9, rax
    r9 = t212;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x1404220a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b7c9ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b7c9db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aef973: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aef982: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x6b;
    *(uint8_t*)0x7fff001fed76 = 0x97;
    *(uint8_t*)0x7fff001fed75 = 0xe7;
    *(uint8_t*)0x7fff001fed74 = 0x88;
    *(uint8_t*)0x7fff001fed73 = 0x74;
    *(uint8_t*)0x7fff001fed72 = 0xb6;
    *(uint8_t*)0x7fff001fed71 = 0xf2;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141aef98e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t297;
    *(uint8_t*)0x7fff001fee2e = t298;
    *(uint8_t*)0x7fff001fee2d = t299;
    *(uint8_t*)0x7fff001fee2c = t300;
    *(uint8_t*)0x7fff001fee2b = t301;
    *(uint8_t*)0x7fff001fee2a = t302;
    *(uint8_t*)0x7fff001fee29 = t303;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x141aef99a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141aef9ec: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc53f89b369bc0ab9;

    // 0x141aef9f2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2902;

    // 0x141aefa05: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc53f89b369bc0aba;

    // 0x141aefa0b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x141aefa28: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t304;
    *(uint8_t*)0x7fff001fed56 = t305;
    *(uint8_t*)0x7fff001fed55 = t306;
    *(uint8_t*)0x7fff001fed54 = t307;
    *(uint8_t*)0x7fff001fed53 = t308;
    *(uint8_t*)0x7fff001fed52 = t309;
    *(uint8_t*)0x7fff001fed51 = t310;
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x141aefa34: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t311;
    *(uint8_t*)0x7fff001fee16 = t312;
    *(uint8_t*)0x7fff001fee15 = t313;
    *(uint8_t*)0x7fff001fee14 = t314;
    *(uint8_t*)0x7fff001fee13 = t315;
    *(uint8_t*)0x7fff001fee12 = t316;
    *(uint8_t*)0x7fff001fee11 = t317;
    *(uint64_t*)0x7fff001fee10 = v2988;

    // 0x141aefa40: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3001;

    // 0x141aefa4f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x141aefa5e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t318;
    *(uint8_t*)0x7fff001fedbe = t319;
    *(uint8_t*)0x7fff001fedbd = t320;
    *(uint8_t*)0x7fff001fedbc = t321;
    *(uint8_t*)0x7fff001fedbb = t322;
    *(uint8_t*)0x7fff001fedba = t323;
    *(uint8_t*)0x7fff001fedb9 = t324;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x141aefa6a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t325;
    *(uint8_t*)0x7fff001fed46 = t326;
    *(uint8_t*)0x7fff001fed45 = t327;
    *(uint8_t*)0x7fff001fed44 = t328;
    *(uint8_t*)0x7fff001fed43 = t329;
    *(uint8_t*)0x7fff001fed42 = t330;
    *(uint8_t*)0x7fff001fed41 = t331;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x141aefa79: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t332;
    *(uint8_t*)0x7fff001fed96 = t333;
    *(uint8_t*)0x7fff001fed95 = t334;
    *(uint8_t*)0x7fff001fed94 = t335;
    *(uint8_t*)0x7fff001fed93 = t336;
    *(uint8_t*)0x7fff001fed92 = t337;
    *(uint8_t*)0x7fff001fed91 = t338;
    *(uint64_t*)0x7fff001fed90 = v3053;

    // 0x141aefa88: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t339;
    *(uint8_t*)0x7fff001fee1e = t340;
    *(uint8_t*)0x7fff001fee1d = t341;
    *(uint8_t*)0x7fff001fee1c = t342;
    *(uint8_t*)0x7fff001fee1b = t343;
    *(uint8_t*)0x7fff001fee1a = t344;
    *(uint8_t*)0x7fff001fee19 = t345;
    *(uint64_t*)0x7fff001fee18 = v3066;

    // 0x141aefa94: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t346;
    *(uint8_t*)0x7fff001fed3e = t347;
    *(uint8_t*)0x7fff001fed3d = t348;
    *(uint8_t*)0x7fff001fed3c = t349;
    *(uint8_t*)0x7fff001fed3b = t350;
    *(uint8_t*)0x7fff001fed3a = t351;
    *(uint8_t*)0x7fff001fed39 = t352;
    *(uint64_t*)0x7fff001fed38 = v3079;

    // 0x141aefb1d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3092;

    // 0x141aefb5d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x141aefb8a: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141aefbaf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aefbbd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3435;

    // 0x141aefbc5: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3453;

    // 0x141aefc05: cmp r13, r11
    *(bytes<0>*)<sym> = 0x568131e4772cbcca;

    // 0x141aefc53: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3620;

    // 0x141aefc95: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xe5;
    *(uint8_t*)0x7fff001fedae = 0x14;
    *(uint8_t*)0x7fff001fedad = 0x5d;
    *(uint8_t*)0x7fff001fedac = 0x43;
    *(uint8_t*)0x7fff001fedab = 0x98;
    *(uint8_t*)0x7fff001fedaa = 0xa2;
    *(uint8_t*)0x7fff001feda9 = 0x9c;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x141aefcc6: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3535;

    // 0x141aefcf7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3808;

    // 0x141aefd3e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3889;

    // 0x141aefdc8: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4055;

    // 0x141aefdfe: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4098;

    // 0x141aefe0a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4118;

    // 0x141aefe2b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4162;

    // 0x141aefe7c: cmp r12, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x141aefe87: movzx ecx, r14b
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x141aefe8b: and eax, ecx
    *(bytes<0>*)<sym> = t356;

    // 0x141aefe90: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v4274;

    // 0x141aefec3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t364;
    *(uint8_t*)0x7fff001fed66 = t365;
    *(uint8_t*)0x7fff001fed65 = t366;
    *(uint8_t*)0x7fff001fed64 = t367;
    *(uint8_t*)0x7fff001fed63 = t368;
    *(uint8_t*)0x7fff001fed62 = t369;
    *(uint8_t*)0x7fff001fed61 = t370;
    *(uint64_t*)0x7fff001fed60 = v4345;

    // 0x141aefed4: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4179;

    // 0x141aefff7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4694;

    // 0x141af0052: and r13d, r8d
    *(bytes<0>*)<sym> = t371;

    // 0x141af0055: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t372;
    *(uint8_t*)0x7fff001fedce = t373;
    *(uint8_t*)0x7fff001fedcd = t374;
    *(uint8_t*)0x7fff001fedcc = t375;
    *(uint8_t*)0x7fff001fedcb = t376;
    *(uint8_t*)0x7fff001fedca = t377;
    *(uint8_t*)0x7fff001fedc9 = t378;
    *(uint64_t*)0x7fff001fedc8 = v4826;

    // 0x141af0099: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4931;

    // 0x141af00a4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t379;
    *(uint8_t*)0x7fff001fee16 = t380;
    *(uint8_t*)0x7fff001fee15 = t381;
    *(uint8_t*)0x7fff001fee14 = t382;
    *(uint8_t*)0x7fff001fee13 = t383;
    *(uint8_t*)0x7fff001fee12 = t384;
    *(uint8_t*)0x7fff001fee11 = t385;
    *(uint64_t*)0x7fff001fee10 = v4948;

    // 0x141af0152: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x93;
    *(uint8_t*)0x7fff001fedc6 = 0xa1;
    *(uint8_t*)0x7fff001fedc5 = 0xb0;
    *(uint8_t*)0x7fff001fedc4 = 0x16;
    *(uint8_t*)0x7fff001fedc3 = 0x8;
    *(uint8_t*)0x7fff001fedc2 = 0x70;
    *(uint8_t*)0x7fff001fedc1 = 0xd5;
    *(uint64_t*)0x7fff001fedc0 = v5156;

    // 0x141af0171: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t386;
    *(uint8_t*)0x7fff001fee2e = t387;
    *(uint8_t*)0x7fff001fee2d = t388;
    *(uint8_t*)0x7fff001fee2c = t389;
    *(uint8_t*)0x7fff001fee2b = t390;
    *(uint8_t*)0x7fff001fee2a = t391;
    *(uint8_t*)0x7fff001fee29 = t392;
    *(uint64_t*)0x7fff001fee28 = v5193;

    // 0x141af017d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5214;

    // 0x141af019f: cmp r10, r11
    *(bytes<0>*)<sym> = v4998;

    // 0x141af01b2: mov qword ptr [rsi + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5281;

    // 0x141af01b6: cmp rdx, r11
    *(bytes<0>*)<sym> = v5055;

    // 0x141af01c9: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af01ee: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af0260: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t393;
    *(uint8_t*)0x7fff001fee2e = t394;
    *(uint8_t*)0x7fff001fee2d = t395;
    *(uint8_t*)0x7fff001fee2c = t396;
    *(uint8_t*)0x7fff001fee2b = t397;
    *(uint8_t*)0x7fff001fee2a = t398;
    *(uint8_t*)0x7fff001fee29 = t399;
    *(uint64_t*)0x7fff001fee28 = v5512;

    // 0x141af029e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t400;
    *(uint8_t*)0x7fff001fedd6 = t401;
    *(uint8_t*)0x7fff001fedd5 = t402;
    *(uint8_t*)0x7fff001fedd4 = t403;
    *(uint8_t*)0x7fff001fedd3 = t404;
    *(uint8_t*)0x7fff001fedd2 = t405;
    *(uint8_t*)0x7fff001fedd1 = t406;
    *(uint64_t*)0x7fff001fedd0 = v5569;

    // 0x141af02b4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t407;
    *(uint8_t*)0x7fff001fed6e = t408;
    *(uint8_t*)0x7fff001fed6d = t409;
    *(uint8_t*)0x7fff001fed6c = t410;
    *(uint8_t*)0x7fff001fed6b = t411;
    *(uint8_t*)0x7fff001fed6a = t412;
    *(uint8_t*)0x7fff001fed69 = t413;
    *(uint64_t*)0x7fff001fed68 = v5594;

    // 0x141af031a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xaf;
    *(uint8_t*)0x7fff001fedbe = 0x43;
    *(uint8_t*)0x7fff001fedbd = 0xbc;
    *(uint8_t*)0x7fff001fedbc = 0x97;
    *(uint8_t*)0x7fff001fedbb = 0x89;
    *(uint8_t*)0x7fff001fedba = 0x8a;
    *(uint8_t*)0x7fff001fedb9 = 0x2b;
    *(uint64_t*)0x7fff001fedb8 = v5729;

    // 0x141af0332: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t414;
    *(uint8_t*)0x7fff001fedde = t415;
    *(uint8_t*)0x7fff001feddd = t416;
    *(uint8_t*)0x7fff001feddc = t417;
    *(uint8_t*)0x7fff001feddb = t418;
    *(uint8_t*)0x7fff001fedda = t419;
    *(uint8_t*)0x7fff001fedd9 = t420;
    *(uint64_t*)0x7fff001fedd8 = v5762;

    // 0x141af034d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v5797;

    // 0x141af0354: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t428;
    *(uint8_t*)0x7fff001fedee = t429;
    *(uint8_t*)0x7fff001feded = t430;
    *(uint8_t*)0x7fff001fedec = t431;
    *(uint8_t*)0x7fff001fedeb = t432;
    *(uint8_t*)0x7fff001fedea = t433;
    *(uint8_t*)0x7fff001fede9 = t434;
    *(uint64_t*)0x7fff001fede8 = v5812;

    // 0x141af036d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v5843;

    // 0x141af0387: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v5879;

    // 0x141af038b: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v5869;

    // 0x141af03fb: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v6008;

    // 0x141af04fe: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t463;
    *(uint8_t*)0x7fff001fef3e = t464;
    *(uint8_t*)0x7fff001fef3d = t465;
    *(uint8_t*)0x7fff001fef3c = t466;
    *(uint8_t*)0x7fff001fef3b = t467;
    *(uint8_t*)0x7fff001fef3a = t468;
    *(uint8_t*)0x7fff001fef39 = t469;
    *(uint64_t*)0x7fff001fef38 = v6311;

    // 0x141af061d: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t470;
    *(uint8_t*)0x7fff001fef46 = t471;
    *(uint8_t*)0x7fff001fef45 = t472;
    *(uint8_t*)0x7fff001fef44 = t473;
    *(uint8_t*)0x7fff001fef43 = t474;
    *(uint8_t*)0x7fff001fef42 = t475;
    *(uint8_t*)0x7fff001fef41 = t476;
    *(uint64_t*)0x7fff001fef40 = v6621;

    // 0x141af063f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t477;
    *(uint8_t*)0x7fff001fefb6 = t478;
    *(uint8_t*)0x7fff001fefb5 = t479;
    *(uint8_t*)0x7fff001fefb4 = t480;
    *(uint8_t*)0x7fff001fefb3 = t481;
    *(uint8_t*)0x7fff001fefb2 = t482;
    *(uint8_t*)0x7fff001fefb1 = t483;
    *(uint64_t*)0x7fff001fefb0 = v6680;

    // 0x141af069f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t484;
    *(uint8_t*)0x7fff001fefde = t485;
    *(uint8_t*)0x7fff001fefdd = t486;
    *(uint8_t*)0x7fff001fefdc = t487;
    *(uint8_t*)0x7fff001fefdb = t488;
    *(uint8_t*)0x7fff001fefda = t489;
    *(uint8_t*)0x7fff001fefd9 = t490;
    *(uint64_t*)0x7fff001fefd8 = v6773;

    // 0x1403e60bd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1403e60c2;

    // 0x1403e60ca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1403e60ce;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t491;
    *(uint8_t*)0x7fff001feff6 = t492;
    *(uint8_t*)0x7fff001feff5 = t493;
    *(uint8_t*)0x7fff001feff4 = t494;
    *(uint8_t*)0x7fff001feff3 = t495;
    *(uint8_t*)0x7fff001feff2 = t496;
    *(uint8_t*)0x7fff001feff1 = t497;
    *(uint64_t*)0x7fff001feff0 = v6932;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t498;
    *(uint8_t*)0x7fff001fefee = t499;
    *(uint8_t*)0x7fff001fefed = t500;
    *(uint8_t*)0x7fff001fefec = t501;
    *(uint8_t*)0x7fff001fefeb = t502;
    *(uint8_t*)0x7fff001fefea = t503;
    *(uint8_t*)0x7fff001fefe9 = t504;
    *(uint64_t*)0x7fff001fefe8 = v6964;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t505;
    *(uint8_t*)0x7fff001fefe6 = t506;
    *(uint8_t*)0x7fff001fefe5 = t507;
    *(uint8_t*)0x7fff001fefe4 = t508;
    *(uint8_t*)0x7fff001fefe3 = t509;
    *(uint8_t*)0x7fff001fefe2 = t510;
    *(uint8_t*)0x7fff001fefe1 = t511;
    *(uint64_t*)0x7fff001fefe0 = v6962;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x19806e17f63acaf6: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t512;
    *(uint8_t*)0x75efd640afd2103c = t512;

    // 0x19806e17f63acaf8: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t513;
    *(uint8_t*)0x75efd640afd2103c = t513;

    // 0x19806e17f63acafa: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t514;
    *(uint8_t*)0x75efd640afd2103c = t514;

    // 0x19806e17f63acafc: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t515;
    *(uint8_t*)0x75efd640afd2103c = t515;

    // 0x19806e17f63acafe: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t516;
    *(uint8_t*)0x75efd640afd2103c = t516;

    // 0x19806e17f63acb00: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t517;
    *(uint8_t*)0x75efd640afd2103c = t517;

    // 0x19806e17f63acb02: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t518;
    *(uint8_t*)0x75efd640afd2103c = t518;

    // 0x19806e17f63acb04: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t519;
    *(uint8_t*)0x75efd640afd2103c = t519;

    // 0x19806e17f63acb06: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t520;
    *(uint8_t*)0x75efd640afd2103c = t520;

    // 0x19806e17f63acb08: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t521;
    *(uint8_t*)0x75efd640afd2103c = t521;

    // 0x19806e17f63acb0a: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t522;
    *(uint8_t*)0x75efd640afd2103c = t522;

    // 0x19806e17f63acb0c: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t523;
    *(uint8_t*)0x75efd640afd2103c = t523;

    // 0x19806e17f63acb0e: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t524;
    *(uint8_t*)0x75efd640afd2103c = t524;

    // 0x19806e17f63acb10: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t525;
    *(uint8_t*)0x75efd640afd2103c = t525;

    // 0x19806e17f63acb12: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t526;
    *(uint8_t*)0x75efd640afd2103c = t526;

    // 0x19806e17f63acb14: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t527;
    *(uint8_t*)0x75efd640afd2103c = t527;

    // 0x19806e17f63acb16: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t528;
    *(uint8_t*)0x75efd640afd2103c = t528;

    // 0x19806e17f63acb18: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t529;
    *(uint8_t*)0x75efd640afd2103c = t529;

    // 0x19806e17f63acb1a: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t530;
    *(uint8_t*)0x75efd640afd2103c = t530;

    // 0x19806e17f63acb1c: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t531;
    *(uint8_t*)0x75efd640afd2103c = t531;

    // 0x19806e17f63acb1e: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t532;
    *(uint8_t*)0x75efd640afd2103c = t532;

    // 0x19806e17f63acb20: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t533;
    *(uint8_t*)0x75efd640afd2103c = t533;

    // 0x19806e17f63acb22: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t534;
    *(uint8_t*)0x75efd640afd2103c = t534;

    // 0x19806e17f63acb24: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t535;
    *(uint8_t*)0x75efd640afd2103c = t535;

    // 0x19806e17f63acb26: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t536;
    *(uint8_t*)0x75efd640afd2103c = t536;

    // 0x19806e17f63acb28: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t537;
    *(uint8_t*)0x75efd640afd2103c = t537;

    // 0x19806e17f63acb2a: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t538;
    *(uint8_t*)0x75efd640afd2103c = t538;

    // 0x19806e17f63acb2c: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t539;
    *(uint8_t*)0x75efd640afd2103c = t539;

    // 0x19806e17f63acb2e: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t540;
    *(uint8_t*)0x75efd640afd2103c = t540;

    // 0x19806e17f63acb30: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t541;
    *(uint8_t*)0x75efd640afd2103c = t541;

    // 0x19806e17f63acb32: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t542;
    *(uint8_t*)0x75efd640afd2103c = t542;

    // 0x19806e17f63acb34: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t543;
    *(uint8_t*)0x75efd640afd2103c = t543;

    // 0x19806e17f63acb36: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t544;
    *(uint8_t*)0x75efd640afd2103c = t544;

    // 0x19806e17f63acb38: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t545;
    *(uint8_t*)0x75efd640afd2103c = t545;

    // 0x19806e17f63acb3a: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t546;
    *(uint8_t*)0x75efd640afd2103c = t546;

    // 0x19806e17f63acb3c: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t547;
    *(uint8_t*)0x75efd640afd2103c = t547;

    // 0x19806e17f63acb3e: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t548;
    *(uint8_t*)0x75efd640afd2103c = t548;

    // 0x19806e17f63acb40: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t549;
    *(uint8_t*)0x75efd640afd2103c = t549;

    // 0x19806e17f63acb42: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t550;
    *(uint8_t*)0x75efd640afd2103c = t550;

    // 0x19806e17f63acb44: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t551;
    *(uint8_t*)0x75efd640afd2103c = t551;

    // 0x19806e17f63acb46: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t552;
    *(uint8_t*)0x75efd640afd2103c = t552;

    // 0x19806e17f63acb48: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t553;
    *(uint8_t*)0x75efd640afd2103c = t553;

    // 0x19806e17f63acb4a: add byte ptr [rax], al
    *(uint8_t*)0x75efd640afd2103c = t554;
    *(uint8_t*)0x75efd640afd2103c = t554;
```
