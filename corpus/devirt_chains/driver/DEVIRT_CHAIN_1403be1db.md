# Devirtualized pseudocode — chain driver_1403be1db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403be1db` |
| seed | `0x380a09970bc05ca8` |
| insns_emulated | `2175` |
| expected_insns | `2114` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a7f03` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1883 |
| raw mem_writes | 2518 |
| stmts after lifting | 4401 |
| constant-only writes before fold | 2976 |
| constant-only writes after fold  | 2976 |
| byte-stores coalesced | 250 |
| stmts killed by DCE | 1760 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff240
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2820)
    t2 = (v2848 * v2821)
    t3 = (v2901 - v2850)
    t4 = (v2917 + v2850)
    t5 = (v2925 + v2946)
    t6 = (v3200 * v2821)
    t7 = (v3208 - v3204)
    t8 = (v3224 + v3204)
    t9 = (v3232 + v3242)
   t10 = (v3282 * v3202)
   t11 = (v3288 - v3284)
   t12 = (v3304 + v3284)
   t13 = (v3312 + v3320)
   t14 = (v3351 * v3202)
   t15 = (v3334 + v3353)
   t16 = (v3359 - v3366)
   t17 = (v3382 + v3374)
   t18 = (v3433 - v3353)
   t19 = (v3441 - v3392)
   t20 = (v3366 + v2794)
   t21 = (v3457 + v3392)
   t22 = (v3606 * v3202)
   t23 = (v3629 + v3614)
   t24 = (v3637 - v3645)
   t25 = (v3659 + v3651)
   t26 = concat(extract<63:8>(v3614), 0x0)
   t27 = (v4097 * v3202)
   t28 = (v4115 + v4123)
   t29 = -(v6158)
   t30 = (v6237 - v6239)
   t31 = concat(extract<63:8>(v6227), 0x1)
   t32 = concat(extract<63:8>(v6227), 0x0)
   t33 = (v6690 - v6681)
   t34 = (v6702 & v6700)
   t35 = (v6711 & v6700)
   t36 = (v6729 >> 0x24)
   t37 = zext<?>(v6740)
   t38 = zext<?>(v6756)
   t39 = (v6700 & v6692)
   t40 = zext<?>(v6780)
   t41 = (v6781 << 0x24)
   t42 = (v6789 | v6765)
   t43 = (v6803 - v6796)
   t44 = (v6688 & v6817)
   t45 = (v6835 >> 0x22)
   t46 = zext<?>(v6853)
   t47 = zext<?>(v6869)
   t48 = (v6692 & v6817)
   t49 = zext<?>(v6893)
   t50 = (v6894 << 0x22)
   t51 = (v6902 | v6878)
   t52 = (v6916 - v6796)
   t53 = (v6918 - v6813)
   t54 = (v6940 + v6796)
   t55 = (v6992 | v6999)
   t56 = -(v6679)
   t57 = (v7118 + v6679)
   t58 = (v6909 - v7122)
   t59 = concat(extract<63:8>(v6979), ~(extract<7:0>(v2820)))
   t60 = concat(extract<63:8>(v6979), (~(extract<7:0>(v2820)) | 0x1))
   t61 = zext<?>(v7217)
   t62 = -(v7305)
   t63 = zext<?>(v7766)
   t64 = zext<?>(v7827)
   t65 = zext<?>(v7978)
   t66 = zext<?>(v8039)
   t67 = zext<?>(v8370)
   t68 = zext<?>(v8461)
   t69 = (v12222 - v12215)
   t70 = (v12224 + v12241)
   t71 = (v12241 - v12245)
   t72 = (v12289 - v12215)
   t73 = (v12274 + v12291)
   t74 = (v12328 + v12291)
   t75 = (v12281 + v12224)
   t76 = (v12245 + v12215)
   t77 = (v12453 + v12445)
   t78 = (v12506 - v12499)
   t79 = (v12508 + v12516)
   t80 = -(v12539)
   t81 = (v12545 - v12499)
   t82 = (v12553 + v12516)
   t83 = (v12539 + v12499)
   t84 = (v12632 + v12624)
   t85 = (v12665 | v12667)
   t86 = (v12270 + v12667)
   t87 = (v12676 - v12669)
   t88 = (v12697 - v12690)
   t89 = (v12699 + v12729)
   t90 = (v12678 & v12737)
   t91 = (v12755 >> 0x22)
   t92 = zext<?>(v12775)
   t93 = zext<?>(v12791)
   t94 = (v12680 & v12737)
   t95 = zext<?>(v12815)
   t96 = (v12816 << 0x22)
   t97 = (v12824 + v12800)
   t98 = zext<?>(v12841)
   t99 = zext<?>(v12849)
  t100 = zext<?>(v12856)
  t101 = (v12729 - v12733)
  t102 = (v12873 - v12690)
  t103 = (v12831 + v12875)
  t104 = zext<?>(v12917)
  t105 = zext<?>(v12925)
  t106 = (v12951 >> 0x1a)
  t107 = zext<?>(v12960)
  t108 = zext<?>(v12963)
  t109 = concat(0x0, (((~(v12980) & ~(v12984)) == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((~(v12997) & ~(v13001)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v13005)
  t112 = zext<?>(v13016)
  t113 = zext<?>(v13024)
  t114 = zext<?>(v13033)
  t115 = zext<?>(v13042)
  t116 = (v13034 << 0x1a)
  t117 = (v12926 | v13050)
  t118 = (v12852 >> 0x34)
  t119 = zext<?>(v13091)
  t120 = concat(0x0, (((~(v13108) & ~(v13112)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v13116)
  t122 = concat(0x0, ((v13137 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v13141)
  t124 = zext<?>(v13149)
  t125 = concat(0x0, (((~(v13166) & ~(v13170)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v13191)
  t127 = zext<?>(v13200)
  t128 = concat(0x0, ((v13221 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v13225)
  t130 = zext<?>(v13233)
  t131 = zext<?>(v13241)
  t132 = zext<?>(v13250)
  t133 = zext<?>(v13259)
  t134 = zext<?>(v13268)
  t135 = (v13277 & v13057)
  t136 = (v13279 + v12875)
  t137 = (v13269 << 0x34)
  t138 = (v13286 + v13294)
  t139 = (v12865 + v12699)
  t140 = (v12733 + v12690)
  t141 = (v13371 + v13363)
  t142 = concat(extract<63:8>(v13387), 0x0)
  t143 = concat(extract<63:8>(v13387), 0x1)
  t144 = (v13880 - v13874)
  t145 = (v13864 - v13874)
  t146 = extract<63:56>(v2048)
  t147 = extract<55:48>(v2048)
  t148 = extract<47:40>(v2048)
  t149 = extract<39:32>(v2048)
  t150 = extract<31:24>(v2048)
  t151 = extract<23:16>(v2048)
  t152 = extract<15:8>(v2048)
  t153 = extract<63:56>(v2050)
  t154 = extract<55:48>(v2050)
  t155 = extract<47:40>(v2050)
  t156 = extract<39:32>(v2050)
  t157 = extract<31:24>(v2050)
  t158 = extract<23:16>(v2050)
  t159 = extract<15:8>(v2050)
  t160 = extract<63:56>(v2054)
  t161 = extract<55:48>(v2054)
  t162 = extract<47:40>(v2054)
  t163 = extract<39:32>(v2054)
  t164 = extract<31:24>(v2054)
  t165 = extract<23:16>(v2054)
  t166 = extract<15:8>(v2054)
  t167 = extract<63:56>(v2058)
  t168 = extract<55:48>(v2058)
  t169 = extract<47:40>(v2058)
  t170 = extract<39:32>(v2058)
  t171 = extract<31:24>(v2058)
  t172 = extract<23:16>(v2058)
  t173 = extract<15:8>(v2058)
  t174 = extract<63:56>(v2056)
  t175 = extract<55:48>(v2056)
  t176 = extract<47:40>(v2056)
  t177 = extract<39:32>(v2056)
  t178 = extract<31:24>(v2056)
  t179 = extract<23:16>(v2056)
  t180 = extract<15:8>(v2056)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2053)
  t189 = extract<55:48>(v2053)
  t190 = extract<47:40>(v2053)
  t191 = extract<39:32>(v2053)
  t192 = extract<31:24>(v2053)
  t193 = extract<23:16>(v2053)
  t194 = extract<15:8>(v2053)
  t195 = extract<63:56>(v2055)
  t196 = extract<55:48>(v2055)
  t197 = extract<47:40>(v2055)
  t198 = extract<39:32>(v2055)
  t199 = extract<31:24>(v2055)
  t200 = extract<23:16>(v2055)
  t201 = extract<15:8>(v2055)
  t202 = extract<63:56>(v2057)
  t203 = extract<55:48>(v2057)
  t204 = extract<47:40>(v2057)
  t205 = extract<39:32>(v2057)
  t206 = extract<31:24>(v2057)
  t207 = extract<23:16>(v2057)
  t208 = extract<15:8>(v2057)
  t209 = extract<63:56>(v2403)
  t210 = extract<55:48>(v2403)
  t211 = extract<47:40>(v2403)
  t212 = extract<39:32>(v2403)
  t213 = extract<31:24>(v2403)
  t214 = extract<23:16>(v2403)
  t215 = extract<15:8>(v2403)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2796)
  t231 = extract<55:48>(v2796)
  t232 = extract<47:40>(v2796)
  t233 = extract<39:32>(v2796)
  t234 = extract<31:24>(v2796)
  t235 = extract<23:16>(v2796)
  t236 = extract<15:8>(v2796)
  t237 = (extract<31:0>(v2796) >> 0x1f)
  t238 = extract<63:56>(v2969)
  t239 = extract<55:48>(v2969)
  t240 = extract<47:40>(v2969)
  t241 = extract<39:32>(v2969)
  t242 = extract<31:24>(v2969)
  t243 = extract<23:16>(v2969)
  t244 = extract<15:8>(v2969)
  t245 = extract<63:56>(v2982)
  t246 = extract<55:48>(v2982)
  t247 = extract<47:40>(v2982)
  t248 = extract<39:32>(v2982)
  t249 = extract<31:24>(v2982)
  t250 = extract<23:16>(v2982)
  t251 = extract<15:8>(v2982)
  t252 = extract<63:56>(v3008)
  t253 = extract<55:48>(v3008)
  t254 = extract<47:40>(v3008)
  t255 = extract<39:32>(v3008)
  t256 = extract<31:24>(v3008)
  t257 = extract<23:16>(v3008)
  t258 = extract<15:8>(v3008)
  t259 = extract<63:56>(v3021)
  t260 = extract<55:48>(v3021)
  t261 = extract<47:40>(v3021)
  t262 = extract<39:32>(v3021)
  t263 = extract<31:24>(v3021)
  t264 = extract<23:16>(v3021)
  t265 = extract<15:8>(v3021)
  t266 = extract<63:56>(v3073)
  t267 = extract<55:48>(v3073)
  t268 = extract<47:40>(v3073)
  t269 = extract<39:32>(v3073)
  t270 = extract<31:24>(v3073)
  t271 = extract<23:16>(v3073)
  t272 = extract<15:8>(v3073)
  t273 = extract<63:56>(v3099)
  t274 = extract<55:48>(v3099)
  t275 = extract<47:40>(v3099)
  t276 = extract<39:32>(v3099)
  t277 = extract<31:24>(v3099)
  t278 = extract<23:16>(v3099)
  t279 = extract<15:8>(v3099)
  t280 = extract<63:56>(v3112)
  t281 = extract<55:48>(v3112)
  t282 = extract<47:40>(v3112)
  t283 = extract<39:32>(v3112)
  t284 = extract<31:24>(v3112)
  t285 = extract<23:16>(v3112)
  t286 = extract<15:8>(v3112)
  t287 = extract<63:56>(v3125)
  t288 = extract<55:48>(v3125)
  t289 = extract<47:40>(v3125)
  t290 = extract<39:32>(v3125)
  t291 = extract<31:24>(v3125)
  t292 = extract<23:16>(v3125)
  t293 = extract<15:8>(v3125)
  t294 = extract<63:56>(v3164)
  t295 = extract<55:48>(v3164)
  t296 = extract<47:40>(v3164)
  t297 = extract<39:32>(v3164)
  t298 = extract<31:24>(v3164)
  t299 = extract<23:16>(v3164)
  t300 = extract<15:8>(v3164)
  t301 = extract<63:56>(v3202)
  t302 = extract<55:48>(v3202)
  t303 = extract<47:40>(v3202)
  t304 = extract<39:32>(v3202)
  t305 = extract<31:24>(v2820)
  t306 = extract<23:16>(v2820)
  t307 = extract<15:8>(v2820)
  t308 = extract<63:56>(v6227)
  t309 = extract<55:48>(v6227)
  t310 = extract<47:40>(v6227)
  t311 = extract<39:32>(v6227)
  t312 = extract<31:24>(v6227)
  t313 = extract<23:16>(v6227)
  t314 = extract<15:8>(v6227)
  t315 = extract<63:56>(v6373)
  t316 = extract<55:48>(v6373)
  t317 = extract<47:40>(v6373)
  t318 = extract<39:32>(v6373)
  t319 = extract<31:24>(v6373)
  t320 = extract<23:16>(v6373)
  t321 = extract<15:8>(v6373)
  t322 = extract<31:0>(v6731)
  t323 = (v6713 - v6704)
  t324 = (extract<31:0>(v6731) + zext<?>(v6750))
  t325 = (v6713 - v6765)
  t326 = (v6756 - (v6740 + zext<?>(v6774)))
  t327 = extract<31:0>(v6837)
  t328 = (extract<31:0>(v6837) + zext<?>(v6863))
  t329 = (v6828 - v6878)
  t330 = (v6869 - (v6853 + zext<?>(v6887)))
  t331 = extract<63:56>(v6948)
  t332 = extract<55:48>(v6948)
  t333 = extract<47:40>(v6948)
  t334 = extract<39:32>(v6948)
  t335 = extract<31:24>(v6948)
  t336 = extract<23:16>(v6948)
  t337 = extract<15:8>(v6948)
  t338 = extract<63:56>(v7142)
  t339 = extract<55:48>(v7142)
  t340 = extract<47:40>(v7142)
  t341 = extract<39:32>(v7142)
  t342 = extract<31:24>(v7142)
  t343 = extract<23:16>(v7142)
  t344 = extract<15:8>(v7142)
  t345 = (~(extract<7:0>(v2820)) | 0x1)
  t346 = zext<?>(v7216)
  t347 = extract<63:56>(v7319)
  t348 = extract<55:48>(v7319)
  t349 = extract<47:40>(v7319)
  t350 = extract<39:32>(v7319)
  t351 = extract<31:24>(v7319)
  t352 = extract<23:16>(v7319)
  t353 = extract<15:8>(v7319)
  t354 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7328, v7329, v7330, v7331, v7332, v7333, v7334, v7335)
  t355 = concat(v7269, v7270, v7271, v7272, v7273, v7274, v7275, v7276, v7197, v7198, v7199, v7200, v7201, v7202, v7203, v7204)
  t356 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t357 = concat(v6957, v6958, v6959, v6960, v6961, v6962, v6963, v6964, v6667, v6668, v6669, v6670, v6671, v6672, v6673, v6674)
  t358 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v6382, v6383, v6384, v6385, v6386, v6387, v6388, v6389)
  t359 = concat(v6272, v6273, v6274, v6275, v6276, v6277, v6278, v6279, v6261, v6262, v6263, v6264, v6265, v6266, v6267, v6268)
  t360 = extract<63:56>(v7676)
  t361 = extract<55:48>(v7676)
  t362 = extract<47:40>(v7676)
  t363 = extract<39:32>(v7676)
  t364 = extract<31:24>(v7676)
  t365 = extract<23:16>(v7676)
  t366 = extract<15:8>(v7676)
  t367 = extract<63:56>(v9271)
  t368 = extract<55:48>(v9271)
  t369 = extract<47:40>(v9271)
  t370 = extract<39:32>(v9271)
  t371 = extract<31:24>(v9271)
  t372 = extract<23:16>(v9271)
  t373 = extract<15:8>(v9271)
  t374 = extract<63:56>(v9284)
  t375 = extract<55:48>(v9284)
  t376 = extract<47:40>(v9284)
  t377 = extract<39:32>(v9284)
  t378 = extract<31:24>(v9284)
  t379 = extract<23:16>(v9284)
  t380 = extract<15:8>(v9284)
  t381 = extract<63:56>(v9349)
  t382 = extract<55:48>(v9349)
  t383 = extract<47:40>(v9349)
  t384 = extract<39:32>(v9349)
  t385 = extract<31:24>(v9349)
  t386 = extract<23:16>(v9349)
  t387 = extract<15:8>(v9349)
  t388 = extract<63:56>(v9375)
  t389 = extract<55:48>(v9375)
  t390 = extract<47:40>(v9375)
  t391 = extract<39:32>(v9375)
  t392 = extract<31:24>(v9375)
  t393 = extract<23:16>(v9375)
  t394 = extract<15:8>(v9375)
  t395 = extract<63:56>(v9388)
  t396 = extract<55:48>(v9388)
  t397 = extract<47:40>(v9388)
  t398 = extract<39:32>(v9388)
  t399 = extract<31:24>(v9388)
  t400 = extract<23:16>(v9388)
  t401 = extract<15:8>(v9388)
  t402 = extract<63:56>(v9429)
  t403 = extract<55:48>(v9429)
  t404 = extract<47:40>(v9429)
  t405 = extract<39:32>(v9429)
  t406 = extract<31:24>(v9429)
  t407 = extract<23:16>(v9429)
  t408 = extract<15:8>(v9429)
  t409 = extract<63:56>(v12478)
  t410 = extract<55:48>(v12478)
  t411 = extract<47:40>(v12478)
  t412 = extract<39:32>(v12478)
  t413 = extract<31:24>(v12478)
  t414 = extract<23:16>(v12478)
  t415 = extract<15:8>(v12478)
  t416 = extract<63:56>(v12646)
  t417 = extract<55:48>(v12646)
  t418 = extract<47:40>(v12646)
  t419 = extract<39:32>(v12646)
  t420 = extract<31:24>(v12646)
  t421 = extract<23:16>(v12646)
  t422 = extract<15:8>(v12646)
  t423 = extract<63:56>(v12699)
  t424 = extract<55:48>(v12699)
  t425 = extract<47:40>(v12699)
  t426 = extract<39:32>(v12699)
  t427 = extract<31:24>(v12699)
  t428 = extract<23:16>(v12699)
  t429 = extract<15:8>(v12699)
  t430 = (0x2d1c86d0 | extract<31:0>(v12757))
  t431 = (v12748 - v12741)
  t432 = ((0x2d1c86d0 + extract<31:0>(v12757)) + zext<?>(v12785))
  t433 = (v12748 - v12800)
  t434 = (v12791 - (v12775 + zext<?>(v12809)))
  t435 = (0xe4b044da | extract<31:0>(v12667))
  t436 = extract<31:0>((v12270 + v12667))
  t437 = (v12849 - v12841)
  t438 = extract<63:56>(v12875)
  t439 = extract<55:48>(v12875)
  t440 = extract<47:40>(v12875)
  t441 = extract<39:32>(v12875)
  t442 = extract<31:24>(v12875)
  t443 = extract<23:16>(v12875)
  t444 = extract<15:8>(v12875)
  t445 = (v12849 & 0x3ffffff)
  t446 = (v12856 & 0x3ffffff)
  t447 = extract<31:0>((v12935 + v12953))
  t448 = (0x1c86d039 | extract<31:0>(v12953))
  t449 = (0xb044da - v12917)
  t450 = (v12925 - v12917)
  t451 = (v12960 + extract<31:0>(v12986))
  t452 = (v13005 & 0x3ffffff)
  t453 = (v13005 - v12963)
  t454 = (v13024 - extract<31:0>(v13003))
  t455 = (0x3ffffff & v13033)
  t456 = extract<63:56>(v13064)
  t457 = extract<55:48>(v13064)
  t458 = extract<47:40>(v13064)
  t459 = extract<39:32>(v13064)
  t460 = extract<31:24>(v13064)
  t461 = extract<23:16>(v13064)
  t462 = extract<15:8>(v13064)
  t463 = (0xb47 | extract<31:0>(v13064))
  t464 = (0x86d039 - v13016)
  t465 = (extract<31:0>(v12953) + extract<31:0>(v12986))
  t466 = (v13116 & 0x3ffffff)
  t467 = (extract<31:0>(v13139) & extract<31:0>(v12986))
  t468 = (v13141 | extract<31:0>(v13114))
  t469 = (v13042 - v13016)
  t470 = (v12963 + extract<31:0>(v13003))
  t471 = -(v13191)
  t472 = (v13200 & 0x3ffffff)
  t473 = (extract<31:0>(v13223) & extract<31:0>(v13003))
  t474 = (v13225 | extract<31:0>(v13172))
  t475 = (v13233 + v13091)
  t476 = (0xb47 + extract<31:0>(v13064))
  t477 = (v13250 + v13149)
  t478 = (v13259 - v13241)
  t479 = extract<63:56>(v13719)
  t480 = extract<55:48>(v13719)
  t481 = extract<47:40>(v13719)
  t482 = extract<39:32>(v13719)
  t483 = extract<31:24>(v13719)
  t484 = extract<23:16>(v13719)
  t485 = extract<15:8>(v13719)
  t486 = extract<63:56>(v13732)
  t487 = extract<55:48>(v13732)
  t488 = extract<47:40>(v13732)
  t489 = extract<39:32>(v13732)
  t490 = extract<31:24>(v13732)
  t491 = extract<23:16>(v13732)
  t492 = extract<15:8>(v13732)
  t493 = extract<63:56>(v13387)
  t494 = extract<55:48>(v13387)
  t495 = extract<47:40>(v13387)
  t496 = extract<39:32>(v13387)
  t497 = extract<31:24>(v13387)
  t498 = extract<23:16>(v13387)
  t499 = extract<15:8>(v13387)
  t500 = extract<63:56>(v13936)
  t501 = extract<55:48>(v13936)
  t502 = extract<47:40>(v13936)
  t503 = extract<39:32>(v13936)
  t504 = extract<31:24>(v13936)
  t505 = extract<23:16>(v13936)
  t506 = extract<15:8>(v13936)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a1775e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14276c14c: mov rbp, rsp
    rbp = v2770;

    // 0x14276c156: mov r10, r12
    r10 = v2673;

    // 0x14276c159: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14276c161: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14276c170: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14276c185: shr eax, 0x1f
    rax = t1;

    // 0x14276c1a3: imul r9, rax
    r9 = t2;

    // 0x14276c1ca: mov r14, rdx
    r14 = v2885;

    // 0x14276c1d4: mov r12, rcx
    r12 = v2889;

    // 0x14276c1dd: sub r8, r9
    r8 = t3;

    // 0x14276c1e3: add rdi, r9
    rdi = t4;

    // 0x14276c1e6: mov r9, qword ptr [r10]
    r9 = v2710;

    // 0x14276c1f0: imul r8, rdx
    r8 = v2909;

    // 0x14276c1f4: add rdi, r8
    rdi = t5;

    // 0x14276c1fe: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x14276c206: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x14276c21c: mov rdx, qword ptr [r10 + 0x50]
    rdx = v2054;

    // 0x14276c227: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x14276c232: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x14276c25c: mov r8, qword ptr [r10 + 0xe8]
    r8 = v2051;

    // 0x14276c26a: mov rdx, qword ptr [r10 + 0xf0]
    rdx = v2406;

    // 0x14276c275: mov r8, qword ptr [r10 + 0x120]
    r8 = v2057;

    // 0x14276c283: mov rdx, qword ptr [r10 + 0x150]
    rdx = v2403;

    // 0x14276c291: mov r8, qword ptr [r10 + 0x158]
    r8 = v2059;

    // 0x14276c2bb: mov r8, qword ptr [r10 + 0x170]
    r8 = v2049;

    // 0x14276c2f5: mov rdx, rax
    rdx = v2821;

    // 0x14276c2f8: imul r10, rax
    r10 = t6;

    // 0x14276c2ff: sub r9, r10
    r9 = t7;

    // 0x14276c305: add r8, r10
    r8 = t8;

    // 0x14276c308: mov rax, r14
    rax = v2887;

    // 0x14276c30b: imul r9, r14
    r9 = v3216;

    // 0x14276c30f: add r8, r9
    r8 = t9;

    // 0x14276c33e: imul r9, rdx
    r9 = t10;

    // 0x14276c345: sub rdi, r9
    rdi = t11;

    // 0x14276c34b: add r8, r9
    r8 = t12;

    // 0x14276c34e: imul rdi, r14
    rdi = v3296;

    // 0x14276c352: add r8, rdi
    r8 = t13;

    // 0x14276c373: imul r10, rdx
    r10 = t14;

    // 0x14276c384: add rdi, r10
    rdi = t15;

    // 0x14276c387: sub rbx, rdi
    rbx = t16;

    // 0x14276c394: add r14, rbx
    r14 = t17;

    // 0x14276c397: imul r14, rax
    r14 = v3384;

    // 0x14276c3d1: sub r9, r10
    r9 = t18;

    // 0x14276c3d4: sub r9, r14
    r9 = t19;

    // 0x14276c3d7: add rdi, rsi
    rdi = t20;

    // 0x14276c3da: add rdi, r14
    rdi = t21;

    // 0x14276c3e1: add rdi, r9
    rdi = v3465;

    // 0x14276c3f8: sub r8, rbx
    r8 = v3487;

    // 0x14276c40c: add r9, rbx
    r9 = v3431;

    // 0x14276c41d: mov rdi, rsi
    rdi = v2794;

    // 0x14276c44d: mov r10, r15
    r10 = v2830;

    // 0x14276c460: imul rbx, rdx
    rbx = t22;

    // 0x14276c46e: add r9, rbx
    r9 = t23;

    // 0x14276c471: imul r8, rax
    r8 = v3577;

    // 0x14276c475: mov r14, rax
    r14 = v3240;

    // 0x14276c478: sub r9, r8
    r9 = t24;

    // 0x14276c485: add r10, r9
    r10 = t25;

    // 0x14276c4a2: mov r8, r12
    r8 = v2893;

    // 0x14276c4b8: mov bl, byte ptr [rbp - 0x18]
    rbx = t26;

    // 0x14276c4bb: or bl, r13b
    rbx = t26;

    // 0x14276c4c6: add r9, r10
    r9 = v3712;

    // 0x14276c4eb: mov r10, r12
    r10 = v2893;

    // 0x14276c505: add r9, rbx
    r9 = v3787;

    // 0x14276c52a: mov r10, r12
    r10 = v2893;

    // 0x14276c544: add r9, rbx
    r9 = v3851;

    // 0x14276c569: mov r10, r12
    r10 = v2893;

    // 0x14276c583: add r9, rbx
    r9 = v3915;

    // 0x14276c5a5: mov r10, r12
    r10 = v2893;

    // 0x14276c5bf: add r9, rbx
    r9 = v3979;

    // 0x14276c5e4: mov r10, r12
    r10 = v2893;

    // 0x14276c5fe: add r9, rbx
    r9 = v4047;

    // 0x14276c643: imul r9, rdx
    r9 = t27;

    // 0x14276c647: add rax, r9
    rax = t28;

    // 0x14276c663: mov rbx, rax
    rbx = v4160;

    // 0x14276c686: mov r10, qword ptr [rbp - 0x88]
    r10 = v3034;

    // 0x14276c6b0: imul r8, r14
    r8 = v4248;

    // 0x14276c6de: add rax, r9
    rax = v4303;

    // 0x14276c71c: imul rsi, r14
    rsi = v4363;

    // 0x14276c74a: add r8, r9
    r8 = v4418;

    // 0x14276c75a: imul rax, r14
    rax = v4440;

    // 0x14276c779: add rbx, rcx
    rbx = v4470;

    // 0x14276c7be: add rcx, rdx
    rcx = v4558;

    // 0x14276c7cf: mov rsi, r15
    rsi = v4325;

    // 0x14276c7d2: xor rsi, rax
    rsi = v4589;

    // 0x14276c7d9: mov rcx, rsi
    rcx = v4600;

    // 0x14276c7e0: mov rdx, rsi
    rdx = v4600;

    // 0x14276c7f7: mov r9, r15
    r9 = v4325;

    // 0x14276c7fa: xor r9, rsi
    r9 = v4636;

    // 0x14276c801: mov rcx, r9
    rcx = v4647;

    // 0x14276c808: mov rdi, r9
    rdi = v4647;

    // 0x14276c827: mov rsi, r15
    rsi = v4325;

    // 0x14276c82a: xor rsi, rax
    rsi = v4691;

    // 0x14276c831: mov rcx, rsi
    rcx = v4702;

    // 0x14276c838: mov r10, rsi
    r10 = v4702;

    // 0x14276c863: mov rsi, r15
    rsi = v4325;

    // 0x14276c866: xor rsi, rax
    rsi = v4758;

    // 0x14276c86d: mov rcx, rsi
    rcx = v4769;

    // 0x14276c874: mov r10, rsi
    r10 = v4769;

    // 0x14276c8c5: mov r10, r15
    r10 = v4325;

    // 0x14276c8c8: xor r10, r9
    r10 = v4880;

    // 0x14276c8cf: mov rcx, r10
    rcx = v4891;

    // 0x14276c8d6: mov rbx, r10
    rbx = v4891;

    // 0x14276c908: mov r13, rcx
    r13 = v4962;

    // 0x14276c919: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3937;

    // 0x14276c91d: mov rdx, rdi
    rdx = v4984;

    // 0x14276c920: xor rdx, r9
    rdx = v4982;

    // 0x14276c927: mov rcx, rdx
    rcx = v4995;

    // 0x14276c92e: mov rax, rdx
    rax = v4995;

    // 0x14276c945: mov rbx, rdi
    rbx = v4984;

    // 0x14276c948: xor rbx, r10
    rbx = v5031;

    // 0x14276c94f: mov rcx, rbx
    rcx = v5042;

    // 0x14276c956: mov rdx, rbx
    rdx = v5042;

    // 0x14276c97f: mov rbx, r14
    rbx = v3649;

    // 0x14276c992: sub r9, rsi
    r9 = v5136;

    // 0x14276c995: imul r9, rcx
    r9 = v5138;

    // 0x14276c999: mov r13, r9
    r13 = v5146;

    // 0x14276c9ba: mov r10, rdi
    r10 = v4984;

    // 0x14276c9bd: xor r10, rax
    r10 = v5172;

    // 0x14276c9c4: mov rcx, r10
    rcx = v5183;

    // 0x14276c9cb: mov r14, r10
    r14 = v5183;

    // 0x14276ca00: mov r10, rdi
    r10 = v4984;

    // 0x14276ca03: mov r11, rdi
    r11 = v4984;

    // 0x14276ca06: xor r10, r9
    r10 = v5252;

    // 0x14276ca0d: mov rcx, r10
    rcx = v5265;

    // 0x14276ca14: mov r14, r10
    r14 = v5265;

    // 0x14276ca3c: mov rdi, rcx
    rdi = v5336;

    // 0x14276ca4d: mov r9, r11
    r9 = v5256;

    // 0x14276ca50: xor r9, rax
    r9 = v5344;

    // 0x14276ca57: mov rcx, r9
    rcx = v5355;

    // 0x14276ca5e: mov r10, r9
    r10 = v5355;

    // 0x14276ca82: add r13, rsi
    r13 = v5150;

    // 0x14276ca85: mov rax, r10
    rax = v5415;

    // 0x14276caaa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3086;

    // 0x14276caae: mov rsi, rdi
    rsi = v5478;

    // 0x14276cab1: xor rsi, rdx
    rsi = v5476;

    // 0x14276cab8: mov rcx, rsi
    rcx = v5489;

    // 0x14276cabf: mov rax, rsi
    rax = v5489;

    // 0x14276cad6: sub r14, r12
    r14 = v5520;

    // 0x14276caea: mov rsi, rdi
    rsi = v5478;

    // 0x14276caed: xor rsi, rdx
    rsi = v5547;

    // 0x14276caf4: mov rcx, rsi
    rcx = v5558;

    // 0x14276cafb: mov r13, rsi
    r13 = v5558;

    // 0x14276cb0c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2809;

    // 0x14276cb10: mov r9, qword ptr [rbp - 0x68]
    r9 = v3427;

    // 0x14276cb1a: mov r11, r9
    r11 = v5600;

    // 0x14276cb52: mov r9, rdx
    r9 = v5685;

    // 0x14276cb63: mov rdx, rdi
    rdx = v5478;

    // 0x14276cb66: xor rdx, rax
    rdx = v5700;

    // 0x14276cb6d: mov rcx, rdx
    rcx = v5711;

    // 0x14276cb74: mov rsi, rdx
    rsi = v5711;

    // 0x14276cb7b: shr rsi, cl
    rsi = v5726;

    // 0x14276cba5: mov rdx, rdi
    rdx = v5478;

    // 0x14276cba8: mov r10, rdi
    r10 = v5478;

    // 0x14276cbab: xor rdx, rax
    rdx = v5774;

    // 0x14276cbb2: mov rcx, rdx
    rcx = v5787;

    // 0x14276cbb9: mov rsi, rdx
    rsi = v5787;

    // 0x14276cc06: xor r10, r8
    r10 = v5884;

    // 0x14276cc0d: mov rcx, r10
    rcx = v5893;

    // 0x14276cc14: mov r11, r10
    r11 = v5893;

    // 0x14276cc28: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4493;

    // 0x14276cc2c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4570;

    // 0x14276cc3e: mov rcx, r11
    rcx = v5950;

    // 0x14276cc41: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5433;

    // 0x14276cc48: sub rcx, r12
    rcx = v5961;

    // 0x14276cc4b: sub rcx, r14
    rcx = v5969;

    // 0x14276cc5b: mov rcx, rsi
    rcx = v5959;

    // 0x14276cc65: add rcx, r12
    rcx = v5997;

    // 0x14276cc68: add rcx, r14
    rcx = v6005;

    // 0x14276cc74: mov rbx, rax
    rbx = v6023;

    // 0x14276cc88: add rcx, r8
    rcx = v6049;

    // 0x14276cc8b: mov r10, rcx
    r10 = v6057;

    // 0x14276cc92: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2809;

    // 0x14276cc9e: mov rax, r15
    rax = v4325;

    // 0x14276cca4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2969;

    // 0x14276cca8: sub rcx, rax
    rcx = v6106;

    // 0x14276ccab: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5118;

    // 0x14276ccaf: or rsi, qword ptr [rbp - 0x78]
    rsi = v6116;

    // 0x14276ccb7: or rsi, qword ptr [rbp - 0x60]
    rsi = v6118;

    // 0x14276ccbf: imul rcx, rsi
    rcx = v6108;

    // 0x14276ccc3: mov rsi, rcx
    rsi = v6154;

    // 0x14276ccc8: mov r14, rdi
    r14 = v6078;

    // 0x14276ccd1: mov r8, r15
    r8 = v4325;

    // 0x14276ccd7: sub r8, rax
    r8 = v6181;

    // 0x14276ccda: add rax, rsi
    rax = v6158;

    // 0x14276ccdd: sub r8, rsi
    r8 = t29;

    // 0x14276cce0: mov rcx, rbx
    rcx = v6034;

    // 0x14276cce3: or rcx, qword ptr [rbp - 0x70]
    rcx = v5644;

    // 0x14276cceb: mov r13, rcx
    r13 = v6214;

    // 0x14276ccee: add r8, rax
    r8 = v6196;

    // 0x14276ccf1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3008;

    // 0x14276ccf8: mov rcx, rsi
    rcx = v6235;

    // 0x14276ccfb: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2982;

    // 0x14276cd02: sub rcx, rdi
    rcx = t30;

    // 0x14276cd05: mov rax, qword ptr [rbp - 0xb8]
    rax = v4940;

    // 0x14276cd13: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2792;

    // 0x14276cd23: setne r8b
    r8 = t31;

    // 0x14276cd48: and r8b, al
    r8 = t32;

    // 0x14276cd53: or r8, r13
    r8 = v6225;

    // 0x14276cd5e: add rcx, rdi
    rcx = v6239;

    // 0x14276cd66: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2995;

    // 0x14276cd6d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4001;

    // 0x14276cd74: sub rcx, rdi
    rcx = v6392;

    // 0x14276cd77: mov rbx, rax
    rbx = v6329;

    // 0x14276cd7a: or rbx, r13
    rbx = v6225;

    // 0x14276cd81: add rcx, rdi
    rcx = v6394;

    // 0x14276cd89: mov rcx, rsi
    rcx = v6235;

    // 0x14276cd8c: sub rcx, r15
    rcx = v6436;

    // 0x14276cd93: add rcx, r15
    rcx = v4325;

    // 0x14276cd9b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3021;

    // 0x14276cd9f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3937;

    // 0x14276cda3: sub rcx, rsi
    rcx = v6469;

    // 0x14276cdaa: add rcx, rsi
    rcx = v6471;

    // 0x14276cdb7: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3060;

    // 0x14276cdbe: sub rsi, r8
    rsi = v6497;

    // 0x14276cdca: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3047;

    // 0x14276cdd1: sbb rdi, r13
    rdi = v6520;

    // 0x14276cddf: mov r10, qword ptr [rbp - 0x68]
    r10 = v3427;

    // 0x14276cde9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5685;

    // 0x14276cdfe: or rcx, r10
    rcx = v6579;

    // 0x14276ce01: or rdx, rcx
    rdx = v6599;

    // 0x14276ce04: or rax, rdx
    rax = v6606;

    // 0x14276ce07: mov rcx, rdi
    rcx = v6522;

    // 0x14276ce11: add rdx, rcx
    rdx = v6622;

    // 0x14276ce14: add rax, r8
    rax = v6495;

    // 0x14276ce2a: mov rdx, r15
    rdx = v4325;

    // 0x14276ce2d: mov r14, qword ptr [rbp - 0x130]
    r14 = v3112;

    // 0x14276ce34: or rdx, r14
    rdx = v6679;

    // 0x14276ce37: lea r10, [r15 + r14]
    r10 = v6679;

    // 0x14276ce3b: mov r9, r10
    r9 = v6688;

    // 0x14276ce3e: sub r9, rdx
    r9 = t33;

    // 0x14276ce4b: mov r8, r14
    r8 = v6679;

    // 0x14276ce4e: and r8, rcx
    r8 = t34;

    // 0x14276ce51: mov rdi, r10
    rdi = v6688;

    // 0x14276ce54: and rdi, rcx
    rdi = t35;

    // 0x14276ce57: mov rdx, r15
    rdx = v4325;

    // 0x14276ce5e: mov rax, r14
    rax = v6679;

    // 0x14276ce61: shr rax, 0x24
    rax = t36;

    // 0x14276ce67: or esi, eax
    rsi = t37;

    // 0x14276ce6c: adc edx, eax
    rdx = t38;

    // 0x14276ce6e: and rcx, r9
    rcx = t39;

    // 0x14276ce74: sbb edx, esi
    rdx = t40;

    // 0x14276ce76: shl rdx, 0x24
    rdx = t41;

    // 0x14276ce7a: or rdx, rcx
    rdx = t42;

    // 0x14276ce7d: mov r8, qword ptr [rbp - 0x138]
    r8 = v3073;

    // 0x14276ce84: sub r8, rdx
    r8 = t43;

    // 0x14276ce87: imul r8, qword ptr [rbp - 0x30]
    r8 = v6805;

    // 0x14276ce96: mov rcx, r15
    rcx = v4325;

    // 0x14276ce9c: and r10, rax
    r10 = t44;

    // 0x14276ce9f: mov rsi, r14
    rsi = v6679;

    // 0x14276cea2: shr rsi, 0x22
    rsi = t45;

    // 0x14276cead: or edi, esi
    rdi = t46;

    // 0x14276ceb2: adc r15d, esi
    r15 = t47;

    // 0x14276ceb5: and r9, rax
    r9 = t48;

    // 0x14276cebb: sbb r15d, edi
    r15 = t49;

    // 0x14276cebe: shl r15, 0x22
    r15 = t50;

    // 0x14276cec2: or r15, r9
    r15 = t51;

    // 0x14276cec5: mov rax, r15
    rax = v6909;

    // 0x14276cec8: sub rax, rdx
    rax = t52;

    // 0x14276cecb: sub rax, r8
    rax = t53;

    // 0x14276cece: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6225;

    // 0x14276ced6: add rax, r8
    rax = v6813;

    // 0x14276ced9: add rax, rdx
    rax = t54;

    // 0x14276cee4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3431;

    // 0x14276ceeb: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3086;

    // 0x14276ceef: sub rdx, rcx
    rdx = v6969;

    // 0x14276cef2: mov rax, qword ptr [rbp - 0x90]
    rax = v3202;

    // 0x14276cef9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5624;

    // 0x14276cf00: or rsi, rax
    rsi = v6979;

    // 0x14276cf03: mov r9, qword ptr [rbp - 0x28]
    r9 = v6023;

    // 0x14276cf07: or rsi, r9
    rsi = v6983;

    // 0x14276cf0a: mov r10, qword ptr [rbp - 0x50]
    r10 = v6118;

    // 0x14276cf0e: or rsi, r10
    rsi = t55;

    // 0x14276cf11: or rsi, qword ptr [rbp - 0x60]
    rsi = v7001;

    // 0x14276cf19: add rsi, rcx
    rsi = v6967;

    // 0x14276cf24: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2796;

    // 0x14276cf2b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4065;

    // 0x14276cf32: sub rcx, rdx
    rcx = v7038;

    // 0x14276cf39: add rcx, rdx
    rcx = v7040;

    // 0x14276cf44: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3099;

    // 0x14276cf4b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3809;

    // 0x14276cf52: sub rcx, rdx
    rcx = v7073;

    // 0x14276cf59: add rcx, rdx
    rcx = v7075;

    // 0x14276cf64: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3745;

    // 0x14276cf6b: sub rcx, r14
    rcx = t56;

    // 0x14276cf6e: imul rcx, r10
    rcx = v7110;

    // 0x14276cf72: add rcx, r14
    rcx = t57;

    // 0x14276cf75: sub r15, rcx
    r15 = t58;

    // 0x14276cf7c: add r15, rcx
    r15 = v7122;

    // 0x14276cf7f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3125;

    // 0x14276cf86: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3873;

    // 0x14276cf8d: sub rsi, rcx
    rsi = v7150;

    // 0x14276cf94: add rsi, rcx
    rsi = v7152;

    // 0x14276cf97: mov r8, qword ptr [rbp - 0x150]
    r8 = v3151;

    // 0x14276cf9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6495;

    // 0x14276cfa2: sub rdx, r8
    rdx = v7176;

    // 0x14276cfa5: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3138;

    // 0x14276cfac: sbb r13, rdi
    r13 = v6518;

    // 0x14276cfb7: not al
    rax = t59;

    // 0x14276cfb9: or al, byte ptr [rbp - 7]
    rax = t60;

    // 0x14276cfbc: movzx ecx, al
    rcx = t61;

    // 0x14276cfc9: mov rax, rdx
    rax = v7178;

    // 0x14276cfcf: or rdx, r13
    rdx = v7234;

    // 0x14276cfd2: add rax, r8
    rax = v7174;

    // 0x14276cff0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5869;

    // 0x14276cff7: mov rax, rsi
    rax = v7301;

    // 0x14276cffa: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3164;

    // 0x14276d001: sub rax, rcx
    rax = t62;

    // 0x14276d009: add rax, rcx
    rax = v7305;

    // 0x14276d014: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2933;

    // 0x14276d01b: mov rax, rsi
    rax = v7301;

    // 0x14276d021: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4825;

    // 0x14276d02b: mov rcx, rax
    rcx = v7352;

    // 0x14276d03b: imul rax, r10
    rax = v7364;

    // 0x14276d069: add rax, rcx
    rax = v7428;

    // 0x14276d0ad: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3034;

    // 0x14276d0c4: add rcx, rax
    rcx = v7507;

    // 0x14276d0e0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4962;

    // 0x14276d100: add rcx, rax
    rcx = v7556;

    // 0x14276d103: imul rcx, r10
    rcx = v7558;

    // 0x14276d11c: sub rax, rdx
    rax = v7570;

    // 0x14276d130: mov rax, r8
    rax = v7546;

    // 0x14276d133: add rax, rdi
    rax = v7495;

    // 0x14276d139: add rax, rdx
    rax = v7624;

    // 0x14276d13c: add rax, rsi
    rax = v7632;

    // 0x14276d13f: mov rcx, rax
    rcx = v7640;

    // 0x14276d15a: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7462;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7515;

    // 0x14038d65a: mov rsp, r12
    rsp = v6258;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t63;
    zmm0 = t64;
    zmm0 = t65;
    zmm0 = t66;
    zmm0 = t67;
    zmm0 = t68;

    // 0x14038d691: mov r12, rsp
    r12 = v8484;

    // 0x140ebf6c6: mov rbp, rsp
    rbp = v8576;

    // 0x140ebf6d0: mov r13, r12
    r13 = v8493;

    // 0x140ebf6d3: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v8537;

    // 0x140ebf776: mov rdx, r8
    rdx = v8766;

    // 0x140ebf793: imul rdi, rax
    rdi = v8799;

    // 0x140ebf7d1: mov rax, rdi
    rax = v8886;

    // 0x140ebf7ff: mov rdx, rcx
    rdx = v8927;

    // 0x140ebf802: mov r15, rcx
    r15 = v8927;

    // 0x140ebf805: xor rdx, rax
    rdx = v8929;

    // 0x140ebf80c: mov rcx, rdx
    rcx = v8942;

    // 0x140ebf813: mov rsi, rdx
    rsi = v8942;

    // 0x140ebf82a: mov r11, r15
    r11 = v8933;

    // 0x140ebf82d: xor r11, rdx
    r11 = v8978;

    // 0x140ebf834: mov rcx, r11
    rcx = v8989;

    // 0x140ebf83b: mov r10, r11
    r10 = v8989;

    // 0x140ebf85d: mov rdx, r15
    rdx = v8933;

    // 0x140ebf864: xor rdx, rax
    rdx = v9040;

    // 0x140ebf86b: mov rcx, rdx
    rcx = v9062;

    // 0x140ebf872: mov r11, rdx
    r11 = v9062;

    // 0x140ebf8c2: mov r11, qword ptr [rbp - 0x18]
    r11 = v8676;

    // 0x140ebf8cc: or rax, rcx
    rax = v9093;

    // 0x140ebf8e4: mov rdx, r15
    rdx = v8933;

    // 0x140ebf8e7: xor rdx, r10
    rdx = v9205;

    // 0x140ebf8ee: mov rcx, rdx
    rcx = v9216;

    // 0x140ebf8f5: mov rax, rdx
    rax = v9216;

    // 0x140ebf8ff: mov rcx, r13
    rcx = v8598;

    // 0x140ebf909: mov r13, qword ptr [r13]
    r13 = v8516;

    // 0x140ebf914: mov r15, qword ptr [rcx + 8]
    r15 = v6227;

    // 0x140ebf91c: mov r15, qword ptr [rcx + 0x30]
    r15 = v6373;

    // 0x140ebf950: mov r15, qword ptr [rcx + 0xe8]
    r15 = v6948;

    // 0x140ebf96c: mov r15, qword ptr [rcx + 0x100]
    r15 = v2055;

    // 0x140ebf97a: mov r15, qword ptr [rcx + 0x150]
    r15 = v7142;

    // 0x140ebf9ab: mov r15, qword ptr [rcx + 0x170]
    r15 = v7319;

    // 0x140ebf9c7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8845;

    // 0x140ebf9ce: mov r15, qword ptr [rbp - 0x78]
    r15 = v8809;

    // 0x140ebfa0b: imul rbx, r15
    rbx = v8906;

    // 0x140ebfa1c: mov r10, qword ptr [rbp - 0x80]
    r10 = v8600;

    // 0x140ebfa43: imul rdx, r15
    rdx = v9575;

    // 0x140ebfa4a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8737;

    // 0x140ebfa7e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8676;

    // 0x140ebfa8f: mov rax, rdx
    rax = v9662;

    // 0x140ebfaef: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9336;

    // 0x140ebfaf6: mov rcx, rsi
    rcx = v9796;

    // 0x140ebfb1c: mov r14, qword ptr [rbp - 0x60]
    r14 = v8695;

    // 0x140ebfb24: sub rax, rdx
    rax = v9835;

    // 0x140ebfb34: add rdx, r8
    rdx = v8766;

    // 0x140ebfb46: mov r9, qword ptr [rbp - 0xa0]
    r9 = v9362;

    // 0x140ebfb4d: sub r8, r9
    r8 = v8766;

    // 0x140ebfb50: mov r11, qword ptr [rbp - 0x38]
    r11 = v8663;

    // 0x140ebfb54: imul r8, r11
    r8 = v9894;

    // 0x140ebfb65: mov rcx, rsi
    rcx = v9796;

    // 0x140ebfb68: sub rcx, r9
    rcx = v9917;

    // 0x140ebfb91: lea rcx, [r8 + r9]
    rcx = v9904;

    // 0x140ebfb99: add rcx, rdx
    rcx = v9978;

    // 0x140ebfb9c: sub rax, rdx
    rax = v9970;

    // 0x140ebfbbe: mov rdx, r10
    rdx = v9556;

    // 0x140ebfbc4: mov r9, qword ptr [rbp - 0x48]
    r9 = v8770;

    // 0x140ebfbd8: imul rcx, r11
    rcx = v10039;

    // 0x140ebfbdf: mov r10, qword ptr [rbp - 0x10]
    r10 = v9140;

    // 0x140ebfbe6: mov r9, rcx
    r9 = v10051;

    // 0x140ebfc07: mov r10, rdx
    r10 = v10018;

    // 0x140ebfc0d: sub rcx, rax
    rcx = v10096;

    // 0x140ebfc20: add r9, rax
    r9 = v10122;

    // 0x140ebfc27: add r9, rdx
    r9 = v10130;

    // 0x140ebfc4b: mov rcx, rsi
    rcx = v9796;

    // 0x140ebfc68: mov r12, r10
    r12 = v10094;

    // 0x140ebfc72: sub rdx, rax
    rdx = v10220;

    // 0x140ebfc82: add rax, r8
    rax = v10014;

    // 0x140ebfc89: mov r8, rcx
    r8 = v10258;

    // 0x140ebfc96: mov rsi, r13
    rsi = v9401;

    // 0x140ebfc99: xor rsi, rdx
    rsi = v10264;

    // 0x140ebfca0: mov rcx, rsi
    rcx = v10275;

    // 0x140ebfca7: mov rdi, rsi
    rdi = v10275;

    // 0x140ebfcb1: add r8, rax
    r8 = v10250;

    // 0x140ebfcc2: mov r9, rdi
    r9 = v10330;

    // 0x140ebfccf: mov rsi, r13
    rsi = v9401;

    // 0x140ebfcd2: xor rsi, rax
    rsi = v10336;

    // 0x140ebfcd9: mov rcx, rsi
    rcx = v10347;

    // 0x140ebfce0: mov rdx, rsi
    rdx = v10347;

    // 0x140ebfcf7: mov r8, r13
    r8 = v9401;

    // 0x140ebfcfa: xor r8, rdi
    r8 = v10383;

    // 0x140ebfd01: mov rcx, r8
    rcx = v10394;

    // 0x140ebfd08: mov rsi, r8
    rsi = v10394;

    // 0x140ebfd2a: mov rdi, r13
    rdi = v9401;

    // 0x140ebfd2d: xor rdi, rax
    rdi = v10445;

    // 0x140ebfd34: mov rcx, rdi
    rcx = v10456;

    // 0x140ebfd3b: mov r8, rdi
    r8 = v10456;

    // 0x140ebfd93: xor r13, rdi
    r13 = v10565;

    // 0x140ebfd9a: mov rcx, r13
    rcx = v10574;

    // 0x140ebfda1: mov r8, r13
    r8 = v10574;

    // 0x140ebfdcc: mov rbx, rcx
    rbx = v10635;

    // 0x140ebfddd: mov r13, qword ptr [rbp - 0x40]
    r13 = v9323;

    // 0x140ebfde1: mov r8, r13
    r8 = v10657;

    // 0x140ebfde4: xor r8, rdi
    r8 = v10655;

    // 0x140ebfdeb: mov rcx, r8
    rcx = v10668;

    // 0x140ebfdf2: mov rsi, r8
    rsi = v10668;

    // 0x140ebfdf9: shr rsi, cl
    rsi = v10683;

    // 0x140ebfe06: mov r10, r13
    r10 = v10657;

    // 0x140ebfe09: xor r10, r9
    r10 = v10697;

    // 0x140ebfe10: mov rcx, r10
    rcx = v10708;

    // 0x140ebfe17: mov rdx, r10
    rdx = v10708;

    // 0x140ebfe3f: mov r9, rcx
    r9 = v10768;

    // 0x140ebfe53: mov rdi, r13
    rdi = v10657;

    // 0x140ebfe56: xor rdi, rsi
    rdi = v10788;

    // 0x140ebfe5d: mov rcx, rdi
    rcx = v10799;

    // 0x140ebfe64: mov r8, rdi
    r8 = v10799;

    // 0x140ebfe85: mov r10, rcx
    r10 = v10848;

    // 0x140ebfe99: mov rdi, r13
    rdi = v10657;

    // 0x140ebfe9c: xor rdi, rsi
    rdi = v10868;

    // 0x140ebfea3: mov rcx, rdi
    rcx = v10879;

    // 0x140ebfeaa: mov r8, rdi
    r8 = v10879;

    // 0x140ebfecb: mov rdi, rcx
    rdi = v10928;

    // 0x140ebfeed: sub rsi, rax
    rsi = v10972;

    // 0x140ebfef0: imul rsi, rcx
    rsi = v10974;

    // 0x140ebfef4: mov rcx, r10
    rcx = v10855;

    // 0x140ebff08: mov r10, rcx
    r10 = v11006;

    // 0x140ebff19: mov r8, r13
    r8 = v10657;

    // 0x140ebff1c: xor r8, rdi
    r8 = v11026;

    // 0x140ebff23: mov rcx, r8
    rcx = v11037;

    // 0x140ebff26: mov r9, r8
    r9 = v11037;

    // 0x140ebff3e: add rsi, rax
    rsi = v10982;

    // 0x140ebff55: mov r10, rax
    r10 = v11110;

    // 0x140ebff62: mov r13, qword ptr [rbp - 0x98]
    r13 = v9297;

    // 0x140ebff69: mov rdx, r13
    rdx = v11118;

    // 0x140ebff6c: xor rdx, rax
    rdx = v11116;

    // 0x140ebff73: mov rcx, rdx
    rcx = v11129;

    // 0x140ebff7a: mov rdi, rdx
    rdi = v11129;

    // 0x140ebff84: add r10, rsi
    r10 = v11084;

    // 0x140ebff98: mov rsi, r13
    rsi = v11118;

    // 0x140ebff9b: xor rsi, rax
    rsi = v11177;

    // 0x140ebffa2: mov rcx, rsi
    rcx = v11188;

    // 0x140ebffa9: mov rdx, rsi
    rdx = v11188;

    // 0x140ebffd4: mov r8, r13
    r8 = v11118;

    // 0x140ebffd7: xor r8, rdi
    r8 = v11244;

    // 0x140ebffde: mov rcx, r8
    rcx = v11255;

    // 0x140ebffe5: mov rsi, r8
    rsi = v11255;

    // 0x140ec0003: mov r8, r13
    r8 = v11118;

    // 0x140ec0006: xor r8, rdi
    r8 = v11302;

    // 0x140ec000d: mov rcx, r8
    rcx = v11313;

    // 0x140ec0014: mov r9, r8
    r9 = v11313;

    // 0x140ec004b: mov r11, r12
    r11 = v10218;

    // 0x140ec006f: mov r8, rdi
    r8 = v11437;

    // 0x140ec007c: mov rdi, r13
    rdi = v11118;

    // 0x140ec007f: xor rdi, rsi
    rdi = v11441;

    // 0x140ec0086: mov rcx, rdi
    rcx = v11452;

    // 0x140ec008d: mov r9, rdi
    r9 = v11452;

    // 0x140ec009a: mov rbx, r8
    rbx = v11481;

    // 0x140ec00ae: sub r9, rax
    r9 = v11519;

    // 0x140ec00c8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8933;

    // 0x140ec00cc: xor rsi, rdx
    rsi = v11545;

    // 0x140ec00d3: mov rcx, rsi
    rcx = v11556;

    // 0x140ec00da: mov r9, rsi
    r9 = v11556;

    // 0x140ec00f3: mov r12, qword ptr [rbp - 0x50]
    r12 = v8737;

    // 0x140ec0105: add rdx, r10
    rdx = v11158;

    // 0x140ec0123: sub r9, rax
    r9 = v11666;

    // 0x140ec0126: sub r9, r8
    r9 = v11674;

    // 0x140ec0129: sub r9, r11
    r9 = v11682;

    // 0x140ec0136: mov r14, r13
    r14 = v11118;

    // 0x140ec0139: xor r14, rbx
    r14 = v11698;

    // 0x140ec0140: mov rcx, r14
    rcx = v11709;

    // 0x140ec0147: mov rsi, r14
    rsi = v11709;

    // 0x140ec016f: mov rbx, r13
    rbx = v11118;

    // 0x140ec0172: xor rbx, r9
    rbx = v11759;

    // 0x140ec0179: mov rcx, rbx
    rcx = v11770;

    // 0x140ec0180: mov r14, rbx
    r14 = v11770;

    // 0x140ec01be: mov rbx, r13
    rbx = v11118;

    // 0x140ec01c1: xor rbx, r9
    rbx = v11855;

    // 0x140ec01c8: mov rcx, rbx
    rcx = v11866;

    // 0x140ec01cf: mov r14, rbx
    r14 = v11866;

    // 0x140ec0202: mov rbx, r13
    rbx = v11118;

    // 0x140ec0205: xor rbx, r9
    rbx = v11929;

    // 0x140ec020c: mov rcx, rbx
    rcx = v11940;

    // 0x140ec0213: mov r14, rbx
    r14 = v11940;

    // 0x140ec0246: xor r13, r9
    r13 = v12003;

    // 0x140ec024d: mov rcx, r13
    rcx = v12012;

    // 0x140ec0254: mov r14, r13
    r14 = v12012;

    // 0x140ec026c: sub r14, rax
    r14 = v12059;

    // 0x140ec026f: sub r14, r8
    r14 = v12067;

    // 0x140ec0272: sub r14, r11
    r14 = v12075;

    // 0x140ec0275: sub r14, rdi
    r14 = v12083;

    // 0x140ec028c: add rdx, r11
    rdx = v12109;

    // 0x140ec028f: add rdx, rdi
    rdx = v12117;

    // 0x140ec02b0: mov rbx, rcx
    rbx = v12159;

    // 0x140ec02b3: add rsi, rax
    rsi = v12135;

    // 0x140ec02ba: mov rax, qword ptr [rbp - 0x18]
    rax = v11006;

    // 0x140ec02be: or rax, qword ptr [rbp - 0x10]
    rax = v10954;

    // 0x140ec02d0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8600;

    // 0x140ec02d7: mov r10, qword ptr [rbp - 0x30]
    r10 = v9271;

    // 0x140ec02db: sub r10, rsi
    r10 = t69;

    // 0x140ec02de: mov rcx, rax
    rcx = v12193;

    // 0x140ec02e1: or rcx, qword ptr [rbp - 0x48]
    rcx = v12232;

    // 0x140ec02ef: lea rdx, [r10 + rax]
    rdx = t70;

    // 0x140ec02f3: imul rdx, rcx
    rdx = v12243;

    // 0x140ec02f7: mov r11, rcx
    r11 = v12234;

    // 0x140ec02fc: mov r8, rdi
    r8 = v12213;

    // 0x140ec0305: mov r12, qword ptr [rbp - 0xd8]
    r12 = v9879;

    // 0x140ec030c: mov rdi, r12
    rdi = v12270;

    // 0x140ec0312: sub rax, rdx
    rax = t71;

    // 0x140ec0315: mov r9, rax
    r9 = v12281;

    // 0x140ec0318: sub r9, rsi
    r9 = t72;

    // 0x140ec031b: add rdi, r9
    rdi = t73;

    // 0x140ec0321: mov r14, r8
    r14 = v12253;

    // 0x140ec032a: mov r8, r12
    r8 = v12270;

    // 0x140ec0330: add r8, r9
    r8 = t74;

    // 0x140ec0333: add rax, r10
    rax = t75;

    // 0x140ec0336: add rdx, rsi
    rdx = t76;

    // 0x140ec0339: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11481;

    // 0x140ec033d: or rcx, qword ptr [rbp - 0x40]
    rcx = v11406;

    // 0x140ec0345: mov r10, rcx
    r10 = v12361;

    // 0x140ec034c: sub r8, rdi
    r8 = v12335;

    // 0x140ec034f: sub rax, rdi
    rax = v12343;

    // 0x140ec0352: add rdx, rdi
    rdx = v12351;

    // 0x140ec0355: mov r9, qword ptr [rbp - 0x28]
    r9 = v11810;

    // 0x140ec0359: mov rcx, r9
    rcx = v12409;

    // 0x140ec035c: mov r15, qword ptr [rbp - 0x20]
    r15 = v11649;

    // 0x140ec0360: or rcx, r15
    rcx = v12413;

    // 0x140ec036b: sub rax, r8
    rax = v12393;

    // 0x140ec036e: add rdx, r8
    rdx = v12401;

    // 0x140ec037b: add rcx, rdx
    rcx = t77;

    // 0x140ec0389: add rcx, rax
    rcx = v12455;

    // 0x140ec039d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9284;

    // 0x140ec03a1: sub rsi, rax
    rsi = t78;

    // 0x140ec03ae: add rsi, rcx
    rsi = t79;

    // 0x140ec03b8: mov rdx, r11
    rdx = v12249;

    // 0x140ec03bb: imul rdx, rsi
    rdx = v12518;

    // 0x140ec03bf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9310;

    // 0x140ec03c3: sub rdi, rdx
    rdi = t80;

    // 0x140ec03c6: sub rdi, rax
    rdi = t81;

    // 0x140ec03c9: add rdi, rcx
    rdi = t82;

    // 0x140ec03cc: mov rcx, r15
    rcx = v12413;

    // 0x140ec03cf: or rcx, r10
    rcx = v12372;

    // 0x140ec03d2: or rcx, r9
    rcx = v12409;

    // 0x140ec03dd: sub rsi, rdi
    rsi = v12518;

    // 0x140ec03e3: add rdx, rax
    rdx = t83;

    // 0x140ec03e6: add rdx, rdi
    rdx = v12616;

    // 0x140ec03f3: add rax, rdx
    rax = t84;

    // 0x140ec03fa: add rax, rsi
    rax = v12634;

    // 0x140ec0401: mov rcx, r12
    rcx = v12270;

    // 0x140ec0404: mov r9, qword ptr [rbp - 0x88]
    r9 = v9388;

    // 0x140ec040b: or rcx, r9
    rcx = t85;

    // 0x140ec040e: lea rax, [r12 + r9]
    rax = t86;

    // 0x140ec0412: mov rsi, rax
    rsi = v12676;

    // 0x140ec0415: sub rax, rcx
    rax = t87;

    // 0x140ec0425: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9349;

    // 0x140ec042c: sub rcx, r10
    rcx = t88;

    // 0x140ec0444: lea r13, [rcx + r15]
    r13 = t89;

    // 0x140ec0448: imul r13, r11
    r13 = v12731;

    // 0x140ec0456: mov rdi, r12
    rdi = v12270;

    // 0x140ec045c: and rsi, rcx
    rsi = t90;

    // 0x140ec045f: mov r8, r9
    r8 = v12667;

    // 0x140ec0462: shr r8, 0x22
    r8 = t91;

    // 0x140ec0466: mov rdx, r12
    rdx = v12270;

    // 0x140ec046f: or ebx, r8d
    rbx = t92;

    // 0x140ec0475: adc edx, r8d
    rdx = t93;

    // 0x140ec0478: and rax, rcx
    rax = t94;

    // 0x140ec047e: sbb edx, ebx
    rdx = t95;

    // 0x140ec0480: shl rdx, 0x22
    rdx = t96;

    // 0x140ec0484: add rdx, rax
    rdx = t97;

    // 0x140ec048a: or eax, r9d
    rax = t98;

    // 0x140ec048d: lea r14d, [r12 + r9]
    r14 = t99;

    // 0x140ec0491: mov rcx, r9
    rcx = v12667;

    // 0x140ec0494: mov edi, r14d
    rdi = t99;

    // 0x140ec0497: sub r14d, eax
    r14 = t100;

    // 0x140ec049a: sub r15, r13
    r15 = t101;

    // 0x140ec049d: mov rax, r15
    rax = v12865;

    // 0x140ec04a0: sub rax, r10
    rax = t102;

    // 0x140ec04aa: add rdx, rax
    rdx = t103;

    // 0x140ec04bc: and edi, esi
    rdi = t104;

    // 0x140ec04be: and r14d, esi
    r14 = t105;

    // 0x140ec04c1: mov r9, r12
    r9 = v12270;

    // 0x140ec04ce: mov rax, rcx
    rax = v12852;

    // 0x140ec04d1: shr rax, 0x1a
    rax = t106;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    r10 = t107;

    // 0x140ec04d9: or r9d, eax
    r9 = t108;

    // 0x140ec04e1: seta r8b
    r8 = t109;

    // 0x140ec04ea: seta bl
    rbx = t110;

    // 0x140ec04ed: add r10d, r8d
    r10 = t111;

    // 0x140ec04f0: mov edi, r10d
    rdi = t111;

    // 0x140ec04f3: and edi, esi
    rdi = t112;

    // 0x140ec04f5: sub r10d, r9d
    r10 = t113;

    // 0x140ec04f8: sub r10d, ebx
    r10 = t114;

    // 0x140ec04fb: and esi, r10d
    rsi = t115;

    // 0x140ec04fe: shl r10, 0x1a
    r10 = t116;

    // 0x140ec0502: or r14, r10
    r14 = t117;

    // 0x140ec0505: shr rcx, 0x34
    rcx = t118;

    // 0x140ec0517: or r10d, ecx
    r10 = t119;

    // 0x140ec051f: seta cl
    rcx = t120;

    // 0x140ec0522: add eax, r8d
    rax = t121;

    // 0x140ec052d: sete r11b
    r11 = t122;

    // 0x140ec0531: and r11d, r8d
    r11 = t123;

    // 0x140ec0534: or r11d, ecx
    r11 = t124;

    // 0x140ec053b: seta al
    rax = t125;

    // 0x140ec0548: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10142;

    // 0x140ec054f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10304;

    // 0x140ec055a: add r9d, ebx
    r9 = t126;

    // 0x140ec055d: neg r9d
    r9 = t127;

    // 0x140ec0569: sete cl
    rcx = t128;

    // 0x140ec056c: and ecx, ebx
    rcx = t129;

    // 0x140ec056e: or ecx, eax
    rcx = t130;

    // 0x140ec0570: add ecx, r10d
    rcx = t131;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    r12 = t132;

    // 0x140ec057a: add r12d, r11d
    r12 = t133;

    // 0x140ec057d: sub r12d, ecx
    r12 = t134;

    // 0x140ec058a: and rax, r14
    rax = t135;

    // 0x140ec058d: add rax, qword ptr [rbp - 0xc0]
    rax = t136;

    // 0x140ec0594: shl r12, 0x34
    r12 = t137;

    // 0x140ec0598: add rax, r12
    rax = t138;

    // 0x140ec059b: add r15, qword ptr [rbp - 0x90]
    r15 = t139;

    // 0x140ec05a2: add r13, qword ptr [rbp - 0x68]
    r13 = t140;

    // 0x140ec05a6: sub rax, rdx
    rax = v13301;

    // 0x140ec05a9: sub r15, rdx
    r15 = v13309;

    // 0x140ec05ac: add r13, rdx
    r13 = v13317;

    // 0x140ec05af: mov r8, qword ptr [rbp - 0x30]
    r8 = v12415;

    // 0x140ec05b7: sub r15, rax
    r15 = v13333;

    // 0x140ec05ba: add r13, rax
    r13 = v13341;

    // 0x140ec05c7: add rax, r13
    rax = t141;

    // 0x140ec05ca: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12170;

    // 0x140ec05d5: add rax, r15
    rax = v13373;

    // 0x140ec05d8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8600;

    // 0x140ec05e7: or rdx, rsi
    rdx = v13381;

    // 0x140ec05ea: mov r15, rsi
    r15 = v13381;

    // 0x140ec05ed: mov r9, qword ptr [rbp - 0x180]
    r9 = v8633;

    // 0x140ec05f4: or rdx, r9
    rdx = v13424;

    // 0x140ec05f7: or rdx, qword ptr [rbp - 0x28]
    rdx = v13426;

    // 0x140ec05fb: mov rsi, qword ptr [rbp - 0x168]
    rsi = v8914;

    // 0x140ec0602: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9619;

    // 0x140ec060c: imul rdx, rsi
    rdx = v13444;

    // 0x140ec0613: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8845;

    // 0x140ec061a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9362;

    // 0x140ec0621: sub rsi, rdi
    rsi = v13464;

    // 0x140ec0629: mov r13, qword ptr [rbp - 0x120]
    r13 = v9662;

    // 0x140ec0630: sub r13, rdi
    r13 = v13480;

    // 0x140ec0633: sub r13, rsi
    r13 = v13482;

    // 0x140ec063a: add r13, rsi
    r13 = v13476;

    // 0x140ec063d: add rdi, r13
    rdi = v13502;

    // 0x140ec0647: add r13, rdi
    r13 = v13510;

    // 0x140ec064a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10928;

    // 0x140ec0658: mov r8, qword ptr [rbp - 0x148]
    r8 = v9375;

    // 0x140ec065f: mov r10, qword ptr [rbp - 0x140]
    r10 = v9442;

    // 0x140ec0666: sub r8, r10
    r8 = v13547;

    // 0x140ec0687: or rsi, r15
    rsi = v13422;

    // 0x140ec068a: mov r14, qword ptr [rbp - 0x20]
    r14 = v12578;

    // 0x140ec068e: or rsi, r14
    rsi = v13602;

    // 0x140ec0695: add rsi, r10
    rsi = v13549;

    // 0x140ec0698: mov r11, qword ptr [rbp - 0x150]
    r11 = v9416;

    // 0x140ec06b0: mov r10, qword ptr [rbp - 0x158]
    r10 = v9403;

    // 0x140ec06de: mov r11, qword ptr [rbp - 0x78]
    r11 = v9497;

    // 0x140ec06e2: or r11, qword ptr [rbp - 0x178]
    r11 = v9185;

    // 0x140ec06e9: mov r12, qword ptr [rbp - 0x160]
    r12 = v8598;

    // 0x140ec06f0: mov r11, qword ptr [rbp - 0x60]
    r11 = v12172;

    // 0x140ec06f8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v12478;

    // 0x140ec0701: mov rbx, qword ptr [rbp - 0x70]
    rbx = v12646;

    // 0x140ec0722: setne al
    rax = t142;

    // 0x140ec0725: or al, r9b
    rax = t143;

    // 0x140ec0728: and al, cl
    rax = t143;

    // 0x140ec072d: or rax, r8
    rax = v13794;

    // 0x140ec0734: imul rax, rdi
    rax = v13647;

    // 0x140ec075e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v9429;

    // 0x140ec0765: mov rax, qword ptr [rbp - 0x98]
    rax = v9297;

    // 0x140ec076c: sub rcx, rax
    rcx = v13860;

    // 0x140ec076f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12249;

    // 0x140ec0776: imul rsi, rcx
    rsi = v13864;

    // 0x140ec077a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10014;

    // 0x140ec0781: sub rdx, rax
    rdx = v13878;

    // 0x140ec0784: sub rdx, rsi
    rdx = t144;

    // 0x140ec078b: add rax, rsi
    rax = v13874;

    // 0x140ec078e: sub rcx, rsi
    rcx = t145;

    // 0x140ec0791: add rax, rdx
    rax = v13900;

    // 0x140ec0794: sub rcx, rdx
    rcx = v13908;

    // 0x140ec079b: add rcx, rax
    rcx = v13916;

    // 0x140ec07d0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10635;

    // 0x140ec07f0: add rcx, rdx
    rcx = v13998;

    // 0x140ec07f3: imul rcx, qword ptr [rbp - 0x18]
    rcx = v14000;

    // 0x140ec080d: sub rdx, rsi
    rdx = v14012;

    // 0x140ec0822: sub rdx, rdi
    rdx = v14034;

    // 0x140ec0837: sub rdx, r8
    rdx = v14056;

    // 0x140ec084b: add rax, qword ptr [rbp - 0xa8]
    rax = v9336;

    // 0x140ec0855: add rax, rsi
    rax = v14108;

    // 0x140ec0858: add rax, rdi
    rax = v14116;

    // 0x140ec085b: add rax, r8
    rax = v14124;

    // 0x140ec085e: add rax, r9
    rax = v14132;

    // 0x140ec0878: pop rbp
    rbp = v7676;

    // 0x1403a7ef3: mov rsp, r12
    rsp = v13704;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13719;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13732;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13387;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13456;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13530;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13615;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7142;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13936;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a7f03: ret
    rsp = 0x7fff001ff240;

    // 0x1403be1e3: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1403be1e8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t146;
    *(uint8_t*)0x7fff001fee4e = t147;
    *(uint8_t*)0x7fff001fee4d = t148;
    *(uint8_t*)0x7fff001fee4c = t149;
    *(uint8_t*)0x7fff001fee4b = t150;
    *(uint8_t*)0x7fff001fee4a = t151;
    *(uint8_t*)0x7fff001fee49 = t152;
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
    *(uint8_t*)0x7fff001fee77 = t153;
    *(uint8_t*)0x7fff001fee76 = t154;
    *(uint8_t*)0x7fff001fee75 = t155;
    *(uint8_t*)0x7fff001fee74 = t156;
    *(uint8_t*)0x7fff001fee73 = t157;
    *(uint8_t*)0x7fff001fee72 = t158;
    *(uint8_t*)0x7fff001fee71 = t159;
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
    *(uint8_t*)0x7fff001fee97 = t160;
    *(uint8_t*)0x7fff001fee96 = t161;
    *(uint8_t*)0x7fff001fee95 = t162;
    *(uint8_t*)0x7fff001fee94 = t163;
    *(uint8_t*)0x7fff001fee93 = t164;
    *(uint8_t*)0x7fff001fee92 = t165;
    *(uint8_t*)0x7fff001fee91 = t166;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t167;
    *(uint8_t*)0x7fff001feece = t168;
    *(uint8_t*)0x7fff001feecd = t169;
    *(uint8_t*)0x7fff001feecc = t170;
    *(uint8_t*)0x7fff001feecb = t171;
    *(uint8_t*)0x7fff001feeca = t172;
    *(uint8_t*)0x7fff001feec9 = t173;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t181;
    *(uint8_t*)0x7fff001fef2e = t182;
    *(uint8_t*)0x7fff001fef2d = t183;
    *(uint8_t*)0x7fff001fef2c = t184;
    *(uint8_t*)0x7fff001fef2b = t185;
    *(uint8_t*)0x7fff001fef2a = t186;
    *(uint8_t*)0x7fff001fef29 = t187;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t188;
    *(uint8_t*)0x7fff001fef3e = t189;
    *(uint8_t*)0x7fff001fef3d = t190;
    *(uint8_t*)0x7fff001fef3c = t191;
    *(uint8_t*)0x7fff001fef3b = t192;
    *(uint8_t*)0x7fff001fef3a = t193;
    *(uint8_t*)0x7fff001fef39 = t194;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t195;
    *(uint8_t*)0x7fff001fef46 = t196;
    *(uint8_t*)0x7fff001fef45 = t197;
    *(uint8_t*)0x7fff001fef44 = t198;
    *(uint8_t*)0x7fff001fef43 = t199;
    *(uint8_t*)0x7fff001fef42 = t200;
    *(uint8_t*)0x7fff001fef41 = t201;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t202;
    *(uint8_t*)0x7fff001fef66 = t203;
    *(uint8_t*)0x7fff001fef65 = t204;
    *(uint8_t*)0x7fff001fef64 = t205;
    *(uint8_t*)0x7fff001fef63 = t206;
    *(uint8_t*)0x7fff001fef62 = t207;
    *(uint8_t*)0x7fff001fef61 = t208;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t209;
    *(uint8_t*)0x7fff001fef96 = t210;
    *(uint8_t*)0x7fff001fef95 = t211;
    *(uint8_t*)0x7fff001fef94 = t212;
    *(uint8_t*)0x7fff001fef93 = t213;
    *(uint8_t*)0x7fff001fef92 = t214;
    *(uint8_t*)0x7fff001fef91 = t215;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t216;
    *(uint8_t*)0x7fff001fef9e = t217;
    *(uint8_t*)0x7fff001fef9d = t218;
    *(uint8_t*)0x7fff001fef9c = t219;
    *(uint8_t*)0x7fff001fef9b = t220;
    *(uint8_t*)0x7fff001fef9a = t221;
    *(uint8_t*)0x7fff001fef99 = t222;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t223;
    *(uint8_t*)0x7fff001fefb6 = t224;
    *(uint8_t*)0x7fff001fefb5 = t225;
    *(uint8_t*)0x7fff001fefb4 = t226;
    *(uint8_t*)0x7fff001fefb3 = t227;
    *(uint8_t*)0x7fff001fefb2 = t228;
    *(uint8_t*)0x7fff001fefb1 = t229;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403be1f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a1776f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a17780: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14276c14b: push rbp
    *(uint8_t*)0x7fff001fee37 = t202;
    *(uint8_t*)0x7fff001fee36 = t203;
    *(uint8_t*)0x7fff001fee35 = t204;
    *(uint8_t*)0x7fff001fee34 = t205;
    *(uint8_t*)0x7fff001fee33 = t206;
    *(uint8_t*)0x7fff001fee32 = t207;
    *(uint8_t*)0x7fff001fee31 = t208;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14276c169: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t230;
    *(uint8_t*)0x7fff001fecd6 = t231;
    *(uint8_t*)0x7fff001fecd5 = t232;
    *(uint8_t*)0x7fff001fecd4 = t233;
    *(uint8_t*)0x7fff001fecd3 = t234;
    *(uint8_t*)0x7fff001fecd2 = t235;
    *(uint8_t*)0x7fff001fecd1 = t236;
    *(uint64_t*)0x7fff001fecd0 = v2796;

    // 0x14276c185: shr eax, 0x1f
    *(bytes<0>*)<sym> = t237;

    // 0x14276c1b1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x35775fa8f252a4d3;

    // 0x14276c1c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x35775fa8f252a4d4;

    // 0x14276c1e9: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xb0;
    *(uint8_t*)0x7fff001fed9e = 0x15;
    *(uint8_t*)0x7fff001fed9d = 0x26;
    *(uint8_t*)0x7fff001fed9c = 0x62;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0xf1;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v2933;

    // 0x14276c1f7: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14276c202: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t238;
    *(uint8_t*)0x7fff001fee06 = t239;
    *(uint8_t*)0x7fff001fee05 = t240;
    *(uint8_t*)0x7fff001fee04 = t241;
    *(uint8_t*)0x7fff001fee03 = t242;
    *(uint8_t*)0x7fff001fee02 = t243;
    *(uint8_t*)0x7fff001fee01 = t244;
    *(uint64_t*)0x7fff001fee00 = v2969;

    // 0x14276c20a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t245;
    *(uint8_t*)0x7fff001fed3e = t246;
    *(uint8_t*)0x7fff001fed3d = t247;
    *(uint8_t*)0x7fff001fed3c = t248;
    *(uint8_t*)0x7fff001fed3b = t249;
    *(uint8_t*)0x7fff001fed3a = t250;
    *(uint8_t*)0x7fff001fed39 = t251;
    *(uint64_t*)0x7fff001fed38 = v2982;

    // 0x14276c215: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2995;

    // 0x14276c220: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t252;
    *(uint8_t*)0x7fff001fed4e = t253;
    *(uint8_t*)0x7fff001fed4d = t254;
    *(uint8_t*)0x7fff001fed4c = t255;
    *(uint8_t*)0x7fff001fed4b = t256;
    *(uint8_t*)0x7fff001fed4a = t257;
    *(uint8_t*)0x7fff001fed49 = t258;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x14276c22e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t259;
    *(uint8_t*)0x7fff001fedfe = t260;
    *(uint8_t*)0x7fff001fedfd = t261;
    *(uint8_t*)0x7fff001fedfc = t262;
    *(uint8_t*)0x7fff001fedfb = t263;
    *(uint8_t*)0x7fff001fedfa = t264;
    *(uint8_t*)0x7fff001fedf9 = t265;
    *(uint64_t*)0x7fff001fedf8 = v3021;

    // 0x14276c239: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3034;

    // 0x14276c247: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3047;

    // 0x14276c255: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3060;

    // 0x14276c263: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t266;
    *(uint8_t*)0x7fff001fecfe = t267;
    *(uint8_t*)0x7fff001fecfd = t268;
    *(uint8_t*)0x7fff001fecfc = t269;
    *(uint8_t*)0x7fff001fecfb = t270;
    *(uint8_t*)0x7fff001fecfa = t271;
    *(uint8_t*)0x7fff001fecf9 = t272;
    *(uint64_t*)0x7fff001fecf8 = v3073;

    // 0x14276c271: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3086;

    // 0x14276c27c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t273;
    *(uint8_t*)0x7fff001fecf6 = t274;
    *(uint8_t*)0x7fff001fecf5 = t275;
    *(uint8_t*)0x7fff001fecf4 = t276;
    *(uint8_t*)0x7fff001fecf3 = t277;
    *(uint8_t*)0x7fff001fecf2 = t278;
    *(uint8_t*)0x7fff001fecf1 = t279;
    *(uint64_t*)0x7fff001fecf0 = v3099;

    // 0x14276c28a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t280;
    *(uint8_t*)0x7fff001fed06 = t281;
    *(uint8_t*)0x7fff001fed05 = t282;
    *(uint8_t*)0x7fff001fed04 = t283;
    *(uint8_t*)0x7fff001fed03 = t284;
    *(uint8_t*)0x7fff001fed02 = t285;
    *(uint8_t*)0x7fff001fed01 = t286;
    *(uint64_t*)0x7fff001fed00 = v3112;

    // 0x14276c298: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t287;
    *(uint8_t*)0x7fff001fecee = t288;
    *(uint8_t*)0x7fff001feced = t289;
    *(uint8_t*)0x7fff001fecec = t290;
    *(uint8_t*)0x7fff001feceb = t291;
    *(uint8_t*)0x7fff001fecea = t292;
    *(uint8_t*)0x7fff001fece9 = t293;
    *(uint64_t*)0x7fff001fece8 = v3125;

    // 0x14276c2a6: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3138;

    // 0x14276c2b4: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3151;

    // 0x14276c2c2: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t294;
    *(uint8_t*)0x7fff001fecce = t295;
    *(uint8_t*)0x7fff001feccd = t296;
    *(uint8_t*)0x7fff001feccc = t297;
    *(uint8_t*)0x7fff001feccb = t298;
    *(uint8_t*)0x7fff001fecca = t299;
    *(uint8_t*)0x7fff001fecc9 = t300;
    *(uint64_t*)0x7fff001fecc8 = v3164;

    // 0x14276c31c: mov dword ptr [r9 + r8], edi
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14276c3a5: cmp r11, rbx
    *(bytes<0>*)<sym> = 0xee52f78daa04017b;

    // 0x14276c3a8: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x14276c3b9: cmp r11, rbx
    *(bytes<0>*)<sym> = 0xee52f78daa04017c;

    // 0x14276c3f1: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3431;

    // 0x14276c419: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001ff1d8 = v3527;

    // 0x14276c464: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v3202;

    // 0x14276c4d7: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3745;

    // 0x14276c516: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3809;

    // 0x14276c555: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3873;

    // 0x14276c594: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3937;

    // 0x14276c5d0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4001;

    // 0x14276c60f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4065;

    // 0x14276c64e: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14276c775: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3427;

    // 0x14276c77c: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4493;

    // 0x14276c7c1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4570;

    // 0x14276c898: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x37;
    *(uint8_t*)0x7fff001fed66 = 0xcd;
    *(uint8_t*)0x7fff001fed65 = 0x59;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0xd7;
    *(uint8_t*)0x7fff001fed62 = 0xca;
    *(uint8_t*)0x7fff001fed61 = 0x75;
    *(uint64_t*)0x7fff001fed60 = v4825;

    // 0x14276c8b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x7c;
    *(uint8_t*)0x7fff001fed76 = 0x37;
    *(uint8_t*)0x7fff001fed75 = 0xfb;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0x4f;
    *(uint8_t*)0x7fff001fed71 = 0xfb;
    *(uint64_t*)0x7fff001fed70 = v4860;

    // 0x14276c8f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0x7f;
    *(uint8_t*)0x7fff001fed7d = 0x97;
    *(uint8_t*)0x7fff001fed7c = 0xa2;
    *(uint8_t*)0x7fff001fed7b = 0xf;
    *(uint8_t*)0x7fff001fed7a = 0x5e;
    *(uint8_t*)0x7fff001fed79 = 0x5e;
    *(uint64_t*)0x7fff001fed78 = v4940;

    // 0x14276c90b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4962;

    // 0x14276c96f: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x73;
    *(uint8_t*)0x7fff001fedee = 0xb9;
    *(uint8_t*)0x7fff001feded = 0x74;
    *(uint8_t*)0x7fff001fedec = 0xd6;
    *(uint8_t*)0x7fff001fedeb = 0x21;
    *(uint8_t*)0x7fff001fedea = 0x1c;
    *(uint8_t*)0x7fff001fede9 = 0xba;
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x14276c979: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x38;

    // 0x14276c984: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5118;

    // 0x14276c9ac: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14276c9ec: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14276ca36: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ed24dbf827f645a;

    // 0x14276ca3f: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14276ca6d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5386;

    // 0x14276ca7b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xe9;
    *(uint8_t*)0x7fff001fed6d = 0xcc;
    *(uint8_t*)0x7fff001fed6c = 0x6b;
    *(uint8_t*)0x7fff001fed6b = 0x7b;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x27;
    *(uint64_t*)0x7fff001fed68 = v5415;

    // 0x14276ca8b: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5433;

    // 0x14276cb23: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14276cb29: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5624;

    // 0x14276cb35: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5644;

    // 0x14276cb4c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4b86fb475cf13fb6;

    // 0x14276cb55: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5685;

    // 0x14276cb92: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5bc21f114fa677c6;

    // 0x14276cb98: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14276cbe1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb85f168353e4cfc;

    // 0x14276cbf2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5869;

    // 0x14276cc30: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001feca7 = 0xb4;
    *(uint8_t*)0x7fff001feca6 = 0xc0;
    *(uint8_t*)0x7fff001feca5 = 0x35;
    *(uint8_t*)0x7fff001feca4 = 0x72;
    *(uint8_t*)0x7fff001feca3 = 0x8d;
    *(uint8_t*)0x7fff001feca2 = 0x4a;
    *(uint8_t*)0x7fff001feca1 = 0xc7;
    *(uint64_t*)0x7fff001feca0 = v5926;

    // 0x14276cc77: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6023;

    // 0x14276cc8e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xa4;
    *(uint8_t*)0x7fff001fedde = 0x52;
    *(uint8_t*)0x7fff001feddd = 0xab;
    *(uint8_t*)0x7fff001feddc = 0x56;
    *(uint8_t*)0x7fff001feddb = 0xb4;
    *(uint8_t*)0x7fff001fedda = 0xd0;
    *(uint8_t*)0x7fff001fedd9 = 0x6d;
    *(uint64_t*)0x7fff001fedd8 = v6057;

    // 0x14276ccb3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6118;

    // 0x14276ccbb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6136;

    // 0x14276cd1a: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0x52;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0xb4;
    *(uint8_t*)0x7fff001fee42 = 0xd0;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v6065;

    // 0x14276cd1e: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v6227;

    // 0x14276cd4f: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6225;

    // 0x14276cd56: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6351;

    // 0x14276cd61: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
    *(uint64_t*)0x7fff001fee70 = v6373;

    // 0x14276cd84: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6417;

    // 0x14276cd96: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v6450;

    // 0x14276cdc1: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6495;

    // 0x14276cdd4: mov qword ptr [r12 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v6485;

    // 0x14276cdef: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6561;

    // 0x14276cdf6: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6579;

    // 0x14276ce17: mov qword ptr [r12 + 0xd8], rax
    *(uint64_t*)0x7fff001fef18 = v6639;

    // 0x14276ce22: mov qword ptr [r12 + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v6658;

    // 0x14276ce67: or esi, eax
    *(bytes<0>*)<sym> = t322;

    // 0x14276ce69: cmp rdi, r8
    *(bytes<0>*)<sym> = t323;

    // 0x14276ce6c: adc edx, eax
    *(bytes<0>*)<sym> = t324;

    // 0x14276ce71: cmp rdi, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x14276ce74: sbb edx, esi
    *(bytes<0>*)<sym> = t326;

    // 0x14276cead: or edi, esi
    *(bytes<0>*)<sym> = t327;

    // 0x14276ceaf: cmp r10, rcx
    *(bytes<0>*)<sym> = v6828;

    // 0x14276ceb2: adc r15d, esi
    *(bytes<0>*)<sym> = t328;

    // 0x14276ceb8: cmp r10, r9
    *(bytes<0>*)<sym> = t329;

    // 0x14276cebb: sbb r15d, edi
    *(bytes<0>*)<sym> = t330;

    // 0x14276cedc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v6948;

    // 0x14276cf1c: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7019;

    // 0x14276cf3c: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v7054;

    // 0x14276cf5c: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v7089;

    // 0x14276cfaf: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v7142;

    // 0x14276cfbc: movzx ecx, al
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x14276cfd8: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v7166;

    // 0x14276cfe0: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7260;

    // 0x14276cfe8: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7252;

    // 0x14276d00c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
    *(uint64_t*)0x7fff001fefb0 = v7319;

    // 0x14276d06c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7432;

    // 0x14276d08f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7462;

    // 0x14276d0c7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7515;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7680;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t354;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1f7 = v2644;
    *(uint8_t*)0x7fff001ff1f6 = v2645;
    *(uint8_t*)0x7fff001ff1f5 = v2646;
    *(uint8_t*)0x7fff001ff1f4 = v2647;
    *(uint8_t*)0x7fff001ff1f3 = v2648;
    *(uint8_t*)0x7fff001ff1f2 = v2649;
    *(uint8_t*)0x7fff001ff1f1 = v2650;
    *(uint8_t*)0x7fff001ff1f0 = v2651;
    *(uint8_t*)0x7fff001ff1ef = v7328;
    *(uint8_t*)0x7fff001ff1ee = v7329;
    *(uint8_t*)0x7fff001ff1ed = v7330;
    *(uint8_t*)0x7fff001ff1ec = v7331;
    *(uint8_t*)0x7fff001ff1eb = v7332;
    *(uint8_t*)0x7fff001ff1ea = v7333;
    *(uint8_t*)0x7fff001ff1e9 = v7334;
    *(uint128_t*)0x7fff001ff1e8 = v7766;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t355;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v7269;
    *(uint8_t*)0x7fff001ff1d6 = v7270;
    *(uint8_t*)0x7fff001ff1d5 = v7271;
    *(uint8_t*)0x7fff001ff1d4 = v7272;
    *(uint8_t*)0x7fff001ff1d3 = v7273;
    *(uint8_t*)0x7fff001ff1d2 = v7274;
    *(uint8_t*)0x7fff001ff1d1 = v7275;
    *(uint8_t*)0x7fff001ff1d0 = v7276;
    *(uint8_t*)0x7fff001ff1cf = v7197;
    *(uint8_t*)0x7fff001ff1ce = v7198;
    *(uint8_t*)0x7fff001ff1cd = v7199;
    *(uint8_t*)0x7fff001ff1cc = v7200;
    *(uint8_t*)0x7fff001ff1cb = v7201;
    *(uint8_t*)0x7fff001ff1ca = v7202;
    *(uint8_t*)0x7fff001ff1c9 = v7203;
    *(uint128_t*)0x7fff001ff1c8 = v7827;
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
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t356;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2494;
    *(uint8_t*)0x7fff001ff186 = v2495;
    *(uint8_t*)0x7fff001ff185 = v2496;
    *(uint8_t*)0x7fff001ff184 = v2497;
    *(uint8_t*)0x7fff001ff183 = v2498;
    *(uint8_t*)0x7fff001ff182 = v2499;
    *(uint8_t*)0x7fff001ff181 = v2500;
    *(uint8_t*)0x7fff001ff180 = v2501;
    *(uint8_t*)0x7fff001ff17f = v2483;
    *(uint8_t*)0x7fff001ff17e = v2484;
    *(uint8_t*)0x7fff001ff17d = v2485;
    *(uint8_t*)0x7fff001ff17c = v2486;
    *(uint8_t*)0x7fff001ff17b = v2487;
    *(uint8_t*)0x7fff001ff17a = v2488;
    *(uint8_t*)0x7fff001ff179 = v2489;
    *(uint128_t*)0x7fff001ff178 = v7978;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t357;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v6957;
    *(uint8_t*)0x7fff001ff166 = v6958;
    *(uint8_t*)0x7fff001ff165 = v6959;
    *(uint8_t*)0x7fff001ff164 = v6960;
    *(uint8_t*)0x7fff001ff163 = v6961;
    *(uint8_t*)0x7fff001ff162 = v6962;
    *(uint8_t*)0x7fff001ff161 = v6963;
    *(uint8_t*)0x7fff001ff15f = v6667;
    *(uint8_t*)0x7fff001ff15e = v6668;
    *(uint8_t*)0x7fff001ff15d = v6669;
    *(uint8_t*)0x7fff001ff15c = v6670;
    *(uint8_t*)0x7fff001ff15b = v6671;
    *(uint8_t*)0x7fff001ff15a = v6672;
    *(uint8_t*)0x7fff001ff159 = v6673;
    *(uint128_t*)0x7fff001ff158 = v8039;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x1;
    *(uint8_t*)0x7fff001ff13b = 0x40;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x3d;
    *(uint128_t*)0x7fff001ff138 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x7f;
    *(uint8_t*)0x7fff001ff124 = 0xff;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x1f;
    *(uint8_t*)0x7fff001ff121 = 0xf0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x7fff001ff0000000000000000000;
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
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x2;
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
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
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
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t358;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2143;
    *(uint8_t*)0x7fff001ff0b6 = v2144;
    *(uint8_t*)0x7fff001ff0b5 = v2145;
    *(uint8_t*)0x7fff001ff0b4 = v2146;
    *(uint8_t*)0x7fff001ff0b3 = v2147;
    *(uint8_t*)0x7fff001ff0b2 = v2148;
    *(uint8_t*)0x7fff001ff0b1 = v2149;
    *(uint8_t*)0x7fff001ff0b0 = v2150;
    *(uint8_t*)0x7fff001ff0af = v6382;
    *(uint8_t*)0x7fff001ff0ae = v6383;
    *(uint8_t*)0x7fff001ff0ad = v6384;
    *(uint8_t*)0x7fff001ff0ac = v6385;
    *(uint8_t*)0x7fff001ff0ab = v6386;
    *(uint8_t*)0x7fff001ff0aa = v6387;
    *(uint8_t*)0x7fff001ff0a9 = v6388;
    *(uint128_t*)0x7fff001ff0a8 = v8370;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t359;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v6272;
    *(uint8_t*)0x7fff001ff086 = v6273;
    *(uint8_t*)0x7fff001ff085 = v6274;
    *(uint8_t*)0x7fff001ff084 = v6275;
    *(uint8_t*)0x7fff001ff083 = v6276;
    *(uint8_t*)0x7fff001ff082 = v6277;
    *(uint8_t*)0x7fff001ff081 = v6278;
    *(uint8_t*)0x7fff001ff07f = v6261;
    *(uint8_t*)0x7fff001ff07e = v6262;
    *(uint8_t*)0x7fff001ff07d = v6263;
    *(uint8_t*)0x7fff001ff07c = v6264;
    *(uint8_t*)0x7fff001ff07b = v6265;
    *(uint8_t*)0x7fff001ff07a = v6266;
    *(uint8_t*)0x7fff001ff079 = v6267;
    *(uint128_t*)0x7fff001ff078 = v8461;

    // 0x141c82170: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff078 = v8516;

    // 0x141c82181: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff21f = 0xba;
    *(uint8_t*)0x7fff001ff21e = 0x66;
    *(uint8_t*)0x7fff001ff21d = 0x38;
    *(uint8_t*)0x7fff001ff21c = 0x80;
    *(uint8_t*)0x7fff001ff21b = 0xc6;
    *(uint8_t*)0x7fff001ff21a = 0xf5;
    *(uint8_t*)0x7fff001ff219 = 0xcd;
    *(uint64_t*)0x7fff001ff218 = v8537;

    // 0x140ebf6c5: push rbp
    *(uint8_t*)0x7fff001ff067 = t360;
    *(uint8_t*)0x7fff001ff066 = t361;
    *(uint8_t*)0x7fff001ff065 = t362;
    *(uint8_t*)0x7fff001ff064 = t363;
    *(uint8_t*)0x7fff001ff063 = t364;
    *(uint8_t*)0x7fff001ff062 = t365;
    *(uint8_t*)0x7fff001ff061 = t366;
    *(uint64_t*)0x7fff001ff060 = v7676;

    // 0x140ebf6e5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x239e781141ae951;

    // 0x140ebf6e8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001ff05c = 0x0;

    // 0x140ebf6f8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd3afed32436921f5;

    // 0x140ebf6fe: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v8633;

    // 0x140ebf711: cmp r12, rax
    *(bytes<0>*)<sym> = 0x239e781141ae952;

    // 0x140ebf717: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001ff028 = v8663;

    // 0x140ebf72e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfbe646fe70a2c51e;

    // 0x140ebf734: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001ff000 = v8695;

    // 0x140ebf742: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfbe646fe70a2c51d;

    // 0x140ebf754: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd3afed32436921f6;

    // 0x140ebf75b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v8737;

    // 0x140ebf77c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001ff018 = v8770;

    // 0x140ebf797: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fefe8 = v8809;

    // 0x140ebf7a5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001ff048 = v8676;

    // 0x140ebf7af: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fefb7 = 0x12;
    *(uint8_t*)0x7fff001fefb6 = 0xfe;
    *(uint8_t*)0x7fff001fefb5 = 0xcd;
    *(uint8_t*)0x7fff001fefb4 = 0xd2;
    *(uint8_t*)0x7fff001fefb3 = 0x13;
    *(uint8_t*)0x7fff001fefb2 = 0xd6;
    *(uint8_t*)0x7fff001fefb1 = 0xc1;
    *(uint64_t*)0x7fff001fefb0 = v8845;

    // 0x140ebf7c3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fefe7 = 0xba;
    *(uint8_t*)0x7fff001fefe6 = 0x66;
    *(uint8_t*)0x7fff001fefe5 = 0x38;
    *(uint8_t*)0x7fff001fefe4 = 0x80;
    *(uint8_t*)0x7fff001fefe3 = 0xc6;
    *(uint8_t*)0x7fff001fefe2 = 0xf5;
    *(uint8_t*)0x7fff001fefe1 = 0xcd;
    *(uint64_t*)0x7fff001fefe0 = v8600;

    // 0x140ebf7eb: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8914;

    // 0x140ebf860: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001ff040 = v8933;

    // 0x140ebf893: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001ff038 = v9018;

    // 0x140ebf8b1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001ff050 = v9140;

    // 0x140ebf8cf: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v9185;

    // 0x140ebf902: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8598;

    // 0x140ebf90d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fefaf = 0x41;
    *(uint8_t*)0x7fff001fefae = 0xdd;
    *(uint8_t*)0x7fff001fefad = 0xd4;
    *(uint8_t*)0x7fff001fefac = 0xcc;
    *(uint8_t*)0x7fff001fefab = 0xcd;
    *(uint8_t*)0x7fff001fefaa = 0x32;
    *(uint8_t*)0x7fff001fefa9 = 0x95;
    *(uint64_t*)0x7fff001fefa8 = v9258;

    // 0x140ebf918: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001ff037 = t367;
    *(uint8_t*)0x7fff001ff036 = t368;
    *(uint8_t*)0x7fff001ff035 = t369;
    *(uint8_t*)0x7fff001ff034 = t370;
    *(uint8_t*)0x7fff001ff033 = t371;
    *(uint8_t*)0x7fff001ff032 = t372;
    *(uint8_t*)0x7fff001ff031 = t373;
    *(uint64_t*)0x7fff001ff030 = v9271;

    // 0x140ebf920: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fefff = t374;
    *(uint8_t*)0x7fff001feffe = t375;
    *(uint8_t*)0x7fff001feffd = t376;
    *(uint8_t*)0x7fff001feffc = t377;
    *(uint8_t*)0x7fff001feffb = t378;
    *(uint8_t*)0x7fff001feffa = t379;
    *(uint8_t*)0x7fff001feff9 = t380;
    *(uint64_t*)0x7fff001feff8 = v9284;

    // 0x140ebf928: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9297;

    // 0x140ebf933: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001feff0 = v9310;

    // 0x140ebf93e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001ff020 = v9323;

    // 0x140ebf949: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x3d;
    *(uint64_t*)0x7fff001fefb8 = v9336;

    // 0x140ebf957: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fefd7 = t381;
    *(uint8_t*)0x7fff001fefd6 = t382;
    *(uint8_t*)0x7fff001fefd5 = t383;
    *(uint8_t*)0x7fff001fefd4 = t384;
    *(uint8_t*)0x7fff001fefd3 = t385;
    *(uint8_t*)0x7fff001fefd2 = t386;
    *(uint8_t*)0x7fff001fefd1 = t387;
    *(uint64_t*)0x7fff001fefd0 = v9349;

    // 0x140ebf965: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9362;

    // 0x140ebf973: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fef1f = t388;
    *(uint8_t*)0x7fff001fef1e = t389;
    *(uint8_t*)0x7fff001fef1d = t390;
    *(uint8_t*)0x7fff001fef1c = t391;
    *(uint8_t*)0x7fff001fef1b = t392;
    *(uint8_t*)0x7fff001fef1a = t393;
    *(uint8_t*)0x7fff001fef19 = t394;
    *(uint64_t*)0x7fff001fef18 = v9375;

    // 0x140ebf981: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fefdf = t395;
    *(uint8_t*)0x7fff001fefde = t396;
    *(uint8_t*)0x7fff001fefdd = t397;
    *(uint8_t*)0x7fff001fefdc = t398;
    *(uint8_t*)0x7fff001fefdb = t399;
    *(uint8_t*)0x7fff001fefda = t400;
    *(uint8_t*)0x7fff001fefd9 = t401;
    *(uint64_t*)0x7fff001fefd8 = v9388;

    // 0x140ebf996: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v9403;

    // 0x140ebf9a4: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v9416;

    // 0x140ebf9b2: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001feef7 = t402;
    *(uint8_t*)0x7fff001feef6 = t403;
    *(uint8_t*)0x7fff001feef5 = t404;
    *(uint8_t*)0x7fff001feef4 = t405;
    *(uint8_t*)0x7fff001feef3 = t406;
    *(uint8_t*)0x7fff001feef2 = t407;
    *(uint8_t*)0x7fff001feef1 = t408;
    *(uint64_t*)0x7fff001feef0 = v9429;

    // 0x140ebf9c0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9442;

    // 0x140ebf9d2: mov qword ptr [r15 + rcx], r14
    *(uint64_t*)0x7fff001feec0 = v9160;

    // 0x140ebf9f0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v9497;

    // 0x140ebfa57: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0xd;
    *(uint64_t*)0x7fff001fef48 = v9619;

    // 0x140ebfa62: mov word ptr [rsi + r8], ax
    *(uint16_t*)0x7fff001feec0 = 0xd10;

    // 0x140ebfa88: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fef47 = 0x5c;
    *(uint8_t*)0x7fff001fef46 = 0x56;
    *(uint8_t*)0x7fff001fef45 = 0x60;
    *(uint8_t*)0x7fff001fef44 = 0xbf;
    *(uint8_t*)0x7fff001fef43 = 0xfc;
    *(uint8_t*)0x7fff001fef42 = 0x6f;
    *(uint8_t*)0x7fff001fef41 = 0x3c;
    *(uint64_t*)0x7fff001fef40 = v9662;

    // 0x140ebfaa6: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fef3f = 0xa;
    *(uint8_t*)0x7fff001fef3e = 0xd4;
    *(uint8_t*)0x7fff001fef3d = 0x2d;
    *(uint8_t*)0x7fff001fef3c = 0x73;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0xda;
    *(uint8_t*)0x7fff001fef39 = 0xa9;
    *(uint64_t*)0x7fff001fef38 = v9697;

    // 0x140ebfabc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x72;
    *(uint8_t*)0x7fff001fef35 = 0x1b;
    *(uint8_t*)0x7fff001fef34 = 0x40;
    *(uint8_t*)0x7fff001fef33 = 0xe4;
    *(uint8_t*)0x7fff001fef32 = 0xb0;
    *(uint8_t*)0x7fff001fef31 = 0x44;
    *(uint64_t*)0x7fff001fef30 = v9724;

    // 0x140ebfac7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fef2f = 0xff;
    *(uint8_t*)0x7fff001fef2e = 0xff;
    *(uint8_t*)0x7fff001fef2d = 0xff;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0xff;
    *(uint8_t*)0x7fff001fef2a = 0xff;
    *(uint8_t*)0x7fff001fef29 = 0xff;
    *(uint64_t*)0x7fff001fef28 = v9743;

    // 0x140ebfadc: movdqu xmmword ptr [rax + r8], xmm0
    *(uint8_t*)0x7fff001feecf = 0xff;
    *(uint8_t*)0x7fff001feece = 0xff;
    *(uint8_t*)0x7fff001feecd = 0xff;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0xff;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xff;
    *(uint128_t*)0x7fff001feec0 = 0xffffffffffffffffb4721b40e4b044da;

    // 0x140ebfb3f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef8f = 0xb4;
    *(uint8_t*)0x7fff001fef8e = 0x72;
    *(uint8_t*)0x7fff001fef8d = 0x1b;
    *(uint8_t*)0x7fff001fef8c = 0x40;
    *(uint8_t*)0x7fff001fef8b = 0xe4;
    *(uint8_t*)0x7fff001fef8a = 0xb0;
    *(uint8_t*)0x7fff001fef89 = 0x44;
    *(uint64_t*)0x7fff001fef88 = v9879;

    // 0x140ebfc2a: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fef67 = 0x63;
    *(uint8_t*)0x7fff001fef66 = 0x43;
    *(uint8_t*)0x7fff001fef65 = 0x9b;
    *(uint8_t*)0x7fff001fef64 = 0x22;
    *(uint8_t*)0x7fff001fef63 = 0xa1;
    *(uint8_t*)0x7fff001fef62 = 0x63;
    *(uint8_t*)0x7fff001fef61 = 0x1d;
    *(uint64_t*)0x7fff001fef60 = v10142;

    // 0x140ebfc4e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fef57 = 0xb4;
    *(uint8_t*)0x7fff001fef56 = 0x72;
    *(uint8_t*)0x7fff001fef55 = 0x1b;
    *(uint8_t*)0x7fff001fef54 = 0x40;
    *(uint8_t*)0x7fff001fef53 = 0xe4;
    *(uint8_t*)0x7fff001fef52 = 0xb0;
    *(uint8_t*)0x7fff001fef51 = 0x44;
    *(uint64_t*)0x7fff001fef50 = v10014;

    // 0x140ebfcb4: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fef6f = 0xb4;
    *(uint8_t*)0x7fff001fef6e = 0x72;
    *(uint8_t*)0x7fff001fef6d = 0x1b;
    *(uint8_t*)0x7fff001fef6c = 0x40;
    *(uint8_t*)0x7fff001fef6b = 0xe4;
    *(uint8_t*)0x7fff001fef6a = 0xb0;
    *(uint8_t*)0x7fff001fef69 = 0x44;
    *(uint64_t*)0x7fff001fef68 = v10304;

    // 0x140ebfd6c: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fef5f = 0xc0;
    *(uint8_t*)0x7fff001fef5e = 0xd4;
    *(uint8_t*)0x7fff001fef5d = 0x12;
    *(uint8_t*)0x7fff001fef5c = 0xfd;
    *(uint8_t*)0x7fff001fef5b = 0xa0;
    *(uint8_t*)0x7fff001fef5a = 0xf3;
    *(uint8_t*)0x7fff001fef59 = 0x9e;
    *(uint64_t*)0x7fff001fef58 = v10521;

    // 0x140ebfdbf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x74762c5a6dcf959c;

    // 0x140ebfdcf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v10635;

    // 0x140ebfe42: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fef77 = 0xfd;
    *(uint8_t*)0x7fff001fef76 = 0x75;
    *(uint8_t*)0x7fff001fef75 = 0xb5;
    *(uint8_t*)0x7fff001fef74 = 0x9e;
    *(uint8_t*)0x7fff001fef73 = 0x88;
    *(uint8_t*)0x7fff001fef72 = 0x8a;
    *(uint8_t*)0x7fff001fef71 = 0xdc;
    *(uint64_t*)0x7fff001fef70 = v10768;

    // 0x140ebfe88: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fef7f = 0x4f;
    *(uint8_t*)0x7fff001fef7e = 0x7a;
    *(uint8_t*)0x7fff001fef7d = 0xa1;
    *(uint8_t*)0x7fff001fef7c = 0xc9;
    *(uint8_t*)0x7fff001fef7b = 0xb0;
    *(uint8_t*)0x7fff001fef7a = 0x4e;
    *(uint8_t*)0x7fff001fef79 = 0x5b;
    *(uint64_t*)0x7fff001fef78 = v10848;

    // 0x140ebfece: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fef87 = 0x55;
    *(uint8_t*)0x7fff001fef86 = 0xa4;
    *(uint8_t*)0x7fff001fef85 = 0xf;
    *(uint8_t*)0x7fff001fef84 = 0xf9;
    *(uint8_t*)0x7fff001fef83 = 0x95;
    *(uint8_t*)0x7fff001fef82 = 0x9a;
    *(uint8_t*)0x7fff001fef81 = 0x57;
    *(uint64_t*)0x7fff001fef80 = v10928;

    // 0x140ebfedf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff050 = v10954;

    // 0x140ebff0b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001ff048 = v11006;

    // 0x140ec005e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v11406;

    // 0x140ec009d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v11481;

    // 0x140ec0101: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001ff008 = v11158;

    // 0x140ec0118: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001ff040 = v11649;

    // 0x140ec0194: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v11810;

    // 0x140ec01a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x65ad20cefe5aefc5;

    // 0x140ec01b0: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001ff05e = 0x0;

    // 0x140ec01ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6fdcc2ee316865d;

    // 0x140ec01f4: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001ff05d = 0x0;

    // 0x140ec0231: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc5606151d461bd68;

    // 0x140ec0238: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001ff05f = 0x0;

    // 0x140ec02b6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001ff007 = 0x6d;
    *(uint8_t*)0x7fff001ff006 = 0xc2;
    *(uint8_t*)0x7fff001ff005 = 0x13;
    *(uint8_t*)0x7fff001ff004 = 0x47;
    *(uint8_t*)0x7fff001ff003 = 0x69;
    *(uint8_t*)0x7fff001ff002 = 0x99;
    *(uint8_t*)0x7fff001ff001 = 0x68;
    *(uint64_t*)0x7fff001ff000 = v12172;

    // 0x140ec02c2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v12193;

    // 0x140ec0348: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v12361;

    // 0x140ec0363: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v12415;

    // 0x140ec037e: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12170;

    // 0x140ec038c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001ff00f = t409;
    *(uint8_t*)0x7fff001ff00e = t410;
    *(uint8_t*)0x7fff001ff00d = t411;
    *(uint8_t*)0x7fff001ff00c = t412;
    *(uint8_t*)0x7fff001ff00b = t413;
    *(uint8_t*)0x7fff001ff00a = t414;
    *(uint8_t*)0x7fff001ff009 = t415;
    *(uint64_t*)0x7fff001ff008 = v12478;

    // 0x140ec03b1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12249;

    // 0x140ec03d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v12578;

    // 0x140ec03fd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001feff7 = t416;
    *(uint8_t*)0x7fff001feff6 = t417;
    *(uint8_t*)0x7fff001feff5 = t418;
    *(uint8_t*)0x7fff001feff4 = t419;
    *(uint8_t*)0x7fff001feff3 = t420;
    *(uint8_t*)0x7fff001feff2 = t421;
    *(uint8_t*)0x7fff001feff1 = t422;
    *(uint64_t*)0x7fff001feff0 = v12646;

    // 0x140ec042f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fefd7 = t423;
    *(uint8_t*)0x7fff001fefd6 = t424;
    *(uint8_t*)0x7fff001fefd5 = t425;
    *(uint8_t*)0x7fff001fefd4 = t426;
    *(uint8_t*)0x7fff001fefd3 = t427;
    *(uint8_t*)0x7fff001fefd2 = t428;
    *(uint8_t*)0x7fff001fefd1 = t429;
    *(uint64_t*)0x7fff001fefd0 = v12699;

    // 0x140ec0436: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fefff = 0xa2;
    *(uint8_t*)0x7fff001feffe = 0x42;
    *(uint8_t*)0x7fff001feffd = 0x42;
    *(uint8_t*)0x7fff001feffc = 0x41;
    *(uint8_t*)0x7fff001feffb = 0xd;
    *(uint8_t*)0x7fff001feffa = 0xec;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = v12690;

    // 0x140ec046f: or ebx, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x140ec0472: cmp rsi, rdi
    *(bytes<0>*)<sym> = t431;

    // 0x140ec0475: adc edx, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x140ec047b: cmp rsi, rax
    *(bytes<0>*)<sym> = t433;

    // 0x140ec047e: sbb edx, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x140ec048a: or eax, r9d
    *(bytes<0>*)<sym> = t435;

    // 0x140ec048d: lea r14d, [r12 + r9]
    *(bytes<0>*)<sym> = t436;

    // 0x140ec0497: sub r14d, eax
    *(bytes<0>*)<sym> = t437;

    // 0x140ec04a3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fefa7 = t438;
    *(uint8_t*)0x7fff001fefa6 = t439;
    *(uint8_t*)0x7fff001fefa5 = t440;
    *(uint8_t*)0x7fff001fefa4 = t441;
    *(uint8_t*)0x7fff001fefa3 = t442;
    *(uint8_t*)0x7fff001fefa2 = t443;
    *(uint8_t*)0x7fff001fefa1 = t444;
    *(uint64_t*)0x7fff001fefa0 = v12875;

    // 0x140ec04bc: and edi, esi
    *(bytes<0>*)<sym> = t445;

    // 0x140ec04be: and r14d, esi
    *(bytes<0>*)<sym> = t446;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t447;

    // 0x140ec04d9: or r9d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x140ec04df: cmp ebx, edi
    *(bytes<0>*)<sym> = t449;

    // 0x140ec04e7: cmp r14d, edi
    *(bytes<0>*)<sym> = t450;

    // 0x140ec04ed: add r10d, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x140ec04f3: and edi, esi
    *(bytes<0>*)<sym> = t452;

    // 0x140ec04f5: sub r10d, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x140ec04f8: sub r10d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x140ec04fb: and esi, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x140ec0509: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fefdf = t456;
    *(uint8_t*)0x7fff001fefde = t457;
    *(uint8_t*)0x7fff001fefdd = t458;
    *(uint8_t*)0x7fff001fefdc = t459;
    *(uint8_t*)0x7fff001fefdb = t460;
    *(uint8_t*)0x7fff001fefda = t461;
    *(uint8_t*)0x7fff001fefd9 = t462;
    *(uint64_t*)0x7fff001fefd8 = v13064;

    // 0x140ec0517: or r10d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x140ec051c: cmp r11d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x140ec0522: add eax, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x140ec0528: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t466;

    // 0x140ec0531: and r11d, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x140ec0534: or r11d, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x140ec0539: cmp esi, edi
    *(bytes<0>*)<sym> = t469;

    // 0x140ec0556: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001feec7 = 0xb4;
    *(uint8_t*)0x7fff001feec6 = 0x72;
    *(uint8_t*)0x7fff001feec5 = 0x1b;
    *(uint8_t*)0x7fff001feec4 = 0x40;
    *(uint8_t*)0x7fff001feec3 = 0xe4;
    *(uint8_t*)0x7fff001feec2 = 0xb0;
    *(uint8_t*)0x7fff001feec1 = 0x44;
    *(uint64_t*)0x7fff001feec0 = v13178;

    // 0x140ec055a: add r9d, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x140ec055d: neg r9d
    *(bytes<0>*)<sym> = t471;

    // 0x140ec0562: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t472;

    // 0x140ec056c: and ecx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x140ec056e: or ecx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x140ec0570: add ecx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t476;

    // 0x140ec057a: add r12d, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x140ec057d: sub r12d, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x140ec06f4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001ff07f = 0x6d;
    *(uint8_t*)0x7fff001ff07e = 0xc2;
    *(uint8_t*)0x7fff001ff07d = 0x13;
    *(uint8_t*)0x7fff001ff07c = 0x47;
    *(uint8_t*)0x7fff001ff07b = 0x69;
    *(uint8_t*)0x7fff001ff07a = 0x99;
    *(uint8_t*)0x7fff001ff079 = 0x68;
    *(uint64_t*)0x7fff001ff078 = v13706;

    // 0x140ec06fc: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001ff087 = t479;
    *(uint8_t*)0x7fff001ff086 = t480;
    *(uint8_t*)0x7fff001ff085 = t481;
    *(uint8_t*)0x7fff001ff084 = t482;
    *(uint8_t*)0x7fff001ff083 = t483;
    *(uint8_t*)0x7fff001ff082 = t484;
    *(uint8_t*)0x7fff001ff081 = t485;
    *(uint64_t*)0x7fff001ff080 = v13719;

    // 0x140ec0705: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001ff0af = t486;
    *(uint8_t*)0x7fff001ff0ae = t487;
    *(uint8_t*)0x7fff001ff0ad = t488;
    *(uint8_t*)0x7fff001ff0ac = t489;
    *(uint8_t*)0x7fff001ff0ab = t490;
    *(uint8_t*)0x7fff001ff0aa = t491;
    *(uint8_t*)0x7fff001ff0a9 = t492;
    *(uint64_t*)0x7fff001ff0a8 = v13732;

    // 0x140ec070a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001ff167 = t493;
    *(uint8_t*)0x7fff001ff166 = t494;
    *(uint8_t*)0x7fff001ff165 = t495;
    *(uint8_t*)0x7fff001ff164 = t496;
    *(uint8_t*)0x7fff001ff163 = t497;
    *(uint8_t*)0x7fff001ff162 = t498;
    *(uint8_t*)0x7fff001ff161 = t499;
    *(uint64_t*)0x7fff001ff160 = v13387;

    // 0x140ec0712: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v13456;

    // 0x140ec071a: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v13530;

    // 0x140ec0746: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v13615;

    // 0x140ec074e: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint64_t*)0x7fff001ff1e0 = v13819;

    // 0x140ec0756: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint64_t*)0x7fff001ff1d8 = v13811;

    // 0x140ec079e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001ff1ef = t500;
    *(uint8_t*)0x7fff001ff1ee = t501;
    *(uint8_t*)0x7fff001ff1ed = t502;
    *(uint8_t*)0x7fff001ff1ec = t503;
    *(uint8_t*)0x7fff001ff1eb = t504;
    *(uint8_t*)0x7fff001ff1ea = t505;
    *(uint8_t*)0x7fff001ff1e9 = t506;
    *(uint64_t*)0x7fff001ff1e8 = v13936;

    // 0x140ec07be: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff217 = 0xbd;
    *(uint8_t*)0x7fff001ff216 = 0x41;
    *(uint8_t*)0x7fff001ff215 = 0x83;
    *(uint8_t*)0x7fff001ff214 = 0x17;
    *(uint8_t*)0x7fff001ff213 = 0x3e;
    *(uint8_t*)0x7fff001ff212 = 0x53;
    *(uint8_t*)0x7fff001ff211 = 0x3;
    *(uint64_t*)0x7fff001ff210 = v13965;

    // 0x1403a7ef6: call 0x14038d18e
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x1;
    *(uint8_t*)0x7fff001ff073 = 0x40;
    *(uint8_t*)0x7fff001ff072 = 0x3a;
    *(uint8_t*)0x7fff001ff071 = 0x7e;
    *(uint64_t*)0x7fff001ff070 = 0x1403a7efb;
```
