# Devirtualized pseudocode — chain driver_14039dc57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039dc57` |
| seed | `0x7ce4516451a3f1c4` |
| insns_emulated | `2356` |
| expected_insns | `2295` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140467491` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2068 |
| raw mem_writes | 2390 |
| stmts after lifting | 4458 |
| constant-only writes before fold | 3018 |
| constant-only writes after fold  | 3018 |
| byte-stores coalesced | 241 |
| stmts killed by DCE | 1729 |
| CSE duplicate RHS avoided | 10 |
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
   rsp = 0x7fff001ff2b0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3080 + v3165)
    t2 = (v3082 + v3223)
    t3 = (v6271 - v6269)
    t4 = (v6291 - v6298)
    t5 = (v6308 + v6300)
    t6 = (v6322 - v6318)
    t7 = (v6365 - v6269)
    t8 = (v6367 - v6318)
    t9 = (v6318 + v6298)
   t10 = (v6383 - v6443)
   t11 = (v6439 - v6443)
   t12 = (v6391 + v6443)
   t13 = (v6938 * v6940)
   t14 = (v6940 - v6883)
   t15 = (v6883 + v6954)
   t16 = (v6960 - v6954)
   t17 = (v6942 - v6968)
   t18 = concat(extract<63:8>(v7020), 0x1)
   t19 = concat(extract<63:8>(v6495), 0x0)
   t20 = (v7293 + v7291)
   t21 = (v7325 - v7321)
   t22 = (v7327 + v7291)
   t23 = (v7295 - v7321)
   t24 = (v7367 - v7363)
   t25 = (v7321 + v7355)
   t26 = (v7383 + v7363)
   t27 = (v7621 - v7614)
   t28 = (v7635 - v7631)
   t29 = (v7651 + v7643)
   t30 = (v7614 + v7631)
   t31 = (v7897 + v7895)
   t32 = (v7938 - v7934)
   t33 = -(v7993)
   t34 = (v6357 - v7993)
   t35 = (v8009 - v8005)
   t36 = (v7993 + v8029)
   t37 = -(v8029)
   t38 = (v8206 * v8208)
   t39 = (v8208 - v8179)
   t40 = (v8214 - v8272)
   t41 = (v8300 - v8288)
   t42 = (v8316 + v8308)
   t43 = (v8210 - v8250)
   t44 = (v8326 - v8268)
   t45 = (v8334 + v8288)
   t46 = (v8342 - v8288)
   t47 = zext<?>(v8796)
   t48 = zext<?>(v8857)
   t49 = zext<?>(v9008)
   t50 = zext<?>(v9069)
   t51 = zext<?>(v9250)
   t52 = zext<?>(v9401)
   t53 = zext<?>(v9492)
   t54 = (v11680 ^ v11676)
   t55 = (v11682 * v11676)
   t56 = (v11693 >> 0x3c)
   t57 = (v11719 >> 0x4)
   t58 = zext<?>(v11730)
   t59 = (v11723 >> (zext<64>(extract<7:0>(v11695)) & 0x3f))
   t60 = (v11733 ^ v11689)
   t61 = (v11749 ^ v11747)
   t62 = (v11751 * v11747)
   t63 = (v11762 >> 0x3c)
   t64 = (v11771 >> 0x4)
   t65 = zext<?>(v11782)
   t66 = (v11775 >> (zext<64>(extract<7:0>(v11764)) & 0x3f))
   t67 = (v11740 * v11676)
   t68 = (v11798 ^ v11796)
   t69 = (v11800 * v11796)
   t70 = (v11811 >> 0x3c)
   t71 = (v11820 >> 0x4)
   t72 = zext<?>(v11831)
   t73 = (v11824 >> (zext<64>(extract<7:0>(v11813)) & 0x3f))
   t74 = (v11785 ^ v11758)
   t75 = (v11841 * v11747)
   t76 = (v11834 ^ v11807)
   t77 = (v11854 * v11796)
   t78 = (v11861 ^ v11792)
   t79 = (v11874 ^ v11872)
   t80 = (v11889 * v11872)
   t81 = (v11900 >> 0x3c)
   t82 = (v11909 >> 0x4)
   t83 = zext<?>(v11920)
   t84 = (v11913 >> (zext<64>(extract<7:0>(v11902)) & 0x3f))
   t85 = (v11930 ^ v11865)
   t86 = (v11923 ^ v11896)
   t87 = (v11939 * v11872)
   t88 = (v11946 ^ v11792)
   t89 = (v11957 ^ v11950)
   t90 = (v11966 ^ v11792)
   t91 = (v11986 + v11968)
   t92 = (v11959 | v11932)
   t93 = concat(0x0, ((v12008 == 1) ? 0x1 : 0x0))
   t94 = (v12014 ^ v12012)
   t95 = (v12016 * v12012)
   t96 = (v12027 >> 0x3c)
   t97 = (v12036 >> 0x4)
   t98 = zext<?>(v12047)
   t99 = (v12040 >> (zext<64>(extract<7:0>(v12029)) & 0x3f))
  t100 = (v12050 ^ v12023)
  t101 = (v12078 * v12012)
  t102 = (v12085 ^ v11792)
  t103 = concat(0x0, ((v12104 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v12110)
  t105 = (v11988 * v12111)
  t106 = (v12155 - v12129)
  t107 = (v12165 + v12129)
  t108 = (v12290 - v12282)
  t109 = (v12300 + v12292)
  t110 = (v12395 - v12358)
  t111 = (v12422 - v12358)
  t112 = (v12424 - v12407)
  t113 = (v12440 + v12432)
  t114 = (v12456 + v12358)
  t115 = (v12466 - v12458)
  t116 = (v12535 - v12358)
  t117 = (v12542 - v12407)
  t118 = (v12558 - v12520)
  t119 = (v12574 + v12566)
  t120 = (v12458 + v11486)
  t121 = (v12588 + v12520)
  t122 = (v12604 + v12596)
  t123 = (v11499 - v12637)
  t124 = (v12644 + v12652)
  t125 = (v12662 * v12654)
  t126 = -(v12664)
  t127 = (v12670 - v12637)
  t128 = (v12678 + v12652)
  t129 = (v12654 - v12694)
  t130 = (v12698 - v12664)
  t131 = (v12664 + v12637)
  t132 = (v12714 + v12694)
  t133 = (v12730 + v12722)
  t134 = (v12732 + v12772)
  t135 = concat(extract<63:8>(v13500), 0x0)
  t136 = (v13550 | v13552)
  t137 = (v13561 * v13563)
  t138 = (v13569 * v13563)
  t139 = (v13563 - v13541)
  t140 = (v13554 * v13575)
  t141 = (v13541 + v13583)
  t142 = (v13565 - v13587)
  t143 = (v13575 - v13607)
  t144 = (v13571 - v13587)
  t145 = (v13631 + v13649)
  t146 = (v13639 - v13649)
  t147 = (v13615 - v13649)
  t148 = (v13701 + v13683)
  t149 = (v13751 + v13743)
  t150 = (v13761 * v13753)
  t151 = (v13771 - v13763)
  t152 = (v13753 - v13763)
  t153 = (v13791 - v13787)
  t154 = (v13763 + v13813)
  t155 = (v13821 + v13787)
  t156 = (v13829 + v13807)
  t157 = -(v13975)
  t158 = (v13987 + v13975)
  t159 = concat(extract<63:8>(v13975), 0x0)
  t160 = (v14263 * v14265)
  t161 = (v14271 * v14265)
  t162 = (v14265 - v13733)
  t163 = (v14277 + v14293)
  t164 = (v14295 * v13548)
  t165 = (v14285 - v14297)
  t166 = (v14309 + v14301)
  t167 = (v14267 + v13743)
  t168 = (v14325 - v14297)
  t169 = (v14333 - v14321)
  t170 = (v14297 + v14321)
  t171 = (v14277 - v14355)
  t172 = (v14365 + v14293)
  t173 = (v14273 + v13743)
  t174 = (v14381 - v14297)
  t175 = (v14389 - v14321)
  t176 = (v13813 + v14355)
  t177 = (v14413 - v14433)
  t178 = (v14373 - v14433)
  t179 = (v14421 + v14433)
  t180 = (v14475 + v14483)
  t181 = (v14508 - v14506)
  t182 = (v14518 + v14510)
  t183 = (v14540 - v14532)
  t184 = (v14556 - v14532)
  t185 = (v14558 - v14550)
  t186 = (v14576 + v14574)
  t187 = (v14532 + v11486)
  t188 = (v14586 + v14550)
  t189 = (v14602 + v14594)
  t190 = (v14635 * v13548)
  t191 = (v14641 * v13548)
  t192 = (v14647 + v14643)
  t193 = (v14643 - v14657)
  t194 = (v14669 + v14661)
  t195 = (v14691 + v14683)
  t196 = (v14683 - v14701)
  t197 = (v14713 + v14705)
  t198 = (v14735 + v14727)
  t199 = (v14637 + v9633)
  t200 = (v14749 + v14657)
  t201 = (v14765 + v14701)
  t202 = (v14781 + v14745)
  t203 = (v14797 + v14789)
  t204 = (v14799 + v12614)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2805)
  t290 = extract<55:48>(v2805)
  t291 = extract<47:40>(v2805)
  t292 = extract<39:32>(v2805)
  t293 = extract<31:24>(v2805)
  t294 = extract<23:16>(v2805)
  t295 = extract<15:8>(v2805)
  t296 = extract<63:56>(v2818)
  t297 = extract<55:48>(v2818)
  t298 = extract<47:40>(v2818)
  t299 = extract<39:32>(v2818)
  t300 = extract<31:24>(v2818)
  t301 = extract<23:16>(v2818)
  t302 = extract<15:8>(v2818)
  t303 = extract<63:56>(v2961)
  t304 = extract<55:48>(v2961)
  t305 = extract<47:40>(v2961)
  t306 = extract<39:32>(v2961)
  t307 = extract<31:24>(v2961)
  t308 = extract<23:16>(v2961)
  t309 = extract<15:8>(v2961)
  t310 = extract<63:56>(v3002)
  t311 = extract<55:48>(v3002)
  t312 = extract<47:40>(v3002)
  t313 = extract<39:32>(v3002)
  t314 = extract<31:24>(v3002)
  t315 = extract<23:16>(v3002)
  t316 = extract<15:8>(v3002)
  t317 = extract<63:56>(v3028)
  t318 = extract<55:48>(v3028)
  t319 = extract<47:40>(v3028)
  t320 = extract<39:32>(v3028)
  t321 = extract<31:24>(v3028)
  t322 = extract<23:16>(v3028)
  t323 = extract<15:8>(v3028)
  t324 = extract<63:56>(v3041)
  t325 = extract<55:48>(v3041)
  t326 = extract<47:40>(v3041)
  t327 = extract<39:32>(v3041)
  t328 = extract<31:24>(v3041)
  t329 = extract<23:16>(v3041)
  t330 = extract<15:8>(v3041)
  t331 = extract<63:56>(v3054)
  t332 = extract<55:48>(v3054)
  t333 = extract<47:40>(v3054)
  t334 = extract<39:32>(v3054)
  t335 = extract<31:24>(v3054)
  t336 = extract<23:16>(v3054)
  t337 = extract<15:8>(v3054)
  t338 = extract<63:56>(v3067)
  t339 = extract<55:48>(v3067)
  t340 = extract<47:40>(v3067)
  t341 = extract<39:32>(v3067)
  t342 = extract<31:24>(v3067)
  t343 = extract<23:16>(v3067)
  t344 = extract<15:8>(v3067)
  t345 = extract<63:56>(v3184)
  t346 = extract<55:48>(v3184)
  t347 = extract<47:40>(v3184)
  t348 = extract<39:32>(v3184)
  t349 = extract<31:24>(v3184)
  t350 = extract<23:16>(v3184)
  t351 = extract<15:8>(v3184)
  t352 = extract<63:56>(v3242)
  t353 = extract<55:48>(v3242)
  t354 = extract<47:40>(v3242)
  t355 = extract<39:32>(v3242)
  t356 = extract<31:24>(v3242)
  t357 = extract<23:16>(v3242)
  t358 = extract<15:8>(v3242)
  t359 = extract<63:56>(v6495)
  t360 = extract<55:48>(v6495)
  t361 = extract<47:40>(v6495)
  t362 = extract<39:32>(v6495)
  t363 = extract<31:24>(v6495)
  t364 = extract<23:16>(v6495)
  t365 = extract<15:8>(v6495)
  t366 = extract<63:56>(v7020)
  t367 = extract<55:48>(v7020)
  t368 = extract<47:40>(v7020)
  t369 = extract<39:32>(v7020)
  t370 = extract<31:24>(v7020)
  t371 = extract<23:16>(v7020)
  t372 = extract<15:8>(v7020)
  t373 = extract<63:56>(v7403)
  t374 = extract<55:48>(v7403)
  t375 = extract<47:40>(v7403)
  t376 = extract<39:32>(v7403)
  t377 = extract<31:24>(v7403)
  t378 = extract<23:16>(v7403)
  t379 = extract<15:8>(v7403)
  t380 = extract<63:56>(v7707)
  t381 = extract<55:48>(v7707)
  t382 = extract<47:40>(v7707)
  t383 = extract<39:32>(v7707)
  t384 = extract<31:24>(v7707)
  t385 = extract<23:16>(v7707)
  t386 = extract<15:8>(v7707)
  t387 = extract<63:56>(v8057)
  t388 = extract<55:48>(v8057)
  t389 = extract<47:40>(v8057)
  t390 = extract<39:32>(v8057)
  t391 = extract<31:24>(v8057)
  t392 = extract<23:16>(v8057)
  t393 = extract<15:8>(v8057)
  t394 = extract<63:56>(v8390)
  t395 = extract<55:48>(v8390)
  t396 = extract<47:40>(v8390)
  t397 = extract<39:32>(v8390)
  t398 = extract<31:24>(v8390)
  t399 = extract<23:16>(v8390)
  t400 = extract<15:8>(v8390)
  t401 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8399, v8400, v8401, v8402, v8403, v8404, v8405, v8406)
  t402 = concat(v8101, v8102, v8103, v8104, v8105, v8106, v8107, v8108, v8066, v8067, v8068, v8069, v8070, v8071, v8072, v8073)
  t403 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t404 = concat(v7716, v7717, v7718, v7719, v7720, v7721, v7722, v7723, v7546, v7547, v7548, v7549, v7550, v7551, v7552, v7553)
  t405 = concat(v7524, v7525, v7526, v7527, v7528, v7529, v7530, v7531, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t406 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7174, v7175, v7176, v7177, v7178, v7179, v7180, v7181)
  t407 = concat(v7163, v7164, v7165, v7166, v7167, v7168, v7169, v7170, v7152, v7153, v7154, v7155, v7156, v7157, v7158, v7159)
  t408 = extract<63:56>(v8706)
  t409 = extract<55:48>(v8706)
  t410 = extract<47:40>(v8706)
  t411 = extract<39:32>(v8706)
  t412 = extract<31:24>(v8706)
  t413 = extract<23:16>(v8706)
  t414 = extract<15:8>(v8706)
  t415 = extract<63:56>(v11501)
  t416 = extract<55:48>(v11501)
  t417 = extract<47:40>(v11501)
  t418 = extract<39:32>(v11501)
  t419 = extract<31:24>(v11501)
  t420 = extract<23:16>(v11501)
  t421 = extract<15:8>(v11501)
  t422 = extract<63:56>(v11516)
  t423 = extract<55:48>(v11516)
  t424 = extract<47:40>(v11516)
  t425 = extract<39:32>(v11516)
  t426 = extract<31:24>(v11516)
  t427 = extract<23:16>(v11516)
  t428 = extract<15:8>(v11516)
  t429 = extract<63:56>(v11555)
  t430 = extract<55:48>(v11555)
  t431 = extract<47:40>(v11555)
  t432 = extract<39:32>(v11555)
  t433 = extract<31:24>(v11555)
  t434 = extract<23:16>(v11555)
  t435 = extract<15:8>(v11555)
  t436 = extract<31:0>(v11695)
  t437 = extract<31:0>(v11764)
  t438 = extract<31:0>(v11813)
  t439 = extract<63:56>(v11678)
  t440 = extract<55:48>(v11678)
  t441 = extract<47:40>(v11678)
  t442 = extract<39:32>(v11678)
  t443 = extract<31:24>(v11678)
  t444 = extract<23:16>(v11678)
  t445 = extract<15:8>(v11678)
  t446 = extract<31:0>(v11902)
  t447 = extract<63:56>(v11968)
  t448 = extract<55:48>(v11968)
  t449 = extract<47:40>(v11968)
  t450 = extract<39:32>(v11968)
  t451 = extract<31:24>(v11968)
  t452 = extract<23:16>(v11968)
  t453 = extract<15:8>(v11968)
  t454 = extract<31:0>(v12029)
  t455 = (v12089 - v12096)
  t456 = (extract<31:0>(v12108) & extract<31:0>(v12010))
  t457 = extract<63:56>(v12111)
  t458 = extract<55:48>(v12111)
  t459 = extract<47:40>(v12111)
  t460 = extract<39:32>(v12111)
  t461 = extract<31:24>(v12110)
  t462 = extract<23:16>(v12110)
  t463 = extract<15:8>(v12110)
  t464 = extract<63:56>(v12614)
  t465 = extract<55:48>(v12614)
  t466 = extract<47:40>(v12614)
  t467 = extract<39:32>(v12614)
  t468 = extract<31:24>(v12614)
  t469 = extract<23:16>(v12614)
  t470 = extract<15:8>(v12614)
  t471 = extract<63:56>(v12776)
  t472 = extract<55:48>(v12776)
  t473 = extract<47:40>(v12776)
  t474 = extract<39:32>(v12776)
  t475 = extract<31:24>(v12776)
  t476 = extract<23:16>(v12776)
  t477 = extract<15:8>(v12776)
  t478 = extract<63:56>(v13487)
  t479 = extract<55:48>(v13487)
  t480 = extract<47:40>(v13487)
  t481 = extract<39:32>(v13487)
  t482 = extract<31:24>(v13487)
  t483 = extract<23:16>(v13487)
  t484 = extract<15:8>(v13487)
  t485 = extract<63:56>(v13500)
  t486 = extract<55:48>(v13500)
  t487 = extract<47:40>(v13500)
  t488 = extract<39:32>(v13500)
  t489 = extract<31:24>(v13500)
  t490 = extract<23:16>(v13500)
  t491 = extract<15:8>(v13500)
  t492 = extract<63:56>(v13705)
  t493 = extract<55:48>(v13705)
  t494 = extract<47:40>(v13705)
  t495 = extract<39:32>(v13705)
  t496 = extract<31:24>(v13705)
  t497 = extract<23:16>(v13705)
  t498 = extract<15:8>(v13705)
  t499 = extract<63:56>(v13837)
  t500 = extract<55:48>(v13837)
  t501 = extract<47:40>(v13837)
  t502 = extract<39:32>(v13837)
  t503 = extract<31:24>(v13837)
  t504 = extract<23:16>(v13837)
  t505 = extract<15:8>(v13837)
  t506 = extract<63:56>(v13991)
  t507 = extract<55:48>(v13991)
  t508 = extract<47:40>(v13991)
  t509 = extract<39:32>(v13991)
  t510 = extract<31:24>(v13991)
  t511 = extract<23:16>(v13991)
  t512 = extract<15:8>(v13991)
  t513 = extract<63:56>(v14487)
  t514 = extract<55:48>(v14487)
  t515 = extract<47:40>(v14487)
  t516 = extract<39:32>(v14487)
  t517 = extract<31:24>(v14487)
  t518 = extract<23:16>(v14487)
  t519 = extract<15:8>(v14487)
  t520 = extract<63:56>(v14616)
  t521 = extract<55:48>(v14616)
  t522 = extract<47:40>(v14616)
  t523 = extract<39:32>(v14616)
  t524 = extract<31:24>(v14616)
  t525 = extract<23:16>(v14616)
  t526 = extract<15:8>(v14616)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422fe8f2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ffa34d: mov rbp, rsp
    rbp = v2770;

    // 0x141ffa357: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ffa362: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ffa36b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ffa37d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141ffa385: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141ffa3be: mov rdi, rsi
    rdi = v2888;

    // 0x141ffa3cb: mov rdx, rax
    rdx = v2894;

    // 0x141ffa3de: imul rsi, rdi
    rsi = v2914;

    // 0x141ffa402: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141ffa40b: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ffa431: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141ffa440: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141ffa44c: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141ffa45b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141ffa46a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141ffa479: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141ffa488: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141ffa490: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141ffa4d0: mov rsi, r15
    rsi = v2844;

    // 0x141ffa4ea: mov r9, rsi
    r9 = v3135;

    // 0x141ffa4f7: add r10, r9
    r10 = t1;

    // 0x141ffa51f: add r8, rsi
    r8 = t2;

    // 0x141ffa529: mov r10, rdi
    r10 = v2890;

    // 0x141ffa530: imul rcx, rdi
    rcx = v3125;

    // 0x141ffa57c: imul r8, rdi
    r8 = v3340;

    // 0x141ffa598: mov r13, r9
    r13 = v3380;

    // 0x141ffa5c5: add rcx, r9
    rcx = v3427;

    // 0x141ffa5f2: imul r8, r10
    r8 = v3475;

    // 0x141ffa607: mov r14, rbx
    r14 = v2974;

    // 0x141ffa634: imul rbx, rdi
    rbx = v3529;

    // 0x141ffa669: add r8, r10
    r8 = v3621;

    // 0x141ffa687: mov rcx, rax
    rcx = v2894;

    // 0x141ffa6a8: add rdx, r8
    rdx = v3688;

    // 0x141ffa6c8: mov r8, rax
    r8 = v2894;

    // 0x141ffa6e2: add rdx, r9
    rdx = v3741;

    // 0x141ffa707: mov r8, rax
    r8 = v2894;

    // 0x141ffa721: add rdx, r9
    rdx = v3805;

    // 0x141ffa746: mov r8, rax
    r8 = v2894;

    // 0x141ffa760: add rdx, r9
    rdx = v3869;

    // 0x141ffa785: mov r8, rax
    r8 = v2894;

    // 0x141ffa79f: add rdx, r9
    rdx = v3933;

    // 0x141ffa7ac: mov r9, qword ptr [rbp - 0x90]
    r9 = v3165;

    // 0x141ffa7b3: add r9, qword ptr [r8 + rdx]
    r9 = v3951;

    // 0x141ffa7cb: mov rdx, rax
    rdx = v2894;

    // 0x141ffa7e5: add rsi, r8
    rsi = v4005;

    // 0x141ffa7f9: mov rdx, rax
    rdx = v2894;

    // 0x141ffa813: add rsi, r8
    rsi = v4065;

    // 0x141ffa82a: mov rdx, rax
    rdx = v2894;

    // 0x141ffa848: add rsi, r8
    rsi = v4125;

    // 0x141ffa876: add rsi, rdx
    rsi = v4194;

    // 0x141ffa88a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3015;

    // 0x141ffa88e: mov r10, rdi
    r10 = v4223;

    // 0x141ffa891: xor r10, r8
    r10 = v4221;

    // 0x141ffa898: mov rdx, r10
    rdx = v4234;

    // 0x141ffa8a6: mov r9, r10
    r9 = v4234;

    // 0x141ffa8c4: mov r10, rdi
    r10 = v4223;

    // 0x141ffa8c7: xor r10, r8
    r10 = v4295;

    // 0x141ffa8ce: mov rdx, r10
    rdx = v4306;

    // 0x141ffa8d5: mov rbx, r10
    rbx = v4306;

    // 0x141ffa903: mov rbx, rdi
    rbx = v4223;

    // 0x141ffa906: xor rbx, r10
    rbx = v4367;

    // 0x141ffa90d: mov rdx, rbx
    rdx = v4378;

    // 0x141ffa914: mov r14, rbx
    r14 = v4378;

    // 0x141ffa942: mov r14, rdi
    r14 = v4223;

    // 0x141ffa945: xor r14, rbx
    r14 = v4438;

    // 0x141ffa94c: mov rdx, r14
    rdx = v4449;

    // 0x141ffa953: mov r15, r14
    r15 = v4449;

    // 0x141ffa989: mov r14, rdi
    r14 = v4223;

    // 0x141ffa98c: xor r14, r10
    r14 = v4525;

    // 0x141ffa993: mov rdx, r14
    rdx = v4536;

    // 0x141ffa99a: mov r15, r14
    r15 = v4536;

    // 0x141ffa9a4: shr r15, cl
    r15 = v4553;

    // 0x141ffa9c3: mov rsi, rcx
    rsi = v4604;

    // 0x141ffa9d0: mov r10, rdi
    r10 = v4223;

    // 0x141ffa9d3: xor r10, r9
    r10 = v4608;

    // 0x141ffa9da: mov rdx, r10
    rdx = v4619;

    // 0x141ffa9e8: mov r14, r10
    r14 = v4619;

    // 0x141ffa9f2: shr r14, cl
    r14 = v4653;

    // 0x141ffaa0f: mov rbx, rdi
    rbx = v4223;

    // 0x141ffaa12: xor rbx, r10
    rbx = v4698;

    // 0x141ffaa19: mov rdx, rbx
    rdx = v4709;

    // 0x141ffaa20: mov r9, rbx
    r9 = v4709;

    // 0x141ffaa4e: mov r14, rdi
    r14 = v4223;

    // 0x141ffaa51: xor r14, rbx
    r14 = v4769;

    // 0x141ffaa58: mov rdx, r14
    rdx = v4780;

    // 0x141ffaa5f: mov r15, r14
    r15 = v4780;

    // 0x141ffaa87: mov r13, r11
    r13 = v2846;

    // 0x141ffaa96: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2890;

    // 0x141ffaaaa: sub rbx, r8
    rbx = v4881;

    // 0x141ffaab4: imul rbx, rdx
    rbx = v4891;

    // 0x141ffaac9: mov r11, rdi
    r11 = v4223;

    // 0x141ffaacc: mov r15, rdi
    r15 = v4223;

    // 0x141ffaacf: xor r15, r14
    r15 = v4912;

    // 0x141ffaad6: mov rdx, r15
    rdx = v4925;

    // 0x141ffaae4: mov r12, r15
    r12 = v4925;

    // 0x141ffab19: mov rsi, rdx
    rsi = v5010;

    // 0x141ffab2a: mov r10, r11
    r10 = v4914;

    // 0x141ffab2d: xor r10, rdi
    r10 = v5030;

    // 0x141ffab34: mov rdx, r10
    rdx = v5041;

    // 0x141ffab3b: mov r14, r10
    r14 = v5041;

    // 0x141ffab45: shr r14, cl
    r14 = v5058;

    // 0x141ffab52: add rbx, r8
    rbx = v4899;

    // 0x141ffab69: add rax, rbx
    rax = v5092;

    // 0x141ffab6c: mov r10, rax
    r10 = v5122;

    // 0x141ffab79: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3823;

    // 0x141ffab80: mov r9, r11
    r9 = v5134;

    // 0x141ffab83: xor r9, rdi
    r9 = v5132;

    // 0x141ffab8a: mov rdx, r9
    rdx = v5145;

    // 0x141ffab98: mov r8, r9
    r8 = v5145;

    // 0x141ffabb6: mov r9, r11
    r9 = v5134;

    // 0x141ffabb9: xor r9, rdi
    r9 = v5206;

    // 0x141ffabc0: mov rdx, r9
    rdx = v5217;

    // 0x141ffabc7: mov rbx, r9
    rbx = v5217;

    // 0x141ffabf5: mov rbx, r11
    rbx = v5134;

    // 0x141ffabf8: xor rbx, rdi
    rbx = v5277;

    // 0x141ffabff: mov rdx, rbx
    rdx = v5288;

    // 0x141ffac06: mov r14, rbx
    r14 = v5288;

    // 0x141ffac2d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3311;

    // 0x141ffac4c: imul rdi, rcx
    rdi = v5372;

    // 0x141ffac67: mov r14, r11
    r14 = v5134;

    // 0x141ffac6a: mov r12, r11
    r12 = v5134;

    // 0x141ffac6d: xor r14, r9
    r14 = v5417;

    // 0x141ffac74: mov rdx, r14
    rdx = v5430;

    // 0x141ffac7b: mov r15, r14
    r15 = v5430;

    // 0x141ffac85: shr r15, cl
    r15 = v5447;

    // 0x141ffacae: mov r11, rcx
    r11 = v5515;

    // 0x141ffacbb: mov r9, r12
    r9 = v5421;

    // 0x141ffacbe: xor r9, rsi
    r9 = v5519;

    // 0x141ffacc5: mov rdx, r9
    rdx = v5530;

    // 0x141ffaccc: mov r14, r9
    r14 = v5530;

    // 0x141ffacf7: mov rsi, r14
    rsi = v5594;

    // 0x141ffacfd: mov r10, rdi
    r10 = v5393;

    // 0x141ffad20: mov r14, r15
    r14 = v5645;

    // 0x141ffad23: xor r14, rbx
    r14 = v5649;

    // 0x141ffad2a: mov rax, r14
    rax = v5660;

    // 0x141ffad31: mov rdi, r13
    rdi = v4844;

    // 0x141ffad40: mov r8, r14
    r8 = v5660;

    // 0x141ffad64: mov r12, r15
    r12 = v5645;

    // 0x141ffad67: xor r12, rsi
    r12 = v5733;

    // 0x141ffad6e: mov rax, r12
    rax = v5744;

    // 0x141ffad75: mov r13, r12
    r13 = v5744;

    // 0x141ffad94: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3382;

    // 0x141ffada1: lea r14, [r10 + r9]
    r14 = v5622;

    // 0x141ffade3: mov rbx, r15
    rbx = v5645;

    // 0x141ffade6: xor rbx, rsi
    rbx = v5874;

    // 0x141ffaded: mov rax, rbx
    rax = v5885;

    // 0x141ffadf4: mov r13, rbx
    r13 = v5885;

    // 0x141ffae1d: mov rax, rcx
    rax = v5953;

    // 0x141ffae31: mov r13, r15
    r13 = v5645;

    // 0x141ffae3b: xor r13, rdi
    r13 = v5968;

    // 0x141ffae42: mov rsi, r13
    rsi = v5990;

    // 0x141ffae49: mov rbx, r13
    rbx = v5990;

    // 0x141ffae8a: xor r15, rax
    r15 = v6083;

    // 0x141ffae91: mov rsi, r15
    rsi = v6092;

    // 0x141ffae98: mov r11, r15
    r11 = v6092;

    // 0x141ffaeb6: mov rax, r11
    rax = v6136;

    // 0x141ffaec1: sub rax, r9
    rax = v6164;

    // 0x141ffaec4: sub rax, r12
    rax = v6172;

    // 0x141ffaedb: add r14, r12
    r14 = v6198;

    // 0x141ffaef5: mov r10, rdx
    r10 = v6226;

    // 0x141ffaefc: add rax, rcx
    rax = v6216;

    // 0x141ffaf03: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3054;

    // 0x141ffaf0a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x141ffaf0e: sub rdi, r9
    rdi = t3;

    // 0x141ffaf11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4669;

    // 0x141ffaf26: mov r8, qword ptr [rbp - 0x70]
    r8 = v4844;

    // 0x141ffaf2d: lea rax, [r9 + rcx]
    rax = v6269;

    // 0x141ffaf31: sub rsi, rax
    rsi = t4;

    // 0x141ffaf3e: add rdx, rsi
    rdx = t5;

    // 0x141ffaf41: imul rdx, qword ptr [rbp - 0x80]
    rdx = v6310;

    // 0x141ffaf46: sub rdi, rcx
    rdi = v6273;

    // 0x141ffaf49: sub rdi, rdx
    rdi = t6;

    // 0x141ffaf6a: mov rsi, r11
    rsi = v6357;

    // 0x141ffaf6d: sub rsi, r9
    rsi = t7;

    // 0x141ffaf70: sub rsi, rdx
    rsi = t8;

    // 0x141ffaf73: sub rsi, rcx
    rsi = v6375;

    // 0x141ffaf76: add rdx, rax
    rdx = t9;

    // 0x141ffaf79: mov rax, qword ptr [rbp - 0x38]
    rax = v5380;

    // 0x141ffaf7d: or rax, qword ptr [rbp - 0xa0]
    rax = v6399;

    // 0x141ffaf88: mov r8, rax
    r8 = v6401;

    // 0x141ffaf8b: or r8, qword ptr [rbp - 0x10]
    r8 = v6419;

    // 0x141ffaf93: mov rcx, rdi
    rcx = v6330;

    // 0x141ffaf96: mov rax, rdi
    rax = v6330;

    // 0x141ffaf99: imul rax, r8
    rax = v6441;

    // 0x141ffaf9d: sub rsi, rax
    rsi = t10;

    // 0x141ffafa0: sub rcx, rax
    rcx = t11;

    // 0x141ffafa3: add rdx, rax
    rdx = t12;

    // 0x141ffafab: sub rcx, rsi
    rcx = v6455;

    // 0x141ffafae: add rdx, rsi
    rdx = v6463;

    // 0x141ffafb5: add rdx, rcx
    rdx = v6483;

    // 0x141ffafbd: mov r15, qword ptr [rbp - 0x40]
    r15 = v3015;

    // 0x141ffafc1: mov r8, r15
    r8 = v6505;

    // 0x141ffafc7: mov rax, r15
    rax = v6505;

    // 0x141ffafd8: mov r13, r9
    r13 = v6532;

    // 0x141ffafe6: add r13, r12
    r13 = v6545;

    // 0x141ffaff0: mov rsi, rcx
    rsi = v6557;

    // 0x141ffaff7: add rsi, r13
    rsi = v6549;

    // 0x141ffb014: mov rbx, rsi
    rbx = v6570;

    // 0x141ffb01a: add rbx, rbx
    rbx = v6598;

    // 0x141ffb01d: add rsi, r10
    rsi = v6594;

    // 0x141ffb020: mov r14, rsi
    r14 = v6613;

    // 0x141ffb023: sub rsi, rbx
    rsi = v6613;

    // 0x141ffb06a: mov r8, rdi
    r8 = v6587;

    // 0x141ffb0a4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4013;

    // 0x141ffb0b6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4073;

    // 0x141ffb0cf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4144;

    // 0x141ffb11b: mov r13, qword ptr [rbp - 0x30]
    r13 = v6421;

    // 0x141ffb11f: or r13, r10
    r13 = v6929;

    // 0x141ffb12c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x141ffb130: imul rax, rbx
    rax = t13;

    // 0x141ffb134: sub rbx, r8
    rbx = t14;

    // 0x141ffb137: imul rbx, r13
    rbx = v6946;

    // 0x141ffb13b: mov r15, rsi
    r15 = v6901;

    // 0x141ffb141: add r8, rbx
    r8 = t15;

    // 0x141ffb144: sub r15, rbx
    r15 = t16;

    // 0x141ffb147: mov r9, qword ptr [rbp - 0x20]
    r9 = v5834;

    // 0x141ffb14f: sub rax, r8
    rax = t17;

    // 0x141ffb152: add r8, r15
    r8 = v6968;

    // 0x141ffb155: sub rax, r15
    rax = v6990;

    // 0x141ffb158: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6226;

    // 0x141ffb160: add rax, r8
    rax = v6998;

    // 0x141ffb163: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2831;

    // 0x141ffb16a: mov r15, qword ptr [rbp - 0x38]
    r15 = v6401;

    // 0x141ffb16e: imul r14, r15
    r14 = v7030;

    // 0x141ffb178: mov r8, r9
    r8 = v6984;

    // 0x141ffb17f: add rsi, r14
    rsi = v7040;

    // 0x141ffb18c: add rsi, rdi
    rsi = v7074;

    // 0x141ffb18f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2961;

    // 0x141ffb193: sub rdi, rcx
    rdi = v7102;

    // 0x141ffb196: mov r9, rbx
    r9 = v7014;

    // 0x141ffb199: or r9, r8
    r9 = v7060;

    // 0x141ffb19c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5497;

    // 0x141ffb1b4: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4202;

    // 0x141ffb1c3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2673;

    // 0x141ffb1ca: mov r8, qword ptr [rbp - 0x18]
    r8 = v6250;

    // 0x141ffb1dd: setne al
    rax = t18;

    // 0x141ffb1e0: mov dl, byte ptr [rbp - 3]
    rdx = t19;

    // 0x141ffb1e3: or al, dl
    rax = t18;

    // 0x141ffb1f3: or rax, r9
    rax = v7114;

    // 0x141ffb1fa: mov rsi, r9
    rsi = v7114;

    // 0x141ffb201: mov rdx, rdi
    rdx = v7104;

    // 0x141ffb208: add rdx, rcx
    rdx = v6850;

    // 0x141ffb219: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3184;

    // 0x141ffb220: add rdi, rdx
    rdi = t20;

    // 0x141ffb223: mov r9, qword ptr [rbp - 0x88]
    r9 = v4669;

    // 0x141ffb22a: or r9, qword ptr [rbp - 0x80]
    r9 = v4863;

    // 0x141ffb22e: or r9, qword ptr [rbp - 0x10]
    r9 = v7305;

    // 0x141ffb232: mov rcx, r9
    rcx = v7312;

    // 0x141ffb235: imul rcx, rdi
    rcx = v7295;

    // 0x141ffb239: mov r8, qword ptr [rbp - 0x90]
    r8 = v3953;

    // 0x141ffb240: sub r8, rcx
    r8 = t21;

    // 0x141ffb243: add r8, rdx
    r8 = t22;

    // 0x141ffb246: mov rdx, r8
    rdx = v7335;

    // 0x141ffb25e: imul rdx, r15
    rdx = v7343;

    // 0x141ffb262: sub rdi, rcx
    rdi = t23;

    // 0x141ffb265: sub rdi, rdx
    rdi = t24;

    // 0x141ffb268: add rcx, r8
    rcx = t25;

    // 0x141ffb26b: add rcx, rdx
    rcx = t26;

    // 0x141ffb272: add rcx, rdi
    rcx = v7391;

    // 0x141ffb27f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2989;

    // 0x141ffb286: sub rdi, rbx
    rdi = v7415;

    // 0x141ffb28e: mov r15, qword ptr [rbp - 0x140]
    r15 = v2976;

    // 0x141ffb295: sbb r15, r12
    r15 = v7427;

    // 0x141ffb2a1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3382;

    // 0x141ffb2ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v5953;

    // 0x141ffb2b9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4844;

    // 0x141ffb2cb: or rdx, r15
    rdx = v7491;

    // 0x141ffb2ce: add rax, rbx
    rax = v7413;

    // 0x141ffb2f3: mov r12, rsi
    r12 = v7468;

    // 0x141ffb310: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2844;

    // 0x141ffb331: mov r15, qword ptr [rbp - 0x150]
    r15 = v3002;

    // 0x141ffb338: sub r15, rcx
    r15 = t27;

    // 0x141ffb33b: imul r13, r15
    r13 = v7623;

    // 0x141ffb342: sub rdx, r13
    rdx = t28;

    // 0x141ffb34f: add rbx, rdx
    rbx = t29;

    // 0x141ffb352: add rcx, r13
    rcx = t30;

    // 0x141ffb355: mov rdx, r15
    rdx = v7623;

    // 0x141ffb35b: mov r13, qword ptr [rbp - 0x20]
    r13 = v5834;

    // 0x141ffb363: add rcx, rbx
    rcx = v7661;

    // 0x141ffb366: sub rdx, rbx
    rdx = v7671;

    // 0x141ffb369: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6226;

    // 0x141ffb371: add rdx, rcx
    rdx = v7685;

    // 0x141ffb391: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3015;

    // 0x141ffb39c: mov r15, qword ptr [rbp - 0x38]
    r15 = v6401;

    // 0x141ffb3a3: imul r9, rdx
    r9 = v7758;

    // 0x141ffb3aa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5645;

    // 0x141ffb3b1: sub rdx, r9
    rdx = v7787;

    // 0x141ffb3b8: sub rcx, r9
    rcx = v7754;

    // 0x141ffb3bb: sub rcx, rdx
    rcx = v7801;

    // 0x141ffb3be: add rdx, r9
    rdx = v7779;

    // 0x141ffb3c5: add rdx, rcx
    rdx = v7825;

    // 0x141ffb3cf: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3028;

    // 0x141ffb3d6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6833;

    // 0x141ffb3da: sub rcx, rdx
    rcx = v7848;

    // 0x141ffb3dd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7235;

    // 0x141ffb3e5: add rcx, rdx
    rcx = v7850;

    // 0x141ffb3ef: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3223;

    // 0x141ffb3f6: add rsi, qword ptr [rbp - 0xb0]
    rsi = v7885;

    // 0x141ffb407: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3242;

    // 0x141ffb40e: add rdx, rcx
    rdx = t31;

    // 0x141ffb411: or r10, qword ptr [rbp - 0x10]
    r10 = v5010;

    // 0x141ffb419: sub rsi, r10
    rsi = v7887;

    // 0x141ffb41f: imul rsi, r15
    rsi = v7926;

    // 0x141ffb423: sub rdx, r10
    rdx = v7899;

    // 0x141ffb426: sub rdx, rsi
    rdx = t32;

    // 0x141ffb42e: add r10, rax
    r10 = v7589;

    // 0x141ffb434: add r10, rdx
    r10 = v7954;

    // 0x141ffb43e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3041;

    // 0x141ffb445: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3759;

    // 0x141ffb44c: sub rdx, rcx
    rdx = t33;

    // 0x141ffb44f: imul rdx, r15
    rdx = v7997;

    // 0x141ffb453: sub r11, rcx
    r11 = t34;

    // 0x141ffb456: sub r11, rdx
    r11 = t35;

    // 0x141ffb45d: add r11, rdx
    r11 = v8005;

    // 0x141ffb460: add rcx, r11
    rcx = t36;

    // 0x141ffb463: neg r11
    r11 = t37;

    // 0x141ffb46a: add r11, rcx
    r11 = v8037;

    // 0x141ffb474: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3054;

    // 0x141ffb47b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3887;

    // 0x141ffb482: sub rcx, rdx
    rcx = v8076;

    // 0x141ffb489: add rcx, rdx
    rcx = v8078;

    // 0x141ffb49d: mov rdi, r12
    rdi = v7558;

    // 0x141ffb4c4: mov r8, r12
    r8 = v7558;

    // 0x141ffb4ff: mov r9, qword ptr [rbp - 0x180]
    r9 = v3067;

    // 0x141ffb506: imul r8, r9
    r8 = t38;

    // 0x141ffb50a: sub r9, rdx
    r9 = t39;

    // 0x141ffb516: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4669;

    // 0x141ffb521: add rdx, rcx
    rdx = v8179;

    // 0x141ffb527: mov r10, qword ptr [rbp - 0x80]
    r10 = v4863;

    // 0x141ffb52b: imul rax, r10
    rax = v8258;

    // 0x141ffb52f: add rcx, rax
    rcx = v8268;

    // 0x141ffb532: sub r9, rcx
    r9 = t40;

    // 0x141ffb535: imul r9, qword ptr [rbp - 0x30]
    r9 = v8280;

    // 0x141ffb540: sub rsi, r9
    rsi = t41;

    // 0x141ffb54d: add rcx, rsi
    rcx = t42;

    // 0x141ffb550: sub r8, rdx
    r8 = t43;

    // 0x141ffb556: sub r8, rax
    r8 = t44;

    // 0x141ffb559: add rdx, r9
    rdx = t45;

    // 0x141ffb55c: sub r8, r9
    r8 = t46;

    // 0x141ffb563: add rdx, rcx
    rdx = v8350;

    // 0x141ffb566: sub r8, rcx
    r8 = v8358;

    // 0x141ffb56d: add r8, rdx
    r8 = v8370;

    // 0x141ffb577: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x141ffb57e: mov rax, qword ptr [rbp - 0xf0]
    rax = v6136;

    // 0x141ffb588: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7134;

    // 0x141ffb58c: sub rax, rsi
    rax = v8413;

    // 0x141ffb58f: mov rdx, rax
    rdx = v8423;

    // 0x141ffb5a3: add rax, rsi
    rax = v8421;

    // 0x141ffb5da: mov r8, qword ptr [rbp - 0x178]
    r8 = v2974;

    // 0x141ffb5e4: mov rdx, rcx
    rdx = v8503;

    // 0x141ffb5f4: add rcx, rax
    rcx = v8515;

    // 0x141ffb608: mov rdi, r10
    rdi = v8266;

    // 0x141ffb60b: imul rax, r10
    rax = v8542;

    // 0x141ffb619: imul rdi, rcx
    rdi = v8550;

    // 0x141ffb62f: sub rdi, rcx
    rdi = v8552;

    // 0x141ffb63f: imul rdx, r15
    rdx = v8580;

    // 0x141ffb657: sub rdi, rsi
    rdi = v8592;

    // 0x141ffb65a: mov r9, rdi
    r9 = v8614;

    // 0x141ffb671: add rax, rcx
    rax = v8638;

    // 0x141ffb677: add rax, rsi
    rax = v8654;

    // 0x141ffb67a: add rax, rdi
    rax = v8662;

    // 0x141ffb68e: mov r12, r14
    r12 = v7147;

    // 0x141ffb698: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8468;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8523;

    // 0x14038d65a: mov rsp, r12
    rsp = v8696;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t47;
    zmm0 = t48;
    zmm0 = t49;
    zmm0 = t50;
    zmm0 = t51;
    zmm0 = t52;
    zmm0 = t53;

    // 0x14038d691: mov r12, rsp
    r12 = v9515;

    // 0x140540e41: mov rbp, rsp
    rbp = v9607;

    // 0x140540e4b: mov r13, r12
    r13 = v9524;

    // 0x140540e6d: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v9568;

    // 0x140540ea5: mov r8, rcx
    r8 = v9690;

    // 0x140540ec5: imul rax, r8
    rax = v9713;

    // 0x140540ec9: mov r10, r8
    r10 = v9692;

    // 0x140540f24: imul rdx, r8
    rdx = v9832;

    // 0x140540f5f: imul rdx, r10
    rdx = v9907;

    // 0x140540f86: mov r10, r9
    r10 = v9648;

    // 0x140540f9c: mov r9, rdi
    r9 = v9646;

    // 0x140540f9f: xor r9, rsi
    r9 = v9984;

    // 0x140540fa6: mov rdx, r9
    rdx = v9995;

    // 0x140540fb0: mov r15, r10
    r15 = v9965;

    // 0x140540fbf: mov r10, r9
    r10 = v9995;

    // 0x140540fd7: mov rbx, rdi
    rbx = v9646;

    // 0x140540fda: xor rbx, r11
    rbx = v10058;

    // 0x140540fe1: mov rdx, rbx
    rdx = v10069;

    // 0x140540fe8: mov r8, rbx
    r8 = v10069;

    // 0x140541035: mov r9, rdi
    r9 = v9646;

    // 0x140541038: xor r9, rsi
    r9 = v10171;

    // 0x14054103f: mov rdx, r9
    rdx = v10193;

    // 0x140541046: mov r10, r9
    r10 = v10193;

    // 0x14054108d: mov r10, rdi
    r10 = v9646;

    // 0x140541090: xor r10, r9
    r10 = v10299;

    // 0x140541097: mov rdx, r10
    rdx = v10310;

    // 0x14054109e: mov rbx, r10
    rbx = v10310;

    // 0x1405410d3: mov r14, rax
    r14 = v10358;

    // 0x1405410d6: xor r14, r11
    r14 = v10362;

    // 0x1405410dd: mov rsi, r14
    rsi = v10373;

    // 0x1405410ef: mov rdx, r14
    rdx = v10373;

    // 0x140541114: mov r10, rax
    r10 = v10358;

    // 0x140541117: xor r10, r9
    r10 = v10445;

    // 0x14054111e: mov rsi, r10
    rsi = v10456;

    // 0x140541125: mov r11, r10
    r11 = v10456;

    // 0x140541143: mov r14, rax
    r14 = v10358;

    // 0x140541146: mov r15, rax
    r15 = v10358;

    // 0x140541150: xor r14, r10
    r14 = v10500;

    // 0x140541157: mov rsi, r14
    rsi = v10524;

    // 0x14054115e: mov r9, r14
    r9 = v10524;

    // 0x14054117c: xor r15, r14
    r15 = v10568;

    // 0x140541183: mov rsi, r15
    rsi = v10577;

    // 0x140541191: mov r12, r15
    r12 = v10577;

    // 0x1405411cc: mov rax, rsi
    rax = v10692;

    // 0x140541213: mov r10, qword ptr [rbp - 0x10]
    r10 = v9965;

    // 0x14054121a: mov r8, qword ptr [rbp - 0x20]
    r8 = v9769;

    // 0x14054123b: mov rbx, rcx
    rbx = v10798;

    // 0x14054123e: mov r9, rcx
    r9 = v10798;

    // 0x140541241: xor rbx, r8
    rbx = v10800;

    // 0x140541248: mov rsi, rbx
    rsi = v10813;

    // 0x140541252: mov r11, r10
    r11 = v10765;

    // 0x14054125b: mov r10, rbx
    r10 = v10813;

    // 0x14054126e: mov r13, rax
    r13 = v10867;

    // 0x140541286: mov rbx, r9
    rbx = v10804;

    // 0x140541289: xor rbx, rdx
    rbx = v10898;

    // 0x140541290: mov rsi, rbx
    rsi = v10909;

    // 0x140541297: mov r15, rbx
    r15 = v10909;

    // 0x1405412cc: mov r12, rsi
    r12 = v10988;

    // 0x1405412e0: mov rbx, r9
    rbx = v10804;

    // 0x1405412ea: xor rbx, r10
    rbx = v11003;

    // 0x1405412f1: mov rsi, rbx
    rsi = v11025;

    // 0x1405412f8: mov r14, rbx
    r14 = v11025;

    // 0x140541331: mov rbx, r9
    rbx = v10804;

    // 0x140541334: xor rbx, r10
    rbx = v11098;

    // 0x14054133b: mov rsi, rbx
    rsi = v11109;

    // 0x140541342: mov r14, rbx
    r14 = v11109;

    // 0x140541388: or rdi, rsi
    rdi = v10763;

    // 0x1405413a9: mov rax, rcx
    rax = v11235;

    // 0x1405413ac: or rax, rdx
    rax = v11253;

    // 0x1405413bd: or rdi, qword ptr [rbp - 0xc0]
    rdi = v11286;

    // 0x1405413c4: or rdi, rax
    rdi = v11293;

    // 0x1405413c7: or rdi, r13
    rdi = v11300;

    // 0x1405413d4: imul rdx, rdi
    rdx = v11314;

    // 0x1405413e5: mov rdi, rax
    rdi = v11322;

    // 0x1405413f2: mov r13, qword ptr [rbp - 0x10]
    r13 = v9965;

    // 0x1405413f9: mov r11, qword ptr [rbp - 0x90]
    r11 = v9795;

    // 0x140541400: mov rdx, r11
    rdx = v11343;

    // 0x14054141b: imul rsi, rdx
    rsi = v11357;

    // 0x14054141f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9631;

    // 0x14054142c: mov rax, qword ptr [rbp - 0xa0]
    rax = v9524;

    // 0x140541456: mov rdi, r13
    rdi = v11334;

    // 0x140541473: mov r10, rsi
    r10 = v11465;

    // 0x14054147d: mov rsi, qword ptr [rax]
    rsi = v9547;

    // 0x140541484: mov r13, qword ptr [rax + 8]
    r13 = v6495;

    // 0x140541488: mov rsi, qword ptr [rax + 0x30]
    rsi = v7020;

    // 0x140541493: mov rbx, qword ptr [rax + 0x88]
    rbx = v7403;

    // 0x14054149a: mov rsi, qword ptr [rax + 0x100]
    rsi = v2055;

    // 0x1405414c4: mov rsi, qword ptr [rax + 0x170]
    rsi = v8390;

    // 0x1405414ea: mov rax, qword ptr [rbp - 0x28]
    rax = v9860;

    // 0x1405414ee: mov r14, qword ptr [rbp - 0x40]
    r14 = v9937;

    // 0x14054151d: mov rax, rdi
    rax = v11435;

    // 0x140541523: mov rsi, r11
    rsi = v11343;

    // 0x140541536: imul rcx, rdx
    rcx = v11648;

    // 0x14054154a: mov r9, rbx
    r9 = v11514;

    // 0x14054154d: mov rdx, rbx
    rdx = v11514;

    // 0x140541550: xor rdx, r12
    rdx = t54;

    // 0x140541553: imul rdx, r12
    rdx = t55;

    // 0x140541557: mov rdi, rdx
    rdi = v11689;

    // 0x14054155a: shr rdi, 0x3c
    rdi = t56;

    // 0x140541568: mov rbx, rdx
    rbx = v11689;

    // 0x14054156d: shr rbx, cl
    rbx = t57;

    // 0x140541570: mov ecx, edi
    rcx = t58;

    // 0x140541572: shr rbx, cl
    rbx = t59;

    // 0x140541575: xor rbx, rdx
    rbx = t60;

    // 0x140541582: mov r10, r9
    r10 = v11678;

    // 0x140541585: xor r10, r11
    r10 = t61;

    // 0x140541588: imul r10, r11
    r10 = t62;

    // 0x14054158c: mov rdi, r10
    rdi = v11758;

    // 0x14054158f: shr rdi, 0x3c
    rdi = t63;

    // 0x140541593: mov r8, r10
    r8 = v11758;

    // 0x140541598: shr r8, cl
    r8 = t64;

    // 0x14054159b: mov ecx, edi
    rcx = t65;

    // 0x14054159d: shr r8, cl
    r8 = t66;

    // 0x1405415a0: imul rbx, r12
    rbx = t67;

    // 0x1405415ae: mov rdi, r9
    rdi = v11678;

    // 0x1405415b1: xor rdi, rax
    rdi = t68;

    // 0x1405415b4: imul rdi, rax
    rdi = t69;

    // 0x1405415b8: mov rdx, rdi
    rdx = v11807;

    // 0x1405415bb: shr rdx, 0x3c
    rdx = t70;

    // 0x1405415bf: mov r12, rdi
    r12 = v11807;

    // 0x1405415c4: shr r12, cl
    r12 = t71;

    // 0x1405415c7: mov ecx, edx
    rcx = t72;

    // 0x1405415c9: shr r12, cl
    r12 = t73;

    // 0x1405415cc: xor r8, r10
    r8 = t74;

    // 0x1405415cf: imul r8, r11
    r8 = t75;

    // 0x1405415d3: mov r10, r8
    r10 = v11848;

    // 0x1405415d6: xor r12, rdi
    r12 = t76;

    // 0x1405415d9: imul r12, rax
    r12 = t77;

    // 0x1405415dd: xor r12, rbx
    r12 = t78;

    // 0x1405415ea: mov rdx, r9
    rdx = v11678;

    // 0x1405415ed: mov r11, r9
    r11 = v11678;

    // 0x1405415f7: xor rdx, rax
    rdx = t79;

    // 0x1405415fa: imul rdx, rax
    rdx = t80;

    // 0x1405415fe: mov rdi, rdx
    rdi = v11896;

    // 0x140541601: shr rdi, 0x3c
    rdi = t81;

    // 0x140541605: mov r8, rdx
    r8 = v11896;

    // 0x14054160a: shr r8, cl
    r8 = t82;

    // 0x14054160d: mov ecx, edi
    rcx = t83;

    // 0x14054160f: shr r8, cl
    r8 = t84;

    // 0x14054161c: xor rcx, r12
    rcx = t85;

    // 0x14054161f: xor r8, rdx
    r8 = t86;

    // 0x140541622: imul r8, rax
    r8 = t87;

    // 0x140541626: xor r8, rbx
    r8 = t88;

    // 0x140541633: xor rax, r8
    rax = t89;

    // 0x140541636: mov r9, r10
    r9 = v11852;

    // 0x140541639: xor r9, rbx
    r9 = t90;

    // 0x14054164d: add rdx, r9
    rdx = t91;

    // 0x140541653: or rax, rcx
    rax = t92;

    // 0x140541656: sete r10b
    r10 = t93;

    // 0x140541664: mov r8, r11
    r8 = v11876;

    // 0x140541667: xor r8, rax
    r8 = t94;

    // 0x14054166a: imul r8, rax
    r8 = t95;

    // 0x14054166e: mov rdi, r8
    rdi = v12023;

    // 0x140541671: shr rdi, 0x3c
    rdi = t96;

    // 0x140541675: mov r12, r8
    r12 = v12023;

    // 0x14054167a: shr r12, cl
    r12 = t97;

    // 0x14054167d: mov ecx, edi
    rcx = t98;

    // 0x14054167f: shr r12, cl
    r12 = t99;

    // 0x140541692: xor r12, r8
    r12 = t100;

    // 0x140541695: imul r12, rax
    r12 = t101;

    // 0x140541699: xor r12, rbx
    r12 = t102;

    // 0x1405416ae: sete al
    rax = t103;

    // 0x1405416b1: and eax, r10d
    rax = t104;

    // 0x1405416b8: imul rdx, rax
    rdx = t105;

    // 0x1405416bc: mov rax, qword ptr [rbp - 0x10]
    rax = v9965;

    // 0x1405416c0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9692;

    // 0x1405416d4: sub rdi, rdx
    rdi = t106;

    // 0x1405416d7: imul rdi, rax
    rdi = v12157;

    // 0x1405416db: mov rax, qword ptr [rbp - 0x78]
    rax = v10268;

    // 0x1405416ee: mov r10, qword ptr [rbp - 0x30]
    r10 = v10750;

    // 0x140541703: mov r8, qword ptr [rbp - 0x58]
    r8 = v9646;

    // 0x140541707: xor r8, rax
    r8 = v12209;

    // 0x14054170e: mov rsi, r8
    rsi = v12220;

    // 0x140541715: mov r9, r8
    r9 = v12220;

    // 0x140541735: add rdi, rdx
    rdi = t107;

    // 0x140541738: mov rax, r9
    rax = v12264;

    // 0x14054173b: sub rax, rdi
    rax = t108;

    // 0x140541748: add rdx, rax
    rdx = t109;

    // 0x140541759: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10358;

    // 0x140541760: xor r8, rsi
    r8 = v12314;

    // 0x140541767: mov rax, r8
    rax = v12325;

    // 0x14054176e: mov r9, r8
    r9 = v12325;

    // 0x14054177c: add rdx, rdi
    rdx = v12282;

    // 0x14054177f: xor r9, r8
    r9 = v12325;

    // 0x140541798: sub rdi, rdx
    rdi = t110;

    // 0x1405417a0: imul rdi, r12
    rdi = v12397;

    // 0x1405417a8: mov rax, r9
    rax = v12377;

    // 0x1405417ab: sub rax, rdx
    rax = t111;

    // 0x1405417ae: sub rax, rdi
    rax = t112;

    // 0x1405417bb: add r11, rax
    r11 = t113;

    // 0x1405417be: mov r14, qword ptr [rbp - 0x20]
    r14 = v10867;

    // 0x1405417c6: lea rsi, [rdi + r11]
    rsi = v12407;

    // 0x1405417ca: add rsi, rdx
    rsi = t114;

    // 0x1405417d7: sub r10, rsi
    r10 = t115;

    // 0x1405417e4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10804;

    // 0x1405417eb: xor r8, r9
    r8 = v12476;

    // 0x1405417f2: mov rax, r8
    rax = v12487;

    // 0x1405417f9: mov rbx, r8
    rbx = v12487;

    // 0x140541807: imul r10, qword ptr [rbp - 0xd8]
    r10 = v12468;

    // 0x140541819: sub rbx, rdx
    rbx = t116;

    // 0x14054181c: sub rbx, rdi
    rbx = t117;

    // 0x14054181f: sub rbx, r11
    rbx = v12550;

    // 0x140541822: sub rbx, r10
    rbx = t118;

    // 0x14054182f: add rax, rbx
    rax = t119;

    // 0x14054183a: add rsi, qword ptr [rbp - 0x50]
    rsi = t120;

    // 0x14054183e: add rsi, r10
    rsi = t121;

    // 0x14054184b: add rcx, rsi
    rcx = t122;

    // 0x14054184e: add rcx, rax
    rcx = v12606;

    // 0x14054185f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9965;

    // 0x140541866: sub r13, rax
    r13 = t123;

    // 0x140541873: add r13, rcx
    r13 = t124;

    // 0x140541876: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12111;

    // 0x14054187a: imul rdx, r13
    rdx = t125;

    // 0x14054187e: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10343;

    // 0x140541885: sub rsi, rdx
    rsi = t126;

    // 0x140541888: sub rsi, rax
    rsi = t127;

    // 0x14054188b: add rsi, rcx
    rsi = t128;

    // 0x14054188e: imul rsi, qword ptr [rbp - 0x28]
    rsi = v12686;

    // 0x140541893: sub r13, rsi
    r13 = t129;

    // 0x140541896: sub r13, rdx
    r13 = t130;

    // 0x140541899: add rdx, rax
    rdx = t131;

    // 0x14054189c: add rdx, rsi
    rdx = t132;

    // 0x1405418a9: add rax, rdx
    rax = t133;

    // 0x1405418ac: or r12, qword ptr [rbp - 0x30]
    r12 = v12405;

    // 0x1405418b0: or r12, qword ptr [rbp - 0xb0]
    r12 = v12740;

    // 0x1405418b7: or r12, r14
    r12 = v12747;

    // 0x1405418be: imul r13, r12
    r13 = v12706;

    // 0x1405418c2: add rax, r13
    rax = t134;

    // 0x1405418ce: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9646;

    // 0x1405418d2: mov rsi, rdx
    rsi = v12797;

    // 0x1405418e6: mov rcx, r8
    rcx = v12822;

    // 0x1405418f4: mov rax, r9
    rax = v12835;

    // 0x140541906: add rax, r10
    rax = v12848;

    // 0x140541909: mov r14, rax
    r14 = v12863;

    // 0x14054190c: add rax, rcx
    rax = v12828;

    // 0x140541951: mov rdi, rax
    rdi = v12873;

    // 0x14054199d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9646;

    // 0x1405419bc: mov rsi, r15
    rsi = v12903;

    // 0x140541a6c: mov r12, qword ptr [rbp - 0xa0]
    r12 = v9524;

    // 0x140541a73: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12614;

    // 0x140541a7b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12776;

    // 0x140541a84: seta dl
    rdx = t135;

    // 0x140541a87: or dl, cl
    rdx = t135;

    // 0x140541a89: xor dl, sil
    rdx = t135;

    // 0x140541a93: btr rax, 0x3f
    rax = v13385;

    // 0x140541a98: or rax, rcx
    rax = v13539;

    // 0x140541a9b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12111;

    // 0x140541a9f: mov rcx, rbx
    rcx = v13548;

    // 0x140541aa2: mov r8, qword ptr [rbp - 0x28]
    r8 = v12137;

    // 0x140541aa6: or rcx, r8
    rcx = t136;

    // 0x140541ab3: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v11501;

    // 0x140541aba: imul rsi, rdx
    rsi = t137;

    // 0x140541ac8: imul rdi, rdx
    rdi = t138;

    // 0x140541acc: sub rdx, rax
    rdx = t139;

    // 0x140541acf: imul rcx, rdx
    rcx = t140;

    // 0x140541ad3: add rax, rcx
    rax = t141;

    // 0x140541ad6: sub rsi, rax
    rsi = t142;

    // 0x140541ade: add rcx, rsi
    rcx = v13583;

    // 0x140541ae1: sub rdx, rcx
    rdx = t143;

    // 0x140541ae4: sub rdi, rax
    rdi = t144;

    // 0x140541ae7: add rax, rsi
    rax = v13587;

    // 0x140541aea: sub rdi, rsi
    rdi = v13623;

    // 0x140541aed: mov rcx, rdx
    rcx = v13615;

    // 0x140541af0: imul rcx, qword ptr [rbp - 0x48]
    rcx = v13647;

    // 0x140541af5: add rax, rcx
    rax = t145;

    // 0x140541af8: sub rdi, rcx
    rdi = t146;

    // 0x140541afb: sub rdx, rcx
    rdx = t147;

    // 0x140541afe: mov r10, qword ptr [rbp - 0x20]
    r10 = v10867;

    // 0x140541b06: add rax, rdi
    rax = v13653;

    // 0x140541b09: sub rdx, rdi
    rdx = v13669;

    // 0x140541b0c: mov r13, qword ptr [rbp - 0xb0]
    r13 = v11268;

    // 0x140541b13: imul rdx, r13
    rdx = v13691;

    // 0x140541b17: add rdx, rax
    rdx = t148;

    // 0x140541b41: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11678;

    // 0x140541b48: add rdx, r11
    rdx = t149;

    // 0x140541b4b: mov rax, rbx
    rax = v13548;

    // 0x140541b4e: imul rax, rdx
    rax = t150;

    // 0x140541b52: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9646;

    // 0x140541b58: add rcx, r11
    rcx = v13743;

    // 0x140541b5b: sub rcx, rax
    rcx = t151;

    // 0x140541b5e: imul rcx, r8
    rcx = v13779;

    // 0x140541b62: sub rdx, rax
    rdx = t152;

    // 0x140541b65: sub rdx, rcx
    rdx = t153;

    // 0x140541b68: imul rdx, qword ptr [rbp - 0x70]
    rdx = v13799;

    // 0x140541b7a: add rax, r8
    rax = t154;

    // 0x140541b7d: add rax, rcx
    rax = t155;

    // 0x140541b80: add rax, rdx
    rax = t156;

    // 0x140541b8b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10158;

    // 0x140541bc0: mov rax, r9
    rax = v13880;

    // 0x140541bc7: add rax, rdx
    rax = v13876;

    // 0x140541bd8: mov rdx, rdi
    rdx = v13767;

    // 0x140541be3: add rcx, r9
    rcx = v13900;

    // 0x140541be6: add rdx, r9
    rdx = v13900;

    // 0x140541bed: add rax, rcx
    rax = v13932;

    // 0x140541bf0: sub rdx, rcx
    rdx = v13924;

    // 0x140541bf7: add rdx, rax
    rdx = v13936;

    // 0x140541c02: mov rax, qword ptr [rbp - 0x108]
    rax = v11516;

    // 0x140541c09: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11568;

    // 0x140541c10: sub rcx, rax
    rcx = t157;

    // 0x140541c13: imul rcx, r13
    rcx = v13979;

    // 0x140541c17: add rcx, rax
    rcx = t158;

    // 0x140541c3a: mov al, byte ptr [rbp - 1]
    rax = t159;

    // 0x140541c55: mov rdx, rax
    rdx = v14059;

    // 0x140541c58: or rdx, r13
    rdx = v13699;

    // 0x140541c5f: add rcx, qword ptr [rbp - 0xb8]
    rcx = v10358;

    // 0x140541c6e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11400;

    // 0x140541c7d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v11542;

    // 0x140541c95: mov r9, qword ptr [rbp - 0x120]
    r9 = v11529;

    // 0x140541cb9: mov r10, qword ptr [rbp - 0x10]
    r10 = v9965;

    // 0x140541ccc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v10988;

    // 0x140541cd7: or rax, rdi
    rax = v14186;

    // 0x140541cda: imul r9, rax
    r9 = v14138;

    // 0x140541cde: mul rcx
    rax = v14130;

    // 0x140541ce1: or rdx, r9
    rdx = v14200;

    // 0x140541d19: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11555;

    // 0x140541d20: imul rax, rcx
    rax = t160;

    // 0x140541d2e: imul rdx, rcx
    rdx = t161;

    // 0x140541d32: sub rcx, r15
    rcx = t162;

    // 0x140541d42: lea rdi, [rcx + r10]
    rdi = t163;

    // 0x140541d46: imul rdi, rbx
    rdi = t164;

    // 0x140541d4a: sub rsi, rdi
    rsi = t165;

    // 0x140541d57: add r9, rsi
    r9 = t166;

    // 0x140541d5a: mov r14, qword ptr [rbp - 0x28]
    r14 = v12137;

    // 0x140541d5e: imul r9, r14
    r9 = v14311;

    // 0x140541d62: add rax, r11
    rax = t167;

    // 0x140541d65: sub rax, rdi
    rax = t168;

    // 0x140541d68: sub rax, r9
    rax = t169;

    // 0x140541d6b: mov r15, qword ptr [rbp - 0x30]
    r15 = v12191;

    // 0x140541d73: lea rsi, [rdi + r9]
    rsi = t170;

    // 0x140541d77: sub rcx, rsi
    rcx = t171;

    // 0x140541d7a: sub rcx, rax
    rcx = v14357;

    // 0x140541d7d: add rcx, r10
    rcx = t172;

    // 0x140541d80: add rdx, r11
    rdx = t173;

    // 0x140541d83: sub rdx, rdi
    rdx = t174;

    // 0x140541d86: sub rdx, r9
    rdx = t175;

    // 0x140541d89: add r8, rsi
    r8 = t176;

    // 0x140541d8c: sub rdx, rax
    rdx = v14397;

    // 0x140541d8f: add r8, rax
    r8 = v14405;

    // 0x140541d92: mov rax, rcx
    rax = v14373;

    // 0x140541d95: mov rdi, qword ptr [rbp - 0x48]
    rdi = v12405;

    // 0x140541d99: imul rax, rdi
    rax = v14429;

    // 0x140541d9d: sub rdx, rax
    rdx = t177;

    // 0x140541da0: sub rcx, rax
    rcx = t178;

    // 0x140541da3: add r8, rax
    r8 = t179;

    // 0x140541da6: mov r9, qword ptr [rbp - 0x20]
    r9 = v10867;

    // 0x140541dae: sub rcx, rdx
    rcx = v14445;

    // 0x140541db1: add r8, rdx
    r8 = v14453;

    // 0x140541db4: imul rcx, r13
    rcx = v14467;

    // 0x140541db8: add r8, rcx
    r8 = t180;

    // 0x140541dc3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11968;

    // 0x140541dca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12264;

    // 0x140541dd1: sub rdx, rcx
    rdx = t181;

    // 0x140541dde: add rax, rdx
    rax = t182;

    // 0x140541de5: add rax, rcx
    rax = v14506;

    // 0x140541df2: sub rcx, rax
    rcx = t183;

    // 0x140541df5: imul rcx, rdi
    rcx = v14542;

    // 0x140541df9: mov r8, rdi
    r8 = v14431;

    // 0x140541dfc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v12377;

    // 0x140541e00: sub rdx, rax
    rdx = t184;

    // 0x140541e03: sub rdx, rcx
    rdx = t185;

    // 0x140541e06: mov rdi, rdx
    rdi = v14566;

    // 0x140541e13: add rdx, rdi
    rdx = t186;

    // 0x140541e16: add rax, qword ptr [rbp - 0x50]
    rax = t187;

    // 0x140541e1a: add rax, rcx
    rax = t188;

    // 0x140541e27: add rcx, rax
    rcx = t189;

    // 0x140541e2e: add rcx, rdx
    rcx = v14604;

    // 0x140541e43: imul rax, rbx
    rax = t190;

    // 0x140541e51: imul rdx, rbx
    rdx = t191;

    // 0x140541e5f: add rcx, rdx
    rcx = t192;

    // 0x140541e62: imul rcx, r14
    rcx = v14649;

    // 0x140541e66: sub rdx, rcx
    rdx = t193;

    // 0x140541e73: add rsi, rdx
    rsi = t194;

    // 0x140541e7a: sub rdx, rsi
    rdx = v14661;

    // 0x140541e87: add rdi, rdx
    rdi = t195;

    // 0x140541e8a: imul rdi, r8
    rdi = v14693;

    // 0x140541e8e: sub rdx, rdi
    rdx = t196;

    // 0x140541e9b: add r8, rdx
    r8 = t197;

    // 0x140541ea2: sub rdx, r8
    rdx = v14705;

    // 0x140541eaf: add r9, rdx
    r9 = t198;

    // 0x140541eb2: imul r9, r13
    r9 = v14737;

    // 0x140541eb6: add rax, qword ptr [rbp - 0x158]
    rax = t199;

    // 0x140541ebd: add rax, rcx
    rax = t200;

    // 0x140541ec0: add rax, rsi
    rax = v14757;

    // 0x140541ec3: add rax, rdi
    rax = t201;

    // 0x140541ec6: add rax, r8
    rax = v14773;

    // 0x140541ec9: add rax, r9
    rax = t202;

    // 0x140541ed6: add rcx, rax
    rcx = t203;

    // 0x140541ed9: add rcx, qword ptr [rbp - 0x18]
    rcx = t204;

    // 0x140541ee4: pop rbp
    rbp = v8706;

    // 0x140467481: mov rsp, r12
    rsp = v13485;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13500;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13705;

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
    rsi = v13837;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13956;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13991;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14074;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14093;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8057;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14487;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140467491: ret
    rsp = 0x7fff001ff2b0;

    // 0x14039dc5f: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x14039dc64;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039dc6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422fe903: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422fe914: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ffa34c: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ffa35b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xa9;
    *(uint8_t*)0x7fff001fed76 = 0x87;
    *(uint8_t*)0x7fff001fed75 = 0x70;
    *(uint8_t*)0x7fff001fed74 = 0x77;
    *(uint8_t*)0x7fff001fed73 = 0x66;
    *(uint8_t*)0x7fff001fed72 = 0x42;
    *(uint8_t*)0x7fff001fed71 = 0x39;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141ffa367: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t289;
    *(uint8_t*)0x7fff001fee06 = t290;
    *(uint8_t*)0x7fff001fee05 = t291;
    *(uint8_t*)0x7fff001fee04 = t292;
    *(uint8_t*)0x7fff001fee03 = t293;
    *(uint8_t*)0x7fff001fee02 = t294;
    *(uint8_t*)0x7fff001fee01 = t295;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141ffa370: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t296;
    *(uint8_t*)0x7fff001fedd6 = t297;
    *(uint8_t*)0x7fff001fedd5 = t298;
    *(uint8_t*)0x7fff001fedd4 = t299;
    *(uint8_t*)0x7fff001fedd3 = t300;
    *(uint8_t*)0x7fff001fedd2 = t301;
    *(uint8_t*)0x7fff001fedd1 = t302;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141ffa379: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x141ffa3a4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x87618a5330c91753;

    // 0x141ffa3b7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x87618a5330c91754;

    // 0x141ffa407: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t303;
    *(uint8_t*)0x7fff001fedde = t304;
    *(uint8_t*)0x7fff001feddd = t305;
    *(uint8_t*)0x7fff001feddc = t306;
    *(uint8_t*)0x7fff001feddb = t307;
    *(uint8_t*)0x7fff001fedda = t308;
    *(uint8_t*)0x7fff001fedd9 = t309;
    *(uint64_t*)0x7fff001fedd8 = v2961;

    // 0x141ffa41b: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2976;

    // 0x141ffa42a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2989;

    // 0x141ffa439: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t310;
    *(uint8_t*)0x7fff001fece6 = t311;
    *(uint8_t*)0x7fff001fece5 = t312;
    *(uint8_t*)0x7fff001fece4 = t313;
    *(uint8_t*)0x7fff001fece3 = t314;
    *(uint8_t*)0x7fff001fece2 = t315;
    *(uint8_t*)0x7fff001fece1 = t316;
    *(uint64_t*)0x7fff001fece0 = v3002;

    // 0x141ffa448: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3015;

    // 0x141ffa454: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t317;
    *(uint8_t*)0x7fff001fecce = t318;
    *(uint8_t*)0x7fff001feccd = t319;
    *(uint8_t*)0x7fff001feccc = t320;
    *(uint8_t*)0x7fff001feccb = t321;
    *(uint8_t*)0x7fff001fecca = t322;
    *(uint8_t*)0x7fff001fecc9 = t323;
    *(uint64_t*)0x7fff001fecc8 = v3028;

    // 0x141ffa463: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t324;
    *(uint8_t*)0x7fff001fecc6 = t325;
    *(uint8_t*)0x7fff001fecc5 = t326;
    *(uint8_t*)0x7fff001fecc4 = t327;
    *(uint8_t*)0x7fff001fecc3 = t328;
    *(uint8_t*)0x7fff001fecc2 = t329;
    *(uint8_t*)0x7fff001fecc1 = t330;
    *(uint64_t*)0x7fff001fecc0 = v3041;

    // 0x141ffa472: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t331;
    *(uint8_t*)0x7fff001fed7e = t332;
    *(uint8_t*)0x7fff001fed7d = t333;
    *(uint8_t*)0x7fff001fed7c = t334;
    *(uint8_t*)0x7fff001fed7b = t335;
    *(uint8_t*)0x7fff001fed7a = t336;
    *(uint8_t*)0x7fff001fed79 = t337;
    *(uint64_t*)0x7fff001fed78 = v3054;

    // 0x141ffa481: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t338;
    *(uint8_t*)0x7fff001fecb6 = t339;
    *(uint8_t*)0x7fff001fecb5 = t340;
    *(uint8_t*)0x7fff001fecb4 = t341;
    *(uint8_t*)0x7fff001fecb3 = t342;
    *(uint8_t*)0x7fff001fecb2 = t343;
    *(uint8_t*)0x7fff001fecb1 = t344;
    *(uint64_t*)0x7fff001fecb0 = v3067;

    // 0x141ffa4a2: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001feca7 = 0x92;
    *(uint8_t*)0x7fff001feca6 = 0xbc;
    *(uint8_t*)0x7fff001feca5 = 0xf9;
    *(uint8_t*)0x7fff001feca4 = 0x28;
    *(uint8_t*)0x7fff001feca3 = 0xbf;
    *(uint8_t*)0x7fff001feca2 = 0xfb;
    *(uint8_t*)0x7fff001feca1 = 0xac;
    *(uint64_t*)0x7fff001feca0 = v2953;

    // 0x141ffa4e3: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x47;
    *(uint8_t*)0x7fff001fed16 = 0xae;
    *(uint8_t*)0x7fff001fed15 = 0x3a;
    *(uint8_t*)0x7fff001fed14 = 0x1e;
    *(uint8_t*)0x7fff001fed13 = 0x50;
    *(uint8_t*)0x7fff001fed12 = 0x29;
    *(uint8_t*)0x7fff001fed11 = 0x34;
    *(uint64_t*)0x7fff001fed10 = v3145;

    // 0x141ffa4f0: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3165;

    // 0x141ffa4fa: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t345;
    *(uint8_t*)0x7fff001fed1e = t346;
    *(uint8_t*)0x7fff001fed1d = t347;
    *(uint8_t*)0x7fff001fed1c = t348;
    *(uint8_t*)0x7fff001fed1b = t349;
    *(uint8_t*)0x7fff001fed1a = t350;
    *(uint8_t*)0x7fff001fed19 = t351;
    *(uint64_t*)0x7fff001fed18 = v3184;

    // 0x141ffa50e: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0xe1;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0x3a;
    *(uint8_t*)0x7fff001fecec = 0x28;
    *(uint8_t*)0x7fff001feceb = 0xd6;
    *(uint8_t*)0x7fff001fecea = 0x4a;
    *(uint8_t*)0x7fff001fece9 = 0x30;
    *(uint64_t*)0x7fff001fece8 = v3205;

    // 0x141ffa518: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x1e;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x45;
    *(uint8_t*)0x7fff001fecdc = 0xd8;
    *(uint8_t*)0x7fff001fecdb = 0x29;
    *(uint8_t*)0x7fff001fecda = 0x95;
    *(uint8_t*)0x7fff001fecd9 = 0xdf;
    *(uint64_t*)0x7fff001fecd8 = v3223;

    // 0x141ffa522: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t352;
    *(uint8_t*)0x7fff001fecd6 = t353;
    *(uint8_t*)0x7fff001fecd5 = t354;
    *(uint8_t*)0x7fff001fecd4 = t355;
    *(uint8_t*)0x7fff001fecd3 = t356;
    *(uint8_t*)0x7fff001fecd2 = t357;
    *(uint8_t*)0x7fff001fecd1 = t358;
    *(uint64_t*)0x7fff001fecd0 = v3242;

    // 0x141ffa52c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x141ffa53e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6ab492b76db93467;

    // 0x141ffa545: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141ffa555: cmp r11, r8
    *(bytes<0>*)<sym> = 0x6ab492b76db93468;

    // 0x141ffa580: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3311;

    // 0x141ffa591: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xef86118e859fa190;

    // 0x141ffa60a: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v2974;

    // 0x141ffa65e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3382;

    // 0x141ffa676: mov qword ptr [rdx + rcx], r8
    *(uint64_t*)0x7fff001ff1c8 = v3625;

    // 0x141ffa6f3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3759;

    // 0x141ffa732: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3823;

    // 0x141ffa771: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3887;

    // 0x141ffa7b7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xb8;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0x45;
    *(uint8_t*)0x7fff001feda4 = 0xe2;
    *(uint8_t*)0x7fff001feda3 = 0xaf;
    *(uint8_t*)0x7fff001feda2 = 0xb6;
    *(uint8_t*)0x7fff001feda1 = 0xdb;
    *(uint64_t*)0x7fff001feda0 = v3953;

    // 0x141ffa7e8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4013;

    // 0x141ffa816: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0x7a;
    *(uint8_t*)0x7fff001fed35 = 0x42;
    *(uint8_t*)0x7fff001fed34 = 0x6b;
    *(uint8_t*)0x7fff001fed33 = 0x52;
    *(uint8_t*)0x7fff001fed32 = 0x49;
    *(uint8_t*)0x7fff001fed31 = 0xf6;
    *(uint64_t*)0x7fff001fed30 = v4073;

    // 0x141ffa844: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x141ffa84b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x25;
    *(uint8_t*)0x7fff001fed3e = 0xc5;
    *(uint8_t*)0x7fff001fed3d = 0x99;
    *(uint8_t*)0x7fff001fed3c = 0x48;
    *(uint8_t*)0x7fff001fed3b = 0x48;
    *(uint8_t*)0x7fff001fed3a = 0xc6;
    *(uint8_t*)0x7fff001fed39 = 0x4a;
    *(uint64_t*)0x7fff001fed38 = v4144;

    // 0x141ffa879: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x7f;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x59;
    *(uint8_t*)0x7fff001fed24 = 0xee;
    *(uint8_t*)0x7fff001fed23 = 0xa0;
    *(uint8_t*)0x7fff001fed22 = 0xbf;
    *(uint8_t*)0x7fff001fed21 = 0xf3;
    *(uint64_t*)0x7fff001fed20 = v4202;

    // 0x141ffa9bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa2471a52b342732f;

    // 0x141ffa9f7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4669;

    // 0x141ffaa90: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x2e;

    // 0x141ffaa9c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4863;

    // 0x141ffaadd: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141ffab08: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc3edcf6a8af6826e;

    // 0x141ffab1c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x141ffac3e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5130;

    // 0x141ffac48: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5380;

    // 0x141ffac53: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x7f;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0x59;
    *(uint8_t*)0x7fff001fed53 = 0x2e;
    *(uint8_t*)0x7fff001fed52 = 0x7c;
    *(uint8_t*)0x7fff001fed51 = 0x7e;
    *(uint64_t*)0x7fff001fed50 = v5397;

    // 0x141ffaca4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xce;
    *(uint8_t*)0x7fff001fed66 = 0x31;
    *(uint8_t*)0x7fff001fed65 = 0xd1;
    *(uint8_t*)0x7fff001fed64 = 0x1e;
    *(uint8_t*)0x7fff001fed63 = 0x2f;
    *(uint8_t*)0x7fff001fed62 = 0x91;
    *(uint8_t*)0x7fff001fed61 = 0x15;
    *(uint64_t*)0x7fff001fed60 = v5497;

    // 0x141ffacdf: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5565;

    // 0x141ffacf0: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xf3;
    *(uint8_t*)0x7fff001fed2e = 0xc1;
    *(uint8_t*)0x7fff001fed2d = 0xc3;
    *(uint8_t*)0x7fff001fed2c = 0xdc;
    *(uint8_t*)0x7fff001fed2b = 0x39;
    *(uint8_t*)0x7fff001fed2a = 0x36;
    *(uint8_t*)0x7fff001fed29 = 0xf5;
    *(uint64_t*)0x7fff001fed28 = v5594;

    // 0x141ffad00: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5393;

    // 0x141ffad34: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xaf;
    *(uint8_t*)0x7fff001fedc6 = 0x2b;
    *(uint8_t*)0x7fff001fedc5 = 0x5c;
    *(uint8_t*)0x7fff001fedc4 = 0x95;
    *(uint8_t*)0x7fff001fedc3 = 0x2c;
    *(uint8_t*)0x7fff001fedc2 = 0x58;
    *(uint8_t*)0x7fff001fedc1 = 0xcd;
    *(uint64_t*)0x7fff001fedc0 = v4844;

    // 0x141ffadb9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5834;

    // 0x141ffadce: cmp r13, rax
    *(bytes<0>*)<sym> = 0x42fac0ae7f07169f;

    // 0x141ffadd5: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ffae17: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef2502624e73dbf6;

    // 0x141ffae20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5953;

    // 0x141ffae34: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5645;

    // 0x141ffae72: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8ac6faca2b20fab2;

    // 0x141ffae7a: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141ffaeaf: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0xeb;
    *(uint8_t*)0x7fff001fed45 = 0xc0;
    *(uint8_t*)0x7fff001fed44 = 0x8b;
    *(uint8_t*)0x7fff001fed43 = 0x19;
    *(uint8_t*)0x7fff001fed42 = 0xd4;
    *(uint8_t*)0x7fff001fed41 = 0x88;
    *(uint64_t*)0x7fff001fed40 = v6136;

    // 0x141ffaef8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6226;

    // 0x141ffaeff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x52;
    *(uint8_t*)0x7fff001fee1e = 0xf5;
    *(uint8_t*)0x7fff001fee1d = 0xed;
    *(uint8_t*)0x7fff001fee1c = 0x59;
    *(uint8_t*)0x7fff001fee1b = 0x50;
    *(uint8_t*)0x7fff001fee1a = 0xd9;
    *(uint8_t*)0x7fff001fee19 = 0xca;
    *(uint64_t*)0x7fff001fee18 = v6250;

    // 0x141ffaf84: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6401;

    // 0x141ffaf8f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6421;

    // 0x141ffb038: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffb073: cmp r12, r13
    *(bytes<0>*)<sym> = v6545;

    // 0x141ffb079: cmp rdi, r13
    *(bytes<0>*)<sym> = v6587;

    // 0x141ffb097: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffb0c1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6833;

    // 0x141ffb1bf: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7134;

    // 0x141ffb1ce: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = 0x52;
    *(uint8_t*)0x7fff001fee46 = 0xf5;
    *(uint8_t*)0x7fff001fee45 = 0xed;
    *(uint8_t*)0x7fff001fee44 = 0x59;
    *(uint8_t*)0x7fff001fee43 = 0x50;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v7149;

    // 0x141ffb1d1: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
    *(uint64_t*)0x7fff001fee48 = v6495;

    // 0x141ffb1d5: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
    *(uint64_t*)0x7fff001fee70 = v7020;

    // 0x141ffb1d9: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7094;

    // 0x141ffb1ef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7222;

    // 0x141ffb1f6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7235;

    // 0x141ffb1fd: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7114;

    // 0x141ffb20b: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7272;

    // 0x141ffb2d4: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t373;
    *(uint8_t*)0x7fff001feece = t374;
    *(uint8_t*)0x7fff001feecd = t375;
    *(uint8_t*)0x7fff001feecc = t376;
    *(uint8_t*)0x7fff001feecb = t377;
    *(uint8_t*)0x7fff001feeca = t378;
    *(uint8_t*)0x7fff001feec9 = t379;
    *(uint64_t*)0x7fff001feec8 = v7403;

    // 0x141ffb2db: mov qword ptr [r14 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7507;

    // 0x141ffb2e2: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7515;

    // 0x141ffb374: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v7707;

    // 0x141ffb3c8: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7829;

    // 0x141ffb3e8: mov qword ptr [r14 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7866;

    // 0x141ffb437: mov qword ptr [r14 + 0x120], r10
    *(uint64_t*)0x7fff001fef60 = v7974;

    // 0x141ffb46d: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t387;
    *(uint8_t*)0x7fff001fef96 = t388;
    *(uint8_t*)0x7fff001fef95 = t389;
    *(uint8_t*)0x7fff001fef94 = t390;
    *(uint8_t*)0x7fff001fef93 = t391;
    *(uint8_t*)0x7fff001fef92 = t392;
    *(uint8_t*)0x7fff001fef91 = t393;
    *(uint64_t*)0x7fff001fef90 = v8057;

    // 0x141ffb48c: mov qword ptr [r14 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v8092;

    // 0x141ffb570: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
    *(uint64_t*)0x7fff001fefb0 = v8390;

    // 0x141ffb5a6: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8447;

    // 0x141ffb5ba: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8468;

    // 0x141ffb5f7: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8523;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8710;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t401;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff267 = v2644;
    *(uint8_t*)0x7fff001ff266 = v2645;
    *(uint8_t*)0x7fff001ff265 = v2646;
    *(uint8_t*)0x7fff001ff264 = v2647;
    *(uint8_t*)0x7fff001ff263 = v2648;
    *(uint8_t*)0x7fff001ff262 = v2649;
    *(uint8_t*)0x7fff001ff261 = v2650;
    *(uint8_t*)0x7fff001ff260 = v2651;
    *(uint8_t*)0x7fff001ff25f = v8399;
    *(uint8_t*)0x7fff001ff25e = v8400;
    *(uint8_t*)0x7fff001ff25d = v8401;
    *(uint8_t*)0x7fff001ff25c = v8402;
    *(uint8_t*)0x7fff001ff25b = v8403;
    *(uint8_t*)0x7fff001ff25a = v8404;
    *(uint8_t*)0x7fff001ff259 = v8405;
    *(uint128_t*)0x7fff001ff258 = v8796;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t402;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v8101;
    *(uint8_t*)0x7fff001ff246 = v8102;
    *(uint8_t*)0x7fff001ff245 = v8103;
    *(uint8_t*)0x7fff001ff244 = v8104;
    *(uint8_t*)0x7fff001ff243 = v8105;
    *(uint8_t*)0x7fff001ff242 = v8106;
    *(uint8_t*)0x7fff001ff241 = v8107;
    *(uint8_t*)0x7fff001ff240 = v8108;
    *(uint8_t*)0x7fff001ff23f = v8066;
    *(uint8_t*)0x7fff001ff23e = v8067;
    *(uint8_t*)0x7fff001ff23d = v8068;
    *(uint8_t*)0x7fff001ff23c = v8069;
    *(uint8_t*)0x7fff001ff23b = v8070;
    *(uint8_t*)0x7fff001ff23a = v8071;
    *(uint8_t*)0x7fff001ff239 = v8072;
    *(uint128_t*)0x7fff001ff238 = v8857;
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
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;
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
    *(bytes<0>*)<sym> = t403;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1f7 = v2494;
    *(uint8_t*)0x7fff001ff1f6 = v2495;
    *(uint8_t*)0x7fff001ff1f5 = v2496;
    *(uint8_t*)0x7fff001ff1f4 = v2497;
    *(uint8_t*)0x7fff001ff1f3 = v2498;
    *(uint8_t*)0x7fff001ff1f2 = v2499;
    *(uint8_t*)0x7fff001ff1f1 = v2500;
    *(uint8_t*)0x7fff001ff1f0 = v2501;
    *(uint8_t*)0x7fff001ff1ef = v2483;
    *(uint8_t*)0x7fff001ff1ee = v2484;
    *(uint8_t*)0x7fff001ff1ed = v2485;
    *(uint8_t*)0x7fff001ff1ec = v2486;
    *(uint8_t*)0x7fff001ff1eb = v2487;
    *(uint8_t*)0x7fff001ff1ea = v2488;
    *(uint8_t*)0x7fff001ff1e9 = v2489;
    *(uint128_t*)0x7fff001ff1e8 = v9008;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t404;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v7716;
    *(uint8_t*)0x7fff001ff1d6 = v7717;
    *(uint8_t*)0x7fff001ff1d5 = v7718;
    *(uint8_t*)0x7fff001ff1d4 = v7719;
    *(uint8_t*)0x7fff001ff1d3 = v7720;
    *(uint8_t*)0x7fff001ff1d2 = v7721;
    *(uint8_t*)0x7fff001ff1d1 = v7722;
    *(uint8_t*)0x7fff001ff1d0 = v7723;
    *(uint8_t*)0x7fff001ff1cf = v7546;
    *(uint8_t*)0x7fff001ff1ce = v7547;
    *(uint8_t*)0x7fff001ff1cd = v7548;
    *(uint8_t*)0x7fff001ff1cc = v7549;
    *(uint8_t*)0x7fff001ff1cb = v7550;
    *(uint8_t*)0x7fff001ff1ca = v7551;
    *(uint8_t*)0x7fff001ff1c9 = v7552;
    *(uint128_t*)0x7fff001ff1c8 = v9069;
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
    *(uint8_t*)0x7fff001ff1ac = 0x1;
    *(uint8_t*)0x7fff001ff1ab = 0x40;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x3d;
    *(uint128_t*)0x7fff001ff1a8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001ff195 = 0x7f;
    *(uint8_t*)0x7fff001ff194 = 0xff;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x1f;
    *(uint8_t*)0x7fff001ff191 = 0xf0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001ff178 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t405;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff177 = v7524;
    *(uint8_t*)0x7fff001ff176 = v7525;
    *(uint8_t*)0x7fff001ff175 = v7526;
    *(uint8_t*)0x7fff001ff174 = v7527;
    *(uint8_t*)0x7fff001ff173 = v7528;
    *(uint8_t*)0x7fff001ff172 = v7529;
    *(uint8_t*)0x7fff001ff171 = v7530;
    *(uint8_t*)0x7fff001ff16f = v2214;
    *(uint8_t*)0x7fff001ff16e = v2215;
    *(uint8_t*)0x7fff001ff16d = v2216;
    *(uint8_t*)0x7fff001ff16c = v2217;
    *(uint8_t*)0x7fff001ff16b = v2218;
    *(uint8_t*)0x7fff001ff16a = v2219;
    *(uint8_t*)0x7fff001ff169 = v2220;
    *(uint128_t*)0x7fff001ff168 = v9250;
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
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t406;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff127 = v2143;
    *(uint8_t*)0x7fff001ff126 = v2144;
    *(uint8_t*)0x7fff001ff125 = v2145;
    *(uint8_t*)0x7fff001ff124 = v2146;
    *(uint8_t*)0x7fff001ff123 = v2147;
    *(uint8_t*)0x7fff001ff122 = v2148;
    *(uint8_t*)0x7fff001ff121 = v2149;
    *(uint8_t*)0x7fff001ff120 = v2150;
    *(uint8_t*)0x7fff001ff11f = v7174;
    *(uint8_t*)0x7fff001ff11e = v7175;
    *(uint8_t*)0x7fff001ff11d = v7176;
    *(uint8_t*)0x7fff001ff11c = v7177;
    *(uint8_t*)0x7fff001ff11b = v7178;
    *(uint8_t*)0x7fff001ff11a = v7179;
    *(uint8_t*)0x7fff001ff119 = v7180;
    *(uint128_t*)0x7fff001ff118 = v9401;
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
    *(uint128_t*)0x7fff001ff108 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t407;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v7163;
    *(uint8_t*)0x7fff001ff0f6 = v7164;
    *(uint8_t*)0x7fff001ff0f5 = v7165;
    *(uint8_t*)0x7fff001ff0f4 = v7166;
    *(uint8_t*)0x7fff001ff0f3 = v7167;
    *(uint8_t*)0x7fff001ff0f2 = v7168;
    *(uint8_t*)0x7fff001ff0f1 = v7169;
    *(uint8_t*)0x7fff001ff0ef = v7152;
    *(uint8_t*)0x7fff001ff0ee = v7153;
    *(uint8_t*)0x7fff001ff0ed = v7154;
    *(uint8_t*)0x7fff001ff0ec = v7155;
    *(uint8_t*)0x7fff001ff0eb = v7156;
    *(uint8_t*)0x7fff001ff0ea = v7157;
    *(uint8_t*)0x7fff001ff0e9 = v7158;
    *(uint128_t*)0x7fff001ff0e8 = v9492;

    // 0x142024c11: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff0e8 = v9547;

    // 0x142024c22: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff28f = 0xee;
    *(uint8_t*)0x7fff001ff28e = 0xba;
    *(uint8_t*)0x7fff001ff28d = 0x8a;
    *(uint8_t*)0x7fff001ff28c = 0x38;
    *(uint8_t*)0x7fff001ff28b = 0x35;
    *(uint8_t*)0x7fff001ff28a = 0xaf;
    *(uint8_t*)0x7fff001ff289 = 0x9a;
    *(uint64_t*)0x7fff001ff288 = v9568;

    // 0x140540e40: push rbp
    *(uint8_t*)0x7fff001ff0d7 = t408;
    *(uint8_t*)0x7fff001ff0d6 = t409;
    *(uint8_t*)0x7fff001ff0d5 = t410;
    *(uint8_t*)0x7fff001ff0d4 = t411;
    *(uint8_t*)0x7fff001ff0d3 = t412;
    *(uint8_t*)0x7fff001ff0d2 = t413;
    *(uint8_t*)0x7fff001ff0d1 = t414;
    *(uint64_t*)0x7fff001ff0d0 = v8706;

    // 0x140540e5e: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint64_t*)0x7fff001fef78 = v9633;

    // 0x140540e8c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe67e04a6414dde5b;

    // 0x140540e9f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe67e04a6414dde5c;

    // 0x140540ecc: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001ff088 = v9692;

    // 0x140540eda: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9933e9708723ac43;

    // 0x140540edd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff0cf = 0x0;

    // 0x140540eee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9933e9708723ac44;

    // 0x140540ef5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001ff0b0 = v9769;

    // 0x140540f00: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v9631;

    // 0x140540f0a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001ff040 = v9795;

    // 0x140540f31: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001ff0a8 = v9860;

    // 0x140540f76: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001ff090 = v9937;

    // 0x140540f89: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6eb444fdb5630ed0;

    // 0x140540f8f: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x1;
    *(uint32_t*)0x7fff001ff09c = 0x1;

    // 0x140540fb3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001ff0c7 = 0xee;
    *(uint8_t*)0x7fff001ff0c6 = 0xba;
    *(uint8_t*)0x7fff001ff0c5 = 0x8a;
    *(uint8_t*)0x7fff001ff0c4 = 0x38;
    *(uint8_t*)0x7fff001ff0c3 = 0x35;
    *(uint8_t*)0x7fff001ff0c2 = 0xaf;
    *(uint8_t*)0x7fff001ff0c1 = 0x9a;
    *(uint64_t*)0x7fff001ff0c0 = v9965;

    // 0x140541016: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001ff048 = v10140;

    // 0x140541020: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v10158;

    // 0x140541031: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v9646;

    // 0x140541062: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001ff070 = v10120;

    // 0x140541075: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001ff05f = 0x34;
    *(uint8_t*)0x7fff001ff05e = 0xd7;
    *(uint8_t*)0x7fff001ff05d = 0x5;
    *(uint8_t*)0x7fff001ff05c = 0x66;
    *(uint8_t*)0x7fff001ff05b = 0x29;
    *(uint8_t*)0x7fff001ff05a = 0x12;
    *(uint8_t*)0x7fff001ff059 = 0xc5;
    *(uint64_t*)0x7fff001ff058 = v10268;

    // 0x14054107c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v10286;

    // 0x1405410b4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v10343;

    // 0x140541149: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v10358;

    // 0x14054118a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v9524;

    // 0x1405411ac: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001ff068 = v10496;

    // 0x1405411c5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7375bb4af287f556;

    // 0x1405411cf: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001ff0ca = 0x1;

    // 0x1405411e0: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001ff0cb = 0x1;

    // 0x1405411f1: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001ff0cc = 0x1;

    // 0x140541204: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf74b33fc1f4a6d80;

    // 0x14054120b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001ff0a0 = v10750;

    // 0x140541271: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v10867;

    // 0x1405412c5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf65f7f5c013c3a4d;

    // 0x1405412cf: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10988;

    // 0x1405412e3: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10804;

    // 0x1405412ff: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001ff0ce = 0x20;

    // 0x14054131e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x76187d3febb7d419;

    // 0x140541324: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001ff0cd = 0x0;

    // 0x140541370: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xcce97a664e04d92c;

    // 0x140541376: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint32_t*)0x7fff001ff03c = 0x0;

    // 0x14054138b: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11215;

    // 0x140541397: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v11235;

    // 0x1405413a2: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v11253;

    // 0x1405413af: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v11268;

    // 0x14054143b: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11400;

    // 0x14054144f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fefaf = 0x97;
    *(uint8_t*)0x7fff001fefae = 0xe9;
    *(uint8_t*)0x7fff001fefad = 0x1;
    *(uint8_t*)0x7fff001fefac = 0x43;
    *(uint8_t*)0x7fff001fefab = 0xb3;
    *(uint8_t*)0x7fff001fefaa = 0x9a;
    *(uint8_t*)0x7fff001fefa9 = 0x93;
    *(uint64_t*)0x7fff001fefa8 = v11417;

    // 0x140541468: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fef9f = 0x8d;
    *(uint8_t*)0x7fff001fef9e = 0x6d;
    *(uint8_t*)0x7fff001fef9d = 0x2f;
    *(uint8_t*)0x7fff001fef9c = 0x59;
    *(uint8_t*)0x7fff001fef9b = 0xb8;
    *(uint8_t*)0x7fff001fef9a = 0xc8;
    *(uint8_t*)0x7fff001fef99 = 0x4c;
    *(uint64_t*)0x7fff001fef98 = v11446;

    // 0x140541476: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11465;

    // 0x140541480: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001ff087 = 0xae;
    *(uint8_t*)0x7fff001ff086 = 0x25;
    *(uint8_t*)0x7fff001ff085 = 0x4c;
    *(uint8_t*)0x7fff001ff084 = 0x38;
    *(uint8_t*)0x7fff001ff083 = 0xdc;
    *(uint8_t*)0x7fff001ff082 = 0x88;
    *(uint8_t*)0x7fff001ff081 = 0xd2;
    *(uint64_t*)0x7fff001ff080 = v11486;

    // 0x14054148c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fefdf = t415;
    *(uint8_t*)0x7fff001fefde = t416;
    *(uint8_t*)0x7fff001fefdd = t417;
    *(uint8_t*)0x7fff001fefdc = t418;
    *(uint8_t*)0x7fff001fefdb = t419;
    *(uint8_t*)0x7fff001fefda = t420;
    *(uint8_t*)0x7fff001fefd9 = t421;
    *(uint64_t*)0x7fff001fefd8 = v11501;

    // 0x1405414a1: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fefcf = t422;
    *(uint8_t*)0x7fff001fefce = t423;
    *(uint8_t*)0x7fff001fefcd = t424;
    *(uint8_t*)0x7fff001fefcc = t425;
    *(uint8_t*)0x7fff001fefcb = t426;
    *(uint8_t*)0x7fff001fefca = t427;
    *(uint8_t*)0x7fff001fefc9 = t428;
    *(uint64_t*)0x7fff001fefc8 = v11516;

    // 0x1405414af: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11529;

    // 0x1405414bd: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v11542;

    // 0x1405414cb: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = t429;
    *(uint8_t*)0x7fff001fef8e = t430;
    *(uint8_t*)0x7fff001fef8d = t431;
    *(uint8_t*)0x7fff001fef8c = t432;
    *(uint8_t*)0x7fff001fef8b = t433;
    *(uint8_t*)0x7fff001fef8a = t434;
    *(uint8_t*)0x7fff001fef89 = t435;
    *(uint64_t*)0x7fff001fef88 = v11555;

    // 0x1405414d9: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11568;

    // 0x1405414f2: mov qword ptr [rsi + rax], r14
    *(uint64_t*)0x7fff001fef60 = v11585;

    // 0x140541570: mov ecx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x14054159b: mov ecx, edi
    *(bytes<0>*)<sym> = t437;

    // 0x1405415c7: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1405415f0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fefe7 = t439;
    *(uint8_t*)0x7fff001fefe6 = t440;
    *(uint8_t*)0x7fff001fefe5 = t441;
    *(uint8_t*)0x7fff001fefe4 = t442;
    *(uint8_t*)0x7fff001fefe3 = t443;
    *(uint8_t*)0x7fff001fefe2 = t444;
    *(uint8_t*)0x7fff001fefe1 = t445;
    *(uint64_t*)0x7fff001fefe0 = v11678;

    // 0x14054160d: mov ecx, edi
    *(bytes<0>*)<sym> = t446;

    // 0x14054163c: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001ff047 = t447;
    *(uint8_t*)0x7fff001ff046 = t448;
    *(uint8_t*)0x7fff001ff045 = t449;
    *(uint8_t*)0x7fff001ff044 = t450;
    *(uint8_t*)0x7fff001ff043 = t451;
    *(uint8_t*)0x7fff001ff042 = t452;
    *(uint8_t*)0x7fff001ff041 = t453;
    *(uint64_t*)0x7fff001ff040 = v11968;

    // 0x14054167d: mov ecx, edi
    *(bytes<0>*)<sym> = t454;

    // 0x14054168c: movdqu xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x8d;
    *(uint8_t*)0x7fff001fef66 = 0x6d;
    *(uint8_t*)0x7fff001fef65 = 0x2f;
    *(uint8_t*)0x7fff001fef64 = 0x59;
    *(uint8_t*)0x7fff001fef63 = 0xb8;
    *(uint8_t*)0x7fff001fef62 = 0xc8;
    *(uint8_t*)0x7fff001fef61 = 0x4c;
    *(uint128_t*)0x7fff001fef60 = 0x8d6d2f59b8c84c4c;

    // 0x1405416a6: cmp r12, rax
    *(bytes<0>*)<sym> = t455;

    // 0x1405416b1: and eax, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x1405416b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff097 = t457;
    *(uint8_t*)0x7fff001ff096 = t458;
    *(uint8_t*)0x7fff001ff095 = t459;
    *(uint8_t*)0x7fff001ff094 = t460;
    *(uint8_t*)0x7fff001ff093 = t461;
    *(uint8_t*)0x7fff001ff092 = t462;
    *(uint8_t*)0x7fff001ff091 = t463;
    *(uint64_t*)0x7fff001ff090 = v12111;

    // 0x1405416c6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v12137;

    // 0x1405416f5: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v12191;

    // 0x14054172e: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001ff04f = 0xc6;
    *(uint8_t*)0x7fff001ff04e = 0x6;
    *(uint8_t*)0x7fff001ff04d = 0xda;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x9c;
    *(uint8_t*)0x7fff001ff04a = 0xe0;
    *(uint8_t*)0x7fff001ff049 = 0xcd;
    *(uint64_t*)0x7fff001ff048 = v12264;

    // 0x14054178a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001ff057 = 0x56;
    *(uint8_t*)0x7fff001ff056 = 0xb1;
    *(uint8_t*)0x7fff001ff055 = 0xf8;
    *(uint8_t*)0x7fff001ff054 = 0x23;
    *(uint8_t*)0x7fff001ff053 = 0x24;
    *(uint8_t*)0x7fff001ff052 = 0xe8;
    *(uint8_t*)0x7fff001ff051 = 0xa5;
    *(uint64_t*)0x7fff001ff050 = v12377;

    // 0x1405417a4: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v12405;

    // 0x140541851: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff0bf = t464;
    *(uint8_t*)0x7fff001ff0be = t465;
    *(uint8_t*)0x7fff001ff0bd = t466;
    *(uint8_t*)0x7fff001ff0bc = t467;
    *(uint8_t*)0x7fff001ff0bb = t468;
    *(uint8_t*)0x7fff001ff0ba = t469;
    *(uint8_t*)0x7fff001ff0b9 = t470;
    *(uint64_t*)0x7fff001ff0b8 = v12614;

    // 0x1405418ba: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v12754;

    // 0x1405418c5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001ff06f = t471;
    *(uint8_t*)0x7fff001ff06e = t472;
    *(uint8_t*)0x7fff001ff06d = t473;
    *(uint8_t*)0x7fff001ff06c = t474;
    *(uint8_t*)0x7fff001ff06b = t475;
    *(uint8_t*)0x7fff001ff06a = t476;
    *(uint8_t*)0x7fff001ff069 = t477;
    *(uint64_t*)0x7fff001ff068 = v12776;

    // 0x140541902: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v12848;

    // 0x14054196a: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541971: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xfe44c;

    // 0x1405419c5: cmp qword ptr [rbp - 0x60], r14
    *(bytes<0>*)<sym> = v12848;

    // 0x1405419cc: cmp r15, r14
    *(bytes<0>*)<sym> = v12903;

    // 0x1405419df: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x5af97;

    // 0x1405419fe: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a0c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a47: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xffe3a7af;

    // 0x140541a5d: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a6a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a77: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001ff0ef = t478;
    *(uint8_t*)0x7fff001ff0ee = t479;
    *(uint8_t*)0x7fff001ff0ed = t480;
    *(uint8_t*)0x7fff001ff0ec = t481;
    *(uint8_t*)0x7fff001ff0eb = t482;
    *(uint8_t*)0x7fff001ff0ea = t483;
    *(uint8_t*)0x7fff001ff0e9 = t484;
    *(uint64_t*)0x7fff001ff0e8 = v13487;

    // 0x140541a7f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001ff0f7 = t485;
    *(uint8_t*)0x7fff001ff0f6 = t486;
    *(uint8_t*)0x7fff001ff0f5 = t487;
    *(uint8_t*)0x7fff001ff0f4 = t488;
    *(uint8_t*)0x7fff001ff0f3 = t489;
    *(uint8_t*)0x7fff001ff0f2 = t490;
    *(uint8_t*)0x7fff001ff0f1 = t491;
    *(uint64_t*)0x7fff001ff0f0 = v13500;

    // 0x140541b1a: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001ff11f = t492;
    *(uint8_t*)0x7fff001ff11e = t493;
    *(uint8_t*)0x7fff001ff11d = t494;
    *(uint8_t*)0x7fff001ff11c = t495;
    *(uint8_t*)0x7fff001ff11b = t496;
    *(uint8_t*)0x7fff001ff11a = t497;
    *(uint8_t*)0x7fff001ff119 = t498;
    *(uint64_t*)0x7fff001ff118 = v13705;

    // 0x140541b83: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001ff177 = t499;
    *(uint8_t*)0x7fff001ff176 = t500;
    *(uint8_t*)0x7fff001ff175 = t501;
    *(uint8_t*)0x7fff001ff174 = t502;
    *(uint8_t*)0x7fff001ff173 = t503;
    *(uint8_t*)0x7fff001ff172 = t504;
    *(uint8_t*)0x7fff001ff171 = t505;
    *(uint64_t*)0x7fff001ff170 = v13837;

    // 0x140541bfa: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint64_t*)0x7fff001ff1d8 = v13956;

    // 0x140541c1a: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001ff1ef = t506;
    *(uint8_t*)0x7fff001ff1ee = t507;
    *(uint8_t*)0x7fff001ff1ed = t508;
    *(uint8_t*)0x7fff001ff1ec = t509;
    *(uint8_t*)0x7fff001ff1eb = t510;
    *(uint8_t*)0x7fff001ff1ea = t511;
    *(uint8_t*)0x7fff001ff1e9 = t512;
    *(uint64_t*)0x7fff001ff1e8 = v13991;

    // 0x140541c66: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint64_t*)0x7fff001ff208 = v14074;

    // 0x140541c75: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint64_t*)0x7fff001ff210 = v14093;

    // 0x140541cf2: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint64_t*)0x7fff001ff250 = v14224;

    // 0x140541cfa: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint64_t*)0x7fff001ff248 = v14216;

    // 0x140541dbb: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001ff25f = t513;
    *(uint8_t*)0x7fff001ff25e = t514;
    *(uint8_t*)0x7fff001ff25d = t515;
    *(uint8_t*)0x7fff001ff25c = t516;
    *(uint8_t*)0x7fff001ff25b = t517;
    *(uint8_t*)0x7fff001ff25a = t518;
    *(uint8_t*)0x7fff001ff259 = t519;
    *(uint64_t*)0x7fff001ff258 = v14487;

    // 0x140541e31: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff287 = t520;
    *(uint8_t*)0x7fff001ff286 = t521;
    *(uint8_t*)0x7fff001ff285 = t522;
    *(uint8_t*)0x7fff001ff284 = t523;
    *(uint8_t*)0x7fff001ff283 = t524;
    *(uint8_t*)0x7fff001ff282 = t525;
    *(uint8_t*)0x7fff001ff281 = t526;
    *(uint64_t*)0x7fff001ff280 = v14616;

    // 0x140467484: call 0x14038d18e
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x1;
    *(uint8_t*)0x7fff001ff0e3 = 0x40;
    *(uint8_t*)0x7fff001ff0e2 = 0x46;
    *(uint8_t*)0x7fff001ff0e1 = 0x74;
    *(uint64_t*)0x7fff001ff0e0 = 0x140467489;
```
