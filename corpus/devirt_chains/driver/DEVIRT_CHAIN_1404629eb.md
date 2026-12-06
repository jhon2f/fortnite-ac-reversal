# Devirtualized pseudocode — chain driver_1404629eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404629eb` |
| seed | `0xfb131b355fd57ce1` |
| insns_emulated | `3500` |
| expected_insns | `828` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88fe3a782caccb88` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 799 |
| raw mem_writes | 6130 |
| stmts after lifting | 1793 |
| constant-only writes before fold | 945 |
| constant-only writes after fold  | 945 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 467 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x88fe3a782cacb724
   rcx = 0x0
   rdx = 0x7fff001ff058
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88fe3a782caccb8a
```

## CSE common sub-expressions

```
    t1 = (v4466 ^ v4464)
    t2 = (v4468 * v4464)
    t3 = (v4479 >> 0x3c)
    t4 = (v4488 >> 0x20)
    t5 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
    t6 = (v4506 ^ v4504)
    t7 = (v4508 * v4504)
    t8 = (v4519 >> 0x3c)
    t9 = (v4528 >> 0x20)
   t10 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t11 = (v4497 ^ v4475)
   t12 = (v4544 * v4464)
   t13 = (v4537 ^ v4515)
   t14 = (v4555 * v4504)
   t15 = (v4568 ^ v4566)
   t16 = (v4570 * v4566)
   t17 = (v4581 >> 0x3c)
   t18 = (v4590 >> 0x20)
   t19 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t20 = (v4599 ^ v4577)
   t21 = (v4606 * v4566)
   t22 = (v4613 ^ v4562)
   t23 = (v4626 ^ v4624)
   t24 = (v4628 * v4624)
   t25 = (v4639 >> 0x3c)
   t26 = (v4648 >> 0x20)
   t27 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t28 = (v4664 ^ v4617)
   t29 = (v4657 ^ v4635)
   t30 = (v4673 * v4624)
   t31 = (v4680 ^ v4562)
   t32 = (v4691 ^ v4684)
   t33 = (v4551 ^ v4562)
   t34 = (v4718 + v4700)
   t35 = (v4693 | v4666)
   t36 = concat(0x0, ((v4740 == 1) ? 0x1 : 0x0))
   t37 = (v4746 ^ v4744)
   t38 = (v4748 * v4744)
   t39 = (v4759 >> 0x3c)
   t40 = (v4768 >> 0x20)
   t41 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
   t42 = (v4777 ^ v4755)
   t43 = (v4784 * v4744)
   t44 = (v4791 ^ v4562)
   t45 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4816)
   t47 = (v4839 ^ v4837)
   t48 = (v4841 * v4837)
   t49 = (v4852 >> 0x3c)
   t50 = (v4861 >> 0x20)
   t51 = (v4863 >> (zext<64>(extract<7:0>(v4854)) & 0x3f))
   t52 = (v4879 ^ v4877)
   t53 = (v4881 * v4877)
   t54 = (v4892 >> 0x3c)
   t55 = (v4901 >> 0x20)
   t56 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t57 = (v4870 ^ v4848)
   t58 = (v4917 * v4837)
   t59 = (v4910 ^ v4888)
   t60 = (v4928 * v4877)
   t61 = (v4935 ^ v4924)
   t62 = (v4946 ^ v4939)
   t63 = (v4957 ^ v4955)
   t64 = (v4959 * v4955)
   t65 = (v4970 >> 0x3c)
   t66 = (v4979 >> 0x20)
   t67 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t68 = (v4988 ^ v4966)
   t69 = (v4995 * v4955)
   t70 = (v5002 ^ v4924)
   t71 = (v5013 ^ v5006)
   t72 = (v4720 * v4824)
   t73 = (v5050 - v5022)
   t74 = (v5015 | v4948)
   t75 = concat(extract<63:8>(v4948), ((v5069 == 1) ? 0x1 : 0x0))
   t76 = (v5075 ^ v5073)
   t77 = (v5077 * v5073)
   t78 = (v5088 >> 0x3c)
   t79 = (v5097 >> 0x20)
   t80 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t81 = (v5106 ^ v5084)
   t82 = (v5197 * v5073)
   t83 = concat(0x0, (0x1 & ((v5069 == 1) ? 0x1 : 0x0)))
   t84 = (v5204 ^ v4924)
   t85 = concat(0x0, ((v5232 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5239)
   t87 = zext<?>(v5242)
   t88 = (v4462 ^ v5263)
   t89 = (v5265 * v5263)
   t90 = (v5276 >> 0x3c)
   t91 = (v5285 >> 0x20)
   t92 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t93 = (v5294 ^ v5272)
   t94 = (v5301 * v5263)
   t95 = (v5308 ^ v4924)
   t96 = (v5060 + v5022)
   t97 = (v5312 - v5319)
   t98 = (v5335 + v5327)
   t99 = (v5337 * v5250)
  t100 = (v5345 + v5319)
  t101 = (v5359 ^ v5357)
  t102 = (v5361 * v5357)
  t103 = (v5372 >> 0x3c)
  t104 = (v5381 >> 0x20)
  t105 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
  t106 = (v5399 ^ v5397)
  t107 = (v5401 * v5397)
  t108 = (v5412 >> 0x3c)
  t109 = (v5421 >> 0x20)
  t110 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
  t111 = (v5390 ^ v5368)
  t112 = (v5437 * v5357)
  t113 = (v5430 ^ v5408)
  t114 = (v5448 * v5397)
  t115 = (v5455 ^ v5444)
  t116 = (v5466 ^ v5459)
  t117 = (v5477 ^ v5475)
  t118 = (v5479 * v5475)
  t119 = (v5490 >> 0x3c)
  t120 = (v5499 >> 0x20)
  t121 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t122 = (v5508 ^ v5486)
  t123 = (v5515 * v5475)
  t124 = (v5522 ^ v5444)
  t125 = (v5533 ^ v5526)
  t126 = (v5544 ^ v5542)
  t127 = (v5546 * v5542)
  t128 = (v5557 >> 0x3c)
  t129 = (v5566 >> 0x20)
  t130 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t131 = (v5535 | v5468)
  t132 = (v5575 ^ v5553)
  t133 = (v5589 * v5542)
  t134 = (v5596 ^ v5444)
  t135 = (v5607 ^ v5600)
  t136 = (v5627 - v5349)
  t137 = (v5609 | v5582)
  t138 = concat(0x0, ((v5659 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5665)
  t140 = (v5688 ^ v5686)
  t141 = (v5690 * v5686)
  t142 = (v5701 >> 0x3c)
  t143 = (v5710 >> 0x20)
  t144 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
  t145 = (v5719 ^ v5697)
  t146 = (v5726 * v5686)
  t147 = (v5733 ^ v5444)
  t148 = (v5755 - v5349)
  t149 = (v5757 - v5650)
  t150 = (v5773 + v5765)
  t151 = (v5787 ^ v5783)
  t152 = (v5789 * v5783)
  t153 = (v5800 >> 0x3c)
  t154 = (v5809 >> 0x20)
  t155 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t156 = (v5827 ^ v5825)
  t157 = (v5829 * v5825)
  t158 = (v5840 >> 0x3c)
  t159 = (v5849 >> 0x20)
  t160 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
  t161 = (v5818 ^ v5796)
  t162 = (v5865 * v5783)
  t163 = (v5858 ^ v5836)
  t164 = (v5876 * v5825)
  t165 = (v5872 ^ v5883)
  t166 = (v5894 ^ v5887)
  t167 = (v5905 ^ v5903)
  t168 = (v5907 * v5903)
  t169 = (v5918 >> 0x3c)
  t170 = (v5927 >> 0x20)
  t171 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t172 = (v5936 ^ v5914)
  t173 = (v5943 * v5903)
  t174 = (v5950 ^ v5883)
  t175 = (v5961 ^ v5954)
  t176 = (v5775 * v5673)
  t177 = (v5650 + v5970)
  t178 = (v5985 + v5349)
  t179 = (v5995 - v5987)
  t180 = (v5963 | v5896)
  t181 = concat(extract<63:8>(v5896), ((v6027 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v5896), (((v6027 == 1) ? 0x1 : 0x0) & 0x1))
  t183 = (v6040 ^ v6038)
  t184 = (v6042 * v6038)
  t185 = (v6053 >> 0x3c)
  t186 = (v6062 >> 0x20)
  t187 = (v6064 >> (zext<64>(extract<7:0>(v6055)) & 0x3f))
  t188 = (v6071 ^ v6049)
  t189 = (v6078 * v6038)
  t190 = (v6085 ^ v5883)
  t191 = concat(0x0, ((v6111 == 1) ? 0x1 : 0x0))
  t192 = (v6117 ^ v6115)
  t193 = (v6119 * v6115)
  t194 = (v6130 >> 0x3c)
  t195 = (v6139 >> 0x20)
  t196 = (v6141 >> (zext<64>(extract<7:0>(v6132)) & 0x3f))
  t197 = zext<?>(v6156)
  t198 = zext<?>(v6159)
  t199 = (v6148 ^ v6126)
  t200 = (v6167 * v6115)
  t201 = (v6174 ^ v5883)
  t202 = (v6178 - v5349)
  t203 = (v6185 - v5650)
  t204 = (v6193 - v5970)
  t205 = (v6201 - v6018)
  t206 = (v6217 + v6209)
  t207 = (v5987 + v5115)
  t208 = (v6227 + v6018)
  t209 = (v6243 + v6235)
  t210 = (v6219 * v6160)
  t211 = (v6245 + v6253)
  t212 = (v6276 * v6278)
  t213 = (v6284 + v6280)
  t214 = (v6280 - v6296)
  t215 = (v6319 + v6311)
  t216 = (v6321 * v6329)
  t217 = (v6329 | v6294)
  t218 = (v5128 - v5785)
  t219 = (v6354 * v6278)
  t220 = (v6377 * v6278)
  t221 = (v6278 * v6344)
  t222 = (v6387 - v5785)
  t223 = (v6389 - v6383)
  t224 = (v6397 * v6335)
  t225 = (v6405 + v6383)
  t226 = (v6419 | v5666)
  t227 = (v6311 - v6331)
  t228 = (v6436 + v6428)
  t229 = (v6438 * v6421)
  t230 = (v6428 - v6446)
  t231 = (v6458 + v6450)
  t232 = (v6450 - v6470)
  t233 = (v6482 + v6474)
  t234 = (v6484 * v6160)
  t235 = (v6160 | v6468)
  t236 = (v6342 + v6417)
  t237 = (v6344 - v6417)
  t238 = (v6511 * v6421)
  t239 = (v6503 + v6519)
  t240 = (v6519 + v6417)
  t241 = -(v6531)
  t242 = (v6539 * v6496)
  t243 = (v6547 + v6523)
  t244 = -(v6373)
  t245 = (v6587 * v6335)
  t246 = (v6373 + v6599)
  t247 = (v6601 + v6595)
  t248 = (v6595 + v6373)
  t249 = (v6619 - v6611)
  t250 = (v6611 + v6599)
  t251 = (v6637 - v6629)
  t252 = (v6621 * v6421)
  t253 = (v6603 + v6647)
  t254 = (v6639 - v6647)
  t255 = (v6659 * v6496)
  t256 = (v6667 + v6651)
  t257 = (v6701 - v6703)
  t258 = (v6705 + v6694)
  t259 = (v6721 + v6713)
  t260 = (v6723 * v6496)
  t261 = (v6731 + v6703)
  t262 = (v6763 + v6765)
  t263 = (v6756 - v6767)
  t264 = (v6785 + v6775)
  t265 = (v6787 * v6421)
  t266 = (v6799 + v6783)
  t267 = (v6801 + v6795)
  t268 = (v6828 + v5737)
  t269 = (v6830 * v5666)
  t270 = (v6854 + v6838)
  t271 = (v6379 + v6842)
  t272 = (v6881 + v6296)
  t273 = (v6889 + v6331)
  t274 = (v6897 + v6446)
  t275 = (v6905 + v6470)
  t276 = (v6913 + v6492)
  t277 = (v6929 + v6921)
  t278 = (v6931 + v6561)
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
  t363 = extract<63:56>(v4700)
  t364 = extract<55:48>(v4700)
  t365 = extract<47:40>(v4700)
  t366 = extract<39:32>(v4700)
  t367 = extract<31:24>(v4700)
  t368 = extract<23:16>(v4700)
  t369 = extract<15:8>(v4700)
  t370 = (v4795 - v4802)
  t371 = (extract<31:0>(v4814) & extract<31:0>(v4742))
  t372 = extract<63:56>(v4817)
  t373 = extract<55:48>(v4817)
  t374 = extract<47:40>(v4817)
  t375 = extract<39:32>(v4817)
  t376 = extract<31:24>(v4816)
  t377 = extract<23:16>(v4816)
  t378 = extract<15:8>(v4816)
  t379 = extract<63:56>(v5130)
  t380 = extract<55:48>(v5130)
  t381 = extract<47:40>(v5130)
  t382 = extract<39:32>(v5130)
  t383 = extract<31:24>(v5130)
  t384 = extract<23:16>(v5130)
  t385 = extract<15:8>(v5130)
  t386 = extract<63:56>(v5156)
  t387 = extract<55:48>(v5156)
  t388 = extract<47:40>(v5156)
  t389 = extract<39:32>(v5156)
  t390 = extract<31:24>(v5156)
  t391 = extract<23:16>(v5156)
  t392 = extract<15:8>(v5156)
  t393 = extract<63:56>(v5169)
  t394 = extract<55:48>(v5169)
  t395 = extract<47:40>(v5169)
  t396 = extract<39:32>(v5169)
  t397 = extract<31:24>(v5169)
  t398 = extract<23:16>(v5169)
  t399 = extract<15:8>(v5169)
  t400 = (v5217 - v5224)
  t401 = (0x1 & ((v5069 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v5238)
  t403 = (extract<31:0>(v5236) & v5239)
  t404 = extract<63:56>(v5243)
  t405 = extract<55:48>(v5243)
  t406 = extract<47:40>(v5243)
  t407 = extract<39:32>(v5243)
  t408 = extract<31:24>(v5242)
  t409 = extract<23:16>(v5242)
  t410 = extract<15:8>(v5242)
  t411 = (extract<31:0>(v5663) & 0x1)
  t412 = extract<63:56>(v5666)
  t413 = extract<55:48>(v5666)
  t414 = extract<47:40>(v5666)
  t415 = extract<39:32>(v5666)
  t416 = extract<31:24>(v5665)
  t417 = extract<23:16>(v5665)
  t418 = extract<15:8>(v5665)
  t419 = extract<63:56>(v5737)
  t420 = extract<55:48>(v5737)
  t421 = extract<47:40>(v5737)
  t422 = extract<39:32>(v5737)
  t423 = extract<31:24>(v5737)
  t424 = extract<23:16>(v5737)
  t425 = extract<15:8>(v5737)
  t426 = (v6089 - v6096)
  t427 = (((v6027 == 1) ? 0x1 : 0x0) & 0x1)
  t428 = zext<?>(v6155)
  t429 = (extract<31:0>(v6113) & v6156)
  t430 = extract<63:56>(v6257)
  t431 = extract<55:48>(v6257)
  t432 = extract<47:40>(v6257)
  t433 = extract<39:32>(v6257)
  t434 = extract<31:24>(v6257)
  t435 = extract<23:16>(v6257)
  t436 = extract<15:8>(v6257)
  t437 = extract<63:56>(v6296)
  t438 = extract<55:48>(v6296)
  t439 = extract<47:40>(v6296)
  t440 = extract<39:32>(v6296)
  t441 = extract<31:24>(v6296)
  t442 = extract<23:16>(v6296)
  t443 = extract<15:8>(v6296)
  t444 = extract<63:56>(v6561)
  t445 = extract<55:48>(v6561)
  t446 = extract<47:40>(v6561)
  t447 = extract<39:32>(v6561)
  t448 = extract<31:24>(v6561)
  t449 = extract<23:16>(v6561)
  t450 = extract<15:8>(v6561)
  t451 = extract<63:56>(v6551)
  t452 = extract<55:48>(v6551)
  t453 = extract<47:40>(v6551)
  t454 = extract<39:32>(v6551)
  t455 = extract<31:24>(v6551)
  t456 = extract<23:16>(v6551)
  t457 = extract<15:8>(v6551)
  t458 = extract<63:56>(v6671)
  t459 = extract<55:48>(v6671)
  t460 = extract<47:40>(v6671)
  t461 = extract<39:32>(v6671)
  t462 = extract<31:24>(v6671)
  t463 = extract<23:16>(v6671)
  t464 = extract<15:8>(v6671)
  t465 = extract<63:56>(v6735)
  t466 = extract<55:48>(v6735)
  t467 = extract<47:40>(v6735)
  t468 = extract<39:32>(v6735)
  t469 = extract<31:24>(v6735)
  t470 = extract<23:16>(v6735)
  t471 = extract<15:8>(v6735)
  t472 = extract<63:56>(v6809)
  t473 = extract<55:48>(v6809)
  t474 = extract<47:40>(v6809)
  t475 = extract<39:32>(v6809)
  t476 = extract<31:24>(v6809)
  t477 = extract<23:16>(v6809)
  t478 = extract<15:8>(v6809)
  t479 = extract<63:56>(v6862)
  t480 = extract<55:48>(v6862)
  t481 = extract<47:40>(v6862)
  t482 = extract<39:32>(v6862)
  t483 = extract<31:24>(v6862)
  t484 = extract<23:16>(v6862)
  t485 = extract<15:8>(v6862)
  t486 = extract<7:0>(v7005)
  t487 = (0x2 * extract<7:0>(v7005))
  t488 = (0x3 * extract<7:0>(v7005))
  t489 = (0x4 * extract<7:0>(v7005))
  t490 = (0x5 * extract<7:0>(v7005))
  t491 = (0x6 * extract<7:0>(v7005))
  t492 = (0x7 * extract<7:0>(v7005))
  t493 = (0x8 * extract<7:0>(v7005))
  t494 = (0x9 * extract<7:0>(v7005))
  t495 = (0xa * extract<7:0>(v7005))
  t496 = (0xb * extract<7:0>(v7005))
  t497 = (0xc * extract<7:0>(v7005))
  t498 = (0xd * extract<7:0>(v7005))
  t499 = (0xe * extract<7:0>(v7005))
  t500 = (0xf * extract<7:0>(v7005))
  t501 = (0x10 * extract<7:0>(v7005))
  t502 = (0x11 * extract<7:0>(v7005))
  t503 = (0x12 * extract<7:0>(v7005))
  t504 = (0x13 * extract<7:0>(v7005))
  t505 = (0x14 * extract<7:0>(v7005))
  t506 = (0x15 * extract<7:0>(v7005))
  t507 = (0x16 * extract<7:0>(v7005))
  t508 = (0x17 * extract<7:0>(v7005))
  t509 = (0x18 * extract<7:0>(v7005))
  t510 = (0x19 * extract<7:0>(v7005))
  t511 = (0x1a * extract<7:0>(v7005))
  t512 = (0x1b * extract<7:0>(v7005))
  t513 = (0x1c * extract<7:0>(v7005))
  t514 = (0x1d * extract<7:0>(v7005))
  t515 = (0x1e * extract<7:0>(v7005))
  t516 = (0x1f * extract<7:0>(v7005))
  t517 = (0x20 * extract<7:0>(v7005))
  t518 = (0x21 * extract<7:0>(v7005))
  t519 = (0x22 * extract<7:0>(v7005))
  t520 = (0x23 * extract<7:0>(v7005))
  t521 = (0x24 * extract<7:0>(v7005))
  t522 = (0x25 * extract<7:0>(v7005))
  t523 = (0x26 * extract<7:0>(v7005))
  t524 = (0x27 * extract<7:0>(v7005))
  t525 = (0x28 * extract<7:0>(v7005))
  t526 = (0x29 * extract<7:0>(v7005))
  t527 = (0x2a * extract<7:0>(v7005))
  t528 = (0x2b * extract<7:0>(v7005))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a61ec6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140665737: mov rbp, rsp
    rbp = v2770;

    // 0x140665741: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140665769: mov rdi, rsi
    rdi = v2820;

    // 0x140665770: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140665795: imul r9, rdi
    r9 = v2856;

    // 0x1406657d8: imul rcx, rdi
    rcx = v2948;

    // 0x1406657ef: mov r8, rdi
    r8 = v2977;

    // 0x1406657f6: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14066581e: imul rdx, r8
    rdx = v3021;

    // 0x140665834: mov rbx, rdi
    rbx = v2992;

    // 0x14066583a: mov r11, rdi
    r11 = v2992;

    // 0x14066583d: mov r15, rdi
    r15 = v2992;

    // 0x14066584e: mov rcx, r9
    rcx = v3097;

    // 0x14066585c: mov rax, rsi
    rax = v3110;

    // 0x14066586a: add rax, rdi
    rax = v3123;

    // 0x14066586d: mov r8, rax
    r8 = v3127;

    // 0x140665870: add rax, rcx
    rax = v3103;

    // 0x14066588d: mov r14, rax
    r14 = v3137;

    // 0x140665893: add r14, r14
    r14 = v3165;

    // 0x140665896: add rax, r10
    rax = v3161;

    // 0x140665899: mov rdx, rax
    rdx = v3180;

    // 0x14066589c: sub rax, r14
    rax = v3180;

    // 0x1406658a5: mov r14, r15
    r14 = v3081;

    // 0x1406658db: mov r11, rcx
    r11 = v3154;

    // 0x140665932: mov rax, r15
    rax = v3081;

    // 0x140665946: mov rsi, rax
    rsi = v3443;

    // 0x140665949: mov rdi, rdx
    rdi = v3444;

    // 0x140665959: mov rax, rcx
    rax = v3452;

    // 0x14066595f: add rax, rsi
    rax = v3448;

    // 0x140665964: mov rsi, rax
    rsi = v3468;

    // 0x14066596a: add rsi, rsi
    rsi = v3486;

    // 0x14066596d: lea rcx, [rax + r10]
    rcx = v3161;

    // 0x140665971: mov r8, rcx
    r8 = v3501;

    // 0x140665974: sub rcx, rsi
    rcx = v3501;

    // 0x14066597a: mov rsi, rax
    rsi = v3468;

    // 0x140665990: mov rdi, rax
    rdi = v3468;

    // 0x1406659cc: mov rsi, rdx
    rsi = v3663;

    // 0x1406659db: mov rcx, r15
    rcx = v3081;

    // 0x1406659e1: mov rdx, r15
    rdx = v3081;

    // 0x1406659e4: mov r13, r15
    r13 = v3081;

    // 0x1406659f3: add rsi, r11
    rsi = v3423;

    // 0x140665a0c: mov r9, r8
    r9 = v3751;

    // 0x140665a13: add r9, rax
    r9 = v3736;

    // 0x140665a1d: mov r14, r10
    r14 = v3772;

    // 0x140665a24: add r14, r9
    r14 = v3764;

    // 0x140665a62: mov rsi, r14
    rsi = v3785;

    // 0x140665a74: mov rdi, r14
    rdi = v3785;

    // 0x140665aa3: mov rcx, r13
    rcx = v3697;

    // 0x140665af0: mov rdx, r15
    rdx = v3802;

    // 0x140665b5c: mov r15, qword ptr [rbp - 0x48]
    r15 = v2792;

    // 0x140665b8d: mov r11, r13
    r11 = v4297;

    // 0x140665b90: btr r11, 0x3f
    r11 = v4415;

    // 0x140665b9c: mov rax, qword ptr [rbp - 0x10]
    rax = v3717;

    // 0x140665ba3: imul r11, qword ptr [rbp - 0x18]
    r11 = v4440;

    // 0x140665bab: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x140665baf: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140665bbe: mov rdi, rdx
    rdi = v4462;

    // 0x140665bc1: xor rdi, rax
    rdi = t1;

    // 0x140665bc4: imul rdi, rax
    rdi = t2;

    // 0x140665bc8: mov rcx, rdi
    rcx = v4475;

    // 0x140665bcb: shr rcx, 0x3c
    rcx = t3;

    // 0x140665bcf: mov r10, rdi
    r10 = v4475;

    // 0x140665bd2: shr r10, 0x20
    r10 = t4;

    // 0x140665bd6: shr r10, cl
    r10 = t5;

    // 0x140665be3: mov r9, rdx
    r9 = v4462;

    // 0x140665be6: xor r9, r8
    r9 = t6;

    // 0x140665be9: imul r9, r8
    r9 = t7;

    // 0x140665bed: mov rcx, r9
    rcx = v4515;

    // 0x140665bf0: shr rcx, 0x3c
    rcx = t8;

    // 0x140665bf4: mov rsi, r9
    rsi = v4515;

    // 0x140665bf7: shr rsi, 0x20
    rsi = t9;

    // 0x140665bfb: shr rsi, cl
    rsi = t10;

    // 0x140665bfe: xor r10, rdi
    r10 = t11;

    // 0x140665c01: imul r10, rax
    r10 = t12;

    // 0x140665c05: xor rsi, r9
    rsi = t13;

    // 0x140665c08: imul rsi, r8
    rsi = t14;

    // 0x140665c16: mov r8, rdx
    r8 = v4462;

    // 0x140665c19: xor r8, rdi
    r8 = t15;

    // 0x140665c1c: imul r8, rdi
    r8 = t16;

    // 0x140665c20: mov rcx, r8
    rcx = v4577;

    // 0x140665c23: shr rcx, 0x3c
    rcx = t17;

    // 0x140665c27: mov rax, r8
    rax = v4577;

    // 0x140665c2a: shr rax, 0x20
    rax = t18;

    // 0x140665c2e: shr rax, cl
    rax = t19;

    // 0x140665c31: xor rax, r8
    rax = t20;

    // 0x140665c34: imul rax, rdi
    rax = t21;

    // 0x140665c38: xor rax, rsi
    rax = t22;

    // 0x140665c45: mov r8, rdx
    r8 = v4462;

    // 0x140665c48: xor r8, rdi
    r8 = t23;

    // 0x140665c4b: imul r8, rdi
    r8 = t24;

    // 0x140665c4f: mov rcx, r8
    rcx = v4635;

    // 0x140665c52: shr rcx, 0x3c
    rcx = t25;

    // 0x140665c56: mov r9, r8
    r9 = v4635;

    // 0x140665c59: shr r9, 0x20
    r9 = t26;

    // 0x140665c5d: shr r9, cl
    r9 = t27;

    // 0x140665c6a: xor rcx, rax
    rcx = t28;

    // 0x140665c6d: xor r9, r8
    r9 = t29;

    // 0x140665c70: imul r9, rdi
    r9 = t30;

    // 0x140665c74: xor r9, rsi
    r9 = t31;

    // 0x140665c81: xor r8, r9
    r8 = t32;

    // 0x140665c84: xor r10, rsi
    r10 = t33;

    // 0x140665c95: add rax, r10
    rax = t34;

    // 0x140665c9a: or r8, rcx
    r8 = t35;

    // 0x140665c9d: sete dil
    rdi = t36;

    // 0x140665cab: mov r9, rdx
    r9 = v4462;

    // 0x140665cae: xor r9, r8
    r9 = t37;

    // 0x140665cb1: imul r9, r8
    r9 = t38;

    // 0x140665cb5: mov rcx, r9
    rcx = v4755;

    // 0x140665cb8: shr rcx, 0x3c
    rcx = t39;

    // 0x140665cbc: mov r10, r9
    r10 = v4755;

    // 0x140665cbf: shr r10, 0x20
    r10 = t40;

    // 0x140665cc3: shr r10, cl
    r10 = t41;

    // 0x140665cc6: xor r10, r9
    r10 = t42;

    // 0x140665cc9: imul r10, r8
    r10 = t43;

    // 0x140665ccd: xor r10, rsi
    r10 = t44;

    // 0x140665ce2: sete cl
    rcx = t45;

    // 0x140665ce5: and ecx, edi
    rcx = t46;

    // 0x140665ce7: mov r14, rcx
    r14 = v4817;

    // 0x140665cfb: mov r8, rdx
    r8 = v4462;

    // 0x140665cfe: xor r8, rsi
    r8 = t47;

    // 0x140665d01: imul r8, rsi
    r8 = t48;

    // 0x140665d05: mov rcx, r8
    rcx = v4848;

    // 0x140665d08: shr rcx, 0x3c
    rcx = t49;

    // 0x140665d0c: mov rdi, r8
    rdi = v4848;

    // 0x140665d0f: shr rdi, 0x20
    rdi = t50;

    // 0x140665d13: shr rdi, cl
    rdi = t51;

    // 0x140665d20: mov r10, rdx
    r10 = v4462;

    // 0x140665d23: xor r10, r9
    r10 = t52;

    // 0x140665d26: imul r10, r9
    r10 = t53;

    // 0x140665d2a: mov rcx, r10
    rcx = v4888;

    // 0x140665d2d: shr rcx, 0x3c
    rcx = t54;

    // 0x140665d31: mov rbx, r10
    rbx = v4888;

    // 0x140665d34: shr rbx, 0x20
    rbx = t55;

    // 0x140665d38: shr rbx, cl
    rbx = t56;

    // 0x140665d3b: xor rdi, r8
    rdi = t57;

    // 0x140665d3e: imul rdi, rsi
    rdi = t58;

    // 0x140665d42: xor rbx, r10
    rbx = t59;

    // 0x140665d45: imul rbx, r9
    rbx = t60;

    // 0x140665d49: xor rbx, rdi
    rbx = t61;

    // 0x140665d56: xor rsi, rbx
    rsi = t62;

    // 0x140665d63: mov r9, rdx
    r9 = v4462;

    // 0x140665d66: xor r9, r8
    r9 = t63;

    // 0x140665d69: imul r9, r8
    r9 = t64;

    // 0x140665d6d: mov rcx, r9
    rcx = v4966;

    // 0x140665d70: shr rcx, 0x3c
    rcx = t65;

    // 0x140665d74: mov r10, r9
    r10 = v4966;

    // 0x140665d77: shr r10, 0x20
    r10 = t66;

    // 0x140665d7b: shr r10, cl
    r10 = t67;

    // 0x140665d7e: xor r10, r9
    r10 = t68;

    // 0x140665d81: imul r10, r8
    r10 = t69;

    // 0x140665d85: xor r10, rdi
    r10 = t70;

    // 0x140665d92: xor rcx, r10
    rcx = t71;

    // 0x140665d95: imul rax, r14
    rax = t72;

    // 0x140665d9c: mov r13, r15
    r13 = v4325;

    // 0x140665d9f: mov r15, qword ptr [rbp - 8]
    r15 = v2820;

    // 0x140665db7: sub r9, rax
    r9 = t73;

    // 0x140665dba: imul r9, r8
    r9 = v5052;

    // 0x140665dbe: or rcx, rsi
    rcx = t74;

    // 0x140665dc1: sete sil
    rsi = t75;

    // 0x140665dcf: mov r10, rdx
    r10 = v4462;

    // 0x140665dd2: xor r10, r8
    r10 = t76;

    // 0x140665dd5: imul r10, r8
    r10 = t77;

    // 0x140665dd9: mov rcx, r10
    rcx = v5084;

    // 0x140665ddc: shr rcx, 0x3c
    rcx = t78;

    // 0x140665de0: mov r14, r10
    r14 = v5084;

    // 0x140665de3: shr r14, 0x20
    r14 = t79;

    // 0x140665de7: shr r14, cl
    r14 = t80;

    // 0x140665dea: mov rcx, r12
    rcx = v4460;

    // 0x140665ded: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x140665df5: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x140665dfa: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x140665e06: mov r12, qword ptr [rcx + 0xc0]
    r12 = v2390;

    // 0x140665e14: mov r12, qword ptr [rcx + 0x100]
    r12 = v2055;

    // 0x140665e1f: mov r12, qword ptr [rcx + 0x170]
    r12 = v2049;

    // 0x140665e37: mov r12, qword ptr [rbp - 0x20]
    r12 = v3049;

    // 0x140665e3f: xor r14, r10
    r14 = t81;

    // 0x140665e42: imul r14, r8
    r14 = t82;

    // 0x140665e46: mov r8, r15
    r8 = v5030;

    // 0x140665e49: and r8b, sil
    r8 = t83;

    // 0x140665e4c: xor r14, rdi
    r14 = t84;

    // 0x140665e61: sete sil
    rsi = t85;

    // 0x140665e65: movzx ecx, r8b
    rcx = t86;

    // 0x140665e69: and esi, ecx
    rsi = t87;

    // 0x140665e6b: mov r10, rsi
    r10 = v5243;

    // 0x140665e7c: xor rdx, rsi
    rdx = t88;

    // 0x140665e7f: imul rdx, rsi
    rdx = t89;

    // 0x140665e83: mov rcx, rdx
    rcx = v5272;

    // 0x140665e86: shr rcx, 0x3c
    rcx = t90;

    // 0x140665e8a: mov r8, rdx
    r8 = v5272;

    // 0x140665e8d: shr r8, 0x20
    r8 = t91;

    // 0x140665e91: shr r8, cl
    r8 = t92;

    // 0x140665e94: xor r8, rdx
    r8 = t93;

    // 0x140665e97: imul r8, rsi
    r8 = t94;

    // 0x140665e9b: xor r8, rdi
    r8 = t95;

    // 0x140665e9e: add r9, rax
    r9 = t96;

    // 0x140665ea1: sub r8, r9
    r8 = t97;

    // 0x140665eae: add r11, r8
    r11 = t98;

    // 0x140665eb1: imul r11, r10
    r11 = t99;

    // 0x140665eb5: add r11, r9
    r11 = t100;

    // 0x140665ec2: mov rsi, rbx
    rsi = v5128;

    // 0x140665ec5: xor rsi, rax
    rsi = t101;

    // 0x140665ec8: imul rsi, rax
    rsi = t102;

    // 0x140665ecc: mov rcx, rsi
    rcx = v5368;

    // 0x140665ecf: shr rcx, 0x3c
    rcx = t103;

    // 0x140665ed3: mov rdx, rsi
    rdx = v5368;

    // 0x140665ed6: shr rdx, 0x20
    rdx = t104;

    // 0x140665eda: shr rdx, cl
    rdx = t105;

    // 0x140665ee7: mov r8, rbx
    r8 = v5128;

    // 0x140665eea: xor r8, rdi
    r8 = t106;

    // 0x140665eed: imul r8, rdi
    r8 = t107;

    // 0x140665ef1: mov rcx, r8
    rcx = v5408;

    // 0x140665ef4: shr rcx, 0x3c
    rcx = t108;

    // 0x140665ef8: mov r9, r8
    r9 = v5408;

    // 0x140665efb: shr r9, 0x20
    r9 = t109;

    // 0x140665eff: shr r9, cl
    r9 = t110;

    // 0x140665f02: xor rdx, rsi
    rdx = t111;

    // 0x140665f05: imul rdx, rax
    rdx = t112;

    // 0x140665f09: xor r9, r8
    r9 = t113;

    // 0x140665f0c: imul r9, rdi
    r9 = t114;

    // 0x140665f10: xor r9, rdx
    r9 = t115;

    // 0x140665f1d: xor rax, r9
    rax = t116;

    // 0x140665f2a: mov rdi, rbx
    rdi = v5128;

    // 0x140665f2d: xor rdi, rsi
    rdi = t117;

    // 0x140665f30: imul rdi, rsi
    rdi = t118;

    // 0x140665f34: mov rcx, rdi
    rcx = v5486;

    // 0x140665f37: shr rcx, 0x3c
    rcx = t119;

    // 0x140665f3b: mov r8, rdi
    r8 = v5486;

    // 0x140665f3e: shr r8, 0x20
    r8 = t120;

    // 0x140665f42: shr r8, cl
    r8 = t121;

    // 0x140665f45: xor r8, rdi
    r8 = t122;

    // 0x140665f48: imul r8, rsi
    r8 = t123;

    // 0x140665f4c: xor r8, rdx
    r8 = t124;

    // 0x140665f59: xor rsi, r8
    rsi = t125;

    // 0x140665f66: mov r8, rbx
    r8 = v5128;

    // 0x140665f69: xor r8, rdi
    r8 = t126;

    // 0x140665f6c: imul r8, rdi
    r8 = t127;

    // 0x140665f70: mov rcx, r8
    rcx = v5553;

    // 0x140665f73: shr rcx, 0x3c
    rcx = t128;

    // 0x140665f77: mov r9, r8
    r9 = v5553;

    // 0x140665f7a: shr r9, 0x20
    r9 = t129;

    // 0x140665f7e: shr r9, cl
    r9 = t130;

    // 0x140665f81: or rsi, rax
    rsi = t131;

    // 0x140665f84: xor r9, r8
    r9 = t132;

    // 0x140665f87: imul r9, rdi
    r9 = t133;

    // 0x140665f8b: xor r9, rdx
    r9 = t134;

    // 0x140665f98: xor rax, r9
    rax = t135;

    // 0x140665f9b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2896;

    // 0x140665fae: sub r8, r11
    r8 = t136;

    // 0x140665fb8: imul r8, rcx
    r8 = v5629;

    // 0x140665fbc: or rax, rsi
    rax = t137;

    // 0x140665fc4: sete al
    rax = t138;

    // 0x140665fc7: and eax, edi
    rax = t139;

    // 0x140665fc9: mov r15, rax
    r15 = v5666;

    // 0x140665fda: mov rsi, rbx
    rsi = v5128;

    // 0x140665fdd: xor rsi, rax
    rsi = t140;

    // 0x140665fe0: imul rsi, rax
    rsi = t141;

    // 0x140665fe4: mov rcx, rsi
    rcx = v5697;

    // 0x140665fe7: shr rcx, 0x3c
    rcx = t142;

    // 0x140665feb: mov rdi, rsi
    rdi = v5697;

    // 0x140665fee: shr rdi, 0x20
    rdi = t143;

    // 0x140665ff2: shr rdi, cl
    rdi = t144;

    // 0x140665ff5: xor rdi, rsi
    rdi = t145;

    // 0x140665ff8: imul rdi, rax
    rdi = t146;

    // 0x140665ffc: xor rdi, rdx
    rdi = t147;

    // 0x140666003: mov rax, rdi
    rax = v5737;

    // 0x140666006: sub rax, r11
    rax = t148;

    // 0x140666009: sub rax, r8
    rax = t149;

    // 0x140666016: add rdi, rax
    rdi = t150;

    // 0x140666023: mov r12, qword ptr [rbp - 0x68]
    r12 = v5130;

    // 0x140666027: mov r9, r12
    r9 = v5785;

    // 0x14066602a: xor r9, rsi
    r9 = t151;

    // 0x14066602d: imul r9, rsi
    r9 = t152;

    // 0x140666031: mov rcx, r9
    rcx = v5796;

    // 0x140666034: shr rcx, 0x3c
    rcx = t153;

    // 0x140666038: mov rdx, r9
    rdx = v5796;

    // 0x14066603b: shr rdx, 0x20
    rdx = t154;

    // 0x14066603f: shr rdx, cl
    rdx = t155;

    // 0x14066604c: mov r14, r12
    r14 = v5785;

    // 0x14066604f: xor r14, r10
    r14 = t156;

    // 0x140666052: imul r14, r10
    r14 = t157;

    // 0x140666056: mov rcx, r14
    rcx = v5836;

    // 0x140666059: shr rcx, 0x3c
    rcx = t158;

    // 0x14066605d: mov rax, r14
    rax = v5836;

    // 0x140666060: shr rax, 0x20
    rax = t159;

    // 0x140666064: shr rax, cl
    rax = t160;

    // 0x140666067: xor rdx, r9
    rdx = t161;

    // 0x14066606a: imul rdx, rsi
    rdx = t162;

    // 0x14066606e: xor rax, r14
    rax = t163;

    // 0x140666071: imul rax, r10
    rax = t164;

    // 0x140666075: xor rdx, rax
    rdx = t165;

    // 0x140666082: xor r9, rdx
    r9 = t166;

    // 0x14066608f: mov rsi, r12
    rsi = v5785;

    // 0x140666092: xor rsi, rdx
    rsi = t167;

    // 0x140666095: imul rsi, rdx
    rsi = t168;

    // 0x140666099: mov rcx, rsi
    rcx = v5914;

    // 0x14066609c: shr rcx, 0x3c
    rcx = t169;

    // 0x1406660a0: mov r10, rsi
    r10 = v5914;

    // 0x1406660a3: shr r10, 0x20
    r10 = t170;

    // 0x1406660a7: shr r10, cl
    r10 = t171;

    // 0x1406660aa: xor r10, rsi
    r10 = t172;

    // 0x1406660ad: imul r10, rdx
    r10 = t173;

    // 0x1406660b1: xor r10, rax
    r10 = t174;

    // 0x1406660be: xor rcx, r10
    rcx = t175;

    // 0x1406660c1: imul rdi, r15
    rdi = t176;

    // 0x1406660c5: mov r14, qword ptr [rbp - 0x18]
    r14 = v2977;

    // 0x1406660cf: lea rdx, [r8 + rdi]
    rdx = t177;

    // 0x1406660d3: add rdx, r11
    rdx = t178;

    // 0x1406660e0: sub rsi, rdx
    rsi = t179;

    // 0x1406660eb: imul rsi, r10
    rsi = v5997;

    // 0x1406660ef: or rcx, r9
    rcx = t180;

    // 0x1406660f2: sete r9b
    r9 = t181;

    // 0x1406660f6: and r9b, r14b
    r9 = t182;

    // 0x140666103: mov r14, r12
    r14 = v5785;

    // 0x140666106: xor r14, r10
    r14 = t183;

    // 0x140666109: imul r14, r10
    r14 = t184;

    // 0x14066610d: mov rcx, r14
    rcx = v6049;

    // 0x140666110: shr rcx, 0x3c
    rcx = t185;

    // 0x140666114: mov r15, r14
    r15 = v6049;

    // 0x140666117: shr r15, 0x20
    r15 = t186;

    // 0x14066611b: shr r15, cl
    r15 = t187;

    // 0x14066611e: xor r15, r14
    r15 = t188;

    // 0x140666121: imul r15, r10
    r15 = t189;

    // 0x140666125: xor r15, rax
    r15 = t190;

    // 0x140666138: sete r14b
    r14 = t191;

    // 0x140666146: mov r15, r12
    r15 = v5785;

    // 0x140666149: xor r15, r10
    r15 = t192;

    // 0x14066614c: imul r15, r10
    r15 = t193;

    // 0x140666150: mov rcx, r15
    rcx = v6126;

    // 0x140666153: shr rcx, 0x3c
    rcx = t194;

    // 0x140666157: mov r13, r15
    r13 = v6126;

    // 0x14066615a: shr r13, 0x20
    r13 = t195;

    // 0x14066615e: shr r13, cl
    r13 = t196;

    // 0x140666161: movzx ecx, r9b
    rcx = t197;

    // 0x140666165: and r14d, ecx
    r14 = t198;

    // 0x140666168: xor r13, r15
    r13 = t199;

    // 0x14066616b: imul r13, r10
    r13 = t200;

    // 0x14066616f: xor r13, rax
    r13 = t201;

    // 0x140666172: sub r13, r11
    r13 = t202;

    // 0x140666175: sub r13, r8
    r13 = t203;

    // 0x140666178: sub r13, rdi
    r13 = t204;

    // 0x14066617b: sub r13, rsi
    r13 = t205;

    // 0x140666188: add rax, r13
    rax = t206;

    // 0x14066618b: add rdx, qword ptr [rbp - 0x10]
    rdx = t207;

    // 0x14066618f: add rdx, rsi
    rdx = t208;

    // 0x14066619c: add rcx, rdx
    rcx = t209;

    // 0x14066619f: imul rax, r14
    rax = t210;

    // 0x1406661a3: add rcx, rax
    rcx = t211;

    // 0x1406661b4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4817;

    // 0x1406661bb: imul rax, rsi
    rax = t212;

    // 0x1406661c9: add rdx, rax
    rdx = t213;

    // 0x1406661cc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5032;

    // 0x1406661d3: imul rdx, rcx
    rdx = v6286;

    // 0x1406661db: sub rax, rdx
    rax = t214;

    // 0x1406661e8: add r10, rax
    r10 = t215;

    // 0x1406661eb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5243;

    // 0x1406661ef: imul r10, rdx
    r10 = t216;

    // 0x1406661f3: or rdx, rcx
    rdx = t217;

    // 0x1406661f6: mov r13, r12
    r13 = v5785;

    // 0x1406661f9: sub rbx, r12
    rbx = t218;

    // 0x1406661fc: mov r9, qword ptr [rbp - 0x40]
    r9 = v3998;

    // 0x140666208: imul r9, rsi
    r9 = t219;

    // 0x140666216: imul rdi, rsi
    rdi = t220;

    // 0x14066621a: imul rsi, rbx
    rsi = t221;

    // 0x14066621e: mov r8, qword ptr [rbp - 0x80]
    r8 = v5156;

    // 0x140666222: sub r8, r12
    r8 = t222;

    // 0x140666225: sub r8, rsi
    r8 = t223;

    // 0x140666228: imul r8, rdx
    r8 = t224;

    // 0x14066622c: add r8, rsi
    r8 = t225;

    // 0x14066622f: mov r12, r8
    r12 = v6409;

    // 0x140666232: mov r15, qword ptr [rbp - 0x78]
    r15 = v5637;

    // 0x140666236: or r15, qword ptr [rbp - 8]
    r15 = t226;

    // 0x14066623a: sub rax, r10
    rax = t227;

    // 0x140666247: add r8, rax
    r8 = t228;

    // 0x14066624a: imul r8, r15
    r8 = t229;

    // 0x14066624e: sub rax, r8
    rax = t230;

    // 0x14066625b: add rsi, rax
    rsi = t231;

    // 0x14066625e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6005;

    // 0x140666262: imul rsi, rcx
    rsi = v6460;

    // 0x140666266: sub rax, rsi
    rax = t232;

    // 0x140666273: add r11, rax
    r11 = t233;

    // 0x140666276: imul r11, r14
    r11 = t234;

    // 0x14066627a: or r14, rcx
    r14 = t235;

    // 0x14066627d: add r13, r12
    r13 = t236;

    // 0x140666280: sub rbx, r12
    rbx = t237;

    // 0x140666283: imul rbx, r15
    rbx = t238;

    // 0x140666287: add r13, rbx
    r13 = t239;

    // 0x14066628a: add rbx, r12
    rbx = t240;

    // 0x14066628d: neg rbx
    rbx = t241;

    // 0x140666290: imul rbx, r14
    rbx = t242;

    // 0x140666294: add rbx, r13
    rbx = t243;

    // 0x140666297: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x14066629b: mov r13, qword ptr [rbp - 0x18]
    r13 = v6257;

    // 0x1406662a8: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3663;

    // 0x1406662af: sub rbx, r9
    rbx = t244;

    // 0x1406662b2: imul rbx, rdx
    rbx = t245;

    // 0x1406662b6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3423;

    // 0x1406662ba: lea rax, [r9 + rdx]
    rax = t246;

    // 0x1406662be: add rax, rbx
    rax = t247;

    // 0x1406662c1: add rbx, r9
    rbx = t248;

    // 0x1406662c4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6354;

    // 0x1406662c8: sub rcx, rbx
    rcx = t249;

    // 0x1406662cb: add rbx, rdx
    rbx = t250;

    // 0x1406662ce: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4420;

    // 0x1406662d2: sub rdx, rbx
    rdx = t251;

    // 0x1406662d5: imul rcx, r15
    rcx = t252;

    // 0x1406662d9: add rax, rcx
    rax = t253;

    // 0x1406662dc: sub rdx, rcx
    rdx = t254;

    // 0x1406662df: imul rdx, r14
    rdx = t255;

    // 0x1406662e3: add rdx, rax
    rdx = t256;

    // 0x1406662f8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x1406662ff: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2835;

    // 0x140666306: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5169;

    // 0x14066630d: sub rcx, rbx
    rcx = t257;

    // 0x140666310: add rcx, rax
    rcx = t258;

    // 0x14066631d: add rax, rcx
    rax = t259;

    // 0x140666320: imul rax, r14
    rax = t260;

    // 0x140666324: add rax, rbx
    rax = t261;

    // 0x14066633c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4700;

    // 0x140666340: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5115;

    // 0x140666344: add rcx, rbx
    rcx = t262;

    // 0x140666347: sub rax, rcx
    rax = t263;

    // 0x14066634a: mov rdx, rcx
    rdx = v6767;

    // 0x140666357: add rcx, rax
    rcx = t264;

    // 0x14066635a: imul rcx, r15
    rcx = t265;

    // 0x140666368: add rax, rdx
    rax = t266;

    // 0x14066636b: add rax, rcx
    rax = t267;

    // 0x140666380: add rax, qword ptr [rbp - 0x38]
    rax = t268;

    // 0x140666384: imul rax, qword ptr [rbp - 8]
    rax = t269;

    // 0x140666389: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5143;

    // 0x1406663a0: add rcx, rax
    rcx = t270;

    // 0x1406663ab: add rdi, rdx
    rdi = t271;

    // 0x1406663ae: add rdi, qword ptr [rbp - 0x60]
    rdi = t272;

    // 0x1406663b2: add rdi, r10
    rdi = t273;

    // 0x1406663b5: add rdi, r8
    rdi = t274;

    // 0x1406663b8: add rdi, rsi
    rdi = t275;

    // 0x1406663bb: add rdi, r11
    rdi = t276;

    // 0x1406663c8: add rax, rdi
    rax = t277;

    // 0x1406663cb: add rax, r13
    rax = t278;

    // 0x1406663d5: pop rbp
    rbp = v2057;

    // 0x14041f586: mov rsp, r12
    rsp = v6559;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6551;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v6671;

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
    rdx = v6735;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041f596: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x140462a02: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a61ed7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a61ee8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140665736: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140665762: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8ca8ac52077b1884;

    // 0x14066576c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x1406657a5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1929499fd1a18e3c;

    // 0x1406657a8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xe4;
    *(uint8_t*)0x7fff001fedee = 0x8;
    *(uint8_t*)0x7fff001feded = 0x47;
    *(uint8_t*)0x7fff001fedec = 0x58;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x17;
    *(uint8_t*)0x7fff001fede9 = 0x3f;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1406657b0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2896;

    // 0x1406657c4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2835;

    // 0x1406657e8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4421eccbceb8c7a;

    // 0x1406657f2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x14066582b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3049;

    // 0x1406658e4: cmp rdi, r8
    *(bytes<0>*)<sym> = v3123;

    // 0x1406658ea: cmp rcx, r8
    *(bytes<0>*)<sym> = v3154;

    // 0x1406658f9: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665911: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406659a7: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406659b0: cmp r8, rdi
    *(bytes<0>*)<sym> = v3554;

    // 0x1406659c5: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0xee;
    *(uint8_t*)0x7fff001feddc = 0x7a;
    *(uint8_t*)0x7fff001feddb = 0xc7;
    *(uint8_t*)0x7fff001fedda = 0xc8;
    *(uint8_t*)0x7fff001fedd9 = 0xba;
    *(uint64_t*)0x7fff001fedd8 = v3423;

    // 0x1406659cf: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3663;

    // 0x1406659f6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3717;

    // 0x140665a01: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3736;

    // 0x140665a69: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x140665a71: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140665a84: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665a8b: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xcb724;

    // 0x140665aae: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3998;

    // 0x140665afa: cmp qword ptr [rbp - 0x30], r9
    *(bytes<0>*)<sym> = v3736;

    // 0x140665b02: cmp r15, r9
    *(bytes<0>*)<sym> = v3802;

    // 0x140665b19: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665b2f: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x13c165;

    // 0x140665b63: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfffdc072;

    // 0x140665b7c: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140665b98: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x88;
    *(uint8_t*)0x7fff001fee06 = 0xfe;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x78;
    *(uint8_t*)0x7fff001fee03 = 0x2c;
    *(uint8_t*)0x7fff001fee02 = 0xac;
    *(uint8_t*)0x7fff001fee01 = 0xb7;
    *(uint64_t*)0x7fff001fee00 = v4420;

    // 0x140665c87: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t363;
    *(uint8_t*)0x7fff001fee0e = t364;
    *(uint8_t*)0x7fff001fee0d = t365;
    *(uint8_t*)0x7fff001fee0c = t366;
    *(uint8_t*)0x7fff001fee0b = t367;
    *(uint8_t*)0x7fff001fee0a = t368;
    *(uint8_t*)0x7fff001fee09 = t369;
    *(uint64_t*)0x7fff001fee08 = v4700;

    // 0x140665cda: cmp r10, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x140665ce5: and ecx, edi
    *(bytes<0>*)<sym> = t371;

    // 0x140665cea: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t372;
    *(uint8_t*)0x7fff001feda6 = t373;
    *(uint8_t*)0x7fff001feda5 = t374;
    *(uint8_t*)0x7fff001feda4 = t375;
    *(uint8_t*)0x7fff001feda3 = t376;
    *(uint8_t*)0x7fff001feda2 = t377;
    *(uint8_t*)0x7fff001feda1 = t378;
    *(uint64_t*)0x7fff001feda0 = v4817;

    // 0x140665da6: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5032;

    // 0x140665df1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0xce;
    *(uint8_t*)0x7fff001fee26 = 0xb4;
    *(uint8_t*)0x7fff001fee25 = 0x1e;
    *(uint8_t*)0x7fff001fee24 = 0xac;
    *(uint8_t*)0x7fff001fee23 = 0x96;
    *(uint8_t*)0x7fff001fee22 = 0x4;
    *(uint8_t*)0x7fff001fee21 = 0xe1;
    *(uint64_t*)0x7fff001fee20 = v5115;

    // 0x140665e02: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t379;
    *(uint8_t*)0x7fff001fedce = t380;
    *(uint8_t*)0x7fff001fedcd = t381;
    *(uint8_t*)0x7fff001fedcc = t382;
    *(uint8_t*)0x7fff001fedcb = t383;
    *(uint8_t*)0x7fff001fedca = t384;
    *(uint8_t*)0x7fff001fedc9 = t385;
    *(uint64_t*)0x7fff001fedc8 = v5130;

    // 0x140665e0d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v5143;

    // 0x140665e1b: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t386;
    *(uint8_t*)0x7fff001fedb6 = t387;
    *(uint8_t*)0x7fff001fedb5 = t388;
    *(uint8_t*)0x7fff001fedb4 = t389;
    *(uint8_t*)0x7fff001fedb3 = t390;
    *(uint8_t*)0x7fff001fedb2 = t391;
    *(uint8_t*)0x7fff001fedb1 = t392;
    *(uint64_t*)0x7fff001fedb0 = v5156;

    // 0x140665e26: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t393;
    *(uint8_t*)0x7fff001fed9e = t394;
    *(uint8_t*)0x7fff001fed9d = t395;
    *(uint8_t*)0x7fff001fed9c = t396;
    *(uint8_t*)0x7fff001fed9b = t397;
    *(uint8_t*)0x7fff001fed9a = t398;
    *(uint8_t*)0x7fff001fed99 = t399;
    *(uint64_t*)0x7fff001fed98 = v5169;

    // 0x140665e3b: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0xfe;
    *(uint8_t*)0x7fff001ff00d = 0x3a;
    *(uint8_t*)0x7fff001ff00c = 0x78;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v4452;

    // 0x140665e59: cmp r14, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x140665e65: movzx ecx, r8b
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x140665e69: and esi, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x140665e6e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t404;
    *(uint8_t*)0x7fff001fee16 = t405;
    *(uint8_t*)0x7fff001fee15 = t406;
    *(uint8_t*)0x7fff001fee14 = t407;
    *(uint8_t*)0x7fff001fee13 = t408;
    *(uint8_t*)0x7fff001fee12 = t409;
    *(uint8_t*)0x7fff001fee11 = t410;
    *(uint64_t*)0x7fff001fee10 = v5243;

    // 0x140665fb4: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5637;

    // 0x140665fc7: and eax, edi
    *(bytes<0>*)<sym> = t411;

    // 0x140665fcc: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t412;
    *(uint8_t*)0x7fff001fee2e = t413;
    *(uint8_t*)0x7fff001fee2d = t414;
    *(uint8_t*)0x7fff001fee2c = t415;
    *(uint8_t*)0x7fff001fee2b = t416;
    *(uint8_t*)0x7fff001fee2a = t417;
    *(uint8_t*)0x7fff001fee29 = t418;
    *(uint64_t*)0x7fff001fee28 = v5666;

    // 0x140665fff: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t419;
    *(uint8_t*)0x7fff001fedfe = t420;
    *(uint8_t*)0x7fff001fedfd = t421;
    *(uint8_t*)0x7fff001fedfc = t422;
    *(uint8_t*)0x7fff001fedfb = t423;
    *(uint8_t*)0x7fff001fedfa = t424;
    *(uint8_t*)0x7fff001fedf9 = t425;
    *(uint64_t*)0x7fff001fedf8 = v5737;

    // 0x1406660e7: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6005;

    // 0x140666135: cmp r15, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x140666161: movzx ecx, r9b
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x140666165: and r14d, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x1406661a6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t430;
    *(uint8_t*)0x7fff001fee1e = t431;
    *(uint8_t*)0x7fff001fee1d = t432;
    *(uint8_t*)0x7fff001fee1c = t433;
    *(uint8_t*)0x7fff001fee1b = t434;
    *(uint8_t*)0x7fff001fee1a = t435;
    *(uint8_t*)0x7fff001fee19 = t436;
    *(uint64_t*)0x7fff001fee18 = v6257;

    // 0x1406661d7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t437;
    *(uint8_t*)0x7fff001fedd6 = t438;
    *(uint8_t*)0x7fff001fedd5 = t439;
    *(uint8_t*)0x7fff001fedd4 = t440;
    *(uint8_t*)0x7fff001fedd3 = t441;
    *(uint8_t*)0x7fff001fedd2 = t442;
    *(uint8_t*)0x7fff001fedd1 = t443;
    *(uint64_t*)0x7fff001fedd0 = v6296;

    // 0x140666204: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x4b;
    *(uint8_t*)0x7fff001fedf6 = 0x8c;
    *(uint8_t*)0x7fff001fedf5 = 0x11;
    *(uint8_t*)0x7fff001fedf4 = 0x85;
    *(uint8_t*)0x7fff001fedf3 = 0x38;
    *(uint8_t*)0x7fff001fedf2 = 0x37;
    *(uint8_t*)0x7fff001fedf1 = 0x45;
    *(uint64_t*)0x7fff001fedf0 = v6354;

    // 0x14066629f: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v6561;

    // 0x1406662a3: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v6551;

    // 0x1406662e6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
    *(uint64_t*)0x7fff001fef30 = v6671;

    // 0x140666327: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v6735;

    // 0x14066636e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v6809;

    // 0x1406663a3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t479;
    *(uint8_t*)0x7fff001fefe6 = t480;
    *(uint8_t*)0x7fff001fefe5 = t481;
    *(uint8_t*)0x7fff001fefe4 = t482;
    *(uint8_t*)0x7fff001fefe3 = t483;
    *(uint8_t*)0x7fff001fefe2 = t484;
    *(uint8_t*)0x7fff001fefe1 = t485;
    *(uint64_t*)0x7fff001fefe0 = v6862;

    // 0x14041f589: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x14041f58e;

    // 0x14041f596: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14041f59a;

    // 0x88fe3a782cacb724: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t486;
    *(uint8_t*)0x88fe3a782cacb724 = t486;

    // 0x88fe3a782cacb726: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t487;
    *(uint8_t*)0x88fe3a782cacb724 = t487;

    // 0x88fe3a782cacb728: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t488;
    *(uint8_t*)0x88fe3a782cacb724 = t488;

    // 0x88fe3a782cacb72a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t489;
    *(uint8_t*)0x88fe3a782cacb724 = t489;

    // 0x88fe3a782cacb72c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t490;
    *(uint8_t*)0x88fe3a782cacb724 = t490;

    // 0x88fe3a782cacb72e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t491;
    *(uint8_t*)0x88fe3a782cacb724 = t491;

    // 0x88fe3a782cacb730: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t492;
    *(uint8_t*)0x88fe3a782cacb724 = t492;

    // 0x88fe3a782cacb732: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t493;
    *(uint8_t*)0x88fe3a782cacb724 = t493;

    // 0x88fe3a782cacb734: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t494;
    *(uint8_t*)0x88fe3a782cacb724 = t494;

    // 0x88fe3a782cacb736: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t495;
    *(uint8_t*)0x88fe3a782cacb724 = t495;

    // 0x88fe3a782cacb738: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t496;
    *(uint8_t*)0x88fe3a782cacb724 = t496;

    // 0x88fe3a782cacb73a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t497;
    *(uint8_t*)0x88fe3a782cacb724 = t497;

    // 0x88fe3a782cacb73c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t498;
    *(uint8_t*)0x88fe3a782cacb724 = t498;

    // 0x88fe3a782cacb73e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t499;
    *(uint8_t*)0x88fe3a782cacb724 = t499;

    // 0x88fe3a782cacb740: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t500;
    *(uint8_t*)0x88fe3a782cacb724 = t500;

    // 0x88fe3a782cacb742: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t501;
    *(uint8_t*)0x88fe3a782cacb724 = t501;

    // 0x88fe3a782cacb744: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t502;
    *(uint8_t*)0x88fe3a782cacb724 = t502;

    // 0x88fe3a782cacb746: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t503;
    *(uint8_t*)0x88fe3a782cacb724 = t503;

    // 0x88fe3a782cacb748: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t504;
    *(uint8_t*)0x88fe3a782cacb724 = t504;

    // 0x88fe3a782cacb74a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t505;
    *(uint8_t*)0x88fe3a782cacb724 = t505;

    // 0x88fe3a782cacb74c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t506;
    *(uint8_t*)0x88fe3a782cacb724 = t506;

    // 0x88fe3a782cacb74e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t507;
    *(uint8_t*)0x88fe3a782cacb724 = t507;

    // 0x88fe3a782cacb750: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t508;
    *(uint8_t*)0x88fe3a782cacb724 = t508;

    // 0x88fe3a782cacb752: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t509;
    *(uint8_t*)0x88fe3a782cacb724 = t509;

    // 0x88fe3a782cacb754: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t510;
    *(uint8_t*)0x88fe3a782cacb724 = t510;

    // 0x88fe3a782cacb756: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t511;
    *(uint8_t*)0x88fe3a782cacb724 = t511;

    // 0x88fe3a782cacb758: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t512;
    *(uint8_t*)0x88fe3a782cacb724 = t512;

    // 0x88fe3a782cacb75a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t513;
    *(uint8_t*)0x88fe3a782cacb724 = t513;

    // 0x88fe3a782cacb75c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t514;
    *(uint8_t*)0x88fe3a782cacb724 = t514;

    // 0x88fe3a782cacb75e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t515;
    *(uint8_t*)0x88fe3a782cacb724 = t515;

    // 0x88fe3a782cacb760: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t516;
    *(uint8_t*)0x88fe3a782cacb724 = t516;

    // 0x88fe3a782cacb762: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t517;
    *(uint8_t*)0x88fe3a782cacb724 = t517;

    // 0x88fe3a782cacb764: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t518;
    *(uint8_t*)0x88fe3a782cacb724 = t518;

    // 0x88fe3a782cacb766: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t519;
    *(uint8_t*)0x88fe3a782cacb724 = t519;

    // 0x88fe3a782cacb768: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t520;
    *(uint8_t*)0x88fe3a782cacb724 = t520;

    // 0x88fe3a782cacb76a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t521;
    *(uint8_t*)0x88fe3a782cacb724 = t521;

    // 0x88fe3a782cacb76c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t522;
    *(uint8_t*)0x88fe3a782cacb724 = t522;

    // 0x88fe3a782cacb76e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t523;
    *(uint8_t*)0x88fe3a782cacb724 = t523;

    // 0x88fe3a782cacb770: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t524;
    *(uint8_t*)0x88fe3a782cacb724 = t524;

    // 0x88fe3a782cacb772: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t525;
    *(uint8_t*)0x88fe3a782cacb724 = t525;

    // 0x88fe3a782cacb774: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t526;
    *(uint8_t*)0x88fe3a782cacb724 = t526;

    // 0x88fe3a782cacb776: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t527;
    *(uint8_t*)0x88fe3a782cacb724 = t527;

    // 0x88fe3a782cacb778: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t528;
    *(uint8_t*)0x88fe3a782cacb724 = t528;
```
