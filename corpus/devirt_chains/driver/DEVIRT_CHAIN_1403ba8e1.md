# Devirtualized pseudocode — chain driver_1403ba8e1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba8e1` |
| seed | `0x6a26eaed1a3c0ea5` |
| insns_emulated | `3385` |
| expected_insns | `976` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001656` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 920 |
| raw mem_writes | 5908 |
| stmts after lifting | 2216 |
| constant-only writes before fold | 1056 |
| constant-only writes after fold  | 1056 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 556 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.85 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001658
```

## CSE common sub-expressions

```
    t1 = (v3055 >> 0x2a)
    t2 = (v3100 & v3098)
    t3 = (v3857 ^ v3855)
    t4 = (v3859 * v3855)
    t5 = (v3870 >> 0x3c)
    t6 = (v3879 >> 0x20)
    t7 = (v3881 >> (zext<64>(extract<7:0>(v3872)) & 0x3f))
    t8 = (v3888 ^ v3866)
    t9 = (v3914 * v3855)
   t10 = (v3927 ^ v3925)
   t11 = (v3929 * v3925)
   t12 = (v3940 >> 0x3c)
   t13 = (v3949 >> 0x20)
   t14 = (v3951 >> (zext<64>(extract<7:0>(v3942)) & 0x3f))
   t15 = (v3958 ^ v3936)
   t16 = (v3965 * v3925)
   t17 = (v3972 ^ v3921)
   t18 = (v3983 + v3976)
   t19 = (v3995 ^ v3993)
   t20 = (v3997 * v3993)
   t21 = (v4008 >> 0x3c)
   t22 = (v4017 >> 0x20)
   t23 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t24 = (v4026 ^ v4004)
   t25 = (v4033 * v3993)
   t26 = (v4040 ^ v3921)
   t27 = (v4053 ^ v4051)
   t28 = (v4055 * v4051)
   t29 = (v4066 >> 0x3c)
   t30 = (v4075 >> 0x20)
   t31 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t32 = (v4091 ^ v4044)
   t33 = (v4084 ^ v4062)
   t34 = (v4100 * v4051)
   t35 = (v4107 ^ v3921)
   t36 = (v4118 ^ v4111)
   t37 = (v4120 | v4093)
   t38 = concat(0x0, ((v4139 == 1) ? 0x1 : 0x0))
   t39 = (v2975 ^ v4143)
   t40 = (v4145 * v4143)
   t41 = (v4156 >> 0x3c)
   t42 = (v4165 >> 0x20)
   t43 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t44 = (v4174 ^ v4152)
   t45 = (v4181 * v4143)
   t46 = (v4188 ^ v3921)
   t47 = concat(0x0, ((v4207 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4213)
   t49 = (v4221 * v3985)
   t50 = (v4429 - v4269)
   t51 = (v4431 + 0x17e09)
   t52 = (v4471 + v4269)
   t53 = (v4667 - v4659)
   t54 = (v4677 + v4669)
   t55 = (v4730 ^ v4728)
   t56 = (v4732 * v4728)
   t57 = (v4743 >> 0x3c)
   t58 = (v4752 >> 0x20)
   t59 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t60 = (v4770 ^ v4768)
   t61 = (v4772 * v4768)
   t62 = (v4783 >> 0x3c)
   t63 = (v4792 >> 0x20)
   t64 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t65 = (v4761 ^ v4739)
   t66 = (v4808 * v4728)
   t67 = (v4801 ^ v4779)
   t68 = (v4819 * v4768)
   t69 = (v4815 ^ v4826)
   t70 = (v4837 ^ v4830)
   t71 = (v4848 ^ v4846)
   t72 = (v4850 * v4846)
   t73 = (v4861 >> 0x3c)
   t74 = (v4870 >> 0x20)
   t75 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
   t76 = (v4879 ^ v4857)
   t77 = (v4886 * v4846)
   t78 = (v4893 ^ v4826)
   t79 = (v4904 ^ v4897)
   t80 = (v4922 - v4716)
   t81 = (v4906 | v4839)
   t82 = concat(extract<63:8>(v4839), ((v4956 == 1) ? 0x1 : 0x0))
   t83 = (v4962 ^ v4960)
   t84 = (v4964 * v4960)
   t85 = (v4975 >> 0x3c)
   t86 = (v4984 >> 0x20)
   t87 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t88 = (v4993 ^ v4971)
   t89 = (v5000 * v4960)
   t90 = concat(extract<63:8>(v4839), (((v4956 == 1) ? 0x1 : 0x0) & 0x1))
   t91 = (v5007 ^ v4826)
   t92 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5040)
   t94 = zext<?>(v5043)
   t95 = (v4726 ^ v5062)
   t96 = (v5064 * v5062)
   t97 = (v5075 >> 0x3c)
   t98 = (v5084 >> 0x20)
   t99 = (v5086 >> (zext<64>(extract<7:0>(v5077)) & 0x3f))
  t100 = (v5093 ^ v5071)
  t101 = (v5100 * v5062)
  t102 = (v5107 ^ v4826)
  t103 = (v5129 - v4716)
  t104 = (v5144 - v4949)
  t105 = (v5173 + v5152)
  t106 = (v5189 ^ v5187)
  t107 = (v5193 * v5187)
  t108 = (v5204 >> 0x3c)
  t109 = (v5213 >> 0x20)
  t110 = (v5215 >> (zext<64>(extract<7:0>(v5206)) & 0x3f))
  t111 = (v5231 ^ v5229)
  t112 = (v5233 * v5229)
  t113 = (v5244 >> 0x3c)
  t114 = (v5253 >> 0x20)
  t115 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
  t116 = (v5222 ^ v5200)
  t117 = (v5269 * v5187)
  t118 = (v5262 ^ v5240)
  t119 = (v5280 * v5229)
  t120 = (v5276 ^ v5287)
  t121 = (v5298 ^ v5291)
  t122 = (v5311 ^ v5307)
  t123 = (v5313 * v5307)
  t124 = (v5324 >> 0x3c)
  t125 = (v5333 >> 0x20)
  t126 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
  t127 = (v5342 ^ v5320)
  t128 = (v5349 * v5307)
  t129 = (v5356 ^ v5287)
  t130 = (v5367 ^ v5360)
  t131 = (v5175 * v5044)
  t132 = (v5160 + v5376)
  t133 = (v5393 + v5131)
  t134 = (v5403 - v5395)
  t135 = (v5369 | v5300)
  t136 = concat(extract<63:8>(v5360), ((v5435 == 1) ? 0x1 : 0x0))
  t137 = (v5441 ^ v5439)
  t138 = (v5456 * v5439)
  t139 = (v5467 >> 0x3c)
  t140 = (v5476 >> 0x20)
  t141 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t142 = concat(extract<63:8>(v5360), (((v5435 == 1) ? 0x1 : 0x0) & 0x1))
  t143 = (v5485 ^ v5463)
  t144 = (v5620 * v5439)
  t145 = (v5627 ^ v5287)
  t146 = concat(0x0, ((v5653 == 1) ? 0x1 : 0x0))
  t147 = (v5756 ^ v5754)
  t148 = (v5758 * v5754)
  t149 = (v5769 >> 0x3c)
  t150 = (v5778 >> 0x20)
  t151 = (v5780 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
  t152 = zext<?>(v5795)
  t153 = zext<?>(v5798)
  t154 = (v5787 ^ v5765)
  t155 = (v5806 * v5754)
  t156 = (v5813 ^ v5287)
  t157 = (v5835 - v4716)
  t158 = (v5837 - v4949)
  t159 = (v5845 - v5376)
  t160 = (v5853 - v5426)
  t161 = (v5869 + v5861)
  t162 = (v5395 + v5492)
  t163 = (v5879 + v5426)
  t164 = (v5871 * v5799)
  t165 = (v5887 + v5895)
  t166 = (v5920 - v5922)
  t167 = (v5932 | v5934)
  t168 = (v5936 * v5924)
  t169 = (v5943 + v5922)
  t170 = (v5976 | v4932)
  t171 = (v5978 | v5934)
  t172 = (v6012 | v5799)
  t173 = (v6014 | v5996)
  t174 = (v5968 * v6034)
  t175 = (v6081 * v6034)
  t176 = (v6103 * v6034)
  t177 = (v6164 * v5996)
  t178 = (v6154 + v6172)
  t179 = -(v6172)
  t180 = (v6196 * v6021)
  t181 = (v6204 + v6188)
  t182 = zext<?>(v6256)
  t183 = zext<?>(v6265)
  t184 = zext<?>(v6268)
  t185 = zext<?>(v6279)
  t186 = zext<?>(v6287)
  t187 = (v6304 >> 0x16)
  t188 = concat(0x0, ((v6325 == 0) ? 0x1 : 0x0))
  t189 = concat(0x0, (((~(v6338) & ~(v6342)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v6346)
  t191 = zext<?>(v6357)
  t192 = zext<?>(v6366)
  t193 = zext<?>(v6375)
  t194 = zext<?>(v6383)
  t195 = zext<?>(v6392)
  t196 = (v6384 << 0x16)
  t197 = (v6288 | v6400)
  t198 = (v6075 >> 0x2c)
  t199 = zext<?>(v6430)
  t200 = concat(0x0, ((v6451 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6455)
  t202 = concat(0x0, (((~(v6472) & ~(v6476)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6480)
  t204 = concat(0x0, ((v6507 == 0) ? 0x1 : 0x0))
  t205 = concat(0x0, ((v6507 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6513)
  t207 = zext<?>(v6521)
  t208 = zext<?>(v6529)
  t209 = zext<?>(v6538)
  t210 = zext<?>(v6547)
  t211 = (v6556 & v6407)
  t212 = (v6548 << 0x2c)
  t213 = (v6558 | v6565)
  t214 = (v6581 ^ v6579)
  t215 = (v6583 * v6579)
  t216 = (v6594 >> 0x3c)
  t217 = (v6603 >> 0x20)
  t218 = (v6605 >> (zext<64>(extract<7:0>(v6596)) & 0x3f))
  t219 = (v6612 ^ v6590)
  t220 = (v6619 * v6579)
  t221 = (v6632 ^ v6630)
  t222 = (v6634 * v6630)
  t223 = (v6645 >> 0x3c)
  t224 = (v6654 >> 0x20)
  t225 = (v6656 >> (zext<64>(extract<7:0>(v6647)) & 0x3f))
  t226 = (v6663 ^ v6641)
  t227 = (v6670 * v6630)
  t228 = (v6626 ^ v6677)
  t229 = (v6688 ^ v6681)
  t230 = (v6699 ^ v6697)
  t231 = (v6701 * v6697)
  t232 = (v6712 >> 0x3c)
  t233 = (v6721 >> 0x20)
  t234 = (v6723 >> (zext<64>(extract<7:0>(v6714)) & 0x3f))
  t235 = (v6730 ^ v6708)
  t236 = (v6737 * v6697)
  t237 = (v6744 ^ v6677)
  t238 = (v6755 ^ v6748)
  t239 = (v6572 ^ v6764)
  t240 = (v6766 * v6764)
  t241 = (v6777 >> 0x3c)
  t242 = (v6786 >> 0x20)
  t243 = (v6788 >> (zext<64>(extract<7:0>(v6779)) & 0x3f))
  t244 = (v6757 | v6690)
  t245 = (v6795 ^ v6773)
  t246 = (v6809 * v6764)
  t247 = (v6816 ^ v6677)
  t248 = (v6827 ^ v6820)
  t249 = (v6829 | v6802)
  t250 = (0xfffffffffffe81f7 + (v6856 + v6858))
  t251 = concat(0x0, ((v6848 == 1) ? 0x1 : 0x0))
  t252 = (v6969 * v6976)
  t253 = -(v6992)
  t254 = (v7012 + v7020)
  t255 = (v7024 + v7012)
  t256 = (v7004 * v7036)
  t257 = (v6996 + v7038)
  t258 = (v7022 - v7038)
  t259 = (v7028 - v7038)
  t260 = (v7042 + v7068)
  t261 = (v7058 - v7068)
  t262 = (v7080 * v7088)
  t263 = (v7090 + v7072)
  t264 = (v7117 * v7125)
  t265 = (v7154 * v7125)
  t266 = (v7189 * v7125)
  t267 = (v7224 * v7125)
  t268 = (v7291 + v5817)
  t269 = (v7356 * v7036)
  t270 = (v7372 + v7388)
  t271 = (v7380 - v7388)
  t272 = (v7408 + v7400)
  t273 = (v7410 * v7088)
  t274 = (v7418 + v7392)
  t275 = (v7472 + v5111)
  t276 = (v7494 - v7490)
  t277 = (v7510 + v7502)
  t278 = (v7512 * v5044)
  t279 = (v7534 + v7520)
  t280 = (v7464 + v4269)
  t281 = (v7590 * v7036)
  t282 = (v7584 - v7598)
  t283 = (v7610 + v7602)
  t284 = (v7602 - v7620)
  t285 = (v7630 + v7624)
  t286 = (v7638 * v7088)
  t287 = (v7650 + v7598)
  t288 = (v7658 + v7620)
  t289 = (v7666 + v7646)
  t290 = (v7682 + v7674)
  t291 = (v7684 + v6860)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2403)
  t356 = extract<55:48>(v2403)
  t357 = extract<47:40>(v2403)
  t358 = extract<39:32>(v2403)
  t359 = extract<31:24>(v2403)
  t360 = extract<23:16>(v2403)
  t361 = extract<15:8>(v2403)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = (v4192 - v4199)
  t377 = (extract<31:0>(v4211) & extract<31:0>(v4141))
  t378 = extract<63:56>(v4269)
  t379 = extract<55:48>(v4269)
  t380 = extract<47:40>(v4269)
  t381 = extract<39:32>(v4269)
  t382 = extract<31:24>(v4269)
  t383 = extract<23:16>(v4269)
  t384 = extract<15:8>(v4269)
  t385 = (v5018 - v5025)
  t386 = (((v4956 == 1) ? 0x1 : 0x0) & 0x1)
  t387 = zext<?>(v5039)
  t388 = (extract<31:0>(v5037) & v5040)
  t389 = extract<63:56>(v5044)
  t390 = extract<55:48>(v5044)
  t391 = extract<47:40>(v5044)
  t392 = extract<39:32>(v5044)
  t393 = extract<31:24>(v5043)
  t394 = extract<23:16>(v5043)
  t395 = extract<15:8>(v5043)
  t396 = extract<63:56>(v5111)
  t397 = extract<55:48>(v5111)
  t398 = extract<47:40>(v5111)
  t399 = extract<39:32>(v5111)
  t400 = extract<31:24>(v5111)
  t401 = extract<23:16>(v5111)
  t402 = extract<15:8>(v5111)
  t403 = extract<63:56>(v4716)
  t404 = extract<55:48>(v4716)
  t405 = extract<47:40>(v4716)
  t406 = extract<39:32>(v4716)
  t407 = extract<31:24>(v4716)
  t408 = extract<23:16>(v4716)
  t409 = extract<15:8>(v4716)
  t410 = extract<63:56>(v4949)
  t411 = extract<55:48>(v4949)
  t412 = extract<47:40>(v4949)
  t413 = extract<39:32>(v4949)
  t414 = extract<31:24>(v4949)
  t415 = extract<23:16>(v4949)
  t416 = extract<15:8>(v4949)
  t417 = extract<63:56>(v5309)
  t418 = extract<55:48>(v5309)
  t419 = extract<47:40>(v5309)
  t420 = extract<39:32>(v5309)
  t421 = extract<31:24>(v5309)
  t422 = extract<23:16>(v5309)
  t423 = extract<15:8>(v5309)
  t424 = extract<63:56>(v5505)
  t425 = extract<55:48>(v5505)
  t426 = extract<47:40>(v5505)
  t427 = extract<39:32>(v5505)
  t428 = extract<31:24>(v5505)
  t429 = extract<23:16>(v5505)
  t430 = extract<15:8>(v5505)
  t431 = extract<63:56>(v5518)
  t432 = extract<55:48>(v5518)
  t433 = extract<47:40>(v5518)
  t434 = extract<39:32>(v5518)
  t435 = extract<31:24>(v5518)
  t436 = extract<23:16>(v5518)
  t437 = extract<15:8>(v5518)
  t438 = extract<63:56>(v5531)
  t439 = extract<55:48>(v5531)
  t440 = extract<47:40>(v5531)
  t441 = extract<39:32>(v5531)
  t442 = extract<31:24>(v5531)
  t443 = extract<23:16>(v5531)
  t444 = extract<15:8>(v5531)
  t445 = extract<63:56>(v5557)
  t446 = extract<55:48>(v5557)
  t447 = extract<47:40>(v5557)
  t448 = extract<39:32>(v5557)
  t449 = extract<31:24>(v5557)
  t450 = extract<23:16>(v5557)
  t451 = extract<15:8>(v5557)
  t452 = extract<63:56>(v5570)
  t453 = extract<55:48>(v5570)
  t454 = extract<47:40>(v5570)
  t455 = extract<39:32>(v5570)
  t456 = extract<31:24>(v5570)
  t457 = extract<23:16>(v5570)
  t458 = extract<15:8>(v5570)
  t459 = extract<63:56>(v5583)
  t460 = extract<55:48>(v5583)
  t461 = extract<47:40>(v5583)
  t462 = extract<39:32>(v5583)
  t463 = extract<31:24>(v5583)
  t464 = extract<23:16>(v5583)
  t465 = extract<15:8>(v5583)
  t466 = (v5631 - v5638)
  t467 = (((v5435 == 1) ? 0x1 : 0x0) & 0x1)
  t468 = zext<?>(v5794)
  t469 = (extract<31:0>(v5752) & v5795)
  t470 = extract<63:56>(v5817)
  t471 = extract<55:48>(v5817)
  t472 = extract<47:40>(v5817)
  t473 = extract<39:32>(v5817)
  t474 = extract<31:24>(v5817)
  t475 = extract<23:16>(v5817)
  t476 = extract<15:8>(v5817)
  t477 = extract<63:56>(v5899)
  t478 = extract<55:48>(v5899)
  t479 = extract<47:40>(v5899)
  t480 = extract<39:32>(v5899)
  t481 = extract<31:24>(v5899)
  t482 = extract<23:16>(v5899)
  t483 = extract<15:8>(v5899)
  t484 = extract<63:56>(v5947)
  t485 = extract<55:48>(v5947)
  t486 = extract<47:40>(v5947)
  t487 = extract<39:32>(v5947)
  t488 = extract<31:24>(v5947)
  t489 = extract<23:16>(v5947)
  t490 = extract<15:8>(v5947)
  t491 = extract<63:56>(v5978)
  t492 = extract<55:48>(v5978)
  t493 = extract<47:40>(v5978)
  t494 = extract<39:32>(v5978)
  t495 = extract<31:24>(v5978)
  t496 = extract<23:16>(v5978)
  t497 = extract<15:8>(v5978)
  t498 = extract<63:56>(v5799)
  t499 = extract<55:48>(v5799)
  t500 = extract<47:40>(v5799)
  t501 = extract<39:32>(v5799)
  t502 = extract<31:24>(v5798)
  t503 = extract<23:16>(v5798)
  t504 = extract<15:8>(v5798)
  t505 = extract<63:56>(v6034)
  t506 = extract<55:48>(v6034)
  t507 = extract<47:40>(v6034)
  t508 = extract<39:32>(v6034)
  t509 = extract<31:24>(v6034)
  t510 = extract<23:16>(v6034)
  t511 = extract<15:8>(v6034)
  t512 = extract<63:56>(v6056)
  t513 = extract<55:48>(v6056)
  t514 = extract<47:40>(v6056)
  t515 = extract<39:32>(v6056)
  t516 = extract<31:24>(v6056)
  t517 = extract<23:16>(v6056)
  t518 = extract<15:8>(v6056)
  t519 = extract<63:56>(v6115)
  t520 = extract<55:48>(v6115)
  t521 = extract<47:40>(v6115)
  t522 = extract<39:32>(v6115)
  t523 = extract<31:24>(v6115)
  t524 = extract<23:16>(v6115)
  t525 = extract<15:8>(v6115)
  t526 = extract<63:56>(v6208)
  t527 = extract<55:48>(v6208)
  t528 = extract<47:40>(v6208)
  t529 = extract<39:32>(v6208)
  t530 = extract<31:24>(v6208)
  t531 = extract<23:16>(v6208)
  t532 = extract<15:8>(v6208)
  t533 = -(extract<31:0>(v6075))
  t534 = extract<31:0>(v6075)
  t535 = -(v6265)
  t536 = (v6268 & 0x3fffff)
  t537 = (v6256 & 0x3fffff)
  t538 = (v6279 - v6287)
  t539 = (extract<31:0>(v6306) + extract<31:0>(v6327))
  t540 = -(v6346)
  t541 = (v6366 & 0x3fffff)
  t542 = (v6357 + extract<31:0>(v6344))
  t543 = (0x3fffff & v6383)
  t544 = extract<31:0>(v6344)
  t545 = (v6430 & 0x3fffff)
  t546 = (extract<31:0>(v6453) & extract<31:0>(v6344))
  t547 = (v6375 - v6392)
  t548 = (extract<31:0>(v6478) | v6455)
  t549 = (extract<31:0>(v6511) & extract<31:0>(v6327))
  t550 = (v6513 | extract<31:0>(v6509))
  t551 = (v6521 + extract<31:0>(v6423))
  t552 = -(v6529)
  t553 = (v6538 + v6480)
  t554 = extract<63:56>(v6860)
  t555 = extract<55:48>(v6860)
  t556 = extract<47:40>(v6860)
  t557 = extract<39:32>(v6860)
  t558 = extract<31:24>(v6860)
  t559 = extract<23:16>(v6860)
  t560 = extract<15:8>(v6860)
  t561 = extract<63:56>(v6886)
  t562 = extract<55:48>(v6886)
  t563 = extract<47:40>(v6886)
  t564 = extract<39:32>(v6886)
  t565 = extract<31:24>(v6886)
  t566 = extract<23:16>(v6886)
  t567 = extract<15:8>(v6886)
  t568 = extract<63:56>(v6899)
  t569 = extract<55:48>(v6899)
  t570 = extract<47:40>(v6899)
  t571 = extract<39:32>(v6899)
  t572 = extract<31:24>(v6899)
  t573 = extract<23:16>(v6899)
  t574 = extract<15:8>(v6899)
  t575 = extract<63:56>(v6093)
  t576 = extract<55:48>(v6093)
  t577 = extract<47:40>(v6093)
  t578 = extract<39:32>(v6093)
  t579 = extract<31:24>(v6093)
  t580 = extract<23:16>(v6093)
  t581 = extract<15:8>(v6093)
  t582 = extract<63:56>(v6923)
  t583 = extract<55:48>(v6923)
  t584 = extract<47:40>(v6923)
  t585 = extract<39:32>(v6923)
  t586 = extract<31:24>(v6923)
  t587 = extract<23:16>(v6923)
  t588 = extract<15:8>(v6923)
  t589 = extract<63:56>(v6936)
  t590 = extract<55:48>(v6936)
  t591 = extract<47:40>(v6936)
  t592 = extract<39:32>(v6936)
  t593 = extract<31:24>(v6936)
  t594 = extract<23:16>(v6936)
  t595 = extract<15:8>(v6936)
  t596 = extract<63:56>(v7094)
  t597 = extract<55:48>(v7094)
  t598 = extract<47:40>(v7094)
  t599 = extract<39:32>(v7094)
  t600 = extract<31:24>(v7094)
  t601 = extract<23:16>(v7094)
  t602 = extract<15:8>(v7094)
  t603 = extract<63:56>(v7131)
  t604 = extract<55:48>(v7131)
  t605 = extract<47:40>(v7131)
  t606 = extract<39:32>(v7131)
  t607 = extract<31:24>(v7131)
  t608 = extract<23:16>(v7131)
  t609 = extract<15:8>(v7131)
  t610 = extract<63:56>(v7166)
  t611 = extract<55:48>(v7166)
  t612 = extract<47:40>(v7166)
  t613 = extract<39:32>(v7166)
  t614 = extract<31:24>(v7166)
  t615 = extract<23:16>(v7166)
  t616 = extract<15:8>(v7166)
  t617 = extract<63:56>(v7201)
  t618 = extract<55:48>(v7201)
  t619 = extract<47:40>(v7201)
  t620 = extract<39:32>(v7201)
  t621 = extract<31:24>(v7201)
  t622 = extract<23:16>(v7201)
  t623 = extract<15:8>(v7201)
  t624 = extract<63:56>(v7236)
  t625 = extract<55:48>(v7236)
  t626 = extract<47:40>(v7236)
  t627 = extract<39:32>(v7236)
  t628 = extract<31:24>(v7236)
  t629 = extract<23:16>(v7236)
  t630 = extract<15:8>(v7236)
  t631 = extract<63:56>(v7422)
  t632 = extract<55:48>(v7422)
  t633 = extract<47:40>(v7422)
  t634 = extract<39:32>(v7422)
  t635 = extract<31:24>(v7422)
  t636 = extract<23:16>(v7422)
  t637 = extract<15:8>(v7422)
  t638 = extract<63:56>(v7542)
  t639 = extract<55:48>(v7542)
  t640 = extract<47:40>(v7542)
  t641 = extract<39:32>(v7542)
  t642 = extract<31:24>(v7542)
  t643 = extract<23:16>(v7542)
  t644 = extract<15:8>(v7542)
  t645 = extract<63:56>(v7561)
  t646 = extract<55:48>(v7561)
  t647 = extract<47:40>(v7561)
  t648 = extract<39:32>(v7561)
  t649 = extract<31:24>(v7561)
  t650 = extract<23:16>(v7561)
  t651 = extract<15:8>(v7561)
  t652 = (vip_ctx_200 + extract<7:0>(v7760))
  t653 = ((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t654 = (((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t655 = ((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t656 = (((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t657 = ((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t658 = (((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t659 = ((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t660 = (((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t661 = ((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t662 = (((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t663 = ((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t664 = (((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t665 = ((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t666 = (((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t667 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t668 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t669 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t670 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t671 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t672 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t673 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t674 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t675 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t676 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t677 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t678 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t679 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t680 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t681 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t682 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t683 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t684 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t685 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t686 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t687 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t688 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t689 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t690 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t691 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t692 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
  t693 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760)) + extract<7:0>(v7760))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e1b36d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14074f1c6: mov rbp, rsp
    rbp = v2770;

    // 0x14074f1d0: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14074f1d8: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14074f1e0: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14074f1e8: mov r14, r12
    r14 = v2673;

    // 0x14074f206: mov r13, rax
    r13 = v2811;

    // 0x14074f227: mov rsi, rdx
    rsi = v2792;

    // 0x14074f22a: mov r8, rdx
    r8 = v2792;

    // 0x14074f23f: mov rdx, rsi
    rdx = v2859;

    // 0x14074f252: imul rax, r12
    rax = v2879;

    // 0x14074f296: mov rdi, qword ptr [r14 + 0x100]
    rdi = v2055;

    // 0x14074f2a4: imul r8, rbx
    r8 = v2967;

    // 0x14074f2a8: mov rcx, rbx
    rcx = v2908;

    // 0x14074f2bc: mov rdx, r9
    rdx = v2794;

    // 0x14074f2bf: mov rax, r9
    rax = v2794;

    // 0x14074f2ca: mov r9, rdi
    r9 = v2975;

    // 0x14074f2cd: shr r9, 0x2a
    r9 = t1;

    // 0x14074f2d5: mov r11, rdx
    r11 = v3040;

    // 0x14074f2df: add r9, rax
    r9 = v3051;

    // 0x14074f2f9: mov rax, rdi
    rax = v2975;

    // 0x14074f2fc: and rax, rdx
    rax = t2;

    // 0x14074f305: mov r11, r9
    r11 = v3081;

    // 0x14074f310: add r9, rax
    r9 = v3116;

    // 0x14074f31a: mov rbx, r9
    rbx = v3137;

    // 0x14074f320: add rbx, rbx
    rbx = v3157;

    // 0x14074f323: lea rax, [r9 + r14]
    rax = v3153;

    // 0x14074f327: mov rdx, rax
    rdx = v3172;

    // 0x14074f32a: sub rax, rbx
    rax = v3172;

    // 0x14074f331: mov r15, r9
    r15 = v3137;

    // 0x14074f33b: mov r11, r14
    r11 = v3153;

    // 0x14074f346: mov rbx, r9
    rbx = v3137;

    // 0x14074f381: mov rax, r15
    rax = v3312;

    // 0x14074f3a1: imul rdx, rcx
    rdx = v3342;

    // 0x14074f3b9: mov rax, rsi
    rax = v2859;

    // 0x14074f3cc: imul rdx, r12
    rdx = v3404;

    // 0x14074f3e7: mov rax, rsi
    rax = v2859;

    // 0x14074f3fa: imul rdx, r12
    rdx = v3464;

    // 0x14074f415: mov rax, rsi
    rax = v2859;

    // 0x14074f428: imul rdx, r12
    rdx = v3524;

    // 0x14074f443: mov rax, rsi
    rax = v2859;

    // 0x14074f456: imul rdx, r12
    rdx = v3584;

    // 0x14074f471: mov rax, rsi
    rax = v2859;

    // 0x14074f484: imul rdx, r12
    rdx = v3644;

    // 0x14074f49f: mov rax, rsi
    rax = v2859;

    // 0x14074f4b2: imul rdx, r12
    rdx = v3704;

    // 0x14074f4cd: mov rax, rsi
    rax = v2859;

    // 0x14074f4e0: imul rdx, r12
    rdx = v3764;

    // 0x14074f50f: imul rdx, r12
    rdx = v3833;

    // 0x14074f516: mov r14, rax
    r14 = v3845;

    // 0x14074f523: mov r9, rdi
    r9 = v2975;

    // 0x14074f526: xor r9, r8
    r9 = t3;

    // 0x14074f529: imul r9, r8
    r9 = t4;

    // 0x14074f52d: mov rcx, r9
    rcx = v3866;

    // 0x14074f530: shr rcx, 0x3c
    rcx = t5;

    // 0x14074f534: mov rax, r9
    rax = v3866;

    // 0x14074f537: shr rax, 0x20
    rax = t6;

    // 0x14074f53b: shr rax, cl
    rax = t7;

    // 0x14074f548: xor rax, r9
    rax = t8;

    // 0x14074f54b: imul rax, r8
    rax = t9;

    // 0x14074f559: mov r8, rdi
    r8 = v2975;

    // 0x14074f55c: xor r8, rdx
    r8 = t10;

    // 0x14074f55f: imul r8, rdx
    r8 = t11;

    // 0x14074f563: mov rcx, r8
    rcx = v3936;

    // 0x14074f566: shr rcx, 0x3c
    rcx = t12;

    // 0x14074f56a: mov r9, r8
    r9 = v3936;

    // 0x14074f56d: shr r9, 0x20
    r9 = t13;

    // 0x14074f571: shr r9, cl
    r9 = t14;

    // 0x14074f574: xor r9, r8
    r9 = t15;

    // 0x14074f577: imul r9, rdx
    r9 = t16;

    // 0x14074f57b: xor r9, rax
    r9 = t17;

    // 0x14074f588: add rdx, r9
    rdx = t18;

    // 0x14074f595: mov r14, rdi
    r14 = v2975;

    // 0x14074f598: xor r14, r9
    r14 = t19;

    // 0x14074f59b: imul r14, r9
    r14 = t20;

    // 0x14074f59f: mov rcx, r14
    rcx = v4004;

    // 0x14074f5a2: shr rcx, 0x3c
    rcx = t21;

    // 0x14074f5a6: mov r8, r14
    r8 = v4004;

    // 0x14074f5a9: shr r8, 0x20
    r8 = t22;

    // 0x14074f5ad: shr r8, cl
    r8 = t23;

    // 0x14074f5b0: xor r8, r14
    r8 = t24;

    // 0x14074f5b3: imul r8, r9
    r8 = t25;

    // 0x14074f5b7: xor r8, rax
    r8 = t26;

    // 0x14074f5c4: mov r14, rdi
    r14 = v2975;

    // 0x14074f5c7: xor r14, r9
    r14 = t27;

    // 0x14074f5ca: imul r14, r9
    r14 = t28;

    // 0x14074f5ce: mov rcx, r14
    rcx = v4062;

    // 0x14074f5d1: shr rcx, 0x3c
    rcx = t29;

    // 0x14074f5d5: mov r15, r14
    r15 = v4062;

    // 0x14074f5d8: shr r15, 0x20
    r15 = t30;

    // 0x14074f5dc: shr r15, cl
    r15 = t31;

    // 0x14074f5e9: xor rcx, r8
    rcx = t32;

    // 0x14074f5ec: xor r15, r14
    r15 = t33;

    // 0x14074f5ef: imul r15, r9
    r15 = t34;

    // 0x14074f5f3: xor r15, rax
    r15 = t35;

    // 0x14074f600: xor r9, r15
    r9 = t36;

    // 0x14074f606: or r9, rcx
    r9 = t37;

    // 0x14074f609: sete r8b
    r8 = t38;

    // 0x14074f617: xor rdi, r9
    rdi = t39;

    // 0x14074f61a: imul rdi, r9
    rdi = t40;

    // 0x14074f61e: mov rcx, rdi
    rcx = v4152;

    // 0x14074f621: shr rcx, 0x3c
    rcx = t41;

    // 0x14074f625: mov r14, rdi
    r14 = v4152;

    // 0x14074f628: shr r14, 0x20
    r14 = t42;

    // 0x14074f62c: shr r14, cl
    r14 = t43;

    // 0x14074f62f: xor r14, rdi
    r14 = t44;

    // 0x14074f632: imul r14, r9
    r14 = t45;

    // 0x14074f636: xor r14, rax
    r14 = t46;

    // 0x14074f64b: sete al
    rax = t47;

    // 0x14074f64e: and eax, r8d
    rax = t48;

    // 0x14074f651: mov r9, rax
    r9 = v4214;

    // 0x14074f65e: mov r14, qword ptr [rbp - 0x88]
    r14 = v3040;

    // 0x14074f665: mov r8, r14
    r8 = v4225;

    // 0x14074f668: xor r8, rdi
    r8 = v4223;

    // 0x14074f66f: mov rcx, r8
    rcx = v4236;

    // 0x14074f676: mov rax, r8
    rax = v4236;

    // 0x14074f680: imul r9, rdx
    r9 = t49;

    // 0x14074f684: mov r15, r9
    r15 = v4265;

    // 0x14074f698: mov rdi, r14
    rdi = v4225;

    // 0x14074f69b: xor rdi, rdx
    rdi = v4282;

    // 0x14074f6a2: mov rcx, rdi
    rcx = v4293;

    // 0x14074f6a9: mov r8, rdi
    r8 = v4293;

    // 0x14074f6d4: mov r8, r14
    r8 = v4225;

    // 0x14074f6d7: mov r11, r14
    r11 = v4225;

    // 0x14074f6da: xor r8, rdx
    r8 = v4349;

    // 0x14074f6e1: mov rcx, r8
    rcx = v4362;

    // 0x14074f6e8: mov r9, r8
    r9 = v4362;

    // 0x14074f70c: mov r14, r10
    r14 = v2796;

    // 0x14074f71c: sub rdx, r15
    rdx = t50;

    // 0x14074f726: add rdx, 0x17e09
    rdx = t51;

    // 0x14074f738: imul rdx, rsi
    rdx = v4450;

    // 0x14074f750: mov r8, r11
    r8 = v4353;

    // 0x14074f753: xor r8, rsi
    r8 = v4491;

    // 0x14074f75a: mov rcx, r8
    rcx = v4502;

    // 0x14074f761: mov r9, r8
    r9 = v4502;

    // 0x14074f768: shr r9, cl
    r9 = v4517;

    // 0x14074f788: mov r9, rsi
    r9 = v4566;

    // 0x14074f795: mov r8, r11
    r8 = v4353;

    // 0x14074f798: xor r8, rsi
    r8 = v4570;

    // 0x14074f79f: mov rcx, r8
    rcx = v4581;

    // 0x14074f7a6: mov r10, r8
    r10 = v4581;

    // 0x14074f7cf: add rdx, r15
    rdx = t52;

    // 0x14074f7d2: mov rcx, r10
    rcx = v4641;

    // 0x14074f7d5: sub rcx, rdx
    rcx = t53;

    // 0x14074f7e2: add r11, rcx
    r11 = t54;

    // 0x14074f7f6: mov rax, r14
    rax = v4420;

    // 0x14074f804: add r11, rdx
    r11 = v4659;

    // 0x14074f807: mov r13, qword ptr [rbp - 0x90]
    r13 = v2798;

    // 0x14074f80e: mov rsi, qword ptr [r13 + 0xe8]
    rsi = v2051;

    // 0x14074f81f: mov r14, rsi
    r14 = v4726;

    // 0x14074f822: xor r14, r9
    r14 = t55;

    // 0x14074f825: imul r14, r9
    r14 = t56;

    // 0x14074f829: mov rcx, r14
    rcx = v4739;

    // 0x14074f82c: shr rcx, 0x3c
    rcx = t57;

    // 0x14074f830: mov rdx, r14
    rdx = v4739;

    // 0x14074f833: shr rdx, 0x20
    rdx = t58;

    // 0x14074f837: shr rdx, cl
    rdx = t59;

    // 0x14074f844: mov r12, rsi
    r12 = v4726;

    // 0x14074f847: xor r12, r15
    r12 = t60;

    // 0x14074f84a: imul r12, r15
    r12 = t61;

    // 0x14074f84e: mov rcx, r12
    rcx = v4779;

    // 0x14074f851: shr rcx, 0x3c
    rcx = t62;

    // 0x14074f855: mov r8, r12
    r8 = v4779;

    // 0x14074f858: shr r8, 0x20
    r8 = t63;

    // 0x14074f85c: shr r8, cl
    r8 = t64;

    // 0x14074f85f: xor rdx, r14
    rdx = t65;

    // 0x14074f862: imul rdx, r9
    rdx = t66;

    // 0x14074f866: xor r8, r12
    r8 = t67;

    // 0x14074f869: imul r8, r15
    r8 = t68;

    // 0x14074f86d: xor rdx, r8
    rdx = t69;

    // 0x14074f87a: xor r9, rdx
    r9 = t70;

    // 0x14074f887: mov r14, rsi
    r14 = v4726;

    // 0x14074f88a: xor r14, rdx
    r14 = t71;

    // 0x14074f88d: imul r14, rdx
    r14 = t72;

    // 0x14074f891: mov rcx, r14
    rcx = v4857;

    // 0x14074f894: shr rcx, 0x3c
    rcx = t73;

    // 0x14074f898: mov r15, r14
    r15 = v4857;

    // 0x14074f89b: shr r15, 0x20
    r15 = t74;

    // 0x14074f89f: shr r15, cl
    r15 = t75;

    // 0x14074f8a2: xor r15, r14
    r15 = t76;

    // 0x14074f8a5: imul r15, rdx
    r15 = t77;

    // 0x14074f8a9: xor r15, r8
    r15 = t78;

    // 0x14074f8b6: xor rcx, r15
    rcx = t79;

    // 0x14074f8c9: sub rdx, r11
    rdx = t80;

    // 0x14074f8d7: imul rdx, rax
    rdx = v4924;

    // 0x14074f8db: mov rbx, rdx
    rbx = v4945;

    // 0x14074f8de: or rcx, r9
    rcx = t81;

    // 0x14074f8e1: sete r9b
    r9 = t82;

    // 0x14074f8ef: mov r15, rsi
    r15 = v4726;

    // 0x14074f8f2: xor r15, r14
    r15 = t83;

    // 0x14074f8f5: imul r15, r14
    r15 = t84;

    // 0x14074f8f9: mov rcx, r15
    rcx = v4971;

    // 0x14074f8fc: shr rcx, 0x3c
    rcx = t85;

    // 0x14074f900: mov r12, r15
    r12 = v4971;

    // 0x14074f903: shr r12, 0x20
    r12 = t86;

    // 0x14074f907: shr r12, cl
    r12 = t87;

    // 0x14074f90a: xor r12, r15
    r12 = t88;

    // 0x14074f90d: imul r12, r14
    r12 = t89;

    // 0x14074f911: and r9b, dil
    r9 = t90;

    // 0x14074f914: xor r12, r8
    r12 = t91;

    // 0x14074f92a: sete r10b
    r10 = t92;

    // 0x14074f92e: movzx ecx, r9b
    rcx = t93;

    // 0x14074f932: and r10d, ecx
    r10 = t94;

    // 0x14074f946: xor rsi, rdi
    rsi = t95;

    // 0x14074f949: imul rsi, rdi
    rsi = t96;

    // 0x14074f94d: mov rcx, rsi
    rcx = v5071;

    // 0x14074f950: shr rcx, 0x3c
    rcx = t97;

    // 0x14074f954: mov rdx, rsi
    rdx = v5071;

    // 0x14074f957: shr rdx, 0x20
    rdx = t98;

    // 0x14074f95b: shr rdx, cl
    rdx = t99;

    // 0x14074f95e: xor rdx, rsi
    rdx = t100;

    // 0x14074f961: imul rdx, rdi
    rdx = t101;

    // 0x14074f965: xor rdx, r8
    rdx = t102;

    // 0x14074f96f: mov rcx, rdx
    rcx = v5111;

    // 0x14074f972: mov rsi, r11
    rsi = v4716;

    // 0x14074f97c: sub rcx, r11
    rcx = t103;

    // 0x14074f97f: sub rcx, rbx
    rcx = t104;

    // 0x14074f982: mov rax, rbx
    rax = v4949;

    // 0x14074f996: add rbx, rcx
    rbx = t105;

    // 0x14074f999: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x14074f9a0: mov r11, r13
    r11 = v4724;

    // 0x14074f9ad: mov r14, rcx
    r14 = v5183;

    // 0x14074f9b0: mov rdx, rcx
    rdx = v5183;

    // 0x14074f9b3: xor r14, rdi
    r14 = t106;

    // 0x14074f9b6: imul r14, rdi
    r14 = t107;

    // 0x14074f9ba: mov rcx, r14
    rcx = v5200;

    // 0x14074f9bd: shr rcx, 0x3c
    rcx = t108;

    // 0x14074f9c1: mov r9, r14
    r9 = v5200;

    // 0x14074f9c4: shr r9, 0x20
    r9 = t109;

    // 0x14074f9c8: shr r9, cl
    r9 = t110;

    // 0x14074f9d5: mov r12, rdx
    r12 = v5191;

    // 0x14074f9d8: xor r12, r15
    r12 = t111;

    // 0x14074f9db: imul r12, r15
    r12 = t112;

    // 0x14074f9df: mov rcx, r12
    rcx = v5240;

    // 0x14074f9e2: shr rcx, 0x3c
    rcx = t113;

    // 0x14074f9e6: mov r8, r12
    r8 = v5240;

    // 0x14074f9e9: shr r8, 0x20
    r8 = t114;

    // 0x14074f9ed: shr r8, cl
    r8 = t115;

    // 0x14074f9f0: xor r9, r14
    r9 = t116;

    // 0x14074f9f3: imul r9, rdi
    r9 = t117;

    // 0x14074f9f7: xor r8, r12
    r8 = t118;

    // 0x14074f9fa: imul r8, r15
    r8 = t119;

    // 0x14074f9fe: xor r9, r8
    r9 = t120;

    // 0x14074fa0b: xor rdi, r9
    rdi = t121;

    // 0x14074fa18: mov r12, rdx
    r12 = v5191;

    // 0x14074fa1b: mov r14, rdx
    r14 = v5191;

    // 0x14074fa1e: xor r14, r9
    r14 = t122;

    // 0x14074fa21: imul r14, r9
    r14 = t123;

    // 0x14074fa25: mov rcx, r14
    rcx = v5320;

    // 0x14074fa28: shr rcx, 0x3c
    rcx = t124;

    // 0x14074fa2c: mov r15, r14
    r15 = v5320;

    // 0x14074fa2f: shr r15, 0x20
    r15 = t125;

    // 0x14074fa33: shr r15, cl
    r15 = t126;

    // 0x14074fa36: xor r15, r14
    r15 = t127;

    // 0x14074fa39: imul r15, r9
    r15 = t128;

    // 0x14074fa3d: xor r15, r8
    r15 = t129;

    // 0x14074fa4a: xor rcx, r15
    rcx = t130;

    // 0x14074fa4d: imul rbx, r10
    rbx = t131;

    // 0x14074fa51: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4420;

    // 0x14074fa5b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2908;

    // 0x14074fa62: lea r10, [rax + rbx]
    r10 = t132;

    // 0x14074fa66: add r10, rsi
    r10 = t133;

    // 0x14074fa73: sub r13, r10
    r13 = t134;

    // 0x14074fa7e: imul r13, rax
    r13 = v5405;

    // 0x14074fa82: or rcx, rdi
    rcx = t135;

    // 0x14074fa85: sete r15b
    r15 = t136;

    // 0x14074fa93: mov rax, r12
    rax = v5309;

    // 0x14074fa96: mov rsi, r12
    rsi = v5309;

    // 0x14074faa0: xor rax, r14
    rax = t137;

    // 0x14074faa3: imul rax, r14
    rax = t138;

    // 0x14074faa7: mov rcx, rax
    rcx = v5463;

    // 0x14074faaa: shr rcx, 0x3c
    rcx = t139;

    // 0x14074faae: mov r12, rax
    r12 = v5463;

    // 0x14074fab1: shr r12, 0x20
    r12 = t140;

    // 0x14074fab5: shr r12, cl
    r12 = t141;

    // 0x14074fab8: mov r9, qword ptr [r11]
    r9 = v2710;

    // 0x14074fac2: mov rdi, qword ptr [r11 + 8]
    rdi = v2048;

    // 0x14074facd: mov rdi, qword ptr [r11 + 0x50]
    rdi = v2054;

    // 0x14074fad8: mov rdi, qword ptr [r11 + 0x88]
    rdi = v2058;

    // 0x14074fae3: mov rdi, qword ptr [r11 + 0xc0]
    rdi = v2390;

    // 0x14074faf1: mov rdi, qword ptr [r11 + 0xf8]
    rdi = v2053;

    // 0x14074faff: mov rdi, qword ptr [r11 + 0x120]
    rdi = v2057;

    // 0x14074fb0d: mov rdi, qword ptr [r11 + 0x150]
    rdi = v2403;

    // 0x14074fb25: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3021;

    // 0x14074fb29: mov r11, qword ptr [rbp - 0x48]
    r11 = v3364;

    // 0x14074fb31: and r15b, dl
    r15 = t142;

    // 0x14074fb34: xor r12, rax
    r12 = t143;

    // 0x14074fb37: imul r12, r14
    r12 = t144;

    // 0x14074fb3b: xor r12, r8
    r12 = t145;

    // 0x14074fb57: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3424;

    // 0x14074fb6d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3484;

    // 0x14074fb83: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3544;

    // 0x14074fb99: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3604;

    // 0x14074fbab: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3664;

    // 0x14074fbbd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3724;

    // 0x14074fbd3: mov rcx, qword ptr [rbp - 8]
    rcx = v3795;

    // 0x14074fbe2: sete dil
    rdi = t146;

    // 0x14074fbf0: mov r11, rsi
    r11 = v5443;

    // 0x14074fbf3: xor r11, rax
    r11 = t147;

    // 0x14074fbf6: imul r11, rax
    r11 = t148;

    // 0x14074fbfa: mov rcx, r11
    rcx = v5765;

    // 0x14074fbfd: shr rcx, 0x3c
    rcx = t149;

    // 0x14074fc01: mov rsi, r11
    rsi = v5765;

    // 0x14074fc04: shr rsi, 0x20
    rsi = t150;

    // 0x14074fc08: shr rsi, cl
    rsi = t151;

    // 0x14074fc0b: movzx ecx, r15b
    rcx = t152;

    // 0x14074fc0f: and edi, ecx
    rdi = t153;

    // 0x14074fc11: xor rsi, r11
    rsi = t154;

    // 0x14074fc14: imul rsi, rax
    rsi = t155;

    // 0x14074fc18: xor rsi, r8
    rsi = t156;

    // 0x14074fc1f: mov rax, rsi
    rax = v5817;

    // 0x14074fc22: sub rax, qword ptr [rbp - 0xd0]
    rax = t157;

    // 0x14074fc29: sub rax, qword ptr [rbp - 0xd8]
    rax = t158;

    // 0x14074fc30: sub rax, rbx
    rax = t159;

    // 0x14074fc33: sub rax, r13
    rax = t160;

    // 0x14074fc40: add rcx, rax
    rcx = t161;

    // 0x14074fc43: add r10, r9
    r10 = t162;

    // 0x14074fc46: add r10, r13
    r10 = t163;

    // 0x14074fc49: imul rcx, rdi
    rcx = t164;

    // 0x14074fc4d: add r10, rcx
    r10 = t165;

    // 0x14074fc54: mov r8, qword ptr [rbp - 0x68]
    r8 = v5531;

    // 0x14074fc58: mov rax, r8
    rax = v5918;

    // 0x14074fc5b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5505;

    // 0x14074fc62: sub rax, r9
    rax = t166;

    // 0x14074fc65: mov rcx, rdi
    rcx = v5799;

    // 0x14074fc68: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5413;

    // 0x14074fc6c: or rcx, rsi
    rcx = t167;

    // 0x14074fc6f: imul rcx, rax
    rcx = t168;

    // 0x14074fc73: add rcx, r9
    rcx = t169;

    // 0x14074fc7a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3153;

    // 0x14074fc7e: sub rcx, rdx
    rcx = v5966;

    // 0x14074fc81: mov rax, qword ptr [rbp - 0xa0]
    rax = v5044;

    // 0x14074fc88: or rax, qword ptr [rbp - 0xa8]
    rax = t170;

    // 0x14074fc93: or rax, rsi
    rax = t171;

    // 0x14074fc96: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4458;

    // 0x14074fc9d: or r12, qword ptr [rbp - 0xb0]
    r12 = v6003;

    // 0x14074fca4: mov rsi, r12
    rsi = v6005;

    // 0x14074fca7: or rsi, rdi
    rsi = t172;

    // 0x14074fcaa: mov r9, rdi
    r9 = v5799;

    // 0x14074fcb1: or rsi, rax
    rsi = t173;

    // 0x14074fcb4: imul rcx, rsi
    rcx = t174;

    // 0x14074fcbc: add rcx, rdx
    rcx = v6041;

    // 0x14074fcc3: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5518;

    // 0x14074fcca: mov r13, r11
    r13 = v6075;

    // 0x14074fccd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5739;

    // 0x14074fcd4: sub r13, rcx
    r13 = v6077;

    // 0x14074fcd7: imul r13, rsi
    r13 = t175;

    // 0x14074fcdb: add r13, rcx
    r13 = v6089;

    // 0x14074fcde: mov rcx, r8
    rcx = v5918;

    // 0x14074fce1: sub rcx, r14
    rcx = v6101;

    // 0x14074fce4: imul rcx, rsi
    rcx = t176;

    // 0x14074fce8: add rcx, r14
    rcx = v6111;

    // 0x14074fcef: mov rcx, r12
    rcx = v6005;

    // 0x14074fcf2: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x14074fcf6: imul rcx, rdi
    rcx = v6136;

    // 0x14074fd1a: mov r8, qword ptr [rbp - 0x60]
    r8 = v2917;

    // 0x14074fd21: imul r8, rax
    r8 = t177;

    // 0x14074fd2c: add rcx, r8
    rcx = t178;

    // 0x14074fd2f: sub rdi, r8
    rdi = t179;

    // 0x14074fd32: imul rdi, r9
    rdi = t180;

    // 0x14074fd36: add rdi, rcx
    rdi = t181;

    // 0x14074fd47: mov r9, qword ptr [rbp - 0x88]
    r9 = v3040;

    // 0x14074fd5c: mov rcx, r9
    rcx = v6229;

    // 0x14074fd6a: sub r8d, r11d
    r8 = t182;

    // 0x14074fd6d: mov eax, r11d
    rax = t183;

    // 0x14074fd70: neg eax
    rax = t184;

    // 0x14074fd77: and eax, edi
    rax = t185;

    // 0x14074fd79: and r8d, edi
    r8 = t186;

    // 0x14074fd7c: mov rdx, r9
    rdx = v6229;

    // 0x14074fd83: mov r10, r11
    r10 = v6075;

    // 0x14074fd86: shr r10, 0x16
    r10 = t187;

    // 0x14074fd8e: setne bl
    rbx = t188;

    // 0x14074fd96: seta sil
    rsi = t189;

    // 0x14074fd9a: add r10d, ebx
    r10 = t190;

    // 0x14074fd9f: sub eax, r10d
    rax = t191;

    // 0x14074fda2: neg r10d
    r10 = t192;

    // 0x14074fda5: and r10d, edi
    r10 = t193;

    // 0x14074fda8: add eax, esi
    rax = t194;

    // 0x14074fdaa: and edi, eax
    rdi = t195;

    // 0x14074fdac: shl rax, 0x16
    rax = t196;

    // 0x14074fdb0: or r8, rax
    r8 = t197;

    // 0x14074fdb3: mov rcx, r9
    rcx = v6229;

    // 0x14074fdba: shr r11, 0x2c
    r11 = t198;

    // 0x14074fdbe: add edx, esi
    rdx = t199;

    // 0x14074fdc8: sete al
    rax = t200;

    // 0x14074fdcb: and eax, esi
    rax = t201;

    // 0x14074fdd2: seta dl
    rdx = t202;

    // 0x14074fdd5: or edx, eax
    rdx = t203;

    // 0x14074fdde: setne al
    rax = t204;

    // 0x14074fde1: sete sil
    rsi = t205;

    // 0x14074fde5: and esi, ebx
    rsi = t206;

    // 0x14074fde7: or esi, eax
    rsi = t207;

    // 0x14074fde9: add esi, r11d
    rsi = t208;

    // 0x14074fdec: sub ecx, esi
    rcx = t209;

    // 0x14074fdee: add ecx, edx
    rcx = t210;

    // 0x14074fdfa: and rdi, r8
    rdi = t211;

    // 0x14074fdfd: shl rcx, 0x2c
    rcx = t212;

    // 0x14074fe01: or rdi, rcx
    rdi = t213;

    // 0x14074fe0e: mov rsi, rdi
    rsi = v6572;

    // 0x14074fe11: xor rsi, rax
    rsi = t214;

    // 0x14074fe14: imul rsi, rax
    rsi = t215;

    // 0x14074fe18: mov rcx, rsi
    rcx = v6590;

    // 0x14074fe1b: shr rcx, 0x3c
    rcx = t216;

    // 0x14074fe1f: mov rdx, rsi
    rdx = v6590;

    // 0x14074fe22: shr rdx, 0x20
    rdx = t217;

    // 0x14074fe26: shr rdx, cl
    rdx = t218;

    // 0x14074fe29: xor rdx, rsi
    rdx = t219;

    // 0x14074fe2c: imul rdx, rax
    rdx = t220;

    // 0x14074fe3a: mov rsi, rdi
    rsi = v6572;

    // 0x14074fe3d: xor rsi, rax
    rsi = t221;

    // 0x14074fe40: imul rsi, rax
    rsi = t222;

    // 0x14074fe44: mov rcx, rsi
    rcx = v6641;

    // 0x14074fe47: shr rcx, 0x3c
    rcx = t223;

    // 0x14074fe4b: mov r10, rsi
    r10 = v6641;

    // 0x14074fe4e: shr r10, 0x20
    r10 = t224;

    // 0x14074fe52: shr r10, cl
    r10 = t225;

    // 0x14074fe55: xor r10, rsi
    r10 = t226;

    // 0x14074fe58: imul r10, rax
    r10 = t227;

    // 0x14074fe5c: xor rdx, r10
    rdx = t228;

    // 0x14074fe69: xor rax, rdx
    rax = t229;

    // 0x14074fe76: mov rsi, rdi
    rsi = v6572;

    // 0x14074fe79: xor rsi, rdx
    rsi = t230;

    // 0x14074fe7c: imul rsi, rdx
    rsi = t231;

    // 0x14074fe80: mov rcx, rsi
    rcx = v6708;

    // 0x14074fe83: shr rcx, 0x3c
    rcx = t232;

    // 0x14074fe87: mov r8, rsi
    r8 = v6708;

    // 0x14074fe8a: shr r8, 0x20
    r8 = t233;

    // 0x14074fe8e: shr r8, cl
    r8 = t234;

    // 0x14074fe91: xor r8, rsi
    r8 = t235;

    // 0x14074fe94: imul r8, rdx
    r8 = t236;

    // 0x14074fe98: xor r8, r10
    r8 = t237;

    // 0x14074fea5: xor rdx, r8
    rdx = t238;

    // 0x14074feb2: xor rdi, rsi
    rdi = t239;

    // 0x14074feb5: imul rdi, rsi
    rdi = t240;

    // 0x14074feb9: mov rcx, rdi
    rcx = v6773;

    // 0x14074febc: shr rcx, 0x3c
    rcx = t241;

    // 0x14074fec0: mov r8, rdi
    r8 = v6773;

    // 0x14074fec3: shr r8, 0x20
    r8 = t242;

    // 0x14074fec7: shr r8, cl
    r8 = t243;

    // 0x14074feca: or rdx, rax
    rdx = t244;

    // 0x14074fecd: xor r8, rdi
    r8 = t245;

    // 0x14074fed0: imul r8, rsi
    r8 = t246;

    // 0x14074fed4: xor r8, r10
    r8 = t247;

    // 0x14074fee1: xor rcx, r8
    rcx = t248;

    // 0x14074fee6: or rcx, rdx
    rcx = t249;

    // 0x14074fef3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3895;

    // 0x14074ff08: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5899;

    // 0x14074ff0c: lea rdx, [rsi + rdx - 0x17e09]
    rdx = t250;

    // 0x14074ff18: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2798;

    // 0x14074ff22: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5947;

    // 0x14074ff2a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6056;

    // 0x14074ff36: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6115;

    // 0x14074ff41: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6208;

    // 0x14074ff4c: sete al
    rax = t251;

    // 0x14074ff5d: or rax, r9
    rax = v6949;

    // 0x14074ff6a: imul rax, rdx
    rax = t252;

    // 0x14074ff6e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6239;

    // 0x14074ff72: add rax, rdi
    rax = v6978;

    // 0x14074ff75: imul rax, r12
    rax = v6984;

    // 0x14074ff79: add r15, rax
    r15 = v6992;

    // 0x14074ff7c: sub r14, rax
    r14 = t253;

    // 0x14074ff7f: sub rdi, rax
    rdi = t253;

    // 0x14074ff82: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3312;

    // 0x14074ff89: lea rax, [rdi + rsi]
    rax = t254;

    // 0x14074ff91: add rsi, rdi
    rsi = t255;

    // 0x14074ff94: mov r13, qword ptr [rbp - 0x28]
    r13 = v5978;

    // 0x14074ff98: imul r14, r13
    r14 = t256;

    // 0x14074ff9c: add r15, r14
    r15 = t257;

    // 0x14074ff9f: sub rax, r14
    rax = t258;

    // 0x14074ffa2: sub rsi, r14
    rsi = t259;

    // 0x14074ffa5: mov r10, qword ptr [rbp - 0x80]
    r10 = v5413;

    // 0x14074ffa9: imul rax, r10
    rax = v7050;

    // 0x14074ffad: add r15, rax
    r15 = t260;

    // 0x14074ffb0: sub rsi, rax
    rsi = t261;

    // 0x14074ffb3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5799;

    // 0x14074ffb7: imul rsi, rdi
    rsi = t262;

    // 0x14074ffbb: add rsi, r15
    rsi = t263;

    // 0x14074ffc5: mov rax, qword ptr [rbp - 0xf8]
    rax = v5557;

    // 0x14074ffcc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5722;

    // 0x14074ffd0: sub rax, rdx
    rax = v7113;

    // 0x14074ffd3: mov rsi, qword ptr [rbp - 8]
    rsi = v6034;

    // 0x14074ffd7: imul rax, rsi
    rax = t264;

    // 0x14074ffdb: add rax, rdx
    rax = v7127;

    // 0x14074ffe5: mov rax, qword ptr [rbp - 0x100]
    rax = v5570;

    // 0x14074ffec: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5676;

    // 0x14074fff0: sub rax, rdx
    rax = v7150;

    // 0x14074fff3: imul rax, rsi
    rax = t265;

    // 0x14074fff7: add rax, rdx
    rax = v7162;

    // 0x140750001: mov rax, qword ptr [rbp - 0x108]
    rax = v5583;

    // 0x140750008: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5659;

    // 0x14075000c: sub rax, rdx
    rax = v7185;

    // 0x14075000f: imul rax, rsi
    rax = t266;

    // 0x140750013: add rax, rdx
    rax = v7197;

    // 0x14075001d: mov rax, qword ptr [rbp - 0xf0]
    rax = v5309;

    // 0x140750024: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5693;

    // 0x140750028: sub rax, rdx
    rax = v7220;

    // 0x14075002b: imul rax, rsi
    rax = t267;

    // 0x14075002f: add rax, rdx
    rax = v7232;

    // 0x140750039: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5492;

    // 0x140750040: mov rax, r11
    rax = v7255;

    // 0x140750043: sub rax, rcx
    rax = v7257;

    // 0x140750053: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v7269;

    // 0x140750084: mov r9, qword ptr [rbp - 0x98]
    r9 = v4420;

    // 0x14075008e: sub r8, rcx
    r8 = v7315;

    // 0x140750091: add rcx, rsi
    rcx = v7277;

    // 0x140750097: sub r8, rdx
    r8 = v7338;

    // 0x1407500a7: add rax, qword ptr [rbp - 0x58]
    rax = t268;

    // 0x1407500ab: add rcx, rdx
    rcx = v7330;

    // 0x1407500ae: sub rax, rdx
    rax = v7364;

    // 0x1407500b1: imul rsi, r13
    rsi = t269;

    // 0x1407500b5: add rcx, rsi
    rcx = t270;

    // 0x1407500b8: sub rax, rsi
    rax = t271;

    // 0x1407500c5: add rdx, rax
    rdx = t272;

    // 0x1407500c8: imul rdx, rdi
    rdx = t273;

    // 0x1407500cc: add rdx, rcx
    rdx = t274;

    // 0x1407500e3: mov r9, qword ptr [rbp - 0x110]
    r9 = v5544;

    // 0x1407500ea: mov rdx, r11
    rdx = v7255;

    // 0x14075010d: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v7482;

    // 0x140750115: add rdx, qword ptr [rbp - 0x118]
    rdx = t275;

    // 0x14075011c: sub rdx, rsi
    rdx = t276;

    // 0x140750129: add r8, rdx
    r8 = t277;

    // 0x14075012c: imul r8, qword ptr [rbp - 0xa0]
    r8 = t278;

    // 0x140750144: add rax, r8
    rax = t279;

    // 0x14075014e: add rcx, qword ptr [rbp - 0x128]
    rcx = t280;

    // 0x14075015c: mov rax, r12
    rax = v6005;

    // 0x140750169: imul r12, rcx
    r12 = v7582;

    // 0x14075017a: imul rcx, r13
    rcx = t281;

    // 0x14075017e: sub r12, rcx
    r12 = t282;

    // 0x14075018b: add rdx, r12
    rdx = t283;

    // 0x14075018e: imul rdx, r10
    rdx = v7612;

    // 0x14075019c: imul rax, rsi
    rax = v7624;

    // 0x1407501a0: sub r12, rdx
    r12 = t284;

    // 0x1407501a3: add r12, rsi
    r12 = t285;

    // 0x1407501a6: imul r12, rdi
    r12 = t286;

    // 0x1407501ad: add rax, rcx
    rax = t287;

    // 0x1407501b0: add rax, rdx
    rax = t288;

    // 0x1407501b3: add rax, r12
    rax = t289;

    // 0x1407501c0: add rcx, rax
    rcx = t290;

    // 0x1407501c3: add rcx, qword ptr [rbp - 0x60]
    rcx = t291;

    // 0x1407501c7: mov r12, rbx
    r12 = v6873;

    // 0x1407501d1: pop rbp
    rbp = v2057;

    // 0x14049d60c: mov rsp, r12
    rsp = v7700;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6886;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6899;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6093;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6923;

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
    rax = v7094;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7131;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7166;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7201;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7236;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049d61c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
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
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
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
    *(uint8_t*)0x7fff001fee97 = t306;
    *(uint8_t*)0x7fff001fee96 = t307;
    *(uint8_t*)0x7fff001fee95 = t308;
    *(uint8_t*)0x7fff001fee94 = t309;
    *(uint8_t*)0x7fff001fee93 = t310;
    *(uint8_t*)0x7fff001fee92 = t311;
    *(uint8_t*)0x7fff001fee91 = t312;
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
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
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
    *(uint8_t*)0x7fff001fef2f = t327;
    *(uint8_t*)0x7fff001fef2e = t328;
    *(uint8_t*)0x7fff001fef2d = t329;
    *(uint8_t*)0x7fff001fef2c = t330;
    *(uint8_t*)0x7fff001fef2b = t331;
    *(uint8_t*)0x7fff001fef2a = t332;
    *(uint8_t*)0x7fff001fef29 = t333;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t334;
    *(uint8_t*)0x7fff001fef3e = t335;
    *(uint8_t*)0x7fff001fef3d = t336;
    *(uint8_t*)0x7fff001fef3c = t337;
    *(uint8_t*)0x7fff001fef3b = t338;
    *(uint8_t*)0x7fff001fef3a = t339;
    *(uint8_t*)0x7fff001fef39 = t340;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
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
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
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

    // 0x1403ba8f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e1b37e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e1b38f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14074f1c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14074f216: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9216d163ac977bda;

    // 0x14074f22d: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14074f262: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2d8c0baae9db923a;

    // 0x14074f26f: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2917;

    // 0x14074f29d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2798;

    // 0x14074f2ab: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2908;

    // 0x14074f2b8: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x14074f2d8: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3040;

    // 0x14074f33e: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3153;

    // 0x14074f364: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3252;

    // 0x14074f36d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14074f37a: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3312;

    // 0x14074f3a8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3364;

    // 0x14074f3d6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3424;

    // 0x14074f404: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3484;

    // 0x14074f432: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3544;

    // 0x14074f460: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3604;

    // 0x14074f48e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3664;

    // 0x14074f4bc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3724;

    // 0x14074f4e7: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v2815;

    // 0x14074f4ee: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3795;

    // 0x14074f541: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0xbb;
    *(uint8_t*)0x7fff001fed06 = 0xa2;
    *(uint8_t*)0x7fff001fed05 = 0x83;
    *(uint8_t*)0x7fff001fed04 = 0xa6;
    *(uint8_t*)0x7fff001fed03 = 0xc9;
    *(uint8_t*)0x7fff001fed02 = 0x95;
    *(uint8_t*)0x7fff001fed01 = 0xba;
    *(uint64_t*)0x7fff001fed00 = v3895;

    // 0x14074f643: cmp r14, rax
    *(bytes<0>*)<sym> = t376;

    // 0x14074f64e: and eax, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x14074f71f: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t378;
    *(uint8_t*)0x7fff001fed0e = t379;
    *(uint8_t*)0x7fff001fed0d = t380;
    *(uint8_t*)0x7fff001fed0c = t381;
    *(uint8_t*)0x7fff001fed0b = t382;
    *(uint8_t*)0x7fff001fed0a = t383;
    *(uint8_t*)0x7fff001fed09 = t384;
    *(uint64_t*)0x7fff001fed08 = v4269;

    // 0x14074f731: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4458;

    // 0x14074f781: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc4f708e5d2a79a22;

    // 0x14074f7b7: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4612;

    // 0x14074f7c8: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xdf;
    *(uint8_t*)0x7fff001fed16 = 0xae;
    *(uint8_t*)0x7fff001fed15 = 0xb8;
    *(uint8_t*)0x7fff001fed14 = 0xb;
    *(uint8_t*)0x7fff001fed13 = 0xaa;
    *(uint8_t*)0x7fff001fed12 = 0x6c;
    *(uint8_t*)0x7fff001fed11 = 0x90;
    *(uint64_t*)0x7fff001fed10 = v4641;

    // 0x14074f7f3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ac8637c0c659410;

    // 0x14074f7f9: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xea;
    *(uint8_t*)0x7fff001fed9e = 0xe1;
    *(uint8_t*)0x7fff001fed9d = 0xd5;
    *(uint8_t*)0x7fff001fed9c = 0x3;
    *(uint8_t*)0x7fff001fed9b = 0x29;
    *(uint8_t*)0x7fff001fed9a = 0x2f;
    *(uint8_t*)0x7fff001fed99 = 0x51;
    *(uint64_t*)0x7fff001fed98 = v4420;

    // 0x14074f8d0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4932;

    // 0x14074f921: cmp r12, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x14074f92e: movzx ecx, r9b
    *(bytes<0>*)<sym> = t386;
    *(bytes<0>*)<sym> = t387;

    // 0x14074f932: and r10d, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x14074f935: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t389;
    *(uint8_t*)0x7fff001fed96 = t390;
    *(uint8_t*)0x7fff001fed95 = t391;
    *(uint8_t*)0x7fff001fed94 = t392;
    *(uint8_t*)0x7fff001fed93 = t393;
    *(uint8_t*)0x7fff001fed92 = t394;
    *(uint8_t*)0x7fff001fed91 = t395;
    *(uint64_t*)0x7fff001fed90 = v5044;

    // 0x14074f968: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t396;
    *(uint8_t*)0x7fff001fed1e = t397;
    *(uint8_t*)0x7fff001fed1d = t398;
    *(uint8_t*)0x7fff001fed1c = t399;
    *(uint8_t*)0x7fff001fed1b = t400;
    *(uint8_t*)0x7fff001fed1a = t401;
    *(uint8_t*)0x7fff001fed19 = t402;
    *(uint64_t*)0x7fff001fed18 = v5111;

    // 0x14074f975: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t403;
    *(uint8_t*)0x7fff001fed66 = t404;
    *(uint8_t*)0x7fff001fed65 = t405;
    *(uint8_t*)0x7fff001fed64 = t406;
    *(uint8_t*)0x7fff001fed63 = t407;
    *(uint8_t*)0x7fff001fed62 = t408;
    *(uint8_t*)0x7fff001fed61 = t409;
    *(uint64_t*)0x7fff001fed60 = v4716;

    // 0x14074f985: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v4949;

    // 0x14074fa7a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5413;

    // 0x14074fa99: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t417;
    *(uint8_t*)0x7fff001fed46 = t418;
    *(uint8_t*)0x7fff001fed45 = t419;
    *(uint8_t*)0x7fff001fed44 = t420;
    *(uint8_t*)0x7fff001fed43 = t421;
    *(uint8_t*)0x7fff001fed42 = t422;
    *(uint8_t*)0x7fff001fed41 = t423;
    *(uint64_t*)0x7fff001fed40 = v5309;

    // 0x14074fabb: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x1c;
    *(uint8_t*)0x7fff001fed4e = 0x6a;
    *(uint8_t*)0x7fff001fed4d = 0x24;
    *(uint8_t*)0x7fff001fed4c = 0x4b;
    *(uint8_t*)0x7fff001fed4b = 0xcb;
    *(uint8_t*)0x7fff001fed4a = 0xa9;
    *(uint8_t*)0x7fff001fed49 = 0xa;
    *(uint64_t*)0x7fff001fed48 = v5492;

    // 0x14074fac6: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t424;
    *(uint8_t*)0x7fff001fed6e = t425;
    *(uint8_t*)0x7fff001fed6d = t426;
    *(uint8_t*)0x7fff001fed6c = t427;
    *(uint8_t*)0x7fff001fed6b = t428;
    *(uint8_t*)0x7fff001fed6a = t429;
    *(uint8_t*)0x7fff001fed69 = t430;
    *(uint64_t*)0x7fff001fed68 = v5505;

    // 0x14074fad1: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t431;
    *(uint8_t*)0x7fff001fed56 = t432;
    *(uint8_t*)0x7fff001fed55 = t433;
    *(uint8_t*)0x7fff001fed54 = t434;
    *(uint8_t*)0x7fff001fed53 = t435;
    *(uint8_t*)0x7fff001fed52 = t436;
    *(uint8_t*)0x7fff001fed51 = t437;
    *(uint64_t*)0x7fff001fed50 = v5518;

    // 0x14074fadf: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t438;
    *(uint8_t*)0x7fff001fedce = t439;
    *(uint8_t*)0x7fff001fedcd = t440;
    *(uint8_t*)0x7fff001fedcc = t441;
    *(uint8_t*)0x7fff001fedcb = t442;
    *(uint8_t*)0x7fff001fedca = t443;
    *(uint8_t*)0x7fff001fedc9 = t444;
    *(uint64_t*)0x7fff001fedc8 = v5531;

    // 0x14074faea: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v5544;

    // 0x14074faf8: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t445;
    *(uint8_t*)0x7fff001fed3e = t446;
    *(uint8_t*)0x7fff001fed3d = t447;
    *(uint8_t*)0x7fff001fed3c = t448;
    *(uint8_t*)0x7fff001fed3b = t449;
    *(uint8_t*)0x7fff001fed3a = t450;
    *(uint8_t*)0x7fff001fed39 = t451;
    *(uint64_t*)0x7fff001fed38 = v5557;

    // 0x14074fb06: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t452;
    *(uint8_t*)0x7fff001fed36 = t453;
    *(uint8_t*)0x7fff001fed35 = t454;
    *(uint8_t*)0x7fff001fed34 = t455;
    *(uint8_t*)0x7fff001fed33 = t456;
    *(uint8_t*)0x7fff001fed32 = t457;
    *(uint8_t*)0x7fff001fed31 = t458;
    *(uint64_t*)0x7fff001fed30 = v5570;

    // 0x14074fb14: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t459;
    *(uint8_t*)0x7fff001fed2e = t460;
    *(uint8_t*)0x7fff001fed2d = t461;
    *(uint8_t*)0x7fff001fed2c = t462;
    *(uint8_t*)0x7fff001fed2b = t463;
    *(uint8_t*)0x7fff001fed2a = t464;
    *(uint8_t*)0x7fff001fed29 = t465;
    *(uint64_t*)0x7fff001fed28 = v5583;

    // 0x14074fb2d: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v5600;

    // 0x14074fb4a: cmp r12, rax
    *(bytes<0>*)<sym> = t466;

    // 0x14074fb5f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5659;

    // 0x14074fb75: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5676;

    // 0x14074fb8b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5693;

    // 0x14074fbc5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5722;

    // 0x14074fbdb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5739;

    // 0x14074fc0b: movzx ecx, r15b
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x14074fc0f: and edi, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14074fc1b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t470;
    *(uint8_t*)0x7fff001fedde = t471;
    *(uint8_t*)0x7fff001feddd = t472;
    *(uint8_t*)0x7fff001feddc = t473;
    *(uint8_t*)0x7fff001feddb = t474;
    *(uint8_t*)0x7fff001fedda = t475;
    *(uint8_t*)0x7fff001fedd9 = t476;
    *(uint64_t*)0x7fff001fedd8 = v5817;

    // 0x14074fc50: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t477;
    *(uint8_t*)0x7fff001fee16 = t478;
    *(uint8_t*)0x7fff001fee15 = t479;
    *(uint8_t*)0x7fff001fee14 = t480;
    *(uint8_t*)0x7fff001fee13 = t481;
    *(uint8_t*)0x7fff001fee12 = t482;
    *(uint8_t*)0x7fff001fee11 = t483;
    *(uint64_t*)0x7fff001fee10 = v5899;

    // 0x14074fc76: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
    *(uint64_t*)0x7fff001fee20 = v5947;

    // 0x14074fc8f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t491;
    *(uint8_t*)0x7fff001fee0e = t492;
    *(uint8_t*)0x7fff001fee0d = t493;
    *(uint8_t*)0x7fff001fee0c = t494;
    *(uint8_t*)0x7fff001fee0b = t495;
    *(uint8_t*)0x7fff001fee0a = t496;
    *(uint8_t*)0x7fff001fee09 = t497;
    *(uint64_t*)0x7fff001fee08 = v5978;

    // 0x14074fcad: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t498;
    *(uint8_t*)0x7fff001fee1e = t499;
    *(uint8_t*)0x7fff001fee1d = t500;
    *(uint8_t*)0x7fff001fee1c = t501;
    *(uint8_t*)0x7fff001fee1b = t502;
    *(uint8_t*)0x7fff001fee1a = t503;
    *(uint8_t*)0x7fff001fee19 = t504;
    *(uint64_t*)0x7fff001fee18 = v5799;

    // 0x14074fcb8: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t505;
    *(uint8_t*)0x7fff001fee2e = t506;
    *(uint8_t*)0x7fff001fee2d = t507;
    *(uint8_t*)0x7fff001fee2c = t508;
    *(uint8_t*)0x7fff001fee2b = t509;
    *(uint8_t*)0x7fff001fee2a = t510;
    *(uint8_t*)0x7fff001fee29 = t511;
    *(uint64_t*)0x7fff001fee28 = v6034;

    // 0x14074fcbf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t512;
    *(uint8_t*)0x7fff001fedc6 = t513;
    *(uint8_t*)0x7fff001fedc5 = t514;
    *(uint8_t*)0x7fff001fedc4 = t515;
    *(uint8_t*)0x7fff001fedc3 = t516;
    *(uint8_t*)0x7fff001fedc2 = t517;
    *(uint8_t*)0x7fff001fedc1 = t518;
    *(uint64_t*)0x7fff001fedc0 = v6056;

    // 0x14074fceb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t519;
    *(uint8_t*)0x7fff001fedce = t520;
    *(uint8_t*)0x7fff001fedcd = t521;
    *(uint8_t*)0x7fff001fedcc = t522;
    *(uint8_t*)0x7fff001fedcb = t523;
    *(uint8_t*)0x7fff001fedca = t524;
    *(uint8_t*)0x7fff001fedc9 = t525;
    *(uint64_t*)0x7fff001fedc8 = v6115;

    // 0x14074fd39: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t526;
    *(uint8_t*)0x7fff001fedbe = t527;
    *(uint8_t*)0x7fff001fedbd = t528;
    *(uint8_t*)0x7fff001fedbc = t529;
    *(uint8_t*)0x7fff001fedbb = t530;
    *(uint8_t*)0x7fff001fedba = t531;
    *(uint8_t*)0x7fff001fedb9 = t532;
    *(uint64_t*)0x7fff001fedb8 = v6208;

    // 0x14074fd63: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6239;

    // 0x14074fd6a: sub r8d, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x14074fd6d: mov eax, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x14074fd70: neg eax
    *(bytes<0>*)<sym> = t535;

    // 0x14074fd77: and eax, edi
    *(bytes<0>*)<sym> = t536;

    // 0x14074fd79: and r8d, edi
    *(bytes<0>*)<sym> = t537;

    // 0x14074fd8c: test eax, eax
    *(bytes<0>*)<sym> = v6279;

    // 0x14074fd93: cmp eax, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x14074fd9a: add r10d, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x14074fd9f: sub eax, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x14074fda2: neg r10d
    *(bytes<0>*)<sym> = t540;

    // 0x14074fda5: and r10d, edi
    *(bytes<0>*)<sym> = t541;

    // 0x14074fda8: add eax, esi
    *(bytes<0>*)<sym> = t542;

    // 0x14074fdaa: and edi, eax
    *(bytes<0>*)<sym> = t543;

    // 0x14074fdbe: add edx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x14074fdc2: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t545;

    // 0x14074fdcb: and eax, esi
    *(bytes<0>*)<sym> = t546;

    // 0x14074fdcf: cmp r10d, edi
    *(bytes<0>*)<sym> = t547;

    // 0x14074fdd5: or edx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x14074fddb: test r10d, r10d
    *(bytes<0>*)<sym> = v6375;

    // 0x14074fde5: and esi, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x14074fde7: or esi, eax
    *(bytes<0>*)<sym> = t550;

    // 0x14074fde9: add esi, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x14074fdec: sub ecx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x14074fdee: add ecx, edx
    *(bytes<0>*)<sym> = t553;

    // 0x14074ff14: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t554;
    *(uint8_t*)0x7fff001fedd6 = t555;
    *(uint8_t*)0x7fff001fedd5 = t556;
    *(uint8_t*)0x7fff001fedd4 = t557;
    *(uint8_t*)0x7fff001fedd3 = t558;
    *(uint8_t*)0x7fff001fedd2 = t559;
    *(uint8_t*)0x7fff001fedd1 = t560;
    *(uint64_t*)0x7fff001fedd0 = v6860;

    // 0x14074ff1f: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t554;
    *(uint8_t*)0x7fff001fee46 = t555;
    *(uint8_t*)0x7fff001fee45 = t556;
    *(uint8_t*)0x7fff001fee44 = t557;
    *(uint8_t*)0x7fff001fee43 = t558;
    *(uint8_t*)0x7fff001fee42 = t559;
    *(uint8_t*)0x7fff001fee41 = t560;
    *(uint64_t*)0x7fff001fee40 = v6860;

    // 0x14074ff26: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v6886;

    // 0x14074ff2e: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t568;
    *(uint8_t*)0x7fff001fee8e = t569;
    *(uint8_t*)0x7fff001fee8d = t570;
    *(uint8_t*)0x7fff001fee8c = t571;
    *(uint8_t*)0x7fff001fee8b = t572;
    *(uint8_t*)0x7fff001fee8a = t573;
    *(uint8_t*)0x7fff001fee89 = t574;
    *(uint64_t*)0x7fff001fee88 = v6899;

    // 0x14074ff32: mov qword ptr [rbx + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t575;
    *(uint8_t*)0x7fff001fee96 = t576;
    *(uint8_t*)0x7fff001fee95 = t577;
    *(uint8_t*)0x7fff001fee94 = t578;
    *(uint8_t*)0x7fff001fee93 = t579;
    *(uint8_t*)0x7fff001fee92 = t580;
    *(uint8_t*)0x7fff001fee91 = t581;
    *(uint64_t*)0x7fff001fee90 = v6093;

    // 0x14074ff3a: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t582;
    *(uint8_t*)0x7fff001feece = t583;
    *(uint8_t*)0x7fff001feecd = t584;
    *(uint8_t*)0x7fff001feecc = t585;
    *(uint8_t*)0x7fff001feecb = t586;
    *(uint8_t*)0x7fff001feeca = t587;
    *(uint8_t*)0x7fff001feec9 = t588;
    *(uint64_t*)0x7fff001feec8 = v6923;

    // 0x14074ff45: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t589;
    *(uint8_t*)0x7fff001feeee = t590;
    *(uint8_t*)0x7fff001feeed = t591;
    *(uint8_t*)0x7fff001feeec = t592;
    *(uint8_t*)0x7fff001feeeb = t593;
    *(uint8_t*)0x7fff001feeea = t594;
    *(uint8_t*)0x7fff001feee9 = t595;
    *(uint64_t*)0x7fff001feee8 = v6936;

    // 0x14074ffbe: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t596;
    *(uint8_t*)0x7fff001fef36 = t597;
    *(uint8_t*)0x7fff001fef35 = t598;
    *(uint8_t*)0x7fff001fef34 = t599;
    *(uint8_t*)0x7fff001fef33 = t600;
    *(uint8_t*)0x7fff001fef32 = t601;
    *(uint8_t*)0x7fff001fef31 = t602;
    *(uint64_t*)0x7fff001fef30 = v7094;

    // 0x14074ffde: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t603;
    *(uint8_t*)0x7fff001fef3e = t604;
    *(uint8_t*)0x7fff001fef3d = t605;
    *(uint8_t*)0x7fff001fef3c = t606;
    *(uint8_t*)0x7fff001fef3b = t607;
    *(uint8_t*)0x7fff001fef3a = t608;
    *(uint8_t*)0x7fff001fef39 = t609;
    *(uint64_t*)0x7fff001fef38 = v7131;

    // 0x14074fffa: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t610;
    *(uint8_t*)0x7fff001fef66 = t611;
    *(uint8_t*)0x7fff001fef65 = t612;
    *(uint8_t*)0x7fff001fef64 = t613;
    *(uint8_t*)0x7fff001fef63 = t614;
    *(uint8_t*)0x7fff001fef62 = t615;
    *(uint8_t*)0x7fff001fef61 = t616;
    *(uint64_t*)0x7fff001fef60 = v7166;

    // 0x140750016: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t617;
    *(uint8_t*)0x7fff001fef96 = t618;
    *(uint8_t*)0x7fff001fef95 = t619;
    *(uint8_t*)0x7fff001fef94 = t620;
    *(uint8_t*)0x7fff001fef93 = t621;
    *(uint8_t*)0x7fff001fef92 = t622;
    *(uint8_t*)0x7fff001fef91 = t623;
    *(uint64_t*)0x7fff001fef90 = v7201;

    // 0x140750032: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t624;
    *(uint8_t*)0x7fff001fef9e = t625;
    *(uint8_t*)0x7fff001fef9d = t626;
    *(uint8_t*)0x7fff001fef9c = t627;
    *(uint8_t*)0x7fff001fef9b = t628;
    *(uint8_t*)0x7fff001fef9a = t629;
    *(uint8_t*)0x7fff001fef99 = t630;
    *(uint64_t*)0x7fff001fef98 = v7236;

    // 0x1407500cf: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint64_t*)0x7fff001fefd8 = v7422;

    // 0x140750147: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t638;
    *(uint8_t*)0x7fff001fefe6 = t639;
    *(uint8_t*)0x7fff001fefe5 = t640;
    *(uint8_t*)0x7fff001fefe4 = t641;
    *(uint8_t*)0x7fff001fefe3 = t642;
    *(uint8_t*)0x7fff001fefe2 = t643;
    *(uint8_t*)0x7fff001fefe1 = t644;
    *(uint64_t*)0x7fff001fefe0 = v7542;

    // 0x140750155: mov qword ptr [rbx + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t645;
    *(uint8_t*)0x7fff001fefee = t646;
    *(uint8_t*)0x7fff001fefed = t647;
    *(uint8_t*)0x7fff001fefec = t648;
    *(uint8_t*)0x7fff001fefeb = t649;
    *(uint8_t*)0x7fff001fefea = t650;
    *(uint8_t*)0x7fff001fefe9 = t651;
    *(uint64_t*)0x7fff001fefe8 = v7561;

    // 0x14049d60f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x14049d614;

    // 0x14049d61c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x14049d620;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t652;
    *(uint8_t*)0x600000000400 = t652;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t653;
    *(uint8_t*)0x600000000400 = t653;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t654;
    *(uint8_t*)0x600000000400 = t654;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t655;
    *(uint8_t*)0x600000000400 = t655;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t656;
    *(uint8_t*)0x600000000400 = t656;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t657;
    *(uint8_t*)0x600000000400 = t657;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t658;
    *(uint8_t*)0x600000000400 = t658;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t659;
    *(uint8_t*)0x600000000400 = t659;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t660;
    *(uint8_t*)0x600000000400 = t660;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t661;
    *(uint8_t*)0x600000000400 = t661;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t662;
    *(uint8_t*)0x600000000400 = t662;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t663;
    *(uint8_t*)0x600000000400 = t663;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t664;
    *(uint8_t*)0x600000000400 = t664;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t665;
    *(uint8_t*)0x600000000400 = t665;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t666;
    *(uint8_t*)0x600000000400 = t666;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t667;
    *(uint8_t*)0x600000000400 = t667;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t668;
    *(uint8_t*)0x600000000400 = t668;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t669;
    *(uint8_t*)0x600000000400 = t669;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t670;
    *(uint8_t*)0x600000000400 = t670;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t671;
    *(uint8_t*)0x600000000400 = t671;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t672;
    *(uint8_t*)0x600000000400 = t672;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t673;
    *(uint8_t*)0x600000000400 = t673;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t674;
    *(uint8_t*)0x600000000400 = t674;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t675;
    *(uint8_t*)0x600000000400 = t675;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t676;
    *(uint8_t*)0x600000000400 = t676;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t677;
    *(uint8_t*)0x600000000400 = t677;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t678;
    *(uint8_t*)0x600000000400 = t678;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t679;
    *(uint8_t*)0x600000000400 = t679;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t680;
    *(uint8_t*)0x600000000400 = t680;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t681;
    *(uint8_t*)0x600000000400 = t681;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t682;
    *(uint8_t*)0x600000000400 = t682;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t683;
    *(uint8_t*)0x600000000400 = t683;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t684;
    *(uint8_t*)0x600000000400 = t684;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t685;
    *(uint8_t*)0x600000000400 = t685;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t686;
    *(uint8_t*)0x600000000400 = t686;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t687;
    *(uint8_t*)0x600000000400 = t687;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t688;
    *(uint8_t*)0x600000000400 = t688;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t689;
    *(uint8_t*)0x600000000400 = t689;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t690;
    *(uint8_t*)0x600000000400 = t690;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t691;
    *(uint8_t*)0x600000000400 = t691;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t692;
    *(uint8_t*)0x600000000400 = t692;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t693;
    *(uint8_t*)0x600000000400 = t693;
```
