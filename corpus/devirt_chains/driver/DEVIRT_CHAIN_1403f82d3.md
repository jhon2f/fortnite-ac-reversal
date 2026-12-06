# Devirtualized pseudocode — chain driver_1403f82d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f82d3` |
| seed | `0xb070129ef0065ba2` |
| insns_emulated | `1992` |
| expected_insns | `1931` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404377ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1732 |
| raw mem_writes | 2345 |
| stmts after lifting | 4077 |
| constant-only writes before fold | 2629 |
| constant-only writes after fold  | 2629 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 1568 |
| CSE duplicate RHS avoided | 17 |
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
   rsp = 0x7fff001ff210
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4489 * v4487)
    t2 = (v6250 * v6252)
    t3 = (v6260 * v6258)
    t4 = (v6262 + v6266)
    t5 = (v6349 * v6252)
    t6 = (v6254 + v6367)
    t7 = (v6356 - v6367)
    t8 = (v6420 + v6371)
    t9 = -(v6599)
   t10 = (v6609 + v6599)
   t11 = -(v6266)
   t12 = (v6642 + v6266)
   t13 = (v6734 * v6736)
   t14 = (v6748 * v6742)
   t15 = (v6755 + v6738)
   t16 = (v6742 * v6732)
   t17 = (v6767 + v4495)
   t18 = (v6779 + v6759)
   t19 = -(v6802)
   t20 = (v6814 + v6802)
   t21 = (v6839 * v6841)
   t22 = (v6853 * v6847)
   t23 = (v6855 + v6843)
   t24 = (v6841 * v6851)
   t25 = (v6847 * v6837)
   t26 = (v6879 + v6871)
   t27 = (v6891 + v6859)
   t28 = -(v6914)
   t29 = (v6926 + v6914)
   t30 = (v7119 * v7115)
   t31 = (v7137 * v7117)
   t32 = (v7143 * v7117)
   t33 = (v7139 + v7133)
   t34 = (v7150 - v7133)
   t35 = (v7170 + v7154)
   t36 = zext<?>(v7703)
   t37 = zext<?>(v7764)
   t38 = zext<?>(v7855)
   t39 = zext<?>(v7916)
   t40 = zext<?>(v7947)
   t41 = zext<?>(v7978)
   t42 = zext<?>(v8159)
   t43 = zext<?>(v8250)
   t44 = zext<?>(v8311)
   t45 = zext<?>(v8402)
   t46 = (v9182 + v9210)
   t47 = (v9180 + v9377)
   t48 = (v9847 ^ v9843)
   t49 = (v9849 * v9843)
   t50 = (v9860 >> 0x3c)
   t51 = (v9869 >> 0x20)
   t52 = (v9871 >> (zext<64>(extract<7:0>(v9862)) & 0x3f))
   t53 = (v9887 ^ v9885)
   t54 = (v9891 * v9885)
   t55 = (v9902 >> 0x3c)
   t56 = (v9911 >> 0x20)
   t57 = (v9913 >> (zext<64>(extract<7:0>(v9904)) & 0x3f))
   t58 = (v9878 ^ v9856)
   t59 = (v9927 * v9843)
   t60 = (v9920 ^ v9898)
   t61 = (v9938 * v9885)
   t62 = (v9934 ^ v9945)
   t63 = (v9956 + v9949)
   t64 = (v9968 ^ v9966)
   t65 = (v9970 * v9966)
   t66 = (v9981 >> 0x3c)
   t67 = (v9990 >> 0x20)
   t68 = (v9992 >> (zext<64>(extract<7:0>(v9983)) & 0x3f))
   t69 = (v9999 ^ v9977)
   t70 = (v10006 * v9966)
   t71 = (v10013 ^ v9945)
   t72 = (v10024 ^ v10017)
   t73 = (v10035 ^ v10033)
   t74 = (v10037 * v10033)
   t75 = (v10048 >> 0x3c)
   t76 = (v10057 >> 0x20)
   t77 = (v10059 >> (zext<64>(extract<7:0>(v10050)) & 0x3f))
   t78 = (v10066 ^ v10044)
   t79 = (v10073 * v10033)
   t80 = (v10080 ^ v9945)
   t81 = (v10091 ^ v10084)
   t82 = (v10093 | v10026)
   t83 = concat(0x0, ((v10112 == 1) ? 0x1 : 0x0))
   t84 = (v10118 ^ v10116)
   t85 = (v10120 * v10116)
   t86 = (v10131 >> 0x3c)
   t87 = (v10140 >> 0x20)
   t88 = (v10142 >> (zext<64>(extract<7:0>(v10133)) & 0x3f))
   t89 = (v10149 ^ v10127)
   t90 = (v10177 * v10116)
   t91 = (v10184 ^ v9945)
   t92 = concat(0x0, ((v10203 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v10209)
   t94 = (v9958 * v10210)
   t95 = (v10264 ^ v10262)
   t96 = (v10266 * v10262)
   t97 = (v10277 >> 0x3c)
   t98 = (v10286 >> 0x20)
   t99 = (v10288 >> (zext<64>(extract<7:0>(v10279)) & 0x3f))
  t100 = (v10304 ^ v10302)
  t101 = (v10306 * v10302)
  t102 = (v10317 >> 0x3c)
  t103 = (v10326 >> 0x20)
  t104 = (v10328 >> (zext<64>(extract<7:0>(v10319)) & 0x3f))
  t105 = (v10295 ^ v10273)
  t106 = (v10342 * v10262)
  t107 = (v10335 ^ v10313)
  t108 = (v10353 * v10302)
  t109 = (v10349 ^ v10360)
  t110 = (v10371 ^ v10364)
  t111 = (v10382 ^ v10380)
  t112 = (v10384 * v10380)
  t113 = (v10395 >> 0x3c)
  t114 = (v10404 >> 0x20)
  t115 = (v10406 >> (zext<64>(extract<7:0>(v10397)) & 0x3f))
  t116 = (v10413 ^ v10391)
  t117 = (v10420 * v10380)
  t118 = (v10427 ^ v10360)
  t119 = (v10438 ^ v10431)
  t120 = (v10449 ^ v10447)
  t121 = (v10462 * v10447)
  t122 = (v10473 >> 0x3c)
  t123 = (v10482 >> 0x20)
  t124 = (v10484 >> (zext<64>(extract<7:0>(v10475)) & 0x3f))
  t125 = (v10440 | v10373)
  t126 = (v10491 ^ v10469)
  t127 = (v10505 * v10447)
  t128 = (v10512 ^ v10360)
  t129 = (v10523 ^ v10516)
  t130 = (v10554 - v10228)
  t131 = (v10525 | v10498)
  t132 = concat(0x0, ((v10573 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v10579)
  t134 = (v10602 ^ v10600)
  t135 = (v10604 * v10600)
  t136 = (v10615 >> 0x3c)
  t137 = (v10624 >> 0x20)
  t138 = (v10626 >> (zext<64>(extract<7:0>(v10617)) & 0x3f))
  t139 = (v10633 ^ v10611)
  t140 = (v10640 * v10600)
  t141 = (v10647 ^ v10360)
  t142 = (v10564 + v10228)
  t143 = (v10651 - v10658)
  t144 = (v10674 + v10666)
  t145 = (v10676 * v10587)
  t146 = concat(extract<63:8>(v10587), 0x1)
  t147 = concat(extract<63:8>(v10498), 0x1)
  t148 = zext<?>(v10977)
  t149 = concat(extract<63:8>(v10978), 0x1)
  t150 = (v10788 + v10658)
  t151 = (v11130 - v11013)
  t152 = (v11144 - v11013)
  t153 = (v11215 + v11167)
  t154 = (v11336 - v11328)
  t155 = (v11670 - v11013)
  t156 = (v11704 + v11696)
  t157 = (v11328 + v9059)
  t158 = (v11730 + v11722)
  t159 = (v11869 + v11821)
  t160 = (v11929 + v9220)
  t161 = (v11952 + v9085)
  t162 = (v11954 - v9087)
  t163 = (v11970 + v11974)
  t164 = (v12115 | v10541)
  t165 = -(v12135)
  t166 = (v12139 * v12117)
  t167 = (v12153 - v12147)
  t168 = (v12135 + v12173)
  t169 = -(v12173)
  t170 = (v12216 + v9115)
  t171 = (v12226 + v11821)
  t172 = (v12649 - v12642)
  t173 = (v12659 + v12642)
  t174 = (v12791 * v12793)
  t175 = (v12799 * v12793)
  t176 = (v12805 + v12801)
  t177 = (v12807 * v12117)
  t178 = (v12801 - v12815)
  t179 = (v12827 + v12819)
  t180 = (v12841 + v12849)
  t181 = (v12865 + v12857)
  t182 = (v12879 + v12849)
  t183 = (v12795 + v9089)
  t184 = (v12899 + v12815)
  t185 = (v12947 + v12939)
  t186 = (v12949 + v11766)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2054)
  t202 = extract<55:48>(v2054)
  t203 = extract<47:40>(v2054)
  t204 = extract<39:32>(v2054)
  t205 = extract<31:24>(v2054)
  t206 = extract<23:16>(v2054)
  t207 = extract<15:8>(v2054)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2053)
  t230 = extract<55:48>(v2053)
  t231 = extract<47:40>(v2053)
  t232 = extract<39:32>(v2053)
  t233 = extract<31:24>(v2053)
  t234 = extract<23:16>(v2053)
  t235 = extract<15:8>(v2053)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v2403)
  t251 = extract<55:48>(v2403)
  t252 = extract<47:40>(v2403)
  t253 = extract<39:32>(v2403)
  t254 = extract<31:24>(v2403)
  t255 = extract<23:16>(v2403)
  t256 = extract<15:8>(v2403)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v2807)
  t272 = extract<55:48>(v2807)
  t273 = extract<47:40>(v2807)
  t274 = extract<39:32>(v2807)
  t275 = extract<31:24>(v2807)
  t276 = extract<23:16>(v2807)
  t277 = extract<15:8>(v2807)
  t278 = extract<63:56>(v2992)
  t279 = extract<55:48>(v2992)
  t280 = extract<47:40>(v2992)
  t281 = extract<39:32>(v2992)
  t282 = extract<31:24>(v2992)
  t283 = extract<23:16>(v2992)
  t284 = extract<15:8>(v2992)
  t285 = extract<63:56>(v3057)
  t286 = extract<55:48>(v3057)
  t287 = extract<47:40>(v3057)
  t288 = extract<39:32>(v3057)
  t289 = extract<31:24>(v3057)
  t290 = extract<23:16>(v3057)
  t291 = extract<15:8>(v3057)
  t292 = extract<63:56>(v3070)
  t293 = extract<55:48>(v3070)
  t294 = extract<47:40>(v3070)
  t295 = extract<39:32>(v3070)
  t296 = extract<31:24>(v3070)
  t297 = extract<23:16>(v3070)
  t298 = extract<15:8>(v3070)
  t299 = extract<63:56>(v3109)
  t300 = extract<55:48>(v3109)
  t301 = extract<47:40>(v3109)
  t302 = extract<39:32>(v3109)
  t303 = extract<31:24>(v3109)
  t304 = extract<23:16>(v3109)
  t305 = extract<15:8>(v3109)
  t306 = extract<63:56>(v3122)
  t307 = extract<55:48>(v3122)
  t308 = extract<47:40>(v3122)
  t309 = extract<39:32>(v3122)
  t310 = extract<31:24>(v3122)
  t311 = extract<23:16>(v3122)
  t312 = extract<15:8>(v3122)
  t313 = extract<63:56>(v3135)
  t314 = extract<55:48>(v3135)
  t315 = extract<47:40>(v3135)
  t316 = extract<39:32>(v3135)
  t317 = extract<31:24>(v3135)
  t318 = extract<23:16>(v3135)
  t319 = extract<15:8>(v3135)
  t320 = extract<63:56>(v3148)
  t321 = extract<55:48>(v3148)
  t322 = extract<47:40>(v3148)
  t323 = extract<39:32>(v3148)
  t324 = extract<31:24>(v3148)
  t325 = extract<23:16>(v3148)
  t326 = extract<15:8>(v3148)
  t327 = extract<63:56>(v3187)
  t328 = extract<55:48>(v3187)
  t329 = extract<47:40>(v3187)
  t330 = extract<39:32>(v3187)
  t331 = extract<31:24>(v3187)
  t332 = extract<23:16>(v3187)
  t333 = extract<15:8>(v3187)
  t334 = extract<63:56>(v4495)
  t335 = extract<55:48>(v4495)
  t336 = extract<47:40>(v4495)
  t337 = extract<39:32>(v4495)
  t338 = extract<31:24>(v4495)
  t339 = extract<23:16>(v4495)
  t340 = extract<15:8>(v4495)
  t341 = extract<63:56>(v6424)
  t342 = extract<55:48>(v6424)
  t343 = extract<47:40>(v6424)
  t344 = extract<39:32>(v6424)
  t345 = extract<31:24>(v6424)
  t346 = extract<23:16>(v6424)
  t347 = extract<15:8>(v6424)
  t348 = extract<63:56>(v6513)
  t349 = extract<55:48>(v6513)
  t350 = extract<47:40>(v6513)
  t351 = extract<39:32>(v6513)
  t352 = extract<31:24>(v6513)
  t353 = extract<23:16>(v6513)
  t354 = extract<15:8>(v6513)
  t355 = extract<63:56>(v6613)
  t356 = extract<55:48>(v6613)
  t357 = extract<47:40>(v6613)
  t358 = extract<39:32>(v6613)
  t359 = extract<31:24>(v6613)
  t360 = extract<23:16>(v6613)
  t361 = extract<15:8>(v6613)
  t362 = extract<63:56>(v6646)
  t363 = extract<55:48>(v6646)
  t364 = extract<47:40>(v6646)
  t365 = extract<39:32>(v6646)
  t366 = extract<31:24>(v6646)
  t367 = extract<23:16>(v6646)
  t368 = extract<15:8>(v6646)
  t369 = extract<63:56>(v6783)
  t370 = extract<55:48>(v6783)
  t371 = extract<47:40>(v6783)
  t372 = extract<39:32>(v6783)
  t373 = extract<31:24>(v6783)
  t374 = extract<23:16>(v6783)
  t375 = extract<15:8>(v6783)
  t376 = extract<63:56>(v6818)
  t377 = extract<55:48>(v6818)
  t378 = extract<47:40>(v6818)
  t379 = extract<39:32>(v6818)
  t380 = extract<31:24>(v6818)
  t381 = extract<23:16>(v6818)
  t382 = extract<15:8>(v6818)
  t383 = extract<63:56>(v6895)
  t384 = extract<55:48>(v6895)
  t385 = extract<47:40>(v6895)
  t386 = extract<39:32>(v6895)
  t387 = extract<31:24>(v6895)
  t388 = extract<23:16>(v6895)
  t389 = extract<15:8>(v6895)
  t390 = extract<63:56>(v6930)
  t391 = extract<55:48>(v6930)
  t392 = extract<47:40>(v6930)
  t393 = extract<39:32>(v6930)
  t394 = extract<31:24>(v6930)
  t395 = extract<23:16>(v6930)
  t396 = extract<15:8>(v6930)
  t397 = extract<63:56>(v7174)
  t398 = extract<55:48>(v7174)
  t399 = extract<47:40>(v7174)
  t400 = extract<39:32>(v7174)
  t401 = extract<31:24>(v7174)
  t402 = extract<23:16>(v7174)
  t403 = extract<15:8>(v7174)
  t404 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7183, v7184, v7185, v7186, v7187, v7188, v7189, v7190)
  t405 = concat(v7050, v7051, v7052, v7053, v7054, v7055, v7056, v7057, v6904, v6905, v6906, v6907, v6908, v6909, v6910, v6911)
  t406 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v6827, v6828, v6829, v6830, v6831, v6832, v6833, v6834)
  t407 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t408 = concat(v6792, v6793, v6794, v6795, v6796, v6797, v6798, v6799, v6722, v6723, v6724, v6725, v6726, v6727, v6728, v6729)
  t409 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t410 = concat(v6655, v6656, v6657, v6658, v6659, v6660, v6661, v6662, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t411 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v6622, v6623, v6624, v6625, v6626, v6627, v6628, v6629)
  t412 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6518, v6519, v6520, v6521, v6522, v6523, v6524, v6525)
  t413 = concat(v6469, v6470, v6471, v6472, v6473, v6474, v6475, v6476, v6458, v6459, v6460, v6461, v6462, v6463, v6464, v6465)
  t414 = extract<63:56>(v7613)
  t415 = extract<55:48>(v7613)
  t416 = extract<47:40>(v7613)
  t417 = extract<39:32>(v7613)
  t418 = extract<31:24>(v7613)
  t419 = extract<23:16>(v7613)
  t420 = extract<15:8>(v7613)
  t421 = extract<63:56>(v9102)
  t422 = extract<55:48>(v9102)
  t423 = extract<47:40>(v9102)
  t424 = extract<39:32>(v9102)
  t425 = extract<31:24>(v9102)
  t426 = extract<23:16>(v9102)
  t427 = extract<15:8>(v9102)
  t428 = extract<63:56>(v9115)
  t429 = extract<55:48>(v9115)
  t430 = extract<47:40>(v9115)
  t431 = extract<39:32>(v9115)
  t432 = extract<31:24>(v9115)
  t433 = extract<23:16>(v9115)
  t434 = extract<15:8>(v9115)
  t435 = extract<63:56>(v9154)
  t436 = extract<55:48>(v9154)
  t437 = extract<47:40>(v9154)
  t438 = extract<39:32>(v9154)
  t439 = extract<31:24>(v9154)
  t440 = extract<23:16>(v9154)
  t441 = extract<15:8>(v9154)
  t442 = extract<63:56>(v9239)
  t443 = extract<55:48>(v9239)
  t444 = extract<47:40>(v9239)
  t445 = extract<39:32>(v9239)
  t446 = extract<31:24>(v9239)
  t447 = extract<23:16>(v9239)
  t448 = extract<15:8>(v9239)
  t449 = extract<63:56>(v9396)
  t450 = extract<55:48>(v9396)
  t451 = extract<47:40>(v9396)
  t452 = extract<39:32>(v9396)
  t453 = extract<31:24>(v9396)
  t454 = extract<23:16>(v9396)
  t455 = extract<15:8>(v9396)
  t456 = (v10188 - v10195)
  t457 = (extract<31:0>(v10207) & extract<31:0>(v10114))
  t458 = extract<63:56>(v10210)
  t459 = extract<55:48>(v10210)
  t460 = extract<47:40>(v10210)
  t461 = extract<39:32>(v10210)
  t462 = extract<31:24>(v10209)
  t463 = extract<23:16>(v10209)
  t464 = extract<15:8>(v10209)
  t465 = extract<63:56>(v9085)
  t466 = extract<55:48>(v9085)
  t467 = extract<47:40>(v9085)
  t468 = extract<39:32>(v9085)
  t469 = extract<31:24>(v9085)
  t470 = extract<23:16>(v9085)
  t471 = extract<15:8>(v9085)
  t472 = (extract<31:0>(v10577) & 0x1)
  t473 = extract<63:56>(v10580)
  t474 = extract<55:48>(v10580)
  t475 = extract<47:40>(v10580)
  t476 = extract<39:32>(v10580)
  t477 = extract<31:24>(v10579)
  t478 = extract<23:16>(v10579)
  t479 = extract<15:8>(v10579)
  t480 = extract<31:0>(v10913)
  t481 = extract<63:56>(v11013)
  t482 = extract<55:48>(v11013)
  t483 = extract<47:40>(v11013)
  t484 = extract<39:32>(v11013)
  t485 = extract<31:24>(v11013)
  t486 = extract<23:16>(v11013)
  t487 = extract<15:8>(v11013)
  t488 = extract<63:56>(v11766)
  t489 = extract<55:48>(v11766)
  t490 = extract<47:40>(v11766)
  t491 = extract<39:32>(v11766)
  t492 = extract<31:24>(v11766)
  t493 = extract<23:16>(v11766)
  t494 = extract<15:8>(v11766)
  t495 = extract<63:56>(v11873)
  t496 = extract<55:48>(v11873)
  t497 = extract<47:40>(v11873)
  t498 = extract<39:32>(v11873)
  t499 = extract<31:24>(v11873)
  t500 = extract<23:16>(v11873)
  t501 = extract<15:8>(v11873)
  t502 = extract<63:56>(v11933)
  t503 = extract<55:48>(v11933)
  t504 = extract<47:40>(v11933)
  t505 = extract<39:32>(v11933)
  t506 = extract<31:24>(v11933)
  t507 = extract<23:16>(v11933)
  t508 = extract<15:8>(v11933)
  t509 = extract<63:56>(v11984)
  t510 = extract<55:48>(v11984)
  t511 = extract<47:40>(v11984)
  t512 = extract<39:32>(v11984)
  t513 = extract<31:24>(v11984)
  t514 = extract<23:16>(v11984)
  t515 = extract<15:8>(v11984)
  t516 = extract<63:56>(v12117)
  t517 = extract<55:48>(v12117)
  t518 = extract<47:40>(v12117)
  t519 = extract<39:32>(v12117)
  t520 = extract<31:24>(v12117)
  t521 = extract<23:16>(v12117)
  t522 = extract<15:8>(v12117)
  t523 = extract<63:56>(v12230)
  t524 = extract<55:48>(v12230)
  t525 = extract<47:40>(v12230)
  t526 = extract<39:32>(v12230)
  t527 = extract<31:24>(v12230)
  t528 = extract<23:16>(v12230)
  t529 = extract<15:8>(v12230)
  t530 = extract<63:56>(v12208)
  t531 = extract<55:48>(v12208)
  t532 = extract<47:40>(v12208)
  t533 = extract<39:32>(v12208)
  t534 = extract<31:24>(v12208)
  t535 = extract<23:16>(v12208)
  t536 = extract<15:8>(v12208)
  t537 = extract<63:56>(v12543)
  t538 = extract<55:48>(v12543)
  t539 = extract<47:40>(v12543)
  t540 = extract<39:32>(v12543)
  t541 = extract<31:24>(v12543)
  t542 = extract<23:16>(v12543)
  t543 = extract<15:8>(v12543)
  t544 = extract<63:56>(v12663)
  t545 = extract<55:48>(v12663)
  t546 = extract<47:40>(v12663)
  t547 = extract<39:32>(v12663)
  t548 = extract<31:24>(v12663)
  t549 = extract<23:16>(v12663)
  t550 = extract<15:8>(v12663)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142977382: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141854d17: mov rbp, rsp
    rbp = v2770;

    // 0x141854d21: mov rsi, r12
    rsi = v2673;

    // 0x141854d24: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141854d2f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141854d38: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x141854d40: mov r13, qword ptr [rsi + 0x198]
    r13 = v2731;

    // 0x141854da2: imul rdx, rdi
    rdx = v2912;

    // 0x141854db9: mov r8, rdi
    r8 = v2941;

    // 0x141854ddd: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x141854df6: imul rdi, r8
    rdi = v2984;

    // 0x141854e04: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x141854e0f: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x141854e1d: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x141854e2b: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x141854e39: mov rcx, qword ptr [rsi + 0xf8]
    rcx = v2053;

    // 0x141854e47: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2057;

    // 0x141854e55: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x141854e63: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x141854e8d: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x141854ec0: mov rax, r10
    rax = v3215;

    // 0x141854ed0: mov r11, r14
    r11 = v3202;

    // 0x141854ed3: xor r11, rdx
    r11 = v3233;

    // 0x141854eda: mov rcx, r11
    rcx = v3244;

    // 0x141854ee1: mov rdi, r11
    rdi = v3244;

    // 0x141854f09: mov rdx, r14
    rdx = v3202;

    // 0x141854f0c: xor rdx, rax
    rdx = v3294;

    // 0x141854f13: mov rcx, rdx
    rcx = v3305;

    // 0x141854f1a: mov r11, rdx
    r11 = v3305;

    // 0x141854f45: mov r11, r14
    r11 = v3202;

    // 0x141854f48: xor r11, rax
    r11 = v3361;

    // 0x141854f4f: mov rcx, r11
    rcx = v3372;

    // 0x141854f56: mov rbx, r11
    rbx = v3372;

    // 0x141854f5d: shr rbx, cl
    rbx = v3387;

    // 0x141854f79: or rcx, rdx
    rcx = v3354;

    // 0x141854f8d: mov r11, r14
    r11 = v3202;

    // 0x141854f90: xor r11, rdx
    r11 = v3455;

    // 0x141854f97: mov rcx, r11
    rcx = v3466;

    // 0x141854f9e: mov rbx, r11
    rbx = v3466;

    // 0x141854fcd: mov r15, rcx
    r15 = v3537;

    // 0x141854ff1: mov rax, r14
    rax = v3202;

    // 0x141854ff4: xor rax, rdx
    rax = v3574;

    // 0x141854ffb: mov rcx, rax
    rcx = v3585;

    // 0x141855002: mov r11, rax
    r11 = v3585;

    // 0x141855020: mov rax, r11
    rax = v3631;

    // 0x14185502d: mov r10, r14
    r10 = v3202;

    // 0x141855030: xor r10, rdx
    r10 = v3637;

    // 0x141855037: mov rcx, r10
    rcx = v3648;

    // 0x14185503e: mov r11, r10
    r11 = v3648;

    // 0x14185504f: imul r8, r15
    r8 = v3275;

    // 0x141855079: mov r11, r14
    r11 = v3202;

    // 0x141855080: xor r11, rdx
    r11 = v3728;

    // 0x141855087: mov rcx, r11
    rcx = v3750;

    // 0x14185508e: mov r15, r11
    r15 = v3750;

    // 0x1418550be: or rcx, r10
    rcx = v3708;

    // 0x1418550ce: xor r14, r10
    r14 = v3853;

    // 0x1418550d5: mov rcx, r14
    rcx = v3862;

    // 0x1418550dc: mov r15, r14
    r15 = v3862;

    // 0x14185511c: imul rsi, rax
    rsi = v3616;

    // 0x141855133: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2880;

    // 0x14185514b: sub rdx, rcx
    rdx = v4014;

    // 0x14185515e: add r8, rcx
    r8 = v4040;

    // 0x141855161: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2941;

    // 0x141855165: imul r9, rbx
    r9 = v4032;

    // 0x141855196: imul r9, rsi
    r9 = v4098;

    // 0x1418551aa: mov r11, qword ptr [rbp - 0x90]
    r11 = v3083;

    // 0x1418551d7: imul r10, rbx
    r10 = v4147;

    // 0x1418551db: mov rsi, rbx
    rsi = v4056;

    // 0x1418552a7: mov rbx, rsi
    rbx = v4185;

    // 0x1418552aa: imul rcx, rsi
    rcx = v4237;

    // 0x1418552b6: imul rdx, rsi
    rdx = v4264;

    // 0x1418552c5: imul r8, rsi
    r8 = v4291;

    // 0x1418552d4: imul r11, rsi
    r11 = v4318;

    // 0x1418552e3: imul r9, rsi
    r9 = v4345;

    // 0x1418552f1: mov r11, qword ptr [rbp - 0x50]
    r11 = v3021;

    // 0x1418552f5: mov rdx, r11
    rdx = v4456;

    // 0x1418552fc: add rdx, qword ptr [r9 + r14]
    rdx = v4460;

    // 0x141855307: imul r10, rsi
    r10 = v4372;

    // 0x141855315: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3109;

    // 0x14185531c: imul rdx, r8
    rdx = t1;

    // 0x141855320: add rdx, qword ptr [r10 + r14]
    rdx = v4491;

    // 0x141855366: mov r13, qword ptr [rbp - 0x68]
    r13 = v3202;

    // 0x14185536a: mov r8, r13
    r8 = v4571;

    // 0x14185536d: xor r8, rsi
    r8 = v4569;

    // 0x141855374: mov rcx, r8
    rcx = v4582;

    // 0x14185537b: mov rax, r8
    rax = v4582;

    // 0x1418553be: mov rdi, rcx
    rdi = v4659;

    // 0x1418553c1: mov r10, rcx
    r10 = v4659;

    // 0x1418553cb: mov rcx, rdi
    rcx = v4676;

    // 0x1418553d2: mov rsi, rdi
    rsi = v4676;

    // 0x1418553e6: mov r9, r10
    r9 = v4667;

    // 0x1418553e9: mov r12, r10
    r12 = v4667;

    // 0x1418553f3: mov rcx, r9
    rcx = v4718;

    // 0x1418553fa: mov r10, r9
    r10 = v4718;

    // 0x14185542c: mov rdi, r12
    rdi = v4709;

    // 0x141855436: mov rcx, rdi
    rcx = v4796;

    // 0x14185543d: mov r9, rdi
    r9 = v4796;

    // 0x14185545e: imul r15, rbx
    r15 = v4544;

    // 0x141855469: imul r14, rbx
    r14 = v4613;

    // 0x141855481: imul rdi, qword ptr [rbp - 0x98]
    rdi = v4884;

    // 0x1418554a9: mov r9, r12
    r9 = v4709;

    // 0x1418554b3: mov rcx, r9
    rcx = v4945;

    // 0x1418554ba: mov r10, r9
    r10 = v4945;

    // 0x1418554f1: mov r9, r12
    r9 = v4709;

    // 0x1418554fb: mov rcx, r9
    rcx = v5032;

    // 0x141855502: mov r10, r9
    r10 = v5032;

    // 0x14185553d: mov r8, r11
    r8 = v4456;

    // 0x141855547: mov rcx, r8
    rcx = v5130;

    // 0x14185554e: mov rsi, r8
    rsi = v5130;

    // 0x141855558: add r12, rdi
    r12 = v4892;

    // 0x14185556c: mov rdi, r11
    rdi = v4456;

    // 0x141855576: mov rcx, rdi
    rcx = v5189;

    // 0x14185557d: mov r8, rdi
    r8 = v5189;

    // 0x1418555a8: mov r9, r11
    r9 = v4456;

    // 0x1418555b2: mov rcx, r9
    rcx = v5256;

    // 0x1418555b9: mov rdi, r9
    rdi = v5256;

    // 0x1418555d7: mov r9, r11
    r9 = v4456;

    // 0x1418555da: mov r14, r11
    r14 = v4456;

    // 0x1418555e4: mov rcx, r9
    rcx = v5316;

    // 0x1418555eb: mov r10, r9
    r10 = v5316;

    // 0x1418555f2: shr r10, cl
    r10 = v5331;

    // 0x14185561c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2880;

    // 0x141855623: mov r8, qword ptr [rbp - 0x60]
    r8 = v2822;

    // 0x14185563e: imul rdi, rax
    rdi = v5403;

    // 0x141855642: mov rbx, rdi
    rbx = v5424;

    // 0x14185564d: mov r10, rax
    r10 = v5444;

    // 0x14185565a: mov r9, r14
    r9 = v5307;

    // 0x141855664: mov rcx, r9
    rcx = v5459;

    // 0x14185566b: mov rax, r9
    rax = v5459;

    // 0x141855686: mov rcx, rax
    rcx = v5499;

    // 0x14185569c: mov rax, r11
    rax = v5388;

    // 0x1418556a6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3943;

    // 0x1418556ba: xor r13, rdx
    r13 = v5585;

    // 0x1418556c1: mov rcx, r13
    rcx = v5594;

    // 0x1418556c8: mov rax, r13
    rax = v5594;

    // 0x1418556eb: sub rax, r9
    rax = v5664;

    // 0x1418556fb: imul r10, rsi
    r10 = v5682;

    // 0x1418556ff: lea rax, [rdi + r9]
    rax = v5424;

    // 0x141855724: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4386;

    // 0x141855728: mov r11, rsi
    r11 = v5735;

    // 0x14185572b: xor r11, rdi
    r11 = v5733;

    // 0x141855732: mov rcx, r11
    rcx = v5746;

    // 0x141855739: mov rax, r11
    rax = v5746;

    // 0x141855750: mov r13, rsi
    r13 = v5735;

    // 0x141855753: xor r13, r15
    r13 = v5782;

    // 0x14185575a: mov rcx, r13
    rcx = v5793;

    // 0x141855761: mov r11, r13
    r11 = v5793;

    // 0x141855776: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2941;

    // 0x141855789: imul r14, rcx
    r14 = v5725;

    // 0x1418557b5: mov r15, rsi
    r15 = v5735;

    // 0x1418557b8: xor r15, rax
    r15 = v5902;

    // 0x1418557bf: mov rcx, r15
    rcx = v5913;

    // 0x1418557c6: mov r13, r15
    r13 = v5913;

    // 0x1418557cd: shr r13, cl
    r13 = v5928;

    // 0x1418557f7: mov r15, rsi
    r15 = v5735;

    // 0x1418557fa: xor r15, rax
    r15 = v5976;

    // 0x141855801: mov rcx, r15
    rcx = v5987;

    // 0x141855808: mov r13, r15
    r13 = v5987;

    // 0x141855845: xor rsi, rdx
    rsi = v6078;

    // 0x14185584c: mov rcx, rsi
    rcx = v6087;

    // 0x141855853: mov r15, rsi
    r15 = v6087;

    // 0x141855867: mov rcx, r15
    rcx = v6127;

    // 0x141855870: sub rcx, r9
    rcx = v6144;

    // 0x1418558a4: add r12, rdx
    r12 = v6210;

    // 0x1418558b1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2807;

    // 0x1418558b5: imul rcx, rdi
    rcx = t2;

    // 0x1418558c3: mov r8, rdi
    r8 = v6252;

    // 0x1418558c6: imul r8, rax
    r8 = t3;

    // 0x1418558ca: mov r13, qword ptr [rbp - 0x140]
    r13 = v3070;

    // 0x1418558d1: add r8, r13
    r8 = t4;

    // 0x1418558d4: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5547;

    // 0x1418558d8: or rbx, qword ptr [rbp - 0x78]
    rbx = v5411;

    // 0x1418558de: mov r9, qword ptr [rbp - 0x28]
    r9 = v3515;

    // 0x1418558e2: or r9, qword ptr [rbp - 0x30]
    r9 = v3435;

    // 0x1418558ec: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5001;

    // 0x141855901: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4852;

    // 0x14185590c: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4867;

    // 0x141855925: imul rax, rdi
    rax = t5;

    // 0x141855929: or r14, rbx
    r14 = v6278;

    // 0x14185592c: imul r8, r14
    r8 = v6268;

    // 0x141855930: add rcx, r8
    rcx = t6;

    // 0x141855933: sub rax, r8
    rax = t7;

    // 0x141855936: mov r10, rsi
    r10 = v6220;

    // 0x141855939: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5848;

    // 0x141855940: or r10, rdi
    r10 = v6389;

    // 0x141855943: mov rsi, r10
    rsi = v6391;

    // 0x141855946: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5567;

    // 0x141855951: imul rax, rsi
    rax = v6379;

    // 0x141855955: add rax, rcx
    rax = t8;

    // 0x141855971: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2792;

    // 0x141855981: mov rax, r10
    rax = v6391;

    // 0x14185598a: mov rsi, rdx
    rsi = v6400;

    // 0x141855997: imul rdx, rax
    rdx = v6497;

    // 0x1418559a8: imul rax, qword ptr [rbp - 0x148]
    rax = v2992;

    // 0x1418559b8: mov rax, qword ptr [rbp - 0x50]
    rax = v3021;

    // 0x1418559bc: imul rax, rbx
    rax = v6535;

    // 0x1418559ed: imul rax, r10
    rax = v6568;

    // 0x1418559f9: mov rax, qword ptr [rbp - 0x150]
    rax = v3057;

    // 0x141855a00: sub r11, rax
    r11 = t9;

    // 0x141855a03: imul r11, r10
    r11 = v6601;

    // 0x141855a07: add r11, rax
    r11 = t10;

    // 0x141855a0f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4437;

    // 0x141855a16: sub rdx, r13
    rdx = t11;

    // 0x141855a19: imul rdx, r10
    rdx = v6634;

    // 0x141855a1d: add rdx, r13
    rdx = t12;

    // 0x141855a28: mov rax, qword ptr [rbp - 0x80]
    rax = v3824;

    // 0x141855a2c: or rax, qword ptr [rbp - 0x88]
    rax = v3926;

    // 0x141855a33: mov r8, qword ptr [rbp - 0x170]
    r8 = v2850;

    // 0x141855a3a: mov rdx, r8
    rdx = v6674;

    // 0x141855a3d: or rdx, r10
    rdx = v6391;

    // 0x141855a40: mov r9, qword ptr [rbp - 0x138]
    r9 = v3715;

    // 0x141855a47: or rdx, r9
    rdx = v6678;

    // 0x141855a4a: or rdx, rax
    rdx = v6687;

    // 0x141855a57: imul rax, rdx
    rax = v6701;

    // 0x141855a86: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3109;

    // 0x141855a8d: imul rdx, rsi
    rdx = t13;

    // 0x141855a91: imul rsi, rbx
    rsi = v6736;

    // 0x141855aa2: imul r11, rsi
    r11 = t14;

    // 0x141855aa6: add r11, rdx
    r11 = t15;

    // 0x141855aa9: imul rsi, rax
    rsi = t16;

    // 0x141855aad: add rsi, qword ptr [rbp - 0x110]
    rsi = t17;

    // 0x141855ab4: imul rsi, r10
    rsi = v6771;

    // 0x141855ab8: add rsi, r11
    rsi = t18;

    // 0x141855ac3: mov rax, qword ptr [rbp - 0x160]
    rax = v3122;

    // 0x141855aca: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4403;

    // 0x141855ad1: sub rdx, rax
    rdx = t19;

    // 0x141855ad4: imul rdx, r10
    rdx = v6806;

    // 0x141855ad8: add rdx, rax
    rdx = t20;

    // 0x141855af1: mov rax, qword ptr [rbp - 0x168]
    rax = v3135;

    // 0x141855af8: imul rdx, rax
    rdx = t21;

    // 0x141855afc: imul rbx, rax
    rbx = v6841;

    // 0x141855b0e: imul r13, rbx
    r13 = t22;

    // 0x141855b12: add r13, rdx
    r13 = t23;

    // 0x141855b15: imul rax, r11
    rax = t24;

    // 0x141855b19: add rax, qword ptr [rbp - 0x58]
    rax = v6867;

    // 0x141855b1d: imul rbx, rsi
    rbx = t25;

    // 0x141855b21: add rbx, rax
    rbx = t26;

    // 0x141855b24: imul rbx, r10
    rbx = v6883;

    // 0x141855b28: add rbx, r13
    rbx = t27;

    // 0x141855b33: mov rax, qword ptr [rbp - 0x178]
    rax = v3148;

    // 0x141855b3a: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4420;

    // 0x141855b41: sub rsi, rax
    rsi = t28;

    // 0x141855b44: imul rsi, r10
    rsi = v6918;

    // 0x141855b48: add rsi, rax
    rsi = t29;

    // 0x141855b51: mov rax, qword ptr [rbp - 0x80]
    rax = v3824;

    // 0x141855b5e: mov rdx, rax
    rdx = v6961;

    // 0x141855b6d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5889;

    // 0x141855b79: or rdi, rax
    rdi = v6997;

    // 0x141855b86: imul r11, rdi
    r11 = v7006;

    // 0x141855b8a: mov rax, rdi
    rax = v6999;

    // 0x141855b97: mul rdx
    rax = v7014;

    // 0x141855b9a: add rdx, r11
    rdx = v7008;

    // 0x141855bbf: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3174;

    // 0x141855bca: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3161;

    // 0x141855bd8: add rdx, rbx
    rdx = v7068;

    // 0x141855bdb: add rdx, r11
    rdx = v7062;

    // 0x141855bf8: mov rbx, qword ptr [rbp - 0x190]
    rbx = v3187;

    // 0x141855bff: mov rdx, rbx
    rdx = v7117;

    // 0x141855c02: imul rdx, rax
    rdx = t30;

    // 0x141855c06: add rdx, qword ptr [rbp - 0x68]
    rdx = v7121;

    // 0x141855c0a: imul rdx, r14
    rdx = v7125;

    // 0x141855c18: imul r11, rbx
    r11 = t31;

    // 0x141855c1f: imul rax, rbx
    rax = t32;

    // 0x141855c23: add r11, rdx
    r11 = t33;

    // 0x141855c26: sub rax, rdx
    rax = t34;

    // 0x141855c29: imul rax, qword ptr [rbp - 0x28]
    rax = v7162;

    // 0x141855c2e: add rax, r11
    rax = t35;

    // 0x141855c39: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4632;

    // 0x141855c40: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5499;

    // 0x141855c57: mov r9, qword ptr [rbp - 0x70]
    r9 = v5547;

    // 0x141855c5f: add rax, rdx
    rax = v7193;

    // 0x141855c62: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5634;

    // 0x141855c76: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5567;

    // 0x141855c7a: imul rdx, rbx
    rdx = v7241;

    // 0x141855c7e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6327;

    // 0x141855c85: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2794;

    // 0x141855cb2: imul rdi, r10
    rdi = v7285;

    // 0x141855cf6: mov r11, qword ptr [rbp - 0x90]
    r11 = v3083;

    // 0x141855d0d: add rdx, rax
    rdx = v7398;

    // 0x141855d18: mov rax, qword ptr [rbp - 0x98]
    rax = v3537;

    // 0x141855d1f: imul rcx, rax
    rcx = v6432;

    // 0x141855d2d: imul rdx, rax
    rdx = v7431;

    // 0x141855d46: sub rdx, rax
    rdx = v7433;

    // 0x141855d56: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7461;

    // 0x141855d6f: sub rdx, rdi
    rdx = v7473;

    // 0x141855d7f: imul r8, rbx
    r8 = v7505;

    // 0x141855d93: imul r9, r10
    r9 = v7527;

    // 0x141855d9a: add rcx, rax
    rcx = v7539;

    // 0x141855da0: add rcx, rdi
    rcx = v7555;

    // 0x141855dc1: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7353;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7406;

    // 0x14038d65a: mov rsp, r12
    rsp = v6455;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t36;
    zmm0 = t37;
    zmm0 = t38;
    zmm0 = t39;
    zmm0 = t40;
    zmm0 = t41;
    zmm0 = t42;
    zmm0 = t43;
    zmm0 = t44;
    zmm0 = t45;

    // 0x14038d691: mov r12, rsp
    r12 = v8425;

    // 0x141deca0d: mov rbp, rsp
    rbp = v8517;

    // 0x141deca17: mov r13, r12
    r13 = v8434;

    // 0x141deca26: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8478;

    // 0x141deca52: mov r9, rax
    r9 = v8567;

    // 0x141deca55: xor r9, rdi
    r9 = v8569;

    // 0x141deca5c: mov rcx, r9
    rcx = v8580;

    // 0x141deca63: mov r8, r9
    r8 = v8580;

    // 0x141deca88: mov r9, rax
    r9 = v8567;

    // 0x141deca8b: xor r9, rdi
    r9 = v8630;

    // 0x141deca92: mov rcx, r9
    rcx = v8641;

    // 0x141deca99: mov r10, r9
    r10 = v8641;

    // 0x141decaad: mov r15, r8
    r15 = v8626;

    // 0x141decad0: mov r9, rax
    r9 = v8567;

    // 0x141decad3: mov r8, rax
    r8 = v8567;

    // 0x141decada: xor r9, rdi
    r9 = v8711;

    // 0x141decae1: mov rcx, r9
    rcx = v8735;

    // 0x141decae8: mov r10, r9
    r10 = v8735;

    // 0x141decb27: mov r10, r8
    r10 = v8715;

    // 0x141decb2a: xor r10, rdi
    r10 = v8828;

    // 0x141decb31: mov rcx, r10
    rcx = v8839;

    // 0x141decb38: mov r11, r10
    r11 = v8839;

    // 0x141decb72: imul r9, r15
    r9 = v8861;

    // 0x141decbb0: mov r11, rbx
    r11 = v8554;

    // 0x141decbd5: imul rdx, rbx
    rdx = v9020;

    // 0x141decbdc: mov rax, qword ptr [r12]
    rax = v8457;

    // 0x141decbf3: mov r12, qword ptr [r12 + 0x88]
    r12 = v6646;

    // 0x141decc0d: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x141decc1b: mov rax, qword ptr [r13 + 0x158]
    rax = v6930;

    // 0x141decc42: mov rdx, qword ptr [r13 + 0x170]
    rdx = v7174;

    // 0x141decc5e: mov rdi, qword ptr [r13 + 8]
    rdi = v6424;

    // 0x141decc62: mov rcx, qword ptr [r13 + 0x50]
    rcx = v6613;

    // 0x141decca9: add rcx, rsi
    rcx = t46;

    // 0x141deccb7: imul rdx, r15
    rdx = v9258;

    // 0x141deccc1: imul rsi, rbx
    rsi = v9272;

    // 0x141deccfd: mov r9, rax
    r9 = v9334;

    // 0x141decd29: add rdi, rax
    rdi = t47;

    // 0x141decd41: imul rdx, r15
    rdx = v9434;

    // 0x141decd4f: imul rsi, rbx
    rsi = v9450;

    // 0x141decdb9: imul r9, r15
    r9 = v9565;

    // 0x141decdc9: imul rsi, rbx
    rsi = v9579;

    // 0x141decdee: imul r9, r15
    r9 = v9634;

    // 0x141dece09: imul rsi, rbx
    rsi = v9659;

    // 0x141dece34: imul r14, r15
    r14 = v9736;

    // 0x141dece3b: imul rsi, rbx
    rsi = v9756;

    // 0x141dece59: mov r8, r11
    r8 = v8995;

    // 0x141dece7b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9115;

    // 0x141dece7f: mov r9, rsi
    r9 = v9845;

    // 0x141dece82: xor r9, rax
    r9 = t48;

    // 0x141dece85: imul r9, rax
    r9 = t49;

    // 0x141dece89: mov rcx, r9
    rcx = v9856;

    // 0x141dece8c: shr rcx, 0x3c
    rcx = t50;

    // 0x141dece90: mov rdi, r9
    rdi = v9856;

    // 0x141dece93: shr rdi, 0x20
    rdi = t51;

    // 0x141dece97: shr rdi, cl
    rdi = t52;

    // 0x141decea4: mov r11, rsi
    r11 = v9845;

    // 0x141decea7: mov rbx, rsi
    rbx = v9845;

    // 0x141deceaa: xor r11, r10
    r11 = t53;

    // 0x141decead: imul r11, r10
    r11 = t54;

    // 0x141deceb1: mov rcx, r11
    rcx = v9898;

    // 0x141deceb4: shr rcx, 0x3c
    rcx = t55;

    // 0x141deceb8: mov rsi, r11
    rsi = v9898;

    // 0x141decebb: shr rsi, 0x20
    rsi = t56;

    // 0x141decebf: shr rsi, cl
    rsi = t57;

    // 0x141decec2: xor rdi, r9
    rdi = t58;

    // 0x141decec5: imul rdi, rax
    rdi = t59;

    // 0x141decec9: xor rsi, r11
    rsi = t60;

    // 0x141dececc: imul rsi, r10
    rsi = t61;

    // 0x141deced0: xor rdi, rsi
    rdi = t62;

    // 0x141decedd: add rax, rdi
    rax = t63;

    // 0x141deceea: mov r9, rbx
    r9 = v9889;

    // 0x141deceed: xor r9, rdi
    r9 = t64;

    // 0x141decef0: imul r9, rdi
    r9 = t65;

    // 0x141decef4: mov rcx, r9
    rcx = v9977;

    // 0x141decef7: shr rcx, 0x3c
    rcx = t66;

    // 0x141decefb: mov r10, r9
    r10 = v9977;

    // 0x141decefe: shr r10, 0x20
    r10 = t67;

    // 0x141decf02: shr r10, cl
    r10 = t68;

    // 0x141decf05: xor r10, r9
    r10 = t69;

    // 0x141decf08: imul r10, rdi
    r10 = t70;

    // 0x141decf0c: xor r10, rsi
    r10 = t71;

    // 0x141decf19: xor r9, r10
    r9 = t72;

    // 0x141decf26: mov r10, rbx
    r10 = v9889;

    // 0x141decf29: xor r10, rdi
    r10 = t73;

    // 0x141decf2c: imul r10, rdi
    r10 = t74;

    // 0x141decf30: mov rcx, r10
    rcx = v10044;

    // 0x141decf33: shr rcx, 0x3c
    rcx = t75;

    // 0x141decf37: mov r11, r10
    r11 = v10044;

    // 0x141decf3a: shr r11, 0x20
    r11 = t76;

    // 0x141decf3e: shr r11, cl
    r11 = t77;

    // 0x141decf41: xor r11, r10
    r11 = t78;

    // 0x141decf44: imul r11, rdi
    r11 = t79;

    // 0x141decf48: xor r11, rsi
    r11 = t80;

    // 0x141decf55: xor rcx, r11
    rcx = t81;

    // 0x141decf5a: or rcx, r9
    rcx = t82;

    // 0x141decf5d: sete dil
    rdi = t83;

    // 0x141decf6b: mov r10, rbx
    r10 = v9889;

    // 0x141decf6e: xor r10, r9
    r10 = t84;

    // 0x141decf71: imul r10, r9
    r10 = t85;

    // 0x141decf75: mov rcx, r10
    rcx = v10127;

    // 0x141decf78: shr rcx, 0x3c
    rcx = t86;

    // 0x141decf7c: mov r11, r10
    r11 = v10127;

    // 0x141decf7f: shr r11, 0x20
    r11 = t87;

    // 0x141decf83: shr r11, cl
    r11 = t88;

    // 0x141decf95: xor r11, r10
    r11 = t89;

    // 0x141decf98: imul r11, r9
    r11 = t90;

    // 0x141decf9c: xor r11, rsi
    r11 = t91;

    // 0x141decfb1: sete cl
    rcx = t92;

    // 0x141decfb4: and ecx, edi
    rcx = t93;

    // 0x141decfbd: imul rax, rcx
    rax = t94;

    // 0x141decfe1: mov r10, r12
    r10 = v9085;

    // 0x141decfe4: xor r10, rdi
    r10 = t95;

    // 0x141decfe7: imul r10, rdi
    r10 = t96;

    // 0x141decfeb: mov rcx, r10
    rcx = v10273;

    // 0x141decfee: shr rcx, 0x3c
    rcx = t97;

    // 0x141decff2: mov r9, r10
    r9 = v10273;

    // 0x141decff5: shr r9, 0x20
    r9 = t98;

    // 0x141decff9: shr r9, cl
    r9 = t99;

    // 0x141ded006: mov rbx, r12
    rbx = v9085;

    // 0x141ded009: xor rbx, r11
    rbx = t100;

    // 0x141ded00c: imul rbx, r11
    rbx = t101;

    // 0x141ded010: mov rcx, rbx
    rcx = v10313;

    // 0x141ded013: shr rcx, 0x3c
    rcx = t102;

    // 0x141ded017: mov rsi, rbx
    rsi = v10313;

    // 0x141ded01a: shr rsi, 0x20
    rsi = t103;

    // 0x141ded01e: shr rsi, cl
    rsi = t104;

    // 0x141ded021: xor r9, r10
    r9 = t105;

    // 0x141ded024: imul r9, rdi
    r9 = t106;

    // 0x141ded028: xor rsi, rbx
    rsi = t107;

    // 0x141ded02b: imul rsi, r11
    rsi = t108;

    // 0x141ded02f: xor r9, rsi
    r9 = t109;

    // 0x141ded03c: xor rdi, r9
    rdi = t110;

    // 0x141ded049: mov r10, r12
    r10 = v9085;

    // 0x141ded04c: xor r10, r9
    r10 = t111;

    // 0x141ded04f: imul r10, r9
    r10 = t112;

    // 0x141ded053: mov rcx, r10
    rcx = v10391;

    // 0x141ded056: shr rcx, 0x3c
    rcx = t113;

    // 0x141ded05a: mov r11, r10
    r11 = v10391;

    // 0x141ded05d: shr r11, 0x20
    r11 = t114;

    // 0x141ded061: shr r11, cl
    r11 = t115;

    // 0x141ded064: xor r11, r10
    r11 = t116;

    // 0x141ded067: imul r11, r9
    r11 = t117;

    // 0x141ded06b: xor r11, rsi
    r11 = t118;

    // 0x141ded078: xor r9, r11
    r9 = t119;

    // 0x141ded085: mov r11, r12
    r11 = v9085;

    // 0x141ded08f: xor r11, r10
    r11 = t120;

    // 0x141ded092: imul r11, r10
    r11 = t121;

    // 0x141ded096: mov rcx, r11
    rcx = v10469;

    // 0x141ded099: shr rcx, 0x3c
    rcx = t122;

    // 0x141ded09d: mov rbx, r11
    rbx = v10469;

    // 0x141ded0a0: shr rbx, 0x20
    rbx = t123;

    // 0x141ded0a4: shr rbx, cl
    rbx = t124;

    // 0x141ded0a7: or r9, rdi
    r9 = t125;

    // 0x141ded0aa: xor rbx, r11
    rbx = t126;

    // 0x141ded0ad: imul rbx, r10
    rbx = t127;

    // 0x141ded0b1: xor rbx, rsi
    rbx = t128;

    // 0x141ded0be: xor rcx, rbx
    rcx = t129;

    // 0x141ded0db: sub r11, rax
    r11 = t130;

    // 0x141ded0de: imul r11, rdi
    r11 = v10556;

    // 0x141ded0e2: or rcx, r9
    rcx = t131;

    // 0x141ded0ea: sete cl
    rcx = t132;

    // 0x141ded0ed: and ecx, edx
    rcx = t133;

    // 0x141ded0ef: mov r8, rcx
    r8 = v10580;

    // 0x141ded100: mov rdi, r12
    rdi = v9085;

    // 0x141ded103: xor rdi, rdx
    rdi = t134;

    // 0x141ded106: imul rdi, rdx
    rdi = t135;

    // 0x141ded10a: mov rcx, rdi
    rcx = v10611;

    // 0x141ded10d: shr rcx, 0x3c
    rcx = t136;

    // 0x141ded111: mov r10, rdi
    r10 = v10611;

    // 0x141ded114: shr r10, 0x20
    r10 = t137;

    // 0x141ded118: shr r10, cl
    r10 = t138;

    // 0x141ded11b: xor r10, rdi
    r10 = t139;

    // 0x141ded11e: imul r10, rdx
    r10 = t140;

    // 0x141ded122: xor r10, rsi
    r10 = t141;

    // 0x141ded125: add r11, rax
    r11 = t142;

    // 0x141ded128: sub r10, r11
    r10 = t143;

    // 0x141ded135: add rbx, r10
    rbx = t144;

    // 0x141ded142: mov r12, qword ptr [rbp - 0x70]
    r12 = v8541;

    // 0x141ded146: mov rsi, r12
    rsi = v10686;

    // 0x141ded149: xor rsi, rdx
    rsi = v10684;

    // 0x141ded150: mov rcx, rsi
    rcx = v10697;

    // 0x141ded157: mov rax, rsi
    rax = v10697;

    // 0x141ded16e: mov rdi, r12
    rdi = v10686;

    // 0x141ded171: xor rdi, rsi
    rdi = v10733;

    // 0x141ded178: mov rcx, rdi
    rcx = v10744;

    // 0x141ded17f: mov r10, rdi
    r10 = v10744;

    // 0x141ded194: imul rbx, r8
    rbx = t145;

    // 0x141ded1af: setne r8b
    r8 = t146;

    // 0x141ded1c1: mov rsi, r12
    rsi = v10686;

    // 0x141ded1c4: xor rsi, rdx
    rsi = v10825;

    // 0x141ded1cb: mov rcx, rsi
    rcx = v10836;

    // 0x141ded1d2: mov rdi, rsi
    rdi = v10836;

    // 0x141ded1d9: shr rdi, cl
    rdi = v10851;

    // 0x141ded1ff: setne r9b
    r9 = t147;

    // 0x141ded211: mov rsi, r12
    rsi = v10686;

    // 0x141ded214: xor rsi, rdx
    rsi = v10919;

    // 0x141ded21b: mov rcx, rsi
    rcx = v10930;

    // 0x141ded222: mov rdi, rsi
    rdi = v10930;

    // 0x141ded236: mov eax, r9d
    rax = t148;

    // 0x141ded239: or al, r8b
    rax = t149;

    // 0x141ded250: setne r8b
    r8 = t146;

    // 0x141ded258: add rbx, r11
    rbx = t150;

    // 0x141ded265: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8567;

    // 0x141ded269: xor rsi, rdx
    rsi = v11021;

    // 0x141ded270: mov rcx, rsi
    rcx = v11032;

    // 0x141ded27e: mov rdi, rsi
    rdi = v11032;

    // 0x141ded29a: or al, r8b
    rax = t149;

    // 0x141ded2b5: sub r15, rbx
    r15 = t151;

    // 0x141ded2bc: mov rax, rdi
    rax = v11083;

    // 0x141ded2bf: sub rax, rbx
    rax = t152;

    // 0x141ded2c2: mov r10, rbx
    r10 = v11013;

    // 0x141ded2cc: sub rax, r15
    rax = v11146;

    // 0x141ded2d9: mov rsi, r12
    rsi = v10686;

    // 0x141ded2dc: xor rsi, rdx
    rsi = v11175;

    // 0x141ded2e3: mov rcx, rsi
    rcx = v11186;

    // 0x141ded2ea: mov rdi, rsi
    rdi = v11186;

    // 0x141ded2fe: add rbx, rax
    rbx = t153;

    // 0x141ded312: mov rsi, r12
    rsi = v10686;

    // 0x141ded315: mov r11, r12
    r11 = v10686;

    // 0x141ded318: xor rsi, rax
    rsi = v11236;

    // 0x141ded31f: mov rcx, rsi
    rcx = v11249;

    // 0x141ded326: mov rdx, rsi
    rdx = v11249;

    // 0x141ded337: mov rax, qword ptr [rbp - 0x28]
    rax = v8915;

    // 0x141ded346: mov rax, qword ptr [rbp - 0x50]
    rax = v9812;

    // 0x141ded357: add r8, r10
    r8 = v11154;

    // 0x141ded364: sub r10, r8
    r10 = t154;

    // 0x141ded394: mov rsi, r11
    rsi = v11240;

    // 0x141ded397: xor r11, rdi
    r11 = v11386;

    // 0x141ded39e: mov rcx, r11
    rcx = v11397;

    // 0x141ded3a5: mov r13, r11
    r13 = v11397;

    // 0x141ded3dd: mov rax, rsi
    rax = v11388;

    // 0x141ded3e0: xor rax, r14
    rax = v11474;

    // 0x141ded3e7: mov rcx, rax
    rcx = v11485;

    // 0x141ded3ee: mov r13, rax
    r13 = v11485;

    // 0x141ded402: mov r11, qword ptr [rbp - 0x30]
    r11 = v9698;

    // 0x141ded441: xor rsi, r13
    rsi = v11597;

    // 0x141ded448: mov rcx, rsi
    rcx = v11606;

    // 0x141ded44f: mov r11, rsi
    r11 = v11606;

    // 0x141ded463: mov r9, qword ptr [rbp - 0x40]
    r9 = v9784;

    // 0x141ded467: mov r12, qword ptr [rbp - 0x38]
    r12 = v9824;

    // 0x141ded479: mov rcx, r11
    rcx = v11663;

    // 0x141ded47c: sub rcx, qword ptr [rbp - 0x90]
    rcx = t155;

    // 0x141ded483: sub rcx, r15
    rcx = v11672;

    // 0x141ded486: sub rcx, rbx
    rcx = v11680;

    // 0x141ded489: sub rcx, r10
    rcx = v11688;

    // 0x141ded496: add rdx, rcx
    rdx = t156;

    // 0x141ded499: add r8, qword ptr [rbp - 0x88]
    r8 = t157;

    // 0x141ded4a0: add r8, r10
    r8 = v11714;

    // 0x141ded4ad: add rcx, r8
    rcx = t158;

    // 0x141ded4ba: mov rsi, rax
    rsi = v11742;

    // 0x141ded4c1: add rcx, rdx
    rcx = v11732;

    // 0x141ded4ca: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10989;

    // 0x141ded4db: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10900;

    // 0x141ded4e5: or r15, qword ptr [rbp - 0x128]
    r15 = v8997;

    // 0x141ded4fd: mov r12, qword ptr [rbp - 0x98]
    r12 = v8539;

    // 0x141ded508: mov rdx, rsi
    rdx = v11753;

    // 0x141ded50b: or rdx, qword ptr [rbp - 0x20]
    rdx = v11346;

    // 0x141ded50f: or r15, rdx
    r15 = v11812;

    // 0x141ded512: mov r10, qword ptr [rbp - 0x28]
    r10 = v11291;

    // 0x141ded516: or r15, r10
    r15 = v11851;

    // 0x141ded519: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9396;

    // 0x141ded520: imul rcx, r15
    rcx = v11867;

    // 0x141ded524: add rcx, rax
    rcx = t159;

    // 0x141ded52c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9072;

    // 0x141ded533: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9292;

    // 0x141ded53a: sub rcx, rsi
    rcx = v11892;

    // 0x141ded541: add rcx, rsi
    rcx = v11894;

    // 0x141ded549: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9239;

    // 0x141ded550: imul rcx, r15
    rcx = v11927;

    // 0x141ded554: add rcx, qword ptr [rbp - 0x108]
    rcx = t160;

    // 0x141ded560: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9316;

    // 0x141ded567: add rcx, qword ptr [rbp - 0xc0]
    rcx = t161;

    // 0x141ded56e: sub rcx, qword ptr [rbp - 0xd8]
    rcx = t162;

    // 0x141ded575: imul rcx, r15
    rcx = v11962;

    // 0x141ded579: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9334;

    // 0x141ded57d: add rcx, rsi
    rcx = t163;

    // 0x141ded580: mov rdi, rcx
    rdi = v11976;

    // 0x141ded583: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9812;

    // 0x141ded59b: mov rcx, rsi
    rcx = v12003;

    // 0x141ded59e: mov r8, qword ptr [rbp - 0x70]
    r8 = v8541;

    // 0x141ded5a2: sub rcx, r8
    rcx = v12032;

    // 0x141ded5a5: mov r9, qword ptr [rbp - 0x18]
    r9 = v11112;

    // 0x141ded5bb: sub rdi, rcx
    rdi = v12052;

    // 0x141ded5c2: add rdi, rcx
    rdi = v12046;

    // 0x141ded5c5: add r8, rdi
    r8 = v12068;

    // 0x141ded5cf: add rdi, r8
    rdi = v12076;

    // 0x141ded5da: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10580;

    // 0x141ded5de: or rdi, qword ptr [rbp - 0xd0]
    rdi = t164;

    // 0x141ded5e9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9102;

    // 0x141ded5f0: mov rsi, qword ptr [rbp - 0x140]
    rsi = v9167;

    // 0x141ded5f7: sub rsi, rcx
    rsi = t165;

    // 0x141ded5fa: imul rsi, rdi
    rsi = t166;

    // 0x141ded5fe: mov r13, qword ptr [rbp - 0x138]
    r13 = v9186;

    // 0x141ded605: sub r13, rcx
    r13 = t165;

    // 0x141ded608: sub r13, rsi
    r13 = t167;

    // 0x141ded60f: add r13, rsi
    r13 = v12147;

    // 0x141ded612: add rcx, r13
    rcx = t168;

    // 0x141ded615: or rdx, r10
    rdx = v11858;

    // 0x141ded618: neg r13
    r13 = t169;

    // 0x141ded61f: add r13, rcx
    r13 = v12181;

    // 0x141ded622: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9377;

    // 0x141ded626: add rcx, qword ptr [rbp - 0x78]
    rcx = t170;

    // 0x141ded62a: imul rcx, r15
    rcx = v12218;

    // 0x141ded62e: add rcx, rax
    rcx = t171;

    // 0x141ded635: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9141;

    // 0x141ded63c: mov r9, qword ptr [rbp - 0x118]
    r9 = v9481;

    // 0x141ded643: sub r9, rdi
    r9 = v12251;

    // 0x141ded646: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9128;

    // 0x141ded64d: mov r10, qword ptr [rbp - 0x120]
    r10 = v9502;

    // 0x141ded654: sbb r10, rsi
    r10 = v12263;

    // 0x141ded670: mov rcx, r9
    rcx = v12304;

    // 0x141ded673: mov rax, rdi
    rax = v12249;

    // 0x141ded676: add rcx, rdi
    rcx = v12249;

    // 0x141ded679: mov r8, r10
    r8 = v12300;

    // 0x141ded67f: mov rbx, qword ptr [rbp - 0x160]
    rbx = v8900;

    // 0x141ded6a6: add rdx, rdi
    rdx = v12348;

    // 0x141ded6a9: mov rdi, rsi
    rdi = v12261;

    // 0x141ded6b0: add rdi, rdx
    rdi = v12359;

    // 0x141ded6b3: mov rdx, r9
    rdx = v12304;

    // 0x141ded6be: sbb rsi, r10
    rsi = v12391;

    // 0x141ded6c1: sub rax, r9
    rax = v12354;

    // 0x141ded6c4: sbb rdi, r10
    rdi = v12373;

    // 0x141ded6cf: add rcx, rax
    rcx = v12421;

    // 0x141ded6d5: mov r10, rdi
    r10 = v12417;

    // 0x141ded6e8: mov r9, qword ptr [rbp - 0x50]
    r9 = v9812;

    // 0x141ded6fa: mov r14, qword ptr [rbp - 0xa8]
    r14 = v11461;

    // 0x141ded707: sub rdx, rax
    rdx = v12383;

    // 0x141ded70a: mov rax, rsi
    rax = v12393;

    // 0x141ded70d: sbb rax, r10
    rax = v12509;

    // 0x141ded718: add rdx, rcx
    rdx = v12425;

    // 0x141ded71e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12230;

    // 0x141ded744: mov rdx, r9
    rdx = v12463;

    // 0x141ded778: mov rax, qword ptr [rbp - 0x168]
    rax = v9154;

    // 0x141ded77f: sub rax, rdx
    rax = t172;

    // 0x141ded782: imul rax, r15
    rax = v12651;

    // 0x141ded786: add rax, rdx
    rax = t173;

    // 0x141ded7a2: mov r10, qword ptr [rbp - 0x28]
    r10 = v11291;

    // 0x141ded7b4: sub rcx, rax
    rcx = v12698;

    // 0x141ded7b7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11346;

    // 0x141ded7bf: sub r11, rax
    r11 = v11663;

    // 0x141ded7c2: sub r11, rcx
    r11 = v12714;

    // 0x141ded7d2: add rax, qword ptr [rbp - 0x88]
    rax = v9059;

    // 0x141ded7d9: mov r11, qword ptr [rbp - 0x38]
    r11 = v11742;

    // 0x141ded7e1: add rax, rcx
    rax = v12740;

    // 0x141ded7f1: add rcx, rdx
    rcx = v12764;

    // 0x141ded806: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10210;

    // 0x141ded80d: imul rax, rdx
    rax = t174;

    // 0x141ded81b: imul rcx, rdx
    rcx = t175;

    // 0x141ded829: add rdx, rcx
    rdx = t176;

    // 0x141ded82c: imul rdx, qword ptr [rbp - 0x48]
    rdx = t177;

    // 0x141ded831: sub rcx, rdx
    rcx = t178;

    // 0x141ded83e: add rdi, rcx
    rdi = t179;

    // 0x141ded846: sub rcx, rdi
    rcx = v12819;

    // 0x141ded853: lea r9, [rcx + r8]
    r9 = t180;

    // 0x141ded85b: sub rcx, r9
    rcx = v12841;

    // 0x141ded868: add r10, rcx
    r10 = t181;

    // 0x141ded86f: sub rcx, r10
    rcx = v12857;

    // 0x141ded872: add rcx, r8
    rcx = t182;

    // 0x141ded879: add rax, qword ptr [rbp - 0x80]
    rax = t183;

    // 0x141ded87d: add rax, rdx
    rax = t184;

    // 0x141ded880: add rax, rdi
    rax = v12907;

    // 0x141ded883: add rax, r9
    rax = v12915;

    // 0x141ded886: add rax, r10
    rax = v12923;

    // 0x141ded889: add rax, rcx
    rax = v12931;

    // 0x141ded896: add rcx, rax
    rcx = t185;

    // 0x141ded899: add rcx, qword ptr [rbp - 0x40]
    rcx = t186;

    // 0x141ded8a4: pop rbp
    rbp = v7613;

    // 0x1404377da: mov rsp, r12
    rsp = v11829;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11873;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6513;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11908;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11933;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11984;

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
    rax = v12096;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6783;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12208;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6818;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6895;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12543;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12663;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404377ea: ret
    rsp = 0x7fff001ff210;

    // 0x1403f82db: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x1403f82e0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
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
    *(uint8_t*)0x7fff001fee97 = t201;
    *(uint8_t*)0x7fff001fee96 = t202;
    *(uint8_t*)0x7fff001fee95 = t203;
    *(uint8_t*)0x7fff001fee94 = t204;
    *(uint8_t*)0x7fff001fee93 = t205;
    *(uint8_t*)0x7fff001fee92 = t206;
    *(uint8_t*)0x7fff001fee91 = t207;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t208;
    *(uint8_t*)0x7fff001feece = t209;
    *(uint8_t*)0x7fff001feecd = t210;
    *(uint8_t*)0x7fff001feecc = t211;
    *(uint8_t*)0x7fff001feecb = t212;
    *(uint8_t*)0x7fff001feeca = t213;
    *(uint8_t*)0x7fff001feec9 = t214;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f82ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142977393: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429773a4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141854d16: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141854d28: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x2e;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x8a;
    *(uint8_t*)0x7fff001fed8c = 0x73;
    *(uint8_t*)0x7fff001fed8b = 0x91;
    *(uint8_t*)0x7fff001fed8a = 0x99;
    *(uint8_t*)0x7fff001fed89 = 0x66;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141854d34: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t271;
    *(uint8_t*)0x7fff001fedfe = t272;
    *(uint8_t*)0x7fff001fedfd = t273;
    *(uint8_t*)0x7fff001fedfc = t274;
    *(uint8_t*)0x7fff001fedfb = t275;
    *(uint8_t*)0x7fff001fedfa = t276;
    *(uint8_t*)0x7fff001fedf9 = t277;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141854d60: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6eb7657f7438be2b;

    // 0x141854d67: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2850;

    // 0x141854d7a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6eb7657f7438be2c;

    // 0x141854d81: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x141854db2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1e26416c534ca2c0;

    // 0x141854dbc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2941;

    // 0x141854de1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t278;
    *(uint8_t*)0x7fff001fecee = t279;
    *(uint8_t*)0x7fff001feced = t280;
    *(uint8_t*)0x7fff001fecec = t281;
    *(uint8_t*)0x7fff001feceb = t282;
    *(uint8_t*)0x7fff001fecea = t283;
    *(uint8_t*)0x7fff001fece9 = t284;
    *(uint64_t*)0x7fff001fece8 = v2992;

    // 0x141854df2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v3021;

    // 0x141854dfd: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x141854e08: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t285;
    *(uint8_t*)0x7fff001fece6 = t286;
    *(uint8_t*)0x7fff001fece5 = t287;
    *(uint8_t*)0x7fff001fece4 = t288;
    *(uint8_t*)0x7fff001fece3 = t289;
    *(uint8_t*)0x7fff001fece2 = t290;
    *(uint8_t*)0x7fff001fece1 = t291;
    *(uint64_t*)0x7fff001fece0 = v3057;

    // 0x141854e16: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t292;
    *(uint8_t*)0x7fff001fecf6 = t293;
    *(uint8_t*)0x7fff001fecf5 = t294;
    *(uint8_t*)0x7fff001fecf4 = t295;
    *(uint8_t*)0x7fff001fecf3 = t296;
    *(uint8_t*)0x7fff001fecf2 = t297;
    *(uint8_t*)0x7fff001fecf1 = t298;
    *(uint64_t*)0x7fff001fecf0 = v3070;

    // 0x141854e24: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3083;

    // 0x141854e32: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3096;

    // 0x141854e40: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t299;
    *(uint8_t*)0x7fff001fed96 = t300;
    *(uint8_t*)0x7fff001fed95 = t301;
    *(uint8_t*)0x7fff001fed94 = t302;
    *(uint8_t*)0x7fff001fed93 = t303;
    *(uint8_t*)0x7fff001fed92 = t304;
    *(uint8_t*)0x7fff001fed91 = t305;
    *(uint64_t*)0x7fff001fed90 = v3109;

    // 0x141854e4e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t306;
    *(uint8_t*)0x7fff001fecd6 = t307;
    *(uint8_t*)0x7fff001fecd5 = t308;
    *(uint8_t*)0x7fff001fecd4 = t309;
    *(uint8_t*)0x7fff001fecd3 = t310;
    *(uint8_t*)0x7fff001fecd2 = t311;
    *(uint8_t*)0x7fff001fecd1 = t312;
    *(uint64_t*)0x7fff001fecd0 = v3122;

    // 0x141854e5c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t313;
    *(uint8_t*)0x7fff001fecce = t314;
    *(uint8_t*)0x7fff001feccd = t315;
    *(uint8_t*)0x7fff001feccc = t316;
    *(uint8_t*)0x7fff001feccb = t317;
    *(uint8_t*)0x7fff001fecca = t318;
    *(uint8_t*)0x7fff001fecc9 = t319;
    *(uint64_t*)0x7fff001fecc8 = v3135;

    // 0x141854e6a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t320;
    *(uint8_t*)0x7fff001fecbe = t321;
    *(uint8_t*)0x7fff001fecbd = t322;
    *(uint8_t*)0x7fff001fecbc = t323;
    *(uint8_t*)0x7fff001fecbb = t324;
    *(uint8_t*)0x7fff001fecba = t325;
    *(uint8_t*)0x7fff001fecb9 = t326;
    *(uint64_t*)0x7fff001fecb8 = v3148;

    // 0x141854e78: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3161;

    // 0x141854e86: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3174;

    // 0x141854e94: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t327;
    *(uint8_t*)0x7fff001feca6 = t328;
    *(uint8_t*)0x7fff001feca5 = t329;
    *(uint8_t*)0x7fff001feca4 = t330;
    *(uint8_t*)0x7fff001feca3 = t331;
    *(uint8_t*)0x7fff001feca2 = t332;
    *(uint8_t*)0x7fff001feca1 = t333;
    *(uint64_t*)0x7fff001feca0 = v3187;

    // 0x141854f7c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3435;

    // 0x141854fbf: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3515;

    // 0x141854fd0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3537;

    // 0x141855068: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3715;

    // 0x14185507c: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3202;

    // 0x1418550a2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3635;

    // 0x1418550b8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3824;

    // 0x1418550fd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141855104: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3926;

    // 0x141855115: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3943;

    // 0x1418551eb: mov qword ptr [rcx + r8], rdx
    *(uint64_t*)0x7fff001ff138 = v4187;

    // 0x1418552b2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4386;

    // 0x1418552be: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4403;

    // 0x1418552cd: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4420;

    // 0x1418552dc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4437;

    // 0x141855300: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xb3;
    *(uint8_t*)0x7fff001fed36 = 0xe6;
    *(uint8_t*)0x7fff001fed35 = 0x49;
    *(uint8_t*)0x7fff001fed34 = 0xf9;
    *(uint8_t*)0x7fff001fed33 = 0x8b;
    *(uint8_t*)0x7fff001fed32 = 0x7e;
    *(uint8_t*)0x7fff001fed31 = 0x6c;
    *(uint64_t*)0x7fff001fed30 = v4464;

    // 0x141855324: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t334;
    *(uint8_t*)0x7fff001fed26 = t335;
    *(uint8_t*)0x7fff001fed25 = t336;
    *(uint8_t*)0x7fff001fed24 = t337;
    *(uint8_t*)0x7fff001fed23 = t338;
    *(uint8_t*)0x7fff001fed22 = t339;
    *(uint8_t*)0x7fff001fed21 = t340;
    *(uint64_t*)0x7fff001fed20 = v4495;

    // 0x141855335: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xbf;
    *(uint8_t*)0x7fff001fedd6 = 0x54;
    *(uint8_t*)0x7fff001fedd5 = 0xbc;
    *(uint8_t*)0x7fff001fedd4 = 0xc;
    *(uint8_t*)0x7fff001fedd3 = 0x32;
    *(uint8_t*)0x7fff001fedd2 = 0x94;
    *(uint8_t*)0x7fff001fedd1 = 0xc7;
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x14185539c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xfb;
    *(uint8_t*)0x7fff001fed1e = 0x9f;
    *(uint8_t*)0x7fff001fed1d = 0x76;
    *(uint8_t*)0x7fff001fed1c = 0xe9;
    *(uint8_t*)0x7fff001fed1b = 0x71;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0x8b;
    *(uint64_t*)0x7fff001fed18 = v4632;

    // 0x141855462: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4852;

    // 0x14185546d: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v4867;

    // 0x14185548e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xb2;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0x36;
    *(uint8_t*)0x7fff001fed64 = 0xfa;
    *(uint8_t*)0x7fff001fed63 = 0x76;
    *(uint8_t*)0x7fff001fed62 = 0xdf;
    *(uint8_t*)0x7fff001fed61 = 0xf6;
    *(uint64_t*)0x7fff001fed60 = v4903;

    // 0x1418554a2: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x4c;
    *(uint8_t*)0x7fff001fed4e = 0x19;
    *(uint8_t*)0x7fff001fed4d = 0xb6;
    *(uint8_t*)0x7fff001fed4c = 0x6;
    *(uint8_t*)0x7fff001fed4b = 0x74;
    *(uint8_t*)0x7fff001fed4a = 0x81;
    *(uint8_t*)0x7fff001fed49 = 0x94;
    *(uint64_t*)0x7fff001fed48 = v4709;

    // 0x1418554dd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x8a;
    *(uint8_t*)0x7fff001fed6e = 0x26;
    *(uint8_t*)0x7fff001fed6d = 0x31;
    *(uint8_t*)0x7fff001fed6c = 0xb0;
    *(uint8_t*)0x7fff001fed6b = 0x10;
    *(uint8_t*)0x7fff001fed6a = 0xad;
    *(uint8_t*)0x7fff001fed69 = 0xc2;
    *(uint64_t*)0x7fff001fed68 = v5001;

    // 0x14185550e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5061;

    // 0x14185563a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5411;

    // 0x14185567f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xcf;
    *(uint8_t*)0x7fff001fed46 = 0x63;
    *(uint8_t*)0x7fff001fed45 = 0xe7;
    *(uint8_t*)0x7fff001fed44 = 0x39;
    *(uint8_t*)0x7fff001fed43 = 0x8f;
    *(uint8_t*)0x7fff001fed42 = 0xfa;
    *(uint8_t*)0x7fff001fed41 = 0xb9;
    *(uint64_t*)0x7fff001fed40 = v5499;

    // 0x1418556a2: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5547;

    // 0x1418556ac: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5567;

    // 0x1418556dd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x7a;
    *(uint8_t*)0x7fff001fee1e = 0x8b;
    *(uint8_t*)0x7fff001fee1d = 0x52;
    *(uint8_t*)0x7fff001fee1c = 0xd;
    *(uint8_t*)0x7fff001fee1b = 0xc8;
    *(uint8_t*)0x7fff001fee1a = 0x5d;
    *(uint8_t*)0x7fff001fee19 = 0x97;
    *(uint64_t*)0x7fff001fee18 = v5634;

    // 0x141855703: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5694;

    // 0x141855782: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5848;

    // 0x14185579d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6f5418a143a2bb46;

    // 0x1418557a4: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5889;

    // 0x1418557e4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5ae38320a4d4a072;

    // 0x1418557ea: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141855830: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x775b7d32408720d3;

    // 0x141855838: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1418558a0: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6220;

    // 0x141855917: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6327;

    // 0x14185594d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6402;

    // 0x14185596d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0xf2;
    *(uint8_t*)0x7fff001fedfd = 0x1b;
    *(uint8_t*)0x7fff001fedfc = 0x6;
    *(uint8_t*)0x7fff001fedfb = 0x54;
    *(uint8_t*)0x7fff001fedfa = 0xb6;
    *(uint8_t*)0x7fff001fedf9 = 0x77;
    *(uint64_t*)0x7fff001fedf8 = v6436;

    // 0x141855978: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xc5;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x1b;
    *(uint8_t*)0x7fff001fee44 = 0x6;
    *(uint8_t*)0x7fff001fee43 = 0x54;
    *(uint8_t*)0x7fff001fee42 = 0xb6;
    *(uint8_t*)0x7fff001fee41 = 0x77;
    *(uint64_t*)0x7fff001fee40 = v6436;

    // 0x14185597c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v6424;

    // 0x1418559b0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
    *(uint64_t*)0x7fff001fee70 = v6513;

    // 0x1418559f4: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6580;

    // 0x141855a0a: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
    *(uint64_t*)0x7fff001fee90 = v6613;

    // 0x141855a20: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
    *(uint64_t*)0x7fff001feec8 = v6646;

    // 0x141855a70: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6717;

    // 0x141855abb: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v6783;

    // 0x141855adb: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
    *(uint64_t*)0x7fff001fef60 = v6818;

    // 0x141855b2b: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v6895;

    // 0x141855bb7: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v6930;

    // 0x141855bde: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7072;

    // 0x141855be6: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7085;

    // 0x141855c31: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v7174;

    // 0x141855cb9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7323;

    // 0x141855cdc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7353;

    // 0x141855d10: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7406;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7617;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t404;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1c7 = v2644;
    *(uint8_t*)0x7fff001ff1c6 = v2645;
    *(uint8_t*)0x7fff001ff1c5 = v2646;
    *(uint8_t*)0x7fff001ff1c4 = v2647;
    *(uint8_t*)0x7fff001ff1c3 = v2648;
    *(uint8_t*)0x7fff001ff1c2 = v2649;
    *(uint8_t*)0x7fff001ff1c1 = v2650;
    *(uint8_t*)0x7fff001ff1c0 = v2651;
    *(uint8_t*)0x7fff001ff1bf = v7183;
    *(uint8_t*)0x7fff001ff1be = v7184;
    *(uint8_t*)0x7fff001ff1bd = v7185;
    *(uint8_t*)0x7fff001ff1bc = v7186;
    *(uint8_t*)0x7fff001ff1bb = v7187;
    *(uint8_t*)0x7fff001ff1ba = v7188;
    *(uint8_t*)0x7fff001ff1b9 = v7189;
    *(uint128_t*)0x7fff001ff1b8 = v7703;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t405;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1a7 = v7050;
    *(uint8_t*)0x7fff001ff1a6 = v7051;
    *(uint8_t*)0x7fff001ff1a5 = v7052;
    *(uint8_t*)0x7fff001ff1a4 = v7053;
    *(uint8_t*)0x7fff001ff1a3 = v7054;
    *(uint8_t*)0x7fff001ff1a2 = v7055;
    *(uint8_t*)0x7fff001ff1a1 = v7056;
    *(uint8_t*)0x7fff001ff19f = v6904;
    *(uint8_t*)0x7fff001ff19e = v6905;
    *(uint8_t*)0x7fff001ff19d = v6906;
    *(uint8_t*)0x7fff001ff19c = v6907;
    *(uint8_t*)0x7fff001ff19b = v6908;
    *(uint8_t*)0x7fff001ff19a = v6909;
    *(uint8_t*)0x7fff001ff199 = v6910;
    *(uint128_t*)0x7fff001ff198 = v7764;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t406;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff177 = v2535;
    *(uint8_t*)0x7fff001ff176 = v2536;
    *(uint8_t*)0x7fff001ff175 = v2537;
    *(uint8_t*)0x7fff001ff174 = v2538;
    *(uint8_t*)0x7fff001ff173 = v2539;
    *(uint8_t*)0x7fff001ff172 = v2540;
    *(uint8_t*)0x7fff001ff171 = v2541;
    *(uint8_t*)0x7fff001ff170 = v2542;
    *(uint8_t*)0x7fff001ff16f = v6827;
    *(uint8_t*)0x7fff001ff16e = v6828;
    *(uint8_t*)0x7fff001ff16d = v6829;
    *(uint8_t*)0x7fff001ff16c = v6830;
    *(uint8_t*)0x7fff001ff16b = v6831;
    *(uint8_t*)0x7fff001ff16a = v6832;
    *(uint8_t*)0x7fff001ff169 = v6833;
    *(uint128_t*)0x7fff001ff168 = v7855;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t407;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v2494;
    *(uint8_t*)0x7fff001ff156 = v2495;
    *(uint8_t*)0x7fff001ff155 = v2496;
    *(uint8_t*)0x7fff001ff154 = v2497;
    *(uint8_t*)0x7fff001ff153 = v2498;
    *(uint8_t*)0x7fff001ff152 = v2499;
    *(uint8_t*)0x7fff001ff151 = v2500;
    *(uint8_t*)0x7fff001ff150 = v2501;
    *(uint8_t*)0x7fff001ff14f = v2483;
    *(uint8_t*)0x7fff001ff14e = v2484;
    *(uint8_t*)0x7fff001ff14d = v2485;
    *(uint8_t*)0x7fff001ff14c = v2486;
    *(uint8_t*)0x7fff001ff14b = v2487;
    *(uint8_t*)0x7fff001ff14a = v2488;
    *(uint8_t*)0x7fff001ff149 = v2489;
    *(uint128_t*)0x7fff001ff148 = v7916;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t408;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v6792;
    *(uint8_t*)0x7fff001ff146 = v6793;
    *(uint8_t*)0x7fff001ff145 = v6794;
    *(uint8_t*)0x7fff001ff144 = v6795;
    *(uint8_t*)0x7fff001ff143 = v6796;
    *(uint8_t*)0x7fff001ff142 = v6797;
    *(uint8_t*)0x7fff001ff141 = v6798;
    *(uint8_t*)0x7fff001ff140 = v6799;
    *(uint8_t*)0x7fff001ff13f = v6722;
    *(uint8_t*)0x7fff001ff13e = v6723;
    *(uint8_t*)0x7fff001ff13d = v6724;
    *(uint8_t*)0x7fff001ff13c = v6725;
    *(uint8_t*)0x7fff001ff13b = v6726;
    *(uint8_t*)0x7fff001ff13a = v6727;
    *(uint8_t*)0x7fff001ff139 = v6728;
    *(uint128_t*)0x7fff001ff138 = v7947;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t409;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff137 = v2450;
    *(uint8_t*)0x7fff001ff136 = v2451;
    *(uint8_t*)0x7fff001ff135 = v2452;
    *(uint8_t*)0x7fff001ff134 = v2453;
    *(uint8_t*)0x7fff001ff133 = v2454;
    *(uint8_t*)0x7fff001ff132 = v2455;
    *(uint8_t*)0x7fff001ff131 = v2456;
    *(uint8_t*)0x7fff001ff130 = v2457;
    *(uint8_t*)0x7fff001ff12f = v2431;
    *(uint8_t*)0x7fff001ff12e = v2432;
    *(uint8_t*)0x7fff001ff12d = v2433;
    *(uint8_t*)0x7fff001ff12c = v2434;
    *(uint8_t*)0x7fff001ff12b = v2435;
    *(uint8_t*)0x7fff001ff12a = v2436;
    *(uint8_t*)0x7fff001ff129 = v2437;
    *(uint128_t*)0x7fff001ff128 = v7978;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x1;
    *(uint8_t*)0x7fff001ff10b = 0x40;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x3d;
    *(uint128_t*)0x7fff001ff108 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x7f;
    *(uint8_t*)0x7fff001ff0f4 = 0xff;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x1f;
    *(uint8_t*)0x7fff001ff0f1 = 0xf0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t410;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0d7 = v6655;
    *(uint8_t*)0x7fff001ff0d6 = v6656;
    *(uint8_t*)0x7fff001ff0d5 = v6657;
    *(uint8_t*)0x7fff001ff0d4 = v6658;
    *(uint8_t*)0x7fff001ff0d3 = v6659;
    *(uint8_t*)0x7fff001ff0d2 = v6660;
    *(uint8_t*)0x7fff001ff0d1 = v6661;
    *(uint8_t*)0x7fff001ff0cf = v2214;
    *(uint8_t*)0x7fff001ff0ce = v2215;
    *(uint8_t*)0x7fff001ff0cd = v2216;
    *(uint8_t*)0x7fff001ff0cc = v2217;
    *(uint8_t*)0x7fff001ff0cb = v2218;
    *(uint8_t*)0x7fff001ff0ca = v2219;
    *(uint8_t*)0x7fff001ff0c9 = v2220;
    *(uint128_t*)0x7fff001ff0c8 = v8159;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t411;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2184;
    *(uint8_t*)0x7fff001ff0a6 = v2185;
    *(uint8_t*)0x7fff001ff0a5 = v2186;
    *(uint8_t*)0x7fff001ff0a4 = v2187;
    *(uint8_t*)0x7fff001ff0a3 = v2188;
    *(uint8_t*)0x7fff001ff0a2 = v2189;
    *(uint8_t*)0x7fff001ff0a1 = v2190;
    *(uint8_t*)0x7fff001ff0a0 = v2191;
    *(uint8_t*)0x7fff001ff09f = v6622;
    *(uint8_t*)0x7fff001ff09e = v6623;
    *(uint8_t*)0x7fff001ff09d = v6624;
    *(uint8_t*)0x7fff001ff09c = v6625;
    *(uint8_t*)0x7fff001ff09b = v6626;
    *(uint8_t*)0x7fff001ff09a = v6627;
    *(uint8_t*)0x7fff001ff099 = v6628;
    *(uint128_t*)0x7fff001ff098 = v8250;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t412;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2143;
    *(uint8_t*)0x7fff001ff086 = v2144;
    *(uint8_t*)0x7fff001ff085 = v2145;
    *(uint8_t*)0x7fff001ff084 = v2146;
    *(uint8_t*)0x7fff001ff083 = v2147;
    *(uint8_t*)0x7fff001ff082 = v2148;
    *(uint8_t*)0x7fff001ff081 = v2149;
    *(uint8_t*)0x7fff001ff080 = v2150;
    *(uint8_t*)0x7fff001ff07f = v6518;
    *(uint8_t*)0x7fff001ff07e = v6519;
    *(uint8_t*)0x7fff001ff07d = v6520;
    *(uint8_t*)0x7fff001ff07c = v6521;
    *(uint8_t*)0x7fff001ff07b = v6522;
    *(uint8_t*)0x7fff001ff07a = v6523;
    *(uint8_t*)0x7fff001ff079 = v6524;
    *(uint128_t*)0x7fff001ff078 = v8311;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t413;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v6469;
    *(uint8_t*)0x7fff001ff056 = v6470;
    *(uint8_t*)0x7fff001ff055 = v6471;
    *(uint8_t*)0x7fff001ff054 = v6472;
    *(uint8_t*)0x7fff001ff053 = v6473;
    *(uint8_t*)0x7fff001ff052 = v6474;
    *(uint8_t*)0x7fff001ff051 = v6475;
    *(uint8_t*)0x7fff001ff04f = v6458;
    *(uint8_t*)0x7fff001ff04e = v6459;
    *(uint8_t*)0x7fff001ff04d = v6460;
    *(uint8_t*)0x7fff001ff04c = v6461;
    *(uint8_t*)0x7fff001ff04b = v6462;
    *(uint8_t*)0x7fff001ff04a = v6463;
    *(uint8_t*)0x7fff001ff049 = v6464;
    *(uint128_t*)0x7fff001ff048 = v8402;

    // 0x14143266c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff048 = v8457;

    // 0x14143267d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff1ef = 0x62;
    *(uint8_t*)0x7fff001ff1ee = 0xe7;
    *(uint8_t*)0x7fff001ff1ed = 0x88;
    *(uint8_t*)0x7fff001ff1ec = 0xa4;
    *(uint8_t*)0x7fff001ff1eb = 0x3c;
    *(uint8_t*)0x7fff001ff1ea = 0xa7;
    *(uint8_t*)0x7fff001ff1e9 = 0xe6;
    *(uint64_t*)0x7fff001ff1e8 = v8478;

    // 0x141deca0c: push rbp
    *(uint8_t*)0x7fff001ff037 = t414;
    *(uint8_t*)0x7fff001ff036 = t415;
    *(uint8_t*)0x7fff001ff035 = t416;
    *(uint8_t*)0x7fff001ff034 = t417;
    *(uint8_t*)0x7fff001ff033 = t418;
    *(uint8_t*)0x7fff001ff032 = t419;
    *(uint8_t*)0x7fff001ff031 = t420;
    *(uint64_t*)0x7fff001ff030 = v7613;

    // 0x141deca22: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8541;

    // 0x141decabc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141decad6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001ff010 = v8567;

    // 0x141decafc: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001ff018 = v8688;

    // 0x141decb0c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141decb19: mov dword ptr [rbp - 0x64], r11d
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint32_t*)0x7fff001fefcc = 0x1;

    // 0x141decb5a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141decb65: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8900;

    // 0x141decb82: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbe5ebe9dd330f544;

    // 0x141decb89: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint32_t*)0x7fff001ff024 = 0x0;

    // 0x141decb98: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfe1f1e25a543541e;

    // 0x141decb9e: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x141decbad: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfe1f1e25a543541d;

    // 0x141decbb6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8997;

    // 0x141decbe0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fefaf = 0xa4;
    *(uint8_t*)0x7fff001fefae = 0xa9;
    *(uint8_t*)0x7fff001fefad = 0x59;
    *(uint8_t*)0x7fff001fefac = 0x2b;
    *(uint8_t*)0x7fff001fefab = 0x94;
    *(uint8_t*)0x7fff001fefaa = 0xc3;
    *(uint8_t*)0x7fff001fefa9 = 0x6c;
    *(uint64_t*)0x7fff001fefa8 = v9059;

    // 0x141decbec: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v9072;

    // 0x141decc09: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x3d;
    *(uint64_t*)0x7fff001fefb0 = v9089;

    // 0x141decc14: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001feeef = t421;
    *(uint8_t*)0x7fff001feeee = t422;
    *(uint8_t*)0x7fff001feeed = t423;
    *(uint8_t*)0x7fff001feeec = t424;
    *(uint8_t*)0x7fff001feeeb = t425;
    *(uint8_t*)0x7fff001feeea = t426;
    *(uint8_t*)0x7fff001feee9 = t427;
    *(uint64_t*)0x7fff001feee8 = v9102;

    // 0x141decc22: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fefbf = t428;
    *(uint8_t*)0x7fff001fefbe = t429;
    *(uint8_t*)0x7fff001fefbd = t430;
    *(uint8_t*)0x7fff001fefbc = t431;
    *(uint8_t*)0x7fff001fefbb = t432;
    *(uint8_t*)0x7fff001fefba = t433;
    *(uint8_t*)0x7fff001fefb9 = t434;
    *(uint64_t*)0x7fff001fefb8 = v9115;

    // 0x141decc2d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v9128;

    // 0x141decc3b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v9141;

    // 0x141decc49: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feecf = t435;
    *(uint8_t*)0x7fff001feece = t436;
    *(uint8_t*)0x7fff001feecd = t437;
    *(uint8_t*)0x7fff001feecc = t438;
    *(uint8_t*)0x7fff001feecb = t439;
    *(uint8_t*)0x7fff001feeca = t440;
    *(uint8_t*)0x7fff001feec9 = t441;
    *(uint64_t*)0x7fff001feec8 = v9154;

    // 0x141decc57: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v9167;

    // 0x141decc74: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v9186;

    // 0x141decca2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fef2f = 0x16;
    *(uint8_t*)0x7fff001fef2e = 0xe1;
    *(uint8_t*)0x7fff001fef2d = 0x6b;
    *(uint8_t*)0x7fff001fef2c = 0x22;
    *(uint8_t*)0x7fff001fef2b = 0xcd;
    *(uint8_t*)0x7fff001fef2a = 0xfd;
    *(uint8_t*)0x7fff001fef29 = 0x3b;
    *(uint64_t*)0x7fff001fef28 = v9220;

    // 0x141deccac: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fef27 = t442;
    *(uint8_t*)0x7fff001fef26 = t443;
    *(uint8_t*)0x7fff001fef25 = t444;
    *(uint8_t*)0x7fff001fef24 = t445;
    *(uint8_t*)0x7fff001fef23 = t446;
    *(uint8_t*)0x7fff001fef22 = t447;
    *(uint8_t*)0x7fff001fef21 = t448;
    *(uint64_t*)0x7fff001fef20 = v9239;

    // 0x141decccc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9292;

    // 0x141decd00: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fefd8 = v9334;

    // 0x141decd11: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fef57 = 0x77;
    *(uint8_t*)0x7fff001fef56 = 0xd1;
    *(uint8_t*)0x7fff001fef55 = 0x6a;
    *(uint8_t*)0x7fff001fef54 = 0xb0;
    *(uint8_t*)0x7fff001fef53 = 0xa0;
    *(uint8_t*)0x7fff001fef52 = 0x97;
    *(uint8_t*)0x7fff001fef51 = 0xc4;
    *(uint64_t*)0x7fff001fef50 = v9357;

    // 0x141decd25: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fefd0 = v9377;

    // 0x141decd2c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fef4f = t449;
    *(uint8_t*)0x7fff001fef4e = t450;
    *(uint8_t*)0x7fff001fef4d = t451;
    *(uint8_t*)0x7fff001fef4c = t452;
    *(uint8_t*)0x7fff001fef4b = t453;
    *(uint8_t*)0x7fff001fef4a = t454;
    *(uint8_t*)0x7fff001fef49 = t455;
    *(uint64_t*)0x7fff001fef48 = v9396;

    // 0x141decd36: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fef47 = 0xf9;
    *(uint8_t*)0x7fff001fef46 = 0x21;
    *(uint8_t*)0x7fff001fef45 = 0x73;
    *(uint8_t*)0x7fff001fef44 = 0x9d;
    *(uint8_t*)0x7fff001fef43 = 0x4e;
    *(uint8_t*)0x7fff001fef42 = 0x2;
    *(uint8_t*)0x7fff001fef41 = 0xcc;
    *(uint64_t*)0x7fff001fef40 = v9316;

    // 0x141decd70: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fef1f = 0xf8;
    *(uint8_t*)0x7fff001fef1e = 0xe1;
    *(uint8_t*)0x7fff001fef1d = 0x8b;
    *(uint8_t*)0x7fff001fef1c = 0x5b;
    *(uint8_t*)0x7fff001fef1b = 0x51;
    *(uint8_t*)0x7fff001fef1a = 0xfd;
    *(uint8_t*)0x7fff001fef19 = 0x74;
    *(uint64_t*)0x7fff001fef18 = v9481;

    // 0x141decd81: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fef17 = 0xff;
    *(uint8_t*)0x7fff001fef16 = 0xff;
    *(uint8_t*)0x7fff001fef15 = 0xff;
    *(uint8_t*)0x7fff001fef14 = 0xff;
    *(uint8_t*)0x7fff001fef13 = 0xff;
    *(uint8_t*)0x7fff001fef12 = 0xff;
    *(uint8_t*)0x7fff001fef11 = 0xff;
    *(uint64_t*)0x7fff001fef10 = v9502;

    // 0x141decdf2: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001ff008 = v8915;

    // 0x141decdff: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x7f;
    *(uint8_t*)0x7fff001fef5c = 0xff;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x1f;
    *(uint8_t*)0x7fff001fef59 = 0xf0;
    *(uint64_t*)0x7fff001fef58 = v9087;

    // 0x141dece10: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff007 = 0x3e;
    *(uint8_t*)0x7fff001ff006 = 0xbd;
    *(uint8_t*)0x7fff001ff005 = 0x68;
    *(uint8_t*)0x7fff001ff004 = 0x66;
    *(uint64_t*)0x7fff001ff000 = v9698;

    // 0x141dece48: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001feff0 = v9784;

    // 0x141dece6d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001feff8 = v9824;

    // 0x141decfa9: cmp r11, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x141decfb4: and ecx, edi
    *(bytes<0>*)<sym> = t457;

    // 0x141decfb6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t458;
    *(uint8_t*)0x7fff001fef3e = t459;
    *(uint8_t*)0x7fff001fef3d = t460;
    *(uint8_t*)0x7fff001fef3c = t461;
    *(uint8_t*)0x7fff001fef3b = t462;
    *(uint8_t*)0x7fff001fef3a = t463;
    *(uint8_t*)0x7fff001fef39 = t464;
    *(uint64_t*)0x7fff001fef38 = v10210;

    // 0x141decfcd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x23dc49d51757a516;

    // 0x141decfd0: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fefe7 = 0x62;
    *(uint8_t*)0x7fff001fefe6 = 0xe7;
    *(uint8_t*)0x7fff001fefe5 = 0x88;
    *(uint8_t*)0x7fff001fefe4 = 0xa4;
    *(uint8_t*)0x7fff001fefe3 = 0x3c;
    *(uint8_t*)0x7fff001fefe2 = 0xa7;
    *(uint8_t*)0x7fff001fefe1 = 0xe6;
    *(uint64_t*)0x7fff001fefe0 = v9812;

    // 0x141ded088: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fef77 = t465;
    *(uint8_t*)0x7fff001fef76 = t466;
    *(uint8_t*)0x7fff001fef75 = t467;
    *(uint8_t*)0x7fff001fef74 = t468;
    *(uint8_t*)0x7fff001fef73 = t469;
    *(uint8_t*)0x7fff001fef72 = t470;
    *(uint8_t*)0x7fff001fef71 = t471;
    *(uint64_t*)0x7fff001fef70 = v9085;

    // 0x141ded0ca: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10541;

    // 0x141ded0ed: and ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x141ded0f2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fefef = t473;
    *(uint8_t*)0x7fff001fefee = t474;
    *(uint8_t*)0x7fff001fefed = t475;
    *(uint8_t*)0x7fff001fefec = t476;
    *(uint8_t*)0x7fff001fefeb = t477;
    *(uint8_t*)0x7fff001fefea = t478;
    *(uint8_t*)0x7fff001fefe9 = t479;
    *(uint64_t*)0x7fff001fefe8 = v10580;

    // 0x141ded1a8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fef7f = 0x7d;
    *(uint8_t*)0x7fff001fef7e = 0x31;
    *(uint8_t*)0x7fff001fef7d = 0x6b;
    *(uint8_t*)0x7fff001fef7c = 0xf2;
    *(uint8_t*)0x7fff001fef7b = 0xe3;
    *(uint8_t*)0x7fff001fef7a = 0x94;
    *(uint8_t*)0x7fff001fef79 = 0x2e;
    *(uint64_t*)0x7fff001fef78 = v10801;

    // 0x141ded1b3: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001ff02d = 0x1;

    // 0x141ded1f2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x34a02e20bf5c9ba4;

    // 0x141ded1f8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10900;

    // 0x141ded203: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001ff02c = 0x1;

    // 0x141ded236: mov eax, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x141ded249: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fef97 = 0xb2;
    *(uint8_t*)0x7fff001fef96 = 0xe5;
    *(uint8_t*)0x7fff001fef95 = 0xeb;
    *(uint8_t*)0x7fff001fef94 = 0x8e;
    *(uint8_t*)0x7fff001fef93 = 0xb3;
    *(uint8_t*)0x7fff001fef92 = 0x57;
    *(uint8_t*)0x7fff001fef91 = 0xd0;
    *(uint64_t*)0x7fff001fef90 = v10989;

    // 0x141ded254: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001ff02e = 0x1;

    // 0x141ded277: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v8539;

    // 0x141ded293: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fef6f = 0x47;
    *(uint8_t*)0x7fff001fef6e = 0x98;
    *(uint8_t*)0x7fff001fef6d = 0xbe;
    *(uint8_t*)0x7fff001fef6c = 0x4f;
    *(uint8_t*)0x7fff001fef6b = 0x2a;
    *(uint8_t*)0x7fff001fef6a = 0x99;
    *(uint8_t*)0x7fff001fef69 = 0xcc;
    *(uint64_t*)0x7fff001fef68 = v11083;

    // 0x141ded2a7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v11112;

    // 0x141ded2c5: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fefa7 = t481;
    *(uint8_t*)0x7fff001fefa6 = t482;
    *(uint8_t*)0x7fff001fefa5 = t483;
    *(uint8_t*)0x7fff001fefa4 = t484;
    *(uint8_t*)0x7fff001fefa3 = t485;
    *(uint8_t*)0x7fff001fefa2 = t486;
    *(uint8_t*)0x7fff001fefa1 = t487;
    *(uint64_t*)0x7fff001fefa0 = v11013;

    // 0x141ded33e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v11291;

    // 0x141ded36a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v11346;

    // 0x141ded37f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x226bdc52d52fa0a6;

    // 0x141ded386: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001ff02f = 0x0;

    // 0x141ded3c5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4534ad77627883fc;

    // 0x141ded3cc: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v11461;

    // 0x141ded406: movdqu xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001feeaf = 0xff;
    *(uint8_t*)0x7fff001feeae = 0xff;
    *(uint8_t*)0x7fff001feead = 0xff;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0xff;
    *(uint8_t*)0x7fff001feeaa = 0xff;
    *(uint8_t*)0x7fff001feea9 = 0xff;
    *(uint128_t*)0x7fff001feea0 = 0xfffffffffffffffff8e18b5b51fd746c;

    // 0x141ded42c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x773598d4dccf20e8;

    // 0x141ded433: mov dword ptr [rbp - 0x30], r14d
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint32_t*)0x7fff001ff000 = 0x0;

    // 0x141ded46b: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001feea7 = 0xf8;
    *(uint8_t*)0x7fff001feea6 = 0xea;
    *(uint8_t*)0x7fff001feea5 = 0x73;
    *(uint8_t*)0x7fff001feea4 = 0x9c;
    *(uint8_t*)0x7fff001feea3 = 0xe;
    *(uint8_t*)0x7fff001feea2 = 0x19;
    *(uint8_t*)0x7fff001feea1 = 0xc5;
    *(uint64_t*)0x7fff001feea0 = v11639;

    // 0x141ded4bd: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v11742;

    // 0x141ded4c4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001feff7 = t488;
    *(uint8_t*)0x7fff001feff6 = t489;
    *(uint8_t*)0x7fff001feff5 = t490;
    *(uint8_t*)0x7fff001feff4 = t491;
    *(uint8_t*)0x7fff001feff3 = t492;
    *(uint8_t*)0x7fff001feff2 = t493;
    *(uint8_t*)0x7fff001feff1 = t494;
    *(uint64_t*)0x7fff001feff0 = v11766;

    // 0x141ded504: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff04f = t488;
    *(uint8_t*)0x7fff001ff04e = t489;
    *(uint8_t*)0x7fff001ff04d = t490;
    *(uint8_t*)0x7fff001ff04c = t491;
    *(uint8_t*)0x7fff001ff04b = t492;
    *(uint8_t*)0x7fff001ff04a = t493;
    *(uint8_t*)0x7fff001ff049 = t494;
    *(uint64_t*)0x7fff001ff048 = v11766;

    // 0x141ded527: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001ff057 = t495;
    *(uint8_t*)0x7fff001ff056 = t496;
    *(uint8_t*)0x7fff001ff055 = t497;
    *(uint8_t*)0x7fff001ff054 = t498;
    *(uint8_t*)0x7fff001ff053 = t499;
    *(uint8_t*)0x7fff001ff052 = t500;
    *(uint8_t*)0x7fff001ff051 = t501;
    *(uint64_t*)0x7fff001ff050 = v11873;

    // 0x141ded544: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v11908;

    // 0x141ded55b: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001ff09f = t502;
    *(uint8_t*)0x7fff001ff09e = t503;
    *(uint8_t*)0x7fff001ff09d = t504;
    *(uint8_t*)0x7fff001ff09c = t505;
    *(uint8_t*)0x7fff001ff09b = t506;
    *(uint8_t*)0x7fff001ff09a = t507;
    *(uint8_t*)0x7fff001ff099 = t508;
    *(uint64_t*)0x7fff001ff098 = v11933;

    // 0x141ded58f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12003;

    // 0x141ded593: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001ff0d7 = t509;
    *(uint8_t*)0x7fff001ff0d6 = t510;
    *(uint8_t*)0x7fff001ff0d5 = t511;
    *(uint8_t*)0x7fff001ff0d4 = t512;
    *(uint8_t*)0x7fff001ff0d3 = t513;
    *(uint8_t*)0x7fff001ff0d2 = t514;
    *(uint8_t*)0x7fff001ff0d1 = t515;
    *(uint64_t*)0x7fff001ff0d0 = v11984;

    // 0x141ded5d2: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v12096;

    // 0x141ded5e5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v12117;

    // 0x141ded631: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fefd7 = t523;
    *(uint8_t*)0x7fff001fefd6 = t524;
    *(uint8_t*)0x7fff001fefd5 = t525;
    *(uint8_t*)0x7fff001fefd4 = t526;
    *(uint8_t*)0x7fff001fefd3 = t527;
    *(uint8_t*)0x7fff001fefd2 = t528;
    *(uint8_t*)0x7fff001fefd1 = t529;
    *(uint64_t*)0x7fff001fefd0 = v12230;

    // 0x141ded6d8: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001ff14f = t530;
    *(uint8_t*)0x7fff001ff14e = t531;
    *(uint8_t*)0x7fff001ff14d = t532;
    *(uint8_t*)0x7fff001ff14c = t533;
    *(uint8_t*)0x7fff001ff14b = t534;
    *(uint8_t*)0x7fff001ff14a = t535;
    *(uint8_t*)0x7fff001ff149 = t536;
    *(uint64_t*)0x7fff001ff148 = v12208;

    // 0x141ded722: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001ff1a7 = t537;
    *(uint8_t*)0x7fff001ff1a6 = t538;
    *(uint8_t*)0x7fff001ff1a5 = t539;
    *(uint8_t*)0x7fff001ff1a4 = t540;
    *(uint8_t*)0x7fff001ff1a3 = t541;
    *(uint8_t*)0x7fff001ff1a2 = t542;
    *(uint8_t*)0x7fff001ff1a1 = t543;
    *(uint64_t*)0x7fff001ff1a0 = v12543;

    // 0x141ded72a: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v12535;

    // 0x141ded732: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint64_t*)0x7fff001ff1a8 = v12527;

    // 0x141ded789: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff1bf = t544;
    *(uint8_t*)0x7fff001ff1be = t545;
    *(uint8_t*)0x7fff001ff1bd = t546;
    *(uint8_t*)0x7fff001ff1bc = t547;
    *(uint8_t*)0x7fff001ff1bb = t548;
    *(uint8_t*)0x7fff001ff1ba = t549;
    *(uint8_t*)0x7fff001ff1b9 = t550;
    *(uint64_t*)0x7fff001ff1b8 = v12663;

    // 0x141ded7f4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff1e7 = 0x2b;
    *(uint8_t*)0x7fff001ff1e6 = 0x69;
    *(uint8_t*)0x7fff001ff1e5 = 0x3d;
    *(uint8_t*)0x7fff001ff1e4 = 0xc3;
    *(uint8_t*)0x7fff001ff1e3 = 0xbd;
    *(uint8_t*)0x7fff001ff1e2 = 0x7b;
    *(uint8_t*)0x7fff001ff1e1 = 0xd5;
    *(uint64_t*)0x7fff001ff1e0 = v12772;

    // 0x1404377dd: call 0x14038d18e
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x1;
    *(uint8_t*)0x7fff001ff043 = 0x40;
    *(uint8_t*)0x7fff001ff042 = 0x43;
    *(uint8_t*)0x7fff001ff041 = 0x77;
    *(uint64_t*)0x7fff001ff040 = 0x1404377e2;
```
