# Devirtualized pseudocode — chain driver_1403a5b0a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a5b0a` |
| seed | `0x55c1ebe5e19ebfdb` |
| insns_emulated | `3406` |
| expected_insns | `1199` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5c86b86aca57ec6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1129 |
| raw mem_writes | 5498 |
| stmts after lifting | 2421 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 659 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.76 |

## Final register state (meta.final_regs)

```
   rax = 0x5c86b86aca57dba8
   rcx = 0x4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x5c86b86aca57ec6c
```

## CSE common sub-expressions

```
    t1 = (v3053 * v3034)
    t2 = (v3055 + v2058)
    t3 = (v4484 * v3034)
    t4 = (v4497 ^ v4495)
    t5 = (v4501 * v4495)
    t6 = (v4512 >> 0x3c)
    t7 = (v4521 >> 0x20)
    t8 = (v4523 >> (zext<64>(extract<7:0>(v4514)) & 0x3f))
    t9 = (v4530 ^ v4508)
   t10 = (v4556 * v4495)
   t11 = (v4569 ^ v4567)
   t12 = (v4571 * v4567)
   t13 = (v4582 >> 0x3c)
   t14 = (v4591 >> 0x20)
   t15 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t16 = (v4600 ^ v4578)
   t17 = (v4607 * v4567)
   t18 = (v4614 ^ v4563)
   t19 = (v4625 + v4618)
   t20 = (v4637 ^ v4635)
   t21 = (v4639 * v4635)
   t22 = (v4650 >> 0x3c)
   t23 = (v4659 >> 0x20)
   t24 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
   t25 = (v4668 ^ v4646)
   t26 = (v4675 * v4635)
   t27 = (v4682 ^ v4563)
   t28 = (v4695 ^ v4693)
   t29 = (v4710 * v4693)
   t30 = (v4721 >> 0x3c)
   t31 = (v4730 >> 0x20)
   t32 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t33 = (v4746 ^ v4686)
   t34 = (v4739 ^ v4717)
   t35 = (v4755 * v4693)
   t36 = (v4762 ^ v4563)
   t37 = (v4773 ^ v4766)
   t38 = (v4784 * v3526)
   t39 = (v4775 | v4748)
   t40 = concat(0x0, ((v4818 == 1) ? 0x1 : 0x0))
   t41 = (v4824 ^ v4822)
   t42 = (v4826 * v4822)
   t43 = (v4837 >> 0x3c)
   t44 = (v4846 >> 0x20)
   t45 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t46 = (v4855 ^ v4833)
   t47 = (v4862 * v4822)
   t48 = (v4869 ^ v4563)
   t49 = concat(0x0, ((v4888 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4894)
   t51 = (v4902 * v4627)
   t52 = (v5187 - v4944)
   t53 = (v5200 + 0x86d6f)
   t54 = (v4944 + v5216)
   t55 = (v5325 - v5323)
   t56 = (v5339 ^ v5335)
   t57 = (v5341 * v5335)
   t58 = (v5352 >> 0x3c)
   t59 = (v5361 >> 0x20)
   t60 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
   t61 = (v5377 + v5327)
   t62 = (v5370 ^ v5348)
   t63 = (v5387 * v5335)
   t64 = (v5400 ^ v5398)
   t65 = (v5402 * v5398)
   t66 = (v5413 >> 0x3c)
   t67 = (v5422 >> 0x20)
   t68 = (v5424 >> (zext<64>(extract<7:0>(v5415)) & 0x3f))
   t69 = (v5431 ^ v5409)
   t70 = (v5438 * v5398)
   t71 = (v5445 ^ v5394)
   t72 = (v5456 ^ v5449)
   t73 = (v5467 ^ v5465)
   t74 = (v5469 * v5465)
   t75 = (v5480 >> 0x3c)
   t76 = (v5489 >> 0x20)
   t77 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
   t78 = (v5498 ^ v5476)
   t79 = (v5505 * v5465)
   t80 = (v5512 ^ v5394)
   t81 = (v5525 ^ v5523)
   t82 = (v5529 * v5523)
   t83 = (v5540 >> 0x3c)
   t84 = (v5549 >> 0x20)
   t85 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
   t86 = (v5565 ^ v5516)
   t87 = (v5567 | v5458)
   t88 = (v5558 ^ v5536)
   t89 = (v5581 * v5523)
   t90 = (v5588 ^ v5394)
   t91 = (v5599 ^ v5592)
   t92 = (v5644 - v5636)
   t93 = (v5601 | v5574)
   t94 = concat(0x0, ((v5676 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5682)
   t96 = (v5705 ^ v5703)
   t97 = (v5707 * v5703)
   t98 = (v5718 >> 0x3c)
   t99 = (v5727 >> 0x20)
  t100 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
  t101 = (v5736 ^ v5714)
  t102 = (v5743 * v5703)
  t103 = (v5750 ^ v5394)
  t104 = (v5754 - v5636)
  t105 = (v5772 - v5667)
  t106 = (v5788 + v5780)
  t107 = (v5790 * v5690)
  t108 = (v5667 + v5798)
  t109 = (v5802 + v5636)
  t110 = (v5823 - v5815)
  t111 = (v5837 ^ v5833)
  t112 = (v5839 * v5833)
  t113 = (v5850 >> 0x3c)
  t114 = (v5859 >> 0x20)
  t115 = (v5861 >> (zext<64>(extract<7:0>(v5852)) & 0x3f))
  t116 = (v5868 ^ v5846)
  t117 = (v5884 ^ v5882)
  t118 = (v5888 * v5882)
  t119 = (v5899 >> 0x3c)
  t120 = (v5908 >> 0x20)
  t121 = (v5910 >> (zext<64>(extract<7:0>(v5901)) & 0x3f))
  t122 = (v5875 * v5833)
  t123 = (v5917 ^ v5895)
  t124 = (v5928 * v5882)
  t125 = (v5935 ^ v5924)
  t126 = (v5948 ^ v5946)
  t127 = (v5950 * v5946)
  t128 = (v5961 >> 0x3c)
  t129 = (v5970 >> 0x20)
  t130 = (v5972 >> (zext<64>(extract<7:0>(v5963)) & 0x3f))
  t131 = (v5986 ^ v5939)
  t132 = (v5979 ^ v5957)
  t133 = (v5995 * v5946)
  t134 = (v6002 ^ v5924)
  t135 = (v6013 ^ v6006)
  t136 = (v6015 | v5988)
  t137 = concat(0x0, ((v6055 == 1) ? 0x1 : 0x0))
  t138 = (v6078 ^ v6076)
  t139 = (v6082 * v6076)
  t140 = (v6093 >> 0x3c)
  t141 = (v6102 >> 0x20)
  t142 = (v6104 >> (zext<64>(extract<7:0>(v6095)) & 0x3f))
  t143 = (v6111 ^ v6089)
  t144 = (v6142 * v6076)
  t145 = (v6149 ^ v5924)
  t146 = concat(0x0, ((v6168 == 1) ? 0x1 : 0x0))
  t147 = (v6080 ^ v6185)
  t148 = (v6187 * v6185)
  t149 = (v6198 >> 0x3c)
  t150 = (v6207 >> 0x20)
  t151 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
  t152 = (v6216 ^ v6194)
  t153 = (v6223 * v6185)
  t154 = (v6230 ^ v5924)
  t155 = (v6252 - v5636)
  t156 = (v6254 - v5667)
  t157 = (v6262 - v5798)
  t158 = (v6286 + v6278)
  t159 = (v6296 + v6298)
  t160 = (v5216 + v6300)
  t161 = (v6327 + v5802)
  t162 = (v6351 + v6343)
  t163 = (v6438 * v6442)
  t164 = (v6450 * v6436)
  t165 = (v6444 * v6456)
  t166 = (v6462 * v6436)
  t167 = (v6436 * v6456)
  t168 = (v6464 + v6446)
  t169 = (v6408 + v6472)
  t170 = (v6446 - v6490)
  t171 = (v6494 + v6468)
  t172 = zext<?>(v6512)
  t173 = zext<?>(v6515)
  t174 = (v6516 + v6516)
  t175 = (v6531 + v6510)
  t176 = (v6533 - v6523)
  t177 = (v6502 * v6551)
  t178 = (v6570 & v6568)
  t179 = (v6541 & v6568)
  t180 = (v6586 >> 0x23)
  t181 = (v6510 >> 0x22)
  t182 = zext<?>(v6602)
  t183 = zext<?>(v6618)
  t184 = (v6543 & v6568)
  t185 = zext<?>(v6642)
  t186 = zext<?>(v6651)
  t187 = (v6652 << 0x23)
  t188 = (v6660 | v6627)
  t189 = (v6458 + v6452)
  t190 = (v6472 + v6667)
  t191 = (v6693 - v6490)
  t192 = (v6685 + v6490)
  t193 = (v6701 - v6553)
  t194 = (v6709 + v6553)
  t195 = (v6769 * v6771)
  t196 = (v6789 * v6795)
  t197 = (v6793 * v6767)
  t198 = (v6771 * v6767)
  t199 = (v6777 + v6797)
  t200 = (v6805 + v6797)
  t201 = (v6801 + v4791)
  t202 = (v6825 + v6833)
  t203 = (v6817 - v6833)
  t204 = (v6845 * v6855)
  t205 = (v6864 + v6837)
  t206 = (v6891 * v6897)
  t207 = (v6895 * v6903)
  t208 = (v6889 * v6903)
  t209 = (v6913 + v6899)
  t210 = (v6909 + v6899)
  t211 = (v6905 + v4499)
  t212 = (v6933 + v6941)
  t213 = (v6931 - v6941)
  t214 = (v6953 * v6855)
  t215 = (v6961 + v6945)
  t216 = (v7062 & v7047)
  t217 = (v7071 >> 0x18)
  t218 = (v7075 & v7047)
  t219 = (v7150 >> 0x30)
  t220 = (v7227 * v6862)
  t221 = (v7252 & v7254)
  t222 = (v7322 & v7254)
  t223 = (v7365 >> 0x23)
  t224 = zext<?>(v7450)
  t225 = (v7357 & v7472)
  t226 = (v7519 >> 0x22)
  t227 = (v7545 << 0x23)
  t228 = (v7553 | v7474)
  t229 = (v7119 + v7560)
  t230 = (v7567 - v7223)
  t231 = (v7575 - v7591)
  t232 = (v7583 + v7591)
  t233 = (v7609 + v7601)
  t234 = (v7673 - v7675)
  t235 = (v7685 + v7675)
  t236 = (v7701 | v7708)
  t237 = (v7710 | v7717)
  t238 = (v7733 * v7726)
  t239 = (v7739 + v7735)
  t240 = (v7741 * v3580)
  t241 = (v7775 - v7768)
  t242 = (v7777 + v7798)
  t243 = (v7798 - v7802)
  t244 = (v7806 + v7777)
  t245 = (v7826 - v7560)
  t246 = (v7843 + v7835)
  t247 = (v7887 + v7883)
  t248 = (v7897 & v7472)
  t249 = zext<?>(v7921)
  t250 = (v7814 - v7785)
  t251 = (v7922 + v7924)
  t252 = (v7816 - v7940)
  t253 = (v7944 * v7708)
  t254 = zext<?>(v7971)
  t255 = (v7988 << 0x23)
  t256 = (v7996 | v7914)
  t257 = (v8012 ^ v8010)
  t258 = (v8014 * v8010)
  t259 = (v8025 >> 0x3c)
  t260 = (v8034 >> 0x20)
  t261 = (v8036 >> (zext<64>(extract<7:0>(v8027)) & 0x3f))
  t262 = (v8043 ^ v8021)
  t263 = (v8060 * v8010)
  t264 = (v8073 ^ v8071)
  t265 = (v8075 * v8071)
  t266 = (v8086 >> 0x3c)
  t267 = (v8095 >> 0x20)
  t268 = (v8097 >> (zext<64>(extract<7:0>(v8088)) & 0x3f))
  t269 = (v8104 ^ v8082)
  t270 = (v8111 * v8071)
  t271 = (v8118 ^ v8067)
  t272 = (v8131 ^ v8129)
  t273 = (v8133 * v8129)
  t274 = (v8144 >> 0x3c)
  t275 = (v8153 >> 0x20)
  t276 = (v8155 >> (zext<64>(extract<7:0>(v8146)) & 0x3f))
  t277 = (v8169 ^ v8122)
  t278 = (v8162 ^ v8140)
  t279 = (v8178 * v8129)
  t280 = (v8185 ^ v8067)
  t281 = (v8196 ^ v8189)
  t282 = (v8198 | v8171)
  t283 = concat(0x0, ((v8217 == 1) ? 0x1 : 0x0))
  t284 = (v8003 ^ v8221)
  t285 = (v8223 * v8221)
  t286 = (v8234 >> 0x3c)
  t287 = (v8243 >> 0x20)
  t288 = (v8245 >> (zext<64>(extract<7:0>(v8236)) & 0x3f))
  t289 = (v8252 ^ v8230)
  t290 = (v8259 * v8221)
  t291 = (v8266 ^ v8067)
  t292 = concat(0x0, ((v8292 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v8389)
  t294 = (v8390 * v7845)
  t295 = (v7924 - v7940)
  t296 = (v8401 - v7952)
  t297 = (v8409 + v7560)
  t298 = (v8417 + v8397)
  t299 = (v7802 + v7768)
  t300 = (v8437 + v7940)
  t301 = (v8445 + v7952)
  t302 = (v8461 + v8453)
  t303 = (v8544 + v6234)
  t304 = (v8552 - v8528)
  t305 = (v8570 + v8568)
  t306 = (v8631 - v8633)
  t307 = (v8643 - v8633)
  t308 = (v8645 - v8532)
  t309 = (v8659 - v8655)
  t310 = (v8675 + v8667)
  t311 = (v8685 + v8532)
  t312 = (v8687 + v8655)
  t313 = (v8703 + v8695)
  t314 = (v8764 | v5654)
  t315 = (v8783 * v8766)
  t316 = (v8773 - v8791)
  t317 = (v8803 + v8795)
  t318 = (v8827 + v8825)
  t319 = (v8849 + v8791)
  t320 = (v8881 + v8873)
  t321 = (v8883 + v8296)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2403)
  t386 = extract<55:48>(v2403)
  t387 = extract<47:40>(v2403)
  t388 = extract<39:32>(v2403)
  t389 = extract<31:24>(v2403)
  t390 = extract<23:16>(v2403)
  t391 = extract<15:8>(v2403)
  t392 = extract<63:56>(v2059)
  t393 = extract<55:48>(v2059)
  t394 = extract<47:40>(v2059)
  t395 = extract<39:32>(v2059)
  t396 = extract<31:24>(v2059)
  t397 = extract<23:16>(v2059)
  t398 = extract<15:8>(v2059)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v3034)
  t407 = extract<55:48>(v3034)
  t408 = extract<47:40>(v3034)
  t409 = extract<39:32>(v3034)
  t410 = extract<31:24>(v3034)
  t411 = extract<23:16>(v3034)
  t412 = extract<15:8>(v3034)
  t413 = extract<63:56>(v3059)
  t414 = extract<55:48>(v3059)
  t415 = extract<47:40>(v3059)
  t416 = extract<39:32>(v3059)
  t417 = extract<31:24>(v3059)
  t418 = extract<23:16>(v3059)
  t419 = extract<15:8>(v3059)
  t420 = extract<63:56>(v3513)
  t421 = extract<55:48>(v3513)
  t422 = extract<47:40>(v3513)
  t423 = extract<39:32>(v3513)
  t424 = extract<31:24>(v3513)
  t425 = extract<23:16>(v3513)
  t426 = extract<15:8>(v3513)
  t427 = extract<63:56>(v3526)
  t428 = extract<55:48>(v3526)
  t429 = extract<47:40>(v3526)
  t430 = extract<39:32>(v3526)
  t431 = extract<31:24>(v3526)
  t432 = extract<23:16>(v3526)
  t433 = extract<15:8>(v3526)
  t434 = extract<63:56>(v3539)
  t435 = extract<55:48>(v3539)
  t436 = extract<47:40>(v3539)
  t437 = extract<39:32>(v3539)
  t438 = extract<31:24>(v3539)
  t439 = extract<23:16>(v3539)
  t440 = extract<15:8>(v3539)
  t441 = extract<63:56>(v3554)
  t442 = extract<55:48>(v3554)
  t443 = extract<47:40>(v3554)
  t444 = extract<39:32>(v3554)
  t445 = extract<31:24>(v3554)
  t446 = extract<23:16>(v3554)
  t447 = extract<15:8>(v3554)
  t448 = extract<63:56>(v3567)
  t449 = extract<55:48>(v3567)
  t450 = extract<47:40>(v3567)
  t451 = extract<39:32>(v3567)
  t452 = extract<31:24>(v3567)
  t453 = extract<23:16>(v3567)
  t454 = extract<15:8>(v3567)
  t455 = extract<63:56>(v3580)
  t456 = extract<55:48>(v3580)
  t457 = extract<47:40>(v3580)
  t458 = extract<39:32>(v3580)
  t459 = extract<31:24>(v3580)
  t460 = extract<23:16>(v3580)
  t461 = extract<15:8>(v3580)
  t462 = extract<63:56>(v3593)
  t463 = extract<55:48>(v3593)
  t464 = extract<47:40>(v3593)
  t465 = extract<39:32>(v3593)
  t466 = extract<31:24>(v3593)
  t467 = extract<23:16>(v3593)
  t468 = extract<15:8>(v3593)
  t469 = extract<7:0>(v3580)
  t470 = extract<31:0>(v3580)
  t471 = extract<31:24>(v4247)
  t472 = extract<23:16>(v4247)
  t473 = extract<15:8>(v4247)
  t474 = extract<7:0>(v4247)
  t475 = extract<31:0>(v4247)
  t476 = extract<63:56>(v4499)
  t477 = extract<55:48>(v4499)
  t478 = extract<47:40>(v4499)
  t479 = extract<39:32>(v4499)
  t480 = extract<31:24>(v4499)
  t481 = extract<23:16>(v4499)
  t482 = extract<15:8>(v4499)
  t483 = extract<63:56>(v4791)
  t484 = extract<55:48>(v4791)
  t485 = extract<47:40>(v4791)
  t486 = extract<39:32>(v4791)
  t487 = extract<31:24>(v4791)
  t488 = extract<23:16>(v4791)
  t489 = extract<15:8>(v4791)
  t490 = (v4873 - v4880)
  t491 = (extract<31:0>(v4892) & extract<31:0>(v4820))
  t492 = extract<63:56>(v4944)
  t493 = extract<55:48>(v4944)
  t494 = extract<47:40>(v4944)
  t495 = extract<39:32>(v4944)
  t496 = extract<31:24>(v4944)
  t497 = extract<23:16>(v4944)
  t498 = extract<15:8>(v4944)
  t499 = (extract<31:0>(v5680) & 0x1)
  t500 = extract<63:56>(v5683)
  t501 = extract<55:48>(v5683)
  t502 = extract<47:40>(v5683)
  t503 = extract<39:32>(v5683)
  t504 = extract<31:24>(v5682)
  t505 = extract<23:16>(v5682)
  t506 = extract<15:8>(v5682)
  t507 = extract<63:56>(v5636)
  t508 = extract<55:48>(v5636)
  t509 = extract<47:40>(v5636)
  t510 = extract<39:32>(v5636)
  t511 = extract<31:24>(v5636)
  t512 = extract<23:16>(v5636)
  t513 = extract<15:8>(v5636)
  t514 = extract<63:56>(v5802)
  t515 = extract<55:48>(v5802)
  t516 = extract<47:40>(v5802)
  t517 = extract<39:32>(v5802)
  t518 = extract<31:24>(v5802)
  t519 = extract<23:16>(v5802)
  t520 = extract<15:8>(v5802)
  t521 = (v6153 - v6160)
  t522 = extract<63:56>(v6234)
  t523 = extract<55:48>(v6234)
  t524 = extract<47:40>(v6234)
  t525 = extract<39:32>(v6234)
  t526 = extract<31:24>(v6234)
  t527 = extract<23:16>(v6234)
  t528 = extract<15:8>(v6234)
  t529 = extract<63:56>(v6300)
  t530 = extract<55:48>(v6300)
  t531 = extract<47:40>(v6300)
  t532 = extract<39:32>(v6300)
  t533 = extract<31:24>(v6300)
  t534 = extract<23:16>(v6300)
  t535 = extract<15:8>(v6300)
  t536 = extract<63:56>(v6378)
  t537 = extract<55:48>(v6378)
  t538 = extract<47:40>(v6378)
  t539 = extract<39:32>(v6378)
  t540 = extract<31:24>(v6378)
  t541 = extract<23:16>(v6378)
  t542 = extract<15:8>(v6378)
  t543 = extract<31:0>(v6510)
  t544 = (v6512 & 0xcb94d057)
  t545 = (extract<31:0>(v6595) & 0x9951bc1)
  t546 = (v6579 - v6572)
  t547 = (extract<31:0>(v6588) + zext<?>(v6612))
  t548 = (v6579 - v6627)
  t549 = (v6618 - (v6602 + zext<?>(v6636)))
  t550 = (v6642 + 0x4ca8de0)
  t551 = extract<63:56>(v6667)
  t552 = extract<55:48>(v6667)
  t553 = extract<47:40>(v6667)
  t554 = extract<39:32>(v6667)
  t555 = extract<31:24>(v6667)
  t556 = extract<23:16>(v6667)
  t557 = extract<15:8>(v6667)
  t558 = extract<63:56>(v6748)
  t559 = extract<55:48>(v6748)
  t560 = extract<47:40>(v6748)
  t561 = extract<39:32>(v6748)
  t562 = extract<31:24>(v6748)
  t563 = extract<23:16>(v6748)
  t564 = extract<15:8>(v6748)
  t565 = extract<63:56>(v6868)
  t566 = extract<55:48>(v6868)
  t567 = extract<47:40>(v6868)
  t568 = extract<39:32>(v6868)
  t569 = extract<31:24>(v6868)
  t570 = extract<23:16>(v6868)
  t571 = extract<15:8>(v6868)
  t572 = extract<63:56>(v6965)
  t573 = extract<55:48>(v6965)
  t574 = extract<47:40>(v6965)
  t575 = extract<39:32>(v6965)
  t576 = extract<31:24>(v6965)
  t577 = extract<23:16>(v6965)
  t578 = extract<15:8>(v6965)
  t579 = extract<63:56>(v7235)
  t580 = extract<55:48>(v7235)
  t581 = extract<47:40>(v7235)
  t582 = extract<39:32>(v7235)
  t583 = extract<31:24>(v7235)
  t584 = extract<23:16>(v7235)
  t585 = extract<15:8>(v7235)
  t586 = extract<63:56>(v7309)
  t587 = extract<55:48>(v7309)
  t588 = extract<47:40>(v7309)
  t589 = extract<39:32>(v7309)
  t590 = extract<31:24>(v7309)
  t591 = extract<23:16>(v7309)
  t592 = extract<15:8>(v7309)
  t593 = extract<7:0>(v7404)
  t594 = (v7324 - v7256)
  t595 = (extract<31:0>(v7367) + zext<?>(v7444))
  t596 = extract<63:56>(v7451)
  t597 = extract<55:48>(v7451)
  t598 = extract<47:40>(v7451)
  t599 = extract<39:32>(v7451)
  t600 = extract<31:24>(v7450)
  t601 = extract<23:16>(v7450)
  t602 = extract<15:8>(v7450)
  t603 = extract<63:56>(v7623)
  t604 = extract<55:48>(v7623)
  t605 = extract<47:40>(v7623)
  t606 = extract<39:32>(v7623)
  t607 = extract<31:24>(v7623)
  t608 = extract<23:16>(v7623)
  t609 = extract<15:8>(v7623)
  t610 = extract<63:56>(v7749)
  t611 = extract<55:48>(v7749)
  t612 = extract<47:40>(v7749)
  t613 = extract<39:32>(v7749)
  t614 = extract<31:24>(v7749)
  t615 = extract<23:16>(v7749)
  t616 = extract<15:8>(v7749)
  t617 = extract<63:56>(v7845)
  t618 = extract<55:48>(v7845)
  t619 = extract<47:40>(v7845)
  t620 = extract<39:32>(v7845)
  t621 = extract<31:24>(v7845)
  t622 = extract<23:16>(v7845)
  t623 = extract<15:8>(v7845)
  t624 = extract<31:0>(v3554)
  t625 = (v7914 - v7907)
  t626 = ((0x32a7ab + v7450) + zext<?>(v7965))
  t627 = extract<7:0>(v8054)
  t628 = (v8270 - v8277)
  t629 = extract<63:56>(v8296)
  t630 = extract<55:48>(v8296)
  t631 = extract<47:40>(v8296)
  t632 = extract<39:32>(v8296)
  t633 = extract<31:24>(v8296)
  t634 = extract<23:16>(v8296)
  t635 = extract<15:8>(v8296)
  t636 = extract<63:56>(v8309)
  t637 = extract<55:48>(v8309)
  t638 = extract<47:40>(v8309)
  t639 = extract<39:32>(v8309)
  t640 = extract<31:24>(v8309)
  t641 = extract<23:16>(v8309)
  t642 = extract<15:8>(v8309)
  t643 = extract<63:56>(v8322)
  t644 = extract<55:48>(v8322)
  t645 = extract<47:40>(v8322)
  t646 = extract<39:32>(v8322)
  t647 = extract<31:24>(v8322)
  t648 = extract<23:16>(v8322)
  t649 = extract<15:8>(v8322)
  t650 = extract<63:56>(v8335)
  t651 = extract<55:48>(v8335)
  t652 = extract<47:40>(v8335)
  t653 = extract<39:32>(v8335)
  t654 = extract<31:24>(v8335)
  t655 = extract<23:16>(v8335)
  t656 = extract<15:8>(v8335)
  t657 = extract<63:56>(v8348)
  t658 = extract<55:48>(v8348)
  t659 = extract<47:40>(v8348)
  t660 = extract<39:32>(v8348)
  t661 = extract<31:24>(v8348)
  t662 = extract<23:16>(v8348)
  t663 = extract<15:8>(v8348)
  t664 = extract<63:56>(v7689)
  t665 = extract<55:48>(v7689)
  t666 = extract<47:40>(v7689)
  t667 = extract<39:32>(v7689)
  t668 = extract<31:24>(v7689)
  t669 = extract<23:16>(v7689)
  t670 = extract<15:8>(v7689)
  t671 = extract<63:56>(v8372)
  t672 = extract<55:48>(v8372)
  t673 = extract<47:40>(v8372)
  t674 = extract<39:32>(v8372)
  t675 = extract<31:24>(v8372)
  t676 = extract<23:16>(v8372)
  t677 = extract<15:8>(v8372)
  t678 = (extract<31:0>(v8387) & extract<31:0>(v8219))
  t679 = extract<63:56>(v8471)
  t680 = extract<55:48>(v8471)
  t681 = extract<47:40>(v8471)
  t682 = extract<39:32>(v8471)
  t683 = extract<31:24>(v8471)
  t684 = extract<23:16>(v8471)
  t685 = extract<15:8>(v8471)
  t686 = extract<63:56>(v8719)
  t687 = extract<55:48>(v8719)
  t688 = extract<47:40>(v8719)
  t689 = extract<39:32>(v8719)
  t690 = extract<31:24>(v8719)
  t691 = extract<23:16>(v8719)
  t692 = extract<15:8>(v8719)
  t693 = extract<7:0>(v8959)
  t694 = (0x2 * extract<7:0>(v8959))
  t695 = (0x3 * extract<7:0>(v8959))
  t696 = (0x4 * extract<7:0>(v8959))
  t697 = (0x5 * extract<7:0>(v8959))
  t698 = (0x6 * extract<7:0>(v8959))
  t699 = (0x7 * extract<7:0>(v8959))
  t700 = (0x8 * extract<7:0>(v8959))
  t701 = (0x9 * extract<7:0>(v8959))
  t702 = (0xa * extract<7:0>(v8959))
  t703 = (0xb * extract<7:0>(v8959))
  t704 = (0xc * extract<7:0>(v8959))
  t705 = (0xd * extract<7:0>(v8959))
  t706 = (0xe * extract<7:0>(v8959))
  t707 = (0xf * extract<7:0>(v8959))
  t708 = (0x10 * extract<7:0>(v8959))
  t709 = (0x11 * extract<7:0>(v8959))
  t710 = (0x12 * extract<7:0>(v8959))
  t711 = (0x13 * extract<7:0>(v8959))
  t712 = (0x14 * extract<7:0>(v8959))
  t713 = (0x15 * extract<7:0>(v8959))
  t714 = (0x16 * extract<7:0>(v8959))
  t715 = (0x17 * extract<7:0>(v8959))
  t716 = (0x18 * extract<7:0>(v8959))
  t717 = (0x19 * extract<7:0>(v8959))
  t718 = (0x1a * extract<7:0>(v8959))
  t719 = (0x1b * extract<7:0>(v8959))
  t720 = (0x1c * extract<7:0>(v8959))
  t721 = (0x1d * extract<7:0>(v8959))
  t722 = (0x1e * extract<7:0>(v8959))
  t723 = (0x1f * extract<7:0>(v8959))
  t724 = (0x20 * extract<7:0>(v8959))
  t725 = (0x21 * extract<7:0>(v8959))
  t726 = (0x22 * extract<7:0>(v8959))
  t727 = (0x23 * extract<7:0>(v8959))
  t728 = (0x24 * extract<7:0>(v8959))
  t729 = (0x25 * extract<7:0>(v8959))
  t730 = (0x26 * extract<7:0>(v8959))
  t731 = (0x27 * extract<7:0>(v8959))
  t732 = (0x28 * extract<7:0>(v8959))
  t733 = (0x29 * extract<7:0>(v8959))
  t734 = (0x2a * extract<7:0>(v8959))
  t735 = (0x2b * extract<7:0>(v8959))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a8c56: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fdc2da: mov rbp, rsp
    rbp = v2770;

    // 0x141fdc2e4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141fdc2ec: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141fdc33b: mov r14, rdi
    r14 = v2855;

    // 0x141fdc355: mov r11, rsi
    r11 = v2836;

    // 0x141fdc35f: mov r10, r12
    r10 = v2673;

    // 0x141fdc369: mov rcx, r15
    rcx = v2906;

    // 0x141fdc36f: mov rsi, rcx
    rsi = v2910;

    // 0x141fdc389: add rdx, rdi
    rdx = v2942;

    // 0x141fdc399: mov rsi, rcx
    rsi = v2910;

    // 0x141fdc3b3: add r12, rdi
    r12 = v2991;

    // 0x141fdc3d3: mov rdi, qword ptr [r10 + 0xe8]
    rdi = v2051;

    // 0x141fdc3f0: imul rcx, rdi
    rcx = t1;

    // 0x141fdc3f4: add rcx, qword ptr [r10 + 0x88]
    rcx = t2;

    // 0x141fdc405: add rbx, rsi
    rbx = v3078;

    // 0x141fdc42f: mov rsi, rcx
    rsi = v3142;

    // 0x141fdc436: mov rdi, qword ptr [r10 + 0xc0]
    rdi = v2390;

    // 0x141fdc43d: mov rcx, r15
    rcx = v2906;

    // 0x141fdc457: imul rax, rsi
    rax = v3190;

    // 0x141fdc46b: mov r15, rdi
    r15 = v3157;

    // 0x141fdc49b: imul rsi, r14
    rsi = v3258;

    // 0x141fdc4c2: add rbx, rdi
    rbx = v3337;

    // 0x141fdc4e2: mov rsi, rax
    rsi = v3387;

    // 0x141fdc4e5: sub rax, rcx
    rax = v3387;

    // 0x141fdc4f2: mov rcx, r14
    rcx = v3368;

    // 0x141fdc4fb: mov r9, r14
    r9 = v3368;

    // 0x141fdc502: mov rdi, r14
    rdi = v3368;

    // 0x141fdc52d: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x141fdc537: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x141fdc53f: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x141fdc547: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x141fdc54f: mov r13, qword ptr [r10 + 0xf0]
    r13 = v2406;

    // 0x141fdc556: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2057;

    // 0x141fdc564: mov rcx, qword ptr [r10 + 0x150]
    rcx = v2403;

    // 0x141fdc56f: mov rsi, qword ptr [r10 + 0x158]
    rsi = v2059;

    // 0x141fdc57a: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x141fdc5ae: mov rax, r9
    rax = v3640;

    // 0x141fdc5e2: mov rcx, rsi
    rcx = v3714;

    // 0x141fdc5f2: mov rdx, rdi
    rdx = v3735;

    // 0x141fdc610: mov rsi, rdx
    rsi = v3767;

    // 0x141fdc630: mov r10, r9
    r10 = v3801;

    // 0x141fdc667: mov rdi, r13
    rdi = v3552;

    // 0x141fdc66a: mov rdx, r13
    rdx = v3552;

    // 0x141fdc670: mov rcx, r13
    rcx = v3552;

    // 0x141fdc688: mov rsi, r11
    rsi = v3952;

    // 0x141fdc696: add rsi, rbx
    rsi = v3965;

    // 0x141fdc6a0: mov r8, r13
    r8 = v3977;

    // 0x141fdc6a7: add r8, rsi
    r8 = v3969;

    // 0x141fdc6c7: add rax, rax
    rax = v4016;

    // 0x141fdc6d4: add r8, r15
    r8 = v4031;

    // 0x141fdc6d7: mov r15, r8
    r15 = v4033;

    // 0x141fdc6da: sub r8, rax
    r8 = v4033;

    // 0x141fdc712: mov r13, r9
    r13 = v4007;

    // 0x141fdc760: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3567;

    // 0x141fdc77d: mov rax, r13
    rax = v4271;

    // 0x141fdc783: imul rax, qword ptr [rbp - 0x10]
    rax = v4291;

    // 0x141fdc792: mov r13, qword ptr [rbp - 0x38]
    r13 = v2794;

    // 0x141fdc799: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3157;

    // 0x141fdc7bf: add rax, rdx
    rax = v4332;

    // 0x141fdc7d6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3161;

    // 0x141fdc7da: mov rax, r8
    rax = v4384;

    // 0x141fdc7ed: mov r12, qword ptr [rbp - 0x18]
    r12 = v3142;

    // 0x141fdc7f1: imul rcx, r12
    rcx = v4398;

    // 0x141fdc80f: mov rsi, r8
    rsi = v4384;

    // 0x141fdc822: imul rax, r12
    rax = v4460;

    // 0x141fdc829: mov r8, rcx
    r8 = v4472;

    // 0x141fdc839: imul rcx, qword ptr [rbp - 0x68]
    rcx = t3;

    // 0x141fdc848: mov rdi, rcx
    rdi = v4491;

    // 0x141fdc84b: mov r9, rcx
    r9 = v4491;

    // 0x141fdc84e: xor rdi, rdx
    rdi = t4;

    // 0x141fdc851: imul rdi, rdx
    rdi = t5;

    // 0x141fdc855: mov rcx, rdi
    rcx = v4508;

    // 0x141fdc858: shr rcx, 0x3c
    rcx = t6;

    // 0x141fdc85c: mov rsi, rdi
    rsi = v4508;

    // 0x141fdc85f: shr rsi, 0x20
    rsi = t7;

    // 0x141fdc863: shr rsi, cl
    rsi = t8;

    // 0x141fdc870: xor rsi, rdi
    rsi = t9;

    // 0x141fdc873: imul rsi, rdx
    rsi = t10;

    // 0x141fdc881: mov rdx, r9
    rdx = v4499;

    // 0x141fdc884: xor rdx, rax
    rdx = t11;

    // 0x141fdc887: imul rdx, rax
    rdx = t12;

    // 0x141fdc88b: mov rcx, rdx
    rcx = v4578;

    // 0x141fdc88e: shr rcx, 0x3c
    rcx = t13;

    // 0x141fdc892: mov rdi, rdx
    rdi = v4578;

    // 0x141fdc895: shr rdi, 0x20
    rdi = t14;

    // 0x141fdc899: shr rdi, cl
    rdi = t15;

    // 0x141fdc89c: xor rdi, rdx
    rdi = t16;

    // 0x141fdc89f: imul rdi, rax
    rdi = t17;

    // 0x141fdc8a3: xor rdi, rsi
    rdi = t18;

    // 0x141fdc8b0: add rdx, rdi
    rdx = t19;

    // 0x141fdc8bd: mov r8, r9
    r8 = v4499;

    // 0x141fdc8c0: xor r8, rdi
    r8 = t20;

    // 0x141fdc8c3: imul r8, rdi
    r8 = t21;

    // 0x141fdc8c7: mov rcx, r8
    rcx = v4646;

    // 0x141fdc8ca: shr rcx, 0x3c
    rcx = t22;

    // 0x141fdc8ce: mov rax, r8
    rax = v4646;

    // 0x141fdc8d1: shr rax, 0x20
    rax = t23;

    // 0x141fdc8d5: shr rax, cl
    rax = t24;

    // 0x141fdc8d8: xor rax, r8
    rax = t25;

    // 0x141fdc8db: imul rax, rdi
    rax = t26;

    // 0x141fdc8df: xor rax, rsi
    rax = t27;

    // 0x141fdc8ec: mov r8, r9
    r8 = v4499;

    // 0x141fdc8ef: mov r10, r9
    r10 = v4499;

    // 0x141fdc8f9: xor r8, rdi
    r8 = t28;

    // 0x141fdc8fc: imul r8, rdi
    r8 = t29;

    // 0x141fdc900: mov rcx, r8
    rcx = v4717;

    // 0x141fdc903: shr rcx, 0x3c
    rcx = t30;

    // 0x141fdc907: mov r9, r8
    r9 = v4717;

    // 0x141fdc90a: shr r9, 0x20
    r9 = t31;

    // 0x141fdc90e: shr r9, cl
    r9 = t32;

    // 0x141fdc91b: xor rcx, rax
    rcx = t33;

    // 0x141fdc91e: xor r9, r8
    r9 = t34;

    // 0x141fdc921: imul r9, rdi
    r9 = t35;

    // 0x141fdc925: xor r9, rsi
    r9 = t36;

    // 0x141fdc932: xor rdi, r9
    rdi = t37;

    // 0x141fdc942: imul rax, qword ptr [rbp - 0x60]
    rax = t38;

    // 0x141fdc94d: or rdi, rcx
    rdi = t39;

    // 0x141fdc950: sete al
    rax = t40;

    // 0x141fdc95d: mov r8, r10
    r8 = v4697;

    // 0x141fdc960: xor r8, rdi
    r8 = t41;

    // 0x141fdc963: imul r8, rdi
    r8 = t42;

    // 0x141fdc967: mov rcx, r8
    rcx = v4833;

    // 0x141fdc96a: shr rcx, 0x3c
    rcx = t43;

    // 0x141fdc96e: mov r9, r8
    r9 = v4833;

    // 0x141fdc971: shr r9, 0x20
    r9 = t44;

    // 0x141fdc975: shr r9, cl
    r9 = t45;

    // 0x141fdc978: xor r9, r8
    r9 = t46;

    // 0x141fdc97b: imul r9, rdi
    r9 = t47;

    // 0x141fdc97f: xor r9, rsi
    r9 = t48;

    // 0x141fdc994: sete cl
    rcx = t49;

    // 0x141fdc997: and ecx, eax
    rcx = t50;

    // 0x141fdc999: mov r10, rcx
    r10 = v4895;

    // 0x141fdc9a6: mov rdi, r14
    rdi = v3368;

    // 0x141fdc9b0: mov rcx, rdi
    rcx = v4915;

    // 0x141fdc9b7: mov rsi, rdi
    rsi = v4915;

    // 0x141fdc9c1: imul r10, rdx
    r10 = t51;

    // 0x141fdc9d6: mov rdi, r14
    rdi = v3368;

    // 0x141fdc9e0: mov rcx, rdi
    rcx = v4970;

    // 0x141fdc9e7: mov rdx, rdi
    rdx = v4970;

    // 0x141fdca12: mov r8, r14
    r8 = v3368;

    // 0x141fdca1c: mov rcx, r8
    rcx = v5037;

    // 0x141fdca23: mov rsi, r8
    rsi = v5037;

    // 0x141fdca41: mov r8, r14
    r8 = v3368;

    // 0x141fdca4b: mov rcx, r8
    rcx = v5095;

    // 0x141fdca52: mov r9, r8
    r9 = v5095;

    // 0x141fdca59: shr r9, cl
    r9 = v5110;

    // 0x141fdcaa1: sub r15, r10
    r15 = t52;

    // 0x141fdcaa4: add r15, 0x86d6f
    r15 = t53;

    // 0x141fdcaab: imul r15, rdi
    r15 = v5208;

    // 0x141fdcac9: mov rcx, r14
    rcx = v5245;

    // 0x141fdcad0: mov r8, r14
    r8 = v5245;

    // 0x141fdcadd: mov r12, rdi
    r12 = v5274;

    // 0x141fdcaf8: lea r11, [r10 + r15]
    r11 = t54;

    // 0x141fdcafc: mov rax, r8
    rax = v5305;

    // 0x141fdcaff: sub rax, r11
    rax = t55;

    // 0x141fdcb0c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3539;

    // 0x141fdcb10: mov rdi, rdx
    rdi = v5337;

    // 0x141fdcb13: xor rdi, rsi
    rdi = t56;

    // 0x141fdcb16: imul rdi, rsi
    rdi = t57;

    // 0x141fdcb1a: mov rcx, rdi
    rcx = v5348;

    // 0x141fdcb1d: shr rcx, 0x3c
    rcx = t58;

    // 0x141fdcb21: mov r8, rdi
    r8 = v5348;

    // 0x141fdcb24: shr r8, 0x20
    r8 = t59;

    // 0x141fdcb28: shr r8, cl
    r8 = t60;

    // 0x141fdcb35: add r10, rax
    r10 = t61;

    // 0x141fdcb38: xor r8, rdi
    r8 = t62;

    // 0x141fdcb3b: imul r8, rsi
    r8 = t63;

    // 0x141fdcb49: mov rsi, rdx
    rsi = v5337;

    // 0x141fdcb4c: xor rsi, rax
    rsi = t64;

    // 0x141fdcb4f: imul rsi, rax
    rsi = t65;

    // 0x141fdcb53: mov rcx, rsi
    rcx = v5409;

    // 0x141fdcb56: shr rcx, 0x3c
    rcx = t66;

    // 0x141fdcb5a: mov rdi, rsi
    rdi = v5409;

    // 0x141fdcb5d: shr rdi, 0x20
    rdi = t67;

    // 0x141fdcb61: shr rdi, cl
    rdi = t68;

    // 0x141fdcb64: xor rdi, rsi
    rdi = t69;

    // 0x141fdcb67: imul rdi, rax
    rdi = t70;

    // 0x141fdcb6b: xor rdi, r8
    rdi = t71;

    // 0x141fdcb78: xor rax, rdi
    rax = t72;

    // 0x141fdcb85: mov r9, rdx
    r9 = v5337;

    // 0x141fdcb88: xor r9, rdi
    r9 = t73;

    // 0x141fdcb8b: imul r9, rdi
    r9 = t74;

    // 0x141fdcb8f: mov rcx, r9
    rcx = v5476;

    // 0x141fdcb92: shr rcx, 0x3c
    rcx = t75;

    // 0x141fdcb96: mov rsi, r9
    rsi = v5476;

    // 0x141fdcb99: shr rsi, 0x20
    rsi = t76;

    // 0x141fdcb9d: shr rsi, cl
    rsi = t77;

    // 0x141fdcba0: xor rsi, r9
    rsi = t78;

    // 0x141fdcba3: imul rsi, rdi
    rsi = t79;

    // 0x141fdcba7: xor rsi, r8
    rsi = t80;

    // 0x141fdcbb4: mov r9, rdx
    r9 = v5337;

    // 0x141fdcbb7: mov r14, rdx
    r14 = v5337;

    // 0x141fdcbba: xor r9, rdi
    r9 = t81;

    // 0x141fdcbbd: imul r9, rdi
    r9 = t82;

    // 0x141fdcbc1: mov rcx, r9
    rcx = v5536;

    // 0x141fdcbc4: shr rcx, 0x3c
    rcx = t83;

    // 0x141fdcbc8: mov rbx, r9
    rbx = v5536;

    // 0x141fdcbcb: shr rbx, 0x20
    rbx = t84;

    // 0x141fdcbcf: shr rbx, cl
    rbx = t85;

    // 0x141fdcbdc: xor rcx, rsi
    rcx = t86;

    // 0x141fdcbdf: or rcx, rax
    rcx = t87;

    // 0x141fdcbe2: xor rbx, r9
    rbx = t88;

    // 0x141fdcbe5: imul rbx, rdi
    rbx = t89;

    // 0x141fdcbe9: xor rbx, r8
    rbx = t90;

    // 0x141fdcbf6: xor rax, rbx
    rax = t91;

    // 0x141fdcc01: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2855;

    // 0x141fdcc0a: mov rsi, r13
    rsi = v4305;

    // 0x141fdcc0d: add r11, r10
    r11 = v5323;

    // 0x141fdcc1a: sub r10, r11
    r10 = t92;

    // 0x141fdcc24: imul r10, rdx
    r10 = v5646;

    // 0x141fdcc28: or rax, rcx
    rax = t93;

    // 0x141fdcc30: sete al
    rax = t94;

    // 0x141fdcc33: and eax, edi
    rax = t95;

    // 0x141fdcc35: mov rdx, rax
    rdx = v5683;

    // 0x141fdcc46: mov rdi, r14
    rdi = v5527;

    // 0x141fdcc49: xor rdi, rax
    rdi = t96;

    // 0x141fdcc4c: imul rdi, rax
    rdi = t97;

    // 0x141fdcc50: mov rcx, rdi
    rcx = v5714;

    // 0x141fdcc53: shr rcx, 0x3c
    rcx = t98;

    // 0x141fdcc57: mov r9, rdi
    r9 = v5714;

    // 0x141fdcc5a: shr r9, 0x20
    r9 = t99;

    // 0x141fdcc5e: shr r9, cl
    r9 = t100;

    // 0x141fdcc61: xor r9, rdi
    r9 = t101;

    // 0x141fdcc64: imul r9, rax
    r9 = t102;

    // 0x141fdcc68: xor r9, r8
    r9 = t103;

    // 0x141fdcc72: sub r9, r11
    r9 = t104;

    // 0x141fdcc75: sub r9, r10
    r9 = t105;

    // 0x141fdcc82: add rbx, r9
    rbx = t106;

    // 0x141fdcc85: imul rbx, rdx
    rbx = t107;

    // 0x141fdcc89: lea rax, [r10 + rbx]
    rax = t108;

    // 0x141fdcc91: add rax, r11
    rax = t109;

    // 0x141fdcc9e: sub r9, rax
    r9 = t110;

    // 0x141fdccab: mov rax, qword ptr [rbp - 0x28]
    rax = v3580;

    // 0x141fdccaf: mov rdi, rax
    rdi = v5835;

    // 0x141fdccb2: xor rdi, rdx
    rdi = t111;

    // 0x141fdccb5: imul rdi, rdx
    rdi = t112;

    // 0x141fdccb9: mov rcx, rdi
    rcx = v5846;

    // 0x141fdccbc: shr rcx, 0x3c
    rcx = t113;

    // 0x141fdccc0: mov r12, rdi
    r12 = v5846;

    // 0x141fdccc3: shr r12, 0x20
    r12 = t114;

    // 0x141fdccc7: shr r12, cl
    r12 = t115;

    // 0x141fdccca: xor r12, rdi
    r12 = t116;

    // 0x141fdccd7: mov r13, rax
    r13 = v5835;

    // 0x141fdccda: mov r8, rax
    r8 = v5835;

    // 0x141fdccdd: xor r13, r14
    r13 = t117;

    // 0x141fdcce0: imul r13, r14
    r13 = t118;

    // 0x141fdcce4: mov rcx, r13
    rcx = v5895;

    // 0x141fdcce7: shr rcx, 0x3c
    rcx = t119;

    // 0x141fdcceb: mov rdi, r13
    rdi = v5895;

    // 0x141fdccee: shr rdi, 0x20
    rdi = t120;

    // 0x141fdccf2: shr rdi, cl
    rdi = t121;

    // 0x141fdccf5: imul r12, rdx
    r12 = t122;

    // 0x141fdccf9: xor rdi, r13
    rdi = t123;

    // 0x141fdccfc: imul rdi, r14
    rdi = t124;

    // 0x141fdcd00: xor rdi, r12
    rdi = t125;

    // 0x141fdcd0d: mov r14, r8
    r14 = v5886;

    // 0x141fdcd10: xor r14, rax
    r14 = t126;

    // 0x141fdcd13: imul r14, rax
    r14 = t127;

    // 0x141fdcd17: mov rcx, r14
    rcx = v5957;

    // 0x141fdcd1a: shr rcx, 0x3c
    rcx = t128;

    // 0x141fdcd1e: mov r13, r14
    r13 = v5957;

    // 0x141fdcd21: shr r13, 0x20
    r13 = t129;

    // 0x141fdcd25: shr r13, cl
    r13 = t130;

    // 0x141fdcd32: xor rcx, rdi
    rcx = t131;

    // 0x141fdcd35: xor r13, r14
    r13 = t132;

    // 0x141fdcd38: imul r13, rax
    r13 = t133;

    // 0x141fdcd3c: xor r13, r12
    r13 = t134;

    // 0x141fdcd49: xor rax, r13
    rax = t135;

    // 0x141fdcd4e: mov rdx, qword ptr [rbp - 8]
    rdx = v2836;

    // 0x141fdcd61: or rax, rcx
    rax = t136;

    // 0x141fdcd6e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3086;

    // 0x141fdcd79: sete al
    rax = t137;

    // 0x141fdcd86: mov r14, r8
    r14 = v5886;

    // 0x141fdcd89: mov rsi, r8
    rsi = v5886;

    // 0x141fdcd8c: xor r14, rdi
    r14 = t138;

    // 0x141fdcd8f: imul r14, rdi
    r14 = t139;

    // 0x141fdcd93: mov rcx, r14
    rcx = v6089;

    // 0x141fdcd96: shr rcx, 0x3c
    rcx = t140;

    // 0x141fdcd9a: mov r13, r14
    r13 = v6089;

    // 0x141fdcd9d: shr r13, 0x20
    r13 = t141;

    // 0x141fdcda1: shr r13, cl
    r13 = t142;

    // 0x141fdcdae: mov r8, qword ptr [rbp - 0x90]
    r8 = v3349;

    // 0x141fdcdb5: mov r11, qword ptr [rbp - 0x88]
    r11 = v4356;

    // 0x141fdcdc2: xor r13, r14
    r13 = t143;

    // 0x141fdcdc5: imul r13, rdi
    r13 = t144;

    // 0x141fdcdc9: xor r13, r12
    r13 = t145;

    // 0x141fdcdde: sete cl
    rcx = t146;

    // 0x141fdcde6: mov r8, rcx
    r8 = v6176;

    // 0x141fdcdf3: xor rsi, rax
    rsi = t147;

    // 0x141fdcdf6: imul rsi, rax
    rsi = t148;

    // 0x141fdcdfa: mov rcx, rsi
    rcx = v6194;

    // 0x141fdcdfd: shr rcx, 0x3c
    rcx = t149;

    // 0x141fdce01: mov rdx, rsi
    rdx = v6194;

    // 0x141fdce04: shr rdx, 0x20
    rdx = t150;

    // 0x141fdce08: shr rdx, cl
    rdx = t151;

    // 0x141fdce0b: xor rdx, rsi
    rdx = t152;

    // 0x141fdce0e: imul rdx, rax
    rdx = t153;

    // 0x141fdce12: xor rdx, r12
    rdx = t154;

    // 0x141fdce1c: mov rax, rdx
    rax = v6234;

    // 0x141fdce1f: sub rax, qword ptr [rbp - 0xf8]
    rax = t155;

    // 0x141fdce26: sub rax, r10
    rax = t156;

    // 0x141fdce29: sub rax, rbx
    rax = t157;

    // 0x141fdce2c: sub rax, r9
    rax = v6270;

    // 0x141fdce39: add rcx, rax
    rcx = t158;

    // 0x141fdce3c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3500;

    // 0x141fdce43: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4944;

    // 0x141fdce4a: add rax, rdx
    rax = t159;

    // 0x141fdce54: add r15, rax
    r15 = t160;

    // 0x141fdce57: add r15, qword ptr [rbp - 0x80]
    r15 = v6319;

    // 0x141fdce5b: add r15, qword ptr [rbp - 0x78]
    r15 = t161;

    // 0x141fdce5f: add r15, r9
    r15 = v6335;

    // 0x141fdce6c: add rax, r15
    rax = t162;

    // 0x141fdce73: mov r15, r8
    r15 = v6183;

    // 0x141fdce7a: add rax, rcx
    rax = v6353;

    // 0x141fdce9c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5274;

    // 0x141fdcea3: or rcx, qword ptr [rbp - 0xe0]
    rcx = v5169;

    // 0x141fdceae: mov r8, qword ptr [rbp - 0x48]
    r8 = v3513;

    // 0x141fdceb2: imul rcx, r8
    rcx = v6436;

    // 0x141fdcec0: mov r14, rcx
    r14 = v6438;

    // 0x141fdcec3: imul rcx, rdx
    rcx = t163;

    // 0x141fdcecb: imul r11, r8
    r11 = t164;

    // 0x141fdced9: imul r14, rdi
    r14 = t165;

    // 0x141fdcee1: imul rdx, r8
    rdx = t166;

    // 0x141fdcee5: imul r8, rdi
    r8 = t167;

    // 0x141fdcee9: add rdx, rcx
    rdx = t168;

    // 0x141fdceec: add rax, rdx
    rax = t169;

    // 0x141fdceef: mov r13, qword ptr [rbp - 0x20]
    r13 = v5654;

    // 0x141fdcef3: imul rax, r13
    rax = v6480;

    // 0x141fdcef7: sub rcx, rax
    rcx = t170;

    // 0x141fdcefa: add rcx, r8
    rcx = t171;

    // 0x141fdcefd: mov r10, qword ptr [rbp - 0x50]
    r10 = v3539;

    // 0x141fdcf01: mov r8d, r10d
    r8 = t172;

    // 0x141fdcf04: and r8d, 0xcb94d057
    r8 = t173;

    // 0x141fdcf0b: add r8, r8
    r8 = t174;

    // 0x141fdcf18: add rdi, r10
    rdi = t175;

    // 0x141fdcf1b: mov r9, rdi
    r9 = v6533;

    // 0x141fdcf1e: sub rdi, r8
    rdi = t176;

    // 0x141fdcf21: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5683;

    // 0x141fdcf25: imul rcx, rbx
    rcx = t177;

    // 0x141fdcf29: mov r8, r15
    r8 = v6365;

    // 0x141fdcf2c: or r8, qword ptr [rbp - 0x10]
    r8 = v6033;

    // 0x141fdcf30: mov r15, r8
    r15 = v6559;

    // 0x141fdcf3d: mov r8, r10
    r8 = v6510;

    // 0x141fdcf40: and r8, rsi
    r8 = t178;

    // 0x141fdcf43: and r9, rsi
    r9 = t179;

    // 0x141fdcf46: mov r12, r10
    r12 = v6510;

    // 0x141fdcf49: shr r12, 0x23
    r12 = t180;

    // 0x141fdcf4d: shr r10, 0x22
    r10 = t181;

    // 0x141fdcf51: and r10d, 0x9951bc1
    r10 = t182;

    // 0x141fdcf5b: adc r12d, 0
    r12 = t183;

    // 0x141fdcf5f: and rdi, rsi
    rdi = t184;

    // 0x141fdcf65: sbb r12d, r10d
    r12 = t185;

    // 0x141fdcf68: add r12d, 0x4ca8de0
    r12 = t186;

    // 0x141fdcf6f: shl r12, 0x23
    r12 = t187;

    // 0x141fdcf73: or r12, rdi
    r12 = t188;

    // 0x141fdcf7a: add r14, r11
    r14 = t189;

    // 0x141fdcf7d: add rdx, r12
    rdx = t190;

    // 0x141fdcf80: sub rdx, rax
    rdx = t191;

    // 0x141fdcf83: add r14, rax
    r14 = t192;

    // 0x141fdcf86: sub rdx, rcx
    rdx = t193;

    // 0x141fdcf89: add r14, rcx
    r14 = t194;

    // 0x141fdcf94: add r14, rdx
    r14 = v6725;

    // 0x141fdcfa9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3526;

    // 0x141fdcfad: imul rcx, rdi
    rcx = t195;

    // 0x141fdcfb1: add rcx, qword ptr [rbp - 0x70]
    rcx = v6773;

    // 0x141fdcfb5: mov r11, qword ptr [rbp - 8]
    r11 = v6418;

    // 0x141fdcfb9: mov rdx, r11
    rdx = v6785;

    // 0x141fdcfbc: imul rdx, rdi
    rdx = v6771;

    // 0x141fdcfc0: mov rsi, rdx
    rsi = v6789;

    // 0x141fdcfcd: imul rdx, r8
    rdx = t196;

    // 0x141fdcfd1: imul rsi, rax
    rsi = t197;

    // 0x141fdcfd5: imul rdi, rax
    rdi = t198;

    // 0x141fdcfd9: add rcx, rdx
    rcx = t199;

    // 0x141fdcfdc: add rdi, rdx
    rdi = t200;

    // 0x141fdcfdf: add rsi, qword ptr [rbp - 0x58]
    rsi = t201;

    // 0x141fdcfe3: imul rcx, r13
    rcx = v6809;

    // 0x141fdcfe7: add rsi, rcx
    rsi = t202;

    // 0x141fdcfea: sub rdi, rcx
    rdi = t203;

    // 0x141fdcfed: mov rax, r15
    rax = v6566;

    // 0x141fdcff0: or rax, rbx
    rax = v6551;

    // 0x141fdcff3: mov r14, rbx
    r14 = v6551;

    // 0x141fdcff6: imul rdi, rax
    rdi = t204;

    // 0x141fdcffa: add rdi, rsi
    rdi = t205;

    // 0x141fdd001: mov rcx, r11
    rcx = v6785;

    // 0x141fdd004: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3034;

    // 0x141fdd008: imul rcx, rsi
    rcx = v6889;

    // 0x141fdd00c: mov rdx, rcx
    rdx = v6891;

    // 0x141fdd019: imul rcx, rdi
    rcx = t206;

    // 0x141fdd027: imul rdx, rdi
    rdx = t207;

    // 0x141fdd02b: imul rsi, rdi
    rsi = t208;

    // 0x141fdd02f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3059;

    // 0x141fdd036: add rdi, rcx
    rdi = t209;

    // 0x141fdd039: add rsi, rcx
    rsi = t210;

    // 0x141fdd03c: mov rcx, rsi
    rcx = v6923;

    // 0x141fdd03f: add rdx, qword ptr [rbp - 0xd8]
    rdx = t211;

    // 0x141fdd046: imul rdi, r13
    rdi = v6915;

    // 0x141fdd04a: add rdx, rdi
    rdx = t212;

    // 0x141fdd04d: sub rcx, rdi
    rcx = t213;

    // 0x141fdd050: imul rcx, rax
    rcx = t214;

    // 0x141fdd054: add rcx, rdx
    rcx = t215;

    // 0x141fdd065: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x141fdd089: imul rax, r11
    rax = v7014;

    // 0x141fdd090: mov rbx, rax
    rbx = v7026;

    // 0x141fdd09c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3552;

    // 0x141fdd0a3: mov rcx, rsi
    rcx = v7049;

    // 0x141fdd0a9: mov rax, qword ptr [rbp - 0x28]
    rax = v3580;

    // 0x141fdd0ad: mov r10, rax
    r10 = v7060;

    // 0x141fdd0b0: and r10, rdi
    r10 = t216;

    // 0x141fdd0b3: mov rdx, rax
    rdx = v7060;

    // 0x141fdd0b6: mov r11, rax
    r11 = v7060;

    // 0x141fdd0b9: shr rdx, 0x18
    rdx = t217;

    // 0x141fdd0bd: and rdx, rdi
    rdx = t218;

    // 0x141fdd0c0: mov rax, rsi
    rax = v7049;

    // 0x141fdd0ca: mov r8, r10
    r8 = v7064;

    // 0x141fdd0d1: mov r9, rdx
    r9 = v7082;

    // 0x141fdd0e4: lea rdi, [rsi + rax]
    rdi = v7119;

    // 0x141fdd0f0: mov rbx, r10
    rbx = v7064;

    // 0x141fdd0fb: mov r10, r11
    r10 = v7073;

    // 0x141fdd0fe: shr r10, 0x30
    r10 = t219;

    // 0x141fdd10c: mov rax, r8
    rax = v7107;

    // 0x141fdd116: mov rcx, r9
    rcx = v7146;

    // 0x141fdd120: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4271;

    // 0x141fdd12a: imul rdx, r13
    rdx = v7215;

    // 0x141fdd131: imul rdi, r14
    rdi = t220;

    // 0x141fdd13c: mov r11, qword ptr [rbp - 0x30]
    r11 = v3567;

    // 0x141fdd140: mov r15, r11
    r15 = v7250;

    // 0x141fdd14d: and r15, r14
    r15 = t221;

    // 0x141fdd154: add rcx, rbx
    rcx = v7142;

    // 0x141fdd15b: add rax, rcx
    rax = v7270;

    // 0x141fdd16e: lea r10, [rax + r11]
    r10 = v7250;

    // 0x141fdd179: mov r8, r10
    r8 = v7309;

    // 0x141fdd17c: and r8, r14
    r8 = t222;

    // 0x141fdd182: add rax, rax
    rax = v7331;

    // 0x141fdd18c: sub r10, rax
    r10 = v7309;

    // 0x141fdd18f: mov rax, r11
    rax = v7250;

    // 0x141fdd192: shr rax, 0x23
    rax = t223;

    // 0x141fdd196: mov r14, rdi
    r14 = v7302;

    // 0x141fdd1b1: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4420;

    // 0x141fdd1b8: mov r11, qword ptr [rbp - 0x58]
    r11 = v4791;

    // 0x141fdd1d2: adc r14d, eax
    r14 = t224;

    // 0x141fdd1d5: mov rax, r14
    rax = v7451;

    // 0x141fdd1e9: and r10, rbx
    r10 = t225;

    // 0x141fdd201: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3567;

    // 0x141fdd205: shr rcx, 0x22
    rcx = t226;

    // 0x141fdd20b: mov r12d, eax
    r12 = t224;

    // 0x141fdd20e: sub r12d, r14d
    r12 = t224;

    // 0x141fdd211: sub r12d, edi
    r12 = t224;

    // 0x141fdd214: shl r12, 0x23
    r12 = t227;

    // 0x141fdd218: or r12, r10
    r12 = t228;

    // 0x141fdd21b: add rsi, r12
    rsi = t229;

    // 0x141fdd21e: sub rsi, rdx
    rsi = t230;

    // 0x141fdd225: mov rax, qword ptr [rbp - 0x98]
    rax = v7235;

    // 0x141fdd22c: sub rsi, rax
    rsi = t231;

    // 0x141fdd22f: add rdx, rax
    rdx = t232;

    // 0x141fdd23c: add rax, rdx
    rax = t233;

    // 0x141fdd244: add rax, rsi
    rax = v7611;

    // 0x141fdd24b: mov r9, qword ptr [rbp - 0x38]
    r9 = v2794;

    // 0x141fdd260: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6183;

    // 0x141fdd264: or rax, rcx
    rax = v7657;

    // 0x141fdd267: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3554;

    // 0x141fdd26e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6667;

    // 0x141fdd272: sub r15, rdx
    r15 = t234;

    // 0x141fdd275: imul r15, rax
    r15 = v7677;

    // 0x141fdd279: add r15, rdx
    r15 = t235;

    // 0x141fdd27c: mov rax, qword ptr [rbp - 0x10]
    rax = v6033;

    // 0x141fdd280: mov r11, qword ptr [rbp - 0x20]
    r11 = v5654;

    // 0x141fdd284: or rax, r11
    rax = v7699;

    // 0x141fdd287: mov r8, qword ptr [rbp - 0x18]
    r8 = v5683;

    // 0x141fdd28b: or rax, r8
    rax = t236;

    // 0x141fdd28e: mov rsi, qword ptr [rbp - 8]
    rsi = v6418;

    // 0x141fdd292: or rax, rsi
    rax = t237;

    // 0x141fdd295: or rax, rcx
    rax = v7719;

    // 0x141fdd2a2: imul rcx, rax
    rcx = t238;

    // 0x141fdd2b0: add rax, rcx
    rax = t239;

    // 0x141fdd2b3: imul rax, qword ptr [rbp - 0x28]
    rax = t240;

    // 0x141fdd2c6: mov rcx, r9
    rcx = v7642;

    // 0x141fdd2cc: mov rax, qword ptr [rbp - 0x110]
    rax = v3593;

    // 0x141fdd2d3: sub rax, r10
    rax = t241;

    // 0x141fdd2d6: mov r13, r10
    r13 = v7768;

    // 0x141fdd2ea: lea r9, [rax + r10]
    r9 = t242;

    // 0x141fdd2ee: imul r9, rsi
    r9 = v7800;

    // 0x141fdd2f2: sub r10, r9
    r10 = t243;

    // 0x141fdd2f5: mov rsi, r10
    rsi = v7806;

    // 0x141fdd2f8: add r10, rax
    r10 = t244;

    // 0x141fdd308: mov rdx, rcx
    rdx = v7766;

    // 0x141fdd30b: sub rax, r12
    rax = t245;

    // 0x141fdd318: add rcx, rax
    rcx = t246;

    // 0x141fdd341: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7309;

    // 0x141fdd348: add rdx, rax
    rdx = t247;

    // 0x141fdd34b: sub rdx, qword ptr [rbp - 0xb0]
    rdx = v7889;

    // 0x141fdd352: mov rcx, rax
    rcx = v7883;

    // 0x141fdd358: and rdx, rbx
    rdx = t248;

    // 0x141fdd35b: mov ebx, dword ptr [rbp - 0xe8]
    rbx = t249;

    // 0x141fdd361: sub rsi, r13
    rsi = t250;

    // 0x141fdd364: add rbx, rsi
    rbx = t251;

    // 0x141fdd367: imul rbx, r11
    rbx = v7932;

    // 0x141fdd36b: sub r10, rbx
    r10 = t252;

    // 0x141fdd36e: imul r10, r8
    r10 = t253;

    // 0x141fdd379: adc eax, dword ptr [rbp - 0xa0]
    rax = t254;

    // 0x141fdd37f: sub eax, r14d
    rax = t254;

    // 0x141fdd382: sub eax, edi
    rax = t254;

    // 0x141fdd384: shl rax, 0x23
    rax = t255;

    // 0x141fdd388: or rax, rdx
    rax = t256;

    // 0x141fdd395: mov r14, rax
    r14 = v8003;

    // 0x141fdd398: xor r14, r11
    r14 = t257;

    // 0x141fdd39b: imul r14, r11
    r14 = t258;

    // 0x141fdd39f: mov rcx, r14
    rcx = v8021;

    // 0x141fdd3a2: shr rcx, 0x3c
    rcx = t259;

    // 0x141fdd3a6: mov r8, r14
    r8 = v8021;

    // 0x141fdd3a9: shr r8, 0x20
    r8 = t260;

    // 0x141fdd3ad: shr r8, cl
    r8 = t261;

    // 0x141fdd3ba: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4537;

    // 0x141fdd3c1: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4499;

    // 0x141fdd3cc: xor r8, r14
    r8 = t262;

    // 0x141fdd3cf: imul r8, r11
    r8 = t263;

    // 0x141fdd3dd: mov r13, rax
    r13 = v8003;

    // 0x141fdd3e0: xor r13, r14
    r13 = t264;

    // 0x141fdd3e3: imul r13, r14
    r13 = t265;

    // 0x141fdd3e7: mov rcx, r13
    rcx = v8082;

    // 0x141fdd3ea: shr rcx, 0x3c
    rcx = t266;

    // 0x141fdd3ee: mov r11, r13
    r11 = v8082;

    // 0x141fdd3f1: shr r11, 0x20
    r11 = t267;

    // 0x141fdd3f5: shr r11, cl
    r11 = t268;

    // 0x141fdd3f8: xor r11, r13
    r11 = t269;

    // 0x141fdd3fb: imul r11, r14
    r11 = t270;

    // 0x141fdd3ff: xor r11, r8
    r11 = t271;

    // 0x141fdd40c: mov rdx, rax
    rdx = v8003;

    // 0x141fdd40f: xor rdx, r14
    rdx = t272;

    // 0x141fdd412: imul rdx, r14
    rdx = t273;

    // 0x141fdd416: mov rcx, rdx
    rcx = v8140;

    // 0x141fdd419: shr rcx, 0x3c
    rcx = t274;

    // 0x141fdd41d: mov r13, rdx
    r13 = v8140;

    // 0x141fdd420: shr r13, 0x20
    r13 = t275;

    // 0x141fdd424: shr r13, cl
    r13 = t276;

    // 0x141fdd431: xor rcx, r11
    rcx = t277;

    // 0x141fdd434: xor r13, rdx
    r13 = t278;

    // 0x141fdd437: imul r13, r14
    r13 = t279;

    // 0x141fdd43b: xor r13, r8
    r13 = t280;

    // 0x141fdd448: xor rdx, r13
    rdx = t281;

    // 0x141fdd44e: or rdx, rcx
    rdx = t282;

    // 0x141fdd451: sete r14b
    r14 = t283;

    // 0x141fdd45f: xor rax, rdx
    rax = t284;

    // 0x141fdd462: imul rax, rdx
    rax = t285;

    // 0x141fdd466: mov rcx, rax
    rcx = v8230;

    // 0x141fdd469: shr rcx, 0x3c
    rcx = t286;

    // 0x141fdd46d: mov r11, rax
    r11 = v8230;

    // 0x141fdd470: shr r11, 0x20
    r11 = t287;

    // 0x141fdd474: shr r11, cl
    r11 = t288;

    // 0x141fdd477: xor r11, rax
    r11 = t289;

    // 0x141fdd47a: imul r11, rdx
    r11 = t290;

    // 0x141fdd47e: xor r11, r8
    r11 = t291;

    // 0x141fdd490: mov rax, qword ptr [rbp - 0x118]
    rax = v2904;

    // 0x141fdd497: mov r11, qword ptr [rbp - 0x80]
    r11 = v6378;

    // 0x141fdd49e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6748;

    // 0x141fdd4a6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6868;

    // 0x141fdd4ae: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6965;

    // 0x141fdd4b9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7623;

    // 0x141fdd4cb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7749;

    // 0x141fdd4d6: mov r15, rax
    r15 = v8294;

    // 0x141fdd4d9: sete cl
    rcx = t292;

    // 0x141fdd4dc: and ecx, r14d
    rcx = t293;

    // 0x141fdd4df: imul rcx, qword ptr [rbp - 0x58]
    rcx = t294;

    // 0x141fdd4e4: sub rsi, rbx
    rsi = t295;

    // 0x141fdd4e7: sub rsi, r10
    rsi = t296;

    // 0x141fdd4ea: add rsi, r12
    rsi = t297;

    // 0x141fdd4ed: add rsi, rcx
    rsi = t298;

    // 0x141fdd4f5: add r9, qword ptr [rbp - 0xb8]
    r9 = t299;

    // 0x141fdd4fc: add r9, rbx
    r9 = t300;

    // 0x141fdd4ff: add r9, r10
    r9 = t301;

    // 0x141fdd50c: add rax, r9
    rax = t302;

    // 0x141fdd50f: add rax, rsi
    rax = v8463;

    // 0x141fdd523: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x141fdd547: imul rdx, qword ptr [rbp - 8]
    rdx = v8520;

    // 0x141fdd54c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3157;

    // 0x141fdd553: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3500;

    // 0x141fdd560: add rcx, qword ptr [rbp - 0x88]
    rcx = t303;

    // 0x141fdd567: sub rcx, rdx
    rcx = t304;

    // 0x141fdd56a: mov rsi, rcx
    rsi = v8560;

    // 0x141fdd577: add rcx, rsi
    rcx = t305;

    // 0x141fdd58d: mov r10, qword ptr [rbp - 0x40]
    r10 = v6183;

    // 0x141fdd595: add rdx, rcx
    rdx = v8598;

    // 0x141fdd5a6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4944;

    // 0x141fdd5ad: sub rax, rcx
    rax = t306;

    // 0x141fdd5b0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5305;

    // 0x141fdd5b7: sub rdx, rcx
    rdx = t307;

    // 0x141fdd5ba: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5169;

    // 0x141fdd5c1: imul rax, rdi
    rax = v8635;

    // 0x141fdd5c5: sub rdx, r8
    rdx = t308;

    // 0x141fdd5c8: sub rdx, rax
    rdx = t309;

    // 0x141fdd5d5: add rcx, rdx
    rcx = t310;

    // 0x141fdd5d8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6300;

    // 0x141fdd5df: add rdx, r8
    rdx = t311;

    // 0x141fdd5e2: add rdx, rax
    rdx = t312;

    // 0x141fdd5ef: add rax, rdx
    rax = t313;

    // 0x141fdd5f2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5274;

    // 0x141fdd5fd: add rax, rcx
    rax = v8705;

    // 0x141fdd611: imul rax, rdi
    rax = v8738;

    // 0x141fdd61f: imul rdi, rcx
    rdi = v8744;

    // 0x141fdd634: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5683;

    // 0x141fdd638: or rsi, qword ptr [rbp - 0x20]
    rsi = t314;

    // 0x141fdd63c: sub rdi, rcx
    rdi = v8746;

    // 0x141fdd64c: imul rdx, rsi
    rdx = t315;

    // 0x141fdd650: sub rdi, rdx
    rdi = t316;

    // 0x141fdd65d: add rsi, rdi
    rsi = t317;

    // 0x141fdd665: sub rdi, rsi
    rdi = v8795;

    // 0x141fdd668: mov r9, rdi
    r9 = v8817;

    // 0x141fdd675: add rdi, r9
    rdi = t318;

    // 0x141fdd67f: add rax, rcx
    rax = v8841;

    // 0x141fdd682: add rax, rdx
    rax = t319;

    // 0x141fdd685: add rax, rsi
    rax = v8857;

    // 0x141fdd688: add rax, rdi
    rax = v8865;

    // 0x141fdd695: add rcx, rax
    rcx = t320;

    // 0x141fdd698: add rcx, r11
    rcx = t321;

    // 0x141fdd69b: mov r12, r15
    r12 = v8385;

    // 0x141fdd6a5: pop rbp
    rbp = v2057;

    // 0x14044a86d: mov rsp, r12
    rsp = v8899;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8309;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8322;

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
    r9 = v8335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8348;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7689;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8372;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8471;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044a87d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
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
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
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
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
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
    *(uint8_t*)0x7fff001feecf = t343;
    *(uint8_t*)0x7fff001feece = t344;
    *(uint8_t*)0x7fff001feecd = t345;
    *(uint8_t*)0x7fff001feecc = t346;
    *(uint8_t*)0x7fff001feecb = t347;
    *(uint8_t*)0x7fff001feeca = t348;
    *(uint8_t*)0x7fff001feec9 = t349;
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
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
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
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t364;
    *(uint8_t*)0x7fff001fef3e = t365;
    *(uint8_t*)0x7fff001fef3d = t366;
    *(uint8_t*)0x7fff001fef3c = t367;
    *(uint8_t*)0x7fff001fef3b = t368;
    *(uint8_t*)0x7fff001fef3a = t369;
    *(uint8_t*)0x7fff001fef39 = t370;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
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
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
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
    *(uint8_t*)0x7fff001fef97 = t385;
    *(uint8_t*)0x7fff001fef96 = t386;
    *(uint8_t*)0x7fff001fef95 = t387;
    *(uint8_t*)0x7fff001fef94 = t388;
    *(uint8_t*)0x7fff001fef93 = t389;
    *(uint8_t*)0x7fff001fef92 = t390;
    *(uint8_t*)0x7fff001fef91 = t391;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t392;
    *(uint8_t*)0x7fff001fef9e = t393;
    *(uint8_t*)0x7fff001fef9d = t394;
    *(uint8_t*)0x7fff001fef9c = t395;
    *(uint8_t*)0x7fff001fef9b = t396;
    *(uint8_t*)0x7fff001fef9a = t397;
    *(uint8_t*)0x7fff001fef99 = t398;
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
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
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

    // 0x1403a5b21: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a8c67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a8c78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fdc2d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fdc30b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xec074faf11459c3d;

    // 0x141fdc321: cmp r9, rax
    *(bytes<0>*)<sym> = 0xec074faf11459c3e;

    // 0x141fdc334: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2f1fd5675b100cbe;

    // 0x141fdc33e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2855;

    // 0x141fdc34c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2f1fd5675b100cbd;

    // 0x141fdc358: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x141fdc3da: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t406;
    *(uint8_t*)0x7fff001fedce = t407;
    *(uint8_t*)0x7fff001fedcd = t408;
    *(uint8_t*)0x7fff001fedcc = t409;
    *(uint8_t*)0x7fff001fedcb = t410;
    *(uint8_t*)0x7fff001fedca = t411;
    *(uint8_t*)0x7fff001fedc9 = t412;
    *(uint64_t*)0x7fff001fedc8 = v3034;

    // 0x141fdc3fb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t413;
    *(uint8_t*)0x7fff001fed86 = t414;
    *(uint8_t*)0x7fff001fed85 = t415;
    *(uint8_t*)0x7fff001fed84 = t416;
    *(uint8_t*)0x7fff001fed83 = t417;
    *(uint8_t*)0x7fff001fed82 = t418;
    *(uint8_t*)0x7fff001fed81 = t419;
    *(uint64_t*)0x7fff001fed80 = v3059;

    // 0x141fdc408: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3086;

    // 0x141fdc425: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7d903e017c412a0e;

    // 0x141fdc428: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xcf;
    *(uint8_t*)0x7fff001fedfe = 0x17;
    *(uint8_t*)0x7fff001fedfd = 0x94;
    *(uint8_t*)0x7fff001fedfc = 0x95;
    *(uint8_t*)0x7fff001fedfb = 0xf;
    *(uint8_t*)0x7fff001fedfa = 0x2c;
    *(uint8_t*)0x7fff001fedf9 = 0x70;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x141fdc432: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3142;

    // 0x141fdc443: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3161;

    // 0x141fdc46e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3157;

    // 0x141fdc4c5: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3349;

    // 0x141fdc515: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fdc51f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x52ce03a9;

    // 0x141fdc526: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2904;

    // 0x141fdc530: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xef;
    *(uint8_t*)0x7fff001fed46 = 0x66;
    *(uint8_t*)0x7fff001fed45 = 0x75;
    *(uint8_t*)0x7fff001fed44 = 0x77;
    *(uint8_t*)0x7fff001fed43 = 0x99;
    *(uint8_t*)0x7fff001fed42 = 0x79;
    *(uint8_t*)0x7fff001fed41 = 0x6;
    *(uint64_t*)0x7fff001fed40 = v3500;

    // 0x141fdc53b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v3513;

    // 0x141fdc543: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t427;
    *(uint8_t*)0x7fff001fedd6 = t428;
    *(uint8_t*)0x7fff001fedd5 = t429;
    *(uint8_t*)0x7fff001fedd4 = t430;
    *(uint8_t*)0x7fff001fedd3 = t431;
    *(uint8_t*)0x7fff001fedd2 = t432;
    *(uint8_t*)0x7fff001fedd1 = t433;
    *(uint64_t*)0x7fff001fedd0 = v3526;

    // 0x141fdc54b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t434;
    *(uint8_t*)0x7fff001fede6 = t435;
    *(uint8_t*)0x7fff001fede5 = t436;
    *(uint8_t*)0x7fff001fede4 = t437;
    *(uint8_t*)0x7fff001fede3 = t438;
    *(uint8_t*)0x7fff001fede2 = t439;
    *(uint8_t*)0x7fff001fede1 = t440;
    *(uint64_t*)0x7fff001fede0 = v3539;

    // 0x141fdc55d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t441;
    *(uint8_t*)0x7fff001fed4e = t442;
    *(uint8_t*)0x7fff001fed4d = t443;
    *(uint8_t*)0x7fff001fed4c = t444;
    *(uint8_t*)0x7fff001fed4b = t445;
    *(uint8_t*)0x7fff001fed4a = t446;
    *(uint8_t*)0x7fff001fed49 = t447;
    *(uint64_t*)0x7fff001fed48 = v3554;

    // 0x141fdc56b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v3567;

    // 0x141fdc576: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t455;
    *(uint8_t*)0x7fff001fee0e = t456;
    *(uint8_t*)0x7fff001fee0d = t457;
    *(uint8_t*)0x7fff001fee0c = t458;
    *(uint8_t*)0x7fff001fee0b = t459;
    *(uint8_t*)0x7fff001fee0a = t460;
    *(uint8_t*)0x7fff001fee09 = t461;
    *(uint64_t*)0x7fff001fee08 = v3580;

    // 0x141fdc581: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t462;
    *(uint8_t*)0x7fff001fed26 = t463;
    *(uint8_t*)0x7fff001fed25 = t464;
    *(uint8_t*)0x7fff001fed24 = t465;
    *(uint8_t*)0x7fff001fed23 = t466;
    *(uint8_t*)0x7fff001fed22 = t467;
    *(uint8_t*)0x7fff001fed21 = t468;
    *(uint64_t*)0x7fff001fed20 = v3593;

    // 0x141fdc592: mov dword ptr [rcx + rdx], esi
    *(uint8_t*)0x7fff001ff02b = t459;
    *(uint8_t*)0x7fff001ff02a = t460;
    *(uint8_t*)0x7fff001ff029 = t461;
    *(uint8_t*)0x7fff001ff028 = t469;
    *(uint32_t*)0x7fff001ff028 = t470;

    // 0x141fdc63a: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xffffec505e800000;

    // 0x141fdc641: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xffffe59d7b800000;

    // 0x141fdc64e: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xfffffffd31de3f5f;

    // 0x141fdc673: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3552;

    // 0x141fdc71b: cmp rbx, rsi
    *(bytes<0>*)<sym> = v3965;

    // 0x141fdc721: cmp r9, rsi
    *(bytes<0>*)<sym> = v4007;

    // 0x141fdc747: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fdc750: cmp r15, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fdc764: mov dword ptr [rax + r12], ecx
    *(uint8_t*)0x7fff001ff023 = t471;
    *(uint8_t*)0x7fff001ff022 = t472;
    *(uint8_t*)0x7fff001ff021 = t473;
    *(uint8_t*)0x7fff001ff020 = t474;
    *(uint32_t*)0x7fff001ff020 = t475;

    // 0x141fdc776: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4271;

    // 0x141fdc7c2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4356;

    // 0x141fdc7fb: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4420;

    // 0x141fdc869: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0xb8;
    *(uint8_t*)0x7fff001fed2e = 0x5;
    *(uint8_t*)0x7fff001fed2d = 0x6;
    *(uint8_t*)0x7fff001fed2c = 0xed;
    *(uint8_t*)0x7fff001fed2b = 0x46;
    *(uint8_t*)0x7fff001fed2a = 0x26;
    *(uint8_t*)0x7fff001fed29 = 0x3c;
    *(uint64_t*)0x7fff001fed28 = v4537;

    // 0x141fdc8f2: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t476;
    *(uint8_t*)0x7fff001fed5e = t477;
    *(uint8_t*)0x7fff001fed5d = t478;
    *(uint8_t*)0x7fff001fed5c = t479;
    *(uint8_t*)0x7fff001fed5b = t480;
    *(uint8_t*)0x7fff001fed5a = t481;
    *(uint8_t*)0x7fff001fed59 = t482;
    *(uint64_t*)0x7fff001fed58 = v4499;

    // 0x141fdc947: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t483;
    *(uint8_t*)0x7fff001fedde = t484;
    *(uint8_t*)0x7fff001feddd = t485;
    *(uint8_t*)0x7fff001feddc = t486;
    *(uint8_t*)0x7fff001feddb = t487;
    *(uint8_t*)0x7fff001fedda = t488;
    *(uint8_t*)0x7fff001fedd9 = t489;
    *(uint64_t*)0x7fff001fedd8 = v4791;

    // 0x141fdc98c: cmp r9, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x141fdc997: and ecx, eax
    *(bytes<0>*)<sym> = t491;

    // 0x141fdca89: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5169;

    // 0x141fdca9a: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t492;
    *(uint8_t*)0x7fff001fed66 = t493;
    *(uint8_t*)0x7fff001fed65 = t494;
    *(uint8_t*)0x7fff001fed64 = t495;
    *(uint8_t*)0x7fff001fed63 = t496;
    *(uint8_t*)0x7fff001fed62 = t497;
    *(uint8_t*)0x7fff001fed61 = t498;
    *(uint64_t*)0x7fff001fed60 = v4944;

    // 0x141fdcae0: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5274;

    // 0x141fdcaf1: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xa2;
    *(uint8_t*)0x7fff001fed36 = 0xe3;
    *(uint8_t*)0x7fff001fed35 = 0xef;
    *(uint8_t*)0x7fff001fed34 = 0xf2;
    *(uint8_t*)0x7fff001fed33 = 0xbb;
    *(uint8_t*)0x7fff001fed32 = 0x95;
    *(uint8_t*)0x7fff001fed31 = 0x39;
    *(uint64_t*)0x7fff001fed30 = v5305;

    // 0x141fdcbfd: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5608;

    // 0x141fdcc20: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5654;

    // 0x141fdcc33: and eax, edi
    *(bytes<0>*)<sym> = t499;

    // 0x141fdcc38: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t500;
    *(uint8_t*)0x7fff001fee1e = t501;
    *(uint8_t*)0x7fff001fee1d = t502;
    *(uint8_t*)0x7fff001fee1c = t503;
    *(uint8_t*)0x7fff001fee1b = t504;
    *(uint8_t*)0x7fff001fee1a = t505;
    *(uint8_t*)0x7fff001fee19 = t506;
    *(uint64_t*)0x7fff001fee18 = v5683;

    // 0x141fdcc6b: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t507;
    *(uint8_t*)0x7fff001fed3e = t508;
    *(uint8_t*)0x7fff001fed3d = t509;
    *(uint8_t*)0x7fff001fed3c = t510;
    *(uint8_t*)0x7fff001fed3b = t511;
    *(uint8_t*)0x7fff001fed3a = t512;
    *(uint8_t*)0x7fff001fed39 = t513;
    *(uint64_t*)0x7fff001fed38 = v5636;

    // 0x141fdcc8d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t514;
    *(uint8_t*)0x7fff001fedbe = t515;
    *(uint8_t*)0x7fff001fedbd = t516;
    *(uint8_t*)0x7fff001fedbc = t517;
    *(uint8_t*)0x7fff001fedbb = t518;
    *(uint8_t*)0x7fff001fedba = t519;
    *(uint8_t*)0x7fff001fedb9 = t520;
    *(uint64_t*)0x7fff001fedb8 = v5802;

    // 0x141fdcd59: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6033;

    // 0x141fdcd75: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6061;

    // 0x141fdcdbc: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x5c;
    *(uint8_t*)0x7fff001ff00e = 0x86;
    *(uint8_t*)0x7fff001ff00d = 0xb8;
    *(uint8_t*)0x7fff001ff00c = 0x6a;
    *(uint8_t*)0x7fff001ff00b = 0xca;
    *(uint8_t*)0x7fff001ff00a = 0x57;
    *(uint8_t*)0x7fff001ff009 = 0xdb;
    *(uint64_t*)0x7fff001ff008 = v6122;

    // 0x141fdcdd6: cmp r13, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x141fdce15: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t522;
    *(uint8_t*)0x7fff001fedae = t523;
    *(uint8_t*)0x7fff001fedad = t524;
    *(uint8_t*)0x7fff001fedac = t525;
    *(uint8_t*)0x7fff001fedab = t526;
    *(uint8_t*)0x7fff001fedaa = t527;
    *(uint8_t*)0x7fff001feda9 = t528;
    *(uint64_t*)0x7fff001feda8 = v6234;

    // 0x141fdce4d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t529;
    *(uint8_t*)0x7fff001feda6 = t530;
    *(uint8_t*)0x7fff001feda5 = t531;
    *(uint8_t*)0x7fff001feda4 = t532;
    *(uint8_t*)0x7fff001feda3 = t533;
    *(uint8_t*)0x7fff001feda2 = t534;
    *(uint8_t*)0x7fff001feda1 = t535;
    *(uint64_t*)0x7fff001feda0 = v6300;

    // 0x141fdce76: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6183;

    // 0x141fdce7d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t536;
    *(uint8_t*)0x7fff001fedb6 = t537;
    *(uint8_t*)0x7fff001fedb5 = t538;
    *(uint8_t*)0x7fff001fedb4 = t539;
    *(uint8_t*)0x7fff001fedb3 = t540;
    *(uint8_t*)0x7fff001fedb2 = t541;
    *(uint8_t*)0x7fff001fedb1 = t542;
    *(uint64_t*)0x7fff001fedb0 = v6378;

    // 0x141fdceaa: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6418;

    // 0x141fdcf01: mov r8d, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x141fdcf04: and r8d, 0xcb94d057
    *(bytes<0>*)<sym> = t544;

    // 0x141fdcf51: and r10d, 0x9951bc1
    *(bytes<0>*)<sym> = t545;

    // 0x141fdcf58: cmp r9, r8
    *(bytes<0>*)<sym> = t546;

    // 0x141fdcf5b: adc r12d, 0
    *(bytes<0>*)<sym> = t547;

    // 0x141fdcf62: cmp r9, rdi
    *(bytes<0>*)<sym> = t548;

    // 0x141fdcf65: sbb r12d, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x141fdcf68: add r12d, 0x4ca8de0
    *(bytes<0>*)<sym> = t550;

    // 0x141fdcf76: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t551;
    *(uint8_t*)0x7fff001fedbe = t552;
    *(uint8_t*)0x7fff001fedbd = t553;
    *(uint8_t*)0x7fff001fedbc = t554;
    *(uint8_t*)0x7fff001fedbb = t555;
    *(uint8_t*)0x7fff001fedba = t556;
    *(uint8_t*)0x7fff001fedb9 = t557;
    *(uint64_t*)0x7fff001fedb8 = v6667;

    // 0x141fdcf8c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6566;

    // 0x141fdcf97: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t558;
    *(uint8_t*)0x7fff001fede6 = t559;
    *(uint8_t*)0x7fff001fede5 = t560;
    *(uint8_t*)0x7fff001fede4 = t561;
    *(uint8_t*)0x7fff001fede3 = t562;
    *(uint8_t*)0x7fff001fede2 = t563;
    *(uint8_t*)0x7fff001fede1 = t564;
    *(uint64_t*)0x7fff001fede0 = v6748;

    // 0x141fdcffd: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t565;
    *(uint8_t*)0x7fff001fedd6 = t566;
    *(uint8_t*)0x7fff001fedd5 = t567;
    *(uint8_t*)0x7fff001fedd4 = t568;
    *(uint8_t*)0x7fff001fedd3 = t569;
    *(uint8_t*)0x7fff001fedd2 = t570;
    *(uint8_t*)0x7fff001fedd1 = t571;
    *(uint64_t*)0x7fff001fedd0 = v6868;

    // 0x141fdd057: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t572;
    *(uint8_t*)0x7fff001fedce = t573;
    *(uint8_t*)0x7fff001fedcd = t574;
    *(uint8_t*)0x7fff001fedcc = t575;
    *(uint8_t*)0x7fff001fedcb = t576;
    *(uint8_t*)0x7fff001fedca = t577;
    *(uint8_t*)0x7fff001fedc9 = t578;
    *(uint64_t*)0x7fff001fedc8 = v6965;

    // 0x141fdd093: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xef;
    *(uint8_t*)0x7fff001fedc6 = 0xae;
    *(uint8_t*)0x7fff001fedc5 = 0x2d;
    *(uint8_t*)0x7fff001fedc4 = 0xf0;
    *(uint8_t*)0x7fff001fedc3 = 0x7c;
    *(uint8_t*)0x7fff001fedc2 = 0x45;
    *(uint8_t*)0x7fff001fedc1 = 0xf8;
    *(uint64_t*)0x7fff001fedc0 = v7026;

    // 0x141fdd135: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t579;
    *(uint8_t*)0x7fff001fed9e = t580;
    *(uint8_t*)0x7fff001fed9d = t581;
    *(uint8_t*)0x7fff001fed9c = t582;
    *(uint8_t*)0x7fff001fed9b = t583;
    *(uint8_t*)0x7fff001fed9a = t584;
    *(uint8_t*)0x7fff001fed99 = t585;
    *(uint64_t*)0x7fff001fed98 = v7235;

    // 0x141fdd172: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t586;
    *(uint8_t*)0x7fff001fed8e = t587;
    *(uint8_t*)0x7fff001fed8d = t588;
    *(uint8_t*)0x7fff001fed8c = t589;
    *(uint8_t*)0x7fff001fed8b = t590;
    *(uint8_t*)0x7fff001fed8a = t591;
    *(uint8_t*)0x7fff001fed89 = t592;
    *(uint64_t*)0x7fff001fed88 = v7309;

    // 0x141fdd185: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7338;

    // 0x141fdd1a0: cmp rbx, rcx
    *(bytes<0>*)<sym> = v7142;

    // 0x141fdd1bc: mov byte ptr [rbx + r13], r11b
    *(uint8_t*)0x7fff001fed10 = t593;
    *(uint8_t*)0x7fff001fed10 = t593;

    // 0x141fdd1c0: cmp rdi, rcx
    *(bytes<0>*)<sym> = v7302;

    // 0x141fdd1cf: cmp r8, r15
    *(bytes<0>*)<sym> = t594;

    // 0x141fdd1d2: adc r14d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x141fdd1d8: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t596;
    *(uint8_t*)0x7fff001fed96 = t597;
    *(uint8_t*)0x7fff001fed95 = t598;
    *(uint8_t*)0x7fff001fed94 = t599;
    *(uint8_t*)0x7fff001fed93 = t600;
    *(uint8_t*)0x7fff001fed92 = t601;
    *(uint8_t*)0x7fff001fed91 = t602;
    *(uint64_t*)0x7fff001fed90 = v7451;

    // 0x141fdd1ef: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fdd247: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t603;
    *(uint8_t*)0x7fff001fee06 = t604;
    *(uint8_t*)0x7fff001fee05 = t605;
    *(uint8_t*)0x7fff001fee04 = t606;
    *(uint8_t*)0x7fff001fee03 = t607;
    *(uint8_t*)0x7fff001fee02 = t608;
    *(uint8_t*)0x7fff001fee01 = t609;
    *(uint64_t*)0x7fff001fee00 = v7623;

    // 0x141fdd2b8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t610;
    *(uint8_t*)0x7fff001fee0e = t611;
    *(uint8_t*)0x7fff001fee0d = t612;
    *(uint8_t*)0x7fff001fee0c = t613;
    *(uint8_t*)0x7fff001fee0b = t614;
    *(uint8_t*)0x7fff001fee0a = t615;
    *(uint8_t*)0x7fff001fee09 = t616;
    *(uint64_t*)0x7fff001fee08 = v7749;

    // 0x141fdd2d9: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xf8;
    *(uint8_t*)0x7fff001fed7e = 0x70;
    *(uint8_t*)0x7fff001fed7d = 0x66;
    *(uint8_t*)0x7fff001fed7c = 0x33;
    *(uint8_t*)0x7fff001fed7b = 0x6e;
    *(uint8_t*)0x7fff001fed7a = 0x82;
    *(uint8_t*)0x7fff001fed79 = 0x8a;
    *(uint64_t*)0x7fff001fed78 = v7768;

    // 0x141fdd31b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t617;
    *(uint8_t*)0x7fff001fedde = t618;
    *(uint8_t*)0x7fff001feddd = t619;
    *(uint8_t*)0x7fff001feddc = t620;
    *(uint8_t*)0x7fff001feddb = t621;
    *(uint8_t*)0x7fff001fedda = t622;
    *(uint8_t*)0x7fff001fedd9 = t623;
    *(uint64_t*)0x7fff001fedd8 = v7845;

    // 0x141fdd35b: mov ebx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t624;

    // 0x141fdd376: cmp rdx, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x141fdd379: adc eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t626;

    // 0x141fdd3c8: mov byte ptr [rcx + rdx], r13b
    *(uint8_t*)0x7fff001fed10 = t627;
    *(uint8_t*)0x7fff001fed10 = t627;

    // 0x141fdd48d: cmp r11, rax
    *(bytes<0>*)<sym> = t628;

    // 0x141fdd49b: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t629;
    *(uint8_t*)0x7fff001fee46 = t630;
    *(uint8_t*)0x7fff001fee45 = t631;
    *(uint8_t*)0x7fff001fee44 = t632;
    *(uint8_t*)0x7fff001fee43 = t633;
    *(uint8_t*)0x7fff001fee42 = t634;
    *(uint8_t*)0x7fff001fee41 = t635;
    *(uint64_t*)0x7fff001fee40 = v8296;

    // 0x141fdd4a2: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t640;
    *(uint8_t*)0x7fff001fee4a = t641;
    *(uint8_t*)0x7fff001fee49 = t642;
    *(uint64_t*)0x7fff001fee48 = v8309;

    // 0x141fdd4aa: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t643;
    *(uint8_t*)0x7fff001fee76 = t644;
    *(uint8_t*)0x7fff001fee75 = t645;
    *(uint8_t*)0x7fff001fee74 = t646;
    *(uint8_t*)0x7fff001fee73 = t647;
    *(uint8_t*)0x7fff001fee72 = t648;
    *(uint8_t*)0x7fff001fee71 = t649;
    *(uint64_t*)0x7fff001fee70 = v8322;

    // 0x141fdd4b2: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t650;
    *(uint8_t*)0x7fff001fef2e = t651;
    *(uint8_t*)0x7fff001fef2d = t652;
    *(uint8_t*)0x7fff001fef2c = t653;
    *(uint8_t*)0x7fff001fef2b = t654;
    *(uint8_t*)0x7fff001fef2a = t655;
    *(uint8_t*)0x7fff001fef29 = t656;
    *(uint64_t*)0x7fff001fef28 = v8335;

    // 0x141fdd4bd: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t657;
    *(uint8_t*)0x7fff001fef36 = t658;
    *(uint8_t*)0x7fff001fef35 = t659;
    *(uint8_t*)0x7fff001fef34 = t660;
    *(uint8_t*)0x7fff001fef33 = t661;
    *(uint8_t*)0x7fff001fef32 = t662;
    *(uint8_t*)0x7fff001fef31 = t663;
    *(uint64_t*)0x7fff001fef30 = v8348;

    // 0x141fdd4c4: mov qword ptr [rax + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t664;
    *(uint8_t*)0x7fff001fef66 = t665;
    *(uint8_t*)0x7fff001fef65 = t666;
    *(uint8_t*)0x7fff001fef64 = t667;
    *(uint8_t*)0x7fff001fef63 = t668;
    *(uint8_t*)0x7fff001fef62 = t669;
    *(uint8_t*)0x7fff001fef61 = t670;
    *(uint64_t*)0x7fff001fef60 = v7689;

    // 0x141fdd4cf: mov qword ptr [rax + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t671;
    *(uint8_t*)0x7fff001fef9e = t672;
    *(uint8_t*)0x7fff001fef9d = t673;
    *(uint8_t*)0x7fff001fef9c = t674;
    *(uint8_t*)0x7fff001fef9b = t675;
    *(uint8_t*)0x7fff001fef9a = t676;
    *(uint8_t*)0x7fff001fef99 = t677;
    *(uint64_t*)0x7fff001fef98 = v8372;

    // 0x141fdd4dc: and ecx, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x141fdd512: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t679;
    *(uint8_t*)0x7fff001fefb6 = t680;
    *(uint8_t*)0x7fff001fefb5 = t681;
    *(uint8_t*)0x7fff001fefb4 = t682;
    *(uint8_t*)0x7fff001fefb3 = t683;
    *(uint8_t*)0x7fff001fefb2 = t684;
    *(uint8_t*)0x7fff001fefb1 = t685;
    *(uint64_t*)0x7fff001fefb0 = v8471;

    // 0x141fdd598: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x5b;
    *(uint8_t*)0x7fff001fefde = 0xf0;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0xfb;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x31;
    *(uint8_t*)0x7fff001fefd9 = 0x1;
    *(uint64_t*)0x7fff001fefd8 = v8612;

    // 0x141fdd600: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t686;
    *(uint8_t*)0x7fff001fefe6 = t687;
    *(uint8_t*)0x7fff001fefe5 = t688;
    *(uint8_t*)0x7fff001fefe4 = t689;
    *(uint8_t*)0x7fff001fefe3 = t690;
    *(uint8_t*)0x7fff001fefe2 = t691;
    *(uint8_t*)0x7fff001fefe1 = t692;
    *(uint64_t*)0x7fff001fefe0 = v8719;

    // 0x14044a870: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14044a875;

    // 0x14044a87d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14044a881;

    // 0x5c86b86aca57dba8: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t693;
    *(uint8_t*)0x5c86b86aca57dba8 = t693;

    // 0x5c86b86aca57dbaa: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t694;
    *(uint8_t*)0x5c86b86aca57dba8 = t694;

    // 0x5c86b86aca57dbac: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t695;
    *(uint8_t*)0x5c86b86aca57dba8 = t695;

    // 0x5c86b86aca57dbae: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t696;
    *(uint8_t*)0x5c86b86aca57dba8 = t696;

    // 0x5c86b86aca57dbb0: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t697;
    *(uint8_t*)0x5c86b86aca57dba8 = t697;

    // 0x5c86b86aca57dbb2: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t698;
    *(uint8_t*)0x5c86b86aca57dba8 = t698;

    // 0x5c86b86aca57dbb4: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t699;
    *(uint8_t*)0x5c86b86aca57dba8 = t699;

    // 0x5c86b86aca57dbb6: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t700;
    *(uint8_t*)0x5c86b86aca57dba8 = t700;

    // 0x5c86b86aca57dbb8: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t701;
    *(uint8_t*)0x5c86b86aca57dba8 = t701;

    // 0x5c86b86aca57dbba: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t702;
    *(uint8_t*)0x5c86b86aca57dba8 = t702;

    // 0x5c86b86aca57dbbc: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t703;
    *(uint8_t*)0x5c86b86aca57dba8 = t703;

    // 0x5c86b86aca57dbbe: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t704;
    *(uint8_t*)0x5c86b86aca57dba8 = t704;

    // 0x5c86b86aca57dbc0: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t705;
    *(uint8_t*)0x5c86b86aca57dba8 = t705;

    // 0x5c86b86aca57dbc2: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t706;
    *(uint8_t*)0x5c86b86aca57dba8 = t706;

    // 0x5c86b86aca57dbc4: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t707;
    *(uint8_t*)0x5c86b86aca57dba8 = t707;

    // 0x5c86b86aca57dbc6: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t708;
    *(uint8_t*)0x5c86b86aca57dba8 = t708;

    // 0x5c86b86aca57dbc8: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t709;
    *(uint8_t*)0x5c86b86aca57dba8 = t709;

    // 0x5c86b86aca57dbca: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t710;
    *(uint8_t*)0x5c86b86aca57dba8 = t710;

    // 0x5c86b86aca57dbcc: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t711;
    *(uint8_t*)0x5c86b86aca57dba8 = t711;

    // 0x5c86b86aca57dbce: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t712;
    *(uint8_t*)0x5c86b86aca57dba8 = t712;

    // 0x5c86b86aca57dbd0: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t713;
    *(uint8_t*)0x5c86b86aca57dba8 = t713;

    // 0x5c86b86aca57dbd2: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t714;
    *(uint8_t*)0x5c86b86aca57dba8 = t714;

    // 0x5c86b86aca57dbd4: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t715;
    *(uint8_t*)0x5c86b86aca57dba8 = t715;

    // 0x5c86b86aca57dbd6: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t716;
    *(uint8_t*)0x5c86b86aca57dba8 = t716;

    // 0x5c86b86aca57dbd8: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t717;
    *(uint8_t*)0x5c86b86aca57dba8 = t717;

    // 0x5c86b86aca57dbda: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t718;
    *(uint8_t*)0x5c86b86aca57dba8 = t718;

    // 0x5c86b86aca57dbdc: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t719;
    *(uint8_t*)0x5c86b86aca57dba8 = t719;

    // 0x5c86b86aca57dbde: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t720;
    *(uint8_t*)0x5c86b86aca57dba8 = t720;

    // 0x5c86b86aca57dbe0: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t721;
    *(uint8_t*)0x5c86b86aca57dba8 = t721;

    // 0x5c86b86aca57dbe2: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t722;
    *(uint8_t*)0x5c86b86aca57dba8 = t722;

    // 0x5c86b86aca57dbe4: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t723;
    *(uint8_t*)0x5c86b86aca57dba8 = t723;

    // 0x5c86b86aca57dbe6: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t724;
    *(uint8_t*)0x5c86b86aca57dba8 = t724;

    // 0x5c86b86aca57dbe8: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t725;
    *(uint8_t*)0x5c86b86aca57dba8 = t725;

    // 0x5c86b86aca57dbea: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t726;
    *(uint8_t*)0x5c86b86aca57dba8 = t726;

    // 0x5c86b86aca57dbec: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t727;
    *(uint8_t*)0x5c86b86aca57dba8 = t727;

    // 0x5c86b86aca57dbee: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t728;
    *(uint8_t*)0x5c86b86aca57dba8 = t728;

    // 0x5c86b86aca57dbf0: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t729;
    *(uint8_t*)0x5c86b86aca57dba8 = t729;

    // 0x5c86b86aca57dbf2: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t730;
    *(uint8_t*)0x5c86b86aca57dba8 = t730;

    // 0x5c86b86aca57dbf4: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t731;
    *(uint8_t*)0x5c86b86aca57dba8 = t731;

    // 0x5c86b86aca57dbf6: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t732;
    *(uint8_t*)0x5c86b86aca57dba8 = t732;

    // 0x5c86b86aca57dbf8: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t733;
    *(uint8_t*)0x5c86b86aca57dba8 = t733;

    // 0x5c86b86aca57dbfa: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t734;
    *(uint8_t*)0x5c86b86aca57dba8 = t734;

    // 0x5c86b86aca57dbfc: add byte ptr [rax], al
    *(uint8_t*)0x5c86b86aca57dba8 = t735;
    *(uint8_t*)0x5c86b86aca57dba8 = t735;
```
