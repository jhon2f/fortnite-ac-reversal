# Devirtualized pseudocode — chain bdll_18039b978

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039b978` |
| seed | `0x7aa6c1c320083067` |
| insns_emulated | `10000` |
| expected_insns | `1905` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc501d81` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1796 |
| raw mem_writes | 17828 |
| stmts after lifting | 19624 |
| constant-only writes before fold | 17922 |
| constant-only writes after fold  | 17922 |
| byte-stores coalesced | 196 |
| stmts killed by DCE | 17342 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc501d83
```

## CSE common sub-expressions

```
    t1 = (v2900 + v2058)
    t2 = (v3435 - v3037)
    t3 = (v3460 - v3037)
    t4 = (v3462 - v3456)
    t5 = (v3456 + v3037)
    t6 = (v2907 - v3780)
    t7 = (v3806 + v3787)
    t8 = (v3862 - v3845)
    t9 = (v4976 ^ v4972)
   t10 = (v4978 * v4972)
   t11 = (v4989 >> 0x3c)
   t12 = (v4998 >> 0x20)
   t13 = zext<?>(v5009)
   t14 = (v5002 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
   t15 = (v5012 ^ v4985)
   t16 = (v5019 * v4972)
   t17 = (v5032 ^ v5030)
   t18 = (v5036 * v5030)
   t19 = (v5047 >> 0x3c)
   t20 = (v5056 >> 0x20)
   t21 = zext<?>(v5067)
   t22 = (v5060 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t23 = (v5070 ^ v5043)
   t24 = (v5077 * v5030)
   t25 = (v5084 ^ v5026)
   t26 = concat(0x0, ((v5134 == 1) ? 0x1 : 0x0))
   t27 = (v5140 ^ v5138)
   t28 = (v5144 * v5138)
   t29 = (v5155 >> 0x3c)
   t30 = (v5164 >> 0x20)
   t31 = zext<?>(v5175)
   t32 = (v5168 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t33 = zext<?>(v5185)
   t34 = (v5178 ^ v5151)
   t35 = (v5193 * v5138)
   t36 = (v5200 ^ v5026)
   t37 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
   t38 = (v5232 ^ v5230)
   t39 = (v5234 * v5230)
   t40 = (v5245 >> 0x3c)
   t41 = (v5254 >> 0x20)
   t42 = zext<?>(v5265)
   t43 = (v5258 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t44 = (v5268 ^ v5241)
   t45 = (v5275 * v5230)
   t46 = (v5282 ^ v5026)
   t47 = (v5305 + v5303)
   t48 = concat(0x0, ((v5301 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5317)
   t50 = zext<?>(v5325)
   t51 = (v5335 ^ v5333)
   t52 = (v5337 * v5333)
   t53 = (v5348 >> 0x3c)
   t54 = (v5357 >> 0x20)
   t55 = zext<?>(v5370)
   t56 = (v5363 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
   t57 = (v5373 ^ v5359)
   t58 = (v5380 * v5333)
   t59 = (v5387 ^ v5026)
   t60 = (v5409 - v4794)
   t61 = (v5419 - v4934)
   t62 = (v5443 + v5435)
   t63 = (v5445 * v5326)
   t64 = (v5487 + v5495)
   t65 = -(v5557)
   t66 = (v5567 + v5557)
   t67 = (v5579 - v5571)
   t68 = -(v5571)
   t69 = (v5571 + v5600)
   t70 = (v5606 - v5600)
   t71 = (v5581 - v5600)
   t72 = (v5650 * v5326)
   t73 = (v5658 + v5642)
   t74 = (v5839 | v5326)
   t75 = (v5859 * v5841)
   t76 = (v6228 - v6220)
   t77 = (v6242 - v6220)
   t78 = (v6220 + v6238)
   t79 = (v6244 - v6238)
   t80 = (v6230 - v6238)
   t81 = (v6290 * v5326)
   t82 = (v6298 + v6282)
   t83 = (v6332 - v6334)
   t84 = (v6336 - v6325)
   t85 = (v6354 + v6352)
   t86 = (v6356 * v5841)
   t87 = (v6378 + v6364)
   t88 = (v6685 - v6659)
   t89 = (v6687 - v6681)
   t90 = (v6703 + v6695)
   t91 = (v6705 * v6302)
   t92 = (v6739 + v6747)
   t93 = (v6809 * v6302)
   t94 = (v6845 + v6817)
   t95 = (v6861 + v6853)
   t96 = (v6863 + v5499)
   t97 = (v7176 * v7135)
   t98 = (v7184 ^ v7182)
   t99 = (v7188 * v7182)
  t100 = (v7199 >> 0x3c)
  t101 = (v7208 >> 0x8)
  t102 = zext<?>(v7219)
  t103 = (v7212 >> (zext<64>(extract<7:0>(v7201)) & 0x3f))
  t104 = (v7222 ^ v7195)
  t105 = (v7229 * v7182)
  t106 = (v7244 ^ v7242)
  t107 = (v7248 * v7242)
  t108 = (v7259 >> 0x3c)
  t109 = (v7268 >> 0x8)
  t110 = zext<?>(v7279)
  t111 = (v7272 >> (zext<64>(extract<7:0>(v7261)) & 0x3f))
  t112 = (v7282 ^ v7255)
  t113 = (v7289 * v7242)
  t114 = (v7296 ^ v7240)
  t115 = (v7307 ^ v7300)
  t116 = (v7329 ^ v7327)
  t117 = (v7342 * v7327)
  t118 = (v7353 >> 0x3c)
  t119 = (v7362 >> 0x8)
  t120 = zext<?>(v7380)
  t121 = (v7373 >> (zext<64>(extract<7:0>(v7355)) & 0x3f))
  t122 = (v7383 ^ v7349)
  t123 = (v7390 * v7327)
  t124 = (v7397 ^ v7240)
  t125 = (v7419 ^ v7401)
  t126 = (v7441 ^ v7439)
  t127 = (v7443 * v7439)
  t128 = (v7454 >> 0x3c)
  t129 = (v7463 >> 0x8)
  t130 = zext<?>(v7474)
  t131 = (v7467 >> (zext<64>(extract<7:0>(v7456)) & 0x3f))
  t132 = (v7477 ^ v7450)
  t133 = (v7484 * v7439)
  t134 = (v7491 ^ v7240)
  t135 = (v7522 ^ v7515)
  t136 = concat(0x0, ((v7536 == 1) ? 0x1 : 0x0))
  t137 = (v7555 ^ v7553)
  t138 = (v7559 * v7553)
  t139 = (v7570 >> 0x3c)
  t140 = (v7596 >> 0xc)
  t141 = zext<?>(v7607)
  t142 = (v7600 >> (zext<64>(extract<7:0>(v7572)) & 0x3f))
  t143 = (v7619 ^ v7617)
  t144 = (v7621 * v7617)
  t145 = (v7632 >> 0x3c)
  t146 = (v7641 >> 0xc)
  t147 = zext<?>(v7652)
  t148 = (v7645 >> (zext<64>(extract<7:0>(v7634)) & 0x3f))
  t149 = (v7610 ^ v7566)
  t150 = (v7662 * v7553)
  t151 = (v7655 ^ v7628)
  t152 = (v7673 * v7617)
  t153 = (v7680 ^ v7669)
  t154 = (v7697 ^ v7693)
  t155 = (v7699 * v7693)
  t156 = (v7710 >> 0x3c)
  t157 = (v7719 >> 0xc)
  t158 = zext<?>(v7736)
  t159 = (v7729 >> (zext<64>(extract<7:0>(v7712)) & 0x3f))
  t160 = (v7746 ^ v7684)
  t161 = (v7739 ^ v7706)
  t162 = (v7755 * v7693)
  t163 = (v7762 ^ v7691)
  t164 = (v7786 ^ v7766)
  t165 = (v7788 | v7748)
  t166 = concat(extract<63:8>(v7691), ((v7846 == 1) ? 0x1 : 0x0))
  t167 = (v7852 ^ v7850)
  t168 = (v7867 * v7850)
  t169 = (v7878 >> 0x3c)
  t170 = (v7887 >> 0xc)
  t171 = zext<?>(v7898)
  t172 = (v7891 >> (zext<64>(extract<7:0>(v7880)) & 0x3f))
  t173 = (v7901 ^ v7874)
  t174 = (v7908 * v7850)
  t175 = concat(extract<63:8>(v7691), 0x0)
  t176 = (v7915 ^ v7773)
  t177 = concat(0x0, ((v7941 == 1) ? 0x1 : 0x0))
  t178 = (v7967 | v7309)
  t179 = (v7991 * v7989)
  t180 = (v8008 + v7993)
  t181 = (v7531 | v7969)
  t182 = concat(0x0, ((v8080 == 0) ? 0x1 : 0x0))
  t183 = concat(0x0, (((v8080 == 0) ? 0x1 : 0x0) | 0x1))
  t184 = concat(0x0, ((((v8080 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f))
  t185 = zext<?>(v8099)
  t186 = (v8120 * v8102)
  t187 = (v8126 + v8122)
  t188 = (v8128 * v2054)
  t189 = (v7854 - v8319)
  t190 = (v7989 ^ v8750)
  t191 = (v8754 * v8750)
  t192 = (v8765 >> 0x3c)
  t193 = (v8789 >> 0x3c)
  t194 = zext<?>(v8800)
  t195 = (v8793 >> (zext<64>(extract<7:0>(v8767)) & 0x3f))
  t196 = (v8803 ^ v8761)
  t197 = (v8810 * v8750)
  t198 = (v8823 ^ v8821)
  t199 = (v8825 * v8821)
  t200 = (v8836 >> 0x3c)
  t201 = (v8845 >> 0x3c)
  t202 = zext<?>(v8856)
  t203 = (v8849 >> (zext<64>(extract<7:0>(v8838)) & 0x3f))
  t204 = (v8859 ^ v8832)
  t205 = (v8866 * v8821)
  t206 = (v8817 ^ v8873)
  t207 = (v8884 + v8877)
  t208 = (v8896 ^ v8894)
  t209 = (v8898 * v8894)
  t210 = (v8909 >> 0x3c)
  t211 = (v8918 >> 0x3c)
  t212 = zext<?>(v8929)
  t213 = (v8922 >> (zext<64>(extract<7:0>(v8911)) & 0x3f))
  t214 = (v8932 ^ v8905)
  t215 = (v8939 * v8894)
  t216 = (v8946 ^ v8873)
  t217 = (v8957 ^ v8950)
  t218 = (v8968 ^ v8966)
  t219 = (v8981 * v8966)
  t220 = (v8992 >> 0x3c)
  t221 = (v9001 >> 0x3c)
  t222 = zext<?>(v9012)
  t223 = (v9005 >> (zext<64>(extract<7:0>(v8994)) & 0x3f))
  t224 = (v9015 ^ v8988)
  t225 = (v9022 * v8966)
  t226 = (v9029 ^ v8873)
  t227 = (v9040 ^ v9033)
  t228 = (v9042 | v8959)
  t229 = concat(0x0, ((v9061 == 1) ? 0x1 : 0x0))
  t230 = (v9067 ^ v9065)
  t231 = (v9069 * v9065)
  t232 = (v9080 >> 0x3c)
  t233 = (v9089 >> 0x3c)
  t234 = zext<?>(v9100)
  t235 = (v9093 >> (zext<64>(extract<7:0>(v9082)) & 0x3f))
  t236 = (v9103 ^ v9076)
  t237 = (v9110 * v9065)
  t238 = (v9117 ^ v8873)
  t239 = concat(0x0, ((v9143 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v9147)
  t241 = (v9148 * v8886)
  t242 = (v9388 - v9231)
  t243 = (v9398 + v9231)
  t244 = (v9567 - v9574)
  t245 = (v9590 + v9582)
  t246 = (v9636 - v9615)
  t247 = concat(0x0, ((v9660 == 1) ? 0x1 : 0x0))
  t248 = (v9673 ^ v9671)
  t249 = (v9675 * v9671)
  t250 = (v9686 >> 0x3c)
  t251 = (v9695 >> 0x8)
  t252 = zext<?>(v9706)
  t253 = (v9699 >> (zext<64>(extract<7:0>(v9688)) & 0x3f))
  t254 = (v9709 ^ v9682)
  t255 = (v9727 * v9671)
  t256 = (v9734 ^ v7240)
  t257 = (v9738 - v9615)
  t258 = (v9761 + v9753)
  t259 = (v9773 ^ v9771)
  t260 = (v9775 * v9771)
  t261 = (v9786 >> 0x3c)
  t262 = concat(extract<63:8>(v9782), 0x4c)
  t263 = (v9795 >> 0xc)
  t264 = zext<?>(v9808)
  t265 = (v9801 >> (zext<64>(extract<7:0>(v9788)) & 0x3f))
  t266 = (v9811 ^ v9797)
  t267 = (v9818 * v9771)
  t268 = (v9825 ^ v7691)
  t269 = (v9861 - v9615)
  t270 = (v9887 - v9853)
  t271 = (v9909 + v9901)
  t272 = (v9853 + v8176)
  t273 = (v9935 + v9927)
  t274 = (v9992 * v8752)
  t275 = (v10009 + v8254)
  t276 = (v10011 - v9988)
  t277 = (v9988 + v9994)
  t278 = concat(extract<63:8>(v10027), 0x0)
  t279 = concat(extract<63:8>(v10027), 0x7e)
  t280 = (v10229 - v10227)
  t281 = (v10249 - v10256)
  t282 = (v10272 + v10264)
  t283 = zext<?>(v10315)
  t284 = (v10316 - v10256)
  t285 = (v10387 - v10389)
  t286 = (v10446 + v10389)
  t287 = (v10469 * v10313)
  t288 = zext<?>(v10482)
  t289 = zext<?>(v10485)
  t290 = (v10494 - v10486)
  t291 = (v10518 + v10486)
  t292 = (v10541 * v10313)
  t293 = (v10543 * v10547)
  t294 = (v10549 + v10471)
  t295 = (v10572 * v10547)
  t296 = (v10578 + v10574)
  t297 = (v10588 * v7135)
  t298 = (v10590 * v10547)
  t299 = (v10598 + v7246)
  t300 = (v10580 * v8254)
  t301 = (v11359 & v11357)
  t302 = (v11699 >> 0x21)
  t303 = zext<?>(v11708)
  t304 = (v11729 * v11361)
  t305 = zext<?>(v11747)
  t306 = zext<?>(v11752)
  t307 = (v11753 << 0x21)
  t308 = (v11761 + v11736)
  t309 = zext<?>(v11776)
  t310 = zext<?>(v11779)
  t311 = (v11787 >> 0x18)
  t312 = concat(0x0, ((v11807 == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v11815)
  t314 = zext<?>(v11826)
  t315 = zext<?>(v11829)
  t316 = (v11827 << 0x18)
  t317 = (v11780 | v11837)
  t318 = (v11789 >> 0x30)
  t319 = concat(0x0, ((v11870 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v11874)
  t321 = concat(0x0, ((v11891 == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v12031)
  t323 = zext<?>(v12039)
  t324 = zext<?>(v12048)
  t325 = (v11844 & v11713)
  t326 = (v12049 << 0x30)
  t327 = (v12064 + v12072)
  t328 = (v12245 - v12247)
  t329 = (v12263 - v12247)
  t330 = (v12334 + v8176)
  t331 = (v12336 + v9829)
  t332 = (v12449 + v11899)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2051)
  t383 = extract<55:48>(v2051)
  t384 = extract<47:40>(v2051)
  t385 = extract<39:32>(v2051)
  t386 = extract<31:24>(v2051)
  t387 = extract<23:16>(v2051)
  t388 = extract<15:8>(v2051)
  t389 = extract<63:56>(v2247)
  t390 = extract<55:48>(v2247)
  t391 = extract<47:40>(v2247)
  t392 = extract<39:32>(v2247)
  t393 = extract<31:24>(v2247)
  t394 = extract<23:16>(v2247)
  t395 = extract<15:8>(v2247)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v3039)
  t418 = extract<55:48>(v3039)
  t419 = extract<47:40>(v3039)
  t420 = extract<39:32>(v3039)
  t421 = extract<31:24>(v3039)
  t422 = extract<23:16>(v3039)
  t423 = extract<15:8>(v3039)
  t424 = extract<63:56>(v3065)
  t425 = extract<55:48>(v3065)
  t426 = extract<47:40>(v3065)
  t427 = extract<39:32>(v3065)
  t428 = extract<31:24>(v3065)
  t429 = extract<23:16>(v3065)
  t430 = extract<15:8>(v3065)
  t431 = extract<63:56>(v3078)
  t432 = extract<55:48>(v3078)
  t433 = extract<47:40>(v3078)
  t434 = extract<39:32>(v3078)
  t435 = extract<31:24>(v3078)
  t436 = extract<23:16>(v3078)
  t437 = extract<15:8>(v3078)
  t438 = extract<63:56>(v3091)
  t439 = extract<55:48>(v3091)
  t440 = extract<47:40>(v3091)
  t441 = extract<39:32>(v3091)
  t442 = extract<31:24>(v3091)
  t443 = extract<23:16>(v3091)
  t444 = extract<15:8>(v3091)
  t445 = extract<63:56>(v3104)
  t446 = extract<55:48>(v3104)
  t447 = extract<47:40>(v3104)
  t448 = extract<39:32>(v3104)
  t449 = extract<31:24>(v3104)
  t450 = extract<23:16>(v3104)
  t451 = extract<15:8>(v3104)
  t452 = extract<63:56>(v3143)
  t453 = extract<55:48>(v3143)
  t454 = extract<47:40>(v3143)
  t455 = extract<39:32>(v3143)
  t456 = extract<31:24>(v3143)
  t457 = extract<23:16>(v3143)
  t458 = extract<15:8>(v3143)
  t459 = extract<63:56>(v3037)
  t460 = extract<55:48>(v3037)
  t461 = extract<47:40>(v3037)
  t462 = extract<39:32>(v3037)
  t463 = extract<31:24>(v3037)
  t464 = extract<23:16>(v3037)
  t465 = extract<15:8>(v3037)
  t466 = extract<63:56>(v3845)
  t467 = extract<55:48>(v3845)
  t468 = extract<47:40>(v3845)
  t469 = extract<39:32>(v3845)
  t470 = extract<31:24>(v3845)
  t471 = extract<23:16>(v3845)
  t472 = extract<15:8>(v3845)
  t473 = extract<63:56>(v4169)
  t474 = extract<55:48>(v4169)
  t475 = extract<47:40>(v4169)
  t476 = extract<39:32>(v4169)
  t477 = extract<31:24>(v4169)
  t478 = extract<23:16>(v4169)
  t479 = extract<15:8>(v4169)
  t480 = extract<31:0>(v4991)
  t481 = extract<31:0>(v5049)
  t482 = (v5112 - v5119)
  t483 = extract<31:0>(v5157)
  t484 = (extract<31:0>(v5136) & 0x1)
  t485 = (v5204 - v5211)
  t486 = extract<31:0>(v5247)
  t487 = (v5286 - v5293)
  t488 = (extract<31:0>(v5315) & extract<31:0>(v5228))
  t489 = (v5317 & v5185)
  t490 = extract<31:0>(v5350)
  t491 = extract<63:56>(v5391)
  t492 = extract<55:48>(v5391)
  t493 = extract<47:40>(v5391)
  t494 = extract<39:32>(v5391)
  t495 = extract<31:24>(v5391)
  t496 = extract<23:16>(v5391)
  t497 = extract<15:8>(v5391)
  t498 = extract<63:56>(v5499)
  t499 = extract<55:48>(v5499)
  t500 = extract<47:40>(v5499)
  t501 = extract<39:32>(v5499)
  t502 = extract<31:24>(v5499)
  t503 = extract<23:16>(v5499)
  t504 = extract<15:8>(v5499)
  t505 = extract<63:56>(v5662)
  t506 = extract<55:48>(v5662)
  t507 = extract<47:40>(v5662)
  t508 = extract<39:32>(v5662)
  t509 = extract<31:24>(v5662)
  t510 = extract<23:16>(v5662)
  t511 = extract<15:8>(v5662)
  t512 = extract<63:56>(v5841)
  t513 = extract<55:48>(v5841)
  t514 = extract<47:40>(v5841)
  t515 = extract<39:32>(v5841)
  t516 = extract<31:24>(v5841)
  t517 = extract<23:16>(v5841)
  t518 = extract<15:8>(v5841)
  t519 = extract<63:56>(v5865)
  t520 = extract<55:48>(v5865)
  t521 = extract<47:40>(v5865)
  t522 = extract<39:32>(v5865)
  t523 = extract<31:24>(v5865)
  t524 = extract<23:16>(v5865)
  t525 = extract<15:8>(v5865)
  t526 = extract<63:56>(v6020)
  t527 = extract<55:48>(v6020)
  t528 = extract<47:40>(v6020)
  t529 = extract<39:32>(v6020)
  t530 = extract<31:24>(v6020)
  t531 = extract<23:16>(v6020)
  t532 = extract<15:8>(v6020)
  t533 = extract<63:56>(v6033)
  t534 = extract<55:48>(v6033)
  t535 = extract<47:40>(v6033)
  t536 = extract<39:32>(v6033)
  t537 = extract<31:24>(v6033)
  t538 = extract<23:16>(v6033)
  t539 = extract<15:8>(v6033)
  t540 = extract<63:56>(v6054)
  t541 = extract<55:48>(v6054)
  t542 = extract<47:40>(v6054)
  t543 = extract<39:32>(v6054)
  t544 = extract<31:24>(v6054)
  t545 = extract<23:16>(v6054)
  t546 = extract<15:8>(v6054)
  t547 = extract<63:56>(v6304)
  t548 = extract<55:48>(v6304)
  t549 = extract<47:40>(v6304)
  t550 = extract<39:32>(v6304)
  t551 = extract<31:24>(v6304)
  t552 = extract<23:16>(v6304)
  t553 = extract<15:8>(v6304)
  t554 = extract<63:56>(v6386)
  t555 = extract<55:48>(v6386)
  t556 = extract<47:40>(v6386)
  t557 = extract<39:32>(v6386)
  t558 = extract<31:24>(v6386)
  t559 = extract<23:16>(v6386)
  t560 = extract<15:8>(v6386)
  t561 = extract<63:56>(v6751)
  t562 = extract<55:48>(v6751)
  t563 = extract<47:40>(v6751)
  t564 = extract<39:32>(v6751)
  t565 = extract<31:24>(v6751)
  t566 = extract<23:16>(v6751)
  t567 = extract<15:8>(v6751)
  t568 = extract<63:56>(v6889)
  t569 = extract<55:48>(v6889)
  t570 = extract<47:40>(v6889)
  t571 = extract<39:32>(v6889)
  t572 = extract<31:24>(v6889)
  t573 = extract<23:16>(v6889)
  t574 = extract<15:8>(v6889)
  t575 = extract<63:56>(v7135)
  t576 = extract<55:48>(v7135)
  t577 = extract<47:40>(v7135)
  t578 = extract<39:32>(v7135)
  t579 = extract<31:24>(v7135)
  t580 = extract<23:16>(v7135)
  t581 = extract<15:8>(v7135)
  t582 = extract<31:0>(v7201)
  t583 = extract<31:0>(v7261)
  t584 = extract<63:56>(v7309)
  t585 = extract<55:48>(v7309)
  t586 = extract<47:40>(v7309)
  t587 = extract<39:32>(v7309)
  t588 = extract<31:24>(v7309)
  t589 = extract<23:16>(v7309)
  t590 = extract<15:8>(v7309)
  t591 = extract<63:56>(v7246)
  t592 = extract<55:48>(v7246)
  t593 = extract<47:40>(v7246)
  t594 = extract<39:32>(v7246)
  t595 = extract<31:24>(v7246)
  t596 = extract<23:16>(v7246)
  t597 = extract<15:8>(v7246)
  t598 = extract<31:0>(v7355)
  t599 = extract<63:56>(v7240)
  t600 = extract<55:48>(v7240)
  t601 = extract<47:40>(v7240)
  t602 = extract<39:32>(v7240)
  t603 = extract<31:24>(v7240)
  t604 = extract<23:16>(v7240)
  t605 = extract<15:8>(v7240)
  t606 = extract<63:56>(v7421)
  t607 = extract<55:48>(v7421)
  t608 = extract<47:40>(v7421)
  t609 = extract<39:32>(v7421)
  t610 = extract<31:24>(v7421)
  t611 = extract<23:16>(v7421)
  t612 = extract<15:8>(v7421)
  t613 = extract<31:0>(v7456)
  t614 = extract<31:0>(v7572)
  t615 = extract<31:0>(v7634)
  t616 = extract<31:0>(v7712)
  t617 = extract<63:56>(v7691)
  t618 = extract<55:48>(v7691)
  t619 = extract<47:40>(v7691)
  t620 = extract<39:32>(v7691)
  t621 = extract<31:24>(v7691)
  t622 = extract<23:16>(v7691)
  t623 = extract<15:8>(v7691)
  t624 = extract<63:56>(v7695)
  t625 = extract<55:48>(v7695)
  t626 = extract<47:40>(v7695)
  t627 = extract<39:32>(v7695)
  t628 = extract<31:24>(v7695)
  t629 = extract<23:16>(v7695)
  t630 = extract<15:8>(v7695)
  t631 = extract<31:0>(v7880)
  t632 = (v7926 - v7933)
  t633 = extract<63:56>(v7969)
  t634 = extract<55:48>(v7969)
  t635 = extract<47:40>(v7969)
  t636 = extract<39:32>(v7969)
  t637 = extract<31:24>(v7969)
  t638 = extract<23:16>(v7969)
  t639 = extract<15:8>(v7969)
  t640 = extract<63:56>(v7993)
  t641 = extract<55:48>(v7993)
  t642 = extract<47:40>(v7993)
  t643 = extract<39:32>(v7993)
  t644 = extract<31:24>(v7993)
  t645 = extract<23:16>(v7993)
  t646 = extract<15:8>(v7993)
  t647 = extract<63:56>(v8010)
  t648 = extract<55:48>(v8010)
  t649 = extract<47:40>(v8010)
  t650 = extract<39:32>(v8010)
  t651 = extract<31:24>(v8010)
  t652 = extract<23:16>(v8010)
  t653 = extract<15:8>(v8010)
  t654 = ((((v8080 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f)
  t655 = zext<?>(v8098)
  t656 = extract<63:56>(v8102)
  t657 = extract<55:48>(v8102)
  t658 = extract<47:40>(v8102)
  t659 = extract<39:32>(v8102)
  t660 = extract<31:24>(v8099)
  t661 = extract<23:16>(v8099)
  t662 = extract<15:8>(v8099)
  t663 = extract<63:56>(v8136)
  t664 = extract<55:48>(v8136)
  t665 = extract<47:40>(v8136)
  t666 = extract<39:32>(v8136)
  t667 = extract<31:24>(v8136)
  t668 = extract<23:16>(v8136)
  t669 = extract<15:8>(v8136)
  t670 = extract<63:56>(v8176)
  t671 = extract<55:48>(v8176)
  t672 = extract<47:40>(v8176)
  t673 = extract<39:32>(v8176)
  t674 = extract<31:24>(v8176)
  t675 = extract<23:16>(v8176)
  t676 = extract<15:8>(v8176)
  t677 = extract<63:56>(v8189)
  t678 = extract<55:48>(v8189)
  t679 = extract<47:40>(v8189)
  t680 = extract<39:32>(v8189)
  t681 = extract<31:24>(v8189)
  t682 = extract<23:16>(v8189)
  t683 = extract<15:8>(v8189)
  t684 = extract<63:56>(v8202)
  t685 = extract<55:48>(v8202)
  t686 = extract<47:40>(v8202)
  t687 = extract<39:32>(v8202)
  t688 = extract<31:24>(v8202)
  t689 = extract<23:16>(v8202)
  t690 = extract<15:8>(v8202)
  t691 = extract<63:56>(v8215)
  t692 = extract<55:48>(v8215)
  t693 = extract<47:40>(v8215)
  t694 = extract<39:32>(v8215)
  t695 = extract<31:24>(v8215)
  t696 = extract<23:16>(v8215)
  t697 = extract<15:8>(v8215)
  t698 = extract<63:56>(v8228)
  t699 = extract<55:48>(v8228)
  t700 = extract<47:40>(v8228)
  t701 = extract<39:32>(v8228)
  t702 = extract<31:24>(v8228)
  t703 = extract<23:16>(v8228)
  t704 = extract<15:8>(v8228)
  t705 = extract<63:56>(v8241)
  t706 = extract<55:48>(v8241)
  t707 = extract<47:40>(v8241)
  t708 = extract<39:32>(v8241)
  t709 = extract<31:24>(v8241)
  t710 = extract<23:16>(v8241)
  t711 = extract<15:8>(v8241)
  t712 = extract<63:56>(v8267)
  t713 = extract<55:48>(v8267)
  t714 = extract<47:40>(v8267)
  t715 = extract<39:32>(v8267)
  t716 = extract<31:24>(v8267)
  t717 = extract<23:16>(v8267)
  t718 = extract<15:8>(v8267)
  t719 = extract<63:56>(v8293)
  t720 = extract<55:48>(v8293)
  t721 = extract<47:40>(v8293)
  t722 = extract<39:32>(v8293)
  t723 = extract<31:24>(v8293)
  t724 = extract<23:16>(v8293)
  t725 = extract<15:8>(v8293)
  t726 = extract<31:0>(v8767)
  t727 = extract<31:0>(v8838)
  t728 = extract<31:0>(v8911)
  t729 = extract<63:56>(v8752)
  t730 = extract<55:48>(v8752)
  t731 = extract<47:40>(v8752)
  t732 = extract<39:32>(v8752)
  t733 = extract<31:24>(v8752)
  t734 = extract<23:16>(v8752)
  t735 = extract<15:8>(v8752)
  t736 = extract<31:0>(v8994)
  t737 = extract<31:0>(v9082)
  t738 = (v9121 - v9128)
  t739 = (extract<31:0>(v9145) & extract<31:0>(v9063))
  t740 = extract<31:0>(v9688)
  t741 = extract<31:0>(v9788)
  t742 = extract<63:56>(v9829)
  t743 = extract<55:48>(v9829)
  t744 = extract<47:40>(v9829)
  t745 = extract<39:32>(v9829)
  t746 = extract<31:24>(v9829)
  t747 = extract<23:16>(v9829)
  t748 = extract<15:8>(v9829)
  t749 = extract<63:56>(v9949)
  t750 = extract<55:48>(v9949)
  t751 = extract<47:40>(v9949)
  t752 = extract<39:32>(v9949)
  t753 = extract<31:24>(v9949)
  t754 = extract<23:16>(v9949)
  t755 = extract<15:8>(v9949)
  t756 = extract<63:56>(v9994)
  t757 = extract<55:48>(v9994)
  t758 = extract<47:40>(v9994)
  t759 = extract<39:32>(v9994)
  t760 = extract<31:24>(v9994)
  t761 = extract<23:16>(v9994)
  t762 = extract<15:8>(v9994)
  t763 = extract<63:56>(v10041)
  t764 = extract<55:48>(v10041)
  t765 = extract<47:40>(v10041)
  t766 = extract<39:32>(v10041)
  t767 = extract<31:24>(v10041)
  t768 = extract<23:16>(v10041)
  t769 = extract<15:8>(v10041)
  t770 = extract<31:0>(v10313)
  t771 = extract<63:56>(v10368)
  t772 = extract<55:48>(v10368)
  t773 = extract<47:40>(v10368)
  t774 = extract<39:32>(v10368)
  t775 = extract<31:24>(v10368)
  t776 = extract<23:16>(v10368)
  t777 = extract<15:8>(v10368)
  t778 = extract<63:56>(v10450)
  t779 = extract<55:48>(v10450)
  t780 = extract<47:40>(v10450)
  t781 = extract<39:32>(v10450)
  t782 = extract<31:24>(v10450)
  t783 = extract<23:16>(v10450)
  t784 = extract<15:8>(v10450)
  t785 = extract<31:0>((v10471 + v10475))
  t786 = (v10482 + 0xedbe6bf1)
  t787 = extract<63:56>(v10522)
  t788 = extract<55:48>(v10522)
  t789 = extract<47:40>(v10522)
  t790 = extract<39:32>(v10522)
  t791 = extract<31:24>(v10522)
  t792 = extract<23:16>(v10522)
  t793 = extract<15:8>(v10522)
  t794 = extract<63:56>(v10553)
  t795 = extract<55:48>(v10553)
  t796 = extract<47:40>(v10553)
  t797 = extract<39:32>(v10553)
  t798 = extract<31:24>(v10553)
  t799 = extract<23:16>(v10553)
  t800 = extract<15:8>(v10553)
  t801 = extract<63:56>(v10667)
  t802 = extract<55:48>(v10667)
  t803 = extract<47:40>(v10667)
  t804 = extract<39:32>(v10667)
  t805 = extract<31:24>(v10667)
  t806 = extract<23:16>(v10667)
  t807 = extract<15:8>(v10667)
  t808 = extract<63:56>(v10686)
  t809 = extract<55:48>(v10686)
  t810 = extract<47:40>(v10686)
  t811 = extract<39:32>(v10686)
  t812 = extract<31:24>(v10686)
  t813 = extract<23:16>(v10686)
  t814 = extract<15:8>(v10686)
  t815 = extract<63:56>(v11361)
  t816 = extract<55:48>(v11361)
  t817 = extract<47:40>(v11361)
  t818 = extract<39:32>(v11361)
  t819 = extract<31:24>(v11361)
  t820 = extract<23:16>(v11361)
  t821 = extract<15:8>(v11361)
  t822 = extract<63:56>(v11630)
  t823 = extract<55:48>(v11630)
  t824 = extract<47:40>(v11630)
  t825 = extract<39:32>(v11630)
  t826 = extract<31:24>(v11630)
  t827 = extract<23:16>(v11630)
  t828 = extract<15:8>(v11630)
  t829 = (extract<31:0>(v11701) * 0xe85a48c7)
  t830 = (extract<31:0>(v11697) * 0xed36d60)
  t831 = (v11747 + v11708)
  t832 = extract<31:0>((0xffffffffffbd6ff7 + v11768))
  t833 = (v11776 & 0xffffff)
  t834 = (v11779 - 0xbd6ff7)
  t835 = (extract<31:0>(v11791) + extract<31:0>(v11813))
  t836 = extract<31:0>((v11816 + v11824))
  t837 = (0xffffff & v11826)
  t838 = (v11815 & 0xffffff)
  t839 = (extract<31:0>(v11872) & extract<31:0>(v11813))
  t840 = (v11829 - 0x96e31)
  t841 = extract<63:56>(v11899)
  t842 = extract<55:48>(v11899)
  t843 = extract<47:40>(v11899)
  t844 = extract<39:32>(v11899)
  t845 = extract<31:24>(v11899)
  t846 = extract<23:16>(v11899)
  t847 = extract<15:8>(v11899)
  t848 = extract<63:56>(v11912)
  t849 = extract<55:48>(v11912)
  t850 = extract<47:40>(v11912)
  t851 = extract<39:32>(v11912)
  t852 = extract<31:24>(v11912)
  t853 = extract<23:16>(v11912)
  t854 = extract<15:8>(v11912)
  t855 = extract<63:56>(v11938)
  t856 = extract<55:48>(v11938)
  t857 = extract<47:40>(v11938)
  t858 = extract<39:32>(v11938)
  t859 = extract<31:24>(v11938)
  t860 = extract<23:16>(v11938)
  t861 = extract<15:8>(v11938)
  t862 = extract<63:56>(v11951)
  t863 = extract<55:48>(v11951)
  t864 = extract<47:40>(v11951)
  t865 = extract<39:32>(v11951)
  t866 = extract<31:24>(v11951)
  t867 = extract<23:16>(v11951)
  t868 = extract<15:8>(v11951)
  t869 = extract<63:56>(v11964)
  t870 = extract<55:48>(v11964)
  t871 = extract<47:40>(v11964)
  t872 = extract<39:32>(v11964)
  t873 = extract<31:24>(v11964)
  t874 = extract<23:16>(v11964)
  t875 = extract<15:8>(v11964)
  t876 = extract<63:56>(v11977)
  t877 = extract<55:48>(v11977)
  t878 = extract<47:40>(v11977)
  t879 = extract<39:32>(v11977)
  t880 = extract<31:24>(v11977)
  t881 = extract<23:16>(v11977)
  t882 = extract<15:8>(v11977)
  t883 = extract<63:56>(v11990)
  t884 = extract<55:48>(v11990)
  t885 = extract<47:40>(v11990)
  t886 = extract<39:32>(v11990)
  t887 = extract<31:24>(v11990)
  t888 = extract<23:16>(v11990)
  t889 = extract<15:8>(v11990)
  t890 = extract<63:56>(v12003)
  t891 = extract<55:48>(v12003)
  t892 = extract<47:40>(v12003)
  t893 = extract<39:32>(v12003)
  t894 = extract<31:24>(v12003)
  t895 = extract<23:16>(v12003)
  t896 = extract<15:8>(v12003)
  t897 = extract<63:56>(v12016)
  t898 = extract<55:48>(v12016)
  t899 = extract<47:40>(v12016)
  t900 = extract<39:32>(v12016)
  t901 = extract<31:24>(v12016)
  t902 = extract<23:16>(v12016)
  t903 = extract<15:8>(v12016)
  t904 = (extract<31:0>(v12029) | v11874)
  t905 = (v12031 + extract<31:0>(v11851))
  t906 = (v12039 + 0x1517)
  t907 = extract<63:56>(v12344)
  t908 = extract<55:48>(v12344)
  t909 = extract<47:40>(v12344)
  t910 = extract<39:32>(v12344)
  t911 = extract<31:24>(v12344)
  t912 = extract<23:16>(v12344)
  t913 = extract<15:8>(v12344)
  t914 = extract<63:56>(v12517)
  t915 = extract<55:48>(v12517)
  t916 = extract<47:40>(v12517)
  t917 = extract<39:32>(v12517)
  t918 = extract<31:24>(v12517)
  t919 = extract<23:16>(v12517)
  t920 = extract<15:8>(v12517)
  t921 = extract<63:56>(v12533)
  t922 = extract<55:48>(v12533)
  t923 = extract<47:40>(v12533)
  t924 = extract<39:32>(v12533)
  t925 = extract<31:24>(v12533)
  t926 = extract<23:16>(v12533)
  t927 = extract<15:8>(v12533)
  t928 = extract<63:56>(v12491)
  t929 = extract<55:48>(v12491)
  t930 = extract<47:40>(v12491)
  t931 = extract<39:32>(v12491)
  t932 = extract<31:24>(v12491)
  t933 = extract<23:16>(v12491)
  t934 = extract<15:8>(v12491)
  t935 = extract<63:56>(v12525)
  t936 = extract<55:48>(v12525)
  t937 = extract<47:40>(v12525)
  t938 = extract<39:32>(v12525)
  t939 = extract<31:24>(v12525)
  t940 = extract<23:16>(v12525)
  t941 = extract<15:8>(v12525)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18011055a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816d8022: mov rbp, rsp
    rbp = v2770;

    // 0x1816d802c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1816d8057: mov r8, rcx
    r8 = v2825;

    // 0x1816d805e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1816d807a: mov rcx, rsi
    rcx = v2840;

    // 0x1816d807d: mov rdi, rsi
    rdi = v2840;

    // 0x1816d8097: imul rax, r8
    rax = v2886;

    // 0x1816d80a8: add r13, qword ptr [r12 + 0x120]
    r13 = t1;

    // 0x1816d80d0: mov r8, rdx
    r8 = v2792;

    // 0x1816d80ef: mov r10, r8
    r10 = v2946;

    // 0x1816d80f6: mov rsi, rdi
    rsi = v2855;

    // 0x1816d8110: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1816d811b: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x1816d8120: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1816d8129: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1816d8135: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1816d813e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816d814d: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1816d8159: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816d8174: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816d8180: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1816d819e: mov r15, rdi
    r15 = v3156;

    // 0x1816d81a1: xor r15, r11
    r15 = v3158;

    // 0x1816d81a8: mov rdx, r15
    rdx = v3169;

    // 0x1816d81b6: mov rsi, r15
    rsi = v3169;

    // 0x1816d81d7: mov rdx, rdi
    rdx = v3156;

    // 0x1816d81da: xor rdx, r12
    rdx = v3237;

    // 0x1816d81e1: mov r10, rdx
    r10 = v3248;

    // 0x1816d81e8: mov r15, rdx
    r15 = v3248;

    // 0x1816d820e: mov r11, rdi
    r11 = v3156;

    // 0x1816d8218: xor r11, r10
    r11 = v3303;

    // 0x1816d821f: mov rdx, r11
    rdx = v3325;

    // 0x1816d8226: mov r12, r11
    r12 = v3325;

    // 0x1816d8254: mov r10, rsi
    r10 = v3281;

    // 0x1816d8272: mov r11, r9
    r11 = v2851;

    // 0x1816d8279: sub r11, rbx
    r11 = t2;

    // 0x1816d827c: imul r11, qword ptr [rbp - 0x10]
    r11 = v3448;

    // 0x1816d8288: sub r15, rbx
    r15 = t3;

    // 0x1816d828b: sub r15, r11
    r15 = t4;

    // 0x1816d828e: add r11, rbx
    r11 = t5;

    // 0x1816d82a5: xor rdi, rbx
    rdi = v3502;

    // 0x1816d82ac: mov rsi, rdi
    rsi = v3511;

    // 0x1816d82b3: mov rdx, rdi
    rdx = v3511;

    // 0x1816d82ee: mov rbx, rax
    rbx = v3586;

    // 0x1816d82f5: add r8, r15
    r8 = v3470;

    // 0x1816d82f8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2825;

    // 0x1816d82fc: imul r8, rcx
    r8 = v3610;

    // 0x1816d830e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2946;

    // 0x1816d8315: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2840;

    // 0x1816d8337: imul rax, rcx
    rax = v3657;

    // 0x1816d8366: mov rdx, r8
    rdx = v3624;

    // 0x1816d8389: or rdx, rax
    rdx = v3750;

    // 0x1816d838c: sub r13, rdx
    r13 = t6;

    // 0x1816d83a0: add r8, r13
    r8 = t7;

    // 0x1816d83b0: mov rcx, rsi
    rcx = v3628;

    // 0x1816d83c4: imul r8, qword ptr [rbp - 0x10]
    r8 = v3808;

    // 0x1816d83da: sub rax, r8
    rax = t8;

    // 0x1816d83dd: mov r11, rax
    r11 = v3870;

    // 0x1816d83ea: mov r8, qword ptr [rbp - 0x78]
    r8 = v3117;

    // 0x1816d83ee: mov rdi, r8
    rdi = v3882;

    // 0x1816d83f8: mov rsi, rdi
    rsi = v3893;

    // 0x1816d8407: mov r10, rdi
    r10 = v3893;

    // 0x1816d8418: add r9, r11
    r9 = v3878;

    // 0x1816d841b: mov rbx, r9
    rbx = v3947;

    // 0x1816d8425: mov r11, r10
    r11 = v3964;

    // 0x1816d8432: mov rdi, r8
    rdi = v3882;

    // 0x1816d8435: mov r9, r8
    r9 = v3882;

    // 0x1816d843f: mov rsi, rdi
    rsi = v3983;

    // 0x1816d8446: mov r8, rdi
    r8 = v3983;

    // 0x1816d8464: mov rdi, r9
    rdi = v3974;

    // 0x1816d846e: mov rsi, rdi
    rsi = v4038;

    // 0x1816d8475: mov r10, rdi
    r10 = v4038;

    // 0x1816d84a3: mov rdi, r9
    rdi = v3974;

    // 0x1816d84ad: mov rsi, rdi
    rsi = v4109;

    // 0x1816d84b4: mov r10, rdi
    r10 = v4109;

    // 0x1816d84d8: imul rbx, qword ptr [rbp - 0x20]
    rbx = v3955;

    // 0x1816d84e4: mov rcx, r11
    rcx = v3968;

    // 0x1816d8511: mov r10, r9
    r10 = v3974;

    // 0x1816d851b: mov rsi, r10
    rsi = v4241;

    // 0x1816d8522: mov r12, r10
    r12 = v4241;

    // 0x1816d8557: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3130;

    // 0x1816d855b: mov r8, rbx
    r8 = v4313;

    // 0x1816d855e: xor r8, rax
    r8 = v4311;

    // 0x1816d8565: mov rsi, r8
    rsi = v4324;

    // 0x1816d856c: mov r9, qword ptr [rbp - 0x40]
    r9 = v2946;

    // 0x1816d8579: mov r12, r8
    r12 = v4324;

    // 0x1816d85a1: mov rdi, rbx
    rdi = v4313;

    // 0x1816d85a4: xor rdi, rax
    rdi = v4405;

    // 0x1816d85ab: mov rsi, rdi
    rsi = v4416;

    // 0x1816d85b2: mov r8, rdi
    r8 = v4416;

    // 0x1816d85bc: shr r8, cl
    r8 = v4433;

    // 0x1816d85e0: mov r10, rbx
    r10 = v4313;

    // 0x1816d85e3: xor r10, rax
    r10 = v4476;

    // 0x1816d85ea: mov rsi, r10
    rsi = v4487;

    // 0x1816d85f1: mov r12, r10
    r12 = v4487;

    // 0x1816d861c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2948;

    // 0x1816d8631: sub r13, r14
    r13 = v4573;

    // 0x1816d8634: imul r13, rcx
    r13 = v4575;

    // 0x1816d8648: mov r10, rbx
    r10 = v4313;

    // 0x1816d864b: xor r10, rdi
    r10 = v4596;

    // 0x1816d8652: mov rsi, r10
    rsi = v4607;

    // 0x1816d8659: mov r12, r10
    r12 = v4607;

    // 0x1816d8670: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3707;

    // 0x1816d8682: mov r11, r9
    r11 = v4666;

    // 0x1816d869a: mov r9, rcx
    r9 = v4699;

    // 0x1816d86a7: xor rbx, rax
    rbx = v4703;

    // 0x1816d86ae: mov rsi, rbx
    rsi = v4712;

    // 0x1816d86b5: mov r10, rbx
    r10 = v4712;

    // 0x1816d86de: add r13, r14
    r13 = v4583;

    // 0x1816d86e1: mov rax, r10
    rax = v4776;

    // 0x1816d8705: sub r11, rsi
    r11 = v4828;

    // 0x1816d8712: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3156;

    // 0x1816d8719: xor rcx, rax
    rcx = v4844;

    // 0x1816d8720: mov rdx, rcx
    rdx = v4855;

    // 0x1816d8727: mov rdi, rcx
    rdi = v4855;

    // 0x1816d872a: mov r8, rcx
    r8 = v4855;

    // 0x1816d8748: mov rax, qword ptr [rbp - 0x40]
    rax = v2946;

    // 0x1816d874c: mov r9, qword ptr [rbp - 0x20]
    r9 = v2825;

    // 0x1816d875a: imul r11, rax
    r11 = v4836;

    // 0x1816d8761: sub rdi, rsi
    rdi = v4938;

    // 0x1816d877e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3037;

    // 0x1816d8782: mov rdi, r8
    rdi = v4974;

    // 0x1816d8785: xor rdi, rax
    rdi = t9;

    // 0x1816d8788: imul rdi, rax
    rdi = t10;

    // 0x1816d878c: mov rdx, rdi
    rdx = v4985;

    // 0x1816d878f: shr rdx, 0x3c
    rdx = t11;

    // 0x1816d8793: mov r12, rdi
    r12 = v4985;

    // 0x1816d8798: shr r12, cl
    r12 = t12;

    // 0x1816d879b: mov ecx, edx
    rcx = t13;

    // 0x1816d879d: shr r12, cl
    r12 = t14;

    // 0x1816d87a0: xor r12, rdi
    r12 = t15;

    // 0x1816d87a3: imul r12, rax
    r12 = t16;

    // 0x1816d87b1: mov rdi, r8
    rdi = v4974;

    // 0x1816d87b4: mov r14, r8
    r14 = v4974;

    // 0x1816d87b7: xor rdi, rax
    rdi = t17;

    // 0x1816d87ba: imul rdi, rax
    rdi = t18;

    // 0x1816d87be: mov rdx, rdi
    rdx = v5043;

    // 0x1816d87c1: shr rdx, 0x3c
    rdx = t19;

    // 0x1816d87c5: mov r8, rdi
    r8 = v5043;

    // 0x1816d87ca: shr r8, cl
    r8 = t20;

    // 0x1816d87cd: mov ecx, edx
    rcx = t21;

    // 0x1816d87cf: shr r8, cl
    r8 = t22;

    // 0x1816d87d2: xor r8, rdi
    r8 = t23;

    // 0x1816d87d5: imul r8, rax
    r8 = t24;

    // 0x1816d87d9: mov rax, qword ptr [rbp - 0x38]
    rax = v3586;

    // 0x1816d87e8: xor r8, r12
    r8 = t25;

    // 0x1816d87fa: sete dil
    rdi = t26;

    // 0x1816d8808: mov r8, r14
    r8 = v5034;

    // 0x1816d880b: mov r15, r14
    r15 = v5034;

    // 0x1816d880e: xor r8, rax
    r8 = t27;

    // 0x1816d8811: imul r8, rax
    r8 = t28;

    // 0x1816d8815: mov rdx, r8
    rdx = v5151;

    // 0x1816d8818: shr rdx, 0x3c
    rdx = t29;

    // 0x1816d881c: mov r14, r8
    r14 = v5151;

    // 0x1816d8821: shr r14, cl
    r14 = t30;

    // 0x1816d8824: mov ecx, edx
    rcx = t31;

    // 0x1816d8826: shr r14, cl
    r14 = t32;

    // 0x1816d8829: and edi, r9d
    rdi = t33;

    // 0x1816d882c: xor r14, r8
    r14 = t34;

    // 0x1816d882f: imul r14, rax
    r14 = t35;

    // 0x1816d8833: xor r14, r12
    r14 = t36;

    // 0x1816d8846: sete r8b
    r8 = t37;

    // 0x1816d8854: mov r14, r15
    r14 = v5142;

    // 0x1816d8857: xor r14, rax
    r14 = t38;

    // 0x1816d885a: imul r14, rax
    r14 = t39;

    // 0x1816d885e: mov rdx, r14
    rdx = v5241;

    // 0x1816d8861: shr rdx, 0x3c
    rdx = t40;

    // 0x1816d8865: mov r15, r14
    r15 = v5241;

    // 0x1816d886a: shr r15, cl
    r15 = t41;

    // 0x1816d886d: mov ecx, edx
    rcx = t42;

    // 0x1816d886f: shr r15, cl
    r15 = t43;

    // 0x1816d8872: xor r15, r14
    r15 = t44;

    // 0x1816d8875: imul r15, rax
    r15 = t45;

    // 0x1816d8879: xor r15, r12
    r15 = t46;

    // 0x1816d8889: mov rax, qword ptr [rbp - 0xb8]
    rax = v3780;

    // 0x1816d8890: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3845;

    // 0x1816d8897: lea rax, [rcx + rax]
    rax = t47;

    // 0x1816d889b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4169;

    // 0x1816d88ac: sete r15b
    r15 = t48;

    // 0x1816d88b0: and r15d, r8d
    r15 = t49;

    // 0x1816d88b3: and r15d, edi
    r15 = t50;

    // 0x1816d88c0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3037;

    // 0x1816d88c4: xor rcx, rax
    rcx = t51;

    // 0x1816d88c7: imul rcx, rax
    rcx = t52;

    // 0x1816d88cb: mov rdx, rcx
    rdx = v5344;

    // 0x1816d88ce: shr rdx, 0x3c
    rdx = t53;

    // 0x1816d88d2: mov r14, rcx
    r14 = v5344;

    // 0x1816d88d5: mov rdi, rcx
    rdi = v5344;

    // 0x1816d88da: shr r14, cl
    r14 = t54;

    // 0x1816d88dd: mov ecx, edx
    rcx = t55;

    // 0x1816d88df: shr r14, cl
    r14 = t56;

    // 0x1816d88e2: xor r14, rdi
    r14 = t57;

    // 0x1816d88e5: imul r14, rax
    r14 = t58;

    // 0x1816d88e9: xor r14, r12
    r14 = t59;

    // 0x1816d88f0: mov rax, r14
    rax = v5391;

    // 0x1816d88f3: sub rax, r13
    rax = t60;

    // 0x1816d88f6: sub rax, rsi
    rax = v5411;

    // 0x1816d88f9: sub rax, r11
    rax = t61;

    // 0x1816d88fc: sub rax, r10
    rax = v5427;

    // 0x1816d8909: add rcx, rax
    rcx = t62;

    // 0x1816d8913: add r13, rsi
    r13 = v5453;

    // 0x1816d8919: add r13, r10
    r13 = v5469;

    // 0x1816d8929: imul rcx, r15
    rcx = t63;

    // 0x1816d892d: add rax, rcx
    rax = t64;

    // 0x1816d8934: mov rax, qword ptr [rbp - 0xd0]
    rax = v3564;

    // 0x1816d894e: mov rcx, r9
    rcx = v5311;

    // 0x1816d8951: mov rax, qword ptr [rbp - 0x58]
    rax = v3091;

    // 0x1816d8955: sub rcx, rax
    rcx = t65;

    // 0x1816d8958: imul rcx, qword ptr [rbp - 0x28]
    rcx = v5559;

    // 0x1816d895d: add rcx, rax
    rcx = t66;

    // 0x1816d8960: mov rax, qword ptr [rbp - 0x68]
    rax = v3065;

    // 0x1816d8964: sub rax, rcx
    rax = t67;

    // 0x1816d8967: mov r14, qword ptr [rbp - 0x18]
    r14 = v4747;

    // 0x1816d896b: or r14, qword ptr [rbp - 0x10]
    r14 = v4921;

    // 0x1816d896f: mov rdx, r14
    rdx = v5591;

    // 0x1816d8972: imul rdx, rax
    rdx = v5581;

    // 0x1816d8976: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3624;

    // 0x1816d897d: sub rsi, rcx
    rsi = t68;

    // 0x1816d8980: add rcx, rdx
    rcx = t69;

    // 0x1816d8983: sub rsi, rdx
    rsi = t70;

    // 0x1816d8986: sub rax, rdx
    rax = t71;

    // 0x1816d898e: add rcx, rsi
    rcx = v5614;

    // 0x1816d8991: sub rax, rsi
    rax = v5630;

    // 0x1816d8994: imul rax, r15
    rax = t72;

    // 0x1816d8998: add rax, rcx
    rax = t73;

    // 0x1816d89a4: mov rbx, r9
    rbx = v5311;

    // 0x1816d89aa: mov r8, r9
    r8 = v5311;

    // 0x1816d89bb: mov rcx, r13
    rcx = v5708;

    // 0x1816d89c9: mov r10, rdx
    r10 = v5721;

    // 0x1816d89db: add r10, rax
    r10 = v5734;

    // 0x1816d89de: mov rdi, r10
    rdi = v5749;

    // 0x1816d89e1: add r10, rcx
    r10 = v5714;

    // 0x1816d89fe: add r11, r10
    r11 = v5783;

    // 0x1816d8a0b: add r10, rax
    r10 = v5793;

    // 0x1816d8a1e: mov r12, r11
    r12 = v5785;

    // 0x1816d8a2d: or rcx, r15
    rcx = t74;

    // 0x1816d8a34: mov rax, qword ptr [rbp - 0x48]
    rax = v3039;

    // 0x1816d8a38: imul rax, rcx
    rax = t75;

    // 0x1816d8a3c: add rax, r9
    rax = v5861;

    // 0x1816d8a90: mov r8, rsi
    r8 = v5776;

    // 0x1816d8aa3: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2673;

    // 0x1816d8aaa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5499;

    // 0x1816d8ab2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5865;

    // 0x1816d8abc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5662;

    // 0x1816d8aca: mov rcx, r10
    rcx = v5886;

    // 0x1816d8b27: mov r8, qword ptr [rbp - 0x40]
    r8 = v2946;

    // 0x1816d8b42: mov r9, qword ptr [rbp - 0x28]
    r9 = v4555;

    // 0x1816d8b46: imul rax, r9
    rax = v6206;

    // 0x1816d8b4d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3078;

    // 0x1816d8b54: sub rcx, rax
    rcx = t76;

    // 0x1816d8b57: imul r14, rcx
    r14 = v6230;

    // 0x1816d8b5b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3143;

    // 0x1816d8b62: sub rsi, rax
    rsi = t77;

    // 0x1816d8b65: add rax, r14
    rax = t78;

    // 0x1816d8b68: sub rsi, r14
    rsi = t79;

    // 0x1816d8b6b: sub rcx, r14
    rcx = t80;

    // 0x1816d8b6e: mov r12, qword ptr [rbp - 0x38]
    r12 = v5090;

    // 0x1816d8b76: add rax, rsi
    rax = v6252;

    // 0x1816d8b79: sub rcx, rsi
    rcx = v6268;

    // 0x1816d8b7c: imul rcx, r15
    rcx = t81;

    // 0x1816d8b80: mov r14, r15
    r14 = v5326;

    // 0x1816d8b83: add rcx, rax
    rcx = t82;

    // 0x1816d8b9a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3104;

    // 0x1816d8ba1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2840;

    // 0x1816d8ba5: sub rcx, rdi
    rcx = t83;

    // 0x1816d8ba8: sub rcx, rax
    rcx = t84;

    // 0x1816d8bab: mov rsi, rcx
    rsi = v6344;

    // 0x1816d8bb8: add rcx, rsi
    rcx = t85;

    // 0x1816d8bbb: imul rcx, qword ptr [rbp - 0x60]
    rcx = t86;

    // 0x1816d8bd0: add rsi, rcx
    rsi = t87;

    // 0x1816d8bda: mov rcx, r13
    rcx = v6018;

    // 0x1816d8bee: mov rax, qword ptr [rbp - 0xd8]
    rax = v4376;

    // 0x1816d8c07: mov r8, r9
    r8 = v6214;

    // 0x1816d8c0a: or rax, r9
    rax = v6214;

    // 0x1816d8c0d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4747;

    // 0x1816d8c11: or rax, rbx
    rax = v6437;

    // 0x1816d8c1e: mov r9, qword ptr [rbp - 0x70]
    r9 = v3130;

    // 0x1816d8c29: imul rax, r9
    rax = v6461;

    // 0x1816d8c3a: mov r15, qword ptr [rbp - 0x10]
    r15 = v4921;

    // 0x1816d8c42: add r10, rdi
    r10 = v6501;

    // 0x1816d8c45: sub r9, rdi
    r9 = v6491;

    // 0x1816d8c52: add rdx, rsi
    rdx = v6521;

    // 0x1816d8c55: imul rdx, r8
    rdx = v6523;

    // 0x1816d8c6d: sub rsi, rax
    rsi = v6535;

    // 0x1816d8c7d: imul rdi, r15
    rdi = v6567;

    // 0x1816d8c91: mov r11, r12
    r11 = v6276;

    // 0x1816d8c98: or r11, r14
    r11 = v6302;

    // 0x1816d8c9f: add r9, r10
    r9 = v6505;

    // 0x1816d8ca9: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4186;

    // 0x1816d8cb0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4776;

    // 0x1816d8ccb: lea r10, [r12 + r9]
    r10 = v6633;

    // 0x1816d8ccf: mov r15, qword ptr [rbp - 0x88]
    r15 = v3024;

    // 0x1816d8ce6: imul rbx, qword ptr [rbp - 0x10]
    rbx = v6673;

    // 0x1816d8ceb: mov r11, qword ptr [rbp - 0x30]
    r11 = v5391;

    // 0x1816d8cef: sub r11, r10
    r11 = t88;

    // 0x1816d8cf2: sub r11, rbx
    r11 = t89;

    // 0x1816d8cff: add r10, r11
    r10 = t90;

    // 0x1816d8d05: add r12, r9
    r12 = v6713;

    // 0x1816d8d18: imul r10, r14
    r10 = t91;

    // 0x1816d8d1c: add r9, r10
    r9 = t92;

    // 0x1816d8d3a: add r13, qword ptr [rbp - 0x110]
    r13 = v3052;

    // 0x1816d8d41: sub rsi, r8
    rsi = v6579;

    // 0x1816d8d51: imul r9, r14
    r9 = t93;

    // 0x1816d8d58: add rdx, rax
    rdx = v6821;

    // 0x1816d8d5e: add rdx, r8
    rdx = v6837;

    // 0x1816d8d61: add rdx, r9
    rdx = t94;

    // 0x1816d8d6e: add rax, rdx
    rax = t95;

    // 0x1816d8d71: add rax, qword ptr [rbp - 0x20]
    rax = t96;

    // 0x1816d8d75: mov r12, rcx
    r12 = v6405;

    // 0x1816d8d7f: pop rbp
    rbp = v2057;

    // 0x180c21939: mov rbp, rsp
    rbp = v6894;

    // 0x180c21943: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v6772;

    // 0x180c2196a: mov rsi, rcx
    rsi = v6944;

    // 0x180c21983: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180c2198b: mov r9, r12
    r9 = v6879;

    // 0x180c219ab: mov r12, rsi
    r12 = v6946;

    // 0x180c219d6: imul rcx, rsi
    rcx = v7062;

    // 0x180c21a04: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x180c21a0b: mov r13, r9
    r13 = v6980;

    // 0x180c21a1f: mov r11, rdx
    r11 = v7161;

    // 0x180c21a30: imul rdx, rax
    rdx = t97;

    // 0x180c21a3e: mov rsi, rdx
    rsi = v7178;

    // 0x180c21a41: mov r8, rdx
    r8 = v7178;

    // 0x180c21a44: xor rsi, rax
    rsi = t98;

    // 0x180c21a47: imul rsi, rax
    rsi = t99;

    // 0x180c21a4b: mov rdx, rsi
    rdx = v7195;

    // 0x180c21a4e: shr rdx, 0x3c
    rdx = t100;

    // 0x180c21a52: mov r9, rsi
    r9 = v7195;

    // 0x180c21a58: shr r9, cl
    r9 = t101;

    // 0x180c21a5b: mov ecx, edx
    rcx = t102;

    // 0x180c21a5d: shr r9, cl
    r9 = t103;

    // 0x180c21a60: xor r9, rsi
    r9 = t104;

    // 0x180c21a63: imul r9, rax
    r9 = t105;

    // 0x180c21a67: mov r10, r9
    r10 = v7236;

    // 0x180c21a74: mov rsi, r8
    rsi = v7186;

    // 0x180c21a77: mov r9, r8
    r9 = v7186;

    // 0x180c21a7a: xor rsi, rax
    rsi = t106;

    // 0x180c21a7d: imul rsi, rax
    rsi = t107;

    // 0x180c21a81: mov rdx, rsi
    rdx = v7255;

    // 0x180c21a84: shr rdx, 0x3c
    rdx = t108;

    // 0x180c21a88: mov r8, rsi
    r8 = v7255;

    // 0x180c21a8e: shr r8, cl
    r8 = t109;

    // 0x180c21a91: mov ecx, edx
    rcx = t110;

    // 0x180c21a93: shr r8, cl
    r8 = t111;

    // 0x180c21a96: xor r8, rsi
    r8 = t112;

    // 0x180c21a99: imul r8, rax
    r8 = t113;

    // 0x180c21a9d: xor r8, r10
    r8 = t114;

    // 0x180c21aaa: xor rax, r8
    rax = t115;

    // 0x180c21abb: mov rsi, r9
    rsi = v7246;

    // 0x180c21ac5: xor rsi, rax
    rsi = t116;

    // 0x180c21ac8: imul rsi, rax
    rsi = t117;

    // 0x180c21acc: mov rdx, rsi
    rdx = v7349;

    // 0x180c21acf: shr rdx, 0x3c
    rdx = t118;

    // 0x180c21ad3: mov r8, rsi
    r8 = v7349;

    // 0x180c21add: shr r8, cl
    r8 = t119;

    // 0x180c21ae0: mov ecx, edx
    rcx = t120;

    // 0x180c21ae2: shr r8, cl
    r8 = t121;

    // 0x180c21ae5: xor r8, rsi
    r8 = t122;

    // 0x180c21ae8: imul r8, rax
    r8 = t123;

    // 0x180c21aec: xor r8, r10
    r8 = t124;

    // 0x180c21b00: xor rax, r8
    rax = t125;

    // 0x180c21b11: mov rsi, r9
    rsi = v7246;

    // 0x180c21b14: xor rsi, rax
    rsi = t126;

    // 0x180c21b17: imul rsi, rax
    rsi = t127;

    // 0x180c21b1b: mov rdx, rsi
    rdx = v7450;

    // 0x180c21b1e: shr rdx, 0x3c
    rdx = t128;

    // 0x180c21b22: mov r15, rsi
    r15 = v7450;

    // 0x180c21b28: shr r15, cl
    r15 = t129;

    // 0x180c21b2b: mov ecx, edx
    rcx = t130;

    // 0x180c21b2d: shr r15, cl
    r15 = t131;

    // 0x180c21b30: xor r15, rsi
    r15 = t132;

    // 0x180c21b33: imul r15, rax
    r15 = t133;

    // 0x180c21b40: xor r15, r10
    r15 = t134;

    // 0x180c21b4f: xor r11, r15
    r11 = t135;

    // 0x180c21b52: sete al
    rax = t136;

    // 0x180c21b59: mov rcx, qword ptr [r13 + 8]
    rcx = v2059;

    // 0x180c21b67: mov r15, rcx
    r15 = v7551;

    // 0x180c21b6a: mov rbx, rcx
    rbx = v7551;

    // 0x180c21b6d: xor r15, r8
    r15 = t137;

    // 0x180c21b70: imul r15, r8
    r15 = t138;

    // 0x180c21b74: mov rsi, r15
    rsi = v7566;

    // 0x180c21b77: shr rsi, 0x3c
    rsi = t139;

    // 0x180c21b81: mov rdx, r15
    rdx = v7566;

    // 0x180c21b86: shr rdx, cl
    rdx = t140;

    // 0x180c21b89: mov ecx, esi
    rcx = t141;

    // 0x180c21b8b: shr rdx, cl
    rdx = t142;

    // 0x180c21b98: mov rsi, rbx
    rsi = v7557;

    // 0x180c21b9b: xor rsi, r14
    rsi = t143;

    // 0x180c21b9e: imul rsi, r14
    rsi = t144;

    // 0x180c21ba2: mov r9, rsi
    r9 = v7628;

    // 0x180c21ba5: shr r9, 0x3c
    r9 = t145;

    // 0x180c21ba9: mov r13, rsi
    r13 = v7628;

    // 0x180c21bae: shr r13, cl
    r13 = t146;

    // 0x180c21bb1: mov ecx, r9d
    rcx = t147;

    // 0x180c21bb4: shr r13, cl
    r13 = t148;

    // 0x180c21bb7: xor rdx, r15
    rdx = t149;

    // 0x180c21bba: imul rdx, r8
    rdx = t150;

    // 0x180c21bbe: xor r13, rsi
    r13 = t151;

    // 0x180c21bc1: imul r13, r14
    r13 = t152;

    // 0x180c21bc5: xor r13, rdx
    r13 = t153;

    // 0x180c21bc8: mov r15, rdx
    r15 = v7669;

    // 0x180c21bd5: mov rdx, rbx
    rdx = v7557;

    // 0x180c21bd8: mov r9, rbx
    r9 = v7557;

    // 0x180c21bdb: xor r9, r8
    r9 = t154;

    // 0x180c21bde: imul r9, r8
    r9 = t155;

    // 0x180c21be2: mov rsi, r9
    rsi = v7706;

    // 0x180c21be5: shr rsi, 0x3c
    rsi = t156;

    // 0x180c21be9: mov r14, r9
    r14 = v7706;

    // 0x180c21bf3: shr r14, cl
    r14 = t157;

    // 0x180c21bf6: mov ecx, esi
    rcx = t158;

    // 0x180c21bf8: shr r14, cl
    r14 = t159;

    // 0x180c21c05: xor rcx, r13
    rcx = t160;

    // 0x180c21c08: xor r14, r9
    r14 = t161;

    // 0x180c21c0b: imul r14, r8
    r14 = t162;

    // 0x180c21c0f: xor r14, r15
    r14 = t163;

    // 0x180c21c12: mov r8, r15
    r8 = v7691;

    // 0x180c21c26: xor rsi, r14
    rsi = t164;

    // 0x180c21c3d: mov rdi, r12
    rdi = v7016;

    // 0x180c21c4a: or rsi, rcx
    rsi = t165;

    // 0x180c21c4d: sete r15b
    r15 = t166;

    // 0x180c21c5b: mov r14, rdx
    r14 = v7695;

    // 0x180c21c5e: mov r12, rdx
    r12 = v7695;

    // 0x180c21c68: xor r14, r9
    r14 = t167;

    // 0x180c21c6b: imul r14, r9
    r14 = t168;

    // 0x180c21c6f: mov rsi, r14
    rsi = v7874;

    // 0x180c21c72: shr rsi, 0x3c
    rsi = t169;

    // 0x180c21c76: mov r13, r14
    r13 = v7874;

    // 0x180c21c7b: shr r13, cl
    r13 = t170;

    // 0x180c21c7e: mov ecx, esi
    rcx = t171;

    // 0x180c21c80: shr r13, cl
    r13 = t172;

    // 0x180c21c83: xor r13, r14
    r13 = t173;

    // 0x180c21c86: imul r13, r9
    r13 = t174;

    // 0x180c21c8a: and r15b, dil
    r15 = t175;

    // 0x180c21c8d: xor r13, r8
    r13 = t176;

    // 0x180c21ca2: sete dl
    rdx = t177;

    // 0x180c21cb2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7421;

    // 0x180c21cb6: or rsi, qword ptr [rbp - 0x28]
    rsi = t178;

    // 0x180c21cbe: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6980;

    // 0x180c21cc5: mov r14, qword ptr [r8 + 0x178]
    r14 = v2057;

    // 0x180c21cd6: imul rdi, r14
    rdi = t179;

    // 0x180c21cde: mov rcx, qword ptr [r8 + 0x38]
    rcx = v6033;

    // 0x180c21ce2: add rcx, rdi
    rcx = t180;

    // 0x180c21cfd: mov rcx, rdx
    rcx = v7949;

    // 0x180c21d00: or rcx, rax
    rcx = v8042;

    // 0x180c21d0a: or r11, rsi
    r11 = t181;

    // 0x180c21d0d: setne al
    rax = t182;

    // 0x180c21d10: or al, bl
    rax = t183;

    // 0x180c21d12: and al, r10b
    rax = t184;

    // 0x180c21d15: movzx edx, al
    rdx = t185;

    // 0x180c21d18: or rdx, rcx
    rdx = v8100;

    // 0x180c21d2c: imul rax, rdx
    rax = t186;

    // 0x180c21d3a: add rcx, rax
    rcx = t187;

    // 0x180c21d3d: imul rcx, qword ptr [r8 + 0xb8]
    rcx = t188;

    // 0x180c21d56: imul rax, qword ptr [rbp - 0x60]
    rax = v8151;

    // 0x180c21d66: mov rax, qword ptr [r8]
    rax = v6020;

    // 0x180c21d70: mov rax, qword ptr [r8 + 0x78]
    rax = v6054;

    // 0x180c21d7b: mov rax, qword ptr [r8 + 0x80]
    rax = v6304;

    // 0x180c21d89: mov rax, qword ptr [r8 + 0xa0]
    rax = v2055;

    // 0x180c21d94: mov rax, qword ptr [r8 + 0xc8]
    rax = v6386;

    // 0x180c21da2: mov rax, qword ptr [r8 + 0xf0]
    rax = v2247;

    // 0x180c21dbe: mov rax, qword ptr [r8 + 0x138]
    rax = v2053;

    // 0x180c21dc9: mov rax, qword ptr [r8 + 0x170]
    rax = v6614;

    // 0x180c21dd4: mov rax, qword ptr [r8 + 0x198]
    rax = v6751;

    // 0x180c21def: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7082;

    // 0x180c21dfd: sub r12, rdx
    r12 = t189;

    // 0x180c21e00: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6965;

    // 0x180c21e12: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6916;

    // 0x180c21e2a: mov r15, qword ptr [rbp - 0x118]
    r15 = v6978;

    // 0x180c21e31: mov rsi, r15
    rsi = v8360;

    // 0x180c21e4b: imul r11, qword ptr [rbp - 0x18]
    r11 = v8382;

    // 0x180c21e61: mov r8, rax
    r8 = v8390;

    // 0x180c21e80: mov rsi, rax
    rsi = v8390;

    // 0x180c21ea5: add r8, rcx
    r8 = v8524;

    // 0x180c21eba: mov r10, rax
    r10 = v8390;

    // 0x180c21efb: add r10, rax
    r10 = v8662;

    // 0x180c21efe: sub r10, r8
    r10 = v8670;

    // 0x180c21f16: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7033;

    // 0x180c21f2a: imul rax, qword ptr [rbp - 0xc0]
    rax = v8711;

    // 0x180c21f49: mov rdx, r14
    rdx = v7989;

    // 0x180c21f4c: xor r14, rax
    r14 = t190;

    // 0x180c21f4f: imul r14, rax
    r14 = t191;

    // 0x180c21f53: mov rsi, r14
    rsi = v8761;

    // 0x180c21f56: shr rsi, 0x3c
    rsi = t192;

    // 0x180c21f60: mov r9, r14
    r9 = v8761;

    // 0x180c21f65: shr r9, cl
    r9 = t193;

    // 0x180c21f68: mov ecx, esi
    rcx = t194;

    // 0x180c21f6a: shr r9, cl
    r9 = t195;

    // 0x180c21f6d: xor r9, r14
    r9 = t196;

    // 0x180c21f70: imul r9, rax
    r9 = t197;

    // 0x180c21f7e: mov r15, rdx
    r15 = v8752;

    // 0x180c21f81: xor r15, r14
    r15 = t198;

    // 0x180c21f84: imul r15, r14
    r15 = t199;

    // 0x180c21f88: mov rsi, r15
    rsi = v8832;

    // 0x180c21f8b: shr rsi, 0x3c
    rsi = t200;

    // 0x180c21f8f: mov rax, r15
    rax = v8832;

    // 0x180c21f94: shr rax, cl
    rax = t201;

    // 0x180c21f97: mov ecx, esi
    rcx = t202;

    // 0x180c21f99: shr rax, cl
    rax = t203;

    // 0x180c21f9c: xor rax, r15
    rax = t204;

    // 0x180c21f9f: imul rax, r14
    rax = t205;

    // 0x180c21fa3: xor r9, rax
    r9 = t206;

    // 0x180c21fb0: add r12, r9
    r12 = t207;

    // 0x180c21fbd: mov r14, rdx
    r14 = v8752;

    // 0x180c21fc0: xor r14, r9
    r14 = t208;

    // 0x180c21fc3: imul r14, r9
    r14 = t209;

    // 0x180c21fc7: mov rsi, r14
    rsi = v8905;

    // 0x180c21fca: shr rsi, 0x3c
    rsi = t210;

    // 0x180c21fce: mov r15, r14
    r15 = v8905;

    // 0x180c21fd3: shr r15, cl
    r15 = t211;

    // 0x180c21fd6: mov ecx, esi
    rcx = t212;

    // 0x180c21fd8: shr r15, cl
    r15 = t213;

    // 0x180c21fdb: xor r15, r14
    r15 = t214;

    // 0x180c21fde: imul r15, r9
    r15 = t215;

    // 0x180c21fe2: xor r15, rax
    r15 = t216;

    // 0x180c21fef: xor r9, r15
    r9 = t217;

    // 0x180c21ffc: mov r15, rdx
    r15 = v8752;

    // 0x180c22006: xor r15, r14
    r15 = t218;

    // 0x180c22009: imul r15, r14
    r15 = t219;

    // 0x180c2200d: mov rsi, r15
    rsi = v8988;

    // 0x180c22010: shr rsi, 0x3c
    rsi = t220;

    // 0x180c22014: mov r13, r15
    r13 = v8988;

    // 0x180c22019: shr r13, cl
    r13 = t221;

    // 0x180c2201c: mov ecx, esi
    rcx = t222;

    // 0x180c2201e: shr r13, cl
    r13 = t223;

    // 0x180c22021: xor r13, r15
    r13 = t224;

    // 0x180c22024: imul r13, r14
    r13 = t225;

    // 0x180c22028: xor r13, rax
    r13 = t226;

    // 0x180c22035: xor rcx, r13
    rcx = t227;

    // 0x180c2203b: or rcx, r9
    rcx = t228;

    // 0x180c2203e: sete r14b
    r14 = t229;

    // 0x180c2204c: mov r15, rdx
    r15 = v8752;

    // 0x180c2204f: xor r15, r9
    r15 = t230;

    // 0x180c22052: imul r15, r9
    r15 = t231;

    // 0x180c22056: mov rsi, r15
    rsi = v9076;

    // 0x180c22059: shr rsi, 0x3c
    rsi = t232;

    // 0x180c2205d: mov r13, r15
    r13 = v9076;

    // 0x180c22062: shr r13, cl
    r13 = t233;

    // 0x180c22065: mov ecx, esi
    rcx = t234;

    // 0x180c22067: shr r13, cl
    r13 = t235;

    // 0x180c2206a: xor r13, r15
    r13 = t236;

    // 0x180c2206d: imul r13, r9
    r13 = t237;

    // 0x180c22071: xor r13, rax
    r13 = t238;

    // 0x180c22084: sete r9b
    r9 = t239;

    // 0x180c22088: and r9d, r14d
    r9 = t240;

    // 0x180c220a7: mov rsi, rax
    rsi = v9164;

    // 0x180c220aa: xor rsi, rdi
    rsi = v9168;

    // 0x180c220b1: mov r15, rsi
    r15 = v9179;

    // 0x180c220b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6916;

    // 0x180c220c4: mov r14, rsi
    r14 = v9179;

    // 0x180c220cf: shr r14, cl
    r14 = v9215;

    // 0x180c220d2: imul r9, r12
    r9 = t241;

    // 0x180c220e0: mov r12, rax
    r12 = v9164;

    // 0x180c220e3: xor r12, rdx
    r12 = v9235;

    // 0x180c220ea: mov r13, r12
    r13 = v9246;

    // 0x180c220f1: mov r15, r12
    r15 = v9246;

    // 0x180c2211a: mov rdi, rax
    rdi = v9164;

    // 0x180c2211d: xor rdi, rdx
    rdi = v9308;

    // 0x180c22124: mov rsi, rdi
    rsi = v9319;

    // 0x180c2212b: mov r12, rdi
    r12 = v9319;

    // 0x180c22166: sub r12, r9
    r12 = t242;

    // 0x180c22169: imul r12, qword ptr [rbp - 0x60]
    r12 = v9390;

    // 0x180c2217e: mov r14, rax
    r14 = v9164;

    // 0x180c22181: xor r14, rdi
    r14 = v9411;

    // 0x180c22188: mov rsi, r14
    rsi = v9422;

    // 0x180c2218f: mov r13, r14
    r13 = v9422;

    // 0x180c221a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7161;

    // 0x180c221bd: lea rcx, [r11 + r8]
    rcx = v8396;

    // 0x180c221da: xor rax, rdx
    rax = v9514;

    // 0x180c221e1: mov rsi, rax
    rsi = v9523;

    // 0x180c221e8: mov rdi, rax
    rdi = v9523;

    // 0x180c221ff: add r12, r9
    r12 = t243;

    // 0x180c22202: sub rdi, r12
    rdi = t244;

    // 0x180c2220f: add r8, rdi
    r8 = t245;

    // 0x180c2221a: add r8, r12
    r8 = v9574;

    // 0x180c2221d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6916;

    // 0x180c22223: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6965;

    // 0x180c22233: sub r9, r8
    r9 = t246;

    // 0x180c2223d: mov r12, rax
    r12 = v9646;

    // 0x180c22245: sete al
    rax = t247;

    // 0x180c22254: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7246;

    // 0x180c2225b: xor rdi, rdx
    rdi = t248;

    // 0x180c2225e: imul rdi, rdx
    rdi = t249;

    // 0x180c22262: mov rsi, rdi
    rsi = v9682;

    // 0x180c22265: shr rsi, 0x3c
    rsi = t250;

    // 0x180c22269: mov r10, rdi
    r10 = v9682;

    // 0x180c2226f: shr r10, cl
    r10 = t251;

    // 0x180c22272: mov ecx, esi
    rcx = t252;

    // 0x180c22274: shr r10, cl
    r10 = t253;

    // 0x180c2227a: mov r15, qword ptr [rbp - 0x58]
    r15 = v7538;

    // 0x180c22281: xor r10, rdi
    r10 = t254;

    // 0x180c22284: imul r10, rdx
    r10 = t255;

    // 0x180c22288: xor r10, qword ptr [rbp - 0xa0]
    r10 = t256;

    // 0x180c2228f: sub r10, r8
    r10 = t257;

    // 0x180c22292: sub r10, r9
    r10 = v9745;

    // 0x180c2229f: add rsi, r10
    rsi = t258;

    // 0x180c222ac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7695;

    // 0x180c222b3: xor rcx, rdx
    rcx = t259;

    // 0x180c222b6: imul rcx, rdx
    rcx = t260;

    // 0x180c222ba: mov rax, rcx
    rax = v9782;

    // 0x180c222bd: shr rax, 0x3c
    rax = t261;

    // 0x180c222c1: mov r10, rcx
    r10 = v9782;

    // 0x180c222c4: mov rdi, rcx
    rdi = v9782;

    // 0x180c222c7: mov cl, byte ptr [rbp - 0x70]
    rcx = t262;

    // 0x180c222ca: shr r10, cl
    r10 = t263;

    // 0x180c222cd: mov ecx, eax
    rcx = t264;

    // 0x180c222cf: shr r10, cl
    r10 = t265;

    // 0x180c222d2: xor r10, rdi
    r10 = t266;

    // 0x180c222d5: imul r10, rdx
    r10 = t267;

    // 0x180c222d9: xor r10, qword ptr [rbp - 0x128]
    r10 = t268;

    // 0x180c222ec: add rax, r8
    rax = v9615;

    // 0x180c222ef: mov rcx, r10
    rcx = v9829;

    // 0x180c222f2: sub rcx, r8
    rcx = t269;

    // 0x180c222f5: sub rcx, r9
    rcx = v9863;

    // 0x180c222f8: sub rcx, rsi
    rcx = v9871;

    // 0x180c22305: sub rdx, rax
    rdx = t270;

    // 0x180c22310: sub rcx, rdx
    rcx = v9879;

    // 0x180c2231d: add rsi, rcx
    rsi = t271;

    // 0x180c22320: add rax, qword ptr [rbp - 0x108]
    rax = t272;

    // 0x180c22327: add rax, rdx
    rax = v9919;

    // 0x180c22334: add rcx, rax
    rcx = t273;

    // 0x180c2233f: add rcx, rsi
    rcx = v9937;

    // 0x180c2234f: mov rax, r15
    rax = v9720;

    // 0x180c22352: mov r8, r15
    r8 = v9720;

    // 0x180c22355: or rax, r11
    rax = v9970;

    // 0x180c22358: imul rax, qword ptr [rbp - 0x80]
    rax = v8010;

    // 0x180c22367: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t274;

    // 0x180c22373: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7993;

    // 0x180c22377: add rcx, qword ptr [rbp - 0xd0]
    rcx = t275;

    // 0x180c2237e: sub rcx, rax
    rcx = t276;

    // 0x180c22381: add rax, rdx
    rax = t277;

    // 0x180c22384: mov r10, qword ptr [rbp - 0xe0]
    r10 = v8057;

    // 0x180c2238f: add rcx, rax
    rcx = v10027;

    // 0x180c22396: mov al, byte ptr [rbp - 0x68]
    rax = t278;

    // 0x180c22399: or al, byte ptr [rbp - 0x88]
    rax = t279;

    // 0x180c2239f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8189;

    // 0x180c223a6: sub rdx, r13
    rdx = v10069;

    // 0x180c223af: or rcx, r14
    rcx = v9507;

    // 0x180c223b2: mov rax, rcx
    rax = v10088;

    // 0x180c223b5: mov r9, rcx
    r9 = v10088;

    // 0x180c223c3: mov r15, qword ptr [rbp - 0x78]
    r15 = v8215;

    // 0x180c223c7: mov rsi, r15
    rsi = v10114;

    // 0x180c223ca: sub rsi, r13
    rsi = v10116;

    // 0x180c223cd: sub rsi, rax
    rsi = v10118;

    // 0x180c223d0: sub rdx, rax
    rdx = v10071;

    // 0x180c223d3: add rax, r13
    rax = v9501;

    // 0x180c223d6: mov rcx, rsi
    rcx = v10126;

    // 0x180c223d9: mov r14, r12
    r14 = v9652;

    // 0x180c223e0: add rax, rcx
    rax = v10154;

    // 0x180c223e3: sub rdx, rcx
    rdx = v10134;

    // 0x180c223e6: sub rsi, rcx
    rsi = v10126;

    // 0x180c223e9: mov rcx, rdx
    rcx = v10166;

    // 0x180c223f0: add rax, rcx
    rax = v10184;

    // 0x180c223f3: sub rsi, rcx
    rsi = v10174;

    // 0x180c223fa: add rsi, rax
    rsi = v10188;

    // 0x180c22404: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8267;

    // 0x180c22408: mov r12, qword ptr [rbp - 0x90]
    r12 = v8202;

    // 0x180c2240f: sub r12, rdx
    r12 = t280;

    // 0x180c22412: mov rax, r9
    rax = v10097;

    // 0x180c22423: mov rdi, rbx
    rdi = v9623;

    // 0x180c22429: add rdx, rax
    rdx = v10227;

    // 0x180c2242c: sub rcx, rdx
    rcx = t281;

    // 0x180c22439: add rbx, rcx
    rbx = t282;

    // 0x180c22444: add rax, rbx
    rax = v10282;

    // 0x180c22447: sub r12, rax
    r12 = v10231;

    // 0x180c2244a: mov r9, qword ptr [rbp - 0x98]
    r9 = v8241;

    // 0x180c22451: mov eax, r9d
    rax = t283;

    // 0x180c22454: sub rax, rdx
    rax = t284;

    // 0x180c22457: sub rax, rbx
    rax = v10318;

    // 0x180c2245a: add rbx, rdx
    rbx = v10256;

    // 0x180c2245d: mov rcx, r8
    rcx = v9979;

    // 0x180c22464: sub rax, r12
    rax = v10326;

    // 0x180c22467: add rbx, r12
    rbx = v10334;

    // 0x180c2246e: add rbx, rax
    rbx = v10356;

    // 0x180c22478: mov rax, r15
    rax = v10114;

    // 0x180c2247b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8293;

    // 0x180c22482: sub rax, r8
    rax = t285;

    // 0x180c22485: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7497;

    // 0x180c22489: mov r15, rdx
    r15 = v10399;

    // 0x180c2248c: or r15, r14
    r15 = v10401;

    // 0x180c2248f: or r15, r10
    r15 = v10403;

    // 0x180c22492: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9507;

    // 0x180c22496: or r15, rbx
    r15 = v10410;

    // 0x180c22499: or r15, rcx
    r15 = v10419;

    // 0x180c2249c: mov r14, rcx
    r14 = v10342;

    // 0x180c224a3: imul r15, rax
    r15 = v10391;

    // 0x180c224a7: add r15, r8
    r15 = t286;

    // 0x180c224bb: imul rax, r9
    rax = t287;

    // 0x180c224c5: lea ecx, [rax + rdi]
    rcx = t288;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    rcx = t289;

    // 0x180c224ce: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8228;

    // 0x180c224d5: sub r8, rcx
    r8 = t290;

    // 0x180c224d8: or r11, r10
    r11 = v9970;

    // 0x180c224db: or r11, r14
    r11 = v10504;

    // 0x180c224de: imul r11, r8
    r11 = v10496;

    // 0x180c224e2: add r11, rcx
    r11 = t291;

    // 0x180c224f3: imul rdi, r9
    rdi = t292;

    // 0x180c224f7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8102;

    // 0x180c224fe: imul rdi, rcx
    rdi = t293;

    // 0x180c22502: add rdi, rax
    rdi = t294;

    // 0x180c22516: imul rax, rcx
    rax = t295;

    // 0x180c22524: add rsi, rax
    rsi = t296;

    // 0x180c22531: imul rax, qword ptr [rbp - 0xc8]
    rax = t297;

    // 0x180c22539: imul rax, rcx
    rax = t298;

    // 0x180c2253d: mov rdi, rax
    rdi = v10594;

    // 0x180c22540: mov rax, rbx
    rax = v10417;

    // 0x180c22543: or rax, rdx
    rax = v10399;

    // 0x180c22546: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8280;

    // 0x180c2256a: add rdx, rcx
    rdx = v10609;

    // 0x180c22571: mov r15, r14
    r15 = v10623;

    // 0x180c22574: sub r15, rcx
    r15 = v10646;

    // 0x180c2257e: add rdi, qword ptr [rbp - 0xd8]
    rdi = t299;

    // 0x180c22589: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t300;

    // 0x180c225d4: mov rax, r13
    rax = v9501;

    // 0x180c225e4: mov r9, r13
    r9 = v9501;

    // 0x180c2261a: mov rdi, r13
    rdi = v9501;

    // 0x180c22621: mov r11, r13
    r11 = v9501;

    // 0x180c22696: mov rax, rcx
    rax = v11060;

    // 0x180c2269c: mov rdi, rax
    rdi = v11071;

    // 0x180c226b3: mov rax, rsi
    rax = v11053;

    // 0x180c226cb: mov rdi, rax
    rdi = v11099;

    // 0x180c2271e: add r8, r15
    r8 = v11269;

    // 0x180c22729: mov rax, qword ptr [rbp - 0x10]
    rax = v10627;

    // 0x180c2272d: add rax, r8
    rax = v11299;

    // 0x180c22730: sub r14, r8
    r14 = v10623;

    // 0x180c22733: mov rcx, r14
    rcx = v11313;

    // 0x180c2273f: add rax, rcx
    rax = v11323;

    // 0x180c22750: mov rax, qword ptr [rbp - 0x30]
    rax = v8267;

    // 0x180c22754: and rax, rsi
    rax = t301;

    // 0x180c2278a: mov r11, r13
    r11 = v9501;

    // 0x180c227c1: mov r10, r13
    r10 = v9501;

    // 0x180c227fc: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8731;

    // 0x180c22803: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7246;

    // 0x180c22829: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8267;

    // 0x180c2282d: mov rax, rcx
    rax = v11697;

    // 0x180c22830: shr rax, 0x21
    rax = t302;

    // 0x180c22834: imul eax, edi
    rax = t303;

    // 0x180c2284a: imul rsi, qword ptr [rbp - 0x78]
    rsi = t304;

    // 0x180c22853: imul ecx, edi
    rcx = t305;

    // 0x180c22856: add ecx, eax
    rcx = t306;

    // 0x180c22858: shl rcx, 0x21
    rcx = t307;

    // 0x180c2285c: add rcx, rsi
    rcx = t308;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    rdx = t309;

    // 0x180c22865: and edx, ebx
    rdx = t310;

    // 0x180c22867: mov rax, rcx
    rax = v11768;

    // 0x180c2286a: mov r9, rcx
    r9 = v11768;

    // 0x180c2286d: shr rax, 0x18
    rax = t311;

    // 0x180c22879: setb cl
    rcx = t312;

    // 0x180c2287c: add eax, ecx
    rax = t313;

    // 0x180c22883: lea edi, [rax + rsi]
    rdi = t314;

    // 0x180c22886: and ebx, edi
    rbx = t315;

    // 0x180c22888: shl rdi, 0x18
    rdi = t316;

    // 0x180c2288c: or rdx, rdi
    rdx = t317;

    // 0x180c2288f: shr r9, 0x30
    r9 = t318;

    // 0x180c2289a: sete dil
    rdi = t319;

    // 0x180c2289e: and edi, ecx
    rdi = t320;

    // 0x180c228a4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v6980;

    // 0x180c228ab: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9949;

    // 0x180c228b3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10041;

    // 0x180c228bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10208;

    // 0x180c228c8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10368;

    // 0x180c228d7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10450;

    // 0x180c228e6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8136;

    // 0x180c228f5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10522;

    // 0x180c22901: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10553;

    // 0x180c22910: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10686;

    // 0x180c2291f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10667;

    // 0x180c2292b: setb al
    rax = t321;

    // 0x180c2292e: or eax, edi
    rax = t322;

    // 0x180c22930: add eax, r9d
    rax = t323;

    // 0x180c22933: add eax, 0x1517
    rax = t324;

    // 0x180c22938: and rdx, r11
    rdx = t325;

    // 0x180c2293b: add rdx, qword ptr [rbp - 0x98]
    rdx = v12057;

    // 0x180c22942: shl rax, 0x30
    rax = t326;

    // 0x180c22946: add rdx, rax
    rdx = t327;

    // 0x180c22949: sub rdx, r8
    rdx = v12079;

    // 0x180c2294c: mov rax, qword ptr [rbp - 0x80]
    rax = v11323;

    // 0x180c22950: sub rdx, rax
    rdx = v12087;

    // 0x180c22953: sub r14, rax
    r14 = v11313;

    // 0x180c22956: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8042;

    // 0x180c22961: mov rax, qword ptr [rbp - 0x10]
    rax = v11338;

    // 0x180c22965: add rax, rdx
    rax = v12115;

    // 0x180c22968: sub r14, rdx
    r14 = v12105;

    // 0x180c2296b: mov r8, qword ptr [rbp - 0x100]
    r8 = v7949;

    // 0x180c22976: add r14, rax
    r14 = v12121;

    // 0x180c22992: imul r11, qword ptr [rbp - 0x60]
    r11 = v12164;

    // 0x180c229a9: sub r11, rax
    r11 = v12172;

    // 0x180c229b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v10152;

    // 0x180c229c1: sub r11, rcx
    r11 = v12190;

    // 0x180c229d1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10342;

    // 0x180c229d9: or rsi, r9
    rsi = v12208;

    // 0x180c229dc: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8752;

    // 0x180c229e3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8254;

    // 0x180c229ea: sub r9, r10
    r9 = t328;

    // 0x180c229ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10088;

    // 0x180c229f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v9994;

    // 0x180c229fc: sub r14, r10
    r14 = t329;

    // 0x180c229ff: sub r14, r15
    r14 = v12265;

    // 0x180c22a06: lea rsi, [r15 + r10]
    rsi = v12247;

    // 0x180c22a0a: sub r9, r15
    r9 = v12249;

    // 0x180c22a0d: add rsi, r14
    rsi = v12285;

    // 0x180c22a10: sub r9, r14
    r9 = v12287;

    // 0x180c22a1b: add r9, rsi
    r9 = v12295;

    // 0x180c22a30: add rsi, qword ptr [rbp - 0x108]
    rsi = t330;

    // 0x180c22a37: add rsi, qword ptr [rbp - 0x48]
    rsi = t331;

    // 0x180c22a43: sub r11, rdx
    r11 = v12214;

    // 0x180c22a57: sub r11, rsi
    r11 = v12363;

    // 0x180c22a6b: add rax, qword ptr [rbp - 0x140]
    rax = v8157;

    // 0x180c22a72: add rax, rcx
    rax = v12407;

    // 0x180c22a75: add rax, rdx
    rax = v12415;

    // 0x180c22a78: add rax, rsi
    rax = v12423;

    // 0x180c22a7b: add rax, rdi
    rax = v12431;

    // 0x180c22a8b: add rcx, rbx
    rcx = t332;

    // 0x180c22a95: pop rbp
    rbp = v6889;

    // 0x1803abaf8: mov rsp, r12
    rsp = v11897;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11912;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11925;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11938;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11951;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11964;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11977;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11990;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12003;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12016;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12143;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12315;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v12505;

    // 0x18019f210: mov r8, rcx
    r8 = v12505;

    // 0x18019f217: mov r14, r8
    r14 = v12643;

    // 0x18019f21e: mov rcx, r8
    rcx = v12643;

    // 0x18019f228: mov rsi, rdx
    rsi = v12507;

    // 0x18019f22b: xor r14, r8
    r14 = v12665;

    // 0x18019f232: xor r14, rdi
    r14 = v12681;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f2a1: xor r8, rdi
    r8 = v12752;

    // 0x18019f2a4: xor r8, rax
    r8 = v12754;

    // 0x18019f2b1: imul rax, r14
    rax = 0x0;

    // 0x18019f2bc: sub r9, rax
    r9 = v12774;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee7f = t340;
    *(uint8_t*)0x7fff001fee7e = t341;
    *(uint8_t*)0x7fff001fee7d = t342;
    *(uint8_t*)0x7fff001fee7c = t343;
    *(uint8_t*)0x7fff001fee7b = t344;
    *(uint8_t*)0x7fff001fee7a = t345;
    *(uint8_t*)0x7fff001fee79 = t346;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001feebf = t354;
    *(uint8_t*)0x7fff001feebe = t355;
    *(uint8_t*)0x7fff001feebd = t356;
    *(uint8_t*)0x7fff001feebc = t357;
    *(uint8_t*)0x7fff001feebb = t358;
    *(uint8_t*)0x7fff001feeba = t359;
    *(uint8_t*)0x7fff001feeb9 = t360;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t361;
    *(uint8_t*)0x7fff001feec6 = t362;
    *(uint8_t*)0x7fff001feec5 = t363;
    *(uint8_t*)0x7fff001feec4 = t364;
    *(uint8_t*)0x7fff001feec3 = t365;
    *(uint8_t*)0x7fff001feec2 = t366;
    *(uint8_t*)0x7fff001feec1 = t367;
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
    *(uint8_t*)0x7fff001feee7 = t368;
    *(uint8_t*)0x7fff001feee6 = t369;
    *(uint8_t*)0x7fff001feee5 = t370;
    *(uint8_t*)0x7fff001feee4 = t371;
    *(uint8_t*)0x7fff001feee3 = t372;
    *(uint8_t*)0x7fff001feee2 = t373;
    *(uint8_t*)0x7fff001feee1 = t374;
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
    *(uint8_t*)0x7fff001feeff = t375;
    *(uint8_t*)0x7fff001feefe = t376;
    *(uint8_t*)0x7fff001feefd = t377;
    *(uint8_t*)0x7fff001feefc = t378;
    *(uint8_t*)0x7fff001feefb = t379;
    *(uint8_t*)0x7fff001feefa = t380;
    *(uint8_t*)0x7fff001feef9 = t381;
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
    *(uint8_t*)0x7fff001fef0f = t382;
    *(uint8_t*)0x7fff001fef0e = t383;
    *(uint8_t*)0x7fff001fef0d = t384;
    *(uint8_t*)0x7fff001fef0c = t385;
    *(uint8_t*)0x7fff001fef0b = t386;
    *(uint8_t*)0x7fff001fef0a = t387;
    *(uint8_t*)0x7fff001fef09 = t388;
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
    *(uint8_t*)0x7fff001fef37 = t389;
    *(uint8_t*)0x7fff001fef36 = t390;
    *(uint8_t*)0x7fff001fef35 = t391;
    *(uint8_t*)0x7fff001fef34 = t392;
    *(uint8_t*)0x7fff001fef33 = t393;
    *(uint8_t*)0x7fff001fef32 = t394;
    *(uint8_t*)0x7fff001fef31 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef7f = t403;
    *(uint8_t*)0x7fff001fef7e = t404;
    *(uint8_t*)0x7fff001fef7d = t405;
    *(uint8_t*)0x7fff001fef7c = t406;
    *(uint8_t*)0x7fff001fef7b = t407;
    *(uint8_t*)0x7fff001fef7a = t408;
    *(uint8_t*)0x7fff001fef79 = t409;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t410;
    *(uint8_t*)0x7fff001fefbe = t411;
    *(uint8_t*)0x7fff001fefbd = t412;
    *(uint8_t*)0x7fff001fefbc = t413;
    *(uint8_t*)0x7fff001fefbb = t414;
    *(uint8_t*)0x7fff001fefba = t415;
    *(uint8_t*)0x7fff001fefb9 = t416;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039b98f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18011056b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18011057c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816d8021: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816d803e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2d62b48961d9ffdd;

    // 0x1816d8051: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2d62b48961d9ffde;

    // 0x1816d805a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2825;

    // 0x1816d8080: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2840;

    // 0x1816d80ba: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8d46ec5381b9c20f;

    // 0x1816d80cd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8d46ec5381b9c210;

    // 0x1816d80d7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2948;

    // 0x1816d80f2: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2946;

    // 0x1816d80fc: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x1816d8114: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3024;

    // 0x1816d8125: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v3039;

    // 0x1816d812e: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3052;

    // 0x1816d813a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t424;
    *(uint8_t*)0x7fff001fedce = t425;
    *(uint8_t*)0x7fff001fedcd = t426;
    *(uint8_t*)0x7fff001fedcc = t427;
    *(uint8_t*)0x7fff001fedcb = t428;
    *(uint8_t*)0x7fff001fedca = t429;
    *(uint8_t*)0x7fff001fedc9 = t430;
    *(uint64_t*)0x7fff001fedc8 = v3065;

    // 0x1816d8146: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t431;
    *(uint8_t*)0x7fff001fed36 = t432;
    *(uint8_t*)0x7fff001fed35 = t433;
    *(uint8_t*)0x7fff001fed34 = t434;
    *(uint8_t*)0x7fff001fed33 = t435;
    *(uint8_t*)0x7fff001fed32 = t436;
    *(uint8_t*)0x7fff001fed31 = t437;
    *(uint64_t*)0x7fff001fed30 = v3078;

    // 0x1816d8155: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t438;
    *(uint8_t*)0x7fff001fedde = t439;
    *(uint8_t*)0x7fff001feddd = t440;
    *(uint8_t*)0x7fff001feddc = t441;
    *(uint8_t*)0x7fff001feddb = t442;
    *(uint8_t*)0x7fff001fedda = t443;
    *(uint8_t*)0x7fff001fedd9 = t444;
    *(uint64_t*)0x7fff001fedd8 = v3091;

    // 0x1816d8161: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t445;
    *(uint8_t*)0x7fff001fed2e = t446;
    *(uint8_t*)0x7fff001fed2d = t447;
    *(uint8_t*)0x7fff001fed2c = t448;
    *(uint8_t*)0x7fff001fed2b = t449;
    *(uint8_t*)0x7fff001fed2a = t450;
    *(uint8_t*)0x7fff001fed29 = t451;
    *(uint64_t*)0x7fff001fed28 = v3104;

    // 0x1816d8170: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3117;

    // 0x1816d817c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3130;

    // 0x1816d8188: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v3143;

    // 0x1816d81c6: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1816d8211: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3156;

    // 0x1816d8246: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3366;

    // 0x1816d8257: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3281;

    // 0x1816d826b: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3417;

    // 0x1816d8275: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t459;
    *(uint8_t*)0x7fff001fee06 = t460;
    *(uint8_t*)0x7fff001fee05 = t461;
    *(uint8_t*)0x7fff001fee04 = t462;
    *(uint8_t*)0x7fff001fee03 = t463;
    *(uint8_t*)0x7fff001fee02 = t464;
    *(uint8_t*)0x7fff001fee01 = t465;
    *(uint64_t*)0x7fff001fee00 = v3037;

    // 0x1816d82d8: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3564;

    // 0x1816d82f1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3586;

    // 0x1816d835b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3707;

    // 0x1816d835f: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3624;

    // 0x1816d837e: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d838f: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3780;

    // 0x1816d83c9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t466;
    *(uint8_t*)0x7fff001fed86 = t467;
    *(uint8_t*)0x7fff001fed85 = t468;
    *(uint8_t*)0x7fff001fed84 = t469;
    *(uint8_t*)0x7fff001fed83 = t470;
    *(uint8_t*)0x7fff001fed82 = t471;
    *(uint8_t*)0x7fff001fed81 = t472;
    *(uint64_t*)0x7fff001fed80 = v3845;

    // 0x1816d84dd: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t473;
    *(uint8_t*)0x7fff001fed9e = t474;
    *(uint8_t*)0x7fff001fed9d = t475;
    *(uint8_t*)0x7fff001fed9c = t476;
    *(uint8_t*)0x7fff001fed9b = t477;
    *(uint8_t*)0x7fff001fed9a = t478;
    *(uint8_t*)0x7fff001fed99 = t479;
    *(uint64_t*)0x7fff001fed98 = v4169;

    // 0x1816d84ea: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4186;

    // 0x1816d8546: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa2d2ed69ce8c1509;

    // 0x1816d8589: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v4376;

    // 0x1816d8623: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4555;

    // 0x1816d8674: mov qword ptr [rcx + r15], rsi
    *(uint64_t*)0x7fff001fed18 = v4642;

    // 0x1816d8694: cmp r12, rax
    *(bytes<0>*)<sym> = 0xec5ab70a2319045e;

    // 0x1816d86c9: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4747;

    // 0x1816d86d7: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v4776;

    // 0x1816d8756: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4921;

    // 0x1816d879b: mov ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1816d87cd: mov ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1816d87e0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5090;

    // 0x1816d87f7: cmp r8, rax
    *(bytes<0>*)<sym> = t482;

    // 0x1816d8824: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1816d8829: and edi, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x1816d8843: cmp r14, rax
    *(bytes<0>*)<sym> = t485;

    // 0x1816d886d: mov ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1816d8886: cmp r15, rax
    *(bytes<0>*)<sym> = t487;

    // 0x1816d88b0: and r15d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x1816d88b3: and r15d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x1816d88dd: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1816d88ec: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t491;
    *(uint8_t*)0x7fff001fee06 = t492;
    *(uint8_t*)0x7fff001fee05 = t493;
    *(uint8_t*)0x7fff001fee04 = t494;
    *(uint8_t*)0x7fff001fee03 = t495;
    *(uint8_t*)0x7fff001fee02 = t496;
    *(uint8_t*)0x7fff001fee01 = t497;
    *(uint64_t*)0x7fff001fee00 = v5391;

    // 0x1816d8930: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t498;
    *(uint8_t*)0x7fff001fee16 = t499;
    *(uint8_t*)0x7fff001fee15 = t500;
    *(uint8_t*)0x7fff001fee14 = t501;
    *(uint8_t*)0x7fff001fee13 = t502;
    *(uint8_t*)0x7fff001fee12 = t503;
    *(uint8_t*)0x7fff001fee11 = t504;
    *(uint64_t*)0x7fff001fee10 = v5499;

    // 0x1816d8942: sub qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v3039;

    // 0x1816d899b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t505;
    *(uint8_t*)0x7fff001fedce = t506;
    *(uint8_t*)0x7fff001fedcd = t507;
    *(uint8_t*)0x7fff001fedcc = t508;
    *(uint8_t*)0x7fff001fedcb = t509;
    *(uint8_t*)0x7fff001fedca = t510;
    *(uint8_t*)0x7fff001fedc9 = t511;
    *(uint64_t*)0x7fff001fedc8 = v5662;

    // 0x1816d89d7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5734;

    // 0x1816d8a30: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t512;
    *(uint8_t*)0x7fff001fedd6 = t513;
    *(uint8_t*)0x7fff001fedd5 = t514;
    *(uint8_t*)0x7fff001fedd4 = t515;
    *(uint8_t*)0x7fff001fedd3 = t516;
    *(uint8_t*)0x7fff001fedd2 = t517;
    *(uint8_t*)0x7fff001fedd1 = t518;
    *(uint64_t*)0x7fff001fedd0 = v5841;

    // 0x1816d8a3f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t519;
    *(uint8_t*)0x7fff001fedee = t520;
    *(uint8_t*)0x7fff001feded = t521;
    *(uint8_t*)0x7fff001fedec = t522;
    *(uint8_t*)0x7fff001fedeb = t523;
    *(uint8_t*)0x7fff001fedea = t524;
    *(uint8_t*)0x7fff001fede9 = t525;
    *(uint64_t*)0x7fff001fede8 = v5865;

    // 0x1816d8a5f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d8a99: cmp qword ptr [rbp - 0x58], rdi
    *(bytes<0>*)<sym> = v5734;

    // 0x1816d8aa0: cmp rsi, rdi
    *(bytes<0>*)<sym> = v5776;

    // 0x1816d8aae: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t526;
    *(uint8_t*)0x7fff001fee46 = t527;
    *(uint8_t*)0x7fff001fee45 = t528;
    *(uint8_t*)0x7fff001fee44 = t529;
    *(uint8_t*)0x7fff001fee43 = t530;
    *(uint8_t*)0x7fff001fee42 = t531;
    *(uint8_t*)0x7fff001fee41 = t532;
    *(uint64_t*)0x7fff001fee40 = v6020;

    // 0x1816d8ab6: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t533;
    *(uint8_t*)0x7fff001fee7e = t534;
    *(uint8_t*)0x7fff001fee7d = t535;
    *(uint8_t*)0x7fff001fee7c = t536;
    *(uint8_t*)0x7fff001fee7b = t537;
    *(uint8_t*)0x7fff001fee7a = t538;
    *(uint8_t*)0x7fff001fee79 = t539;
    *(uint64_t*)0x7fff001fee78 = v6033;

    // 0x1816d8ac0: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t540;
    *(uint8_t*)0x7fff001feebe = t541;
    *(uint8_t*)0x7fff001feebd = t542;
    *(uint8_t*)0x7fff001feebc = t543;
    *(uint8_t*)0x7fff001feebb = t544;
    *(uint8_t*)0x7fff001feeba = t545;
    *(uint8_t*)0x7fff001feeb9 = t546;
    *(uint64_t*)0x7fff001feeb8 = v6054;

    // 0x1816d8aee: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xfffffff9d07842bf;

    // 0x1816d8b0b: cmp r12, r11
    *(bytes<0>*)<sym> = 0x320008172;

    // 0x1816d8b86: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t547;
    *(uint8_t*)0x7fff001feec6 = t548;
    *(uint8_t*)0x7fff001feec5 = t549;
    *(uint8_t*)0x7fff001feec4 = t550;
    *(uint8_t*)0x7fff001feec3 = t551;
    *(uint8_t*)0x7fff001feec2 = t552;
    *(uint8_t*)0x7fff001feec1 = t553;
    *(uint64_t*)0x7fff001feec0 = v6304;

    // 0x1816d8bd3: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t554;
    *(uint8_t*)0x7fff001fef0e = t555;
    *(uint8_t*)0x7fff001fef0d = t556;
    *(uint8_t*)0x7fff001fef0c = t557;
    *(uint8_t*)0x7fff001fef0b = t558;
    *(uint8_t*)0x7fff001fef0a = t559;
    *(uint8_t*)0x7fff001fef09 = t560;
    *(uint64_t*)0x7fff001fef08 = v6386;

    // 0x1816d8ca2: mov qword ptr [rcx + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v6614;

    // 0x1816d8d1f: mov qword ptr [rcx + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t561;
    *(uint8_t*)0x7fff001fefde = t562;
    *(uint8_t*)0x7fff001fefdd = t563;
    *(uint8_t*)0x7fff001fefdc = t564;
    *(uint8_t*)0x7fff001fefdb = t565;
    *(uint8_t*)0x7fff001fefda = t566;
    *(uint8_t*)0x7fff001fefd9 = t567;
    *(uint64_t*)0x7fff001fefd8 = v6751;

    // 0x1816d8d33: mov qword ptr [rcx + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v6772;

    // 0x180c21938: push rbp
    *(uint8_t*)0x7fff001fee37 = t568;
    *(uint8_t*)0x7fff001fee36 = t569;
    *(uint8_t*)0x7fff001fee35 = t570;
    *(uint8_t*)0x7fff001fee34 = t571;
    *(uint8_t*)0x7fff001fee33 = t572;
    *(uint8_t*)0x7fff001fee32 = t573;
    *(uint8_t*)0x7fff001fee31 = t574;
    *(uint64_t*)0x7fff001fee30 = v6889;

    // 0x180c21964: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xafd55511012b02c8;

    // 0x180c21979: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf19769348b1f5c68;

    // 0x180c2197f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6965;

    // 0x180c2198e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v6978;

    // 0x180c2199f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf19769348b1f5c67;

    // 0x180c219b1: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v7018;

    // 0x180c219c2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7033;

    // 0x180c219e0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xe2;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x5c;
    *(uint8_t*)0x7fff001fedcc = 0x2c;
    *(uint8_t*)0x7fff001fedcb = 0xba;
    *(uint8_t*)0x7fff001fedca = 0xbd;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v7082;

    // 0x180c21a01: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x44e5b4ea6bb51834;

    // 0x180c21a0e: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v6980;

    // 0x180c21a15: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t575;
    *(uint8_t*)0x7fff001fed6e = t576;
    *(uint8_t*)0x7fff001fed6d = t577;
    *(uint8_t*)0x7fff001fed6c = t578;
    *(uint8_t*)0x7fff001fed6b = t579;
    *(uint8_t*)0x7fff001fed6a = t580;
    *(uint8_t*)0x7fff001fed69 = t581;
    *(uint64_t*)0x7fff001fed68 = v7135;

    // 0x180c21a22: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7161;

    // 0x180c21a5b: mov ecx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x180c21a91: mov ecx, edx
    *(bytes<0>*)<sym> = t583;

    // 0x180c21aad: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t584;
    *(uint8_t*)0x7fff001fee0e = t585;
    *(uint8_t*)0x7fff001fee0d = t586;
    *(uint8_t*)0x7fff001fee0c = t587;
    *(uint8_t*)0x7fff001fee0b = t588;
    *(uint8_t*)0x7fff001fee0a = t589;
    *(uint8_t*)0x7fff001fee09 = t590;
    *(uint64_t*)0x7fff001fee08 = v7309;

    // 0x180c21abe: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t591;
    *(uint8_t*)0x7fff001fed5e = t592;
    *(uint8_t*)0x7fff001fed5d = t593;
    *(uint8_t*)0x7fff001fed5c = t594;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v7246;

    // 0x180c21ad9: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0xd96fa4c8;

    // 0x180c21ae0: mov ecx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x180c21aef: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t599;
    *(uint8_t*)0x7fff001fed96 = t600;
    *(uint8_t*)0x7fff001fed95 = t601;
    *(uint8_t*)0x7fff001fed94 = t602;
    *(uint8_t*)0x7fff001fed93 = t603;
    *(uint8_t*)0x7fff001fed92 = t604;
    *(uint8_t*)0x7fff001fed91 = t605;
    *(uint64_t*)0x7fff001fed90 = v7240;

    // 0x180c21b03: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t606;
    *(uint8_t*)0x7fff001fee26 = t607;
    *(uint8_t*)0x7fff001fee25 = t608;
    *(uint8_t*)0x7fff001fee24 = t609;
    *(uint8_t*)0x7fff001fee23 = t610;
    *(uint8_t*)0x7fff001fee22 = t611;
    *(uint8_t*)0x7fff001fee21 = t612;
    *(uint64_t*)0x7fff001fee20 = v7421;

    // 0x180c21b2b: mov ecx, edx
    *(bytes<0>*)<sym> = t613;

    // 0x180c21b3c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7497;

    // 0x180c21b55: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7538;

    // 0x180c21b89: mov ecx, esi
    *(bytes<0>*)<sym> = t614;

    // 0x180c21bb1: mov ecx, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x180c21bf6: mov ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x180c21c15: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t617;
    *(uint8_t*)0x7fff001fed0e = t618;
    *(uint8_t*)0x7fff001fed0d = t619;
    *(uint8_t*)0x7fff001fed0c = t620;
    *(uint8_t*)0x7fff001fed0b = t621;
    *(uint8_t*)0x7fff001fed0a = t622;
    *(uint8_t*)0x7fff001fed09 = t623;
    *(uint64_t*)0x7fff001fed08 = v7691;

    // 0x180c21c29: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6916;

    // 0x180c21c40: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7016;

    // 0x180c21c61: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t624;
    *(uint8_t*)0x7fff001fed16 = t625;
    *(uint8_t*)0x7fff001fed15 = t626;
    *(uint8_t*)0x7fff001fed14 = t627;
    *(uint8_t*)0x7fff001fed13 = t628;
    *(uint8_t*)0x7fff001fed12 = t629;
    *(uint8_t*)0x7fff001fed11 = t630;
    *(uint64_t*)0x7fff001fed10 = v7695;

    // 0x180c21c7e: mov ecx, esi
    *(bytes<0>*)<sym> = t631;

    // 0x180c21c9a: cmp r13, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x180c21cab: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7949;

    // 0x180c21cba: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t633;
    *(uint8_t*)0x7fff001fee26 = t634;
    *(uint8_t*)0x7fff001fee25 = t635;
    *(uint8_t*)0x7fff001fee24 = t636;
    *(uint8_t*)0x7fff001fee23 = t637;
    *(uint8_t*)0x7fff001fee22 = t638;
    *(uint8_t*)0x7fff001fee21 = t639;
    *(uint64_t*)0x7fff001fee20 = v7969;

    // 0x180c21cda: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t640;
    *(uint8_t*)0x7fff001fee0e = t641;
    *(uint8_t*)0x7fff001fee0d = t642;
    *(uint8_t*)0x7fff001fee0c = t643;
    *(uint8_t*)0x7fff001fee0b = t644;
    *(uint8_t*)0x7fff001fee0a = t645;
    *(uint8_t*)0x7fff001fee09 = t646;
    *(uint64_t*)0x7fff001fee08 = v7993;

    // 0x180c21ce5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t647;
    *(uint8_t*)0x7fff001fedb6 = t648;
    *(uint8_t*)0x7fff001fedb5 = t649;
    *(uint8_t*)0x7fff001fedb4 = t650;
    *(uint8_t*)0x7fff001fedb3 = t651;
    *(uint8_t*)0x7fff001fedb2 = t652;
    *(uint8_t*)0x7fff001fedb1 = t653;
    *(uint64_t*)0x7fff001fedb0 = v8010;

    // 0x180c21cef: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x7f;

    // 0x180c21cf6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8042;

    // 0x180c21d03: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8057;

    // 0x180c21d15: movzx edx, al
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x180c21d1b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t656;
    *(uint8_t*)0x7fff001fed7e = t657;
    *(uint8_t*)0x7fff001fed7d = t658;
    *(uint8_t*)0x7fff001fed7c = t659;
    *(uint8_t*)0x7fff001fed7b = t660;
    *(uint8_t*)0x7fff001fed7a = t661;
    *(uint8_t*)0x7fff001fed79 = t662;
    *(uint64_t*)0x7fff001fed78 = v8102;

    // 0x180c21d45: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t663;
    *(uint8_t*)0x7fff001fecfe = t664;
    *(uint8_t*)0x7fff001fecfd = t665;
    *(uint8_t*)0x7fff001fecfc = t666;
    *(uint8_t*)0x7fff001fecfb = t667;
    *(uint8_t*)0x7fff001fecfa = t668;
    *(uint8_t*)0x7fff001fecf9 = t669;
    *(uint64_t*)0x7fff001fecf8 = v8136;

    // 0x180c21d5f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xc7;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0x2e;
    *(uint8_t*)0x7fff001fecf4 = 0x6f;
    *(uint8_t*)0x7fff001fecf3 = 0x53;
    *(uint8_t*)0x7fff001fecf2 = 0x9c;
    *(uint8_t*)0x7fff001fecf1 = 0xc7;
    *(uint64_t*)0x7fff001fecf0 = v8157;

    // 0x180c21d69: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t670;
    *(uint8_t*)0x7fff001fed2e = t671;
    *(uint8_t*)0x7fff001fed2d = t672;
    *(uint8_t*)0x7fff001fed2c = t673;
    *(uint8_t*)0x7fff001fed2b = t674;
    *(uint8_t*)0x7fff001fed2a = t675;
    *(uint8_t*)0x7fff001fed29 = t676;
    *(uint64_t*)0x7fff001fed28 = v8176;

    // 0x180c21d74: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t677;
    *(uint8_t*)0x7fff001fed06 = t678;
    *(uint8_t*)0x7fff001fed05 = t679;
    *(uint8_t*)0x7fff001fed04 = t680;
    *(uint8_t*)0x7fff001fed03 = t681;
    *(uint8_t*)0x7fff001fed02 = t682;
    *(uint8_t*)0x7fff001fed01 = t683;
    *(uint64_t*)0x7fff001fed00 = v8189;

    // 0x180c21d82: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t684;
    *(uint8_t*)0x7fff001feda6 = t685;
    *(uint8_t*)0x7fff001feda5 = t686;
    *(uint8_t*)0x7fff001feda4 = t687;
    *(uint8_t*)0x7fff001feda3 = t688;
    *(uint8_t*)0x7fff001feda2 = t689;
    *(uint8_t*)0x7fff001feda1 = t690;
    *(uint64_t*)0x7fff001feda0 = v8202;

    // 0x180c21d90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t691;
    *(uint8_t*)0x7fff001fedbe = t692;
    *(uint8_t*)0x7fff001fedbd = t693;
    *(uint8_t*)0x7fff001fedbc = t694;
    *(uint8_t*)0x7fff001fedbb = t695;
    *(uint8_t*)0x7fff001fedba = t696;
    *(uint8_t*)0x7fff001fedb9 = t697;
    *(uint64_t*)0x7fff001fedb8 = v8215;

    // 0x180c21d9b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t698;
    *(uint8_t*)0x7fff001fed86 = t699;
    *(uint8_t*)0x7fff001fed85 = t700;
    *(uint8_t*)0x7fff001fed84 = t701;
    *(uint8_t*)0x7fff001fed83 = t702;
    *(uint8_t*)0x7fff001fed82 = t703;
    *(uint8_t*)0x7fff001fed81 = t704;
    *(uint64_t*)0x7fff001fed80 = v8228;

    // 0x180c21da9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t705;
    *(uint8_t*)0x7fff001fed9e = t706;
    *(uint8_t*)0x7fff001fed9d = t707;
    *(uint8_t*)0x7fff001fed9c = t708;
    *(uint8_t*)0x7fff001fed9b = t709;
    *(uint8_t*)0x7fff001fed9a = t710;
    *(uint8_t*)0x7fff001fed99 = t711;
    *(uint64_t*)0x7fff001fed98 = v8241;

    // 0x180c21db7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v8254;

    // 0x180c21dc5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t712;
    *(uint8_t*)0x7fff001fee06 = t713;
    *(uint8_t*)0x7fff001fee05 = t714;
    *(uint8_t*)0x7fff001fee04 = t715;
    *(uint8_t*)0x7fff001fee03 = t716;
    *(uint8_t*)0x7fff001fee02 = t717;
    *(uint8_t*)0x7fff001fee01 = t718;
    *(uint64_t*)0x7fff001fee00 = v8267;

    // 0x180c21dd0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8280;

    // 0x180c21ddb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t719;
    *(uint8_t*)0x7fff001fed8e = t720;
    *(uint8_t*)0x7fff001fed8d = t721;
    *(uint8_t*)0x7fff001fed8c = t722;
    *(uint8_t*)0x7fff001fed8b = t723;
    *(uint8_t*)0x7fff001fed8a = t724;
    *(uint8_t*)0x7fff001fed89 = t725;
    *(uint64_t*)0x7fff001fed88 = v8293;

    // 0x180c21df3: mov dword ptr [rax + rdx], ecx
    *(uint32_t*)0x7fff001fece8 = 0xd96fa4c8;

    // 0x180c21e16: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x44e5b4ea6bb51833;

    // 0x180c21e6e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x38;

    // 0x180c21e87: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c21ec7: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c21edd: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c21f38: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x53;
    *(uint8_t*)0x7fff001fed76 = 0x3c;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x49;
    *(uint8_t*)0x7fff001fed73 = 0x91;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0xb7;
    *(uint64_t*)0x7fff001fed70 = v8731;

    // 0x180c21f68: mov ecx, esi
    *(bytes<0>*)<sym> = t726;

    // 0x180c21f97: mov ecx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x180c21fd6: mov ecx, esi
    *(bytes<0>*)<sym> = t728;

    // 0x180c21fff: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t729;
    *(uint8_t*)0x7fff001fed4e = t730;
    *(uint8_t*)0x7fff001fed4d = t731;
    *(uint8_t*)0x7fff001fed4c = t732;
    *(uint8_t*)0x7fff001fed4b = t733;
    *(uint8_t*)0x7fff001fed4a = t734;
    *(uint8_t*)0x7fff001fed49 = t735;
    *(uint64_t*)0x7fff001fed48 = v8752;

    // 0x180c2201c: mov ecx, esi
    *(bytes<0>*)<sym> = t736;

    // 0x180c22065: mov ecx, esi
    *(bytes<0>*)<sym> = t737;

    // 0x180c22081: cmp r13, rax
    *(bytes<0>*)<sym> = t738;

    // 0x180c22088: and r9d, r14d
    *(bytes<0>*)<sym> = t739;

    // 0x180c221ba: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x506f690ef34662c5;

    // 0x180c22216: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9507;

    // 0x180c22240: cmp qword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = v7969;

    // 0x180c22272: mov ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x180c222cd: mov ecx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x180c222e0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t742;
    *(uint8_t*)0x7fff001fedee = t743;
    *(uint8_t*)0x7fff001feded = t744;
    *(uint8_t*)0x7fff001fedec = t745;
    *(uint8_t*)0x7fff001fedeb = t746;
    *(uint8_t*)0x7fff001fedea = t747;
    *(uint8_t*)0x7fff001fede9 = t748;
    *(uint64_t*)0x7fff001fede8 = v9829;

    // 0x180c22342: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t749;
    *(uint8_t*)0x7fff001fedc6 = t750;
    *(uint8_t*)0x7fff001fedc5 = t751;
    *(uint8_t*)0x7fff001fedc4 = t752;
    *(uint8_t*)0x7fff001fedc3 = t753;
    *(uint8_t*)0x7fff001fedc2 = t754;
    *(uint8_t*)0x7fff001fedc1 = t755;
    *(uint64_t*)0x7fff001fedc0 = v9949;

    // 0x180c2236f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t756;
    *(uint8_t*)0x7fff001fedfe = t757;
    *(uint8_t*)0x7fff001fedfd = t758;
    *(uint8_t*)0x7fff001fedfc = t759;
    *(uint8_t*)0x7fff001fedfb = t760;
    *(uint8_t*)0x7fff001fedfa = t761;
    *(uint8_t*)0x7fff001fedf9 = t762;
    *(uint64_t*)0x7fff001fedf8 = v9994;

    // 0x180c22392: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t763;
    *(uint8_t*)0x7fff001fee0e = t764;
    *(uint8_t*)0x7fff001fee0d = t765;
    *(uint8_t*)0x7fff001fee0c = t766;
    *(uint8_t*)0x7fff001fee0b = t767;
    *(uint8_t*)0x7fff001fee0a = t768;
    *(uint8_t*)0x7fff001fee09 = t769;
    *(uint64_t*)0x7fff001fee08 = v10041;

    // 0x180c223b8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10088;

    // 0x180c223fd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10208;

    // 0x180c22440: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10152;

    // 0x180c22451: mov eax, r9d
    *(bytes<0>*)<sym> = t770;

    // 0x180c22471: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t771;
    *(uint8_t*)0x7fff001feda6 = t772;
    *(uint8_t*)0x7fff001feda5 = t773;
    *(uint8_t*)0x7fff001feda4 = t774;
    *(uint8_t*)0x7fff001feda3 = t775;
    *(uint8_t*)0x7fff001feda2 = t776;
    *(uint8_t*)0x7fff001feda1 = t777;
    *(uint64_t*)0x7fff001feda0 = v10368;

    // 0x180c2249f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10342;

    // 0x180c224aa: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t778;
    *(uint8_t*)0x7fff001fed8e = t779;
    *(uint8_t*)0x7fff001fed8d = t780;
    *(uint8_t*)0x7fff001fed8c = t781;
    *(uint8_t*)0x7fff001fed8b = t782;
    *(uint8_t*)0x7fff001fed8a = t783;
    *(uint8_t*)0x7fff001fed89 = t784;
    *(uint64_t*)0x7fff001fed88 = v10450;

    // 0x180c224c5: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t785;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    *(bytes<0>*)<sym> = t786;

    // 0x180c224e5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t787;
    *(uint8_t*)0x7fff001fee16 = t788;
    *(uint8_t*)0x7fff001fee15 = t789;
    *(uint8_t*)0x7fff001fee14 = t790;
    *(uint8_t*)0x7fff001fee13 = t791;
    *(uint8_t*)0x7fff001fee12 = t792;
    *(uint8_t*)0x7fff001fee11 = t793;
    *(uint64_t*)0x7fff001fee10 = v10522;

    // 0x180c22505: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t794;
    *(uint8_t*)0x7fff001fed86 = t795;
    *(uint8_t*)0x7fff001fed85 = t796;
    *(uint8_t*)0x7fff001fed84 = t797;
    *(uint8_t*)0x7fff001fed83 = t798;
    *(uint8_t*)0x7fff001fed82 = t799;
    *(uint8_t*)0x7fff001fed81 = t800;
    *(uint64_t*)0x7fff001fed80 = v10553;

    // 0x180c2256d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10627;

    // 0x180c22577: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10648;

    // 0x180c22585: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t801;
    *(uint8_t*)0x7fff001fede6 = t802;
    *(uint8_t*)0x7fff001fede5 = t803;
    *(uint8_t*)0x7fff001fede4 = t804;
    *(uint8_t*)0x7fff001fede3 = t805;
    *(uint8_t*)0x7fff001fede2 = t806;
    *(uint8_t*)0x7fff001fede1 = t807;
    *(uint64_t*)0x7fff001fede0 = v10667;

    // 0x180c22591: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t808;
    *(uint8_t*)0x7fff001fed6e = t809;
    *(uint8_t*)0x7fff001fed6d = t810;
    *(uint8_t*)0x7fff001fed6c = t811;
    *(uint8_t*)0x7fff001fed6b = t812;
    *(uint8_t*)0x7fff001fed6a = t813;
    *(uint8_t*)0x7fff001fed69 = t814;
    *(uint64_t*)0x7fff001fed68 = v10686;

    // 0x180c225ac: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180c225f7: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c225fe: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1222380;

    // 0x180c22634: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c22644: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c22658: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1ef0fc1;

    // 0x180c226d4: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xff326380;

    // 0x180c226fb: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1d602b6;

    // 0x180c22708: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffd602b6;

    // 0x180c2273b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11323;

    // 0x180c22742: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11338;

    // 0x180c22757: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t815;
    *(uint8_t*)0x7fff001fedbe = t816;
    *(uint8_t*)0x7fff001fedbd = t817;
    *(uint8_t*)0x7fff001fedbc = t818;
    *(uint8_t*)0x7fff001fedbb = t819;
    *(uint8_t*)0x7fff001fedba = t820;
    *(uint8_t*)0x7fff001fedb9 = t821;
    *(uint64_t*)0x7fff001fedb8 = v11361;

    // 0x180c2279a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2279f: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x5a48c7;

    // 0x180c227de: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c227ec: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2280a: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fecef = t822;
    *(uint8_t*)0x7fff001fecee = t823;
    *(uint8_t*)0x7fff001feced = t824;
    *(uint8_t*)0x7fff001fecec = t825;
    *(uint8_t*)0x7fff001feceb = t826;
    *(uint8_t*)0x7fff001fecea = t827;
    *(uint8_t*)0x7fff001fece9 = t828;
    *(uint64_t*)0x7fff001fece8 = v11630;

    // 0x180c22813: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xdac1e8;

    // 0x180c22834: imul eax, edi
    *(bytes<0>*)<sym> = t829;

    // 0x180c22853: imul ecx, edi
    *(bytes<0>*)<sym> = t830;

    // 0x180c22856: add ecx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    *(bytes<0>*)<sym> = t832;

    // 0x180c22865: and edx, ebx
    *(bytes<0>*)<sym> = t833;

    // 0x180c22873: cmp edx, 0xbd6ff7
    *(bytes<0>*)<sym> = t834;

    // 0x180c2287c: add eax, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x180c22883: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t836;

    // 0x180c22886: and ebx, edi
    *(bytes<0>*)<sym> = t837;

    // 0x180c22895: test eax, 0xffffff
    *(bytes<0>*)<sym> = t838;

    // 0x180c2289e: and edi, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x180c228a2: cmp ebx, esi
    *(bytes<0>*)<sym> = t840;

    // 0x180c228af: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t841;
    *(uint8_t*)0x7fff001fee46 = t842;
    *(uint8_t*)0x7fff001fee45 = t843;
    *(uint8_t*)0x7fff001fee44 = t844;
    *(uint8_t*)0x7fff001fee43 = t845;
    *(uint8_t*)0x7fff001fee42 = t846;
    *(uint8_t*)0x7fff001fee41 = t847;
    *(uint64_t*)0x7fff001fee40 = v11899;

    // 0x180c228b7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t848;
    *(uint8_t*)0x7fff001fee7e = t849;
    *(uint8_t*)0x7fff001fee7d = t850;
    *(uint8_t*)0x7fff001fee7c = t851;
    *(uint8_t*)0x7fff001fee7b = t852;
    *(uint8_t*)0x7fff001fee7a = t853;
    *(uint8_t*)0x7fff001fee79 = t854;
    *(uint64_t*)0x7fff001fee78 = v11912;

    // 0x180c228c3: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11925;

    // 0x180c228cf: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t855;
    *(uint8_t*)0x7fff001feec6 = t856;
    *(uint8_t*)0x7fff001feec5 = t857;
    *(uint8_t*)0x7fff001feec4 = t858;
    *(uint8_t*)0x7fff001feec3 = t859;
    *(uint8_t*)0x7fff001feec2 = t860;
    *(uint8_t*)0x7fff001feec1 = t861;
    *(uint64_t*)0x7fff001feec0 = v11938;

    // 0x180c228de: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t862;
    *(uint8_t*)0x7fff001feee6 = t863;
    *(uint8_t*)0x7fff001feee5 = t864;
    *(uint8_t*)0x7fff001feee4 = t865;
    *(uint8_t*)0x7fff001feee3 = t866;
    *(uint8_t*)0x7fff001feee2 = t867;
    *(uint8_t*)0x7fff001feee1 = t868;
    *(uint64_t*)0x7fff001feee0 = v11951;

    // 0x180c228ed: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t869;
    *(uint8_t*)0x7fff001feefe = t870;
    *(uint8_t*)0x7fff001feefd = t871;
    *(uint8_t*)0x7fff001feefc = t872;
    *(uint8_t*)0x7fff001feefb = t873;
    *(uint8_t*)0x7fff001feefa = t874;
    *(uint8_t*)0x7fff001feef9 = t875;
    *(uint64_t*)0x7fff001feef8 = v11964;

    // 0x180c228f9: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t876;
    *(uint8_t*)0x7fff001fef0e = t877;
    *(uint8_t*)0x7fff001fef0d = t878;
    *(uint8_t*)0x7fff001fef0c = t879;
    *(uint8_t*)0x7fff001fef0b = t880;
    *(uint8_t*)0x7fff001fef0a = t881;
    *(uint8_t*)0x7fff001fef09 = t882;
    *(uint64_t*)0x7fff001fef08 = v11977;

    // 0x180c22908: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t883;
    *(uint8_t*)0x7fff001fef36 = t884;
    *(uint8_t*)0x7fff001fef35 = t885;
    *(uint8_t*)0x7fff001fef34 = t886;
    *(uint8_t*)0x7fff001fef33 = t887;
    *(uint8_t*)0x7fff001fef32 = t888;
    *(uint8_t*)0x7fff001fef31 = t889;
    *(uint64_t*)0x7fff001fef30 = v11990;

    // 0x180c22917: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t890;
    *(uint8_t*)0x7fff001fef3e = t891;
    *(uint8_t*)0x7fff001fef3d = t892;
    *(uint8_t*)0x7fff001fef3c = t893;
    *(uint8_t*)0x7fff001fef3b = t894;
    *(uint8_t*)0x7fff001fef3a = t895;
    *(uint8_t*)0x7fff001fef39 = t896;
    *(uint64_t*)0x7fff001fef38 = v12003;

    // 0x180c22923: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t897;
    *(uint8_t*)0x7fff001fef66 = t898;
    *(uint8_t*)0x7fff001fef65 = t899;
    *(uint8_t*)0x7fff001fef64 = t900;
    *(uint8_t*)0x7fff001fef63 = t901;
    *(uint8_t*)0x7fff001fef62 = t902;
    *(uint8_t*)0x7fff001fef61 = t903;
    *(uint64_t*)0x7fff001fef60 = v12016;

    // 0x180c2292e: or eax, edi
    *(bytes<0>*)<sym> = t904;

    // 0x180c22930: add eax, r9d
    *(bytes<0>*)<sym> = t905;

    // 0x180c22933: add eax, 0x1517
    *(bytes<0>*)<sym> = t906;

    // 0x180c22979: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12143;

    // 0x180c22a1e: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x60;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x4;
    *(uint64_t*)0x7fff001fefb8 = v12315;

    // 0x180c22a3b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t907;
    *(uint8_t*)0x7fff001fefde = t908;
    *(uint8_t*)0x7fff001fefdd = t909;
    *(uint8_t*)0x7fff001fefdc = t910;
    *(uint8_t*)0x7fff001fefdb = t911;
    *(uint8_t*)0x7fff001fefda = t912;
    *(uint8_t*)0x7fff001fefd9 = t913;
    *(uint64_t*)0x7fff001fefd8 = v12344;

    // 0x1803abafb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x1803abb00;

    // 0x1803abb08: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x1803abb0d;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t914;
    *(uint8_t*)0x7fff001feff6 = t915;
    *(uint8_t*)0x7fff001feff5 = t916;
    *(uint8_t*)0x7fff001feff4 = t917;
    *(uint8_t*)0x7fff001feff3 = t918;
    *(uint8_t*)0x7fff001feff2 = t919;
    *(uint8_t*)0x7fff001feff1 = t920;
    *(uint64_t*)0x7fff001feff0 = v12517;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t921;
    *(uint8_t*)0x7fff001fefee = t922;
    *(uint8_t*)0x7fff001fefed = t923;
    *(uint8_t*)0x7fff001fefec = t924;
    *(uint8_t*)0x7fff001fefeb = t925;
    *(uint8_t*)0x7fff001fefea = t926;
    *(uint8_t*)0x7fff001fefe9 = t927;
    *(uint64_t*)0x7fff001fefe8 = v12533;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t928;
    *(uint8_t*)0x7fff001fefe6 = t929;
    *(uint8_t*)0x7fff001fefe5 = t930;
    *(uint8_t*)0x7fff001fefe4 = t931;
    *(uint8_t*)0x7fff001fefe3 = t932;
    *(uint8_t*)0x7fff001fefe2 = t933;
    *(uint8_t*)0x7fff001fefe1 = t934;
    *(uint64_t*)0x7fff001fefe0 = v12491;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12547;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t935;
    *(uint8_t*)0x7fff001fefd6 = t936;
    *(uint8_t*)0x7fff001fefd5 = t937;
    *(uint8_t*)0x7fff001fefd4 = t938;
    *(uint8_t*)0x7fff001fefd3 = t939;
    *(uint8_t*)0x7fff001fefd2 = t940;
    *(uint8_t*)0x7fff001fefd1 = t941;
    *(uint64_t*)0x7fff001fefd0 = v12525;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc501d81: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
