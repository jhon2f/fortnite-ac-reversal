# Devirtualized pseudocode — chain driver_1403cdf71

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cdf71` |
| seed | `0x4a302baad772d09f` |
| insns_emulated | `4000` |
| expected_insns | `5396` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1418efb1a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3689 |
| raw mem_writes | 2631 |
| stmts after lifting | 6320 |
| constant-only writes before fold | 3897 |
| constant-only writes after fold  | 3897 |
| byte-stores coalesced | 274 |
| stmts killed by DCE | 3177 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xe2f004144f8fd75a
   rcx = 0xd683fd447602cda2
   rdx = 0x8a5e53eafc2c49c2
   r12 = 0x0
   r13 = 0x6e9a8d4c2740aac9
   rsp = 0x7fff001fed88
   rip = 0x1418efb1d
```

## CSE common sub-expressions

```
    t1 = (v8896 - v8894)
    t2 = (v9115 + v8894)
    t3 = (v9140 - v9138)
    t4 = (v9150 + v9138)
    t5 = (v9204 * v3058)
    t6 = (v9206 - v9230)
    t7 = (v9583 - v9585)
    t8 = (v9595 + v9585)
    t9 = (v9697 * v9699)
   t10 = (v9747 - v9749)
   t11 = (v9751 - v9740)
   t12 = (v9769 + v9767)
   t13 = (v9793 + v9779)
   t14 = (v9701 + v9226)
   t15 = (v14425 - v14427)
   t16 = (v14429 + v14418)
   t17 = (v14441 + v14437)
   t18 = (v14470 >> 0x24)
   t19 = (v14468 - 0x1)
   t20 = (v14479 & v14497)
   t21 = concat(0x0, ((v14519 == 0) ? 0x1 : 0x0))
   t22 = zext<?>(v14523)
   t23 = zext<?>(v14532)
   t24 = (v14533 << 0x24)
   t25 = (v14542 | v14499)
   t26 = zext<?>(v14698)
   t27 = (v14973 - v14971)
   t28 = (v14975 + v14964)
   t29 = (v14983 - v14569)
   t30 = (v14991 - v14956)
   t31 = (v15007 + v14999)
   t32 = (v19011 * v10655)
   t33 = (v19019 ^ v19017)
   t34 = (v19021 * v19017)
   t35 = (v19032 >> 0x3c)
   t36 = (v19041 >> 0x20)
   t37 = (v19043 >> (zext<64>(extract<7:0>(v19034)) & 0x3f))
   t38 = (v19050 ^ v19028)
   t39 = (v19067 * v19017)
   t40 = (v19080 ^ v19078)
   t41 = (v19082 * v19078)
   t42 = (v19093 >> 0x3c)
   t43 = (v19102 >> 0x20)
   t44 = (v19104 >> (zext<64>(extract<7:0>(v19095)) & 0x3f))
   t45 = (v19111 ^ v19089)
   t46 = (v19118 * v19078)
   t47 = (v19074 ^ v19125)
   t48 = (v19136 ^ v19129)
   t49 = (v19147 ^ v19145)
   t50 = (v19149 * v19145)
   t51 = (v19160 >> 0x3c)
   t52 = (v19169 >> 0x20)
   t53 = (v19171 >> (zext<64>(extract<7:0>(v19162)) & 0x3f))
   t54 = (v19178 ^ v19156)
   t55 = (v19185 * v19145)
   t56 = (v19192 ^ v19125)
   t57 = (v19205 ^ v19203)
   t58 = (v19207 * v19203)
   t59 = (v19218 >> 0x3c)
   t60 = (v19227 >> 0x20)
   t61 = (v19229 >> (zext<64>(extract<7:0>(v19220)) & 0x3f))
   t62 = (v19243 ^ v19196)
   t63 = (v19245 | v19138)
   t64 = (v19236 ^ v19214)
   t65 = (v19259 * v19203)
   t66 = (v19266 ^ v19125)
   t67 = (v19277 ^ v19270)
   t68 = (v19279 | v19252)
   t69 = concat(0x0, ((v19315 == 1) ? 0x1 : 0x0))
   t70 = (v19013 ^ v19319)
   t71 = (v19321 * v19319)
   t72 = (v19332 >> 0x3c)
   t73 = (v19341 >> 0x20)
   t74 = (v19343 >> (zext<64>(extract<7:0>(v19334)) & 0x3f))
   t75 = (v19350 ^ v19328)
   t76 = (v19364 * v19319)
   t77 = (v19371 ^ v19125)
   t78 = (v19469 + v19461)
   t79 = (v19601 - v19603)
   t80 = (v19605 + v19594)
   t81 = (v19621 - v19603)
   t82 = (v19613 - v19686)
   t83 = (v19698 + v19690)
   t84 = (v19623 - v19686)
   t85 = (v19686 + v19603)
   t86 = (v19756 - v19758)
   t87 = (v19774 - v19758)
   t88 = (v19758 + v19770)
   t89 = (v19776 - v19770)
   t90 = (v19760 - v19770)
   t91 = (v19875 * v19873)
   t92 = (v20054 * v20046)
   t93 = (v20060 * v20046)
   t94 = -(v20050)
   t95 = (v20056 + v20066)
   t96 = (v20062 + v20066)
   t97 = (v20152 - v20154)
   t98 = (v20156 - v20145)
   t99 = (v20172 + v20164)
  t100 = (v20262 + v20248)
  t101 = (v20329 * v20331)
  t102 = -(v20345)
  t103 = -(v20371)
  t104 = (v20337 - v20371)
  t105 = (v20399 + v20449)
  t106 = (v20407 - v20449)
  t107 = (v20467 - v20371)
  t108 = (v20493 - v20445)
  t109 = (v20554 * v20556)
  t110 = (v20585 * v20587)
  t111 = (v20618 * v20620)
  t112 = (v20642 & v20638)
  t113 = (v20651 & v20638)
  t114 = (v20653 * v20644)
  t115 = (v20666 >> 0x2a)
  t116 = zext<?>(v20677)
  t117 = zext<?>(v20682)
  t118 = zext<?>(v20687)
  t119 = (v20688 << 0x2a)
  t120 = (v20696 + v20664)
  t121 = (v20711 & v20713)
  t122 = (v20724 & v20713)
  t123 = (v20737 - v20735)
  t124 = (v20726 >> 0x24)
  t125 = zext<?>(v20773)
  t126 = (v20774 << 0x24)
  t127 = (v20728 - v20735)
  t128 = (v20800 + v20793)
  t129 = (v20747 + v20735)
  t130 = (v20808 - v20747)
  t131 = (v21239 - v21217)
  t132 = (v21261 + v21253)
  t133 = zext<?>(v21674)
  t134 = zext<?>(v21677)
  t135 = zext<?>(v21687)
  t136 = (v22002 ^ v22000)
  t137 = (v22004 * v22000)
  t138 = (v22015 >> 0x3c)
  t139 = (v22024 >> 0x20)
  t140 = (v22026 >> (zext<64>(extract<7:0>(v22017)) & 0x3f))
  t141 = (v22033 ^ v22011)
  t142 = (v22048 * v22000)
  t143 = (v22061 ^ v22059)
  t144 = (v22065 * v22059)
  t145 = (v22076 >> 0x3c)
  t146 = (v22085 >> 0x20)
  t147 = (v22087 >> (zext<64>(extract<7:0>(v22078)) & 0x3f))
  t148 = (v22094 ^ v22072)
  t149 = (v22110 ^ v22108)
  t150 = (v22112 * v22108)
  t151 = (v22123 >> 0x3c)
  t152 = (v22132 >> 0x20)
  t153 = (v22134 >> (zext<64>(extract<7:0>(v22125)) & 0x3f))
  t154 = (v22101 * v22059)
  t155 = (v22141 ^ v22119)
  t156 = (v22152 * v22108)
  t157 = (v22159 ^ v22055)
  t158 = (v22172 ^ v22170)
  t159 = (v22185 * v22170)
  t160 = (v22196 >> 0x3c)
  t161 = (v22205 >> 0x20)
  t162 = (v22207 >> (zext<64>(extract<7:0>(v22198)) & 0x3f))
  t163 = (v22221 ^ v22163)
  t164 = (v22214 ^ v22192)
  t165 = (v22230 * v22170)
  t166 = (v22237 ^ v22055)
  t167 = (v22248 ^ v22241)
  t168 = (v22148 ^ v22055)
  t169 = (v22279 + v22261)
  t170 = (v22250 | v22223)
  t171 = concat(0x0, ((v22301 == 1) ? 0x1 : 0x0))
  t172 = (v22322 ^ v22320)
  t173 = (v22324 * v22320)
  t174 = (v22335 >> 0x3c)
  t175 = (v22344 >> 0x20)
  t176 = (v22346 >> (zext<64>(extract<7:0>(v22337)) & 0x3f))
  t177 = (v22353 ^ v22331)
  t178 = (v22373 * v22320)
  t179 = (v22380 ^ v22055)
  t180 = concat(0x0, ((v22406 == 1) ? 0x1 : 0x0))
  t181 = (v22412 ^ v22410)
  t182 = (v22414 * v22410)
  t183 = (v22425 >> 0x3c)
  t184 = (v22434 >> 0x20)
  t185 = (v22436 >> (zext<64>(extract<7:0>(v22427)) & 0x3f))
  t186 = zext<?>(v22450)
  t187 = (v22443 ^ v22421)
  t188 = (v22469 * v22410)
  t189 = (v22482 ^ v22480)
  t190 = (v22484 * v22480)
  t191 = (v22495 >> 0x3c)
  t192 = (v22504 >> 0x20)
  t193 = (v22506 >> (zext<64>(extract<7:0>(v22497)) & 0x3f))
  t194 = (v22513 ^ v22491)
  t195 = (v22520 * v22480)
  t196 = (v22527 ^ v22476)
  t197 = (v22538 ^ v22531)
  t198 = (v22549 ^ v22547)
  t199 = (v22551 * v22547)
  t200 = (v22562 >> 0x3c)
  t201 = (v22571 >> 0x20)
  t202 = (v22573 >> (zext<64>(extract<7:0>(v22564)) & 0x3f))
  t203 = (v22580 ^ v22558)
  t204 = (v22587 * v22547)
  t205 = (v22594 ^ v22476)
  t206 = (v22607 ^ v22605)
  t207 = (v22609 * v22605)
  t208 = (v22620 >> 0x3c)
  t209 = (v22629 >> 0x20)
  t210 = (v22631 >> (zext<64>(extract<7:0>(v22622)) & 0x3f))
  t211 = (v22645 ^ v22598)
  t212 = (v22647 | v22540)
  t213 = (v22638 ^ v22616)
  t214 = (v22661 * v22605)
  t215 = (v22668 ^ v22476)
  t216 = (v22679 ^ v22672)
  t217 = (v22281 * v22451)
  t218 = (v22716 - v22688)
  t219 = (v22681 | v22654)
  t220 = concat(0x0, ((v22742 == 1) ? 0x1 : 0x0))
  t221 = (v22748 ^ v22746)
  t222 = (v22750 * v22746)
  t223 = (v22761 >> 0x3c)
  t224 = (v22770 >> 0x20)
  t225 = (v22772 >> (zext<64>(extract<7:0>(v22763)) & 0x3f))
  t226 = zext<?>(v22786)
  t227 = (v22779 ^ v22757)
  t228 = (v22805 * v22746)
  t229 = (v22812 ^ v22476)
  t230 = (v22726 + v22688)
  t231 = (v22816 - v22823)
  t232 = (v22850 + v22831)
  t233 = (v22862 ^ v22860)
  t234 = (v22864 * v22860)
  t235 = (v22875 >> 0x3c)
  t236 = (v22884 >> 0x20)
  t237 = (v22886 >> (zext<64>(extract<7:0>(v22877)) & 0x3f))
  t238 = (v22852 * v22787)
  t239 = (v22900 + v22823)
  t240 = (v22893 ^ v22871)
  t241 = (v22914 * v22860)
  t242 = (v22927 ^ v22925)
  t243 = (v22929 * v22925)
  t244 = (v22940 >> 0x3c)
  t245 = (v22949 >> 0x20)
  t246 = (v22951 >> (zext<64>(extract<7:0>(v22942)) & 0x3f))
  t247 = (v22958 ^ v22936)
  t248 = (v22965 * v22925)
  t249 = (v22972 ^ v22921)
  t250 = (v22985 ^ v22983)
  t251 = (v22987 * v22983)
  t252 = (v22998 >> 0x3c)
  t253 = (v23007 >> 0x20)
  t254 = (v23009 >> (zext<64>(extract<7:0>(v23000)) & 0x3f))
  t255 = (v23023 ^ v22976)
  t256 = (v23016 ^ v22994)
  t257 = (v23032 * v22983)
  t258 = (v23039 ^ v22921)
  t259 = (v23050 ^ v23043)
  t260 = (v23052 | v23025)
  t261 = (v23068 ^ v23066)
  t262 = (v23070 * v23066)
  t263 = (v23081 >> 0x3c)
  t264 = (v23090 >> 0x20)
  t265 = (v23092 >> (zext<64>(extract<7:0>(v23083)) & 0x3f))
  t266 = (v23099 ^ v23077)
  t267 = (v23106 * v23066)
  t268 = (v23113 ^ v22921)
  t269 = (v23124 ^ v23117)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v3002)
  t355 = extract<55:48>(v3002)
  t356 = extract<47:40>(v3002)
  t357 = extract<39:32>(v3002)
  t358 = extract<31:24>(v3002)
  t359 = extract<23:16>(v3002)
  t360 = extract<15:8>(v3002)
  t361 = extract<63:56>(v3019)
  t362 = extract<55:48>(v3019)
  t363 = extract<47:40>(v3019)
  t364 = extract<39:32>(v3019)
  t365 = extract<31:24>(v3019)
  t366 = extract<23:16>(v3019)
  t367 = extract<15:8>(v3019)
  t368 = extract<63:56>(v3045)
  t369 = extract<55:48>(v3045)
  t370 = extract<47:40>(v3045)
  t371 = extract<39:32>(v3045)
  t372 = extract<31:24>(v3045)
  t373 = extract<23:16>(v3045)
  t374 = extract<15:8>(v3045)
  t375 = extract<63:56>(v3058)
  t376 = extract<55:48>(v3058)
  t377 = extract<47:40>(v3058)
  t378 = extract<39:32>(v3058)
  t379 = extract<31:24>(v3058)
  t380 = extract<23:16>(v3058)
  t381 = extract<15:8>(v3058)
  t382 = extract<63:56>(v3084)
  t383 = extract<55:48>(v3084)
  t384 = extract<47:40>(v3084)
  t385 = extract<39:32>(v3084)
  t386 = extract<31:24>(v3084)
  t387 = extract<23:16>(v3084)
  t388 = extract<15:8>(v3084)
  t389 = extract<63:56>(v3097)
  t390 = extract<55:48>(v3097)
  t391 = extract<47:40>(v3097)
  t392 = extract<39:32>(v3097)
  t393 = extract<31:24>(v3097)
  t394 = extract<23:16>(v3097)
  t395 = extract<15:8>(v3097)
  t396 = extract<63:56>(v3110)
  t397 = extract<55:48>(v3110)
  t398 = extract<47:40>(v3110)
  t399 = extract<39:32>(v3110)
  t400 = extract<31:24>(v3110)
  t401 = extract<23:16>(v3110)
  t402 = extract<15:8>(v3110)
  t403 = extract<63:56>(v3123)
  t404 = extract<55:48>(v3123)
  t405 = extract<47:40>(v3123)
  t406 = extract<39:32>(v3123)
  t407 = extract<31:24>(v3123)
  t408 = extract<23:16>(v3123)
  t409 = extract<15:8>(v3123)
  t410 = extract<63:56>(v3136)
  t411 = extract<55:48>(v3136)
  t412 = extract<47:40>(v3136)
  t413 = extract<39:32>(v3136)
  t414 = extract<31:24>(v3136)
  t415 = extract<23:16>(v3136)
  t416 = extract<15:8>(v3136)
  t417 = extract<63:56>(v3149)
  t418 = extract<55:48>(v3149)
  t419 = extract<47:40>(v3149)
  t420 = extract<39:32>(v3149)
  t421 = extract<31:24>(v3149)
  t422 = extract<23:16>(v3149)
  t423 = extract<15:8>(v3149)
  t424 = extract<63:56>(v9119)
  t425 = extract<55:48>(v9119)
  t426 = extract<47:40>(v9119)
  t427 = extract<39:32>(v9119)
  t428 = extract<31:24>(v9119)
  t429 = extract<23:16>(v9119)
  t430 = extract<15:8>(v9119)
  t431 = extract<63:56>(v9154)
  t432 = extract<55:48>(v9154)
  t433 = extract<47:40>(v9154)
  t434 = extract<39:32>(v9154)
  t435 = extract<31:24>(v9154)
  t436 = extract<23:16>(v9154)
  t437 = extract<15:8>(v9154)
  t438 = extract<63:56>(v9226)
  t439 = extract<55:48>(v9226)
  t440 = extract<47:40>(v9226)
  t441 = extract<39:32>(v9226)
  t442 = extract<31:24>(v9226)
  t443 = extract<23:16>(v9226)
  t444 = extract<15:8>(v9226)
  t445 = extract<63:56>(v9278)
  t446 = extract<55:48>(v9278)
  t447 = extract<47:40>(v9278)
  t448 = extract<39:32>(v9278)
  t449 = extract<31:24>(v9278)
  t450 = extract<23:16>(v9278)
  t451 = extract<15:8>(v9278)
  t452 = extract<63:56>(v9599)
  t453 = extract<55:48>(v9599)
  t454 = extract<47:40>(v9599)
  t455 = extract<39:32>(v9599)
  t456 = extract<31:24>(v9599)
  t457 = extract<23:16>(v9599)
  t458 = extract<15:8>(v9599)
  t459 = extract<63:56>(v9678)
  t460 = extract<55:48>(v9678)
  t461 = extract<47:40>(v9678)
  t462 = extract<39:32>(v9678)
  t463 = extract<31:24>(v9678)
  t464 = extract<23:16>(v9678)
  t465 = extract<15:8>(v9678)
  t466 = extract<63:56>(v9719)
  t467 = extract<55:48>(v9719)
  t468 = extract<47:40>(v9719)
  t469 = extract<39:32>(v9719)
  t470 = extract<31:24>(v9719)
  t471 = extract<23:16>(v9719)
  t472 = extract<15:8>(v9719)
  t473 = extract<63:56>(v9801)
  t474 = extract<55:48>(v9801)
  t475 = extract<47:40>(v9801)
  t476 = extract<39:32>(v9801)
  t477 = extract<31:24>(v9801)
  t478 = extract<23:16>(v9801)
  t479 = extract<15:8>(v9801)
  t480 = extract<63:56>(v9970)
  t481 = extract<55:48>(v9970)
  t482 = extract<47:40>(v9970)
  t483 = extract<39:32>(v9970)
  t484 = extract<31:24>(v9970)
  t485 = extract<23:16>(v9970)
  t486 = extract<15:8>(v9970)
  t487 = extract<63:56>(v10005)
  t488 = extract<55:48>(v10005)
  t489 = extract<47:40>(v10005)
  t490 = extract<39:32>(v10005)
  t491 = extract<31:24>(v10005)
  t492 = extract<23:16>(v10005)
  t493 = extract<15:8>(v10005)
  t494 = extract<63:56>(v10040)
  t495 = extract<55:48>(v10040)
  t496 = extract<47:40>(v10040)
  t497 = extract<39:32>(v10040)
  t498 = extract<31:24>(v10040)
  t499 = extract<23:16>(v10040)
  t500 = extract<15:8>(v10040)
  t501 = extract<63:56>(v10075)
  t502 = extract<55:48>(v10075)
  t503 = extract<47:40>(v10075)
  t504 = extract<39:32>(v10075)
  t505 = extract<31:24>(v10075)
  t506 = extract<23:16>(v10075)
  t507 = extract<15:8>(v10075)
  t508 = extract<63:56>(v10110)
  t509 = extract<55:48>(v10110)
  t510 = extract<47:40>(v10110)
  t511 = extract<39:32>(v10110)
  t512 = extract<31:24>(v10110)
  t513 = extract<23:16>(v10110)
  t514 = extract<15:8>(v10110)
  t515 = extract<63:56>(v10129)
  t516 = extract<55:48>(v10129)
  t517 = extract<47:40>(v10129)
  t518 = extract<39:32>(v10129)
  t519 = extract<31:24>(v10129)
  t520 = extract<23:16>(v10129)
  t521 = extract<15:8>(v10129)
  t522 = extract<63:56>(v10499)
  t523 = extract<55:48>(v10499)
  t524 = extract<47:40>(v10499)
  t525 = extract<39:32>(v10499)
  t526 = extract<31:24>(v10499)
  t527 = extract<23:16>(v10499)
  t528 = extract<15:8>(v10499)
  t529 = extract<63:56>(v10539)
  t530 = extract<55:48>(v10539)
  t531 = extract<47:40>(v10539)
  t532 = extract<39:32>(v10539)
  t533 = extract<31:24>(v10539)
  t534 = extract<23:16>(v10539)
  t535 = extract<15:8>(v10539)
  t536 = extract<63:56>(v10552)
  t537 = extract<55:48>(v10552)
  t538 = extract<47:40>(v10552)
  t539 = extract<39:32>(v10552)
  t540 = extract<31:24>(v10552)
  t541 = extract<23:16>(v10552)
  t542 = extract<15:8>(v10552)
  t543 = extract<63:56>(v10655)
  t544 = extract<55:48>(v10655)
  t545 = extract<47:40>(v10655)
  t546 = extract<39:32>(v10655)
  t547 = extract<31:24>(v10655)
  t548 = extract<23:16>(v10655)
  t549 = extract<15:8>(v10655)
  t550 = extract<63:56>(v10710)
  t551 = extract<55:48>(v10710)
  t552 = extract<47:40>(v10710)
  t553 = extract<39:32>(v10710)
  t554 = extract<31:24>(v10710)
  t555 = extract<23:16>(v10710)
  t556 = extract<15:8>(v10710)
  t557 = extract<63:56>(v10736)
  t558 = extract<55:48>(v10736)
  t559 = extract<47:40>(v10736)
  t560 = extract<39:32>(v10736)
  t561 = extract<31:24>(v10736)
  t562 = extract<23:16>(v10736)
  t563 = extract<15:8>(v10736)
  t564 = extract<63:56>(v10749)
  t565 = extract<55:48>(v10749)
  t566 = extract<47:40>(v10749)
  t567 = extract<39:32>(v10749)
  t568 = extract<31:24>(v10749)
  t569 = extract<23:16>(v10749)
  t570 = extract<15:8>(v10749)
  t571 = extract<63:56>(v10762)
  t572 = extract<55:48>(v10762)
  t573 = extract<47:40>(v10762)
  t574 = extract<39:32>(v10762)
  t575 = extract<31:24>(v10762)
  t576 = extract<23:16>(v10762)
  t577 = extract<15:8>(v10762)
  t578 = extract<63:56>(v10775)
  t579 = extract<55:48>(v10775)
  t580 = extract<47:40>(v10775)
  t581 = extract<39:32>(v10775)
  t582 = extract<31:24>(v10775)
  t583 = extract<23:16>(v10775)
  t584 = extract<15:8>(v10775)
  t585 = extract<63:56>(v10788)
  t586 = extract<55:48>(v10788)
  t587 = extract<47:40>(v10788)
  t588 = extract<39:32>(v10788)
  t589 = extract<31:24>(v10788)
  t590 = extract<23:16>(v10788)
  t591 = extract<15:8>(v10788)
  t592 = extract<63:56>(v10801)
  t593 = extract<55:48>(v10801)
  t594 = extract<47:40>(v10801)
  t595 = extract<39:32>(v10801)
  t596 = extract<31:24>(v10801)
  t597 = extract<23:16>(v10801)
  t598 = extract<15:8>(v10801)
  t599 = extract<63:56>(v10814)
  t600 = extract<55:48>(v10814)
  t601 = extract<47:40>(v10814)
  t602 = extract<39:32>(v10814)
  t603 = extract<31:24>(v10814)
  t604 = extract<23:16>(v10814)
  t605 = extract<15:8>(v10814)
  t606 = extract<63:56>(v10827)
  t607 = extract<55:48>(v10827)
  t608 = extract<47:40>(v10827)
  t609 = extract<39:32>(v10827)
  t610 = extract<31:24>(v10827)
  t611 = extract<23:16>(v10827)
  t612 = extract<15:8>(v10827)
  t613 = extract<63:56>(v14479)
  t614 = extract<55:48>(v14479)
  t615 = extract<47:40>(v14479)
  t616 = extract<39:32>(v14479)
  t617 = extract<31:24>(v14479)
  t618 = extract<23:16>(v14479)
  t619 = extract<15:8>(v14479)
  t620 = (v14499 - v14497)
  t621 = (extract<31:0>(v14472) + extract<31:0>(v14521))
  t622 = (v14523 - 0x1)
  t623 = extract<63:56>(v14549)
  t624 = extract<55:48>(v14549)
  t625 = extract<47:40>(v14549)
  t626 = extract<39:32>(v14549)
  t627 = extract<31:24>(v14549)
  t628 = extract<23:16>(v14549)
  t629 = extract<15:8>(v14549)
  t630 = (v14532 >> 0x6)
  t631 = extract<31:24>(v14698)
  t632 = extract<23:16>(v14698)
  t633 = extract<15:8>(v14698)
  t634 = extract<63:56>(v18688)
  t635 = extract<55:48>(v18688)
  t636 = extract<47:40>(v18688)
  t637 = extract<39:32>(v18688)
  t638 = extract<31:24>(v18688)
  t639 = extract<23:16>(v18688)
  t640 = extract<15:8>(v18688)
  t641 = extract<63:56>(v18705)
  t642 = extract<55:48>(v18705)
  t643 = extract<47:40>(v18705)
  t644 = extract<39:32>(v18705)
  t645 = extract<31:24>(v18705)
  t646 = extract<23:16>(v18705)
  t647 = extract<15:8>(v18705)
  t648 = extract<63:56>(v19375)
  t649 = extract<55:48>(v19375)
  t650 = extract<47:40>(v19375)
  t651 = extract<39:32>(v19375)
  t652 = extract<31:24>(v19375)
  t653 = extract<23:16>(v19375)
  t654 = extract<15:8>(v19375)
  t655 = extract<63:56>(v19748)
  t656 = extract<55:48>(v19748)
  t657 = extract<47:40>(v19748)
  t658 = extract<39:32>(v19748)
  t659 = extract<31:24>(v19748)
  t660 = extract<23:16>(v19748)
  t661 = extract<15:8>(v19748)
  t662 = extract<63:56>(v19840)
  t663 = extract<55:48>(v19840)
  t664 = extract<47:40>(v19840)
  t665 = extract<39:32>(v19840)
  t666 = extract<31:24>(v19840)
  t667 = extract<23:16>(v19840)
  t668 = extract<15:8>(v19840)
  t669 = extract<63:56>(v19893)
  t670 = extract<55:48>(v19893)
  t671 = extract<47:40>(v19893)
  t672 = extract<39:32>(v19893)
  t673 = extract<31:24>(v19893)
  t674 = extract<23:16>(v19893)
  t675 = extract<15:8>(v19893)
  t676 = extract<63:56>(v20122)
  t677 = extract<55:48>(v20122)
  t678 = extract<47:40>(v20122)
  t679 = extract<39:32>(v20122)
  t680 = extract<31:24>(v20122)
  t681 = extract<23:16>(v20122)
  t682 = extract<15:8>(v20122)
  t683 = extract<63:56>(v20270)
  t684 = extract<55:48>(v20270)
  t685 = extract<47:40>(v20270)
  t686 = extract<39:32>(v20270)
  t687 = extract<31:24>(v20270)
  t688 = extract<23:16>(v20270)
  t689 = extract<15:8>(v20270)
  t690 = extract<63:56>(v20533)
  t691 = extract<55:48>(v20533)
  t692 = extract<47:40>(v20533)
  t693 = extract<39:32>(v20533)
  t694 = extract<31:24>(v20533)
  t695 = extract<23:16>(v20533)
  t696 = extract<15:8>(v20533)
  t697 = extract<63:56>(v20566)
  t698 = extract<55:48>(v20566)
  t699 = extract<47:40>(v20566)
  t700 = extract<39:32>(v20566)
  t701 = extract<31:24>(v20566)
  t702 = extract<23:16>(v20566)
  t703 = extract<15:8>(v20566)
  t704 = extract<63:56>(v20597)
  t705 = extract<55:48>(v20597)
  t706 = extract<47:40>(v20597)
  t707 = extract<39:32>(v20597)
  t708 = extract<31:24>(v20597)
  t709 = extract<23:16>(v20597)
  t710 = extract<15:8>(v20597)
  t711 = (extract<31:0>(v20675) * extract<31:0>(v20668))
  t712 = (extract<31:0>(v20640) * v14698)
  t713 = (v20682 + v20677)
  t714 = extract<31:0>(v20758)
  t715 = extract<63:56>(v20630)
  t716 = extract<55:48>(v20630)
  t717 = extract<47:40>(v20630)
  t718 = extract<39:32>(v20630)
  t719 = extract<31:24>(v20630)
  t720 = extract<23:16>(v20630)
  t721 = extract<15:8>(v20630)
  t722 = extract<63:56>(v20862)
  t723 = extract<55:48>(v20862)
  t724 = extract<47:40>(v20862)
  t725 = extract<39:32>(v20862)
  t726 = extract<31:24>(v20862)
  t727 = extract<23:16>(v20862)
  t728 = extract<15:8>(v20862)
  t729 = extract<63:56>(v21512)
  t730 = extract<55:48>(v21512)
  t731 = extract<47:40>(v21512)
  t732 = extract<39:32>(v21512)
  t733 = extract<31:24>(v21512)
  t734 = extract<23:16>(v21512)
  t735 = extract<15:8>(v21512)
  t736 = extract<63:56>(v21539)
  t737 = extract<55:48>(v21539)
  t738 = extract<47:40>(v21539)
  t739 = extract<39:32>(v21539)
  t740 = extract<31:24>(v21539)
  t741 = extract<23:16>(v21539)
  t742 = extract<15:8>(v21539)
  t743 = extract<31:0>(v21539)
  t744 = (v21674 & 0xffffff00)
  t745 = (0x17 | v21677)
  t746 = extract<63:56>(v21771)
  t747 = extract<55:48>(v21771)
  t748 = extract<47:40>(v21771)
  t749 = extract<39:32>(v21771)
  t750 = extract<31:24>(v21771)
  t751 = extract<23:16>(v21771)
  t752 = extract<15:8>(v21771)
  t753 = extract<63:56>(v21799)
  t754 = extract<55:48>(v21799)
  t755 = extract<47:40>(v21799)
  t756 = extract<39:32>(v21799)
  t757 = extract<31:24>(v21799)
  t758 = extract<23:16>(v21799)
  t759 = extract<15:8>(v21799)
  t760 = extract<63:56>(v21812)
  t761 = extract<55:48>(v21812)
  t762 = extract<47:40>(v21812)
  t763 = extract<39:32>(v21812)
  t764 = extract<31:24>(v21812)
  t765 = extract<23:16>(v21812)
  t766 = extract<15:8>(v21812)
  t767 = extract<63:56>(v21825)
  t768 = extract<55:48>(v21825)
  t769 = extract<47:40>(v21825)
  t770 = extract<39:32>(v21825)
  t771 = extract<31:24>(v21825)
  t772 = extract<23:16>(v21825)
  t773 = extract<15:8>(v21825)
  t774 = extract<63:56>(v21838)
  t775 = extract<55:48>(v21838)
  t776 = extract<47:40>(v21838)
  t777 = extract<39:32>(v21838)
  t778 = extract<31:24>(v21838)
  t779 = extract<23:16>(v21838)
  t780 = extract<15:8>(v21838)
  t781 = extract<31:24>(v21687)
  t782 = extract<23:16>(v21687)
  t783 = extract<15:8>(v21687)
  t784 = extract<63:56>(v22063)
  t785 = extract<55:48>(v22063)
  t786 = extract<47:40>(v22063)
  t787 = extract<39:32>(v22063)
  t788 = extract<31:24>(v22063)
  t789 = extract<23:16>(v22063)
  t790 = extract<15:8>(v22063)
  t791 = extract<63:56>(v22261)
  t792 = extract<55:48>(v22261)
  t793 = extract<47:40>(v22261)
  t794 = extract<39:32>(v22261)
  t795 = extract<31:24>(v22261)
  t796 = extract<23:16>(v22261)
  t797 = extract<15:8>(v22261)
  t798 = (v22384 - v22391)
  t799 = (extract<31:0>(v22408) & extract<31:0>(v22318))
  t800 = extract<63:56>(v22451)
  t801 = extract<55:48>(v22451)
  t802 = extract<47:40>(v22451)
  t803 = extract<39:32>(v22451)
  t804 = extract<31:24>(v22450)
  t805 = extract<23:16>(v22450)
  t806 = extract<15:8>(v22450)
  t807 = (extract<31:0>(v22744) & 0x1)
  t808 = extract<63:56>(v22787)
  t809 = extract<55:48>(v22787)
  t810 = extract<47:40>(v22787)
  t811 = extract<39:32>(v22787)
  t812 = extract<31:24>(v22786)
  t813 = extract<23:16>(v22786)
  t814 = extract<15:8>(v22786)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14158644e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140566fbc: mov rbp, rsp
    rbp = v2770;

    // 0x140566fc6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140566fd1: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140566fd9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140566fe8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140567016: mov r10, rcx
    r10 = v2853;

    // 0x14056702b: mov rcx, rdx
    rcx = v2805;

    // 0x140567031: mov rbx, rcx
    rbx = v2883;

    // 0x140567052: mov rsi, rdi
    rsi = v2915;

    // 0x140567081: add rsi, r8
    rsi = v2953;

    // 0x14056708b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140567097: imul rsi, r10
    rsi = v2983;

    // 0x14056709b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1405670b3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1405670bf: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1405670ce: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405670dd: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1405670ec: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1405670fb: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14056710a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140567119: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140567128: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14056714e: mov rsi, rdi
    rsi = v2915;

    // 0x14056715e: mov rbx, rdx
    rbx = v3162;

    // 0x140567161: xor rbx, r11
    rbx = v3194;

    // 0x140567168: mov rcx, rbx
    rcx = v3205;

    // 0x14056716f: mov r9, rbx
    r9 = v3205;

    // 0x140567197: mov rbx, rdx
    rbx = v3162;

    // 0x14056719a: xor rbx, r11
    rbx = v3255;

    // 0x1405671a1: mov rcx, rbx
    rcx = v3266;

    // 0x1405671a8: mov rsi, rbx
    rsi = v3266;

    // 0x1405671c6: mov rbx, rdx
    rbx = v3162;

    // 0x1405671c9: xor rbx, r11
    rbx = v3313;

    // 0x1405671d0: mov rcx, rbx
    rcx = v3324;

    // 0x1405671d7: mov r14, rbx
    r14 = v3324;

    // 0x140567212: mov rbx, rdx
    rbx = v3162;

    // 0x140567215: xor rbx, r11
    rbx = v3396;

    // 0x14056721c: mov rcx, rbx
    rcx = v3407;

    // 0x140567223: mov r14, rbx
    r14 = v3407;

    // 0x14056725d: mov r14, rdx
    r14 = v3162;

    // 0x140567260: xor r14, rsi
    r14 = v3492;

    // 0x140567267: mov rcx, r14
    rcx = v3503;

    // 0x14056726e: mov r11, r14
    r11 = v3503;

    // 0x140567289: mov r15, rdx
    r15 = v3162;

    // 0x14056728c: xor r15, r14
    r15 = v3543;

    // 0x140567293: mov rcx, r15
    rcx = v3554;

    // 0x14056729a: mov rsi, r15
    rsi = v3554;

    // 0x1405672b8: mov r12, rdx
    r12 = v3162;

    // 0x1405672bf: xor r12, r15
    r12 = v3601;

    // 0x1405672c6: mov rcx, r12
    rcx = v3623;

    // 0x1405672cd: mov r14, r12
    r14 = v3623;

    // 0x1405672fc: xor rdx, r11
    rdx = v3690;

    // 0x140567303: mov rcx, rdx
    rcx = v3699;

    // 0x14056730a: mov r12, rdx
    r12 = v3699;

    // 0x140567352: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2961;

    // 0x14056735c: imul rcx, r10
    rcx = v3236;

    // 0x140567360: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2883;

    // 0x14056737a: imul r10, qword ptr [rbp - 8]
    r10 = v3853;

    // 0x140567398: mov r14, rdi
    r14 = v2915;

    // 0x1405673a8: mov r12, rax
    r12 = v3867;

    // 0x1405673ab: xor r12, r15
    r12 = v3888;

    // 0x1405673b2: mov rcx, r12
    rcx = v3899;

    // 0x1405673b9: mov r8, r12
    r8 = v3899;

    // 0x1405673e1: mov r15, rax
    r15 = v3867;

    // 0x1405673e4: xor r15, r14
    r15 = v3949;

    // 0x1405673eb: mov rcx, r15
    rcx = v3960;

    // 0x1405673f2: mov r12, r15
    r12 = v3960;

    // 0x14056741d: mov r12, rax
    r12 = v3867;

    // 0x140567424: xor r12, r14
    r12 = v4016;

    // 0x14056742b: mov rcx, r12
    rcx = v4038;

    // 0x140567432: mov r13, r12
    r13 = v4038;

    // 0x140567456: or rcx, r15
    rcx = v4009;

    // 0x140567467: xor rax, r15
    rax = v4110;

    // 0x14056746e: mov rcx, rax
    rcx = v4119;

    // 0x140567475: mov r13, rax
    r13 = v4119;

    // 0x1405674a0: mov rcx, r8
    rcx = v4185;

    // 0x1405674a6: imul rcx, rbx
    rcx = v3930;

    // 0x1405674b4: mov rax, qword ptr [rbp - 0x10]
    rax = v3470;

    // 0x1405674c2: mov rdx, r8
    rdx = v4185;

    // 0x1405674c5: imul rdx, rbx
    rdx = v3930;

    // 0x1405674d6: sub rbx, rdx
    rbx = v4263;

    // 0x1405674d9: add r10, rdx
    r10 = v4271;

    // 0x1405674ed: add rcx, rbx
    rcx = v4301;

    // 0x1405674f0: imul rcx, qword ptr [rbp - 8]
    rcx = v4313;

    // 0x140567509: mov rax, qword ptr [rbp - 0xc8]
    rax = v2820;

    // 0x140567516: mov r10, qword ptr [rbp - 0x28]
    r10 = v3162;

    // 0x14056751e: or r10, rsi
    r10 = v4327;

    // 0x14056752b: mov r15, r10
    r15 = v4357;

    // 0x14056752e: xor r15, r14
    r15 = v4364;

    // 0x140567535: mov rcx, r15
    rcx = v4375;

    // 0x14056753c: mov rbx, r15
    rbx = v4375;

    // 0x140567564: mov r15, r10
    r15 = v4357;

    // 0x140567567: xor r15, r14
    r15 = v4425;

    // 0x14056756e: mov rcx, r15
    rcx = v4436;

    // 0x140567575: mov rdi, r15
    rdi = v4436;

    // 0x14056757c: shr rdi, cl
    rdi = v4451;

    // 0x140567593: mov r12, r10
    r12 = v4357;

    // 0x140567596: xor r12, r15
    r12 = v4483;

    // 0x14056759d: mov rcx, r12
    rcx = v4494;

    // 0x1405675a4: mov r14, r12
    r14 = v4494;

    // 0x1405675cf: xor r10, rbx
    r10 = v4550;

    // 0x1405675d6: mov rcx, r10
    rcx = v4559;

    // 0x1405675dd: mov r15, r10
    r15 = v4559;

    // 0x14056762f: mov r15, rsi
    r15 = v4327;

    // 0x140567632: xor r15, r14
    r15 = v4656;

    // 0x140567639: mov rcx, r15
    rcx = v4667;

    // 0x140567640: mov rbx, r15
    rbx = v4667;

    // 0x140567654: mov r11, rsi
    r11 = v4327;

    // 0x140567657: xor r11, r12
    r11 = v4696;

    // 0x14056765e: mov rcx, r11
    rcx = v4707;

    // 0x140567665: mov r13, r11
    r13 = v4707;

    // 0x14056769b: mov r15, rsi
    r15 = v4327;

    // 0x14056769e: xor r15, r11
    r15 = v4774;

    // 0x1405676a5: mov rcx, r15
    rcx = v4796;

    // 0x1405676ac: mov r12, r15
    r12 = v4796;

    // 0x1405676d7: mov r12, rsi
    r12 = v4327;

    // 0x1405676da: xor r12, r11
    r12 = v4852;

    // 0x1405676e1: mov rcx, r12
    rcx = v4863;

    // 0x1405676e8: mov r13, r12
    r13 = v4863;

    // 0x14056770c: or r10, r8
    r10 = v4654;

    // 0x14056770f: imul r10, rdx
    r10 = v4406;

    // 0x14056771d: or r11, r8
    r11 = v4951;

    // 0x140567720: imul r11, rdx
    r11 = v4406;

    // 0x140567735: sub rdx, r11
    rdx = v4972;

    // 0x140567738: add r9, r11
    r9 = v4988;

    // 0x14056774d: add rcx, rdx
    rcx = v5018;

    // 0x140567750: mov rsi, qword ptr [rbp - 8]
    rsi = v2853;

    // 0x140567754: imul rcx, rsi
    rcx = v5030;

    // 0x140567758: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2805;

    // 0x1405677a3: imul r8, rsi
    r8 = v5098;

    // 0x1405677cf: mov rdx, rbx
    rdx = v5152;

    // 0x1405677e2: imul rdi, rsi
    rdi = v5172;

    // 0x14056780e: mov rdx, rbx
    rdx = v5152;

    // 0x140567821: mov r8, rsi
    r8 = v5038;

    // 0x140567824: imul rdi, rsi
    rdi = v5236;

    // 0x140567850: mov rdx, rbx
    rdx = v5152;

    // 0x140567863: imul rdi, rsi
    rdi = v5302;

    // 0x140567888: mov rcx, rbx
    rcx = v5152;

    // 0x14056789b: imul rdx, rsi
    rdx = v5355;

    // 0x1405678b9: mov rcx, rbx
    rcx = v5152;

    // 0x1405678cc: imul rdx, r8
    rdx = v5415;

    // 0x1405678ea: mov rcx, rbx
    rcx = v5152;

    // 0x1405678fd: imul rdx, r8
    rdx = v5475;

    // 0x14056791b: mov rcx, rbx
    rcx = v5152;

    // 0x14056792e: imul rdx, r8
    rdx = v5535;

    // 0x14056794c: mov r11, rax
    r11 = v4331;

    // 0x14056795f: imul rcx, r8
    rcx = v5595;

    // 0x140567963: mov r12, r8
    r12 = v5244;

    // 0x14056797a: mov rdi, r10
    rdi = v5332;

    // 0x14056797d: xor rdi, rdx
    rdi = v5636;

    // 0x140567984: mov rcx, rdi
    rcx = v5647;

    // 0x14056798b: mov rax, rdi
    rax = v5647;

    // 0x1405679a2: mov r9, r10
    r9 = v5332;

    // 0x1405679a5: xor r9, r8
    r9 = v5683;

    // 0x1405679ac: mov rcx, r9
    rcx = v5694;

    // 0x1405679b3: mov rdi, r9
    rdi = v5694;

    // 0x1405679d5: mov r9, r10
    r9 = v5332;

    // 0x1405679d8: mov rbx, r10
    rbx = v5332;

    // 0x1405679db: xor r9, r8
    r9 = v5745;

    // 0x1405679e2: mov rcx, r9
    rcx = v5758;

    // 0x1405679e9: mov r10, r9
    r10 = v5758;

    // 0x140567a21: mov r9, rbx
    r9 = v5749;

    // 0x140567a2b: xor r9, rdi
    r9 = v5824;

    // 0x140567a32: mov rcx, r9
    rcx = v5846;

    // 0x140567a39: mov r10, r9
    r10 = v5846;

    // 0x140567a6d: mov r9, rbx
    r9 = v5749;

    // 0x140567a70: xor r9, r8
    r9 = v5918;

    // 0x140567a77: mov rcx, r9
    rcx = v5929;

    // 0x140567a7e: mov r10, r9
    r10 = v5929;

    // 0x140567aad: mov rbx, rax
    rbx = v5997;

    // 0x140567aba: mov rax, qword ptr [rbp - 0x28]
    rax = v3162;

    // 0x140567abe: mov r8, rax
    r8 = v6005;

    // 0x140567ac1: xor r8, rdx
    r8 = v6003;

    // 0x140567ac8: mov rcx, r8
    rcx = v6016;

    // 0x140567acf: mov rdi, r8
    rdi = v6016;

    // 0x140567ae3: mov r10, rax
    r10 = v6005;

    // 0x140567ae6: mov r14, rax
    r14 = v6005;

    // 0x140567ae9: xor r10, r9
    r10 = v6045;

    // 0x140567af0: mov rcx, r10
    rcx = v6058;

    // 0x140567af7: mov rax, r10
    rax = v6058;

    // 0x140567b29: mov r8, r14
    r8 = v6049;

    // 0x140567b2c: xor r8, rdi
    r8 = v6125;

    // 0x140567b33: mov rcx, r8
    rcx = v6136;

    // 0x140567b3a: mov r9, r8
    r9 = v6136;

    // 0x140567b65: mov r9, r14
    r9 = v6049;

    // 0x140567b68: xor r9, r8
    r9 = v6192;

    // 0x140567b6f: mov rcx, r9
    rcx = v6203;

    // 0x140567b76: mov r10, r9
    r10 = v6203;

    // 0x140567baa: sub r13, rbx
    r13 = v6275;

    // 0x140567bad: mov rdx, rbx
    rdx = v6001;

    // 0x140567bc5: imul r13, rcx
    r13 = v6298;

    // 0x140567bd9: mov r10, r14
    r10 = v6049;

    // 0x140567bdc: xor r10, r8
    r10 = v6332;

    // 0x140567be3: mov rcx, r10
    rcx = v6343;

    // 0x140567bea: mov r9, r10
    r9 = v6343;

    // 0x140567bfe: mov rbx, r14
    rbx = v6049;

    // 0x140567c01: xor rbx, r11
    rbx = v6372;

    // 0x140567c08: mov rcx, rbx
    rcx = v6383;

    // 0x140567c0f: mov rdi, rbx
    rdi = v6383;

    // 0x140567c41: mov r10, r14
    r10 = v6049;

    // 0x140567c44: xor r10, r9
    r10 = v6450;

    // 0x140567c4b: mov rcx, r10
    rcx = v6461;

    // 0x140567c52: mov r11, r10
    r11 = v6461;

    // 0x140567c7d: mov r11, r14
    r11 = v6049;

    // 0x140567c80: xor r11, r10
    r11 = v6517;

    // 0x140567c87: mov rcx, r11
    rcx = v6528;

    // 0x140567c8e: mov rbx, r11
    rbx = v6528;

    // 0x140567cb8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3768;

    // 0x140567cd4: mov r15, qword ptr [rbp - 0x68]
    r15 = v4327;

    // 0x140567cd8: mov r8, r15
    r8 = v6627;

    // 0x140567cdb: xor r8, rax
    r8 = v6625;

    // 0x140567ce2: mov rcx, r8
    rcx = v6638;

    // 0x140567ce9: mov rdi, r8
    rdi = v6638;

    // 0x140567d04: mov r9, r15
    r9 = v6627;

    // 0x140567d07: xor r9, r8
    r9 = v6678;

    // 0x140567d0e: mov rcx, r9
    rcx = v6689;

    // 0x140567d15: mov rax, r9
    rax = v6689;

    // 0x140567d29: mov r11, r15
    r11 = v6627;

    // 0x140567d2c: xor r11, r10
    r11 = v6718;

    // 0x140567d33: mov rcx, r11
    rcx = v6729;

    // 0x140567d3a: mov r14, r11
    r14 = v6729;

    // 0x140567d80: add r13, rdx
    r13 = v6319;

    // 0x140567d8d: mov rdx, r14
    rdx = v6847;

    // 0x140567d97: mov r9, rdx
    r9 = v6859;

    // 0x140567daa: mov rdi, r15
    rdi = v6627;

    // 0x140567dad: xor rdi, rsi
    rdi = v6874;

    // 0x140567db4: mov rcx, rdi
    rcx = v6885;

    // 0x140567dbb: mov r8, rdi
    r8 = v6885;

    // 0x140567dec: mov r10, rdx
    r10 = v6955;

    // 0x140567e00: mov r8, r15
    r8 = v6627;

    // 0x140567e03: xor r8, rdi
    r8 = v6975;

    // 0x140567e0a: mov rcx, r8
    rcx = v6986;

    // 0x140567e11: mov rsi, r8
    rsi = v6986;

    // 0x140567e28: sub rsi, r9
    rsi = v7033;

    // 0x140567e2b: mov r12, r9
    r12 = v6863;

    // 0x140567e2e: mov rdx, r15
    rdx = v6627;

    // 0x140567e35: mov r15, qword ptr [rbp - 0x28]
    r15 = v3162;

    // 0x140567e39: or rdx, r15
    rdx = v7060;

    // 0x140567e46: mov r8, rdx
    r8 = v7062;

    // 0x140567e49: xor r8, rax
    r8 = v7069;

    // 0x140567e50: mov rcx, r8
    rcx = v7080;

    // 0x140567e57: mov rdi, r8
    rdi = v7080;

    // 0x140567e5e: shr rdi, cl
    rdi = v7095;

    // 0x140567e6e: mov r11, rcx
    r11 = v7111;

    // 0x140567e82: mov r8, rdx
    r8 = v7062;

    // 0x140567e85: xor r8, rsi
    r8 = v7132;

    // 0x140567e8c: mov rcx, r8
    rcx = v7143;

    // 0x140567e93: mov rax, r8
    rax = v7143;

    // 0x140567ebe: mov r8, rdx
    r8 = v7062;

    // 0x140567ec1: xor r8, rdi
    r8 = v7199;

    // 0x140567ec8: mov rcx, r8
    rcx = v7210;

    // 0x140567ecf: mov r9, r8
    r9 = v7210;

    // 0x140567ef0: mov r9, r11
    r9 = v7119;

    // 0x140567f0f: mov rdi, rdx
    rdi = v7062;

    // 0x140567f12: xor rdi, rsi
    rdi = v7303;

    // 0x140567f19: mov rcx, rdi
    rcx = v7314;

    // 0x140567f20: mov r8, rdi
    r8 = v7314;

    // 0x140567f27: shr r8, cl
    r8 = v7329;

    // 0x140567f56: mov r11, rsi
    r11 = v7394;

    // 0x140567f67: mov r8, rdx
    r8 = v7062;

    // 0x140567f6a: xor r8, rsi
    r8 = v7414;

    // 0x140567f71: mov rcx, r8
    rcx = v7425;

    // 0x140567f78: mov rdi, r8
    rdi = v7425;

    // 0x140567f8f: sub rdi, r12
    rdi = v7472;

    // 0x140567f96: sub rdi, r9
    rdi = v7480;

    // 0x140567f99: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3867;

    // 0x140567fa1: or rbx, r15
    rbx = v7060;

    // 0x140567fae: mov r9, rbx
    r9 = v7516;

    // 0x140567fb1: xor r9, rax
    r9 = v7523;

    // 0x140567fb8: mov rcx, r9
    rcx = v7534;

    // 0x140567fbf: mov rsi, r9
    rsi = v7534;

    // 0x140567fd6: mov r8, rcx
    r8 = v7565;

    // 0x140567fea: mov r9, rbx
    r9 = v7516;

    // 0x140567fed: xor r9, rdi
    r9 = v7586;

    // 0x140567ff4: mov rcx, r9
    rcx = v7597;

    // 0x140567ffb: mov rax, r9
    rax = v7597;

    // 0x140568019: mov r9, rbx
    r9 = v7516;

    // 0x14056801c: xor r9, rdi
    r9 = v7644;

    // 0x140568023: mov rcx, r9
    rcx = v7655;

    // 0x14056802a: mov r10, r9
    r10 = v7655;

    // 0x140568065: mov r9, rbx
    r9 = v7516;

    // 0x140568068: xor r9, rdi
    r9 = v7727;

    // 0x14056806f: mov rcx, r9
    rcx = v7738;

    // 0x140568076: mov r10, r9
    r10 = v7738;

    // 0x1405680b6: mov rdi, rdx
    rdi = v7062;

    // 0x1405680b9: xor rdi, rsi
    rdi = v7825;

    // 0x1405680c0: mov rcx, rdi
    rcx = v7836;

    // 0x1405680c7: mov rax, rdi
    rax = v7836;

    // 0x1405680d5: mov r10, qword ptr [rbp - 0x18]
    r10 = v7268;

    // 0x1405680e1: add rcx, r13
    rcx = v6839;

    // 0x1405680e4: add rcx, r8
    rcx = v7887;

    // 0x140568102: mov r9, rdx
    r9 = v7062;

    // 0x140568105: xor r9, rdi
    r9 = v7933;

    // 0x14056810c: mov rcx, r9
    rcx = v7944;

    // 0x140568113: mov rsi, r9
    rsi = v7944;

    // 0x140568131: mov r9, rdx
    r9 = v7062;

    // 0x140568134: xor r9, rdi
    r9 = v7991;

    // 0x14056813b: mov rcx, r9
    rcx = v8002;

    // 0x140568142: mov r11, r9
    r11 = v8002;

    // 0x140568178: mov rsi, qword ptr [rbp - 8]
    rsi = v2853;

    // 0x14056819b: mov r11, rdx
    r11 = v7062;

    // 0x14056819e: xor r11, rdi
    r11 = v8122;

    // 0x1405681a5: mov rcx, r11
    rcx = v8133;

    // 0x1405681ac: mov r15, r11
    r15 = v8133;

    // 0x1405681ef: xor rdx, r9
    rdx = v8220;

    // 0x1405681f6: mov rcx, rdx
    rcx = v8229;

    // 0x1405681fd: mov r15, rdx
    r15 = v8229;

    // 0x140568214: sub r15, qword ptr [rbp - 0x20]
    r15 = v8276;

    // 0x140568218: sub r15, r10
    r15 = v8284;

    // 0x14056821b: mov r10, qword ptr [rbp - 0x120]
    r10 = v7794;

    // 0x140568222: sub r15, r10
    r15 = v8292;

    // 0x140568225: sub r15, r14
    r15 = v8302;

    // 0x140568232: mov r12, rbx
    r12 = v7516;

    // 0x140568235: xor r12, r11
    r12 = v8318;

    // 0x14056823c: mov rcx, r12
    rcx = v8329;

    // 0x140568243: mov r9, r12
    r9 = v8329;

    // 0x14056826b: mov r15, rbx
    r15 = v7516;

    // 0x14056826e: xor r15, r11
    r15 = v8379;

    // 0x140568275: mov rcx, r15
    rcx = v8390;

    // 0x14056827c: mov r12, r15
    r12 = v8390;

    // 0x140568283: shr r12, cl
    r12 = v8405;

    // 0x1405682a7: mov rax, rbx
    rax = v7516;

    // 0x1405682aa: xor rax, r15
    rax = v8446;

    // 0x1405682b1: mov rcx, rax
    rcx = v8457;

    // 0x1405682b8: mov r12, rax
    r12 = v8457;

    // 0x1405682ee: mov r15, rbx
    r15 = v7516;

    // 0x1405682f1: xor r15, rax
    r15 = v8526;

    // 0x1405682f8: mov rcx, r15
    rcx = v8537;

    // 0x1405682ff: mov r12, r15
    r12 = v8537;

    // 0x140568328: mov r8, rcx
    r8 = v8608;

    // 0x140568335: mov r15, rbx
    r15 = v7516;

    // 0x140568338: xor r15, rax
    r15 = v8612;

    // 0x14056833f: mov rcx, r15
    rcx = v8623;

    // 0x140568346: mov rbx, r15
    rbx = v8623;

    // 0x140568368: mov rax, rbx
    rax = v8672;

    // 0x14056836e: sub rax, qword ptr [rbp - 0x20]
    rax = v8692;

    // 0x140568372: sub rax, qword ptr [rbp - 0x18]
    rax = v8700;

    // 0x140568376: sub rax, r10
    rax = v8708;

    // 0x140568379: sub rax, r14
    rax = v8716;

    // 0x14056837c: sub rax, rdx
    rax = v8724;

    // 0x14056838c: mov r11, rsi
    r11 = v8089;

    // 0x140568393: mov r9, qword ptr [rbp - 0x100]
    r9 = v2792;

    // 0x14056839d: add r13, qword ptr [rbp - 0x50]
    r13 = v8761;

    // 0x1405683a1: add r13, r10
    r13 = v8769;

    // 0x1405683a4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7903;

    // 0x1405683ab: sub rsi, r14
    rsi = v8785;

    // 0x1405683ae: add r13, r14
    r13 = v8777;

    // 0x1405683b1: sub rsi, rdx
    rsi = v8787;

    // 0x1405683b4: add r13, rdx
    r13 = v8795;

    // 0x1405683bf: sub rsi, rcx
    rsi = v8803;

    // 0x1405683c2: add r13, rcx
    r13 = v8811;

    // 0x1405683da: add rax, rsi
    rax = v8852;

    // 0x1405683dd: mov r10, rax
    r10 = v8866;

    // 0x1405683e8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3097;

    // 0x1405683ef: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3002;

    // 0x1405683f6: sub rsi, rdx
    rsi = t1;

    // 0x1405683f9: mov rax, r8
    rax = v8654;

    // 0x1405683fc: or rax, rcx
    rax = v8860;

    // 0x1405683ff: mov r11, rcx
    r11 = v8860;

    // 0x140568406: mov r8, rax
    r8 = v8908;

    // 0x14056841c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7370;

    // 0x14056842e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5375;

    // 0x14056844a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5435;

    // 0x140568466: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5495;

    // 0x14056847f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5555;

    // 0x14056849b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5617;

    // 0x1405684b2: mov r15, qword ptr [rbp - 0x130]
    r15 = v8091;

    // 0x1405684c1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x1405684cb: or rbx, r8
    rbx = v9075;

    // 0x1405684d2: mov rax, rsi
    rax = v8898;

    // 0x1405684d5: imul rax, rbx
    rax = v9113;

    // 0x1405684d9: add rax, rdx
    rax = t2;

    // 0x1405684e0: mov rax, qword ptr [rbp - 0xf8]
    rax = v3136;

    // 0x1405684e7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3019;

    // 0x1405684ee: sub rdx, rax
    rdx = t3;

    // 0x1405684f1: imul rdx, rbx
    rdx = v9142;

    // 0x1405684f5: add rdx, rax
    rdx = t4;

    // 0x1405684fc: mov rax, r9
    rax = v8759;

    // 0x1405684ff: sub rax, rdi
    rax = v9173;

    // 0x14056850f: mov rdi, r11
    rdi = v8915;

    // 0x140568512: mov r10, qword ptr [rbp - 0x78]
    r10 = v6306;

    // 0x140568516: or rdi, r10
    rdi = v9195;

    // 0x140568523: imul rsi, qword ptr [rbp - 0x108]
    rsi = t5;

    // 0x140568535: mov r14, qword ptr [rbp - 0x28]
    r14 = v3162;

    // 0x14056853d: add rax, rsi
    rax = v9206;

    // 0x140568540: imul rax, r10
    rax = v9218;

    // 0x140568544: mov r8, rax
    r8 = v9226;

    // 0x14056854b: imul rdx, r10
    rdx = v9185;

    // 0x140568560: imul r13, r10
    r13 = v9258;

    // 0x14056856e: imul r10, rax
    r10 = v9264;

    // 0x14056857c: mov r9, r14
    r9 = v9212;

    // 0x140568583: sub rsi, r8
    rsi = t6;

    // 0x140568586: add r9, rsi
    r9 = v9278;

    // 0x140568589: mov r11, rsi
    r11 = v9278;

    // 0x140568590: mov r12, qword ptr [rbp - 0x70]
    r12 = v6821;

    // 0x140568594: mov r8, r12
    r8 = v9307;

    // 0x14056859f: mov rax, qword ptr [rbp - 0x110]
    rax = v2807;

    // 0x1405685a6: lea rbx, [rsi + rax]
    rbx = v9278;

    // 0x1405685aa: sub rbx, r8
    rbx = v9328;

    // 0x1405685ad: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6955;

    // 0x1405685b8: add r14, r11
    r14 = v9294;

    // 0x1405685bb: sub r14, r8
    r14 = v9344;

    // 0x1405685be: sub r14, rbx
    r14 = v9352;

    // 0x1405685c1: mov r11, r14
    r11 = v9360;

    // 0x1405685c4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7394;

    // 0x1405685d4: sub r9, rax
    r9 = v9286;

    // 0x1405685d7: sub r9, r11
    r9 = v9389;

    // 0x1405685da: mov rax, r9
    rax = v9397;

    // 0x1405685fa: sub r10, rax
    r10 = v9266;

    // 0x140568615: sub r10, rax
    r10 = v9447;

    // 0x140568630: sub r10, rax
    r10 = v9480;

    // 0x140568640: mov rdx, r15
    rdx = v9064;

    // 0x14056864b: or rdx, r12
    rdx = v9307;

    // 0x14056864e: or rdi, rdx
    rdi = v9197;

    // 0x140568651: or rdi, rsi
    rdi = v9555;

    // 0x140568654: or rdi, qword ptr [rbp - 0x10]
    rdi = v9562;

    // 0x140568658: or rdi, rcx
    rdi = v9569;

    // 0x14056865b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3149;

    // 0x140568662: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3032;

    // 0x140568669: sub rax, rcx
    rax = t7;

    // 0x14056866c: imul rax, qword ptr [rbp - 8]
    rax = v9587;

    // 0x140568671: add rax, rcx
    rax = t8;

    // 0x14056867b: mov rax, rcx
    rax = v9585;

    // 0x14056867e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8989;

    // 0x140568685: sub rax, rcx
    rax = v9618;

    // 0x140568688: or rdi, qword ptr [rbp - 0x38]
    rdi = v9576;

    // 0x14056868c: imul rax, rdi
    rax = v9622;

    // 0x140568690: add rax, rcx
    rax = v9637;

    // 0x140568693: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2673;

    // 0x14056869e: mov rax, qword ptr [rbp - 0x168]
    rax = v3045;

    // 0x1405686a5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9023;

    // 0x1405686ac: sub rax, rsi
    rax = v9662;

    // 0x1405686af: imul rax, rdi
    rax = v9666;

    // 0x1405686b3: add rax, rsi
    rax = v9674;

    // 0x1405686c4: mov r12, qword ptr [rbp - 0x108]
    r12 = v3058;

    // 0x1405686cb: imul rax, r12
    rax = t9;

    // 0x1405686cf: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8972;

    // 0x1405686d6: sub r12, rsi
    r12 = v9699;

    // 0x1405686d9: imul r12, rdi
    r12 = v9707;

    // 0x1405686dd: add r12, rsi
    r12 = v9715;

    // 0x1405686f8: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3084;

    // 0x1405686ff: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2805;

    // 0x140568706: sub rcx, rsi
    rcx = t10;

    // 0x140568709: sub rcx, r12
    rcx = t11;

    // 0x14056870c: mov r15, rcx
    r15 = v9759;

    // 0x140568719: add rcx, r15
    rcx = t12;

    // 0x14056871c: imul rcx, qword ptr [rbp - 8]
    rcx = v9771;

    // 0x140568731: add r15, rcx
    r15 = t13;

    // 0x14056873b: add rax, qword ptr [rbp - 0x60]
    rax = t14;

    // 0x14056873f: add rax, qword ptr [rbp - 0x58]
    rax = v9820;

    // 0x140568743: mov r12, qword ptr [rbp - 0x48]
    r12 = v9407;

    // 0x140568747: sub r14, r11
    r14 = v9360;

    // 0x14056874a: sub r14, r12
    r14 = v9838;

    // 0x14056874d: add rax, r11
    rax = v9828;

    // 0x140568750: mov r15, qword ptr [rbp - 0x10]
    r15 = v8202;

    // 0x14056875c: add rax, rcx
    rax = v9854;

    // 0x14056875f: sub r9, rcx
    r9 = v9397;

    // 0x140568762: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2807;

    // 0x140568777: add rcx, qword ptr [rbp - 0x78]
    rcx = v9278;

    // 0x14056877b: sub rcx, qword ptr [rbp - 0x40]
    rcx = v9894;

    // 0x14056877f: sub rcx, rbx
    rcx = v9902;

    // 0x140568782: sub rcx, r11
    rcx = v9910;

    // 0x140568785: sub rcx, r12
    rcx = v9918;

    // 0x140568788: sub rcx, r14
    rcx = v9926;

    // 0x14056878b: mov r11, qword ptr [rbp - 0x38]
    r11 = v8654;

    // 0x140568793: add rax, r9
    rax = v9870;

    // 0x140568796: sub rcx, r9
    rcx = v9934;

    // 0x140568799: mov r9, qword ptr [rbp - 0x50]
    r9 = v8860;

    // 0x1405687a1: add rcx, rax
    rcx = v9948;

    // 0x1405687ab: mov rax, qword ptr [rbp - 0xe8]
    rax = v3097;

    // 0x1405687b2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9006;

    // 0x1405687b6: sub rax, rcx
    rax = v9989;

    // 0x1405687b9: imul rax, rdi
    rax = v9993;

    // 0x1405687bd: add rax, rcx
    rax = v10001;

    // 0x1405687c7: mov rax, qword ptr [rbp - 0x178]
    rax = v3110;

    // 0x1405687ce: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5268;

    // 0x1405687d5: sub rax, rcx
    rax = v10024;

    // 0x1405687d8: imul rax, rdi
    rax = v10028;

    // 0x1405687dc: add rax, rcx
    rax = v10036;

    // 0x1405687e6: mov rax, qword ptr [rbp - 0x180]
    rax = v3123;

    // 0x1405687ed: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5202;

    // 0x1405687f4: sub rax, rcx
    rax = v10059;

    // 0x1405687f7: imul rax, rdi
    rax = v10063;

    // 0x1405687fb: add rax, rcx
    rax = v10071;

    // 0x140568805: mov rax, qword ptr [rbp - 0xf8]
    rax = v3136;

    // 0x14056880c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5749;

    // 0x140568813: sub rax, rcx
    rax = v10094;

    // 0x140568816: imul rax, rdi
    rax = v10098;

    // 0x14056881a: add rax, rcx
    rax = v10106;

    // 0x140568824: mov rax, qword ptr [rbp - 0xd0]
    rax = v9599;

    // 0x140568832: mov r12, r8
    r12 = v9649;

    // 0x140568835: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9243;

    // 0x14056883c: add rcx, qword ptr [rbp - 0x90]
    rcx = v10144;

    // 0x140568850: mov rsi, rcx
    rsi = v10146;

    // 0x140568853: mov rcx, rdx
    rcx = v9548;

    // 0x140568856: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8908;

    // 0x14056885a: or rcx, rbx
    rcx = v10168;

    // 0x140568861: add rcx, rsi
    rcx = v10164;

    // 0x14056888d: mov r8, qword ptr [rbp - 0x100]
    r8 = v2792;

    // 0x140568894: mov rsi, r8
    rsi = v10219;

    // 0x1405688ab: sub rsi, rdx
    rsi = v10223;

    // 0x1405688b5: sub rdi, rcx
    rdi = v10233;

    // 0x1405688b8: sub rdi, rdx
    rdi = v10265;

    // 0x1405688bf: add rdx, rax
    rdx = v10202;

    // 0x1405688c2: add rdx, rcx
    rdx = v10285;

    // 0x1405688d2: add rax, rdi
    rax = v10303;

    // 0x1405688dd: mov rcx, r8
    rcx = v10219;

    // 0x1405688e0: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3071;

    // 0x1405688f7: add rax, qword ptr [rbp - 0x148]
    rax = v10344;

    // 0x140568906: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9533;

    // 0x14056890a: sub r10, rsi
    r10 = v9513;

    // 0x14056891e: sub r10, rax
    r10 = v10373;

    // 0x140568935: add r13, qword ptr [rbp - 0x28]
    r13 = v10417;

    // 0x140568939: add r13, qword ptr [rbp - 0xb8]
    r13 = v10425;

    // 0x140568940: add r13, qword ptr [rbp - 0x88]
    r13 = v10433;

    // 0x140568947: add r13, rsi
    r13 = v10441;

    // 0x14056894a: add r13, rax
    r13 = v10449;

    // 0x14056894d: add r13, r10
    r13 = v10457;

    // 0x140568968: pop rbp
    rbp = v2057;

    // 0x14098b749: mov rbp, rsp
    rbp = v10504;

    // 0x14098b753: mov rax, qword ptr [r12]
    rax = v8874;

    // 0x14098b75e: mov rax, qword ptr [r12 + 8]
    rax = v9119;

    // 0x14098b76a: mov rax, qword ptr [r12 + 0x30]
    rax = v9154;

    // 0x14098b776: mov rax, qword ptr [r12 + 0x48]
    rax = v9641;

    // 0x14098b782: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14098b78a: mov r11, qword ptr [r12 + 0x198]
    r11 = v10181;

    // 0x14098b7b1: mov r8, rdx
    r8 = v10608;

    // 0x14098b7be: mov rcx, rdx
    rcx = v10614;

    // 0x14098b7c1: mov r9, rdx
    r9 = v10614;

    // 0x14098b7d8: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9678;

    // 0x14098b7ef: add rax, rdx
    rax = v10683;

    // 0x14098b7f9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v9719;

    // 0x14098b808: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14098b817: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v9801;

    // 0x14098b826: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9970;

    // 0x14098b835: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v10005;

    // 0x14098b844: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14098b853: mov rcx, qword ptr [r12 + 0x120]
    rcx = v10040;

    // 0x14098b862: mov rcx, qword ptr [r12 + 0x150]
    rcx = v10075;

    // 0x14098b86e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v10110;

    // 0x14098b87d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10129;

    // 0x14098b8ab: mov rcx, r9
    rcx = v10624;

    // 0x14098b8c5: add rax, rdx
    rax = v10888;

    // 0x14098b8df: mov rdx, rcx
    rdx = v10906;

    // 0x14098b8e2: mov rsi, rcx
    rsi = v10906;

    // 0x14098b8e5: xor rdx, rax
    rdx = v10908;

    // 0x14098b8ec: mov rcx, rdx
    rcx = v10921;

    // 0x14098b8f3: mov rdi, rdx
    rdi = v10921;

    // 0x14098b904: mov r10, rdi
    r10 = v10957;

    // 0x14098b911: mov rdx, rsi
    rdx = v10912;

    // 0x14098b914: mov r8, rsi
    r8 = v10912;

    // 0x14098b917: xor rdx, rax
    rdx = v10963;

    // 0x14098b91e: mov rcx, rdx
    rcx = v10976;

    // 0x14098b925: mov rsi, rdx
    rsi = v10976;

    // 0x14098b94d: mov rdi, rbx
    rdi = v10578;

    // 0x14098b968: mov rbx, r10
    rbx = v10961;

    // 0x14098b990: mov r11, r8
    r11 = v10967;

    // 0x14098b997: mov rsi, r8
    rsi = v10967;

    // 0x14098b99a: xor rsi, rdx
    rsi = v11115;

    // 0x14098b9a1: mov rcx, rsi
    rcx = v11139;

    // 0x14098b9a8: mov r8, rsi
    r8 = v11139;

    // 0x14098b9e4: mov r8, r11
    r8 = v11117;

    // 0x14098b9e7: xor r8, rax
    r8 = v11226;

    // 0x14098b9ee: mov rcx, r8
    rcx = v11237;

    // 0x14098b9f5: mov r11, r8
    r11 = v11237;

    // 0x14098ba30: mov rbx, r15
    rbx = v10842;

    // 0x14098ba33: xor r15, r14
    r15 = v11323;

    // 0x14098ba3a: mov rcx, r15
    rcx = v11334;

    // 0x14098ba41: mov r11, r15
    r11 = v11334;

    // 0x14098ba5c: mov r15, rbx
    r15 = v11325;

    // 0x14098ba5f: xor r15, r14
    r15 = v11374;

    // 0x14098ba66: mov rcx, r15
    rcx = v11385;

    // 0x14098ba6d: mov r12, r15
    r12 = v11385;

    // 0x14098ba98: mov r12, rbx
    r12 = v11325;

    // 0x14098ba9b: xor r12, r14
    r12 = v11441;

    // 0x14098baa2: mov rcx, r12
    rcx = v11452;

    // 0x14098baa9: mov r13, r12
    r13 = v11452;

    // 0x14098bade: mov r12, rbx
    r12 = v11325;

    // 0x14098bae1: xor r12, r15
    r12 = v11524;

    // 0x14098bae8: mov rcx, r12
    rcx = v11535;

    // 0x14098baef: mov r13, r12
    r13 = v11535;

    // 0x14098bb1f: mov r12, rbx
    r12 = v11325;

    // 0x14098bb22: xor r12, r15
    r12 = v11601;

    // 0x14098bb29: mov rcx, r12
    rcx = v11612;

    // 0x14098bb30: mov r11, r12
    r11 = v11612;

    // 0x14098bb52: mov r15, rbx
    r15 = v11325;

    // 0x14098bb55: xor r15, r14
    r15 = v11670;

    // 0x14098bb5c: mov rcx, r15
    rcx = v11681;

    // 0x14098bb63: mov r12, r15
    r12 = v11681;

    // 0x14098bb8e: mov r12, rbx
    r12 = v11325;

    // 0x14098bb91: xor r12, r14
    r12 = v11737;

    // 0x14098bb98: mov rcx, r12
    rcx = v11748;

    // 0x14098bb9f: mov r13, r12
    r13 = v11748;

    // 0x14098bbd4: mov r12, rbx
    r12 = v11325;

    // 0x14098bbd7: xor r12, r15
    r12 = v11820;

    // 0x14098bbde: mov rcx, r12
    rcx = v11831;

    // 0x14098bbe5: mov r13, r12
    r13 = v11831;

    // 0x14098bc11: mov r15, rcx
    r15 = v11892;

    // 0x14098bc18: or rsi, r10
    rsi = v11113;

    // 0x14098bc1b: or rsi, r8
    rsi = v11321;

    // 0x14098bc1e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10614;

    // 0x14098bc32: mov r13, rcx
    r13 = v11938;

    // 0x14098bc65: mov r8, rcx
    r8 = v12001;

    // 0x14098bc76: mov r11, rbx
    r11 = v11325;

    // 0x14098bc79: xor r11, r10
    r11 = v12021;

    // 0x14098bc80: mov rcx, r11
    rcx = v12032;

    // 0x14098bc87: mov r9, r11
    r9 = v12032;

    // 0x14098bcbd: mov r11, rbx
    r11 = v11325;

    // 0x14098bcc0: xor r11, r10
    r11 = v12094;

    // 0x14098bcc7: mov rcx, r11
    rcx = v12105;

    // 0x14098bcce: mov r14, r11
    r14 = v12105;

    // 0x14098bcd5: shr r14, cl
    r14 = v12120;

    // 0x14098bce2: mov r12, r14
    r12 = v12141;

    // 0x14098bcfc: mov r11, rbx
    r11 = v11325;

    // 0x14098bd06: xor r11, r9
    r11 = v12163;

    // 0x14098bd0d: mov rcx, r11
    rcx = v12185;

    // 0x14098bd14: mov r14, r11
    r14 = v12185;

    // 0x14098bd3c: or r15, qword ptr [rbp - 0x48]
    r15 = v11641;

    // 0x14098bd47: or rsi, r15
    rsi = v12252;

    // 0x14098bd4f: mov r9, r13
    r9 = v11946;

    // 0x14098bd52: sub r9, rsi
    r9 = v12281;

    // 0x14098bd55: mov r13, qword ptr [rbp - 0x40]
    r13 = v10610;

    // 0x14098bd5d: add rsi, rdx
    rsi = v11980;

    // 0x14098bd7b: xor rbx, r10
    rbx = v12332;

    // 0x14098bd82: mov rcx, rbx
    rcx = v12341;

    // 0x14098bd89: mov r15, rbx
    r15 = v12341;

    // 0x14098bdc7: add rax, r8
    rax = v12061;

    // 0x14098bdd0: mov rax, qword ptr [rbp - 0x58]
    rax = v11206;

    // 0x14098bdd4: or rax, qword ptr [rbp - 0x18]
    rax = v11095;

    // 0x14098bde0: mov r12, qword ptr [rbp - 8]
    r12 = v11308;

    // 0x14098bdf5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10580;

    // 0x14098bdfc: mov r10, qword ptr [rbp - 0x28]
    r10 = v11027;

    // 0x14098be0d: mov r14, rdx
    r14 = v12469;

    // 0x14098be10: xor r14, r11
    r14 = v12514;

    // 0x14098be17: mov rcx, r14
    rcx = v12525;

    // 0x14098be1e: mov r9, r14
    r9 = v12525;

    // 0x14098be46: mov r14, rdx
    r14 = v12469;

    // 0x14098be49: xor r14, r11
    r14 = v12575;

    // 0x14098be50: mov rcx, r14
    rcx = v12586;

    // 0x14098be57: mov r10, r14
    r10 = v12586;

    // 0x14098be75: mov r14, rdx
    r14 = v12469;

    // 0x14098be78: xor r14, r11
    r14 = v12633;

    // 0x14098be7f: mov rcx, r14
    rcx = v12644;

    // 0x14098be86: mov r15, r14
    r15 = v12644;

    // 0x14098beb7: or r11, rcx
    r11 = v12675;

    // 0x14098bec8: xor rdx, r11
    rdx = v12725;

    // 0x14098becf: mov rcx, rdx
    rcx = v12734;

    // 0x14098bed6: mov r15, rdx
    r15 = v12734;

    // 0x14098bf02: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11641;

    // 0x14098bf06: or rcx, rdx
    rcx = v12795;

    // 0x14098bf09: mov r15, rdx
    r15 = v12795;

    // 0x14098bf14: or rcx, qword ptr [rbp - 0x80]
    rcx = v12804;

    // 0x14098bf18: imul rcx, rsi
    rcx = v12556;

    // 0x14098bf1f: sub rax, r8
    rax = v12846;

    // 0x14098bf3d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12434;

    // 0x14098bf44: add rcx, rdx
    rcx = v12886;

    // 0x14098bf47: sub rax, rdx
    rax = v12888;

    // 0x14098bf59: mov rax, qword ptr [rbp - 0x20]
    rax = v10967;

    // 0x14098bf6b: mov rsi, rdi
    rsi = v12938;

    // 0x14098bf6e: xor rsi, rax
    rsi = v12940;

    // 0x14098bf75: mov rcx, rsi
    rcx = v12951;

    // 0x14098bf7c: mov r8, rsi
    r8 = v12951;

    // 0x14098bf93: mov r9, rdi
    r9 = v12938;

    // 0x14098bf96: xor r9, rsi
    r9 = v12987;

    // 0x14098bf9d: mov rcx, r9
    rcx = v12998;

    // 0x14098bfa4: mov r10, r9
    r10 = v12998;

    // 0x14098bfc3: mov rsi, rbx
    rsi = v12495;

    // 0x14098bff7: mov r11, rdi
    r11 = v12938;

    // 0x14098bffa: xor r11, r10
    r11 = v13089;

    // 0x14098c001: mov rcx, r11
    rcx = v13100;

    // 0x14098c008: mov rbx, r11
    rbx = v13100;

    // 0x14098c03a: xor rdi, r11
    rdi = v13166;

    // 0x14098c041: mov rcx, rdi
    rcx = v13175;

    // 0x14098c048: mov rbx, rdi
    rbx = v13175;

    // 0x14098c06f: or rdi, r10
    rdi = v13239;

    // 0x14098c072: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12252;

    // 0x14098c079: or rcx, r15
    rcx = v12811;

    // 0x14098c082: mov r15, qword ptr [rbp - 0x28]
    r15 = v11027;

    // 0x14098c08a: imul rcx, rdi
    rcx = v13273;

    // 0x14098c09f: add rdx, qword ptr [rbp - 0xc8]
    rdx = v11325;

    // 0x14098c0b0: mov r9, rdx
    r9 = v13311;

    // 0x14098c0b3: xor r9, rdi
    r9 = v13319;

    // 0x14098c0ba: mov rcx, r9
    rcx = v13330;

    // 0x14098c0c1: mov r8, r9
    r8 = v13330;

    // 0x14098c0cf: add r14, rax
    r14 = v13303;

    // 0x14098c0e3: mov r9, rdx
    r9 = v13311;

    // 0x14098c0e6: xor r9, rax
    r9 = v13382;

    // 0x14098c0ed: mov rcx, r9
    rcx = v13393;

    // 0x14098c0f4: mov rdi, r9
    rdi = v13393;

    // 0x14098c112: mov r9, rdx
    r9 = v13311;

    // 0x14098c115: xor r9, rax
    r9 = v13440;

    // 0x14098c11c: mov rcx, r9
    rcx = v13451;

    // 0x14098c123: mov r10, r9
    r10 = v13451;

    // 0x14098c17d: xor rdx, rsi
    rdx = v13551;

    // 0x14098c184: mov rcx, rdx
    rcx = v13560;

    // 0x14098c18b: mov rax, rdx
    rax = v13560;

    // 0x14098c1b8: mov r12, rbx
    r12 = v13549;

    // 0x14098c1c2: imul r12, rax
    r12 = v13641;

    // 0x14098c1e5: mov r15, qword ptr [rbp - 0x18]
    r15 = v12916;

    // 0x14098c1e9: mov rdx, r15
    rdx = v13678;

    // 0x14098c1ec: xor rdx, rsi
    rdx = v13676;

    // 0x14098c1f3: mov rcx, rdx
    rcx = v13689;

    // 0x14098c1fa: mov r9, rdx
    r9 = v13689;

    // 0x14098c211: mov rax, r15
    rax = v13678;

    // 0x14098c214: mov rdi, r15
    rdi = v13678;

    // 0x14098c217: xor rax, rdx
    rax = v13725;

    // 0x14098c21e: mov rcx, rax
    rcx = v13738;

    // 0x14098c225: mov r10, rax
    r10 = v13738;

    // 0x14098c25b: mov r10, rdi
    r10 = v13729;

    // 0x14098c25e: xor r10, rax
    r10 = v13808;

    // 0x14098c265: mov rcx, r10
    rcx = v13819;

    // 0x14098c26c: mov rsi, r10
    rsi = v13819;

    // 0x14098c29e: mov rax, rdi
    rax = v13729;

    // 0x14098c2a1: xor rax, rdx
    rax = v13885;

    // 0x14098c2a8: mov rcx, rax
    rcx = v13896;

    // 0x14098c2af: mov rsi, rax
    rsi = v13896;

    // 0x14098c2f0: mov rsi, rdi
    rsi = v13962;

    // 0x14098c2f3: xor rsi, rdx
    rsi = v13966;

    // 0x14098c2fa: mov rcx, rsi
    rcx = v13977;

    // 0x14098c301: mov rax, rsi
    rax = v13977;

    // 0x14098c31c: mov r14, rdi
    r14 = v13962;

    // 0x14098c31f: xor r14, rdx
    r14 = v14017;

    // 0x14098c326: mov rcx, r14
    rcx = v14028;

    // 0x14098c32d: mov rsi, r14
    rsi = v14028;

    // 0x14098c358: mov rax, rdi
    rax = v13962;

    // 0x14098c362: xor rax, r9
    rax = v14084;

    // 0x14098c369: mov rcx, rax
    rcx = v14106;

    // 0x14098c370: mov r14, rax
    r14 = v14106;

    // 0x14098c393: or rcx, rdx
    rcx = v14077;

    // 0x14098c3a3: xor rdi, rdx
    rdi = v14178;

    // 0x14098c3aa: mov rcx, rdi
    rcx = v14187;

    // 0x14098c3b1: mov r14, rdi
    r14 = v14187;

    // 0x14098c3e3: or r15, qword ptr [rbp - 0x88]
    r15 = v13806;

    // 0x14098c3ea: or r8, r10
    r8 = v13964;

    // 0x14098c3ed: or r8, r15
    r8 = v14273;

    // 0x14098c3f8: or r8, rcx
    r8 = v14287;

    // 0x14098c3fb: imul r8, qword ptr [rbp - 0x10]
    r8 = v13657;

    // 0x14098c403: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12001;

    // 0x14098c426: sub r11, rcx
    r11 = v14360;

    // 0x14098c430: add r13, rcx
    r13 = v14380;

    // 0x14098c433: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10610;

    // 0x14098c43b: add r13, r11
    r13 = v14388;

    // 0x14098c456: mov r10, qword ptr [rbp - 0x30]
    r10 = v10580;

    // 0x14098c45d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10801;

    // 0x14098c468: sub rdx, rax
    rdx = t15;

    // 0x14098c46b: lea rax, [rdx + r11]
    rax = t16;

    // 0x14098c46f: mov r12, rdx
    r12 = v14429;

    // 0x14098c47c: add rdx, rax
    rdx = t17;

    // 0x14098c48a: mov r13, rcx
    r13 = v14396;

    // 0x14098c48d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10827;

    // 0x14098c494: mov rax, rcx
    rax = v14468;

    // 0x14098c497: shr rax, 0x24
    rax = t18;

    // 0x14098c49b: dec rcx
    rcx = t19;

    // 0x14098c4af: and rcx, r8
    rcx = t20;

    // 0x14098c4b7: setne dl
    rdx = t21;

    // 0x14098c4ba: add eax, edx
    rax = t22;

    // 0x14098c4bc: dec eax
    rax = t23;

    // 0x14098c4be: mov r15d, eax
    r15 = t23;

    // 0x14098c4c1: shl rax, 0x24
    rax = t24;

    // 0x14098c4c5: or rax, rcx
    rax = t25;

    // 0x14098c4dc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11027;

    // 0x14098c4ed: mov r14, r9
    r14 = v14412;

    // 0x14098c4f0: xor r14, r8
    r14 = v14586;

    // 0x14098c4f7: mov rcx, r14
    rcx = v14597;

    // 0x14098c4fe: mov r10, r14
    r10 = v14597;

    // 0x14098c526: mov r14, r9
    r14 = v14412;

    // 0x14098c529: xor r14, r8
    r14 = v14647;

    // 0x14098c530: mov rcx, r14
    rcx = v14658;

    // 0x14098c537: mov rdx, r14
    rdx = v14658;

    // 0x14098c548: shr r15d, 6
    r15 = t26;

    // 0x14098c57f: mov r14, r9
    r14 = v14412;

    // 0x14098c582: mov rdi, r9
    rdi = v14412;

    // 0x14098c585: xor r14, r10
    r14 = v14754;

    // 0x14098c58c: mov rcx, r14
    rcx = v14767;

    // 0x14098c593: mov r15, r14
    r15 = v14767;

    // 0x14098c5c5: mov r15, r9
    r15 = v14412;

    // 0x14098c5cc: xor r15, r14
    r15 = v14833;

    // 0x14098c5d3: mov rcx, r15
    rcx = v14855;

    // 0x14098c5da: mov r12, r15
    r12 = v14855;

    // 0x14098c600: or rdx, r10
    rdx = v14919;

    // 0x14098c603: or rbx, qword ptr [rbp - 8]
    rbx = v13549;

    // 0x14098c60d: or rbx, qword ptr [rbp - 0x58]
    rbx = v14942;

    // 0x14098c611: imul rbx, rax
    rbx = v14628;

    // 0x14098c61f: mov r10, qword ptr [rbp - 0x30]
    r10 = v10580;

    // 0x14098c626: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11035;

    // 0x14098c62d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10801;

    // 0x14098c631: sub rdx, rcx
    rdx = t27;

    // 0x14098c634: add rdx, rax
    rdx = t28;

    // 0x14098c637: sub rdx, rsi
    rdx = t29;

    // 0x14098c63a: sub rdx, rbx
    rdx = t30;

    // 0x14098c647: add rax, rdx
    rax = t31;

    // 0x14098c64a: mov rdx, rsi
    rdx = v14569;

    // 0x14098c650: mov rsi, rcx
    rsi = v14971;

    // 0x14098c65a: add rdx, rax
    rdx = v15029;

    // 0x14098c671: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11027;

    // 0x14098c685: mov r12, qword ptr [rbp - 0x20]
    r12 = v10967;

    // 0x14098c691: mov r8, rdx
    r8 = v15098;

    // 0x14098c69e: xor r8, rdi
    r8 = v15102;

    // 0x14098c6a5: mov rcx, r8
    rcx = v15111;

    // 0x14098c6ac: mov r14, r8
    r14 = v15111;

    // 0x14098c6c3: mov r15, rdx
    r15 = v15098;

    // 0x14098c6c6: xor r15, r8
    r15 = v15147;

    // 0x14098c6cd: mov rcx, r15
    rcx = v15158;

    // 0x14098c6d4: mov rbx, r15
    rbx = v15158;

    // 0x14098c70a: mov r15, rdx
    r15 = v15098;

    // 0x14098c70d: xor r15, r14
    r15 = v15228;

    // 0x14098c714: mov rcx, r15
    rcx = v15239;

    // 0x14098c71b: mov r13, r15
    r13 = v15239;

    // 0x14098c74d: xor rdx, r15
    rdx = v15305;

    // 0x14098c754: mov rcx, rdx
    rcx = v15314;

    // 0x14098c75b: mov r13, rdx
    r13 = v15314;

    // 0x14098c762: shr r13, cl
    r13 = v15329;

    // 0x14098c781: or rdx, r14
    rdx = v15378;

    // 0x14098c784: or r8, qword ptr [rbp - 0x50]
    r8 = v15226;

    // 0x14098c788: or r8, rdx
    r8 = v15387;

    // 0x14098c792: imul r8, rax
    r8 = v15081;

    // 0x14098c7af: mov r15, qword ptr [rbp - 0x40]
    r15 = v10610;

    // 0x14098c7b7: add r9, rax
    r9 = v15446;

    // 0x14098c803: add rcx, rdx
    rcx = v15525;

    // 0x14098c80d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11325;

    // 0x14098c822: mov r8, rdx
    r8 = v15558;

    // 0x14098c825: xor r8, rax
    r8 = v15560;

    // 0x14098c82c: mov rcx, r8
    rcx = v15571;

    // 0x14098c833: mov rsi, r8
    rsi = v15571;

    // 0x14098c84a: mov r9, rdx
    r9 = v15558;

    // 0x14098c84d: xor r9, r8
    r9 = v15607;

    // 0x14098c854: mov rcx, r9
    rcx = v15618;

    // 0x14098c85b: mov r11, r9
    r11 = v15618;

    // 0x14098c88f: mov r9, rdx
    r9 = v15558;

    // 0x14098c892: xor r9, r8
    r9 = v15688;

    // 0x14098c899: mov rcx, r9
    rcx = v15699;

    // 0x14098c8a0: mov r11, r9
    r11 = v15699;

    // 0x14098c8d2: xor rdx, r9
    rdx = v15765;

    // 0x14098c8d9: mov rcx, rdx
    rcx = v15774;

    // 0x14098c8e0: mov r11, rdx
    r11 = v15774;

    // 0x14098c906: or rdx, r8
    rdx = v15838;

    // 0x14098c909: or rax, qword ptr [rbp - 0x80]
    rax = v15686;

    // 0x14098c90d: or rax, rdx
    rax = v15847;

    // 0x14098c910: imul rax, qword ptr [rbp - 0x68]
    rax = v11058;

    // 0x14098c915: mov r13, qword ptr [rbp - 0x70]
    r13 = v11938;

    // 0x14098c92a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14412;

    // 0x14098c932: mov rax, qword ptr [rbp - 0x18]
    rax = v12916;

    // 0x14098c936: or rdx, rax
    rdx = v15903;

    // 0x14098c943: mov r11, rdx
    r11 = v15905;

    // 0x14098c946: xor r11, r9
    r11 = v15912;

    // 0x14098c94d: mov rcx, r11
    rcx = v15923;

    // 0x14098c954: mov rsi, r11
    rsi = v15923;

    // 0x14098c968: mov r14, rdx
    r14 = v15905;

    // 0x14098c96b: xor r14, rbx
    r14 = v15952;

    // 0x14098c972: mov rcx, r14
    rcx = v15963;

    // 0x14098c979: mov r8, r14
    r8 = v15963;

    // 0x14098c99b: mov r11, rdi
    r11 = v15556;

    // 0x14098c99e: xor r11, r9
    r11 = v16014;

    // 0x14098c9a5: mov rcx, r11
    rcx = v16025;

    // 0x14098c9ac: mov rdi, r11
    rdi = v16025;

    // 0x14098c9de: mov r9, rdx
    r9 = v15905;

    // 0x14098c9e1: xor r9, r8
    r9 = v16102;

    // 0x14098c9e8: mov rcx, r9
    rcx = v16113;

    // 0x14098c9ef: mov r11, r9
    r11 = v16113;

    // 0x14098ca2a: mov r14, rcx
    r14 = v16194;

    // 0x14098ca53: mov r9, rdx
    r9 = v15905;

    // 0x14098ca56: xor r9, r8
    r9 = v16240;

    // 0x14098ca5d: mov rcx, r9
    rcx = v16251;

    // 0x14098ca64: mov r11, r9
    r11 = v16251;

    // 0x14098ca9d: xor rdx, r9
    rdx = v16327;

    // 0x14098caa4: mov rcx, rdx
    rcx = v16336;

    // 0x14098caab: mov r11, rdx
    r11 = v16336;

    // 0x14098cae6: mov r10, rcx
    r10 = v16421;

    // 0x14098caf7: mov r8, rax
    r8 = v15903;

    // 0x14098cafa: xor r8, rsi
    r8 = v16441;

    // 0x14098cb01: mov rcx, r8
    rcx = v16452;

    // 0x14098cb08: mov rdx, r8
    rdx = v16452;

    // 0x14098cb1c: mov r11, rax
    r11 = v15903;

    // 0x14098cb1f: xor r11, r9
    r11 = v16481;

    // 0x14098cb26: mov rcx, r11
    rcx = v16492;

    // 0x14098cb2d: mov rbx, r11
    rbx = v16492;

    // 0x14098cb5f: mov r9, rax
    r9 = v15903;

    // 0x14098cb62: xor r9, rsi
    r9 = v16559;

    // 0x14098cb69: mov rcx, r9
    rcx = v16570;

    // 0x14098cb70: mov r11, r9
    r11 = v16570;

    // 0x14098cba8: mov r9, rax
    r9 = v15903;

    // 0x14098cbab: xor r9, r8
    r9 = v16646;

    // 0x14098cbb2: mov rcx, r9
    rcx = v16657;

    // 0x14098cbb9: mov r11, r9
    r11 = v16657;

    // 0x14098cbe1: mov r10, r8
    r10 = v16721;

    // 0x14098cbee: mov r9, rax
    r9 = v15903;

    // 0x14098cbf1: mov rdi, rax
    rdi = v15903;

    // 0x14098cbf4: xor r9, r8
    r9 = v16725;

    // 0x14098cbfb: mov rcx, r9
    rcx = v16738;

    // 0x14098cc02: mov r11, r9
    r11 = v16738;

    // 0x14098cc1d: sub r11, r14
    r11 = v16796;

    // 0x14098cc3e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10967;

    // 0x14098cc42: xor rsi, rdx
    rsi = v16832;

    // 0x14098cc49: mov rcx, rsi
    rcx = v16843;

    // 0x14098cc50: mov r13, rsi
    r13 = v16843;

    // 0x14098cc57: shr r13, cl
    r13 = v16858;

    // 0x14098cc6f: or r12, rdi
    r12 = v16729;

    // 0x14098cc7c: mov r8, r12
    r8 = v16901;

    // 0x14098cc7f: xor r8, rsi
    r8 = v16908;

    // 0x14098cc86: mov rcx, r8
    rcx = v16919;

    // 0x14098cc8d: mov rdx, r8
    rdx = v16919;

    // 0x14098cca4: mov r9, r12
    r9 = v16901;

    // 0x14098cca7: xor r9, r8
    r9 = v16955;

    // 0x14098ccae: mov rcx, r9
    rcx = v16966;

    // 0x14098ccb5: mov r11, r9
    r11 = v16966;

    // 0x14098ccd9: sub r13, rbx
    r13 = v16883;

    // 0x14098cced: mov rax, r13
    rax = v17048;

    // 0x14098cd1b: mov r9, r12
    r9 = v16901;

    // 0x14098cd1e: xor r9, rsi
    r9 = v17098;

    // 0x14098cd25: mov rcx, r9
    rcx = v17109;

    // 0x14098cd2c: mov r11, r9
    r11 = v17109;

    // 0x14098cd6d: mov r9, r12
    r9 = v16901;

    // 0x14098cd70: xor r9, r8
    r9 = v17201;

    // 0x14098cd77: mov rcx, r9
    rcx = v17212;

    // 0x14098cd7e: mov r11, r9
    r11 = v17212;

    // 0x14098cdb4: mov r10, rcx
    r10 = v17293;

    // 0x14098cdc1: xor r12, r8
    r12 = v17302;

    // 0x14098cdc8: mov rcx, r12
    rcx = v17311;

    // 0x14098cdcf: mov rsi, r12
    rsi = v17311;

    // 0x14098cdea: mov rdx, rsi
    rdx = v17351;

    // 0x14098cded: sub rdx, rbx
    rdx = v17369;

    // 0x14098cdf0: mov rcx, rdx
    rcx = v17371;

    // 0x14098cdf3: sub rcx, rax
    rcx = v17379;

    // 0x14098cdf6: mov rbx, rax
    rbx = v17058;

    // 0x14098ce10: mov r12, qword ptr [rbp - 0x10]
    r12 = v14412;

    // 0x14098ce14: mov r9, r12
    r9 = v17403;

    // 0x14098ce17: xor r9, rsi
    r9 = v17401;

    // 0x14098ce1e: mov rcx, r9
    rcx = v17414;

    // 0x14098ce25: mov r8, r9
    r8 = v17414;

    // 0x14098ce39: mov r14, r12
    r14 = v17403;

    // 0x14098ce3c: xor r14, r11
    r14 = v17443;

    // 0x14098ce43: mov rcx, r14
    rcx = v17454;

    // 0x14098ce4a: mov r15, r14
    r15 = v17454;

    // 0x14098ce93: mov r11, r12
    r11 = v17403;

    // 0x14098ce96: xor r11, r9
    r11 = v17566;

    // 0x14098ce9d: mov rcx, r11
    rcx = v17577;

    // 0x14098cea4: mov r14, r11
    r14 = v17577;

    // 0x14098cedf: mov r14, r12
    r14 = v17403;

    // 0x14098cee2: xor r14, r11
    r14 = v17663;

    // 0x14098cee9: mov rcx, r14
    rcx = v17674;

    // 0x14098cef0: mov r15, r14
    r15 = v17674;

    // 0x14098cf28: mov r14, rcx
    r14 = v17755;

    // 0x14098cf35: mov r15, r12
    r15 = v17403;

    // 0x14098cf38: xor r15, r11
    r15 = v17764;

    // 0x14098cf3f: mov rcx, r15
    rcx = v17775;

    // 0x14098cf46: mov r9, r15
    r9 = v17775;

    // 0x14098cf6a: mov r11, qword ptr [rbp - 0x98]
    r11 = v13962;

    // 0x14098cf75: add r11, qword ptr [rbp - 0x18]
    r11 = v12916;

    // 0x14098cf79: sub r9, rbx
    r9 = v17851;

    // 0x14098cf7c: mov r15, rdi
    r15 = v17516;

    // 0x14098cf7f: sub r9, rdi
    r9 = v17876;

    // 0x14098cf8c: mov rsi, r11
    rsi = v17868;

    // 0x14098cf8f: xor rsi, rdx
    rsi = v17894;

    // 0x14098cf96: mov rcx, rsi
    rcx = v17905;

    // 0x14098cf9d: mov rdi, rsi
    rdi = v17905;

    // 0x14098cfa4: shr rdi, cl
    rdi = v17920;

    // 0x14098cfc5: mov r8, r11
    r8 = v17868;

    // 0x14098cfc8: xor r8, rsi
    r8 = v17955;

    // 0x14098cfcf: mov rcx, r8
    rcx = v17966;

    // 0x14098cfd6: mov rdx, r8
    rdx = v17966;

    // 0x14098cfeb: mov r14, rax
    r14 = v18006;

    // 0x14098d00e: mov r8, r11
    r8 = v17868;

    // 0x14098d011: xor r8, rdi
    r8 = v18038;

    // 0x14098d018: mov rcx, r8
    rcx = v18049;

    // 0x14098d01f: mov r9, r8
    r9 = v18049;

    // 0x14098d030: mov rax, qword ptr [rbp - 8]
    rax = v12475;

    // 0x14098d04c: mov r8, r11
    r8 = v17868;

    // 0x14098d059: xor r8, r10
    r8 = v18126;

    // 0x14098d060: mov rcx, r8
    rcx = v18135;

    // 0x14098d067: mov r9, r8
    r9 = v18135;

    // 0x14098d099: mov r9, r11
    r9 = v17868;

    // 0x14098d09c: xor r9, r8
    r9 = v18201;

    // 0x14098d0a3: mov rcx, r9
    rcx = v18212;

    // 0x14098d0aa: mov r11, r9
    r11 = v18212;

    // 0x14098d0ba: mov r12, r10
    r12 = v18248;

    // 0x14098d0d2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v16883;

    // 0x14098d0e3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17025;

    // 0x14098d0e7: sub rcx, rdx
    rcx = v18299;

    // 0x14098d0ed: mov r8, rbx
    r8 = v17389;

    // 0x14098d0f7: sub rcx, rbx
    rcx = v18324;

    // 0x14098d0fa: mov r10, r15
    r10 = v17884;

    // 0x14098d104: sub rcx, r15
    rcx = v18345;

    // 0x14098d107: sub rcx, r14
    rcx = v18366;

    // 0x14098d10a: mov rbx, r14
    rbx = v18010;

    // 0x14098d11a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v11325;

    // 0x14098d125: add rdx, qword ptr [rbp - 0x20]
    rdx = v10967;

    // 0x14098d133: mov r9, rdx
    r9 = v18403;

    // 0x14098d136: xor r9, rdi
    r9 = v18411;

    // 0x14098d13d: mov rcx, r9
    rcx = v18422;

    // 0x14098d144: mov rsi, r9
    rsi = v18422;

    // 0x14098d155: mov rdi, rdx
    rdi = v18403;

    // 0x14098d162: xor rdi, r11
    rdi = v18464;

    // 0x14098d169: mov rcx, rdi
    rcx = v18473;

    // 0x14098d170: mov r9, rdi
    r9 = v18473;

    // 0x14098d18e: mov r11, rdx
    r11 = v18403;

    // 0x14098d191: xor r11, rdi
    r11 = v18520;

    // 0x14098d198: mov rcx, r11
    rcx = v18531;

    // 0x14098d19f: mov r15, r11
    r15 = v18531;

    // 0x14098d1a6: shr r15, cl
    r15 = v18546;

    // 0x14098d1d1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12804;

    // 0x14098d1e6: sub r13, rax
    r13 = v17048;

    // 0x14098d1e9: sub r13, rbx
    r13 = v18633;

    // 0x14098d1ec: sub r13, r14
    r13 = v18641;

    // 0x14098d206: mov rdi, qword ptr [rbp - 0x88]
    rdi = v14549;

    // 0x14098d20d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v14451;

    // 0x14098d218: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v14713;

    // 0x14098d21f: mov rax, qword ptr [rdi + rcx]
    rax = v18688;

    // 0x14098d234: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v15041;

    // 0x14098d251: mov r15, rdx
    r15 = v18403;

    // 0x14098d254: xor r15, r11
    r15 = v18737;

    // 0x14098d25b: mov rcx, r15
    rcx = v18748;

    // 0x14098d262: mov r12, r15
    r12 = v18748;

    // 0x14098d276: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v15460;

    // 0x14098d27d: mov r8, qword ptr [rbp - 0x178]
    r8 = v15537;

    // 0x14098d2a5: mov r8, rdi
    r8 = v18829;

    // 0x14098d2b2: xor rdx, r10
    rdx = v18833;

    // 0x14098d2b9: mov rcx, rdx
    rcx = v18842;

    // 0x14098d2c0: mov r11, rdx
    r11 = v18842;

    // 0x14098d2ca: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16153;

    // 0x14098d2d4: mov rax, qword ptr [rbp - 0x160]
    rax = v15875;

    // 0x14098d2de: mov rdi, r8
    rdi = v18831;

    // 0x14098d2f1: mov rcx, r11
    rcx = v18915;

    // 0x14098d2fb: mov rax, qword ptr [rbp - 0x98]
    rax = v18620;

    // 0x14098d302: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17025;

    // 0x14098d306: add rax, rdx
    rax = v18937;

    // 0x14098d309: add rax, rbx
    rax = v18382;

    // 0x14098d30c: add rax, r14
    rax = v18596;

    // 0x14098d30f: add rax, r13
    rax = v18668;

    // 0x14098d312: sub rcx, rax
    rcx = v18922;

    // 0x14098d329: sub rax, r8
    rax = v18993;

    // 0x14098d33a: imul rsi, qword ptr [rbp - 0x118]
    rsi = t32;

    // 0x14098d34c: mov r10, rsi
    r10 = v19013;

    // 0x14098d34f: xor r10, r12
    r10 = t33;

    // 0x14098d352: imul r10, r12
    r10 = t34;

    // 0x14098d356: mov rcx, r10
    rcx = v19028;

    // 0x14098d359: shr rcx, 0x3c
    rcx = t35;

    // 0x14098d35d: mov r15, r10
    r15 = v19028;

    // 0x14098d360: shr r15, 0x20
    r15 = t36;

    // 0x14098d364: shr r15, cl
    r15 = t37;

    // 0x14098d371: add rdi, rax
    rdi = v19057;

    // 0x14098d374: xor r15, r10
    r15 = t38;

    // 0x14098d377: imul r15, r12
    r15 = t39;

    // 0x14098d385: mov r12, rsi
    r12 = v19013;

    // 0x14098d388: xor r12, r10
    r12 = t40;

    // 0x14098d38b: imul r12, r10
    r12 = t41;

    // 0x14098d38f: mov rcx, r12
    rcx = v19089;

    // 0x14098d392: shr rcx, 0x3c
    rcx = t42;

    // 0x14098d396: mov rax, r12
    rax = v19089;

    // 0x14098d399: shr rax, 0x20
    rax = t43;

    // 0x14098d39d: shr rax, cl
    rax = t44;

    // 0x14098d3a0: xor rax, r12
    rax = t45;

    // 0x14098d3a3: imul rax, r10
    rax = t46;

    // 0x14098d3a7: xor r15, rax
    r15 = t47;

    // 0x14098d3b4: xor r10, r15
    r10 = t48;

    // 0x14098d3c1: mov r11, rsi
    r11 = v19013;

    // 0x14098d3c4: xor r11, r12
    r11 = t49;

    // 0x14098d3c7: imul r11, r12
    r11 = t50;

    // 0x14098d3cb: mov rcx, r11
    rcx = v19156;

    // 0x14098d3ce: shr rcx, 0x3c
    rcx = t51;

    // 0x14098d3d2: mov r15, r11
    r15 = v19156;

    // 0x14098d3d5: shr r15, 0x20
    r15 = t52;

    // 0x14098d3d9: shr r15, cl
    r15 = t53;

    // 0x14098d3dc: xor r15, r11
    r15 = t54;

    // 0x14098d3df: imul r15, r12
    r15 = t55;

    // 0x14098d3e3: xor r15, rax
    r15 = t56;

    // 0x14098d3f0: mov rdx, rsi
    rdx = v19013;

    // 0x14098d3f3: xor rdx, r11
    rdx = t57;

    // 0x14098d3f6: imul rdx, r11
    rdx = t58;

    // 0x14098d3fa: mov rcx, rdx
    rcx = v19214;

    // 0x14098d3fd: shr rcx, 0x3c
    rcx = t59;

    // 0x14098d401: mov r12, rdx
    r12 = v19214;

    // 0x14098d404: shr r12, 0x20
    r12 = t60;

    // 0x14098d408: shr r12, cl
    r12 = t61;

    // 0x14098d415: xor rcx, r15
    rcx = t62;

    // 0x14098d418: or rcx, r10
    rcx = t63;

    // 0x14098d41b: xor r12, rdx
    r12 = t64;

    // 0x14098d41e: imul r12, r11
    r12 = t65;

    // 0x14098d422: xor r12, rax
    r12 = t66;

    // 0x14098d42f: xor rdx, r12
    rdx = t67;

    // 0x14098d432: mov r10, qword ptr [rbp - 0x30]
    r10 = v10580;

    // 0x14098d439: mov r11, qword ptr [rbp - 0x40]
    r11 = v10610;

    // 0x14098d447: or rdx, rcx
    rdx = t68;

    // 0x14098d44a: sete r12b
    r12 = t69;

    // 0x14098d458: xor rsi, rdx
    rsi = t70;

    // 0x14098d45b: imul rsi, rdx
    rsi = t71;

    // 0x14098d45f: mov rcx, rsi
    rcx = v19328;

    // 0x14098d462: shr rcx, 0x3c
    rcx = t72;

    // 0x14098d466: mov r15, rsi
    r15 = v19328;

    // 0x14098d469: shr r15, 0x20
    r15 = t73;

    // 0x14098d46d: shr r15, cl
    r15 = t74;

    // 0x14098d473: xor r15, rsi
    r15 = t75;

    // 0x14098d476: imul r15, rdx
    r15 = t76;

    // 0x14098d47a: xor r15, rax
    r15 = t77;

    // 0x14098d484: mov rax, r15
    rax = v19375;

    // 0x14098d487: sub rax, qword ptr [rbp - 0x150]
    rax = v19393;

    // 0x14098d48e: sub rax, qword ptr [rbp - 0x158]
    rax = v19395;

    // 0x14098d495: sub rax, qword ptr [rbp - 0x138]
    rax = v19403;

    // 0x14098d49c: sub rax, qword ptr [rbp - 0x140]
    rax = v19411;

    // 0x14098d4a3: sub rax, rbx
    rax = v19419;

    // 0x14098d4a6: mov r11, qword ptr [rbp - 0x130]
    r11 = v18596;

    // 0x14098d4ad: sub rax, r11
    rax = v19427;

    // 0x14098d4b0: sub rax, r13
    rax = v19437;

    // 0x14098d4b3: sub rax, r8
    rax = v19445;

    // 0x14098d4b6: sub rax, rdi
    rax = v19453;

    // 0x14098d4c3: add rdx, rax
    rdx = t78;

    // 0x14098d4c6: mov rax, qword ptr [rbp - 0x60]
    rax = v17025;

    // 0x14098d4ca: add rax, qword ptr [rbp - 0x120]
    rax = v10526;

    // 0x14098d4d1: add rax, qword ptr [rbp - 0x98]
    rax = v19481;

    // 0x14098d4d8: add rax, rbx
    rax = v19489;

    // 0x14098d4db: add rax, r11
    rax = v19497;

    // 0x14098d4de: add rax, r13
    rax = v19505;

    // 0x14098d4e1: add rax, r8
    rax = v19513;

    // 0x14098d4e4: add rax, rdi
    rax = v19521;

    // 0x14098d4e7: mov rcx, rax
    rcx = v19529;

    // 0x14098d4fb: add rax, rdx
    rax = v19541;

    // 0x14098d502: mov rdi, qword ptr [rbp - 0x38]
    rdi = v17551;

    // 0x14098d51e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11035;

    // 0x14098d525: mov r8, qword ptr [rbp - 0x110]
    r8 = v10762;

    // 0x14098d52c: sub rdx, r8
    rdx = t79;

    // 0x14098d52f: add rdx, rax
    rdx = t80;

    // 0x14098d532: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v10539;

    // 0x14098d539: sub rcx, r8
    rcx = t81;

    // 0x14098d53c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v18886;

    // 0x14098d540: or rsi, qword ptr [rbp - 0x58]
    rsi = v17276;

    // 0x14098d54b: or rsi, qword ptr [rbp - 0xb0]
    rsi = v19640;

    // 0x14098d552: mov r11, qword ptr [rbp - 0x18]
    r11 = v18248;

    // 0x14098d556: or rsi, r11
    rsi = v19647;

    // 0x14098d55d: or rsi, rdi
    rsi = v19663;

    // 0x14098d564: mov rax, rsi
    rax = v19677;

    // 0x14098d567: imul rax, rcx
    rax = v19623;

    // 0x14098d56b: sub rdx, rax
    rdx = t82;

    // 0x14098d578: add rdi, rdx
    rdi = t83;

    // 0x14098d57b: sub rcx, rax
    rcx = t84;

    // 0x14098d57e: add rax, r8
    rax = t85;

    // 0x14098d585: add rax, rdi
    rax = v19716;

    // 0x14098d588: sub rcx, rdi
    rcx = v19708;

    // 0x14098d58f: add rcx, rax
    rcx = v19728;

    // 0x14098d592: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v10552;

    // 0x14098d599: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v10814;

    // 0x14098d5a0: sub r8, rdi
    r8 = t86;

    // 0x14098d5a3: mov rax, rsi
    rax = v19677;

    // 0x14098d5a6: imul rax, r8
    rax = v19760;

    // 0x14098d5aa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v18705;

    // 0x14098d5b1: sub rdx, rdi
    rdx = t87;

    // 0x14098d5b4: add rdi, rax
    rdi = t88;

    // 0x14098d5b7: sub rdx, rax
    rdx = t89;

    // 0x14098d5ba: sub r8, rax
    r8 = t90;

    // 0x14098d5c1: add rdi, rdx
    rdi = v19784;

    // 0x14098d5c4: sub r8, rdx
    r8 = v19800;

    // 0x14098d5cb: add r8, rdi
    r8 = v19812;

    // 0x14098d5ce: mov rdi, r8
    rdi = v19832;

    // 0x14098d5d1: mov r13, r12
    r13 = v19357;

    // 0x14098d5db: or r13, r14
    r13 = v19292;

    // 0x14098d5e2: mov rax, qword ptr [rbp - 0x118]
    rax = v10655;

    // 0x14098d5f3: imul rdx, rax
    rdx = t91;

    // 0x14098d5fb: add rdx, rax
    rdx = v19873;

    // 0x14098d5fe: mov r9, rdx
    r9 = v19885;

    // 0x14098d601: mov rax, qword ptr [rbp - 0x1a0]
    rax = v12390;

    // 0x14098d627: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18722;

    // 0x14098d647: mov r15, qword ptr [rbp - 0xf0]
    r15 = v10142;

    // 0x14098d64e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v19553;

    // 0x14098d665: mov rax, qword ptr [rbp - 0x78]
    rax = v16767;

    // 0x14098d669: or rax, qword ptr [rbp - 8]
    rax = v12475;

    // 0x14098d66d: mov r9, rax
    r9 = v19998;

    // 0x14098d670: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18886;

    // 0x14098d674: or r9, rdx
    r9 = v20005;

    // 0x14098d677: or r9, qword ptr [rbp - 0x28]
    r9 = v20009;

    // 0x14098d67b: or r9, r11
    r9 = v20016;

    // 0x14098d67e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v17811;

    // 0x14098d682: or r9, rcx
    r9 = v20023;

    // 0x14098d688: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v10710;

    // 0x14098d68f: lea rdi, [rbx + rcx]
    rdi = v20046;

    // 0x14098d693: imul r9, rdi
    r9 = v20048;

    // 0x14098d6a1: imul rdi, rcx
    rdi = t92;

    // 0x14098d6af: imul r11, rcx
    r11 = t93;

    // 0x14098d6b3: sub rbx, r9
    rbx = t94;

    // 0x14098d6b6: add rdi, rbx
    rdi = t95;

    // 0x14098d6b9: add r11, rbx
    r11 = t96;

    // 0x14098d6bc: add r9, r10
    r9 = v20050;

    // 0x14098d6c3: sub r11, rdi
    r11 = v20082;

    // 0x14098d6c6: add r9, rdi
    r9 = v20090;

    // 0x14098d6cd: add r9, r11
    r9 = v20110;

    // 0x14098d6d0: mov rbx, r15
    rbx = v19946;

    // 0x14098d6e8: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v10736;

    // 0x14098d6ef: mov r11, qword ptr [rbp - 0x90]
    r11 = v11035;

    // 0x14098d6f6: sub rcx, r11
    rcx = t97;

    // 0x14098d6f9: sub rcx, r9
    rcx = t98;

    // 0x14098d706: add rdi, rcx
    rdi = t99;

    // 0x14098d709: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v17172;

    // 0x14098d717: mov r10, qword ptr [rbp - 0x58]
    r10 = v17276;

    // 0x14098d71b: or r10, r13
    r10 = v20191;

    // 0x14098d721: or rcx, rdx
    rcx = v20200;

    // 0x14098d728: or rcx, qword ptr [rbp - 0x38]
    rcx = v20214;

    // 0x14098d72c: mov r12, qword ptr [rbp - 0x48]
    r12 = v18602;

    // 0x14098d730: mov r10, r12
    r10 = v20228;

    // 0x14098d733: mov r15, qword ptr [rbp - 0x18]
    r15 = v18248;

    // 0x14098d737: or r10, r15
    r10 = v20230;

    // 0x14098d73d: imul r10, rdi
    r10 = v20174;

    // 0x14098d751: add rdi, r10
    rdi = t100;

    // 0x14098d768: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11325;

    // 0x14098d77d: mov rbx, rcx
    rbx = v20298;

    // 0x14098d7a3: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v10749;

    // 0x14098d7aa: imul r14, rcx
    r14 = t101;

    // 0x14098d7ae: add r14, rbx
    r14 = v20333;

    // 0x14098d7b1: imul rax, r14
    rax = v20337;

    // 0x14098d7b5: add rdx, rax
    rdx = v20345;

    // 0x14098d7b8: sub r9, rax
    r9 = t102;

    // 0x14098d7bb: mov rdi, r9
    rdi = v20357;

    // 0x14098d7c3: add rax, rdi
    rax = v20345;

    // 0x14098d7c6: sub r10, rax
    r10 = t103;

    // 0x14098d7ce: add rdi, r10
    rdi = v20387;

    // 0x14098d7d1: add rdx, rdi
    rdx = v20349;

    // 0x14098d7d4: sub r9, rdi
    r9 = v20357;

    // 0x14098d7d7: mov rdi, r9
    rdi = v20407;

    // 0x14098d7de: sub r14, rax
    r14 = t104;

    // 0x14098d7e1: sub r14, r10
    r14 = v20421;

    // 0x14098d7e4: sub r14, rdi
    r14 = v20429;

    // 0x14098d7e7: imul r14, r12
    r14 = v20437;

    // 0x14098d7eb: lea r11, [rdi + r14]
    r11 = v20445;

    // 0x14098d7ef: add rdx, r11
    rdx = t105;

    // 0x14098d7f2: sub r9, r11
    r9 = t106;

    // 0x14098d7f5: mov r11, rcx
    r11 = v20331;

    // 0x14098d7f8: sub r11, rax
    r11 = t107;

    // 0x14098d7fb: add r11, rbx
    r11 = v20469;

    // 0x14098d7fe: sub r11, r10
    r11 = v20477;

    // 0x14098d801: sub r11, rdi
    r11 = v20485;

    // 0x14098d804: sub r11, r14
    r11 = t108;

    // 0x14098d80c: add rdx, r9
    rdx = v20451;

    // 0x14098d80f: sub r11, r9
    r11 = v20501;

    // 0x14098d816: add r11, rdx
    r11 = v20513;

    // 0x14098d819: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10142;

    // 0x14098d831: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10762;

    // 0x14098d838: imul rax, rdx
    rax = t109;

    // 0x14098d840: add rax, rdx
    rax = v20556;

    // 0x14098d854: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v10775;

    // 0x14098d85b: imul rax, rdx
    rax = t110;

    // 0x14098d863: add rax, rdx
    rax = v20587;

    // 0x14098d86d: mov r11, rcx
    r11 = v20541;

    // 0x14098d87a: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v10788;

    // 0x14098d881: imul rax, rdx
    rax = t111;

    // 0x14098d889: add rax, rdx
    rax = v20620;

    // 0x14098d896: mov r8, qword ptr [rbp - 0xa0]
    r8 = v18705;

    // 0x14098d89d: mov rdi, r8
    rdi = v20640;

    // 0x14098d8a0: and rdi, rdx
    rdi = t112;

    // 0x14098d8a3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14549;

    // 0x14098d8aa: and rcx, rdx
    rcx = t113;

    // 0x14098d8ad: imul rcx, rdi
    rcx = t114;

    // 0x14098d8b1: mov rdi, rcx
    rdi = v20660;

    // 0x14098d8b4: mov rdx, r8
    rdx = v20640;

    // 0x14098d8b7: shr rdx, 0x2a
    rdx = t115;

    // 0x14098d8bb: mov rcx, qword ptr [rbp - 0x198]
    rcx = v14479;

    // 0x14098d8c2: imul ecx, edx
    rcx = t116;

    // 0x14098d8c5: imul r8d, dword ptr [rbp - 0x100]
    r8 = t117;

    // 0x14098d8cd: add r8d, ecx
    r8 = t118;

    // 0x14098d8d0: shl r8, 0x2a
    r8 = t119;

    // 0x14098d8d4: add r8, rdi
    r8 = t120;

    // 0x14098d8d7: mov rdi, r8
    rdi = v20703;

    // 0x14098d8e4: and rdi, rcx
    rdi = t121;

    // 0x14098d8e7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18722;

    // 0x14098d8eb: lea rdx, [r8 + rbx]
    rdx = v20703;

    // 0x14098d8ef: mov r10, r8
    r10 = v20703;

    // 0x14098d8f2: and rdx, rcx
    rdx = t122;

    // 0x14098d8f5: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v10565;

    // 0x14098d8fc: mov r9, qword ptr [rbp - 0x108]
    r9 = v10827;

    // 0x14098d903: sub r9, r8
    r9 = t123;

    // 0x14098d906: imul rsi, r9
    rsi = v20739;

    // 0x14098d90e: shr r10, 0x24
    r10 = t124;

    // 0x14098d915: adc r10d, ebx
    r10 = t125;

    // 0x14098d91f: shl r10, 0x24
    r10 = t126;

    // 0x14098d923: sub rdx, r8
    rdx = t127;

    // 0x14098d926: add rdx, r10
    rdx = t128;

    // 0x14098d929: lea rax, [rsi + r8]
    rax = t129;

    // 0x14098d92d: sub rdx, rsi
    rdx = t130;

    // 0x14098d930: mov rdi, r9
    rdi = v20739;

    // 0x14098d93b: add rax, rdx
    rax = v20816;

    // 0x14098d93e: sub rdi, rdx
    rdi = v20828;

    // 0x14098d941: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v19357;

    // 0x14098d94c: add rdi, rax
    rdi = v20840;

    // 0x14098d967: mov rax, qword ptr [rbp - 0x80]
    rax = v16421;

    // 0x14098d96f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v16883;

    // 0x14098d976: sub r9, rsi
    r9 = v20897;

    // 0x14098d986: mov rcx, qword ptr [rbp - 0x170]
    rcx = v18299;

    // 0x14098d9c0: add rdi, rdx
    rdi = v20951;

    // 0x14098d9c8: mov r13, r9
    r13 = v20909;

    // 0x14098d9cb: mov rax, qword ptr [rbp - 8]
    rax = v12475;

    // 0x14098d9d3: sub rdx, rdi
    rdx = v20947;

    // 0x14098d9d6: mov rcx, rdx
    rcx = v20973;

    // 0x14098d9e1: sub rdx, rcx
    rdx = v20973;

    // 0x14098d9ee: lea rcx, [rdx + r14]
    rcx = v21006;

    // 0x14098d9f2: mov rax, qword ptr [rbp - 0x28]
    rax = v17300;

    // 0x14098d9fe: sub rdx, rcx
    rdx = v20998;

    // 0x14098da0b: add r10, rdx
    r10 = v21035;

    // 0x14098da13: mov r11, qword ptr [rbp - 0x18]
    r11 = v18248;

    // 0x14098da1b: sub rdx, r10
    rdx = v21027;

    // 0x14098da1e: lea r15, [rdx + r14]
    r15 = v21006;

    // 0x14098da26: or r11, rax
    r11 = v21010;

    // 0x14098da29: mov r14, qword ptr [rbp - 0x120]
    r14 = v10526;

    // 0x14098da30: add rsi, r14
    rsi = v21076;

    // 0x14098da33: add rsi, r13
    rsi = v21078;

    // 0x14098da40: mov rax, rcx
    rax = v21094;

    // 0x14098da4a: sub r9, r13
    r9 = v20909;

    // 0x14098da4d: sub r9, rax
    r9 = v21110;

    // 0x14098da50: add rax, rsi
    rax = v21086;

    // 0x14098da57: add rax, r9
    rax = v21126;

    // 0x14098da5d: mov r11, qword ptr [rbp - 0x20]
    r11 = v18886;

    // 0x14098da65: add rcx, rax
    rcx = v21138;

    // 0x14098da82: mov r9, rbx
    r9 = v20856;

    // 0x14098da89: add rsi, rax
    rsi = v21180;

    // 0x14098da8c: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v10142;

    // 0x14098da9a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v17351;

    // 0x14098daa1: lea rax, [rsi + r8]
    rax = v21215;

    // 0x14098daa5: mov r13, qword ptr [rbp - 0xe0]
    r13 = v18915;

    // 0x14098dabc: mov r13, qword ptr [rbp - 0xd8]
    r13 = v19375;

    // 0x14098dac3: sub r13, rax
    r13 = t131;

    // 0x14098daca: sub r13, rcx
    r13 = v21241;

    // 0x14098dad7: add rax, r13
    rax = t132;

    // 0x14098dadd: add rsi, r8
    rsi = v21271;

    // 0x14098dae0: add rsi, rcx
    rsi = v21279;

    // 0x14098daf4: add rcx, rax
    rcx = v21297;

    // 0x14098db0d: sub rdx, r15
    rdx = v21055;

    // 0x14098db14: sub rdx, r12
    rdx = v21334;

    // 0x14098db21: lea rsi, [rdx + r14]
    rsi = v21354;

    // 0x14098db29: sub rdx, rsi
    rdx = v21346;

    // 0x14098db36: add rcx, rdx
    rcx = v21370;

    // 0x14098db3e: sub rdx, rcx
    rdx = v21362;

    // 0x14098db41: add rdx, r14
    rdx = v21354;

    // 0x14098db48: add rax, qword ptr [rbp - 0x128]
    rax = v10723;

    // 0x14098db4f: add rax, rdi
    rax = v21404;

    // 0x14098db52: add rax, qword ptr [rbp - 8]
    rax = v21412;

    // 0x14098db56: add rax, qword ptr [rbp - 0x30]
    rax = v21420;

    // 0x14098db5a: add rax, r10
    rax = v21428;

    // 0x14098db5d: add rax, r15
    rax = v21436;

    // 0x14098db60: add rax, r12
    rax = v21444;

    // 0x14098db63: add rax, rsi
    rax = v21452;

    // 0x14098db66: add rax, rcx
    rax = v21460;

    // 0x14098db69: add rax, rdx
    rax = v21468;

    // 0x14098db7d: mov r12, rbx
    r12 = v21202;

    // 0x14098db87: pop rbp
    rbp = v10499;

    // 0x1418ef5b8: mov rbp, rsp
    rbp = v21517;

    // 0x1418ef5bb: sub rsp, 0xa8
    rsp = 0x7fff001fed88;

    // 0x1418ef5c2: mov r11, qword ptr [r12 + 8]
    r11 = v19748;

    // 0x1418ef5cb: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1418ef5d3: mov rsi, qword ptr [r12 + 0x198]
    rsi = v21194;

    // 0x1418ef616: mov r9, rax
    r9 = v21609;

    // 0x1418ef629: imul r10, rdx
    r10 = v21629;

    // 0x1418ef63b: mov r9d, r11d
    r9 = t133;

    // 0x1418ef63e: and r9d, 0xffffff00
    r9 = t134;

    // 0x1418ef649: or r10d, r9d
    r10 = t135;

    // 0x1418ef679: mov r11, r12
    r11 = v21502;

    // 0x1418ef67c: mov rax, qword ptr [r12]
    rax = v19948;

    // 0x1418ef688: mov r15, r14
    r15 = v21754;

    // 0x1418ef68f: mov r12, qword ptr [r12 + 0x50]
    r12 = v19893;

    // 0x1418ef694: mov rax, qword ptr [r11 + 0x88]
    rax = v20122;

    // 0x1418ef6a2: mov r13, qword ptr [r11 + 0xc0]
    r13 = v2390;

    // 0x1418ef6b0: mov rax, qword ptr [r11 + 0xf0]
    rax = v20533;

    // 0x1418ef6b7: mov r14, qword ptr [r11 + 0xf8]
    r14 = v20566;

    // 0x1418ef6c2: mov r14, qword ptr [r11 + 0x150]
    r14 = v10075;

    // 0x1418ef6d0: mov rdx, qword ptr [r11 + 0x158]
    rdx = v10110;

    // 0x1418ef6db: mov r14, qword ptr [r11 + 0x170]
    r14 = v20862;

    // 0x1418ef705: add rbx, rdi
    rbx = v21873;

    // 0x1418ef77b: mov r10, rax
    r10 = v21797;

    // 0x1418ef77e: xor r10, r8
    r10 = t136;

    // 0x1418ef781: imul r10, r8
    r10 = t137;

    // 0x1418ef785: mov rcx, r10
    rcx = v22011;

    // 0x1418ef788: shr rcx, 0x3c
    rcx = t138;

    // 0x1418ef78c: mov r13, r10
    r13 = v22011;

    // 0x1418ef78f: shr r13, 0x20
    r13 = t139;

    // 0x1418ef793: shr r13, cl
    r13 = t140;

    // 0x1418ef796: add r15, rdi
    r15 = 0x67068e51823c5b15;

    // 0x1418ef799: xor r13, r10
    r13 = t141;

    // 0x1418ef79c: imul r13, r8
    r13 = t142;

    // 0x1418ef7aa: mov r8, rax
    r8 = v21797;

    // 0x1418ef7ad: mov rsi, rax
    rsi = v21797;

    // 0x1418ef7b0: xor r8, rdi
    r8 = t143;

    // 0x1418ef7b3: imul r8, rdi
    r8 = t144;

    // 0x1418ef7b7: mov rcx, r8
    rcx = v22072;

    // 0x1418ef7ba: shr rcx, 0x3c
    rcx = t145;

    // 0x1418ef7be: mov rax, r8
    rax = v22072;

    // 0x1418ef7c1: shr rax, 0x20
    rax = t146;

    // 0x1418ef7c5: shr rax, cl
    rax = t147;

    // 0x1418ef7c8: xor rax, r8
    rax = t148;

    // 0x1418ef7d5: mov r14, rsi
    r14 = v22063;

    // 0x1418ef7d8: xor r14, r10
    r14 = t149;

    // 0x1418ef7db: imul r14, r10
    r14 = t150;

    // 0x1418ef7df: mov rcx, r14
    rcx = v22119;

    // 0x1418ef7e2: shr rcx, 0x3c
    rcx = t151;

    // 0x1418ef7e6: mov r8, r14
    r8 = v22119;

    // 0x1418ef7e9: shr r8, 0x20
    r8 = t152;

    // 0x1418ef7ed: shr r8, cl
    r8 = t153;

    // 0x1418ef7f0: imul rax, rdi
    rax = t154;

    // 0x1418ef7f4: xor r8, r14
    r8 = t155;

    // 0x1418ef7f7: imul r8, r10
    r8 = t156;

    // 0x1418ef7fb: xor r8, r13
    r8 = t157;

    // 0x1418ef808: mov r10, rsi
    r10 = v22063;

    // 0x1418ef80f: xor r10, rdi
    r10 = t158;

    // 0x1418ef812: imul r10, rdi
    r10 = t159;

    // 0x1418ef816: mov rcx, r10
    rcx = v22192;

    // 0x1418ef819: shr rcx, 0x3c
    rcx = t160;

    // 0x1418ef81d: mov r14, r10
    r14 = v22192;

    // 0x1418ef820: shr r14, 0x20
    r14 = t161;

    // 0x1418ef824: shr r14, cl
    r14 = t162;

    // 0x1418ef831: xor rcx, r8
    rcx = t163;

    // 0x1418ef834: xor r14, r10
    r14 = t164;

    // 0x1418ef837: imul r14, rdi
    r14 = t165;

    // 0x1418ef83b: xor r14, r13
    r14 = t166;

    // 0x1418ef848: xor r10, r14
    r10 = t167;

    // 0x1418ef84f: xor rax, r13
    rax = t168;

    // 0x1418ef863: add r8, rax
    r8 = t169;

    // 0x1418ef868: or r10, rcx
    r10 = t170;

    // 0x1418ef87d: sete dil
    rdi = t171;

    // 0x1418ef88b: mov rbx, rsi
    rbx = v22063;

    // 0x1418ef88e: xor rbx, r10
    rbx = t172;

    // 0x1418ef891: imul rbx, r10
    rbx = t173;

    // 0x1418ef895: mov rcx, rbx
    rcx = v22331;

    // 0x1418ef898: shr rcx, 0x3c
    rcx = t174;

    // 0x1418ef89c: mov r14, rbx
    r14 = v22331;

    // 0x1418ef89f: shr r14, 0x20
    r14 = t175;

    // 0x1418ef8a3: shr r14, cl
    r14 = t176;

    // 0x1418ef8ae: xor r14, rbx
    r14 = t177;

    // 0x1418ef8b1: imul r14, r10
    r14 = t178;

    // 0x1418ef8b5: xor r14, r13
    r14 = t179;

    // 0x1418ef8c7: sete al
    rax = t180;

    // 0x1418ef8d4: mov r10, r12
    r10 = v21769;

    // 0x1418ef8d7: xor r10, r9
    r10 = t181;

    // 0x1418ef8da: imul r10, r9
    r10 = t182;

    // 0x1418ef8de: mov rcx, r10
    rcx = v22421;

    // 0x1418ef8e1: shr rcx, 0x3c
    rcx = t183;

    // 0x1418ef8e5: mov rsi, r10
    rsi = v22421;

    // 0x1418ef8e8: shr rsi, 0x20
    rsi = t184;

    // 0x1418ef8ec: shr rsi, cl
    rsi = t185;

    // 0x1418ef8ef: and eax, edi
    rax = t186;

    // 0x1418ef8f5: xor rsi, r10
    rsi = t187;

    // 0x1418ef8f8: imul rsi, r9
    rsi = t188;

    // 0x1418ef906: mov r9, r12
    r9 = v21769;

    // 0x1418ef909: xor r9, rdi
    r9 = t189;

    // 0x1418ef90c: imul r9, rdi
    r9 = t190;

    // 0x1418ef910: mov rcx, r9
    rcx = v22491;

    // 0x1418ef913: shr rcx, 0x3c
    rcx = t191;

    // 0x1418ef917: mov r10, r9
    r10 = v22491;

    // 0x1418ef91a: shr r10, 0x20
    r10 = t192;

    // 0x1418ef91e: shr r10, cl
    r10 = t193;

    // 0x1418ef921: xor r10, r9
    r10 = t194;

    // 0x1418ef924: imul r10, rdi
    r10 = t195;

    // 0x1418ef928: xor r10, rsi
    r10 = t196;

    // 0x1418ef935: xor rdi, r10
    rdi = t197;

    // 0x1418ef942: mov rbx, r12
    rbx = v21769;

    // 0x1418ef945: xor rbx, r10
    rbx = t198;

    // 0x1418ef948: imul rbx, r10
    rbx = t199;

    // 0x1418ef94c: mov rcx, rbx
    rcx = v22558;

    // 0x1418ef94f: shr rcx, 0x3c
    rcx = t200;

    // 0x1418ef953: mov r9, rbx
    r9 = v22558;

    // 0x1418ef956: shr r9, 0x20
    r9 = t201;

    // 0x1418ef95a: shr r9, cl
    r9 = t202;

    // 0x1418ef95d: xor r9, rbx
    r9 = t203;

    // 0x1418ef960: imul r9, r10
    r9 = t204;

    // 0x1418ef964: xor r9, rsi
    r9 = t205;

    // 0x1418ef971: mov rbx, r12
    rbx = v21769;

    // 0x1418ef974: xor rbx, r10
    rbx = t206;

    // 0x1418ef977: imul rbx, r10
    rbx = t207;

    // 0x1418ef97b: mov rcx, rbx
    rcx = v22616;

    // 0x1418ef97e: shr rcx, 0x3c
    rcx = t208;

    // 0x1418ef982: mov r14, rbx
    r14 = v22616;

    // 0x1418ef985: shr r14, 0x20
    r14 = t209;

    // 0x1418ef989: shr r14, cl
    r14 = t210;

    // 0x1418ef996: xor rcx, r9
    rcx = t211;

    // 0x1418ef999: or rcx, rdi
    rcx = t212;

    // 0x1418ef99c: xor r14, rbx
    r14 = t213;

    // 0x1418ef99f: imul r14, r10
    r14 = t214;

    // 0x1418ef9a3: xor r14, rsi
    r14 = t215;

    // 0x1418ef9b0: xor r9, r14
    r9 = t216;

    // 0x1418ef9b3: imul r8, rax
    r8 = t217;

    // 0x1418ef9b7: mov r14, qword ptr [rbp - 0x10]
    r14 = v21554;

    // 0x1418ef9be: mov rdx, qword ptr [rbp - 0x18]
    rdx = v21594;

    // 0x1418ef9d2: sub rdi, r8
    rdi = t218;

    // 0x1418ef9d5: imul rdi, rax
    rdi = v22718;

    // 0x1418ef9db: or r9, rcx
    r9 = t219;

    // 0x1418ef9de: sete al
    rax = t220;

    // 0x1418ef9eb: mov r10, r12
    r10 = v21769;

    // 0x1418ef9ee: xor r10, r9
    r10 = t221;

    // 0x1418ef9f1: imul r10, r9
    r10 = t222;

    // 0x1418ef9f5: mov rcx, r10
    rcx = v22757;

    // 0x1418ef9f8: shr rcx, 0x3c
    rcx = t223;

    // 0x1418ef9fc: mov rbx, r10
    rbx = v22757;

    // 0x1418ef9ff: shr rbx, 0x20
    rbx = t224;

    // 0x1418efa03: shr rbx, cl
    rbx = t225;

    // 0x1418efa06: and eax, edx
    rax = t226;

    // 0x1418efa0c: xor rbx, r10
    rbx = t227;

    // 0x1418efa0f: imul rbx, r9
    rbx = t228;

    // 0x1418efa13: xor rbx, rsi
    rbx = t229;

    // 0x1418efa16: add rdi, r8
    rdi = t230;

    // 0x1418efa19: sub rbx, rdi
    rbx = t231;

    // 0x1418efa2a: add r9, rbx
    r9 = t232;

    // 0x1418efa37: mov r8, r12
    r8 = v21769;

    // 0x1418efa3a: xor r8, rsi
    r8 = t233;

    // 0x1418efa3d: imul r8, rsi
    r8 = t234;

    // 0x1418efa41: mov rcx, r8
    rcx = v22871;

    // 0x1418efa44: shr rcx, 0x3c
    rcx = t235;

    // 0x1418efa48: mov rdx, r8
    rdx = v22871;

    // 0x1418efa4b: shr rdx, 0x20
    rdx = t236;

    // 0x1418efa4f: shr rdx, cl
    rdx = t237;

    // 0x1418efa52: imul r9, rax
    r9 = t238;

    // 0x1418efa56: add r9, rdi
    r9 = t239;

    // 0x1418efa59: mov rax, r9
    rax = v22904;

    // 0x1418efa5c: xor rdx, r8
    rdx = t240;

    // 0x1418efa5f: imul rdx, rsi
    rdx = t241;

    // 0x1418efa6d: mov r8, r12
    r8 = v21769;

    // 0x1418efa70: xor r8, rdi
    r8 = t242;

    // 0x1418efa73: imul r8, rdi
    r8 = t243;

    // 0x1418efa77: mov rcx, r8
    rcx = v22936;

    // 0x1418efa7a: shr rcx, 0x3c
    rcx = t244;

    // 0x1418efa7e: mov rsi, r8
    rsi = v22936;

    // 0x1418efa81: shr rsi, 0x20
    rsi = t245;

    // 0x1418efa85: shr rsi, cl
    rsi = t246;

    // 0x1418efa88: xor rsi, r8
    rsi = t247;

    // 0x1418efa8b: imul rsi, rdi
    rsi = t248;

    // 0x1418efa8f: xor rsi, rdx
    rsi = t249;

    // 0x1418efa9c: mov r8, r12
    r8 = v21769;

    // 0x1418efa9f: xor r8, rdi
    r8 = t250;

    // 0x1418efaa2: imul r8, rdi
    r8 = t251;

    // 0x1418efaa6: mov rcx, r8
    rcx = v22994;

    // 0x1418efaa9: shr rcx, 0x3c
    rcx = t252;

    // 0x1418efaad: mov r9, r8
    r9 = v22994;

    // 0x1418efab0: shr r9, 0x20
    r9 = t253;

    // 0x1418efab4: shr r9, cl
    r9 = t254;

    // 0x1418efac1: xor rcx, rsi
    rcx = t255;

    // 0x1418efac4: xor r9, r8
    r9 = t256;

    // 0x1418efac7: imul r9, rdi
    r9 = t257;

    // 0x1418efacb: xor r9, rdx
    r9 = t258;

    // 0x1418efad8: xor rsi, r9
    rsi = t259;

    // 0x1418efadb: or rsi, rcx
    rsi = t260;

    // 0x1418efade: movabs rdi, 0x25322b2a44ec9631
    rdi = 0x25322b2a44ec9631;

    // 0x1418efae8: mov r8, r12
    r8 = v21769;

    // 0x1418efaeb: xor r8, rdi
    r8 = t261;

    // 0x1418efaee: imul r8, rdi
    r8 = t262;

    // 0x1418efaf2: mov rcx, r8
    rcx = v23077;

    // 0x1418efaf5: shr rcx, 0x3c
    rcx = t263;

    // 0x1418efaf9: mov r9, r8
    r9 = v23077;

    // 0x1418efafc: shr r9, 0x20
    r9 = t264;

    // 0x1418efb00: shr r9, cl
    r9 = t265;

    // 0x1418efb03: xor r9, r8
    r9 = t266;

    // 0x1418efb06: imul r9, rdi
    r9 = t267;

    // 0x1418efb0a: xor r9, rdx
    r9 = t268;

    // 0x1418efb17: xor rcx, r9
    rcx = t269;

    // 0x1418efb1a: mov ebx, r14d
    rbx = 0x4fe0988d;

    // 0x1403cdf79: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x1403cdf7e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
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
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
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
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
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
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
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
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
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
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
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

    // 0x1403cdf88: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14158645f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141586470: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140566fbb: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140566fca: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x140566fe1: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v2807;

    // 0x140566ffa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x52a3ca12d6a25d1;

    // 0x140567010: cmp r13, rax
    *(bytes<0>*)<sym> = 0x52a3ca12d6a25d2;

    // 0x140567019: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2853;

    // 0x140567024: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x140567034: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2883;

    // 0x140567079: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2961;

    // 0x140567084: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140567090: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t354;
    *(uint8_t*)0x7fff001fed86 = t355;
    *(uint8_t*)0x7fff001fed85 = t356;
    *(uint8_t*)0x7fff001fed84 = t357;
    *(uint8_t*)0x7fff001fed83 = t358;
    *(uint8_t*)0x7fff001fed82 = t359;
    *(uint8_t*)0x7fff001fed81 = t360;
    *(uint64_t*)0x7fff001fed80 = v3002;

    // 0x1405670a0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t361;
    *(uint8_t*)0x7fff001fed7e = t362;
    *(uint8_t*)0x7fff001fed7d = t363;
    *(uint8_t*)0x7fff001fed7c = t364;
    *(uint8_t*)0x7fff001fed7b = t365;
    *(uint8_t*)0x7fff001fed7a = t366;
    *(uint8_t*)0x7fff001fed79 = t367;
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x1405670ac: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3032;

    // 0x1405670b8: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t368;
    *(uint8_t*)0x7fff001fecce = t369;
    *(uint8_t*)0x7fff001feccd = t370;
    *(uint8_t*)0x7fff001feccc = t371;
    *(uint8_t*)0x7fff001feccb = t372;
    *(uint8_t*)0x7fff001fecca = t373;
    *(uint8_t*)0x7fff001fecc9 = t374;
    *(uint64_t*)0x7fff001fecc8 = v3045;

    // 0x1405670c7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t375;
    *(uint8_t*)0x7fff001fed2e = t376;
    *(uint8_t*)0x7fff001fed2d = t377;
    *(uint8_t*)0x7fff001fed2c = t378;
    *(uint8_t*)0x7fff001fed2b = t379;
    *(uint8_t*)0x7fff001fed2a = t380;
    *(uint8_t*)0x7fff001fed29 = t381;
    *(uint64_t*)0x7fff001fed28 = v3058;

    // 0x1405670d6: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3071;

    // 0x1405670e5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t382;
    *(uint8_t*)0x7fff001fecc6 = t383;
    *(uint8_t*)0x7fff001fecc5 = t384;
    *(uint8_t*)0x7fff001fecc4 = t385;
    *(uint8_t*)0x7fff001fecc3 = t386;
    *(uint8_t*)0x7fff001fecc2 = t387;
    *(uint8_t*)0x7fff001fecc1 = t388;
    *(uint64_t*)0x7fff001fecc0 = v3084;

    // 0x1405670f4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t389;
    *(uint8_t*)0x7fff001fed4e = t390;
    *(uint8_t*)0x7fff001fed4d = t391;
    *(uint8_t*)0x7fff001fed4c = t392;
    *(uint8_t*)0x7fff001fed4b = t393;
    *(uint8_t*)0x7fff001fed4a = t394;
    *(uint8_t*)0x7fff001fed49 = t395;
    *(uint64_t*)0x7fff001fed48 = v3097;

    // 0x140567103: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t396;
    *(uint8_t*)0x7fff001fecbe = t397;
    *(uint8_t*)0x7fff001fecbd = t398;
    *(uint8_t*)0x7fff001fecbc = t399;
    *(uint8_t*)0x7fff001fecbb = t400;
    *(uint8_t*)0x7fff001fecba = t401;
    *(uint8_t*)0x7fff001fecb9 = t402;
    *(uint64_t*)0x7fff001fecb8 = v3110;

    // 0x140567112: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t403;
    *(uint8_t*)0x7fff001fecb6 = t404;
    *(uint8_t*)0x7fff001fecb5 = t405;
    *(uint8_t*)0x7fff001fecb4 = t406;
    *(uint8_t*)0x7fff001fecb3 = t407;
    *(uint8_t*)0x7fff001fecb2 = t408;
    *(uint8_t*)0x7fff001fecb1 = t409;
    *(uint64_t*)0x7fff001fecb0 = v3123;

    // 0x140567121: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t410;
    *(uint8_t*)0x7fff001fed3e = t411;
    *(uint8_t*)0x7fff001fed3d = t412;
    *(uint8_t*)0x7fff001fed3c = t413;
    *(uint8_t*)0x7fff001fed3b = t414;
    *(uint8_t*)0x7fff001fed3a = t415;
    *(uint8_t*)0x7fff001fed39 = t416;
    *(uint64_t*)0x7fff001fed38 = v3136;

    // 0x140567130: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v3149;

    // 0x140567147: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v2820;

    // 0x140567249: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3470;

    // 0x1405672bb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3162;

    // 0x1405672e4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3654;

    // 0x140567321: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3730;

    // 0x14056733c: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3768;

    // 0x140567420: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3867;

    // 0x140567496: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405674ad: test r9, r9
    *(bytes<0>*)<sym> = v3389;

    // 0x1405674bb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4223;

    // 0x140567697: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4327;

    // 0x1405677b4: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001feca8 = v5120;

    // 0x1405677fa: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5202;

    // 0x14056783c: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5268;

    // 0x1405678a5: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5375;

    // 0x1405678d6: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5435;

    // 0x140567907: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5495;

    // 0x140567938: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5555;

    // 0x14056796c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5617;

    // 0x140567a24: mov qword ptr [rbp - 0x150], rbx
    *(uint64_t*)0x7fff001fece0 = v5749;

    // 0x140567a9c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd57803ff54842177;

    // 0x140567bb0: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v6001;

    // 0x140567bc1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6306;

    // 0x140567d7c: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6821;

    // 0x140567ddc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb96d3bf57eba6e6;

    // 0x140567def: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v6955;

    // 0x140567ef7: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7268;

    // 0x140567efe: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7283;

    // 0x140567f44: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7370;

    // 0x140567f59: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7394;

    // 0x140567f92: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v7049;

    // 0x14056809b: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v7794;

    // 0x1405680dd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7874;

    // 0x1405680ea: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v7903;

    // 0x140568159: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8033;

    // 0x140568174: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v8071;

    // 0x14056817f: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v8091;

    // 0x1405681e1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8202;

    // 0x140568322: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2e641b72125a9b59;

    // 0x140568361: mov qword ptr [rbp - 0x138], rbx
    *(uint64_t*)0x7fff001fecf8 = v8672;

    // 0x1405683b7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v8654;

    // 0x1405683e0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8866;

    // 0x140568402: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8860;

    // 0x140568409: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8908;

    // 0x140568439: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8972;

    // 0x140568455: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8989;

    // 0x140568471: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9006;

    // 0x14056848a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9023;

    // 0x1405684a3: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v9040;

    // 0x1405684c8: mov qword ptr [rcx], r10
    *(uint64_t*)0x7fff001fee40 = v8874;

    // 0x1405684ce: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v9095;

    // 0x1405684dc: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
    *(uint64_t*)0x7fff001fee48 = v9119;

    // 0x1405684f8: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t431;
    *(uint8_t*)0x7fff001fee76 = t432;
    *(uint8_t*)0x7fff001fee75 = t433;
    *(uint8_t*)0x7fff001fee74 = t434;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
    *(uint64_t*)0x7fff001fee70 = v9154;

    // 0x140568547: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t438;
    *(uint8_t*)0x7fff001fedd6 = t439;
    *(uint8_t*)0x7fff001fedd5 = t440;
    *(uint8_t*)0x7fff001fedd4 = t441;
    *(uint8_t*)0x7fff001fedd3 = t442;
    *(uint8_t*)0x7fff001fedd2 = t443;
    *(uint8_t*)0x7fff001fedd1 = t444;
    *(uint64_t*)0x7fff001fedd0 = v9226;

    // 0x14056854f: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v9243;

    // 0x14056858c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t445;
    *(uint8_t*)0x7fff001fedbe = t446;
    *(uint8_t*)0x7fff001fedbd = t447;
    *(uint8_t*)0x7fff001fedbc = t448;
    *(uint8_t*)0x7fff001fedbb = t449;
    *(uint8_t*)0x7fff001fedba = t450;
    *(uint8_t*)0x7fff001fedb9 = t451;
    *(uint64_t*)0x7fff001fedb8 = v9278;

    // 0x14056859b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v9311;

    // 0x1405685d0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9376;

    // 0x1405685e1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9407;

    // 0x1405685f6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9432;

    // 0x14056860e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9465;

    // 0x140568629: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9498;

    // 0x140568647: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9533;

    // 0x140568674: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t452;
    *(uint8_t*)0x7fff001fed66 = t453;
    *(uint8_t*)0x7fff001fed65 = t454;
    *(uint8_t*)0x7fff001fed64 = t455;
    *(uint8_t*)0x7fff001fed63 = t456;
    *(uint8_t*)0x7fff001fed62 = t457;
    *(uint8_t*)0x7fff001fed61 = t458;
    *(uint64_t*)0x7fff001fed60 = v9599;

    // 0x14056869a: mov qword ptr [r8 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9641;

    // 0x1405686b6: mov qword ptr [r8 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t459;
    *(uint8_t*)0x7fff001fee96 = t460;
    *(uint8_t*)0x7fff001fee95 = t461;
    *(uint8_t*)0x7fff001fee94 = t462;
    *(uint8_t*)0x7fff001fee93 = t463;
    *(uint8_t*)0x7fff001fee92 = t464;
    *(uint8_t*)0x7fff001fee91 = t465;
    *(uint64_t*)0x7fff001fee90 = v9678;

    // 0x1405686e0: mov qword ptr [r8 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t466;
    *(uint8_t*)0x7fff001feece = t467;
    *(uint8_t*)0x7fff001feecd = t468;
    *(uint8_t*)0x7fff001feecc = t469;
    *(uint8_t*)0x7fff001feecb = t470;
    *(uint8_t*)0x7fff001feeca = t471;
    *(uint8_t*)0x7fff001feec9 = t472;
    *(uint64_t*)0x7fff001feec8 = v9719;

    // 0x140568734: mov qword ptr [r8 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v9801;

    // 0x1405687a4: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v9970;

    // 0x1405687c0: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t487;
    *(uint8_t*)0x7fff001fef3e = t488;
    *(uint8_t*)0x7fff001fef3d = t489;
    *(uint8_t*)0x7fff001fef3c = t490;
    *(uint8_t*)0x7fff001fef3b = t491;
    *(uint8_t*)0x7fff001fef3a = t492;
    *(uint8_t*)0x7fff001fef39 = t493;
    *(uint64_t*)0x7fff001fef38 = v10005;

    // 0x1405687df: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
    *(uint64_t*)0x7fff001fef60 = v10040;

    // 0x1405687fe: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t501;
    *(uint8_t*)0x7fff001fef96 = t502;
    *(uint8_t*)0x7fff001fef95 = t503;
    *(uint8_t*)0x7fff001fef94 = t504;
    *(uint8_t*)0x7fff001fef93 = t505;
    *(uint8_t*)0x7fff001fef92 = t506;
    *(uint8_t*)0x7fff001fef91 = t507;
    *(uint64_t*)0x7fff001fef90 = v10075;

    // 0x14056881d: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t508;
    *(uint8_t*)0x7fff001fef9e = t509;
    *(uint8_t*)0x7fff001fef9d = t510;
    *(uint8_t*)0x7fff001fef9c = t511;
    *(uint8_t*)0x7fff001fef9b = t512;
    *(uint8_t*)0x7fff001fef9a = t513;
    *(uint8_t*)0x7fff001fef99 = t514;
    *(uint64_t*)0x7fff001fef98 = v10110;

    // 0x14056882b: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t515;
    *(uint8_t*)0x7fff001fefb6 = t516;
    *(uint8_t*)0x7fff001fefb5 = t517;
    *(uint8_t*)0x7fff001fefb4 = t518;
    *(uint8_t*)0x7fff001fefb3 = t519;
    *(uint8_t*)0x7fff001fefb2 = t520;
    *(uint8_t*)0x7fff001fefb1 = t521;
    *(uint64_t*)0x7fff001fefb0 = v10129;

    // 0x140568864: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10181;

    // 0x1405688d5: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10311;

    // 0x1405688fe: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0xd8;
    *(uint64_t*)0x7fff001fefe8 = v10352;

    // 0x14098b748: push rbp
    *(uint8_t*)0x7fff001fee37 = t522;
    *(uint8_t*)0x7fff001fee36 = t523;
    *(uint8_t*)0x7fff001fee35 = t524;
    *(uint8_t*)0x7fff001fee34 = t525;
    *(uint8_t*)0x7fff001fee33 = t526;
    *(uint8_t*)0x7fff001fee32 = t527;
    *(uint8_t*)0x7fff001fee31 = t528;
    *(uint64_t*)0x7fff001fee30 = v10499;

    // 0x14098b757: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x51;
    *(uint8_t*)0x7fff001fed16 = 0x6f;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xe0;
    *(uint8_t*)0x7fff001fed13 = 0xd6;
    *(uint8_t*)0x7fff001fed12 = 0xbb;
    *(uint8_t*)0x7fff001fed11 = 0x42;
    *(uint64_t*)0x7fff001fed10 = v10526;

    // 0x14098b763: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t529;
    *(uint8_t*)0x7fff001fec7e = t530;
    *(uint8_t*)0x7fff001fec7d = t531;
    *(uint8_t*)0x7fff001fec7c = t532;
    *(uint8_t*)0x7fff001fec7b = t533;
    *(uint8_t*)0x7fff001fec7a = t534;
    *(uint8_t*)0x7fff001fec79 = t535;
    *(uint64_t*)0x7fff001fec78 = v10539;

    // 0x14098b76f: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t536;
    *(uint8_t*)0x7fff001fec76 = t537;
    *(uint8_t*)0x7fff001fec75 = t538;
    *(uint8_t*)0x7fff001fec74 = t539;
    *(uint8_t*)0x7fff001fec73 = t540;
    *(uint8_t*)0x7fff001fec72 = t541;
    *(uint8_t*)0x7fff001fec71 = t542;
    *(uint64_t*)0x7fff001fec70 = v10552;

    // 0x14098b77b: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x60;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x4;
    *(uint64_t*)0x7fff001fec40 = v10565;

    // 0x14098b7ab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf6a5a7af1a0d350c;

    // 0x14098b7c4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10614;

    // 0x14098b7dd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t543;
    *(uint8_t*)0x7fff001fed1e = t544;
    *(uint8_t*)0x7fff001fed1d = t545;
    *(uint8_t*)0x7fff001fed1c = t546;
    *(uint8_t*)0x7fff001fed1b = t547;
    *(uint8_t*)0x7fff001fed1a = t548;
    *(uint8_t*)0x7fff001fed19 = t549;
    *(uint64_t*)0x7fff001fed18 = v10655;

    // 0x14098b7e8: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v10610;

    // 0x14098b7f2: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v10142;

    // 0x14098b801: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t550;
    *(uint8_t*)0x7fff001fec6e = t551;
    *(uint8_t*)0x7fff001fec6d = t552;
    *(uint8_t*)0x7fff001fec6c = t553;
    *(uint8_t*)0x7fff001fec6b = t554;
    *(uint8_t*)0x7fff001fec6a = t555;
    *(uint8_t*)0x7fff001fec69 = t556;
    *(uint64_t*)0x7fff001fec68 = v10710;

    // 0x14098b810: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v10723;

    // 0x14098b81f: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t557;
    *(uint8_t*)0x7fff001fec66 = t558;
    *(uint8_t*)0x7fff001fec65 = t559;
    *(uint8_t*)0x7fff001fec64 = t560;
    *(uint8_t*)0x7fff001fec63 = t561;
    *(uint8_t*)0x7fff001fec62 = t562;
    *(uint8_t*)0x7fff001fec61 = t563;
    *(uint64_t*)0x7fff001fec60 = v10736;

    // 0x14098b82e: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t564;
    *(uint8_t*)0x7fff001fec5e = t565;
    *(uint8_t*)0x7fff001fec5d = t566;
    *(uint8_t*)0x7fff001fec5c = t567;
    *(uint8_t*)0x7fff001fec5b = t568;
    *(uint8_t*)0x7fff001fec5a = t569;
    *(uint8_t*)0x7fff001fec59 = t570;
    *(uint64_t*)0x7fff001fec58 = v10749;

    // 0x14098b83d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t571;
    *(uint8_t*)0x7fff001fed26 = t572;
    *(uint8_t*)0x7fff001fed25 = t573;
    *(uint8_t*)0x7fff001fed24 = t574;
    *(uint8_t*)0x7fff001fed23 = t575;
    *(uint8_t*)0x7fff001fed22 = t576;
    *(uint8_t*)0x7fff001fed21 = t577;
    *(uint64_t*)0x7fff001fed20 = v10762;

    // 0x14098b84c: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t578;
    *(uint8_t*)0x7fff001fec56 = t579;
    *(uint8_t*)0x7fff001fec55 = t580;
    *(uint8_t*)0x7fff001fec54 = t581;
    *(uint8_t*)0x7fff001fec53 = t582;
    *(uint8_t*)0x7fff001fec52 = t583;
    *(uint8_t*)0x7fff001fec51 = t584;
    *(uint64_t*)0x7fff001fec50 = v10775;

    // 0x14098b85b: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t585;
    *(uint8_t*)0x7fff001fec4e = t586;
    *(uint8_t*)0x7fff001fec4d = t587;
    *(uint8_t*)0x7fff001fec4c = t588;
    *(uint8_t*)0x7fff001fec4b = t589;
    *(uint8_t*)0x7fff001fec4a = t590;
    *(uint8_t*)0x7fff001fec49 = t591;
    *(uint64_t*)0x7fff001fec48 = v10788;

    // 0x14098b86a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t592;
    *(uint8_t*)0x7fff001fedd6 = t593;
    *(uint8_t*)0x7fff001fedd5 = t594;
    *(uint8_t*)0x7fff001fedd4 = t595;
    *(uint8_t*)0x7fff001fedd3 = t596;
    *(uint8_t*)0x7fff001fedd2 = t597;
    *(uint8_t*)0x7fff001fedd1 = t598;
    *(uint64_t*)0x7fff001fedd0 = v10801;

    // 0x14098b876: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t599;
    *(uint8_t*)0x7fff001fec86 = t600;
    *(uint8_t*)0x7fff001fec85 = t601;
    *(uint8_t*)0x7fff001fec84 = t602;
    *(uint8_t*)0x7fff001fec83 = t603;
    *(uint8_t*)0x7fff001fec82 = t604;
    *(uint8_t*)0x7fff001fec81 = t605;
    *(uint64_t*)0x7fff001fec80 = v10814;

    // 0x14098b885: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t606;
    *(uint8_t*)0x7fff001fed2e = t607;
    *(uint8_t*)0x7fff001fed2d = t608;
    *(uint8_t*)0x7fff001fed2c = t609;
    *(uint8_t*)0x7fff001fed2b = t610;
    *(uint8_t*)0x7fff001fed2a = t611;
    *(uint8_t*)0x7fff001fed29 = t612;
    *(uint64_t*)0x7fff001fed28 = v10827;

    // 0x14098b8a7: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10580;

    // 0x14098b950: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11027;

    // 0x14098b964: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11058;

    // 0x14098b97e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11095;

    // 0x14098b993: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10967;

    // 0x14098b9bc: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v11077;

    // 0x14098b9d2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11206;

    // 0x14098ba18: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098ba1e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v11308;

    // 0x14098bb0f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5a640a7171293f01;

    // 0x14098bb3d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11641;

    // 0x14098bc03: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x10a5e7580e14b07a;

    // 0x14098bc14: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11892;

    // 0x14098bc35: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v11938;

    // 0x14098bc43: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v11035;

    // 0x14098bc50: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v11980;

    // 0x14098bc68: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v12001;

    // 0x14098bcff: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11325;

    // 0x14098bd28: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v12152;

    // 0x14098bd40: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v12252;

    // 0x14098bd66: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x77;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0x22;
    *(uint8_t*)0x7fff001fec8c = 0xf3;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xef;
    *(uint8_t*)0x7fff001fec89 = 0x52;
    *(uint64_t*)0x7fff001fec88 = v12312;

    // 0x14098bdaa: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0xb8;
    *(uint8_t*)0x7fff001fec96 = 0x69;
    *(uint8_t*)0x7fff001fec95 = 0x22;
    *(uint8_t*)0x7fff001fec94 = 0xad;
    *(uint8_t*)0x7fff001fec93 = 0x9f;
    *(uint8_t*)0x7fff001fec92 = 0x5;
    *(uint8_t*)0x7fff001fec91 = 0xb5;
    *(uint64_t*)0x7fff001fec90 = v12390;

    // 0x14098bdbc: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v12412;

    // 0x14098bdca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12434;

    // 0x14098bde7: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v12475;

    // 0x14098bef4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098bf0c: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v12795;

    // 0x14098bf10: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12804;

    // 0x14098bf51: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12916;

    // 0x14098bfe6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x40b595be165e964e;

    // 0x14098c029: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7e9427bd28513ddd;

    // 0x14098c068: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x988b5f293aa549de;

    // 0x14098c1a9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xda32826ad2d2da89;

    // 0x14098c1b4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13619;

    // 0x14098c1d7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13657;

    // 0x14098c24a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa0cf90b0ba12944;

    // 0x14098c28d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4be464f7c372ce68;

    // 0x14098c2d0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x25b3afbb32ee5d23;

    // 0x14098c35b: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v13962;

    // 0x14098c3cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098c3dc: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v14248;

    // 0x14098c3f4: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v14287;

    // 0x14098c483: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v14451;

    // 0x14098c49e: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t613;
    *(uint8_t*)0x7fff001fec9e = t614;
    *(uint8_t*)0x7fff001fec9d = t615;
    *(uint8_t*)0x7fff001fec9c = t616;
    *(uint8_t*)0x7fff001fec9b = t617;
    *(uint8_t*)0x7fff001fec9a = t618;
    *(uint8_t*)0x7fff001fec99 = t619;
    *(uint64_t*)0x7fff001fec98 = v14479;

    // 0x14098c4b4: cmp rcx, r8
    *(bytes<0>*)<sym> = t620;

    // 0x14098c4ba: add eax, edx
    *(bytes<0>*)<sym> = t621;

    // 0x14098c4bc: dec eax
    *(bytes<0>*)<sym> = t622;

    // 0x14098c4c8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t623;
    *(uint8_t*)0x7fff001fedae = t624;
    *(uint8_t*)0x7fff001fedad = t625;
    *(uint8_t*)0x7fff001fedac = t626;
    *(uint8_t*)0x7fff001fedab = t627;
    *(uint8_t*)0x7fff001fedaa = t628;
    *(uint8_t*)0x7fff001feda9 = t629;
    *(uint64_t*)0x7fff001feda8 = v14549;

    // 0x14098c548: shr r15d, 6
    *(bytes<0>*)<sym> = t630;

    // 0x14098c54c: mov dword ptr [rbp - 0x100], r15d
    *(uint8_t*)0x7fff001fed33 = t631;
    *(uint8_t*)0x7fff001fed32 = t632;
    *(uint8_t*)0x7fff001fed31 = t633;
    *(uint32_t*)0x7fff001fed30 = v14698;

    // 0x14098c557: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v14713;

    // 0x14098c56e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2c694bc7154f3568;

    // 0x14098c5b4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9323b7f75cb7301e;

    // 0x14098c5c8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v14412;

    // 0x14098c5fa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x19f1a13a7353b000;

    // 0x14098c65d: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v15041;

    // 0x14098c6f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f30ee69ca37d879;

    // 0x14098c73c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5fd847e922774ba8;

    // 0x14098c77b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x97cb37ef48d08b4e;

    // 0x14098c7ba: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v15460;

    // 0x14098c806: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x25;
    *(uint8_t*)0x7fff001fecb9 = 0xf8;
    *(uint64_t*)0x7fff001fecb8 = v15537;

    // 0x14098c87f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x158cbc5fc99b3c7d;

    // 0x14098c8c1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xec73bef6bf4f9a2c;

    // 0x14098c900: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x13b8665bd7d6d262;

    // 0x14098c923: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xec;
    *(uint64_t*)0x7fff001fecd0 = v15875;

    // 0x14098c9cd: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb2;
    *(uint8_t*)0x7fff001fed4e = 0xe5;
    *(uint8_t*)0x7fff001fed4d = 0x76;
    *(uint8_t*)0x7fff001fed4c = 0x41;
    *(uint8_t*)0x7fff001fed4b = 0xa3;
    *(uint8_t*)0x7fff001fed4a = 0xa2;
    *(uint8_t*)0x7fff001fed49 = 0xcb;
    *(uint64_t*)0x7fff001fed48 = v16083;

    // 0x14098ca04: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v16153;

    // 0x14098ca17: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x14098ca3f: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xd5;
    *(uint8_t*)0x7fff001feca6 = 0x31;
    *(uint8_t*)0x7fff001feca5 = 0xef;
    *(uint8_t*)0x7fff001feca4 = 0x16;
    *(uint8_t*)0x7fff001feca3 = 0x78;
    *(uint8_t*)0x7fff001feca2 = 0xb4;
    *(uint8_t*)0x7fff001feca1 = 0x65;
    *(uint64_t*)0x7fff001feca0 = v16220;

    // 0x14098ca88: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xb4;
    *(uint8_t*)0x7fff001fecae = 0x81;
    *(uint8_t*)0x7fff001fecad = 0xdc;
    *(uint8_t*)0x7fff001fecac = 0x15;
    *(uint8_t*)0x7fff001fecab = 0xb6;
    *(uint8_t*)0x7fff001fecaa = 0x51;
    *(uint8_t*)0x7fff001feca9 = 0xf1;
    *(uint64_t*)0x7fff001feca8 = v16307;

    // 0x14098cacc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xc5;
    *(uint8_t*)0x7fff001fecb6 = 0x8f;
    *(uint8_t*)0x7fff001fecb5 = 0xd7;
    *(uint8_t*)0x7fff001fecb4 = 0x38;
    *(uint8_t*)0x7fff001fecb3 = 0x33;
    *(uint8_t*)0x7fff001fecb2 = 0xd2;
    *(uint8_t*)0x7fff001fecb1 = 0xb8;
    *(uint64_t*)0x7fff001fecb0 = v16385;

    // 0x14098cae9: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v16421;

    // 0x14098cbda: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3147fde5847e8f2c;

    // 0x14098cc0f: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v16767;

    // 0x14098cc20: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16626;

    // 0x14098cc68: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x20;
    *(uint8_t*)0x7fff001fed7e = 0x7;
    *(uint8_t*)0x7fff001fed7d = 0x5a;
    *(uint8_t*)0x7fff001fed7c = 0x7a;
    *(uint8_t*)0x7fff001fed7b = 0xce;
    *(uint8_t*)0x7fff001fed7a = 0xf7;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v16883;

    // 0x14098ccce: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17010;

    // 0x14098ccdc: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v17025;

    // 0x14098cd0a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17085;

    // 0x14098cd53: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v17172;

    // 0x14098cd9f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc00bc25658c8a98e;

    // 0x14098cda6: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v17276;

    // 0x14098cde3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xaa;
    *(uint8_t*)0x7fff001fed76 = 0x5;
    *(uint8_t*)0x7fff001fed75 = 0x3b;
    *(uint8_t*)0x7fff001fed74 = 0x55;
    *(uint8_t*)0x7fff001fed73 = 0xd3;
    *(uint8_t*)0x7fff001fed72 = 0x41;
    *(uint8_t*)0x7fff001fed71 = 0x91;
    *(uint64_t*)0x7fff001fed70 = v17351;

    // 0x14098ce62: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v17300;

    // 0x14098ce7b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb4ac88ad9c0c26e9;

    // 0x14098ce81: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v17551;

    // 0x14098cec7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x52bfb35a819b0d98;

    // 0x14098cecd: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v17648;

    // 0x14098cf10: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x107fe840bcb48de5;

    // 0x14098cf16: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17738;

    // 0x14098cf56: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v17811;

    // 0x14098cffd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8befe4f8e0f797df;

    // 0x14098d045: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3309506d0dc10281;

    // 0x14098d088: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed7b260e3ea01bc9;

    // 0x14098d0bd: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v18248;

    // 0x14098d0cb: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0xd3;
    *(uint8_t*)0x7fff001fecce = 0xde;
    *(uint8_t*)0x7fff001feccd = 0xd4;
    *(uint8_t*)0x7fff001feccc = 0xda;
    *(uint8_t*)0x7fff001feccb = 0xb6;
    *(uint8_t*)0x7fff001fecca = 0x45;
    *(uint8_t*)0x7fff001fecc9 = 0x31;
    *(uint64_t*)0x7fff001fecc8 = v18279;

    // 0x14098d0dc: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x40;
    *(uint8_t*)0x7fff001fecc6 = 0xe;
    *(uint8_t*)0x7fff001fecc5 = 0xb4;
    *(uint8_t*)0x7fff001fecc4 = 0xf5;
    *(uint8_t*)0x7fff001fecc3 = 0x9d;
    *(uint8_t*)0x7fff001fecc2 = 0xef;
    *(uint8_t*)0x7fff001fecc1 = 0xd5;
    *(uint64_t*)0x7fff001fecc0 = v18299;

    // 0x14098d0f0: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17389;

    // 0x14098d0fd: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17884;

    // 0x14098d1d7: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v18602;

    // 0x14098d1df: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v18620;

    // 0x14098d1ef: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18596;

    // 0x14098d214: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x7fff001fed3f = t634;
    *(uint8_t*)0x7fff001fed3e = t635;
    *(uint8_t*)0x7fff001fed3d = t636;
    *(uint8_t*)0x7fff001fed3c = t637;
    *(uint8_t*)0x7fff001fed3b = t638;
    *(uint8_t*)0x7fff001fed3a = t639;
    *(uint8_t*)0x7fff001fed39 = t640;
    *(uint64_t*)0x7fff001fed38 = v18688;

    // 0x14098d223: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t641;
    *(uint8_t*)0x7fff001fed96 = t642;
    *(uint8_t*)0x7fff001fed95 = t643;
    *(uint8_t*)0x7fff001fed94 = t644;
    *(uint8_t*)0x7fff001fed93 = t645;
    *(uint8_t*)0x7fff001fed92 = t646;
    *(uint8_t*)0x7fff001fed91 = t647;
    *(uint64_t*)0x7fff001fed90 = v18705;

    // 0x14098d23f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18722;

    // 0x14098d284: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint64_t*)0x7fff001fec38 = v18781;

    // 0x14098d29e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3ef96abf1edcc2ce;

    // 0x14098d2db: mov dword ptr [rcx + rax], edi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14098d2e3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v18886;

    // 0x14098d2f4: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x51;
    *(uint8_t*)0x7fff001fed56 = 0x89;
    *(uint8_t*)0x7fff001fed55 = 0x8d;
    *(uint8_t*)0x7fff001fed54 = 0xdf;
    *(uint8_t*)0x7fff001fed53 = 0xa7;
    *(uint8_t*)0x7fff001fed52 = 0xb9;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v18915;

    // 0x14098d47d: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t648;
    *(uint8_t*)0x7fff001fed5e = t649;
    *(uint8_t*)0x7fff001fed5d = t650;
    *(uint8_t*)0x7fff001fed5c = t651;
    *(uint8_t*)0x7fff001fed5b = t652;
    *(uint8_t*)0x7fff001fed5a = t653;
    *(uint8_t*)0x7fff001fed59 = t654;
    *(uint64_t*)0x7fff001fed58 = v19375;

    // 0x14098d4fe: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v19553;

    // 0x14098d50d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v19574;

    // 0x14098d5d4: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19357;

    // 0x14098d5de: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v19292;

    // 0x14098d652: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = 0xc6;
    *(uint8_t*)0x7fff001fee46 = 0x5f;
    *(uint8_t*)0x7fff001fee45 = 0xb1;
    *(uint8_t*)0x7fff001fee44 = 0x2f;
    *(uint8_t*)0x7fff001fee43 = 0x53;
    *(uint8_t*)0x7fff001fee42 = 0xb1;
    *(uint8_t*)0x7fff001fee41 = 0xfc;
    *(uint64_t*)0x7fff001fee40 = v19948;

    // 0x14098d655: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t655;
    *(uint8_t*)0x7fff001fee4e = t656;
    *(uint8_t*)0x7fff001fee4d = t657;
    *(uint8_t*)0x7fff001fee4c = t658;
    *(uint8_t*)0x7fff001fee4b = t659;
    *(uint8_t*)0x7fff001fee4a = t660;
    *(uint8_t*)0x7fff001fee49 = t661;
    *(uint64_t*)0x7fff001fee48 = v19748;

    // 0x14098d659: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t662;
    *(uint8_t*)0x7fff001fee76 = t663;
    *(uint8_t*)0x7fff001fee75 = t664;
    *(uint8_t*)0x7fff001fee74 = t665;
    *(uint8_t*)0x7fff001fee73 = t666;
    *(uint8_t*)0x7fff001fee72 = t667;
    *(uint8_t*)0x7fff001fee71 = t668;
    *(uint64_t*)0x7fff001fee70 = v19840;

    // 0x14098d65d: mov qword ptr [r15 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t669;
    *(uint8_t*)0x7fff001fee96 = t670;
    *(uint8_t*)0x7fff001fee95 = t671;
    *(uint8_t*)0x7fff001fee94 = t672;
    *(uint8_t*)0x7fff001fee93 = t673;
    *(uint8_t*)0x7fff001fee92 = t674;
    *(uint8_t*)0x7fff001fee91 = t675;
    *(uint64_t*)0x7fff001fee90 = v19893;

    // 0x14098d6d3: mov qword ptr [r15 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t676;
    *(uint8_t*)0x7fff001feece = t677;
    *(uint8_t*)0x7fff001feecd = t678;
    *(uint8_t*)0x7fff001feecc = t679;
    *(uint8_t*)0x7fff001feecb = t680;
    *(uint8_t*)0x7fff001feeca = t681;
    *(uint8_t*)0x7fff001feec9 = t682;
    *(uint64_t*)0x7fff001feec8 = v20122;

    // 0x14098d754: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t683;
    *(uint8_t*)0x7fff001fef2e = t684;
    *(uint8_t*)0x7fff001fef2d = t685;
    *(uint8_t*)0x7fff001fef2c = t686;
    *(uint8_t*)0x7fff001fef2b = t687;
    *(uint8_t*)0x7fff001fef2a = t688;
    *(uint8_t*)0x7fff001fef29 = t689;
    *(uint64_t*)0x7fff001fef28 = v20270;

    // 0x14098d820: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t690;
    *(uint8_t*)0x7fff001fef36 = t691;
    *(uint8_t*)0x7fff001fef35 = t692;
    *(uint8_t*)0x7fff001fef34 = t693;
    *(uint8_t*)0x7fff001fef33 = t694;
    *(uint8_t*)0x7fff001fef32 = t695;
    *(uint8_t*)0x7fff001fef31 = t696;
    *(uint64_t*)0x7fff001fef30 = v20533;

    // 0x14098d843: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t697;
    *(uint8_t*)0x7fff001fef3e = t698;
    *(uint8_t*)0x7fff001fef3d = t699;
    *(uint8_t*)0x7fff001fef3c = t700;
    *(uint8_t*)0x7fff001fef3b = t701;
    *(uint8_t*)0x7fff001fef3a = t702;
    *(uint8_t*)0x7fff001fef39 = t703;
    *(uint64_t*)0x7fff001fef38 = v20566;

    // 0x14098d866: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t704;
    *(uint8_t*)0x7fff001fef46 = t705;
    *(uint8_t*)0x7fff001fef45 = t706;
    *(uint8_t*)0x7fff001fef44 = t707;
    *(uint8_t*)0x7fff001fef43 = t708;
    *(uint8_t*)0x7fff001fef42 = t709;
    *(uint8_t*)0x7fff001fef41 = t710;
    *(uint64_t*)0x7fff001fef40 = v20597;

    // 0x14098d8c2: imul ecx, edx
    *(bytes<0>*)<sym> = t711;

    // 0x14098d8c5: imul r8d, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t712;

    // 0x14098d8cd: add r8d, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x14098d912: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098d915: adc r10d, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x14098d918: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t715;
    *(uint8_t*)0x7fff001fef66 = t716;
    *(uint8_t*)0x7fff001fef65 = t717;
    *(uint8_t*)0x7fff001fef64 = t718;
    *(uint8_t*)0x7fff001fef63 = t719;
    *(uint8_t*)0x7fff001fef62 = t720;
    *(uint8_t*)0x7fff001fef61 = t721;
    *(uint64_t*)0x7fff001fef60 = v20630;

    // 0x14098d94f: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v20862;

    // 0x14098d9dd: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20983;

    // 0x14098d9fa: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v21012;

    // 0x14098da93: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0xe5;
    *(uint8_t*)0x7fff001fefdd = 0xdd;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0x4f;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0x98;
    *(uint64_t*)0x7fff001fefd8 = v21194;

    // 0x14098daf7: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x10;
    *(uint8_t*)0x7fff001fefe6 = 0x30;
    *(uint8_t*)0x7fff001fefe5 = 0xd;
    *(uint8_t*)0x7fff001fefe4 = 0x5e;
    *(uint8_t*)0x7fff001fefe3 = 0xab;
    *(uint8_t*)0x7fff001fefe2 = 0x8d;
    *(uint8_t*)0x7fff001fefe1 = 0xb0;
    *(uint64_t*)0x7fff001fefe0 = v21309;

    // 0x1418ef5b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t729;
    *(uint8_t*)0x7fff001fee36 = t730;
    *(uint8_t*)0x7fff001fee35 = t731;
    *(uint8_t*)0x7fff001fee34 = t732;
    *(uint8_t*)0x7fff001fee33 = t733;
    *(uint8_t*)0x7fff001fee32 = t734;
    *(uint8_t*)0x7fff001fee31 = t735;
    *(uint64_t*)0x7fff001fee30 = v21512;

    // 0x1418ef5c7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t736;
    *(uint8_t*)0x7fff001fee0e = t737;
    *(uint8_t*)0x7fff001fee0d = t738;
    *(uint8_t*)0x7fff001fee0c = t739;
    *(uint8_t*)0x7fff001fee0b = t740;
    *(uint8_t*)0x7fff001fee0a = t741;
    *(uint8_t*)0x7fff001fee09 = t742;
    *(uint64_t*)0x7fff001fee08 = v21539;

    // 0x1418ef5f2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1b4bdbc5ed9b72d;

    // 0x1418ef605: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1b4bdbc5ed9b72e;

    // 0x1418ef60b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21594;

    // 0x1418ef63b: mov r9d, r11d
    *(bytes<0>*)<sym> = t743;

    // 0x1418ef63e: and r9d, 0xffffff00
    *(bytes<0>*)<sym> = t744;

    // 0x1418ef649: or r10d, r9d
    *(bytes<0>*)<sym> = t745;

    // 0x1418ef676: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa86f124948d17a68;

    // 0x1418ef680: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xc6;
    *(uint8_t*)0x7fff001fede6 = 0x5f;
    *(uint8_t*)0x7fff001fede5 = 0xb1;
    *(uint8_t*)0x7fff001fede4 = 0x2f;
    *(uint8_t*)0x7fff001fede3 = 0x53;
    *(uint8_t*)0x7fff001fede2 = 0xb1;
    *(uint8_t*)0x7fff001fede1 = 0xfc;
    *(uint64_t*)0x7fff001fede0 = v21741;

    // 0x1418ef68b: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21754;

    // 0x1418ef69b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t746;
    *(uint8_t*)0x7fff001fedae = t747;
    *(uint8_t*)0x7fff001fedad = t748;
    *(uint8_t*)0x7fff001fedac = t749;
    *(uint8_t*)0x7fff001fedab = t750;
    *(uint8_t*)0x7fff001fedaa = t751;
    *(uint8_t*)0x7fff001feda9 = t752;
    *(uint64_t*)0x7fff001feda8 = v21771;

    // 0x1418ef6a9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v21784;

    // 0x1418ef6be: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t753;
    *(uint8_t*)0x7fff001fedb6 = t754;
    *(uint8_t*)0x7fff001fedb5 = t755;
    *(uint8_t*)0x7fff001fedb4 = t756;
    *(uint8_t*)0x7fff001fedb3 = t757;
    *(uint8_t*)0x7fff001fedb2 = t758;
    *(uint8_t*)0x7fff001fedb1 = t759;
    *(uint64_t*)0x7fff001fedb0 = v21799;

    // 0x1418ef6c9: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t760;
    *(uint8_t*)0x7fff001fed96 = t761;
    *(uint8_t*)0x7fff001fed95 = t762;
    *(uint8_t*)0x7fff001fed94 = t763;
    *(uint8_t*)0x7fff001fed93 = t764;
    *(uint8_t*)0x7fff001fed92 = t765;
    *(uint8_t*)0x7fff001fed91 = t766;
    *(uint64_t*)0x7fff001fed90 = v21812;

    // 0x1418ef6d7: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t767;
    *(uint8_t*)0x7fff001fedee = t768;
    *(uint8_t*)0x7fff001feded = t769;
    *(uint8_t*)0x7fff001fedec = t770;
    *(uint8_t*)0x7fff001fedeb = t771;
    *(uint8_t*)0x7fff001fedea = t772;
    *(uint8_t*)0x7fff001fede9 = t773;
    *(uint64_t*)0x7fff001fede8 = v21825;

    // 0x1418ef6e2: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t774;
    *(uint8_t*)0x7fff001fed9e = t775;
    *(uint8_t*)0x7fff001fed9d = t776;
    *(uint8_t*)0x7fff001fed9c = t777;
    *(uint8_t*)0x7fff001fed9b = t778;
    *(uint8_t*)0x7fff001fed9a = t779;
    *(uint8_t*)0x7fff001fed99 = t780;
    *(uint64_t*)0x7fff001fed98 = v21838;

    // 0x1418ef6f3: mov dword ptr [r14 + rdi], r10d
    *(uint8_t*)0x7fff001feddb = t781;
    *(uint8_t*)0x7fff001fedda = t782;
    *(uint8_t*)0x7fff001fedd9 = t783;
    *(uint32_t*)0x7fff001fedd8 = v21687;

    // 0x1418ef712: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x691e28dd8bfb0e01;

    // 0x1418ef715: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1418ef725: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x691e28dd8bfb0e02;

    // 0x1418ef72b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21920;

    // 0x1418ef73c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x21;
    *(uint8_t*)0x7fff001fee26 = 0xe5;
    *(uint8_t*)0x7fff001fee25 = 0xdd;
    *(uint8_t*)0x7fff001fee24 = 0xfa;
    *(uint8_t*)0x7fff001fee23 = 0x4f;
    *(uint8_t*)0x7fff001fee22 = 0xe0;
    *(uint8_t*)0x7fff001fee21 = 0x98;
    *(uint64_t*)0x7fff001fee20 = v21554;

    // 0x1418ef80b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t784;
    *(uint8_t*)0x7fff001fedc6 = t785;
    *(uint8_t*)0x7fff001fedc5 = t786;
    *(uint8_t*)0x7fff001fedc4 = t787;
    *(uint8_t*)0x7fff001fedc3 = t788;
    *(uint8_t*)0x7fff001fedc2 = t789;
    *(uint8_t*)0x7fff001fedc1 = t790;
    *(uint64_t*)0x7fff001fedc0 = v22063;

    // 0x1418ef852: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t791;
    *(uint8_t*)0x7fff001feda6 = t792;
    *(uint8_t*)0x7fff001feda5 = t793;
    *(uint8_t*)0x7fff001feda4 = t794;
    *(uint8_t*)0x7fff001feda3 = t795;
    *(uint8_t*)0x7fff001feda2 = t796;
    *(uint8_t*)0x7fff001feda1 = t797;
    *(uint64_t*)0x7fff001feda0 = v22261;

    // 0x1418ef879: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22305;

    // 0x1418ef8aa: mov qword ptr [r9 + rax], r15
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0x6;
    *(uint8_t*)0x7fff001feddd = 0x8e;
    *(uint8_t*)0x7fff001feddc = 0x51;
    *(uint8_t*)0x7fff001feddb = 0x82;
    *(uint8_t*)0x7fff001fedda = 0x3c;
    *(uint8_t*)0x7fff001fedd9 = 0x5b;
    *(uint64_t*)0x7fff001fedd8 = v22040;

    // 0x1418ef8c4: cmp r14, rcx
    *(bytes<0>*)<sym> = t798;

    // 0x1418ef8ef: and eax, edi
    *(bytes<0>*)<sym> = t799;

    // 0x1418ef8f1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t800;
    *(uint8_t*)0x7fff001fedfe = t801;
    *(uint8_t*)0x7fff001fedfd = t802;
    *(uint8_t*)0x7fff001fedfc = t803;
    *(uint8_t*)0x7fff001fedfb = t804;
    *(uint8_t*)0x7fff001fedfa = t805;
    *(uint8_t*)0x7fff001fedf9 = t806;
    *(uint64_t*)0x7fff001fedf8 = v22451;

    // 0x1418ef9c4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22698;

    // 0x1418efa06: and eax, edx
    *(bytes<0>*)<sym> = t807;

    // 0x1418efa08: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t808;
    *(uint8_t*)0x7fff001fedf6 = t809;
    *(uint8_t*)0x7fff001fedf5 = t810;
    *(uint8_t*)0x7fff001fedf4 = t811;
    *(uint8_t*)0x7fff001fedf3 = t812;
    *(uint8_t*)0x7fff001fedf2 = t813;
    *(uint8_t*)0x7fff001fedf1 = t814;
    *(uint64_t*)0x7fff001fedf0 = v22787;

    // 0x1418efa1c: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v21739;
```
