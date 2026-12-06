# Devirtualized pseudocode — chain driver_1403c4518

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4518` |
| seed | `0x77cf17a0dfaf7f` |
| insns_emulated | `4000` |
| expected_insns | `1189` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc6796e61e6111ca2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1448 |
| raw mem_writes | 7880 |
| stmts after lifting | 5068 |
| constant-only writes before fold | 3142 |
| constant-only writes after fold  | 3142 |
| byte-stores coalesced | 385 |
| stmts killed by DCE | 2343 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.04 |

## Final register state (meta.final_regs)

```
   rax = 0xc8f6d5f6bffbcf84
   rcx = 0xed2b0be919eb1de3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee88
   rip = 0xc6796e61e6111ca4
```

## CSE common sub-expressions

```
    t1 = (v3056 * v2805)
    t2 = zext<?>(v3062)
    t3 = zext<?>(v3065)
    t4 = zext<?>(v3073)
    t5 = zext<?>(v3078)
    t6 = (v3106 >> 0x19)
    t7 = zext<?>(v3115)
    t8 = zext<?>(v3118)
    t9 = concat(0x0, (((~(v3135) & ~(v3139)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3143)
   t11 = zext<?>(v3152)
   t12 = (v3153 << 0x19)
   t13 = (v3079 | v3157)
   t14 = zext<?>(v3171)
   t15 = (v3186 >> 0x32)
   t16 = zext<?>(v3195)
   t17 = concat(0x0, (((~(v3224) & ~(v3228)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3244 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3248)
   t20 = zext<?>(v3256)
   t21 = zext<?>(v3264)
   t22 = (v3265 << 0x32)
   t23 = (v3164 & v3280)
   t24 = (v3282 | v3273)
   t25 = (v3296 - v3289)
   t26 = zext<?>(v3464)
   t27 = zext<?>(v3467)
   t28 = concat(0x0, (((~(v3515) & ~(v3519)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3523)
   t30 = zext<?>(v3540)
   t31 = (v3532 << 0x19)
   t32 = (v3468 | v3548)
   t33 = zext<?>(v3571)
   t34 = concat(0x0, (((~(v3589) & ~(v3593)) == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3613)
   t37 = zext<?>(v3621)
   t38 = zext<?>(v3629)
   t39 = (v3555 & v3638)
   t40 = (v3630 << 0x32)
   t41 = (v3640 | v3647)
   t42 = (v3799 - v3654)
   t43 = (v3908 - v3797)
   t44 = (v3901 + v3910)
   t45 = (v3926 + v3918)
   t46 = (v4059 * v2805)
   t47 = (v4067 ^ v4065)
   t48 = (v4069 * v4065)
   t49 = (v4080 >> 0x3c)
   t50 = (v4089 >> 0x20)
   t51 = (v4091 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t52 = (v4107 ^ v4105)
   t53 = (v4111 * v4105)
   t54 = (v4122 >> 0x3c)
   t55 = (v4131 >> 0x20)
   t56 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
   t57 = (v4098 ^ v4076)
   t58 = (v4147 * v4065)
   t59 = (v4140 ^ v4118)
   t60 = (v4158 * v4105)
   t61 = (v4165 ^ v4154)
   t62 = (v4176 ^ v4169)
   t63 = (v4187 ^ v4185)
   t64 = (v4200 * v4185)
   t65 = (v4211 >> 0x3c)
   t66 = (v4220 >> 0x20)
   t67 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
   t68 = (v4229 ^ v4207)
   t69 = (v4236 * v4185)
   t70 = (v4243 ^ v4154)
   t71 = (v4254 ^ v4247)
   t72 = (v4256 | v4178)
   t73 = concat(0x0, ((v4290 == 1) ? 0x1 : 0x0))
   t74 = (v4307 ^ v4305)
   t75 = (v4309 * v4305)
   t76 = (v4320 >> 0x3c)
   t77 = (v4329 >> 0x20)
   t78 = (v4331 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
   t79 = (v4338 ^ v4316)
   t80 = (v4345 * v4305)
   t81 = (v4352 ^ v4154)
   t82 = (v4363 ^ v4356)
   t83 = concat(0x0, ((v4370 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4387)
   t85 = (v4051 * v4388)
   t86 = (v4406 + v4007)
   t87 = (v4793 - v4406)
   t88 = (v4809 + v4801)
   t89 = (v4811 + v4819)
   t90 = (v4842 - v4406)
   t91 = (v4850 - v4860)
   t92 = (v4889 + v4881)
   t93 = (v5445 ^ v5443)
   t94 = (v5447 * v5443)
   t95 = (v5458 >> 0x3c)
   t96 = (v5467 >> 0x20)
   t97 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
   t98 = (v5476 ^ v5454)
   t99 = (v5501 * v5443)
  t100 = (v5508 ^ v4154)
  t101 = (v5531 + v5523)
  t102 = (v5533 * v4388)
  t103 = (v5555 * v2928)
  t104 = (v5563 ^ v5561)
  t105 = (v5565 * v5561)
  t106 = (v5576 >> 0x3c)
  t107 = (v5585 >> 0x20)
  t108 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
  t109 = (v5603 ^ v5601)
  t110 = (v5605 * v5601)
  t111 = (v5616 >> 0x3c)
  t112 = (v5625 >> 0x20)
  t113 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t114 = (v5594 ^ v5572)
  t115 = (v5641 * v5561)
  t116 = (v5634 ^ v5612)
  t117 = (v5652 * v5601)
  t118 = (v5659 ^ v5648)
  t119 = (v5670 ^ v5663)
  t120 = (v5681 ^ v5679)
  t121 = (v5683 * v5679)
  t122 = (v5694 >> 0x3c)
  t123 = (v5703 >> 0x20)
  t124 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
  t125 = (v5712 ^ v5690)
  t126 = (v5719 * v5679)
  t127 = (v5726 ^ v5648)
  t128 = (v5737 ^ v5730)
  t129 = (v5766 - v5553)
  t130 = (v5739 | v5672)
  t131 = concat(extract<63:8>(v5663), ((v5785 == 1) ? 0x1 : 0x0))
  t132 = (v5791 ^ v5789)
  t133 = (v5793 * v5789)
  t134 = (v5804 >> 0x3c)
  t135 = (v5813 >> 0x20)
  t136 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
  t137 = (v5822 ^ v5800)
  t138 = (v5829 * v5789)
  t139 = concat(0x0, (0x1 & ((v5785 == 1) ? 0x1 : 0x0)))
  t140 = (v5836 ^ v5648)
  t141 = concat(0x0, ((v5871 == 1) ? 0x1 : 0x0))
  t142 = (v5557 ^ v5875)
  t143 = (v5877 * v5875)
  t144 = (v5888 >> 0x3c)
  t145 = (v5897 >> 0x20)
  t146 = (v5899 >> (zext<64>(extract<7:0>(v5890)) & 0x3f))
  t147 = zext<?>(v5914)
  t148 = zext<?>(v5917)
  t149 = (v5906 ^ v5884)
  t150 = (v5938 * v5875)
  t151 = (v5945 ^ v5648)
  t152 = (v5967 - v5553)
  t153 = (v5969 - v5776)
  t154 = (v6025 + v5977)
  t155 = (v6027 * v5925)
  t156 = (v6088 - v5553)
  t157 = (v6090 - v5776)
  t158 = (v6098 - v6084)
  t159 = (v6114 + v6106)
  t160 = (v5553 + v6124)
  t161 = (v5776 + v6084)
  t162 = (v6126 + v6139)
  t163 = (v6139 + v5553)
  t164 = (v6153 + v6149)
  t165 = (v6169 - v6161)
  t166 = (v6141 + v6149)
  t167 = (v6368 + v6402)
  t168 = (v6598 - v5553)
  t169 = (v6600 - v5776)
  t170 = (v6608 - v6084)
  t171 = (v6616 - v6149)
  t172 = (v6624 - v6402)
  t173 = (v6640 + v6632)
  t174 = (v6677 - v6681)
  t175 = (v6691 + v6683)
  t176 = (v6737 - v6724)
  t177 = (v6712 + v6739)
  t178 = (v6757 & v6759)
  t179 = (v6761 + v6761)
  t180 = (v6755 + v6759)
  t181 = (v6776 - v6768)
  t182 = (v6747 * v4388)
  t183 = (v6778 & v6792)
  t184 = (v6821 >> 0x26)
  t185 = (v6830 >> 0x25)
  t186 = zext<?>(v6848)
  t187 = zext<?>(v6864)
  t188 = (v6780 & v6792)
  t189 = zext<?>(v6888)
  t190 = (v4419 + v4860)
  t191 = (v6889 << 0x26)
  t192 = (v6914 | v6873)
  t193 = (v6928 - v6788)
  t194 = (v6938 - v6681)
  t195 = (v6948 * v6681)
  t196 = (v6940 + v6921)
  t197 = (v6950 + v6930)
  t198 = (v7045 | v5918)
  t199 = (v6978 - v7041)
  t200 = (v7054 * v7047)
  t201 = (v6930 + v7228)
  t202 = (v7237 + v6930)
  t203 = (v7241 - v7251)
  t204 = (v7243 - v7251)
  t205 = (v6788 + v7251)
  t206 = (v7253 - v7041)
  t207 = (v7261 - v7041)
  t208 = (v7269 + v7041)
  t209 = (v7277 - v7062)
  t210 = (v7285 - v7062)
  t211 = (v7293 + v7062)
  t212 = (v7309 - v7327)
  t213 = (v7317 + v7327)
  t214 = (v7347 + v7339)
  t215 = (v7371 - v7373)
  t216 = (v7401 | v4285)
  t217 = concat(extract<63:8>(v7363), ((v7408 == 0) ? 0x1 : 0x0))
  t218 = concat(0x0, (0x1 & ((v7408 == 0) ? 0x1 : 0x0)))
  t219 = (v7447 | v7039)
  t220 = zext<?>(v7466)
  t221 = (v7467 | v7458)
  t222 = (v7469 | v7449)
  t223 = (v7476 * v7375)
  t224 = (v7483 + v7373)
  t225 = (v7508 * v7373)
  t226 = (v7399 | v4388)
  t227 = (v7514 * v7373)
  t228 = (v7527 * v7525)
  t229 = (v7529 + v7510)
  t230 = (v7521 * v7506)
  t231 = (v7545 * v7373)
  t232 = (v7373 * v7525)
  t233 = (v7547 + v7541)
  t234 = (v7551 + v7541)
  t235 = (v7555 * v7449)
  t236 = (v7533 + v7571)
  t237 = (v7583 - v7571)
  t238 = (v7593 + v7575)
  t239 = (v7628 ^ v7624)
  t240 = (v7630 * v7624)
  t241 = (v7641 >> 0x3c)
  t242 = (v7650 >> 0x20)
  t243 = (v7652 >> (zext<64>(extract<7:0>(v7643)) & 0x3f))
  t244 = zext<?>(v7672)
  t245 = zext<?>(v7680)
  t246 = (v7626 ^ v7685)
  t247 = (v7687 * v7685)
  t248 = (v7698 >> 0x3c)
  t249 = (v7707 >> 0x20)
  t250 = (v7709 >> (zext<64>(extract<7:0>(v7700)) & 0x3f))
  t251 = zext<?>(v7723)
  t252 = zext<?>(v7731)
  t253 = zext<?>(v7736)
  t254 = zext<?>(v7746)
  t255 = zext<?>(v7754)
  t256 = zext<?>(v7767)
  t257 = zext<?>(v7777)
  t258 = (v7786 * v7778)
  t259 = (v7788 + v7668)
  t260 = (v7778 + v7806)
  t261 = (v7814 * v7854)
  t262 = (v7830 - v7856)
  t263 = (v7838 - v7856)
  t264 = (v7846 + v7856)
  t265 = (v7860 * v7449)
  t266 = (v7868 - v7884)
  t267 = (v7876 + v7884)
  t268 = (v7896 + v7904)
  t269 = (v7931 - v7938)
  t270 = (v7948 + v7940)
  t271 = (v7962 * v7950)
  t272 = (v6921 - v7938)
  t273 = (v7973 - v7969)
  t274 = (v7989 + v7969)
  t275 = (v7938 + v7993)
  t276 = (v8009 | v7458)
  t277 = -(v7993)
  t278 = (v8018 * v8011)
  t279 = (v8026 + v8001)
  t280 = (v8042 - v8046)
  t281 = (v8056 + v8048)
  t282 = (v8089 - v8046)
  t283 = (v8091 + v8072)
  t284 = (v8107 * v7854)
  t285 = (v8129 * v8046)
  t286 = (v8131 - v8121)
  t287 = (v8135 * v7449)
  t288 = (v8121 + v8046)
  t289 = (v8147 + v8143)
  t290 = (v8143 + v8121)
  t291 = -(v8157)
  t292 = (v8173 + v8149)
  t293 = (v8299 - v8303)
  t294 = (v8313 + v8305)
  t295 = (v8081 - v8329)
  t296 = (v8331 + v8072)
  t297 = (v8347 * v8303)
  t298 = (v8339 * v8119)
  t299 = (v8329 + v8353)
  t300 = (v8349 - v8367)
  t301 = -(v8359)
  t302 = (v8375 - v8414)
  t303 = (v8418 * v8426)
  t304 = (v8462 - v8359)
  t305 = (v8464 - v8414)
  t306 = (v8458 - v8359)
  t307 = (v8480 - v8414)
  t308 = (v8414 + v8428)
  t309 = (v8472 - v8428)
  t310 = (v8488 - v8428)
  t311 = (v8520 - v8496)
  t312 = (v8359 + v8496)
  t313 = (v8504 - v8540)
  t314 = (v8512 - v8540)
  t315 = (v8530 + v8540)
  t316 = (v8552 - v8570)
  t317 = (v8560 + v8570)
  t318 = (v8637 + v8629)
  t319 = (v8639 * v8426)
  t320 = (v8659 - v8651)
  t321 = (v8669 + v8661)
  t322 = (v8683 - v8651)
  t323 = (v8685 - v8679)
  t324 = (v8703 + v8701)
  t325 = (v8651 + v2792)
  t326 = (v8713 + v8679)
  t327 = (v8729 + v8721)
  t328 = (v8762 * v8357)
  t329 = (v8768 * v8357)
  t330 = (v8774 + v8770)
  t331 = (v8770 - v8784)
  t332 = (v8796 + v8788)
  t333 = (v8798 * v7047)
  t334 = (v8788 - v8806)
  t335 = (v8818 + v8810)
  t336 = (v8810 - v8828)
  t337 = (v8840 + v8832)
  t338 = (v8764 + v2961)
  t339 = (v8854 + v8784)
  t340 = (v8862 + v8806)
  t341 = (v8870 + v8828)
  t342 = (v8894 + v8886)
  t343 = (v8896 + v6654)
  t344 = zext<?>(v9718)
  t345 = zext<?>(v9795)
  t346 = zext<?>(v9872)
  t347 = zext<?>(v10025)
  t348 = zext<?>(v10254)
  t349 = zext<?>(v10293)
  t350 = zext<?>(v10370)
  t351 = zext<?>(v10485)
  t352 = zext<?>(v10524)
  t353 = zext<?>(v10563)
  t354 = (v10705 << 0x2a)
  t355 = (v10707 | v8938)
  t356 = (v10811 ^ v10714)
  t357 = zext<?>(v11773)
  t358 = zext<?>(v11850)
  t359 = zext<?>(v12269)
  t360 = zext<?>(v12346)
  t361 = zext<?>(v12461)
  t362 = (v12851 ^ v12685)
  t363 = (v13069 * v13067)
  t364 = (v13075 >> 0x20)
  t365 = (v13084 >> 0x3c)
  t366 = (v13077 >> (zext<64>(extract<7:0>(v13086)) & 0x3f))
  t367 = (v13093 ^ v13071)
  t368 = (v13100 * v13067)
  t369 = (v13107 ^ v13065)
  t370 = (v13118 * v13111)
  t371 = (v13124 ^ v13065)
  t372 = (v13126 ^ v13120)
  t373 = (v13140 * v13111)
  t374 = (v13146 ^ v13142)
  t375 = (v13155 * v13111)
  t376 = (v13161 - v13157)
  t377 = extract<63:56>(v2048)
  t378 = extract<55:48>(v2048)
  t379 = extract<47:40>(v2048)
  t380 = extract<39:32>(v2048)
  t381 = extract<31:24>(v2048)
  t382 = extract<23:16>(v2048)
  t383 = extract<15:8>(v2048)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2058)
  t399 = extract<55:48>(v2058)
  t400 = extract<47:40>(v2058)
  t401 = extract<39:32>(v2058)
  t402 = extract<31:24>(v2058)
  t403 = extract<23:16>(v2058)
  t404 = extract<15:8>(v2058)
  t405 = extract<63:56>(v2056)
  t406 = extract<55:48>(v2056)
  t407 = extract<47:40>(v2056)
  t408 = extract<39:32>(v2056)
  t409 = extract<31:24>(v2056)
  t410 = extract<23:16>(v2056)
  t411 = extract<15:8>(v2056)
  t412 = extract<63:56>(v2051)
  t413 = extract<55:48>(v2051)
  t414 = extract<47:40>(v2051)
  t415 = extract<39:32>(v2051)
  t416 = extract<31:24>(v2051)
  t417 = extract<23:16>(v2051)
  t418 = extract<15:8>(v2051)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2055)
  t427 = extract<55:48>(v2055)
  t428 = extract<47:40>(v2055)
  t429 = extract<39:32>(v2055)
  t430 = extract<31:24>(v2055)
  t431 = extract<23:16>(v2055)
  t432 = extract<15:8>(v2055)
  t433 = extract<63:56>(v2057)
  t434 = extract<55:48>(v2057)
  t435 = extract<47:40>(v2057)
  t436 = extract<39:32>(v2057)
  t437 = extract<31:24>(v2057)
  t438 = extract<23:16>(v2057)
  t439 = extract<15:8>(v2057)
  t440 = extract<63:56>(v2403)
  t441 = extract<55:48>(v2403)
  t442 = extract<47:40>(v2403)
  t443 = extract<39:32>(v2403)
  t444 = extract<31:24>(v2403)
  t445 = extract<23:16>(v2403)
  t446 = extract<15:8>(v2403)
  t447 = extract<63:56>(v2059)
  t448 = extract<55:48>(v2059)
  t449 = extract<47:40>(v2059)
  t450 = extract<39:32>(v2059)
  t451 = extract<31:24>(v2059)
  t452 = extract<23:16>(v2059)
  t453 = extract<15:8>(v2059)
  t454 = extract<63:56>(v2049)
  t455 = extract<55:48>(v2049)
  t456 = extract<47:40>(v2049)
  t457 = extract<39:32>(v2049)
  t458 = extract<31:24>(v2049)
  t459 = extract<23:16>(v2049)
  t460 = extract<15:8>(v2049)
  t461 = extract<63:56>(v2805)
  t462 = extract<55:48>(v2805)
  t463 = extract<47:40>(v2805)
  t464 = extract<39:32>(v2805)
  t465 = extract<31:24>(v2805)
  t466 = extract<23:16>(v2805)
  t467 = extract<15:8>(v2805)
  t468 = extract<63:56>(v2818)
  t469 = extract<55:48>(v2818)
  t470 = extract<47:40>(v2818)
  t471 = extract<39:32>(v2818)
  t472 = extract<31:24>(v2818)
  t473 = extract<23:16>(v2818)
  t474 = extract<15:8>(v2818)
  t475 = extract<63:56>(v2928)
  t476 = extract<55:48>(v2928)
  t477 = extract<47:40>(v2928)
  t478 = extract<39:32>(v2928)
  t479 = extract<31:24>(v2928)
  t480 = extract<23:16>(v2928)
  t481 = extract<15:8>(v2928)
  t482 = extract<63:56>(v2987)
  t483 = extract<55:48>(v2987)
  t484 = extract<47:40>(v2987)
  t485 = extract<39:32>(v2987)
  t486 = extract<31:24>(v2987)
  t487 = extract<23:16>(v2987)
  t488 = extract<15:8>(v2987)
  t489 = extract<63:56>(v3000)
  t490 = extract<55:48>(v3000)
  t491 = extract<47:40>(v3000)
  t492 = extract<39:32>(v3000)
  t493 = extract<31:24>(v3000)
  t494 = extract<23:16>(v3000)
  t495 = extract<15:8>(v3000)
  t496 = extract<63:56>(v3039)
  t497 = extract<55:48>(v3039)
  t498 = extract<47:40>(v3039)
  t499 = extract<39:32>(v3039)
  t500 = extract<31:24>(v3039)
  t501 = extract<23:16>(v3039)
  t502 = extract<15:8>(v3039)
  t503 = extract<31:0>(v3058)
  t504 = (v3062 & 0x1fffffc)
  t505 = (v3073 & 0x1ffffff)
  t506 = extract<31:0>(v3108)
  t507 = (v3115 & 0x1ffffff)
  t508 = (v3065 - v3078)
  t509 = extract<31:0>(v3141)
  t510 = extract<31:0>((v3144 + v3108))
  t511 = (v3152 & 0x1ffffff)
  t512 = extract<31:0>(v3188)
  t513 = (v3118 - v3171)
  t514 = (v3143 & 0x1ffffff)
  t515 = (extract<31:0>(v3246) & extract<31:0>(v3141))
  t516 = (v3248 | extract<31:0>(v3230))
  t517 = (v3256 + v3195)
  t518 = (v3464 & 0x1ffffff)
  t519 = -(v3467)
  t520 = (extract<31:0>(v3108) + extract<31:0>(v3521))
  t521 = (0x1ffffff & v3523)
  t522 = -(v3540)
  t523 = (v3523 & 0x1ffffff)
  t524 = (extract<31:0>(v3611) & extract<31:0>(v3521))
  t525 = (v3613 | extract<31:0>(v3595))
  t526 = (v3621 + v3571)
  t527 = extract<63:56>(v3809)
  t528 = extract<55:48>(v3809)
  t529 = extract<47:40>(v3809)
  t530 = extract<39:32>(v3809)
  t531 = extract<31:24>(v3809)
  t532 = extract<23:16>(v3809)
  t533 = extract<15:8>(v3809)
  t534 = extract<63:56>(v3936)
  t535 = extract<55:48>(v3936)
  t536 = extract<47:40>(v3936)
  t537 = extract<39:32>(v3936)
  t538 = extract<31:24>(v3936)
  t539 = extract<23:16>(v3936)
  t540 = extract<15:8>(v3936)
  t541 = extract<63:56>(v4109)
  t542 = extract<55:48>(v4109)
  t543 = extract<47:40>(v4109)
  t544 = extract<39:32>(v4109)
  t545 = extract<31:24>(v4109)
  t546 = extract<23:16>(v4109)
  t547 = extract<15:8>(v4109)
  t548 = extract<63:56>(v4263)
  t549 = extract<55:48>(v4263)
  t550 = extract<47:40>(v4263)
  t551 = extract<39:32>(v4263)
  t552 = extract<31:24>(v4263)
  t553 = extract<23:16>(v4263)
  t554 = extract<15:8>(v4263)
  t555 = extract<63:56>(v4285)
  t556 = extract<55:48>(v4285)
  t557 = extract<47:40>(v4285)
  t558 = extract<39:32>(v4285)
  t559 = extract<31:24>(v4285)
  t560 = extract<23:16>(v4285)
  t561 = extract<15:8>(v4285)
  t562 = extract<63:56>(v4365)
  t563 = extract<55:48>(v4365)
  t564 = extract<47:40>(v4365)
  t565 = extract<39:32>(v4365)
  t566 = extract<31:24>(v4365)
  t567 = extract<23:16>(v4365)
  t568 = extract<15:8>(v4365)
  t569 = (extract<31:0>(v4385) & extract<31:0>(v4303))
  t570 = extract<63:56>(v4388)
  t571 = extract<55:48>(v4388)
  t572 = extract<47:40>(v4388)
  t573 = extract<39:32>(v4388)
  t574 = extract<31:24>(v4387)
  t575 = extract<23:16>(v4387)
  t576 = extract<15:8>(v4387)
  t577 = extract<63:56>(v4419)
  t578 = extract<55:48>(v4419)
  t579 = extract<47:40>(v4419)
  t580 = extract<39:32>(v4419)
  t581 = extract<31:24>(v4419)
  t582 = extract<23:16>(v4419)
  t583 = extract<15:8>(v4419)
  t584 = extract<63:56>((v4419 + v4860))
  t585 = extract<55:48>((v4419 + v4860))
  t586 = extract<47:40>((v4419 + v4860))
  t587 = extract<39:32>((v4419 + v4860))
  t588 = extract<31:24>((v4419 + v4860))
  t589 = extract<23:16>((v4419 + v4860))
  t590 = extract<15:8>((v4419 + v4860))
  t591 = extract<63:56>(v5263)
  t592 = extract<55:48>(v5263)
  t593 = extract<47:40>(v5263)
  t594 = extract<39:32>(v5263)
  t595 = extract<31:24>(v5263)
  t596 = extract<23:16>(v5263)
  t597 = extract<15:8>(v5263)
  t598 = (v5849 - v5856)
  t599 = (0x1 & ((v5785 == 1) ? 0x1 : 0x0))
  t600 = zext<?>(v5913)
  t601 = (extract<31:0>(v5873) & v5914)
  t602 = extract<63:56>(v5918)
  t603 = extract<55:48>(v5918)
  t604 = extract<47:40>(v5918)
  t605 = extract<39:32>(v5918)
  t606 = extract<31:24>(v5917)
  t607 = extract<23:16>(v5917)
  t608 = extract<15:8>(v5917)
  t609 = extract<63:56>(v5949)
  t610 = extract<55:48>(v5949)
  t611 = extract<47:40>(v5949)
  t612 = extract<39:32>(v5949)
  t613 = extract<31:24>(v5949)
  t614 = extract<23:16>(v5949)
  t615 = extract<15:8>(v5949)
  t616 = extract<63:56>(v5553)
  t617 = extract<55:48>(v5553)
  t618 = extract<47:40>(v5553)
  t619 = extract<39:32>(v5553)
  t620 = extract<31:24>(v5553)
  t621 = extract<23:16>(v5553)
  t622 = extract<15:8>(v5553)
  t623 = extract<63:56>(v6654)
  t624 = extract<55:48>(v6654)
  t625 = extract<47:40>(v6654)
  t626 = extract<39:32>(v6654)
  t627 = extract<31:24>(v6654)
  t628 = extract<23:16>(v6654)
  t629 = extract<15:8>(v6654)
  t630 = extract<63:56>(v6724)
  t631 = extract<55:48>(v6724)
  t632 = extract<47:40>(v6724)
  t633 = extract<39:32>(v6724)
  t634 = extract<31:24>(v6724)
  t635 = extract<23:16>(v6724)
  t636 = extract<15:8>(v6724)
  t637 = (extract<31:0>(v6832) & 0x300)
  t638 = (v6803 - v6796)
  t639 = ((extract<31:0>(v6823) + 0x180) + zext<?>(v6858))
  t640 = (v6803 - v6873)
  t641 = (v6864 - (v6848 + zext<?>(v6882)))
  t642 = extract<63:56>(v7047)
  t643 = extract<55:48>(v7047)
  t644 = extract<47:40>(v7047)
  t645 = extract<39:32>(v7047)
  t646 = extract<31:24>(v7047)
  t647 = extract<23:16>(v7047)
  t648 = extract<15:8>(v7047)
  t649 = extract<63:56>(v7412)
  t650 = extract<55:48>(v7412)
  t651 = extract<47:40>(v7412)
  t652 = extract<39:32>(v7412)
  t653 = extract<31:24>(v7412)
  t654 = extract<23:16>(v7412)
  t655 = extract<15:8>(v7412)
  t656 = extract<63:56>(v7363)
  t657 = extract<55:48>(v7363)
  t658 = extract<47:40>(v7363)
  t659 = extract<39:32>(v7363)
  t660 = extract<31:24>(v7363)
  t661 = extract<23:16>(v7363)
  t662 = extract<15:8>(v7363)
  t663 = (0x1 & ((v7408 == 0) ? 0x1 : 0x0))
  t664 = zext<?>(v7465)
  t665 = extract<63:56>(v7487)
  t666 = extract<55:48>(v7487)
  t667 = extract<47:40>(v7487)
  t668 = extract<39:32>(v7487)
  t669 = extract<31:24>(v7487)
  t670 = extract<23:16>(v7487)
  t671 = extract<15:8>(v7487)
  t672 = extract<63:56>(v7597)
  t673 = extract<55:48>(v7597)
  t674 = extract<47:40>(v7597)
  t675 = extract<39:32>(v7597)
  t676 = extract<31:24>(v7597)
  t677 = extract<23:16>(v7597)
  t678 = extract<15:8>(v7597)
  t679 = (extract<31:0>(v7637) ^ extract<31:0>(v7659))
  t680 = (0xda315dc7 * v7672)
  t681 = (extract<31:0>(v7694) ^ extract<31:0>(v7716))
  t682 = (0x951ae327 * v7723)
  t683 = (v7731 ^ v7680)
  t684 = (v7736 ^ 0xacf7065e)
  t685 = (v7746 + 0xe080f7cd)
  t686 = (v7736 ^ 0x877c9609)
  t687 = (v7767 + 0xf320cdb)
  t688 = extract<63:56>(v7908)
  t689 = extract<55:48>(v7908)
  t690 = extract<47:40>(v7908)
  t691 = extract<39:32>(v7908)
  t692 = extract<31:24>(v7908)
  t693 = extract<23:16>(v7908)
  t694 = extract<15:8>(v7908)
  t695 = extract<63:56>(v8030)
  t696 = extract<55:48>(v8030)
  t697 = extract<47:40>(v8030)
  t698 = extract<39:32>(v8030)
  t699 = extract<31:24>(v8030)
  t700 = extract<23:16>(v8030)
  t701 = extract<15:8>(v8030)
  t702 = extract<63:56>(v8177)
  t703 = extract<55:48>(v8177)
  t704 = extract<47:40>(v8177)
  t705 = extract<39:32>(v8177)
  t706 = extract<31:24>(v8177)
  t707 = extract<23:16>(v8177)
  t708 = extract<15:8>(v8177)
  t709 = extract<63:56>(v8594)
  t710 = extract<55:48>(v8594)
  t711 = extract<47:40>(v8594)
  t712 = extract<39:32>(v8594)
  t713 = extract<31:24>(v8594)
  t714 = extract<23:16>(v8594)
  t715 = extract<15:8>(v8594)
  t716 = extract<63:56>(v8743)
  t717 = extract<55:48>(v8743)
  t718 = extract<47:40>(v8743)
  t719 = extract<39:32>(v8743)
  t720 = extract<31:24>(v8743)
  t721 = extract<23:16>(v8743)
  t722 = extract<15:8>(v8743)
  t723 = extract<63:56>(v8938)
  t724 = extract<55:48>(v8938)
  t725 = extract<47:40>(v8938)
  t726 = extract<39:32>(v8938)
  t727 = extract<31:24>(v8938)
  t728 = extract<23:16>(v8938)
  t729 = extract<15:8>(v8938)
  t730 = extract<63:56>(v8944)
  t731 = extract<55:48>(v8944)
  t732 = extract<47:40>(v8944)
  t733 = extract<39:32>(v8944)
  t734 = extract<31:24>(v8944)
  t735 = extract<23:16>(v8944)
  t736 = extract<15:8>(v8944)
  t737 = extract<63:56>(v8950)
  t738 = extract<55:48>(v8950)
  t739 = extract<47:40>(v8950)
  t740 = extract<39:32>(v8950)
  t741 = extract<31:24>(v8950)
  t742 = extract<23:16>(v8950)
  t743 = extract<15:8>(v8950)
  t744 = extract<63:56>(v8958)
  t745 = extract<55:48>(v8958)
  t746 = extract<47:40>(v8958)
  t747 = extract<39:32>(v8958)
  t748 = extract<31:24>(v8958)
  t749 = extract<23:16>(v8958)
  t750 = extract<15:8>(v8958)
  t751 = extract<63:56>(v8970)
  t752 = extract<55:48>(v8970)
  t753 = extract<47:40>(v8970)
  t754 = extract<39:32>(v8970)
  t755 = extract<31:24>(v8970)
  t756 = extract<23:16>(v8970)
  t757 = extract<15:8>(v8970)
  t758 = extract<63:56>(v9238)
  t759 = extract<55:48>(v9238)
  t760 = extract<47:40>(v9238)
  t761 = extract<39:32>(v9238)
  t762 = extract<31:24>(v9238)
  t763 = extract<23:16>(v9238)
  t764 = extract<15:8>(v9238)
  t765 = extract<63:56>(v9285)
  t766 = extract<55:48>(v9285)
  t767 = extract<47:40>(v9285)
  t768 = extract<39:32>(v9285)
  t769 = extract<31:24>(v9285)
  t770 = extract<23:16>(v9285)
  t771 = extract<15:8>(v9285)
  t772 = extract<63:56>(v8988)
  t773 = extract<55:48>(v8988)
  t774 = extract<47:40>(v8988)
  t775 = extract<39:32>(v8988)
  t776 = extract<31:24>(v8988)
  t777 = extract<23:16>(v8988)
  t778 = extract<15:8>(v8988)
  t779 = extract<63:56>(v8968)
  t780 = extract<55:48>(v8968)
  t781 = extract<47:40>(v8968)
  t782 = extract<39:32>(v8968)
  t783 = extract<31:24>(v8968)
  t784 = extract<23:16>(v8968)
  t785 = extract<15:8>(v8968)
  t786 = extract<63:56>(v9363)
  t787 = extract<55:48>(v9363)
  t788 = extract<47:40>(v9363)
  t789 = extract<39:32>(v9363)
  t790 = extract<31:24>(v9363)
  t791 = extract<23:16>(v9363)
  t792 = extract<15:8>(v9363)
  t793 = extract<63:56>(v8972)
  t794 = extract<55:48>(v8972)
  t795 = extract<47:40>(v8972)
  t796 = extract<39:32>(v8972)
  t797 = extract<31:24>(v8972)
  t798 = extract<23:16>(v8972)
  t799 = extract<15:8>(v8972)
  t800 = extract<63:56>(v8974)
  t801 = extract<55:48>(v8974)
  t802 = extract<47:40>(v8974)
  t803 = extract<39:32>(v8974)
  t804 = extract<31:24>(v8974)
  t805 = extract<23:16>(v8974)
  t806 = extract<15:8>(v8974)
  t807 = extract<63:56>(v8980)
  t808 = extract<55:48>(v8980)
  t809 = extract<47:40>(v8980)
  t810 = extract<39:32>(v8980)
  t811 = extract<31:24>(v8980)
  t812 = extract<23:16>(v8980)
  t813 = extract<15:8>(v8980)
  t814 = extract<63:56>(v9360)
  t815 = extract<55:48>(v9360)
  t816 = extract<47:40>(v9360)
  t817 = extract<39:32>(v9360)
  t818 = extract<31:24>(v9360)
  t819 = extract<23:16>(v9360)
  t820 = extract<15:8>(v9360)
  t821 = extract<63:56>(v8990)
  t822 = extract<55:48>(v8990)
  t823 = extract<47:40>(v8990)
  t824 = extract<39:32>(v8990)
  t825 = extract<31:24>(v8990)
  t826 = extract<23:16>(v8990)
  t827 = extract<15:8>(v8990)
  t828 = extract<63:56>(v8994)
  t829 = extract<55:48>(v8994)
  t830 = extract<47:40>(v8994)
  t831 = extract<39:32>(v8994)
  t832 = extract<31:24>(v8994)
  t833 = extract<23:16>(v8994)
  t834 = extract<15:8>(v8994)
  t835 = concat(v9051, v9052, v9053, v9054, v9055, v9056, v9057, v9058, v9032, v9033, v9034, v9035, v9036, v9037, v9038, v9039)
  t836 = concat(v9081, v9082, v9083, v9084, v9085, v9086, v9087, v9088, v9062, v9063, v9064, v9065, v9066, v9067, v9068, v9069)
  t837 = concat(v9122, v9123, v9124, v9125, v9126, v9127, v9128, v9129, v9111, v9112, v9113, v9114, v9115, v9116, v9117, v9118)
  t838 = concat(v9228, v9229, v9230, v9231, v9232, v9233, v9234, v9235, v9190, v9191, v9192, v9193, v9194, v9195, v9196, v9197)
  t839 = concat(v9418, v9419, v9420, v9421, v9422, v9423, v9424, v9425, v9407, v9408, v9409, v9410, v9411, v9412, v9413, v9414)
  t840 = concat(v9440, v9441, v9442, v9443, v9444, v9445, v9446, v9447, v9429, v9430, v9431, v9432, v9433, v9434, v9435, v9436)
  t841 = concat(v9481, v9482, v9483, v9484, v9485, v9486, v9487, v9488, v9462, v9463, v9464, v9465, v9466, v9467, v9468, v9469)
  t842 = concat(v9541, v9542, v9543, v9544, v9545, v9546, v9547, v9548, v9522, v9523, v9524, v9525, v9526, v9527, v9528, v9529)
  t843 = concat(v9571, v9572, v9573, v9574, v9575, v9576, v9577, v9578, v9552, v9553, v9554, v9555, v9556, v9557, v9558, v9559)
  t844 = concat(v9582, v9583, v9584, v9585, v9586, v9587, v9588, v9589, v9563, v9564, v9565, v9566, v9567, v9568, v9569, v9570)
  t845 = extract<63:56>(v10697)
  t846 = extract<55:48>(v10697)
  t847 = extract<47:40>(v10697)
  t848 = extract<39:32>(v10697)
  t849 = extract<31:24>(v10697)
  t850 = extract<23:16>(v10697)
  t851 = extract<15:8>(v10697)
  t852 = extract<63:56>(v10703)
  t853 = extract<55:48>(v10703)
  t854 = extract<47:40>(v10703)
  t855 = extract<39:32>(v10703)
  t856 = extract<31:24>(v10703)
  t857 = extract<23:16>(v10703)
  t858 = extract<15:8>(v10703)
  t859 = extract<63:56>(v10813)
  t860 = extract<55:48>(v10813)
  t861 = extract<47:40>(v10813)
  t862 = extract<39:32>(v10813)
  t863 = extract<31:24>(v10813)
  t864 = extract<23:16>(v10813)
  t865 = extract<15:8>(v10813)
  t866 = extract<63:56>(v10923)
  t867 = extract<55:48>(v10923)
  t868 = extract<47:40>(v10923)
  t869 = extract<39:32>(v10923)
  t870 = extract<31:24>(v10923)
  t871 = extract<23:16>(v10923)
  t872 = extract<15:8>(v10923)
  t873 = extract<63:56>(v10929)
  t874 = extract<55:48>(v10929)
  t875 = extract<47:40>(v10929)
  t876 = extract<39:32>(v10929)
  t877 = extract<31:24>(v10929)
  t878 = extract<23:16>(v10929)
  t879 = extract<15:8>(v10929)
  t880 = extract<63:56>(v10967)
  t881 = extract<55:48>(v10967)
  t882 = extract<47:40>(v10967)
  t883 = extract<39:32>(v10967)
  t884 = extract<31:24>(v10967)
  t885 = extract<23:16>(v10967)
  t886 = extract<15:8>(v10967)
  t887 = extract<63:56>(v10951)
  t888 = extract<55:48>(v10951)
  t889 = extract<47:40>(v10951)
  t890 = extract<39:32>(v10951)
  t891 = extract<31:24>(v10951)
  t892 = extract<23:16>(v10951)
  t893 = extract<15:8>(v10951)
  t894 = extract<63:56>(v10953)
  t895 = extract<55:48>(v10953)
  t896 = extract<47:40>(v10953)
  t897 = extract<39:32>(v10953)
  t898 = extract<31:24>(v10953)
  t899 = extract<23:16>(v10953)
  t900 = extract<15:8>(v10953)
  t901 = extract<63:56>(v10959)
  t902 = extract<55:48>(v10959)
  t903 = extract<47:40>(v10959)
  t904 = extract<39:32>(v10959)
  t905 = extract<31:24>(v10959)
  t906 = extract<23:16>(v10959)
  t907 = extract<15:8>(v10959)
  t908 = extract<63:56>(v11339)
  t909 = extract<55:48>(v11339)
  t910 = extract<47:40>(v11339)
  t911 = extract<39:32>(v11339)
  t912 = extract<31:24>(v11339)
  t913 = extract<23:16>(v11339)
  t914 = extract<15:8>(v11339)
  t915 = concat(v11060, v11061, v11062, v11063, v11064, v11065, v11066, v11067, v11041, v11042, v11043, v11044, v11045, v11046, v11047, v11048)
  t916 = concat(v11101, v11102, v11103, v11104, v11105, v11106, v11107, v11108, v11090, v11091, v11092, v11093, v11094, v11095, v11096, v11097)
  t917 = concat(v11419, v11420, v11421, v11422, v11423, v11424, v11425, v11426, v11408, v11409, v11410, v11411, v11412, v11413, v11414, v11415)
  t918 = concat(v11460, v11461, v11462, v11463, v11464, v11465, v11466, v11467, v11441, v11442, v11443, v11444, v11445, v11446, v11447, v11448)
  t919 = concat(v11520, v11521, v11522, v11523, v11524, v11525, v11526, v11527, v11501, v11502, v11503, v11504, v11505, v11506, v11507, v11508)
  t920 = extract<63:56>(v12701)
  t921 = extract<55:48>(v12701)
  t922 = extract<47:40>(v12701)
  t923 = extract<39:32>(v12701)
  t924 = extract<31:24>(v12701)
  t925 = extract<23:16>(v12701)
  t926 = extract<15:8>(v12701)
  t927 = extract<63:56>(v12689)
  t928 = extract<55:48>(v12689)
  t929 = extract<47:40>(v12689)
  t930 = extract<39:32>(v12689)
  t931 = extract<31:24>(v12689)
  t932 = extract<23:16>(v12689)
  t933 = extract<15:8>(v12689)
  t934 = extract<63:56>(v12699)
  t935 = extract<55:48>(v12699)
  t936 = extract<47:40>(v12699)
  t937 = extract<39:32>(v12699)
  t938 = extract<31:24>(v12699)
  t939 = extract<23:16>(v12699)
  t940 = extract<15:8>(v12699)
  t941 = extract<63:56>(v12703)
  t942 = extract<55:48>(v12703)
  t943 = extract<47:40>(v12703)
  t944 = extract<39:32>(v12703)
  t945 = extract<31:24>(v12703)
  t946 = extract<23:16>(v12703)
  t947 = extract<15:8>(v12703)
  t948 = extract<63:56>(v12705)
  t949 = extract<55:48>(v12705)
  t950 = extract<47:40>(v12705)
  t951 = extract<39:32>(v12705)
  t952 = extract<31:24>(v12705)
  t953 = extract<23:16>(v12705)
  t954 = extract<15:8>(v12705)
  t955 = extract<63:56>(v12853)
  t956 = extract<55:48>(v12853)
  t957 = extract<47:40>(v12853)
  t958 = extract<39:32>(v12853)
  t959 = extract<31:24>(v12853)
  t960 = extract<23:16>(v12853)
  t961 = extract<15:8>(v12853)
  t962 = extract<63:56>(v12685)
  t963 = extract<55:48>(v12685)
  t964 = extract<47:40>(v12685)
  t965 = extract<39:32>(v12685)
  t966 = extract<31:24>(v12685)
  t967 = extract<23:16>(v12685)
  t968 = extract<15:8>(v12685)
  t969 = extract<63:56>(v12961)
  t970 = extract<55:48>(v12961)
  t971 = extract<47:40>(v12961)
  t972 = extract<39:32>(v12961)
  t973 = extract<31:24>(v12961)
  t974 = extract<23:16>(v12961)
  t975 = extract<15:8>(v12961)
  t976 = extract<63:56>(v12991)
  t977 = extract<55:48>(v12991)
  t978 = extract<47:40>(v12991)
  t979 = extract<39:32>(v12991)
  t980 = extract<31:24>(v12991)
  t981 = extract<23:16>(v12991)
  t982 = extract<15:8>(v12991)
  t983 = extract<7:0>(v13157)
  t984 = (0x2 * extract<7:0>(v13157))
  t985 = (0x3 * extract<7:0>(v13157))
  t986 = (0x4 * extract<7:0>(v13157))
  t987 = (0x5 * extract<7:0>(v13157))
  t988 = (0x6 * extract<7:0>(v13157))
  t989 = (0x7 * extract<7:0>(v13157))
  t990 = (0x8 * extract<7:0>(v13157))
  t991 = (0x9 * extract<7:0>(v13157))
  t992 = (0xa * extract<7:0>(v13157))
  t993 = (0xb * extract<7:0>(v13157))
  t994 = (0xc * extract<7:0>(v13157))
  t995 = (0xd * extract<7:0>(v13157))
  t996 = (0xe * extract<7:0>(v13157))
  t997 = (0xf * extract<7:0>(v13157))
  t998 = (0x10 * extract<7:0>(v13157))
  t999 = (0x11 * extract<7:0>(v13157))
  t1000 = (0x12 * extract<7:0>(v13157))
  t1001 = (0x13 * extract<7:0>(v13157))
  t1002 = (0x14 * extract<7:0>(v13157))
  t1003 = (0x15 * extract<7:0>(v13157))
  t1004 = (0x16 * extract<7:0>(v13157))
  t1005 = (0x17 * extract<7:0>(v13157))
  t1006 = (0x18 * extract<7:0>(v13157))
  t1007 = (0x19 * extract<7:0>(v13157))
  t1008 = (0x1a * extract<7:0>(v13157))
  t1009 = (0x1b * extract<7:0>(v13157))
  t1010 = (0x1c * extract<7:0>(v13157))
  t1011 = (0x1d * extract<7:0>(v13157))
  t1012 = (0x1e * extract<7:0>(v13157))
  t1013 = (0x1f * extract<7:0>(v13157))
  t1014 = (0x20 * extract<7:0>(v13157))
  t1015 = (0x21 * extract<7:0>(v13157))
  t1016 = (0x22 * extract<7:0>(v13157))
  t1017 = (0x23 * extract<7:0>(v13157))
  t1018 = (0x24 * extract<7:0>(v13157))
  t1019 = (0x25 * extract<7:0>(v13157))
  t1020 = (0x26 * extract<7:0>(v13157))
  t1021 = (0x27 * extract<7:0>(v13157))
  t1022 = (0x28 * extract<7:0>(v13157))
  t1023 = (0x29 * extract<7:0>(v13157))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429f08bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14115ca7f: mov rbp, rsp
    rbp = v2770;

    // 0x14115ca89: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14115ca94: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14115ca9d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14115cab2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14115cabe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14115caf5: mov rcx, rsi
    rcx = v2900;

    // 0x14115cb08: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14115cb17: imul rdx, r13
    rdx = v2920;

    // 0x14115cb21: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14115cb30: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14115cb3c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14115cb4b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14115cb78: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14115cb9f: imul rdi, r8
    rdi = t1;

    // 0x14115cba3: mov r8d, edi
    r8 = t2;

    // 0x14115cba6: and r8d, 0x1fffffc
    r8 = t3;

    // 0x14115cbad: lea ecx, [r15 + rdi]
    rcx = t4;

    // 0x14115cbb6: and ecx, eax
    rcx = t5;

    // 0x14115cbb8: mov r9, r15
    r9 = v3054;

    // 0x14115cbc3: mov r10, rdi
    r10 = v3058;

    // 0x14115cbc6: shr r10, 0x19
    r10 = t6;

    // 0x14115cbca: mov r11d, r10d
    r11 = t7;

    // 0x14115cbcd: and r11d, eax
    r11 = t8;

    // 0x14115cbd5: seta bl
    rbx = t9;

    // 0x14115cbd8: add r9d, ebx
    r9 = t10;

    // 0x14115cbdb: lea r8d, [r9 + r10]
    r8 = t11;

    // 0x14115cbdf: mov r14d, r8d
    r14 = t11;

    // 0x14115cbe2: shl r8, 0x19
    r8 = t12;

    // 0x14115cbe6: or rcx, r8
    rcx = t13;

    // 0x14115cbe9: and r14d, eax
    r14 = t14;

    // 0x14115cbf0: mov r8, rdi
    r8 = v3058;

    // 0x14115cbf3: shr r8, 0x32
    r8 = t15;

    // 0x14115cbf7: add r15d, r8d
    r15 = t16;

    // 0x14115cc07: seta r12b
    r12 = t17;

    // 0x14115cc15: sete r14b
    r14 = t18;

    // 0x14115cc19: and r14d, ebx
    r14 = t19;

    // 0x14115cc1c: or r14d, r12d
    r14 = t20;

    // 0x14115cc1f: add r14d, r15d
    r14 = t21;

    // 0x14115cc22: shl r14, 0x32
    r14 = t22;

    // 0x14115cc30: and rcx, rdx
    rcx = t23;

    // 0x14115cc33: or rcx, r14
    rcx = t24;

    // 0x14115cc3d: sub r9, rcx
    r9 = t25;

    // 0x14115cc40: imul r9, r13
    r9 = v3298;

    // 0x14115cc52: mov r11, qword ptr [rbp - 0x28]
    r11 = v2857;

    // 0x14115cc76: imul r14, r13
    r14 = v3342;

    // 0x14115cca5: mov r12, qword ptr [rbp - 0x70]
    r12 = v2844;

    // 0x14115ccaf: imul rbx, r15
    rbx = v3402;

    // 0x14115cccc: lea r9d, [rsi + rdi]
    r9 = t26;

    // 0x14115ccd0: and r9d, eax
    r9 = t27;

    // 0x14115ccd3: mov rdi, rsi
    rdi = v3453;

    // 0x14115ccd6: mov rdx, rsi
    rdx = v3453;

    // 0x14115ccec: seta sil
    rsi = t28;

    // 0x14115ccf0: add r10d, esi
    r10 = t29;

    // 0x14115ccf3: add edi, r10d
    rdi = t29;

    // 0x14115ccf6: and eax, edi
    rax = t30;

    // 0x14115ccf8: shl rdi, 0x19
    rdi = t31;

    // 0x14115ccfc: or r9, rdi
    r9 = t32;

    // 0x14115ccff: mov rdi, rdx
    rdi = v3477;

    // 0x14115cd06: add edi, r8d
    rdi = t33;

    // 0x14115cd0e: seta bl
    rbx = t34;

    // 0x14115cd1a: sete al
    rax = t35;

    // 0x14115cd1d: and eax, esi
    rax = t36;

    // 0x14115cd1f: or eax, ebx
    rax = t37;

    // 0x14115cd21: add eax, edi
    rax = t38;

    // 0x14115cd2d: and r9, rdx
    r9 = t39;

    // 0x14115cd30: shl rax, 0x32
    rax = t40;

    // 0x14115cd34: or r9, rax
    r9 = t41;

    // 0x14115cd42: mov r10, r11
    r10 = v3314;

    // 0x14115cd77: mov r8, rdi
    r8 = v3706;

    // 0x14115cd9d: mov r11, rax
    r11 = v3797;

    // 0x14115cda0: sub r11, r9
    r11 = t42;

    // 0x14115cda3: imul r11, r13
    r11 = v3801;

    // 0x14115cdd8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3000;

    // 0x14115cddf: sub rsi, rax
    rsi = t43;

    // 0x14115cde2: add rcx, rsi
    rcx = t44;

    // 0x14115cdef: add rax, rcx
    rax = t45;

    // 0x14115cdf2: imul rax, r15
    rax = v3928;

    // 0x14115ce2f: mov r11, r12
    r11 = v3410;

    // 0x14115ce32: mov rax, r12
    rax = v3410;

    // 0x14115ce63: imul rax, qword ptr [rbp - 0x10]
    rax = t46;

    // 0x14115ce72: mov r15, rax
    r15 = v4061;

    // 0x14115ce75: xor r15, rbx
    r15 = t47;

    // 0x14115ce78: imul r15, rbx
    r15 = t48;

    // 0x14115ce7c: mov rcx, r15
    rcx = v4076;

    // 0x14115ce7f: shr rcx, 0x3c
    rcx = t49;

    // 0x14115ce83: mov r14, r15
    r14 = v4076;

    // 0x14115ce86: shr r14, 0x20
    r14 = t50;

    // 0x14115ce8a: shr r14, cl
    r14 = t51;

    // 0x14115ce97: mov rdx, rax
    rdx = v4061;

    // 0x14115ce9a: mov r12, rax
    r12 = v4061;

    // 0x14115ce9d: xor rdx, r13
    rdx = t52;

    // 0x14115cea0: imul rdx, r13
    rdx = t53;

    // 0x14115cea4: mov rcx, rdx
    rcx = v4118;

    // 0x14115cea7: shr rcx, 0x3c
    rcx = t54;

    // 0x14115ceab: mov rax, rdx
    rax = v4118;

    // 0x14115ceae: shr rax, 0x20
    rax = t55;

    // 0x14115ceb2: shr rax, cl
    rax = t56;

    // 0x14115ceb5: xor r14, r15
    r14 = t57;

    // 0x14115ceb8: imul r14, rbx
    r14 = t58;

    // 0x14115cebc: xor rax, rdx
    rax = t59;

    // 0x14115cebf: imul rax, r13
    rax = t60;

    // 0x14115cec3: xor rax, r14
    rax = t61;

    // 0x14115ced0: xor rdx, rax
    rdx = t62;

    // 0x14115cedd: mov rbx, r12
    rbx = v4109;

    // 0x14115cee7: xor rbx, rax
    rbx = t63;

    // 0x14115ceea: imul rbx, rax
    rbx = t64;

    // 0x14115ceee: mov rcx, rbx
    rcx = v4207;

    // 0x14115cef1: shr rcx, 0x3c
    rcx = t65;

    // 0x14115cef5: mov r15, rbx
    r15 = v4207;

    // 0x14115cef8: shr r15, 0x20
    r15 = t66;

    // 0x14115cefc: shr r15, cl
    r15 = t67;

    // 0x14115ceff: xor r15, rbx
    r15 = t68;

    // 0x14115cf02: imul r15, rax
    r15 = t69;

    // 0x14115cf06: xor r15, r14
    r15 = t70;

    // 0x14115cf13: xor rax, r15
    rax = t71;

    // 0x14115cf16: imul rsi, qword ptr [rbp - 0x50]
    rsi = v3910;

    // 0x14115cf21: or rax, rdx
    rax = t72;

    // 0x14115cf2b: sete bl
    rbx = t73;

    // 0x14115cf38: mov rdx, r12
    rdx = v4109;

    // 0x14115cf3b: xor rdx, rax
    rdx = t74;

    // 0x14115cf3e: imul rdx, rax
    rdx = t75;

    // 0x14115cf42: mov rcx, rdx
    rcx = v4316;

    // 0x14115cf45: shr rcx, 0x3c
    rcx = t76;

    // 0x14115cf49: mov r15, rdx
    r15 = v4316;

    // 0x14115cf4c: shr r15, 0x20
    r15 = t77;

    // 0x14115cf50: shr r15, cl
    r15 = t78;

    // 0x14115cf53: xor r15, rdx
    r15 = t79;

    // 0x14115cf56: imul r15, rax
    r15 = t80;

    // 0x14115cf5a: xor r15, r14
    r15 = t81;

    // 0x14115cf67: xor rax, r15
    rax = t82;

    // 0x14115cf76: sete al
    rax = t83;

    // 0x14115cf79: and eax, ebx
    rax = t84;

    // 0x14115cf7f: imul r10, rax
    r10 = t85;

    // 0x14115cf91: lea rax, [r10 + rdi]
    rax = t86;

    // 0x14115cfa9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3453;

    // 0x14115cfad: mov rdx, rsi
    rdx = v4450;

    // 0x14115cfb0: xor rdx, rax
    rdx = v4448;

    // 0x14115cfb7: mov rcx, rdx
    rcx = v4461;

    // 0x14115cfbe: mov r15, rdx
    r15 = v4461;

    // 0x14115cfe6: mov rdx, rsi
    rdx = v4450;

    // 0x14115cfe9: xor rdx, rax
    rdx = v4511;

    // 0x14115cff0: mov rcx, rdx
    rcx = v4522;

    // 0x14115cff7: mov r12, rdx
    r12 = v4522;

    // 0x14115d022: mov rax, rsi
    rax = v4450;

    // 0x14115d025: xor rax, rdi
    rax = v4578;

    // 0x14115d02c: mov rcx, rax
    rcx = v4589;

    // 0x14115d033: mov r15, rax
    r15 = v4589;

    // 0x14115d057: or rax, rdx
    rax = v4571;

    // 0x14115d068: mov rdx, rsi
    rdx = v4450;

    // 0x14115d06b: xor rdx, rax
    rdx = v4661;

    // 0x14115d072: mov rcx, rdx
    rcx = v4672;

    // 0x14115d079: mov rsi, rdx
    rsi = v4672;

    // 0x14115d083: mov rcx, qword ptr [rbp - 8]
    rcx = v3809;

    // 0x14115d0bc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3936;

    // 0x14115d0cf: mov rcx, rax
    rcx = v4771;

    // 0x14115d0d6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4013;

    // 0x14115d0dd: sub r13, r10
    r13 = t87;

    // 0x14115d0ea: add rax, r13
    rax = t88;

    // 0x14115d0ed: imul rbx, rcx
    rbx = v4492;

    // 0x14115d0f1: add rax, rbx
    rax = t89;

    // 0x14115d0fe: mov r15, qword ptr [rbp - 0x28]
    r15 = v2857;

    // 0x14115d108: sub rcx, r10
    rcx = t90;

    // 0x14115d10b: mov r13, qword ptr [rbp - 0x38]
    r13 = v2896;

    // 0x14115d10f: imul rax, r13
    rax = v4823;

    // 0x14115d117: sub rcx, rax
    rcx = t91;

    // 0x14115d124: add rdi, rcx
    rdi = t92;

    // 0x14115d151: imul rdx, r13
    rdx = v4927;

    // 0x14115d18c: mov r11, qword ptr [rbp - 0x50]
    r11 = v3382;

    // 0x14115d190: imul rsi, r11
    rsi = v4966;

    // 0x14115d1a8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3054;

    // 0x14115d1ac: mov rsi, rbx
    rsi = v5027;

    // 0x14115d1af: xor rsi, rdx
    rsi = v5025;

    // 0x14115d1b6: mov rcx, rsi
    rcx = v5038;

    // 0x14115d1bd: mov rax, rsi
    rax = v5038;

    // 0x14115d1d1: mov r9, rbx
    r9 = v5027;

    // 0x14115d1d4: xor r9, r8
    r9 = v5067;

    // 0x14115d1db: mov rcx, r9
    rcx = v5078;

    // 0x14115d1e2: mov r10, r9
    r10 = v5078;

    // 0x14115d204: mov r8, rbx
    r8 = v5027;

    // 0x14115d207: xor r8, rsi
    r8 = v5129;

    // 0x14115d20e: mov rcx, r8
    rcx = v5140;

    // 0x14115d215: mov rdx, r8
    rdx = v5140;

    // 0x14115d233: mov r8, rbx
    r8 = v5027;

    // 0x14115d236: xor r8, rsi
    r8 = v5187;

    // 0x14115d23d: mov rcx, r8
    rcx = v5198;

    // 0x14115d244: mov r9, r8
    r9 = v5198;

    // 0x14115d272: imul rdi, r11
    rdi = v4891;

    // 0x14115d2ae: mov r10, rbx
    r10 = v5027;

    // 0x14115d2b1: xor r10, r8
    r10 = v5333;

    // 0x14115d2b8: mov rcx, r10
    rcx = v5344;

    // 0x14115d2bf: mov r9, r10
    r9 = v5344;

    // 0x14115d2d0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4263;

    // 0x14115d307: mov r8, qword ptr [rbp - 0x98]
    r8 = v4109;

    // 0x14115d30e: xor r8, rax
    r8 = t93;

    // 0x14115d311: imul r8, rax
    r8 = t94;

    // 0x14115d315: mov rcx, r8
    rcx = v5454;

    // 0x14115d318: shr rcx, 0x3c
    rcx = t95;

    // 0x14115d31c: mov r9, r8
    r9 = v5454;

    // 0x14115d31f: shr r9, 0x20
    r9 = t96;

    // 0x14115d323: shr r9, cl
    r9 = t97;

    // 0x14115d32d: xor r9, r8
    r9 = t98;

    // 0x14115d330: imul r9, rax
    r9 = t99;

    // 0x14115d334: xor r9, r14
    r9 = t100;

    // 0x14115d33b: sub r9, rdx
    r9 = v5512;

    // 0x14115d348: add rax, r9
    rax = t101;

    // 0x14115d34b: imul rax, qword ptr [rbp - 0x58]
    rax = t102;

    // 0x14115d350: add rax, rdx
    rax = v5541;

    // 0x14115d353: mov rdi, rax
    rdi = v5545;

    // 0x14115d360: imul rax, qword ptr [rbp - 0xc8]
    rax = t103;

    // 0x14115d372: mov r9, rax
    r9 = v5557;

    // 0x14115d375: xor r9, r8
    r9 = t104;

    // 0x14115d378: imul r9, r8
    r9 = t105;

    // 0x14115d37c: mov rcx, r9
    rcx = v5572;

    // 0x14115d37f: shr rcx, 0x3c
    rcx = t106;

    // 0x14115d383: mov rdx, r9
    rdx = v5572;

    // 0x14115d386: shr rdx, 0x20
    rdx = t107;

    // 0x14115d38a: shr rdx, cl
    rdx = t108;

    // 0x14115d397: mov r11, rax
    r11 = v5557;

    // 0x14115d39a: xor r11, r10
    r11 = t109;

    // 0x14115d39d: imul r11, r10
    r11 = t110;

    // 0x14115d3a1: mov rcx, r11
    rcx = v5612;

    // 0x14115d3a4: shr rcx, 0x3c
    rcx = t111;

    // 0x14115d3a8: mov rbx, r11
    rbx = v5612;

    // 0x14115d3ab: shr rbx, 0x20
    rbx = t112;

    // 0x14115d3af: shr rbx, cl
    rbx = t113;

    // 0x14115d3b2: xor rdx, r9
    rdx = t114;

    // 0x14115d3b5: imul rdx, r8
    rdx = t115;

    // 0x14115d3b9: xor rbx, r11
    rbx = t116;

    // 0x14115d3bc: imul rbx, r10
    rbx = t117;

    // 0x14115d3c0: xor rbx, rdx
    rbx = t118;

    // 0x14115d3cd: xor r8, rbx
    r8 = t119;

    // 0x14115d3da: mov r10, rax
    r10 = v5557;

    // 0x14115d3dd: xor r10, r9
    r10 = t120;

    // 0x14115d3e0: imul r10, r9
    r10 = t121;

    // 0x14115d3e4: mov rcx, r10
    rcx = v5690;

    // 0x14115d3e7: shr rcx, 0x3c
    rcx = t122;

    // 0x14115d3eb: mov r11, r10
    r11 = v5690;

    // 0x14115d3ee: shr r11, 0x20
    r11 = t123;

    // 0x14115d3f2: shr r11, cl
    r11 = t124;

    // 0x14115d3f5: xor r11, r10
    r11 = t125;

    // 0x14115d3f8: imul r11, r9
    r11 = t126;

    // 0x14115d3fc: xor r11, rdx
    r11 = t127;

    // 0x14115d409: xor rcx, r11
    rcx = t128;

    // 0x14115d420: sub r10, rdi
    r10 = t129;

    // 0x14115d423: imul r10, rsi
    r10 = v5768;

    // 0x14115d427: or rcx, r8
    rcx = t130;

    // 0x14115d42a: sete bl
    rbx = t131;

    // 0x14115d437: mov r9, rax
    r9 = v5557;

    // 0x14115d43a: xor r9, r8
    r9 = t132;

    // 0x14115d43d: imul r9, r8
    r9 = t133;

    // 0x14115d441: mov rcx, r9
    rcx = v5800;

    // 0x14115d444: shr rcx, 0x3c
    rcx = t134;

    // 0x14115d448: mov r11, r9
    r11 = v5800;

    // 0x14115d44b: shr r11, 0x20
    r11 = t135;

    // 0x14115d44f: shr r11, cl
    r11 = t136;

    // 0x14115d452: xor r11, r9
    r11 = t137;

    // 0x14115d455: imul r11, r8
    r11 = t138;

    // 0x14115d45c: and r8b, bl
    r8 = t139;

    // 0x14115d45f: xor r11, rdx
    r11 = t140;

    // 0x14115d471: sete sil
    rsi = t141;

    // 0x14115d47f: xor rax, r9
    rax = t142;

    // 0x14115d482: imul rax, r9
    rax = t143;

    // 0x14115d486: mov rcx, rax
    rcx = v5884;

    // 0x14115d489: shr rcx, 0x3c
    rcx = t144;

    // 0x14115d48d: mov r11, rax
    r11 = v5884;

    // 0x14115d490: shr r11, 0x20
    r11 = t145;

    // 0x14115d494: shr r11, cl
    r11 = t146;

    // 0x14115d497: movzx ecx, r8b
    rcx = t147;

    // 0x14115d49b: and esi, ecx
    rsi = t148;

    // 0x14115d49d: mov rbx, rsi
    rbx = v5918;

    // 0x14115d4a4: xor r11, rax
    r11 = t149;

    // 0x14115d4a7: imul r11, r9
    r11 = t150;

    // 0x14115d4ab: xor r11, rdx
    r11 = t151;

    // 0x14115d4b5: mov rdx, r11
    rdx = v5949;

    // 0x14115d4b8: sub rdx, rdi
    rdx = t152;

    // 0x14115d4bb: sub rdx, r10
    rdx = t153;

    // 0x14115d4c8: mov r11, qword ptr [rbp - 0x78]
    r11 = v3453;

    // 0x14115d4cc: xor r11, r8
    r11 = v5985;

    // 0x14115d4d3: mov rcx, r11
    rcx = v5996;

    // 0x14115d4da: mov rax, r11
    rax = v5996;

    // 0x14115d4ee: add rsi, rdx
    rsi = t154;

    // 0x14115d4f1: mov r15, qword ptr [rbp - 8]
    r15 = v4771;

    // 0x14115d50d: imul rsi, rbx
    rsi = t155;

    // 0x14115d511: mov rcx, rax
    rcx = v6066;

    // 0x14115d514: sub rcx, rdi
    rcx = t156;

    // 0x14115d517: sub rcx, r10
    rcx = t157;

    // 0x14115d51a: sub rcx, rsi
    rcx = t158;

    // 0x14115d527: add r14, rcx
    r14 = t159;

    // 0x14115d52a: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x14115d531: lea r11, [rdi + rax]
    r11 = t160;

    // 0x14115d539: lea rcx, [r10 + rsi]
    rcx = t161;

    // 0x14115d53d: add r11, rcx
    r11 = t162;

    // 0x14115d540: imul r14, r15
    r14 = v6116;

    // 0x14115d544: add rcx, rdi
    rcx = t163;

    // 0x14115d547: add rcx, r14
    rcx = t164;

    // 0x14115d554: sub r12, rcx
    r12 = t165;

    // 0x14115d561: mov r9, qword ptr [rbp - 0x80]
    r9 = v2974;

    // 0x14115d565: mov rdi, r9
    rdi = v6181;

    // 0x14115d568: xor rdi, rdx
    rdi = v6179;

    // 0x14115d56f: mov rcx, rdi
    rcx = v6192;

    // 0x14115d576: mov r13, rdi
    r13 = v6192;

    // 0x14115d58a: mov rax, r9
    rax = v6181;

    // 0x14115d58d: xor rax, r8
    rax = v6221;

    // 0x14115d594: mov rcx, rax
    rcx = v6232;

    // 0x14115d59b: mov r15, rax
    r15 = v6232;

    // 0x14115d5cd: mov r15, r9
    r15 = v6181;

    // 0x14115d5d0: mov rdi, r9
    rdi = v6181;

    // 0x14115d5d3: xor rdi, rax
    rdi = v6299;

    // 0x14115d5da: mov rcx, rdi
    rcx = v6312;

    // 0x14115d5e1: mov r8, rdi
    r8 = v6312;

    // 0x14115d602: add r11, r14
    r11 = t166;

    // 0x14115d605: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2857;

    // 0x14115d60b: mov r9, qword ptr [rbp - 0x50]
    r9 = v3382;

    // 0x14115d619: imul r12, rcx
    r12 = v6171;

    // 0x14115d61d: add r11, r12
    r11 = t167;

    // 0x14115d630: mov rdi, r15
    rdi = v6301;

    // 0x14115d633: xor rdi, rax
    rdi = v6423;

    // 0x14115d63a: mov rcx, rdi
    rcx = v6434;

    // 0x14115d641: mov r8, rdi
    r8 = v6434;

    // 0x14115d66a: mov r9, rcx
    r9 = v6505;

    // 0x14115d677: mov r8, r15
    r8 = v6301;

    // 0x14115d67a: xor r8, rax
    r8 = v6509;

    // 0x14115d681: mov rcx, r8
    rcx = v6520;

    // 0x14115d688: mov rdi, r8
    rdi = v6520;

    // 0x14115d6b0: mov rax, rdi
    rax = v6580;

    // 0x14115d6b3: sub rax, qword ptr [rbp - 0x60]
    rax = t168;

    // 0x14115d6b7: sub rax, r10
    rax = t169;

    // 0x14115d6ba: sub rax, rsi
    rax = t170;

    // 0x14115d6bd: sub rax, r14
    rax = t171;

    // 0x14115d6c0: sub rax, r12
    rax = t172;

    // 0x14115d6cd: add rcx, rax
    rcx = t173;

    // 0x14115d6d4: add rcx, r11
    rcx = v6406;

    // 0x14115d6e5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2844;

    // 0x14115d6ed: mov r9, qword ptr [rbp - 0x10]
    r9 = v2805;

    // 0x14115d6f1: sub rax, r9
    rax = t174;

    // 0x14115d6fe: add r8, rax
    r8 = t175;

    // 0x14115d720: lea rdx, [r9 + r8]
    rdx = v6681;

    // 0x14115d728: mov rax, rcx
    rax = v6675;

    // 0x14115d72b: sub rax, rdx
    rax = t176;

    // 0x14115d72e: add rdi, rax
    rdi = t177;

    // 0x14115d731: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2987;

    // 0x14115d738: mov rdx, r15
    rdx = v6755;

    // 0x14115d73b: mov rax, qword ptr [rbp - 0x68]
    rax = v2831;

    // 0x14115d73f: and rdx, rax
    rdx = t178;

    // 0x14115d742: add rdx, rdx
    rdx = t179;

    // 0x14115d745: lea rsi, [r15 + rax]
    rsi = t180;

    // 0x14115d749: mov rcx, rsi
    rcx = v6776;

    // 0x14115d74c: sub rsi, rdx
    rsi = t181;

    // 0x14115d74f: imul rdi, qword ptr [rbp - 0x58]
    rdi = t182;

    // 0x14115d75e: mov r14, rax
    r14 = v6759;

    // 0x14115d764: and rcx, r10
    rcx = t183;

    // 0x14115d767: mov r13, rax
    r13 = v6759;

    // 0x14115d76a: mov rdx, rax
    rdx = v6759;

    // 0x14115d771: mov rbx, r15
    rbx = v6755;

    // 0x14115d774: shr rbx, 0x26
    rbx = t184;

    // 0x14115d778: mov rax, r15
    rax = v6755;

    // 0x14115d77b: shr rax, 0x25
    rax = t185;

    // 0x14115d77f: mov r12, rdx
    r12 = v6812;

    // 0x14115d786: and eax, r12d
    rax = t186;

    // 0x14115d78c: adc ebx, r13d
    rbx = t187;

    // 0x14115d78f: and rsi, r10
    rsi = t188;

    // 0x14115d795: sbb ebx, eax
    rbx = t189;

    // 0x14115d797: mov rax, qword ptr [rbp - 0x48]
    rax = t190;

    // 0x14115d79b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5006;

    // 0x14115d7a2: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5263;

    // 0x14115d7ad: shl rbx, 0x26
    rbx = t191;

    // 0x14115d7b1: or rbx, rsi
    rbx = t192;

    // 0x14115d7be: sub rsi, rdi
    rsi = t193;

    // 0x14115d7c1: mov r13, rsi
    r13 = v6930;

    // 0x14115d7c4: sub r13, r9
    r13 = t194;

    // 0x14115d7d1: imul rax, r9
    rax = t195;

    // 0x14115d7d5: add r13, rbx
    r13 = t196;

    // 0x14115d7d8: sub r13, r8
    r13 = v6954;

    // 0x14115d7db: add rax, rsi
    rax = t197;

    // 0x14115d7de: sub rax, r8
    rax = v6970;

    // 0x14115d7eb: mov r14, rdx
    r14 = v6812;

    // 0x14115d7f1: add r14, r14
    r14 = v6990;

    // 0x14115d7f8: mov r10, r8
    r10 = v7005;

    // 0x14115d7fb: sub r10, r14
    r10 = v7007;

    // 0x14115d80b: mov r11, qword ptr [rbp - 0x18]
    r11 = v5748;

    // 0x14115d80f: imul r13, r11
    r13 = v6962;

    // 0x14115d813: mov r15, qword ptr [rbp - 8]
    r15 = v6037;

    // 0x14115d817: or r15, qword ptr [rbp - 0x40]
    r15 = t198;

    // 0x14115d81b: sub rax, r13
    rax = t199;

    // 0x14115d81e: imul rax, r15
    rax = t200;

    // 0x14115d830: mov rdx, r10
    rdx = v7009;

    // 0x14115d88f: lea rcx, [rsi + r12]
    rcx = t201;

    // 0x14115d893: add r10, rsi
    r10 = t202;

    // 0x14115d896: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6724;

    // 0x14115d89a: sub rcx, rdx
    rcx = t203;

    // 0x14115d89d: sub r10, rdx
    r10 = t204;

    // 0x14115d8a0: add rdi, rdx
    rdi = t205;

    // 0x14115d8a3: sub rcx, r13
    rcx = t206;

    // 0x14115d8a6: sub r10, r13
    r10 = t207;

    // 0x14115d8a9: add rdi, r13
    rdi = t208;

    // 0x14115d8ac: sub rcx, rax
    rcx = t209;

    // 0x14115d8af: sub r10, rax
    r10 = t210;

    // 0x14115d8b2: add rdi, rax
    rdi = t211;

    // 0x14115d8b5: mov r8, qword ptr [rbp - 0x30]
    r8 = v6389;

    // 0x14115d8b9: imul rcx, r8
    rcx = v7301;

    // 0x14115d8bd: sub r10, rcx
    r10 = t212;

    // 0x14115d8c0: add rdi, rcx
    rdi = t213;

    // 0x14115d8cd: add rcx, rdi
    rcx = t214;

    // 0x14115d8d0: mov r9, qword ptr [rbp - 0x90]
    r9 = v6551;

    // 0x14115d8db: add rcx, r10
    rcx = v7349;

    // 0x14115d8de: mov rdi, qword ptr [rbp - 0x150]
    rdi = v2818;

    // 0x14115d8e5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2928;

    // 0x14115d8ec: sub rdi, r10
    rdi = t215;

    // 0x14115d8f1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5423;

    // 0x14115d902: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4365;

    // 0x14115d909: or rdx, qword ptr [rbp - 0x138]
    rdx = t216;

    // 0x14115d910: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x14115d917: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6654;

    // 0x14115d922: setne cl
    rcx = t217;

    // 0x14115d927: and sil, cl
    rsi = t218;

    // 0x14115d92a: mov r12, r15
    r12 = v7047;

    // 0x14115d92d: or r12, r11
    r12 = t219;

    // 0x14115d930: mov r15, r8
    r15 = v7325;

    // 0x14115d933: or r15, r9
    r15 = v7456;

    // 0x14115d936: movzx ecx, sil
    rcx = t220;

    // 0x14115d93a: or rcx, r15
    rcx = t221;

    // 0x14115d93d: or rcx, r12
    rcx = t222;

    // 0x14115d940: imul rcx, rdi
    rcx = t223;

    // 0x14115d944: add rcx, r10
    rcx = t224;

    // 0x14115d959: imul rdi, r10
    rdi = t225;

    // 0x14115d95d: or rax, qword ptr [rbp - 0x58]
    rax = t226;

    // 0x14115d961: imul rax, r10
    rax = t227;

    // 0x14115d96f: mov rcx, rax
    rcx = v7521;

    // 0x14115d972: imul rcx, r9
    rcx = t228;

    // 0x14115d976: add rcx, rdi
    rcx = t229;

    // 0x14115d979: imul rax, rsi
    rax = t230;

    // 0x14115d987: imul rsi, r10
    rsi = t231;

    // 0x14115d98b: imul r10, r9
    r10 = t232;

    // 0x14115d98f: add rsi, rax
    rsi = t233;

    // 0x14115d992: add r10, rax
    r10 = t234;

    // 0x14115d995: imul rsi, r12
    rsi = t235;

    // 0x14115d999: add rcx, rsi
    rcx = t236;

    // 0x14115d99c: mov rax, r10
    rax = v7563;

    // 0x14115d99f: sub rax, rsi
    rax = t237;

    // 0x14115d9a2: imul rax, r15
    rax = v7585;

    // 0x14115d9a6: add rax, rcx
    rax = t238;

    // 0x14115d9ba: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3706;

    // 0x14115d9cf: mov rax, qword ptr [rbp - 0x98]
    rax = v4109;

    // 0x14115d9d6: mov rdi, rax
    rdi = v7626;

    // 0x14115d9d9: xor rdi, r10
    rdi = t239;

    // 0x14115d9dc: imul rdi, r10
    rdi = t240;

    // 0x14115d9e0: mov rcx, rdi
    rcx = v7637;

    // 0x14115d9e3: shr rcx, 0x3c
    rcx = t241;

    // 0x14115d9e7: mov r9, rdi
    r9 = v7637;

    // 0x14115d9ea: shr r9, 0x20
    r9 = t242;

    // 0x14115d9ee: shr r9, cl
    r9 = t243;

    // 0x14115d9ff: xor edi, r9d
    rdi = t244;

    // 0x14115da02: imul r10d, edi
    r10 = t245;

    // 0x14115da10: xor rax, r13
    rax = t246;

    // 0x14115da13: imul rax, r13
    rax = t247;

    // 0x14115da17: mov rcx, rax
    rcx = v7694;

    // 0x14115da1a: shr rcx, 0x3c
    rcx = t248;

    // 0x14115da1e: mov rdi, rax
    rdi = v7694;

    // 0x14115da21: shr rdi, 0x20
    rdi = t249;

    // 0x14115da25: shr rdi, cl
    rdi = t250;

    // 0x14115da28: xor eax, edi
    rax = t251;

    // 0x14115da2a: imul r13d, eax
    r13 = t252;

    // 0x14115da2e: xor r13d, r10d
    r13 = t253;

    // 0x14115da31: mov ecx, r13d
    rcx = t253;

    // 0x14115da34: xor r13d, 0xacf7065e
    r13 = t254;

    // 0x14115da3b: add r13d, 0xe080f7cd
    r13 = t255;

    // 0x14115da4a: xor ecx, 0x877c9609
    rcx = t256;

    // 0x14115da50: lea r10d, [rcx + r13]
    r10 = t256;

    // 0x14115da54: add r10d, 0xf320cdb
    r10 = t257;

    // 0x14115da65: imul rcx, r10
    rcx = t258;

    // 0x14115da69: add rcx, rsi
    rcx = t259;

    // 0x14115da6c: mov r13, qword ptr [rbp - 0x20]
    r13 = v5483;

    // 0x14115da74: sub rsi, rcx
    rsi = v7668;

    // 0x14115da77: add r10, rsi
    r10 = t260;

    // 0x14115da84: mov rax, qword ptr [rbp - 0x80]
    rax = v2974;

    // 0x14115da8c: add rdi, rsi
    rdi = v7806;

    // 0x14115da8f: add rsi, rax
    rsi = v7806;

    // 0x14115da92: add rcx, r8
    rcx = v7620;

    // 0x14115da95: mov r11, qword ptr [rbp - 0x58]
    r11 = v4388;

    // 0x14115da99: imul r10, r11
    r10 = t261;

    // 0x14115da9d: sub rdi, r10
    rdi = t262;

    // 0x14115daa0: sub rsi, r10
    rsi = t263;

    // 0x14115daa3: add rcx, r10
    rcx = t264;

    // 0x14115daa6: imul rdi, r12
    rdi = t265;

    // 0x14115daaa: sub rsi, rdi
    rsi = t266;

    // 0x14115daad: add rcx, rdi
    rcx = t267;

    // 0x14115dab0: imul rsi, r15
    rsi = v7888;

    // 0x14115dab4: add rcx, rsi
    rcx = t268;

    // 0x14115dac8: mov r8, qword ptr [rbp - 0x28]
    r8 = v2857;

    // 0x14115dacf: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2987;

    // 0x14115dad6: sub rax, rdi
    rax = t269;

    // 0x14115dae3: add rcx, rax
    rcx = t270;

    // 0x14115dae6: mov rsi, r13
    rsi = v7800;

    // 0x14115dae9: mov rax, r13
    rax = v7800;

    // 0x14115daec: or rax, r11
    rax = v7854;

    // 0x14115daef: imul rax, rcx
    rax = t271;

    // 0x14115daf3: sub rbx, rdi
    rbx = t272;

    // 0x14115daf6: sub rbx, rax
    rbx = t273;

    // 0x14115daf9: imul rbx, qword ptr [rbp - 0x18]
    rbx = v7981;

    // 0x14115dafe: add rbx, rax
    rbx = t274;

    // 0x14115db01: add rdi, rbx
    rdi = t275;

    // 0x14115db04: mov rax, qword ptr [rbp - 0x10]
    rax = v7047;

    // 0x14115db08: or rax, r15
    rax = t276;

    // 0x14115db0b: neg rbx
    rbx = t277;

    // 0x14115db0e: imul rbx, rax
    rbx = t278;

    // 0x14115db12: add rbx, rdi
    rbx = t279;

    // 0x14115db1f: mov r14, qword ptr [rbp - 0x70]
    r14 = v2844;

    // 0x14115db27: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3000;

    // 0x14115db2e: sub rax, r13
    rax = t280;

    // 0x14115db3b: add rdi, rax
    rdi = t281;

    // 0x14115db5c: mov r9, rcx
    r9 = v8081;

    // 0x14115db5f: sub r9, r13
    r9 = t282;

    // 0x14115db62: add r9, rsi
    r9 = t283;

    // 0x14115db65: sub r9, rdi
    r9 = v8099;

    // 0x14115db68: imul r9, r11
    r9 = t284;

    // 0x14115db6c: mov r10, r11
    r10 = v7854;

    // 0x14115db6f: add r9, rdi
    r9 = v8115;

    // 0x14115db7c: imul rax, r13
    rax = t285;

    // 0x14115db80: sub rax, r9
    rax = t286;

    // 0x14115db83: imul rax, r12
    rax = t287;

    // 0x14115db87: lea rdi, [r9 + r13]
    rdi = t288;

    // 0x14115db8b: add rdi, rax
    rdi = t289;

    // 0x14115db8e: add rax, r9
    rax = t290;

    // 0x14115db91: neg rax
    rax = t291;

    // 0x14115db94: imul rax, r15
    rax = v8165;

    // 0x14115db98: add rax, rdi
    rax = t292;

    // 0x14115db9b: mov r9, qword ptr [rbp - 0x158]
    r9 = v3026;

    // 0x14115dba2: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3969;

    // 0x14115dba9: sub r11, r9
    r11 = v8187;

    // 0x14115dbac: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3013;

    // 0x14115dbb3: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3988;

    // 0x14115dbba: sbb r15, rdi
    r15 = v8199;

    // 0x14115dbbd: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14115dbcc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3382;

    // 0x14115dbd3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6551;

    // 0x14115dbe4: add r11, r9
    r11 = v8185;

    // 0x14115dc10: mov r9, qword ptr [rbp - 0x168]
    r9 = v3039;

    // 0x14115dc17: sub rax, r9
    rax = t293;

    // 0x14115dc24: add rdi, rax
    rdi = t294;

    // 0x14115dc27: mov r13, qword ptr [rbp - 0x20]
    r13 = v5483;

    // 0x14115dc2f: lea rax, [r9 + rdi]
    rax = v8303;

    // 0x14115dc33: sub rcx, rax
    rcx = t295;

    // 0x14115dc36: add rcx, rsi
    rcx = t296;

    // 0x14115dc43: imul rdx, r9
    rdx = t297;

    // 0x14115dc47: imul rcx, r10
    rcx = t298;

    // 0x14115dc4b: mov r15, r10
    r15 = v8119;

    // 0x14115dc4e: add rax, rcx
    rax = t299;

    // 0x14115dc51: add rcx, rdi
    rcx = v8353;

    // 0x14115dc54: sub rdx, rcx
    rdx = t300;

    // 0x14115dc57: mov r11, qword ptr [rbp - 0x48]
    r11 = v7158;

    // 0x14115dc63: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3453;

    // 0x14115dc67: sub rdi, rax
    rdi = t301;

    // 0x14115dc6a: mov rsi, rdi
    rsi = v8402;

    // 0x14115dc6d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5748;

    // 0x14115dc71: imul rsi, r9
    rsi = v8410;

    // 0x14115dc75: sub rdx, rsi
    rdx = t302;

    // 0x14115dc78: mov r10, qword ptr [rbp - 0x40]
    r10 = v5918;

    // 0x14115dc7c: imul rdx, r10
    rdx = t303;

    // 0x14115dc9c: mov r8, r11
    r8 = v8449;

    // 0x14115dc9f: sub r8, rax
    r8 = t304;

    // 0x14115dca2: sub r8, rsi
    r8 = t305;

    // 0x14115dca5: sub rcx, rax
    rcx = t306;

    // 0x14115dca8: sub rcx, rsi
    rcx = t307;

    // 0x14115dcab: add rsi, rdx
    rsi = t308;

    // 0x14115dcae: sub r8, rdx
    r8 = t309;

    // 0x14115dcb1: sub rcx, rdx
    rcx = t310;

    // 0x14115dcb4: mov rdx, rdi
    rdx = v8402;

    // 0x14115dcb7: sub rdx, rsi
    rdx = t311;

    // 0x14115dcba: add rax, rsi
    rax = t312;

    // 0x14115dcbd: mov rsi, qword ptr [rbp - 8]
    rsi = v6037;

    // 0x14115dcc1: imul rdx, rsi
    rdx = v8522;

    // 0x14115dcc5: sub r8, rdx
    r8 = t313;

    // 0x14115dcc8: sub rcx, rdx
    rcx = t314;

    // 0x14115dccb: add rax, rdx
    rax = t315;

    // 0x14115dcce: mov r11, qword ptr [rbp - 0x30]
    r11 = v6389;

    // 0x14115dcd2: imul r8, r11
    r8 = v8544;

    // 0x14115dcd6: sub rcx, r8
    rcx = t316;

    // 0x14115dcd9: add rax, r8
    rax = t317;

    // 0x14115dce0: add rax, rcx
    rax = v8582;

    // 0x14115dd00: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5949;

    // 0x14115dd07: sub rdx, rcx
    rdx = v8627;

    // 0x14115dd14: add rax, rdx
    rax = t318;

    // 0x14115dd17: imul rax, r10
    rax = t319;

    // 0x14115dd1b: add rax, rcx
    rax = v8647;

    // 0x14115dd1e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6066;

    // 0x14115dd25: sub rdx, rax
    rdx = t320;

    // 0x14115dd32: add rcx, rdx
    rcx = t321;

    // 0x14115dd35: imul rcx, rsi
    rcx = v8671;

    // 0x14115dd39: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6580;

    // 0x14115dd40: sub rdx, rax
    rdx = t322;

    // 0x14115dd43: sub rdx, rcx
    rdx = t323;

    // 0x14115dd46: mov rsi, rdx
    rsi = v8693;

    // 0x14115dd53: add rdx, rsi
    rdx = t324;

    // 0x14115dd56: add rax, qword ptr [rbp - 0xd0]
    rax = t325;

    // 0x14115dd5d: add rax, rcx
    rax = t326;

    // 0x14115dd6a: add rcx, rax
    rcx = t327;

    // 0x14115dd71: add rcx, rdx
    rcx = v8731;

    // 0x14115dd86: imul rax, r15
    rax = t328;

    // 0x14115dd94: imul rdx, r15
    rdx = t329;

    // 0x14115dda2: add rcx, rdx
    rcx = t330;

    // 0x14115dda5: imul rcx, r9
    rcx = v8776;

    // 0x14115dda9: sub rdx, rcx
    rdx = t331;

    // 0x14115ddb6: add rsi, rdx
    rsi = t332;

    // 0x14115ddb9: imul rsi, qword ptr [rbp - 0x10]
    rsi = t333;

    // 0x14115ddbe: sub rdx, rsi
    rdx = t334;

    // 0x14115ddcb: add rdi, rdx
    rdi = t335;

    // 0x14115ddce: imul rdi, r11
    rdi = v8820;

    // 0x14115ddd2: sub rdx, rdi
    rdx = t336;

    // 0x14115dddf: add r8, rdx
    r8 = t337;

    // 0x14115dde6: add rax, qword ptr [rbp - 0xd8]
    rax = t338;

    // 0x14115dded: add rax, rcx
    rax = t339;

    // 0x14115ddf0: add rax, rsi
    rax = t340;

    // 0x14115ddf3: add rax, rdi
    rax = t341;

    // 0x14115ddf6: add rax, r8
    rax = v8878;

    // 0x14115de03: add rcx, rax
    rcx = t342;

    // 0x14115de06: add rcx, qword ptr [rbp - 0x38]
    rcx = t343;

    // 0x14115de11: pop rbp
    rbp = v2057;

    // 0x1404257b5: mov rsp, r12
    rsp = v8209;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7363;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7487;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7597;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7908;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8030;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8177;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8594;

    // 0x14038d2f8: pop rax
    rax = v8970;

    // 0x14038d313: pop rax
    rax = v9238;

    // 0x14038d3d5: pop rbx
    rbx = v8988;

    // 0x14038d3d6: pop rax
    rax = v9285;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v9347;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9663;

    // 0x14038efcd: mov rsp, r12
    rsp = v9630;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t344;
    zmm0 = t345;
    zmm0 = t346;
    zmm0 = t347;
    zmm0 = t348;
    zmm0 = t349;
    zmm0 = t350;
    zmm0 = t351;
    zmm0 = t352;
    zmm0 = t353;

    // 0x14038f004: mov r12, rsp
    r12 = v9703;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8958;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v8990;

    // 0x140063524: mov rdi, qword ptr [r12 + 0x168]
    rdi = v8994;

    // 0x14006352c: shl rdi, 0x2a
    rdi = t354;

    // 0x140063530: or rdi, qword ptr [r12]
    rdi = t355;

    // 0x140063577: xor r9, rdi
    r9 = t356;

    // 0x140394d5d: mov rsp, r12
    rsp = v10678;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10813;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8950;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10767;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10769;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10853;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8972;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8974;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8980;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9360;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10743;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10767;

    // 0x14038d2f8: pop rax
    rax = v10949;

    // 0x14038d313: pop rax
    rax = v11217;

    // 0x14038d3d5: pop rbx
    rbx = v10967;

    // 0x14038d3d6: pop rax
    rax = v11264;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v11326;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11642;

    // 0x14038efcd: mov rsp, r12
    rsp = v11609;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t357;
    zmm0 = t358;
    zmm0 = t359;
    zmm0 = t360;
    zmm0 = t361;

    // 0x14038f004: mov r12, rsp
    r12 = v11682;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v10923;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v10929;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10951;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v10953;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v10959;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v11339;

    // 0x1417c3243: xor rdi, rdx
    rdi = t362;

    // 0x1417c3275: pop rbp
    rbp = v10959;

    // 0x14044baf9: mov rsp, r12
    rsp = v12652;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12853;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10923;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10929;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12685;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12814;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10951;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10953;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12683;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11339;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12997;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12941;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12941;

    // 0x1401b0898: imul rdx, rax
    rdx = t363;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13071;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t364;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13071;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t365;

    // 0x1401b08aa: shr rbx, cl
    rbx = t366;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t367;

    // 0x1401b08b0: imul rbx, rax
    rbx = t368;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t369;

    // 0x1401b08c1: imul rax, rbx
    rax = t370;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t371;

    // 0x1401b08d2: xor rcx, rax
    rcx = t372;

    // 0x1401b08df: imul rax, rbx
    rax = t373;

    // 0x1401b08ed: xor r8, rax
    r8 = t374;

    // 0x1401b08fa: imul rax, rbx
    rax = t375;

    // 0x1401b0905: sub r9, rax
    r9 = t376;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fee88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t384;
    *(uint8_t*)0x7fff001fee76 = t385;
    *(uint8_t*)0x7fff001fee75 = t386;
    *(uint8_t*)0x7fff001fee74 = t387;
    *(uint8_t*)0x7fff001fee73 = t388;
    *(uint8_t*)0x7fff001fee72 = t389;
    *(uint8_t*)0x7fff001fee71 = t390;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t391;
    *(uint8_t*)0x7fff001fee96 = t392;
    *(uint8_t*)0x7fff001fee95 = t393;
    *(uint8_t*)0x7fff001fee94 = t394;
    *(uint8_t*)0x7fff001fee93 = t395;
    *(uint8_t*)0x7fff001fee92 = t396;
    *(uint8_t*)0x7fff001fee91 = t397;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t398;
    *(uint8_t*)0x7fff001feece = t399;
    *(uint8_t*)0x7fff001feecd = t400;
    *(uint8_t*)0x7fff001feecc = t401;
    *(uint8_t*)0x7fff001feecb = t402;
    *(uint8_t*)0x7fff001feeca = t403;
    *(uint8_t*)0x7fff001feec9 = t404;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t405;
    *(uint8_t*)0x7fff001fee26 = t406;
    *(uint8_t*)0x7fff001fee25 = t407;
    *(uint8_t*)0x7fff001fee24 = t408;
    *(uint8_t*)0x7fff001fee23 = t409;
    *(uint8_t*)0x7fff001fee22 = t410;
    *(uint8_t*)0x7fff001fee21 = t411;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t419;
    *(uint8_t*)0x7fff001fef3e = t420;
    *(uint8_t*)0x7fff001fef3d = t421;
    *(uint8_t*)0x7fff001fef3c = t422;
    *(uint8_t*)0x7fff001fef3b = t423;
    *(uint8_t*)0x7fff001fef3a = t424;
    *(uint8_t*)0x7fff001fef39 = t425;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t426;
    *(uint8_t*)0x7fff001fef46 = t427;
    *(uint8_t*)0x7fff001fef45 = t428;
    *(uint8_t*)0x7fff001fef44 = t429;
    *(uint8_t*)0x7fff001fef43 = t430;
    *(uint8_t*)0x7fff001fef42 = t431;
    *(uint8_t*)0x7fff001fef41 = t432;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t440;
    *(uint8_t*)0x7fff001fef96 = t441;
    *(uint8_t*)0x7fff001fef95 = t442;
    *(uint8_t*)0x7fff001fef94 = t443;
    *(uint8_t*)0x7fff001fef93 = t444;
    *(uint8_t*)0x7fff001fef92 = t445;
    *(uint8_t*)0x7fff001fef91 = t446;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t447;
    *(uint8_t*)0x7fff001fef9e = t448;
    *(uint8_t*)0x7fff001fef9d = t449;
    *(uint8_t*)0x7fff001fef9c = t450;
    *(uint8_t*)0x7fff001fef9b = t451;
    *(uint8_t*)0x7fff001fef9a = t452;
    *(uint8_t*)0x7fff001fef99 = t453;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t454;
    *(uint8_t*)0x7fff001fefb6 = t455;
    *(uint8_t*)0x7fff001fefb5 = t456;
    *(uint8_t*)0x7fff001fefb4 = t457;
    *(uint8_t*)0x7fff001fefb3 = t458;
    *(uint8_t*)0x7fff001fefb2 = t459;
    *(uint8_t*)0x7fff001fefb1 = t460;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c452f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429f08cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429f08dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14115ca7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t433;
    *(uint8_t*)0x7fff001fee36 = t434;
    *(uint8_t*)0x7fff001fee35 = t435;
    *(uint8_t*)0x7fff001fee34 = t436;
    *(uint8_t*)0x7fff001fee33 = t437;
    *(uint8_t*)0x7fff001fee32 = t438;
    *(uint8_t*)0x7fff001fee31 = t439;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14115ca8d: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14115ca99: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14115caa2: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t468;
    *(uint8_t*)0x7fff001fece6 = t469;
    *(uint8_t*)0x7fff001fece5 = t470;
    *(uint8_t*)0x7fff001fece4 = t471;
    *(uint8_t*)0x7fff001fece3 = t472;
    *(uint8_t*)0x7fff001fece2 = t473;
    *(uint8_t*)0x7fff001fece1 = t474;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x14115caae: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x14115caba: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x14115cac6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2857;

    // 0x14115cae4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x30bde5b5c49df176;

    // 0x14115cb10: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t475;
    *(uint8_t*)0x7fff001fed6e = t476;
    *(uint8_t*)0x7fff001fed6d = t477;
    *(uint8_t*)0x7fff001fed6c = t478;
    *(uint8_t*)0x7fff001fed6b = t479;
    *(uint8_t*)0x7fff001fed6a = t480;
    *(uint8_t*)0x7fff001fed69 = t481;
    *(uint64_t*)0x7fff001fed68 = v2928;

    // 0x14115cb29: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v2961;

    // 0x14115cb38: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2974;

    // 0x14115cb44: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t482;
    *(uint8_t*)0x7fff001fed96 = t483;
    *(uint8_t*)0x7fff001fed95 = t484;
    *(uint8_t*)0x7fff001fed94 = t485;
    *(uint8_t*)0x7fff001fed93 = t486;
    *(uint8_t*)0x7fff001fed92 = t487;
    *(uint8_t*)0x7fff001fed91 = t488;
    *(uint64_t*)0x7fff001fed90 = v2987;

    // 0x14115cb53: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t489;
    *(uint8_t*)0x7fff001fed86 = t490;
    *(uint8_t*)0x7fff001fed85 = t491;
    *(uint8_t*)0x7fff001fed84 = t492;
    *(uint8_t*)0x7fff001fed83 = t493;
    *(uint8_t*)0x7fff001fed82 = t494;
    *(uint8_t*)0x7fff001fed81 = t495;
    *(uint64_t*)0x7fff001fed80 = v3000;

    // 0x14115cb62: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3013;

    // 0x14115cb71: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3026;

    // 0x14115cb80: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t496;
    *(uint8_t*)0x7fff001fecce = t497;
    *(uint8_t*)0x7fff001feccd = t498;
    *(uint8_t*)0x7fff001feccc = t499;
    *(uint8_t*)0x7fff001feccb = t500;
    *(uint8_t*)0x7fff001fecca = t501;
    *(uint8_t*)0x7fff001fecc9 = t502;
    *(uint64_t*)0x7fff001fecc8 = v3039;

    // 0x14115cba3: mov r8d, edi
    *(bytes<0>*)<sym> = t503;

    // 0x14115cba6: and r8d, 0x1fffffc
    *(bytes<0>*)<sym> = t504;

    // 0x14115cbad: lea ecx, [r15 + rdi]
    *(bytes<0>*)<sym> = t503;

    // 0x14115cbb6: and ecx, eax
    *(bytes<0>*)<sym> = t505;

    // 0x14115cbbb: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3054;

    // 0x14115cbca: mov r11d, r10d
    *(bytes<0>*)<sym> = t506;

    // 0x14115cbcd: and r11d, eax
    *(bytes<0>*)<sym> = t507;

    // 0x14115cbd2: cmp r8d, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x14115cbd8: add r9d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x14115cbdb: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t510;

    // 0x14115cbe9: and r14d, eax
    *(bytes<0>*)<sym> = t511;

    // 0x14115cbf7: add r15d, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x14115cbfa: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14115cc04: cmp r11d, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x14115cc0e: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t514;

    // 0x14115cc19: and r14d, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x14115cc1c: or r14d, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x14115cc1f: add r14d, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x14115cc7a: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2896;

    // 0x14115cc8b: cmp r11, rbx
    *(bytes<0>*)<sym> = 0xe0a9b9c47a50384;

    // 0x14115ccb3: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3382;

    // 0x14115cccc: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t503;

    // 0x14115ccd0: and r9d, eax
    *(bytes<0>*)<sym> = t518;

    // 0x14115ccd9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3453;

    // 0x14115cce9: cmp ebx, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x14115ccf0: add r10d, esi
    *(bytes<0>*)<sym> = t520;

    // 0x14115ccf6: and eax, edi
    *(bytes<0>*)<sym> = t521;

    // 0x14115cd06: add edi, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x14115cd0b: cmp r14d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x14115cd13: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t523;

    // 0x14115cd1d: and eax, esi
    *(bytes<0>*)<sym> = t524;

    // 0x14115cd1f: or eax, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x14115cd21: add eax, edi
    *(bytes<0>*)<sym> = t526;

    // 0x14115cd58: mov dword ptr [rbp - 0x84], esi
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14115cd7a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x8e;
    *(uint8_t*)0x7fff001fecea = 0x3f;
    *(uint8_t*)0x7fff001fece9 = 0x5c;
    *(uint64_t*)0x7fff001fece8 = v3706;

    // 0x14115cda7: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t527;
    *(uint8_t*)0x7fff001fee2e = t528;
    *(uint8_t*)0x7fff001fee2d = t529;
    *(uint8_t*)0x7fff001fee2c = t530;
    *(uint8_t*)0x7fff001fee2b = t531;
    *(uint8_t*)0x7fff001fee2a = t532;
    *(uint8_t*)0x7fff001fee29 = t533;
    *(uint64_t*)0x7fff001fee28 = v3809;

    // 0x14115cdb5: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115cdbb: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x75c8a;

    // 0x14115cdf6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t534;
    *(uint8_t*)0x7fff001fedf6 = t535;
    *(uint8_t*)0x7fff001fedf5 = t536;
    *(uint8_t*)0x7fff001fedf4 = t537;
    *(uint8_t*)0x7fff001fedf3 = t538;
    *(uint8_t*)0x7fff001fedf2 = t539;
    *(uint8_t*)0x7fff001fedf1 = t540;
    *(uint64_t*)0x7fff001fedf0 = v3936;

    // 0x14115ce16: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3969;

    // 0x14115ce21: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3988;

    // 0x14115ce38: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4013;

    // 0x14115cee0: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t541;
    *(uint8_t*)0x7fff001fed9e = t542;
    *(uint8_t*)0x7fff001fed9d = t543;
    *(uint8_t*)0x7fff001fed9c = t544;
    *(uint8_t*)0x7fff001fed9b = t545;
    *(uint8_t*)0x7fff001fed9a = t546;
    *(uint8_t*)0x7fff001fed99 = t547;
    *(uint64_t*)0x7fff001fed98 = v4109;

    // 0x14115cf1b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t548;
    *(uint8_t*)0x7fff001fee1e = t549;
    *(uint8_t*)0x7fff001fee1d = t550;
    *(uint8_t*)0x7fff001fee1c = t551;
    *(uint8_t*)0x7fff001fee1b = t552;
    *(uint8_t*)0x7fff001fee1a = t553;
    *(uint8_t*)0x7fff001fee19 = t554;
    *(uint64_t*)0x7fff001fee18 = v4263;

    // 0x14115cf24: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t555;
    *(uint8_t*)0x7fff001fecfe = t556;
    *(uint8_t*)0x7fff001fecfd = t557;
    *(uint8_t*)0x7fff001fecfc = t558;
    *(uint8_t*)0x7fff001fecfb = t559;
    *(uint8_t*)0x7fff001fecfa = t560;
    *(uint8_t*)0x7fff001fecf9 = t561;
    *(uint64_t*)0x7fff001fecf8 = v4285;

    // 0x14115cf6a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t562;
    *(uint8_t*)0x7fff001fed06 = t563;
    *(uint8_t*)0x7fff001fed05 = t564;
    *(uint8_t*)0x7fff001fed04 = t565;
    *(uint8_t*)0x7fff001fed03 = t566;
    *(uint8_t*)0x7fff001fed02 = t567;
    *(uint8_t*)0x7fff001fed01 = t568;
    *(uint64_t*)0x7fff001fed00 = v4365;

    // 0x14115cf79: and eax, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x14115cf7b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t570;
    *(uint8_t*)0x7fff001fedde = t571;
    *(uint8_t*)0x7fff001feddd = t572;
    *(uint8_t*)0x7fff001feddc = t573;
    *(uint8_t*)0x7fff001feddb = t574;
    *(uint8_t*)0x7fff001fedda = t575;
    *(uint8_t*)0x7fff001fedd9 = t576;
    *(uint64_t*)0x7fff001fedd8 = v4388;

    // 0x14115cf95: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v4419;

    // 0x14115d087: mov dword ptr [rcx + r9], r8d
    *(uint32_t*)0x7fff001fed40 = 0x8e3f5c8a;

    // 0x14115d09f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115d0c0: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x14115d0d2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4771;

    // 0x14115d113: add qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t584;
    *(uint8_t*)0x7fff001fedee = t585;
    *(uint8_t*)0x7fff001feded = t586;
    *(uint8_t*)0x7fff001fedec = t587;
    *(uint8_t*)0x7fff001fedeb = t588;
    *(uint8_t*)0x7fff001fedea = t589;
    *(uint8_t*)0x7fff001fede9 = t590;
    *(uint64_t*)0x7fff001fede8 = t190;

    // 0x14115d197: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5006;

    // 0x14115d276: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t591;
    *(uint8_t*)0x7fff001fed3e = t592;
    *(uint8_t*)0x7fff001fed3d = t593;
    *(uint8_t*)0x7fff001fed3c = t594;
    *(uint8_t*)0x7fff001fed3b = t595;
    *(uint8_t*)0x7fff001fed3a = t596;
    *(uint8_t*)0x7fff001fed39 = t597;
    *(uint64_t*)0x7fff001fed38 = v5263;

    // 0x14115d280: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x76;
    *(uint8_t*)0x7fff001fecf6 = 0xfe;
    *(uint8_t*)0x7fff001fecf5 = 0xce;
    *(uint8_t*)0x7fff001fecf4 = 0x6e;
    *(uint8_t*)0x7fff001fecf3 = 0xd6;
    *(uint8_t*)0x7fff001fecf2 = 0x63;
    *(uint8_t*)0x7fff001fecf1 = 0x5;
    *(uint64_t*)0x7fff001fecf0 = v5278;

    // 0x14115d299: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5313;

    // 0x14115d2d4: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x14115d2f2: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5423;

    // 0x14115d329: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5483;

    // 0x14115d412: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5748;

    // 0x14115d46e: cmp r11, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x14115d497: movzx ecx, r8b
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x14115d49b: and esi, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x14115d4a0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t602;
    *(uint8_t*)0x7fff001fedf6 = t603;
    *(uint8_t*)0x7fff001fedf5 = t604;
    *(uint8_t*)0x7fff001fedf4 = t605;
    *(uint8_t*)0x7fff001fedf3 = t606;
    *(uint8_t*)0x7fff001fedf2 = t607;
    *(uint8_t*)0x7fff001fedf1 = t608;
    *(uint64_t*)0x7fff001fedf0 = v5918;

    // 0x14115d4ae: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t609;
    *(uint8_t*)0x7fff001fed0e = t610;
    *(uint8_t*)0x7fff001fed0d = t611;
    *(uint8_t*)0x7fff001fed0c = t612;
    *(uint8_t*)0x7fff001fed0b = t613;
    *(uint8_t*)0x7fff001fed0a = t614;
    *(uint8_t*)0x7fff001fed09 = t615;
    *(uint64_t*)0x7fff001fed08 = v5949;

    // 0x14115d4f8: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6037;

    // 0x14115d506: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6066;

    // 0x14115d535: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v5553;

    // 0x14115d615: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6389;

    // 0x14115d664: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfba8f8b3e3c07195;

    // 0x14115d698: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v6551;

    // 0x14115d6a9: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v6580;

    // 0x14115d6d7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t623;
    *(uint8_t*)0x7fff001fedfe = t624;
    *(uint8_t*)0x7fff001fedfd = t625;
    *(uint8_t*)0x7fff001fedfc = t626;
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint64_t*)0x7fff001fedf8 = v6654;

    // 0x14115d724: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t630;
    *(uint8_t*)0x7fff001fedd6 = t631;
    *(uint8_t*)0x7fff001fedd5 = t632;
    *(uint8_t*)0x7fff001fedd4 = t633;
    *(uint8_t*)0x7fff001fedd3 = t634;
    *(uint8_t*)0x7fff001fedd2 = t635;
    *(uint8_t*)0x7fff001fedd1 = t636;
    *(uint64_t*)0x7fff001fedd0 = v6724;

    // 0x14115d786: and eax, r12d
    *(bytes<0>*)<sym> = t637;

    // 0x14115d789: cmp rcx, r14
    *(bytes<0>*)<sym> = t638;

    // 0x14115d78c: adc ebx, r13d
    *(bytes<0>*)<sym> = t639;

    // 0x14115d792: cmp rcx, rsi
    *(bytes<0>*)<sym> = t640;

    // 0x14115d795: sbb ebx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x14115d7a9: mov qword ptr [r10 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x21;
    *(uint64_t*)0x7fff001ff008 = v6899;

    // 0x14115d822: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t642;
    *(uint8_t*)0x7fff001fee26 = t643;
    *(uint8_t*)0x7fff001fee25 = t644;
    *(uint8_t*)0x7fff001fee24 = t645;
    *(uint8_t*)0x7fff001fee23 = t646;
    *(uint8_t*)0x7fff001fee22 = t647;
    *(uint8_t*)0x7fff001fee21 = t648;
    *(uint64_t*)0x7fff001fee20 = v7047;

    // 0x14115d839: cmp r8, r9
    *(bytes<0>*)<sym> = 0x400;

    // 0x14115d849: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffffffe96ed64c95;

    // 0x14115d850: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115d85f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7158;

    // 0x14115d869: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7081;

    // 0x14115d86d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14115d91b: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t649;
    *(uint8_t*)0x7fff001fee46 = t650;
    *(uint8_t*)0x7fff001fee45 = t651;
    *(uint8_t*)0x7fff001fee44 = t652;
    *(uint8_t*)0x7fff001fee43 = t653;
    *(uint8_t*)0x7fff001fee42 = t654;
    *(uint8_t*)0x7fff001fee41 = t655;
    *(uint64_t*)0x7fff001fee40 = v7412;

    // 0x14115d91e: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t656;
    *(uint8_t*)0x7fff001fee4e = t657;
    *(uint8_t*)0x7fff001fee4d = t658;
    *(uint8_t*)0x7fff001fee4c = t659;
    *(uint8_t*)0x7fff001fee4b = t660;
    *(uint8_t*)0x7fff001fee4a = t661;
    *(uint8_t*)0x7fff001fee49 = t662;
    *(uint64_t*)0x7fff001fee48 = v7363;

    // 0x14115d936: movzx ecx, sil
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x14115d947: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t665;
    *(uint8_t*)0x7fff001fee76 = t666;
    *(uint8_t*)0x7fff001fee75 = t667;
    *(uint8_t*)0x7fff001fee74 = t668;
    *(uint8_t*)0x7fff001fee73 = t669;
    *(uint8_t*)0x7fff001fee72 = t670;
    *(uint8_t*)0x7fff001fee71 = t671;
    *(uint64_t*)0x7fff001fee70 = v7487;

    // 0x14115d9a9: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t672;
    *(uint8_t*)0x7fff001feece = t673;
    *(uint8_t*)0x7fff001feecd = t674;
    *(uint8_t*)0x7fff001feecc = t675;
    *(uint8_t*)0x7fff001feecb = t676;
    *(uint8_t*)0x7fff001feeca = t677;
    *(uint8_t*)0x7fff001feec9 = t678;
    *(uint64_t*)0x7fff001feec8 = v7597;

    // 0x14115d9ff: xor edi, r9d
    *(bytes<0>*)<sym> = t679;

    // 0x14115da02: imul r10d, edi
    *(bytes<0>*)<sym> = t680;

    // 0x14115da28: xor eax, edi
    *(bytes<0>*)<sym> = t681;

    // 0x14115da2a: imul r13d, eax
    *(bytes<0>*)<sym> = t682;

    // 0x14115da2e: xor r13d, r10d
    *(bytes<0>*)<sym> = t683;

    // 0x14115da34: xor r13d, 0xacf7065e
    *(bytes<0>*)<sym> = t684;

    // 0x14115da3b: add r13d, 0xe080f7cd
    *(bytes<0>*)<sym> = t685;

    // 0x14115da4a: xor ecx, 0x877c9609
    *(bytes<0>*)<sym> = t686;

    // 0x14115da54: add r10d, 0xf320cdb
    *(bytes<0>*)<sym> = t687;

    // 0x14115dab7: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t688;
    *(uint8_t*)0x7fff001fef36 = t689;
    *(uint8_t*)0x7fff001fef35 = t690;
    *(uint8_t*)0x7fff001fef34 = t691;
    *(uint8_t*)0x7fff001fef33 = t692;
    *(uint8_t*)0x7fff001fef32 = t693;
    *(uint8_t*)0x7fff001fef31 = t694;
    *(uint64_t*)0x7fff001fef30 = v7908;

    // 0x14115dbc4: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t695;
    *(uint8_t*)0x7fff001fef46 = t696;
    *(uint8_t*)0x7fff001fef45 = t697;
    *(uint8_t*)0x7fff001fef44 = t698;
    *(uint8_t*)0x7fff001fef43 = t699;
    *(uint8_t*)0x7fff001fef42 = t700;
    *(uint8_t*)0x7fff001fef41 = t701;
    *(uint64_t*)0x7fff001fef40 = v8030;

    // 0x14115dbea: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t702;
    *(uint8_t*)0x7fff001fef9e = t703;
    *(uint8_t*)0x7fff001fef9d = t704;
    *(uint8_t*)0x7fff001fef9c = t705;
    *(uint8_t*)0x7fff001fef9b = t706;
    *(uint8_t*)0x7fff001fef9a = t707;
    *(uint8_t*)0x7fff001fef99 = t708;
    *(uint64_t*)0x7fff001fef98 = v8177;

    // 0x14115dbf2: mov qword ptr [r12 + 0x168], r15
    *(uint64_t*)0x7fff001fefa8 = v8256;

    // 0x14115dbfa: mov qword ptr [r12 + 0x160], r11
    *(uint64_t*)0x7fff001fefa0 = v8248;

    // 0x14115dce3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t709;
    *(uint8_t*)0x7fff001fefb6 = t710;
    *(uint8_t*)0x7fff001fefb5 = t711;
    *(uint8_t*)0x7fff001fefb4 = t712;
    *(uint8_t*)0x7fff001fefb3 = t713;
    *(uint8_t*)0x7fff001fefb2 = t714;
    *(uint8_t*)0x7fff001fefb1 = t715;
    *(uint64_t*)0x7fff001fefb0 = v8594;

    // 0x14115dd74: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t716;
    *(uint8_t*)0x7fff001fefde = t717;
    *(uint8_t*)0x7fff001fefdd = t718;
    *(uint8_t*)0x7fff001fefdc = t719;
    *(uint8_t*)0x7fff001fefdb = t720;
    *(uint8_t*)0x7fff001fefda = t721;
    *(uint8_t*)0x7fff001fefd9 = t722;
    *(uint64_t*)0x7fff001fefd8 = v8743;

    // 0x1404257c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x1404257c9;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t723;
    *(uint8_t*)0x7fff001fee3e = t724;
    *(uint8_t*)0x7fff001fee3d = t725;
    *(uint8_t*)0x7fff001fee3c = t726;
    *(uint8_t*)0x7fff001fee3b = t727;
    *(uint8_t*)0x7fff001fee3a = t728;
    *(uint8_t*)0x7fff001fee39 = t729;
    *(uint64_t*)0x7fff001fee38 = v8938;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t730;
    *(uint8_t*)0x7fff001fee66 = t731;
    *(uint8_t*)0x7fff001fee65 = t732;
    *(uint8_t*)0x7fff001fee64 = t733;
    *(uint8_t*)0x7fff001fee63 = t734;
    *(uint8_t*)0x7fff001fee62 = t735;
    *(uint8_t*)0x7fff001fee61 = t736;
    *(uint64_t*)0x7fff001fee60 = v8944;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8948;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t737;
    *(uint8_t*)0x7fff001fee86 = t738;
    *(uint8_t*)0x7fff001fee85 = t739;
    *(uint8_t*)0x7fff001fee84 = t740;
    *(uint8_t*)0x7fff001fee83 = t741;
    *(uint8_t*)0x7fff001fee82 = t742;
    *(uint8_t*)0x7fff001fee81 = t743;
    *(uint64_t*)0x7fff001fee80 = v8950;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t744;
    *(uint8_t*)0x7fff001feebe = t745;
    *(uint8_t*)0x7fff001feebd = t746;
    *(uint8_t*)0x7fff001feebc = t747;
    *(uint8_t*)0x7fff001feebb = t748;
    *(uint8_t*)0x7fff001feeba = t749;
    *(uint8_t*)0x7fff001feeb9 = t750;
    *(uint64_t*)0x7fff001feeb8 = v8958;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t751;
    *(uint8_t*)0x7fff001fee2e = t752;
    *(uint8_t*)0x7fff001fee2d = t753;
    *(uint8_t*)0x7fff001fee2c = t754;
    *(uint8_t*)0x7fff001fee2b = t755;
    *(uint8_t*)0x7fff001fee2a = t756;
    *(uint8_t*)0x7fff001fee29 = t757;
    *(uint64_t*)0x7fff001fee28 = v8970;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9224;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t758;
    *(uint8_t*)0x7fff001fee2e = t759;
    *(uint8_t*)0x7fff001fee2d = t760;
    *(uint8_t*)0x7fff001fee2c = t761;
    *(uint8_t*)0x7fff001fee2b = t762;
    *(uint8_t*)0x7fff001fee2a = t763;
    *(uint8_t*)0x7fff001fee29 = t764;
    *(uint64_t*)0x7fff001fee28 = v9238;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9272;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t765;
    *(uint8_t*)0x7fff001fee26 = t766;
    *(uint8_t*)0x7fff001fee25 = t767;
    *(uint8_t*)0x7fff001fee24 = t768;
    *(uint8_t*)0x7fff001fee23 = t769;
    *(uint8_t*)0x7fff001fee22 = t770;
    *(uint8_t*)0x7fff001fee21 = t771;
    *(uint64_t*)0x7fff001fee20 = v9285;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t772;
    *(uint8_t*)0x7fff001fee1e = t773;
    *(uint8_t*)0x7fff001fee1d = t774;
    *(uint8_t*)0x7fff001fee1c = t775;
    *(uint8_t*)0x7fff001fee1b = t776;
    *(uint8_t*)0x7fff001fee1a = t777;
    *(uint8_t*)0x7fff001fee19 = t778;
    *(uint64_t*)0x7fff001fee18 = v8988;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9347;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t779;
    *(uint8_t*)0x7fff001fef1e = t780;
    *(uint8_t*)0x7fff001fef1d = t781;
    *(uint8_t*)0x7fff001fef1c = t782;
    *(uint8_t*)0x7fff001fef1b = t783;
    *(uint8_t*)0x7fff001fef1a = t784;
    *(uint8_t*)0x7fff001fef19 = t785;
    *(uint64_t*)0x7fff001fef18 = v8968;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t786;
    *(uint8_t*)0x7fff001fef26 = t787;
    *(uint8_t*)0x7fff001fef25 = t788;
    *(uint8_t*)0x7fff001fef24 = t789;
    *(uint8_t*)0x7fff001fef23 = t790;
    *(uint8_t*)0x7fff001fef22 = t791;
    *(uint8_t*)0x7fff001fef21 = t792;
    *(uint64_t*)0x7fff001fef20 = v9363;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t793;
    *(uint8_t*)0x7fff001fef2e = t794;
    *(uint8_t*)0x7fff001fef2d = t795;
    *(uint8_t*)0x7fff001fef2c = t796;
    *(uint8_t*)0x7fff001fef2b = t797;
    *(uint8_t*)0x7fff001fef2a = t798;
    *(uint8_t*)0x7fff001fef29 = t799;
    *(uint64_t*)0x7fff001fef28 = v8972;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t800;
    *(uint8_t*)0x7fff001fef36 = t801;
    *(uint8_t*)0x7fff001fef35 = t802;
    *(uint8_t*)0x7fff001fef34 = t803;
    *(uint8_t*)0x7fff001fef33 = t804;
    *(uint8_t*)0x7fff001fef32 = t805;
    *(uint8_t*)0x7fff001fef31 = t806;
    *(uint64_t*)0x7fff001fef30 = v8974;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8976;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t807;
    *(uint8_t*)0x7fff001fef56 = t808;
    *(uint8_t*)0x7fff001fef55 = t809;
    *(uint8_t*)0x7fff001fef54 = t810;
    *(uint8_t*)0x7fff001fef53 = t811;
    *(uint8_t*)0x7fff001fef52 = t812;
    *(uint8_t*)0x7fff001fef51 = t813;
    *(uint64_t*)0x7fff001fef50 = v8980;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8982;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t814;
    *(uint8_t*)0x7fff001fef86 = t815;
    *(uint8_t*)0x7fff001fef85 = t816;
    *(uint8_t*)0x7fff001fef84 = t817;
    *(uint8_t*)0x7fff001fef83 = t818;
    *(uint8_t*)0x7fff001fef82 = t819;
    *(uint8_t*)0x7fff001fef81 = t820;
    *(uint64_t*)0x7fff001fef80 = v9360;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t821;
    *(uint8_t*)0x7fff001fef8e = t822;
    *(uint8_t*)0x7fff001fef8d = t823;
    *(uint8_t*)0x7fff001fef8c = t824;
    *(uint8_t*)0x7fff001fef8b = t825;
    *(uint8_t*)0x7fff001fef8a = t826;
    *(uint8_t*)0x7fff001fef89 = t827;
    *(uint64_t*)0x7fff001fef88 = v8990;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t828;
    *(uint8_t*)0x7fff001fefa6 = t829;
    *(uint8_t*)0x7fff001fefa5 = t830;
    *(uint8_t*)0x7fff001fefa4 = t831;
    *(uint8_t*)0x7fff001fefa3 = t832;
    *(uint8_t*)0x7fff001fefa2 = t833;
    *(uint8_t*)0x7fff001fefa1 = t834;
    *(uint64_t*)0x7fff001fefa0 = v8994;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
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
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x39;
    *(uint8_t*)0x7fff001fefd1 = 0x89;
    *(uint64_t*)0x7fff001fefd0 = v9663;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9685;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t835;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9051;
    *(uint8_t*)0x7fff001fedde = v9052;
    *(uint8_t*)0x7fff001feddd = v9053;
    *(uint8_t*)0x7fff001feddc = v9054;
    *(uint8_t*)0x7fff001feddb = v9055;
    *(uint8_t*)0x7fff001fedda = v9056;
    *(uint8_t*)0x7fff001fedd9 = v9057;
    *(uint8_t*)0x7fff001fedd7 = v9032;
    *(uint8_t*)0x7fff001fedd6 = v9033;
    *(uint8_t*)0x7fff001fedd5 = v9034;
    *(uint8_t*)0x7fff001fedd4 = v9035;
    *(uint8_t*)0x7fff001fedd3 = v9036;
    *(uint8_t*)0x7fff001fedd2 = v9037;
    *(uint8_t*)0x7fff001fedd1 = v9038;
    *(uint128_t*)0x7fff001fedd0 = v9718;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t836;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9081;
    *(uint8_t*)0x7fff001fedfe = v9082;
    *(uint8_t*)0x7fff001fedfd = v9083;
    *(uint8_t*)0x7fff001fedfc = v9084;
    *(uint8_t*)0x7fff001fedfb = v9085;
    *(uint8_t*)0x7fff001fedfa = v9086;
    *(uint8_t*)0x7fff001fedf9 = v9087;
    *(uint8_t*)0x7fff001fedf7 = v9062;
    *(uint8_t*)0x7fff001fedf6 = v9063;
    *(uint8_t*)0x7fff001fedf5 = v9064;
    *(uint8_t*)0x7fff001fedf4 = v9065;
    *(uint8_t*)0x7fff001fedf3 = v9066;
    *(uint8_t*)0x7fff001fedf2 = v9067;
    *(uint8_t*)0x7fff001fedf1 = v9068;
    *(uint128_t*)0x7fff001fedf0 = v9795;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t837;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9122;
    *(uint8_t*)0x7fff001fee1e = v9123;
    *(uint8_t*)0x7fff001fee1d = v9124;
    *(uint8_t*)0x7fff001fee1c = v9125;
    *(uint8_t*)0x7fff001fee1b = v9126;
    *(uint8_t*)0x7fff001fee1a = v9127;
    *(uint8_t*)0x7fff001fee19 = v9128;
    *(uint8_t*)0x7fff001fee17 = v9111;
    *(uint8_t*)0x7fff001fee16 = v9112;
    *(uint8_t*)0x7fff001fee15 = v9113;
    *(uint8_t*)0x7fff001fee14 = v9114;
    *(uint8_t*)0x7fff001fee13 = v9115;
    *(uint8_t*)0x7fff001fee12 = v9116;
    *(uint8_t*)0x7fff001fee11 = v9117;
    *(uint128_t*)0x7fff001fee10 = v9872;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t838;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9228;
    *(uint8_t*)0x7fff001fee5e = v9229;
    *(uint8_t*)0x7fff001fee5d = v9230;
    *(uint8_t*)0x7fff001fee5c = v9231;
    *(uint8_t*)0x7fff001fee5b = v9232;
    *(uint8_t*)0x7fff001fee5a = v9233;
    *(uint8_t*)0x7fff001fee59 = v9234;
    *(uint8_t*)0x7fff001fee57 = v9190;
    *(uint8_t*)0x7fff001fee56 = v9191;
    *(uint8_t*)0x7fff001fee55 = v9192;
    *(uint8_t*)0x7fff001fee54 = v9193;
    *(uint8_t*)0x7fff001fee53 = v9194;
    *(uint8_t*)0x7fff001fee52 = v9195;
    *(uint8_t*)0x7fff001fee51 = v9196;
    *(uint128_t*)0x7fff001fee50 = v10025;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t839;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9418;
    *(uint8_t*)0x7fff001feebe = v9419;
    *(uint8_t*)0x7fff001feebd = v9420;
    *(uint8_t*)0x7fff001feebc = v9421;
    *(uint8_t*)0x7fff001feebb = v9422;
    *(uint8_t*)0x7fff001feeba = v9423;
    *(uint8_t*)0x7fff001feeb9 = v9424;
    *(uint8_t*)0x7fff001feeb7 = v9407;
    *(uint8_t*)0x7fff001feeb6 = v9408;
    *(uint8_t*)0x7fff001feeb5 = v9409;
    *(uint8_t*)0x7fff001feeb4 = v9410;
    *(uint8_t*)0x7fff001feeb3 = v9411;
    *(uint8_t*)0x7fff001feeb2 = v9412;
    *(uint8_t*)0x7fff001feeb1 = v9413;
    *(uint128_t*)0x7fff001feeb0 = v10254;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t840;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9440;
    *(uint8_t*)0x7fff001feece = v9441;
    *(uint8_t*)0x7fff001feecd = v9442;
    *(uint8_t*)0x7fff001feecc = v9443;
    *(uint8_t*)0x7fff001feecb = v9444;
    *(uint8_t*)0x7fff001feeca = v9445;
    *(uint8_t*)0x7fff001feec9 = v9446;
    *(uint8_t*)0x7fff001feec7 = v9429;
    *(uint8_t*)0x7fff001feec6 = v9430;
    *(uint8_t*)0x7fff001feec5 = v9431;
    *(uint8_t*)0x7fff001feec4 = v9432;
    *(uint8_t*)0x7fff001feec3 = v9433;
    *(uint8_t*)0x7fff001feec2 = v9434;
    *(uint8_t*)0x7fff001feec1 = v9435;
    *(uint128_t*)0x7fff001feec0 = v10293;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t841;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9481;
    *(uint8_t*)0x7fff001feeee = v9482;
    *(uint8_t*)0x7fff001feeed = v9483;
    *(uint8_t*)0x7fff001feeec = v9484;
    *(uint8_t*)0x7fff001feeeb = v9485;
    *(uint8_t*)0x7fff001feeea = v9486;
    *(uint8_t*)0x7fff001feee9 = v9487;
    *(uint8_t*)0x7fff001feee7 = v9462;
    *(uint8_t*)0x7fff001feee6 = v9463;
    *(uint8_t*)0x7fff001feee5 = v9464;
    *(uint8_t*)0x7fff001feee4 = v9465;
    *(uint8_t*)0x7fff001feee3 = v9466;
    *(uint8_t*)0x7fff001feee2 = v9467;
    *(uint8_t*)0x7fff001feee1 = v9468;
    *(uint128_t*)0x7fff001feee0 = v10370;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t842;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9541;
    *(uint8_t*)0x7fff001fef1e = v9542;
    *(uint8_t*)0x7fff001fef1d = v9543;
    *(uint8_t*)0x7fff001fef1c = v9544;
    *(uint8_t*)0x7fff001fef1b = v9545;
    *(uint8_t*)0x7fff001fef1a = v9546;
    *(uint8_t*)0x7fff001fef19 = v9547;
    *(uint8_t*)0x7fff001fef17 = v9522;
    *(uint8_t*)0x7fff001fef16 = v9523;
    *(uint8_t*)0x7fff001fef15 = v9524;
    *(uint8_t*)0x7fff001fef14 = v9525;
    *(uint8_t*)0x7fff001fef13 = v9526;
    *(uint8_t*)0x7fff001fef12 = v9527;
    *(uint8_t*)0x7fff001fef11 = v9528;
    *(uint128_t*)0x7fff001fef10 = v10485;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t843;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v9571;
    *(uint8_t*)0x7fff001fef2e = v9572;
    *(uint8_t*)0x7fff001fef2d = v9573;
    *(uint8_t*)0x7fff001fef2c = v9574;
    *(uint8_t*)0x7fff001fef2b = v9575;
    *(uint8_t*)0x7fff001fef2a = v9576;
    *(uint8_t*)0x7fff001fef29 = v9577;
    *(uint8_t*)0x7fff001fef27 = v9552;
    *(uint8_t*)0x7fff001fef26 = v9553;
    *(uint8_t*)0x7fff001fef25 = v9554;
    *(uint8_t*)0x7fff001fef24 = v9555;
    *(uint8_t*)0x7fff001fef23 = v9556;
    *(uint8_t*)0x7fff001fef22 = v9557;
    *(uint8_t*)0x7fff001fef21 = v9558;
    *(uint128_t*)0x7fff001fef20 = v10524;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t844;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v9582;
    *(uint8_t*)0x7fff001fef3e = v9583;
    *(uint8_t*)0x7fff001fef3d = v9584;
    *(uint8_t*)0x7fff001fef3c = v9585;
    *(uint8_t*)0x7fff001fef3b = v9586;
    *(uint8_t*)0x7fff001fef3a = v9587;
    *(uint8_t*)0x7fff001fef39 = v9588;
    *(uint8_t*)0x7fff001fef37 = v9563;
    *(uint8_t*)0x7fff001fef36 = v9564;
    *(uint8_t*)0x7fff001fef35 = v9565;
    *(uint8_t*)0x7fff001fef34 = v9566;
    *(uint8_t*)0x7fff001fef33 = v9567;
    *(uint8_t*)0x7fff001fef32 = v9568;
    *(uint8_t*)0x7fff001fef31 = v9569;
    *(uint128_t*)0x7fff001fef30 = v10563;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t845;
    *(uint8_t*)0x7fff001feff6 = t846;
    *(uint8_t*)0x7fff001feff5 = t847;
    *(uint8_t*)0x7fff001feff4 = t848;
    *(uint8_t*)0x7fff001feff3 = t849;
    *(uint8_t*)0x7fff001feff2 = t850;
    *(uint8_t*)0x7fff001feff1 = t851;
    *(uint64_t*)0x7fff001feff0 = v10697;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t852;
    *(uint8_t*)0x7fff001fefee = t853;
    *(uint8_t*)0x7fff001fefed = t854;
    *(uint8_t*)0x7fff001fefec = t855;
    *(uint8_t*)0x7fff001fefeb = t856;
    *(uint8_t*)0x7fff001fefea = t857;
    *(uint8_t*)0x7fff001fefe9 = t858;
    *(uint64_t*)0x7fff001fefe8 = v10703;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0xe;
    *(uint8_t*)0x7fff001fefe2 = 0xac;
    *(uint8_t*)0x7fff001fefe1 = 0xd8;
    *(uint64_t*)0x7fff001fefe0 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v10743;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10769;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0xd;
    *(uint8_t*)0x7fff001fef99 = 0x1f;
    *(uint64_t*)0x7fff001fef98 = v10787;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fedd0 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fedff = t859;
    *(uint8_t*)0x7fff001fedfe = t860;
    *(uint8_t*)0x7fff001fedfd = t861;
    *(uint8_t*)0x7fff001fedfc = t862;
    *(uint8_t*)0x7fff001fedfb = t863;
    *(uint8_t*)0x7fff001fedfa = t864;
    *(uint8_t*)0x7fff001fedf9 = t865;
    *(uint64_t*)0x7fff001fedf8 = v10813;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001fee50 = v10767;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001feeb0 = v10769;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001feeb8 = v10853;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef20 = v10743;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fef38 = v10767;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x39;
    *(uint8_t*)0x7fff001fef89 = 0x4d;
    *(uint64_t*)0x7fff001fef88 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fedc0 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedc8 = v10917;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedf7 = t866;
    *(uint8_t*)0x7fff001fedf6 = t867;
    *(uint8_t*)0x7fff001fedf5 = t868;
    *(uint8_t*)0x7fff001fedf4 = t869;
    *(uint8_t*)0x7fff001fedf3 = t870;
    *(uint8_t*)0x7fff001fedf2 = t871;
    *(uint8_t*)0x7fff001fedf1 = t872;
    *(uint64_t*)0x7fff001fedf0 = v10923;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee08 = v10927;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee17 = t873;
    *(uint8_t*)0x7fff001fee16 = t874;
    *(uint8_t*)0x7fff001fee15 = t875;
    *(uint8_t*)0x7fff001fee14 = t876;
    *(uint8_t*)0x7fff001fee13 = t877;
    *(uint8_t*)0x7fff001fee12 = t878;
    *(uint8_t*)0x7fff001fee11 = t879;
    *(uint64_t*)0x7fff001fee10 = v10929;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fee48 = v10937;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fedb8 = v10949;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee50 = v11203;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fedb8 = v11217;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee68 = v11251;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fedb8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fedb0 = v11264;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fedaf = t880;
    *(uint8_t*)0x7fff001fedae = t881;
    *(uint8_t*)0x7fff001fedad = t882;
    *(uint8_t*)0x7fff001fedac = t883;
    *(uint8_t*)0x7fff001fedab = t884;
    *(uint8_t*)0x7fff001fedaa = t885;
    *(uint8_t*)0x7fff001feda9 = t886;
    *(uint64_t*)0x7fff001feda8 = v10967;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee80 = v11326;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10947;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001feeb0 = v11342;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feebf = t887;
    *(uint8_t*)0x7fff001feebe = t888;
    *(uint8_t*)0x7fff001feebd = t889;
    *(uint8_t*)0x7fff001feebc = t890;
    *(uint8_t*)0x7fff001feebb = t891;
    *(uint8_t*)0x7fff001feeba = t892;
    *(uint8_t*)0x7fff001feeb9 = t893;
    *(uint64_t*)0x7fff001feeb8 = v10951;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001feec7 = t894;
    *(uint8_t*)0x7fff001feec6 = t895;
    *(uint8_t*)0x7fff001feec5 = t896;
    *(uint8_t*)0x7fff001feec4 = t897;
    *(uint8_t*)0x7fff001feec3 = t898;
    *(uint8_t*)0x7fff001feec2 = t899;
    *(uint8_t*)0x7fff001feec1 = t900;
    *(uint64_t*)0x7fff001feec0 = v10953;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feec8 = v10955;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feee7 = t901;
    *(uint8_t*)0x7fff001feee6 = t902;
    *(uint8_t*)0x7fff001feee5 = t903;
    *(uint8_t*)0x7fff001feee4 = t904;
    *(uint8_t*)0x7fff001feee3 = t905;
    *(uint8_t*)0x7fff001feee2 = t906;
    *(uint8_t*)0x7fff001feee1 = t907;
    *(uint64_t*)0x7fff001feee0 = v10959;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v10961;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef17 = t908;
    *(uint8_t*)0x7fff001fef16 = t909;
    *(uint8_t*)0x7fff001fef15 = t910;
    *(uint8_t*)0x7fff001fef14 = t911;
    *(uint8_t*)0x7fff001fef13 = t912;
    *(uint8_t*)0x7fff001fef12 = t913;
    *(uint8_t*)0x7fff001fef11 = t914;
    *(uint64_t*)0x7fff001fef10 = v11339;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fef18 = v10969;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v10973;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef60 = v11642;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11664;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t915;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v11060;
    *(uint8_t*)0x7fff001fed3e = v11061;
    *(uint8_t*)0x7fff001fed3d = v11062;
    *(uint8_t*)0x7fff001fed3c = v11063;
    *(uint8_t*)0x7fff001fed3b = v11064;
    *(uint8_t*)0x7fff001fed3a = v11065;
    *(uint8_t*)0x7fff001fed39 = v11066;
    *(uint8_t*)0x7fff001fed37 = v11041;
    *(uint8_t*)0x7fff001fed36 = v11042;
    *(uint8_t*)0x7fff001fed35 = v11043;
    *(uint8_t*)0x7fff001fed34 = v11044;
    *(uint8_t*)0x7fff001fed33 = v11045;
    *(uint8_t*)0x7fff001fed32 = v11046;
    *(uint8_t*)0x7fff001fed31 = v11047;
    *(uint128_t*)0x7fff001fed30 = v11773;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t916;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v11101;
    *(uint8_t*)0x7fff001fed5e = v11102;
    *(uint8_t*)0x7fff001fed5d = v11103;
    *(uint8_t*)0x7fff001fed5c = v11104;
    *(uint8_t*)0x7fff001fed5b = v11105;
    *(uint8_t*)0x7fff001fed5a = v11106;
    *(uint8_t*)0x7fff001fed59 = v11107;
    *(uint8_t*)0x7fff001fed57 = v11090;
    *(uint8_t*)0x7fff001fed56 = v11091;
    *(uint8_t*)0x7fff001fed55 = v11092;
    *(uint8_t*)0x7fff001fed54 = v11093;
    *(uint8_t*)0x7fff001fed53 = v11094;
    *(uint8_t*)0x7fff001fed52 = v11095;
    *(uint8_t*)0x7fff001fed51 = v11096;
    *(uint128_t*)0x7fff001fed50 = v11850;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x200007fff001fefb8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint128_t*)0x7fff001fedb0 = 0x7fff001fef88;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x7fff001fefc00000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t917;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v11419;
    *(uint8_t*)0x7fff001fee0e = v11420;
    *(uint8_t*)0x7fff001fee0d = v11421;
    *(uint8_t*)0x7fff001fee0c = v11422;
    *(uint8_t*)0x7fff001fee0b = v11423;
    *(uint8_t*)0x7fff001fee0a = v11424;
    *(uint8_t*)0x7fff001fee09 = v11425;
    *(uint8_t*)0x7fff001fee07 = v11408;
    *(uint8_t*)0x7fff001fee06 = v11409;
    *(uint8_t*)0x7fff001fee05 = v11410;
    *(uint8_t*)0x7fff001fee04 = v11411;
    *(uint8_t*)0x7fff001fee03 = v11412;
    *(uint8_t*)0x7fff001fee02 = v11413;
    *(uint8_t*)0x7fff001fee01 = v11414;
    *(uint128_t*)0x7fff001fee00 = v12269;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t918;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v11460;
    *(uint8_t*)0x7fff001fee2e = v11461;
    *(uint8_t*)0x7fff001fee2d = v11462;
    *(uint8_t*)0x7fff001fee2c = v11463;
    *(uint8_t*)0x7fff001fee2b = v11464;
    *(uint8_t*)0x7fff001fee2a = v11465;
    *(uint8_t*)0x7fff001fee29 = v11466;
    *(uint8_t*)0x7fff001fee27 = v11441;
    *(uint8_t*)0x7fff001fee26 = v11442;
    *(uint8_t*)0x7fff001fee25 = v11443;
    *(uint8_t*)0x7fff001fee24 = v11444;
    *(uint8_t*)0x7fff001fee23 = v11445;
    *(uint8_t*)0x7fff001fee22 = v11446;
    *(uint8_t*)0x7fff001fee21 = v11447;
    *(uint128_t*)0x7fff001fee20 = v12346;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t919;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v11520;
    *(uint8_t*)0x7fff001fee5e = v11521;
    *(uint8_t*)0x7fff001fee5d = v11522;
    *(uint8_t*)0x7fff001fee5c = v11523;
    *(uint8_t*)0x7fff001fee5b = v11524;
    *(uint8_t*)0x7fff001fee5a = v11525;
    *(uint8_t*)0x7fff001fee59 = v11526;
    *(uint8_t*)0x7fff001fee57 = v11501;
    *(uint8_t*)0x7fff001fee56 = v11502;
    *(uint8_t*)0x7fff001fee55 = v11503;
    *(uint8_t*)0x7fff001fee54 = v11504;
    *(uint8_t*)0x7fff001fee53 = v11505;
    *(uint8_t*)0x7fff001fee52 = v11506;
    *(uint8_t*)0x7fff001fee51 = v11507;
    *(uint128_t*)0x7fff001fee50 = v12461;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint128_t*)0x7fff001fee60 = 0x7fff001fefe0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001fefb80000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fed07 = t901;
    *(uint8_t*)0x7fff001fed06 = t902;
    *(uint8_t*)0x7fff001fed05 = t903;
    *(uint8_t*)0x7fff001fed04 = t904;
    *(uint8_t*)0x7fff001fed03 = t905;
    *(uint8_t*)0x7fff001fed02 = t906;
    *(uint8_t*)0x7fff001fed01 = t907;
    *(uint64_t*)0x7fff001fed00 = v10959;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001fef87 = t920;
    *(uint8_t*)0x7fff001fef86 = t921;
    *(uint8_t*)0x7fff001fef85 = t922;
    *(uint8_t*)0x7fff001fef84 = t923;
    *(uint8_t*)0x7fff001fef83 = t924;
    *(uint8_t*)0x7fff001fef82 = t925;
    *(uint8_t*)0x7fff001fef81 = t926;
    *(uint64_t*)0x7fff001fef80 = v12701;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fef7f = t927;
    *(uint8_t*)0x7fff001fef7e = t928;
    *(uint8_t*)0x7fff001fef7d = t929;
    *(uint8_t*)0x7fff001fef7c = t930;
    *(uint8_t*)0x7fff001fef7b = t931;
    *(uint8_t*)0x7fff001fef7a = t932;
    *(uint8_t*)0x7fff001fef79 = t933;
    *(uint64_t*)0x7fff001fef78 = v12689;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fef77 = t934;
    *(uint8_t*)0x7fff001fef76 = t935;
    *(uint8_t*)0x7fff001fef75 = t936;
    *(uint8_t*)0x7fff001fef74 = t937;
    *(uint8_t*)0x7fff001fef73 = t938;
    *(uint8_t*)0x7fff001fef72 = t939;
    *(uint8_t*)0x7fff001fef71 = t940;
    *(uint64_t*)0x7fff001fef70 = v12699;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x60;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x4;
    *(uint64_t*)0x7fff001fef68 = v12687;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xef;
    *(uint64_t*)0x7fff001fef60 = v12691;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x7f;
    *(uint8_t*)0x7fff001fef5c = 0xff;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x1f;
    *(uint8_t*)0x7fff001fef59 = 0xef;
    *(uint64_t*)0x7fff001fef58 = v12707;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001fef57 = t941;
    *(uint8_t*)0x7fff001fef56 = t942;
    *(uint8_t*)0x7fff001fef55 = t943;
    *(uint8_t*)0x7fff001fef54 = t944;
    *(uint8_t*)0x7fff001fef53 = t945;
    *(uint8_t*)0x7fff001fef52 = t946;
    *(uint8_t*)0x7fff001fef51 = t947;
    *(uint64_t*)0x7fff001fef50 = v12703;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fef4f = t948;
    *(uint8_t*)0x7fff001fef4e = t949;
    *(uint8_t*)0x7fff001fef4d = t950;
    *(uint8_t*)0x7fff001fef4c = t951;
    *(uint8_t*)0x7fff001fef4b = t952;
    *(uint8_t*)0x7fff001fef4a = t953;
    *(uint8_t*)0x7fff001fef49 = t954;
    *(uint64_t*)0x7fff001fef48 = v12705;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fef07 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x7f;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x1f;
    *(uint8_t*)0x7fff001fef19 = 0xef;
    *(uint64_t*)0x7fff001fef18 = v12709;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0xe;
    *(uint8_t*)0x7fff001fef42 = 0xac;
    *(uint8_t*)0x7fff001fef41 = 0xc8;
    *(uint64_t*)0x7fff001fef40 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v12814;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1b;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = v12838;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed17 = t955;
    *(uint8_t*)0x7fff001fed16 = t956;
    *(uint8_t*)0x7fff001fed15 = t957;
    *(uint8_t*)0x7fff001fed14 = t958;
    *(uint8_t*)0x7fff001fed13 = t959;
    *(uint8_t*)0x7fff001fed12 = t960;
    *(uint8_t*)0x7fff001fed11 = t961;
    *(uint64_t*)0x7fff001fed10 = v12853;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fed97 = t962;
    *(uint8_t*)0x7fff001fed96 = t963;
    *(uint8_t*)0x7fff001fed95 = t964;
    *(uint8_t*)0x7fff001fed94 = t965;
    *(uint8_t*)0x7fff001fed93 = t966;
    *(uint8_t*)0x7fff001fed92 = t967;
    *(uint8_t*)0x7fff001fed91 = t968;
    *(uint64_t*)0x7fff001fed90 = v12685;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xef;
    *(uint64_t*)0x7fff001fedf8 = v12814;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12683;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1;
    *(uint8_t*)0x7fff001fee79 = 0x38;
    *(uint64_t*)0x7fff001fee78 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0xbb;
    *(uint64_t*)0x7fff001fed08 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x44;
    *(uint8_t*)0x7fff001feec9 = 0xbb;
    *(uint64_t*)0x7fff001feec8 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feec7 = t969;
    *(uint8_t*)0x7fff001feec6 = t970;
    *(uint8_t*)0x7fff001feec5 = t971;
    *(uint8_t*)0x7fff001feec4 = t972;
    *(uint8_t*)0x7fff001feec3 = t973;
    *(uint8_t*)0x7fff001feec2 = t974;
    *(uint8_t*)0x7fff001feec1 = t975;
    *(uint64_t*)0x7fff001feec0 = v12961;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v12993;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001feeb7 = t976;
    *(uint8_t*)0x7fff001feeb6 = t977;
    *(uint8_t*)0x7fff001feeb5 = t978;
    *(uint8_t*)0x7fff001feeb4 = t979;
    *(uint8_t*)0x7fff001feeb3 = t980;
    *(uint8_t*)0x7fff001feeb2 = t981;
    *(uint8_t*)0x7fff001feeb1 = t982;
    *(uint64_t*)0x7fff001feeb0 = v12991;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x1b;
    *(uint8_t*)0x7fff001fee89 = 0x9;
    *(uint64_t*)0x7fff001fee88 = 0x1401b090d;

    // 0xc6796e61e6110bae: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t983;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t983;

    // 0xc6796e61e6110bb0: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t984;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t984;

    // 0xc6796e61e6110bb2: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t985;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t985;

    // 0xc6796e61e6110bb4: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t986;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t986;

    // 0xc6796e61e6110bb6: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t987;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t987;

    // 0xc6796e61e6110bb8: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t988;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t988;

    // 0xc6796e61e6110bba: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t989;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t989;

    // 0xc6796e61e6110bbc: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t990;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t990;

    // 0xc6796e61e6110bbe: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t991;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t991;

    // 0xc6796e61e6110bc0: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t992;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t992;

    // 0xc6796e61e6110bc2: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t993;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t993;

    // 0xc6796e61e6110bc4: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t994;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t994;

    // 0xc6796e61e6110bc6: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t995;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t995;

    // 0xc6796e61e6110bc8: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t996;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t996;

    // 0xc6796e61e6110bca: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t997;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t997;

    // 0xc6796e61e6110bcc: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t998;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t998;

    // 0xc6796e61e6110bce: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t999;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t999;

    // 0xc6796e61e6110bd0: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1000;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1000;

    // 0xc6796e61e6110bd2: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1001;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1001;

    // 0xc6796e61e6110bd4: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1002;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1002;

    // 0xc6796e61e6110bd6: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1003;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1003;

    // 0xc6796e61e6110bd8: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1004;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1004;

    // 0xc6796e61e6110bda: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1005;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1005;

    // 0xc6796e61e6110bdc: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1006;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1006;

    // 0xc6796e61e6110bde: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1007;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1007;

    // 0xc6796e61e6110be0: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1008;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1008;

    // 0xc6796e61e6110be2: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1009;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1009;

    // 0xc6796e61e6110be4: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1010;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1010;

    // 0xc6796e61e6110be6: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1011;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1011;

    // 0xc6796e61e6110be8: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1012;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1012;

    // 0xc6796e61e6110bea: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1013;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1013;

    // 0xc6796e61e6110bec: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1014;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1014;

    // 0xc6796e61e6110bee: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1015;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1015;

    // 0xc6796e61e6110bf0: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1016;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1016;

    // 0xc6796e61e6110bf2: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1017;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1017;

    // 0xc6796e61e6110bf4: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1018;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1018;

    // 0xc6796e61e6110bf6: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1019;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1019;

    // 0xc6796e61e6110bf8: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1020;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1020;

    // 0xc6796e61e6110bfa: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1021;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1021;

    // 0xc6796e61e6110bfc: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1022;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1022;

    // 0xc6796e61e6110bfe: add byte ptr [rax], al
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1023;
    *(uint8_t*)0xc8f6d5f6bffbcf84 = t1023;
```
