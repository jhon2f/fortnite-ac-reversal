# Devirtualized pseudocode — chain driver_14046e2a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046e2a2` |
| seed | `0x9fe1019e50ab7a55` |
| insns_emulated | `3858` |
| expected_insns | `1174` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe78e19669d74f4f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1127 |
| raw mem_writes | 6486 |
| stmts after lifting | 2507 |
| constant-only writes before fold | 1305 |
| constant-only writes after fold  | 1305 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x3c4cdebcbdc2a2b9
   rcx = 0x10f4f8088afdcf13
   rdx = 0xfe78e19669d73b09
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xfe78e19669d74f51
```

## CSE common sub-expressions

```
    t1 = (v2798 * v2792)
    t2 = (v2877 * v2792)
    t3 = (v2896 + v2879)
    t4 = (v2898 + v2782)
    t5 = (v2906 + 0xfffffffffffffe88)
    t6 = (v2908 - v2824)
    t7 = (v2974 * v2883)
    t8 = zext<?>(v2980)
    t9 = zext<?>(v2985)
   t10 = (v2993 >> 0x1b)
   t11 = concat(0x0, ((v3035 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3043)
   t13 = (v3052 << 0x1b)
   t14 = (v2986 | v3054)
   t15 = (v3068 >> 0x36)
   t16 = concat(0x0, ((v3102 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3106)
   t18 = zext<?>(v3114)
   t19 = (v3115 << 0x36)
   t20 = (v3061 & v3130)
   t21 = (v3132 | v3123)
   t22 = (v2898 + v3139)
   t23 = (v3157 - v2824)
   t24 = (v3165 - v2924)
   t25 = (v2824 + v2809)
   t26 = (v3181 + v2924)
   t27 = (v4310 & v4306)
   t28 = (v4312 + v4312)
   t29 = (v4306 + v4308)
   t30 = (v4327 - v4319)
   t31 = (v4347 & v4345)
   t32 = (v4335 & v4345)
   t33 = (v4337 & v4345)
   t34 = (v4376 >> 0x28)
   t35 = (v4385 >> 0x27)
   t36 = zext<?>(v4394)
   t37 = concat(0x0, (((~(v4411) & ~(v4415)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4419)
   t39 = zext<?>(v4435)
   t40 = zext<?>(v4444)
   t41 = zext<?>(v4453)
   t42 = (v4454 << 0x28)
   t43 = (v4462 | v4363)
   t44 = (v5282 ^ v5278)
   t45 = (v5284 * v5278)
   t46 = (v5295 >> 0x3c)
   t47 = (v5304 >> 0x20)
   t48 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t49 = (v5313 ^ v5291)
   t50 = (v5329 ^ v5327)
   t51 = (v5331 * v5327)
   t52 = (v5342 >> 0x3c)
   t53 = (v5351 >> 0x20)
   t54 = (v5353 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
   t55 = (v5320 * v5278)
   t56 = (v5360 ^ v5338)
   t57 = (v5371 * v5327)
   t58 = (v5367 ^ v5378)
   t59 = (v5391 ^ v5389)
   t60 = (v5393 * v5389)
   t61 = (v5404 >> 0x3c)
   t62 = (v5413 >> 0x20)
   t63 = (v5415 >> (zext<64>(extract<7:0>(v5406)) & 0x3f))
   t64 = (v5429 ^ v5382)
   t65 = (v5422 ^ v5400)
   t66 = (v5451 * v5389)
   t67 = (v5458 ^ v5378)
   t68 = (v5469 ^ v5462)
   t69 = (v5493 ^ v5491)
   t70 = (v5495 * v5491)
   t71 = (v5506 >> 0x3c)
   t72 = (v5515 >> 0x20)
   t73 = (v5517 >> (zext<64>(extract<7:0>(v5508)) & 0x3f))
   t74 = (v5524 ^ v5502)
   t75 = (v5531 * v5491)
   t76 = (v5538 ^ v5378)
   t77 = (v5549 ^ v5542)
   t78 = (v5631 | v5438)
   t79 = (v5633 | v5558)
   t80 = concat(0x0, ((v5652 == 1) ? 0x1 : 0x0))
   t81 = (v5660 ^ v5658)
   t82 = (v5662 * v5658)
   t83 = (v5673 >> 0x3c)
   t84 = (v5682 >> 0x20)
   t85 = (v5686 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
   t86 = zext<?>(v5715)
   t87 = (v5693 ^ v5684)
   t88 = (v5734 * v5658)
   t89 = (v5741 ^ v5378)
   t90 = (v5763 - v5270)
   t91 = (v5765 - v5627)
   t92 = (v5821 + v5773)
   t93 = (v5823 * v5716)
   t94 = (v5627 + v5849)
   t95 = (v5855 + v5857)
   t96 = (v5857 + v5270)
   t97 = -(v5878)
   t98 = (v5919 - v5849)
   t99 = (v5943 + v5935)
  t100 = (v6387 - v5849)
  t101 = (v6419 + v6411)
  t102 = (v6465 * v3339)
  t103 = (v6473 + v2805)
  t104 = (v6613 * v6615)
  t105 = (v6617 + v6621)
  t106 = zext<?>(v6663)
  t107 = zext<?>(v6666)
  t108 = (v6674 >> 0x17)
  t109 = concat(0x0, (((~(v6710) & ~(v6714)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6718)
  t111 = zext<?>(v6735)
  t112 = (v6727 << 0x17)
  t113 = (v6667 | v6743)
  t114 = (v6477 >> 0x2e)
  t115 = zext<?>(v6771)
  t116 = concat(0x0, (((~(v6789) & ~(v6793)) == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((v6809 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6813)
  t119 = zext<?>(v6821)
  t120 = zext<?>(v6829)
  t121 = (v6838 & v6750)
  t122 = (v6830 << 0x2e)
  t123 = (v6840 | v6847)
  t124 = (v6854 >>a 0x23)
  t125 = (v6861 - v6868)
  t126 = (v6870 + v6621)
  t127 = (v6621 - v6897)
  t128 = (v6919 - v6615)
  t129 = (v6921 + v4469)
  t130 = (v6937 * v3139)
  t131 = (v6911 - v7071)
  t132 = (v7086 * v5716)
  t133 = (v6901 - v6868)
  t134 = (v7109 - v7071)
  t135 = (v6939 + v7117)
  t136 = (v7136 - v7094)
  t137 = (v7197 * v3300)
  t138 = zext<?>(v7203)
  t139 = zext<?>(v7208)
  t140 = zext<?>(v7218)
  t141 = zext<?>(v7229)
  t142 = zext<?>(v7246)
  t143 = zext<?>(v7255)
  t144 = (v7263 >> 0x1b)
  t145 = zext<?>(v7272)
  t146 = zext<?>(v7275)
  t147 = concat(0x0, (((~(v7294) & ~(v7298)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7304)
  t149 = zext<?>(v7324)
  t150 = zext<?>(v7335)
  t151 = concat(0x0, (((~(v7370) & ~(v7374)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v7378)
  t153 = zext<?>(v7395)
  t154 = (v7387 << 0x1b)
  t155 = (v7256 | v7403)
  t156 = (v7199 >> 0x36)
  t157 = zext<?>(v7424)
  t158 = concat(0x0, (((~(v7442) & ~(v7446)) == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, ((v7462 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7466)
  t161 = zext<?>(v7474)
  t162 = zext<?>(v7482)
  t163 = concat(0x0, (((~(v7515) & ~(v7519)) == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((v7535 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7539)
  t166 = zext<?>(v7547)
  t167 = zext<?>(v7555)
  t168 = (v7410 & v7564)
  t169 = (v7556 << 0x36)
  t170 = (v7566 | v7573)
  t171 = (v7580 >>a 0x21)
  t172 = (v7589 + v7117)
  t173 = (v6897 + v6868)
  t174 = (v7621 + v7071)
  t175 = (v7613 - v7637)
  t176 = (v7629 + v7637)
  t177 = (v7671 + v7663)
  t178 = (v7695 | v5471)
  t179 = -(v7704)
  t180 = concat(extract<63:8>(v7663), 0x0)
  t181 = (v7697 | v5431)
  t182 = concat(0x0, ((v7752 == 0) ? 0x1 : 0x0))
  t183 = zext<?>(v7773)
  t184 = zext<?>(v7776)
  t185 = zext<?>(v7784)
  t186 = zext<?>(v7792)
  t187 = (v7800 * v7708)
  t188 = (v7807 + v7704)
  t189 = (v7871 * v7825)
  t190 = (v7892 | v7833)
  t191 = (v7937 * v7939)
  t192 = (v7939 - v7945)
  t193 = (v7947 * v7930)
  t194 = (v7941 - v7945)
  t195 = (v7959 - v7955)
  t196 = (v7955 + v7945)
  t197 = (v8188 - v8190)
  t198 = (v8192 - v8181)
  t199 = (v8210 + v8208)
  t200 = (v8212 * v7930)
  t201 = (v8190 - v8243)
  t202 = (v8245 + v8226)
  t203 = (v8261 - v8220)
  t204 = (v8277 + v8269)
  t205 = (v8220 + v8287)
  t206 = (v8326 * v8328)
  t207 = (v8287 - v8243)
  t208 = (v8243 + v8367)
  t209 = (v8373 - v8371)
  t210 = (v8367 + v8385)
  t211 = -(v8389)
  t212 = (v8391 * v7839)
  t213 = (v8253 - v8385)
  t214 = (v8403 - v8367)
  t215 = (v8411 - v8399)
  t216 = (v8429 + v8427)
  t217 = (v8385 + v8371)
  t218 = (v8443 + v8399)
  t219 = (v8478 + v5745)
  t220 = (v8480 * v8488)
  t221 = (v8494 - v8490)
  t222 = (v8510 - v8490)
  t223 = (v8530 + v8528)
  t224 = (v8490 + v3209)
  t225 = (v8556 + v8548)
  t226 = (v8651 * v8488)
  t227 = (v8641 - v8659)
  t228 = (v8683 + v8675)
  t229 = (v8705 + v8697)
  t230 = (v8735 + v8659)
  t231 = (v8775 + v8767)
  t232 = (v8777 + v6433)
  t233 = (v8933 * v8931)
  t234 = (v8939 >> 0x20)
  t235 = (v8948 >> 0x3c)
  t236 = (v8941 >> (zext<64>(extract<7:0>(v8950)) & 0x3f))
  t237 = (v8957 ^ v8935)
  t238 = (v8964 * v8931)
  t239 = (v8971 ^ v8929)
  t240 = concat(extract<63:8>(v8869), vip_ctx_208)
  t241 = (v8986 * v8975)
  t242 = (v8992 ^ v8929)
  t243 = (v8994 ^ v8988)
  t244 = (v9008 * v8975)
  t245 = (v9014 - v9010)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v2805)
  t331 = extract<55:48>(v2805)
  t332 = extract<47:40>(v2805)
  t333 = extract<39:32>(v2805)
  t334 = extract<31:24>(v2805)
  t335 = extract<23:16>(v2805)
  t336 = extract<15:8>(v2805)
  t337 = extract<63:56>(v2792)
  t338 = extract<55:48>(v2792)
  t339 = extract<47:40>(v2792)
  t340 = extract<39:32>(v2792)
  t341 = extract<31:24>(v2792)
  t342 = extract<23:16>(v2792)
  t343 = extract<15:8>(v2792)
  t344 = extract<31:0>((0x2 + v2976))
  t345 = (v2980 & 0x7ffffff)
  t346 = extract<63:56>(v2976)
  t347 = extract<55:48>(v2976)
  t348 = extract<47:40>(v2976)
  t349 = extract<39:32>(v2976)
  t350 = extract<31:24>(v2976)
  t351 = extract<23:16>(v2976)
  t352 = extract<15:8>(v2976)
  t353 = extract<63:56>(v3008)
  t354 = extract<55:48>(v3008)
  t355 = extract<47:40>(v3008)
  t356 = extract<39:32>(v3008)
  t357 = extract<31:24>(v3008)
  t358 = extract<23:16>(v3008)
  t359 = extract<15:8>(v3008)
  t360 = (v2985 - 0x2)
  t361 = (extract<31:0>(v3008) + extract<31:0>(v3041))
  t362 = extract<63:56>(v3070)
  t363 = extract<55:48>(v3070)
  t364 = extract<47:40>(v3070)
  t365 = extract<39:32>(v3070)
  t366 = extract<31:24>(v3070)
  t367 = extract<23:16>(v3070)
  t368 = extract<15:8>(v3070)
  t369 = (v3043 & 0x7ffffff)
  t370 = (extract<31:0>(v3104) & extract<31:0>(v3041))
  t371 = (v3106 + extract<31:0>(v3077))
  t372 = extract<63:56>(v3139)
  t373 = extract<55:48>(v3139)
  t374 = extract<47:40>(v3139)
  t375 = extract<39:32>(v3139)
  t376 = extract<31:24>(v3139)
  t377 = extract<23:16>(v3139)
  t378 = extract<15:8>(v3139)
  t379 = extract<63:56>(v3222)
  t380 = extract<55:48>(v3222)
  t381 = extract<47:40>(v3222)
  t382 = extract<39:32>(v3222)
  t383 = extract<31:24>(v3222)
  t384 = extract<23:16>(v3222)
  t385 = extract<15:8>(v3222)
  t386 = extract<63:56>(v3248)
  t387 = extract<55:48>(v3248)
  t388 = extract<47:40>(v3248)
  t389 = extract<39:32>(v3248)
  t390 = extract<31:24>(v3248)
  t391 = extract<23:16>(v3248)
  t392 = extract<15:8>(v3248)
  t393 = extract<63:56>(v3261)
  t394 = extract<55:48>(v3261)
  t395 = extract<47:40>(v3261)
  t396 = extract<39:32>(v3261)
  t397 = extract<31:24>(v3261)
  t398 = extract<23:16>(v3261)
  t399 = extract<15:8>(v3261)
  t400 = extract<63:56>(v3300)
  t401 = extract<55:48>(v3300)
  t402 = extract<47:40>(v3300)
  t403 = extract<39:32>(v3300)
  t404 = extract<31:24>(v3300)
  t405 = extract<23:16>(v3300)
  t406 = extract<15:8>(v3300)
  t407 = extract<63:56>(v3326)
  t408 = extract<55:48>(v3326)
  t409 = extract<47:40>(v3326)
  t410 = extract<39:32>(v3326)
  t411 = extract<31:24>(v3326)
  t412 = extract<23:16>(v3326)
  t413 = extract<15:8>(v3326)
  t414 = extract<63:56>(v3339)
  t415 = extract<55:48>(v3339)
  t416 = extract<47:40>(v3339)
  t417 = extract<39:32>(v3339)
  t418 = extract<31:24>(v3339)
  t419 = extract<23:16>(v3339)
  t420 = extract<15:8>(v3339)
  t421 = extract<63:56>(v3352)
  t422 = extract<55:48>(v3352)
  t423 = extract<47:40>(v3352)
  t424 = extract<39:32>(v3352)
  t425 = extract<31:24>(v3352)
  t426 = extract<23:16>(v3352)
  t427 = extract<15:8>(v3352)
  t428 = (extract<31:0>(v4387) & 0x6f34f2)
  t429 = (v4363 - v4356)
  t430 = (extract<31:0>(v4417) | v4394)
  t431 = (v4356 - v4349)
  t432 = (extract<31:0>(v4378) + zext<?>(v4429))
  t433 = (v4435 - v4419)
  t434 = (v4444 + 0xffb79a79)
  t435 = extract<63:56>(v4469)
  t436 = extract<55:48>(v4469)
  t437 = extract<47:40>(v4469)
  t438 = extract<39:32>(v4469)
  t439 = extract<31:24>(v4469)
  t440 = extract<23:16>(v4469)
  t441 = extract<15:8>(v4469)
  t442 = extract<63:56>(v5431)
  t443 = extract<55:48>(v5431)
  t444 = extract<47:40>(v5431)
  t445 = extract<39:32>(v5431)
  t446 = extract<31:24>(v5431)
  t447 = extract<23:16>(v5431)
  t448 = extract<15:8>(v5431)
  t449 = extract<63:56>(v5471)
  t450 = extract<55:48>(v5471)
  t451 = extract<47:40>(v5471)
  t452 = extract<39:32>(v5471)
  t453 = extract<31:24>(v5471)
  t454 = extract<23:16>(v5471)
  t455 = extract<15:8>(v5471)
  t456 = extract<63:56>(v5551)
  t457 = extract<55:48>(v5551)
  t458 = extract<47:40>(v5551)
  t459 = extract<39:32>(v5551)
  t460 = extract<31:24>(v5551)
  t461 = extract<23:16>(v5551)
  t462 = extract<15:8>(v5551)
  t463 = extract<63:56>(v5702)
  t464 = extract<55:48>(v5702)
  t465 = extract<47:40>(v5702)
  t466 = extract<39:32>(v5702)
  t467 = extract<31:24>(v5702)
  t468 = extract<23:16>(v5702)
  t469 = extract<15:8>(v5702)
  t470 = (extract<31:0>(v5656) & 0x1)
  t471 = extract<63:56>(v5716)
  t472 = extract<55:48>(v5716)
  t473 = extract<47:40>(v5716)
  t474 = extract<39:32>(v5716)
  t475 = extract<31:24>(v5715)
  t476 = extract<23:16>(v5715)
  t477 = extract<15:8>(v5715)
  t478 = extract<63:56>(v5745)
  t479 = extract<55:48>(v5745)
  t480 = extract<47:40>(v5745)
  t481 = extract<39:32>(v5745)
  t482 = extract<31:24>(v5745)
  t483 = extract<23:16>(v5745)
  t484 = extract<15:8>(v5745)
  t485 = extract<63:56>(v6433)
  t486 = extract<55:48>(v6433)
  t487 = extract<47:40>(v6433)
  t488 = extract<39:32>(v6433)
  t489 = extract<31:24>(v6433)
  t490 = extract<23:16>(v6433)
  t491 = extract<15:8>(v6433)
  t492 = extract<31:0>((v6477 + v6605))
  t493 = (v6663 & 0x7fffff)
  t494 = (0x2 - v6666)
  t495 = (extract<31:0>(v6676) + extract<31:0>(v6716))
  t496 = (0x7fffff & v6718)
  t497 = extract<31:0>(v6757)
  t498 = -(v6735)
  t499 = (v6718 & 0x7fffff)
  t500 = (extract<31:0>(v6811) & extract<31:0>(v6716))
  t501 = (v6813 | extract<31:0>(v6795))
  t502 = (v6821 + v6771)
  t503 = extract<63:56>(v6868)
  t504 = extract<55:48>(v6868)
  t505 = extract<47:40>(v6868)
  t506 = extract<39:32>(v6868)
  t507 = extract<31:24>(v6868)
  t508 = extract<23:16>(v6868)
  t509 = extract<15:8>(v6868)
  t510 = extract<63:56>(v7071)
  t511 = extract<55:48>(v7071)
  t512 = extract<47:40>(v7071)
  t513 = extract<39:32>(v7071)
  t514 = extract<31:24>(v7071)
  t515 = extract<23:16>(v7071)
  t516 = extract<15:8>(v7071)
  t517 = extract<63:56>(v7094)
  t518 = extract<55:48>(v7094)
  t519 = extract<47:40>(v7094)
  t520 = extract<39:32>(v7094)
  t521 = extract<31:24>(v7094)
  t522 = extract<23:16>(v7094)
  t523 = extract<15:8>(v7094)
  t524 = extract<63:56>(v7117)
  t525 = extract<55:48>(v7117)
  t526 = extract<47:40>(v7117)
  t527 = extract<39:32>(v7117)
  t528 = extract<31:24>(v7117)
  t529 = extract<23:16>(v7117)
  t530 = extract<15:8>(v7117)
  t531 = extract<31:0>(v7199)
  t532 = (v7203 & 0x7ffffff)
  t533 = (extract<31:0>(v7216) + extract<31:0>(v7199))
  t534 = (v7218 & 0x7ffffff)
  t535 = (v7218 + 0x2)
  t536 = (v7246 & 0x7ffffff)
  t537 = extract<31:0>(v7265)
  t538 = (v7272 & 0x7ffffff)
  t539 = (v7208 - v7229)
  t540 = (extract<31:0>(v7302) + extract<31:0>(v7300))
  t541 = extract<63:56>(v7305)
  t542 = extract<55:48>(v7305)
  t543 = extract<47:40>(v7305)
  t544 = extract<39:32>(v7305)
  t545 = extract<31:24>(v7304)
  t546 = extract<23:16>(v7304)
  t547 = extract<15:8>(v7304)
  t548 = (extract<31:0>(v7265) + v7304)
  t549 = (v7324 & 0x7ffffff)
  t550 = (0x2 - v7255)
  t551 = (v7324 + extract<31:0>(v7376))
  t552 = (0x7ffffff & v7378)
  t553 = (extract<31:0>(v7417) + extract<31:0>(v3070))
  t554 = (v7275 - v7335)
  t555 = (v7304 & 0x7ffffff)
  t556 = (extract<31:0>(v7464) & extract<31:0>(v7300))
  t557 = (v7466 | extract<31:0>(v7448))
  t558 = (v7474 + v7424)
  t559 = -(v7395)
  t560 = (v7378 & 0x7ffffff)
  t561 = (extract<31:0>(v7537) & extract<31:0>(v7376))
  t562 = (v7539 | extract<31:0>(v7521))
  t563 = (v7547 + v7482)
  t564 = ((v7752 == 0) ? 0x1 : 0x0)
  t565 = zext<?>(v7772)
  t566 = (v7773 & 0x4a)
  t567 = (v7776 & 0x1)
  t568 = (v7784 & 0x1)
  t569 = extract<63:56>(v7839)
  t570 = extract<55:48>(v7839)
  t571 = extract<47:40>(v7839)
  t572 = extract<39:32>(v7839)
  t573 = extract<63:56>(v8021)
  t574 = extract<55:48>(v8021)
  t575 = extract<47:40>(v8021)
  t576 = extract<39:32>(v8021)
  t577 = extract<31:24>(v8021)
  t578 = extract<23:16>(v8021)
  t579 = extract<15:8>(v8021)
  t580 = extract<63:56>(v7687)
  t581 = extract<55:48>(v7687)
  t582 = extract<47:40>(v7687)
  t583 = extract<39:32>(v7687)
  t584 = extract<31:24>(v7687)
  t585 = extract<23:16>(v7687)
  t586 = extract<15:8>(v7687)
  t587 = extract<63:56>(v7811)
  t588 = extract<55:48>(v7811)
  t589 = extract<47:40>(v7811)
  t590 = extract<39:32>(v7811)
  t591 = extract<31:24>(v7811)
  t592 = extract<23:16>(v7811)
  t593 = extract<15:8>(v7811)
  t594 = extract<63:56>(v7882)
  t595 = extract<55:48>(v7882)
  t596 = extract<47:40>(v7882)
  t597 = extract<39:32>(v7882)
  t598 = extract<31:24>(v7882)
  t599 = extract<23:16>(v7882)
  t600 = extract<15:8>(v7882)
  t601 = extract<63:56>(v7987)
  t602 = extract<55:48>(v7987)
  t603 = extract<47:40>(v7987)
  t604 = extract<39:32>(v7987)
  t605 = extract<31:24>(v7987)
  t606 = extract<23:16>(v7987)
  t607 = extract<15:8>(v7987)
  t608 = extract<63:56>(v8307)
  t609 = extract<55:48>(v8307)
  t610 = extract<47:40>(v8307)
  t611 = extract<39:32>(v8307)
  t612 = extract<31:24>(v8307)
  t613 = extract<23:16>(v8307)
  t614 = extract<15:8>(v8307)
  t615 = extract<63:56>(v8338)
  t616 = extract<55:48>(v8338)
  t617 = extract<47:40>(v8338)
  t618 = extract<39:32>(v8338)
  t619 = extract<31:24>(v8338)
  t620 = extract<23:16>(v8338)
  t621 = extract<15:8>(v8338)
  t622 = extract<63:56>(v8459)
  t623 = extract<55:48>(v8459)
  t624 = extract<47:40>(v8459)
  t625 = extract<39:32>(v8459)
  t626 = extract<31:24>(v8459)
  t627 = extract<23:16>(v8459)
  t628 = extract<15:8>(v8459)
  t629 = extract<63:56>(v8572)
  t630 = extract<55:48>(v8572)
  t631 = extract<47:40>(v8572)
  t632 = extract<39:32>(v8572)
  t633 = extract<31:24>(v8572)
  t634 = extract<23:16>(v8572)
  t635 = extract<15:8>(v8572)
  t636 = extract<63:56>(v8839)
  t637 = extract<55:48>(v8839)
  t638 = extract<47:40>(v8839)
  t639 = extract<39:32>(v8839)
  t640 = extract<31:24>(v8839)
  t641 = extract<23:16>(v8839)
  t642 = extract<15:8>(v8839)
  t643 = extract<63:56>(v8869)
  t644 = extract<55:48>(v8869)
  t645 = extract<47:40>(v8869)
  t646 = extract<39:32>(v8869)
  t647 = extract<31:24>(v8869)
  t648 = extract<23:16>(v8869)
  t649 = extract<15:8>(v8869)
  t650 = extract<7:0>(v9010)
  t651 = (0x2 * extract<7:0>(v9010))
  t652 = (0x3 * extract<7:0>(v9010))
  t653 = (0x4 * extract<7:0>(v9010))
  t654 = (0x5 * extract<7:0>(v9010))
  t655 = (0x6 * extract<7:0>(v9010))
  t656 = (0x7 * extract<7:0>(v9010))
  t657 = (0x8 * extract<7:0>(v9010))
  t658 = (0x9 * extract<7:0>(v9010))
  t659 = (0xa * extract<7:0>(v9010))
  t660 = (0xb * extract<7:0>(v9010))
  t661 = (0xc * extract<7:0>(v9010))
  t662 = (0xd * extract<7:0>(v9010))
  t663 = (0xe * extract<7:0>(v9010))
  t664 = (0xf * extract<7:0>(v9010))
  t665 = (0x10 * extract<7:0>(v9010))
  t666 = (0x11 * extract<7:0>(v9010))
  t667 = (0x12 * extract<7:0>(v9010))
  t668 = (0x13 * extract<7:0>(v9010))
  t669 = (0x14 * extract<7:0>(v9010))
  t670 = (0x15 * extract<7:0>(v9010))
  t671 = (0x16 * extract<7:0>(v9010))
  t672 = (0x17 * extract<7:0>(v9010))
  t673 = (0x18 * extract<7:0>(v9010))
  t674 = (0x19 * extract<7:0>(v9010))
  t675 = (0x1a * extract<7:0>(v9010))
  t676 = (0x1b * extract<7:0>(v9010))
  t677 = (0x1c * extract<7:0>(v9010))
  t678 = (0x1d * extract<7:0>(v9010))
  t679 = (0x1e * extract<7:0>(v9010))
  t680 = (0x1f * extract<7:0>(v9010))
  t681 = (0x20 * extract<7:0>(v9010))
  t682 = (0x21 * extract<7:0>(v9010))
  t683 = (0x22 * extract<7:0>(v9010))
  t684 = (0x23 * extract<7:0>(v9010))
  t685 = (0x24 * extract<7:0>(v9010))
  t686 = (0x25 * extract<7:0>(v9010))
  t687 = (0x26 * extract<7:0>(v9010))
  t688 = (0x27 * extract<7:0>(v9010))
  t689 = (0x28 * extract<7:0>(v9010))
  t690 = (0x29 * extract<7:0>(v9010))
  t691 = (0x2a * extract<7:0>(v9010))
  t692 = (0x2b * extract<7:0>(v9010))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140226e8c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142679e74: mov rbp, rsp
    rbp = v2770;

    // 0x142679e7e: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142679e83: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142679e98: imul rcx, rsi
    rcx = t1;

    // 0x142679e9c: mov r11, rcx
    r11 = v2805;

    // 0x142679ed3: mov r8, rdx
    r8 = v2862;

    // 0x142679ee4: imul rdx, rsi
    rdx = t2;

    // 0x142679ee8: mov rdi, rsi
    rdi = v2792;

    // 0x142679ef9: add rcx, rdx
    rcx = t3;

    // 0x142679efc: lea rdx, [rcx + rbp]
    rdx = t4;

    // 0x142679f00: add rdx, -0x178
    rdx = t5;

    // 0x142679f07: sub rdx, rax
    rdx = t6;

    // 0x142679f0a: imul rdx, r8
    rdx = v2916;

    // 0x142679f33: mov rbx, r8
    rbx = v2959;

    // 0x142679f44: imul r8, rdi
    r8 = t7;

    // 0x142679f48: lea r10d, [r8 + 2]
    r10 = t8;

    // 0x142679f51: and r10d, esi
    r10 = t9;

    // 0x142679f54: mov rdi, r8
    rdi = v2976;

    // 0x142679f57: mov r9, r8
    r9 = v2976;

    // 0x142679f61: shr rdi, 0x1b
    rdi = t10;

    // 0x142679f6f: setb sil
    rsi = t11;

    // 0x142679f73: add edi, esi
    rdi = t12;

    // 0x142679f75: mov r8, rdi
    r8 = v3044;

    // 0x142679f78: shl r8, 0x1b
    r8 = t13;

    // 0x142679f7c: or r10, r8
    r10 = t14;

    // 0x142679f7f: mov r8, r9
    r8 = v2995;

    // 0x142679f82: shr r8, 0x36
    r8 = t15;

    // 0x142679f86: mov r9, r8
    r9 = v3070;

    // 0x142679f99: sete r8b
    r8 = t16;

    // 0x142679f9d: and r8d, esi
    r8 = t17;

    // 0x142679fa0: add r8d, r9d
    r8 = t18;

    // 0x142679fa3: shl r8, 0x36
    r8 = t19;

    // 0x142679fb1: and r10, rsi
    r10 = t20;

    // 0x142679fb4: or r10, r8
    r10 = t21;

    // 0x142679fbb: add rcx, r10
    rcx = t22;

    // 0x142679fbe: sub rcx, rax
    rcx = t23;

    // 0x142679fc1: sub rcx, rdx
    rcx = t24;

    // 0x142679fc4: add rax, r11
    rax = t25;

    // 0x142679fc7: add rax, rdx
    rax = t26;

    // 0x142679fce: add rax, rcx
    rax = v3189;

    // 0x142679fd1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142679fdc: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142679ff4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14267a000: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14267a00c: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14267a01b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14267a02a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14267a039: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14267a048: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14267a057: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14267a066: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14267a098: mov rax, rdx
    rax = v3274;

    // 0x14267a0a1: mov r15, rax
    r15 = v3382;

    // 0x14267a0b2: mov r8, r11
    r8 = v3367;

    // 0x14267a0b5: xor r8, rdi
    r8 = v3411;

    // 0x14267a0bc: mov rcx, r8
    rcx = v3422;

    // 0x14267a0c3: mov rax, r8
    rax = v3422;

    // 0x14267a0eb: mov r8, r11
    r8 = v3367;

    // 0x14267a0ee: xor r8, rsi
    r8 = v3472;

    // 0x14267a0f5: mov rcx, r8
    rcx = v3483;

    // 0x14267a0fc: mov rdx, r8
    rdx = v3483;

    // 0x14267a103: shr rdx, cl
    rdx = v3498;

    // 0x14267a13b: mov r8, r11
    r8 = v3367;

    // 0x14267a13e: xor r8, rax
    r8 = v3569;

    // 0x14267a145: mov rcx, r8
    rcx = v3580;

    // 0x14267a14c: mov r10, r8
    r10 = v3580;

    // 0x14267a19b: mov rsi, r11
    rsi = v3367;

    // 0x14267a19e: xor rsi, rax
    rsi = v3686;

    // 0x14267a1a5: mov rcx, rsi
    rcx = v3697;

    // 0x14267a1ac: mov r8, rsi
    r8 = v3697;

    // 0x14267a1fe: mov r10, r11
    r10 = v3367;

    // 0x14267a201: xor r10, r8
    r10 = v3807;

    // 0x14267a208: mov rcx, r10
    rcx = v3818;

    // 0x14267a20f: mov rax, r10
    rax = v3818;

    // 0x14267a237: mov rdi, r11
    rdi = v3367;

    // 0x14267a23a: mov r8, r11
    r8 = v3367;

    // 0x14267a23d: xor r8, rsi
    r8 = v3868;

    // 0x14267a244: mov rcx, r8
    rcx = v3881;

    // 0x14267a24b: mov rdx, r8
    rdx = v3881;

    // 0x14267a269: mov r8, r11
    r8 = v3367;

    // 0x14267a270: xor r8, rsi
    r8 = v3928;

    // 0x14267a277: mov rcx, r8
    rcx = v3950;

    // 0x14267a27e: mov r10, r8
    r10 = v3950;

    // 0x14267a2b9: imul r9, rax
    r9 = v3453;

    // 0x14267a2c4: mov rsi, r8
    rsi = v4050;

    // 0x14267a2d4: mov r13, qword ptr [rbp - 0x20]
    r13 = v2862;

    // 0x14267a2d8: imul rsi, r13
    rsi = v4064;

    // 0x14267a2ea: or r11, rcx
    r11 = v3981;

    // 0x14267a2fb: xor rdi, r11
    rdi = v4115;

    // 0x14267a302: mov rcx, rdi
    rcx = v4124;

    // 0x14267a310: mov r12, rdi
    r12 = v4124;

    // 0x14267a33c: imul r15, rax
    r15 = v3849;

    // 0x14267a340: mov rbx, rax
    rbx = v4196;

    // 0x14267a35a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3274;

    // 0x14267a377: mov r8, qword ptr [rbp - 0x28]
    r8 = v2959;

    // 0x14267a388: add rsi, rax
    rsi = v4290;

    // 0x14267a395: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3261;

    // 0x14267a399: mov rax, rdi
    rax = v4308;

    // 0x14267a39c: and rax, rcx
    rax = t27;

    // 0x14267a39f: add rax, rax
    rax = t28;

    // 0x14267a3a2: add rcx, rdi
    rcx = t29;

    // 0x14267a3a5: mov rdx, rcx
    rdx = v4327;

    // 0x14267a3a8: sub rcx, rax
    rcx = t30;

    // 0x14267a3b5: mov r10, rdi
    r10 = v4308;

    // 0x14267a3b8: and r10, rax
    r10 = t31;

    // 0x14267a3bb: and rdx, rax
    rdx = t32;

    // 0x14267a3be: and rcx, rax
    rcx = t33;

    // 0x14267a3c5: mov r12, r8
    r12 = v4275;

    // 0x14267a3c8: mov r8, rdi
    r8 = v4308;

    // 0x14267a3cb: shr r8, 0x28
    r8 = t34;

    // 0x14267a3cf: mov rax, rdi
    rax = v4308;

    // 0x14267a3d2: shr rax, 0x27
    rax = t35;

    // 0x14267a3d6: and eax, 0x6f34f2
    rax = t36;

    // 0x14267a3e1: seta r11b
    r11 = t37;

    // 0x14267a3e5: or r11d, eax
    r11 = t38;

    // 0x14267a3eb: adc r8d, 0
    r8 = t39;

    // 0x14267a3ef: sub r8d, r11d
    r8 = t40;

    // 0x14267a3f2: add r8d, 0xffb79a79
    r8 = t41;

    // 0x14267a3f9: shl r8, 0x28
    r8 = t42;

    // 0x14267a3fd: or r8, rcx
    r8 = t43;

    // 0x14267a411: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3382;

    // 0x14267a425: imul rcx, qword ptr [rbp - 0x60]
    rcx = v4508;

    // 0x14267a471: imul r8, rbx
    r8 = v4574;

    // 0x14267a478: mov r9, r13
    r9 = v4072;

    // 0x14267a47b: imul rdx, r13
    rdx = v4547;

    // 0x14267a48c: mov rdi, r8
    rdi = v4629;

    // 0x14267a4a9: mov r13, r14
    r13 = v2794;

    // 0x14267a4bc: imul rdx, r9
    rdx = v4669;

    // 0x14267a4f7: mov rbx, r12
    rbx = v4374;

    // 0x14267a4fe: add rax, r9
    rax = v4734;

    // 0x14267a512: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3235;

    // 0x14267a519: mov rax, r8
    rax = v4769;

    // 0x14267a523: mov rcx, rax
    rcx = v4780;

    // 0x14267a52a: mov r10, rax
    r10 = v4780;

    // 0x14267a541: mov r11, r8
    r11 = v4769;

    // 0x14267a54b: mov rcx, r11
    rcx = v4827;

    // 0x14267a552: mov r9, r11
    r9 = v4827;

    // 0x14267a574: mov r11, r8
    r11 = v4769;

    // 0x14267a57e: mov rcx, r11
    rcx = v4889;

    // 0x14267a585: mov r12, r11
    r12 = v4889;

    // 0x14267a5bd: mov r11, r8
    r11 = v4769;

    // 0x14267a5c7: mov rcx, r11
    rcx = v4966;

    // 0x14267a5ce: mov r12, r11
    r12 = v4966;

    // 0x14267a612: mov r11, r8
    r11 = v4769;

    // 0x14267a61c: mov rcx, r11
    rcx = v5075;

    // 0x14267a623: mov r12, r11
    r12 = v5075;

    // 0x14267a65b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3367;

    // 0x14267a65f: mov r9, rbx
    r9 = v5153;

    // 0x14267a662: xor r9, rax
    r9 = v5151;

    // 0x14267a669: mov rcx, r9
    rcx = v5164;

    // 0x14267a670: mov r11, r9
    r11 = v5164;

    // 0x14267a67a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4080;

    // 0x14267a69f: sub r11, rdx
    r11 = v5237;

    // 0x14267a6af: imul r8, qword ptr [rbp - 0x60]
    r8 = v5258;

    // 0x14267a6b4: add r8, rdx
    r8 = v5266;

    // 0x14267a6c1: mov r15, qword ptr [rbp - 0x18]
    r15 = v3261;

    // 0x14267a6c5: mov rdi, r15
    rdi = v5280;

    // 0x14267a6c8: xor rdi, r9
    rdi = t44;

    // 0x14267a6cb: imul rdi, r9
    rdi = t45;

    // 0x14267a6cf: mov rcx, rdi
    rcx = v5291;

    // 0x14267a6d2: shr rcx, 0x3c
    rcx = t46;

    // 0x14267a6d6: mov rdx, rdi
    rdx = v5291;

    // 0x14267a6d9: shr rdx, 0x20
    rdx = t47;

    // 0x14267a6dd: shr rdx, cl
    rdx = t48;

    // 0x14267a6e0: xor rdx, rdi
    rdx = t49;

    // 0x14267a6ed: mov r11, r15
    r11 = v5280;

    // 0x14267a6f0: xor r11, r10
    r11 = t50;

    // 0x14267a6f3: imul r11, r10
    r11 = t51;

    // 0x14267a6f7: mov rcx, r11
    rcx = v5338;

    // 0x14267a6fa: shr rcx, 0x3c
    rcx = t52;

    // 0x14267a6fe: mov rdi, r11
    rdi = v5338;

    // 0x14267a701: shr rdi, 0x20
    rdi = t53;

    // 0x14267a705: shr rdi, cl
    rdi = t54;

    // 0x14267a708: imul rdx, r9
    rdx = t55;

    // 0x14267a70c: xor rdi, r11
    rdi = t56;

    // 0x14267a70f: imul rdi, r10
    rdi = t57;

    // 0x14267a713: xor rdx, rdi
    rdx = t58;

    // 0x14267a720: mov r10, r15
    r10 = v5280;

    // 0x14267a723: xor r10, r9
    r10 = t59;

    // 0x14267a726: imul r10, r9
    r10 = t60;

    // 0x14267a72a: mov rcx, r10
    rcx = v5400;

    // 0x14267a72d: shr rcx, 0x3c
    rcx = t61;

    // 0x14267a731: mov r11, r10
    r11 = v5400;

    // 0x14267a734: shr r11, 0x20
    r11 = t62;

    // 0x14267a738: shr r11, cl
    r11 = t63;

    // 0x14267a745: xor rax, rdx
    rax = t64;

    // 0x14267a748: mov r14, rax
    r14 = v5431;

    // 0x14267a752: xor r11, r10
    r11 = t65;

    // 0x14267a755: imul r11, r9
    r11 = t66;

    // 0x14267a759: xor r11, rdi
    r11 = t67;

    // 0x14267a766: xor rax, r11
    rax = t68;

    // 0x14267a769: mov r11, rax
    r11 = v5471;

    // 0x14267a77d: mov r9, r15
    r9 = v5280;

    // 0x14267a780: xor r9, rdx
    r9 = t69;

    // 0x14267a783: imul r9, rdx
    r9 = t70;

    // 0x14267a787: mov rcx, r9
    rcx = v5502;

    // 0x14267a78a: shr rcx, 0x3c
    rcx = t71;

    // 0x14267a78e: mov r10, r9
    r10 = v5502;

    // 0x14267a791: shr r10, 0x20
    r10 = t72;

    // 0x14267a795: shr r10, cl
    r10 = t73;

    // 0x14267a798: xor r10, r9
    r10 = t74;

    // 0x14267a79b: imul r10, rdx
    r10 = t75;

    // 0x14267a79f: xor r10, rdi
    r10 = t76;

    // 0x14267a7ac: xor rax, r10
    rax = t77;

    // 0x14267a7af: mov r9, rax
    r9 = v5551;

    // 0x14267a7cb: mov r12, qword ptr [rbp - 0x20]
    r12 = v2862;

    // 0x14267a7e3: imul rdx, rax
    rdx = v5619;

    // 0x14267a7e7: mov rcx, r11
    rcx = v5478;

    // 0x14267a7ea: or rcx, r14
    rcx = t78;

    // 0x14267a7ef: or rcx, r9
    rcx = t79;

    // 0x14267a7f2: sete al
    rax = t80;

    // 0x14267a7f5: mov r14, rax
    r14 = v5654;

    // 0x14267a802: mov r10, r15
    r10 = v5280;

    // 0x14267a805: xor r10, r9
    r10 = t81;

    // 0x14267a808: imul r10, r9
    r10 = t82;

    // 0x14267a80c: mov rcx, r10
    rcx = v5669;

    // 0x14267a80f: shr rcx, 0x3c
    rcx = t83;

    // 0x14267a813: mov rax, r10
    rax = v5669;

    // 0x14267a816: mov r11, r10
    r11 = v5669;

    // 0x14267a819: shr rax, 0x20
    rax = t84;

    // 0x14267a81d: shr rax, cl
    rax = t85;

    // 0x14267a82a: mov r10, qword ptr [rbp - 0x50]
    r10 = v4469;

    // 0x14267a832: and r14d, r12d
    r14 = t86;

    // 0x14267a839: xor rax, r11
    rax = t87;

    // 0x14267a83c: imul rax, r9
    rax = t88;

    // 0x14267a840: xor rax, rdi
    rax = t89;

    // 0x14267a84a: mov rsi, rax
    rsi = v5745;

    // 0x14267a84d: sub rsi, r8
    rsi = t90;

    // 0x14267a850: sub rsi, rdx
    rsi = t91;

    // 0x14267a85d: mov r11, rbx
    r11 = v5153;

    // 0x14267a860: xor r11, r9
    r11 = v5781;

    // 0x14267a867: mov rcx, r11
    rcx = v5792;

    // 0x14267a86e: mov r10, r11
    r10 = v5792;

    // 0x14267a882: add rdi, rsi
    rdi = t92;

    // 0x14267a890: imul rdi, r14
    rdi = t93;

    // 0x14267a894: mov rax, qword ptr [rbp - 0xc0]
    rax = v3209;

    // 0x14267a89f: lea r9, [rdx + rdi]
    r9 = t94;

    // 0x14267a8a3: add rsi, r9
    rsi = t95;

    // 0x14267a8a9: mov r13, qword ptr [rbp - 0x28]
    r13 = v2959;

    // 0x14267a8b0: add r9, r8
    r9 = t96;

    // 0x14267a8b3: neg r9
    r9 = t97;

    // 0x14267a8c7: sub r10, rdi
    r10 = t98;

    // 0x14267a8ca: sub r10, r9
    r10 = v5927;

    // 0x14267a8d7: add r14, r10
    r14 = t99;

    // 0x14267a8f6: mov r11, rbx
    r11 = v5955;

    // 0x14267a8f9: xor r11, r10
    r11 = v5959;

    // 0x14267a900: mov rcx, r11
    rcx = v5970;

    // 0x14267a907: mov r15, r11
    r15 = v5970;

    // 0x14267a91e: mov r11, rbx
    r11 = v5955;

    // 0x14267a921: xor r11, r12
    r11 = v6006;

    // 0x14267a928: mov rcx, r11
    rcx = v6017;

    // 0x14267a92f: mov rax, r11
    rax = v6017;

    // 0x14267a944: add rsi, r9
    rsi = v5859;

    // 0x14267a947: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4196;

    // 0x14267a956: add rsi, r14
    rsi = v6061;

    // 0x14267a97a: mov r15, rbx
    r15 = v5955;

    // 0x14267a97d: xor r15, r11
    r15 = v6127;

    // 0x14267a984: mov rcx, r15
    rcx = v6138;

    // 0x14267a98b: mov r12, r15
    r12 = v6138;

    // 0x14267a992: shr r12, cl
    r12 = v6153;

    // 0x14267a9c0: mov r12, rbx
    r12 = v5955;

    // 0x14267a9c3: xor r12, r11
    r12 = v6211;

    // 0x14267a9ca: mov rcx, r12
    rcx = v6222;

    // 0x14267a9d1: mov r13, r12
    r13 = v6222;

    // 0x14267aa00: mov r11, rcx
    r11 = v6290;

    // 0x14267aa11: xor rbx, r10
    rbx = v6310;

    // 0x14267aa18: mov rcx, rbx
    rcx = v6319;

    // 0x14267aa1f: mov r15, rbx
    r15 = v6319;

    // 0x14267aa3a: mov rax, r15
    rax = v6359;

    // 0x14267aa43: sub rax, rdi
    rax = t100;

    // 0x14267aa46: sub rax, r9
    rax = v6395;

    // 0x14267aa49: sub rax, r14
    rax = v6403;

    // 0x14267aa56: add rcx, rax
    rcx = t101;

    // 0x14267aa5d: add rcx, rsi
    rcx = v6093;

    // 0x14267aa6e: mov r12, qword ptr [rbp - 0x98]
    r12 = v4657;

    // 0x14267aa85: imul rax, qword ptr [rbp - 0x88]
    rax = t102;

    // 0x14267aa8d: add rax, qword ptr [rbp - 0x70]
    rax = t103;

    // 0x14267aa9b: mov r8, qword ptr [rbp - 0x10]
    r8 = v3367;

    // 0x14267aa9f: mov rdi, r8
    rdi = v6487;

    // 0x14267aaa2: xor rdi, rdx
    rdi = v6485;

    // 0x14267aaa9: mov rcx, rdi
    rcx = v6498;

    // 0x14267aab0: mov rsi, rdi
    rsi = v6498;

    // 0x14267aac7: xor r8, rdi
    r8 = v6534;

    // 0x14267aace: mov rcx, r8
    rcx = v6543;

    // 0x14267aad5: mov r9, r8
    r9 = v6543;

    // 0x14267ab11: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x14267ab15: imul r14, r13
    r14 = t104;

    // 0x14267ab23: add r14, r15
    r14 = t105;

    // 0x14267ab3f: lea edi, [rax + rdx]
    rdi = t106;

    // 0x14267ab42: and edi, esi
    rdi = t107;

    // 0x14267ab44: mov r9, rax
    r9 = v6477;

    // 0x14267ab47: shr r9, 0x17
    r9 = t108;

    // 0x14267ab4b: mov r10, rdx
    r10 = v6605;

    // 0x14267ab5d: seta bl
    rbx = t109;

    // 0x14267ab60: add r9d, ebx
    r9 = t110;

    // 0x14267ab63: add r10d, r9d
    r10 = t110;

    // 0x14267ab66: and esi, r10d
    rsi = t111;

    // 0x14267ab69: shl r10, 0x17
    r10 = t112;

    // 0x14267ab6d: or rdi, r10
    rdi = t113;

    // 0x14267ab70: shr rax, 0x2e
    rax = t114;

    // 0x14267ab78: add edx, eax
    rdx = t115;

    // 0x14267ab7f: seta al
    rax = t116;

    // 0x14267ab8c: sete r8b
    r8 = t117;

    // 0x14267ab90: and r8d, ebx
    r8 = t118;

    // 0x14267ab93: or r8d, eax
    r8 = t119;

    // 0x14267ab96: add r8d, edx
    r8 = t120;

    // 0x14267aba3: and rsi, rdi
    rsi = t121;

    // 0x14267aba6: shl r8, 0x2e
    r8 = t122;

    // 0x14267abaa: or rsi, r8
    rsi = t123;

    // 0x14267abad: sar rsi, cl
    rsi = t124;

    // 0x14267abb0: lea r10, [r14 + r13]
    r10 = v6615;

    // 0x14267abb4: sub rsi, r10
    rsi = t125;

    // 0x14267abbb: add rsi, r15
    rsi = t126;

    // 0x14267abbe: imul rsi, qword ptr [rbp - 0x60]
    rsi = v6889;

    // 0x14267abc3: sub r15, rsi
    r15 = t127;

    // 0x14267abc6: mov r11, r15
    r11 = v6901;

    // 0x14267abc9: sub r11, r14
    r11 = v6909;

    // 0x14267abcc: mov rbx, r11
    rbx = v6911;

    // 0x14267abcf: sub rbx, r13
    rbx = t128;

    // 0x14267abd2: add rbx, qword ptr [rbp - 0x50]
    rbx = t129;

    // 0x14267abe0: imul r13, qword ptr [rbp - 0x80]
    r13 = t130;

    // 0x14267abef: mov r9, qword ptr [rbp - 0x10]
    r9 = v3367;

    // 0x14267abf3: mov rdi, r9
    rdi = v6945;

    // 0x14267abf6: xor rdi, rax
    rdi = v6943;

    // 0x14267abfd: mov rcx, rdi
    rcx = v6956;

    // 0x14267ac04: mov rdx, rdi
    rdx = v6956;

    // 0x14267ac1b: xor r9, rdi
    r9 = v6992;

    // 0x14267ac22: mov rcx, r9
    rcx = v7001;

    // 0x14267ac29: mov r8, r9
    r8 = v7001;

    // 0x14267ac5b: imul rbx, qword ptr [rbp - 0x38]
    rbx = v6929;

    // 0x14267ac64: sub r11, rbx
    r11 = t131;

    // 0x14267ac67: imul r11, qword ptr [rbp - 0x18]
    r11 = t132;

    // 0x14267ac70: sub r15, r10
    r15 = t133;

    // 0x14267ac73: sub r15, rbx
    r15 = t134;

    // 0x14267ac7a: add r13, r15
    r13 = t135;

    // 0x14267ac7d: sub r13, r11
    r13 = t136;

    // 0x14267ac85: mov rax, qword ptr [rbp - 0x48]
    rax = v6071;

    // 0x14267ac89: or rax, qword ptr [rbp - 0x20]
    rax = v6290;

    // 0x14267aca5: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t137;

    // 0x14267acad: mov edi, edx
    rdi = t138;

    // 0x14267acb4: and edi, ebx
    rdi = t139;

    // 0x14267acb6: mov rax, qword ptr [rbp - 0x130]
    rax = v2976;

    // 0x14267acbd: add eax, edx
    rax = t140;

    // 0x14267acbf: mov r9d, eax
    r9 = t140;

    // 0x14267acc2: and r9d, ebx
    r9 = t141;

    // 0x14267accb: add eax, r8d
    rax = t142;

    // 0x14267acce: and eax, ebx
    rax = t143;

    // 0x14267acd0: mov rcx, rdx
    rcx = v7199;

    // 0x14267acd3: shr rcx, 0x1b
    rcx = t144;

    // 0x14267acd7: mov r15d, ecx
    r15 = t145;

    // 0x14267acda: and r15d, ebx
    r15 = t146;

    // 0x14267ace9: seta r14b
    r14 = t147;

    // 0x14267aced: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3008;

    // 0x14267acf1: add edi, r14d
    rdi = t148;

    // 0x14267acf8: add ecx, edi
    rcx = t149;

    // 0x14267acfa: mov edi, ecx
    rdi = t149;

    // 0x14267acfc: and edi, r11d
    rdi = t150;

    // 0x14267acff: mov rbx, r8
    rbx = v7063;

    // 0x14267ad12: seta r9b
    r9 = t151;

    // 0x14267ad16: add ecx, r9d
    rcx = t152;

    // 0x14267ad19: add ebx, ecx
    rbx = t152;

    // 0x14267ad1b: and r11d, ebx
    r11 = t153;

    // 0x14267ad1e: shl rbx, 0x1b
    rbx = t154;

    // 0x14267ad22: or rax, rbx
    rax = t155;

    // 0x14267ad25: shr rdx, 0x36
    rdx = t156;

    // 0x14267ad29: add edx, dword ptr [rbp - 0x138]
    rdx = t157;

    // 0x14267ad34: seta bl
    rbx = t158;

    // 0x14267ad40: sete dil
    rdi = t159;

    // 0x14267ad44: and edi, r14d
    rdi = t160;

    // 0x14267ad47: or edi, ebx
    rdi = t161;

    // 0x14267ad49: add edi, edx
    rdi = t162;

    // 0x14267ad4f: add r8d, edi
    r8 = t162;

    // 0x14267ad57: seta dl
    rdx = t163;

    // 0x14267ad62: sete dil
    rdi = t164;

    // 0x14267ad66: and edi, r9d
    rdi = t165;

    // 0x14267ad69: or edi, edx
    rdi = t166;

    // 0x14267ad6b: add edi, r8d
    rdi = t167;

    // 0x14267ad78: and rax, rcx
    rax = t168;

    // 0x14267ad7b: shl rdi, 0x36
    rdi = t169;

    // 0x14267ad7f: or rax, rdi
    rax = t170;

    // 0x14267ad85: sar rax, cl
    rax = t171;

    // 0x14267ad88: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4610;

    // 0x14267ad8f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4748;

    // 0x14267ad96: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5022;

    // 0x14267ada1: add rax, qword ptr [rbp - 0x78]
    rax = t172;

    // 0x14267ada5: add rsi, qword ptr [rbp - 0x70]
    rsi = t173;

    // 0x14267ada9: add rsi, qword ptr [rbp - 0x50]
    rsi = t174;

    // 0x14267adad: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7094;

    // 0x14267adb1: sub rax, rcx
    rax = t175;

    // 0x14267adb4: add rsi, rcx
    rsi = t176;

    // 0x14267adb7: sub rax, r13
    rax = v7639;

    // 0x14267adba: add rsi, r13
    rsi = v7647;

    // 0x14267adc7: add r10, rsi
    r10 = t177;

    // 0x14267adca: mov r11, qword ptr [rbp - 0x10]
    r11 = v7158;

    // 0x14267add2: add r10, rax
    r10 = v7673;

    // 0x14267add5: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5551;

    // 0x14267addc: or r9, qword ptr [rbp - 0xe0]
    r9 = t178;

    // 0x14267ade3: mov r8, qword ptr [rbp - 0x158]
    r8 = v3222;

    // 0x14267adea: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5195;

    // 0x14267adf1: sub rcx, r8
    rcx = t179;

    // 0x14267adfe: mov sil, byte ptr [rbp - 1]
    rsi = t180;

    // 0x14267ae0d: or r9, qword ptr [rbp - 0xe8]
    r9 = t181;

    // 0x14267ae14: setne bl
    rbx = t182;

    // 0x14267ae1d: or bl, sil
    rbx = t182;

    // 0x14267ae20: movzx esi, bl
    rsi = t183;

    // 0x14267ae23: and esi, edi
    rsi = t184;

    // 0x14267ae25: and esi, dword ptr [rbp - 0x8c]
    rsi = t185;

    // 0x14267ae2b: and esi, dword ptr [rbp - 0x90]
    rsi = t186;

    // 0x14267ae31: or rsi, r11
    rsi = v7793;

    // 0x14267ae34: imul rsi, rcx
    rsi = t187;

    // 0x14267ae38: add rsi, r8
    rsi = t188;

    // 0x14267ae3b: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3313;

    // 0x14267ae45: mov r8, qword ptr [rbp - 0x160]
    r8 = v3248;

    // 0x14267ae4c: sub r8, rdi
    r8 = v7823;

    // 0x14267ae4f: mov rax, qword ptr [rbp - 0x18]
    rax = v5716;

    // 0x14267ae53: mov r9, rax
    r9 = v7833;

    // 0x14267ae56: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5894;

    // 0x14267ae5a: or r9, rcx
    r9 = v7835;

    // 0x14267ae61: or rdx, r9
    rdx = v7839;

    // 0x14267ae64: or rdx, qword ptr [rbp - 0x20]
    rdx = v7857;

    // 0x14267ae68: or rdx, qword ptr [rbp - 0x48]
    rdx = v7864;

    // 0x14267ae6c: imul rdx, r8
    rdx = t189;

    // 0x14267ae70: add rdx, rdi
    rdx = v7878;

    // 0x14267ae73: mov r8, rcx
    r8 = v7837;

    // 0x14267ae76: or r8, qword ptr [rbp - 0x38]
    r8 = v5599;

    // 0x14267ae7a: mov r13, qword ptr [rbp - 0x150]
    r13 = v3554;

    // 0x14267ae81: mov r9, r13
    r9 = v7899;

    // 0x14267ae84: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3768;

    // 0x14267ae8b: or r9, rcx
    r9 = v7903;

    // 0x14267ae8e: or r8, rax
    r8 = t190;

    // 0x14267ae91: mov rdi, r8
    rdi = v7912;

    // 0x14267ae94: mov rax, qword ptr [rbp - 0x148]
    rax = v3655;

    // 0x14267ae9b: or rdi, rax
    rdi = v7919;

    // 0x14267ae9e: or rdi, r9
    rdi = v7923;

    // 0x14267aeab: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3300;

    // 0x14267aeb2: imul rbx, r9
    rbx = t191;

    // 0x14267aeb6: mov r14, qword ptr [rbp - 0x88]
    r14 = v3339;

    // 0x14267aebd: sub r9, r14
    r9 = t192;

    // 0x14267aec0: imul r9, rdi
    r9 = t193;

    // 0x14267aec4: sub rbx, r14
    rbx = t194;

    // 0x14267aec7: sub rbx, r9
    rbx = t195;

    // 0x14267aeca: add r9, r14
    r9 = t196;

    // 0x14267aed1: add rbx, r9
    rbx = v7975;

    // 0x14267aee9: mov r12, qword ptr [rbp - 0x118]
    r12 = v5131;

    // 0x14267aef4: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x14267aefb: mov r14, qword ptr [rbp - 0x28]
    r14 = v6433;

    // 0x14267af1e: mov rdx, rcx
    rdx = v7903;

    // 0x14267af23: mov rcx, r13
    rcx = v7899;

    // 0x14267af2e: or r9, r8
    r9 = v7912;

    // 0x14267af43: add rcx, r11
    rcx = v7999;

    // 0x14267af62: add r9, rdx
    r9 = v8134;

    // 0x14267af65: mov r10, qword ptr [rbp - 0x10]
    r10 = v7158;

    // 0x14267af6d: add r9, rcx
    r9 = v8124;

    // 0x14267af82: mov r8, qword ptr [rbp - 0x98]
    r8 = v4657;

    // 0x14267af8c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3326;

    // 0x14267af93: mov rax, qword ptr [rbp - 0xa8]
    rax = v3274;

    // 0x14267af9a: sub rdx, rax
    rdx = t197;

    // 0x14267af9d: sub rdx, rcx
    rdx = t198;

    // 0x14267afa0: mov rsi, rdx
    rsi = v8200;

    // 0x14267afad: add rdx, rsi
    rdx = t199;

    // 0x14267afb0: imul rdx, rdi
    rdx = t200;

    // 0x14267afce: mov r9, qword ptr [rbp - 0x170]
    r9 = v3352;

    // 0x14267afd5: sub rax, r9
    rax = t201;

    // 0x14267afd8: add rax, rdi
    rax = t202;

    // 0x14267afde: sub rdi, rdx
    rdi = t203;

    // 0x14267afeb: add r8, rdi
    r8 = t204;

    // 0x14267aff5: add rdx, rsi
    rdx = t205;

    // 0x14267aff8: add rdx, r8
    rdx = v8299;

    // 0x14267b00d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3339;

    // 0x14267b014: imul rcx, rdx
    rcx = t206;

    // 0x14267b01c: add rcx, rdx
    rcx = v8328;

    // 0x14267b027: sub rsi, r9
    rsi = t207;

    // 0x14267b02a: mov r8, qword ptr [rbp - 0x60]
    r8 = v4028;

    // 0x14267b02e: imul rsi, r8
    rsi = v8357;

    // 0x14267b032: lea rcx, [r9 + rsi]
    rcx = t208;

    // 0x14267b036: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3235;

    // 0x14267b03d: sub rdi, rcx
    rdi = t209;

    // 0x14267b040: mov r9, qword ptr [rbp - 0x38]
    r9 = v5599;

    // 0x14267b044: imul rdi, r9
    rdi = v8375;

    // 0x14267b048: lea rdx, [rsi + rdi]
    rdx = t210;

    // 0x14267b04c: neg rdx
    rdx = t211;

    // 0x14267b04f: imul rdx, qword ptr [rbp - 0x40]
    rdx = t212;

    // 0x14267b054: sub rax, rdi
    rax = t213;

    // 0x14267b057: sub rax, rsi
    rax = t214;

    // 0x14267b05a: sub rax, rdx
    rax = t215;

    // 0x14267b05d: mov rsi, rax
    rsi = v8419;

    // 0x14267b06a: add rax, rsi
    rax = t216;

    // 0x14267b071: add rdi, rcx
    rdi = t217;

    // 0x14267b074: add rdi, rdx
    rdi = t218;

    // 0x14267b077: add rdi, rax
    rdi = v8451;

    // 0x14267b08c: add rax, qword ptr [rbp - 0x108]
    rax = t219;

    // 0x14267b093: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5716;

    // 0x14267b097: imul rax, rbx
    rax = t220;

    // 0x14267b0a5: sub rcx, rax
    rcx = t221;

    // 0x14267b0a8: mov r11, qword ptr [rbp - 0x30]
    r11 = v5894;

    // 0x14267b0b0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6359;

    // 0x14267b0b7: sub rdx, rax
    rdx = t222;

    // 0x14267b0ba: sub rdx, rcx
    rdx = v8512;

    // 0x14267b0bd: mov rsi, rdx
    rsi = v8520;

    // 0x14267b0ca: add rdx, rsi
    rdx = t223;

    // 0x14267b0cd: add rax, qword ptr [rbp - 0xc0]
    rax = t224;

    // 0x14267b0d4: add rax, rcx
    rax = v8540;

    // 0x14267b0e1: add rcx, rax
    rcx = t225;

    // 0x14267b0e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v6290;

    // 0x14267b0ec: add rcx, rdx
    rcx = v8558;

    // 0x14267b101: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5208;

    // 0x14267b121: add rcx, rdx
    rcx = v8605;

    // 0x14267b124: imul rcx, r8
    rcx = v8607;

    // 0x14267b138: imul rsi, r9
    rsi = v8629;

    // 0x14267b14c: imul rdi, rbx
    rdi = t226;

    // 0x14267b150: sub rdx, rdi
    rdx = t227;

    // 0x14267b157: sub rdx, r11
    rdx = v8663;

    // 0x14267b164: add r8, rdx
    r8 = t228;

    // 0x14267b16c: sub rdx, r8
    rdx = v8675;

    // 0x14267b179: add r9, rdx
    r9 = t229;

    // 0x14267b180: add rax, qword ptr [rbp - 0xc8]
    rax = v3287;

    // 0x14267b18d: add rax, rdi
    rax = t230;

    // 0x14267b190: add rax, r11
    rax = v8743;

    // 0x14267b193: add rax, r8
    rax = v8751;

    // 0x14267b196: add rax, r9
    rax = v8759;

    // 0x14267b1a3: add rcx, rax
    rcx = t231;

    // 0x14267b1a6: add rcx, qword ptr [rbp - 0x28]
    rcx = t232;

    // 0x14267b1b1: pop rbp
    rbp = v2057;

    // 0x1403d6cbd: mov rsp, r12
    rsp = v8019;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7687;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7811;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7882;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7987;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8158;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8307;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8338;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8459;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v8819;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v8819;

    // 0x14008fb6e: imul r9, r8
    r9 = t233;

    // 0x14008fb72: mov r10, r9
    r10 = v8935;

    // 0x14008fb75: shr r10, 0x20
    r10 = t234;

    // 0x14008fb79: mov rcx, r9
    rcx = v8935;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t235;

    // 0x14008fb80: shr r10, cl
    r10 = t236;

    // 0x14008fb83: xor r10, r9
    r10 = t237;

    // 0x14008fb86: imul r10, r8
    r10 = t238;

    // 0x14008fb8a: xor r10, rax
    r10 = t239;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t240;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t241;

    // 0x14008fbb1: xor rcx, rax
    rcx = t242;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t243;

    // 0x14008fbc1: imul rax, r10
    rax = t244;

    // 0x14008fbcc: sub rdx, rax
    rdx = t245;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x14046e2b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140226e9d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140226eae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142679e73: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142679e9f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t330;
    *(uint8_t*)0x7fff001fedc6 = t331;
    *(uint8_t*)0x7fff001fedc5 = t332;
    *(uint8_t*)0x7fff001fedc4 = t333;
    *(uint8_t*)0x7fff001fedc3 = t334;
    *(uint8_t*)0x7fff001fedc2 = t335;
    *(uint8_t*)0x7fff001fedc1 = t336;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x142679eba: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x14b27b87fd7b1007;

    // 0x142679ebd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142679ecd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x14b27b87fd7b1008;

    // 0x142679ed6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2862;

    // 0x142679eeb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t337;
    *(uint8_t*)0x7fff001fedbe = t338;
    *(uint8_t*)0x7fff001fedbd = t339;
    *(uint8_t*)0x7fff001fedbc = t340;
    *(uint8_t*)0x7fff001fedbb = t341;
    *(uint8_t*)0x7fff001fedba = t342;
    *(uint8_t*)0x7fff001fedb9 = t343;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142679f18: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xbc77cd16f422969d;

    // 0x142679f1b: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x142679f2c: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xbc77cd16f422969e;

    // 0x142679f36: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2959;

    // 0x142679f48: lea r10d, [r8 + 2]
    *(bytes<0>*)<sym> = t344;

    // 0x142679f51: and r10d, esi
    *(bytes<0>*)<sym> = t345;

    // 0x142679f5a: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t346;
    *(uint8_t*)0x7fff001fed06 = t347;
    *(uint8_t*)0x7fff001fed05 = t348;
    *(uint8_t*)0x7fff001fed04 = t349;
    *(uint8_t*)0x7fff001fed03 = t350;
    *(uint8_t*)0x7fff001fed02 = t351;
    *(uint8_t*)0x7fff001fed01 = t352;
    *(uint64_t*)0x7fff001fed00 = v2976;

    // 0x142679f65: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t353;
    *(uint8_t*)0x7fff001fedf6 = t354;
    *(uint8_t*)0x7fff001fedf5 = t355;
    *(uint8_t*)0x7fff001fedf4 = t356;
    *(uint8_t*)0x7fff001fedf3 = t357;
    *(uint8_t*)0x7fff001fedf2 = t358;
    *(uint8_t*)0x7fff001fedf1 = t359;
    *(uint64_t*)0x7fff001fedf0 = v3008;

    // 0x142679f6b: cmp r10d, 2
    *(bytes<0>*)<sym> = t360;

    // 0x142679f73: add edi, esi
    *(bytes<0>*)<sym> = t361;

    // 0x142679f89: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t362;
    *(uint8_t*)0x7fff001fecfe = t363;
    *(uint8_t*)0x7fff001fecfd = t364;
    *(uint8_t*)0x7fff001fecfc = t365;
    *(uint8_t*)0x7fff001fecfb = t366;
    *(uint8_t*)0x7fff001fecfa = t367;
    *(uint8_t*)0x7fff001fecf9 = t368;
    *(uint64_t*)0x7fff001fecf8 = v3070;

    // 0x142679f93: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t369;

    // 0x142679f9d: and r8d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x142679fa0: add r8d, r9d
    *(bytes<0>*)<sym> = t371;

    // 0x142679fb7: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x142679fd5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe4;
    *(uint8_t*)0x7fff001fed76 = 0xcf;
    *(uint8_t*)0x7fff001fed75 = 0x5b;
    *(uint8_t*)0x7fff001fed74 = 0xb5;
    *(uint8_t*)0x7fff001fed73 = 0xf4;
    *(uint8_t*)0x7fff001fed72 = 0x66;
    *(uint8_t*)0x7fff001fed71 = 0xb3;
    *(uint64_t*)0x7fff001fed70 = v3209;

    // 0x142679fe1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t379;
    *(uint8_t*)0x7fff001fecde = t380;
    *(uint8_t*)0x7fff001fecdd = t381;
    *(uint8_t*)0x7fff001fecdc = t382;
    *(uint8_t*)0x7fff001fecdb = t383;
    *(uint8_t*)0x7fff001fecda = t384;
    *(uint8_t*)0x7fff001fecd9 = t385;
    *(uint64_t*)0x7fff001fecd8 = v3222;

    // 0x142679fed: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3235;

    // 0x142679ff9: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t386;
    *(uint8_t*)0x7fff001fecd6 = t387;
    *(uint8_t*)0x7fff001fecd5 = t388;
    *(uint8_t*)0x7fff001fecd4 = t389;
    *(uint8_t*)0x7fff001fecd3 = t390;
    *(uint8_t*)0x7fff001fecd2 = t391;
    *(uint8_t*)0x7fff001fecd1 = t392;
    *(uint64_t*)0x7fff001fecd0 = v3248;

    // 0x14267a008: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t393;
    *(uint8_t*)0x7fff001fee1e = t394;
    *(uint8_t*)0x7fff001fee1d = t395;
    *(uint8_t*)0x7fff001fee1c = t396;
    *(uint8_t*)0x7fff001fee1b = t397;
    *(uint8_t*)0x7fff001fee1a = t398;
    *(uint8_t*)0x7fff001fee19 = t399;
    *(uint64_t*)0x7fff001fee18 = v3261;

    // 0x14267a014: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3274;

    // 0x14267a023: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3287;

    // 0x14267a032: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t400;
    *(uint8_t*)0x7fff001fed7e = t401;
    *(uint8_t*)0x7fff001fed7d = t402;
    *(uint8_t*)0x7fff001fed7c = t403;
    *(uint8_t*)0x7fff001fed7b = t404;
    *(uint8_t*)0x7fff001fed7a = t405;
    *(uint8_t*)0x7fff001fed79 = t406;
    *(uint64_t*)0x7fff001fed78 = v3300;

    // 0x14267a041: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3313;

    // 0x14267a050: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t407;
    *(uint8_t*)0x7fff001fecce = t408;
    *(uint8_t*)0x7fff001feccd = t409;
    *(uint8_t*)0x7fff001feccc = t410;
    *(uint8_t*)0x7fff001feccb = t411;
    *(uint8_t*)0x7fff001fecca = t412;
    *(uint8_t*)0x7fff001fecc9 = t413;
    *(uint64_t*)0x7fff001fecc8 = v3326;

    // 0x14267a05f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t414;
    *(uint8_t*)0x7fff001fedae = t415;
    *(uint8_t*)0x7fff001fedad = t416;
    *(uint8_t*)0x7fff001fedac = t417;
    *(uint8_t*)0x7fff001fedab = t418;
    *(uint8_t*)0x7fff001fedaa = t419;
    *(uint8_t*)0x7fff001feda9 = t420;
    *(uint64_t*)0x7fff001feda8 = v3339;

    // 0x14267a06e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t421;
    *(uint8_t*)0x7fff001fecc6 = t422;
    *(uint8_t*)0x7fff001fecc5 = t423;
    *(uint8_t*)0x7fff001fecc4 = t424;
    *(uint8_t*)0x7fff001fecc3 = t425;
    *(uint8_t*)0x7fff001fecc2 = t426;
    *(uint8_t*)0x7fff001fecc1 = t427;
    *(uint64_t*)0x7fff001fecc0 = v3352;

    // 0x14267a0a4: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3382;

    // 0x14267a11f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267a126: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3554;

    // 0x14267a160: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3519;

    // 0x14267a170: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267a176: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3655;

    // 0x14267a18a: mov dword ptr [rbp - 0x90], r13d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x14267a1ce: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267a1d4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3768;

    // 0x14267a1de: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x14267a26c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3367;

    // 0x14267a29f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3917;

    // 0x14267a2b5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4028;

    // 0x14267a2e3: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4080;

    // 0x14267a309: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x14267a32e: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14267a343: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4196;

    // 0x14267a3d6: and eax, 0x6f34f2
    *(bytes<0>*)<sym> = t428;

    // 0x14267a3de: cmp rcx, rdx
    *(bytes<0>*)<sym> = t429;

    // 0x14267a3e5: or r11d, eax
    *(bytes<0>*)<sym> = t430;

    // 0x14267a3e8: cmp rdx, r10
    *(bytes<0>*)<sym> = t431;

    // 0x14267a3eb: adc r8d, 0
    *(bytes<0>*)<sym> = t432;

    // 0x14267a3ef: sub r8d, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x14267a3f2: add r8d, 0xffb79a79
    *(bytes<0>*)<sym> = t434;

    // 0x14267a400: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t435;
    *(uint8_t*)0x7fff001fede6 = t436;
    *(uint8_t*)0x7fff001fede5 = t437;
    *(uint8_t*)0x7fff001fede4 = t438;
    *(uint8_t*)0x7fff001fede3 = t439;
    *(uint8_t*)0x7fff001fede2 = t440;
    *(uint8_t*)0x7fff001fede1 = t441;
    *(uint64_t*)0x7fff001fede0 = v4469;

    // 0x14267a482: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4610;

    // 0x14267a501: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x8;
    *(uint8_t*)0x7fff001fed21 = 0xfb;
    *(uint64_t*)0x7fff001fed20 = v4748;

    // 0x14267a5f3: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5022;

    // 0x14267a600: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x6e;
    *(uint8_t*)0x7fff001fedce = 0x7c;
    *(uint8_t*)0x7fff001fedcd = 0xef;
    *(uint8_t*)0x7fff001fedcc = 0xbe;
    *(uint8_t*)0x7fff001fedcb = 0xfb;
    *(uint8_t*)0x7fff001fedca = 0xd5;
    *(uint8_t*)0x7fff001fedc9 = 0xf;
    *(uint64_t*)0x7fff001fedc8 = v5044;

    // 0x14267a646: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xbc;
    *(uint8_t*)0x7fff001fed1e = 0x6b;
    *(uint8_t*)0x7fff001fed1d = 0x43;
    *(uint8_t*)0x7fff001fed1c = 0xcf;
    *(uint8_t*)0x7fff001fed1b = 0xba;
    *(uint8_t*)0x7fff001fed1a = 0x52;
    *(uint8_t*)0x7fff001fed19 = 0xb4;
    *(uint64_t*)0x7fff001fed18 = v5131;

    // 0x14267a682: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5195;

    // 0x14267a68c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5208;

    // 0x14267a74b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t442;
    *(uint8_t*)0x7fff001fed4e = t443;
    *(uint8_t*)0x7fff001fed4d = t444;
    *(uint8_t*)0x7fff001fed4c = t445;
    *(uint8_t*)0x7fff001fed4b = t446;
    *(uint8_t*)0x7fff001fed4a = t447;
    *(uint8_t*)0x7fff001fed49 = t448;
    *(uint64_t*)0x7fff001fed48 = v5431;

    // 0x14267a76c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t449;
    *(uint8_t*)0x7fff001fed56 = t450;
    *(uint8_t*)0x7fff001fed55 = t451;
    *(uint8_t*)0x7fff001fed54 = t452;
    *(uint8_t*)0x7fff001fed53 = t453;
    *(uint8_t*)0x7fff001fed52 = t454;
    *(uint8_t*)0x7fff001fed51 = t455;
    *(uint64_t*)0x7fff001fed50 = v5471;

    // 0x14267a7b2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t456;
    *(uint8_t*)0x7fff001fed5e = t457;
    *(uint8_t*)0x7fff001fed5d = t458;
    *(uint8_t*)0x7fff001fed5c = t459;
    *(uint8_t*)0x7fff001fed5b = t460;
    *(uint8_t*)0x7fff001fed5a = t461;
    *(uint8_t*)0x7fff001fed59 = t462;
    *(uint64_t*)0x7fff001fed58 = v5551;

    // 0x14267a7be: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x4a;

    // 0x14267a7c4: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x44;
    *(uint8_t*)0x7fff001fed9e = 0x3a;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0xf9;
    *(uint8_t*)0x7fff001fed9b = 0x18;
    *(uint8_t*)0x7fff001fed9a = 0x27;
    *(uint8_t*)0x7fff001fed99 = 0xa7;
    *(uint64_t*)0x7fff001fed98 = v4657;

    // 0x14267a7d2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5599;

    // 0x14267a82e: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff287 = t463;
    *(uint8_t*)0x7fff001ff286 = t464;
    *(uint8_t*)0x7fff001ff285 = t465;
    *(uint8_t*)0x7fff001ff284 = t466;
    *(uint8_t*)0x7fff001ff283 = t467;
    *(uint8_t*)0x7fff001ff282 = t468;
    *(uint8_t*)0x7fff001ff281 = t469;
    *(uint64_t*)0x7fff001ff280 = v5702;

    // 0x14267a832: and r14d, r12d
    *(bytes<0>*)<sym> = t470;

    // 0x14267a835: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t471;
    *(uint8_t*)0x7fff001fee1e = t472;
    *(uint8_t*)0x7fff001fee1d = t473;
    *(uint8_t*)0x7fff001fee1c = t474;
    *(uint8_t*)0x7fff001fee1b = t475;
    *(uint8_t*)0x7fff001fee1a = t476;
    *(uint8_t*)0x7fff001fee19 = t477;
    *(uint64_t*)0x7fff001fee18 = v5716;

    // 0x14267a843: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t478;
    *(uint8_t*)0x7fff001fed2e = t479;
    *(uint8_t*)0x7fff001fed2d = t480;
    *(uint8_t*)0x7fff001fed2c = t481;
    *(uint8_t*)0x7fff001fed2b = t482;
    *(uint8_t*)0x7fff001fed2a = t483;
    *(uint8_t*)0x7fff001fed29 = t484;
    *(uint64_t*)0x7fff001fed28 = v5745;

    // 0x14267a8b9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5894;

    // 0x14267a94e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6071;

    // 0x14267a969: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6fa6ad9c29897a45;

    // 0x14267a9af: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x14fd4a283087cdb2;

    // 0x14267a9ef: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdd1886db79cb430f;

    // 0x14267aa03: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6290;

    // 0x14267aa33: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x8b;
    *(uint8_t*)0x7fff001fed46 = 0xc5;
    *(uint8_t*)0x7fff001fed45 = 0xdd;
    *(uint8_t*)0x7fff001fed44 = 0xc8;
    *(uint8_t*)0x7fff001fed43 = 0xc1;
    *(uint8_t*)0x7fff001fed42 = 0x5d;
    *(uint8_t*)0x7fff001fed41 = 0xa8;
    *(uint64_t*)0x7fff001fed40 = v6359;

    // 0x14267aa60: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v6433;

    // 0x14267ab3f: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t492;

    // 0x14267ab42: and edi, esi
    *(bytes<0>*)<sym> = t493;

    // 0x14267ab5a: cmp r8d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x14267ab60: add r9d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x14267ab66: and esi, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x14267ab78: add edx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x14267ab7c: cmp r11d, esi
    *(bytes<0>*)<sym> = t498;

    // 0x14267ab85: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t499;

    // 0x14267ab90: and r8d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x14267ab93: or r8d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x14267ab96: add r8d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x14267abb7: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t503;
    *(uint8_t*)0x7fff001fedc6 = t504;
    *(uint8_t*)0x7fff001fedc5 = t505;
    *(uint8_t*)0x7fff001fedc4 = t506;
    *(uint8_t*)0x7fff001fedc3 = t507;
    *(uint8_t*)0x7fff001fedc2 = t508;
    *(uint8_t*)0x7fff001fedc1 = t509;
    *(uint64_t*)0x7fff001fedc0 = v6868;

    // 0x14267ac60: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t510;
    *(uint8_t*)0x7fff001fede6 = t511;
    *(uint8_t*)0x7fff001fede5 = t512;
    *(uint8_t*)0x7fff001fede4 = t513;
    *(uint8_t*)0x7fff001fede3 = t514;
    *(uint8_t*)0x7fff001fede2 = t515;
    *(uint8_t*)0x7fff001fede1 = t516;
    *(uint64_t*)0x7fff001fede0 = v7071;

    // 0x14267ac6c: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t517;
    *(uint8_t*)0x7fff001fedb6 = t518;
    *(uint8_t*)0x7fff001fedb5 = t519;
    *(uint8_t*)0x7fff001fedb4 = t520;
    *(uint8_t*)0x7fff001fedb3 = t521;
    *(uint8_t*)0x7fff001fedb2 = t522;
    *(uint8_t*)0x7fff001fedb1 = t523;
    *(uint64_t*)0x7fff001fedb0 = v7094;

    // 0x14267ac76: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t524;
    *(uint8_t*)0x7fff001fedbe = t525;
    *(uint8_t*)0x7fff001fedbd = t526;
    *(uint8_t*)0x7fff001fedbc = t527;
    *(uint8_t*)0x7fff001fedbb = t528;
    *(uint8_t*)0x7fff001fedba = t529;
    *(uint8_t*)0x7fff001fedb9 = t530;
    *(uint64_t*)0x7fff001fedb8 = v7117;

    // 0x14267ac8d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7158;

    // 0x14267ac98: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0xe1;

    // 0x14267acad: mov edi, edx
    *(bytes<0>*)<sym> = t531;

    // 0x14267acb4: and edi, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x14267acbd: add eax, edx
    *(bytes<0>*)<sym> = t533;

    // 0x14267acc2: and r9d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x14267accb: add eax, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x14267acce: and eax, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x14267acd7: mov r15d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x14267acda: and r15d, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x14267ace6: cmp edi, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x14267acf1: add edi, r14d
    *(bytes<0>*)<sym> = t540;

    // 0x14267acf4: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t541;
    *(uint8_t*)0x7fff001fedf6 = t542;
    *(uint8_t*)0x7fff001fedf5 = t543;
    *(uint8_t*)0x7fff001fedf4 = t544;
    *(uint8_t*)0x7fff001fedf3 = t545;
    *(uint8_t*)0x7fff001fedf2 = t546;
    *(uint8_t*)0x7fff001fedf1 = t547;
    *(uint64_t*)0x7fff001fedf0 = v7305;

    // 0x14267acf8: add ecx, edi
    *(bytes<0>*)<sym> = t548;

    // 0x14267acfc: and edi, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x14267ad0f: cmp r10d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x14267ad16: add ecx, r9d
    *(bytes<0>*)<sym> = t551;

    // 0x14267ad1b: and r11d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x14267ad29: add edx, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t553;

    // 0x14267ad31: cmp r15d, edi
    *(bytes<0>*)<sym> = t554;

    // 0x14267ad39: test dword ptr [rbp - 0x40], 0x7ffffff
    *(bytes<0>*)<sym> = t555;

    // 0x14267ad44: and edi, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x14267ad47: or edi, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x14267ad49: add edi, edx
    *(bytes<0>*)<sym> = t558;

    // 0x14267ad54: cmp r12d, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x14267ad5c: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t560;

    // 0x14267ad66: and edi, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x14267ad69: or edi, edx
    *(bytes<0>*)<sym> = t562;

    // 0x14267ad6b: add edi, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x14267ad9d: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v7598;

    // 0x14267ae20: movzx esi, bl
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x14267ae23: and esi, edi
    *(bytes<0>*)<sym> = t566;

    // 0x14267ae25: and esi, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t567;

    // 0x14267ae2b: and esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t568;

    // 0x14267ae5d: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t569;
    *(uint8_t*)0x7fff001fedf6 = t570;
    *(uint8_t*)0x7fff001fedf5 = t571;
    *(uint8_t*)0x7fff001fedf4 = t572;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v7839;

    // 0x14267aeff: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t573;
    *(uint8_t*)0x7fff001fee46 = t574;
    *(uint8_t*)0x7fff001fee45 = t575;
    *(uint8_t*)0x7fff001fee44 = t576;
    *(uint8_t*)0x7fff001fee43 = t577;
    *(uint8_t*)0x7fff001fee42 = t578;
    *(uint8_t*)0x7fff001fee41 = t579;
    *(uint64_t*)0x7fff001fee40 = v8021;

    // 0x14267af03: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v7687;

    // 0x14267af08: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v7811;

    // 0x14267af0d: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t594;
    *(uint8_t*)0x7fff001fee96 = t595;
    *(uint8_t*)0x7fff001fee95 = t596;
    *(uint8_t*)0x7fff001fee94 = t597;
    *(uint8_t*)0x7fff001fee93 = t598;
    *(uint8_t*)0x7fff001fee92 = t599;
    *(uint8_t*)0x7fff001fee91 = t600;
    *(uint64_t*)0x7fff001fee90 = v7882;

    // 0x14267af12: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t601;
    *(uint8_t*)0x7fff001fef2e = t602;
    *(uint8_t*)0x7fff001fef2d = t603;
    *(uint8_t*)0x7fff001fef2c = t604;
    *(uint8_t*)0x7fff001fef2b = t605;
    *(uint8_t*)0x7fff001fef2a = t606;
    *(uint8_t*)0x7fff001fef29 = t607;
    *(uint64_t*)0x7fff001fef28 = v7987;

    // 0x14267af70: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8158;

    // 0x14267affb: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t608;
    *(uint8_t*)0x7fff001fef96 = t609;
    *(uint8_t*)0x7fff001fef95 = t610;
    *(uint8_t*)0x7fff001fef94 = t611;
    *(uint8_t*)0x7fff001fef93 = t612;
    *(uint8_t*)0x7fff001fef92 = t613;
    *(uint8_t*)0x7fff001fef91 = t614;
    *(uint64_t*)0x7fff001fef90 = v8307;

    // 0x14267b01f: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t615;
    *(uint8_t*)0x7fff001fef9e = t616;
    *(uint8_t*)0x7fff001fef9d = t617;
    *(uint8_t*)0x7fff001fef9c = t618;
    *(uint8_t*)0x7fff001fef9b = t619;
    *(uint8_t*)0x7fff001fef9a = t620;
    *(uint8_t*)0x7fff001fef99 = t621;
    *(uint64_t*)0x7fff001fef98 = v8338;

    // 0x14267b07a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t622;
    *(uint8_t*)0x7fff001fefb6 = t623;
    *(uint8_t*)0x7fff001fefb5 = t624;
    *(uint8_t*)0x7fff001fefb4 = t625;
    *(uint8_t*)0x7fff001fefb3 = t626;
    *(uint8_t*)0x7fff001fefb2 = t627;
    *(uint8_t*)0x7fff001fefb1 = t628;
    *(uint64_t*)0x7fff001fefb0 = v8459;

    // 0x14267b0ef: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t629;
    *(uint8_t*)0x7fff001fefde = t630;
    *(uint8_t*)0x7fff001fefdd = t631;
    *(uint8_t*)0x7fff001fefdc = t632;
    *(uint8_t*)0x7fff001fefdb = t633;
    *(uint8_t*)0x7fff001fefda = t634;
    *(uint8_t*)0x7fff001fefd9 = t635;
    *(uint64_t*)0x7fff001fefd8 = v8572;

    // 0x1403d6cc0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6cc5;

    // 0x1403d6ccd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1403d6cd1;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t636;
    *(uint8_t*)0x7fff001feff6 = t637;
    *(uint8_t*)0x7fff001feff5 = t638;
    *(uint8_t*)0x7fff001feff4 = t639;
    *(uint8_t*)0x7fff001feff3 = t640;
    *(uint8_t*)0x7fff001feff2 = t641;
    *(uint8_t*)0x7fff001feff1 = t642;
    *(uint64_t*)0x7fff001feff0 = v8839;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t643;
    *(uint8_t*)0x7fff001fefee = t644;
    *(uint8_t*)0x7fff001fefed = t645;
    *(uint8_t*)0x7fff001fefec = t646;
    *(uint8_t*)0x7fff001fefeb = t647;
    *(uint8_t*)0x7fff001fefea = t648;
    *(uint8_t*)0x7fff001fefe9 = t649;
    *(uint64_t*)0x7fff001fefe8 = v8869;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0xfe78e19669d73b09: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t650;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t650;

    // 0xfe78e19669d73b0b: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t651;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t651;

    // 0xfe78e19669d73b0d: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t652;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t652;

    // 0xfe78e19669d73b0f: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t653;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t653;

    // 0xfe78e19669d73b11: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t654;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t654;

    // 0xfe78e19669d73b13: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t655;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t655;

    // 0xfe78e19669d73b15: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t656;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t656;

    // 0xfe78e19669d73b17: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t657;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t657;

    // 0xfe78e19669d73b19: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t658;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t658;

    // 0xfe78e19669d73b1b: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t659;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t659;

    // 0xfe78e19669d73b1d: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t660;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t660;

    // 0xfe78e19669d73b1f: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t661;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t661;

    // 0xfe78e19669d73b21: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t662;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t662;

    // 0xfe78e19669d73b23: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t663;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t663;

    // 0xfe78e19669d73b25: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t664;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t664;

    // 0xfe78e19669d73b27: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t665;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t665;

    // 0xfe78e19669d73b29: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t666;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t666;

    // 0xfe78e19669d73b2b: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t667;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t667;

    // 0xfe78e19669d73b2d: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t668;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t668;

    // 0xfe78e19669d73b2f: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t669;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t669;

    // 0xfe78e19669d73b31: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t670;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t670;

    // 0xfe78e19669d73b33: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t671;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t671;

    // 0xfe78e19669d73b35: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t672;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t672;

    // 0xfe78e19669d73b37: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t673;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t673;

    // 0xfe78e19669d73b39: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t674;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t674;

    // 0xfe78e19669d73b3b: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t675;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t675;

    // 0xfe78e19669d73b3d: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t676;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t676;

    // 0xfe78e19669d73b3f: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t677;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t677;

    // 0xfe78e19669d73b41: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t678;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t678;

    // 0xfe78e19669d73b43: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t679;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t679;

    // 0xfe78e19669d73b45: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t680;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t680;

    // 0xfe78e19669d73b47: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t681;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t681;

    // 0xfe78e19669d73b49: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t682;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t682;

    // 0xfe78e19669d73b4b: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t683;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t683;

    // 0xfe78e19669d73b4d: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t684;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t684;

    // 0xfe78e19669d73b4f: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t685;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t685;

    // 0xfe78e19669d73b51: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t686;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t686;

    // 0xfe78e19669d73b53: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t687;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t687;

    // 0xfe78e19669d73b55: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t688;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t688;

    // 0xfe78e19669d73b57: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t689;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t689;

    // 0xfe78e19669d73b59: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t690;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t690;

    // 0xfe78e19669d73b5b: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t691;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t691;

    // 0xfe78e19669d73b5d: add byte ptr [rax], al
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t692;
    *(uint8_t*)0x3c4cdebcbdc2a2b9 = t692;
```
