# Devirtualized pseudocode — chain driver_140406680

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140406680` |
| seed | `0x43afaf5a6bf9f054` |
| insns_emulated | `3903` |
| expected_insns | `1276` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df8589` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1206 |
| raw mem_writes | 6412 |
| stmts after lifting | 2572 |
| constant-only writes before fold | 1325 |
| constant-only writes after fold  | 1325 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 770 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140331e30
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df858b
```

## CSE common sub-expressions

```
    t1 = (v4553 ^ v4549)
    t2 = (v4555 * v4549)
    t3 = (v4566 >> 0x3c)
    t4 = (v4575 >> 0x20)
    t5 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
    t6 = (v4584 ^ v4562)
    t7 = (v4600 ^ v4598)
    t8 = (v4604 * v4598)
    t9 = (v4615 >> 0x3c)
   t10 = (v4624 >> 0x20)
   t11 = (v4626 >> (zext<64>(extract<7:0>(v4617)) & 0x3f))
   t12 = (v4591 * v4549)
   t13 = (v4633 ^ v4611)
   t14 = (v4644 * v4598)
   t15 = (v4657 ^ v4655)
   t16 = (v4659 * v4655)
   t17 = (v4670 >> 0x3c)
   t18 = (v4679 >> 0x20)
   t19 = (v4681 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t20 = (v4688 ^ v4666)
   t21 = (v4695 * v4655)
   t22 = (v4702 ^ v4640)
   t23 = (v4713 ^ v4706)
   t24 = (v4737 ^ v4735)
   t25 = (v4741 * v4735)
   t26 = (v4752 >> 0x3c)
   t27 = (v4761 >> 0x20)
   t28 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
   t29 = (v4770 ^ v4748)
   t30 = (v4777 * v4735)
   t31 = (v4784 ^ v4640)
   t32 = (v4795 ^ v4788)
   t33 = (v4651 ^ v4640)
   t34 = (v4874 + v4856)
   t35 = (v4797 | v4722)
   t36 = concat(0x0, ((v4896 == 1) ? 0x1 : 0x0))
   t37 = (v4902 ^ v4900)
   t38 = (v4904 * v4900)
   t39 = (v4915 >> 0x3c)
   t40 = (v4924 >> 0x20)
   t41 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t42 = (v4933 ^ v4911)
   t43 = (v4940 * v4900)
   t44 = (v4947 ^ v4640)
   t45 = (v4958 ^ v4951)
   t46 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5044)
   t48 = (v4876 * v5045)
   t49 = (v5310 - v5284)
   t50 = (v5447 - v5439)
   t51 = (v5457 + v5449)
   t52 = (v5475 ^ v5471)
   t53 = (v5477 * v5471)
   t54 = (v5488 >> 0x3c)
   t55 = (v5497 >> 0x20)
   t56 = (v5499 >> (zext<64>(extract<7:0>(v5490)) & 0x3f))
   t57 = (v5506 ^ v5484)
   t58 = (v5521 * v5471)
   t59 = (v5534 ^ v5532)
   t60 = (v5538 * v5532)
   t61 = (v5549 >> 0x3c)
   t62 = (v5558 >> 0x20)
   t63 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
   t64 = (v5567 ^ v5545)
   t65 = (v5574 * v5532)
   t66 = (v5528 ^ v5581)
   t67 = (v5592 ^ v5585)
   t68 = (v5616 ^ v5614)
   t69 = (v5618 * v5614)
   t70 = (v5629 >> 0x3c)
   t71 = (v5638 >> 0x20)
   t72 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
   t73 = (v5647 ^ v5625)
   t74 = (v5654 * v5614)
   t75 = (v5661 ^ v5581)
   t76 = (v5674 ^ v5672)
   t77 = (v5676 * v5672)
   t78 = (v5687 >> 0x3c)
   t79 = (v5696 >> 0x20)
   t80 = (v5698 >> (zext<64>(extract<7:0>(v5689)) & 0x3f))
   t81 = (v5712 ^ v5665)
   t82 = (v5705 ^ v5683)
   t83 = (v5734 * v5672)
   t84 = (v5741 ^ v5581)
   t85 = (v5752 ^ v5745)
   t86 = -(v5783)
   t87 = (v5793 - v5513)
   t88 = (v5822 | v5601)
   t89 = (v5824 | v5761)
   t90 = concat(extract<63:8>(v5601), ((v5836 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5840)
   t92 = (v5845 ^ v5843)
   t93 = (v5849 * v5843)
   t94 = (v5860 >> 0x3c)
   t95 = (v5869 >> 0x20)
   t96 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
   t97 = (v5878 ^ v5856)
   t98 = (v5894 ^ v5892)
   t99 = (v5896 * v5892)
  t100 = (v5907 >> 0x3c)
  t101 = (v5916 >> 0x20)
  t102 = (v5918 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
  t103 = (v5885 * v5843)
  t104 = (v5925 ^ v5903)
  t105 = (v5936 * v5892)
  t106 = (v5943 ^ v5932)
  t107 = (v5956 ^ v5954)
  t108 = (v5958 * v5954)
  t109 = (v5969 >> 0x3c)
  t110 = (v5978 >> 0x20)
  t111 = (v5980 >> (zext<64>(extract<7:0>(v5971)) & 0x3f))
  t112 = (v5994 ^ v5947)
  t113 = (v5987 ^ v5965)
  t114 = (v6016 * v5954)
  t115 = (v6023 ^ v5932)
  t116 = (v6034 ^ v6027)
  t117 = (v6069 ^ v6056)
  t118 = (v6071 * v6056)
  t119 = (v6082 >> 0x3c)
  t120 = (v6091 >> 0x20)
  t121 = (v6093 >> (zext<64>(extract<7:0>(v6084)) & 0x3f))
  t122 = (v6100 ^ v6078)
  t123 = (v6107 * v6056)
  t124 = (v6114 ^ v5932)
  t125 = (v6125 ^ v6118)
  t126 = (v6145 | v6003)
  t127 = (v6147 | v6127)
  t128 = concat(extract<63:8>(v6154), ((v6159 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v6154), (((v6159 == 1) ? 0x1 : 0x0) | ((v5836 == 1) ? 0x1 : 0x0)))
  t130 = zext<?>(v6171)
  t131 = (v6196 ^ v6194)
  t132 = (v6198 * v6194)
  t133 = (v6209 >> 0x3c)
  t134 = (v6218 >> 0x20)
  t135 = (v6220 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
  t136 = (v6227 ^ v6205)
  t137 = (v6234 * v6194)
  t138 = (v6241 ^ v5932)
  t139 = (v6273 + v6245)
  t140 = (v6275 + v6265)
  t141 = (v6322 + v6314)
  t142 = (v6638 ^ v6634)
  t143 = (v6640 * v6634)
  t144 = (v6651 >> 0x3c)
  t145 = (v6660 >> 0x20)
  t146 = (v6662 >> (zext<64>(extract<7:0>(v6653)) & 0x3f))
  t147 = (v6669 ^ v6647)
  t148 = (v6676 * v6634)
  t149 = (v6689 ^ v6687)
  t150 = (v6691 * v6687)
  t151 = (v6702 >> 0x3c)
  t152 = (v6711 >> 0x20)
  t153 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
  t154 = (v6720 ^ v6698)
  t155 = (v6727 * v6687)
  t156 = (v6683 ^ v6734)
  t157 = (v6745 ^ v6738)
  t158 = (v6756 ^ v6754)
  t159 = (v6758 * v6754)
  t160 = (v6769 >> 0x3c)
  t161 = (v6778 >> 0x20)
  t162 = (v6780 >> (zext<64>(extract<7:0>(v6771)) & 0x3f))
  t163 = (v6787 ^ v6765)
  t164 = (v6794 * v6754)
  t165 = (v6801 ^ v6734)
  t166 = (v6812 ^ v6805)
  t167 = (v6636 ^ v6821)
  t168 = (v6823 * v6821)
  t169 = (v6834 >> 0x3c)
  t170 = (v6843 >> 0x20)
  t171 = (v6845 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
  t172 = (v6814 | v6747)
  t173 = (v6852 ^ v6830)
  t174 = (v6866 * v6821)
  t175 = (v6873 ^ v6734)
  t176 = (v6884 ^ v6877)
  t177 = (v6886 | v6859)
  t178 = concat(extract<63:8>(v6859), ((v6898 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6910)
  t180 = (v6265 + v6986)
  t181 = (v7028 + v7020)
  t182 = (v5513 + v2792)
  t183 = (v7062 + v7054)
  t184 = (v7124 * v5045)
  t185 = (v7136 + v7132)
  t186 = (v7170 * v7177)
  t187 = (v7177 - v7144)
  t188 = (v7183 + v7191)
  t189 = (v7191 - v7247)
  t190 = (v7179 + v7351)
  t191 = (v7600 + v7588)
  t192 = (v7632 + v7624)
  t193 = (v7656 | v4715)
  t194 = (v7658 | v4797)
  t195 = concat(0x0, ((v7701 == 0) ? 0x1 : 0x0))
  t196 = (v7705 | v5594)
  t197 = zext<?>(v7714)
  t198 = (v7707 | v5714)
  t199 = concat(0x0, ((v7743 == 0) ? 0x1 : 0x0))
  t200 = (v7747 | v6036)
  t201 = (v7749 | v5996)
  t202 = concat(0x0, ((v7768 == 0) ? 0x1 : 0x0))
  t203 = zext<?>(v7800)
  t204 = zext<?>(v7810)
  t205 = zext<?>(v7818)
  t206 = (v7844 * v7826)
  t207 = (v7850 + v7846)
  t208 = (v7852 * v2984)
  t209 = (v8006 ^ v8002)
  t210 = (v8008 * v8002)
  t211 = (v8019 >> 0x3c)
  t212 = (v8028 >> 0x20)
  t213 = (v8030 >> (zext<64>(extract<7:0>(v8021)) & 0x3f))
  t214 = (v8037 ^ v8015)
  t215 = (v8054 * v8002)
  t216 = (v8004 ^ v8065)
  t217 = (v8067 * v8065)
  t218 = (v8078 >> 0x3c)
  t219 = (v8087 >> 0x20)
  t220 = (v8089 >> (zext<64>(extract<7:0>(v8080)) & 0x3f))
  t221 = (v8096 ^ v8074)
  t222 = (v8103 * v8065)
  t223 = (v8110 ^ v8061)
  t224 = (v8121 ^ v8114)
  t225 = (v8130 + v8123)
  t226 = (v8157 * v8142)
  t227 = (v8168 * v8164)
  t228 = (v8174 * v8176)
  t229 = (v8182 + v8170)
  t230 = (v8046 + v8186)
  t231 = (v8208 & v8206)
  t232 = (v8132 + v8142)
  t233 = (v8217 & v8206)
  t234 = (v8132 >> 0x21)
  t235 = zext<?>(v8250)
  t236 = (v8251 << 0x21)
  t237 = (v8219 - v8142)
  t238 = (v8266 + v8259)
  t239 = (v8274 * v8140)
  t240 = (v8286 + v8282)
  t241 = (v8178 + v8146)
  t242 = (v8373 * v7826)
  t243 = (v8379 + v8375)
  t244 = (v8381 * v3038)
  t245 = (v8406 * v5045)
  t246 = (v8412 * v8408)
  t247 = (v8408 * v8418)
  t248 = (v8420 + v8404)
  t249 = (v8414 - v8404)
  t250 = (v8482 ^ v8114)
  t251 = (v8491 + v8484)
  t252 = (v8501 & v8206)
  t253 = (v8142 + v8493)
  t254 = (v8510 & v8206)
  t255 = (v8493 >> 0x21)
  t256 = zext<?>(v8556)
  t257 = (v8557 << 0x21)
  t258 = (v8565 | v8518)
  t259 = (v8579 * v8572)
  t260 = (v8586 + v8432)
  t261 = (v8432 + v5333)
  t262 = (v8778 * v7826)
  t263 = (v8784 + v8780)
  t264 = (v8829 - v8827)
  t265 = (v8827 + v8811)
  t266 = (v9046 + v8831)
  t267 = (v9060 + v8839)
  t268 = (v9089 * v9091)
  t269 = (v9093 + v9097)
  t270 = (v9113 + v9105)
  t271 = (v9135 + v9127)
  t272 = (v9091 * v9149)
  t273 = (v9149 + v9155)
  t274 = (v9183 + v9175)
  t275 = (v9197 + v9097)
  t276 = (v9151 + v8879)
  t277 = (v9273 + v9265)
  t278 = (v9275 + v7076)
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
  t363 = extract<63:56>(v2910)
  t364 = extract<55:48>(v2910)
  t365 = extract<47:40>(v2910)
  t366 = extract<39:32>(v2910)
  t367 = extract<31:24>(v2910)
  t368 = extract<23:16>(v2910)
  t369 = extract<15:8>(v2910)
  t370 = extract<63:56>(v2984)
  t371 = extract<55:48>(v2984)
  t372 = extract<47:40>(v2984)
  t373 = extract<39:32>(v2984)
  t374 = extract<31:24>(v2984)
  t375 = extract<23:16>(v2984)
  t376 = extract<15:8>(v2984)
  t377 = extract<63:56>(v3012)
  t378 = extract<55:48>(v3012)
  t379 = extract<47:40>(v3012)
  t380 = extract<39:32>(v3012)
  t381 = extract<31:24>(v3012)
  t382 = extract<23:16>(v3012)
  t383 = extract<15:8>(v3012)
  t384 = extract<63:56>(v3038)
  t385 = extract<55:48>(v3038)
  t386 = extract<47:40>(v3038)
  t387 = extract<39:32>(v3038)
  t388 = extract<31:24>(v3038)
  t389 = extract<23:16>(v3038)
  t390 = extract<15:8>(v3038)
  t391 = extract<63:56>(v3064)
  t392 = extract<55:48>(v3064)
  t393 = extract<47:40>(v3064)
  t394 = extract<39:32>(v3064)
  t395 = extract<31:24>(v3064)
  t396 = extract<23:16>(v3064)
  t397 = extract<15:8>(v3064)
  t398 = extract<63:56>(v3077)
  t399 = extract<55:48>(v3077)
  t400 = extract<47:40>(v3077)
  t401 = extract<39:32>(v3077)
  t402 = extract<31:24>(v3077)
  t403 = extract<23:16>(v3077)
  t404 = extract<15:8>(v3077)
  t405 = extract<63:56>(v3090)
  t406 = extract<55:48>(v3090)
  t407 = extract<47:40>(v3090)
  t408 = extract<39:32>(v3090)
  t409 = extract<31:24>(v3090)
  t410 = extract<23:16>(v3090)
  t411 = extract<15:8>(v3090)
  t412 = extract<63:56>(v3116)
  t413 = extract<55:48>(v3116)
  t414 = extract<47:40>(v3116)
  t415 = extract<39:32>(v3116)
  t416 = extract<31:24>(v3116)
  t417 = extract<23:16>(v3116)
  t418 = extract<15:8>(v3116)
  t419 = extract<63:56>(v3010)
  t420 = extract<55:48>(v3010)
  t421 = extract<47:40>(v3010)
  t422 = extract<39:32>(v3010)
  t423 = extract<31:24>(v3010)
  t424 = extract<23:16>(v3010)
  t425 = extract<15:8>(v3010)
  t426 = extract<63:56>(v3129)
  t427 = extract<55:48>(v3129)
  t428 = extract<47:40>(v3129)
  t429 = extract<39:32>(v3129)
  t430 = extract<31:24>(v3129)
  t431 = extract<23:16>(v3129)
  t432 = extract<15:8>(v3129)
  t433 = extract<63:56>(v3567)
  t434 = extract<55:48>(v3567)
  t435 = extract<47:40>(v3567)
  t436 = extract<39:32>(v3567)
  t437 = extract<31:24>(v3567)
  t438 = extract<23:16>(v3567)
  t439 = extract<15:8>(v3567)
  t440 = extract<63:56>(v4715)
  t441 = extract<55:48>(v4715)
  t442 = extract<47:40>(v4715)
  t443 = extract<39:32>(v4715)
  t444 = extract<31:24>(v4715)
  t445 = extract<23:16>(v4715)
  t446 = extract<15:8>(v4715)
  t447 = extract<63:56>(v4797)
  t448 = extract<55:48>(v4797)
  t449 = extract<47:40>(v4797)
  t450 = extract<39:32>(v4797)
  t451 = extract<31:24>(v4797)
  t452 = extract<23:16>(v4797)
  t453 = extract<15:8>(v4797)
  t454 = extract<63:56>(v4856)
  t455 = extract<55:48>(v4856)
  t456 = extract<47:40>(v4856)
  t457 = extract<39:32>(v4856)
  t458 = extract<31:24>(v4856)
  t459 = extract<23:16>(v4856)
  t460 = extract<15:8>(v4856)
  t461 = extract<63:56>(v4967)
  t462 = extract<55:48>(v4967)
  t463 = extract<47:40>(v4967)
  t464 = extract<39:32>(v4967)
  t465 = extract<31:24>(v4967)
  t466 = extract<23:16>(v4967)
  t467 = extract<15:8>(v4967)
  t468 = (extract<31:0>(v4987) & extract<31:0>(v4898))
  t469 = extract<63:56>(v5045)
  t470 = extract<55:48>(v5045)
  t471 = extract<47:40>(v5045)
  t472 = extract<39:32>(v5045)
  t473 = extract<31:24>(v5044)
  t474 = extract<23:16>(v5044)
  t475 = extract<15:8>(v5044)
  t476 = extract<63:56>(v5594)
  t477 = extract<55:48>(v5594)
  t478 = extract<47:40>(v5594)
  t479 = extract<39:32>(v5594)
  t480 = extract<31:24>(v5594)
  t481 = extract<23:16>(v5594)
  t482 = extract<15:8>(v5594)
  t483 = extract<63:56>(v5714)
  t484 = extract<55:48>(v5714)
  t485 = extract<47:40>(v5714)
  t486 = extract<39:32>(v5714)
  t487 = extract<31:24>(v5714)
  t488 = extract<23:16>(v5714)
  t489 = extract<15:8>(v5714)
  t490 = extract<63:56>(v5754)
  t491 = extract<55:48>(v5754)
  t492 = extract<47:40>(v5754)
  t493 = extract<39:32>(v5754)
  t494 = extract<31:24>(v5754)
  t495 = extract<23:16>(v5754)
  t496 = extract<15:8>(v5754)
  t497 = extract<31:0>(v3038)
  t498 = extract<63:56>(v5996)
  t499 = extract<55:48>(v5996)
  t500 = extract<47:40>(v5996)
  t501 = extract<39:32>(v5996)
  t502 = extract<31:24>(v5996)
  t503 = extract<23:16>(v5996)
  t504 = extract<15:8>(v5996)
  t505 = extract<63:56>(v6036)
  t506 = extract<55:48>(v6036)
  t507 = extract<47:40>(v6036)
  t508 = extract<39:32>(v6036)
  t509 = extract<31:24>(v6036)
  t510 = extract<23:16>(v6036)
  t511 = extract<15:8>(v6036)
  t512 = extract<63:56>(v5847)
  t513 = extract<55:48>(v5847)
  t514 = extract<47:40>(v5847)
  t515 = extract<39:32>(v5847)
  t516 = extract<63:56>(v6127)
  t517 = extract<55:48>(v6127)
  t518 = extract<47:40>(v6127)
  t519 = extract<39:32>(v6127)
  t520 = extract<31:24>(v6127)
  t521 = extract<23:16>(v6127)
  t522 = extract<15:8>(v6127)
  t523 = (((v6159 == 1) ? 0x1 : 0x0) | ((v5836 == 1) ? 0x1 : 0x0))
  t524 = zext<?>(v6170)
  t525 = extract<63:56>(v6245)
  t526 = extract<55:48>(v6245)
  t527 = extract<47:40>(v6245)
  t528 = extract<39:32>(v6245)
  t529 = extract<31:24>(v6245)
  t530 = extract<23:16>(v6245)
  t531 = extract<15:8>(v6245)
  t532 = ((v6898 == 1) ? 0x1 : 0x0)
  t533 = zext<?>(v6909)
  t534 = extract<63:56>(v7076)
  t535 = extract<55:48>(v7076)
  t536 = extract<47:40>(v7076)
  t537 = extract<39:32>(v7076)
  t538 = extract<31:24>(v7076)
  t539 = extract<23:16>(v7076)
  t540 = extract<15:8>(v7076)
  t541 = extract<31:0>(v7703)
  t542 = extract<63:56>(v7772)
  t543 = extract<55:48>(v7772)
  t544 = extract<47:40>(v7772)
  t545 = extract<39:32>(v7772)
  t546 = extract<31:24>(v7772)
  t547 = extract<23:16>(v7772)
  t548 = extract<15:8>(v7772)
  t549 = extract<63:56>(v7648)
  t550 = extract<55:48>(v7648)
  t551 = extract<47:40>(v7648)
  t552 = extract<39:32>(v7648)
  t553 = extract<31:24>(v7648)
  t554 = extract<23:16>(v7648)
  t555 = extract<15:8>(v7648)
  t556 = (extract<31:0>(v7798) & extract<31:0>(v7745))
  t557 = (0x1 | v7800)
  t558 = (v7810 & v7714)
  t559 = extract<63:56>(v7826)
  t560 = extract<55:48>(v7826)
  t561 = extract<47:40>(v7826)
  t562 = extract<39:32>(v7826)
  t563 = extract<31:24>(v7818)
  t564 = extract<23:16>(v7818)
  t565 = extract<15:8>(v7818)
  t566 = extract<63:56>(v7860)
  t567 = extract<55:48>(v7860)
  t568 = extract<47:40>(v7860)
  t569 = extract<39:32>(v7860)
  t570 = extract<31:24>(v7860)
  t571 = extract<23:16>(v7860)
  t572 = extract<15:8>(v7860)
  t573 = (v8219 - v8210)
  t574 = ((extract<31:0>(v8235) + 0x3fff) + zext<?>(v8244))
  t575 = extract<63:56>(v8352)
  t576 = extract<55:48>(v8352)
  t577 = extract<47:40>(v8352)
  t578 = extract<39:32>(v8352)
  t579 = extract<31:24>(v8352)
  t580 = extract<23:16>(v8352)
  t581 = extract<15:8>(v8352)
  t582 = extract<63:56>(v8389)
  t583 = extract<55:48>(v8389)
  t584 = extract<47:40>(v8389)
  t585 = extract<39:32>(v8389)
  t586 = extract<31:24>(v8389)
  t587 = extract<23:16>(v8389)
  t588 = extract<15:8>(v8389)
  t589 = (v8518 - v8503)
  t590 = ((extract<31:0>(v8541) + 0x3fff) + zext<?>(v8550))
  t591 = extract<63:56>(v8664)
  t592 = extract<55:48>(v8664)
  t593 = extract<47:40>(v8664)
  t594 = extract<39:32>(v8664)
  t595 = extract<31:24>(v8664)
  t596 = extract<23:16>(v8664)
  t597 = extract<15:8>(v8664)
  t598 = extract<63:56>(v8701)
  t599 = extract<55:48>(v8701)
  t600 = extract<47:40>(v8701)
  t601 = extract<39:32>(v8701)
  t602 = extract<31:24>(v8701)
  t603 = extract<23:16>(v8701)
  t604 = extract<15:8>(v8701)
  t605 = extract<63:56>(v8732)
  t606 = extract<55:48>(v8732)
  t607 = extract<47:40>(v8732)
  t608 = extract<39:32>(v8732)
  t609 = extract<31:24>(v8732)
  t610 = extract<23:16>(v8732)
  t611 = extract<15:8>(v8732)
  t612 = extract<63:56>(v8763)
  t613 = extract<55:48>(v8763)
  t614 = extract<47:40>(v8763)
  t615 = extract<39:32>(v8763)
  t616 = extract<31:24>(v8763)
  t617 = extract<23:16>(v8763)
  t618 = extract<15:8>(v8763)
  t619 = extract<63:56>(v9070)
  t620 = extract<55:48>(v9070)
  t621 = extract<47:40>(v9070)
  t622 = extract<39:32>(v9070)
  t623 = extract<31:24>(v9070)
  t624 = extract<23:16>(v9070)
  t625 = extract<15:8>(v9070)
  t626 = extract<7:0>(v9351)
  t627 = (0x2 * extract<7:0>(v9351))
  t628 = (0x3 * extract<7:0>(v9351))
  t629 = (0x4 * extract<7:0>(v9351))
  t630 = (0x5 * extract<7:0>(v9351))
  t631 = (0x6 * extract<7:0>(v9351))
  t632 = (0x7 * extract<7:0>(v9351))
  t633 = (0x8 * extract<7:0>(v9351))
  t634 = (0x9 * extract<7:0>(v9351))
  t635 = (0xa * extract<7:0>(v9351))
  t636 = (0xb * extract<7:0>(v9351))
  t637 = (0xc * extract<7:0>(v9351))
  t638 = (0xd * extract<7:0>(v9351))
  t639 = (0xe * extract<7:0>(v9351))
  t640 = (0xf * extract<7:0>(v9351))
  t641 = (0x10 * extract<7:0>(v9351))
  t642 = (0x11 * extract<7:0>(v9351))
  t643 = (0x12 * extract<7:0>(v9351))
  t644 = (0x13 * extract<7:0>(v9351))
  t645 = (0x14 * extract<7:0>(v9351))
  t646 = (0x15 * extract<7:0>(v9351))
  t647 = (0x16 * extract<7:0>(v9351))
  t648 = (0x17 * extract<7:0>(v9351))
  t649 = (0x18 * extract<7:0>(v9351))
  t650 = (0x19 * extract<7:0>(v9351))
  t651 = (0x1a * extract<7:0>(v9351))
  t652 = (0x1b * extract<7:0>(v9351))
  t653 = (0x1c * extract<7:0>(v9351))
  t654 = (0x1d * extract<7:0>(v9351))
  t655 = (0x1e * extract<7:0>(v9351))
  t656 = (0x1f * extract<7:0>(v9351))
  t657 = (0x20 * extract<7:0>(v9351))
  t658 = (0x21 * extract<7:0>(v9351))
  t659 = (0x22 * extract<7:0>(v9351))
  t660 = (0x23 * extract<7:0>(v9351))
  t661 = (0x24 * extract<7:0>(v9351))
  t662 = (0x25 * extract<7:0>(v9351))
  t663 = (0x26 * extract<7:0>(v9351))
  t664 = (0x27 * extract<7:0>(v9351))
  t665 = (0x28 * extract<7:0>(v9351))
  t666 = (0x29 * extract<7:0>(v9351))
  t667 = (0x2a * extract<7:0>(v9351))
  t668 = (0x2b * extract<7:0>(v9351))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dc33e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407baf0e: mov rbp, rsp
    rbp = v2770;

    // 0x1407baf18: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407baf23: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1407baf2b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1407baf4a: mov rdx, rcx
    rdx = v2820;

    // 0x1407baf70: mov r8, rsi
    r8 = v2865;

    // 0x1407baf8e: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1407bafb6: imul rax, rdx
    rax = v2840;

    // 0x1407bafc0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1407bafd8: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1407bafdd: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1407bafe9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1407baff5: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1407bb004: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1407bb010: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1407bb01f: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1407bb02e: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x1407bb04c: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1407bb058: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1407bb07b: mov r9, rcx
    r9 = v2820;

    // 0x1407bb08e: imul r10, rdx
    r10 = v3165;

    // 0x1407bb0b3: mov r8, rcx
    r8 = v2820;

    // 0x1407bb0c6: imul r9, rdx
    r9 = v3227;

    // 0x1407bb0eb: mov r8, rcx
    r8 = v2820;

    // 0x1407bb0fe: imul r9, rdx
    r9 = v3289;

    // 0x1407bb123: mov r8, rcx
    r8 = v2820;

    // 0x1407bb136: imul r9, rdx
    r9 = v3351;

    // 0x1407bb15b: mov r8, rcx
    r8 = v2820;

    // 0x1407bb16e: imul r9, rdx
    r9 = v3413;

    // 0x1407bb193: mov rdi, rcx
    rdi = v2820;

    // 0x1407bb1a6: imul r8, rdx
    r8 = v3475;

    // 0x1407bb1cb: mov rdi, rcx
    rdi = v2820;

    // 0x1407bb1de: imul r8, rdx
    r8 = v3537;

    // 0x1407bb1f2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3116;

    // 0x1407bb207: mov rsi, rcx
    rsi = v2820;

    // 0x1407bb21a: imul rdi, rdx
    rdi = v3601;

    // 0x1407bb28d: mov rsi, rdx
    rsi = v3750;

    // 0x1407bb2b1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3025;

    // 0x1407bb2c2: mov rcx, rax
    rcx = v3775;

    // 0x1407bb2cc: sub rdx, rcx
    rdx = v3827;

    // 0x1407bb2dc: sub rax, rcx
    rax = v3775;

    // 0x1407bb2e2: add r13, rcx
    r13 = v3861;

    // 0x1407bb2ea: sub rax, rsi
    rax = v3853;

    // 0x1407bb2ed: add r13, rsi
    r13 = v3869;

    // 0x1407bb2f5: add r13, rax
    r13 = v3889;

    // 0x1407bb2fd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3051;

    // 0x1407bb301: mov rdi, rdx
    rdi = v3911;

    // 0x1407bb315: mov rax, rbx
    rax = v3936;

    // 0x1407bb323: mov rcx, rsi
    rcx = v3949;

    // 0x1407bb335: add rcx, r8
    rcx = v3962;

    // 0x1407bb33f: mov r12, rcx
    r12 = v3977;

    // 0x1407bb342: add rcx, rax
    rcx = v3942;

    // 0x1407bb352: mov r10, rcx
    r10 = v3998;

    // 0x1407bb388: mov r14, r10
    r14 = v4017;

    // 0x1407bb3e3: mov rax, qword ptr [rbp - 0x80]
    rax = v3051;

    // 0x1407bb3f9: mov rax, r10
    rax = v4017;

    // 0x1407bb40a: mov r15, qword ptr [rbp - 0x40]
    r15 = v3634;

    // 0x1407bb40e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3609;

    // 0x1407bb412: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3664;

    // 0x1407bb485: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x1407bb48c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3025;

    // 0x1407bb4b4: mov r8, qword ptr [rbp - 0x98]
    r8 = v3064;

    // 0x1407bb4bb: mov rdx, r8
    rdx = v4551;

    // 0x1407bb4be: xor rdx, rax
    rdx = t1;

    // 0x1407bb4c1: imul rdx, rax
    rdx = t2;

    // 0x1407bb4c5: mov rcx, rdx
    rcx = v4562;

    // 0x1407bb4c8: shr rcx, 0x3c
    rcx = t3;

    // 0x1407bb4cc: mov r10, rdx
    r10 = v4562;

    // 0x1407bb4cf: shr r10, 0x20
    r10 = t4;

    // 0x1407bb4d3: shr r10, cl
    r10 = t5;

    // 0x1407bb4d6: xor r10, rdx
    r10 = t6;

    // 0x1407bb4e3: mov rdi, r8
    rdi = v4551;

    // 0x1407bb4e6: mov r9, r8
    r9 = v4551;

    // 0x1407bb4e9: xor rdi, rdx
    rdi = t7;

    // 0x1407bb4ec: imul rdi, rdx
    rdi = t8;

    // 0x1407bb4f0: mov rcx, rdi
    rcx = v4611;

    // 0x1407bb4f3: shr rcx, 0x3c
    rcx = t9;

    // 0x1407bb4f7: mov r8, rdi
    r8 = v4611;

    // 0x1407bb4fa: shr r8, 0x20
    r8 = t10;

    // 0x1407bb4fe: shr r8, cl
    r8 = t11;

    // 0x1407bb501: imul r10, rax
    r10 = t12;

    // 0x1407bb505: xor r8, rdi
    r8 = t13;

    // 0x1407bb508: imul r8, rdx
    r8 = t14;

    // 0x1407bb516: mov rdx, r9
    rdx = v4602;

    // 0x1407bb519: xor rdx, rax
    rdx = t15;

    // 0x1407bb51c: imul rdx, rax
    rdx = t16;

    // 0x1407bb520: mov rcx, rdx
    rcx = v4666;

    // 0x1407bb523: shr rcx, 0x3c
    rcx = t17;

    // 0x1407bb527: mov rdi, rdx
    rdi = v4666;

    // 0x1407bb52a: shr rdi, 0x20
    rdi = t18;

    // 0x1407bb52e: shr rdi, cl
    rdi = t19;

    // 0x1407bb531: xor rdi, rdx
    rdi = t20;

    // 0x1407bb534: imul rdi, rax
    rdi = t21;

    // 0x1407bb538: xor rdi, r10
    rdi = t22;

    // 0x1407bb545: xor rax, rdi
    rax = t23;

    // 0x1407bb548: mov r14, rax
    r14 = v4715;

    // 0x1407bb55c: mov rdx, r9
    rdx = v4602;

    // 0x1407bb55f: mov r11, r9
    r11 = v4602;

    // 0x1407bb562: xor rdx, rax
    rdx = t24;

    // 0x1407bb565: imul rdx, rax
    rdx = t25;

    // 0x1407bb569: mov rcx, rdx
    rcx = v4748;

    // 0x1407bb56c: shr rcx, 0x3c
    rcx = t26;

    // 0x1407bb570: mov rdi, rdx
    rdi = v4748;

    // 0x1407bb573: shr rdi, 0x20
    rdi = t27;

    // 0x1407bb577: shr rdi, cl
    rdi = t28;

    // 0x1407bb57a: xor rdi, rdx
    rdi = t29;

    // 0x1407bb57d: imul rdi, rax
    rdi = t30;

    // 0x1407bb581: xor rdi, r10
    rdi = t31;

    // 0x1407bb58e: xor rcx, rdi
    rcx = t32;

    // 0x1407bb59f: mov rax, r15
    rax = v4307;

    // 0x1407bb5a5: mov r15, qword ptr [rbp - 8]
    r15 = v2897;

    // 0x1407bb5ad: add rax, rbx
    rax = v4501;

    // 0x1407bb5b0: mov rbx, rax
    rbx = v4842;

    // 0x1407bb5b8: xor r8, r10
    r8 = t33;

    // 0x1407bb5cc: add r9, r8
    r9 = t34;

    // 0x1407bb5d1: or rcx, r14
    rcx = t35;

    // 0x1407bb5d4: sete al
    rax = t36;

    // 0x1407bb5e1: mov rdi, r11
    rdi = v4739;

    // 0x1407bb5e4: xor rdi, rdx
    rdi = t37;

    // 0x1407bb5e7: imul rdi, rdx
    rdi = t38;

    // 0x1407bb5eb: mov rcx, rdi
    rcx = v4911;

    // 0x1407bb5ee: shr rcx, 0x3c
    rcx = t39;

    // 0x1407bb5f2: mov r8, rdi
    r8 = v4911;

    // 0x1407bb5f5: shr r8, 0x20
    r8 = t40;

    // 0x1407bb5f9: shr r8, cl
    r8 = t41;

    // 0x1407bb5fc: xor r8, rdi
    r8 = t42;

    // 0x1407bb5ff: imul r8, rdx
    r8 = t43;

    // 0x1407bb603: xor r8, r10
    r8 = t44;

    // 0x1407bb612: xor rdx, r8
    rdx = t45;

    // 0x1407bb61c: sete cl
    rcx = t46;

    // 0x1407bb61f: mov r11, rcx
    r11 = v4985;

    // 0x1407bb62c: mov r10, qword ptr [rbp - 0x88]
    r10 = v2997;

    // 0x1407bb633: mov r8, r10
    r8 = v4991;

    // 0x1407bb63d: mov rcx, r8
    rcx = v5002;

    // 0x1407bb644: mov rdx, r8
    rdx = v5002;

    // 0x1407bb65c: and r11d, eax
    r11 = t47;

    // 0x1407bb674: mov r8, r10
    r8 = v4991;

    // 0x1407bb67e: mov rcx, r8
    rcx = v5085;

    // 0x1407bb685: mov rax, r8
    rax = v5085;

    // 0x1407bb6a3: mov r8, r10
    r8 = v4991;

    // 0x1407bb6a6: mov rbx, r10
    rbx = v4991;

    // 0x1407bb6b0: mov rcx, r8
    rcx = v5145;

    // 0x1407bb6b7: mov r10, r8
    r10 = v5145;

    // 0x1407bb6f2: mov r8, rbx
    r8 = v5136;

    // 0x1407bb6fc: mov rcx, r8
    rcx = v5228;

    // 0x1407bb703: mov r10, r8
    r10 = v5228;

    // 0x1407bb724: imul r9, r11
    r9 = t48;

    // 0x1407bb72b: mov r10, qword ptr [rbp - 0x48]
    r10 = v3750;

    // 0x1407bb740: sub rdx, r9
    rdx = t49;

    // 0x1407bb751: mov rcx, qword ptr [rsi + rcx]
    rcx = v4311;

    // 0x1407bb764: mov r8, rcx
    r8 = v5350;

    // 0x1407bb775: mov rdi, rbx
    rdi = v5136;

    // 0x1407bb77f: mov rcx, rdi
    rcx = v5381;

    // 0x1407bb786: mov r10, rdi
    r10 = v5381;

    // 0x1407bb7a1: add rdx, r9
    rdx = v5284;

    // 0x1407bb7a4: mov rax, r10
    rax = v5421;

    // 0x1407bb7a7: sub rax, rdx
    rax = t50;

    // 0x1407bb7b4: add r10, rax
    r10 = t51;

    // 0x1407bb7c5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2910;

    // 0x1407bb7c9: mov r8, rdi
    r8 = v5473;

    // 0x1407bb7cc: xor r8, rax
    r8 = t52;

    // 0x1407bb7cf: imul r8, rax
    r8 = t53;

    // 0x1407bb7d3: mov rcx, r8
    rcx = v5484;

    // 0x1407bb7d6: shr rcx, 0x3c
    rcx = t54;

    // 0x1407bb7da: mov rsi, r8
    rsi = v5484;

    // 0x1407bb7dd: shr rsi, 0x20
    rsi = t55;

    // 0x1407bb7e1: shr rsi, cl
    rsi = t56;

    // 0x1407bb7e4: add r10, rdx
    r10 = v5439;

    // 0x1407bb7e7: xor rsi, r8
    rsi = t57;

    // 0x1407bb7ea: imul rsi, rax
    rsi = t58;

    // 0x1407bb7f8: mov r8, rdi
    r8 = v5473;

    // 0x1407bb7fb: mov r9, rdi
    r9 = v5473;

    // 0x1407bb7fe: xor r8, rdx
    r8 = t59;

    // 0x1407bb801: imul r8, rdx
    r8 = t60;

    // 0x1407bb805: mov rcx, r8
    rcx = v5545;

    // 0x1407bb808: shr rcx, 0x3c
    rcx = t61;

    // 0x1407bb80c: mov rax, r8
    rax = v5545;

    // 0x1407bb80f: shr rax, 0x20
    rax = t62;

    // 0x1407bb813: shr rax, cl
    rax = t63;

    // 0x1407bb816: xor rax, r8
    rax = t64;

    // 0x1407bb819: imul rax, rdx
    rax = t65;

    // 0x1407bb81d: xor rsi, rax
    rsi = t66;

    // 0x1407bb82a: xor rcx, rsi
    rcx = t67;

    // 0x1407bb82d: mov rdi, rcx
    rdi = v5594;

    // 0x1407bb841: mov r8, r9
    r8 = v5536;

    // 0x1407bb844: xor r8, rsi
    r8 = t68;

    // 0x1407bb847: imul r8, rsi
    r8 = t69;

    // 0x1407bb84b: mov rcx, r8
    rcx = v5625;

    // 0x1407bb84e: shr rcx, 0x3c
    rcx = t70;

    // 0x1407bb852: mov rdx, r8
    rdx = v5625;

    // 0x1407bb855: shr rdx, 0x20
    rdx = t71;

    // 0x1407bb859: shr rdx, cl
    rdx = t72;

    // 0x1407bb85c: xor rdx, r8
    rdx = t73;

    // 0x1407bb85f: imul rdx, rsi
    rdx = t74;

    // 0x1407bb863: xor rdx, rax
    rdx = t75;

    // 0x1407bb870: mov r8, r9
    r8 = v5536;

    // 0x1407bb873: xor r8, rsi
    r8 = t76;

    // 0x1407bb876: imul r8, rsi
    r8 = t77;

    // 0x1407bb87a: mov rcx, r8
    rcx = v5683;

    // 0x1407bb87d: shr rcx, 0x3c
    rcx = t78;

    // 0x1407bb881: mov r9, r8
    r9 = v5683;

    // 0x1407bb884: shr r9, 0x20
    r9 = t79;

    // 0x1407bb888: shr r9, cl
    r9 = t80;

    // 0x1407bb895: xor rcx, rdx
    rcx = t81;

    // 0x1407bb898: mov rdx, rcx
    rdx = v5714;

    // 0x1407bb8a2: xor r9, r8
    r9 = t82;

    // 0x1407bb8a5: imul r9, rsi
    r9 = t83;

    // 0x1407bb8a9: xor r9, rax
    r9 = t84;

    // 0x1407bb8b6: xor rax, r9
    rax = t85;

    // 0x1407bb8b9: mov rsi, rax
    rsi = v5754;

    // 0x1407bb8c9: mov rax, r10
    rax = v5513;

    // 0x1407bb8cc: neg rax
    rax = t86;

    // 0x1407bb8d9: sub r8, r10
    r8 = t87;

    // 0x1407bb8e7: mov r13, r8
    r13 = v5816;

    // 0x1407bb8ea: mov rcx, rdx
    rcx = v5721;

    // 0x1407bb8ed: or rcx, rdi
    rcx = t88;

    // 0x1407bb8f0: or rcx, rsi
    rcx = t89;

    // 0x1407bb8f3: sete dil
    rdi = t90;

    // 0x1407bb8f7: mov ecx, dword ptr [rbp - 0xa0]
    rcx = t91;

    // 0x1407bb907: mov r8, rcx
    r8 = v5841;

    // 0x1407bb90a: mov rbx, rcx
    rbx = v5841;

    // 0x1407bb90d: xor r8, rsi
    r8 = t92;

    // 0x1407bb910: imul r8, rsi
    r8 = t93;

    // 0x1407bb914: mov rcx, r8
    rcx = v5856;

    // 0x1407bb917: shr rcx, 0x3c
    rcx = t94;

    // 0x1407bb91b: mov rdx, r8
    rdx = v5856;

    // 0x1407bb91e: shr rdx, 0x20
    rdx = t95;

    // 0x1407bb922: shr rdx, cl
    rdx = t96;

    // 0x1407bb925: xor rdx, r8
    rdx = t97;

    // 0x1407bb932: mov r14, rbx
    r14 = v5847;

    // 0x1407bb935: xor r14, r11
    r14 = t98;

    // 0x1407bb938: imul r14, r11
    r14 = t99;

    // 0x1407bb93c: mov rcx, r14
    rcx = v5903;

    // 0x1407bb93f: shr rcx, 0x3c
    rcx = t100;

    // 0x1407bb943: mov r8, r14
    r8 = v5903;

    // 0x1407bb946: shr r8, 0x20
    r8 = t101;

    // 0x1407bb94a: shr r8, cl
    r8 = t102;

    // 0x1407bb94d: imul rdx, rsi
    rdx = t103;

    // 0x1407bb951: xor r8, r14
    r8 = t104;

    // 0x1407bb954: imul r8, r11
    r8 = t105;

    // 0x1407bb958: xor r8, rdx
    r8 = t106;

    // 0x1407bb965: mov r11, rbx
    r11 = v5847;

    // 0x1407bb968: xor r11, rsi
    r11 = t107;

    // 0x1407bb96b: imul r11, rsi
    r11 = t108;

    // 0x1407bb96f: mov rcx, r11
    rcx = v5965;

    // 0x1407bb972: shr rcx, 0x3c
    rcx = t109;

    // 0x1407bb976: mov r14, r11
    r14 = v5965;

    // 0x1407bb979: shr r14, 0x20
    r14 = t110;

    // 0x1407bb97d: shr r14, cl
    r14 = t111;

    // 0x1407bb98a: xor rcx, r8
    rcx = t112;

    // 0x1407bb98d: mov r12, rcx
    r12 = v5996;

    // 0x1407bb997: xor r14, r11
    r14 = t113;

    // 0x1407bb99a: imul r14, rsi
    r14 = t114;

    // 0x1407bb99e: xor r14, rdx
    r14 = t115;

    // 0x1407bb9ab: xor rcx, r14
    rcx = t116;

    // 0x1407bb9ae: mov r14, rcx
    r14 = v6036;

    // 0x1407bb9c9: mov r8, rbx
    r8 = v5847;

    // 0x1407bb9cc: xor r8, rsi
    r8 = t117;

    // 0x1407bb9cf: imul r8, rsi
    r8 = t118;

    // 0x1407bb9d3: mov rcx, r8
    rcx = v6078;

    // 0x1407bb9d6: shr rcx, 0x3c
    rcx = t119;

    // 0x1407bb9da: mov r11, r8
    r11 = v6078;

    // 0x1407bb9dd: shr r11, 0x20
    r11 = t120;

    // 0x1407bb9e1: shr r11, cl
    r11 = t121;

    // 0x1407bb9e4: xor r11, r8
    r11 = t122;

    // 0x1407bb9e7: imul r11, rsi
    r11 = t123;

    // 0x1407bb9eb: xor r11, rdx
    r11 = t124;

    // 0x1407bb9f8: xor rsi, r11
    rsi = t125;

    // 0x1407bba02: mov rcx, r14
    rcx = v6043;

    // 0x1407bba05: or rcx, r12
    rcx = t126;

    // 0x1407bba08: or rcx, rsi
    rcx = t127;

    // 0x1407bba0b: sete cl
    rcx = t128;

    // 0x1407bba0e: or cl, dil
    rcx = t129;

    // 0x1407bba11: movzx ecx, cl
    rcx = t130;

    // 0x1407bba17: mov r11, rcx
    r11 = v6174;

    // 0x1407bba28: mov r8, rbx
    r8 = v5847;

    // 0x1407bba2b: xor r8, rsi
    r8 = t131;

    // 0x1407bba2e: imul r8, rsi
    r8 = t132;

    // 0x1407bba32: mov rcx, r8
    rcx = v6205;

    // 0x1407bba35: shr rcx, 0x3c
    rcx = t133;

    // 0x1407bba39: mov rdi, r8
    rdi = v6205;

    // 0x1407bba3c: shr rdi, 0x20
    rdi = t134;

    // 0x1407bba40: shr rdi, cl
    rdi = t135;

    // 0x1407bba43: xor rdi, r8
    rdi = t136;

    // 0x1407bba46: imul rdi, rsi
    rdi = t137;

    // 0x1407bba4a: xor rdi, rdx
    rdi = t138;

    // 0x1407bba54: mov r8, rax
    r8 = v5785;

    // 0x1407bba57: sub r8, r13
    r8 = v6263;

    // 0x1407bba64: add r9, rdi
    r9 = t139;

    // 0x1407bba67: add r9, r8
    r9 = t140;

    // 0x1407bba6e: add r13, r9
    r13 = v6291;

    // 0x1407bba78: sub rax, r13
    rax = v5785;

    // 0x1407bba85: add rbx, rax
    rbx = t141;

    // 0x1407bba92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5333;

    // 0x1407bba96: mov r15, rdx
    r15 = v6334;

    // 0x1407bbaa0: mov rcx, r15
    rcx = v6345;

    // 0x1407bbaa7: mov rdi, r15
    rdi = v6345;

    // 0x1407bbabb: mov rax, rdx
    rax = v6334;

    // 0x1407bbac5: mov rcx, rax
    rcx = v6385;

    // 0x1407bbacc: mov r13, rax
    r13 = v6385;

    // 0x1407bbafe: mov r15, rdx
    r15 = v6334;

    // 0x1407bbb08: mov rcx, r15
    rcx = v6463;

    // 0x1407bbb0f: mov r12, r15
    r12 = v6463;

    // 0x1407bbb3a: mov r12, rdx
    r12 = v6334;

    // 0x1407bbb44: mov rcx, r12
    rcx = v6530;

    // 0x1407bbb4b: mov r13, r12
    r13 = v6530;

    // 0x1407bbb6f: mov r14, qword ptr [rbp - 0x20]
    r14 = v2807;

    // 0x1407bbb76: mov r11, qword ptr [rbp - 0x10]
    r11 = v2865;

    // 0x1407bbb99: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3012;

    // 0x1407bbb9d: mov r15, rdx
    r15 = v6636;

    // 0x1407bbba0: xor r15, rax
    r15 = t142;

    // 0x1407bbba3: imul r15, rax
    r15 = t143;

    // 0x1407bbba7: mov rcx, r15
    rcx = v6647;

    // 0x1407bbbaa: shr rcx, 0x3c
    rcx = t144;

    // 0x1407bbbae: mov r13, r15
    r13 = v6647;

    // 0x1407bbbb1: shr r13, 0x20
    r13 = t145;

    // 0x1407bbbb5: shr r13, cl
    r13 = t146;

    // 0x1407bbbb8: xor r13, r15
    r13 = t147;

    // 0x1407bbbbb: imul r13, rax
    r13 = t148;

    // 0x1407bbbc9: mov r12, rdx
    r12 = v6636;

    // 0x1407bbbcc: xor r12, rax
    r12 = t149;

    // 0x1407bbbcf: imul r12, rax
    r12 = t150;

    // 0x1407bbbd3: mov rcx, r12
    rcx = v6698;

    // 0x1407bbbd6: shr rcx, 0x3c
    rcx = t151;

    // 0x1407bbbda: mov r15, r12
    r15 = v6698;

    // 0x1407bbbdd: shr r15, 0x20
    r15 = t152;

    // 0x1407bbbe1: shr r15, cl
    r15 = t153;

    // 0x1407bbbe4: xor r15, r12
    r15 = t154;

    // 0x1407bbbe7: imul r15, rax
    r15 = t155;

    // 0x1407bbbeb: xor r13, r15
    r13 = t156;

    // 0x1407bbbf8: xor r12, r13
    r12 = t157;

    // 0x1407bbc05: mov rax, rdx
    rax = v6636;

    // 0x1407bbc08: xor rax, rsi
    rax = t158;

    // 0x1407bbc0b: imul rax, rsi
    rax = t159;

    // 0x1407bbc0f: mov rcx, rax
    rcx = v6765;

    // 0x1407bbc12: shr rcx, 0x3c
    rcx = t160;

    // 0x1407bbc16: mov r13, rax
    r13 = v6765;

    // 0x1407bbc19: shr r13, 0x20
    r13 = t161;

    // 0x1407bbc1d: shr r13, cl
    r13 = t162;

    // 0x1407bbc20: xor r13, rax
    r13 = t163;

    // 0x1407bbc23: imul r13, rsi
    r13 = t164;

    // 0x1407bbc27: xor r13, r15
    r13 = t165;

    // 0x1407bbc34: xor rax, r13
    rax = t166;

    // 0x1407bbc41: xor rdx, rsi
    rdx = t167;

    // 0x1407bbc44: imul rdx, rsi
    rdx = t168;

    // 0x1407bbc48: mov rcx, rdx
    rcx = v6830;

    // 0x1407bbc4b: shr rcx, 0x3c
    rcx = t169;

    // 0x1407bbc4f: mov r13, rdx
    r13 = v6830;

    // 0x1407bbc52: shr r13, 0x20
    r13 = t170;

    // 0x1407bbc56: shr r13, cl
    r13 = t171;

    // 0x1407bbc59: or rax, r12
    rax = t172;

    // 0x1407bbc5c: xor r13, rdx
    r13 = t173;

    // 0x1407bbc5f: imul r13, rsi
    r13 = t174;

    // 0x1407bbc63: xor r13, r15
    r13 = t175;

    // 0x1407bbc70: xor rcx, r13
    rcx = t176;

    // 0x1407bbc73: or rcx, rax
    rcx = t177;

    // 0x1407bbc76: sete al
    rax = t178;

    // 0x1407bbc79: or al, byte ptr [rbp - 0x78]
    rax = t178;

    // 0x1407bbc7c: movzx eax, al
    rax = t179;

    // 0x1407bbc82: mov r11, rax
    r11 = v6913;

    // 0x1407bbc93: mov r15, qword ptr [rbp - 0x30]
    r15 = v5333;

    // 0x1407bbc97: mov rsi, r15
    rsi = v6935;

    // 0x1407bbca1: mov rcx, rsi
    rcx = v6946;

    // 0x1407bbca8: mov rdx, rsi
    rdx = v6946;

    // 0x1407bbcc0: add r8, rdx
    r8 = t180;

    // 0x1407bbcc3: sub r8, r9
    r8 = v7004;

    // 0x1407bbcc6: sub r8, rbx
    r8 = v7012;

    // 0x1407bbcd3: add rax, r8
    rax = t181;

    // 0x1407bbcd6: add r10, qword ptr [rbp - 0xa8]
    r10 = t182;

    // 0x1407bbcdd: add r10, qword ptr [rbp - 0xb8]
    r10 = v7038;

    // 0x1407bbce4: add r10, rbx
    r10 = v7046;

    // 0x1407bbcf1: add rcx, r10
    rcx = t183;

    // 0x1407bbcf8: add rcx, rax
    rcx = v7064;

    // 0x1407bbd16: mov r12, qword ptr [rbp - 0x68]
    r12 = v3025;

    // 0x1407bbd1a: mov rcx, r12
    rcx = v7106;

    // 0x1407bbd31: imul rdx, qword ptr [rbp - 0x50]
    rdx = t184;

    // 0x1407bbd39: add rsi, rdx
    rsi = t185;

    // 0x1407bbd3c: mov r11, qword ptr [rbp - 0x40]
    r11 = v5803;

    // 0x1407bbd40: or r11, qword ptr [rbp - 0x38]
    r11 = v5292;

    // 0x1407bbd44: mov r9, qword ptr [rbp - 0x48]
    r9 = v5350;

    // 0x1407bbd48: or r9, r11
    r9 = v7154;

    // 0x1407bbd4e: mov r8, qword ptr [rbp - 0x18]
    r8 = v2910;

    // 0x1407bbd52: imul rax, r8
    rax = t186;

    // 0x1407bbd56: sub r8, rsi
    r8 = t187;

    // 0x1407bbd63: add r8, rdi
    r8 = t188;

    // 0x1407bbd74: mov rdx, r15
    rdx = v6935;

    // 0x1407bbd77: mov rbx, r15
    rbx = v6935;

    // 0x1407bbd81: mov rcx, rbx
    rcx = v7218;

    // 0x1407bbd88: mov r15, rbx
    r15 = v7218;

    // 0x1407bbd92: add rsi, r9
    rsi = v7144;

    // 0x1407bbd95: sub r8, r9
    r8 = v7193;

    // 0x1407bbda9: mov r10, rdx
    r10 = v7207;

    // 0x1407bbdb3: mov rcx, r10
    rcx = v7285;

    // 0x1407bbdba: mov rbx, r10
    rbx = v7285;

    // 0x1407bbde8: sub rdi, rsi
    rdi = t189;

    // 0x1407bbdeb: add rax, rdi
    rax = t190;

    // 0x1407bbdf3: sub r8, rax
    r8 = v7255;

    // 0x1407bbe0d: mov r14, r12
    r14 = v7106;

    // 0x1407bbe14: mov r10, rcx
    r10 = v7343;

    // 0x1407bbe3b: mov r10, r14
    r10 = v7403;

    // 0x1407bbe86: sub rdi, rax
    rdi = v7351;

    // 0x1407bbe89: sub rdi, r8
    rdi = v7592;

    // 0x1407bbe8c: add rdi, rcx
    rdi = t191;

    // 0x1407bbe8f: add rax, rsi
    rax = v7247;

    // 0x1407bbe92: add rax, r8
    rax = v7616;

    // 0x1407bbe9f: add rcx, rax
    rcx = t192;

    // 0x1407bbea2: mov r14, qword ptr [rbp - 0x60]
    r14 = v6913;

    // 0x1407bbeaa: add rcx, rdi
    rcx = v7634;

    // 0x1407bbead: mov rax, qword ptr [rbp - 0xf8]
    rax = v4967;

    // 0x1407bbeb4: or rax, qword ptr [rbp - 0x100]
    rax = t193;

    // 0x1407bbebb: mov rdx, r14
    rdx = v7642;

    // 0x1407bbebe: mov r9, qword ptr [rbp - 0x28]
    r9 = v6606;

    // 0x1407bbec2: or rdx, r9
    rdx = v7667;

    // 0x1407bbec5: mov rbx, rdx
    rbx = v7669;

    // 0x1407bbece: or rax, qword ptr [rbp - 0x108]
    rax = t194;

    // 0x1407bbed5: setne sil
    rsi = t195;

    // 0x1407bbed9: mov rax, qword ptr [rbp - 0xd8]
    rax = v5754;

    // 0x1407bbee0: or rax, qword ptr [rbp - 0xe0]
    rax = t196;

    // 0x1407bbee7: or r11d, esi
    r11 = t197;

    // 0x1407bbeea: mov r8, qword ptr [rbp - 0x48]
    r8 = v5350;

    // 0x1407bbeee: or r11d, r8d
    r11 = t197;

    // 0x1407bbef3: or rax, qword ptr [rbp - 0xe8]
    rax = t198;

    // 0x1407bbefa: setne dl
    rdx = t199;

    // 0x1407bbefd: mov rax, qword ptr [rbp - 0xc0]
    rax = v6127;

    // 0x1407bbf04: or rax, qword ptr [rbp - 0xc8]
    rax = t200;

    // 0x1407bbf0d: or rax, qword ptr [rbp - 0xd0]
    rax = t201;

    // 0x1407bbf14: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x1407bbf1b: mov r10, qword ptr [rbp - 0x10]
    r10 = v7076;

    // 0x1407bbf26: mov r10, rax
    r10 = v7770;

    // 0x1407bbf29: setne dil
    rdi = t202;

    // 0x1407bbf2d: and edi, edx
    rdi = t203;

    // 0x1407bbf2f: mov rax, qword ptr [rbp - 0x70]
    rax = v2940;

    // 0x1407bbf33: or eax, edi
    rax = t204;

    // 0x1407bbf35: and eax, r11d
    rax = t205;

    // 0x1407bbf38: or rax, rbx
    rax = v7819;

    // 0x1407bbf49: imul rcx, rax
    rcx = t206;

    // 0x1407bbf57: add rdx, rcx
    rdx = t207;

    // 0x1407bbf5a: imul rdx, qword ptr [rbp - 0x138]
    rdx = t208;

    // 0x1407bbf70: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x1407bbf81: mov rax, qword ptr [rbp - 0x58]
    rax = v3709;

    // 0x1407bbf85: or rax, rcx
    rax = v7899;

    // 0x1407bbf88: mov rcx, r8
    rcx = v7722;

    // 0x1407bbf8b: mov rdx, r8
    rdx = v7722;

    // 0x1407bbf8e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5803;

    // 0x1407bbf92: or rcx, rbx
    rcx = v7912;

    // 0x1407bbf99: or rax, r9
    rax = v7901;

    // 0x1407bbf9c: or rax, rcx
    rax = v7932;

    // 0x1407bbf9f: or rax, qword ptr [rbp - 8]
    rax = v7939;

    // 0x1407bbfa3: or rax, r14
    rax = v7946;

    // 0x1407bbfb4: imul rcx, rax
    rcx = v7971;

    // 0x1407bbfc5: imul r8, qword ptr [rbp - 0x88]
    r8 = v2997;

    // 0x1407bbfdb: mov rax, qword ptr [rbp - 0xf0]
    rax = v5847;

    // 0x1407bbfe2: mov r11, rax
    r11 = v8004;

    // 0x1407bbfe5: xor r11, r10
    r11 = t209;

    // 0x1407bbfe8: imul r11, r10
    r11 = t210;

    // 0x1407bbfec: mov rcx, r11
    rcx = v8015;

    // 0x1407bbfef: shr rcx, 0x3c
    rcx = t211;

    // 0x1407bbff3: mov r9, r11
    r9 = v8015;

    // 0x1407bbff6: shr r9, 0x20
    r9 = t212;

    // 0x1407bbffa: shr r9, cl
    r9 = t213;

    // 0x1407bc00a: xor r9, r11
    r9 = t214;

    // 0x1407bc00d: imul r9, r10
    r9 = t215;

    // 0x1407bc01b: xor rax, r10
    rax = t216;

    // 0x1407bc01e: imul rax, r10
    rax = t217;

    // 0x1407bc022: mov rcx, rax
    rcx = v8074;

    // 0x1407bc025: shr rcx, 0x3c
    rcx = t218;

    // 0x1407bc029: mov rdi, rax
    rdi = v8074;

    // 0x1407bc02c: shr rdi, 0x20
    rdi = t219;

    // 0x1407bc030: shr rdi, cl
    rdi = t220;

    // 0x1407bc033: xor rdi, rax
    rdi = t221;

    // 0x1407bc036: imul rdi, r10
    rdi = t222;

    // 0x1407bc03a: xor rdi, r9
    rdi = t223;

    // 0x1407bc047: xor rcx, rdi
    rcx = t224;

    // 0x1407bc054: add r12, rcx
    r12 = t225;

    // 0x1407bc061: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2805;

    // 0x1407bc068: mov r15, rcx
    r15 = v8142;

    // 0x1407bc06f: or rsi, qword ptr [rbp - 0x38]
    rsi = v7703;

    // 0x1407bc073: or rsi, rdx
    rsi = v8150;

    // 0x1407bc076: imul rsi, rcx
    rsi = t226;

    // 0x1407bc07e: imul r14, rsi
    r14 = t227;

    // 0x1407bc082: mov r9, rsi
    r9 = v8164;

    // 0x1407bc08f: imul r9, r10
    r9 = t228;

    // 0x1407bc097: add r10, r14
    r10 = t229;

    // 0x1407bc09a: add r8, r10
    r8 = t230;

    // 0x1407bc0ab: mov r11, r12
    r11 = v8132;

    // 0x1407bc0ae: and r11, rax
    r11 = t231;

    // 0x1407bc0b1: lea rbx, [r12 + rcx]
    rbx = t232;

    // 0x1407bc0b5: and rbx, rax
    rbx = t233;

    // 0x1407bc0b8: mov rsi, rcx
    rsi = v8142;

    // 0x1407bc0bf: shr r12, 0x21
    r12 = t234;

    // 0x1407bc0c6: adc r12d, esi
    r12 = t235;

    // 0x1407bc0c9: shl r12, 0x21
    r12 = t236;

    // 0x1407bc0cd: sub rbx, rcx
    rbx = t237;

    // 0x1407bc0d0: add rbx, r12
    rbx = t238;

    // 0x1407bc0d3: imul rbx, r13
    rbx = t239;

    // 0x1407bc0d7: sub r14, r8
    r14 = v8170;

    // 0x1407bc0da: add r14, rbx
    r14 = t240;

    // 0x1407bc0dd: add r9, r15
    r9 = t241;

    // 0x1407bc0e0: sub r10, r8
    r10 = v8186;

    // 0x1407bc0e3: add r9, r8
    r9 = v8302;

    // 0x1407bc0e6: mov r13, qword ptr [rbp - 8]
    r13 = v6174;

    // 0x1407bc0ee: sub r10, r14
    r10 = v8310;

    // 0x1407bc0f1: add r9, r14
    r9 = v8318;

    // 0x1407bc0f9: add r9, r10
    r9 = v8340;

    // 0x1407bc0fc: mov r15, qword ptr [rbp - 0x90]
    r15 = v2673;

    // 0x1407bc114: imul r8, qword ptr [rbp - 0x70]
    r8 = t242;

    // 0x1407bc123: add r9, r8
    r9 = t243;

    // 0x1407bc126: imul r9, qword ptr [rbp - 0xa0]
    r9 = t244;

    // 0x1407bc135: mov r11, qword ptr [rbp - 0x118]
    r11 = v4501;

    // 0x1407bc13c: mov r9, r11
    r9 = v8404;

    // 0x1407bc13f: imul r9, qword ptr [rbp - 0x50]
    r9 = t245;

    // 0x1407bc14e: imul r8, r9
    r8 = t246;

    // 0x1407bc15c: imul r9, r10
    r9 = t247;

    // 0x1407bc160: add r9, r11
    r9 = t248;

    // 0x1407bc163: sub r8, r11
    r8 = t249;

    // 0x1407bc170: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3051;

    // 0x1407bc178: add r14, r8
    r14 = v8432;

    // 0x1407bc17b: mov r12, qword ptr [rbp - 0x38]
    r12 = v5292;

    // 0x1407bc183: add rbx, r8
    rbx = v8432;

    // 0x1407bc186: sub rbx, r14
    rbx = v8462;

    // 0x1407bc198: xor rdx, rdi
    rdx = t250;

    // 0x1407bc1a5: add rdi, rdx
    rdi = t251;

    // 0x1407bc1a8: mov rdx, rdi
    rdx = v8493;

    // 0x1407bc1ab: and rdx, rax
    rdx = t252;

    // 0x1407bc1ae: add rcx, rdi
    rcx = t253;

    // 0x1407bc1b1: and rcx, rax
    rcx = t254;

    // 0x1407bc1b4: add r9, r14
    r9 = v8424;

    // 0x1407bc1b7: add r9, rbx
    r9 = v8525;

    // 0x1407bc1ba: shr rdi, 0x21
    rdi = t255;

    // 0x1407bc1c1: adc edi, esi
    rdi = t256;

    // 0x1407bc1c3: shl rdi, 0x21
    rdi = t257;

    // 0x1407bc1c7: or rdi, rcx
    rdi = t258;

    // 0x1407bc1cd: imul r10, rdi
    r10 = t259;

    // 0x1407bc1d1: add r10, r8
    r10 = t260;

    // 0x1407bc1d4: add r8, qword ptr [rbp - 0x30]
    r8 = t261;

    // 0x1407bc1d8: sub r10, r14
    r10 = v8590;

    // 0x1407bc1db: sub r8, r14
    r8 = v8598;

    // 0x1407bc1de: sub r10, rbx
    r10 = v8606;

    // 0x1407bc1e1: sub r8, rbx
    r8 = v8614;

    // 0x1407bc1e8: mov rbx, r13
    rbx = v8326;

    // 0x1407bc1eb: add r9, r10
    r9 = v8533;

    // 0x1407bc1ee: sub r8, r10
    r8 = v8630;

    // 0x1407bc1f6: add r8, r9
    r8 = v8644;

    // 0x1407bc20a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7953;

    // 0x1407bc20e: imul rax, rdx
    rax = v8683;

    // 0x1407bc21f: imul rcx, qword ptr [rbp - 0x98]
    rcx = v3064;

    // 0x1407bc238: imul rax, rdx
    rax = v8716;

    // 0x1407bc249: imul rcx, qword ptr [rbp - 0x148]
    rcx = v3077;

    // 0x1407bc262: imul rax, rdx
    rax = v8747;

    // 0x1407bc273: imul rcx, qword ptr [rbp - 0x140]
    rcx = v3090;

    // 0x1407bc28c: imul rax, qword ptr [rbp - 0x70]
    rax = t262;

    // 0x1407bc29b: add rcx, rax
    rcx = t263;

    // 0x1407bc2b7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x1407bc2c5: mov r9, r12
    r9 = v8456;

    // 0x1407bc2c8: mov r8, qword ptr [rbp - 0x128]
    r8 = v4856;

    // 0x1407bc2cf: mov r14, qword ptr [rbp - 0x110]
    r14 = v6245;

    // 0x1407bc2d6: sub r14, r8
    r14 = t264;

    // 0x1407bc2d9: add r8, rcx
    r8 = t265;

    // 0x1407bc2dc: sub rcx, rax
    rcx = v8811;

    // 0x1407bc2f3: mov r10, qword ptr [rbp - 0x48]
    r10 = v5350;

    // 0x1407bc2fb: mov r13, qword ptr [rbp - 0x68]
    r13 = v3025;

    // 0x1407bc303: sub rsi, rdx
    rsi = v8881;

    // 0x1407bc313: mov r11, qword ptr [rbp - 0x40]
    r11 = v5803;

    // 0x1407bc31b: add rdi, rdx
    rdi = v8875;

    // 0x1407bc31e: add rax, rdi
    rax = v8907;

    // 0x1407bc321: sub rcx, rdi
    rcx = v8847;

    // 0x1407bc332: mov rsi, rax
    rsi = v8915;

    // 0x1407bc33c: sub rcx, rsi
    rcx = v8923;

    // 0x1407bc34c: mov r12, qword ptr [rbp - 0x28]
    r12 = v6606;

    // 0x1407bc354: sub rcx, rdi
    rcx = v8955;

    // 0x1407bc35a: add rsi, rax
    rsi = v8915;

    // 0x1407bc35d: add rsi, rdi
    rsi = v8975;

    // 0x1407bc36a: add rax, rsi
    rax = v9011;

    // 0x1407bc36d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6913;

    // 0x1407bc375: add rax, rdx
    rax = v9013;

    // 0x1407bc389: add rax, r14
    rax = t266;

    // 0x1407bc39a: add rcx, r8
    rcx = t267;

    // 0x1407bc39d: add rcx, rax
    rcx = v9062;

    // 0x1407bc3b1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5045;

    // 0x1407bc3b5: imul rax, rdi
    rax = t268;

    // 0x1407bc3c3: lea rcx, [rax + r14]
    rcx = t269;

    // 0x1407bc3cb: sub rax, rcx
    rax = v9093;

    // 0x1407bc3d8: add rdx, rax
    rdx = t270;

    // 0x1407bc3df: sub rax, rdx
    rax = v9105;

    // 0x1407bc3ec: add r8, rax
    r8 = t271;

    // 0x1407bc3fd: imul rdi, r9
    rdi = t272;

    // 0x1407bc401: sub rax, r8
    rax = v9127;

    // 0x1407bc404: add r9, rax
    r9 = t273;

    // 0x1407bc40b: sub rax, r9
    rax = v9155;

    // 0x1407bc418: add r10, rax
    r10 = t274;

    // 0x1407bc41f: sub rax, r10
    rax = v9175;

    // 0x1407bc422: add rax, r14
    rax = t275;

    // 0x1407bc429: add rdi, r13
    rdi = t276;

    // 0x1407bc42c: add rdi, rcx
    rdi = v9217;

    // 0x1407bc42f: add rdi, rdx
    rdi = v9225;

    // 0x1407bc432: add rdi, r8
    rdi = v9233;

    // 0x1407bc435: add rdi, r9
    rdi = v9241;

    // 0x1407bc438: add rdi, r10
    rdi = v9249;

    // 0x1407bc43b: add rdi, rax
    rdi = v9257;

    // 0x1407bc448: add rax, rdi
    rax = t277;

    // 0x1407bc44b: add rax, qword ptr [rbp - 0x10]
    rax = t278;

    // 0x1407bc44f: mov r12, r15
    r12 = v8360;

    // 0x1407bc459: pop rbp
    rbp = v2057;

    // 0x14043c1bb: mov rsp, r12
    rsp = v9291;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7648;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7860;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7987;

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
    r9 = v8389;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8664;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8701;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8732;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8763;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8794;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043c1cb: call qword ptr [rsp + 8]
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

    // 0x140406697: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dc33f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dc3405: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407baf0d: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407baf1c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x19;
    *(uint8_t*)0x7fff001fed8e = 0xfd;
    *(uint8_t*)0x7fff001fed8d = 0xd7;
    *(uint8_t*)0x7fff001fed8c = 0x6e;
    *(uint8_t*)0x7fff001fed8b = 0xfa;
    *(uint8_t*)0x7fff001fed8a = 0xc0;
    *(uint8_t*)0x7fff001fed89 = 0xa3;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1407baf69: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x40884cb582c8f82c;

    // 0x1407baf73: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x1407baf83: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc8e2620e2c1a8936;

    // 0x1407baf8a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x1407baf93: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t363;
    *(uint8_t*)0x7fff001fee1e = t364;
    *(uint8_t*)0x7fff001fee1d = t365;
    *(uint8_t*)0x7fff001fee1c = t366;
    *(uint8_t*)0x7fff001fee1b = t367;
    *(uint8_t*)0x7fff001fee1a = t368;
    *(uint8_t*)0x7fff001fee19 = t369;
    *(uint64_t*)0x7fff001fee18 = v2910;

    // 0x1407bafa3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc8e2620e2c1a8935;

    // 0x1407bafaa: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2940;

    // 0x1407bafc5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t370;
    *(uint8_t*)0x7fff001fecfe = t371;
    *(uint8_t*)0x7fff001fecfd = t372;
    *(uint8_t*)0x7fff001fecfc = t373;
    *(uint8_t*)0x7fff001fecfb = t374;
    *(uint8_t*)0x7fff001fecfa = t375;
    *(uint8_t*)0x7fff001fecf9 = t376;
    *(uint64_t*)0x7fff001fecf8 = v2984;

    // 0x1407bafd1: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2997;

    // 0x1407bafe5: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v3012;

    // 0x1407baff1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3025;

    // 0x1407baffd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t384;
    *(uint8_t*)0x7fff001fed96 = t385;
    *(uint8_t*)0x7fff001fed95 = t386;
    *(uint8_t*)0x7fff001fed94 = t387;
    *(uint8_t*)0x7fff001fed93 = t388;
    *(uint8_t*)0x7fff001fed92 = t389;
    *(uint8_t*)0x7fff001fed91 = t390;
    *(uint64_t*)0x7fff001fed90 = v3038;

    // 0x1407bb00c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3051;

    // 0x1407bb018: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t391;
    *(uint8_t*)0x7fff001fed9e = t392;
    *(uint8_t*)0x7fff001fed9d = t393;
    *(uint8_t*)0x7fff001fed9c = t394;
    *(uint8_t*)0x7fff001fed9b = t395;
    *(uint8_t*)0x7fff001fed9a = t396;
    *(uint8_t*)0x7fff001fed99 = t397;
    *(uint64_t*)0x7fff001fed98 = v3064;

    // 0x1407bb027: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t398;
    *(uint8_t*)0x7fff001fecee = t399;
    *(uint8_t*)0x7fff001feced = t400;
    *(uint8_t*)0x7fff001fecec = t401;
    *(uint8_t*)0x7fff001feceb = t402;
    *(uint8_t*)0x7fff001fecea = t403;
    *(uint8_t*)0x7fff001fece9 = t404;
    *(uint64_t*)0x7fff001fece8 = v3077;

    // 0x1407bb036: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t405;
    *(uint8_t*)0x7fff001fecf6 = t406;
    *(uint8_t*)0x7fff001fecf5 = t407;
    *(uint8_t*)0x7fff001fecf4 = t408;
    *(uint8_t*)0x7fff001fecf3 = t409;
    *(uint8_t*)0x7fff001fecf2 = t410;
    *(uint8_t*)0x7fff001fecf1 = t411;
    *(uint64_t*)0x7fff001fecf0 = v3090;

    // 0x1407bb045: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3103;

    // 0x1407bb054: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t412;
    *(uint8_t*)0x7fff001fedde = t413;
    *(uint8_t*)0x7fff001feddd = t414;
    *(uint8_t*)0x7fff001feddc = t415;
    *(uint8_t*)0x7fff001feddb = t416;
    *(uint8_t*)0x7fff001fedda = t417;
    *(uint8_t*)0x7fff001fedd9 = t418;
    *(uint64_t*)0x7fff001fedd8 = v3116;

    // 0x1407bb06a: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fed87 = t398;
    *(uint8_t*)0x7fff001fed86 = t399;
    *(uint8_t*)0x7fff001fed85 = t400;
    *(uint8_t*)0x7fff001fed84 = t401;
    *(uint8_t*)0x7fff001fed83 = t402;
    *(uint8_t*)0x7fff001fed82 = t403;
    *(uint8_t*)0x7fff001fed81 = t404;
    *(uint64_t*)0x7fff001fed80 = v3077;

    // 0x1407bb0a2: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x7fff001fed87 = t419;
    *(uint8_t*)0x7fff001fed86 = t420;
    *(uint8_t*)0x7fff001fed85 = t421;
    *(uint8_t*)0x7fff001fed84 = t422;
    *(uint8_t*)0x7fff001fed83 = t423;
    *(uint8_t*)0x7fff001fed82 = t424;
    *(uint8_t*)0x7fff001fed81 = t425;
    *(uint64_t*)0x7fff001fed80 = v3010;

    // 0x1407bb0da: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fed87 = t391;
    *(uint8_t*)0x7fff001fed86 = t392;
    *(uint8_t*)0x7fff001fed85 = t393;
    *(uint8_t*)0x7fff001fed84 = t394;
    *(uint8_t*)0x7fff001fed83 = t395;
    *(uint8_t*)0x7fff001fed82 = t396;
    *(uint8_t*)0x7fff001fed81 = t397;
    *(uint64_t*)0x7fff001fed80 = v3064;

    // 0x1407bb112: mov qword ptr [r8 + rdi], r11
    *(uint64_t*)0x7fff001fed80 = v2997;

    // 0x1407bb14a: mov qword ptr [r8 + rdi], r13
    *(uint8_t*)0x7fff001fed87 = t377;
    *(uint8_t*)0x7fff001fed86 = t378;
    *(uint8_t*)0x7fff001fed85 = t379;
    *(uint8_t*)0x7fff001fed84 = t380;
    *(uint8_t*)0x7fff001fed83 = t381;
    *(uint8_t*)0x7fff001fed82 = t382;
    *(uint8_t*)0x7fff001fed81 = t383;
    *(uint64_t*)0x7fff001fed80 = v3012;

    // 0x1407bb182: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fed87 = t426;
    *(uint8_t*)0x7fff001fed86 = t427;
    *(uint8_t*)0x7fff001fed85 = t428;
    *(uint8_t*)0x7fff001fed84 = t429;
    *(uint8_t*)0x7fff001fed83 = t430;
    *(uint8_t*)0x7fff001fed82 = t431;
    *(uint8_t*)0x7fff001fed81 = t432;
    *(uint64_t*)0x7fff001fed80 = v3129;

    // 0x1407bb1ba: mov qword ptr [rdi + rax], rbx
    *(uint8_t*)0x7fff001fed87 = t405;
    *(uint8_t*)0x7fff001fed86 = t406;
    *(uint8_t*)0x7fff001fed85 = t407;
    *(uint8_t*)0x7fff001fed84 = t408;
    *(uint8_t*)0x7fff001fed83 = t409;
    *(uint8_t*)0x7fff001fed82 = t410;
    *(uint8_t*)0x7fff001fed81 = t411;
    *(uint64_t*)0x7fff001fed80 = v3090;

    // 0x1407bb1f6: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fed87 = t433;
    *(uint8_t*)0x7fff001fed86 = t434;
    *(uint8_t*)0x7fff001fed85 = t435;
    *(uint8_t*)0x7fff001fed84 = t436;
    *(uint8_t*)0x7fff001fed83 = t437;
    *(uint8_t*)0x7fff001fed82 = t438;
    *(uint8_t*)0x7fff001fed81 = t439;
    *(uint64_t*)0x7fff001fed80 = v3567;

    // 0x1407bb21e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3609;

    // 0x1407bb232: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3634;

    // 0x1407bb250: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3664;

    // 0x1407bb26d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe26559537fdc9aaf;

    // 0x1407bb273: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3709;

    // 0x1407bb283: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe26559537fdc9ab0;

    // 0x1407bb286: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1407bb290: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3750;

    // 0x1407bb2b5: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x1407bb331: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3962;

    // 0x1407bb338: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1407bb395: mov dword ptr [rbp - 0x30], r9d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1407bb3a6: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407bb3ad: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x1f717f;

    // 0x1407bb402: cmp qword ptr [rbp - 0x28], r12
    *(bytes<0>*)<sym> = v3962;

    // 0x1407bb416: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001fed87 = 0xb8;
    *(uint8_t*)0x7fff001fed86 = 0x61;
    *(uint8_t*)0x7fff001fed85 = 0x15;
    *(uint8_t*)0x7fff001fed84 = 0x2e;
    *(uint8_t*)0x7fff001fed83 = 0x43;
    *(uint8_t*)0x7fff001fed82 = 0x7;
    *(uint8_t*)0x7fff001fed81 = 0x63;
    *(uint64_t*)0x7fff001fed80 = v4311;

    // 0x1407bb41a: cmp r10, r12
    *(bytes<0>*)<sym> = v4017;

    // 0x1407bb437: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407bb445: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407bb459: cmp r14d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0xcfd47;

    // 0x1407bb54b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t440;
    *(uint8_t*)0x7fff001fed36 = t441;
    *(uint8_t*)0x7fff001fed35 = t442;
    *(uint8_t*)0x7fff001fed34 = t443;
    *(uint8_t*)0x7fff001fed33 = t444;
    *(uint8_t*)0x7fff001fed32 = t445;
    *(uint8_t*)0x7fff001fed31 = t446;
    *(uint64_t*)0x7fff001fed30 = v4715;

    // 0x1407bb591: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t447;
    *(uint8_t*)0x7fff001fed2e = t448;
    *(uint8_t*)0x7fff001fed2d = t449;
    *(uint8_t*)0x7fff001fed2c = t450;
    *(uint8_t*)0x7fff001fed2b = t451;
    *(uint8_t*)0x7fff001fed2a = t452;
    *(uint8_t*)0x7fff001fed29 = t453;
    *(uint64_t*)0x7fff001fed28 = v4797;

    // 0x1407bb598: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xfe;
    *(uint8_t*)0x7fff001fed1e = 0x35;
    *(uint8_t*)0x7fff001fed1d = 0x73;
    *(uint8_t*)0x7fff001fed1c = 0x3f;
    *(uint8_t*)0x7fff001fed1b = 0x51;
    *(uint8_t*)0x7fff001fed1a = 0xdf;
    *(uint8_t*)0x7fff001fed19 = 0x71;
    *(uint64_t*)0x7fff001fed18 = v4501;

    // 0x1407bb5bb: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t454;
    *(uint8_t*)0x7fff001fed0e = t455;
    *(uint8_t*)0x7fff001fed0d = t456;
    *(uint8_t*)0x7fff001fed0c = t457;
    *(uint8_t*)0x7fff001fed0b = t458;
    *(uint8_t*)0x7fff001fed0a = t459;
    *(uint8_t*)0x7fff001fed09 = t460;
    *(uint64_t*)0x7fff001fed08 = v4856;

    // 0x1407bb615: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t461;
    *(uint8_t*)0x7fff001fed3e = t462;
    *(uint8_t*)0x7fff001fed3d = t463;
    *(uint8_t*)0x7fff001fed3c = t464;
    *(uint8_t*)0x7fff001fed3b = t465;
    *(uint8_t*)0x7fff001fed3a = t466;
    *(uint8_t*)0x7fff001fed39 = t467;
    *(uint64_t*)0x7fff001fed38 = v4967;

    // 0x1407bb658: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v4850;

    // 0x1407bb65c: and r11d, eax
    *(bytes<0>*)<sym> = t468;

    // 0x1407bb65f: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t469;
    *(uint8_t*)0x7fff001fede6 = t470;
    *(uint8_t*)0x7fff001fede5 = t471;
    *(uint8_t*)0x7fff001fede4 = t472;
    *(uint8_t*)0x7fff001fede3 = t473;
    *(uint8_t*)0x7fff001fede2 = t474;
    *(uint8_t*)0x7fff001fede1 = t475;
    *(uint64_t*)0x7fff001fede0 = v5045;

    // 0x1407bb732: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5292;

    // 0x1407bb755: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xb8;
    *(uint8_t*)0x7fff001fee06 = 0x61;
    *(uint8_t*)0x7fff001fee05 = 0x15;
    *(uint8_t*)0x7fff001fee04 = 0x2e;
    *(uint8_t*)0x7fff001fee03 = 0x43;
    *(uint8_t*)0x7fff001fee02 = 0x7;
    *(uint8_t*)0x7fff001fee01 = 0x63;
    *(uint64_t*)0x7fff001fee00 = v5333;

    // 0x1407bb767: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5350;

    // 0x1407bb79a: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xea;
    *(uint8_t*)0x7fff001fed16 = 0x88;
    *(uint8_t*)0x7fff001fed15 = 0xf6;
    *(uint8_t*)0x7fff001fed14 = 0xfc;
    *(uint8_t*)0x7fff001fed13 = 0xdb;
    *(uint8_t*)0x7fff001fed12 = 0x1a;
    *(uint8_t*)0x7fff001fed11 = 0x6;
    *(uint64_t*)0x7fff001fed10 = v5421;

    // 0x1407bb830: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v5594;

    // 0x1407bb89b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t483;
    *(uint8_t*)0x7fff001fed4e = t484;
    *(uint8_t*)0x7fff001fed4d = t485;
    *(uint8_t*)0x7fff001fed4c = t486;
    *(uint8_t*)0x7fff001fed4b = t487;
    *(uint8_t*)0x7fff001fed4a = t488;
    *(uint8_t*)0x7fff001fed49 = t489;
    *(uint64_t*)0x7fff001fed48 = v5714;

    // 0x1407bb8bc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t490;
    *(uint8_t*)0x7fff001fed5e = t491;
    *(uint8_t*)0x7fff001fed5d = t492;
    *(uint8_t*)0x7fff001fed5c = t493;
    *(uint8_t*)0x7fff001fed5b = t494;
    *(uint8_t*)0x7fff001fed5a = t495;
    *(uint8_t*)0x7fff001fed59 = t496;
    *(uint64_t*)0x7fff001fed58 = v5754;

    // 0x1407bb8df: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5803;

    // 0x1407bb8f7: mov ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t497;

    // 0x1407bb990: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t498;
    *(uint8_t*)0x7fff001fed66 = t499;
    *(uint8_t*)0x7fff001fed65 = t500;
    *(uint8_t*)0x7fff001fed64 = t501;
    *(uint8_t*)0x7fff001fed63 = t502;
    *(uint8_t*)0x7fff001fed62 = t503;
    *(uint8_t*)0x7fff001fed61 = t504;
    *(uint64_t*)0x7fff001fed60 = v5996;

    // 0x1407bb9b1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t505;
    *(uint8_t*)0x7fff001fed6e = t506;
    *(uint8_t*)0x7fff001fed6d = t507;
    *(uint8_t*)0x7fff001fed6c = t508;
    *(uint8_t*)0x7fff001fed6b = t509;
    *(uint8_t*)0x7fff001fed6a = t510;
    *(uint8_t*)0x7fff001fed69 = t511;
    *(uint64_t*)0x7fff001fed68 = v6036;

    // 0x1407bb9c2: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t512;
    *(uint8_t*)0x7fff001fed46 = t513;
    *(uint8_t*)0x7fff001fed45 = t514;
    *(uint8_t*)0x7fff001fed44 = t515;
    *(uint8_t*)0x7fff001fed43 = t388;
    *(uint8_t*)0x7fff001fed42 = t389;
    *(uint8_t*)0x7fff001fed41 = t390;
    *(uint64_t*)0x7fff001fed40 = v5847;

    // 0x1407bb9fb: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t516;
    *(uint8_t*)0x7fff001fed76 = t517;
    *(uint8_t*)0x7fff001fed75 = t518;
    *(uint8_t*)0x7fff001fed74 = t519;
    *(uint8_t*)0x7fff001fed73 = t520;
    *(uint8_t*)0x7fff001fed72 = t521;
    *(uint8_t*)0x7fff001fed71 = t522;
    *(uint64_t*)0x7fff001fed70 = v6127;

    // 0x1407bba11: movzx ecx, cl
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1407bba1a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6174;

    // 0x1407bba4d: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t525;
    *(uint8_t*)0x7fff001fed26 = t526;
    *(uint8_t*)0x7fff001fed25 = t527;
    *(uint8_t*)0x7fff001fed24 = t528;
    *(uint8_t*)0x7fff001fed23 = t529;
    *(uint8_t*)0x7fff001fed22 = t530;
    *(uint8_t*)0x7fff001fed21 = t531;
    *(uint64_t*)0x7fff001fed20 = v6245;

    // 0x1407bba71: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6295;

    // 0x1407bbb80: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6606;

    // 0x1407bbc7c: movzx eax, al
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x1407bbc85: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6913;

    // 0x1407bbcbc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xbe;
    *(uint8_t*)0x7fff001fedbe = 0xbf;
    *(uint8_t*)0x7fff001fedbd = 0xc1;
    *(uint8_t*)0x7fff001fedbc = 0xad;
    *(uint8_t*)0x7fff001fedbb = 0x44;
    *(uint8_t*)0x7fff001fedba = 0xda;
    *(uint8_t*)0x7fff001fedb9 = 0x95;
    *(uint64_t*)0x7fff001fedb8 = v6986;

    // 0x1407bbcfb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v7076;

    // 0x1407bbe24: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xffffc23d;

    // 0x1407bbe4b: cmp edx, r15d
    *(bytes<0>*)<sym> = 0xfffffec0;

    // 0x1407bbe53: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x140;

    // 0x1407bbec8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7669;

    // 0x1407bbee7: or r11d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x1407bbf1f: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t542;
    *(uint8_t*)0x7fff001fee46 = t543;
    *(uint8_t*)0x7fff001fee45 = t544;
    *(uint8_t*)0x7fff001fee44 = t545;
    *(uint8_t*)0x7fff001fee43 = t546;
    *(uint8_t*)0x7fff001fee42 = t547;
    *(uint8_t*)0x7fff001fee41 = t548;
    *(uint64_t*)0x7fff001fee40 = v7772;

    // 0x1407bbf22: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t549;
    *(uint8_t*)0x7fff001fee4e = t550;
    *(uint8_t*)0x7fff001fee4d = t551;
    *(uint8_t*)0x7fff001fee4c = t552;
    *(uint8_t*)0x7fff001fee4b = t553;
    *(uint8_t*)0x7fff001fee4a = t554;
    *(uint8_t*)0x7fff001fee49 = t555;
    *(uint64_t*)0x7fff001fee48 = v7648;

    // 0x1407bbf2d: and edi, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1407bbf33: or eax, edi
    *(bytes<0>*)<sym> = t557;

    // 0x1407bbf35: and eax, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x1407bbf3b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t559;
    *(uint8_t*)0x7fff001fedc6 = t560;
    *(uint8_t*)0x7fff001fedc5 = t561;
    *(uint8_t*)0x7fff001fedc4 = t562;
    *(uint8_t*)0x7fff001fedc3 = t563;
    *(uint8_t*)0x7fff001fedc2 = t564;
    *(uint8_t*)0x7fff001fedc1 = t565;
    *(uint64_t*)0x7fff001fedc0 = v7826;

    // 0x1407bbf62: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t566;
    *(uint8_t*)0x7fff001fee76 = t567;
    *(uint8_t*)0x7fff001fee75 = t568;
    *(uint8_t*)0x7fff001fee74 = t569;
    *(uint8_t*)0x7fff001fee73 = t570;
    *(uint8_t*)0x7fff001fee72 = t571;
    *(uint8_t*)0x7fff001fee71 = t572;
    *(uint64_t*)0x7fff001fee70 = v7860;

    // 0x1407bbf95: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7914;

    // 0x1407bbfa6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7953;

    // 0x1407bbfcd: mov qword ptr [r10 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7987;

    // 0x1407bc0c3: cmp rbx, r11
    *(bytes<0>*)<sym> = t573;

    // 0x1407bc0c6: adc r12d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x1407bc103: mov qword ptr [r15 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t575;
    *(uint8_t*)0x7fff001feeee = t576;
    *(uint8_t*)0x7fff001feeed = t577;
    *(uint8_t*)0x7fff001feeec = t578;
    *(uint8_t*)0x7fff001feeeb = t579;
    *(uint8_t*)0x7fff001feeea = t580;
    *(uint8_t*)0x7fff001feee9 = t581;
    *(uint64_t*)0x7fff001feee8 = v8352;

    // 0x1407bc12e: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t582;
    *(uint8_t*)0x7fff001fef2e = t583;
    *(uint8_t*)0x7fff001fef2d = t584;
    *(uint8_t*)0x7fff001fef2c = t585;
    *(uint8_t*)0x7fff001fef2b = t586;
    *(uint8_t*)0x7fff001fef2a = t587;
    *(uint8_t*)0x7fff001fef29 = t588;
    *(uint64_t*)0x7fff001fef28 = v8389;

    // 0x1407bc1be: cmp rcx, rdx
    *(bytes<0>*)<sym> = t589;

    // 0x1407bc1c1: adc edi, esi
    *(bytes<0>*)<sym> = t590;

    // 0x1407bc1f9: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t591;
    *(uint8_t*)0x7fff001fef36 = t592;
    *(uint8_t*)0x7fff001fef35 = t593;
    *(uint8_t*)0x7fff001fef34 = t594;
    *(uint8_t*)0x7fff001fef33 = t595;
    *(uint8_t*)0x7fff001fef32 = t596;
    *(uint8_t*)0x7fff001fef31 = t597;
    *(uint64_t*)0x7fff001fef30 = v8664;

    // 0x1407bc227: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t598;
    *(uint8_t*)0x7fff001fef3e = t599;
    *(uint8_t*)0x7fff001fef3d = t600;
    *(uint8_t*)0x7fff001fef3c = t601;
    *(uint8_t*)0x7fff001fef3b = t602;
    *(uint8_t*)0x7fff001fef3a = t603;
    *(uint8_t*)0x7fff001fef39 = t604;
    *(uint64_t*)0x7fff001fef38 = v8701;

    // 0x1407bc251: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t605;
    *(uint8_t*)0x7fff001fef46 = t606;
    *(uint8_t*)0x7fff001fef45 = t607;
    *(uint8_t*)0x7fff001fef44 = t608;
    *(uint8_t*)0x7fff001fef43 = t609;
    *(uint8_t*)0x7fff001fef42 = t610;
    *(uint8_t*)0x7fff001fef41 = t611;
    *(uint64_t*)0x7fff001fef40 = v8732;

    // 0x1407bc27b: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v8763;

    // 0x1407bc2a6: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8794;

    // 0x1407bc378: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa9;
    *(uint8_t*)0x7fff001fefde = 0xaf;
    *(uint8_t*)0x7fff001fefdd = 0x53;
    *(uint8_t*)0x7fff001fefdc = 0x9b;
    *(uint8_t*)0x7fff001fefdb = 0xaf;
    *(uint8_t*)0x7fff001fefda = 0xdd;
    *(uint8_t*)0x7fff001fefd9 = 0xc0;
    *(uint64_t*)0x7fff001fefd8 = v9027;

    // 0x1407bc3a0: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t619;
    *(uint8_t*)0x7fff001fefe6 = t620;
    *(uint8_t*)0x7fff001fefe5 = t621;
    *(uint8_t*)0x7fff001fefe4 = t622;
    *(uint8_t*)0x7fff001fefe3 = t623;
    *(uint8_t*)0x7fff001fefe2 = t624;
    *(uint8_t*)0x7fff001fefe1 = t625;
    *(uint64_t*)0x7fff001fefe0 = v9070;

    // 0x14043c1be: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x14043c1c3;

    // 0x14043c1cb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x14043c1cf;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t626;
    *(uint8_t*)0xfe35733f51df717f = t626;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t627;
    *(uint8_t*)0xfe35733f51df717f = t627;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t628;
    *(uint8_t*)0xfe35733f51df717f = t628;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t629;
    *(uint8_t*)0xfe35733f51df717f = t629;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t630;
    *(uint8_t*)0xfe35733f51df717f = t630;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t631;
    *(uint8_t*)0xfe35733f51df717f = t631;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t632;
    *(uint8_t*)0xfe35733f51df717f = t632;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t633;
    *(uint8_t*)0xfe35733f51df717f = t633;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t634;
    *(uint8_t*)0xfe35733f51df717f = t634;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t635;
    *(uint8_t*)0xfe35733f51df717f = t635;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t636;
    *(uint8_t*)0xfe35733f51df717f = t636;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t637;
    *(uint8_t*)0xfe35733f51df717f = t637;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t638;
    *(uint8_t*)0xfe35733f51df717f = t638;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t639;
    *(uint8_t*)0xfe35733f51df717f = t639;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t640;
    *(uint8_t*)0xfe35733f51df717f = t640;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t641;
    *(uint8_t*)0xfe35733f51df717f = t641;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t642;
    *(uint8_t*)0xfe35733f51df717f = t642;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t643;
    *(uint8_t*)0xfe35733f51df717f = t643;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t644;
    *(uint8_t*)0xfe35733f51df717f = t644;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t645;
    *(uint8_t*)0xfe35733f51df717f = t645;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t646;
    *(uint8_t*)0xfe35733f51df717f = t646;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t647;
    *(uint8_t*)0xfe35733f51df717f = t647;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t648;
    *(uint8_t*)0xfe35733f51df717f = t648;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t649;
    *(uint8_t*)0xfe35733f51df717f = t649;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t650;
    *(uint8_t*)0xfe35733f51df717f = t650;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t651;
    *(uint8_t*)0xfe35733f51df717f = t651;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t652;
    *(uint8_t*)0xfe35733f51df717f = t652;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t653;
    *(uint8_t*)0xfe35733f51df717f = t653;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t654;
    *(uint8_t*)0xfe35733f51df717f = t654;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t655;
    *(uint8_t*)0xfe35733f51df717f = t655;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t656;
    *(uint8_t*)0xfe35733f51df717f = t656;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t657;
    *(uint8_t*)0xfe35733f51df717f = t657;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t658;
    *(uint8_t*)0xfe35733f51df717f = t658;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t659;
    *(uint8_t*)0xfe35733f51df717f = t659;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t660;
    *(uint8_t*)0xfe35733f51df717f = t660;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t661;
    *(uint8_t*)0xfe35733f51df717f = t661;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t662;
    *(uint8_t*)0xfe35733f51df717f = t662;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t663;
    *(uint8_t*)0xfe35733f51df717f = t663;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t664;
    *(uint8_t*)0xfe35733f51df717f = t664;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t665;
    *(uint8_t*)0xfe35733f51df717f = t665;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t666;
    *(uint8_t*)0xfe35733f51df717f = t666;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t667;
    *(uint8_t*)0xfe35733f51df717f = t667;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t668;
    *(uint8_t*)0xfe35733f51df717f = t668;
```
