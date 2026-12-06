# Devirtualized pseudocode — chain driver_1404289db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404289db` |
| seed | `0x184e9aac2c5f4b34` |
| insns_emulated | `3616` |
| expected_insns | `965` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b7a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 915 |
| raw mem_writes | 6211 |
| stmts after lifting | 2032 |
| constant-only writes before fold | 1117 |
| constant-only writes after fold  | 1117 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 608 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x1403374a0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b7a8
```

## CSE common sub-expressions

```
    t1 = (v4792 * v4790)
    t2 = (v4807 + v2049)
    t3 = (v4994 * v4794)
    t4 = (v5002 ^ v5000)
    t5 = (v5006 * v5000)
    t6 = (v5017 >> 0x3c)
    t7 = (v5026 >> 0x20)
    t8 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
    t9 = (v5044 ^ v5042)
   t10 = (v5046 * v5042)
   t11 = (v5057 >> 0x3c)
   t12 = (v5066 >> 0x20)
   t13 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t14 = (v5035 ^ v5013)
   t15 = (v5082 * v5000)
   t16 = (v5075 ^ v5053)
   t17 = (v5093 * v5042)
   t18 = (v5100 ^ v5089)
   t19 = (v5111 ^ v5104)
   t20 = (v5137 ^ v5133)
   t21 = (v5139 * v5133)
   t22 = (v5150 >> 0x3c)
   t23 = (v5159 >> 0x20)
   t24 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
   t25 = (v5168 ^ v5146)
   t26 = (v5175 * v5133)
   t27 = (v5182 ^ v5089)
   t28 = (v5193 ^ v5186)
   t29 = (v5261 | v5195)
   t30 = concat(extract<63:8>(v5195), ((v5268 == 1) ? 0x1 : 0x0))
   t31 = concat(extract<63:8>(v5195), (((v5268 == 1) ? 0x1 : 0x0) & 0x1))
   t32 = (v5281 ^ v5279)
   t33 = (v5296 * v5279)
   t34 = (v5307 >> 0x3c)
   t35 = (v5316 >> 0x20)
   t36 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t37 = (v5325 ^ v5303)
   t38 = (v5332 * v5279)
   t39 = (v5339 ^ v5089)
   t40 = (v5350 ^ v5343)
   t41 = concat(0x0, ((v5364 == 1) ? 0x1 : 0x0))
   t42 = (v5383 ^ v5381)
   t43 = (v5385 * v5381)
   t44 = (v5396 >> 0x3c)
   t45 = (v5405 >> 0x20)
   t46 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
   t47 = zext<?>(v5422)
   t48 = zext<?>(v5425)
   t49 = (v5414 ^ v5392)
   t50 = (v5444 * v5381)
   t51 = (v5451 ^ v5089)
   t52 = (v5481 - v5473)
   t53 = (v5491 + v5483)
   t54 = (v5493 * v5426)
   t55 = (v5501 + v5473)
   t56 = (v5515 ^ v5513)
   t57 = (v5517 * v5513)
   t58 = (v5528 >> 0x3c)
   t59 = (v5537 >> 0x20)
   t60 = (v5539 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
   t61 = (v5546 ^ v5524)
   t62 = (v5562 ^ v5560)
   t63 = (v5566 * v5560)
   t64 = (v5577 >> 0x3c)
   t65 = (v5586 >> 0x20)
   t66 = (v5588 >> (zext<64>(extract<7:0>(v5579)) & 0x3f))
   t67 = (v5553 * v5513)
   t68 = (v5595 ^ v5573)
   t69 = (v5606 * v5560)
   t70 = (v5602 ^ v5613)
   t71 = (v5626 ^ v5624)
   t72 = (v5628 * v5624)
   t73 = (v5639 >> 0x3c)
   t74 = (v5648 >> 0x20)
   t75 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
   t76 = (v5664 ^ v5617)
   t77 = (v5657 ^ v5635)
   t78 = (v5673 * v5624)
   t79 = (v5680 ^ v5613)
   t80 = (v5691 ^ v5684)
   t81 = (v5711 - v5505)
   t82 = (v5693 | v5666)
   t83 = concat(extract<63:8>(v5738), ((v5743 == 1) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v5738), (((v5743 == 1) ? 0x1 : 0x0) & 0x1))
   t85 = (v5767 ^ v5754)
   t86 = (v5769 * v5754)
   t87 = (v5780 >> 0x3c)
   t88 = (v5789 >> 0x20)
   t89 = (v5791 >> (zext<64>(extract<7:0>(v5782)) & 0x3f))
   t90 = (v5798 ^ v5776)
   t91 = (v5805 * v5754)
   t92 = (v5812 ^ v5613)
   t93 = concat(0x0, ((v5838 == 1) ? 0x1 : 0x0))
   t94 = (v5844 ^ v5842)
   t95 = (v5846 * v5842)
   t96 = (v5857 >> 0x3c)
   t97 = (v5866 >> 0x20)
   t98 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
   t99 = zext<?>(v5883)
  t100 = zext<?>(v5886)
  t101 = (v5875 ^ v5853)
  t102 = (v5905 * v5842)
  t103 = (v5912 ^ v5613)
  t104 = (v5916 - v5505)
  t105 = (v5923 - v5734)
  t106 = (v5939 + v5931)
  t107 = (v5941 * v5887)
  t108 = (v5734 + v6136)
  t109 = (v6153 + v5505)
  t110 = (v6163 - v6155)
  t111 = (v6348 - v5505)
  t112 = (v6350 - v5734)
  t113 = (v6358 - v6136)
  t114 = (v6382 + v6374)
  t115 = (v6155 + v4890)
  t116 = (v6442 - v6444)
  t117 = (v6446 + v6435)
  t118 = (v6462 + v6454)
  t119 = (v6491 | v5244)
  t120 = (v6464 * v6493)
  t121 = (v6515 - v6444)
  t122 = (v6517 - v6511)
  t123 = (v6483 + v6525)
  t124 = (v6543 + v6525)
  t125 = (v6511 + v6558)
  t126 = -(v6562)
  t127 = (v6572 * v6574)
  t128 = (v6550 - v6558)
  t129 = (v6580 - v6576)
  t130 = (v6596 + v6588)
  t131 = (v6511 + v6444)
  t132 = (v6606 + v6558)
  t133 = (v6564 - v6576)
  t134 = (v6614 + v6576)
  t135 = zext<?>(v6676)
  t136 = zext<?>(v6679)
  t137 = zext<?>(v6689)
  t138 = zext<?>(v6692)
  t139 = zext<?>(v6700)
  t140 = zext<?>(v6709)
  t141 = zext<?>(v6718)
  t142 = zext<?>(v6726)
  t143 = zext<?>(v6735)
  t144 = zext<?>(v6738)
  t145 = zext<?>(v6747)
  t146 = (v6755 >> 0x19)
  t147 = zext<?>(v6764)
  t148 = zext<?>(v6767)
  t149 = (v6775 >> 0x18)
  t150 = zext<?>(v6784)
  t151 = concat(0x0, (((~(v6801) & ~(v6805)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6817)
  t153 = zext<?>(v6828)
  t154 = zext<?>(v6837)
  t155 = (v6838 << 0x19)
  t156 = (v6748 | v6848)
  t157 = zext<?>(v6862)
  t158 = zext<?>(v6870)
  t159 = (v6878 >> 0x32)
  t160 = (v6887 >> 0x31)
  t161 = zext<?>(v6896)
  t162 = concat(0x0, (((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6921)
  t164 = zext<?>(v6929)
  t165 = concat(0x0, ((v6950 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6954)
  t167 = zext<?>(v6962)
  t168 = zext<?>(v6970)
  t169 = concat(extract<63:16>(v6880), (extract<15:0>(v6880) + zext<?>(v6980)))
  t170 = zext<?>(v6994)
  t171 = (v6855 & v7003)
  t172 = zext<?>(v7012)
  t173 = (v7013 << 0x32)
  t174 = (v7005 | v7021)
  t175 = (v7035 | v5195)
  t176 = (v7054 | v6574)
  t177 = concat(extract<63:8>(v6768), 0x0)
  t178 = (v7037 | v5113)
  t179 = (0x5daf1 + (v7084 + v6425))
  t180 = concat(extract<63:8>(v6971), ((v7082 == 0) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v6971), (((v7082 == 0) ? 0x1 : 0x0) & 0x90))
  t182 = zext<?>(v7149)
  t183 = (v7141 | v7150)
  t184 = (v7159 - v7028)
  t185 = (v7161 * v7152)
  t186 = (v7169 + v7028)
  t187 = (v7194 * v4788)
  t188 = (v7201 * v7152)
  t189 = (v7205 + v7209)
  t190 = (v6674 - v7028)
  t191 = (v7230 * v7152)
  t192 = (v7238 + v7028)
  t193 = (v7282 * v6493)
  t194 = (v7302 - v7294)
  t195 = (v7294 + v7312)
  t196 = (v7312 + v7290)
  t197 = -(v7324)
  t198 = (v7340 * v6574)
  t199 = (v7346 - v7316)
  t200 = (v7316 + v7342)
  t201 = (v7348 - v7342)
  t202 = (v7332 - v7342)
  t203 = (v7152 * v4811)
  t204 = (v7425 + v7209)
  t205 = (v7525 + v5455)
  t206 = (v7568 * v5426)
  t207 = (v7562 - v7576)
  t208 = (v7588 + v7580)
  t209 = (v7580 - v7598)
  t210 = (v7610 + v7602)
  t211 = (v7612 * v6574)
  t212 = (v7602 - v7620)
  t213 = (v7632 + v7624)
  t214 = (v7646 + v7654)
  t215 = (v7668 + v7576)
  t216 = (v7676 + v7598)
  t217 = (v7684 + v7620)
  t218 = (v7716 + v7708)
  t219 = (v7718 + v7086)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v4788)
  t305 = extract<55:48>(v4788)
  t306 = extract<47:40>(v4788)
  t307 = extract<39:32>(v4788)
  t308 = extract<31:24>(v4788)
  t309 = extract<23:16>(v4788)
  t310 = extract<15:8>(v4788)
  t311 = extract<63:56>(v4811)
  t312 = extract<55:48>(v4811)
  t313 = extract<47:40>(v4811)
  t314 = extract<39:32>(v4811)
  t315 = extract<31:24>(v4811)
  t316 = extract<23:16>(v4811)
  t317 = extract<15:8>(v4811)
  t318 = extract<63:56>(v4903)
  t319 = extract<55:48>(v4903)
  t320 = extract<47:40>(v4903)
  t321 = extract<39:32>(v4903)
  t322 = extract<31:24>(v4903)
  t323 = extract<23:16>(v4903)
  t324 = extract<15:8>(v4903)
  t325 = extract<63:56>(v4916)
  t326 = extract<55:48>(v4916)
  t327 = extract<47:40>(v4916)
  t328 = extract<39:32>(v4916)
  t329 = extract<31:24>(v4916)
  t330 = extract<23:16>(v4916)
  t331 = extract<15:8>(v4916)
  t332 = extract<63:56>(v5113)
  t333 = extract<55:48>(v5113)
  t334 = extract<47:40>(v5113)
  t335 = extract<39:32>(v5113)
  t336 = extract<31:24>(v5113)
  t337 = extract<23:16>(v5113)
  t338 = extract<15:8>(v5113)
  t339 = extract<63:56>(v5195)
  t340 = extract<55:48>(v5195)
  t341 = extract<47:40>(v5195)
  t342 = extract<39:32>(v5195)
  t343 = extract<31:24>(v5195)
  t344 = extract<23:16>(v5195)
  t345 = extract<15:8>(v5195)
  t346 = extract<63:56>(v5135)
  t347 = extract<55:48>(v5135)
  t348 = extract<47:40>(v5135)
  t349 = extract<39:32>(v5135)
  t350 = extract<31:24>(v5135)
  t351 = extract<23:16>(v5135)
  t352 = extract<15:8>(v5135)
  t353 = extract<63:56>(v5359)
  t354 = extract<55:48>(v5359)
  t355 = extract<47:40>(v5359)
  t356 = extract<39:32>(v5359)
  t357 = extract<31:24>(v5359)
  t358 = extract<23:16>(v5359)
  t359 = extract<15:8>(v5359)
  t360 = (((v5268 == 1) ? 0x1 : 0x0) & 0x1)
  t361 = zext<?>(v5421)
  t362 = (extract<31:0>(v5379) & v5422)
  t363 = extract<63:56>(v5426)
  t364 = extract<55:48>(v5426)
  t365 = extract<47:40>(v5426)
  t366 = extract<39:32>(v5426)
  t367 = extract<31:24>(v5425)
  t368 = extract<23:16>(v5425)
  t369 = extract<15:8>(v5425)
  t370 = extract<63:56>(v5455)
  t371 = extract<55:48>(v5455)
  t372 = extract<47:40>(v5455)
  t373 = extract<39:32>(v5455)
  t374 = extract<31:24>(v5455)
  t375 = extract<23:16>(v5455)
  t376 = extract<15:8>(v5455)
  t377 = extract<63:56>(v5564)
  t378 = extract<55:48>(v5564)
  t379 = extract<47:40>(v5564)
  t380 = extract<39:32>(v5564)
  t381 = extract<31:24>(v5564)
  t382 = extract<23:16>(v5564)
  t383 = extract<15:8>(v5564)
  t384 = (v5816 - v5823)
  t385 = (((v5743 == 1) ? 0x1 : 0x0) & 0x1)
  t386 = zext<?>(v5882)
  t387 = (extract<31:0>(v5840) & v5883)
  t388 = extract<63:56>(v5887)
  t389 = extract<55:48>(v5887)
  t390 = extract<47:40>(v5887)
  t391 = extract<39:32>(v5887)
  t392 = extract<31:24>(v5886)
  t393 = extract<23:16>(v5886)
  t394 = extract<15:8>(v5886)
  t395 = extract<63:56>(v6493)
  t396 = extract<55:48>(v6493)
  t397 = extract<47:40>(v6493)
  t398 = extract<39:32>(v6493)
  t399 = extract<31:24>(v6493)
  t400 = extract<23:16>(v6493)
  t401 = extract<15:8>(v6493)
  t402 = extract<31:0>(v6674)
  t403 = (v6676 & 0x1ffffff)
  t404 = (v6689 & 0x261e0c)
  t405 = (v6692 + v6692)
  t406 = (0x261e0c + extract<31:0>(v6674))
  t407 = (v6709 & 0x1ffffff)
  t408 = -(v6700)
  t409 = extract<31:0>((v6674 + v6727))
  t410 = (v6735 + 0x261e0c)
  t411 = (v6738 & 0x1ffffff)
  t412 = extract<31:0>(v6757)
  t413 = (v6764 & 0x1ffffff)
  t414 = (extract<31:0>(v6777) & 0x934e06)
  t415 = (v6747 - v6718)
  t416 = (v6718 - v6679)
  t417 = ((extract<31:0>(v6757) + 0x49a703) + zext<?>(v6811))
  t418 = (v6817 - v6784)
  t419 = (v6828 - extract<31:0>(v6807))
  t420 = (v6837 & 0x1ffffff)
  t421 = (v6817 & 0x1ffffff)
  t422 = (extract<31:0>(v6889) & 0x2474)
  t423 = (v6862 - v6870)
  t424 = (v6784 | extract<31:0>(v6807))
  t425 = -(v6921)
  t426 = (v6929 & 0x1ffffff)
  t427 = (extract<31:0>(v6952) & extract<31:0>(v6807))
  t428 = (v6954 | extract<31:0>(v6919))
  t429 = (v6962 | v6896)
  t430 = (v6870 - v6767)
  t431 = (extract<31:0>(v6986) - v6970)
  t432 = (v6994 + 0x123a)
  t433 = extract<63:56>(v7086)
  t434 = extract<55:48>(v7086)
  t435 = extract<47:40>(v7086)
  t436 = extract<39:32>(v7086)
  t437 = extract<31:24>(v7086)
  t438 = extract<23:16>(v7086)
  t439 = extract<15:8>(v7086)
  t440 = extract<63:56>(v6664)
  t441 = extract<55:48>(v6664)
  t442 = extract<47:40>(v6664)
  t443 = extract<39:32>(v6664)
  t444 = extract<31:24>(v6664)
  t445 = extract<23:16>(v6664)
  t446 = extract<15:8>(v6664)
  t447 = (((v7082 == 0) ? 0x1 : 0x0) & 0x90)
  t448 = zext<?>(v7148)
  t449 = extract<63:56>(v7173)
  t450 = extract<55:48>(v7173)
  t451 = extract<47:40>(v7173)
  t452 = extract<39:32>(v7173)
  t453 = extract<31:24>(v7173)
  t454 = extract<23:16>(v7173)
  t455 = extract<15:8>(v7173)
  t456 = extract<63:56>(v7211)
  t457 = extract<55:48>(v7211)
  t458 = extract<47:40>(v7211)
  t459 = extract<39:32>(v7211)
  t460 = extract<31:24>(v7211)
  t461 = extract<23:16>(v7211)
  t462 = extract<15:8>(v7211)
  t463 = extract<63:56>(v7242)
  t464 = extract<55:48>(v7242)
  t465 = extract<47:40>(v7242)
  t466 = extract<39:32>(v7242)
  t467 = extract<31:24>(v7242)
  t468 = extract<23:16>(v7242)
  t469 = extract<15:8>(v7242)
  t470 = extract<63:56>(v7406)
  t471 = extract<55:48>(v7406)
  t472 = extract<47:40>(v7406)
  t473 = extract<39:32>(v7406)
  t474 = extract<31:24>(v7406)
  t475 = extract<23:16>(v7406)
  t476 = extract<15:8>(v7406)
  t477 = extract<63:56>(v7429)
  t478 = extract<55:48>(v7429)
  t479 = extract<47:40>(v7429)
  t480 = extract<39:32>(v7429)
  t481 = extract<31:24>(v7429)
  t482 = extract<23:16>(v7429)
  t483 = extract<15:8>(v7429)
  t484 = extract<63:56>(v7533)
  t485 = extract<55:48>(v7533)
  t486 = extract<47:40>(v7533)
  t487 = extract<39:32>(v7533)
  t488 = extract<31:24>(v7533)
  t489 = extract<23:16>(v7533)
  t490 = extract<15:8>(v7533)
  t491 = extract<7:0>(v7792)
  t492 = (0x2 * extract<7:0>(v7792))
  t493 = (0x3 * extract<7:0>(v7792))
  t494 = (0x4 * extract<7:0>(v7792))
  t495 = (0x5 * extract<7:0>(v7792))
  t496 = (0x6 * extract<7:0>(v7792))
  t497 = (0x7 * extract<7:0>(v7792))
  t498 = (0x8 * extract<7:0>(v7792))
  t499 = (0x9 * extract<7:0>(v7792))
  t500 = (0xa * extract<7:0>(v7792))
  t501 = (0xb * extract<7:0>(v7792))
  t502 = (0xc * extract<7:0>(v7792))
  t503 = (0xd * extract<7:0>(v7792))
  t504 = (0xe * extract<7:0>(v7792))
  t505 = (0xf * extract<7:0>(v7792))
  t506 = (0x10 * extract<7:0>(v7792))
  t507 = (0x11 * extract<7:0>(v7792))
  t508 = (0x12 * extract<7:0>(v7792))
  t509 = (0x13 * extract<7:0>(v7792))
  t510 = (0x14 * extract<7:0>(v7792))
  t511 = (0x15 * extract<7:0>(v7792))
  t512 = (0x16 * extract<7:0>(v7792))
  t513 = (0x17 * extract<7:0>(v7792))
  t514 = (0x18 * extract<7:0>(v7792))
  t515 = (0x19 * extract<7:0>(v7792))
  t516 = (0x1a * extract<7:0>(v7792))
  t517 = (0x1b * extract<7:0>(v7792))
  t518 = (0x1c * extract<7:0>(v7792))
  t519 = (0x1d * extract<7:0>(v7792))
  t520 = (0x1e * extract<7:0>(v7792))
  t521 = (0x1f * extract<7:0>(v7792))
  t522 = (0x20 * extract<7:0>(v7792))
  t523 = (0x21 * extract<7:0>(v7792))
  t524 = (0x22 * extract<7:0>(v7792))
  t525 = (0x23 * extract<7:0>(v7792))
  t526 = (0x24 * extract<7:0>(v7792))
  t527 = (0x25 * extract<7:0>(v7792))
  t528 = (0x26 * extract<7:0>(v7792))
  t529 = (0x27 * extract<7:0>(v7792))
  t530 = (0x28 * extract<7:0>(v7792))
  t531 = (0x29 * extract<7:0>(v7792))
  t532 = (0x2a * extract<7:0>(v7792))
  t533 = (0x2b * extract<7:0>(v7792))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141effe05: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415f45a0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1415f45b0: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1415f45bd: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1415f45c5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1415f4600: mov r10, r8
    r10 = v2860;

    // 0x1415f4610: mov r8, rdx
    r8 = v2818;

    // 0x1415f4623: imul rbx, r10
    rbx = v2885;

    // 0x1415f4627: mov r11, r10
    r11 = v2862;

    // 0x1415f4666: imul rax, rdx
    rax = v2967;

    // 0x1415f467c: mov r10, rdx
    r10 = v2996;

    // 0x1415f46ae: add rbx, rdx
    rbx = v3058;

    // 0x1415f46e5: imul rcx, r11
    rcx = v3124;

    // 0x1415f4703: mov r12, r13
    r12 = v2816;

    // 0x1415f4717: mov rcx, r8
    rcx = v3210;

    // 0x1415f4725: mov rsi, r15
    rsi = v3223;

    // 0x1415f4738: add rsi, rax
    rsi = v3236;

    // 0x1415f473b: mov r14, rsi
    r14 = v3251;

    // 0x1415f473e: add rsi, rcx
    rsi = v3216;

    // 0x1415f474e: mov r10, rsi
    r10 = v3261;

    // 0x1415f4779: mov r11, r10
    r11 = v3280;

    // 0x1415f47e4: mov r12, qword ptr [rsp + 0x38]
    r12 = v2816;

    // 0x1415f47e9: mov rax, r12
    rax = v3527;

    // 0x1415f4803: mov r11, r10
    r11 = v3280;

    // 0x1415f4863: mov rdi, rcx
    rdi = v3727;

    // 0x1415f4873: mov rcx, r12
    rcx = v3527;

    // 0x1415f4876: mov rbx, r12
    rbx = v3527;

    // 0x1415f488a: mov rdx, r15
    rdx = v3774;

    // 0x1415f4898: mov r12, rsi
    r12 = v3787;

    // 0x1415f48ab: add r12, rax
    r12 = v3800;

    // 0x1415f48ae: mov r9, r12
    r9 = v3815;

    // 0x1415f48b1: add r12, rdx
    r12 = v3780;

    // 0x1415f48c7: imul rax, qword ptr [rsp + 0x30]
    rax = v3843;

    // 0x1415f4917: mov rbp, r12
    rbp = v3825;

    // 0x1415f4924: mov r8, r12
    r8 = v3825;

    // 0x1415f4955: mov rax, qword ptr [rsp + 0x38]
    rax = v2816;

    // 0x1415f4965: add rax, rbx
    rax = v3753;

    // 0x1415f496f: add rax, rcx
    rax = v4060;

    // 0x1415f4976: add rsi, rax
    rsi = v4064;

    // 0x1415f497d: add r15, rsi
    r15 = v4079;

    // 0x1415f4999: mov rax, rdx
    rax = v3869;

    // 0x1415f4a09: mov r14, qword ptr [rsp + 0x48]
    r14 = v2873;

    // 0x1415f4a4d: btr r15, 0x3f
    r15 = v4318;

    // 0x1415f4a5d: mov rax, qword ptr [rsp + 8]
    rax = v3845;

    // 0x1415f4a87: mov r13, qword ptr [rsp + 0x38]
    r13 = v2816;

    // 0x1415f4a8c: mov rdx, r13
    rdx = v4525;

    // 0x1415f4a8f: xor rdx, rax
    rdx = v4523;

    // 0x1415f4a96: mov rcx, rdx
    rcx = v4536;

    // 0x1415f4a9d: mov rdi, rdx
    rdi = v4536;

    // 0x1415f4aa7: add r8, r11
    r8 = v4511;

    // 0x1415f4abb: mov rdx, r13
    rdx = v4525;

    // 0x1415f4abe: xor rdx, rax
    rdx = v4584;

    // 0x1415f4ac5: mov rcx, rdx
    rcx = v4595;

    // 0x1415f4acc: mov r9, rdx
    r9 = v4595;

    // 0x1415f4af7: mov rdx, r13
    rdx = v4525;

    // 0x1415f4afa: xor rdx, rax
    rdx = v4652;

    // 0x1415f4b01: mov rcx, rdx
    rcx = v4663;

    // 0x1415f4b08: mov r9, rdx
    r9 = v4663;

    // 0x1415f4b26: mov rdx, r13
    rdx = v4525;

    // 0x1415f4b29: xor rdx, rax
    rdx = v4710;

    // 0x1415f4b30: mov rcx, rdx
    rcx = v4721;

    // 0x1415f4b37: mov r10, rdx
    r10 = v4721;

    // 0x1415f4b65: mov r11, qword ptr [rsp + 0x50]
    r11 = v2673;

    // 0x1415f4b6a: mov r9, qword ptr [r11 + 0x50]
    r9 = v2054;

    // 0x1415f4b78: mov rdx, r9
    rdx = v4788;

    // 0x1415f4b7b: mov rbx, r9
    rbx = v4788;

    // 0x1415f4b86: imul rdx, r10
    rdx = t1;

    // 0x1415f4b8a: add rdx, qword ptr [r11 + 0x170]
    rdx = t2;

    // 0x1415f4b91: mov r10, r11
    r10 = v4786;

    // 0x1415f4bae: mov r9, r13
    r9 = v4525;

    // 0x1415f4bb1: xor r9, rax
    r9 = v4848;

    // 0x1415f4bb8: mov rcx, r9
    rcx = v4859;

    // 0x1415f4bbf: mov r11, r9
    r11 = v4859;

    // 0x1415f4bc9: mov rcx, r10
    rcx = v4819;

    // 0x1415f4bcc: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x1415f4bd4: mov r10, qword ptr [rcx + 8]
    r10 = v2048;

    // 0x1415f4be0: mov r10, qword ptr [rcx + 0x30]
    r10 = v2050;

    // 0x1415f4bec: mov r15, qword ptr [rcx + 0x88]
    r15 = v2058;

    // 0x1415f4bfd: mov r10, qword ptr [rsp + 0x18]
    r10 = v3066;

    // 0x1415f4c32: imul rcx, rbx
    rcx = t3;

    // 0x1415f4c40: mov rdi, rcx
    rdi = v4996;

    // 0x1415f4c43: mov r10, rcx
    r10 = v4996;

    // 0x1415f4c46: xor rdi, rdx
    rdi = t4;

    // 0x1415f4c49: imul rdi, rdx
    rdi = t5;

    // 0x1415f4c4d: mov rcx, rdi
    rcx = v5013;

    // 0x1415f4c50: shr rcx, 0x3c
    rcx = t6;

    // 0x1415f4c54: mov rsi, rdi
    rsi = v5013;

    // 0x1415f4c57: shr rsi, 0x20
    rsi = t7;

    // 0x1415f4c5b: shr rsi, cl
    rsi = t8;

    // 0x1415f4c68: mov r9, r10
    r9 = v5004;

    // 0x1415f4c6b: xor r9, r8
    r9 = t9;

    // 0x1415f4c6e: imul r9, r8
    r9 = t10;

    // 0x1415f4c72: mov rcx, r9
    rcx = v5053;

    // 0x1415f4c75: shr rcx, 0x3c
    rcx = t11;

    // 0x1415f4c79: mov r11, r9
    r11 = v5053;

    // 0x1415f4c7c: shr r11, 0x20
    r11 = t12;

    // 0x1415f4c80: shr r11, cl
    r11 = t13;

    // 0x1415f4c83: xor rsi, rdi
    rsi = t14;

    // 0x1415f4c86: imul rsi, rdx
    rsi = t15;

    // 0x1415f4c8a: xor r11, r9
    r11 = t16;

    // 0x1415f4c8d: imul r11, r8
    r11 = t17;

    // 0x1415f4c91: xor r11, rsi
    r11 = t18;

    // 0x1415f4c9e: xor rcx, r11
    rcx = t19;

    // 0x1415f4ca1: mov r11, rcx
    r11 = v5113;

    // 0x1415f4cb6: mov r9, r10
    r9 = v5004;

    // 0x1415f4cb9: mov rdi, r10
    rdi = v5004;

    // 0x1415f4cbc: xor rdi, rdx
    rdi = t20;

    // 0x1415f4cbf: imul rdi, rdx
    rdi = t21;

    // 0x1415f4cc3: mov rcx, rdi
    rcx = v5146;

    // 0x1415f4cc6: shr rcx, 0x3c
    rcx = t22;

    // 0x1415f4cca: mov r8, rdi
    r8 = v5146;

    // 0x1415f4ccd: shr r8, 0x20
    r8 = t23;

    // 0x1415f4cd1: shr r8, cl
    r8 = t24;

    // 0x1415f4cd4: xor r8, rdi
    r8 = t25;

    // 0x1415f4cd7: imul r8, rdx
    r8 = t26;

    // 0x1415f4cdb: xor r8, rsi
    r8 = t27;

    // 0x1415f4ce8: xor rbx, r8
    rbx = t28;

    // 0x1415f4cf3: mov rdi, qword ptr [rsp + 0x28]
    rdi = v2862;

    // 0x1415f4cfa: mov r10, r14
    r10 = v4334;

    // 0x1415f4d0a: sub rdx, rax
    rdx = v5226;

    // 0x1415f4d1c: imul rdx, rcx
    rdx = v5236;

    // 0x1415f4d20: mov rcx, r11
    rcx = v5120;

    // 0x1415f4d23: or rcx, rbx
    rcx = t29;

    // 0x1415f4d26: sete bl
    rbx = t30;

    // 0x1415f4d29: and bl, dil
    rbx = t31;

    // 0x1415f4d36: mov r8, r9
    r8 = v5135;

    // 0x1415f4d39: mov rbp, r9
    rbp = v5135;

    // 0x1415f4d44: xor r8, rdi
    r8 = t32;

    // 0x1415f4d47: imul r8, rdi
    r8 = t33;

    // 0x1415f4d4b: mov rcx, r8
    rcx = v5303;

    // 0x1415f4d4e: shr rcx, 0x3c
    rcx = t34;

    // 0x1415f4d52: mov r11, r8
    r11 = v5303;

    // 0x1415f4d55: shr r11, 0x20
    r11 = t35;

    // 0x1415f4d59: shr r11, cl
    r11 = t36;

    // 0x1415f4d5c: xor r11, r8
    r11 = t37;

    // 0x1415f4d5f: imul r11, rdi
    r11 = t38;

    // 0x1415f4d63: xor r11, rsi
    r11 = t39;

    // 0x1415f4d72: xor rdi, r11
    rdi = t40;

    // 0x1415f4d7d: sete cl
    rcx = t41;

    // 0x1415f4d80: mov r9, rcx
    r9 = v5377;

    // 0x1415f4d8d: mov r8, rbp
    r8 = v5283;

    // 0x1415f4d90: xor r8, rdi
    r8 = t42;

    // 0x1415f4d93: imul r8, rdi
    r8 = t43;

    // 0x1415f4d97: mov rcx, r8
    rcx = v5392;

    // 0x1415f4d9a: shr rcx, 0x3c
    rcx = t44;

    // 0x1415f4d9e: mov r11, r8
    r11 = v5392;

    // 0x1415f4da1: shr r11, 0x20
    r11 = t45;

    // 0x1415f4da5: shr r11, cl
    r11 = t46;

    // 0x1415f4da8: movzx ecx, bl
    rcx = t47;

    // 0x1415f4dab: and r9d, ecx
    r9 = t48;

    // 0x1415f4db3: xor r11, r8
    r11 = t49;

    // 0x1415f4db6: imul r11, rdi
    r11 = t50;

    // 0x1415f4dba: xor r11, rsi
    r11 = t51;

    // 0x1415f4dc5: add rdx, rax
    rdx = v5257;

    // 0x1415f4dc8: mov rax, r11
    rax = v5455;

    // 0x1415f4dcb: sub rax, rdx
    rax = t52;

    // 0x1415f4dd8: add r12, rax
    r12 = t53;

    // 0x1415f4ddb: imul r12, r9
    r12 = t54;

    // 0x1415f4ddf: add r12, rdx
    r12 = t55;

    // 0x1415f4dec: mov rax, r15
    rax = v4929;

    // 0x1415f4def: xor rax, rdi
    rax = t56;

    // 0x1415f4df2: imul rax, rdi
    rax = t57;

    // 0x1415f4df6: mov rcx, rax
    rcx = v5524;

    // 0x1415f4df9: shr rcx, 0x3c
    rcx = t58;

    // 0x1415f4dfd: mov rdx, rax
    rdx = v5524;

    // 0x1415f4e00: shr rdx, 0x20
    rdx = t59;

    // 0x1415f4e04: shr rdx, cl
    rdx = t60;

    // 0x1415f4e07: xor rdx, rax
    rdx = t61;

    // 0x1415f4e14: mov r11, r15
    r11 = v4929;

    // 0x1415f4e17: mov r9, r15
    r9 = v4929;

    // 0x1415f4e1a: xor r11, r8
    r11 = t62;

    // 0x1415f4e1d: imul r11, r8
    r11 = t63;

    // 0x1415f4e21: mov rcx, r11
    rcx = v5573;

    // 0x1415f4e24: shr rcx, 0x3c
    rcx = t64;

    // 0x1415f4e28: mov rax, r11
    rax = v5573;

    // 0x1415f4e2b: shr rax, 0x20
    rax = t65;

    // 0x1415f4e2f: shr rax, cl
    rax = t66;

    // 0x1415f4e32: imul rdx, rdi
    rdx = t67;

    // 0x1415f4e36: xor rax, r11
    rax = t68;

    // 0x1415f4e39: imul rax, r8
    rax = t69;

    // 0x1415f4e3d: xor rdx, rax
    rdx = t70;

    // 0x1415f4e4a: mov r8, r15
    r8 = v4929;

    // 0x1415f4e4d: xor r8, rdi
    r8 = t71;

    // 0x1415f4e50: imul r8, rdi
    r8 = t72;

    // 0x1415f4e54: mov rcx, r8
    rcx = v5635;

    // 0x1415f4e57: shr rcx, 0x3c
    rcx = t73;

    // 0x1415f4e5b: mov r11, r8
    r11 = v5635;

    // 0x1415f4e5e: shr r11, 0x20
    r11 = t74;

    // 0x1415f4e62: shr r11, cl
    r11 = t75;

    // 0x1415f4e6f: xor rcx, rdx
    rcx = t76;

    // 0x1415f4e72: xor r11, r8
    r11 = t77;

    // 0x1415f4e75: imul r11, rdi
    r11 = t78;

    // 0x1415f4e79: xor r11, rax
    r11 = t79;

    // 0x1415f4e86: xor rdx, r11
    rdx = t80;

    // 0x1415f4e8c: mov r8, qword ptr [rsp + 0x30]
    r8 = v2927;

    // 0x1415f4e9e: sub rdi, r12
    rdi = t81;

    // 0x1415f4ea9: imul rdi, rsi
    rdi = v5713;

    // 0x1415f4ead: or rdx, rcx
    rdx = t82;

    // 0x1415f4eb0: sete dl
    rdx = t83;

    // 0x1415f4eb3: and dl, r8b
    rdx = t84;

    // 0x1415f4ec5: mov r11, r9
    r11 = v5564;

    // 0x1415f4ec8: xor r11, r8
    r11 = t85;

    // 0x1415f4ecb: imul r11, r8
    r11 = t86;

    // 0x1415f4ecf: mov rcx, r11
    rcx = v5776;

    // 0x1415f4ed2: shr rcx, 0x3c
    rcx = t87;

    // 0x1415f4ed6: mov rbx, r11
    rbx = v5776;

    // 0x1415f4ed9: shr rbx, 0x20
    rbx = t88;

    // 0x1415f4edd: shr rbx, cl
    rbx = t89;

    // 0x1415f4ee0: xor rbx, r11
    rbx = t90;

    // 0x1415f4ee3: imul rbx, r8
    rbx = t91;

    // 0x1415f4ee7: xor rbx, rax
    rbx = t92;

    // 0x1415f4efa: sete r10b
    r10 = t93;

    // 0x1415f4f08: mov r11, r9
    r11 = v5564;

    // 0x1415f4f0b: xor r11, r8
    r11 = t94;

    // 0x1415f4f0e: imul r11, r8
    r11 = t95;

    // 0x1415f4f12: mov rcx, r11
    rcx = v5853;

    // 0x1415f4f15: shr rcx, 0x3c
    rcx = t96;

    // 0x1415f4f19: mov rbx, r11
    rbx = v5853;

    // 0x1415f4f1c: shr rbx, 0x20
    rbx = t97;

    // 0x1415f4f20: shr rbx, cl
    rbx = t98;

    // 0x1415f4f23: movzx ecx, dl
    rcx = t99;

    // 0x1415f4f26: and r10d, ecx
    r10 = t100;

    // 0x1415f4f2e: xor rbx, r11
    rbx = t101;

    // 0x1415f4f31: imul rbx, r8
    rbx = t102;

    // 0x1415f4f35: xor rbx, rax
    rbx = t103;

    // 0x1415f4f38: sub rbx, r12
    rbx = t104;

    // 0x1415f4f3b: sub rbx, rdi
    rbx = t105;

    // 0x1415f4f48: add rbp, rbx
    rbp = t106;

    // 0x1415f4f55: mov rsi, r13
    rsi = v4525;

    // 0x1415f4f58: mov r8, r13
    r8 = v4525;

    // 0x1415f4f5b: xor r8, rax
    r8 = v5949;

    // 0x1415f4f62: mov rcx, r8
    rcx = v5962;

    // 0x1415f4f69: mov rdx, r8
    rdx = v5962;

    // 0x1415f4f7d: mov rbx, r13
    rbx = v4525;

    // 0x1415f4f80: xor rbx, r11
    rbx = v5991;

    // 0x1415f4f87: mov rcx, rbx
    rcx = v6002;

    // 0x1415f4f8e: mov r13, rbx
    r13 = v6002;

    // 0x1415f4fc0: mov r8, rsi
    r8 = v5951;

    // 0x1415f4fc3: xor r8, rdx
    r8 = v6069;

    // 0x1415f4fca: mov rcx, r8
    rcx = v6080;

    // 0x1415f4fd1: mov r11, r8
    r11 = v6080;

    // 0x1415f4ff2: imul rbp, r10
    rbp = t107;

    // 0x1415f4ff6: mov r9, qword ptr [rsp + 0x20]
    r9 = v2996;

    // 0x1415f4ffe: mov r8, r14
    r8 = v4334;

    // 0x1415f5004: lea r10, [rdi + rbp]
    r10 = t108;

    // 0x1415f5008: add r10, r12
    r10 = t109;

    // 0x1415f5015: sub r11, r10
    r11 = t110;

    // 0x1415f5037: mov rbx, rsi
    rbx = v5951;

    // 0x1415f503a: xor rbx, rdx
    rbx = v6206;

    // 0x1415f5041: mov rcx, rbx
    rcx = v6217;

    // 0x1415f5048: mov r15, rbx
    r15 = v6217;

    // 0x1415f5078: xor rsi, rbx
    rsi = v6283;

    // 0x1415f507f: mov rcx, rsi
    rcx = v6292;

    // 0x1415f5086: mov r14, rsi
    r14 = v6292;

    // 0x1415f509f: mov rax, r14
    rax = v6341;

    // 0x1415f50a2: sub rax, r12
    rax = t111;

    // 0x1415f50a5: sub rax, rdi
    rax = t112;

    // 0x1415f50a8: sub rax, rbp
    rax = t113;

    // 0x1415f50ab: sub rax, r11
    rax = v6366;

    // 0x1415f50b8: add rcx, rax
    rcx = t114;

    // 0x1415f50bb: add r10, qword ptr [rsp + 0x10]
    r10 = t115;

    // 0x1415f50c0: add r10, r11
    r10 = v6392;

    // 0x1415f50c7: mov r9, rdx
    r9 = v6323;

    // 0x1415f50cf: add r10, rcx
    r10 = v6400;

    // 0x1415f50df: mov rcx, qword ptr [rsp + 0xc8]
    rcx = v2790;

    // 0x1415f50e7: mov rdx, qword ptr [rsp + 0x80]
    rdx = v4903;

    // 0x1415f50ef: sub rcx, rdx
    rcx = t116;

    // 0x1415f50f2: add rcx, rax
    rcx = t117;

    // 0x1415f50ff: add rsi, rcx
    rsi = t118;

    // 0x1415f511c: mov rcx, qword ptr [rsp + 0x28]
    rcx = v5426;

    // 0x1415f5121: or rcx, qword ptr [rsp + 0x18]
    rcx = t119;

    // 0x1415f512b: imul rsi, rcx
    rsi = t120;

    // 0x1415f512f: mov rcx, qword ptr [rsp + 0x58]
    rcx = v2803;

    // 0x1415f5134: sub rcx, rdx
    rcx = t121;

    // 0x1415f5137: sub rcx, rsi
    rcx = t122;

    // 0x1415f513a: add rax, rcx
    rax = t123;

    // 0x1415f514a: add r11, rcx
    r11 = t124;

    // 0x1415f514d: imul rax, qword ptr [rsp + 8]
    rax = v6533;

    // 0x1415f5153: lea rdi, [rsi + rax]
    rdi = t125;

    // 0x1415f5157: neg rdi
    rdi = t126;

    // 0x1415f515a: mov rcx, rdi
    rcx = v6564;

    // 0x1415f515d: mov r15, qword ptr [rsp + 0x68]
    r15 = v5887;

    // 0x1415f5162: imul rcx, r15
    rcx = t127;

    // 0x1415f5166: sub r11, rax
    r11 = t128;

    // 0x1415f5169: sub r11, rcx
    r11 = t129;

    // 0x1415f5176: add rbx, r11
    rbx = t130;

    // 0x1415f5179: add rsi, rdx
    rsi = t131;

    // 0x1415f517c: add rsi, rax
    rsi = t132;

    // 0x1415f517f: sub rdi, rcx
    rdi = t133;

    // 0x1415f5182: add rsi, rcx
    rsi = t134;

    // 0x1415f5185: mov r12, qword ptr [rsp + 0x70]
    r12 = v6173;

    // 0x1415f518e: sub rdi, rbx
    rdi = v6622;

    // 0x1415f5191: add rsi, rbx
    rsi = v6630;

    // 0x1415f5198: add rsi, rdi
    rsi = v6652;

    // 0x1415f51a1: mov r9, qword ptr [rsp + 0x78]
    r9 = v5564;

    // 0x1415f51a6: mov edx, r9d
    rdx = t135;

    // 0x1415f51a9: and edx, r11d
    rdx = t136;

    // 0x1415f51b1: mov ecx, r9d
    rcx = t137;

    // 0x1415f51b4: and ecx, eax
    rcx = t138;

    // 0x1415f51b6: add ecx, ecx
    rcx = t139;

    // 0x1415f51b8: add eax, r9d
    rax = t140;

    // 0x1415f51bb: and eax, r11d
    rax = t141;

    // 0x1415f51be: neg ecx
    rcx = t142;

    // 0x1415f51c0: lea ebp, [r9 + rcx]
    rbp = t143;

    // 0x1415f51c4: add ebp, 0x261e0c
    rbp = t144;

    // 0x1415f51ca: and ebp, r11d
    rbp = t145;

    // 0x1415f51cd: mov rdi, r9
    rdi = v6674;

    // 0x1415f51d0: shr rdi, 0x19
    rdi = t146;

    // 0x1415f51d4: mov r8d, edi
    r8 = t147;

    // 0x1415f51d7: and r8d, r11d
    r8 = t148;

    // 0x1415f51da: mov r13, r9
    r13 = v6674;

    // 0x1415f51dd: shr r13, 0x18
    r13 = t149;

    // 0x1415f51e1: and r13d, 0x934e06
    r13 = t150;

    // 0x1415f51ec: seta bl
    rbx = t151;

    // 0x1415f51f1: adc edi, 0x49a703
    rdi = t152;

    // 0x1415f51f7: mov eax, edi
    rax = t152;

    // 0x1415f51f9: sub eax, r13d
    rax = t153;

    // 0x1415f51fc: sub eax, ebx
    rax = t154;

    // 0x1415f51fe: mov edx, eax
    rdx = t154;

    // 0x1415f5200: shl rax, 0x19
    rax = t155;

    // 0x1415f5204: or rbp, rax
    rbp = t156;

    // 0x1415f5207: and edx, r11d
    rdx = t157;

    // 0x1415f520a: and edi, r11d
    rdi = t158;

    // 0x1415f520d: mov r11, r9
    r11 = v6674;

    // 0x1415f5210: shr r11, 0x32
    r11 = t159;

    // 0x1415f5214: mov rax, r9
    rax = v6674;

    // 0x1415f5217: shr rax, 0x31
    rax = t160;

    // 0x1415f521b: and eax, 0x2474
    rax = t161;

    // 0x1415f5224: seta cl
    rcx = t162;

    // 0x1415f5227: or r13d, ebx
    r13 = t163;

    // 0x1415f522a: neg r13d
    r13 = t164;

    // 0x1415f5236: sete dl
    rdx = t165;

    // 0x1415f5239: and edx, ebx
    rdx = t166;

    // 0x1415f523b: or edx, ecx
    rdx = t167;

    // 0x1415f523d: or edx, eax
    rdx = t168;

    // 0x1415f5242: adc r11w, 0
    r11 = t169;

    // 0x1415f5247: sub r11d, edx
    r11 = t170;

    // 0x1415f5254: and rbp, rax
    rbp = t171;

    // 0x1415f5257: add r11d, 0x123a
    r11 = t172;

    // 0x1415f525e: shl r11, 0x32
    r11 = t173;

    // 0x1415f5262: or rbp, r11
    rbp = t174;

    // 0x1415f5265: mov rax, qword ptr [rsp + 0x88]
    rax = v5359;

    // 0x1415f526d: or rax, qword ptr [rsp + 0x90]
    rax = t175;

    // 0x1415f5275: mov rdi, qword ptr [rsp + 0x48]
    rdi = v2873;

    // 0x1415f527e: mov r13, qword ptr [rsp + 8]
    r13 = v5721;

    // 0x1415f5283: mov rbx, r13
    rbx = v7050;

    // 0x1415f5286: or rbx, r12
    rbx = v7052;

    // 0x1415f5289: or rbx, r15
    rbx = t176;

    // 0x1415f528c: mov r8b, byte ptr [rsp + 7]
    r8 = t177;

    // 0x1415f5294: or rax, qword ptr [rsp + 0xa0]
    rax = t178;

    // 0x1415f52a6: lea rax, [rax + r10 + 0x5daf1]
    rax = t179;

    // 0x1415f52b3: mov r10, qword ptr [rsp + 0x50]
    r10 = v2673;

    // 0x1415f52bf: setne dl
    rdx = t180;

    // 0x1415f52c2: or dl, r8b
    rdx = t180;

    // 0x1415f52c5: and dl, cl
    rdx = t181;

    // 0x1415f52c7: mov rax, qword ptr [rsp + 0x60]
    rax = v6323;

    // 0x1415f52cc: or rbx, rax
    rbx = v7061;

    // 0x1415f52cf: movzx ecx, dl
    rcx = t182;

    // 0x1415f52d2: or rbx, rcx
    rbx = t183;

    // 0x1415f52d5: mov rcx, qword ptr [rsp + 0xb8]
    rcx = v4916;

    // 0x1415f52dd: sub rcx, rbp
    rcx = t184;

    // 0x1415f52e0: imul rcx, rbx
    rcx = t185;

    // 0x1415f52e4: add rcx, rbp
    rcx = t186;

    // 0x1415f52f8: imul rcx, qword ptr [rsp + 0xb0]
    rcx = t187;

    // 0x1415f5301: imul rcx, rbx
    rcx = t188;

    // 0x1415f5305: mov r11, qword ptr [rsp + 0x98]
    r11 = v5135;

    // 0x1415f530d: add rcx, r11
    rcx = t189;

    // 0x1415f5314: sub r9, rbp
    r9 = t190;

    // 0x1415f5317: imul r9, rbx
    r9 = t191;

    // 0x1415f531b: add r9, rbp
    r9 = t192;

    // 0x1415f5332: mov rsi, qword ptr [rsp + 0x38]
    rsi = v2816;

    // 0x1415f5337: sub rcx, rsi
    rcx = v7263;

    // 0x1415f5347: imul rdx, qword ptr [rsp + 0x30]
    rdx = t193;

    // 0x1415f534d: add rsi, rdx
    rsi = v7290;

    // 0x1415f5350: mov r8, qword ptr [rsp + 0xd0]
    r8 = v3727;

    // 0x1415f5358: sub r8, rsi
    r8 = t194;

    // 0x1415f535b: imul r8, r13
    r8 = v7304;

    // 0x1415f535f: add rsi, r8
    rsi = t195;

    // 0x1415f5362: add r8, rdx
    r8 = t196;

    // 0x1415f5365: neg r8
    r8 = t197;

    // 0x1415f5368: mov rcx, r8
    rcx = v7332;

    // 0x1415f536b: imul rcx, r15
    rcx = t198;

    // 0x1415f536f: mov rdx, qword ptr [rsp + 0x40]
    rdx = v4465;

    // 0x1415f5374: sub rdx, rsi
    rdx = t199;

    // 0x1415f5377: add rsi, rcx
    rsi = t200;

    // 0x1415f537a: sub rdx, rcx
    rdx = t201;

    // 0x1415f537d: sub r8, rcx
    r8 = t202;

    // 0x1415f5380: mov rbp, r12
    rbp = v6638;

    // 0x1415f5387: add rsi, rdx
    rsi = v7356;

    // 0x1415f538a: sub r8, rdx
    r8 = v7372;

    // 0x1415f5391: add r8, rsi
    r8 = v7386;

    // 0x1415f539b: imul rbx, qword ptr [rsp + 0xc0]
    rbx = t203;

    // 0x1415f53a4: add rbx, r11
    rbx = t204;

    // 0x1415f53b8: mov rsi, qword ptr [rsp + 0x10]
    rsi = v4890;

    // 0x1415f53c7: mov r11, rax
    r11 = v7139;

    // 0x1415f53d4: add rdx, rcx
    rdx = v7474;

    // 0x1415f53d7: mov r12, r10
    r12 = v7099;

    // 0x1415f5410: add rcx, qword ptr [rsp + 0xa8]
    rcx = t205;

    // 0x1415f5429: mov r10, qword ptr [rsp + 0x18]
    r10 = v5244;

    // 0x1415f542e: imul rcx, r10
    rcx = v7552;

    // 0x1415f543c: imul r10, rdx
    r10 = v7560;

    // 0x1415f544d: imul rdx, qword ptr [rsp + 0x28]
    rdx = t206;

    // 0x1415f5453: sub r10, rdx
    r10 = t207;

    // 0x1415f5460: add rsi, r10
    rsi = t208;

    // 0x1415f5463: imul rsi, r13
    rsi = v7590;

    // 0x1415f5467: sub r10, rsi
    r10 = t209;

    // 0x1415f5474: add r8, r10
    r8 = t210;

    // 0x1415f5477: imul r8, r15
    r8 = t211;

    // 0x1415f547b: sub r10, r8
    r10 = t212;

    // 0x1415f5488: add r9, r10
    r9 = t213;

    // 0x1415f548f: sub r10, r9
    r10 = v7624;

    // 0x1415f549c: add r10, rax
    r10 = t214;

    // 0x1415f54a8: add rcx, rdx
    rcx = t215;

    // 0x1415f54ab: add rcx, rsi
    rcx = t216;

    // 0x1415f54ae: add rcx, r8
    rcx = t217;

    // 0x1415f54b1: add rcx, r9
    rcx = v7692;

    // 0x1415f54b4: add rcx, r10
    rcx = v7700;

    // 0x1415f54c1: add rdx, rcx
    rdx = t218;

    // 0x1415f54c4: add rdx, qword ptr [rsp + 0x20]
    rdx = t219;

    // 0x1415f54d0: pop rbp
    rbp = v2057;

    // 0x1403f36c9: mov rsp, r12
    rsp = v7484;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6664;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7173;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7211;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7242;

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
    rax = v7406;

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
    rdx = v7429;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f36d9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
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
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x1404289f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141effe16: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141effe27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415f4598: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415f45a8: mov qword ptr [rsp + 0xc8], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v2790;

    // 0x1415f45b8: mov qword ptr [rsp + 0x58], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2803;

    // 0x1415f45e4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4fa2a62c452f3827;

    // 0x1415f45e7: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed5f = 0x0;

    // 0x1415f45f9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4fa2a62c452f3828;

    // 0x1415f462a: mov qword ptr [rsp + 0x28], r10
    *(uint64_t*)0x7fff001fed80 = v2862;

    // 0x1415f463b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x14f6bc72bc8508ea;

    // 0x1415f4641: mov qword ptr [rsp + 0x30], rdx
    *(uint64_t*)0x7fff001fed88 = v2927;

    // 0x1415f4676: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde3c8a7216d26a76;

    // 0x1415f467f: mov qword ptr [rsp + 0x20], rdx
    *(uint64_t*)0x7fff001fed78 = v2996;

    // 0x1415f46b1: mov qword ptr [rsp + 0x18], rbx
    *(uint64_t*)0x7fff001fed70 = v3066;

    // 0x1415f46c0: mov qword ptr [rsp + 0x48], r8
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x79;
    *(uint8_t*)0x7fff001feda5 = 0x9f;
    *(uint8_t*)0x7fff001feda4 = 0x76;
    *(uint8_t*)0x7fff001feda3 = 0x95;
    *(uint8_t*)0x7fff001feda2 = 0xe;
    *(uint8_t*)0x7fff001feda1 = 0x59;
    *(uint64_t*)0x7fff001feda0 = v2873;

    // 0x1415f46ef: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fed68 = v3144;

    // 0x1415f46f9: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1415f46fe: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2816;

    // 0x1415f4733: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed60 = v3236;

    // 0x1415f478c: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f4794: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f47ba: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f47c1: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f480d: cmp qword ptr [rsp + 8], r14
    *(bytes<0>*)<sym> = v3236;

    // 0x1415f4816: cmp r10, r14
    *(bytes<0>*)<sym> = v3280;

    // 0x1415f4837: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f4866: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fee2f = 0x51;
    *(uint8_t*)0x7fff001fee2e = 0x5a;
    *(uint8_t*)0x7fff001fee2d = 0x8;
    *(uint8_t*)0x7fff001fee2c = 0xd0;
    *(uint8_t*)0x7fff001fee2b = 0x96;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xa3;
    *(uint64_t*)0x7fff001fee28 = v3727;

    // 0x1415f48a6: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001fed98 = v3800;

    // 0x1415f48cd: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed60 = v3845;

    // 0x1415f4935: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f493c: cmp eax, edi
    *(bytes<0>*)<sym> = 0x1f717f;

    // 0x1415f49a2: cmp qword ptr [rsp + 0x40], r9
    *(bytes<0>*)<sym> = v3800;

    // 0x1415f49aa: cmp rdx, r9
    *(bytes<0>*)<sym> = v3869;

    // 0x1415f49c5: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f49d7: cmp edi, ebp
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f49df: cmp ebp, r13d
    *(bytes<0>*)<sym> = 0x19fa8e;

    // 0x1415f4a1d: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xffe072a4;

    // 0x1415f4a31: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f4a3d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f4a55: mov qword ptr [rsp + 0x40], r15
    *(uint8_t*)0x7fff001fed9f = 0xfe;
    *(uint8_t*)0x7fff001fed9e = 0x35;
    *(uint8_t*)0x7fff001fed9d = 0x73;
    *(uint8_t*)0x7fff001fed9c = 0x3f;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0xdf;
    *(uint8_t*)0x7fff001fed99 = 0x71;
    *(uint64_t*)0x7fff001fed98 = v4465;

    // 0x1415f4b7e: mov qword ptr [rsp + 0xb0], r9
    *(uint8_t*)0x7fff001fee0f = t304;
    *(uint8_t*)0x7fff001fee0e = t305;
    *(uint8_t*)0x7fff001fee0d = t306;
    *(uint8_t*)0x7fff001fee0c = t307;
    *(uint8_t*)0x7fff001fee0b = t308;
    *(uint8_t*)0x7fff001fee0a = t309;
    *(uint8_t*)0x7fff001fee09 = t310;
    *(uint64_t*)0x7fff001fee08 = v4788;

    // 0x1415f4b94: mov qword ptr [rsp + 0xc0], rdx
    *(uint8_t*)0x7fff001fee1f = t311;
    *(uint8_t*)0x7fff001fee1e = t312;
    *(uint8_t*)0x7fff001fee1d = t313;
    *(uint8_t*)0x7fff001fee1c = t314;
    *(uint8_t*)0x7fff001fee1b = t315;
    *(uint8_t*)0x7fff001fee1a = t316;
    *(uint8_t*)0x7fff001fee19 = t317;
    *(uint64_t*)0x7fff001fee18 = v4811;

    // 0x1415f4bcf: mov qword ptr [rsp + 0x10], r10
    *(uint8_t*)0x7fff001fed6f = 0xfa;
    *(uint8_t*)0x7fff001fed6e = 0x34;
    *(uint8_t*)0x7fff001fed6d = 0xf2;
    *(uint8_t*)0x7fff001fed6c = 0xc;
    *(uint8_t*)0x7fff001fed6b = 0x6f;
    *(uint8_t*)0x7fff001fed6a = 0x8;
    *(uint8_t*)0x7fff001fed69 = 0x2f;
    *(uint64_t*)0x7fff001fed68 = v4890;

    // 0x1415f4bd8: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001feddf = t318;
    *(uint8_t*)0x7fff001fedde = t319;
    *(uint8_t*)0x7fff001feddd = t320;
    *(uint8_t*)0x7fff001feddc = t321;
    *(uint8_t*)0x7fff001feddb = t322;
    *(uint8_t*)0x7fff001fedda = t323;
    *(uint8_t*)0x7fff001fedd9 = t324;
    *(uint64_t*)0x7fff001fedd8 = v4903;

    // 0x1415f4be4: mov qword ptr [rsp + 0xb8], r10
    *(uint8_t*)0x7fff001fee17 = t325;
    *(uint8_t*)0x7fff001fee16 = t326;
    *(uint8_t*)0x7fff001fee15 = t327;
    *(uint8_t*)0x7fff001fee14 = t328;
    *(uint8_t*)0x7fff001fee13 = t329;
    *(uint8_t*)0x7fff001fee12 = t330;
    *(uint8_t*)0x7fff001fee11 = t331;
    *(uint64_t*)0x7fff001fee10 = v4916;

    // 0x1415f4c02: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v4565;

    // 0x1415f4c1c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd9871e3c00cbc28;

    // 0x1415f4ca4: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fedff = t332;
    *(uint8_t*)0x7fff001fedfe = t333;
    *(uint8_t*)0x7fff001fedfd = t334;
    *(uint8_t*)0x7fff001fedfc = t335;
    *(uint8_t*)0x7fff001fedfb = t336;
    *(uint8_t*)0x7fff001fedfa = t337;
    *(uint8_t*)0x7fff001fedf9 = t338;
    *(uint64_t*)0x7fff001fedf8 = v5113;

    // 0x1415f4ceb: mov qword ptr [rsp + 0x90], rbx
    *(uint8_t*)0x7fff001fedef = t339;
    *(uint8_t*)0x7fff001fedee = t340;
    *(uint8_t*)0x7fff001feded = t341;
    *(uint8_t*)0x7fff001fedec = t342;
    *(uint8_t*)0x7fff001fedeb = t343;
    *(uint8_t*)0x7fff001fedea = t344;
    *(uint8_t*)0x7fff001fede9 = t345;
    *(uint64_t*)0x7fff001fede8 = v5195;

    // 0x1415f4d17: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5244;

    // 0x1415f4d3c: mov qword ptr [rsp + 0x98], r9
    *(uint8_t*)0x7fff001fedf7 = t346;
    *(uint8_t*)0x7fff001fedf6 = t347;
    *(uint8_t*)0x7fff001fedf5 = t348;
    *(uint8_t*)0x7fff001fedf4 = t349;
    *(uint8_t*)0x7fff001fedf3 = t350;
    *(uint8_t*)0x7fff001fedf2 = t351;
    *(uint8_t*)0x7fff001fedf1 = t352;
    *(uint64_t*)0x7fff001fedf0 = v5135;

    // 0x1415f4d75: mov qword ptr [rsp + 0x88], rdi
    *(uint8_t*)0x7fff001fede7 = t353;
    *(uint8_t*)0x7fff001fede6 = t354;
    *(uint8_t*)0x7fff001fede5 = t355;
    *(uint8_t*)0x7fff001fede4 = t356;
    *(uint8_t*)0x7fff001fede3 = t357;
    *(uint8_t*)0x7fff001fede2 = t358;
    *(uint8_t*)0x7fff001fede1 = t359;
    *(uint64_t*)0x7fff001fede0 = v5359;

    // 0x1415f4da8: movzx ecx, bl
    *(bytes<0>*)<sym> = t360;
    *(bytes<0>*)<sym> = t361;

    // 0x1415f4dab: and r9d, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x1415f4dae: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fed87 = t363;
    *(uint8_t*)0x7fff001fed86 = t364;
    *(uint8_t*)0x7fff001fed85 = t365;
    *(uint8_t*)0x7fff001fed84 = t366;
    *(uint8_t*)0x7fff001fed83 = t367;
    *(uint8_t*)0x7fff001fed82 = t368;
    *(uint8_t*)0x7fff001fed81 = t369;
    *(uint64_t*)0x7fff001fed80 = v5426;

    // 0x1415f4dbd: mov qword ptr [rsp + 0xa8], r11
    *(uint8_t*)0x7fff001fee07 = t370;
    *(uint8_t*)0x7fff001fee06 = t371;
    *(uint8_t*)0x7fff001fee05 = t372;
    *(uint8_t*)0x7fff001fee04 = t373;
    *(uint8_t*)0x7fff001fee03 = t374;
    *(uint8_t*)0x7fff001fee02 = t375;
    *(uint8_t*)0x7fff001fee01 = t376;
    *(uint64_t*)0x7fff001fee00 = v5455;

    // 0x1415f4ea4: mov qword ptr [rsp + 8], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5721;

    // 0x1415f4ec0: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v5564;

    // 0x1415f4ef7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x1415f4f23: movzx ecx, dl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x1415f4f26: and r10d, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x1415f4f29: mov qword ptr [rsp + 0x68], r10
    *(uint8_t*)0x7fff001fedc7 = t388;
    *(uint8_t*)0x7fff001fedc6 = t389;
    *(uint8_t*)0x7fff001fedc5 = t390;
    *(uint8_t*)0x7fff001fedc4 = t391;
    *(uint8_t*)0x7fff001fedc3 = t392;
    *(uint8_t*)0x7fff001fedc2 = t393;
    *(uint8_t*)0x7fff001fedc1 = t394;
    *(uint64_t*)0x7fff001fedc0 = v5887;

    // 0x1415f501b: mov qword ptr [rsp + 0x70], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6173;

    // 0x1415f5068: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfc349c3e039b0023;

    // 0x1415f50ca: mov qword ptr [rsp + 0x60], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6323;

    // 0x1415f5126: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fed8f = t395;
    *(uint8_t*)0x7fff001fed8e = t396;
    *(uint8_t*)0x7fff001fed8d = t397;
    *(uint8_t*)0x7fff001fed8c = t398;
    *(uint8_t*)0x7fff001fed8b = t399;
    *(uint8_t*)0x7fff001fed8a = t400;
    *(uint8_t*)0x7fff001fed89 = t401;
    *(uint64_t*)0x7fff001fed88 = v6493;

    // 0x1415f51a6: mov edx, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x1415f51a9: and edx, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x1415f51b1: mov ecx, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x1415f51b4: and ecx, eax
    *(bytes<0>*)<sym> = t404;

    // 0x1415f51b6: add ecx, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x1415f51b8: add eax, r9d
    *(bytes<0>*)<sym> = t406;

    // 0x1415f51bb: and eax, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x1415f51be: neg ecx
    *(bytes<0>*)<sym> = t408;

    // 0x1415f51c0: lea ebp, [r9 + rcx]
    *(bytes<0>*)<sym> = t409;

    // 0x1415f51c4: add ebp, 0x261e0c
    *(bytes<0>*)<sym> = t410;

    // 0x1415f51ca: and ebp, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x1415f51d4: mov r8d, edi
    *(bytes<0>*)<sym> = t412;

    // 0x1415f51d7: and r8d, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x1415f51e1: and r13d, 0x934e06
    *(bytes<0>*)<sym> = t414;

    // 0x1415f51ea: cmp ebp, eax
    *(bytes<0>*)<sym> = t415;

    // 0x1415f51ef: cmp eax, edx
    *(bytes<0>*)<sym> = t416;

    // 0x1415f51f1: adc edi, 0x49a703
    *(bytes<0>*)<sym> = t417;

    // 0x1415f51f9: sub eax, r13d
    *(bytes<0>*)<sym> = t418;

    // 0x1415f51fc: sub eax, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x1415f5207: and edx, r11d
    *(bytes<0>*)<sym> = t420;

    // 0x1415f520a: and edi, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x1415f521b: and eax, 0x2474
    *(bytes<0>*)<sym> = t422;

    // 0x1415f5222: cmp edx, edi
    *(bytes<0>*)<sym> = t423;

    // 0x1415f5227: or r13d, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x1415f522a: neg r13d
    *(bytes<0>*)<sym> = t425;

    // 0x1415f522f: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t426;

    // 0x1415f5239: and edx, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x1415f523b: or edx, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x1415f523d: or edx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x1415f523f: cmp edi, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x1415f5247: sub r11d, edx
    *(bytes<0>*)<sym> = t431;

    // 0x1415f5257: add r11d, 0x123a
    *(bytes<0>*)<sym> = t432;

    // 0x1415f52ae: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed7f = t433;
    *(uint8_t*)0x7fff001fed7e = t434;
    *(uint8_t*)0x7fff001fed7d = t435;
    *(uint8_t*)0x7fff001fed7c = t436;
    *(uint8_t*)0x7fff001fed7b = t437;
    *(uint8_t*)0x7fff001fed7a = t438;
    *(uint8_t*)0x7fff001fed79 = t439;
    *(uint64_t*)0x7fff001fed78 = v7086;

    // 0x1415f52b8: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v7086;

    // 0x1415f52bb: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v6664;

    // 0x1415f52cf: movzx ecx, dl
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x1415f52e7: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v7173;

    // 0x1415f5310: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v7211;

    // 0x1415f531e: mov qword ptr [r10 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
    *(uint64_t*)0x7fff001feec8 = v7242;

    // 0x1415f5394: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v7406;

    // 0x1415f53a7: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t477;
    *(uint8_t*)0x7fff001fefb6 = t478;
    *(uint8_t*)0x7fff001fefb5 = t479;
    *(uint8_t*)0x7fff001fefb4 = t480;
    *(uint8_t*)0x7fff001fefb3 = t481;
    *(uint8_t*)0x7fff001fefb2 = t482;
    *(uint8_t*)0x7fff001fefb1 = t483;
    *(uint64_t*)0x7fff001fefb0 = v7429;

    // 0x1415f53da: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0xd6;
    *(uint8_t*)0x7fff001fefdd = 0xbc;
    *(uint8_t*)0x7fff001fefdc = 0x78;
    *(uint8_t*)0x7fff001fefdb = 0xae;
    *(uint8_t*)0x7fff001fefda = 0x58;
    *(uint8_t*)0x7fff001fefd9 = 0x2d;
    *(uint64_t*)0x7fff001fefd8 = v7476;

    // 0x1415f53eb: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x89;
    *(uint8_t*)0x7fff001fefe6 = 0x57;
    *(uint8_t*)0x7fff001fefe5 = 0x9;
    *(uint8_t*)0x7fff001fefe4 = 0xce;
    *(uint8_t*)0x7fff001fefe3 = 0x28;
    *(uint8_t*)0x7fff001fefe2 = 0xeb;
    *(uint8_t*)0x7fff001fefe1 = 0xc2;
    *(uint64_t*)0x7fff001fefe0 = v7497;

    // 0x1415f53fc: mov qword ptr [r10 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xac;
    *(uint8_t*)0x7fff001fefee = 0x7f;
    *(uint8_t*)0x7fff001fefed = 0x1d;
    *(uint8_t*)0x7fff001fefec = 0x10;
    *(uint8_t*)0x7fff001fefeb = 0x2b;
    *(uint8_t*)0x7fff001fefea = 0x53;
    *(uint8_t*)0x7fff001fefe9 = 0x15;
    *(uint64_t*)0x7fff001fefe8 = v7510;

    // 0x1415f5418: mov qword ptr [r10 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t484;
    *(uint8_t*)0x7fff001feff6 = t485;
    *(uint8_t*)0x7fff001feff5 = t486;
    *(uint8_t*)0x7fff001feff4 = t487;
    *(uint8_t*)0x7fff001feff3 = t488;
    *(uint8_t*)0x7fff001feff2 = t489;
    *(uint8_t*)0x7fff001feff1 = t490;
    *(uint64_t*)0x7fff001feff0 = v7533;

    // 0x1403f36cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1403f36d1;

    // 0x1403f36d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1403f36dd;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t491;
    *(uint8_t*)0x515a08d09627a36c = t491;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t492;
    *(uint8_t*)0x515a08d09627a36c = t492;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t493;
    *(uint8_t*)0x515a08d09627a36c = t493;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t494;
    *(uint8_t*)0x515a08d09627a36c = t494;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t495;
    *(uint8_t*)0x515a08d09627a36c = t495;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t496;
    *(uint8_t*)0x515a08d09627a36c = t496;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t497;
    *(uint8_t*)0x515a08d09627a36c = t497;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t498;
    *(uint8_t*)0x515a08d09627a36c = t498;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t499;
    *(uint8_t*)0x515a08d09627a36c = t499;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t500;
    *(uint8_t*)0x515a08d09627a36c = t500;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t501;
    *(uint8_t*)0x515a08d09627a36c = t501;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t502;
    *(uint8_t*)0x515a08d09627a36c = t502;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t503;
    *(uint8_t*)0x515a08d09627a36c = t503;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t504;
    *(uint8_t*)0x515a08d09627a36c = t504;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t505;
    *(uint8_t*)0x515a08d09627a36c = t505;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t506;
    *(uint8_t*)0x515a08d09627a36c = t506;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t507;
    *(uint8_t*)0x515a08d09627a36c = t507;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t508;
    *(uint8_t*)0x515a08d09627a36c = t508;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t509;
    *(uint8_t*)0x515a08d09627a36c = t509;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t510;
    *(uint8_t*)0x515a08d09627a36c = t510;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t511;
    *(uint8_t*)0x515a08d09627a36c = t511;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t512;
    *(uint8_t*)0x515a08d09627a36c = t512;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t513;
    *(uint8_t*)0x515a08d09627a36c = t513;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t514;
    *(uint8_t*)0x515a08d09627a36c = t514;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t515;
    *(uint8_t*)0x515a08d09627a36c = t515;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t516;
    *(uint8_t*)0x515a08d09627a36c = t516;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t517;
    *(uint8_t*)0x515a08d09627a36c = t517;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t518;
    *(uint8_t*)0x515a08d09627a36c = t518;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t519;
    *(uint8_t*)0x515a08d09627a36c = t519;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t520;
    *(uint8_t*)0x515a08d09627a36c = t520;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t521;
    *(uint8_t*)0x515a08d09627a36c = t521;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t522;
    *(uint8_t*)0x515a08d09627a36c = t522;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t523;
    *(uint8_t*)0x515a08d09627a36c = t523;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t524;
    *(uint8_t*)0x515a08d09627a36c = t524;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t525;
    *(uint8_t*)0x515a08d09627a36c = t525;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t526;
    *(uint8_t*)0x515a08d09627a36c = t526;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t527;
    *(uint8_t*)0x515a08d09627a36c = t527;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t528;
    *(uint8_t*)0x515a08d09627a36c = t528;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t529;
    *(uint8_t*)0x515a08d09627a36c = t529;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t530;
    *(uint8_t*)0x515a08d09627a36c = t530;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t531;
    *(uint8_t*)0x515a08d09627a36c = t531;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t532;
    *(uint8_t*)0x515a08d09627a36c = t532;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t533;
    *(uint8_t*)0x515a08d09627a36c = t533;
```
