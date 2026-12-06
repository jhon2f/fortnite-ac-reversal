# Devirtualized pseudocode — chain driver_1403c22c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c22c6` |
| seed | `0x5c33a09f5b50478b` |
| insns_emulated | `3608` |
| expected_insns | `1192` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd36bd25bbf05386c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1112 |
| raw mem_writes | 6286 |
| stmts after lifting | 2828 |
| constant-only writes before fold | 1565 |
| constant-only writes after fold  | 1565 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 873 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.16 |

## Final register state (meta.final_regs)

```
   rax = 0xe076a2a09d959d27
   rcx = 0xe78726cf4b92eb44
   rdx = 0xd36bd25bbf05263e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd36bd25bbf05386e
```

## CSE common sub-expressions

```
    t1 = (v3405 - v2842)
    t2 = (v4690 ^ v4686)
    t3 = (v4692 * v4686)
    t4 = (v4703 >> 0x3c)
    t5 = (v4712 >> 0x20)
    t6 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
    t7 = (v4721 ^ v4699)
    t8 = (v4737 ^ v4735)
    t9 = (v4739 * v4735)
   t10 = (v4750 >> 0x3c)
   t11 = (v4759 >> 0x20)
   t12 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t13 = (v4728 * v4686)
   t14 = (v4768 ^ v4746)
   t15 = (v4779 * v4735)
   t16 = (v4775 ^ v4786)
   t17 = (v4799 ^ v4797)
   t18 = (v4801 * v4797)
   t19 = (v4812 >> 0x3c)
   t20 = (v4821 >> 0x20)
   t21 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t22 = (v4837 + v4790)
   t23 = (v4830 ^ v4808)
   t24 = (v4847 * v4797)
   t25 = (v4854 ^ v4786)
   t26 = (v4865 ^ v4858)
   t27 = (v4876 ^ v4874)
   t28 = (v4878 * v4874)
   t29 = (v4889 >> 0x3c)
   t30 = (v4898 >> 0x20)
   t31 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t32 = (v4907 ^ v4885)
   t33 = (v4914 * v4874)
   t34 = (v4921 ^ v4786)
   t35 = (v4932 ^ v4925)
   t36 = (v4934 | v4867)
   t37 = concat(0x0, ((v5053 == 1) ? 0x1 : 0x0))
   t38 = (v5059 ^ v5057)
   t39 = (v5061 * v5057)
   t40 = (v5072 >> 0x3c)
   t41 = (v5081 >> 0x20)
   t42 = (v5083 >> (zext<64>(extract<7:0>(v5074)) & 0x3f))
   t43 = (v5090 ^ v5068)
   t44 = (v5097 * v5057)
   t45 = (v5104 ^ v4786)
   t46 = concat(0x0, ((v5123 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5129)
   t48 = (v4839 * v5137)
   t49 = (v5365 - v5339)
   t50 = (v5540 - v5547)
   t51 = (v5563 + v5555)
   t52 = (v5589 ^ v5585)
   t53 = (v5591 * v5585)
   t54 = (v5602 >> 0x3c)
   t55 = (v5611 >> 0x20)
   t56 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t57 = (v5629 ^ v5627)
   t58 = (v5633 * v5627)
   t59 = (v5644 >> 0x3c)
   t60 = (v5653 >> 0x20)
   t61 = (v5655 >> (zext<64>(extract<7:0>(v5646)) & 0x3f))
   t62 = (v5620 ^ v5598)
   t63 = (v5669 * v5585)
   t64 = (v5662 ^ v5640)
   t65 = (v5680 * v5627)
   t66 = (v5724 - v5577)
   t67 = (v5687 ^ v5676)
   t68 = (v5776 ^ v5772)
   t69 = (v5778 * v5772)
   t70 = (v5789 >> 0x3c)
   t71 = (v5798 >> 0x20)
   t72 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t73 = (v5807 ^ v5785)
   t74 = (v5831 * v5772)
   t75 = (v5838 ^ v5676)
   t76 = (v5865 ^ v5863)
   t77 = (v5867 * v5863)
   t78 = (v5878 >> 0x3c)
   t79 = (v5887 >> 0x20)
   t80 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t81 = (v5896 ^ v5874)
   t82 = (v5903 * v5863)
   t83 = (v5910 ^ v5676)
   t84 = concat(0x3, ((v5929 == 1) ? 0x1 : 0x0))
   t85 = (v6044 ^ v6042)
   t86 = (v6046 * v6042)
   t87 = (v6057 >> 0x3c)
   t88 = (v6066 >> 0x20)
   t89 = (v6068 >> (zext<64>(extract<7:0>(v6059)) & 0x3f))
   t90 = (v6075 ^ v6053)
   t91 = (v6118 * v6042)
   t92 = (v6125 ^ v5676)
   t93 = (v6147 - v5577)
   t94 = (v6169 ^ v6165)
   t95 = (v6171 * v6165)
   t96 = (v6182 >> 0x3c)
   t97 = (v6191 >> 0x20)
   t98 = (v6193 >> (zext<64>(extract<7:0>(v6184)) & 0x3f))
   t99 = (v6207 + v6157)
  t100 = (v6200 ^ v6178)
  t101 = (v6217 * v6165)
  t102 = (v6230 ^ v6228)
  t103 = (v6232 * v6228)
  t104 = (v6243 >> 0x3c)
  t105 = (v6252 >> 0x20)
  t106 = (v6254 >> (zext<64>(extract<7:0>(v6245)) & 0x3f))
  t107 = (v6261 ^ v6239)
  t108 = (v6268 * v6228)
  t109 = concat(0x7376ae58c65db5, ((v5857 == 1) ? 0x1 : 0x0))
  t110 = concat(0x7376ae58c65db5, (((v5857 == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x7376ae58c65db5, ((((v5857 == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)) & ((v5929 == 1) ? 0x1 : 0x0)))
  t112 = zext<?>(v6296)
  t113 = (v6342 - v6334)
  t114 = (v6275 ^ v6224)
  t115 = (v6392 ^ v6390)
  t116 = (v6394 * v6390)
  t117 = (v6405 >> 0x3c)
  t118 = (v6414 >> 0x20)
  t119 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t120 = (v6423 ^ v6401)
  t121 = (v6447 * v6390)
  t122 = (v6454 ^ v6224)
  t123 = concat(0x14000fc, ((v6473 == 1) ? 0x1 : 0x0))
  t124 = (v6483 ^ v6481)
  t125 = (v6485 * v6481)
  t126 = (v6496 >> 0x3c)
  t127 = (v6505 >> 0x20)
  t128 = (v6507 >> (zext<64>(extract<7:0>(v6498)) & 0x3f))
  t129 = (v6514 ^ v6492)
  t130 = (v6521 * v6481)
  t131 = (v6528 ^ v6224)
  t132 = concat(extract<63:8>(v6532), ((v6547 == 1) ? 0x1 : 0x0))
  t133 = (v6626 ^ v6624)
  t134 = (v6628 * v6624)
  t135 = (v6639 >> 0x3c)
  t136 = (v6648 >> 0x20)
  t137 = (v6650 >> (zext<64>(extract<7:0>(v6641)) & 0x3f))
  t138 = concat(extract<63:8>(v6167), 0x2e)
  t139 = (v6657 ^ v6635)
  t140 = (v6672 * v6624)
  t141 = (v6679 ^ v6224)
  t142 = (v6701 - v5577)
  t143 = (v6735 + v6727)
  t144 = (v6334 + v2792)
  t145 = zext<?>(v6761)
  t146 = concat(extract<63:8>(v6762), (((v6473 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v6762), ((((v6473 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)) & ((v6547 == 1) ? 0x1 : 0x0)))
  t148 = zext<?>(v6779)
  t149 = (v6753 + v6806)
  t150 = (v6837 - v6839)
  t151 = (v6849 * v6841)
  t152 = (v6839 + v6851)
  t153 = (v6859 - v6866)
  t154 = (v6882 + v6874)
  t155 = -(v6866)
  t156 = (v6841 - v6970)
  t157 = (v7064 - v2818)
  t158 = (v7079 + v7071)
  t159 = (v7093 & v7089)
  t160 = (v7095 + v7095)
  t161 = (v7089 + v7091)
  t162 = (v7110 - v7102)
  t163 = (v7134 & v7132)
  t164 = (v7118 & v7132)
  t165 = (v7150 >> 0x23)
  t166 = (v7091 >> 0x22)
  t167 = zext<?>(v7166)
  t168 = (v7120 & v7132)
  t169 = concat(0x0, (((~(v7190) & ~(v7194)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7208)
  t171 = zext<?>(v7248)
  t172 = zext<?>(v7257)
  t173 = zext<?>(v7266)
  t174 = (v7267 << 0x23)
  t175 = (v7275 | v7174)
  t176 = (v7289 - v7282)
  t177 = (v7335 + v7282)
  t178 = (v7282 - v7347)
  t179 = (v7565 - v7563)
  t180 = (v7584 + v7563)
  t181 = concat(0x0, ((v5766 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((v5766 == 1) ? 0x1 : 0x0) & ((v5929 == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, ((((v5766 == 1) ? 0x1 : 0x0) & ((v5929 == 1) ? 0x1 : 0x0)) & ((v5857 == 1) ? 0x1 : 0x0)))
  t184 = zext<?>(v7806)
  t185 = concat(0x0, ((v6473 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, (((v6473 == 1) ? 0x1 : 0x0) & ((v6547 == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, ((((v6473 == 1) ? 0x1 : 0x0) & ((v6547 == 1) ? 0x1 : 0x0)) & ((v6384 == 1) ? 0x1 : 0x0)))
  t188 = zext<?>(v7840)
  t189 = (v7934 - v7941)
  t190 = (v7951 + v7943)
  t191 = -(v7941)
  t192 = (v8135 - v3000)
  t193 = (v8156 * v8158)
  t194 = (v8175 * v8158)
  t195 = (v8181 * v8158)
  t196 = (v8212 - v8214)
  t197 = (v8214 + v2792)
  t198 = (v8259 + v8183)
  t199 = (v8281 + v8273)
  t200 = (v8305 + v8297)
  t201 = (v8327 + v8319)
  t202 = (v8349 + v8341)
  t203 = (v8351 + 0x4caae)
  t204 = (v8390 + v8382)
  t205 = (v8400 - v8246)
  t206 = (v8427 * v8438)
  t207 = (v8482 - v8475)
  t208 = (v8492 + v8484)
  t209 = (v8504 + v8512)
  t210 = (v8544 - v8537)
  t211 = (v8554 + v8546)
  t212 = (v8566 + v8574)
  t213 = (v8606 - v8599)
  t214 = (v8616 + v8608)
  t215 = (v8632 + v8626)
  t216 = (v8680 + v8682)
  t217 = (v8692 - v8684)
  t218 = (v8672 + v8694)
  t219 = -(v8684)
  t220 = (v8752 - v8744)
  t221 = (v8801 + v8238)
  t222 = (v8832 + v6683)
  t223 = (v8177 + v3324)
  t224 = (v8915 + v8907)
  t225 = (v8917 + v6816)
  t226 = (v9075 * v9073)
  t227 = (v9081 >> 0x20)
  t228 = (v9090 >> 0x3c)
  t229 = (v9083 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
  t230 = (v9099 ^ v9077)
  t231 = (v9106 * v9073)
  t232 = (v9113 ^ v9017)
  t233 = concat(extract<63:8>(v9011), 0x0)
  t234 = (v9128 * v9117)
  t235 = (v9134 ^ v9017)
  t236 = (v9136 ^ v9130)
  t237 = (v9150 * v9117)
  t238 = (v9156 - v9152)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2054)
  t254 = extract<55:48>(v2054)
  t255 = extract<47:40>(v2054)
  t256 = extract<39:32>(v2054)
  t257 = extract<31:24>(v2054)
  t258 = extract<23:16>(v2054)
  t259 = extract<15:8>(v2054)
  t260 = extract<63:56>(v2058)
  t261 = extract<55:48>(v2058)
  t262 = extract<47:40>(v2058)
  t263 = extract<39:32>(v2058)
  t264 = extract<31:24>(v2058)
  t265 = extract<23:16>(v2058)
  t266 = extract<15:8>(v2058)
  t267 = extract<63:56>(v2056)
  t268 = extract<55:48>(v2056)
  t269 = extract<47:40>(v2056)
  t270 = extract<39:32>(v2056)
  t271 = extract<31:24>(v2056)
  t272 = extract<23:16>(v2056)
  t273 = extract<15:8>(v2056)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2053)
  t282 = extract<55:48>(v2053)
  t283 = extract<47:40>(v2053)
  t284 = extract<39:32>(v2053)
  t285 = extract<31:24>(v2053)
  t286 = extract<23:16>(v2053)
  t287 = extract<15:8>(v2053)
  t288 = extract<63:56>(v2055)
  t289 = extract<55:48>(v2055)
  t290 = extract<47:40>(v2055)
  t291 = extract<39:32>(v2055)
  t292 = extract<31:24>(v2055)
  t293 = extract<23:16>(v2055)
  t294 = extract<15:8>(v2055)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v2403)
  t303 = extract<55:48>(v2403)
  t304 = extract<47:40>(v2403)
  t305 = extract<39:32>(v2403)
  t306 = extract<31:24>(v2403)
  t307 = extract<23:16>(v2403)
  t308 = extract<15:8>(v2403)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2805)
  t324 = extract<55:48>(v2805)
  t325 = extract<47:40>(v2805)
  t326 = extract<39:32>(v2805)
  t327 = extract<31:24>(v2805)
  t328 = extract<23:16>(v2805)
  t329 = extract<15:8>(v2805)
  t330 = extract<63:56>(v2818)
  t331 = extract<55:48>(v2818)
  t332 = extract<47:40>(v2818)
  t333 = extract<39:32>(v2818)
  t334 = extract<31:24>(v2818)
  t335 = extract<23:16>(v2818)
  t336 = extract<15:8>(v2818)
  t337 = extract<63:56>(v3015)
  t338 = extract<55:48>(v3015)
  t339 = extract<47:40>(v3015)
  t340 = extract<39:32>(v3015)
  t341 = extract<31:24>(v3015)
  t342 = extract<23:16>(v3015)
  t343 = extract<15:8>(v3015)
  t344 = extract<63:56>(v3028)
  t345 = extract<55:48>(v3028)
  t346 = extract<47:40>(v3028)
  t347 = extract<39:32>(v3028)
  t348 = extract<31:24>(v3028)
  t349 = extract<23:16>(v3028)
  t350 = extract<15:8>(v3028)
  t351 = extract<63:56>(v3071)
  t352 = extract<55:48>(v3071)
  t353 = extract<47:40>(v3071)
  t354 = extract<39:32>(v3071)
  t355 = extract<31:24>(v3071)
  t356 = extract<23:16>(v3071)
  t357 = extract<15:8>(v3071)
  t358 = extract<63:56>(v3097)
  t359 = extract<55:48>(v3097)
  t360 = extract<47:40>(v3097)
  t361 = extract<39:32>(v3097)
  t362 = extract<31:24>(v3097)
  t363 = extract<23:16>(v3097)
  t364 = extract<15:8>(v3097)
  t365 = extract<63:56>(v3110)
  t366 = extract<55:48>(v3110)
  t367 = extract<47:40>(v3110)
  t368 = extract<39:32>(v3110)
  t369 = extract<31:24>(v3110)
  t370 = extract<23:16>(v3110)
  t371 = extract<15:8>(v3110)
  t372 = extract<63:56>(v3123)
  t373 = extract<55:48>(v3123)
  t374 = extract<47:40>(v3123)
  t375 = extract<39:32>(v3123)
  t376 = extract<31:24>(v3123)
  t377 = extract<23:16>(v3123)
  t378 = extract<15:8>(v3123)
  t379 = extract<63:56>(v3136)
  t380 = extract<55:48>(v3136)
  t381 = extract<47:40>(v3136)
  t382 = extract<39:32>(v3136)
  t383 = extract<31:24>(v3136)
  t384 = extract<23:16>(v3136)
  t385 = extract<15:8>(v3136)
  t386 = extract<63:56>(v3149)
  t387 = extract<55:48>(v3149)
  t388 = extract<47:40>(v3149)
  t389 = extract<39:32>(v3149)
  t390 = extract<31:24>(v3149)
  t391 = extract<23:16>(v3149)
  t392 = extract<15:8>(v3149)
  t393 = extract<63:56>(v3162)
  t394 = extract<55:48>(v3162)
  t395 = extract<47:40>(v3162)
  t396 = extract<39:32>(v3162)
  t397 = extract<31:24>(v3162)
  t398 = extract<23:16>(v3162)
  t399 = extract<15:8>(v3162)
  t400 = (v5108 - v5115)
  t401 = (extract<31:0>(v5127) & extract<31:0>(v5055))
  t402 = extract<63:56>(v5130)
  t403 = extract<55:48>(v5130)
  t404 = extract<47:40>(v5130)
  t405 = extract<39:32>(v5130)
  t406 = extract<31:24>(v5129)
  t407 = extract<23:16>(v5129)
  t408 = extract<15:8>(v5129)
  t409 = (v5751 - v5758)
  t410 = ((v5766 == 1) ? 0x1 : 0x0)
  t411 = extract<63:56>(v5814)
  t412 = extract<55:48>(v5814)
  t413 = extract<47:40>(v5814)
  t414 = extract<39:32>(v5814)
  t415 = extract<31:24>(v5814)
  t416 = extract<23:16>(v5814)
  t417 = extract<15:8>(v5814)
  t418 = (v5842 - v5849)
  t419 = (v5914 - v5921)
  t420 = extract<63:56>(v5931)
  t421 = extract<55:48>(v5931)
  t422 = extract<47:40>(v5931)
  t423 = extract<39:32>(v5931)
  t424 = extract<31:24>(v5931)
  t425 = extract<23:16>(v5931)
  t426 = extract<15:8>(v5931)
  t427 = extract<63:56>(v5946)
  t428 = extract<55:48>(v5946)
  t429 = extract<47:40>(v5946)
  t430 = extract<39:32>(v5946)
  t431 = extract<31:24>(v5946)
  t432 = extract<23:16>(v5946)
  t433 = extract<15:8>(v5946)
  t434 = extract<63:56>(v5978)
  t435 = extract<55:48>(v5978)
  t436 = extract<47:40>(v5978)
  t437 = extract<39:32>(v5978)
  t438 = extract<31:24>(v5978)
  t439 = extract<23:16>(v5978)
  t440 = extract<15:8>(v5978)
  t441 = extract<63:56>(v5991)
  t442 = extract<55:48>(v5991)
  t443 = extract<47:40>(v5991)
  t444 = extract<39:32>(v5991)
  t445 = extract<31:24>(v5991)
  t446 = extract<23:16>(v5991)
  t447 = extract<15:8>(v5991)
  t448 = extract<63:56>(v6006)
  t449 = extract<55:48>(v6006)
  t450 = extract<47:40>(v6006)
  t451 = extract<39:32>(v6006)
  t452 = extract<31:24>(v6006)
  t453 = extract<23:16>(v6006)
  t454 = extract<15:8>(v6006)
  t455 = extract<63:56>(v6021)
  t456 = extract<55:48>(v6021)
  t457 = extract<47:40>(v6021)
  t458 = extract<39:32>(v6021)
  t459 = extract<31:24>(v6021)
  t460 = extract<23:16>(v6021)
  t461 = extract<15:8>(v6021)
  t462 = ((v5929 == 1) ? 0x1 : 0x0)
  t463 = extract<63:56>(v6129)
  t464 = extract<55:48>(v6129)
  t465 = extract<47:40>(v6129)
  t466 = extract<39:32>(v6129)
  t467 = extract<31:24>(v6129)
  t468 = extract<23:16>(v6129)
  t469 = extract<15:8>(v6129)
  t470 = ((((v5857 == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)) & ((v5929 == 1) ? 0x1 : 0x0))
  t471 = zext<?>(v6295)
  t472 = (v6369 - v6376)
  t473 = (v6458 - v6465)
  t474 = (v6532 - v6539)
  t475 = extract<63:56>(v6683)
  t476 = extract<55:48>(v6683)
  t477 = extract<47:40>(v6683)
  t478 = extract<39:32>(v6683)
  t479 = extract<31:24>(v6683)
  t480 = extract<23:16>(v6683)
  t481 = extract<15:8>(v6683)
  t482 = extract<31:0>(v6475)
  t483 = ((((v6473 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)) & ((v6547 == 1) ? 0x1 : 0x0))
  t484 = zext<?>(v6778)
  t485 = extract<63:56>(v6816)
  t486 = extract<55:48>(v6816)
  t487 = extract<47:40>(v6816)
  t488 = extract<39:32>(v6816)
  t489 = extract<31:24>(v6816)
  t490 = extract<23:16>(v6816)
  t491 = extract<15:8>(v6816)
  t492 = (extract<31:0>(v7159) & 0x125f5298)
  t493 = (v7174 - v7143)
  t494 = (extract<31:0>(v7196) | v7166)
  t495 = (v7143 - v7136)
  t496 = extract<63:56>(v6824)
  t497 = extract<55:48>(v6824)
  t498 = extract<47:40>(v6824)
  t499 = extract<39:32>(v6824)
  t500 = extract<31:24>(v6824)
  t501 = extract<23:16>(v6824)
  t502 = extract<15:8>(v6824)
  t503 = extract<63:56>(v7054)
  t504 = extract<55:48>(v7054)
  t505 = extract<47:40>(v7054)
  t506 = extract<39:32>(v7054)
  t507 = extract<31:24>(v7054)
  t508 = extract<23:16>(v7054)
  t509 = extract<15:8>(v7054)
  t510 = (extract<31:0>(v7152) + zext<?>(v7218))
  t511 = (v7248 - v7208)
  t512 = (v7257 + 0x192fa94c)
  t513 = extract<63:56>(v7401)
  t514 = extract<55:48>(v7401)
  t515 = extract<47:40>(v7401)
  t516 = extract<39:32>(v7401)
  t517 = extract<31:24>(v7401)
  t518 = extract<23:16>(v7401)
  t519 = extract<15:8>(v7401)
  t520 = extract<63:56>(v7339)
  t521 = extract<55:48>(v7339)
  t522 = extract<47:40>(v7339)
  t523 = extract<39:32>(v7339)
  t524 = extract<31:24>(v7339)
  t525 = extract<23:16>(v7339)
  t526 = extract<15:8>(v7339)
  t527 = extract<63:56>(v7588)
  t528 = extract<55:48>(v7588)
  t529 = extract<47:40>(v7588)
  t530 = extract<39:32>(v7588)
  t531 = extract<31:24>(v7588)
  t532 = extract<23:16>(v7588)
  t533 = extract<15:8>(v7588)
  t534 = ((((v5766 == 1) ? 0x1 : 0x0) & ((v5929 == 1) ? 0x1 : 0x0)) & ((v5857 == 1) ? 0x1 : 0x0))
  t535 = zext<?>(v7805)
  t536 = ((((v6473 == 1) ? 0x1 : 0x0) & ((v6547 == 1) ? 0x1 : 0x0)) & ((v6384 == 1) ? 0x1 : 0x0))
  t537 = zext<?>(v7839)
  t538 = extract<63:56>(v8081)
  t539 = extract<55:48>(v8081)
  t540 = extract<47:40>(v8081)
  t541 = extract<39:32>(v8081)
  t542 = extract<31:24>(v8081)
  t543 = extract<23:16>(v8081)
  t544 = extract<15:8>(v8081)
  t545 = extract<63:56>(v8137)
  t546 = extract<55:48>(v8137)
  t547 = extract<47:40>(v8137)
  t548 = extract<39:32>(v8137)
  t549 = extract<31:24>(v8137)
  t550 = extract<23:16>(v8137)
  t551 = extract<15:8>(v8137)
  t552 = extract<63:56>(v8160)
  t553 = extract<55:48>(v8160)
  t554 = extract<47:40>(v8160)
  t555 = extract<39:32>(v8160)
  t556 = extract<31:24>(v8160)
  t557 = extract<23:16>(v8160)
  t558 = extract<15:8>(v8160)
  t559 = extract<63:56>(v8238)
  t560 = extract<55:48>(v8238)
  t561 = extract<47:40>(v8238)
  t562 = extract<39:32>(v8238)
  t563 = extract<31:24>(v8238)
  t564 = extract<23:16>(v8238)
  t565 = extract<15:8>(v8238)
  t566 = extract<63:56>(v8450)
  t567 = extract<55:48>(v8450)
  t568 = extract<47:40>(v8450)
  t569 = extract<39:32>(v8450)
  t570 = extract<31:24>(v8450)
  t571 = extract<23:16>(v8450)
  t572 = extract<15:8>(v8450)
  t573 = extract<63:56>(v8516)
  t574 = extract<55:48>(v8516)
  t575 = extract<47:40>(v8516)
  t576 = extract<39:32>(v8516)
  t577 = extract<31:24>(v8516)
  t578 = extract<23:16>(v8516)
  t579 = extract<15:8>(v8516)
  t580 = extract<63:56>(v8578)
  t581 = extract<55:48>(v8578)
  t582 = extract<47:40>(v8578)
  t583 = extract<39:32>(v8578)
  t584 = extract<31:24>(v8578)
  t585 = extract<23:16>(v8578)
  t586 = extract<15:8>(v8578)
  t587 = extract<63:56>(v8640)
  t588 = extract<55:48>(v8640)
  t589 = extract<47:40>(v8640)
  t590 = extract<39:32>(v8640)
  t591 = extract<31:24>(v8640)
  t592 = extract<23:16>(v8640)
  t593 = extract<15:8>(v8640)
  t594 = extract<63:56>(v8782)
  t595 = extract<55:48>(v8782)
  t596 = extract<47:40>(v8782)
  t597 = extract<39:32>(v8782)
  t598 = extract<31:24>(v8782)
  t599 = extract<23:16>(v8782)
  t600 = extract<15:8>(v8782)
  t601 = extract<63:56>(v8811)
  t602 = extract<55:48>(v8811)
  t603 = extract<47:40>(v8811)
  t604 = extract<39:32>(v8811)
  t605 = extract<31:24>(v8811)
  t606 = extract<23:16>(v8811)
  t607 = extract<15:8>(v8811)
  t608 = extract<63:56>(v8840)
  t609 = extract<55:48>(v8840)
  t610 = extract<47:40>(v8840)
  t611 = extract<39:32>(v8840)
  t612 = extract<31:24>(v8840)
  t613 = extract<23:16>(v8840)
  t614 = extract<15:8>(v8840)
  t615 = extract<63:56>(v8981)
  t616 = extract<55:48>(v8981)
  t617 = extract<47:40>(v8981)
  t618 = extract<39:32>(v8981)
  t619 = extract<31:24>(v8981)
  t620 = extract<23:16>(v8981)
  t621 = extract<15:8>(v8981)
  t622 = extract<63:56>(v9011)
  t623 = extract<55:48>(v9011)
  t624 = extract<47:40>(v9011)
  t625 = extract<39:32>(v9011)
  t626 = extract<31:24>(v9011)
  t627 = extract<23:16>(v9011)
  t628 = extract<15:8>(v9011)
  t629 = extract<7:0>(v9152)
  t630 = (0x2 * extract<7:0>(v9152))
  t631 = (0x3 * extract<7:0>(v9152))
  t632 = (0x4 * extract<7:0>(v9152))
  t633 = (0x5 * extract<7:0>(v9152))
  t634 = (0x6 * extract<7:0>(v9152))
  t635 = (0x7 * extract<7:0>(v9152))
  t636 = (0x8 * extract<7:0>(v9152))
  t637 = (0x9 * extract<7:0>(v9152))
  t638 = (0xa * extract<7:0>(v9152))
  t639 = (0xb * extract<7:0>(v9152))
  t640 = (0xc * extract<7:0>(v9152))
  t641 = (0xd * extract<7:0>(v9152))
  t642 = (0xe * extract<7:0>(v9152))
  t643 = (0xf * extract<7:0>(v9152))
  t644 = (0x10 * extract<7:0>(v9152))
  t645 = (0x11 * extract<7:0>(v9152))
  t646 = (0x12 * extract<7:0>(v9152))
  t647 = (0x13 * extract<7:0>(v9152))
  t648 = (0x14 * extract<7:0>(v9152))
  t649 = (0x15 * extract<7:0>(v9152))
  t650 = (0x16 * extract<7:0>(v9152))
  t651 = (0x17 * extract<7:0>(v9152))
  t652 = (0x18 * extract<7:0>(v9152))
  t653 = (0x19 * extract<7:0>(v9152))
  t654 = (0x1a * extract<7:0>(v9152))
  t655 = (0x1b * extract<7:0>(v9152))
  t656 = (0x1c * extract<7:0>(v9152))
  t657 = (0x1d * extract<7:0>(v9152))
  t658 = (0x1e * extract<7:0>(v9152))
  t659 = (0x1f * extract<7:0>(v9152))
  t660 = (0x20 * extract<7:0>(v9152))
  t661 = (0x21 * extract<7:0>(v9152))
  t662 = (0x22 * extract<7:0>(v9152))
  t663 = (0x23 * extract<7:0>(v9152))
  t664 = (0x24 * extract<7:0>(v9152))
  t665 = (0x25 * extract<7:0>(v9152))
  t666 = (0x26 * extract<7:0>(v9152))
  t667 = (0x27 * extract<7:0>(v9152))
  t668 = (0x28 * extract<7:0>(v9152))
  t669 = (0x29 * extract<7:0>(v9152))
  t670 = (0x2a * extract<7:0>(v9152))
  t671 = (0x2b * extract<7:0>(v9152))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419681ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b29e92: mov rbp, rsp
    rbp = v2770;

    // 0x141b29e9c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b29ea7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b29eb0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b29ebc: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141b29ed8: mov rax, r14
    rax = v2842;

    // 0x141b29f18: mov rdi, rsi
    rdi = v2911;

    // 0x141b29f2e: mov r15, rsi
    r15 = v2932;

    // 0x141b29f4b: mov rax, rsi
    rax = v2953;

    // 0x141b29f4e: or rax, rdi
    rax = v2966;

    // 0x141b29f51: mov r10, rdi
    r10 = v2913;

    // 0x141b29f54: imul rcx, rax
    rcx = v2856;

    // 0x141b29f77: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141b29f83: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141b29f8f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b29f97: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141b29fbd: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141b29fcc: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141b29fdb: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141b29fea: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141b29ff6: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141b2a005: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141b2a014: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141b2a023: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141b2a05e: mov rdx, r11
    rdx = v3000;

    // 0x141b2a093: imul rsi, rax
    rsi = v3233;

    // 0x141b2a0b5: mov rdx, r14
    rdx = v2842;

    // 0x141b2a0cb: imul rsi, rax
    rsi = v3312;

    // 0x141b2a0cf: mov rdx, rdi
    rdx = v3043;

    // 0x141b2a0ff: mov rsi, rcx
    rsi = v3374;

    // 0x141b2a10f: mov rcx, rdi
    rcx = v3043;

    // 0x141b2a118: mov rax, r8
    rax = v3097;

    // 0x141b2a11b: sub rax, r14
    rax = t1;

    // 0x141b2a11e: mov rdi, r14
    rdi = v2842;

    // 0x141b2a125: mov r9, rsi
    r9 = v3376;

    // 0x141b2a128: sub rcx, rax
    rcx = v3397;

    // 0x141b2a13c: mov r12, r15
    r12 = v2934;

    // 0x141b2a13f: add rsi, rax
    rsi = v3417;

    // 0x141b2a142: lea rax, [rsi + rbp]
    rax = v2782;

    // 0x141b2a153: mov r15, r10
    r15 = v2975;

    // 0x141b2a16e: mov r14, r13
    r14 = v3041;

    // 0x141b2a2fc: mov r10, r9
    r10 = v3421;

    // 0x141b2a307: add rax, rdi
    rax = v3914;

    // 0x141b2a32e: mov r8, r13
    r8 = v3041;

    // 0x141b2a348: mov r9, rdx
    r9 = v3324;

    // 0x141b2a351: mov rsi, r12
    rsi = v3445;

    // 0x141b2a35f: sub r9, rdi
    r9 = v4035;

    // 0x141b2a37c: add rax, rdi
    rax = v4086;

    // 0x141b2a37f: mov r12, r15
    r12 = v3477;

    // 0x141b2a386: add rax, r8
    rax = v4105;

    // 0x141b2a3cc: sub r11, rdi
    r11 = v4191;

    // 0x141b2a3e9: sub rcx, r15
    rcx = v4233;

    // 0x141b2a3ec: sub rcx, rdi
    rcx = v4245;

    // 0x141b2a3fc: add rdi, r8
    rdi = v4147;

    // 0x141b2a3ff: add rdi, r15
    rdi = v4271;

    // 0x141b2a413: add rax, r9
    rax = v4289;

    // 0x141b2a43a: mov rax, qword ptr [rbp - 0x40]
    rax = v3521;

    // 0x141b2a446: mov rax, qword ptr [rbp - 0x20]
    rax = v3559;

    // 0x141b2a452: mov rax, qword ptr [rbp - 0x10]
    rax = v3597;

    // 0x141b2a45e: mov rax, qword ptr [rbp - 0x38]
    rax = v3635;

    // 0x141b2a46a: mov rax, qword ptr [rbp - 0x30]
    rax = v3673;

    // 0x141b2a476: mov rax, qword ptr [rbp - 0x28]
    rax = v3711;

    // 0x141b2a482: mov rax, qword ptr [rbp - 0x18]
    rax = v3749;

    // 0x141b2a48e: mov rax, qword ptr [rbp - 0x68]
    rax = v3787;

    // 0x141b2a49a: mov rax, qword ptr [rbp - 0x58]
    rax = v3825;

    // 0x141b2a4a6: mov rax, qword ptr [rbp - 0x70]
    rax = v3863;

    // 0x141b2a4bd: mov r8, r12
    r8 = v4113;

    // 0x141b2a50b: mov r12, rcx
    r12 = v4609;

    // 0x141b2a54c: mov rsi, rcx
    rsi = v4676;

    // 0x141b2a559: mov r10, qword ptr [rbp - 0x48]
    r10 = v3028;

    // 0x141b2a55d: mov rdi, r10
    rdi = v4688;

    // 0x141b2a560: xor rdi, rax
    rdi = t2;

    // 0x141b2a563: imul rdi, rax
    rdi = t3;

    // 0x141b2a567: mov rcx, rdi
    rcx = v4699;

    // 0x141b2a56a: shr rcx, 0x3c
    rcx = t4;

    // 0x141b2a56e: mov r9, rdi
    r9 = v4699;

    // 0x141b2a571: shr r9, 0x20
    r9 = t5;

    // 0x141b2a575: shr r9, cl
    r9 = t6;

    // 0x141b2a578: xor r9, rdi
    r9 = t7;

    // 0x141b2a585: mov r15, r10
    r15 = v4688;

    // 0x141b2a588: xor r15, r11
    r15 = t8;

    // 0x141b2a58b: imul r15, r11
    r15 = t9;

    // 0x141b2a58f: mov rcx, r15
    rcx = v4746;

    // 0x141b2a592: shr rcx, 0x3c
    rcx = t10;

    // 0x141b2a596: mov rdi, r15
    rdi = v4746;

    // 0x141b2a599: shr rdi, 0x20
    rdi = t11;

    // 0x141b2a59d: shr rdi, cl
    rdi = t12;

    // 0x141b2a5a0: imul r9, rax
    r9 = t13;

    // 0x141b2a5a4: xor rdi, r15
    rdi = t14;

    // 0x141b2a5a7: imul rdi, r11
    rdi = t15;

    // 0x141b2a5ab: xor r9, rdi
    r9 = t16;

    // 0x141b2a5b8: mov r15, r10
    r15 = v4688;

    // 0x141b2a5bb: xor r15, r11
    r15 = t17;

    // 0x141b2a5be: imul r15, r11
    r15 = t18;

    // 0x141b2a5c2: mov rcx, r15
    rcx = v4808;

    // 0x141b2a5c5: shr rcx, 0x3c
    rcx = t19;

    // 0x141b2a5c9: mov r13, r15
    r13 = v4808;

    // 0x141b2a5cc: shr r13, 0x20
    r13 = t20;

    // 0x141b2a5d0: shr r13, cl
    r13 = t21;

    // 0x141b2a5dd: add rdx, r9
    rdx = t22;

    // 0x141b2a5e0: xor r13, r15
    r13 = t23;

    // 0x141b2a5e3: imul r13, r11
    r13 = t24;

    // 0x141b2a5e7: xor r13, rdi
    r13 = t25;

    // 0x141b2a5f4: xor r9, r13
    r9 = t26;

    // 0x141b2a601: mov r15, r10
    r15 = v4688;

    // 0x141b2a604: xor r15, r11
    r15 = t27;

    // 0x141b2a607: imul r15, r11
    r15 = t28;

    // 0x141b2a60b: mov rcx, r15
    rcx = v4885;

    // 0x141b2a60e: shr rcx, 0x3c
    rcx = t29;

    // 0x141b2a612: mov r13, r15
    r13 = v4885;

    // 0x141b2a615: shr r13, 0x20
    r13 = t30;

    // 0x141b2a619: shr r13, cl
    r13 = t31;

    // 0x141b2a61c: xor r13, r15
    r13 = t32;

    // 0x141b2a61f: imul r13, r11
    r13 = t33;

    // 0x141b2a623: xor r13, rdi
    r13 = t34;

    // 0x141b2a630: xor rcx, r13
    rcx = t35;

    // 0x141b2a645: mov rax, qword ptr [rbp - 0x60]
    rax = v4638;

    // 0x141b2a671: or rcx, r9
    rcx = t36;

    // 0x141b2a674: sete r11b
    r11 = t37;

    // 0x141b2a682: mov r15, r10
    r15 = v4688;

    // 0x141b2a685: xor r15, r9
    r15 = t38;

    // 0x141b2a688: imul r15, r9
    r15 = t39;

    // 0x141b2a68c: mov rcx, r15
    rcx = v5068;

    // 0x141b2a68f: shr rcx, 0x3c
    rcx = t40;

    // 0x141b2a693: mov r13, r15
    r13 = v5068;

    // 0x141b2a696: shr r13, 0x20
    r13 = t41;

    // 0x141b2a69a: shr r13, cl
    r13 = t42;

    // 0x141b2a69d: xor r13, r15
    r13 = t43;

    // 0x141b2a6a0: imul r13, r9
    r13 = t44;

    // 0x141b2a6a4: xor r13, rdi
    r13 = t45;

    // 0x141b2a6b9: sete al
    rax = t46;

    // 0x141b2a6bc: and eax, r11d
    rax = t47;

    // 0x141b2a6bf: mov r8, rax
    r8 = v5130;

    // 0x141b2a6d3: mov rax, qword ptr [rbp - 0xb8]
    rax = v3084;

    // 0x141b2a6da: mov r15, rax
    r15 = v5152;

    // 0x141b2a6dd: xor r15, r11
    r15 = v5150;

    // 0x141b2a6e4: mov rcx, r15
    rcx = v5163;

    // 0x141b2a6eb: mov r9, r15
    r9 = v5163;

    // 0x141b2a6f5: mov r13, rax
    r13 = v5152;

    // 0x141b2a6f8: mov rsi, rax
    rsi = v5152;

    // 0x141b2a705: xor r13, rax
    r13 = v5196;

    // 0x141b2a70c: mov rcx, r13
    rcx = v5205;

    // 0x141b2a713: mov rdi, r13
    rdi = v5205;

    // 0x141b2a73b: mov rax, rsi
    rax = v5194;

    // 0x141b2a748: xor rax, r9
    rax = v5274;

    // 0x141b2a74f: mov rcx, rax
    rcx = v5283;

    // 0x141b2a756: mov r11, rax
    r11 = v5283;

    // 0x141b2a777: imul rdx, r8
    rdx = t48;

    // 0x141b2a77d: mov r8, qword ptr [rbp - 0x50]
    r8 = v3421;

    // 0x141b2a795: sub r11, rdx
    r11 = t49;

    // 0x141b2a7a2: mov r9, rsi
    r9 = v5194;

    // 0x141b2a7af: xor r9, r15
    r9 = v5390;

    // 0x141b2a7b6: mov rcx, r9
    rcx = v5399;

    // 0x141b2a7bd: mov r13, r9
    r13 = v5399;

    // 0x141b2a7ef: mov r8, rcx
    r8 = v5469;

    // 0x141b2a7f9: mov rax, rsi
    rax = v5194;

    // 0x141b2a806: xor rax, r9
    rax = v5491;

    // 0x141b2a80d: mov rcx, rax
    rcx = v5500;

    // 0x141b2a814: mov r15, rax
    r15 = v5500;

    // 0x141b2a828: add r11, rdx
    r11 = v5339;

    // 0x141b2a82b: sub r15, r11
    r15 = t50;

    // 0x141b2a838: add r13, r15
    r13 = t51;

    // 0x141b2a83f: add r13, r11
    r13 = v5547;

    // 0x141b2a84c: mov r15, qword ptr [rbp - 0x78]
    r15 = v2805;

    // 0x141b2a850: mov rdi, r15
    rdi = v5587;

    // 0x141b2a853: xor rdi, rdx
    rdi = t52;

    // 0x141b2a856: imul rdi, rdx
    rdi = t53;

    // 0x141b2a85a: mov rcx, rdi
    rcx = v5598;

    // 0x141b2a85d: shr rcx, 0x3c
    rcx = t54;

    // 0x141b2a861: mov rax, rdi
    rax = v5598;

    // 0x141b2a864: shr rax, 0x20
    rax = t55;

    // 0x141b2a868: shr rax, cl
    rax = t56;

    // 0x141b2a875: mov r11, r15
    r11 = v5587;

    // 0x141b2a878: mov rsi, r15
    rsi = v5587;

    // 0x141b2a87b: xor r11, r9
    r11 = t57;

    // 0x141b2a87e: imul r11, r9
    r11 = t58;

    // 0x141b2a882: mov rcx, r11
    rcx = v5640;

    // 0x141b2a885: shr rcx, 0x3c
    rcx = t59;

    // 0x141b2a889: mov r15, r11
    r15 = v5640;

    // 0x141b2a88c: shr r15, 0x20
    r15 = t60;

    // 0x141b2a890: shr r15, cl
    r15 = t61;

    // 0x141b2a893: xor rax, rdi
    rax = t62;

    // 0x141b2a896: imul rax, rdx
    rax = t63;

    // 0x141b2a89a: xor r15, r11
    r15 = t64;

    // 0x141b2a89d: imul r15, r9
    r15 = t65;

    // 0x141b2a8b0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3445;

    // 0x141b2a8c3: sub r12, r13
    r12 = t66;

    // 0x141b2a8d1: xor r15, rax
    r15 = t67;

    // 0x141b2a8ef: mov r8, rsi
    r8 = v5631;

    // 0x141b2a8f2: mov r9, rsi
    r9 = v5631;

    // 0x141b2a8f5: xor r9, rdx
    r9 = t68;

    // 0x141b2a8f8: imul r9, rdx
    r9 = t69;

    // 0x141b2a8fc: mov rcx, r9
    rcx = v5785;

    // 0x141b2a8ff: shr rcx, 0x3c
    rcx = t70;

    // 0x141b2a903: mov r11, r9
    r11 = v5785;

    // 0x141b2a906: shr r11, 0x20
    r11 = t71;

    // 0x141b2a90a: shr r11, cl
    r11 = t72;

    // 0x141b2a90d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3110;

    // 0x141b2a918: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4349;

    // 0x141b2a920: xor r11, r9
    r11 = t73;

    // 0x141b2a923: imul r11, rdx
    r11 = t74;

    // 0x141b2a927: xor r11, rax
    r11 = t75;

    // 0x141b2a945: mov r9, rsi
    r9 = v5631;

    // 0x141b2a948: xor r9, rdx
    r9 = t76;

    // 0x141b2a94b: imul r9, rdx
    r9 = t77;

    // 0x141b2a94f: mov rcx, r9
    rcx = v5874;

    // 0x141b2a952: shr rcx, 0x3c
    rcx = t78;

    // 0x141b2a956: mov r11, r9
    r11 = v5874;

    // 0x141b2a959: shr r11, 0x20
    r11 = t79;

    // 0x141b2a95d: shr r11, cl
    r11 = t80;

    // 0x141b2a960: xor r11, r9
    r11 = t81;

    // 0x141b2a963: imul r11, rdx
    r11 = t82;

    // 0x141b2a967: xor r11, rax
    r11 = t83;

    // 0x141b2a977: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3015;

    // 0x141b2a97e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4366;

    // 0x141b2a986: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3097;

    // 0x141b2a98d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4383;

    // 0x141b2a995: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3000;

    // 0x141b2a99c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4400;

    // 0x141b2a9a4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4417;

    // 0x141b2a9a8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3028;

    // 0x141b2a9b0: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3149;

    // 0x141b2a9b7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4434;

    // 0x141b2a9bf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3123;

    // 0x141b2a9c6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4451;

    // 0x141b2a9ce: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3136;

    // 0x141b2a9d5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4468;

    // 0x141b2a9dd: sete r14b
    r14 = t84;

    // 0x141b2a9ef: mov rsi, r8
    rsi = v5774;

    // 0x141b2a9f2: xor rsi, rdx
    rsi = t85;

    // 0x141b2a9f5: imul rsi, rdx
    rsi = t86;

    // 0x141b2a9f9: mov rcx, rsi
    rcx = v6053;

    // 0x141b2a9fc: shr rcx, 0x3c
    rcx = t87;

    // 0x141b2aa00: mov rdi, rsi
    rdi = v6053;

    // 0x141b2aa03: shr rdi, 0x20
    rdi = t88;

    // 0x141b2aa07: shr rdi, cl
    rdi = t89;

    // 0x141b2aa0a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4485;

    // 0x141b2aa12: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4502;

    // 0x141b2aa16: mov r8, qword ptr [rbp - 0x180]
    r8 = v3893;

    // 0x141b2aa21: xor rdi, rsi
    rdi = t90;

    // 0x141b2aa24: imul rdi, rdx
    rdi = t91;

    // 0x141b2aa28: xor rdi, rax
    rdi = t92;

    // 0x141b2aa2f: mov rax, rdi
    rax = v6129;

    // 0x141b2aa32: sub rax, r13
    rax = t93;

    // 0x141b2aa35: sub rax, r12
    rax = v6149;

    // 0x141b2aa42: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3071;

    // 0x141b2aa49: mov r11, r10
    r11 = v6167;

    // 0x141b2aa4c: xor r11, r9
    r11 = t94;

    // 0x141b2aa4f: imul r11, r9
    r11 = t95;

    // 0x141b2aa53: mov rcx, r11
    rcx = v6178;

    // 0x141b2aa56: shr rcx, 0x3c
    rcx = t96;

    // 0x141b2aa5a: mov rsi, r11
    rsi = v6178;

    // 0x141b2aa5d: shr rsi, 0x20
    rsi = t97;

    // 0x141b2aa61: shr rsi, cl
    rsi = t98;

    // 0x141b2aa6e: add rdx, rax
    rdx = t99;

    // 0x141b2aa71: xor rsi, r11
    rsi = t100;

    // 0x141b2aa74: imul rsi, r9
    rsi = t101;

    // 0x141b2aa82: mov r9, r10
    r9 = v6167;

    // 0x141b2aa85: xor r9, rax
    r9 = t102;

    // 0x141b2aa88: imul r9, rax
    r9 = t103;

    // 0x141b2aa8c: mov rcx, r9
    rcx = v6239;

    // 0x141b2aa8f: shr rcx, 0x3c
    rcx = t104;

    // 0x141b2aa93: mov r11, r9
    r11 = v6239;

    // 0x141b2aa96: shr r11, 0x20
    r11 = t105;

    // 0x141b2aa9a: shr r11, cl
    r11 = t106;

    // 0x141b2aa9d: xor r11, r9
    r11 = t107;

    // 0x141b2aaa0: imul r11, rax
    r11 = t108;

    // 0x141b2aaa4: mov al, byte ptr [rbp - 0x80]
    rax = t109;

    // 0x141b2aaa7: and al, byte ptr [rbp - 1]
    rax = t110;

    // 0x141b2aaaa: and al, r14b
    rax = t111;

    // 0x141b2aaad: movzx eax, al
    rax = t112;

    // 0x141b2aabe: mov rax, qword ptr [rbp - 0xa0]
    rax = v4532;

    // 0x141b2aad1: add rdi, r13
    rdi = v5577;

    // 0x141b2aade: sub rax, rdi
    rax = t113;

    // 0x141b2aaec: xor r11, rsi
    r11 = t114;

    // 0x141b2ab0a: mov r11, r10
    r11 = v6167;

    // 0x141b2ab0d: xor r11, r9
    r11 = t115;

    // 0x141b2ab10: imul r11, r9
    r11 = t116;

    // 0x141b2ab14: mov rcx, r11
    rcx = v6401;

    // 0x141b2ab17: shr rcx, 0x3c
    rcx = t117;

    // 0x141b2ab1b: mov r15, r11
    r15 = v6401;

    // 0x141b2ab1e: shr r15, 0x20
    r15 = t118;

    // 0x141b2ab22: shr r15, cl
    r15 = t119;

    // 0x141b2ab2f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4119;

    // 0x141b2ab36: mov r14, qword ptr [rbp - 0x168]
    r14 = v4301;

    // 0x141b2ab41: xor r15, r11
    r15 = t120;

    // 0x141b2ab44: imul r15, r9
    r15 = t121;

    // 0x141b2ab48: xor r15, rsi
    r15 = t122;

    // 0x141b2ab58: sete r14b
    r14 = t123;

    // 0x141b2ab6a: mov r11, r10
    r11 = v6167;

    // 0x141b2ab6d: xor r11, r9
    r11 = t124;

    // 0x141b2ab70: imul r11, r9
    r11 = t125;

    // 0x141b2ab74: mov rcx, r11
    rcx = v6492;

    // 0x141b2ab77: shr rcx, 0x3c
    rcx = t126;

    // 0x141b2ab7b: mov r15, r11
    r15 = v6492;

    // 0x141b2ab7e: shr r15, 0x20
    r15 = t127;

    // 0x141b2ab82: shr r15, cl
    r15 = t128;

    // 0x141b2ab85: xor r15, r11
    r15 = t129;

    // 0x141b2ab88: imul r15, r9
    r15 = t130;

    // 0x141b2ab8c: xor r15, rsi
    r15 = t131;

    // 0x141b2abaf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4517;

    // 0x141b2abba: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4952;

    // 0x141b2abc5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4969;

    // 0x141b2abcd: sete r15b
    r15 = t132;

    // 0x141b2abe2: mov r9, r10
    r9 = v6167;

    // 0x141b2abe5: xor r9, r8
    r9 = t133;

    // 0x141b2abe8: imul r9, r8
    r9 = t134;

    // 0x141b2abec: mov rcx, r9
    rcx = v6635;

    // 0x141b2abef: shr rcx, 0x3c
    rcx = t135;

    // 0x141b2abf3: mov r11, r9
    r11 = v6635;

    // 0x141b2abf6: shr r11, 0x20
    r11 = t136;

    // 0x141b2abfa: shr r11, cl
    r11 = t137;

    // 0x141b2abfd: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4984;

    // 0x141b2ac04: mov r10b, byte ptr [rbp - 4]
    r10 = t138;

    // 0x141b2ac0c: xor r11, r9
    r11 = t139;

    // 0x141b2ac0f: imul r11, r8
    r11 = t140;

    // 0x141b2ac13: xor r11, rsi
    r11 = t141;

    // 0x141b2ac1a: mov rcx, r11
    rcx = v6683;

    // 0x141b2ac1d: sub rcx, r13
    rcx = t142;

    // 0x141b2ac20: sub rcx, r12
    rcx = v6703;

    // 0x141b2ac23: sub rcx, rdx
    rcx = v6711;

    // 0x141b2ac26: sub rcx, rax
    rcx = v6719;

    // 0x141b2ac33: add rdx, rcx
    rdx = t143;

    // 0x141b2ac36: add rdi, qword ptr [rbp - 0xc8]
    rdi = t144;

    // 0x141b2ac3d: add rdi, rax
    rdi = v6745;

    // 0x141b2ac40: mov eax, r14d
    rax = t145;

    // 0x141b2ac43: and al, byte ptr [rbp - 0x38]
    rax = t146;

    // 0x141b2ac46: and al, r15b
    rax = t147;

    // 0x141b2ac49: movzx ebx, al
    rbx = t148;

    // 0x141b2ac56: mov r15, rbx
    r15 = v6782;

    // 0x141b2ac67: add rdi, rax
    rdi = t149;

    // 0x141b2ac6a: add rdi, rdx
    rdi = v6808;

    // 0x141b2ac6d: mov r10, rdi
    r10 = v6816;

    // 0x141b2ac74: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x141b2ac78: mov rax, qword ptr [rbp - 0xb0]
    rax = v3123;

    // 0x141b2ac7f: sub rdx, rax
    rdx = t150;

    // 0x141b2ac82: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5130;

    // 0x141b2ac89: imul rsi, rdx
    rsi = t151;

    // 0x141b2ac97: mov r8, qword ptr [rbp - 0x88]
    r8 = v2831;

    // 0x141b2aca1: add rax, rsi
    rax = t152;

    // 0x141b2aca4: sub rcx, rax
    rcx = t153;

    // 0x141b2acb1: add rdi, rcx
    rdi = t154;

    // 0x141b2acb7: mov r11, r8
    r11 = v6857;

    // 0x141b2acc0: mov r8, qword ptr [rbp - 0x120]
    r8 = v3344;

    // 0x141b2acca: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5469;

    // 0x141b2acd1: or rcx, qword ptr [rbp - 0xf8]
    rcx = v5347;

    // 0x141b2acdc: mov r9, rcx
    r9 = v6922;

    // 0x141b2ace3: sub r8, rax
    r8 = t155;

    // 0x141b2ace6: add rax, rdi
    rax = v6866;

    // 0x141b2ace9: sub r8, rdi
    r8 = v6946;

    // 0x141b2acec: add rdi, rsi
    rdi = v6851;

    // 0x141b2acef: sub rdx, rdi
    rdx = t156;

    // 0x141b2acf7: add rax, r8
    rax = v6954;

    // 0x141b2acfa: sub rdx, r8
    rdx = v6978;

    // 0x141b2acfd: mov r14, qword ptr [rbp - 0x30]
    r14 = v6299;

    // 0x141b2ad01: mov rsi, r14
    rsi = v7006;

    // 0x141b2ad04: or rsi, qword ptr [rbp - 0x28]
    rsi = v6352;

    // 0x141b2ad08: mov rcx, rsi
    rcx = v7010;

    // 0x141b2ad0b: mov rbx, rsi
    rbx = v7010;

    // 0x141b2ad12: or rcx, r15
    rcx = v6793;

    // 0x141b2ad1d: add rdx, rax
    rdx = v6990;

    // 0x141b2ad2d: sub rax, qword ptr [rbp - 0x108]
    rax = t157;

    // 0x141b2ad3e: add rcx, rax
    rcx = t158;

    // 0x141b2ad4b: mov r11, qword ptr [rbp - 0x48]
    r11 = v3028;

    // 0x141b2ad4f: mov rax, r11
    rax = v7091;

    // 0x141b2ad52: and rax, rsi
    rax = t159;

    // 0x141b2ad55: add rax, rax
    rax = t160;

    // 0x141b2ad58: add rsi, r11
    rsi = t161;

    // 0x141b2ad5b: mov r8, rsi
    r8 = v7110;

    // 0x141b2ad5e: sub rsi, rax
    rsi = t162;

    // 0x141b2ad6f: mov r9, r11
    r9 = v7091;

    // 0x141b2ad72: and r9, r15
    r9 = t163;

    // 0x141b2ad75: and r8, r15
    r8 = t164;

    // 0x141b2ad78: mov rax, r11
    rax = v7091;

    // 0x141b2ad7b: shr rax, 0x23
    rax = t165;

    // 0x141b2ad7f: shr r11, 0x22
    r11 = t166;

    // 0x141b2ad83: and r11d, 0x125f5298
    r11 = t167;

    // 0x141b2ad8a: and rsi, r15
    rsi = t168;

    // 0x141b2ad93: seta r15b
    r15 = t169;

    // 0x141b2ad97: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4517;

    // 0x141b2adad: or r15d, r11d
    r15 = t170;

    // 0x141b2adb3: mov r13, qword ptr [rbp - 0x100]
    r13 = v2673;

    // 0x141b2adc2: adc eax, 0
    rax = t171;

    // 0x141b2adc5: sub eax, r15d
    rax = t172;

    // 0x141b2adc8: add eax, 0x192fa94c
    rax = t173;

    // 0x141b2adcd: shl rax, 0x23
    rax = t174;

    // 0x141b2add1: or rax, rsi
    rax = t175;

    // 0x141b2add4: mov r11, qword ptr [rbp - 0x110]
    r11 = v3015;

    // 0x141b2addb: sub r11, rax
    r11 = t176;

    // 0x141b2ade9: mov r15, qword ptr [rbp - 0x118]
    r15 = v2953;

    // 0x141b2adf0: or r15, rsi
    r15 = v7310;

    // 0x141b2adf3: mov r9, qword ptr [rbp - 0x20]
    r9 = v6782;

    // 0x141b2adf7: or r15, r9
    r15 = v7312;

    // 0x141b2adfa: or r15, rbx
    r15 = v7321;

    // 0x141b2adfd: imul r11, r15
    r11 = v7291;

    // 0x141b2ae01: add r11, rax
    r11 = t177;

    // 0x141b2ae04: mov r8, qword ptr [rbp - 0x108]
    r8 = v2818;

    // 0x141b2ae0b: sub rax, r8
    rax = t178;

    // 0x141b2ae0e: sub rax, rcx
    rax = v7349;

    // 0x141b2ae11: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5734;

    // 0x141b2ae19: add rax, rcx
    rax = v7128;

    // 0x141b2ae1c: add r8, rax
    r8 = v7347;

    // 0x141b2ae22: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7032;

    // 0x141b2ae2a: add rax, r8
    rax = v7379;

    // 0x141b2ae31: mov rdx, r14
    rdx = v7006;

    // 0x141b2ae34: or rdx, rdi
    rdx = v7365;

    // 0x141b2ae37: mov rcx, rdx
    rcx = v7422;

    // 0x141b2ae3a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3000;

    // 0x141b2ae6e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3041;

    // 0x141b2ae89: add rax, rdi
    rax = v7431;

    // 0x141b2ae8c: add r8, r14
    r8 = v7474;

    // 0x141b2ae8f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6352;

    // 0x141b2ae97: add rax, r8
    rax = v7482;

    // 0x141b2ae9a: sub r14, r8
    r14 = v7452;

    // 0x141b2aea1: add r14, rax
    r14 = v7504;

    // 0x141b2aeac: mov r8, qword ptr [rbp - 0x188]
    r8 = v2881;

    // 0x141b2aeb3: or r8, rsi
    r8 = v7554;

    // 0x141b2aeb6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2805;

    // 0x141b2aeba: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3028;

    // 0x141b2aebe: sub rsi, rcx
    rsi = t179;

    // 0x141b2aec1: or r8, r9
    r8 = v7556;

    // 0x141b2aec4: mov r11, r9
    r11 = v7319;

    // 0x141b2aec7: imul r8, rsi
    r8 = v7567;

    // 0x141b2aecb: add r8, rcx
    r8 = t180;

    // 0x141b2af10: mov rax, r9
    rax = v7613;

    // 0x141b2af13: add rax, r10
    rax = v7458;

    // 0x141b2af16: add rsi, rcx
    rsi = v7631;

    // 0x141b2af1d: mov r14, rdi
    r14 = v7498;

    // 0x141b2af20: add rax, rsi
    rax = v7641;

    // 0x141b2af23: sub rcx, rsi
    rcx = v7619;

    // 0x141b2af2a: add rcx, rax
    rcx = v7663;

    // 0x141b2af3e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2831;

    // 0x141b2af48: mov rax, qword ptr [rbp - 0x190]
    rax = v3045;

    // 0x141b2af5c: mov r11, qword ptr [rbp - 0x198]
    r11 = v3058;

    // 0x141b2af86: mov r10, rdi
    r10 = v7704;

    // 0x141b2af89: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4532;

    // 0x141b2af92: or rdx, rax
    rdx = v7762;

    // 0x141b2af95: mov al, byte ptr [rbp - 1]
    rax = t181;

    // 0x141b2af98: and al, byte ptr [rbp - 2]
    rax = t182;

    // 0x141b2af9b: and al, byte ptr [rbp - 0x80]
    rax = t183;

    // 0x141b2af9e: movzx r9d, al
    r9 = t184;

    // 0x141b2afa9: or r9, rdx
    r9 = v7782;

    // 0x141b2afac: mov al, byte ptr [rbp - 0x58]
    rax = t185;

    // 0x141b2afaf: and al, byte ptr [rbp - 0x98]
    rax = t186;

    // 0x141b2afb5: and al, byte ptr [rbp - 0x38]
    rax = t187;

    // 0x141b2afb8: movzx eax, al
    rax = t188;

    // 0x141b2afbd: or rax, r9
    rax = v7816;

    // 0x141b2afc4: mul r8
    rax = v7737;

    // 0x141b2afc7: add rdx, r11
    rdx = v7857;

    // 0x141b2afcd: adc rdx, rsi
    rdx = v7723;

    // 0x141b2b005: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3071;

    // 0x141b2b00c: sub rcx, rdi
    rcx = t189;

    // 0x141b2b019: add rax, rcx
    rax = t190;

    // 0x141b2b01c: mov r8, qword ptr [rbp - 0x120]
    r8 = v3344;

    // 0x141b2b023: mov rcx, r8
    rcx = v7961;

    // 0x141b2b037: mov rsi, r8
    rsi = v7961;

    // 0x141b2b050: mov rdx, rdi
    rdx = v7941;

    // 0x141b2b053: sub rsi, rdi
    rsi = t191;

    // 0x141b2b056: sub rsi, rax
    rsi = v8023;

    // 0x141b2b059: add rsi, rcx
    rsi = v8031;

    // 0x141b2b05c: mov r8, qword ptr [rbp - 0x50]
    r8 = v5734;

    // 0x141b2b064: add rsi, rax
    rsi = v8010;

    // 0x141b2b067: add rdx, rsi
    rdx = v8021;

    // 0x141b2b071: add rsi, rdx
    rsi = v8061;

    // 0x141b2b07b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3084;

    // 0x141b2b082: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3177;

    // 0x141b2b089: sub rax, rcx
    rax = v8100;

    // 0x141b2b090: add rax, rcx
    rax = v8102;

    // 0x141b2b09a: mov rax, qword ptr [rbp - 0xc0]
    rax = v3162;

    // 0x141b2b0a1: sub rax, qword ptr [rbp - 0x90]
    rax = t192;

    // 0x141b2b0af: mov rcx, rax
    rcx = v8137;

    // 0x141b2b0b2: mov rax, qword ptr [rbp - 0xe0]
    rax = v5130;

    // 0x141b2b0b9: imul rcx, rax
    rcx = t193;

    // 0x141b2b0cb: imul rdx, rax
    rdx = t194;

    // 0x141b2b0d9: imul rcx, rax
    rcx = t195;

    // 0x141b2b0dd: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5347;

    // 0x141b2b0e4: or rax, rdi
    rax = v8158;

    // 0x141b2b0e7: mov rbx, r8
    rbx = v8047;

    // 0x141b2b0ea: or rax, r8
    rax = v8189;

    // 0x141b2b0ed: or rax, qword ptr [rbp - 0x60]
    rax = v8198;

    // 0x141b2b0fb: mov r8, qword ptr [rbp - 0x10]
    r8 = v6129;

    // 0x141b2b0ff: sub rsi, r8
    rsi = t196;

    // 0x141b2b102: mov r11, r14
    r11 = v7661;

    // 0x141b2b109: add r8, qword ptr [rbp - 0xc8]
    r8 = t197;

    // 0x141b2b110: add r8, rsi
    r8 = v8230;

    // 0x141b2b113: mov r13, r8
    r13 = v8238;

    // 0x141b2b124: add r12, rcx
    r12 = t198;

    // 0x141b2b12b: sub rcx, r12
    rcx = v8183;

    // 0x141b2b138: add r9, rcx
    r9 = t199;

    // 0x141b2b13b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5469;

    // 0x141b2b146: sub rcx, r9
    rcx = v8273;

    // 0x141b2b153: add r8, rcx
    r8 = t200;

    // 0x141b2b15a: sub rcx, r8
    rcx = v8297;

    // 0x141b2b167: add r14, rcx
    r14 = t201;

    // 0x141b2b16f: sub rcx, r14
    rcx = v8319;

    // 0x141b2b17c: add rsi, rcx
    rsi = t202;

    // 0x141b2b17f: add rsi, 0x4caae
    rsi = t203;

    // 0x141b2b18e: sub rcx, rsi
    rcx = v8341;

    // 0x141b2b19b: add r11, rcx
    r11 = t204;

    // 0x141b2b1a8: sub rdi, r13
    rdi = t205;

    // 0x141b2b1ab: mov r13, qword ptr [rbp - 0x20]
    r13 = v6782;

    // 0x141b2b1b7: or r13, r10
    r13 = v8291;

    // 0x141b2b1ba: or r13, rax
    r13 = v8205;

    // 0x141b2b1c3: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3097;

    // 0x141b2b1ca: sub rcx, rax
    rcx = v8436;

    // 0x141b2b1cd: imul r13, rcx
    r13 = t206;

    // 0x141b2b1d1: add r13, rax
    r13 = v8446;

    // 0x141b2b1d4: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2673;

    // 0x141b2b1ec: mov r10, qword ptr [rbp - 0x88]
    r10 = v2831;

    // 0x141b2b1f6: mov rax, qword ptr [rbp - 0xb0]
    rax = v3123;

    // 0x141b2b1fd: sub rax, rcx
    rax = t207;

    // 0x141b2b20a: add r13, rax
    r13 = t208;

    // 0x141b2b21a: imul r13, r15
    r13 = v8494;

    // 0x141b2b21e: add rax, r13
    rax = t209;

    // 0x141b2b235: mov r13, qword ptr [rbp - 0x130]
    r13 = v3136;

    // 0x141b2b23c: sub r13, rax
    r13 = t210;

    // 0x141b2b249: add rcx, r13
    rcx = t211;

    // 0x141b2b259: imul rcx, r15
    rcx = v8556;

    // 0x141b2b25d: add r13, rcx
    r13 = t212;

    // 0x141b2b274: mov r13, qword ptr [rbp - 0x138]
    r13 = v3149;

    // 0x141b2b27b: sub r13, rax
    r13 = t213;

    // 0x141b2b288: add rcx, r13
    rcx = t214;

    // 0x141b2b28b: imul rcx, r15
    rcx = v8618;

    // 0x141b2b29c: add r15, rcx
    r15 = t215;

    // 0x141b2b2a6: mov r13, rsi
    r13 = v8458;

    // 0x141b2b2c3: mov rax, qword ptr [rbp - 0x90]
    rax = v3000;

    // 0x141b2b2ca: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8160;

    // 0x141b2b2ce: add rax, rsi
    rax = t216;

    // 0x141b2b2d1: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3041;

    // 0x141b2b2d8: sub r10, rax
    r10 = t217;

    // 0x141b2b2db: add rcx, r10
    rcx = t218;

    // 0x141b2b2e3: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v3479;

    // 0x141b2b2ea: sub r15, rax
    r15 = t219;

    // 0x141b2b2ed: sub r15, rcx
    r15 = v8716;

    // 0x141b2b2f4: add rax, rcx
    rax = v8684;

    // 0x141b2b2f7: add rcx, rsi
    rcx = v8682;

    // 0x141b2b2fa: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8137;

    // 0x141b2b301: sub rbx, rcx
    rbx = t220;

    // 0x141b2b304: add rax, r15
    rax = v8736;

    // 0x141b2b307: sub rbx, r15
    rbx = v8754;

    // 0x141b2b30f: add rbx, rax
    rbx = v8762;

    // 0x141b2b323: add rax, qword ptr [rbp - 0x10]
    rax = t221;

    // 0x141b2b327: add rax, rdi
    rax = v8803;

    // 0x141b2b342: add rax, qword ptr [rbp - 0x70]
    rax = t222;

    // 0x141b2b34d: add rdx, qword ptr [rbp - 0x1a8]
    rdx = t223;

    // 0x141b2b354: add rdx, r12
    rdx = v8859;

    // 0x141b2b357: add rdx, r9
    rdx = v8867;

    // 0x141b2b35a: add rdx, r8
    rdx = v8875;

    // 0x141b2b35d: add rdx, r14
    rdx = v8883;

    // 0x141b2b360: add rdx, qword ptr [rbp - 0x78]
    rdx = v8891;

    // 0x141b2b364: add rdx, r11
    rdx = v8899;

    // 0x141b2b371: add rax, rdx
    rax = t224;

    // 0x141b2b374: add rax, qword ptr [rbp - 0x68]
    rax = t225;

    // 0x141b2b378: mov r12, r13
    r12 = v8659;

    // 0x141b2b382: pop rbp
    rbp = v2057;

    // 0x1403e4942: mov rsp, r12
    rsp = v8933;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7054;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7401;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7524;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7339;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7588;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8081;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8116;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8450;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8516;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8578;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8640;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8782;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v8961;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v9017;

    // 0x14000fc5a: imul r9, r8
    r9 = t226;

    // 0x14000fc5e: mov r10, r9
    r10 = v9077;

    // 0x14000fc61: shr r10, 0x20
    r10 = t227;

    // 0x14000fc65: mov rcx, r9
    rcx = v9077;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t228;

    // 0x14000fc6c: shr r10, cl
    r10 = t229;

    // 0x14000fc6f: xor r10, r9
    r10 = t230;

    // 0x14000fc72: imul r10, r8
    r10 = t231;

    // 0x14000fc76: xor r10, rdx
    r10 = t232;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t233;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t234;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t235;

    // 0x14000fca0: xor rcx, rax
    rcx = t236;

    // 0x14000fcad: imul rax, r10
    rax = t237;

    // 0x14000fcb8: sub rdx, rax
    rdx = t238;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee77 = t246;
    *(uint8_t*)0x7fff001fee76 = t247;
    *(uint8_t*)0x7fff001fee75 = t248;
    *(uint8_t*)0x7fff001fee74 = t249;
    *(uint8_t*)0x7fff001fee73 = t250;
    *(uint8_t*)0x7fff001fee72 = t251;
    *(uint8_t*)0x7fff001fee71 = t252;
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
    *(uint8_t*)0x7fff001fee97 = t253;
    *(uint8_t*)0x7fff001fee96 = t254;
    *(uint8_t*)0x7fff001fee95 = t255;
    *(uint8_t*)0x7fff001fee94 = t256;
    *(uint8_t*)0x7fff001fee93 = t257;
    *(uint8_t*)0x7fff001fee92 = t258;
    *(uint8_t*)0x7fff001fee91 = t259;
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
    *(uint8_t*)0x7fff001feecf = t260;
    *(uint8_t*)0x7fff001feece = t261;
    *(uint8_t*)0x7fff001feecd = t262;
    *(uint8_t*)0x7fff001feecc = t263;
    *(uint8_t*)0x7fff001feecb = t264;
    *(uint8_t*)0x7fff001feeca = t265;
    *(uint8_t*)0x7fff001feec9 = t266;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t274;
    *(uint8_t*)0x7fff001fef2e = t275;
    *(uint8_t*)0x7fff001fef2d = t276;
    *(uint8_t*)0x7fff001fef2c = t277;
    *(uint8_t*)0x7fff001fef2b = t278;
    *(uint8_t*)0x7fff001fef2a = t279;
    *(uint8_t*)0x7fff001fef29 = t280;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t281;
    *(uint8_t*)0x7fff001fef3e = t282;
    *(uint8_t*)0x7fff001fef3d = t283;
    *(uint8_t*)0x7fff001fef3c = t284;
    *(uint8_t*)0x7fff001fef3b = t285;
    *(uint8_t*)0x7fff001fef3a = t286;
    *(uint8_t*)0x7fff001fef39 = t287;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t288;
    *(uint8_t*)0x7fff001fef46 = t289;
    *(uint8_t*)0x7fff001fef45 = t290;
    *(uint8_t*)0x7fff001fef44 = t291;
    *(uint8_t*)0x7fff001fef43 = t292;
    *(uint8_t*)0x7fff001fef42 = t293;
    *(uint8_t*)0x7fff001fef41 = t294;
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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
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
    *(uint8_t*)0x7fff001fef97 = t302;
    *(uint8_t*)0x7fff001fef96 = t303;
    *(uint8_t*)0x7fff001fef95 = t304;
    *(uint8_t*)0x7fff001fef94 = t305;
    *(uint8_t*)0x7fff001fef93 = t306;
    *(uint8_t*)0x7fff001fef92 = t307;
    *(uint8_t*)0x7fff001fef91 = t308;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t309;
    *(uint8_t*)0x7fff001fef9e = t310;
    *(uint8_t*)0x7fff001fef9d = t311;
    *(uint8_t*)0x7fff001fef9c = t312;
    *(uint8_t*)0x7fff001fef9b = t313;
    *(uint8_t*)0x7fff001fef9a = t314;
    *(uint8_t*)0x7fff001fef99 = t315;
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
    *(uint8_t*)0x7fff001fefb7 = t316;
    *(uint8_t*)0x7fff001fefb6 = t317;
    *(uint8_t*)0x7fff001fefb5 = t318;
    *(uint8_t*)0x7fff001fefb4 = t319;
    *(uint8_t*)0x7fff001fefb3 = t320;
    *(uint8_t*)0x7fff001fefb2 = t321;
    *(uint8_t*)0x7fff001fefb1 = t322;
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

    // 0x1403c22dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419681fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14196820f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b29e91: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b29ea0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb1;
    *(uint8_t*)0x7fff001fed6e = 0x27;
    *(uint8_t*)0x7fff001fed6d = 0xa;
    *(uint8_t*)0x7fff001fed6c = 0x9b;
    *(uint8_t*)0x7fff001fed6b = 0xa8;
    *(uint8_t*)0x7fff001fed6a = 0x6f;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141b29eac: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141b29eb5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t330;
    *(uint8_t*)0x7fff001fed2e = t331;
    *(uint8_t*)0x7fff001fed2d = t332;
    *(uint8_t*)0x7fff001fed2c = t333;
    *(uint8_t*)0x7fff001fed2b = t334;
    *(uint8_t*)0x7fff001fed2a = t335;
    *(uint8_t*)0x7fff001fed29 = t336;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x141b29ef7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3183a86d25001c3b;

    // 0x141b29efe: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2881;

    // 0x141b29f11: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3183a86d25001c3c;

    // 0x141b29f27: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa03858dd6ef3c65a;

    // 0x141b29f3d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa03858dd6ef3c659;

    // 0x141b29f44: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2953;

    // 0x141b29f5b: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141b29f67: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3000;

    // 0x141b29f7c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t337;
    *(uint8_t*)0x7fff001fed26 = t338;
    *(uint8_t*)0x7fff001fed25 = t339;
    *(uint8_t*)0x7fff001fed24 = t340;
    *(uint8_t*)0x7fff001fed23 = t341;
    *(uint8_t*)0x7fff001fed22 = t342;
    *(uint8_t*)0x7fff001fed21 = t343;
    *(uint64_t*)0x7fff001fed20 = v3015;

    // 0x141b29f8b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v3028;

    // 0x141b29fa7: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3045;

    // 0x141b29fb6: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3058;

    // 0x141b29fc5: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t351;
    *(uint8_t*)0x7fff001fed5e = t352;
    *(uint8_t*)0x7fff001fed5d = t353;
    *(uint8_t*)0x7fff001fed5c = t354;
    *(uint8_t*)0x7fff001fed5b = t355;
    *(uint8_t*)0x7fff001fed5a = t356;
    *(uint8_t*)0x7fff001fed59 = t357;
    *(uint64_t*)0x7fff001fed58 = v3071;

    // 0x141b29fd4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3084;

    // 0x141b29fe3: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t358;
    *(uint8_t*)0x7fff001fed0e = t359;
    *(uint8_t*)0x7fff001fed0d = t360;
    *(uint8_t*)0x7fff001fed0c = t361;
    *(uint8_t*)0x7fff001fed0b = t362;
    *(uint8_t*)0x7fff001fed0a = t363;
    *(uint8_t*)0x7fff001fed09 = t364;
    *(uint64_t*)0x7fff001fed08 = v3097;

    // 0x141b29ff2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t365;
    *(uint8_t*)0x7fff001fedb6 = t366;
    *(uint8_t*)0x7fff001fedb5 = t367;
    *(uint8_t*)0x7fff001fedb4 = t368;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v3110;

    // 0x141b29ffe: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t372;
    *(uint8_t*)0x7fff001fed86 = t373;
    *(uint8_t*)0x7fff001fed85 = t374;
    *(uint8_t*)0x7fff001fed84 = t375;
    *(uint8_t*)0x7fff001fed83 = t376;
    *(uint8_t*)0x7fff001fed82 = t377;
    *(uint8_t*)0x7fff001fed81 = t378;
    *(uint64_t*)0x7fff001fed80 = v3123;

    // 0x141b2a00d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t379;
    *(uint8_t*)0x7fff001fed06 = t380;
    *(uint8_t*)0x7fff001fed05 = t381;
    *(uint8_t*)0x7fff001fed04 = t382;
    *(uint8_t*)0x7fff001fed03 = t383;
    *(uint8_t*)0x7fff001fed02 = t384;
    *(uint8_t*)0x7fff001fed01 = t385;
    *(uint64_t*)0x7fff001fed00 = v3136;

    // 0x141b2a01c: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t386;
    *(uint8_t*)0x7fff001fecfe = t387;
    *(uint8_t*)0x7fff001fecfd = t388;
    *(uint8_t*)0x7fff001fecfc = t389;
    *(uint8_t*)0x7fff001fecfb = t390;
    *(uint8_t*)0x7fff001fecfa = t391;
    *(uint8_t*)0x7fff001fecf9 = t392;
    *(uint64_t*)0x7fff001fecf8 = v3149;

    // 0x141b2a02b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t393;
    *(uint8_t*)0x7fff001fed76 = t394;
    *(uint8_t*)0x7fff001fed75 = t395;
    *(uint8_t*)0x7fff001fed74 = t396;
    *(uint8_t*)0x7fff001fed73 = t397;
    *(uint8_t*)0x7fff001fed72 = t398;
    *(uint8_t*)0x7fff001fed71 = t399;
    *(uint64_t*)0x7fff001fed70 = v3162;

    // 0x141b2a040: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3177;

    // 0x141b2a0a4: mov dword ptr [rdx + rcx], r9d
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x141b2a0e6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3344;

    // 0x141b2a0f9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xda16f10e41e2cfac;

    // 0x141b2a15a: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3479;

    // 0x141b2a184: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3521;

    // 0x141b2a1a5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3559;

    // 0x141b2a1c6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3597;

    // 0x141b2a1e7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3635;

    // 0x141b2a208: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3673;

    // 0x141b2a229: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3711;

    // 0x141b2a24a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3749;

    // 0x141b2a26b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3787;

    // 0x141b2a28c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3825;

    // 0x141b2a2ad: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3863;

    // 0x141b2a2cb: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xa1;
    *(uint8_t*)0x7fff001fecb6 = 0xf3;
    *(uint8_t*)0x7fff001fecb5 = 0x42;
    *(uint8_t*)0x7fff001fecb4 = 0xcf;
    *(uint8_t*)0x7fff001fecb3 = 0x93;
    *(uint8_t*)0x7fff001fecb2 = 0x24;
    *(uint8_t*)0x7fff001fecb1 = 0x45;
    *(uint64_t*)0x7fff001fecb0 = v3893;

    // 0x141b2a2ff: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3421;

    // 0x141b2a354: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3445;

    // 0x141b2a375: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3041;

    // 0x141b2a389: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd9;
    *(uint8_t*)0x7fff001fed9e = 0x21;
    *(uint8_t*)0x7fff001fed9d = 0x18;
    *(uint8_t*)0x7fff001fed9c = 0x5c;
    *(uint8_t*)0x7fff001fed9b = 0x7e;
    *(uint8_t*)0x7fff001fed9a = 0xc4;
    *(uint8_t*)0x7fff001fed99 = 0x69;
    *(uint64_t*)0x7fff001fed98 = v4119;

    // 0x141b2a3a1: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3324;

    // 0x141b2a416: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0xfc;
    *(uint64_t*)0x7fff001fecc8 = v4301;

    // 0x141b2a442: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4349;

    // 0x141b2a44e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4366;

    // 0x141b2a45a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4383;

    // 0x141b2a466: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4400;

    // 0x141b2a472: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4417;

    // 0x141b2a47e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4434;

    // 0x141b2a48a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4451;

    // 0x141b2a496: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4468;

    // 0x141b2a4a2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4485;

    // 0x141b2a4ae: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4502;

    // 0x141b2a4b6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4517;

    // 0x141b2a4dc: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x9e;
    *(uint8_t*)0x7fff001fecbe = 0xb;
    *(uint8_t*)0x7fff001fecbd = 0x42;
    *(uint8_t*)0x7fff001fecbc = 0xaf;
    *(uint8_t*)0x7fff001fecbb = 0x7c;
    *(uint8_t*)0x7fff001fecba = 0x77;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v4552;

    // 0x141b2a4e7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4571;

    // 0x141b2a52b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4638;

    // 0x141b2a633: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4532;

    // 0x141b2a63e: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4952;

    // 0x141b2a64d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4969;

    // 0x141b2a655: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4984;

    // 0x141b2a662: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x2e;

    // 0x141b2a66b: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x19;

    // 0x141b2a6b1: cmp r13, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x141b2a6bc: and eax, r11d
    *(bytes<0>*)<sym> = t401;

    // 0x141b2a6c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v5130;

    // 0x141b2a784: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5347;

    // 0x141b2a7de: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3a018d8acb391f79;

    // 0x141b2a7f2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5469;

    // 0x141b2a8a1: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x1b;
    *(uint8_t*)0x7fff001fedae = 0x3;
    *(uint8_t*)0x7fff001fedad = 0xb4;
    *(uint8_t*)0x7fff001fedac = 0xc7;
    *(uint8_t*)0x7fff001fedab = 0xfd;
    *(uint8_t*)0x7fff001fedaa = 0xa3;
    *(uint8_t*)0x7fff001feda9 = 0x4c;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x141b2a8ad: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x22;

    // 0x141b2a8c9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5734;

    // 0x141b2a8de: cmp r15, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x141b2a8e1: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t410;
    *(uint8_t*)0x7fff001fee2f = t410;

    // 0x141b2a91c: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t411;
    *(uint8_t*)0x7fff001fece6 = t412;
    *(uint8_t*)0x7fff001fece5 = t413;
    *(uint8_t*)0x7fff001fece4 = t414;
    *(uint8_t*)0x7fff001fece3 = t415;
    *(uint8_t*)0x7fff001fece2 = t416;
    *(uint8_t*)0x7fff001fece1 = t417;
    *(uint64_t*)0x7fff001fece0 = v5814;

    // 0x141b2a934: cmp r11, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x141b2a974: cmp r11, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x141b2a982: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t420;
    *(uint8_t*)0x7fff001fece6 = t421;
    *(uint8_t*)0x7fff001fece5 = t422;
    *(uint8_t*)0x7fff001fece4 = t423;
    *(uint8_t*)0x7fff001fece3 = t424;
    *(uint8_t*)0x7fff001fece2 = t425;
    *(uint8_t*)0x7fff001fece1 = t426;
    *(uint64_t*)0x7fff001fece0 = v5931;

    // 0x141b2a991: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t427;
    *(uint8_t*)0x7fff001fece6 = t428;
    *(uint8_t*)0x7fff001fece5 = t429;
    *(uint8_t*)0x7fff001fece4 = t430;
    *(uint8_t*)0x7fff001fece3 = t431;
    *(uint8_t*)0x7fff001fece2 = t432;
    *(uint8_t*)0x7fff001fece1 = t433;
    *(uint64_t*)0x7fff001fece0 = v5946;

    // 0x141b2a9a0: mov qword ptr [rsi + rbx], rcx
    *(uint64_t*)0x7fff001fece0 = v5961;

    // 0x141b2a9ac: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x7fff001fece7 = t434;
    *(uint8_t*)0x7fff001fece6 = t435;
    *(uint8_t*)0x7fff001fece5 = t436;
    *(uint8_t*)0x7fff001fece4 = t437;
    *(uint8_t*)0x7fff001fece3 = t438;
    *(uint8_t*)0x7fff001fece2 = t439;
    *(uint8_t*)0x7fff001fece1 = t440;
    *(uint64_t*)0x7fff001fece0 = v5978;

    // 0x141b2a9bb: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t441;
    *(uint8_t*)0x7fff001fece6 = t442;
    *(uint8_t*)0x7fff001fece5 = t443;
    *(uint8_t*)0x7fff001fece4 = t444;
    *(uint8_t*)0x7fff001fece3 = t445;
    *(uint8_t*)0x7fff001fece2 = t446;
    *(uint8_t*)0x7fff001fece1 = t447;
    *(uint64_t*)0x7fff001fece0 = v5991;

    // 0x141b2a9ca: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t448;
    *(uint8_t*)0x7fff001fece6 = t449;
    *(uint8_t*)0x7fff001fece5 = t450;
    *(uint8_t*)0x7fff001fece4 = t451;
    *(uint8_t*)0x7fff001fece3 = t452;
    *(uint8_t*)0x7fff001fece2 = t453;
    *(uint8_t*)0x7fff001fece1 = t454;
    *(uint64_t*)0x7fff001fece0 = v6006;

    // 0x141b2a9d9: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t455;
    *(uint8_t*)0x7fff001fece6 = t456;
    *(uint8_t*)0x7fff001fece5 = t457;
    *(uint8_t*)0x7fff001fece4 = t458;
    *(uint8_t*)0x7fff001fece3 = t459;
    *(uint8_t*)0x7fff001fece2 = t460;
    *(uint8_t*)0x7fff001fece1 = t461;
    *(uint64_t*)0x7fff001fece0 = v6021;

    // 0x141b2a9e1: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t462;
    *(uint8_t*)0x7fff001fee2e = t462;

    // 0x141b2aa1d: mov qword ptr [rcx + rbx], r8
    *(uint64_t*)0x7fff001fece0 = v6105;

    // 0x141b2aa2b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
    *(uint64_t*)0x7fff001fee20 = v6129;

    // 0x141b2aaad: movzx eax, al
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x141b2aab6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6299;

    // 0x141b2aae4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6352;

    // 0x141b2aaf9: cmp r11, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x141b2ab3d: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6434;

    // 0x141b2ab55: cmp r15, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x141b2ab99: cmp r15, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x141b2abc9: movups xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x9e;
    *(uint8_t*)0x7fff001fece6 = 0xb;
    *(uint8_t*)0x7fff001fece5 = 0x42;
    *(uint8_t*)0x7fff001fece4 = 0xaf;
    *(uint8_t*)0x7fff001fece3 = 0x7c;
    *(uint8_t*)0x7fff001fece2 = 0x77;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint128_t*)0x7fff001fece0 = 0x9e0b42af7c773d6e;

    // 0x141b2ac16: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v6683;

    // 0x141b2ac40: mov eax, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x141b2ac49: movzx ebx, al
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x141b2ac59: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6782;

    // 0x141b2ac70: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = t488;
    *(uint8_t*)0x7fff001fedcb = t489;
    *(uint8_t*)0x7fff001fedca = t490;
    *(uint8_t*)0x7fff001fedc9 = t491;
    *(uint64_t*)0x7fff001fedc8 = v6816;

    // 0x141b2acdf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6922;

    // 0x141b2ad0e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7010;

    // 0x141b2ad15: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7032;

    // 0x141b2ad83: and r11d, 0x125f5298
    *(bytes<0>*)<sym> = t492;

    // 0x141b2ad90: cmp rsi, r8
    *(bytes<0>*)<sym> = t493;

    // 0x141b2adad: or r15d, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x141b2adb0: cmp r8, r9
    *(bytes<0>*)<sym> = t495;

    // 0x141b2adba: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t496;
    *(uint8_t*)0x7fff001fee46 = t497;
    *(uint8_t*)0x7fff001fee45 = t498;
    *(uint8_t*)0x7fff001fee44 = t499;
    *(uint8_t*)0x7fff001fee43 = t500;
    *(uint8_t*)0x7fff001fee42 = t501;
    *(uint8_t*)0x7fff001fee41 = t502;
    *(uint64_t*)0x7fff001fee40 = v6824;

    // 0x141b2adbe: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
    *(uint64_t*)0x7fff001fee48 = v7054;

    // 0x141b2adc2: adc eax, 0
    *(bytes<0>*)<sym> = t510;

    // 0x141b2adc5: sub eax, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x141b2adc8: add eax, 0x192fa94c
    *(bytes<0>*)<sym> = t512;

    // 0x141b2ae2d: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t513;
    *(uint8_t*)0x7fff001fee76 = t514;
    *(uint8_t*)0x7fff001fee75 = t515;
    *(uint8_t*)0x7fff001fee74 = t516;
    *(uint8_t*)0x7fff001fee73 = t517;
    *(uint8_t*)0x7fff001fee72 = t518;
    *(uint8_t*)0x7fff001fee71 = t519;
    *(uint64_t*)0x7fff001fee70 = v7401;

    // 0x141b2aea4: mov qword ptr [r13 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7524;

    // 0x141b2aea8: mov qword ptr [r13 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t520;
    *(uint8_t*)0x7fff001fee96 = t521;
    *(uint8_t*)0x7fff001fee95 = t522;
    *(uint8_t*)0x7fff001fee94 = t523;
    *(uint8_t*)0x7fff001fee93 = t524;
    *(uint8_t*)0x7fff001fee92 = t525;
    *(uint8_t*)0x7fff001fee91 = t526;
    *(uint64_t*)0x7fff001fee90 = v7339;

    // 0x141b2aece: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t527;
    *(uint8_t*)0x7fff001feece = t528;
    *(uint8_t*)0x7fff001feecd = t529;
    *(uint8_t*)0x7fff001feecc = t530;
    *(uint8_t*)0x7fff001feecb = t531;
    *(uint8_t*)0x7fff001feeca = t532;
    *(uint8_t*)0x7fff001feec9 = t533;
    *(uint64_t*)0x7fff001feec8 = v7588;

    // 0x141b2af2d: mov qword ptr [r13 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7683;

    // 0x141b2af9e: movzx r9d, al
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x141b2afb8: movzx eax, al
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x141b2afea: mov qword ptr [r13 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7902;

    // 0x141b2aff1: mov qword ptr [r13 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7892;

    // 0x141b2b074: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t538;
    *(uint8_t*)0x7fff001fef2e = t539;
    *(uint8_t*)0x7fff001fef2d = t540;
    *(uint8_t*)0x7fff001fef2c = t541;
    *(uint8_t*)0x7fff001fef2b = t542;
    *(uint8_t*)0x7fff001fef2a = t543;
    *(uint8_t*)0x7fff001fef29 = t544;
    *(uint64_t*)0x7fff001fef28 = v8081;

    // 0x141b2b093: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8116;

    // 0x141b2b0a8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t545;
    *(uint8_t*)0x7fff001fed76 = t546;
    *(uint8_t*)0x7fff001fed75 = t547;
    *(uint8_t*)0x7fff001fed74 = t548;
    *(uint8_t*)0x7fff001fed73 = t549;
    *(uint8_t*)0x7fff001fed72 = t550;
    *(uint8_t*)0x7fff001fed71 = t551;
    *(uint64_t*)0x7fff001fed70 = v8137;

    // 0x141b2b0bd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t552;
    *(uint8_t*)0x7fff001fedee = t553;
    *(uint8_t*)0x7fff001feded = t554;
    *(uint8_t*)0x7fff001fedec = t555;
    *(uint8_t*)0x7fff001fedeb = t556;
    *(uint8_t*)0x7fff001fedea = t557;
    *(uint8_t*)0x7fff001fede9 = t558;
    *(uint64_t*)0x7fff001fede8 = v8160;

    // 0x141b2b116: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t559;
    *(uint8_t*)0x7fff001fee26 = t560;
    *(uint8_t*)0x7fff001fee25 = t561;
    *(uint8_t*)0x7fff001fee24 = t562;
    *(uint8_t*)0x7fff001fee23 = t563;
    *(uint8_t*)0x7fff001fee22 = t564;
    *(uint8_t*)0x7fff001fee21 = t565;
    *(uint64_t*)0x7fff001fee20 = v8238;

    // 0x141b2b18a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8367;

    // 0x141b2b1db: mov qword ptr [rsi + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t566;
    *(uint8_t*)0x7fff001fef3e = t567;
    *(uint8_t*)0x7fff001fef3d = t568;
    *(uint8_t*)0x7fff001fef3c = t569;
    *(uint8_t*)0x7fff001fef3b = t570;
    *(uint8_t*)0x7fff001fef3a = t571;
    *(uint8_t*)0x7fff001fef39 = t572;
    *(uint64_t*)0x7fff001fef38 = v8450;

    // 0x141b2b221: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t573;
    *(uint8_t*)0x7fff001fef66 = t574;
    *(uint8_t*)0x7fff001fef65 = t575;
    *(uint8_t*)0x7fff001fef64 = t576;
    *(uint8_t*)0x7fff001fef63 = t577;
    *(uint8_t*)0x7fff001fef62 = t578;
    *(uint8_t*)0x7fff001fef61 = t579;
    *(uint64_t*)0x7fff001fef60 = v8516;

    // 0x141b2b260: mov qword ptr [rsi + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t580;
    *(uint8_t*)0x7fff001fef96 = t581;
    *(uint8_t*)0x7fff001fef95 = t582;
    *(uint8_t*)0x7fff001fef94 = t583;
    *(uint8_t*)0x7fff001fef93 = t584;
    *(uint8_t*)0x7fff001fef92 = t585;
    *(uint8_t*)0x7fff001fef91 = t586;
    *(uint64_t*)0x7fff001fef90 = v8578;

    // 0x141b2b29f: mov qword ptr [rsi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t587;
    *(uint8_t*)0x7fff001fef9e = t588;
    *(uint8_t*)0x7fff001fef9d = t589;
    *(uint8_t*)0x7fff001fef9c = t590;
    *(uint8_t*)0x7fff001fef9b = t591;
    *(uint8_t*)0x7fff001fef9a = t592;
    *(uint8_t*)0x7fff001fef99 = t593;
    *(uint64_t*)0x7fff001fef98 = v8640;

    // 0x141b2b312: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t594;
    *(uint8_t*)0x7fff001fefb6 = t595;
    *(uint8_t*)0x7fff001fefb5 = t596;
    *(uint8_t*)0x7fff001fefb4 = t597;
    *(uint8_t*)0x7fff001fefb3 = t598;
    *(uint8_t*)0x7fff001fefb2 = t599;
    *(uint8_t*)0x7fff001fefb1 = t600;
    *(uint64_t*)0x7fff001fefb0 = v8782;

    // 0x141b2b32a: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v8811;

    // 0x141b2b346: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t608;
    *(uint8_t*)0x7fff001fefe6 = t609;
    *(uint8_t*)0x7fff001fefe5 = t610;
    *(uint8_t*)0x7fff001fefe4 = t611;
    *(uint8_t*)0x7fff001fefe3 = t612;
    *(uint8_t*)0x7fff001fefe2 = t613;
    *(uint8_t*)0x7fff001fefe1 = t614;
    *(uint64_t*)0x7fff001fefe0 = v8840;

    // 0x1403e4945: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403e494a;

    // 0x1403e4952: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4956;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t615;
    *(uint8_t*)0x7fff001feff6 = t616;
    *(uint8_t*)0x7fff001feff5 = t617;
    *(uint8_t*)0x7fff001feff4 = t618;
    *(uint8_t*)0x7fff001feff3 = t619;
    *(uint8_t*)0x7fff001feff2 = t620;
    *(uint8_t*)0x7fff001feff1 = t621;
    *(uint64_t*)0x7fff001feff0 = v8981;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v9011;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xd36bd25bbf05263e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t629;
    *(uint8_t*)0xe076a2a09d959d27 = t629;

    // 0xd36bd25bbf052640: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t630;
    *(uint8_t*)0xe076a2a09d959d27 = t630;

    // 0xd36bd25bbf052642: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t631;
    *(uint8_t*)0xe076a2a09d959d27 = t631;

    // 0xd36bd25bbf052644: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t632;
    *(uint8_t*)0xe076a2a09d959d27 = t632;

    // 0xd36bd25bbf052646: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t633;
    *(uint8_t*)0xe076a2a09d959d27 = t633;

    // 0xd36bd25bbf052648: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t634;
    *(uint8_t*)0xe076a2a09d959d27 = t634;

    // 0xd36bd25bbf05264a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t635;
    *(uint8_t*)0xe076a2a09d959d27 = t635;

    // 0xd36bd25bbf05264c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t636;
    *(uint8_t*)0xe076a2a09d959d27 = t636;

    // 0xd36bd25bbf05264e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t637;
    *(uint8_t*)0xe076a2a09d959d27 = t637;

    // 0xd36bd25bbf052650: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t638;
    *(uint8_t*)0xe076a2a09d959d27 = t638;

    // 0xd36bd25bbf052652: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t639;
    *(uint8_t*)0xe076a2a09d959d27 = t639;

    // 0xd36bd25bbf052654: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t640;
    *(uint8_t*)0xe076a2a09d959d27 = t640;

    // 0xd36bd25bbf052656: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t641;
    *(uint8_t*)0xe076a2a09d959d27 = t641;

    // 0xd36bd25bbf052658: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t642;
    *(uint8_t*)0xe076a2a09d959d27 = t642;

    // 0xd36bd25bbf05265a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t643;
    *(uint8_t*)0xe076a2a09d959d27 = t643;

    // 0xd36bd25bbf05265c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t644;
    *(uint8_t*)0xe076a2a09d959d27 = t644;

    // 0xd36bd25bbf05265e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t645;
    *(uint8_t*)0xe076a2a09d959d27 = t645;

    // 0xd36bd25bbf052660: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t646;
    *(uint8_t*)0xe076a2a09d959d27 = t646;

    // 0xd36bd25bbf052662: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t647;
    *(uint8_t*)0xe076a2a09d959d27 = t647;

    // 0xd36bd25bbf052664: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t648;
    *(uint8_t*)0xe076a2a09d959d27 = t648;

    // 0xd36bd25bbf052666: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t649;
    *(uint8_t*)0xe076a2a09d959d27 = t649;

    // 0xd36bd25bbf052668: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t650;
    *(uint8_t*)0xe076a2a09d959d27 = t650;

    // 0xd36bd25bbf05266a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t651;
    *(uint8_t*)0xe076a2a09d959d27 = t651;

    // 0xd36bd25bbf05266c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t652;
    *(uint8_t*)0xe076a2a09d959d27 = t652;

    // 0xd36bd25bbf05266e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t653;
    *(uint8_t*)0xe076a2a09d959d27 = t653;

    // 0xd36bd25bbf052670: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t654;
    *(uint8_t*)0xe076a2a09d959d27 = t654;

    // 0xd36bd25bbf052672: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t655;
    *(uint8_t*)0xe076a2a09d959d27 = t655;

    // 0xd36bd25bbf052674: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t656;
    *(uint8_t*)0xe076a2a09d959d27 = t656;

    // 0xd36bd25bbf052676: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t657;
    *(uint8_t*)0xe076a2a09d959d27 = t657;

    // 0xd36bd25bbf052678: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t658;
    *(uint8_t*)0xe076a2a09d959d27 = t658;

    // 0xd36bd25bbf05267a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t659;
    *(uint8_t*)0xe076a2a09d959d27 = t659;

    // 0xd36bd25bbf05267c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t660;
    *(uint8_t*)0xe076a2a09d959d27 = t660;

    // 0xd36bd25bbf05267e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t661;
    *(uint8_t*)0xe076a2a09d959d27 = t661;

    // 0xd36bd25bbf052680: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t662;
    *(uint8_t*)0xe076a2a09d959d27 = t662;

    // 0xd36bd25bbf052682: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t663;
    *(uint8_t*)0xe076a2a09d959d27 = t663;

    // 0xd36bd25bbf052684: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t664;
    *(uint8_t*)0xe076a2a09d959d27 = t664;

    // 0xd36bd25bbf052686: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t665;
    *(uint8_t*)0xe076a2a09d959d27 = t665;

    // 0xd36bd25bbf052688: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t666;
    *(uint8_t*)0xe076a2a09d959d27 = t666;

    // 0xd36bd25bbf05268a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t667;
    *(uint8_t*)0xe076a2a09d959d27 = t667;

    // 0xd36bd25bbf05268c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t668;
    *(uint8_t*)0xe076a2a09d959d27 = t668;

    // 0xd36bd25bbf05268e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t669;
    *(uint8_t*)0xe076a2a09d959d27 = t669;

    // 0xd36bd25bbf052690: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t670;
    *(uint8_t*)0xe076a2a09d959d27 = t670;

    // 0xd36bd25bbf052692: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t671;
    *(uint8_t*)0xe076a2a09d959d27 = t671;
```
