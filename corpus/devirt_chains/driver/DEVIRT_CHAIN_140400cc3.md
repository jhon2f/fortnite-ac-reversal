# Devirtualized pseudocode — chain driver_140400cc3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140400cc3` |
| seed | `0x16f37fcfe76285e4` |
| insns_emulated | `3579` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1402` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 904 |
| raw mem_writes | 6298 |
| stmts after lifting | 2164 |
| constant-only writes before fold | 1123 |
| constant-only writes after fold  | 1123 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 554 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x10
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1404
```

## CSE common sub-expressions

```
    t1 = (v3378 ^ v3376)
    t2 = (v3380 * v3376)
    t3 = (v3391 >> 0x3c)
    t4 = (v3400 >> 0x20)
    t5 = (v3402 >> (zext<64>(extract<7:0>(v3393)) & 0x3f))
    t6 = (v3409 ^ v3387)
    t7 = (v3425 ^ v3423)
    t8 = (v3427 * v3423)
    t9 = (v3438 >> 0x3c)
   t10 = (v3447 >> 0x20)
   t11 = (v3449 >> (zext<64>(extract<7:0>(v3440)) & 0x3f))
   t12 = (v3416 * v3376)
   t13 = (v3456 ^ v3434)
   t14 = (v3467 * v3423)
   t15 = (v3463 ^ v3474)
   t16 = (v3487 ^ v3485)
   t17 = (v3500 * v3485)
   t18 = (v3511 >> 0x3c)
   t19 = (v3520 >> 0x20)
   t20 = (v3522 >> (zext<64>(extract<7:0>(v3513)) & 0x3f))
   t21 = (v3536 ^ v3478)
   t22 = (v3529 ^ v3507)
   t23 = (v3545 * v3485)
   t24 = (v3552 ^ v3474)
   t25 = (v3574 ^ v3567)
   t26 = (v3576 | v3538)
   t27 = concat(extract<63:8>(v3507), ((v3612 == 1) ? 0x1 : 0x0))
   t28 = (v3374 ^ v3616)
   t29 = (v3618 * v3616)
   t30 = (v3629 >> 0x3c)
   t31 = (v3638 >> 0x20)
   t32 = (v3640 >> (zext<64>(extract<7:0>(v3631)) & 0x3f))
   t33 = (v3647 ^ v3625)
   t34 = (v3654 * v3616)
   t35 = concat(extract<63:8>(v3507), 0x0)
   t36 = (v3661 ^ v3474)
   t37 = concat(0x0, ((v3694 == 1) ? 0x1 : 0x0))
   t38 = (v3702 ^ v3700)
   t39 = (v3704 * v3700)
   t40 = (v3715 >> 0x3c)
   t41 = (v3724 >> 0x20)
   t42 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t43 = (v3733 ^ v3711)
   t44 = (v3760 * v3700)
   t45 = (v3773 ^ v3771)
   t46 = (v3775 * v3771)
   t47 = (v3786 >> 0x3c)
   t48 = (v3795 >> 0x20)
   t49 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t50 = (v3804 ^ v3782)
   t51 = (v3811 * v3771)
   t52 = (v3818 ^ v3767)
   t53 = concat(0x7fff001fee, ((v3850 == 1) ? 0x1 : 0x0))
   t54 = (v3860 ^ v3858)
   t55 = (v3873 * v3858)
   t56 = (v3884 >> 0x3c)
   t57 = (v3893 >> 0x20)
   t58 = (v3895 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t59 = (v3902 ^ v3880)
   t60 = (v3909 * v3858)
   t61 = (v3916 ^ v3767)
   t62 = concat(extract<63:8>(v3767), ((v3946 == 1) ? 0x1 : 0x0))
   t63 = (v3698 ^ v3954)
   t64 = (v3956 * v3954)
   t65 = (v3967 >> 0x3c)
   t66 = (v3976 >> 0x20)
   t67 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t68 = (v3985 ^ v3963)
   t69 = (v3992 * v3954)
   t70 = (v3999 ^ v3840)
   t71 = concat(extract<63:8>(v3969), ((v4018 == 1) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v3767), (((v3946 == 1) ? 0x1 : 0x0) & ((v3850 == 1) ? 0x1 : 0x0)))
   t73 = concat(extract<63:8>(v3767), ((((v3946 == 1) ? 0x1 : 0x0) & ((v3850 == 1) ? 0x1 : 0x0)) & ((v4018 == 1) ? 0x1 : 0x0)))
   t74 = zext<?>(v4062)
   t75 = (v4558 >> 0x25)
   t76 = (v4579 & v4637)
   t77 = (v4612 >> 0x26)
   t78 = zext<?>(v4668)
   t79 = (v4581 & v4637)
   t80 = (v4692 << 0x26)
   t81 = (v4700 | v4677)
   t82 = (v4727 - v4725)
   t83 = (v4737 + v4729)
   t84 = (v4756 - v4764)
   t85 = (v4776 + v4768)
   t86 = (v4764 + v4725)
   t87 = (v4794 + v4786)
   t88 = (v4817 * v4804)
   t89 = (v4825 ^ v4823)
   t90 = (v4827 * v4823)
   t91 = (v4838 >> 0x3c)
   t92 = (v4847 >> 0x20)
   t93 = (v4849 >> (zext<64>(extract<7:0>(v4840)) & 0x3f))
   t94 = (v4856 ^ v4834)
   t95 = (v4875 * v4823)
   t96 = (v4888 ^ v4886)
   t97 = (v4890 * v4886)
   t98 = (v4901 >> 0x3c)
   t99 = (v4910 >> 0x20)
  t100 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
  t101 = (v4919 ^ v4897)
  t102 = (v4926 * v4886)
  t103 = (v4882 ^ v4933)
  t104 = (v4946 ^ v4944)
  t105 = (v4948 * v4944)
  t106 = (v4959 >> 0x3c)
  t107 = (v4968 >> 0x20)
  t108 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
  t109 = (v4984 + v4937)
  t110 = (v4977 ^ v4955)
  t111 = (v4994 * v4944)
  t112 = (v5001 ^ v4933)
  t113 = (v5014 ^ v5012)
  t114 = (v5027 * v5012)
  t115 = (v5038 >> 0x3c)
  t116 = (v5047 >> 0x20)
  t117 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
  t118 = (v5063 ^ v5005)
  t119 = (v5056 ^ v5034)
  t120 = (v5072 * v5012)
  t121 = (v5079 ^ v4933)
  t122 = (v5090 ^ v5083)
  t123 = (v5092 | v5065)
  t124 = concat(0x0, ((v5111 == 1) ? 0x1 : 0x0))
  t125 = (v4819 ^ v5285)
  t126 = (v5287 * v5285)
  t127 = (v5298 >> 0x3c)
  t128 = (v5307 >> 0x20)
  t129 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
  t130 = (v5316 ^ v5294)
  t131 = (v5336 * v5285)
  t132 = (v5343 ^ v4933)
  t133 = concat(0x0, ((v5362 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5368)
  t135 = (v4986 * v5369)
  t136 = (v5413 - v5385)
  t137 = (v5423 + v5385)
  t138 = (v5535 - v5527)
  t139 = (v5545 + v5537)
  t140 = (v5557 ^ v5555)
  t141 = (v5559 * v5555)
  t142 = (v5570 >> 0x3c)
  t143 = (v5579 >> 0x20)
  t144 = (v5581 >> (zext<64>(extract<7:0>(v5572)) & 0x3f))
  t145 = (v5588 ^ v5566)
  t146 = (v5607 * v5555)
  t147 = (v5614 ^ v3474)
  t148 = (v5636 - v5599)
  t149 = (v5650 - v5599)
  t150 = (v5670 ^ v5668)
  t151 = (v5672 * v5668)
  t152 = (v5683 >> 0x3c)
  t153 = (v5692 >> 0x20)
  t154 = (v5694 >> (zext<64>(extract<7:0>(v5685)) & 0x3f))
  t155 = (v5708 + v5660)
  t156 = (v5701 ^ v5679)
  t157 = (v5718 * v5668)
  t158 = (v5725 ^ v3767)
  t159 = (v5750 - v5599)
  t160 = (v5776 - v5742)
  t161 = (v5798 + v5790)
  t162 = (v5742 + v5113)
  t163 = (v5816 + v5830)
  t164 = (v5885 * v5126)
  t165 = (v5891 * v5369)
  t166 = (v5924 - v5914)
  t167 = (v5939 + v5931)
  t168 = (v5126 - v5914)
  t169 = (v5991 ^ v4804)
  t170 = (v6000 - v5914)
  t171 = (v6021 * v5993)
  t172 = (v6023 - v5914)
  t173 = (v5914 + v5979)
  t174 = (v5983 - v5979)
  t175 = (v6013 - v5979)
  t176 = (v6027 - v5979)
  t177 = (v6153 * v6155)
  t178 = (v6157 - v6161)
  t179 = (v6163 * v5369)
  t180 = (v6171 + v6161)
  t181 = (v6183 * v6155)
  t182 = (v6189 * v6155)
  t183 = (v6155 - v6175)
  t184 = (v6185 - v6175)
  t185 = (v6207 - v6203)
  t186 = (v6191 - v6175)
  t187 = (v6227 - v6203)
  t188 = (v6195 - v6243)
  t189 = (v6175 + v6243)
  t190 = (v6332 * v6334)
  t191 = (v6353 * v6349)
  t192 = (v6355 + v6336)
  t193 = (v6349 * v6330)
  t194 = (v6371 * v6334)
  t195 = (v6367 + v6373)
  t196 = (v6421 & v6431)
  t197 = (v6456 >> 0x28)
  t198 = zext<?>(v6467)
  t199 = zext<?>(v6483)
  t200 = zext<?>(v6507)
  t201 = (v6508 << 0x28)
  t202 = (v6536 | v6340)
  t203 = (v6410 - v6523)
  t204 = (v6550 * v6543)
  t205 = (v6558 + v6523)
  t206 = (v6581 - v6523)
  t207 = (v6583 * v6543)
  t208 = (v6591 + v6523)
  t209 = (v6614 * v6616)
  t210 = (v6618 - v6644)
  t211 = (v6636 - v6632)
  t212 = -(v6680)
  t213 = (v6777 * v6530)
  t214 = (v6804 - v6789)
  t215 = (v6822 * v6824)
  t216 = (v6824 - v6814)
  t217 = (v6826 - v6814)
  t218 = (v6814 + v6820)
  t219 = (v6830 - v6820)
  t220 = (v6838 - v6820)
  t221 = concat(extract<63:8>(v6894), ((v4018 == 1) ? 0x1 : 0x0))
  t222 = concat(extract<63:8>(v6894), (((v4018 == 1) ? 0x1 : 0x0) & ((v3946 == 1) ? 0x1 : 0x0)))
  t223 = concat(extract<63:8>(v6894), ((((v4018 == 1) ? 0x1 : 0x0) & ((v3946 == 1) ? 0x1 : 0x0)) & ((v3850 == 1) ? 0x1 : 0x0)))
  t224 = zext<?>(v6930)
  t225 = zext<?>(v6935)
  t226 = (v6530 * v7039)
  t227 = (v7061 * v7063)
  t228 = (v7063 - v7059)
  t229 = (v7047 + v7079)
  t230 = (v7039 - v7083)
  t231 = (v7065 - v7059)
  t232 = (v7099 - v7079)
  t233 = (v7133 - v7059)
  t234 = (v7135 - v7079)
  t235 = (v7079 + v7059)
  t236 = (v5729 - v7310)
  t237 = (v7352 + v7344)
  t238 = (v7405 + v5618)
  t239 = (v7460 * v7462)
  t240 = (v7468 * v7462)
  t241 = (v7474 + v7470)
  t242 = (v7470 - v7484)
  t243 = (v7496 + v7488)
  t244 = (v7518 + v7510)
  t245 = (v7540 + v7532)
  t246 = (v7554 + v7562)
  t247 = (v7564 + 0x94e6e)
  t248 = (v7464 + v7419)
  t249 = (v7584 + v7484)
  t250 = (v7632 + v7624)
  t251 = (v7634 + v5840)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v3374)
  t337 = extract<55:48>(v3374)
  t338 = extract<47:40>(v3374)
  t339 = extract<39:32>(v3374)
  t340 = extract<31:24>(v3374)
  t341 = extract<23:16>(v3374)
  t342 = extract<15:8>(v3374)
  t343 = extract<63:56>(v3474)
  t344 = extract<55:48>(v3474)
  t345 = extract<47:40>(v3474)
  t346 = extract<39:32>(v3474)
  t347 = extract<31:24>(v3474)
  t348 = extract<23:16>(v3474)
  t349 = extract<15:8>(v3474)
  t350 = (v3672 - v3679)
  t351 = (v3833 - v3842)
  t352 = ((v3850 == 1) ? 0x1 : 0x0)
  t353 = extract<63:56>(v3698)
  t354 = extract<55:48>(v3698)
  t355 = extract<47:40>(v3698)
  t356 = extract<39:32>(v3698)
  t357 = extract<31:24>(v3698)
  t358 = extract<23:16>(v3698)
  t359 = extract<15:8>(v3698)
  t360 = extract<63:56>(v3767)
  t361 = extract<55:48>(v3767)
  t362 = extract<47:40>(v3767)
  t363 = extract<39:32>(v3767)
  t364 = extract<31:24>(v3767)
  t365 = extract<23:16>(v3767)
  t366 = extract<15:8>(v3767)
  t367 = (v3920 - v3938)
  t368 = ((v3946 == 1) ? 0x1 : 0x0)
  t369 = (v4003 - v4010)
  t370 = ((v4018 == 1) ? 0x1 : 0x0)
  t371 = ((((v3946 == 1) ? 0x1 : 0x0) & ((v3850 == 1) ? 0x1 : 0x0)) & ((v4018 == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v4061)
  t373 = (extract<31:0>(v4653) + zext<?>(v4662))
  t374 = extract<63:56>(v4707)
  t375 = extract<55:48>(v4707)
  t376 = extract<47:40>(v4707)
  t377 = extract<39:32>(v4707)
  t378 = extract<31:24>(v4707)
  t379 = extract<23:16>(v4707)
  t380 = extract<15:8>(v4707)
  t381 = extract<63:56>(v4804)
  t382 = extract<55:48>(v4804)
  t383 = extract<47:40>(v4804)
  t384 = extract<39:32>(v4804)
  t385 = extract<31:24>(v4804)
  t386 = extract<23:16>(v4804)
  t387 = extract<15:8>(v4804)
  t388 = extract<63:56>(v4819)
  t389 = extract<55:48>(v4819)
  t390 = extract<47:40>(v4819)
  t391 = extract<39:32>(v4819)
  t392 = extract<31:24>(v4819)
  t393 = extract<23:16>(v4819)
  t394 = extract<15:8>(v4819)
  t395 = extract<63:56>(v5128)
  t396 = extract<55:48>(v5128)
  t397 = extract<47:40>(v5128)
  t398 = extract<39:32>(v5128)
  t399 = extract<31:24>(v5128)
  t400 = extract<23:16>(v5128)
  t401 = extract<15:8>(v5128)
  t402 = extract<63:56>(v5154)
  t403 = extract<55:48>(v5154)
  t404 = extract<47:40>(v5154)
  t405 = extract<39:32>(v5154)
  t406 = extract<31:24>(v5154)
  t407 = extract<23:16>(v5154)
  t408 = extract<15:8>(v5154)
  t409 = extract<63:56>(v5167)
  t410 = extract<55:48>(v5167)
  t411 = extract<47:40>(v5167)
  t412 = extract<39:32>(v5167)
  t413 = extract<31:24>(v5167)
  t414 = extract<23:16>(v5167)
  t415 = extract<15:8>(v5167)
  t416 = extract<63:56>(v5180)
  t417 = extract<55:48>(v5180)
  t418 = extract<47:40>(v5180)
  t419 = extract<39:32>(v5180)
  t420 = extract<31:24>(v5180)
  t421 = extract<23:16>(v5180)
  t422 = extract<15:8>(v5180)
  t423 = extract<63:56>(v4867)
  t424 = extract<55:48>(v4867)
  t425 = extract<47:40>(v4867)
  t426 = extract<39:32>(v4867)
  t427 = extract<31:24>(v4867)
  t428 = extract<23:16>(v4867)
  t429 = extract<15:8>(v4867)
  t430 = (v5347 - v5354)
  t431 = (extract<31:0>(v5366) & extract<31:0>(v5283))
  t432 = extract<63:56>(v5618)
  t433 = extract<55:48>(v5618)
  t434 = extract<47:40>(v5618)
  t435 = extract<39:32>(v5618)
  t436 = extract<31:24>(v5618)
  t437 = extract<23:16>(v5618)
  t438 = extract<15:8>(v5618)
  t439 = extract<63:56>(v5840)
  t440 = extract<55:48>(v5840)
  t441 = extract<47:40>(v5840)
  t442 = extract<39:32>(v5840)
  t443 = extract<31:24>(v5840)
  t444 = extract<23:16>(v5840)
  t445 = extract<15:8>(v5840)
  t446 = extract<63:56>(v5369)
  t447 = extract<55:48>(v5369)
  t448 = extract<47:40>(v5369)
  t449 = extract<39:32>(v5369)
  t450 = extract<31:24>(v5368)
  t451 = extract<23:16>(v5368)
  t452 = extract<15:8>(v5368)
  t453 = extract<63:56>(v5993)
  t454 = extract<55:48>(v5993)
  t455 = extract<47:40>(v5993)
  t456 = extract<39:32>(v5993)
  t457 = extract<31:24>(v5993)
  t458 = extract<23:16>(v5993)
  t459 = extract<15:8>(v5993)
  t460 = extract<63:56>(v6129)
  t461 = extract<55:48>(v6129)
  t462 = extract<47:40>(v6129)
  t463 = extract<39:32>(v6129)
  t464 = extract<31:24>(v6129)
  t465 = extract<23:16>(v6129)
  t466 = extract<15:8>(v6129)
  t467 = extract<63:56>(v6121)
  t468 = extract<55:48>(v6121)
  t469 = extract<47:40>(v6121)
  t470 = extract<39:32>(v6121)
  t471 = extract<31:24>(v6121)
  t472 = extract<23:16>(v6121)
  t473 = extract<15:8>(v6121)
  t474 = extract<63:56>(v6311)
  t475 = extract<55:48>(v6311)
  t476 = extract<47:40>(v6311)
  t477 = extract<39:32>(v6311)
  t478 = extract<31:24>(v6311)
  t479 = extract<23:16>(v6311)
  t480 = extract<15:8>(v6311)
  t481 = extract<63:56>(v6389)
  t482 = extract<55:48>(v6389)
  t483 = extract<47:40>(v6389)
  t484 = extract<39:32>(v6389)
  t485 = extract<31:24>(v6389)
  t486 = extract<23:16>(v6389)
  t487 = extract<15:8>(v6389)
  t488 = extract<31:0>(v6458)
  t489 = (extract<31:0>(v6458) + zext<?>(v6477))
  t490 = (v6483 - (v6467 + zext<?>(v6501)))
  t491 = extract<63:56>(v6562)
  t492 = extract<55:48>(v6562)
  t493 = extract<47:40>(v6562)
  t494 = extract<39:32>(v6562)
  t495 = extract<31:24>(v6562)
  t496 = extract<23:16>(v6562)
  t497 = extract<15:8>(v6562)
  t498 = extract<63:56>(v6595)
  t499 = extract<55:48>(v6595)
  t500 = extract<47:40>(v6595)
  t501 = extract<39:32>(v6595)
  t502 = extract<31:24>(v6595)
  t503 = extract<23:16>(v6595)
  t504 = extract<15:8>(v6595)
  t505 = extract<63:56>(v6741)
  t506 = extract<55:48>(v6741)
  t507 = extract<47:40>(v6741)
  t508 = extract<39:32>(v6741)
  t509 = extract<31:24>(v6741)
  t510 = extract<23:16>(v6741)
  t511 = extract<15:8>(v6741)
  t512 = extract<63:56>(v6894)
  t513 = extract<55:48>(v6894)
  t514 = extract<47:40>(v6894)
  t515 = extract<39:32>(v6894)
  t516 = extract<31:24>(v6894)
  t517 = extract<23:16>(v6894)
  t518 = extract<15:8>(v6894)
  t519 = ((((v4018 == 1) ? 0x1 : 0x0) & ((v3946 == 1) ? 0x1 : 0x0)) & ((v3850 == 1) ? 0x1 : 0x0))
  t520 = zext<?>(v6929)
  t521 = (v6930 | 0x6ad6d697)
  t522 = extract<63:56>(v7195)
  t523 = extract<55:48>(v7195)
  t524 = extract<47:40>(v7195)
  t525 = extract<39:32>(v7195)
  t526 = extract<31:24>(v7195)
  t527 = extract<23:16>(v7195)
  t528 = extract<15:8>(v7195)
  t529 = extract<7:0>(v7708)
  t530 = (0x2 * extract<7:0>(v7708))
  t531 = (0x3 * extract<7:0>(v7708))
  t532 = (0x4 * extract<7:0>(v7708))
  t533 = (0x5 * extract<7:0>(v7708))
  t534 = (0x6 * extract<7:0>(v7708))
  t535 = (0x7 * extract<7:0>(v7708))
  t536 = (0x8 * extract<7:0>(v7708))
  t537 = (0x9 * extract<7:0>(v7708))
  t538 = (0xa * extract<7:0>(v7708))
  t539 = (0xb * extract<7:0>(v7708))
  t540 = (0xc * extract<7:0>(v7708))
  t541 = (0xd * extract<7:0>(v7708))
  t542 = (0xe * extract<7:0>(v7708))
  t543 = (0xf * extract<7:0>(v7708))
  t544 = (0x10 * extract<7:0>(v7708))
  t545 = (0x11 * extract<7:0>(v7708))
  t546 = (0x12 * extract<7:0>(v7708))
  t547 = (0x13 * extract<7:0>(v7708))
  t548 = (0x14 * extract<7:0>(v7708))
  t549 = (0x15 * extract<7:0>(v7708))
  t550 = (0x16 * extract<7:0>(v7708))
  t551 = (0x17 * extract<7:0>(v7708))
  t552 = (0x18 * extract<7:0>(v7708))
  t553 = (0x19 * extract<7:0>(v7708))
  t554 = (0x1a * extract<7:0>(v7708))
  t555 = (0x1b * extract<7:0>(v7708))
  t556 = (0x1c * extract<7:0>(v7708))
  t557 = (0x1d * extract<7:0>(v7708))
  t558 = (0x1e * extract<7:0>(v7708))
  t559 = (0x1f * extract<7:0>(v7708))
  t560 = (0x20 * extract<7:0>(v7708))
  t561 = (0x21 * extract<7:0>(v7708))
  t562 = (0x22 * extract<7:0>(v7708))
  t563 = (0x23 * extract<7:0>(v7708))
  t564 = (0x24 * extract<7:0>(v7708))
  t565 = (0x25 * extract<7:0>(v7708))
  t566 = (0x26 * extract<7:0>(v7708))
  t567 = (0x27 * extract<7:0>(v7708))
  t568 = (0x28 * extract<7:0>(v7708))
  t569 = (0x29 * extract<7:0>(v7708))
  t570 = (0x2a * extract<7:0>(v7708))
  t571 = (0x2b * extract<7:0>(v7708))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400952e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142368f83: mov rbp, rsp
    rbp = v2770;

    // 0x142368f8d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142368f95: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142368f9d: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x142368fa5: mov rdi, r12
    rdi = v2673;

    // 0x142368fdd: mov r10, rdx
    r10 = v2856;

    // 0x142368ff6: mov rdx, rsi
    rdx = v2802;

    // 0x142369009: imul rsi, r10
    rsi = v2915;

    // 0x142369023: mov rsi, rax
    rsi = v2796;

    // 0x142369053: mov r11, r8
    r11 = v2794;

    // 0x142369056: xor r11, r9
    r11 = v3016;

    // 0x14236905d: mov rcx, r11
    rcx = v3027;

    // 0x142369064: mov r10, r11
    r10 = v3027;

    // 0x14236907b: mov rbx, r8
    rbx = v2794;

    // 0x14236907e: mov rdx, r8
    rdx = v2794;

    // 0x142369081: xor rbx, r11
    rbx = v3063;

    // 0x142369088: mov rcx, rbx
    rcx = v3076;

    // 0x14236908f: mov rax, rbx
    rax = v3076;

    // 0x1423690cd: mov r11, rdx
    r11 = v3067;

    // 0x1423690d4: xor r11, r10
    r11 = v3167;

    // 0x1423690db: mov rcx, r11
    rcx = v3189;

    // 0x1423690e2: mov rbx, r11
    rbx = v3189;

    // 0x14236911c: mov rbx, rdx
    rbx = v3067;

    // 0x14236911f: xor rbx, r11
    rbx = v3276;

    // 0x142369126: mov rcx, rbx
    rcx = v3287;

    // 0x14236912d: mov r14, rbx
    r14 = v3287;

    // 0x142369163: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142369175: mov r15, rax
    r15 = v3374;

    // 0x142369178: xor r15, r14
    r15 = t1;

    // 0x14236917b: imul r15, r14
    r15 = t2;

    // 0x14236917f: mov rcx, r15
    rcx = v3387;

    // 0x142369182: shr rcx, 0x3c
    rcx = t3;

    // 0x142369186: mov rbx, r15
    rbx = v3387;

    // 0x142369189: shr rbx, 0x20
    rbx = t4;

    // 0x14236918d: shr rbx, cl
    rbx = t5;

    // 0x142369190: xor rbx, r15
    rbx = t6;

    // 0x14236919d: mov r13, rax
    r13 = v3374;

    // 0x1423691a0: xor r13, r15
    r13 = t7;

    // 0x1423691a3: imul r13, r15
    r13 = t8;

    // 0x1423691a7: mov rcx, r13
    rcx = v3434;

    // 0x1423691aa: shr rcx, 0x3c
    rcx = t9;

    // 0x1423691ae: mov rdx, r13
    rdx = v3434;

    // 0x1423691b1: shr rdx, 0x20
    rdx = t10;

    // 0x1423691b5: shr rdx, cl
    rdx = t11;

    // 0x1423691b8: imul rbx, r14
    rbx = t12;

    // 0x1423691bc: xor rdx, r13
    rdx = t13;

    // 0x1423691bf: imul rdx, r15
    rdx = t14;

    // 0x1423691c3: xor rbx, rdx
    rbx = t15;

    // 0x1423691d0: mov r15, rax
    r15 = v3374;

    // 0x1423691da: xor r15, r14
    r15 = t16;

    // 0x1423691dd: imul r15, r14
    r15 = t17;

    // 0x1423691e1: mov rcx, r15
    rcx = v3507;

    // 0x1423691e4: shr rcx, 0x3c
    rcx = t18;

    // 0x1423691e8: mov r13, r15
    r13 = v3507;

    // 0x1423691eb: shr r13, 0x20
    r13 = t19;

    // 0x1423691ef: shr r13, cl
    r13 = t20;

    // 0x1423691fc: xor rcx, rbx
    rcx = t21;

    // 0x1423691ff: xor r13, r15
    r13 = t22;

    // 0x142369202: imul r13, r14
    r13 = t23;

    // 0x14236920d: xor r13, rdx
    r13 = t24;

    // 0x14236921a: xor r14, r13
    r14 = t25;

    // 0x14236921d: mov rbx, rsi
    rbx = v2963;

    // 0x142369227: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2973;

    // 0x14236922e: or r14, rcx
    r14 = t26;

    // 0x142369231: sete r15b
    r15 = t27;

    // 0x14236923f: xor rax, r14
    rax = t28;

    // 0x142369242: imul rax, r14
    rax = t29;

    // 0x142369246: mov rcx, rax
    rcx = v3625;

    // 0x142369249: shr rcx, 0x3c
    rcx = t30;

    // 0x14236924d: mov r13, rax
    r13 = v3625;

    // 0x142369250: shr r13, 0x20
    r13 = t31;

    // 0x142369254: shr r13, cl
    r13 = t32;

    // 0x142369257: xor r13, rax
    r13 = t33;

    // 0x14236925a: imul r13, r14
    r13 = t34;

    // 0x14236925e: and r15b, sil
    r15 = t35;

    // 0x142369261: xor r13, rdx
    r13 = t36;

    // 0x142369274: sete r8b
    r8 = t37;

    // 0x142369278: mov rdx, qword ptr [rdi + 0x50]
    rdx = v2054;

    // 0x142369286: mov r14, rdx
    r14 = v3698;

    // 0x142369289: xor r14, rax
    r14 = t38;

    // 0x14236928c: imul r14, rax
    r14 = t39;

    // 0x142369290: mov rcx, r14
    rcx = v3711;

    // 0x142369293: shr rcx, 0x3c
    rcx = t40;

    // 0x142369297: mov rsi, r14
    rsi = v3711;

    // 0x14236929a: shr rsi, 0x20
    rsi = t41;

    // 0x14236929e: shr rsi, cl
    rsi = t42;

    // 0x1423692ac: xor rsi, r14
    rsi = t43;

    // 0x1423692af: imul rsi, rax
    rsi = t44;

    // 0x1423692bd: mov r14, rdx
    r14 = v3698;

    // 0x1423692c0: xor r14, rax
    r14 = t45;

    // 0x1423692c3: imul r14, rax
    r14 = t46;

    // 0x1423692c7: mov rcx, r14
    rcx = v3782;

    // 0x1423692ca: shr rcx, 0x3c
    rcx = t47;

    // 0x1423692ce: mov r13, r14
    r13 = v3782;

    // 0x1423692d1: shr r13, 0x20
    r13 = t48;

    // 0x1423692d5: shr r13, cl
    r13 = t49;

    // 0x1423692d8: xor r13, r14
    r13 = t50;

    // 0x1423692db: imul r13, rax
    r13 = t51;

    // 0x1423692df: mov r10, qword ptr [rbp - 0x90]
    r10 = v3003;

    // 0x1423692ec: xor r13, rsi
    r13 = t52;

    // 0x1423692ef: mov rbx, rsi
    rbx = v3767;

    // 0x1423692ff: sete dil
    rdi = t53;

    // 0x142369311: mov r14, rdx
    r14 = v3698;

    // 0x142369318: xor r14, rax
    r14 = t54;

    // 0x14236931b: imul r14, rax
    r14 = t55;

    // 0x14236931f: mov rcx, r14
    rcx = v3880;

    // 0x142369322: shr rcx, 0x3c
    rcx = t56;

    // 0x142369326: mov r13, r14
    r13 = v3880;

    // 0x142369329: shr r13, 0x20
    r13 = t57;

    // 0x14236932d: shr r13, cl
    r13 = t58;

    // 0x142369330: xor r13, r14
    r13 = t59;

    // 0x142369333: imul r13, rax
    r13 = t60;

    // 0x142369337: xor r13, rsi
    r13 = t61;

    // 0x14236934e: sete sil
    rsi = t62;

    // 0x142369360: xor rdx, rax
    rdx = t63;

    // 0x142369363: imul rdx, rax
    rdx = t64;

    // 0x142369367: mov rcx, rdx
    rcx = v3963;

    // 0x14236936a: shr rcx, 0x3c
    rcx = t65;

    // 0x14236936e: mov r13, rdx
    r13 = v3963;

    // 0x142369371: shr r13, 0x20
    r13 = t66;

    // 0x142369375: shr r13, cl
    r13 = t67;

    // 0x142369378: xor r13, rdx
    r13 = t68;

    // 0x14236937b: imul r13, rax
    r13 = t69;

    // 0x14236937f: xor r13, rbx
    r13 = t70;

    // 0x14236938f: sete cl
    rcx = t71;

    // 0x142369395: or r9, qword ptr [rbp - 0x48]
    r9 = v3274;

    // 0x14236939c: or r11, qword ptr [rbp - 0x20]
    r11 = v4033;

    // 0x1423693a0: and sil, dil
    rsi = t72;

    // 0x1423693a3: and sil, cl
    rsi = t73;

    // 0x1423693a6: movzx eax, sil
    rax = t74;

    // 0x1423693bf: or r8, rcx
    r8 = v4083;

    // 0x1423693ce: or r11, rcx
    r11 = v4040;

    // 0x1423693d1: or r11, r8
    r11 = v4127;

    // 0x1423693d4: or r11, rax
    r11 = v4134;

    // 0x1423693e1: imul rax, r11
    rax = v4148;

    // 0x1423693f2: mov r14, rcx
    r14 = v4156;

    // 0x1423693ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v2963;

    // 0x142369406: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14236940d: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14236941f: mov rax, rcx
    rax = v4183;

    // 0x142369422: mov rdi, rcx
    rdi = v4183;

    // 0x142369435: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2856;

    // 0x142369439: imul rcx, rsi
    rcx = v4205;

    // 0x142369464: imul rax, rsi
    rax = v4265;

    // 0x14236949f: imul rdi, rsi
    rdi = v4332;

    // 0x1423694a6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2884;

    // 0x1423694cf: sub rcx, rax
    rcx = v4385;

    // 0x1423694e3: add rdi, rax
    rdi = v4411;

    // 0x1423694ea: mov r13, r10
    r13 = v3822;

    // 0x1423694ed: mov r10, qword ptr [rbp - 0x70]
    r10 = v3067;

    // 0x1423694f1: mov rsi, r10
    rsi = v4433;

    // 0x142369502: mov rax, rsi
    rax = v4437;

    // 0x142369508: mov rcx, rax
    rcx = v4448;

    // 0x14236950b: add rdi, r8
    rdi = v4419;

    // 0x142369520: mov rdx, r10
    rdx = v4433;

    // 0x142369559: add rax, rcx
    rax = v4453;

    // 0x14236955e: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142369566: mov rbx, rax
    rbx = v4542;

    // 0x14236956c: add rbx, rbx
    rbx = v4562;

    // 0x14236956f: lea rcx, [rax + r8]
    rcx = v4558;

    // 0x142369573: mov r10, rcx
    r10 = v4577;

    // 0x142369576: sub rcx, rbx
    rcx = v4577;

    // 0x14236957c: mov rbx, rax
    rbx = v4542;

    // 0x142369585: mov rdx, r8
    rdx = v4558;

    // 0x142369588: shr r8, 0x25
    r8 = t75;

    // 0x14236958c: mov r14, rax
    r14 = v4542;

    // 0x1423695a3: and r10, r8
    r10 = t76;

    // 0x1423695a6: shr rdx, 0x26
    rdx = t77;

    // 0x1423695ad: adc ebx, edx
    rbx = t78;

    // 0x1423695af: and rcx, r8
    rcx = t79;

    // 0x1423695b5: sbb ebx, eax
    rbx = t78;

    // 0x1423695b7: shl rbx, 0x26
    rbx = t80;

    // 0x1423695bb: or rbx, rcx
    rbx = t81;

    // 0x1423695c9: mov rcx, rbx
    rcx = v4707;

    // 0x1423695cc: sub rcx, rax
    rcx = t82;

    // 0x1423695d9: add r8, rcx
    r8 = t83;

    // 0x1423695ec: imul r8, qword ptr [rbp - 0x10]
    r8 = v4739;

    // 0x1423695f1: sub rcx, r8
    rcx = t84;

    // 0x1423695fe: add rdx, rcx
    rdx = t85;

    // 0x142369601: add r8, rax
    r8 = t86;

    // 0x14236960e: add r15, r8
    r15 = t87;

    // 0x142369611: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142369627: imul r10, rax
    r10 = t88;

    // 0x142369635: mov r8, r10
    r8 = v4819;

    // 0x142369638: xor r8, rsi
    r8 = t89;

    // 0x14236963b: imul r8, rsi
    r8 = t90;

    // 0x14236963f: mov rcx, r8
    rcx = v4834;

    // 0x142369642: shr rcx, 0x3c
    rcx = t91;

    // 0x142369646: mov rax, r8
    rax = v4834;

    // 0x142369649: shr rax, 0x20
    rax = t92;

    // 0x14236964d: shr rax, cl
    rax = t93;

    // 0x142369654: add r15, rdx
    r15 = v4796;

    // 0x142369657: xor rax, r8
    rax = t94;

    // 0x14236965a: imul rax, rsi
    rax = t95;

    // 0x142369668: mov rsi, r10
    rsi = v4819;

    // 0x14236966b: xor rsi, rdx
    rsi = t96;

    // 0x14236966e: imul rsi, rdx
    rsi = t97;

    // 0x142369672: mov rcx, rsi
    rcx = v4897;

    // 0x142369675: shr rcx, 0x3c
    rcx = t98;

    // 0x142369679: mov r13, rsi
    r13 = v4897;

    // 0x14236967c: shr r13, 0x20
    r13 = t99;

    // 0x142369680: shr r13, cl
    r13 = t100;

    // 0x142369683: xor r13, rsi
    r13 = t101;

    // 0x142369686: imul r13, rdx
    r13 = t102;

    // 0x14236968a: xor rax, r13
    rax = t103;

    // 0x142369697: mov r14, r10
    r14 = v4819;

    // 0x14236969a: xor r14, r8
    r14 = t104;

    // 0x14236969d: imul r14, r8
    r14 = t105;

    // 0x1423696a1: mov rcx, r14
    rcx = v4955;

    // 0x1423696a4: shr rcx, 0x3c
    rcx = t106;

    // 0x1423696a8: mov rsi, r14
    rsi = v4955;

    // 0x1423696ab: shr rsi, 0x20
    rsi = t107;

    // 0x1423696af: shr rsi, cl
    rsi = t108;

    // 0x1423696bc: add rdx, rax
    rdx = t109;

    // 0x1423696bf: xor rsi, r14
    rsi = t110;

    // 0x1423696c2: imul rsi, r8
    rsi = t111;

    // 0x1423696c6: xor rsi, r13
    rsi = t112;

    // 0x1423696d3: mov r8, r10
    r8 = v4819;

    // 0x1423696dd: xor r8, rax
    r8 = t113;

    // 0x1423696e0: imul r8, rax
    r8 = t114;

    // 0x1423696e4: mov rcx, r8
    rcx = v5034;

    // 0x1423696e7: shr rcx, 0x3c
    rcx = t115;

    // 0x1423696eb: mov r14, r8
    r14 = v5034;

    // 0x1423696ee: shr r14, 0x20
    r14 = t116;

    // 0x1423696f2: shr r14, cl
    r14 = t117;

    // 0x1423696ff: xor rcx, rsi
    rcx = t118;

    // 0x142369702: xor r14, r8
    r14 = t119;

    // 0x142369705: imul r14, rax
    r14 = t120;

    // 0x142369709: xor r14, r13
    r14 = t121;

    // 0x142369716: xor rsi, r14
    rsi = t122;

    // 0x14236971b: or rsi, rcx
    rsi = t123;

    // 0x14236971e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142369726: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14236972b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142369743: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142369752: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142369761: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423697b6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2935;

    // 0x1423697cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4227;

    // 0x1423697ec: sete al
    rax = t124;

    // 0x1423697f9: xor r10, r9
    r10 = t125;

    // 0x1423697fc: imul r10, r9
    r10 = t126;

    // 0x142369800: mov rcx, r10
    rcx = v5294;

    // 0x142369803: shr rcx, 0x3c
    rcx = t127;

    // 0x142369807: mov r11, r10
    r11 = v5294;

    // 0x14236980a: shr r11, 0x20
    r11 = t128;

    // 0x14236980e: shr r11, cl
    r11 = t129;

    // 0x14236981f: xor r11, r10
    r11 = t130;

    // 0x142369822: imul r11, r9
    r11 = t131;

    // 0x142369826: xor r11, r13
    r11 = t132;

    // 0x14236983c: sete r14b
    r14 = t133;

    // 0x142369840: and r14d, eax
    r14 = t134;

    // 0x142369843: mov rax, qword ptr [rbp - 0x50]
    rax = v3256;

    // 0x14236984b: imul rdx, r14
    rdx = t135;

    // 0x14236984f: mov r15, qword ptr [rbp - 0x68]
    r15 = v2963;

    // 0x142369856: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2856;

    // 0x14236986a: sub r9, rdx
    r9 = t136;

    // 0x14236986d: imul r9, rcx
    r9 = v5415;

    // 0x142369882: mov rsi, rax
    rsi = v5438;

    // 0x142369893: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3067;

    // 0x142369897: xor rdi, rax
    rdi = v5458;

    // 0x14236989e: mov rcx, rdi
    rcx = v5469;

    // 0x1423698a5: mov r10, rdi
    r10 = v5469;

    // 0x1423698be: add r9, rdx
    r9 = t137;

    // 0x1423698c1: mov rax, r10
    rax = v5509;

    // 0x1423698c4: sub rax, r9
    rax = t138;

    // 0x1423698d1: add rdi, rax
    rdi = t139;

    // 0x1423698de: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3374;

    // 0x1423698e5: xor rdx, rax
    rdx = t140;

    // 0x1423698e8: imul rdx, rax
    rdx = t141;

    // 0x1423698ec: mov rcx, rdx
    rcx = v5566;

    // 0x1423698ef: shr rcx, 0x3c
    rcx = t142;

    // 0x1423698f3: mov r10, rdx
    r10 = v5566;

    // 0x1423698f6: shr r10, 0x20
    r10 = t143;

    // 0x1423698fa: shr r10, cl
    r10 = t144;

    // 0x142369901: add rdi, r9
    rdi = v5527;

    // 0x142369904: xor r10, rdx
    r10 = t145;

    // 0x142369907: imul r10, rax
    r10 = t146;

    // 0x14236990b: xor r10, qword ptr [rbp - 0x108]
    r10 = t147;

    // 0x142369920: sub rax, rdi
    rax = t148;

    // 0x14236992b: mov rdx, r10
    rdx = v5618;

    // 0x14236992e: sub rdx, rdi
    rdx = t149;

    // 0x142369931: sub rdx, rax
    rdx = v5652;

    // 0x14236993e: mov r11, qword ptr [rbp - 0x78]
    r11 = v3698;

    // 0x142369942: xor r11, r10
    r11 = t150;

    // 0x142369945: imul r11, r10
    r11 = t151;

    // 0x142369949: mov rcx, r11
    rcx = v5679;

    // 0x14236994c: shr rcx, 0x3c
    rcx = t152;

    // 0x142369950: mov r13, r11
    r13 = v5679;

    // 0x142369953: shr r13, 0x20
    r13 = t153;

    // 0x142369957: shr r13, cl
    r13 = t154;

    // 0x142369964: add rcx, rdx
    rcx = t155;

    // 0x142369967: xor r13, r11
    r13 = t156;

    // 0x14236996a: imul r13, r10
    r13 = t157;

    // 0x14236996e: xor r13, qword ptr [rbp - 0xe8]
    r13 = t158;

    // 0x14236997e: add rsi, rdi
    rsi = v5599;

    // 0x142369981: mov rdx, r13
    rdx = v5729;

    // 0x142369984: sub rdx, rdi
    rdx = t159;

    // 0x142369987: sub rdx, rax
    rdx = v5752;

    // 0x14236998a: sub rdx, rcx
    rdx = v5760;

    // 0x142369997: sub rax, rsi
    rax = t160;

    // 0x14236999f: sub rdx, rax
    rdx = v5768;

    // 0x1423699ac: add rcx, rdx
    rcx = t161;

    // 0x1423699af: add rsi, qword ptr [rbp - 0x40]
    rsi = t162;

    // 0x1423699b3: add rsi, rax
    rsi = v5808;

    // 0x1423699b6: mov r9, qword ptr [rbp - 0x88]
    r9 = v4065;

    // 0x1423699cb: add rsi, rax
    rsi = t163;

    // 0x1423699ce: add rsi, rcx
    rsi = v5832;

    // 0x1423699de: mov rdx, rbx
    rdx = v5266;

    // 0x1423699ee: imul rax, r8
    rax = t164;

    // 0x1423699f2: sub rax, rdx
    rax = v5887;

    // 0x1423699f5: imul rax, r14
    rax = t165;

    // 0x1423699fd: add rax, rdx
    rax = v5899;

    // 0x142369a0d: sub rcx, rax
    rcx = t166;

    // 0x142369a1a: add rdx, rcx
    rdx = t167;

    // 0x142369a37: mov r15, qword ptr [rbp - 0x10]
    r15 = v5438;

    // 0x142369a3b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5395;

    // 0x142369a3f: or r15, rsi
    r15 = v5970;

    // 0x142369a42: imul rdx, r15
    rdx = v5941;

    // 0x142369a46: sub r8, rax
    r8 = t168;

    // 0x142369a49: mov rcx, rdi
    rcx = v5960;

    // 0x142369a4c: xor rcx, qword ptr [rbp - 0x38]
    rcx = t169;

    // 0x142369a50: mov r10, rcx
    r10 = v5993;

    // 0x142369a57: sub r10, rax
    r10 = t170;

    // 0x142369a64: imul r11, rcx
    r11 = t171;

    // 0x142369a68: sub r11, rax
    r11 = t172;

    // 0x142369a6b: add rax, rdx
    rax = t173;

    // 0x142369a6e: sub r8, rdx
    r8 = t174;

    // 0x142369a71: sub r10, rdx
    r10 = t175;

    // 0x142369a74: sub r11, rdx
    r11 = t176;

    // 0x142369a7c: add rax, r8
    rax = v6035;

    // 0x142369a7f: sub r10, r8
    r10 = v6051;

    // 0x142369a82: sub r11, r8
    r11 = v6059;

    // 0x142369a85: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4114;

    // 0x142369a8d: add rax, r10
    rax = v6071;

    // 0x142369a90: sub r11, r10
    r11 = v6087;

    // 0x142369a97: add r11, rax
    r11 = v6101;

    // 0x142369a9a: mov rax, qword ptr [rbp - 0x30]
    rax = v5840;

    // 0x142369ab1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5128;

    // 0x142369ab8: imul rdx, r10
    rdx = t177;

    // 0x142369abc: mov rax, qword ptr [rbp - 0xb0]
    rax = v5180;

    // 0x142369ac3: sub rdx, rax
    rdx = t178;

    // 0x142369ac6: imul rdx, r14
    rdx = t179;

    // 0x142369aca: add rdx, rax
    rdx = t180;

    // 0x142369ad7: imul rax, r10
    rax = t181;

    // 0x142369ae5: imul r8, r10
    r8 = t182;

    // 0x142369ae9: sub r10, rdx
    r10 = t183;

    // 0x142369aec: imul rsi, r10
    rsi = v6195;

    // 0x142369af0: sub rax, rdx
    rax = t184;

    // 0x142369af3: sub rax, rsi
    rax = t185;

    // 0x142369afb: sub r8, rdx
    r8 = t186;

    // 0x142369afe: sub r8, rsi
    r8 = t187;

    // 0x142369b01: lea r11, [rsi + rax]
    r11 = v6203;

    // 0x142369b05: sub r8, rax
    r8 = v6235;

    // 0x142369b08: sub r10, r11
    r10 = t188;

    // 0x142369b0b: add rdx, r11
    rdx = t189;

    // 0x142369b0e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4083;

    // 0x142369b15: or rsi, rcx
    rsi = v6095;

    // 0x142369b18: or rsi, qword ptr [rbp - 0x80]
    rsi = v3742;

    // 0x142369b20: sub r8, r10
    r8 = v6245;

    // 0x142369b23: add rdx, r10
    rdx = v6261;

    // 0x142369b26: mov r14, r9
    r14 = v5824;

    // 0x142369b2d: add rdx, r8
    rdx = v6297;

    // 0x142369b43: mov r9, qword ptr [rbp - 0x78]
    r9 = v3698;

    // 0x142369b47: imul rdx, r9
    rdx = t190;

    // 0x142369b4b: or rsi, r15
    rsi = v5972;

    // 0x142369b4e: mov r8, rsi
    r8 = v6340;

    // 0x142369b51: imul r8, r9
    r8 = v6334;

    // 0x142369b5f: imul r10, r8
    r10 = t191;

    // 0x142369b63: add r10, rdx
    r10 = t192;

    // 0x142369b66: imul r8, rax
    r8 = t193;

    // 0x142369b74: imul rax, r9
    rax = t194;

    // 0x142369b78: add r8, rax
    r8 = t195;

    // 0x142369b7f: add r8, r10
    r8 = v6359;

    // 0x142369b87: mov rax, rbx
    rax = v5266;

    // 0x142369b8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5154;

    // 0x142369b91: or rax, rcx
    rax = v6410;

    // 0x142369b94: lea rdx, [rbx + rcx]
    rdx = v6410;

    // 0x142369b98: mov r8, rdx
    r8 = v6419;

    // 0x142369ba8: mov r10, rbx
    r10 = v5266;

    // 0x142369bae: and r8, r9
    r8 = t196;

    // 0x142369bb5: mov r11, rcx
    r11 = v6410;

    // 0x142369bb8: shr r11, 0x28
    r11 = t197;

    // 0x142369bbe: or eax, r11d
    rax = t198;

    // 0x142369bc4: adc ebx, r11d
    rbx = t199;

    // 0x142369bcd: sbb ebx, eax
    rbx = t200;

    // 0x142369bcf: shl rbx, 0x28
    rbx = t201;

    // 0x142369bd3: or rbx, rdx
    rbx = v6516;

    // 0x142369bd6: mov r8, qword ptr [rbp - 0x28]
    r8 = v5369;

    // 0x142369bda: mov rax, r8
    rax = v6530;

    // 0x142369bdd: mov r9, r14
    r9 = v6305;

    // 0x142369be0: or rax, r14
    rax = v6532;

    // 0x142369be3: or rax, rsi
    rax = t202;

    // 0x142369be6: sub rcx, rbx
    rcx = t203;

    // 0x142369be9: imul rcx, rax
    rcx = t204;

    // 0x142369bed: add rcx, rbx
    rcx = t205;

    // 0x142369bf8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5167;

    // 0x142369bff: sub rcx, rbx
    rcx = t206;

    // 0x142369c02: imul rcx, rax
    rcx = t207;

    // 0x142369c06: add rcx, rbx
    rcx = t208;

    // 0x142369c1b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4707;

    // 0x142369c22: imul rax, rcx
    rax = t209;

    // 0x142369c26: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3067;

    // 0x142369c2a: sub rcx, rdx
    rcx = v6616;

    // 0x142369c2d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6624;

    // 0x142369c32: sub rdi, rdx
    rdi = v5960;

    // 0x142369c35: add rdx, rcx
    rdx = v6632;

    // 0x142369c38: sub rax, rdx
    rax = t210;

    // 0x142369c40: add rdx, rax
    rdx = v6644;

    // 0x142369c43: sub rdi, rcx
    rdi = t211;

    // 0x142369c46: add rcx, rax
    rcx = v6632;

    // 0x142369c49: sub rdi, rax
    rdi = v6672;

    // 0x142369c4c: neg rcx
    rcx = t212;

    // 0x142369c4f: mov r14, qword ptr [rbp - 0x48]
    r14 = v4096;

    // 0x142369c57: add rdx, rcx
    rdx = v6664;

    // 0x142369c5a: sub rdi, rcx
    rdi = v6688;

    // 0x142369c5d: mov r11, r9
    r11 = v6534;

    // 0x142369c60: mov r10, qword ptr [rbp - 0x20]
    r10 = v4114;

    // 0x142369c64: or r11, r10
    r11 = v6728;

    // 0x142369c6b: add rdi, rdx
    rdi = v6710;

    // 0x142369c76: mov rax, qword ptr [rbp - 0x130]
    rax = v4518;

    // 0x142369c85: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4819;

    // 0x142369c8c: mov rax, qword ptr [rbp - 0xd8]
    rax = v5249;

    // 0x142369c93: sub rcx, rax
    rcx = v6773;

    // 0x142369c96: imul rcx, r8
    rcx = t213;

    // 0x142369c9a: add rcx, rax
    rcx = v6785;

    // 0x142369c9d: or r15, r14
    r15 = v5972;

    // 0x142369ca0: mov rax, qword ptr [rbp - 0x38]
    rax = v4804;

    // 0x142369ca4: sub rax, rcx
    rax = t214;

    // 0x142369ca7: mov rdx, rcx
    rdx = v6789;

    // 0x142369caa: imul rax, r15
    rax = v6806;

    // 0x142369cae: mov rsi, rax
    rsi = v6816;

    // 0x142369cbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5993;

    // 0x142369cbf: imul rax, rcx
    rax = t215;

    // 0x142369cc3: sub rcx, rdx
    rcx = t216;

    // 0x142369cc6: sub rax, rdx
    rax = t217;

    // 0x142369cc9: add rdx, rsi
    rdx = t218;

    // 0x142369ccc: sub rcx, rsi
    rcx = t219;

    // 0x142369ccf: sub rax, rsi
    rax = t220;

    // 0x142369cd6: add rdx, rcx
    rdx = v6846;

    // 0x142369cd9: sub rax, rcx
    rax = v6862;

    // 0x142369ce0: add rax, rdx
    rax = v6874;

    // 0x142369ceb: mov al, byte ptr [rbp - 1]
    rax = t221;

    // 0x142369cee: and al, byte ptr [rbp - 2]
    rax = t222;

    // 0x142369cf1: and al, byte ptr [rbp - 3]
    rax = t223;

    // 0x142369cf4: movzx ecx, al
    rcx = t224;

    // 0x142369cf7: mov r9, qword ptr [rbp - 0x68]
    r9 = v2963;

    // 0x142369cfb: or ecx, r9d
    rcx = t225;

    // 0x142369d04: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5193;

    // 0x142369d0b: mov rax, r15
    rax = v6950;

    // 0x142369d2d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5206;

    // 0x142369d3c: add rdi, rdx
    rdi = v6967;

    // 0x142369d3f: add rdi, rsi
    rdi = v6960;

    // 0x142369d42: add rax, r15
    rax = v6950;

    // 0x142369d58: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3374;

    // 0x142369d5f: mov rax, qword ptr [rbp - 0xf8]
    rax = v5270;

    // 0x142369d66: sub rsi, rax
    rsi = v7035;

    // 0x142369d69: imul r8, rsi
    r8 = t226;

    // 0x142369d6d: add rax, r8
    rax = v7047;

    // 0x142369d70: mov rbx, rax
    rbx = v7051;

    // 0x142369d7d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3698;

    // 0x142369d81: imul rax, rdi
    rax = t227;

    // 0x142369d85: sub rdi, rbx
    rdi = t228;

    // 0x142369d88: mov r15, qword ptr [rbp - 0x18]
    r15 = v5395;

    // 0x142369d8c: imul rdi, r15
    rdi = v7069;

    // 0x142369d90: add r8, rdi
    r8 = t229;

    // 0x142369d93: sub rsi, r8
    rsi = t230;

    // 0x142369d96: sub rax, rbx
    rax = t231;

    // 0x142369d99: sub rax, rdi
    rax = t232;

    // 0x142369d9c: mov r10, qword ptr [rbp - 0x10]
    r10 = v5438;

    // 0x142369da4: sub rsi, rax
    rsi = v7091;

    // 0x142369dab: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5141;

    // 0x142369db2: sub rdx, rbx
    rdx = t233;

    // 0x142369db5: sub rdx, rdi
    rdx = t234;

    // 0x142369db8: sub rdx, rax
    rdx = v7143;

    // 0x142369dbb: sub rdx, rsi
    rdx = v7151;

    // 0x142369dc2: add rdi, rbx
    rdi = t235;

    // 0x142369dc5: add rdi, rax
    rdi = v7171;

    // 0x142369dc8: add rdi, rsi
    rdi = v7179;

    // 0x142369dcb: add rdi, rdx
    rdi = v7187;

    // 0x142369dce: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5219;

    // 0x142369dd5: mov rax, rbx
    rax = v7203;

    // 0x142369df7: mov r11, qword ptr [rbp - 0x120]
    r11 = v5232;

    // 0x142369e06: add r8, rdx
    r8 = v7220;

    // 0x142369e09: add r8, rsi
    r8 = v7213;

    // 0x142369e0c: add rax, rbx
    rax = v7203;

    // 0x142369e37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5113;

    // 0x142369e3b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5509;

    // 0x142369e53: sub r13, rdi
    r13 = t236;

    // 0x142369e5a: sub r13, rdx
    r13 = v7332;

    // 0x142369e67: add rax, r13
    rax = t237;

    // 0x142369e6a: add rdx, rcx
    rdx = v7312;

    // 0x142369e7a: mov r11, qword ptr [rbp - 0x88]
    r11 = v4065;

    // 0x142369e85: add rcx, rax
    rcx = v7372;

    // 0x142369e9a: add rax, qword ptr [rbp - 0x58]
    rax = t238;

    // 0x142369ea3: mov r9, qword ptr [rbp - 0x138]
    r9 = v4179;

    // 0x142369eaa: mov rdx, rsi
    rdx = v7308;

    // 0x142369ebd: add rcx, rax
    rcx = v7433;

    // 0x142369ed2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5369;

    // 0x142369ed6: imul rax, rcx
    rax = t239;

    // 0x142369ee4: imul rdx, rcx
    rdx = t240;

    // 0x142369ef2: add rcx, rdx
    rcx = t241;

    // 0x142369ef5: imul rcx, r15
    rcx = v7476;

    // 0x142369ef9: sub rdx, rcx
    rdx = t242;

    // 0x142369f06: add rsi, rdx
    rsi = t243;

    // 0x142369f0d: sub rdx, rsi
    rdx = v7488;

    // 0x142369f1a: add rdi, rdx
    rdi = t244;

    // 0x142369f21: sub rdx, rdi
    rdx = v7510;

    // 0x142369f2e: add r8, rdx
    r8 = t245;

    // 0x142369f36: sub rdx, r8
    rdx = v7532;

    // 0x142369f43: add rdx, r10
    rdx = t246;

    // 0x142369f46: add rdx, 0x94e6e
    rdx = t247;

    // 0x142369f51: add rax, r9
    rax = t248;

    // 0x142369f54: add rax, rcx
    rax = t249;

    // 0x142369f57: add rax, rsi
    rax = v7592;

    // 0x142369f5a: add rax, rdi
    rax = v7600;

    // 0x142369f5d: add rax, r8
    rax = v7608;

    // 0x142369f60: add rax, rdx
    rax = v7616;

    // 0x142369f6d: add rcx, rax
    rcx = t250;

    // 0x142369f70: add rcx, qword ptr [rbp - 0x30]
    rcx = t251;

    // 0x142369f7b: pop rbp
    rbp = v2057;

    // 0x1403f19ea: mov rsp, r12
    rsp = v4177;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6121;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6311;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6389;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6562;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6595;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6741;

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
    r10 = v6760;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6894;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7195;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f19fa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x140400cda: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400952f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140095304: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142368f82: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142368fc1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x67ee913d3570a4d;

    // 0x142368fc7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2826;

    // 0x142368fd7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x67ee913d3570a4e;

    // 0x142368fe0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x142368feb: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x142368ff2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2884;

    // 0x142369013: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2935;

    // 0x142369026: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xff3aa14d746cbc96;

    // 0x14236902c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2973;

    // 0x14236903c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd9117cfbca22071e;

    // 0x142369042: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3003;

    // 0x1423690b7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3136;

    // 0x1423690bf: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3154;

    // 0x1423690d0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3067;

    // 0x1423690f6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3116;

    // 0x14236910a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3256;

    // 0x142369151: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x2f;
    *(uint8_t*)0x7fff001fed0e = 0xf8;
    *(uint8_t*)0x7fff001fed0d = 0xe7;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0xd9;
    *(uint8_t*)0x7fff001fed09 = 0xca;
    *(uint64_t*)0x7fff001fed08 = v3343;

    // 0x14236915c: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1423691d3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t336;
    *(uint8_t*)0x7fff001fed96 = t337;
    *(uint8_t*)0x7fff001fed95 = t338;
    *(uint8_t*)0x7fff001fed94 = t339;
    *(uint8_t*)0x7fff001fed93 = t340;
    *(uint8_t*)0x7fff001fed92 = t341;
    *(uint8_t*)0x7fff001fed91 = t342;
    *(uint64_t*)0x7fff001fed90 = v3374;

    // 0x142369206: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t343;
    *(uint8_t*)0x7fff001fed2e = t344;
    *(uint8_t*)0x7fff001fed2d = t345;
    *(uint8_t*)0x7fff001fed2c = t346;
    *(uint8_t*)0x7fff001fed2b = t347;
    *(uint8_t*)0x7fff001fed2a = t348;
    *(uint8_t*)0x7fff001fed29 = t349;
    *(uint64_t*)0x7fff001fed28 = v3474;

    // 0x142369220: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xa9;
    *(uint8_t*)0x7fff001fedce = 0x49;
    *(uint8_t*)0x7fff001fedcd = 0x71;
    *(uint8_t*)0x7fff001fedcc = 0xb2;
    *(uint8_t*)0x7fff001fedcb = 0x6a;
    *(uint8_t*)0x7fff001fedca = 0xd6;
    *(uint8_t*)0x7fff001fedc9 = 0xd6;
    *(uint64_t*)0x7fff001fedc8 = v2963;

    // 0x142369271: cmp r13, rax
    *(bytes<0>*)<sym> = t350;

    // 0x1423692a8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3742;

    // 0x1423692fc: cmp r13, rax
    *(bytes<0>*)<sym> = t351;

    // 0x142369303: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t352;
    *(uint8_t*)0x7fff001fee2d = t352;

    // 0x142369314: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t353;
    *(uint8_t*)0x7fff001fedbe = t354;
    *(uint8_t*)0x7fff001fedbd = t355;
    *(uint8_t*)0x7fff001fedbc = t356;
    *(uint8_t*)0x7fff001fedbb = t357;
    *(uint8_t*)0x7fff001fedba = t358;
    *(uint8_t*)0x7fff001fedb9 = t359;
    *(uint64_t*)0x7fff001fedb8 = v3698;

    // 0x14236933a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t360;
    *(uint8_t*)0x7fff001fed4e = t361;
    *(uint8_t*)0x7fff001fed4d = t362;
    *(uint8_t*)0x7fff001fed4c = t363;
    *(uint8_t*)0x7fff001fed4b = t364;
    *(uint8_t*)0x7fff001fed4a = t365;
    *(uint8_t*)0x7fff001fed49 = t366;
    *(uint64_t*)0x7fff001fed48 = v3767;

    // 0x14236934b: cmp r13, rax
    *(bytes<0>*)<sym> = t367;

    // 0x142369352: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t368;
    *(uint8_t*)0x7fff001fee2e = t368;

    // 0x14236938c: cmp r13, rax
    *(bytes<0>*)<sym> = t369;

    // 0x142369392: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t370;
    *(uint8_t*)0x7fff001fee2f = t370;

    // 0x1423693a6: movzx eax, sil
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x1423693ad: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4065;

    // 0x1423693b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4083;

    // 0x1423693c2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4096;

    // 0x1423693ca: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4114;

    // 0x142369443: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4227;

    // 0x14236946b: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v4179;

    // 0x142369545: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4518;

    // 0x1423695aa: cmp r10, r14
    *(bytes<0>*)<sym> = v4646;

    // 0x1423695ad: adc ebx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x1423695b2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423695be: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t374;
    *(uint8_t*)0x7fff001fed36 = t375;
    *(uint8_t*)0x7fff001fed35 = t376;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint8_t*)0x7fff001fed33 = t378;
    *(uint8_t*)0x7fff001fed32 = t379;
    *(uint8_t*)0x7fff001fed31 = t380;
    *(uint64_t*)0x7fff001fed30 = v4707;

    // 0x142369619: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t381;
    *(uint8_t*)0x7fff001fedfe = t382;
    *(uint8_t*)0x7fff001fedfd = t383;
    *(uint8_t*)0x7fff001fedfc = t384;
    *(uint8_t*)0x7fff001fedfb = t385;
    *(uint8_t*)0x7fff001fedfa = t386;
    *(uint8_t*)0x7fff001fedf9 = t387;
    *(uint64_t*)0x7fff001fedf8 = v4804;

    // 0x1423696d6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t388;
    *(uint8_t*)0x7fff001fed66 = t389;
    *(uint8_t*)0x7fff001fed65 = t390;
    *(uint8_t*)0x7fff001fed64 = t391;
    *(uint8_t*)0x7fff001fed63 = t392;
    *(uint8_t*)0x7fff001fed62 = t393;
    *(uint8_t*)0x7fff001fed61 = t394;
    *(uint64_t*)0x7fff001fed60 = v4819;

    // 0x142369722: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0x98;
    *(uint8_t*)0x7fff001fedf5 = 0x12;
    *(uint8_t*)0x7fff001fedf4 = 0xe;
    *(uint8_t*)0x7fff001fedf3 = 0x8c;
    *(uint8_t*)0x7fff001fedf2 = 0xbc;
    *(uint8_t*)0x7fff001fedf1 = 0xb9;
    *(uint64_t*)0x7fff001fedf0 = v5113;

    // 0x142369730: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t395;
    *(uint8_t*)0x7fff001fed7e = t396;
    *(uint8_t*)0x7fff001fed7d = t397;
    *(uint8_t*)0x7fff001fed7c = t398;
    *(uint8_t*)0x7fff001fed7b = t399;
    *(uint8_t*)0x7fff001fed7a = t400;
    *(uint8_t*)0x7fff001fed79 = t401;
    *(uint64_t*)0x7fff001fed78 = v5128;

    // 0x14236973c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v5141;

    // 0x14236974b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t402;
    *(uint8_t*)0x7fff001fed76 = t403;
    *(uint8_t*)0x7fff001fed75 = t404;
    *(uint8_t*)0x7fff001fed74 = t405;
    *(uint8_t*)0x7fff001fed73 = t406;
    *(uint8_t*)0x7fff001fed72 = t407;
    *(uint8_t*)0x7fff001fed71 = t408;
    *(uint64_t*)0x7fff001fed70 = v5154;

    // 0x14236975a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t409;
    *(uint8_t*)0x7fff001fed6e = t410;
    *(uint8_t*)0x7fff001fed6d = t411;
    *(uint8_t*)0x7fff001fed6c = t412;
    *(uint8_t*)0x7fff001fed6b = t413;
    *(uint8_t*)0x7fff001fed6a = t414;
    *(uint8_t*)0x7fff001fed69 = t415;
    *(uint64_t*)0x7fff001fed68 = v5167;

    // 0x142369769: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t416;
    *(uint8_t*)0x7fff001fed86 = t417;
    *(uint8_t*)0x7fff001fed85 = t418;
    *(uint8_t*)0x7fff001fed84 = t419;
    *(uint8_t*)0x7fff001fed83 = t420;
    *(uint8_t*)0x7fff001fed82 = t421;
    *(uint8_t*)0x7fff001fed81 = t422;
    *(uint64_t*)0x7fff001fed80 = v5180;

    // 0x142369778: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5193;

    // 0x142369787: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5206;

    // 0x142369796: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5219;

    // 0x1423697a5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5232;

    // 0x1423697be: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5249;

    // 0x1423697e5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5270;

    // 0x14236981b: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001ff00f = t423;
    *(uint8_t*)0x7fff001ff00e = t424;
    *(uint8_t*)0x7fff001ff00d = t425;
    *(uint8_t*)0x7fff001ff00c = t426;
    *(uint8_t*)0x7fff001ff00b = t427;
    *(uint8_t*)0x7fff001ff00a = t428;
    *(uint8_t*)0x7fff001ff009 = t429;
    *(uint64_t*)0x7fff001ff008 = v4867;

    // 0x142369833: cmp r11, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x142369840: and r14d, eax
    *(bytes<0>*)<sym> = t431;

    // 0x14236985c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5395;

    // 0x142369885: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5438;

    // 0x1423698ba: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x4;
    *(uint8_t*)0x7fff001fedd6 = 0x4f;
    *(uint8_t*)0x7fff001fedd5 = 0xae;
    *(uint8_t*)0x7fff001fedd4 = 0x1d;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v5509;

    // 0x142369912: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v5618;

    // 0x1423699d1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t439;
    *(uint8_t*)0x7fff001fee06 = t440;
    *(uint8_t*)0x7fff001fee05 = t441;
    *(uint8_t*)0x7fff001fee04 = t442;
    *(uint8_t*)0x7fff001fee03 = t443;
    *(uint8_t*)0x7fff001fee02 = t444;
    *(uint8_t*)0x7fff001fee01 = t445;
    *(uint64_t*)0x7fff001fee00 = v5840;

    // 0x1423699f9: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t446;
    *(uint8_t*)0x7fff001fee0e = t447;
    *(uint8_t*)0x7fff001fee0d = t448;
    *(uint8_t*)0x7fff001fee0c = t449;
    *(uint8_t*)0x7fff001fee0b = t450;
    *(uint8_t*)0x7fff001fee0a = t451;
    *(uint8_t*)0x7fff001fee09 = t452;
    *(uint64_t*)0x7fff001fee08 = v5369;

    // 0x142369a53: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t453;
    *(uint8_t*)0x7fff001fede6 = t454;
    *(uint8_t*)0x7fff001fede5 = t455;
    *(uint8_t*)0x7fff001fede4 = t456;
    *(uint8_t*)0x7fff001fede3 = t457;
    *(uint8_t*)0x7fff001fede2 = t458;
    *(uint8_t*)0x7fff001fede1 = t459;
    *(uint64_t*)0x7fff001fede0 = v5993;

    // 0x142369a9e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t460;
    *(uint8_t*)0x7fff001fee46 = t461;
    *(uint8_t*)0x7fff001fee45 = t462;
    *(uint8_t*)0x7fff001fee44 = t463;
    *(uint8_t*)0x7fff001fee43 = t464;
    *(uint8_t*)0x7fff001fee42 = t465;
    *(uint8_t*)0x7fff001fee41 = t466;
    *(uint64_t*)0x7fff001fee40 = v6129;

    // 0x142369aa2: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t467;
    *(uint8_t*)0x7fff001fee4e = t468;
    *(uint8_t*)0x7fff001fee4d = t469;
    *(uint8_t*)0x7fff001fee4c = t470;
    *(uint8_t*)0x7fff001fee4b = t471;
    *(uint8_t*)0x7fff001fee4a = t472;
    *(uint8_t*)0x7fff001fee49 = t473;
    *(uint64_t*)0x7fff001fee48 = v6121;

    // 0x142369b30: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t474;
    *(uint8_t*)0x7fff001fee76 = t475;
    *(uint8_t*)0x7fff001fee75 = t476;
    *(uint8_t*)0x7fff001fee74 = t477;
    *(uint8_t*)0x7fff001fee73 = t478;
    *(uint8_t*)0x7fff001fee72 = t479;
    *(uint8_t*)0x7fff001fee71 = t480;
    *(uint64_t*)0x7fff001fee70 = v6311;

    // 0x142369b82: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t481;
    *(uint8_t*)0x7fff001fee96 = t482;
    *(uint8_t*)0x7fff001fee95 = t483;
    *(uint8_t*)0x7fff001fee94 = t484;
    *(uint8_t*)0x7fff001fee93 = t485;
    *(uint8_t*)0x7fff001fee92 = t486;
    *(uint8_t*)0x7fff001fee91 = t487;
    *(uint64_t*)0x7fff001fee90 = v6389;

    // 0x142369bbe: or eax, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x142369bc1: cmp r8, r10
    *(bytes<0>*)<sym> = v6442;

    // 0x142369bc4: adc ebx, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x142369bca: cmp r8, rdx
    *(bytes<0>*)<sym> = v6442;

    // 0x142369bcd: sbb ebx, eax
    *(bytes<0>*)<sym> = t490;

    // 0x142369bf0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t491;
    *(uint8_t*)0x7fff001feece = t492;
    *(uint8_t*)0x7fff001feecd = t493;
    *(uint8_t*)0x7fff001feecc = t494;
    *(uint8_t*)0x7fff001feecb = t495;
    *(uint8_t*)0x7fff001feeca = t496;
    *(uint8_t*)0x7fff001feec9 = t497;
    *(uint64_t*)0x7fff001feec8 = v6562;

    // 0x142369c09: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t498;
    *(uint8_t*)0x7fff001fef2e = t499;
    *(uint8_t*)0x7fff001fef2d = t500;
    *(uint8_t*)0x7fff001fef2c = t501;
    *(uint8_t*)0x7fff001fef2b = t502;
    *(uint8_t*)0x7fff001fef2a = t503;
    *(uint8_t*)0x7fff001fef29 = t504;
    *(uint64_t*)0x7fff001fef28 = v6595;

    // 0x142369c6e: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t505;
    *(uint8_t*)0x7fff001fef36 = t506;
    *(uint8_t*)0x7fff001fef35 = t507;
    *(uint8_t*)0x7fff001fef34 = t508;
    *(uint8_t*)0x7fff001fef33 = t509;
    *(uint8_t*)0x7fff001fef32 = t510;
    *(uint8_t*)0x7fff001fef31 = t511;
    *(uint64_t*)0x7fff001fef30 = v6741;

    // 0x142369c7d: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6760;

    // 0x142369ce3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t512;
    *(uint8_t*)0x7fff001fef96 = t513;
    *(uint8_t*)0x7fff001fef95 = t514;
    *(uint8_t*)0x7fff001fef94 = t515;
    *(uint8_t*)0x7fff001fef93 = t516;
    *(uint8_t*)0x7fff001fef92 = t517;
    *(uint8_t*)0x7fff001fef91 = t518;
    *(uint64_t*)0x7fff001fef90 = v6894;

    // 0x142369cf4: movzx ecx, al
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x142369cfb: or ecx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x142369d48: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7005;

    // 0x142369d50: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6997;

    // 0x142369e12: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
    *(uint64_t*)0x7fff001fefb0 = v7195;

    // 0x142369e1a: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7258;

    // 0x142369e22: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7250;

    // 0x142369e88: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x72;
    *(uint8_t*)0x7fff001fefde = 0x5b;
    *(uint8_t*)0x7fff001fefdd = 0xe9;
    *(uint8_t*)0x7fff001fefdc = 0xf6;
    *(uint8_t*)0x7fff001fefdb = 0xe5;
    *(uint8_t*)0x7fff001fefda = 0x37;
    *(uint8_t*)0x7fff001fefd9 = 0x1;
    *(uint64_t*)0x7fff001fefd8 = v7386;

    // 0x142369ec0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0xfc;
    *(uint64_t*)0x7fff001fefe0 = v7441;

    // 0x1403f19ed: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1403f19f2;

    // 0x1403f19fa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1403f19fe;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;
```
