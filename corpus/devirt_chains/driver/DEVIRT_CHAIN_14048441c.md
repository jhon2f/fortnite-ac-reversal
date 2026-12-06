# Devirtualized pseudocode — chain driver_14048441c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048441c` |
| seed | `0x6bd35a132b0decf5` |
| insns_emulated | `4000` |
| expected_insns | `1041` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142a38701` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3512 |
| raw mem_writes | 4227 |
| stmts after lifting | 7739 |
| constant-only writes before fold | 5331 |
| constant-only writes after fold  | 5331 |
| byte-stores coalesced | 474 |
| stmts killed by DCE | 3993 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb94fff039a514ed2
   rcx = 0xcf27ccab0dca3e45
   rdx = 0x57d452ce45ab4268
   r12 = 0x140003dc3
   r13 = 0xefc3249d3f6a6f35
   rsp = 0x7fff001fea00
   rip = 0x142a38704
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v4499 - v4501)
    t3 = (v7429 - v7431)
    t4 = (v7441 + v7431)
    t5 = (v7464 - v7466)
    t6 = (v7466 + v7485)
    t7 = (v7491 - v7485)
    t8 = (v7468 - v7485)
    t9 = (v7499 + v7525)
   t10 = (v7515 - v7525)
   t11 = (v7570 - v7572)
   t12 = (v7582 + v7572)
   t13 = concat(extract<63:8>(v7949), 0x0)
   t14 = -(v12499)
   t15 = (v12519 + v12503)
   t16 = (v12471 - v12757)
   t17 = (v12767 + v12757)
   t18 = zext<?>(v14206)
   t19 = zext<?>(v14283)
   t20 = zext<?>(v14398)
   t21 = zext<?>(v14665)
   t22 = zext<?>(v14780)
   t23 = zext<?>(v14895)
   t24 = (v16853 - v16855)
   t25 = (v16857 + v16846)
   t26 = (v16873 + v16865)
   t27 = (v17029 - v17031)
   t28 = (v17033 + v17022)
   t29 = (v17049 + v17041)
   t30 = (v17627 & v17623)
   t31 = (v17636 >> 0x24)
   t32 = (v17625 + v17645)
   t33 = (v17647 & v17623)
   t34 = zext<?>(v17664)
   t35 = zext<?>(v17667)
   t36 = (v17668 << 0x24)
   t37 = (v17676 | v17649)
   t38 = (v17701 - v17683)
   t39 = (0x14e + v17625)
   t40 = (v17715 & v17623)
   t41 = zext<?>(v17732)
   t42 = zext<?>(v17735)
   t43 = (v17736 << 0x24)
   t44 = (v17765 | v17717)
   t45 = (v17781 - v17772)
   t46 = (v17625 + v17795)
   t47 = (v17797 & v17623)
   t48 = zext<?>(v17820)
   t49 = (v17821 << 0x24)
   t50 = (v17829 | v17805)
   t51 = (v17779 - v17836)
   t52 = (v17870 ^ v17866)
   t53 = (v17872 * v17866)
   t54 = (v17883 >> 0x3c)
   t55 = (v17892 >> 0x20)
   t56 = (v17894 >> (zext<64>(extract<7:0>(v17885)) & 0x3f))
   t57 = (v17910 ^ v17908)
   t58 = (v17912 * v17908)
   t59 = (v17923 >> 0x3c)
   t60 = (v17932 >> 0x20)
   t61 = (v17934 >> (zext<64>(extract<7:0>(v17925)) & 0x3f))
   t62 = (v17901 ^ v17879)
   t63 = (v17948 * v17866)
   t64 = (v17941 ^ v17919)
   t65 = (v17959 * v17908)
   t66 = (v17972 ^ v17970)
   t67 = (v17974 * v17970)
   t68 = (v17985 >> 0x3c)
   t69 = (v17994 >> 0x20)
   t70 = (v17996 >> (zext<64>(extract<7:0>(v17987)) & 0x3f))
   t71 = (v18003 ^ v17981)
   t72 = (v18010 * v17970)
   t73 = (v18017 ^ v17955)
   t74 = (v18030 ^ v18028)
   t75 = (v18032 * v18028)
   t76 = (v18043 >> 0x3c)
   t77 = (v18052 >> 0x20)
   t78 = (v18054 >> (zext<64>(extract<7:0>(v18045)) & 0x3f))
   t79 = (v18068 ^ v18021)
   t80 = (v18061 ^ v18039)
   t81 = (v18077 * v18028)
   t82 = (v18084 ^ v17955)
   t83 = (v18095 ^ v18088)
   t84 = (v17966 ^ v17955)
   t85 = (v18122 + v18104)
   t86 = (v18097 | v18070)
   t87 = concat(0x0, ((v18144 == 1) ? 0x1 : 0x0))
   t88 = (v17868 ^ v18148)
   t89 = (v18150 * v18148)
   t90 = (v18161 >> 0x3c)
   t91 = (v18170 >> 0x20)
   t92 = (v18172 >> (zext<64>(extract<7:0>(v18163)) & 0x3f))
   t93 = (v18179 ^ v18157)
   t94 = (v18186 * v18148)
   t95 = (v18193 ^ v17955)
   t96 = concat(0x0, ((v18219 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v18280)
   t98 = (v18124 * v18281)
   t99 = (v18387 - v18361)
  t100 = (v18681 - v18688)
  t101 = (v18704 + v18696)
  t102 = (v18761 - v18738)
  t103 = (v19566 - v19558)
  t104 = (v19968 - v19975)
  t105 = (v20001 + v19993)
  t106 = (v20106 - v19975)
  t107 = (v20140 + v20132)
  t108 = (v20150 + v15191)
  t109 = (v21136 + v21134)
  t110 = (v21138 + 0x649af)
  t111 = (v21365 * v21314)
  t112 = (v21378 + v21372)
  t113 = (v22401 + v18104)
  t114 = (v22403 * v22411)
  t115 = (v22417 - v22413)
  t116 = (v22441 - v22433)
  t117 = (v22455 - v22433)
  t118 = (v22479 - v22433)
  t119 = (v22507 + v22505)
  t120 = (v22433 + v15191)
  t121 = (v22541 + v22533)
  t122 = (v22576 * v22411)
  t123 = (v22582 * v22411)
  t124 = (v22588 + v22584)
  t125 = (v22610 + v22602)
  t126 = (v22632 + v22624)
  t127 = (v22654 + v22646)
  t128 = (v22678 + v22668)
  t129 = (v22700 + v22692)
  t130 = (v22578 + v15401)
  t131 = (v22770 + v22762)
  t132 = (v22772 + v21146)
  t133 = concat(0x0, (((~(v22838) & ~(v22842)) == 1) ? 0x1 : 0x0))
  t134 = (v22850 * v22823)
  t135 = (v22852 - v22867)
  t136 = (v22877 ^ v22825)
  t137 = (v22886 + v22879)
  t138 = (v22888 + v22869)
  t139 = (v22896 * v22846)
  t140 = (v22919 ^ v22825)
  t141 = (v22928 + v22921)
  t142 = (v22930 + v22869)
  t143 = (v22938 * v22846)
  t144 = (v22961 ^ v22825)
  t145 = concat(0x0, (((~(v22995) & ~(v22999)) == 1) ? 0x1 : 0x0))
  t146 = (v23025 - v22823)
  t147 = (v23027 - v22963)
  t148 = (v23054 + v23046)
  t149 = (v23056 * v23012)
  t150 = (v22848 * v22823)
  t151 = (v23096 ^ v22825)
  t152 = (v23068 + v23098)
  t153 = (v23105 - v22963)
  t154 = (v23107 - v23064)
  t155 = (v23123 + v23115)
  t156 = (v22963 + v23072)
  t157 = (v23133 + v23064)
  t158 = (v23125 * v22846)
  t159 = (v23141 + v23149)
  t160 = (v23823 ^ v23825)
  t161 = (v23827 - v23816)
  t162 = (v23853 + v23834)
  t163 = (v23855 * v23878)
  t164 = (v23880 + v23816)
  t165 = (v23905 ^ v23825)
  t166 = (v23914 - v23907)
  t167 = (v23924 + v23916)
  t168 = (v23934 ^ v23825)
  t169 = (v23954 - v23956)
  t170 = (v23958 + v23936)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2050)
  t179 = extract<55:48>(v2050)
  t180 = extract<47:40>(v2050)
  t181 = extract<39:32>(v2050)
  t182 = extract<31:24>(v2050)
  t183 = extract<23:16>(v2050)
  t184 = extract<15:8>(v2050)
  t185 = extract<63:56>(v2054)
  t186 = extract<55:48>(v2054)
  t187 = extract<47:40>(v2054)
  t188 = extract<39:32>(v2054)
  t189 = extract<31:24>(v2054)
  t190 = extract<23:16>(v2054)
  t191 = extract<15:8>(v2054)
  t192 = extract<63:56>(v2058)
  t193 = extract<55:48>(v2058)
  t194 = extract<47:40>(v2058)
  t195 = extract<39:32>(v2058)
  t196 = extract<31:24>(v2058)
  t197 = extract<23:16>(v2058)
  t198 = extract<15:8>(v2058)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2053)
  t214 = extract<55:48>(v2053)
  t215 = extract<47:40>(v2053)
  t216 = extract<39:32>(v2053)
  t217 = extract<31:24>(v2053)
  t218 = extract<23:16>(v2053)
  t219 = extract<15:8>(v2053)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = extract<63:56>(v2403)
  t235 = extract<55:48>(v2403)
  t236 = extract<47:40>(v2403)
  t237 = extract<39:32>(v2403)
  t238 = extract<31:24>(v2403)
  t239 = extract<23:16>(v2403)
  t240 = extract<15:8>(v2403)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2049)
  t249 = extract<55:48>(v2049)
  t250 = extract<47:40>(v2049)
  t251 = extract<39:32>(v2049)
  t252 = extract<31:24>(v2049)
  t253 = extract<23:16>(v2049)
  t254 = extract<15:8>(v2049)
  t255 = extract<63:56>(v2974)
  t256 = extract<55:48>(v2974)
  t257 = extract<47:40>(v2974)
  t258 = extract<39:32>(v2974)
  t259 = extract<31:24>(v2974)
  t260 = extract<23:16>(v2974)
  t261 = extract<15:8>(v2974)
  t262 = extract<63:56>(v2987)
  t263 = extract<55:48>(v2987)
  t264 = extract<47:40>(v2987)
  t265 = extract<39:32>(v2987)
  t266 = extract<31:24>(v2987)
  t267 = extract<23:16>(v2987)
  t268 = extract<15:8>(v2987)
  t269 = extract<63:56>(v3013)
  t270 = extract<55:48>(v3013)
  t271 = extract<47:40>(v3013)
  t272 = extract<39:32>(v3013)
  t273 = extract<31:24>(v3013)
  t274 = extract<23:16>(v3013)
  t275 = extract<15:8>(v3013)
  t276 = extract<63:56>(v3026)
  t277 = extract<55:48>(v3026)
  t278 = extract<47:40>(v3026)
  t279 = extract<39:32>(v3026)
  t280 = extract<31:24>(v3026)
  t281 = extract<23:16>(v3026)
  t282 = extract<15:8>(v3026)
  t283 = extract<63:56>(v3052)
  t284 = extract<55:48>(v3052)
  t285 = extract<47:40>(v3052)
  t286 = extract<39:32>(v3052)
  t287 = extract<31:24>(v3052)
  t288 = extract<23:16>(v3052)
  t289 = extract<15:8>(v3052)
  t290 = extract<63:56>(v3078)
  t291 = extract<55:48>(v3078)
  t292 = extract<47:40>(v3078)
  t293 = extract<39:32>(v3078)
  t294 = extract<31:24>(v3078)
  t295 = extract<23:16>(v3078)
  t296 = extract<15:8>(v3078)
  t297 = extract<63:56>(v3091)
  t298 = extract<55:48>(v3091)
  t299 = extract<47:40>(v3091)
  t300 = extract<39:32>(v3091)
  t301 = extract<31:24>(v3091)
  t302 = extract<23:16>(v3091)
  t303 = extract<15:8>(v3091)
  t304 = extract<63:56>(v3104)
  t305 = extract<55:48>(v3104)
  t306 = extract<47:40>(v3104)
  t307 = extract<39:32>(v3104)
  t308 = extract<31:24>(v3104)
  t309 = extract<23:16>(v3104)
  t310 = extract<15:8>(v3104)
  t311 = extract<63:56>(v3117)
  t312 = extract<55:48>(v3117)
  t313 = extract<47:40>(v3117)
  t314 = extract<39:32>(v3117)
  t315 = extract<31:24>(v3117)
  t316 = extract<23:16>(v3117)
  t317 = extract<15:8>(v3117)
  t318 = extract<63:56>(v3130)
  t319 = extract<55:48>(v3130)
  t320 = extract<47:40>(v3130)
  t321 = extract<39:32>(v3130)
  t322 = extract<31:24>(v3130)
  t323 = extract<23:16>(v3130)
  t324 = extract<15:8>(v3130)
  t325 = extract<63:56>(v3143)
  t326 = extract<55:48>(v3143)
  t327 = extract<47:40>(v3143)
  t328 = extract<39:32>(v3143)
  t329 = extract<31:24>(v3143)
  t330 = extract<23:16>(v3143)
  t331 = extract<15:8>(v3143)
  t332 = extract<7:0>(v4264)
  t333 = extract<63:56>(v4270)
  t334 = extract<55:48>(v4270)
  t335 = extract<47:40>(v4270)
  t336 = extract<39:32>(v4270)
  t337 = extract<31:24>(v4270)
  t338 = extract<23:16>(v4270)
  t339 = extract<15:8>(v4270)
  t340 = extract<63:56>(v7048)
  t341 = extract<55:48>(v7048)
  t342 = extract<47:40>(v7048)
  t343 = extract<39:32>(v7048)
  t344 = extract<31:24>(v7048)
  t345 = extract<23:16>(v7048)
  t346 = extract<15:8>(v7048)
  t347 = extract<63:56>(v7083)
  t348 = extract<55:48>(v7083)
  t349 = extract<47:40>(v7083)
  t350 = extract<39:32>(v7083)
  t351 = extract<31:24>(v7083)
  t352 = extract<23:16>(v7083)
  t353 = extract<15:8>(v7083)
  t354 = extract<63:56>(v7373)
  t355 = extract<55:48>(v7373)
  t356 = extract<47:40>(v7373)
  t357 = extract<39:32>(v7373)
  t358 = extract<31:24>(v7373)
  t359 = extract<23:16>(v7373)
  t360 = extract<15:8>(v7373)
  t361 = extract<63:56>(v7445)
  t362 = extract<55:48>(v7445)
  t363 = extract<47:40>(v7445)
  t364 = extract<39:32>(v7445)
  t365 = extract<31:24>(v7445)
  t366 = extract<23:16>(v7445)
  t367 = extract<15:8>(v7445)
  t368 = extract<63:56>(v7551)
  t369 = extract<55:48>(v7551)
  t370 = extract<47:40>(v7551)
  t371 = extract<39:32>(v7551)
  t372 = extract<31:24>(v7551)
  t373 = extract<23:16>(v7551)
  t374 = extract<15:8>(v7551)
  t375 = extract<63:56>(v7586)
  t376 = extract<55:48>(v7586)
  t377 = extract<47:40>(v7586)
  t378 = extract<39:32>(v7586)
  t379 = extract<31:24>(v7586)
  t380 = extract<23:16>(v7586)
  t381 = extract<15:8>(v7586)
  t382 = extract<63:56>(v7927)
  t383 = extract<55:48>(v7927)
  t384 = extract<47:40>(v7927)
  t385 = extract<39:32>(v7927)
  t386 = extract<31:24>(v7927)
  t387 = extract<23:16>(v7927)
  t388 = extract<15:8>(v7927)
  t389 = extract<63:56>(v7935)
  t390 = extract<55:48>(v7935)
  t391 = extract<47:40>(v7935)
  t392 = extract<39:32>(v7935)
  t393 = extract<31:24>(v7935)
  t394 = extract<23:16>(v7935)
  t395 = extract<15:8>(v7935)
  t396 = extract<63:56>(v7965)
  t397 = extract<55:48>(v7965)
  t398 = extract<47:40>(v7965)
  t399 = extract<39:32>(v7965)
  t400 = extract<31:24>(v7965)
  t401 = extract<23:16>(v7965)
  t402 = extract<15:8>(v7965)
  t403 = extract<63:56>(v7949)
  t404 = extract<55:48>(v7949)
  t405 = extract<47:40>(v7949)
  t406 = extract<39:32>(v7949)
  t407 = extract<31:24>(v7949)
  t408 = extract<23:16>(v7949)
  t409 = extract<15:8>(v7949)
  t410 = extract<63:56>(v7957)
  t411 = extract<55:48>(v7957)
  t412 = extract<47:40>(v7957)
  t413 = extract<39:32>(v7957)
  t414 = extract<31:24>(v7957)
  t415 = extract<23:16>(v7957)
  t416 = extract<15:8>(v7957)
  t417 = extract<63:56>(v8337)
  t418 = extract<55:48>(v8337)
  t419 = extract<47:40>(v8337)
  t420 = extract<39:32>(v8337)
  t421 = extract<31:24>(v8337)
  t422 = extract<23:16>(v8337)
  t423 = extract<15:8>(v8337)
  t424 = extract<63:56>(v7967)
  t425 = extract<55:48>(v7967)
  t426 = extract<47:40>(v7967)
  t427 = extract<39:32>(v7967)
  t428 = extract<31:24>(v7967)
  t429 = extract<23:16>(v7967)
  t430 = extract<15:8>(v7967)
  t431 = extract<63:56>(v10457)
  t432 = extract<55:48>(v10457)
  t433 = extract<47:40>(v10457)
  t434 = extract<39:32>(v10457)
  t435 = extract<31:24>(v10457)
  t436 = extract<23:16>(v10457)
  t437 = extract<15:8>(v10457)
  t438 = extract<63:56>(v11008)
  t439 = extract<55:48>(v11008)
  t440 = extract<47:40>(v11008)
  t441 = extract<39:32>(v11008)
  t442 = extract<31:24>(v11008)
  t443 = extract<23:16>(v11008)
  t444 = extract<15:8>(v11008)
  t445 = extract<63:56>(v12107)
  t446 = extract<55:48>(v12107)
  t447 = extract<47:40>(v12107)
  t448 = extract<39:32>(v12107)
  t449 = extract<31:24>(v12107)
  t450 = extract<23:16>(v12107)
  t451 = extract<15:8>(v12107)
  t452 = extract<63:56>(v12523)
  t453 = extract<55:48>(v12523)
  t454 = extract<47:40>(v12523)
  t455 = extract<39:32>(v12523)
  t456 = extract<31:24>(v12523)
  t457 = extract<23:16>(v12523)
  t458 = extract<15:8>(v12523)
  t459 = extract<63:56>(v12542)
  t460 = extract<55:48>(v12542)
  t461 = extract<47:40>(v12542)
  t462 = extract<39:32>(v12542)
  t463 = extract<31:24>(v12542)
  t464 = extract<23:16>(v12542)
  t465 = extract<15:8>(v12542)
  t466 = extract<63:56>(v12610)
  t467 = extract<55:48>(v12610)
  t468 = extract<47:40>(v12610)
  t469 = extract<39:32>(v12610)
  t470 = extract<31:24>(v12610)
  t471 = extract<23:16>(v12610)
  t472 = extract<15:8>(v12610)
  t473 = extract<63:56>(v12826)
  t474 = extract<55:48>(v12826)
  t475 = extract<47:40>(v12826)
  t476 = extract<39:32>(v12826)
  t477 = extract<31:24>(v12826)
  t478 = extract<23:16>(v12826)
  t479 = extract<15:8>(v12826)
  t480 = concat(v8077, v8078, v8079, v8080, v8081, v8082, v8083, v8084, v12532, v12533, v12534, v12535, v12536, v12537, v12538, v12539)
  t481 = concat(v12600, v12601, v12602, v12603, v12604, v12605, v12606, v12607, v12545, v12546, v12547, v12548, v12549, v12550, v12551, v12552)
  t482 = concat(v12613, v12614, v12615, v12616, v12617, v12618, v12619, v12620, v8148, v8149, v8150, v8151, v8152, v8153, v8154, v8155)
  t483 = concat(v13046, v13047, v13048, v13049, v13050, v13051, v13052, v13053, v12747, v12748, v12749, v12750, v12751, v12752, v12753, v12754)
  t484 = concat(v8469, v8470, v8471, v8472, v8473, v8474, v8475, v8476, v8458, v8459, v8460, v8461, v8462, v8463, v8464, v8465)
  t485 = concat(v8529, v8530, v8531, v8532, v8533, v8534, v8535, v8536, v8518, v8519, v8520, v8521, v8522, v8523, v8524, v8525)
  t486 = extract<63:56>(v14055)
  t487 = extract<55:48>(v14055)
  t488 = extract<47:40>(v14055)
  t489 = extract<39:32>(v14055)
  t490 = extract<31:24>(v14055)
  t491 = extract<23:16>(v14055)
  t492 = extract<15:8>(v14055)
  t493 = extract<63:56>(v15357)
  t494 = extract<55:48>(v15357)
  t495 = extract<47:40>(v15357)
  t496 = extract<39:32>(v15357)
  t497 = extract<31:24>(v15357)
  t498 = extract<23:16>(v15357)
  t499 = extract<15:8>(v15357)
  t500 = extract<63:56>(v15388)
  t501 = extract<55:48>(v15388)
  t502 = extract<47:40>(v15388)
  t503 = extract<39:32>(v15388)
  t504 = extract<31:24>(v15388)
  t505 = extract<23:16>(v15388)
  t506 = extract<15:8>(v15388)
  t507 = extract<63:56>(v15444)
  t508 = extract<55:48>(v15444)
  t509 = extract<47:40>(v15444)
  t510 = extract<39:32>(v15444)
  t511 = extract<31:24>(v15444)
  t512 = extract<23:16>(v15444)
  t513 = extract<15:8>(v15444)
  t514 = extract<63:56>(v15457)
  t515 = extract<55:48>(v15457)
  t516 = extract<47:40>(v15457)
  t517 = extract<39:32>(v15457)
  t518 = extract<31:24>(v15457)
  t519 = extract<23:16>(v15457)
  t520 = extract<15:8>(v15457)
  t521 = extract<63:56>(v15470)
  t522 = extract<55:48>(v15470)
  t523 = extract<47:40>(v15470)
  t524 = extract<39:32>(v15470)
  t525 = extract<31:24>(v15470)
  t526 = extract<23:16>(v15470)
  t527 = extract<15:8>(v15470)
  t528 = extract<63:56>(v15386)
  t529 = extract<55:48>(v15386)
  t530 = extract<47:40>(v15386)
  t531 = extract<39:32>(v15386)
  t532 = extract<31:24>(v15386)
  t533 = extract<23:16>(v15386)
  t534 = extract<15:8>(v15386)
  t535 = extract<63:56>(v15440)
  t536 = extract<55:48>(v15440)
  t537 = extract<47:40>(v15440)
  t538 = extract<39:32>(v15440)
  t539 = extract<31:24>(v15440)
  t540 = extract<23:16>(v15440)
  t541 = extract<15:8>(v15440)
  t542 = extract<63:56>(v16887)
  t543 = extract<55:48>(v16887)
  t544 = extract<47:40>(v16887)
  t545 = extract<39:32>(v16887)
  t546 = extract<31:24>(v16887)
  t547 = extract<23:16>(v16887)
  t548 = extract<15:8>(v16887)
  t549 = extract<63:56>(v17063)
  t550 = extract<55:48>(v17063)
  t551 = extract<47:40>(v17063)
  t552 = extract<39:32>(v17063)
  t553 = extract<31:24>(v17063)
  t554 = extract<23:16>(v17063)
  t555 = extract<15:8>(v17063)
  t556 = (v17649 - v17645)
  t557 = extract<31:0>(v17638)
  t558 = (v17664 + zext<?>(v17658))
  t559 = (v17717 - v17629)
  t560 = (v17732 + zext<?>(v17726))
  t561 = (v17805 - v17795)
  t562 = (extract<31:0>(v17638) + zext<?>(v17814))
  t563 = extract<63:56>(v17851)
  t564 = extract<55:48>(v17851)
  t565 = extract<47:40>(v17851)
  t566 = extract<39:32>(v17851)
  t567 = extract<31:24>(v17851)
  t568 = extract<23:16>(v17851)
  t569 = extract<15:8>(v17851)
  t570 = extract<63:56>(v18104)
  t571 = extract<55:48>(v18104)
  t572 = extract<47:40>(v18104)
  t573 = extract<39:32>(v18104)
  t574 = extract<31:24>(v18104)
  t575 = extract<23:16>(v18104)
  t576 = extract<15:8>(v18104)
  t577 = (v18197 - v18204)
  t578 = (extract<31:0>(v18238) & extract<31:0>(v18146))
  t579 = extract<63:56>(v18281)
  t580 = extract<55:48>(v18281)
  t581 = extract<47:40>(v18281)
  t582 = extract<39:32>(v18281)
  t583 = extract<31:24>(v18280)
  t584 = extract<23:16>(v18280)
  t585 = extract<15:8>(v18280)
  t586 = extract<63:56>(v18738)
  t587 = extract<55:48>(v18738)
  t588 = extract<47:40>(v18738)
  t589 = extract<39:32>(v18738)
  t590 = extract<31:24>(v18738)
  t591 = extract<23:16>(v18738)
  t592 = extract<15:8>(v18738)
  t593 = extract<63:56>(v18763)
  t594 = extract<55:48>(v18763)
  t595 = extract<47:40>(v18763)
  t596 = extract<39:32>(v18763)
  t597 = extract<31:24>(v18763)
  t598 = extract<23:16>(v18763)
  t599 = extract<15:8>(v18763)
  t600 = extract<63:56>(v20212)
  t601 = extract<55:48>(v20212)
  t602 = extract<47:40>(v20212)
  t603 = extract<39:32>(v20212)
  t604 = extract<31:24>(v20212)
  t605 = extract<23:16>(v20212)
  t606 = extract<15:8>(v20212)
  t607 = extract<63:56>(v21146)
  t608 = extract<55:48>(v21146)
  t609 = extract<47:40>(v21146)
  t610 = extract<39:32>(v21146)
  t611 = extract<31:24>(v21146)
  t612 = extract<23:16>(v21146)
  t613 = extract<15:8>(v21146)
  t614 = extract<63:56>(v21283)
  t615 = extract<55:48>(v21283)
  t616 = extract<47:40>(v21283)
  t617 = extract<39:32>(v21283)
  t618 = extract<31:24>(v21283)
  t619 = extract<23:16>(v21283)
  t620 = extract<15:8>(v21283)
  t621 = extract<63:56>(v21386)
  t622 = extract<55:48>(v21386)
  t623 = extract<47:40>(v21386)
  t624 = extract<39:32>(v21386)
  t625 = extract<31:24>(v21386)
  t626 = extract<23:16>(v21386)
  t627 = extract<15:8>(v21386)
  t628 = extract<63:56>(v22557)
  t629 = extract<55:48>(v22557)
  t630 = extract<47:40>(v22557)
  t631 = extract<39:32>(v22557)
  t632 = extract<31:24>(v22557)
  t633 = extract<23:16>(v22557)
  t634 = extract<15:8>(v22557)
  t635 = extract<63:56>(v22796)
  t636 = extract<55:48>(v22796)
  t637 = extract<47:40>(v22796)
  t638 = extract<39:32>(v22796)
  t639 = extract<31:24>(v22796)
  t640 = extract<23:16>(v22796)
  t641 = extract<15:8>(v22796)
  t642 = (v22825 - v22827)
  t643 = extract<63:56>(v22852)
  t644 = extract<55:48>(v22852)
  t645 = extract<47:40>(v22852)
  t646 = extract<39:32>(v22852)
  t647 = extract<31:24>(v22852)
  t648 = extract<23:16>(v22852)
  t649 = extract<15:8>(v22852)
  t650 = extract<63:56>(v22869)
  t651 = extract<55:48>(v22869)
  t652 = extract<47:40>(v22869)
  t653 = extract<39:32>(v22869)
  t654 = extract<31:24>(v22869)
  t655 = extract<23:16>(v22869)
  t656 = extract<15:8>(v22869)
  t657 = (v22825 - v22970)
  t658 = (v22825 - v22984)
  t659 = extract<63:56>(v22825)
  t660 = extract<55:48>(v22825)
  t661 = extract<47:40>(v22825)
  t662 = extract<39:32>(v22825)
  t663 = extract<31:24>(v22825)
  t664 = extract<23:16>(v22825)
  t665 = extract<15:8>(v22825)
  t666 = extract<63:56>(v23027)
  t667 = extract<55:48>(v23027)
  t668 = extract<47:40>(v23027)
  t669 = extract<39:32>(v23027)
  t670 = extract<31:24>(v23027)
  t671 = extract<23:16>(v23027)
  t672 = extract<15:8>(v23027)
  t673 = extract<63:56>(v22823)
  t674 = extract<55:48>(v22823)
  t675 = extract<47:40>(v22823)
  t676 = extract<39:32>(v22823)
  t677 = extract<31:24>(v22823)
  t678 = extract<23:16>(v22823)
  t679 = extract<15:8>(v22823)
  t680 = extract<63:56>(v23068)
  t681 = extract<55:48>(v23068)
  t682 = extract<47:40>(v23068)
  t683 = extract<39:32>(v23068)
  t684 = extract<31:24>(v23068)
  t685 = extract<23:16>(v23068)
  t686 = extract<15:8>(v23068)
  t687 = extract<63:56>(v23491)
  t688 = extract<55:48>(v23491)
  t689 = extract<47:40>(v23491)
  t690 = extract<39:32>(v23491)
  t691 = extract<31:24>(v23491)
  t692 = extract<23:16>(v23491)
  t693 = extract<15:8>(v23491)
  t694 = extract<63:56>(v23543)
  t695 = extract<55:48>(v23543)
  t696 = extract<47:40>(v23543)
  t697 = extract<39:32>(v23543)
  t698 = extract<31:24>(v23543)
  t699 = extract<23:16>(v23543)
  t700 = extract<15:8>(v23543)
  t701 = extract<63:56>(v23569)
  t702 = extract<55:48>(v23569)
  t703 = extract<47:40>(v23569)
  t704 = extract<39:32>(v23569)
  t705 = extract<31:24>(v23569)
  t706 = extract<23:16>(v23569)
  t707 = extract<15:8>(v23569)
  t708 = extract<63:56>(v23582)
  t709 = extract<55:48>(v23582)
  t710 = extract<47:40>(v23582)
  t711 = extract<39:32>(v23582)
  t712 = extract<31:24>(v23582)
  t713 = extract<23:16>(v23582)
  t714 = extract<15:8>(v23582)
  t715 = extract<63:56>(v23623)
  t716 = extract<55:48>(v23623)
  t717 = extract<47:40>(v23623)
  t718 = extract<39:32>(v23623)
  t719 = extract<31:24>(v23623)
  t720 = extract<23:16>(v23623)
  t721 = extract<15:8>(v23623)
  t722 = extract<63:56>(v23649)
  t723 = extract<55:48>(v23649)
  t724 = extract<47:40>(v23649)
  t725 = extract<39:32>(v23649)
  t726 = extract<31:24>(v23649)
  t727 = extract<23:16>(v23649)
  t728 = extract<15:8>(v23649)
  t729 = extract<63:56>(v23662)
  t730 = extract<55:48>(v23662)
  t731 = extract<47:40>(v23662)
  t732 = extract<39:32>(v23662)
  t733 = extract<31:24>(v23662)
  t734 = extract<23:16>(v23662)
  t735 = extract<15:8>(v23662)
  t736 = extract<63:56>(v23863)
  t737 = extract<55:48>(v23863)
  t738 = extract<47:40>(v23863)
  t739 = extract<39:32>(v23863)
  t740 = extract<31:24>(v23863)
  t741 = extract<23:16>(v23863)
  t742 = extract<15:8>(v23863)
  t743 = extract<63:56>(v23884)
  t744 = extract<55:48>(v23884)
  t745 = extract<47:40>(v23884)
  t746 = extract<39:32>(v23884)
  t747 = extract<31:24>(v23884)
  t748 = extract<23:16>(v23884)
  t749 = extract<15:8>(v23884)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140eb623b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141155bb4: mov rbp, rsp
    rbp = v2770;

    // 0x141155bbe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141155bc9: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141155bd1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141155c04: seta bl
    rbx = t1;

    // 0x141155c40: mov rdx, rcx
    rdx = v2899;

    // 0x141155c43: mov rbx, rcx
    rbx = v2899;

    // 0x141155c49: mov rcx, rdx
    rcx = v2905;

    // 0x141155c4c: mov rsi, rdx
    rsi = v2905;

    // 0x141155c5f: imul rdx, r11
    rdx = v2927;

    // 0x141155c83: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141155c8c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141155c9e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141155caa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141155cb6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141155cc5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141155cd4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141155ce0: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141155cef: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141155cfe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141155d0d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141155d1c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141155d2b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141155d55: mov rcx, rsi
    rcx = v2915;

    // 0x141155d68: imul rdx, r11
    rdx = v3190;

    // 0x141155d7c: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155d94: mov rcx, rsi
    rcx = v2915;

    // 0x141155da7: imul rdx, r11
    rdx = v3254;

    // 0x141155dbb: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155dd3: mov rcx, rsi
    rcx = v2915;

    // 0x141155de6: imul rdx, r11
    rdx = v3318;

    // 0x141155dfa: mov rax, qword ptr [rcx + rax]
    rax = v2966;

    // 0x141155e12: mov rdx, rsi
    rdx = v2915;

    // 0x141155e15: mov rdi, rsi
    rdi = v2915;

    // 0x141155e28: imul rcx, r11
    rcx = v3384;

    // 0x141155e77: imul rsi, r8
    rsi = v3456;

    // 0x141155ea0: mov rcx, rdi
    rcx = v3372;

    // 0x141155eb3: imul rdx, r11
    rdx = v3528;

    // 0x141155edd: imul rsi, r8
    rsi = v3567;

    // 0x141155f06: mov rcx, rdi
    rcx = v3372;

    // 0x141155f09: mov r15, rdi
    r15 = v3372;

    // 0x141155f20: imul rdx, r11
    rdx = v3652;

    // 0x141155f4e: imul rsi, r8
    rsi = v3702;

    // 0x141155f70: mov rax, r15
    rax = v3629;

    // 0x141155f83: imul rcx, r11
    rcx = v3763;

    // 0x141155fb1: imul rdx, r8
    rdx = v3802;

    // 0x141155fbf: mov rcx, r10
    rcx = v2805;

    // 0x141156041: imul r11, r8
    r11 = v3889;

    // 0x141156045: imul r15, r8
    r15 = v3916;

    // 0x141156049: imul r13, r8
    r13 = v3954;

    // 0x14115604d: imul r12, r8
    r12 = v3981;

    // 0x14115605a: mov rcx, rdi
    rcx = v3740;

    // 0x1411560a7: or rdi, rax
    rdi = v4151;

    // 0x1411560ec: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3104;

    // 0x1411560f7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3130;

    // 0x14115612e: or rax, rcx
    rax = v4348;

    // 0x141156138: mov rdi, rsi
    rdi = v4251;

    // 0x14115614c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3372;

    // 0x141156160: imul rcx, qword ptr [rbp - 0x58]
    rcx = v4407;

    // 0x14115618c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3427;

    // 0x141156190: imul rsi, r11
    rsi = v4446;

    // 0x1411561a9: mov rax, rdi
    rax = v4373;

    // 0x1411561ac: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3026;

    // 0x1411561b0: sub rax, rdx
    rax = t2;

    // 0x1411561b9: mov r15, r11
    r15 = v4470;

    // 0x1411561bf: imul rcx, rax
    rcx = v4503;

    // 0x1411561c3: mov r12, r14
    r12 = v2807;

    // 0x1411561f4: mov rsi, rcx
    rsi = v4573;

    // 0x14115620e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3065;

    // 0x141156212: mov r11, rbx
    r11 = v4594;

    // 0x141156215: xor r11, r8
    r11 = v4592;

    // 0x14115621c: mov rdx, r11
    rdx = v4605;

    // 0x14115622a: mov r10, r11
    r10 = v4605;

    // 0x14115625c: mov r8, rbx
    r8 = v4594;

    // 0x14115625f: xor r8, rdi
    r8 = v4684;

    // 0x141156266: mov rdx, r8
    rdx = v4695;

    // 0x14115626d: mov r11, r8
    r11 = v4695;

    // 0x141156281: mov r14, r11
    r14 = v4735;

    // 0x14115628e: mov r8, rbx
    r8 = v4594;

    // 0x141156291: xor r8, rdi
    r8 = v4741;

    // 0x141156298: mov rdx, r8
    rdx = v4752;

    // 0x14115629f: mov r11, r8
    r11 = v4752;

    // 0x1411562cd: mov r11, rbx
    r11 = v4594;

    // 0x1411562d0: mov r13, rbx
    r13 = v4594;

    // 0x1411562d3: xor r11, r8
    r11 = v4812;

    // 0x1411562da: mov rdx, r11
    rdx = v4825;

    // 0x1411562e1: mov rbx, r11
    rbx = v4825;

    // 0x141156305: imul rsi, r15
    rsi = v4581;

    // 0x141156333: mov r11, r13
    r11 = v4816;

    // 0x141156336: xor r11, rdi
    r11 = v4944;

    // 0x14115633d: mov rdx, r11
    rdx = v4955;

    // 0x141156344: mov r14, r11
    r14 = v4955;

    // 0x14115636d: mov r14, rcx
    r14 = v5023;

    // 0x14115637a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3220;

    // 0x141156381: mov r15, rsi
    r15 = v5029;

    // 0x14115638b: mov rdx, r15
    rdx = v5040;

    // 0x14115639d: mov rdi, r15
    rdi = v5040;

    // 0x1411563ad: mov r13, r14
    r13 = v5101;

    // 0x1411563be: mov r14, rsi
    r14 = v5029;

    // 0x1411563c8: mov rdx, r14
    rdx = v5132;

    // 0x1411563cf: mov r10, r14
    r10 = v5132;

    // 0x1411563f7: mov rbx, rsi
    rbx = v5029;

    // 0x141156401: mov rdx, rbx
    rdx = v5205;

    // 0x141156408: mov r14, rbx
    r14 = v5205;

    // 0x141156422: mov rdi, rcx
    rdi = v5240;

    // 0x141156466: sub r11, r8
    r11 = v5324;

    // 0x141156469: imul r11, rcx
    r11 = v5326;

    // 0x14115646d: mov rcx, rdi
    rcx = v5247;

    // 0x141156480: mov r14, rsi
    r14 = v5029;

    // 0x141156483: mov r15, rsi
    r15 = v5029;

    // 0x14115648d: mov rdx, r14
    rdx = v5362;

    // 0x141156494: mov r12, r14
    r12 = v5362;

    // 0x1411564a8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4885;

    // 0x1411564d6: mov r9, rcx
    r9 = v5462;

    // 0x1411564e3: mov rdi, r15
    rdi = v5353;

    // 0x1411564ed: mov rdx, rdi
    rdx = v5477;

    // 0x1411564f4: mov rbx, rdi
    rbx = v5477;

    // 0x141156508: mov r14, r9
    r14 = v5512;

    // 0x14115651d: add r11, r8
    r11 = v5334;

    // 0x141156520: mov rax, rbx
    rax = v5543;

    // 0x14115653d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3065;

    // 0x141156541: mov r9, rsi
    r9 = v5591;

    // 0x141156544: xor r9, r8
    r9 = v5589;

    // 0x14115654b: mov rdx, r9
    rdx = v5602;

    // 0x141156552: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4528;

    // 0x14115655c: mov rdi, r9
    rdi = v5602;

    // 0x14115656d: add r15, r11
    r15 = v5561;

    // 0x141156581: mov r9, rsi
    r9 = v5591;

    // 0x141156584: xor r9, r8
    r9 = v5677;

    // 0x14115658b: mov rdx, r9
    rdx = v5688;

    // 0x141156592: mov r10, r9
    r10 = v5688;

    // 0x1411565c0: mov r10, rsi
    r10 = v5591;

    // 0x1411565c3: mov r14, rsi
    r14 = v5591;

    // 0x1411565c6: xor r10, r9
    r10 = v5748;

    // 0x1411565cd: mov rdx, r10
    rdx = v5761;

    // 0x1411565d4: mov r11, r10
    r11 = v5761;

    // 0x1411565fa: mov r10, rbx
    r10 = v5615;

    // 0x14115661b: imul r13, rdx
    r13 = v5836;

    // 0x14115662f: mov r9, r14
    r9 = v5752;

    // 0x141156632: xor r9, r8
    r9 = v5870;

    // 0x141156639: mov rdx, r9
    rdx = v5881;

    // 0x141156640: mov r11, r9
    r11 = v5881;

    // 0x14115664a: shr r11, cl
    r11 = v5898;

    // 0x141156682: mov r9, r14
    r9 = v5752;

    // 0x141156685: xor r9, r8
    r9 = v5973;

    // 0x14115668c: mov rdx, r9
    rdx = v5984;

    // 0x141156693: mov rsi, r9
    rsi = v5984;

    // 0x1411566b1: mov rdi, rsi
    rdi = v6028;

    // 0x1411566cb: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3000;

    // 0x1411566cf: mov r14, rsi
    r14 = v6077;

    // 0x1411566d9: mov rdx, r14
    rdx = v6088;

    // 0x1411566e3: mov rbx, r10
    rbx = v5823;

    // 0x1411566ea: mov r8, r14
    r8 = v6088;

    // 0x141156715: mov r9, rsi
    r9 = v6077;

    // 0x141156718: mov r10, rsi
    r10 = v6077;

    // 0x141156722: mov rdx, r9
    rdx = v6174;

    // 0x141156729: mov r12, r9
    r12 = v6174;

    // 0x141156757: mov r9, rsi
    r9 = v6077;

    // 0x141156761: mov rdx, r9
    rdx = v6245;

    // 0x141156768: mov r12, r9
    r12 = v6245;

    // 0x141156793: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3427;

    // 0x14115679a: lea rdi, [r11 + r13]
    rdi = v5857;

    // 0x1411567b8: imul r9, rdx
    r9 = v6332;

    // 0x1411567d0: mov rdx, r10
    rdx = v6165;

    // 0x1411567da: mov r12, rdx
    r12 = v6384;

    // 0x1411567e1: mov r13, rdx
    r13 = v6384;

    // 0x141156814: mov r12, rdx
    r12 = v6451;

    // 0x141156821: mov r14, r10
    r14 = v6165;

    // 0x14115682b: mov rdx, r14
    rdx = v6471;

    // 0x141156832: mov r13, r14
    r13 = v6471;

    // 0x14115683c: shr r13, cl
    r13 = v6488;

    // 0x141156853: sub r13, r11
    r13 = v6530;

    // 0x141156866: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x14115687b: add rdi, rax
    rdi = v6574;

    // 0x141156893: mov rax, qword ptr [rbp - 0xa0]
    rax = v3740;

    // 0x1411568a5: or r8, r12
    r8 = v6458;

    // 0x1411568a8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2987;

    // 0x1411568ac: sub rcx, rax
    rcx = v6665;

    // 0x1411568b7: add rcx, rax
    rcx = v6642;

    // 0x1411568ba: mov r9, rcx
    r9 = v6690;

    // 0x1411568bd: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5444;

    // 0x1411568cb: mov rax, qword ptr [rbp - 0x98]
    rax = v3494;

    // 0x1411568d2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2974;

    // 0x1411568d6: sub rcx, rax
    rcx = v6711;

    // 0x1411568dd: add rcx, rax
    rcx = v6709;

    // 0x1411568e0: mov r8, rcx
    r8 = v6725;

    // 0x1411568e3: sub r10, qword ptr [rbp - 0x88]
    r10 = v6165;

    // 0x14115690d: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x141156926: mov r14, qword ptr [rbp - 0x58]
    r14 = v5306;

    // 0x14115692a: or r14, qword ptr [rbp - 0x40]
    r14 = v6811;

    // 0x141156938: mov r13, qword ptr [rbp - 0x38]
    r13 = v5101;

    // 0x14115694a: add r15, qword ptr [rbp - 0x50]
    r15 = v6828;

    // 0x14115694e: add r15, r9
    r15 = v6830;

    // 0x141156951: imul r15, r14
    r15 = v6838;

    // 0x141156955: mov rax, rdx
    rax = v6564;

    // 0x141156958: add r9, rdx
    r9 = v6564;

    // 0x14115695b: mov r8, r9
    r8 = v6852;

    // 0x141156975: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5844;

    // 0x14115697c: imul rdx, rbx
    rdx = v6872;

    // 0x141156997: mov r11, qword ptr [rbp - 0x10]
    r11 = v5955;

    // 0x1411569a3: or r11, rbx
    r11 = v6888;

    // 0x1411569b0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6340;

    // 0x1411569b7: mov rsi, rdx
    rsi = v6980;

    // 0x1411569ba: or rsi, qword ptr [rbp - 0x20]
    rsi = v6982;

    // 0x1411569c5: or rsi, r11
    rsi = v6991;

    // 0x1411569c8: imul r10, rsi
    r10 = v6735;

    // 0x1411569cc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3605;

    // 0x1411569d3: add r10, rdi
    r10 = v7007;

    // 0x1411569db: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3013;

    // 0x1411569e2: mov r10, qword ptr [rbp - 0x110]
    r10 = v4238;

    // 0x1411569e9: sub rcx, r10
    rcx = v7032;

    // 0x1411569ec: imul rcx, rsi
    rcx = v7036;

    // 0x1411569f0: add rcx, r10
    rcx = v7044;

    // 0x1411569f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3026;

    // 0x1411569fc: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3494;

    // 0x141156a03: sub rcx, rbx
    rcx = v7067;

    // 0x141156a06: imul rcx, rsi
    rcx = v7071;

    // 0x141156a0a: add rcx, rbx
    rcx = v7079;

    // 0x141156a15: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3052;

    // 0x141156a1c: sub rcx, rdi
    rcx = v7102;

    // 0x141156a24: add rcx, rdi
    rcx = v7011;

    // 0x141156a4f: add r10, rax
    r10 = v6850;

    // 0x141156a62: imul rax, r14
    rax = v7176;

    // 0x141156a74: imul r9, r14
    r9 = v7199;

    // 0x141156a88: imul rax, r14
    rax = v7207;

    // 0x141156a90: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3065;

    // 0x141156ab4: add r13, rcx
    r13 = v7230;

    // 0x141156ac5: add r14, rax
    r14 = v7244;

    // 0x141156ac8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6948;

    // 0x141156ad0: add r13, r14
    r13 = v7272;

    // 0x141156ad3: sub rax, r14
    rax = v7244;

    // 0x141156ad6: mov r14, rax
    r14 = v7284;

    // 0x141156ad9: sub r14, rcx
    r14 = v7292;

    // 0x141156adc: add r14, qword ptr [rbp - 0x118]
    r14 = v4355;

    // 0x141156ae3: mov r8, rdx
    r8 = v6980;

    // 0x141156aea: add r13, r14
    r13 = v7312;

    // 0x141156aed: sub rax, r14
    rax = v7284;

    // 0x141156af0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6458;

    // 0x141156af8: add rax, r13
    rax = v7316;

    // 0x141156b03: mov rax, qword ptr [rbp - 0x140]
    rax = v3078;

    // 0x141156b0a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3740;

    // 0x141156b11: sub rax, rcx
    rax = v7357;

    // 0x141156b14: imul rax, rsi
    rax = v7361;

    // 0x141156b18: add rax, rcx
    rax = v7369;

    // 0x141156b23: mov rax, qword ptr [rbp - 0x148]
    rax = v3091;

    // 0x141156b2a: mov rcx, rbx
    rcx = v7069;

    // 0x141156b2d: sub rax, rbx
    rax = v7392;

    // 0x141156b30: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6658;

    // 0x141156b38: add rax, rcx
    rax = v7394;

    // 0x141156b43: mov rax, qword ptr [rbp - 0xb0]
    rax = v3104;

    // 0x141156b4a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3284;

    // 0x141156b51: sub rax, rcx
    rax = t3;

    // 0x141156b54: imul rax, rsi
    rax = v7433;

    // 0x141156b58: add rax, rcx
    rax = t4;

    // 0x141156b63: mov r14, qword ptr [rbp - 0x150]
    r14 = v3117;

    // 0x141156b6a: mov rax, qword ptr [rbp - 0x90]
    rax = v3220;

    // 0x141156b71: sub r14, rax
    r14 = t5;

    // 0x141156b74: or r11, rdi
    r11 = v7270;

    // 0x141156b77: mov r13, rdi
    r13 = v7270;

    // 0x141156b7a: imul r11, r14
    r11 = v7468;

    // 0x141156b7e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3605;

    // 0x141156b88: add rax, r11
    rax = t6;

    // 0x141156b8b: sub rcx, r11
    rcx = t7;

    // 0x141156b8e: sub r14, r11
    r14 = t8;

    // 0x141156b91: mov rdi, r8
    rdi = v7310;

    // 0x141156b94: imul rcx, r8
    rcx = v7507;

    // 0x141156b98: add rax, rcx
    rax = t9;

    // 0x141156b9b: sub r14, rcx
    r14 = t10;

    // 0x141156ba2: mov r11, rdx
    r11 = v7332;

    // 0x141156ba5: add r14, rax
    r14 = v7529;

    // 0x141156bb0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3130;

    // 0x141156bb7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3348;

    // 0x141156bbe: sub rax, rcx
    rax = t11;

    // 0x141156bc1: imul rax, rsi
    rax = v7574;

    // 0x141156bc5: add rax, rcx
    rax = t12;

    // 0x141156bd0: mov rax, qword ptr [rbp - 0x158]
    rax = v3143;

    // 0x141156bd7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4486;

    // 0x141156bdb: sub rax, rcx
    rax = v7605;

    // 0x141156be2: add rax, rcx
    rax = v7607;

    // 0x141156bfc: add r15, rax
    r15 = v6846;

    // 0x141156c10: add rax, qword ptr [rbp - 0x68]
    rax = v7664;

    // 0x141156c48: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x141156c4f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3039;

    // 0x141156c66: add rcx, rax
    rcx = v7748;

    // 0x141156c71: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7215;

    // 0x141156c82: imul rax, r13
    rax = v7779;

    // 0x141156c89: mov r8, rax
    r8 = v7787;

    // 0x141156c99: imul rax, rdi
    rax = v7803;

    // 0x141156ca0: mov rdx, rcx
    rdx = v7815;

    // 0x141156cbd: add r9, rcx
    r9 = v7855;

    // 0x141156cd8: pop rbp
    rbp = v2057;

    // 0x14040b7a5: mov rsp, r12
    rsp = v6774;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6733;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6698;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7013;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7048;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7083;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7116;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7338;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7373;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7410;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7445;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7551;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7586;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7621;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v7947;

    // 0x14038d0c9: pop rax
    rax = v8215;

    // 0x14038d18b: pop rbx
    rbx = v7965;

    // 0x14038d18c: pop rax
    rax = v8262;

    // 0x140174fbc: mov rax, qword ptr [r12]
    rax = v8611;

    // 0x1428e6ab3: mov rbp, rsp
    rbp = v8704;

    // 0x1428e6abd: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v8249;

    // 0x1428e6ac9: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v8340;

    // 0x1428e6ad1: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8665;

    // 0x1428e6b04: mov r8, rdx
    r8 = v8790;

    // 0x1428e6b0e: mov rax, rcx
    rax = v8726;

    // 0x1428e6b31: imul rdx, r8
    rdx = v8825;

    // 0x1428e6b35: mov r10, r8
    r10 = v8792;

    // 0x1428e6b64: mov r9, r8
    r9 = v8881;

    // 0x1428e6b87: imul r8, r9
    r8 = v8912;

    // 0x1428e6b8b: mov r14, r9
    r14 = v8883;

    // 0x1428e6ba3: mov r15, rcx
    r15 = v8951;

    // 0x1428e6bb4: mov rsi, rdi
    rsi = v8739;

    // 0x1428e6bb7: mov rdx, rdi
    rdx = v8739;

    // 0x1428e6bba: xor rdx, rax
    rdx = v8966;

    // 0x1428e6bc1: mov rcx, rdx
    rcx = v8979;

    // 0x1428e6bc8: mov rdi, rdx
    rdi = v8979;

    // 0x1428e6bcf: shr rdi, cl
    rdi = v8994;

    // 0x1428e6bd9: mov r9, rdi
    r9 = v9015;

    // 0x1428e6be6: mov rdx, rsi
    rdx = v8968;

    // 0x1428e6be9: xor rdx, rax
    rdx = v9021;

    // 0x1428e6bf0: mov rcx, rdx
    rcx = v9032;

    // 0x1428e6bf7: mov rdi, rdx
    rdi = v9032;

    // 0x1428e6c18: mov r11, rax
    r11 = v9081;

    // 0x1428e6c2c: mov rdx, rsi
    rdx = v8968;

    // 0x1428e6c36: xor rdx, rax
    rdx = v9101;

    // 0x1428e6c3d: mov rcx, rdx
    rcx = v9123;

    // 0x1428e6c44: mov rdi, rdx
    rdi = v9123;

    // 0x1428e6c69: imul r8, r15
    r8 = v9184;

    // 0x1428e6c74: mov r8, r9
    r8 = v9019;

    // 0x1428e6ca4: mov rdi, rsi
    rdi = v8968;

    // 0x1428e6ca7: xor rdi, rdx
    rdi = v9265;

    // 0x1428e6cae: mov rcx, rdi
    rcx = v9276;

    // 0x1428e6cb5: mov r9, rdi
    r9 = v9276;

    // 0x1428e6cee: mov rax, qword ptr [r12 + 0x48]
    rax = v7925;

    // 0x1428e6cfd: mov rdi, rax
    rdi = v9376;

    // 0x1428e6d00: mov rsi, rax
    rsi = v9376;

    // 0x1428e6d0a: mov rcx, rdi
    rcx = v9391;

    // 0x1428e6d11: mov rax, rdi
    rax = v9391;

    // 0x1428e6d2c: mov rdi, rsi
    rdi = v9382;

    // 0x1428e6d2f: mov r8, rsi
    r8 = v9382;

    // 0x1428e6d39: mov rcx, rdi
    rcx = v9444;

    // 0x1428e6d40: mov rsi, rdi
    rsi = v9444;

    // 0x1428e6d58: mov r15, rbx
    r15 = v8741;

    // 0x1428e6d81: mov rdx, r8
    rdx = v9435;

    // 0x1428e6d92: mov rcx, rdx
    rcx = v9555;

    // 0x1428e6d99: mov rdi, rdx
    rdi = v9555;

    // 0x1428e6dd3: mov rdx, r8
    rdx = v9435;

    // 0x1428e6ddd: mov rcx, rdx
    rcx = v9640;

    // 0x1428e6de4: mov r11, rdx
    r11 = v9640;

    // 0x1428e6e05: sete r13b
    r13 = t13;

    // 0x1428e6e09: mov r8, qword ptr [r12 + 0x30]
    r8 = v7921;

    // 0x1428e6e18: mov rdx, r8
    rdx = v9699;

    // 0x1428e6e1b: xor rdx, rax
    rdx = v9701;

    // 0x1428e6e22: mov rcx, rdx
    rcx = v9712;

    // 0x1428e6e29: mov rsi, rdx
    rsi = v9712;

    // 0x1428e6e44: mov rdx, r8
    rdx = v9699;

    // 0x1428e6e47: xor rdx, rax
    rdx = v9752;

    // 0x1428e6e4e: mov rcx, rdx
    rcx = v9763;

    // 0x1428e6e59: mov r12, rdx
    r12 = v9763;

    // 0x1428e6e7e: mov r10, qword ptr [rbp - 0x80]
    r10 = v8951;

    // 0x1428e6e88: mov r9, rsi
    r9 = v9748;

    // 0x1428e6eb4: mov rdx, r8
    rdx = v9699;

    // 0x1428e6eb7: xor rdx, rsi
    rdx = v9886;

    // 0x1428e6ebe: mov rcx, rdx
    rcx = v9908;

    // 0x1428e6ec5: mov rax, rdx
    rax = v9908;

    // 0x1428e6efd: mov rax, r8
    rax = v9699;

    // 0x1428e6f00: xor rax, rdx
    rax = v9982;

    // 0x1428e6f07: mov rcx, rax
    rcx = v9993;

    // 0x1428e6f0e: mov rsi, rax
    rsi = v9993;

    // 0x1428e6f37: mov rdi, qword ptr [rbp - 8]
    rdi = v9363;

    // 0x1428e6f3d: and r13b, byte ptr [rbp - 0x20]
    r13 = t13;

    // 0x1428e6f41: and r13b, byte ptr [rbp - 0x28]
    r13 = t13;

    // 0x1428e6f45: mov rcx, r15
    rcx = v9497;

    // 0x1428e6f52: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8924;

    // 0x1428e6f74: mov r11, r10
    r11 = v9852;

    // 0x1428e6f8a: mov rcx, rdx
    rcx = v10148;

    // 0x1428e6f8d: or rcx, rsi
    rcx = v10177;

    // 0x1428e6f90: mov rdx, rcx
    rdx = v10192;

    // 0x1428e6fa1: mov rsi, rax
    rsi = v10221;

    // 0x1428e6fa4: mov r13, rax
    r13 = v10221;

    // 0x1428e6fa7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8760;

    // 0x1428e6fae: or rsi, rbx
    rsi = v10223;

    // 0x1428e6fb8: mov r9, rcx
    r9 = v10214;

    // 0x1428e6fbb: or rcx, rsi
    rcx = v10229;

    // 0x1428e6fbe: mov r10, qword ptr [rbp - 0x68]
    r10 = v9832;

    // 0x1428e6fc2: or rcx, r10
    rcx = v10249;

    // 0x1428e6fc8: mov r14, rdx
    r14 = v10199;

    // 0x1428e6fcf: mov rdx, rdi
    rdx = v10056;

    // 0x1428e6fd6: or rcx, rdi
    rcx = v10265;

    // 0x1428e6fe3: imul rax, rcx
    rax = v10305;

    // 0x1428e7003: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9497;

    // 0x1428e7010: mov rsi, rax
    rsi = v10346;

    // 0x1428e7017: or r9, rbx
    r9 = v10227;

    // 0x1428e701a: mov rax, r9
    rax = v10366;

    // 0x1428e7024: or rax, r12
    rax = v10094;

    // 0x1428e7027: or rax, r15
    rax = v10386;

    // 0x1428e702d: or rax, rdx
    rax = v10400;

    // 0x1428e703a: imul rsi, rax
    rsi = v10414;

    // 0x1428e7048: mul rdx
    rax = v10420;

    // 0x1428e704b: add rdx, rsi
    rdx = v10416;

    // 0x1428e704e: mov rsi, r14
    rsi = v10272;

    // 0x1428e7051: or rsi, r10
    rsi = v10435;

    // 0x1428e7058: mov r14, qword ptr [rbp - 0x58]
    r14 = v8607;

    // 0x1428e705c: imul rdi, qword ptr [r14 + 0x50]
    rdi = v7927;

    // 0x1428e70a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9345;

    // 0x1428e70c6: or rdx, r13
    rdx = v10225;

    // 0x1428e70dd: imul rax, rdx
    rax = v10610;

    // 0x1428e70ee: mov r9, rdx
    r9 = v10618;

    // 0x1428e70fb: imul rax, rcx
    rax = v10628;

    // 0x1428e710c: mov r10, rcx
    r10 = v10636;

    // 0x1428e7122: mov r12, r8
    r12 = v10337;

    // 0x1428e7146: imul rsi, rcx
    rsi = v10686;

    // 0x1428e715e: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v8324;

    // 0x1428e718d: mov r15, qword ptr [rbp - 0x98]
    r15 = v9435;

    // 0x1428e7194: mov rsi, r15
    rsi = v10772;

    // 0x1428e719e: mov rcx, rsi
    rcx = v10783;

    // 0x1428e71a5: mov rbx, rsi
    rbx = v10783;

    // 0x1428e71b9: mov r8, r15
    r8 = v10772;

    // 0x1428e71c3: mov rcx, r8
    rcx = v10823;

    // 0x1428e71ca: mov rax, r8
    rax = v10823;

    // 0x1428e71ec: mov rsi, r15
    rsi = v10772;

    // 0x1428e71f6: mov rcx, rsi
    rcx = v10885;

    // 0x1428e71fd: mov rdi, rsi
    rdi = v10885;

    // 0x1428e721b: mov rsi, r15
    rsi = v10772;

    // 0x1428e7225: mov rcx, rsi
    rcx = v10943;

    // 0x1428e722c: mov r8, rsi
    r8 = v10943;

    // 0x1428e725a: imul r9, qword ptr [r14 + 0x88]
    r9 = v7935;

    // 0x1428e72a2: mov r8, r15
    r8 = v10772;

    // 0x1428e72ac: mov rcx, r8
    rcx = v11093;

    // 0x1428e72b3: mov rbx, r8
    rbx = v11093;

    // 0x1428e72de: mov rdi, rax
    rdi = v11154;

    // 0x1428e72f2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8968;

    // 0x1428e72f9: xor rsi, rax
    rsi = v11174;

    // 0x1428e7300: mov rcx, rsi
    rcx = v11185;

    // 0x1428e7307: mov r8, rsi
    r8 = v11185;

    // 0x1428e731c: mov rcx, r8
    rcx = v11225;

    // 0x1428e732a: mov r14, qword ptr [rbp - 0x60]
    r14 = v8792;

    // 0x1428e733b: sub rsi, rdx
    rsi = v11258;

    // 0x1428e733e: imul rsi, r14
    rsi = v11260;

    // 0x1428e7342: add rsi, rdx
    rsi = v11268;

    // 0x1428e735f: mov r8, r15
    r8 = v10772;

    // 0x1428e7369: mov rcx, r8
    rcx = v11309;

    // 0x1428e7370: mov rdi, r8
    rdi = v11309;

    // 0x1428e737a: mov r11, qword ptr [rbp - 8]
    r11 = v10056;

    // 0x1428e7382: add rax, rsi
    rax = v11272;

    // 0x1428e73ab: imul rdx, r13
    rdx = v11383;

    // 0x1428e73af: mov rcx, rdi
    rcx = v11363;

    // 0x1428e73c5: mov r10, qword ptr [rbp - 0x68]
    r10 = v9832;

    // 0x1428e73cd: lea rbx, [rdx + rdi]
    rbx = v11402;

    // 0x1428e73e1: imul rsi, qword ptr [rbp - 0x70]
    rsi = v11452;

    // 0x1428e73f0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9699;

    // 0x1428e73f7: xor r9, r8
    r9 = v11464;

    // 0x1428e73fe: mov rcx, r9
    rcx = v11475;

    // 0x1428e7405: mov r15, r9
    r15 = v11475;

    // 0x1428e7424: mov rcx, r15
    rcx = v11515;

    // 0x1428e742d: sub rcx, rdi
    rcx = v11543;

    // 0x1428e7440: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8607;

    // 0x1428e7444: mov rcx, qword ptr [rdi]
    rcx = v8644;

    // 0x1428e7469: add rbx, rax
    rbx = v11614;

    // 0x1428e7470: mov rax, qword ptr [rbp - 0x78]
    rax = v10201;

    // 0x1428e7479: mov rax, qword ptr [rdi + 8]
    rax = v7915;

    // 0x1428e7492: or rdx, rcx
    rdx = v11651;

    // 0x1428e74b1: sub rsi, rax
    rsi = v11677;

    // 0x1428e74b8: imul rsi, r14
    rsi = v11687;

    // 0x1428e74bc: lea rcx, [rsi + rax]
    rcx = v11706;

    // 0x1428e74c7: add rcx, r9
    rcx = v11710;

    // 0x1428e74ca: add r9, rsi
    r9 = v11706;

    // 0x1428e74ee: mov rdx, r9
    rdx = v11767;

    // 0x1428e74f1: sub rdx, rax
    rdx = v11775;

    // 0x1428e7505: imul rsi, r13
    rsi = v11785;

    // 0x1428e750f: add rdx, r9
    rdx = v11811;

    // 0x1428e7516: add rcx, rdx
    rcx = v11803;

    // 0x1428e7519: sub r9, rdx
    r9 = v11811;

    // 0x1428e751c: imul r9, qword ptr [rbp - 0x38]
    r9 = v11839;

    // 0x1428e7524: mov r10, rdi
    r10 = v11577;

    // 0x1428e752b: mov rcx, r14
    rcx = v11251;

    // 0x1428e754a: mov rax, rcx
    rax = v11865;

    // 0x1428e7550: mov r8, rax
    r8 = v11879;

    // 0x1428e7553: add rdx, rdi
    rdx = v11871;

    // 0x1428e755a: mov r11, r14
    r11 = v11251;

    // 0x1428e7565: add rsi, rdx
    rsi = v11886;

    // 0x1428e7568: add r8, r13
    r8 = v11861;

    // 0x1428e7586: mov rax, r13
    rax = v11861;

    // 0x1428e758c: mov rdi, rax
    rdi = v11940;

    // 0x1428e758f: add rdx, r10
    rdx = v11932;

    // 0x1428e7596: add r14, rdx
    r14 = v11947;

    // 0x1428e75b1: mov rax, rcx
    rax = v11865;

    // 0x1428e75b7: mov r10, rax
    r10 = v11977;

    // 0x1428e75ba: add rdx, r12
    rdx = v11969;

    // 0x1428e75c1: add r11, rdx
    r11 = v11984;

    // 0x1428e75c4: add rdi, rax
    rdi = v11977;

    // 0x1428e75ca: mov rax, qword ptr [rbp - 8]
    rax = v10056;

    // 0x1428e75d6: add r8, rdi
    r8 = v12026;

    // 0x1428e75dc: sub r10, rdi
    r10 = v11982;

    // 0x1428e75df: sbb r11, r14
    r11 = v11996;

    // 0x1428e75e2: mov rcx, r11
    rcx = v12054;

    // 0x1428e75e5: mov rax, qword ptr [rbp - 0x20]
    rax = v10094;

    // 0x1428e75ed: mov r14, r10
    r14 = v12046;

    // 0x1428e75f4: add r8, r14
    r8 = v12072;

    // 0x1428e75fa: mov r12, qword ptr [rbp - 0x58]
    r12 = v8607;

    // 0x1428e760a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v7949;

    // 0x1428e7637: mov rdx, qword ptr [r12 + 0x170]
    rdx = v7971;

    // 0x1428e765b: mov rax, qword ptr [rbp - 0xc0]
    rax = v9165;

    // 0x1428e7662: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9192;

    // 0x1428e7669: mov rax, qword ptr [rdx + rax]
    rax = v5844;

    // 0x1428e768c: mov rax, r13
    rax = v11861;

    // 0x1428e7692: add rdx, r15
    rdx = v12204;

    // 0x1428e7699: add rbx, rdx
    rbx = v12217;

    // 0x1428e769c: add rax, r10
    rax = v12046;

    // 0x1428e76a2: sub rax, r14
    rax = v12237;

    // 0x1428e76a5: sbb rbx, rcx
    rbx = v12245;

    // 0x1428e76a8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10114;

    // 0x1428e76b4: add r8, rax
    r8 = v12275;

    // 0x1428e76c4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10700;

    // 0x1428e76c8: mov r15, qword ptr [rbp - 0x128]
    r15 = v10751;

    // 0x1428e76d3: sub r10, r14
    r10 = v12046;

    // 0x1428e76d6: sbb r11, rcx
    r11 = v12054;

    // 0x1428e76d9: sub r10, rax
    r10 = v12312;

    // 0x1428e76dc: sbb r11, rbx
    r11 = v12320;

    // 0x1428e76df: mov rax, qword ptr [rbp - 0x48]
    rax = v11622;

    // 0x1428e76ec: mov rax, qword ptr [rbp - 0x30]
    rax = v10346;

    // 0x1428e76f8: add r10, r8
    r10 = v12279;

    // 0x1428e7716: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9699;

    // 0x1428e7721: mov r8, qword ptr [rbp - 0x130]
    r8 = v10366;

    // 0x1428e7728: or r8, qword ptr [rbp - 8]
    r8 = v10056;

    // 0x1428e773a: mov rax, r8
    rax = v12435;

    // 0x1428e7741: add rax, rdx
    rax = v12422;

    // 0x1428e774c: mov rdx, rdi
    rdx = v12420;

    // 0x1428e7757: mov r14, qword ptr [rbp - 0xf8]
    r14 = v12107;

    // 0x1428e775e: add rcx, r14
    rcx = v12471;

    // 0x1428e7761: add rcx, r8
    rcx = v12473;

    // 0x1428e7764: add rdx, r8
    rdx = v12455;

    // 0x1428e7767: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10225;

    // 0x1428e776b: imul rcx, rsi
    rcx = v12481;

    // 0x1428e776f: add rax, rcx
    rax = v12499;

    // 0x1428e7772: sub rdx, rcx
    rdx = t14;

    // 0x1428e7775: imul rdx, qword ptr [rbp - 0x40]
    rdx = v12511;

    // 0x1428e777a: add rdx, rax
    rdx = t15;

    // 0x1428e7782: mov rax, qword ptr [rbp - 0x148]
    rax = v10457;

    // 0x1428e778e: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10495;

    // 0x1428e7795: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12094;

    // 0x1428e77a0: mov rax, qword ptr [rbp - 0x138]
    rax = v10474;

    // 0x1428e77aa: add rdx, rcx
    rdx = v12559;

    // 0x1428e77ad: add rdx, qword ptr [rbp - 0x150]
    rdx = v10516;

    // 0x1428e77b4: mov r15, r12
    r15 = v12092;

    // 0x1428e77c1: mov rax, qword ptr [rbp - 0x120]
    rax = v11008;

    // 0x1428e77d0: mov rax, qword ptr [rbp - 0x118]
    rax = v11023;

    // 0x1428e77df: mov r8, qword ptr [rbp - 0x50]
    r8 = v9243;

    // 0x1428e77ea: or r8, qword ptr [rbp - 0x158]
    r8 = v12638;

    // 0x1428e77ff: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8968;

    // 0x1428e7818: mov rax, r8
    rax = v12662;

    // 0x1428e781f: add rax, rdx
    rax = v12658;

    // 0x1428e7830: mov rdx, rdi
    rdx = v12656;

    // 0x1428e783b: add rcx, r8
    rcx = v12682;

    // 0x1428e783e: add rdx, r8
    rdx = v12682;

    // 0x1428e7846: add rax, rcx
    rax = v12714;

    // 0x1428e7849: sub rdx, rcx
    rdx = v12706;

    // 0x1428e7851: add rdx, rax
    rdx = v12718;

    // 0x1428e785c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v12189;

    // 0x1428e7863: sub r14, r12
    r14 = t16;

    // 0x1428e7866: imul r14, qword ptr [rbp - 0x88]
    r14 = v12759;

    // 0x1428e786e: mov r13, qword ptr [rbp - 0x60]
    r13 = v11251;

    // 0x1428e7872: mov rsi, r13
    rsi = v12771;

    // 0x1428e7875: mov rdi, qword ptr [rbp - 0x108]
    rdi = v12120;

    // 0x1428e7898: mov rax, rsi
    rax = v12777;

    // 0x1428e789e: mov r9, rax
    r9 = v12791;

    // 0x1428e78a1: add rdx, rcx
    rdx = v12783;

    // 0x1428e78a4: mov r11, r13
    r11 = v12771;

    // 0x1428e78a7: mov rbx, qword ptr [rbp - 0x110]
    rbx = v12133;

    // 0x1428e78b6: add r10, rdx
    r10 = v12798;

    // 0x1428e78b9: add r14, r12
    r14 = t17;

    // 0x1428e78bc: mov rax, rdi
    rax = v12775;

    // 0x1428e78bf: add r9, rdi
    r9 = v12775;

    // 0x1428e78e0: mov rdi, rax
    rdi = v12860;

    // 0x1428e78e3: add rdx, rcx
    rdx = v12854;

    // 0x1428e78e6: mov rax, rbx
    rax = v12808;

    // 0x1428e78ed: add rax, rdx
    rax = v12867;

    // 0x1428e78f0: mov r8, rax
    r8 = v12881;

    // 0x1428e790b: mov rax, rsi
    rax = v12777;

    // 0x1428e7911: add rdx, rcx
    rdx = v12893;

    // 0x1428e7918: add r11, rdx
    r11 = v12906;

    // 0x1428e791b: add rdi, rax
    rdi = v12901;

    // 0x1428e7921: mov rsi, qword ptr [rbp - 8]
    rsi = v10056;

    // 0x1428e792d: add r9, rdi
    r9 = v12948;

    // 0x1428e7933: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10094;

    // 0x1428e7937: or rcx, qword ptr [rbp - 0x28]
    rcx = v12968;

    // 0x1428e793f: sub rax, rdi
    rax = v12901;

    // 0x1428e7942: sbb r11, r8
    r11 = v12918;

    // 0x1428e794c: mov r8, rdx
    r8 = v13005;

    // 0x1428e794f: or r8, r11
    r8 = v13000;

    // 0x1428e7952: add rax, r9
    rax = v12952;

    // 0x1428e7963: mov rax, rsi
    rax = v12942;

    // 0x1428e7966: or rax, r13
    rax = v12771;

    // 0x1428e7969: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12146;

    // 0x1428e797f: add rdx, rcx
    rdx = v13065;

    // 0x1428e7982: mov rsi, r12
    rsi = v12757;

    // 0x1428e7985: sub rsi, rcx
    rsi = v13085;

    // 0x1428e7996: add rsi, rcx
    rsi = v13087;

    // 0x1428e7999: imul rsi, qword ptr [rbp - 0x18]
    rsi = v10225;

    // 0x1428e799e: add rdx, rsi
    rdx = v13109;

    // 0x1428e79a4: imul rcx, qword ptr [rbp - 0x40]
    rcx = v13121;

    // 0x1428e79ac: mov r9, r13
    r9 = v12771;

    // 0x1428e79af: mov rbx, r13
    rbx = v12771;

    // 0x1428e79b2: mov r13, qword ptr [rbp - 0x78]
    r13 = v12159;

    // 0x1428e79d2: mov rax, r9
    rax = v13147;

    // 0x1428e79d8: mov rdi, rax
    rdi = v13161;

    // 0x1428e79db: add rdx, r10
    rdx = v13153;

    // 0x1428e79de: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12172;

    // 0x1428e79ea: add r11, rdx
    r11 = v13168;

    // 0x1428e79ed: add rdi, r13
    rdi = v13145;

    // 0x1428e7a0b: mov rax, r13
    rax = v13145;

    // 0x1428e7a11: mov r10, rax
    r10 = v13220;

    // 0x1428e7a14: add rdx, r15
    rdx = v13212;

    // 0x1428e7a1b: add r14, rdx
    r14 = v13227;

    // 0x1428e7a36: mov rax, r9
    rax = v13147;

    // 0x1428e7a3c: mov r9, rax
    r9 = v13257;

    // 0x1428e7a3f: add rdx, r15
    rdx = v13249;

    // 0x1428e7a46: add rbx, rdx
    rbx = v13264;

    // 0x1428e7a49: add r10, rax
    r10 = v13257;

    // 0x1428e7a4f: mov r15, qword ptr [rbp - 8]
    r15 = v10056;

    // 0x1428e7a5b: add rdi, r10
    rdi = v13306;

    // 0x1428e7a61: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8607;

    // 0x1428e7a6c: sub r9, r10
    r9 = v13262;

    // 0x1428e7a6f: sbb rbx, r14
    rbx = v13276;

    // 0x1428e7a72: mov r8, rbx
    r8 = v13347;

    // 0x1428e7a75: mov r12, qword ptr [rbp - 0x20]
    r12 = v10094;

    // 0x1428e7a81: add rdi, r12
    rdi = v13363;

    // 0x1428e7a9f: mov rax, r13
    rax = v13145;

    // 0x1428e7aa5: add rdx, r10
    rdx = v13385;

    // 0x1428e7aa8: mov r10, qword ptr [rbp - 0x10]
    r10 = v12172;

    // 0x1428e7ab0: add r10, rdx
    r10 = v13398;

    // 0x1428e7ab3: add rax, r9
    rax = v13339;

    // 0x1428e7ab9: sub rax, r12
    rax = v13420;

    // 0x1428e7abc: sbb r10, r8
    r10 = v13428;

    // 0x1428e7abf: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10114;

    // 0x1428e7acb: add rdi, rax
    rdi = v13458;

    // 0x1428e7ad1: mov rdx, rsi
    rdx = v13326;

    // 0x1428e7ad4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v13018;

    // 0x1428e7adf: sub r9, r12
    r9 = v13339;

    // 0x1428e7ae2: sbb rbx, r8
    rbx = v13347;

    // 0x1428e7ae5: sub r9, rax
    r9 = v13493;

    // 0x1428e7ae8: sbb rbx, r10
    rbx = v13501;

    // 0x1428e7aeb: mov rax, qword ptr [rbp - 0x30]
    rax = v10346;

    // 0x1428e7af7: add r9, rdi
    r9 = v13462;

    // 0x1428e7afd: mov r12, rdx
    r12 = v13478;

    // 0x1428e7b26: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11154;

    // 0x1428e7b3b: sub rax, rcx
    rax = v13602;

    // 0x1428e7b3e: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11251;

    // 0x1428e7b42: imul rax, rbx
    rax = v13604;

    // 0x1428e7b46: add rax, rcx
    rax = v13614;

    // 0x1428e7b49: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11225;

    // 0x1428e7b64: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11363;

    // 0x1428e7b6e: sub rdx, rcx
    rdx = v13652;

    // 0x1428e7b71: mov rsi, rdx
    rsi = v13660;

    // 0x1428e7b92: mov r8, qword ptr [rbp - 0x68]
    r8 = v9832;

    // 0x1428e7b9d: sub rsi, rcx
    rsi = v13695;

    // 0x1428e7ba0: mov r9, qword ptr [rbp - 0x90]
    r9 = v11579;

    // 0x1428e7ba7: sub rsi, rdx
    rsi = v13703;

    // 0x1428e7bbd: mov rsi, r9
    rsi = v13711;

    // 0x1428e7bc0: add rax, rcx
    rax = v13739;

    // 0x1428e7bc3: add rax, rdx
    rax = v13749;

    // 0x1428e7bd3: mov r9, qword ptr [rbp - 0x38]
    r9 = v10199;

    // 0x1428e7bd7: imul rdi, r9
    rdi = v13731;

    // 0x1428e7bff: mov r10, qword ptr [rbp - 0xc8]
    r10 = v10728;

    // 0x1428e7c16: add rcx, rax
    rcx = v13826;

    // 0x1428e7c32: mov rax, r11
    rax = v13596;

    // 0x1428e7c39: mov r11, rcx
    r11 = v13865;

    // 0x1428e7c54: add rax, rcx
    rax = v13877;

    // 0x1428e7c57: imul rax, rbx
    rax = v13879;

    // 0x1428e7c6f: sub rcx, rdx
    rcx = v13891;

    // 0x1428e7c7f: imul rsi, qword ptr [rbp - 0x18]
    rsi = v13923;

    // 0x1428e7c98: sub rcx, rdi
    rcx = v13935;

    // 0x1428e7ca8: imul r8, r9
    r8 = v13967;

    // 0x1428e7cac: mov rcx, r11
    rcx = v13869;

    // 0x1428e7caf: add rcx, r10
    rcx = v13814;

    // 0x1428e7cb5: add rcx, rdx
    rcx = v13989;

    // 0x1428e7cbb: add rcx, rdi
    rcx = v14005;

    // 0x1428e7cd9: pop rbp
    rbp = v7957;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v13781;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v13834;

    // 0x14038d534: mov rsp, r12
    rsp = v13551;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t18;
    zmm0 = t19;
    zmm0 = t20;
    zmm0 = t21;
    zmm0 = t22;
    zmm0 = t23;

    // 0x14038d56b: mov r12, rsp
    r12 = v14077;

    // 0x141ae787e: mov rbp, rsp
    rbp = v15169;

    // 0x141ae7888: mov rax, qword ptr [r12]
    rax = v15109;

    // 0x141ae78b3: mov rbx, qword ptr [r12 + 0x198]
    rbx = v15130;

    // 0x141ae78fb: mov rax, r14
    rax = v15294;

    // 0x141ae791a: movups xmm5, xmmword ptr [r12 + 0x20]
    zmm5 = 0x0;

    // 0x141ae7927: add r8, rcx
    r8 = v15341;

    // 0x141ae792a: mov rax, qword ptr [r12 + 0x30]
    rax = v12523;

    // 0x141ae7933: movups xmm2, xmmword ptr [r12 + 0x38]
    zmm2 = 0x0;

    // 0x141ae7939: movups xmm1, xmmword ptr [r12 + 0x68]
    zmm1 = 0x0;

    // 0x141ae7948: movups xmm7, xmmword ptr [r12 + 0xc8]
    zmm7 = 0x0;

    // 0x141ae7951: movups xmm4, xmmword ptr [r12 + 0x110]
    zmm4 = 0x0;

    // 0x141ae795a: movups xmm3, xmmword ptr [r12 + 0x140]
    zmm3 = 0x0;

    // 0x141ae7963: movups xmm6, xmmword ptr [r12 + 0x188]
    zmm6 = 0x0;

    // 0x141ae7971: mov rdx, qword ptr [r12 + 0x50]
    rdx = v12542;

    // 0x141ae7976: mov r15, qword ptr [r12 + 0x88]
    r15 = v12610;

    // 0x141ae79b2: mov rax, qword ptr [r12 + 0xf8]
    rax = v12826;

    // 0x141ae79c2: mov rsi, qword ptr [r12 + 0x120]
    rsi = v7957;

    // 0x141ae79ce: mov rsi, qword ptr [r12 + 0x150]
    rsi = v8337;

    // 0x141ae79da: mov r13, qword ptr [r12 + 0x158]
    r13 = v7967;

    // 0x141ae7a4c: mov r9, r14
    r9 = v15294;

    // 0x141ae7a66: add r8, r11
    r8 = v15594;

    // 0x141ae7a84: mov r8, r14
    r8 = v15294;

    // 0x141ae7a9e: add rdx, r9
    rdx = v15656;

    // 0x141ae7abc: mov rdx, r14
    rdx = v15294;

    // 0x141ae7ad6: add rax, r8
    rax = v15718;

    // 0x141ae7af4: mov rcx, r14
    rcx = v15294;

    // 0x141ae7b12: add rax, rdx
    rax = v15791;

    // 0x141ae7b30: mov rcx, r14
    rcx = v15294;

    // 0x141ae7b4a: mov r8, r10
    r8 = v15230;

    // 0x141ae7b54: add rax, rdx
    rax = v15853;

    // 0x141ae7b85: mov r10, rbx
    r10 = v15232;

    // 0x141ae7bb8: mov r12, r15
    r12 = v15957;

    // 0x141ae7bc8: mov r13, qword ptr [rbp - 0xc0]
    r13 = v15427;

    // 0x141ae7beb: mov r11, rcx
    r11 = v15985;

    // 0x141ae7bff: add rdx, r15
    rdx = v16046;

    // 0x141ae7c2b: mov r12, rdi
    r12 = v15912;

    // 0x141ae7c36: add rcx, rdx
    rcx = v16112;

    // 0x141ae7c4d: add rcx, rdx
    rcx = v16159;

    // 0x141ae7c5a: mov rdx, r15
    rdx = v16093;

    // 0x141ae7c67: mov rdi, r15
    rdi = v16093;

    // 0x141ae7cdc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v15230;

    // 0x141ae7ce3: mov rbx, r8
    rbx = v16371;

    // 0x141ae7d07: mov r12, rcx
    r12 = v16400;

    // 0x141ae7d0a: mov rsi, rcx
    rsi = v16400;

    // 0x141ae7d0d: xor r12, r15
    r12 = v16404;

    // 0x141ae7d14: mov rcx, r12
    rcx = v16417;

    // 0x141ae7d1b: mov rdx, r12
    rdx = v16417;

    // 0x141ae7d43: mov r15, rsi
    r15 = v16408;

    // 0x141ae7d46: xor r15, rax
    r15 = v16467;

    // 0x141ae7d4d: mov rcx, r15
    rcx = v16478;

    // 0x141ae7d54: mov rdi, r15
    rdi = v16478;

    // 0x141ae7d7f: mov r15, rsi
    r15 = v16408;

    // 0x141ae7d82: mov r13, rsi
    r13 = v16408;

    // 0x141ae7d89: xor r15, rdx
    r15 = v16534;

    // 0x141ae7d90: mov rcx, r15
    rcx = v16558;

    // 0x141ae7d97: mov r12, r15
    r12 = v16558;

    // 0x141ae7de2: mov r10, r8
    r10 = v16371;

    // 0x141ae7dfe: mov rax, r13
    rax = v16538;

    // 0x141ae7e01: xor rax, r8
    rax = v16683;

    // 0x141ae7e08: mov rcx, rax
    rcx = v16694;

    // 0x141ae7e0f: mov r13, rax
    r13 = v16694;

    // 0x141ae7e46: mov r8, rcx
    r8 = v16764;

    // 0x141ae7e50: add r12, r11
    r12 = v16788;

    // 0x141ae7e53: sub r12, rdx
    r12 = v16796;

    // 0x141ae7e59: add r15, rdx
    r15 = v16812;

    // 0x141ae7e5c: mov r11, qword ptr [rbp - 0x70]
    r11 = v15912;

    // 0x141ae7e64: add r15, r12
    r15 = v16820;

    // 0x141ae7e71: mov rsi, qword ptr [rbp - 0x50]
    rsi = v15923;

    // 0x141ae7e78: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15401;

    // 0x141ae7e7f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15444;

    // 0x141ae7e83: sub rcx, rdx
    rcx = t24;

    // 0x141ae7e86: add rcx, rax
    rcx = t25;

    // 0x141ae7e93: add rax, rcx
    rax = t26;

    // 0x141ae7e9a: add rax, rdx
    rax = v16855;

    // 0x141ae7eb5: mov rdi, rsi
    rdi = v16844;

    // 0x141ae7ef0: add rdx, rcx
    rdx = v16958;

    // 0x141ae7ef3: mov r8, qword ptr [rbp - 0x18]
    r8 = v15290;

    // 0x141ae7efb: sub rdx, rsi
    rdx = v16970;

    // 0x141ae7f01: add rax, rsi
    rax = v16992;

    // 0x141ae7f08: add rax, rdx
    rax = v17000;

    // 0x141ae7f18: mov rdx, r10
    rdx = v16658;

    // 0x141ae7f1b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v15457;

    // 0x141ae7f1f: sub rdx, rsi
    rdx = t27;

    // 0x141ae7f22: add rdx, rcx
    rdx = t28;

    // 0x141ae7f2f: add rcx, rdx
    rcx = t29;

    // 0x141ae7f36: add rcx, rsi
    rcx = v17031;

    // 0x141ae7f54: mov rcx, r14
    rcx = v15294;

    // 0x141ae7f6e: add rax, rdx
    rax = v17117;

    // 0x141ae7f8c: mov rcx, r14
    rcx = v15294;

    // 0x141ae7fa6: add rax, rdx
    rax = v17187;

    // 0x141ae7fc4: mov rcx, r14
    rcx = v15294;

    // 0x141ae7fde: add rax, rdx
    rax = v17257;

    // 0x141ae7ffc: mov rcx, r14
    rcx = v15294;

    // 0x141ae8016: add rax, rdx
    rax = v17327;

    // 0x141ae8034: mov rcx, r14
    rcx = v15294;

    // 0x141ae804e: add rax, rdx
    rax = v17397;

    // 0x141ae806c: mov rcx, r14
    rcx = v15294;

    // 0x141ae8086: add rax, rdx
    rax = v17467;

    // 0x141ae80a4: mov rcx, r14
    rcx = v15294;

    // 0x141ae80be: add rax, rdx
    rax = v17537;

    // 0x141ae80f0: mov r12, r8
    r12 = v16978;

    // 0x141ae80f6: add rcx, rax
    rcx = v17607;

    // 0x141ae8103: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15470;

    // 0x141ae8107: mov rsi, rdx
    rsi = v17625;

    // 0x141ae810a: and rsi, rdi
    rsi = t30;

    // 0x141ae810d: mov r13, rdx
    r13 = v17625;

    // 0x141ae8110: shr r13, 0x24
    r13 = t31;

    // 0x141ae8119: lea r8, [rdx + rax]
    r8 = t32;

    // 0x141ae811d: and r8, rdi
    r8 = t33;

    // 0x141ae8123: mov r9d, r13d
    r9 = t34;

    // 0x141ae8126: adc r9d, 0
    r9 = t35;

    // 0x141ae812a: shl r9, 0x24
    r9 = t36;

    // 0x141ae812e: or r9, r8
    r9 = t37;

    // 0x141ae8131: mov rax, qword ptr [rbp - 0x48]
    rax = v15260;

    // 0x141ae8135: or rax, r11
    rax = v17690;

    // 0x141ae813f: mov r8, r10
    r8 = v17699;

    // 0x141ae8142: sub r8, r9
    r8 = t38;

    // 0x141ae8145: imul r8, rax
    r8 = v17703;

    // 0x141ae8149: lea r11, [rdx + 0x14e]
    r11 = t39;

    // 0x141ae8150: and r11, rdi
    r11 = t40;

    // 0x141ae8156: mov ebx, r13d
    rbx = t41;

    // 0x141ae8159: adc ebx, 0
    rbx = t42;

    // 0x141ae816a: shl rbx, 0x24
    rbx = t43;

    // 0x141ae816e: or rbx, r11
    rbx = t44;

    // 0x141ae8171: mov rsi, r10
    rsi = v17699;

    // 0x141ae8174: mov r11, r10
    r11 = v17699;

    // 0x141ae8177: sub r11, rbx
    r11 = t45;

    // 0x141ae817a: imul r11, rax
    r11 = v17783;

    // 0x141ae8183: add rdx, rcx
    rdx = t46;

    // 0x141ae8186: and rdx, rdi
    rdx = t47;

    // 0x141ae818c: adc r13d, 0
    r13 = t48;

    // 0x141ae8190: shl r13, 0x24
    r13 = t49;

    // 0x141ae8194: or r13, rdx
    r13 = t50;

    // 0x141ae8197: sub rsi, r13
    rsi = t51;

    // 0x141ae819a: imul rsi, rax
    rsi = v17843;

    // 0x141ae81ac: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15357;

    // 0x141ae81b0: mov rdi, rdx
    rdi = v17868;

    // 0x141ae81b3: xor rdi, rsi
    rdi = t52;

    // 0x141ae81b6: imul rdi, rsi
    rdi = t53;

    // 0x141ae81ba: mov rcx, rdi
    rcx = v17879;

    // 0x141ae81bd: shr rcx, 0x3c
    rcx = t54;

    // 0x141ae81c1: mov rax, rdi
    rax = v17879;

    // 0x141ae81c4: shr rax, 0x20
    rax = t55;

    // 0x141ae81c8: shr rax, cl
    rax = t56;

    // 0x141ae81d5: mov r15, rdx
    r15 = v17868;

    // 0x141ae81d8: xor r15, r14
    r15 = t57;

    // 0x141ae81db: imul r15, r14
    r15 = t58;

    // 0x141ae81df: mov rcx, r15
    rcx = v17919;

    // 0x141ae81e2: shr rcx, 0x3c
    rcx = t59;

    // 0x141ae81e6: mov r10, r15
    r10 = v17919;

    // 0x141ae81e9: shr r10, 0x20
    r10 = t60;

    // 0x141ae81ed: shr r10, cl
    r10 = t61;

    // 0x141ae81f0: xor rax, rdi
    rax = t62;

    // 0x141ae81f3: imul rax, rsi
    rax = t63;

    // 0x141ae81f7: xor r10, r15
    r10 = t64;

    // 0x141ae81fa: imul r10, r14
    r10 = t65;

    // 0x141ae8208: mov r14, rdx
    r14 = v17868;

    // 0x141ae820b: xor r14, rdi
    r14 = t66;

    // 0x141ae820e: imul r14, rdi
    r14 = t67;

    // 0x141ae8212: mov rcx, r14
    rcx = v17981;

    // 0x141ae8215: shr rcx, 0x3c
    rcx = t68;

    // 0x141ae8219: mov rsi, r14
    rsi = v17981;

    // 0x141ae821c: shr rsi, 0x20
    rsi = t69;

    // 0x141ae8220: shr rsi, cl
    rsi = t70;

    // 0x141ae8223: xor rsi, r14
    rsi = t71;

    // 0x141ae8226: imul rsi, rdi
    rsi = t72;

    // 0x141ae822a: xor rsi, rax
    rsi = t73;

    // 0x141ae8237: mov r14, rdx
    r14 = v17868;

    // 0x141ae823a: xor r14, rdi
    r14 = t74;

    // 0x141ae823d: imul r14, rdi
    r14 = t75;

    // 0x141ae8241: mov rcx, r14
    rcx = v18039;

    // 0x141ae8244: shr rcx, 0x3c
    rcx = t76;

    // 0x141ae8248: mov r15, r14
    r15 = v18039;

    // 0x141ae824b: shr r15, 0x20
    r15 = t77;

    // 0x141ae824f: shr r15, cl
    r15 = t78;

    // 0x141ae825c: xor rcx, rsi
    rcx = t79;

    // 0x141ae825f: xor r15, r14
    r15 = t80;

    // 0x141ae8262: imul r15, rdi
    r15 = t81;

    // 0x141ae8266: xor r15, rax
    r15 = t82;

    // 0x141ae8273: xor rdi, r15
    rdi = t83;

    // 0x141ae8276: xor r10, rax
    r10 = t84;

    // 0x141ae828a: add rsi, r10
    rsi = t85;

    // 0x141ae8290: or rdi, rcx
    rdi = t86;

    // 0x141ae8293: sete r15b
    r15 = t87;

    // 0x141ae82a1: xor rdx, rdi
    rdx = t88;

    // 0x141ae82a4: imul rdx, rdi
    rdx = t89;

    // 0x141ae82a8: mov rcx, rdx
    rcx = v18157;

    // 0x141ae82ab: shr rcx, 0x3c
    rcx = t90;

    // 0x141ae82af: mov r14, rdx
    r14 = v18157;

    // 0x141ae82b2: shr r14, 0x20
    r14 = t91;

    // 0x141ae82b6: shr r14, cl
    r14 = t92;

    // 0x141ae82b9: xor r14, rdx
    r14 = t93;

    // 0x141ae82bc: imul r14, rdi
    r14 = t94;

    // 0x141ae82c0: xor r14, rax
    r14 = t95;

    // 0x141ae82e3: sete cl
    rcx = t96;

    // 0x141ae82e6: mov r10, rcx
    r10 = v18236;

    // 0x141ae82f3: mov r8, r9
    r8 = v18234;

    // 0x141ae82f6: xor r8, rax
    r8 = v18240;

    // 0x141ae82fd: mov rcx, r8
    rcx = v18251;

    // 0x141ae8304: mov rdi, r8
    rdi = v18251;

    // 0x141ae830e: and r10d, r15d
    r10 = t97;

    // 0x141ae8329: mov r8, r9
    r8 = v18234;

    // 0x141ae832c: xor r8, rax
    r8 = v18310;

    // 0x141ae8333: mov rcx, r8
    rcx = v18321;

    // 0x141ae833a: mov r11, r8
    r11 = v18321;

    // 0x141ae834b: imul rsi, r10
    rsi = t98;

    // 0x141ae834f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15923;

    // 0x141ae8366: sub r8, rsi
    r8 = t99;

    // 0x141ae8395: mov r11, r9
    r11 = v18234;

    // 0x141ae8398: xor r11, rax
    r11 = v18436;

    // 0x141ae839f: mov rcx, r11
    rcx = v18447;

    // 0x141ae83a6: mov rbx, r11
    rbx = v18447;

    // 0x141ae83cc: mov rbx, rcx
    rbx = v18511;

    // 0x141ae83dd: mov r11, r9
    r11 = v18234;

    // 0x141ae83e0: xor r11, rax
    r11 = v18526;

    // 0x141ae83e7: mov rcx, r11
    rcx = v18537;

    // 0x141ae83ee: mov r14, r11
    r14 = v18537;

    // 0x141ae8431: mov r11, r9
    r11 = v18234;

    // 0x141ae8434: xor r11, rax
    r11 = v18630;

    // 0x141ae843b: mov rcx, r11
    rcx = v18641;

    // 0x141ae8442: mov r14, r11
    r14 = v18641;

    // 0x141ae8456: add r8, rsi
    r8 = v18361;

    // 0x141ae8459: sub r14, r8
    r14 = t100;

    // 0x141ae8466: add rcx, r14
    rcx = t101;

    // 0x141ae8477: add rcx, r8
    rcx = v18688;

    // 0x141ae847e: mov rax, qword ptr [rbp - 0x10]
    rax = v17851;

    // 0x141ae8491: sub rax, rcx
    rax = t102;

    // 0x141ae84e8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v18221;

    // 0x141ae859f: mov rax, rdi
    rax = v19218;

    // 0x141ae85a9: mov rcx, rax
    rcx = v19236;

    // 0x141ae85b0: mov r10, rax
    r10 = v19236;

    // 0x141ae85c4: mov rsi, rdi
    rsi = v19218;

    // 0x141ae85ce: mov rcx, rsi
    rcx = v19276;

    // 0x141ae85d5: mov r11, rsi
    r11 = v19276;

    // 0x141ae8607: mov rsi, rdi
    rsi = v19218;

    // 0x141ae8611: mov rcx, rsi
    rcx = v19354;

    // 0x141ae8618: mov r10, rsi
    r10 = v19354;

    // 0x141ae864d: mov rcx, rdi
    rcx = v19426;

    // 0x141ae8654: mov rsi, rdi
    rsi = v19426;

    // 0x141ae869b: mov r12, qword ptr [rbp - 0x40]
    r12 = v18763;

    // 0x141ae86a3: mov rax, qword ptr [rbp - 0x20]
    rax = v18738;

    // 0x141ae86a7: add rax, r12
    rax = v19556;

    // 0x141ae86b4: sub rsi, rax
    rsi = t103;

    // 0x141ae86c1: mov r14, qword ptr [rbp - 0xf0]
    r14 = v16093;

    // 0x141ae86c8: mov rax, r14
    rax = v19578;

    // 0x141ae86cb: xor rax, r8
    rax = v19576;

    // 0x141ae86d2: mov rcx, rax
    rcx = v19589;

    // 0x141ae86d9: mov rdi, rax
    rdi = v19589;

    // 0x141ae86ed: mov r10, r14
    r10 = v19578;

    // 0x141ae86f0: xor r10, rdx
    r10 = v19618;

    // 0x141ae86f7: mov rcx, r10
    rcx = v19629;

    // 0x141ae86fe: mov r11, r10
    r11 = v19629;

    // 0x141ae8716: mov r15, qword ptr [rbp - 0x70]
    r15 = v15912;

    // 0x141ae874d: mov rdx, r14
    rdx = v19578;

    // 0x141ae8750: xor rdx, rax
    rdx = v19731;

    // 0x141ae8757: mov rcx, rdx
    rcx = v19742;

    // 0x141ae875e: mov r8, rdx
    r8 = v19742;

    // 0x141ae8793: mov rdx, r14
    rdx = v19578;

    // 0x141ae8796: xor rdx, rbx
    rdx = v19817;

    // 0x141ae879d: mov rcx, rdx
    rcx = v19828;

    // 0x141ae87a4: mov r8, rdx
    r8 = v19828;

    // 0x141ae87e2: mov r8, r14
    r8 = v19578;

    // 0x141ae87e5: xor r8, rax
    r8 = v19917;

    // 0x141ae87ec: mov rcx, r8
    rcx = v19928;

    // 0x141ae87f3: mov rdx, r8
    rdx = v19928;

    // 0x141ae8807: mov r10, qword ptr [rbp - 0x20]
    r10 = v18738;

    // 0x141ae880b: sub rdx, r10
    rdx = t104;

    // 0x141ae880e: sub rdx, r12
    rdx = v19977;

    // 0x141ae8811: sub rdx, rsi
    rdx = v19985;

    // 0x141ae881e: add rdi, rdx
    rdi = t105;

    // 0x141ae882b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v16408;

    // 0x141ae882f: xor rdx, rax
    rdx = v20011;

    // 0x141ae8836: mov rcx, rdx
    rcx = v20022;

    // 0x141ae883d: mov r8, rdx
    r8 = v20022;

    // 0x141ae8860: mov r11, rax
    r11 = v20082;

    // 0x141ae8867: mov rax, r8
    rax = v20062;

    // 0x141ae886a: sub rax, r10
    rax = t106;

    // 0x141ae886d: sub rax, r12
    rax = v20108;

    // 0x141ae8870: sub rax, rsi
    rax = v20116;

    // 0x141ae8873: sub rax, rdi
    rax = v20124;

    // 0x141ae8880: add rcx, rax
    rcx = t107;

    // 0x141ae8883: mov rax, r10
    rax = v19975;

    // 0x141ae8886: add rax, qword ptr [rbp - 0xd8]
    rax = t108;

    // 0x141ae888d: add rax, r12
    rax = v20152;

    // 0x141ae8890: add rax, rsi
    rax = v20160;

    // 0x141ae8893: add rax, rdi
    rax = v20168;

    // 0x141ae8896: mov rdx, rax
    rdx = v20176;

    // 0x141ae8899: mov rax, qword ptr [rbp - 0x60]
    rax = v16764;

    // 0x141ae88a4: mov rbx, rax
    rbx = v20188;

    // 0x141ae88ab: add rdx, rcx
    rdx = v20184;

    // 0x141ae88b2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v18221;

    // 0x141ae88b9: add r9, r10
    r9 = v18858;

    // 0x141ae88c7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v18940;

    // 0x141ae88ce: sub rax, rdx
    rax = v20252;

    // 0x141ae88d1: mov rcx, r9
    rcx = v20233;

    // 0x141ae88d4: sub rcx, rdx
    rcx = v20264;

    // 0x141ae88dc: mov rsi, rax
    rsi = v20256;

    // 0x141ae88df: sub rsi, rdx
    rsi = v20283;

    // 0x141ae88e2: mov rdx, rax
    rdx = v20256;

    // 0x141ae8915: or rdi, rsi
    rdi = v20321;

    // 0x141ae8934: mov r8, qword ptr [rbp - 0x50]
    r8 = v15923;

    // 0x141ae893d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v15204;

    // 0x141ae8944: add rdi, rcx
    rdi = v20399;

    // 0x141ae894f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18716;

    // 0x141ae8953: or rsi, qword ptr [rbp - 0x48]
    rsi = v15260;

    // 0x141ae8957: or rsi, r12
    rsi = v20430;

    // 0x141ae895a: or rsi, qword ptr [rbp - 0x10]
    rsi = v20437;

    // 0x141ae895e: imul rsi, rdi
    rsi = v20411;

    // 0x141ae897b: mov r9, r8
    r9 = v20403;

    // 0x141ae89d2: add rsi, rcx
    rsi = v20599;

    // 0x141ae89d5: add rdx, rcx
    rdx = v20574;

    // 0x141ae89e5: add rdi, rcx
    rdi = v20621;

    // 0x141ae89ed: add rax, rsi
    rax = v20636;

    // 0x141ae89f0: sub rdx, rsi
    rdx = v20611;

    // 0x141ae89f3: sub rdi, rsi
    rdi = v20628;

    // 0x141ae89fa: add rax, rdx
    rax = v20664;

    // 0x141ae89fd: sub rdi, rdx
    rdi = v20656;

    // 0x141ae8a11: add r14, rax
    r14 = v20668;

    // 0x141ae8a14: mov rsi, qword ptr [rbp - 0x28]
    rsi = v18369;

    // 0x141ae8a18: mov r9, rsi
    r9 = v20706;

    // 0x141ae8a1b: mov r11, qword ptr [rbp - 0x110]
    r11 = v15217;

    // 0x141ae8a30: mov rax, r9
    rax = v20712;

    // 0x141ae8a36: mov r8, rax
    r8 = v20720;

    // 0x141ae8a47: add rdx, rax
    rdx = v20729;

    // 0x141ae8a4a: mov r13, qword ptr [rbp - 0x108]
    r13 = v15322;

    // 0x141ae8a59: add rdi, rdx
    rdi = v20733;

    // 0x141ae8a5c: add r8, r11
    r8 = v20710;

    // 0x141ae8a6c: mov rax, r11
    rax = v20710;

    // 0x141ae8a72: mov r10, rax
    r10 = v20779;

    // 0x141ae8a83: add rdx, rax
    rdx = v20788;

    // 0x141ae8a8a: add rcx, rdx
    rcx = v20792;

    // 0x141ae8aa5: mov rax, r9
    rax = v20712;

    // 0x141ae8aab: mov r9, rax
    r9 = v20822;

    // 0x141ae8aae: add rdx, r15
    rdx = v20814;

    // 0x141ae8ab5: add rsi, rdx
    rsi = v20829;

    // 0x141ae8ab8: add r10, rax
    r10 = v20822;

    // 0x141ae8ac7: mov rax, qword ptr [rbp - 0x30]
    rax = v18511;

    // 0x141ae8adf: add r8, r10
    r8 = v20905;

    // 0x141ae8afd: mov rax, r11
    rax = v20710;

    // 0x141ae8b03: add rdx, rbx
    rdx = v20927;

    // 0x141ae8b0a: add r13, rdx
    r13 = v20940;

    // 0x141ae8b0d: sub r9, r10
    r9 = v20827;

    // 0x141ae8b10: sbb rsi, rcx
    rsi = v20841;

    // 0x141ae8b13: add rax, r9
    rax = v20960;

    // 0x141ae8b19: mov r15, qword ptr [rbp - 0x10]
    r15 = v19532;

    // 0x141ae8b25: add r8, rax
    r8 = v20998;

    // 0x141ae8b2b: mov rbx, r13
    rbx = v20994;

    // 0x141ae8b34: mov rdx, qword ptr [rbp - 0x70]
    rdx = v15912;

    // 0x141ae8b53: mov r13, qword ptr [rbp - 0x50]
    r13 = v15923;

    // 0x141ae8b63: sub r9, rax
    r9 = v20960;

    // 0x141ae8b66: sbb rsi, rbx
    rsi = v20968;

    // 0x141ae8b71: add r9, r8
    r9 = v21002;

    // 0x141ae8b81: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20212;

    // 0x141ae8b85: add rcx, rax
    rcx = t109;

    // 0x141ae8b88: add rcx, 0x649af
    rcx = t110;

    // 0x141ae8b93: mov r10, qword ptr [rbp - 0x78]
    r10 = v15086;

    // 0x141ae8ba6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15260;

    // 0x141ae8baa: mov r11, qword ptr [rbp - 0x40]
    r11 = v19691;

    // 0x141ae8bae: or rsi, r11
    rsi = v21211;

    // 0x141ae8bb1: mov r8, qword ptr [rbp - 0x58]
    r8 = v20082;

    // 0x141ae8bb5: mov rax, r8
    rax = v21222;

    // 0x141ae8bb8: mov r9, qword ptr [rbp - 0x60]
    r9 = v20188;

    // 0x141ae8bbc: or rax, r9
    rax = v21226;

    // 0x141ae8bbf: or rsi, rax
    rsi = v21215;

    // 0x141ae8bc2: mov rbx, rax
    rbx = v21228;

    // 0x141ae8bc5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v18716;

    // 0x141ae8bc9: or r12, rdi
    r12 = v21244;

    // 0x141ae8bcc: or r12, rsi
    r12 = v21235;

    // 0x141ae8bcf: or r12, r15
    r12 = v21253;

    // 0x141ae8bdc: imul rax, r12
    rax = v21267;

    // 0x141ae8bed: imul rcx, qword ptr [rbp - 0x118]
    rcx = v15388;

    // 0x141ae8c06: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v15230;

    // 0x141ae8c2c: or rbx, r11
    rbx = v21213;

    // 0x141ae8c33: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v18281;

    // 0x141ae8c3a: mov r14, qword ptr [rbp - 0x28]
    r14 = v18369;

    // 0x141ae8c3e: or rcx, r14
    rcx = v21340;

    // 0x141ae8c41: or rcx, rdi
    rcx = v21344;

    // 0x141ae8c44: or rcx, rbx
    rcx = v21351;

    // 0x141ae8c47: or rcx, r15
    rcx = v21358;

    // 0x141ae8c4a: imul rcx, rdx
    rcx = t111;

    // 0x141ae8c5b: add rdx, rcx
    rdx = t112;

    // 0x141ae8c7d: imul rcx, rax
    rcx = v21423;

    // 0x141ae8ca3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v15427;

    // 0x141ae8cb8: add rax, rcx
    rax = v21445;

    // 0x141ae8cd6: add rax, rsi
    rax = v21452;

    // 0x141ae8ce7: add rcx, rdx
    rcx = v21470;

    // 0x141ae8cee: add rax, rcx
    rax = v21506;

    // 0x141ae8cf1: add rcx, rsi
    rcx = v21452;

    // 0x141ae8cf4: sub rdx, rcx
    rdx = v21494;

    // 0x141ae8d01: add r11, rdx
    r11 = v21534;

    // 0x141ae8d08: add r11, rax
    r11 = v21510;

    // 0x141ae8d0b: mov rsi, r14
    rsi = v21342;

    // 0x141ae8d0e: mov rcx, r14
    rcx = v21342;

    // 0x141ae8d11: mov rdi, qword ptr [rbp - 0x128]
    rdi = v15483;

    // 0x141ae8d26: mov rax, rcx
    rax = v21562;

    // 0x141ae8d2c: mov r8, rax
    r8 = v21570;

    // 0x141ae8d3d: add rdx, rax
    rdx = v21579;

    // 0x141ae8d40: mov r12, qword ptr [rbp - 0x130]
    r12 = v15496;

    // 0x141ae8d4f: add r13, rdx
    r13 = v21583;

    // 0x141ae8d52: add r8, rdi
    r8 = v21560;

    // 0x141ae8d62: mov rax, rdi
    rax = v21560;

    // 0x141ae8d68: mov r9, rax
    r9 = v21629;

    // 0x141ae8d79: add rdx, rax
    rdx = v21638;

    // 0x141ae8d80: add rbx, rdx
    rbx = v21642;

    // 0x141ae8d9b: mov rax, rcx
    rax = v21562;

    // 0x141ae8da1: mov rcx, rax
    rcx = v21672;

    // 0x141ae8da4: add rdx, r14
    rdx = v21664;

    // 0x141ae8dab: add rsi, rdx
    rsi = v21679;

    // 0x141ae8dae: add r9, rax
    r9 = v21672;

    // 0x141ae8db4: mov r15, qword ptr [rbp - 0x78]
    r15 = v15086;

    // 0x141ae8dbf: mov rax, qword ptr [rbp - 0x30]
    rax = v20883;

    // 0x141ae8dcb: add r8, r9
    r8 = v21734;

    // 0x141ae8de9: mov rax, rdi
    rax = v21560;

    // 0x141ae8def: add rdx, r10
    rdx = v21756;

    // 0x141ae8df6: add r12, rdx
    r12 = v21769;

    // 0x141ae8df9: sub rcx, r9
    rcx = v21677;

    // 0x141ae8dfc: sbb rsi, rbx
    rsi = v21691;

    // 0x141ae8dff: add rax, rcx
    rax = v21789;

    // 0x141ae8e05: mov r9, qword ptr [rbp - 0x10]
    r9 = v19532;

    // 0x141ae8e11: add r8, rax
    r8 = v21827;

    // 0x141ae8e17: sub rcx, rax
    rcx = v21789;

    // 0x141ae8e1a: sbb rsi, r12
    rsi = v21797;

    // 0x141ae8e1d: mov rax, qword ptr [rbp - 0x18]
    rax = v21076;

    // 0x141ae8e29: add rcx, r8
    rcx = v21831;

    // 0x141ae8e40: mov r11, qword ptr [rbp - 0xe8]
    r11 = v18881;

    // 0x141ae8e4b: mov rdi, qword ptr [rbp - 0x138]
    rdi = v15509;

    // 0x141ae8e52: sub rax, rdi
    rax = v21904;

    // 0x141ae8e55: mov r13, qword ptr [rbp - 0x28]
    r13 = v18369;

    // 0x141ae8e5d: add rdi, rax
    rdi = v21920;

    // 0x141ae8e6e: sub r11, rdi
    r11 = v21902;

    // 0x141ae8e76: sub rdx, rdi
    rdx = v21934;

    // 0x141ae8e79: add rdi, r11
    rdi = v21946;

    // 0x141ae8e7c: sub rdx, r11
    rdx = v21950;

    // 0x141ae8e7f: add r11, rax
    r11 = v21920;

    // 0x141ae8e86: add rdi, rdx
    rdi = v21982;

    // 0x141ae8e89: add r11, rdx
    r11 = v21982;

    // 0x141ae8e94: add r11, rdi
    r11 = v21986;

    // 0x141ae8e97: mov r8, r13
    r8 = v21918;

    // 0x141ae8e9a: mov r9, qword ptr [rbp - 0x140]
    r9 = v15522;

    // 0x141ae8eaf: mov rax, r8
    rax = v22026;

    // 0x141ae8eb5: mov rdi, rax
    rdi = v22034;

    // 0x141ae8ec6: add rdx, rax
    rdx = v22043;

    // 0x141ae8ec9: mov r14, qword ptr [rbp - 0xc8]
    r14 = v15535;

    // 0x141ae8ed8: add r10, rdx
    r10 = v22047;

    // 0x141ae8edb: mov rax, r9
    rax = v22024;

    // 0x141ae8ede: add rdi, r9
    rdi = v22024;

    // 0x141ae8eee: mov r15, r9
    r15 = v22024;

    // 0x141ae8ef4: mov r9, rax
    r9 = v22095;

    // 0x141ae8f05: add rdx, rax
    rdx = v22104;

    // 0x141ae8f0c: add rbx, rdx
    rbx = v22108;

    // 0x141ae8f27: mov rax, r8
    rax = v22026;

    // 0x141ae8f2d: mov r8, rax
    r8 = v22138;

    // 0x141ae8f30: add rdx, r14
    rdx = v22130;

    // 0x141ae8f37: add r13, rdx
    r13 = v22145;

    // 0x141ae8f3a: add r9, rax
    r9 = v22138;

    // 0x141ae8f40: mov r12, qword ptr [rbp - 0x78]
    r12 = v15086;

    // 0x141ae8f4c: mov rax, qword ptr [rbp - 0x30]
    rax = v20883;

    // 0x141ae8f58: add rdi, r9
    rdi = v22200;

    // 0x141ae8f76: mov rax, r15
    rax = v22093;

    // 0x141ae8f7c: add rdx, rcx
    rdx = v22222;

    // 0x141ae8f7f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v15535;

    // 0x141ae8f8a: add rcx, rdx
    rcx = v22235;

    // 0x141ae8f8d: sub r8, r9
    r8 = v22143;

    // 0x141ae8f90: sbb r13, rbx
    r13 = v22157;

    // 0x141ae8f93: add rax, r8
    rax = v22257;

    // 0x141ae8f99: mov r9, qword ptr [rbp - 0x10]
    r9 = v19532;

    // 0x141ae8fa5: add rdi, rax
    rdi = v22295;

    // 0x141ae8fb3: sub r8, rax
    r8 = v22257;

    // 0x141ae8fb6: sbb r13, rcx
    r13 = v22265;

    // 0x141ae8fc1: mov rax, qword ptr [rbp - 0x18]
    rax = v21076;

    // 0x141ae8fcd: add r8, rdi
    r8 = v22299;

    // 0x141ae8fed: add rcx, qword ptr [rbp - 0x100]
    rcx = t113;

    // 0x141ae8ff4: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v18281;

    // 0x141ae8ffb: imul rcx, rdi
    rcx = t114;

    // 0x141ae9009: sub rax, rcx
    rax = t115;

    // 0x141ae900c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v18369;

    // 0x141ae9014: add rax, rcx
    rax = v22413;

    // 0x141ae9021: sub rcx, rax
    rcx = t116;

    // 0x141ae9032: sub rsi, rax
    rsi = t117;

    // 0x141ae9035: sub rsi, rcx
    rsi = v22457;

    // 0x141ae9038: mov r11, qword ptr [rbp - 0x40]
    r11 = v19691;

    // 0x141ae9040: mov rdx, qword ptr [rbp - 0x68]
    rdx = v20062;

    // 0x141ae9044: sub rdx, rax
    rdx = t118;

    // 0x141ae9047: sub rdx, rcx
    rdx = v22481;

    // 0x141ae904a: sub rdx, rsi
    rdx = v22489;

    // 0x141ae904d: mov r8, rdx
    r8 = v22497;

    // 0x141ae905a: add rdx, r8
    rdx = t119;

    // 0x141ae905d: add rax, qword ptr [rbp - 0xd8]
    rax = t120;

    // 0x141ae9064: add rax, rcx
    rax = v22517;

    // 0x141ae9067: add rax, rsi
    rax = v22525;

    // 0x141ae9074: add rcx, rax
    rcx = t121;

    // 0x141ae9077: mov r10, qword ptr [rbp - 0x60]
    r10 = v20188;

    // 0x141ae907f: add rcx, rdx
    rcx = v22543;

    // 0x141ae9094: imul rax, rdi
    rax = t122;

    // 0x141ae90a2: imul rdx, rdi
    rdx = t123;

    // 0x141ae90b0: add rcx, rdx
    rcx = t124;

    // 0x141ae90b7: sub rdx, rcx
    rdx = v22584;

    // 0x141ae90c4: add rsi, rdx
    rsi = t125;

    // 0x141ae90cc: sub rdx, rsi
    rdx = v22602;

    // 0x141ae90d9: add rdi, rdx
    rdi = t126;

    // 0x141ae90e0: sub rdx, rdi
    rdx = v22624;

    // 0x141ae90ed: add r8, rdx
    r8 = t127;

    // 0x141ae90f4: sub rdx, r8
    rdx = v22646;

    // 0x141ae90f7: mov r11, r8
    r11 = v22664;

    // 0x141ae9104: add r8, rdx
    r8 = t128;

    // 0x141ae910c: sub rdx, r8
    rdx = v22668;

    // 0x141ae9119: add r9, rdx
    r9 = t129;

    // 0x141ae9120: add rax, qword ptr [rbp - 0xd0]
    rax = t130;

    // 0x141ae9127: add rax, rcx
    rax = v22714;

    // 0x141ae912a: add rax, rsi
    rax = v22722;

    // 0x141ae912d: add rax, rdi
    rax = v22730;

    // 0x141ae9130: add rax, r11
    rax = v22738;

    // 0x141ae9133: add rax, r8
    rax = v22746;

    // 0x141ae9136: add rax, r9
    rax = v22754;

    // 0x141ae9143: add rcx, rax
    rcx = t131;

    // 0x141ae9146: add rcx, qword ptr [rbp - 0x20]
    rcx = t132;

    // 0x141ae9151: pop rbp
    rbp = v14055;

    // 0x142a3832c: mov rbp, rsp
    rbp = v22801;

    // 0x142a3832f: sub rsp, 0x1d0
    rsp = 0x7fff001fea00;

    // 0x142a38336: mov r8, qword ptr [r12 + 0xa8]
    r8 = v21386;

    // 0x142a3833e: mov r14, qword ptr [r12 + 0x198]
    r14 = v22557;

    // 0x142a38355: seta dl
    rdx = t133;

    // 0x142a38358: mov rdi, rdx
    rdi = v22844;

    // 0x142a38369: imul rsi, r8
    rsi = t134;

    // 0x142a38378: sub rsi, rbx
    rsi = t135;

    // 0x142a38385: xor rax, r14
    rax = t136;

    // 0x142a38392: add r11, rax
    r11 = t137;

    // 0x142a38395: add r11, rsi
    r11 = t138;

    // 0x142a3839c: imul r11, rdi
    r11 = t139;

    // 0x142a383aa: xor rax, r14
    rax = t140;

    // 0x142a383b7: add r10, rax
    r10 = t141;

    // 0x142a383ba: add r10, rsi
    r10 = t142;

    // 0x142a383bd: imul r10, rdi
    r10 = t143;

    // 0x142a383cf: xor r9, r14
    r9 = t144;

    // 0x142a383f9: seta sil
    rsi = t145;

    // 0x142a38401: mov rax, rbx
    rax = v22867;

    // 0x142a38404: sub rax, r8
    rax = t146;

    // 0x142a3840b: sub rax, r9
    rax = t147;

    // 0x142a38418: add rcx, rax
    rcx = t148;

    // 0x142a3841b: imul rcx, rsi
    rcx = t149;

    // 0x142a3841f: imul rdx, r8
    rdx = t150;

    // 0x142a38423: mov rsi, r8
    rsi = v22823;

    // 0x142a3843e: xor r8, r14
    r8 = t151;

    // 0x142a38441: lea rax, [rdx + r8]
    rax = t152;

    // 0x142a38445: sub rax, r9
    rax = t153;

    // 0x142a38448: sub rax, rcx
    rax = t154;

    // 0x142a38455: add rdx, rax
    rdx = t155;

    // 0x142a38458: add r9, rsi
    r9 = t156;

    // 0x142a3845b: add r9, rcx
    r9 = t157;

    // 0x142a3845e: imul rdx, rdi
    rdx = t158;

    // 0x142a38462: add r9, rdx
    r9 = t159;

    // 0x142a38490: mov r14, rdx
    r14 = v23161;

    // 0x142a38497: mov rbx, rdx
    rbx = v23161;

    // 0x142a3849a: mov r13, rdx
    r13 = v23161;

    // 0x142a384ee: mov r14, r13
    r14 = v23227;

    // 0x142a384f1: shr r14, 0x30
    r14 = 0x0;

    // 0x142a38535: mov rcx, qword ptr [rbp - 0x60]
    rcx = v22181;

    // 0x142a38539: movups xmm0, xmmword ptr [rcx + 0xd8]
    zmm0 = 0x0;

    // 0x142a38543: mov rdx, qword ptr [rcx]
    rdx = v21146;

    // 0x142a3854d: mov rdx, qword ptr [rcx + 8]
    rdx = v20698;

    // 0x142a38558: mov rdx, qword ptr [rcx + 0x18]
    rdx = v21126;

    // 0x142a38563: mov rdx, qword ptr [rcx + 0x10]
    rdx = v21118;

    // 0x142a3856e: mov rdx, qword ptr [rcx + 0x30]
    rdx = v12523;

    // 0x142a38584: mov rdx, qword ptr [rcx + 0x50]
    rdx = v12542;

    // 0x142a3858f: mov rdx, qword ptr [rcx + 0x88]
    rdx = v21283;

    // 0x142a3859d: mov r12, qword ptr [rcx + 0xc0]
    r12 = 0x140003dc3;

    // 0x142a385a4: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v21439;

    // 0x142a385b2: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v21548;

    // 0x142a385c0: mov rdx, qword ptr [rcx + 0x120]
    rdx = v7957;

    // 0x142a385dc: mov rdx, qword ptr [rcx + 0x150]
    rdx = v8337;

    // 0x142a385ea: mov rdx, qword ptr [rcx + 0x158]
    rdx = v7967;

    // 0x142a385f5: mov rdx, qword ptr [rcx + 0x168]
    rdx = v21881;

    // 0x142a38603: mov rdx, qword ptr [rcx + 0x160]
    rdx = v21873;

    // 0x142a38611: mov rdx, qword ptr [rcx + 0x170]
    rdx = v22014;

    // 0x142a3861f: mov rdx, qword ptr [rcx + 0x180]
    rdx = v22371;

    // 0x142a3862d: mov rdx, qword ptr [rcx + 0x178]
    rdx = v22363;

    // 0x142a3863b: lea rsi, [rbp - 0x1d0]
    rsi = 0x7fff001fea00;

    // 0x142a38677: mov r13, qword ptr [rbp - 0xa8]
    r13 = v22825;

    // 0x142a3867e: xor rax, r13
    rax = t160;

    // 0x142a38681: sub rax, rdi
    rax = t161;

    // 0x142a38695: add rcx, rax
    rcx = t162;

    // 0x142a38698: mov rax, qword ptr [r10 + rsi]
    rax = v4270;

    // 0x142a3869c: mov r15, rsi
    r15 = v23740;

    // 0x142a386a6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v22846;

    // 0x142a386aa: imul rcx, rbx
    rcx = t163;

    // 0x142a386ae: add rcx, rdi
    rcx = t164;

    // 0x142a386c9: xor rdi, r13
    rdi = t165;

    // 0x142a386cc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v23027;

    // 0x142a386d0: sub rcx, rdi
    rcx = t166;

    // 0x142a386dd: add rax, rcx
    rax = t167;

    // 0x142a386ea: xor rcx, r13
    rcx = t168;

    // 0x142a386f4: mov rdx, r12
    rdx = v23595;

    // 0x142a386f7: mov r10, qword ptr [rbp - 0xe0]
    r10 = v22823;

    // 0x142a386fe: sub rdx, r10
    rdx = t169;

    // 0x142a38701: add rdx, rcx
    rdx = t170;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t171;
    *(uint8_t*)0x7fff001fee4e = t172;
    *(uint8_t*)0x7fff001fee4d = t173;
    *(uint8_t*)0x7fff001fee4c = t174;
    *(uint8_t*)0x7fff001fee4b = t175;
    *(uint8_t*)0x7fff001fee4a = t176;
    *(uint8_t*)0x7fff001fee49 = t177;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t178;
    *(uint8_t*)0x7fff001fee76 = t179;
    *(uint8_t*)0x7fff001fee75 = t180;
    *(uint8_t*)0x7fff001fee74 = t181;
    *(uint8_t*)0x7fff001fee73 = t182;
    *(uint8_t*)0x7fff001fee72 = t183;
    *(uint8_t*)0x7fff001fee71 = t184;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t185;
    *(uint8_t*)0x7fff001fee96 = t186;
    *(uint8_t*)0x7fff001fee95 = t187;
    *(uint8_t*)0x7fff001fee94 = t188;
    *(uint8_t*)0x7fff001fee93 = t189;
    *(uint8_t*)0x7fff001fee92 = t190;
    *(uint8_t*)0x7fff001fee91 = t191;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t192;
    *(uint8_t*)0x7fff001feece = t193;
    *(uint8_t*)0x7fff001feecd = t194;
    *(uint8_t*)0x7fff001feecc = t195;
    *(uint8_t*)0x7fff001feecb = t196;
    *(uint8_t*)0x7fff001feeca = t197;
    *(uint8_t*)0x7fff001feec9 = t198;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t206;
    *(uint8_t*)0x7fff001fef2e = t207;
    *(uint8_t*)0x7fff001fef2d = t208;
    *(uint8_t*)0x7fff001fef2c = t209;
    *(uint8_t*)0x7fff001fef2b = t210;
    *(uint8_t*)0x7fff001fef2a = t211;
    *(uint8_t*)0x7fff001fef29 = t212;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t213;
    *(uint8_t*)0x7fff001fef3e = t214;
    *(uint8_t*)0x7fff001fef3d = t215;
    *(uint8_t*)0x7fff001fef3c = t216;
    *(uint8_t*)0x7fff001fef3b = t217;
    *(uint8_t*)0x7fff001fef3a = t218;
    *(uint8_t*)0x7fff001fef39 = t219;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t220;
    *(uint8_t*)0x7fff001fef46 = t221;
    *(uint8_t*)0x7fff001fef45 = t222;
    *(uint8_t*)0x7fff001fef44 = t223;
    *(uint8_t*)0x7fff001fef43 = t224;
    *(uint8_t*)0x7fff001fef42 = t225;
    *(uint8_t*)0x7fff001fef41 = t226;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t227;
    *(uint8_t*)0x7fff001fef66 = t228;
    *(uint8_t*)0x7fff001fef65 = t229;
    *(uint8_t*)0x7fff001fef64 = t230;
    *(uint8_t*)0x7fff001fef63 = t231;
    *(uint8_t*)0x7fff001fef62 = t232;
    *(uint8_t*)0x7fff001fef61 = t233;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t234;
    *(uint8_t*)0x7fff001fef96 = t235;
    *(uint8_t*)0x7fff001fef95 = t236;
    *(uint8_t*)0x7fff001fef94 = t237;
    *(uint8_t*)0x7fff001fef93 = t238;
    *(uint8_t*)0x7fff001fef92 = t239;
    *(uint8_t*)0x7fff001fef91 = t240;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t241;
    *(uint8_t*)0x7fff001fef9e = t242;
    *(uint8_t*)0x7fff001fef9d = t243;
    *(uint8_t*)0x7fff001fef9c = t244;
    *(uint8_t*)0x7fff001fef9b = t245;
    *(uint8_t*)0x7fff001fef9a = t246;
    *(uint8_t*)0x7fff001fef99 = t247;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t248;
    *(uint8_t*)0x7fff001fefb6 = t249;
    *(uint8_t*)0x7fff001fefb5 = t250;
    *(uint8_t*)0x7fff001fefb4 = t251;
    *(uint8_t*)0x7fff001fefb3 = t252;
    *(uint8_t*)0x7fff001fefb2 = t253;
    *(uint8_t*)0x7fff001fefb1 = t254;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140484433: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140eb624c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140eb625d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141155bb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141155bc2: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141155bf0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x387cd9eeef1f8093;

    // 0x141155c01: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x387cd9eeef1f8094;

    // 0x141155c16: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4e510b60241b2644;

    // 0x141155c1d: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x141155c2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4e510b60241b2643;

    // 0x141155c88: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t255;
    *(uint8_t*)0x7fff001fedbe = t256;
    *(uint8_t*)0x7fff001fedbd = t257;
    *(uint8_t*)0x7fff001fedbc = t258;
    *(uint8_t*)0x7fff001fedbb = t259;
    *(uint8_t*)0x7fff001fedba = t260;
    *(uint8_t*)0x7fff001fedb9 = t261;
    *(uint64_t*)0x7fff001fedb8 = v2974;

    // 0x141155c91: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t262;
    *(uint8_t*)0x7fff001fedc6 = t263;
    *(uint8_t*)0x7fff001fedc5 = t264;
    *(uint8_t*)0x7fff001fedc4 = t265;
    *(uint8_t*)0x7fff001fedc3 = t266;
    *(uint8_t*)0x7fff001fedc2 = t267;
    *(uint8_t*)0x7fff001fedc1 = t268;
    *(uint64_t*)0x7fff001fedc0 = v2987;

    // 0x141155c9a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3000;

    // 0x141155ca3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t269;
    *(uint8_t*)0x7fff001fed16 = t270;
    *(uint8_t*)0x7fff001fed15 = t271;
    *(uint8_t*)0x7fff001fed14 = t272;
    *(uint8_t*)0x7fff001fed13 = t273;
    *(uint8_t*)0x7fff001fed12 = t274;
    *(uint8_t*)0x7fff001fed11 = t275;
    *(uint64_t*)0x7fff001fed10 = v3013;

    // 0x141155cb2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t276;
    *(uint8_t*)0x7fff001fedee = t277;
    *(uint8_t*)0x7fff001feded = t278;
    *(uint8_t*)0x7fff001fedec = t279;
    *(uint8_t*)0x7fff001fedeb = t280;
    *(uint8_t*)0x7fff001fedea = t281;
    *(uint8_t*)0x7fff001fede9 = t282;
    *(uint64_t*)0x7fff001fede8 = v3026;

    // 0x141155cbe: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3039;

    // 0x141155ccd: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t283;
    *(uint8_t*)0x7fff001fed0e = t284;
    *(uint8_t*)0x7fff001fed0d = t285;
    *(uint8_t*)0x7fff001fed0c = t286;
    *(uint8_t*)0x7fff001fed0b = t287;
    *(uint8_t*)0x7fff001fed0a = t288;
    *(uint8_t*)0x7fff001fed09 = t289;
    *(uint64_t*)0x7fff001fed08 = v3052;

    // 0x141155cdc: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3065;

    // 0x141155ce8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t290;
    *(uint8_t*)0x7fff001fecf6 = t291;
    *(uint8_t*)0x7fff001fecf5 = t292;
    *(uint8_t*)0x7fff001fecf4 = t293;
    *(uint8_t*)0x7fff001fecf3 = t294;
    *(uint8_t*)0x7fff001fecf2 = t295;
    *(uint8_t*)0x7fff001fecf1 = t296;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x141155cf7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t297;
    *(uint8_t*)0x7fff001fecee = t298;
    *(uint8_t*)0x7fff001feced = t299;
    *(uint8_t*)0x7fff001fecec = t300;
    *(uint8_t*)0x7fff001feceb = t301;
    *(uint8_t*)0x7fff001fecea = t302;
    *(uint8_t*)0x7fff001fece9 = t303;
    *(uint64_t*)0x7fff001fece8 = v3091;

    // 0x141155d06: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t304;
    *(uint8_t*)0x7fff001fed86 = t305;
    *(uint8_t*)0x7fff001fed85 = t306;
    *(uint8_t*)0x7fff001fed84 = t307;
    *(uint8_t*)0x7fff001fed83 = t308;
    *(uint8_t*)0x7fff001fed82 = t309;
    *(uint8_t*)0x7fff001fed81 = t310;
    *(uint64_t*)0x7fff001fed80 = v3104;

    // 0x141155d15: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t311;
    *(uint8_t*)0x7fff001fece6 = t312;
    *(uint8_t*)0x7fff001fece5 = t313;
    *(uint8_t*)0x7fff001fece4 = t314;
    *(uint8_t*)0x7fff001fece3 = t315;
    *(uint8_t*)0x7fff001fece2 = t316;
    *(uint8_t*)0x7fff001fece1 = t317;
    *(uint64_t*)0x7fff001fece0 = v3117;

    // 0x141155d24: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v3130;

    // 0x141155d33: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t325;
    *(uint8_t*)0x7fff001fecde = t326;
    *(uint8_t*)0x7fff001fecdd = t327;
    *(uint8_t*)0x7fff001fecdc = t328;
    *(uint8_t*)0x7fff001fecdb = t329;
    *(uint8_t*)0x7fff001fecda = t330;
    *(uint8_t*)0x7fff001fecd9 = t331;
    *(uint64_t*)0x7fff001fecd8 = v3143;

    // 0x141155d44: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed68 = v2966;

    // 0x141155d80: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3220;

    // 0x141155dbf: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3284;

    // 0x141155dfe: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3348;

    // 0x141155e36: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc8fe2b50f0f96b3;

    // 0x141155e4a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc8fe2b50f0f96b4;

    // 0x141155e8c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3494;

    // 0x141155ef2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3605;

    // 0x141155f0c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3372;

    // 0x141155f24: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x141155fa7: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141155fb8: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x14115600f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3862;

    // 0x14115603d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3427;

    // 0x14115606d: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3740;

    // 0x141156079: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141156082: cmp eax, esi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1411560ac: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411560c0: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411560ca: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1411560da: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4238;

    // 0x1411560e8: mov qword ptr [r11 + rsi], rdx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v4238;

    // 0x1411560f3: mov byte ptr [r15 + rsi], dl
    *(uint8_t*)0x7fff001ff030 = t332;
    *(uint8_t*)0x7fff001ff030 = t332;

    // 0x1411560fe: mov qword ptr [r13 + rsi], rdx
    *(uint8_t*)0x7fff001ff02f = t333;
    *(uint8_t*)0x7fff001ff02e = t334;
    *(uint8_t*)0x7fff001ff02d = t335;
    *(uint8_t*)0x7fff001ff02c = t336;
    *(uint8_t*)0x7fff001ff02b = t337;
    *(uint8_t*)0x7fff001ff02a = t338;
    *(uint8_t*)0x7fff001ff029 = t339;
    *(uint64_t*)0x7fff001ff028 = v4270;

    // 0x14115610d: test ebx, 0x400001
    *(bytes<0>*)<sym> = 0x400001;

    // 0x141156131: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4355;

    // 0x14115613b: mov qword ptr [r12 + rsi], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4355;

    // 0x1411561a5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4486;

    // 0x1411561d3: mov dword ptr [rcx + rdx], eax
    *(uint32_t*)0x7fff001fed68 = 0xd3eaeae;

    // 0x141156309: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4885;

    // 0x141156310: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4900;

    // 0x141156367: cmp r14, rax
    *(bytes<0>*)<sym> = 0x786cebeb98fc7271;

    // 0x141156392: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v4528;

    // 0x1411563b0: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v5101;

    // 0x141156425: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5240;

    // 0x141156443: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v5280;

    // 0x141156458: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5306;

    // 0x1411564ac: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xb;
    *(uint8_t*)0x7fff001ff009 = 0xfe;
    *(uint64_t*)0x7fff001ff008 = v4665;

    // 0x1411564cc: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5444;

    // 0x14115650b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5512;

    // 0x141156519: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x141156614: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5844;

    // 0x141156664: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3419806933048668;

    // 0x141156674: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5955;

    // 0x1411566aa: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v6028;

    // 0x1411566ba: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v5857;

    // 0x1411567b1: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v6340;

    // 0x141156803: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf487a51177d96e76;

    // 0x141156873: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6458;

    // 0x1411568b3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6658;

    // 0x141156909: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6761;

    // 0x141156914: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6761;

    // 0x141156918: mov qword ptr [r12 + 8], r8
    *(uint64_t*)0x7fff001fee48 = v6733;

    // 0x14115691d: mov qword ptr [r12 + 0x30], r9
    *(uint64_t*)0x7fff001fee70 = v6698;

    // 0x141156980: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6890;

    // 0x14115699f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6933;

    // 0x1411569a6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6948;

    // 0x1411569d6: mov qword ptr [r12 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v7013;

    // 0x1411569f3: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t340;
    *(uint8_t*)0x7fff001fee96 = t341;
    *(uint8_t*)0x7fff001fee95 = t342;
    *(uint8_t*)0x7fff001fee94 = t343;
    *(uint8_t*)0x7fff001fee93 = t344;
    *(uint8_t*)0x7fff001fee92 = t345;
    *(uint8_t*)0x7fff001fee91 = t346;
    *(uint64_t*)0x7fff001fee90 = v7048;

    // 0x141156a0d: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t347;
    *(uint8_t*)0x7fff001feece = t348;
    *(uint8_t*)0x7fff001feecd = t349;
    *(uint8_t*)0x7fff001feecc = t350;
    *(uint8_t*)0x7fff001feecb = t351;
    *(uint8_t*)0x7fff001feeca = t352;
    *(uint8_t*)0x7fff001feec9 = t353;
    *(uint64_t*)0x7fff001feec8 = v7083;

    // 0x141156a27: mov qword ptr [r12 + 0xe8], rcx
    *(uint64_t*)0x7fff001fef28 = v7116;

    // 0x141156a66: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7184;

    // 0x141156a8c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7215;

    // 0x141156afb: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7338;

    // 0x141156b1b: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v7373;

    // 0x141156b3b: mov qword ptr [r12 + 0x100], rax
    *(uint64_t*)0x7fff001fef40 = v7410;

    // 0x141156b5b: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v7445;

    // 0x141156ba8: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v7551;

    // 0x141156bc8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
    *(uint64_t*)0x7fff001fef98 = v7586;

    // 0x141156be5: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7621;

    // 0x141156c14: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7672;

    // 0x141156c2d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7701;

    // 0x141156c69: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7756;

    // 0x14040b7b5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x14040b7b9;

    // 0x1403bb564: call 0x14038d063
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x3b;
    *(uint8_t*)0x7fff001fee31 = 0xb5;
    *(uint64_t*)0x7fff001fee30 = 0x1403bb569;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee40 = v7915;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee68 = v7921;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x60;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x4;
    *(uint64_t*)0x7fff001fee80 = v7925;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t382;
    *(uint8_t*)0x7fff001fee8e = t383;
    *(uint8_t*)0x7fff001fee8d = t384;
    *(uint8_t*)0x7fff001fee8c = t385;
    *(uint8_t*)0x7fff001fee8b = t386;
    *(uint8_t*)0x7fff001fee8a = t387;
    *(uint8_t*)0x7fff001fee89 = t388;
    *(uint64_t*)0x7fff001fee88 = v7927;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t389;
    *(uint8_t*)0x7fff001feec6 = t390;
    *(uint8_t*)0x7fff001feec5 = t391;
    *(uint8_t*)0x7fff001feec4 = t392;
    *(uint8_t*)0x7fff001feec3 = t393;
    *(uint8_t*)0x7fff001feec2 = t394;
    *(uint8_t*)0x7fff001feec1 = t395;
    *(uint64_t*)0x7fff001feec0 = v7935;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v7947;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8201;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v8215;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xef;
    *(uint64_t*)0x7fff001feee0 = v8249;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd0;
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v8262;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v7965;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x3d;
    *(uint64_t*)0x7fff001feef8 = v8324;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef20 = v7945;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v8340;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t403;
    *(uint8_t*)0x7fff001fef36 = t404;
    *(uint8_t*)0x7fff001fef35 = t405;
    *(uint8_t*)0x7fff001fef34 = t406;
    *(uint8_t*)0x7fff001fef33 = t407;
    *(uint8_t*)0x7fff001fef32 = t408;
    *(uint8_t*)0x7fff001fef31 = t409;
    *(uint64_t*)0x7fff001fef30 = v7949;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef38 = v7951;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef40 = v7953;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t410;
    *(uint8_t*)0x7fff001fef5e = t411;
    *(uint8_t*)0x7fff001fef5d = t412;
    *(uint8_t*)0x7fff001fef5c = t413;
    *(uint8_t*)0x7fff001fef5b = t414;
    *(uint8_t*)0x7fff001fef5a = t415;
    *(uint8_t*)0x7fff001fef59 = t416;
    *(uint64_t*)0x7fff001fef58 = v7957;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef60 = v7959;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t417;
    *(uint8_t*)0x7fff001fef8e = t418;
    *(uint8_t*)0x7fff001fef8d = t419;
    *(uint8_t*)0x7fff001fef8c = t420;
    *(uint8_t*)0x7fff001fef8b = t421;
    *(uint8_t*)0x7fff001fef8a = t422;
    *(uint8_t*)0x7fff001fef89 = t423;
    *(uint64_t*)0x7fff001fef88 = v8337;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v7967;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefa8 = v7971;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1403bb573: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v8611;

    // 0x140174fcd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v8644;

    // 0x140174fde: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd0 = v8665;

    // 0x1428e6ab2: push rbp
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v7957;

    // 0x1428e6ac5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee10 = v8726;

    // 0x1428e6ae5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5c8728ace48b0ce7;

    // 0x1428e6aeb: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed68 = v8760;

    // 0x1428e6afe: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5c8728ace48b0ce8;

    // 0x1428e6b38: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedc0 = v8792;

    // 0x1428e6b46: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d63c717715e66c5;

    // 0x1428e6b5d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d63c717715e66c6;

    // 0x1428e6b9d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2f2548f48a0d03e;

    // 0x1428e6ba6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001feda0 = v8951;

    // 0x1428e6c1b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed70 = v9081;

    // 0x1428e6c2f: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed40 = v8968;

    // 0x1428e6c5f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed60 = v9165;

    // 0x1428e6c6d: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecb8 = v9192;

    // 0x1428e6c77: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fedd8 = v9019;

    // 0x1428e6c90: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fedd0 = v9243;

    // 0x1428e6ce0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed78 = v9345;

    // 0x1428e6cea: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee18 = v9363;

    // 0x1428e6d51: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee08 = v8924;

    // 0x1428e6d6e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x47ac2723c3488a64;

    // 0x1428e6d84: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed88 = v9435;

    // 0x1428e6dad: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed80 = v9480;

    // 0x1428e6dbe: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc131d1719ca2ff64;

    // 0x1428e6e02: cmp r11, rax
    *(bytes<0>*)<sym> = 0x49b189c1c8a15756;

    // 0x1428e6e55: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v8607;

    // 0x1428e6e77: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9832;

    // 0x1428e6e95: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa8b739aa495a4a3d;

    // 0x1428e6ead: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed48 = v9699;

    // 0x1428e6ed9: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001fed90 = v9868;

    // 0x1428e6eea: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xec89a1d31fe5c74a;

    // 0x1428e6f2c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2255932f33eb77f2;

    // 0x1428e6f48: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed50 = v9497;

    // 0x1428e6f59: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10094;

    // 0x1428e6f64: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10114;

    // 0x1428e6f77: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed38 = v10148;

    // 0x1428e6f86: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedb0 = v10177;

    // 0x1428e6f96: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v10201;

    // 0x1428e6fb1: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecc0 = v10229;

    // 0x1428e6fcb: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10199;

    // 0x1428e6fd2: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10056;

    // 0x1428e7013: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10346;

    // 0x1428e701d: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fecf0 = v10366;

    // 0x1428e7054: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10437;

    // 0x1428e7061: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecdf = t431;
    *(uint8_t*)0x7fff001fecde = t432;
    *(uint8_t*)0x7fff001fecdd = t433;
    *(uint8_t*)0x7fff001fecdc = t434;
    *(uint8_t*)0x7fff001fecdb = t435;
    *(uint8_t*)0x7fff001fecda = t436;
    *(uint8_t*)0x7fff001fecd9 = t437;
    *(uint64_t*)0x7fff001fecd8 = v10457;

    // 0x1428e7075: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fece8 = v10474;

    // 0x1428e7089: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fece0 = v10495;

    // 0x1428e7098: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fecd0 = v10516;

    // 0x1428e70b2: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecc8 = v10547;

    // 0x1428e70cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10592;

    // 0x1428e714d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001feda7 = 0x26;
    *(uint8_t*)0x7fff001feda6 = 0x9;
    *(uint8_t*)0x7fff001feda5 = 0x81;
    *(uint8_t*)0x7fff001feda4 = 0x73;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0x6a;
    *(uint8_t*)0x7fff001feda1 = 0x2;
    *(uint64_t*)0x7fff001feda0 = v10700;

    // 0x1428e7165: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed58 = v10728;

    // 0x1428e717c: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fecf8 = v10751;

    // 0x1428e7262: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed07 = t438;
    *(uint8_t*)0x7fff001fed06 = t439;
    *(uint8_t*)0x7fff001fed05 = t440;
    *(uint8_t*)0x7fff001fed04 = t441;
    *(uint8_t*)0x7fff001fed03 = t442;
    *(uint8_t*)0x7fff001fed02 = t443;
    *(uint8_t*)0x7fff001fed01 = t444;
    *(uint64_t*)0x7fff001fed00 = v11008;

    // 0x1428e7271: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed08 = v11023;

    // 0x1428e727b: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed68 = v11038;

    // 0x1428e72d1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8dca32657d12ad88;

    // 0x1428e72e1: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed78 = v11154;

    // 0x1428e731f: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed70 = v11225;

    // 0x1428e7393: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed8f = 0x60;
    *(uint8_t*)0x7fff001fed8e = 0x9b;
    *(uint8_t*)0x7fff001fed8d = 0x26;
    *(uint8_t*)0x7fff001fed8c = 0x4c;
    *(uint8_t*)0x7fff001fed8b = 0xe6;
    *(uint8_t*)0x7fff001fed8a = 0x6b;
    *(uint8_t*)0x7fff001fed89 = 0xc8;
    *(uint64_t*)0x7fff001fed88 = v11363;

    // 0x1428e73a7: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10225;

    // 0x1428e741d: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed87 = 0xde;
    *(uint8_t*)0x7fff001fed86 = 0x91;
    *(uint8_t*)0x7fff001fed85 = 0x71;
    *(uint8_t*)0x7fff001fed84 = 0xea;
    *(uint8_t*)0x7fff001fed83 = 0x77;
    *(uint8_t*)0x7fff001fed82 = 0x2d;
    *(uint8_t*)0x7fff001fed81 = 0x84;
    *(uint64_t*)0x7fff001fed80 = v11515;

    // 0x1428e7447: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4b;
    *(uint8_t*)0x7fff001fed96 = 0x97;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0xfd;
    *(uint8_t*)0x7fff001fed93 = 0x50;
    *(uint8_t*)0x7fff001fed92 = 0xec;
    *(uint8_t*)0x7fff001fed91 = 0xd8;
    *(uint64_t*)0x7fff001fed90 = v11579;

    // 0x1428e746c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001feddf = 0xf;
    *(uint8_t*)0x7fff001fedde = 0x50;
    *(uint8_t*)0x7fff001feddd = 0x9c;
    *(uint8_t*)0x7fff001feddc = 0x3f;
    *(uint8_t*)0x7fff001feddb = 0x60;
    *(uint8_t*)0x7fff001fedda = 0x43;
    *(uint8_t*)0x7fff001fedd9 = 0xd2;
    *(uint64_t*)0x7fff001fedd8 = v11622;

    // 0x1428e74b4: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11251;

    // 0x1428e7603: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed20 = v12094;

    // 0x1428e7612: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed2f = t445;
    *(uint8_t*)0x7fff001fed2e = t446;
    *(uint8_t*)0x7fff001fed2d = t447;
    *(uint8_t*)0x7fff001fed2c = t448;
    *(uint8_t*)0x7fff001fed2b = t449;
    *(uint8_t*)0x7fff001fed2a = t450;
    *(uint8_t*)0x7fff001fed29 = t451;
    *(uint64_t*)0x7fff001fed28 = v12107;

    // 0x1428e7621: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed18 = v12120;

    // 0x1428e7630: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed10 = v12133;

    // 0x1428e763f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12146;

    // 0x1428e764b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12159;

    // 0x1428e7657: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12172;

    // 0x1428e766d: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed60 = v12189;

    // 0x1428e76cf: mov qword ptr [rdx + rdi], r15
    *(uint64_t*)0x7fff001fed30 = v12299;

    // 0x1428e76e3: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee3f = 0xf;
    *(uint8_t*)0x7fff001fee3e = 0x50;
    *(uint8_t*)0x7fff001fee3d = 0x9c;
    *(uint8_t*)0x7fff001fee3c = 0x3f;
    *(uint8_t*)0x7fff001fee3b = 0x60;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = v12344;

    // 0x1428e76e7: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v11851;

    // 0x1428e76fe: mov qword ptr [r12 + 0x10], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12378;

    // 0x1428e7703: mov qword ptr [r12 + 0x18], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12386;

    // 0x1428e777d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee6f = t452;
    *(uint8_t*)0x7fff001fee6e = t453;
    *(uint8_t*)0x7fff001fee6d = t454;
    *(uint8_t*)0x7fff001fee6c = t455;
    *(uint8_t*)0x7fff001fee6b = t456;
    *(uint8_t*)0x7fff001fee6a = t457;
    *(uint8_t*)0x7fff001fee69 = t458;
    *(uint64_t*)0x7fff001fee68 = v12523;

    // 0x1428e7789: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee8f = t459;
    *(uint8_t*)0x7fff001fee8e = t460;
    *(uint8_t*)0x7fff001fee8d = t461;
    *(uint8_t*)0x7fff001fee8c = t462;
    *(uint8_t*)0x7fff001fee8b = t463;
    *(uint8_t*)0x7fff001fee8a = t464;
    *(uint8_t*)0x7fff001fee89 = t465;
    *(uint64_t*)0x7fff001fee88 = v12542;

    // 0x1428e77b7: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v12578;

    // 0x1428e77bc: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12565;

    // 0x1428e77c8: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feec7 = t466;
    *(uint8_t*)0x7fff001feec6 = t467;
    *(uint8_t*)0x7fff001feec5 = t468;
    *(uint8_t*)0x7fff001feec4 = t469;
    *(uint8_t*)0x7fff001feec3 = t470;
    *(uint8_t*)0x7fff001feec2 = t471;
    *(uint8_t*)0x7fff001feec1 = t472;
    *(uint64_t*)0x7fff001feec0 = v12610;

    // 0x1428e77d7: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fef20 = v12623;

    // 0x1428e7854: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef28 = v12738;

    // 0x1428e7955: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13018;

    // 0x1428e795c: mov qword ptr [r15 + 0xf8], r14
    *(uint8_t*)0x7fff001fef37 = t473;
    *(uint8_t*)0x7fff001fef36 = t474;
    *(uint8_t*)0x7fff001fef35 = t475;
    *(uint8_t*)0x7fff001fef34 = t476;
    *(uint8_t*)0x7fff001fef33 = t477;
    *(uint8_t*)0x7fff001fef32 = t478;
    *(uint8_t*)0x7fff001fef31 = t479;
    *(uint64_t*)0x7fff001fef30 = v12826;

    // 0x1428e7a65: mov qword ptr [rsi + 0x168], r8
    *(uint64_t*)0x7fff001fefa0 = v13037;

    // 0x1428e7ad8: mov qword ptr [rdx + 0x160], rsi
    *(uint64_t*)0x7fff001fef98 = v13480;

    // 0x1428e7b00: mov qword ptr [rdx + 0x170], rcx
    *(uint64_t*)0x7fff001fefa8 = v13133;

    // 0x1428e7b07: mov qword ptr [rdx + 0x180], rbx
    *(uint64_t*)0x7fff001fefb8 = v13543;

    // 0x1428e7b0e: mov qword ptr [rdx + 0x178], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13535;

    // 0x1428e7bde: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v13781;

    // 0x1428e7c19: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefd8 = v13834;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v14059;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001febe0 = 0xf509c3f6043d2ff;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001febf0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint128_t*)0x7fff001fec00 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t480;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec1f = v8077;
    *(uint8_t*)0x7fff001fec1e = v8078;
    *(uint8_t*)0x7fff001fec1d = v8079;
    *(uint8_t*)0x7fff001fec1c = v8080;
    *(uint8_t*)0x7fff001fec1b = v8081;
    *(uint8_t*)0x7fff001fec1a = v8082;
    *(uint8_t*)0x7fff001fec19 = v8083;
    *(uint8_t*)0x7fff001fec18 = v8084;
    *(uint8_t*)0x7fff001fec17 = v12532;
    *(uint8_t*)0x7fff001fec16 = v12533;
    *(uint8_t*)0x7fff001fec15 = v12534;
    *(uint8_t*)0x7fff001fec14 = v12535;
    *(uint8_t*)0x7fff001fec13 = v12536;
    *(uint8_t*)0x7fff001fec12 = v12537;
    *(uint8_t*)0x7fff001fec11 = v12538;
    *(uint128_t*)0x7fff001fec10 = v14206;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x60;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x4;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t481;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec3f = v12600;
    *(uint8_t*)0x7fff001fec3e = v12601;
    *(uint8_t*)0x7fff001fec3d = v12602;
    *(uint8_t*)0x7fff001fec3c = v12603;
    *(uint8_t*)0x7fff001fec3b = v12604;
    *(uint8_t*)0x7fff001fec3a = v12605;
    *(uint8_t*)0x7fff001fec39 = v12606;
    *(uint8_t*)0x7fff001fec38 = v12607;
    *(uint8_t*)0x7fff001fec37 = v12545;
    *(uint8_t*)0x7fff001fec36 = v12546;
    *(uint8_t*)0x7fff001fec35 = v12547;
    *(uint8_t*)0x7fff001fec34 = v12548;
    *(uint8_t*)0x7fff001fec33 = v12549;
    *(uint8_t*)0x7fff001fec32 = v12550;
    *(uint8_t*)0x7fff001fec31 = v12551;
    *(uint128_t*)0x7fff001fec30 = v14283;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t482;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = v12613;
    *(uint8_t*)0x7fff001fec6e = v12614;
    *(uint8_t*)0x7fff001fec6d = v12615;
    *(uint8_t*)0x7fff001fec6c = v12616;
    *(uint8_t*)0x7fff001fec6b = v12617;
    *(uint8_t*)0x7fff001fec6a = v12618;
    *(uint8_t*)0x7fff001fec69 = v12619;
    *(uint8_t*)0x7fff001fec67 = v8148;
    *(uint8_t*)0x7fff001fec66 = v8149;
    *(uint8_t*)0x7fff001fec65 = v8150;
    *(uint8_t*)0x7fff001fec64 = v8151;
    *(uint8_t*)0x7fff001fec63 = v8152;
    *(uint8_t*)0x7fff001fec62 = v8153;
    *(uint8_t*)0x7fff001fec61 = v8154;
    *(uint128_t*)0x7fff001fec60 = v14398;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x16;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint128_t*)0x7fff001feca0 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t483;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = v13046;
    *(uint8_t*)0x7fff001fecde = v13047;
    *(uint8_t*)0x7fff001fecdd = v13048;
    *(uint8_t*)0x7fff001fecdc = v13049;
    *(uint8_t*)0x7fff001fecdb = v13050;
    *(uint8_t*)0x7fff001fecda = v13051;
    *(uint8_t*)0x7fff001fecd9 = v13052;
    *(uint8_t*)0x7fff001fecd7 = v12747;
    *(uint8_t*)0x7fff001fecd6 = v12748;
    *(uint8_t*)0x7fff001fecd5 = v12749;
    *(uint8_t*)0x7fff001fecd4 = v12750;
    *(uint8_t*)0x7fff001fecd3 = v12751;
    *(uint8_t*)0x7fff001fecd2 = v12752;
    *(uint8_t*)0x7fff001fecd1 = v12753;
    *(uint128_t*)0x7fff001fecd0 = v14665;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t484;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v8469;
    *(uint8_t*)0x7fff001fed0e = v8470;
    *(uint8_t*)0x7fff001fed0d = v8471;
    *(uint8_t*)0x7fff001fed0c = v8472;
    *(uint8_t*)0x7fff001fed0b = v8473;
    *(uint8_t*)0x7fff001fed0a = v8474;
    *(uint8_t*)0x7fff001fed09 = v8475;
    *(uint8_t*)0x7fff001fed07 = v8458;
    *(uint8_t*)0x7fff001fed06 = v8459;
    *(uint8_t*)0x7fff001fed05 = v8460;
    *(uint8_t*)0x7fff001fed04 = v8461;
    *(uint8_t*)0x7fff001fed03 = v8462;
    *(uint8_t*)0x7fff001fed02 = v8463;
    *(uint8_t*)0x7fff001fed01 = v8464;
    *(uint128_t*)0x7fff001fed00 = v14780;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t485;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v8529;
    *(uint8_t*)0x7fff001fed3e = v8530;
    *(uint8_t*)0x7fff001fed3d = v8531;
    *(uint8_t*)0x7fff001fed3c = v8532;
    *(uint8_t*)0x7fff001fed3b = v8533;
    *(uint8_t*)0x7fff001fed3a = v8534;
    *(uint8_t*)0x7fff001fed39 = v8535;
    *(uint8_t*)0x7fff001fed37 = v8518;
    *(uint8_t*)0x7fff001fed36 = v8519;
    *(uint8_t*)0x7fff001fed35 = v8520;
    *(uint8_t*)0x7fff001fed34 = v8521;
    *(uint8_t*)0x7fff001fed33 = v8522;
    *(uint8_t*)0x7fff001fed32 = v8523;
    *(uint8_t*)0x7fff001fed31 = v8524;
    *(uint128_t*)0x7fff001fed30 = v14895;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0xfffffffffffffda80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f774d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001febe0 = v15109;

    // 0x141f774e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fed78 = v15130;

    // 0x141ae787d: push rbp
    *(uint8_t*)0x7fff001febd7 = t486;
    *(uint8_t*)0x7fff001febd6 = t487;
    *(uint8_t*)0x7fff001febd5 = t488;
    *(uint8_t*)0x7fff001febd4 = t489;
    *(uint8_t*)0x7fff001febd3 = t490;
    *(uint8_t*)0x7fff001febd2 = t491;
    *(uint8_t*)0x7fff001febd1 = t492;
    *(uint64_t*)0x7fff001febd0 = v14055;

    // 0x141ae788c: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001feaf8 = v15191;

    // 0x141ae7898: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001feb18 = v15204;

    // 0x141ae78a4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v15217;

    // 0x141ae78d4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd022a1821c791a45;

    // 0x141ae78da: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001feb88 = v15260;

    // 0x141ae78ea: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd022a1821c791a46;

    // 0x141ae7913: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v15322;

    // 0x141ae792f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feb9f = t493;
    *(uint8_t*)0x7fff001feb9e = t494;
    *(uint8_t*)0x7fff001feb9d = t495;
    *(uint8_t*)0x7fff001feb9c = t496;
    *(uint8_t*)0x7fff001feb9b = t497;
    *(uint8_t*)0x7fff001feb9a = t498;
    *(uint8_t*)0x7fff001feb99 = t499;
    *(uint64_t*)0x7fff001feb98 = v15357;

    // 0x141ae797e: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001feabf = t500;
    *(uint8_t*)0x7fff001feabe = t501;
    *(uint8_t*)0x7fff001feabd = t502;
    *(uint8_t*)0x7fff001feabc = t503;
    *(uint8_t*)0x7fff001feabb = t504;
    *(uint8_t*)0x7fff001feaba = t505;
    *(uint8_t*)0x7fff001feab9 = t506;
    *(uint64_t*)0x7fff001feab8 = v15388;

    // 0x141ae798d: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001feb00 = v15401;

    // 0x141ae799c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v15414;

    // 0x141ae79ab: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001feb10 = v15427;

    // 0x141ae79ca: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001febc7 = t507;
    *(uint8_t*)0x7fff001febc6 = t508;
    *(uint8_t*)0x7fff001febc5 = t509;
    *(uint8_t*)0x7fff001febc4 = t510;
    *(uint8_t*)0x7fff001febc3 = t511;
    *(uint8_t*)0x7fff001febc2 = t512;
    *(uint8_t*)0x7fff001febc1 = t513;
    *(uint64_t*)0x7fff001febc0 = v15444;

    // 0x141ae79d6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001febaf = t514;
    *(uint8_t*)0x7fff001febae = t515;
    *(uint8_t*)0x7fff001febad = t516;
    *(uint8_t*)0x7fff001febac = t517;
    *(uint8_t*)0x7fff001febab = t518;
    *(uint8_t*)0x7fff001febaa = t519;
    *(uint8_t*)0x7fff001feba9 = t520;
    *(uint64_t*)0x7fff001feba8 = v15457;

    // 0x141ae79e2: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001feba7 = t521;
    *(uint8_t*)0x7fff001feba6 = t522;
    *(uint8_t*)0x7fff001feba5 = t523;
    *(uint8_t*)0x7fff001feba4 = t524;
    *(uint8_t*)0x7fff001feba3 = t525;
    *(uint8_t*)0x7fff001feba2 = t526;
    *(uint8_t*)0x7fff001feba1 = t527;
    *(uint64_t*)0x7fff001feba0 = v15470;

    // 0x141ae79ee: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v15483;

    // 0x141ae79fd: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v15496;

    // 0x141ae7a0c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v15509;

    // 0x141ae7a1b: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v15522;

    // 0x141ae7a2a: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001feb08 = v15535;

    // 0x141ae7a3b: mov qword ptr [r11 + r8], r9
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v15442;

    // 0x141ae7a73: mov qword ptr [r9 + r8], rdx
    *(uint8_t*)0x7fff001fefef = t528;
    *(uint8_t*)0x7fff001fefee = t529;
    *(uint8_t*)0x7fff001fefed = t530;
    *(uint8_t*)0x7fff001fefec = t531;
    *(uint8_t*)0x7fff001fefeb = t532;
    *(uint8_t*)0x7fff001fefea = t533;
    *(uint8_t*)0x7fff001fefe9 = t534;
    *(uint64_t*)0x7fff001fefe8 = v15386;

    // 0x141ae7aab: mov qword ptr [r8 + rdx], rax
    *(uint8_t*)0x7fff001fefe7 = t535;
    *(uint8_t*)0x7fff001fefe6 = t536;
    *(uint8_t*)0x7fff001fefe5 = t537;
    *(uint8_t*)0x7fff001fefe4 = t538;
    *(uint8_t*)0x7fff001fefe3 = t539;
    *(uint8_t*)0x7fff001fefe2 = t540;
    *(uint8_t*)0x7fff001fefe1 = t541;
    *(uint64_t*)0x7fff001fefe0 = v15440;

    // 0x141ae7ae3: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15384;

    // 0x141ae7b07: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001febb8 = v15290;

    // 0x141ae7b1f: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fefd7 = t500;
    *(uint8_t*)0x7fff001fefd6 = t501;
    *(uint8_t*)0x7fff001fefd5 = t502;
    *(uint8_t*)0x7fff001fefd4 = t503;
    *(uint8_t*)0x7fff001fefd3 = t504;
    *(uint8_t*)0x7fff001fefd2 = t505;
    *(uint8_t*)0x7fff001fefd1 = t506;
    *(uint64_t*)0x7fff001fefd0 = v15388;

    // 0x141ae7b4d: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001feb28 = v15230;

    // 0x141ae7b61: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fefcf = t521;
    *(uint8_t*)0x7fff001fefce = t522;
    *(uint8_t*)0x7fff001fefcd = t523;
    *(uint8_t*)0x7fff001fefcc = t524;
    *(uint8_t*)0x7fff001fefcb = t525;
    *(uint8_t*)0x7fff001fefca = t526;
    *(uint8_t*)0x7fff001fefc9 = t527;
    *(uint64_t*)0x7fff001fefc8 = v15470;

    // 0x141ae7b71: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x609a35ad09715c12;

    // 0x141ae7bb4: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x7f;
    *(uint8_t*)0x7fff001feb5c = 0xff;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x1f;
    *(uint8_t*)0x7fff001feb59 = 0xeb;
    *(uint64_t*)0x7fff001feb58 = v15086;

    // 0x141ae7bf2: cmp rdx, r12
    *(bytes<0>*)<sym> = v16000;

    // 0x141ae7c2e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v15912;

    // 0x141ae7c40: cmp rcx, r9
    *(bytes<0>*)<sym> = v16122;

    // 0x141ae7c6a: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001feae0 = v16093;

    // 0x141ae7c82: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fead8 = v16175;

    // 0x141ae7ca8: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae7caf: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae7cc0: mov dword ptr [rcx + rbx], r15d
    *(uint32_t*)0x7fff001fea80 = 0x0;

    // 0x141ae7cd1: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001feb87 = 0x2b;
    *(uint8_t*)0x7fff001feb86 = 0xb2;
    *(uint8_t*)0x7fff001feb85 = 0x27;
    *(uint8_t*)0x7fff001feb84 = 0xcf;
    *(uint8_t*)0x7fff001feb83 = 0x8d;
    *(uint8_t*)0x7fff001feb82 = 0xe5;
    *(uint8_t*)0x7fff001feb81 = 0xb1;
    *(uint64_t*)0x7fff001feb80 = v15923;

    // 0x141ae7d85: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001feb78 = v16408;

    // 0x141ae7dab: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001feb68 = v16514;

    // 0x141ae7dee: mov dword ptr [rbp - 0x94], esi
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x141ae7e2d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3f4b4d9f69269458;

    // 0x141ae7e38: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x141ae7e49: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001feb70 = v16764;

    // 0x141ae7ea7: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fefc7 = t542;
    *(uint8_t*)0x7fff001fefc6 = t543;
    *(uint8_t*)0x7fff001fefc5 = t544;
    *(uint8_t*)0x7fff001fefc4 = t545;
    *(uint8_t*)0x7fff001fefc3 = t546;
    *(uint8_t*)0x7fff001fefc2 = t547;
    *(uint8_t*)0x7fff001fefc1 = t548;
    *(uint64_t*)0x7fff001fefc0 = v16887;

    // 0x141ae7f43: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fefbf = t549;
    *(uint8_t*)0x7fff001fefbe = t550;
    *(uint8_t*)0x7fff001fefbd = t551;
    *(uint8_t*)0x7fff001fefbc = t552;
    *(uint8_t*)0x7fff001fefbb = t553;
    *(uint8_t*)0x7fff001fefba = t554;
    *(uint8_t*)0x7fff001fefb9 = t555;
    *(uint64_t*)0x7fff001fefb8 = v17063;

    // 0x141ae7f7b: movups xmmword ptr [rcx + rax], xmm7
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x141ae7fb3: movups xmmword ptr [rcx + rax], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x141ae7feb: movups xmmword ptr [rcx + rax], xmm5
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x141ae8023: movups xmmword ptr [rcx + rax], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x141ae805b: movups xmmword ptr [rcx + rax], xmm3
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x141ae8093: movups xmmword ptr [rcx + rax], xmm2
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x141ae80cb: movups xmmword ptr [rcx + rax], xmm1
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x141ae8120: cmp r8, rax
    *(bytes<0>*)<sym> = t556;

    // 0x141ae8123: mov r9d, r13d
    *(bytes<0>*)<sym> = t557;

    // 0x141ae8126: adc r9d, 0
    *(bytes<0>*)<sym> = t558;

    // 0x141ae8153: cmp r11, rsi
    *(bytes<0>*)<sym> = t559;

    // 0x141ae8156: mov ebx, r13d
    *(bytes<0>*)<sym> = t557;

    // 0x141ae8159: adc ebx, 0
    *(bytes<0>*)<sym> = t560;

    // 0x141ae8166: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x141ae8189: cmp rdx, rcx
    *(bytes<0>*)<sym> = t561;

    // 0x141ae818c: adc r13d, 0
    *(bytes<0>*)<sym> = t562;

    // 0x141ae819e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001febc7 = t563;
    *(uint8_t*)0x7fff001febc6 = t564;
    *(uint8_t*)0x7fff001febc5 = t565;
    *(uint8_t*)0x7fff001febc4 = t566;
    *(uint8_t*)0x7fff001febc3 = t567;
    *(uint8_t*)0x7fff001febc2 = t568;
    *(uint8_t*)0x7fff001febc1 = t569;
    *(uint64_t*)0x7fff001febc0 = v17851;

    // 0x141ae8279: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fead7 = t570;
    *(uint8_t*)0x7fff001fead6 = t571;
    *(uint8_t*)0x7fff001fead5 = t572;
    *(uint8_t*)0x7fff001fead4 = t573;
    *(uint8_t*)0x7fff001fead3 = t574;
    *(uint8_t*)0x7fff001fead2 = t575;
    *(uint8_t*)0x7fff001fead1 = t576;
    *(uint64_t*)0x7fff001fead0 = v18104;

    // 0x141ae82cf: cmp r14, rax
    *(bytes<0>*)<sym> = t577;

    // 0x141ae82d7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v18221;

    // 0x141ae830e: and r10d, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x141ae8311: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001feb27 = t579;
    *(uint8_t*)0x7fff001feb26 = t580;
    *(uint8_t*)0x7fff001feb25 = t581;
    *(uint8_t*)0x7fff001feb24 = t582;
    *(uint8_t*)0x7fff001feb23 = t583;
    *(uint8_t*)0x7fff001feb22 = t584;
    *(uint8_t*)0x7fff001feb21 = t585;
    *(uint64_t*)0x7fff001feb20 = v18281;

    // 0x141ae8358: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v18369;

    // 0x141ae837c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdac3211e513a50a9;

    // 0x141ae8385: mov dword ptr [rbp - 0x8c], ecx
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x141ae83c6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd9b93df54e9fd0ad;

    // 0x141ae83cf: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001feba0 = v18511;

    // 0x141ae8418: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf5c53872756a7254;

    // 0x141ae8421: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x141ae846f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001feb98 = v18716;

    // 0x141ae847a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001febb7 = t586;
    *(uint8_t*)0x7fff001febb6 = t587;
    *(uint8_t*)0x7fff001febb5 = t588;
    *(uint8_t*)0x7fff001febb4 = t589;
    *(uint8_t*)0x7fff001febb3 = t590;
    *(uint8_t*)0x7fff001febb2 = t591;
    *(uint8_t*)0x7fff001febb1 = t592;
    *(uint64_t*)0x7fff001febb0 = v18738;

    // 0x141ae8494: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001feb97 = t593;
    *(uint8_t*)0x7fff001feb96 = t594;
    *(uint8_t*)0x7fff001feb95 = t595;
    *(uint8_t*)0x7fff001feb94 = t596;
    *(uint8_t*)0x7fff001feb93 = t597;
    *(uint8_t*)0x7fff001feb92 = t598;
    *(uint8_t*)0x7fff001feb91 = t599;
    *(uint64_t*)0x7fff001feb90 = v18763;

    // 0x141ae84b8: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0xce;

    // 0x141ae8511: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001feaf0 = v18940;

    // 0x141ae852c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae853a: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae854e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae8554: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x10000;

    // 0x141ae856d: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffef3f5;

    // 0x141ae868e: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x141ae8697: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001febc0 = v19532;

    // 0x141ae8723: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v19691;

    // 0x141ae8738: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2fb6eda2112fed61;

    // 0x141ae873f: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001febcf = 0x0;

    // 0x141ae877e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x43395434c56a50b4;

    // 0x141ae8786: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x141ae87cd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1e3dc775549fca8e;

    // 0x141ae87d4: mov dword ptr [rbp - 0x7c], r11d
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x141ae8852: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001feb6f = 0x25;
    *(uint8_t*)0x7fff001feb6e = 0x3e;
    *(uint8_t*)0x7fff001feb6d = 0xa2;
    *(uint8_t*)0x7fff001feb6c = 0x41;
    *(uint8_t*)0x7fff001feb6b = 0xe7;
    *(uint8_t*)0x7fff001feb6a = 0x3;
    *(uint8_t*)0x7fff001feb69 = 0x40;
    *(uint64_t*)0x7fff001feb68 = v20062;

    // 0x141ae8863: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v20082;

    // 0x141ae88a7: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001feb70 = v20188;

    // 0x141ae88ae: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001febb7 = t600;
    *(uint8_t*)0x7fff001febb6 = t601;
    *(uint8_t*)0x7fff001febb5 = t602;
    *(uint8_t*)0x7fff001febb4 = t603;
    *(uint8_t*)0x7fff001febb3 = t604;
    *(uint8_t*)0x7fff001febb2 = t605;
    *(uint8_t*)0x7fff001febb1 = t606;
    *(uint64_t*)0x7fff001febb0 = v20212;

    // 0x141ae88bc: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0xff;
    *(uint64_t*)0x7fff001feae8 = v18881;

    // 0x141ae88f4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xffffffffffff0000;

    // 0x141ae8900: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae8906: cmp r9, r10
    *(bytes<0>*)<sym> = v20233;

    // 0x141ae890c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae8ad3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001feba0 = v20883;

    // 0x141ae8b5f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001febb8 = v21076;

    // 0x141ae8b8f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001febb7 = t607;
    *(uint8_t*)0x7fff001febb6 = t608;
    *(uint8_t*)0x7fff001febb5 = t609;
    *(uint8_t*)0x7fff001febb4 = t610;
    *(uint8_t*)0x7fff001febb3 = t611;
    *(uint8_t*)0x7fff001febb2 = t612;
    *(uint8_t*)0x7fff001febb1 = t613;
    *(uint64_t*)0x7fff001febb0 = v21146;

    // 0x141ae8b97: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001febe7 = t607;
    *(uint8_t*)0x7fff001febe6 = t608;
    *(uint8_t*)0x7fff001febe5 = t609;
    *(uint8_t*)0x7fff001febe4 = t610;
    *(uint8_t*)0x7fff001febe3 = t611;
    *(uint8_t*)0x7fff001febe2 = t612;
    *(uint8_t*)0x7fff001febe1 = t613;
    *(uint64_t*)0x7fff001febe0 = v21146;

    // 0x141ae8b9a: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v20698;

    // 0x141ae8b9e: mov qword ptr [r10 + 0x10], r9
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v21118;

    // 0x141ae8ba2: mov qword ptr [r10 + 0x18], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v21126;

    // 0x141ae8bf5: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001fec6f = t614;
    *(uint8_t*)0x7fff001fec6e = t615;
    *(uint8_t*)0x7fff001fec6d = t616;
    *(uint8_t*)0x7fff001fec6c = t617;
    *(uint8_t*)0x7fff001fec6b = t618;
    *(uint8_t*)0x7fff001fec6a = t619;
    *(uint8_t*)0x7fff001fec69 = t620;
    *(uint64_t*)0x7fff001fec68 = v21283;

    // 0x141ae8c2f: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001feb88 = v21322;

    // 0x141ae8c5e: mov qword ptr [r10 + 0xa8], rdx
    *(uint8_t*)0x7fff001fec8f = t621;
    *(uint8_t*)0x7fff001fec8e = t622;
    *(uint8_t*)0x7fff001fec8d = t623;
    *(uint8_t*)0x7fff001fec8c = t624;
    *(uint8_t*)0x7fff001fec8b = t625;
    *(uint8_t*)0x7fff001fec8a = t626;
    *(uint8_t*)0x7fff001fec89 = t627;
    *(uint64_t*)0x7fff001fec88 = v21386;

    // 0x141ae8db8: mov qword ptr [r15 + 0xe8], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v21439;

    // 0x141ae8e2f: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v21548;

    // 0x141ae8f44: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21873;

    // 0x141ae8fab: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21881;

    // 0x141ae8fb9: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22014;

    // 0x141ae8fd3: mov qword ptr [r12 + 0x178], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22363;

    // 0x141ae8fdb: mov qword ptr [r12 + 0x180], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22371;

    // 0x141ae9082: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fed7f = t628;
    *(uint8_t*)0x7fff001fed7e = t629;
    *(uint8_t*)0x7fff001fed7d = t630;
    *(uint8_t*)0x7fff001fed7c = t631;
    *(uint8_t*)0x7fff001fed7b = t632;
    *(uint8_t*)0x7fff001fed7a = t633;
    *(uint8_t*)0x7fff001fed79 = t634;
    *(uint64_t*)0x7fff001fed78 = v22557;

    // 0x142a3832b: push rbp
    *(uint8_t*)0x7fff001febd7 = t635;
    *(uint8_t*)0x7fff001febd6 = t636;
    *(uint8_t*)0x7fff001febd5 = t637;
    *(uint8_t*)0x7fff001febd4 = t638;
    *(uint8_t*)0x7fff001febd3 = t639;
    *(uint8_t*)0x7fff001febd2 = t640;
    *(uint8_t*)0x7fff001febd1 = t641;
    *(uint64_t*)0x7fff001febd0 = v22796;

    // 0x142a38352: cmp r14, rax
    *(bytes<0>*)<sym> = t642;

    // 0x142a3836d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001feba7 = t643;
    *(uint8_t*)0x7fff001feba6 = t644;
    *(uint8_t*)0x7fff001feba5 = t645;
    *(uint8_t*)0x7fff001feba4 = t646;
    *(uint8_t*)0x7fff001feba3 = t647;
    *(uint8_t*)0x7fff001feba2 = t648;
    *(uint8_t*)0x7fff001feba1 = t649;
    *(uint64_t*)0x7fff001feba0 = v22852;

    // 0x142a38398: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001febb7 = t650;
    *(uint8_t*)0x7fff001febb6 = t651;
    *(uint8_t*)0x7fff001febb5 = t652;
    *(uint8_t*)0x7fff001febb4 = t653;
    *(uint8_t*)0x7fff001febb3 = t654;
    *(uint8_t*)0x7fff001febb2 = t655;
    *(uint8_t*)0x7fff001febb1 = t656;
    *(uint64_t*)0x7fff001febb0 = v22869;

    // 0x142a383c1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v22846;

    // 0x142a383dc: cmp r14, rax
    *(bytes<0>*)<sym> = t657;

    // 0x142a383ef: cmp r14, rax
    *(bytes<0>*)<sym> = t658;

    // 0x142a383f2: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001feb2f = t659;
    *(uint8_t*)0x7fff001feb2e = t660;
    *(uint8_t*)0x7fff001feb2d = t661;
    *(uint8_t*)0x7fff001feb2c = t662;
    *(uint8_t*)0x7fff001feb2b = t663;
    *(uint8_t*)0x7fff001feb2a = t664;
    *(uint8_t*)0x7fff001feb29 = t665;
    *(uint64_t*)0x7fff001feb28 = v22825;

    // 0x142a383fd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v23012;

    // 0x142a38407: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feb9f = t666;
    *(uint8_t*)0x7fff001feb9e = t667;
    *(uint8_t*)0x7fff001feb9d = t668;
    *(uint8_t*)0x7fff001feb9c = t669;
    *(uint8_t*)0x7fff001feb9b = t670;
    *(uint8_t*)0x7fff001feb9a = t671;
    *(uint8_t*)0x7fff001feb99 = t672;
    *(uint64_t*)0x7fff001feb98 = v23027;

    // 0x142a38426: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001feaf7 = t673;
    *(uint8_t*)0x7fff001feaf6 = t674;
    *(uint8_t*)0x7fff001feaf5 = t675;
    *(uint8_t*)0x7fff001feaf4 = t676;
    *(uint8_t*)0x7fff001feaf3 = t677;
    *(uint8_t*)0x7fff001feaf2 = t678;
    *(uint8_t*)0x7fff001feaf1 = t679;
    *(uint64_t*)0x7fff001feaf0 = v22823;

    // 0x142a3842d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fea57 = t680;
    *(uint8_t*)0x7fff001fea56 = t681;
    *(uint8_t*)0x7fff001fea55 = t682;
    *(uint8_t*)0x7fff001fea54 = t683;
    *(uint8_t*)0x7fff001fea53 = t684;
    *(uint8_t*)0x7fff001fea52 = t685;
    *(uint8_t*)0x7fff001fea51 = t686;
    *(uint64_t*)0x7fff001fea50 = v23068;

    // 0x142a384aa: cmp ecx, 0x9f070b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a384b4: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x7f;
    *(uint8_t*)0x7fff001feb74 = 0xff;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x1f;
    *(uint8_t*)0x7fff001feb71 = 0xeb;
    *(uint64_t*)0x7fff001feb70 = v22181;

    // 0x142a384bb: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a384e7: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v23227;

    // 0x142a38502: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a38511: cmp ecx, 0xfcdd7b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a38525: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a38533: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a38546: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fead7 = t687;
    *(uint8_t*)0x7fff001fead6 = t688;
    *(uint8_t*)0x7fff001fead5 = t689;
    *(uint8_t*)0x7fff001fead4 = t690;
    *(uint8_t*)0x7fff001fead3 = t691;
    *(uint8_t*)0x7fff001fead2 = t692;
    *(uint8_t*)0x7fff001fead1 = t693;
    *(uint64_t*)0x7fff001fead0 = v23491;

    // 0x142a38551: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v23504;

    // 0x142a3855c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v23517;

    // 0x142a38567: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v23530;

    // 0x142a38572: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001feae7 = t694;
    *(uint8_t*)0x7fff001feae6 = t695;
    *(uint8_t*)0x7fff001feae5 = t696;
    *(uint8_t*)0x7fff001feae4 = t697;
    *(uint8_t*)0x7fff001feae3 = t698;
    *(uint8_t*)0x7fff001feae2 = t699;
    *(uint8_t*)0x7fff001feae1 = t700;
    *(uint64_t*)0x7fff001feae0 = v23543;

    // 0x142a3857d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x60;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x4;
    *(uint64_t*)0x7fff001feb08 = v23556;

    // 0x142a38588: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fea8f = t701;
    *(uint8_t*)0x7fff001fea8e = t702;
    *(uint8_t*)0x7fff001fea8d = t703;
    *(uint8_t*)0x7fff001fea8c = t704;
    *(uint8_t*)0x7fff001fea8b = t705;
    *(uint8_t*)0x7fff001fea8a = t706;
    *(uint8_t*)0x7fff001fea89 = t707;
    *(uint64_t*)0x7fff001fea88 = v23569;

    // 0x142a38596: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001feb17 = t708;
    *(uint8_t*)0x7fff001feb16 = t709;
    *(uint8_t*)0x7fff001feb15 = t710;
    *(uint8_t*)0x7fff001feb14 = t711;
    *(uint8_t*)0x7fff001feb13 = t712;
    *(uint8_t*)0x7fff001feb12 = t713;
    *(uint8_t*)0x7fff001feb11 = t714;
    *(uint64_t*)0x7fff001feb10 = v23582;

    // 0x142a385ab: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v23597;

    // 0x142a385b9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v23610;

    // 0x142a385c7: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fea77 = t715;
    *(uint8_t*)0x7fff001fea76 = t716;
    *(uint8_t*)0x7fff001fea75 = t717;
    *(uint8_t*)0x7fff001fea74 = t718;
    *(uint8_t*)0x7fff001fea73 = t719;
    *(uint8_t*)0x7fff001fea72 = t720;
    *(uint8_t*)0x7fff001fea71 = t721;
    *(uint64_t*)0x7fff001fea70 = v23623;

    // 0x142a385d5: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v23636;

    // 0x142a385e3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001feadf = t722;
    *(uint8_t*)0x7fff001feade = t723;
    *(uint8_t*)0x7fff001feadd = t724;
    *(uint8_t*)0x7fff001feadc = t725;
    *(uint8_t*)0x7fff001feadb = t726;
    *(uint8_t*)0x7fff001feada = t727;
    *(uint8_t*)0x7fff001fead9 = t728;
    *(uint64_t*)0x7fff001fead8 = v23649;

    // 0x142a385f1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001feb8f = t729;
    *(uint8_t*)0x7fff001feb8e = t730;
    *(uint8_t*)0x7fff001feb8d = t731;
    *(uint8_t*)0x7fff001feb8c = t732;
    *(uint8_t*)0x7fff001feb8b = t733;
    *(uint8_t*)0x7fff001feb8a = t734;
    *(uint8_t*)0x7fff001feb89 = t735;
    *(uint64_t*)0x7fff001feb88 = v23662;

    // 0x142a385fc: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v23675;

    // 0x142a3860a: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v23688;

    // 0x142a38618: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v23701;

    // 0x142a38626: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v23714;

    // 0x142a38634: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v23727;

    // 0x142a38642: movups xmmword ptr [r11 + rsi], xmm0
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

    // 0x142a38684: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fea87 = 0xb9;
    *(uint8_t*)0x7fff001fea86 = 0x54;
    *(uint8_t*)0x7fff001fea85 = 0xfc;
    *(uint8_t*)0x7fff001fea84 = 0xdd;
    *(uint8_t*)0x7fff001fea83 = 0x7b;
    *(uint8_t*)0x7fff001fea82 = 0x9f;
    *(uint8_t*)0x7fff001fea81 = 0x7;
    *(uint64_t*)0x7fff001fea80 = v23816;

    // 0x142a3869f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fea7f = t736;
    *(uint8_t*)0x7fff001fea7e = t737;
    *(uint8_t*)0x7fff001fea7d = t738;
    *(uint8_t*)0x7fff001fea7c = t739;
    *(uint8_t*)0x7fff001fea7b = t740;
    *(uint8_t*)0x7fff001fea7a = t741;
    *(uint8_t*)0x7fff001fea79 = t742;
    *(uint64_t*)0x7fff001fea78 = v23863;

    // 0x142a386bb: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001fef1f = t743;
    *(uint8_t*)0x7fff001fef1e = t744;
    *(uint8_t*)0x7fff001fef1d = t745;
    *(uint8_t*)0x7fff001fef1c = t746;
    *(uint8_t*)0x7fff001fef1b = t747;
    *(uint8_t*)0x7fff001fef1a = t748;
    *(uint8_t*)0x7fff001fef19 = t749;
    *(uint64_t*)0x7fff001fef18 = v23884;

    // 0x142a386ed: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x1;
    *(uint8_t*)0x7fff001fea23 = 0x40;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x3d;
    *(uint64_t*)0x7fff001fea20 = v23595;
```
