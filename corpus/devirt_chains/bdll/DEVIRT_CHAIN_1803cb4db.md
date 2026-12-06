# Devirtualized pseudocode — chain bdll_1803cb4db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cb4db` |
| seed | `0x3d6f26a1c1a4415f` |
| insns_emulated | `4000` |
| expected_insns | `2383` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dce9c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2232 |
| raw mem_writes | 5125 |
| stmts after lifting | 4427 |
| constant-only writes before fold | 2876 |
| constant-only writes after fold  | 2876 |
| byte-stores coalesced | 307 |
| stmts killed by DCE | 2117 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dce9e
```

## CSE common sub-expressions

```
    t1 = (v3889 + v3773)
    t2 = (v3896 - v3880)
    t3 = (v3912 + v3904)
    t4 = (v4604 - v4392)
    t5 = (v4606 + v4595)
    t6 = (v4636 + v4628)
    t7 = zext<?>(v4657)
    t8 = zext<?>(v4666)
    t9 = (v4821 + v4602)
   t10 = (v4828 - v4812)
   t11 = (v4844 + v4836)
   t12 = (v5296 + v3773)
   t13 = (v5472 - v5464)
   t14 = (v5435 + v5474)
   t15 = (v5474 + v4569)
   t16 = (v7653 + v3773)
   t17 = (v7677 - v7660)
   t18 = (v7679 + v7687)
   t19 = (v7737 - v7660)
   t20 = (v7739 - v7733)
   t21 = (v7747 + v7687)
   t22 = (v7689 - v7733)
   t23 = (v7733 + v7660)
   t24 = (v7808 + v7800)
   t25 = (v7841 - v7839)
   t26 = (v7855 * v7839)
   t27 = -(v7839)
   t28 = (v7903 + v7893)
   t29 = concat(extract<63:8>(v7831), 0x1)
   t30 = -(v9288)
   t31 = (v9300 + v9288)
   t32 = (v10586 - v10561)
   t33 = (v10574 + v10588)
   t34 = (v10610 - v10604)
   t35 = (v10604 + v10561)
   t36 = (v10728 - v10730)
   t37 = (v10720 + v10732)
   t38 = (v10774 + v10748)
   t39 = (v10767 - v10776)
   t40 = (v10794 + v10786)
   t41 = (v10855 - v10784)
   t42 = (v10863 - v10819)
   t43 = (v10879 + v10871)
   t44 = (v10784 + v10730)
   t45 = (v10889 + v10819)
   t46 = zext<?>(v10991)
   t47 = zext<?>(v10994)
   t48 = zext<?>(v11002)
   t49 = zext<?>(v11005)
   t50 = (v11013 >> 0x1b)
   t51 = zext<?>(v11022)
   t52 = zext<?>(v11025)
   t53 = zext<?>(v11041)
   t54 = zext<?>(v11050)
   t55 = (v11042 << 0x1b)
   t56 = (v11006 | v11058)
   t57 = (v11083 >> 0x36)
   t58 = concat(extract<63:16>(v11085), (extract<15:0>(v11085) + zext<?>(v11094)))
   t59 = (v11108 & v11065)
   t60 = zext<?>(v11118)
   t61 = (v11119 << 0x36)
   t62 = (v11110 | v11121)
   t63 = (v11146 - v10930)
   t64 = (v10584 - zext<?>(v11150))
   t65 = (v11148 - v10965)
   t66 = (v11167 - (v10961 + zext<?>(v11188)))
   t67 = (v11202 + zext<?>(v11212))
   t68 = zext<?>(v13110)
   t69 = zext<?>(v13113)
   t70 = zext<?>(v13116)
   t71 = (v13510 - v13512)
   t72 = (v13668 - v13660)
   t73 = (v13678 + v13670)
   t74 = (v13737 - v13733)
   t75 = (v13793 & 0xffffffffffff0000)
   t76 = (v13802 | v13795)
   t77 = (v13791 - v13804)
   t78 = (v13876 + v13804)
   t79 = (v13906 - v13908)
   t80 = (v14069 - v14032)
   t81 = (v14079 - (v14026 + zext<?>(v14073)))
   t82 = (v14089 + zext<?>(v14110))
   t83 = -(v14093)
   t84 = -((v14089 + zext<?>(v14251)))
   t85 = (v14116 + zext<?>(v14296))
   t86 = -(zext<?>(v14438))
   t87 = (v14444 - zext<?>(v14454))
   t88 = (v14468 + zext<?>(v14478))
   t89 = -(v14472)
   t90 = -((v14468 + zext<?>(v14525)))
   t91 = (v14484 + zext<?>(v14549))
   t92 = zext<?>(v14905)
   t93 = zext<?>(v14916)
   t94 = (v15023 * v15021)
   t95 = (v15029 >> 0x20)
   t96 = (v15038 >> 0x3c)
   t97 = (v15031 >> (zext<64>(extract<7:0>(v15040)) & 0x3f))
   t98 = (v15047 ^ v15025)
   t99 = (v15054 * v15021)
  t100 = (v15061 ^ v15019)
  t101 = (v15072 * v15065)
  t102 = -(v15074)
  t103 = (v15090 * v15065)
  t104 = -(v15092)
  t105 = (v15108 * v15065)
  t106 = -(v15110)
  t107 = (v15126 * v15065)
  t108 = -(v15128)
  t109 = (v15144 * v15065)
  t110 = (v15150 ^ v15019)
  t111 = (v15152 ^ v15146)
  t112 = (v15166 * v15065)
  t113 = (v15172 - v15168)
  t114 = extract<63:56>(v2059)
  t115 = extract<55:48>(v2059)
  t116 = extract<47:40>(v2059)
  t117 = extract<39:32>(v2059)
  t118 = extract<31:24>(v2059)
  t119 = extract<23:16>(v2059)
  t120 = extract<15:8>(v2059)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2049)
  t143 = extract<55:48>(v2049)
  t144 = extract<47:40>(v2049)
  t145 = extract<39:32>(v2049)
  t146 = extract<31:24>(v2049)
  t147 = extract<23:16>(v2049)
  t148 = extract<15:8>(v2049)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2051)
  t164 = extract<55:48>(v2051)
  t165 = extract<47:40>(v2051)
  t166 = extract<39:32>(v2051)
  t167 = extract<31:24>(v2051)
  t168 = extract<23:16>(v2051)
  t169 = extract<15:8>(v2051)
  t170 = extract<63:56>(v2247)
  t171 = extract<55:48>(v2247)
  t172 = extract<47:40>(v2247)
  t173 = extract<39:32>(v2247)
  t174 = extract<31:24>(v2247)
  t175 = extract<23:16>(v2247)
  t176 = extract<15:8>(v2247)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v3708)
  t199 = extract<55:48>(v3708)
  t200 = extract<47:40>(v3708)
  t201 = extract<39:32>(v3708)
  t202 = extract<31:24>(v3708)
  t203 = extract<23:16>(v3708)
  t204 = extract<15:8>(v3708)
  t205 = extract<63:56>(v3734)
  t206 = extract<55:48>(v3734)
  t207 = extract<47:40>(v3734)
  t208 = extract<39:32>(v3734)
  t209 = extract<31:24>(v3734)
  t210 = extract<23:16>(v3734)
  t211 = extract<15:8>(v3734)
  t212 = extract<63:56>(v3747)
  t213 = extract<55:48>(v3747)
  t214 = extract<47:40>(v3747)
  t215 = extract<39:32>(v3747)
  t216 = extract<31:24>(v3747)
  t217 = extract<23:16>(v3747)
  t218 = extract<15:8>(v3747)
  t219 = extract<63:56>(v3760)
  t220 = extract<55:48>(v3760)
  t221 = extract<47:40>(v3760)
  t222 = extract<39:32>(v3760)
  t223 = extract<31:24>(v3760)
  t224 = extract<23:16>(v3760)
  t225 = extract<15:8>(v3760)
  t226 = extract<63:56>(v3773)
  t227 = extract<55:48>(v3773)
  t228 = extract<47:40>(v3773)
  t229 = extract<39:32>(v3773)
  t230 = extract<31:24>(v3773)
  t231 = extract<23:16>(v3773)
  t232 = extract<15:8>(v3773)
  t233 = extract<63:56>(v3786)
  t234 = extract<55:48>(v3786)
  t235 = extract<47:40>(v3786)
  t236 = extract<39:32>(v3786)
  t237 = extract<31:24>(v3786)
  t238 = extract<23:16>(v3786)
  t239 = extract<15:8>(v3786)
  t240 = (extract<31:0>(v4655) - 0x2391b575)
  t241 = (v4657 + 0xe5881527)
  t242 = extract<15:8>(v5285)
  t243 = extract<7:0>(v5285)
  t244 = extract<15:0>(v5285)
  t245 = extract<63:56>(v7831)
  t246 = extract<55:48>(v7831)
  t247 = extract<47:40>(v7831)
  t248 = extract<39:32>(v7831)
  t249 = extract<31:24>(v7831)
  t250 = extract<23:16>(v7831)
  t251 = extract<15:8>(v7831)
  t252 = extract<63:56>(v7943)
  t253 = extract<55:48>(v7943)
  t254 = extract<47:40>(v7943)
  t255 = extract<39:32>(v7943)
  t256 = extract<31:24>(v7943)
  t257 = extract<23:16>(v7943)
  t258 = extract<15:8>(v7943)
  t259 = extract<63:56>(v8668)
  t260 = extract<55:48>(v8668)
  t261 = extract<47:40>(v8668)
  t262 = extract<39:32>(v8668)
  t263 = extract<31:24>(v8668)
  t264 = extract<23:16>(v8668)
  t265 = extract<15:8>(v8668)
  t266 = extract<63:56>(v9304)
  t267 = extract<55:48>(v9304)
  t268 = extract<47:40>(v9304)
  t269 = extract<39:32>(v9304)
  t270 = extract<31:24>(v9304)
  t271 = extract<23:16>(v9304)
  t272 = extract<15:8>(v9304)
  t273 = extract<63:56>(v10628)
  t274 = extract<55:48>(v10628)
  t275 = extract<47:40>(v10628)
  t276 = extract<39:32>(v10628)
  t277 = extract<31:24>(v10628)
  t278 = extract<23:16>(v10628)
  t279 = extract<15:8>(v10628)
  t280 = extract<63:56>(v10804)
  t281 = extract<55:48>(v10804)
  t282 = extract<47:40>(v10804)
  t283 = extract<39:32>(v10804)
  t284 = extract<31:24>(v10804)
  t285 = extract<23:16>(v10804)
  t286 = extract<15:8>(v10804)
  t287 = extract<63:56>(v10909)
  t288 = extract<55:48>(v10909)
  t289 = extract<47:40>(v10909)
  t290 = extract<39:32>(v10909)
  t291 = extract<31:24>(v10909)
  t292 = extract<23:16>(v10909)
  t293 = extract<15:8>(v10909)
  t294 = extract<31:0>(v10584)
  t295 = (v10991 & 0x7ffffff)
  t296 = extract<31:0>((0x10 + v10584))
  t297 = (v11002 & 0x7ffffff)
  t298 = extract<31:0>(v11015)
  t299 = (v11022 & 0x7ffffff)
  t300 = (v11005 - v10994)
  t301 = (extract<31:0>(v11015) + zext<?>(v11035))
  t302 = (0x7ffffff & v11041)
  t303 = extract<63:56>(v10584)
  t304 = extract<55:48>(v10584)
  t305 = extract<47:40>(v10584)
  t306 = extract<39:32>(v10584)
  t307 = extract<31:24>(v10584)
  t308 = extract<23:16>(v10584)
  t309 = extract<15:8>(v10584)
  t310 = (v11050 - v11025)
  t311 = (extract<15:0>(v11085) + zext<?>(v11094))
  t312 = zext<?>(v11117)
  t313 = extract<63:56>(v11128)
  t314 = extract<55:48>(v11128)
  t315 = extract<47:40>(v11128)
  t316 = extract<39:32>(v11128)
  t317 = extract<31:24>(v11128)
  t318 = extract<23:16>(v11128)
  t319 = extract<15:8>(v11128)
  t320 = extract<63:56>(v11148)
  t321 = extract<55:48>(v11148)
  t322 = extract<47:40>(v11148)
  t323 = extract<39:32>(v11148)
  t324 = extract<31:24>(v11148)
  t325 = extract<23:16>(v11148)
  t326 = extract<15:8>(v11148)
  t327 = extract<63:56>(v11167)
  t328 = extract<55:48>(v11167)
  t329 = extract<47:40>(v11167)
  t330 = extract<39:32>(v11167)
  t331 = extract<31:24>(v11167)
  t332 = extract<23:16>(v11167)
  t333 = extract<15:8>(v11167)
  t334 = extract<63:56>(v11210)
  t335 = extract<55:48>(v11210)
  t336 = extract<47:40>(v11210)
  t337 = extract<39:32>(v11210)
  t338 = extract<31:24>(v11210)
  t339 = extract<23:16>(v11210)
  t340 = extract<15:8>(v11210)
  t341 = extract<63:56>(v11229)
  t342 = extract<55:48>(v11229)
  t343 = extract<47:40>(v11229)
  t344 = extract<39:32>(v11229)
  t345 = extract<31:24>(v11229)
  t346 = extract<23:16>(v11229)
  t347 = extract<15:8>(v11229)
  t348 = extract<63:56>(v11261)
  t349 = extract<55:48>(v11261)
  t350 = extract<47:40>(v11261)
  t351 = extract<39:32>(v11261)
  t352 = extract<31:24>(v11261)
  t353 = extract<23:16>(v11261)
  t354 = extract<15:8>(v11261)
  t355 = extract<63:56>(v11274)
  t356 = extract<55:48>(v11274)
  t357 = extract<47:40>(v11274)
  t358 = extract<39:32>(v11274)
  t359 = extract<31:24>(v11274)
  t360 = extract<23:16>(v11274)
  t361 = extract<15:8>(v11274)
  t362 = extract<63:56>(v11287)
  t363 = extract<55:48>(v11287)
  t364 = extract<47:40>(v11287)
  t365 = extract<39:32>(v11287)
  t366 = extract<31:24>(v11287)
  t367 = extract<23:16>(v11287)
  t368 = extract<15:8>(v11287)
  t369 = extract<63:56>(v11300)
  t370 = extract<55:48>(v11300)
  t371 = extract<47:40>(v11300)
  t372 = extract<39:32>(v11300)
  t373 = extract<31:24>(v11300)
  t374 = extract<23:16>(v11300)
  t375 = extract<15:8>(v11300)
  t376 = extract<63:56>(v11367)
  t377 = extract<55:48>(v11367)
  t378 = extract<47:40>(v11367)
  t379 = extract<39:32>(v11367)
  t380 = extract<31:24>(v11367)
  t381 = extract<23:16>(v11367)
  t382 = extract<15:8>(v11367)
  t383 = concat(0x0, v11229)
  t384 = concat(0x0, v11210)
  t385 = concat(v11229, v11210)
  t386 = extract<7:0>(v11229)
  t387 = extract<63:56>(v13584)
  t388 = extract<55:48>(v13584)
  t389 = extract<47:40>(v13584)
  t390 = extract<39:32>(v13584)
  t391 = extract<31:24>(v13584)
  t392 = extract<23:16>(v13584)
  t393 = extract<15:8>(v13584)
  t394 = extract<63:56>(v13880)
  t395 = extract<55:48>(v13880)
  t396 = extract<47:40>(v13880)
  t397 = extract<39:32>(v13880)
  t398 = extract<31:24>(v13880)
  t399 = extract<23:16>(v13880)
  t400 = extract<15:8>(v13880)
  t401 = extract<63:56>(v14093)
  t402 = extract<55:48>(v14093)
  t403 = extract<47:40>(v14093)
  t404 = extract<39:32>(v14093)
  t405 = extract<31:24>(v14093)
  t406 = extract<23:16>(v14093)
  t407 = extract<15:8>(v14093)
  t408 = extract<63:56>(v14236)
  t409 = extract<55:48>(v14236)
  t410 = extract<47:40>(v14236)
  t411 = extract<39:32>(v14236)
  t412 = extract<31:24>(v14236)
  t413 = extract<23:16>(v14236)
  t414 = extract<15:8>(v14236)
  t415 = extract<63:56>(v13936)
  t416 = extract<55:48>(v13936)
  t417 = extract<47:40>(v13936)
  t418 = extract<39:32>(v13936)
  t419 = extract<31:24>(v13936)
  t420 = extract<23:16>(v13936)
  t421 = extract<15:8>(v13936)
  t422 = extract<63:56>(v14302)
  t423 = extract<55:48>(v14302)
  t424 = extract<47:40>(v14302)
  t425 = extract<39:32>(v14302)
  t426 = extract<31:24>(v14302)
  t427 = extract<23:16>(v14302)
  t428 = extract<15:8>(v14302)
  t429 = extract<63:56>(v14294)
  t430 = extract<55:48>(v14294)
  t431 = extract<47:40>(v14294)
  t432 = extract<39:32>(v14294)
  t433 = extract<31:24>(v14294)
  t434 = extract<23:16>(v14294)
  t435 = extract<15:8>(v14294)
  t436 = extract<63:56>(v14555)
  t437 = extract<55:48>(v14555)
  t438 = extract<47:40>(v14555)
  t439 = extract<39:32>(v14555)
  t440 = extract<31:24>(v14555)
  t441 = extract<23:16>(v14555)
  t442 = extract<15:8>(v14555)
  t443 = extract<63:56>(v14547)
  t444 = extract<55:48>(v14547)
  t445 = extract<47:40>(v14547)
  t446 = extract<39:32>(v14547)
  t447 = extract<31:24>(v14547)
  t448 = extract<23:16>(v14547)
  t449 = extract<15:8>(v14547)
  t450 = concat(v14311, v14312, v14313, v14314, v14315, v14316, v14317, v14318, v14493, v14494, v14495, v14496, v14497, v14498, v14499, v14500)
  t451 = concat(v14577, v14578, v14579, v14580, v14581, v14582, v14583, v14584, v14588, v14589, v14590, v14591, v14592, v14593, v14594, v14595)
  t452 = extract<63:56>(v14879)
  t453 = extract<55:48>(v14879)
  t454 = extract<47:40>(v14879)
  t455 = extract<39:32>(v14879)
  t456 = extract<31:24>(v14879)
  t457 = extract<23:16>(v14879)
  t458 = extract<15:8>(v14879)
  t459 = extract<63:56>(v14883)
  t460 = extract<55:48>(v14883)
  t461 = extract<47:40>(v14883)
  t462 = extract<39:32>(v14883)
  t463 = extract<31:24>(v14883)
  t464 = extract<23:16>(v14883)
  t465 = extract<15:8>(v14883)
  t466 = extract<63:56>(v14899)
  t467 = extract<55:48>(v14899)
  t468 = extract<47:40>(v14899)
  t469 = extract<39:32>(v14899)
  t470 = extract<31:24>(v14899)
  t471 = extract<23:16>(v14899)
  t472 = extract<15:8>(v14899)
  t473 = extract<63:56>(v14857)
  t474 = extract<55:48>(v14857)
  t475 = extract<47:40>(v14857)
  t476 = extract<39:32>(v14857)
  t477 = extract<31:24>(v14857)
  t478 = extract<23:16>(v14857)
  t479 = extract<15:8>(v14857)
  t480 = extract<63:56>(v14891)
  t481 = extract<55:48>(v14891)
  t482 = extract<47:40>(v14891)
  t483 = extract<39:32>(v14891)
  t484 = extract<31:24>(v14891)
  t485 = extract<23:16>(v14891)
  t486 = extract<15:8>(v14891)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a9167: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d8a1ed: mov rbp, rsp
    rbp = v2770;

    // 0x180d8a1f7: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180d8a1ff: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180d8a20e: sub r14, r11
    r14 = v2796;

    // 0x180d8a23c: mov rsi, rax
    rsi = v2850;

    // 0x180d8a280: mov rax, r11
    rax = v2792;

    // 0x180d8a297: mov r8, rdx
    r8 = v2972;

    // 0x180d8a29e: or r10, r8
    r10 = v2928;

    // 0x180d8a2a1: mov rax, r11
    rax = v2792;

    // 0x180d8a2d0: or r10, r8
    r10 = v3050;

    // 0x180d8a2dd: mov r15, r11
    r15 = v2792;

    // 0x180d8a2e0: xor r15, r8
    r15 = v3064;

    // 0x180d8a2e7: mov rdx, r15
    rdx = v3075;

    // 0x180d8a2f6: mov rbx, r15
    rbx = v3075;

    // 0x180d8a317: mov r13, r11
    r13 = v2792;

    // 0x180d8a31a: xor r13, r12
    r13 = v3141;

    // 0x180d8a321: mov rdx, r13
    rdx = v3152;

    // 0x180d8a328: mov r15, r13
    r15 = v3152;

    // 0x180d8a332: shr r15, cl
    r15 = v3169;

    // 0x180d8a34d: mov r12, r11
    r12 = v2792;

    // 0x180d8a350: xor r12, r8
    r12 = v3207;

    // 0x180d8a357: mov rdx, r12
    rdx = v3218;

    // 0x180d8a35e: mov r13, r12
    r13 = v3218;

    // 0x180d8a397: mov r15, r10
    r15 = v3057;

    // 0x180d8a39a: sub r15, r8
    r15 = v3293;

    // 0x180d8a3b1: mov rax, r11
    rax = v2792;

    // 0x180d8a3b4: xor rax, r13
    rax = v3319;

    // 0x180d8a3bb: mov rsi, rax
    rsi = v3330;

    // 0x180d8a3c2: mov rdx, rax
    rdx = v3330;

    // 0x180d8a403: add rax, r15
    rax = v3295;

    // 0x180d8a406: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2909;

    // 0x180d8a40e: add r8, rax
    r8 = v3437;

    // 0x180d8a41d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2794;

    // 0x180d8a42f: sub r14, qword ptr [rbp - 0x48]
    r14 = v2798;

    // 0x180d8a433: sub r14, rax
    r14 = v3481;

    // 0x180d8a43a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x180d8a441: mov r12, qword ptr [rdi + 0x178]
    r12 = v2057;

    // 0x180d8a448: mov r10, r11
    r10 = v2792;

    // 0x180d8a44b: sub r12, r11
    r12 = v3503;

    // 0x180d8a452: add r12, r11
    r12 = v2792;

    // 0x180d8a4a6: or r9, rax
    r9 = v3573;

    // 0x180d8a4ab: mov rax, r10
    rax = v3505;

    // 0x180d8a4bc: mov rsi, qword ptr [rdi]
    rsi = v2710;

    // 0x180d8a4c6: mov rsi, qword ptr [rdi + 8]
    rsi = v2059;

    // 0x180d8a4d1: mov r11, qword ptr [rdi + 0x50]
    r11 = v2234;

    // 0x180d8a4dc: mov rsi, qword ptr [rdi + 0x78]
    rsi = v2048;

    // 0x180d8a4e7: mov rsi, qword ptr [rdi + 0x80]
    rsi = v2049;

    // 0x180d8a4f5: mov rcx, qword ptr [rdi + 0xa0]
    rcx = v2055;

    // 0x180d8a500: mov rcx, qword ptr [rdi + 0xb8]
    rcx = v2054;

    // 0x180d8a50b: mov r13, qword ptr [rdi + 0x120]
    r13 = v2058;

    // 0x180d8a569: or r9, rax
    r9 = v3873;

    // 0x180d8a579: add r8, rcx
    r8 = t1;

    // 0x180d8a57c: sub r8, r9
    r8 = t2;

    // 0x180d8a589: add rax, r8
    rax = t3;

    // 0x180d8a591: add rax, r9
    rax = v3880;

    // 0x180d8a59b: mov rdx, r10
    rdx = v3505;

    // 0x180d8a59e: sub r8, r10
    r8 = v3934;

    // 0x180d8a5a1: mov r10, qword ptr [rbp - 0x28]
    r10 = v3395;

    // 0x180d8a5a9: mov r9, rdx
    r9 = v3936;

    // 0x180d8a5af: add r9, r8
    r9 = v3954;

    // 0x180d8a5b2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2909;

    // 0x180d8a5c4: add rax, r9
    rax = v3926;

    // 0x180d8a5c7: sub r8, r9
    r8 = v3978;

    // 0x180d8a5d7: mov rcx, rbx
    rcx = v3458;

    // 0x180d8a5da: sub r11, rdx
    r11 = v3721;

    // 0x180d8a5f1: mov r13, qword ptr [rbp - 0x68]
    r13 = v3468;

    // 0x180d8a5fd: add r11, rdx
    r11 = v3936;

    // 0x180d8a61d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2937;

    // 0x180d8a625: mov r14, r11
    r14 = v4111;

    // 0x180d8a62c: or r8, r14
    r8 = v4085;

    // 0x180d8a640: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2992;

    // 0x180d8a658: or r8, r14
    r8 = v4171;

    // 0x180d8a662: mov r9, r12
    r9 = v4185;

    // 0x180d8a676: add r8, r9
    r8 = v4178;

    // 0x180d8a679: sub r11, r9
    r11 = v4203;

    // 0x180d8a683: mov r15, r13
    r15 = v4050;

    // 0x180d8a68a: imul r11, r9
    r11 = v4219;

    // 0x180d8a68e: mov r13, r9
    r13 = v4238;

    // 0x180d8a6c0: mov r14, r11
    r14 = v4306;

    // 0x180d8a6c7: or r8, r14
    r8 = v4282;

    // 0x180d8a6e5: or r8, r14
    r8 = v4362;

    // 0x180d8a6e8: mov r9, r12
    r9 = v4185;

    // 0x180d8a6f2: mov r12, r10
    r12 = v3946;

    // 0x180d8a6fc: mov r11, r10
    r11 = v4392;

    // 0x180d8a702: add r8, r9
    r8 = v4369;

    // 0x180d8a705: sub r11, r9
    r11 = v4396;

    // 0x180d8a708: imul r11, r13
    r11 = v4412;

    // 0x180d8a721: mov r13, rdx
    r13 = v3936;

    // 0x180d8a746: mov r14, r11
    r14 = v4489;

    // 0x180d8a74d: or r9, r14
    r9 = v4465;

    // 0x180d8a76b: or r9, r14
    r9 = v4545;

    // 0x180d8a778: mov rbx, r10
    rbx = v4392;

    // 0x180d8a782: add r8, r9
    r8 = v4571;

    // 0x180d8a78f: mov rsi, rcx
    rsi = v4011;

    // 0x180d8a795: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3773;

    // 0x180d8a799: mov r11, rcx
    r11 = v4602;

    // 0x180d8a79c: sub r11, r10
    r11 = t4;

    // 0x180d8a79f: add r11, r9
    r11 = t5;

    // 0x180d8a7a2: mov r12, qword ptr [rbp - 0x10]
    r12 = v2909;

    // 0x180d8a7aa: sub r11, r8
    r11 = v4614;

    // 0x180d8a7b7: add r9, r11
    r9 = t6;

    // 0x180d8a7c4: mov r14, qword ptr [rbp - 0x18]
    r14 = v3760;

    // 0x180d8a7c8: sub r14d, r11d
    r14 = t7;

    // 0x180d8a7cb: add r14d, 0xe5881527
    r14 = t8;

    // 0x180d8a7d2: mov rdx, r15
    rdx = v4236;

    // 0x180d8a7e3: add r8, r10
    r8 = v4392;

    // 0x180d8a804: mov r15, qword ptr [rbp - 0x70]
    r15 = v3580;

    // 0x180d8a816: or r9, r8
    r9 = v4722;

    // 0x180d8a820: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3661;

    // 0x180d8a841: or r9, r8
    r9 = v4805;

    // 0x180d8a851: add r11, rcx
    r11 = t9;

    // 0x180d8a854: sub r11, r9
    r11 = t10;

    // 0x180d8a861: add r8, r11
    r8 = t11;

    // 0x180d8a864: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2837;

    // 0x180d8a86c: add r8, r9
    r8 = v4812;

    // 0x180d8a882: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2937;

    // 0x180d8a88a: mov r14, r11
    r14 = v4896;

    // 0x180d8a891: or r10, r14
    r10 = v4870;

    // 0x180d8a8ba: or r10, r14
    r10 = v4954;

    // 0x180d8a8bd: mov r11, r10
    r11 = v4961;

    // 0x180d8a8d9: add r11, r9
    r11 = v4991;

    // 0x180d8a8dc: mov rdx, r12
    rdx = v4622;

    // 0x180d8a8e3: mov r9, rbx
    r9 = v4569;

    // 0x180d8a8e9: add r8, r11
    r8 = v4860;

    // 0x180d8a8ec: sub r9, r11
    r9 = v5019;

    // 0x180d8a91e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3936;

    // 0x180d8a925: sub r11, rcx
    r11 = v5073;

    // 0x180d8a93d: sub r14, r11
    r14 = v5115;

    // 0x180d8a94d: add r11, rcx
    r11 = v5092;

    // 0x180d8a950: mov r14, rcx
    r14 = v5092;

    // 0x180d8a957: add r12, r11
    r12 = v5141;

    // 0x180d8a95a: mov r10, qword ptr [rbp - 0x68]
    r10 = v3468;

    // 0x180d8a970: mov rdx, r15
    rdx = v4739;

    // 0x180d8a97c: or rax, rdx
    rax = v5182;

    // 0x180d8a982: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3661;

    // 0x180d8a99e: or rax, rcx
    rax = v5248;

    // 0x180d8a9a1: mov rcx, rbx
    rcx = v4569;

    // 0x180d8a9ab: mov r11, qword ptr [rbp - 0x18]
    r11 = v3760;

    // 0x180d8a9be: mov r12, rsi
    r12 = v4593;

    // 0x180d8a9fc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2937;

    // 0x180d8aa03: mov r9, rdx
    r9 = v5364;

    // 0x180d8aa0a: or r15, r9
    r15 = v5334;

    // 0x180d8aa32: or r15, r9
    r15 = v5421;

    // 0x180d8aa44: add rax, qword ptr [rbp - 0x48]
    rax = t12;

    // 0x180d8aa48: add rax, rcx
    rax = v5456;

    // 0x180d8aa55: sub rcx, rax
    rcx = t13;

    // 0x180d8aa58: add r15, rcx
    r15 = t14;

    // 0x180d8aa5b: add r15, rdx
    r15 = v5482;

    // 0x180d8aa5e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2909;

    // 0x180d8aa66: add rcx, rbx
    rcx = t15;

    // 0x180d8aa69: sub rcx, r15
    rcx = v5504;

    // 0x180d8aa6c: add r15, rax
    r15 = v5464;

    // 0x180d8aa73: add r15, rcx
    r15 = v5520;

    // 0x180d8aa87: mov r13, r14
    r13 = v5149;

    // 0x180d8aa8a: mov rdx, r11
    rdx = v5285;

    // 0x180d8aa8d: sub rdx, r14
    rdx = v5559;

    // 0x180d8aa94: sub rax, rdx
    rax = v5549;

    // 0x180d8aaa4: add rdx, r14
    rdx = v5149;

    // 0x180d8aaab: add rcx, rdx
    rcx = v5591;

    // 0x180d8aab2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3536;

    // 0x180d8aac9: imul rax, qword ptr [rbp - 0x80]
    rax = v5634;

    // 0x180d8aadf: mov r9, r14
    r9 = v5149;

    // 0x180d8aae2: xor r9, rax
    r9 = v5665;

    // 0x180d8aae9: mov rsi, r9
    rsi = v5676;

    // 0x180d8aaf9: mov r8, r9
    r8 = v5676;

    // 0x180d8ab17: mov r9, r14
    r9 = v5149;

    // 0x180d8ab1a: xor r9, rax
    r9 = v5737;

    // 0x180d8ab21: mov rsi, r9
    rsi = v5748;

    // 0x180d8ab28: mov r10, r9
    r10 = v5748;

    // 0x180d8ab38: mov rbx, r10
    rbx = v5781;

    // 0x180d8ab45: mov r11, r14
    r11 = v5149;

    // 0x180d8ab48: xor r11, r10
    r11 = v5790;

    // 0x180d8ab4f: mov rsi, r11
    rsi = v5801;

    // 0x180d8ab56: mov r9, r11
    r9 = v5801;

    // 0x180d8ab7b: mov r10, r14
    r10 = v5149;

    // 0x180d8ab7e: xor r10, rax
    r10 = v5856;

    // 0x180d8ab85: mov rsi, r10
    rsi = v5867;

    // 0x180d8ab8c: mov r11, r10
    r11 = v5867;

    // 0x180d8abe3: mov r10, r14
    r10 = v5149;

    // 0x180d8abe6: xor r10, r9
    r10 = v5980;

    // 0x180d8abed: mov rsi, r10
    rsi = v5991;

    // 0x180d8abf4: mov r11, r10
    r11 = v5991;

    // 0x180d8ac1d: mov r11, rdx
    r11 = v6059;

    // 0x180d8ac2a: mov r9, r14
    r9 = v5149;

    // 0x180d8ac2d: xor r9, r8
    r9 = v6063;

    // 0x180d8ac34: mov rsi, r9
    rsi = v6074;

    // 0x180d8ac44: mov r10, r9
    r10 = v6074;

    // 0x180d8ac54: mov r14, r11
    r14 = v6124;

    // 0x180d8ac6c: mov r9, r13
    r9 = v5557;

    // 0x180d8ac6f: xor r9, r8
    r9 = v6155;

    // 0x180d8ac76: mov rsi, r9
    rsi = v6166;

    // 0x180d8ac7d: mov r11, r9
    r11 = v6166;

    // 0x180d8acab: mov r11, r13
    r11 = v5557;

    // 0x180d8acae: xor r11, r8
    r11 = v6226;

    // 0x180d8acb5: mov rsi, r11
    rsi = v6237;

    // 0x180d8acbc: mov rbx, r11
    rbx = v6237;

    // 0x180d8acc6: shr rbx, cl
    rbx = v6254;

    // 0x180d8acf7: sub r8, rax
    r8 = v6321;

    // 0x180d8ad0e: mov r11, r13
    r11 = v5557;

    // 0x180d8ad11: xor r11, r9
    r11 = v6344;

    // 0x180d8ad18: mov rsi, r11
    rsi = v6355;

    // 0x180d8ad1f: mov r14, r11
    r14 = v6355;

    // 0x180d8ad29: shr r14, cl
    r14 = v6372;

    // 0x180d8ad33: mov rsi, rdi
    rsi = v4854;

    // 0x180d8ad58: mov r11, rdi
    r11 = v6431;

    // 0x180d8ad69: mov rbx, r13
    rbx = v5557;

    // 0x180d8ad6c: xor rbx, r9
    rbx = v6451;

    // 0x180d8ad73: mov rsi, rbx
    rsi = v6462;

    // 0x180d8ad7a: mov rdi, rbx
    rdi = v6462;

    // 0x180d8ad98: add r8, rax
    r8 = v6297;

    // 0x180d8ad9b: mov rax, rdi
    rax = v6506;

    // 0x180d8ad9e: sub rax, r8
    rax = v6532;

    // 0x180d8adb2: mov rax, rcx
    rax = v6552;

    // 0x180d8adbf: mov r10, r13
    r10 = v5557;

    // 0x180d8adc2: xor r10, r9
    r10 = v6558;

    // 0x180d8adc9: mov rdx, r10
    rdx = v6569;

    // 0x180d8add0: mov rsi, r10
    rsi = v6569;

    // 0x180d8ade1: add rax, r8
    rax = v6524;

    // 0x180d8ade4: mov r11, rax
    r11 = v6604;

    // 0x180d8adf1: mov r14, r13
    r14 = v5557;

    // 0x180d8adf4: xor r14, r8
    r14 = v6614;

    // 0x180d8adfb: mov rdx, r14
    rdx = v6625;

    // 0x180d8ae02: mov rax, r14
    rax = v6625;

    // 0x180d8ae2a: mov r9, r13
    r9 = v5557;

    // 0x180d8ae2d: xor r9, r8
    r9 = v6687;

    // 0x180d8ae34: mov rdx, r9
    rdx = v6698;

    // 0x180d8ae3b: mov r10, r9
    r10 = v6698;

    // 0x180d8ae6c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2909;

    // 0x180d8ae80: sub r9, r11
    r9 = v6778;

    // 0x180d8aea6: mov r10, r13
    r10 = v5557;

    // 0x180d8aea9: xor r10, r8
    r10 = v6832;

    // 0x180d8aeb0: mov rdx, r10
    rdx = v6843;

    // 0x180d8aeb7: mov r14, r10
    r14 = v6843;

    // 0x180d8aefb: mov r8, r13
    r8 = v5557;

    // 0x180d8aefe: xor r8, rsi
    r8 = v6938;

    // 0x180d8af05: mov rdx, r8
    rdx = v6949;

    // 0x180d8af0c: mov r10, r8
    r10 = v6949;

    // 0x180d8af23: sub r10, r11
    r10 = v6993;

    // 0x180d8af26: mov rbx, r11
    rbx = v6612;

    // 0x180d8af30: mov r11, r9
    r11 = v6801;

    // 0x180d8af3a: sub r10, r9
    r10 = v7000;

    // 0x180d8af54: mov rsi, r13
    rsi = v5557;

    // 0x180d8af57: mov r8, r13
    r8 = v5557;

    // 0x180d8af5a: xor r8, r9
    r8 = v7052;

    // 0x180d8af61: mov rdx, r8
    rdx = v7065;

    // 0x180d8af68: mov rdi, r12
    rdi = v5294;

    // 0x180d8af71: mov r12, r8
    r12 = v7065;

    // 0x180d8af8b: xor r13, r8
    r13 = v7124;

    // 0x180d8af92: mov rdx, r13
    rdx = v7133;

    // 0x180d8af99: mov r10, r13
    r10 = v7133;

    // 0x180d8afb6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3468;

    // 0x180d8afc4: add r13, rbx
    r13 = v7008;

    // 0x180d8afd1: sub r8, r13
    r8 = v7206;

    // 0x180d8b001: mov rdi, rsi
    rdi = v7054;

    // 0x180d8b004: mov rdx, rsi
    rdx = v7054;

    // 0x180d8b007: xor rdx, r11
    rdx = v7266;

    // 0x180d8b00e: mov rsi, rdx
    rsi = v7279;

    // 0x180d8b015: mov r10, rdx
    r10 = v7279;

    // 0x180d8b055: mov rdx, rdi
    rdx = v7268;

    // 0x180d8b058: mov r11, rdi
    r11 = v7268;

    // 0x180d8b05b: xor rdx, r9
    rdx = v7367;

    // 0x180d8b062: mov rdi, rdx
    rdi = v7380;

    // 0x180d8b069: mov r10, rdx
    r10 = v7380;

    // 0x180d8b080: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5603;

    // 0x180d8b0ab: mov r15, rcx
    r15 = v7474;

    // 0x180d8b0b8: mov r9, r11
    r9 = v7371;

    // 0x180d8b0bb: xor r9, rsi
    r9 = v7483;

    // 0x180d8b0c2: mov rdx, r9
    rdx = v7494;

    // 0x180d8b0c9: mov r10, r9
    r10 = v7494;

    // 0x180d8b0e0: sub r10, qword ptr [rbp - 0xe8]
    r10 = v7538;

    // 0x180d8b0e7: sub r10, qword ptr [rbp - 0xf0]
    r10 = v7545;

    // 0x180d8b0ee: sub r10, r14
    r10 = v7553;

    // 0x180d8b0f1: sub r10, r8
    r10 = v7561;

    // 0x180d8b101: add r13, qword ptr [rbp - 0xc8]
    r13 = v3695;

    // 0x180d8b108: add r13, r8
    r13 = v7587;

    // 0x180d8b11c: mov r14, r15
    r14 = v7481;

    // 0x180d8b123: add rcx, rax
    rcx = v7605;

    // 0x180d8b134: mov rax, qword ptr [rbp - 0xa8]
    rax = v2794;

    // 0x180d8b13e: add rcx, qword ptr [rbp - 0x48]
    rcx = t16;

    // 0x180d8b14f: mov r10, qword ptr [rbp - 0x110]
    r10 = v3734;

    // 0x180d8b156: sub r10, rcx
    r10 = t17;

    // 0x180d8b163: add r10, rdx
    r10 = t18;

    // 0x180d8b176: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6431;

    // 0x180d8b17a: or rsi, rbx
    rsi = v7715;

    // 0x180d8b17d: mov r9, rsi
    r9 = v7724;

    // 0x180d8b180: imul r9, r10
    r9 = v7689;

    // 0x180d8b184: mov r11, qword ptr [rbp - 0x118]
    r11 = v3786;

    // 0x180d8b18b: sub r11, rcx
    r11 = t19;

    // 0x180d8b18e: sub r11, r9
    r11 = t20;

    // 0x180d8b191: add r11, rdx
    r11 = t21;

    // 0x180d8b194: sub r10, r9
    r10 = t22;

    // 0x180d8b197: add r9, rcx
    r9 = t23;

    // 0x180d8b19a: mov r15, qword ptr [rbp - 0x10]
    r15 = v6920;

    // 0x180d8b19e: or r15, qword ptr [rbp - 0x30]
    r15 = v6788;

    // 0x180d8b1a6: sub r10, r11
    r10 = v7763;

    // 0x180d8b1a9: add r9, r11
    r9 = v7771;

    // 0x180d8b1b6: add rcx, r9
    rcx = t24;

    // 0x180d8b1b9: mov r8, qword ptr [rbp - 0x40]
    r8 = v7216;

    // 0x180d8b1bd: or r14, r8
    r14 = v7818;

    // 0x180d8b1c4: add rcx, r10
    rcx = v7810;

    // 0x180d8b1c7: mov r11, qword ptr [rbp - 0x120]
    r11 = v3747;

    // 0x180d8b1ce: mov r9, qword ptr [rbp - 0x128]
    r9 = v3708;

    // 0x180d8b1d5: sub r9, r11
    r9 = t25;

    // 0x180d8b1e7: imul rdx, r11
    rdx = t26;

    // 0x180d8b1eb: sub rdx, r9
    rdx = v7857;

    // 0x180d8b1f2: add rdx, r9
    rdx = v7851;

    // 0x180d8b1f5: lea r9, [rdx + r11]
    r9 = v7839;

    // 0x180d8b1fc: mov r10, rdx
    r10 = v7883;

    // 0x180d8b1ff: sub r10, r11
    r10 = t27;

    // 0x180d8b20f: add r11, r10
    r11 = t28;

    // 0x180d8b216: add r9, r11
    r9 = v7881;

    // 0x180d8b219: sub rdx, r11
    rdx = v7883;

    // 0x180d8b220: add rdx, r9
    rdx = v7923;

    // 0x180d8b223: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4961;

    // 0x180d8b22f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3936;

    // 0x180d8b23f: mov r10, qword ptr [rbp - 0x130]
    r10 = v3812;

    // 0x180d8b249: mov r11, qword ptr [rbp - 0x138]
    r11 = v3799;

    // 0x180d8b25d: mov r12, qword ptr [rbp - 0x60]
    r12 = v5646;

    // 0x180d8b279: or rdi, r8
    rdi = v7818;

    // 0x180d8b283: mov r12, qword ptr [rbp - 0x78]
    r12 = v6896;

    // 0x180d8b28b: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180d8b292: mov r8, qword ptr [rbp - 0x18]
    r8 = v7630;

    // 0x180d8b2a7: setne cl
    rcx = t29;

    // 0x180d8b2aa: or cl, r9b
    rcx = t29;

    // 0x180d8b2ad: and cl, al
    rcx = t29;

    // 0x180d8b2b2: or rcx, rdi
    rcx = v8105;

    // 0x180d8b2b5: mov rdi, r11
    rdi = v7973;

    // 0x180d8b2b8: imul rdi, rcx
    rdi = v8114;

    // 0x180d8b2bc: mov rax, rcx
    rax = v8107;

    // 0x180d8b2bf: mul r10
    rax = v7963;

    // 0x180d8b2c2: or rdx, rdi
    rdx = v8116;

    // 0x180d8b2db: mov rax, r13
    rax = v7955;

    // 0x180d8b2de: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5052;

    // 0x180d8b2f8: imul rsi, rax
    rsi = v8194;

    // 0x180d8b309: sub rax, rbx
    rax = v8226;

    // 0x180d8b317: add rsi, rbx
    rsi = v8222;

    // 0x180d8b31a: add rsi, rax
    rsi = v8242;

    // 0x180d8b325: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3838;

    // 0x180d8b32c: sub rdx, r13
    rdx = v8281;

    // 0x180d8b32f: mov rax, qword ptr [rbp - 0x148]
    rax = v3825;

    // 0x180d8b336: sbb rax, 0
    rax = v8291;

    // 0x180d8b342: add rdx, r13
    rdx = v7955;

    // 0x180d8b367: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6124;

    // 0x180d8b36f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6506;

    // 0x180d8b376: sub rdx, rax
    rdx = v8363;

    // 0x180d8b386: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6431;

    // 0x180d8b38e: add rcx, rax
    rcx = v8359;

    // 0x180d8b39b: sub rax, rcx
    rax = v8397;

    // 0x180d8b39e: add rcx, qword ptr [rbp - 0xc8]
    rcx = v3695;

    // 0x180d8b3b2: mov r10, qword ptr [rbp - 0x40]
    r10 = v7216;

    // 0x180d8b3ba: add rdx, rax
    rdx = v8417;

    // 0x180d8b3eb: add rcx, rdx
    rcx = v8462;

    // 0x180d8b3f3: sub rdx, rcx
    rdx = v8458;

    // 0x180d8b400: add rsi, rdx
    rsi = v8484;

    // 0x180d8b407: sub rdx, rsi
    rdx = v8476;

    // 0x180d8b414: add rdi, rdx
    rdi = v8506;

    // 0x180d8b41c: sub rdx, rdi
    rdx = v8498;

    // 0x180d8b429: add r8, rdx
    r8 = v8528;

    // 0x180d8b431: sub rdx, r8
    rdx = v8520;

    // 0x180d8b43e: add r9, rdx
    r9 = v8550;

    // 0x180d8b445: sub rdx, r9
    rdx = v8542;

    // 0x180d8b452: add r10, rdx
    r10 = v8572;

    // 0x180d8b45a: add rax, qword ptr [rbp - 0xb8]
    rax = v3721;

    // 0x180d8b461: add rax, rcx
    rax = v8586;

    // 0x180d8b464: add rax, rsi
    rax = v8594;

    // 0x180d8b467: add rax, rdi
    rax = v8602;

    // 0x180d8b46a: add rax, r8
    rax = v8610;

    // 0x180d8b46d: add rax, r9
    rax = v8618;

    // 0x180d8b470: add rax, r10
    rax = v8626;

    // 0x180d8b48b: pop rbp
    rbp = v2057;

    // 0x18089a288: mov rbp, rsp
    rbp = v8673;

    // 0x18089a292: mov r14, qword ptr [r12 + 0x170]
    r14 = v8262;

    // 0x18089a2a4: mov rcx, r14
    rcx = v8695;

    // 0x18089a2b2: mov rsi, r14
    rsi = v8695;

    // 0x18089a2d5: mov r8, r14
    r8 = v8695;

    // 0x18089a2d8: xor r8, rdi
    r8 = v8771;

    // 0x18089a2df: mov rax, r8
    rax = v8782;

    // 0x18089a2e6: mov r13, qword ptr [r12 + 0x198]
    r13 = v8431;

    // 0x18089a2f9: mov rdx, r8
    rdx = v8782;

    // 0x18089a307: or rsi, r9
    rsi = v8741;

    // 0x18089a314: mov rbx, r14
    rbx = v8695;

    // 0x18089a317: xor rbx, r10
    rbx = v8841;

    // 0x18089a31e: mov rax, rbx
    rax = v8852;

    // 0x18089a325: mov r9, rbx
    r9 = v8852;

    // 0x18089a34e: mov r8, r14
    r8 = v8695;

    // 0x18089a351: xor r8, rdi
    r8 = v8914;

    // 0x18089a358: mov rax, r8
    rax = v8925;

    // 0x18089a35f: mov r10, r8
    r10 = v8925;

    // 0x18089a39c: mov rdi, rdx
    rdi = v8978;

    // 0x18089a3b4: mov rbx, r14
    rbx = v8695;

    // 0x18089a3b7: xor rbx, r10
    rbx = v9026;

    // 0x18089a3be: mov rax, rbx
    rax = v9037;

    // 0x18089a3c5: mov r15, rbx
    r15 = v9037;

    // 0x18089a3f8: mov r9, rax
    r9 = v9102;

    // 0x18089a40b: mov r10, r13
    r10 = v8795;

    // 0x18089a432: add rdi, rsi
    rdi = v8834;

    // 0x18089a435: mov rcx, r14
    rcx = v8695;

    // 0x18089a43b: imul rcx, r13
    rcx = v9182;

    // 0x18089a43f: mov rdx, rcx
    rdx = v9190;

    // 0x18089a46d: mov rsi, rcx
    rsi = v9243;

    // 0x18089a477: mov rax, r15
    rax = v9247;

    // 0x18089a480: mov rcx, rax
    rcx = v9259;

    // 0x18089a48d: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18089a495: mov rdx, r14
    rdx = v8695;

    // 0x18089a498: sub rdx, rax
    rdx = t30;

    // 0x18089a49b: imul rdx, r13
    rdx = v9292;

    // 0x18089a49f: add rdx, rax
    rdx = t31;

    // 0x18089a4a9: imul rcx, rsi
    rcx = v9267;

    // 0x18089a4ad: mov r8, rsi
    r8 = v9245;

    // 0x18089a4cf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18089a4de: mov rcx, r12
    rcx = v8052;

    // 0x18089a4ef: sub r12, r14
    r12 = v9405;

    // 0x18089a506: mov r9, r14
    r9 = v8695;

    // 0x18089a520: or rsi, rax
    rsi = v9432;

    // 0x18089a525: mov rax, r14
    rax = v8695;

    // 0x18089a549: mov rdi, rsi
    rdi = v9484;

    // 0x18089a54f: add r12, r14
    r12 = v8695;

    // 0x18089a552: sub rdi, r12
    rdi = v9549;

    // 0x18089a555: add rdi, rdx
    rdi = v9564;

    // 0x18089a558: imul rdi, r13
    rdi = v9572;

    // 0x18089a55c: mov rax, r15
    rax = v9247;

    // 0x18089a55f: sub rax, r12
    rax = v9584;

    // 0x18089a565: mov rsi, rax
    rsi = v9594;

    // 0x18089a568: add rdi, r12
    rdi = v9580;

    // 0x18089a57f: mov rcx, qword ptr [rcx + 0x50]
    rcx = v2234;

    // 0x18089a58a: mov r12, r14
    r12 = v8695;

    // 0x18089a590: mov rbx, r12
    rbx = v9647;

    // 0x18089a5b3: imul rax, r13
    rax = v9667;

    // 0x18089a5c1: imul rsi, r8
    rsi = v9602;

    // 0x18089a5dd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8701;

    // 0x18089a5e4: mov r11, qword ptr [rbp - 0x20]
    r11 = v8723;

    // 0x18089a5f2: or rcx, rax
    rcx = v9735;

    // 0x18089a600: mov rax, rdi
    rax = v9789;

    // 0x18089a606: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9102;

    // 0x18089a612: mov rdx, r15
    rdx = v9247;

    // 0x18089a618: sub rdx, rax
    rdx = v9820;

    // 0x18089a61b: imul rdx, r13
    rdx = v9828;

    // 0x18089a641: or rcx, rax
    rcx = v9874;

    // 0x18089a648: mov rsi, rdi
    rsi = v9789;

    // 0x18089a64b: mov rdx, rdi
    rdx = v9789;

    // 0x18089a659: mov rax, r15
    rax = v9247;

    // 0x18089a65f: sub rax, rdx
    rax = v9953;

    // 0x18089a662: imul rax, r13
    rax = v9961;

    // 0x18089a699: or rdi, rax
    rdi = v10012;

    // 0x18089a69c: mov rdx, rsi
    rdx = v9924;

    // 0x18089a6c1: mov rcx, rsi
    rcx = v10104;

    // 0x18089a6c8: or rbx, rcx
    rbx = v10080;

    // 0x18089a6d8: mov r8, qword ptr [rbp - 0x78]
    r8 = v9500;

    // 0x18089a6f0: add rdx, rdi
    rdx = v10044;

    // 0x18089a6f6: add rbx, rcx
    rbx = v10155;

    // 0x18089a6fd: mov rax, r15
    rax = v9247;

    // 0x18089a703: sub rax, rbx
    rax = v10201;

    // 0x18089a706: mov rsi, rax
    rsi = v10209;

    // 0x18089a709: add rbx, rdx
    rbx = v10171;

    // 0x18089a744: imul rcx, r13
    rcx = v10257;

    // 0x18089a75d: mov r12, qword ptr [rbp - 0xe8]
    r12 = v9245;

    // 0x18089a764: imul rsi, r12
    rsi = v10217;

    // 0x18089a77a: mov rcx, r9
    rcx = v10351;

    // 0x18089a781: or rdx, rcx
    rdx = v10310;

    // 0x18089a79c: or rdx, rcx
    rdx = v10406;

    // 0x18089a7a6: mov rax, qword ptr [rbp - 0x90]
    rax = v9145;

    // 0x18089a7ad: or rax, r12
    rax = v10317;

    // 0x18089a7b0: mov rcx, r15
    rcx = v9247;

    // 0x18089a7b6: imul rcx, rax
    rcx = v10449;

    // 0x18089a7e8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8723;

    // 0x18089a7f3: or rcx, rax
    rcx = v10476;

    // 0x18089a805: add rax, rcx
    rax = v10532;

    // 0x18089a808: mov rdx, rax
    rdx = v10553;

    // 0x18089a825: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v8052;

    // 0x18089a82c: mov r11, qword ptr [rbx + 0xb8]
    r11 = v2054;

    // 0x18089a833: mov rax, r11
    rax = v10584;

    // 0x18089a836: sub rax, rdx
    rax = t32;

    // 0x18089a839: add rcx, rax
    rcx = t33;

    // 0x18089a83c: imul rcx, r13
    rcx = v10596;

    // 0x18089a840: mov rax, r15
    rax = v9247;

    // 0x18089a846: sub rax, rcx
    rax = t34;

    // 0x18089a849: mov rdi, rax
    rdi = v10618;

    // 0x18089a84c: add rcx, rdx
    rcx = t35;

    // 0x18089a863: mov rcx, r14
    rcx = v8695;

    // 0x18089a883: imul rdx, r13
    rdx = v10668;

    // 0x18089a8ab: mov rax, r11
    rax = v10584;

    // 0x18089a8ae: mov r8, qword ptr [rbp - 0x80]
    r8 = v9373;

    // 0x18089a8b2: sub rax, r8
    rax = t36;

    // 0x18089a8b5: add rcx, rax
    rcx = t37;

    // 0x18089a8b8: imul rcx, r13
    rcx = v10740;

    // 0x18089a8c6: mov r9, r10
    r9 = v9135;

    // 0x18089a8d3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9353;

    // 0x18089a8d7: add rdx, rcx
    rdx = t38;

    // 0x18089a8da: mov rsi, rcx
    rsi = v10748;

    // 0x18089a8dd: sub rax, rdx
    rax = t39;

    // 0x18089a8ea: add rcx, rax
    rcx = t40;

    // 0x18089a8ed: imul rdi, r12
    rdi = v10626;

    // 0x18089a8f8: imul rcx, r12
    rcx = v10796;

    // 0x18089a8fc: mov r10, r12
    r10 = v10317;

    // 0x18089a91b: sub r15, rsi
    r15 = t41;

    // 0x18089a91e: sub r15, rcx
    r15 = t42;

    // 0x18089a92b: add rax, r15
    rax = t43;

    // 0x18089a92e: add rsi, r8
    rsi = t44;

    // 0x18089a931: add rsi, rcx
    rsi = t45;

    // 0x18089a938: add rsi, rax
    rsi = v10897;

    // 0x18089a949: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10044;

    // 0x18089a961: imul rcx, r13
    rcx = v10942;

    // 0x18089a965: imul rax, r13
    rax = v10932;

    // 0x18089a969: mov rdx, rax
    rdx = v10965;

    // 0x18089a96f: mov r9, rcx
    r9 = v10961;

    // 0x18089a97a: mov r15d, r11d
    r15 = t46;

    // 0x18089a97d: and r15d, esi
    r15 = t47;

    // 0x18089a980: lea r8d, [r11 + 0x10]
    r8 = t48;

    // 0x18089a984: and r8d, esi
    r8 = t49;

    // 0x18089a987: mov r12, r11
    r12 = v10584;

    // 0x18089a98a: shr r12, 0x1b
    r12 = t50;

    // 0x18089a98e: mov r13d, r12d
    r13 = t51;

    // 0x18089a991: and r13d, esi
    r13 = t52;

    // 0x18089a997: adc r12d, 0
    r12 = t53;

    // 0x18089a99b: and esi, r12d
    rsi = t54;

    // 0x18089a99e: shl r12, 0x1b
    r12 = t55;

    // 0x18089a9a2: or r8, r12
    r8 = t56;

    // 0x18089a9a9: mov r15, r11
    r15 = v10584;

    // 0x18089a9ac: shr r15, 0x36
    r15 = t57;

    // 0x18089a9b3: adc r15w, 0
    r15 = t58;

    // 0x18089a9c2: and r12, r8
    r12 = t59;

    // 0x18089a9c5: movzx esi, r15w
    rsi = t60;

    // 0x18089a9c9: shl rsi, 0x36
    rsi = t61;

    // 0x18089a9cd: or r12, rsi
    r12 = t62;

    // 0x18089a9d7: mov rsi, r12
    rsi = v11128;

    // 0x18089a9da: sub rsi, rdi
    rsi = t63;

    // 0x18089a9e1: sbb r11, r14
    r11 = t64;

    // 0x18089a9eb: sub rsi, rax
    rsi = t65;

    // 0x18089a9ee: sbb r11, rcx
    r11 = t66;

    // 0x18089a9f1: imul r11, r10
    r11 = v11194;

    // 0x18089a9f5: imul rsi, r10
    rsi = v11186;

    // 0x18089a9f9: add rsi, rdx
    rsi = v11206;

    // 0x18089aa03: adc r11, r9
    r11 = t67;

    // 0x18089aa0d: mov rcx, qword ptr [rbx]
    rcx = v8054;

    // 0x18089aa14: mov rcx, qword ptr [rbx + 0x78]
    rcx = v7831;

    // 0x18089aa1f: mov rcx, qword ptr [rbx + 0x80]
    rcx = v7943;

    // 0x18089aa2d: mov rcx, qword ptr [rbx + 0xa0]
    rcx = v2055;

    // 0x18089aa3b: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2058;

    // 0x18089aa49: mov rcx, qword ptr [rbx + 0x148]
    rcx = v8142;

    // 0x18089aa54: mov rcx, qword ptr [rbx + 0x140]
    rcx = v8134;

    // 0x18089aa5f: mov rcx, qword ptr [rbx + 0x188]
    rcx = v8317;

    // 0x18089aa6d: mov rcx, qword ptr [rbx + 0x180]
    rcx = v8309;

    // 0x18089aa7b: mov rax, qword ptr [rbp - 0xa8]
    rax = v9269;

    // 0x18089aa82: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9304;

    // 0x18089aa89: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9323;

    // 0x18089aa9e: mov r8, r14
    r8 = v8695;

    // 0x18089aaa1: xor r8, rax
    r8 = v11382;

    // 0x18089aaa8: mov rsi, r8
    rsi = v11393;

    // 0x18089aaaf: mov rdx, r8
    rdx = v11393;

    // 0x18089aacd: mov r15, r14
    r15 = v8695;

    // 0x18089aad0: xor r15, r8
    r15 = v11435;

    // 0x18089aad7: mov rsi, r15
    rsi = v11446;

    // 0x18089aade: mov r9, r15
    r9 = v11446;

    // 0x18089ab03: mov r12, r14
    r12 = v8695;

    // 0x18089ab06: xor r12, r15
    r12 = v11501;

    // 0x18089ab0d: mov rsi, r12
    rsi = v11512;

    // 0x18089ab14: mov r8, r12
    r8 = v11512;

    // 0x18089ab42: mov r15, r14
    r15 = v8695;

    // 0x18089ab45: xor r15, r9
    r15 = v11573;

    // 0x18089ab4c: mov rsi, r15
    rsi = v11584;

    // 0x18089ab53: mov r12, r15
    r12 = v11584;

    // 0x18089ab98: mov r15, r14
    r15 = v8695;

    // 0x18089ab9b: xor r15, r9
    r15 = v11669;

    // 0x18089aba2: mov rsi, r15
    rsi = v11680;

    // 0x18089aba9: mov r12, r15
    r12 = v11680;

    // 0x18089abb6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9697;

    // 0x18089abbd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9716;

    // 0x18089abc4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v9604;

    // 0x18089abf1: mov rdi, rcx
    rdi = v11762;

    // 0x18089ac05: mov r10, r14
    r10 = v8695;

    // 0x18089ac08: xor r10, r8
    r10 = v11782;

    // 0x18089ac0f: mov rsi, r10
    rsi = v11793;

    // 0x18089ac16: mov r11, qword ptr [rbp - 0x88]
    r11 = v9135;

    // 0x18089ac26: mov r9, r10
    r9 = v11793;

    // 0x18089ac44: mov r10, r14
    r10 = v8695;

    // 0x18089ac47: mov rbx, r14
    rbx = v8695;

    // 0x18089ac4a: xor r10, r8
    r10 = v11856;

    // 0x18089ac51: mov rsi, r10
    rsi = v11869;

    // 0x18089ac58: mov r15, r10
    r15 = v11869;

    // 0x18089ac73: mov r14, r11
    r14 = v11806;

    // 0x18089ac76: mov r11, qword ptr [rbp - 0x100]
    r11 = v9170;

    // 0x18089ac8e: sub r8, rax
    r8 = v11941;

    // 0x18089ac91: imul r8, rcx
    r8 = v11943;

    // 0x18089acbd: mov r15, rbx
    r15 = v11860;

    // 0x18089acc0: xor r15, r10
    r15 = v11990;

    // 0x18089acc7: mov rsi, r15
    rsi = v12001;

    // 0x18089acce: mov r12, r15
    r12 = v12001;

    // 0x18089ad11: mov r12, rbx
    r12 = v11860;

    // 0x18089ad14: xor r12, r15
    r12 = v12089;

    // 0x18089ad1b: mov rsi, r12
    rsi = v12100;

    // 0x18089ad22: mov r13, r12
    r13 = v12100;

    // 0x18089ad2f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9771;

    // 0x18089ad33: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9803;

    // 0x18089ad37: add rcx, rsi
    rcx = v12133;

    // 0x18089ad3a: mov rsi, qword ptr [rbp - 8]
    rsi = v9836;

    // 0x18089ad71: mov rdi, rcx
    rdi = v12201;

    // 0x18089ad82: mov r15, rbx
    r15 = v11860;

    // 0x18089ad85: xor r15, r10
    r15 = v12221;

    // 0x18089ad8c: mov rsi, r15
    rsi = v12232;

    // 0x18089ad93: mov r12, r15
    r12 = v12232;

    // 0x18089ad9d: shr r12, cl
    r12 = v12249;

    // 0x18089adaa: add r8, rax
    r8 = v11951;

    // 0x18089adc7: mov r10, rbx
    r10 = v11860;

    // 0x18089adca: xor r10, r9
    r10 = v12309;

    // 0x18089add1: mov rsi, r10
    rsi = v12320;

    // 0x18089ade1: mov r12, r10
    r12 = v12320;

    // 0x18089adeb: shr r12, cl
    r12 = v12354;

    // 0x18089adf2: add rax, r8
    rax = v12283;

    // 0x18089ae06: mov r9, rbx
    r9 = v11860;

    // 0x18089ae09: xor r9, r8
    r9 = v12393;

    // 0x18089ae10: mov rsi, r9
    rsi = v12404;

    // 0x18089ae17: mov r10, r9
    r10 = v12404;

    // 0x18089ae2e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v9245;

    // 0x18089ae45: mov r13, rax
    r13 = v12374;

    // 0x18089ae53: imul rsi, rax
    rsi = v12461;

    // 0x18089ae57: mov r14, rsi
    r14 = v12495;

    // 0x18089ae6c: mov rax, qword ptr [rbp - 0x60]
    rax = v9906;

    // 0x18089ae70: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9936;

    // 0x18089ae74: lea r8, [rcx + rax]
    r8 = v12525;

    // 0x18089ae7c: mov rdi, rsi
    rdi = v12531;

    // 0x18089ae90: mov r10, rbx
    r10 = v11860;

    // 0x18089ae93: xor r10, r9
    r10 = v12546;

    // 0x18089ae9a: mov rsi, r10
    rsi = v12557;

    // 0x18089aea1: mov r15, r10
    r15 = v12557;

    // 0x18089aeab: shr r15, cl
    r15 = v12574;

    // 0x18089aeae: mov rax, qword ptr [rbp - 0x70]
    rax = v9969;

    // 0x18089aeb9: mov rax, qword ptr [rbp - 0xc8]
    rax = v10287;

    // 0x18089aec0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10319;

    // 0x18089aec7: mov rsi, qword ptr [rbp - 0x130]
    rsi = v10219;

    // 0x18089aefc: mov r15, rbx
    r15 = v11860;

    // 0x18089aeff: mov r9, rbx
    r9 = v11860;

    // 0x18089af02: xor r9, r8
    r9 = v12652;

    // 0x18089af09: mov rsi, r9
    rsi = v12665;

    // 0x18089af10: mov r10, r9
    r10 = v12665;

    // 0x18089af4d: mov r9, r15
    r9 = v12654;

    // 0x18089af50: xor r9, r8
    r9 = v12758;

    // 0x18089af57: mov rsi, r9
    rsi = v12769;

    // 0x18089af5e: mov r10, r9
    r10 = v12769;

    // 0x18089af6e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10420;

    // 0x18089af75: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10457;

    // 0x18089af80: mov rax, qword ptr [rbp - 0xb8]
    rax = v10628;

    // 0x18089af87: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10690;

    // 0x18089af8e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10804;

    // 0x18089afa9: mov r11, r14
    r11 = v12499;

    // 0x18089afca: mov r13, r15
    r13 = v12654;

    // 0x18089afcd: mov r10, r15
    r10 = v12654;

    // 0x18089afd0: xor r10, r9
    r10 = v12887;

    // 0x18089afd7: mov rsi, r10
    rsi = v12900;

    // 0x18089afde: mov r12, qword ptr [rbp - 0x88]
    r12 = v9135;

    // 0x18089aff6: mov rdi, r10
    rdi = v12900;

    // 0x18089b001: shr rdi, cl
    rdi = v12941;

    // 0x18089b015: xor r15, r9
    r15 = v12968;

    // 0x18089b01c: mov rsi, r15
    rsi = v12977;

    // 0x18089b023: mov r10, r15
    r10 = v12977;

    // 0x18089b046: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10842;

    // 0x18089b052: lea r9, [r11 + r14]
    r9 = v12864;

    // 0x18089b082: movsd xmm0, qword ptr [rbp - 0x138]
    zmm0 = t68;

    // 0x18089b08a: movsd xmm1, qword ptr [rbp - 0x140]
    zmm1 = t69;

    // 0x18089b092: movlhps xmm1, xmm0
    zmm1 = t70;

    // 0x18089b0aa: mov rsi, r13
    rsi = v12889;

    // 0x18089b0ad: xor rsi, rdi
    rsi = v13125;

    // 0x18089b0b4: mov rax, rsi
    rax = v13136;

    // 0x18089b0bb: mov r15, rsi
    r15 = v13136;

    // 0x18089b0d3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v10909;

    // 0x18089b10d: mov r15, r13
    r15 = v12889;

    // 0x18089b117: xor r15, rax
    r15 = v13238;

    // 0x18089b11e: mov rsi, r15
    rsi = v13260;

    // 0x18089b125: mov rdi, r15
    rdi = v13260;

    // 0x18089b164: xor r13, rdx
    r13 = v13346;

    // 0x18089b16b: mov rax, r13
    rax = v13355;

    // 0x18089b172: mov rdi, r13
    rdi = v13355;

    // 0x18089b195: sub rdi, r14
    rdi = v13414;

    // 0x18089b198: sub rdi, rbx
    rdi = v13422;

    // 0x18089b1ac: add r9, rbx
    r9 = v13448;

    // 0x18089b1c7: mov r13, rdx
    r13 = v13476;

    // 0x18089b1ca: add rcx, rax
    rcx = v13466;

    // 0x18089b1cd: mov rdi, rcx
    rdi = v13489;

    // 0x18089b1d7: mov rcx, qword ptr [rbp - 0x168]
    rcx = v11261;

    // 0x18089b1de: mov rsi, qword ptr [rbp - 0x160]
    rsi = v11300;

    // 0x18089b1e5: sub rcx, rsi
    rcx = t71;

    // 0x18089b1e8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13023;

    // 0x18089b1ec: or rdx, qword ptr [rbp - 0x68]
    rdx = v13076;

    // 0x18089b1f4: or rdx, r13
    rdx = v13487;

    // 0x18089b202: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v9213;

    // 0x18089b210: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12201;

    // 0x18089b217: or r8, rdx
    r8 = v13542;

    // 0x18089b21e: add r8, rsi
    r8 = v13512;

    // 0x18089b221: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8052;

    // 0x18089b239: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9135;

    // 0x18089b260: mov r12, qword ptr [rbp - 0x38]
    r12 = v11923;

    // 0x18089b264: imul r9, r12
    r9 = v13646;

    // 0x18089b26b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v11274;

    // 0x18089b272: sub rcx, r9
    rcx = t72;

    // 0x18089b27f: add r10, rcx
    r10 = t73;

    // 0x18089b282: mov r8, rbx
    r8 = v13564;

    // 0x18089b285: mov rdi, rbx
    rdi = v13564;

    // 0x18089b29c: sub rbx, r8
    rbx = v13705;

    // 0x18089b2ac: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12482;

    // 0x18089b2b0: imul r14, rsi
    r14 = v13723;

    // 0x18089b2b4: sub r10, r8
    r10 = v13680;

    // 0x18089b2b7: sub r10, r14
    r10 = t74;

    // 0x18089b2be: add r8, r9
    r8 = v13660;

    // 0x18089b2d1: add rdx, r10
    rdx = v13775;

    // 0x18089b2d4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v11287;

    // 0x18089b2db: mov r8, rcx
    r8 = v13791;

    // 0x18089b2de: and r8, 0xffffffffffff0000
    r8 = t75;

    // 0x18089b2ea: or r9, r8
    r9 = t76;

    // 0x18089b2f0: sub rcx, r9
    rcx = t77;

    // 0x18089b2f3: mov r8, qword ptr [rbp - 0x90]
    r8 = v9145;

    // 0x18089b2fa: or r8, rax
    r8 = v13811;

    // 0x18089b2fd: or r8, rsi
    r8 = v13731;

    // 0x18089b304: or r8, r13
    r8 = v13835;

    // 0x18089b307: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13524;

    // 0x18089b30b: or r8, rsi
    r8 = v13853;

    // 0x18089b30e: or r8, rdi
    r8 = v13862;

    // 0x18089b311: imul r8, rcx
    r8 = v13818;

    // 0x18089b315: add r8, r9
    r8 = t78;

    // 0x18089b31f: or rax, r15
    rax = v13553;

    // 0x18089b322: mov r8, qword ptr [rbp - 0x78]
    r8 = v10584;

    // 0x18089b326: mov rcx, qword ptr [rbp - 0x180]
    rcx = v11128;

    // 0x18089b32d: sub r8, rcx
    r8 = t79;

    // 0x18089b330: or rax, r13
    rax = v13487;

    // 0x18089b333: or rax, rsi
    rax = v13860;

    // 0x18089b33a: add rax, rcx
    rax = v13908;

    // 0x18089b33d: mov r8, qword ptr [rbp - 0x48]
    r8 = v10044;

    // 0x18089b341: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11326;

    // 0x18089b34c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12889;

    // 0x18089b353: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11313;

    // 0x18089b37e: mov r12, r9
    r12 = v14017;

    // 0x18089b381: imul r12, rcx
    r12 = v13971;

    // 0x18089b385: mov r13, r9
    r13 = v14017;

    // 0x18089b388: imul r13, rsi
    r13 = v13948;

    // 0x18089b38c: mov rbx, r13
    rbx = v14032;

    // 0x18089b392: mov r15, r12
    r15 = v14026;

    // 0x18089b398: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9245;

    // 0x18089b3a2: mov r8, qword ptr [rbp - 0x88]
    r8 = v9135;

    // 0x18089b3ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11148;

    // 0x18089b3b0: sub rcx, r13
    rcx = t80;

    // 0x18089b3b3: mov r14, qword ptr [rbp - 0x188]
    r14 = v11167;

    // 0x18089b3ba: sbb r14, r12
    r14 = t81;

    // 0x18089b3bd: imul r14, r10
    r14 = v14081;

    // 0x18089b3c1: imul rcx, r10
    rcx = v14071;

    // 0x18089b3c9: add rbx, rcx
    rbx = v14093;

    // 0x18089b3cc: adc r15, r14
    r15 = t82;

    // 0x18089b3cf: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8052;

    // 0x18089b3e4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10842;

    // 0x18089b412: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v12531;

    // 0x18089b41e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13948;

    // 0x18089b425: mov r8, qword ptr [rbp - 0x18]
    r8 = v13971;

    // 0x18089b42c: mov r13, rcx
    r13 = v14124;

    // 0x18089b42f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13880;

    // 0x18089b43d: sub rdx, qword ptr [rbp - 0x20]
    rdx = t83;

    // 0x18089b441: sbb r8, r14
    r8 = t84;

    // 0x18089b44b: mov rax, rdx
    rax = v14249;

    // 0x18089b455: or rdx, r8
    rdx = v14283;

    // 0x18089b458: add rax, rbx
    rax = v14108;

    // 0x18089b45b: adc rdx, r15
    rdx = t85;

    // 0x18089b465: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12482;

    // 0x18089b46d: or rdx, qword ptr [rbp - 8]
    rdx = v14323;

    // 0x18089b471: or rdx, qword ptr [rbp - 0x58]
    rdx = v14330;

    // 0x18089b475: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12889;

    // 0x18089b47c: mov rdi, rcx
    rdi = v14344;

    // 0x18089b47f: mov r8, qword ptr [rbp - 0x48]
    r8 = v10044;

    // 0x18089b486: or rdx, qword ptr [rbp - 0x28]
    rdx = v14337;

    // 0x18089b48a: imul rdx, rdi
    rdx = v14350;

    // 0x18089b491: mov r12, qword ptr [rbp - 0x190]
    r12 = v11352;

    // 0x18089b498: sub r12, rcx
    r12 = v14377;

    // 0x18089b49b: mov r15, qword ptr [rbp - 0x198]
    r15 = v11339;

    // 0x18089b4a2: sbb r15, 0
    r15 = v14387;

    // 0x18089b4a6: mov rbx, r9
    rbx = v14017;

    // 0x18089b4b1: mov rdi, r9
    rdi = v14403;

    // 0x18089b4b4: add rdi, rcx
    rdi = v14344;

    // 0x18089b4b7: mov r8, rbx
    r8 = v14399;

    // 0x18089b4c1: mov r14, qword ptr [rbp - 0x78]
    r14 = v10584;

    // 0x18089b4c5: sub r14, rcx
    r14 = v14434;

    // 0x18089b4c8: sbb r11, r11
    r11 = t86;

    // 0x18089b4cb: sub r14, r9
    r14 = v14436;

    // 0x18089b4ce: sbb r11, rbx
    r11 = t87;

    // 0x18089b4d1: imul r11, r10
    r11 = v14460;

    // 0x18089b4d5: imul r14, r10
    r14 = v14452;

    // 0x18089b4d9: add rdi, r14
    rdi = v14472;

    // 0x18089b4dc: adc r8, r11
    r8 = t88;

    // 0x18089b4e6: mov rax, r12
    rax = v14379;

    // 0x18089b4e9: sub rax, r9
    rax = v14503;

    // 0x18089b4ec: mov rcx, r15
    rcx = v14389;

    // 0x18089b4ef: sbb rcx, rbx
    rcx = v14513;

    // 0x18089b4f2: sub rax, r14
    rax = t89;

    // 0x18089b4f5: sbb rcx, r11
    rcx = t90;

    // 0x18089b500: add rax, rdi
    rax = v14476;

    // 0x18089b503: adc rcx, r8
    rcx = t91;

    // 0x18089b506: mov r12, r13
    r12 = v14234;

    // 0x18089b53d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11762;

    // 0x18089b560: add rdx, rdi
    rdx = v14633;

    // 0x18089b563: imul rdx, qword ptr [rbp - 0x38]
    rdx = v14635;

    // 0x18089b57d: sub rdi, r8
    rdi = v14647;

    // 0x18089b58d: imul r9, qword ptr [rbp - 0x30]
    r9 = v14679;

    // 0x18089b5a7: sub rdi, r10
    rdi = v14691;

    // 0x18089b5bc: sub rdi, r11
    rdi = v14713;

    // 0x18089b5d1: add rax, qword ptr [rbp - 0x110]
    rax = v9632;

    // 0x18089b5db: add rax, r8
    rax = v14765;

    // 0x18089b5e1: add rax, r10
    rax = v14781;

    // 0x18089b5e4: add rax, r11
    rax = v14789;

    // 0x18089b5e7: add rax, rbx
    rax = v14797;

    // 0x18089b605: pop rbp
    rbp = v8668;

    // 0x18039fda0: mov rsp, r12
    rsp = v14563;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13584;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13783;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14236;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13936;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t92;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14369;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t93;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v14873;

    // 0x180185aa0: mov rbx, rcx
    rbx = v14871;

    // 0x180185aad: mov rdx, rcx
    rdx = v14871;

    // 0x180185ab0: imul rdx, rax
    rdx = t94;

    // 0x180185ab4: mov r15, rdx
    r15 = v15025;

    // 0x180185ab7: shr r15, 0x20
    r15 = t95;

    // 0x180185abb: mov rcx, rdx
    rcx = v15025;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t96;

    // 0x180185ac2: shr r15, cl
    r15 = t97;

    // 0x180185ac5: xor r15, rdx
    r15 = t98;

    // 0x180185ac8: imul r15, rax
    r15 = t99;

    // 0x180185acc: xor r15, rbx
    r15 = t100;

    // 0x180185ad9: imul rax, r15
    rax = t101;

    // 0x180185ae4: neg rax
    rax = t102;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t103;

    // 0x180185b00: neg rax
    rax = t104;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t105;

    // 0x180185b1c: neg rax
    rax = t106;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t107;

    // 0x180185b38: neg rax
    rax = t108;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t109;

    // 0x180185b57: xor r8, rbx
    r8 = t110;

    // 0x180185b5a: xor r8, rax
    r8 = t111;

    // 0x180185b67: imul rax, r15
    rax = t112;

    // 0x180185b72: sub r9, rax
    r9 = t113;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee7f = t121;
    *(uint8_t*)0x7fff001fee7e = t122;
    *(uint8_t*)0x7fff001fee7d = t123;
    *(uint8_t*)0x7fff001fee7c = t124;
    *(uint8_t*)0x7fff001fee7b = t125;
    *(uint8_t*)0x7fff001fee7a = t126;
    *(uint8_t*)0x7fff001fee79 = t127;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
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
    *(uint8_t*)0x7fff001feebf = t135;
    *(uint8_t*)0x7fff001feebe = t136;
    *(uint8_t*)0x7fff001feebd = t137;
    *(uint8_t*)0x7fff001feebc = t138;
    *(uint8_t*)0x7fff001feebb = t139;
    *(uint8_t*)0x7fff001feeba = t140;
    *(uint8_t*)0x7fff001feeb9 = t141;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t142;
    *(uint8_t*)0x7fff001feec6 = t143;
    *(uint8_t*)0x7fff001feec5 = t144;
    *(uint8_t*)0x7fff001feec4 = t145;
    *(uint8_t*)0x7fff001feec3 = t146;
    *(uint8_t*)0x7fff001feec2 = t147;
    *(uint8_t*)0x7fff001feec1 = t148;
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
    *(uint8_t*)0x7fff001feee7 = t149;
    *(uint8_t*)0x7fff001feee6 = t150;
    *(uint8_t*)0x7fff001feee5 = t151;
    *(uint8_t*)0x7fff001feee4 = t152;
    *(uint8_t*)0x7fff001feee3 = t153;
    *(uint8_t*)0x7fff001feee2 = t154;
    *(uint8_t*)0x7fff001feee1 = t155;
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
    *(uint8_t*)0x7fff001feeff = t156;
    *(uint8_t*)0x7fff001feefe = t157;
    *(uint8_t*)0x7fff001feefd = t158;
    *(uint8_t*)0x7fff001feefc = t159;
    *(uint8_t*)0x7fff001feefb = t160;
    *(uint8_t*)0x7fff001feefa = t161;
    *(uint8_t*)0x7fff001feef9 = t162;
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
    *(uint8_t*)0x7fff001fef0f = t163;
    *(uint8_t*)0x7fff001fef0e = t164;
    *(uint8_t*)0x7fff001fef0d = t165;
    *(uint8_t*)0x7fff001fef0c = t166;
    *(uint8_t*)0x7fff001fef0b = t167;
    *(uint8_t*)0x7fff001fef0a = t168;
    *(uint8_t*)0x7fff001fef09 = t169;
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
    *(uint8_t*)0x7fff001fef37 = t170;
    *(uint8_t*)0x7fff001fef36 = t171;
    *(uint8_t*)0x7fff001fef35 = t172;
    *(uint8_t*)0x7fff001fef34 = t173;
    *(uint8_t*)0x7fff001fef33 = t174;
    *(uint8_t*)0x7fff001fef32 = t175;
    *(uint8_t*)0x7fff001fef31 = t176;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t177;
    *(uint8_t*)0x7fff001fef66 = t178;
    *(uint8_t*)0x7fff001fef65 = t179;
    *(uint8_t*)0x7fff001fef64 = t180;
    *(uint8_t*)0x7fff001fef63 = t181;
    *(uint8_t*)0x7fff001fef62 = t182;
    *(uint8_t*)0x7fff001fef61 = t183;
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
    *(uint8_t*)0x7fff001fef7f = t184;
    *(uint8_t*)0x7fff001fef7e = t185;
    *(uint8_t*)0x7fff001fef7d = t186;
    *(uint8_t*)0x7fff001fef7c = t187;
    *(uint8_t*)0x7fff001fef7b = t188;
    *(uint8_t*)0x7fff001fef7a = t189;
    *(uint8_t*)0x7fff001fef79 = t190;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t191;
    *(uint8_t*)0x7fff001fefbe = t192;
    *(uint8_t*)0x7fff001fefbd = t193;
    *(uint8_t*)0x7fff001fefbc = t194;
    *(uint8_t*)0x7fff001fefbb = t195;
    *(uint8_t*)0x7fff001fefba = t196;
    *(uint8_t*)0x7fff001fefb9 = t197;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cb4f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a9178: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a9189: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d8a1ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d8a21b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xec6c8b826a976ecd;

    // 0x180d8a22e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xec6c8b826a976ece;

    // 0x180d8a234: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2837;

    // 0x180d8a23f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x180d8a24d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbe1ea6a98c05f397;

    // 0x180d8a260: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbe1ea6a98c05f398;

    // 0x180d8a263: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x180d8a26d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x180d8a287: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2937;

    // 0x180d8a28d: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a2a8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2992;

    // 0x180d8a2af: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a306: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180d8a3e3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x45d4e0fee30a484c;

    // 0x180d8a3f1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3395;

    // 0x180d8a424: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x91bfa11259b978d0;

    // 0x180d8a42b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3468;

    // 0x180d8a469: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3536;

    // 0x180d8a47a: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180d8a484: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3580;

    // 0x180d8a494: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180d8a497: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x180d8a4b2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3661;

    // 0x180d8a4b6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a4bf: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3695;

    // 0x180d8a4ca: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t198;
    *(uint8_t*)0x7fff001fed0e = t199;
    *(uint8_t*)0x7fff001fed0d = t200;
    *(uint8_t*)0x7fff001fed0c = t201;
    *(uint8_t*)0x7fff001fed0b = t202;
    *(uint8_t*)0x7fff001fed0a = t203;
    *(uint8_t*)0x7fff001fed09 = t204;
    *(uint64_t*)0x7fff001fed08 = v3708;

    // 0x180d8a4d5: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3721;

    // 0x180d8a4e0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t205;
    *(uint8_t*)0x7fff001fed26 = t206;
    *(uint8_t*)0x7fff001fed25 = t207;
    *(uint8_t*)0x7fff001fed24 = t208;
    *(uint8_t*)0x7fff001fed23 = t209;
    *(uint8_t*)0x7fff001fed22 = t210;
    *(uint8_t*)0x7fff001fed21 = t211;
    *(uint64_t*)0x7fff001fed20 = v3734;

    // 0x180d8a4ee: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t212;
    *(uint8_t*)0x7fff001fed16 = t213;
    *(uint8_t*)0x7fff001fed15 = t214;
    *(uint8_t*)0x7fff001fed14 = t215;
    *(uint8_t*)0x7fff001fed13 = t216;
    *(uint8_t*)0x7fff001fed12 = t217;
    *(uint8_t*)0x7fff001fed11 = t218;
    *(uint64_t*)0x7fff001fed10 = v3747;

    // 0x180d8a4fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t219;
    *(uint8_t*)0x7fff001fee1e = t220;
    *(uint8_t*)0x7fff001fee1d = t221;
    *(uint8_t*)0x7fff001fee1c = t222;
    *(uint8_t*)0x7fff001fee1b = t223;
    *(uint8_t*)0x7fff001fee1a = t224;
    *(uint8_t*)0x7fff001fee19 = t225;
    *(uint64_t*)0x7fff001fee18 = v3760;

    // 0x180d8a507: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t226;
    *(uint8_t*)0x7fff001fedee = t227;
    *(uint8_t*)0x7fff001feded = t228;
    *(uint8_t*)0x7fff001fedec = t229;
    *(uint8_t*)0x7fff001fedeb = t230;
    *(uint8_t*)0x7fff001fedea = t231;
    *(uint8_t*)0x7fff001fede9 = t232;
    *(uint64_t*)0x7fff001fede8 = v3773;

    // 0x180d8a512: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t233;
    *(uint8_t*)0x7fff001fed1e = t234;
    *(uint8_t*)0x7fff001fed1d = t235;
    *(uint8_t*)0x7fff001fed1c = t236;
    *(uint8_t*)0x7fff001fed1b = t237;
    *(uint8_t*)0x7fff001fed1a = t238;
    *(uint8_t*)0x7fff001fed19 = t239;
    *(uint64_t*)0x7fff001fed18 = v3786;

    // 0x180d8a520: mov qword ptr [rbp - 0x138], r13
    *(uint64_t*)0x7fff001fecf8 = v3799;

    // 0x180d8a52e: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v3812;

    // 0x180d8a53c: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v3825;

    // 0x180d8a54a: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v3838;

    // 0x180d8a551: mov qword ptr [r14 + r8], r12
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3519;

    // 0x180d8a5dd: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x180d8a600: mov qword ptr [r8 + rax], r11
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4060;

    // 0x180d8a615: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a632: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a691: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4238;

    // 0x180d8a6b4: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a6cd: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a724: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3936;

    // 0x180d8a73a: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a753: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a7c8: sub r14d, r11d
    *(bytes<0>*)<sym> = t240;

    // 0x180d8a7cb: add r14d, 0xe5881527
    *(bytes<0>*)<sym> = t241;

    // 0x180d8a7ea: mov dword ptr [r9 + r8], r11d
    *(uint32_t*)0x7fff001fed50 = 0x3e09a04e;

    // 0x180d8a801: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180d8a81c: cmp r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a87a: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a897: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a8c0: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4961;

    // 0x180d8a903: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5052;

    // 0x180d8a917: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v5073;

    // 0x180d8a962: mov qword ptr [r9 + r8], r12
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5155;

    // 0x180d8a96d: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180d8a97f: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a9af: mov word ptr [rcx + rax], r11w
    *(uint8_t*)0x19 = t242;
    *(uint8_t*)0x18 = t243;
    *(uint16_t*)0x18 = t244;

    // 0x180d8a9f4: cmp r15d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8aa10: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8aaae: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5603;

    // 0x180d8aad1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5646;

    // 0x180d8abc0: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5936;

    // 0x180d8ac17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4348835996fa851e;

    // 0x180d8ac57: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6124;

    // 0x180d8ace9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6303;

    // 0x180d8ad46: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x57dc14091c52df26;

    // 0x180d8ad5b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6431;

    // 0x180d8ad91: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6506;

    // 0x180d8ae86: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6788;

    // 0x180d8ae91: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v6805;

    // 0x180d8aedb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6896;

    // 0x180d8aeed: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6920;

    // 0x180d8af29: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v6612;

    // 0x180d8af33: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v6801;

    // 0x180d8afd7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7216;

    // 0x180d8afee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6fc086956ab50c5a;

    // 0x180d8aff4: mov dword ptr [rbp - 0x1c], ebx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180d8b03d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x34d2c7afb757ee83;

    // 0x180d8b045: mov dword ptr [rbp - 0x8c], edx
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180d8b084: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x0;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x0;
    *(uint64_t*)0xb8 = v7415;

    // 0x180d8b09e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x865166e3afec4094;

    // 0x180d8b11f: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v7481;

    // 0x180d8b126: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7630;

    // 0x180d8b261: movdqu xmmword ptr [r9 + r12], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x10;

    // 0x180d8b296: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v8054;

    // 0x180d8b29a: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t245;
    *(uint8_t*)0x7fff001feebe = t246;
    *(uint8_t*)0x7fff001feebd = t247;
    *(uint8_t*)0x7fff001feebc = t248;
    *(uint8_t*)0x7fff001feebb = t249;
    *(uint8_t*)0x7fff001feeba = t250;
    *(uint8_t*)0x7fff001feeb9 = t251;
    *(uint64_t*)0x7fff001feeb8 = v7831;

    // 0x180d8b29f: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t252;
    *(uint8_t*)0x7fff001feec6 = t253;
    *(uint8_t*)0x7fff001feec5 = t254;
    *(uint8_t*)0x7fff001feec4 = t255;
    *(uint8_t*)0x7fff001feec3 = t256;
    *(uint8_t*)0x7fff001feec2 = t257;
    *(uint8_t*)0x7fff001feec1 = t258;
    *(uint64_t*)0x7fff001feec0 = v7943;

    // 0x180d8b2cb: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v8142;

    // 0x180d8b2d3: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v8134;

    // 0x180d8b31d: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8262;

    // 0x180d8b349: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v8317;

    // 0x180d8b351: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8309;

    // 0x180d8b3bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8431;

    // 0x18089a287: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v8668;

    // 0x18089a2aa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8701;

    // 0x18089a2b9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8723;

    // 0x18089a2c0: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a3e7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf513dd8b9d795c02;

    // 0x18089a3fb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9102;

    // 0x18089a40e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x699a16335a4c3701;

    // 0x18089a414: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9145;

    // 0x18089a425: cmp r13, rax
    *(bytes<0>*)<sym> = 0x699a16335a4c3702;

    // 0x18089a44e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x54e6e5cce3e69551;

    // 0x18089a454: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9213;

    // 0x18089a467: cmp r10, rax
    *(bytes<0>*)<sym> = 0x54e6e5cce3e69552;

    // 0x18089a486: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9269;

    // 0x18089a4a2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t266;
    *(uint8_t*)0x7fff001fed96 = t267;
    *(uint8_t*)0x7fff001fed95 = t268;
    *(uint8_t*)0x7fff001fed94 = t269;
    *(uint8_t*)0x7fff001fed93 = t270;
    *(uint8_t*)0x7fff001fed92 = t271;
    *(uint8_t*)0x7fff001fed91 = t272;
    *(uint64_t*)0x7fff001fed90 = v9304;

    // 0x18089a4b0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9245;

    // 0x18089a4b7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9323;

    // 0x18089a4cb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9353;

    // 0x18089a4da: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9373;

    // 0x18089a4e1: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v8052;

    // 0x18089a512: cmp esi, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x18089a52c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9500;

    // 0x18089a530: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a56b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9604;

    // 0x18089a583: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v9632;

    // 0x18089a5ba: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v9697;

    // 0x18089a5c5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v9716;

    // 0x18089a5e1: cmp rax, rsi
    *(bytes<0>*)<sym> = v9735;

    // 0x18089a5f5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9771;

    // 0x18089a60e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9803;

    // 0x18089a61f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9836;

    // 0x18089a634: cmp rax, rsi
    *(bytes<0>*)<sym> = v9874;

    // 0x18089a644: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9906;

    // 0x18089a655: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9936;

    // 0x18089a666: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9969;

    // 0x18089a677: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0xbbeb065b;

    // 0x18089a68b: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a6a2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10044;

    // 0x18089a6b7: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a6cd: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a70c: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10219;

    // 0x18089a74b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10287;

    // 0x18089a768: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xec;
    *(uint64_t*)0x7fff001fed70 = v10319;

    // 0x18089a771: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a786: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a79f: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v10420;

    // 0x18089a7ba: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v10457;

    // 0x18089a7e1: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x55;
    *(uint8_t*)0x7fff001fede6 = 0x70;
    *(uint8_t*)0x7fff001fede5 = 0x2a;
    *(uint8_t*)0x7fff001fede4 = 0x7b;
    *(uint32_t*)0x7fff001fede4 = 0x55702a7b;

    // 0x18089a7e4: cmp rax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089a84f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t273;
    *(uint8_t*)0x7fff001fed7e = t274;
    *(uint8_t*)0x7fff001fed7d = t275;
    *(uint8_t*)0x7fff001fed7c = t276;
    *(uint8_t*)0x7fff001fed7b = t277;
    *(uint8_t*)0x7fff001fed7a = t278;
    *(uint8_t*)0x7fff001fed79 = t279;
    *(uint64_t*)0x7fff001fed78 = v10628;

    // 0x18089a88a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10690;

    // 0x18089a8c9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xa1;
    *(uint8_t*)0x7fff001fedae = 0x66;
    *(uint8_t*)0x7fff001fedad = 0x7c;
    *(uint8_t*)0x7fff001fedac = 0x6a;
    *(uint8_t*)0x7fff001fedab = 0xaa;
    *(uint8_t*)0x7fff001fedaa = 0x8f;
    *(uint8_t*)0x7fff001feda9 = 0x39;
    *(uint64_t*)0x7fff001feda8 = v9135;

    // 0x18089a8f1: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t280;
    *(uint8_t*)0x7fff001fecee = t281;
    *(uint8_t*)0x7fff001feced = t282;
    *(uint8_t*)0x7fff001fecec = t283;
    *(uint8_t*)0x7fff001feceb = t284;
    *(uint8_t*)0x7fff001fecea = t285;
    *(uint8_t*)0x7fff001fece9 = t286;
    *(uint64_t*)0x7fff001fece8 = v10804;

    // 0x18089a90b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf9b14b2aa7016612;

    // 0x18089a911: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10842;

    // 0x18089a93b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t287;
    *(uint8_t*)0x7fff001fecde = t288;
    *(uint8_t*)0x7fff001fecdd = t289;
    *(uint8_t*)0x7fff001fecdc = t290;
    *(uint8_t*)0x7fff001fecdb = t291;
    *(uint8_t*)0x7fff001fecda = t292;
    *(uint8_t*)0x7fff001fecd9 = t293;
    *(uint64_t*)0x7fff001fecd8 = v10909;

    // 0x18089a95a: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9170;

    // 0x18089a97a: mov r15d, r11d
    *(bytes<0>*)<sym> = t294;

    // 0x18089a97d: and r15d, esi
    *(bytes<0>*)<sym> = t295;

    // 0x18089a980: lea r8d, [r11 + 0x10]
    *(bytes<0>*)<sym> = t296;

    // 0x18089a984: and r8d, esi
    *(bytes<0>*)<sym> = t297;

    // 0x18089a98e: mov r13d, r12d
    *(bytes<0>*)<sym> = t298;

    // 0x18089a991: and r13d, esi
    *(bytes<0>*)<sym> = t299;

    // 0x18089a994: cmp r8d, r15d
    *(bytes<0>*)<sym> = t300;

    // 0x18089a997: adc r12d, 0
    *(bytes<0>*)<sym> = t301;

    // 0x18089a99b: and esi, r12d
    *(bytes<0>*)<sym> = t302;

    // 0x18089a9a5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t303;
    *(uint8_t*)0x7fff001fedbe = t304;
    *(uint8_t*)0x7fff001fedbd = t305;
    *(uint8_t*)0x7fff001fedbc = t306;
    *(uint8_t*)0x7fff001fedbb = t307;
    *(uint8_t*)0x7fff001fedba = t308;
    *(uint8_t*)0x7fff001fedb9 = t309;
    *(uint64_t*)0x7fff001fedb8 = v10584;

    // 0x18089a9b0: cmp esi, r13d
    *(bytes<0>*)<sym> = t310;

    // 0x18089a9c5: movzx esi, r15w
    *(bytes<0>*)<sym> = t311;
    *(bytes<0>*)<sym> = t312;

    // 0x18089a9d0: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t313;
    *(uint8_t*)0x7fff001fecb6 = t314;
    *(uint8_t*)0x7fff001fecb5 = t315;
    *(uint8_t*)0x7fff001fecb4 = t316;
    *(uint8_t*)0x7fff001fecb3 = t317;
    *(uint8_t*)0x7fff001fecb2 = t318;
    *(uint8_t*)0x7fff001fecb1 = t319;
    *(uint64_t*)0x7fff001fecb0 = v11128;

    // 0x18089a9dd: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t320;
    *(uint8_t*)0x7fff001fee16 = t321;
    *(uint8_t*)0x7fff001fee15 = t322;
    *(uint8_t*)0x7fff001fee14 = t323;
    *(uint8_t*)0x7fff001fee13 = t324;
    *(uint8_t*)0x7fff001fee12 = t325;
    *(uint8_t*)0x7fff001fee11 = t326;
    *(uint64_t*)0x7fff001fee10 = v11148;

    // 0x18089a9e4: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t327;
    *(uint8_t*)0x7fff001fecae = t328;
    *(uint8_t*)0x7fff001fecad = t329;
    *(uint8_t*)0x7fff001fecac = t330;
    *(uint8_t*)0x7fff001fecab = t331;
    *(uint8_t*)0x7fff001fecaa = t332;
    *(uint8_t*)0x7fff001feca9 = t333;
    *(uint64_t*)0x7fff001feca8 = v11167;

    // 0x18089a9fc: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t334;
    *(uint8_t*)0x7fff001fecf6 = t335;
    *(uint8_t*)0x7fff001fecf5 = t336;
    *(uint8_t*)0x7fff001fecf4 = t337;
    *(uint8_t*)0x7fff001fecf3 = t338;
    *(uint8_t*)0x7fff001fecf2 = t339;
    *(uint8_t*)0x7fff001fecf1 = t340;
    *(uint64_t*)0x7fff001fecf0 = v11210;

    // 0x18089aa06: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t341;
    *(uint8_t*)0x7fff001fecfe = t342;
    *(uint8_t*)0x7fff001fecfd = t343;
    *(uint8_t*)0x7fff001fecfc = t344;
    *(uint8_t*)0x7fff001fecfb = t345;
    *(uint8_t*)0x7fff001fecfa = t346;
    *(uint8_t*)0x7fff001fecf9 = t347;
    *(uint64_t*)0x7fff001fecf8 = v11229;

    // 0x18089aa10: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x35;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0x26;
    *(uint8_t*)0x7fff001fedb4 = 0xb3;
    *(uint8_t*)0x7fff001fedb3 = 0xd7;
    *(uint8_t*)0x7fff001fedb2 = 0xa1;
    *(uint8_t*)0x7fff001fedb1 = 0xd3;
    *(uint64_t*)0x7fff001fedb0 = v11248;

    // 0x18089aa18: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t348;
    *(uint8_t*)0x7fff001fecce = t349;
    *(uint8_t*)0x7fff001feccd = t350;
    *(uint8_t*)0x7fff001feccc = t351;
    *(uint8_t*)0x7fff001feccb = t352;
    *(uint8_t*)0x7fff001fecca = t353;
    *(uint8_t*)0x7fff001fecc9 = t354;
    *(uint64_t*)0x7fff001fecc8 = v11261;

    // 0x18089aa26: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t355;
    *(uint8_t*)0x7fff001fecc6 = t356;
    *(uint8_t*)0x7fff001fecc5 = t357;
    *(uint8_t*)0x7fff001fecc4 = t358;
    *(uint8_t*)0x7fff001fecc3 = t359;
    *(uint8_t*)0x7fff001fecc2 = t360;
    *(uint8_t*)0x7fff001fecc1 = t361;
    *(uint64_t*)0x7fff001fecc0 = v11274;

    // 0x18089aa34: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t362;
    *(uint8_t*)0x7fff001fecbe = t363;
    *(uint8_t*)0x7fff001fecbd = t364;
    *(uint8_t*)0x7fff001fecbc = t365;
    *(uint8_t*)0x7fff001fecbb = t366;
    *(uint8_t*)0x7fff001fecba = t367;
    *(uint8_t*)0x7fff001fecb9 = t368;
    *(uint64_t*)0x7fff001fecb8 = v11287;

    // 0x18089aa42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t369;
    *(uint8_t*)0x7fff001fecd6 = t370;
    *(uint8_t*)0x7fff001fecd5 = t371;
    *(uint8_t*)0x7fff001fecd4 = t372;
    *(uint8_t*)0x7fff001fecd3 = t373;
    *(uint8_t*)0x7fff001fecd2 = t374;
    *(uint8_t*)0x7fff001fecd1 = t375;
    *(uint64_t*)0x7fff001fecd0 = v11300;

    // 0x18089aa50: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11313;

    // 0x18089aa5b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11326;

    // 0x18089aa66: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11339;

    // 0x18089aa74: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11352;

    // 0x18089aa90: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec87 = t376;
    *(uint8_t*)0x7fff001fec86 = t377;
    *(uint8_t*)0x7fff001fec85 = t378;
    *(uint8_t*)0x7fff001fec84 = t379;
    *(uint8_t*)0x7fff001fec83 = t380;
    *(uint8_t*)0x7fff001fec82 = t381;
    *(uint8_t*)0x7fff001fec81 = t382;
    *(uint64_t*)0x7fff001fec80 = v11367;

    // 0x18089abcb: mov qword ptr [rsi + rdi], rcx
    *(uint64_t*)0x7fff001fec80 = v11713;

    // 0x18089abe3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x40e5647bba3b0ed7;

    // 0x18089abf4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11762;

    // 0x18089ac80: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11923;

    // 0x18089aca4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x30ca49dd7784f069;

    // 0x18089acad: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18089acf7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6c9ab4d998475ee3;

    // 0x18089ad01: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18089ad5a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfcbc5af76dd3ac83;

    // 0x18089ad66: mov dword ptr [rbp - 0xc], esi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x18089ad74: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12201;

    // 0x18089ae48: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12374;

    // 0x18089ae4f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12482;

    // 0x18089ae69: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf13d6dce84bbadaa;

    // 0x18089ae7f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12531;

    // 0x18089aeb5: mov dword ptr [rax + r8], ecx
    *(uint32_t*)0x7fff001fec80 = 0xbbeb065b;

    // 0x18089aece: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fec80 = v12601;

    // 0x18089aee6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd4b34dee6f049d6f;

    // 0x18089af3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1811551479fbebb7;

    // 0x18089af40: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18089af7c: mov word ptr [rdx + rcx], ax
    *(uint16_t*)0x7fff001fec80 = 0x2a7b;

    // 0x18089af95: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v12815;

    // 0x18089afac: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x4a;
    *(uint8_t*)0x7fff001fed9e = 0xe7;
    *(uint8_t*)0x7fff001fed9d = 0x1d;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0x74;
    *(uint8_t*)0x7fff001fed9a = 0x8b;
    *(uint8_t*)0x7fff001fed99 = 0x7;
    *(uint64_t*)0x7fff001fed98 = v12499;

    // 0x18089afeb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xaa;
    *(uint8_t*)0x7fff001fed7a = 0x8f;
    *(uint8_t*)0x7fff001fed79 = 0x39;
    *(uint64_t*)0x7fff001fed78 = v12917;

    // 0x18089b03e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13023;

    // 0x18089b06a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13076;

    // 0x18089b07f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x97f44621e78d01be;

    // 0x18089b082: movsd xmm0, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t383;

    // 0x18089b08a: movsd xmm1, qword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t384;

    // 0x18089b092: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t385;

    // 0x18089b0da: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff18f = t341;
    *(uint8_t*)0x7fff001ff18e = t342;
    *(uint8_t*)0x7fff001ff18d = t343;
    *(uint8_t*)0x7fff001ff18c = t344;
    *(uint8_t*)0x7fff001ff18b = t345;
    *(uint8_t*)0x7fff001ff18a = t346;
    *(uint8_t*)0x7fff001ff189 = t347;
    *(uint8_t*)0x7fff001ff188 = t386;
    *(uint8_t*)0x7fff001ff187 = t334;
    *(uint8_t*)0x7fff001ff186 = t335;
    *(uint8_t*)0x7fff001ff185 = t336;
    *(uint8_t*)0x7fff001ff184 = t337;
    *(uint8_t*)0x7fff001ff183 = t338;
    *(uint8_t*)0x7fff001ff182 = t339;
    *(uint8_t*)0x7fff001ff181 = t340;
    *(uint128_t*)0x7fff001ff180 = v13116;

    // 0x18089b0f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x652c8d8b8e18e6bd;

    // 0x18089b0fd: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18089b110: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12889;

    // 0x18089b153: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcc103cd2c4393d64;

    // 0x18089b1d0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x83;
    *(uint8_t*)0x7fff001fed5e = 0x34;
    *(uint8_t*)0x7fff001fed5d = 0x2e;
    *(uint8_t*)0x7fff001fed5c = 0x23;
    *(uint8_t*)0x7fff001fed5b = 0x70;
    *(uint8_t*)0x7fff001fed5a = 0x69;
    *(uint8_t*)0x7fff001fed59 = 0xc5;
    *(uint64_t*)0x7fff001fed58 = v13489;

    // 0x18089b1f0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13524;

    // 0x18089b228: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0x83;
    *(uint8_t*)0x7fff001fee46 = 0x34;
    *(uint8_t*)0x7fff001fee45 = 0x2e;
    *(uint8_t*)0x7fff001fee44 = 0x23;
    *(uint8_t*)0x7fff001fee43 = 0x70;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v13497;

    // 0x18089b22b: mov qword ptr [rcx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t387;
    *(uint8_t*)0x7fff001feebe = t388;
    *(uint8_t*)0x7fff001feebd = t389;
    *(uint8_t*)0x7fff001feebc = t390;
    *(uint8_t*)0x7fff001feebb = t391;
    *(uint8_t*)0x7fff001feeba = t392;
    *(uint8_t*)0x7fff001feeb9 = t393;
    *(uint64_t*)0x7fff001feeb8 = v13584;

    // 0x18089b300: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13487;

    // 0x18089b318: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t394;
    *(uint8_t*)0x7fff001feda6 = t395;
    *(uint8_t*)0x7fff001feda5 = t396;
    *(uint8_t*)0x7fff001feda4 = t397;
    *(uint8_t*)0x7fff001feda3 = t398;
    *(uint8_t*)0x7fff001feda2 = t399;
    *(uint8_t*)0x7fff001feda1 = t400;
    *(uint64_t*)0x7fff001feda0 = v13880;

    // 0x18089b348: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0xff;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xff;
    *(uint64_t*)0x7fff001fedf0 = v13948;

    // 0x18089b35a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v13971;

    // 0x18089b3c5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v14093;

    // 0x18089b3d6: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13783;

    // 0x18089b436: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t408;
    *(uint8_t*)0x7fff001feee6 = t409;
    *(uint8_t*)0x7fff001feee5 = t410;
    *(uint8_t*)0x7fff001feee4 = t411;
    *(uint8_t*)0x7fff001feee3 = t412;
    *(uint8_t*)0x7fff001feee2 = t413;
    *(uint8_t*)0x7fff001feee1 = t414;
    *(uint64_t*)0x7fff001feee0 = v14236;

    // 0x18089b444: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t415;
    *(uint8_t*)0x7fff001feefe = t416;
    *(uint8_t*)0x7fff001feefd = t417;
    *(uint8_t*)0x7fff001feefc = t418;
    *(uint8_t*)0x7fff001feefb = t419;
    *(uint8_t*)0x7fff001feefa = t420;
    *(uint8_t*)0x7fff001feef9 = t421;
    *(uint64_t*)0x7fff001feef8 = v13936;

    // 0x18089b45e: mov qword ptr [r13 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t422;
    *(uint8_t*)0x7fff001fef8e = t423;
    *(uint8_t*)0x7fff001fef8d = t424;
    *(uint8_t*)0x7fff001fef8c = t425;
    *(uint8_t*)0x7fff001fef8b = t426;
    *(uint8_t*)0x7fff001fef8a = t427;
    *(uint8_t*)0x7fff001fef89 = t428;
    *(uint64_t*)0x7fff001fef88 = v14302;

    // 0x18089b4df: mov qword ptr [r13 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t429;
    *(uint8_t*)0x7fff001fef86 = t430;
    *(uint8_t*)0x7fff001fef85 = t431;
    *(uint8_t*)0x7fff001fef84 = t432;
    *(uint8_t*)0x7fff001fef83 = t433;
    *(uint8_t*)0x7fff001fef82 = t434;
    *(uint8_t*)0x7fff001fef81 = t435;
    *(uint64_t*)0x7fff001fef80 = v14294;

    // 0x18089b509: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14369;

    // 0x18089b510: mov qword ptr [r13 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t436;
    *(uint8_t*)0x7fff001fefce = t437;
    *(uint8_t*)0x7fff001fefcd = t438;
    *(uint8_t*)0x7fff001fefcc = t439;
    *(uint8_t*)0x7fff001fefcb = t440;
    *(uint8_t*)0x7fff001fefca = t441;
    *(uint8_t*)0x7fff001fefc9 = t442;
    *(uint64_t*)0x7fff001fefc8 = v14555;

    // 0x18089b517: mov qword ptr [r13 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t443;
    *(uint8_t*)0x7fff001fefc6 = t444;
    *(uint8_t*)0x7fff001fefc5 = t445;
    *(uint8_t*)0x7fff001fefc4 = t446;
    *(uint8_t*)0x7fff001fefc3 = t447;
    *(uint8_t*)0x7fff001fefc2 = t448;
    *(uint8_t*)0x7fff001fefc1 = t449;
    *(uint64_t*)0x7fff001fefc0 = v14547;

    // 0x18089b52c: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14600;

    // 0x18039fda3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x18039fda8;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t450;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t451;

    // 0x18039fdb0: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x18039fdb5;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t452;
    *(uint8_t*)0x7fff001feff6 = t453;
    *(uint8_t*)0x7fff001feff5 = t454;
    *(uint8_t*)0x7fff001feff4 = t455;
    *(uint8_t*)0x7fff001feff3 = t456;
    *(uint8_t*)0x7fff001feff2 = t457;
    *(uint8_t*)0x7fff001feff1 = t458;
    *(uint64_t*)0x7fff001feff0 = v14879;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t459;
    *(uint8_t*)0x7fff001fefee = t460;
    *(uint8_t*)0x7fff001fefed = t461;
    *(uint8_t*)0x7fff001fefec = t462;
    *(uint8_t*)0x7fff001fefeb = t463;
    *(uint8_t*)0x7fff001fefea = t464;
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint64_t*)0x7fff001fefe8 = v14883;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14893;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t466;
    *(uint8_t*)0x7fff001fefde = t467;
    *(uint8_t*)0x7fff001fefdd = t468;
    *(uint8_t*)0x7fff001fefdc = t469;
    *(uint8_t*)0x7fff001fefdb = t470;
    *(uint8_t*)0x7fff001fefda = t471;
    *(uint8_t*)0x7fff001fefd9 = t472;
    *(uint64_t*)0x7fff001fefd8 = v14899;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t473;
    *(uint8_t*)0x7fff001fefd6 = t474;
    *(uint8_t*)0x7fff001fefd5 = t475;
    *(uint8_t*)0x7fff001fefd4 = t476;
    *(uint8_t*)0x7fff001fefd3 = t477;
    *(uint8_t*)0x7fff001fefd2 = t478;
    *(uint8_t*)0x7fff001fefd1 = t479;
    *(uint64_t*)0x7fff001fefd0 = v14857;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t480;
    *(uint8_t*)0x7fff001fefce = t481;
    *(uint8_t*)0x7fff001fefcd = t482;
    *(uint8_t*)0x7fff001fefcc = t483;
    *(uint8_t*)0x7fff001fefcb = t484;
    *(uint8_t*)0x7fff001fefca = t485;
    *(uint8_t*)0x7fff001fefc9 = t486;
    *(uint64_t*)0x7fff001fefc8 = v14891;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
