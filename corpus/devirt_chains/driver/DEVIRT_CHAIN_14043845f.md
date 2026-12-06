# Devirtualized pseudocode — chain driver_14043845f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043845f` |
| seed | `0x9514dca712afc909` |
| insns_emulated | `4000` |
| expected_insns | `1192` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1574` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1085 |
| raw mem_writes | 7097 |
| stmts after lifting | 8182 |
| constant-only writes before fold | 7030 |
| constant-only writes after fold  | 7030 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 6339 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x91
   rdx = 0x7fff001ff024
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1576
```

## CSE common sub-expressions

```
    t1 = (v3405 - v2842)
    t2 = (v3397 - v3417)
    t3 = (v3431 + v3423)
    t4 = (v3447 + v2782)
    t5 = (v3455 + 0xfffffffffffffeb0)
    t6 = -(v3447)
    t7 = (v4690 ^ v4686)
    t8 = (v4692 * v4686)
    t9 = (v4703 >> 0x3c)
   t10 = (v4712 >> 0x20)
   t11 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t12 = (v4721 ^ v4699)
   t13 = (v4737 ^ v4735)
   t14 = (v4739 * v4735)
   t15 = (v4750 >> 0x3c)
   t16 = (v4759 >> 0x20)
   t17 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t18 = (v4728 * v4686)
   t19 = (v4768 ^ v4746)
   t20 = (v4779 * v4735)
   t21 = (v4775 ^ v4786)
   t22 = (v4799 ^ v4797)
   t23 = (v4801 * v4797)
   t24 = (v4812 >> 0x3c)
   t25 = (v4821 >> 0x20)
   t26 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t27 = (v4837 + v4790)
   t28 = (v4830 ^ v4808)
   t29 = (v4847 * v4797)
   t30 = (v4854 ^ v4786)
   t31 = (v4865 ^ v4858)
   t32 = (v4876 ^ v4874)
   t33 = (v4878 * v4874)
   t34 = (v4889 >> 0x3c)
   t35 = (v4898 >> 0x20)
   t36 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t37 = (v4907 ^ v4885)
   t38 = (v4914 * v4874)
   t39 = (v4921 ^ v4786)
   t40 = (v4932 ^ v4925)
   t41 = (v4934 | v4867)
   t42 = concat(0x0, ((v5053 == 1) ? 0x1 : 0x0))
   t43 = (v5059 ^ v5057)
   t44 = (v5061 * v5057)
   t45 = (v5072 >> 0x3c)
   t46 = (v5081 >> 0x20)
   t47 = (v5083 >> (zext<64>(extract<7:0>(v5074)) & 0x3f))
   t48 = (v5090 ^ v5068)
   t49 = (v5097 * v5057)
   t50 = (v5104 ^ v4786)
   t51 = concat(0x0, ((v5123 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5129)
   t53 = (v4839 * v5137)
   t54 = (v5365 - v5339)
   t55 = (v5375 + v5339)
   t56 = (v5540 - v5547)
   t57 = (v5563 + v5555)
   t58 = (v5589 ^ v5585)
   t59 = (v5591 * v5585)
   t60 = (v5602 >> 0x3c)
   t61 = (v5611 >> 0x20)
   t62 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t63 = (v5629 ^ v5627)
   t64 = (v5633 * v5627)
   t65 = (v5644 >> 0x3c)
   t66 = (v5653 >> 0x20)
   t67 = (v5655 >> (zext<64>(extract<7:0>(v5646)) & 0x3f))
   t68 = (v5620 ^ v5598)
   t69 = (v5669 * v5585)
   t70 = (v5662 ^ v5640)
   t71 = (v5680 * v5627)
   t72 = (v5724 - v5577)
   t73 = (v5687 ^ v5676)
   t74 = (v5776 ^ v5772)
   t75 = (v5778 * v5772)
   t76 = (v5789 >> 0x3c)
   t77 = (v5798 >> 0x20)
   t78 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t79 = (v5807 ^ v5785)
   t80 = (v5831 * v5772)
   t81 = (v5838 ^ v5676)
   t82 = (v5865 ^ v5863)
   t83 = (v5867 * v5863)
   t84 = (v5878 >> 0x3c)
   t85 = (v5887 >> 0x20)
   t86 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t87 = (v5896 ^ v5874)
   t88 = (v5903 * v5863)
   t89 = (v5910 ^ v5676)
   t90 = concat(0x3, ((v5929 == 1) ? 0x1 : 0x0))
   t91 = (v6044 ^ v6042)
   t92 = (v6046 * v6042)
   t93 = (v6057 >> 0x3c)
   t94 = (v6066 >> 0x20)
   t95 = (v6068 >> (zext<64>(extract<7:0>(v6059)) & 0x3f))
   t96 = (v6075 ^ v6053)
   t97 = (v6118 * v6042)
   t98 = (v6125 ^ v5676)
   t99 = (v6147 - v5577)
  t100 = (v6169 ^ v6165)
  t101 = (v6171 * v6165)
  t102 = (v6182 >> 0x3c)
  t103 = (v6191 >> 0x20)
  t104 = (v6193 >> (zext<64>(extract<7:0>(v6184)) & 0x3f))
  t105 = (v6207 + v6157)
  t106 = (v6200 ^ v6178)
  t107 = (v6217 * v6165)
  t108 = (v6230 ^ v6228)
  t109 = (v6232 * v6228)
  t110 = (v6243 >> 0x3c)
  t111 = (v6252 >> 0x20)
  t112 = (v6254 >> (zext<64>(extract<7:0>(v6245)) & 0x3f))
  t113 = (v6261 ^ v6239)
  t114 = (v6268 * v6228)
  t115 = concat(0x7376ae58c65db5, ((v5857 == 1) ? 0x1 : 0x0))
  t116 = concat(0x7376ae58c65db5, (((v5857 == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x7376ae58c65db5, ((((v5857 == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)) & ((v5929 == 1) ? 0x1 : 0x0)))
  t118 = zext<?>(v6296)
  t119 = (v6342 - v6334)
  t120 = (v6275 ^ v6224)
  t121 = (v6392 ^ v6390)
  t122 = (v6394 * v6390)
  t123 = (v6405 >> 0x3c)
  t124 = (v6414 >> 0x20)
  t125 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t126 = (v6423 ^ v6401)
  t127 = (v6447 * v6390)
  t128 = (v6454 ^ v6224)
  t129 = concat(0x0, ((v6473 == 1) ? 0x1 : 0x0))
  t130 = (v6483 ^ v6481)
  t131 = (v6485 * v6481)
  t132 = (v6496 >> 0x3c)
  t133 = (v6505 >> 0x20)
  t134 = (v6507 >> (zext<64>(extract<7:0>(v6498)) & 0x3f))
  t135 = (v6514 ^ v6492)
  t136 = (v6521 * v6481)
  t137 = (v6528 ^ v6224)
  t138 = concat(extract<63:8>(v6532), ((v6547 == 1) ? 0x1 : 0x0))
  t139 = (v6626 ^ v6624)
  t140 = (v6628 * v6624)
  t141 = (v6639 >> 0x3c)
  t142 = (v6648 >> 0x20)
  t143 = (v6650 >> (zext<64>(extract<7:0>(v6641)) & 0x3f))
  t144 = concat(extract<63:8>(v6167), 0xe8)
  t145 = (v6657 ^ v6635)
  t146 = (v6672 * v6624)
  t147 = (v6679 ^ v6224)
  t148 = (v6701 - v5577)
  t149 = (v6735 + v6727)
  t150 = (v6334 + v2792)
  t151 = zext<?>(v6761)
  t152 = concat(extract<63:8>(v6762), (((v6473 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v6762), ((((v6473 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)) & ((v6547 == 1) ? 0x1 : 0x0)))
  t154 = zext<?>(v6779)
  t155 = (v6753 + v6806)
  t156 = (v6837 - v6839)
  t157 = (v6849 * v6841)
  t158 = (v6839 + v6851)
  t159 = (v6859 - v6866)
  t160 = (v6882 + v6874)
  t161 = -(v6866)
  t162 = (v6866 + v6929)
  t163 = (v6946 - v6929)
  t164 = (v6929 + v6851)
  t165 = (v6841 - v6970)
  t166 = (v7064 - v2818)
  t167 = (v7079 + v7071)
  t168 = (v7093 & v7089)
  t169 = (v7095 + v7095)
  t170 = (v7089 + v7091)
  t171 = (v7110 - v7102)
  t172 = (v7134 & v7132)
  t173 = (v7118 & v7132)
  t174 = (v7150 >> 0x23)
  t175 = (v7091 >> 0x22)
  t176 = zext<?>(v7166)
  t177 = (v7120 & v7132)
  t178 = concat(0x0, (((~(v7190) & ~(v7194)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7208)
  t180 = zext<?>(v7248)
  t181 = zext<?>(v7257)
  t182 = zext<?>(v7266)
  t183 = (v7267 << 0x23)
  t184 = (v7275 | v7174)
  t185 = (v7289 - v7282)
  t186 = (v7335 + v7282)
  t187 = (v7282 - v7347)
  t188 = (v7349 - v7128)
  t189 = (v7347 + v7371)
  t190 = -(v7371)
  t191 = (v7565 - v7563)
  t192 = (v7584 + v7563)
  t193 = concat(0x0, ((v5766 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, (((v5766 == 1) ? 0x1 : 0x0) & ((v5929 == 1) ? 0x1 : 0x0)))
  t195 = concat(0x0, ((((v5766 == 1) ? 0x1 : 0x0) & ((v5929 == 1) ? 0x1 : 0x0)) & ((v5857 == 1) ? 0x1 : 0x0)))
  t196 = zext<?>(v7806)
  t197 = concat(0x0, (((v6473 == 1) ? 0x1 : 0x0) & ((v6547 == 1) ? 0x1 : 0x0)))
  t198 = concat(0x0, ((((v6473 == 1) ? 0x1 : 0x0) & ((v6547 == 1) ? 0x1 : 0x0)) & ((v6384 == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v7840)
  t200 = (v7934 - v7941)
  t201 = (v7951 + v7943)
  t202 = -(v7941)
  t203 = (v8023 - v8010)
  t204 = (v8021 + v8053)
  t205 = -(v8053)
  t206 = (v8135 - v3000)
  t207 = (v8156 * v8158)
  t208 = (v8175 * v8158)
  t209 = (v8181 * v8158)
  t210 = (v8158 | v8187)
  t211 = (v8212 - v8214)
  t212 = (v8214 + v2792)
  t213 = (v8259 + v8183)
  t214 = (v8183 - v8269)
  t215 = (v8281 + v8273)
  t216 = (v8305 + v8297)
  t217 = (v8327 + v8319)
  t218 = (v8349 + v8341)
  t219 = (v8351 + 0x4caae)
  t220 = (v8390 + v8382)
  t221 = (v8400 - v8246)
  t222 = (v8427 * v8438)
  t223 = (v8482 - v8475)
  t224 = (v8492 + v8484)
  t225 = (v8504 + v8512)
  t226 = (v8544 - v8537)
  t227 = (v8554 + v8546)
  t228 = (v8566 + v8574)
  t229 = (v8606 - v8599)
  t230 = (v8616 + v8608)
  t231 = (v8632 + v8626)
  t232 = (v8680 + v8682)
  t233 = (v8692 - v8684)
  t234 = (v8672 + v8694)
  t235 = -(v8684)
  t236 = (v8716 - v8710)
  t237 = (v8684 + v8710)
  t238 = (v8710 + v8682)
  t239 = (v8752 - v8744)
  t240 = (v8801 + v8238)
  t241 = (v8832 + v6683)
  t242 = (v8177 + v3324)
  t243 = (v8859 + v8269)
  t244 = (v8915 + v8907)
  t245 = (v8917 + v6816)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v2805)
  t331 = extract<55:48>(v2805)
  t332 = extract<47:40>(v2805)
  t333 = extract<39:32>(v2805)
  t334 = extract<31:24>(v2805)
  t335 = extract<23:16>(v2805)
  t336 = extract<15:8>(v2805)
  t337 = extract<63:56>(v2818)
  t338 = extract<55:48>(v2818)
  t339 = extract<47:40>(v2818)
  t340 = extract<39:32>(v2818)
  t341 = extract<31:24>(v2818)
  t342 = extract<23:16>(v2818)
  t343 = extract<15:8>(v2818)
  t344 = extract<63:56>(v3015)
  t345 = extract<55:48>(v3015)
  t346 = extract<47:40>(v3015)
  t347 = extract<39:32>(v3015)
  t348 = extract<31:24>(v3015)
  t349 = extract<23:16>(v3015)
  t350 = extract<15:8>(v3015)
  t351 = extract<63:56>(v3028)
  t352 = extract<55:48>(v3028)
  t353 = extract<47:40>(v3028)
  t354 = extract<39:32>(v3028)
  t355 = extract<31:24>(v3028)
  t356 = extract<23:16>(v3028)
  t357 = extract<15:8>(v3028)
  t358 = extract<63:56>(v3071)
  t359 = extract<55:48>(v3071)
  t360 = extract<47:40>(v3071)
  t361 = extract<39:32>(v3071)
  t362 = extract<31:24>(v3071)
  t363 = extract<23:16>(v3071)
  t364 = extract<15:8>(v3071)
  t365 = extract<63:56>(v3097)
  t366 = extract<55:48>(v3097)
  t367 = extract<47:40>(v3097)
  t368 = extract<39:32>(v3097)
  t369 = extract<31:24>(v3097)
  t370 = extract<23:16>(v3097)
  t371 = extract<15:8>(v3097)
  t372 = extract<63:56>(v3110)
  t373 = extract<55:48>(v3110)
  t374 = extract<47:40>(v3110)
  t375 = extract<39:32>(v3110)
  t376 = extract<31:24>(v3110)
  t377 = extract<23:16>(v3110)
  t378 = extract<15:8>(v3110)
  t379 = extract<63:56>(v3123)
  t380 = extract<55:48>(v3123)
  t381 = extract<47:40>(v3123)
  t382 = extract<39:32>(v3123)
  t383 = extract<31:24>(v3123)
  t384 = extract<23:16>(v3123)
  t385 = extract<15:8>(v3123)
  t386 = extract<63:56>(v3136)
  t387 = extract<55:48>(v3136)
  t388 = extract<47:40>(v3136)
  t389 = extract<39:32>(v3136)
  t390 = extract<31:24>(v3136)
  t391 = extract<23:16>(v3136)
  t392 = extract<15:8>(v3136)
  t393 = extract<63:56>(v3149)
  t394 = extract<55:48>(v3149)
  t395 = extract<47:40>(v3149)
  t396 = extract<39:32>(v3149)
  t397 = extract<31:24>(v3149)
  t398 = extract<23:16>(v3149)
  t399 = extract<15:8>(v3149)
  t400 = extract<63:56>(v3162)
  t401 = extract<55:48>(v3162)
  t402 = extract<47:40>(v3162)
  t403 = extract<39:32>(v3162)
  t404 = extract<31:24>(v3162)
  t405 = extract<23:16>(v3162)
  t406 = extract<15:8>(v3162)
  t407 = (v5108 - v5115)
  t408 = (extract<31:0>(v5127) & extract<31:0>(v5055))
  t409 = extract<63:56>(v5130)
  t410 = extract<55:48>(v5130)
  t411 = extract<47:40>(v5130)
  t412 = extract<39:32>(v5130)
  t413 = extract<31:24>(v5129)
  t414 = extract<23:16>(v5129)
  t415 = extract<15:8>(v5129)
  t416 = (v5751 - v5758)
  t417 = ((v5766 == 1) ? 0x1 : 0x0)
  t418 = extract<63:56>(v5814)
  t419 = extract<55:48>(v5814)
  t420 = extract<47:40>(v5814)
  t421 = extract<39:32>(v5814)
  t422 = extract<31:24>(v5814)
  t423 = extract<23:16>(v5814)
  t424 = extract<15:8>(v5814)
  t425 = (v5842 - v5849)
  t426 = (v5914 - v5921)
  t427 = extract<63:56>(v5931)
  t428 = extract<55:48>(v5931)
  t429 = extract<47:40>(v5931)
  t430 = extract<39:32>(v5931)
  t431 = extract<31:24>(v5931)
  t432 = extract<23:16>(v5931)
  t433 = extract<15:8>(v5931)
  t434 = extract<63:56>(v5946)
  t435 = extract<55:48>(v5946)
  t436 = extract<47:40>(v5946)
  t437 = extract<39:32>(v5946)
  t438 = extract<31:24>(v5946)
  t439 = extract<23:16>(v5946)
  t440 = extract<15:8>(v5946)
  t441 = extract<63:56>(v5978)
  t442 = extract<55:48>(v5978)
  t443 = extract<47:40>(v5978)
  t444 = extract<39:32>(v5978)
  t445 = extract<31:24>(v5978)
  t446 = extract<23:16>(v5978)
  t447 = extract<15:8>(v5978)
  t448 = extract<63:56>(v5991)
  t449 = extract<55:48>(v5991)
  t450 = extract<47:40>(v5991)
  t451 = extract<39:32>(v5991)
  t452 = extract<31:24>(v5991)
  t453 = extract<23:16>(v5991)
  t454 = extract<15:8>(v5991)
  t455 = extract<63:56>(v6006)
  t456 = extract<55:48>(v6006)
  t457 = extract<47:40>(v6006)
  t458 = extract<39:32>(v6006)
  t459 = extract<31:24>(v6006)
  t460 = extract<23:16>(v6006)
  t461 = extract<15:8>(v6006)
  t462 = extract<63:56>(v6021)
  t463 = extract<55:48>(v6021)
  t464 = extract<47:40>(v6021)
  t465 = extract<39:32>(v6021)
  t466 = extract<31:24>(v6021)
  t467 = extract<23:16>(v6021)
  t468 = extract<15:8>(v6021)
  t469 = ((v5929 == 1) ? 0x1 : 0x0)
  t470 = extract<63:56>(v6129)
  t471 = extract<55:48>(v6129)
  t472 = extract<47:40>(v6129)
  t473 = extract<39:32>(v6129)
  t474 = extract<31:24>(v6129)
  t475 = extract<23:16>(v6129)
  t476 = extract<15:8>(v6129)
  t477 = ((((v5857 == 1) ? 0x1 : 0x0) & ((v5766 == 1) ? 0x1 : 0x0)) & ((v5929 == 1) ? 0x1 : 0x0))
  t478 = zext<?>(v6295)
  t479 = (v6369 - v6376)
  t480 = (v6458 - v6465)
  t481 = (v6532 - v6539)
  t482 = extract<63:56>(v6683)
  t483 = extract<55:48>(v6683)
  t484 = extract<47:40>(v6683)
  t485 = extract<39:32>(v6683)
  t486 = extract<31:24>(v6683)
  t487 = extract<23:16>(v6683)
  t488 = extract<15:8>(v6683)
  t489 = extract<31:0>(v6475)
  t490 = ((((v6473 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)) & ((v6547 == 1) ? 0x1 : 0x0))
  t491 = zext<?>(v6778)
  t492 = extract<63:56>(v6816)
  t493 = extract<55:48>(v6816)
  t494 = extract<47:40>(v6816)
  t495 = extract<39:32>(v6816)
  t496 = extract<31:24>(v6816)
  t497 = extract<23:16>(v6816)
  t498 = extract<15:8>(v6816)
  t499 = (extract<31:0>(v7159) & 0x125f5298)
  t500 = (v7174 - v7143)
  t501 = (extract<31:0>(v7196) | v7166)
  t502 = (v7143 - v7136)
  t503 = extract<63:56>(v6824)
  t504 = extract<55:48>(v6824)
  t505 = extract<47:40>(v6824)
  t506 = extract<39:32>(v6824)
  t507 = extract<31:24>(v6824)
  t508 = extract<23:16>(v6824)
  t509 = extract<15:8>(v6824)
  t510 = extract<63:56>(v7054)
  t511 = extract<55:48>(v7054)
  t512 = extract<47:40>(v7054)
  t513 = extract<39:32>(v7054)
  t514 = extract<31:24>(v7054)
  t515 = extract<23:16>(v7054)
  t516 = extract<15:8>(v7054)
  t517 = (extract<31:0>(v7152) + zext<?>(v7218))
  t518 = (v7248 - v7208)
  t519 = (v7257 + 0x192fa94c)
  t520 = extract<63:56>(v7401)
  t521 = extract<55:48>(v7401)
  t522 = extract<47:40>(v7401)
  t523 = extract<39:32>(v7401)
  t524 = extract<31:24>(v7401)
  t525 = extract<23:16>(v7401)
  t526 = extract<15:8>(v7401)
  t527 = extract<63:56>(v7339)
  t528 = extract<55:48>(v7339)
  t529 = extract<47:40>(v7339)
  t530 = extract<39:32>(v7339)
  t531 = extract<31:24>(v7339)
  t532 = extract<23:16>(v7339)
  t533 = extract<15:8>(v7339)
  t534 = extract<63:56>(v7588)
  t535 = extract<55:48>(v7588)
  t536 = extract<47:40>(v7588)
  t537 = extract<39:32>(v7588)
  t538 = extract<31:24>(v7588)
  t539 = extract<23:16>(v7588)
  t540 = extract<15:8>(v7588)
  t541 = ((((v5766 == 1) ? 0x1 : 0x0) & ((v5929 == 1) ? 0x1 : 0x0)) & ((v5857 == 1) ? 0x1 : 0x0))
  t542 = zext<?>(v7805)
  t543 = ((((v6473 == 1) ? 0x1 : 0x0) & ((v6547 == 1) ? 0x1 : 0x0)) & ((v6384 == 1) ? 0x1 : 0x0))
  t544 = zext<?>(v7839)
  t545 = extract<63:56>(v8081)
  t546 = extract<55:48>(v8081)
  t547 = extract<47:40>(v8081)
  t548 = extract<39:32>(v8081)
  t549 = extract<31:24>(v8081)
  t550 = extract<23:16>(v8081)
  t551 = extract<15:8>(v8081)
  t552 = extract<63:56>(v8137)
  t553 = extract<55:48>(v8137)
  t554 = extract<47:40>(v8137)
  t555 = extract<39:32>(v8137)
  t556 = extract<31:24>(v8137)
  t557 = extract<23:16>(v8137)
  t558 = extract<15:8>(v8137)
  t559 = extract<63:56>(v8160)
  t560 = extract<55:48>(v8160)
  t561 = extract<47:40>(v8160)
  t562 = extract<39:32>(v8160)
  t563 = extract<31:24>(v8160)
  t564 = extract<23:16>(v8160)
  t565 = extract<15:8>(v8160)
  t566 = extract<63:56>(v8238)
  t567 = extract<55:48>(v8238)
  t568 = extract<47:40>(v8238)
  t569 = extract<39:32>(v8238)
  t570 = extract<31:24>(v8238)
  t571 = extract<23:16>(v8238)
  t572 = extract<15:8>(v8238)
  t573 = extract<63:56>(v8450)
  t574 = extract<55:48>(v8450)
  t575 = extract<47:40>(v8450)
  t576 = extract<39:32>(v8450)
  t577 = extract<31:24>(v8450)
  t578 = extract<23:16>(v8450)
  t579 = extract<15:8>(v8450)
  t580 = extract<63:56>(v8516)
  t581 = extract<55:48>(v8516)
  t582 = extract<47:40>(v8516)
  t583 = extract<39:32>(v8516)
  t584 = extract<31:24>(v8516)
  t585 = extract<23:16>(v8516)
  t586 = extract<15:8>(v8516)
  t587 = extract<63:56>(v8578)
  t588 = extract<55:48>(v8578)
  t589 = extract<47:40>(v8578)
  t590 = extract<39:32>(v8578)
  t591 = extract<31:24>(v8578)
  t592 = extract<23:16>(v8578)
  t593 = extract<15:8>(v8578)
  t594 = extract<63:56>(v8640)
  t595 = extract<55:48>(v8640)
  t596 = extract<47:40>(v8640)
  t597 = extract<39:32>(v8640)
  t598 = extract<31:24>(v8640)
  t599 = extract<23:16>(v8640)
  t600 = extract<15:8>(v8640)
  t601 = extract<63:56>(v8782)
  t602 = extract<55:48>(v8782)
  t603 = extract<47:40>(v8782)
  t604 = extract<39:32>(v8782)
  t605 = extract<31:24>(v8782)
  t606 = extract<23:16>(v8782)
  t607 = extract<15:8>(v8782)
  t608 = extract<63:56>(v8811)
  t609 = extract<55:48>(v8811)
  t610 = extract<47:40>(v8811)
  t611 = extract<39:32>(v8811)
  t612 = extract<31:24>(v8811)
  t613 = extract<23:16>(v8811)
  t614 = extract<15:8>(v8811)
  t615 = extract<63:56>(v8840)
  t616 = extract<55:48>(v8840)
  t617 = extract<47:40>(v8840)
  t618 = extract<39:32>(v8840)
  t619 = extract<31:24>(v8840)
  t620 = extract<23:16>(v8840)
  t621 = extract<15:8>(v8840)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410fcfca: mov rax, qword ptr [r12]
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

    // 0x141b2a121: imul rax, rsi
    rax = v3407;

    // 0x141b2a125: mov r9, rsi
    r9 = v3376;

    // 0x141b2a128: sub rcx, rax
    rcx = t2;

    // 0x141b2a135: add rsi, rcx
    rsi = t3;

    // 0x141b2a13c: mov r12, r15
    r12 = v2934;

    // 0x141b2a13f: add rsi, rax
    rsi = v3417;

    // 0x141b2a142: lea rax, [rsi + rbp]
    rax = t4;

    // 0x141b2a146: add rax, -0x150
    rax = t5;

    // 0x141b2a14c: neg rsi
    rsi = t6;

    // 0x141b2a153: mov r15, r10
    r15 = v2975;

    // 0x141b2a16e: mov r14, r13
    r14 = v3041;

    // 0x141b2a2fc: mov r10, r9
    r10 = v3421;

    // 0x141b2a303: imul rax, r9
    rax = v3940;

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

    // 0x141b2a3b8: imul rdi, r10
    rdi = v4170;

    // 0x141b2a3e9: sub rcx, r15
    rcx = v4233;

    // 0x141b2a3ff: add rdi, r15
    rdi = v4271;

    // 0x141b2a413: add rax, r9
    rax = v4297;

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
    rdi = t7;

    // 0x141b2a563: imul rdi, rax
    rdi = t8;

    // 0x141b2a567: mov rcx, rdi
    rcx = v4699;

    // 0x141b2a56a: shr rcx, 0x3c
    rcx = t9;

    // 0x141b2a56e: mov r9, rdi
    r9 = v4699;

    // 0x141b2a571: shr r9, 0x20
    r9 = t10;

    // 0x141b2a575: shr r9, cl
    r9 = t11;

    // 0x141b2a578: xor r9, rdi
    r9 = t12;

    // 0x141b2a585: mov r15, r10
    r15 = v4688;

    // 0x141b2a588: xor r15, r11
    r15 = t13;

    // 0x141b2a58b: imul r15, r11
    r15 = t14;

    // 0x141b2a58f: mov rcx, r15
    rcx = v4746;

    // 0x141b2a592: shr rcx, 0x3c
    rcx = t15;

    // 0x141b2a596: mov rdi, r15
    rdi = v4746;

    // 0x141b2a599: shr rdi, 0x20
    rdi = t16;

    // 0x141b2a59d: shr rdi, cl
    rdi = t17;

    // 0x141b2a5a0: imul r9, rax
    r9 = t18;

    // 0x141b2a5a4: xor rdi, r15
    rdi = t19;

    // 0x141b2a5a7: imul rdi, r11
    rdi = t20;

    // 0x141b2a5ab: xor r9, rdi
    r9 = t21;

    // 0x141b2a5b8: mov r15, r10
    r15 = v4688;

    // 0x141b2a5bb: xor r15, r11
    r15 = t22;

    // 0x141b2a5be: imul r15, r11
    r15 = t23;

    // 0x141b2a5c2: mov rcx, r15
    rcx = v4808;

    // 0x141b2a5c5: shr rcx, 0x3c
    rcx = t24;

    // 0x141b2a5c9: mov r13, r15
    r13 = v4808;

    // 0x141b2a5cc: shr r13, 0x20
    r13 = t25;

    // 0x141b2a5d0: shr r13, cl
    r13 = t26;

    // 0x141b2a5dd: add rdx, r9
    rdx = t27;

    // 0x141b2a5e0: xor r13, r15
    r13 = t28;

    // 0x141b2a5e3: imul r13, r11
    r13 = t29;

    // 0x141b2a5e7: xor r13, rdi
    r13 = t30;

    // 0x141b2a5f4: xor r9, r13
    r9 = t31;

    // 0x141b2a601: mov r15, r10
    r15 = v4688;

    // 0x141b2a604: xor r15, r11
    r15 = t32;

    // 0x141b2a607: imul r15, r11
    r15 = t33;

    // 0x141b2a60b: mov rcx, r15
    rcx = v4885;

    // 0x141b2a60e: shr rcx, 0x3c
    rcx = t34;

    // 0x141b2a612: mov r13, r15
    r13 = v4885;

    // 0x141b2a615: shr r13, 0x20
    r13 = t35;

    // 0x141b2a619: shr r13, cl
    r13 = t36;

    // 0x141b2a61c: xor r13, r15
    r13 = t37;

    // 0x141b2a61f: imul r13, r11
    r13 = t38;

    // 0x141b2a623: xor r13, rdi
    r13 = t39;

    // 0x141b2a630: xor rcx, r13
    rcx = t40;

    // 0x141b2a645: mov rax, qword ptr [rbp - 0x60]
    rax = v4638;

    // 0x141b2a671: or rcx, r9
    rcx = t41;

    // 0x141b2a674: sete r11b
    r11 = t42;

    // 0x141b2a682: mov r15, r10
    r15 = v4688;

    // 0x141b2a685: xor r15, r9
    r15 = t43;

    // 0x141b2a688: imul r15, r9
    r15 = t44;

    // 0x141b2a68c: mov rcx, r15
    rcx = v5068;

    // 0x141b2a68f: shr rcx, 0x3c
    rcx = t45;

    // 0x141b2a693: mov r13, r15
    r13 = v5068;

    // 0x141b2a696: shr r13, 0x20
    r13 = t46;

    // 0x141b2a69a: shr r13, cl
    r13 = t47;

    // 0x141b2a69d: xor r13, r15
    r13 = t48;

    // 0x141b2a6a0: imul r13, r9
    r13 = t49;

    // 0x141b2a6a4: xor r13, rdi
    r13 = t50;

    // 0x141b2a6b9: sete al
    rax = t51;

    // 0x141b2a6bc: and eax, r11d
    rax = t52;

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
    rdx = t53;

    // 0x141b2a77d: mov r8, qword ptr [rbp - 0x50]
    r8 = v3421;

    // 0x141b2a795: sub r11, rdx
    r11 = t54;

    // 0x141b2a798: imul r11, rcx
    r11 = v5367;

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
    r11 = t55;

    // 0x141b2a82b: sub r15, r11
    r15 = t56;

    // 0x141b2a838: add r13, r15
    r13 = t57;

    // 0x141b2a83f: add r13, r11
    r13 = v5547;

    // 0x141b2a84c: mov r15, qword ptr [rbp - 0x78]
    r15 = v2805;

    // 0x141b2a850: mov rdi, r15
    rdi = v5587;

    // 0x141b2a853: xor rdi, rdx
    rdi = t58;

    // 0x141b2a856: imul rdi, rdx
    rdi = t59;

    // 0x141b2a85a: mov rcx, rdi
    rcx = v5598;

    // 0x141b2a85d: shr rcx, 0x3c
    rcx = t60;

    // 0x141b2a861: mov rax, rdi
    rax = v5598;

    // 0x141b2a864: shr rax, 0x20
    rax = t61;

    // 0x141b2a868: shr rax, cl
    rax = t62;

    // 0x141b2a875: mov r11, r15
    r11 = v5587;

    // 0x141b2a878: mov rsi, r15
    rsi = v5587;

    // 0x141b2a87b: xor r11, r9
    r11 = t63;

    // 0x141b2a87e: imul r11, r9
    r11 = t64;

    // 0x141b2a882: mov rcx, r11
    rcx = v5640;

    // 0x141b2a885: shr rcx, 0x3c
    rcx = t65;

    // 0x141b2a889: mov r15, r11
    r15 = v5640;

    // 0x141b2a88c: shr r15, 0x20
    r15 = t66;

    // 0x141b2a890: shr r15, cl
    r15 = t67;

    // 0x141b2a893: xor rax, rdi
    rax = t68;

    // 0x141b2a896: imul rax, rdx
    rax = t69;

    // 0x141b2a89a: xor r15, r11
    r15 = t70;

    // 0x141b2a89d: imul r15, r9
    r15 = t71;

    // 0x141b2a8b0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3445;

    // 0x141b2a8c3: sub r12, r13
    r12 = t72;

    // 0x141b2a8d1: xor r15, rax
    r15 = t73;

    // 0x141b2a8ef: mov r8, rsi
    r8 = v5631;

    // 0x141b2a8f2: mov r9, rsi
    r9 = v5631;

    // 0x141b2a8f5: xor r9, rdx
    r9 = t74;

    // 0x141b2a8f8: imul r9, rdx
    r9 = t75;

    // 0x141b2a8fc: mov rcx, r9
    rcx = v5785;

    // 0x141b2a8ff: shr rcx, 0x3c
    rcx = t76;

    // 0x141b2a903: mov r11, r9
    r11 = v5785;

    // 0x141b2a906: shr r11, 0x20
    r11 = t77;

    // 0x141b2a90a: shr r11, cl
    r11 = t78;

    // 0x141b2a90d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3110;

    // 0x141b2a918: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4349;

    // 0x141b2a920: xor r11, r9
    r11 = t79;

    // 0x141b2a923: imul r11, rdx
    r11 = t80;

    // 0x141b2a927: xor r11, rax
    r11 = t81;

    // 0x141b2a945: mov r9, rsi
    r9 = v5631;

    // 0x141b2a948: xor r9, rdx
    r9 = t82;

    // 0x141b2a94b: imul r9, rdx
    r9 = t83;

    // 0x141b2a94f: mov rcx, r9
    rcx = v5874;

    // 0x141b2a952: shr rcx, 0x3c
    rcx = t84;

    // 0x141b2a956: mov r11, r9
    r11 = v5874;

    // 0x141b2a959: shr r11, 0x20
    r11 = t85;

    // 0x141b2a95d: shr r11, cl
    r11 = t86;

    // 0x141b2a960: xor r11, r9
    r11 = t87;

    // 0x141b2a963: imul r11, rdx
    r11 = t88;

    // 0x141b2a967: xor r11, rax
    r11 = t89;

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
    r14 = t90;

    // 0x141b2a9ef: mov rsi, r8
    rsi = v5774;

    // 0x141b2a9f2: xor rsi, rdx
    rsi = t91;

    // 0x141b2a9f5: imul rsi, rdx
    rsi = t92;

    // 0x141b2a9f9: mov rcx, rsi
    rcx = v6053;

    // 0x141b2a9fc: shr rcx, 0x3c
    rcx = t93;

    // 0x141b2aa00: mov rdi, rsi
    rdi = v6053;

    // 0x141b2aa03: shr rdi, 0x20
    rdi = t94;

    // 0x141b2aa07: shr rdi, cl
    rdi = t95;

    // 0x141b2aa0a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4485;

    // 0x141b2aa12: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4502;

    // 0x141b2aa16: mov r8, qword ptr [rbp - 0x180]
    r8 = v3893;

    // 0x141b2aa21: xor rdi, rsi
    rdi = t96;

    // 0x141b2aa24: imul rdi, rdx
    rdi = t97;

    // 0x141b2aa28: xor rdi, rax
    rdi = t98;

    // 0x141b2aa2f: mov rax, rdi
    rax = v6129;

    // 0x141b2aa32: sub rax, r13
    rax = t99;

    // 0x141b2aa35: sub rax, r12
    rax = v6149;

    // 0x141b2aa42: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3071;

    // 0x141b2aa49: mov r11, r10
    r11 = v6167;

    // 0x141b2aa4c: xor r11, r9
    r11 = t100;

    // 0x141b2aa4f: imul r11, r9
    r11 = t101;

    // 0x141b2aa53: mov rcx, r11
    rcx = v6178;

    // 0x141b2aa56: shr rcx, 0x3c
    rcx = t102;

    // 0x141b2aa5a: mov rsi, r11
    rsi = v6178;

    // 0x141b2aa5d: shr rsi, 0x20
    rsi = t103;

    // 0x141b2aa61: shr rsi, cl
    rsi = t104;

    // 0x141b2aa6e: add rdx, rax
    rdx = t105;

    // 0x141b2aa71: xor rsi, r11
    rsi = t106;

    // 0x141b2aa74: imul rsi, r9
    rsi = t107;

    // 0x141b2aa82: mov r9, r10
    r9 = v6167;

    // 0x141b2aa85: xor r9, rax
    r9 = t108;

    // 0x141b2aa88: imul r9, rax
    r9 = t109;

    // 0x141b2aa8c: mov rcx, r9
    rcx = v6239;

    // 0x141b2aa8f: shr rcx, 0x3c
    rcx = t110;

    // 0x141b2aa93: mov r11, r9
    r11 = v6239;

    // 0x141b2aa96: shr r11, 0x20
    r11 = t111;

    // 0x141b2aa9a: shr r11, cl
    r11 = t112;

    // 0x141b2aa9d: xor r11, r9
    r11 = t113;

    // 0x141b2aaa0: imul r11, rax
    r11 = t114;

    // 0x141b2aaa4: mov al, byte ptr [rbp - 0x80]
    rax = t115;

    // 0x141b2aaa7: and al, byte ptr [rbp - 1]
    rax = t116;

    // 0x141b2aaaa: and al, r14b
    rax = t117;

    // 0x141b2aaad: movzx eax, al
    rax = t118;

    // 0x141b2aabe: mov rax, qword ptr [rbp - 0xa0]
    rax = v4532;

    // 0x141b2aad1: add rdi, r13
    rdi = v5577;

    // 0x141b2aade: sub rax, rdi
    rax = t119;

    // 0x141b2aaec: xor r11, rsi
    r11 = t120;

    // 0x141b2ab0a: mov r11, r10
    r11 = v6167;

    // 0x141b2ab0d: xor r11, r9
    r11 = t121;

    // 0x141b2ab10: imul r11, r9
    r11 = t122;

    // 0x141b2ab14: mov rcx, r11
    rcx = v6401;

    // 0x141b2ab17: shr rcx, 0x3c
    rcx = t123;

    // 0x141b2ab1b: mov r15, r11
    r15 = v6401;

    // 0x141b2ab1e: shr r15, 0x20
    r15 = t124;

    // 0x141b2ab22: shr r15, cl
    r15 = t125;

    // 0x141b2ab2f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4119;

    // 0x141b2ab36: mov r14, qword ptr [rbp - 0x168]
    r14 = v4301;

    // 0x141b2ab41: xor r15, r11
    r15 = t126;

    // 0x141b2ab44: imul r15, r9
    r15 = t127;

    // 0x141b2ab48: xor r15, rsi
    r15 = t128;

    // 0x141b2ab58: sete r14b
    r14 = t129;

    // 0x141b2ab6a: mov r11, r10
    r11 = v6167;

    // 0x141b2ab6d: xor r11, r9
    r11 = t130;

    // 0x141b2ab70: imul r11, r9
    r11 = t131;

    // 0x141b2ab74: mov rcx, r11
    rcx = v6492;

    // 0x141b2ab77: shr rcx, 0x3c
    rcx = t132;

    // 0x141b2ab7b: mov r15, r11
    r15 = v6492;

    // 0x141b2ab7e: shr r15, 0x20
    r15 = t133;

    // 0x141b2ab82: shr r15, cl
    r15 = t134;

    // 0x141b2ab85: xor r15, r11
    r15 = t135;

    // 0x141b2ab88: imul r15, r9
    r15 = t136;

    // 0x141b2ab8c: xor r15, rsi
    r15 = t137;

    // 0x141b2abaf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4517;

    // 0x141b2abba: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4952;

    // 0x141b2abc5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4969;

    // 0x141b2abcd: sete r15b
    r15 = t138;

    // 0x141b2abe2: mov r9, r10
    r9 = v6167;

    // 0x141b2abe5: xor r9, r8
    r9 = t139;

    // 0x141b2abe8: imul r9, r8
    r9 = t140;

    // 0x141b2abec: mov rcx, r9
    rcx = v6635;

    // 0x141b2abef: shr rcx, 0x3c
    rcx = t141;

    // 0x141b2abf3: mov r11, r9
    r11 = v6635;

    // 0x141b2abf6: shr r11, 0x20
    r11 = t142;

    // 0x141b2abfa: shr r11, cl
    r11 = t143;

    // 0x141b2abfd: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4984;

    // 0x141b2ac04: mov r10b, byte ptr [rbp - 4]
    r10 = t144;

    // 0x141b2ac0c: xor r11, r9
    r11 = t145;

    // 0x141b2ac0f: imul r11, r8
    r11 = t146;

    // 0x141b2ac13: xor r11, rsi
    r11 = t147;

    // 0x141b2ac1a: mov rcx, r11
    rcx = v6683;

    // 0x141b2ac1d: sub rcx, r13
    rcx = t148;

    // 0x141b2ac20: sub rcx, r12
    rcx = v6703;

    // 0x141b2ac23: sub rcx, rdx
    rcx = v6711;

    // 0x141b2ac26: sub rcx, rax
    rcx = v6719;

    // 0x141b2ac33: add rdx, rcx
    rdx = t149;

    // 0x141b2ac36: add rdi, qword ptr [rbp - 0xc8]
    rdi = t150;

    // 0x141b2ac3d: add rdi, rax
    rdi = v6745;

    // 0x141b2ac40: mov eax, r14d
    rax = t151;

    // 0x141b2ac43: and al, byte ptr [rbp - 0x38]
    rax = t152;

    // 0x141b2ac46: and al, r15b
    rax = t153;

    // 0x141b2ac49: movzx ebx, al
    rbx = t154;

    // 0x141b2ac56: mov r15, rbx
    r15 = v6782;

    // 0x141b2ac67: add rdi, rax
    rdi = t155;

    // 0x141b2ac6a: add rdi, rdx
    rdi = v6808;

    // 0x141b2ac6d: mov r10, rdi
    r10 = v6816;

    // 0x141b2ac74: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x141b2ac78: mov rax, qword ptr [rbp - 0xb0]
    rax = v3123;

    // 0x141b2ac7f: sub rdx, rax
    rdx = t156;

    // 0x141b2ac82: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5130;

    // 0x141b2ac89: imul rsi, rdx
    rsi = t157;

    // 0x141b2ac97: mov r8, qword ptr [rbp - 0x88]
    r8 = v2831;

    // 0x141b2aca1: add rax, rsi
    rax = t158;

    // 0x141b2aca4: sub rcx, rax
    rcx = t159;

    // 0x141b2acb1: add rdi, rcx
    rdi = t160;

    // 0x141b2acb7: mov r11, r8
    r11 = v6857;

    // 0x141b2acc0: mov r8, qword ptr [rbp - 0x120]
    r8 = v3344;

    // 0x141b2acca: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5469;

    // 0x141b2acd1: or rcx, qword ptr [rbp - 0xf8]
    rcx = v5347;

    // 0x141b2acd8: imul rdi, rcx
    rdi = v6884;

    // 0x141b2acdc: mov r9, rcx
    r9 = v6922;

    // 0x141b2ace3: sub r8, rax
    r8 = t161;

    // 0x141b2ace6: add rax, rdi
    rax = t162;

    // 0x141b2ace9: sub r8, rdi
    r8 = t163;

    // 0x141b2acec: add rdi, rsi
    rdi = t164;

    // 0x141b2acef: sub rdx, rdi
    rdx = t165;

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
    rax = t166;

    // 0x141b2ad3e: add rcx, rax
    rcx = t167;

    // 0x141b2ad4b: mov r11, qword ptr [rbp - 0x48]
    r11 = v3028;

    // 0x141b2ad4f: mov rax, r11
    rax = v7091;

    // 0x141b2ad52: and rax, rsi
    rax = t168;

    // 0x141b2ad55: add rax, rax
    rax = t169;

    // 0x141b2ad58: add rsi, r11
    rsi = t170;

    // 0x141b2ad5b: mov r8, rsi
    r8 = v7110;

    // 0x141b2ad5e: sub rsi, rax
    rsi = t171;

    // 0x141b2ad61: imul rcx, r9
    rcx = v7081;

    // 0x141b2ad6f: mov r9, r11
    r9 = v7091;

    // 0x141b2ad72: and r9, r15
    r9 = t172;

    // 0x141b2ad75: and r8, r15
    r8 = t173;

    // 0x141b2ad78: mov rax, r11
    rax = v7091;

    // 0x141b2ad7b: shr rax, 0x23
    rax = t174;

    // 0x141b2ad7f: shr r11, 0x22
    r11 = t175;

    // 0x141b2ad83: and r11d, 0x125f5298
    r11 = t176;

    // 0x141b2ad8a: and rsi, r15
    rsi = t177;

    // 0x141b2ad93: seta r15b
    r15 = t178;

    // 0x141b2ad97: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4517;

    // 0x141b2adad: or r15d, r11d
    r15 = t179;

    // 0x141b2adb3: mov r13, qword ptr [rbp - 0x100]
    r13 = v2673;

    // 0x141b2adc2: adc eax, 0
    rax = t180;

    // 0x141b2adc5: sub eax, r15d
    rax = t181;

    // 0x141b2adc8: add eax, 0x192fa94c
    rax = t182;

    // 0x141b2adcd: shl rax, 0x23
    rax = t183;

    // 0x141b2add1: or rax, rsi
    rax = t184;

    // 0x141b2add4: mov r11, qword ptr [rbp - 0x110]
    r11 = v3015;

    // 0x141b2addb: sub r11, rax
    r11 = t185;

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
    r11 = t186;

    // 0x141b2ae04: mov r8, qword ptr [rbp - 0x108]
    r8 = v2818;

    // 0x141b2ae0b: sub rax, r8
    rax = t187;

    // 0x141b2ae0e: sub rax, rcx
    rax = t188;

    // 0x141b2ae11: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5734;

    // 0x141b2ae19: add rax, rcx
    rax = v7128;

    // 0x141b2ae1c: add r8, rax
    r8 = t189;

    // 0x141b2ae1f: neg rax
    rax = t190;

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
    rsi = t191;

    // 0x141b2aec1: or r8, r9
    r8 = v7556;

    // 0x141b2aec4: mov r11, r9
    r11 = v7319;

    // 0x141b2aec7: imul r8, rsi
    r8 = v7567;

    // 0x141b2aecb: add r8, rcx
    r8 = t192;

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
    rax = t193;

    // 0x141b2af98: and al, byte ptr [rbp - 2]
    rax = t194;

    // 0x141b2af9b: and al, byte ptr [rbp - 0x80]
    rax = t195;

    // 0x141b2af9e: movzx r9d, al
    r9 = t196;

    // 0x141b2afa9: or r9, rdx
    r9 = v7782;

    // 0x141b2afac: mov al, byte ptr [rbp - 0x58]
    rax = t129;

    // 0x141b2afaf: and al, byte ptr [rbp - 0x98]
    rax = t197;

    // 0x141b2afb5: and al, byte ptr [rbp - 0x38]
    rax = t198;

    // 0x141b2afb8: movzx eax, al
    rax = t199;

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
    rcx = t200;

    // 0x141b2b019: add rax, rcx
    rax = t201;

    // 0x141b2b01c: mov r8, qword ptr [rbp - 0x120]
    r8 = v3344;

    // 0x141b2b023: mov rcx, r8
    rcx = v7961;

    // 0x141b2b037: mov rsi, r8
    rsi = v7961;

    // 0x141b2b047: imul rax, qword ptr [rbp - 0x40]
    rax = v7953;

    // 0x141b2b050: mov rdx, rdi
    rdx = v7941;

    // 0x141b2b053: sub rsi, rdi
    rsi = t202;

    // 0x141b2b056: sub rsi, rax
    rsi = t203;

    // 0x141b2b059: add rsi, rcx
    rsi = v8031;

    // 0x141b2b05c: mov r8, qword ptr [rbp - 0x50]
    r8 = v5734;

    // 0x141b2b064: add rsi, rax
    rsi = v8010;

    // 0x141b2b067: add rdx, rsi
    rdx = t204;

    // 0x141b2b06a: neg rsi
    rsi = t205;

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
    rax = t206;

    // 0x141b2b0af: mov rcx, rax
    rcx = v8137;

    // 0x141b2b0b2: mov rax, qword ptr [rbp - 0xe0]
    rax = v5130;

    // 0x141b2b0b9: imul rcx, rax
    rcx = t207;

    // 0x141b2b0cb: imul rdx, rax
    rdx = t208;

    // 0x141b2b0d9: imul rcx, rax
    rcx = t209;

    // 0x141b2b0dd: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5347;

    // 0x141b2b0e4: or rax, rdi
    rax = t210;

    // 0x141b2b0e7: mov rbx, r8
    rbx = v8047;

    // 0x141b2b0ea: or rax, r8
    rax = v8189;

    // 0x141b2b0ed: or rax, qword ptr [rbp - 0x60]
    rax = v8198;

    // 0x141b2b0fb: mov r8, qword ptr [rbp - 0x10]
    r8 = v6129;

    // 0x141b2b0ff: sub rsi, r8
    rsi = t211;

    // 0x141b2b102: mov r11, r14
    r11 = v7661;

    // 0x141b2b109: add r8, qword ptr [rbp - 0xc8]
    r8 = t212;

    // 0x141b2b110: add r8, rsi
    r8 = v8230;

    // 0x141b2b113: mov r13, r8
    r13 = v8238;

    // 0x141b2b124: add r12, rcx
    r12 = t213;

    // 0x141b2b127: imul r12, rdi
    r12 = v8261;

    // 0x141b2b12b: sub rcx, r12
    rcx = t214;

    // 0x141b2b138: add r9, rcx
    r9 = t215;

    // 0x141b2b13b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5469;

    // 0x141b2b146: sub rcx, r9
    rcx = v8273;

    // 0x141b2b153: add r8, rcx
    r8 = t216;

    // 0x141b2b15a: sub rcx, r8
    rcx = v8297;

    // 0x141b2b167: add r14, rcx
    r14 = t217;

    // 0x141b2b16f: sub rcx, r14
    rcx = v8319;

    // 0x141b2b17c: add rsi, rcx
    rsi = t218;

    // 0x141b2b17f: add rsi, 0x4caae
    rsi = t219;

    // 0x141b2b18e: sub rcx, rsi
    rcx = v8341;

    // 0x141b2b19b: add r11, rcx
    r11 = t220;

    // 0x141b2b1a8: sub rdi, r13
    rdi = t221;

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
    r13 = t222;

    // 0x141b2b1d1: add r13, rax
    r13 = v8446;

    // 0x141b2b1d4: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2673;

    // 0x141b2b1ec: mov r10, qword ptr [rbp - 0x88]
    r10 = v2831;

    // 0x141b2b1f6: mov rax, qword ptr [rbp - 0xb0]
    rax = v3123;

    // 0x141b2b1fd: sub rax, rcx
    rax = t223;

    // 0x141b2b20a: add r13, rax
    r13 = t224;

    // 0x141b2b21a: imul r13, r15
    r13 = v8494;

    // 0x141b2b21e: add rax, r13
    rax = t225;

    // 0x141b2b235: mov r13, qword ptr [rbp - 0x130]
    r13 = v3136;

    // 0x141b2b23c: sub r13, rax
    r13 = t226;

    // 0x141b2b249: add rcx, r13
    rcx = t227;

    // 0x141b2b259: imul rcx, r15
    rcx = v8556;

    // 0x141b2b25d: add r13, rcx
    r13 = t228;

    // 0x141b2b274: mov r13, qword ptr [rbp - 0x138]
    r13 = v3149;

    // 0x141b2b27b: sub r13, rax
    r13 = t229;

    // 0x141b2b288: add rcx, r13
    rcx = t230;

    // 0x141b2b28b: imul rcx, r15
    rcx = v8618;

    // 0x141b2b29c: add r15, rcx
    r15 = t231;

    // 0x141b2b2a6: mov r13, rsi
    r13 = v8458;

    // 0x141b2b2c3: mov rax, qword ptr [rbp - 0x90]
    rax = v3000;

    // 0x141b2b2ca: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8160;

    // 0x141b2b2ce: add rax, rsi
    rax = t232;

    // 0x141b2b2d1: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3041;

    // 0x141b2b2d8: sub r10, rax
    r10 = t233;

    // 0x141b2b2db: add rcx, r10
    rcx = t234;

    // 0x141b2b2de: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8702;

    // 0x141b2b2e3: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v3479;

    // 0x141b2b2ea: sub r15, rax
    r15 = t235;

    // 0x141b2b2ed: sub r15, rcx
    r15 = t236;

    // 0x141b2b2f4: add rax, rcx
    rax = t237;

    // 0x141b2b2f7: add rcx, rsi
    rcx = t238;

    // 0x141b2b2fa: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8137;

    // 0x141b2b301: sub rbx, rcx
    rbx = t239;

    // 0x141b2b304: add rax, r15
    rax = v8736;

    // 0x141b2b307: sub rbx, r15
    rbx = v8754;

    // 0x141b2b30f: add rbx, rax
    rbx = v8762;

    // 0x141b2b323: add rax, qword ptr [rbp - 0x10]
    rax = t240;

    // 0x141b2b327: add rax, rdi
    rax = v8803;

    // 0x141b2b342: add rax, qword ptr [rbp - 0x70]
    rax = t241;

    // 0x141b2b34d: add rdx, qword ptr [rbp - 0x1a8]
    rdx = t242;

    // 0x141b2b354: add rdx, r12
    rdx = t243;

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
    rax = t244;

    // 0x141b2b374: add rax, qword ptr [rbp - 0x68]
    rax = t245;

    // 0x141b2b378: mov r12, r13
    r12 = v8659;

    // 0x141b2b382: pop rbp
    rbp = v2057;

    // 0x1403b1580: mov rsp, r12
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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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

    // 0x1403b1590: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x140438476: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410fcfdb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410fcfec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b29e91: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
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
    *(uint8_t*)0x7fff001fedbf = t330;
    *(uint8_t*)0x7fff001fedbe = t331;
    *(uint8_t*)0x7fff001fedbd = t332;
    *(uint8_t*)0x7fff001fedbc = t333;
    *(uint8_t*)0x7fff001fedbb = t334;
    *(uint8_t*)0x7fff001fedba = t335;
    *(uint8_t*)0x7fff001fedb9 = t336;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141b29eb5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t337;
    *(uint8_t*)0x7fff001fed2e = t338;
    *(uint8_t*)0x7fff001fed2d = t339;
    *(uint8_t*)0x7fff001fed2c = t340;
    *(uint8_t*)0x7fff001fed2b = t341;
    *(uint8_t*)0x7fff001fed2a = t342;
    *(uint8_t*)0x7fff001fed29 = t343;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x141b29ef7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6b3acf5864236b91;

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
    *(bytes<0>*)<sym> = 0x6b3acf5864236b92;

    // 0x141b29f27: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd9ef7fc8ae1715b0;

    // 0x141b29f3d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd9ef7fc8ae1715af;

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
    *(uint8_t*)0x7fff001fed27 = t344;
    *(uint8_t*)0x7fff001fed26 = t345;
    *(uint8_t*)0x7fff001fed25 = t346;
    *(uint8_t*)0x7fff001fed24 = t347;
    *(uint8_t*)0x7fff001fed23 = t348;
    *(uint8_t*)0x7fff001fed22 = t349;
    *(uint8_t*)0x7fff001fed21 = t350;
    *(uint64_t*)0x7fff001fed20 = v3015;

    // 0x141b29f8b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t351;
    *(uint8_t*)0x7fff001fedee = t352;
    *(uint8_t*)0x7fff001feded = t353;
    *(uint8_t*)0x7fff001fedec = t354;
    *(uint8_t*)0x7fff001fedeb = t355;
    *(uint8_t*)0x7fff001fedea = t356;
    *(uint8_t*)0x7fff001fede9 = t357;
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
    *(uint8_t*)0x7fff001fed5f = t358;
    *(uint8_t*)0x7fff001fed5e = t359;
    *(uint8_t*)0x7fff001fed5d = t360;
    *(uint8_t*)0x7fff001fed5c = t361;
    *(uint8_t*)0x7fff001fed5b = t362;
    *(uint8_t*)0x7fff001fed5a = t363;
    *(uint8_t*)0x7fff001fed59 = t364;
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
    *(uint8_t*)0x7fff001fed0f = t365;
    *(uint8_t*)0x7fff001fed0e = t366;
    *(uint8_t*)0x7fff001fed0d = t367;
    *(uint8_t*)0x7fff001fed0c = t368;
    *(uint8_t*)0x7fff001fed0b = t369;
    *(uint8_t*)0x7fff001fed0a = t370;
    *(uint8_t*)0x7fff001fed09 = t371;
    *(uint64_t*)0x7fff001fed08 = v3097;

    // 0x141b29ff2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v3110;

    // 0x141b29ffe: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t379;
    *(uint8_t*)0x7fff001fed86 = t380;
    *(uint8_t*)0x7fff001fed85 = t381;
    *(uint8_t*)0x7fff001fed84 = t382;
    *(uint8_t*)0x7fff001fed83 = t383;
    *(uint8_t*)0x7fff001fed82 = t384;
    *(uint8_t*)0x7fff001fed81 = t385;
    *(uint64_t*)0x7fff001fed80 = v3123;

    // 0x141b2a00d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t386;
    *(uint8_t*)0x7fff001fed06 = t387;
    *(uint8_t*)0x7fff001fed05 = t388;
    *(uint8_t*)0x7fff001fed04 = t389;
    *(uint8_t*)0x7fff001fed03 = t390;
    *(uint8_t*)0x7fff001fed02 = t391;
    *(uint8_t*)0x7fff001fed01 = t392;
    *(uint64_t*)0x7fff001fed00 = v3136;

    // 0x141b2a01c: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t393;
    *(uint8_t*)0x7fff001fecfe = t394;
    *(uint8_t*)0x7fff001fecfd = t395;
    *(uint8_t*)0x7fff001fecfc = t396;
    *(uint8_t*)0x7fff001fecfb = t397;
    *(uint8_t*)0x7fff001fecfa = t398;
    *(uint8_t*)0x7fff001fecf9 = t399;
    *(uint64_t*)0x7fff001fecf8 = v3149;

    // 0x141b2a02b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t400;
    *(uint8_t*)0x7fff001fed76 = t401;
    *(uint8_t*)0x7fff001fed75 = t402;
    *(uint8_t*)0x7fff001fed74 = t403;
    *(uint8_t*)0x7fff001fed73 = t404;
    *(uint8_t*)0x7fff001fed72 = t405;
    *(uint8_t*)0x7fff001fed71 = t406;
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
    *(bytes<0>*)<sym> = 0x13ce17f981061f02;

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
    *(uint8_t*)0x7fff001fecb7 = 0x59;
    *(uint8_t*)0x7fff001fecb6 = 0x59;
    *(uint8_t*)0x7fff001fecb5 = 0xef;
    *(uint8_t*)0x7fff001fecb4 = 0xdc;
    *(uint8_t*)0x7fff001fecb3 = 0x52;
    *(uint8_t*)0x7fff001fecb2 = 0x7e;
    *(uint8_t*)0x7fff001fecb1 = 0x98;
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
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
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
    *(uint8_t*)0x7fff001fecbf = 0x69;
    *(uint8_t*)0x7fff001fecbe = 0x91;
    *(uint8_t*)0x7fff001fecbd = 0xef;
    *(uint8_t*)0x7fff001fecbc = 0xdc;
    *(uint8_t*)0x7fff001fecbb = 0x3b;
    *(uint8_t*)0x7fff001fecba = 0x12;
    *(uint8_t*)0x7fff001fecb9 = 0xa;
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
    *(uint8_t*)0x7fff001fee2c = 0xe8;

    // 0x141b2a66b: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0xef;

    // 0x141b2a6b1: cmp r13, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x141b2a6bc: and eax, r11d
    *(bytes<0>*)<sym> = t408;

    // 0x141b2a6c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t409;
    *(uint8_t*)0x7fff001fed56 = t410;
    *(uint8_t*)0x7fff001fed55 = t411;
    *(uint8_t*)0x7fff001fed54 = t412;
    *(uint8_t*)0x7fff001fed53 = t413;
    *(uint8_t*)0x7fff001fed52 = t414;
    *(uint8_t*)0x7fff001fed51 = t415;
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
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0xba;
    *(uint8_t*)0x7fff001fedad = 0xdb;
    *(uint8_t*)0x7fff001fedac = 0xb3;
    *(uint8_t*)0x7fff001fedab = 0x3c;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x9b;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x141b2a8ad: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x78;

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
    *(bytes<0>*)<sym> = t416;

    // 0x141b2a8e1: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t417;
    *(uint8_t*)0x7fff001fee2f = t417;

    // 0x141b2a91c: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t418;
    *(uint8_t*)0x7fff001fece6 = t419;
    *(uint8_t*)0x7fff001fece5 = t420;
    *(uint8_t*)0x7fff001fece4 = t421;
    *(uint8_t*)0x7fff001fece3 = t422;
    *(uint8_t*)0x7fff001fece2 = t423;
    *(uint8_t*)0x7fff001fece1 = t424;
    *(uint64_t*)0x7fff001fece0 = v5814;

    // 0x141b2a934: cmp r11, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x141b2a974: cmp r11, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x141b2a982: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t427;
    *(uint8_t*)0x7fff001fece6 = t428;
    *(uint8_t*)0x7fff001fece5 = t429;
    *(uint8_t*)0x7fff001fece4 = t430;
    *(uint8_t*)0x7fff001fece3 = t431;
    *(uint8_t*)0x7fff001fece2 = t432;
    *(uint8_t*)0x7fff001fece1 = t433;
    *(uint64_t*)0x7fff001fece0 = v5931;

    // 0x141b2a991: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t434;
    *(uint8_t*)0x7fff001fece6 = t435;
    *(uint8_t*)0x7fff001fece5 = t436;
    *(uint8_t*)0x7fff001fece4 = t437;
    *(uint8_t*)0x7fff001fece3 = t438;
    *(uint8_t*)0x7fff001fece2 = t439;
    *(uint8_t*)0x7fff001fece1 = t440;
    *(uint64_t*)0x7fff001fece0 = v5946;

    // 0x141b2a9a0: mov qword ptr [rsi + rbx], rcx
    *(uint64_t*)0x7fff001fece0 = v5961;

    // 0x141b2a9ac: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x7fff001fece7 = t441;
    *(uint8_t*)0x7fff001fece6 = t442;
    *(uint8_t*)0x7fff001fece5 = t443;
    *(uint8_t*)0x7fff001fece4 = t444;
    *(uint8_t*)0x7fff001fece3 = t445;
    *(uint8_t*)0x7fff001fece2 = t446;
    *(uint8_t*)0x7fff001fece1 = t447;
    *(uint64_t*)0x7fff001fece0 = v5978;

    // 0x141b2a9bb: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t448;
    *(uint8_t*)0x7fff001fece6 = t449;
    *(uint8_t*)0x7fff001fece5 = t450;
    *(uint8_t*)0x7fff001fece4 = t451;
    *(uint8_t*)0x7fff001fece3 = t452;
    *(uint8_t*)0x7fff001fece2 = t453;
    *(uint8_t*)0x7fff001fece1 = t454;
    *(uint64_t*)0x7fff001fece0 = v5991;

    // 0x141b2a9ca: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t455;
    *(uint8_t*)0x7fff001fece6 = t456;
    *(uint8_t*)0x7fff001fece5 = t457;
    *(uint8_t*)0x7fff001fece4 = t458;
    *(uint8_t*)0x7fff001fece3 = t459;
    *(uint8_t*)0x7fff001fece2 = t460;
    *(uint8_t*)0x7fff001fece1 = t461;
    *(uint64_t*)0x7fff001fece0 = v6006;

    // 0x141b2a9d9: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001fece7 = t462;
    *(uint8_t*)0x7fff001fece6 = t463;
    *(uint8_t*)0x7fff001fece5 = t464;
    *(uint8_t*)0x7fff001fece4 = t465;
    *(uint8_t*)0x7fff001fece3 = t466;
    *(uint8_t*)0x7fff001fece2 = t467;
    *(uint8_t*)0x7fff001fece1 = t468;
    *(uint64_t*)0x7fff001fece0 = v6021;

    // 0x141b2a9e1: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t469;
    *(uint8_t*)0x7fff001fee2e = t469;

    // 0x141b2aa1d: mov qword ptr [rcx + rbx], r8
    *(uint64_t*)0x7fff001fece0 = v6105;

    // 0x141b2aa2b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v6129;

    // 0x141b2aaad: movzx eax, al
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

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
    *(bytes<0>*)<sym> = t479;

    // 0x141b2ab3d: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6434;

    // 0x141b2ab55: cmp r15, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x141b2ab99: cmp r15, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x141b2abc9: movups xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x69;
    *(uint8_t*)0x7fff001fece6 = 0x91;
    *(uint8_t*)0x7fff001fece5 = 0xef;
    *(uint8_t*)0x7fff001fece4 = 0xdc;
    *(uint8_t*)0x7fff001fece3 = 0x3b;
    *(uint8_t*)0x7fff001fece2 = 0x12;
    *(uint8_t*)0x7fff001fece1 = 0xa;
    *(uint128_t*)0x7fff001fece0 = 0x6991efdc3b120a28;

    // 0x141b2ac16: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t482;
    *(uint8_t*)0x7fff001fedc6 = t483;
    *(uint8_t*)0x7fff001fedc5 = t484;
    *(uint8_t*)0x7fff001fedc4 = t485;
    *(uint8_t*)0x7fff001fedc3 = t486;
    *(uint8_t*)0x7fff001fedc2 = t487;
    *(uint8_t*)0x7fff001fedc1 = t488;
    *(uint64_t*)0x7fff001fedc0 = v6683;

    // 0x141b2ac40: mov eax, r14d
    *(bytes<0>*)<sym> = t489;

    // 0x141b2ac49: movzx ebx, al
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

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
    *(uint8_t*)0x7fff001fedcf = t492;
    *(uint8_t*)0x7fff001fedce = t493;
    *(uint8_t*)0x7fff001fedcd = t494;
    *(uint8_t*)0x7fff001fedcc = t495;
    *(uint8_t*)0x7fff001fedcb = t496;
    *(uint8_t*)0x7fff001fedca = t497;
    *(uint8_t*)0x7fff001fedc9 = t498;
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
    *(bytes<0>*)<sym> = t499;

    // 0x141b2ad90: cmp rsi, r8
    *(bytes<0>*)<sym> = t500;

    // 0x141b2adad: or r15d, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x141b2adb0: cmp r8, r9
    *(bytes<0>*)<sym> = t502;

    // 0x141b2adba: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v6824;

    // 0x141b2adbe: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v7054;

    // 0x141b2adc2: adc eax, 0
    *(bytes<0>*)<sym> = t517;

    // 0x141b2adc5: sub eax, r15d
    *(bytes<0>*)<sym> = t518;

    // 0x141b2adc8: add eax, 0x192fa94c
    *(bytes<0>*)<sym> = t519;

    // 0x141b2ae2d: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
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
    *(uint8_t*)0x7fff001fee97 = t527;
    *(uint8_t*)0x7fff001fee96 = t528;
    *(uint8_t*)0x7fff001fee95 = t529;
    *(uint8_t*)0x7fff001fee94 = t530;
    *(uint8_t*)0x7fff001fee93 = t531;
    *(uint8_t*)0x7fff001fee92 = t532;
    *(uint8_t*)0x7fff001fee91 = t533;
    *(uint64_t*)0x7fff001fee90 = v7339;

    // 0x141b2aece: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t534;
    *(uint8_t*)0x7fff001feece = t535;
    *(uint8_t*)0x7fff001feecd = t536;
    *(uint8_t*)0x7fff001feecc = t537;
    *(uint8_t*)0x7fff001feecb = t538;
    *(uint8_t*)0x7fff001feeca = t539;
    *(uint8_t*)0x7fff001feec9 = t540;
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
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x141b2afb8: movzx eax, al
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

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
    *(uint8_t*)0x7fff001fef2f = t545;
    *(uint8_t*)0x7fff001fef2e = t546;
    *(uint8_t*)0x7fff001fef2d = t547;
    *(uint8_t*)0x7fff001fef2c = t548;
    *(uint8_t*)0x7fff001fef2b = t549;
    *(uint8_t*)0x7fff001fef2a = t550;
    *(uint8_t*)0x7fff001fef29 = t551;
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
    *(uint8_t*)0x7fff001fed77 = t552;
    *(uint8_t*)0x7fff001fed76 = t553;
    *(uint8_t*)0x7fff001fed75 = t554;
    *(uint8_t*)0x7fff001fed74 = t555;
    *(uint8_t*)0x7fff001fed73 = t556;
    *(uint8_t*)0x7fff001fed72 = t557;
    *(uint8_t*)0x7fff001fed71 = t558;
    *(uint64_t*)0x7fff001fed70 = v8137;

    // 0x141b2b0bd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t559;
    *(uint8_t*)0x7fff001fedee = t560;
    *(uint8_t*)0x7fff001feded = t561;
    *(uint8_t*)0x7fff001fedec = t562;
    *(uint8_t*)0x7fff001fedeb = t563;
    *(uint8_t*)0x7fff001fedea = t564;
    *(uint8_t*)0x7fff001fede9 = t565;
    *(uint64_t*)0x7fff001fede8 = v8160;

    // 0x141b2b116: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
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
    *(uint8_t*)0x7fff001fef3f = t573;
    *(uint8_t*)0x7fff001fef3e = t574;
    *(uint8_t*)0x7fff001fef3d = t575;
    *(uint8_t*)0x7fff001fef3c = t576;
    *(uint8_t*)0x7fff001fef3b = t577;
    *(uint8_t*)0x7fff001fef3a = t578;
    *(uint8_t*)0x7fff001fef39 = t579;
    *(uint64_t*)0x7fff001fef38 = v8450;

    // 0x141b2b221: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t580;
    *(uint8_t*)0x7fff001fef66 = t581;
    *(uint8_t*)0x7fff001fef65 = t582;
    *(uint8_t*)0x7fff001fef64 = t583;
    *(uint8_t*)0x7fff001fef63 = t584;
    *(uint8_t*)0x7fff001fef62 = t585;
    *(uint8_t*)0x7fff001fef61 = t586;
    *(uint64_t*)0x7fff001fef60 = v8516;

    // 0x141b2b260: mov qword ptr [rsi + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t587;
    *(uint8_t*)0x7fff001fef96 = t588;
    *(uint8_t*)0x7fff001fef95 = t589;
    *(uint8_t*)0x7fff001fef94 = t590;
    *(uint8_t*)0x7fff001fef93 = t591;
    *(uint8_t*)0x7fff001fef92 = t592;
    *(uint8_t*)0x7fff001fef91 = t593;
    *(uint64_t*)0x7fff001fef90 = v8578;

    // 0x141b2b29f: mov qword ptr [rsi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t594;
    *(uint8_t*)0x7fff001fef9e = t595;
    *(uint8_t*)0x7fff001fef9d = t596;
    *(uint8_t*)0x7fff001fef9c = t597;
    *(uint8_t*)0x7fff001fef9b = t598;
    *(uint8_t*)0x7fff001fef9a = t599;
    *(uint8_t*)0x7fff001fef99 = t600;
    *(uint64_t*)0x7fff001fef98 = v8640;

    // 0x141b2b312: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v8782;

    // 0x141b2b32a: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t608;
    *(uint8_t*)0x7fff001fefde = t609;
    *(uint8_t*)0x7fff001fefdd = t610;
    *(uint8_t*)0x7fff001fefdc = t611;
    *(uint8_t*)0x7fff001fefdb = t612;
    *(uint8_t*)0x7fff001fefda = t613;
    *(uint8_t*)0x7fff001fefd9 = t614;
    *(uint64_t*)0x7fff001fefd8 = v8811;

    // 0x141b2b346: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t615;
    *(uint8_t*)0x7fff001fefe6 = t616;
    *(uint8_t*)0x7fff001fefe5 = t617;
    *(uint8_t*)0x7fff001fefe4 = t618;
    *(uint8_t*)0x7fff001fefe3 = t619;
    *(uint8_t*)0x7fff001fefe2 = t620;
    *(uint8_t*)0x7fff001fefe1 = t621;
    *(uint64_t*)0x7fff001fefe0 = v8840;

    // 0x1403b1583: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1403b1588;

    // 0x1403b1590: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1403b1594;

    // 0x1574: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
