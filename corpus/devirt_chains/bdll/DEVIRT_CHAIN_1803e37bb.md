# Devirtualized pseudocode — chain bdll_1803e37bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e37bb` |
| seed | `0x52113a70c955057` |
| insns_emulated | `4000` |
| expected_insns | `1562` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b205e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1466 |
| raw mem_writes | 6300 |
| stmts after lifting | 3182 |
| constant-only writes before fold | 1996 |
| constant-only writes after fold  | 1996 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1192 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2060
```

## CSE common sub-expressions

```
    t1 = (v2900 - v2898)
    t2 = (v2910 - v2848)
    t3 = (v2920 + v2912)
    t4 = (v2848 + v2898)
    t5 = (v3212 - v2898)
    t6 = concat(extract<63:8>(v2247), 0x1)
    t7 = (v3224 + v3214)
    t8 = (v3224 + v2902)
    t9 = (v3492 - v3486)
   t10 = (v3205 + v2898)
   t11 = (v3508 + v3486)
   t12 = (v3562 + v3214)
   t13 = (v3562 + v2902)
   t14 = (v3587 - v3572)
   t15 = (v3553 + v2898)
   t16 = (v3603 + v3572)
   t17 = (v3214 + v3666)
   t18 = (v3666 + v2902)
   t19 = (v3682 - v3690)
   t20 = (v3657 + v2898)
   t21 = (v3702 + v3690)
   t22 = (v7640 ^ v7636)
   t23 = (v7642 * v7636)
   t24 = (v7653 >> 0x3c)
   t25 = (v7662 >> 0x20)
   t26 = (v7664 >> (zext<64>(extract<7:0>(v7655)) & 0x3f))
   t27 = (v7671 ^ v7649)
   t28 = (v7687 ^ v7685)
   t29 = (v7689 * v7685)
   t30 = (v7700 >> 0x3c)
   t31 = (v7709 >> 0x20)
   t32 = (v7711 >> (zext<64>(extract<7:0>(v7702)) & 0x3f))
   t33 = (v7678 * v7636)
   t34 = (v7718 ^ v7696)
   t35 = (v7729 * v7685)
   t36 = (v7725 ^ v7736)
   t37 = (v7812 ^ v7810)
   t38 = (v7814 * v7810)
   t39 = (v7825 >> 0x3c)
   t40 = (v7834 >> 0x20)
   t41 = (v7836 >> (zext<64>(extract<7:0>(v7827)) & 0x3f))
   t42 = (v7843 ^ v7821)
   t43 = (v7850 * v7810)
   t44 = (v7857 ^ v7736)
   t45 = concat(0xffff, ((v7876 == 1) ? 0x1 : 0x0))
   t46 = (v7886 ^ v7884)
   t47 = (v7888 * v7884)
   t48 = (v7899 >> 0x3c)
   t49 = (v7908 >> 0x20)
   t50 = (v7910 >> (zext<64>(extract<7:0>(v7901)) & 0x3f))
   t51 = (v7917 ^ v7895)
   t52 = (v7924 * v7884)
   t53 = (v7931 ^ v7736)
   t54 = concat(0x0, ((v7950 == 1) ? 0x1 : 0x0))
   t55 = (v7960 ^ v7958)
   t56 = (v7962 * v7958)
   t57 = (v7973 >> 0x3c)
   t58 = (v7982 >> 0x20)
   t59 = (v7984 >> (zext<64>(extract<7:0>(v7975)) & 0x3f))
   t60 = (v7991 ^ v7969)
   t61 = (v7998 * v7958)
   t62 = (v8005 ^ v7736)
   t63 = (v8027 - v7628)
   t64 = (v8047 ^ v8045)
   t65 = (v8049 * v8045)
   t66 = (v8060 >> 0x3c)
   t67 = (v8069 >> 0x20)
   t68 = (v8071 >> (zext<64>(extract<7:0>(v8062)) & 0x3f))
   t69 = (v8085 + v8037)
   t70 = (v8078 ^ v8056)
   t71 = (v8095 * v8045)
   t72 = (v8108 ^ v8106)
   t73 = (v8110 * v8106)
   t74 = (v8121 >> 0x3c)
   t75 = (v8130 >> 0x20)
   t76 = (v8132 >> (zext<64>(extract<7:0>(v8123)) & 0x3f))
   t77 = (v8139 ^ v8117)
   t78 = (v8146 * v8106)
   t79 = (v8153 ^ v8102)
   t80 = (v8164 ^ v8157)
   t81 = (v8175 ^ v8173)
   t82 = (v8177 * v8173)
   t83 = (v8188 >> 0x3c)
   t84 = (v8197 >> 0x20)
   t85 = (v8199 >> (zext<64>(extract<7:0>(v8190)) & 0x3f))
   t86 = (v8206 ^ v8184)
   t87 = (v8213 * v8173)
   t88 = (v8220 ^ v8102)
   t89 = (v8233 ^ v8231)
   t90 = (v8235 * v8231)
   t91 = (v8246 >> 0x3c)
   t92 = (v8255 >> 0x20)
   t93 = (v8257 >> (zext<64>(extract<7:0>(v8248)) & 0x3f))
   t94 = (v8271 ^ v8224)
   t95 = (v8273 | v8166)
   t96 = (v8264 ^ v8242)
   t97 = (v8287 * v8231)
   t98 = (v8294 ^ v8102)
   t99 = (v8305 ^ v8298)
  t100 = concat(0xffff, (((v7876 == 1) ? 0x1 : 0x0) & ((v7804 == 1) ? 0x1 : 0x0)))
  t101 = concat(0xffff, ((((v7876 == 1) ? 0x1 : 0x0) & ((v7804 == 1) ? 0x1 : 0x0)) & ((v7950 == 1) ? 0x1 : 0x0)))
  t102 = zext<?>(v8329)
  t103 = (v8307 | v8280)
  t104 = concat(0x0, ((v8438 == 1) ? 0x1 : 0x0))
  t105 = (v7638 ^ v8446)
  t106 = (v8448 * v8446)
  t107 = (v8459 >> 0x3c)
  t108 = (v8468 >> 0x20)
  t109 = (v8470 >> (zext<64>(extract<7:0>(v8461)) & 0x3f))
  t110 = (v8477 ^ v8455)
  t111 = (v8484 * v8446)
  t112 = (v8491 ^ v8102)
  t113 = (v8513 - v7628)
  t114 = (v8547 + v8539)
  t115 = -(v9288)
  t116 = (v9372 - v9362)
  t117 = (v9403 - v9362)
  t118 = (v9426 + v9418)
  t119 = (v9370 + v9526)
  t120 = (v9530 & v9528)
  t121 = (v9551 - v9543)
  t122 = (v9578 >> 0x21)
  t123 = zext<?>(v9595)
  t124 = (v9596 << 0x21)
  t125 = (v9617 | v9532)
  t126 = concat(extract<63:8>(v9532), 0x1)
  t127 = concat(extract<63:8>(v9370), ((v8438 == 0) ? 0x1 : 0x0))
  t128 = concat(extract<63:8>(v9370), (((v8438 == 0) ? 0x1 : 0x0) | 0x1))
  t129 = concat(extract<63:8>(v9370), ((((v8438 == 0) ? 0x1 : 0x0) | 0x1) & 0x45))
  t130 = zext<?>(v9661)
  t131 = (v9673 - v9624)
  t132 = (v9675 * v9666)
  t133 = (v9683 + v9624)
  t134 = (v9624 - v9543)
  t135 = (v9822 - v9815)
  t136 = (v9832 + v9824)
  t137 = (v9834 * v9666)
  t138 = (v9844 + v9852)
  t139 = (v9875 - v9877)
  t140 = (v9879 * v9666)
  t141 = (v9887 + v9877)
  t142 = (v9956 - v6032)
  t143 = (v9966 + v9958)
  t144 = concat(0x0, ((v7876 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((v7876 == 1) ? 0x1 : 0x0) & ((v7950 == 1) ? 0x1 : 0x0)))
  t146 = concat(0x0, ((((v7876 == 1) ? 0x1 : 0x0) & ((v7950 == 1) ? 0x1 : 0x0)) & ((v7804 == 1) ? 0x1 : 0x0)))
  t147 = zext<?>(v10231)
  t148 = (v10391 + v10389)
  t149 = (v10393 - v10382)
  t150 = (v10411 + v10409)
  t151 = (v10478 + v8009)
  t152 = (v10921 * v10919)
  t153 = (v10927 >> 0x20)
  t154 = (v10936 >> 0x3c)
  t155 = (v10929 >> (zext<64>(extract<7:0>(v10938)) & 0x3f))
  t156 = (v10945 ^ v10923)
  t157 = (v10954 * v10919)
  t158 = (v10961 ^ v10917)
  t159 = (v10972 * v10965)
  t160 = -(v10974)
  t161 = (v10990 * v10965)
  t162 = -(v10992)
  t163 = (v11008 * v10965)
  t164 = -(v11010)
  t165 = (v11026 * v10965)
  t166 = (v11032 ^ v10917)
  t167 = (v11034 ^ v11028)
  t168 = (v11048 * v10965)
  t169 = (v11054 - v11050)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2049)
  t199 = extract<55:48>(v2049)
  t200 = extract<47:40>(v2049)
  t201 = extract<39:32>(v2049)
  t202 = extract<31:24>(v2049)
  t203 = extract<23:16>(v2049)
  t204 = extract<15:8>(v2049)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2247)
  t227 = extract<55:48>(v2247)
  t228 = extract<47:40>(v2247)
  t229 = extract<39:32>(v2247)
  t230 = extract<31:24>(v2247)
  t231 = extract<23:16>(v2247)
  t232 = extract<15:8>(v2247)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2805)
  t255 = extract<55:48>(v2805)
  t256 = extract<47:40>(v2805)
  t257 = extract<39:32>(v2805)
  t258 = extract<31:24>(v2805)
  t259 = extract<23:16>(v2805)
  t260 = extract<15:8>(v2805)
  t261 = extract<63:56>(v2818)
  t262 = extract<55:48>(v2818)
  t263 = extract<47:40>(v2818)
  t264 = extract<39:32>(v2818)
  t265 = extract<31:24>(v2818)
  t266 = extract<23:16>(v2818)
  t267 = extract<15:8>(v2818)
  t268 = extract<63:56>(v2930)
  t269 = extract<55:48>(v2930)
  t270 = extract<47:40>(v2930)
  t271 = extract<39:32>(v2930)
  t272 = extract<31:24>(v2930)
  t273 = extract<23:16>(v2930)
  t274 = extract<15:8>(v2930)
  t275 = extract<63:56>(v2963)
  t276 = extract<55:48>(v2963)
  t277 = extract<47:40>(v2963)
  t278 = extract<39:32>(v2963)
  t279 = extract<31:24>(v2963)
  t280 = extract<23:16>(v2963)
  t281 = extract<15:8>(v2963)
  t282 = extract<63:56>(v2976)
  t283 = extract<55:48>(v2976)
  t284 = extract<47:40>(v2976)
  t285 = extract<39:32>(v2976)
  t286 = extract<31:24>(v2976)
  t287 = extract<23:16>(v2976)
  t288 = extract<15:8>(v2976)
  t289 = extract<63:56>(v2989)
  t290 = extract<55:48>(v2989)
  t291 = extract<47:40>(v2989)
  t292 = extract<39:32>(v2989)
  t293 = extract<31:24>(v2989)
  t294 = extract<23:16>(v2989)
  t295 = extract<15:8>(v2989)
  t296 = extract<63:56>(v3028)
  t297 = extract<55:48>(v3028)
  t298 = extract<47:40>(v3028)
  t299 = extract<39:32>(v3028)
  t300 = extract<31:24>(v3028)
  t301 = extract<23:16>(v3028)
  t302 = extract<15:8>(v3028)
  t303 = extract<63:56>(v3041)
  t304 = extract<55:48>(v3041)
  t305 = extract<47:40>(v3041)
  t306 = extract<39:32>(v3041)
  t307 = extract<31:24>(v3041)
  t308 = extract<23:16>(v3041)
  t309 = extract<15:8>(v3041)
  t310 = extract<63:56>(v3530)
  t311 = extract<55:48>(v3530)
  t312 = extract<47:40>(v3530)
  t313 = extract<39:32>(v3530)
  t314 = extract<31:24>(v3530)
  t315 = extract<23:16>(v3530)
  t316 = extract<15:8>(v3530)
  t317 = extract<63:56>(v2898)
  t318 = extract<55:48>(v2898)
  t319 = extract<47:40>(v2898)
  t320 = extract<39:32>(v2898)
  t321 = extract<31:24>(v2898)
  t322 = extract<23:16>(v2898)
  t323 = extract<15:8>(v2898)
  t324 = extract<63:56>(v3634)
  t325 = extract<55:48>(v3634)
  t326 = extract<47:40>(v3634)
  t327 = extract<39:32>(v3634)
  t328 = extract<31:24>(v3634)
  t329 = extract<23:16>(v3634)
  t330 = extract<15:8>(v3634)
  t331 = extract<63:56>(v3722)
  t332 = extract<55:48>(v3722)
  t333 = extract<47:40>(v3722)
  t334 = extract<39:32>(v3722)
  t335 = extract<31:24>(v3722)
  t336 = extract<23:16>(v3722)
  t337 = extract<15:8>(v3722)
  t338 = extract<63:56>(v5457)
  t339 = extract<55:48>(v5457)
  t340 = extract<47:40>(v5457)
  t341 = extract<39:32>(v5457)
  t342 = extract<31:24>(v5457)
  t343 = extract<23:16>(v5457)
  t344 = extract<15:8>(v5457)
  t345 = extract<63:56>(v5521)
  t346 = extract<55:48>(v5521)
  t347 = extract<47:40>(v5521)
  t348 = extract<39:32>(v5521)
  t349 = extract<31:24>(v5521)
  t350 = extract<23:16>(v5521)
  t351 = extract<15:8>(v5521)
  t352 = extract<63:56>(v5585)
  t353 = extract<55:48>(v5585)
  t354 = extract<47:40>(v5585)
  t355 = extract<39:32>(v5585)
  t356 = extract<31:24>(v5585)
  t357 = extract<23:16>(v5585)
  t358 = extract<15:8>(v5585)
  t359 = extract<63:56>(v5713)
  t360 = extract<55:48>(v5713)
  t361 = extract<47:40>(v5713)
  t362 = extract<39:32>(v5713)
  t363 = extract<31:24>(v5713)
  t364 = extract<23:16>(v5713)
  t365 = extract<15:8>(v5713)
  t366 = extract<63:56>(v5777)
  t367 = extract<55:48>(v5777)
  t368 = extract<47:40>(v5777)
  t369 = extract<39:32>(v5777)
  t370 = extract<31:24>(v5777)
  t371 = extract<23:16>(v5777)
  t372 = extract<15:8>(v5777)
  t373 = extract<63:56>(v5841)
  t374 = extract<55:48>(v5841)
  t375 = extract<47:40>(v5841)
  t376 = extract<39:32>(v5841)
  t377 = extract<31:24>(v5841)
  t378 = extract<23:16>(v5841)
  t379 = extract<15:8>(v5841)
  t380 = (v7789 - v7796)
  t381 = (v7861 - v7868)
  t382 = ((v7876 == 1) ? 0x1 : 0x0)
  t383 = (v7935 - v7942)
  t384 = ((v7950 == 1) ? 0x1 : 0x0)
  t385 = extract<63:56>(v8009)
  t386 = extract<55:48>(v8009)
  t387 = extract<47:40>(v8009)
  t388 = extract<39:32>(v8009)
  t389 = extract<31:24>(v8009)
  t390 = extract<23:16>(v8009)
  t391 = extract<15:8>(v8009)
  t392 = ((((v7876 == 1) ? 0x1 : 0x0) & ((v7804 == 1) ? 0x1 : 0x0)) & ((v7950 == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v8328)
  t394 = ((v8438 == 0) ? 0x1 : 0x0)
  t395 = extract<63:56>(v8495)
  t396 = extract<55:48>(v8495)
  t397 = extract<47:40>(v8495)
  t398 = extract<39:32>(v8495)
  t399 = extract<31:24>(v8495)
  t400 = extract<23:16>(v8495)
  t401 = extract<15:8>(v8495)
  t402 = extract<63:56>(v9277)
  t403 = extract<55:48>(v9277)
  t404 = extract<47:40>(v9277)
  t405 = extract<39:32>(v9277)
  t406 = extract<31:24>(v9277)
  t407 = extract<23:16>(v9277)
  t408 = extract<15:8>(v9277)
  t409 = extract<63:56>(v9553)
  t410 = extract<55:48>(v9553)
  t411 = extract<47:40>(v9553)
  t412 = extract<39:32>(v9553)
  t413 = extract<31:24>(v9553)
  t414 = extract<23:16>(v9553)
  t415 = extract<15:8>(v9553)
  t416 = (v9532 - v9526)
  t417 = (extract<31:0>(v9580) + zext<?>(v9589))
  t418 = extract<63:56>(v9487)
  t419 = extract<55:48>(v9487)
  t420 = extract<47:40>(v9487)
  t421 = extract<39:32>(v9487)
  t422 = extract<31:24>(v9487)
  t423 = extract<23:16>(v9487)
  t424 = extract<15:8>(v9487)
  t425 = ((((v8438 == 0) ? 0x1 : 0x0) | 0x1) & 0x45)
  t426 = zext<?>(v9660)
  t427 = extract<63:56>(v9792)
  t428 = extract<55:48>(v9792)
  t429 = extract<47:40>(v9792)
  t430 = extract<39:32>(v9792)
  t431 = extract<31:24>(v9792)
  t432 = extract<23:16>(v9792)
  t433 = extract<15:8>(v9792)
  t434 = extract<63:56>(v9856)
  t435 = extract<55:48>(v9856)
  t436 = extract<47:40>(v9856)
  t437 = extract<39:32>(v9856)
  t438 = extract<31:24>(v9856)
  t439 = extract<23:16>(v9856)
  t440 = extract<15:8>(v9856)
  t441 = extract<63:56>(v9891)
  t442 = extract<55:48>(v9891)
  t443 = extract<47:40>(v9891)
  t444 = extract<39:32>(v9891)
  t445 = extract<31:24>(v9891)
  t446 = extract<23:16>(v9891)
  t447 = extract<15:8>(v9891)
  t448 = extract<63:56>(v9687)
  t449 = extract<55:48>(v9687)
  t450 = extract<47:40>(v9687)
  t451 = extract<39:32>(v9687)
  t452 = extract<31:24>(v9687)
  t453 = extract<23:16>(v9687)
  t454 = extract<15:8>(v9687)
  t455 = extract<63:56>(v9937)
  t456 = extract<55:48>(v9937)
  t457 = extract<47:40>(v9937)
  t458 = extract<39:32>(v9937)
  t459 = extract<31:24>(v9937)
  t460 = extract<23:16>(v9937)
  t461 = extract<15:8>(v9937)
  t462 = extract<63:56>(v9980)
  t463 = extract<55:48>(v9980)
  t464 = extract<47:40>(v9980)
  t465 = extract<39:32>(v9980)
  t466 = extract<31:24>(v9980)
  t467 = extract<23:16>(v9980)
  t468 = extract<15:8>(v9980)
  t469 = ((((v7876 == 1) ? 0x1 : 0x0) & ((v7950 == 1) ? 0x1 : 0x0)) & ((v7804 == 1) ? 0x1 : 0x0))
  t470 = zext<?>(v10230)
  t471 = extract<63:56>(v10793)
  t472 = extract<55:48>(v10793)
  t473 = extract<47:40>(v10793)
  t474 = extract<39:32>(v10793)
  t475 = extract<31:24>(v10793)
  t476 = extract<23:16>(v10793)
  t477 = extract<15:8>(v10793)
  t478 = extract<63:56>(v10797)
  t479 = extract<55:48>(v10797)
  t480 = extract<47:40>(v10797)
  t481 = extract<39:32>(v10797)
  t482 = extract<31:24>(v10797)
  t483 = extract<23:16>(v10797)
  t484 = extract<15:8>(v10797)
  t485 = extract<63:56>(v10813)
  t486 = extract<55:48>(v10813)
  t487 = extract<47:40>(v10813)
  t488 = extract<39:32>(v10813)
  t489 = extract<31:24>(v10813)
  t490 = extract<23:16>(v10813)
  t491 = extract<15:8>(v10813)
  t492 = extract<63:56>(v10771)
  t493 = extract<55:48>(v10771)
  t494 = extract<47:40>(v10771)
  t495 = extract<39:32>(v10771)
  t496 = extract<31:24>(v10771)
  t497 = extract<23:16>(v10771)
  t498 = extract<15:8>(v10771)
  t499 = extract<63:56>(v10805)
  t500 = extract<55:48>(v10805)
  t501 = extract<47:40>(v10805)
  t502 = extract<39:32>(v10805)
  t503 = extract<31:24>(v10805)
  t504 = extract<23:16>(v10805)
  t505 = extract<15:8>(v10805)
  t506 = extract<7:0>(v11050)
  t507 = (0x2 * extract<7:0>(v11050))
  t508 = (0x3 * extract<7:0>(v11050))
  t509 = (0x4 * extract<7:0>(v11050))
  t510 = (0x5 * extract<7:0>(v11050))
  t511 = (0x6 * extract<7:0>(v11050))
  t512 = (0x7 * extract<7:0>(v11050))
  t513 = (0x8 * extract<7:0>(v11050))
  t514 = (0x9 * extract<7:0>(v11050))
  t515 = (0xa * extract<7:0>(v11050))
  t516 = (0xb * extract<7:0>(v11050))
  t517 = (0xc * extract<7:0>(v11050))
  t518 = (0xd * extract<7:0>(v11050))
  t519 = (0xe * extract<7:0>(v11050))
  t520 = (0xf * extract<7:0>(v11050))
  t521 = (0x10 * extract<7:0>(v11050))
  t522 = (0x11 * extract<7:0>(v11050))
  t523 = (0x12 * extract<7:0>(v11050))
  t524 = (0x13 * extract<7:0>(v11050))
  t525 = (0x14 * extract<7:0>(v11050))
  t526 = (0x15 * extract<7:0>(v11050))
  t527 = (0x16 * extract<7:0>(v11050))
  t528 = (0x17 * extract<7:0>(v11050))
  t529 = (0x18 * extract<7:0>(v11050))
  t530 = (0x19 * extract<7:0>(v11050))
  t531 = (0x1a * extract<7:0>(v11050))
  t532 = (0x1b * extract<7:0>(v11050))
  t533 = (0x1c * extract<7:0>(v11050))
  t534 = (0x1d * extract<7:0>(v11050))
  t535 = (0x1e * extract<7:0>(v11050))
  t536 = (0x1f * extract<7:0>(v11050))
  t537 = (0x20 * extract<7:0>(v11050))
  t538 = (0x21 * extract<7:0>(v11050))
  t539 = (0x22 * extract<7:0>(v11050))
  t540 = (0x23 * extract<7:0>(v11050))
  t541 = (0x24 * extract<7:0>(v11050))
  t542 = (0x25 * extract<7:0>(v11050))
  t543 = (0x26 * extract<7:0>(v11050))
  t544 = (0x27 * extract<7:0>(v11050))
  t545 = (0x28 * extract<7:0>(v11050))
  t546 = (0x29 * extract<7:0>(v11050))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18017ac68: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816b4521: mov rbp, rsp
    rbp = v2770;

    // 0x1816b452b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816b4536: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816b4542: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816b454b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1816b4557: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1816b4585: mov r8, rdx
    r8 = v2883;

    // 0x1816b458c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1816b459b: sub rax, r11
    rax = t1;

    // 0x1816b459e: mov rdx, rax
    rdx = v2902;

    // 0x1816b45a1: sub rdx, rcx
    rdx = t2;

    // 0x1816b45ae: add rsi, rdx
    rsi = t3;

    // 0x1816b45b1: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1816b45c1: add rcx, r11
    rcx = t4;

    // 0x1816b45c4: add rcx, rsi
    rcx = v2947;

    // 0x1816b45c7: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1816b45d6: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816b45e5: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1816b45f4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1816b4612: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1816b4621: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1816b4630: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816b4675: mov rsi, rcx
    rsi = v3095;

    // 0x1816b4678: mov r9, rcx
    r9 = v3095;

    // 0x1816b467b: xor rsi, rdx
    rsi = v3097;

    // 0x1816b4682: mov rcx, rsi
    rcx = v3110;

    // 0x1816b4689: mov rdi, rsi
    rdi = v3110;

    // 0x1816b4690: shr rdi, cl
    rdi = v3125;

    // 0x1816b469a: mov r8, rdi
    r8 = v3146;

    // 0x1816b46a7: mov rsi, r9
    rsi = v3101;

    // 0x1816b46aa: xor rsi, rdx
    rsi = v3152;

    // 0x1816b46b1: mov rcx, rsi
    rcx = v3163;

    // 0x1816b46b8: mov rdi, rsi
    rdi = v3163;

    // 0x1816b46dd: sub rdx, r11
    rdx = t5;

    // 0x1816b46f0: mov r10, r8
    r10 = v3150;

    // 0x1816b4707: sete bl
    rbx = t6;

    // 0x1816b4717: mov r8, r9
    r8 = v3101;

    // 0x1816b471a: mov r15, r9
    r15 = v3101;

    // 0x1816b4721: xor r8, rdi
    r8 = v3267;

    // 0x1816b4728: mov rcx, r8
    rcx = v3291;

    // 0x1816b472f: mov r9, r8
    r9 = v3291;

    // 0x1816b4743: mov r14, r10
    r14 = v3239;

    // 0x1816b4770: mov r8, r15
    r8 = v3271;

    // 0x1816b4773: xor r8, rdi
    r8 = v3377;

    // 0x1816b477a: mov rcx, r8
    rcx = v3388;

    // 0x1816b4781: mov r9, r8
    r9 = v3388;

    // 0x1816b47c4: lea rcx, [rsi + rdx]
    rcx = t7;

    // 0x1816b47c8: imul rcx, r8
    rcx = v3484;

    // 0x1816b47cc: mov r10, r8
    r10 = v3477;

    // 0x1816b47cf: add rsi, rax
    rsi = t8;

    // 0x1816b47d2: sub rsi, rcx
    rsi = t9;

    // 0x1816b47d5: add r13, r11
    r13 = t10;

    // 0x1816b47d8: add r13, rcx
    r13 = t11;

    // 0x1816b47db: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2883;

    // 0x1816b47e3: add r13, rsi
    r13 = v3516;

    // 0x1816b47f4: mov r9, qword ptr [rbp - 0x90]
    r9 = v2844;

    // 0x1816b480b: lea rsi, [rcx + rdx]
    rsi = t12;

    // 0x1816b480f: imul rsi, r8
    rsi = v3570;

    // 0x1816b481a: add rcx, rax
    rcx = t13;

    // 0x1816b481d: sub rcx, rsi
    rcx = t14;

    // 0x1816b4820: add rdi, r11
    rdi = t15;

    // 0x1816b482a: add rdi, rsi
    rdi = t16;

    // 0x1816b4831: add rdi, rcx
    rdi = v3622;

    // 0x1816b4834: mov rsi, rdi
    rsi = v3634;

    // 0x1816b4855: add rdx, rcx
    rdx = t17;

    // 0x1816b4858: add rcx, rax
    rcx = t18;

    // 0x1816b485b: imul rdx, r10
    rdx = v3674;

    // 0x1816b485f: sub rcx, rdx
    rcx = t19;

    // 0x1816b4862: add r8, r11
    r8 = t20;

    // 0x1816b4865: add r8, rdx
    r8 = t21;

    // 0x1816b486c: add r8, rcx
    r8 = v3710;

    // 0x1816b48b9: mov r13, r9
    r13 = v3747;

    // 0x1816b48c8: mov r15, r8
    r15 = v3751;

    // 0x1816b48fe: mov r9, rdi
    r9 = v3743;

    // 0x1816b4913: mov r14, r9
    r14 = v3892;

    // 0x1816b4938: mov rdx, r15
    rdx = v3816;

    // 0x1816b494d: mov r8, r13
    r8 = v3787;

    // 0x1816b4965: mov r10, rcx
    r10 = v4057;

    // 0x1816b4977: mov rsi, rcx
    rsi = v4087;

    // 0x1816b49ea: or rdi, rdx
    rdi = v4248;

    // 0x1816b4a16: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3743;

    // 0x1816b4a62: mov r8, qword ptr [rbp - 0x18]
    r8 = v3747;

    // 0x1816b4a6a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3751;

    // 0x1816b4a7e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4057;

    // 0x1816b4a87: mov rax, qword ptr [rbp - 0xc0]
    rax = v4087;

    // 0x1816b4ab5: mov r10, r8
    r10 = v4456;

    // 0x1816b4aba: mov r8, rdi
    r8 = v4465;

    // 0x1816b4b1d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4255;

    // 0x1816b4b27: or rdx, rax
    rdx = v4727;

    // 0x1816b4b31: mov rax, r11
    rax = v4752;

    // 0x1816b4b34: sub rax, rdx
    rax = v4754;

    // 0x1816b4b37: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3477;

    // 0x1816b4b3e: imul rax, r15
    rax = v4756;

    // 0x1816b4b49: mov rcx, r10
    rcx = v4770;

    // 0x1816b4b4c: sub rcx, rdx
    rcx = v4772;

    // 0x1816b4b4f: add rdx, rax
    rdx = v4766;

    // 0x1816b4b55: mov r9, qword ptr [rbp - 0x60]
    r9 = v2883;

    // 0x1816b4b6f: mov rax, rsi
    rax = v4804;

    // 0x1816b4b88: or rcx, rdx
    rcx = v4819;

    // 0x1816b4b8e: mov rdi, rsi
    rdi = v4804;

    // 0x1816b4ba8: or rcx, rdx
    rcx = v4921;

    // 0x1816b4bab: mov r13, r11
    r13 = v4752;

    // 0x1816b4bb1: imul r13, r15
    r13 = v4937;

    // 0x1816b4bb8: mov r12, r10
    r12 = v4770;

    // 0x1816b4bbe: mov r14, r12
    r14 = v4959;

    // 0x1816b4bc1: mov r8, r9
    r8 = v4798;

    // 0x1816b4bc8: mov rdx, r11
    rdx = v4752;

    // 0x1816b4bcb: sub rdx, rsi
    rdx = v4975;

    // 0x1816b4bce: imul rdx, r15
    rdx = v4977;

    // 0x1816b4bd2: mov rcx, r10
    rcx = v4770;

    // 0x1816b4bd5: mov r9, r10
    r9 = v4770;

    // 0x1816b4bd8: sub rcx, rsi
    rcx = v4989;

    // 0x1816b4bde: add rdx, rsi
    rdx = v4985;

    // 0x1816b4be5: mov r10, r8
    r10 = v4969;

    // 0x1816b4bfc: mov r8, rax
    r8 = v5057;

    // 0x1816b4c03: or rsi, r8
    rsi = v5033;

    // 0x1816b4c29: or rsi, r8
    rsi = v5121;

    // 0x1816b4c2c: mov rax, r11
    rax = v4752;

    // 0x1816b4c32: imul rax, r15
    rax = v5137;

    // 0x1816b4c36: mov rdi, r9
    rdi = v4991;

    // 0x1816b4c71: mov r8, qword ptr [rbp - 0x90]
    r8 = v2844;

    // 0x1816b4cd6: mov rdi, rsi
    rdi = v5338;

    // 0x1816b4cec: mov r10, rsi
    r10 = v5359;

    // 0x1816b4d02: mov r15, qword ptr [rbp - 0x88]
    r15 = v3002;

    // 0x1816b4d0c: mov rcx, r9
    rcx = v5381;

    // 0x1816b4d24: mov r11, rdi
    r11 = v5340;

    // 0x1816b4d2e: imul rsi, rcx
    rsi = v5401;

    // 0x1816b4d35: mov rbx, r15
    rbx = v5379;

    // 0x1816b4d45: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2976;

    // 0x1816b4d5d: mov rsi, r9
    rsi = v5381;

    // 0x1816b4d70: imul rdi, rcx
    rdi = v5491;

    // 0x1816b4d84: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2989;

    // 0x1816b4d9c: mov rsi, r9
    rsi = v5381;

    // 0x1816b4daf: imul rdi, rcx
    rdi = v5555;

    // 0x1816b4dc3: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3041;

    // 0x1816b4ddb: mov rsi, r9
    rsi = v5381;

    // 0x1816b4dee: imul rdi, rcx
    rdi = v5619;

    // 0x1816b4e02: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3015;

    // 0x1816b4e1a: mov rsi, r9
    rsi = v5381;

    // 0x1816b4e2d: imul rdi, rcx
    rdi = v5683;

    // 0x1816b4e41: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3028;

    // 0x1816b4e59: mov rsi, r9
    rsi = v5381;

    // 0x1816b4e6c: imul rdi, rcx
    rdi = v5747;

    // 0x1816b4e80: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2805;

    // 0x1816b4e98: mov rsi, r9
    rsi = v5381;

    // 0x1816b4eab: imul rdi, rcx
    rdi = v5811;

    // 0x1816b4ebf: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2898;

    // 0x1816b4eea: imul rdx, rcx
    rdx = v5881;

    // 0x1816b4f2d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2831;

    // 0x1816b4f3a: sub rcx, r14
    rcx = v5963;

    // 0x1816b4f4a: lea rax, [r14 + r13]
    rax = v4949;

    // 0x1816b4f4e: sub r12, r14
    r12 = v4959;

    // 0x1816b4f59: add rax, rdx
    rax = v5989;

    // 0x1816b4f5c: sub r12, rdx
    r12 = v5991;

    // 0x1816b4f6f: mov rsi, rcx
    rsi = v6032;

    // 0x1816b4fa2: add rcx, rdx
    rcx = v6080;

    // 0x1816b4fb3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3530;

    // 0x1816b4fb7: mov r15, qword ptr [rax + rcx]
    r15 = v6099;

    // 0x1816b4fc5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3634;

    // 0x1816b4fc9: mov rdx, qword ptr [rax + rcx]
    rdx = v6099;

    // 0x1816b4fd7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3722;

    // 0x1816b4fdb: mov r10, qword ptr [rax + rcx]
    r10 = v6099;

    // 0x1816b4ff4: mov r13, rdx
    r13 = v6128;

    // 0x1816b5008: mov r12, r10
    r12 = v6134;

    // 0x1816b506f: mov rcx, r12
    rcx = v6199;

    // 0x1816b5082: mov r12, r13
    r12 = v6168;

    // 0x1816b5127: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6122;

    // 0x1816b5177: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6134;

    // 0x1816b517f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6128;

    // 0x1816b5190: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6447;

    // 0x1816b51c1: mov r10, rdi
    r10 = v6813;

    // 0x1816b51c6: mov r8, rsi
    r8 = v6804;

    // 0x1816b5223: mov r9, qword ptr [rbp - 0x10]
    r9 = v6601;

    // 0x1816b5238: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3101;

    // 0x1816b523c: xor rdi, rsi
    rdi = v7089;

    // 0x1816b5243: mov rcx, rdi
    rcx = v7100;

    // 0x1816b524a: mov rdx, rdi
    rdx = v7100;

    // 0x1816b5254: or r9, rax
    r9 = v7082;

    // 0x1816b526c: mov r10, qword ptr [rbp - 0x50]
    r10 = v3743;

    // 0x1816b5270: mov r8, r10
    r8 = v7156;

    // 0x1816b5273: xor r8, rdi
    r8 = v7154;

    // 0x1816b527a: mov rcx, r8
    rcx = v7167;

    // 0x1816b5281: mov rsi, r8
    rsi = v7167;

    // 0x1816b52a9: mov r8, r10
    r8 = v7156;

    // 0x1816b52ac: xor r8, rdi
    r8 = v7217;

    // 0x1816b52b3: mov rcx, r8
    rcx = v7228;

    // 0x1816b52ba: mov rdx, r8
    rdx = v7228;

    // 0x1816b52d6: sub rdi, r9
    rdi = v7268;

    // 0x1816b52d9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3477;

    // 0x1816b52e0: imul rdi, r8
    rdi = v7281;

    // 0x1816b52f2: sub rcx, r9
    rcx = v7306;

    // 0x1816b52f8: mov r11, qword ptr [rbp - 0x60]
    r11 = v2883;

    // 0x1816b5307: imul rax, r8
    rax = v7198;

    // 0x1816b5329: mov r8, r10
    r8 = v7156;

    // 0x1816b532c: xor r8, rsi
    r8 = v7365;

    // 0x1816b5333: mov rcx, r8
    rcx = v7376;

    // 0x1816b533a: mov r9, r8
    r9 = v7376;

    // 0x1816b5372: mov r8, r10
    r8 = v7156;

    // 0x1816b5375: xor r8, rdi
    r8 = v7452;

    // 0x1816b537c: mov rcx, r8
    rcx = v7463;

    // 0x1816b5383: mov r9, r8
    r9 = v7463;

    // 0x1816b53b2: mov r9, rcx
    r9 = v7528;

    // 0x1816b53c6: mov r8, r10
    r8 = v7156;

    // 0x1816b53c9: xor r8, rsi
    r8 = v7548;

    // 0x1816b53d0: mov rcx, r8
    rcx = v7559;

    // 0x1816b53d7: mov rdi, r8
    rdi = v7559;

    // 0x1816b53ff: add r12, rax
    r12 = v7341;

    // 0x1816b540c: mov r14, qword ptr [rbp - 0x68]
    r14 = v2818;

    // 0x1816b5410: mov rax, r14
    rax = v7638;

    // 0x1816b5413: xor rax, rsi
    rax = t22;

    // 0x1816b5416: imul rax, rsi
    rax = t23;

    // 0x1816b541a: mov rcx, rax
    rcx = v7649;

    // 0x1816b541d: shr rcx, 0x3c
    rcx = t24;

    // 0x1816b5421: mov rdx, rax
    rdx = v7649;

    // 0x1816b5424: shr rdx, 0x20
    rdx = t25;

    // 0x1816b5428: shr rdx, cl
    rdx = t26;

    // 0x1816b542b: xor rdx, rax
    rdx = t27;

    // 0x1816b5438: mov r8, r14
    r8 = v7638;

    // 0x1816b543b: xor r8, rdi
    r8 = t28;

    // 0x1816b543e: imul r8, rdi
    r8 = t29;

    // 0x1816b5442: mov rcx, r8
    rcx = v7696;

    // 0x1816b5445: shr rcx, 0x3c
    rcx = t30;

    // 0x1816b5449: mov rax, r8
    rax = v7696;

    // 0x1816b544c: shr rax, 0x20
    rax = t31;

    // 0x1816b5450: shr rax, cl
    rax = t32;

    // 0x1816b5453: imul rdx, rsi
    rdx = t33;

    // 0x1816b5457: xor rax, r8
    rax = t34;

    // 0x1816b545a: imul rax, rdi
    rax = t35;

    // 0x1816b545e: mov r13, qword ptr [rbp - 0x90]
    r13 = v2844;

    // 0x1816b5480: mov r8, rsi
    r8 = v7772;

    // 0x1816b5487: xor rdx, rax
    rdx = t36;

    // 0x1816b54a5: mov rsi, r14
    rsi = v7638;

    // 0x1816b54a8: xor rsi, rdx
    rsi = t37;

    // 0x1816b54ab: imul rsi, rdx
    rsi = t38;

    // 0x1816b54af: mov rcx, rsi
    rcx = v7821;

    // 0x1816b54b2: shr rcx, 0x3c
    rcx = t39;

    // 0x1816b54b6: mov rdi, rsi
    rdi = v7821;

    // 0x1816b54b9: shr rdi, 0x20
    rdi = t40;

    // 0x1816b54bd: shr rdi, cl
    rdi = t41;

    // 0x1816b54c0: xor rdi, rsi
    rdi = t42;

    // 0x1816b54c3: imul rdi, rdx
    rdi = t43;

    // 0x1816b54c7: xor rdi, rax
    rdi = t44;

    // 0x1816b54d7: sete bl
    rbx = t45;

    // 0x1816b54e7: mov rsi, r14
    rsi = v7638;

    // 0x1816b54ea: xor rsi, rdx
    rsi = t46;

    // 0x1816b54ed: imul rsi, rdx
    rsi = t47;

    // 0x1816b54f1: mov rcx, rsi
    rcx = v7895;

    // 0x1816b54f4: shr rcx, 0x3c
    rcx = t48;

    // 0x1816b54f8: mov rdi, rsi
    rdi = v7895;

    // 0x1816b54fb: shr rdi, 0x20
    rdi = t49;

    // 0x1816b54ff: shr rdi, cl
    rdi = t50;

    // 0x1816b5502: xor rdi, rsi
    rdi = t51;

    // 0x1816b5505: imul rdi, rdx
    rdi = t52;

    // 0x1816b5509: xor rdi, rax
    rdi = t53;

    // 0x1816b5519: sete r11b
    r11 = t54;

    // 0x1816b552b: mov rsi, r14
    rsi = v7638;

    // 0x1816b552e: xor rsi, rdx
    rsi = t55;

    // 0x1816b5531: imul rsi, rdx
    rsi = t56;

    // 0x1816b5535: mov rcx, rsi
    rcx = v7969;

    // 0x1816b5538: shr rcx, 0x3c
    rcx = t57;

    // 0x1816b553c: mov rdi, rsi
    rdi = v7969;

    // 0x1816b553f: shr rdi, 0x20
    rdi = t58;

    // 0x1816b5543: shr rdi, cl
    rdi = t59;

    // 0x1816b5546: xor rdi, rsi
    rdi = t60;

    // 0x1816b5549: imul rdi, rdx
    rdi = t61;

    // 0x1816b554d: xor rdi, rax
    rdi = t62;

    // 0x1816b5557: mov rdx, rdi
    rdx = v8009;

    // 0x1816b555a: sub rdx, r12
    rdx = t63;

    // 0x1816b555d: sub rdx, r8
    rdx = v8029;

    // 0x1816b556a: mov rdi, r14
    rdi = v7638;

    // 0x1816b556d: xor rdi, rsi
    rdi = t64;

    // 0x1816b5570: imul rdi, rsi
    rdi = t65;

    // 0x1816b5574: mov rcx, rdi
    rcx = v8056;

    // 0x1816b5577: shr rcx, 0x3c
    rcx = t66;

    // 0x1816b557b: mov rax, rdi
    rax = v8056;

    // 0x1816b557e: shr rax, 0x20
    rax = t67;

    // 0x1816b5582: shr rax, cl
    rax = t68;

    // 0x1816b558f: add r10, rdx
    r10 = t69;

    // 0x1816b5592: xor rax, rdi
    rax = t70;

    // 0x1816b5595: imul rax, rsi
    rax = t71;

    // 0x1816b55a3: mov rsi, r14
    rsi = v7638;

    // 0x1816b55a6: xor rsi, rdx
    rsi = t72;

    // 0x1816b55a9: imul rsi, rdx
    rsi = t73;

    // 0x1816b55ad: mov rcx, rsi
    rcx = v8117;

    // 0x1816b55b0: shr rcx, 0x3c
    rcx = t74;

    // 0x1816b55b4: mov rdi, rsi
    rdi = v8117;

    // 0x1816b55b7: shr rdi, 0x20
    rdi = t75;

    // 0x1816b55bb: shr rdi, cl
    rdi = t76;

    // 0x1816b55be: xor rdi, rsi
    rdi = t77;

    // 0x1816b55c1: imul rdi, rdx
    rdi = t78;

    // 0x1816b55c5: xor rdi, rax
    rdi = t79;

    // 0x1816b55d2: xor rdx, rdi
    rdx = t80;

    // 0x1816b55df: mov r8, r14
    r8 = v7638;

    // 0x1816b55e2: xor r8, rdi
    r8 = t81;

    // 0x1816b55e5: imul r8, rdi
    r8 = t82;

    // 0x1816b55e9: mov rcx, r8
    rcx = v8184;

    // 0x1816b55ec: shr rcx, 0x3c
    rcx = t83;

    // 0x1816b55f0: mov rsi, r8
    rsi = v8184;

    // 0x1816b55f3: shr rsi, 0x20
    rsi = t84;

    // 0x1816b55f7: shr rsi, cl
    rsi = t85;

    // 0x1816b55fa: xor rsi, r8
    rsi = t86;

    // 0x1816b55fd: imul rsi, rdi
    rsi = t87;

    // 0x1816b5601: xor rsi, rax
    rsi = t88;

    // 0x1816b560e: mov r8, r14
    r8 = v7638;

    // 0x1816b5611: xor r8, rdi
    r8 = t89;

    // 0x1816b5614: imul r8, rdi
    r8 = t90;

    // 0x1816b5618: mov rcx, r8
    rcx = v8242;

    // 0x1816b561b: shr rcx, 0x3c
    rcx = t91;

    // 0x1816b561f: mov r9, r8
    r9 = v8242;

    // 0x1816b5622: shr r9, 0x20
    r9 = t92;

    // 0x1816b5626: shr r9, cl
    r9 = t93;

    // 0x1816b5633: xor rcx, rsi
    rcx = t94;

    // 0x1816b5636: or rcx, rdx
    rcx = t95;

    // 0x1816b5639: xor r9, r8
    r9 = t96;

    // 0x1816b563c: imul r9, rdi
    r9 = t97;

    // 0x1816b5640: xor r9, rax
    r9 = t98;

    // 0x1816b564d: xor rdx, r9
    rdx = t99;

    // 0x1816b5650: and bl, byte ptr [rbp - 0x38]
    rbx = t100;

    // 0x1816b5653: and bl, r11b
    rbx = t101;

    // 0x1816b5656: movzx esi, bl
    rsi = t102;

    // 0x1816b5664: mov r9, qword ptr [rbp - 0x70]
    r9 = v5361;

    // 0x1816b566e: mov r11, qword ptr [rbp - 0x18]
    r11 = v7772;

    // 0x1816b5684: add rsi, r12
    rsi = v7628;

    // 0x1816b56a1: or rdx, rcx
    rdx = t103;

    // 0x1816b56a4: sete bl
    rbx = t104;

    // 0x1816b56b5: xor r14, rdx
    r14 = t105;

    // 0x1816b56b8: imul r14, rdx
    r14 = t106;

    // 0x1816b56bc: mov rcx, r14
    rcx = v8455;

    // 0x1816b56bf: shr rcx, 0x3c
    rcx = t107;

    // 0x1816b56c3: mov r8, r14
    r8 = v8455;

    // 0x1816b56c6: shr r8, 0x20
    r8 = t108;

    // 0x1816b56ca: shr r8, cl
    r8 = t109;

    // 0x1816b56cd: xor r8, r14
    r8 = t110;

    // 0x1816b56d0: imul r8, rdx
    r8 = t111;

    // 0x1816b56d4: xor r8, rax
    r8 = t112;

    // 0x1816b56de: mov rcx, r8
    rcx = v8495;

    // 0x1816b56e1: sub rcx, r12
    rcx = t113;

    // 0x1816b56e4: sub rcx, r11
    rcx = v8515;

    // 0x1816b56e7: sub rcx, r10
    rcx = v8523;

    // 0x1816b56ea: sub rcx, r15
    rcx = v8531;

    // 0x1816b56f7: add r11, rcx
    r11 = t114;

    // 0x1816b5710: add rsi, rax
    rsi = v8391;

    // 0x1816b572a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3054;

    // 0x1816b5731: mov rdi, r10
    rdi = v8612;

    // 0x1816b5734: xor rdi, rsi
    rdi = v8610;

    // 0x1816b573b: mov rcx, rdi
    rcx = v8623;

    // 0x1816b5742: mov rbx, rdi
    rbx = v8623;

    // 0x1816b5756: mov rdx, r10
    rdx = v8612;

    // 0x1816b5759: xor rdx, r8
    rdx = v8652;

    // 0x1816b5760: mov rcx, rdx
    rcx = v8663;

    // 0x1816b5767: mov rax, rdx
    rax = v8663;

    // 0x1816b5782: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5340;

    // 0x1816b57b6: mov rdx, r10
    rdx = v8612;

    // 0x1816b57b9: xor rdx, rax
    rdx = v8765;

    // 0x1816b57c0: mov rcx, rdx
    rcx = v8776;

    // 0x1816b57c7: mov rdi, rdx
    rdi = v8776;

    // 0x1816b57ed: mov rax, rcx
    rax = v8840;

    // 0x1816b5801: mov rdi, r10
    rdi = v8612;

    // 0x1816b5804: xor rdi, r8
    rdi = v8855;

    // 0x1816b580b: mov rcx, rdi
    rcx = v8866;

    // 0x1816b5812: mov rdx, rdi
    rdx = v8866;

    // 0x1816b5854: xor r10, rsi
    r10 = v8957;

    // 0x1816b585b: mov rcx, r10
    rcx = v8966;

    // 0x1816b5862: mov rdx, r10
    rdx = v8966;

    // 0x1816b5869: shr rdx, cl
    rdx = v8981;

    // 0x1816b586c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7129;

    // 0x1816b5870: mov r9, qword ptr [rbp - 0x160]
    r9 = v7291;

    // 0x1816b5877: add rcx, r9
    rcx = v8997;

    // 0x1816b587a: mov r13, qword ptr [rbp - 0x98]
    r13 = v7326;

    // 0x1816b5881: mov rcx, qword ptr [r13 + rcx]
    rcx = v6099;

    // 0x1816b5893: sub rdx, qword ptr [rbp - 0x18]
    rdx = v9029;

    // 0x1816b5897: sub rdx, qword ptr [rbp - 0x148]
    rdx = v9037;

    // 0x1816b589e: sub rdx, r15
    rdx = v9045;

    // 0x1816b58a1: sub rdx, r11
    rdx = v9053;

    // 0x1816b58a4: sub rdx, r14
    rdx = v9061;

    // 0x1816b58bb: add r12, qword ptr [rbp - 0x158]
    r12 = v9087;

    // 0x1816b58c2: add r12, qword ptr [rbp - 0x150]
    r12 = v9095;

    // 0x1816b58c9: add r12, r14
    r12 = v9103;

    // 0x1816b58e4: mov r8, rsi
    r8 = v9131;

    // 0x1816b58eb: add rdx, rax
    rdx = v9121;

    // 0x1816b58ee: mov rbx, rdx
    rbx = v9155;

    // 0x1816b590c: mov rax, qword ptr [rbp - 0x110]
    rax = v2805;

    // 0x1816b5913: mov rdx, qword ptr [rbp - 0x180]
    rdx = v5179;

    // 0x1816b591a: sub rax, rdx
    rax = v9201;

    // 0x1816b591d: or r8, qword ptr [rbp - 0x68]
    r8 = v8725;

    // 0x1816b5921: mov r12, qword ptr [rbp - 0x58]
    r12 = v8409;

    // 0x1816b5925: mov r15, r12
    r15 = v9220;

    // 0x1816b5928: mov r14, qword ptr [rbp - 0x50]
    r14 = v7744;

    // 0x1816b592c: or r15, r14
    r15 = v9224;

    // 0x1816b592f: mov r13, qword ptr [rbp - 0x28]
    r13 = v8557;

    // 0x1816b5933: or r15, r13
    r15 = v9233;

    // 0x1816b5936: or r15, r8
    r15 = v9213;

    // 0x1816b5939: mov r10, qword ptr [rbp - 0x30]
    r10 = v8332;

    // 0x1816b593d: or r15, r10
    r15 = v9249;

    // 0x1816b5940: or r15, r9
    r15 = v9194;

    // 0x1816b5943: imul rax, r15
    rax = v9205;

    // 0x1816b5947: add rax, rdx
    rax = v9265;

    // 0x1816b594a: mov rdx, rax
    rdx = v9269;

    // 0x1816b594d: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3446;

    // 0x1816b5954: or rsi, qword ptr [rbp - 0x1a8]
    rsi = v3353;

    // 0x1816b595b: mov rax, qword ptr [rbp - 0xd8]
    rax = v2989;

    // 0x1816b5962: sub rcx, rax
    rcx = t115;

    // 0x1816b5965: or rsi, qword ptr [rbp - 0x1b0]
    rsi = v3243;

    // 0x1816b596c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2673;

    // 0x1816b5982: or rdx, qword ptr [rbp - 0x178]
    rdx = v7528;

    // 0x1816b5991: or r14, r10
    r14 = v9249;

    // 0x1816b5994: add rcx, rax
    rcx = v9288;

    // 0x1816b5997: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2930;

    // 0x1816b599e: mov rdx, rsi
    rdx = v9370;

    // 0x1816b59a1: sub rdx, rcx
    rdx = t116;

    // 0x1816b59a4: mov rax, r14
    rax = v9355;

    // 0x1816b59b9: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2844;

    // 0x1816b59c3: sub r11, rcx
    r11 = t117;

    // 0x1816b59c6: sub r11, rax
    r11 = v9410;

    // 0x1816b59d3: add rbx, r11
    rbx = t118;

    // 0x1816b59d6: sub rdx, rax
    rdx = v9374;

    // 0x1816b59d9: add rax, rcx
    rax = v9362;

    // 0x1816b59e0: sub rdx, rbx
    rdx = v9436;

    // 0x1816b59e3: add rax, rbx
    rax = v9444;

    // 0x1816b59e6: mov r12, r8
    r12 = v9213;

    // 0x1816b59e9: mov r10, r8
    r10 = v9213;

    // 0x1816b59ec: or r12, r13
    r12 = v9233;

    // 0x1816b59f3: add rax, rdx
    rax = v9464;

    // 0x1816b5a03: mov r8, rdi
    r8 = v9401;

    // 0x1816b5a06: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3015;

    // 0x1816b5a23: lea rcx, [rsi + r11]
    rcx = t119;

    // 0x1816b5a31: and rdx, rcx
    rdx = t120;

    // 0x1816b5a39: add rdi, rbx
    rdi = v9506;

    // 0x1816b5a3c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2963;

    // 0x1816b5a43: sub rcx, rdi
    rcx = t121;

    // 0x1816b5a4d: mov rbx, r14
    rbx = v9355;

    // 0x1816b5a54: mov rcx, rsi
    rcx = v9370;

    // 0x1816b5a57: shr rcx, 0x21
    rcx = t122;

    // 0x1816b5a5e: adc ecx, 0
    rcx = t123;

    // 0x1816b5a61: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2673;

    // 0x1816b5a6c: shl rcx, 0x21
    rcx = t124;

    // 0x1816b5a70: or rcx, rdx
    rcx = t125;

    // 0x1816b5a78: mov dl, byte ptr [rbp - 3]
    rdx = t126;

    // 0x1816b5a7d: mov sil, byte ptr [rbp - 2]
    rsi = t127;

    // 0x1816b5a81: or sil, dl
    rsi = t128;

    // 0x1816b5a84: and sil, al
    rsi = t129;

    // 0x1816b5a87: movzx eax, sil
    rax = t130;

    // 0x1816b5a8b: mov r13, r10
    r13 = v9474;

    // 0x1816b5a8e: or rax, r10
    rax = v9662;

    // 0x1816b5a91: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3015;

    // 0x1816b5a98: sub r11, rcx
    r11 = t131;

    // 0x1816b5a9b: imul r11, rax
    r11 = t132;

    // 0x1816b5a9f: add r11, rcx
    r11 = t133;

    // 0x1816b5aa2: sub rcx, rdi
    rcx = t134;

    // 0x1816b5aa5: sub rcx, rbx
    rcx = v9695;

    // 0x1816b5aa8: mov r10, qword ptr [rbp - 0x58]
    r10 = v8409;

    // 0x1816b5ab0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9553;

    // 0x1816b5ab7: sub rdx, rbx
    rdx = v9717;

    // 0x1816b5aba: sub rdx, rcx
    rdx = v9719;

    // 0x1816b5ac1: add rbx, rdi
    rbx = v9543;

    // 0x1816b5ac4: add rbx, rcx
    rbx = v9739;

    // 0x1816b5ac7: add rbx, rdx
    rbx = v9747;

    // 0x1816b5aca: mov r12, r14
    r12 = v9604;

    // 0x1816b5ad4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2976;

    // 0x1816b5adb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5205;

    // 0x1816b5ae2: sub rcx, rdx
    rcx = v9776;

    // 0x1816b5ae5: imul rcx, r15
    rcx = v9780;

    // 0x1816b5ae9: add rcx, rdx
    rcx = v9788;

    // 0x1816b5afd: mov r14, r8
    r14 = v9504;

    // 0x1816b5b03: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2989;

    // 0x1816b5b0a: sub rsi, rcx
    rsi = t135;

    // 0x1816b5b17: add rdx, rsi
    rdx = t136;

    // 0x1816b5b27: imul rdx, rax
    rdx = t137;

    // 0x1816b5b2b: add rsi, rdx
    rsi = t138;

    // 0x1816b5b36: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2898;

    // 0x1816b5b3d: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2930;

    // 0x1816b5b44: sub rcx, rdx
    rcx = t139;

    // 0x1816b5b47: imul rcx, rax
    rcx = t140;

    // 0x1816b5b4b: add rcx, rdx
    rcx = t141;

    // 0x1816b5b5e: mov rax, qword ptr [rbp - 0x128]
    rax = v3028;

    // 0x1816b5b65: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5192;

    // 0x1816b5b6c: sub rax, rcx
    rax = v9921;

    // 0x1816b5b6f: imul rax, r15
    rax = v9925;

    // 0x1816b5b73: add rax, rcx
    rax = v9933;

    // 0x1816b5b7e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3041;

    // 0x1816b5b85: sub rcx, qword ptr [rbp - 0x188]
    rcx = t142;

    // 0x1816b5b96: add rax, rcx
    rax = t143;

    // 0x1816b5b99: imul rax, r15
    rax = v9968;

    // 0x1816b5b9d: add rax, qword ptr [rbp - 0x190]
    rax = v9976;

    // 0x1816b5bac: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3054;

    // 0x1816b5bb3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6122;

    // 0x1816b5bba: sub rcx, rsi
    rcx = v9999;

    // 0x1816b5bbd: mov r11, qword ptr [rbp - 0x50]
    r11 = v9355;

    // 0x1816b5bc1: or r9, r11
    r9 = v9194;

    // 0x1816b5bc8: mov r8, qword ptr [rbp - 0x28]
    r8 = v8557;

    // 0x1816b5bcc: mov rax, r8
    rax = v10024;

    // 0x1816b5bcf: or rax, r10
    rax = v9711;

    // 0x1816b5bd2: mov rdx, qword ptr [rbp - 0x198]
    rdx = v5914;

    // 0x1816b5bd9: sub rdx, rsi
    rdx = v10035;

    // 0x1816b5bdc: sub rdx, r9
    rdx = v10037;

    // 0x1816b5be7: sub rcx, r9
    rcx = v10003;

    // 0x1816b5bea: add rax, rdx
    rax = v10053;

    // 0x1816b5bed: sub rcx, rdx
    rcx = v10059;

    // 0x1816b5bf4: add rcx, rax
    rcx = v10067;

    // 0x1816b5bf7: mov rdi, rcx
    rdi = v10087;

    // 0x1816b5bfa: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3080;

    // 0x1816b5c12: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3067;

    // 0x1816b5c3b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5361;

    // 0x1816b5c41: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5340;

    // 0x1816b5c4b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2883;

    // 0x1816b5c56: mov r15, qword ptr [rbp - 0x168]
    r15 = v8840;

    // 0x1816b5c60: mov dl, byte ptr [rbp - 0x20]
    rdx = t144;

    // 0x1816b5c63: and dl, byte ptr [rbp - 0x1c]
    rdx = t145;

    // 0x1816b5c66: and dl, byte ptr [rbp - 0x38]
    rdx = t146;

    // 0x1816b5c69: movzx edx, dl
    rdx = t147;

    // 0x1816b5c8f: mov rax, r15
    rax = v10207;

    // 0x1816b5ca1: add rdx, r9
    rdx = v10314;

    // 0x1816b5ca4: add rax, qword ptr [rbp - 0xc0]
    rax = v5249;

    // 0x1816b5cd7: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2792;

    // 0x1816b5cde: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8495;

    // 0x1816b5ce5: add rcx, rsi
    rcx = t148;

    // 0x1816b5ce8: sub rcx, rax
    rcx = t149;

    // 0x1816b5ceb: mov rdx, rcx
    rdx = v10401;

    // 0x1816b5cf8: add rcx, rdx
    rcx = t150;

    // 0x1816b5cff: add rcx, rax
    rcx = v10382;

    // 0x1816b5d1c: mov r9, qword ptr [rbp - 0x68]
    r9 = v8725;

    // 0x1816b5d24: add rdx, rax
    rdx = v10445;

    // 0x1816b5d39: add rax, qword ptr [rbp - 0xa0]
    rax = t151;

    // 0x1816b5d45: mov r10, qword ptr [rbp - 0x140]
    r10 = v2831;

    // 0x1816b5d56: sub rdx, rax
    rdx = v10494;

    // 0x1816b5d5c: mov rcx, rsi
    rcx = v10389;

    // 0x1816b5d62: add rcx, rax
    rcx = v10514;

    // 0x1816b5d76: add rax, rdx
    rax = v10532;

    // 0x1816b5d8b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9333;

    // 0x1816b5dab: add rcx, rdx
    rcx = v10577;

    // 0x1816b5db2: sub rdx, rcx
    rdx = v10573;

    // 0x1816b5dbf: add rsi, rdx
    rsi = v10599;

    // 0x1816b5dc7: sub rdx, rsi
    rdx = v10591;

    // 0x1816b5dd4: add rdi, rdx
    rdi = v10621;

    // 0x1816b5ddb: sub rdx, rdi
    rdx = v10613;

    // 0x1816b5de8: add r8, rdx
    r8 = v10643;

    // 0x1816b5def: sub rdx, r8
    rdx = v10635;

    // 0x1816b5dfc: add r9, rdx
    r9 = v10665;

    // 0x1816b5e04: add rax, r10
    rax = v10492;

    // 0x1816b5e07: add rax, rcx
    rax = v10679;

    // 0x1816b5e0a: add rax, rsi
    rax = v10687;

    // 0x1816b5e0d: add rax, rdi
    rax = v10695;

    // 0x1816b5e10: add rax, r8
    rax = v10703;

    // 0x1816b5e13: add rax, r9
    rax = v10711;

    // 0x1816b5e31: pop rbp
    rbp = v2057;

    // 0x1804044ed: mov rsp, r12
    rsp = v9763;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9277;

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
    rcx = v9487;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9755;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9792;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9856;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9891;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9687;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9937;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9980;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10095;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v10785;

    // 0x180198970: mov r8, rcx
    r8 = v10785;

    // 0x180198973: imul r8, rax
    r8 = t152;

    // 0x180198977: mov r14, r8
    r14 = v10923;

    // 0x18019897a: shr r14, 0x20
    r14 = t153;

    // 0x18019897e: mov rcx, r8
    rcx = v10923;

    // 0x180198981: shr rcx, 0x3c
    rcx = t154;

    // 0x180198985: shr r14, cl
    r14 = t155;

    // 0x180198988: mov rsi, rdx
    rsi = v10787;

    // 0x18019898b: xor r14, r8
    r14 = t156;

    // 0x18019898e: imul r14, rax
    r14 = t157;

    // 0x180198992: xor r14, rdi
    r14 = t158;

    // 0x18019899f: imul rax, r14
    rax = t159;

    // 0x1801989aa: neg rax
    rax = t160;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t161;

    // 0x1801989c6: neg rax
    rax = t162;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t163;

    // 0x1801989e2: neg rax
    rax = t164;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t165;

    // 0x180198a01: xor r8, rdi
    r8 = t166;

    // 0x180198a04: xor r8, rax
    r8 = t167;

    // 0x180198a11: imul rax, r14
    rax = t168;

    // 0x180198a1c: sub r9, rax
    r9 = t169;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee7f = t177;
    *(uint8_t*)0x7fff001fee7e = t178;
    *(uint8_t*)0x7fff001fee7d = t179;
    *(uint8_t*)0x7fff001fee7c = t180;
    *(uint8_t*)0x7fff001fee7b = t181;
    *(uint8_t*)0x7fff001fee7a = t182;
    *(uint8_t*)0x7fff001fee79 = t183;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001feebf = t191;
    *(uint8_t*)0x7fff001feebe = t192;
    *(uint8_t*)0x7fff001feebd = t193;
    *(uint8_t*)0x7fff001feebc = t194;
    *(uint8_t*)0x7fff001feebb = t195;
    *(uint8_t*)0x7fff001feeba = t196;
    *(uint8_t*)0x7fff001feeb9 = t197;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t198;
    *(uint8_t*)0x7fff001feec6 = t199;
    *(uint8_t*)0x7fff001feec5 = t200;
    *(uint8_t*)0x7fff001feec4 = t201;
    *(uint8_t*)0x7fff001feec3 = t202;
    *(uint8_t*)0x7fff001feec2 = t203;
    *(uint8_t*)0x7fff001feec1 = t204;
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
    *(uint8_t*)0x7fff001feee7 = t205;
    *(uint8_t*)0x7fff001feee6 = t206;
    *(uint8_t*)0x7fff001feee5 = t207;
    *(uint8_t*)0x7fff001feee4 = t208;
    *(uint8_t*)0x7fff001feee3 = t209;
    *(uint8_t*)0x7fff001feee2 = t210;
    *(uint8_t*)0x7fff001feee1 = t211;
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
    *(uint8_t*)0x7fff001feeff = t212;
    *(uint8_t*)0x7fff001feefe = t213;
    *(uint8_t*)0x7fff001feefd = t214;
    *(uint8_t*)0x7fff001feefc = t215;
    *(uint8_t*)0x7fff001feefb = t216;
    *(uint8_t*)0x7fff001feefa = t217;
    *(uint8_t*)0x7fff001feef9 = t218;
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
    *(uint8_t*)0x7fff001fef0f = t219;
    *(uint8_t*)0x7fff001fef0e = t220;
    *(uint8_t*)0x7fff001fef0d = t221;
    *(uint8_t*)0x7fff001fef0c = t222;
    *(uint8_t*)0x7fff001fef0b = t223;
    *(uint8_t*)0x7fff001fef0a = t224;
    *(uint8_t*)0x7fff001fef09 = t225;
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
    *(uint8_t*)0x7fff001fef37 = t226;
    *(uint8_t*)0x7fff001fef36 = t227;
    *(uint8_t*)0x7fff001fef35 = t228;
    *(uint8_t*)0x7fff001fef34 = t229;
    *(uint8_t*)0x7fff001fef33 = t230;
    *(uint8_t*)0x7fff001fef32 = t231;
    *(uint8_t*)0x7fff001fef31 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef7f = t240;
    *(uint8_t*)0x7fff001fef7e = t241;
    *(uint8_t*)0x7fff001fef7d = t242;
    *(uint8_t*)0x7fff001fef7c = t243;
    *(uint8_t*)0x7fff001fef7b = t244;
    *(uint8_t*)0x7fff001fef7a = t245;
    *(uint8_t*)0x7fff001fef79 = t246;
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
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e37d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017ac79: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017ac8a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816b4520: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816b452f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x50;
    *(uint8_t*)0x7fff001fecfe = 0x17;
    *(uint8_t*)0x7fff001fecfd = 0x8b;
    *(uint8_t*)0x7fff001fecfc = 0x5;
    *(uint8_t*)0x7fff001fecfb = 0x84;
    *(uint8_t*)0x7fff001fecfa = 0x4;
    *(uint8_t*)0x7fff001fecf9 = 0x3a;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1816b453b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t254;
    *(uint8_t*)0x7fff001fed26 = t255;
    *(uint8_t*)0x7fff001fed25 = t256;
    *(uint8_t*)0x7fff001fed24 = t257;
    *(uint8_t*)0x7fff001fed23 = t258;
    *(uint8_t*)0x7fff001fed22 = t259;
    *(uint8_t*)0x7fff001fed21 = t260;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x1816b4547: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t261;
    *(uint8_t*)0x7fff001fedce = t262;
    *(uint8_t*)0x7fff001fedcd = t263;
    *(uint8_t*)0x7fff001fedcc = t264;
    *(uint8_t*)0x7fff001fedcb = t265;
    *(uint8_t*)0x7fff001fedca = t266;
    *(uint8_t*)0x7fff001fedc9 = t267;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1816b4550: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v2831;

    // 0x1816b4578: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd3eee4f5699a558e;

    // 0x1816b457b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x89;
    *(uint8_t*)0x7fff001feda6 = 0x45;
    *(uint8_t*)0x7fff001feda5 = 0x12;
    *(uint8_t*)0x7fff001feda4 = 0xb2;
    *(uint8_t*)0x7fff001feda3 = 0x42;
    *(uint8_t*)0x7fff001feda2 = 0xe4;
    *(uint8_t*)0x7fff001feda1 = 0xaf;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x1816b4588: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2883;

    // 0x1816b45b6: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t268;
    *(uint8_t*)0x7fff001fed1e = t269;
    *(uint8_t*)0x7fff001fed1d = t270;
    *(uint8_t*)0x7fff001fed1c = t271;
    *(uint8_t*)0x7fff001fed1b = t272;
    *(uint8_t*)0x7fff001fed1a = t273;
    *(uint8_t*)0x7fff001fed19 = t274;
    *(uint64_t*)0x7fff001fed18 = v2930;

    // 0x1816b45cf: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t275;
    *(uint8_t*)0x7fff001fed4e = t276;
    *(uint8_t*)0x7fff001fed4d = t277;
    *(uint8_t*)0x7fff001fed4c = t278;
    *(uint8_t*)0x7fff001fed4b = t279;
    *(uint8_t*)0x7fff001fed4a = t280;
    *(uint8_t*)0x7fff001fed49 = t281;
    *(uint64_t*)0x7fff001fed48 = v2963;

    // 0x1816b45de: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t282;
    *(uint8_t*)0x7fff001fed16 = t283;
    *(uint8_t*)0x7fff001fed15 = t284;
    *(uint8_t*)0x7fff001fed14 = t285;
    *(uint8_t*)0x7fff001fed13 = t286;
    *(uint8_t*)0x7fff001fed12 = t287;
    *(uint8_t*)0x7fff001fed11 = t288;
    *(uint64_t*)0x7fff001fed10 = v2976;

    // 0x1816b45ed: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t289;
    *(uint8_t*)0x7fff001fed5e = t290;
    *(uint8_t*)0x7fff001fed5d = t291;
    *(uint8_t*)0x7fff001fed5c = t292;
    *(uint8_t*)0x7fff001fed5b = t293;
    *(uint8_t*)0x7fff001fed5a = t294;
    *(uint8_t*)0x7fff001fed59 = t295;
    *(uint64_t*)0x7fff001fed58 = v2989;

    // 0x1816b45fc: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3002;

    // 0x1816b460b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3015;

    // 0x1816b461a: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t296;
    *(uint8_t*)0x7fff001fed0e = t297;
    *(uint8_t*)0x7fff001fed0d = t298;
    *(uint8_t*)0x7fff001fed0c = t299;
    *(uint8_t*)0x7fff001fed0b = t300;
    *(uint8_t*)0x7fff001fed0a = t301;
    *(uint8_t*)0x7fff001fed09 = t302;
    *(uint64_t*)0x7fff001fed08 = v3028;

    // 0x1816b4629: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t303;
    *(uint8_t*)0x7fff001fed06 = t304;
    *(uint8_t*)0x7fff001fed05 = t305;
    *(uint8_t*)0x7fff001fed04 = t306;
    *(uint8_t*)0x7fff001fed03 = t307;
    *(uint8_t*)0x7fff001fed02 = t308;
    *(uint8_t*)0x7fff001fed01 = t309;
    *(uint64_t*)0x7fff001fed00 = v3041;

    // 0x1816b4638: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3054;

    // 0x1816b4647: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3067;

    // 0x1816b4656: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3080;

    // 0x1816b4700: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3243;

    // 0x1816b470a: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1816b471d: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3101;

    // 0x1816b4746: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xe2;
    *(uint8_t*)0x7fff001fedb6 = 0x4d;
    *(uint8_t*)0x7fff001fedb5 = 0xef;
    *(uint8_t*)0x7fff001fedb4 = 0x24;
    *(uint8_t*)0x7fff001fedb3 = 0x20;
    *(uint8_t*)0x7fff001fedb2 = 0x10;
    *(uint8_t*)0x7fff001fedb1 = 0xa7;
    *(uint64_t*)0x7fff001fedb0 = v3239;

    // 0x1816b4757: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3353;

    // 0x1816b4762: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1816b47a7: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3446;

    // 0x1816b47b7: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x1;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1816b47e6: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t310;
    *(uint8_t*)0x7fff001fedee = t311;
    *(uint8_t*)0x7fff001feded = t312;
    *(uint8_t*)0x7fff001fedec = t313;
    *(uint8_t*)0x7fff001fedeb = t314;
    *(uint8_t*)0x7fff001fedea = t315;
    *(uint8_t*)0x7fff001fede9 = t316;
    *(uint64_t*)0x7fff001fede8 = v3530;

    // 0x1816b4813: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3477;

    // 0x1816b4823: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t317;
    *(uint8_t*)0x7fff001fed2e = t318;
    *(uint8_t*)0x7fff001fed2d = t319;
    *(uint8_t*)0x7fff001fed2c = t320;
    *(uint8_t*)0x7fff001fed2b = t321;
    *(uint8_t*)0x7fff001fed2a = t322;
    *(uint8_t*)0x7fff001fed29 = t323;
    *(uint64_t*)0x7fff001fed28 = v2898;

    // 0x1816b4837: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t324;
    *(uint8_t*)0x7fff001fedf6 = t325;
    *(uint8_t*)0x7fff001fedf5 = t326;
    *(uint8_t*)0x7fff001fedf4 = t327;
    *(uint8_t*)0x7fff001fedf3 = t328;
    *(uint8_t*)0x7fff001fedf2 = t329;
    *(uint8_t*)0x7fff001fedf1 = t330;
    *(uint64_t*)0x7fff001fedf0 = v3634;

    // 0x1816b486f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t331;
    *(uint8_t*)0x7fff001fedfe = t332;
    *(uint8_t*)0x7fff001fedfd = t333;
    *(uint8_t*)0x7fff001fedfc = t334;
    *(uint8_t*)0x7fff001fedfb = t335;
    *(uint8_t*)0x7fff001fedfa = t336;
    *(uint8_t*)0x7fff001fedf9 = t337;
    *(uint64_t*)0x7fff001fedf8 = v3722;

    // 0x1816b48bc: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3747;

    // 0x1816b48cb: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3751;

    // 0x1816b48f7: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1816b4901: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3743;

    // 0x1816b4924: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b492d: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4932: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1816b494a: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1816b495f: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b4968: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4057;

    // 0x1816b4971: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b497a: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4087;

    // 0x1816b498e: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0xffffff;

    // 0x1816b4997: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b49a9: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1816b49ed: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4255;

    // 0x1816b49f9: and dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0xffffff;

    // 0x1816b4a23: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4a40: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4a56: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4a5c: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4a78: cmp dword ptr [rbp - 0x28], eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b4a96: cmp r10d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1816b4aa4: cmp dword ptr [rbp - 0x78], ebx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b4abf: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b4ad6: test r13d, 0xffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816b4b7a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x1816b4b95: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4bf4: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4c09: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b4c4a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5179;

    // 0x1816b4c55: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5192;

    // 0x1816b4c60: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5205;

    // 0x1816b4c7b: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x9;
    *(uint8_t*)0x7fff001fed7e = 0x91;
    *(uint8_t*)0x7fff001fed7d = 0x62;
    *(uint8_t*)0x7fff001fed7c = 0x54;
    *(uint8_t*)0x7fff001fed7b = 0x7c;
    *(uint8_t*)0x7fff001fed7a = 0xdf;
    *(uint8_t*)0x7fff001fed79 = 0x64;
    *(uint64_t*)0x7fff001fed78 = v5222;

    // 0x1816b4c91: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5249;

    // 0x1816b4c9c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5268;

    // 0x1816b4cb1: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x1816b4ccf: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb9cde9c09d9c4c24;

    // 0x1816b4ce5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc93d9259e8a5eefa;

    // 0x1816b4cf9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc93d9259e8a5eef9;

    // 0x1816b4cff: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1816b4d27: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5340;

    // 0x1816b4d4c: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec57 = t338;
    *(uint8_t*)0x7fff001fec56 = t339;
    *(uint8_t*)0x7fff001fec55 = t340;
    *(uint8_t*)0x7fff001fec54 = t341;
    *(uint8_t*)0x7fff001fec53 = t342;
    *(uint8_t*)0x7fff001fec52 = t343;
    *(uint8_t*)0x7fff001fec51 = t344;
    *(uint64_t*)0x7fff001fec50 = v5457;

    // 0x1816b4d8b: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec57 = t345;
    *(uint8_t*)0x7fff001fec56 = t346;
    *(uint8_t*)0x7fff001fec55 = t347;
    *(uint8_t*)0x7fff001fec54 = t348;
    *(uint8_t*)0x7fff001fec53 = t349;
    *(uint8_t*)0x7fff001fec52 = t350;
    *(uint8_t*)0x7fff001fec51 = t351;
    *(uint64_t*)0x7fff001fec50 = v5521;

    // 0x1816b4dca: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec57 = t352;
    *(uint8_t*)0x7fff001fec56 = t353;
    *(uint8_t*)0x7fff001fec55 = t354;
    *(uint8_t*)0x7fff001fec54 = t355;
    *(uint8_t*)0x7fff001fec53 = t356;
    *(uint8_t*)0x7fff001fec52 = t357;
    *(uint8_t*)0x7fff001fec51 = t358;
    *(uint64_t*)0x7fff001fec50 = v5585;

    // 0x1816b4e09: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fec50 = v5649;

    // 0x1816b4e48: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec57 = t359;
    *(uint8_t*)0x7fff001fec56 = t360;
    *(uint8_t*)0x7fff001fec55 = t361;
    *(uint8_t*)0x7fff001fec54 = t362;
    *(uint8_t*)0x7fff001fec53 = t363;
    *(uint8_t*)0x7fff001fec52 = t364;
    *(uint8_t*)0x7fff001fec51 = t365;
    *(uint64_t*)0x7fff001fec50 = v5713;

    // 0x1816b4e87: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec57 = t366;
    *(uint8_t*)0x7fff001fec56 = t367;
    *(uint8_t*)0x7fff001fec55 = t368;
    *(uint8_t*)0x7fff001fec54 = t369;
    *(uint8_t*)0x7fff001fec53 = t370;
    *(uint8_t*)0x7fff001fec52 = t371;
    *(uint8_t*)0x7fff001fec51 = t372;
    *(uint64_t*)0x7fff001fec50 = v5777;

    // 0x1816b4ec6: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec57 = t373;
    *(uint8_t*)0x7fff001fec56 = t374;
    *(uint8_t*)0x7fff001fec55 = t375;
    *(uint8_t*)0x7fff001fec54 = t376;
    *(uint8_t*)0x7fff001fec53 = t377;
    *(uint8_t*)0x7fff001fec52 = t378;
    *(uint8_t*)0x7fff001fec51 = t379;
    *(uint64_t*)0x7fff001fec50 = v5841;

    // 0x1816b4f15: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xb5;
    *(uint8_t*)0x7fff001fec9e = 0x3a;
    *(uint8_t*)0x7fff001fec9d = 0xb6;
    *(uint8_t*)0x7fff001fec9c = 0xa4;
    *(uint8_t*)0x7fff001fec9b = 0x6c;
    *(uint8_t*)0x7fff001fec9a = 0xdb;
    *(uint8_t*)0x7fff001fec99 = 0xbe;
    *(uint64_t*)0x7fff001fec98 = v5914;

    // 0x1816b4f1c: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec57 = 0xb7;
    *(uint8_t*)0x7fff001fec56 = 0x36;
    *(uint8_t*)0x7fff001fec55 = 0x3b;
    *(uint8_t*)0x7fff001fec54 = 0x5a;
    *(uint8_t*)0x7fff001fec53 = 0xe1;
    *(uint8_t*)0x7fff001fec52 = 0xf0;
    *(uint8_t*)0x7fff001fec51 = 0xa7;
    *(uint64_t*)0x7fff001fec50 = v5904;

    // 0x1816b4f51: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5361;

    // 0x1816b4f72: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x60;
    *(uint8_t*)0x7fff001fecae = 0x3f;
    *(uint8_t*)0x7fff001fecad = 0xd7;
    *(uint8_t*)0x7fff001fecac = 0xfb;
    *(uint8_t*)0x7fff001fecab = 0xaf;
    *(uint8_t*)0x7fff001fecaa = 0x32;
    *(uint8_t*)0x7fff001feca9 = 0xfa;
    *(uint64_t*)0x7fff001feca8 = v6032;

    // 0x1816b4f9b: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6080;

    // 0x1816b4fa5: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6099;

    // 0x1816b4ff7: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6128;

    // 0x1816b500b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6134;

    // 0x1816b5034: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6122;

    // 0x1816b504b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6288;

    // 0x1816b505c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b5062: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1816b5068: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b507f: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1816b508e: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1816b5094: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b509d: cmp edx, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b50a3: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v6447;

    // 0x1816b50b6: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0xffffff;

    // 0x1816b50bc: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b50cc: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1816b510d: add qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6601;

    // 0x1816b5118: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint32_t*)0x7fff001fee14 = 0xffffff;

    // 0x1816b5137: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b5155: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b516b: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b5171: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816b518a: cmp dword ptr [rbp - 0x38], eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b51a2: cmp r8d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1816b51b0: cmp dword ptr [rbp - 0x48], ebx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b51d4: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816b51e3: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1816b52d2: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7129;

    // 0x1816b52e4: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xec;
    *(uint64_t*)0x7fff001fecd0 = v7291;

    // 0x1816b5300: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7326;

    // 0x1816b53a1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe45d9187028bea0b;

    // 0x1816b53b5: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7528;

    // 0x1816b546b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7744;

    // 0x1816b5483: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7772;

    // 0x1816b5494: cmp rdx, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x1816b54d4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x1816b54da: mov byte ptr [rbp - 0x20], bl
    *(uint8_t*)0x7fff001fee10 = t382;
    *(uint8_t*)0x7fff001fee10 = t382;

    // 0x1816b5516: cmp rdi, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x1816b551d: mov byte ptr [rbp - 0x1c], r11b
    *(uint8_t*)0x7fff001fee14 = t384;
    *(uint8_t*)0x7fff001fee14 = t384;

    // 0x1816b5550: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t385;
    *(uint8_t*)0x7fff001fed96 = t386;
    *(uint8_t*)0x7fff001fed95 = t387;
    *(uint8_t*)0x7fff001fed94 = t388;
    *(uint8_t*)0x7fff001fed93 = t389;
    *(uint8_t*)0x7fff001fed92 = t390;
    *(uint8_t*)0x7fff001fed91 = t391;
    *(uint64_t*)0x7fff001fed90 = v8009;

    // 0x1816b5656: movzx esi, bl
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x1816b565c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8332;

    // 0x1816b5676: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8367;

    // 0x1816b567d: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8350;

    // 0x1816b5697: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8409;

    // 0x1816b56a7: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t394;
    *(uint8_t*)0x7fff001fee2e = t394;

    // 0x1816b56d7: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t395;
    *(uint8_t*)0x7fff001fecc6 = t396;
    *(uint8_t*)0x7fff001fecc5 = t397;
    *(uint8_t*)0x7fff001fecc4 = t398;
    *(uint8_t*)0x7fff001fecc3 = t399;
    *(uint8_t*)0x7fff001fecc2 = t400;
    *(uint8_t*)0x7fff001fecc1 = t401;
    *(uint64_t*)0x7fff001fecc0 = v8495;

    // 0x1816b56fd: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8557;

    // 0x1816b5709: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8579;

    // 0x1816b578c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8725;

    // 0x1816b57a1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaa28f22d84c2f481;

    // 0x1816b57a8: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816b57e7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x80b4876d97f4bdb0;

    // 0x1816b57f0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8840;

    // 0x1816b583b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xef523ae714f9e1cc;

    // 0x1816b5844: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1816b58e7: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9131;

    // 0x1816b58f1: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x8a;
    *(uint8_t*)0x7fff001fed9e = 0xd0;
    *(uint8_t*)0x7fff001fed9d = 0xba;
    *(uint8_t*)0x7fff001fed9c = 0xc8;
    *(uint8_t*)0x7fff001fed9b = 0xfc;
    *(uint8_t*)0x7fff001fed9a = 0x53;
    *(uint8_t*)0x7fff001fed99 = 0x21;
    *(uint64_t*)0x7fff001fed98 = v9155;

    // 0x1816b5973: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = 0x8a;
    *(uint8_t*)0x7fff001fee46 = 0xd0;
    *(uint8_t*)0x7fff001fee45 = 0xba;
    *(uint8_t*)0x7fff001fee44 = 0xc8;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x53;
    *(uint8_t*)0x7fff001fee41 = 0x21;
    *(uint64_t*)0x7fff001fee40 = v9163;

    // 0x1816b5976: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
    *(uint64_t*)0x7fff001fee48 = v9277;

    // 0x1816b5989: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9333;

    // 0x1816b59a7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9355;

    // 0x1816b5a46: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v9553;

    // 0x1816b5a5b: cmp rdx, r11
    *(bytes<0>*)<sym> = t416;

    // 0x1816b5a5e: adc ecx, 0
    *(bytes<0>*)<sym> = t417;

    // 0x1816b5a68: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t418;
    *(uint8_t*)0x7fff001feebe = t419;
    *(uint8_t*)0x7fff001feebd = t420;
    *(uint8_t*)0x7fff001feebc = t421;
    *(uint8_t*)0x7fff001feebb = t422;
    *(uint8_t*)0x7fff001feeba = t423;
    *(uint8_t*)0x7fff001feeb9 = t424;
    *(uint64_t*)0x7fff001feeb8 = v9487;

    // 0x1816b5a87: movzx eax, sil
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x1816b5acd: mov qword ptr [r14 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint64_t*)0x7fff001feec0 = v9755;

    // 0x1816b5aec: mov qword ptr [r14 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t427;
    *(uint8_t*)0x7fff001feee6 = t428;
    *(uint8_t*)0x7fff001feee5 = t429;
    *(uint8_t*)0x7fff001feee4 = t430;
    *(uint8_t*)0x7fff001feee3 = t431;
    *(uint8_t*)0x7fff001feee2 = t432;
    *(uint8_t*)0x7fff001feee1 = t433;
    *(uint64_t*)0x7fff001feee0 = v9792;

    // 0x1816b5b2e: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t434;
    *(uint8_t*)0x7fff001feefe = t435;
    *(uint8_t*)0x7fff001feefd = t436;
    *(uint8_t*)0x7fff001feefc = t437;
    *(uint8_t*)0x7fff001feefb = t438;
    *(uint8_t*)0x7fff001feefa = t439;
    *(uint8_t*)0x7fff001feef9 = t440;
    *(uint64_t*)0x7fff001feef8 = v9856;

    // 0x1816b5b4e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t441;
    *(uint8_t*)0x7fff001fef36 = t442;
    *(uint8_t*)0x7fff001fef35 = t443;
    *(uint8_t*)0x7fff001fef34 = t444;
    *(uint8_t*)0x7fff001fef33 = t445;
    *(uint8_t*)0x7fff001fef32 = t446;
    *(uint8_t*)0x7fff001fef31 = t447;
    *(uint64_t*)0x7fff001fef30 = v9891;

    // 0x1816b5b56: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v9687;

    // 0x1816b5b76: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t455;
    *(uint8_t*)0x7fff001fef66 = t456;
    *(uint8_t*)0x7fff001fef65 = t457;
    *(uint8_t*)0x7fff001fef64 = t458;
    *(uint8_t*)0x7fff001fef63 = t459;
    *(uint8_t*)0x7fff001fef62 = t460;
    *(uint8_t*)0x7fff001fef61 = t461;
    *(uint64_t*)0x7fff001fef60 = v9937;

    // 0x1816b5ba4: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t462;
    *(uint8_t*)0x7fff001fef7e = t463;
    *(uint8_t*)0x7fff001fef7d = t464;
    *(uint8_t*)0x7fff001fef7c = t465;
    *(uint8_t*)0x7fff001fef7b = t466;
    *(uint8_t*)0x7fff001fef7a = t467;
    *(uint8_t*)0x7fff001fef79 = t468;
    *(uint64_t*)0x7fff001fef78 = v9980;

    // 0x1816b5c69: movzx edx, dl
    *(bytes<0>*)<sym> = t469;
    *(bytes<0>*)<sym> = t470;

    // 0x1816b5cb2: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10095;

    // 0x1816b5cba: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10339;

    // 0x1816b5cc2: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10331;

    // 0x1816b5d27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10459;

    // 0x1816b5d79: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10544;

    // 0x1804044f0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1804044f5;

    // 0x1804044fd: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x180404502;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t471;
    *(uint8_t*)0x7fff001feff6 = t472;
    *(uint8_t*)0x7fff001feff5 = t473;
    *(uint8_t*)0x7fff001feff4 = t474;
    *(uint8_t*)0x7fff001feff3 = t475;
    *(uint8_t*)0x7fff001feff2 = t476;
    *(uint8_t*)0x7fff001feff1 = t477;
    *(uint64_t*)0x7fff001feff0 = v10793;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t478;
    *(uint8_t*)0x7fff001fefee = t479;
    *(uint8_t*)0x7fff001fefed = t480;
    *(uint8_t*)0x7fff001fefec = t481;
    *(uint8_t*)0x7fff001fefeb = t482;
    *(uint8_t*)0x7fff001fefea = t483;
    *(uint8_t*)0x7fff001fefe9 = t484;
    *(uint64_t*)0x7fff001fefe8 = v10797;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t485;
    *(uint8_t*)0x7fff001fefe6 = t486;
    *(uint8_t*)0x7fff001fefe5 = t487;
    *(uint8_t*)0x7fff001fefe4 = t488;
    *(uint8_t*)0x7fff001fefe3 = t489;
    *(uint8_t*)0x7fff001fefe2 = t490;
    *(uint8_t*)0x7fff001fefe1 = t491;
    *(uint64_t*)0x7fff001fefe0 = v10813;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t492;
    *(uint8_t*)0x7fff001fefde = t493;
    *(uint8_t*)0x7fff001fefdd = t494;
    *(uint8_t*)0x7fff001fefdc = t495;
    *(uint8_t*)0x7fff001fefdb = t496;
    *(uint8_t*)0x7fff001fefda = t497;
    *(uint8_t*)0x7fff001fefd9 = t498;
    *(uint64_t*)0x7fff001fefd8 = v10771;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t499;
    *(uint8_t*)0x7fff001fefd6 = t500;
    *(uint8_t*)0x7fff001fefd5 = t501;
    *(uint8_t*)0x7fff001fefd4 = t502;
    *(uint8_t*)0x7fff001fefd3 = t503;
    *(uint8_t*)0x7fff001fefd2 = t504;
    *(uint8_t*)0x7fff001fefd1 = t505;
    *(uint64_t*)0x7fff001fefd0 = v10805;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;
```
