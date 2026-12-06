# Devirtualized pseudocode — chain driver_140494f08

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494f08` |
| seed | `0xfce44511ac0c796b` |
| insns_emulated | `4000` |
| expected_insns | `3824` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140043cb8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3628 |
| raw mem_writes | 2499 |
| stmts after lifting | 6127 |
| constant-only writes before fold | 4369 |
| constant-only writes after fold  | 4369 |
| byte-stores coalesced | 275 |
| stmts killed by DCE | 3137 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xb2112bdd498e150
   rcx = 0x38
   rdx = 0x40
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee90
   rip = 0x140043cbc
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
   t14 = (v3585 + v3581)
   t15 = (v3627 ^ v3625)
   t16 = (v3631 * v3625)
   t17 = (v3642 >> 0x3c)
   t18 = (v3651 >> 0x20)
   t19 = (v3653 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t20 = (v3669 ^ v3667)
   t21 = (v3671 * v3667)
   t22 = (v3682 >> 0x3c)
   t23 = (v3691 >> 0x20)
   t24 = (v3693 >> (zext<64>(extract<7:0>(v3684)) & 0x3f))
   t25 = (v3660 ^ v3638)
   t26 = (v3707 * v3625)
   t27 = (v3700 ^ v3678)
   t28 = (v3718 * v3667)
   t29 = (v3714 ^ v3725)
   t30 = (v3736 + v3729)
   t31 = (v3748 ^ v3746)
   t32 = (v3750 * v3746)
   t33 = (v3761 >> 0x3c)
   t34 = (v3770 >> 0x20)
   t35 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t36 = (v3779 ^ v3757)
   t37 = (v3786 * v3746)
   t38 = (v3793 ^ v3725)
   t39 = (v3804 ^ v3797)
   t40 = (v3815 ^ v3813)
   t41 = (v3828 * v3813)
   t42 = (v3839 >> 0x3c)
   t43 = (v3848 >> 0x20)
   t44 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t45 = (v3857 ^ v3835)
   t46 = (v3864 * v3813)
   t47 = (v3871 ^ v3725)
   t48 = (v3882 ^ v3875)
   t49 = (v3884 | v3806)
   t50 = concat(0x0, ((v3903 == 1) ? 0x1 : 0x0))
   t51 = (v3909 ^ v3907)
   t52 = (v3911 * v3907)
   t53 = (v3922 >> 0x3c)
   t54 = (v3931 >> 0x20)
   t55 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t56 = (v3940 ^ v3918)
   t57 = (v3947 * v3907)
   t58 = (v3954 ^ v3725)
   t59 = concat(0x0, ((v3973 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3979)
   t61 = (v3980 * v3738)
   t62 = (v4121 - v3991)
   t63 = (v4123 + v4142)
   t64 = (v4165 + v3991)
   t65 = (v4444 - v4462)
   t66 = (v4478 + v4470)
   t67 = (v4514 ^ v4512)
   t68 = (v4516 * v4512)
   t69 = (v4527 >> 0x3c)
   t70 = (v4536 >> 0x20)
   t71 = (v4538 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
   t72 = (v4545 ^ v4523)
   t73 = (v4564 * v4512)
   t74 = (v4577 ^ v4575)
   t75 = (v4579 * v4575)
   t76 = (v4590 >> 0x3c)
   t77 = (v4599 >> 0x20)
   t78 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t79 = (v4608 ^ v4586)
   t80 = (v4615 * v4575)
   t81 = (v4639 - v4556)
   t82 = (v4571 ^ v4622)
   t83 = (v4689 ^ v4687)
   t84 = (v4691 * v4687)
   t85 = (v4702 >> 0x3c)
   t86 = (v4711 >> 0x20)
   t87 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t88 = (v4720 ^ v4698)
   t89 = (v4727 * v4687)
   t90 = (v4734 ^ v4622)
   t91 = (v4761 ^ v4759)
   t92 = (v4774 * v4759)
   t93 = (v4785 >> 0x3c)
   t94 = (v4794 >> 0x20)
   t95 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t96 = (v4803 ^ v4781)
   t97 = (v4810 * v4759)
   t98 = (v4817 ^ v4622)
   t99 = (v4510 ^ v4846)
  t100 = (v4848 * v4846)
  t101 = (v4859 >> 0x3c)
  t102 = (v4868 >> 0x20)
  t103 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
  t104 = (v4877 ^ v4855)
  t105 = (v5016 * v4846)
  t106 = (v5023 ^ v4622)
  t107 = (v5045 - v4556)
  t108 = (v5047 - v4662)
  t109 = (v5065 ^ v5063)
  t110 = (v5067 * v5063)
  t111 = (v5078 >> 0x3c)
  t112 = (v5087 >> 0x20)
  t113 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t114 = (v5103 + v5055)
  t115 = (v5096 ^ v5074)
  t116 = (v5113 * v5063)
  t117 = (v5126 ^ v5124)
  t118 = (v5128 * v5124)
  t119 = (v5139 >> 0x3c)
  t120 = (v5148 >> 0x20)
  t121 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
  t122 = (v5157 ^ v5135)
  t123 = (v5164 * v5124)
  t124 = (v5171 ^ v5120)
  t125 = (v5184 ^ v5182)
  t126 = (v5186 * v5182)
  t127 = (v5197 >> 0x3c)
  t128 = (v5206 >> 0x20)
  t129 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
  t130 = (v5222 ^ v5175)
  t131 = (v5215 ^ v5193)
  t132 = (v5231 * v5182)
  t133 = (v5238 ^ v5120)
  t134 = (v5249 ^ v5242)
  t135 = (v5251 | v5224)
  t136 = (v5267 ^ v5265)
  t137 = (v5269 * v5265)
  t138 = (v5280 >> 0x3c)
  t139 = (v5289 >> 0x20)
  t140 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t141 = (v5298 ^ v5276)
  t142 = (v5305 * v5265)
  t143 = (v5312 ^ v5120)
  t144 = (v5323 ^ v5316)
  t145 = concat(0x6c72bb76ccc749, ((v4753 == 1) ? 0x1 : 0x0))
  t146 = concat(0x6c72bb76ccc749, (((v4753 == 1) ? 0x1 : 0x0) & ((v4681 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x6c72bb76ccc749, ((((v4753 == 1) ? 0x1 : 0x0) & ((v4681 == 1) ? 0x1 : 0x0)) & ((v4836 == 1) ? 0x1 : 0x0)))
  t148 = zext<?>(v5349)
  t149 = zext<?>(v5352)
  t150 = (v5105 * v5353)
  t151 = (v4662 + v5371)
  t152 = (v5388 + v4556)
  t153 = (v5398 - v5390)
  t154 = (v5325 | v5258)
  t155 = concat(0x0, ((v5426 == 1) ? 0x1 : 0x0))
  t156 = (v3352 ^ v5521)
  t157 = (v5523 * v5521)
  t158 = (v5534 >> 0x3c)
  t159 = (v5543 >> 0x20)
  t160 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t161 = (v5552 ^ v5530)
  t162 = (v5559 * v5521)
  t163 = (v5566 ^ v5120)
  t164 = (v5570 - v4556)
  t165 = (v5577 - v4662)
  t166 = (v5585 - v5371)
  t167 = (v5593 - v5410)
  t168 = (v5609 + v5601)
  t169 = (v5390 + v4884)
  t170 = (v5619 + v5410)
  t171 = zext<?>(v5635)
  t172 = (v5611 * v5636)
  t173 = (v5627 + v5658)
  t174 = (v5660 + v5643)
  t175 = (v5700 - v5707)
  t176 = (v5717 + v5709)
  t177 = (v5408 | v5636)
  t178 = (v5719 * v5727)
  t179 = (v5745 + v5707)
  t180 = concat(0x0, ((v4681 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v4681 == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((v4681 == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) & ((v4753 == 1) ? 0x1 : 0x0)))
  t183 = zext<?>(v18576)
  t184 = zext<?>(v18581)
  t185 = zext<?>(v18605)
  t186 = zext<?>(v18613)
  t187 = (v18660 * v18614)
  t188 = (v18652 * v18614)
  t189 = extract<127:64>((0x73602d73e8d172bb * zext<?>(v18614)))
  t190 = (v18684 | v18679)
  t191 = (v18683 + v18541)
  t192 = ((v18688 + v18551) + zext<?>(v18697))
  t193 = (v18733 * v18735)
  t194 = (v18769 * v18765)
  t195 = (v18771 + v18737)
  t196 = (v18783 * v18765)
  t197 = (v18791 * v18735)
  t198 = (v18735 * v18789)
  t199 = (v18793 + v18785)
  t200 = (v18797 + v4923)
  t201 = (v18809 + v18785)
  t202 = (v18825 | v4649)
  t203 = (v18801 * v18827)
  t204 = (v18775 + v18834)
  t205 = (v18817 - v18834)
  t206 = (v18859 * v18867)
  t207 = (v18869 + v18851)
  t208 = (v18867 | v18838)
  t209 = (v18926 * v18934)
  t210 = (v18952 + v18906)
  t211 = concat(extract<63:8>(v21393), 0x0)
  t212 = (v21644 * v18934)
  t213 = (v21652 + v21636)
  t214 = (v21689 | v5353)
  t215 = (v21707 * v21679)
  t216 = (v21747 - v21714)
  t217 = (v21757 * v21765)
  t218 = (v21767 + v21755)
  t219 = (v21696 | v21765)
  t220 = (v21798 * v21783)
  t221 = (v21737 - v22095)
  t222 = (v22097 * v5727)
  t223 = (v22105 + v22095)
  t224 = (v22518 * v22526)
  t225 = (v22510 * v22526)
  t226 = extract<127:64>((0xe9fc51af175aceb3 * zext<?>(v22526)))
  t227 = (v22533 | v22528)
  t228 = (v22532 + v22463)
  t229 = ((v22537 + v22471) + zext<?>(v22546))
  t230 = (v22704 * v22712)
  t231 = (v22714 + v22686)
  t232 = (v22768 + v5027)
  t233 = (v22790 - v22786)
  t234 = (v22806 + v22798)
  t235 = (v22808 * v5353)
  t236 = (v22830 + v22816)
  t237 = (v22760 + v3991)
  t238 = (v22902 * v22712)
  t239 = (v22896 - v22910)
  t240 = (v22924 + v22922)
  t241 = (v22926 * v5727)
  t242 = (v22938 + v22910)
  t243 = (v22946 + v22934)
  t244 = (v22962 + v22954)
  t245 = (v22964 + v5668)
  t246 = zext<?>(v23010)
  t247 = zext<?>(v23067)
  t248 = (v23283 * v23281)
  t249 = (v23289 >> 0x20)
  t250 = (v23298 >> 0x3c)
  t251 = (v23291 >> (zext<64>(extract<7:0>(v23300)) & 0x3f))
  t252 = (v23307 ^ v23285)
  t253 = (v23316 * v23281)
  t254 = (v23323 ^ v23279)
  t255 = (v23334 * v23327)
  t256 = (v23340 ^ v23336)
  t257 = (v23342 + v23358)
  t258 = (v23438 - v23454)
  t259 = (0xfffffffffffffff0 + (v23461 + v23454))
  t260 = (v23461 & 0x20)
  t261 = (v23480 >> 0x1)
  t262 = -(v23506)
  t263 = zext<?>(v23580)
  t264 = concat(extract<63:8>(v23581), (extract<7:0>(v23580) ^ 0x50))
  t265 = (v23598 * v23327)
  t266 = (v23604 ^ v23600)
  t267 = zext<?>(v23621)
  t268 = zext<?>(v23624)
  t269 = concat(extract<63:8>(v23625), (extract<7:0>((v23327 + (v23622 * 0x2))) ^ 0xb3))
  t270 = (v23673 * v23327)
  t271 = (v23679 ^ v23675)
  t272 = (v23681 & v23613)
  t273 = (v23695 * v23327)
  t274 = (v23701 ^ v23697)
  t275 = (v23703 + v23688)
  t276 = (v23718 * v23327)
  t277 = (v23724 ^ v23720)
  t278 = (v23726 + v23688)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v3421)
  t364 = extract<55:48>(v3421)
  t365 = extract<47:40>(v3421)
  t366 = extract<39:32>(v3421)
  t367 = extract<31:24>(v3421)
  t368 = extract<23:16>(v3421)
  t369 = extract<15:8>(v3421)
  t370 = extract<63:56>(v3436)
  t371 = extract<55:48>(v3436)
  t372 = extract<47:40>(v3436)
  t373 = extract<39:32>(v3436)
  t374 = extract<31:24>(v3436)
  t375 = extract<23:16>(v3436)
  t376 = extract<15:8>(v3436)
  t377 = extract<63:56>(v3463)
  t378 = extract<55:48>(v3463)
  t379 = extract<47:40>(v3463)
  t380 = extract<39:32>(v3463)
  t381 = extract<31:24>(v3463)
  t382 = extract<23:16>(v3463)
  t383 = extract<15:8>(v3463)
  t384 = (v3405 - v3396)
  t385 = (extract<31:0>(v3480) + zext<?>(v3489))
  t386 = extract<63:56>(v3511)
  t387 = extract<55:48>(v3511)
  t388 = extract<47:40>(v3511)
  t389 = extract<39:32>(v3511)
  t390 = extract<31:24>(v3511)
  t391 = extract<23:16>(v3511)
  t392 = extract<15:8>(v3511)
  t393 = extract<63:56>(v3566)
  t394 = extract<55:48>(v3566)
  t395 = extract<47:40>(v3566)
  t396 = extract<39:32>(v3566)
  t397 = extract<31:24>(v3566)
  t398 = extract<23:16>(v3566)
  t399 = extract<15:8>(v3566)
  t400 = extract<63:56>(v3593)
  t401 = extract<55:48>(v3593)
  t402 = extract<47:40>(v3593)
  t403 = extract<39:32>(v3593)
  t404 = extract<31:24>(v3593)
  t405 = extract<23:16>(v3593)
  t406 = extract<15:8>(v3593)
  t407 = extract<63:56>(v3629)
  t408 = extract<55:48>(v3629)
  t409 = extract<47:40>(v3629)
  t410 = extract<39:32>(v3629)
  t411 = extract<31:24>(v3629)
  t412 = extract<23:16>(v3629)
  t413 = extract<15:8>(v3629)
  t414 = (v3958 - v3965)
  t415 = (extract<31:0>(v3977) & extract<31:0>(v3905))
  t416 = extract<63:56>(v3991)
  t417 = extract<55:48>(v3991)
  t418 = extract<47:40>(v3991)
  t419 = extract<39:32>(v3991)
  t420 = extract<31:24>(v3991)
  t421 = extract<23:16>(v3991)
  t422 = extract<15:8>(v3991)
  t423 = (v4666 - v4673)
  t424 = (v4738 - v4745)
  t425 = extract<63:56>(v4510)
  t426 = extract<55:48>(v4510)
  t427 = extract<47:40>(v4510)
  t428 = extract<39:32>(v4510)
  t429 = extract<31:24>(v4510)
  t430 = extract<23:16>(v4510)
  t431 = extract<15:8>(v4510)
  t432 = (v4821 - v4828)
  t433 = extract<63:56>(v4923)
  t434 = extract<55:48>(v4923)
  t435 = extract<47:40>(v4923)
  t436 = extract<39:32>(v4923)
  t437 = extract<31:24>(v4923)
  t438 = extract<23:16>(v4923)
  t439 = extract<15:8>(v4923)
  t440 = extract<63:56>(v4962)
  t441 = extract<55:48>(v4962)
  t442 = extract<47:40>(v4962)
  t443 = extract<39:32>(v4962)
  t444 = extract<31:24>(v4962)
  t445 = extract<23:16>(v4962)
  t446 = extract<15:8>(v4962)
  t447 = extract<63:56>(v5027)
  t448 = extract<55:48>(v5027)
  t449 = extract<47:40>(v5027)
  t450 = extract<39:32>(v5027)
  t451 = extract<31:24>(v5027)
  t452 = extract<23:16>(v5027)
  t453 = extract<15:8>(v5027)
  t454 = ((((v4753 == 1) ? 0x1 : 0x0) & ((v4681 == 1) ? 0x1 : 0x0)) & ((v4836 == 1) ? 0x1 : 0x0))
  t455 = zext<?>(v5348)
  t456 = (v5349 & 0x1)
  t457 = extract<63:56>(v5353)
  t458 = extract<55:48>(v5353)
  t459 = extract<47:40>(v5353)
  t460 = extract<39:32>(v5353)
  t461 = extract<31:24>(v5352)
  t462 = extract<23:16>(v5352)
  t463 = extract<15:8>(v5352)
  t464 = (extract<31:0>(v5519) & 0x1)
  t465 = extract<63:56>(v5636)
  t466 = extract<55:48>(v5636)
  t467 = extract<47:40>(v5636)
  t468 = extract<39:32>(v5636)
  t469 = extract<31:24>(v5635)
  t470 = extract<23:16>(v5635)
  t471 = extract<15:8>(v5635)
  t472 = extract<63:56>(v5668)
  t473 = extract<55:48>(v5668)
  t474 = extract<47:40>(v5668)
  t475 = extract<39:32>(v5668)
  t476 = extract<31:24>(v5668)
  t477 = extract<23:16>(v5668)
  t478 = extract<15:8>(v5668)
  t479 = extract<63:56>(v5727)
  t480 = extract<55:48>(v5727)
  t481 = extract<47:40>(v5727)
  t482 = extract<39:32>(v5727)
  t483 = extract<31:24>(v5727)
  t484 = extract<23:16>(v5727)
  t485 = extract<15:8>(v5727)
  t486 = extract<63:56>(v5749)
  t487 = extract<55:48>(v5749)
  t488 = extract<47:40>(v5749)
  t489 = extract<39:32>(v5749)
  t490 = extract<31:24>(v5749)
  t491 = extract<23:16>(v5749)
  t492 = extract<15:8>(v5749)
  t493 = ((((v4681 == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) & ((v4753 == 1) ? 0x1 : 0x0))
  t494 = zext<?>(v18575)
  t495 = (v18576 & 0x1)
  t496 = (0x1 | v5635)
  t497 = (v18581 | v18605)
  t498 = extract<63:56>(v18614)
  t499 = extract<55:48>(v18614)
  t500 = extract<47:40>(v18614)
  t501 = extract<39:32>(v18614)
  t502 = extract<31:24>(v18613)
  t503 = extract<23:16>(v18613)
  t504 = extract<15:8>(v18613)
  t505 = extract<63:56>(v18695)
  t506 = extract<55:48>(v18695)
  t507 = extract<47:40>(v18695)
  t508 = extract<39:32>(v18695)
  t509 = extract<31:24>(v18695)
  t510 = extract<23:16>(v18695)
  t511 = extract<15:8>(v18695)
  t512 = extract<63:56>(v18714)
  t513 = extract<55:48>(v18714)
  t514 = extract<47:40>(v18714)
  t515 = extract<39:32>(v18714)
  t516 = extract<31:24>(v18714)
  t517 = extract<23:16>(v18714)
  t518 = extract<15:8>(v18714)
  t519 = extract<63:56>(v18827)
  t520 = extract<55:48>(v18827)
  t521 = extract<47:40>(v18827)
  t522 = extract<39:32>(v18827)
  t523 = extract<31:24>(v18827)
  t524 = extract<23:16>(v18827)
  t525 = extract<15:8>(v18827)
  t526 = extract<63:56>(v18873)
  t527 = extract<55:48>(v18873)
  t528 = extract<47:40>(v18873)
  t529 = extract<39:32>(v18873)
  t530 = extract<31:24>(v18873)
  t531 = extract<23:16>(v18873)
  t532 = extract<15:8>(v18873)
  t533 = extract<63:56>(v18934)
  t534 = extract<55:48>(v18934)
  t535 = extract<47:40>(v18934)
  t536 = extract<39:32>(v18934)
  t537 = extract<31:24>(v18934)
  t538 = extract<23:16>(v18934)
  t539 = extract<15:8>(v18934)
  t540 = extract<63:56>(v18956)
  t541 = extract<55:48>(v18956)
  t542 = extract<47:40>(v18956)
  t543 = extract<39:32>(v18956)
  t544 = extract<31:24>(v18956)
  t545 = extract<23:16>(v18956)
  t546 = extract<15:8>(v18956)
  t547 = extract<63:56>(v21328)
  t548 = extract<55:48>(v21328)
  t549 = extract<47:40>(v21328)
  t550 = extract<39:32>(v21328)
  t551 = extract<31:24>(v21328)
  t552 = extract<23:16>(v21328)
  t553 = extract<15:8>(v21328)
  t554 = extract<63:56>(v21341)
  t555 = extract<55:48>(v21341)
  t556 = extract<47:40>(v21341)
  t557 = extract<39:32>(v21341)
  t558 = extract<31:24>(v21341)
  t559 = extract<23:16>(v21341)
  t560 = extract<15:8>(v21341)
  t561 = extract<63:56>(v21354)
  t562 = extract<55:48>(v21354)
  t563 = extract<47:40>(v21354)
  t564 = extract<39:32>(v21354)
  t565 = extract<31:24>(v21354)
  t566 = extract<23:16>(v21354)
  t567 = extract<15:8>(v21354)
  t568 = extract<63:56>(v21367)
  t569 = extract<55:48>(v21367)
  t570 = extract<47:40>(v21367)
  t571 = extract<39:32>(v21367)
  t572 = extract<31:24>(v21367)
  t573 = extract<23:16>(v21367)
  t574 = extract<15:8>(v21367)
  t575 = extract<63:56>(v21380)
  t576 = extract<55:48>(v21380)
  t577 = extract<47:40>(v21380)
  t578 = extract<39:32>(v21380)
  t579 = extract<31:24>(v21380)
  t580 = extract<23:16>(v21380)
  t581 = extract<15:8>(v21380)
  t582 = extract<63:56>(v21393)
  t583 = extract<55:48>(v21393)
  t584 = extract<47:40>(v21393)
  t585 = extract<39:32>(v21393)
  t586 = extract<31:24>(v21393)
  t587 = extract<23:16>(v21393)
  t588 = extract<15:8>(v21393)
  t589 = extract<63:56>(v21656)
  t590 = extract<55:48>(v21656)
  t591 = extract<47:40>(v21656)
  t592 = extract<39:32>(v21656)
  t593 = extract<31:24>(v21656)
  t594 = extract<23:16>(v21656)
  t595 = extract<15:8>(v21656)
  t596 = extract<63:56>(v21771)
  t597 = extract<55:48>(v21771)
  t598 = extract<47:40>(v21771)
  t599 = extract<39:32>(v21771)
  t600 = extract<31:24>(v21771)
  t601 = extract<23:16>(v21771)
  t602 = extract<15:8>(v21771)
  t603 = extract<63:56>(v21809)
  t604 = extract<55:48>(v21809)
  t605 = extract<47:40>(v21809)
  t606 = extract<39:32>(v21809)
  t607 = extract<31:24>(v21809)
  t608 = extract<23:16>(v21809)
  t609 = extract<15:8>(v21809)
  t610 = extract<63:56>(v22109)
  t611 = extract<55:48>(v22109)
  t612 = extract<47:40>(v22109)
  t613 = extract<39:32>(v22109)
  t614 = extract<31:24>(v22109)
  t615 = extract<23:16>(v22109)
  t616 = extract<15:8>(v22109)
  t617 = extract<63:56>(v22544)
  t618 = extract<55:48>(v22544)
  t619 = extract<47:40>(v22544)
  t620 = extract<39:32>(v22544)
  t621 = extract<31:24>(v22544)
  t622 = extract<23:16>(v22544)
  t623 = extract<15:8>(v22544)
  t624 = extract<63:56>(v22552)
  t625 = extract<55:48>(v22552)
  t626 = extract<47:40>(v22552)
  t627 = extract<39:32>(v22552)
  t628 = extract<31:24>(v22552)
  t629 = extract<23:16>(v22552)
  t630 = extract<15:8>(v22552)
  t631 = extract<63:56>(v22718)
  t632 = extract<55:48>(v22718)
  t633 = extract<47:40>(v22718)
  t634 = extract<39:32>(v22718)
  t635 = extract<31:24>(v22718)
  t636 = extract<23:16>(v22718)
  t637 = extract<15:8>(v22718)
  t638 = extract<63:56>(v22838)
  t639 = extract<55:48>(v22838)
  t640 = extract<47:40>(v22838)
  t641 = extract<39:32>(v22838)
  t642 = extract<31:24>(v22838)
  t643 = extract<23:16>(v22838)
  t644 = extract<15:8>(v22838)
  t645 = extract<63:56>(v22857)
  t646 = extract<55:48>(v22857)
  t647 = extract<47:40>(v22857)
  t648 = extract<39:32>(v22857)
  t649 = extract<31:24>(v22857)
  t650 = extract<23:16>(v22857)
  t651 = extract<15:8>(v22857)
  t652 = concat(v21370, v21371, v21372, v21373, v21374, v21375, v21376, v21377, v21357, v21358, v21359, v21360, v21361, v21362, v21363, v21364)
  t653 = concat(v22583, v22584, v22585, v22586, v22587, v22588, v22589, v22590, v22572, v22573, v22574, v22575, v22576, v22577, v22578, v22579)
  t654 = extract<63:56>(v23045)
  t655 = extract<55:48>(v23045)
  t656 = extract<47:40>(v23045)
  t657 = extract<39:32>(v23045)
  t658 = extract<31:24>(v23045)
  t659 = extract<23:16>(v23045)
  t660 = extract<15:8>(v23045)
  t661 = extract<63:56>(v23021)
  t662 = extract<55:48>(v23021)
  t663 = extract<47:40>(v23021)
  t664 = extract<39:32>(v23021)
  t665 = extract<31:24>(v23021)
  t666 = extract<23:16>(v23021)
  t667 = extract<15:8>(v23021)
  t668 = extract<63:56>(v23043)
  t669 = extract<55:48>(v23043)
  t670 = extract<47:40>(v23043)
  t671 = extract<39:32>(v23043)
  t672 = extract<31:24>(v23043)
  t673 = extract<23:16>(v23043)
  t674 = extract<15:8>(v23043)
  t675 = extract<63:56>(v23029)
  t676 = extract<55:48>(v23029)
  t677 = extract<47:40>(v23029)
  t678 = extract<39:32>(v23029)
  t679 = extract<31:24>(v23029)
  t680 = extract<23:16>(v23029)
  t681 = extract<15:8>(v23029)
  t682 = extract<63:56>(v23061)
  t683 = extract<55:48>(v23061)
  t684 = extract<47:40>(v23061)
  t685 = extract<39:32>(v23061)
  t686 = extract<31:24>(v23061)
  t687 = extract<23:16>(v23061)
  t688 = extract<15:8>(v23061)
  t689 = extract<63:56>(v23059)
  t690 = extract<55:48>(v23059)
  t691 = extract<47:40>(v23059)
  t692 = extract<39:32>(v23059)
  t693 = extract<31:24>(v23059)
  t694 = extract<23:16>(v23059)
  t695 = extract<15:8>(v23059)
  t696 = (v23342 - 0x40)
  t697 = (v23342 - 0x320)
  t698 = (v23461 - 0x40)
  t699 = (extract<31:0>(v23327) * 0x55)
  t700 = extract<31:0>((v23327 + (v23327 * 0x8)))
  t701 = extract<31:0>((v23327 + (v23622 * 0x2)))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140162685: mov rax, qword ptr [r12]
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

    // 0x141675876: imul rdi, r10
    rdi = v3037;

    // 0x141675884: imul r15, r10
    r15 = v2984;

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

    // 0x141675960: imul r10, rax
    r10 = v3364;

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

    // 0x141675986: imul r10, rcx
    r10 = v3442;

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

    // 0x1416759ca: imul r14, rax
    r14 = v3558;

    // 0x1416759d2: imul rdx, rax
    rdx = v3550;

    // 0x1416759d6: add rsi, rdi
    rsi = t13;

    // 0x1416759d9: add rsi, rdx
    rsi = t14;

    // 0x1416759e3: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x1416759f8: mov rdi, rax
    rdi = v3612;

    // 0x1416759fb: mov r10, rax
    r10 = v3612;

    // 0x1416759fe: xor rdi, rdx
    rdi = t15;

    // 0x141675a01: imul rdi, rdx
    rdi = t16;

    // 0x141675a05: mov rcx, rdi
    rcx = v3638;

    // 0x141675a08: shr rcx, 0x3c
    rcx = t17;

    // 0x141675a0c: mov rsi, rdi
    rsi = v3638;

    // 0x141675a0f: shr rsi, 0x20
    rsi = t18;

    // 0x141675a13: shr rsi, cl
    rsi = t19;

    // 0x141675a20: mov rbx, rax
    rbx = v3612;

    // 0x141675a23: xor rbx, r9
    rbx = t20;

    // 0x141675a26: imul rbx, r9
    rbx = t21;

    // 0x141675a2a: mov rcx, rbx
    rcx = v3678;

    // 0x141675a2d: shr rcx, 0x3c
    rcx = t22;

    // 0x141675a31: mov rax, rbx
    rax = v3678;

    // 0x141675a34: shr rax, 0x20
    rax = t23;

    // 0x141675a38: shr rax, cl
    rax = t24;

    // 0x141675a3b: xor rsi, rdi
    rsi = t25;

    // 0x141675a3e: imul rsi, rdx
    rsi = t26;

    // 0x141675a42: xor rax, rbx
    rax = t27;

    // 0x141675a45: imul rax, r9
    rax = t28;

    // 0x141675a49: xor rsi, rax
    rsi = t29;

    // 0x141675a56: add rdx, rsi
    rdx = t30;

    // 0x141675a63: mov rdi, r10
    rdi = v3629;

    // 0x141675a66: xor rdi, rsi
    rdi = t31;

    // 0x141675a69: imul rdi, rsi
    rdi = t32;

    // 0x141675a6d: mov rcx, rdi
    rcx = v3757;

    // 0x141675a70: shr rcx, 0x3c
    rcx = t33;

    // 0x141675a74: mov r9, rdi
    r9 = v3757;

    // 0x141675a77: shr r9, 0x20
    r9 = t34;

    // 0x141675a7b: shr r9, cl
    r9 = t35;

    // 0x141675a7e: xor r9, rdi
    r9 = t36;

    // 0x141675a81: imul r9, rsi
    r9 = t37;

    // 0x141675a85: xor r9, rax
    r9 = t38;

    // 0x141675a92: xor rdi, r9
    rdi = t39;

    // 0x141675a9f: mov r9, r10
    r9 = v3629;

    // 0x141675aa9: xor r9, rsi
    r9 = t40;

    // 0x141675aac: imul r9, rsi
    r9 = t41;

    // 0x141675ab0: mov rcx, r9
    rcx = v3835;

    // 0x141675ab3: shr rcx, 0x3c
    rcx = t42;

    // 0x141675ab7: mov rbx, r9
    rbx = v3835;

    // 0x141675aba: shr rbx, 0x20
    rbx = t43;

    // 0x141675abe: shr rbx, cl
    rbx = t44;

    // 0x141675ac1: xor rbx, r9
    rbx = t45;

    // 0x141675ac4: imul rbx, rsi
    rbx = t46;

    // 0x141675ac8: xor rbx, rax
    rbx = t47;

    // 0x141675ad5: xor rcx, rbx
    rcx = t48;

    // 0x141675ada: or rcx, rdi
    rcx = t49;

    // 0x141675add: sete sil
    rsi = t50;

    // 0x141675aeb: mov r9, r10
    r9 = v3629;

    // 0x141675aee: xor r9, rdi
    r9 = t51;

    // 0x141675af1: imul r9, rdi
    r9 = t52;

    // 0x141675af5: mov rcx, r9
    rcx = v3918;

    // 0x141675af8: shr rcx, 0x3c
    rcx = t53;

    // 0x141675afc: mov rbx, r9
    rbx = v3918;

    // 0x141675aff: shr rbx, 0x20
    rbx = t54;

    // 0x141675b03: shr rbx, cl
    rbx = t55;

    // 0x141675b06: xor rbx, r9
    rbx = t56;

    // 0x141675b09: imul rbx, rdi
    rbx = t57;

    // 0x141675b0d: xor rbx, rax
    rbx = t58;

    // 0x141675b22: sete al
    rax = t59;

    // 0x141675b25: and eax, esi
    rax = t60;

    // 0x141675b27: imul rax, rdx
    rax = t61;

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
    r8 = t62;

    // 0x141675bb8: add r8, rdi
    r8 = t63;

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
    r8 = t64;

    // 0x141675cb8: sub r9, r8
    r9 = t65;

    // 0x141675cc5: add r11, r9
    r11 = t66;

    // 0x141675cd5: mov r12, qword ptr [rbp - 0x180]
    r12 = v3438;

    // 0x141675cdc: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x141675ceb: mov r9, r10
    r9 = v4510;

    // 0x141675cee: xor r9, rsi
    r9 = t67;

    // 0x141675cf1: imul r9, rsi
    r9 = t68;

    // 0x141675cf5: mov rcx, r9
    rcx = v4523;

    // 0x141675cf8: shr rcx, 0x3c
    rcx = t69;

    // 0x141675cfc: mov rdx, r9
    rdx = v4523;

    // 0x141675cff: shr rdx, 0x20
    rdx = t70;

    // 0x141675d03: shr rdx, cl
    rdx = t71;

    // 0x141675d0a: add r11, r8
    r11 = v4462;

    // 0x141675d0d: xor rdx, r9
    rdx = t72;

    // 0x141675d10: imul rdx, rsi
    rdx = t73;

    // 0x141675d1e: mov r9, r10
    r9 = v4510;

    // 0x141675d21: xor r9, rsi
    r9 = t74;

    // 0x141675d24: imul r9, rsi
    r9 = t75;

    // 0x141675d28: mov rcx, r9
    rcx = v4586;

    // 0x141675d2b: shr rcx, 0x3c
    rcx = t76;

    // 0x141675d2f: mov rdi, r9
    rdi = v4586;

    // 0x141675d32: shr rdi, 0x20
    rdi = t77;

    // 0x141675d36: shr rdi, cl
    rdi = t78;

    // 0x141675d39: xor rdi, r9
    rdi = t79;

    // 0x141675d3c: imul rdi, rsi
    rdi = t80;

    // 0x141675d48: mov rbx, r14
    rbx = v4112;

    // 0x141675d55: sub r14, r11
    r14 = t81;

    // 0x141675d62: imul r14, rax
    r14 = v4641;

    // 0x141675d66: xor rdx, rdi
    rdx = t82;

    // 0x141675d84: mov rax, r10
    rax = v4510;

    // 0x141675d87: xor rax, rdx
    rax = t83;

    // 0x141675d8a: imul rax, rdx
    rax = t84;

    // 0x141675d8e: mov rcx, rax
    rcx = v4698;

    // 0x141675d91: shr rcx, 0x3c
    rcx = t85;

    // 0x141675d95: mov rsi, rax
    rsi = v4698;

    // 0x141675d98: shr rsi, 0x20
    rsi = t86;

    // 0x141675d9c: shr rsi, cl
    rsi = t87;

    // 0x141675d9f: xor rsi, rax
    rsi = t88;

    // 0x141675da2: imul rsi, rdx
    rsi = t89;

    // 0x141675da6: xor rsi, rdi
    rsi = t90;

    // 0x141675dc4: mov rdx, r10
    rdx = v4510;

    // 0x141675dce: xor rdx, rax
    rdx = t91;

    // 0x141675dd1: imul rdx, rax
    rdx = t92;

    // 0x141675dd5: mov rcx, rdx
    rcx = v4781;

    // 0x141675dd8: shr rcx, 0x3c
    rcx = t93;

    // 0x141675ddc: mov rsi, rdx
    rsi = v4781;

    // 0x141675ddf: shr rsi, 0x20
    rsi = t94;

    // 0x141675de3: shr rsi, cl
    rsi = t95;

    // 0x141675de6: xor rsi, rdx
    rsi = t96;

    // 0x141675de9: imul rsi, rax
    rsi = t97;

    // 0x141675ded: xor rsi, rdi
    rsi = t98;

    // 0x141675dfd: mov rax, qword ptr [rbp - 0x28]
    rax = v2905;

    // 0x141675e13: xor r10, rax
    r10 = t99;

    // 0x141675e16: imul r10, rax
    r10 = t100;

    // 0x141675e1a: mov rcx, r10
    rcx = v4855;

    // 0x141675e1d: shr rcx, 0x3c
    rcx = t101;

    // 0x141675e21: mov r8, r10
    r8 = v4855;

    // 0x141675e24: shr r8, 0x20
    r8 = t102;

    // 0x141675e28: shr r8, cl
    r8 = t103;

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
    r8 = t104;

    // 0x141675eb7: imul r8, rax
    r8 = t105;

    // 0x141675ebb: xor r8, rdi
    r8 = t106;

    // 0x141675ec5: mov rax, r8
    rax = v5027;

    // 0x141675ec8: sub rax, r11
    rax = t107;

    // 0x141675ecb: sub rax, r14
    rax = t108;

    // 0x141675ed8: mov rdi, r15
    rdi = v3352;

    // 0x141675edb: xor rdi, rdx
    rdi = t109;

    // 0x141675ede: imul rdi, rdx
    rdi = t110;

    // 0x141675ee2: mov rcx, rdi
    rcx = v5074;

    // 0x141675ee5: shr rcx, 0x3c
    rcx = t111;

    // 0x141675ee9: mov rsi, rdi
    rsi = v5074;

    // 0x141675eec: shr rsi, 0x20
    rsi = t112;

    // 0x141675ef0: shr rsi, cl
    rsi = t113;

    // 0x141675efd: add r10, rax
    r10 = t114;

    // 0x141675f00: xor rsi, rdi
    rsi = t115;

    // 0x141675f03: imul rsi, rdx
    rsi = t116;

    // 0x141675f11: mov rdi, r15
    rdi = v3352;

    // 0x141675f14: xor rdi, rdx
    rdi = t117;

    // 0x141675f17: imul rdi, rdx
    rdi = t118;

    // 0x141675f1b: mov rcx, rdi
    rcx = v5135;

    // 0x141675f1e: shr rcx, 0x3c
    rcx = t119;

    // 0x141675f22: mov rax, rdi
    rax = v5135;

    // 0x141675f25: shr rax, 0x20
    rax = t120;

    // 0x141675f29: shr rax, cl
    rax = t121;

    // 0x141675f2c: xor rax, rdi
    rax = t122;

    // 0x141675f2f: imul rax, rdx
    rax = t123;

    // 0x141675f33: xor rax, rsi
    rax = t124;

    // 0x141675f40: mov r13, r15
    r13 = v3352;

    // 0x141675f43: xor r13, rdx
    r13 = t125;

    // 0x141675f46: imul r13, rdx
    r13 = t126;

    // 0x141675f4a: mov rcx, r13
    rcx = v5193;

    // 0x141675f4d: shr rcx, 0x3c
    rcx = t127;

    // 0x141675f51: mov rdi, r13
    rdi = v5193;

    // 0x141675f54: shr rdi, 0x20
    rdi = t128;

    // 0x141675f58: shr rdi, cl
    rdi = t129;

    // 0x141675f65: xor rcx, rax
    rcx = t130;

    // 0x141675f68: xor rdi, r13
    rdi = t131;

    // 0x141675f6b: imul rdi, rdx
    rdi = t132;

    // 0x141675f6f: xor rdi, rsi
    rdi = t133;

    // 0x141675f7c: xor rax, rdi
    rax = t134;

    // 0x141675f7f: or rax, rcx
    rax = t135;

    // 0x141675f8c: mov rdi, r15
    rdi = v3352;

    // 0x141675f8f: xor rdi, rdx
    rdi = t136;

    // 0x141675f92: imul rdi, rdx
    rdi = t137;

    // 0x141675f96: mov rcx, rdi
    rcx = v5276;

    // 0x141675f99: shr rcx, 0x3c
    rcx = t138;

    // 0x141675f9d: mov r13, rdi
    r13 = v5276;

    // 0x141675fa0: shr r13, 0x20
    r13 = t139;

    // 0x141675fa4: shr r13, cl
    r13 = t140;

    // 0x141675fa7: xor r13, rdi
    r13 = t141;

    // 0x141675faa: imul r13, rdx
    r13 = t142;

    // 0x141675fae: xor r13, rsi
    r13 = t143;

    // 0x141675fbb: xor rcx, r13
    rcx = t144;

    // 0x141675fbe: mov dl, byte ptr [rbp - 0x70]
    rdx = t145;

    // 0x141675fc1: and dl, byte ptr [rbp - 0x78]
    rdx = t146;

    // 0x141675fc4: and dl, byte ptr [rbp - 0x28]
    rdx = t147;

    // 0x141675fc7: movzx edx, dl
    rdx = t148;

    // 0x141675fca: and edx, dword ptr [rbp - 0x10]
    rdx = t149;

    // 0x141675fd4: imul r10, rdx
    r10 = t150;

    // 0x141675fd8: mov r9, qword ptr [rbp - 0x68]
    r9 = v2939;

    // 0x141675fe2: mov r12, rbx
    r12 = v4637;

    // 0x141675fe5: lea r13, [r14 + r10]
    r13 = t151;

    // 0x141675fe9: add r13, r11
    r13 = t152;

    // 0x141675ff6: sub rdx, r13
    rdx = t153;

    // 0x141675ffd: imul rdx, rbx
    rdx = v5400;

    // 0x141676004: or rcx, rax
    rcx = t154;

    // 0x141676007: mov rax, qword ptr [rbp - 0x18]
    rax = v3140;

    // 0x14167600b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3168;

    // 0x14167601a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3230;

    // 0x141676021: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3258;

    // 0x141676033: mov rax, qword ptr [rbp - 0x38]
    rax = v3307;

    // 0x141676037: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3335;

    // 0x141676046: mov rax, qword ptr [rbp - 0xc8]
    rax = v3421;

    // 0x141676053: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3436;

    // 0x14167605a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3463;

    // 0x141676063: mov rax, qword ptr [rbp - 0x50]
    rax = v3511;

    // 0x141676067: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3566;

    // 0x14167607f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3593;

    // 0x14167608c: sete r8b
    r8 = t155;

    // 0x14167609a: xor r15, rax
    r15 = t156;

    // 0x14167609d: imul r15, rax
    r15 = t157;

    // 0x1416760a1: mov rcx, r15
    rcx = v5530;

    // 0x1416760a4: shr rcx, 0x3c
    rcx = t158;

    // 0x1416760a8: mov rdi, r15
    rdi = v5530;

    // 0x1416760ab: shr rdi, 0x20
    rdi = t159;

    // 0x1416760af: shr rdi, cl
    rdi = t160;

    // 0x1416760b2: xor rdi, r15
    rdi = t161;

    // 0x1416760b5: imul rdi, rax
    rdi = t162;

    // 0x1416760b9: xor rdi, rsi
    rdi = t163;

    // 0x1416760bc: sub rdi, r11
    rdi = t164;

    // 0x1416760bf: sub rdi, r14
    rdi = t165;

    // 0x1416760c2: sub rdi, r10
    rdi = t166;

    // 0x1416760c5: sub rdi, rdx
    rdi = t167;

    // 0x1416760d2: add rax, rdi
    rax = t168;

    // 0x1416760d5: add r13, qword ptr [rbp - 0x1d8]
    r13 = t169;

    // 0x1416760dc: add r13, rdx
    r13 = t170;

    // 0x1416760df: and r8d, r9d
    r8 = t171;

    // 0x1416760e2: imul rax, r8
    rax = t172;

    // 0x1416760f7: add r13, rcx
    r13 = t173;

    // 0x1416760fa: add r13, rax
    r13 = t174;

    // 0x141676118: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3629;

    // 0x14167611f: sub rax, rdx
    rax = t175;

    // 0x14167612c: add rcx, rax
    rcx = t176;

    // 0x14167612f: or rbx, r8
    rbx = t177;

    // 0x141676139: imul rcx, rbx
    rcx = t178;

    // 0x14167613d: add rcx, rdx
    rcx = t179;

    // 0x141676151: mov rax, qword ptr [rbp - 0x58]
    rax = v4910;

    // 0x141676163: mov r9, rax
    r9 = v5770;

    // 0x141676170: add rdx, rcx
    rdx = v5772;

    // 0x141676173: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4897;

    // 0x14167617b: add r8, rdx
    r8 = v5796;

    // 0x14167618b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3350;

    // 0x141676198: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4267;

    // 0x1416761c5: mov rax, r9
    rax = v5778;

    // 0x1416761e7: add rdx, rax
    rdx = v5923;

    // 0x1416761ee: add rcx, rdx
    rcx = v5938;

    // 0x141676203: mov r12, qword ptr [rbp - 0x118]
    r12 = v5493;

    // 0x14167629f: mov rdi, rax
    rdi = v6233;

    // 0x1416762a2: xor rdi, rsi
    rdi = v6235;

    // 0x1416762a9: mov rcx, rdi
    rcx = v6246;

    // 0x1416762b0: mov rdx, rdi
    rdx = v6246;

    // 0x1416762c4: mov r9, rax
    r9 = v6233;

    // 0x1416762c7: xor r9, r8
    r9 = v6275;

    // 0x1416762ce: mov rcx, r9
    rcx = v6286;

    // 0x1416762d5: mov r10, r9
    r10 = v6286;

    // 0x141676307: mov r8, rax
    r8 = v6233;

    // 0x14167630a: xor r8, rdi
    r8 = v6353;

    // 0x141676311: mov rcx, r8
    rcx = v6364;

    // 0x141676318: mov r9, r8
    r9 = v6364;

    // 0x141676343: xor rax, r8
    rax = v6420;

    // 0x14167634a: mov rcx, rax
    rcx = v6429;

    // 0x141676351: mov r9, rax
    r9 = v6429;

    // 0x141676358: shr r9, cl
    r9 = v6444;

    // 0x141676372: or rax, rdi
    rax = v6413;

    // 0x141676375: or rax, rsi
    rax = v6346;

    // 0x141676421: mov rdi, rdx
    rdi = v6791;

    // 0x141676424: xor rdi, rsi
    rdi = v6793;

    // 0x14167642b: mov rcx, rdi
    rcx = v6804;

    // 0x141676432: mov r8, rdi
    r8 = v6804;

    // 0x14167644d: mov r9, rdx
    r9 = v6791;

    // 0x141676450: xor r9, rdi
    r9 = v6844;

    // 0x141676457: mov rcx, r9
    rcx = v6855;

    // 0x14167645e: mov rsi, r9
    rsi = v6855;

    // 0x141676489: mov r9, rdx
    r9 = v6791;

    // 0x14167648c: xor r9, r8
    r9 = v6911;

    // 0x141676493: mov rcx, r9
    rcx = v6922;

    // 0x14167649a: mov r10, r9
    r10 = v6922;

    // 0x1416764c5: xor rdx, r9
    rdx = v6978;

    // 0x1416764cc: mov rcx, rdx
    rcx = v6987;

    // 0x1416764d3: mov r10, rdx
    r10 = v6987;

    // 0x1416764dd: or r8, rdi
    r8 = v6904;

    // 0x1416764f7: or rcx, r8
    rcx = v7016;

    // 0x1416765af: mov r8, rdx
    r8 = v7367;

    // 0x1416765b2: xor r8, rdi
    r8 = v7369;

    // 0x1416765b9: mov rcx, r8
    rcx = v7380;

    // 0x1416765c0: mov rsi, r8
    rsi = v7380;

    // 0x1416765db: mov r8, rdx
    r8 = v7367;

    // 0x1416765de: xor r8, rdi
    r8 = v7420;

    // 0x1416765e5: mov rcx, r8
    rcx = v7431;

    // 0x1416765ec: mov r9, r8
    r9 = v7431;

    // 0x141676617: mov r9, rdx
    r9 = v7367;

    // 0x14167661a: xor r9, r8
    r9 = v7487;

    // 0x141676621: mov rcx, r9
    rcx = v7498;

    // 0x141676628: mov r10, r9
    r10 = v7498;

    // 0x141676653: xor rdx, r9
    rdx = v7554;

    // 0x14167665a: mov rcx, rdx
    rcx = v7563;

    // 0x141676661: mov r10, rdx
    r10 = v7563;

    // 0x141676682: or rcx, rdi
    rcx = v7480;

    // 0x141676687: or rcx, r8
    rcx = v7547;

    // 0x14167673a: mov r8, rdx
    r8 = v7955;

    // 0x14167673d: xor r8, rdi
    r8 = v7957;

    // 0x141676744: mov rcx, r8
    rcx = v7968;

    // 0x14167674b: mov rsi, r8
    rsi = v7968;

    // 0x141676766: mov r8, rdx
    r8 = v7955;

    // 0x141676769: xor r8, rdi
    r8 = v8008;

    // 0x141676770: mov rcx, r8
    rcx = v8019;

    // 0x141676777: mov r9, r8
    r9 = v8019;

    // 0x1416767a2: mov r9, rdx
    r9 = v7955;

    // 0x1416767a5: xor r9, r8
    r9 = v8075;

    // 0x1416767ac: mov rcx, r9
    rcx = v8086;

    // 0x1416767b3: mov r10, r9
    r10 = v8086;

    // 0x1416767de: xor rdx, r9
    rdx = v8142;

    // 0x1416767e5: mov rcx, rdx
    rcx = v8151;

    // 0x1416767ec: mov r10, rdx
    r10 = v8151;

    // 0x14167680d: or rcx, r8
    rcx = v8135;

    // 0x141676812: or rcx, rdi
    rcx = v8068;

    // 0x141676904: mov rsi, rdx
    rsi = v8595;

    // 0x141676907: xor rsi, rax
    rsi = v8597;

    // 0x14167690e: mov rcx, rsi
    rcx = v8608;

    // 0x141676915: mov r8, rsi
    r8 = v8608;

    // 0x14167692c: mov r11, rdx
    r11 = v8595;

    // 0x14167692f: xor r11, rsi
    r11 = v8644;

    // 0x141676936: mov rcx, r11
    rcx = v8655;

    // 0x14167693d: mov r9, r11
    r9 = v8655;

    // 0x14167695f: mov rbx, rdx
    rbx = v8595;

    // 0x141676962: xor rbx, r11
    rbx = v8706;

    // 0x141676969: mov rcx, rbx
    rcx = v8717;

    // 0x141676970: mov rax, rbx
    rax = v8717;

    // 0x14167699b: xor rdx, r9
    rdx = v8773;

    // 0x1416769a2: mov rcx, rdx
    rcx = v8782;

    // 0x1416769a9: mov r11, rdx
    r11 = v8782;

    // 0x1416769d7: or rax, rcx
    rax = v8813;

    // 0x1416769da: or rax, rsi
    rax = v8748;

    // 0x141676ad3: mov r9, r8
    r9 = v9245;

    // 0x141676ad6: xor r9, rsi
    r9 = v9247;

    // 0x141676add: mov rcx, r9
    rcx = v9258;

    // 0x141676ae4: mov rax, r9
    rax = v9258;

    // 0x141676aff: mov r11, r8
    r11 = v9245;

    // 0x141676b02: xor r11, rsi
    r11 = v9298;

    // 0x141676b09: mov rcx, r11
    rcx = v9309;

    // 0x141676b10: mov r9, r11
    r9 = v9309;

    // 0x141676b3b: mov rsi, r8
    rsi = v9245;

    // 0x141676b3e: xor rsi, rax
    rsi = v9365;

    // 0x141676b45: mov rcx, rsi
    rcx = v9376;

    // 0x141676b4c: mov rbx, rsi
    rbx = v9376;

    // 0x141676b77: xor r8, rsi
    r8 = v9432;

    // 0x141676b7e: mov rcx, r8
    rcx = v9441;

    // 0x141676b85: mov rbx, r8
    rbx = v9441;

    // 0x141676ba6: or rcx, rax
    rcx = v9425;

    // 0x141676ba9: or rcx, r11
    rcx = v9358;

    // 0x141676bc5: mov rdx, rdi
    rdx = v8349;

    // 0x141676bda: mov rdi, r13
    rdi = v8322;

    // 0x141676bf7: mov r13, rdx
    r13 = v9543;

    // 0x141676cb0: mov r8, rdx
    r8 = v9923;

    // 0x141676cb3: xor r8, rsi
    r8 = v9925;

    // 0x141676cba: mov rcx, r8
    rcx = v9936;

    // 0x141676cc1: mov rax, r8
    rax = v9936;

    // 0x141676cdc: mov r9, rdx
    r9 = v9923;

    // 0x141676cdf: xor r9, rsi
    r9 = v9976;

    // 0x141676ce6: mov rcx, r9
    rcx = v9987;

    // 0x141676ced: mov r8, r9
    r8 = v9987;

    // 0x141676d18: mov r9, rdx
    r9 = v9923;

    // 0x141676d1b: xor r9, rax
    r9 = v10043;

    // 0x141676d22: mov rcx, r9
    rcx = v10054;

    // 0x141676d29: mov r11, r9
    r11 = v10054;

    // 0x141676d54: xor rdx, r9
    rdx = v10110;

    // 0x141676d5b: mov rcx, rdx
    rcx = v10119;

    // 0x141676d62: mov r11, rdx
    r11 = v10119;

    // 0x141676d6c: or rax, rsi
    rax = v10036;

    // 0x141676d86: or rcx, rax
    rcx = v10148;

    // 0x141676dd1: mov rcx, r13
    rcx = v9622;

    // 0x141676ddf: mov rsi, r10
    rsi = v8291;

    // 0x141676de6: mov rcx, rdi
    rcx = v9570;

    // 0x141676df4: mov rdx, r14
    rdx = v8310;

    // 0x141676e93: mov rsi, rdx
    rsi = v10610;

    // 0x141676e96: xor rsi, rax
    rsi = v10612;

    // 0x141676e9d: mov rcx, rsi
    rcx = v10623;

    // 0x141676ea4: mov r8, rsi
    r8 = v10623;

    // 0x141676ebf: mov r9, rdx
    r9 = v10610;

    // 0x141676ec2: xor r9, rsi
    r9 = v10663;

    // 0x141676ec9: mov rcx, r9
    rcx = v10674;

    // 0x141676ed0: mov rax, r9
    rax = v10674;

    // 0x141676eee: mov r11, rdx
    r11 = v10610;

    // 0x141676ef1: xor r11, r9
    r11 = v10721;

    // 0x141676ef8: mov rcx, r11
    rcx = v10732;

    // 0x141676eff: mov rsi, r11
    rsi = v10732;

    // 0x141676f2a: xor rdx, rax
    rdx = v10788;

    // 0x141676f31: mov rcx, rdx
    rcx = v10797;

    // 0x141676f38: mov r9, rdx
    r9 = v10797;

    // 0x141676f4f: or rcx, r15
    rcx = v10763;

    // 0x141676f69: or rax, rcx
    rax = v10835;

    // 0x141676f8d: mov r8, rdi
    r8 = v9570;

    // 0x141676f90: mov rax, rdi
    rax = v9570;

    // 0x141676f9e: mov r11, r14
    r11 = v8310;

    // 0x141676faa: mov rcx, r13
    rcx = v9622;

    // 0x141676fb8: mov r15, r10
    r15 = v8291;

    // 0x141676fc5: mov rcx, rdi
    rcx = v9570;

    // 0x141676fd3: mov rcx, r14
    rcx = v8310;

    // 0x141676fdf: mov rsi, r13
    rsi = v9622;

    // 0x141676ff4: mov rsi, r10
    rsi = v8291;

    // 0x141677029: mov rax, rdi
    rax = v9570;

    // 0x141677037: mov r11, r14
    r11 = v8310;

    // 0x14167703e: mov rax, r13
    rax = v9622;

    // 0x14167704c: mov r13, r10
    r13 = v8291;

    // 0x141677092: mov r9, rdx
    r9 = v11333;

    // 0x141677095: xor r9, rsi
    r9 = v11335;

    // 0x14167709c: mov rcx, r9
    rcx = v11346;

    // 0x1416770a3: mov rax, r9
    rax = v11346;

    // 0x1416770ba: mov rbx, rdx
    rbx = v11333;

    // 0x1416770bd: xor rbx, r11
    rbx = v11382;

    // 0x1416770c4: mov rcx, rbx
    rcx = v11393;

    // 0x1416770cb: mov r9, rbx
    r9 = v11393;

    // 0x141677100: mov rsi, rdx
    rsi = v11333;

    // 0x141677103: xor rsi, rax
    rsi = v11460;

    // 0x14167710a: mov rcx, rsi
    rcx = v11471;

    // 0x141677111: mov r11, rsi
    r11 = v11471;

    // 0x141677118: shr r11, cl
    r11 = v11486;

    // 0x141677144: xor rdx, rax
    rdx = v11534;

    // 0x14167714b: mov rcx, rdx
    rcx = v11543;

    // 0x141677152: mov rsi, rdx
    rsi = v11543;

    // 0x141677159: shr rsi, cl
    rsi = v11558;

    // 0x141677190: mov rax, r8
    rax = v10926;

    // 0x14167719e: mov r11, r14
    r11 = v8310;

    // 0x1416771aa: mov r9, qword ptr [rbp - 0x140]
    r9 = v9622;

    // 0x1416771b1: mov rcx, r9
    rcx = v11701;

    // 0x1416771bf: mov rbx, r10
    rbx = v8291;

    // 0x1416771cb: mov rcx, r8
    rcx = v10926;

    // 0x1416771d9: mov rcx, r14
    rcx = v8310;

    // 0x1416771e6: mov rdx, r9
    rdx = v11701;

    // 0x1416771f4: mov rsi, r10
    rsi = v8291;

    // 0x141677227: mov rax, r8
    rax = v10926;

    // 0x141677235: mov r11, r14
    r11 = v8310;

    // 0x14167723c: mov rax, r9
    rax = v11701;

    // 0x14167724a: mov rbx, r10
    rbx = v8291;

    // 0x141677295: mov rsi, rdx
    rsi = v12059;

    // 0x141677298: xor rsi, rax
    rsi = v12061;

    // 0x14167729f: mov rcx, rsi
    rcx = v12072;

    // 0x1416772a6: mov r11, rsi
    r11 = v12072;

    // 0x1416772bd: mov rdi, rdx
    rdi = v12059;

    // 0x1416772c0: xor rdi, rsi
    rdi = v12108;

    // 0x1416772c7: mov rcx, rdi
    rcx = v12119;

    // 0x1416772ce: mov rbx, rdi
    rbx = v12119;

    // 0x141677303: mov rsi, rdx
    rsi = v12059;

    // 0x141677306: xor rsi, rax
    rsi = v12186;

    // 0x14167730d: mov rcx, rsi
    rcx = v12197;

    // 0x141677314: mov rdi, rsi
    rdi = v12197;

    // 0x141677347: xor rdx, rax
    rdx = v12260;

    // 0x14167734e: mov rcx, rdx
    rcx = v12269;

    // 0x141677355: mov rsi, rdx
    rsi = v12269;

    // 0x14167739c: and rdx, rcx
    rdx = v12365;

    // 0x1416773a6: mov rax, r9
    rax = v11701;

    // 0x1416773b4: mov rsi, r10
    rsi = v8291;

    // 0x1416773bb: mov rax, r8
    rax = v10926;

    // 0x1416773c9: mov rax, r14
    rax = v8310;

    // 0x1416773d7: mov rcx, r9
    rcx = v11701;

    // 0x1416773e5: mov r12, r10
    r12 = v8291;

    // 0x1416773ec: mov rcx, r8
    rcx = v10926;

    // 0x1416773fa: mov rdx, r14
    rdx = v8310;

    // 0x141677428: mov rax, r9
    rax = v11701;

    // 0x141677436: mov rax, r10
    rax = v8291;

    // 0x14167743d: mov rsi, r8
    rsi = v10926;

    // 0x14167744b: mov rsi, r14
    rsi = v8310;

    // 0x14167749a: mov rsi, rdx
    rsi = v12792;

    // 0x14167749d: xor rsi, rax
    rsi = v12794;

    // 0x1416774a4: mov rcx, rsi
    rcx = v12805;

    // 0x1416774ab: mov r13, rsi
    r13 = v12805;

    // 0x1416774c2: mov rdi, rdx
    rdi = v12792;

    // 0x1416774c5: xor rdi, rsi
    rdi = v12841;

    // 0x1416774cc: mov rcx, rdi
    rcx = v12852;

    // 0x1416774d3: mov r12, rdi
    r12 = v12852;

    // 0x1416774f5: mov r11, rdx
    r11 = v12792;

    // 0x1416774f8: xor r11, rdi
    r11 = v12903;

    // 0x1416774ff: mov rcx, r11
    rcx = v12914;

    // 0x141677506: mov rax, r11
    rax = v12914;

    // 0x141677531: xor rdx, rdi
    rdx = v12970;

    // 0x141677538: mov rcx, rdx
    rcx = v12979;

    // 0x14167753f: mov r11, rdx
    r11 = v12979;

    // 0x14167756d: or rax, rcx
    rax = v13010;

    // 0x141677572: or rax, rsi
    rax = v12945;

    // 0x14167758e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12376;

    // 0x141677592: and rdx, rcx
    rdx = v13095;

    // 0x14167759c: mov rax, r10
    rax = v8291;

    // 0x1416775ab: mov rax, r9
    rax = v11701;

    // 0x1416775b9: mov rsi, r10
    rsi = v8291;

    // 0x1416775c4: mov rdx, r8
    rdx = v10926;

    // 0x1416775d2: mov rdi, r14
    rdi = v8310;

    // 0x1416775df: mov rdx, r9
    rdx = v11701;

    // 0x1416775ed: mov r15, r8
    r15 = v10926;

    // 0x1416775fc: mov rdx, r8
    rdx = v10926;

    // 0x141677635: mov rsi, r9
    rsi = v11701;

    // 0x141677647: mov rsi, r8
    rsi = v10926;

    // 0x14167769a: mov rdi, rax
    rdi = v13530;

    // 0x14167769d: xor rdi, rsi
    rdi = v13532;

    // 0x1416776a4: mov rcx, rdi
    rcx = v13543;

    // 0x1416776ab: mov rdx, rdi
    rdx = v13543;

    // 0x1416776c6: mov r10, rax
    r10 = v13530;

    // 0x1416776c9: xor r10, rdi
    r10 = v13583;

    // 0x1416776d0: mov rcx, r10
    rcx = v13594;

    // 0x1416776d7: mov rsi, r10
    rsi = v13594;

    // 0x141677702: mov r10, rax
    r10 = v13530;

    // 0x141677705: xor r10, rdx
    r10 = v13650;

    // 0x14167770c: mov rcx, r10
    rcx = v13661;

    // 0x141677713: mov rbx, r10
    rbx = v13661;

    // 0x14167773e: xor rax, r10
    rax = v13717;

    // 0x141677745: mov rcx, rax
    rcx = v13726;

    // 0x14167774c: mov rbx, rax
    rbx = v13726;

    // 0x141677753: shr rbx, cl
    rbx = v13741;

    // 0x141677756: or rdx, rdi
    rdx = v13643;

    // 0x141677770: or rax, rdx
    rax = v13755;

    // 0x141677792: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13106;

    // 0x141677796: and rcx, rdx
    rcx = v13826;

    // 0x14167779c: mov r15, rcx
    r15 = v13837;

    // 0x14167782b: mov rsi, rax
    rsi = v14094;

    // 0x14167782e: xor rsi, rdx
    rsi = v14096;

    // 0x141677835: mov rcx, rsi
    rcx = v14107;

    // 0x14167783c: mov rdi, rsi
    rdi = v14107;

    // 0x141677853: mov rbx, rax
    rbx = v14094;

    // 0x141677856: xor rbx, r10
    rbx = v14143;

    // 0x14167785d: mov rcx, rbx
    rcx = v14154;

    // 0x141677864: mov rsi, rbx
    rsi = v14154;

    // 0x141677886: mov r14, rax
    r14 = v14094;

    // 0x141677889: xor r14, rbx
    r14 = v14205;

    // 0x141677890: mov rcx, r14
    rcx = v14216;

    // 0x141677897: mov rdx, r14
    rdx = v14216;

    // 0x1416778c2: xor rax, rdi
    rax = v14272;

    // 0x1416778c9: mov rcx, rax
    rcx = v14281;

    // 0x1416778d0: mov rbx, rax
    rbx = v14281;

    // 0x1416778fe: or rax, rcx
    rax = v14312;

    // 0x141677903: or rax, r10
    rax = v14247;

    // 0x141677909: mov rax, rcx
    rax = v14367;

    // 0x14167790c: mov r8, rcx
    r8 = v14367;

    // 0x14167792d: mov rsi, r15
    rsi = v13844;

    // 0x141677930: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8269;

    // 0x141677951: mov rdx, rsi
    rdx = v14438;

    // 0x14167795e: sbb rax, -1
    rax = v14457;

    // 0x1416779fa: mov r10, rsi
    r10 = v14759;

    // 0x1416779fd: xor r10, rdx
    r10 = v14761;

    // 0x141677a04: mov rcx, r10
    rcx = v14772;

    // 0x141677a0b: mov rdi, r10
    rdi = v14772;

    // 0x141677a1f: mov r14, rsi
    r14 = v14759;

    // 0x141677a22: xor r14, rbx
    r14 = v14801;

    // 0x141677a29: mov rcx, r14
    rcx = v14812;

    // 0x141677a30: mov r15, r14
    r15 = v14812;

    // 0x141677a62: mov rbx, rsi
    rbx = v14759;

    // 0x141677a65: xor rbx, rdx
    rbx = v14879;

    // 0x141677a6c: mov rcx, rbx
    rcx = v14890;

    // 0x141677a73: mov r14, rbx
    r14 = v14890;

    // 0x141677a94: or rdx, r10
    rdx = v14872;

    // 0x141677aa1: xor rsi, r10
    rsi = v14953;

    // 0x141677aa8: mov rcx, rsi
    rcx = v14962;

    // 0x141677aaf: mov rbx, rsi
    rbx = v14962;

    // 0x141677ad0: or rcx, rdx
    rcx = v14946;

    // 0x141677b8f: mov rbx, rsi
    rbx = v15313;

    // 0x141677b92: xor rbx, r10
    rbx = v15315;

    // 0x141677b99: mov rcx, rbx
    rcx = v15326;

    // 0x141677ba0: mov rdx, rbx
    rdx = v15326;

    // 0x141677bbb: mov r14, rsi
    r14 = v15313;

    // 0x141677bbe: xor r14, rbx
    r14 = v15366;

    // 0x141677bc5: mov rcx, r14
    rcx = v15377;

    // 0x141677bcc: mov r10, r14
    r10 = v15377;

    // 0x141677bf7: mov rbx, rsi
    rbx = v15313;

    // 0x141677bfa: xor rbx, rdx
    rbx = v15433;

    // 0x141677c01: mov rcx, rbx
    rcx = v15444;

    // 0x141677c08: mov r15, rbx
    r15 = v15444;

    // 0x141677c33: xor rsi, rbx
    rsi = v15500;

    // 0x141677c3a: mov rcx, rsi
    rcx = v15509;

    // 0x141677c41: mov r15, rsi
    r15 = v15509;

    // 0x141677c62: or rcx, rdx
    rcx = v15493;

    // 0x141677c67: or rcx, r14
    rcx = v15426;

    // 0x141677ca2: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v10332;

    // 0x141677caf: mov r11, r8
    r11 = v15680;

    // 0x141677cb2: mov r8, qword ptr [rbp - 0x2d0]
    r8 = v10303;

    // 0x141677d1d: mov rbx, rsi
    rbx = v15859;

    // 0x141677d20: xor rbx, rdx
    rbx = v15861;

    // 0x141677d27: mov rcx, rbx
    rcx = v15872;

    // 0x141677d2e: mov r10, rbx
    r10 = v15872;

    // 0x141677d42: mov r15, rsi
    r15 = v15859;

    // 0x141677d45: xor r15, r14
    r15 = v15901;

    // 0x141677d4c: mov rcx, r15
    rcx = v15912;

    // 0x141677d53: mov r12, r15
    r12 = v15912;

    // 0x141677d85: mov r14, rsi
    r14 = v15859;

    // 0x141677d88: xor r14, rdx
    r14 = v15979;

    // 0x141677d8f: mov rcx, r14
    rcx = v15990;

    // 0x141677d96: mov r15, r14
    r15 = v15990;

    // 0x141677db7: or rdx, rbx
    rdx = v15972;

    // 0x141677dc4: xor rsi, rbx
    rsi = v16053;

    // 0x141677dcb: mov rcx, rsi
    rcx = v16062;

    // 0x141677dd2: mov r14, rsi
    r14 = v16062;

    // 0x141677df6: or rcx, rdx
    rcx = v16046;

    // 0x141677e16: mov rdx, qword ptr [rbp - 0x2b8]
    rdx = v10930;

    // 0x141677e22: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v10968;

    // 0x141677e2f: mov r8, qword ptr [rbp - 0x298]
    r8 = v11013;

    // 0x141677e41: mov r11, rdx
    r11 = v16215;

    // 0x141677e4e: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v11062;

    // 0x141677e5d: mov r14, r10
    r14 = v16245;

    // 0x141677ebf: mov r10, rsi
    r10 = v16407;

    // 0x141677ec2: xor r10, rdx
    r10 = v16409;

    // 0x141677ec9: mov rcx, r10
    rcx = v16420;

    // 0x141677ed0: mov r8, r10
    r8 = v16420;

    // 0x141677eeb: mov r10, rsi
    r10 = v16407;

    // 0x141677eee: xor r10, rdx
    r10 = v16460;

    // 0x141677ef5: mov rcx, r10
    rcx = v16471;

    // 0x141677efc: mov rbx, r10
    rbx = v16471;

    // 0x141677f27: mov rbx, rsi
    rbx = v16407;

    // 0x141677f2a: xor rbx, rdx
    rbx = v16527;

    // 0x141677f31: mov rcx, rbx
    rcx = v16538;

    // 0x141677f38: mov r14, rbx
    r14 = v16538;

    // 0x141677f63: xor rsi, rbx
    rsi = v16594;

    // 0x141677f6a: mov rcx, rsi
    rcx = v16603;

    // 0x141677f71: mov r14, rsi
    r14 = v16603;

    // 0x141677f92: or rcx, rdx
    rcx = v16587;

    // 0x141677f97: or rcx, r10
    rcx = v16520;

    // 0x141677fbd: mov rcx, qword ptr [rbp - 0x278]
    rcx = v11705;

    // 0x141677fc4: mov rdx, qword ptr [rbp - 0x288]
    rdx = v11665;

    // 0x141677fdc: mov r8, rcx
    r8 = v16774;

    // 0x141677fe2: mov rsi, qword ptr [rbp - 0x270]
    rsi = v11788;

    // 0x141677fee: mov r10, rsi
    r10 = v16795;

    // 0x141677ff1: mov r9, qword ptr [rbp - 0x208]
    r9 = v11750;

    // 0x141678060: mov r9, rsi
    r9 = v16974;

    // 0x141678063: xor r9, rdx
    r9 = v16976;

    // 0x14167806a: mov rcx, r9
    rcx = v16987;

    // 0x141678071: mov r8, r9
    r8 = v16987;

    // 0x141678088: mov rbx, rsi
    rbx = v16974;

    // 0x14167808b: xor rbx, r9
    rbx = v17023;

    // 0x141678092: mov rcx, rbx
    rcx = v17034;

    // 0x141678099: mov r10, rbx
    r10 = v17034;

    // 0x1416780bb: mov r14, rsi
    r14 = v16974;

    // 0x1416780be: xor r14, rbx
    r14 = v17085;

    // 0x1416780c5: mov rcx, r14
    rcx = v17096;

    // 0x1416780cc: mov rdx, r14
    rdx = v17096;

    // 0x1416780f7: xor rsi, r10
    rsi = v17152;

    // 0x1416780fe: mov rcx, rsi
    rcx = v17161;

    // 0x141678105: mov rbx, rsi
    rbx = v17161;

    // 0x141678133: or rdx, rcx
    rdx = v17192;

    // 0x141678136: or rdx, r9
    rdx = v17127;

    // 0x14167814b: and rsi, rdi
    rsi = v17244;

    // 0x14167814e: mov rcx, rdx
    rcx = v17242;

    // 0x14167815a: mov r14, rdx
    r14 = v17242;

    // 0x14167816d: mov rdi, qword ptr [rbp - 0x248]
    rdi = v12425;

    // 0x141678179: mov rdx, qword ptr [rbp - 0x260]
    rdx = v12396;

    // 0x141678185: mov r8, rdx
    r8 = v17325;

    // 0x141678188: mov r9, qword ptr [rbp - 0x240]
    r9 = v12506;

    // 0x14167819c: mov r11, rdi
    r11 = v17346;

    // 0x1416781a9: mov r8, qword ptr [rbp - 0x250]
    r8 = v12477;

    // 0x1416781b8: mov r10, r8
    r10 = v17376;

    // 0x14167821a: mov r8, rdi
    r8 = v17538;

    // 0x14167821d: xor r8, rdx
    r8 = v17540;

    // 0x141678224: mov rcx, r8
    rcx = v17551;

    // 0x14167822b: mov r9, r8
    r9 = v17551;

    // 0x141678242: mov rbx, rdi
    rbx = v17538;

    // 0x141678245: xor rbx, r10
    rbx = v17587;

    // 0x14167824c: mov rcx, rbx
    rcx = v17598;

    // 0x141678253: mov r8, rbx
    r8 = v17598;

    // 0x141678275: mov r10, rdi
    r10 = v17538;

    // 0x141678278: xor r10, rdx
    r10 = v17649;

    // 0x14167827f: mov rcx, r10
    rcx = v17660;

    // 0x141678286: mov rbx, r10
    rbx = v17660;

    // 0x1416782b4: or rdx, rcx
    rdx = v17691;

    // 0x1416782c1: xor rdi, r9
    rdi = v17732;

    // 0x1416782c8: mov rcx, rdi
    rcx = v17741;

    // 0x1416782cf: mov r10, rdi
    r10 = v17741;

    // 0x1416782f0: or rcx, rdx
    rcx = v17725;

    // 0x141678309: and rdi, rsi
    rdi = v17819;

    // 0x141678313: mov rsi, qword ptr [rbp - 0x228]
    rsi = v13151;

    // 0x14167831f: mov rdx, qword ptr [rbp - 0x220]
    rdx = v13189;

    // 0x14167832b: mov r8, rdx
    r8 = v17864;

    // 0x14167832e: mov r9, qword ptr [rbp - 0x210]
    r9 = v13234;

    // 0x141678342: mov r10, rsi
    r10 = v17885;

    // 0x14167834f: mov r8, qword ptr [rbp - 0x218]
    r8 = v13272;

    // 0x14167835e: mov r11, r8
    r11 = v17915;

    // 0x1416783c0: mov r9, rdx
    r9 = v18077;

    // 0x1416783c3: xor r9, rsi
    r9 = v18079;

    // 0x1416783ca: mov rcx, r9
    rcx = v18090;

    // 0x1416783d1: mov r8, r9
    r8 = v18090;

    // 0x1416783e5: mov r11, rdx
    r11 = v18077;

    // 0x1416783e8: xor r11, r10
    r11 = v18119;

    // 0x1416783ef: mov rcx, r11
    rcx = v18130;

    // 0x1416783f6: mov rbx, r11
    rbx = v18130;

    // 0x141678433: mov r9, rdx
    r9 = v18077;

    // 0x141678436: xor r9, rsi
    r9 = v18204;

    // 0x14167843d: mov rcx, r9
    rcx = v18215;

    // 0x141678444: mov r10, r9
    r10 = v18215;

    // 0x141678478: xor rdx, r9
    rdx = v18278;

    // 0x14167847f: mov rcx, rdx
    rcx = v18287;

    // 0x141678486: mov r10, rdx
    r10 = v18287;

    // 0x1416784ba: and r8, rdi
    r8 = v18355;

    // 0x1416784d1: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v14438;

    // 0x1416784dc: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v14467;

    // 0x1416784e3: mov rcx, rdx
    rcx = v18409;

    // 0x1416784f4: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v14494;

    // 0x14167851a: mov rax, rcx
    rax = v18436;

    // 0x14167852a: mov rcx, rax
    rcx = v18486;

    // 0x141678537: add rcx, qword ptr [rbp - 0x160]
    rcx = v18491;

    // 0x14167853e: adc r8, qword ptr [rbp - 0x158]
    r8 = v18505;

    // 0x141678545: mov rax, qword ptr [rbp - 0xd8]
    rax = v5883;

    // 0x14167854c: imul r8, rax
    r8 = v18521;

    // 0x141678550: imul rcx, rax
    rcx = v18513;

    // 0x141678554: mov r10, qword ptr [rbp - 0x100]
    r10 = v5780;

    // 0x14167855b: add r10, rcx
    r10 = v18535;

    // 0x14167855e: mov r11, qword ptr [rbp - 0x170]
    r11 = v5810;

    // 0x141678565: adc r11, r8
    r11 = v18531;

    // 0x141678568: mov al, byte ptr [rbp - 0x78]
    rax = t180;

    // 0x14167856b: and al, byte ptr [rbp - 0x28]
    rax = t181;

    // 0x14167856e: and al, byte ptr [rbp - 0x70]
    rax = t182;

    // 0x141678571: movzx r15d, al
    r15 = t183;

    // 0x141678578: and r15d, eax
    r15 = t184;

    // 0x141678587: or eax, dword ptr [rbp - 0x110]
    rax = t185;

    // 0x14167858d: or r15d, eax
    r15 = t186;

    // 0x14167859a: mov rax, qword ptr [rbp - 0x58]
    rax = v4910;

    // 0x1416785a1: add rdx, qword ptr [rbp - 0x168]
    rdx = v5923;

    // 0x1416785a8: mov r9, qword ptr [rbp - 0x60]
    r9 = v4897;

    // 0x1416785b0: add r9, rdx
    r9 = v18630;

    // 0x1416785c0: imul r9, r15
    r9 = t187;

    // 0x1416785c4: mul r15
    rax = t188;
    rdx = t189;

    // 0x1416785c7: or rdx, r9
    rdx = t190;

    // 0x1416785ca: add rax, r10
    rax = t191;

    // 0x1416785d4: adc rdx, r11
    rdx = t192;

    // 0x1416785e8: mov r8, qword ptr [rbp - 0x178]
    r8 = v4510;

    // 0x1416785ef: imul rcx, r8
    rcx = t193;

    // 0x1416785f3: mov rax, qword ptr [rbp - 0x188]
    rax = v4490;

    // 0x1416785fa: or rax, qword ptr [rbp - 0x190]
    rax = v4152;

    // 0x141678601: mov rdx, rax
    rdx = v18743;

    // 0x141678604: mov r9, rax
    r9 = v18743;

    // 0x14167860e: imul rdx, r8
    rdx = v18735;

    // 0x14167861c: imul rax, rdx
    rax = t194;

    // 0x141678620: add rax, rcx
    rax = t195;

    // 0x14167862d: imul rcx, rdx
    rcx = t196;

    // 0x14167863f: imul rdi, r8
    rdi = t197;

    // 0x141678643: imul r8, rdx
    r8 = t198;

    // 0x141678647: add rdi, rcx
    rdi = t199;

    // 0x14167864a: add r8, qword ptr [rbp - 0x1c0]
    r8 = t200;

    // 0x141678651: add r8, rcx
    r8 = t201;

    // 0x141678654: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5353;

    // 0x14167865b: or rcx, qword ptr [rbp - 0x198]
    rcx = t202;

    // 0x141678662: imul rdi, rcx
    rdi = t203;

    // 0x141678666: mov r10, rcx
    r10 = v18827;

    // 0x141678670: add rax, rdi
    rax = t204;

    // 0x141678673: sub r8, rdi
    r8 = t205;

    // 0x141678676: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5727;

    // 0x14167867d: imul r8, rdi
    r8 = t206;

    // 0x141678681: add r8, rax
    r8 = t207;

    // 0x14167868b: mov rax, r9
    rax = v18752;

    // 0x14167868e: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2792;

    // 0x141678695: imul rax, rdx
    rax = v18894;

    // 0x1416786cd: or rdi, r10
    rdi = t208;

    // 0x1416786d7: imul r8, rdi
    r8 = t209;

    // 0x1416786db: add r8, rcx
    r8 = t210;

    // 0x1416786e5: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7640;

    // 0x1416786ed: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10191;

    // 0x1416786f4: mov rax, qword ptr [rbp - 0x48]
    rax = v14367;

    // 0x141678701: mov r8, qword ptr [rbp - 0x20]
    r8 = v13065;

    // 0x141678708: mov rax, qword ptr [rbp - 0x40]
    rax = v8228;

    // 0x141678747: mov rax, rdi
    rax = v18975;

    // 0x14167874a: mov r9, qword ptr [rbp - 0x50]
    r9 = v15027;

    // 0x141678753: mov r11, qword ptr [rbp - 0x38]
    r11 = v15586;

    // 0x14167875d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7059;

    // 0x14167876b: mov rcx, r9
    rcx = v19121;

    // 0x141678774: mov r9, r11
    r9 = v19139;

    // 0x141678790: mov r13, rsi
    r13 = v19218;

    // 0x1416787a1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17806;

    // 0x1416787a5: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v10878;

    // 0x1416787ae: mov rsi, r11
    rsi = v19139;

    // 0x1416787b4: mov r14, qword ptr [rbp - 0xf8]
    r14 = v16680;

    // 0x1416787cb: mov r9, r10
    r9 = v19110;

    // 0x1416787fa: mov rdx, r8
    rdx = v19306;

    // 0x14167880e: mov rbx, rax
    rbx = v19383;

    // 0x141678821: mov r10, qword ptr [rbp - 0x20]
    r10 = v19021;

    // 0x141678834: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18997;

    // 0x14167883b: mov rax, qword ptr [rbp - 0x78]
    rax = v19072;

    // 0x141678871: mov rsi, r13
    rsi = v19225;

    // 0x14167888e: mov rdx, r14
    rdx = v19279;

    // 0x1416788cd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17806;

    // 0x1416788d1: mov r12, rsi
    r12 = v19624;

    // 0x1416788db: mov rax, qword ptr [rbp - 0x70]
    rax = v18997;

    // 0x1416788e2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v19072;

    // 0x1416788e9: mov rdi, r9
    rdi = v19304;

    // 0x1416788f9: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v10878;

    // 0x141678923: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19443;

    // 0x141678950: mov rbx, rcx
    rbx = v19918;

    // 0x141678974: mov rdx, r12
    rdx = v19791;

    // 0x141678986: mov rsi, rdx
    rsi = v20098;

    // 0x1416789a8: mov rsi, qword ptr [rbp - 0x2d8]
    rsi = v11609;

    // 0x1416789b7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v19283;

    // 0x1416789c2: mov rax, qword ptr [rbp - 0x68]
    rax = v19408;

    // 0x1416789f3: mov r12, rsi
    r12 = v20161;

    // 0x141678a37: mov rax, qword ptr [rbp - 0xc8]
    rax = v9513;

    // 0x141678a4b: mov rax, rdi
    rax = v20407;

    // 0x141678a78: mov r12, qword ptr [rbp - 0x68]
    r12 = v20258;

    // 0x141678a81: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v13798;

    // 0x141678ac7: mov r10, qword ptr [rbp - 0x70]
    r10 = v18997;

    // 0x141678ace: mov rdi, qword ptr [rbp - 0x78]
    rdi = v19072;

    // 0x141678ad5: mov r8, qword ptr [rbp - 0xe0]
    r8 = v19304;

    // 0x141678b1f: mov r8, qword ptr [rbp - 0x80]
    r8 = v19443;

    // 0x141678b7b: mov r8, qword ptr [rbp - 0x68]
    r8 = v20258;

    // 0x141678bcc: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3993;

    // 0x141678be1: mov rdx, rsi
    rdx = v21175;

    // 0x141678be4: mov r15, rsi
    r15 = v21175;

    // 0x141678c3f: mov r13, qword ptr [rbp - 0x180]
    r13 = v3438;

    // 0x141678c46: mov r8, qword ptr [rbp - 0x120]
    r8 = v5668;

    // 0x141678c51: mov r8, qword ptr [rbp - 0x2e0]
    r8 = v5749;

    // 0x141678c5c: mov r8, qword ptr [rbp - 0x160]
    r8 = v18695;

    // 0x141678c67: mov r8, qword ptr [rbp - 0x158]
    r8 = v18714;

    // 0x141678c72: mov r8, qword ptr [rbp - 0x178]
    r8 = v18873;

    // 0x141678c7d: mov r8, qword ptr [rbp - 0x128]
    r8 = v18956;

    // 0x141678c8b: seta r8b
    r8 = t211;

    // 0x141678c9d: mov r10, qword ptr [rbp - 0x50]
    r10 = v15027;

    // 0x141678ca8: mov r11, r10
    r11 = v21443;

    // 0x141678cab: mov r10, qword ptr [rbp - 0x38]
    r10 = v15586;

    // 0x141678cba: mov r11, qword ptr [rbp - 0xe8]
    r11 = v16132;

    // 0x141678cc8: mov r10, qword ptr [rbp - 0xf8]
    r10 = v16680;

    // 0x141678cd6: mov r11, qword ptr [rbp - 0xf0]
    r11 = v17242;

    // 0x141678ce4: mov rbx, r11
    rbx = v21505;

    // 0x141678ce7: mov r10, qword ptr [rbp - 0x30]
    r10 = v17806;

    // 0x141678cef: mov r11, qword ptr [rbp - 0x108]
    r11 = v18371;

    // 0x141678d30: add rsi, rdx
    rsi = v21609;

    // 0x141678d3a: imul rsi, qword ptr [rbp - 0x110]
    rsi = v21613;

    // 0x141678d42: add rax, rsi
    rax = v21632;

    // 0x141678d48: imul rcx, qword ptr [rbp - 0x168]
    rcx = t212;

    // 0x141678d50: add rcx, rax
    rcx = t213;

    // 0x141678d5a: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3436;

    // 0x141678d61: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v5432;

    // 0x141678d68: sub rcx, r8
    rcx = v21675;

    // 0x141678d6b: mov r10, qword ptr [rbp - 0x190]
    r10 = v4152;

    // 0x141678d79: or r10, qword ptr [rbp - 0xd0]
    r10 = t214;

    // 0x141678d80: mov rax, r10
    rax = v21696;

    // 0x141678d83: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4490;

    // 0x141678d8a: or rax, rdx
    rax = v21703;

    // 0x141678d8d: imul rax, rcx
    rax = t215;

    // 0x141678db6: mov rdi, rsi
    rdi = v21737;

    // 0x141678db9: sub rdi, r8
    rdi = v21745;

    // 0x141678dbc: lea rcx, [rax + r8]
    rcx = v21714;

    // 0x141678dc0: sub rdi, rax
    rdi = t216;

    // 0x141678dc3: mov rax, qword ptr [rbp - 0xb8]
    rax = v5727;

    // 0x141678dca: imul rdi, rax
    rdi = t217;

    // 0x141678dce: add rdi, rcx
    rdi = t218;

    // 0x141678dd1: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4923;

    // 0x141678dd8: mov r8, qword ptr [rbp - 0x2f0]
    r8 = v5449;

    // 0x141678ddf: sub rcx, r8
    rcx = v21779;

    // 0x141678de2: or r10, rax
    r10 = t219;

    // 0x141678de5: or r10, rdx
    r10 = v21791;

    // 0x141678de8: imul r10, rcx
    r10 = t220;

    // 0x141678dec: add r10, r8
    r10 = v21805;

    // 0x141678df9: mov rcx, qword ptr [rbp - 0x300]
    rcx = v4949;

    // 0x141678e0e: mov rax, rcx
    rax = v21819;

    // 0x141678e18: mov r9, rdx
    r9 = v21830;

    // 0x141678e1b: add r9, r8
    r9 = v21821;

    // 0x141678e1e: mov r13, qword ptr [rbp - 0x308]
    r13 = v4936;

    // 0x141678e33: mov rax, rcx
    rax = v21819;

    // 0x141678e39: mov r11, rax
    r11 = v21865;

    // 0x141678e3c: add rbx, r9
    rbx = v21847;

    // 0x141678e4d: add rdx, r14
    rdx = v21882;

    // 0x141678e54: add r15, rdx
    r15 = v21886;

    // 0x141678e61: mov rax, qword ptr [rbp - 0x118]
    rax = v5493;

    // 0x141678e79: mov r9, rax
    r9 = v21916;

    // 0x141678e7c: mov r8, rdx
    r8 = v21917;

    // 0x141678e7f: add r8, r12
    r8 = v21910;

    // 0x141678e82: add r9, r11
    r9 = v21870;

    // 0x141678e88: mov r15, qword ptr [rbp - 0x180]
    r15 = v3438;

    // 0x141678e96: mov rax, qword ptr [rbp - 0xd8]
    rax = v5883;

    // 0x141678ea5: mov r12, qword ptr [rbp - 0x10]
    r12 = v21829;

    // 0x141678ea9: add r12, r9
    r12 = v21968;

    // 0x141678eb9: mov rax, rcx
    rax = v21819;

    // 0x141678ebf: add rdx, r14
    rdx = v21882;

    // 0x141678ec6: add r13, rdx
    r13 = v21999;

    // 0x141678ec9: sub rax, r9
    rax = v21994;

    // 0x141678ecc: sbb r13, r8
    r13 = v22011;

    // 0x141678ecf: mov rcx, qword ptr [rbp - 0x100]
    rcx = v18614;

    // 0x141678edd: mov rdi, rdx
    rdi = v22042;

    // 0x141678ee0: or rdi, r13
    rdi = v22037;

    // 0x141678ee3: add rax, r12
    rax = v21974;

    // 0x141678ee9: mov r13, r15
    r13 = v21949;

    // 0x141678efa: mov rax, qword ptr [rbp - 0x310]
    rax = v4962;

    // 0x141678f01: sub rsi, rax
    rsi = t221;

    // 0x141678f04: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t222;

    // 0x141678f0c: add rsi, rax
    rsi = t223;

    // 0x141678f19: mov rcx, qword ptr [rbp - 0x318]
    rcx = v4988;

    // 0x141678f2e: mov rax, rcx
    rax = v22119;

    // 0x141678f38: add rdx, r8
    rdx = v22121;

    // 0x141678f3b: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v4975;

    // 0x141678f46: add r10, rdx
    r10 = v22145;

    // 0x141678f53: mov rax, rcx
    rax = v22119;

    // 0x141678f59: mov r8, rax
    r8 = v22171;

    // 0x141678f6a: add rdx, r11
    rdx = v22180;

    // 0x141678f71: add r14, rdx
    r14 = v22184;

    // 0x141678f8d: mov rax, qword ptr [rbp - 0x38]
    rax = v15586;

    // 0x141678faa: mov rax, qword ptr [rbp - 0x138]
    rax = v16719;

    // 0x141678fc2: and rbx, rax
    rbx = v22296;

    // 0x141678fc5: mov rax, qword ptr [rbp - 0x130]
    rax = v17285;

    // 0x141678fdd: and rbx, rax
    rbx = v22321;

    // 0x141678fe0: mov rax, qword ptr [rbp - 0x30]
    rax = v17806;

    // 0x141678ff7: and rbx, rax
    rbx = v22354;

    // 0x141678ffa: mov rax, qword ptr [rbp - 0x108]
    rax = v18371;

    // 0x141679014: mov rax, qword ptr [rbp - 0x18]
    rax = v13844;

    // 0x141679029: mov r9, rax
    r9 = v22397;

    // 0x141679036: add r9, r8
    r9 = v22402;

    // 0x141679039: adc rbx, r14
    rbx = v22416;

    // 0x141679043: mov rax, qword ptr [rbp - 0xd8]
    rax = v5883;

    // 0x14167904a: imul rbx, rax
    rbx = v22432;

    // 0x14167904e: imul r9, rax
    r9 = v22424;

    // 0x141679052: mov r14, qword ptr [rbp - 0x10]
    r14 = v22129;

    // 0x141679056: add r14, r9
    r14 = v22457;

    // 0x141679059: adc r10, rbx
    r10 = v22453;

    // 0x141679066: mov rax, rcx
    rax = v22119;

    // 0x14167906c: add rdx, r11
    rdx = v22180;

    // 0x14167906f: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4975;

    // 0x14167907a: add r8, rdx
    r8 = v22488;

    // 0x141679083: mov rcx, qword ptr [rbp - 0x100]
    rcx = v18614;

    // 0x14167908a: imul r8, rcx
    r8 = t224;

    // 0x14167908e: mul rcx
    rax = t225;
    rdx = t226;

    // 0x141679091: or rdx, r8
    rdx = t227;

    // 0x141679094: add rax, r14
    rax = t228;

    // 0x141679097: adc rdx, r10
    rdx = t229;

    // 0x1416790af: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v4884;

    // 0x1416790b6: mov rax, r9
    rax = v22593;

    // 0x1416790b9: mov rsi, qword ptr [rbp - 0x320]
    rsi = v5466;

    // 0x1416790c0: sub rax, rsi
    rax = v22595;

    // 0x1416790d0: imul rcx, qword ptr [rbp - 0x190]
    rcx = v22609;

    // 0x141679101: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5386;

    // 0x14167910b: sub rax, rsi
    rax = v22655;

    // 0x14167910e: add rsi, rcx
    rsi = v22617;

    // 0x141679114: add rsi, rdx
    rsi = v22670;

    // 0x141679117: sub rax, rdx
    rax = v22678;

    // 0x141679127: mov r10, qword ptr [rbp - 0x170]
    r10 = v18827;

    // 0x14167912e: imul rcx, r10
    rcx = t230;

    // 0x141679132: add rcx, rsi
    rcx = t231;

    // 0x141679149: mov r8, qword ptr [rbp - 0x340]
    r8 = v3006;

    // 0x141679150: mov rdx, r9
    rdx = v22593;

    // 0x141679173: imul rsi, qword ptr [rbp - 0x198]
    rsi = v22778;

    // 0x14167917b: add rdx, qword ptr [rbp - 0x328]
    rdx = t232;

    // 0x141679182: sub rdx, rsi
    rdx = t233;

    // 0x14167918f: add rdi, rdx
    rdi = t234;

    // 0x141679192: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t235;

    // 0x1416791aa: add rax, rdi
    rax = t236;

    // 0x1416791b4: add rcx, qword ptr [rbp - 0x338]
    rcx = t237;

    // 0x1416791d4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v18743;

    // 0x1416791db: imul rdx, rcx
    rdx = v22880;

    // 0x1416791e9: imul rcx, rax
    rcx = v22894;

    // 0x1416791fa: imul rax, r10
    rax = t238;

    // 0x1416791fe: sub rcx, rax
    rcx = t239;

    // 0x141679201: mov rsi, rcx
    rsi = v22914;

    // 0x14167920e: add rcx, rsi
    rcx = t240;

    // 0x141679211: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t241;

    // 0x14167921c: add rdx, rax
    rdx = t242;

    // 0x14167921f: add rdx, rcx
    rdx = t243;

    // 0x14167922c: add rax, rdx
    rax = t244;

    // 0x14167922f: add rax, qword ptr [rbp - 0x120]
    rax = t245;

    // 0x141679236: mov r12, r13
    r12 = v22071;

    // 0x141679240: pop rbp
    rbp = v2057;

    // 0x14043f217: mov rsp, r12
    rsp = v22980;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v21341;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = t246;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v21380;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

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
    rax = v21656;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v21771;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v21809;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v22109;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t247;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v23015;

    // 0x140043b5b: mov rdi, rdx
    rdi = v23065;

    // 0x140043b5e: mov rbx, rcx
    rbx = v23008;

    // 0x140043b6b: mov rdx, rcx
    rdx = v23008;

    // 0x140043b6e: imul rdx, rax
    rdx = t248;

    // 0x140043b72: mov r15, rdx
    r15 = v23285;

    // 0x140043b75: shr r15, 0x20
    r15 = t249;

    // 0x140043b79: mov rcx, rdx
    rcx = v23285;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t250;

    // 0x140043b80: shr r15, cl
    r15 = t251;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t252;

    // 0x140043b90: imul r15, rax
    r15 = t253;

    // 0x140043b94: xor r15, rbx
    r15 = t254;

    // 0x140043ba1: imul rax, r15
    rax = t255;

    // 0x140043baf: xor r8, rax
    r8 = t256;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v23356;

    // 0x14027c200: mov rax, rcx
    rax = v23358;

    // 0x14027c23b: add r8, rcx
    r8 = t257;

    // 0x14027c246: sub r8, rcx
    r8 = t258;

    // 0x14027c296: lea r9, [r8 + rcx - 0x10]
    r9 = t259;

    // 0x14027c29b: and r8, 0x20
    r8 = t260;

    // 0x14027c2a2: shr r8, 1
    r8 = t261;

    // 0x14027c2ae: neg r8
    r8 = t262;

    // 0x14027c2b6: ret
    rsp = 0x7fff001fee90;

    // 0x140043bc4: imul eax, r15d, 0x55
    rax = t263;

    // 0x140043bc8: xor al, 0x50
    rax = t264;

    // 0x140043bdb: imul rcx, r15
    rcx = t265;

    // 0x140043be9: xor rax, rcx
    rax = t266;

    // 0x140043bec: sub rax, rdx
    rax = v23606;

    // 0x140043bef: lea ecx, [r15 + r15*8]
    rcx = t267;

    // 0x140043bf3: lea ecx, [r15 + rcx*2]
    rcx = t268;

    // 0x140043bf7: xor cl, 0xb3
    rcx = t269;

    // 0x140043c2e: movsd xmm1, xmm4
    zmm1 = 0x0;

    // 0x140043c32: psrlq xmm5, 0x28
    zmm5 = 0x0;

    // 0x140043c40: movsd xmm4, xmm5
    zmm4 = 0x0;

    // 0x140043c4e: imul rcx, r15
    rcx = t270;

    // 0x140043c5c: xor r8, rcx
    r8 = t271;

    // 0x140043c5f: and r8, rax
    r8 = t272;

    // 0x140043c6c: imul rax, r15
    rax = t273;

    // 0x140043c7a: xor rcx, rax
    rcx = t274;

    // 0x140043c7d: add rcx, r8
    rcx = t275;

    // 0x140043c8a: imul rax, r15
    rax = t276;

    // 0x140043c98: xor rdx, rax
    rdx = t277;

    // 0x140043c9b: add rdx, r8
    rdx = t278;

    // 0x140043cac: movdqa xmm3, xmmword ptr [rip + 0x29639c]
    zmm3 = 0xff00000000000000ff;

    // 0x140043cb4: pand xmm2, xmm3
    zmm2 = 0x0;
    ftw = 0x5555;

    // 0x140043cb8: andpd xmm0, xmm3
    zmm0 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140494f1f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140162696: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401626a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141675752: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141675773: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xf0;
    *(uint64_t*)0x7fff001fec78 = v2792;

    // 0x141675795: cmp rcx, 0x50
    *(bytes<0>*)<sym> = 0x4897b000;

    // 0x1416757b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x84c685b40e0759ab;

    // 0x1416757c9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x84c685b40e0759ac;

    // 0x1416757e5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xc3;
    *(uint8_t*)0x7fff001fee0e = 0xd0;
    *(uint8_t*)0x7fff001fee0d = 0xd4;
    *(uint8_t*)0x7fff001fee0c = 0x42;
    *(uint64_t*)0x7fff001fee08 = v2905;

    // 0x1416757f9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xd84ab9d031ac05e;

    // 0x14167584b: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint8_t*)0x7fff001feaf3 = 0x40;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x3d;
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
    *(uint8_t*)0x7fff001fed87 = 0xc3;
    *(uint8_t*)0x7fff001fed86 = 0xd0;
    *(uint8_t*)0x7fff001fed85 = 0xd4;
    *(uint8_t*)0x7fff001fed84 = 0x42;
    *(uint8_t*)0x7fff001fed83 = 0xb7;
    *(uint8_t*)0x7fff001fed82 = 0x88;
    *(uint8_t*)0x7fff001fed81 = 0x39;
    *(uint64_t*)0x7fff001fed80 = v3258;

    // 0x141675902: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x4897b000;

    // 0x14167590f: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x14167591d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3335;

    // 0x141675941: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x6ec3314d2a15138a;

    // 0x14167594a: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x141675964: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t363;
    *(uint8_t*)0x7fff001fed6e = t364;
    *(uint8_t*)0x7fff001fed6d = t365;
    *(uint8_t*)0x7fff001fed6c = t366;
    *(uint8_t*)0x7fff001fed6b = t367;
    *(uint8_t*)0x7fff001fed6a = t368;
    *(uint8_t*)0x7fff001fed69 = t369;
    *(uint64_t*)0x7fff001fed68 = v3421;

    // 0x14167597c: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t370;
    *(uint8_t*)0x7fff001fec56 = t371;
    *(uint8_t*)0x7fff001fec55 = t372;
    *(uint8_t*)0x7fff001fec54 = t373;
    *(uint8_t*)0x7fff001fec53 = t374;
    *(uint8_t*)0x7fff001fec52 = t375;
    *(uint8_t*)0x7fff001fec51 = t376;
    *(uint64_t*)0x7fff001fec50 = v3436;

    // 0x14167598a: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v3463;

    // 0x141675995: cmp rsi, rdx
    *(bytes<0>*)<sym> = t384;

    // 0x141675998: adc r10d, 0
    *(bytes<0>*)<sym> = t385;

    // 0x1416759a3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t386;
    *(uint8_t*)0x7fff001fede6 = t387;
    *(uint8_t*)0x7fff001fede5 = t388;
    *(uint8_t*)0x7fff001fede4 = t389;
    *(uint8_t*)0x7fff001fede3 = t390;
    *(uint8_t*)0x7fff001fede2 = t391;
    *(uint8_t*)0x7fff001fede1 = t392;
    *(uint64_t*)0x7fff001fede0 = v3511;

    // 0x1416759ce: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t393;
    *(uint8_t*)0x7fff001fedee = t394;
    *(uint8_t*)0x7fff001feded = t395;
    *(uint8_t*)0x7fff001fedec = t396;
    *(uint8_t*)0x7fff001fedeb = t397;
    *(uint8_t*)0x7fff001fedea = t398;
    *(uint8_t*)0x7fff001fede9 = t399;
    *(uint64_t*)0x7fff001fede8 = v3566;

    // 0x1416759dc: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t400;
    *(uint8_t*)0x7fff001fed16 = t401;
    *(uint8_t*)0x7fff001fed15 = t402;
    *(uint8_t*)0x7fff001fed14 = t403;
    *(uint8_t*)0x7fff001fed13 = t404;
    *(uint8_t*)0x7fff001fed12 = t405;
    *(uint8_t*)0x7fff001fed11 = t406;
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
    *(uint8_t*)0x7fff001fed8f = t407;
    *(uint8_t*)0x7fff001fed8e = t408;
    *(uint8_t*)0x7fff001fed8d = t409;
    *(uint8_t*)0x7fff001fed8c = t410;
    *(uint8_t*)0x7fff001fed8b = t411;
    *(uint8_t*)0x7fff001fed8a = t412;
    *(uint8_t*)0x7fff001fed89 = t413;
    *(uint64_t*)0x7fff001fed88 = v3629;

    // 0x141675b1a: cmp rbx, rax
    *(bytes<0>*)<sym> = t414;

    // 0x141675b25: and eax, esi
    *(bytes<0>*)<sym> = t415;

    // 0x141675b90: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3350;

    // 0x141675bac: mov qword ptr [rbp - 0x338], r10
    *(uint8_t*)0x7fff001feaff = t416;
    *(uint8_t*)0x7fff001feafe = t417;
    *(uint8_t*)0x7fff001feafd = t418;
    *(uint8_t*)0x7fff001feafc = t419;
    *(uint8_t*)0x7fff001feafb = t420;
    *(uint8_t*)0x7fff001feafa = t421;
    *(uint8_t*)0x7fff001feaf9 = t422;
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
    *(bytes<0>*)<sym> = t423;

    // 0x141675db3: cmp rsi, rax
    *(bytes<0>*)<sym> = t424;

    // 0x141675dc7: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t425;
    *(uint8_t*)0x7fff001fecbe = t426;
    *(uint8_t*)0x7fff001fecbd = t427;
    *(uint8_t*)0x7fff001fecbc = t428;
    *(uint8_t*)0x7fff001fecbb = t429;
    *(uint8_t*)0x7fff001fecba = t430;
    *(uint8_t*)0x7fff001fecb9 = t431;
    *(uint64_t*)0x7fff001fecb8 = v4510;

    // 0x141675dfa: cmp rsi, rax
    *(bytes<0>*)<sym> = t432;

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
    *(uint8_t*)0x7fff001fec77 = t433;
    *(uint8_t*)0x7fff001fec76 = t434;
    *(uint8_t*)0x7fff001fec75 = t435;
    *(uint8_t*)0x7fff001fec74 = t436;
    *(uint8_t*)0x7fff001fec73 = t437;
    *(uint8_t*)0x7fff001fec72 = t438;
    *(uint8_t*)0x7fff001fec71 = t439;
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
    *(uint8_t*)0x7fff001feb27 = t440;
    *(uint8_t*)0x7fff001feb26 = t441;
    *(uint8_t*)0x7fff001feb25 = t442;
    *(uint8_t*)0x7fff001feb24 = t443;
    *(uint8_t*)0x7fff001feb23 = t444;
    *(uint8_t*)0x7fff001feb22 = t445;
    *(uint8_t*)0x7fff001feb21 = t446;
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
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v5001;

    // 0x141675ebe: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = t447;
    *(uint8_t*)0x7fff001feb0e = t448;
    *(uint8_t*)0x7fff001feb0d = t449;
    *(uint8_t*)0x7fff001feb0c = t450;
    *(uint8_t*)0x7fff001feb0b = t451;
    *(uint8_t*)0x7fff001feb0a = t452;
    *(uint8_t*)0x7fff001feb09 = t453;
    *(uint64_t*)0x7fff001feb08 = v5027;

    // 0x141675fc7: movzx edx, dl
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x141675fca: and edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t456;

    // 0x141675fcd: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t457;
    *(uint8_t*)0x7fff001fed66 = t458;
    *(uint8_t*)0x7fff001fed65 = t459;
    *(uint8_t*)0x7fff001fed64 = t460;
    *(uint8_t*)0x7fff001fed63 = t461;
    *(uint8_t*)0x7fff001fed62 = t462;
    *(uint8_t*)0x7fff001fed61 = t463;
    *(uint64_t*)0x7fff001fed60 = v5353;

    // 0x141676013: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v5432;

    // 0x14167602c: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v5449;

    // 0x14167603f: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v5466;

    // 0x14167606e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5493;

    // 0x141676089: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1416760df: and r8d, r9d
    *(bytes<0>*)<sym> = t464;

    // 0x1416760e6: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t465;
    *(uint8_t*)0x7fff001fed26 = t466;
    *(uint8_t*)0x7fff001fed25 = t467;
    *(uint8_t*)0x7fff001fed24 = t468;
    *(uint8_t*)0x7fff001fed23 = t469;
    *(uint8_t*)0x7fff001fed22 = t470;
    *(uint8_t*)0x7fff001fed21 = t471;
    *(uint64_t*)0x7fff001fed20 = v5636;

    // 0x1416760fd: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t472;
    *(uint8_t*)0x7fff001fed16 = t473;
    *(uint8_t*)0x7fff001fed15 = t474;
    *(uint8_t*)0x7fff001fed14 = t475;
    *(uint8_t*)0x7fff001fed13 = t476;
    *(uint8_t*)0x7fff001fed12 = t477;
    *(uint8_t*)0x7fff001fed11 = t478;
    *(uint64_t*)0x7fff001fed10 = v5668;

    // 0x14167610e: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0xe2;
    *(uint8_t*)0x7fff001fec6e = 0x26;
    *(uint8_t*)0x7fff001fec6d = 0x25;
    *(uint8_t*)0x7fff001fec6c = 0xa5;
    *(uint8_t*)0x7fff001fec6b = 0xd4;
    *(uint8_t*)0x7fff001fec6a = 0x13;
    *(uint8_t*)0x7fff001fec69 = 0xb;
    *(uint64_t*)0x7fff001fec68 = v5386;

    // 0x141676132: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t479;
    *(uint8_t*)0x7fff001fed7e = t480;
    *(uint8_t*)0x7fff001fed7d = t481;
    *(uint8_t*)0x7fff001fed7c = t482;
    *(uint8_t*)0x7fff001fed7b = t483;
    *(uint8_t*)0x7fff001fed7a = t484;
    *(uint8_t*)0x7fff001fed79 = t485;
    *(uint64_t*)0x7fff001fed78 = v5727;

    // 0x141676140: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t486;
    *(uint8_t*)0x7fff001feb56 = t487;
    *(uint8_t*)0x7fff001feb55 = t488;
    *(uint8_t*)0x7fff001feb54 = t489;
    *(uint8_t*)0x7fff001feb53 = t490;
    *(uint8_t*)0x7fff001feb52 = t491;
    *(uint8_t*)0x7fff001feb51 = t492;
    *(uint64_t*)0x7fff001feb50 = v5749;

    // 0x141676169: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5780;

    // 0x14167617e: mov qword ptr [rbp - 0x170], r8
    *(uint64_t*)0x7fff001fecc0 = v5810;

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
    *(uint64_t*)0x7fff001fed58 = v5883;

    // 0x1416761cb: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v5905;

    // 0x1416761e0: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v5923;

    // 0x1416761f1: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5950;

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
    *(uint64_t*)0x7fff001fed90 = v7059;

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
    *(uint64_t*)0x7fff001fedb0 = v7640;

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
    *(uint64_t*)0x7fff001fedf0 = v8228;

    // 0x141676837: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8269;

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
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9513;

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
    *(uint64_t*)0x7fff001fece0 = v10191;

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
    *(uint64_t*)0x7fff001feb60 = v10303;

    // 0x141676ded: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10332;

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
    *(uint64_t*)0x7fff001fec80 = v10878;

    // 0x141676f89: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v10907;

    // 0x141676f97: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v10930;

    // 0x141676fb1: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10968;

    // 0x141676fcc: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v11013;

    // 0x141676fe2: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9622;

    // 0x141676fed: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11062;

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
    *(uint64_t*)0x7fff001feb70 = v11174;

    // 0x141677045: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11203;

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
    *(uint64_t*)0x7fff001feb58 = v11609;

    // 0x141677197: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v11665;

    // 0x1416771b8: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v11705;

    // 0x1416771d2: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v11750;

    // 0x1416771ed: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v11788;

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
    *(uint64_t*)0x7fff001feba0 = v11900;

    // 0x141677243: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v11929;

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
    *(uint64_t*)0x7fff001fee18 = v12376;

    // 0x1416773ad: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v12396;

    // 0x1416773c2: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v12425;

    // 0x1416773de: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12477;

    // 0x1416773f3: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v12506;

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
    *(uint64_t*)0x7fff001febc8 = v12610;

    // 0x141677444: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v12639;

    // 0x14167745a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167745f: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167746d: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141677578: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13065;

    // 0x141677598: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13106;

    // 0x1416775b2: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v13151;

    // 0x1416775cb: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v13189;

    // 0x1416775e6: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13234;

    // 0x141677603: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v13272;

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
    *(uint64_t*)0x7fff001febf8 = v13375;

    // 0x14167764e: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v13402;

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
    *(uint64_t*)0x7fff001fec88 = v13798;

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
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14367;

    // 0x141677916: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v14384;

    // 0x141677922: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v14405;

    // 0x141677929: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v13844;

    // 0x141677937: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0xff;
    *(uint8_t*)0x7fff001fec4e = 0xff;
    *(uint8_t*)0x7fff001fec4d = 0xff;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0xff;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0xff;
    *(uint64_t*)0x7fff001fec48 = v14438;

    // 0x141677947: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v14467;

    // 0x141677957: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint64_t*)0x7fff001fec38 = v14494;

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
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15027;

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
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15586;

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
    *(uint64_t*)0x7fff001fed38 = v16680;

    // 0x141677fb6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v16719;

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
    *(uint64_t*)0x7fff001fed40 = v17242;

    // 0x141678166: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v17285;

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
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17806;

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
    *(uint64_t*)0x7fff001fed28 = v18371;

    // 0x1416784d8: cmp rdi, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1416784fb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141678571: movzx r15d, al
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x141678578: and r15d, eax
    *(bytes<0>*)<sym> = t495;

    // 0x141678587: or eax, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t496;

    // 0x14167858d: or r15d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x1416785b9: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t498;
    *(uint8_t*)0x7fff001fed36 = t499;
    *(uint8_t*)0x7fff001fed35 = t500;
    *(uint8_t*)0x7fff001fed34 = t501;
    *(uint8_t*)0x7fff001fed33 = t502;
    *(uint8_t*)0x7fff001fed32 = t503;
    *(uint8_t*)0x7fff001fed31 = t504;
    *(uint64_t*)0x7fff001fed30 = v18614;

    // 0x1416785cd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t505;
    *(uint8_t*)0x7fff001fecd6 = t506;
    *(uint8_t*)0x7fff001fecd5 = t507;
    *(uint8_t*)0x7fff001fecd4 = t508;
    *(uint8_t*)0x7fff001fecd3 = t509;
    *(uint8_t*)0x7fff001fecd2 = t510;
    *(uint8_t*)0x7fff001fecd1 = t511;
    *(uint64_t*)0x7fff001fecd0 = v18695;

    // 0x1416785d7: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t512;
    *(uint8_t*)0x7fff001fecde = t513;
    *(uint8_t*)0x7fff001fecdd = t514;
    *(uint8_t*)0x7fff001fecdc = t515;
    *(uint8_t*)0x7fff001fecdb = t516;
    *(uint8_t*)0x7fff001fecda = t517;
    *(uint8_t*)0x7fff001fecd9 = t518;
    *(uint64_t*)0x7fff001fecd8 = v18714;

    // 0x141678607: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18743;

    // 0x141678669: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t519;
    *(uint8_t*)0x7fff001fecc6 = t520;
    *(uint8_t*)0x7fff001fecc5 = t521;
    *(uint8_t*)0x7fff001fecc4 = t522;
    *(uint8_t*)0x7fff001fecc3 = t523;
    *(uint8_t*)0x7fff001fecc2 = t524;
    *(uint8_t*)0x7fff001fecc1 = t525;
    *(uint64_t*)0x7fff001fecc0 = v18827;

    // 0x141678684: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t526;
    *(uint8_t*)0x7fff001fecbe = t527;
    *(uint8_t*)0x7fff001fecbd = t528;
    *(uint8_t*)0x7fff001fecbc = t529;
    *(uint8_t*)0x7fff001fecbb = t530;
    *(uint8_t*)0x7fff001fecba = t531;
    *(uint8_t*)0x7fff001fecb9 = t532;
    *(uint64_t*)0x7fff001fecb8 = v18873;

    // 0x1416786d0: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t533;
    *(uint8_t*)0x7fff001fecce = t534;
    *(uint8_t*)0x7fff001feccd = t535;
    *(uint8_t*)0x7fff001feccc = t536;
    *(uint8_t*)0x7fff001feccb = t537;
    *(uint8_t*)0x7fff001fecca = t538;
    *(uint8_t*)0x7fff001fecc9 = t539;
    *(uint64_t*)0x7fff001fecc8 = v18934;

    // 0x1416786de: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t540;
    *(uint8_t*)0x7fff001fed0e = t541;
    *(uint8_t*)0x7fff001fed0d = t542;
    *(uint8_t*)0x7fff001fed0c = t543;
    *(uint8_t*)0x7fff001fed0b = t544;
    *(uint8_t*)0x7fff001fed0a = t545;
    *(uint8_t*)0x7fff001fed09 = t546;
    *(uint64_t*)0x7fff001fed08 = v18956;

    // 0x14167870f: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x2;
    *(uint32_t*)0x7fff001feda4 = 0x2;

    // 0x141678718: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19021;

    // 0x14167871c: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16132;

    // 0x141678729: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18997;

    // 0x14167872f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19072;

    // 0x14167877c: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x6;
    *(uint32_t*)0x7fff001fedac = 0x6;

    // 0x1416787c1: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v19283;

    // 0x1416787e8: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x141678807: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v19408;

    // 0x141678858: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19443;

    // 0x14167886e: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x1;
    *(uint32_t*)0x7fff001fee10 = 0x101;

    // 0x1416788c0: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x9;

    // 0x1416788ec: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19304;

    // 0x1416789ed: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20258;

    // 0x141678a42: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0x3c;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint32_t*)0x7fff001fed88 = 0x5a3c5602;

    // 0x141678a4e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20407;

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
    *(uint8_t*)0x7fff001fee47 = t547;
    *(uint8_t*)0x7fff001fee46 = t548;
    *(uint8_t*)0x7fff001fee45 = t549;
    *(uint8_t*)0x7fff001fee44 = t550;
    *(uint8_t*)0x7fff001fee43 = t551;
    *(uint8_t*)0x7fff001fee42 = t552;
    *(uint8_t*)0x7fff001fee41 = t553;
    *(uint64_t*)0x7fff001fee40 = v21328;

    // 0x141678c58: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
    *(uint64_t*)0x7fff001fee48 = v21341;

    // 0x141678c63: mov qword ptr [r13 + 0x10], r8
    *(uint8_t*)0x7fff001fee57 = t561;
    *(uint8_t*)0x7fff001fee56 = t562;
    *(uint8_t*)0x7fff001fee55 = t563;
    *(uint8_t*)0x7fff001fee54 = t564;
    *(uint8_t*)0x7fff001fee53 = t565;
    *(uint8_t*)0x7fff001fee52 = t566;
    *(uint8_t*)0x7fff001fee51 = t567;
    *(uint64_t*)0x7fff001fee50 = v21354;

    // 0x141678c6e: mov qword ptr [r13 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = t568;
    *(uint8_t*)0x7fff001fee5e = t569;
    *(uint8_t*)0x7fff001fee5d = t570;
    *(uint8_t*)0x7fff001fee5c = t571;
    *(uint8_t*)0x7fff001fee5b = t572;
    *(uint8_t*)0x7fff001fee5a = t573;
    *(uint8_t*)0x7fff001fee59 = t574;
    *(uint64_t*)0x7fff001fee58 = v21367;

    // 0x141678c79: mov qword ptr [r13 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t575;
    *(uint8_t*)0x7fff001fee76 = t576;
    *(uint8_t*)0x7fff001fee75 = t577;
    *(uint8_t*)0x7fff001fee74 = t578;
    *(uint8_t*)0x7fff001fee73 = t579;
    *(uint8_t*)0x7fff001fee72 = t580;
    *(uint8_t*)0x7fff001fee71 = t581;
    *(uint64_t*)0x7fff001fee70 = v21380;

    // 0x141678c84: mov qword ptr [r13 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t582;
    *(uint8_t*)0x7fff001feeee = t583;
    *(uint8_t*)0x7fff001feeed = t584;
    *(uint8_t*)0x7fff001feeec = t585;
    *(uint8_t*)0x7fff001feeeb = t586;
    *(uint8_t*)0x7fff001feeea = t587;
    *(uint8_t*)0x7fff001feee9 = t588;
    *(uint64_t*)0x7fff001feee8 = v21393;

    // 0x141678c95: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141678d53: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t589;
    *(uint8_t*)0x7fff001fef36 = t590;
    *(uint8_t*)0x7fff001fef35 = t591;
    *(uint8_t*)0x7fff001fef34 = t592;
    *(uint8_t*)0x7fff001fef33 = t593;
    *(uint8_t*)0x7fff001fef32 = t594;
    *(uint8_t*)0x7fff001fef31 = t595;
    *(uint64_t*)0x7fff001fef30 = v21656;

    // 0x141678e14: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21829;

    // 0x141678e8f: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t596;
    *(uint8_t*)0x7fff001fef96 = t597;
    *(uint8_t*)0x7fff001fef95 = t598;
    *(uint8_t*)0x7fff001fef94 = t599;
    *(uint8_t*)0x7fff001fef93 = t600;
    *(uint8_t*)0x7fff001fef92 = t601;
    *(uint8_t*)0x7fff001fef91 = t602;
    *(uint64_t*)0x7fff001fef90 = v21771;

    // 0x141678eec: mov qword ptr [r15 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t603;
    *(uint8_t*)0x7fff001fef9e = t604;
    *(uint8_t*)0x7fff001fef9d = t605;
    *(uint8_t*)0x7fff001fef9c = t606;
    *(uint8_t*)0x7fff001fef9b = t607;
    *(uint8_t*)0x7fff001fef9a = t608;
    *(uint8_t*)0x7fff001fef99 = t609;
    *(uint64_t*)0x7fff001fef98 = v21809;

    // 0x141678ef3: mov qword ptr [r15 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v22055;

    // 0x141678f34: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22129;

    // 0x14167903c: mov qword ptr [r13 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v22063;

    // 0x14167909a: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t610;
    *(uint8_t*)0x7fff001fefb6 = t611;
    *(uint8_t*)0x7fff001fefb5 = t612;
    *(uint8_t*)0x7fff001fefb4 = t613;
    *(uint8_t*)0x7fff001fefb3 = t614;
    *(uint8_t*)0x7fff001fefb2 = t615;
    *(uint8_t*)0x7fff001fefb1 = t616;
    *(uint64_t*)0x7fff001fefb0 = v22109;

    // 0x1416790a1: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t617;
    *(uint8_t*)0x7fff001fefbe = t618;
    *(uint8_t*)0x7fff001fefbd = t619;
    *(uint8_t*)0x7fff001fefbc = t620;
    *(uint8_t*)0x7fff001fefbb = t621;
    *(uint8_t*)0x7fff001fefba = t622;
    *(uint8_t*)0x7fff001fefb9 = t623;
    *(uint64_t*)0x7fff001fefb8 = v22544;

    // 0x1416790a8: mov qword ptr [r13 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t624;
    *(uint8_t*)0x7fff001fefc6 = t625;
    *(uint8_t*)0x7fff001fefc5 = t626;
    *(uint8_t*)0x7fff001fefc4 = t627;
    *(uint8_t*)0x7fff001fefc3 = t628;
    *(uint8_t*)0x7fff001fefc2 = t629;
    *(uint8_t*)0x7fff001fefc1 = t630;
    *(uint64_t*)0x7fff001fefc0 = v22552;

    // 0x141679135: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint64_t*)0x7fff001fefd8 = v22718;

    // 0x1416791ad: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t638;
    *(uint8_t*)0x7fff001fefe6 = t639;
    *(uint8_t*)0x7fff001fefe5 = t640;
    *(uint8_t*)0x7fff001fefe4 = t641;
    *(uint8_t*)0x7fff001fefe3 = t642;
    *(uint8_t*)0x7fff001fefe2 = t643;
    *(uint8_t*)0x7fff001fefe1 = t644;
    *(uint64_t*)0x7fff001fefe0 = v22838;

    // 0x1416791bb: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t645;
    *(uint8_t*)0x7fff001fefee = t646;
    *(uint8_t*)0x7fff001fefed = t647;
    *(uint8_t*)0x7fff001fefec = t648;
    *(uint8_t*)0x7fff001fefeb = t649;
    *(uint8_t*)0x7fff001fefea = t650;
    *(uint8_t*)0x7fff001fefe9 = t651;
    *(uint64_t*)0x7fff001fefe8 = v22857;

    // 0x14043f21a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x14043f21f;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t652;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t653;

    // 0x14043f227: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x14043f22b;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t654;
    *(uint8_t*)0x7fff001feff6 = t655;
    *(uint8_t*)0x7fff001feff5 = t656;
    *(uint8_t*)0x7fff001feff4 = t657;
    *(uint8_t*)0x7fff001feff3 = t658;
    *(uint8_t*)0x7fff001feff2 = t659;
    *(uint8_t*)0x7fff001feff1 = t660;
    *(uint64_t*)0x7fff001feff0 = v23045;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t661;
    *(uint8_t*)0x7fff001fefee = t662;
    *(uint8_t*)0x7fff001fefed = t663;
    *(uint8_t*)0x7fff001fefec = t664;
    *(uint8_t*)0x7fff001fefeb = t665;
    *(uint8_t*)0x7fff001fefea = t666;
    *(uint8_t*)0x7fff001fefe9 = t667;
    *(uint64_t*)0x7fff001fefe8 = v23021;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t668;
    *(uint8_t*)0x7fff001fefe6 = t669;
    *(uint8_t*)0x7fff001fefe5 = t670;
    *(uint8_t*)0x7fff001fefe4 = t671;
    *(uint8_t*)0x7fff001fefe3 = t672;
    *(uint8_t*)0x7fff001fefe2 = t673;
    *(uint8_t*)0x7fff001fefe1 = t674;
    *(uint64_t*)0x7fff001fefe0 = v23043;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v23019;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t675;
    *(uint8_t*)0x7fff001fefd6 = t676;
    *(uint8_t*)0x7fff001fefd5 = t677;
    *(uint8_t*)0x7fff001fefd4 = t678;
    *(uint8_t*)0x7fff001fefd3 = t679;
    *(uint8_t*)0x7fff001fefd2 = t680;
    *(uint8_t*)0x7fff001fefd1 = t681;
    *(uint64_t*)0x7fff001fefd0 = v23029;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t682;
    *(uint8_t*)0x7fff001fefce = t683;
    *(uint8_t*)0x7fff001fefcd = t684;
    *(uint8_t*)0x7fff001fefcc = t685;
    *(uint8_t*)0x7fff001fefcb = t686;
    *(uint8_t*)0x7fff001fefca = t687;
    *(uint8_t*)0x7fff001fefc9 = t688;
    *(uint64_t*)0x7fff001fefc8 = v23061;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t689;
    *(uint8_t*)0x7fff001fefc6 = t690;
    *(uint8_t*)0x7fff001fefc5 = t691;
    *(uint8_t*)0x7fff001fefc4 = t692;
    *(uint8_t*)0x7fff001fefc3 = t693;
    *(uint8_t*)0x7fff001fefc2 = t694;
    *(uint8_t*)0x7fff001fefc1 = t695;
    *(uint64_t*)0x7fff001fefc0 = v23059;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t696;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t697;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = t698;

    // 0x14027c29f: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14027c2a5: movups xmmword ptr [r9], xmm0
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14027c2a9: movups xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14027c2b1: movups xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x140043bc4: imul eax, r15d, 0x55
    *(bytes<0>*)<sym> = t699;

    // 0x140043bef: lea ecx, [r15 + r15*8]
    *(bytes<0>*)<sym> = t700;

    // 0x140043bf3: lea ecx, [r15 + rcx*2]
    *(bytes<0>*)<sym> = t701;
```
