# Devirtualized pseudocode — chain driver_140403a78

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140403a78` |
| seed | `0xd5cbdf4b4ed515e7` |
| insns_emulated | `3569` |
| expected_insns | `943` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6d3abc953b816ee6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 6282 |
| stmts after lifting | 2132 |
| constant-only writes before fold | 1027 |
| constant-only writes after fold  | 1027 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 474 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x6d3abc953b815ade
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6d3abc953b816ee8
```

## CSE common sub-expressions

```
    t1 = (v3736 >> 0x25)
    t2 = (0x8 + v3734)
    t3 = (v3745 & v3747)
    t4 = zext<?>(v3764)
    t5 = (v3765 << 0x25)
    t6 = (v3773 | v3749)
    t7 = (v2865 - v3780)
    t8 = (v4709 ^ v4705)
    t9 = (v4711 * v4705)
   t10 = (v4722 >> 0x3c)
   t11 = (v4731 >> 0x20)
   t12 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t13 = (v4740 ^ v4718)
   t14 = (v4767 * v4705)
   t15 = (v4780 ^ v4778)
   t16 = (v4782 * v4778)
   t17 = (v4793 >> 0x3c)
   t18 = (v4802 >> 0x20)
   t19 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
   t20 = (v4811 ^ v4789)
   t21 = (v4818 * v4778)
   t22 = (v4774 ^ v4825)
   t23 = (v4838 ^ v4836)
   t24 = (v4840 * v4836)
   t25 = (v4851 >> 0x3c)
   t26 = (v4860 >> 0x20)
   t27 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t28 = (v4876 ^ v4829)
   t29 = (v4869 ^ v4847)
   t30 = (v4885 * v4836)
   t31 = (v4892 ^ v4825)
   t32 = (v4903 ^ v4896)
   t33 = (v4905 | v4878)
   t34 = concat(0xcb89969bcfeb4b, ((v4957 == 1) ? 0x1 : 0x0))
   t35 = (v4978 ^ v4976)
   t36 = (v4980 * v4976)
   t37 = (v4991 >> 0x3c)
   t38 = (v5000 >> 0x20)
   t39 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t40 = (v5009 ^ v4987)
   t41 = (v5029 * v4976)
   t42 = concat(0x0, (0x1 & ((v4957 == 1) ? 0x1 : 0x0)))
   t43 = (v5036 ^ v4825)
   t44 = concat(0x0, ((v5062 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v5069)
   t46 = zext<?>(v5072)
   t47 = (v5095 ^ v5093)
   t48 = (v5097 * v5093)
   t49 = (v5108 >> 0x3c)
   t50 = (v5117 >> 0x20)
   t51 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t52 = (v5126 ^ v5104)
   t53 = (v5133 * v5093)
   t54 = (v5140 ^ v4825)
   t55 = (v5170 - v5162)
   t56 = (v5180 + v5172)
   t57 = (v5182 * v5080)
   t58 = (v5190 + v5162)
   t59 = (v5227 ^ v5223)
   t60 = (v5229 * v5223)
   t61 = (v5240 >> 0x3c)
   t62 = (v5249 >> 0x20)
   t63 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t64 = (v5258 ^ v5236)
   t65 = (v5274 ^ v5272)
   t66 = (v5276 * v5272)
   t67 = (v5287 >> 0x3c)
   t68 = (v5296 >> 0x20)
   t69 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t70 = (v5265 * v5223)
   t71 = (v5305 ^ v5283)
   t72 = (v5316 * v5272)
   t73 = (v5312 ^ v5323)
   t74 = (v5336 ^ v5334)
   t75 = (v5338 * v5334)
   t76 = (v5349 >> 0x3c)
   t77 = (v5358 >> 0x20)
   t78 = (v5360 >> (zext<64>(extract<7:0>(v5351)) & 0x3f))
   t79 = (v5374 ^ v5327)
   t80 = (v5367 ^ v5345)
   t81 = (v5383 * v5334)
   t82 = (v5390 ^ v5323)
   t83 = (v5401 ^ v5394)
   t84 = (v5432 - v5215)
   t85 = (v5403 | v5376)
   t86 = concat(extract<63:8>(v5047), ((v5451 == 1) ? 0x1 : 0x0))
   t87 = (v5457 ^ v5455)
   t88 = (v5459 * v5455)
   t89 = (v5470 >> 0x3c)
   t90 = (v5479 >> 0x20)
   t91 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
   t92 = (v5488 ^ v5466)
   t93 = (v5495 * v5455)
   t94 = concat(0x0, (0x1 & ((v5451 == 1) ? 0x1 : 0x0)))
   t95 = (v5502 ^ v5323)
   t96 = concat(0x0, ((v5535 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5542)
   t98 = (v5547 ^ v5545)
   t99 = (v5549 * v5545)
  t100 = (v5560 >> 0x3c)
  t101 = (v5569 >> 0x20)
  t102 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
  t103 = zext<?>(v5585)
  t104 = (v5578 ^ v5556)
  t105 = (v5604 * v5545)
  t106 = (v5611 ^ v5323)
  t107 = (v5633 - v5215)
  t108 = (v5635 - v5442)
  t109 = (v5655 ^ v5651)
  t110 = (v5657 * v5651)
  t111 = (v5668 >> 0x3c)
  t112 = (v5677 >> 0x20)
  t113 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
  t114 = (v5693 + v5643)
  t115 = (v5686 ^ v5664)
  t116 = (v5703 * v5651)
  t117 = (v5716 ^ v5714)
  t118 = (v5718 * v5714)
  t119 = (v5729 >> 0x3c)
  t120 = (v5738 >> 0x20)
  t121 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
  t122 = (v5747 ^ v5725)
  t123 = (v5754 * v5714)
  t124 = (v5761 ^ v5710)
  t125 = (v5772 ^ v5765)
  t126 = (v5783 ^ v5781)
  t127 = (v5785 * v5781)
  t128 = (v5796 >> 0x3c)
  t129 = (v5805 >> 0x20)
  t130 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t131 = (v5814 ^ v5792)
  t132 = (v5821 * v5781)
  t133 = (v5828 ^ v5710)
  t134 = (v5841 ^ v5839)
  t135 = (v5843 * v5839)
  t136 = (v5854 >> 0x3c)
  t137 = (v5863 >> 0x20)
  t138 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
  t139 = (v5879 ^ v5832)
  t140 = (v5881 | v5774)
  t141 = (v5872 ^ v5850)
  t142 = (v5895 * v5839)
  t143 = (v5902 ^ v5710)
  t144 = (v5913 ^ v5906)
  t145 = (v5695 * v5586)
  t146 = (v5442 + v5922)
  t147 = (v5939 + v5215)
  t148 = (v5949 - v5941)
  t149 = (v5915 | v5888)
  t150 = concat(0x0, ((v5983 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5989)
  t152 = (v5653 ^ v5999)
  t153 = (v6001 * v5999)
  t154 = (v6012 >> 0x3c)
  t155 = (v6021 >> 0x20)
  t156 = (v6023 >> (zext<64>(extract<7:0>(v6014)) & 0x3f))
  t157 = (v6030 ^ v6008)
  t158 = (v6037 * v5999)
  t159 = (v6044 ^ v5710)
  t160 = (v6055 - v5215)
  t161 = (v6057 - v5442)
  t162 = (v6065 - v5922)
  t163 = (v6073 - v5972)
  t164 = (v6089 + v6081)
  t165 = (v5941 + v2792)
  t166 = (v6099 + v5972)
  t167 = (v6115 + v6107)
  t168 = (v6091 * v5997)
  t169 = (v6117 + v6127)
  t170 = (v6180 - v6171)
  t171 = (v6192 | v5586)
  t172 = (v6206 | v6208)
  t173 = (v6217 * v6210)
  t174 = (v6223 - v6171)
  t175 = (v6171 + v6219)
  t176 = (v6225 - v6219)
  t177 = (v6182 - v6219)
  t178 = (v6233 + v6259)
  t179 = (v6249 - v6259)
  t180 = (v6271 * v6125)
  t181 = (v6279 + v6263)
  t182 = (v6315 & v6178)
  t183 = (v6317 + v6317)
  t184 = (v6332 + v6178)
  t185 = (v6334 - v6324)
  t186 = (v6352 & v6354)
  t187 = (v6342 & v6354)
  t188 = (v6370 >> 0x25)
  t189 = (v6379 >> 0x24)
  t190 = zext<?>(v6388)
  t191 = zext<?>(v6404)
  t192 = (v6344 & v6354)
  t193 = zext<?>(v6428)
  t194 = zext<?>(v6437)
  t195 = (v6438 << 0x25)
  t196 = (v6446 | v6413)
  t197 = (v6460 | v6283)
  t198 = (v6475 | v6199)
  t199 = (v6489 - v6453)
  t200 = (v6482 | v6208)
  t201 = (v6491 * v6499)
  t202 = (v6508 + v6453)
  t203 = (v6531 - v6453)
  t204 = (v6533 * v6499)
  t205 = (v6541 + v6453)
  t206 = (v6564 - v6566)
  t207 = (v6568 * v6499)
  t208 = (v6576 + v6566)
  t209 = (v6702 - v6695)
  t210 = (v6704 * v6499)
  t211 = (v6712 + v6695)
  t212 = (v6210 * v6747)
  t213 = (v6765 - v6773)
  t214 = (v6747 - v6773)
  t215 = (v6773 + v3609)
  t216 = (v6785 - v6801)
  t217 = (v6793 + v6801)
  t218 = (v6805 * v6462)
  t219 = (v6813 + v6821)
  t220 = (v6844 - v6178)
  t221 = (v6846 * v6499)
  t222 = (v6854 + v6178)
  t223 = (v6879 - v6877)
  t224 = (v6881 * v6499)
  t225 = (v6889 + v6877)
  t226 = (v6912 - v6914)
  t227 = (v6916 * v6499)
  t228 = (v6924 + v6914)
  t229 = (v6958 - v6951)
  t230 = (v6968 + v6960)
  t231 = (v6970 * v6499)
  t232 = (v6980 + v6988)
  t233 = (v7011 - v7013)
  t234 = (v7015 * v6499)
  t235 = (v7023 + v7013)
  t236 = (v7079 | v6506)
  t237 = (v7071 * v7083)
  t238 = (v7094 + v7090)
  t239 = (v7096 + v7055)
  t240 = (v7108 - v7104)
  t241 = (v7124 - v7106)
  t242 = (v7126 - v7120)
  t243 = (v7144 + v7142)
  t244 = (v6048 - v7106)
  t245 = (v7146 * v7162)
  t246 = (v7154 - v7120)
  t247 = (v7168 - v7164)
  t248 = (v7184 + v7176)
  t249 = (v7090 + v7059)
  t250 = (v7194 + v7120)
  t251 = (v7202 + v7164)
  t252 = (v7218 + v7210)
  t253 = (v7186 * v7228)
  t254 = (v7220 + v7230)
  t255 = (v7253 + v5144)
  t256 = (v7255 * v7081)
  t257 = (v7269 - v7263)
  t258 = (v7287 + v7285)
  t259 = (v7263 + v7055)
  t260 = (v7299 + v7297)
  t261 = (v7315 + v7307)
  t262 = (v7317 + v7325)
  t263 = (v7398 * v7083)
  t264 = -(v7406)
  t265 = (v7418 + v7410)
  t266 = (v7410 - v7428)
  t267 = (v7440 + v7432)
  t268 = (v7442 * v7162)
  t269 = (v7432 - v7450)
  t270 = (v7462 + v7454)
  t271 = (v7454 - v7472)
  t272 = (v7484 + v7476)
  t273 = (v7486 * v7228)
  t274 = (v7498 + v7406)
  t275 = (v7506 + v7428)
  t276 = (v7514 + v7450)
  t277 = (v7522 + v7472)
  t278 = (v7530 + v7494)
  t279 = (v7546 + v7538)
  t280 = (v7548 + v6131)
  t281 = extract<63:56>(v2048)
  t282 = extract<55:48>(v2048)
  t283 = extract<47:40>(v2048)
  t284 = extract<39:32>(v2048)
  t285 = extract<31:24>(v2048)
  t286 = extract<23:16>(v2048)
  t287 = extract<15:8>(v2048)
  t288 = extract<63:56>(v2050)
  t289 = extract<55:48>(v2050)
  t290 = extract<47:40>(v2050)
  t291 = extract<39:32>(v2050)
  t292 = extract<31:24>(v2050)
  t293 = extract<23:16>(v2050)
  t294 = extract<15:8>(v2050)
  t295 = extract<63:56>(v2054)
  t296 = extract<55:48>(v2054)
  t297 = extract<47:40>(v2054)
  t298 = extract<39:32>(v2054)
  t299 = extract<31:24>(v2054)
  t300 = extract<23:16>(v2054)
  t301 = extract<15:8>(v2054)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2056)
  t310 = extract<55:48>(v2056)
  t311 = extract<47:40>(v2056)
  t312 = extract<39:32>(v2056)
  t313 = extract<31:24>(v2056)
  t314 = extract<23:16>(v2056)
  t315 = extract<15:8>(v2056)
  t316 = extract<63:56>(v2051)
  t317 = extract<55:48>(v2051)
  t318 = extract<47:40>(v2051)
  t319 = extract<39:32>(v2051)
  t320 = extract<31:24>(v2051)
  t321 = extract<23:16>(v2051)
  t322 = extract<15:8>(v2051)
  t323 = extract<63:56>(v2053)
  t324 = extract<55:48>(v2053)
  t325 = extract<47:40>(v2053)
  t326 = extract<39:32>(v2053)
  t327 = extract<31:24>(v2053)
  t328 = extract<23:16>(v2053)
  t329 = extract<15:8>(v2053)
  t330 = extract<63:56>(v2055)
  t331 = extract<55:48>(v2055)
  t332 = extract<47:40>(v2055)
  t333 = extract<39:32>(v2055)
  t334 = extract<31:24>(v2055)
  t335 = extract<23:16>(v2055)
  t336 = extract<15:8>(v2055)
  t337 = extract<63:56>(v2057)
  t338 = extract<55:48>(v2057)
  t339 = extract<47:40>(v2057)
  t340 = extract<39:32>(v2057)
  t341 = extract<31:24>(v2057)
  t342 = extract<23:16>(v2057)
  t343 = extract<15:8>(v2057)
  t344 = extract<63:56>(v2403)
  t345 = extract<55:48>(v2403)
  t346 = extract<47:40>(v2403)
  t347 = extract<39:32>(v2403)
  t348 = extract<31:24>(v2403)
  t349 = extract<23:16>(v2403)
  t350 = extract<15:8>(v2403)
  t351 = extract<63:56>(v2059)
  t352 = extract<55:48>(v2059)
  t353 = extract<47:40>(v2059)
  t354 = extract<39:32>(v2059)
  t355 = extract<31:24>(v2059)
  t356 = extract<23:16>(v2059)
  t357 = extract<15:8>(v2059)
  t358 = extract<63:56>(v2049)
  t359 = extract<55:48>(v2049)
  t360 = extract<47:40>(v2049)
  t361 = extract<39:32>(v2049)
  t362 = extract<31:24>(v2049)
  t363 = extract<23:16>(v2049)
  t364 = extract<15:8>(v2049)
  t365 = extract<63:56>(v2805)
  t366 = extract<55:48>(v2805)
  t367 = extract<47:40>(v2805)
  t368 = extract<39:32>(v2805)
  t369 = extract<31:24>(v2805)
  t370 = extract<23:16>(v2805)
  t371 = extract<15:8>(v2805)
  t372 = extract<63:56>(v2818)
  t373 = extract<55:48>(v2818)
  t374 = extract<47:40>(v2818)
  t375 = extract<39:32>(v2818)
  t376 = extract<31:24>(v2818)
  t377 = extract<23:16>(v2818)
  t378 = extract<15:8>(v2818)
  t379 = extract<63:56>(v2897)
  t380 = extract<55:48>(v2897)
  t381 = extract<47:40>(v2897)
  t382 = extract<39:32>(v2897)
  t383 = extract<31:24>(v2897)
  t384 = extract<23:16>(v2897)
  t385 = extract<15:8>(v2897)
  t386 = extract<63:56>(v2943)
  t387 = extract<55:48>(v2943)
  t388 = extract<47:40>(v2943)
  t389 = extract<39:32>(v2943)
  t390 = extract<31:24>(v2943)
  t391 = extract<23:16>(v2943)
  t392 = extract<15:8>(v2943)
  t393 = extract<63:56>(v2969)
  t394 = extract<55:48>(v2969)
  t395 = extract<47:40>(v2969)
  t396 = extract<39:32>(v2969)
  t397 = extract<31:24>(v2969)
  t398 = extract<23:16>(v2969)
  t399 = extract<15:8>(v2969)
  t400 = extract<63:56>(v2995)
  t401 = extract<55:48>(v2995)
  t402 = extract<47:40>(v2995)
  t403 = extract<39:32>(v2995)
  t404 = extract<31:24>(v2995)
  t405 = extract<23:16>(v2995)
  t406 = extract<15:8>(v2995)
  t407 = extract<63:56>(v3008)
  t408 = extract<55:48>(v3008)
  t409 = extract<47:40>(v3008)
  t410 = extract<39:32>(v3008)
  t411 = extract<31:24>(v3008)
  t412 = extract<23:16>(v3008)
  t413 = extract<15:8>(v3008)
  t414 = extract<63:56>(v3021)
  t415 = extract<55:48>(v3021)
  t416 = extract<47:40>(v3021)
  t417 = extract<39:32>(v3021)
  t418 = extract<31:24>(v3021)
  t419 = extract<23:16>(v3021)
  t420 = extract<15:8>(v3021)
  t421 = extract<63:56>(v3034)
  t422 = extract<55:48>(v3034)
  t423 = extract<47:40>(v3034)
  t424 = extract<39:32>(v3034)
  t425 = extract<31:24>(v3034)
  t426 = extract<23:16>(v3034)
  t427 = extract<15:8>(v3034)
  t428 = extract<63:56>(v3047)
  t429 = extract<55:48>(v3047)
  t430 = extract<47:40>(v3047)
  t431 = extract<39:32>(v3047)
  t432 = extract<31:24>(v3047)
  t433 = extract<23:16>(v3047)
  t434 = extract<15:8>(v3047)
  t435 = extract<63:56>(v3060)
  t436 = extract<55:48>(v3060)
  t437 = extract<47:40>(v3060)
  t438 = extract<39:32>(v3060)
  t439 = extract<31:24>(v3060)
  t440 = extract<23:16>(v3060)
  t441 = extract<15:8>(v3060)
  t442 = extract<63:56>(v3447)
  t443 = extract<55:48>(v3447)
  t444 = extract<47:40>(v3447)
  t445 = extract<39:32>(v3447)
  t446 = extract<31:24>(v3447)
  t447 = extract<23:16>(v3447)
  t448 = extract<15:8>(v3447)
  t449 = (v3749 - 0x8)
  t450 = (extract<31:0>(v3738) + zext<?>(v3758))
  t451 = (v5047 - v5054)
  t452 = (0x1 & ((v4957 == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v5068)
  t454 = (extract<31:0>(v5066) & v5069)
  t455 = extract<63:56>(v5073)
  t456 = extract<55:48>(v5073)
  t457 = extract<47:40>(v5073)
  t458 = extract<39:32>(v5073)
  t459 = extract<31:24>(v5072)
  t460 = extract<23:16>(v5072)
  t461 = extract<15:8>(v5072)
  t462 = extract<63:56>(v5144)
  t463 = extract<55:48>(v5144)
  t464 = extract<47:40>(v5144)
  t465 = extract<39:32>(v5144)
  t466 = extract<31:24>(v5144)
  t467 = extract<23:16>(v5144)
  t468 = extract<15:8>(v5144)
  t469 = (v5513 - v5520)
  t470 = (0x1 & ((v5451 == 1) ? 0x1 : 0x0))
  t471 = zext<?>(v5541)
  t472 = (extract<31:0>(v5539) & v5542)
  t473 = extract<63:56>(v5586)
  t474 = extract<55:48>(v5586)
  t475 = extract<47:40>(v5586)
  t476 = extract<39:32>(v5586)
  t477 = extract<31:24>(v5585)
  t478 = extract<23:16>(v5585)
  t479 = extract<15:8>(v5585)
  t480 = extract<63:56>(v5615)
  t481 = extract<55:48>(v5615)
  t482 = extract<47:40>(v5615)
  t483 = extract<39:32>(v5615)
  t484 = extract<31:24>(v5615)
  t485 = extract<23:16>(v5615)
  t486 = extract<15:8>(v5615)
  t487 = (extract<31:0>(v5987) & 0x1)
  t488 = extract<63:56>(v6131)
  t489 = extract<55:48>(v6131)
  t490 = extract<47:40>(v6131)
  t491 = extract<39:32>(v6131)
  t492 = extract<31:24>(v6131)
  t493 = extract<23:16>(v6131)
  t494 = extract<15:8>(v6131)
  t495 = extract<63:56>(v6139)
  t496 = extract<55:48>(v6139)
  t497 = extract<47:40>(v6139)
  t498 = extract<39:32>(v6139)
  t499 = extract<31:24>(v6139)
  t500 = extract<23:16>(v6139)
  t501 = extract<15:8>(v6139)
  t502 = extract<63:56>(v6285)
  t503 = extract<55:48>(v6285)
  t504 = extract<47:40>(v6285)
  t505 = extract<39:32>(v6285)
  t506 = extract<31:24>(v6285)
  t507 = extract<23:16>(v6285)
  t508 = extract<15:8>(v6285)
  t509 = (extract<31:0>(v6381) & 0x61bd6ef)
  t510 = (v6363 - v6356)
  t511 = (extract<31:0>(v6372) + zext<?>(v6398))
  t512 = (v6363 - v6413)
  t513 = (v6404 - (v6388 + zext<?>(v6422)))
  t514 = (v6428 + 0x30deb77)
  t515 = extract<63:56>(v6283)
  t516 = extract<55:48>(v6283)
  t517 = extract<47:40>(v6283)
  t518 = extract<39:32>(v6283)
  t519 = extract<31:24>(v5989)
  t520 = extract<23:16>(v5989)
  t521 = extract<15:8>(v5989)
  t522 = extract<63:56>(v6512)
  t523 = extract<55:48>(v6512)
  t524 = extract<47:40>(v6512)
  t525 = extract<39:32>(v6512)
  t526 = extract<31:24>(v6512)
  t527 = extract<23:16>(v6512)
  t528 = extract<15:8>(v6512)
  t529 = extract<63:56>(v6545)
  t530 = extract<55:48>(v6545)
  t531 = extract<47:40>(v6545)
  t532 = extract<39:32>(v6545)
  t533 = extract<31:24>(v6545)
  t534 = extract<23:16>(v6545)
  t535 = extract<15:8>(v6545)
  t536 = extract<63:56>(v6580)
  t537 = extract<55:48>(v6580)
  t538 = extract<47:40>(v6580)
  t539 = extract<39:32>(v6580)
  t540 = extract<31:24>(v6580)
  t541 = extract<23:16>(v6580)
  t542 = extract<15:8>(v6580)
  t543 = extract<63:56>(v6716)
  t544 = extract<55:48>(v6716)
  t545 = extract<47:40>(v6716)
  t546 = extract<39:32>(v6716)
  t547 = extract<31:24>(v6716)
  t548 = extract<23:16>(v6716)
  t549 = extract<15:8>(v6716)
  t550 = extract<63:56>(v6825)
  t551 = extract<55:48>(v6825)
  t552 = extract<47:40>(v6825)
  t553 = extract<39:32>(v6825)
  t554 = extract<31:24>(v6825)
  t555 = extract<23:16>(v6825)
  t556 = extract<15:8>(v6825)
  t557 = extract<63:56>(v6858)
  t558 = extract<55:48>(v6858)
  t559 = extract<47:40>(v6858)
  t560 = extract<39:32>(v6858)
  t561 = extract<31:24>(v6858)
  t562 = extract<23:16>(v6858)
  t563 = extract<15:8>(v6858)
  t564 = extract<63:56>(v6893)
  t565 = extract<55:48>(v6893)
  t566 = extract<47:40>(v6893)
  t567 = extract<39:32>(v6893)
  t568 = extract<31:24>(v6893)
  t569 = extract<23:16>(v6893)
  t570 = extract<15:8>(v6893)
  t571 = extract<63:56>(v6928)
  t572 = extract<55:48>(v6928)
  t573 = extract<47:40>(v6928)
  t574 = extract<39:32>(v6928)
  t575 = extract<31:24>(v6928)
  t576 = extract<23:16>(v6928)
  t577 = extract<15:8>(v6928)
  t578 = extract<63:56>(v6992)
  t579 = extract<55:48>(v6992)
  t580 = extract<47:40>(v6992)
  t581 = extract<39:32>(v6992)
  t582 = extract<31:24>(v6992)
  t583 = extract<23:16>(v6992)
  t584 = extract<15:8>(v6992)
  t585 = extract<63:56>(v7027)
  t586 = extract<55:48>(v7027)
  t587 = extract<47:40>(v7027)
  t588 = extract<39:32>(v7027)
  t589 = extract<31:24>(v7027)
  t590 = extract<23:16>(v7027)
  t591 = extract<15:8>(v7027)
  t592 = extract<63:56>(v7234)
  t593 = extract<55:48>(v7234)
  t594 = extract<47:40>(v7234)
  t595 = extract<39:32>(v7234)
  t596 = extract<31:24>(v7234)
  t597 = extract<23:16>(v7234)
  t598 = extract<15:8>(v7234)
  t599 = extract<63:56>(v7329)
  t600 = extract<55:48>(v7329)
  t601 = extract<47:40>(v7329)
  t602 = extract<39:32>(v7329)
  t603 = extract<31:24>(v7329)
  t604 = extract<23:16>(v7329)
  t605 = extract<15:8>(v7329)
  t606 = extract<7:0>(v7624)
  t607 = (0x2 * extract<7:0>(v7624))
  t608 = (0x3 * extract<7:0>(v7624))
  t609 = (0x4 * extract<7:0>(v7624))
  t610 = (0x5 * extract<7:0>(v7624))
  t611 = (0x6 * extract<7:0>(v7624))
  t612 = (0x7 * extract<7:0>(v7624))
  t613 = (0x8 * extract<7:0>(v7624))
  t614 = (0x9 * extract<7:0>(v7624))
  t615 = (0xa * extract<7:0>(v7624))
  t616 = (0xb * extract<7:0>(v7624))
  t617 = (0xc * extract<7:0>(v7624))
  t618 = (0xd * extract<7:0>(v7624))
  t619 = (0xe * extract<7:0>(v7624))
  t620 = (0xf * extract<7:0>(v7624))
  t621 = (0x10 * extract<7:0>(v7624))
  t622 = (0x11 * extract<7:0>(v7624))
  t623 = (0x12 * extract<7:0>(v7624))
  t624 = (0x13 * extract<7:0>(v7624))
  t625 = (0x14 * extract<7:0>(v7624))
  t626 = (0x15 * extract<7:0>(v7624))
  t627 = (0x16 * extract<7:0>(v7624))
  t628 = (0x17 * extract<7:0>(v7624))
  t629 = (0x18 * extract<7:0>(v7624))
  t630 = (0x19 * extract<7:0>(v7624))
  t631 = (0x1a * extract<7:0>(v7624))
  t632 = (0x1b * extract<7:0>(v7624))
  t633 = (0x1c * extract<7:0>(v7624))
  t634 = (0x1d * extract<7:0>(v7624))
  t635 = (0x1e * extract<7:0>(v7624))
  t636 = (0x1f * extract<7:0>(v7624))
  t637 = (0x20 * extract<7:0>(v7624))
  t638 = (0x21 * extract<7:0>(v7624))
  t639 = (0x22 * extract<7:0>(v7624))
  t640 = (0x23 * extract<7:0>(v7624))
  t641 = (0x24 * extract<7:0>(v7624))
  t642 = (0x25 * extract<7:0>(v7624))
  t643 = (0x26 * extract<7:0>(v7624))
  t644 = (0x27 * extract<7:0>(v7624))
  t645 = (0x28 * extract<7:0>(v7624))
  t646 = (0x29 * extract<7:0>(v7624))
  t647 = (0x2a * extract<7:0>(v7624))
  t648 = (0x2b * extract<7:0>(v7624))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a75a19: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14268964f: mov rbp, rsp
    rbp = v2770;

    // 0x142689659: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142689661: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14268966d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14268967b: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142689683: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1426896b3: mov rax, rdi
    rax = v2865;

    // 0x1426896b9: mov rdx, rax
    rdx = v2869;

    // 0x1426896cc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1426896d5: imul r9, r14
    r9 = v2889;

    // 0x1426896df: mov r9, r12
    r9 = v2673;

    // 0x1426896e9: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1426896f5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142689701: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142689710: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14268971c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14268972b: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14268973a: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x142689746: mov r12, qword ptr [r12 + 0x150]
    r12 = v2403;

    // 0x142689755: mov r15, qword ptr [r9 + 0x158]
    r15 = v2059;

    // 0x142689760: mov r9, qword ptr [r9 + 0x170]
    r9 = v2049;

    // 0x142689786: mov r9, rax
    r9 = v2869;

    // 0x142689799: imul r10, r14
    r10 = v3107;

    // 0x1426897be: mov r9, rax
    r9 = v2869;

    // 0x1426897d1: imul r10, r14
    r10 = v3169;

    // 0x1426897f6: mov r9, rax
    r9 = v2869;

    // 0x142689809: imul r10, r14
    r10 = v3231;

    // 0x14268982e: mov r8, rax
    r8 = v2869;

    // 0x142689841: imul r9, r14
    r9 = v3293;

    // 0x142689866: mov r8, rax
    r8 = v2869;

    // 0x142689879: imul r9, r14
    r9 = v3355;

    // 0x14268989e: mov r8, rax
    r8 = v2869;

    // 0x1426898b1: imul r9, r14
    r9 = v3417;

    // 0x1426898c5: mov rcx, qword ptr [rbp - 8]
    rcx = v3021;

    // 0x1426898da: mov rsi, rax
    rsi = v2869;

    // 0x1426898ed: imul r8, r14
    r8 = v3481;

    // 0x142689955: imul rdx, r14
    rdx = v3601;

    // 0x14268997e: mov rdx, rdi
    rdx = v2865;

    // 0x142689981: mov r15, qword ptr [rbp - 0x60]
    r15 = v2956;

    // 0x142689988: mov r8, rdx
    r8 = v3652;

    // 0x14268999b: imul r9, r14
    r9 = v3672;

    // 0x1426899b3: mov rcx, r15
    rcx = v3650;

    // 0x1426899bd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3060;

    // 0x1426899c1: mov rsi, rcx
    rsi = v3734;

    // 0x1426899c4: shr rsi, 0x25
    rsi = t1;

    // 0x1426899c8: lea r8, [rcx + 8]
    r8 = t2;

    // 0x1426899d6: and r8, rcx
    r8 = t3;

    // 0x1426899dd: adc esi, 0
    rsi = t4;

    // 0x1426899e0: shl rsi, 0x25
    rsi = t5;

    // 0x1426899e4: or rsi, r8
    rsi = t6;

    // 0x1426899e7: sub rdi, rsi
    rdi = t7;

    // 0x1426899ea: imul rdi, r14
    rdi = v3787;

    // 0x1426899ee: mov rcx, qword ptr [rdi + rsi]
    rcx = v3609;

    // 0x142689a06: mov rsi, rdx
    rsi = v3652;

    // 0x142689a19: imul r8, r14
    r8 = v3833;

    // 0x142689a40: imul rsi, r14
    rsi = v3880;

    // 0x142689a67: imul rdx, r14
    rdx = v3927;

    // 0x142689a88: mov rax, qword ptr [rax + rcx]
    rax = v3609;

    // 0x142689a9d: mov r9, rbx
    r9 = v2835;

    // 0x142689abd: imul r8, rsi
    r8 = v4013;

    // 0x142689ac1: mov r12, rsi
    r12 = v3956;

    // 0x142689ac8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2982;

    // 0x142689acc: mov rcx, rdi
    rcx = v4054;

    // 0x142689add: mov rax, rcx
    rax = v4058;

    // 0x142689ae3: mov rsi, rax
    rsi = v4069;

    // 0x142689b18: add rax, rsi
    rax = v4074;

    // 0x142689b2a: add rsi, rsi
    rsi = v4139;

    // 0x142689b37: lea rdi, [rax + r8]
    rdi = v4154;

    // 0x142689b3b: mov r9, rdi
    r9 = v4156;

    // 0x142689b3e: sub rdi, rsi
    rdi = v4156;

    // 0x142689b41: mov rsi, rax
    rsi = v4121;

    // 0x142689b7e: mov rsi, rdx
    rsi = v4268;

    // 0x142689b88: mov rax, qword ptr [rbp - 0x70]
    rax = v3715;

    // 0x142689baf: imul rdx, r12
    rdx = v4326;

    // 0x142689bc0: mov rax, qword ptr [rbp - 8]
    rax = v3960;

    // 0x142689bc4: mov r8, rax
    r8 = v4348;

    // 0x142689bce: mov rcx, r8
    rcx = v4359;

    // 0x142689bd5: mov r15, r8
    r15 = v4359;

    // 0x142689be9: mov rbx, rax
    rbx = v4348;

    // 0x142689bf3: mov rcx, rbx
    rcx = v4399;

    // 0x142689bfa: mov rsi, rbx
    rsi = v4399;

    // 0x142689c1c: mov r9, rax
    r9 = v4348;

    // 0x142689c26: mov rcx, r9
    rcx = v4461;

    // 0x142689c2d: mov rdx, r9
    rdx = v4461;

    // 0x142689c4b: mov r9, rax
    r9 = v4348;

    // 0x142689c55: mov rcx, r9
    rcx = v4519;

    // 0x142689c5c: mov rbx, r9
    rbx = v4519;

    // 0x142689cbc: mov rcx, rax
    rcx = v4637;

    // 0x142689cc3: mov rbx, rax
    rbx = v4637;

    // 0x142689ce9: mov rbx, rcx
    rbx = v4701;

    // 0x142689cf6: mov r13, qword ptr [rbp - 0x20]
    r13 = v3060;

    // 0x142689cfa: mov rsi, r13
    rsi = v4707;

    // 0x142689cfd: xor rsi, rax
    rsi = t8;

    // 0x142689d00: imul rsi, rax
    rsi = t9;

    // 0x142689d04: mov rcx, rsi
    rcx = v4718;

    // 0x142689d07: shr rcx, 0x3c
    rcx = t10;

    // 0x142689d0b: mov r9, rsi
    r9 = v4718;

    // 0x142689d0e: shr r9, 0x20
    r9 = t11;

    // 0x142689d12: shr r9, cl
    r9 = t12;

    // 0x142689d18: mov r15, rbx
    r15 = v4747;

    // 0x142689d22: xor r9, rsi
    r9 = t13;

    // 0x142689d25: imul r9, rax
    r9 = t14;

    // 0x142689d33: mov r8, r13
    r8 = v4707;

    // 0x142689d36: xor r8, rax
    r8 = t15;

    // 0x142689d39: imul r8, rax
    r8 = t16;

    // 0x142689d3d: mov rcx, r8
    rcx = v4789;

    // 0x142689d40: shr rcx, 0x3c
    rcx = t17;

    // 0x142689d44: mov rsi, r8
    rsi = v4789;

    // 0x142689d47: shr rsi, 0x20
    rsi = t18;

    // 0x142689d4b: shr rsi, cl
    rsi = t19;

    // 0x142689d4e: xor rsi, r8
    rsi = t20;

    // 0x142689d51: imul rsi, rax
    rsi = t21;

    // 0x142689d55: xor r9, rsi
    r9 = t22;

    // 0x142689d62: mov r8, r13
    r8 = v4707;

    // 0x142689d65: xor r8, rax
    r8 = t23;

    // 0x142689d68: imul r8, rax
    r8 = t24;

    // 0x142689d6c: mov rcx, r8
    rcx = v4847;

    // 0x142689d6f: shr rcx, 0x3c
    rcx = t25;

    // 0x142689d73: mov rbx, r8
    rbx = v4847;

    // 0x142689d76: shr rbx, 0x20
    rbx = t26;

    // 0x142689d7a: shr rbx, cl
    rbx = t27;

    // 0x142689d87: xor rcx, r9
    rcx = t28;

    // 0x142689d8a: xor rbx, r8
    rbx = t29;

    // 0x142689d8d: imul rbx, rax
    rbx = t30;

    // 0x142689d91: xor rbx, rsi
    rbx = t31;

    // 0x142689d9e: xor rax, rbx
    rax = t32;

    // 0x142689da5: mov r15, qword ptr [rbp - 0x28]
    r15 = v2835;

    // 0x142689dbd: sub r8, rdx
    r8 = v4938;

    // 0x142689dc0: imul r8, r9
    r8 = v4940;

    // 0x142689dc4: or rax, rcx
    rax = t33;

    // 0x142689dd1: mov rax, qword ptr [rax + r11]
    rax = v3609;

    // 0x142689ddc: sete al
    rax = t34;

    // 0x142689de9: mov r11, r13
    r11 = v4707;

    // 0x142689dec: xor r11, r9
    r11 = t35;

    // 0x142689def: imul r11, r9
    r11 = t36;

    // 0x142689df3: mov rcx, r11
    rcx = v4987;

    // 0x142689df6: shr rcx, 0x3c
    rcx = t37;

    // 0x142689dfa: mov rbx, r11
    rbx = v4987;

    // 0x142689dfd: shr rbx, 0x20
    rbx = t38;

    // 0x142689e01: shr rbx, cl
    rbx = t39;

    // 0x142689e12: xor rbx, r11
    rbx = t40;

    // 0x142689e15: imul rbx, r9
    rbx = t41;

    // 0x142689e19: and r14b, al
    r14 = t42;

    // 0x142689e1c: xor rbx, rsi
    rbx = t43;

    // 0x142689e31: sete cl
    rcx = t44;

    // 0x142689e34: movzx eax, r14b
    rax = t45;

    // 0x142689e38: and ecx, eax
    rcx = t46;

    // 0x142689e3a: mov r9, rcx
    r9 = v5073;

    // 0x142689e4e: mov rdi, r13
    rdi = v4707;

    // 0x142689e51: xor rdi, rax
    rdi = t47;

    // 0x142689e54: imul rdi, rax
    rdi = t48;

    // 0x142689e58: mov rcx, rdi
    rcx = v5104;

    // 0x142689e5b: shr rcx, 0x3c
    rcx = t49;

    // 0x142689e5f: mov r10, rdi
    r10 = v5104;

    // 0x142689e62: shr r10, 0x20
    r10 = t50;

    // 0x142689e66: shr r10, cl
    r10 = t51;

    // 0x142689e69: xor r10, rdi
    r10 = t52;

    // 0x142689e6c: imul r10, rax
    r10 = t53;

    // 0x142689e70: xor r10, rsi
    r10 = t54;

    // 0x142689e7a: add r8, rdx
    r8 = v4948;

    // 0x142689e7d: mov rax, r10
    rax = v5144;

    // 0x142689e80: sub rax, r8
    rax = t55;

    // 0x142689e8d: add r12, rax
    r12 = t56;

    // 0x142689e90: imul r12, r9
    r12 = t57;

    // 0x142689ea3: mov r13, r15
    r13 = v4916;

    // 0x142689ea9: add r12, r8
    r12 = t58;

    // 0x142689eb6: mov r10, qword ptr [rbp - 0x40]
    r10 = v3047;

    // 0x142689eba: mov rdx, r10
    rdx = v5225;

    // 0x142689ebd: xor rdx, rdi
    rdx = t59;

    // 0x142689ec0: imul rdx, rdi
    rdx = t60;

    // 0x142689ec4: mov rcx, rdx
    rcx = v5236;

    // 0x142689ec7: shr rcx, 0x3c
    rcx = t61;

    // 0x142689ecb: mov rsi, rdx
    rsi = v5236;

    // 0x142689ece: shr rsi, 0x20
    rsi = t62;

    // 0x142689ed2: shr rsi, cl
    rsi = t63;

    // 0x142689ed5: xor rsi, rdx
    rsi = t64;

    // 0x142689ee2: mov r9, r10
    r9 = v5225;

    // 0x142689ee5: xor r9, r8
    r9 = t65;

    // 0x142689ee8: imul r9, r8
    r9 = t66;

    // 0x142689eec: mov rcx, r9
    rcx = v5283;

    // 0x142689eef: shr rcx, 0x3c
    rcx = t67;

    // 0x142689ef3: mov rdx, r9
    rdx = v5283;

    // 0x142689ef6: shr rdx, 0x20
    rdx = t68;

    // 0x142689efa: shr rdx, cl
    rdx = t69;

    // 0x142689efd: imul rsi, rdi
    rsi = t70;

    // 0x142689f01: xor rdx, r9
    rdx = t71;

    // 0x142689f04: imul rdx, r8
    rdx = t72;

    // 0x142689f08: xor rsi, rdx
    rsi = t73;

    // 0x142689f15: mov r8, r10
    r8 = v5225;

    // 0x142689f18: xor r8, rdi
    r8 = t74;

    // 0x142689f1b: imul r8, rdi
    r8 = t75;

    // 0x142689f1f: mov rcx, r8
    rcx = v5345;

    // 0x142689f22: shr rcx, 0x3c
    rcx = t76;

    // 0x142689f26: mov r9, r8
    r9 = v5345;

    // 0x142689f29: shr r9, 0x20
    r9 = t77;

    // 0x142689f2d: shr r9, cl
    r9 = t78;

    // 0x142689f3a: xor rcx, rsi
    rcx = t79;

    // 0x142689f3d: xor r9, r8
    r9 = t80;

    // 0x142689f40: imul r9, rdi
    r9 = t81;

    // 0x142689f44: xor r9, rdx
    r9 = t82;

    // 0x142689f51: xor rsi, r9
    rsi = t83;

    // 0x142689f6b: sub r15, r12
    r15 = t84;

    // 0x142689f6e: imul r15, rdi
    r15 = v5434;

    // 0x142689f72: or rsi, rcx
    rsi = t85;

    // 0x142689f75: sete bl
    rbx = t86;

    // 0x142689f82: mov rdi, r10
    rdi = v5225;

    // 0x142689f85: xor rdi, rsi
    rdi = t87;

    // 0x142689f88: imul rdi, rsi
    rdi = t88;

    // 0x142689f8c: mov rcx, rdi
    rcx = v5466;

    // 0x142689f8f: shr rcx, 0x3c
    rcx = t89;

    // 0x142689f93: mov r8, rdi
    r8 = v5466;

    // 0x142689f96: shr r8, 0x20
    r8 = t90;

    // 0x142689f9a: shr r8, cl
    r8 = t91;

    // 0x142689f9d: xor r8, rdi
    r8 = t92;

    // 0x142689fa0: imul r8, rsi
    r8 = t93;

    // 0x142689fa4: and al, bl
    rax = t94;

    // 0x142689fa6: xor r8, rdx
    r8 = t95;

    // 0x142689fb8: sete sil
    rsi = t96;

    // 0x142689fbc: mov r8, rsi
    r8 = v5537;

    // 0x142689fbf: movzx eax, al
    rax = t97;

    // 0x142689fcc: mov rdi, r10
    rdi = v5225;

    // 0x142689fcf: xor rdi, rsi
    rdi = t98;

    // 0x142689fd2: imul rdi, rsi
    rdi = t99;

    // 0x142689fd6: mov rcx, rdi
    rcx = v5556;

    // 0x142689fd9: shr rcx, 0x3c
    rcx = t100;

    // 0x142689fdd: mov r9, rdi
    r9 = v5556;

    // 0x142689fe0: shr r9, 0x20
    r9 = t101;

    // 0x142689fe4: shr r9, cl
    r9 = t102;

    // 0x142689fe7: and r8d, eax
    r8 = t103;

    // 0x142689fee: xor r9, rdi
    r9 = t104;

    // 0x142689ff1: imul r9, rsi
    r9 = t105;

    // 0x142689ff5: xor r9, rdx
    r9 = t106;

    // 0x142689fff: mov rax, r9
    rax = v5615;

    // 0x14268a002: sub rax, r12
    rax = t107;

    // 0x14268a005: sub rax, r15
    rax = t108;

    // 0x14268a012: mov r11, qword ptr [rbp - 0x50]
    r11 = v2897;

    // 0x14268a016: mov rdi, r11
    rdi = v5653;

    // 0x14268a019: xor rdi, rdx
    rdi = t109;

    // 0x14268a01c: imul rdi, rdx
    rdi = t110;

    // 0x14268a020: mov rcx, rdi
    rcx = v5664;

    // 0x14268a023: shr rcx, 0x3c
    rcx = t111;

    // 0x14268a027: mov rsi, rdi
    rsi = v5664;

    // 0x14268a02a: shr rsi, 0x20
    rsi = t112;

    // 0x14268a02e: shr rsi, cl
    rsi = t113;

    // 0x14268a03b: add r9, rax
    r9 = t114;

    // 0x14268a03e: xor rsi, rdi
    rsi = t115;

    // 0x14268a041: imul rsi, rdx
    rsi = t116;

    // 0x14268a04f: mov rdx, r11
    rdx = v5653;

    // 0x14268a052: xor rdx, rax
    rdx = t117;

    // 0x14268a055: imul rdx, rax
    rdx = t118;

    // 0x14268a059: mov rcx, rdx
    rcx = v5725;

    // 0x14268a05c: shr rcx, 0x3c
    rcx = t119;

    // 0x14268a060: mov rdi, rdx
    rdi = v5725;

    // 0x14268a063: shr rdi, 0x20
    rdi = t120;

    // 0x14268a067: shr rdi, cl
    rdi = t121;

    // 0x14268a06a: xor rdi, rdx
    rdi = t122;

    // 0x14268a06d: imul rdi, rax
    rdi = t123;

    // 0x14268a071: xor rdi, rsi
    rdi = t124;

    // 0x14268a07e: xor rax, rdi
    rax = t125;

    // 0x14268a08b: mov rbx, r11
    rbx = v5653;

    // 0x14268a08e: xor rbx, rdi
    rbx = t126;

    // 0x14268a091: imul rbx, rdi
    rbx = t127;

    // 0x14268a095: mov rcx, rbx
    rcx = v5792;

    // 0x14268a098: shr rcx, 0x3c
    rcx = t128;

    // 0x14268a09c: mov rdx, rbx
    rdx = v5792;

    // 0x14268a09f: shr rdx, 0x20
    rdx = t129;

    // 0x14268a0a3: shr rdx, cl
    rdx = t130;

    // 0x14268a0a6: xor rdx, rbx
    rdx = t131;

    // 0x14268a0a9: imul rdx, rdi
    rdx = t132;

    // 0x14268a0ad: xor rdx, rsi
    rdx = t133;

    // 0x14268a0ba: mov rbx, r11
    rbx = v5653;

    // 0x14268a0bd: xor rbx, rdi
    rbx = t134;

    // 0x14268a0c0: imul rbx, rdi
    rbx = t135;

    // 0x14268a0c4: mov rcx, rbx
    rcx = v5850;

    // 0x14268a0c7: shr rcx, 0x3c
    rcx = t136;

    // 0x14268a0cb: mov r14, rbx
    r14 = v5850;

    // 0x14268a0ce: shr r14, 0x20
    r14 = t137;

    // 0x14268a0d2: shr r14, cl
    r14 = t138;

    // 0x14268a0df: xor rcx, rdx
    rcx = t139;

    // 0x14268a0e2: or rcx, rax
    rcx = t140;

    // 0x14268a0e5: xor r14, rbx
    r14 = t141;

    // 0x14268a0e8: imul r14, rdi
    r14 = t142;

    // 0x14268a0ec: xor r14, rsi
    r14 = t143;

    // 0x14268a0f9: xor rdi, r14
    rdi = t144;

    // 0x14268a0fc: imul r9, r8
    r9 = t145;

    // 0x14268a100: mov r8, qword ptr [rbp - 0x10]
    r8 = v3956;

    // 0x14268a107: mov r10, r13
    r10 = v5211;

    // 0x14268a10d: lea rax, [r15 + r9]
    rax = t146;

    // 0x14268a111: add rax, r12
    rax = t147;

    // 0x14268a11e: sub rdx, rax
    rdx = t148;

    // 0x14268a128: imul rdx, rbx
    rdx = v5951;

    // 0x14268a12c: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14268a133: or rdi, rcx
    rdi = t149;

    // 0x14268a13b: sete cl
    rcx = t150;

    // 0x14268a13e: and ecx, r8d
    rcx = t151;

    // 0x14268a141: mov rbx, rcx
    rbx = v5990;

    // 0x14268a14e: xor r11, r14
    r11 = t152;

    // 0x14268a151: imul r11, r14
    r11 = t153;

    // 0x14268a155: mov rcx, r11
    rcx = v6008;

    // 0x14268a158: shr rcx, 0x3c
    rcx = t154;

    // 0x14268a15c: mov r8, r11
    r8 = v6008;

    // 0x14268a15f: shr r8, 0x20
    r8 = t155;

    // 0x14268a163: shr r8, cl
    r8 = t156;

    // 0x14268a166: xor r8, r11
    r8 = t157;

    // 0x14268a169: imul r8, r14
    r8 = t158;

    // 0x14268a16d: xor r8, rsi
    r8 = t159;

    // 0x14268a170: mov rcx, r8
    rcx = v6048;

    // 0x14268a173: sub rcx, r12
    rcx = t160;

    // 0x14268a176: sub rcx, r15
    rcx = t161;

    // 0x14268a179: sub rcx, r9
    rcx = t162;

    // 0x14268a17c: sub rcx, rdx
    rcx = t163;

    // 0x14268a189: add rsi, rcx
    rsi = t164;

    // 0x14268a18c: add rax, qword ptr [rbp - 0x80]
    rax = t165;

    // 0x14268a190: add rax, rdx
    rax = t166;

    // 0x14268a19d: add rcx, rax
    rcx = t167;

    // 0x14268a1a0: mov r14, rbx
    r14 = v5997;

    // 0x14268a1a3: imul rsi, rbx
    rsi = t168;

    // 0x14268a1a7: add rcx, rsi
    rcx = t169;

    // 0x14268a1aa: mov r15, rcx
    r15 = v6131;

    // 0x14268a1ba: mov rsi, qword ptr [rbp - 8]
    rsi = v3960;

    // 0x14268a1c1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2805;

    // 0x14268a1c8: mov rdx, rdi
    rdx = v6178;

    // 0x14268a1cb: sub rdx, rsi
    rdx = t170;

    // 0x14268a1ce: mov rax, qword ptr [rbp - 0x48]
    rax = v4920;

    // 0x14268a1d6: or rax, qword ptr [rbp - 0x30]
    rax = t171;

    // 0x14268a1da: mov rcx, rax
    rcx = v6199;

    // 0x14268a1dd: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5073;

    // 0x14268a1e4: or rcx, rbx
    rcx = t172;

    // 0x14268a1e7: mov r9, rdx
    r9 = v6182;

    // 0x14268a1ea: imul r9, rcx
    r9 = t173;

    // 0x14268a1ee: mov r11, qword ptr [rbp - 0x68]
    r11 = v2943;

    // 0x14268a1f2: sub r11, rsi
    r11 = t174;

    // 0x14268a1f5: add rsi, r9
    rsi = t175;

    // 0x14268a1f8: sub r11, r9
    r11 = t176;

    // 0x14268a1fb: sub rdx, r9
    rdx = t177;

    // 0x14268a1fe: mov r10, qword ptr [rbp - 0x18]
    r10 = v5959;

    // 0x14268a202: imul r11, r10
    r11 = v6241;

    // 0x14268a206: add rsi, r11
    rsi = t178;

    // 0x14268a209: sub rdx, r11
    rdx = t179;

    // 0x14268a20c: imul rdx, r14
    rdx = t180;

    // 0x14268a210: mov r12, r14
    r12 = v6125;

    // 0x14268a213: add rdx, rsi
    rdx = t181;

    // 0x14268a228: and rdx, rdi
    rdx = t182;

    // 0x14268a22b: add rdx, rdx
    rdx = t183;

    // 0x14268a238: add rsi, rdi
    rsi = t184;

    // 0x14268a23b: mov r9, rsi
    r9 = v6334;

    // 0x14268a23e: sub rsi, rdx
    rsi = t185;

    // 0x14268a241: mov r11, rdi
    r11 = v6178;

    // 0x14268a24e: and r11, r15
    r11 = t186;

    // 0x14268a251: and r9, r15
    r9 = t187;

    // 0x14268a254: mov rdx, rdi
    rdx = v6178;

    // 0x14268a257: shr rdx, 0x25
    rdx = t188;

    // 0x14268a25b: mov r14, rdi
    r14 = v6178;

    // 0x14268a25e: shr r14, 0x24
    r14 = t189;

    // 0x14268a262: and r14d, 0x61bd6ef
    r14 = t190;

    // 0x14268a26c: adc edx, 0
    rdx = t191;

    // 0x14268a26f: and rsi, r15
    rsi = t192;

    // 0x14268a275: sbb edx, r14d
    rdx = t193;

    // 0x14268a278: add edx, 0x30deb77
    rdx = t194;

    // 0x14268a27e: shl rdx, 0x25
    rdx = t195;

    // 0x14268a282: or rdx, rsi
    rdx = t196;

    // 0x14268a285: mov rsi, r10
    rsi = v6257;

    // 0x14268a288: mov r10, r12
    r10 = v6283;

    // 0x14268a292: or rsi, r12
    rsi = t197;

    // 0x14268a295: or rsi, rax
    rsi = t198;

    // 0x14268a298: mov rax, qword ptr [rbp - 0x78]
    rax = v2818;

    // 0x14268a29c: sub rax, rdx
    rax = t199;

    // 0x14268a29f: or rsi, rbx
    rsi = t200;

    // 0x14268a2a2: mov r12, rbx
    r12 = v6208;

    // 0x14268a2a5: imul rax, rsi
    rax = t201;

    // 0x14268a2a9: add rax, rdx
    rax = t202;

    // 0x14268a2b0: mov rax, qword ptr [rbp - 0x50]
    rax = v2897;

    // 0x14268a2b4: sub rax, rdx
    rax = t203;

    // 0x14268a2b7: imul rax, rsi
    rax = t204;

    // 0x14268a2bb: add rax, rdx
    rax = t205;

    // 0x14268a2c2: mov rax, qword ptr [rbp - 0x68]
    rax = v2943;

    // 0x14268a2c6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3799;

    // 0x14268a2cd: sub rax, rdx
    rax = t206;

    // 0x14268a2d0: imul rax, rsi
    rax = t207;

    // 0x14268a2d4: add rax, rdx
    rax = t208;

    // 0x14268a2de: mov rbx, qword ptr [rbp - 8]
    rbx = v3960;

    // 0x14268a2e2: mov rax, rbx
    rax = v6599;

    // 0x14268a308: mov rax, rbx
    rax = v6599;

    // 0x14268a31e: mov rax, qword ptr [rbp - 0x110]
    rax = v2969;

    // 0x14268a325: sub rax, r14
    rax = t209;

    // 0x14268a328: imul rax, rsi
    rax = t210;

    // 0x14268a32c: add rax, r14
    rax = t211;

    // 0x14268a336: mov rax, qword ptr [rbp - 0x58]
    rax = v2982;

    // 0x14268a34e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3552;

    // 0x14268a363: imul rcx, rax
    rcx = t212;

    // 0x14268a367: sub rdx, rcx
    rdx = t213;

    // 0x14268a36a: sub rax, rcx
    rax = t214;

    // 0x14268a36d: add rcx, qword ptr [rbp - 0xe8]
    rcx = t215;

    // 0x14268a374: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6777;

    // 0x14268a379: sub rax, rdx
    rax = t216;

    // 0x14268a37c: add rcx, rdx
    rcx = t217;

    // 0x14268a37f: imul rax, r10
    rax = t218;

    // 0x14268a383: add rcx, rax
    rcx = t219;

    // 0x14268a38d: mov rax, qword ptr [rbp - 0x108]
    rax = v2995;

    // 0x14268a394: sub rax, rdi
    rax = t220;

    // 0x14268a397: imul rax, rsi
    rax = t221;

    // 0x14268a39b: add rax, rdi
    rax = t222;

    // 0x14268a3a5: mov rax, qword ptr [rbp - 0x78]
    rax = v2818;

    // 0x14268a3a9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3008;

    // 0x14268a3b0: sub rcx, rax
    rcx = t223;

    // 0x14268a3b3: imul rcx, rsi
    rcx = t224;

    // 0x14268a3b7: add rcx, rax
    rcx = t225;

    // 0x14268a3c1: mov rax, qword ptr [rbp - 0x100]
    rax = v3034;

    // 0x14268a3c8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3060;

    // 0x14268a3cc: sub rax, rdi
    rax = t226;

    // 0x14268a3cf: imul rax, rsi
    rax = t227;

    // 0x14268a3d3: add rax, rdi
    rax = t228;

    // 0x14268a3e7: mov r9, qword ptr [rbp - 0x28]
    r9 = v2835;

    // 0x14268a3ee: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3047;

    // 0x14268a3f2: sub rdx, rax
    rdx = t229;

    // 0x14268a3ff: add rcx, rdx
    rcx = t230;

    // 0x14268a40f: imul rcx, rsi
    rcx = t231;

    // 0x14268a413: add rdx, rcx
    rdx = t232;

    // 0x14268a41d: mov rax, rdi
    rax = v6914;

    // 0x14268a420: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4961;

    // 0x14268a427: sub rax, rcx
    rax = t233;

    // 0x14268a42a: imul rax, rsi
    rax = t234;

    // 0x14268a42e: add rax, rcx
    rax = t235;

    // 0x14268a445: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x14268a449: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4584;

    // 0x14268a464: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4920;

    // 0x14268a468: mov r14, r12
    r14 = v6506;

    // 0x14268a46b: or rbx, r12
    rbx = t236;

    // 0x14268a46e: imul rax, rbx
    rax = t237;

    // 0x14268a472: mov rdx, rsi
    rdx = v7057;

    // 0x14268a475: add rdx, rax
    rdx = t238;

    // 0x14268a478: lea rsi, [rdx + r11]
    rsi = t239;

    // 0x14268a47c: mov rdi, rdx
    rdi = v7096;

    // 0x14268a489: sub rdx, rsi
    rdx = t240;

    // 0x14268a48c: mov r10, qword ptr [rbp - 0x38]
    r10 = v5419;

    // 0x14268a490: imul rdx, r10
    rdx = v7110;

    // 0x14268a494: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5615;

    // 0x14268a49b: sub rsi, rdi
    rsi = t241;

    // 0x14268a49e: sub rsi, rdx
    rsi = t242;

    // 0x14268a4a1: mov r9, rsi
    r9 = v7134;

    // 0x14268a4ae: add rsi, r9
    rsi = t243;

    // 0x14268a4b1: sub r8, rdi
    r8 = t244;

    // 0x14268a4b4: mov r15, qword ptr [rbp - 0x30]
    r15 = v5586;

    // 0x14268a4b8: imul rsi, r15
    rsi = t245;

    // 0x14268a4bc: sub r8, rdx
    r8 = t246;

    // 0x14268a4bf: sub r8, rsi
    r8 = t247;

    // 0x14268a4cc: add r9, r8
    r9 = t248;

    // 0x14268a4cf: add rax, rcx
    rax = t249;

    // 0x14268a4d2: add rax, rdx
    rax = t250;

    // 0x14268a4d5: add rax, rsi
    rax = t251;

    // 0x14268a4e2: add rcx, rax
    rcx = t252;

    // 0x14268a4e5: mov r12, qword ptr [rbp - 0x88]
    r12 = v6283;

    // 0x14268a4ec: imul r9, r12
    r9 = t253;

    // 0x14268a4f0: add rcx, r9
    rcx = t254;

    // 0x14268a504: add rax, qword ptr [rbp - 0xa8]
    rax = t255;

    // 0x14268a50b: imul rax, r14
    rax = t256;

    // 0x14268a50f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3715;

    // 0x14268a516: sub rcx, rax
    rcx = t257;

    // 0x14268a519: mov rdx, rcx
    rdx = v7277;

    // 0x14268a526: add rcx, rdx
    rcx = t258;

    // 0x14268a529: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2956;

    // 0x14268a52d: add rax, r11
    rax = t259;

    // 0x14268a530: add rax, rdi
    rax = t260;

    // 0x14268a53d: add rdx, rax
    rdx = t261;

    // 0x14268a540: imul rcx, r10
    rcx = v7289;

    // 0x14268a544: add rdx, rcx
    rdx = t262;

    // 0x14268a57d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4747;

    // 0x14268a5a0: add rcx, rdx
    rcx = v7396;

    // 0x14268a5a3: imul rcx, rbx
    rcx = t263;

    // 0x14268a5a7: sub rdx, rcx
    rdx = t264;

    // 0x14268a5b4: add rsi, rdx
    rsi = t265;

    // 0x14268a5b7: imul rsi, r10
    rsi = v7420;

    // 0x14268a5bb: sub rdx, rsi
    rdx = t266;

    // 0x14268a5c8: add r8, rdx
    r8 = t267;

    // 0x14268a5cb: imul r8, r15
    r8 = t268;

    // 0x14268a5cf: sub rdx, r8
    rdx = t269;

    // 0x14268a5dc: add r9, rdx
    r9 = t270;

    // 0x14268a5df: imul r9, qword ptr [rbp - 0x18]
    r9 = v7464;

    // 0x14268a5e4: sub rdx, r9
    rdx = t271;

    // 0x14268a5f1: add r10, rdx
    r10 = t272;

    // 0x14268a5f4: imul r10, r12
    r10 = t273;

    // 0x14268a5f8: add rax, rdi
    rax = v7297;

    // 0x14268a5fb: add rax, rcx
    rax = t274;

    // 0x14268a5fe: add rax, rsi
    rax = t275;

    // 0x14268a601: add rax, r8
    rax = t276;

    // 0x14268a604: add rax, r9
    rax = t277;

    // 0x14268a607: add rax, r10
    rax = t278;

    // 0x14268a614: add rcx, rax
    rcx = t279;

    // 0x14268a617: add rcx, qword ptr [rbp - 0x10]
    rcx = t280;

    // 0x14268a61b: mov r12, r13
    r12 = v5976;

    // 0x14268a625: pop rbp
    rbp = v2057;

    // 0x14048e77f: mov rsp, r12
    rsp = v7564;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6285;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6512;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6545;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6580;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6716;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6825;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6858;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6893;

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
    rbx = v6928;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6992;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7027;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048e78f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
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
    *(uint8_t*)0x7fff001fee77 = t288;
    *(uint8_t*)0x7fff001fee76 = t289;
    *(uint8_t*)0x7fff001fee75 = t290;
    *(uint8_t*)0x7fff001fee74 = t291;
    *(uint8_t*)0x7fff001fee73 = t292;
    *(uint8_t*)0x7fff001fee72 = t293;
    *(uint8_t*)0x7fff001fee71 = t294;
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
    *(uint8_t*)0x7fff001fee97 = t295;
    *(uint8_t*)0x7fff001fee96 = t296;
    *(uint8_t*)0x7fff001fee95 = t297;
    *(uint8_t*)0x7fff001fee94 = t298;
    *(uint8_t*)0x7fff001fee93 = t299;
    *(uint8_t*)0x7fff001fee92 = t300;
    *(uint8_t*)0x7fff001fee91 = t301;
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
    *(uint8_t*)0x7fff001feecf = t302;
    *(uint8_t*)0x7fff001feece = t303;
    *(uint8_t*)0x7fff001feecd = t304;
    *(uint8_t*)0x7fff001feecc = t305;
    *(uint8_t*)0x7fff001feecb = t306;
    *(uint8_t*)0x7fff001feeca = t307;
    *(uint8_t*)0x7fff001feec9 = t308;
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
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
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
    *(uint8_t*)0x7fff001fef2f = t316;
    *(uint8_t*)0x7fff001fef2e = t317;
    *(uint8_t*)0x7fff001fef2d = t318;
    *(uint8_t*)0x7fff001fef2c = t319;
    *(uint8_t*)0x7fff001fef2b = t320;
    *(uint8_t*)0x7fff001fef2a = t321;
    *(uint8_t*)0x7fff001fef29 = t322;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t323;
    *(uint8_t*)0x7fff001fef3e = t324;
    *(uint8_t*)0x7fff001fef3d = t325;
    *(uint8_t*)0x7fff001fef3c = t326;
    *(uint8_t*)0x7fff001fef3b = t327;
    *(uint8_t*)0x7fff001fef3a = t328;
    *(uint8_t*)0x7fff001fef39 = t329;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t330;
    *(uint8_t*)0x7fff001fef46 = t331;
    *(uint8_t*)0x7fff001fef45 = t332;
    *(uint8_t*)0x7fff001fef44 = t333;
    *(uint8_t*)0x7fff001fef43 = t334;
    *(uint8_t*)0x7fff001fef42 = t335;
    *(uint8_t*)0x7fff001fef41 = t336;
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
    *(uint8_t*)0x7fff001fef67 = t337;
    *(uint8_t*)0x7fff001fef66 = t338;
    *(uint8_t*)0x7fff001fef65 = t339;
    *(uint8_t*)0x7fff001fef64 = t340;
    *(uint8_t*)0x7fff001fef63 = t341;
    *(uint8_t*)0x7fff001fef62 = t342;
    *(uint8_t*)0x7fff001fef61 = t343;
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
    *(uint8_t*)0x7fff001fef97 = t344;
    *(uint8_t*)0x7fff001fef96 = t345;
    *(uint8_t*)0x7fff001fef95 = t346;
    *(uint8_t*)0x7fff001fef94 = t347;
    *(uint8_t*)0x7fff001fef93 = t348;
    *(uint8_t*)0x7fff001fef92 = t349;
    *(uint8_t*)0x7fff001fef91 = t350;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t351;
    *(uint8_t*)0x7fff001fef9e = t352;
    *(uint8_t*)0x7fff001fef9d = t353;
    *(uint8_t*)0x7fff001fef9c = t354;
    *(uint8_t*)0x7fff001fef9b = t355;
    *(uint8_t*)0x7fff001fef9a = t356;
    *(uint8_t*)0x7fff001fef99 = t357;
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
    *(uint8_t*)0x7fff001fefb7 = t358;
    *(uint8_t*)0x7fff001fefb6 = t359;
    *(uint8_t*)0x7fff001fefb5 = t360;
    *(uint8_t*)0x7fff001fefb4 = t361;
    *(uint8_t*)0x7fff001fefb3 = t362;
    *(uint8_t*)0x7fff001fefb2 = t363;
    *(uint8_t*)0x7fff001fefb1 = t364;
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

    // 0x140403a8f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a75a2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a75a3b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14268964e: push rbp
    *(uint8_t*)0x7fff001fee37 = t337;
    *(uint8_t*)0x7fff001fee36 = t338;
    *(uint8_t*)0x7fff001fee35 = t339;
    *(uint8_t*)0x7fff001fee34 = t340;
    *(uint8_t*)0x7fff001fee33 = t341;
    *(uint8_t*)0x7fff001fee32 = t342;
    *(uint8_t*)0x7fff001fee31 = t343;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14268965d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xfa;
    *(uint8_t*)0x7fff001fedb6 = 0x3d;
    *(uint8_t*)0x7fff001fedb5 = 0x91;
    *(uint8_t*)0x7fff001fedb4 = 0x95;
    *(uint8_t*)0x7fff001fedb3 = 0x7;
    *(uint8_t*)0x7fff001fedb2 = 0x91;
    *(uint8_t*)0x7fff001fedb1 = 0xeb;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x142689666: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t365;
    *(uint8_t*)0x7fff001fed3e = t366;
    *(uint8_t*)0x7fff001fed3d = t367;
    *(uint8_t*)0x7fff001fed3c = t368;
    *(uint8_t*)0x7fff001fed3b = t369;
    *(uint8_t*)0x7fff001fed3a = t370;
    *(uint8_t*)0x7fff001fed39 = t371;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x142689672: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1426896a5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa7cf7f961cec74c0;

    // 0x1426896d1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t379;
    *(uint8_t*)0x7fff001fede6 = t380;
    *(uint8_t*)0x7fff001fede5 = t381;
    *(uint8_t*)0x7fff001fede4 = t382;
    *(uint8_t*)0x7fff001fede3 = t383;
    *(uint8_t*)0x7fff001fede2 = t384;
    *(uint8_t*)0x7fff001fede1 = t385;
    *(uint64_t*)0x7fff001fede0 = v2897;

    // 0x1426896e2: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1426896f1: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v2943;

    // 0x1426896fd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2956;

    // 0x142689709: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t393;
    *(uint8_t*)0x7fff001fed26 = t394;
    *(uint8_t*)0x7fff001fed25 = t395;
    *(uint8_t*)0x7fff001fed24 = t396;
    *(uint8_t*)0x7fff001fed23 = t397;
    *(uint8_t*)0x7fff001fed22 = t398;
    *(uint8_t*)0x7fff001fed21 = t399;
    *(uint64_t*)0x7fff001fed20 = v2969;

    // 0x142689718: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2982;

    // 0x142689724: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t400;
    *(uint8_t*)0x7fff001fed2e = t401;
    *(uint8_t*)0x7fff001fed2d = t402;
    *(uint8_t*)0x7fff001fed2c = t403;
    *(uint8_t*)0x7fff001fed2b = t404;
    *(uint8_t*)0x7fff001fed2a = t405;
    *(uint8_t*)0x7fff001fed29 = t406;
    *(uint64_t*)0x7fff001fed28 = v2995;

    // 0x142689733: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t407;
    *(uint8_t*)0x7fff001fed1e = t408;
    *(uint8_t*)0x7fff001fed1d = t409;
    *(uint8_t*)0x7fff001fed1c = t410;
    *(uint8_t*)0x7fff001fed1b = t411;
    *(uint8_t*)0x7fff001fed1a = t412;
    *(uint8_t*)0x7fff001fed19 = t413;
    *(uint64_t*)0x7fff001fed18 = v3008;

    // 0x142689742: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t414;
    *(uint8_t*)0x7fff001fee2e = t415;
    *(uint8_t*)0x7fff001fee2d = t416;
    *(uint8_t*)0x7fff001fee2c = t417;
    *(uint8_t*)0x7fff001fee2b = t418;
    *(uint8_t*)0x7fff001fee2a = t419;
    *(uint8_t*)0x7fff001fee29 = t420;
    *(uint64_t*)0x7fff001fee28 = v3021;

    // 0x14268974e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t421;
    *(uint8_t*)0x7fff001fed36 = t422;
    *(uint8_t*)0x7fff001fed35 = t423;
    *(uint8_t*)0x7fff001fed34 = t424;
    *(uint8_t*)0x7fff001fed33 = t425;
    *(uint8_t*)0x7fff001fed32 = t426;
    *(uint8_t*)0x7fff001fed31 = t427;
    *(uint64_t*)0x7fff001fed30 = v3034;

    // 0x14268975c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t428;
    *(uint8_t*)0x7fff001fedf6 = t429;
    *(uint8_t*)0x7fff001fedf5 = t430;
    *(uint8_t*)0x7fff001fedf4 = t431;
    *(uint8_t*)0x7fff001fedf3 = t432;
    *(uint8_t*)0x7fff001fedf2 = t433;
    *(uint8_t*)0x7fff001fedf1 = t434;
    *(uint64_t*)0x7fff001fedf0 = v3047;

    // 0x142689767: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t435;
    *(uint8_t*)0x7fff001fee16 = t436;
    *(uint8_t*)0x7fff001fee15 = t437;
    *(uint8_t*)0x7fff001fee14 = t438;
    *(uint8_t*)0x7fff001fee13 = t439;
    *(uint8_t*)0x7fff001fee12 = t440;
    *(uint8_t*)0x7fff001fee11 = t441;
    *(uint64_t*)0x7fff001fee10 = v3060;

    // 0x142689775: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x7fff001fed17 = t407;
    *(uint8_t*)0x7fff001fed16 = t408;
    *(uint8_t*)0x7fff001fed15 = t409;
    *(uint8_t*)0x7fff001fed14 = t410;
    *(uint8_t*)0x7fff001fed13 = t411;
    *(uint8_t*)0x7fff001fed12 = t412;
    *(uint8_t*)0x7fff001fed11 = t413;
    *(uint64_t*)0x7fff001fed10 = v3008;

    // 0x1426897ad: mov qword ptr [r9 + r8], rdx
    *(uint8_t*)0x7fff001fed17 = t379;
    *(uint8_t*)0x7fff001fed16 = t380;
    *(uint8_t*)0x7fff001fed15 = t381;
    *(uint8_t*)0x7fff001fed14 = t382;
    *(uint8_t*)0x7fff001fed13 = t383;
    *(uint8_t*)0x7fff001fed12 = t384;
    *(uint8_t*)0x7fff001fed11 = t385;
    *(uint64_t*)0x7fff001fed10 = v2897;

    // 0x1426897e5: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fed17 = t400;
    *(uint8_t*)0x7fff001fed16 = t401;
    *(uint8_t*)0x7fff001fed15 = t402;
    *(uint8_t*)0x7fff001fed14 = t403;
    *(uint8_t*)0x7fff001fed13 = t404;
    *(uint8_t*)0x7fff001fed12 = t405;
    *(uint8_t*)0x7fff001fed11 = t406;
    *(uint64_t*)0x7fff001fed10 = v2995;

    // 0x14268981d: mov qword ptr [r9 + r8], rsi
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x142689855: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001fed17 = t386;
    *(uint8_t*)0x7fff001fed16 = t387;
    *(uint8_t*)0x7fff001fed15 = t388;
    *(uint8_t*)0x7fff001fed14 = t389;
    *(uint8_t*)0x7fff001fed13 = t390;
    *(uint8_t*)0x7fff001fed12 = t391;
    *(uint8_t*)0x7fff001fed11 = t392;
    *(uint64_t*)0x7fff001fed10 = v2943;

    // 0x14268988d: mov qword ptr [r8 + rsi], r15
    *(uint8_t*)0x7fff001fed17 = t428;
    *(uint8_t*)0x7fff001fed16 = t429;
    *(uint8_t*)0x7fff001fed15 = t430;
    *(uint8_t*)0x7fff001fed14 = t431;
    *(uint8_t*)0x7fff001fed13 = t432;
    *(uint8_t*)0x7fff001fed12 = t433;
    *(uint8_t*)0x7fff001fed11 = t434;
    *(uint64_t*)0x7fff001fed10 = v3047;

    // 0x1426898c9: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001fed17 = t442;
    *(uint8_t*)0x7fff001fed16 = t443;
    *(uint8_t*)0x7fff001fed15 = t444;
    *(uint8_t*)0x7fff001fed14 = t445;
    *(uint8_t*)0x7fff001fed13 = t446;
    *(uint8_t*)0x7fff001fed12 = t447;
    *(uint8_t*)0x7fff001fed11 = t448;
    *(uint64_t*)0x7fff001fed10 = v3447;

    // 0x142689901: mov qword ptr [rsi + rdx], r12
    *(uint8_t*)0x7fff001fed17 = t421;
    *(uint8_t*)0x7fff001fed16 = t422;
    *(uint8_t*)0x7fff001fed15 = t423;
    *(uint8_t*)0x7fff001fed14 = t424;
    *(uint8_t*)0x7fff001fed13 = t425;
    *(uint8_t*)0x7fff001fed12 = t426;
    *(uint8_t*)0x7fff001fed11 = t427;
    *(uint64_t*)0x7fff001fed10 = v3034;

    // 0x142689939: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x34;
    *(uint8_t*)0x7fff001fed46 = 0x76;
    *(uint8_t*)0x7fff001fed45 = 0xe9;
    *(uint8_t*)0x7fff001fed44 = 0x63;
    *(uint8_t*)0x7fff001fed43 = 0x30;
    *(uint8_t*)0x7fff001fed42 = 0x34;
    *(uint8_t*)0x7fff001fed41 = 0xa4;
    *(uint64_t*)0x7fff001fed40 = v3552;

    // 0x142689943: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xd6;
    *(uint8_t*)0x7fff001fed56 = 0x86;
    *(uint8_t*)0x7fff001fed55 = 0x1b;
    *(uint8_t*)0x7fff001fed54 = 0x43;
    *(uint8_t*)0x7fff001fed53 = 0x32;
    *(uint8_t*)0x7fff001fed52 = 0xfa;
    *(uint8_t*)0x7fff001fed51 = 0xd7;
    *(uint64_t*)0x7fff001fed50 = v3571;

    // 0x14268994a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2833;

    // 0x142689966: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed10 = v3533;

    // 0x14268996a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xcb;
    *(uint8_t*)0x7fff001fed4e = 0x89;
    *(uint8_t*)0x7fff001fed4d = 0x96;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xcf;
    *(uint8_t*)0x7fff001fed4a = 0xeb;
    *(uint8_t*)0x7fff001fed49 = 0x4b;
    *(uint64_t*)0x7fff001fed48 = v3609;

    // 0x1426899af: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001fed17 = 0xcb;
    *(uint8_t*)0x7fff001fed16 = 0x89;
    *(uint8_t*)0x7fff001fed15 = 0x96;
    *(uint8_t*)0x7fff001fed14 = 0x9b;
    *(uint8_t*)0x7fff001fed13 = 0xcf;
    *(uint8_t*)0x7fff001fed12 = 0xeb;
    *(uint8_t*)0x7fff001fed11 = 0x4b;
    *(uint64_t*)0x7fff001fed10 = v3609;

    // 0x1426899b9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0xff;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xfe;
    *(uint8_t*)0x7fff001fedc3 = 0xbf;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xc2;
    *(uint64_t*)0x7fff001fedc0 = v3715;

    // 0x1426899d9: cmp r8, 8
    *(bytes<0>*)<sym> = t449;

    // 0x1426899dd: adc esi, 0
    *(bytes<0>*)<sym> = t450;

    // 0x1426899f2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xcb;
    *(uint8_t*)0x7fff001fed5e = 0x89;
    *(uint8_t*)0x7fff001fed5d = 0x96;
    *(uint8_t*)0x7fff001fed5c = 0x9b;
    *(uint8_t*)0x7fff001fed5b = 0xcf;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0x4b;
    *(uint64_t*)0x7fff001fed58 = v3799;

    // 0x142689a77: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3527b5d45c8e354e;

    // 0x142689a8c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xcb;
    *(uint8_t*)0x7fff001fee2e = 0x89;
    *(uint8_t*)0x7fff001fee2d = 0x96;
    *(uint8_t*)0x7fff001fee2c = 0x9b;
    *(uint8_t*)0x7fff001fee2b = 0xcf;
    *(uint8_t*)0x7fff001fee2a = 0xeb;
    *(uint8_t*)0x7fff001fee29 = 0x4b;
    *(uint64_t*)0x7fff001fee28 = v3960;

    // 0x142689aa0: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0xf6;
    *(uint8_t*)0x7fff001fee0e = 0xc9;
    *(uint8_t*)0x7fff001fee0d = 0x77;
    *(uint8_t*)0x7fff001fee0c = 0xac;
    *(uint8_t*)0x7fff001fee0b = 0x6a;
    *(uint8_t*)0x7fff001fee0a = 0x8b;
    *(uint8_t*)0x7fff001fee09 = 0xb4;
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x142689ac4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3956;

    // 0x142689b63: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142689b6c: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142689b81: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x6d;
    *(uint8_t*)0x7fff001fed6e = 0x3a;
    *(uint8_t*)0x7fff001fed6d = 0xbc;
    *(uint8_t*)0x7fff001fed6c = 0x95;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0x81;
    *(uint8_t*)0x7fff001fed69 = 0x5a;
    *(uint64_t*)0x7fff001fed68 = v4268;

    // 0x142689c8d: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x8b;
    *(uint8_t*)0x7fff001fed76 = 0xa;
    *(uint8_t*)0x7fff001fed75 = 0x27;
    *(uint8_t*)0x7fff001fed74 = 0xe6;
    *(uint8_t*)0x7fff001fed73 = 0x90;
    *(uint8_t*)0x7fff001fed72 = 0x9d;
    *(uint8_t*)0x7fff001fed71 = 0xfe;
    *(uint64_t*)0x7fff001fed70 = v4584;

    // 0x142689ce3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8e2993707492e7b8;

    // 0x142689d1b: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4747;

    // 0x142689daf: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4920;

    // 0x142689dd5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xcb;
    *(uint8_t*)0x7fff001fed96 = 0x89;
    *(uint8_t*)0x7fff001fed95 = 0x96;
    *(uint8_t*)0x7fff001fed94 = 0x9b;
    *(uint8_t*)0x7fff001fed93 = 0xcf;
    *(uint8_t*)0x7fff001fed92 = 0xeb;
    *(uint8_t*)0x7fff001fed91 = 0x4b;
    *(uint64_t*)0x7fff001fed90 = v4961;

    // 0x142689e0e: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff00f = 0x6d;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xbc;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x3b;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x5a;
    *(uint64_t*)0x7fff001ff008 = v4338;

    // 0x142689e29: cmp rbx, rax
    *(bytes<0>*)<sym> = t451;

    // 0x142689e34: movzx eax, r14b
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x142689e38: and ecx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x142689e3d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t455;
    *(uint8_t*)0x7fff001fed9e = t456;
    *(uint8_t*)0x7fff001fed9d = t457;
    *(uint8_t*)0x7fff001fed9c = t458;
    *(uint8_t*)0x7fff001fed9b = t459;
    *(uint8_t*)0x7fff001fed9a = t460;
    *(uint8_t*)0x7fff001fed99 = t461;
    *(uint64_t*)0x7fff001fed98 = v5073;

    // 0x142689e73: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t462;
    *(uint8_t*)0x7fff001fed8e = t463;
    *(uint8_t*)0x7fff001fed8d = t464;
    *(uint8_t*)0x7fff001fed8c = t465;
    *(uint8_t*)0x7fff001fed8b = t466;
    *(uint8_t*)0x7fff001fed8a = t467;
    *(uint8_t*)0x7fff001fed89 = t468;
    *(uint64_t*)0x7fff001fed88 = v5144;

    // 0x142689ea0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7333712a9cbdd42c;

    // 0x142689f5d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5419;

    // 0x142689fb5: cmp r8, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x142689fbf: movzx eax, al
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x142689fe7: and r8d, eax
    *(bytes<0>*)<sym> = t472;

    // 0x142689fea: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t473;
    *(uint8_t*)0x7fff001fee06 = t474;
    *(uint8_t*)0x7fff001fee05 = t475;
    *(uint8_t*)0x7fff001fee04 = t476;
    *(uint8_t*)0x7fff001fee03 = t477;
    *(uint8_t*)0x7fff001fee02 = t478;
    *(uint8_t*)0x7fff001fee01 = t479;
    *(uint64_t*)0x7fff001fee00 = v5586;

    // 0x142689ff8: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t480;
    *(uint8_t*)0x7fff001feda6 = t481;
    *(uint8_t*)0x7fff001feda5 = t482;
    *(uint8_t*)0x7fff001feda4 = t483;
    *(uint8_t*)0x7fff001feda3 = t484;
    *(uint8_t*)0x7fff001feda2 = t485;
    *(uint8_t*)0x7fff001feda1 = t486;
    *(uint64_t*)0x7fff001feda0 = v5615;

    // 0x14268a124: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5959;

    // 0x14268a13e: and ecx, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x14268a1ad: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v6131;

    // 0x14268a216: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v6139;

    // 0x14268a21a: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v6285;

    // 0x14268a262: and r14d, 0x61bd6ef
    *(bytes<0>*)<sym> = t509;

    // 0x14268a269: cmp r9, r11
    *(bytes<0>*)<sym> = t510;

    // 0x14268a26c: adc edx, 0
    *(bytes<0>*)<sym> = t511;

    // 0x14268a272: cmp r9, rsi
    *(bytes<0>*)<sym> = t512;

    // 0x14268a275: sbb edx, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x14268a278: add edx, 0x30deb77
    *(bytes<0>*)<sym> = t514;

    // 0x14268a28b: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t515;
    *(uint8_t*)0x7fff001fedae = t516;
    *(uint8_t*)0x7fff001fedad = t517;
    *(uint8_t*)0x7fff001fedac = t518;
    *(uint8_t*)0x7fff001fedab = t519;
    *(uint8_t*)0x7fff001fedaa = t520;
    *(uint8_t*)0x7fff001feda9 = t521;
    *(uint64_t*)0x7fff001feda8 = v6283;

    // 0x14268a2ac: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t522;
    *(uint8_t*)0x7fff001fee76 = t523;
    *(uint8_t*)0x7fff001fee75 = t524;
    *(uint8_t*)0x7fff001fee74 = t525;
    *(uint8_t*)0x7fff001fee73 = t526;
    *(uint8_t*)0x7fff001fee72 = t527;
    *(uint8_t*)0x7fff001fee71 = t528;
    *(uint64_t*)0x7fff001fee70 = v6512;

    // 0x14268a2be: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t529;
    *(uint8_t*)0x7fff001fee96 = t530;
    *(uint8_t*)0x7fff001fee95 = t531;
    *(uint8_t*)0x7fff001fee94 = t532;
    *(uint8_t*)0x7fff001fee93 = t533;
    *(uint8_t*)0x7fff001fee92 = t534;
    *(uint8_t*)0x7fff001fee91 = t535;
    *(uint64_t*)0x7fff001fee90 = v6545;

    // 0x14268a2d7: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t536;
    *(uint8_t*)0x7fff001feece = t537;
    *(uint8_t*)0x7fff001feecd = t538;
    *(uint8_t*)0x7fff001feecc = t539;
    *(uint8_t*)0x7fff001feecb = t540;
    *(uint8_t*)0x7fff001feeca = t541;
    *(uint8_t*)0x7fff001feec9 = t542;
    *(uint64_t*)0x7fff001feec8 = v6580;

    // 0x14268a2fe: cmp r11, r15
    *(bytes<0>*)<sym> = 0xfffffffbcfeb4b1c;

    // 0x14268a30e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14268a32f: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t543;
    *(uint8_t*)0x7fff001fef2e = t544;
    *(uint8_t*)0x7fff001fef2d = t545;
    *(uint8_t*)0x7fff001fef2c = t546;
    *(uint8_t*)0x7fff001fef2b = t547;
    *(uint8_t*)0x7fff001fef2a = t548;
    *(uint8_t*)0x7fff001fef29 = t549;
    *(uint64_t*)0x7fff001fef28 = v6716;

    // 0x14268a386: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v6825;

    // 0x14268a39e: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t557;
    *(uint8_t*)0x7fff001fef3e = t558;
    *(uint8_t*)0x7fff001fef3d = t559;
    *(uint8_t*)0x7fff001fef3c = t560;
    *(uint8_t*)0x7fff001fef3b = t561;
    *(uint8_t*)0x7fff001fef3a = t562;
    *(uint8_t*)0x7fff001fef39 = t563;
    *(uint64_t*)0x7fff001fef38 = v6858;

    // 0x14268a3ba: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t564;
    *(uint8_t*)0x7fff001fef46 = t565;
    *(uint8_t*)0x7fff001fef45 = t566;
    *(uint8_t*)0x7fff001fef44 = t567;
    *(uint8_t*)0x7fff001fef43 = t568;
    *(uint8_t*)0x7fff001fef42 = t569;
    *(uint8_t*)0x7fff001fef41 = t570;
    *(uint64_t*)0x7fff001fef40 = v6893;

    // 0x14268a3d6: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t571;
    *(uint8_t*)0x7fff001fef96 = t572;
    *(uint8_t*)0x7fff001fef95 = t573;
    *(uint8_t*)0x7fff001fef94 = t574;
    *(uint8_t*)0x7fff001fef93 = t575;
    *(uint8_t*)0x7fff001fef92 = t576;
    *(uint8_t*)0x7fff001fef91 = t577;
    *(uint64_t*)0x7fff001fef90 = v6928;

    // 0x14268a416: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t578;
    *(uint8_t*)0x7fff001fef9e = t579;
    *(uint8_t*)0x7fff001fef9d = t580;
    *(uint8_t*)0x7fff001fef9c = t581;
    *(uint8_t*)0x7fff001fef9b = t582;
    *(uint8_t*)0x7fff001fef9a = t583;
    *(uint8_t*)0x7fff001fef99 = t584;
    *(uint64_t*)0x7fff001fef98 = v6992;

    // 0x14268a431: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v7027;

    // 0x14268a4f3: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v7234;

    // 0x14268a547: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t599;
    *(uint8_t*)0x7fff001fefe6 = t600;
    *(uint8_t*)0x7fff001fefe5 = t601;
    *(uint8_t*)0x7fff001fefe4 = t602;
    *(uint8_t*)0x7fff001fefe3 = t603;
    *(uint8_t*)0x7fff001fefe2 = t604;
    *(uint8_t*)0x7fff001fefe1 = t605;
    *(uint64_t*)0x7fff001fefe0 = v7329;

    // 0x14268a558: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x77;
    *(uint8_t*)0x7fff001fefee = 0x13;
    *(uint8_t*)0x7fff001fefed = 0xda;
    *(uint8_t*)0x7fff001fefec = 0x62;
    *(uint8_t*)0x7fff001fefeb = 0xff;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0xdc;
    *(uint64_t*)0x7fff001fefe8 = v7348;

    // 0x14268a56c: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xb4;
    *(uint8_t*)0x7fff001feff6 = 0x62;
    *(uint8_t*)0x7fff001feff5 = 0xf5;
    *(uint8_t*)0x7fff001feff4 = 0xd;
    *(uint8_t*)0x7fff001feff3 = 0xdc;
    *(uint8_t*)0x7fff001feff2 = 0xc4;
    *(uint8_t*)0x7fff001feff1 = 0xe4;
    *(uint64_t*)0x7fff001feff0 = v7363;

    // 0x14048e782: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x14048e787;

    // 0x14048e78f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x14048e793;

    // 0x6d3abc953b815ade: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t606;
    *(uint8_t*)0x6d3abc953b815ade = t606;

    // 0x6d3abc953b815ae0: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t607;
    *(uint8_t*)0x6d3abc953b815ade = t607;

    // 0x6d3abc953b815ae2: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t608;
    *(uint8_t*)0x6d3abc953b815ade = t608;

    // 0x6d3abc953b815ae4: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t609;
    *(uint8_t*)0x6d3abc953b815ade = t609;

    // 0x6d3abc953b815ae6: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t610;
    *(uint8_t*)0x6d3abc953b815ade = t610;

    // 0x6d3abc953b815ae8: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t611;
    *(uint8_t*)0x6d3abc953b815ade = t611;

    // 0x6d3abc953b815aea: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t612;
    *(uint8_t*)0x6d3abc953b815ade = t612;

    // 0x6d3abc953b815aec: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t613;
    *(uint8_t*)0x6d3abc953b815ade = t613;

    // 0x6d3abc953b815aee: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t614;
    *(uint8_t*)0x6d3abc953b815ade = t614;

    // 0x6d3abc953b815af0: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t615;
    *(uint8_t*)0x6d3abc953b815ade = t615;

    // 0x6d3abc953b815af2: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t616;
    *(uint8_t*)0x6d3abc953b815ade = t616;

    // 0x6d3abc953b815af4: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t617;
    *(uint8_t*)0x6d3abc953b815ade = t617;

    // 0x6d3abc953b815af6: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t618;
    *(uint8_t*)0x6d3abc953b815ade = t618;

    // 0x6d3abc953b815af8: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t619;
    *(uint8_t*)0x6d3abc953b815ade = t619;

    // 0x6d3abc953b815afa: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t620;
    *(uint8_t*)0x6d3abc953b815ade = t620;

    // 0x6d3abc953b815afc: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t621;
    *(uint8_t*)0x6d3abc953b815ade = t621;

    // 0x6d3abc953b815afe: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t622;
    *(uint8_t*)0x6d3abc953b815ade = t622;

    // 0x6d3abc953b815b00: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t623;
    *(uint8_t*)0x6d3abc953b815ade = t623;

    // 0x6d3abc953b815b02: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t624;
    *(uint8_t*)0x6d3abc953b815ade = t624;

    // 0x6d3abc953b815b04: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t625;
    *(uint8_t*)0x6d3abc953b815ade = t625;

    // 0x6d3abc953b815b06: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t626;
    *(uint8_t*)0x6d3abc953b815ade = t626;

    // 0x6d3abc953b815b08: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t627;
    *(uint8_t*)0x6d3abc953b815ade = t627;

    // 0x6d3abc953b815b0a: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t628;
    *(uint8_t*)0x6d3abc953b815ade = t628;

    // 0x6d3abc953b815b0c: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t629;
    *(uint8_t*)0x6d3abc953b815ade = t629;

    // 0x6d3abc953b815b0e: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t630;
    *(uint8_t*)0x6d3abc953b815ade = t630;

    // 0x6d3abc953b815b10: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t631;
    *(uint8_t*)0x6d3abc953b815ade = t631;

    // 0x6d3abc953b815b12: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t632;
    *(uint8_t*)0x6d3abc953b815ade = t632;

    // 0x6d3abc953b815b14: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t633;
    *(uint8_t*)0x6d3abc953b815ade = t633;

    // 0x6d3abc953b815b16: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t634;
    *(uint8_t*)0x6d3abc953b815ade = t634;

    // 0x6d3abc953b815b18: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t635;
    *(uint8_t*)0x6d3abc953b815ade = t635;

    // 0x6d3abc953b815b1a: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t636;
    *(uint8_t*)0x6d3abc953b815ade = t636;

    // 0x6d3abc953b815b1c: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t637;
    *(uint8_t*)0x6d3abc953b815ade = t637;

    // 0x6d3abc953b815b1e: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t638;
    *(uint8_t*)0x6d3abc953b815ade = t638;

    // 0x6d3abc953b815b20: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t639;
    *(uint8_t*)0x6d3abc953b815ade = t639;

    // 0x6d3abc953b815b22: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t640;
    *(uint8_t*)0x6d3abc953b815ade = t640;

    // 0x6d3abc953b815b24: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t641;
    *(uint8_t*)0x6d3abc953b815ade = t641;

    // 0x6d3abc953b815b26: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t642;
    *(uint8_t*)0x6d3abc953b815ade = t642;

    // 0x6d3abc953b815b28: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t643;
    *(uint8_t*)0x6d3abc953b815ade = t643;

    // 0x6d3abc953b815b2a: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t644;
    *(uint8_t*)0x6d3abc953b815ade = t644;

    // 0x6d3abc953b815b2c: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t645;
    *(uint8_t*)0x6d3abc953b815ade = t645;

    // 0x6d3abc953b815b2e: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t646;
    *(uint8_t*)0x6d3abc953b815ade = t646;

    // 0x6d3abc953b815b30: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t647;
    *(uint8_t*)0x6d3abc953b815ade = t647;

    // 0x6d3abc953b815b32: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t648;
    *(uint8_t*)0x6d3abc953b815ade = t648;
```
