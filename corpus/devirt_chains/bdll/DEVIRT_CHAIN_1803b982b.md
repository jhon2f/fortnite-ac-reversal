# Devirtualized pseudocode — chain bdll_1803b982b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b982b` |
| seed | `0xea405b5a29437a20` |
| insns_emulated | `10000` |
| expected_insns | `982` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x45f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 903 |
| raw mem_writes | 19349 |
| stmts after lifting | 20252 |
| constant-only writes before fold | 19141 |
| constant-only writes after fold  | 19141 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 18471 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x45fa
```

## CSE common sub-expressions

```
    t1 = (v2953 + v2835)
    t2 = (v2955 + v2946)
    t3 = (v3162 - v2835)
    t4 = (v3172 - v3155)
    t5 = (v3195 + v3187)
    t6 = (v3138 ^ v3036)
    t7 = (v3155 + v2835)
    t8 = (v3227 + v3223)
    t9 = (v3229 + v3286)
   t10 = zext<?>(v3290)
   t11 = (v3451 - v2835)
   t12 = (v3464 + v3444)
   t13 = (v3472 - v3155)
   t14 = (v3480 - v3223)
   t15 = (v3496 + v3488)
   t16 = zext<?>(v3517)
   t17 = zext<?>(v3522)
   t18 = zext<?>(v3552)
   t19 = (v3610 - v2835)
   t20 = (v2835 - v2881)
   t21 = (v3675 + v3665)
   t22 = (v3690 + v3682)
   t23 = (v3751 + v3665)
   t24 = (v3766 + v3758)
   t25 = (v3789 + v3665)
   t26 = (v3804 + v3796)
   t27 = (v3903 + v3665)
   t28 = (v3918 + v3910)
   t29 = zext<?>(v4003)
   t30 = (v4008 ^ v4006)
   t31 = (v4010 * v4006)
   t32 = (v4021 >> 0x3c)
   t33 = (v4030 >> 0x20)
   t34 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t35 = (v4048 ^ v4046)
   t36 = (v4050 * v4046)
   t37 = (v4061 >> 0x3c)
   t38 = (v4070 >> 0x20)
   t39 = (v4072 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
   t40 = (v4039 ^ v4017)
   t41 = (v4086 * v4006)
   t42 = (v4079 ^ v4057)
   t43 = (v4097 * v4046)
   t44 = (v4112 - v4108)
   t45 = (v4108 + v2835)
   t46 = (v4104 ^ v4093)
   t47 = concat(extract<63:8>(v4290), ((v4305 == 1) ? 0x1 : 0x0))
   t48 = (v4326 ^ v4313)
   t49 = (v4328 * v4313)
   t50 = (v4339 >> 0x3c)
   t51 = (v4348 >> 0x20)
   t52 = (v4350 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
   t53 = (v4357 ^ v4335)
   t54 = (v4364 * v4313)
   t55 = (v4371 ^ v4093)
   t56 = concat(extract<63:8>(v4057), ((v4401 == 1) ? 0x1 : 0x0))
   t57 = (v4004 ^ v4409)
   t58 = (v4411 * v4409)
   t59 = (v4422 >> 0x3c)
   t60 = (v4431 >> 0x20)
   t61 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t62 = (v4440 ^ v4418)
   t63 = (v4447 * v4409)
   t64 = zext<?>(v4458)
   t65 = concat(extract<63:8>(v4459), (((v4401 == 1) ? 0x1 : 0x0) & ((v4305 == 1) ? 0x1 : 0x0)))
   t66 = (v4454 ^ v4093)
   t67 = concat(0x0, ((v4490 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4522)
   t69 = zext<?>(v4525)
   t70 = (v4548 ^ v4544)
   t71 = (v4550 * v4544)
   t72 = (v4561 >> 0x3c)
   t73 = (v4570 >> 0x20)
   t74 = (v4572 >> (zext<64>(extract<7:0>(v4563)) & 0x3f))
   t75 = (v3995 * v4526)
   t76 = (v4519 + v4586)
   t77 = (v4579 ^ v4557)
   t78 = (v4600 * v4544)
   t79 = (v4615 ^ v4613)
   t80 = (v4617 * v4613)
   t81 = (v4628 >> 0x3c)
   t82 = (v4637 >> 0x20)
   t83 = (v4639 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
   t84 = (v4655 ^ v4653)
   t85 = (v4657 * v4653)
   t86 = (v4668 >> 0x3c)
   t87 = (v4677 >> 0x20)
   t88 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t89 = (v4646 ^ v4624)
   t90 = (v4693 * v4613)
   t91 = (v4686 ^ v4664)
   t92 = (v4704 * v4653)
   t93 = (v4711 ^ v4700)
   t94 = (v4722 ^ v4715)
   t95 = (v4733 ^ v4731)
   t96 = (v4735 * v4731)
   t97 = (v4746 >> 0x3c)
   t98 = (v4755 >> 0x20)
   t99 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
  t100 = (v4764 ^ v4742)
  t101 = (v4771 * v4731)
  t102 = (v4778 ^ v4700)
  t103 = (v4789 ^ v4782)
  t104 = (v4611 ^ v4700)
  t105 = (v4831 + v4813)
  t106 = (v4791 | v4724)
  t107 = concat(0x0, ((v4853 == 1) ? 0x1 : 0x0))
  t108 = (v4546 ^ v4857)
  t109 = (v4859 * v4857)
  t110 = (v4870 >> 0x3c)
  t111 = (v4879 >> 0x20)
  t112 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
  t113 = (v4888 ^ v4866)
  t114 = (v4895 * v4857)
  t115 = (v4902 ^ v4700)
  t116 = concat(0x0, ((v4921 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v4927)
  t118 = (v4833 * v4935)
  t119 = (v5187 - v5159)
  t120 = (v5197 + v5159)
  t121 = (v5396 - v5388)
  t122 = (v5406 + v5398)
  t123 = (v5424 ^ v5420)
  t124 = (v5426 * v5420)
  t125 = (v5437 >> 0x3c)
  t126 = (v5446 >> 0x20)
  t127 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
  t128 = (v5462 - v5388)
  t129 = (v5455 ^ v5433)
  t130 = (v5480 * v5420)
  t131 = (v5493 ^ v5491)
  t132 = (v5495 * v5491)
  t133 = (v5506 >> 0x3c)
  t134 = (v5515 >> 0x20)
  t135 = (v5517 >> (zext<64>(extract<7:0>(v5508)) & 0x3f))
  t136 = (v5524 ^ v5502)
  t137 = (v5531 * v5491)
  t138 = (v5487 ^ v5538)
  t139 = (v5551 ^ v5549)
  t140 = (v5553 * v5549)
  t141 = (v5564 >> 0x3c)
  t142 = (v5573 >> 0x20)
  t143 = (v5575 >> (zext<64>(extract<7:0>(v5566)) & 0x3f))
  t144 = (v5589 ^ v5542)
  t145 = (v5582 ^ v5560)
  t146 = (v5609 * v5549)
  t147 = (v5616 ^ v5538)
  t148 = (v5629 ^ v5627)
  t149 = (v5631 * v5627)
  t150 = (v5642 >> 0x3c)
  t151 = (v5651 >> 0x20)
  t152 = (v5653 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
  t153 = (v5667 ^ v5620)
  t154 = (v5660 ^ v5638)
  t155 = (v5687 * v5627)
  t156 = (v5694 ^ v5538)
  t157 = (v5705 ^ v5698)
  t158 = (v5753 | v5591)
  t159 = (v5755 | v5714)
  t160 = concat(0x0, ((v5774 == 1) ? 0x1 : 0x0))
  t161 = (v5780 ^ v5778)
  t162 = (v5784 * v5778)
  t163 = (v5795 >> 0x3c)
  t164 = (v5804 >> 0x20)
  t165 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
  t166 = (v5813 ^ v5791)
  t167 = (v5820 * v5778)
  t168 = (v5827 ^ v5538)
  t169 = (v5831 - v5388)
  t170 = (v5864 ^ v5862)
  t171 = (v5866 * v5862)
  t172 = (v5877 >> 0x3c)
  t173 = (v5886 >> 0x20)
  t174 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
  t175 = (v5902 + v5854)
  t176 = (v5895 ^ v5873)
  t177 = (v5912 * v5862)
  t178 = (v5919 ^ v4093)
  t179 = (v5923 - v5388)
  t180 = (v5973 + v5965)
  t181 = (v5388 + v2794)
  t182 = (v6015 + v6007)
  t183 = zext<?>(v6175)
  t184 = (v6296 - v6303)
  t185 = (v6313 + v6305)
  t186 = (v6332 + v6303)
  t187 = (v6338 - v6345)
  t188 = (v6363 ^ v6361)
  t189 = (v6365 * v6361)
  t190 = (v6376 >> 0x3c)
  t191 = (v6385 >> 0x20)
  t192 = (v6387 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
  t193 = (v6401 + v6353)
  t194 = (v6303 ^ v6411)
  t195 = (v6413 * v6411)
  t196 = (v6424 >> 0x3c)
  t197 = (v6433 >> 0x20)
  t198 = (v6435 >> (zext<64>(extract<7:0>(v6426)) & 0x3f))
  t199 = (v6394 ^ v6372)
  t200 = (v6449 * v6361)
  t201 = (v6442 ^ v6420)
  t202 = (v6460 * v6411)
  t203 = (v6467 ^ v6456)
  t204 = (v6484 - v6345)
  t205 = (v6519 ^ v6471)
  t206 = (v6521 - v6345)
  t207 = (v6552 + v6544)
  t208 = (v6602 >> 0x3d)
  t209 = (v6604 - v6600)
  t210 = (v6619 + v6600)
  t211 = (v6575 & v6600)
  t212 = (v6631 + v6649)
  t213 = (v6669 * v6671)
  t214 = (v6673 + v6649)
  t215 = (v6649 + v6671)
  t216 = (v6693 ^ v6471)
  t217 = (v6677 - v6665)
  t218 = (v6685 - v6665)
  t219 = (v6665 + v6640)
  t220 = (v6726 - v6718)
  t221 = (v6728 + v6695)
  t222 = (v6778 + v6770)
  t223 = (v6796 * v6798)
  t224 = (v6800 - v6623)
  t225 = (v6798 - v6623)
  t226 = (v6838 - v6623)
  t227 = (v6984 + v6976)
  t228 = (v7038 - v7040)
  t229 = (v7064 + v7040)
  t230 = (v7076 * v7078)
  t231 = (v7084 * v7078)
  t232 = (v7086 + v3036)
  t233 = (v7098 + v7080)
  t234 = zext<?>(v7110)
  t235 = extract<63:0>(v6175)
  t236 = extract<63:0>(v7110)
  t237 = (v7123 - zext<?>(v7117))
  t238 = zext<?>(v7150)
  t239 = concat(extract<63:8>(v7151), (((v4490 == 1) ? 0x1 : 0x0) & ((v4305 == 1) ? 0x1 : 0x0)))
  t240 = concat(extract<63:8>(v7151), ((((v4490 == 1) ? 0x1 : 0x0) & ((v4305 == 1) ? 0x1 : 0x0)) & ((v4401 == 1) ? 0x1 : 0x0)))
  t241 = zext<?>(v7168)
  t242 = (v7187 | v5669)
  t243 = (v7189 | v5591)
  t244 = concat(extract<63:8>(v7034), ((v7201 == 0) ? 0x1 : 0x0))
  t245 = concat(0x0, (0x1 | ((v7201 == 0) ? 0x1 : 0x0)))
  t246 = zext<?>(v7309)
  t247 = (v7461 + v3099)
  t248 = (v7475 + v7471)
  t249 = zext<?>(v7485)
  t250 = extract<63:0>(v7485)
  t251 = (v7500 - zext<?>(v7494))
  t252 = (v7571 - v7569)
  t253 = (v7581 + v7573)
  t254 = (v7569 + v7597)
  t255 = (v7615 - v7607)
  t256 = (v7627 + v7625)
  t257 = (v7681 * v7683)
  t258 = (v7685 + v2971)
  t259 = (v7697 * v7683)
  t260 = (v7703 + v7699)
  t261 = (v7699 - v7713)
  t262 = (v7725 + v7717)
  t263 = (v7747 + v7739)
  t264 = (v7769 + v7761)
  t265 = (v7713 + v7689)
  t266 = (v7815 + v7807)
  t267 = (v7817 + v6049)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2247)
  t325 = extract<55:48>(v2247)
  t326 = extract<47:40>(v2247)
  t327 = extract<39:32>(v2247)
  t328 = extract<31:24>(v2247)
  t329 = extract<23:16>(v2247)
  t330 = extract<15:8>(v2247)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2807)
  t353 = extract<55:48>(v2807)
  t354 = extract<47:40>(v2807)
  t355 = extract<39:32>(v2807)
  t356 = extract<31:24>(v2807)
  t357 = extract<23:16>(v2807)
  t358 = extract<15:8>(v2807)
  t359 = extract<63:56>(v2820)
  t360 = extract<55:48>(v2820)
  t361 = extract<47:40>(v2820)
  t362 = extract<39:32>(v2820)
  t363 = extract<31:24>(v2820)
  t364 = extract<23:16>(v2820)
  t365 = extract<15:8>(v2820)
  t366 = extract<63:56>(v2984)
  t367 = extract<55:48>(v2984)
  t368 = extract<47:40>(v2984)
  t369 = extract<39:32>(v2984)
  t370 = extract<31:24>(v2984)
  t371 = extract<23:16>(v2984)
  t372 = extract<15:8>(v2984)
  t373 = extract<63:56>(v2997)
  t374 = extract<55:48>(v2997)
  t375 = extract<47:40>(v2997)
  t376 = extract<39:32>(v2997)
  t377 = extract<31:24>(v2997)
  t378 = extract<23:16>(v2997)
  t379 = extract<15:8>(v2997)
  t380 = extract<63:56>(v3010)
  t381 = extract<55:48>(v3010)
  t382 = extract<47:40>(v3010)
  t383 = extract<39:32>(v3010)
  t384 = extract<31:24>(v3010)
  t385 = extract<23:16>(v3010)
  t386 = extract<15:8>(v3010)
  t387 = extract<63:56>(v3036)
  t388 = extract<55:48>(v3036)
  t389 = extract<47:40>(v3036)
  t390 = extract<39:32>(v3036)
  t391 = extract<31:24>(v3036)
  t392 = extract<23:16>(v3036)
  t393 = extract<15:8>(v3036)
  t394 = extract<63:56>(v3099)
  t395 = extract<55:48>(v3099)
  t396 = extract<47:40>(v3099)
  t397 = extract<39:32>(v3099)
  t398 = extract<31:24>(v3099)
  t399 = extract<23:16>(v3099)
  t400 = extract<15:8>(v3099)
  t401 = extract<63:56>(v2963)
  t402 = extract<55:48>(v2963)
  t403 = extract<47:40>(v2963)
  t404 = extract<39:32>(v2963)
  t405 = extract<31:24>(v2963)
  t406 = extract<23:16>(v2963)
  t407 = extract<15:8>(v2963)
  t408 = extract<63:56>(v3164)
  t409 = extract<55:48>(v3164)
  t410 = extract<47:40>(v3164)
  t411 = extract<39:32>(v3164)
  t412 = extract<31:24>(v3164)
  t413 = extract<23:16>(v3164)
  t414 = extract<15:8>(v3164)
  t415 = extract<63:56>(v3205)
  t416 = extract<55:48>(v3205)
  t417 = extract<47:40>(v3205)
  t418 = extract<39:32>(v3205)
  t419 = extract<31:24>(v3205)
  t420 = extract<23:16>(v3205)
  t421 = extract<15:8>(v3205)
  t422 = extract<31:0>(v2963)
  t423 = extract<31:0>(v3010)
  t424 = extract<31:24>(v3433)
  t425 = extract<23:16>(v3433)
  t426 = extract<15:8>(v3433)
  t427 = extract<31:0>(v3433)
  t428 = extract<63:56>(v3291)
  t429 = extract<55:48>(v3291)
  t430 = extract<47:40>(v3291)
  t431 = extract<39:32>(v3291)
  t432 = extract<31:0>((0x1 + v3291))
  t433 = (0x400 - v3517)
  t434 = (v3290 + 0x1)
  t435 = extract<31:24>(v3552)
  t436 = extract<23:16>(v3552)
  t437 = extract<15:8>(v3552)
  t438 = extract<63:56>(v2835)
  t439 = extract<55:48>(v2835)
  t440 = extract<47:40>(v2835)
  t441 = extract<39:32>(v2835)
  t442 = extract<31:24>(v2835)
  t443 = extract<23:16>(v2835)
  t444 = extract<15:8>(v2835)
  t445 = extract<63:56>(v3692)
  t446 = extract<55:48>(v3692)
  t447 = extract<47:40>(v3692)
  t448 = extract<39:32>(v3692)
  t449 = extract<31:24>(v3692)
  t450 = extract<23:16>(v3692)
  t451 = extract<15:8>(v3692)
  t452 = extract<63:56>(v3768)
  t453 = extract<55:48>(v3768)
  t454 = extract<47:40>(v3768)
  t455 = extract<39:32>(v3768)
  t456 = extract<31:24>(v3768)
  t457 = extract<23:16>(v3768)
  t458 = extract<15:8>(v3768)
  t459 = extract<63:56>(v3806)
  t460 = extract<55:48>(v3806)
  t461 = extract<47:40>(v3806)
  t462 = extract<39:32>(v3806)
  t463 = extract<31:24>(v3806)
  t464 = extract<23:16>(v3806)
  t465 = extract<15:8>(v3806)
  t466 = extract<63:56>(v4122)
  t467 = extract<55:48>(v4122)
  t468 = extract<47:40>(v4122)
  t469 = extract<39:32>(v4122)
  t470 = extract<31:24>(v4122)
  t471 = extract<23:16>(v4122)
  t472 = extract<15:8>(v4122)
  t473 = (v4290 - v4297)
  t474 = ((v4305 == 1) ? 0x1 : 0x0)
  t475 = extract<63:56>(v4004)
  t476 = extract<55:48>(v4004)
  t477 = extract<47:40>(v4004)
  t478 = extract<39:32>(v4004)
  t479 = extract<63:56>(v4093)
  t480 = extract<55:48>(v4093)
  t481 = extract<47:40>(v4093)
  t482 = extract<39:32>(v4093)
  t483 = extract<31:24>(v4093)
  t484 = extract<23:16>(v4093)
  t485 = extract<15:8>(v4093)
  t486 = (v4375 - v4393)
  t487 = ((v4401 == 1) ? 0x1 : 0x0)
  t488 = extract<31:0>(v4403)
  t489 = (v4468 - v4475)
  t490 = ((v4490 == 1) ? 0x1 : 0x0)
  t491 = extract<31:0>(v4492)
  t492 = (((v4401 == 1) ? 0x1 : 0x0) & ((v4305 == 1) ? 0x1 : 0x0))
  t493 = zext<?>(v4521)
  t494 = (v4522 & extract<31:0>(v4492))
  t495 = extract<63:56>(v4526)
  t496 = extract<55:48>(v4526)
  t497 = extract<47:40>(v4526)
  t498 = extract<39:32>(v4526)
  t499 = extract<31:24>(v4525)
  t500 = extract<23:16>(v4525)
  t501 = extract<15:8>(v4525)
  t502 = extract<63:56>(v4813)
  t503 = extract<55:48>(v4813)
  t504 = extract<47:40>(v4813)
  t505 = extract<39:32>(v4813)
  t506 = extract<31:24>(v4813)
  t507 = extract<23:16>(v4813)
  t508 = extract<15:8>(v4813)
  t509 = (v4906 - v4913)
  t510 = (extract<31:0>(v4925) & extract<31:0>(v4855))
  t511 = extract<63:56>(v4928)
  t512 = extract<55:48>(v4928)
  t513 = extract<47:40>(v4928)
  t514 = extract<39:32>(v4928)
  t515 = extract<31:24>(v4927)
  t516 = extract<23:16>(v4927)
  t517 = extract<15:8>(v4927)
  t518 = extract<63:56>(v5591)
  t519 = extract<55:48>(v5591)
  t520 = extract<47:40>(v5591)
  t521 = extract<39:32>(v5591)
  t522 = extract<31:24>(v5591)
  t523 = extract<23:16>(v5591)
  t524 = extract<15:8>(v5591)
  t525 = extract<63:56>(v5669)
  t526 = extract<55:48>(v5669)
  t527 = extract<47:40>(v5669)
  t528 = extract<39:32>(v5669)
  t529 = extract<31:24>(v5669)
  t530 = extract<23:16>(v5669)
  t531 = extract<15:8>(v5669)
  t532 = extract<63:56>(v5707)
  t533 = extract<55:48>(v5707)
  t534 = extract<47:40>(v5707)
  t535 = extract<39:32>(v5707)
  t536 = extract<31:24>(v5707)
  t537 = extract<23:16>(v5707)
  t538 = extract<15:8>(v5707)
  t539 = extract<63:56>(v6049)
  t540 = extract<55:48>(v6049)
  t541 = extract<47:40>(v6049)
  t542 = extract<39:32>(v6049)
  t543 = extract<31:24>(v6049)
  t544 = extract<23:16>(v6049)
  t545 = extract<15:8>(v6049)
  t546 = extract<63:56>(v6088)
  t547 = extract<55:48>(v6088)
  t548 = extract<47:40>(v6088)
  t549 = extract<39:32>(v6088)
  t550 = extract<31:24>(v6088)
  t551 = extract<23:16>(v6088)
  t552 = extract<15:8>(v6088)
  t553 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3143, v3144, v3145, v3146, v3561, v3562, v3563, v3564)
  t554 = extract<63:56>(v6925)
  t555 = extract<55:48>(v6925)
  t556 = extract<47:40>(v6925)
  t557 = extract<39:32>(v6925)
  t558 = extract<31:24>(v6925)
  t559 = extract<23:16>(v6925)
  t560 = extract<15:8>(v6925)
  t561 = concat(extract<31:0>((v6175 >> 0x60)), extract<31:0>((v6175 >> 0x40)), extract<31:0>((v6175 >> 0x60)), extract<31:0>((v6175 >> 0x40)))
  t562 = ((((v4490 == 1) ? 0x1 : 0x0) & ((v4305 == 1) ? 0x1 : 0x0)) & ((v4401 == 1) ? 0x1 : 0x0))
  t563 = zext<?>(v7167)
  t564 = extract<63:56>(v7205)
  t565 = extract<55:48>(v7205)
  t566 = extract<47:40>(v7205)
  t567 = extract<39:32>(v7205)
  t568 = extract<31:24>(v7205)
  t569 = extract<23:16>(v7205)
  t570 = extract<15:8>(v7205)
  t571 = extract<63:56>(v7229)
  t572 = extract<55:48>(v7229)
  t573 = extract<47:40>(v7229)
  t574 = extract<39:32>(v7229)
  t575 = extract<31:24>(v7229)
  t576 = extract<23:16>(v7229)
  t577 = extract<15:8>(v7229)
  t578 = extract<63:56>(v6960)
  t579 = extract<55:48>(v6960)
  t580 = extract<47:40>(v6960)
  t581 = extract<39:32>(v6960)
  t582 = extract<31:24>(v6960)
  t583 = extract<23:16>(v6960)
  t584 = extract<15:8>(v6960)
  t585 = extract<63:56>(v6994)
  t586 = extract<55:48>(v6994)
  t587 = extract<47:40>(v6994)
  t588 = extract<39:32>(v6994)
  t589 = extract<31:24>(v6994)
  t590 = extract<23:16>(v6994)
  t591 = extract<15:8>(v6994)
  t592 = extract<63:56>(v7034)
  t593 = extract<55:48>(v7034)
  t594 = extract<47:40>(v7034)
  t595 = extract<39:32>(v7034)
  t596 = extract<31:24>(v7034)
  t597 = extract<23:16>(v7034)
  t598 = extract<15:8>(v7034)
  t599 = extract<63:56>(v7068)
  t600 = extract<55:48>(v7068)
  t601 = extract<47:40>(v7068)
  t602 = extract<39:32>(v7068)
  t603 = extract<31:24>(v7068)
  t604 = extract<23:16>(v7068)
  t605 = extract<15:8>(v7068)
  t606 = extract<63:56>(v7102)
  t607 = extract<55:48>(v7102)
  t608 = extract<47:40>(v7102)
  t609 = extract<39:32>(v7102)
  t610 = extract<31:24>(v7102)
  t611 = extract<23:16>(v7102)
  t612 = extract<15:8>(v7102)
  t613 = (0x1 | ((v7201 == 0) ? 0x1 : 0x0))
  t614 = zext<?>(v7308)
  t615 = extract<63:56>(v7477)
  t616 = extract<55:48>(v7477)
  t617 = extract<47:40>(v7477)
  t618 = extract<39:32>(v7477)
  t619 = extract<31:24>(v7477)
  t620 = extract<23:16>(v7477)
  t621 = extract<15:8>(v7477)
  t622 = extract<63:56>(v7641)
  t623 = extract<55:48>(v7641)
  t624 = extract<47:40>(v7641)
  t625 = extract<39:32>(v7641)
  t626 = extract<31:24>(v7641)
  t627 = extract<23:16>(v7641)
  t628 = extract<15:8>(v7641)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811d6c83: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808d4273: mov rbp, rsp
    rbp = v2770;

    // 0x1808d427d: mov rsi, r12
    rsi = v2673;

    // 0x1808d4280: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808d428b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1808d4294: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808d429d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1808d42a5: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1808d42ad: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1808d42ed: mov rcx, r12
    rcx = v2881;

    // 0x1808d4303: imul rdx, rdi
    rdx = v2903;

    // 0x1808d4307: mov r14, rdi
    r14 = v2879;

    // 0x1808d432b: add rdx, r11
    rdx = t1;

    // 0x1808d432e: add rdx, rcx
    rdx = t2;

    // 0x1808d4331: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x1808d433c: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x1808d4347: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x1808d4355: mov rbx, qword ptr [rsi + 0xb8]
    rbx = v2054;

    // 0x1808d4371: mov rdi, qword ptr [rsi + 0x138]
    rdi = v2053;

    // 0x1808d439b: mov r9, qword ptr [rsi + 0x170]
    r9 = v2411;

    // 0x1808d43b0: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x1808d43da: mov rsi, qword ptr [rsi + 0x120]
    rsi = v2058;

    // 0x1808d43fc: mov rcx, r12
    rcx = v2881;

    // 0x1808d43ff: sub rcx, r11
    rcx = t3;

    // 0x1808d4402: mov rdx, rcx
    rdx = v3164;

    // 0x1808d4405: mov r15, rcx
    r15 = v3164;

    // 0x1808d440c: sub rdx, rax
    rdx = t4;

    // 0x1808d4419: add rcx, rdx
    rcx = t5;

    // 0x1808d441c: xor rsi, rdi
    rsi = t6;

    // 0x1808d4426: imul rcx, r14
    rcx = v3197;

    // 0x1808d442a: lea rsi, [rax + r11]
    rsi = t7;

    // 0x1808d442e: add rsi, rcx
    rsi = t8;

    // 0x1808d4469: lea rdx, [rsi + rdi]
    rdx = t9;

    // 0x1808d446d: mov r14d, dword ptr [rdi + rsi]
    r14 = t10;

    // 0x1808d4495: mov rsi, rdi
    rsi = v3312;

    // 0x1808d44b0: mov rdi, r8
    rdi = v2833;

    // 0x1808d44b3: mov r9, r8
    r9 = v2833;

    // 0x1808d44f2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x1808d4507: mov r8, r9
    r8 = v3363;

    // 0x1808d4511: sub r8, r11
    r8 = t11;

    // 0x1808d4514: add r8, rsi
    r8 = t12;

    // 0x1808d4517: sub r8, rax
    r8 = t13;

    // 0x1808d451a: sub r8, rcx
    r8 = t14;

    // 0x1808d4527: add rax, r8
    rax = t15;

    // 0x1808d4531: lea ecx, [r14 + 1]
    rcx = t16;

    // 0x1808d4535: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3023;

    // 0x1808d453c: sub esi, ecx
    rsi = t17;

    // 0x1808d454d: lea ecx, [rsi + r14]
    rcx = t10;

    // 0x1808d4551: inc ecx
    rcx = t18;

    // 0x1808d4583: mov rax, rdx
    rax = v3593;

    // 0x1808d4595: sub rsi, r11
    rsi = t19;

    // 0x1808d4598: add rsi, rax
    rsi = v3649;

    // 0x1808d459b: sub r11, r12
    r11 = t20;

    // 0x1808d45ab: add rcx, r11
    rcx = t21;

    // 0x1808d45b8: add rdx, rcx
    rdx = t22;

    // 0x1808d45ed: add rcx, r11
    rcx = t23;

    // 0x1808d45fa: add rdx, rcx
    rdx = t24;

    // 0x1808d460e: add rcx, r11
    rcx = t25;

    // 0x1808d461b: add rdx, rcx
    rdx = t26;

    // 0x1808d4671: add rcx, r11
    rcx = t27;

    // 0x1808d467e: add r14, rcx
    r14 = t28;

    // 0x1808d46cc: mov r15d, dword ptr [rbp - 0xb0]
    r15 = t29;

    // 0x1808d46dd: mov r8, r15
    r8 = v4004;

    // 0x1808d46e0: xor r8, r10
    r8 = t30;

    // 0x1808d46e3: imul r8, r10
    r8 = t31;

    // 0x1808d46e7: mov rcx, r8
    rcx = v4017;

    // 0x1808d46ea: shr rcx, 0x3c
    rcx = t32;

    // 0x1808d46ee: mov rax, r8
    rax = v4017;

    // 0x1808d46f1: shr rax, 0x20
    rax = t33;

    // 0x1808d46f5: shr rax, cl
    rax = t34;

    // 0x1808d4702: mov r11, r15
    r11 = v4004;

    // 0x1808d4705: xor r11, r9
    r11 = t35;

    // 0x1808d4708: imul r11, r9
    r11 = t36;

    // 0x1808d470c: mov rcx, r11
    rcx = v4057;

    // 0x1808d470f: shr rcx, 0x3c
    rcx = t37;

    // 0x1808d4713: mov rbx, r11
    rbx = v4057;

    // 0x1808d4716: shr rbx, 0x20
    rbx = t38;

    // 0x1808d471a: shr rbx, cl
    rbx = t39;

    // 0x1808d471d: xor rax, r8
    rax = t40;

    // 0x1808d4720: imul rax, r10
    rax = t41;

    // 0x1808d4724: xor rbx, r11
    rbx = t42;

    // 0x1808d4727: imul rbx, r9
    rbx = t43;

    // 0x1808d472b: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3657;

    // 0x1808d4730: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3164;

    // 0x1808d4734: sub rcx, rsi
    rcx = t44;

    // 0x1808d4737: add rsi, qword ptr [rbp - 0xa8]
    rsi = t45;

    // 0x1808d4745: mov r10, qword ptr [rbp - 0x90]
    r10 = v3284;

    // 0x1808d4754: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3692;

    // 0x1808d4760: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3730;

    // 0x1808d476c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3768;

    // 0x1808d4778: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3806;

    // 0x1808d4784: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3844;

    // 0x1808d47b1: mov r14, r10
    r14 = v4141;

    // 0x1808d47b4: xor rbx, rax
    rbx = t46;

    // 0x1808d47c4: sete bl
    rbx = t47;

    // 0x1808d47db: mov r8, r15
    r8 = v4004;

    // 0x1808d47de: xor r8, rsi
    r8 = t48;

    // 0x1808d47e1: imul r8, rsi
    r8 = t49;

    // 0x1808d47e5: mov rcx, r8
    rcx = v4335;

    // 0x1808d47e8: shr rcx, 0x3c
    rcx = t50;

    // 0x1808d47ec: mov r9, r8
    r9 = v4335;

    // 0x1808d47ef: shr r9, 0x20
    r9 = t51;

    // 0x1808d47f3: shr r9, cl
    r9 = t52;

    // 0x1808d47f6: xor r9, r8
    r9 = t53;

    // 0x1808d47f9: imul r9, rsi
    r9 = t54;

    // 0x1808d47fd: xor r9, rax
    r9 = t55;

    // 0x1808d4811: sete r11b
    r11 = t56;

    // 0x1808d4823: xor r15, rsi
    r15 = t57;

    // 0x1808d4826: imul r15, rsi
    r15 = t58;

    // 0x1808d482a: mov rcx, r15
    rcx = v4418;

    // 0x1808d482d: shr rcx, 0x3c
    rcx = t59;

    // 0x1808d4831: mov r9, r15
    r9 = v4418;

    // 0x1808d4834: shr r9, 0x20
    r9 = t60;

    // 0x1808d4838: shr r9, cl
    r9 = t61;

    // 0x1808d483b: xor r9, r15
    r9 = t62;

    // 0x1808d483e: imul r9, rsi
    r9 = t63;

    // 0x1808d4842: mov ecx, r11d
    rcx = t64;

    // 0x1808d4845: and cl, bl
    rcx = t65;

    // 0x1808d4847: xor r9, rax
    r9 = t66;

    // 0x1808d4859: sete bl
    rbx = t67;

    // 0x1808d4870: mov r9, rsi
    r9 = v4511;

    // 0x1808d4873: movzx eax, cl
    rax = t68;

    // 0x1808d4876: and eax, ebx
    rax = t69;

    // 0x1808d4886: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3291;

    // 0x1808d488d: mov rsi, r10
    rsi = v4546;

    // 0x1808d4890: xor rsi, rdx
    rsi = t70;

    // 0x1808d4893: imul rsi, rdx
    rsi = t71;

    // 0x1808d4897: mov rcx, rsi
    rcx = v4557;

    // 0x1808d489a: shr rcx, 0x3c
    rcx = t72;

    // 0x1808d489e: mov r8, rsi
    r8 = v4557;

    // 0x1808d48a1: shr r8, 0x20
    r8 = t73;

    // 0x1808d48a5: shr r8, cl
    r8 = t74;

    // 0x1808d48a8: imul r12, rax
    r12 = t75;

    // 0x1808d48ac: add r9, r12
    r9 = t76;

    // 0x1808d48af: mov rbx, r9
    rbx = v4590;

    // 0x1808d48b2: xor r8, rsi
    r8 = t77;

    // 0x1808d48b5: imul r8, rdx
    r8 = t78;

    // 0x1808d48b9: mov r11, r8
    r11 = v4607;

    // 0x1808d48c6: mov rsi, r10
    rsi = v4546;

    // 0x1808d48c9: xor rsi, rax
    rsi = t79;

    // 0x1808d48cc: imul rsi, rax
    rsi = t80;

    // 0x1808d48d0: mov rcx, rsi
    rcx = v4624;

    // 0x1808d48d3: shr rcx, 0x3c
    rcx = t81;

    // 0x1808d48d7: mov rdx, rsi
    rdx = v4624;

    // 0x1808d48da: shr rdx, 0x20
    rdx = t82;

    // 0x1808d48de: shr rdx, cl
    rdx = t83;

    // 0x1808d48eb: mov r8, r10
    r8 = v4546;

    // 0x1808d48ee: xor r8, rdi
    r8 = t84;

    // 0x1808d48f1: imul r8, rdi
    r8 = t85;

    // 0x1808d48f5: mov rcx, r8
    rcx = v4664;

    // 0x1808d48f8: shr rcx, 0x3c
    rcx = t86;

    // 0x1808d48fc: mov r9, r8
    r9 = v4664;

    // 0x1808d48ff: shr r9, 0x20
    r9 = t87;

    // 0x1808d4903: shr r9, cl
    r9 = t88;

    // 0x1808d4906: xor rdx, rsi
    rdx = t89;

    // 0x1808d4909: imul rdx, rax
    rdx = t90;

    // 0x1808d490d: xor r9, r8
    r9 = t91;

    // 0x1808d4910: imul r9, rdi
    r9 = t92;

    // 0x1808d4914: xor r9, rdx
    r9 = t93;

    // 0x1808d4921: xor rdi, r9
    rdi = t94;

    // 0x1808d492e: mov rsi, r10
    rsi = v4546;

    // 0x1808d4931: xor rsi, rax
    rsi = t95;

    // 0x1808d4934: imul rsi, rax
    rsi = t96;

    // 0x1808d4938: mov rcx, rsi
    rcx = v4742;

    // 0x1808d493b: shr rcx, 0x3c
    rcx = t97;

    // 0x1808d493f: mov r8, rsi
    r8 = v4742;

    // 0x1808d4942: shr r8, 0x20
    r8 = t98;

    // 0x1808d4946: shr r8, cl
    r8 = t99;

    // 0x1808d4949: xor r8, rsi
    r8 = t100;

    // 0x1808d494c: imul r8, rax
    r8 = t101;

    // 0x1808d4950: xor r8, rdx
    r8 = t102;

    // 0x1808d495d: xor rcx, r8
    rcx = t103;

    // 0x1808d496b: xor r11, rdx
    r11 = t104;

    // 0x1808d497f: add rax, r11
    rax = t105;

    // 0x1808d4984: or rcx, rdi
    rcx = t106;

    // 0x1808d4987: sete sil
    rsi = t107;

    // 0x1808d4995: xor r10, rdi
    r10 = t108;

    // 0x1808d4998: imul r10, rdi
    r10 = t109;

    // 0x1808d499c: mov rcx, r10
    rcx = v4866;

    // 0x1808d499f: shr rcx, 0x3c
    rcx = t110;

    // 0x1808d49a3: mov r9, r10
    r9 = v4866;

    // 0x1808d49a6: shr r9, 0x20
    r9 = t111;

    // 0x1808d49aa: shr r9, cl
    r9 = t112;

    // 0x1808d49ad: xor r9, r10
    r9 = t113;

    // 0x1808d49b0: imul r9, rdi
    r9 = t114;

    // 0x1808d49b4: xor r9, rdx
    r9 = t115;

    // 0x1808d49c9: sete cl
    rcx = t116;

    // 0x1808d49cc: and ecx, esi
    rcx = t117;

    // 0x1808d49ce: mov r10, rcx
    r10 = v4928;

    // 0x1808d49e2: mov r15, qword ptr [rbp - 0x38]
    r15 = v3593;

    // 0x1808d49e6: mov rsi, r15
    rsi = v4950;

    // 0x1808d49e9: xor rsi, rdi
    rsi = v4948;

    // 0x1808d49f0: mov rcx, rsi
    rcx = v4961;

    // 0x1808d49f7: mov rdx, rsi
    rdx = v4961;

    // 0x1808d49fe: shr rdx, cl
    rdx = v4976;

    // 0x1808d4a0e: mov r9, r15
    r9 = v4950;

    // 0x1808d4a11: xor r9, r8
    r9 = v4997;

    // 0x1808d4a18: mov rcx, r9
    rcx = v5008;

    // 0x1808d4a1f: mov rsi, r9
    rsi = v5008;

    // 0x1808d4a41: mov r8, r15
    r8 = v4950;

    // 0x1808d4a44: xor r8, rdi
    r8 = v5059;

    // 0x1808d4a4b: mov rcx, r8
    rcx = v5070;

    // 0x1808d4a52: mov r11, r8
    r11 = v5070;

    // 0x1808d4a69: mov rbx, rcx
    rbx = v5101;

    // 0x1808d4a8e: imul rax, r10
    rax = t118;

    // 0x1808d4a92: mov r13, qword ptr [rbp - 0x88]
    r13 = v2837;

    // 0x1808d4a9c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2879;

    // 0x1808d4ab1: sub rdi, rax
    rdi = t119;

    // 0x1808d4ab4: imul rdi, rcx
    rdi = v5189;

    // 0x1808d4ab8: mov rcx, rbx
    rcx = v5108;

    // 0x1808d4acb: mov r8, r15
    r8 = v4950;

    // 0x1808d4ace: xor r8, rdx
    r8 = v5212;

    // 0x1808d4ad5: mov rcx, r8
    rcx = v5223;

    // 0x1808d4adc: mov r11, r8
    r11 = v5223;

    // 0x1808d4af0: mov rbx, r9
    rbx = v5263;

    // 0x1808d4b08: mov r10, rcx
    r10 = v5295;

    // 0x1808d4b15: mov r11, r15
    r11 = v4950;

    // 0x1808d4b18: xor r11, rdx
    r11 = v5299;

    // 0x1808d4b1f: mov rcx, r11
    rcx = v5310;

    // 0x1808d4b26: mov r8, r11
    r8 = v5310;

    // 0x1808d4b4b: add rdi, rax
    rdi = t120;

    // 0x1808d4b4e: mov rax, r8
    rax = v5370;

    // 0x1808d4b51: sub rax, rdi
    rax = t121;

    // 0x1808d4b5e: add r8, rax
    r8 = t122;

    // 0x1808d4b6f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2807;

    // 0x1808d4b73: mov rbx, r10
    rbx = v5422;

    // 0x1808d4b76: xor rbx, rax
    rbx = t123;

    // 0x1808d4b79: imul rbx, rax
    rbx = t124;

    // 0x1808d4b7d: mov rcx, rbx
    rcx = v5433;

    // 0x1808d4b80: shr rcx, 0x3c
    rcx = t125;

    // 0x1808d4b84: mov r11, rbx
    r11 = v5433;

    // 0x1808d4b87: shr r11, 0x20
    r11 = t126;

    // 0x1808d4b8b: shr r11, cl
    r11 = t127;

    // 0x1808d4b98: sub rsi, rdi
    rsi = t128;

    // 0x1808d4b9b: sub rsi, r8
    rsi = v5464;

    // 0x1808d4b9e: xor r11, rbx
    r11 = t129;

    // 0x1808d4ba1: imul r11, rax
    r11 = t130;

    // 0x1808d4baf: mov r15, r10
    r15 = v5422;

    // 0x1808d4bb2: xor r15, rbx
    r15 = t131;

    // 0x1808d4bb5: imul r15, rbx
    r15 = t132;

    // 0x1808d4bb9: mov rcx, r15
    rcx = v5502;

    // 0x1808d4bbc: shr rcx, 0x3c
    rcx = t133;

    // 0x1808d4bc0: mov rdx, r15
    rdx = v5502;

    // 0x1808d4bc3: shr rdx, 0x20
    rdx = t134;

    // 0x1808d4bc7: shr rdx, cl
    rdx = t135;

    // 0x1808d4bca: xor rdx, r15
    rdx = t136;

    // 0x1808d4bcd: imul rdx, rbx
    rdx = t137;

    // 0x1808d4bd1: xor r11, rdx
    r11 = t138;

    // 0x1808d4bde: mov rax, r10
    rax = v5422;

    // 0x1808d4be1: xor rax, r15
    rax = t139;

    // 0x1808d4be4: imul rax, r15
    rax = t140;

    // 0x1808d4be8: mov rcx, rax
    rcx = v5560;

    // 0x1808d4beb: shr rcx, 0x3c
    rcx = t141;

    // 0x1808d4bef: mov rbx, rax
    rbx = v5560;

    // 0x1808d4bf2: shr rbx, 0x20
    rbx = t142;

    // 0x1808d4bf6: shr rbx, cl
    rbx = t143;

    // 0x1808d4c03: xor r12, r11
    r12 = t144;

    // 0x1808d4c0d: xor rbx, rax
    rbx = t145;

    // 0x1808d4c10: imul rbx, r15
    rbx = t146;

    // 0x1808d4c14: xor rbx, rdx
    rbx = t147;

    // 0x1808d4c21: mov r11, r10
    r11 = v5422;

    // 0x1808d4c24: xor r11, rax
    r11 = t148;

    // 0x1808d4c27: imul r11, rax
    r11 = t149;

    // 0x1808d4c2b: mov rcx, r11
    rcx = v5638;

    // 0x1808d4c2e: shr rcx, 0x3c
    rcx = t150;

    // 0x1808d4c32: mov r15, r11
    r15 = v5638;

    // 0x1808d4c35: shr r15, 0x20
    r15 = t151;

    // 0x1808d4c39: shr r15, cl
    r15 = t152;

    // 0x1808d4c46: xor rcx, rbx
    rcx = t153;

    // 0x1808d4c50: xor r15, r11
    r15 = t154;

    // 0x1808d4c53: imul r15, rax
    r15 = t155;

    // 0x1808d4c57: xor r15, rdx
    r15 = t156;

    // 0x1808d4c64: xor rax, r15
    rax = t157;

    // 0x1808d4c67: mov r11, rax
    r11 = v5707;

    // 0x1808d4c82: mov rax, rcx
    rax = v5669;

    // 0x1808d4c85: or rax, r12
    rax = t158;

    // 0x1808d4c8a: or rax, r11
    rax = t159;

    // 0x1808d4c8d: sete bl
    rbx = t160;

    // 0x1808d4c9a: mov r15, r10
    r15 = v5422;

    // 0x1808d4c9d: mov r12, r10
    r12 = v5422;

    // 0x1808d4ca0: xor r15, rax
    r15 = t161;

    // 0x1808d4ca3: imul r15, rax
    r15 = t162;

    // 0x1808d4ca7: mov rcx, r15
    rcx = v5791;

    // 0x1808d4caa: shr rcx, 0x3c
    rcx = t163;

    // 0x1808d4cae: mov r11, r15
    r11 = v5791;

    // 0x1808d4cb1: shr r11, 0x20
    r11 = t164;

    // 0x1808d4cb5: shr r11, cl
    r11 = t165;

    // 0x1808d4cb8: xor r11, r15
    r11 = t166;

    // 0x1808d4cbb: imul r11, rax
    r11 = t167;

    // 0x1808d4cbf: xor r11, rdx
    r11 = t168;

    // 0x1808d4cc2: sub r11, rdi
    r11 = t169;

    // 0x1808d4cc5: sub r11, r8
    r11 = v5838;

    // 0x1808d4cc8: sub r11, rsi
    r11 = v5846;

    // 0x1808d4cd5: mov rax, qword ptr [rbp - 0x98]
    rax = v4004;

    // 0x1808d4cdc: xor rax, rdx
    rax = t170;

    // 0x1808d4cdf: imul rax, rdx
    rax = t171;

    // 0x1808d4ce3: mov rcx, rax
    rcx = v5873;

    // 0x1808d4ce6: shr rcx, 0x3c
    rcx = t172;

    // 0x1808d4cea: mov r15, rax
    r15 = v5873;

    // 0x1808d4ced: shr r15, 0x20
    r15 = t173;

    // 0x1808d4cf1: shr r15, cl
    r15 = t174;

    // 0x1808d4cfe: add rcx, r11
    rcx = t175;

    // 0x1808d4d01: xor r15, rax
    r15 = t176;

    // 0x1808d4d04: imul r15, rdx
    r15 = t177;

    // 0x1808d4d08: xor r15, qword ptr [rbp - 0x40]
    r15 = t178;

    // 0x1808d4d13: sub r15, rdi
    r15 = t179;

    // 0x1808d4d16: sub r15, r8
    r15 = v5941;

    // 0x1808d4d19: sub r15, rsi
    r15 = v5949;

    // 0x1808d4d1c: sub r15, rcx
    r15 = v5957;

    // 0x1808d4d29: add rax, r15
    rax = t180;

    // 0x1808d4d2c: add rdi, qword ptr [rbp - 0xe8]
    rdi = t181;

    // 0x1808d4d33: add rdi, r8
    rdi = v5983;

    // 0x1808d4d36: add rdi, rsi
    rdi = v5991;

    // 0x1808d4d39: add rdi, rcx
    rdi = v5999;

    // 0x1808d4d46: add rdx, rdi
    rdx = t182;

    // 0x1808d4d49: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4526;

    // 0x1808d4d58: add rdx, rax
    rdx = v6017;

    // 0x1808d4d70: sub r12, rax
    r12 = v5782;

    // 0x1808d4d94: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4122;

    // 0x1808d4d9b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4143;

    // 0x1808d4dae: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4160;

    // 0x1808d4db2: movups xmm0, xmmword ptr [rdx + rsi]
    zmm0 = t183;

    // 0x1808d4db6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4177;

    // 0x1808d4dbe: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4194;

    // 0x1808d4dc2: movups xmm0, xmmword ptr [rdx + rsi]
    zmm0 = t183;

    // 0x1808d4dc6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4211;

    // 0x1808d4dca: movdqu xmm1, xmmword ptr [rdx + rsi]
    zmm1 = t183;

    // 0x1808d4dcf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4228;

    // 0x1808d4dd7: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4243;

    // 0x1808d4de3: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4258;

    // 0x1808d4dea: movdqu xmm0, xmmword ptr [rdx + rsi]
    zmm0 = t183;

    // 0x1808d4def: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4273;

    // 0x1808d4e12: mov r8, qword ptr [rbp - 0x98]
    r8 = v4004;

    // 0x1808d4e19: sub rax, r8
    rax = t184;

    // 0x1808d4e26: add r11, rax
    r11 = t185;

    // 0x1808d4e29: mov r9, qword ptr [rbp - 0x10]
    r9 = v5341;

    // 0x1808d4e2d: or r9, qword ptr [rbp - 0x30]
    r9 = v5169;

    // 0x1808d4e31: imul r11, r9
    r11 = v6315;

    // 0x1808d4e42: add r11, r8
    r11 = t186;

    // 0x1808d4e45: sub rdx, r11
    rdx = t187;

    // 0x1808d4e52: mov rdi, r8
    rdi = v6303;

    // 0x1808d4e55: xor rdi, rax
    rdi = t188;

    // 0x1808d4e58: imul rdi, rax
    rdi = t189;

    // 0x1808d4e5c: mov rcx, rdi
    rcx = v6372;

    // 0x1808d4e5f: shr rcx, 0x3c
    rcx = t190;

    // 0x1808d4e63: mov rsi, rdi
    rsi = v6372;

    // 0x1808d4e66: shr rsi, 0x20
    rsi = t191;

    // 0x1808d4e6a: shr rsi, cl
    rsi = t192;

    // 0x1808d4e77: add r15, rdx
    r15 = t193;

    // 0x1808d4e84: xor r8, rdx
    r8 = t194;

    // 0x1808d4e87: imul r8, rdx
    r8 = t195;

    // 0x1808d4e8b: mov rcx, r8
    rcx = v6420;

    // 0x1808d4e8e: shr rcx, 0x3c
    rcx = t196;

    // 0x1808d4e92: mov r10, r8
    r10 = v6420;

    // 0x1808d4e95: shr r10, 0x20
    r10 = t197;

    // 0x1808d4e99: shr r10, cl
    r10 = t198;

    // 0x1808d4e9c: xor rsi, rdi
    rsi = t199;

    // 0x1808d4e9f: imul rsi, rax
    rsi = t200;

    // 0x1808d4ea3: xor r10, r8
    r10 = t201;

    // 0x1808d4ea6: imul r10, rdx
    r10 = t202;

    // 0x1808d4eaa: xor r10, rsi
    r10 = t203;

    // 0x1808d4ead: mov r12, qword ptr [rbp - 0x38]
    r12 = v5736;

    // 0x1808d4eb5: mov rax, qword ptr [rbp - 0x78]
    rax = v2820;

    // 0x1808d4eb9: sub rax, r11
    rax = t204;

    // 0x1808d4ebc: sub rax, r15
    rax = v6486;

    // 0x1808d4ec3: mov rcx, rax
    rcx = v6502;

    // 0x1808d4ed4: xor rax, r10
    rax = t205;

    // 0x1808d4ed7: sub rax, r11
    rax = t206;

    // 0x1808d4eda: sub rax, r15
    rax = v6528;

    // 0x1808d4edd: sub rax, rcx
    rax = v6536;

    // 0x1808d4eea: add rcx, rax
    rcx = t207;

    // 0x1808d4eed: mov r14, rcx
    r14 = v6554;

    // 0x1808d4f13: mov rax, qword ptr [rbp - 0xa8]
    rax = v2835;

    // 0x1808d4f1a: mov rsi, rax
    rsi = v6600;

    // 0x1808d4f1d: shr rsi, cl
    rsi = t208;

    // 0x1808d4f20: sub rsi, rax
    rsi = t209;

    // 0x1808d4f23: imul rsi, r9
    rsi = v6611;

    // 0x1808d4f27: add rsi, rax
    rsi = t210;

    // 0x1808d4f2a: and rdi, rax
    rdi = t211;

    // 0x1808d4f47: add rdi, rcx
    rdi = t212;

    // 0x1808d4f4a: imul rdi, r9
    rdi = v6657;

    // 0x1808d4f58: mov r8, qword ptr [rbp - 0x160]
    r8 = v2997;

    // 0x1808d4f5f: imul rdx, r8
    rdx = t213;

    // 0x1808d4f63: add rdx, rcx
    rdx = t214;

    // 0x1808d4f66: add rcx, r8
    rcx = t215;

    // 0x1808d4f73: xor r9, r10
    r9 = t216;

    // 0x1808d4f76: sub rdx, rdi
    rdx = t217;

    // 0x1808d4f79: sub rcx, rdi
    rcx = t218;

    // 0x1808d4f7c: add rdi, rax
    rdi = t219;

    // 0x1808d4f7f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3363;

    // 0x1808d4f86: sub r10, rdi
    r10 = t220;

    // 0x1808d4f89: add r10, r9
    r10 = t221;

    // 0x1808d4f8c: mov rax, r12
    rax = v6478;

    // 0x1808d4f93: sub rcx, rdx
    rcx = v6710;

    // 0x1808d4f9a: sub r10, rdx
    r10 = v6736;

    // 0x1808d4f9d: sub r10, rcx
    r10 = v6762;

    // 0x1808d4faa: add r8, r10
    r8 = t222;

    // 0x1808d4fad: mov r12, qword ptr [rbp - 0x50]
    r12 = v6027;

    // 0x1808d4fb5: mov r13, r14
    r13 = v6790;

    // 0x1808d4fc2: mov r9, qword ptr [rbp - 0x168]
    r9 = v2984;

    // 0x1808d4fc9: imul r10, r9
    r10 = t223;

    // 0x1808d4fcd: sub r10, rsi
    r10 = t224;

    // 0x1808d4fd4: mov r14, rax
    r14 = v6744;

    // 0x1808d4fd7: sub r9, rsi
    r9 = t225;

    // 0x1808d4fda: sub r9, r10
    r9 = v6818;

    // 0x1808d4fe1: mov rax, qword ptr [rbp - 0xf0]
    rax = v3099;

    // 0x1808d4fe8: sub rax, rsi
    rax = t226;

    // 0x1808d4feb: sub rax, r10
    rax = v6840;

    // 0x1808d4fee: sub rax, r9
    rax = v6848;

    // 0x1808d4ff9: or r12, rbx
    r12 = v5930;

    // 0x1808d4ffc: mov rbx, r12
    rbx = v6872;

    // 0x1808d4fff: or rbx, r14
    rbx = v6816;

    // 0x1808d5007: or r14, rbx
    r14 = v6881;

    // 0x1808d500f: add r14, qword ptr [rbp - 0xf8]
    r14 = v6075;

    // 0x1808d5016: add r15, r11
    r15 = v6345;

    // 0x1808d5019: add r15, qword ptr [rbp - 0x78]
    r15 = v6909;

    // 0x1808d501d: add r15, r13
    r15 = v6917;

    // 0x1808d5024: add r10, rsi
    r10 = v6623;

    // 0x1808d5027: add r10, r9
    r10 = v6944;

    // 0x1808d502a: add r10, rax
    r10 = v6952;

    // 0x1808d502d: add rdi, rdx
    rdi = v6718;

    // 0x1808d5030: add rdi, rcx
    rdi = v6968;

    // 0x1808d503d: add rdx, rdi
    rdx = t227;

    // 0x1808d5040: add rdx, r8
    rdx = v6986;

    // 0x1808d5043: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3254;

    // 0x1808d504a: or rsi, qword ptr [rbp - 0x48]
    rsi = v7002;

    // 0x1808d504e: or rsi, r12
    rsi = v7004;

    // 0x1808d505b: imul rax, rsi
    rax = v7018;

    // 0x1808d506c: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v3010;

    // 0x1808d5074: mov rax, qword ptr [rbp - 0xc0]
    rax = v3023;

    // 0x1808d507b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3291;

    // 0x1808d5082: sub rax, rdi
    rax = t228;

    // 0x1808d5085: or rbx, qword ptr [rbp - 0x30]
    rbx = v5169;

    // 0x1808d5089: or rbx, qword ptr [rbp - 0x10]
    rbx = v7050;

    // 0x1808d508d: imul rbx, rax
    rbx = v7042;

    // 0x1808d5091: add rbx, rdi
    rbx = t229;

    // 0x1808d509e: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3205;

    // 0x1808d50a5: imul rax, rdi
    rax = t230;

    // 0x1808d50b3: imul r8, rdi
    r8 = t231;

    // 0x1808d50b7: add r8, qword ptr [rbp - 0x180]
    r8 = t232;

    // 0x1808d50be: imul r8, rsi
    r8 = v7090;

    // 0x1808d50c2: add r8, rax
    r8 = t233;

    // 0x1808d50c5: pshufd xmm2, xmm1, 0xee
    zmm2 = t234;

    // 0x1808d50ca: movq rax, xmm1
    rax = t235;

    // 0x1808d50cf: sub rax, qword ptr [rbp - 0xd0]
    rax = v7113;

    // 0x1808d50d6: movq rdi, xmm2
    rdi = t236;

    // 0x1808d50db: sbb rdi, qword ptr [rbp - 0xd8]
    rdi = t237;

    // 0x1808d50e2: mov r9, qword ptr [rbp - 0x170]
    r9 = v3312;

    // 0x1808d50e9: mov r11, qword ptr [rbp - 0x148]
    r11 = v4798;

    // 0x1808d50fb: mov r9d, dword ptr [rbp - 0x7c]
    r9 = t238;

    // 0x1808d50ff: and r9b, byte ptr [rbp - 2]
    r9 = t239;

    // 0x1808d5103: and r9b, byte ptr [rbp - 3]
    r9 = t240;

    // 0x1808d5107: movzx r11d, r9b
    r11 = t241;

    // 0x1808d510b: mov r15, qword ptr [rbp - 0x90]
    r15 = v3284;

    // 0x1808d511c: mov r9, qword ptr [rbp - 0x108]
    r9 = v5707;

    // 0x1808d5123: or r9, qword ptr [rbp - 0x110]
    r9 = t242;

    // 0x1808d512a: or r9, qword ptr [rbp - 0x118]
    r9 = t243;

    // 0x1808d5131: mov r9, qword ptr [rbp - 0x188]
    r9 = v2792;

    // 0x1808d5138: mov r13, qword ptr [rbp - 0x40]
    r13 = v6049;

    // 0x1808d5143: mov r14, qword ptr [rbp - 0x18]
    r14 = v6925;

    // 0x1808d516b: setne cl
    rcx = t244;

    // 0x1808d516e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3254;

    // 0x1808d5175: or dl, cl
    rdx = t245;

    // 0x1808d5177: movzx ecx, dl
    rcx = t246;

    // 0x1808d5187: or rdi, rdx
    rdi = v7327;

    // 0x1808d518a: add rax, qword ptr [rbp - 0xd0]
    rax = v3062;

    // 0x1808d51b8: mov r8, qword ptr [rbp - 0x20]
    r8 = v6158;

    // 0x1808d51bc: sub rax, r8
    rax = v7382;

    // 0x1808d51cc: mov r10, qword ptr [rbp - 0x38]
    r10 = v5736;

    // 0x1808d51d4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3075;

    // 0x1808d51db: sub rdi, r8
    rdi = v7412;

    // 0x1808d51de: sub rdi, rdx
    rdi = v7414;

    // 0x1808d51e5: add rdi, rdx
    rdi = v7408;

    // 0x1808d51e8: add rdi, r8
    rdi = v7386;

    // 0x1808d51fc: add rax, qword ptr [rbp - 0xf0]
    rax = t247;

    // 0x1808d5203: imul rax, rsi
    rax = v7463;

    // 0x1808d5211: add rdx, rax
    rdx = t248;

    // 0x1808d5214: pshufd xmm1, xmm0, 0xee
    zmm1 = t249;

    // 0x1808d5219: movq rax, xmm0
    rax = t235;

    // 0x1808d521e: mov r8, qword ptr [rbp - 0x190]
    r8 = v3125;

    // 0x1808d5225: sub rax, r8
    rax = v7488;

    // 0x1808d5228: movq rsi, xmm1
    rsi = t250;

    // 0x1808d522d: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3112;

    // 0x1808d5234: sbb rsi, rdi
    rsi = t251;

    // 0x1808d5246: add rax, r8
    rax = v7490;

    // 0x1808d525a: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4813;

    // 0x1808d5261: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5370;

    // 0x1808d5268: sub rdx, rcx
    rdx = t252;

    // 0x1808d5275: add rax, rdx
    rax = t253;

    // 0x1808d5278: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5341;

    // 0x1808d5280: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2794;

    // 0x1808d5287: add rcx, rdx
    rcx = t254;

    // 0x1808d528a: add rcx, rax
    rcx = v7599;

    // 0x1808d5297: sub rax, rcx
    rax = t255;

    // 0x1808d529a: mov rsi, rcx
    rsi = v7607;

    // 0x1808d52a7: add rcx, rsi
    rcx = t256;

    // 0x1808d52ae: add rcx, rax
    rcx = v7629;

    // 0x1808d52d6: mov rax, qword ptr [rbp - 0x150]
    rax = v4928;

    // 0x1808d52dd: imul rcx, rax
    rcx = t257;

    // 0x1808d52e1: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t258;

    // 0x1808d52f2: imul rdx, rax
    rdx = t259;

    // 0x1808d5300: add rax, rdx
    rax = t260;

    // 0x1808d5303: imul rax, qword ptr [rbp - 0x30]
    rax = v7705;

    // 0x1808d5308: sub rdx, rax
    rdx = t261;

    // 0x1808d5315: add rsi, rdx
    rsi = t262;

    // 0x1808d531c: sub rdx, rsi
    rdx = v7717;

    // 0x1808d5329: add rdi, rdx
    rdi = t263;

    // 0x1808d5330: sub rdx, rdi
    rdx = v7739;

    // 0x1808d533d: add r8, rdx
    r8 = t264;

    // 0x1808d5344: add rax, rcx
    rax = t265;

    // 0x1808d5347: add rax, rsi
    rax = v7783;

    // 0x1808d534a: add rax, rdi
    rax = v7791;

    // 0x1808d534d: add rax, r8
    rax = v7799;

    // 0x1808d535a: add rcx, rax
    rcx = t266;

    // 0x1808d535d: add rcx, qword ptr [rbp - 0x40]
    rcx = t267;

    // 0x1808d5361: mov r12, r9
    r12 = v7203;

    // 0x1808d536b: pop rbp
    rbp = v2057;

    // 0x18039f0bd: mov rsp, r12
    rsp = v7833;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6901;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7229;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6960;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6994;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7034;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7068;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7102;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7442;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7477;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039f0cd: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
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
    *(uint8_t*)0x7fff001fee7f = t275;
    *(uint8_t*)0x7fff001fee7e = t276;
    *(uint8_t*)0x7fff001fee7d = t277;
    *(uint8_t*)0x7fff001fee7c = t278;
    *(uint8_t*)0x7fff001fee7b = t279;
    *(uint8_t*)0x7fff001fee7a = t280;
    *(uint8_t*)0x7fff001fee79 = t281;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001feebf = t289;
    *(uint8_t*)0x7fff001feebe = t290;
    *(uint8_t*)0x7fff001feebd = t291;
    *(uint8_t*)0x7fff001feebc = t292;
    *(uint8_t*)0x7fff001feebb = t293;
    *(uint8_t*)0x7fff001feeba = t294;
    *(uint8_t*)0x7fff001feeb9 = t295;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t296;
    *(uint8_t*)0x7fff001feec6 = t297;
    *(uint8_t*)0x7fff001feec5 = t298;
    *(uint8_t*)0x7fff001feec4 = t299;
    *(uint8_t*)0x7fff001feec3 = t300;
    *(uint8_t*)0x7fff001feec2 = t301;
    *(uint8_t*)0x7fff001feec1 = t302;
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
    *(uint8_t*)0x7fff001feee7 = t303;
    *(uint8_t*)0x7fff001feee6 = t304;
    *(uint8_t*)0x7fff001feee5 = t305;
    *(uint8_t*)0x7fff001feee4 = t306;
    *(uint8_t*)0x7fff001feee3 = t307;
    *(uint8_t*)0x7fff001feee2 = t308;
    *(uint8_t*)0x7fff001feee1 = t309;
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
    *(uint8_t*)0x7fff001feeff = t310;
    *(uint8_t*)0x7fff001feefe = t311;
    *(uint8_t*)0x7fff001feefd = t312;
    *(uint8_t*)0x7fff001feefc = t313;
    *(uint8_t*)0x7fff001feefb = t314;
    *(uint8_t*)0x7fff001feefa = t315;
    *(uint8_t*)0x7fff001feef9 = t316;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t317;
    *(uint8_t*)0x7fff001fef0e = t318;
    *(uint8_t*)0x7fff001fef0d = t319;
    *(uint8_t*)0x7fff001fef0c = t320;
    *(uint8_t*)0x7fff001fef0b = t321;
    *(uint8_t*)0x7fff001fef0a = t322;
    *(uint8_t*)0x7fff001fef09 = t323;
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
    *(uint8_t*)0x7fff001fef37 = t324;
    *(uint8_t*)0x7fff001fef36 = t325;
    *(uint8_t*)0x7fff001fef35 = t326;
    *(uint8_t*)0x7fff001fef34 = t327;
    *(uint8_t*)0x7fff001fef33 = t328;
    *(uint8_t*)0x7fff001fef32 = t329;
    *(uint8_t*)0x7fff001fef31 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef7f = t338;
    *(uint8_t*)0x7fff001fef7e = t339;
    *(uint8_t*)0x7fff001fef7d = t340;
    *(uint8_t*)0x7fff001fef7c = t341;
    *(uint8_t*)0x7fff001fef7b = t342;
    *(uint8_t*)0x7fff001fef7a = t343;
    *(uint8_t*)0x7fff001fef79 = t344;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t345;
    *(uint8_t*)0x7fff001fefbe = t346;
    *(uint8_t*)0x7fff001fefbd = t347;
    *(uint8_t*)0x7fff001fefbc = t348;
    *(uint8_t*)0x7fff001fefbb = t349;
    *(uint8_t*)0x7fff001fefba = t350;
    *(uint8_t*)0x7fff001fefb9 = t351;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b9842: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811d6c94: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811d6ca5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808d4272: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808d4284: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xb9;
    *(uint8_t*)0x7fff001fed4e = 0x95;
    *(uint8_t*)0x7fff001fed4d = 0xe4;
    *(uint8_t*)0x7fff001fed4c = 0x92;
    *(uint8_t*)0x7fff001fed4b = 0x5f;
    *(uint8_t*)0x7fff001fed4a = 0xa6;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x1808d4290: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t352;
    *(uint8_t*)0x7fff001fee1e = t353;
    *(uint8_t*)0x7fff001fee1d = t354;
    *(uint8_t*)0x7fff001fee1c = t355;
    *(uint8_t*)0x7fff001fee1b = t356;
    *(uint8_t*)0x7fff001fee1a = t357;
    *(uint8_t*)0x7fff001fee19 = t358;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x1808d4299: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t359;
    *(uint8_t*)0x7fff001fedbe = t360;
    *(uint8_t*)0x7fff001fedbd = t361;
    *(uint8_t*)0x7fff001fedbc = t362;
    *(uint8_t*)0x7fff001fedbb = t363;
    *(uint8_t*)0x7fff001fedba = t364;
    *(uint8_t*)0x7fff001fedb9 = t365;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x1808d42cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6a5d2561a78c4c9;

    // 0x1808d42cf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1808d42df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6a5d2561a78c4ca;

    // 0x1808d430a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1808d4335: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v2971;

    // 0x1808d4340: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t366;
    *(uint8_t*)0x7fff001fecce = t367;
    *(uint8_t*)0x7fff001feccd = t368;
    *(uint8_t*)0x7fff001feccc = t369;
    *(uint8_t*)0x7fff001feccb = t370;
    *(uint8_t*)0x7fff001fecca = t371;
    *(uint8_t*)0x7fff001fecc9 = t372;
    *(uint64_t*)0x7fff001fecc8 = v2984;

    // 0x1808d434e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t373;
    *(uint8_t*)0x7fff001fecd6 = t374;
    *(uint8_t*)0x7fff001fecd5 = t375;
    *(uint8_t*)0x7fff001fecd4 = t376;
    *(uint8_t*)0x7fff001fecd3 = t377;
    *(uint8_t*)0x7fff001fecd2 = t378;
    *(uint8_t*)0x7fff001fecd1 = t379;
    *(uint64_t*)0x7fff001fecd0 = v2997;

    // 0x1808d435c: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t380;
    *(uint8_t*)0x7fff001fed86 = t381;
    *(uint8_t*)0x7fff001fed85 = t382;
    *(uint8_t*)0x7fff001fed84 = t383;
    *(uint8_t*)0x7fff001fed83 = t384;
    *(uint8_t*)0x7fff001fed82 = t385;
    *(uint8_t*)0x7fff001fed81 = t386;
    *(uint64_t*)0x7fff001fed80 = v3010;

    // 0x1808d436a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x1808d4378: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t387;
    *(uint8_t*)0x7fff001fecb6 = t388;
    *(uint8_t*)0x7fff001fecb5 = t389;
    *(uint8_t*)0x7fff001fecb4 = t390;
    *(uint8_t*)0x7fff001fecb3 = t391;
    *(uint8_t*)0x7fff001fecb2 = t392;
    *(uint8_t*)0x7fff001fecb1 = t393;
    *(uint64_t*)0x7fff001fecb0 = v3036;

    // 0x1808d4386: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3049;

    // 0x1808d4394: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3062;

    // 0x1808d43a2: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3075;

    // 0x1808d43a9: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x1808d43b7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t394;
    *(uint8_t*)0x7fff001fed46 = t395;
    *(uint8_t*)0x7fff001fed45 = t396;
    *(uint8_t*)0x7fff001fed44 = t397;
    *(uint8_t*)0x7fff001fed43 = t398;
    *(uint8_t*)0x7fff001fed42 = t399;
    *(uint8_t*)0x7fff001fed41 = t400;
    *(uint64_t*)0x7fff001fed40 = v3099;

    // 0x1808d43c5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3112;

    // 0x1808d43d3: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3125;

    // 0x1808d43eb: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t401;
    *(uint8_t*)0x7fff001fec86 = t402;
    *(uint8_t*)0x7fff001fec85 = t403;
    *(uint8_t*)0x7fff001fec84 = t404;
    *(uint8_t*)0x7fff001fec83 = t405;
    *(uint8_t*)0x7fff001fec82 = t406;
    *(uint8_t*)0x7fff001fec81 = t407;
    *(uint64_t*)0x7fff001fec80 = v2963;

    // 0x1808d4408: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t408;
    *(uint8_t*)0x7fff001fee16 = t409;
    *(uint8_t*)0x7fff001fee15 = t410;
    *(uint8_t*)0x7fff001fee14 = t411;
    *(uint8_t*)0x7fff001fee13 = t412;
    *(uint8_t*)0x7fff001fee12 = t413;
    *(uint8_t*)0x7fff001fee11 = t414;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x1808d441f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t415;
    *(uint8_t*)0x7fff001fecbe = t416;
    *(uint8_t*)0x7fff001fecbd = t417;
    *(uint8_t*)0x7fff001fecbc = t418;
    *(uint8_t*)0x7fff001fecbb = t419;
    *(uint8_t*)0x7fff001fecba = t420;
    *(uint8_t*)0x7fff001fecb9 = t421;
    *(uint64_t*)0x7fff001fecb8 = v3205;

    // 0x1808d443d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xaf0f8853cee1d5ed;

    // 0x1808d4444: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3254;

    // 0x1808d4458: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xaf0f8853cee1d5ee;

    // 0x1808d446d: mov r14d, dword ptr [rdi + rsi]
    *(bytes<0>*)<sym> = t422;

    // 0x1808d448e: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0xa5;
    *(uint8_t*)0x7fff001fecc6 = 0x7c;
    *(uint8_t*)0x7fff001fecc5 = 0x24;
    *(uint8_t*)0x7fff001fecc4 = 0xd5;
    *(uint8_t*)0x7fff001fecc3 = 0x2;
    *(uint8_t*)0x7fff001fecc2 = 0xce;
    *(uint8_t*)0x7fff001fecc1 = 0x2f;
    *(uint64_t*)0x7fff001fecc0 = v3312;

    // 0x1808d44cd: mov dword ptr [r8 + r12], ebx
    *(uint8_t*)0x7fff001fec83 = t384;
    *(uint8_t*)0x7fff001fec82 = t385;
    *(uint8_t*)0x7fff001fec81 = t386;
    *(uint32_t*)0x7fff001fec80 = t423;

    // 0x1808d44f6: mov dword ptr [r8 + r12], esi
    *(uint8_t*)0x7fff001fec83 = t424;
    *(uint8_t*)0x7fff001fec82 = t425;
    *(uint8_t*)0x7fff001fec81 = t426;
    *(uint32_t*)0x7fff001fec80 = t427;

    // 0x1808d450a: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3363;

    // 0x1808d452a: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t405;
    *(uint8_t*)0x7fff001fed92 = t406;
    *(uint8_t*)0x7fff001fed91 = t407;
    *(uint64_t*)0x7fff001fed90 = v3291;

    // 0x1808d4531: lea ecx, [r14 + 1]
    *(bytes<0>*)<sym> = t432;

    // 0x1808d453c: sub esi, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x1808d453e: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3284;

    // 0x1808d4551: inc ecx
    *(bytes<0>*)<sym> = t434;

    // 0x1808d4553: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x7fff001fec83 = t435;
    *(uint8_t*)0x7fff001fec82 = t436;
    *(uint8_t*)0x7fff001fec81 = t437;
    *(uint32_t*)0x7fff001fec80 = v3552;

    // 0x1808d4563: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t438;
    *(uint8_t*)0x7fff001fed8e = t439;
    *(uint8_t*)0x7fff001fed8d = t440;
    *(uint8_t*)0x7fff001fed8c = t441;
    *(uint8_t*)0x7fff001fed8b = t442;
    *(uint8_t*)0x7fff001fed8a = t443;
    *(uint8_t*)0x7fff001fed89 = t444;
    *(uint64_t*)0x7fff001fed88 = v2835;

    // 0x1808d456e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3593;

    // 0x1808d458a: cmp rsi, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808d45bb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v3692;

    // 0x1808d45dc: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3730;

    // 0x1808d45fd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t452;
    *(uint8_t*)0x7fff001fedd6 = t453;
    *(uint8_t*)0x7fff001fedd5 = t454;
    *(uint8_t*)0x7fff001fedd4 = t455;
    *(uint8_t*)0x7fff001fedd3 = t456;
    *(uint8_t*)0x7fff001fedd2 = t457;
    *(uint8_t*)0x7fff001fedd1 = t458;
    *(uint64_t*)0x7fff001fedd0 = v3768;

    // 0x1808d461e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t459;
    *(uint8_t*)0x7fff001fedc6 = t460;
    *(uint8_t*)0x7fff001fedc5 = t461;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint8_t*)0x7fff001fedc3 = t463;
    *(uint8_t*)0x7fff001fedc2 = t464;
    *(uint8_t*)0x7fff001fedc1 = t465;
    *(uint64_t*)0x7fff001fedc0 = v3806;

    // 0x1808d463f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3844;

    // 0x1808d4653: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3365;

    // 0x1808d468b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x71;
    *(uint8_t*)0x7fff001fedae = 0x5c;
    *(uint8_t*)0x7fff001fedad = 0xd9;
    *(uint8_t*)0x7fff001fedac = 0xe6;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0xa6;
    *(uint8_t*)0x7fff001feda9 = 0x3b;
    *(uint64_t*)0x7fff001feda8 = v2837;

    // 0x1808d46cc: mov r15d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t423;

    // 0x1808d473e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t466;
    *(uint8_t*)0x7fff001fecfe = t467;
    *(uint8_t*)0x7fff001fecfd = t468;
    *(uint8_t*)0x7fff001fecfc = t469;
    *(uint8_t*)0x7fff001fecfb = t470;
    *(uint8_t*)0x7fff001fecfa = t471;
    *(uint8_t*)0x7fff001fecf9 = t472;
    *(uint64_t*)0x7fff001fecf8 = v4122;

    // 0x1808d4750: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4143;

    // 0x1808d475c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4160;

    // 0x1808d4768: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4177;

    // 0x1808d4774: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4194;

    // 0x1808d4780: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4211;

    // 0x1808d478c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4228;

    // 0x1808d4794: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4243;

    // 0x1808d479f: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4258;

    // 0x1808d47aa: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4273;

    // 0x1808d47c1: cmp rbx, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x1808d47c7: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t474;
    *(uint8_t*)0x7fff001fee2e = t474;

    // 0x1808d47d4: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t475;
    *(uint8_t*)0x7fff001fed9e = t476;
    *(uint8_t*)0x7fff001fed9d = t477;
    *(uint8_t*)0x7fff001fed9c = t478;
    *(uint8_t*)0x7fff001fed9b = t384;
    *(uint8_t*)0x7fff001fed9a = t385;
    *(uint8_t*)0x7fff001fed99 = t386;
    *(uint64_t*)0x7fff001fed98 = v4004;

    // 0x1808d4800: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t479;
    *(uint8_t*)0x7fff001fedf6 = t480;
    *(uint8_t*)0x7fff001fedf5 = t481;
    *(uint8_t*)0x7fff001fedf4 = t482;
    *(uint8_t*)0x7fff001fedf3 = t483;
    *(uint8_t*)0x7fff001fedf2 = t484;
    *(uint8_t*)0x7fff001fedf1 = t485;
    *(uint64_t*)0x7fff001fedf0 = v4093;

    // 0x1808d480e: cmp r9, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1808d4815: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t487;
    *(uint8_t*)0x7fff001fee2d = t487;

    // 0x1808d4842: mov ecx, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x1808d4856: cmp r9, rsi
    *(bytes<0>*)<sym> = t489;

    // 0x1808d485c: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t490;
    *(uint32_t*)0x7fff001fedb4 = t491;

    // 0x1808d4873: movzx eax, cl
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x1808d4876: and eax, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x1808d4878: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t495;
    *(uint8_t*)0x7fff001fede6 = t496;
    *(uint8_t*)0x7fff001fede5 = t497;
    *(uint8_t*)0x7fff001fede4 = t498;
    *(uint8_t*)0x7fff001fede3 = t499;
    *(uint8_t*)0x7fff001fede2 = t500;
    *(uint8_t*)0x7fff001fede1 = t501;
    *(uint64_t*)0x7fff001fede0 = v4526;

    // 0x1808d4964: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4798;

    // 0x1808d496e: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t502;
    *(uint8_t*)0x7fff001fecde = t503;
    *(uint8_t*)0x7fff001fecdd = t504;
    *(uint8_t*)0x7fff001fecdc = t505;
    *(uint8_t*)0x7fff001fecdb = t506;
    *(uint8_t*)0x7fff001fecda = t507;
    *(uint8_t*)0x7fff001fecd9 = t508;
    *(uint64_t*)0x7fff001fecd8 = v4813;

    // 0x1808d49c1: cmp r9, rcx
    *(bytes<0>*)<sym> = t509;

    // 0x1808d49cc: and ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1808d49d1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t511;
    *(uint8_t*)0x7fff001fece6 = t512;
    *(uint8_t*)0x7fff001fece5 = t513;
    *(uint8_t*)0x7fff001fece4 = t514;
    *(uint8_t*)0x7fff001fece3 = t515;
    *(uint8_t*)0x7fff001fece2 = t516;
    *(uint8_t*)0x7fff001fece1 = t517;
    *(uint64_t*)0x7fff001fece0 = v4928;

    // 0x1808d4a6c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5101;

    // 0x1808d4a87: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x56;
    *(uint8_t*)0x7fff001fed36 = 0x3f;
    *(uint8_t*)0x7fff001fed35 = 0xe1;
    *(uint8_t*)0x7fff001fed34 = 0xe9;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0x5e;
    *(uint8_t*)0x7fff001fed31 = 0xa5;
    *(uint64_t*)0x7fff001fed30 = v5141;

    // 0x1808d4aa3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5169;

    // 0x1808d4b36: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5341;

    // 0x1808d4b44: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x46;
    *(uint8_t*)0x7fff001fecf6 = 0x4d;
    *(uint8_t*)0x7fff001fecf5 = 0xe3;
    *(uint8_t*)0x7fff001fecf4 = 0x9d;
    *(uint8_t*)0x7fff001fecf3 = 0xd9;
    *(uint8_t*)0x7fff001fecf2 = 0x14;
    *(uint8_t*)0x7fff001fecf1 = 0xb5;
    *(uint64_t*)0x7fff001fecf0 = v5370;

    // 0x1808d4c06: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t518;
    *(uint8_t*)0x7fff001fed1e = t519;
    *(uint8_t*)0x7fff001fed1d = t520;
    *(uint8_t*)0x7fff001fed1c = t521;
    *(uint8_t*)0x7fff001fed1b = t522;
    *(uint8_t*)0x7fff001fed1a = t523;
    *(uint8_t*)0x7fff001fed19 = t524;
    *(uint64_t*)0x7fff001fed18 = v5591;

    // 0x1808d4c49: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t525;
    *(uint8_t*)0x7fff001fed26 = t526;
    *(uint8_t*)0x7fff001fed25 = t527;
    *(uint8_t*)0x7fff001fed24 = t528;
    *(uint8_t*)0x7fff001fed23 = t529;
    *(uint8_t*)0x7fff001fed22 = t530;
    *(uint8_t*)0x7fff001fed21 = t531;
    *(uint64_t*)0x7fff001fed20 = v5669;

    // 0x1808d4c6a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t532;
    *(uint8_t*)0x7fff001fed2e = t533;
    *(uint8_t*)0x7fff001fed2d = t534;
    *(uint8_t*)0x7fff001fed2c = t535;
    *(uint8_t*)0x7fff001fed2b = t536;
    *(uint8_t*)0x7fff001fed2a = t537;
    *(uint8_t*)0x7fff001fed29 = t538;
    *(uint64_t*)0x7fff001fed28 = v5707;

    // 0x1808d4c7a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5736;

    // 0x1808d4d50: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6027;

    // 0x1808d4d5b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t539;
    *(uint8_t*)0x7fff001fedf6 = t540;
    *(uint8_t*)0x7fff001fedf5 = t541;
    *(uint8_t*)0x7fff001fedf4 = t542;
    *(uint8_t*)0x7fff001fedf3 = t543;
    *(uint8_t*)0x7fff001fedf2 = t544;
    *(uint8_t*)0x7fff001fedf1 = t545;
    *(uint64_t*)0x7fff001fedf0 = v6049;

    // 0x1808d4d69: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6075;

    // 0x1808d4d73: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t546;
    *(uint8_t*)0x7fff001fee1e = t547;
    *(uint8_t*)0x7fff001fee1d = t548;
    *(uint8_t*)0x7fff001fee1c = t549;
    *(uint8_t*)0x7fff001fee1b = t550;
    *(uint8_t*)0x7fff001fee1a = t551;
    *(uint8_t*)0x7fff001fee19 = t552;
    *(uint64_t*)0x7fff001fee18 = v6088;

    // 0x1808d4d84: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6120;

    // 0x1808d4da3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6158;

    // 0x1808d4db2: movups xmm0, xmmword ptr [rdx + rsi]
    *(bytes<0>*)<sym> = t553;

    // 0x1808d4dba: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec87 = v3143;
    *(uint8_t*)0x7fff001fec86 = v3144;
    *(uint8_t*)0x7fff001fec85 = v3145;
    *(uint8_t*)0x7fff001fec84 = v3146;
    *(uint8_t*)0x7fff001fec83 = v3561;
    *(uint8_t*)0x7fff001fec82 = v3562;
    *(uint8_t*)0x7fff001fec81 = v3563;
    *(uint128_t*)0x7fff001fec80 = v6175;

    // 0x1808d4dd3: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec87 = v3143;
    *(uint8_t*)0x7fff001fec86 = v3144;
    *(uint8_t*)0x7fff001fec85 = v3145;
    *(uint8_t*)0x7fff001fec84 = v3146;
    *(uint8_t*)0x7fff001fec83 = v3561;
    *(uint8_t*)0x7fff001fec82 = v3562;
    *(uint8_t*)0x7fff001fec81 = v3563;
    *(uint128_t*)0x7fff001fec80 = v6175;

    // 0x1808d4dde: movdqu xmmword ptr [rdx + rsi], xmm1
    *(uint8_t*)0x7fff001fec87 = v3143;
    *(uint8_t*)0x7fff001fec86 = v3144;
    *(uint8_t*)0x7fff001fec85 = v3145;
    *(uint8_t*)0x7fff001fec84 = v3146;
    *(uint8_t*)0x7fff001fec83 = v3561;
    *(uint8_t*)0x7fff001fec82 = v3562;
    *(uint8_t*)0x7fff001fec81 = v3563;
    *(uint128_t*)0x7fff001fec80 = v6175;

    // 0x1808d4df6: movdqu xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = v3143;
    *(uint8_t*)0x7fff001fec86 = v3144;
    *(uint8_t*)0x7fff001fec85 = v3145;
    *(uint8_t*)0x7fff001fec84 = v3146;
    *(uint8_t*)0x7fff001fec83 = v3561;
    *(uint8_t*)0x7fff001fec82 = v3562;
    *(uint8_t*)0x7fff001fec81 = v3563;
    *(uint128_t*)0x7fff001fec80 = v6175;

    // 0x1808d4ec6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6502;

    // 0x1808d5020: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v6925;

    // 0x1808d50c5: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t561;

    // 0x1808d50f7: mov qword ptr [r11 + r15], r9
    *(uint8_t*)0x7fff001fec87 = 0xa5;
    *(uint8_t*)0x7fff001fec86 = 0x7c;
    *(uint8_t*)0x7fff001fec85 = 0x24;
    *(uint8_t*)0x7fff001fec84 = 0xd5;
    *(uint8_t*)0x7fff001fec83 = 0x2;
    *(uint8_t*)0x7fff001fec82 = 0xce;
    *(uint8_t*)0x7fff001fec81 = 0x2f;
    *(uint64_t*)0x7fff001fec80 = v7133;

    // 0x1808d50fb: mov r9d, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t491;

    // 0x1808d5107: movzx r11d, r9b
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x1808d513c: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v7205;

    // 0x1808d513f: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6901;

    // 0x1808d5147: mov qword ptr [r9 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t571;
    *(uint8_t*)0x7fff001fee7e = t572;
    *(uint8_t*)0x7fff001fee7d = t573;
    *(uint8_t*)0x7fff001fee7c = t574;
    *(uint8_t*)0x7fff001fee7b = t575;
    *(uint8_t*)0x7fff001fee7a = t576;
    *(uint8_t*)0x7fff001fee79 = t577;
    *(uint64_t*)0x7fff001fee78 = v7229;

    // 0x1808d514b: mov qword ptr [r9 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t578;
    *(uint8_t*)0x7fff001feebe = t579;
    *(uint8_t*)0x7fff001feebd = t580;
    *(uint8_t*)0x7fff001feebc = t581;
    *(uint8_t*)0x7fff001feebb = t582;
    *(uint8_t*)0x7fff001feeba = t583;
    *(uint8_t*)0x7fff001feeb9 = t584;
    *(uint64_t*)0x7fff001feeb8 = v6960;

    // 0x1808d514f: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t585;
    *(uint8_t*)0x7fff001feec6 = t586;
    *(uint8_t*)0x7fff001feec5 = t587;
    *(uint8_t*)0x7fff001feec4 = t588;
    *(uint8_t*)0x7fff001feec3 = t589;
    *(uint8_t*)0x7fff001feec2 = t590;
    *(uint8_t*)0x7fff001feec1 = t591;
    *(uint64_t*)0x7fff001feec0 = v6994;

    // 0x1808d5156: mov qword ptr [r9 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t592;
    *(uint8_t*)0x7fff001feefe = t593;
    *(uint8_t*)0x7fff001feefd = t594;
    *(uint8_t*)0x7fff001feefc = t595;
    *(uint8_t*)0x7fff001feefb = t596;
    *(uint8_t*)0x7fff001feefa = t597;
    *(uint8_t*)0x7fff001feef9 = t598;
    *(uint64_t*)0x7fff001feef8 = v7034;

    // 0x1808d515d: mov qword ptr [r9 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t599;
    *(uint8_t*)0x7fff001fef3e = t600;
    *(uint8_t*)0x7fff001fef3d = t601;
    *(uint8_t*)0x7fff001fef3c = t602;
    *(uint8_t*)0x7fff001fef3b = t603;
    *(uint8_t*)0x7fff001fef3a = t604;
    *(uint8_t*)0x7fff001fef39 = t605;
    *(uint64_t*)0x7fff001fef38 = v7068;

    // 0x1808d5164: mov qword ptr [r9 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t606;
    *(uint8_t*)0x7fff001fef7e = t607;
    *(uint8_t*)0x7fff001fef7d = t608;
    *(uint8_t*)0x7fff001fef7c = t609;
    *(uint8_t*)0x7fff001fef7b = t610;
    *(uint8_t*)0x7fff001fef7a = t611;
    *(uint8_t*)0x7fff001fef79 = t612;
    *(uint64_t*)0x7fff001fef78 = v7102;

    // 0x1808d5177: movzx ecx, dl
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x1808d5198: mov qword ptr [r9 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7342;

    // 0x1808d519f: mov qword ptr [r9 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7350;

    // 0x1808d51eb: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7442;

    // 0x1808d5214: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t561;

    // 0x1808d5237: mov qword ptr [r9 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t615;
    *(uint8_t*)0x7fff001fefbe = t616;
    *(uint8_t*)0x7fff001fefbd = t617;
    *(uint8_t*)0x7fff001fefbc = t618;
    *(uint8_t*)0x7fff001fefbb = t619;
    *(uint8_t*)0x7fff001fefba = t620;
    *(uint8_t*)0x7fff001fefb9 = t621;
    *(uint64_t*)0x7fff001fefb8 = v7477;

    // 0x1808d524c: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7531;

    // 0x1808d5253: mov qword ptr [r9 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7539;

    // 0x1808d52b1: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t622;
    *(uint8_t*)0x7fff001fefde = t623;
    *(uint8_t*)0x7fff001fefdd = t624;
    *(uint8_t*)0x7fff001fefdc = t625;
    *(uint8_t*)0x7fff001fefdb = t626;
    *(uint8_t*)0x7fff001fefda = t627;
    *(uint8_t*)0x7fff001fefd9 = t628;
    *(uint64_t*)0x7fff001fefd8 = v7641;

    // 0x1808d52c5: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x16;
    *(uint8_t*)0x7fff001fefe6 = 0x9e;
    *(uint8_t*)0x7fff001fefe5 = 0xed;
    *(uint8_t*)0x7fff001fefe4 = 0x76;
    *(uint8_t*)0x7fff001fefe3 = 0x4a;
    *(uint8_t*)0x7fff001fefe2 = 0x2c;
    *(uint8_t*)0x7fff001fefe1 = 0x89;
    *(uint64_t*)0x7fff001fefe0 = v7662;

    // 0x18039f0c0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x18039f0c5;

    // 0x18039f0cd: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x18039f0cf;

    // 0x45f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
