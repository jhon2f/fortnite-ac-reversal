# Devirtualized pseudocode — chain bdll_1803d0168

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d0168` |
| seed | `0xe1a2ee84414cfaf3` |
| insns_emulated | `3602` |
| expected_insns | `905` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x961ba2f1baf8ec28` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 6447 |
| stmts after lifting | 2217 |
| constant-only writes before fold | 1074 |
| constant-only writes after fold  | 1074 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 526 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x348672ef99192945
   rcx = 0x4bb0b0dd
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xafb838ecfaf4745f
   rsp = 0x7fff001fed88
   rip = 0x961ba2f1baf8ec2a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v3591 ^ v3589)
    t4 = (v3593 * v3589)
    t5 = (v3604 >> 0x3c)
    t6 = (v3613 >> 0x20)
    t7 = (v3615 >> (zext<64>(extract<7:0>(v3606)) & 0x3f))
    t8 = (v3622 ^ v3600)
    t9 = (v3636 * v3589)
   t10 = (v3649 ^ v3647)
   t11 = (v3651 * v3647)
   t12 = (v3662 >> 0x3c)
   t13 = (v3671 >> 0x20)
   t14 = (v3673 >> (zext<64>(extract<7:0>(v3664)) & 0x3f))
   t15 = (v3680 ^ v3658)
   t16 = (v3687 * v3647)
   t17 = (v3694 ^ v3643)
   t18 = (v3705 ^ v3698)
   t19 = (v3716 ^ v3714)
   t20 = (v3718 * v3714)
   t21 = (v3729 >> 0x3c)
   t22 = (v3738 >> 0x20)
   t23 = (v3740 >> (zext<64>(extract<7:0>(v3731)) & 0x3f))
   t24 = (v3747 ^ v3725)
   t25 = (v3754 * v3714)
   t26 = (v3761 ^ v3643)
   t27 = (v3772 ^ v3765)
   t28 = (v3774 | v3707)
   t29 = concat(0x0, ((v3807 == 1) ? 0x1 : 0x0))
   t30 = (v3813 ^ v3811)
   t31 = (v3817 * v3811)
   t32 = (v3828 >> 0x3c)
   t33 = (v3837 >> 0x20)
   t34 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t35 = (v3846 ^ v3824)
   t36 = (v3853 * v3811)
   t37 = (v3860 ^ v3643)
   t38 = concat(0x0, ((v3879 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3932)
   t40 = (v3940 * v3933)
   t41 = (v3970 - v3942)
   t42 = (v3972 + v2974)
   t43 = (v4090 ^ v4088)
   t44 = (v4092 * v4088)
   t45 = (v4103 >> 0x3c)
   t46 = (v4112 >> 0x20)
   t47 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t48 = (v4121 ^ v4099)
   t49 = (v4128 * v4088)
   t50 = (v4135 ^ v3643)
   t51 = (v4372 + v4146)
   t52 = (v4374 * v3946)
   t53 = (v4412 - v4382)
   t54 = (v4422 + v4382)
   t55 = (v4645 - v4637)
   t56 = (v4655 + v4647)
   t57 = (v4679 ^ v4677)
   t58 = (v4681 * v4677)
   t59 = (v4692 >> 0x3c)
   t60 = (v4701 >> 0x20)
   t61 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
   t62 = (v4710 ^ v4688)
   t63 = (v4726 ^ v4724)
   t64 = (v4730 * v4724)
   t65 = (v4741 >> 0x3c)
   t66 = (v4750 >> 0x20)
   t67 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t68 = (v4717 * v4677)
   t69 = (v4759 ^ v4737)
   t70 = (v4770 * v4724)
   t71 = (v4766 ^ v4777)
   t72 = (v4790 ^ v4788)
   t73 = (v4792 * v4788)
   t74 = (v4803 >> 0x3c)
   t75 = (v4812 >> 0x20)
   t76 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t77 = (v4828 ^ v4781)
   t78 = (v4821 ^ v4799)
   t79 = (v4837 * v4788)
   t80 = (v4844 ^ v4777)
   t81 = (v4855 ^ v4848)
   t82 = (v4857 | v4830)
   t83 = (v4873 ^ v4871)
   t84 = (v4875 * v4871)
   t85 = (v4886 >> 0x3c)
   t86 = (v4895 >> 0x20)
   t87 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
   t88 = (v4904 ^ v4882)
   t89 = (v4911 * v4871)
   t90 = (v4918 ^ v4777)
   t91 = (v4929 ^ v4922)
   t92 = (v4949 - v4669)
   t93 = (v4931 | v4864)
   t94 = concat(0x0, ((v4988 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4992)
   t96 = (v5015 ^ v5013)
   t97 = (v5017 * v5013)
   t98 = (v5028 >> 0x3c)
   t99 = (v5037 >> 0x20)
  t100 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
  t101 = (v5046 ^ v5024)
  t102 = (v5053 * v5013)
  t103 = (v5060 ^ v4777)
  t104 = (v5082 - v4669)
  t105 = (v5084 - v4972)
  t106 = (v5100 + v5092)
  t107 = (v5102 * v5000)
  t108 = (v5153 ^ v5151)
  t109 = (v5155 * v5151)
  t110 = (v5166 >> 0x3c)
  t111 = (v5175 >> 0x20)
  t112 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
  t113 = (v5184 ^ v5162)
  t114 = (v5191 * v5151)
  t115 = (v5204 ^ v5202)
  t116 = (v5206 * v5202)
  t117 = (v5217 >> 0x3c)
  t118 = (v5226 >> 0x20)
  t119 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
  t120 = (v5235 ^ v5213)
  t121 = (v5242 * v5202)
  t122 = (v5198 ^ v5249)
  t123 = (v5260 ^ v5253)
  t124 = (v3815 ^ v5269)
  t125 = (v5271 * v5269)
  t126 = (v5282 >> 0x3c)
  t127 = (v5291 >> 0x20)
  t128 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
  t129 = (v5300 ^ v5278)
  t130 = (v5307 * v5269)
  t131 = (v5314 ^ v5249)
  t132 = (v5327 ^ v5325)
  t133 = (v5329 * v5325)
  t134 = (v5340 >> 0x3c)
  t135 = (v5349 >> 0x20)
  t136 = (v5351 >> (zext<64>(extract<7:0>(v5342)) & 0x3f))
  t137 = (v5365 ^ v5318)
  t138 = (v5367 | v5262)
  t139 = (v5358 ^ v5336)
  t140 = (v5381 * v5325)
  t141 = (v5388 ^ v5249)
  t142 = (v5399 ^ v5392)
  t143 = (v4972 + v5110)
  t144 = (v5430 + v4669)
  t145 = (v5440 - v5432)
  t146 = (v5401 | v5374)
  t147 = concat(0x0, ((v5479 == 1) ? 0x1 : 0x0))
  t148 = (v5485 ^ v5483)
  t149 = (v5487 * v5483)
  t150 = (v5498 >> 0x3c)
  t151 = (v5507 >> 0x20)
  t152 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
  t153 = zext<?>(v5523)
  t154 = (v5516 ^ v5494)
  t155 = (v5531 * v5483)
  t156 = (v5538 ^ v5249)
  t157 = (v5542 - v4669)
  t158 = (v5549 - v4972)
  t159 = (v5557 - v5110)
  t160 = (v5565 - v5463)
  t161 = (v5581 + v5573)
  t162 = (v5432 + v3266)
  t163 = (v5591 + v5463)
  t164 = (v5583 * v5524)
  t165 = (v5599 + v5613)
  t166 = (v5615 + v5609)
  t167 = (v4728 - v5653)
  t168 = (v5663 | v4959)
  t169 = (v5674 | v5607)
  t170 = (v5676 | v5665)
  t171 = concat(extract<63:8>(v5683), 0x0)
  t172 = (v5655 * v5756)
  t173 = (v5774 + v5653)
  t174 = (v5814 * v5816)
  t175 = (v5822 * v5818)
  t176 = (v5828 * v5818)
  t177 = (v5824 + v5816)
  t178 = (v5842 - v5816)
  t179 = (v5852 * v5854)
  t180 = (v5856 + v5844)
  t181 = (v5844 + v5854)
  t182 = (v5834 + v5885)
  t183 = (v5868 - v5885)
  t184 = (v5830 - v5885)
  t185 = (v5913 * v5665)
  t186 = (v5889 + v5915)
  t187 = (v5905 - v5915)
  t188 = (v5897 - v5915)
  t189 = (v5919 + v5943)
  t190 = (v5935 - v5943)
  t191 = (v5955 * v5607)
  t192 = (v5963 + v5947)
  t193 = (v5999 ^ v3385)
  t194 = (v6014 * v5812)
  t195 = (v6020 * v6016)
  t196 = (v6026 * v6016)
  t197 = (v6022 + v6007)
  t198 = (v6028 - v6007)
  t199 = (v6048 * v6050)
  t200 = (v6052 + v6040)
  t201 = (v6050 + v6040)
  t202 = (v6074 + v6040)
  t203 = (v6032 + v6089)
  t204 = (v6064 - v6089)
  t205 = (v6081 - v6089)
  t206 = (v6117 * v5665)
  t207 = (v6109 - v6119)
  t208 = (v6131 + v6123)
  t209 = (v6093 + v6119)
  t210 = (v6101 - v6119)
  t211 = (v6141 + v6157)
  t212 = (v6149 - v6157)
  t213 = (v6169 * v5607)
  t214 = (v6188 + v6161)
  t215 = (v6235 * v6237)
  t216 = (v6239 + v3052)
  t217 = (v6227 * v5812)
  t218 = (v6243 - v6251)
  t219 = (v6237 - v6267)
  t220 = (v6269 - v6251)
  t221 = (v6277 - v6263)
  t222 = (v6285 + v6293)
  t223 = (v6313 - v6251)
  t224 = (v6315 - v6263)
  t225 = (v6251 + v6305)
  t226 = (v6331 + v6263)
  t227 = (v5665 * v6295)
  t228 = (v6323 - v6347)
  t229 = (v6295 - v6347)
  t230 = (v6339 + v6347)
  t231 = (v6359 - v6375)
  t232 = (v6367 + v6375)
  t233 = (v6379 * v5607)
  t234 = (v6387 + v6395)
  t235 = (v6418 - v6420)
  t236 = (v6422 * v6430)
  t237 = (v6432 + v6420)
  t238 = (v6465 * v5812)
  t239 = (v6479 * v5812)
  t240 = (v6473 * v6485)
  t241 = (v6491 * v6487)
  t242 = (v6493 + v6485)
  t243 = (v6511 * v6487)
  t244 = (v6507 + v6513)
  t245 = (v6497 + v6525)
  t246 = (v6513 - v6525)
  t247 = (v6537 * v6545)
  t248 = (v6547 + v6529)
  t249 = (v6581 ^ v6598)
  t250 = (v6607 - v6600)
  t251 = (v6626 * v6609)
  t252 = (v6633 + v6600)
  t253 = (v6656 - v6658)
  t254 = (v6660 * v6430)
  t255 = (v6668 + v6658)
  t256 = (v6691 - v6693)
  t257 = (v6305 + v6693)
  t258 = (v6695 - v6713)
  t259 = (v6703 + v6713)
  t260 = (v6717 * v6545)
  t261 = (v6725 + v6733)
  t262 = (v6756 - v6758)
  t263 = (v6760 * v6430)
  t264 = (v6768 + v6758)
  t265 = (v6870 + v6872)
  t266 = (v6876 - v6874)
  t267 = (v6886 + v6878)
  t268 = (v6872 + v6896)
  t269 = (v6912 - v6910)
  t270 = (v6896 + v6874)
  t271 = (v6922 + v6932)
  t272 = (v6944 - v6936)
  t273 = (v6954 + v6936)
  t274 = (v6946 * v6964)
  t275 = (v6956 + v6966)
  t276 = (v6998 + v6870)
  t277 = (v7000 - v6991)
  t278 = (v7020 + v7018)
  t279 = (v7022 * v6964)
  t280 = (v7032 + v7040)
  t281 = (v7118 + v6481)
  t282 = (v6481 - v7128)
  t283 = (v7140 + v7132)
  t284 = (v7132 - v7150)
  t285 = (v7162 + v7154)
  t286 = (v7164 * v6964)
  t287 = (v7154 - v7172)
  t288 = (v7184 + v7176)
  t289 = (v7176 - v7194)
  t290 = (v7206 + v7198)
  t291 = (v7208 * v5607)
  t292 = (v6475 + v7077)
  t293 = (v7220 + v7128)
  t294 = (v7228 + v7150)
  t295 = (v7236 + v7172)
  t296 = (v7244 + v7194)
  t297 = (v7252 + v7216)
  t298 = (v7260 + v5623)
  t299 = (v7276 + v7268)
  t300 = zext<?>(v7484)
  t301 = (v7340 * v7487)
  t302 = (v7493 >> 0x20)
  t303 = (v7502 >> 0x3c)
  t304 = (v7495 >> (zext<64>(extract<7:0>(v7504)) & 0x3f))
  t305 = (v7511 ^ v7489)
  t306 = (v7520 * v7487)
  t307 = (v7527 ^ v7482)
  t308 = (v7538 * v7531)
  t309 = (v7544 ^ v7482)
  t310 = (v7546 ^ v7540)
  t311 = zext<?>(v7560)
  t312 = zext<?>(v7565)
  t313 = (v7573 * v7531)
  t314 = (v7579 - v7575)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2056)
  t330 = extract<55:48>(v2056)
  t331 = extract<47:40>(v2056)
  t332 = extract<39:32>(v2056)
  t333 = extract<31:24>(v2056)
  t334 = extract<23:16>(v2056)
  t335 = extract<15:8>(v2056)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v2055)
  t351 = extract<55:48>(v2055)
  t352 = extract<47:40>(v2055)
  t353 = extract<39:32>(v2055)
  t354 = extract<31:24>(v2055)
  t355 = extract<23:16>(v2055)
  t356 = extract<15:8>(v2055)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2051)
  t365 = extract<55:48>(v2051)
  t366 = extract<47:40>(v2051)
  t367 = extract<39:32>(v2051)
  t368 = extract<31:24>(v2051)
  t369 = extract<23:16>(v2051)
  t370 = extract<15:8>(v2051)
  t371 = extract<63:56>(v2247)
  t372 = extract<55:48>(v2247)
  t373 = extract<47:40>(v2247)
  t374 = extract<39:32>(v2247)
  t375 = extract<31:24>(v2247)
  t376 = extract<23:16>(v2247)
  t377 = extract<15:8>(v2247)
  t378 = extract<63:56>(v2058)
  t379 = extract<55:48>(v2058)
  t380 = extract<47:40>(v2058)
  t381 = extract<39:32>(v2058)
  t382 = extract<31:24>(v2058)
  t383 = extract<23:16>(v2058)
  t384 = extract<15:8>(v2058)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v3281)
  t400 = extract<55:48>(v3281)
  t401 = extract<47:40>(v3281)
  t402 = extract<39:32>(v3281)
  t403 = extract<31:24>(v3281)
  t404 = extract<23:16>(v3281)
  t405 = extract<15:8>(v3281)
  t406 = extract<63:56>(v3307)
  t407 = extract<55:48>(v3307)
  t408 = extract<47:40>(v3307)
  t409 = extract<39:32>(v3307)
  t410 = extract<31:24>(v3307)
  t411 = extract<23:16>(v3307)
  t412 = extract<15:8>(v3307)
  t413 = extract<63:56>(v3320)
  t414 = extract<55:48>(v3320)
  t415 = extract<47:40>(v3320)
  t416 = extract<39:32>(v3320)
  t417 = extract<31:24>(v3320)
  t418 = extract<23:16>(v3320)
  t419 = extract<15:8>(v3320)
  t420 = extract<63:56>(v3333)
  t421 = extract<55:48>(v3333)
  t422 = extract<47:40>(v3333)
  t423 = extract<39:32>(v3333)
  t424 = extract<31:24>(v3333)
  t425 = extract<23:16>(v3333)
  t426 = extract<15:8>(v3333)
  t427 = extract<63:56>(v3346)
  t428 = extract<55:48>(v3346)
  t429 = extract<47:40>(v3346)
  t430 = extract<39:32>(v3346)
  t431 = extract<31:24>(v3346)
  t432 = extract<23:16>(v3346)
  t433 = extract<15:8>(v3346)
  t434 = extract<63:56>(v3359)
  t435 = extract<55:48>(v3359)
  t436 = extract<47:40>(v3359)
  t437 = extract<39:32>(v3359)
  t438 = extract<31:24>(v3359)
  t439 = extract<23:16>(v3359)
  t440 = extract<15:8>(v3359)
  t441 = extract<63:56>(v3372)
  t442 = extract<55:48>(v3372)
  t443 = extract<47:40>(v3372)
  t444 = extract<39:32>(v3372)
  t445 = extract<31:24>(v3372)
  t446 = extract<23:16>(v3372)
  t447 = extract<15:8>(v3372)
  t448 = extract<63:56>(v3385)
  t449 = extract<55:48>(v3385)
  t450 = extract<47:40>(v3385)
  t451 = extract<39:32>(v3385)
  t452 = extract<31:24>(v3385)
  t453 = extract<23:16>(v3385)
  t454 = extract<15:8>(v3385)
  t455 = (v3864 - v3871)
  t456 = (extract<31:0>(v3930) & extract<31:0>(v3809))
  t457 = extract<63:56>(v3933)
  t458 = extract<55:48>(v3933)
  t459 = extract<47:40>(v3933)
  t460 = extract<39:32>(v3933)
  t461 = extract<31:24>(v3932)
  t462 = extract<23:16>(v3932)
  t463 = extract<15:8>(v3932)
  t464 = extract<63:56>(v3942)
  t465 = extract<55:48>(v3942)
  t466 = extract<47:40>(v3942)
  t467 = extract<39:32>(v3942)
  t468 = extract<31:24>(v3942)
  t469 = extract<23:16>(v3942)
  t470 = extract<15:8>(v3942)
  t471 = extract<63:56>(v3980)
  t472 = extract<55:48>(v3980)
  t473 = extract<47:40>(v3980)
  t474 = extract<39:32>(v3980)
  t475 = extract<31:24>(v3980)
  t476 = extract<23:16>(v3980)
  t477 = extract<15:8>(v3980)
  t478 = extract<63:56>(v4139)
  t479 = extract<55:48>(v4139)
  t480 = extract<47:40>(v4139)
  t481 = extract<39:32>(v4139)
  t482 = extract<31:24>(v4139)
  t483 = extract<23:16>(v4139)
  t484 = extract<15:8>(v4139)
  t485 = (0x1 & extract<31:0>(v4990))
  t486 = extract<63:56>(v4993)
  t487 = extract<55:48>(v4993)
  t488 = extract<47:40>(v4993)
  t489 = extract<39:32>(v4993)
  t490 = extract<31:24>(v4992)
  t491 = extract<23:16>(v4992)
  t492 = extract<15:8>(v4992)
  t493 = extract<63:56>(v5064)
  t494 = extract<55:48>(v5064)
  t495 = extract<47:40>(v5064)
  t496 = extract<39:32>(v5064)
  t497 = extract<31:24>(v5064)
  t498 = extract<23:16>(v5064)
  t499 = extract<15:8>(v5064)
  t500 = (0x1 & extract<31:0>(v5481))
  t501 = extract<63:56>(v5623)
  t502 = extract<55:48>(v5623)
  t503 = extract<47:40>(v5623)
  t504 = extract<39:32>(v5623)
  t505 = extract<31:24>(v5623)
  t506 = extract<23:16>(v5623)
  t507 = extract<15:8>(v5623)
  t508 = extract<63:56>(v5683)
  t509 = extract<55:48>(v5683)
  t510 = extract<47:40>(v5683)
  t511 = extract<39:32>(v5683)
  t512 = extract<31:24>(v5683)
  t513 = extract<23:16>(v5683)
  t514 = extract<15:8>(v5683)
  t515 = extract<63:56>(v5756)
  t516 = extract<55:48>(v5756)
  t517 = extract<47:40>(v5756)
  t518 = extract<39:32>(v5756)
  t519 = extract<31:24>(v5756)
  t520 = extract<23:16>(v5756)
  t521 = extract<15:8>(v5756)
  t522 = extract<63:56>(v5631)
  t523 = extract<55:48>(v5631)
  t524 = extract<47:40>(v5631)
  t525 = extract<39:32>(v5631)
  t526 = extract<31:24>(v5631)
  t527 = extract<23:16>(v5631)
  t528 = extract<15:8>(v5631)
  t529 = extract<63:56>(v5778)
  t530 = extract<55:48>(v5778)
  t531 = extract<47:40>(v5778)
  t532 = extract<39:32>(v5778)
  t533 = extract<31:24>(v5778)
  t534 = extract<23:16>(v5778)
  t535 = extract<15:8>(v5778)
  t536 = extract<63:56>(v5967)
  t537 = extract<55:48>(v5967)
  t538 = extract<47:40>(v5967)
  t539 = extract<39:32>(v5967)
  t540 = extract<31:24>(v5967)
  t541 = extract<23:16>(v5967)
  t542 = extract<15:8>(v5967)
  t543 = extract<63:56>(v5607)
  t544 = extract<55:48>(v5607)
  t545 = extract<47:40>(v5607)
  t546 = extract<39:32>(v5607)
  t547 = extract<31:24>(v5523)
  t548 = extract<23:16>(v5523)
  t549 = extract<15:8>(v5523)
  t550 = extract<63:56>(v6192)
  t551 = extract<55:48>(v6192)
  t552 = extract<47:40>(v6192)
  t553 = extract<39:32>(v6192)
  t554 = extract<31:24>(v6192)
  t555 = extract<23:16>(v6192)
  t556 = extract<15:8>(v6192)
  t557 = extract<63:56>(v6399)
  t558 = extract<55:48>(v6399)
  t559 = extract<47:40>(v6399)
  t560 = extract<39:32>(v6399)
  t561 = extract<31:24>(v6399)
  t562 = extract<23:16>(v6399)
  t563 = extract<15:8>(v6399)
  t564 = extract<63:56>(v6436)
  t565 = extract<55:48>(v6436)
  t566 = extract<47:40>(v6436)
  t567 = extract<39:32>(v6436)
  t568 = extract<31:24>(v6436)
  t569 = extract<23:16>(v6436)
  t570 = extract<15:8>(v6436)
  t571 = extract<63:56>(v6551)
  t572 = extract<55:48>(v6551)
  t573 = extract<47:40>(v6551)
  t574 = extract<39:32>(v6551)
  t575 = extract<31:24>(v6551)
  t576 = extract<23:16>(v6551)
  t577 = extract<15:8>(v6551)
  t578 = extract<63:56>(v6637)
  t579 = extract<55:48>(v6637)
  t580 = extract<47:40>(v6637)
  t581 = extract<39:32>(v6637)
  t582 = extract<31:24>(v6637)
  t583 = extract<23:16>(v6637)
  t584 = extract<15:8>(v6637)
  t585 = extract<63:56>(v6672)
  t586 = extract<55:48>(v6672)
  t587 = extract<47:40>(v6672)
  t588 = extract<39:32>(v6672)
  t589 = extract<31:24>(v6672)
  t590 = extract<23:16>(v6672)
  t591 = extract<15:8>(v6672)
  t592 = extract<63:56>(v6737)
  t593 = extract<55:48>(v6737)
  t594 = extract<47:40>(v6737)
  t595 = extract<39:32>(v6737)
  t596 = extract<31:24>(v6737)
  t597 = extract<23:16>(v6737)
  t598 = extract<15:8>(v6737)
  t599 = extract<63:56>(v6772)
  t600 = extract<55:48>(v6772)
  t601 = extract<47:40>(v6772)
  t602 = extract<39:32>(v6772)
  t603 = extract<31:24>(v6772)
  t604 = extract<23:16>(v6772)
  t605 = extract<15:8>(v6772)
  t606 = extract<63:56>(v6970)
  t607 = extract<55:48>(v6970)
  t608 = extract<47:40>(v6970)
  t609 = extract<39:32>(v6970)
  t610 = extract<31:24>(v6970)
  t611 = extract<23:16>(v6970)
  t612 = extract<15:8>(v6970)
  t613 = extract<63:56>(v7044)
  t614 = extract<55:48>(v7044)
  t615 = extract<47:40>(v7044)
  t616 = extract<39:32>(v7044)
  t617 = extract<31:24>(v7044)
  t618 = extract<23:16>(v7044)
  t619 = extract<15:8>(v7044)
  t620 = extract<63:56>(v7334)
  t621 = extract<55:48>(v7334)
  t622 = extract<47:40>(v7334)
  t623 = extract<39:32>(v7334)
  t624 = extract<31:24>(v7334)
  t625 = extract<23:16>(v7334)
  t626 = extract<15:8>(v7334)
  t627 = extract<63:56>(v7338)
  t628 = extract<55:48>(v7338)
  t629 = extract<47:40>(v7338)
  t630 = extract<39:32>(v7338)
  t631 = extract<31:24>(v7338)
  t632 = extract<23:16>(v7338)
  t633 = extract<15:8>(v7338)
  t634 = extract<63:56>(v7358)
  t635 = extract<55:48>(v7358)
  t636 = extract<47:40>(v7358)
  t637 = extract<39:32>(v7358)
  t638 = extract<31:24>(v7358)
  t639 = extract<23:16>(v7358)
  t640 = extract<15:8>(v7358)
  t641 = extract<63:56>(v7348)
  t642 = extract<55:48>(v7348)
  t643 = extract<47:40>(v7348)
  t644 = extract<39:32>(v7348)
  t645 = extract<31:24>(v7348)
  t646 = extract<23:16>(v7348)
  t647 = extract<15:8>(v7348)
  t648 = extract<63:56>(v7354)
  t649 = extract<55:48>(v7354)
  t650 = extract<47:40>(v7354)
  t651 = extract<39:32>(v7354)
  t652 = extract<31:24>(v7354)
  t653 = extract<23:16>(v7354)
  t654 = extract<15:8>(v7354)
  t655 = extract<63:56>(v7312)
  t656 = extract<55:48>(v7312)
  t657 = extract<47:40>(v7312)
  t658 = extract<39:32>(v7312)
  t659 = extract<31:24>(v7312)
  t660 = extract<23:16>(v7312)
  t661 = extract<15:8>(v7312)
  t662 = extract<63:56>(v7346)
  t663 = extract<55:48>(v7346)
  t664 = extract<47:40>(v7346)
  t665 = extract<39:32>(v7346)
  t666 = extract<31:24>(v7346)
  t667 = extract<23:16>(v7346)
  t668 = extract<15:8>(v7346)
  t669 = extract<31:0>(v7326)
  t670 = (extract<31:0>(v7531) * 0xe5d38c97)
  t671 = (v7560 ^ 0xd09128d4)
  t672 = extract<7:0>(v7575)
  t673 = (0x2 * extract<7:0>(v7575))
  t674 = (0x3 * extract<7:0>(v7575))
  t675 = (0x4 * extract<7:0>(v7575))
  t676 = (0x5 * extract<7:0>(v7575))
  t677 = (0x6 * extract<7:0>(v7575))
  t678 = (0x7 * extract<7:0>(v7575))
  t679 = (0x8 * extract<7:0>(v7575))
  t680 = (0x9 * extract<7:0>(v7575))
  t681 = (0xa * extract<7:0>(v7575))
  t682 = (0xb * extract<7:0>(v7575))
  t683 = (0xc * extract<7:0>(v7575))
  t684 = (0xd * extract<7:0>(v7575))
  t685 = (0xe * extract<7:0>(v7575))
  t686 = (0xf * extract<7:0>(v7575))
  t687 = (0x10 * extract<7:0>(v7575))
  t688 = (0x11 * extract<7:0>(v7575))
  t689 = (0x12 * extract<7:0>(v7575))
  t690 = (0x13 * extract<7:0>(v7575))
  t691 = (0x14 * extract<7:0>(v7575))
  t692 = (0x15 * extract<7:0>(v7575))
  t693 = (0x16 * extract<7:0>(v7575))
  t694 = (0x17 * extract<7:0>(v7575))
  t695 = (0x18 * extract<7:0>(v7575))
  t696 = (0x19 * extract<7:0>(v7575))
  t697 = (0x1a * extract<7:0>(v7575))
  t698 = (0x1b * extract<7:0>(v7575))
  t699 = (0x1c * extract<7:0>(v7575))
  t700 = (0x1d * extract<7:0>(v7575))
  t701 = (0x1e * extract<7:0>(v7575))
  t702 = (0x1f * extract<7:0>(v7575))
  t703 = (0x20 * extract<7:0>(v7575))
  t704 = (0x21 * extract<7:0>(v7575))
  t705 = (0x22 * extract<7:0>(v7575))
  t706 = (0x23 * extract<7:0>(v7575))
  t707 = (0x24 * extract<7:0>(v7575))
  t708 = (0x25 * extract<7:0>(v7575))
  t709 = (0x26 * extract<7:0>(v7575))
  t710 = (0x27 * extract<7:0>(v7575))
  t711 = (0x28 * extract<7:0>(v7575))
  t712 = (0x29 * extract<7:0>(v7575))
  t713 = (0x2a * extract<7:0>(v7575))
  t714 = (0x2b * extract<7:0>(v7575))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181636e25: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181068056: mov rbp, rsp
    rbp = v2770;

    // 0x181068060: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x181068068: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x181068090: mov rcx, r10
    rcx = v2800;

    // 0x1810680a0: mov rsi, r10
    rsi = v2800;

    // 0x1810680ac: mov r14, rsi
    r14 = v2837;

    // 0x1810680cc: mov r11, rsi
    r11 = v2895;

    // 0x1810680fa: setb bl
    rbx = t1;

    // 0x18106811a: or bl, r11b
    rbx = t2;

    // 0x181068121: mov rdi, rsi
    rdi = v2989;

    // 0x181068124: mov r11, rsi
    r11 = v2989;

    // 0x18106812d: imul rdi, rsi
    rdi = v2995;

    // 0x181068131: mov rbx, rsi
    rbx = v3003;

    // 0x181068179: mov r9, r13
    r9 = v2815;

    // 0x181068182: mov rdx, r14
    rdx = v2854;

    // 0x181068197: mov rsi, r11
    rsi = v2993;

    // 0x18106819d: imul rsi, rbx
    rsi = v3150;

    // 0x1810681c0: mov rsi, r11
    rsi = v2993;

    // 0x1810681c6: imul rsi, rbx
    rsi = v3216;

    // 0x1810681e1: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1810681ec: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1810681f1: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1810681fd: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x181068209: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181068215: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181068224: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x181068233: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x181068242: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x181068251: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181068260: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18106826f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18106828d: mov rax, r9
    rax = v3436;

    // 0x181068293: mov rsi, rbx
    rsi = v3009;

    // 0x18106829a: imul rax, rbx
    rax = v3440;

    // 0x1810682d0: mov r12, r9
    r12 = v3436;

    // 0x1810682d6: imul r12, rsi
    r12 = v3543;

    // 0x1810682fc: mov rdi, r11
    rdi = v3279;

    // 0x1810682ff: xor rdi, rsi
    rdi = t3;

    // 0x181068302: imul rdi, rsi
    rdi = t4;

    // 0x181068306: mov rcx, rdi
    rcx = v3600;

    // 0x181068309: shr rcx, 0x3c
    rcx = t5;

    // 0x18106830d: mov r8, rdi
    r8 = v3600;

    // 0x181068310: shr r8, 0x20
    r8 = t6;

    // 0x181068314: shr r8, cl
    r8 = t7;

    // 0x18106831a: xor r8, rdi
    r8 = t8;

    // 0x18106831d: imul r8, rsi
    r8 = t9;

    // 0x18106832b: mov rsi, r11
    rsi = v3279;

    // 0x18106832e: xor rsi, rax
    rsi = t10;

    // 0x181068331: imul rsi, rax
    rsi = t11;

    // 0x181068335: mov rcx, rsi
    rcx = v3658;

    // 0x181068338: shr rcx, 0x3c
    rcx = t12;

    // 0x18106833c: mov rdi, rsi
    rdi = v3658;

    // 0x18106833f: shr rdi, 0x20
    rdi = t13;

    // 0x181068343: shr rdi, cl
    rdi = t14;

    // 0x181068346: xor rdi, rsi
    rdi = t15;

    // 0x181068349: imul rdi, rax
    rdi = t16;

    // 0x18106834d: xor rdi, r8
    rdi = t17;

    // 0x18106835a: xor rsi, rdi
    rsi = t18;

    // 0x181068367: mov rax, r11
    rax = v3279;

    // 0x18106836a: xor rax, r15
    rax = t19;

    // 0x18106836d: imul rax, r15
    rax = t20;

    // 0x181068371: mov rcx, rax
    rcx = v3725;

    // 0x181068374: shr rcx, 0x3c
    rcx = t21;

    // 0x181068378: mov rdi, rax
    rdi = v3725;

    // 0x18106837b: shr rdi, 0x20
    rdi = t22;

    // 0x18106837f: shr rdi, cl
    rdi = t23;

    // 0x181068382: xor rdi, rax
    rdi = t24;

    // 0x181068385: imul rdi, r15
    rdi = t25;

    // 0x181068389: xor rdi, r8
    rdi = t26;

    // 0x181068396: xor rcx, rdi
    rcx = t27;

    // 0x1810683a0: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3783;

    // 0x1810683a7: or rcx, rsi
    rcx = t28;

    // 0x1810683aa: sete dil
    rdi = t29;

    // 0x1810683b8: mov rax, r11
    rax = v3279;

    // 0x1810683bb: mov r15, r11
    r15 = v3279;

    // 0x1810683be: xor rax, rsi
    rax = t30;

    // 0x1810683c1: imul rax, rsi
    rax = t31;

    // 0x1810683c5: mov rcx, rax
    rcx = v3824;

    // 0x1810683c8: shr rcx, 0x3c
    rcx = t32;

    // 0x1810683cc: mov r11, rax
    r11 = v3824;

    // 0x1810683cf: shr r11, 0x20
    r11 = t33;

    // 0x1810683d3: shr r11, cl
    r11 = t34;

    // 0x1810683d6: xor r11, rax
    r11 = t35;

    // 0x1810683d9: imul r11, rsi
    r11 = t36;

    // 0x1810683dd: xor r11, r8
    r11 = t37;

    // 0x1810683ed: mov rax, qword ptr [rbp - 0x28]
    rax = v3130;

    // 0x1810683f1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3158;

    // 0x1810683f5: mov rax, qword ptr [rcx + rax]
    rax = v2974;

    // 0x181068400: mov rax, qword ptr [rbp - 0x60]
    rax = v3224;

    // 0x181068404: mov rax, qword ptr [rax + r13]
    rax = v2974;

    // 0x18106840f: mov rax, qword ptr [rbp - 0x58]
    rax = v3461;

    // 0x181068413: mov rax, qword ptr [rax + r14]
    rax = v2974;

    // 0x181068420: sete cl
    rcx = t38;

    // 0x181068423: and ecx, edi
    rcx = t39;

    // 0x181068425: mov rax, qword ptr [rbp - 0x68]
    rax = v3073;

    // 0x181068429: imul rax, rcx
    rax = t40;

    // 0x18106842d: mov r11, rcx
    r11 = v3933;

    // 0x18106843b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3052;

    // 0x18106843f: sub rcx, rax
    rcx = t41;

    // 0x181068442: add rcx, qword ptr [r12 + rbx]
    rcx = t42;

    // 0x18106844d: mov rdi, qword ptr [rdx + r9]
    rdi = v2974;

    // 0x181068469: mov rax, qword ptr [rbp - 0x18]
    rax = v3111;

    // 0x181068482: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4065;

    // 0x181068498: mov rdx, r15
    rdx = v3815;

    // 0x18106849b: xor rdx, rax
    rdx = t43;

    // 0x18106849e: imul rdx, rax
    rdx = t44;

    // 0x1810684a2: mov rcx, rdx
    rcx = v4099;

    // 0x1810684a5: shr rcx, 0x3c
    rcx = t45;

    // 0x1810684a9: mov rsi, rdx
    rsi = v4099;

    // 0x1810684ac: shr rsi, 0x20
    rsi = t46;

    // 0x1810684b0: shr rsi, cl
    rsi = t47;

    // 0x1810684b3: xor rsi, rdx
    rsi = t48;

    // 0x1810684b6: imul rsi, rax
    rsi = t49;

    // 0x1810684ba: xor rsi, r8
    rsi = t50;

    // 0x1810684bd: mov r9, rsi
    r9 = v4139;

    // 0x1810684d1: mov r10, rdi
    r10 = v3999;

    // 0x1810684d4: mov rax, rdi
    rax = v3999;

    // 0x1810684de: mov rcx, rax
    rcx = v4172;

    // 0x1810684e5: mov rdx, rax
    rdx = v4172;

    // 0x1810684fc: mov r8, r10
    r8 = v4161;

    // 0x181068506: mov rcx, r8
    rcx = v4219;

    // 0x18106850d: mov rax, r8
    rax = v4219;

    // 0x18106852f: mov rdi, r10
    rdi = v4161;

    // 0x181068539: mov rcx, rdi
    rcx = v4281;

    // 0x181068540: mov r8, rdi
    r8 = v4281;

    // 0x181068557: mov rbx, rcx
    rbx = v4312;

    // 0x181068575: mov rdi, rcx
    rdi = v4352;

    // 0x181068589: add rdx, r9
    rdx = t51;

    // 0x18106858c: imul rdx, r11
    rdx = t52;

    // 0x181068590: mov r14, qword ptr [rbp - 0x38]
    r14 = v2794;

    // 0x1810685b2: sub rsi, rdx
    rsi = t53;

    // 0x1810685b5: imul rsi, rcx
    rsi = v4414;

    // 0x1810685b9: mov rcx, rbx
    rcx = v4319;

    // 0x1810685cc: mov r8, r10
    r8 = v4161;

    // 0x1810685dd: mov rcx, r8
    rcx = v4459;

    // 0x1810685e4: mov r9, r8
    r9 = v4459;

    // 0x181068617: mov rdi, rcx
    rdi = v4542;

    // 0x181068628: mov r9, r10
    r9 = v4161;

    // 0x181068632: mov rcx, r9
    rcx = v4559;

    // 0x181068639: mov r10, r9
    r10 = v4559;

    // 0x181068643: mov rcx, rdi
    rcx = v4544;

    // 0x18106865d: add rsi, rdx
    rsi = t54;

    // 0x181068660: mov rax, r10
    rax = v4619;

    // 0x181068663: sub rax, rsi
    rax = t55;

    // 0x181068670: add rdi, rax
    rdi = t56;

    // 0x181068677: add rdi, rsi
    rdi = v4637;

    // 0x181068684: mov rax, r15
    rax = v3815;

    // 0x181068687: xor rax, r8
    rax = t57;

    // 0x18106868a: imul rax, r8
    rax = t58;

    // 0x18106868e: mov rcx, rax
    rcx = v4688;

    // 0x181068691: shr rcx, 0x3c
    rcx = t59;

    // 0x181068695: mov rsi, rax
    rsi = v4688;

    // 0x181068698: shr rsi, 0x20
    rsi = t60;

    // 0x18106869c: shr rsi, cl
    rsi = t61;

    // 0x18106869f: xor rsi, rax
    rsi = t62;

    // 0x1810686ac: mov r10, r15
    r10 = v3815;

    // 0x1810686af: mov r13, r15
    r13 = v3815;

    // 0x1810686b2: xor r10, r9
    r10 = t63;

    // 0x1810686b5: imul r10, r9
    r10 = t64;

    // 0x1810686b9: mov rcx, r10
    rcx = v4737;

    // 0x1810686bc: shr rcx, 0x3c
    rcx = t65;

    // 0x1810686c0: mov rax, r10
    rax = v4737;

    // 0x1810686c3: shr rax, 0x20
    rax = t66;

    // 0x1810686c7: shr rax, cl
    rax = t67;

    // 0x1810686ca: imul rsi, r8
    rsi = t68;

    // 0x1810686ce: xor rax, r10
    rax = t69;

    // 0x1810686d1: imul rax, r9
    rax = t70;

    // 0x1810686d5: xor rsi, rax
    rsi = t71;

    // 0x1810686e2: mov r9, r15
    r9 = v3815;

    // 0x1810686e5: xor r9, r8
    r9 = t72;

    // 0x1810686e8: imul r9, r8
    r9 = t73;

    // 0x1810686ec: mov rcx, r9
    rcx = v4799;

    // 0x1810686ef: shr rcx, 0x3c
    rcx = t74;

    // 0x1810686f3: mov r10, r9
    r10 = v4799;

    // 0x1810686f6: shr r10, 0x20
    r10 = t75;

    // 0x1810686fa: shr r10, cl
    r10 = t76;

    // 0x181068707: xor rcx, rsi
    rcx = t77;

    // 0x18106870a: xor r10, r9
    r10 = t78;

    // 0x18106870d: imul r10, r8
    r10 = t79;

    // 0x181068711: xor r10, rax
    r10 = t80;

    // 0x18106871e: xor rsi, r10
    rsi = t81;

    // 0x181068721: or rsi, rcx
    rsi = t82;

    // 0x18106872e: mov r9, r15
    r9 = v3815;

    // 0x181068731: xor r9, r8
    r9 = t83;

    // 0x181068734: imul r9, r8
    r9 = t84;

    // 0x181068738: mov rcx, r9
    rcx = v4882;

    // 0x18106873b: shr rcx, 0x3c
    rcx = t85;

    // 0x18106873f: mov r10, r9
    r10 = v4882;

    // 0x181068742: shr r10, 0x20
    r10 = t86;

    // 0x181068746: shr r10, cl
    r10 = t87;

    // 0x181068749: xor r10, r9
    r10 = t88;

    // 0x18106874c: imul r10, r8
    r10 = t89;

    // 0x181068750: xor r10, rax
    r10 = t90;

    // 0x18106875d: xor rcx, r10
    rcx = t91;

    // 0x181068763: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2895;

    // 0x181068773: sub r10, rdi
    r10 = t92;

    // 0x18106877e: imul r10, r8
    r10 = v4951;

    // 0x181068784: or rcx, rsi
    rcx = t93;

    // 0x181068787: sete bl
    rbx = t94;

    // 0x18106878a: and edx, ebx
    rdx = t95;

    // 0x18106878c: mov r11, rdx
    r11 = v4993;

    // 0x18106879d: mov r9, r15
    r9 = v3815;

    // 0x1810687a0: xor r9, r8
    r9 = t96;

    // 0x1810687a3: imul r9, r8
    r9 = t97;

    // 0x1810687a7: mov rcx, r9
    rcx = v5024;

    // 0x1810687aa: shr rcx, 0x3c
    rcx = t98;

    // 0x1810687ae: mov rdx, r9
    rdx = v5024;

    // 0x1810687b1: shr rdx, 0x20
    rdx = t99;

    // 0x1810687b5: shr rdx, cl
    rdx = t100;

    // 0x1810687b8: xor rdx, r9
    rdx = t101;

    // 0x1810687bb: imul rdx, r8
    rdx = t102;

    // 0x1810687bf: xor rdx, rax
    rdx = t103;

    // 0x1810687c9: mov rcx, rdx
    rcx = v5064;

    // 0x1810687cc: sub rcx, rdi
    rcx = t104;

    // 0x1810687cf: sub rcx, r10
    rcx = t105;

    // 0x1810687dc: add rdx, rcx
    rdx = t106;

    // 0x1810687df: imul rdx, r11
    rdx = t107;

    // 0x181068803: mov rsi, r14
    rsi = v4386;

    // 0x181068809: mov rbx, rax
    rbx = v5147;

    // 0x181068816: mov r9, r15
    r9 = v3815;

    // 0x181068819: xor r9, r8
    r9 = t108;

    // 0x18106881c: imul r9, r8
    r9 = t109;

    // 0x181068820: mov rcx, r9
    rcx = v5162;

    // 0x181068823: shr rcx, 0x3c
    rcx = t110;

    // 0x181068827: mov r11, r9
    r11 = v5162;

    // 0x18106882a: shr r11, 0x20
    r11 = t111;

    // 0x18106882e: shr r11, cl
    r11 = t112;

    // 0x181068831: xor r11, r9
    r11 = t113;

    // 0x181068834: imul r11, r8
    r11 = t114;

    // 0x181068842: mov r14, r15
    r14 = v3815;

    // 0x181068845: xor r14, r8
    r14 = t115;

    // 0x181068848: imul r14, r8
    r14 = t116;

    // 0x18106884c: mov rcx, r14
    rcx = v5213;

    // 0x18106884f: shr rcx, 0x3c
    rcx = t117;

    // 0x181068853: mov r9, r14
    r9 = v5213;

    // 0x181068856: shr r9, 0x20
    r9 = t118;

    // 0x18106885a: shr r9, cl
    r9 = t119;

    // 0x18106885d: xor r9, r14
    r9 = t120;

    // 0x181068860: imul r9, r8
    r9 = t121;

    // 0x181068864: xor r11, r9
    r11 = t122;

    // 0x181068871: xor r8, r11
    r8 = t123;

    // 0x18106887e: xor r15, r14
    r15 = t124;

    // 0x181068881: imul r15, r14
    r15 = t125;

    // 0x181068885: mov rcx, r15
    rcx = v5278;

    // 0x181068888: shr rcx, 0x3c
    rcx = t126;

    // 0x18106888c: mov r11, r15
    r11 = v5278;

    // 0x18106888f: shr r11, 0x20
    r11 = t127;

    // 0x181068893: shr r11, cl
    r11 = t128;

    // 0x181068896: xor r11, r15
    r11 = t129;

    // 0x181068899: imul r11, r14
    r11 = t130;

    // 0x18106889d: xor r11, r9
    r11 = t131;

    // 0x1810688aa: mov r15, r13
    r15 = v4728;

    // 0x1810688ad: xor r15, r14
    r15 = t132;

    // 0x1810688b0: imul r15, r14
    r15 = t133;

    // 0x1810688b4: mov rcx, r15
    rcx = v5336;

    // 0x1810688b7: shr rcx, 0x3c
    rcx = t134;

    // 0x1810688bb: mov r12, r15
    r12 = v5336;

    // 0x1810688be: shr r12, 0x20
    r12 = t135;

    // 0x1810688c2: shr r12, cl
    r12 = t136;

    // 0x1810688cf: xor rcx, r11
    rcx = t137;

    // 0x1810688d2: or rcx, r8
    rcx = t138;

    // 0x1810688d5: xor r12, r15
    r12 = t139;

    // 0x1810688d8: imul r12, r14
    r12 = t140;

    // 0x1810688dc: xor r12, r9
    r12 = t141;

    // 0x1810688e9: xor r14, r12
    r14 = t142;

    // 0x1810688ec: mov rax, rsi
    rax = v5145;

    // 0x1810688fd: lea r8, [r10 + rdx]
    r8 = t143;

    // 0x181068901: add r8, rdi
    r8 = t144;

    // 0x18106890e: sub r11, r8
    r11 = t145;

    // 0x181068919: imul r11, rax
    r11 = v5442;

    // 0x181068920: or r14, rcx
    r14 = t146;

    // 0x181068923: sete r15b
    r15 = t147;

    // 0x181068931: mov rax, r13
    rax = v4728;

    // 0x181068934: xor rax, r14
    rax = t148;

    // 0x181068937: imul rax, r14
    rax = t149;

    // 0x18106893b: mov rcx, rax
    rcx = v5494;

    // 0x18106893e: shr rcx, 0x3c
    rcx = t150;

    // 0x181068942: mov r12, rax
    r12 = v5494;

    // 0x181068945: shr r12, 0x20
    r12 = t151;

    // 0x181068949: shr r12, cl
    r12 = t152;

    // 0x18106894c: and ebx, r15d
    rbx = t153;

    // 0x18106894f: xor r12, rax
    r12 = t154;

    // 0x181068952: imul r12, r14
    r12 = t155;

    // 0x181068956: xor r12, r9
    r12 = t156;

    // 0x181068959: sub r12, rdi
    r12 = t157;

    // 0x18106895c: sub r12, r10
    r12 = t158;

    // 0x18106895f: sub r12, rdx
    r12 = t159;

    // 0x181068962: sub r12, r11
    r12 = t160;

    // 0x18106896f: add rax, r12
    rax = t161;

    // 0x181068972: add r8, qword ptr [rbp - 0x90]
    r8 = t162;

    // 0x181068979: add r8, r11
    r8 = t163;

    // 0x18106897c: mov r11, rbx
    r11 = v5524;

    // 0x18106897f: imul rax, rbx
    rax = t164;

    // 0x18106898d: add r8, rbx
    r8 = t165;

    // 0x181068990: add r8, rax
    r8 = t166;

    // 0x181068993: mov r9, r8
    r9 = v5623;

    // 0x18106899d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4524;

    // 0x1810689a8: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3900;

    // 0x1810689af: sub r13, r8
    r13 = t167;

    // 0x1810689b2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4993;

    // 0x1810689b6: or rcx, qword ptr [rbp - 0x30]
    rcx = t168;

    // 0x1810689ba: mov r10, qword ptr [rbp - 0x20]
    r10 = v5450;

    // 0x1810689be: mov rax, r10
    rax = v5672;

    // 0x1810689c1: or rax, r11
    rax = t169;

    // 0x1810689c4: or rax, rcx
    rax = t170;

    // 0x1810689c7: mov r15, rax
    r15 = v5683;

    // 0x1810689d0: mov al, byte ptr [rbp - 0x50]
    rax = t171;

    // 0x1810689dc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4045;

    // 0x1810689e0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4073;

    // 0x1810689e7: mov rsi, qword ptr [r14 + rdi]
    rsi = v2974;

    // 0x1810689fd: or rdx, r15
    rdx = v5690;

    // 0x181068a04: imul r13, rdx
    r13 = t172;

    // 0x181068a08: add r13, r8
    r13 = t173;

    // 0x181068a0b: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2673;

    // 0x181068a19: mov r13, r8
    r13 = v5786;

    // 0x181068a1c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3933;

    // 0x181068a23: mov rdi, r12
    rdi = v5812;

    // 0x181068a26: mov rax, qword ptr [rbp - 0xe8]
    rax = v3333;

    // 0x181068a2d: imul rdi, rax
    rdi = t174;

    // 0x181068a3b: imul rdx, rdi
    rdx = t175;

    // 0x181068a49: imul r14, rdi
    r14 = t176;

    // 0x181068a4d: add rdx, rax
    rdx = t177;

    // 0x181068a50: mov rdi, r14
    rdi = v5830;

    // 0x181068a53: sub rdi, rax
    rdi = t178;

    // 0x181068a60: mov rax, qword ptr [rbp - 0xf0]
    rax = v3281;

    // 0x181068a67: imul r15, rax
    r15 = t179;

    // 0x181068a6b: add r15, rdi
    r15 = t180;

    // 0x181068a6e: add rdi, rax
    rdi = t181;

    // 0x181068a71: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4399;

    // 0x181068a78: or rsi, qword ptr [rbp - 0x10]
    rsi = v5876;

    // 0x181068a7c: imul r15, rsi
    r15 = v5860;

    // 0x181068a80: add rdx, r15
    rdx = t182;

    // 0x181068a83: sub rdi, r15
    rdi = t183;

    // 0x181068a86: sub r14, r15
    r14 = t184;

    // 0x181068a89: mov r15, rdi
    r15 = v5897;

    // 0x181068a8c: imul r15, rcx
    r15 = t185;

    // 0x181068a90: add rdx, r15
    rdx = t186;

    // 0x181068a93: sub r14, r15
    r14 = t187;

    // 0x181068a96: sub rdi, r15
    rdi = t188;

    // 0x181068a99: imul r14, r10
    r14 = v5927;

    // 0x181068a9d: add rdx, r14
    rdx = t189;

    // 0x181068aa0: sub rdi, r14
    rdi = t190;

    // 0x181068aa3: imul rdi, r11
    rdi = t191;

    // 0x181068aa7: add rdi, rdx
    rdi = t192;

    // 0x181068ab8: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x181068acc: xor rdi, qword ptr [rbp - 0x88]
    rdi = t193;

    // 0x181068ad3: mov r14, rdi
    r14 = v6007;

    // 0x181068ad6: imul r14, r12
    r14 = t194;

    // 0x181068ae4: imul rdx, r14
    rdx = t195;

    // 0x181068af2: imul r15, r14
    r15 = t196;

    // 0x181068af6: add rdx, rdi
    rdx = t197;

    // 0x181068af9: sub r15, rdi
    r15 = t198;

    // 0x181068b06: mov rax, qword ptr [rbp - 0xf8]
    rax = v3307;

    // 0x181068b0d: imul rdi, rax
    rdi = t199;

    // 0x181068b11: add rdi, r15
    rdi = t200;

    // 0x181068b14: add rax, r15
    rax = t201;

    // 0x181068b24: add r14, r15
    r14 = t202;

    // 0x181068b27: imul rdi, rsi
    rdi = v6056;

    // 0x181068b2b: add rdx, rdi
    rdx = t203;

    // 0x181068b2e: sub rax, rdi
    rax = t204;

    // 0x181068b31: sub r14, rdi
    r14 = t205;

    // 0x181068b34: mov rdi, rax
    rdi = v6101;

    // 0x181068b37: imul rdi, rcx
    rdi = t206;

    // 0x181068b3b: sub r14, rdi
    r14 = t207;

    // 0x181068b48: add r15, r14
    r15 = t208;

    // 0x181068b4b: add rdx, rdi
    rdx = t209;

    // 0x181068b4e: sub rax, rdi
    rax = t210;

    // 0x181068b51: imul r15, r10
    r15 = v6133;

    // 0x181068b55: add rdx, r15
    rdx = t211;

    // 0x181068b58: sub rax, r15
    rax = t212;

    // 0x181068b5f: imul rax, r11
    rax = t213;

    // 0x181068b63: add rax, rdx
    rax = t214;

    // 0x181068b97: mov rax, qword ptr [rbp - 0x108]
    rax = v3320;

    // 0x181068b9e: imul r14, rax
    r14 = t215;

    // 0x181068ba2: add r14, qword ptr [rbp - 0x80]
    r14 = t216;

    // 0x181068ba6: imul rdi, r12
    rdi = t217;

    // 0x181068baa: sub r14, rdi
    r14 = t218;

    // 0x181068bad: imul r14, rsi
    r14 = v6255;

    // 0x181068bb1: mov r9, qword ptr [rbp - 0x128]
    r9 = v3031;

    // 0x181068bb8: sub rax, r9
    rax = t219;

    // 0x181068bbb: sub rax, rdi
    rax = t220;

    // 0x181068bbe: sub rax, r14
    rax = t221;

    // 0x181068bcb: add rax, rdx
    rax = t222;

    // 0x181068bdb: mov r15, qword ptr [rbp - 0x68]
    r15 = v3073;

    // 0x181068bdf: sub r15, rdi
    r15 = t223;

    // 0x181068be2: sub r15, r14
    r15 = t224;

    // 0x181068be5: add rdi, rdx
    rdi = t225;

    // 0x181068be8: add rdi, r14
    rdi = t226;

    // 0x181068beb: imul rcx, rax
    rcx = t227;

    // 0x181068bef: sub r15, rcx
    r15 = t228;

    // 0x181068bf2: sub rax, rcx
    rax = t229;

    // 0x181068bf5: add rdi, rcx
    rdi = t230;

    // 0x181068bf8: imul r15, r10
    r15 = v6351;

    // 0x181068bfc: sub rax, r15
    rax = t231;

    // 0x181068bff: add rdi, r15
    rdi = t232;

    // 0x181068c02: imul rax, r11
    rax = t233;

    // 0x181068c06: add rdi, rax
    rdi = t234;

    // 0x181068c10: mov rax, qword ptr [rbp - 0x120]
    rax = v3346;

    // 0x181068c17: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4161;

    // 0x181068c1e: sub rax, rcx
    rax = t235;

    // 0x181068c21: mov r11, qword ptr [rbp - 0x50]
    r11 = v5756;

    // 0x181068c25: imul rax, r11
    rax = t236;

    // 0x181068c29: add rax, rcx
    rax = t237;

    // 0x181068c33: mov r8, r13
    r8 = v5810;

    // 0x181068c36: mov r9, qword ptr [rbp - 0x140]
    r9 = v3398;

    // 0x181068c3d: mov rax, r9
    rax = v6457;

    // 0x181068c4b: mov r14, r12
    r14 = v5812;

    // 0x181068c4e: imul rbx, r12
    rbx = t238;

    // 0x181068c5c: imul rdi, r12
    rdi = t239;

    // 0x181068c60: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x181068c64: imul r14, r13
    r14 = t240;

    // 0x181068c72: imul r15, r14
    r15 = t241;

    // 0x181068c76: add r15, r13
    r15 = t242;

    // 0x181068c91: imul r12, r14
    r12 = t243;

    // 0x181068c95: add r13, r12
    r13 = t244;

    // 0x181068c98: imul r13, rsi
    r13 = v6517;

    // 0x181068c9c: add r15, r13
    r15 = t245;

    // 0x181068c9f: sub r12, r13
    r12 = t246;

    // 0x181068ca2: mov r10, qword ptr [rbp - 0x48]
    r10 = v5683;

    // 0x181068ca6: imul r12, r10
    r12 = t247;

    // 0x181068caa: add r12, r15
    r12 = t248;

    // 0x181068cd5: mov r12, qword ptr [rbp - 0x88]
    r12 = v3385;

    // 0x181068cdc: xor r15, r12
    r15 = t249;

    // 0x181068cdf: mov r13, qword ptr [rbp - 0x148]
    r13 = v3359;

    // 0x181068ce6: sub r13, r15
    r13 = t250;

    // 0x181068cf1: or r14, qword ptr [rbp - 0x28]
    r14 = v5607;

    // 0x181068cf5: imul r14, r13
    r14 = t251;

    // 0x181068cf9: add r14, r15
    r14 = t252;

    // 0x181068d03: mov r14, qword ptr [rbp - 0x150]
    r14 = v3372;

    // 0x181068d0a: mov r15, qword ptr [rbp - 0x138]
    r15 = v3885;

    // 0x181068d11: sub r14, r15
    r14 = t253;

    // 0x181068d14: imul r14, r11
    r14 = t254;

    // 0x181068d18: add r14, r15
    r14 = t255;

    // 0x181068d22: mov r14, qword ptr [rbp - 0x68]
    r14 = v3073;

    // 0x181068d26: mov r15, qword ptr [rbp - 0x58]
    r15 = v3942;

    // 0x181068d2a: sub r14, r15
    r14 = t256;

    // 0x181068d2d: add rdx, r15
    rdx = t257;

    // 0x181068d30: mov r15, qword ptr [rbp - 0x130]
    r15 = v3980;

    // 0x181068d37: imul r15, rsi
    r15 = v6711;

    // 0x181068d3b: sub r14, r15
    r14 = t258;

    // 0x181068d3e: add rdx, r15
    rdx = t259;

    // 0x181068d41: imul r14, r10
    r14 = t260;

    // 0x181068d45: add rdx, r14
    rdx = t261;

    // 0x181068d4f: mov rdx, r12
    rdx = v6598;

    // 0x181068d52: mov r14, qword ptr [rbp - 0x60]
    r14 = v3915;

    // 0x181068d56: sub rdx, r14
    rdx = t262;

    // 0x181068d59: imul rdx, r11
    rdx = t263;

    // 0x181068d5d: add rdx, r14
    rdx = t264;

    // 0x181068d67: mov r12, r8
    r12 = v6455;

    // 0x181068d78: add rdx, r9
    rdx = v6457;

    // 0x181068d97: add r11, r14
    r11 = v6815;

    // 0x181068d9e: add rdx, r11
    rdx = v6827;

    // 0x181068da1: sub r14, r11
    r14 = v6815;

    // 0x181068da8: add r14, rdx
    r14 = v6831;

    // 0x181068db2: mov r11, qword ptr [rbp - 0x90]
    r11 = v3266;

    // 0x181068db9: mov r9, qword ptr [rbp - 0x110]
    r9 = v4139;

    // 0x181068dc0: lea rax, [r11 + r9]
    rax = t265;

    // 0x181068dc4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5725;

    // 0x181068dc8: sub rcx, rax
    rcx = t266;

    // 0x181068dd5: add rdx, rcx
    rdx = t267;

    // 0x181068dd8: imul rdx, rsi
    rdx = v6888;

    // 0x181068ddc: mov r14, rsi
    r14 = v5878;

    // 0x181068ddf: add r9, rdx
    r9 = t268;

    // 0x181068de2: mov r10, r9
    r10 = v6902;

    // 0x181068def: sub r9, r10
    r9 = t269;

    // 0x181068df2: add rdx, rax
    rdx = t270;

    // 0x181068df5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4959;

    // 0x181068df9: imul r9, rcx
    r9 = v6914;

    // 0x181068dfd: add rdx, r9
    rdx = t271;

    // 0x181068e0a: sub rax, rdx
    rax = t272;

    // 0x181068e17: add r9, rdx
    r9 = t273;

    // 0x181068e1a: mov r10, qword ptr [rbp - 0x40]
    r10 = v4993;

    // 0x181068e1e: imul rax, r10
    rax = t274;

    // 0x181068e22: add r9, rax
    r9 = t275;

    // 0x181068e3a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5064;

    // 0x181068e41: add rdx, r11
    rdx = t276;

    // 0x181068e44: mov r9, r11
    r9 = v6870;

    // 0x181068e47: sub rdx, rax
    rdx = t277;

    // 0x181068e4a: mov rsi, rdx
    rsi = v7010;

    // 0x181068e57: add rdx, rsi
    rdx = t278;

    // 0x181068e67: imul rdx, r10
    rdx = t279;

    // 0x181068e6b: add rsi, rdx
    rsi = t280;

    // 0x181068e8b: mov r11, qword ptr [rbp - 0x158]
    r11 = v3294;

    // 0x181068e92: mov rsi, r9
    rsi = v7008;

    // 0x181068ea5: add rdx, rax
    rdx = v7091;

    // 0x181068eb9: add rax, rdi
    rax = t281;

    // 0x181068ebc: imul rax, r14
    rax = v7120;

    // 0x181068ec0: sub rdi, rax
    rdi = t282;

    // 0x181068ecd: add rdx, rdi
    rdx = t283;

    // 0x181068ed0: imul rdx, rcx
    rdx = v7142;

    // 0x181068ed4: sub rdi, rdx
    rdi = t284;

    // 0x181068ee1: add rsi, rdi
    rsi = t285;

    // 0x181068ee4: imul rsi, r10
    rsi = t286;

    // 0x181068ee8: sub rdi, rsi
    rdi = t287;

    // 0x181068ef5: add r9, rdi
    r9 = t288;

    // 0x181068ef8: imul r9, qword ptr [rbp - 0x20]
    r9 = v7186;

    // 0x181068efd: sub rdi, r9
    rdi = t289;

    // 0x181068f0a: add r10, rdi
    r10 = t290;

    // 0x181068f0d: imul r10, qword ptr [rbp - 0x28]
    r10 = t291;

    // 0x181068f12: add rbx, r11
    rbx = t292;

    // 0x181068f15: add rbx, rax
    rbx = t293;

    // 0x181068f18: add rbx, rdx
    rbx = t294;

    // 0x181068f1b: add rbx, rsi
    rbx = t295;

    // 0x181068f1e: add rbx, r9
    rbx = t296;

    // 0x181068f21: add rbx, r10
    rbx = t297;

    // 0x181068f24: add rbx, qword ptr [rbp - 0xc8]
    rbx = t298;

    // 0x181068f35: add rax, rbx
    rax = t299;

    // 0x181068f3f: pop rbp
    rbp = v2057;

    // 0x1803e9374: mov rsp, r12
    rsp = v6791;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5778;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5967;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6192;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6399;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6436;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6637;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6672;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6737;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6772;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6851;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019740c: mov rsi, r9
    rsi = v7340;

    // 0x18019740f: mov ebx, ecx
    rbx = t300;

    // 0x18019741b: imul r9, rax
    r9 = t301;

    // 0x18019741f: mov r13, r9
    r13 = v7489;

    // 0x180197422: shr r13, 0x20
    r13 = t302;

    // 0x180197426: mov rcx, r9
    rcx = v7489;

    // 0x180197429: shr rcx, 0x3c
    rcx = t303;

    // 0x18019742d: shr r13, cl
    r13 = t304;

    // 0x180197430: mov rdi, rdx
    rdi = v7328;

    // 0x180197433: xor r13, r9
    r13 = t305;

    // 0x180197436: imul r13, rax
    r13 = t306;

    // 0x18019743a: xor r13, rsi
    r13 = t307;

    // 0x180197447: imul rax, r13
    rax = t308;

    // 0x180197455: xor r9, rsi
    r9 = t309;

    // 0x180197458: xor r9, rax
    r9 = t310;

    // 0x18019745b: imul ecx, r13d, 0xe5d38c97
    rcx = t311;

    // 0x180197462: xor ecx, 0xd09128d4
    rcx = t312;

    // 0x180197472: imul rax, r13
    rax = t313;

    // 0x18019747d: sub r10, rax
    r10 = t314;

    // 0x180197480: lea r15, [rsp + 0x20]
    r15 = 0x7fff001fedb0;

    // 0x180197485: mov rdx, r8
    rdx = v7318;

    // 0x180197488: mov r8, r15
    r8 = v7589;

    // 0x18019748b: call r10
    rsp = 0x7fff001fed88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t322;
    *(uint8_t*)0x7fff001fee7e = t323;
    *(uint8_t*)0x7fff001fee7d = t324;
    *(uint8_t*)0x7fff001fee7c = t325;
    *(uint8_t*)0x7fff001fee7b = t326;
    *(uint8_t*)0x7fff001fee7a = t327;
    *(uint8_t*)0x7fff001fee79 = t328;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t329;
    *(uint8_t*)0x7fff001fee26 = t330;
    *(uint8_t*)0x7fff001fee25 = t331;
    *(uint8_t*)0x7fff001fee24 = t332;
    *(uint8_t*)0x7fff001fee23 = t333;
    *(uint8_t*)0x7fff001fee22 = t334;
    *(uint8_t*)0x7fff001fee21 = t335;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t336;
    *(uint8_t*)0x7fff001feebe = t337;
    *(uint8_t*)0x7fff001feebd = t338;
    *(uint8_t*)0x7fff001feebc = t339;
    *(uint8_t*)0x7fff001feebb = t340;
    *(uint8_t*)0x7fff001feeba = t341;
    *(uint8_t*)0x7fff001feeb9 = t342;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t343;
    *(uint8_t*)0x7fff001feec6 = t344;
    *(uint8_t*)0x7fff001feec5 = t345;
    *(uint8_t*)0x7fff001feec4 = t346;
    *(uint8_t*)0x7fff001feec3 = t347;
    *(uint8_t*)0x7fff001feec2 = t348;
    *(uint8_t*)0x7fff001feec1 = t349;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t350;
    *(uint8_t*)0x7fff001feee6 = t351;
    *(uint8_t*)0x7fff001feee5 = t352;
    *(uint8_t*)0x7fff001feee4 = t353;
    *(uint8_t*)0x7fff001feee3 = t354;
    *(uint8_t*)0x7fff001feee2 = t355;
    *(uint8_t*)0x7fff001feee1 = t356;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t357;
    *(uint8_t*)0x7fff001feefe = t358;
    *(uint8_t*)0x7fff001feefd = t359;
    *(uint8_t*)0x7fff001feefc = t360;
    *(uint8_t*)0x7fff001feefb = t361;
    *(uint8_t*)0x7fff001feefa = t362;
    *(uint8_t*)0x7fff001feef9 = t363;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t364;
    *(uint8_t*)0x7fff001fef0e = t365;
    *(uint8_t*)0x7fff001fef0d = t366;
    *(uint8_t*)0x7fff001fef0c = t367;
    *(uint8_t*)0x7fff001fef0b = t368;
    *(uint8_t*)0x7fff001fef0a = t369;
    *(uint8_t*)0x7fff001fef09 = t370;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t371;
    *(uint8_t*)0x7fff001fef36 = t372;
    *(uint8_t*)0x7fff001fef35 = t373;
    *(uint8_t*)0x7fff001fef34 = t374;
    *(uint8_t*)0x7fff001fef33 = t375;
    *(uint8_t*)0x7fff001fef32 = t376;
    *(uint8_t*)0x7fff001fef31 = t377;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t385;
    *(uint8_t*)0x7fff001fef7e = t386;
    *(uint8_t*)0x7fff001fef7d = t387;
    *(uint8_t*)0x7fff001fef7c = t388;
    *(uint8_t*)0x7fff001fef7b = t389;
    *(uint8_t*)0x7fff001fef7a = t390;
    *(uint8_t*)0x7fff001fef79 = t391;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t392;
    *(uint8_t*)0x7fff001fefbe = t393;
    *(uint8_t*)0x7fff001fefbd = t394;
    *(uint8_t*)0x7fff001fefbc = t395;
    *(uint8_t*)0x7fff001fefbb = t396;
    *(uint8_t*)0x7fff001fefba = t397;
    *(uint8_t*)0x7fff001fefb9 = t398;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d017f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181636e36: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181636e47: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181068055: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181068082: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1810680a7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x98;

    // 0x1810680c5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x395cc5aa23c166cc;

    // 0x1810680cf: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2895;

    // 0x1810680df: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9632cae4d942c0d0;

    // 0x1810680e6: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1810680f3: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9632cae4d942c0cf;

    // 0x1810680f6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xe4;
    *(uint8_t*)0x7fff001fedfe = 0x61;
    *(uint8_t*)0x7fff001fedfd = 0xa2;
    *(uint8_t*)0x7fff001fedfc = 0xda;
    *(uint8_t*)0x7fff001fedfb = 0xc2;
    *(uint8_t*)0x7fff001fedfa = 0xca;
    *(uint8_t*)0x7fff001fedf9 = 0x3b;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x181068141: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x97;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0xc7;
    *(uint8_t*)0x7fff001fed1c = 0x8b;
    *(uint8_t*)0x7fff001fed1b = 0x9f;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0xb1;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x18106814b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x97;
    *(uint8_t*)0x7fff001fed0e = 0x1;
    *(uint8_t*)0x7fff001fed0d = 0x47;
    *(uint8_t*)0x7fff001fed0c = 0x8a;
    *(uint8_t*)0x7fff001fed0b = 0x9f;
    *(uint8_t*)0x7fff001fed0a = 0x93;
    *(uint8_t*)0x7fff001fed09 = 0xa1;
    *(uint64_t*)0x7fff001fed08 = v3031;

    // 0x18106815f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xb6;
    *(uint8_t*)0x7fff001fedb6 = 0x25;
    *(uint8_t*)0x7fff001fedb5 = 0xc2;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0xf4;
    *(uint8_t*)0x7fff001fedb2 = 0xeb;
    *(uint8_t*)0x7fff001fedb1 = 0x71;
    *(uint64_t*)0x7fff001fedb0 = v3052;

    // 0x18106816e: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xb6;
    *(uint8_t*)0x7fff001fedce = 0x26;
    *(uint8_t*)0x7fff001fedcd = 0x22;
    *(uint8_t*)0x7fff001fedcc = 0x3d;
    *(uint8_t*)0x7fff001fedcb = 0xf4;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0x75;
    *(uint64_t*)0x7fff001fedc8 = v3073;

    // 0x18106817f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2a8;

    // 0x181068193: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3130;

    // 0x1810681a1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3158;

    // 0x1810681af: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2b0;

    // 0x1810681ca: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3224;

    // 0x1810681da: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x1db9e6cf000;

    // 0x1810681e5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0xb1;
    *(uint8_t*)0x7fff001feda5 = 0x40;
    *(uint8_t*)0x7fff001feda4 = 0xa4;
    *(uint8_t*)0x7fff001feda3 = 0x3;
    *(uint8_t*)0x7fff001feda2 = 0xf6;
    *(uint8_t*)0x7fff001feda1 = 0xe7;
    *(uint64_t*)0x7fff001feda0 = v3266;

    // 0x1810681f6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t399;
    *(uint8_t*)0x7fff001fed46 = t400;
    *(uint8_t*)0x7fff001fed45 = t401;
    *(uint8_t*)0x7fff001fed44 = t402;
    *(uint8_t*)0x7fff001fed43 = t403;
    *(uint8_t*)0x7fff001fed42 = t404;
    *(uint8_t*)0x7fff001fed41 = t405;
    *(uint64_t*)0x7fff001fed40 = v3281;

    // 0x181068202: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3294;

    // 0x18106820e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t406;
    *(uint8_t*)0x7fff001fed3e = t407;
    *(uint8_t*)0x7fff001fed3d = t408;
    *(uint8_t*)0x7fff001fed3c = t409;
    *(uint8_t*)0x7fff001fed3b = t410;
    *(uint8_t*)0x7fff001fed3a = t411;
    *(uint8_t*)0x7fff001fed39 = t412;
    *(uint64_t*)0x7fff001fed38 = v3307;

    // 0x18106821d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t413;
    *(uint8_t*)0x7fff001fed2e = t414;
    *(uint8_t*)0x7fff001fed2d = t415;
    *(uint8_t*)0x7fff001fed2c = t416;
    *(uint8_t*)0x7fff001fed2b = t417;
    *(uint8_t*)0x7fff001fed2a = t418;
    *(uint8_t*)0x7fff001fed29 = t419;
    *(uint64_t*)0x7fff001fed28 = v3320;

    // 0x18106822c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t420;
    *(uint8_t*)0x7fff001fed4e = t421;
    *(uint8_t*)0x7fff001fed4d = t422;
    *(uint8_t*)0x7fff001fed4c = t423;
    *(uint8_t*)0x7fff001fed4b = t424;
    *(uint8_t*)0x7fff001fed4a = t425;
    *(uint8_t*)0x7fff001fed49 = t426;
    *(uint64_t*)0x7fff001fed48 = v3333;

    // 0x18106823b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t427;
    *(uint8_t*)0x7fff001fed16 = t428;
    *(uint8_t*)0x7fff001fed15 = t429;
    *(uint8_t*)0x7fff001fed14 = t430;
    *(uint8_t*)0x7fff001fed13 = t431;
    *(uint8_t*)0x7fff001fed12 = t432;
    *(uint8_t*)0x7fff001fed11 = t433;
    *(uint64_t*)0x7fff001fed10 = v3346;

    // 0x18106824a: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t434;
    *(uint8_t*)0x7fff001fecee = t435;
    *(uint8_t*)0x7fff001feced = t436;
    *(uint8_t*)0x7fff001fecec = t437;
    *(uint8_t*)0x7fff001feceb = t438;
    *(uint8_t*)0x7fff001fecea = t439;
    *(uint8_t*)0x7fff001fece9 = t440;
    *(uint64_t*)0x7fff001fece8 = v3359;

    // 0x181068259: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t441;
    *(uint8_t*)0x7fff001fece6 = t442;
    *(uint8_t*)0x7fff001fece5 = t443;
    *(uint8_t*)0x7fff001fece4 = t444;
    *(uint8_t*)0x7fff001fece3 = t445;
    *(uint8_t*)0x7fff001fece2 = t446;
    *(uint8_t*)0x7fff001fece1 = t447;
    *(uint64_t*)0x7fff001fece0 = v3372;

    // 0x181068268: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t448;
    *(uint8_t*)0x7fff001fedae = t449;
    *(uint8_t*)0x7fff001fedad = t450;
    *(uint8_t*)0x7fff001fedac = t451;
    *(uint8_t*)0x7fff001fedab = t452;
    *(uint8_t*)0x7fff001fedaa = t453;
    *(uint8_t*)0x7fff001feda9 = t454;
    *(uint64_t*)0x7fff001feda8 = v3385;

    // 0x181068277: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3398;

    // 0x18106827e: mov qword ptr [rdi + rax], r15
    *(uint8_t*)0x7fff001fedc7 = 0x5b;
    *(uint8_t*)0x7fff001fedc6 = 0x1a;
    *(uint8_t*)0x7fff001fedc5 = 0xfb;
    *(uint8_t*)0x7fff001fedc4 = 0x1b;
    *(uint8_t*)0x7fff001fedc3 = 0x5e;
    *(uint8_t*)0x7fff001fedc2 = 0x6;
    *(uint8_t*)0x7fff001fedc1 = 0x72;
    *(uint64_t*)0x7fff001fedc0 = v2974;

    // 0x181068296: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3009;

    // 0x18106829e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3461;

    // 0x1810682b6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2c0;

    // 0x1810682b9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3111;

    // 0x1810682c9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1810682e4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2c8;

    // 0x1810683ea: cmp r11, rax
    *(bytes<0>*)<sym> = t455;

    // 0x1810683f9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x5b;
    *(uint8_t*)0x7fff001fecfe = 0x1a;
    *(uint8_t*)0x7fff001fecfd = 0xfb;
    *(uint8_t*)0x7fff001fecfc = 0x1b;
    *(uint8_t*)0x7fff001fecfb = 0x5e;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0x72;
    *(uint64_t*)0x7fff001fecf8 = v3885;

    // 0x181068408: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5b;
    *(uint8_t*)0x7fff001fed66 = 0x1a;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0x1b;
    *(uint8_t*)0x7fff001fed63 = 0x5e;
    *(uint8_t*)0x7fff001fed62 = 0x6;
    *(uint8_t*)0x7fff001fed61 = 0x72;
    *(uint64_t*)0x7fff001fed60 = v3900;

    // 0x181068417: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x5b;
    *(uint8_t*)0x7fff001fedd6 = 0x1a;
    *(uint8_t*)0x7fff001fedd5 = 0xfb;
    *(uint8_t*)0x7fff001fedd4 = 0x1b;
    *(uint8_t*)0x7fff001fedd3 = 0x5e;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0x72;
    *(uint64_t*)0x7fff001fedd0 = v3915;

    // 0x181068423: and ecx, edi
    *(bytes<0>*)<sym> = t456;

    // 0x181068430: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t457;
    *(uint8_t*)0x7fff001fed8e = t458;
    *(uint8_t*)0x7fff001fed8d = t459;
    *(uint8_t*)0x7fff001fed8c = t460;
    *(uint8_t*)0x7fff001fed8b = t461;
    *(uint8_t*)0x7fff001fed8a = t462;
    *(uint8_t*)0x7fff001fed89 = t463;
    *(uint64_t*)0x7fff001fed88 = v3933;

    // 0x181068437: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t464;
    *(uint8_t*)0x7fff001fedde = t465;
    *(uint8_t*)0x7fff001feddd = t466;
    *(uint8_t*)0x7fff001feddc = t467;
    *(uint8_t*)0x7fff001feddb = t468;
    *(uint8_t*)0x7fff001fedda = t469;
    *(uint8_t*)0x7fff001fedd9 = t470;
    *(uint64_t*)0x7fff001fedd8 = v3942;

    // 0x181068446: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t471;
    *(uint8_t*)0x7fff001fed06 = t472;
    *(uint8_t*)0x7fff001fed05 = t473;
    *(uint8_t*)0x7fff001fed04 = t474;
    *(uint8_t*)0x7fff001fed03 = t475;
    *(uint8_t*)0x7fff001fed02 = t476;
    *(uint8_t*)0x7fff001fed01 = t477;
    *(uint64_t*)0x7fff001fed00 = v3980;

    // 0x181068466: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1db9e6cf000;

    // 0x181068477: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4045;

    // 0x181068487: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x75;
    *(uint8_t*)0x7fff001fed76 = 0xb9;
    *(uint8_t*)0x7fff001fed75 = 0x8;
    *(uint8_t*)0x7fff001fed74 = 0x23;
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0xb2;
    *(uint8_t*)0x7fff001fed71 = 0xfa;
    *(uint64_t*)0x7fff001fed70 = v4073;

    // 0x1810684c0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t478;
    *(uint8_t*)0x7fff001fed26 = t479;
    *(uint8_t*)0x7fff001fed25 = t480;
    *(uint8_t*)0x7fff001fed24 = t481;
    *(uint8_t*)0x7fff001fed23 = t482;
    *(uint8_t*)0x7fff001fed22 = t483;
    *(uint8_t*)0x7fff001fed21 = t484;
    *(uint64_t*)0x7fff001fed20 = v4139;

    // 0x18106855a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4312;

    // 0x181068578: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x18;
    *(uint8_t*)0x7fff001fed96 = 0xa6;
    *(uint8_t*)0x7fff001fed95 = 0x82;
    *(uint8_t*)0x7fff001fed94 = 0x25;
    *(uint8_t*)0x7fff001fed93 = 0x3b;
    *(uint8_t*)0x7fff001fed92 = 0xf;
    *(uint8_t*)0x7fff001fed91 = 0xf1;
    *(uint64_t*)0x7fff001fed90 = v4352;

    // 0x1810685a1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4399;

    // 0x1810685cf: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x5b;
    *(uint8_t*)0x7fff001fed5e = 0x1a;
    *(uint8_t*)0x7fff001fed5d = 0xfb;
    *(uint8_t*)0x7fff001fed5c = 0x1b;
    *(uint8_t*)0x7fff001fed5b = 0x5e;
    *(uint8_t*)0x7fff001fed5a = 0x6;
    *(uint8_t*)0x7fff001fed59 = 0x72;
    *(uint64_t*)0x7fff001fed58 = v4161;

    // 0x18106860d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xe1;
    *(uint8_t*)0x7fff001fed9e = 0x4c;
    *(uint8_t*)0x7fff001fed9d = 0xf3;
    *(uint8_t*)0x7fff001fed9c = 0xcb;
    *(uint8_t*)0x7fff001fed9b = 0x9;
    *(uint8_t*)0x7fff001fed9a = 0xf9;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v4524;

    // 0x181068648: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4590;

    // 0x181068656: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x1b;
    *(uint8_t*)0x7fff001fed36 = 0x94;
    *(uint8_t*)0x7fff001fed35 = 0x38;
    *(uint8_t*)0x7fff001fed34 = 0x58;
    *(uint8_t*)0x7fff001fed33 = 0xd9;
    *(uint8_t*)0x7fff001fed32 = 0xce;
    *(uint8_t*)0x7fff001fed31 = 0xad;
    *(uint64_t*)0x7fff001fed30 = v4619;

    // 0x18106877a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4959;

    // 0x18106878a: and edx, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x18106878f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t486;
    *(uint8_t*)0x7fff001fedf6 = t487;
    *(uint8_t*)0x7fff001fedf5 = t488;
    *(uint8_t*)0x7fff001fedf4 = t489;
    *(uint8_t*)0x7fff001fedf3 = t490;
    *(uint8_t*)0x7fff001fedf2 = t491;
    *(uint8_t*)0x7fff001fedf1 = t492;
    *(uint64_t*)0x7fff001fedf0 = v4993;

    // 0x1810687c2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v5064;

    // 0x1810687ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4b3cb1f89b296df;

    // 0x1810687f0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181068800: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4b3cb1f89b296e0;

    // 0x1810688f3: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xae;

    // 0x181068915: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5450;

    // 0x18106894c: and ebx, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x181068996: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t501;
    *(uint8_t*)0x7fff001fed6e = t502;
    *(uint8_t*)0x7fff001fed6d = t503;
    *(uint8_t*)0x7fff001fed6c = t504;
    *(uint8_t*)0x7fff001fed6b = t505;
    *(uint8_t*)0x7fff001fed6a = t506;
    *(uint8_t*)0x7fff001fed69 = t507;
    *(uint64_t*)0x7fff001fed68 = v5623;

    // 0x1810689ca: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t508;
    *(uint8_t*)0x7fff001fedee = t509;
    *(uint8_t*)0x7fff001feded = t510;
    *(uint8_t*)0x7fff001fedec = t511;
    *(uint8_t*)0x7fff001fedeb = t512;
    *(uint8_t*)0x7fff001fedea = t513;
    *(uint8_t*)0x7fff001fede9 = t514;
    *(uint64_t*)0x7fff001fede8 = v5683;

    // 0x1810689eb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x5b;
    *(uint8_t*)0x7fff001fee1e = 0x1a;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0x1b;
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0x6;
    *(uint8_t*)0x7fff001fee19 = 0x72;
    *(uint64_t*)0x7fff001fee18 = v5725;

    // 0x181068a00: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t515;
    *(uint8_t*)0x7fff001fede6 = t516;
    *(uint8_t*)0x7fff001fede5 = t517;
    *(uint8_t*)0x7fff001fede4 = t518;
    *(uint8_t*)0x7fff001fede3 = t519;
    *(uint8_t*)0x7fff001fede2 = t520;
    *(uint8_t*)0x7fff001fede1 = t521;
    *(uint64_t*)0x7fff001fede0 = v5756;

    // 0x181068a12: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t522;
    *(uint8_t*)0x7fff001fee46 = t523;
    *(uint8_t*)0x7fff001fee45 = t524;
    *(uint8_t*)0x7fff001fee44 = t525;
    *(uint8_t*)0x7fff001fee43 = t526;
    *(uint8_t*)0x7fff001fee42 = t527;
    *(uint8_t*)0x7fff001fee41 = t528;
    *(uint64_t*)0x7fff001fee40 = v5631;

    // 0x181068a15: mov qword ptr [r8 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t529;
    *(uint8_t*)0x7fff001fee4e = t530;
    *(uint8_t*)0x7fff001fee4d = t531;
    *(uint8_t*)0x7fff001fee4c = t532;
    *(uint8_t*)0x7fff001fee4b = t533;
    *(uint8_t*)0x7fff001fee4a = t534;
    *(uint8_t*)0x7fff001fee49 = t535;
    *(uint64_t*)0x7fff001fee48 = v5778;

    // 0x181068aaa: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t536;
    *(uint8_t*)0x7fff001fee7e = t537;
    *(uint8_t*)0x7fff001fee7d = t538;
    *(uint8_t*)0x7fff001fee7c = t539;
    *(uint8_t*)0x7fff001fee7b = t540;
    *(uint8_t*)0x7fff001fee7a = t541;
    *(uint8_t*)0x7fff001fee79 = t542;
    *(uint64_t*)0x7fff001fee78 = v5967;

    // 0x181068b5b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t543;
    *(uint8_t*)0x7fff001fee0e = t544;
    *(uint8_t*)0x7fff001fee0d = t545;
    *(uint8_t*)0x7fff001fee0c = t546;
    *(uint8_t*)0x7fff001fee0b = t547;
    *(uint8_t*)0x7fff001fee0a = t548;
    *(uint8_t*)0x7fff001fee09 = t549;
    *(uint64_t*)0x7fff001fee08 = v5607;

    // 0x181068b66: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t550;
    *(uint8_t*)0x7fff001feebe = t551;
    *(uint8_t*)0x7fff001feebd = t552;
    *(uint8_t*)0x7fff001feebc = t553;
    *(uint8_t*)0x7fff001feebb = t554;
    *(uint8_t*)0x7fff001feeba = t555;
    *(uint8_t*)0x7fff001feeb9 = t556;
    *(uint64_t*)0x7fff001feeb8 = v6192;

    // 0x181068c09: mov qword ptr [r13 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t557;
    *(uint8_t*)0x7fff001feec6 = t558;
    *(uint8_t*)0x7fff001feec5 = t559;
    *(uint8_t*)0x7fff001feec4 = t560;
    *(uint8_t*)0x7fff001feec3 = t561;
    *(uint8_t*)0x7fff001feec2 = t562;
    *(uint8_t*)0x7fff001feec1 = t563;
    *(uint64_t*)0x7fff001feec0 = v6399;

    // 0x181068c2c: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t564;
    *(uint8_t*)0x7fff001feefe = t565;
    *(uint8_t*)0x7fff001feefd = t566;
    *(uint8_t*)0x7fff001feefc = t567;
    *(uint8_t*)0x7fff001feefb = t568;
    *(uint8_t*)0x7fff001feefa = t569;
    *(uint8_t*)0x7fff001feef9 = t570;
    *(uint64_t*)0x7fff001feef8 = v6436;

    // 0x181068cad: mov qword ptr [r8 + 0xc0], r12
    *(uint8_t*)0x7fff001fef07 = t571;
    *(uint8_t*)0x7fff001fef06 = t572;
    *(uint8_t*)0x7fff001fef05 = t573;
    *(uint8_t*)0x7fff001fef04 = t574;
    *(uint8_t*)0x7fff001fef03 = t575;
    *(uint8_t*)0x7fff001fef02 = t576;
    *(uint8_t*)0x7fff001fef01 = t577;
    *(uint64_t*)0x7fff001fef00 = v6551;

    // 0x181068cfc: mov qword ptr [r8 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t578;
    *(uint8_t*)0x7fff001fef0e = t579;
    *(uint8_t*)0x7fff001fef0d = t580;
    *(uint8_t*)0x7fff001fef0c = t581;
    *(uint8_t*)0x7fff001fef0b = t582;
    *(uint8_t*)0x7fff001fef0a = t583;
    *(uint8_t*)0x7fff001fef09 = t584;
    *(uint64_t*)0x7fff001fef08 = v6637;

    // 0x181068d1b: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v6672;

    // 0x181068d48: mov qword ptr [r8 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t592;
    *(uint8_t*)0x7fff001fef3e = t593;
    *(uint8_t*)0x7fff001fef3d = t594;
    *(uint8_t*)0x7fff001fef3c = t595;
    *(uint8_t*)0x7fff001fef3b = t596;
    *(uint8_t*)0x7fff001fef3a = t597;
    *(uint8_t*)0x7fff001fef39 = t598;
    *(uint64_t*)0x7fff001fef38 = v6737;

    // 0x181068d60: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t599;
    *(uint8_t*)0x7fff001fef66 = t600;
    *(uint8_t*)0x7fff001fef65 = t601;
    *(uint8_t*)0x7fff001fef64 = t602;
    *(uint8_t*)0x7fff001fef63 = t603;
    *(uint8_t*)0x7fff001fef62 = t604;
    *(uint8_t*)0x7fff001fef61 = t605;
    *(uint64_t*)0x7fff001fef60 = v6772;

    // 0x181068dab: mov qword ptr [r8 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6851;

    // 0x181068e25: mov qword ptr [r8 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t606;
    *(uint8_t*)0x7fff001fefde = t607;
    *(uint8_t*)0x7fff001fefdd = t608;
    *(uint8_t*)0x7fff001fefdc = t609;
    *(uint8_t*)0x7fff001fefdb = t610;
    *(uint8_t*)0x7fff001fefda = t611;
    *(uint8_t*)0x7fff001fefd9 = t612;
    *(uint64_t*)0x7fff001fefd8 = v6970;

    // 0x181068e6e: mov qword ptr [r8 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t613;
    *(uint8_t*)0x7fff001fefe6 = t614;
    *(uint8_t*)0x7fff001fefe5 = t615;
    *(uint8_t*)0x7fff001fefe4 = t616;
    *(uint8_t*)0x7fff001fefe3 = t617;
    *(uint8_t*)0x7fff001fefe2 = t618;
    *(uint8_t*)0x7fff001fefe1 = t619;
    *(uint64_t*)0x7fff001fefe0 = v7044;

    // 0x181068ea8: mov qword ptr [r8 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7099;

    // 0x1803e9377: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x1803e937c;

    // 0x1803e9384: call 0x1801973fa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x1803e9389;

    // 0x1801973fa: push r15
    *(uint8_t*)0x7fff001feff7 = t620;
    *(uint8_t*)0x7fff001feff6 = t621;
    *(uint8_t*)0x7fff001feff5 = t622;
    *(uint8_t*)0x7fff001feff4 = t623;
    *(uint8_t*)0x7fff001feff3 = t624;
    *(uint8_t*)0x7fff001feff2 = t625;
    *(uint8_t*)0x7fff001feff1 = t626;
    *(uint64_t*)0x7fff001feff0 = v7334;

    // 0x1801973fc: push r14
    *(uint8_t*)0x7fff001fefef = t627;
    *(uint8_t*)0x7fff001fefee = t628;
    *(uint8_t*)0x7fff001fefed = t629;
    *(uint8_t*)0x7fff001fefec = t630;
    *(uint8_t*)0x7fff001fefeb = t631;
    *(uint8_t*)0x7fff001fefea = t632;
    *(uint8_t*)0x7fff001fefe9 = t633;
    *(uint64_t*)0x7fff001fefe8 = v7338;

    // 0x1801973fe: push r13
    *(uint8_t*)0x7fff001fefe7 = t634;
    *(uint8_t*)0x7fff001fefe6 = t635;
    *(uint8_t*)0x7fff001fefe5 = t636;
    *(uint8_t*)0x7fff001fefe4 = t637;
    *(uint8_t*)0x7fff001fefe3 = t638;
    *(uint8_t*)0x7fff001fefe2 = t639;
    *(uint8_t*)0x7fff001fefe1 = t640;
    *(uint64_t*)0x7fff001fefe0 = v7358;

    // 0x180197400: push r12
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v7348;

    // 0x180197402: push rsi
    *(uint8_t*)0x7fff001fefd7 = t648;
    *(uint8_t*)0x7fff001fefd6 = t649;
    *(uint8_t*)0x7fff001fefd5 = t650;
    *(uint8_t*)0x7fff001fefd4 = t651;
    *(uint8_t*)0x7fff001fefd3 = t652;
    *(uint8_t*)0x7fff001fefd2 = t653;
    *(uint8_t*)0x7fff001fefd1 = t654;
    *(uint64_t*)0x7fff001fefd0 = v7354;

    // 0x180197403: push rdi
    *(uint8_t*)0x7fff001fefcf = t655;
    *(uint8_t*)0x7fff001fefce = t656;
    *(uint8_t*)0x7fff001fefcd = t657;
    *(uint8_t*)0x7fff001fefcc = t658;
    *(uint8_t*)0x7fff001fefcb = t659;
    *(uint8_t*)0x7fff001fefca = t660;
    *(uint8_t*)0x7fff001fefc9 = t661;
    *(uint64_t*)0x7fff001fefc8 = v7312;

    // 0x180197404: push rbx
    *(uint8_t*)0x7fff001fefc7 = t662;
    *(uint8_t*)0x7fff001fefc6 = t663;
    *(uint8_t*)0x7fff001fefc5 = t664;
    *(uint8_t*)0x7fff001fefc4 = t665;
    *(uint8_t*)0x7fff001fefc3 = t666;
    *(uint8_t*)0x7fff001fefc2 = t667;
    *(uint8_t*)0x7fff001fefc1 = t668;
    *(uint64_t*)0x7fff001fefc0 = v7346;

    // 0x18019740f: mov ebx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x18019745b: imul ecx, r13d, 0xe5d38c97
    *(bytes<0>*)<sym> = t670;

    // 0x180197462: xor ecx, 0xd09128d4
    *(bytes<0>*)<sym> = t671;

    // 0x18019748b: call r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x74;
    *(uint64_t*)0x7fff001fed88 = 0x18019748e;

    // 0x961ba2f1baf8d7da: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t672;
    *(uint8_t*)0x348672ef99192945 = t672;

    // 0x961ba2f1baf8d7dc: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t673;
    *(uint8_t*)0x348672ef99192945 = t673;

    // 0x961ba2f1baf8d7de: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t674;
    *(uint8_t*)0x348672ef99192945 = t674;

    // 0x961ba2f1baf8d7e0: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t675;
    *(uint8_t*)0x348672ef99192945 = t675;

    // 0x961ba2f1baf8d7e2: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t676;
    *(uint8_t*)0x348672ef99192945 = t676;

    // 0x961ba2f1baf8d7e4: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t677;
    *(uint8_t*)0x348672ef99192945 = t677;

    // 0x961ba2f1baf8d7e6: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t678;
    *(uint8_t*)0x348672ef99192945 = t678;

    // 0x961ba2f1baf8d7e8: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t679;
    *(uint8_t*)0x348672ef99192945 = t679;

    // 0x961ba2f1baf8d7ea: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t680;
    *(uint8_t*)0x348672ef99192945 = t680;

    // 0x961ba2f1baf8d7ec: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t681;
    *(uint8_t*)0x348672ef99192945 = t681;

    // 0x961ba2f1baf8d7ee: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t682;
    *(uint8_t*)0x348672ef99192945 = t682;

    // 0x961ba2f1baf8d7f0: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t683;
    *(uint8_t*)0x348672ef99192945 = t683;

    // 0x961ba2f1baf8d7f2: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t684;
    *(uint8_t*)0x348672ef99192945 = t684;

    // 0x961ba2f1baf8d7f4: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t685;
    *(uint8_t*)0x348672ef99192945 = t685;

    // 0x961ba2f1baf8d7f6: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t686;
    *(uint8_t*)0x348672ef99192945 = t686;

    // 0x961ba2f1baf8d7f8: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t687;
    *(uint8_t*)0x348672ef99192945 = t687;

    // 0x961ba2f1baf8d7fa: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t688;
    *(uint8_t*)0x348672ef99192945 = t688;

    // 0x961ba2f1baf8d7fc: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t689;
    *(uint8_t*)0x348672ef99192945 = t689;

    // 0x961ba2f1baf8d7fe: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t690;
    *(uint8_t*)0x348672ef99192945 = t690;

    // 0x961ba2f1baf8d800: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t691;
    *(uint8_t*)0x348672ef99192945 = t691;

    // 0x961ba2f1baf8d802: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t692;
    *(uint8_t*)0x348672ef99192945 = t692;

    // 0x961ba2f1baf8d804: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t693;
    *(uint8_t*)0x348672ef99192945 = t693;

    // 0x961ba2f1baf8d806: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t694;
    *(uint8_t*)0x348672ef99192945 = t694;

    // 0x961ba2f1baf8d808: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t695;
    *(uint8_t*)0x348672ef99192945 = t695;

    // 0x961ba2f1baf8d80a: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t696;
    *(uint8_t*)0x348672ef99192945 = t696;

    // 0x961ba2f1baf8d80c: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t697;
    *(uint8_t*)0x348672ef99192945 = t697;

    // 0x961ba2f1baf8d80e: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t698;
    *(uint8_t*)0x348672ef99192945 = t698;

    // 0x961ba2f1baf8d810: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t699;
    *(uint8_t*)0x348672ef99192945 = t699;

    // 0x961ba2f1baf8d812: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t700;
    *(uint8_t*)0x348672ef99192945 = t700;

    // 0x961ba2f1baf8d814: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t701;
    *(uint8_t*)0x348672ef99192945 = t701;

    // 0x961ba2f1baf8d816: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t702;
    *(uint8_t*)0x348672ef99192945 = t702;

    // 0x961ba2f1baf8d818: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t703;
    *(uint8_t*)0x348672ef99192945 = t703;

    // 0x961ba2f1baf8d81a: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t704;
    *(uint8_t*)0x348672ef99192945 = t704;

    // 0x961ba2f1baf8d81c: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t705;
    *(uint8_t*)0x348672ef99192945 = t705;

    // 0x961ba2f1baf8d81e: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t706;
    *(uint8_t*)0x348672ef99192945 = t706;

    // 0x961ba2f1baf8d820: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t707;
    *(uint8_t*)0x348672ef99192945 = t707;

    // 0x961ba2f1baf8d822: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t708;
    *(uint8_t*)0x348672ef99192945 = t708;

    // 0x961ba2f1baf8d824: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t709;
    *(uint8_t*)0x348672ef99192945 = t709;

    // 0x961ba2f1baf8d826: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t710;
    *(uint8_t*)0x348672ef99192945 = t710;

    // 0x961ba2f1baf8d828: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t711;
    *(uint8_t*)0x348672ef99192945 = t711;

    // 0x961ba2f1baf8d82a: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t712;
    *(uint8_t*)0x348672ef99192945 = t712;

    // 0x961ba2f1baf8d82c: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t713;
    *(uint8_t*)0x348672ef99192945 = t713;

    // 0x961ba2f1baf8d82e: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t714;
    *(uint8_t*)0x348672ef99192945 = t714;
```
