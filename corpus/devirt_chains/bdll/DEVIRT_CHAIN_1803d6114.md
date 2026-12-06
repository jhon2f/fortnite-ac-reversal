# Devirtualized pseudocode — chain bdll_1803d6114

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d6114` |
| seed | `0xffcfb18b58fc053c` |
| insns_emulated | `4000` |
| expected_insns | `8121` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180423303` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3477 |
| raw mem_writes | 2746 |
| stmts after lifting | 6223 |
| constant-only writes before fold | 4777 |
| constant-only writes after fold  | 4777 |
| byte-stores coalesced | 358 |
| stmts killed by DCE | 3457 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfc04220
   rdx = 0xb6ecb1d77274aa49
   r12 = 0x0
   r13 = 0xf2122bcfc9f3d12f
   rsp = 0x7fff001fea40
   rip = 0x180423306
```

## CSE common sub-expressions

```
    t1 = (v2841 * v2831)
    t2 = (v2983 * v2831)
    t3 = (v2985 + v2821)
    t4 = (v2989 + 0xfffffffffffffc10)
    t5 = (v3005 - v2873)
    t6 = (v3021 + v3013)
    t7 = (v3057 + v2873)
    t8 = (v3065 + v3053)
    t9 = zext<?>(v3085)
   t10 = zext<?>(v3088)
   t11 = zext<?>(v3118)
   t12 = zext<?>(v3125)
   t13 = zext<?>(v3135)
   t14 = zext<?>(v3144)
   t15 = (v3154 >> 0x1a)
   t16 = zext<?>(v3174)
   t17 = zext<?>(v3190)
   t18 = concat(0x0, (((~(v3245) & ~(v3249)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3253)
   t20 = zext<?>(v3266)
   t21 = concat(0x0, (((~(v3283) & ~(v3287)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3518)
   t23 = zext<?>(v3527)
   t24 = (v3528 << 0x1a)
   t25 = (v3152 | v3538)
   t26 = zext<?>(v3552)
   t27 = (v3083 >> 0x34)
   t28 = concat(0x0, (((~(v3594) & ~(v3598)) == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, ((v3614 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3618)
   t31 = zext<?>(v3626)
   t32 = zext<?>(v3642)
   t33 = concat(0x0, (((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3647)
   t35 = concat(0x0, ((((~(v3283) & ~(v3287)) == 1) ? 0x1 : 0x0) | (((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0)))
   t36 = zext<?>(v3664)
   t37 = zext<?>(v3667)
   t38 = (v3668 << 0x34)
   t39 = (v3545 & v3683)
   t40 = (v3685 | v3676)
   t41 = (v3712 - v3692)
   t42 = zext<?>(v19633)
   t43 = zext<?>(v19644)
   t44 = concat(0x0, ((v19661 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v19671)
   t46 = zext<?>(v19680)
   t47 = (v19689 << 0x1a)
   t48 = (v19645 | v19691)
   t49 = concat(0x0, ((v19717 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v19721)
   t51 = zext<?>(v19729)
   t52 = concat(0x0, ((v19744 == 0) ? 0x1 : 0x0))
   t53 = zext<?>(v19748)
   t54 = zext<?>(v19758)
   t55 = zext<?>(v19767)
   t56 = (v19768 << 0x34)
   t57 = (v19698 & v19783)
   t58 = (v19785 - v19792)
   t59 = (v19794 + v19776)
   t60 = zext<?>(v20149)
   t61 = zext<?>(v20152)
   t62 = (v20160 >> 0x1a)
   t63 = zext<?>(v20169)
   t64 = zext<?>(v20174)
   t65 = zext<?>(v20182)
   t66 = zext<?>(v20187)
   t67 = concat(0x0, ((v20208 == 0) ? 0x1 : 0x0))
   t68 = concat(0x0, (((~(v20221) & ~(v20225)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v20229)
   t70 = zext<?>(v20238)
   t71 = zext<?>(v20249)
   t72 = zext<?>(v20258)
   t73 = (v20259 << 0x1a)
   t74 = zext<?>(v20276)
   t75 = (v20277 | v20269)
   t76 = zext<?>(v20293)
   t77 = zext<?>(v20301)
   t78 = concat(0x0, ((v20323 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v20327)
   t80 = concat(0x0, ((v20346 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v20354)
   t82 = zext<?>(v20362)
   t83 = zext<?>(v20371)
   t84 = concat(0x0, ((v20392 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v20396)
   t86 = concat(0x0, (((~(v20413) & ~(v20417)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v20421)
   t88 = zext<?>(v20429)
   t89 = (v20430 << 0x34)
   t90 = (v20284 & v20445)
   t91 = (v20447 | v20438)
   t92 = zext<?>(v20549)
   t93 = zext<?>(v20552)
   t94 = zext<?>(v20572)
   t95 = zext<?>(v20575)
   t96 = (v20576 << 0x1a)
   t97 = (v20553 | v20586)
   t98 = zext<?>(v20600)
   t99 = zext<?>(v20620)
  t100 = concat(extract<63:16>(v20621), (extract<15:0>(v20618) + zext<?>(v20612)))
  t101 = zext<?>(v20632)
  t102 = (v20633 << 0x34)
  t103 = (v20593 & v20445)
  t104 = (v20642 | v20635)
  t105 = zext<?>(v20667)
  t106 = zext<?>(v20670)
  t107 = zext<?>(v20688)
  t108 = (v20689 << 0x1a)
  t109 = (v20671 | v20699)
  t110 = zext<?>(v20713)
  t111 = concat(extract<63:16>(v20618), (extract<15:0>(v20618) + zext<?>(v20723)))
  t112 = zext<?>(v20932)
  t113 = (v20933 << 0x34)
  t114 = (v20706 & v20942)
  t115 = (v20944 - v20951)
  t116 = (v20953 + v20935)
  t117 = (v21260 ^ v21256)
  t118 = (v21262 * v21256)
  t119 = (v21273 >> 0x36)
  t120 = (v21284 >> 0x3c)
  t121 = (v21277 >> (zext<64>(extract<7:0>(v21286)) & 0x3f))
  t122 = (v21302 ^ v21300)
  t123 = (v21304 * v21300)
  t124 = (v21315 >> 0x36)
  t125 = (v21326 >> 0x3c)
  t126 = (v21319 >> (zext<64>(extract<7:0>(v21328)) & 0x3f))
  t127 = (v21344 ^ v21342)
  t128 = (v21346 * v21342)
  t129 = (v21357 >> 0x36)
  t130 = (v21368 >> 0x3c)
  t131 = (v21361 >> (zext<64>(extract<7:0>(v21370)) & 0x3f))
  t132 = (v21293 ^ v21269)
  t133 = (v21402 * v21409)
  t134 = (v21335 ^ v21311)
  t135 = (v21415 * v21300)
  t136 = (v21422 ^ v21411)
  t137 = (v21433 ^ v21426)
  t138 = (v21377 ^ v21353)
  t139 = (v21453 * v21342)
  t140 = (v21460 ^ v21411)
  t141 = (v21471 ^ v21464)
  t142 = (v21473 | v21435)
  t143 = concat(0x0, ((v21520 == 1) ? 0x1 : 0x0))
  t144 = (v21533 ^ v21531)
  t145 = (v21535 * v21531)
  t146 = (v21546 >> 0x36)
  t147 = (v21557 >> 0x3c)
  t148 = (v21550 >> (zext<64>(extract<7:0>(v21559)) & 0x3f))
  t149 = (v21566 ^ v21542)
  t150 = (v21573 * v21531)
  t151 = (v21580 ^ v21411)
  t152 = (v21591 ^ v21584)
  t153 = concat(0x0, ((v21605 == 1) ? 0x1 : 0x0))
  t154 = (v21258 ^ v21620)
  t155 = (v21622 * v21620)
  t156 = (v21633 >> 0x36)
  t157 = (v21644 >> 0x3c)
  t158 = (v21637 >> (zext<64>(extract<7:0>(v21648)) & 0x3f))
  t159 = (v21719 ^ v21717)
  t160 = (v21721 * v21717)
  t161 = (v21732 >> 0x14)
  t162 = (v21745 >> 0x3c)
  t163 = (v21738 >> (zext<64>(extract<7:0>(v21747)) & 0x3f))
  t164 = (v21763 ^ v21761)
  t165 = (v21765 * v21761)
  t166 = (v21776 >> 0x14)
  t167 = (v21789 >> 0x3c)
  t168 = (v21782 >> (zext<64>(extract<7:0>(v21791)) & 0x3f))
  t169 = zext<?>(v21805)
  t170 = (v21655 ^ v21646)
  t171 = (v21824 * v21831)
  t172 = (v21833 ^ v21411)
  t173 = (v21865 + v21857)
  t174 = (v21867 * v21806)
  t175 = (v21754 ^ v21728)
  t176 = (v21898 * v21717)
  t177 = (v21798 ^ v21772)
  t178 = (v21909 * v21761)
  t179 = (v21946 - v21879)
  t180 = (v21916 ^ v21905)
  t181 = concat(0x0, ((v21993 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v21997)
  t183 = (v22002 ^ v22000)
  t184 = (v22004 * v22000)
  t185 = (v22015 >> 0x14)
  t186 = (v22026 >> 0x3c)
  t187 = (v22019 >> (zext<64>(extract<7:0>(v22028)) & 0x3f))
  t188 = (v22035 ^ v22011)
  t189 = (v22042 * v22000)
  t190 = zext<?>(v22053)
  t191 = (v22049 ^ v21905)
  t192 = concat(0x0, ((v22101 == 1) ? 0x1 : 0x0))
  t193 = (v22114 ^ v22112)
  t194 = (v22127 * v22112)
  t195 = (v22138 >> 0x14)
  t196 = (v22151 >> 0x3c)
  t197 = (v22144 >> (zext<64>(extract<7:0>(v22153)) & 0x3f))
  t198 = (v22160 ^ v22134)
  t199 = (v22167 * v22112)
  t200 = (v22174 ^ v21905)
  t201 = concat(0x0, ((v22200 == 1) ? 0x1 : 0x0))
  t202 = (v22217 ^ v22215)
  t203 = (v22219 * v22215)
  t204 = (v22230 >> 0x14)
  t205 = (v22241 >> 0x3c)
  t206 = (v22234 >> (zext<64>(extract<7:0>(v22243)) & 0x3f))
  t207 = (v22303 ^ v22299)
  t208 = (v22305 * v22299)
  t209 = (v22335 >> 0x20)
  t210 = (v22346 >> 0x3c)
  t211 = (v22339 >> (zext<64>(extract<7:0>(v22348)) & 0x3f))
  t212 = (v22301 ^ v22362)
  t213 = (v22364 * v22362)
  t214 = (v22375 >> 0x20)
  t215 = (v22410 >> 0x3c)
  t216 = (v22379 >> (zext<64>(extract<7:0>(v22412)) & 0x3f))
  t217 = zext<?>(v22428)
  t218 = zext<?>(v22436)
  t219 = (v22455 ^ v22226)
  t220 = (v22457 * v22464)
  t221 = (v22466 ^ v21905)
  t222 = (v22470 - v22488)
  t223 = (v22490 - v22498)
  t224 = (v22508 + v22500)
  t225 = (v22510 * v22437)
  t226 = (v22551 - v22488)
  t227 = (v22562 - v22498)
  t228 = (v22570 - v22558)
  t229 = (v22588 + v22580)
  t230 = (v22578 + v22558)
  t231 = (v22602 + v22488)
  t232 = (v22631 - v22623)
  t233 = (v22355 ^ v22312)
  t234 = (v22641 * v22648)
  t235 = (v22419 ^ v22371)
  t236 = (v22654 * v22661)
  t237 = (v22650 ^ v22663)
  t238 = concat(0x0, ((v22693 == 1) ? 0x1 : 0x0))
  t239 = (v22712 ^ v22708)
  t240 = (v22714 * v22708)
  t241 = (v22725 >> 0x20)
  t242 = (v22736 >> 0x3c)
  t243 = (v22729 >> (zext<64>(extract<7:0>(v22738)) & 0x3f))
  t244 = (v22745 ^ v22721)
  t245 = (v22752 * v22708)
  t246 = (v22759 ^ v22663)
  t247 = concat(0x0, ((v22778 == 1) ? 0x1 : 0x0))
  t248 = (v22782 ^ v22780)
  t249 = (v22790 * v22780)
  t250 = (v22801 >> 0x20)
  t251 = (v22812 >> 0x3c)
  t252 = (v22805 >> (zext<64>(extract<7:0>(v22814)) & 0x3f))
  t253 = (v22821 ^ v22797)
  t254 = (v22828 * v22780)
  t255 = zext<?>(v22839)
  t256 = concat(extract<63:8>(v22840), (((v22693 == 1) ? 0x1 : 0x0) & ((v22778 == 1) ? 0x1 : 0x0)))
  t257 = concat(extract<63:8>(v22840), ((((v22693 == 1) ? 0x1 : 0x0) & ((v22778 == 1) ? 0x1 : 0x0)) & 0x1))
  t258 = (v22835 ^ v22663)
  t259 = concat(0x0, ((v22878 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v22882)
  t261 = (v22894 ^ v22892)
  t262 = (v22896 * v22892)
  t263 = (v22907 >> 0x20)
  t264 = zext<?>(v22919)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2247)
  t322 = extract<55:48>(v2247)
  t323 = extract<47:40>(v2247)
  t324 = extract<39:32>(v2247)
  t325 = extract<31:24>(v2247)
  t326 = extract<23:16>(v2247)
  t327 = extract<15:8>(v2247)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2831)
  t350 = extract<55:48>(v2831)
  t351 = extract<47:40>(v2831)
  t352 = extract<39:32>(v2831)
  t353 = extract<31:24>(v2831)
  t354 = extract<23:16>(v2831)
  t355 = extract<15:8>(v2831)
  t356 = extract<31:0>(v3083)
  t357 = (v3085 & 0x3ffffff)
  t358 = extract<31:24>(v3088)
  t359 = extract<23:16>(v3088)
  t360 = extract<15:8>(v3088)
  t361 = extract<31:0>(v2934)
  t362 = (v3118 & 0x3ffffff)
  t363 = (v3118 + 0x3ffffb0)
  t364 = (v3135 & 0x3ffffff)
  t365 = extract<63:56>(v2934)
  t366 = extract<55:48>(v2934)
  t367 = extract<47:40>(v2934)
  t368 = extract<39:32>(v2934)
  t369 = extract<31:24>(v2934)
  t370 = extract<23:16>(v2934)
  t371 = extract<15:8>(v2934)
  t372 = extract<31:0>(v3167)
  t373 = extract<63:56>(v3167)
  t374 = extract<55:48>(v3167)
  t375 = extract<47:40>(v3167)
  t376 = extract<39:32>(v3167)
  t377 = extract<31:24>(v3167)
  t378 = extract<23:16>(v3167)
  t379 = extract<15:8>(v3167)
  t380 = (v3174 & 0x3ffffff)
  t381 = extract<31:24>(v3190)
  t382 = extract<23:16>(v3190)
  t383 = extract<15:8>(v3190)
  t384 = -(v3125)
  t385 = extract<31:0>((v3251 + v3177))
  t386 = (v3253 & 0x3ffffff)
  t387 = (v3125 - v3144)
  t388 = extract<63:56>(v3304)
  t389 = extract<55:48>(v3304)
  t390 = extract<47:40>(v3304)
  t391 = extract<39:32>(v3304)
  t392 = extract<31:24>(v3304)
  t393 = extract<23:16>(v3304)
  t394 = extract<15:8>(v3304)
  t395 = extract<63:56>(v3317)
  t396 = extract<55:48>(v3317)
  t397 = extract<47:40>(v3317)
  t398 = extract<39:32>(v3317)
  t399 = extract<31:24>(v3317)
  t400 = extract<23:16>(v3317)
  t401 = extract<15:8>(v3317)
  t402 = extract<63:56>(v3395)
  t403 = extract<55:48>(v3395)
  t404 = extract<47:40>(v3395)
  t405 = extract<39:32>(v3395)
  t406 = extract<31:24>(v3395)
  t407 = extract<23:16>(v3395)
  t408 = extract<15:8>(v3395)
  t409 = extract<63:56>(v3408)
  t410 = extract<55:48>(v3408)
  t411 = extract<47:40>(v3408)
  t412 = extract<39:32>(v3408)
  t413 = extract<31:24>(v3408)
  t414 = extract<23:16>(v3408)
  t415 = extract<15:8>(v3408)
  t416 = extract<63:56>(v3434)
  t417 = extract<55:48>(v3434)
  t418 = extract<47:40>(v3434)
  t419 = extract<39:32>(v3434)
  t420 = extract<31:24>(v3434)
  t421 = extract<23:16>(v3434)
  t422 = extract<15:8>(v3434)
  t423 = extract<63:56>(v3447)
  t424 = extract<55:48>(v3447)
  t425 = extract<47:40>(v3447)
  t426 = extract<39:32>(v3447)
  t427 = extract<31:24>(v3447)
  t428 = extract<23:16>(v3447)
  t429 = extract<15:8>(v3447)
  t430 = (v3253 + extract<31:0>(v3289))
  t431 = (v3518 + 0x3ffffff)
  t432 = (v3527 & 0x3ffffff)
  t433 = extract<63:56>(v3560)
  t434 = extract<55:48>(v3560)
  t435 = extract<47:40>(v3560)
  t436 = extract<39:32>(v3560)
  t437 = extract<31:24>(v3560)
  t438 = extract<23:16>(v3560)
  t439 = extract<15:8>(v3560)
  t440 = -(v3266)
  t441 = (extract<31:0>(v3616) & extract<31:0>(v3251))
  t442 = (v3618 | extract<31:0>(v3600))
  t443 = (v3266 - v3552)
  t444 = extract<31:0>((0xfff + v3560))
  t445 = (v3642 + v3626)
  t446 = ((((~(v3283) & ~(v3287)) == 1) ? 0x1 : 0x0) | (((~(v3636) & ~(v3640)) == 1) ? 0x1 : 0x0))
  t447 = zext<?>(v3663)
  t448 = (v3647 + v3664)
  t449 = extract<63:56>(v3692)
  t450 = extract<55:48>(v3692)
  t451 = extract<47:40>(v3692)
  t452 = extract<39:32>(v3692)
  t453 = extract<31:24>(v3692)
  t454 = extract<23:16>(v3692)
  t455 = extract<15:8>(v3692)
  t456 = extract<63:56>(v3722)
  t457 = extract<55:48>(v3722)
  t458 = extract<47:40>(v3722)
  t459 = extract<39:32>(v3722)
  t460 = extract<31:24>(v3722)
  t461 = extract<23:16>(v3722)
  t462 = extract<15:8>(v3722)
  t463 = (extract<31:0>(v19631) + 0x3ffffb0)
  t464 = (v19633 & 0x3ffffff)
  t465 = (v19644 - 0x3ffffb0)
  t466 = (extract<31:0>(v19669) + extract<31:0>(v19667))
  t467 = (0x3ffffff + v19671)
  t468 = (v19671 & 0x3ffffff)
  t469 = (extract<31:0>(v19719) & extract<31:0>(v19667))
  t470 = ~(v19680)
  t471 = (v19729 & 0x3ffffff)
  t472 = (extract<31:0>(v19746) | v19721)
  t473 = (v19748 + extract<31:0>(v19756))
  t474 = (v19758 + 0xfff)
  t475 = extract<31:0>(v20147)
  t476 = (v20149 & 0x3ffffff)
  t477 = extract<31:0>(v20162)
  t478 = (v20169 | 0x3ff)
  t479 = extract<31:0>((0xffffffffffffffff + v20147))
  t480 = (v20182 & 0x3ffffff)
  t481 = (v20187 - 0x3ffffff)
  t482 = (v20152 - v20187)
  t483 = (extract<31:0>(v20162) + extract<31:0>(v20210))
  t484 = (0x3ff + v20229)
  t485 = (v20238 - v20174)
  t486 = (v20249 - extract<31:0>(v20227))
  t487 = (extract<31:0>(v20185) & 0x3ffffff)
  t488 = (v20238 & 0x3ffffff)
  t489 = (v20258 & 0x3ffffff)
  t490 = (v20229 & 0x3ffffff)
  t491 = (extract<31:0>(v20325) & extract<31:0>(v20210))
  t492 = (v20293 - 0x3ff)
  t493 = (extract<31:0>(v20352) | v20327)
  t494 = (v20174 + extract<31:0>(v20227))
  t495 = -(v20362)
  t496 = (v20371 & 0x3fffc01)
  t497 = (extract<31:0>(v20394) & extract<31:0>(v20227))
  t498 = (v20301 - v20293)
  t499 = (extract<31:0>(v20419) | v20396)
  t500 = (v20354 - v20421)
  t501 = extract<63:56>(v20454)
  t502 = extract<55:48>(v20454)
  t503 = extract<47:40>(v20454)
  t504 = extract<39:32>(v20454)
  t505 = extract<31:24>(v20454)
  t506 = extract<23:16>(v20454)
  t507 = extract<15:8>(v20454)
  t508 = extract<31:0>((0x10f0 + v20547))
  t509 = (v20549 & 0x3ffffff)
  t510 = (v20552 - v3088)
  t511 = extract<31:0>(v20570)
  t512 = (v20572 + zext<?>(v20564))
  t513 = (v20575 & 0x3ffffff)
  t514 = (v20600 - v3190)
  t515 = extract<31:0>(v20618)
  t516 = (extract<15:0>(v20618) + zext<?>(v20612))
  t517 = zext<?>(v20631)
  t518 = extract<63:56>(v20649)
  t519 = extract<55:48>(v20649)
  t520 = extract<47:40>(v20649)
  t521 = extract<39:32>(v20649)
  t522 = extract<31:24>(v20649)
  t523 = extract<23:16>(v20649)
  t524 = extract<15:8>(v20649)
  t525 = extract<31:0>((0x1028 + v20547))
  t526 = (v20667 & 0x3ffffff)
  t527 = (v20670 - v3088)
  t528 = (extract<31:0>(v20686) + zext<?>(v20680))
  t529 = (v20688 & 0x3ffffff)
  t530 = (v20713 - v3190)
  t531 = extract<63:56>(v20618)
  t532 = extract<55:48>(v20618)
  t533 = extract<47:40>(v20618)
  t534 = extract<39:32>(v20618)
  t535 = extract<31:24>(v20618)
  t536 = extract<23:16>(v20618)
  t537 = extract<15:8>((extract<15:0>(v20618) + zext<?>(v20723)))
  t538 = (extract<15:0>(v20618) + zext<?>(v20723))
  t539 = zext<?>(v20931)
  t540 = extract<63:56>(v21435)
  t541 = extract<55:48>(v21435)
  t542 = extract<47:40>(v21435)
  t543 = extract<39:32>(v21435)
  t544 = extract<31:24>(v21435)
  t545 = extract<23:16>(v21435)
  t546 = extract<15:8>(v21435)
  t547 = extract<63:56>(v21473)
  t548 = extract<55:48>(v21473)
  t549 = extract<47:40>(v21473)
  t550 = extract<39:32>(v21473)
  t551 = extract<31:24>(v21473)
  t552 = extract<23:16>(v21473)
  t553 = extract<15:8>(v21473)
  t554 = extract<31:0>(v21522)
  t555 = extract<63:56>(v21600)
  t556 = extract<55:48>(v21600)
  t557 = extract<47:40>(v21600)
  t558 = extract<39:32>(v21600)
  t559 = extract<31:24>(v21600)
  t560 = extract<23:16>(v21600)
  t561 = extract<15:8>(v21600)
  t562 = extract<63:56>(v21681)
  t563 = extract<55:48>(v21681)
  t564 = extract<47:40>(v21681)
  t565 = extract<39:32>(v21681)
  t566 = extract<31:24>(v21681)
  t567 = extract<23:16>(v21681)
  t568 = extract<15:8>(v21681)
  t569 = extract<63:56>(v21694)
  t570 = extract<55:48>(v21694)
  t571 = extract<47:40>(v21694)
  t572 = extract<39:32>(v21694)
  t573 = extract<31:24>(v21694)
  t574 = extract<23:16>(v21694)
  t575 = extract<15:8>(v21694)
  t576 = (extract<31:0>(v21618) & extract<31:0>(v21522))
  t577 = extract<63:56>(v21806)
  t578 = extract<55:48>(v21806)
  t579 = extract<47:40>(v21806)
  t580 = extract<39:32>(v21806)
  t581 = extract<31:24>(v21805)
  t582 = extract<23:16>(v21805)
  t583 = extract<15:8>(v21805)
  t584 = extract<63:56>(v21837)
  t585 = extract<55:48>(v21837)
  t586 = extract<47:40>(v21837)
  t587 = extract<39:32>(v21837)
  t588 = extract<31:24>(v21837)
  t589 = extract<23:16>(v21837)
  t590 = extract<15:8>(v21837)
  t591 = extract<63:56>(v21879)
  t592 = extract<55:48>(v21879)
  t593 = extract<47:40>(v21879)
  t594 = extract<39:32>(v21879)
  t595 = extract<31:24>(v21879)
  t596 = extract<23:16>(v21879)
  t597 = extract<15:8>(v21879)
  t598 = extract<63:56>(v21956)
  t599 = extract<55:48>(v21956)
  t600 = extract<47:40>(v21956)
  t601 = extract<39:32>(v21956)
  t602 = extract<31:24>(v21956)
  t603 = extract<23:16>(v21956)
  t604 = extract<15:8>(v21956)
  t605 = (v21971 - v21978)
  t606 = extract<31:0>(v21995)
  t607 = (v21997 & 0x1)
  t608 = extract<31:24>(v22053)
  t609 = extract<23:16>(v22053)
  t610 = extract<15:8>(v22053)
  t611 = extract<63:56>(v21905)
  t612 = extract<55:48>(v21905)
  t613 = extract<47:40>(v21905)
  t614 = extract<39:32>(v21905)
  t615 = extract<31:24>(v21905)
  t616 = extract<23:16>(v21905)
  t617 = extract<15:8>(v21905)
  t618 = (v22079 - v22086)
  t619 = extract<31:0>(v22103)
  t620 = extract<63:56>(v21715)
  t621 = extract<55:48>(v21715)
  t622 = extract<47:40>(v21715)
  t623 = extract<39:32>(v21715)
  t624 = extract<31:24>(v21715)
  t625 = extract<23:16>(v21715)
  t626 = extract<15:8>(v21715)
  t627 = (v22178 - v22185)
  t628 = (extract<31:0>(v22426) & extract<31:0>(v22103))
  t629 = (v22428 & v22053)
  t630 = extract<63:56>(v22437)
  t631 = extract<55:48>(v22437)
  t632 = extract<47:40>(v22437)
  t633 = extract<39:32>(v22437)
  t634 = extract<31:24>(v22436)
  t635 = extract<23:16>(v22436)
  t636 = extract<15:8>(v22436)
  t637 = extract<63:56>(v22470)
  t638 = extract<55:48>(v22470)
  t639 = extract<47:40>(v22470)
  t640 = extract<39:32>(v22470)
  t641 = extract<31:24>(v22470)
  t642 = extract<23:16>(v22470)
  t643 = extract<15:8>(v22470)
  t644 = extract<63:56>(v22602)
  t645 = extract<55:48>(v22602)
  t646 = extract<47:40>(v22602)
  t647 = extract<39:32>(v22602)
  t648 = extract<31:24>(v22602)
  t649 = extract<23:16>(v22602)
  t650 = extract<15:8>(v22602)
  t651 = (v22671 - v22678)
  t652 = (v22763 - v22770)
  t653 = ((v22778 == 1) ? 0x1 : 0x0)
  t654 = extract<31:0>(v22695)
  t655 = (v22856 - v22863)
  t656 = extract<31:0>(v22880)
  t657 = ((v22878 == 1) ? 0x1 : 0x0)
  t658 = ((((v22693 == 1) ? 0x1 : 0x0) & ((v22778 == 1) ? 0x1 : 0x0)) & 0x1)
  t659 = zext<?>(v22918)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181077129: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18041f888: mov rbp, rsp
    rbp = v2809;

    // 0x18041f88b: sub rsp, 0x3f0
    rsp = 0x7fff001fea40;

    // 0x18041f892: mov r14, qword ptr [r12 + 0x80]
    r14 = v2049;

    // 0x18041f89a: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18041f8ba: imul rax, r14
    rax = t1;

    // 0x18041f8c5: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x18041f914: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x18041f956: imul rdi, r14
    rdi = t2;

    // 0x18041f95a: add rdi, rbp
    rdi = t3;

    // 0x18041f95d: add rdi, -0x3f0
    rdi = t4;

    // 0x18041f964: add rsi, rdi
    rsi = v2997;

    // 0x18041f967: sub rsi, rdx
    rsi = t5;

    // 0x18041f974: add rdi, rsi
    rdi = t6;

    // 0x18041f987: imul rdi, rsi
    rdi = v3023;

    // 0x18041f98b: add rax, rcx
    rax = v2843;

    // 0x18041f98e: add rax, rdx
    rax = t7;

    // 0x18041f991: add rax, rdi
    rax = t8;

    // 0x18041f999: mov r14, r8
    r14 = v2934;

    // 0x18041f99c: mov ecx, r14d
    rcx = t9;

    // 0x18041f99f: and ecx, esi
    rcx = t10;

    // 0x18041f9b9: lea edi, [rdx + r8]
    rdi = t11;

    // 0x18041f9bd: mov r11, rdx
    r11 = v3105;

    // 0x18041f9c0: mov r9d, edi
    r9 = t11;

    // 0x18041f9c3: and r9d, esi
    r9 = t12;

    // 0x18041f9cb: add edi, edx
    rdi = t13;

    // 0x18041f9cd: and edi, esi
    rdi = t14;

    // 0x18041f9cf: mov r13, rdi
    r13 = v3145;

    // 0x18041f9d2: mov rdi, r8
    rdi = v2934;

    // 0x18041f9dc: shr rdi, 0x1a
    rdi = t15;

    // 0x18041f9e0: mov edx, edi
    rdx = t16;

    // 0x18041f9e2: mov r10, rdi
    r10 = v3167;

    // 0x18041f9ec: and edx, esi
    rdx = t17;

    // 0x18041f9f4: mov r8, r11
    r8 = v3121;

    // 0x18041fa12: seta dl
    rdx = t18;

    // 0x18041fa15: lea ebx, [rdx + r10]
    rbx = t19;

    // 0x18041fa19: add r8d, ebx
    r8 = t19;

    // 0x18041fa1c: mov esi, r8d
    rsi = t19;

    // 0x18041fa1f: and esi, r15d
    rsi = t20;

    // 0x18041fa27: seta cl
    rcx = t21;

    // 0x18041fa2a: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x18041fa35: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x18041fa41: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x18041fa4d: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18041fa89: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x18041fa95: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x18041faa4: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18041fab3: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x18041fac2: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x18041faef: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x18041fafe: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2755;

    // 0x18041fb17: movdqu xmm0, xmmword ptr [r9 + rax]
    zmm0 = 0x0;

    // 0x18041fb23: add r8d, ecx
    r8 = t22;

    // 0x18041fb26: add r8d, r9d
    r8 = t23;

    // 0x18041fb29: mov eax, r8d
    rax = t23;

    // 0x18041fb2c: shl r8, 0x1a
    r8 = t24;

    // 0x18041fb30: or r13, r8
    r13 = t25;

    // 0x18041fb33: and eax, r9d
    rax = t26;

    // 0x18041fb36: shr r14, 0x34
    r14 = t27;

    // 0x18041fb47: seta r9b
    r9 = t28;

    // 0x18041fb53: sete dil
    rdi = t29;

    // 0x18041fb57: and edi, edx
    rdi = t30;

    // 0x18041fb59: or edi, r9d
    rdi = t31;

    // 0x18041fb5e: lea eax, [r14 + r11 + 0xfff]
    rax = t32;

    // 0x18041fb66: seta dl
    rdx = t33;

    // 0x18041fb69: add eax, edi
    rax = t34;

    // 0x18041fb6b: or cl, dl
    rcx = t35;

    // 0x18041fb6d: movzx ecx, cl
    rcx = t36;

    // 0x18041fb70: add eax, ecx
    rax = t37;

    // 0x18041fb72: shl rax, 0x34
    rax = t38;

    // 0x18041fb80: and r13, rcx
    r13 = t39;

    // 0x18041fb83: or r13, rax
    r13 = t40;

    // 0x18041fb8d: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x18041fb99: sub rax, r13
    rax = t41;

    // 0x18041fb9c: imul rax, qword ptr [rbp - 0xa0]
    rax = v3714;

    // 0x18041fbc5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3382;

    // 0x18041fbd9: mov rdi, rdx
    rdi = v3755;

    // 0x18041fbf5: mov rbx, rsi
    rbx = v3766;

    // 0x18041fc0e: mov r15, rdi
    r15 = v3788;

    // 0x18041fc5a: mov r9, qword ptr [rbp - 0x98]
    r9 = v2858;

    // 0x18041fc72: mov rdx, r8
    rdx = v3847;

    // 0x18041fd22: mov rax, qword ptr [rbp - 0x20]
    rax = v3922;

    // 0x18041fd34: mov r13, qword ptr [rbp - 0x48]
    r13 = v3810;

    // 0x18041fd64: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3947;

    // 0x18041fe34: mov r10, r9
    r10 = v4706;

    // 0x18041fe37: xor r10, rdi
    r10 = v4713;

    // 0x18041fe3e: mov rax, r10
    rax = v4724;

    // 0x18041fe45: mov r12, qword ptr [rbp - 0x98]
    r12 = v2858;

    // 0x18041fe57: mov rsi, r10
    rsi = v4724;

    // 0x18041fe76: mov r10, r9
    r10 = v4706;

    // 0x18041fe79: xor r10, rdi
    r10 = v4787;

    // 0x18041fe80: mov rax, r10
    rax = v4798;

    // 0x18041fe87: mov r11, r10
    r11 = v4798;

    // 0x18041feb6: mov r11, r9
    r11 = v4706;

    // 0x18041feb9: xor r11, rdi
    r11 = v4858;

    // 0x18041fec0: mov rax, r11
    rax = v4869;

    // 0x18041fec7: mov rbx, r11
    rbx = v4869;

    // 0x18041fefd: xor r9, r10
    r9 = v4940;

    // 0x18041ff04: mov rax, r9
    rax = v4949;

    // 0x18041ff0b: mov r11, r9
    r11 = v4949;

    // 0x18041ff49: mov r8, qword ptr [rbp - 0x90]
    r8 = v3788;

    // 0x18041ff56: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3382;

    // 0x18041ffab: mov r9, r12
    r9 = v4737;

    // 0x18041ffb7: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3979;

    // 0x18041ffe1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3847;

    // 0x180420001: mov r10, rsi
    r10 = v5280;

    // 0x180420011: mov r11, r8
    r11 = v5055;

    // 0x180420017: mov r8, r15
    r8 = v5066;

    // 0x180420071: mov r12, r8
    r12 = v5360;

    // 0x180420078: mov rdx, r10
    rdx = v5329;

    // 0x18042007b: mov rcx, r10
    rcx = v5329;

    // 0x180420089: mov r10, r11
    r10 = v5351;

    // 0x180420090: mov rcx, r12
    rcx = v5502;

    // 0x1804200b6: mov r9, r8
    r9 = v5360;

    // 0x1804200bd: mov rcx, rdx
    rcx = v5509;

    // 0x1804200cb: mov rcx, r11
    rcx = v5351;

    // 0x18042011f: mov r9, qword ptr [rbp - 0x118]
    r9 = v5402;

    // 0x180420212: mov r8, rdi
    r8 = v6134;

    // 0x180420215: xor r8, rax
    r8 = v6141;

    // 0x18042021c: mov rsi, r8
    rsi = v6152;

    // 0x180420229: mov rcx, r8
    rcx = v6152;

    // 0x18042023d: mov r10, rdi
    r10 = v6134;

    // 0x180420240: xor r10, rcx
    r10 = v6185;

    // 0x180420247: mov rbx, r10
    rbx = v6196;

    // 0x180420250: mov rcx, r10
    rcx = v6196;

    // 0x180420264: mov rdx, rdi
    rdx = v6134;

    // 0x180420267: xor rdx, r15
    rdx = v6227;

    // 0x18042026e: mov rax, rdx
    rax = v6238;

    // 0x18042027d: mov rcx, rdx
    rcx = v6238;

    // 0x180420291: xor rdi, r11
    rdi = v6283;

    // 0x180420298: mov r13, rdi
    r13 = v6292;

    // 0x1804202a4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5502;

    // 0x1804202ba: mov r12, rcx
    r12 = v6316;

    // 0x1804202c0: mov rcx, rdi
    rcx = v6292;

    // 0x18042035a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5179;

    // 0x180420364: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5468;

    // 0x1804203a1: mov rdx, r9
    rdx = v6633;

    // 0x1804203a4: xor rdx, rax
    rdx = v6640;

    // 0x1804203ab: mov rdi, rdx
    rdi = v6651;

    // 0x1804203b8: mov rcx, rdx
    rcx = v6651;

    // 0x1804203bf: shr rdi, cl
    rdi = v6661;

    // 0x1804203cc: mov rbx, r9
    rbx = v6633;

    // 0x1804203cf: xor rbx, r11
    rbx = v6684;

    // 0x1804203d6: mov r14, rbx
    r14 = v6695;

    // 0x1804203df: mov rcx, rbx
    rcx = v6695;

    // 0x1804203f3: mov r12, r9
    r12 = v6633;

    // 0x1804203f6: xor r12, r15
    r12 = v6726;

    // 0x1804203fd: mov r13, r12
    r13 = v6737;

    // 0x180420406: mov rcx, r12
    rcx = v6737;

    // 0x18042041a: xor r9, rsi
    r9 = v6768;

    // 0x180420421: mov rax, r9
    rax = v6777;

    // 0x18042042a: mov rcx, r9
    rcx = v6777;

    // 0x18042049d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2858;

    // 0x1804204b7: mov r12, rsi
    r12 = v6929;

    // 0x1804204c8: mov r13, qword ptr [rbp - 0x88]
    r13 = v6339;

    // 0x1804204db: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v5429;

    // 0x180420517: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3790;

    // 0x18042054f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3947;

    // 0x180420580: mov r11, qword ptr [rbp - 0x270]
    r11 = v6030;

    // 0x1804205df: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3382;

    // 0x1804205e9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3788;

    // 0x180420651: mov rax, r15
    rax = v7402;

    // 0x180420658: mov r10, rsi
    r10 = v7406;

    // 0x18042065b: mov rdx, rsi
    rdx = v7406;

    // 0x180420673: mov r14, qword ptr [rbp - 0x30]
    r14 = v3847;

    // 0x180420677: mov rcx, r14
    rcx = v7657;

    // 0x18042068d: mov rbx, rdi
    rbx = v7688;

    // 0x180420697: mov rdi, r15
    rdi = v7402;

    // 0x18042069e: mov rdx, r14
    rdx = v7657;

    // 0x1804206ac: mov r9, rsi
    r9 = v7406;

    // 0x1804206fe: mov rdx, r14
    rdx = v7657;

    // 0x18042070c: mov rax, r10
    rax = v7612;

    // 0x180420717: mov rdx, r15
    rdx = v7402;

    // 0x18042071a: mov rsi, r15
    rsi = v7402;

    // 0x1804207ba: mov rax, qword ptr [rbp - 0x120]
    rax = v7801;

    // 0x180420801: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7688;

    // 0x1804208bc: mov rsi, rdi
    rsi = v8532;

    // 0x1804208bf: xor rsi, rax
    rsi = v8539;

    // 0x1804208c6: mov r9, rsi
    r9 = v8550;

    // 0x1804208d3: mov rcx, rsi
    rcx = v8550;

    // 0x1804208da: shr r9, cl
    r9 = v8560;

    // 0x1804208e7: mov r12, rdi
    r12 = v8532;

    // 0x1804208ea: xor r12, rcx
    r12 = v8583;

    // 0x1804208f1: mov r14, r12
    r14 = v8594;

    // 0x1804208fa: mov rcx, r12
    rcx = v8594;

    // 0x18042090e: mov rdx, rdi
    rdx = v8532;

    // 0x180420911: xor rdx, r13
    rdx = v8625;

    // 0x180420918: mov rax, rdx
    rax = v8636;

    // 0x18042092a: mov rcx, rdx
    rcx = v8636;

    // 0x18042093e: xor rdi, r15
    rdi = v8688;

    // 0x180420945: mov r8, rdi
    r8 = v8697;

    // 0x180420965: mov rcx, rdi
    rcx = v8697;

    // 0x180420a06: mov rax, qword ptr [rbp - 0x20]
    rax = v5179;

    // 0x180420a0a: mov rdi, qword ptr [rbp - 0x150]
    rdi = v7837;

    // 0x180420a21: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3382;

    // 0x180420a28: mov r9, r10
    r9 = v8974;

    // 0x180420a2f: mov r8, qword ptr [rbp - 0x90]
    r8 = v3788;

    // 0x180420a36: mov rdx, r8
    rdx = v8985;

    // 0x180420a6f: mov r9, qword ptr [rbp - 0x30]
    r9 = v3847;

    // 0x180420a73: mov rcx, r9
    rcx = v9080;

    // 0x180420a8b: mov rdx, r9
    rdx = v9080;

    // 0x180420a99: mov r15, r8
    r15 = v8985;

    // 0x180420a9c: mov rbx, r8
    rbx = v8985;

    // 0x180420aa3: mov rdx, r10
    rdx = v8974;

    // 0x180420b03: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3369;

    // 0x180420b0a: mov r13, rsi
    r13 = v9287;

    // 0x180420b12: mov rcx, r9
    rcx = v9080;

    // 0x180420b21: mov rax, r9
    rax = v9080;

    // 0x180420b40: mov rax, qword ptr [rbp - 0x98]
    rax = v2858;

    // 0x180420b56: mov rcx, r9
    rcx = v9080;

    // 0x180420b5e: mov rax, r9
    rax = v9080;

    // 0x180420b6c: mov r9, rsi
    r9 = v9287;

    // 0x180420bc7: mov r8, qword ptr [rbp - 0x200]
    r8 = v9189;

    // 0x180420cbc: mov r9, rdi
    r9 = v9931;

    // 0x180420cbf: xor r9, rax
    r9 = v9938;

    // 0x180420cc6: mov rbx, r9
    rbx = v9949;

    // 0x180420cd3: mov rcx, r9
    rcx = v9949;

    // 0x180420ce7: mov rsi, rdi
    rsi = v9931;

    // 0x180420cea: xor rsi, rax
    rsi = v9982;

    // 0x180420cf1: mov r13, rsi
    r13 = v9993;

    // 0x180420cfa: mov rcx, rsi
    rcx = v9993;

    // 0x180420d0e: mov rdx, rdi
    rdx = v9931;

    // 0x180420d11: xor rdx, r15
    rdx = v10024;

    // 0x180420d18: mov rax, rdx
    rax = v10035;

    // 0x180420d21: mov rcx, rdx
    rcx = v10035;

    // 0x180420d35: xor rdi, r14
    rdi = v10066;

    // 0x180420d3c: mov r8, rdi
    r8 = v10075;

    // 0x180420d56: mov rcx, rdi
    rcx = v10075;

    // 0x180420d60: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9291;

    // 0x180420e1c: mov rsi, qword ptr [rbp - 0x178]
    rsi = v9255;

    // 0x180420e58: mov rdx, r8
    rdx = v10413;

    // 0x180420e5b: xor rdx, rdi
    rdx = v10420;

    // 0x180420e62: mov rsi, rdx
    rsi = v10431;

    // 0x180420e6b: mov rcx, rdx
    rcx = v10431;

    // 0x180420e75: mov r9, r8
    r9 = v10413;

    // 0x180420e82: xor r9, rcx
    r9 = v10464;

    // 0x180420e89: mov r10, r9
    r10 = v10473;

    // 0x180420e92: mov rcx, r9
    rcx = v10473;

    // 0x180420ea6: mov r14, r8
    r14 = v10413;

    // 0x180420ea9: xor r14, rbx
    r14 = v10504;

    // 0x180420eb0: mov r15, r14
    r15 = v10515;

    // 0x180420eb9: mov rcx, r14
    rcx = v10515;

    // 0x180420ecd: xor r8, r12
    r8 = v10546;

    // 0x180420ed4: mov rax, r8
    rax = v10555;

    // 0x180420edd: mov rcx, r8
    rcx = v10555;

    // 0x180420f59: mov r12, qword ptr [rbp - 0x98]
    r12 = v2858;

    // 0x180420f79: mov r14, qword ptr [rbp - 0xd8]
    r14 = v10129;

    // 0x180420f86: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7801;

    // 0x180420fbd: mov rdi, qword ptr [rbp - 0x268]
    rdi = v9827;

    // 0x180420ff2: mov rdi, qword ptr [rbp - 0x328]
    rdi = v7632;

    // 0x180421043: mov rdi, qword ptr [rbp - 0x320]
    rdi = v9216;

    // 0x180421083: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3382;

    // 0x18042109c: mov rdi, r12
    rdi = v10711;

    // 0x180421109: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3847;

    // 0x18042110d: mov rax, rcx
    rax = v11398;

    // 0x18042111b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3369;

    // 0x18042116a: mov r9, rdx
    r9 = v11420;

    // 0x1804211b4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3851;

    // 0x1804211e6: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4124;

    // 0x180421268: mov rdx, r12
    rdx = v11751;

    // 0x18042127f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v11482;

    // 0x180421348: mov r10, r8
    r10 = v12206;

    // 0x18042134b: xor r10, rax
    r10 = v12213;

    // 0x180421352: mov r9, r10
    r9 = v12224;

    // 0x18042135f: mov rcx, r10
    rcx = v12224;

    // 0x180421373: mov rdi, r8
    rdi = v12206;

    // 0x180421376: xor rdi, rcx
    rdi = v12257;

    // 0x18042137d: mov r12, rdi
    r12 = v12268;

    // 0x180421386: mov rcx, rdi
    rcx = v12268;

    // 0x18042139a: mov rdx, r8
    rdx = v12206;

    // 0x18042139d: xor rdx, rax
    rdx = v12299;

    // 0x1804213a4: mov rax, rdx
    rax = v12310;

    // 0x1804213b7: mov rcx, rdx
    rcx = v12310;

    // 0x1804213cb: xor r8, r15
    r8 = v12355;

    // 0x1804213d2: mov rsi, r8
    rsi = v12364;

    // 0x1804213f1: mov rcx, r8
    rcx = v12364;

    // 0x1804214ce: mov rax, qword ptr [rbp - 0x50]
    rax = v3851;

    // 0x18042151a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3369;

    // 0x180421526: mov rax, qword ptr [rbp - 0x128]
    rax = v5284;

    // 0x180421555: mov rax, qword ptr [rbp - 0x190]
    rax = v5331;

    // 0x1804215a7: mov r8, rdx
    r8 = v12813;

    // 0x1804215b8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5513;

    // 0x1804215dc: mov rdi, qword ptr [rbp - 0x260]
    rdi = v5609;

    // 0x180421734: mov r10, r8
    r10 = v13582;

    // 0x180421737: xor r10, rax
    r10 = v13589;

    // 0x18042173e: mov r9, r10
    r9 = v13600;

    // 0x18042174b: mov rcx, r10
    rcx = v13600;

    // 0x18042175f: mov rdi, r8
    rdi = v13582;

    // 0x180421762: xor rdi, rcx
    rdi = v13633;

    // 0x180421769: mov rbx, rdi
    rbx = v13644;

    // 0x180421772: mov rcx, rdi
    rcx = v13644;

    // 0x180421779: shr rbx, cl
    rbx = v13652;

    // 0x180421786: mov rsi, r8
    rsi = v13582;

    // 0x180421789: xor rsi, rax
    rsi = v13675;

    // 0x180421790: mov rax, rsi
    rax = v13686;

    // 0x180421799: mov rcx, rsi
    rcx = v13686;

    // 0x1804217ad: xor r8, r11
    r8 = v13717;

    // 0x1804217b4: mov rdx, r8
    rdx = v13726;

    // 0x1804217ca: mov rcx, r8
    rcx = v13726;

    // 0x1804217d4: mov r15, qword ptr [rbp - 0xe0]
    r15 = v13007;

    // 0x180421893: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v12975;

    // 0x1804218c5: mov rdx, rdi
    rdx = v14057;

    // 0x1804218c8: xor rdx, rax
    rdx = v14064;

    // 0x1804218cf: mov r8, rdx
    r8 = v14075;

    // 0x1804218db: mov rcx, rdx
    rcx = v14075;

    // 0x1804218ef: mov rbx, rdi
    rbx = v14057;

    // 0x1804218f2: xor rbx, rax
    rbx = v14108;

    // 0x1804218f9: mov r9, rbx
    r9 = v14119;

    // 0x180421902: mov rcx, rbx
    rcx = v14119;

    // 0x180421916: mov r15, rdi
    r15 = v14057;

    // 0x180421919: xor r15, r14
    r15 = v14150;

    // 0x180421920: mov r12, r15
    r12 = v14161;

    // 0x180421928: mov rcx, r15
    rcx = v14161;

    // 0x18042193c: xor rdi, r13
    rdi = v14192;

    // 0x180421943: mov rax, rdi
    rax = v14201;

    // 0x18042194b: mov rcx, rdi
    rcx = v14201;

    // 0x1804219d1: mov r13, qword ptr [rbp - 0x98]
    r13 = v2858;

    // 0x1804219ee: mov r12, qword ptr [rbp - 0xe0]
    r12 = v13780;

    // 0x180421a04: mov rax, qword ptr [rbp - 0x1b8]
    rax = v12936;

    // 0x180421a12: mov rdx, rax
    rdx = v14436;

    // 0x180421a37: mov rdi, qword ptr [rbp - 0x258]
    rdi = v11464;

    // 0x180421a73: mov r9, qword ptr [rbp - 0x118]
    r9 = v11827;

    // 0x180421a9a: mov r9, qword ptr [rbp - 0x140]
    r9 = v12704;

    // 0x180421aa7: mov r14, qword ptr [rbp - 0x148]
    r14 = v13472;

    // 0x180421b04: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3369;

    // 0x180421b54: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v12102;

    // 0x180421b80: mov r10, qword ptr [rbp - 0x298]
    r10 = v12654;

    // 0x180421ba1: mov rax, r10
    rax = v15056;

    // 0x180421c29: mov rcx, qword ptr [rbp - 0x330]
    rcx = v3356;

    // 0x180421c75: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v7661;

    // 0x180421c80: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3369;

    // 0x180421c87: mov rcx, rsi
    rcx = v15408;

    // 0x180421cb9: mov r10, rsi
    r10 = v15408;

    // 0x180421cc0: mov rdx, qword ptr [rbp - 0x250]
    rdx = v7720;

    // 0x180421cdf: mov r15, rdx
    r15 = v15494;

    // 0x180421d12: mov r14, rsi
    r14 = v15408;

    // 0x180421d15: mov rdx, rsi
    rdx = v15408;

    // 0x180421d21: mov rax, qword ptr [rbp - 0xf0]
    rax = v7871;

    // 0x180421d6d: mov rsi, qword ptr [rbp - 0x188]
    rsi = v7972;

    // 0x180421d99: mov rax, rsi
    rax = v15756;

    // 0x180421dac: mov r13, rax
    r13 = v15814;

    // 0x180421dc5: mov rcx, qword ptr [rbp - 0x190]
    rcx = v15550;

    // 0x180421e08: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v15466;

    // 0x180421e44: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7871;

    // 0x180421eb7: mov rax, r10
    rax = v16234;

    // 0x180421eba: xor rax, rcx
    rax = v16241;

    // 0x180421ec1: mov rdx, rax
    rdx = v16252;

    // 0x180421ecd: mov rcx, rax
    rcx = v16252;

    // 0x180421ee1: mov rbx, r10
    rbx = v16234;

    // 0x180421ee4: xor rbx, rcx
    rbx = v16285;

    // 0x180421eeb: mov r14, rbx
    r14 = v16296;

    // 0x180421ef3: mov rcx, rbx
    rcx = v16296;

    // 0x180421f07: mov r12, r10
    r12 = v16234;

    // 0x180421f0a: xor r12, r11
    r12 = v16327;

    // 0x180421f11: mov r13, r12
    r13 = v16338;

    // 0x180421f24: mov rcx, r12
    rcx = v16338;

    // 0x180421f38: xor r10, r8
    r10 = v16383;

    // 0x180421f3f: mov rdi, r10
    rdi = v16392;

    // 0x180421f5d: mov rcx, r10
    rcx = v16392;

    // 0x180421ffd: mov rax, qword ptr [rbp - 0x20]
    rax = v5179;

    // 0x180422001: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v15582;

    // 0x180422016: mov r8, qword ptr [rbp - 0x100]
    r8 = v3369;

    // 0x18042201d: mov r9, r8
    r9 = v16676;

    // 0x180422024: mov rsi, qword ptr [rbp - 0x240]
    rsi = v9084;

    // 0x180422065: mov rcx, r8
    rcx = v16676;

    // 0x180422068: mov rax, r8
    rax = v16676;

    // 0x18042206f: mov r8, qword ptr [rbp - 0x248]
    r8 = v9120;

    // 0x1804220c7: mov r14, rax
    r14 = v16793;

    // 0x1804220ca: mov r10, rax
    r10 = v16793;

    // 0x1804220db: mov rax, qword ptr [rbp - 0x70]
    rax = v9320;

    // 0x1804220e7: mov r9, qword ptr [rbp - 0x98]
    r9 = v2858;

    // 0x1804220fc: mov r9, qword ptr [rbp - 0x238]
    r9 = v9400;

    // 0x18042210e: mov rax, r8
    rax = v16802;

    // 0x18042215e: mov r11, r9
    r11 = v17106;

    // 0x1804221ad: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v16702;

    // 0x180422248: mov r10, r9
    r10 = v17485;

    // 0x18042224b: xor r10, rax
    r10 = v17492;

    // 0x180422252: mov r8, r10
    r8 = v17503;

    // 0x18042225f: mov rcx, r10
    rcx = v17503;

    // 0x180422273: mov rdi, r9
    rdi = v17485;

    // 0x180422276: xor rdi, rcx
    rdi = v17536;

    // 0x18042227d: mov rbx, rdi
    rbx = v17547;

    // 0x180422286: mov rcx, rdi
    rcx = v17547;

    // 0x18042229a: mov rsi, r9
    rsi = v17485;

    // 0x18042229d: xor rsi, rax
    rsi = v17578;

    // 0x1804222a4: mov rdx, rsi
    rdx = v17589;

    // 0x1804222ad: mov rcx, rsi
    rcx = v17589;

    // 0x1804222c1: xor r9, r14
    r9 = v17620;

    // 0x1804222c8: mov rax, r9
    rax = v17629;

    // 0x1804222d1: mov rcx, r9
    rcx = v17629;

    // 0x1804222e1: mov r15, qword ptr [rbp - 0x70]
    r15 = v9320;

    // 0x18042238a: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v16883;

    // 0x1804223bf: mov rdx, rdi
    rdx = v17938;

    // 0x1804223c2: xor rdx, rax
    rdx = v17945;

    // 0x1804223c9: mov r8, rdx
    r8 = v17956;

    // 0x1804223d2: mov rcx, rdx
    rcx = v17956;

    // 0x1804223e6: mov rbx, rdi
    rbx = v17938;

    // 0x1804223e9: xor rbx, r11
    rbx = v17987;

    // 0x1804223f0: mov r9, rbx
    r9 = v17998;

    // 0x1804223f9: mov rcx, rbx
    rcx = v17998;

    // 0x18042240d: mov r15, rdi
    r15 = v17938;

    // 0x180422410: xor r15, r14
    r15 = v18029;

    // 0x180422417: mov r12, r15
    r12 = v18040;

    // 0x180422420: mov rcx, r15
    rcx = v18040;

    // 0x180422434: xor rdi, rsi
    rdi = v18071;

    // 0x18042243b: mov rax, rdi
    rax = v18080;

    // 0x180422444: mov rcx, rdi
    rcx = v18080;

    // 0x1804224bd: mov r13, qword ptr [rbp - 0x98]
    r13 = v2858;

    // 0x1804224d0: mov r11, qword ptr [rbp - 0x298]
    r11 = v15137;

    // 0x1804224e0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v17676;

    // 0x180422519: mov r15, rdi
    r15 = v18279;

    // 0x180422520: mov rdi, qword ptr [rbp - 0x190]
    rdi = v15550;

    // 0x18042255d: mov rdi, qword ptr [rbp - 0x238]
    rdi = v17392;

    // 0x180422586: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v15421;

    // 0x1804225ef: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3369;

    // 0x180422646: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16653;

    // 0x180422658: mov rax, rdx
    rax = v18860;

    // 0x180422676: mov rax, qword ptr [rbp - 0x140]
    rax = v12704;

    // 0x180422684: mov rsi, rax
    rsi = v18911;

    // 0x1804226ca: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v15582;

    // 0x180422711: mov rcx, qword ptr [rbp - 0x330]
    rcx = v3356;

    // 0x18042275a: mov r11, qword ptr [rbp - 0x168]
    r11 = v3121;

    // 0x180422761: mov rdi, r11
    rdi = v19235;

    // 0x180422764: xor rdi, rsi
    rdi = v19233;

    // 0x18042276b: mov rdx, rdi
    rdx = v19246;

    // 0x180422776: mov rcx, rdi
    rcx = v19246;

    // 0x18042278a: mov r9, r11
    r9 = v19235;

    // 0x18042278d: xor r9, r8
    r9 = v19279;

    // 0x180422794: mov r15, r9
    r15 = v19290;

    // 0x18042279c: mov rcx, r9
    rcx = v19290;

    // 0x1804227e4: mov rdx, r11
    rdx = v19235;

    // 0x1804227e7: xor rdx, rax
    rdx = v19401;

    // 0x1804227ee: mov rdi, rdx
    rdi = v19412;

    // 0x1804227f6: mov rcx, rdx
    rcx = v19412;

    // 0x180422839: mov rsi, r11
    rsi = v19235;

    // 0x18042283c: xor rsi, rdx
    rsi = v19517;

    // 0x180422843: mov rdi, rsi
    rdi = v19528;

    // 0x18042284b: mov rcx, rsi
    rcx = v19528;

    // 0x180422855: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v3692;

    // 0x18042285c: mov r8, qword ptr [rbp - 0x2e0]
    r8 = v3722;

    // 0x18042289c: mov rax, qword ptr [rbp - 0x318]
    rax = v2934;

    // 0x1804228a3: add eax, edx
    rax = t42;

    // 0x1804228aa: and eax, esi
    rax = t43;

    // 0x1804228b0: setb cl
    rcx = t44;

    // 0x1804228b3: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3167;

    // 0x1804228ba: add edx, ecx
    rdx = t45;

    // 0x1804228bc: add esi, edx
    rsi = t46;

    // 0x1804228be: mov rdi, rsi
    rdi = v19681;

    // 0x1804228c1: shl rdi, 0x1a
    rdi = t47;

    // 0x1804228c5: or rax, rdi
    rax = t48;

    // 0x1804228d0: sete dil
    rdi = t49;

    // 0x1804228d4: and edi, ecx
    rdi = t50;

    // 0x1804228d6: not esi
    rsi = t51;

    // 0x1804228e0: setne cl
    rcx = t52;

    // 0x1804228e3: or ecx, edi
    rcx = t53;

    // 0x1804228e5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3560;

    // 0x1804228e9: add ecx, edx
    rcx = t54;

    // 0x1804228eb: add ecx, 0xfff
    rcx = t55;

    // 0x1804228f1: shl rcx, 0x34
    rcx = t56;

    // 0x1804228ff: and rax, r10
    rax = t57;

    // 0x180422909: sub rax, rbx
    rax = t58;

    // 0x18042290c: add rax, rcx
    rax = t59;

    // 0x18042291d: mov rcx, rdx
    rcx = v19816;

    // 0x180422920: mov r9, rdx
    r9 = v19816;

    // 0x180422923: sub rcx, rax
    rcx = v19824;

    // 0x180422926: add rax, rbx
    rax = v19792;

    // 0x180422929: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3040;

    // 0x180422930: imul rcx, r13
    rcx = v19828;

    // 0x180422948: mov rdx, rax
    rdx = v19850;

    // 0x180422965: or r12, rdx
    r12 = v19865;

    // 0x180422982: add r12, rax
    r12 = v19970;

    // 0x180422985: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3421;

    // 0x1804229a0: mov r14, qword ptr [rbp - 0x98]
    r14 = v2858;

    // 0x1804229be: mov r10, r9
    r10 = v19826;

    // 0x1804229c1: mov rax, r9
    rax = v19826;

    // 0x1804229c4: sub rax, r12
    rax = v20042;

    // 0x1804229c7: add r12, rbx
    r12 = v19792;

    // 0x1804229ca: mov r9, r13
    r9 = v19844;

    // 0x1804229cd: imul rax, r13
    rax = v20044;

    // 0x1804229dd: mov rax, r10
    rax = v20040;

    // 0x1804229e4: sub rax, rcx
    rax = v20092;

    // 0x1804229e7: add rcx, rbx
    rcx = v19792;

    // 0x1804229f1: imul rax, r13
    rax = v20105;

    // 0x1804229fc: mov rcx, qword ptr [rbp - 0x210]
    rcx = v3395;

    // 0x180422a03: mov edx, ecx
    rdx = t60;

    // 0x180422a05: and edx, r15d
    rdx = t61;

    // 0x180422a08: mov rsi, rcx
    rsi = v20147;

    // 0x180422a0b: shr rsi, 0x1a
    rsi = t62;

    // 0x180422a0f: mov eax, esi
    rax = t63;

    // 0x180422a17: or eax, r8d
    rax = t64;

    // 0x180422a1a: lea ebx, [rcx - 1]
    rbx = t65;

    // 0x180422a1d: mov r13, rcx
    r13 = v20147;

    // 0x180422a20: and ebx, r15d
    rbx = t66;

    // 0x180422a28: setne dil
    rdi = t67;

    // 0x180422a30: seta cl
    rcx = t68;

    // 0x180422a33: add esi, edi
    rsi = t69;

    // 0x180422a35: add r8d, esi
    r8 = t70;

    // 0x180422a38: mov edx, r8d
    rdx = t70;

    // 0x180422a3b: sub r8d, eax
    r8 = t71;

    // 0x180422a3e: sub r8d, ecx
    r8 = t72;

    // 0x180422a41: mov ebx, r8d
    rbx = t72;

    // 0x180422a44: shl r8, 0x1a
    r8 = t73;

    // 0x180422a48: and r13d, 0x3ffffff
    r13 = t74;

    // 0x180422a4f: or r13, r8
    r13 = t75;

    // 0x180422a58: and edx, r8d
    rdx = t76;

    // 0x180422a5b: and ebx, r8d
    rbx = t77;

    // 0x180422a6d: sete r8b
    r8 = t78;

    // 0x180422a71: and r8d, edi
    r8 = t79;

    // 0x180422a7d: setb sil
    rsi = t80;

    // 0x180422a81: or esi, r8d
    rsi = t81;

    // 0x180422a84: add eax, ecx
    rax = t82;

    // 0x180422a86: neg eax
    rax = t83;

    // 0x180422a8f: sete dil
    rdi = t84;

    // 0x180422a93: and edi, ecx
    rdi = t85;

    // 0x180422a99: seta al
    rax = t86;

    // 0x180422a9c: or eax, edi
    rax = t87;

    // 0x180422a9e: sub esi, eax
    rsi = t88;

    // 0x180422aa0: shl rsi, 0x34
    rsi = t89;

    // 0x180422aae: and r13, rdi
    r13 = t90;

    // 0x180422ab1: or r13, rsi
    r13 = t91;

    // 0x180422ae0: sub r10, rcx
    r10 = v20040;

    // 0x180422aea: add rcx, rdx
    rcx = v20511;

    // 0x180422af4: imul r10, r9
    r10 = v20503;

    // 0x180422aff: mov rdx, qword ptr [rbp - 0x318]
    rdx = v2934;

    // 0x180422b06: lea r8d, [rdx + 0x10f0]
    r8 = t92;

    // 0x180422b0d: and r8d, r15d
    r8 = t93;

    // 0x180422b10: mov esi, dword ptr [rbp - 0x290]
    rsi = t10;

    // 0x180422b19: mov r9, qword ptr [rbp - 0x180]
    r9 = v3167;

    // 0x180422b20: mov eax, r9d
    rax = t94;

    // 0x180422b23: adc eax, 0
    rax = t95;

    // 0x180422b26: mov ecx, eax
    rcx = t95;

    // 0x180422b28: shl rax, 0x1a
    rax = t96;

    // 0x180422b2c: or r8, rax
    r8 = t97;

    // 0x180422b2f: and ecx, r15d
    rcx = t98;

    // 0x180422b32: mov ebx, dword ptr [rbp - 0x280]
    rbx = t17;

    // 0x180422b3a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3560;

    // 0x180422b3e: mov eax, ecx
    rax = t99;

    // 0x180422b40: adc ax, 0
    rax = t100;

    // 0x180422b44: movzx eax, ax
    rax = t101;

    // 0x180422b47: shl rax, 0x34
    rax = t102;

    // 0x180422b4b: and r8, rdi
    r8 = t103;

    // 0x180422b4e: or r8, rax
    r8 = t104;

    // 0x180422b55: lea r8d, [rdx + 0x1028]
    r8 = t105;

    // 0x180422b5c: and r8d, r15d
    r8 = t106;

    // 0x180422b62: mov rdx, r9
    rdx = v20570;

    // 0x180422b65: adc edx, 0
    rdx = t107;

    // 0x180422b68: mov eax, edx
    rax = t107;

    // 0x180422b6a: shl rdx, 0x1a
    rdx = t108;

    // 0x180422b6e: or r8, rdx
    r8 = t109;

    // 0x180422b71: and eax, r15d
    rax = t110;

    // 0x180422b76: adc cx, 0
    rcx = t111;

    // 0x180422b88: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3499;

    // 0x180422b8f: mov r11, rsi
    r11 = v20750;

    // 0x180422ba1: mov rbx, r11
    rbx = v20761;

    // 0x180422baa: mov rcx, r11
    rcx = v20761;

    // 0x180422bbe: mov r10, rsi
    r10 = v20750;

    // 0x180422bc8: mov r9, r10
    r9 = v20818;

    // 0x180422bd1: mov rcx, r10
    rcx = v20818;

    // 0x180422be5: mov rdi, rsi
    rdi = v20750;

    // 0x180422bef: mov rax, rdi
    rax = v20860;

    // 0x180422bf8: mov rcx, rdi
    rcx = v20860;

    // 0x180422c13: mov rdx, rsi
    rdx = v20900;

    // 0x180422c1c: mov rcx, rsi
    rcx = v20900;

    // 0x180422c26: movzx ecx, word ptr [rbp - 0x60]
    rcx = t112;

    // 0x180422c2a: shl rcx, 0x34
    rcx = t113;

    // 0x180422c38: and r8, r13
    r8 = t114;

    // 0x180422c42: sub r8, r13
    r8 = t115;

    // 0x180422c45: add r8, rcx
    r8 = t116;

    // 0x180422c4d: add r13, r8
    r13 = v20951;

    // 0x180422c57: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20040;

    // 0x180422c5b: sub rcx, r8
    rcx = v20992;

    // 0x180422c5e: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v20994;

    // 0x180422c8c: xor rax, rdi
    rax = v20860;

    // 0x180422cad: xor rdx, rsi
    rdx = v20900;

    // 0x180422cf9: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3499;

    // 0x180422d07: mov rsi, rdx
    rsi = v21176;

    // 0x180422d10: mov rcx, rdx
    rcx = v21176;

    // 0x180422d1a: xor rsi, rdx
    rsi = v21176;

    // 0x180422d3d: mov r13, rax
    r13 = v21252;

    // 0x180422d4a: mov rsi, qword ptr [rbp - 0x288]
    rsi = v3304;

    // 0x180422d51: mov r10, rsi
    r10 = v21258;

    // 0x180422d54: xor r10, rax
    r10 = t117;

    // 0x180422d57: imul r10, rax
    r10 = t118;

    // 0x180422d5b: mov rdx, r10
    rdx = v21269;

    // 0x180422d61: shr rdx, cl
    rdx = t119;

    // 0x180422d64: mov rcx, r10
    rcx = v21269;

    // 0x180422d67: shr rcx, 0x3c
    rcx = t120;

    // 0x180422d6b: shr rdx, cl
    rdx = t121;

    // 0x180422d78: mov r9, rsi
    r9 = v21258;

    // 0x180422d7b: xor r9, rbx
    r9 = t122;

    // 0x180422d7e: imul r9, rbx
    r9 = t123;

    // 0x180422d82: mov r15, r9
    r15 = v21311;

    // 0x180422d88: shr r15, cl
    r15 = t124;

    // 0x180422d8b: mov rcx, r9
    rcx = v21311;

    // 0x180422d8e: shr rcx, 0x3c
    rcx = t125;

    // 0x180422d92: shr r15, cl
    r15 = t126;

    // 0x180422d9f: mov rax, rsi
    rax = v21258;

    // 0x180422da2: xor rax, r8
    rax = t127;

    // 0x180422da5: imul rax, r8
    rax = t128;

    // 0x180422da9: mov r11, rax
    r11 = v21353;

    // 0x180422daf: shr r11, cl
    r11 = t129;

    // 0x180422db2: mov rcx, rax
    rcx = v21353;

    // 0x180422db5: shr rcx, 0x3c
    rcx = t130;

    // 0x180422db9: shr r11, cl
    r11 = t131;

    // 0x180422dc6: xor rdx, r10
    rdx = t132;

    // 0x180422dd3: imul rdx, rcx
    rdx = t133;

    // 0x180422dd7: xor r15, r9
    r15 = t134;

    // 0x180422dda: imul r15, rbx
    r15 = t135;

    // 0x180422dde: xor r15, rdx
    r15 = t136;

    // 0x180422deb: xor rcx, r15
    rcx = t137;

    // 0x180422df2: xor r11, rax
    r11 = t138;

    // 0x180422df5: imul r11, r8
    r11 = t139;

    // 0x180422df9: xor r11, rdx
    r11 = t140;

    // 0x180422e06: xor rax, r11
    rax = t141;

    // 0x180422e0d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21119;

    // 0x180422e1b: or rax, rcx
    rax = t142;

    // 0x180422e1e: sete dil
    rdi = t143;

    // 0x180422e32: mov rdi, rsi
    rdi = v21258;

    // 0x180422e35: xor rdi, rax
    rdi = t144;

    // 0x180422e38: imul rdi, rax
    rdi = t145;

    // 0x180422e3c: mov r8, rdi
    r8 = v21542;

    // 0x180422e42: shr r8, cl
    r8 = t146;

    // 0x180422e45: mov rcx, rdi
    rcx = v21542;

    // 0x180422e48: shr rcx, 0x3c
    rcx = t147;

    // 0x180422e4c: shr r8, cl
    r8 = t148;

    // 0x180422e4f: xor r8, rdi
    r8 = t149;

    // 0x180422e52: imul r8, rax
    r8 = t150;

    // 0x180422e56: xor r8, rdx
    r8 = t151;

    // 0x180422e66: xor rax, r8
    rax = t152;

    // 0x180422e6d: sete r13b
    r13 = t153;

    // 0x180422e7b: xor rsi, rcx
    rsi = t154;

    // 0x180422e7e: imul rsi, rcx
    rsi = t155;

    // 0x180422e82: mov r15, rsi
    r15 = v21629;

    // 0x180422e88: shr r15, cl
    r15 = t156;

    // 0x180422e8b: mov rcx, rsi
    rcx = v21629;

    // 0x180422e8e: mov r14, rsi
    r14 = v21629;

    // 0x180422e91: shr rcx, 0x3c
    rcx = t157;

    // 0x180422e95: shr r15, cl
    r15 = t158;

    // 0x180422e98: mov rax, qword ptr [rbp - 0x40]
    rax = v20062;

    // 0x180422ea4: mov rax, qword ptr [rbp - 0x228]
    rax = v20113;

    // 0x180422eab: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v20132;

    // 0x180422eb2: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v20454;

    // 0x180422ebd: mov rax, qword ptr [rbp - 0x30]
    rax = v20649;

    // 0x180422ec1: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v20513;

    // 0x180422ec8: mov rsi, qword ptr [rbp - 0x220]
    rsi = v20532;

    // 0x180422ed3: mov rax, qword ptr [rbp - 0x180]
    rax = v20973;

    // 0x180422eda: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21002;

    // 0x180422ede: mov r10, qword ptr [rcx + rax]
    r10 = v21694;

    // 0x180422eec: mov r9, r10
    r9 = v21715;

    // 0x180422eef: xor r9, rax
    r9 = t159;

    // 0x180422ef2: imul r9, rax
    r9 = t160;

    // 0x180422ef6: mov r8, r9
    r8 = v21728;

    // 0x180422eff: shr r8, cl
    r8 = t161;

    // 0x180422f02: mov rcx, r9
    rcx = v21728;

    // 0x180422f05: shr rcx, 0x3c
    rcx = t162;

    // 0x180422f09: shr r8, cl
    r8 = t163;

    // 0x180422f16: mov r11, r10
    r11 = v21715;

    // 0x180422f19: xor r11, rdi
    r11 = t164;

    // 0x180422f1c: imul r11, rdi
    r11 = t165;

    // 0x180422f20: mov rbx, r11
    rbx = v21772;

    // 0x180422f28: shr rbx, cl
    rbx = t166;

    // 0x180422f2b: mov rcx, r11
    rcx = v21772;

    // 0x180422f2e: shr rcx, 0x3c
    rcx = t167;

    // 0x180422f32: shr rbx, cl
    rbx = t168;

    // 0x180422f35: and r13d, dword ptr [rbp - 0xa0]
    r13 = t169;

    // 0x180422f43: xor r15, r14
    r15 = t170;

    // 0x180422f50: imul r15, rsi
    r15 = t171;

    // 0x180422f54: xor r15, rdx
    r15 = t172;

    // 0x180422f5e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v21493;

    // 0x180422f62: sub r15, rsi
    r15 = v21837;

    // 0x180422f6f: add rdx, r15
    rdx = t173;

    // 0x180422f72: imul rdx, r13
    rdx = t174;

    // 0x180422f76: add rdx, rsi
    rdx = v21875;

    // 0x180422f80: xor r8, r9
    r8 = t175;

    // 0x180422f83: imul r8, rax
    r8 = t176;

    // 0x180422f87: xor rbx, r11
    rbx = t177;

    // 0x180422f8a: imul rbx, rdi
    rbx = t178;

    // 0x180422f8e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2858;

    // 0x180422fb5: sub rcx, rdx
    rcx = t179;

    // 0x180422fb8: imul rcx, rax
    rcx = v21948;

    // 0x180422fc0: xor rbx, r8
    rbx = t180;

    // 0x180422fd2: sete cl
    rcx = t181;

    // 0x180422fd5: mov ebx, ecx
    rbx = t182;

    // 0x180422fe1: mov rdx, r10
    rdx = v21715;

    // 0x180422fe4: xor rdx, rax
    rdx = t183;

    // 0x180422fe7: imul rdx, rax
    rdx = t184;

    // 0x180422feb: mov rsi, rdx
    rsi = v22011;

    // 0x180422ff1: shr rsi, cl
    rsi = t185;

    // 0x180422ff4: mov rcx, rdx
    rcx = v22011;

    // 0x180422ff7: shr rcx, 0x3c
    rcx = t186;

    // 0x180422ffb: shr rsi, cl
    rsi = t187;

    // 0x180422ffe: xor rsi, rdx
    rsi = t188;

    // 0x180423001: imul rsi, rax
    rsi = t189;

    // 0x180423005: and ebx, r9d
    rbx = t190;

    // 0x180423015: xor rsi, r8
    rsi = t191;

    // 0x180423027: sete cl
    rcx = t192;

    // 0x18042303a: mov rdx, r10
    rdx = v21715;

    // 0x180423041: xor rdx, rax
    rdx = t193;

    // 0x180423044: imul rdx, rax
    rdx = t194;

    // 0x180423048: mov rsi, rdx
    rsi = v22134;

    // 0x180423051: shr rsi, cl
    rsi = t195;

    // 0x180423054: mov rcx, rdx
    rcx = v22134;

    // 0x180423057: shr rcx, 0x3c
    rcx = t196;

    // 0x18042305b: shr rsi, cl
    rsi = t197;

    // 0x18042305e: xor rsi, rdx
    rsi = t198;

    // 0x180423061: imul rsi, rax
    rsi = t199;

    // 0x180423065: xor rsi, r8
    rsi = t200;

    // 0x180423077: sete cl
    rcx = t201;

    // 0x18042308b: mov r12, r10
    r12 = v21715;

    // 0x18042308e: xor r12, rax
    r12 = t202;

    // 0x180423091: imul r12, rax
    r12 = t203;

    // 0x180423095: mov r9, r12
    r9 = v22226;

    // 0x18042309a: shr r9, cl
    r9 = t204;

    // 0x18042309d: mov rcx, r12
    rcx = v22226;

    // 0x1804230a0: shr rcx, 0x3c
    rcx = t205;

    // 0x1804230a4: shr r9, cl
    r9 = t206;

    // 0x1804230b1: mov r13, qword ptr [rbp - 0x168]
    r13 = v3121;

    // 0x1804230b8: xor r13, rax
    r13 = v22257;

    // 0x1804230bf: mov r10, r13
    r10 = v22268;

    // 0x1804230c7: mov rcx, r13
    rcx = v22268;

    // 0x1804230ce: shr r10, cl
    r10 = v22276;

    // 0x1804230db: mov r14, qword ptr [rbp - 0x198]
    r14 = v3408;

    // 0x1804230e2: mov rdx, r14
    rdx = v22301;

    // 0x1804230e5: xor rdx, rax
    rdx = t207;

    // 0x1804230e8: imul rdx, rax
    rdx = t208;

    // 0x1804230ec: mov rsi, rdi
    rsi = v21920;

    // 0x1804230f6: add r8b, 0xd8
    r8 = 0xfc04220;

    // 0x1804230fa: mov rax, rdx
    rax = v22312;

    // 0x180423100: shr rax, cl
    rax = t209;

    // 0x180423103: mov rcx, rdx
    rcx = v22312;

    // 0x180423106: shr rcx, 0x3c
    rcx = t210;

    // 0x18042310a: shr rax, cl
    rax = t211;

    // 0x180423117: xor r14, rcx
    r14 = t212;

    // 0x18042311a: imul r14, rcx
    r14 = t213;

    // 0x18042311e: mov rdi, r14
    rdi = v22371;

    // 0x180423124: shr rdi, cl
    rdi = t214;

    // 0x18042313e: mov rcx, r14
    rcx = v22371;

    // 0x180423141: shr rcx, 0x3c
    rcx = t215;

    // 0x180423145: shr rdi, cl
    rdi = t216;

    // 0x180423148: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v22202;

    // 0x18042314f: and esi, dword ptr [rbp - 0x1b0]
    rsi = t217;

    // 0x180423155: and esi, dword ptr [rbp - 0xa0]
    rsi = t218;

    // 0x180423162: mov rcx, r9
    rcx = v22250;

    // 0x180423165: xor rcx, r12
    rcx = t219;

    // 0x180423172: imul rcx, r9
    rcx = t220;

    // 0x180423176: xor rcx, qword ptr [rbp - 0x1a8]
    rcx = t221;

    // 0x180423184: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v21879;

    // 0x18042318b: sub rcx, r9
    rcx = t222;

    // 0x18042318e: mov r12, qword ptr [rbp - 0x10]
    r12 = v21956;

    // 0x180423192: sub rcx, r12
    rcx = t223;

    // 0x18042319f: add r15, rcx
    r15 = t224;

    // 0x1804231a2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v19622;

    // 0x1804231c5: imul r15, rsi
    r15 = t225;

    // 0x1804231c9: sub r10, r9
    r10 = t226;

    // 0x1804231cc: sub r10, r12
    r10 = t227;

    // 0x1804231cf: mov rsi, r12
    rsi = v22498;

    // 0x1804231d2: sub r10, r15
    r10 = t228;

    // 0x1804231df: add r12, r10
    r12 = t229;

    // 0x1804231e2: imul r12, rcx
    r12 = 0x0;

    // 0x1804231e6: lea rcx, [rsi + r15]
    rcx = t230;

    // 0x1804231ee: add rcx, r9
    rcx = t231;

    // 0x1804231f1: add rcx, r12
    rcx = v22615;

    // 0x1804231fe: sub r13, rcx
    r13 = t232;

    // 0x180423201: xor rax, rdx
    rax = t233;

    // 0x18042320e: imul rax, rcx
    rax = t234;

    // 0x180423212: xor rdi, r14
    rdi = t235;

    // 0x18042321f: imul rdi, rcx
    rdi = t236;

    // 0x180423223: imul r13, rbx
    r13 = v22633;

    // 0x180423227: xor rax, rdi
    rax = t237;

    // 0x18042323a: sete r10b
    r10 = t238;

    // 0x18042324f: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3408;

    // 0x180423256: mov rdx, rsi
    rdx = v22710;

    // 0x180423259: xor rdx, rax
    rdx = t239;

    // 0x18042325c: imul rdx, rax
    rdx = t240;

    // 0x180423260: mov r9, rdx
    r9 = v22721;

    // 0x180423266: shr r9, cl
    r9 = t241;

    // 0x180423269: mov rcx, rdx
    rcx = v22721;

    // 0x18042326c: shr rcx, 0x3c
    rcx = t242;

    // 0x180423270: shr r9, cl
    r9 = t243;

    // 0x180423273: xor r9, rdx
    r9 = t244;

    // 0x180423276: imul r9, rax
    r9 = t245;

    // 0x18042327a: xor r9, rdi
    r9 = t246;

    // 0x180423294: mov rdx, rsi
    rdx = v22710;

    // 0x180423297: sete bl
    rbx = t247;

    // 0x1804232a0: xor rdx, rax
    rdx = t248;

    // 0x1804232a3: imul rdx, rax
    rdx = t249;

    // 0x1804232a7: mov r9, rdx
    r9 = v22797;

    // 0x1804232ad: shr r9, cl
    r9 = t250;

    // 0x1804232b0: mov rcx, rdx
    rcx = v22797;

    // 0x1804232b3: shr rcx, 0x3c
    rcx = t251;

    // 0x1804232b7: shr r9, cl
    r9 = t252;

    // 0x1804232ba: xor r9, rdx
    r9 = t253;

    // 0x1804232bd: imul r9, rax
    r9 = t254;

    // 0x1804232c1: mov eax, r10d
    rax = t255;

    // 0x1804232c4: and al, bl
    rax = t256;

    // 0x1804232c6: and al, r11b
    rax = t257;

    // 0x1804232c9: xor r9, rdi
    r9 = t258;

    // 0x1804232db: sete dl
    rdx = t259;

    // 0x1804232de: mov ebx, edx
    rbx = t260;

    // 0x1804232e6: movabs rdx, 0xb6ecb1d77274aa49
    rdx = 0xb6ecb1d77274aa49;

    // 0x1804232f0: mov r9, rsi
    r9 = v22710;

    // 0x1804232f3: xor r9, rdx
    r9 = t261;

    // 0x1804232f6: imul r9, rdx
    r9 = t262;

    // 0x1804232fa: mov r11, r9
    r11 = v22903;

    // 0x1804232fd: mov ecx, r8d
    rcx = 0xfc04220;

    // 0x180423300: shr r11, cl
    r11 = t263;

    // 0x180423303: movzx esi, al
    rsi = t264;

    // 0x1803d611c: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x1803d6121;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee7f = t272;
    *(uint8_t*)0x7fff001fee7e = t273;
    *(uint8_t*)0x7fff001fee7d = t274;
    *(uint8_t*)0x7fff001fee7c = t275;
    *(uint8_t*)0x7fff001fee7b = t276;
    *(uint8_t*)0x7fff001fee7a = t277;
    *(uint8_t*)0x7fff001fee79 = t278;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001feebf = t286;
    *(uint8_t*)0x7fff001feebe = t287;
    *(uint8_t*)0x7fff001feebd = t288;
    *(uint8_t*)0x7fff001feebc = t289;
    *(uint8_t*)0x7fff001feebb = t290;
    *(uint8_t*)0x7fff001feeba = t291;
    *(uint8_t*)0x7fff001feeb9 = t292;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t293;
    *(uint8_t*)0x7fff001feec6 = t294;
    *(uint8_t*)0x7fff001feec5 = t295;
    *(uint8_t*)0x7fff001feec4 = t296;
    *(uint8_t*)0x7fff001feec3 = t297;
    *(uint8_t*)0x7fff001feec2 = t298;
    *(uint8_t*)0x7fff001feec1 = t299;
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
    *(uint8_t*)0x7fff001feee7 = t300;
    *(uint8_t*)0x7fff001feee6 = t301;
    *(uint8_t*)0x7fff001feee5 = t302;
    *(uint8_t*)0x7fff001feee4 = t303;
    *(uint8_t*)0x7fff001feee3 = t304;
    *(uint8_t*)0x7fff001feee2 = t305;
    *(uint8_t*)0x7fff001feee1 = t306;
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
    *(uint8_t*)0x7fff001feeff = t307;
    *(uint8_t*)0x7fff001feefe = t308;
    *(uint8_t*)0x7fff001feefd = t309;
    *(uint8_t*)0x7fff001feefc = t310;
    *(uint8_t*)0x7fff001feefb = t311;
    *(uint8_t*)0x7fff001feefa = t312;
    *(uint8_t*)0x7fff001feef9 = t313;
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
    *(uint8_t*)0x7fff001fef0f = t314;
    *(uint8_t*)0x7fff001fef0e = t315;
    *(uint8_t*)0x7fff001fef0d = t316;
    *(uint8_t*)0x7fff001fef0c = t317;
    *(uint8_t*)0x7fff001fef0b = t318;
    *(uint8_t*)0x7fff001fef0a = t319;
    *(uint8_t*)0x7fff001fef09 = t320;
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
    *(uint8_t*)0x7fff001fef37 = t321;
    *(uint8_t*)0x7fff001fef36 = t322;
    *(uint8_t*)0x7fff001fef35 = t323;
    *(uint8_t*)0x7fff001fef34 = t324;
    *(uint8_t*)0x7fff001fef33 = t325;
    *(uint8_t*)0x7fff001fef32 = t326;
    *(uint8_t*)0x7fff001fef31 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef7f = t335;
    *(uint8_t*)0x7fff001fef7e = t336;
    *(uint8_t*)0x7fff001fef7d = t337;
    *(uint8_t*)0x7fff001fef7c = t338;
    *(uint8_t*)0x7fff001fef7b = t339;
    *(uint8_t*)0x7fff001fef7a = t340;
    *(uint8_t*)0x7fff001fef79 = t341;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t342;
    *(uint8_t*)0x7fff001fefbe = t343;
    *(uint8_t*)0x7fff001fefbd = t344;
    *(uint8_t*)0x7fff001fefbc = t345;
    *(uint8_t*)0x7fff001fefbb = t346;
    *(uint8_t*)0x7fff001fefba = t347;
    *(uint8_t*)0x7fff001fefb9 = t348;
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

    // 0x1803d612b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18107713a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd3;
    *(uint8_t*)0x7fff001fee46 = 0xd2;
    *(uint8_t*)0x7fff001fee45 = 0x37;
    *(uint8_t*)0x7fff001fee44 = 0xbe;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0xed;
    *(uint8_t*)0x7fff001fee41 = 0xd3;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181077148: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x3e;
    *(uint8_t*)0x7fff001fefde = 0xa9;
    *(uint8_t*)0x7fff001fefdd = 0xa7;
    *(uint8_t*)0x7fff001fefdc = 0x75;
    *(uint8_t*)0x7fff001fefdb = 0x3f;
    *(uint8_t*)0x7fff001fefda = 0xda;
    *(uint8_t*)0x7fff001fefd9 = 0x37;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18107715a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb9;
    *(uint8_t*)0x7fff001fefe6 = 0x48;
    *(uint8_t*)0x7fff001fefe5 = 0x2b;
    *(uint8_t*)0x7fff001fefe4 = 0x51;
    *(uint8_t*)0x7fff001fefe3 = 0x47;
    *(uint8_t*)0x7fff001fefe2 = 0x7c;
    *(uint8_t*)0x7fff001fefe1 = 0xbf;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18107716c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x2c;
    *(uint8_t*)0x7fff001fefee = 0x25;
    *(uint8_t*)0x7fff001fefed = 0x4f;
    *(uint8_t*)0x7fff001fefec = 0x41;
    *(uint8_t*)0x7fff001fefeb = 0x64;
    *(uint8_t*)0x7fff001fefea = 0x9c;
    *(uint8_t*)0x7fff001fefe9 = 0xae;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x181077181: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xce;
    *(uint8_t*)0x7fff001feff6 = 0xbf;
    *(uint8_t*)0x7fff001feff5 = 0x20;
    *(uint8_t*)0x7fff001feff4 = 0x75;
    *(uint8_t*)0x7fff001feff3 = 0xf;
    *(uint8_t*)0x7fff001feff2 = 0xc0;
    *(uint8_t*)0x7fff001feff1 = 0x42;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18041f887: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18041f8be: mov qword ptr [rbp - 0x310], r14
    *(uint8_t*)0x7fff001feb27 = t349;
    *(uint8_t*)0x7fff001feb26 = t350;
    *(uint8_t*)0x7fff001feb25 = t351;
    *(uint8_t*)0x7fff001feb24 = t352;
    *(uint8_t*)0x7fff001feb23 = t353;
    *(uint8_t*)0x7fff001feb22 = t354;
    *(uint8_t*)0x7fff001feb21 = t355;
    *(uint64_t*)0x7fff001feb20 = v2831;

    // 0x18041f8cd: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xce;
    *(uint8_t*)0x7fff001fed9e = 0xbf;
    *(uint8_t*)0x7fff001fed9d = 0x20;
    *(uint8_t*)0x7fff001fed9c = 0x75;
    *(uint8_t*)0x7fff001fed9b = 0xf;
    *(uint8_t*)0x7fff001fed9a = 0xc0;
    *(uint8_t*)0x7fff001fed99 = 0x42;
    *(uint64_t*)0x7fff001fed98 = v2858;

    // 0x18041f8ed: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x1417144655432f66;

    // 0x18041f8f6: mov dword ptr [rbp - 0x274], ebx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint32_t*)0x7fff001febbc = 0x1;

    // 0x18041f908: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x375526aba4d558d0;

    // 0x18041f90e: mov dword ptr [rbp - 0x218], ebx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x1;
    *(uint32_t*)0x7fff001fec18 = 0x1;

    // 0x18041f929: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x375526aba4d558cf;

    // 0x18041f930: mov qword ptr [rbp - 0x390], r10
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v2953;

    // 0x18041f945: mov qword ptr [rbp - 0x230], r11
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2833;

    // 0x18041f980: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3040;

    // 0x18041f99c: mov ecx, r14d
    *(bytes<0>*)<sym> = t356;

    // 0x18041f99f: and ecx, esi
    *(bytes<0>*)<sym> = t357;

    // 0x18041f9a1: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = t358;
    *(uint8_t*)0x7fff001feba2 = t359;
    *(uint8_t*)0x7fff001feba1 = t360;
    *(uint32_t*)0x7fff001feba0 = v3088;

    // 0x18041f9b9: lea edi, [rdx + r8]
    *(bytes<0>*)<sym> = t361;

    // 0x18041f9c3: and r9d, esi
    *(bytes<0>*)<sym> = t362;

    // 0x18041f9cb: add edi, edx
    *(bytes<0>*)<sym> = t363;

    // 0x18041f9cd: and edi, esi
    *(bytes<0>*)<sym> = t364;

    // 0x18041f9d5: mov qword ptr [rbp - 0x318], r8
    *(uint8_t*)0x7fff001feb1f = t365;
    *(uint8_t*)0x7fff001feb1e = t366;
    *(uint8_t*)0x7fff001feb1d = t367;
    *(uint8_t*)0x7fff001feb1c = t368;
    *(uint8_t*)0x7fff001feb1b = t369;
    *(uint8_t*)0x7fff001feb1a = t370;
    *(uint8_t*)0x7fff001feb19 = t371;
    *(uint64_t*)0x7fff001feb18 = v2934;

    // 0x18041f9e0: mov edx, edi
    *(bytes<0>*)<sym> = t372;

    // 0x18041f9e5: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t373;
    *(uint8_t*)0x7fff001fecb6 = t374;
    *(uint8_t*)0x7fff001fecb5 = t375;
    *(uint8_t*)0x7fff001fecb4 = t376;
    *(uint8_t*)0x7fff001fecb3 = t377;
    *(uint8_t*)0x7fff001fecb2 = t378;
    *(uint8_t*)0x7fff001fecb1 = t379;
    *(uint64_t*)0x7fff001fecb0 = v3167;

    // 0x18041f9ec: and edx, esi
    *(bytes<0>*)<sym> = t380;

    // 0x18041f9ee: mov dword ptr [rbp - 0x280], edx
    *(uint8_t*)0x7fff001febb3 = t381;
    *(uint8_t*)0x7fff001febb2 = t382;
    *(uint8_t*)0x7fff001febb1 = t383;
    *(uint32_t*)0x7fff001febb0 = v3190;

    // 0x18041f9f7: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3121;

    // 0x18041fa0f: cmp ecx, r9d
    *(bytes<0>*)<sym> = t384;

    // 0x18041fa15: lea ebx, [rdx + r10]
    *(bytes<0>*)<sym> = t385;

    // 0x18041fa1f: and esi, r15d
    *(bytes<0>*)<sym> = t386;

    // 0x18041fa24: cmp r9d, r13d
    *(bytes<0>*)<sym> = t387;

    // 0x18041fa2e: mov qword ptr [rbp - 0x398], r9
    *(uint8_t*)0x7fff001fea9f = 0xd3;
    *(uint8_t*)0x7fff001fea9e = 0xd2;
    *(uint8_t*)0x7fff001fea9d = 0x37;
    *(uint8_t*)0x7fff001fea9c = 0xbe;
    *(uint8_t*)0x7fff001fea9b = 0x37;
    *(uint8_t*)0x7fff001fea9a = 0xed;
    *(uint8_t*)0x7fff001fea99 = 0xd3;
    *(uint64_t*)0x7fff001fea98 = v3291;

    // 0x18041fa3a: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = t388;
    *(uint8_t*)0x7fff001febae = t389;
    *(uint8_t*)0x7fff001febad = t390;
    *(uint8_t*)0x7fff001febac = t391;
    *(uint8_t*)0x7fff001febab = t392;
    *(uint8_t*)0x7fff001febaa = t393;
    *(uint8_t*)0x7fff001feba9 = t394;
    *(uint64_t*)0x7fff001feba8 = v3304;

    // 0x18041fa46: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = t395;
    *(uint8_t*)0x7fff001feb36 = t396;
    *(uint8_t*)0x7fff001feb35 = t397;
    *(uint8_t*)0x7fff001feb34 = t398;
    *(uint8_t*)0x7fff001feb33 = t399;
    *(uint8_t*)0x7fff001feb32 = t400;
    *(uint8_t*)0x7fff001feb31 = t401;
    *(uint64_t*)0x7fff001feb30 = v3317;

    // 0x18041fa52: mov qword ptr [rbp - 0x3a0], r9
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x1;
    *(uint8_t*)0x7fff001fea93 = 0x7f;
    *(uint8_t*)0x7fff001fea92 = 0xff;
    *(uint8_t*)0x7fff001fea91 = 0xb6;
    *(uint64_t*)0x7fff001fea90 = v3330;

    // 0x18041fa5e: mov qword ptr [rbp - 0x388], r9
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3343;

    // 0x18041fa6a: mov qword ptr [rbp - 0x330], r15
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3356;

    // 0x18041fa76: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v3369;

    // 0x18041fa82: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3382;

    // 0x18041fa8e: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = t402;
    *(uint8_t*)0x7fff001fec26 = t403;
    *(uint8_t*)0x7fff001fec25 = t404;
    *(uint8_t*)0x7fff001fec24 = t405;
    *(uint8_t*)0x7fff001fec23 = t406;
    *(uint8_t*)0x7fff001fec22 = t407;
    *(uint8_t*)0x7fff001fec21 = t408;
    *(uint64_t*)0x7fff001fec20 = v3395;

    // 0x18041fa9d: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t409;
    *(uint8_t*)0x7fff001fec9e = t410;
    *(uint8_t*)0x7fff001fec9d = t411;
    *(uint8_t*)0x7fff001fec9c = t412;
    *(uint8_t*)0x7fff001fec9b = t413;
    *(uint8_t*)0x7fff001fec9a = t414;
    *(uint8_t*)0x7fff001fec99 = t415;
    *(uint64_t*)0x7fff001fec98 = v3408;

    // 0x18041faac: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3421;

    // 0x18041fabb: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = t416;
    *(uint8_t*)0x7fff001feb2e = t417;
    *(uint8_t*)0x7fff001feb2d = t418;
    *(uint8_t*)0x7fff001feb2c = t419;
    *(uint8_t*)0x7fff001feb2b = t420;
    *(uint8_t*)0x7fff001feb2a = t421;
    *(uint8_t*)0x7fff001feb29 = t422;
    *(uint64_t*)0x7fff001feb28 = v3434;

    // 0x18041faca: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t423;
    *(uint8_t*)0x7fff001fecfe = t424;
    *(uint8_t*)0x7fff001fecfd = t425;
    *(uint8_t*)0x7fff001fecfc = t426;
    *(uint8_t*)0x7fff001fecfb = t427;
    *(uint8_t*)0x7fff001fecfa = t428;
    *(uint8_t*)0x7fff001fecf9 = t429;
    *(uint64_t*)0x7fff001fecf8 = v3447;

    // 0x18041fad9: mov qword ptr [rbp - 0x3d8], r9
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v3460;

    // 0x18041fae8: mov qword ptr [rbp - 0x3d0], r9
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v3473;

    // 0x18041faf7: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x3e;
    *(uint8_t*)0x7fff001fec96 = 0xa9;
    *(uint8_t*)0x7fff001fec95 = 0xa7;
    *(uint8_t*)0x7fff001fec94 = 0x75;
    *(uint8_t*)0x7fff001fec93 = 0x3f;
    *(uint8_t*)0x7fff001fec92 = 0xda;
    *(uint8_t*)0x7fff001fec91 = 0x37;
    *(uint64_t*)0x7fff001fec90 = v3486;

    // 0x18041fb06: mov qword ptr [rbp - 0x1c8], r9
    *(uint64_t*)0x7fff001fec68 = v3499;

    // 0x18041fb23: add r8d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x18041fb26: add r8d, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x18041fb33: and eax, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x18041fb3a: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t433;
    *(uint8_t*)0x7fff001fedd6 = t434;
    *(uint8_t*)0x7fff001fedd5 = t435;
    *(uint8_t*)0x7fff001fedd4 = t436;
    *(uint8_t*)0x7fff001fedd3 = t437;
    *(uint8_t*)0x7fff001fedd2 = t438;
    *(uint8_t*)0x7fff001fedd1 = t439;
    *(uint64_t*)0x7fff001fedd0 = v3560;

    // 0x18041fb45: cmp edi, esi
    *(bytes<0>*)<sym> = t440;

    // 0x18041fb4d: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = t386;

    // 0x18041fb57: and edi, edx
    *(bytes<0>*)<sym> = t441;

    // 0x18041fb59: or edi, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x18041fb5c: cmp esi, eax
    *(bytes<0>*)<sym> = t443;

    // 0x18041fb5e: lea eax, [r14 + r11 + 0xfff]
    *(bytes<0>*)<sym> = t444;

    // 0x18041fb69: add eax, edi
    *(bytes<0>*)<sym> = t445;

    // 0x18041fb6d: movzx ecx, cl
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x18041fb70: add eax, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x18041fb86: mov qword ptr [rbp - 0x2a0], r13
    *(uint8_t*)0x7fff001feb97 = t449;
    *(uint8_t*)0x7fff001feb96 = t450;
    *(uint8_t*)0x7fff001feb95 = t451;
    *(uint8_t*)0x7fff001feb94 = t452;
    *(uint8_t*)0x7fff001feb93 = t453;
    *(uint8_t*)0x7fff001feb92 = t454;
    *(uint8_t*)0x7fff001feb91 = t455;
    *(uint64_t*)0x7fff001feb90 = v3692;

    // 0x18041fba4: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t456;
    *(uint8_t*)0x7fff001feb56 = t457;
    *(uint8_t*)0x7fff001feb55 = t458;
    *(uint8_t*)0x7fff001feb54 = t459;
    *(uint8_t*)0x7fff001feb53 = t460;
    *(uint8_t*)0x7fff001feb52 = t461;
    *(uint8_t*)0x7fff001feb51 = t462;
    *(uint64_t*)0x7fff001feb50 = v3722;

    // 0x18041fbb5: mov dword ptr [rbp - 0x2a8], eax
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x18041fbcf: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18041fbdf: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v3790;

    // 0x18041fbeb: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3810;

    // 0x18041fc07: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3851;

    // 0x18041fc11: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3788;

    // 0x18041fc22: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fc28: mov byte ptr [rbp - 0x74], dl
    *(uint8_t*)0x7fff001fedbc = 0x0;

    // 0x18041fc2b: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fc31: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3922;

    // 0x18041fc42: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3947;

    // 0x18041fc4b: mov byte ptr [rbp - 0x53], al
    *(uint8_t*)0x7fff001feddd = 0x0;

    // 0x18041fc53: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3979;

    // 0x18041fc75: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3847;

    // 0x18041fc7e: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18041fcab: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4124;

    // 0x18041fcc9: mov dword ptr [rbp - 0xf0], r13d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18041fcd6: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fce0: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fcf5: mov qword ptr [rbp - 0x3c8], r12
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x7f;
    *(uint8_t*)0x7fff001fea6c = 0xff;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x1f;
    *(uint8_t*)0x7fff001fea69 = 0xee;
    *(uint64_t*)0x7fff001fea68 = v2673;

    // 0x18041fd03: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fd0d: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fd30: mov byte ptr [rbp - 0x12], sil
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x18041fd3c: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x18041fd45: cmp bl, byte ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = 0x1;

    // 0x18041fd51: cmp sil, bl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x18041fd5d: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fd71: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fd89: mov byte ptr [rbp - 0x1f0], r10b
    *(uint8_t*)0x7fff001fec40 = 0x0;

    // 0x18041fd9b: cmp r10b, sil
    *(bytes<0>*)<sym> = 0xe1;

    // 0x18041fda6: cmp r10b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fdb3: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18041fdbb: mov qword ptr [rbp - 0x380], r9
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v4542;

    // 0x18041fdc6: mov dword ptr [rbp - 0x1e8], esi
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x18041fddd: mov dword ptr [rbp - 0x1ec], esi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x18041fe0e: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x18041fecd: mov byte ptr [rbp - 0x28], r15b
    *(uint8_t*)0x7fff001fee08 = 0x94;

    // 0x18041ff73: mov dword ptr [rbp - 0x120], ebx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x18041ff80: mov byte ptr [rbp - 0x160], r14b
    *(uint8_t*)0x7fff001fecd0 = 0x0;

    // 0x18041ffa5: mov byte ptr [rbp - 0x104], bl
    *(uint8_t*)0x7fff001fed2c = 0x0;

    // 0x18041ffb3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5179;

    // 0x18041ffd9: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18041ffea: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5284;

    // 0x180420007: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v5331;

    // 0x180420026: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042002d: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420030: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180420036: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5402;

    // 0x18042004e: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v5429;

    // 0x180420065: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5468;

    // 0x180420082: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5513;

    // 0x180420093: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5502;

    // 0x1804200a4: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v5533;

    // 0x1804200c4: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v5609;

    // 0x1804200e1: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804200ea: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420102: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042010c: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042012e: mov byte ptr [rbp - 0x7d], al
    *(uint8_t*)0x7fff001fedb3 = 0x0;

    // 0x180420131: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042013a: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420151: mov byte ptr [rbp - 0x7e], al
    *(uint8_t*)0x7fff001fedb2 = 0x0;

    // 0x180420154: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042015f: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042016d: cmp byte ptr [rbp - 4], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180420178: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420188: cmp sil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420199: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804201b5: mov dword ptr [rbp - 0x36c], ecx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x0;

    // 0x1804201c2: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v6030;

    // 0x1804201cd: mov dword ptr [rbp - 0x370], eax
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x1804201e1: mov dword ptr [rbp - 0x374], eax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint32_t*)0x7fff001feabc = 0x0;

    // 0x180420342: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6339;

    // 0x180420361: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0xfc0428c;

    // 0x180420374: mov byte ptr [rbp - 0x51], bl
    *(uint8_t*)0x7fff001feddf = 0x0;

    // 0x1804204aa: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1804204eb: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7025;

    // 0x180420522: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7098;

    // 0x18042055d: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7165;

    // 0x1804205af: cmp sil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804205bd: cmp bl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804205c3: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804205ce: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804205f5: mov dword ptr [rbp - 0x378], ecx
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x180420600: mov byte ptr [rbp - 0x7f], bl
    *(uint8_t*)0x7fff001fedb1 = 0x21;

    // 0x180420665: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18042066a: mov qword ptr [rbp - 0x328], rdx
    *(uint64_t*)0x7fff001feb08 = v7632;

    // 0x18042067e: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v7661;

    // 0x180420690: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7688;

    // 0x1804206a5: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v7720;

    // 0x1804206b9: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804206c4: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804206c8: mov byte ptr [rbp - 0x7c], dl
    *(uint8_t*)0x7fff001fedb4 = 0x0;

    // 0x1804206d9: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v7801;

    // 0x1804206e7: mov byte ptr [rbp - 0x52], dl
    *(uint8_t*)0x7fff001fedde = 0x0;

    // 0x1804206ef: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7837;

    // 0x180420705: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7871;

    // 0x180420713: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7891;

    // 0x180420744: mov qword ptr [rbp - 0x188], r14
    *(uint64_t*)0x7fff001feca8 = v7972;

    // 0x180420756: mov dword ptr [rbp - 0xd0], r13d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180420761: cmp dil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042076b: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420787: cmp bl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420791: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804207b1: mov byte ptr [rbp - 0x7a], dl
    *(uint8_t*)0x7fff001fedb6 = 0x0;

    // 0x1804207b4: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804207c7: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804207e1: mov byte ptr [rbp - 0x7b], cl
    *(uint8_t*)0x7fff001fedb5 = 0x0;

    // 0x1804207e4: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804207f0: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042080e: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x180420817: cmp cl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042081e: mov dword ptr [rbp - 0x364], r9d
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x180420832: cmp bl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420838: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180420846: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042086c: mov dword ptr [rbp - 0x360], edx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x180420883: mov dword ptr [rbp - 0x368], eax
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0x0;

    // 0x180420899: mov dword ptr [rbp - 0x35c], eax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x1804209e6: mov byte ptr [rbp - 0x130], r10b
    *(uint8_t*)0x7fff001fed00 = 0x0;

    // 0x180420a02: mov byte ptr [rbp - 0x13], r10b
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x180420a4a: mov dword ptr [rbp - 0x268], r11d
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x180420a7a: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v9084;

    // 0x180420a92: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9120;

    // 0x180420ab0: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420ab7: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420aba: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180420ac0: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9189;

    // 0x180420ad8: mov qword ptr [rbp - 0x320], rax
    *(uint64_t*)0x7fff001feb10 = v9216;

    // 0x180420af1: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v9255;

    // 0x180420b1a: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v9300;

    // 0x180420b28: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9320;

    // 0x180420b2c: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v9291;

    // 0x180420b65: mov qword ptr [rbp - 0x238], rax
    *(uint64_t*)0x7fff001febf8 = v9400;

    // 0x180420b84: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420b8c: test r15b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420ba6: cmp r10b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420bb0: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420bd6: mov byte ptr [rbp - 0x77], al
    *(uint8_t*)0x7fff001fedb9 = 0x0;

    // 0x180420bd9: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420be1: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420bf4: mov byte ptr [rbp - 0x78], al
    *(uint8_t*)0x7fff001fedb8 = 0x0;

    // 0x180420bf7: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420c02: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420c17: cmp byte ptr [rbp - 2], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180420c22: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420c32: cmp bl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420c40: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180420c5f: mov dword ptr [rbp - 0x350], ecx
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x180420c6c: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v9827;

    // 0x180420c77: mov dword ptr [rbp - 0x354], eax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x180420c8b: mov dword ptr [rbp - 0x358], eax
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x180420df0: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10129;

    // 0x180420e3d: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180420f93: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10774;

    // 0x180420ffd: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v10915;

    // 0x180421023: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421032: cmp cl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421038: test al, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180421053: mov qword ptr [rbp - 0x320], rdi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v11062;

    // 0x180421074: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421095: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11183;

    // 0x1804210a3: mov byte ptr [rbp - 0x79], dl
    *(uint8_t*)0x7fff001fedb7 = 0x21;

    // 0x180421103: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180421114: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v11402;

    // 0x180421134: mov dword ptr [rbp - 0x178], esi
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x180421144: mov qword ptr [rbp - 0x258], rcx
    *(uint64_t*)0x7fff001febd8 = v11464;

    // 0x18042114e: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v11482;

    // 0x1804211a4: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804211bc: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v11596;

    // 0x1804211cd: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804211d8: test r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804211fb: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421206: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421220: cmp byte ptr [rbp - 0x38], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421233: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042123d: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v11827;

    // 0x18042124a: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421261: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421270: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042128a: mov dword ptr [rbp - 0x170], r10d
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x180421298: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804212a6: test r10b, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804212b6: cmp dil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804212c5: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804212ea: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v12089;

    // 0x1804212f5: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12102;

    // 0x18042130a: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v12136;

    // 0x180421322: mov dword ptr [rbp - 0x34c], eax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x18042147b: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1804214bb: mov qword ptr [rbp - 0x298], rsi
    *(uint64_t*)0x7fff001feb98 = v12654;

    // 0x1804214c8: cmp al, byte ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804214d8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v12685;

    // 0x1804214e2: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12704;

    // 0x180421504: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12732;

    // 0x18042153a: mov dword ptr [rbp - 0x148], edi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180421562: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421570: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042157e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v12936;

    // 0x180421599: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v12975;

    // 0x1804215ae: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v13007;

    // 0x1804215f0: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804215ff: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421608: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421620: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042162b: test bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421649: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421652: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421667: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421673: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421684: cmp byte ptr [rbp - 0x128], 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180421699: cmp r8b, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804216a1: test dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804216b3: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804216d1: mov dword ptr [rbp - 0x348], esi
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x1804216df: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v13472;

    // 0x1804216e9: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v13485;

    // 0x1804216fd: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v13519;

    // 0x18042186e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13780;

    // 0x18042188d: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180421a15: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v14436;

    // 0x180421a45: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v14509;

    // 0x180421a7e: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14576;

    // 0x180421ad5: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421ae3: cmp bl, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421ae9: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x180421af4: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421b11: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180421bcf: mov qword ptr [rbp - 0x298], r8
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v15137;

    // 0x180421be6: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v15161;

    // 0x180421c59: mov dword ptr [rbp - 0x2d0], r10d
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x180421c67: mov dword ptr [rbp - 0x2d8], edx
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x180421c71: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v15379;

    // 0x180421c93: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v15421;

    // 0x180421ca1: mov dword ptr [rbp - 0x1a8], edi
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x180421cb2: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint64_t*)0x7fff001feb48 = v15466;

    // 0x180421cd0: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421cd3: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180421cda: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421cef: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v15550;

    // 0x180421cf8: mov byte ptr [rbp - 0xb4], al
    *(uint8_t*)0x7fff001fed7c = 0x0;

    // 0x180421d03: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15582;

    // 0x180421d44: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421d55: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421d5f: test r15b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421d82: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421d8d: test al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421db6: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421dce: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421de1: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421de7: mov byte ptr [rbp - 0x11], al
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x180421df3: test r13b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180421e12: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x1;

    // 0x180421e1a: cmp al, byte ptr [rbp - 6]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180421e23: cmp r9b, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180421e29: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16048;

    // 0x180421e37: cmp r14b, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x180421e5a: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x180421e63: mov dword ptr [rbp - 0x340], ecx
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x180421e7a: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x180421e91: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x18042200f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16653;

    // 0x18042203a: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v16702;

    // 0x180422045: mov byte ptr [rbp - 0x2c8], al
    *(uint8_t*)0x7fff001feb68 = 0x0;

    // 0x18042207c: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422082: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804220bc: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v16883;

    // 0x1804220d1: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v16915;

    // 0x18042211a: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422123: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422139: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422144: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422168: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042216e: mov byte ptr [rbp - 0x75], al
    *(uint8_t*)0x7fff001fedbb = 0x0;

    // 0x180422177: test sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042218c: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422190: mov byte ptr [rbp - 0x76], al
    *(uint8_t*)0x7fff001fedba = 0x0;

    // 0x18042219c: test r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804221ba: cmp al, byte ptr [rbp - 0x250]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804221c6: cmp r10b, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1804221d5: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1804221ea: mov dword ptr [rbp - 0x334], ecx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x1804221f4: mov dword ptr [rbp - 0x338], eax
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x1804221fe: mov qword ptr [rbp - 0x238], r9
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v17392;

    // 0x180422212: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x180422378: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17676;

    // 0x1804223a9: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18042252e: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18377;

    // 0x180422594: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18514;

    // 0x1804225bd: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804225ce: cmp r12b, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804225d5: test dl, 0x1f
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804225df: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422600: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18699;

    // 0x180422687: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v18911;

    // 0x18042273b: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180422746: cmp ecx, dword ptr [rbp - 0x2a8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804227d3: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v19388;

    // 0x18042280a: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v19361;

    // 0x180422820: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v19488;

    // 0x180422863: mov dword ptr [r8 + rcx], r10d
    *(uint32_t*)0x7fff001fea40 = 0x0;

    // 0x18042287d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2a80423acac8bef1;

    // 0x180422883: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v19605;

    // 0x1804228a3: add eax, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1804228aa: and eax, esi
    *(bytes<0>*)<sym> = t464;

    // 0x1804228ae: cmp eax, edx
    *(bytes<0>*)<sym> = t465;

    // 0x1804228ba: add edx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1804228bc: add esi, edx
    *(bytes<0>*)<sym> = t467;

    // 0x1804228ca: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t468;

    // 0x1804228d4: and edi, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1804228d6: not esi
    *(bytes<0>*)<sym> = t470;

    // 0x1804228da: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t471;

    // 0x1804228e3: or ecx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1804228e9: add ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x1804228eb: add ecx, 0xfff
    *(bytes<0>*)<sym> = t474;

    // 0x180422959: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18042296f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042298f: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v19988;

    // 0x1804229d1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v20062;

    // 0x1804229d9: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v19622;

    // 0x1804229e0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v20040;

    // 0x1804229ea: mov qword ptr [rbp - 0x228], rcx
    *(uint64_t*)0x7fff001fec08 = v20113;

    // 0x1804229f5: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v20132;

    // 0x180422a03: mov edx, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x180422a05: and edx, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x180422a0f: mov eax, esi
    *(bytes<0>*)<sym> = t477;

    // 0x180422a17: or eax, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x180422a1a: lea ebx, [rcx - 1]
    *(bytes<0>*)<sym> = t479;

    // 0x180422a20: and ebx, r15d
    *(bytes<0>*)<sym> = t480;

    // 0x180422a25: cmp ebx, r15d
    *(bytes<0>*)<sym> = t481;

    // 0x180422a2e: cmp edx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x180422a33: add esi, edi
    *(bytes<0>*)<sym> = t483;

    // 0x180422a35: add r8d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x180422a3b: sub r8d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x180422a3e: sub r8d, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x180422a48: and r13d, 0x3ffffff
    *(bytes<0>*)<sym> = t487;

    // 0x180422a58: and edx, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x180422a5b: and ebx, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x180422a67: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t490;

    // 0x180422a71: and r8d, edi
    *(bytes<0>*)<sym> = t491;

    // 0x180422a7b: cmp edx, edi
    *(bytes<0>*)<sym> = t492;

    // 0x180422a81: or esi, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x180422a84: add eax, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x180422a86: neg eax
    *(bytes<0>*)<sym> = t495;

    // 0x180422a8a: test eax, 0x3fffc01
    *(bytes<0>*)<sym> = t496;

    // 0x180422a93: and edi, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x180422a97: cmp ebx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x180422a9c: or eax, edi
    *(bytes<0>*)<sym> = t499;

    // 0x180422a9e: sub esi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x180422ab4: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t501;
    *(uint8_t*)0x7fff001fec8e = t502;
    *(uint8_t*)0x7fff001fec8d = t503;
    *(uint8_t*)0x7fff001fec8c = t504;
    *(uint8_t*)0x7fff001fec8b = t505;
    *(uint8_t*)0x7fff001fec8a = t506;
    *(uint8_t*)0x7fff001fec89 = t507;
    *(uint64_t*)0x7fff001fec88 = v20454;

    // 0x180422aed: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v20513;

    // 0x180422af8: mov qword ptr [rbp - 0x220], r10
    *(uint64_t*)0x7fff001fec10 = v20532;

    // 0x180422b06: lea r8d, [rdx + 0x10f0]
    *(bytes<0>*)<sym> = t508;

    // 0x180422b0d: and r8d, r15d
    *(bytes<0>*)<sym> = t509;

    // 0x180422b16: cmp r8d, esi
    *(bytes<0>*)<sym> = t510;

    // 0x180422b20: mov eax, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x180422b23: adc eax, 0
    *(bytes<0>*)<sym> = t512;

    // 0x180422b2f: and ecx, r15d
    *(bytes<0>*)<sym> = t513;

    // 0x180422b38: cmp ecx, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x180422b3e: mov eax, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x180422b44: movzx eax, ax
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x180422b51: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v20649;

    // 0x180422b55: lea r8d, [rdx + 0x1028]
    *(bytes<0>*)<sym> = t525;

    // 0x180422b5c: and r8d, r15d
    *(bytes<0>*)<sym> = t526;

    // 0x180422b5f: cmp r8d, esi
    *(bytes<0>*)<sym> = t527;

    // 0x180422b65: adc edx, 0
    *(bytes<0>*)<sym> = t528;

    // 0x180422b71: and eax, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x180422b74: cmp eax, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x180422b7a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t531;
    *(uint8_t*)0x7fff001fedd6 = t532;
    *(uint8_t*)0x7fff001fedd5 = t533;
    *(uint8_t*)0x7fff001fedd4 = t534;
    *(uint8_t*)0x7fff001fedd3 = t535;
    *(uint8_t*)0x7fff001fedd2 = t536;
    *(uint8_t*)0x7fff001fedd1 = t537;
    *(uint64_t*)0x7fff001fedd0 = v20729;

    // 0x180422c26: movzx ecx, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x180422c50: mov qword ptr [rbp - 0x180], r13
    *(uint64_t*)0x7fff001fecb0 = v20973;

    // 0x180422c66: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v21002;

    // 0x180422cc7: mov qword ptr [rbp - 0x2e0], rbx
    *(uint8_t*)0x7fff001feb57 = 0xc9;
    *(uint8_t*)0x7fff001feb56 = 0x3b;
    *(uint8_t*)0x7fff001feb55 = 0x60;
    *(uint8_t*)0x7fff001feb54 = 0xca;
    *(uint8_t*)0x7fff001feb53 = 0x6e;
    *(uint8_t*)0x7fff001feb52 = 0x5a;
    *(uint8_t*)0x7fff001feb51 = 0x63;
    *(uint64_t*)0x7fff001feb50 = v21099;

    // 0x180422cdb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v21119;

    // 0x180422ce4: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0xc9;
    *(uint8_t*)0x7fff001feb5e = 0xee;
    *(uint8_t*)0x7fff001feb5d = 0xbf;
    *(uint8_t*)0x7fff001feb5c = 0xd7;
    *(uint8_t*)0x7fff001feb5b = 0x5a;
    *(uint8_t*)0x7fff001feb5a = 0x74;
    *(uint8_t*)0x7fff001feb59 = 0x3e;
    *(uint64_t*)0x7fff001feb58 = v21145;

    // 0x180422d33: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x40;
    *(uint8_t*)0x7fff001feb66 = 0x3a;
    *(uint8_t*)0x7fff001feb65 = 0x5f;
    *(uint8_t*)0x7fff001feb64 = 0xae;
    *(uint8_t*)0x7fff001feb63 = 0x8e;
    *(uint8_t*)0x7fff001feb62 = 0x43;
    *(uint8_t*)0x7fff001feb61 = 0xec;
    *(uint64_t*)0x7fff001feb60 = v21234;

    // 0x180422dbf: mov qword ptr [rbp - 0x290], r13
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v21384;

    // 0x180422dee: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t540;
    *(uint8_t*)0x7fff001fede6 = t541;
    *(uint8_t*)0x7fff001fede5 = t542;
    *(uint8_t*)0x7fff001fede4 = t543;
    *(uint8_t*)0x7fff001fede3 = t544;
    *(uint8_t*)0x7fff001fede2 = t545;
    *(uint8_t*)0x7fff001fede1 = t546;
    *(uint64_t*)0x7fff001fede0 = v21435;

    // 0x180422e09: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t547;
    *(uint8_t*)0x7fff001fedd6 = t548;
    *(uint8_t*)0x7fff001fedd5 = t549;
    *(uint8_t*)0x7fff001fedd4 = t550;
    *(uint8_t*)0x7fff001fedd3 = t551;
    *(uint8_t*)0x7fff001fedd2 = t552;
    *(uint8_t*)0x7fff001fedd1 = t553;
    *(uint64_t*)0x7fff001fedd0 = v21473;

    // 0x180422e15: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v21493;

    // 0x180422e22: mov dword ptr [rbp - 0xa0], edi
    *(uint32_t*)0x7fff001fed90 = t554;

    // 0x180422e69: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t555;
    *(uint8_t*)0x7fff001fedfe = t556;
    *(uint8_t*)0x7fff001fedfd = t557;
    *(uint8_t*)0x7fff001fedfc = t558;
    *(uint8_t*)0x7fff001fedfb = t559;
    *(uint8_t*)0x7fff001fedfa = t560;
    *(uint8_t*)0x7fff001fedf9 = t561;
    *(uint64_t*)0x7fff001fedf8 = v21600;

    // 0x180422ea0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21664;

    // 0x180422eb9: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fea47 = t562;
    *(uint8_t*)0x7fff001fea46 = t563;
    *(uint8_t*)0x7fff001fea45 = t564;
    *(uint8_t*)0x7fff001fea44 = t565;
    *(uint8_t*)0x7fff001fea43 = t566;
    *(uint8_t*)0x7fff001fea42 = t567;
    *(uint8_t*)0x7fff001fea41 = t568;
    *(uint64_t*)0x7fff001fea40 = v21681;

    // 0x180422ecf: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fea47 = t569;
    *(uint8_t*)0x7fff001fea46 = t570;
    *(uint8_t*)0x7fff001fea45 = t571;
    *(uint8_t*)0x7fff001fea44 = t572;
    *(uint8_t*)0x7fff001fea43 = t573;
    *(uint8_t*)0x7fff001fea42 = t574;
    *(uint8_t*)0x7fff001fea41 = t575;
    *(uint64_t*)0x7fff001fea40 = v21694;

    // 0x180422f35: and r13d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t576;

    // 0x180422f3c: mov qword ptr [rbp - 0x288], r13
    *(uint8_t*)0x7fff001febaf = t577;
    *(uint8_t*)0x7fff001febae = t578;
    *(uint8_t*)0x7fff001febad = t579;
    *(uint8_t*)0x7fff001febac = t580;
    *(uint8_t*)0x7fff001febab = t581;
    *(uint8_t*)0x7fff001febaa = t582;
    *(uint8_t*)0x7fff001feba9 = t583;
    *(uint64_t*)0x7fff001feba8 = v21806;

    // 0x180422f57: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = t584;
    *(uint8_t*)0x7fff001fec0e = t585;
    *(uint8_t*)0x7fff001fec0d = t586;
    *(uint8_t*)0x7fff001fec0c = t587;
    *(uint8_t*)0x7fff001fec0b = t588;
    *(uint8_t*)0x7fff001fec0a = t589;
    *(uint8_t*)0x7fff001fec09 = t590;
    *(uint64_t*)0x7fff001fec08 = v21837;

    // 0x180422f79: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t591;
    *(uint8_t*)0x7fff001fec6e = t592;
    *(uint8_t*)0x7fff001fec6d = t593;
    *(uint8_t*)0x7fff001fec6c = t594;
    *(uint8_t*)0x7fff001fec6b = t595;
    *(uint8_t*)0x7fff001fec6a = t596;
    *(uint8_t*)0x7fff001fec69 = t597;
    *(uint64_t*)0x7fff001fec68 = v21879;

    // 0x180422fa4: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v21933;

    // 0x180422fbc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t598;
    *(uint8_t*)0x7fff001fee26 = t599;
    *(uint8_t*)0x7fff001fee25 = t600;
    *(uint8_t*)0x7fff001fee24 = t601;
    *(uint8_t*)0x7fff001fee23 = t602;
    *(uint8_t*)0x7fff001fee22 = t603;
    *(uint8_t*)0x7fff001fee21 = t604;
    *(uint64_t*)0x7fff001fee20 = v21956;

    // 0x180422fcf: cmp rbx, rax
    *(bytes<0>*)<sym> = t605;

    // 0x180422fd5: mov ebx, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x180423005: and ebx, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x180423008: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = t608;
    *(uint8_t*)0x7fff001fed92 = t609;
    *(uint8_t*)0x7fff001fed91 = t610;
    *(uint32_t*)0x7fff001fed90 = v22053;

    // 0x18042300e: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t611;
    *(uint8_t*)0x7fff001fec8e = t612;
    *(uint8_t*)0x7fff001fec8d = t613;
    *(uint8_t*)0x7fff001fec8c = t614;
    *(uint8_t*)0x7fff001fec8b = t615;
    *(uint8_t*)0x7fff001fec8a = t616;
    *(uint8_t*)0x7fff001fec89 = t617;
    *(uint64_t*)0x7fff001fec88 = v21905;

    // 0x180423024: cmp rsi, rax
    *(bytes<0>*)<sym> = t618;

    // 0x18042302a: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = t619;

    // 0x18042303d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t620;
    *(uint8_t*)0x7fff001fee16 = t621;
    *(uint8_t*)0x7fff001fee15 = t622;
    *(uint8_t*)0x7fff001fee14 = t623;
    *(uint8_t*)0x7fff001fee13 = t624;
    *(uint8_t*)0x7fff001fee12 = t625;
    *(uint8_t*)0x7fff001fee11 = t626;
    *(uint64_t*)0x7fff001fee10 = v21715;

    // 0x180423074: cmp rsi, rax
    *(bytes<0>*)<sym> = t627;

    // 0x18042307a: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v22202;

    // 0x180423137: mov qword ptr [rbp - 0x280], rbx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v22397;

    // 0x18042314f: and esi, dword ptr [rbp - 0x1b0]
    *(bytes<0>*)<sym> = t628;

    // 0x180423155: and esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t629;

    // 0x18042315b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t630;
    *(uint8_t*)0x7fff001fed4e = t631;
    *(uint8_t*)0x7fff001fed4d = t632;
    *(uint8_t*)0x7fff001fed4c = t633;
    *(uint8_t*)0x7fff001fed4b = t634;
    *(uint8_t*)0x7fff001fed4a = t635;
    *(uint8_t*)0x7fff001fed49 = t636;
    *(uint64_t*)0x7fff001fed48 = v22437;

    // 0x18042317d: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t637;
    *(uint8_t*)0x7fff001fec86 = t638;
    *(uint8_t*)0x7fff001fec85 = t639;
    *(uint8_t*)0x7fff001fec84 = t640;
    *(uint8_t*)0x7fff001fec83 = t641;
    *(uint8_t*)0x7fff001fec82 = t642;
    *(uint8_t*)0x7fff001fec81 = t643;
    *(uint64_t*)0x7fff001fec80 = v22470;

    // 0x1804231ac: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22520;

    // 0x1804231ea: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t644;
    *(uint8_t*)0x7fff001fedee = t645;
    *(uint8_t*)0x7fff001feded = t646;
    *(uint8_t*)0x7fff001fedec = t647;
    *(uint8_t*)0x7fff001fedeb = t648;
    *(uint8_t*)0x7fff001fedea = t649;
    *(uint8_t*)0x7fff001fede9 = t650;
    *(uint64_t*)0x7fff001fede8 = v22602;

    // 0x180423237: cmp rax, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x18042323e: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v22695;

    // 0x180423287: cmp r9, rax
    *(bytes<0>*)<sym> = t652;

    // 0x18042329a: mov byte ptr [rbp - 0x1d8], bl
    *(uint8_t*)0x7fff001fec58 = t653;
    *(uint8_t*)0x7fff001fec58 = t653;

    // 0x1804232c1: mov eax, r10d
    *(bytes<0>*)<sym> = t654;

    // 0x1804232d8: cmp r9, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x1804232de: mov ebx, edx
    *(bytes<0>*)<sym> = t656;

    // 0x1804232e0: mov dword ptr [rbp - 0x1d4], edx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = t657;
    *(uint32_t*)0x7fff001fec5c = t656;

    // 0x180423303: movzx esi, al
    *(bytes<0>*)<sym> = t658;
    *(bytes<0>*)<sym> = t659;
```
