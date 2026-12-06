# Devirtualized pseudocode — chain bdll_1803b2104

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2104` |
| seed | `0xc0bfdd1c254ea6d6` |
| insns_emulated | `2144` |
| expected_insns | `2083` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803dccc7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1856 |
| raw mem_writes | 2468 |
| stmts after lifting | 4324 |
| constant-only writes before fold | 2728 |
| constant-only writes after fold  | 2728 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 1271 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff360
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2994 - v2833)
    t2 = (v3634 + v3625)
    t3 = (v3642 - v3530)
    t4 = (v3666 + v3658)
    t5 = (v3780 + v2807)
    t6 = (v4111 - v2833)
    t7 = (v6285 * v6287)
    t8 = (v6277 ^ v6287)
    t9 = (v6468 - v6466)
   t10 = (v6494 + v6466)
   t11 = (v6530 ^ v3085)
   t12 = (v6538 - v6545)
   t13 = (v6561 * v6545)
   t14 = -(v6589)
   t15 = (v6611 + v6601)
   t16 = (v6688 + v6680)
   t17 = (v6741 - v6751)
   t18 = (v6753 + v6725)
   t19 = (v6769 + v6761)
   t20 = (v6783 * v6751)
   t21 = (v6789 - v6751)
   t22 = (v6919 - v6917)
   t23 = (v6929 + v6917)
   t24 = (v6952 * v6954)
   t25 = zext<?>(v7489)
   t26 = (v7492 - v7490)
   t27 = -(v7506)
   t28 = (v7146 - v7506)
   t29 = (v7544 + v7552)
   t30 = zext<?>(v8229)
   t31 = zext<?>(v8560)
   t32 = zext<?>(v8621)
   t33 = zext<?>(v8682)
   t34 = zext<?>(v8713)
   t35 = zext<?>(v8834)
   t36 = concat(v8241, v8242, v8243, v8244, v8245, v8246, v8247, v8248)
   t37 = (v9953 ^ v9949)
   t38 = (v9955 * v9949)
   t39 = (v9966 >> 0x3c)
   t40 = (v9975 >> 0x20)
   t41 = (v9977 >> (zext<64>(extract<7:0>(v9968)) & 0x3f))
   t42 = (v9984 ^ v9962)
   t43 = (v10010 * v9949)
   t44 = (v10023 ^ v10021)
   t45 = (v10027 * v10021)
   t46 = (v10038 >> 0x3c)
   t47 = (v10047 >> 0x20)
   t48 = (v10049 >> (zext<64>(extract<7:0>(v10040)) & 0x3f))
   t49 = (v10056 ^ v10034)
   t50 = (v9951 ^ v10072)
   t51 = (v10074 * v10072)
   t52 = (v10085 >> 0x3c)
   t53 = (v10094 >> 0x20)
   t54 = (v10096 >> (zext<64>(extract<7:0>(v10087)) & 0x3f))
   t55 = (v10070 * v10021)
   t56 = (v10103 ^ v10081)
   t57 = (v10114 * v10072)
   t58 = (v10121 ^ v10017)
   t59 = (v10134 ^ v10132)
   t60 = (v10136 * v10132)
   t61 = (v10147 >> 0x3c)
   t62 = (v10156 >> 0x20)
   t63 = (v10158 >> (zext<64>(extract<7:0>(v10149)) & 0x3f))
   t64 = (v10172 ^ v10125)
   t65 = (v10165 ^ v10143)
   t66 = (v10181 * v10132)
   t67 = (v10188 ^ v10017)
   t68 = (v10199 ^ v10192)
   t69 = (v10110 ^ v10017)
   t70 = (v10269 + v10251)
   t71 = (v10201 | v10174)
   t72 = concat(0x0, ((v10291 == 1) ? 0x1 : 0x0))
   t73 = (v10297 ^ v10295)
   t74 = (v10299 * v10295)
   t75 = (v10310 >> 0x3c)
   t76 = (v10319 >> 0x20)
   t77 = (v10321 >> (zext<64>(extract<7:0>(v10312)) & 0x3f))
   t78 = (v10328 ^ v10306)
   t79 = (v10335 * v10295)
   t80 = (v10342 ^ v10017)
   t81 = concat(0x0, ((v10368 == 1) ? 0x1 : 0x0))
   t82 = (v10376 ^ v10374)
   t83 = (v10378 * v10374)
   t84 = (v10389 >> 0x3c)
   t85 = (v10398 >> 0x20)
   t86 = (v10400 >> (zext<64>(extract<7:0>(v10391)) & 0x3f))
   t87 = zext<?>(v10414)
   t88 = (v10407 ^ v10385)
   t89 = (v10433 * v10374)
   t90 = (v10446 ^ v10444)
   t91 = (v10448 * v10444)
   t92 = (v10459 >> 0x3c)
   t93 = (v10468 >> 0x20)
   t94 = (v10470 >> (zext<64>(extract<7:0>(v10461)) & 0x3f))
   t95 = (v10477 ^ v10455)
   t96 = (v10484 * v10444)
   t97 = (v10271 * v10415)
   t98 = (v10545 - v10495)
   t99 = (v10440 ^ v10491)
  t100 = concat(0x0, ((v10581 == 1) ? 0x1 : 0x0))
  t101 = (v10594 ^ v10592)
  t102 = (v10596 * v10592)
  t103 = (v10607 >> 0x3c)
  t104 = (v10616 >> 0x20)
  t105 = (v10618 >> (zext<64>(extract<7:0>(v10609)) & 0x3f))
  t106 = (v10625 ^ v10603)
  t107 = (v10632 * v10592)
  t108 = zext<?>(v10643)
  t109 = (v10639 ^ v10491)
  t110 = concat(0x0, ((v10673 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v10677)
  t112 = (v10689 ^ v10687)
  t113 = (v10693 * v10687)
  t114 = (v10704 >> 0x3c)
  t115 = (v10713 >> 0x20)
  t116 = (v10715 >> (zext<64>(extract<7:0>(v10706)) & 0x3f))
  t117 = (v10722 ^ v10700)
  t118 = (v10729 * v10687)
  t119 = (v10736 ^ v10491)
  t120 = concat(0x0, ((v10755 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v10770)
  t122 = zext<?>(v10778)
  t123 = (v10801 ^ v10799)
  t124 = (v10803 * v10799)
  t125 = (v10814 >> 0x3c)
  t126 = (v10823 >> 0x20)
  t127 = (v10825 >> (zext<64>(extract<7:0>(v10816)) & 0x3f))
  t128 = (v10832 ^ v10810)
  t129 = (v10839 * v10799)
  t130 = (v10846 ^ v10491)
  t131 = (v10555 + v10495)
  t132 = (v10876 - v10868)
  t133 = (v10886 + v10878)
  t134 = (v10888 * v10786)
  t135 = (v10896 + v10868)
  t136 = (v11027 - v10942)
  t137 = (v11363 - v10942)
  t138 = (v11370 - v11050)
  t139 = (v11386 + v11378)
  t140 = (v11618 + v10942)
  t141 = (v11628 - v11620)
  t142 = (v11807 - v10942)
  t143 = (v11814 - v11050)
  t144 = (v11830 - v11651)
  t145 = (v11846 + v11838)
  t146 = (v11620 + v9074)
  t147 = (v11865 + v11651)
  t148 = (v11881 + v11873)
  t149 = (v11937 | v10527)
  t150 = (v11939 | v10779)
  t151 = (v11953 * v11929)
  t152 = (v11972 - v11966)
  t153 = (v11988 - v11966)
  t154 = (v11998 + v12006)
  t155 = (v11990 - v12006)
  t156 = (v12066 + v12010)
  t157 = (v12114 - v12089)
  t158 = (v11946 * v12116)
  t159 = (v12135 + v12143)
  t160 = (v12488 - v12135)
  t161 = -(v12290)
  t162 = (v12290 + v12590)
  t163 = (v12490 - v12590)
  t164 = (v12612 + v12594)
  t165 = (v12638 * v12628)
  t166 = (v12653 - v12640)
  t167 = (v12669 + v12661)
  t168 = (v12628 - v12640)
  t169 = (v12687 + v12695)
  t170 = (v12679 - v12695)
  t171 = (v12717 + v12701)
  t172 = -(v12735)
  t173 = (v12745 + v12735)
  t174 = (v12769 * v12761)
  t175 = -(v12771)
  t176 = (v12761 - v12771)
  t177 = (v12785 + v12809)
  t178 = (v12801 - v12809)
  t179 = (v12829 + v12813)
  t180 = concat(extract<63:8>(v12749), 0x1)
  t181 = (v13025 | v10779)
  t182 = (v13032 | v12529)
  t183 = (v13080 - v13078)
  t184 = (v13094 * v13078)
  t185 = (v13096 - v13090)
  t186 = (v13078 + v13112)
  t187 = -(v13112)
  t188 = (v13136 + v13120)
  t189 = zext<?>(v13287)
  t190 = zext<?>(v13292)
  t191 = concat(extract<63:8>(v13290), (((v10755 == 1) ? 0x1 : 0x0) & ((v10581 == 1) ? 0x1 : 0x0)))
  t192 = concat(0x0, (0x1 & (((v10755 == 1) ? 0x1 : 0x0) & ((v10581 == 1) ? 0x1 : 0x0))))
  t193 = zext<?>(v13314)
  t194 = zext<?>(v13317)
  t195 = zext<?>(v13320)
  t196 = (v13280 | v13321)
  t197 = (v13401 + v10251)
  t198 = zext<?>(v13419)
  t199 = zext<?>(v13429)
  t200 = zext<?>(v13437)
  t201 = zext<?>(v13445)
  t202 = zext<?>(v13464)
  t203 = zext<?>(v13493)
  t204 = (v13409 >> 0x20)
  t205 = zext<?>(v13538)
  t206 = zext<?>(v13558)
  t207 = zext<?>(v13567)
  t208 = zext<?>(v13576)
  t209 = zext<?>(v13587)
  t210 = zext<?>(v13592)
  t211 = zext<?>(v13627)
  t212 = zext<?>(v13632)
  t213 = (v13664 + v10850)
  t214 = (v13691 * v13693)
  t215 = (v13699 * v13693)
  t216 = (v13705 + v13701)
  t217 = (v13701 - v13715)
  t218 = (v13727 + v13719)
  t219 = (v13729 * v10779)
  t220 = (v13719 - v13737)
  t221 = (v13758 + v13750)
  t222 = (v13750 - v13768)
  t223 = (v13780 + v13772)
  t224 = (v13695 + v13509)
  t225 = (v13794 + v13715)
  t226 = (v13802 + v13737)
  t227 = (v13810 + v13768)
  t228 = (v13818 + v13790)
  t229 = (v13834 + v13826)
  t230 = (v13836 + v11906)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2247)
  t288 = extract<55:48>(v2247)
  t289 = extract<47:40>(v2247)
  t290 = extract<39:32>(v2247)
  t291 = extract<31:24>(v2247)
  t292 = extract<23:16>(v2247)
  t293 = extract<15:8>(v2247)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2807)
  t316 = extract<55:48>(v2807)
  t317 = extract<47:40>(v2807)
  t318 = extract<39:32>(v2807)
  t319 = extract<31:24>(v2807)
  t320 = extract<23:16>(v2807)
  t321 = extract<15:8>(v2807)
  t322 = extract<63:56>(v2820)
  t323 = extract<55:48>(v2820)
  t324 = extract<47:40>(v2820)
  t325 = extract<39:32>(v2820)
  t326 = extract<31:24>(v2820)
  t327 = extract<23:16>(v2820)
  t328 = extract<15:8>(v2820)
  t329 = extract<63:56>(v2942)
  t330 = extract<55:48>(v2942)
  t331 = extract<47:40>(v2942)
  t332 = extract<39:32>(v2942)
  t333 = extract<31:24>(v2942)
  t334 = extract<23:16>(v2942)
  t335 = extract<15:8>(v2942)
  t336 = extract<63:56>(v2955)
  t337 = extract<55:48>(v2955)
  t338 = extract<47:40>(v2955)
  t339 = extract<39:32>(v2955)
  t340 = extract<31:24>(v2955)
  t341 = extract<23:16>(v2955)
  t342 = extract<15:8>(v2955)
  t343 = extract<63:56>(v2968)
  t344 = extract<55:48>(v2968)
  t345 = extract<47:40>(v2968)
  t346 = extract<39:32>(v2968)
  t347 = extract<31:24>(v2968)
  t348 = extract<23:16>(v2968)
  t349 = extract<15:8>(v2968)
  t350 = extract<63:56>(v2981)
  t351 = extract<55:48>(v2981)
  t352 = extract<47:40>(v2981)
  t353 = extract<39:32>(v2981)
  t354 = extract<31:24>(v2981)
  t355 = extract<23:16>(v2981)
  t356 = extract<15:8>(v2981)
  t357 = extract<63:56>(v2994)
  t358 = extract<55:48>(v2994)
  t359 = extract<47:40>(v2994)
  t360 = extract<39:32>(v2994)
  t361 = extract<31:24>(v2994)
  t362 = extract<23:16>(v2994)
  t363 = extract<15:8>(v2994)
  t364 = extract<63:56>(v3020)
  t365 = extract<55:48>(v3020)
  t366 = extract<47:40>(v3020)
  t367 = extract<39:32>(v3020)
  t368 = extract<31:24>(v3020)
  t369 = extract<23:16>(v3020)
  t370 = extract<15:8>(v3020)
  t371 = extract<63:56>(v3033)
  t372 = extract<55:48>(v3033)
  t373 = extract<47:40>(v3033)
  t374 = extract<39:32>(v3033)
  t375 = extract<31:24>(v3033)
  t376 = extract<23:16>(v3033)
  t377 = extract<15:8>(v3033)
  t378 = extract<63:56>(v3085)
  t379 = extract<55:48>(v3085)
  t380 = extract<47:40>(v3085)
  t381 = extract<39:32>(v3085)
  t382 = extract<31:24>(v3085)
  t383 = extract<23:16>(v3085)
  t384 = extract<15:8>(v3085)
  t385 = extract<63:56>(v6498)
  t386 = extract<55:48>(v6498)
  t387 = extract<47:40>(v6498)
  t388 = extract<39:32>(v6498)
  t389 = extract<31:24>(v6498)
  t390 = extract<23:16>(v6498)
  t391 = extract<15:8>(v6498)
  t392 = extract<63:56>(v6704)
  t393 = extract<55:48>(v6704)
  t394 = extract<47:40>(v6704)
  t395 = extract<39:32>(v6704)
  t396 = extract<31:24>(v6704)
  t397 = extract<23:16>(v6704)
  t398 = extract<15:8>(v6704)
  t399 = extract<63:56>(v6847)
  t400 = extract<55:48>(v6847)
  t401 = extract<47:40>(v6847)
  t402 = extract<39:32>(v6847)
  t403 = extract<31:24>(v6847)
  t404 = extract<23:16>(v6847)
  t405 = extract<15:8>(v6847)
  t406 = extract<63:56>(v6933)
  t407 = extract<55:48>(v6933)
  t408 = extract<47:40>(v6933)
  t409 = extract<39:32>(v6933)
  t410 = extract<31:24>(v6933)
  t411 = extract<23:16>(v6933)
  t412 = extract<15:8>(v6933)
  t413 = extract<31:0>(v2994)
  t414 = extract<63:56>(v7660)
  t415 = extract<55:48>(v7660)
  t416 = extract<47:40>(v7660)
  t417 = extract<39:32>(v7660)
  t418 = concat(v7704, v7705, v7706, v7707, v7708, v7709, v7710, v7711, v7669, v7670, v7671, v7672, v7673, v7674, v7675, v7676)
  t419 = concat(v6942, v6943, v6944, v6945, v6946, v6947, v6948, v6949, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t420 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t421 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6856, v6857, v6858, v6859, v6860, v6861, v6862, v6863)
  t422 = concat(v6713, v6714, v6715, v6716, v6717, v6718, v6719, v6720, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t423 = concat(v6507, v6508, v6509, v6510, v6511, v6512, v6513, v6514, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t424 = extract<63:56>(v8139)
  t425 = extract<55:48>(v8139)
  t426 = extract<47:40>(v8139)
  t427 = extract<39:32>(v8139)
  t428 = extract<31:24>(v8139)
  t429 = extract<23:16>(v8139)
  t430 = extract<15:8>(v8139)
  t431 = extract<63:56>(v9274)
  t432 = extract<55:48>(v9274)
  t433 = extract<47:40>(v9274)
  t434 = extract<39:32>(v9274)
  t435 = extract<31:24>(v9274)
  t436 = extract<23:16>(v9274)
  t437 = extract<15:8>(v9274)
  t438 = extract<63:56>(v9300)
  t439 = extract<55:48>(v9300)
  t440 = extract<47:40>(v9300)
  t441 = extract<39:32>(v9300)
  t442 = extract<31:24>(v9300)
  t443 = extract<23:16>(v9300)
  t444 = extract<15:8>(v9300)
  t445 = extract<63:56>(v9313)
  t446 = extract<55:48>(v9313)
  t447 = extract<47:40>(v9313)
  t448 = extract<39:32>(v9313)
  t449 = extract<31:24>(v9313)
  t450 = extract<23:16>(v9313)
  t451 = extract<15:8>(v9313)
  t452 = extract<63:56>(v9326)
  t453 = extract<55:48>(v9326)
  t454 = extract<47:40>(v9326)
  t455 = extract<39:32>(v9326)
  t456 = extract<31:24>(v9326)
  t457 = extract<23:16>(v9326)
  t458 = extract<15:8>(v9326)
  t459 = extract<63:56>(v9352)
  t460 = extract<55:48>(v9352)
  t461 = extract<47:40>(v9352)
  t462 = extract<39:32>(v9352)
  t463 = extract<31:24>(v9352)
  t464 = extract<23:16>(v9352)
  t465 = extract<15:8>(v9352)
  t466 = extract<63:56>(v10251)
  t467 = extract<55:48>(v10251)
  t468 = extract<47:40>(v10251)
  t469 = extract<39:32>(v10251)
  t470 = extract<31:24>(v10251)
  t471 = extract<23:16>(v10251)
  t472 = extract<15:8>(v10251)
  t473 = (v10346 - v10353)
  t474 = (extract<31:0>(v10372) & extract<31:0>(v10293))
  t475 = extract<63:56>(v10415)
  t476 = extract<55:48>(v10415)
  t477 = extract<47:40>(v10415)
  t478 = extract<39:32>(v10415)
  t479 = extract<31:24>(v10414)
  t480 = extract<23:16>(v10414)
  t481 = extract<15:8>(v10414)
  t482 = (v10559 - v10566)
  t483 = ((v10581 == 1) ? 0x1 : 0x0)
  t484 = extract<31:0>(v10583)
  t485 = (extract<31:0>(v10583) & 0x1)
  t486 = (v10651 - v10658)
  t487 = extract<31:0>(v10675)
  t488 = ((v10673 == 1) ? 0x1 : 0x0)
  t489 = (v10740 - v10747)
  t490 = ((v10755 == 1) ? 0x1 : 0x0)
  t491 = extract<31:0>(v10759)
  t492 = (v10677 & extract<31:0>(v10759))
  t493 = (v10770 & v10643)
  t494 = extract<63:56>(v10779)
  t495 = extract<55:48>(v10779)
  t496 = extract<47:40>(v10779)
  t497 = extract<39:32>(v10779)
  t498 = extract<31:24>(v10778)
  t499 = extract<23:16>(v10778)
  t500 = extract<15:8>(v10778)
  t501 = extract<63:56>(v10850)
  t502 = extract<55:48>(v10850)
  t503 = extract<47:40>(v10850)
  t504 = extract<39:32>(v10850)
  t505 = extract<31:24>(v10850)
  t506 = extract<23:16>(v10850)
  t507 = extract<15:8>(v10850)
  t508 = extract<63:56>(v11906)
  t509 = extract<55:48>(v11906)
  t510 = extract<47:40>(v11906)
  t511 = extract<39:32>(v11906)
  t512 = extract<31:24>(v11906)
  t513 = extract<23:16>(v11906)
  t514 = extract<15:8>(v11906)
  t515 = extract<63:56>(v11946)
  t516 = extract<55:48>(v11946)
  t517 = extract<47:40>(v11946)
  t518 = extract<39:32>(v11946)
  t519 = extract<31:24>(v11946)
  t520 = extract<23:16>(v11946)
  t521 = extract<15:8>(v11946)
  t522 = extract<63:56>(v12070)
  t523 = extract<55:48>(v12070)
  t524 = extract<47:40>(v12070)
  t525 = extract<39:32>(v12070)
  t526 = extract<31:24>(v12070)
  t527 = extract<23:16>(v12070)
  t528 = extract<15:8>(v12070)
  t529 = extract<63:56>(v12116)
  t530 = extract<55:48>(v12116)
  t531 = extract<47:40>(v12116)
  t532 = extract<39:32>(v12116)
  t533 = extract<31:24>(v12116)
  t534 = extract<23:16>(v12116)
  t535 = extract<15:8>(v12116)
  t536 = extract<63:56>(v12857)
  t537 = extract<55:48>(v12857)
  t538 = extract<47:40>(v12857)
  t539 = extract<39:32>(v12857)
  t540 = extract<31:24>(v12857)
  t541 = extract<23:16>(v12857)
  t542 = extract<15:8>(v12857)
  t543 = extract<63:56>(v12872)
  t544 = extract<55:48>(v12872)
  t545 = extract<47:40>(v12872)
  t546 = extract<39:32>(v12872)
  t547 = extract<31:24>(v12872)
  t548 = extract<23:16>(v12872)
  t549 = extract<15:8>(v12872)
  t550 = extract<63:56>(v12616)
  t551 = extract<55:48>(v12616)
  t552 = extract<47:40>(v12616)
  t553 = extract<39:32>(v12616)
  t554 = extract<31:24>(v12616)
  t555 = extract<23:16>(v12616)
  t556 = extract<15:8>(v12616)
  t557 = extract<63:56>(v12729)
  t558 = extract<55:48>(v12729)
  t559 = extract<47:40>(v12729)
  t560 = extract<39:32>(v12729)
  t561 = extract<31:24>(v12729)
  t562 = extract<23:16>(v12729)
  t563 = extract<15:8>(v12729)
  t564 = extract<63:56>(v12749)
  t565 = extract<55:48>(v12749)
  t566 = extract<47:40>(v12749)
  t567 = extract<39:32>(v12749)
  t568 = extract<31:24>(v12749)
  t569 = extract<23:16>(v12749)
  t570 = extract<15:8>(v12749)
  t571 = extract<63:56>(v12833)
  t572 = extract<55:48>(v12833)
  t573 = extract<47:40>(v12833)
  t574 = extract<39:32>(v12833)
  t575 = extract<31:24>(v12833)
  t576 = extract<23:16>(v12833)
  t577 = extract<15:8>(v12833)
  t578 = extract<63:56>(v13140)
  t579 = extract<55:48>(v13140)
  t580 = extract<47:40>(v13140)
  t581 = extract<39:32>(v13140)
  t582 = extract<31:24>(v13140)
  t583 = extract<23:16>(v13140)
  t584 = extract<15:8>(v13140)
  t585 = (0x1 & (((v10755 == 1) ? 0x1 : 0x0) & ((v10581 == 1) ? 0x1 : 0x0)))
  t586 = zext<?>(v13313)
  t587 = (v13314 & v13317)
  t588 = (v13287 & 0x1)
  t589 = (v13317 & v13292)
  t590 = (v13429 & v13419)
  t591 = -(extract<31:0>(v13409))
  t592 = (v13445 + extract<31:0>(v13409))
  t593 = extract<31:24>(v13493)
  t594 = extract<23:16>(v13493)
  t595 = extract<15:8>(v13493)
  t596 = extract<7:0>(v13493)
  t597 = (0x803f9542 - extract<31:0>(v13529))
  t598 = -(extract<31:0>(v13529))
  t599 = (extract<31:0>(v13529) + v13538)
  t600 = (v13558 - v13538)
  t601 = (v13576 * v13437)
  t602 = (v13587 + v13567)
  t603 = extract<31:24>(v13592)
  t604 = extract<23:16>(v13592)
  t605 = extract<15:8>(v13592)
  t606 = extract<7:0>(v13592)
  t607 = (0x7e1c9ed9 * v13437)
  t608 = (v13627 + 0x1)
  t609 = extract<31:24>(v13632)
  t610 = extract<23:16>(v13632)
  t611 = extract<15:8>(v13632)
  t612 = extract<63:56>(v13672)
  t613 = extract<55:48>(v13672)
  t614 = extract<47:40>(v13672)
  t615 = extract<39:32>(v13672)
  t616 = extract<31:24>(v13672)
  t617 = extract<23:16>(v13672)
  t618 = extract<15:8>(v13672)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181072aaf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c9aab5: mov rbp, rsp
    rbp = v2770;

    // 0x180c9aabf: mov r15, r12
    r15 = v2673;

    // 0x180c9aac2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c9aacd: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c9aad6: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c9aae2: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180c9aaea: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180c9ab2d: mov rsi, rax
    rsi = v2879;

    // 0x180c9ab30: mov r12, rax
    r12 = v2879;

    // 0x180c9ab43: mov r14, qword ptr [r15 + 0x50]
    r14 = v2234;

    // 0x180c9ab55: add rdx, rdi
    rdx = v2926;

    // 0x180c9ab58: mov rsi, qword ptr [r15 + 0x78]
    rsi = v2048;

    // 0x180c9ab63: mov rsi, qword ptr [r15 + 0x80]
    rsi = v2049;

    // 0x180c9ab71: mov rsi, qword ptr [r15 + 0xb8]
    rsi = v2054;

    // 0x180c9ab7f: mov rsi, qword ptr [r15 + 0xc8]
    rsi = v2051;

    // 0x180c9ab8d: mov r13, qword ptr [r15 + 0xf0]
    r13 = v2247;

    // 0x180c9aba6: mov rsi, qword ptr [r15 + 0x120]
    rsi = v2058;

    // 0x180c9abb4: mov rsi, qword ptr [r15 + 0x138]
    rsi = v2053;

    // 0x180c9abde: mov rax, qword ptr [r15 + 0x170]
    rax = v2411;

    // 0x180c9abe9: mov rsi, qword ptr [r15 + 0x178]
    rsi = v2057;

    // 0x180c9ac13: mov rsi, r12
    rsi = v2889;

    // 0x180c9ac2d: add rdx, rdi
    rdx = v3135;

    // 0x180c9ac52: mov rdx, r12
    rdx = v2889;

    // 0x180c9ac6c: add rax, rsi
    rax = v3199;

    // 0x180c9ac80: mov rdx, r12
    rdx = v2889;

    // 0x180c9ac9a: add rax, rsi
    rax = v3259;

    // 0x180c9acae: mov rdx, r12
    rdx = v2889;

    // 0x180c9acc8: add rax, rsi
    rax = v3319;

    // 0x180c9acdc: mov rdx, r12
    rdx = v2889;

    // 0x180c9acf6: add rax, rsi
    rax = v3379;

    // 0x180c9ad0a: mov rdx, r12
    rdx = v2889;

    // 0x180c9ad24: add rax, rsi
    rax = v3439;

    // 0x180c9ad35: mov rsi, r8
    rsi = v2835;

    // 0x180c9ad3b: mov rdx, r12
    rdx = v2889;

    // 0x180c9ad55: add rax, r8
    rax = v3501;

    // 0x180c9ad69: mov r10, r12
    r10 = v2889;

    // 0x180c9ad7c: mov r10, rdx
    r10 = v3549;

    // 0x180c9adc4: mov rax, rsi
    rax = v3468;

    // 0x180c9adc7: sub r13, rbx
    r13 = t1;

    // 0x180c9adca: add r13, r11
    r13 = t2;

    // 0x180c9adcd: sub r13, r8
    r13 = t3;

    // 0x180c9add0: sub r13, r10
    r13 = v3650;

    // 0x180c9addd: add r11, r13
    r11 = t4;

    // 0x180c9adfb: sub rdx, r10
    rdx = v3549;

    // 0x180c9ae01: add r8, r10
    r8 = v3718;

    // 0x180c9ae04: sub rdx, r11
    rdx = v3710;

    // 0x180c9ae07: add r8, r11
    r8 = v3726;

    // 0x180c9ae0e: add r8, rdx
    r8 = v3742;

    // 0x180c9ae34: imul r12, rcx
    r12 = v3788;

    // 0x180c9ae67: mov rsi, rax
    rsi = v3632;

    // 0x180c9ae88: mov r11, rbx
    r11 = v2833;

    // 0x180c9ae8e: mov r9, rax
    r9 = v3854;

    // 0x180c9aea1: sub r13, rcx
    r13 = v3907;

    // 0x180c9aebe: mov r14, rsi
    r14 = v3852;

    // 0x180c9aec4: lea rsi, [rcx + r9]
    rsi = v3896;

    // 0x180c9aec8: sub r13, rcx
    r13 = v3944;

    // 0x180c9aed6: add rsi, rax
    rsi = v3952;

    // 0x180c9aee0: sub r13, rax
    r13 = v3954;

    // 0x180c9aef0: mov r12, rax
    r12 = v4006;

    // 0x180c9af0a: mov rsi, rax
    rsi = v4037;

    // 0x180c9af40: add rdx, qword ptr [rbp - 0x38]
    rdx = t5;

    // 0x180c9af44: sub rdx, rbx
    rdx = t6;

    // 0x180c9af47: sub rdx, rcx
    rdx = v4119;

    // 0x180c9af4a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3697;

    // 0x180c9af52: add rcx, rsi
    rcx = v4045;

    // 0x180c9af55: add rcx, rdx
    rcx = v4141;

    // 0x180c9af69: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3153;

    // 0x180c9af70: mov rdx, rsi
    rdx = v4170;

    // 0x180c9af73: xor rdx, rax
    rdx = v4168;

    // 0x180c9af7a: mov rcx, rdx
    rcx = v4181;

    // 0x180c9af81: mov r10, rdx
    r10 = v4181;

    // 0x180c9af98: mov r13, rsi
    r13 = v4170;

    // 0x180c9af9b: xor r13, r11
    r13 = v4217;

    // 0x180c9afa2: mov rcx, r13
    rcx = v4228;

    // 0x180c9afa9: mov rdx, r13
    rdx = v4228;

    // 0x180c9afcb: mov rax, rsi
    rax = v4170;

    // 0x180c9afce: mov rdi, rsi
    rdi = v4170;

    // 0x180c9afd1: xor rax, r11
    rax = v4279;

    // 0x180c9afd8: mov rcx, rax
    rcx = v4292;

    // 0x180c9afdf: mov r13, rax
    r13 = v4292;

    // 0x180c9b017: mov r11, rdi
    r11 = v4283;

    // 0x180c9b01a: xor r11, r10
    r11 = v4358;

    // 0x180c9b021: mov rcx, r11
    rcx = v4369;

    // 0x180c9b028: mov r13, r11
    r13 = v4369;

    // 0x180c9b068: mov r11, rdi
    r11 = v4283;

    // 0x180c9b06b: xor r11, rax
    r11 = v4456;

    // 0x180c9b072: mov rcx, r11
    rcx = v4467;

    // 0x180c9b079: mov r13, r11
    r13 = v4467;

    // 0x180c9b0ac: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3072;

    // 0x180c9b0b0: mov r10, rdi
    r10 = v4542;

    // 0x180c9b0b3: xor r10, rax
    r10 = v4540;

    // 0x180c9b0ba: mov rcx, r10
    rcx = v4553;

    // 0x180c9b0c1: mov rdx, r10
    rdx = v4553;

    // 0x180c9b0e0: mov r10, rdi
    r10 = v4542;

    // 0x180c9b0e3: mov rax, rdi
    rax = v4542;

    // 0x180c9b0e6: xor r10, rsi
    r10 = v4597;

    // 0x180c9b0ed: mov rcx, r10
    rcx = v4610;

    // 0x180c9b0f4: mov rdi, r10
    rdi = v4610;

    // 0x180c9b11f: mov rsi, rax
    rsi = v4601;

    // 0x180c9b122: mov r9, rax
    r9 = v4601;

    // 0x180c9b125: xor rsi, rdx
    rsi = v4666;

    // 0x180c9b12c: mov rcx, rsi
    rcx = v4679;

    // 0x180c9b133: mov r10, rsi
    r10 = v4679;

    // 0x180c9b157: mov r14, qword ptr [rbp - 0x98]
    r14 = v2875;

    // 0x180c9b16f: sub r12, rbx
    r12 = v4757;

    // 0x180c9b172: mov rax, qword ptr [rbp - 0xb8]
    rax = v2794;

    // 0x180c9b179: add rax, rbx
    rax = v4767;

    // 0x180c9b186: mov r11, rbx
    r11 = v4788;

    // 0x180c9b1ac: mov rax, r9
    rax = v4670;

    // 0x180c9b1af: xor rax, rsi
    rax = v4830;

    // 0x180c9b1b6: mov rcx, rax
    rcx = v4841;

    // 0x180c9b1bd: mov r10, rax
    r10 = v4841;

    // 0x180c9b1eb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3207;

    // 0x180c9b204: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3267;

    // 0x180c9b21d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3327;

    // 0x180c9b236: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3387;

    // 0x180c9b24f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3447;

    // 0x180c9b268: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3509;

    // 0x180c9b293: mov r14, rcx
    r14 = v5017;

    // 0x180c9b2a4: mov rsi, r9
    rsi = v4670;

    // 0x180c9b2a7: xor rsi, rax
    rsi = v5037;

    // 0x180c9b2ae: mov rcx, rsi
    rcx = v5048;

    // 0x180c9b2b5: mov r8, rsi
    r8 = v5048;

    // 0x180c9b2c9: mov r10, r8
    r10 = v5088;

    // 0x180c9b2da: mov rax, rbx
    rax = v5009;

    // 0x180c9b2dd: xor rax, rdi
    rax = v5108;

    // 0x180c9b2e4: mov rcx, rax
    rcx = v5119;

    // 0x180c9b2eb: mov rsi, rax
    rsi = v5119;

    // 0x180c9b302: mov r9, rbx
    r9 = v5009;

    // 0x180c9b305: xor r9, r8
    r9 = v5155;

    // 0x180c9b30c: mov rcx, r9
    rcx = v5166;

    // 0x180c9b313: mov rax, r9
    rax = v5166;

    // 0x180c9b328: sub r11, r12
    r11 = v4796;

    // 0x180c9b338: add rdi, r11
    rdi = v5220;

    // 0x180c9b346: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3942;

    // 0x180c9b34a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3621;

    // 0x180c9b353: sub r11, rdi
    r11 = v5210;

    // 0x180c9b367: add rdi, r11
    rdi = v5281;

    // 0x180c9b36a: mov r14, r11
    r14 = v5262;

    // 0x180c9b378: mov r11, rdi
    r11 = v5306;

    // 0x180c9b39d: mov rdi, rbx
    rdi = v5009;

    // 0x180c9b3a0: xor rdi, rsi
    rdi = v5335;

    // 0x180c9b3a7: mov rcx, rdi
    rcx = v5346;

    // 0x180c9b3ae: mov r9, rdi
    r9 = v5346;

    // 0x180c9b3e8: mov rdi, rbx
    rdi = v5009;

    // 0x180c9b3ef: xor rdi, rsi
    rdi = v5421;

    // 0x180c9b3f6: mov rcx, rdi
    rcx = v5443;

    // 0x180c9b3fd: mov r9, rdi
    r9 = v5443;

    // 0x180c9b43f: xor rbx, rdi
    rbx = v5534;

    // 0x180c9b446: mov rcx, rbx
    rcx = v5543;

    // 0x180c9b44d: mov rdx, rbx
    rdx = v5543;

    // 0x180c9b46f: lea rax, [r14 + rdx]
    rax = v5583;

    // 0x180c9b47a: sub rax, r11
    rax = v5612;

    // 0x180c9b4a4: mov rax, r14
    rax = v5291;

    // 0x180c9b4a7: sub rax, rcx
    rax = v5680;

    // 0x180c9b4b4: add r14, rax
    r14 = v5690;

    // 0x180c9b4c1: mov r9, qword ptr [rbp - 0x68]
    r9 = v3072;

    // 0x180c9b4c5: mov rax, r9
    rax = v5702;

    // 0x180c9b4c8: xor rax, rbx
    rax = v5700;

    // 0x180c9b4cf: mov rcx, rax
    rcx = v5713;

    // 0x180c9b4d6: mov r8, rax
    r8 = v5713;

    // 0x180c9b4ed: mov rdx, r9
    rdx = v5702;

    // 0x180c9b4f0: xor rdx, rdi
    rdx = v5749;

    // 0x180c9b4f7: mov rcx, rdx
    rcx = v5760;

    // 0x180c9b4fe: mov rax, rdx
    rax = v5760;

    // 0x180c9b505: shr rax, cl
    rax = v5775;

    // 0x180c9b513: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3942;

    // 0x180c9b517: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3697;

    // 0x180c9b54d: mov rdx, r9
    rdx = v5702;

    // 0x180c9b550: xor rdx, rax
    rdx = v5865;

    // 0x180c9b557: mov rcx, rdx
    rcx = v5876;

    // 0x180c9b55e: mov rdi, rdx
    rdi = v5876;

    // 0x180c9b58f: mov rdx, r9
    rdx = v5702;

    // 0x180c9b592: xor rdx, r10
    rdx = v5939;

    // 0x180c9b599: mov rcx, rdx
    rcx = v5950;

    // 0x180c9b5a0: mov rdi, rdx
    rdi = v5950;

    // 0x180c9b5aa: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4037;

    // 0x180c9b5b1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3798;

    // 0x180c9b5b5: mov r15, qword ptr [rbp - 0x48]
    r15 = v3824;

    // 0x180c9b5f1: mov rdx, r9
    rdx = v5702;

    // 0x180c9b5f4: xor rdx, rax
    rdx = v6058;

    // 0x180c9b5fb: mov rcx, rdx
    rcx = v6069;

    // 0x180c9b602: mov rdi, rdx
    rdi = v6069;

    // 0x180c9b60c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3977;

    // 0x180c9b613: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4149;

    // 0x180c9b61a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4425;

    // 0x180c9b62f: add rdi, qword ptr [rbp - 0xc8]
    rdi = v6126;

    // 0x180c9b636: sub rdi, qword ptr [rbp - 0xd0]
    rdi = v6133;

    // 0x180c9b63d: sub rdi, r13
    rdi = v6141;

    // 0x180c9b640: sub rdi, r14
    rdi = v6149;

    // 0x180c9b650: add r12, qword ptr [rbp - 0xa8]
    r12 = v4769;

    // 0x180c9b657: add r12, qword ptr [rbp - 0xe0]
    r12 = v6175;

    // 0x180c9b65e: add r12, qword ptr [rbp - 0xd8]
    r12 = v6183;

    // 0x180c9b665: add r12, r14
    r12 = v6191;

    // 0x180c9b67f: mov r9, rdx
    r9 = v6219;

    // 0x180c9b686: add rcx, rax
    rcx = v6209;

    // 0x180c9b689: mov rax, rcx
    rax = v6243;

    // 0x180c9b69a: mov r12, qword ptr [rbp - 0x40]
    r12 = v3942;

    // 0x180c9b6b8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2807;

    // 0x180c9b6bc: imul rdx, rsi
    rdx = t7;

    // 0x180c9b6c0: xor rcx, rsi
    rcx = t8;

    // 0x180c9b6c3: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4926;

    // 0x180c9b6ca: sub rsi, r8
    rsi = v6287;

    // 0x180c9b6cd: mov r11, qword ptr [rbp - 0x20]
    r11 = v5293;

    // 0x180c9b6d1: mov rbx, r11
    rbx = v6310;

    // 0x180c9b6d4: mov r14, qword ptr [rbp - 0x70]
    r14 = v4739;

    // 0x180c9b6d8: or rbx, r14
    rbx = v6314;

    // 0x180c9b6db: mov r10, qword ptr [rbp - 0x10]
    r10 = v5017;

    // 0x180c9b6df: or rbx, r10
    rbx = v6323;

    // 0x180c9b6e2: mov rdi, rbx
    rdi = v6325;

    // 0x180c9b6e9: sub rdx, r8
    rdx = v6289;

    // 0x180c9b6ec: add r8, rdi
    r8 = v6334;

    // 0x180c9b6ef: sub rdx, rdi
    rdx = v6338;

    // 0x180c9b6f2: sub rsi, rdi
    rsi = v6302;

    // 0x180c9b6f5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5645;

    // 0x180c9b6fd: add r8, rdx
    r8 = v6372;

    // 0x180c9b700: sub rsi, rdx
    rsi = v6362;

    // 0x180c9b703: or r9, qword ptr [rbp - 0x30]
    r9 = v5815;

    // 0x180c9b70f: add rsi, r8
    rsi = v6376;

    // 0x180c9b712: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2792;

    // 0x180c9b72c: or rdx, qword ptr [rbp - 0x150]
    rdx = v3591;

    // 0x180c9b733: mov rax, qword ptr [rbp - 0x78]
    rax = v2994;

    // 0x180c9b737: mov rsi, qword ptr [rbp - 0x168]
    rsi = v2820;

    // 0x180c9b73e: sub rsi, rax
    rsi = t9;

    // 0x180c9b741: or rdx, r9
    rdx = v6459;

    // 0x180c9b744: or rdx, rdi
    rdx = v6478;

    // 0x180c9b747: mov r9, rdi
    r9 = v6370;

    // 0x180c9b74a: imul rsi, rdx
    rsi = v6470;

    // 0x180c9b74e: add rsi, rax
    rsi = t10;

    // 0x180c9b762: mov r15, r12
    r15 = v6266;

    // 0x180c9b772: xor rdi, qword ptr [rbp - 0xc0]
    rdi = t11;

    // 0x180c9b779: mov r8, qword ptr [rbp - 0x160]
    r8 = v2942;

    // 0x180c9b780: sub rdi, r8
    rdi = t12;

    // 0x180c9b787: mov r12, r14
    r12 = v6314;

    // 0x180c9b794: imul rsi, r8
    rsi = t13;

    // 0x180c9b798: sub rsi, rdi
    rsi = v6563;

    // 0x180c9b79f: add rsi, rdi
    rsi = v6555;

    // 0x180c9b7a2: lea rdi, [rsi + r8]
    rdi = v6545;

    // 0x180c9b7a6: mov r10, r8
    r10 = v6545;

    // 0x180c9b7ac: mov r8, rsi
    r8 = v6591;

    // 0x180c9b7af: sub r8, r10
    r8 = t14;

    // 0x180c9b7bf: add r10, r8
    r10 = t15;

    // 0x180c9b7c2: mov r14, qword ptr [rbp - 0x28]
    r14 = v5009;

    // 0x180c9b7c6: add r8, r14
    r8 = v6601;

    // 0x180c9b7cd: mov r14, r11
    r14 = v6310;

    // 0x180c9b7d0: add rdi, r8
    rdi = v6587;

    // 0x180c9b7d3: sub rsi, r8
    rsi = v6591;

    // 0x180c9b7d6: sub r10, r8
    r10 = v6618;

    // 0x180c9b7dd: mov rax, r9
    rax = v6492;

    // 0x180c9b7e0: add rdi, rsi
    rdi = v6642;

    // 0x180c9b7e3: sub r10, rsi
    r10 = v6658;

    // 0x180c9b7f0: add rsi, r10
    rsi = t16;

    // 0x180c9b7f3: mov r9, qword ptr [rbp - 0x38]
    r9 = v6392;

    // 0x180c9b7fb: add rsi, rdi
    rsi = v6672;

    // 0x180c9b81c: mov r8, qword ptr [rbp - 0x148]
    r8 = v2833;

    // 0x180c9b826: mov r11, qword ptr [rbp - 0x170]
    r11 = v2955;

    // 0x180c9b82d: sub r8, r11
    r8 = t17;

    // 0x180c9b830: add r8, rsi
    r8 = t18;

    // 0x180c9b83d: add rsi, r8
    rsi = t19;

    // 0x180c9b84e: imul r8, r11
    r8 = t20;

    // 0x180c9b852: mov r10, rcx
    r10 = v6293;

    // 0x180c9b855: sub r10, r11
    r10 = t21;

    // 0x180c9b858: add r11, rsi
    r11 = v6751;

    // 0x180c9b85b: sub r8, rsi
    r8 = v6785;

    // 0x180c9b85e: sub r10, rsi
    r10 = v6791;

    // 0x180c9b865: add r11, r8
    r11 = v6799;

    // 0x180c9b868: sub r10, r8
    r10 = v6815;

    // 0x180c9b86f: add r10, r11
    r10 = v6827;

    // 0x180c9b879: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2968;

    // 0x180c9b880: mov r8, qword ptr [rbp - 0x110]
    r8 = v4994;

    // 0x180c9b887: sub rsi, r8
    rsi = v6866;

    // 0x180c9b88a: or rbx, r9
    rbx = v6698;

    // 0x180c9b88d: mov r11, rax
    r11 = v6670;

    // 0x180c9b890: or rbx, rax
    rbx = v6670;

    // 0x180c9b897: add rsi, r8
    rsi = v6868;

    // 0x180c9b8a1: mov r15, qword ptr [rbp - 0x180]
    r15 = v3033;

    // 0x180c9b8a8: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2981;

    // 0x180c9b8af: sub rsi, r15
    rsi = t22;

    // 0x180c9b8b2: imul rsi, rdx
    rsi = v6921;

    // 0x180c9b8b6: add rsi, r15
    rsi = t23;

    // 0x180c9b8ca: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2994;

    // 0x180c9b8ce: imul rdx, rsi
    rdx = t24;

    // 0x180c9b8d2: mov rax, qword ptr [rbp - 0xa0]
    rax = v3153;

    // 0x180c9b8d9: sub rsi, rax
    rsi = v6954;

    // 0x180c9b8dc: mov r8, rsi
    r8 = v6962;

    // 0x180c9b8e3: sub rdx, rax
    rdx = v6956;

    // 0x180c9b8ea: sub rdx, r8
    rdx = v6976;

    // 0x180c9b8ed: sub rsi, r8
    rsi = v6962;

    // 0x180c9b8f0: mov r8, qword ptr [rbp - 0x10]
    r8 = v5017;

    // 0x180c9b8f8: add r10, rdx
    r10 = v7004;

    // 0x180c9b8fb: sub rsi, rdx
    rsi = v6994;

    // 0x180c9b8fe: mov rdx, r9
    rdx = v6698;

    // 0x180c9b901: or rdx, r14
    rdx = v6640;

    // 0x180c9b904: or rdx, r11
    rdx = v6885;

    // 0x180c9b90b: add rsi, r10
    rsi = v7008;

    // 0x180c9b915: mov rax, qword ptr [rbp - 0x190]
    rax = v3007;

    // 0x180c9b91c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4960;

    // 0x180c9b923: sub rax, rdx
    rax = v7063;

    // 0x180c9b92a: add rax, rdx
    rax = v7065;

    // 0x180c9b934: mov rax, qword ptr [rbp - 0x120]
    rax = v4943;

    // 0x180c9b93b: sub rdi, rax
    rdi = v6743;

    // 0x180c9b94f: add rdx, rax
    rdx = v7098;

    // 0x180c9b952: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3020;

    // 0x180c9b959: sub rax, rdx
    rax = v7130;

    // 0x180c9b95c: mov rdi, r8
    rdi = v7002;

    // 0x180c9b963: mov r12, qword ptr [rbp - 0x158]
    r12 = v4060;

    // 0x180c9b96a: mov r8, r12
    r8 = v7146;

    // 0x180c9b96d: sub r8, rdx
    r8 = v7148;

    // 0x180c9b970: sub r8, rdi
    r8 = v7150;

    // 0x180c9b988: sub rax, r10
    rax = v7132;

    // 0x180c9b98b: add r10, rdx
    r10 = v7122;

    // 0x180c9b98e: sub rcx, rdx
    rcx = v6293;

    // 0x180c9b991: sub rcx, rdi
    rcx = v7198;

    // 0x180c9b994: sub rcx, r8
    rcx = v7206;

    // 0x180c9b99b: add r10, rax
    r10 = v7222;

    // 0x180c9b99e: sub rcx, rax
    rcx = v7214;

    // 0x180c9b9a5: add rcx, r10
    rcx = v7226;

    // 0x180c9b9af: mov rax, r15
    rax = v6917;

    // 0x180c9b9b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4977;

    // 0x180c9b9b9: sub rax, rcx
    rax = v7265;

    // 0x180c9b9c0: add rax, rcx
    rax = v7267;

    // 0x180c9b9d4: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v3059;

    // 0x180c9b9db: sub r15, rdi
    r15 = v7304;

    // 0x180c9b9e3: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3046;

    // 0x180c9b9ea: sbb r10, r8
    r10 = v7316;

    // 0x180c9b9f6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2875;

    // 0x180c9b9fd: mov rax, qword ptr [rbp - 0x90]
    rax = v3621;

    // 0x180c9ba19: mov rax, qword ptr [rbp - 0x60]
    rax = v3697;

    // 0x180c9ba2c: mov r14, qword ptr [rbp - 0x40]
    r14 = v3942;

    // 0x180c9ba33: mov r11, qword ptr [rbp - 0x10]
    r11 = v5017;

    // 0x180c9ba45: add rdx, r10
    rdx = v7434;

    // 0x180c9ba48: add rax, rdi
    rax = v7302;

    // 0x180c9ba5c: mov eax, dword ptr [rbp - 0x78]
    rax = t25;

    // 0x180c9ba5f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4037;

    // 0x180c9ba66: sub rcx, rax
    rcx = t26;

    // 0x180c9ba6e: add rcx, rax
    rcx = v7490;

    // 0x180c9ba7b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3072;

    // 0x180c9ba83: sub rax, rcx
    rax = t27;

    // 0x180c9ba8a: mov r15, r11
    r15 = v7411;

    // 0x180c9ba8d: sub r12, rcx
    r12 = t28;

    // 0x180c9ba90: sub r12, rax
    r12 = v7536;

    // 0x180c9ba9d: add r12, rdx
    r12 = t29;

    // 0x180c9baae: sub rdx, rcx
    rdx = t27;

    // 0x180c9bab1: sub rdi, rcx
    rdi = t27;

    // 0x180c9bab4: lea rsi, [rcx + rax]
    rsi = v7506;

    // 0x180c9bab8: sub rdx, rax
    rdx = v7568;

    // 0x180c9babb: sub rdi, rax
    rdi = v7576;

    // 0x180c9babe: mov rax, rdi
    rax = v7594;

    // 0x180c9bac1: mov r11, qword ptr [rbp - 0x20]
    r11 = v5293;

    // 0x180c9bac9: add rsi, r12
    rsi = v7584;

    // 0x180c9bacc: sub rdx, r12
    rdx = v7586;

    // 0x180c9bacf: sub rax, r12
    rax = v7602;

    // 0x180c9bad2: mov r8, qword ptr [rbp - 0x18]
    r8 = v5645;

    // 0x180c9bada: add rsi, rdx
    rsi = v7610;

    // 0x180c9badd: sub rax, rdx
    rax = v7626;

    // 0x180c9bae4: add rax, rsi
    rax = v7640;

    // 0x180c9baee: mov rax, qword ptr [rbp - 0xc0]
    rax = v3085;

    // 0x180c9baf5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4909;

    // 0x180c9bafc: sub rax, rcx
    rax = v7679;

    // 0x180c9bb03: add rax, rcx
    rax = v7681;

    // 0x180c9bb0d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2794;

    // 0x180c9bb14: mov rax, qword ptr [rbp - 0x58]
    rax = v5088;

    // 0x180c9bb1b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5009;

    // 0x180c9bb1f: sub rax, rdx
    rax = v7718;

    // 0x180c9bb22: mov rcx, rax
    rcx = v7728;

    // 0x180c9bb36: add rax, rdx
    rax = v7726;

    // 0x180c9bb43: sub rdx, rax
    rdx = v7760;

    // 0x180c9bb4a: add rdx, rax
    rdx = v7752;

    // 0x180c9bb7f: add rsi, rdx
    rsi = v7814;

    // 0x180c9bb89: mov r10, qword ptr [rbp - 0x198]
    r10 = v2909;

    // 0x180c9bb90: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4788;

    // 0x180c9bbaa: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4769;

    // 0x180c9bbc5: add rdx, rax
    rdx = v7887;

    // 0x180c9bbf4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4739;

    // 0x180c9bc14: add rdx, rcx
    rdx = v7961;

    // 0x180c9bc1b: sub rcx, rdx
    rcx = v7957;

    // 0x180c9bc28: add rsi, rcx
    rsi = v7983;

    // 0x180c9bc2f: sub rcx, rsi
    rcx = v7975;

    // 0x180c9bc3c: add rdi, rcx
    rdi = v8005;

    // 0x180c9bc43: sub rcx, rdi
    rcx = v7997;

    // 0x180c9bc50: add r8, rcx
    r8 = v8027;

    // 0x180c9bc58: sub rcx, r8
    rcx = v8019;

    // 0x180c9bc65: add r9, rcx
    r9 = v8049;

    // 0x180c9bc6d: add rax, r10
    rax = v7845;

    // 0x180c9bc70: add rax, rdx
    rax = v8063;

    // 0x180c9bc73: add rax, rsi
    rax = v8071;

    // 0x180c9bc76: add rax, rdi
    rax = v8079;

    // 0x180c9bc79: add rax, r8
    rax = v8087;

    // 0x180c9bc7c: add rax, r9
    rax = v8095;

    // 0x180c9bc90: mov r12, r13
    r12 = v6422;

    // 0x180c9bc9a: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7826;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7899;

    // 0x180390c4e: mov rsp, r12
    rsp = v8129;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t30;
    zmm0 = t31;
    zmm0 = t32;
    zmm0 = t33;
    zmm0 = t34;
    zmm0 = t35;

    // 0x180390c85: mov r12, rsp
    r12 = v8947;

    // 0x1807fd914: mov rbp, rsp
    rbp = v9052;

    // 0x1807fd91e: mov rax, qword ptr [r12]
    rax = v8979;

    // 0x1807fd931: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v9013;

    // 0x1807fd94d: mov rcx, rsi
    rcx = v9100;

    // 0x1807fd953: mov rdx, rcx
    rdx = v9104;

    // 0x1807fd98e: mov rbx, r10
    rbx = v9168;

    // 0x1807fd9ac: or r15, r9
    r15 = v9149;

    // 0x1807fd9af: mov r14, r9
    r14 = v9149;

    // 0x1807fd9b2: imul r8, r15
    r8 = v9124;

    // 0x1807fd9e9: mov r8, qword ptr [r12 + 0x38]
    r8 = v6498;

    // 0x1807fd9fe: mov r8, qword ptr [r12 + 0x78]
    r8 = v6704;

    // 0x1807fda07: mov r8, qword ptr [r12 + 0x80]
    r8 = v6847;

    // 0x1807fda16: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1807fda31: mov r8, qword ptr [r12 + 0xc8]
    r8 = v6933;

    // 0x1807fda79: mov rdx, qword ptr [r12 + 0x170]
    rdx = t36;

    // 0x1807fdab5: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v8998;

    // 0x1807fdaeb: mov r12, r11
    r12 = v9089;

    // 0x1807fdb20: mov r11, r9
    r11 = v9566;

    // 0x1807fdb23: add rdi, rax
    rdi = v9512;

    // 0x1807fdb43: mov r9, r10
    r9 = v9287;

    // 0x1807fdb4c: mov rsi, r11
    rsi = v9568;

    // 0x1807fdb4f: mov rax, r11
    rax = v9568;

    // 0x1807fdb59: imul rsi, r8
    rsi = v9588;

    // 0x1807fdb77: imul r10, rbx
    r10 = v9652;

    // 0x1807fdb88: imul r8, r14
    r8 = v9691;

    // 0x1807fdb99: mov rdx, qword ptr [rdi + rsi]
    rdx = v9242;

    // 0x1807fdbae: mov r8, rcx
    r8 = v9104;

    // 0x1807fdbc1: mov r8, rsi
    r8 = v9766;

    // 0x1807fdbc4: imul r8, rax
    r8 = v9774;

    // 0x1807fdbf1: imul r10, rbx
    r10 = v9807;

    // 0x1807fdbfb: imul rsi, r14
    rsi = v9843;

    // 0x1807fdc1f: imul rsi, r15
    rsi = v9890;

    // 0x1807fdc26: mov rdi, rax
    rdi = v9902;

    // 0x1807fdc35: mov r10, rdx
    r10 = v9929;

    // 0x1807fdc49: mov r9, qword ptr [rbp - 0x90]
    r9 = v9417;

    // 0x1807fdc50: mov r8, r9
    r8 = v9951;

    // 0x1807fdc53: xor r8, rax
    r8 = t37;

    // 0x1807fdc56: imul r8, rax
    r8 = t38;

    // 0x1807fdc5a: mov rcx, r8
    rcx = v9962;

    // 0x1807fdc5d: shr rcx, 0x3c
    rcx = t39;

    // 0x1807fdc61: mov rdx, r8
    rdx = v9962;

    // 0x1807fdc64: shr rdx, 0x20
    rdx = t40;

    // 0x1807fdc68: shr rdx, cl
    rdx = t41;

    // 0x1807fdc72: xor rdx, r8
    rdx = t42;

    // 0x1807fdc75: imul rdx, rax
    rdx = t43;

    // 0x1807fdc83: mov rsi, r9
    rsi = v9951;

    // 0x1807fdc86: mov rdi, r9
    rdi = v9951;

    // 0x1807fdc89: xor rsi, rax
    rsi = t44;

    // 0x1807fdc8c: imul rsi, rax
    rsi = t45;

    // 0x1807fdc90: mov rcx, rsi
    rcx = v10034;

    // 0x1807fdc93: shr rcx, 0x3c
    rcx = t46;

    // 0x1807fdc97: mov r8, rsi
    r8 = v10034;

    // 0x1807fdc9a: shr r8, 0x20
    r8 = t47;

    // 0x1807fdc9e: shr r8, cl
    r8 = t48;

    // 0x1807fdca1: xor r8, rsi
    r8 = t49;

    // 0x1807fdca4: mov rbx, r8
    rbx = v10063;

    // 0x1807fdcb1: xor r9, r8
    r9 = t50;

    // 0x1807fdcb4: imul r9, r8
    r9 = t51;

    // 0x1807fdcb8: mov rcx, r9
    rcx = v10081;

    // 0x1807fdcbb: shr rcx, 0x3c
    rcx = t52;

    // 0x1807fdcbf: mov rsi, r9
    rsi = v10081;

    // 0x1807fdcc2: shr rsi, 0x20
    rsi = t53;

    // 0x1807fdcc6: shr rsi, cl
    rsi = t54;

    // 0x1807fdcc9: imul rbx, rax
    rbx = t55;

    // 0x1807fdccd: xor rsi, r9
    rsi = t56;

    // 0x1807fdcd0: imul rsi, r8
    rsi = t57;

    // 0x1807fdcd4: xor rsi, rdx
    rsi = t58;

    // 0x1807fdce1: mov r8, rdi
    r8 = v10025;

    // 0x1807fdce4: xor r8, rax
    r8 = t59;

    // 0x1807fdce7: imul r8, rax
    r8 = t60;

    // 0x1807fdceb: mov rcx, r8
    rcx = v10143;

    // 0x1807fdcee: shr rcx, 0x3c
    rcx = t61;

    // 0x1807fdcf2: mov r9, r8
    r9 = v10143;

    // 0x1807fdcf5: shr r9, 0x20
    r9 = t62;

    // 0x1807fdcf9: shr r9, cl
    r9 = t63;

    // 0x1807fdd06: xor rcx, rsi
    rcx = t64;

    // 0x1807fdd09: xor r9, r8
    r9 = t65;

    // 0x1807fdd0c: imul r9, rax
    r9 = t66;

    // 0x1807fdd10: xor r9, rdx
    r9 = t67;

    // 0x1807fdd1d: xor r8, r9
    r8 = t68;

    // 0x1807fdd20: mov rax, qword ptr [rbp - 0xa8]
    rax = v9391;

    // 0x1807fdd27: sub r10, rax
    r10 = v9936;

    // 0x1807fdd2a: imul r10, qword ptr [rbp - 0x58]
    r10 = v10210;

    // 0x1807fdd2f: add r10, rax
    r10 = v10218;

    // 0x1807fdd3c: xor rbx, rdx
    rbx = t69;

    // 0x1807fdd50: add rax, rbx
    rax = t70;

    // 0x1807fdd55: or r8, rcx
    r8 = t71;

    // 0x1807fdd58: sete sil
    rsi = t72;

    // 0x1807fdd66: mov r9, rdi
    r9 = v10025;

    // 0x1807fdd69: xor r9, r8
    r9 = t73;

    // 0x1807fdd6c: imul r9, r8
    r9 = t74;

    // 0x1807fdd70: mov rcx, r9
    rcx = v10306;

    // 0x1807fdd73: shr rcx, 0x3c
    rcx = t75;

    // 0x1807fdd77: mov rbx, r9
    rbx = v10306;

    // 0x1807fdd7a: shr rbx, 0x20
    rbx = t76;

    // 0x1807fdd7e: shr rbx, cl
    rbx = t77;

    // 0x1807fdd81: xor rbx, r9
    rbx = t78;

    // 0x1807fdd84: imul rbx, r8
    rbx = t79;

    // 0x1807fdd88: xor rbx, rdx
    rbx = t80;

    // 0x1807fdd9a: sete dl
    rdx = t81;

    // 0x1807fdd9d: mov rbx, rdx
    rbx = v10370;

    // 0x1807fddaa: mov r9, rdi
    r9 = v10025;

    // 0x1807fddad: xor r9, rdx
    r9 = t82;

    // 0x1807fddb0: imul r9, rdx
    r9 = t83;

    // 0x1807fddb4: mov rcx, r9
    rcx = v10385;

    // 0x1807fddb7: shr rcx, 0x3c
    rcx = t84;

    // 0x1807fddbb: mov r8, r9
    r8 = v10385;

    // 0x1807fddbe: shr r8, 0x20
    r8 = t85;

    // 0x1807fddc2: shr r8, cl
    r8 = t86;

    // 0x1807fddc5: and ebx, esi
    rbx = t87;

    // 0x1807fddce: xor r8, r9
    r8 = t88;

    // 0x1807fddd1: imul r8, rdx
    r8 = t89;

    // 0x1807fdddf: mov r9, rdi
    r9 = v10025;

    // 0x1807fdde2: xor r9, rsi
    r9 = t90;

    // 0x1807fdde5: imul r9, rsi
    r9 = t91;

    // 0x1807fdde9: mov rcx, r9
    rcx = v10455;

    // 0x1807fddec: shr rcx, 0x3c
    rcx = t92;

    // 0x1807fddf0: mov rdx, r9
    rdx = v10455;

    // 0x1807fddf3: shr rdx, 0x20
    rdx = t93;

    // 0x1807fddf7: shr rdx, cl
    rdx = t94;

    // 0x1807fddfa: xor rdx, r9
    rdx = t95;

    // 0x1807fddfd: imul rdx, rsi
    rdx = t96;

    // 0x1807fde01: imul rax, rbx
    rax = t97;

    // 0x1807fde15: mov r15, qword ptr [rbp - 0xa0]
    r15 = v9568;

    // 0x1807fde30: sub rsi, rax
    rsi = t98;

    // 0x1807fde33: imul rsi, rcx
    rsi = v10547;

    // 0x1807fde37: xor r8, rdx
    r8 = t99;

    // 0x1807fde49: sete bl
    rbx = t100;

    // 0x1807fde59: mov r9, rdi
    r9 = v10025;

    // 0x1807fde5c: xor r9, r8
    r9 = t101;

    // 0x1807fde5f: imul r9, r8
    r9 = t102;

    // 0x1807fde63: mov rcx, r9
    rcx = v10603;

    // 0x1807fde66: shr rcx, 0x3c
    rcx = t103;

    // 0x1807fde6a: mov r14, r9
    r14 = v10603;

    // 0x1807fde6d: shr r14, 0x20
    r14 = t104;

    // 0x1807fde71: shr r14, cl
    r14 = t105;

    // 0x1807fde74: xor r14, r9
    r14 = t106;

    // 0x1807fde77: imul r14, r8
    r14 = t107;

    // 0x1807fde7b: and ebx, r15d
    rbx = t108;

    // 0x1807fde7e: xor r14, rdx
    r14 = t109;

    // 0x1807fde91: sete r8b
    r8 = t110;

    // 0x1807fde95: mov r15d, r8d
    r15 = t111;

    // 0x1807fdea6: mov r9, rdi
    r9 = v10025;

    // 0x1807fdea9: mov r13, rdi
    r13 = v10025;

    // 0x1807fdeac: xor r9, r8
    r9 = t112;

    // 0x1807fdeaf: imul r9, r8
    r9 = t113;

    // 0x1807fdeb3: mov rcx, r9
    rcx = v10700;

    // 0x1807fdeb6: shr rcx, 0x3c
    rcx = t114;

    // 0x1807fdeba: mov r14, r9
    r14 = v10700;

    // 0x1807fdebd: shr r14, 0x20
    r14 = t115;

    // 0x1807fdec1: shr r14, cl
    r14 = t116;

    // 0x1807fdec4: xor r14, r9
    r14 = t117;

    // 0x1807fdec7: imul r14, r8
    r14 = t118;

    // 0x1807fdecb: xor r14, rdx
    r14 = t119;

    // 0x1807fdee0: sete dil
    rdi = t120;

    // 0x1807fdee7: mov ecx, r15d
    rcx = t111;

    // 0x1807fdeea: and ecx, edi
    rcx = t121;

    // 0x1807fdeec: and ecx, ebx
    rcx = t122;

    // 0x1807fdeee: mov rdi, rcx
    rdi = v10779;

    // 0x1807fdeff: mov r9, r13
    r9 = v10691;

    // 0x1807fdf02: xor r9, r8
    r9 = t123;

    // 0x1807fdf05: imul r9, r8
    r9 = t124;

    // 0x1807fdf09: mov rcx, r9
    rcx = v10810;

    // 0x1807fdf0c: shr rcx, 0x3c
    rcx = t125;

    // 0x1807fdf10: mov rbx, r9
    rbx = v10810;

    // 0x1807fdf13: shr rbx, 0x20
    rbx = t126;

    // 0x1807fdf17: shr rbx, cl
    rbx = t127;

    // 0x1807fdf1a: xor rbx, r9
    rbx = t128;

    // 0x1807fdf1d: imul rbx, r8
    rbx = t129;

    // 0x1807fdf21: xor rbx, rdx
    rbx = t130;

    // 0x1807fdf2b: add rsi, rax
    rsi = t131;

    // 0x1807fdf2e: mov rax, rbx
    rax = v10850;

    // 0x1807fdf31: sub rax, rsi
    rax = t132;

    // 0x1807fdf3e: add r12, rax
    r12 = t133;

    // 0x1807fdf41: imul r12, rdi
    r12 = t134;

    // 0x1807fdf4f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9732;

    // 0x1807fdf53: mov r9, rdi
    r9 = v10902;

    // 0x1807fdf5d: mov rcx, r9
    rcx = v10913;

    // 0x1807fdf64: mov rdx, r9
    rdx = v10913;

    // 0x1807fdf6e: add r12, rsi
    r12 = t135;

    // 0x1807fdf82: mov r9, rdi
    r9 = v10902;

    // 0x1807fdf85: mov r8, rdi
    r8 = v10902;

    // 0x1807fdf8f: mov rcx, r9
    rcx = v10974;

    // 0x1807fdf96: mov rax, r9
    rax = v10974;

    // 0x1807fdfa7: mov r15, qword ptr [rbp - 0x58]
    r15 = v9170;

    // 0x1807fdfae: mov r13, qword ptr [rbp - 0x48]
    r13 = v9510;

    // 0x1807fdfbf: sub r9, r12
    r9 = t136;

    // 0x1807fdfc9: imul r9, rcx
    r9 = v11029;

    // 0x1807fdfe9: mov rdi, rcx
    rdi = v11088;

    // 0x1807fdffd: mov rsi, r8
    rsi = v10965;

    // 0x1807fe007: mov rcx, rsi
    rcx = v11114;

    // 0x1807fe00e: mov rbx, rsi
    rbx = v11114;

    // 0x1807fe015: shr rbx, cl
    rbx = v11129;

    // 0x1807fe046: mov rsi, r8
    rsi = v10965;

    // 0x1807fe050: mov rcx, rsi
    rcx = v11198;

    // 0x1807fe057: mov r14, rsi
    r14 = v11198;

    // 0x1807fe0a9: mov rsi, r8
    rsi = v10965;

    // 0x1807fe0b3: mov rcx, rsi
    rcx = v11323;

    // 0x1807fe0ba: mov r10, rsi
    r10 = v11323;

    // 0x1807fe0ce: sub r10, r12
    r10 = t137;

    // 0x1807fe0d1: sub r10, r9
    r10 = t138;

    // 0x1807fe0de: add r8, r10
    r8 = t139;

    // 0x1807fe0eb: mov r11, qword ptr [rbp - 0x18]
    r11 = v9378;

    // 0x1807fe0ef: mov rsi, r11
    rsi = v11398;

    // 0x1807fe0f2: xor rsi, rdx
    rsi = v11396;

    // 0x1807fe0f9: mov rcx, rsi
    rcx = v11409;

    // 0x1807fe100: mov rax, rsi
    rax = v11409;

    // 0x1807fe117: mov r14, r11
    r14 = v11398;

    // 0x1807fe11a: xor r14, r10
    r14 = v11445;

    // 0x1807fe121: mov rcx, r14
    rcx = v11456;

    // 0x1807fe128: mov rsi, r14
    rsi = v11456;

    // 0x1807fe14a: mov r10, r11
    r10 = v11398;

    // 0x1807fe14d: xor r10, rdx
    r10 = v11507;

    // 0x1807fe154: mov rcx, r10
    rcx = v11518;

    // 0x1807fe15b: mov r14, r10
    r14 = v11518;

    // 0x1807fe19a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9209;

    // 0x1807fe1a4: lea rdx, [r9 + r8]
    rdx = v11050;

    // 0x1807fe1a8: add rdx, r12
    rdx = t140;

    // 0x1807fe1b5: sub rsi, rdx
    rsi = t141;

    // 0x1807fe1bf: imul rsi, rbx
    rsi = v11630;

    // 0x1807fe1d3: mov r14, r11
    r14 = v11398;

    // 0x1807fe1d6: xor r14, r10
    r14 = v11664;

    // 0x1807fe1dd: mov rcx, r14
    rcx = v11675;

    // 0x1807fe1e4: mov r13, r14
    r13 = v11675;

    // 0x1807fe218: xor r11, r10
    r11 = v11748;

    // 0x1807fe21f: mov rcx, r11
    rcx = v11757;

    // 0x1807fe226: mov r14, r11
    r14 = v11757;

    // 0x1807fe23a: mov r15, qword ptr [rbp - 0x40]
    r15 = v9991;

    // 0x1807fe250: sub r14, r12
    r14 = t142;

    // 0x1807fe253: sub r14, r9
    r14 = t143;

    // 0x1807fe256: sub r14, r8
    r14 = v11822;

    // 0x1807fe259: sub r14, rsi
    r14 = t144;

    // 0x1807fe266: add rax, r14
    rax = t145;

    // 0x1807fe26e: add rdx, qword ptr [rbp - 0xd8]
    rdx = t146;

    // 0x1807fe275: add rdx, rsi
    rdx = t147;

    // 0x1807fe282: add rcx, rdx
    rcx = t148;

    // 0x1807fe28d: add rcx, rax
    rcx = v11883;

    // 0x1807fe294: mov r8, qword ptr [rbp - 0x98]
    r8 = v9365;

    // 0x1807fe29b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9274;

    // 0x1807fe29f: sub rsi, r8
    rsi = v11927;

    // 0x1807fe2a2: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10415;

    // 0x1807fe2a9: or r12, qword ptr [rbp - 0xb0]
    r12 = t149;

    // 0x1807fe2b0: or r12, qword ptr [rbp - 0x60]
    r12 = t150;

    // 0x1807fe2b4: mov rax, r12
    rax = v11946;

    // 0x1807fe2be: imul rax, rsi
    rax = t151;

    // 0x1807fe2c2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9326;

    // 0x1807fe2c9: sub rcx, r8
    rcx = v11970;

    // 0x1807fe2cc: sub rcx, rax
    rcx = t152;

    // 0x1807fe2cf: mov rdx, rsi
    rdx = v11929;

    // 0x1807fe2d2: sub rdx, rax
    rdx = t153;

    // 0x1807fe2d5: add rax, r8
    rax = v11966;

    // 0x1807fe2d8: imul rcx, qword ptr [rbp - 0x50]
    rcx = v11980;

    // 0x1807fe2dd: add rax, rcx
    rax = t154;

    // 0x1807fe2e0: sub rdx, rcx
    rdx = t155;

    // 0x1807fe2e3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11638;

    // 0x1807fe2e7: or rcx, rdi
    rcx = v12026;

    // 0x1807fe2ee: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11585;

    // 0x1807fe2f2: or rsi, rcx
    rsi = v12028;

    // 0x1807fe2f9: imul rdx, rsi
    rdx = v12018;

    // 0x1807fe2fd: add rdx, rax
    rdx = t156;

    // 0x1807fe304: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9732;

    // 0x1807fe30a: mov r10, qword ptr [rbp - 0x30]
    r10 = v9339;

    // 0x1807fe31b: mov rax, qword ptr [rbp - 0x10]
    rax = v9300;

    // 0x1807fe31f: sub rax, rsi
    rax = t157;

    // 0x1807fe326: imul r12, rax
    r12 = t158;

    // 0x1807fe332: mov rax, rsi
    rax = v12089;

    // 0x1807fe33e: mov rbx, r10
    rbx = v12093;

    // 0x1807fe345: mov r9, rsi
    r9 = v12089;

    // 0x1807fe381: or r11, r14
    r11 = v12276;

    // 0x1807fe384: lea r14, [r12 + rax]
    r14 = t159;

    // 0x1807fe3ea: or r9, rax
    r9 = v12474;

    // 0x1807fe3ed: mov r15, qword ptr [rbp - 0x10]
    r15 = v12116;

    // 0x1807fe3f1: sub r15, r12
    r15 = t160;

    // 0x1807fe3ff: mov r8, rdi
    r8 = v12511;

    // 0x1807fe402: mov rbx, qword ptr [rbp - 0x128]
    rbx = v9189;

    // 0x1807fe409: or r8, rbx
    r8 = v12520;

    // 0x1807fe40c: mov r11, qword ptr [rbp - 0x20]
    r11 = v12028;

    // 0x1807fe410: mov rcx, r11
    rcx = v12529;

    // 0x1807fe413: or rcx, r8
    rcx = v12531;

    // 0x1807fe416: or rcx, qword ptr [rbp - 0x28]
    rcx = v12533;

    // 0x1807fe41a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9339;

    // 0x1807fe41e: sub rdx, r9
    rdx = v12547;

    // 0x1807fe425: add rdx, r9
    rdx = v12481;

    // 0x1807fe42c: sub r9, r14
    r9 = t161;

    // 0x1807fe42f: mov r12, qword ptr [rbp - 0x50]
    r12 = v11037;

    // 0x1807fe433: imul r9, r12
    r9 = v12580;

    // 0x1807fe437: add r14, r9
    r14 = t162;

    // 0x1807fe43a: sub r15, r9
    r15 = t163;

    // 0x1807fe43d: mov rax, qword ptr [rbp - 0x38]
    rax = v12048;

    // 0x1807fe441: imul r15, rax
    r15 = v12602;

    // 0x1807fe445: add r15, r14
    r15 = t164;

    // 0x1807fe448: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9430;

    // 0x1807fe44f: mov r10, qword ptr [rbp - 0x130]
    r10 = v9313;

    // 0x1807fe456: sub r10, r9
    r10 = v12626;

    // 0x1807fe459: mov r13, qword ptr [rbp - 0xe0]
    r13 = v11946;

    // 0x1807fe460: mov rcx, r13
    rcx = v12636;

    // 0x1807fe463: imul rcx, r10
    rcx = t165;

    // 0x1807fe475: sub rdx, r9
    rdx = v12646;

    // 0x1807fe478: sub rdx, rcx
    rdx = t166;

    // 0x1807fe485: add rsi, rdx
    rsi = t167;

    // 0x1807fe488: sub r10, rcx
    r10 = t168;

    // 0x1807fe48b: add rcx, r9
    rcx = v12640;

    // 0x1807fe48e: imul rsi, r12
    rsi = v12671;

    // 0x1807fe492: mov r14, r12
    r14 = v12588;

    // 0x1807fe495: add rcx, rsi
    rcx = t169;

    // 0x1807fe498: sub r10, rsi
    r10 = t170;

    // 0x1807fe49b: imul r10, rax
    r10 = v12709;

    // 0x1807fe49f: add r10, rcx
    r10 = t171;

    // 0x1807fe4a2: mov rsi, r10
    rsi = v12721;

    // 0x1807fe4a5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9482;

    // 0x1807fe4ac: mov rcx, r10
    rcx = v12731;

    // 0x1807fe4af: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9326;

    // 0x1807fe4b6: sub rcx, rdx
    rcx = t172;

    // 0x1807fe4b9: imul rcx, r11
    rcx = v12737;

    // 0x1807fe4bd: add rcx, rdx
    rcx = t173;

    // 0x1807fe4c0: mov r12, qword ptr [rbp - 0x140]
    r12 = v9352;

    // 0x1807fe4c7: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9404;

    // 0x1807fe4ce: sub r12, rdx
    r12 = v12757;

    // 0x1807fe4d1: mov r9, r13
    r9 = v12636;

    // 0x1807fe4d4: imul r9, r12
    r9 = t174;

    // 0x1807fe4d8: mov r13, qword ptr [rbp - 0x148]
    r13 = v9261;

    // 0x1807fe4df: sub r13, rdx
    r13 = v12775;

    // 0x1807fe4e2: add rdx, r9
    rdx = v12771;

    // 0x1807fe4e5: sub r13, r9
    r13 = t175;

    // 0x1807fe4e8: sub r12, r9
    r12 = t176;

    // 0x1807fe4eb: imul r13, r14
    r13 = v12793;

    // 0x1807fe4ef: add rdx, r13
    rdx = t177;

    // 0x1807fe4f2: sub r12, r13
    r12 = t178;

    // 0x1807fe4f5: imul r12, rax
    r12 = v12821;

    // 0x1807fe4f9: add r12, rdx
    r12 = t179;

    // 0x1807fe4fc: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11283;

    // 0x1807fe511: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11906;

    // 0x1807fe515: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8956;

    // 0x1807fe51f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12070;

    // 0x1807fe539: mov rax, qword ptr [rbp - 0x30]
    rax = v12561;

    // 0x1807fe54b: setne cl
    rcx = t180;

    // 0x1807fe54e: mov rdx, rbx
    rdx = v12520;

    // 0x1807fe559: or r8, r11
    r8 = v12529;

    // 0x1807fe566: imul rcx, r8
    rcx = v12969;

    // 0x1807fe586: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9391;

    // 0x1807fe58d: mov r15, qword ptr [rbp - 0xc0]
    r15 = v9430;

    // 0x1807fe598: sub rcx, r15
    rcx = v13000;

    // 0x1807fe59b: mov rax, qword ptr [rbp - 0x150]
    rax = v9536;

    // 0x1807fe5a2: or rdi, rax
    rdi = v13016;

    // 0x1807fe5a5: or rdi, r14
    rdi = v12699;

    // 0x1807fe5a8: or rdi, qword ptr [rbp - 0x60]
    rdi = t181;

    // 0x1807fe5ac: or rdi, r11
    rdi = t182;

    // 0x1807fe5af: mov r8, qword ptr [rbp - 0x28]
    r8 = v11585;

    // 0x1807fe5b3: or rdi, r8
    rdi = v13039;

    // 0x1807fe5ba: add rdi, r15
    rdi = v13004;

    // 0x1807fe5c4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9417;

    // 0x1807fe5cb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v9929;

    // 0x1807fe5d2: sub rsi, rdx
    rsi = t183;

    // 0x1807fe5d5: imul rsi, r14
    rsi = v13082;

    // 0x1807fe5e3: imul rcx, rdx
    rcx = t184;

    // 0x1807fe5e7: sub rcx, rsi
    rcx = t185;

    // 0x1807fe5ee: add rcx, rsi
    rcx = v13090;

    // 0x1807fe5f1: add rdx, rcx
    rdx = t186;

    // 0x1807fe5f4: neg rcx
    rcx = t187;

    // 0x1807fe5f7: imul rcx, r11
    rcx = v13128;

    // 0x1807fe5fb: add rcx, rdx
    rcx = t188;

    // 0x1807fe608: mov r12, qword ptr [rbp - 0x158]
    r12 = v9456;

    // 0x1807fe615: or r8, rdx
    r8 = v13152;

    // 0x1807fe618: sub r12, r8
    r12 = v13150;

    // 0x1807fe61b: mov r10, qword ptr [rbp - 0x160]
    r10 = v9443;

    // 0x1807fe622: mov rdi, r10
    rdi = v13176;

    // 0x1807fe625: sbb rdi, r10
    rdi = v13178;

    // 0x1807fe635: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9170;

    // 0x1807fe63d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9510;

    // 0x1807fe643: mov r11, qword ptr [rbp - 0x88]
    r11 = v9209;

    // 0x1807fe651: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11088;

    // 0x1807fe65a: mov rdx, rax
    rdx = v13016;

    // 0x1807fe666: or rax, rcx
    rax = v13221;

    // 0x1807fe66c: or rax, qword ptr [rbp - 0x40]
    rax = v13273;

    // 0x1807fe670: mov ebx, dword ptr [rbp - 0x70]
    rbx = t189;

    // 0x1807fe673: mov ecx, ebx
    rcx = t189;

    // 0x1807fe675: mov r11d, dword ptr [rbp - 0x78]
    r11 = t190;

    // 0x1807fe679: and cl, r11b
    rcx = t191;

    // 0x1807fe67c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9568;

    // 0x1807fe686: and dl, cl
    rdx = t192;

    // 0x1807fe688: movzx ecx, dl
    rcx = t193;

    // 0x1807fe68b: mov r13d, dword ptr [rbp - 0x74]
    r13 = t194;

    // 0x1807fe68f: and ecx, r13d
    rcx = t195;

    // 0x1807fe692: or rax, rcx
    rax = t196;

    // 0x1807fe695: or rax, rsi
    rax = v13328;

    // 0x1807fe69f: add rdx, rdi
    rdx = v13342;

    // 0x1807fe6a2: add rax, r8
    rax = v13161;

    // 0x1807fe6c0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9074;

    // 0x1807fe6ca: add rax, qword ptr [rbp - 0x120]
    rax = t197;

    // 0x1807fe6d1: mov ecx, ebx
    rcx = t189;

    // 0x1807fe6d3: and ecx, r14d
    rcx = t198;

    // 0x1807fe6d6: mov ebx, r13d
    rbx = t194;

    // 0x1807fe6d9: and ebx, r11d
    rbx = t199;

    // 0x1807fe6dc: and ebx, ecx
    rbx = t200;

    // 0x1807fe6de: sub r15d, eax
    r15 = t201;

    // 0x1807fe6e1: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10527;

    // 0x1807fe6e8: imul r15d, r8d
    r15 = t201;

    // 0x1807fe6ec: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9482;

    // 0x1807fe6f5: sub ecx, eax
    rcx = t202;

    // 0x1807fe6fd: add ecx, r15d
    rcx = t201;

    // 0x1807fe700: add ecx, eax
    rcx = t203;

    // 0x1807fe709: mov r10, qword ptr [rbp - 0x168]
    r10 = v9287;

    // 0x1807fe720: shr rax, 0x20
    rax = t204;

    // 0x1807fe726: sub edx, eax
    rdx = t205;

    // 0x1807fe728: imul edx, r8d
    rdx = t205;

    // 0x1807fe730: sub edi, eax
    rdi = t206;

    // 0x1807fe732: add eax, edx
    rax = t207;

    // 0x1807fe734: sub edi, edx
    rdi = t208;

    // 0x1807fe736: mov rdx, rdi
    rdx = v13577;

    // 0x1807fe739: imul edx, ebx
    rdx = t209;

    // 0x1807fe73c: add edx, eax
    rdx = t210;

    // 0x1807fe749: mov rdx, qword ptr [rbp - 0x170]
    rdx = v9469;

    // 0x1807fe750: mov rax, rdx
    rax = v13615;

    // 0x1807fe755: imul edx, ebx
    rdx = t211;

    // 0x1807fe758: add edx, ecx
    rdx = t212;

    // 0x1807fe779: add rax, qword ptr [rbp - 0x118]
    rax = t213;

    // 0x1807fe791: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10415;

    // 0x1807fe798: imul rax, rcx
    rax = t214;

    // 0x1807fe7a6: imul rdx, rcx
    rdx = t215;

    // 0x1807fe7b4: add rcx, rdx
    rcx = t216;

    // 0x1807fe7b7: imul rcx, r8
    rcx = v13707;

    // 0x1807fe7bb: sub rdx, rcx
    rdx = t217;

    // 0x1807fe7c8: add rsi, rdx
    rsi = t218;

    // 0x1807fe7cb: imul rsi, qword ptr [rbp - 0x60]
    rsi = t219;

    // 0x1807fe7d0: mov r8, qword ptr [rbp - 0x28]
    r8 = v11585;

    // 0x1807fe7d4: or r8, qword ptr [rbp - 0x50]
    r8 = v11037;

    // 0x1807fe7d8: sub rdx, rsi
    rdx = t220;

    // 0x1807fe7e5: add rdi, rdx
    rdi = t221;

    // 0x1807fe7e8: imul rdi, r8
    rdi = v13760;

    // 0x1807fe7ec: sub rdx, rdi
    rdx = t222;

    // 0x1807fe7f9: add r8, rdx
    r8 = t223;

    // 0x1807fe7fc: imul r8, qword ptr [rbp - 0x20]
    r8 = v13782;

    // 0x1807fe801: add rax, r10
    rax = t224;

    // 0x1807fe804: add rax, rcx
    rax = t225;

    // 0x1807fe807: add rax, rsi
    rax = t226;

    // 0x1807fe80a: add rax, rdi
    rax = t227;

    // 0x1807fe80d: add rax, r8
    rax = t228;

    // 0x1807fe81a: add rcx, rax
    rcx = t229;

    // 0x1807fe81d: add rcx, qword ptr [rbp - 0x18]
    rcx = t230;

    // 0x1807fe821: mov r12, r9
    r12 = v12859;

    // 0x1807fe82b: pop rbp
    rbp = v8139;

    // 0x1803dccb7: mov rsp, r12
    rsp = v13852;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12872;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12616;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12729;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12749;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12918;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12833;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12985;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13059;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13140;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dccc7: ret
    rsp = 0x7fff001ff360;

    // 0x1803b210c: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2111;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee7f = t238;
    *(uint8_t*)0x7fff001fee7e = t239;
    *(uint8_t*)0x7fff001fee7d = t240;
    *(uint8_t*)0x7fff001fee7c = t241;
    *(uint8_t*)0x7fff001fee7b = t242;
    *(uint8_t*)0x7fff001fee7a = t243;
    *(uint8_t*)0x7fff001fee79 = t244;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001feebf = t252;
    *(uint8_t*)0x7fff001feebe = t253;
    *(uint8_t*)0x7fff001feebd = t254;
    *(uint8_t*)0x7fff001feebc = t255;
    *(uint8_t*)0x7fff001feebb = t256;
    *(uint8_t*)0x7fff001feeba = t257;
    *(uint8_t*)0x7fff001feeb9 = t258;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t259;
    *(uint8_t*)0x7fff001feec6 = t260;
    *(uint8_t*)0x7fff001feec5 = t261;
    *(uint8_t*)0x7fff001feec4 = t262;
    *(uint8_t*)0x7fff001feec3 = t263;
    *(uint8_t*)0x7fff001feec2 = t264;
    *(uint8_t*)0x7fff001feec1 = t265;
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
    *(uint8_t*)0x7fff001feee7 = t266;
    *(uint8_t*)0x7fff001feee6 = t267;
    *(uint8_t*)0x7fff001feee5 = t268;
    *(uint8_t*)0x7fff001feee4 = t269;
    *(uint8_t*)0x7fff001feee3 = t270;
    *(uint8_t*)0x7fff001feee2 = t271;
    *(uint8_t*)0x7fff001feee1 = t272;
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
    *(uint8_t*)0x7fff001feeff = t273;
    *(uint8_t*)0x7fff001feefe = t274;
    *(uint8_t*)0x7fff001feefd = t275;
    *(uint8_t*)0x7fff001feefc = t276;
    *(uint8_t*)0x7fff001feefb = t277;
    *(uint8_t*)0x7fff001feefa = t278;
    *(uint8_t*)0x7fff001feef9 = t279;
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
    *(uint8_t*)0x7fff001fef0f = t280;
    *(uint8_t*)0x7fff001fef0e = t281;
    *(uint8_t*)0x7fff001fef0d = t282;
    *(uint8_t*)0x7fff001fef0c = t283;
    *(uint8_t*)0x7fff001fef0b = t284;
    *(uint8_t*)0x7fff001fef0a = t285;
    *(uint8_t*)0x7fff001fef09 = t286;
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
    *(uint8_t*)0x7fff001fef37 = t287;
    *(uint8_t*)0x7fff001fef36 = t288;
    *(uint8_t*)0x7fff001fef35 = t289;
    *(uint8_t*)0x7fff001fef34 = t290;
    *(uint8_t*)0x7fff001fef33 = t291;
    *(uint8_t*)0x7fff001fef32 = t292;
    *(uint8_t*)0x7fff001fef31 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef7f = t301;
    *(uint8_t*)0x7fff001fef7e = t302;
    *(uint8_t*)0x7fff001fef7d = t303;
    *(uint8_t*)0x7fff001fef7c = t304;
    *(uint8_t*)0x7fff001fef7b = t305;
    *(uint8_t*)0x7fff001fef7a = t306;
    *(uint8_t*)0x7fff001fef79 = t307;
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
    *(uint8_t*)0x7fff001fefbf = t308;
    *(uint8_t*)0x7fff001fefbe = t309;
    *(uint8_t*)0x7fff001fefbd = t310;
    *(uint8_t*)0x7fff001fefbc = t311;
    *(uint8_t*)0x7fff001fefbb = t312;
    *(uint8_t*)0x7fff001fefba = t313;
    *(uint8_t*)0x7fff001fefb9 = t314;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b211b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181072ac0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181072ad1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c9aab4: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c9aac6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x1b;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x2;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0xa0;
    *(uint8_t*)0x7fff001fed7a = 0x3d;
    *(uint8_t*)0x7fff001fed79 = 0x5;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x180c9aad2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t315;
    *(uint8_t*)0x7fff001fedfe = t316;
    *(uint8_t*)0x7fff001fedfd = t317;
    *(uint8_t*)0x7fff001fedfc = t318;
    *(uint8_t*)0x7fff001fedfb = t319;
    *(uint8_t*)0x7fff001fedfa = t320;
    *(uint8_t*)0x7fff001fedf9 = t321;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x180c9aadb: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t322;
    *(uint8_t*)0x7fff001fecce = t323;
    *(uint8_t*)0x7fff001feccd = t324;
    *(uint8_t*)0x7fff001feccc = t325;
    *(uint8_t*)0x7fff001feccb = t326;
    *(uint8_t*)0x7fff001fecca = t327;
    *(uint8_t*)0x7fff001fecc9 = t328;
    *(uint64_t*)0x7fff001fecc8 = v2820;

    // 0x180c9ab09: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfb1ae020ace19cd3;

    // 0x180c9ab1c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfb1ae020ace19cd4;

    // 0x180c9ab47: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v2909;

    // 0x180c9ab5c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t329;
    *(uint8_t*)0x7fff001fecd6 = t330;
    *(uint8_t*)0x7fff001fecd5 = t331;
    *(uint8_t*)0x7fff001fecd4 = t332;
    *(uint8_t*)0x7fff001fecd3 = t333;
    *(uint8_t*)0x7fff001fecd2 = t334;
    *(uint8_t*)0x7fff001fecd1 = t335;
    *(uint64_t*)0x7fff001fecd0 = v2942;

    // 0x180c9ab6a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t336;
    *(uint8_t*)0x7fff001fecc6 = t337;
    *(uint8_t*)0x7fff001fecc5 = t338;
    *(uint8_t*)0x7fff001fecc4 = t339;
    *(uint8_t*)0x7fff001fecc3 = t340;
    *(uint8_t*)0x7fff001fecc2 = t341;
    *(uint8_t*)0x7fff001fecc1 = t342;
    *(uint64_t*)0x7fff001fecc0 = v2955;

    // 0x180c9ab78: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t343;
    *(uint8_t*)0x7fff001fecbe = t344;
    *(uint8_t*)0x7fff001fecbd = t345;
    *(uint8_t*)0x7fff001fecbc = t346;
    *(uint8_t*)0x7fff001fecbb = t347;
    *(uint8_t*)0x7fff001fecba = t348;
    *(uint8_t*)0x7fff001fecb9 = t349;
    *(uint64_t*)0x7fff001fecb8 = v2968;

    // 0x180c9ab86: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t350;
    *(uint8_t*)0x7fff001fecae = t351;
    *(uint8_t*)0x7fff001fecad = t352;
    *(uint8_t*)0x7fff001fecac = t353;
    *(uint8_t*)0x7fff001fecab = t354;
    *(uint8_t*)0x7fff001fecaa = t355;
    *(uint8_t*)0x7fff001feca9 = t356;
    *(uint64_t*)0x7fff001feca8 = v2981;

    // 0x180c9ab94: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t357;
    *(uint8_t*)0x7fff001fedbe = t358;
    *(uint8_t*)0x7fff001fedbd = t359;
    *(uint8_t*)0x7fff001fedbc = t360;
    *(uint8_t*)0x7fff001fedbb = t361;
    *(uint8_t*)0x7fff001fedba = t362;
    *(uint8_t*)0x7fff001fedb9 = t363;
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x180c9ab9f: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v3007;

    // 0x180c9abad: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t364;
    *(uint8_t*)0x7fff001fec96 = t365;
    *(uint8_t*)0x7fff001fec95 = t366;
    *(uint8_t*)0x7fff001fec94 = t367;
    *(uint8_t*)0x7fff001fec93 = t368;
    *(uint8_t*)0x7fff001fec92 = t369;
    *(uint8_t*)0x7fff001fec91 = t370;
    *(uint64_t*)0x7fff001fec90 = v3020;

    // 0x180c9abbb: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t371;
    *(uint8_t*)0x7fff001fecb6 = t372;
    *(uint8_t*)0x7fff001fecb5 = t373;
    *(uint8_t*)0x7fff001fecb4 = t374;
    *(uint8_t*)0x7fff001fecb3 = t375;
    *(uint8_t*)0x7fff001fecb2 = t376;
    *(uint8_t*)0x7fff001fecb1 = t377;
    *(uint64_t*)0x7fff001fecb0 = v3033;

    // 0x180c9abc9: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3046;

    // 0x180c9abd7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3059;

    // 0x180c9abe5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x180c9abf0: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t378;
    *(uint8_t*)0x7fff001fed76 = t379;
    *(uint8_t*)0x7fff001fed75 = t380;
    *(uint8_t*)0x7fff001fed74 = t381;
    *(uint8_t*)0x7fff001fed73 = t382;
    *(uint8_t*)0x7fff001fed72 = t383;
    *(uint8_t*)0x7fff001fed71 = t384;
    *(uint64_t*)0x7fff001fed70 = v3085;

    // 0x180c9ac3e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3153;

    // 0x180c9ac6f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3207;

    // 0x180c9ac9d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3267;

    // 0x180c9accb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3327;

    // 0x180c9acf9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3387;

    // 0x180c9ad27: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3447;

    // 0x180c9ad58: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3509;

    // 0x180c9ad83: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2875;

    // 0x180c9ad96: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xd83827e4eca703d9;

    // 0x180c9ad9d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3591;

    // 0x180c9adb0: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xd83827e4eca703da;

    // 0x180c9adf0: cmp rax, r13
    *(bytes<0>*)<sym> = 0x8c27b7756f4635b2;

    // 0x180c9adf7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3697;

    // 0x180c9ae38: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3798;

    // 0x180c9ae56: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3824;

    // 0x180c9aecb: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3621;

    // 0x180c9aed9: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xec;
    *(uint64_t*)0x7fff001fed28 = v3977;

    // 0x180c9aef3: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2833;

    // 0x180c9af0d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf3;
    *(uint8_t*)0x7fff001fed86 = 0x41;
    *(uint8_t*)0x7fff001fed85 = 0x14;
    *(uint8_t*)0x7fff001fed84 = 0xb4;
    *(uint8_t*)0x7fff001fed83 = 0x53;
    *(uint8_t*)0x7fff001fed82 = 0xb8;
    *(uint8_t*)0x7fff001fed81 = 0x8b;
    *(uint64_t*)0x7fff001fed80 = v4037;

    // 0x180c9af21: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x1c;
    *(uint8_t*)0x7fff001fedf6 = 0x57;
    *(uint8_t*)0x7fff001fedf5 = 0xa2;
    *(uint8_t*)0x7fff001fedf4 = 0x9c;
    *(uint8_t*)0x7fff001fedf3 = 0xc0;
    *(uint8_t*)0x7fff001fedf2 = 0xc0;
    *(uint8_t*)0x7fff001fedf1 = 0xb4;
    *(uint64_t*)0x7fff001fedf0 = v3942;

    // 0x180c9af25: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x7;
    *(uint8_t*)0x7fff001fecde = 0xdf;
    *(uint8_t*)0x7fff001fecdd = 0xc1;
    *(uint8_t*)0x7fff001fecdc = 0x58;
    *(uint8_t*)0x7fff001fecdb = 0x9e;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0x25;
    *(uint64_t*)0x7fff001fecd8 = v4060;

    // 0x180c9af58: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xf3;
    *(uint8_t*)0x7fff001fed36 = 0x41;
    *(uint8_t*)0x7fff001fed35 = 0x14;
    *(uint8_t*)0x7fff001fed34 = 0xb4;
    *(uint8_t*)0x7fff001fed33 = 0x53;
    *(uint8_t*)0x7fff001fed32 = 0xb8;
    *(uint8_t*)0x7fff001fed31 = 0x8b;
    *(uint64_t*)0x7fff001fed30 = v4149;

    // 0x180c9b04d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4425;

    // 0x180c9b099: cmp r13, rax
    *(bytes<0>*)<sym> = 0x14a997c11f908cc8;

    // 0x180c9b161: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4739;

    // 0x180c9b17c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x1b;
    *(uint8_t*)0x7fff001fed8e = 0x98;
    *(uint8_t*)0x7fff001fed8d = 0x2;
    *(uint8_t*)0x7fff001fed8c = 0x73;
    *(uint8_t*)0x7fff001fed8b = 0xa0;
    *(uint8_t*)0x7fff001fed8a = 0x3d;
    *(uint8_t*)0x7fff001fed89 = 0x5;
    *(uint64_t*)0x7fff001fed88 = v4769;

    // 0x180c9b189: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4788;

    // 0x180c9b1de: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc0899d629f8a4b51;

    // 0x180c9b1f3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4909;

    // 0x180c9b20c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4926;

    // 0x180c9b225: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4943;

    // 0x180c9b23e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4960;

    // 0x180c9b257: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4977;

    // 0x180c9b270: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4994;

    // 0x180c9b296: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5017;

    // 0x180c9b2cc: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x5b;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0x3a;
    *(uint8_t*)0x7fff001feddc = 0x25;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0xfc;
    *(uint8_t*)0x7fff001fedd9 = 0x9c;
    *(uint64_t*)0x7fff001fedd8 = v5088;

    // 0x180c9b33f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5236;

    // 0x180c9b356: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180c9b370: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5293;

    // 0x180c9b388: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3194f620988b356c;

    // 0x180c9b38f: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c9b3ce: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x91b9f5a40894395e;

    // 0x180c9b3d8: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180c9b3eb: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5009;

    // 0x180c9b426: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe4041972a2749de5;

    // 0x180c9b42f: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180c9b461: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xd1;
    *(uint8_t*)0x7fff001fed06 = 0xf7;
    *(uint8_t*)0x7fff001fed05 = 0xdf;
    *(uint8_t*)0x7fff001fed04 = 0x3b;
    *(uint8_t*)0x7fff001fed03 = 0x7a;
    *(uint8_t*)0x7fff001fed02 = 0xa0;
    *(uint8_t*)0x7fff001fed01 = 0x8c;
    *(uint64_t*)0x7fff001fed00 = v5583;

    // 0x180c9b468: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5291;

    // 0x180c9b473: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5310;

    // 0x180c9b491: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5645;

    // 0x180c9b49d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5667;

    // 0x180c9b520: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5815;

    // 0x180c9b538: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8be5c485eefc9442;

    // 0x180c9b53f: mov dword ptr [rbp - 0x80], r11d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c9b57c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf61495b6295e68fa;

    // 0x180c9b582: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c9b5b9: mov qword ptr [rsi + rcx], r15
    *(uint64_t*)0x7fff001fec70 = v5983;

    // 0x180c9b5dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x161a1f5b55cb466d;

    // 0x180c9b5e4: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180c9b621: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001fec77 = 0xf3;
    *(uint8_t*)0x7fff001fec76 = 0x41;
    *(uint8_t*)0x7fff001fec75 = 0x14;
    *(uint8_t*)0x7fff001fec74 = 0xb4;
    *(uint8_t*)0x7fff001fec73 = 0x53;
    *(uint8_t*)0x7fff001fec72 = 0xb8;
    *(uint8_t*)0x7fff001fec71 = 0x8b;
    *(uint64_t*)0x7fff001fec70 = v6100;

    // 0x180c9b682: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6219;

    // 0x180c9b68c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x69;
    *(uint8_t*)0x7fff001fede6 = 0xeb;
    *(uint8_t*)0x7fff001fede5 = 0xa8;
    *(uint8_t*)0x7fff001fede4 = 0x23;
    *(uint8_t*)0x7fff001fede3 = 0x6e;
    *(uint8_t*)0x7fff001fede2 = 0xae;
    *(uint8_t*)0x7fff001fede1 = 0xf5;
    *(uint64_t*)0x7fff001fede0 = v6243;

    // 0x180c9b70b: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6392;

    // 0x180c9b719: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0x69;
    *(uint8_t*)0x7fff001fee46 = 0xeb;
    *(uint8_t*)0x7fff001fee45 = 0xa8;
    *(uint8_t*)0x7fff001fee44 = 0x23;
    *(uint8_t*)0x7fff001fee43 = 0x6e;
    *(uint8_t*)0x7fff001fee42 = 0xae;
    *(uint8_t*)0x7fff001fee41 = 0xf5;
    *(uint64_t*)0x7fff001fee40 = v6251;

    // 0x180c9b71d: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6414;

    // 0x180c9b751: mov qword ptr [r13 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t385;
    *(uint8_t*)0x7fff001fee7e = t386;
    *(uint8_t*)0x7fff001fee7d = t387;
    *(uint8_t*)0x7fff001fee7c = t388;
    *(uint8_t*)0x7fff001fee7b = t389;
    *(uint8_t*)0x7fff001fee7a = t390;
    *(uint8_t*)0x7fff001fee79 = t391;
    *(uint64_t*)0x7fff001fee78 = v6498;

    // 0x180c9b7fe: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t392;
    *(uint8_t*)0x7fff001feebe = t393;
    *(uint8_t*)0x7fff001feebd = t394;
    *(uint8_t*)0x7fff001feebc = t395;
    *(uint8_t*)0x7fff001feebb = t396;
    *(uint8_t*)0x7fff001feeba = t397;
    *(uint8_t*)0x7fff001feeb9 = t398;
    *(uint64_t*)0x7fff001feeb8 = v6704;

    // 0x180c9b872: mov qword ptr [r13 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t399;
    *(uint8_t*)0x7fff001feec6 = t400;
    *(uint8_t*)0x7fff001feec5 = t401;
    *(uint8_t*)0x7fff001feec4 = t402;
    *(uint8_t*)0x7fff001feec3 = t403;
    *(uint8_t*)0x7fff001feec2 = t404;
    *(uint8_t*)0x7fff001feec1 = t405;
    *(uint64_t*)0x7fff001feec0 = v6847;

    // 0x180c9b89a: mov qword ptr [r13 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6898;

    // 0x180c9b8b9: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t406;
    *(uint8_t*)0x7fff001fef0e = t407;
    *(uint8_t*)0x7fff001fef0d = t408;
    *(uint8_t*)0x7fff001fef0c = t409;
    *(uint8_t*)0x7fff001fef0b = t410;
    *(uint8_t*)0x7fff001fef0a = t411;
    *(uint8_t*)0x7fff001fef09 = t412;
    *(uint64_t*)0x7fff001fef08 = v6933;

    // 0x180c9b90e: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x180c9b92d: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7079;

    // 0x180c9b9a8: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7246;

    // 0x180c9b9c3: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7281;

    // 0x180c9ba4e: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7451;

    // 0x180c9ba55: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7459;

    // 0x180c9ba5c: mov eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t413;

    // 0x180c9bae7: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v7660;

    // 0x180c9bb06: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7695;

    // 0x180c9bb4d: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7774;

    // 0x180c9bb82: mov qword ptr [r13 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v7826;

    // 0x180c9bbc8: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0xef;
    *(uint64_t*)0x7fff001fefe8 = v7899;

    // 0x180c9bbe3: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xa3;
    *(uint8_t*)0x7fff001feff6 = 0x36;
    *(uint8_t*)0x7fff001feff5 = 0x24;
    *(uint8_t*)0x7fff001feff4 = 0xb0;
    *(uint8_t*)0x7fff001feff3 = 0x4e;
    *(uint8_t*)0x7fff001feff2 = 0x5a;
    *(uint8_t*)0x7fff001feff1 = 0x2;
    *(uint64_t*)0x7fff001feff0 = v7928;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v8143;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t418;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff317 = v7704;
    *(uint8_t*)0x7fff001ff316 = v7705;
    *(uint8_t*)0x7fff001ff315 = v7706;
    *(uint8_t*)0x7fff001ff314 = v7707;
    *(uint8_t*)0x7fff001ff313 = v7708;
    *(uint8_t*)0x7fff001ff312 = v7709;
    *(uint8_t*)0x7fff001ff311 = v7710;
    *(uint8_t*)0x7fff001ff310 = v7711;
    *(uint8_t*)0x7fff001ff30f = v7669;
    *(uint8_t*)0x7fff001ff30e = v7670;
    *(uint8_t*)0x7fff001ff30d = v7671;
    *(uint8_t*)0x7fff001ff30c = v7672;
    *(uint8_t*)0x7fff001ff30b = v7673;
    *(uint8_t*)0x7fff001ff30a = v7674;
    *(uint8_t*)0x7fff001ff309 = v7675;
    *(uint128_t*)0x7fff001ff308 = v8229;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t419;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff267 = v6942;
    *(uint8_t*)0x7fff001ff266 = v6943;
    *(uint8_t*)0x7fff001ff265 = v6944;
    *(uint8_t*)0x7fff001ff264 = v6945;
    *(uint8_t*)0x7fff001ff263 = v6946;
    *(uint8_t*)0x7fff001ff262 = v6947;
    *(uint8_t*)0x7fff001ff261 = v6948;
    *(uint8_t*)0x7fff001ff25f = v2401;
    *(uint8_t*)0x7fff001ff25e = v2402;
    *(uint8_t*)0x7fff001ff25d = v2403;
    *(uint8_t*)0x7fff001ff25c = v2404;
    *(uint8_t*)0x7fff001ff25b = v2405;
    *(uint8_t*)0x7fff001ff25a = v2406;
    *(uint8_t*)0x7fff001ff259 = v2407;
    *(uint128_t*)0x7fff001ff258 = v8560;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t420;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v2365;
    *(uint8_t*)0x7fff001ff246 = v2366;
    *(uint8_t*)0x7fff001ff245 = v2367;
    *(uint8_t*)0x7fff001ff244 = v2368;
    *(uint8_t*)0x7fff001ff243 = v2369;
    *(uint8_t*)0x7fff001ff242 = v2370;
    *(uint8_t*)0x7fff001ff241 = v2371;
    *(uint8_t*)0x7fff001ff240 = v2372;
    *(uint8_t*)0x7fff001ff23f = v2346;
    *(uint8_t*)0x7fff001ff23e = v2347;
    *(uint8_t*)0x7fff001ff23d = v2348;
    *(uint8_t*)0x7fff001ff23c = v2349;
    *(uint8_t*)0x7fff001ff23b = v2350;
    *(uint8_t*)0x7fff001ff23a = v2351;
    *(uint8_t*)0x7fff001ff239 = v2352;
    *(uint128_t*)0x7fff001ff238 = v8621;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t421;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff227 = v2316;
    *(uint8_t*)0x7fff001ff226 = v2317;
    *(uint8_t*)0x7fff001ff225 = v2318;
    *(uint8_t*)0x7fff001ff224 = v2319;
    *(uint8_t*)0x7fff001ff223 = v2320;
    *(uint8_t*)0x7fff001ff222 = v2321;
    *(uint8_t*)0x7fff001ff221 = v2322;
    *(uint8_t*)0x7fff001ff220 = v2323;
    *(uint8_t*)0x7fff001ff21f = v6856;
    *(uint8_t*)0x7fff001ff21e = v6857;
    *(uint8_t*)0x7fff001ff21d = v6858;
    *(uint8_t*)0x7fff001ff21c = v6859;
    *(uint8_t*)0x7fff001ff21b = v6860;
    *(uint8_t*)0x7fff001ff21a = v6861;
    *(uint8_t*)0x7fff001ff219 = v6862;
    *(uint128_t*)0x7fff001ff218 = v8682;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t422;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v6713;
    *(uint8_t*)0x7fff001ff216 = v6714;
    *(uint8_t*)0x7fff001ff215 = v6715;
    *(uint8_t*)0x7fff001ff214 = v6716;
    *(uint8_t*)0x7fff001ff213 = v6717;
    *(uint8_t*)0x7fff001ff212 = v6718;
    *(uint8_t*)0x7fff001ff211 = v6719;
    *(uint8_t*)0x7fff001ff20f = v2275;
    *(uint8_t*)0x7fff001ff20e = v2276;
    *(uint8_t*)0x7fff001ff20d = v2277;
    *(uint8_t*)0x7fff001ff20c = v2278;
    *(uint8_t*)0x7fff001ff20b = v2279;
    *(uint8_t*)0x7fff001ff20a = v2280;
    *(uint8_t*)0x7fff001ff209 = v2281;
    *(uint128_t*)0x7fff001ff208 = v8713;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x1;
    *(uint8_t*)0x7fff001ff1eb = 0x7f;
    *(uint8_t*)0x7fff001ff1ea = 0xff;
    *(uint8_t*)0x7fff001ff1e9 = 0xb6;
    *(uint128_t*)0x7fff001ff1e8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t423;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v6507;
    *(uint8_t*)0x7fff001ff1d6 = v6508;
    *(uint8_t*)0x7fff001ff1d5 = v6509;
    *(uint8_t*)0x7fff001ff1d4 = v6510;
    *(uint8_t*)0x7fff001ff1d3 = v6511;
    *(uint8_t*)0x7fff001ff1d2 = v6512;
    *(uint8_t*)0x7fff001ff1d1 = v6513;
    *(uint8_t*)0x7fff001ff1cf = v2146;
    *(uint8_t*)0x7fff001ff1ce = v2147;
    *(uint8_t*)0x7fff001ff1cd = v2148;
    *(uint8_t*)0x7fff001ff1cc = v2149;
    *(uint8_t*)0x7fff001ff1cb = v2150;
    *(uint8_t*)0x7fff001ff1ca = v2151;
    *(uint8_t*)0x7fff001ff1c9 = v2152;
    *(uint128_t*)0x7fff001ff1c8 = v8834;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x2;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x69eba8236eaef569;

    // 0x18088873a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff198 = v8979;

    // 0x180888748: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff338 = v8998;

    // 0x18088875d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff340 = v9013;

    // 0x1807fd913: push rbp
    *(uint8_t*)0x7fff001ff187 = t424;
    *(uint8_t*)0x7fff001ff186 = t425;
    *(uint8_t*)0x7fff001ff185 = t426;
    *(uint8_t*)0x7fff001ff184 = t427;
    *(uint8_t*)0x7fff001ff183 = t428;
    *(uint8_t*)0x7fff001ff182 = t429;
    *(uint8_t*)0x7fff001ff181 = t430;
    *(uint64_t*)0x7fff001ff180 = v8139;

    // 0x1807fd922: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001ff0af = 0x88;
    *(uint8_t*)0x7fff001ff0ae = 0x54;
    *(uint8_t*)0x7fff001ff0ad = 0xdb;
    *(uint8_t*)0x7fff001ff0ac = 0xf2;
    *(uint8_t*)0x7fff001ff0ab = 0x59;
    *(uint8_t*)0x7fff001ff0aa = 0x35;
    *(uint8_t*)0x7fff001ff0a9 = 0xe1;
    *(uint64_t*)0x7fff001ff0a8 = v9074;

    // 0x1807fd973: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x1efdca126912618;

    // 0x1807fd987: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x352c10e863462c68;

    // 0x1807fd99e: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x352c10e863462c67;

    // 0x1807fd9a5: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v9189;

    // 0x1807fd9d6: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x7f;
    *(uint8_t*)0x7fff001ff09c = 0xff;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x1f;
    *(uint8_t*)0x7fff001ff099 = 0xf1;
    *(uint64_t*)0x7fff001ff098 = v8956;

    // 0x1807fd9e2: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v9261;

    // 0x1807fd9ee: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001ff11f = t431;
    *(uint8_t*)0x7fff001ff11e = t432;
    *(uint8_t*)0x7fff001ff11d = t433;
    *(uint8_t*)0x7fff001ff11c = t434;
    *(uint8_t*)0x7fff001ff11b = t435;
    *(uint8_t*)0x7fff001ff11a = t436;
    *(uint8_t*)0x7fff001ff119 = t437;
    *(uint64_t*)0x7fff001ff118 = v9274;

    // 0x1807fd9f7: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x1;
    *(uint8_t*)0x7fff001ff01b = 0x7f;
    *(uint8_t*)0x7fff001ff01a = 0xff;
    *(uint8_t*)0x7fff001ff019 = 0xb6;
    *(uint64_t*)0x7fff001ff018 = v9287;

    // 0x1807fda03: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001ff177 = t438;
    *(uint8_t*)0x7fff001ff176 = t439;
    *(uint8_t*)0x7fff001ff175 = t440;
    *(uint8_t*)0x7fff001ff174 = t441;
    *(uint8_t*)0x7fff001ff173 = t442;
    *(uint8_t*)0x7fff001ff172 = t443;
    *(uint8_t*)0x7fff001ff171 = t444;
    *(uint64_t*)0x7fff001ff170 = v9300;

    // 0x1807fda0f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001ff057 = t445;
    *(uint8_t*)0x7fff001ff056 = t446;
    *(uint8_t*)0x7fff001ff055 = t447;
    *(uint8_t*)0x7fff001ff054 = t448;
    *(uint8_t*)0x7fff001ff053 = t449;
    *(uint8_t*)0x7fff001ff052 = t450;
    *(uint8_t*)0x7fff001ff051 = t451;
    *(uint64_t*)0x7fff001ff050 = v9313;

    // 0x1807fda1e: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001ff0b7 = t452;
    *(uint8_t*)0x7fff001ff0b6 = t453;
    *(uint8_t*)0x7fff001ff0b5 = t454;
    *(uint8_t*)0x7fff001ff0b4 = t455;
    *(uint8_t*)0x7fff001ff0b3 = t456;
    *(uint8_t*)0x7fff001ff0b2 = t457;
    *(uint8_t*)0x7fff001ff0b1 = t458;
    *(uint64_t*)0x7fff001ff0b0 = v9326;

    // 0x1807fda2d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001ff150 = v9339;

    // 0x1807fda39: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001ff047 = t459;
    *(uint8_t*)0x7fff001ff046 = t460;
    *(uint8_t*)0x7fff001ff045 = t461;
    *(uint8_t*)0x7fff001ff044 = t462;
    *(uint8_t*)0x7fff001ff043 = t463;
    *(uint8_t*)0x7fff001ff042 = t464;
    *(uint8_t*)0x7fff001ff041 = t465;
    *(uint64_t*)0x7fff001ff040 = v9352;

    // 0x1807fda48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v9365;

    // 0x1807fda57: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001ff168 = v9378;

    // 0x1807fda63: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v9391;

    // 0x1807fda72: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v9404;

    // 0x1807fda81: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001ff0f7 = v8241;
    *(uint8_t*)0x7fff001ff0f6 = v8242;
    *(uint8_t*)0x7fff001ff0f5 = v8243;
    *(uint8_t*)0x7fff001ff0f4 = v8244;
    *(uint8_t*)0x7fff001ff0f3 = v8245;
    *(uint8_t*)0x7fff001ff0f2 = v8246;
    *(uint8_t*)0x7fff001ff0f1 = v8247;
    *(uint64_t*)0x7fff001ff0f0 = v9417;

    // 0x1807fda90: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v9430;

    // 0x1807fda9f: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v9443;

    // 0x1807fdaae: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v9456;

    // 0x1807fdabd: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001ff017 = 0x31;
    *(uint8_t*)0x7fff001ff016 = 0x3d;
    *(uint8_t*)0x7fff001ff015 = 0xbe;
    *(uint8_t*)0x7fff001ff014 = 0x7f;
    *(uint8_t*)0x7fff001ff013 = 0x7e;
    *(uint8_t*)0x7fff001ff012 = 0x1c;
    *(uint8_t*)0x7fff001ff011 = 0x9e;
    *(uint64_t*)0x7fff001ff010 = v9469;

    // 0x1807fdacc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v9482;

    // 0x1807fdadd: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001ff008 = v9242;

    // 0x1807fdafe: cmp r11, r8
    *(bytes<0>*)<sym> = 0x4812d9d4cbb585c7;

    // 0x1807fdb05: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v9536;

    // 0x1807fdb19: cmp r11, r8
    *(bytes<0>*)<sym> = 0x4812d9d4cbb585c8;

    // 0x1807fdb52: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v9568;

    // 0x1807fdb73: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v9170;

    // 0x1807fdb81: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v9209;

    // 0x1807fdb9d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001ff107 = 0x10;
    *(uint8_t*)0x7fff001ff106 = 0xdf;
    *(uint8_t*)0x7fff001ff105 = 0xc1;
    *(uint8_t*)0x7fff001ff104 = 0xc9;
    *(uint8_t*)0x7fff001ff103 = 0x7d;
    *(uint8_t*)0x7fff001ff102 = 0x75;
    *(uint8_t*)0x7fff001ff101 = 0x5d;
    *(uint64_t*)0x7fff001ff100 = v9732;

    // 0x1807fdc38: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x10;
    *(uint8_t*)0x7fff001ff071 = 0xdf;
    *(uint64_t*)0x7fff001ff070 = v9929;

    // 0x1807fdc6e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001ff140 = v9991;

    // 0x1807fdd3f: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001ff067 = t466;
    *(uint8_t*)0x7fff001ff066 = t467;
    *(uint8_t*)0x7fff001ff065 = t468;
    *(uint8_t*)0x7fff001ff064 = t469;
    *(uint8_t*)0x7fff001ff063 = t470;
    *(uint8_t*)0x7fff001ff062 = t471;
    *(uint8_t*)0x7fff001ff061 = t472;
    *(uint64_t*)0x7fff001ff060 = v10251;

    // 0x1807fdd97: cmp rbx, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x1807fddc5: and ebx, esi
    *(bytes<0>*)<sym> = t474;

    // 0x1807fddc7: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001ff0cf = t475;
    *(uint8_t*)0x7fff001ff0ce = t476;
    *(uint8_t*)0x7fff001ff0cd = t477;
    *(uint8_t*)0x7fff001ff0cc = t478;
    *(uint8_t*)0x7fff001ff0cb = t479;
    *(uint8_t*)0x7fff001ff0ca = t480;
    *(uint8_t*)0x7fff001ff0c9 = t481;
    *(uint64_t*)0x7fff001ff0c8 = v10415;

    // 0x1807fde05: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001ff13f = 0xdb;
    *(uint8_t*)0x7fff001ff13e = 0x51;
    *(uint8_t*)0x7fff001ff13d = 0x44;
    *(uint8_t*)0x7fff001ff13c = 0xe3;
    *(uint8_t*)0x7fff001ff13b = 0x9f;
    *(uint8_t*)0x7fff001ff13a = 0xd1;
    *(uint8_t*)0x7fff001ff139 = 0x99;
    *(uint64_t*)0x7fff001ff138 = v9510;

    // 0x1807fde0f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001ff17e = 0xf8;

    // 0x1807fde1f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v10527;

    // 0x1807fde46: cmp r8, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x1807fde4c: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = t483;
    *(uint32_t*)0x7fff001ff108 = t484;

    // 0x1807fde7b: and ebx, r15d
    *(bytes<0>*)<sym> = t485;

    // 0x1807fde8e: cmp r14, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1807fde95: mov r15d, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x1807fde98: mov dword ptr [rbp - 0x74], r8d
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = t488;
    *(uint32_t*)0x7fff001ff10c = t487;

    // 0x1807fded8: cmp r14, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1807fdee4: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = t490;
    *(uint32_t*)0x7fff001ff110 = t491;

    // 0x1807fdeea: and ecx, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1807fdeec: and ecx, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1807fdef1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001ff127 = t494;
    *(uint8_t*)0x7fff001ff126 = t495;
    *(uint8_t*)0x7fff001ff125 = t496;
    *(uint8_t*)0x7fff001ff124 = t497;
    *(uint8_t*)0x7fff001ff123 = t498;
    *(uint8_t*)0x7fff001ff122 = t499;
    *(uint8_t*)0x7fff001ff121 = t500;
    *(uint64_t*)0x7fff001ff120 = v10779;

    // 0x1807fdf24: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001ff06f = t501;
    *(uint8_t*)0x7fff001ff06e = t502;
    *(uint8_t*)0x7fff001ff06d = t503;
    *(uint8_t*)0x7fff001ff06c = t504;
    *(uint8_t*)0x7fff001ff06b = t505;
    *(uint8_t*)0x7fff001ff06a = t506;
    *(uint8_t*)0x7fff001ff069 = t507;
    *(uint64_t*)0x7fff001ff068 = v10850;

    // 0x1807fdfc5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v11037;

    // 0x1807fdfdf: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001ff087 = 0x81;
    *(uint8_t*)0x7fff001ff086 = 0x24;
    *(uint8_t*)0x7fff001ff085 = 0x80;
    *(uint8_t*)0x7fff001ff084 = 0x3b;
    *(uint8_t*)0x7fff001ff083 = 0xa0;
    *(uint8_t*)0x7fff001ff082 = 0x96;
    *(uint8_t*)0x7fff001ff081 = 0xf6;
    *(uint64_t*)0x7fff001ff080 = v11070;

    // 0x1807fdfec: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v11088;

    // 0x1807fe02f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001ff08f = 0xa1;
    *(uint8_t*)0x7fff001ff08e = 0xaf;
    *(uint8_t*)0x7fff001ff08d = 0x9b;
    *(uint8_t*)0x7fff001ff08c = 0xc9;
    *(uint8_t*)0x7fff001ff08b = 0xc5;
    *(uint8_t*)0x7fff001ff08a = 0xa1;
    *(uint8_t*)0x7fff001ff089 = 0xd8;
    *(uint64_t*)0x7fff001ff088 = v11163;

    // 0x1807fe039: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001ff17f = 0x0;

    // 0x1807fe06b: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v10222;

    // 0x1807fe08f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001ff097 = 0x2a;
    *(uint8_t*)0x7fff001ff096 = 0x62;
    *(uint8_t*)0x7fff001ff095 = 0x56;
    *(uint8_t*)0x7fff001ff094 = 0x54;
    *(uint8_t*)0x7fff001ff093 = 0x22;
    *(uint8_t*)0x7fff001ff092 = 0x5;
    *(uint8_t*)0x7fff001ff091 = 0xdd;
    *(uint64_t*)0x7fff001ff090 = v11283;

    // 0x1807fe09c: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint32_t*)0x7fff001ff114 = 0x0;

    // 0x1807fe18f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint64_t*)0x7fff001ff158 = v11585;

    // 0x1807fe1bb: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001ff160 = v11638;

    // 0x1807fe207: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x45a22d7ff30e1489;

    // 0x1807fe289: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v11858;

    // 0x1807fe290: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff16f = t508;
    *(uint8_t*)0x7fff001ff16e = t509;
    *(uint8_t*)0x7fff001ff16d = t510;
    *(uint8_t*)0x7fff001ff16c = t511;
    *(uint8_t*)0x7fff001ff16b = t512;
    *(uint8_t*)0x7fff001ff16a = t513;
    *(uint8_t*)0x7fff001ff169 = t514;
    *(uint64_t*)0x7fff001ff168 = v11906;

    // 0x1807fe2b7: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001ff0a7 = t515;
    *(uint8_t*)0x7fff001ff0a6 = t516;
    *(uint8_t*)0x7fff001ff0a5 = t517;
    *(uint8_t*)0x7fff001ff0a4 = t518;
    *(uint8_t*)0x7fff001ff0a3 = t519;
    *(uint8_t*)0x7fff001ff0a2 = t520;
    *(uint8_t*)0x7fff001ff0a1 = t521;
    *(uint64_t*)0x7fff001ff0a0 = v11946;

    // 0x1807fe2ea: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v12028;

    // 0x1807fe2f5: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint64_t*)0x7fff001ff148 = v12048;

    // 0x1807fe300: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001ff11f = t522;
    *(uint8_t*)0x7fff001ff11e = t523;
    *(uint8_t*)0x7fff001ff11d = t524;
    *(uint8_t*)0x7fff001ff11c = t525;
    *(uint8_t*)0x7fff001ff11b = t526;
    *(uint8_t*)0x7fff001ff11a = t527;
    *(uint8_t*)0x7fff001ff119 = t528;
    *(uint64_t*)0x7fff001ff118 = v12070;

    // 0x1807fe322: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001ff177 = t529;
    *(uint8_t*)0x7fff001ff176 = t530;
    *(uint8_t*)0x7fff001ff175 = t531;
    *(uint8_t*)0x7fff001ff174 = t532;
    *(uint8_t*)0x7fff001ff173 = t533;
    *(uint8_t*)0x7fff001ff172 = t534;
    *(uint8_t*)0x7fff001ff171 = t535;
    *(uint64_t*)0x7fff001ff170 = v12116;

    // 0x1807fe35b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807fe364: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xff8aa2ce;

    // 0x1807fe398: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807fe3a1: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807fe3b1: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xff3e3683;

    // 0x1807fe3c0: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x3e3683;

    // 0x1807fe3f8: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v12498;

    // 0x1807fe428: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v12561;

    // 0x1807fe51c: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001ff19f = t536;
    *(uint8_t*)0x7fff001ff19e = t537;
    *(uint8_t*)0x7fff001ff19d = t538;
    *(uint8_t*)0x7fff001ff19c = t539;
    *(uint8_t*)0x7fff001ff19b = t540;
    *(uint8_t*)0x7fff001ff19a = t541;
    *(uint8_t*)0x7fff001ff199 = t542;
    *(uint64_t*)0x7fff001ff198 = v12857;

    // 0x1807fe523: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001ff1d7 = t543;
    *(uint8_t*)0x7fff001ff1d6 = t544;
    *(uint8_t*)0x7fff001ff1d5 = t545;
    *(uint8_t*)0x7fff001ff1d4 = t546;
    *(uint8_t*)0x7fff001ff1d3 = t547;
    *(uint8_t*)0x7fff001ff1d2 = t548;
    *(uint8_t*)0x7fff001ff1d1 = t549;
    *(uint64_t*)0x7fff001ff1d0 = v12872;

    // 0x1807fe527: mov qword ptr [r9 + 0x78], r15
    *(uint8_t*)0x7fff001ff217 = t550;
    *(uint8_t*)0x7fff001ff216 = t551;
    *(uint8_t*)0x7fff001ff215 = t552;
    *(uint8_t*)0x7fff001ff214 = t553;
    *(uint8_t*)0x7fff001ff213 = t554;
    *(uint8_t*)0x7fff001ff212 = t555;
    *(uint8_t*)0x7fff001ff211 = t556;
    *(uint64_t*)0x7fff001ff210 = v12616;

    // 0x1807fe52b: mov qword ptr [r9 + 0x80], rsi
    *(uint8_t*)0x7fff001ff21f = t557;
    *(uint8_t*)0x7fff001ff21e = t558;
    *(uint8_t*)0x7fff001ff21d = t559;
    *(uint8_t*)0x7fff001ff21c = t560;
    *(uint8_t*)0x7fff001ff21b = t561;
    *(uint8_t*)0x7fff001ff21a = t562;
    *(uint8_t*)0x7fff001ff219 = t563;
    *(uint64_t*)0x7fff001ff218 = v12729;

    // 0x1807fe532: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001ff23f = t564;
    *(uint8_t*)0x7fff001ff23e = t565;
    *(uint8_t*)0x7fff001ff23d = t566;
    *(uint8_t*)0x7fff001ff23c = t567;
    *(uint8_t*)0x7fff001ff23b = t568;
    *(uint8_t*)0x7fff001ff23a = t569;
    *(uint8_t*)0x7fff001ff239 = t570;
    *(uint64_t*)0x7fff001ff238 = v12749;

    // 0x1807fe53d: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint64_t*)0x7fff001ff250 = v12918;

    // 0x1807fe544: mov qword ptr [r9 + 0xc8], r12
    *(uint8_t*)0x7fff001ff267 = t571;
    *(uint8_t*)0x7fff001ff266 = t572;
    *(uint8_t*)0x7fff001ff265 = t573;
    *(uint8_t*)0x7fff001ff264 = t574;
    *(uint8_t*)0x7fff001ff263 = t575;
    *(uint8_t*)0x7fff001ff262 = t576;
    *(uint8_t*)0x7fff001ff261 = t577;
    *(uint64_t*)0x7fff001ff260 = v12833;

    // 0x1807fe57f: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint64_t*)0x7fff001ff288 = v12985;

    // 0x1807fe5bd: mov qword ptr [r9 + 0x120], rdi
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint64_t*)0x7fff001ff2b8 = v13059;

    // 0x1807fe628: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001ff30f = t578;
    *(uint8_t*)0x7fff001ff30e = t579;
    *(uint8_t*)0x7fff001ff30d = t580;
    *(uint8_t*)0x7fff001ff30c = t581;
    *(uint8_t*)0x7fff001ff30b = t582;
    *(uint8_t*)0x7fff001ff30a = t583;
    *(uint8_t*)0x7fff001ff309 = t584;
    *(uint64_t*)0x7fff001ff308 = v13140;

    // 0x1807fe670: mov ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t491;

    // 0x1807fe675: mov r11d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t484;

    // 0x1807fe688: movzx ecx, dl
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x1807fe68b: mov r13d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t487;

    // 0x1807fe68f: and ecx, r13d
    *(bytes<0>*)<sym> = t587;

    // 0x1807fe6a8: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint64_t*)0x7fff001ff318 = v13359;

    // 0x1807fe6af: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint64_t*)0x7fff001ff320 = v13367;

    // 0x1807fe6d3: and ecx, r14d
    *(bytes<0>*)<sym> = t588;

    // 0x1807fe6d9: and ebx, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x1807fe6dc: and ebx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x1807fe6de: sub r15d, eax
    *(bytes<0>*)<sym> = t591;

    // 0x1807fe6f5: sub ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x1807fe700: add ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1807fe702: mov dword ptr [r9 + 0x198], ecx
    *(uint8_t*)0x7fff001ff333 = t593;
    *(uint8_t*)0x7fff001ff332 = t594;
    *(uint8_t*)0x7fff001ff331 = t595;
    *(uint8_t*)0x7fff001ff330 = t596;
    *(uint32_t*)0x7fff001ff330 = v13493;

    // 0x1807fe726: sub edx, eax
    *(bytes<0>*)<sym> = t597;

    // 0x1807fe730: sub edi, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1807fe732: add eax, edx
    *(bytes<0>*)<sym> = t599;

    // 0x1807fe734: sub edi, edx
    *(bytes<0>*)<sym> = t600;

    // 0x1807fe739: imul edx, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x1807fe73c: add edx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x1807fe73e: mov dword ptr [r9 + 0x19c], edx
    *(uint8_t*)0x7fff001ff337 = t603;
    *(uint8_t*)0x7fff001ff336 = t604;
    *(uint8_t*)0x7fff001ff335 = t605;
    *(uint8_t*)0x7fff001ff334 = t606;
    *(uint32_t*)0x7fff001ff334 = v13592;

    // 0x1807fe755: imul edx, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x1807fe758: add edx, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x1807fe75a: mov dword ptr [r9 + 0x1a0], edx
    *(uint8_t*)0x7fff001ff33b = t609;
    *(uint8_t*)0x7fff001ff33a = t610;
    *(uint8_t*)0x7fff001ff339 = t611;
    *(uint32_t*)0x7fff001ff338 = v13632;

    // 0x1807fe765: mov dword ptr [r9 + 0x1a4], eax
    *(uint8_t*)0x7fff001ff33f = 0x31;
    *(uint8_t*)0x7fff001ff33e = 0x3d;
    *(uint8_t*)0x7fff001ff33d = 0xbe;
    *(uint8_t*)0x7fff001ff33c = 0x7f;
    *(uint32_t*)0x7fff001ff33c = 0x313dbe7f;

    // 0x1807fe780: mov qword ptr [r9 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff347 = t612;
    *(uint8_t*)0x7fff001ff346 = t613;
    *(uint8_t*)0x7fff001ff345 = t614;
    *(uint8_t*)0x7fff001ff344 = t615;
    *(uint8_t*)0x7fff001ff343 = t616;
    *(uint8_t*)0x7fff001ff342 = t617;
    *(uint8_t*)0x7fff001ff341 = t618;
    *(uint64_t*)0x7fff001ff340 = v13672;

    // 0x1803dccba: call 0x180390039
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x1;
    *(uint8_t*)0x7fff001ff193 = 0x80;
    *(uint8_t*)0x7fff001ff192 = 0x3d;
    *(uint8_t*)0x7fff001ff191 = 0xcc;
    *(uint64_t*)0x7fff001ff190 = 0x1803dccbf;
```
