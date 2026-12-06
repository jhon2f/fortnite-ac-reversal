# Devirtualized pseudocode — chain driver_14043f22b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f22b` |
| seed | `0x95d5874ada2efbd9` |
| insns_emulated | `4000` |
| expected_insns | `9393` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1416759e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3616 |
| raw mem_writes | 2418 |
| stmts after lifting | 6034 |
| constant-only writes before fold | 4473 |
| constant-only writes after fold  | 4473 |
| byte-stores coalesced | 262 |
| stmts killed by DCE | 3209 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb9bbf2b5d824f7e2
   rdx = 0x25bfa56c8ba62d4
   r12 = 0x536c607eef04257d
   r13 = 0x7fff001ff050
   rsp = 0x7fff001feae0
   rip = 0x1416759e7
```

## CSE common sub-expressions

```
    t1 = (v3354 - v3352)
    t2 = (v3394 & v2824)
    t3 = (0x10 + v3352)
    t4 = (v3403 & v2824)
    t5 = (v3440 - v3436)
    t6 = (v3478 >> 0x22)
    t7 = zext<?>(v3495)
    t8 = (v3496 << 0x22)
    t9 = (v3504 | v3405)
   t10 = (v3442 - v3531)
   t11 = (v3548 + v3540)
   t12 = (v2893 - v3511)
   t13 = (v3531 + v3436)
   t14 = (v3627 ^ v3625)
   t15 = (v3631 * v3625)
   t16 = (v3642 >> 0x3c)
   t17 = (v3651 >> 0x20)
   t18 = (v3653 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t19 = (v3669 ^ v3667)
   t20 = (v3671 * v3667)
   t21 = (v3682 >> 0x3c)
   t22 = (v3691 >> 0x20)
   t23 = (v3693 >> (zext<64>(extract<7:0>(v3684)) & 0x3f))
   t24 = (v3660 ^ v3638)
   t25 = (v3707 * v3625)
   t26 = (v3700 ^ v3678)
   t27 = (v3718 * v3667)
   t28 = (v3714 ^ v3725)
   t29 = (v3736 + v3729)
   t30 = (v3748 ^ v3746)
   t31 = (v3750 * v3746)
   t32 = (v3761 >> 0x3c)
   t33 = (v3770 >> 0x20)
   t34 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t35 = (v3779 ^ v3757)
   t36 = (v3786 * v3746)
   t37 = (v3793 ^ v3725)
   t38 = (v3804 ^ v3797)
   t39 = (v3815 ^ v3813)
   t40 = (v3828 * v3813)
   t41 = (v3839 >> 0x3c)
   t42 = (v3848 >> 0x20)
   t43 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t44 = (v3857 ^ v3835)
   t45 = (v3864 * v3813)
   t46 = (v3871 ^ v3725)
   t47 = (v3882 ^ v3875)
   t48 = (v3884 | v3806)
   t49 = concat(0x0, ((v3903 == 1) ? 0x1 : 0x0))
   t50 = (v3909 ^ v3907)
   t51 = (v3911 * v3907)
   t52 = (v3922 >> 0x3c)
   t53 = (v3931 >> 0x20)
   t54 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t55 = (v3940 ^ v3918)
   t56 = (v3947 * v3907)
   t57 = (v3954 ^ v3725)
   t58 = concat(0x0, ((v3973 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3979)
   t60 = (v3980 * v3738)
   t61 = (v4121 - v3991)
   t62 = (v4123 + v4142)
   t63 = (v4165 + v3991)
   t64 = (v4444 - v4462)
   t65 = (v4478 + v4470)
   t66 = (v4514 ^ v4512)
   t67 = (v4516 * v4512)
   t68 = (v4527 >> 0x3c)
   t69 = (v4536 >> 0x20)
   t70 = (v4538 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
   t71 = (v4545 ^ v4523)
   t72 = (v4564 * v4512)
   t73 = (v4577 ^ v4575)
   t74 = (v4579 * v4575)
   t75 = (v4590 >> 0x3c)
   t76 = (v4599 >> 0x20)
   t77 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t78 = (v4608 ^ v4586)
   t79 = (v4615 * v4575)
   t80 = (v4639 - v4556)
   t81 = (v4571 ^ v4622)
   t82 = (v4689 ^ v4687)
   t83 = (v4691 * v4687)
   t84 = (v4702 >> 0x3c)
   t85 = (v4711 >> 0x20)
   t86 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t87 = (v4720 ^ v4698)
   t88 = (v4727 * v4687)
   t89 = (v4734 ^ v4622)
   t90 = (v4761 ^ v4759)
   t91 = (v4774 * v4759)
   t92 = (v4785 >> 0x3c)
   t93 = (v4794 >> 0x20)
   t94 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t95 = (v4803 ^ v4781)
   t96 = (v4810 * v4759)
   t97 = (v4817 ^ v4622)
   t98 = (v4510 ^ v4846)
   t99 = (v4848 * v4846)
  t100 = (v4859 >> 0x3c)
  t101 = (v4868 >> 0x20)
  t102 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
  t103 = (v4877 ^ v4855)
  t104 = (v5016 * v4846)
  t105 = (v5023 ^ v4622)
  t106 = (v5045 - v4556)
  t107 = (v5065 ^ v5063)
  t108 = (v5067 * v5063)
  t109 = (v5078 >> 0x3c)
  t110 = (v5087 >> 0x20)
  t111 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t112 = (v5103 + v5055)
  t113 = (v5096 ^ v5074)
  t114 = (v5113 * v5063)
  t115 = (v5126 ^ v5124)
  t116 = (v5128 * v5124)
  t117 = (v5139 >> 0x3c)
  t118 = (v5148 >> 0x20)
  t119 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
  t120 = (v5157 ^ v5135)
  t121 = (v5164 * v5124)
  t122 = (v5171 ^ v5120)
  t123 = (v5184 ^ v5182)
  t124 = (v5186 * v5182)
  t125 = (v5197 >> 0x3c)
  t126 = (v5206 >> 0x20)
  t127 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
  t128 = (v5222 ^ v5175)
  t129 = (v5215 ^ v5193)
  t130 = (v5231 * v5182)
  t131 = (v5238 ^ v5120)
  t132 = (v5249 ^ v5242)
  t133 = (v5251 | v5224)
  t134 = (v5267 ^ v5265)
  t135 = (v5269 * v5265)
  t136 = (v5280 >> 0x3c)
  t137 = (v5289 >> 0x20)
  t138 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t139 = (v5298 ^ v5276)
  t140 = (v5305 * v5265)
  t141 = (v5312 ^ v5120)
  t142 = (v5323 ^ v5316)
  t143 = concat(0x6c72bb76ccc749, ((v4753 == 1) ? 0x1 : 0x0))
  t144 = concat(0x6c72bb76ccc749, (((v4753 == 1) ? 0x1 : 0x0) & ((v4681 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x6c72bb76ccc749, ((((v4753 == 1) ? 0x1 : 0x0) & ((v4681 == 1) ? 0x1 : 0x0)) & ((v4836 == 1) ? 0x1 : 0x0)))
  t146 = zext<?>(v5349)
  t147 = (v5397 - v5389)
  t148 = (v5325 | v5258)
  t149 = concat(0x0, ((v5425 == 1) ? 0x1 : 0x0))
  t150 = (v3352 ^ v5520)
  t151 = (v5522 * v5520)
  t152 = (v5533 >> 0x3c)
  t153 = (v5542 >> 0x20)
  t154 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
  t155 = (v5551 ^ v5529)
  t156 = (v5558 * v5520)
  t157 = (v5565 ^ v5120)
  t158 = (v5569 - v4556)
  t159 = (v5608 + v5600)
  t160 = (v5389 + v4884)
  t161 = (v5626 + v5656)
  t162 = (v5698 - v5705)
  t163 = (v5715 + v5707)
  t164 = concat(0x0, ((v4681 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((v4681 == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, ((((v4681 == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) & ((v4753 == 1) ? 0x1 : 0x0)))
  t167 = zext<?>(v18574)
  t168 = (v18728 * v18730)
  t169 = (v18764 * v18760)
  t170 = (v18766 + v18732)
  t171 = (v18778 * v18760)
  t172 = (v18786 * v18730)
  t173 = (v18730 * v18784)
  t174 = (v18788 + v18780)
  t175 = (v18792 + v4923)
  t176 = (v18804 + v18780)
  t177 = (v21670 - v21672)
  t178 = (v21709 + v21672)
  t179 = (v21742 - v21709)
  t180 = (v21774 - v21776)
  t181 = (v21800 + v21776)
  t182 = (v21732 - v22090)
  t183 = (v22763 + v5027)
  t184 = (v22801 + v22793)
  t185 = (v22755 + v3991)
  t186 = (v22959 + v5666)
  t187 = (v23574 - v23572)
  t188 = (v23614 & v23044)
  t189 = (0x10 + v23572)
  t190 = (v23623 & v23044)
  t191 = (v23660 - v23656)
  t192 = (v23698 >> 0x22)
  t193 = zext<?>(v23715)
  t194 = (v23716 << 0x22)
  t195 = (v23724 | v23625)
  t196 = (v23662 - v23751)
  t197 = (v23768 + v23760)
  t198 = (v23113 - v23731)
  t199 = (v23751 + v23656)
  t200 = (v23805 + v23801)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v3436)
  t286 = extract<55:48>(v3436)
  t287 = extract<47:40>(v3436)
  t288 = extract<39:32>(v3436)
  t289 = extract<31:24>(v3436)
  t290 = extract<23:16>(v3436)
  t291 = extract<15:8>(v3436)
  t292 = (v3405 - v3396)
  t293 = (extract<31:0>(v3480) + zext<?>(v3489))
  t294 = extract<63:56>(v3511)
  t295 = extract<55:48>(v3511)
  t296 = extract<47:40>(v3511)
  t297 = extract<39:32>(v3511)
  t298 = extract<31:24>(v3511)
  t299 = extract<23:16>(v3511)
  t300 = extract<15:8>(v3511)
  t301 = extract<63:56>(v3593)
  t302 = extract<55:48>(v3593)
  t303 = extract<47:40>(v3593)
  t304 = extract<39:32>(v3593)
  t305 = extract<31:24>(v3593)
  t306 = extract<23:16>(v3593)
  t307 = extract<15:8>(v3593)
  t308 = extract<63:56>(v3629)
  t309 = extract<55:48>(v3629)
  t310 = extract<47:40>(v3629)
  t311 = extract<39:32>(v3629)
  t312 = extract<31:24>(v3629)
  t313 = extract<23:16>(v3629)
  t314 = extract<15:8>(v3629)
  t315 = (v3958 - v3965)
  t316 = (extract<31:0>(v3977) & extract<31:0>(v3905))
  t317 = extract<63:56>(v3991)
  t318 = extract<55:48>(v3991)
  t319 = extract<47:40>(v3991)
  t320 = extract<39:32>(v3991)
  t321 = extract<31:24>(v3991)
  t322 = extract<23:16>(v3991)
  t323 = extract<15:8>(v3991)
  t324 = (v4666 - v4673)
  t325 = (v4738 - v4745)
  t326 = extract<63:56>(v4510)
  t327 = extract<55:48>(v4510)
  t328 = extract<47:40>(v4510)
  t329 = extract<39:32>(v4510)
  t330 = extract<31:24>(v4510)
  t331 = extract<23:16>(v4510)
  t332 = extract<15:8>(v4510)
  t333 = (v4821 - v4828)
  t334 = extract<63:56>(v4923)
  t335 = extract<55:48>(v4923)
  t336 = extract<47:40>(v4923)
  t337 = extract<39:32>(v4923)
  t338 = extract<31:24>(v4923)
  t339 = extract<23:16>(v4923)
  t340 = extract<15:8>(v4923)
  t341 = extract<63:56>(v4962)
  t342 = extract<55:48>(v4962)
  t343 = extract<47:40>(v4962)
  t344 = extract<39:32>(v4962)
  t345 = extract<31:24>(v4962)
  t346 = extract<23:16>(v4962)
  t347 = extract<15:8>(v4962)
  t348 = extract<63:56>(v5027)
  t349 = extract<55:48>(v5027)
  t350 = extract<47:40>(v5027)
  t351 = extract<39:32>(v5027)
  t352 = extract<31:24>(v5027)
  t353 = extract<23:16>(v5027)
  t354 = extract<15:8>(v5027)
  t355 = ((((v4753 == 1) ? 0x1 : 0x0) & ((v4681 == 1) ? 0x1 : 0x0)) & ((v4836 == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v5348)
  t357 = extract<63:56>(v5666)
  t358 = extract<55:48>(v5666)
  t359 = extract<47:40>(v5666)
  t360 = extract<39:32>(v5666)
  t361 = extract<31:24>(v5666)
  t362 = extract<23:16>(v5666)
  t363 = extract<15:8>(v5666)
  t364 = extract<63:56>(v5747)
  t365 = extract<55:48>(v5747)
  t366 = extract<47:40>(v5747)
  t367 = extract<39:32>(v5747)
  t368 = extract<31:24>(v5747)
  t369 = extract<23:16>(v5747)
  t370 = extract<15:8>(v5747)
  t371 = ((((v4681 == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) & ((v4753 == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v18573)
  t373 = extract<63:56>(v18868)
  t374 = extract<55:48>(v18868)
  t375 = extract<47:40>(v18868)
  t376 = extract<39:32>(v18868)
  t377 = extract<31:24>(v18868)
  t378 = extract<23:16>(v18868)
  t379 = extract<15:8>(v18868)
  t380 = extract<63:56>(v21323)
  t381 = extract<55:48>(v21323)
  t382 = extract<47:40>(v21323)
  t383 = extract<39:32>(v21323)
  t384 = extract<31:24>(v21323)
  t385 = extract<23:16>(v21323)
  t386 = extract<15:8>(v21323)
  t387 = extract<63:56>(v21336)
  t388 = extract<55:48>(v21336)
  t389 = extract<47:40>(v21336)
  t390 = extract<39:32>(v21336)
  t391 = extract<31:24>(v21336)
  t392 = extract<23:16>(v21336)
  t393 = extract<15:8>(v21336)
  t394 = extract<63:56>(v21375)
  t395 = extract<55:48>(v21375)
  t396 = extract<47:40>(v21375)
  t397 = extract<39:32>(v21375)
  t398 = extract<31:24>(v21375)
  t399 = extract<23:16>(v21375)
  t400 = extract<15:8>(v21375)
  t401 = extract<63:56>(v21766)
  t402 = extract<55:48>(v21766)
  t403 = extract<47:40>(v21766)
  t404 = extract<39:32>(v21766)
  t405 = extract<31:24>(v21766)
  t406 = extract<23:16>(v21766)
  t407 = extract<15:8>(v21766)
  t408 = extract<63:56>(v21804)
  t409 = extract<55:48>(v21804)
  t410 = extract<47:40>(v21804)
  t411 = extract<39:32>(v21804)
  t412 = extract<31:24>(v21804)
  t413 = extract<23:16>(v21804)
  t414 = extract<15:8>(v21804)
  t415 = extract<63:56>(v22104)
  t416 = extract<55:48>(v22104)
  t417 = extract<47:40>(v22104)
  t418 = extract<39:32>(v22104)
  t419 = extract<31:24>(v22104)
  t420 = extract<23:16>(v22104)
  t421 = extract<15:8>(v22104)
  t422 = extract<63:56>(v22852)
  t423 = extract<55:48>(v22852)
  t424 = extract<47:40>(v22852)
  t425 = extract<39:32>(v22852)
  t426 = extract<31:24>(v22852)
  t427 = extract<23:16>(v22852)
  t428 = extract<15:8>(v22852)
  t429 = extract<63:56>(v22985)
  t430 = extract<55:48>(v22985)
  t431 = extract<47:40>(v22985)
  t432 = extract<39:32>(v22985)
  t433 = extract<31:24>(v22985)
  t434 = extract<23:16>(v22985)
  t435 = extract<15:8>(v22985)
  t436 = extract<63:56>(v23641)
  t437 = extract<55:48>(v23641)
  t438 = extract<47:40>(v23641)
  t439 = extract<39:32>(v23641)
  t440 = extract<31:24>(v23641)
  t441 = extract<23:16>(v23641)
  t442 = extract<15:8>(v23641)
  t443 = extract<63:56>(v23656)
  t444 = extract<55:48>(v23656)
  t445 = extract<47:40>(v23656)
  t446 = extract<39:32>(v23656)
  t447 = extract<31:24>(v23656)
  t448 = extract<23:16>(v23656)
  t449 = extract<15:8>(v23656)
  t450 = extract<63:56>(v23683)
  t451 = extract<55:48>(v23683)
  t452 = extract<47:40>(v23683)
  t453 = extract<39:32>(v23683)
  t454 = extract<31:24>(v23683)
  t455 = extract<23:16>(v23683)
  t456 = extract<15:8>(v23683)
  t457 = (v23625 - v23616)
  t458 = (extract<31:0>(v23700) + zext<?>(v23709))
  t459 = extract<63:56>(v23731)
  t460 = extract<55:48>(v23731)
  t461 = extract<47:40>(v23731)
  t462 = extract<39:32>(v23731)
  t463 = extract<31:24>(v23731)
  t464 = extract<23:16>(v23731)
  t465 = extract<15:8>(v23731)
  t466 = extract<63:56>(v23786)
  t467 = extract<55:48>(v23786)
  t468 = extract<47:40>(v23786)
  t469 = extract<39:32>(v23786)
  t470 = extract<31:24>(v23786)
  t471 = extract<23:16>(v23786)
  t472 = extract<15:8>(v23786)
  t473 = extract<63:56>(v23813)
  t474 = extract<55:48>(v23813)
  t475 = extract<47:40>(v23813)
  t476 = extract<39:32>(v23813)
  t477 = extract<31:24>(v23813)
  t478 = extract<23:16>(v23813)
  t479 = extract<15:8>(v23813)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d00865: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141675753: mov rbp, rsp
    rbp = v2770;

    // 0x14167575d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14167577e: mov rbx, rdx
    rbx = v2796;

    // 0x141675781: mov r8, rdx
    r8 = v2796;

    // 0x1416757a7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1416757db: mov rsi, r14
    rsi = v2893;

    // 0x1416757e1: imul rsi, rdx
    rsi = v2897;

    // 0x1416757e9: mov r11, rdx
    r11 = v2891;

    // 0x141675823: mov r15, rsi
    r15 = v2976;

    // 0x141675840: mov r9, rdi
    r9 = v2865;

    // 0x141675843: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14167587a: add rsi, rdi
    rsi = v3047;

    // 0x1416758ae: mov rsi, r14
    rsi = v2893;

    // 0x1416758b4: imul rsi, r11
    rsi = v3160;

    // 0x1416758e5: mov rsi, r14
    rsi = v2893;

    // 0x1416758eb: imul rsi, r11
    rsi = v3250;

    // 0x141675913: mov rdx, r14
    rdx = v2893;

    // 0x141675919: imul rdx, r11
    rdx = v3327;

    // 0x141675921: mov r8, r11
    r8 = v2920;

    // 0x141675924: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14167592c: mov rdx, r14
    rdx = v2893;

    // 0x14167592f: sub rdx, r15
    rdx = t1;

    // 0x141675932: mov r10, rdx
    r10 = v3356;

    // 0x14167594d: mov rdx, r15
    rdx = v3352;

    // 0x141675950: and rdx, rax
    rdx = t2;

    // 0x141675953: lea rsi, [r15 + 0x10]
    rsi = t3;

    // 0x141675957: and rsi, rax
    rsi = t4;

    // 0x14167596b: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141675973: mov r11, r12
    r11 = v2673;

    // 0x141675976: mov rcx, r14
    rcx = v2893;

    // 0x141675979: sub rcx, rdi
    rcx = t5;

    // 0x141675983: mov r10, rax
    r10 = v3419;

    // 0x14167598e: mov r10, r15
    r10 = v3352;

    // 0x141675991: shr r10, 0x22
    r10 = t6;

    // 0x141675998: adc r10d, 0
    r10 = t7;

    // 0x14167599c: shl r10, 0x22
    r10 = t8;

    // 0x1416759a0: or r10, rsi
    r10 = t9;

    // 0x1416759b4: mov r12, r9
    r12 = v3004;

    // 0x1416759b7: sub rcx, rsi
    rcx = t10;

    // 0x1416759c4: add rdx, rcx
    rdx = t11;

    // 0x1416759c7: sub r14, r10
    r14 = t12;

    // 0x1416759d6: add rsi, rdi
    rsi = t13;

    // 0x1416759d9: add rsi, rdx
    rsi = v3585;

    // 0x1416759e3: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x1416759f8: mov rdi, rax
    rdi = v3612;

    // 0x1416759fb: mov r10, rax
    r10 = v3612;

    // 0x1416759fe: xor rdi, rdx
    rdi = t14;

    // 0x141675a01: imul rdi, rdx
    rdi = t15;

    // 0x141675a05: mov rcx, rdi
    rcx = v3638;

    // 0x141675a08: shr rcx, 0x3c
    rcx = t16;

    // 0x141675a0c: mov rsi, rdi
    rsi = v3638;

    // 0x141675a0f: shr rsi, 0x20
    rsi = t17;

    // 0x141675a13: shr rsi, cl
    rsi = t18;

    // 0x141675a20: mov rbx, rax
    rbx = v3612;

    // 0x141675a23: xor rbx, r9
    rbx = t19;

    // 0x141675a26: imul rbx, r9
    rbx = t20;

    // 0x141675a2a: mov rcx, rbx
    rcx = v3678;

    // 0x141675a2d: shr rcx, 0x3c
    rcx = t21;

    // 0x141675a31: mov rax, rbx
    rax = v3678;

    // 0x141675a34: shr rax, 0x20
    rax = t22;

    // 0x141675a38: shr rax, cl
    rax = t23;

    // 0x141675a3b: xor rsi, rdi
    rsi = t24;

    // 0x141675a3e: imul rsi, rdx
    rsi = t25;

    // 0x141675a42: xor rax, rbx
    rax = t26;

    // 0x141675a45: imul rax, r9
    rax = t27;

    // 0x141675a49: xor rsi, rax
    rsi = t28;

    // 0x141675a56: add rdx, rsi
    rdx = t29;

    // 0x141675a63: mov rdi, r10
    rdi = v3629;

    // 0x141675a66: xor rdi, rsi
    rdi = t30;

    // 0x141675a69: imul rdi, rsi
    rdi = t31;

    // 0x141675a6d: mov rcx, rdi
    rcx = v3757;

    // 0x141675a70: shr rcx, 0x3c
    rcx = t32;

    // 0x141675a74: mov r9, rdi
    r9 = v3757;

    // 0x141675a77: shr r9, 0x20
    r9 = t33;

    // 0x141675a7b: shr r9, cl
    r9 = t34;

    // 0x141675a7e: xor r9, rdi
    r9 = t35;

    // 0x141675a81: imul r9, rsi
    r9 = t36;

    // 0x141675a85: xor r9, rax
    r9 = t37;

    // 0x141675a92: xor rdi, r9
    rdi = t38;

    // 0x141675a9f: mov r9, r10
    r9 = v3629;

    // 0x141675aa9: xor r9, rsi
    r9 = t39;

    // 0x141675aac: imul r9, rsi
    r9 = t40;

    // 0x141675ab0: mov rcx, r9
    rcx = v3835;

    // 0x141675ab3: shr rcx, 0x3c
    rcx = t41;

    // 0x141675ab7: mov rbx, r9
    rbx = v3835;

    // 0x141675aba: shr rbx, 0x20
    rbx = t42;

    // 0x141675abe: shr rbx, cl
    rbx = t43;

    // 0x141675ac1: xor rbx, r9
    rbx = t44;

    // 0x141675ac4: imul rbx, rsi
    rbx = t45;

    // 0x141675ac8: xor rbx, rax
    rbx = t46;

    // 0x141675ad5: xor rcx, rbx
    rcx = t47;

    // 0x141675ada: or rcx, rdi
    rcx = t48;

    // 0x141675add: sete sil
    rsi = t49;

    // 0x141675aeb: mov r9, r10
    r9 = v3629;

    // 0x141675aee: xor r9, rdi
    r9 = t50;

    // 0x141675af1: imul r9, rdi
    r9 = t51;

    // 0x141675af5: mov rcx, r9
    rcx = v3918;

    // 0x141675af8: shr rcx, 0x3c
    rcx = t52;

    // 0x141675afc: mov rbx, r9
    rbx = v3918;

    // 0x141675aff: shr rbx, 0x20
    rbx = t53;

    // 0x141675b03: shr rbx, cl
    rbx = t54;

    // 0x141675b06: xor rbx, r9
    rbx = t55;

    // 0x141675b09: imul rbx, rdi
    rbx = t56;

    // 0x141675b0d: xor rbx, rax
    rbx = t57;

    // 0x141675b22: sete al
    rax = t58;

    // 0x141675b25: and eax, esi
    rax = t59;

    // 0x141675b27: imul rax, rdx
    rax = t60;

    // 0x141675b2b: mov r10, rax
    r10 = v3987;

    // 0x141675b2e: mov r11, qword ptr [r11 + 0xf0]
    r11 = v2406;

    // 0x141675b3f: mov rdx, r11
    rdx = v3993;

    // 0x141675b42: xor rdx, rax
    rdx = v3995;

    // 0x141675b49: mov rcx, rdx
    rcx = v4006;

    // 0x141675b50: mov rsi, rdx
    rsi = v4006;

    // 0x141675b67: mov r9, r11
    r9 = v3993;

    // 0x141675b6a: xor r9, rdi
    r9 = v4042;

    // 0x141675b71: mov rcx, r9
    rcx = v4053;

    // 0x141675b78: mov rdx, r9
    rdx = v4053;

    // 0x141675b8d: mov rbx, r8
    rbx = v3350;

    // 0x141675b99: mov r14, r12
    r14 = v3538;

    // 0x141675ba9: sub r8, r10
    r8 = t61;

    // 0x141675bb8: add r8, rdi
    r8 = t62;

    // 0x141675bc5: imul r8, rax
    r8 = v4144;

    // 0x141675beb: mov rdi, r11
    rdi = v3993;

    // 0x141675bee: xor rdi, rsi
    rdi = v4192;

    // 0x141675bf5: mov rcx, rdi
    rcx = v4203;

    // 0x141675bfc: mov r9, rdi
    r9 = v4203;

    // 0x141675c33: mov rdi, r11
    rdi = v3993;

    // 0x141675c3d: xor rdi, rsi
    rdi = v4280;

    // 0x141675c44: mov rcx, rdi
    rcx = v4302;

    // 0x141675c4b: mov r9, rdi
    r9 = v4302;

    // 0x141675c89: mov rax, r11
    rax = v3993;

    // 0x141675c8c: xor rax, rdi
    rax = v4393;

    // 0x141675c93: mov rcx, rax
    rcx = v4404;

    // 0x141675c9a: mov r9, rax
    r9 = v4404;

    // 0x141675cb5: add r8, r10
    r8 = t63;

    // 0x141675cb8: sub r9, r8
    r9 = t64;

    // 0x141675cc5: add r11, r9
    r11 = t65;

    // 0x141675cd5: mov r12, qword ptr [rbp - 0x180]
    r12 = v3438;

    // 0x141675cdc: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x141675ceb: mov r9, r10
    r9 = v4510;

    // 0x141675cee: xor r9, rsi
    r9 = t66;

    // 0x141675cf1: imul r9, rsi
    r9 = t67;

    // 0x141675cf5: mov rcx, r9
    rcx = v4523;

    // 0x141675cf8: shr rcx, 0x3c
    rcx = t68;

    // 0x141675cfc: mov rdx, r9
    rdx = v4523;

    // 0x141675cff: shr rdx, 0x20
    rdx = t69;

    // 0x141675d03: shr rdx, cl
    rdx = t70;

    // 0x141675d0a: add r11, r8
    r11 = v4462;

    // 0x141675d0d: xor rdx, r9
    rdx = t71;

    // 0x141675d10: imul rdx, rsi
    rdx = t72;

    // 0x141675d1e: mov r9, r10
    r9 = v4510;

    // 0x141675d21: xor r9, rsi
    r9 = t73;

    // 0x141675d24: imul r9, rsi
    r9 = t74;

    // 0x141675d28: mov rcx, r9
    rcx = v4586;

    // 0x141675d2b: shr rcx, 0x3c
    rcx = t75;

    // 0x141675d2f: mov rdi, r9
    rdi = v4586;

    // 0x141675d32: shr rdi, 0x20
    rdi = t76;

    // 0x141675d36: shr rdi, cl
    rdi = t77;

    // 0x141675d39: xor rdi, r9
    rdi = t78;

    // 0x141675d3c: imul rdi, rsi
    rdi = t79;

    // 0x141675d48: mov rbx, r14
    rbx = v4112;

    // 0x141675d55: sub r14, r11
    r14 = t80;

    // 0x141675d66: xor rdx, rdi
    rdx = t81;

    // 0x141675d84: mov rax, r10
    rax = v4510;

    // 0x141675d87: xor rax, rdx
    rax = t82;

    // 0x141675d8a: imul rax, rdx
    rax = t83;

    // 0x141675d8e: mov rcx, rax
    rcx = v4698;

    // 0x141675d91: shr rcx, 0x3c
    rcx = t84;

    // 0x141675d95: mov rsi, rax
    rsi = v4698;

    // 0x141675d98: shr rsi, 0x20
    rsi = t85;

    // 0x141675d9c: shr rsi, cl
    rsi = t86;

    // 0x141675d9f: xor rsi, rax
    rsi = t87;

    // 0x141675da2: imul rsi, rdx
    rsi = t88;

    // 0x141675da6: xor rsi, rdi
    rsi = t89;

    // 0x141675dc4: mov rdx, r10
    rdx = v4510;

    // 0x141675dce: xor rdx, rax
    rdx = t90;

    // 0x141675dd1: imul rdx, rax
    rdx = t91;

    // 0x141675dd5: mov rcx, rdx
    rcx = v4781;

    // 0x141675dd8: shr rcx, 0x3c
    rcx = t92;

    // 0x141675ddc: mov rsi, rdx
    rsi = v4781;

    // 0x141675ddf: shr rsi, 0x20
    rsi = t93;

    // 0x141675de3: shr rsi, cl
    rsi = t94;

    // 0x141675de6: xor rsi, rdx
    rsi = t95;

    // 0x141675de9: imul rsi, rax
    rsi = t96;

    // 0x141675ded: xor rsi, rdi
    rsi = t97;

    // 0x141675dfd: mov rax, qword ptr [rbp - 0x28]
    rax = v2905;

    // 0x141675e13: xor r10, rax
    r10 = t98;

    // 0x141675e16: imul r10, rax
    r10 = t99;

    // 0x141675e1a: mov rcx, r10
    rcx = v4855;

    // 0x141675e1d: shr rcx, 0x3c
    rcx = t100;

    // 0x141675e21: mov r8, r10
    r8 = v4855;

    // 0x141675e24: shr r8, 0x20
    r8 = t101;

    // 0x141675e28: shr r8, cl
    r8 = t102;

    // 0x141675e2b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141675e48: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141675e75: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141675ea2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3070;

    // 0x141675ea9: mov r9, qword ptr [rbp - 0x118]
    r9 = v3089;

    // 0x141675eb4: xor r8, r10
    r8 = t103;

    // 0x141675eb7: imul r8, rax
    r8 = t104;

    // 0x141675ebb: xor r8, rdi
    r8 = t105;

    // 0x141675ec5: mov rax, r8
    rax = v5027;

    // 0x141675ec8: sub rax, r11
    rax = t106;

    // 0x141675ecb: sub rax, r14
    rax = v5047;

    // 0x141675ed8: mov rdi, r15
    rdi = v3352;

    // 0x141675edb: xor rdi, rdx
    rdi = t107;

    // 0x141675ede: imul rdi, rdx
    rdi = t108;

    // 0x141675ee2: mov rcx, rdi
    rcx = v5074;

    // 0x141675ee5: shr rcx, 0x3c
    rcx = t109;

    // 0x141675ee9: mov rsi, rdi
    rsi = v5074;

    // 0x141675eec: shr rsi, 0x20
    rsi = t110;

    // 0x141675ef0: shr rsi, cl
    rsi = t111;

    // 0x141675efd: add r10, rax
    r10 = t112;

    // 0x141675f00: xor rsi, rdi
    rsi = t113;

    // 0x141675f03: imul rsi, rdx
    rsi = t114;

    // 0x141675f11: mov rdi, r15
    rdi = v3352;

    // 0x141675f14: xor rdi, rdx
    rdi = t115;

    // 0x141675f17: imul rdi, rdx
    rdi = t116;

    // 0x141675f1b: mov rcx, rdi
    rcx = v5135;

    // 0x141675f1e: shr rcx, 0x3c
    rcx = t117;

    // 0x141675f22: mov rax, rdi
    rax = v5135;

    // 0x141675f25: shr rax, 0x20
    rax = t118;

    // 0x141675f29: shr rax, cl
    rax = t119;

    // 0x141675f2c: xor rax, rdi
    rax = t120;

    // 0x141675f2f: imul rax, rdx
    rax = t121;

    // 0x141675f33: xor rax, rsi
    rax = t122;

    // 0x141675f40: mov r13, r15
    r13 = v3352;

    // 0x141675f43: xor r13, rdx
    r13 = t123;

    // 0x141675f46: imul r13, rdx
    r13 = t124;

    // 0x141675f4a: mov rcx, r13
    rcx = v5193;

    // 0x141675f4d: shr rcx, 0x3c
    rcx = t125;

    // 0x141675f51: mov rdi, r13
    rdi = v5193;

    // 0x141675f54: shr rdi, 0x20
    rdi = t126;

    // 0x141675f58: shr rdi, cl
    rdi = t127;

    // 0x141675f65: xor rcx, rax
    rcx = t128;

    // 0x141675f68: xor rdi, r13
    rdi = t129;

    // 0x141675f6b: imul rdi, rdx
    rdi = t130;

    // 0x141675f6f: xor rdi, rsi
    rdi = t131;

    // 0x141675f7c: xor rax, rdi
    rax = t132;

    // 0x141675f7f: or rax, rcx
    rax = t133;

    // 0x141675f8c: mov rdi, r15
    rdi = v3352;

    // 0x141675f8f: xor rdi, rdx
    rdi = t134;

    // 0x141675f92: imul rdi, rdx
    rdi = t135;

    // 0x141675f96: mov rcx, rdi
    rcx = v5276;

    // 0x141675f99: shr rcx, 0x3c
    rcx = t136;

    // 0x141675f9d: mov r13, rdi
    r13 = v5276;

    // 0x141675fa0: shr r13, 0x20
    r13 = t137;

    // 0x141675fa4: shr r13, cl
    r13 = t138;

    // 0x141675fa7: xor r13, rdi
    r13 = t139;

    // 0x141675faa: imul r13, rdx
    r13 = t140;

    // 0x141675fae: xor r13, rsi
    r13 = t141;

    // 0x141675fbb: xor rcx, r13
    rcx = t142;

    // 0x141675fbe: mov dl, byte ptr [rbp - 0x70]
    rdx = t143;

    // 0x141675fc1: and dl, byte ptr [rbp - 0x78]
    rdx = t144;

    // 0x141675fc4: and dl, byte ptr [rbp - 0x28]
    rdx = t145;

    // 0x141675fc7: movzx edx, dl
    rdx = t146;

    // 0x141675fd8: mov r9, qword ptr [rbp - 0x68]
    r9 = v2939;

    // 0x141675fe2: mov r12, rbx
    r12 = v4637;

    // 0x141675fe9: add r13, r11
    r13 = v4556;

    // 0x141675ff6: sub rdx, r13
    rdx = t147;

    // 0x141676004: or rcx, rax
    rcx = t148;

    // 0x141676007: mov rax, qword ptr [rbp - 0x18]
    rax = v3140;

    // 0x14167600b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3168;

    // 0x14167600f: mov rax, qword ptr [rcx + rax]
    rax = v5001;

    // 0x14167601a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3230;

    // 0x141676021: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3258;

    // 0x141676028: mov rax, qword ptr [rcx + rax]
    rax = v5001;

    // 0x141676033: mov rax, qword ptr [rbp - 0x38]
    rax = v3307;

    // 0x141676037: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3335;

    // 0x14167603b: mov rax, qword ptr [rcx + rax]
    rax = v5001;

    // 0x141676046: mov rax, qword ptr [rbp - 0xc8]
    rax = v3421;

    // 0x14167604d: movdqu xmm0, xmmword ptr [rax + r15]
    zmm0 = 0x0;

    // 0x141676053: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3436;

    // 0x14167605a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3463;

    // 0x14167605e: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x141676063: mov rax, qword ptr [rbp - 0x50]
    rax = v3511;

    // 0x141676067: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3566;

    // 0x14167607f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3593;

    // 0x14167608c: sete r8b
    r8 = t149;

    // 0x14167609a: xor r15, rax
    r15 = t150;

    // 0x14167609d: imul r15, rax
    r15 = t151;

    // 0x1416760a1: mov rcx, r15
    rcx = v5529;

    // 0x1416760a4: shr rcx, 0x3c
    rcx = t152;

    // 0x1416760a8: mov rdi, r15
    rdi = v5529;

    // 0x1416760ab: shr rdi, 0x20
    rdi = t153;

    // 0x1416760af: shr rdi, cl
    rdi = t154;

    // 0x1416760b2: xor rdi, r15
    rdi = t155;

    // 0x1416760b5: imul rdi, rax
    rdi = t156;

    // 0x1416760b9: xor rdi, rsi
    rdi = t157;

    // 0x1416760bc: sub rdi, r11
    rdi = t158;

    // 0x1416760bf: sub rdi, r14
    rdi = v5576;

    // 0x1416760c2: sub rdi, r10
    rdi = v5584;

    // 0x1416760c5: sub rdi, rdx
    rdi = v5592;

    // 0x1416760d2: add rax, rdi
    rax = t159;

    // 0x1416760d5: add r13, qword ptr [rbp - 0x1d8]
    r13 = t160;

    // 0x1416760dc: add r13, rdx
    r13 = v5618;

    // 0x1416760f7: add r13, rcx
    r13 = t161;

    // 0x1416760fa: add r13, rax
    r13 = v5658;

    // 0x141676118: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3629;

    // 0x14167611f: sub rax, rdx
    rax = t162;

    // 0x14167612c: add rcx, rax
    rcx = t163;

    // 0x14167612f: or rbx, r8
    rbx = v5634;

    // 0x14167613d: add rcx, rdx
    rcx = v5705;

    // 0x141676151: mov rax, qword ptr [rbp - 0x58]
    rax = v4910;

    // 0x141676163: mov r9, rax
    r9 = v5768;

    // 0x141676170: add rdx, rcx
    rdx = v5770;

    // 0x141676173: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4897;

    // 0x14167617b: add r8, rdx
    r8 = v5794;

    // 0x14167618b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3350;

    // 0x141676198: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4267;

    // 0x1416761c5: mov rax, r9
    rax = v5776;

    // 0x1416761e7: add rdx, rax
    rdx = v5921;

    // 0x1416761ee: add rcx, rdx
    rcx = v5936;

    // 0x141676203: mov r12, qword ptr [rbp - 0x118]
    r12 = v5492;

    // 0x14167629f: mov rdi, rax
    rdi = v6231;

    // 0x1416762a2: xor rdi, rsi
    rdi = v6233;

    // 0x1416762a9: mov rcx, rdi
    rcx = v6244;

    // 0x1416762b0: mov rdx, rdi
    rdx = v6244;

    // 0x1416762c4: mov r9, rax
    r9 = v6231;

    // 0x1416762c7: xor r9, r8
    r9 = v6273;

    // 0x1416762ce: mov rcx, r9
    rcx = v6284;

    // 0x1416762d5: mov r10, r9
    r10 = v6284;

    // 0x141676307: mov r8, rax
    r8 = v6231;

    // 0x14167630a: xor r8, rdi
    r8 = v6351;

    // 0x141676311: mov rcx, r8
    rcx = v6362;

    // 0x141676318: mov r9, r8
    r9 = v6362;

    // 0x141676343: xor rax, r8
    rax = v6418;

    // 0x14167634a: mov rcx, rax
    rcx = v6427;

    // 0x141676351: mov r9, rax
    r9 = v6427;

    // 0x141676358: shr r9, cl
    r9 = v6442;

    // 0x141676372: or rax, rdi
    rax = v6411;

    // 0x141676375: or rax, rsi
    rax = v6344;

    // 0x141676421: mov rdi, rdx
    rdi = v6789;

    // 0x141676424: xor rdi, rsi
    rdi = v6791;

    // 0x14167642b: mov rcx, rdi
    rcx = v6802;

    // 0x141676432: mov r8, rdi
    r8 = v6802;

    // 0x14167644d: mov r9, rdx
    r9 = v6789;

    // 0x141676450: xor r9, rdi
    r9 = v6842;

    // 0x141676457: mov rcx, r9
    rcx = v6853;

    // 0x14167645e: mov rsi, r9
    rsi = v6853;

    // 0x141676489: mov r9, rdx
    r9 = v6789;

    // 0x14167648c: xor r9, r8
    r9 = v6909;

    // 0x141676493: mov rcx, r9
    rcx = v6920;

    // 0x14167649a: mov r10, r9
    r10 = v6920;

    // 0x1416764c5: xor rdx, r9
    rdx = v6976;

    // 0x1416764cc: mov rcx, rdx
    rcx = v6985;

    // 0x1416764d3: mov r10, rdx
    r10 = v6985;

    // 0x1416764dd: or r8, rdi
    r8 = v6902;

    // 0x1416764f7: or rcx, r8
    rcx = v7014;

    // 0x1416765af: mov r8, rdx
    r8 = v7365;

    // 0x1416765b2: xor r8, rdi
    r8 = v7367;

    // 0x1416765b9: mov rcx, r8
    rcx = v7378;

    // 0x1416765c0: mov rsi, r8
    rsi = v7378;

    // 0x1416765db: mov r8, rdx
    r8 = v7365;

    // 0x1416765de: xor r8, rdi
    r8 = v7418;

    // 0x1416765e5: mov rcx, r8
    rcx = v7429;

    // 0x1416765ec: mov r9, r8
    r9 = v7429;

    // 0x141676617: mov r9, rdx
    r9 = v7365;

    // 0x14167661a: xor r9, r8
    r9 = v7485;

    // 0x141676621: mov rcx, r9
    rcx = v7496;

    // 0x141676628: mov r10, r9
    r10 = v7496;

    // 0x141676653: xor rdx, r9
    rdx = v7552;

    // 0x14167665a: mov rcx, rdx
    rcx = v7561;

    // 0x141676661: mov r10, rdx
    r10 = v7561;

    // 0x141676682: or rcx, rdi
    rcx = v7478;

    // 0x141676687: or rcx, r8
    rcx = v7545;

    // 0x14167673a: mov r8, rdx
    r8 = v7953;

    // 0x14167673d: xor r8, rdi
    r8 = v7955;

    // 0x141676744: mov rcx, r8
    rcx = v7966;

    // 0x14167674b: mov rsi, r8
    rsi = v7966;

    // 0x141676766: mov r8, rdx
    r8 = v7953;

    // 0x141676769: xor r8, rdi
    r8 = v8006;

    // 0x141676770: mov rcx, r8
    rcx = v8017;

    // 0x141676777: mov r9, r8
    r9 = v8017;

    // 0x1416767a2: mov r9, rdx
    r9 = v7953;

    // 0x1416767a5: xor r9, r8
    r9 = v8073;

    // 0x1416767ac: mov rcx, r9
    rcx = v8084;

    // 0x1416767b3: mov r10, r9
    r10 = v8084;

    // 0x1416767de: xor rdx, r9
    rdx = v8140;

    // 0x1416767e5: mov rcx, rdx
    rcx = v8149;

    // 0x1416767ec: mov r10, rdx
    r10 = v8149;

    // 0x14167680d: or rcx, r8
    rcx = v8133;

    // 0x141676812: or rcx, rdi
    rcx = v8066;

    // 0x14167683b: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x141676840: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x141676904: mov rsi, rdx
    rsi = v8593;

    // 0x141676907: xor rsi, rax
    rsi = v8595;

    // 0x14167690e: mov rcx, rsi
    rcx = v8606;

    // 0x141676915: mov r8, rsi
    r8 = v8606;

    // 0x14167692c: mov r11, rdx
    r11 = v8593;

    // 0x14167692f: xor r11, rsi
    r11 = v8642;

    // 0x141676936: mov rcx, r11
    rcx = v8653;

    // 0x14167693d: mov r9, r11
    r9 = v8653;

    // 0x14167695f: mov rbx, rdx
    rbx = v8593;

    // 0x141676962: xor rbx, r11
    rbx = v8704;

    // 0x141676969: mov rcx, rbx
    rcx = v8715;

    // 0x141676970: mov rax, rbx
    rax = v8715;

    // 0x14167699b: xor rdx, r9
    rdx = v8771;

    // 0x1416769a2: mov rcx, rdx
    rcx = v8780;

    // 0x1416769a9: mov r11, rdx
    r11 = v8780;

    // 0x1416769d7: or rax, rcx
    rax = v8811;

    // 0x1416769da: or rax, rsi
    rax = v8746;

    // 0x141676ad3: mov r9, r8
    r9 = v9243;

    // 0x141676ad6: xor r9, rsi
    r9 = v9245;

    // 0x141676add: mov rcx, r9
    rcx = v9256;

    // 0x141676ae4: mov rax, r9
    rax = v9256;

    // 0x141676aff: mov r11, r8
    r11 = v9243;

    // 0x141676b02: xor r11, rsi
    r11 = v9296;

    // 0x141676b09: mov rcx, r11
    rcx = v9307;

    // 0x141676b10: mov r9, r11
    r9 = v9307;

    // 0x141676b3b: mov rsi, r8
    rsi = v9243;

    // 0x141676b3e: xor rsi, rax
    rsi = v9363;

    // 0x141676b45: mov rcx, rsi
    rcx = v9374;

    // 0x141676b4c: mov rbx, rsi
    rbx = v9374;

    // 0x141676b77: xor r8, rsi
    r8 = v9430;

    // 0x141676b7e: mov rcx, r8
    rcx = v9439;

    // 0x141676b85: mov rbx, r8
    rbx = v9439;

    // 0x141676ba6: or rcx, rax
    rcx = v9423;

    // 0x141676ba9: or rcx, r11
    rcx = v9356;

    // 0x141676bc5: mov rdx, rdi
    rdx = v8347;

    // 0x141676bda: mov rdi, r13
    rdi = v8320;

    // 0x141676bf7: mov r13, rdx
    r13 = v9541;

    // 0x141676cb0: mov r8, rdx
    r8 = v9921;

    // 0x141676cb3: xor r8, rsi
    r8 = v9923;

    // 0x141676cba: mov rcx, r8
    rcx = v9934;

    // 0x141676cc1: mov rax, r8
    rax = v9934;

    // 0x141676cdc: mov r9, rdx
    r9 = v9921;

    // 0x141676cdf: xor r9, rsi
    r9 = v9974;

    // 0x141676ce6: mov rcx, r9
    rcx = v9985;

    // 0x141676ced: mov r8, r9
    r8 = v9985;

    // 0x141676d18: mov r9, rdx
    r9 = v9921;

    // 0x141676d1b: xor r9, rax
    r9 = v10041;

    // 0x141676d22: mov rcx, r9
    rcx = v10052;

    // 0x141676d29: mov r11, r9
    r11 = v10052;

    // 0x141676d54: xor rdx, r9
    rdx = v10108;

    // 0x141676d5b: mov rcx, rdx
    rcx = v10117;

    // 0x141676d62: mov r11, rdx
    r11 = v10117;

    // 0x141676d6c: or rax, rsi
    rax = v10034;

    // 0x141676d86: or rcx, rax
    rcx = v10146;

    // 0x141676dd1: mov rcx, r13
    rcx = v9620;

    // 0x141676ddf: mov rsi, r10
    rsi = v8289;

    // 0x141676de6: mov rcx, rdi
    rcx = v9568;

    // 0x141676df4: mov rdx, r14
    rdx = v8308;

    // 0x141676e93: mov rsi, rdx
    rsi = v10608;

    // 0x141676e96: xor rsi, rax
    rsi = v10610;

    // 0x141676e9d: mov rcx, rsi
    rcx = v10621;

    // 0x141676ea4: mov r8, rsi
    r8 = v10621;

    // 0x141676ebf: mov r9, rdx
    r9 = v10608;

    // 0x141676ec2: xor r9, rsi
    r9 = v10661;

    // 0x141676ec9: mov rcx, r9
    rcx = v10672;

    // 0x141676ed0: mov rax, r9
    rax = v10672;

    // 0x141676eee: mov r11, rdx
    r11 = v10608;

    // 0x141676ef1: xor r11, r9
    r11 = v10719;

    // 0x141676ef8: mov rcx, r11
    rcx = v10730;

    // 0x141676eff: mov rsi, r11
    rsi = v10730;

    // 0x141676f2a: xor rdx, rax
    rdx = v10786;

    // 0x141676f31: mov rcx, rdx
    rcx = v10795;

    // 0x141676f38: mov r9, rdx
    r9 = v10795;

    // 0x141676f4f: or rcx, r15
    rcx = v10761;

    // 0x141676f69: or rax, rcx
    rax = v10833;

    // 0x141676f8d: mov r8, rdi
    r8 = v9568;

    // 0x141676f90: mov rax, rdi
    rax = v9568;

    // 0x141676f9e: mov r11, r14
    r11 = v8308;

    // 0x141676faa: mov rcx, r13
    rcx = v9620;

    // 0x141676fb8: mov r15, r10
    r15 = v8289;

    // 0x141676fc5: mov rcx, rdi
    rcx = v9568;

    // 0x141676fd3: mov rcx, r14
    rcx = v8308;

    // 0x141676fdf: mov rsi, r13
    rsi = v9620;

    // 0x141676ff4: mov rsi, r10
    rsi = v8289;

    // 0x141677029: mov rax, rdi
    rax = v9568;

    // 0x141677037: mov r11, r14
    r11 = v8308;

    // 0x14167703e: mov rax, r13
    rax = v9620;

    // 0x14167704c: mov r13, r10
    r13 = v8289;

    // 0x141677092: mov r9, rdx
    r9 = v11331;

    // 0x141677095: xor r9, rsi
    r9 = v11333;

    // 0x14167709c: mov rcx, r9
    rcx = v11344;

    // 0x1416770a3: mov rax, r9
    rax = v11344;

    // 0x1416770ba: mov rbx, rdx
    rbx = v11331;

    // 0x1416770bd: xor rbx, r11
    rbx = v11380;

    // 0x1416770c4: mov rcx, rbx
    rcx = v11391;

    // 0x1416770cb: mov r9, rbx
    r9 = v11391;

    // 0x141677100: mov rsi, rdx
    rsi = v11331;

    // 0x141677103: xor rsi, rax
    rsi = v11458;

    // 0x14167710a: mov rcx, rsi
    rcx = v11469;

    // 0x141677111: mov r11, rsi
    r11 = v11469;

    // 0x141677118: shr r11, cl
    r11 = v11484;

    // 0x141677144: xor rdx, rax
    rdx = v11532;

    // 0x14167714b: mov rcx, rdx
    rcx = v11541;

    // 0x141677152: mov rsi, rdx
    rsi = v11541;

    // 0x141677159: shr rsi, cl
    rsi = v11556;

    // 0x141677190: mov rax, r8
    rax = v10924;

    // 0x14167719e: mov r11, r14
    r11 = v8308;

    // 0x1416771aa: mov r9, qword ptr [rbp - 0x140]
    r9 = v9620;

    // 0x1416771b1: mov rcx, r9
    rcx = v11699;

    // 0x1416771bf: mov rbx, r10
    rbx = v8289;

    // 0x1416771cb: mov rcx, r8
    rcx = v10924;

    // 0x1416771d9: mov rcx, r14
    rcx = v8308;

    // 0x1416771e6: mov rdx, r9
    rdx = v11699;

    // 0x1416771f4: mov rsi, r10
    rsi = v8289;

    // 0x141677227: mov rax, r8
    rax = v10924;

    // 0x141677235: mov r11, r14
    r11 = v8308;

    // 0x14167723c: mov rax, r9
    rax = v11699;

    // 0x14167724a: mov rbx, r10
    rbx = v8289;

    // 0x141677295: mov rsi, rdx
    rsi = v12057;

    // 0x141677298: xor rsi, rax
    rsi = v12059;

    // 0x14167729f: mov rcx, rsi
    rcx = v12070;

    // 0x1416772a6: mov r11, rsi
    r11 = v12070;

    // 0x1416772bd: mov rdi, rdx
    rdi = v12057;

    // 0x1416772c0: xor rdi, rsi
    rdi = v12106;

    // 0x1416772c7: mov rcx, rdi
    rcx = v12117;

    // 0x1416772ce: mov rbx, rdi
    rbx = v12117;

    // 0x141677303: mov rsi, rdx
    rsi = v12057;

    // 0x141677306: xor rsi, rax
    rsi = v12184;

    // 0x14167730d: mov rcx, rsi
    rcx = v12195;

    // 0x141677314: mov rdi, rsi
    rdi = v12195;

    // 0x141677347: xor rdx, rax
    rdx = v12258;

    // 0x14167734e: mov rcx, rdx
    rcx = v12267;

    // 0x141677355: mov rsi, rdx
    rsi = v12267;

    // 0x14167739c: and rdx, rcx
    rdx = v12363;

    // 0x1416773a6: mov rax, r9
    rax = v11699;

    // 0x1416773b4: mov rsi, r10
    rsi = v8289;

    // 0x1416773bb: mov rax, r8
    rax = v10924;

    // 0x1416773c9: mov rax, r14
    rax = v8308;

    // 0x1416773d7: mov rcx, r9
    rcx = v11699;

    // 0x1416773e5: mov r12, r10
    r12 = v8289;

    // 0x1416773ec: mov rcx, r8
    rcx = v10924;

    // 0x1416773fa: mov rdx, r14
    rdx = v8308;

    // 0x141677428: mov rax, r9
    rax = v11699;

    // 0x141677436: mov rax, r10
    rax = v8289;

    // 0x14167743d: mov rsi, r8
    rsi = v10924;

    // 0x14167744b: mov rsi, r14
    rsi = v8308;

    // 0x14167749a: mov rsi, rdx
    rsi = v12790;

    // 0x14167749d: xor rsi, rax
    rsi = v12792;

    // 0x1416774a4: mov rcx, rsi
    rcx = v12803;

    // 0x1416774ab: mov r13, rsi
    r13 = v12803;

    // 0x1416774c2: mov rdi, rdx
    rdi = v12790;

    // 0x1416774c5: xor rdi, rsi
    rdi = v12839;

    // 0x1416774cc: mov rcx, rdi
    rcx = v12850;

    // 0x1416774d3: mov r12, rdi
    r12 = v12850;

    // 0x1416774f5: mov r11, rdx
    r11 = v12790;

    // 0x1416774f8: xor r11, rdi
    r11 = v12901;

    // 0x1416774ff: mov rcx, r11
    rcx = v12912;

    // 0x141677506: mov rax, r11
    rax = v12912;

    // 0x141677531: xor rdx, rdi
    rdx = v12968;

    // 0x141677538: mov rcx, rdx
    rcx = v12977;

    // 0x14167753f: mov r11, rdx
    r11 = v12977;

    // 0x14167756d: or rax, rcx
    rax = v13008;

    // 0x141677572: or rax, rsi
    rax = v12943;

    // 0x14167758e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12374;

    // 0x141677592: and rdx, rcx
    rdx = v13093;

    // 0x14167759c: mov rax, r10
    rax = v8289;

    // 0x1416775ab: mov rax, r9
    rax = v11699;

    // 0x1416775b9: mov rsi, r10
    rsi = v8289;

    // 0x1416775c4: mov rdx, r8
    rdx = v10924;

    // 0x1416775d2: mov rdi, r14
    rdi = v8308;

    // 0x1416775df: mov rdx, r9
    rdx = v11699;

    // 0x1416775ed: mov r15, r8
    r15 = v10924;

    // 0x1416775fc: mov rdx, r8
    rdx = v10924;

    // 0x141677635: mov rsi, r9
    rsi = v11699;

    // 0x141677647: mov rsi, r8
    rsi = v10924;

    // 0x14167769a: mov rdi, rax
    rdi = v13528;

    // 0x14167769d: xor rdi, rsi
    rdi = v13530;

    // 0x1416776a4: mov rcx, rdi
    rcx = v13541;

    // 0x1416776ab: mov rdx, rdi
    rdx = v13541;

    // 0x1416776c6: mov r10, rax
    r10 = v13528;

    // 0x1416776c9: xor r10, rdi
    r10 = v13581;

    // 0x1416776d0: mov rcx, r10
    rcx = v13592;

    // 0x1416776d7: mov rsi, r10
    rsi = v13592;

    // 0x141677702: mov r10, rax
    r10 = v13528;

    // 0x141677705: xor r10, rdx
    r10 = v13648;

    // 0x14167770c: mov rcx, r10
    rcx = v13659;

    // 0x141677713: mov rbx, r10
    rbx = v13659;

    // 0x14167773e: xor rax, r10
    rax = v13715;

    // 0x141677745: mov rcx, rax
    rcx = v13724;

    // 0x14167774c: mov rbx, rax
    rbx = v13724;

    // 0x141677753: shr rbx, cl
    rbx = v13739;

    // 0x141677756: or rdx, rdi
    rdx = v13641;

    // 0x141677770: or rax, rdx
    rax = v13753;

    // 0x141677792: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13104;

    // 0x141677796: and rcx, rdx
    rcx = v13824;

    // 0x14167779c: mov r15, rcx
    r15 = v13835;

    // 0x14167782b: mov rsi, rax
    rsi = v14092;

    // 0x14167782e: xor rsi, rdx
    rsi = v14094;

    // 0x141677835: mov rcx, rsi
    rcx = v14105;

    // 0x14167783c: mov rdi, rsi
    rdi = v14105;

    // 0x141677853: mov rbx, rax
    rbx = v14092;

    // 0x141677856: xor rbx, r10
    rbx = v14141;

    // 0x14167785d: mov rcx, rbx
    rcx = v14152;

    // 0x141677864: mov rsi, rbx
    rsi = v14152;

    // 0x141677886: mov r14, rax
    r14 = v14092;

    // 0x141677889: xor r14, rbx
    r14 = v14203;

    // 0x141677890: mov rcx, r14
    rcx = v14214;

    // 0x141677897: mov rdx, r14
    rdx = v14214;

    // 0x1416778c2: xor rax, rdi
    rax = v14270;

    // 0x1416778c9: mov rcx, rax
    rcx = v14279;

    // 0x1416778d0: mov rbx, rax
    rbx = v14279;

    // 0x1416778fe: or rax, rcx
    rax = v14310;

    // 0x141677903: or rax, r10
    rax = v14245;

    // 0x141677909: mov rax, rcx
    rax = v14365;

    // 0x14167790c: mov r8, rcx
    r8 = v14365;

    // 0x14167792d: mov rsi, r15
    rsi = v13842;

    // 0x141677930: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8267;

    // 0x141677951: mov rdx, rsi
    rdx = v14436;

    // 0x14167795e: sbb rax, -1
    rax = v14455;

    // 0x1416779fa: mov r10, rsi
    r10 = v14757;

    // 0x1416779fd: xor r10, rdx
    r10 = v14759;

    // 0x141677a04: mov rcx, r10
    rcx = v14770;

    // 0x141677a0b: mov rdi, r10
    rdi = v14770;

    // 0x141677a1f: mov r14, rsi
    r14 = v14757;

    // 0x141677a22: xor r14, rbx
    r14 = v14799;

    // 0x141677a29: mov rcx, r14
    rcx = v14810;

    // 0x141677a30: mov r15, r14
    r15 = v14810;

    // 0x141677a62: mov rbx, rsi
    rbx = v14757;

    // 0x141677a65: xor rbx, rdx
    rbx = v14877;

    // 0x141677a6c: mov rcx, rbx
    rcx = v14888;

    // 0x141677a73: mov r14, rbx
    r14 = v14888;

    // 0x141677a94: or rdx, r10
    rdx = v14870;

    // 0x141677aa1: xor rsi, r10
    rsi = v14951;

    // 0x141677aa8: mov rcx, rsi
    rcx = v14960;

    // 0x141677aaf: mov rbx, rsi
    rbx = v14960;

    // 0x141677ad0: or rcx, rdx
    rcx = v14944;

    // 0x141677b8f: mov rbx, rsi
    rbx = v15311;

    // 0x141677b92: xor rbx, r10
    rbx = v15313;

    // 0x141677b99: mov rcx, rbx
    rcx = v15324;

    // 0x141677ba0: mov rdx, rbx
    rdx = v15324;

    // 0x141677bbb: mov r14, rsi
    r14 = v15311;

    // 0x141677bbe: xor r14, rbx
    r14 = v15364;

    // 0x141677bc5: mov rcx, r14
    rcx = v15375;

    // 0x141677bcc: mov r10, r14
    r10 = v15375;

    // 0x141677bf7: mov rbx, rsi
    rbx = v15311;

    // 0x141677bfa: xor rbx, rdx
    rbx = v15431;

    // 0x141677c01: mov rcx, rbx
    rcx = v15442;

    // 0x141677c08: mov r15, rbx
    r15 = v15442;

    // 0x141677c33: xor rsi, rbx
    rsi = v15498;

    // 0x141677c3a: mov rcx, rsi
    rcx = v15507;

    // 0x141677c41: mov r15, rsi
    r15 = v15507;

    // 0x141677c62: or rcx, rdx
    rcx = v15491;

    // 0x141677c67: or rcx, r14
    rcx = v15424;

    // 0x141677ca2: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v10330;

    // 0x141677caf: mov r11, r8
    r11 = v15678;

    // 0x141677cb2: mov r8, qword ptr [rbp - 0x2d0]
    r8 = v10301;

    // 0x141677d1d: mov rbx, rsi
    rbx = v15857;

    // 0x141677d20: xor rbx, rdx
    rbx = v15859;

    // 0x141677d27: mov rcx, rbx
    rcx = v15870;

    // 0x141677d2e: mov r10, rbx
    r10 = v15870;

    // 0x141677d42: mov r15, rsi
    r15 = v15857;

    // 0x141677d45: xor r15, r14
    r15 = v15899;

    // 0x141677d4c: mov rcx, r15
    rcx = v15910;

    // 0x141677d53: mov r12, r15
    r12 = v15910;

    // 0x141677d85: mov r14, rsi
    r14 = v15857;

    // 0x141677d88: xor r14, rdx
    r14 = v15977;

    // 0x141677d8f: mov rcx, r14
    rcx = v15988;

    // 0x141677d96: mov r15, r14
    r15 = v15988;

    // 0x141677db7: or rdx, rbx
    rdx = v15970;

    // 0x141677dc4: xor rsi, rbx
    rsi = v16051;

    // 0x141677dcb: mov rcx, rsi
    rcx = v16060;

    // 0x141677dd2: mov r14, rsi
    r14 = v16060;

    // 0x141677df6: or rcx, rdx
    rcx = v16044;

    // 0x141677e16: mov rdx, qword ptr [rbp - 0x2b8]
    rdx = v10928;

    // 0x141677e22: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v10966;

    // 0x141677e2f: mov r8, qword ptr [rbp - 0x298]
    r8 = v11011;

    // 0x141677e41: mov r11, rdx
    r11 = v16213;

    // 0x141677e4e: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v11060;

    // 0x141677e5d: mov r14, r10
    r14 = v16243;

    // 0x141677ebf: mov r10, rsi
    r10 = v16405;

    // 0x141677ec2: xor r10, rdx
    r10 = v16407;

    // 0x141677ec9: mov rcx, r10
    rcx = v16418;

    // 0x141677ed0: mov r8, r10
    r8 = v16418;

    // 0x141677eeb: mov r10, rsi
    r10 = v16405;

    // 0x141677eee: xor r10, rdx
    r10 = v16458;

    // 0x141677ef5: mov rcx, r10
    rcx = v16469;

    // 0x141677efc: mov rbx, r10
    rbx = v16469;

    // 0x141677f27: mov rbx, rsi
    rbx = v16405;

    // 0x141677f2a: xor rbx, rdx
    rbx = v16525;

    // 0x141677f31: mov rcx, rbx
    rcx = v16536;

    // 0x141677f38: mov r14, rbx
    r14 = v16536;

    // 0x141677f63: xor rsi, rbx
    rsi = v16592;

    // 0x141677f6a: mov rcx, rsi
    rcx = v16601;

    // 0x141677f71: mov r14, rsi
    r14 = v16601;

    // 0x141677f92: or rcx, rdx
    rcx = v16585;

    // 0x141677f97: or rcx, r10
    rcx = v16518;

    // 0x141677fbd: mov rcx, qword ptr [rbp - 0x278]
    rcx = v11703;

    // 0x141677fc4: mov rdx, qword ptr [rbp - 0x288]
    rdx = v11663;

    // 0x141677fdc: mov r8, rcx
    r8 = v16772;

    // 0x141677fe2: mov rsi, qword ptr [rbp - 0x270]
    rsi = v11786;

    // 0x141677fee: mov r10, rsi
    r10 = v16793;

    // 0x141677ff1: mov r9, qword ptr [rbp - 0x208]
    r9 = v11748;

    // 0x141678060: mov r9, rsi
    r9 = v16972;

    // 0x141678063: xor r9, rdx
    r9 = v16974;

    // 0x14167806a: mov rcx, r9
    rcx = v16985;

    // 0x141678071: mov r8, r9
    r8 = v16985;

    // 0x141678088: mov rbx, rsi
    rbx = v16972;

    // 0x14167808b: xor rbx, r9
    rbx = v17021;

    // 0x141678092: mov rcx, rbx
    rcx = v17032;

    // 0x141678099: mov r10, rbx
    r10 = v17032;

    // 0x1416780bb: mov r14, rsi
    r14 = v16972;

    // 0x1416780be: xor r14, rbx
    r14 = v17083;

    // 0x1416780c5: mov rcx, r14
    rcx = v17094;

    // 0x1416780cc: mov rdx, r14
    rdx = v17094;

    // 0x1416780f7: xor rsi, r10
    rsi = v17150;

    // 0x1416780fe: mov rcx, rsi
    rcx = v17159;

    // 0x141678105: mov rbx, rsi
    rbx = v17159;

    // 0x141678133: or rdx, rcx
    rdx = v17190;

    // 0x141678136: or rdx, r9
    rdx = v17125;

    // 0x14167814b: and rsi, rdi
    rsi = v17242;

    // 0x14167814e: mov rcx, rdx
    rcx = v17240;

    // 0x14167815a: mov r14, rdx
    r14 = v17240;

    // 0x14167816d: mov rdi, qword ptr [rbp - 0x248]
    rdi = v12423;

    // 0x141678179: mov rdx, qword ptr [rbp - 0x260]
    rdx = v12394;

    // 0x141678185: mov r8, rdx
    r8 = v17323;

    // 0x141678188: mov r9, qword ptr [rbp - 0x240]
    r9 = v12504;

    // 0x14167819c: mov r11, rdi
    r11 = v17344;

    // 0x1416781a9: mov r8, qword ptr [rbp - 0x250]
    r8 = v12475;

    // 0x1416781b8: mov r10, r8
    r10 = v17374;

    // 0x14167821a: mov r8, rdi
    r8 = v17536;

    // 0x14167821d: xor r8, rdx
    r8 = v17538;

    // 0x141678224: mov rcx, r8
    rcx = v17549;

    // 0x14167822b: mov r9, r8
    r9 = v17549;

    // 0x141678242: mov rbx, rdi
    rbx = v17536;

    // 0x141678245: xor rbx, r10
    rbx = v17585;

    // 0x14167824c: mov rcx, rbx
    rcx = v17596;

    // 0x141678253: mov r8, rbx
    r8 = v17596;

    // 0x141678275: mov r10, rdi
    r10 = v17536;

    // 0x141678278: xor r10, rdx
    r10 = v17647;

    // 0x14167827f: mov rcx, r10
    rcx = v17658;

    // 0x141678286: mov rbx, r10
    rbx = v17658;

    // 0x1416782b4: or rdx, rcx
    rdx = v17689;

    // 0x1416782c1: xor rdi, r9
    rdi = v17730;

    // 0x1416782c8: mov rcx, rdi
    rcx = v17739;

    // 0x1416782cf: mov r10, rdi
    r10 = v17739;

    // 0x1416782f0: or rcx, rdx
    rcx = v17723;

    // 0x141678309: and rdi, rsi
    rdi = v17817;

    // 0x141678313: mov rsi, qword ptr [rbp - 0x228]
    rsi = v13149;

    // 0x14167831f: mov rdx, qword ptr [rbp - 0x220]
    rdx = v13187;

    // 0x14167832b: mov r8, rdx
    r8 = v17862;

    // 0x14167832e: mov r9, qword ptr [rbp - 0x210]
    r9 = v13232;

    // 0x141678342: mov r10, rsi
    r10 = v17883;

    // 0x14167834f: mov r8, qword ptr [rbp - 0x218]
    r8 = v13270;

    // 0x14167835e: mov r11, r8
    r11 = v17913;

    // 0x1416783c0: mov r9, rdx
    r9 = v18075;

    // 0x1416783c3: xor r9, rsi
    r9 = v18077;

    // 0x1416783ca: mov rcx, r9
    rcx = v18088;

    // 0x1416783d1: mov r8, r9
    r8 = v18088;

    // 0x1416783e5: mov r11, rdx
    r11 = v18075;

    // 0x1416783e8: xor r11, r10
    r11 = v18117;

    // 0x1416783ef: mov rcx, r11
    rcx = v18128;

    // 0x1416783f6: mov rbx, r11
    rbx = v18128;

    // 0x141678433: mov r9, rdx
    r9 = v18075;

    // 0x141678436: xor r9, rsi
    r9 = v18202;

    // 0x14167843d: mov rcx, r9
    rcx = v18213;

    // 0x141678444: mov r10, r9
    r10 = v18213;

    // 0x141678478: xor rdx, r9
    rdx = v18276;

    // 0x14167847f: mov rcx, rdx
    rcx = v18285;

    // 0x141678486: mov r10, rdx
    r10 = v18285;

    // 0x1416784ba: and r8, rdi
    r8 = v18353;

    // 0x1416784d1: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v14436;

    // 0x1416784dc: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v14465;

    // 0x1416784e3: mov rcx, rdx
    rcx = v18407;

    // 0x1416784f4: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v14492;

    // 0x14167851a: mov rax, rcx
    rax = v18434;

    // 0x14167852a: mov rcx, rax
    rcx = v18484;

    // 0x141678537: add rcx, qword ptr [rbp - 0x160]
    rcx = v18489;

    // 0x14167853e: adc r8, qword ptr [rbp - 0x158]
    r8 = v18503;

    // 0x141678545: mov rax, qword ptr [rbp - 0xd8]
    rax = v5881;

    // 0x14167854c: imul r8, rax
    r8 = v18519;

    // 0x141678550: imul rcx, rax
    rcx = v18511;

    // 0x141678554: mov r10, qword ptr [rbp - 0x100]
    r10 = v5778;

    // 0x14167855b: add r10, rcx
    r10 = v18533;

    // 0x14167855e: mov r11, qword ptr [rbp - 0x170]
    r11 = v5808;

    // 0x141678565: adc r11, r8
    r11 = v18529;

    // 0x141678568: mov al, byte ptr [rbp - 0x78]
    rax = t164;

    // 0x14167856b: and al, byte ptr [rbp - 0x28]
    rax = t165;

    // 0x14167856e: and al, byte ptr [rbp - 0x70]
    rax = t166;

    // 0x141678571: movzx r15d, al
    r15 = t167;

    // 0x14167859a: mov rax, qword ptr [rbp - 0x58]
    rax = v4910;

    // 0x1416785a1: add rdx, qword ptr [rbp - 0x168]
    rdx = v5921;

    // 0x1416785a8: mov r9, qword ptr [rbp - 0x60]
    r9 = v4897;

    // 0x1416785b0: add r9, rdx
    r9 = v18625;

    // 0x1416785c7: or rdx, r9
    rdx = v18674;

    // 0x1416785ca: add rax, r10
    rax = v18539;

    // 0x1416785d4: adc rdx, r11
    rdx = v18549;

    // 0x1416785e8: mov r8, qword ptr [rbp - 0x178]
    r8 = v4510;

    // 0x1416785ef: imul rcx, r8
    rcx = t168;

    // 0x1416785f3: mov rax, qword ptr [rbp - 0x188]
    rax = v4490;

    // 0x1416785fa: or rax, qword ptr [rbp - 0x190]
    rax = v4152;

    // 0x141678601: mov rdx, rax
    rdx = v18738;

    // 0x141678604: mov r9, rax
    r9 = v18738;

    // 0x14167860e: imul rdx, r8
    rdx = v18730;

    // 0x14167861c: imul rax, rdx
    rax = t169;

    // 0x141678620: add rax, rcx
    rax = t170;

    // 0x14167862d: imul rcx, rdx
    rcx = t171;

    // 0x14167863f: imul rdi, r8
    rdi = t172;

    // 0x141678643: imul r8, rdx
    r8 = t173;

    // 0x141678647: add rdi, rcx
    rdi = t174;

    // 0x14167864a: add r8, qword ptr [rbp - 0x1c0]
    r8 = t175;

    // 0x141678651: add r8, rcx
    r8 = t176;

    // 0x141678654: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5352;

    // 0x14167865b: or rcx, qword ptr [rbp - 0x198]
    rcx = v4649;

    // 0x141678666: mov r10, rcx
    r10 = v18822;

    // 0x141678670: add rax, rdi
    rax = v18770;

    // 0x141678673: sub r8, rdi
    r8 = v18812;

    // 0x141678676: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5725;

    // 0x141678681: add r8, rax
    r8 = v18846;

    // 0x14167868b: mov rax, r9
    rax = v18747;

    // 0x14167868e: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2792;

    // 0x141678695: imul rax, rdx
    rax = v18889;

    // 0x1416786cd: or rdi, r10
    rdi = v18833;

    // 0x1416786db: add r8, rcx
    r8 = v18901;

    // 0x1416786e5: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7638;

    // 0x1416786ed: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10189;

    // 0x1416786f4: mov rax, qword ptr [rbp - 0x48]
    rax = v14365;

    // 0x141678701: mov r8, qword ptr [rbp - 0x20]
    r8 = v13063;

    // 0x141678708: mov rax, qword ptr [rbp - 0x40]
    rax = v8226;

    // 0x141678747: mov rax, rdi
    rax = v18970;

    // 0x14167874a: mov r9, qword ptr [rbp - 0x50]
    r9 = v15025;

    // 0x141678753: mov r11, qword ptr [rbp - 0x38]
    r11 = v15584;

    // 0x14167875d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7057;

    // 0x14167876b: mov rcx, r9
    rcx = v19116;

    // 0x141678774: mov r9, r11
    r9 = v19134;

    // 0x141678790: mov r13, rsi
    r13 = v19213;

    // 0x1416787a1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17804;

    // 0x1416787a5: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v10876;

    // 0x1416787ae: mov rsi, r11
    rsi = v19134;

    // 0x1416787b4: mov r14, qword ptr [rbp - 0xf8]
    r14 = v16678;

    // 0x1416787cb: mov r9, r10
    r9 = v19105;

    // 0x1416787fa: mov rdx, r8
    rdx = v19301;

    // 0x14167880e: mov rbx, rax
    rbx = v19378;

    // 0x141678821: mov r10, qword ptr [rbp - 0x20]
    r10 = v19016;

    // 0x141678834: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18992;

    // 0x14167883b: mov rax, qword ptr [rbp - 0x78]
    rax = v19067;

    // 0x141678871: mov rsi, r13
    rsi = v19220;

    // 0x14167888e: mov rdx, r14
    rdx = v19274;

    // 0x1416788cd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17804;

    // 0x1416788d1: mov r12, rsi
    r12 = v19619;

    // 0x1416788db: mov rax, qword ptr [rbp - 0x70]
    rax = v18992;

    // 0x1416788e2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v19067;

    // 0x1416788e9: mov rdi, r9
    rdi = v19299;

    // 0x1416788f9: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v10876;

    // 0x141678923: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19438;

    // 0x141678950: mov rbx, rcx
    rbx = v19913;

    // 0x141678974: mov rdx, r12
    rdx = v19786;

    // 0x141678986: mov rsi, rdx
    rsi = v20093;

    // 0x1416789a8: mov rsi, qword ptr [rbp - 0x2d8]
    rsi = v11607;

    // 0x1416789b7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v19278;

    // 0x1416789c2: mov rax, qword ptr [rbp - 0x68]
    rax = v19403;

    // 0x1416789f3: mov r12, rsi
    r12 = v20156;

    // 0x141678a37: mov rax, qword ptr [rbp - 0xc8]
    rax = v9511;

    // 0x141678a4b: mov rax, rdi
    rax = v20402;

    // 0x141678a78: mov r12, qword ptr [rbp - 0x68]
    r12 = v20253;

    // 0x141678a81: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v13796;

    // 0x141678ac7: mov r10, qword ptr [rbp - 0x70]
    r10 = v18992;

    // 0x141678ace: mov rdi, qword ptr [rbp - 0x78]
    rdi = v19067;

    // 0x141678ad5: mov r8, qword ptr [rbp - 0xe0]
    r8 = v19299;

    // 0x141678b1f: mov r8, qword ptr [rbp - 0x80]
    r8 = v19438;

    // 0x141678b7b: mov r8, qword ptr [rbp - 0x68]
    r8 = v20253;

    // 0x141678bcc: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3993;

    // 0x141678be1: mov rdx, rsi
    rdx = v21170;

    // 0x141678be4: mov r15, rsi
    r15 = v21170;

    // 0x141678c3f: mov r13, qword ptr [rbp - 0x180]
    r13 = v3438;

    // 0x141678c46: mov r8, qword ptr [rbp - 0x120]
    r8 = v5666;

    // 0x141678c51: mov r8, qword ptr [rbp - 0x2e0]
    r8 = v5747;

    // 0x141678c5c: mov r8, qword ptr [rbp - 0x160]
    r8 = v18690;

    // 0x141678c67: mov r8, qword ptr [rbp - 0x158]
    r8 = v18709;

    // 0x141678c72: mov r8, qword ptr [rbp - 0x178]
    r8 = v18868;

    // 0x141678c7d: mov r8, qword ptr [rbp - 0x128]
    r8 = v18951;

    // 0x141678c9d: mov r10, qword ptr [rbp - 0x50]
    r10 = v15025;

    // 0x141678ca8: mov r11, r10
    r11 = v21438;

    // 0x141678cab: mov r10, qword ptr [rbp - 0x38]
    r10 = v15584;

    // 0x141678cba: mov r11, qword ptr [rbp - 0xe8]
    r11 = v16130;

    // 0x141678cc8: mov r10, qword ptr [rbp - 0xf8]
    r10 = v16678;

    // 0x141678cd6: mov r11, qword ptr [rbp - 0xf0]
    r11 = v17240;

    // 0x141678ce4: mov rbx, r11
    rbx = v21500;

    // 0x141678ce7: mov r10, qword ptr [rbp - 0x30]
    r10 = v17804;

    // 0x141678cef: mov r11, qword ptr [rbp - 0x108]
    r11 = v18369;

    // 0x141678d30: add rsi, rdx
    rsi = v21604;

    // 0x141678d3a: imul rsi, qword ptr [rbp - 0x110]
    rsi = v21608;

    // 0x141678d42: add rax, rsi
    rax = v21627;

    // 0x141678d50: add rcx, rax
    rcx = v21631;

    // 0x141678d5a: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3436;

    // 0x141678d61: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v5431;

    // 0x141678d68: sub rcx, r8
    rcx = t177;

    // 0x141678d6b: mov r10, qword ptr [rbp - 0x190]
    r10 = v4152;

    // 0x141678d72: or r10, qword ptr [rbp - 0x198]
    r10 = v21682;

    // 0x141678d79: or r10, qword ptr [rbp - 0xd0]
    r10 = v21684;

    // 0x141678d80: mov rax, r10
    rax = v21691;

    // 0x141678d83: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4490;

    // 0x141678d8a: or rax, rdx
    rax = v21698;

    // 0x141678d8d: imul rax, rcx
    rax = v21674;

    // 0x141678db6: mov rdi, rsi
    rdi = v21732;

    // 0x141678dbc: lea rcx, [rax + r8]
    rcx = t178;

    // 0x141678dc0: sub rdi, rax
    rdi = t179;

    // 0x141678dc3: mov rax, qword ptr [rbp - 0xb8]
    rax = v5725;

    // 0x141678dce: add rdi, rcx
    rdi = v21750;

    // 0x141678dd1: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4923;

    // 0x141678dd8: mov r8, qword ptr [rbp - 0x2f0]
    r8 = v5448;

    // 0x141678ddf: sub rcx, r8
    rcx = t180;

    // 0x141678de2: or r10, rax
    r10 = v21691;

    // 0x141678de5: or r10, rdx
    r10 = v21786;

    // 0x141678de8: imul r10, rcx
    r10 = v21778;

    // 0x141678dec: add r10, r8
    r10 = t181;

    // 0x141678df9: mov rcx, qword ptr [rbp - 0x300]
    rcx = v4949;

    // 0x141678e0e: mov rax, rcx
    rax = v21814;

    // 0x141678e18: mov r9, rdx
    r9 = v21825;

    // 0x141678e1b: add r9, r8
    r9 = v21816;

    // 0x141678e1e: mov r13, qword ptr [rbp - 0x308]
    r13 = v4936;

    // 0x141678e33: mov rax, rcx
    rax = v21814;

    // 0x141678e39: mov r11, rax
    r11 = v21860;

    // 0x141678e3c: add rbx, r9
    rbx = v21842;

    // 0x141678e4d: add rdx, r14
    rdx = v21877;

    // 0x141678e54: add r15, rdx
    r15 = v21881;

    // 0x141678e61: mov rax, qword ptr [rbp - 0x118]
    rax = v5492;

    // 0x141678e79: mov r9, rax
    r9 = v21911;

    // 0x141678e7c: mov r8, rdx
    r8 = v21912;

    // 0x141678e7f: add r8, r12
    r8 = v21905;

    // 0x141678e82: add r9, r11
    r9 = v21865;

    // 0x141678e88: mov r15, qword ptr [rbp - 0x180]
    r15 = v3438;

    // 0x141678e96: mov rax, qword ptr [rbp - 0xd8]
    rax = v5881;

    // 0x141678ea5: mov r12, qword ptr [rbp - 0x10]
    r12 = v21824;

    // 0x141678ea9: add r12, r9
    r12 = v21963;

    // 0x141678eb9: mov rax, rcx
    rax = v21814;

    // 0x141678ebf: add rdx, r14
    rdx = v21877;

    // 0x141678ec6: add r13, rdx
    r13 = v21994;

    // 0x141678ec9: sub rax, r9
    rax = v21989;

    // 0x141678ecc: sbb r13, r8
    r13 = v22006;

    // 0x141678ecf: mov rcx, qword ptr [rbp - 0x100]
    rcx = v18609;

    // 0x141678edd: mov rdi, rdx
    rdi = v22037;

    // 0x141678ee0: or rdi, r13
    rdi = v22032;

    // 0x141678ee3: add rax, r12
    rax = v21969;

    // 0x141678ee9: mov r13, r15
    r13 = v21944;

    // 0x141678efa: mov rax, qword ptr [rbp - 0x310]
    rax = v4962;

    // 0x141678f01: sub rsi, rax
    rsi = t182;

    // 0x141678f0c: add rsi, rax
    rsi = v22090;

    // 0x141678f19: mov rcx, qword ptr [rbp - 0x318]
    rcx = v4988;

    // 0x141678f2e: mov rax, rcx
    rax = v22114;

    // 0x141678f38: add rdx, r8
    rdx = v22116;

    // 0x141678f3b: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v4975;

    // 0x141678f46: add r10, rdx
    r10 = v22140;

    // 0x141678f53: mov rax, rcx
    rax = v22114;

    // 0x141678f59: mov r8, rax
    r8 = v22166;

    // 0x141678f6a: add rdx, r11
    rdx = v22175;

    // 0x141678f71: add r14, rdx
    r14 = v22179;

    // 0x141678f8d: mov rax, qword ptr [rbp - 0x38]
    rax = v15584;

    // 0x141678faa: mov rax, qword ptr [rbp - 0x138]
    rax = v16717;

    // 0x141678fc2: and rbx, rax
    rbx = v22291;

    // 0x141678fc5: mov rax, qword ptr [rbp - 0x130]
    rax = v17283;

    // 0x141678fdd: and rbx, rax
    rbx = v22316;

    // 0x141678fe0: mov rax, qword ptr [rbp - 0x30]
    rax = v17804;

    // 0x141678ff7: and rbx, rax
    rbx = v22349;

    // 0x141678ffa: mov rax, qword ptr [rbp - 0x108]
    rax = v18369;

    // 0x141679014: mov rax, qword ptr [rbp - 0x18]
    rax = v13842;

    // 0x141679029: mov r9, rax
    r9 = v22392;

    // 0x141679036: add r9, r8
    r9 = v22397;

    // 0x141679039: adc rbx, r14
    rbx = v22411;

    // 0x141679043: mov rax, qword ptr [rbp - 0xd8]
    rax = v5881;

    // 0x14167904a: imul rbx, rax
    rbx = v22427;

    // 0x14167904e: imul r9, rax
    r9 = v22419;

    // 0x141679052: mov r14, qword ptr [rbp - 0x10]
    r14 = v22124;

    // 0x141679056: add r14, r9
    r14 = v22452;

    // 0x141679059: adc r10, rbx
    r10 = v22448;

    // 0x141679066: mov rax, rcx
    rax = v22114;

    // 0x14167906c: add rdx, r11
    rdx = v22175;

    // 0x14167906f: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4975;

    // 0x14167907a: add r8, rdx
    r8 = v22483;

    // 0x141679083: mov rcx, qword ptr [rbp - 0x100]
    rcx = v18609;

    // 0x141679091: or rdx, r8
    rdx = v22523;

    // 0x141679094: add rax, r14
    rax = v22458;

    // 0x141679097: adc rdx, r10
    rdx = v22466;

    // 0x1416790af: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v4884;

    // 0x1416790b6: mov rax, r9
    rax = v22588;

    // 0x1416790b9: mov rsi, qword ptr [rbp - 0x320]
    rsi = v5465;

    // 0x1416790d0: imul rcx, qword ptr [rbp - 0x190]
    rcx = v22604;

    // 0x141679101: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5385;

    // 0x141679114: add rsi, rdx
    rsi = v22665;

    // 0x141679117: sub rax, rdx
    rax = v22673;

    // 0x141679127: mov r10, qword ptr [rbp - 0x170]
    r10 = v18822;

    // 0x141679132: add rcx, rsi
    rcx = v22681;

    // 0x141679149: mov r8, qword ptr [rbp - 0x340]
    r8 = v3006;

    // 0x141679150: mov rdx, r9
    rdx = v22588;

    // 0x14167917b: add rdx, qword ptr [rbp - 0x328]
    rdx = t183;

    // 0x141679182: sub rdx, rsi
    rdx = v22785;

    // 0x14167918f: add rdi, rdx
    rdi = t184;

    // 0x14167919a: add rsi, rax
    rsi = v22734;

    // 0x1416791aa: add rax, rdi
    rax = v22825;

    // 0x1416791b4: add rcx, qword ptr [rbp - 0x338]
    rcx = t185;

    // 0x1416791d4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v18738;

    // 0x1416791db: imul rdx, rcx
    rdx = v22875;

    // 0x1416791e9: imul rcx, rax
    rcx = v22889;

    // 0x1416791fe: sub rcx, rax
    rcx = v22891;

    // 0x141679201: mov rsi, rcx
    rsi = v22909;

    // 0x14167921c: add rdx, rax
    rdx = v22933;

    // 0x14167921f: add rdx, rcx
    rdx = v22941;

    // 0x14167922f: add rax, qword ptr [rbp - 0x120]
    rax = t186;

    // 0x141679236: mov r12, r13
    r12 = v22066;

    // 0x141679240: pop rbp
    rbp = v2057;

    // 0x141675753: mov rbp, rsp
    rbp = v22990;

    // 0x141675756: sub rsp, 0x350
    rsp = 0x7fff001feae0;

    // 0x14167575d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v21388;

    // 0x14167577e: mov rbx, rdx
    rbx = v23016;

    // 0x141675781: mov r8, rdx
    r8 = v23016;

    // 0x1416757a4: or r13, rcx
    r13 = 0x7fff001ff050;

    // 0x1416757a7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v22713;

    // 0x1416757db: mov rsi, r14
    rsi = v23113;

    // 0x1416757e9: mov r11, rdx
    r11 = v23111;

    // 0x141675813: sub rdx, rsi
    rdx = v23178;

    // 0x141675823: mov r15, rsi
    r15 = v23196;

    // 0x141675840: mov r9, rdi
    r9 = v23085;

    // 0x141675843: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14167587a: add rsi, rdi
    rsi = v23286;

    // 0x1416758ae: mov rsi, r14
    rsi = v23113;

    // 0x1416758e5: mov rsi, r14
    rsi = v23113;

    // 0x14167590c: or rbx, rsi
    rbx = 0x7fff001ff0f0;

    // 0x141675913: mov rdx, r14
    rdx = v23113;

    // 0x141675921: mov r8, r11
    r8 = v23140;

    // 0x141675924: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14167592c: mov rdx, r14
    rdx = v23113;

    // 0x14167592f: sub rdx, r15
    rdx = t187;

    // 0x141675932: mov r10, rdx
    r10 = v23576;

    // 0x14167594d: mov rdx, r15
    rdx = v23572;

    // 0x141675950: and rdx, rax
    rdx = t188;

    // 0x141675953: lea rsi, [r15 + 0x10]
    rsi = t189;

    // 0x141675957: and rsi, rax
    rsi = t190;

    // 0x141675960: imul r10, rax
    r10 = v23584;

    // 0x14167596b: mov rdi, qword ptr [r12 + 0x150]
    rdi = v21766;

    // 0x141675973: mov r11, r12
    r11 = v22975;

    // 0x141675976: mov rcx, r14
    rcx = v23113;

    // 0x141675979: sub rcx, rdi
    rcx = t191;

    // 0x141675983: mov r10, rax
    r10 = v23639;

    // 0x141675986: imul r10, rcx
    r10 = v23662;

    // 0x14167598e: mov r10, r15
    r10 = v23572;

    // 0x141675991: shr r10, 0x22
    r10 = t192;

    // 0x141675998: adc r10d, 0
    r10 = t193;

    // 0x14167599c: shl r10, 0x22
    r10 = t194;

    // 0x1416759a0: or r10, rsi
    r10 = t195;

    // 0x1416759b4: mov r12, r9
    r12 = v23224;

    // 0x1416759b7: sub rcx, rsi
    rcx = t196;

    // 0x1416759c4: add rdx, rcx
    rdx = t197;

    // 0x1416759c7: sub r14, r10
    r14 = t198;

    // 0x1416759ca: imul r14, rax
    r14 = v23778;

    // 0x1416759d2: imul rdx, rax
    rdx = v23770;

    // 0x1416759d6: add rsi, rdi
    rsi = t199;

    // 0x1416759d9: add rsi, rdx
    rsi = t200;

    // 0x1416759e3: mov rax, qword ptr [r11 + 8]
    rax = v21336;

    // 0x14043f233: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x14043f238;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x14043f242: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d00876: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d00887: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141675752: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141675773: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v2792;

    // 0x141675795: cmp rcx, 0x50
    *(bytes<0>*)<sym> = 0x4897b000;

    // 0x1416757b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x294aa572600aef;

    // 0x1416757c9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x294aa572600af0;

    // 0x1416757e5: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2905;

    // 0x1416757f9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x88e7708e677371a2;

    // 0x14167584b: mov qword ptr [rbp - 0x340], rdi
    *(uint64_t*)0x7fff001feaf0 = v3006;

    // 0x141675872: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v2939;

    // 0x14167587d: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3070;

    // 0x141675888: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v3089;

    // 0x14167589b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x4897b000;

    // 0x1416758aa: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3140;

    // 0x1416758b8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3168;

    // 0x1416758c5: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v2815;

    // 0x1416758cf: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x4897b000;

    // 0x1416758de: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3230;

    // 0x1416758ef: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3258;

    // 0x141675902: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x4897b000;

    // 0x14167590f: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x14167591d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3335;

    // 0x141675941: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xea25f63e8e6dc4ce;

    // 0x141675964: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3421;

    // 0x14167597c: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t285;
    *(uint8_t*)0x7fff001fec56 = t286;
    *(uint8_t*)0x7fff001fec55 = t287;
    *(uint8_t*)0x7fff001fec54 = t288;
    *(uint8_t*)0x7fff001fec53 = t289;
    *(uint8_t*)0x7fff001fec52 = t290;
    *(uint8_t*)0x7fff001fec51 = t291;
    *(uint64_t*)0x7fff001fec50 = v3436;

    // 0x14167598a: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3463;

    // 0x141675995: cmp rsi, rdx
    *(bytes<0>*)<sym> = t292;

    // 0x141675998: adc r10d, 0
    *(bytes<0>*)<sym> = t293;

    // 0x1416759a3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t294;
    *(uint8_t*)0x7fff001fede6 = t295;
    *(uint8_t*)0x7fff001fede5 = t296;
    *(uint8_t*)0x7fff001fede4 = t297;
    *(uint8_t*)0x7fff001fede3 = t298;
    *(uint8_t*)0x7fff001fede2 = t299;
    *(uint8_t*)0x7fff001fede1 = t300;
    *(uint64_t*)0x7fff001fede0 = v3511;

    // 0x1416759ce: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3566;

    // 0x1416759dc: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t301;
    *(uint8_t*)0x7fff001fed16 = t302;
    *(uint8_t*)0x7fff001fed15 = t303;
    *(uint8_t*)0x7fff001fed14 = t304;
    *(uint8_t*)0x7fff001fed13 = t305;
    *(uint8_t*)0x7fff001fed12 = t306;
    *(uint8_t*)0x7fff001fed11 = t307;
    *(uint64_t*)0x7fff001fed10 = v3593;

    // 0x1416759e7: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v3438;

    // 0x141675aa2: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t308;
    *(uint8_t*)0x7fff001fed8e = t309;
    *(uint8_t*)0x7fff001fed8d = t310;
    *(uint8_t*)0x7fff001fed8c = t311;
    *(uint8_t*)0x7fff001fed8b = t312;
    *(uint8_t*)0x7fff001fed8a = t313;
    *(uint8_t*)0x7fff001fed89 = t314;
    *(uint64_t*)0x7fff001fed88 = v3629;

    // 0x141675b1a: cmp rbx, rax
    *(bytes<0>*)<sym> = t315;

    // 0x141675b25: and eax, esi
    *(bytes<0>*)<sym> = t316;

    // 0x141675b90: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3350;

    // 0x141675bac: mov qword ptr [rbp - 0x338], r10
    *(uint8_t*)0x7fff001feaff = t317;
    *(uint8_t*)0x7fff001feafe = t318;
    *(uint8_t*)0x7fff001feafd = t319;
    *(uint8_t*)0x7fff001feafc = t320;
    *(uint8_t*)0x7fff001feafb = t321;
    *(uint8_t*)0x7fff001feafa = t322;
    *(uint8_t*)0x7fff001feaf9 = t323;
    *(uint64_t*)0x7fff001feaf8 = v3991;

    // 0x141675bbe: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4152;

    // 0x141675bd6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xaed1eecc560b25bd;

    // 0x141675c1c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x68c26afced80466b;

    // 0x141675c22: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4267;

    // 0x141675c36: mov qword ptr [rbp - 0x2f8], r11
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v3993;

    // 0x141675c74: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaa68476c5cd115d8;

    // 0x141675c7c: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141675cae: mov qword ptr [rbp - 0x330], r9
    *(uint8_t*)0x7fff001feb07 = 0x11;
    *(uint8_t*)0x7fff001feb06 = 0xbd;
    *(uint8_t*)0x7fff001feb05 = 0xfb;
    *(uint8_t*)0x7fff001feb04 = 0x20;
    *(uint8_t*)0x7fff001feb03 = 0xaa;
    *(uint8_t*)0x7fff001feb02 = 0x42;
    *(uint8_t*)0x7fff001feb01 = 0x17;
    *(uint64_t*)0x7fff001feb00 = v4444;

    // 0x141675cce: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4490;

    // 0x141675d5b: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4649;

    // 0x141675d73: cmp rdx, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x141675db3: cmp rsi, rax
    *(bytes<0>*)<sym> = t325;

    // 0x141675dc7: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t326;
    *(uint8_t*)0x7fff001fecbe = t327;
    *(uint8_t*)0x7fff001fecbd = t328;
    *(uint8_t*)0x7fff001fecbc = t329;
    *(uint8_t*)0x7fff001fecbb = t330;
    *(uint8_t*)0x7fff001fecba = t331;
    *(uint8_t*)0x7fff001fecb9 = t332;
    *(uint64_t*)0x7fff001fecb8 = v4510;

    // 0x141675dfa: cmp rsi, rax
    *(bytes<0>*)<sym> = t333;

    // 0x141675e2f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xc7;
    *(uint8_t*)0x7fff001fec5e = 0xfc;
    *(uint8_t*)0x7fff001fec5d = 0x11;
    *(uint8_t*)0x7fff001fec5c = 0x83;
    *(uint8_t*)0x7fff001fec5b = 0x3a;
    *(uint8_t*)0x7fff001fec5a = 0x8d;
    *(uint8_t*)0x7fff001fec59 = 0xd3;
    *(uint64_t*)0x7fff001fec58 = v4884;

    // 0x141675e3b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4897;

    // 0x141675e44: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4910;

    // 0x141675e50: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t334;
    *(uint8_t*)0x7fff001fec76 = t335;
    *(uint8_t*)0x7fff001fec75 = t336;
    *(uint8_t*)0x7fff001fec74 = t337;
    *(uint8_t*)0x7fff001fec73 = t338;
    *(uint8_t*)0x7fff001fec72 = t339;
    *(uint8_t*)0x7fff001fec71 = t340;
    *(uint64_t*)0x7fff001fec70 = v4923;

    // 0x141675e5f: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v4936;

    // 0x141675e6e: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v4949;

    // 0x141675e7d: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = t341;
    *(uint8_t*)0x7fff001feb26 = t342;
    *(uint8_t*)0x7fff001feb25 = t343;
    *(uint8_t*)0x7fff001feb24 = t344;
    *(uint8_t*)0x7fff001feb23 = t345;
    *(uint8_t*)0x7fff001feb22 = t346;
    *(uint8_t*)0x7fff001feb21 = t347;
    *(uint64_t*)0x7fff001feb20 = v4962;

    // 0x141675e8c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4975;

    // 0x141675e9b: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4988;

    // 0x141675eb0: mov qword ptr [r9 + rdx], rcx
    *(uint8_t*)0x7fff001feae7 = 0xe;
    *(uint8_t*)0x7fff001feae6 = 0x9c;
    *(uint8_t*)0x7fff001feae5 = 0x7a;
    *(uint8_t*)0x7fff001feae4 = 0x56;
    *(uint8_t*)0x7fff001feae3 = 0x2c;
    *(uint8_t*)0x7fff001feae2 = 0xde;
    *(uint8_t*)0x7fff001feae1 = 0x88;
    *(uint64_t*)0x7fff001feae0 = v5001;

    // 0x141675ebe: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = t348;
    *(uint8_t*)0x7fff001feb0e = t349;
    *(uint8_t*)0x7fff001feb0d = t350;
    *(uint8_t*)0x7fff001feb0c = t351;
    *(uint8_t*)0x7fff001feb0b = t352;
    *(uint8_t*)0x7fff001feb0a = t353;
    *(uint8_t*)0x7fff001feb09 = t354;
    *(uint64_t*)0x7fff001feb08 = v5027;

    // 0x141675fc7: movzx edx, dl
    *(bytes<0>*)<sym> = t355;
    *(bytes<0>*)<sym> = t356;

    // 0x141675fcd: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v5352;

    // 0x141676013: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0xe;
    *(uint8_t*)0x7fff001feb4e = 0x9c;
    *(uint8_t*)0x7fff001feb4d = 0x7a;
    *(uint8_t*)0x7fff001feb4c = 0x56;
    *(uint8_t*)0x7fff001feb4b = 0x2c;
    *(uint8_t*)0x7fff001feb4a = 0xde;
    *(uint8_t*)0x7fff001feb49 = 0x88;
    *(uint64_t*)0x7fff001feb48 = v5431;

    // 0x14167602c: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0xe;
    *(uint8_t*)0x7fff001feb46 = 0x9c;
    *(uint8_t*)0x7fff001feb45 = 0x7a;
    *(uint8_t*)0x7fff001feb44 = 0x56;
    *(uint8_t*)0x7fff001feb43 = 0x2c;
    *(uint8_t*)0x7fff001feb42 = 0xde;
    *(uint8_t*)0x7fff001feb41 = 0x88;
    *(uint64_t*)0x7fff001feb40 = v5448;

    // 0x14167603f: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0xe;
    *(uint8_t*)0x7fff001feb16 = 0x9c;
    *(uint8_t*)0x7fff001feb15 = 0x7a;
    *(uint8_t*)0x7fff001feb14 = 0x56;
    *(uint8_t*)0x7fff001feb13 = 0x2c;
    *(uint8_t*)0x7fff001feb12 = 0xde;
    *(uint8_t*)0x7fff001feb11 = 0x88;
    *(uint64_t*)0x7fff001feb10 = v5465;

    // 0x14167606e: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5492;

    // 0x141676089: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1416760e6: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5634;

    // 0x1416760fd: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t357;
    *(uint8_t*)0x7fff001fed16 = t358;
    *(uint8_t*)0x7fff001fed15 = t359;
    *(uint8_t*)0x7fff001fed14 = t360;
    *(uint8_t*)0x7fff001fed13 = t361;
    *(uint8_t*)0x7fff001fed12 = t362;
    *(uint8_t*)0x7fff001fed11 = t363;
    *(uint64_t*)0x7fff001fed10 = v5666;

    // 0x14167610e: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x5d;
    *(uint8_t*)0x7fff001fec6e = 0x88;
    *(uint8_t*)0x7fff001fec6d = 0xea;
    *(uint8_t*)0x7fff001fec6c = 0x97;
    *(uint8_t*)0x7fff001fec6b = 0x38;
    *(uint8_t*)0x7fff001fec6a = 0x6b;
    *(uint8_t*)0x7fff001fec69 = 0xbc;
    *(uint64_t*)0x7fff001fec68 = v5385;

    // 0x141676132: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5725;

    // 0x141676140: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t364;
    *(uint8_t*)0x7fff001feb56 = t365;
    *(uint8_t*)0x7fff001feb55 = t366;
    *(uint8_t*)0x7fff001feb54 = t367;
    *(uint8_t*)0x7fff001feb53 = t368;
    *(uint8_t*)0x7fff001feb52 = t369;
    *(uint8_t*)0x7fff001feb51 = t370;
    *(uint64_t*)0x7fff001feb50 = v5747;

    // 0x141676169: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5778;

    // 0x14167617e: mov qword ptr [rbp - 0x170], r8
    *(uint64_t*)0x7fff001fecc0 = v5808;

    // 0x1416761a7: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x1416761b4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5881;

    // 0x1416761cb: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v5903;

    // 0x1416761e0: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v5921;

    // 0x1416761f1: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5948;

    // 0x141676226: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676230: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167625f: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676265: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676273: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416763a7: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416763ae: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416763d6: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416763e8: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416763f2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676502: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7057;

    // 0x141676535: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167653c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676564: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676576: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676580: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167668d: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v7638;

    // 0x1416766bf: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416766c8: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416766f6: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416766fd: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167670b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676818: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8226;

    // 0x141676837: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8267;

    // 0x141676868: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14167687b: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x14167688b: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676891: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416768c4: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416768cb: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416768d6: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416769e0: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1416769eb: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1416769fd: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141676a16: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141676a2f: mov dword ptr [rbp - 0xf0], r8d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x141676a3d: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676a48: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676a6e: mov dword ptr [rbp - 0x30], ebx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141676a7e: mov dword ptr [rbp - 0xf8], r12d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x141676a8c: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676a93: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676aa1: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676bb4: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9511;

    // 0x141676bcd: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141676be2: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141676bfd: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x141676c1e: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676c25: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676c5b: mov dword ptr [rbp - 0x138], r9d
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141676c71: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676c78: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676c84: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676d91: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10189;

    // 0x141676dac: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141676dbe: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x141676dd8: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10301;

    // 0x141676ded: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10330;

    // 0x141676dfb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676e05: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676e29: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141676e47: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676e5a: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676e64: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141676f74: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10876;

    // 0x141676f89: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v10905;

    // 0x141676f97: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v10928;

    // 0x141676fb1: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10966;

    // 0x141676fcc: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v11011;

    // 0x141676fe2: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9620;

    // 0x141676fed: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11060;

    // 0x141676fff: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677006: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677030: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v11172;

    // 0x141677045: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11201;

    // 0x141677053: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677063: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677069: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416770ed: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416770f3: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14167712f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677136: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x141677174: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167717a: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x83;
    *(uint8_t*)0x7fff001feb5e = 0xf5;
    *(uint8_t*)0x7fff001feb5d = 0x65;
    *(uint8_t*)0x7fff001feb5c = 0x98;
    *(uint8_t*)0x7fff001feb5b = 0x5a;
    *(uint8_t*)0x7fff001feb5a = 0x3c;
    *(uint8_t*)0x7fff001feb59 = 0x56;
    *(uint64_t*)0x7fff001feb58 = v11607;

    // 0x141677197: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v11663;

    // 0x1416771b8: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v11703;

    // 0x1416771d2: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v11748;

    // 0x1416771ed: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v11786;

    // 0x1416771fb: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677206: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167722e: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v11898;

    // 0x141677243: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v11927;

    // 0x141677251: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677262: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677268: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416772f0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416772f6: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141677332: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677339: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141677377: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416773a2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12374;

    // 0x1416773ad: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v12394;

    // 0x1416773c2: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v12423;

    // 0x1416773de: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12475;

    // 0x1416773f3: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v12504;

    // 0x141677405: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167740c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167742f: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v12608;

    // 0x141677444: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v12637;

    // 0x14167745a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167745f: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167746d: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677578: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13063;

    // 0x141677598: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13104;

    // 0x1416775b2: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v13149;

    // 0x1416775cb: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v13187;

    // 0x1416775e6: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13232;

    // 0x141677603: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v13270;

    // 0x14167760e: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677614: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167763c: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v13373;

    // 0x14167764e: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v13400;

    // 0x141677659: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167766b: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677671: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167777b: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13796;

    // 0x1416777af: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416777b4: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416777e3: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416777f6: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416777fe: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167790f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14365;

    // 0x141677916: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v14382;

    // 0x141677922: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v14403;

    // 0x141677929: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v13842;

    // 0x141677937: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0xff;
    *(uint8_t*)0x7fff001fec4e = 0xff;
    *(uint8_t*)0x7fff001fec4d = 0xff;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0xff;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0xff;
    *(uint64_t*)0x7fff001fec48 = v14436;

    // 0x141677947: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v14465;

    // 0x141677957: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint64_t*)0x7fff001fec38 = v14492;

    // 0x141677975: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167797e: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416779b4: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416779ba: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416779c8: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677adb: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v15025;

    // 0x141677aea: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint32_t*)0x7fff001fecf0 = 0xffffffff;

    // 0x141677b06: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677b10: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677b46: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677b4c: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677b5a: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677c6d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15584;

    // 0x141677c91: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677c9a: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677cca: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677cdf: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677ce8: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677e10: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint32_t*)0x7fff001fed9c = 0xffffffff;

    // 0x141677e3f: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677e47: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677e74: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677e86: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677e8c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677f9d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16678;

    // 0x141677fb6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v16717;

    // 0x141677fd2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677fda: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678013: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167801a: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678028: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167815d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17240;

    // 0x141678166: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v17283;

    // 0x141678199: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416781a2: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416781cf: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416781d5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416781e3: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416782fb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v17804;

    // 0x14167833f: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678348: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678375: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167837b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678389: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167841b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678422: mov byte ptr [rbp - 0x90], r11b
    *(uint8_t*)0x7fff001feda0 = 0x1;

    // 0x141678462: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678468: mov byte ptr [rbp - 0x88], bl
    *(uint8_t*)0x7fff001feda8 = 0x1;

    // 0x1416784a9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416784c3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v18369;

    // 0x1416784d8: cmp rdi, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1416784fb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141678571: movzx r15d, al
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x1416785b9: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18609;

    // 0x1416785cd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x8c;
    *(uint8_t*)0x7fff001fecd6 = 0x9f;
    *(uint8_t*)0x7fff001fecd5 = 0xd2;
    *(uint8_t*)0x7fff001fecd4 = 0x8c;
    *(uint8_t*)0x7fff001fecd3 = 0x17;
    *(uint8_t*)0x7fff001fecd2 = 0x2e;
    *(uint8_t*)0x7fff001fecd1 = 0x8d;
    *(uint64_t*)0x7fff001fecd0 = v18690;

    // 0x1416785d7: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xc9;
    *(uint8_t*)0x7fff001fecde = 0xa4;
    *(uint8_t*)0x7fff001fecdd = 0xd7;
    *(uint8_t*)0x7fff001fecdc = 0x4a;
    *(uint8_t*)0x7fff001fecdb = 0x8e;
    *(uint8_t*)0x7fff001fecda = 0x9f;
    *(uint8_t*)0x7fff001fecd9 = 0x71;
    *(uint64_t*)0x7fff001fecd8 = v18709;

    // 0x141678607: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18738;

    // 0x141678669: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v18822;

    // 0x141678684: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t373;
    *(uint8_t*)0x7fff001fecbe = t374;
    *(uint8_t*)0x7fff001fecbd = t375;
    *(uint8_t*)0x7fff001fecbc = t376;
    *(uint8_t*)0x7fff001fecbb = t377;
    *(uint8_t*)0x7fff001fecba = t378;
    *(uint8_t*)0x7fff001fecb9 = t379;
    *(uint64_t*)0x7fff001fecb8 = v18868;

    // 0x1416786d0: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18929;

    // 0x1416786de: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x1d;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xc7;
    *(uint8_t*)0x7fff001fed0c = 0x24;
    *(uint8_t*)0x7fff001fed0b = 0xd2;
    *(uint8_t*)0x7fff001fed0a = 0x1b;
    *(uint8_t*)0x7fff001fed09 = 0x30;
    *(uint64_t*)0x7fff001fed08 = v18951;

    // 0x14167870f: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x2;
    *(uint32_t*)0x7fff001feda4 = 0x2;

    // 0x141678718: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v19016;

    // 0x14167871c: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16130;

    // 0x141678729: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18992;

    // 0x14167872f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19067;

    // 0x14167877c: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x6;
    *(uint32_t*)0x7fff001fedac = 0x6;

    // 0x1416787c1: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v19278;

    // 0x1416787e8: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x141678807: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v19403;

    // 0x141678858: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v19438;

    // 0x14167886e: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x101;

    // 0x1416788c0: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x9;

    // 0x1416788ec: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19299;

    // 0x1416789ed: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v20253;

    // 0x141678a42: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0x3c;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint32_t*)0x7fff001fed88 = 0x5a3c5602;

    // 0x141678a4e: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v20402;

    // 0x141678a5f: mov dword ptr [rbp - 0x150], r13d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x141678a8d: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x10;

    // 0x141678bf6: cmp r10b, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141678c01: cmp r9b, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141678c1c: cmp r14b, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x141678c23: cmp bl, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x141678c3c: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678c4d: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t380;
    *(uint8_t*)0x7fff001fee46 = t381;
    *(uint8_t*)0x7fff001fee45 = t382;
    *(uint8_t*)0x7fff001fee44 = t383;
    *(uint8_t*)0x7fff001fee43 = t384;
    *(uint8_t*)0x7fff001fee42 = t385;
    *(uint8_t*)0x7fff001fee41 = t386;
    *(uint64_t*)0x7fff001fee40 = v21323;

    // 0x141678c58: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v21336;

    // 0x141678c63: mov qword ptr [r13 + 0x10], r8
    *(uint8_t*)0x7fff001fee57 = 0x8c;
    *(uint8_t*)0x7fff001fee56 = 0x9f;
    *(uint8_t*)0x7fff001fee55 = 0xd2;
    *(uint8_t*)0x7fff001fee54 = 0x8c;
    *(uint8_t*)0x7fff001fee53 = 0x17;
    *(uint8_t*)0x7fff001fee52 = 0x2e;
    *(uint8_t*)0x7fff001fee51 = 0x8d;
    *(uint64_t*)0x7fff001fee50 = v21349;

    // 0x141678c6e: mov qword ptr [r13 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0xc9;
    *(uint8_t*)0x7fff001fee5e = 0xa4;
    *(uint8_t*)0x7fff001fee5d = 0xd7;
    *(uint8_t*)0x7fff001fee5c = 0x4a;
    *(uint8_t*)0x7fff001fee5b = 0x8e;
    *(uint8_t*)0x7fff001fee5a = 0x9f;
    *(uint8_t*)0x7fff001fee59 = 0x71;
    *(uint64_t*)0x7fff001fee58 = v21362;

    // 0x141678c79: mov qword ptr [r13 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v21375;

    // 0x141678c84: mov qword ptr [r13 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x1d;
    *(uint8_t*)0x7fff001feeee = 0xff;
    *(uint8_t*)0x7fff001feeed = 0xc7;
    *(uint8_t*)0x7fff001feeec = 0x24;
    *(uint8_t*)0x7fff001feeeb = 0xd2;
    *(uint8_t*)0x7fff001feeea = 0x1b;
    *(uint8_t*)0x7fff001feee9 = 0x30;
    *(uint64_t*)0x7fff001feee8 = v21388;

    // 0x141678c95: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678d53: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x90;
    *(uint8_t*)0x7fff001fef36 = 0xa2;
    *(uint8_t*)0x7fff001fef35 = 0x41;
    *(uint8_t*)0x7fff001fef34 = 0x88;
    *(uint8_t*)0x7fff001fef33 = 0xbc;
    *(uint8_t*)0x7fff001fef32 = 0x4b;
    *(uint8_t*)0x7fff001fef31 = 0x74;
    *(uint64_t*)0x7fff001fef30 = v21651;

    // 0x141678e14: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21824;

    // 0x141678e8f: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v21766;

    // 0x141678eec: mov qword ptr [r15 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v21804;

    // 0x141678ef3: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v22050;

    // 0x141678f34: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22124;

    // 0x14167903c: mov qword ptr [r13 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v22058;

    // 0x14167909a: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
    *(uint64_t*)0x7fff001fefb0 = v22104;

    // 0x1416790a1: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x16;
    *(uint8_t*)0x7fff001fefbe = 0x3;
    *(uint8_t*)0x7fff001fefbd = 0xae;
    *(uint8_t*)0x7fff001fefbc = 0x50;
    *(uint8_t*)0x7fff001fefbb = 0xe8;
    *(uint8_t*)0x7fff001fefba = 0xa5;
    *(uint8_t*)0x7fff001fefb9 = 0x31;
    *(uint64_t*)0x7fff001fefb8 = v22539;

    // 0x1416790a8: mov qword ptr [r13 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x9e;
    *(uint8_t*)0x7fff001fefc6 = 0x8d;
    *(uint8_t*)0x7fff001fefc5 = 0x3f;
    *(uint8_t*)0x7fff001fefc4 = 0xcb;
    *(uint8_t*)0x7fff001fefc3 = 0x6f;
    *(uint8_t*)0x7fff001fefc2 = 0x36;
    *(uint8_t*)0x7fff001fefc1 = 0x2a;
    *(uint64_t*)0x7fff001fefc0 = v22547;

    // 0x141679135: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x53;
    *(uint8_t*)0x7fff001fefde = 0x6c;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x7e;
    *(uint8_t*)0x7fff001fefdb = 0xef;
    *(uint8_t*)0x7fff001fefda = 0x4;
    *(uint8_t*)0x7fff001fefd9 = 0x25;
    *(uint64_t*)0x7fff001fefd8 = v22713;

    // 0x1416791ad: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xfe;
    *(uint8_t*)0x7fff001fefe6 = 0x1c;
    *(uint8_t*)0x7fff001fefe5 = 0x89;
    *(uint8_t*)0x7fff001fefe4 = 0xa8;
    *(uint8_t*)0x7fff001fefe3 = 0x2e;
    *(uint8_t*)0x7fff001fefe2 = 0xd4;
    *(uint8_t*)0x7fff001fefe1 = 0x98;
    *(uint64_t*)0x7fff001fefe0 = v22833;

    // 0x1416791bb: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t422;
    *(uint8_t*)0x7fff001fefee = t423;
    *(uint8_t*)0x7fff001fefed = t424;
    *(uint8_t*)0x7fff001fefec = t425;
    *(uint8_t*)0x7fff001fefeb = t426;
    *(uint8_t*)0x7fff001fefea = t427;
    *(uint8_t*)0x7fff001fefe9 = t428;
    *(uint64_t*)0x7fff001fefe8 = v22852;

    // 0x141675752: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v22985;

    // 0x141675773: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x1d;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xc7;
    *(uint8_t*)0x7fff001fec7c = 0x24;
    *(uint8_t*)0x7fff001fec7b = 0xd2;
    *(uint8_t*)0x7fff001fec7a = 0x1b;
    *(uint8_t*)0x7fff001fec79 = 0x30;
    *(uint64_t*)0x7fff001fec78 = v23012;

    // 0x141675795: cmp rcx, 0x50
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1416757b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf60cc08d28f873eb;

    // 0x1416757c9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf60cc08d28f873ec;

    // 0x1416757e5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23125;

    // 0x1416757f9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7ecae6761e0bda9e;

    // 0x14167584b: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint8_t*)0x7fff001feaf3 = 0x40;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x3d;
    *(uint64_t*)0x7fff001feaf0 = v23226;

    // 0x141675872: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23159;

    // 0x14167587d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23290;

    // 0x141675888: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v23309;

    // 0x14167589b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1416758aa: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v23360;

    // 0x1416758b8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23388;

    // 0x1416758c5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v23035;

    // 0x1416758cf: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1416758de: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v23450;

    // 0x1416758ef: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v23478;

    // 0x141675902: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x14167590f: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v23527;

    // 0x14167591d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23555;

    // 0x141675941: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe0096c2645062dca;

    // 0x14167594a: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141675964: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t436;
    *(uint8_t*)0x7fff001fed6e = t437;
    *(uint8_t*)0x7fff001fed6d = t438;
    *(uint8_t*)0x7fff001fed6c = t439;
    *(uint8_t*)0x7fff001fed6b = t440;
    *(uint8_t*)0x7fff001fed6a = t441;
    *(uint8_t*)0x7fff001fed69 = t442;
    *(uint64_t*)0x7fff001fed68 = v23641;

    // 0x14167597c: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t443;
    *(uint8_t*)0x7fff001fec56 = t444;
    *(uint8_t*)0x7fff001fec55 = t445;
    *(uint8_t*)0x7fff001fec54 = t446;
    *(uint8_t*)0x7fff001fec53 = t447;
    *(uint8_t*)0x7fff001fec52 = t448;
    *(uint8_t*)0x7fff001fec51 = t449;
    *(uint64_t*)0x7fff001fec50 = v23656;

    // 0x14167598a: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t450;
    *(uint8_t*)0x7fff001fee16 = t451;
    *(uint8_t*)0x7fff001fee15 = t452;
    *(uint8_t*)0x7fff001fee14 = t453;
    *(uint8_t*)0x7fff001fee13 = t454;
    *(uint8_t*)0x7fff001fee12 = t455;
    *(uint8_t*)0x7fff001fee11 = t456;
    *(uint64_t*)0x7fff001fee10 = v23683;

    // 0x141675995: cmp rsi, rdx
    *(bytes<0>*)<sym> = t457;

    // 0x141675998: adc r10d, 0
    *(bytes<0>*)<sym> = t458;

    // 0x1416759a3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t459;
    *(uint8_t*)0x7fff001fede6 = t460;
    *(uint8_t*)0x7fff001fede5 = t461;
    *(uint8_t*)0x7fff001fede4 = t462;
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint64_t*)0x7fff001fede0 = v23731;

    // 0x1416759ce: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t466;
    *(uint8_t*)0x7fff001fedee = t467;
    *(uint8_t*)0x7fff001feded = t468;
    *(uint8_t*)0x7fff001fedec = t469;
    *(uint8_t*)0x7fff001fedeb = t470;
    *(uint8_t*)0x7fff001fedea = t471;
    *(uint8_t*)0x7fff001fede9 = t472;
    *(uint64_t*)0x7fff001fede8 = v23786;

    // 0x1416759dc: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t473;
    *(uint8_t*)0x7fff001fed16 = t474;
    *(uint8_t*)0x7fff001fed15 = t475;
    *(uint8_t*)0x7fff001fed14 = t476;
    *(uint8_t*)0x7fff001fed13 = t477;
    *(uint8_t*)0x7fff001fed12 = t478;
    *(uint8_t*)0x7fff001fed11 = t479;
    *(uint64_t*)0x7fff001fed10 = v23813;
```
