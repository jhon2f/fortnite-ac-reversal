# Devirtualized pseudocode — chain driver_1403da3ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da3ea` |
| seed | `0xefdd9f763b8c9174` |
| insns_emulated | `4000` |
| expected_insns | `14783` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1406d2f0b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3437 |
| raw mem_writes | 3892 |
| stmts after lifting | 7329 |
| constant-only writes before fold | 5116 |
| constant-only writes after fold  | 5116 |
| byte-stores coalesced | 408 |
| stmts killed by DCE | 3334 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x9a4d3b00
   rcx = 0x0
   rdx = 0x0
   r12 = 0xa2b2adba69aae8c7
   r13 = 0x51139b6b6ec5ae4f
   rsp = 0x7fff001fe560
   rip = 0x1406d2f0e
```

## CSE common sub-expressions

```
    t1 = (0x2a + v2794)
    t2 = (v2794 >> 0x2a)
    t3 = (v2807 & v2816)
    t4 = zext<?>(v2833)
    t5 = (v2834 << 0x2a)
    t6 = (v2842 | v2818)
    t7 = (v2856 - v2849)
    t8 = (v3259 - v2849)
    t9 = (v3205 + v2849)
   t10 = (v3261 - v3205)
   t11 = zext<?>(v3552)
   t12 = zext<?>(v3689)
   t13 = zext<?>(v3692)
   t14 = zext<?>(v3695)
   t15 = zext<?>(v3705)
   t16 = concat(extract<63:16>(v3696), (extract<15:0>(v3695) + zext<?>(v3715)))
   t17 = zext<?>(v3729)
   t18 = zext<?>(v3737)
   t19 = zext<?>(v3754)
   t20 = zext<?>(v3757)
   t21 = zext<?>(v3765)
   t22 = zext<?>(v3768)
   t23 = (v3776 >> 0x1c)
   t24 = zext<?>(v3785)
   t25 = zext<?>(v3788)
   t26 = zext<?>(v3804)
   t27 = (v3805 << 0x1c)
   t28 = (v3769 | v3815)
   t29 = zext<?>(v3829)
   t30 = (v3837 >> 0x38)
   t31 = concat(extract<63:8>(v3839), (extract<7:0>(v3839) + zext<?>(v3848)))
   t32 = zext<?>(v3863)
   t33 = (v3864 << 0x38)
   t34 = (v3822 & v3873)
   t35 = (v3875 | v3866)
   t36 = (v3891 - v3882)
   t37 = zext<?>(v4048)
   t38 = zext<?>(v4058)
   t39 = zext<?>(v4061)
   t40 = zext<?>(v4071)
   t41 = zext<?>(v4081)
   t42 = concat(extract<63:16>(v4082), ((extract<15:0>(v4081) + extract<15:0>(v4071)) + zext<?>(v4091)))
   t43 = zext<?>(v4105)
   t44 = zext<?>(v4113)
   t45 = (0x2d + v3508)
   t46 = (v4540 & v4542)
   t47 = (v3508 >> 0x2a)
   t48 = zext<?>(v4566)
   t49 = (v4567 << 0x2a)
   t50 = (v4544 - v4186)
   t51 = (v4582 + v4575)
   t52 = (v4669 ^ v4667)
   t53 = (v4671 * v4667)
   t54 = (v4682 >> 0x3c)
   t55 = (v4691 >> 0x20)
   t56 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t57 = (v4709 ^ v4707)
   t58 = (v4711 * v4707)
   t59 = (v4722 >> 0x3c)
   t60 = (v4731 >> 0x20)
   t61 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t62 = (v4700 ^ v4678)
   t63 = (v4747 * v4667)
   t64 = (v4740 ^ v4718)
   t65 = (v4758 * v4707)
   t66 = (v4765 ^ v4754)
   t67 = (v4776 ^ v4769)
   t68 = (v4800 ^ v4798)
   t69 = (v4802 * v4798)
   t70 = (v4813 >> 0x3c)
   t71 = (v4822 >> 0x20)
   t72 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t73 = (v4831 ^ v4809)
   t74 = (v4838 * v4798)
   t75 = (v4845 ^ v4754)
   t76 = (v4856 ^ v4849)
   t77 = (v4880 ^ v4878)
   t78 = (v4884 * v4878)
   t79 = (v4895 >> 0x3c)
   t80 = (v4904 >> 0x20)
   t81 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t82 = (v4913 ^ v4891)
   t83 = (v4920 * v4878)
   t84 = (v4927 ^ v4754)
   t85 = (v4938 ^ v4931)
   t86 = (v5018 | v4785)
   t87 = (v5020 | v4947)
   t88 = concat(0x0, ((v5039 == 1) ? 0x1 : 0x0))
   t89 = (v5047 ^ v5045)
   t90 = (v5049 * v5045)
   t91 = (v5060 >> 0x3c)
   t92 = (v5069 >> 0x20)
   t93 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t94 = (v5078 ^ v5056)
   t95 = (v5085 * v5045)
   t96 = (v5092 ^ v4754)
   t97 = (v5096 - v5103)
   t98 = (v5119 + v5111)
   t99 = (v5149 ^ v5147)
  t100 = (v5151 * v5147)
  t101 = (v5162 >> 0x3c)
  t102 = (v5171 >> 0x20)
  t103 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
  t104 = (v5180 ^ v5158)
  t105 = (v5199 * v5147)
  t106 = (v5212 ^ v5210)
  t107 = (v5214 * v5210)
  t108 = (v5225 >> 0x3c)
  t109 = (v5234 >> 0x20)
  t110 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
  t111 = (v5243 ^ v5221)
  t112 = (v5250 * v5210)
  t113 = concat(extract<63:8>(v5056), 0x0)
  t114 = (v5206 ^ v5257)
  t115 = (v5345 ^ v5338)
  t116 = (v5360 ^ v5358)
  t117 = (v5362 * v5358)
  t118 = (v5373 >> 0x3c)
  t119 = (v5382 >> 0x20)
  t120 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
  t121 = (v5391 ^ v5369)
  t122 = (v5398 * v5358)
  t123 = (v5405 ^ v5257)
  t124 = (v5416 ^ v5409)
  t125 = (v5418 | v5347)
  t126 = concat(extract<63:8>(v5347), ((v5434 == 1) ? 0x1 : 0x0))
  t127 = (v5440 ^ v5438)
  t128 = (v5442 * v5438)
  t129 = (v5453 >> 0x3c)
  t130 = (v5462 >> 0x20)
  t131 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
  t132 = (v5471 ^ v5449)
  t133 = (v5478 * v5438)
  t134 = concat(extract<63:8>(v5347), 0x0)
  t135 = (v5485 ^ v5257)
  t136 = concat(0x0, ((v5518 == 1) ? 0x1 : 0x0))
  t137 = (v4056 ^ v5526)
  t138 = (v5528 * v5526)
  t139 = (v5539 >> 0x3c)
  t140 = (v5548 >> 0x20)
  t141 = (v5550 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
  t142 = (v5557 ^ v5535)
  t143 = (v5584 * v5526)
  t144 = (v5591 ^ v5257)
  t145 = (v5613 - v5191)
  t146 = (v5631 + v5623)
  t147 = (v5657 ^ v5653)
  t148 = (v5659 * v5653)
  t149 = (v5670 >> 0x3c)
  t150 = (v5679 >> 0x20)
  t151 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
  t152 = (v5688 ^ v5666)
  t153 = (v5711 * v5653)
  t154 = (v5724 ^ v5722)
  t155 = (v5726 * v5722)
  t156 = (v5737 >> 0x3c)
  t157 = (v5746 >> 0x20)
  t158 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
  t159 = (v5755 ^ v5733)
  t160 = (v5762 * v5722)
  t161 = (v5718 ^ v5769)
  t162 = (v5782 ^ v5780)
  t163 = (v5784 * v5780)
  t164 = (v5795 >> 0x3c)
  t165 = (v5804 >> 0x20)
  t166 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
  t167 = (v5820 ^ v5773)
  t168 = (v5813 ^ v5791)
  t169 = (v5829 * v5780)
  t170 = (v5836 ^ v5769)
  t171 = (v5655 ^ v5847)
  t172 = (v5849 * v5847)
  t173 = (v5860 >> 0x3c)
  t174 = (v5869 >> 0x20)
  t175 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
  t176 = (v5885 ^ v5840)
  t177 = (v5887 | v5822)
  t178 = (v5878 ^ v5856)
  t179 = (v5901 * v5847)
  t180 = (v5908 ^ v5769)
  t181 = (v5919 ^ v5912)
  t182 = (v5921 | v5894)
  t183 = concat(extract<63:8>(v5595), 0x1)
  t184 = concat(0x9e917c, (0x1 | ((v5994 == 1) ? 0x1 : 0x0)))
  t185 = zext<?>(v6358)
  t186 = (v6411 * v6407)
  t187 = -(v6425)
  t188 = (v6445 * v6407)
  t189 = (v6451 * v6409)
  t190 = (v6437 + v6409)
  t191 = (v6447 + v6437)
  t192 = (v6453 + v6437)
  t193 = concat(extract<63:8>(v6569), ((v5518 == 0) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v6569), (((v5518 == 0) ? 0x1 : 0x0) | ((v5352 == 0) ? 0x1 : 0x0)))
  t195 = concat(0x6a7dec, (0x1 | ((v5423 == 0) ? 0x1 : 0x0)))
  t196 = concat(0x6a7dec, ((0x1 | ((v5423 == 0) ? 0x1 : 0x0)) | (((v5518 == 0) ? 0x1 : 0x0) | ((v5352 == 0) ? 0x1 : 0x0))))
  t197 = concat(extract<63:8>(v5595), 0x4)
  t198 = zext<?>(v6639)
  t199 = concat(extract<63:8>(v6640), 0x5)
  t200 = zext<?>(v6666)
  t201 = (v6691 * v3365)
  t202 = zext<?>(v6705)
  t203 = concat(extract<63:8>(v6706), 0x5)
  t204 = (v6864 | v4778)
  t205 = (v6866 | v4858)
  t206 = concat(extract<63:8>(v6783), ((v6887 == 0) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v6783), (((v6887 == 0) ? 0x1 : 0x0) | 0x1))
  t208 = zext<?>(v6971)
  t209 = zext<?>(v6974)
  t210 = concat(0x0, ((v5423 == 0) ? 0x1 : 0x0))
  t211 = concat(0x0, (((v5423 == 0) ? 0x1 : 0x0) | ((v5518 == 0) ? 0x1 : 0x0)))
  t212 = concat(0x0, (0x1 | ((v5352 == 0) ? 0x1 : 0x0)))
  t213 = concat(0x0, ((0x1 | ((v5352 == 0) ? 0x1 : 0x0)) | (((v5423 == 0) ? 0x1 : 0x0) | ((v5518 == 0) ? 0x1 : 0x0))))
  t214 = zext<?>(v7229)
  t215 = concat(0xc4dabfb59e917c, (0x1 | ((v5994 == 1) ? 0x1 : 0x0)))
  t216 = zext<?>(v7279)
  t217 = (v7477 + v5595)
  t218 = zext<?>(v9126)
  t219 = zext<?>(v9129)
  t220 = zext<?>(v9137)
  t221 = zext<?>(v9140)
  t222 = (v9148 >> 0x16)
  t223 = zext<?>(v9168)
  t224 = zext<?>(v9171)
  t225 = zext<?>(v9187)
  t226 = zext<?>(v9196)
  t227 = (v9188 << 0x16)
  t228 = (v9141 | v9204)
  t229 = (v9218 >> 0x2c)
  t230 = zext<?>(v9235)
  t231 = (v9244 & v9211)
  t232 = (v9246 - v9110)
  t233 = (v9236 << 0x2c)
  t234 = (v9253 + v9261)
  t235 = (v9276 + v9114)
  t236 = (v9308 + v9301)
  t237 = -(v9310)
  t238 = (v9318 + v7860)
  t239 = (v9326 + 0xffffffffffffff38)
  t240 = (v9342 + v9334)
  t241 = (v9741 - v9743)
  t242 = (v9745 + v9301)
  t243 = (v9753 + v9761)
  t244 = (v9821 + v9773)
  t245 = (v10352 ^ v10348)
  t246 = (v10354 * v10348)
  t247 = (v10365 >> 0x3c)
  t248 = (v10374 >> 0x20)
  t249 = (v10376 >> (zext<64>(extract<7:0>(v10367)) & 0x3f))
  t250 = (v10392 ^ v10390)
  t251 = (v10396 * v10390)
  t252 = (v10407 >> 0x3c)
  t253 = (v10416 >> 0x20)
  t254 = (v10418 >> (zext<64>(extract<7:0>(v10409)) & 0x3f))
  t255 = (v10383 ^ v10361)
  t256 = (v10432 * v10348)
  t257 = (v10425 ^ v10403)
  t258 = (v10443 * v10390)
  t259 = (v10450 ^ v10439)
  t260 = (v10461 ^ v10454)
  t261 = (v10472 ^ v10470)
  t262 = (v10474 * v10470)
  t263 = (v10485 >> 0x3c)
  t264 = (v10494 >> 0x20)
  t265 = (v10496 >> (zext<64>(extract<7:0>(v10487)) & 0x3f))
  t266 = (v10503 ^ v10481)
  t267 = (v10510 * v10470)
  t268 = (v10517 ^ v10439)
  t269 = (v10528 ^ v10521)
  t270 = (v10539 ^ v10537)
  t271 = (v10541 * v10537)
  t272 = (v10552 >> 0x3c)
  t273 = (v10561 >> 0x20)
  t274 = (v10563 >> (zext<64>(extract<7:0>(v10554)) & 0x3f))
  t275 = (v10530 | v10463)
  t276 = (v10570 ^ v10548)
  t277 = (v10584 * v10537)
  t278 = (v10591 ^ v10439)
  t279 = (v10602 ^ v10595)
  t280 = (v10604 | v10577)
  t281 = concat(0x0, ((v10649 == 1) ? 0x1 : 0x0))
  t282 = (v10655 ^ v10653)
  t283 = (v10657 * v10653)
  t284 = (v10668 >> 0x3c)
  t285 = (v10677 >> 0x20)
  t286 = (v10679 >> (zext<64>(extract<7:0>(v10670)) & 0x3f))
  t287 = (v10686 ^ v10664)
  t288 = (v10693 * v10653)
  t289 = (v10700 ^ v10439)
  t290 = (v10742 + v10734)
  t291 = (v11506 * v11508)
  t292 = (v11544 * v11508)
  t293 = (v11528 * v11508)
  t294 = (v11542 * v11508)
  t295 = (v11608 + v11596)
  t296 = (v11644 * v11508)
  t297 = (v11785 * v11787)
  t298 = (v11829 * v11827)
  t299 = (v11823 + v11831)
  t300 = (v11843 + v11835)
  t301 = (v11855 + v11831)
  t302 = (v11867 + v11859)
  t303 = (v11877 * v11787)
  t304 = (v11787 * v11805)
  t305 = (v13271 + v10704)
  t306 = (v13273 + v13263)
  t307 = zext<?>(v13779)
  t308 = zext<?>(v13990)
  t309 = zext<?>(v14021)
  t310 = zext<?>(v14052)
  t311 = zext<?>(v14383)
  t312 = zext<?>(v14474)
  t313 = (v14611 + 0x60)
  t314 = (v14697 >> 0x26)
  t315 = (v14710 & v14725)
  t316 = zext<?>(v14742)
  t317 = (v14743 << 0x26)
  t318 = (v14727 - v14676)
  t319 = (v14771 + v14764)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2794)
  t405 = extract<55:48>(v2794)
  t406 = extract<47:40>(v2794)
  t407 = extract<39:32>(v2794)
  t408 = extract<31:24>(v2794)
  t409 = extract<23:16>(v2794)
  t410 = extract<15:8>(v2794)
  t411 = (v2818 - 0x2a)
  t412 = (extract<31:0>(v2809) + zext<?>(v2827))
  t413 = extract<63:56>(v3352)
  t414 = extract<55:48>(v3352)
  t415 = extract<47:40>(v3352)
  t416 = extract<39:32>(v3352)
  t417 = extract<31:24>(v3352)
  t418 = extract<23:16>(v3352)
  t419 = extract<15:8>(v3352)
  t420 = extract<63:56>(v3365)
  t421 = extract<55:48>(v3365)
  t422 = extract<47:40>(v3365)
  t423 = extract<39:32>(v3365)
  t424 = extract<31:24>(v3365)
  t425 = extract<23:16>(v3365)
  t426 = extract<15:8>(v3365)
  t427 = extract<63:56>(v3378)
  t428 = extract<55:48>(v3378)
  t429 = extract<47:40>(v3378)
  t430 = extract<39:32>(v3378)
  t431 = extract<31:24>(v3378)
  t432 = extract<23:16>(v3378)
  t433 = extract<15:8>(v3378)
  t434 = extract<63:56>(v3391)
  t435 = extract<55:48>(v3391)
  t436 = extract<47:40>(v3391)
  t437 = extract<39:32>(v3391)
  t438 = extract<31:24>(v3391)
  t439 = extract<23:16>(v3391)
  t440 = extract<15:8>(v3391)
  t441 = extract<63:56>(v3430)
  t442 = extract<55:48>(v3430)
  t443 = extract<47:40>(v3430)
  t444 = extract<39:32>(v3430)
  t445 = extract<31:24>(v3430)
  t446 = extract<23:16>(v3430)
  t447 = extract<15:8>(v3430)
  t448 = extract<63:56>(v3443)
  t449 = extract<55:48>(v3443)
  t450 = extract<47:40>(v3443)
  t451 = extract<39:32>(v3443)
  t452 = extract<31:24>(v3443)
  t453 = extract<23:16>(v3443)
  t454 = extract<15:8>(v3443)
  t455 = extract<63:56>(v3456)
  t456 = extract<55:48>(v3456)
  t457 = extract<47:40>(v3456)
  t458 = extract<39:32>(v3456)
  t459 = extract<31:24>(v3456)
  t460 = extract<23:16>(v3456)
  t461 = extract<15:8>(v3456)
  t462 = extract<63:56>(v3469)
  t463 = extract<55:48>(v3469)
  t464 = extract<47:40>(v3469)
  t465 = extract<39:32>(v3469)
  t466 = extract<31:24>(v3469)
  t467 = extract<23:16>(v3469)
  t468 = extract<15:8>(v3469)
  t469 = (extract<31:0>(v3352) * 0xffff83bf)
  t470 = extract<15:8>(v3552)
  t471 = extract<15:0>(v3552)
  t472 = concat(0x0, 0x0, v3558, v3559)
  t473 = extract<31:0>((0x1 + v3690))
  t474 = (v3689 >> 0x12)
  t475 = (v3692 & 0x3ffff)
  t476 = (v3705 - 0x1)
  t477 = (extract<31:0>(v3721) << 0x12)
  t478 = (v3729 | v3705)
  t479 = extract<31:24>(v3737)
  t480 = extract<23:16>(v3737)
  t481 = extract<15:8>(v3737)
  t482 = extract<31:0>(v3752)
  t483 = (v3754 & 0xfffffff)
  t484 = extract<31:0>((0x4 + v3752))
  t485 = (v3765 & 0xfffffff)
  t486 = extract<31:0>(v3778)
  t487 = (v3785 & 0xfffffff)
  t488 = (v3768 - v3757)
  t489 = (extract<31:0>(v3778) + zext<?>(v3798))
  t490 = (v3804 & 0xfffffff)
  t491 = (v3829 - v3788)
  t492 = (extract<7:0>(v3839) + zext<?>(v3848))
  t493 = zext<?>(v3862)
  t494 = extract<63:56>(v3905)
  t495 = extract<55:48>(v3905)
  t496 = extract<47:40>(v3905)
  t497 = extract<39:32>(v3905)
  t498 = (v3737 & 0x3ffff)
  t499 = extract<31:0>((v4056 + v3905))
  t500 = (v4058 & 0x3ffff)
  t501 = (v3737 >> 0x12)
  t502 = (v4061 - v4048)
  t503 = (extract<31:0>(v4097) << 0x12)
  t504 = (v4105 | v4061)
  t505 = extract<31:24>(v4113)
  t506 = extract<23:16>(v4113)
  t507 = extract<15:8>(v4113)
  t508 = extract<63:56>(v4173)
  t509 = extract<55:48>(v4173)
  t510 = extract<47:40>(v4173)
  t511 = extract<39:32>(v4173)
  t512 = extract<31:24>(v4173)
  t513 = extract<23:16>(v4173)
  t514 = extract<15:8>(v4173)
  t515 = extract<63:56>(v4219)
  t516 = extract<55:48>(v4219)
  t517 = extract<47:40>(v4219)
  t518 = extract<39:32>(v4219)
  t519 = extract<31:24>(v4219)
  t520 = extract<23:16>(v4219)
  t521 = extract<15:8>(v4219)
  t522 = extract<63:56>(v4263)
  t523 = extract<55:48>(v4263)
  t524 = extract<47:40>(v4263)
  t525 = extract<39:32>(v4263)
  t526 = extract<31:24>(v4263)
  t527 = extract<23:16>(v4263)
  t528 = extract<15:8>(v4263)
  t529 = extract<63:56>(v4307)
  t530 = extract<55:48>(v4307)
  t531 = extract<47:40>(v4307)
  t532 = extract<39:32>(v4307)
  t533 = extract<31:24>(v4307)
  t534 = extract<23:16>(v4307)
  t535 = extract<15:8>(v4307)
  t536 = extract<63:56>(v4351)
  t537 = extract<55:48>(v4351)
  t538 = extract<47:40>(v4351)
  t539 = extract<39:32>(v4351)
  t540 = extract<31:24>(v4351)
  t541 = extract<23:16>(v4351)
  t542 = extract<15:8>(v4351)
  t543 = extract<63:56>(v4406)
  t544 = extract<55:48>(v4406)
  t545 = extract<47:40>(v4406)
  t546 = extract<39:32>(v4406)
  t547 = extract<31:24>(v4406)
  t548 = extract<23:16>(v4406)
  t549 = extract<15:8>(v4406)
  t550 = (v4544 - 0x2d)
  t551 = (extract<31:0>(v4551) + zext<?>(v4560))
  t552 = extract<63:56>(v4778)
  t553 = extract<55:48>(v4778)
  t554 = extract<47:40>(v4778)
  t555 = extract<39:32>(v4778)
  t556 = extract<31:24>(v4778)
  t557 = extract<23:16>(v4778)
  t558 = extract<15:8>(v4778)
  t559 = extract<63:56>(v4858)
  t560 = extract<55:48>(v4858)
  t561 = extract<47:40>(v4858)
  t562 = extract<39:32>(v4858)
  t563 = extract<31:24>(v4858)
  t564 = extract<23:16>(v4858)
  t565 = extract<15:8>(v4858)
  t566 = extract<63:56>(v4940)
  t567 = extract<55:48>(v4940)
  t568 = extract<47:40>(v4940)
  t569 = extract<39:32>(v4940)
  t570 = extract<31:24>(v4940)
  t571 = extract<23:16>(v4940)
  t572 = extract<15:8>(v4940)
  t573 = ((v5423 == 0) ? 0x1 : 0x0)
  t574 = (v5496 - v5503)
  t575 = ((v5518 == 0) ? 0x1 : 0x0)
  t576 = extract<63:56>(v5595)
  t577 = extract<55:48>(v5595)
  t578 = extract<47:40>(v5595)
  t579 = extract<39:32>(v5595)
  t580 = extract<31:24>(v5595)
  t581 = extract<23:16>(v5595)
  t582 = extract<15:8>(v5595)
  t583 = (0x1 | ((v5994 == 1) ? 0x1 : 0x0))
  t584 = zext<?>(v6357)
  t585 = extract<31:0>(v6637)
  t586 = ((0x1 | ((v5423 == 0) ? 0x1 : 0x0)) | (((v5518 == 0) ? 0x1 : 0x0) | ((v5352 == 0) ? 0x1 : 0x0)))
  t587 = zext<?>(v6665)
  t588 = extract<63:56>(v6602)
  t589 = extract<55:48>(v6602)
  t590 = extract<47:40>(v6602)
  t591 = extract<39:32>(v6602)
  t592 = extract<31:24>(v6602)
  t593 = extract<23:16>(v6602)
  t594 = extract<15:8>(v6602)
  t595 = extract<63:56>(v6699)
  t596 = extract<55:48>(v6699)
  t597 = extract<47:40>(v6699)
  t598 = extract<39:32>(v6699)
  t599 = extract<31:24>(v6699)
  t600 = extract<23:16>(v6699)
  t601 = extract<15:8>(v6699)
  t602 = extract<63:56>(v6783)
  t603 = extract<55:48>(v6783)
  t604 = extract<47:40>(v6783)
  t605 = extract<39:32>(v6783)
  t606 = extract<31:24>(v6783)
  t607 = extract<23:16>(v6783)
  t608 = extract<15:8>(v6783)
  t609 = (((v6887 == 0) ? 0x1 : 0x0) | 0x1)
  t610 = zext<?>(v6970)
  t611 = (v6971 & 0x1)
  t612 = extract<63:56>(v7114)
  t613 = extract<55:48>(v7114)
  t614 = extract<47:40>(v7114)
  t615 = extract<39:32>(v7114)
  t616 = extract<31:24>(v7114)
  t617 = extract<23:16>(v7114)
  t618 = extract<15:8>(v7114)
  t619 = ((0x1 | ((v5352 == 0) ? 0x1 : 0x0)) | (((v5423 == 0) ? 0x1 : 0x0) | ((v5518 == 0) ? 0x1 : 0x0)))
  t620 = zext<?>(v7228)
  t621 = zext<?>(v7278)
  t622 = extract<63:56>(v7145)
  t623 = extract<55:48>(v7145)
  t624 = extract<47:40>(v7145)
  t625 = extract<39:32>(v7145)
  t626 = extract<31:24>(v7145)
  t627 = extract<23:16>(v7145)
  t628 = extract<15:8>(v7145)
  t629 = extract<63:56>(v7843)
  t630 = extract<55:48>(v7843)
  t631 = extract<47:40>(v7843)
  t632 = extract<39:32>(v7843)
  t633 = extract<31:24>(v7843)
  t634 = extract<23:16>(v7843)
  t635 = extract<15:8>(v7843)
  t636 = extract<63:56>(v8416)
  t637 = extract<55:48>(v8416)
  t638 = extract<47:40>(v8416)
  t639 = extract<39:32>(v8416)
  t640 = extract<31:24>(v8416)
  t641 = extract<23:16>(v8416)
  t642 = extract<15:8>(v8416)
  t643 = extract<63:56>(v8429)
  t644 = extract<55:48>(v8429)
  t645 = extract<47:40>(v8429)
  t646 = extract<39:32>(v8429)
  t647 = extract<31:24>(v8429)
  t648 = extract<23:16>(v8429)
  t649 = extract<15:8>(v8429)
  t650 = extract<63:56>(v8442)
  t651 = extract<55:48>(v8442)
  t652 = extract<47:40>(v8442)
  t653 = extract<39:32>(v8442)
  t654 = extract<31:24>(v8442)
  t655 = extract<23:16>(v8442)
  t656 = extract<15:8>(v8442)
  t657 = extract<63:56>(v8455)
  t658 = extract<55:48>(v8455)
  t659 = extract<47:40>(v8455)
  t660 = extract<39:32>(v8455)
  t661 = extract<31:24>(v8455)
  t662 = extract<23:16>(v8455)
  t663 = extract<15:8>(v8455)
  t664 = extract<63:56>(v8481)
  t665 = extract<55:48>(v8481)
  t666 = extract<47:40>(v8481)
  t667 = extract<39:32>(v8481)
  t668 = extract<31:24>(v8481)
  t669 = extract<23:16>(v8481)
  t670 = extract<15:8>(v8481)
  t671 = extract<63:56>(v8494)
  t672 = extract<55:48>(v8494)
  t673 = extract<47:40>(v8494)
  t674 = extract<39:32>(v8494)
  t675 = extract<31:24>(v8494)
  t676 = extract<23:16>(v8494)
  t677 = extract<15:8>(v8494)
  t678 = extract<63:56>(v8507)
  t679 = extract<55:48>(v8507)
  t680 = extract<47:40>(v8507)
  t681 = extract<39:32>(v8507)
  t682 = extract<31:24>(v8507)
  t683 = extract<23:16>(v8507)
  t684 = extract<15:8>(v8507)
  t685 = extract<31:0>(v9124)
  t686 = (v9126 & 0x3fffff)
  t687 = extract<31:0>((0x2a + v9124))
  t688 = (v9137 & 0x3fffff)
  t689 = extract<31:0>(v9150)
  t690 = (v9168 & 0x3fffff)
  t691 = (v9140 - v9129)
  t692 = (extract<31:0>(v9150) + zext<?>(v9181))
  t693 = (0x3fffff & v9187)
  t694 = (v9196 - v9171)
  t695 = (extract<31:0>(v9220) + zext<?>(v9229))
  t696 = extract<63:56>(v9280)
  t697 = extract<55:48>(v9280)
  t698 = extract<47:40>(v9280)
  t699 = extract<39:32>(v9280)
  t700 = extract<31:24>(v9280)
  t701 = extract<23:16>(v9280)
  t702 = extract<15:8>(v9280)
  t703 = extract<63:56>(v10704)
  t704 = extract<55:48>(v10704)
  t705 = extract<47:40>(v10704)
  t706 = extract<39:32>(v10704)
  t707 = extract<31:24>(v10704)
  t708 = extract<23:16>(v10704)
  t709 = extract<15:8>(v10704)
  t710 = extract<63:56>(v11724)
  t711 = extract<55:48>(v11724)
  t712 = extract<47:40>(v11724)
  t713 = extract<39:32>(v11724)
  t714 = extract<31:24>(v11724)
  t715 = extract<23:16>(v11724)
  t716 = extract<15:8>(v11724)
  t717 = extract<63:56>(v12038)
  t718 = extract<55:48>(v12038)
  t719 = extract<47:40>(v12038)
  t720 = extract<39:32>(v12038)
  t721 = extract<31:24>(v12038)
  t722 = extract<23:16>(v12038)
  t723 = extract<15:8>(v12038)
  t724 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t725 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v7119, v7120, v7121, v7122, v7123, v7124, v7125, v7126)
  t726 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v12977, v12978, v12979, v12980, v12981, v12982, v12983, v12984)
  t727 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t728 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v12049, v12050, v12051, v12052, v12053, v12054, v12055, v12056)
  t729 = concat(v11775, v11776, v11777, v11778, v11779, v11780, v11781, v11782, v11764, v11765, v11766, v11767, v11768, v11769, v11770, v11771)
  t730 = extract<63:56>(v13689)
  t731 = extract<55:48>(v13689)
  t732 = extract<47:40>(v13689)
  t733 = extract<39:32>(v13689)
  t734 = extract<31:24>(v13689)
  t735 = extract<23:16>(v13689)
  t736 = extract<15:8>(v13689)
  t737 = extract<63:56>(v14611)
  t738 = extract<55:48>(v14611)
  t739 = extract<47:40>(v14611)
  t740 = extract<39:32>(v14611)
  t741 = extract<31:24>(v14611)
  t742 = extract<23:16>(v14611)
  t743 = extract<15:8>(v14611)
  t744 = (v14727 - 0x60)
  t745 = (extract<31:0>(v14718) + zext<?>(v14736))
  t746 = extract<63:56>(v15460)
  t747 = extract<55:48>(v15460)
  t748 = extract<47:40>(v15460)
  t749 = extract<39:32>(v15460)
  t750 = extract<31:24>(v15460)
  t751 = extract<23:16>(v15460)
  t752 = extract<15:8>(v15460)
  t753 = extract<63:56>(v15473)
  t754 = extract<55:48>(v15473)
  t755 = extract<47:40>(v15473)
  t756 = extract<39:32>(v15473)
  t757 = extract<31:24>(v15473)
  t758 = extract<23:16>(v15473)
  t759 = extract<15:8>(v15473)
  t760 = extract<63:56>(v15538)
  t761 = extract<55:48>(v15538)
  t762 = extract<47:40>(v15538)
  t763 = extract<39:32>(v15538)
  t764 = extract<31:24>(v15538)
  t765 = extract<23:16>(v15538)
  t766 = extract<15:8>(v15538)
  t767 = extract<63:56>(v15551)
  t768 = extract<55:48>(v15551)
  t769 = extract<47:40>(v15551)
  t770 = extract<39:32>(v15551)
  t771 = extract<31:24>(v15551)
  t772 = extract<23:16>(v15551)
  t773 = extract<15:8>(v15551)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142966ff2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406f7314: mov rbp, rsp
    rbp = v2770;

    // 0x1406f731e: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1406f7326: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1406f7332: lea rcx, [rax + 0x2a]
    rcx = t1;

    // 0x1406f7336: shr rax, 0x2a
    rax = t2;

    // 0x1406f7344: and rcx, rdx
    rcx = t3;

    // 0x1406f734b: adc eax, 0
    rax = t4;

    // 0x1406f734e: shl rax, 0x2a
    rax = t5;

    // 0x1406f7352: or rax, rcx
    rax = t6;

    // 0x1406f7359: sub rdi, rax
    rdi = t7;

    // 0x1406f7366: mov r9, r15
    r9 = v2792;

    // 0x1406f7369: xor r9, r8
    r9 = v2866;

    // 0x1406f7370: mov rcx, r9
    rcx = v2877;

    // 0x1406f7377: mov rdx, r9
    rdx = v2877;

    // 0x1406f738e: mov r11, r15
    r11 = v2792;

    // 0x1406f7391: xor r11, r9
    r11 = v2913;

    // 0x1406f7398: mov rcx, r11
    rcx = v2924;

    // 0x1406f739f: mov r10, r11
    r10 = v2924;

    // 0x1406f73d6: mov r9, r15
    r9 = v2792;

    // 0x1406f73d9: xor r9, rdx
    r9 = v3000;

    // 0x1406f73e0: mov rcx, r9
    rcx = v3011;

    // 0x1406f73e7: mov r11, r9
    r11 = v3011;

    // 0x1406f7412: or rcx, r8
    rcx = v2984;

    // 0x1406f7422: mov r9, r15
    r9 = v2792;

    // 0x1406f7425: xor r9, r8
    r9 = v3099;

    // 0x1406f742c: mov rcx, r9
    rcx = v3110;

    // 0x1406f7433: mov r11, r9
    r11 = v3110;

    // 0x1406f746a: imul rdi, rcx
    rdi = v2858;

    // 0x1406f746e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1406f7499: mov r8, rdx
    r8 = v3242;

    // 0x1406f74a7: mov rcx, r11
    rcx = v3257;

    // 0x1406f74aa: sub rcx, rax
    rcx = t8;

    // 0x1406f74ad: lea rdx, [rdi + rax]
    rdx = t9;

    // 0x1406f74b1: sub rcx, rdi
    rcx = t10;

    // 0x1406f74b8: mov rax, r11
    rax = v3257;

    // 0x1406f74bb: sub rax, r15
    rax = v3283;

    // 0x1406f74df: mov r8, r9
    r8 = v3209;

    // 0x1406f74ea: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1406f74f5: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x1406f7501: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1406f750d: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1406f7519: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1406f7525: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1406f7534: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1406f7543: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1406f754f: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1406f755e: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1406f756d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1406f7597: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1406f75c1: imul rax, r8
    rax = v3285;

    // 0x1406f75c5: imul ecx, ebx, 0xffff83bf
    rcx = t11;

    // 0x1406f75dd: mov rdi, r15
    rdi = v2792;

    // 0x1406f75f0: mov rcx, r14
    rcx = v3599;

    // 0x1406f75f7: or rdx, rcx
    rdx = v3566;

    // 0x1406f75fa: mov rsi, r15
    rsi = v2792;

    // 0x1406f7627: or rdx, r14
    rdx = v3661;

    // 0x1406f7631: imul r14, r8
    r14 = v3677;

    // 0x1406f7635: mov eax, dword ptr [r14 + rdx]
    rax = t12;

    // 0x1406f7639: lea ecx, [rax + 1]
    rcx = t13;

    // 0x1406f763c: shr eax, 0x12
    rax = t14;

    // 0x1406f7644: and ecx, ebx
    rcx = t15;

    // 0x1406f7649: adc ax, 0
    rax = t16;

    // 0x1406f764d: shl eax, 0x12
    rax = t17;

    // 0x1406f7650: or eax, ecx
    rax = t18;

    // 0x1406f7656: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2794;

    // 0x1406f765a: mov ecx, ebx
    rcx = t19;

    // 0x1406f765c: and ecx, r13d
    rcx = t20;

    // 0x1406f765f: lea eax, [rbx + 4]
    rax = t21;

    // 0x1406f7662: and eax, r13d
    rax = t22;

    // 0x1406f7665: mov rdx, rbx
    rdx = v3752;

    // 0x1406f7668: shr rdx, 0x1c
    rdx = t23;

    // 0x1406f766c: mov r14d, edx
    r14 = t24;

    // 0x1406f766f: and r14d, r13d
    r14 = t25;

    // 0x1406f7674: adc edx, 0
    rdx = t26;

    // 0x1406f7677: mov ecx, edx
    rcx = t26;

    // 0x1406f7679: shl rdx, 0x1c
    rdx = t27;

    // 0x1406f767d: or rax, rdx
    rax = t28;

    // 0x1406f7680: and ecx, r13d
    rcx = t29;

    // 0x1406f7683: mov rdx, rbx
    rdx = v3752;

    // 0x1406f7686: shr rdx, 0x38
    rdx = t30;

    // 0x1406f768d: adc dl, 0
    rdx = t31;

    // 0x1406f7690: movzx ecx, dl
    rcx = t32;

    // 0x1406f7693: shl rcx, 0x38
    rcx = t33;

    // 0x1406f76a1: and rax, rdx
    rax = t34;

    // 0x1406f76a4: or rax, rcx
    rax = t35;

    // 0x1406f76ab: mov rcx, rbx
    rcx = v3889;

    // 0x1406f76ae: sub rcx, rax
    rcx = t36;

    // 0x1406f76b1: imul rcx, r8
    rcx = v3893;

    // 0x1406f76b5: mov r14d, dword ptr [rcx + rax]
    r14 = t18;

    // 0x1406f76d1: mov rdx, rdi
    rdx = v3944;

    // 0x1406f76d8: or rax, rdx
    rax = v3920;

    // 0x1406f76fd: or rax, rcx
    rax = v3994;

    // 0x1406f7700: mov rcx, rbx
    rcx = v3889;

    // 0x1406f7703: mov r13, rbx
    r13 = v3889;

    // 0x1406f7709: imul rcx, r8
    rcx = v4021;

    // 0x1406f7714: mov edx, r14d
    rdx = t18;

    // 0x1406f771c: and edx, ebx
    rdx = t37;

    // 0x1406f771e: mov edi, dword ptr [rcx + rax]
    rdi = t18;

    // 0x1406f7721: lea esi, [rdi + r14]
    rsi = t38;

    // 0x1406f7725: and esi, ebx
    rsi = t39;

    // 0x1406f7727: mov ebx, edi
    rbx = t18;

    // 0x1406f7729: shr ebx, 0x12
    rbx = t40;

    // 0x1406f772c: mov r8d, r14d
    r8 = t18;

    // 0x1406f772f: shr r8d, 0x12
    r8 = t41;

    // 0x1406f7735: adc r8w, bx
    r8 = t42;

    // 0x1406f7739: shl r8d, 0x12
    r8 = t43;

    // 0x1406f773d: or r8d, esi
    r8 = t44;

    // 0x1406f774e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3209;

    // 0x1406f7755: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3404;

    // 0x1406f775c: mov rax, r8
    rax = v4139;

    // 0x1406f7776: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3443;

    // 0x1406f7781: mov r14, r13
    r14 = v4019;

    // 0x1406f77a5: mov r13, qword ptr [rbp - 0x98]
    r13 = v3378;

    // 0x1406f77d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3391;

    // 0x1406f77fa: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3469;

    // 0x1406f7823: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3456;

    // 0x1406f7853: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2794;

    // 0x1406f78a7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3417;

    // 0x1406f78cc: lea rsi, [r9 + 0x2d]
    rsi = t45;

    // 0x1406f78da: and rsi, rax
    rsi = t46;

    // 0x1406f78dd: shr r9, 0x2a
    r9 = t47;

    // 0x1406f78e5: adc r9d, 0
    r9 = t48;

    // 0x1406f78e9: shl r9, 0x2a
    r9 = t49;

    // 0x1406f78ed: sub rsi, r14
    rsi = t50;

    // 0x1406f78fa: xor r15, rax
    r15 = v4590;

    // 0x1406f7901: mov rcx, r15
    rcx = v4599;

    // 0x1406f7908: mov r8, r15
    r8 = v4599;

    // 0x1406f7912: add rsi, r9
    rsi = t51;

    // 0x1406f791f: mov rbx, r8
    rbx = v4647;

    // 0x1406f7933: mov r8, r13
    r8 = v4219;

    // 0x1406f7936: xor r8, rdx
    r8 = t52;

    // 0x1406f7939: imul r8, rdx
    r8 = t53;

    // 0x1406f793d: mov rcx, r8
    rcx = v4678;

    // 0x1406f7940: shr rcx, 0x3c
    rcx = t54;

    // 0x1406f7944: mov rax, r8
    rax = v4678;

    // 0x1406f7947: shr rax, 0x20
    rax = t55;

    // 0x1406f794b: shr rax, cl
    rax = t56;

    // 0x1406f7958: mov r10, r13
    r10 = v4219;

    // 0x1406f795b: xor r10, r9
    r10 = t57;

    // 0x1406f795e: imul r10, r9
    r10 = t58;

    // 0x1406f7962: mov rcx, r10
    rcx = v4718;

    // 0x1406f7965: shr rcx, 0x3c
    rcx = t59;

    // 0x1406f7969: mov r11, r10
    r11 = v4718;

    // 0x1406f796c: shr r11, 0x20
    r11 = t60;

    // 0x1406f7970: shr r11, cl
    r11 = t61;

    // 0x1406f7973: xor rax, r8
    rax = t62;

    // 0x1406f7976: imul rax, rdx
    rax = t63;

    // 0x1406f797a: xor r11, r10
    r11 = t64;

    // 0x1406f797d: imul r11, r9
    r11 = t65;

    // 0x1406f7981: xor r11, rax
    r11 = t66;

    // 0x1406f798e: xor rcx, r11
    rcx = t67;

    // 0x1406f7991: mov r11, rcx
    r11 = v4778;

    // 0x1406f79a5: mov r8, r13
    r8 = v4219;

    // 0x1406f79a8: xor r8, rdx
    r8 = t68;

    // 0x1406f79ab: imul r8, rdx
    r8 = t69;

    // 0x1406f79af: mov rcx, r8
    rcx = v4809;

    // 0x1406f79b2: shr rcx, 0x3c
    rcx = t70;

    // 0x1406f79b6: mov r9, r8
    r9 = v4809;

    // 0x1406f79b9: shr r9, 0x20
    r9 = t71;

    // 0x1406f79bd: shr r9, cl
    r9 = t72;

    // 0x1406f79c0: xor r9, r8
    r9 = t73;

    // 0x1406f79c3: imul r9, rdx
    r9 = t74;

    // 0x1406f79c7: xor r9, rax
    r9 = t75;

    // 0x1406f79d4: xor rcx, r9
    rcx = t76;

    // 0x1406f79d7: mov r14, rcx
    r14 = v4858;

    // 0x1406f79eb: mov r8, r13
    r8 = v4219;

    // 0x1406f79ee: mov r15, r13
    r15 = v4219;

    // 0x1406f79f1: xor r8, rdx
    r8 = t77;

    // 0x1406f79f4: imul r8, rdx
    r8 = t78;

    // 0x1406f79f8: mov rcx, r8
    rcx = v4891;

    // 0x1406f79fb: shr rcx, 0x3c
    rcx = t79;

    // 0x1406f79ff: mov r9, r8
    r9 = v4891;

    // 0x1406f7a02: shr r9, 0x20
    r9 = t80;

    // 0x1406f7a06: shr r9, cl
    r9 = t81;

    // 0x1406f7a09: xor r9, r8
    r9 = t82;

    // 0x1406f7a0c: imul r9, rdx
    r9 = t83;

    // 0x1406f7a10: xor r9, rax
    r9 = t84;

    // 0x1406f7a1d: xor rcx, r9
    rcx = t85;

    // 0x1406f7a20: mov r10, rcx
    r10 = v4940;

    // 0x1406f7a3c: imul rdx, qword ptr [rbp - 0x58]
    rdx = v4966;

    // 0x1406f7a41: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3242;

    // 0x1406f7a4a: mov r13, qword ptr [rbp - 0x50]
    r13 = v3209;

    // 0x1406f7a69: mov rcx, r14
    rcx = v4865;

    // 0x1406f7a6c: or rcx, r11
    rcx = t86;

    // 0x1406f7a72: or rcx, r10
    rcx = t87;

    // 0x1406f7a75: sete r9b
    r9 = t88;

    // 0x1406f7a79: mov r14, r9
    r14 = v5041;

    // 0x1406f7a86: mov r10, r15
    r10 = v4882;

    // 0x1406f7a89: xor r10, r9
    r10 = t89;

    // 0x1406f7a8c: imul r10, r9
    r10 = t90;

    // 0x1406f7a90: mov rcx, r10
    rcx = v5056;

    // 0x1406f7a93: shr rcx, 0x3c
    rcx = t91;

    // 0x1406f7a97: mov r11, r10
    r11 = v5056;

    // 0x1406f7a9a: shr r11, 0x20
    r11 = t92;

    // 0x1406f7a9e: shr r11, cl
    r11 = t93;

    // 0x1406f7aa1: xor r11, r10
    r11 = t94;

    // 0x1406f7aa4: imul r11, r9
    r11 = t95;

    // 0x1406f7aa8: xor r11, rax
    r11 = t96;

    // 0x1406f7aab: add r8, rdx
    r8 = v4974;

    // 0x1406f7aae: sub r11, r8
    r11 = t97;

    // 0x1406f7abb: add rdx, r11
    rdx = t98;

    // 0x1406f7ad2: mov r9, rdi
    r9 = v4056;

    // 0x1406f7ad5: xor r9, rax
    r9 = t99;

    // 0x1406f7ad8: imul r9, rax
    r9 = t100;

    // 0x1406f7adc: mov rcx, r9
    rcx = v5158;

    // 0x1406f7adf: shr rcx, 0x3c
    rcx = t101;

    // 0x1406f7ae3: mov r11, r9
    r11 = v5158;

    // 0x1406f7ae6: shr r11, 0x20
    r11 = t102;

    // 0x1406f7aea: shr r11, cl
    r11 = t103;

    // 0x1406f7af1: add rdx, r8
    rdx = v5103;

    // 0x1406f7af4: xor r11, r9
    r11 = t104;

    // 0x1406f7af7: imul r11, rax
    r11 = t105;

    // 0x1406f7b05: mov r9, rdi
    r9 = v4056;

    // 0x1406f7b08: xor r9, r8
    r9 = t106;

    // 0x1406f7b0b: imul r9, r8
    r9 = t107;

    // 0x1406f7b0f: mov rcx, r9
    rcx = v5221;

    // 0x1406f7b12: shr rcx, 0x3c
    rcx = t108;

    // 0x1406f7b16: mov rax, r9
    rax = v5221;

    // 0x1406f7b19: shr rax, 0x20
    rax = t109;

    // 0x1406f7b1d: shr rax, cl
    rax = t110;

    // 0x1406f7b20: xor rax, r9
    rax = t111;

    // 0x1406f7b23: imul rax, r8
    rax = t112;

    // 0x1406f7b2a: mov r10b, byte ptr [rbp - 1]
    r10 = t113;

    // 0x1406f7b5a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3339;

    // 0x1406f7b64: add rcx, r8
    rcx = v5320;

    // 0x1406f7b67: mov r9, rcx
    r9 = v5328;

    // 0x1406f7b6a: xor r11, rax
    r11 = t114;

    // 0x1406f7b77: xor rbx, r11
    rbx = t115;

    // 0x1406f7b88: mov r14, rdi
    r14 = v4056;

    // 0x1406f7b8b: xor r14, r11
    r14 = t116;

    // 0x1406f7b8e: imul r14, r11
    r14 = t117;

    // 0x1406f7b92: mov rcx, r14
    rcx = v5369;

    // 0x1406f7b95: shr rcx, 0x3c
    rcx = t118;

    // 0x1406f7b99: mov r15, r14
    r15 = v5369;

    // 0x1406f7b9c: shr r15, 0x20
    r15 = t119;

    // 0x1406f7ba0: shr r15, cl
    r15 = t120;

    // 0x1406f7ba3: xor r15, r14
    r15 = t121;

    // 0x1406f7ba6: imul r15, r11
    r15 = t122;

    // 0x1406f7baa: xor r15, rax
    r15 = t123;

    // 0x1406f7bb7: xor rcx, r15
    rcx = t124;

    // 0x1406f7bbe: or rcx, rbx
    rcx = t125;

    // 0x1406f7bc1: sete bl
    rbx = t126;

    // 0x1406f7bce: mov r14, rdi
    r14 = v4056;

    // 0x1406f7bd1: xor r14, r11
    r14 = t127;

    // 0x1406f7bd4: imul r14, r11
    r14 = t128;

    // 0x1406f7bd8: mov rcx, r14
    rcx = v5449;

    // 0x1406f7bdb: shr rcx, 0x3c
    rcx = t129;

    // 0x1406f7bdf: mov r15, r14
    r15 = v5449;

    // 0x1406f7be2: shr r15, 0x20
    r15 = t130;

    // 0x1406f7be6: shr r15, cl
    r15 = t131;

    // 0x1406f7be9: xor r15, r14
    r15 = t132;

    // 0x1406f7bec: imul r15, r11
    r15 = t133;

    // 0x1406f7bf0: and bl, r10b
    rbx = t134;

    // 0x1406f7bf3: xor r15, rax
    r15 = t135;

    // 0x1406f7c06: sete r10b
    r10 = t136;

    // 0x1406f7c18: xor rdi, r14
    rdi = t137;

    // 0x1406f7c1b: imul rdi, r14
    rdi = t138;

    // 0x1406f7c1f: mov rcx, rdi
    rcx = v5535;

    // 0x1406f7c22: shr rcx, 0x3c
    rcx = t139;

    // 0x1406f7c26: mov r11, rdi
    r11 = v5535;

    // 0x1406f7c29: shr r11, 0x20
    r11 = t140;

    // 0x1406f7c2d: shr r11, cl
    r11 = t141;

    // 0x1406f7c3a: xor r11, rdi
    r11 = t142;

    // 0x1406f7c3d: imul r11, r14
    r11 = t143;

    // 0x1406f7c41: xor r11, rax
    r11 = t144;

    // 0x1406f7c4b: mov rcx, r11
    rcx = v5595;

    // 0x1406f7c4e: sub rcx, rdx
    rcx = t145;

    // 0x1406f7c51: sub rcx, r8
    rcx = v5615;

    // 0x1406f7c5e: add rax, rcx
    rax = t146;

    // 0x1406f7c61: add r8, rdx
    r8 = v5191;

    // 0x1406f7c72: mov r10, qword ptr [rbp - 0x28]
    r10 = v3430;

    // 0x1406f7c76: mov rbx, r10
    rbx = v5655;

    // 0x1406f7c79: xor rbx, rdi
    rbx = t147;

    // 0x1406f7c7c: imul rbx, rdi
    rbx = t148;

    // 0x1406f7c80: mov rcx, rbx
    rcx = v5666;

    // 0x1406f7c83: shr rcx, 0x3c
    rcx = t149;

    // 0x1406f7c87: mov rdx, rbx
    rdx = v5666;

    // 0x1406f7c8a: shr rdx, 0x20
    rdx = t150;

    // 0x1406f7c8e: shr rdx, cl
    rdx = t151;

    // 0x1406f7c91: add r9, rax
    r9 = v5336;

    // 0x1406f7c94: add r8, rax
    r8 = v5641;

    // 0x1406f7c97: xor rdx, rbx
    rdx = t152;

    // 0x1406f7c9a: imul rdx, rdi
    rdx = t153;

    // 0x1406f7ca8: mov rbx, r10
    rbx = v5655;

    // 0x1406f7cab: xor rbx, rdi
    rbx = t154;

    // 0x1406f7cae: imul rbx, rdi
    rbx = t155;

    // 0x1406f7cb2: mov rcx, rbx
    rcx = v5733;

    // 0x1406f7cb5: shr rcx, 0x3c
    rcx = t156;

    // 0x1406f7cb9: mov rax, rbx
    rax = v5733;

    // 0x1406f7cbc: shr rax, 0x20
    rax = t157;

    // 0x1406f7cc0: shr rax, cl
    rax = t158;

    // 0x1406f7cc3: xor rax, rbx
    rax = t159;

    // 0x1406f7cc6: imul rax, rdi
    rax = t160;

    // 0x1406f7cca: xor rdx, rax
    rdx = t161;

    // 0x1406f7cd7: mov r14, r10
    r14 = v5655;

    // 0x1406f7cda: xor r14, rbx
    r14 = t162;

    // 0x1406f7cdd: imul r14, rbx
    r14 = t163;

    // 0x1406f7ce1: mov rcx, r14
    rcx = v5791;

    // 0x1406f7ce4: shr rcx, 0x3c
    rcx = t164;

    // 0x1406f7ce8: mov rdi, r14
    rdi = v5791;

    // 0x1406f7ceb: shr rdi, 0x20
    rdi = t165;

    // 0x1406f7cef: shr rdi, cl
    rdi = t166;

    // 0x1406f7cfc: xor r15, rdx
    r15 = t167;

    // 0x1406f7cff: xor rdi, r14
    rdi = t168;

    // 0x1406f7d02: imul rdi, rbx
    rdi = t169;

    // 0x1406f7d06: xor rdi, rax
    rdi = t170;

    // 0x1406f7d13: xor r10, rdx
    r10 = t171;

    // 0x1406f7d16: imul r10, rdx
    r10 = t172;

    // 0x1406f7d1a: mov rcx, r10
    rcx = v5856;

    // 0x1406f7d1d: shr rcx, 0x3c
    rcx = t173;

    // 0x1406f7d21: mov rbx, r10
    rbx = v5856;

    // 0x1406f7d24: shr rbx, 0x20
    rbx = t174;

    // 0x1406f7d28: shr rbx, cl
    rbx = t175;

    // 0x1406f7d35: xor rcx, rdi
    rcx = t176;

    // 0x1406f7d38: or rcx, r15
    rcx = t177;

    // 0x1406f7d3b: xor rbx, r10
    rbx = t178;

    // 0x1406f7d3e: imul rbx, rdx
    rbx = t179;

    // 0x1406f7d42: xor rbx, rax
    rbx = t180;

    // 0x1406f7d4f: xor rax, rbx
    rax = t181;

    // 0x1406f7d52: mov rdx, r13
    rdx = v4982;

    // 0x1406f7d5d: mov r10, qword ptr [rbp - 0x48]
    r10 = v3310;

    // 0x1406f7d7c: add r9, r15
    r9 = v5695;

    // 0x1406f7d7f: mov r12, r9
    r12 = v5979;

    // 0x1406f7d82: or rax, rcx
    rax = t182;

    // 0x1406f7db4: mov r14, rdi
    r14 = v5998;

    // 0x1406f7dbe: mov rcx, r14
    rcx = v6042;

    // 0x1406f7dc5: mov rdx, r14
    rdx = v6042;

    // 0x1406f7dd9: mov rax, rdi
    rax = v5998;

    // 0x1406f7de3: mov rcx, rax
    rcx = v6082;

    // 0x1406f7dea: mov rsi, rax
    rsi = v6082;

    // 0x1406f7e12: setne r11b
    r11 = t183;

    // 0x1406f7e24: mov rdx, rdi
    rdx = v5998;

    // 0x1406f7e35: mov rcx, rdx
    rcx = v6178;

    // 0x1406f7e3c: mov rbx, rdx
    rbx = v6178;

    // 0x1406f7e76: mov rcx, rdi
    rcx = v6250;

    // 0x1406f7e7d: mov rbx, rdi
    rbx = v6250;

    // 0x1406f7ea8: add r15, r8
    r15 = v5703;

    // 0x1406f7ebe: or al, byte ptr [rbp - 0x28]
    rax = t184;

    // 0x1406f7ec1: movzx eax, al
    rax = t185;

    // 0x1406f7ecb: mov r8, rax
    r8 = v6361;

    // 0x1406f7ece: add rcx, r12
    rcx = v5987;

    // 0x1406f7edf: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3510;

    // 0x1406f7eff: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3352;

    // 0x1406f7f06: mov rsi, rdi
    rsi = v6409;

    // 0x1406f7f09: imul rsi, rcx
    rsi = t186;

    // 0x1406f7f0d: add rsi, rdx
    rsi = v6413;

    // 0x1406f7f10: imul rsi, qword ptr [rbp - 0x58]
    rsi = v6417;

    // 0x1406f7f15: add rax, rsi
    rax = v6425;

    // 0x1406f7f18: sub rdx, rsi
    rdx = t187;

    // 0x1406f7f1b: mov r9, qword ptr [rbp - 0x108]
    r9 = v3905;

    // 0x1406f7f22: imul r9, rcx
    r9 = t188;

    // 0x1406f7f30: imul rcx, rdi
    rcx = t189;

    // 0x1406f7f34: lea r15, [rdx + rdi]
    r15 = t190;

    // 0x1406f7f38: add r9, rdx
    r9 = t191;

    // 0x1406f7f3b: mov rdi, r9
    rdi = v6459;

    // 0x1406f7f3e: add rcx, rdx
    rcx = t192;

    // 0x1406f7f41: mov r13, qword ptr [rbp - 0x88]
    r13 = v5129;

    // 0x1406f7f48: mov r9, r13
    r9 = v6477;

    // 0x1406f7f4b: or r9, qword ptr [rbp - 0x38]
    r9 = v5001;

    // 0x1406f7f5f: sub rdi, r9
    rdi = v6467;

    // 0x1406f7f62: mov r10, qword ptr [rbp - 0x90]
    r10 = v5301;

    // 0x1406f7f6d: sub rcx, r9
    rcx = v6469;

    // 0x1406f7f74: sub rcx, rdi
    rcx = v6529;

    // 0x1406f7f77: add rax, rsi
    rax = v6429;

    // 0x1406f7f7a: sub r15, rsi
    r15 = v6457;

    // 0x1406f7f7d: mov r9, qword ptr [rbp - 0x80]
    r9 = v5566;

    // 0x1406f7f85: add rax, rcx
    rax = v6547;

    // 0x1406f7f88: sub r15, rcx
    r15 = v6555;

    // 0x1406f7f8b: mov rcx, r8
    rcx = v6372;

    // 0x1406f7f8e: mov r12, r8
    r12 = v6372;

    // 0x1406f7f91: mov r8, qword ptr [rbp - 0x70]
    r8 = v5962;

    // 0x1406f7f95: or rcx, r8
    rcx = v6589;

    // 0x1406f7f9c: add r15, rax
    r15 = v6569;

    // 0x1406f7f9f: mov al, byte ptr [rbp - 1]
    rax = t193;

    // 0x1406f7fa2: or al, byte ptr [rbp - 0x30]
    rax = t194;

    // 0x1406f7faa: or sil, byte ptr [rbp - 2]
    rsi = t195;

    // 0x1406f7fae: or sil, al
    rsi = t196;

    // 0x1406f7fb1: mov r11b, byte ptr [rbp - 0x10]
    r11 = t197;

    // 0x1406f7fb5: mov eax, r11d
    rax = t198;

    // 0x1406f7fb8: or al, bl
    rax = t199;

    // 0x1406f7fc2: movzx eax, sil
    rax = t200;

    // 0x1406f7fc8: or rax, rcx
    rax = v6591;

    // 0x1406f7fe3: add rdx, rcx
    rdx = v6689;

    // 0x1406f7fe6: imul rdx, qword ptr [rbp - 0x128]
    rdx = t201;

    // 0x1406f7ff1: mov ecx, r11d
    rcx = t202;

    // 0x1406f7ff4: or cl, bl
    rcx = t203;

    // 0x1406f8009: or rcx, r13
    rcx = v6739;

    // 0x1406f800c: or rcx, r12
    rcx = v6746;

    // 0x1406f800f: or rcx, r9
    rcx = v6753;

    // 0x1406f801c: imul rsi, rcx
    rsi = v6767;

    // 0x1406f802d: imul rax, qword ptr [rbp - 0x98]
    rax = v3378;

    // 0x1406f803f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3404;

    // 0x1406f8069: add rdi, r13
    rdi = v6789;

    // 0x1406f806c: sub rsi, r13
    rsi = v6811;

    // 0x1406f8087: add r13, rdi
    r13 = v6815;

    // 0x1406f808a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4940;

    // 0x1406f8091: or rsi, qword ptr [rbp - 0xf8]
    rsi = t204;

    // 0x1406f8098: mov rdi, r9
    rdi = v6563;

    // 0x1406f809b: or rdi, r10
    rdi = v6523;

    // 0x1406f809e: or rsi, qword ptr [rbp - 0x100]
    rsi = t205;

    // 0x1406f80a5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2673;

    // 0x1406f80ac: mov r8, qword ptr [rbp - 0x78]
    r8 = v6374;

    // 0x1406f80c6: mov r13, rsi
    r13 = v6889;

    // 0x1406f80c9: setne al
    rax = t206;

    // 0x1406f80cc: or al, bl
    rax = t207;

    // 0x1406f80d2: mov r15, qword ptr [rbp - 0x58]
    r15 = v3187;

    // 0x1406f80d9: movzx esi, al
    rsi = t208;

    // 0x1406f80dc: and esi, edx
    rsi = t209;

    // 0x1406f80de: or rsi, rdi
    rsi = v6975;

    // 0x1406f80e1: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2792;

    // 0x1406f8112: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5998;

    // 0x1406f812b: sub rdx, rbx
    rdx = v7003;

    // 0x1406f812e: add rsi, rdx
    rsi = v7011;

    // 0x1406f8131: add r10, rdx
    r10 = v7017;

    // 0x1406f8134: add rax, rbx
    rax = v6989;

    // 0x1406f8137: mov r8, qword ptr [rbp - 0x70]
    r8 = v5962;

    // 0x1406f813f: sub r10, rsi
    r10 = v7037;

    // 0x1406f8142: add rax, rsi
    rax = v7055;

    // 0x1406f8149: add rax, r10
    rax = v7075;

    // 0x1406f815d: imul rax, rcx
    rax = v7098;

    // 0x1406f816e: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v3443;

    // 0x1406f8187: imul rax, rcx
    rax = v7129;

    // 0x1406f8198: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v3456;

    // 0x1406f81ab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3242;

    // 0x1406f81b2: mov r10, qword ptr [rbp - 0x50]
    r10 = v3209;

    // 0x1406f81be: mov r12, qword ptr [rbp - 0x88]
    r12 = v5129;

    // 0x1406f81cb: mov bl, byte ptr [rbp - 2]
    rbx = t210;

    // 0x1406f81ce: or bl, byte ptr [rbp - 1]
    rbx = t211;

    // 0x1406f81d4: or dl, byte ptr [rbp - 0x30]
    rdx = t212;

    // 0x1406f81d7: or dl, bl
    rdx = t213;

    // 0x1406f81d9: movzx edx, dl
    rdx = t214;

    // 0x1406f81ea: or r14b, byte ptr [rbp - 0x28]
    r14 = t215;

    // 0x1406f81ee: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3310;

    // 0x1406f81f2: mov r9, r10
    r9 = v7169;

    // 0x1406f81f8: movzx eax, r14b
    rax = t216;

    // 0x1406f8229: add rax, rsi
    rax = v7315;

    // 0x1406f8236: adc rsi, rdx
    rsi = v7325;

    // 0x1406f8240: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3495;

    // 0x1406f824b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3482;

    // 0x1406f8259: add rdx, rcx
    rdx = v7354;

    // 0x1406f825c: add rdx, rsi
    rdx = v7348;

    // 0x1406f827e: mov r11, r15
    r11 = v6961;

    // 0x1406f8281: imul rcx, r15
    rcx = v7403;

    // 0x1406f8292: mov r15, qword ptr [rbp - 0x38]
    r15 = v5001;

    // 0x1406f829a: add rax, rcx
    rax = v7413;

    // 0x1406f82b2: mov rsi, rax
    rsi = v7433;

    // 0x1406f82b8: mov r9, rsi
    r9 = v7457;

    // 0x1406f82bb: sub r9, rcx
    r9 = v7465;

    // 0x1406f82cb: add rdx, qword ptr [rbp - 0xe8]
    rdx = t217;

    // 0x1406f82d7: sub rsi, rcx
    rsi = v7457;

    // 0x1406f82da: sub rsi, rdx
    rsi = v7497;

    // 0x1406f82ee: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3339;

    // 0x1406f82f5: sub r9, r10
    r9 = v7467;

    // 0x1406f82fb: sub r9, rdx
    r9 = v7537;

    // 0x1406f830e: add rax, rcx
    rax = v7563;

    // 0x1406f8311: add rax, rdx
    rax = v7571;

    // 0x1406f8314: add rax, r10
    rax = v7579;

    // 0x1406f8324: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6587;

    // 0x1406f832f: add rcx, rsi
    rcx = v7597;

    // 0x1406f834d: mov rcx, r11
    rcx = v7411;

    // 0x1406f835a: imul r9, r11
    r9 = v7653;

    // 0x1406f836f: sub r9, rax
    r9 = v7655;

    // 0x1406f838d: imul rcx, rsi
    rcx = v7695;

    // 0x1406f8391: sub r9, rdx
    r9 = v7673;

    // 0x1406f839b: sub r9, rsi
    r9 = v7701;

    // 0x1406f83af: sub r9, rdi
    r9 = v7721;

    // 0x1406f83b2: mov r10, r9
    r10 = v7743;

    // 0x1406f83cd: add rcx, rax
    rcx = v7767;

    // 0x1406f83d0: add rcx, rdx
    rcx = v7775;

    // 0x1406f83d3: add rcx, rsi
    rcx = v7783;

    // 0x1406f83d6: add rcx, rdi
    rcx = v7791;

    // 0x1406f83e7: add rax, r9
    rax = v7815;

    // 0x1406f83ed: mov r12, r13
    r12 = v6948;

    // 0x1406f83f7: pop rbp
    rbp = v2057;

    // 0x142ab0a8a: mov rbp, rsp
    rbp = v7848;

    // 0x142ab0a94: mov r14, qword ptr [r12 + 0xa8]
    r14 = v6856;

    // 0x142ab0a9c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v7079;

    // 0x142ab0aaf: mov rax, r14
    rax = v7870;

    // 0x142ab0ab5: mov r10, qword ptr [r12 + 0x198]
    r10 = v7611;

    // 0x142ab0ae8: mov rdi, rcx
    rdi = v7926;

    // 0x142ab0aeb: mov r9, rcx
    r9 = v7926;

    // 0x142ab0aee: xor rdi, rsi
    rdi = v7928;

    // 0x142ab0af5: mov rcx, rdi
    rcx = v7941;

    // 0x142ab0afc: mov r8, rdi
    r8 = v7941;

    // 0x142ab0b09: mov r11, r8
    r11 = v7970;

    // 0x142ab0b16: mov r8, r9
    r8 = v7932;

    // 0x142ab0b19: mov r15, r9
    r15 = v7932;

    // 0x142ab0b1c: xor r8, rdi
    r8 = v7979;

    // 0x142ab0b23: mov rcx, r8
    rcx = v7992;

    // 0x142ab0b2a: mov r9, r8
    r9 = v7992;

    // 0x142ab0b65: mov rdi, r15
    rdi = v7983;

    // 0x142ab0b68: xor rdi, rsi
    rdi = v8064;

    // 0x142ab0b6f: mov rcx, rdi
    rcx = v8086;

    // 0x142ab0b76: mov r8, rdi
    r8 = v8086;

    // 0x142ab0bb3: mov rdi, r15
    rdi = v7983;

    // 0x142ab0bb6: xor rdi, rsi
    rdi = v8177;

    // 0x142ab0bbd: mov rcx, rdi
    rcx = v8188;

    // 0x142ab0bc4: mov r8, rdi
    r8 = v8188;

    // 0x142ab0bf8: imul rdx, rsi
    rdx = v7918;

    // 0x142ab0bfc: mov r8, rsi
    r8 = v8262;

    // 0x142ab0c3d: mov r9, rsi
    r9 = v8303;

    // 0x142ab0c4e: mov rsi, r15
    rsi = v8356;

    // 0x142ab0c51: mov rbx, r13
    rbx = v7885;

    // 0x142ab0c5d: imul rsi, rcx
    rsi = v8370;

    // 0x142ab0c74: mov rdi, qword ptr [r12]
    rdi = v6891;

    // 0x142ab0c7f: mov rdi, qword ptr [r12 + 8]
    rdi = v6602;

    // 0x142ab0c88: mov rdi, qword ptr [r12 + 0x30]
    rdi = v6699;

    // 0x142ab0c94: mov rdi, qword ptr [r12 + 0x50]
    rdi = v6783;

    // 0x142ab0ca0: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142ab0cac: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142ab0cbb: mov rdi, qword ptr [r12 + 0x120]
    rdi = v7145;

    // 0x142ab0cca: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142ab0cd6: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142ab0ce5: mov rdi, qword ptr [r12 + 0x168]
    rdi = v7371;

    // 0x142ab0cf4: mov rdi, qword ptr [r12 + 0x160]
    rdi = v7358;

    // 0x142ab0d31: imul rax, r8
    rax = v8570;

    // 0x142ab0d50: mov r8, r15
    r8 = v8356;

    // 0x142ab0d59: sub rdx, rsi
    rdx = v8633;

    // 0x142ab0d5f: add r13, rsi
    r13 = v8649;

    // 0x142ab0d66: add r13, rdx
    r13 = v8657;

    // 0x142ab0d83: mov rdi, r10
    rdi = v7897;

    // 0x142ab0da7: add rcx, rsi
    rcx = v8725;

    // 0x142ab0dbb: mov rax, r8
    rax = v8625;

    // 0x142ab0dd5: add rcx, rdx
    rcx = v8781;

    // 0x142ab0de9: mov rsi, rdi
    rsi = v8695;

    // 0x142ab0dec: mov rax, r8
    rax = v8625;

    // 0x142ab0e06: add r10, rdx
    r10 = v8843;

    // 0x142ab0e16: mov rax, r8
    rax = v8625;

    // 0x142ab0e30: add r9, rdx
    r9 = v8892;

    // 0x142ab0e3d: mov rdx, rsi
    rdx = v8817;

    // 0x142ab0e43: mov rax, r8
    rax = v8625;

    // 0x142ab0e5d: add rdi, rsi
    rdi = v8943;

    // 0x142ab0e6d: mov rcx, r8
    rcx = v8625;

    // 0x142ab0e92: add rax, rsi
    rax = v9003;

    // 0x142ab0ec1: add rcx, rax
    rcx = v9083;

    // 0x142ab0ecf: mov rcx, r8
    rcx = v9110;

    // 0x142ab0eda: mov r11, qword ptr [rbp - 0x38]
    r11 = v8455;

    // 0x142ab0ede: mov ebx, r11d
    rbx = t218;

    // 0x142ab0ee1: and ebx, eax
    rbx = t219;

    // 0x142ab0ee3: lea esi, [r11 + 0x2a]
    rsi = t220;

    // 0x142ab0ee7: and esi, eax
    rsi = t221;

    // 0x142ab0ee9: mov r14, r11
    r14 = v9124;

    // 0x142ab0eec: shr r14, 0x16
    r14 = t222;

    // 0x142ab0ef7: mov r12d, r14d
    r12 = t223;

    // 0x142ab0efa: and r12d, eax
    r12 = t224;

    // 0x142ab0eff: adc r14d, 0
    r14 = t225;

    // 0x142ab0f03: and eax, r14d
    rax = t226;

    // 0x142ab0f06: shl r14, 0x16
    r14 = t227;

    // 0x142ab0f0a: or rsi, r14
    rsi = t228;

    // 0x142ab0f0d: mov rbx, r11
    rbx = v9124;

    // 0x142ab0f10: shr rbx, 0x2c
    rbx = t229;

    // 0x142ab0f17: adc ebx, 0
    rbx = t230;

    // 0x142ab0f24: and rax, rsi
    rax = t231;

    // 0x142ab0f27: sub rax, r8
    rax = t232;

    // 0x142ab0f2a: shl rbx, 0x2c
    rbx = t233;

    // 0x142ab0f2e: add rax, rbx
    rax = t234;

    // 0x142ab0f31: imul rax, qword ptr [rbp - 0x30]
    rax = v9268;

    // 0x142ab0f36: add rax, rcx
    rax = t235;

    // 0x142ab0f4a: mov rax, qword ptr [rbp - 0x40]
    rax = v8494;

    // 0x142ab0f4e: add rax, rbx
    rax = t236;

    // 0x142ab0f51: neg rax
    rax = t237;

    // 0x142ab0f54: add rax, rbp
    rax = t238;

    // 0x142ab0f57: add rax, -0xc8
    rax = t239;

    // 0x142ab0f67: add r14, rax
    r14 = t240;

    // 0x142ab0f74: mov r15, qword ptr [rbp - 0x28]
    r15 = v7872;

    // 0x142ab0f78: mov rdx, r15
    rdx = v9354;

    // 0x142ab0f7b: xor rdx, r8
    rdx = v9352;

    // 0x142ab0f82: mov rcx, rdx
    rcx = v9365;

    // 0x142ab0f89: mov r12, rdx
    r12 = v9365;

    // 0x142ab0f9d: mov rax, r15
    rax = v9354;

    // 0x142ab0fa0: xor rax, rsi
    rax = v9394;

    // 0x142ab0fa7: mov rcx, rax
    rcx = v9405;

    // 0x142ab0fae: mov r11, rax
    r11 = v9405;

    // 0x142ab0fc9: mov r8, r11
    r8 = v9452;

    // 0x142ab0fe3: mov rsi, r15
    rsi = v9354;

    // 0x142ab0fe6: xor rsi, rdx
    rsi = v9474;

    // 0x142ab0fed: mov rcx, rsi
    rcx = v9485;

    // 0x142ab0ff4: mov r11, rsi
    r11 = v9485;

    // 0x142ab1019: mov r11, qword ptr [rbp - 8]
    r11 = v9280;

    // 0x142ab1029: or rcx, rax
    rcx = v9467;

    // 0x142ab103a: mov rdx, r15
    rdx = v9354;

    // 0x142ab103d: xor rdx, rax
    rdx = v9585;

    // 0x142ab1044: mov rcx, rdx
    rcx = v9596;

    // 0x142ab104b: mov rsi, rdx
    rsi = v9596;

    // 0x142ab105f: mov r15, qword ptr [rbp - 0x18]
    r15 = v8729;

    // 0x142ab1088: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8789;

    // 0x142ab10de: mov rax, qword ptr [rbp - 0x40]
    rax = v8494;

    // 0x142ab10e9: sub rax, rcx
    rax = t241;

    // 0x142ab10ec: add rax, rbx
    rax = t242;

    // 0x142ab10ef: imul r14, rdx
    r14 = v9344;

    // 0x142ab10f3: add rax, r14
    rax = t243;

    // 0x142ab10f6: sub rax, r11
    rax = v9765;

    // 0x142ab1103: mov rdi, r8
    rdi = v9717;

    // 0x142ab1106: xor rdi, rdx
    rdi = v9781;

    // 0x142ab110d: mov rcx, rdi
    rcx = v9792;

    // 0x142ab1114: mov rsi, rdi
    rsi = v9792;

    // 0x142ab1128: add rcx, rax
    rcx = t244;

    // 0x142ab112b: mov r11, rcx
    r11 = v9823;

    // 0x142ab113f: mov rdi, r8
    rdi = v9717;

    // 0x142ab1142: mov r10, r8
    r10 = v9717;

    // 0x142ab1145: xor rdi, rdx
    rdi = v9844;

    // 0x142ab114c: mov rcx, rdi
    rcx = v9857;

    // 0x142ab1153: mov rax, rdi
    rax = v9857;

    // 0x142ab1171: mov r9, r10
    r9 = v9848;

    // 0x142ab1174: xor r9, r8
    r9 = v9904;

    // 0x142ab117b: mov rcx, r9
    rcx = v9915;

    // 0x142ab1182: mov rdi, r9
    rdi = v9915;

    // 0x142ab11ad: mov r8, r10
    r8 = v9848;

    // 0x142ab11b7: xor r8, rsi
    r8 = v9972;

    // 0x142ab11be: mov rcx, r8
    rcx = v9994;

    // 0x142ab11c5: mov r9, r8
    r9 = v9994;

    // 0x142ab11f3: mov r13, qword ptr [rbp - 0xb0]
    r13 = v8303;

    // 0x142ab1215: mov r8, r10
    r8 = v9848;

    // 0x142ab1218: xor r8, rsi
    r8 = v10092;

    // 0x142ab121f: mov rcx, r8
    rcx = v10103;

    // 0x142ab1226: mov r9, r8
    r9 = v10103;

    // 0x142ab125d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7983;

    // 0x142ab1261: xor rdi, rax
    rdi = v10180;

    // 0x142ab1268: mov rcx, rdi
    rcx = v10191;

    // 0x142ab126f: mov rdx, rdi
    rdx = v10191;

    // 0x142ab1284: mov rcx, rdx
    rcx = v10231;

    // 0x142ab128e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8322;

    // 0x142ab1294: mov r14, qword ptr [rbp - 0x80]
    r14 = v8910;

    // 0x142ab12a5: sub rdx, rsi
    rdx = v10264;

    // 0x142ab12bd: mov rax, qword ptr [rbp - 0xc0]
    rax = v8403;

    // 0x142ab12c4: add rax, rsi
    rax = v10299;

    // 0x142ab12cb: add rsi, rdx
    rsi = v10295;

    // 0x142ab12ce: mov rax, rcx
    rax = v10238;

    // 0x142ab12d1: sub rax, rsi
    rax = v10328;

    // 0x142ab12eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v8455;

    // 0x142ab12ef: mov r8, r11
    r8 = v10350;

    // 0x142ab12f2: xor r8, rdi
    r8 = t245;

    // 0x142ab12f5: imul r8, rdi
    r8 = t246;

    // 0x142ab12f9: mov rcx, r8
    rcx = v10361;

    // 0x142ab12fc: shr rcx, 0x3c
    rcx = t247;

    // 0x142ab1300: mov rax, r8
    rax = v10361;

    // 0x142ab1303: shr rax, 0x20
    rax = t248;

    // 0x142ab1307: shr rax, cl
    rax = t249;

    // 0x142ab1314: mov r10, r11
    r10 = v10350;

    // 0x142ab1317: mov r12, r11
    r12 = v10350;

    // 0x142ab131a: xor r10, r9
    r10 = t250;

    // 0x142ab131d: imul r10, r9
    r10 = t251;

    // 0x142ab1321: mov rcx, r10
    rcx = v10403;

    // 0x142ab1324: shr rcx, 0x3c
    rcx = t252;

    // 0x142ab1328: mov r11, r10
    r11 = v10403;

    // 0x142ab132b: shr r11, 0x20
    r11 = t253;

    // 0x142ab132f: shr r11, cl
    r11 = t254;

    // 0x142ab1332: xor rax, r8
    rax = t255;

    // 0x142ab1335: imul rax, rdi
    rax = t256;

    // 0x142ab1339: xor r11, r10
    r11 = t257;

    // 0x142ab133c: imul r11, r9
    r11 = t258;

    // 0x142ab1340: xor r11, rax
    r11 = t259;

    // 0x142ab134d: xor rdi, r11
    rdi = t260;

    // 0x142ab135a: mov r9, r12
    r9 = v10394;

    // 0x142ab135d: xor r9, r8
    r9 = t261;

    // 0x142ab1360: imul r9, r8
    r9 = t262;

    // 0x142ab1364: mov rcx, r9
    rcx = v10481;

    // 0x142ab1367: shr rcx, 0x3c
    rcx = t263;

    // 0x142ab136b: mov r10, r9
    r10 = v10481;

    // 0x142ab136e: shr r10, 0x20
    r10 = t264;

    // 0x142ab1372: shr r10, cl
    r10 = t265;

    // 0x142ab1375: xor r10, r9
    r10 = t266;

    // 0x142ab1378: imul r10, r8
    r10 = t267;

    // 0x142ab137c: xor r10, rax
    r10 = t268;

    // 0x142ab1389: xor r9, r10
    r9 = t269;

    // 0x142ab1396: mov r10, r12
    r10 = v10394;

    // 0x142ab1399: xor r10, r8
    r10 = t270;

    // 0x142ab139c: imul r10, r8
    r10 = t271;

    // 0x142ab13a0: mov rcx, r10
    rcx = v10548;

    // 0x142ab13a3: shr rcx, 0x3c
    rcx = t272;

    // 0x142ab13a7: mov r11, r10
    r11 = v10548;

    // 0x142ab13aa: shr r11, 0x20
    r11 = t273;

    // 0x142ab13ae: shr r11, cl
    r11 = t274;

    // 0x142ab13b1: or r9, rdi
    r9 = t275;

    // 0x142ab13b4: xor r11, r10
    r11 = t276;

    // 0x142ab13b7: imul r11, r8
    r11 = t277;

    // 0x142ab13bb: xor r11, rax
    r11 = t278;

    // 0x142ab13c8: xor rcx, r11
    rcx = t279;

    // 0x142ab13cb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8262;

    // 0x142ab13cf: mov r10, rbx
    r10 = v10251;

    // 0x142ab13e0: or rcx, r9
    rcx = t280;

    // 0x142ab13e3: sete r11b
    r11 = t281;

    // 0x142ab13f1: mov r8, r12
    r8 = v10394;

    // 0x142ab13f4: xor r8, rdi
    r8 = t282;

    // 0x142ab13f7: imul r8, rdi
    r8 = t283;

    // 0x142ab13fb: mov rcx, r8
    rcx = v10664;

    // 0x142ab13fe: shr rcx, 0x3c
    rcx = t284;

    // 0x142ab1402: mov r9, r8
    r9 = v10664;

    // 0x142ab1405: shr r9, 0x20
    r9 = t285;

    // 0x142ab1409: shr r9, cl
    r9 = t286;

    // 0x142ab140c: xor r9, r8
    r9 = t287;

    // 0x142ab140f: imul r9, rdi
    r9 = t288;

    // 0x142ab1413: xor r9, rax
    r9 = t289;

    // 0x142ab141d: add rsi, r15
    rsi = v10633;

    // 0x142ab1420: mov rbx, r15
    rbx = v10633;

    // 0x142ab1423: mov rax, r9
    rax = v10704;

    // 0x142ab1426: sub rax, rsi
    rax = v10732;

    // 0x142ab1433: add rdi, rax
    rdi = t290;

    // 0x142ab144b: sub r10, rsi
    r10 = v10774;

    // 0x142ab144e: sub r10, rdi
    r10 = v10776;

    // 0x142ab145b: mov r12, qword ptr [rbp - 0x28]
    r12 = v7872;

    // 0x142ab145f: mov r8, r12
    r8 = v10794;

    // 0x142ab1462: xor r8, rax
    r8 = v10792;

    // 0x142ab1469: mov rcx, r8
    rcx = v10805;

    // 0x142ab1470: mov r9, r8
    r9 = v10805;

    // 0x142ab149a: mov r8, r9
    r8 = v10845;

    // 0x142ab149d: sub r8, rsi
    r8 = v10889;

    // 0x142ab14a0: sub r8, rdi
    r8 = v10891;

    // 0x142ab14a3: sub r8, r10
    r8 = v10899;

    // 0x142ab14b0: mov r14, r12
    r14 = v10794;

    // 0x142ab14b3: xor r14, r11
    r14 = v10915;

    // 0x142ab14ba: mov rcx, r14
    rcx = v10926;

    // 0x142ab14c1: mov rax, r14
    rax = v10926;

    // 0x142ab14e9: mov r11, r12
    r11 = v10794;

    // 0x142ab14ec: xor r11, r8
    r11 = v10976;

    // 0x142ab14f3: mov rcx, r11
    rcx = v10987;

    // 0x142ab14fa: mov r14, r11
    r14 = v10987;

    // 0x142ab150b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9723;

    // 0x142ab1516: mov r15, r13
    r15 = v10059;

    // 0x142ab1534: mov r13, r8
    r13 = v11077;

    // 0x142ab1548: mov r11, r12
    r11 = v10794;

    // 0x142ab154b: xor r11, r8
    r11 = v11092;

    // 0x142ab1552: mov rcx, r11
    rcx = v11103;

    // 0x142ab1559: mov r14, r11
    r14 = v11103;

    // 0x142ab159b: mov r14, r12
    r14 = v10794;

    // 0x142ab159e: xor r14, r8
    r14 = v11187;

    // 0x142ab15a5: mov rcx, r14
    rcx = v11198;

    // 0x142ab15ac: mov r15, r14
    r15 = v11198;

    // 0x142ab15d7: mov r8, qword ptr [rbp - 0x68]
    r8 = v9022;

    // 0x142ab15f0: mov r8, qword ptr [rbp - 0x60]
    r8 = v9091;

    // 0x142ab1603: mov r8, qword ptr [rbp - 8]
    r8 = v9554;

    // 0x142ab1607: lea rcx, [r8 + rcx]
    rcx = v11289;

    // 0x142ab160b: mov r8, qword ptr [rbp - 0x58]
    r8 = v10061;

    // 0x142ab162b: mov r15, rcx
    r15 = v11319;

    // 0x142ab1638: mov r14, r12
    r14 = v10794;

    // 0x142ab163b: xor r14, r11
    r14 = v11328;

    // 0x142ab1642: mov rcx, r14
    rcx = v11339;

    // 0x142ab1649: mov r13, r14
    r13 = v11339;

    // 0x142ab1661: mov rax, r13
    rax = v11379;

    // 0x142ab1664: sub rax, rsi
    rax = v11397;

    // 0x142ab1667: sub rax, rdi
    rax = v11399;

    // 0x142ab166a: sub rax, r10
    rax = v11407;

    // 0x142ab166d: sub rax, r9
    rax = v11415;

    // 0x142ab167d: add rdx, qword ptr [rbp - 0x48]
    rdx = v10301;

    // 0x142ab1681: add rdx, rbx
    rdx = v11441;

    // 0x142ab1684: add rdx, rdi
    rdx = v11449;

    // 0x142ab1687: add rdx, r10
    rdx = v11457;

    // 0x142ab168a: add rdx, r9
    rdx = v11465;

    // 0x142ab1691: mov r14, r15
    r14 = v11326;

    // 0x142ab1698: add rdx, rcx
    rdx = v11473;

    // 0x142ab16a5: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8416;

    // 0x142ab16a9: imul rax, rbx
    rax = t291;

    // 0x142ab16ad: mov r13, qword ptr [rbp - 0xa8]
    r13 = v10282;

    // 0x142ab16b4: mov rdi, r13
    rdi = v11514;

    // 0x142ab16d7: add rdi, rax
    rdi = v11510;

    // 0x142ab16e8: imul rax, rbx
    rax = t292;

    // 0x142ab16ec: add rax, r9
    rax = v11546;

    // 0x142ab16ef: mov r12, qword ptr [rbp - 0x30]
    r12 = v10615;

    // 0x142ab16f7: imul rcx, rbx
    rcx = t293;

    // 0x142ab16fb: sub r9, rax
    r9 = v11524;

    // 0x142ab16fe: add rcx, r9
    rcx = v11564;

    // 0x142ab1701: mov r10, rcx
    r10 = v11576;

    // 0x142ab1709: imul rsi, rbx
    rsi = t294;

    // 0x142ab171b: add rsi, r9
    rsi = v11590;

    // 0x142ab171e: sub rsi, r10
    rsi = v11600;

    // 0x142ab1721: add rsi, r11
    rsi = t295;

    // 0x142ab1729: sub rcx, r10
    rcx = v11576;

    // 0x142ab172c: sub rcx, rsi
    rcx = v11628;

    // 0x142ab1739: imul r11, rbx
    r11 = t296;

    // 0x142ab173d: add r11, r9
    r11 = v11646;

    // 0x142ab1740: add rax, rdi
    rax = v11534;

    // 0x142ab1743: sub r11, r10
    r11 = v11650;

    // 0x142ab1746: add rax, r10
    rax = v11658;

    // 0x142ab1749: mov r15, qword ptr [rbp - 0x18]
    r15 = v11029;

    // 0x142ab1751: sub r11, rcx
    r11 = v11666;

    // 0x142ab1754: sub r11, rsi
    r11 = v11688;

    // 0x142ab1757: add rax, rsi
    rax = v11674;

    // 0x142ab175a: add rax, rcx
    rax = v11704;

    // 0x142ab1761: add rax, r11
    rax = v11712;

    // 0x142ab177c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7833;

    // 0x142ab1794: mov rbx, qword ptr [rbp - 0x120]
    rbx = v8429;

    // 0x142ab179b: imul rax, rbx
    rax = t297;

    // 0x142ab179f: mov rdx, r13
    rdx = v11514;

    // 0x142ab17c2: add rdx, rax
    rdx = v11789;

    // 0x142ab17cf: mov r14, qword ptr [rbp - 0xf8]
    r14 = v7870;

    // 0x142ab17e4: mov r10, rbx
    r10 = v11787;

    // 0x142ab17e7: imul r10, rax
    r10 = t298;

    // 0x142ab17eb: add rdi, r10
    rdi = t299;

    // 0x142ab17f8: add rcx, rdi
    rcx = t300;

    // 0x142ab1809: add r11, r10
    r11 = t301;

    // 0x142ab1816: add rdi, r11
    rdi = t302;

    // 0x142ab181c: imul rax, rbx
    rax = t303;

    // 0x142ab1820: imul rbx, r9
    rbx = t304;

    // 0x142ab1824: add rcx, rsi
    rcx = v11845;

    // 0x142ab1827: mov r9, r12
    r9 = v11558;

    // 0x142ab182e: sub rsi, rcx
    rsi = v11801;

    // 0x142ab1831: add rdi, rsi
    rdi = v11869;

    // 0x142ab1834: add rax, rsi
    rax = v11884;

    // 0x142ab1837: add rbx, rsi
    rbx = v11888;

    // 0x142ab183a: add rcx, rdx
    rcx = v11811;

    // 0x142ab183d: mov r10, qword ptr [rbp - 0x10]
    r10 = v10752;

    // 0x142ab1845: sub rax, rdi
    rax = v11922;

    // 0x142ab1848: mov rsi, rbx
    rsi = v11930;

    // 0x142ab184b: sub rsi, rdi
    rsi = v11960;

    // 0x142ab184e: add rcx, rdi
    rcx = v11938;

    // 0x142ab1851: mov rdx, rax
    rdx = v11952;

    // 0x142ab1854: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10872;

    // 0x142ab185c: sub rsi, rdx
    rsi = v11962;

    // 0x142ab185f: sub rax, rdx
    rax = v11952;

    // 0x142ab1862: add rcx, rdx
    rcx = v11970;

    // 0x142ab1865: mov rdx, r15
    rdx = v11682;

    // 0x142ab186c: sub rax, rsi
    rax = v11994;

    // 0x142ab186f: add rcx, rsi
    rcx = v12002;

    // 0x142ab1872: mov r15, qword ptr [rbp - 8]
    r15 = v11326;

    // 0x142ab187a: add rcx, rax
    rcx = v12024;

    // 0x142ab187d: mov r12, qword ptr [rbp - 0x88]
    r12 = v7833;

    // 0x142ab1889: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8442;

    // 0x142ab1890: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11259;

    // 0x142ab1897: sub rcx, rsi
    rcx = v12059;

    // 0x142ab189a: mov rax, rdi
    rax = v11980;

    // 0x142ab189d: mov rbx, rdi
    rbx = v11980;

    // 0x142ab18a0: or rax, r13
    rax = v11514;

    // 0x142ab18a3: or rax, r15
    rax = v12032;

    // 0x142ab18a6: or rax, r10
    rax = v11946;

    // 0x142ab18a9: or rax, rdx
    rax = v12010;

    // 0x142ab18ac: mov r14, rdx
    r14 = v12010;

    // 0x142ab18af: or rax, r9
    rax = v11900;

    // 0x142ab18b2: mov r11, r9
    r11 = v11900;

    // 0x142ab18b9: add rcx, rsi
    rcx = v12061;

    // 0x142ab18c1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8455;

    // 0x142ab18c5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9848;

    // 0x142ab18cc: sub rcx, rdx
    rcx = v12137;

    // 0x142ab18d3: add rcx, rdx
    rcx = v12139;

    // 0x142ab18da: mov r12, qword ptr [rbp - 0x80]
    r12 = v8910;

    // 0x142ab18f1: mov r9, qword ptr [rbp - 0x28]
    r9 = v7872;

    // 0x142ab1903: or rdx, rsi
    rdx = v12206;

    // 0x142ab1910: mov rcx, r9
    rcx = v12193;

    // 0x142ab192c: mov rdi, rcx
    rdi = v12233;

    // 0x142ab1933: add rdx, rdi
    rdx = v12208;

    // 0x142ab1943: add rdx, rsi
    rdx = v12247;

    // 0x142ab1946: sub r8, rsi
    r8 = v12267;

    // 0x142ab1949: sub r9, rsi
    r9 = v12275;

    // 0x142ab194c: add rsi, rdi
    rsi = v12243;

    // 0x142ab194f: sub rcx, rsi
    rcx = v12233;

    // 0x142ab1956: add rdx, r8
    rdx = v12283;

    // 0x142ab1959: sub r9, r8
    r9 = v12299;

    // 0x142ab195c: sub rcx, r8
    rcx = v12315;

    // 0x142ab195f: mov rsi, r9
    rsi = v12335;

    // 0x142ab1966: add rdx, rsi
    rdx = v12327;

    // 0x142ab1969: sub rcx, rsi
    rcx = v12343;

    // 0x142ab196c: sub r9, rsi
    r9 = v12335;

    // 0x142ab1973: add rdx, rcx
    rdx = v12357;

    // 0x142ab1976: mov rsi, r9
    rsi = v12373;

    // 0x142ab1979: sub rsi, rcx
    rsi = v12393;

    // 0x142ab1980: add rsi, rdx
    rsi = v12385;

    // 0x142ab1987: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8481;

    // 0x142ab198e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9687;

    // 0x142ab1995: sub rcx, rdx
    rcx = v12426;

    // 0x142ab199c: add rcx, rdx
    rcx = v12428;

    // 0x142ab19a6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8494;

    // 0x142ab19aa: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9672;

    // 0x142ab19b1: sub rcx, rdx
    rcx = v12461;

    // 0x142ab19b8: add rcx, rdx
    rcx = v12463;

    // 0x142ab19bf: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8507;

    // 0x142ab19c6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9702;

    // 0x142ab19cd: sub rcx, rdx
    rcx = v12496;

    // 0x142ab19d4: add rcx, rdx
    rcx = v12498;

    // 0x142ab19e8: mov r15, qword ptr [rbp - 0x130]
    r15 = v8533;

    // 0x142ab19fd: mov rax, r15
    rax = v12533;

    // 0x142ab1a03: mov rdi, rax
    rdi = v12543;

    // 0x142ab1a06: add rdx, rsi
    rdx = v12535;

    // 0x142ab1a09: mov r13, qword ptr [rbp - 0xb8]
    r13 = v8520;

    // 0x142ab1a14: add rcx, rdx
    rcx = v12550;

    // 0x142ab1a1d: mov r8, qword ptr [rbp - 0x50]
    r8 = v8322;

    // 0x142ab1a24: mov r9, r8
    r9 = v12583;

    // 0x142ab1a35: mov rax, r8
    rax = v12592;

    // 0x142ab1a3b: mov r11, rax
    r11 = v12600;

    // 0x142ab1a48: mov rax, r8
    rax = v12592;

    // 0x142ab1a4f: add rdx, rax
    rdx = v12611;

    // 0x142ab1a56: mov r10, r9
    r10 = v12623;

    // 0x142ab1a5d: add r10, rdx
    r10 = v12615;

    // 0x142ab1a60: add r11, rdi
    r11 = v12548;

    // 0x142ab1a70: mov rax, r15
    rax = v12533;

    // 0x142ab1a76: mov rdi, rax
    rdi = v12661;

    // 0x142ab1a87: add rdx, rax
    rdx = v12670;

    // 0x142ab1a8e: add rcx, rdx
    rcx = v12674;

    // 0x142ab1aa9: mov rax, r8
    rax = v12592;

    // 0x142ab1aaf: mov r13, rax
    r13 = v12704;

    // 0x142ab1ab2: add rdx, rsi
    rdx = v12696;

    // 0x142ab1ab9: add r9, rdx
    r9 = v12711;

    // 0x142ab1abc: add rdi, rax
    rdi = v12704;

    // 0x142ab1ac2: mov rax, qword ptr [rbp - 0x138]
    rax = v8247;

    // 0x142ab1ad2: mov r8, rax
    r8 = v12756;

    // 0x142ab1add: add r11, rax
    r11 = v12769;

    // 0x142ab1ae0: mov r12, rax
    r12 = v12769;

    // 0x142ab1aea: mov rax, r15
    rax = v12533;

    // 0x142ab1afa: add rdx, r14
    rdx = v12791;

    // 0x142ab1afd: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8520;

    // 0x142ab1b08: add rsi, rdx
    rsi = v12804;

    // 0x142ab1b0b: add rax, r13
    rax = v12709;

    // 0x142ab1b11: mov r13, qword ptr [rbp - 0x88]
    r13 = v7833;

    // 0x142ab1b18: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12153;

    // 0x142ab1b23: sub rax, r12
    rax = v12826;

    // 0x142ab1b26: sbb rsi, r8
    rsi = v12834;

    // 0x142ab1b29: mov r9, rsi
    r9 = v12865;

    // 0x142ab1b2c: mov r14, rsi
    r14 = v12865;

    // 0x142ab1b2f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10752;

    // 0x142ab1b37: mov rsi, rax
    rsi = v12857;

    // 0x142ab1b3e: add r11, rsi
    r11 = v12885;

    // 0x142ab1b44: mov r15, qword ptr [rbp - 0xb0]
    r15 = v8303;

    // 0x142ab1b4e: sub rdi, r12
    rdi = v12731;

    // 0x142ab1b51: sbb rcx, r8
    rcx = v12739;

    // 0x142ab1b54: sub rdi, rsi
    rdi = v12914;

    // 0x142ab1b57: sbb rcx, r9
    rcx = v12922;

    // 0x142ab1b5a: mov rdx, rcx
    rdx = v12938;

    // 0x142ab1b65: add r11, rbx
    r11 = v12952;

    // 0x142ab1b6b: mov r12, r13
    r12 = v12842;

    // 0x142ab1b6e: mov r8, qword ptr [rbp - 0x28]
    r8 = v12407;

    // 0x142ab1b79: sub rax, rsi
    rax = v12857;

    // 0x142ab1b7c: sbb r14, r9
    r14 = v12875;

    // 0x142ab1b7f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12442;

    // 0x142ab1b8d: sub rax, rbx
    rax = v12987;

    // 0x142ab1b90: sbb r14, rdx
    r14 = v12995;

    // 0x142ab1b93: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12477;

    // 0x142ab1b9e: mov r13, qword ptr [rbp - 0x18]
    r13 = v11029;

    // 0x142ab1baa: add r11, rax
    r11 = v13051;

    // 0x142ab1bba: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11077;

    // 0x142ab1bc7: sub rdi, rbx
    rdi = v12930;

    // 0x142ab1bca: sbb rcx, rdx
    rcx = v12938;

    // 0x142ab1bcd: sub rdi, rax
    rdi = v13096;

    // 0x142ab1bd0: sbb rcx, r14
    rcx = v13104;

    // 0x142ab1bdb: add rdi, r11
    rdi = v13055;

    // 0x142ab1be1: mov rax, qword ptr [rbp - 0x98]
    rax = v12512;

    // 0x142ab1c00: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8403;

    // 0x142ab1c07: mov r8, qword ptr [rbp - 0x60]
    r8 = v11276;

    // 0x142ab1c0b: sub rsi, r8
    rsi = v13187;

    // 0x142ab1c1b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10282;

    // 0x142ab1c26: add r8, rax
    r8 = v13211;

    // 0x142ab1c29: sub rsi, rax
    rsi = v13191;

    // 0x142ab1c40: mov r10, qword ptr [rbp - 0x30]
    r10 = v10615;

    // 0x142ab1c48: add r8, rax
    r8 = v13251;

    // 0x142ab1c4b: sub rsi, rax
    rsi = v13223;

    // 0x142ab1c58: add rax, qword ptr [rbp - 0xf0]
    rax = t305;

    // 0x142ab1c5f: add rax, rsi
    rax = t306;

    // 0x142ab1c62: mov r14, qword ptr [rbp - 0x10]
    r14 = v10752;

    // 0x142ab1c6a: mov rcx, rsi
    rcx = v13263;

    // 0x142ab1c6d: sub rcx, rax
    rcx = v13295;

    // 0x142ab1c7d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10872;

    // 0x142ab1c85: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10845;

    // 0x142ab1c8c: sub rcx, rax
    rcx = v13323;

    // 0x142ab1c8f: sub rcx, rdx
    rcx = v13331;

    // 0x142ab1c92: mov rdi, rcx
    rdi = v13339;

    // 0x142ab1ca6: mov rdi, r8
    rdi = v13255;

    // 0x142ab1ca9: add rdi, rax
    rdi = v13291;

    // 0x142ab1cac: sub rsi, rax
    rsi = v13359;

    // 0x142ab1caf: add rdi, rdx
    rdi = v13317;

    // 0x142ab1cb2: sub rsi, rdx
    rsi = v13377;

    // 0x142ab1cb9: add rdi, rcx
    rdi = v13401;

    // 0x142ab1cbc: sub rsi, rcx
    rsi = v13393;

    // 0x142ab1ccc: mov r11, qword ptr [rbp - 8]
    r11 = v11326;

    // 0x142ab1cd4: add rax, rdi
    rax = v13405;

    // 0x142ab1d0c: mov r8, qword ptr [rbp - 0x140]
    r8 = v8468;

    // 0x142ab1d22: mov rax, r9
    rax = v13209;

    // 0x142ab1d3d: add rcx, r9
    rcx = v13525;

    // 0x142ab1d44: sub r9, rcx
    r9 = v13521;

    // 0x142ab1d51: lea rdx, [r9 + r10]
    rdx = v13547;

    // 0x142ab1d59: sub r9, rdx
    r9 = v13539;

    // 0x142ab1d66: lea rdi, [r9 + rsi]
    rdi = v13563;

    // 0x142ab1d72: sub r9, rdi
    r9 = v13555;

    // 0x142ab1d75: add r10, r9
    r10 = v13547;

    // 0x142ab1d7c: sub r9, r10
    r9 = v13575;

    // 0x142ab1d7f: add r9, rsi
    r9 = v13563;

    // 0x142ab1d86: add rax, r8
    rax = v13488;

    // 0x142ab1d89: add rax, rcx
    rax = v13615;

    // 0x142ab1d8c: add rax, rdx
    rax = v13623;

    // 0x142ab1d8f: add rax, rdi
    rax = v13631;

    // 0x142ab1d92: add rax, r10
    rax = v13639;

    // 0x142ab1d95: add rax, r9
    rax = v13647;

    // 0x142ab1db0: pop rbp
    rbp = v7843;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13467;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13498;

    // 0x14038d65a: mov rsp, r12
    rsp = v12972;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t307;
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;

    // 0x14038d691: mov r12, rsp
    r12 = v14497;

    // 0x1406d158e: mov rbp, rsp
    rbp = v14589;

    // 0x1406d1591: sub rsp, 0x970
    rsp = 0x7fff001fe560;

    // 0x1406d1598: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1406d15a0: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v14550;

    // 0x1406d15eb: mov r13, rcx
    r13 = v14672;

    // 0x1406d15ee: mov rdi, rcx
    rdi = v14672;

    // 0x1406d15f8: mov rsi, rdx
    rsi = v14611;

    // 0x1406d1602: add rdx, 0x60
    rdx = t313;

    // 0x1406d1606: shr rsi, 0x26
    rsi = t314;

    // 0x1406d1614: and rdx, rax
    rdx = t315;

    // 0x1406d161b: adc esi, 0
    rsi = t316;

    // 0x1406d162d: shl rsi, 0x26
    rsi = t317;

    // 0x1406d1631: sub rdx, rdi
    rdx = t318;

    // 0x1406d1644: mov r8, rdi
    r8 = v14779;

    // 0x1406d1647: mov r14, rdi
    r14 = v14779;

    // 0x1406d1651: mov rcx, r8
    rcx = v14796;

    // 0x1406d1658: mov rdi, r8
    rdi = v14796;

    // 0x1406d166c: mov r10, r14
    r10 = v14787;

    // 0x1406d1676: mov rcx, r10
    rcx = v14836;

    // 0x1406d167d: mov rbx, r10
    rbx = v14836;

    // 0x1406d1687: add rdx, rsi
    rdx = t319;

    // 0x1406d16b2: mov rdi, r14
    rdi = v14787;

    // 0x1406d16bc: mov rcx, rdi
    rcx = v14922;

    // 0x1406d16c3: mov r9, rdi
    r9 = v14922;

    // 0x1406d1705: mov r8, r14
    r8 = v14787;

    // 0x1406d170f: mov rcx, r8
    rcx = v15027;

    // 0x1406d1716: mov r9, r8
    r9 = v15027;

    // 0x1406d1752: mov r8, r14
    r8 = v14787;

    // 0x1406d175c: mov rcx, r8
    rcx = v15116;

    // 0x1406d1763: mov rsi, r8
    rsi = v15116;

    // 0x1406d1777: mov r10, r14
    r10 = v14787;

    // 0x1406d1781: mov rcx, r10
    rcx = v15156;

    // 0x1406d1788: mov r11, r10
    r11 = v15156;

    // 0x1406d17ba: mov r9, r14
    r9 = v14787;

    // 0x1406d17c4: mov rcx, r9
    rcx = v15234;

    // 0x1406d17cb: mov r10, r9
    r10 = v15234;

    // 0x1406d17ee: mov rcx, rdi
    rcx = v15283;

    // 0x1406d1801: mov r10, r14
    r10 = v14787;

    // 0x1406d1804: mov r15, r14
    r15 = v14787;

    // 0x1406d1815: mov rcx, r10
    rcx = v15332;

    // 0x1406d181c: mov r11, r10
    r11 = v15332;

    // 0x1406d184e: add rsi, r13
    rsi = v14678;

    // 0x1406d1851: mov r10, qword ptr [rbp - 0xc0]
    r10 = v14657;

    // 0x1406d1863: mov rdx, qword ptr [r12]
    rdx = v14529;

    // 0x1406d186e: mov rdx, qword ptr [r12 + 8]
    rdx = v11724;

    // 0x1406d187a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v12038;

    // 0x1406d18bf: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1406d18ce: mov rdx, qword ptr [r12 + 0x100]
    rdx = v7114;

    // 0x1406d192b: mov rdx, r9
    rdx = v15618;

    // 0x1406d193f: mov rsi, r11
    rsi = v15652;

    // 0x1406d1942: sub rsi, r9
    rsi = v15654;

    // 0x1406d1956: or r8, rax
    r8 = v15689;

    // 0x1406d1960: imul r8, rsi
    r8 = v15656;

    // 0x1406d196b: mov r14, r9
    r14 = v15618;

    // 0x1406d1982: mov rdi, r9
    rdi = v15618;

    // 0x1406d198e: mov r13, rdi
    r13 = v15747;

    // 0x1406d199f: add rsi, rcx
    rsi = v15792;

    // 0x1406d19b8: lea r9, [rdi + r15]
    r9 = v15821;

    // 0x1406d19c6: mov r8, r9
    r8 = v15839;

    // 0x1406d19c9: mov r10, r9
    r10 = v15839;

    // 0x1406d19d3: mov rcx, r8
    rcx = v15854;

    // 0x1406d19da: mov r9, r8
    r9 = v15854;

    // 0x1406d19e7: mov r11, r9
    r11 = v15883;

    // 0x1406d19f4: mov r9, r10
    r9 = v15845;

    // 0x1406d19f7: mov r15, r10
    r15 = v15845;

    // 0x1406d1a01: mov rcx, r9
    rcx = v15905;

    // 0x1406d1a08: mov r10, r9
    r10 = v15905;

    // 0x1406d1a44: mov r9, r15
    r9 = v15896;

    // 0x1406d1a47: mov r12, r15
    r12 = v15896;

    // 0x1406d1a58: mov rcx, r9
    rcx = v16007;

    // 0x1406d1a5f: mov r10, r9
    r10 = v16007;

    // 0x1406d1a73: mov r15, r11
    r15 = v15934;

    // 0x1406d1a8f: mov r11, rcx
    r11 = v16083;

    // 0x1406d1aa3: mov r9, r12
    r9 = v15987;

    // 0x1406d1aad: mov rcx, r9
    rcx = v16109;

    // 0x1406d1ab4: mov r10, r9
    r10 = v16109;

    // 0x1406d1ae9: mov r8, r9
    r8 = v16151;

    // 0x1406d1afd: mov r11, qword ptr [rbp - 0x60]
    r11 = v14678;

    // 0x1406d1b01: add rsi, r11
    rsi = v16216;

    // 0x1406d1b04: mov r10, qword ptr [rbp - 0xc0]
    r10 = v14657;

    // 0x1406d1b16: movdqu xmm0, xmmword ptr [rsi + rax]
    zmm0 = 0x0;

    // 0x1406d1b5c: add rsi, r11
    rsi = v16216;

    // 0x1406d1b63: movdqu xmm1, xmmword ptr [rsi + rax]
    zmm1 = 0x0;

    // 0x1406d1b68: mov rsi, rax
    rsi = v16232;

    // 0x1406d1b6b: mov rax, qword ptr [rbp - 0x1c0]
    rax = v15618;

    // 0x1406d1b8e: or r13, rax
    r13 = v16327;

    // 0x1406d1baf: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1406d1bb4: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1406d1c6d: mov rax, r13
    rax = v16435;

    // 0x1406d1c80: mov rax, r8
    rax = v16760;

    // 0x1406d1c87: mov rdx, r15
    rdx = v16446;

    // 0x1406d1c97: mov rdx, rdi
    rdx = v16791;

    // 0x1406d1caa: mov r10, rax
    r10 = v16825;

    // 0x1406d1cc3: mov rax, r13
    rax = v16435;

    // 0x1406d1cd1: mov r9, r8
    r9 = v16760;

    // 0x1406d1cd8: mov rax, r15
    rax = v16446;

    // 0x1406d1ce6: mov rcx, rdi
    rcx = v16791;

    // 0x1406d1d2b: mov rax, r13
    rax = v16435;

    // 0x1406d1d39: mov r11, r8
    r11 = v16760;

    // 0x1406d1d40: mov rax, r15
    rax = v16446;

    // 0x1406d1d4e: mov r14, rdi
    r14 = v16791;

    // 0x1406d1da9: mov r9, rax
    r9 = v17241;

    // 0x1406d1de3: mov r12, rdi
    r12 = v16791;

    // 0x1406d1deb: mov r11, rax
    r11 = v17337;

    // 0x1406d1e0d: mov r10, rax
    r10 = v17388;

    // 0x1406d1eeb: mov r9, rax
    r9 = v17747;

    // 0x1406d1f1d: mov r10, rax
    r10 = v17824;

    // 0x1406d1f2f: mov rdi, rcx
    rdi = v17846;

    // 0x1406d1f56: mov r11, rdi
    r11 = v17855;

    // 0x1406d1fe7: mov rax, r13
    rax = v16435;

    // 0x1406d1ff5: mov rdx, r15
    rdx = v16446;

    // 0x1406d200a: mov rcx, rax
    rcx = v18199;

    // 0x1406d2018: or rsi, rcx
    rsi = v18214;

    // 0x1406d2020: mov rcx, r13
    rcx = v16435;

    // 0x1406d2027: mov r10, rcx
    r10 = v18245;

    // 0x1406d2031: mov rcx, r15
    rcx = v16446;

    // 0x1406d2038: mov r11, rcx
    r11 = v18267;

    // 0x1406d207c: or rsi, r10
    rsi = v18350;

    // 0x1406d2082: mov rax, r13
    rax = v16435;

    // 0x1406d2089: mov r10, rax
    r10 = v18382;

    // 0x1406d2093: mov rax, r15
    rax = v16446;

    // 0x1406d20f1: or rsi, rcx
    rsi = v18534;

    // 0x1406d20f4: mov rax, r12
    rax = v17335;

    // 0x1406d2102: mov rdi, r8
    rdi = v16760;

    // 0x1406d2111: mov rcx, rax
    rcx = v18596;

    // 0x1406d2114: mov rdx, rax
    rdx = v18596;

    // 0x1406d2128: or rsi, rcx
    rsi = v18602;

    // 0x1406d212b: mov rcx, r12
    rcx = v17335;

    // 0x1406d2141: mov rcx, r15
    rcx = v16446;

    // 0x1406d214f: mov rcx, r13
    rcx = v16435;

    // 0x1406d2176: mov rdi, r13
    rdi = v16435;

    // 0x1406d217e: mov rcx, r15
    rcx = v16446;

    // 0x1406d218c: mov rcx, r13
    rcx = v16435;

    // 0x1406d21c4: mov rdx, rdi
    rdx = v18744;

    // 0x1406d21ed: or rsi, r14
    rsi = v18887;

    // 0x1406d21f4: mov r14, r12
    r14 = v17335;

    // 0x1406d21fb: mov rax, r13
    rax = v16435;

    // 0x1406d220a: mov rdi, r15
    rdi = v16446;

    // 0x1406d2218: mov r9, r13
    r9 = v16435;

    // 0x1406d221b: mov rdi, r13
    rdi = v16435;

    // 0x1406d2286: or rsi, rcx
    rsi = v19109;

    // 0x1406d2289: mov rax, r12
    rax = v17335;

    // 0x1406d2297: mov rdx, r8
    rdx = v16760;

    // 0x1406d22a2: mov r9, rdx
    r9 = v19154;

    // 0x1406d22af: mov rcx, rax
    rcx = v19184;

    // 0x1406d22b2: mov rdx, rax
    rdx = v19184;

    // 0x1406d22cd: or rsi, rcx
    rsi = v19201;

    // 0x1406d22d8: mov rax, r12
    rax = v17335;

    // 0x1406d22e3: mov r9, rax
    r9 = v19254;

    // 0x1406d22ed: mov rax, r8
    rax = v16760;

    // 0x1406d22f4: mov r14, rax
    r14 = v19276;

    // 0x1406d2310: mov r9, r14
    r9 = v19283;

    // 0x1406d233c: or rsi, r14
    rsi = v19363;

    // 0x1406d2343: mov rax, r12
    rax = v17335;

    // 0x1406d234a: mov rdx, rax
    rdx = v19395;

    // 0x1406d2354: mov rax, r8
    rax = v16760;

    // 0x1406d23b4: or rsi, rcx
    rsi = v19547;

    // 0x1406d23d4: mov rcx, rax
    rcx = v19613;

    // 0x1406d23d7: mov rdx, rax
    rdx = v19613;

    // 0x1406d23f9: or rsi, rcx
    rsi = v19630;

    // 0x1406d23fc: mov rcx, r15
    rcx = v16446;

    // 0x1406d240a: mov rbx, r13
    rbx = v16435;

    // 0x1406d2445: mov rdx, rax
    rdx = v19757;

    // 0x1406d2460: or rsi, rdx
    rsi = v19779;

    // 0x1406d2463: mov r12, r15
    r12 = v16446;

    // 0x1406d246a: mov rdx, rdi
    rdx = v18968;

    // 0x1406d24a2: mov rcx, rax
    rcx = v19913;

    // 0x1406d24bd: or rsi, rcx
    rsi = v19928;

    // 0x1406d24ca: mov rax, rsi
    rax = v19955;

    // 0x1406d24cd: xor rax, r10
    rax = v19962;

    // 0x1406d24d4: mov rcx, rax
    rcx = v19973;

    // 0x1406d24db: mov r13, rax
    r13 = v19973;

    // 0x1406d24f2: mov rax, rsi
    rax = v19955;

    // 0x1406d24f5: xor rax, r9
    rax = v20009;

    // 0x1406d24fc: mov rcx, rax
    rcx = v20020;

    // 0x1406d2503: mov rdx, rax
    rdx = v20020;

    // 0x1406d253d: mov rdx, rsi
    rdx = v19955;

    // 0x1406d2540: xor rdx, rax
    rdx = v20097;

    // 0x1406d2547: mov rcx, rdx
    rcx = v20108;

    // 0x1406d254e: mov r10, rdx
    r10 = v20108;

    // 0x1406d2584: xor rsi, rax
    rsi = v20181;

    // 0x1406d258b: mov rcx, rsi
    rcx = v20190;

    // 0x1406d2592: mov rdx, rsi
    rdx = v20190;

    // 0x1406d25bf: mov rax, r15
    rax = v16446;

    // 0x1406d25cd: mov r10, qword ptr [rbp - 0x18]
    r10 = v17335;

    // 0x1406d25d1: mov rcx, r10
    rcx = v20287;

    // 0x1406d25dc: mov r11, rdi
    r11 = v18968;

    // 0x1406d25df: mov rdx, rdi
    rdx = v18968;

    // 0x1406d25ea: mov r9, r8
    r9 = v16760;

    // 0x1406d25ed: mov rdx, r8
    rdx = v16760;

    // 0x1406d25f6: mov rsi, rcx
    rsi = v20340;

    // 0x1406d2602: mov rcx, r15
    rcx = v16446;

    // 0x1406d2605: mov r13, r15
    r13 = v16446;

    // 0x1406d261a: mov rdi, r10
    rdi = v20287;

    // 0x1406d261d: mov r12, r10
    r12 = v20287;

    // 0x1406d2629: mov r8, r11
    r8 = v20307;

    // 0x1406d262c: mov r15, r11
    r15 = v20307;

    // 0x1406d2637: mov r11, r9
    r11 = v20329;

    // 0x1406d2677: mov rsi, r13
    rsi = v20371;

    // 0x1406d2685: mov rsi, r12
    rsi = v20404;

    // 0x1406d268c: mov rdi, r15
    rdi = v20424;

    // 0x1406d2697: mov r12, r9
    r12 = v20329;

    // 0x1406d26d9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v16773;

    // 0x1406d26e2: mov rcx, qword ptr [rbp - 0x178]
    rcx = v16742;

    // 0x1406d26ee: mov rdi, rcx
    rdi = v20743;

    // 0x1406d26f8: mov rsi, rcx
    rsi = v20753;

    // 0x1406d2713: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v16900;

    // 0x1406d2736: mov rsi, qword ptr [rbp - 0x168]
    rsi = v16871;

    // 0x1406d2745: mov rdi, rsi
    rdi = v20842;

    // 0x1406d27b9: mov r14, qword ptr [rbp - 0x158]
    r14 = v16446;

    // 0x1406d27ce: mov rdx, rcx
    rdx = v21069;

    // 0x1406d2881: mov r12, qword ptr [rbp - 0x60]
    r12 = v20329;

    // 0x1406d288b: mov r11, qword ptr [rbp - 0x18]
    r11 = v17335;

    // 0x1406d28be: mov rsi, rdx
    rsi = v21440;

    // 0x1406d28df: mov rdi, r12
    rdi = v21390;

    // 0x1406d28e8: mov r10, rdi
    r10 = v21526;

    // 0x1406d28f5: mov rdi, r11
    rdi = v21401;

    // 0x1406d2944: mov rsi, r12
    rsi = v21390;

    // 0x1406d2952: mov r10, r11
    r10 = v21401;

    // 0x1406d299e: mov rcx, r11
    rcx = v21401;

    // 0x1406d29a6: mov r8, r12
    r8 = v21390;

    // 0x1406d29b9: mov rdi, rax
    rdi = v21877;

    // 0x1406d29bc: mov rsi, rax
    rsi = v21877;

    // 0x1406d29ce: or r9, rdi
    r9 = v21894;

    // 0x1406d29d3: mov r10, r11
    r10 = v21401;

    // 0x1406d29dc: mov r11, r12
    r11 = v21390;

    // 0x1406d2a0a: mov r8, rsi
    r8 = v21999;

    // 0x1406d2a25: or r9, r8
    r9 = v22021;

    // 0x1406d2a70: mov rsi, r14
    rsi = v21050;

    // 0x1406d2a91: or r9, rcx
    r9 = v22205;

    // 0x1406d2a94: mov rax, rdx
    rax = v22203;

    // 0x1406d2aaf: or r9, rax
    r9 = v22252;

    // 0x1406d2ac2: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v17315;

    // 0x1406d2ae8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v17368;

    // 0x1406d2b15: or r9, r8
    r9 = v22387;

    // 0x1406d2b56: mov rax, qword ptr [rbp - 0x110]
    rax = v20269;

    // 0x1406d2b5d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v20311;

    // 0x1406d2b67: mov rax, rcx
    rax = v22516;

    // 0x1406d2b7b: or r9, rax
    r9 = v22545;

    // 0x1406d2b7e: mov rax, rdx
    rax = v22541;

    // 0x1406d2b99: or r9, rax
    r9 = v22581;

    // 0x1406d2b9c: mov rax, rsi
    rax = v22531;

    // 0x1406d2bb1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v20426;

    // 0x1406d2bd2: mov rcx, qword ptr [rbp - 0x210]
    rcx = v20384;

    // 0x1406d2be1: mov r10, rsi
    r10 = v22636;

    // 0x1406d2c02: or r9, r8
    r9 = v22718;

    // 0x1406d2c53: or r9, rax
    r9 = v22860;

    // 0x1406d2c56: mov rax, qword ptr [rbp - 0x1c8]
    rax = v18683;

    // 0x1406d2c5d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v18663;

    // 0x1406d2c6a: mov rdx, rax
    rdx = v22903;

    // 0x1406d2c70: mov rsi, rax
    rsi = v22912;

    // 0x1406d2c73: mov rcx, rax
    rcx = v22912;

    // 0x1406d2c95: or r9, rsi
    r9 = v22929;

    // 0x1406d2cab: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v18753;

    // 0x1406d2cb7: mov r8, rsi
    r8 = v22995;

    // 0x1406d2cba: mov rdi, qword ptr [rbp - 0x118]
    rdi = v18773;

    // 0x1406d2cd3: mov r10, rsi
    r10 = v23025;

    // 0x1406d2cee: or r9, r10
    r9 = v23047;

    // 0x1406d2cfa: mov rcx, rdi
    rcx = v23007;

    // 0x1406d2d06: mov rdx, rcx
    rdx = v23115;

    // 0x1406d2d32: mov rcx, rax
    rcx = v23190;

    // 0x1406d2d4d: or r9, rcx
    r9 = v23205;

    // 0x1406d2d50: movabs r14, 0x954cb9c6d1b93891
    r14 = 0x954cb9c6d1b93891;

    // 0x1406d2d5a: mov r11, r9
    r11 = v23232;

    // 0x1406d2d5d: xor r11, r14
    r11 = v23239;

    // 0x1406d2d60: imul r11, r14
    r11 = 0x2a2d06ab9011c221;

    // 0x1406d2d64: mov rcx, r11
    rcx = v23250;

    // 0x1406d2d6b: mov rdx, r11
    rdx = v23250;

    // 0x1406d2d7f: mov r10, r9
    r10 = v23232;

    // 0x1406d2d82: xor r10, rbx
    r10 = v23279;

    // 0x1406d2d85: imul r10, rbx
    r10 = 0x4fe3e9da5a925a21;

    // 0x1406d2d89: mov rcx, r10
    rcx = v23290;

    // 0x1406d2d90: mov rax, r10
    rax = v23290;

    // 0x1406d2d9a: movabs r13, 0x51139b6b6ec5ae4f
    r13 = 0x51139b6b6ec5ae4f;

    // 0x1406d2da4: mov r8, r9
    r8 = v23232;

    // 0x1406d2da7: xor r8, r13
    r8 = v23319;

    // 0x1406d2dae: mov rcx, r8
    rcx = v23330;

    // 0x1406d2db5: mov rdi, r8
    rdi = v23330;

    // 0x1406d2dbc: shr rdi, cl
    rdi = v23345;

    // 0x1406d2dbf: movabs r12, 0xa2b2adba69aae8c7
    r12 = 0xa2b2adba69aae8c7;

    // 0x1406d2dc9: xor r9, r12
    r9 = v23359;

    // 0x1406d2dcc: imul r9, r12
    r9 = 0x4750dc3939f54ab1;

    // 0x1406d2dd0: mov rcx, r9
    rcx = v23368;

    // 0x1406d2dd7: mov rsi, r9
    rsi = v23368;

    // 0x1406d2e33: or rdx, rcx
    rdx = v23428;

    // 0x1406d2e67: imul rax, qword ptr [rbp - 0x28]
    rax = v16371;

    // 0x1406d2e7a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v20329;

    // 0x1406d2e7e: mov rax, qword ptr [rbp - 0x18]
    rax = v17335;

    // 0x1406d2e9d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v17337;

    // 0x1406d2eab: mov r8, rcx
    r8 = v23668;

    // 0x1406d2eae: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17388;

    // 0x1406d2eb2: add dil, sil
    rdi = 0x0;

    // 0x1406d2ec2: neg r8b
    r8 = 0x0;

    // 0x1406d2ee5: setne dl
    rdx = 0x0;

    // 0x1406d2eef: add bl, byte ptr [rbp - 0x388]
    rbx = 0x919119da9a4d3b00;

    // 0x1406d2efc: sub sil, bl
    rsi = 0x9a4d3b00;

    // 0x1406d2f08: shl al, 6
    rax = 0x9a4d3b00;

    // 0x1406d2f0b: and cl, 0x3f
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403da401: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142967003: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142967014: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406f7313: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406f732e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1406f7347: cmp rcx, 0x2a
    *(bytes<0>*)<sym> = t411;

    // 0x1406f734b: adc eax, 0
    *(bytes<0>*)<sym> = t412;

    // 0x1406f73c9: mov dword ptr [rbp - 0x1c], ecx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1406f740d: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1406f7453: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f7459: mov dword ptr [rbp - 0x14], ebx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1406f7466: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3187;

    // 0x1406f7480: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf80e40f2af25a469;

    // 0x1406f7493: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf80e40f2af25a46a;

    // 0x1406f749c: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3242;

    // 0x1406f74cb: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x36706f2e75564d08;

    // 0x1406f74dc: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xcaf39d7cb93243a4;

    // 0x1406f74e2: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3209;

    // 0x1406f74ee: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3339;

    // 0x1406f74fa: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t413;
    *(uint8_t*)0x7fff001fed16 = t414;
    *(uint8_t*)0x7fff001fed15 = t415;
    *(uint8_t*)0x7fff001fed14 = t416;
    *(uint8_t*)0x7fff001fed13 = t417;
    *(uint8_t*)0x7fff001fed12 = t418;
    *(uint8_t*)0x7fff001fed11 = t419;
    *(uint64_t*)0x7fff001fed10 = v3352;

    // 0x1406f7506: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t420;
    *(uint8_t*)0x7fff001fed0e = t421;
    *(uint8_t*)0x7fff001fed0d = t422;
    *(uint8_t*)0x7fff001fed0c = t423;
    *(uint8_t*)0x7fff001fed0b = t424;
    *(uint8_t*)0x7fff001fed0a = t425;
    *(uint8_t*)0x7fff001fed09 = t426;
    *(uint64_t*)0x7fff001fed08 = v3365;

    // 0x1406f7512: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t427;
    *(uint8_t*)0x7fff001fed9e = t428;
    *(uint8_t*)0x7fff001fed9d = t429;
    *(uint8_t*)0x7fff001fed9c = t430;
    *(uint8_t*)0x7fff001fed9b = t431;
    *(uint8_t*)0x7fff001fed9a = t432;
    *(uint8_t*)0x7fff001fed99 = t433;
    *(uint64_t*)0x7fff001fed98 = v3378;

    // 0x1406f7521: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t434;
    *(uint8_t*)0x7fff001fee06 = t435;
    *(uint8_t*)0x7fff001fee05 = t436;
    *(uint8_t*)0x7fff001fee04 = t437;
    *(uint8_t*)0x7fff001fee03 = t438;
    *(uint8_t*)0x7fff001fee02 = t439;
    *(uint8_t*)0x7fff001fee01 = t440;
    *(uint64_t*)0x7fff001fee00 = v3391;

    // 0x1406f752d: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3404;

    // 0x1406f753c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3417;

    // 0x1406f754b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t441;
    *(uint8_t*)0x7fff001fee0e = t442;
    *(uint8_t*)0x7fff001fee0d = t443;
    *(uint8_t*)0x7fff001fee0c = t444;
    *(uint8_t*)0x7fff001fee0b = t445;
    *(uint8_t*)0x7fff001fee0a = t446;
    *(uint8_t*)0x7fff001fee09 = t447;
    *(uint64_t*)0x7fff001fee08 = v3430;

    // 0x1406f7557: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t448;
    *(uint8_t*)0x7fff001fed86 = t449;
    *(uint8_t*)0x7fff001fed85 = t450;
    *(uint8_t*)0x7fff001fed84 = t451;
    *(uint8_t*)0x7fff001fed83 = t452;
    *(uint8_t*)0x7fff001fed82 = t453;
    *(uint8_t*)0x7fff001fed81 = t454;
    *(uint64_t*)0x7fff001fed80 = v3443;

    // 0x1406f7566: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t455;
    *(uint8_t*)0x7fff001fed7e = t456;
    *(uint8_t*)0x7fff001fed7d = t457;
    *(uint8_t*)0x7fff001fed7c = t458;
    *(uint8_t*)0x7fff001fed7b = t459;
    *(uint8_t*)0x7fff001fed7a = t460;
    *(uint8_t*)0x7fff001fed79 = t461;
    *(uint64_t*)0x7fff001fed78 = v3456;

    // 0x1406f7575: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t462;
    *(uint8_t*)0x7fff001fedfe = t463;
    *(uint8_t*)0x7fff001fedfd = t464;
    *(uint8_t*)0x7fff001fedfc = t465;
    *(uint8_t*)0x7fff001fedfb = t466;
    *(uint8_t*)0x7fff001fedfa = t467;
    *(uint8_t*)0x7fff001fedf9 = t468;
    *(uint64_t*)0x7fff001fedf8 = v3469;

    // 0x1406f7581: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3482;

    // 0x1406f7590: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3495;

    // 0x1406f75a3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3510;

    // 0x1406f75b1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcaf39d7cb93243a3;

    // 0x1406f75c5: imul ecx, ebx, 0xffff83bf
    *(bytes<0>*)<sym> = t469;

    // 0x1406f75cb: mov word ptr [rax + r15], cx
    *(uint8_t*)0x7fff001fedd1 = t470;
    *(uint16_t*)0x7fff001fedd0 = t471;

    // 0x1406f75e6: cmp edx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f7601: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f7635: mov eax, dword ptr [r14 + rdx]
    *(bytes<0>*)<sym> = t472;

    // 0x1406f7639: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t473;

    // 0x1406f763c: shr eax, 0x12
    *(bytes<0>*)<sym> = t474;

    // 0x1406f7644: and ecx, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1406f7646: cmp ecx, 1
    *(bytes<0>*)<sym> = t476;

    // 0x1406f764d: shl eax, 0x12
    *(bytes<0>*)<sym> = t477;

    // 0x1406f7650: or eax, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x1406f7652: mov dword ptr [r14 + rdx], eax
    *(uint8_t*)0x7fff001fedd3 = t479;
    *(uint8_t*)0x7fff001fedd2 = t480;
    *(uint8_t*)0x7fff001fedd1 = t481;
    *(uint32_t*)0x7fff001fedd0 = v3737;

    // 0x1406f765a: mov ecx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1406f765c: and ecx, r13d
    *(bytes<0>*)<sym> = t483;

    // 0x1406f765f: lea eax, [rbx + 4]
    *(bytes<0>*)<sym> = t484;

    // 0x1406f7662: and eax, r13d
    *(bytes<0>*)<sym> = t485;

    // 0x1406f766c: mov r14d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1406f766f: and r14d, r13d
    *(bytes<0>*)<sym> = t487;

    // 0x1406f7672: cmp eax, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1406f7674: adc edx, 0
    *(bytes<0>*)<sym> = t489;

    // 0x1406f7680: and ecx, r13d
    *(bytes<0>*)<sym> = t490;

    // 0x1406f768a: cmp ecx, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x1406f7690: movzx ecx, dl
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x1406f76b9: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1406f76c9: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f76db: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f770d: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t494;
    *(uint8_t*)0x7fff001fed2e = t495;
    *(uint8_t*)0x7fff001fed2d = t496;
    *(uint8_t*)0x7fff001fed2c = t497;
    *(uint8_t*)0x7fff001fed2b = t479;
    *(uint8_t*)0x7fff001fed2a = t480;
    *(uint8_t*)0x7fff001fed29 = t481;
    *(uint64_t*)0x7fff001fed28 = v3905;

    // 0x1406f771c: and edx, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1406f7721: lea esi, [rdi + r14]
    *(bytes<0>*)<sym> = t499;

    // 0x1406f7725: and esi, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x1406f7729: shr ebx, 0x12
    *(bytes<0>*)<sym> = t501;

    // 0x1406f772f: shr r8d, 0x12
    *(bytes<0>*)<sym> = t501;

    // 0x1406f7733: cmp esi, edx
    *(bytes<0>*)<sym> = t502;

    // 0x1406f7739: shl r8d, 0x12
    *(bytes<0>*)<sym> = t503;

    // 0x1406f773d: or r8d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x1406f7740: mov dword ptr [rcx + rax], r8d
    *(uint8_t*)0x7fff001fedd3 = t505;
    *(uint8_t*)0x7fff001fedd2 = t506;
    *(uint8_t*)0x7fff001fedd1 = t507;
    *(uint32_t*)0x7fff001fedd0 = v4113;

    // 0x1406f777d: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fedd7 = t508;
    *(uint8_t*)0x7fff001fedd6 = t509;
    *(uint8_t*)0x7fff001fedd5 = t510;
    *(uint8_t*)0x7fff001fedd4 = t511;
    *(uint8_t*)0x7fff001fedd3 = t512;
    *(uint8_t*)0x7fff001fedd2 = t513;
    *(uint8_t*)0x7fff001fedd1 = t514;
    *(uint64_t*)0x7fff001fedd0 = v4173;

    // 0x1406f77ac: mov qword ptr [rdx + r14], r13
    *(uint8_t*)0x7fff001fedd7 = t515;
    *(uint8_t*)0x7fff001fedd6 = t516;
    *(uint8_t*)0x7fff001fedd5 = t517;
    *(uint8_t*)0x7fff001fedd4 = t518;
    *(uint8_t*)0x7fff001fedd3 = t519;
    *(uint8_t*)0x7fff001fedd2 = t520;
    *(uint8_t*)0x7fff001fedd1 = t521;
    *(uint64_t*)0x7fff001fedd0 = v4219;

    // 0x1406f77d5: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001fedd7 = t522;
    *(uint8_t*)0x7fff001fedd6 = t523;
    *(uint8_t*)0x7fff001fedd5 = t524;
    *(uint8_t*)0x7fff001fedd4 = t525;
    *(uint8_t*)0x7fff001fedd3 = t526;
    *(uint8_t*)0x7fff001fedd2 = t527;
    *(uint8_t*)0x7fff001fedd1 = t528;
    *(uint64_t*)0x7fff001fedd0 = v4263;

    // 0x1406f77fe: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v4307;

    // 0x1406f782a: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001fedd7 = t536;
    *(uint8_t*)0x7fff001fedd6 = t537;
    *(uint8_t*)0x7fff001fedd5 = t538;
    *(uint8_t*)0x7fff001fedd4 = t539;
    *(uint8_t*)0x7fff001fedd3 = t540;
    *(uint8_t*)0x7fff001fedd2 = t541;
    *(uint8_t*)0x7fff001fedd1 = t542;
    *(uint64_t*)0x7fff001fedd0 = v4351;

    // 0x1406f784f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3310;

    // 0x1406f7857: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001fedd7 = t543;
    *(uint8_t*)0x7fff001fedd6 = t544;
    *(uint8_t*)0x7fff001fedd5 = t545;
    *(uint8_t*)0x7fff001fedd4 = t546;
    *(uint8_t*)0x7fff001fedd3 = t547;
    *(uint8_t*)0x7fff001fedd2 = t548;
    *(uint8_t*)0x7fff001fedd1 = t549;
    *(uint64_t*)0x7fff001fedd0 = v4406;

    // 0x1406f7896: mov qword ptr [rax + r14], rsi
    *(uint64_t*)0x7fff001fedd0 = v4449;

    // 0x1406f78c8: mov qword ptr [rax + r14], rcx
    *(uint64_t*)0x7fff001fedd0 = v4521;

    // 0x1406f78e1: cmp rsi, 0x2d
    *(bytes<0>*)<sym> = t550;

    // 0x1406f78e5: adc r9d, 0
    *(bytes<0>*)<sym> = t551;

    // 0x1406f7922: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v4647;

    // 0x1406f7994: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t552;
    *(uint8_t*)0x7fff001fed3e = t553;
    *(uint8_t*)0x7fff001fed3d = t554;
    *(uint8_t*)0x7fff001fed3c = t555;
    *(uint8_t*)0x7fff001fed3b = t556;
    *(uint8_t*)0x7fff001fed3a = t557;
    *(uint8_t*)0x7fff001fed39 = t558;
    *(uint64_t*)0x7fff001fed38 = v4778;

    // 0x1406f79da: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t559;
    *(uint8_t*)0x7fff001fed36 = t560;
    *(uint8_t*)0x7fff001fed35 = t561;
    *(uint8_t*)0x7fff001fed34 = t562;
    *(uint8_t*)0x7fff001fed33 = t563;
    *(uint8_t*)0x7fff001fed32 = t564;
    *(uint8_t*)0x7fff001fed31 = t565;
    *(uint64_t*)0x7fff001fed30 = v4858;

    // 0x1406f7a23: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t566;
    *(uint8_t*)0x7fff001fed46 = t567;
    *(uint8_t*)0x7fff001fed45 = t568;
    *(uint8_t*)0x7fff001fed44 = t569;
    *(uint8_t*)0x7fff001fed43 = t570;
    *(uint8_t*)0x7fff001fed42 = t571;
    *(uint8_t*)0x7fff001fed41 = t572;
    *(uint64_t*)0x7fff001fed40 = v4940;

    // 0x1406f7a61: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5001;

    // 0x1406f7ac1: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5129;

    // 0x1406f7b31: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1406f7b4f: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5301;

    // 0x1406f7bba: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t573;
    *(uint8_t*)0x7fff001fee2e = t573;

    // 0x1406f7c03: cmp r15, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x1406f7c0a: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t575;
    *(uint8_t*)0x7fff001fee2f = t575;

    // 0x1406f7c36: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5566;

    // 0x1406f7c44: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t576;
    *(uint8_t*)0x7fff001fed4e = t577;
    *(uint8_t*)0x7fff001fed4d = t578;
    *(uint8_t*)0x7fff001fed4c = t579;
    *(uint8_t*)0x7fff001fed4b = t580;
    *(uint8_t*)0x7fff001fed4a = t581;
    *(uint8_t*)0x7fff001fed49 = t582;
    *(uint64_t*)0x7fff001fed48 = v5595;

    // 0x1406f7d74: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5962;

    // 0x1406f7da0: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffc00ca;

    // 0x1406f7e0f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcc80024f1bf245d3;

    // 0x1406f7e27: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5998;

    // 0x1406f7e5a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7b96c0af4e50ba83;

    // 0x1406f7ea1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x19137b7d8feea201;

    // 0x1406f7ec1: movzx eax, al
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x1406f7ed1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6374;

    // 0x1406f7fb5: mov eax, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x1406f7fbd: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x5;

    // 0x1406f7fc2: movzx eax, sil
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x1406f7ff1: mov ecx, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x1406f8080: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v6587;

    // 0x1406f80b0: mov qword ptr [rsi], r8
    *(uint64_t*)0x7fff001fee40 = v6891;

    // 0x1406f80b3: mov qword ptr [rsi + 8], r15
    *(uint8_t*)0x7fff001fee4f = t588;
    *(uint8_t*)0x7fff001fee4e = t589;
    *(uint8_t*)0x7fff001fee4d = t590;
    *(uint8_t*)0x7fff001fee4c = t591;
    *(uint8_t*)0x7fff001fee4b = t592;
    *(uint8_t*)0x7fff001fee4a = t593;
    *(uint8_t*)0x7fff001fee49 = t594;
    *(uint64_t*)0x7fff001fee48 = v6602;

    // 0x1406f80b7: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t595;
    *(uint8_t*)0x7fff001fee76 = t596;
    *(uint8_t*)0x7fff001fee75 = t597;
    *(uint8_t*)0x7fff001fee74 = t598;
    *(uint8_t*)0x7fff001fee73 = t599;
    *(uint8_t*)0x7fff001fee72 = t600;
    *(uint8_t*)0x7fff001fee71 = t601;
    *(uint64_t*)0x7fff001fee70 = v6699;

    // 0x1406f80bb: mov qword ptr [rsi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t602;
    *(uint8_t*)0x7fff001fee96 = t603;
    *(uint8_t*)0x7fff001fee95 = t604;
    *(uint8_t*)0x7fff001fee94 = t605;
    *(uint8_t*)0x7fff001fee93 = t606;
    *(uint8_t*)0x7fff001fee92 = t607;
    *(uint8_t*)0x7fff001fee91 = t608;
    *(uint64_t*)0x7fff001fee90 = v6783;

    // 0x1406f80bf: mov qword ptr [rsi + 0xa8], r13
    *(uint64_t*)0x7fff001feee8 = v6856;

    // 0x1406f80d9: movzx esi, al
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x1406f80dc: and esi, edx
    *(bytes<0>*)<sym> = t611;

    // 0x1406f814c: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7079;

    // 0x1406f8176: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t612;
    *(uint8_t*)0x7fff001fef46 = t613;
    *(uint8_t*)0x7fff001fef45 = t614;
    *(uint8_t*)0x7fff001fef44 = t615;
    *(uint8_t*)0x7fff001fef43 = t616;
    *(uint8_t*)0x7fff001fef42 = t617;
    *(uint8_t*)0x7fff001fef41 = t618;
    *(uint64_t*)0x7fff001fef40 = v7114;

    // 0x1406f81d9: movzx edx, dl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1406f81f8: movzx eax, r14b
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t621;

    // 0x1406f8239: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t622;
    *(uint8_t*)0x7fff001fef66 = t623;
    *(uint8_t*)0x7fff001fef65 = t624;
    *(uint8_t*)0x7fff001fef64 = t625;
    *(uint8_t*)0x7fff001fef63 = t626;
    *(uint8_t*)0x7fff001fef62 = t627;
    *(uint8_t*)0x7fff001fef61 = t628;
    *(uint64_t*)0x7fff001fef60 = v7145;

    // 0x1406f825f: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7358;

    // 0x1406f8266: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7371;

    // 0x1406f8332: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7611;

    // 0x1406f8346: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7632;

    // 0x142ab0a89: push rbp
    *(uint8_t*)0x7fff001fee37 = t629;
    *(uint8_t*)0x7fff001fee36 = t630;
    *(uint8_t*)0x7fff001fee35 = t631;
    *(uint8_t*)0x7fff001fee34 = t632;
    *(uint8_t*)0x7fff001fee33 = t633;
    *(uint8_t*)0x7fff001fee32 = t634;
    *(uint8_t*)0x7fff001fee31 = t635;
    *(uint64_t*)0x7fff001fee30 = v7843;

    // 0x142ab0aa4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7872;

    // 0x142ab0b4e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab0b61: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v7983;

    // 0x142ab0b8a: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v8021;

    // 0x142ab0b9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab0ba3: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x142ab0be2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab0bed: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v8247;

    // 0x142ab0bff: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8262;

    // 0x142ab0c0f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf4b47ae397f7d14;

    // 0x142ab0c23: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb1d3ee7d0c04ed8;

    // 0x142ab0c34: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb1d3ee7d0c04ed7;

    // 0x142ab0c40: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v8303;

    // 0x142ab0c78: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v8403;

    // 0x142ab0c84: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t636;
    *(uint8_t*)0x7fff001fedbe = t637;
    *(uint8_t*)0x7fff001fedbd = t638;
    *(uint8_t*)0x7fff001fedbc = t639;
    *(uint8_t*)0x7fff001fedbb = t640;
    *(uint8_t*)0x7fff001fedba = t641;
    *(uint8_t*)0x7fff001fedb9 = t642;
    *(uint64_t*)0x7fff001fedb8 = v8416;

    // 0x142ab0c8d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t643;
    *(uint8_t*)0x7fff001fed16 = t644;
    *(uint8_t*)0x7fff001fed15 = t645;
    *(uint8_t*)0x7fff001fed14 = t646;
    *(uint8_t*)0x7fff001fed13 = t647;
    *(uint8_t*)0x7fff001fed12 = t648;
    *(uint8_t*)0x7fff001fed11 = t649;
    *(uint64_t*)0x7fff001fed10 = v8429;

    // 0x142ab0c99: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t650;
    *(uint8_t*)0x7fff001fed0e = t651;
    *(uint8_t*)0x7fff001fed0d = t652;
    *(uint8_t*)0x7fff001fed0c = t653;
    *(uint8_t*)0x7fff001fed0b = t654;
    *(uint8_t*)0x7fff001fed0a = t655;
    *(uint8_t*)0x7fff001fed09 = t656;
    *(uint64_t*)0x7fff001fed08 = v8442;

    // 0x142ab0ca8: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t657;
    *(uint8_t*)0x7fff001fedfe = t658;
    *(uint8_t*)0x7fff001fedfd = t659;
    *(uint8_t*)0x7fff001fedfc = t660;
    *(uint8_t*)0x7fff001fedfb = t661;
    *(uint8_t*)0x7fff001fedfa = t662;
    *(uint8_t*)0x7fff001fedf9 = t663;
    *(uint64_t*)0x7fff001fedf8 = v8455;

    // 0x142ab0cb4: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v8468;

    // 0x142ab0cc3: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t664;
    *(uint8_t*)0x7fff001feda6 = t665;
    *(uint8_t*)0x7fff001feda5 = t666;
    *(uint8_t*)0x7fff001feda4 = t667;
    *(uint8_t*)0x7fff001feda3 = t668;
    *(uint8_t*)0x7fff001feda2 = t669;
    *(uint8_t*)0x7fff001feda1 = t670;
    *(uint64_t*)0x7fff001feda0 = v8481;

    // 0x142ab0cd2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t671;
    *(uint8_t*)0x7fff001fedf6 = t672;
    *(uint8_t*)0x7fff001fedf5 = t673;
    *(uint8_t*)0x7fff001fedf4 = t674;
    *(uint8_t*)0x7fff001fedf3 = t675;
    *(uint8_t*)0x7fff001fedf2 = t676;
    *(uint8_t*)0x7fff001fedf1 = t677;
    *(uint64_t*)0x7fff001fedf0 = v8494;

    // 0x142ab0cde: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t678;
    *(uint8_t*)0x7fff001fed9e = t679;
    *(uint8_t*)0x7fff001fed9d = t680;
    *(uint8_t*)0x7fff001fed9c = t681;
    *(uint8_t*)0x7fff001fed9b = t682;
    *(uint8_t*)0x7fff001fed9a = t683;
    *(uint8_t*)0x7fff001fed99 = t684;
    *(uint64_t*)0x7fff001fed98 = v8507;

    // 0x142ab0ced: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v8520;

    // 0x142ab0cfc: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v8533;

    // 0x142ab0d03: mov word ptr [rsi + rcx], dx
    *(uint16_t*)0x7fff001fed60 = 0xd944;

    // 0x142ab0daa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8729;

    // 0x142ab0dd8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8789;

    // 0x142ab0e84: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v8322;

    // 0x142ab0e8b: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v7870;

    // 0x142ab0e95: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9022;

    // 0x142ab0ea6: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v8910;

    // 0x142ab0ec4: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9091;

    // 0x142ab0ede: mov ebx, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x142ab0ee1: and ebx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x142ab0ee3: lea esi, [r11 + 0x2a]
    *(bytes<0>*)<sym> = t687;

    // 0x142ab0ee7: and esi, eax
    *(bytes<0>*)<sym> = t688;

    // 0x142ab0ef0: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v7833;

    // 0x142ab0ef7: mov r12d, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x142ab0efa: and r12d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x142ab0efd: cmp esi, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x142ab0eff: adc r14d, 0
    *(bytes<0>*)<sym> = t692;

    // 0x142ab0f03: and eax, r14d
    *(bytes<0>*)<sym> = t693;

    // 0x142ab0f14: cmp eax, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x142ab0f17: adc ebx, 0
    *(bytes<0>*)<sym> = t695;

    // 0x142ab0f39: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t696;
    *(uint8_t*)0x7fff001fee2e = t697;
    *(uint8_t*)0x7fff001fee2d = t698;
    *(uint8_t*)0x7fff001fee2c = t699;
    *(uint8_t*)0x7fff001fee2b = t700;
    *(uint8_t*)0x7fff001fee2a = t701;
    *(uint8_t*)0x7fff001fee29 = t702;
    *(uint64_t*)0x7fff001fee28 = v9280;

    // 0x142ab1005: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9463;

    // 0x142ab1022: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v9554;

    // 0x142ab1063: mov qword ptr [rcx + r13], r15
    *(uint64_t*)0x7fff001ff070 = v9627;

    // 0x142ab107b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab1090: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v9672;

    // 0x142ab10a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9687;

    // 0x142ab10ba: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v9702;

    // 0x142ab10da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9723;

    // 0x142ab11b0: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v9848;

    // 0x142ab11fe: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v10061;

    // 0x142ab1246: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9d9deddfe7285c61;

    // 0x142ab1287: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v10231;

    // 0x142ab12b2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10282;

    // 0x142ab12c7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10301;

    // 0x142ab13d5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10615;

    // 0x142ab1416: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t703;
    *(uint8_t*)0x7fff001fed46 = t704;
    *(uint8_t*)0x7fff001fed45 = t705;
    *(uint8_t*)0x7fff001fed44 = t706;
    *(uint8_t*)0x7fff001fed43 = t707;
    *(uint8_t*)0x7fff001fed42 = t708;
    *(uint8_t*)0x7fff001fed41 = t709;
    *(uint64_t*)0x7fff001fed40 = v10704;

    // 0x142ab1439: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10752;

    // 0x142ab1485: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v10845;

    // 0x142ab1492: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10872;

    // 0x142ab1512: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11029;

    // 0x142ab152d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa357a7d81db44f81;

    // 0x142ab1537: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v11077;

    // 0x142ab1580: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ebe8de1fae5830b;

    // 0x142ab158a: mov dword ptr [rbp - 0x9c], r8d
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142ab15ca: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb583735d7a451787;

    // 0x142ab15df: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v11259;

    // 0x142ab15f8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11276;

    // 0x142ab161e: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142ab165d: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xeb;
    *(uint8_t*)0x7fff001fedce = 0x38;
    *(uint8_t*)0x7fff001fedcd = 0x2c;
    *(uint8_t*)0x7fff001fedcc = 0xae;
    *(uint8_t*)0x7fff001fedcb = 0x85;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0x8c;
    *(uint64_t*)0x7fff001fedc8 = v11379;

    // 0x142ab1694: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v11326;

    // 0x142ab1778: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v11742;

    // 0x142ab1783: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x62;
    *(uint8_t*)0x7fff001fee46 = 0x36;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xab;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xc9;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v11742;

    // 0x142ab1786: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t710;
    *(uint8_t*)0x7fff001fee4e = t711;
    *(uint8_t*)0x7fff001fee4d = t712;
    *(uint8_t*)0x7fff001fee4c = t713;
    *(uint8_t*)0x7fff001fee4b = t714;
    *(uint8_t*)0x7fff001fee4a = t715;
    *(uint8_t*)0x7fff001fee49 = t716;
    *(uint64_t*)0x7fff001fee48 = v11724;

    // 0x142ab1884: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t717;
    *(uint8_t*)0x7fff001fee76 = t718;
    *(uint8_t*)0x7fff001fee75 = t719;
    *(uint8_t*)0x7fff001fee74 = t720;
    *(uint8_t*)0x7fff001fee73 = t721;
    *(uint8_t*)0x7fff001fee72 = t722;
    *(uint8_t*)0x7fff001fee71 = t723;
    *(uint64_t*)0x7fff001fee70 = v12038;

    // 0x142ab18bc: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12118;

    // 0x142ab18d6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12153;

    // 0x142ab1983: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12407;

    // 0x142ab199f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12442;

    // 0x142ab19bb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v12477;

    // 0x142ab19d7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v12512;

    // 0x142ab1b1c: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12844;

    // 0x142ab1b72: mov qword ptr [r13 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v12974;

    // 0x142ab1b86: mov qword ptr [r13 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v13003;

    // 0x142ab1b97: mov qword ptr [r13 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v13032;

    // 0x142ab1be8: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v13152;

    // 0x142ab1bf0: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v13144;

    // 0x142ab1bf8: mov qword ptr [r12 + 0x160], rdi
    *(uint64_t*)0x7fff001fefa0 = v13136;

    // 0x142ab1cd7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13437;

    // 0x142ab1cfa: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13467;

    // 0x142ab1d1a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13498;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13693;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t724;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2644;
    *(uint8_t*)0x7fff001ff066 = v2645;
    *(uint8_t*)0x7fff001ff065 = v2646;
    *(uint8_t*)0x7fff001ff064 = v2647;
    *(uint8_t*)0x7fff001ff063 = v2648;
    *(uint8_t*)0x7fff001ff062 = v2649;
    *(uint8_t*)0x7fff001ff061 = v2650;
    *(uint8_t*)0x7fff001ff060 = v2651;
    *(uint8_t*)0x7fff001ff05f = v2625;
    *(uint8_t*)0x7fff001ff05e = v2626;
    *(uint8_t*)0x7fff001ff05d = v2627;
    *(uint8_t*)0x7fff001ff05c = v2628;
    *(uint8_t*)0x7fff001ff05b = v2629;
    *(uint8_t*)0x7fff001ff05a = v2630;
    *(uint8_t*)0x7fff001ff059 = v2631;
    *(uint128_t*)0x7fff001ff058 = v13779;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t725;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2494;
    *(uint8_t*)0x7fff001feff6 = v2495;
    *(uint8_t*)0x7fff001feff5 = v2496;
    *(uint8_t*)0x7fff001feff4 = v2497;
    *(uint8_t*)0x7fff001feff3 = v2498;
    *(uint8_t*)0x7fff001feff2 = v2499;
    *(uint8_t*)0x7fff001feff1 = v2500;
    *(uint8_t*)0x7fff001feff0 = v2501;
    *(uint8_t*)0x7fff001fefef = v7119;
    *(uint8_t*)0x7fff001fefee = v7120;
    *(uint8_t*)0x7fff001fefed = v7121;
    *(uint8_t*)0x7fff001fefec = v7122;
    *(uint8_t*)0x7fff001fefeb = v7123;
    *(uint8_t*)0x7fff001fefea = v7124;
    *(uint8_t*)0x7fff001fefe9 = v7125;
    *(uint128_t*)0x7fff001fefe8 = v13990;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t726;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2472;
    *(uint8_t*)0x7fff001fefe6 = v2473;
    *(uint8_t*)0x7fff001fefe5 = v2474;
    *(uint8_t*)0x7fff001fefe4 = v2475;
    *(uint8_t*)0x7fff001fefe3 = v2476;
    *(uint8_t*)0x7fff001fefe2 = v2477;
    *(uint8_t*)0x7fff001fefe1 = v2478;
    *(uint8_t*)0x7fff001fefdf = v12977;
    *(uint8_t*)0x7fff001fefde = v12978;
    *(uint8_t*)0x7fff001fefdd = v12979;
    *(uint8_t*)0x7fff001fefdc = v12980;
    *(uint8_t*)0x7fff001fefdb = v12981;
    *(uint8_t*)0x7fff001fefda = v12982;
    *(uint8_t*)0x7fff001fefd9 = v12983;
    *(uint128_t*)0x7fff001fefd8 = v14021;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t727;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2450;
    *(uint8_t*)0x7fff001fefd6 = v2451;
    *(uint8_t*)0x7fff001fefd5 = v2452;
    *(uint8_t*)0x7fff001fefd4 = v2453;
    *(uint8_t*)0x7fff001fefd3 = v2454;
    *(uint8_t*)0x7fff001fefd2 = v2455;
    *(uint8_t*)0x7fff001fefd1 = v2456;
    *(uint8_t*)0x7fff001fefd0 = v2457;
    *(uint8_t*)0x7fff001fefcf = v2431;
    *(uint8_t*)0x7fff001fefce = v2432;
    *(uint8_t*)0x7fff001fefcd = v2433;
    *(uint8_t*)0x7fff001fefcc = v2434;
    *(uint8_t*)0x7fff001fefcb = v2435;
    *(uint8_t*)0x7fff001fefca = v2436;
    *(uint8_t*)0x7fff001fefc9 = v2437;
    *(uint128_t*)0x7fff001fefc8 = v14052;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint128_t*)0x7fff001fefa8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x2;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t728;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2143;
    *(uint8_t*)0x7fff001fef26 = v2144;
    *(uint8_t*)0x7fff001fef25 = v2145;
    *(uint8_t*)0x7fff001fef24 = v2146;
    *(uint8_t*)0x7fff001fef23 = v2147;
    *(uint8_t*)0x7fff001fef22 = v2148;
    *(uint8_t*)0x7fff001fef21 = v2149;
    *(uint8_t*)0x7fff001fef20 = v2150;
    *(uint8_t*)0x7fff001fef1f = v12049;
    *(uint8_t*)0x7fff001fef1e = v12050;
    *(uint8_t*)0x7fff001fef1d = v12051;
    *(uint8_t*)0x7fff001fef1c = v12052;
    *(uint8_t*)0x7fff001fef1b = v12053;
    *(uint8_t*)0x7fff001fef1a = v12054;
    *(uint8_t*)0x7fff001fef19 = v12055;
    *(uint128_t*)0x7fff001fef18 = v14383;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t729;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v11775;
    *(uint8_t*)0x7fff001feef6 = v11776;
    *(uint8_t*)0x7fff001feef5 = v11777;
    *(uint8_t*)0x7fff001feef4 = v11778;
    *(uint8_t*)0x7fff001feef3 = v11779;
    *(uint8_t*)0x7fff001feef2 = v11780;
    *(uint8_t*)0x7fff001feef1 = v11781;
    *(uint8_t*)0x7fff001feeef = v11764;
    *(uint8_t*)0x7fff001feeee = v11765;
    *(uint8_t*)0x7fff001feeed = v11766;
    *(uint8_t*)0x7fff001feeec = v11767;
    *(uint8_t*)0x7fff001feeeb = v11768;
    *(uint8_t*)0x7fff001feeea = v11769;
    *(uint8_t*)0x7fff001feee9 = v11770;
    *(uint128_t*)0x7fff001feee8 = v14474;

    // 0x140137e88: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeef = 0xff;
    *(uint8_t*)0x7fff001feeee = 0xeb;
    *(uint8_t*)0x7fff001feeed = 0x71;
    *(uint8_t*)0x7fff001feeec = 0x74;
    *(uint8_t*)0x7fff001feeeb = 0x1f;
    *(uint8_t*)0x7fff001feeea = 0xea;
    *(uint8_t*)0x7fff001feee9 = 0x62;
    *(uint64_t*)0x7fff001feee8 = v14529;

    // 0x140137e99: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff08f = 0x9f;
    *(uint8_t*)0x7fff001ff08e = 0xc9;
    *(uint8_t*)0x7fff001ff08d = 0xab;
    *(uint8_t*)0x7fff001ff08c = 0xa9;
    *(uint8_t*)0x7fff001ff08b = 0x78;
    *(uint8_t*)0x7fff001ff08a = 0x5;
    *(uint8_t*)0x7fff001ff089 = 0x4b;
    *(uint64_t*)0x7fff001ff088 = v14550;

    // 0x1406d158d: push rbp
    *(uint8_t*)0x7fff001feed7 = t730;
    *(uint8_t*)0x7fff001feed6 = t731;
    *(uint8_t*)0x7fff001feed5 = t732;
    *(uint8_t*)0x7fff001feed4 = t733;
    *(uint8_t*)0x7fff001feed3 = t734;
    *(uint8_t*)0x7fff001feed2 = t735;
    *(uint8_t*)0x7fff001feed1 = t736;
    *(uint64_t*)0x7fff001feed0 = v13689;

    // 0x1406d15a8: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001fec0f = 0x9f;
    *(uint8_t*)0x7fff001fec0e = 0xc9;
    *(uint8_t*)0x7fff001fec0d = 0xab;
    *(uint8_t*)0x7fff001fec0c = 0xa9;
    *(uint8_t*)0x7fff001fec0b = 0x78;
    *(uint8_t*)0x7fff001fec0a = 0x5;
    *(uint8_t*)0x7fff001fec09 = 0x4b;
    *(uint64_t*)0x7fff001fec08 = v14613;

    // 0x1406d15b9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf37b26774f365b1b;

    // 0x1406d15bc: setb byte ptr [rbp - 0x488]
    *(uint8_t*)0x7fff001fea48 = 0x1;

    // 0x1406d15cf: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf37b26774f365b1c;

    // 0x1406d15d6: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14657;

    // 0x1406d15f4: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fee70 = v14678;

    // 0x1406d15fb: mov qword ptr [rbp - 0x970], rdx
    *(uint8_t*)0x7fff001fe567 = t737;
    *(uint8_t*)0x7fff001fe566 = t738;
    *(uint8_t*)0x7fff001fe565 = t739;
    *(uint8_t*)0x7fff001fe564 = t740;
    *(uint8_t*)0x7fff001fe563 = t741;
    *(uint8_t*)0x7fff001fe562 = t742;
    *(uint8_t*)0x7fff001fe561 = t743;
    *(uint64_t*)0x7fff001fe560 = v14611;

    // 0x1406d1617: cmp rdx, 0x60
    *(bytes<0>*)<sym> = t744;

    // 0x1406d161b: adc esi, 0
    *(bytes<0>*)<sym> = t745;

    // 0x1406d1626: mov qword ptr [rbp - 0x690], rcx
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v14751;

    // 0x1406d16d7: mov qword ptr [rbp - 0x8f8], rbx
    *(uint8_t*)0x7fff001fe5df = 0x22;
    *(uint8_t*)0x7fff001fe5de = 0x5;
    *(uint8_t*)0x7fff001fe5dd = 0xd3;
    *(uint8_t*)0x7fff001fe5dc = 0x29;
    *(uint8_t*)0x7fff001fe5db = 0x31;
    *(uint8_t*)0x7fff001fe5da = 0xe5;
    *(uint8_t*)0x7fff001fe5d9 = 0xcf;
    *(uint64_t*)0x7fff001fe5d8 = v14887;

    // 0x1406d16f0: mov qword ptr [rbp - 0x968], rcx
    *(uint8_t*)0x7fff001fe56f = 0xbb;
    *(uint8_t*)0x7fff001fe56e = 0xfa;
    *(uint8_t*)0x7fff001fe56d = 0x7a;
    *(uint8_t*)0x7fff001fe56c = 0xee;
    *(uint8_t*)0x7fff001fe56b = 0xf7;
    *(uint8_t*)0x7fff001fe56a = 0xee;
    *(uint8_t*)0x7fff001fe569 = 0xfc;
    *(uint64_t*)0x7fff001fe568 = v14996;

    // 0x1406d1737: mov qword ptr [rbp - 0x960], rcx
    *(uint8_t*)0x7fff001fe577 = 0xee;
    *(uint8_t*)0x7fff001fe576 = 0x2f;
    *(uint8_t*)0x7fff001fe575 = 0xec;
    *(uint8_t*)0x7fff001fe574 = 0x16;
    *(uint8_t*)0x7fff001fe573 = 0x60;
    *(uint8_t*)0x7fff001fe572 = 0x16;
    *(uint8_t*)0x7fff001fe571 = 0x33;
    *(uint64_t*)0x7fff001fe570 = v15076;

    // 0x1406d1807: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x1a;
    *(uint8_t*)0x7fff001fed1a = 0x46;
    *(uint8_t*)0x7fff001fed19 = 0x8c;
    *(uint64_t*)0x7fff001fed18 = v14787;

    // 0x1406d185c: mov qword ptr [rbp - 0x6a8], r12
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x7f;
    *(uint8_t*)0x7fff001fe82c = 0xff;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x1f;
    *(uint8_t*)0x7fff001fe829 = 0xee;
    *(uint64_t*)0x7fff001fe828 = v14506;

    // 0x1406d1867: mov qword ptr [rbp - 0x6b0], rdx
    *(uint8_t*)0x7fff001fe827 = 0xff;
    *(uint8_t*)0x7fff001fe826 = 0xeb;
    *(uint8_t*)0x7fff001fe825 = 0x71;
    *(uint8_t*)0x7fff001fe824 = 0x74;
    *(uint8_t*)0x7fff001fe823 = 0x1f;
    *(uint8_t*)0x7fff001fe822 = 0xea;
    *(uint8_t*)0x7fff001fe821 = 0x62;
    *(uint64_t*)0x7fff001fe820 = v15447;

    // 0x1406d1873: mov qword ptr [rbp - 0x900], rdx
    *(uint8_t*)0x7fff001fe5d7 = t746;
    *(uint8_t*)0x7fff001fe5d6 = t747;
    *(uint8_t*)0x7fff001fe5d5 = t748;
    *(uint8_t*)0x7fff001fe5d4 = t749;
    *(uint8_t*)0x7fff001fe5d3 = t750;
    *(uint8_t*)0x7fff001fe5d2 = t751;
    *(uint8_t*)0x7fff001fe5d1 = t752;
    *(uint64_t*)0x7fff001fe5d0 = v15460;

    // 0x1406d187f: mov qword ptr [rbp - 0x490], rdx
    *(uint8_t*)0x7fff001fea47 = t753;
    *(uint8_t*)0x7fff001fea46 = t754;
    *(uint8_t*)0x7fff001fea45 = t755;
    *(uint8_t*)0x7fff001fea44 = t756;
    *(uint8_t*)0x7fff001fea43 = t757;
    *(uint8_t*)0x7fff001fea42 = t758;
    *(uint8_t*)0x7fff001fea41 = t759;
    *(uint64_t*)0x7fff001fea40 = v15473;

    // 0x1406d188b: mov qword ptr [rbp - 0x3f0], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v15486;

    // 0x1406d189a: mov qword ptr [rbp - 0x608], rdx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v15499;

    // 0x1406d18a9: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x7f;
    *(uint8_t*)0x7fff001feaec = 0xff;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0xf0;
    *(uint64_t*)0x7fff001feae8 = v15512;

    // 0x1406d18b8: mov qword ptr [rbp - 0x498], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x1;
    *(uint8_t*)0x7fff001fea3b = 0x40;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x3d;
    *(uint64_t*)0x7fff001fea38 = v15525;

    // 0x1406d18c7: mov qword ptr [rbp - 0x908], rdx
    *(uint8_t*)0x7fff001fe5cf = t760;
    *(uint8_t*)0x7fff001fe5ce = t761;
    *(uint8_t*)0x7fff001fe5cd = t762;
    *(uint8_t*)0x7fff001fe5cc = t763;
    *(uint8_t*)0x7fff001fe5cb = t764;
    *(uint8_t*)0x7fff001fe5ca = t765;
    *(uint8_t*)0x7fff001fe5c9 = t766;
    *(uint64_t*)0x7fff001fe5c8 = v15538;

    // 0x1406d18d6: mov qword ptr [rbp - 0x618], rdx
    *(uint8_t*)0x7fff001fe8bf = t767;
    *(uint8_t*)0x7fff001fe8be = t768;
    *(uint8_t*)0x7fff001fe8bd = t769;
    *(uint8_t*)0x7fff001fe8bc = t770;
    *(uint8_t*)0x7fff001fe8bb = t771;
    *(uint8_t*)0x7fff001fe8ba = t772;
    *(uint8_t*)0x7fff001fe8b9 = t773;
    *(uint64_t*)0x7fff001fe8b8 = v15551;

    // 0x1406d18e5: mov qword ptr [rbp - 0x958], rdx
    *(uint8_t*)0x7fff001fe57f = 0x0;
    *(uint8_t*)0x7fff001fe57e = 0x0;
    *(uint8_t*)0x7fff001fe57d = 0x0;
    *(uint8_t*)0x7fff001fe57c = 0x0;
    *(uint8_t*)0x7fff001fe57b = 0x0;
    *(uint8_t*)0x7fff001fe57a = 0x0;
    *(uint8_t*)0x7fff001fe579 = 0x0;
    *(uint64_t*)0x7fff001fe578 = v15564;

    // 0x1406d18f4: mov qword ptr [rbp - 0x698], rdx
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v15577;

    // 0x1406d1903: mov qword ptr [rbp - 0x6a0], rdx
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v15590;

    // 0x1406d1912: mov qword ptr [rbp - 0x950], rdx
    *(uint8_t*)0x7fff001fe587 = 0x0;
    *(uint8_t*)0x7fff001fe586 = 0x0;
    *(uint8_t*)0x7fff001fe585 = 0x0;
    *(uint8_t*)0x7fff001fe584 = 0x0;
    *(uint8_t*)0x7fff001fe583 = 0x0;
    *(uint8_t*)0x7fff001fe582 = 0x0;
    *(uint8_t*)0x7fff001fe581 = 0x0;
    *(uint64_t*)0x7fff001fe580 = v15603;

    // 0x1406d1924: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v15618;

    // 0x1406d1931: mov qword ptr [rbp - 0x418], rdx
    *(uint8_t*)0x7fff001feabf = 0xff;
    *(uint8_t*)0x7fff001feabe = 0xff;
    *(uint8_t*)0x7fff001feabd = 0x80;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0xff;
    *(uint8_t*)0x7fff001feaba = 0xe0;
    *(uint8_t*)0x7fff001feab9 = 0x14;
    *(uint64_t*)0x7fff001feab8 = v15633;

    // 0x1406d1945: mov qword ptr [rbp - 0x410], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x7f;
    *(uint8_t*)0x7fff001feac4 = 0xff;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x1f;
    *(uint8_t*)0x7fff001feac1 = 0xe8;
    *(uint64_t*)0x7fff001feac0 = v15656;

    // 0x1406d1959: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15098;

    // 0x1406d1989: cmp rsi, r14
    *(bytes<0>*)<sym> = v15738;

    // 0x1406d1991: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v15747;

    // 0x1406d19a6: mov qword ptr [rbp - 0x8e8], rdi
    *(uint8_t*)0x7fff001fe5ef = 0x0;
    *(uint8_t*)0x7fff001fe5ee = 0x0;
    *(uint8_t*)0x7fff001fe5ed = 0x0;
    *(uint8_t*)0x7fff001fe5ec = 0x0;
    *(uint8_t*)0x7fff001fe5eb = 0x0;
    *(uint8_t*)0x7fff001fe5ea = 0x0;
    *(uint8_t*)0x7fff001fe5e9 = 0x0;
    *(uint64_t*)0x7fff001fe5e8 = v15808;

    // 0x1406d19b1: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fecdf = 0x1a;
    *(uint8_t*)0x7fff001fecde = 0x46;
    *(uint8_t*)0x7fff001fecdd = 0x8c;
    *(uint8_t*)0x7fff001fecdc = 0x6b;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15821;

    // 0x1406d1a34: mov dword ptr [rbp - 0x648], ecx
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint8_t*)0x7fff001fe888 = 0x0;
    *(uint32_t*)0x7fff001fe888 = 0x0;

    // 0x1406d1a4a: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fede7 = 0x1a;
    *(uint8_t*)0x7fff001fede6 = 0x46;
    *(uint8_t*)0x7fff001fede5 = 0x8c;
    *(uint8_t*)0x7fff001fede4 = 0x6b;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15896;

    // 0x1406d1a76: mov qword ptr [rbp - 0x8e0], r11
    *(uint8_t*)0x7fff001fe5f7 = 0x95;
    *(uint8_t*)0x7fff001fe5f6 = 0xf9;
    *(uint8_t*)0x7fff001fe5f5 = 0x6f;
    *(uint8_t*)0x7fff001fe5f4 = 0x2b;
    *(uint8_t*)0x7fff001fe5f3 = 0xd6;
    *(uint8_t*)0x7fff001fe5f2 = 0xdf;
    *(uint8_t*)0x7fff001fe5f1 = 0xca;
    *(uint64_t*)0x7fff001fe5f0 = v15934;

    // 0x1406d1a92: mov qword ptr [rbp - 0x948], rcx
    *(uint8_t*)0x7fff001fe58f = 0x0;
    *(uint8_t*)0x7fff001fe58e = 0x0;
    *(uint8_t*)0x7fff001fe58d = 0x0;
    *(uint8_t*)0x7fff001fe58c = 0x0;
    *(uint8_t*)0x7fff001fe58b = 0x0;
    *(uint8_t*)0x7fff001fe58a = 0x0;
    *(uint8_t*)0x7fff001fe589 = 0x0;
    *(uint64_t*)0x7fff001fe588 = v16083;

    // 0x1406d1ae3: mov dword ptr [rbp - 0x644], ebx
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint32_t*)0x7fff001fe88c = 0x0;

    // 0x1406d1aef: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v16187;

    // 0x1406d1b2c: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001fec2f = 0x44;
    *(uint8_t*)0x7fff001fec2e = 0xd;
    *(uint8_t*)0x7fff001fec2d = 0x34;
    *(uint8_t*)0x7fff001fec2c = 0xf2;
    *(uint8_t*)0x7fff001fec2b = 0x7;
    *(uint8_t*)0x7fff001fec2a = 0x7;
    *(uint8_t*)0x7fff001fec29 = 0x1d;
    *(uint64_t*)0x7fff001fec28 = v16238;

    // 0x1406d1b40: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001fec27 = 0x42;
    *(uint8_t*)0x7fff001fec26 = 0xb2;
    *(uint8_t*)0x7fff001fec25 = 0xaf;
    *(uint8_t*)0x7fff001fec24 = 0xbe;
    *(uint8_t*)0x7fff001fec23 = 0x52;
    *(uint8_t*)0x7fff001fec22 = 0x56;
    *(uint8_t*)0x7fff001fec21 = 0x77;
    *(uint64_t*)0x7fff001fec20 = v16258;

    // 0x1406d1b83: cmp rax, r14
    *(bytes<0>*)<sym> = v16327;

    // 0x1406d1b97: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xe8;
    *(uint64_t*)0x7fff001feea8 = v16371;

    // 0x1406d1b9e: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fee18 = v16390;

    // 0x1406d1ba8: mov qword ptr [rbp - 0x2c0], rdx
    *(uint64_t*)0x7fff001fec10 = v16409;

    // 0x1406d1bb9: setne byte ptr [rbp - 0x400]
    *(uint8_t*)0x7fff001fead0 = 0x1;

    // 0x1406d1bda: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1406d1bf6: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1bfc: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c0c: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v16553;

    // 0x1406d1c2e: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c3f: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c48: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1c74: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fed58 = v16742;

    // 0x1406d1c8e: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v16773;

    // 0x1406d1cad: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v16825;

    // 0x1406d1cba: mov qword ptr [rbp - 0x930], rax
    *(uint8_t*)0x7fff001fe5a7 = 0x0;
    *(uint8_t*)0x7fff001fe5a6 = 0x0;
    *(uint8_t*)0x7fff001fe5a5 = 0x0;
    *(uint8_t*)0x7fff001fe5a4 = 0x0;
    *(uint8_t*)0x7fff001fe5a3 = 0x0;
    *(uint8_t*)0x7fff001fe5a2 = 0x0;
    *(uint8_t*)0x7fff001fe5a1 = 0x0;
    *(uint64_t*)0x7fff001fe5a0 = v16849;

    // 0x1406d1cca: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fed68 = v16871;

    // 0x1406d1cdf: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fed20 = v16900;

    // 0x1406d1cf2: mov byte ptr [rbp - 0x85], al
    *(uint8_t*)0x7fff001fee4b = 0x0;

    // 0x1406d1cf8: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1cfe: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d10: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16985;

    // 0x1406d1d32: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fed60 = v17032;

    // 0x1406d1d47: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fed70 = v17061;

    // 0x1406d1d55: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d67: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d6f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1d8a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17193;

    // 0x1406d1dac: mov qword ptr [rbp - 0x8d0], rax
    *(uint8_t*)0x7fff001fe607 = 0x0;
    *(uint8_t*)0x7fff001fe606 = 0x0;
    *(uint8_t*)0x7fff001fe605 = 0x0;
    *(uint8_t*)0x7fff001fe604 = 0x0;
    *(uint8_t*)0x7fff001fe603 = 0x0;
    *(uint8_t*)0x7fff001fe602 = 0x0;
    *(uint8_t*)0x7fff001fe601 = 0x0;
    *(uint64_t*)0x7fff001fe600 = v17241;

    // 0x1406d1dda: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17315;

    // 0x1406d1dee: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17337;

    // 0x1406d1dfe: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v17368;

    // 0x1406d1e10: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001feec0 = v17388;

    // 0x1406d1e24: mov byte ptr [rbp - 0x7e], al
    *(uint8_t*)0x7fff001fee52 = 0x0;

    // 0x1406d1e27: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1e2c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1e44: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v17473;

    // 0x1406d1e68: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint32_t*)0x7fff001fee90 = 0x0;

    // 0x1406d1e73: mov dword ptr [rbp - 0x388], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x1406d1e7f: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint32_t*)0x7fff001fee98 = 0x0;

    // 0x1406d1e88: mov dword ptr [rbp - 0x390], eax
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x1406d1e8e: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1e9e: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1ea4: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1ebb: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v17674;

    // 0x1406d1ed6: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1406d1eee: mov qword ptr [rbp - 0x8c8], rax
    *(uint8_t*)0x7fff001fe60f = 0x0;
    *(uint8_t*)0x7fff001fe60e = 0x0;
    *(uint8_t*)0x7fff001fe60d = 0x0;
    *(uint8_t*)0x7fff001fe60c = 0x0;
    *(uint8_t*)0x7fff001fe60b = 0x0;
    *(uint8_t*)0x7fff001fe60a = 0x0;
    *(uint8_t*)0x7fff001fe609 = 0x0;
    *(uint64_t*)0x7fff001fe608 = v17747;

    // 0x1406d1f01: mov dword ptr [rbp - 0x270], edx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1406d1f20: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17824;

    // 0x1406d1f34: mov byte ptr [rbp - 0x2b8], al
    *(uint8_t*)0x7fff001fec18 = 0x0;

    // 0x1406d1f3a: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1f44: mov byte ptr [rbp - 0x7f], al
    *(uint8_t*)0x7fff001fee51 = 0x0;

    // 0x1406d1f47: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1f59: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17855;

    // 0x1406d1f65: mov qword ptr [rbp - 0x460], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v17933;

    // 0x1406d1f88: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1406d1f94: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1406d1f9a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1fae: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1fb6: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d1fd2: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v18111;

    // 0x1406d1fee: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18151;

    // 0x1406d1ffc: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v18171;

    // 0x1406d200d: mov qword ptr [rbp - 0x8c0], rax
    *(uint8_t*)0x7fff001fe617 = 0x0;
    *(uint8_t*)0x7fff001fe616 = 0x0;
    *(uint8_t*)0x7fff001fe615 = 0x0;
    *(uint8_t*)0x7fff001fe614 = 0x0;
    *(uint8_t*)0x7fff001fe613 = 0x0;
    *(uint8_t*)0x7fff001fe612 = 0x0;
    *(uint8_t*)0x7fff001fe611 = 0x0;
    *(uint64_t*)0x7fff001fe610 = v18199;

    // 0x1406d202a: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18245;

    // 0x1406d203b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2048: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2057: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v18274;

    // 0x1406d2064: mov qword ptr [rbp - 0x480], r10
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v18337;

    // 0x1406d208c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18382;

    // 0x1406d209a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18404;

    // 0x1406d20a1: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d20b5: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d20bd: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d20d9: mov qword ptr [rbp - 0x478], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v18521;

    // 0x1406d20fb: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v18559;

    // 0x1406d213a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18643;

    // 0x1406d2148: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fedf0 = v18663;

    // 0x1406d2156: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fed08 = v18683;

    // 0x1406d215d: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v18579;

    // 0x1406d2169: mov byte ptr [rbp - 0x340], cl
    *(uint8_t*)0x7fff001feb90 = 0x0;

    // 0x1406d2185: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fedd8 = v18753;

    // 0x1406d2193: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fedb8 = v18773;

    // 0x1406d219f: mov byte ptr [rbp - 0x430], cl
    *(uint8_t*)0x7fff001feaa0 = 0x0;

    // 0x1406d21a5: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d21ad: mov qword ptr [rbp - 0x5f0], rdx
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v18813;

    // 0x1406d21b4: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d21c7: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18744;

    // 0x1406d21d5: mov qword ptr [rbp - 0x5e8], r14
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v18874;

    // 0x1406d2203: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v18928;

    // 0x1406d2211: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v18948;

    // 0x1406d2222: mov qword ptr [rbp - 0x258], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v18970;

    // 0x1406d2229: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d223d: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2247: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d225b: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1406d226e: mov qword ptr [rbp - 0x5d8], rcx
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v19096;

    // 0x1406d2290: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v19134;

    // 0x1406d22a5: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v19154;

    // 0x1406d22b5: mov qword ptr [rbp - 0x5e0], rax
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v19184;

    // 0x1406d22db: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v17335;

    // 0x1406d22e6: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v19254;

    // 0x1406d22f7: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2303: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2313: mov qword ptr [rbp - 0x320], r14
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v19283;

    // 0x1406d2324: mov qword ptr [rbp - 0x468], r14
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v19350;

    // 0x1406d234d: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v19395;

    // 0x1406d235b: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v19417;

    // 0x1406d236d: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2374: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2380: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d239c: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v19534;

    // 0x1406d23da: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v19613;

    // 0x1406d23e5: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v19630;

    // 0x1406d2415: mov byte ptr [rbp - 0x84], al
    *(uint8_t*)0x7fff001fee4c = 0x0;

    // 0x1406d241b: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2422: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d243b: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v19757;

    // 0x1406d244c: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v19779;

    // 0x1406d2471: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d247f: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2485: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d249b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19913;

    // 0x1406d24a9: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v19928;

    // 0x1406d2527: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d252d: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1406d256e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2574: mov dword ptr [rbp - 0x2dc], ecx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x1406d25b2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d25b8: mov qword ptr [rbp - 0x610], rcx
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v20254;

    // 0x1406d25c6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20269;

    // 0x1406d25e6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v20311;

    // 0x1406d25f9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20340;

    // 0x1406d2608: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16446;

    // 0x1406d2613: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v20384;

    // 0x1406d2633: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v20426;

    // 0x1406d263a: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fee70 = v20329;

    // 0x1406d2642: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d264d: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d265f: mov qword ptr [rbp - 0x360], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v20510;

    // 0x1406d267e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20557;

    // 0x1406d2693: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v20586;

    // 0x1406d269e: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d26b0: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d26b5: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d26ca: mov byte ptr [rbp - 0x378], dl
    *(uint8_t*)0x7fff001feb58 = 0x0;

    // 0x1406d26fb: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v20753;

    // 0x1406d2709: mov qword ptr [rbp - 0x920], rax
    *(uint8_t*)0x7fff001fe5b7 = 0x0;
    *(uint8_t*)0x7fff001fe5b6 = 0x0;
    *(uint8_t*)0x7fff001fe5b5 = 0x0;
    *(uint8_t*)0x7fff001fe5b4 = 0x0;
    *(uint8_t*)0x7fff001fe5b3 = 0x0;
    *(uint8_t*)0x7fff001fe5b2 = 0x0;
    *(uint8_t*)0x7fff001fe5b1 = 0x0;
    *(uint64_t*)0x7fff001fe5b0 = v20777;

    // 0x1406d2724: mov byte ptr [rbp - 0x86], al
    *(uint8_t*)0x7fff001fee4a = 0x0;

    // 0x1406d272a: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d272f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d274f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20870;

    // 0x1406d276f: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2775: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d277f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d279e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21005;

    // 0x1406d27d1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21069;

    // 0x1406d27fc: mov byte ptr [rbp - 0x82], dl
    *(uint8_t*)0x7fff001fee4e = 0x0;

    // 0x1406d2802: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2808: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d281b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21198;

    // 0x1406d283a: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v20424;

    // 0x1406d2853: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2858: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2862: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d287a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21377;

    // 0x1406d2899: mov dword ptr [rbp - 0x310], esi
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1406d28a3: mov dword ptr [rbp - 0x308], edx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x1406d28c1: mov qword ptr [rbp - 0x8b8], rdx
    *(uint8_t*)0x7fff001fe61f = 0x0;
    *(uint8_t*)0x7fff001fe61e = 0x0;
    *(uint8_t*)0x7fff001fe61d = 0x0;
    *(uint8_t*)0x7fff001fe61c = 0x0;
    *(uint8_t*)0x7fff001fe61b = 0x0;
    *(uint8_t*)0x7fff001fe61a = 0x0;
    *(uint8_t*)0x7fff001fe619 = 0x0;
    *(uint64_t*)0x7fff001fe618 = v21440;

    // 0x1406d28eb: mov qword ptr [rbp - 0x300], rdi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v21526;

    // 0x1406d28fc: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21557;

    // 0x1406d2903: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d290d: mov byte ptr [rbp - 0x7a], bl
    *(uint8_t*)0x7fff001fee56 = 0x0;

    // 0x1406d2910: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2925: mov qword ptr [rbp - 0x428], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v21621;

    // 0x1406d294b: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v21676;

    // 0x1406d2959: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21696;

    // 0x1406d2960: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2965: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2970: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2989: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v21796;

    // 0x1406d29bf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v21877;

    // 0x1406d29c7: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v21894;

    // 0x1406d29e2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d29ec: mov byte ptr [rbp - 0x79], bl
    *(uint8_t*)0x7fff001fee57 = 0x0;

    // 0x1406d29ef: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a00: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21999;

    // 0x1406d2a11: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v22021;

    // 0x1406d2a36: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a47: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a4f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2a66: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v22178;

    // 0x1406d2a7d: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v22205;

    // 0x1406d2a97: mov qword ptr [rbp - 0x5d0], rdx
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v22203;

    // 0x1406d2ab6: mov byte ptr [rbp - 0x238], al
    *(uint8_t*)0x7fff001fec98 = 0x0;

    // 0x1406d2acf: mov byte ptr [rbp - 0x240], cl
    *(uint8_t*)0x7fff001fec90 = 0x0;

    // 0x1406d2ada: mov byte ptr [rbp - 0x7c], cl
    *(uint8_t*)0x7fff001fee54 = 0x0;

    // 0x1406d2add: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2ae3: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2afd: mov qword ptr [rbp - 0x350], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v22374;

    // 0x1406d2b1b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2b2f: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2b37: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2b4f: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v22516;

    // 0x1406d2b81: mov qword ptr [rbp - 0x5c8], rdx
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v22541;

    // 0x1406d2ba4: mov byte ptr [rbp - 0x248], cl
    *(uint8_t*)0x7fff001fec88 = 0x0;

    // 0x1406d2bb9: mov byte ptr [rbp - 0x250], al
    *(uint8_t*)0x7fff001fec80 = 0x0;

    // 0x1406d2bbf: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2bc7: mov byte ptr [rbp - 0x81], dl
    *(uint8_t*)0x7fff001fee4f = 0x0;

    // 0x1406d2bcd: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2bea: mov qword ptr [rbp - 0x470], r8
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v22705;

    // 0x1406d2c08: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2c1a: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2c21: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2c3b: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v22847;

    // 0x1406d2c76: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22912;

    // 0x1406d2c81: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v22929;

    // 0x1406d2c98: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2ca0: mov byte ptr [rbp - 0x83], cl
    *(uint8_t*)0x7fff001fee4d = 0x0;

    // 0x1406d2ca6: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2cc9: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23025;

    // 0x1406d2cda: mov qword ptr [rbp - 0x2e8], r10
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v23047;

    // 0x1406d2cf1: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2d04: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2d0e: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2d2b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23190;

    // 0x1406d2d39: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v23205;

    // 0x1406d2e2a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2e30: mov byte ptr [rbp - 0x74], bl
    *(uint8_t*)0x7fff001fee5c = 0x0;

    // 0x1406d2e36: mov qword ptr [rbp - 0x8d8], rdx
    *(uint8_t*)0x7fff001fe5ff = 0x0;
    *(uint8_t*)0x7fff001fe5fe = 0x0;
    *(uint8_t*)0x7fff001fe5fd = 0x0;
    *(uint8_t*)0x7fff001fe5fc = 0x0;
    *(uint8_t*)0x7fff001fe5fb = 0x0;
    *(uint8_t*)0x7fff001fe5fa = 0x0;
    *(uint8_t*)0x7fff001fe5f9 = 0x0;
    *(uint64_t*)0x7fff001fe5f8 = v23496;

    // 0x1406d2e3d: or qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001fec17 = 0xb7;
    *(uint8_t*)0x7fff001fec16 = 0xff;
    *(uint8_t*)0x7fff001fec15 = 0x9b;
    *(uint8_t*)0x7fff001fec14 = 0xfd;
    *(uint8_t*)0x7fff001fec13 = 0xbb;
    *(uint8_t*)0x7fff001fec12 = 0xe7;
    *(uint8_t*)0x7fff001fec11 = 0xf7;
    *(uint64_t*)0x7fff001fec10 = v16409;

    // 0x1406d2e60: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v23562;

    // 0x1406d2e6c: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xe8;
    *(uint64_t*)0x7fff001feaf8 = v23575;

    // 0x1406d2e73: add qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xfd;
    *(uint64_t*)0x7fff001fee18 = 0xfffffffffffffd50;

    // 0x1406d2e84: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v23611;

    // 0x1406d2e8a: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2e94: cmp byte ptr [rbp - 0x198], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2eb5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v23690;

    // 0x1406d2eca: cmp byte ptr [rbp - 0x108], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2ed3: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406d2ee1: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;
```
