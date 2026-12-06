# Devirtualized pseudocode — chain bdll_1803bc03a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bc03a` |
| seed | `0xfd3eb0e234c2eb6c` |
| insns_emulated | `3917` |
| expected_insns | `1187` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b25` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1163 |
| raw mem_writes | 6637 |
| stmts after lifting | 2690 |
| constant-only writes before fold | 1582 |
| constant-only writes after fold  | 1582 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 973 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b27
```

## CSE common sub-expressions

```
    t1 = (v3583 * v3581)
    t2 = (v3610 * v3608)
    t3 = (v6013 ^ v6009)
    t4 = (v6015 * v6009)
    t5 = (v6026 >> 0x3c)
    t6 = (v6035 >> 0x20)
    t7 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
    t8 = (v6044 ^ v6022)
    t9 = (v6061 * v6009)
   t10 = (v6074 ^ v6072)
   t11 = (v6076 * v6072)
   t12 = (v6087 >> 0x3c)
   t13 = (v6096 >> 0x20)
   t14 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
   t15 = (v6105 ^ v6083)
   t16 = (v6112 * v6072)
   t17 = (v6068 ^ v6119)
   t18 = (v6130 ^ v6123)
   t19 = (v6141 ^ v6139)
   t20 = (v6143 * v6139)
   t21 = (v6154 >> 0x3c)
   t22 = (v6163 >> 0x20)
   t23 = (v6165 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
   t24 = (v6172 ^ v6150)
   t25 = (v6179 * v6139)
   t26 = (v6186 ^ v6119)
   t27 = (v6199 ^ v6197)
   t28 = (v6201 * v6197)
   t29 = (v6212 >> 0x3c)
   t30 = (v6221 >> 0x20)
   t31 = (v6223 >> (zext<64>(extract<7:0>(v6214)) & 0x3f))
   t32 = (v6237 ^ v6190)
   t33 = (v6239 | v6132)
   t34 = (v6230 ^ v6208)
   t35 = (v6253 * v6197)
   t36 = (v6260 ^ v6119)
   t37 = (v6271 ^ v6264)
   t38 = (v6273 | v6246)
   t39 = concat(0x0, ((v6302 == 1) ? 0x1 : 0x0))
   t40 = -(v6011)
   t41 = (v6385 ^ v6387)
   t42 = (v6389 * v6387)
   t43 = (v6400 >> 0x3c)
   t44 = (v6409 >> 0x20)
   t45 = (v6411 >> (zext<64>(extract<7:0>(v6402)) & 0x3f))
   t46 = (v6418 ^ v6396)
   t47 = (v6425 * v6387)
   t48 = (v6432 ^ v6119)
   t49 = (v5748 + v6436)
   t50 = (v6454 - v5779)
   t51 = (v6486 + v6478)
   t52 = (v6714 * v6721)
   t53 = (v6704 + v6723)
   t54 = (v6746 + v6704)
   t55 = (v6748 - v6742)
   t56 = (v6704 + v6721)
   t57 = (v6764 - v6742)
   t58 = (v6742 + v6688)
   t59 = (v6806 - v6824)
   t60 = (v6814 + v6824)
   t61 = (v6877 - v6892)
   t62 = -(v6892)
   t63 = (v6916 - v6926)
   t64 = (v6892 + v6930)
   t65 = -(v6930)
   t66 = (v6970 + v6994)
   t67 = (v6986 - v6994)
   t68 = (v7041 - v7043)
   t69 = (v7057 * v3060)
   t70 = (v7076 & v7074)
   t71 = (v7096 >> 0x24)
   t72 = (0x10 + v7059)
   t73 = (v7105 & v7074)
   t74 = zext<?>(v7122)
   t75 = zext<?>(v7125)
   t76 = (v7126 << 0x24)
   t77 = (v7107 - v7141)
   t78 = (v7149 + v7134)
   t79 = (v7177 - v7141)
   t80 = (v7179 - v7165)
   t81 = (v7165 + v7141)
   t82 = -(v7169)
   t83 = (v7225 - v7241)
   t84 = (v7233 + v7241)
   t85 = concat(extract<63:8>(v7267), 0x1)
   t86 = (v7569 * v7563)
   t87 = (v7576 + v6723)
   t88 = (v7563 * v7588)
   t89 = (v7590 + v3616)
   t90 = (v7684 + v7692)
   t91 = (v7684 + v3008)
   t92 = (v7710 + v7718)
   t93 = (v7734 - v7730)
   t94 = (v7742 + v7718)
   t95 = (v7720 - v7730)
   t96 = (v7786 - v7782)
   t97 = (v7812 + v7730)
   t98 = (v7828 + v7782)
   t99 = (v7844 + v7836)
  t100 = (v7692 + v7891)
  t101 = (v7905 - v7901)
  t102 = (v7901 + v6869)
  t103 = (v7948 + 0x14)
  t104 = (v7950 & v7958)
  t105 = zext<?>(v7975)
  t106 = (v7976 << 0x24)
  t107 = (v7984 | v7960)
  t108 = (v7998 - v7991)
  t109 = -(v7991)
  t110 = (v8030 - v8024)
  t111 = (v8050 + v7991)
  t112 = -(v8077)
  t113 = (v8112 * v8114)
  t114 = (v8159 * v8155)
  t115 = (v8161 + v8116)
  t116 = (v8175 * v8114)
  t117 = (v8186 * v8155)
  t118 = (v8182 + v8188)
  t119 = (v8188 + v3589)
  t120 = (v8165 + v8200)
  t121 = (v8204 - v8200)
  t122 = -(v8312)
  t123 = (v8674 + v6436)
  t124 = (v9077 * v9075)
  t125 = (v9083 >> 0x20)
  t126 = (v9092 >> 0x3c)
  t127 = (v9085 >> (zext<64>(extract<7:0>(v9094)) & 0x3f))
  t128 = (v9079 ^ v9101)
  t129 = (v9139 * v9075)
  t130 = (v9146 ^ v8913)
  t131 = (v9201 * v9150)
  t132 = (v9207 ^ v9203)
  t133 = zext<?>(v9229)
  t134 = (v9239 * v9150)
  t135 = (v9245 ^ v9241)
  t136 = (((~(v9294) & ~(v9298)) == 1) ? v9247 : v9290)
  t137 = (v9302 * v9150)
  t138 = (v9308 ^ v8913)
  t139 = (v9321 ^ v9304)
  t140 = (v9335 * v9150)
  t141 = (v9341 - v9337)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2056)
  t157 = extract<55:48>(v2056)
  t158 = extract<47:40>(v2056)
  t159 = extract<39:32>(v2056)
  t160 = extract<31:24>(v2056)
  t161 = extract<23:16>(v2056)
  t162 = extract<15:8>(v2056)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2247)
  t199 = extract<55:48>(v2247)
  t200 = extract<47:40>(v2247)
  t201 = extract<39:32>(v2247)
  t202 = extract<31:24>(v2247)
  t203 = extract<23:16>(v2247)
  t204 = extract<15:8>(v2247)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2805)
  t227 = extract<55:48>(v2805)
  t228 = extract<47:40>(v2805)
  t229 = extract<39:32>(v2805)
  t230 = extract<31:24>(v2805)
  t231 = extract<23:16>(v2805)
  t232 = extract<15:8>(v2805)
  t233 = extract<63:56>(v2818)
  t234 = extract<55:48>(v2818)
  t235 = extract<47:40>(v2818)
  t236 = extract<39:32>(v2818)
  t237 = extract<31:24>(v2818)
  t238 = extract<23:16>(v2818)
  t239 = extract<15:8>(v2818)
  t240 = extract<63:56>(v2944)
  t241 = extract<55:48>(v2944)
  t242 = extract<47:40>(v2944)
  t243 = extract<39:32>(v2944)
  t244 = extract<31:24>(v2944)
  t245 = extract<23:16>(v2944)
  t246 = extract<15:8>(v2944)
  t247 = extract<63:56>(v2969)
  t248 = extract<55:48>(v2969)
  t249 = extract<47:40>(v2969)
  t250 = extract<39:32>(v2969)
  t251 = extract<31:24>(v2969)
  t252 = extract<23:16>(v2969)
  t253 = extract<15:8>(v2969)
  t254 = extract<63:56>(v2995)
  t255 = extract<55:48>(v2995)
  t256 = extract<47:40>(v2995)
  t257 = extract<39:32>(v2995)
  t258 = extract<31:24>(v2995)
  t259 = extract<23:16>(v2995)
  t260 = extract<15:8>(v2995)
  t261 = extract<63:56>(v3008)
  t262 = extract<55:48>(v3008)
  t263 = extract<47:40>(v3008)
  t264 = extract<39:32>(v3008)
  t265 = extract<31:24>(v3008)
  t266 = extract<23:16>(v3008)
  t267 = extract<15:8>(v3008)
  t268 = extract<63:56>(v3021)
  t269 = extract<55:48>(v3021)
  t270 = extract<47:40>(v3021)
  t271 = extract<39:32>(v3021)
  t272 = extract<31:24>(v3021)
  t273 = extract<23:16>(v3021)
  t274 = extract<15:8>(v3021)
  t275 = extract<63:56>(v3047)
  t276 = extract<55:48>(v3047)
  t277 = extract<47:40>(v3047)
  t278 = extract<39:32>(v3047)
  t279 = extract<31:24>(v3047)
  t280 = extract<23:16>(v3047)
  t281 = extract<15:8>(v3047)
  t282 = extract<63:56>(v3060)
  t283 = extract<55:48>(v3060)
  t284 = extract<47:40>(v3060)
  t285 = extract<39:32>(v3060)
  t286 = extract<31:24>(v3060)
  t287 = extract<23:16>(v3060)
  t288 = extract<15:8>(v3060)
  t289 = extract<63:56>(v3086)
  t290 = extract<55:48>(v3086)
  t291 = extract<47:40>(v3086)
  t292 = extract<39:32>(v3086)
  t293 = extract<31:24>(v3086)
  t294 = extract<23:16>(v3086)
  t295 = extract<15:8>(v3086)
  t296 = extract<63:56>(v3589)
  t297 = extract<55:48>(v3589)
  t298 = extract<47:40>(v3589)
  t299 = extract<39:32>(v3589)
  t300 = extract<31:24>(v3589)
  t301 = extract<23:16>(v3589)
  t302 = extract<15:8>(v3589)
  t303 = extract<63:56>(v3616)
  t304 = extract<55:48>(v3616)
  t305 = extract<47:40>(v3616)
  t306 = extract<39:32>(v3616)
  t307 = extract<31:24>(v3616)
  t308 = extract<23:16>(v3616)
  t309 = extract<15:8>(v3616)
  t310 = extract<63:56>(v6366)
  t311 = extract<55:48>(v6366)
  t312 = extract<47:40>(v6366)
  t313 = extract<39:32>(v6366)
  t314 = extract<31:24>(v6366)
  t315 = extract<23:16>(v6366)
  t316 = extract<15:8>(v6366)
  t317 = extract<63:56>(v6436)
  t318 = extract<55:48>(v6436)
  t319 = extract<47:40>(v6436)
  t320 = extract<39:32>(v6436)
  t321 = extract<31:24>(v6436)
  t322 = extract<23:16>(v6436)
  t323 = extract<15:8>(v6436)
  t324 = extract<63:56>(v6723)
  t325 = extract<55:48>(v6723)
  t326 = extract<47:40>(v6723)
  t327 = extract<39:32>(v6723)
  t328 = extract<31:24>(v6723)
  t329 = extract<23:16>(v6723)
  t330 = extract<15:8>(v6723)
  t331 = extract<63:56>(v7059)
  t332 = extract<55:48>(v7059)
  t333 = extract<47:40>(v7059)
  t334 = extract<39:32>(v7059)
  t335 = extract<31:24>(v7059)
  t336 = extract<23:16>(v7059)
  t337 = extract<15:8>(v7059)
  t338 = extract<63:56>(v7078)
  t339 = extract<55:48>(v7078)
  t340 = extract<47:40>(v7078)
  t341 = extract<39:32>(v7078)
  t342 = extract<31:24>(v7078)
  t343 = extract<23:16>(v7078)
  t344 = extract<15:8>(v7078)
  t345 = (v7107 - 0x10)
  t346 = extract<31:0>(v7098)
  t347 = (v7122 + zext<?>(v7116))
  t348 = extract<63:56>(v7481)
  t349 = extract<55:48>(v7481)
  t350 = extract<47:40>(v7481)
  t351 = extract<39:32>(v7481)
  t352 = extract<31:24>(v7481)
  t353 = extract<23:16>(v7481)
  t354 = extract<15:8>(v7481)
  t355 = extract<63:56>(v6859)
  t356 = extract<55:48>(v6859)
  t357 = extract<47:40>(v6859)
  t358 = extract<39:32>(v6859)
  t359 = extract<31:24>(v6859)
  t360 = extract<23:16>(v6859)
  t361 = extract<15:8>(v6859)
  t362 = extract<63:56>(v7033)
  t363 = extract<55:48>(v7033)
  t364 = extract<47:40>(v7033)
  t365 = extract<39:32>(v7033)
  t366 = extract<31:24>(v7033)
  t367 = extract<23:16>(v7033)
  t368 = extract<15:8>(v7033)
  t369 = extract<63:56>(v7267)
  t370 = extract<55:48>(v7267)
  t371 = extract<47:40>(v7267)
  t372 = extract<39:32>(v7267)
  t373 = extract<31:24>(v7267)
  t374 = extract<23:16>(v7267)
  t375 = extract<15:8>(v7267)
  t376 = extract<63:56>(v7606)
  t377 = extract<55:48>(v7606)
  t378 = extract<47:40>(v7606)
  t379 = extract<39:32>(v7606)
  t380 = extract<31:24>(v7606)
  t381 = extract<23:16>(v7606)
  t382 = extract<15:8>(v7606)
  t383 = extract<63:56>(v7854)
  t384 = extract<55:48>(v7854)
  t385 = extract<47:40>(v7854)
  t386 = extract<39:32>(v7854)
  t387 = extract<31:24>(v7854)
  t388 = extract<23:16>(v7854)
  t389 = extract<15:8>(v7854)
  t390 = extract<63:56>(v7929)
  t391 = extract<55:48>(v7929)
  t392 = extract<47:40>(v7929)
  t393 = extract<39:32>(v7929)
  t394 = extract<31:24>(v7929)
  t395 = extract<23:16>(v7929)
  t396 = extract<15:8>(v7929)
  t397 = (v7960 - v7078)
  t398 = (extract<31:0>(v7098) + zext<?>(v7969))
  t399 = extract<63:56>(v8058)
  t400 = extract<55:48>(v8058)
  t401 = extract<47:40>(v8058)
  t402 = extract<39:32>(v8058)
  t403 = extract<31:24>(v8058)
  t404 = extract<23:16>(v8058)
  t405 = extract<15:8>(v8058)
  t406 = extract<63:56>(v8093)
  t407 = extract<55:48>(v8093)
  t408 = extract<47:40>(v8093)
  t409 = extract<39:32>(v8093)
  t410 = extract<31:24>(v8093)
  t411 = extract<23:16>(v8093)
  t412 = extract<15:8>(v8093)
  t413 = extract<63:56>(v8232)
  t414 = extract<55:48>(v8232)
  t415 = extract<47:40>(v8232)
  t416 = extract<39:32>(v8232)
  t417 = extract<31:24>(v8232)
  t418 = extract<23:16>(v8232)
  t419 = extract<15:8>(v8232)
  t420 = extract<63:56>(v8328)
  t421 = extract<55:48>(v8328)
  t422 = extract<47:40>(v8328)
  t423 = extract<39:32>(v8328)
  t424 = extract<31:24>(v8328)
  t425 = extract<23:16>(v8328)
  t426 = extract<15:8>(v8328)
  t427 = extract<63:56>(v8907)
  t428 = extract<55:48>(v8907)
  t429 = extract<47:40>(v8907)
  t430 = extract<39:32>(v8907)
  t431 = extract<31:24>(v8907)
  t432 = extract<23:16>(v8907)
  t433 = extract<15:8>(v8907)
  t434 = extract<63:56>(v8911)
  t435 = extract<55:48>(v8911)
  t436 = extract<47:40>(v8911)
  t437 = extract<39:32>(v8911)
  t438 = extract<31:24>(v8911)
  t439 = extract<23:16>(v8911)
  t440 = extract<15:8>(v8911)
  t441 = extract<63:56>(v8931)
  t442 = extract<55:48>(v8931)
  t443 = extract<47:40>(v8931)
  t444 = extract<39:32>(v8931)
  t445 = extract<31:24>(v8931)
  t446 = extract<23:16>(v8931)
  t447 = extract<15:8>(v8931)
  t448 = extract<63:56>(v8921)
  t449 = extract<55:48>(v8921)
  t450 = extract<47:40>(v8921)
  t451 = extract<39:32>(v8921)
  t452 = extract<31:24>(v8921)
  t453 = extract<23:16>(v8921)
  t454 = extract<15:8>(v8921)
  t455 = extract<63:56>(v8927)
  t456 = extract<55:48>(v8927)
  t457 = extract<47:40>(v8927)
  t458 = extract<39:32>(v8927)
  t459 = extract<31:24>(v8927)
  t460 = extract<23:16>(v8927)
  t461 = extract<15:8>(v8927)
  t462 = extract<63:56>(v8885)
  t463 = extract<55:48>(v8885)
  t464 = extract<47:40>(v8885)
  t465 = extract<39:32>(v8885)
  t466 = extract<31:24>(v8885)
  t467 = extract<23:16>(v8885)
  t468 = extract<15:8>(v8885)
  t469 = extract<63:56>(v8941)
  t470 = extract<55:48>(v8941)
  t471 = extract<47:40>(v8941)
  t472 = extract<39:32>(v8941)
  t473 = extract<31:24>(v8941)
  t474 = extract<23:16>(v8941)
  t475 = extract<15:8>(v8941)
  t476 = extract<63:56>(v8919)
  t477 = extract<55:48>(v8919)
  t478 = extract<47:40>(v8919)
  t479 = extract<39:32>(v8919)
  t480 = extract<31:24>(v8919)
  t481 = extract<23:16>(v8919)
  t482 = extract<15:8>(v8919)
  t483 = extract<63:56>(v9067)
  t484 = extract<55:48>(v9067)
  t485 = extract<47:40>(v9067)
  t486 = extract<39:32>(v9067)
  t487 = extract<31:24>(v9067)
  t488 = extract<23:16>(v9067)
  t489 = extract<15:8>(v9067)
  t490 = extract<63:56>(v9069)
  t491 = extract<55:48>(v9069)
  t492 = extract<47:40>(v9069)
  t493 = extract<39:32>(v9069)
  t494 = extract<31:24>(v9069)
  t495 = extract<23:16>(v9069)
  t496 = extract<15:8>(v9069)
  t497 = extract<31:0>(v9209)
  t498 = -(v9256)
  t499 = extract<63:56>(v8913)
  t500 = extract<55:48>(v8913)
  t501 = extract<47:40>(v8913)
  t502 = extract<39:32>(v8913)
  t503 = extract<31:24>(v8913)
  t504 = extract<23:16>(v8913)
  t505 = extract<15:8>(v8913)
  t506 = extract<7:0>(v9337)
  t507 = (0x2 * extract<7:0>(v9337))
  t508 = (0x3 * extract<7:0>(v9337))
  t509 = (0x4 * extract<7:0>(v9337))
  t510 = (0x5 * extract<7:0>(v9337))
  t511 = (0x6 * extract<7:0>(v9337))
  t512 = (0x7 * extract<7:0>(v9337))
  t513 = (0x8 * extract<7:0>(v9337))
  t514 = (0x9 * extract<7:0>(v9337))
  t515 = (0xa * extract<7:0>(v9337))
  t516 = (0xb * extract<7:0>(v9337))
  t517 = (0xc * extract<7:0>(v9337))
  t518 = (0xd * extract<7:0>(v9337))
  t519 = (0xe * extract<7:0>(v9337))
  t520 = (0xf * extract<7:0>(v9337))
  t521 = (0x10 * extract<7:0>(v9337))
  t522 = (0x11 * extract<7:0>(v9337))
  t523 = (0x12 * extract<7:0>(v9337))
  t524 = (0x13 * extract<7:0>(v9337))
  t525 = (0x14 * extract<7:0>(v9337))
  t526 = (0x15 * extract<7:0>(v9337))
  t527 = (0x16 * extract<7:0>(v9337))
  t528 = (0x17 * extract<7:0>(v9337))
  t529 = (0x18 * extract<7:0>(v9337))
  t530 = (0x19 * extract<7:0>(v9337))
  t531 = (0x1a * extract<7:0>(v9337))
  t532 = (0x1b * extract<7:0>(v9337))
  t533 = (0x1c * extract<7:0>(v9337))
  t534 = (0x1d * extract<7:0>(v9337))
  t535 = (0x1e * extract<7:0>(v9337))
  t536 = (0x1f * extract<7:0>(v9337))
  t537 = (0x20 * extract<7:0>(v9337))
  t538 = (0x21 * extract<7:0>(v9337))
  t539 = (0x22 * extract<7:0>(v9337))
  t540 = (0x23 * extract<7:0>(v9337))
  t541 = (0x24 * extract<7:0>(v9337))
  t542 = (0x25 * extract<7:0>(v9337))
  t543 = (0x26 * extract<7:0>(v9337))
  t544 = (0x27 * extract<7:0>(v9337))
  t545 = (0x28 * extract<7:0>(v9337))
  t546 = (0x29 * extract<7:0>(v9337))
  t547 = (0x2a * extract<7:0>(v9337))
  t548 = (0x2b * extract<7:0>(v9337))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d105b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ef732e: mov rbp, rsp
    rbp = v2770;

    // 0x180ef7338: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ef7343: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ef734c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ef7355: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ef7361: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180ef7369: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180ef73a2: mov rsi, rdi
    rsi = v2888;

    // 0x180ef73b7: mov rdx, rdi
    rdx = v2922;

    // 0x180ef73ca: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180ef73d3: imul r8, rsi
    r8 = v2936;

    // 0x180ef73da: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180ef73f8: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ef7407: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180ef7416: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ef7434: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180ef7443: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180ef7452: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180ef7461: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180ef75bb: mov rdx, rcx
    rdx = v2846;

    // 0x180ef75e1: add r9, rcx
    r9 = v3429;

    // 0x180ef7603: mov r9, qword ptr [rbp - 0x18]
    r9 = v2888;

    // 0x180ef7607: imul r10, r9
    r10 = v3389;

    // 0x180ef764b: mov r15, rsi
    r15 = v3577;

    // 0x180ef7658: mov rax, qword ptr [rbp - 0xb0]
    rax = v3060;

    // 0x180ef765f: imul rax, r8
    rax = t1;

    // 0x180ef7663: add rax, qword ptr [r14 + r12]
    rax = v3585;

    // 0x180ef7678: mov rax, qword ptr [rbp - 0xa8]
    rax = v2995;

    // 0x180ef767f: imul rax, r8
    rax = t2;

    // 0x180ef7683: add rax, qword ptr [rbx + r12]
    rax = v3612;

    // 0x180ef76af: imul rsi, r15
    rsi = v3662;

    // 0x180ef76da: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3140;

    // 0x180ef76e2: add r10, r8
    r10 = v3717;

    // 0x180ef7724: imul rcx, r9
    rcx = v3762;

    // 0x180ef773c: imul r9, r15
    r9 = v3812;

    // 0x180ef777a: imul rdx, r15
    rdx = v3871;

    // 0x180ef77b0: mov rcx, r8
    rcx = v3741;

    // 0x180ef77c5: mov r10, rcx
    r10 = v3978;

    // 0x180ef7854: add rbx, r12
    rbx = v4238;

    // 0x180ef7864: sub rcx, r12
    rcx = v4264;

    // 0x180ef7895: mov rdx, r12
    rdx = v4231;

    // 0x180ef7898: xor rdx, rax
    rdx = v4319;

    // 0x180ef789f: mov rcx, rdx
    rcx = v4330;

    // 0x180ef78a6: mov r8, rdx
    r8 = v4330;

    // 0x180ef78c1: mov rdi, r12
    rdi = v4231;

    // 0x180ef78c4: xor rdi, rdx
    rdi = v4370;

    // 0x180ef78cb: mov rcx, rdi
    rcx = v4381;

    // 0x180ef78d2: mov rax, rdi
    rax = v4381;

    // 0x180ef78f0: mov rdi, r12
    rdi = v4231;

    // 0x180ef78fa: xor rdi, rdx
    rdi = v4428;

    // 0x180ef7901: mov rcx, rdi
    rcx = v4450;

    // 0x180ef7908: mov r11, rdi
    r11 = v4450;

    // 0x180ef7943: mov r8, r12
    r8 = v4231;

    // 0x180ef7946: xor r8, rdi
    r8 = v4522;

    // 0x180ef794d: mov rcx, r8
    rcx = v4533;

    // 0x180ef7954: mov r11, r8
    r11 = v4533;

    // 0x180ef7987: mov rcx, rbx
    rcx = v4240;

    // 0x180ef798a: imul rcx, r10
    rcx = v4623;

    // 0x180ef79ac: mov rdi, rcx
    rdi = v4629;

    // 0x180ef7a75: mov r10, qword ptr [rbp - 0x98]
    r10 = v3034;

    // 0x180ef7a7c: mov rsi, r10
    rsi = v5027;

    // 0x180ef7a86: mov rcx, rsi
    rcx = v5038;

    // 0x180ef7a8d: mov r11, rsi
    r11 = v5038;

    // 0x180ef7aa1: mov r8, r10
    r8 = v5027;

    // 0x180ef7aa4: mov r14, r10
    r14 = v5027;

    // 0x180ef7aae: mov rcx, r8
    rcx = v5080;

    // 0x180ef7ab5: mov r15, r8
    r15 = v5080;

    // 0x180ef7ae7: mov rsi, r10
    rsi = v5027;

    // 0x180ef7af1: mov rcx, rsi
    rcx = v5158;

    // 0x180ef7af8: mov rdi, rsi
    rdi = v5158;

    // 0x180ef7b19: mov rsi, rcx
    rsi = v5207;

    // 0x180ef7b41: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3414;

    // 0x180ef7b45: mov r15, qword ptr [rbp - 0x18]
    r15 = v2888;

    // 0x180ef7b68: add rax, r8
    rax = v5274;

    // 0x180ef7b6b: imul rax, rdx
    rax = v5276;

    // 0x180ef7b8a: mov rdi, r14
    rdi = v5071;

    // 0x180ef7b94: mov rcx, rdi
    rcx = v5330;

    // 0x180ef7b9b: mov rbx, rdi
    rbx = v5330;

    // 0x180ef7ba5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3893;

    // 0x180ef7ba9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3914;

    // 0x180ef7bb8: mov rdx, r15
    rdx = v5248;

    // 0x180ef7bf2: mov rsi, r14
    rsi = v5071;

    // 0x180ef7bfc: mov rcx, rsi
    rcx = v5456;

    // 0x180ef7c03: mov rdi, rsi
    rdi = v5456;

    // 0x180ef7c2e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3073;

    // 0x180ef7c35: mov rdi, rdx
    rdi = v5515;

    // 0x180ef7c38: xor rdi, rsi
    rdi = v5513;

    // 0x180ef7c3f: mov rcx, rdi
    rcx = v5526;

    // 0x180ef7c46: mov rax, rdi
    rax = v5526;

    // 0x180ef7c5a: mov rbx, rdx
    rbx = v5515;

    // 0x180ef7c5d: mov r12, rdx
    r12 = v5515;

    // 0x180ef7c60: xor rbx, r9
    rbx = v5555;

    // 0x180ef7c67: mov rcx, rbx
    rcx = v5568;

    // 0x180ef7c6e: mov r15, rbx
    r15 = v5568;

    // 0x180ef7ca0: mov r9, rdx
    r9 = v5515;

    // 0x180ef7ca3: xor r9, rdi
    r9 = v5635;

    // 0x180ef7caa: mov rcx, r9
    rcx = v5646;

    // 0x180ef7cb1: mov rbx, r9
    rbx = v5646;

    // 0x180ef7cdd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3414;

    // 0x180ef7ceb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3579;

    // 0x180ef7cf2: sub r8, r14
    r8 = v5702;

    // 0x180ef7d09: imul r11, rdx
    r11 = v5758;

    // 0x180ef7d20: mov rdi, r12
    rdi = v5559;

    // 0x180ef7d23: xor rdi, rsi
    rdi = v5799;

    // 0x180ef7d2a: mov rcx, rdi
    rcx = v5810;

    // 0x180ef7d31: mov r15, rdi
    r15 = v5810;

    // 0x180ef7d5f: mov rbx, rdx
    rbx = v5873;

    // 0x180ef7d70: mov rdi, r12
    rdi = v5559;

    // 0x180ef7d73: xor rdi, rsi
    rdi = v5893;

    // 0x180ef7d7a: mov rcx, rdi
    rcx = v5904;

    // 0x180ef7d81: mov rdx, rdi
    rdx = v5904;

    // 0x180ef7db4: lea rcx, [r11 + r9]
    rcx = v5779;

    // 0x180ef7dbc: mov rax, r8
    rax = v5748;

    // 0x180ef7dcc: mov r12, qword ptr [rbp - 0x68]
    r12 = v2805;

    // 0x180ef7dd0: mov r13, r12
    r13 = v6011;

    // 0x180ef7dd3: xor r13, rbx
    r13 = t3;

    // 0x180ef7dd6: imul r13, rbx
    r13 = t4;

    // 0x180ef7dda: mov rcx, r13
    rcx = v6022;

    // 0x180ef7ddd: shr rcx, 0x3c
    rcx = t5;

    // 0x180ef7de1: mov r15, r13
    r15 = v6022;

    // 0x180ef7de4: shr r15, 0x20
    r15 = t6;

    // 0x180ef7de8: shr r15, cl
    r15 = t7;

    // 0x180ef7df8: xor r15, r13
    r15 = t8;

    // 0x180ef7dfb: imul r15, rbx
    r15 = t9;

    // 0x180ef7e09: mov r13, r12
    r13 = v6011;

    // 0x180ef7e0c: xor r13, rbx
    r13 = t10;

    // 0x180ef7e0f: imul r13, rbx
    r13 = t11;

    // 0x180ef7e13: mov rcx, r13
    rcx = v6083;

    // 0x180ef7e16: shr rcx, 0x3c
    rcx = t12;

    // 0x180ef7e1a: mov rdx, r13
    rdx = v6083;

    // 0x180ef7e1d: shr rdx, 0x20
    rdx = t13;

    // 0x180ef7e21: shr rdx, cl
    rdx = t14;

    // 0x180ef7e24: xor rdx, r13
    rdx = t15;

    // 0x180ef7e27: imul rdx, rbx
    rdx = t16;

    // 0x180ef7e2b: xor r15, rdx
    r15 = t17;

    // 0x180ef7e38: xor rbx, r15
    rbx = t18;

    // 0x180ef7e45: mov rax, r12
    rax = v6011;

    // 0x180ef7e48: xor rax, r13
    rax = t19;

    // 0x180ef7e4b: imul rax, r13
    rax = t20;

    // 0x180ef7e4f: mov rcx, rax
    rcx = v6150;

    // 0x180ef7e52: shr rcx, 0x3c
    rcx = t21;

    // 0x180ef7e56: mov r15, rax
    r15 = v6150;

    // 0x180ef7e59: shr r15, 0x20
    r15 = t22;

    // 0x180ef7e5d: shr r15, cl
    r15 = t23;

    // 0x180ef7e60: xor r15, rax
    r15 = t24;

    // 0x180ef7e63: imul r15, r13
    r15 = t25;

    // 0x180ef7e67: xor r15, rdx
    r15 = t26;

    // 0x180ef7e74: mov rax, r12
    rax = v6011;

    // 0x180ef7e77: xor rax, rsi
    rax = t27;

    // 0x180ef7e7a: imul rax, rsi
    rax = t28;

    // 0x180ef7e7e: mov rcx, rax
    rcx = v6208;

    // 0x180ef7e81: shr rcx, 0x3c
    rcx = t29;

    // 0x180ef7e85: mov r13, rax
    r13 = v6208;

    // 0x180ef7e88: shr r13, 0x20
    r13 = t30;

    // 0x180ef7e8c: shr r13, cl
    r13 = t31;

    // 0x180ef7e99: xor rcx, r15
    rcx = t32;

    // 0x180ef7e9c: or rcx, rbx
    rcx = t33;

    // 0x180ef7e9f: xor r13, rax
    r13 = t34;

    // 0x180ef7ea2: imul r13, rsi
    r13 = t35;

    // 0x180ef7ea6: xor r13, rdx
    r13 = t36;

    // 0x180ef7eb3: xor rax, r13
    rax = t37;

    // 0x180ef7eb6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3140;

    // 0x180ef7ec6: or rax, rcx
    rax = t38;

    // 0x180ef7ece: sete al
    rax = t39;

    // 0x180ef7ed3: mov rsi, rax
    rsi = v6308;

    // 0x180ef7ed6: mov rax, qword ptr [rbp - 0xa0]
    rax = v3538;

    // 0x180ef7edd: mov rcx, r12
    rcx = v6011;

    // 0x180ef7ee0: sub rax, r12
    rax = t40;

    // 0x180ef7ee3: or rbx, rsi
    rbx = v6315;

    // 0x180ef7ee6: mov r15, rsi
    r15 = v6315;

    // 0x180ef7ef4: mov r12, rbx
    r12 = v6329;

    // 0x180ef7efb: add rax, rcx
    rax = v6319;

    // 0x180ef7f05: mov rax, rcx
    rax = v6319;

    // 0x180ef7f12: xor rax, rsi
    rax = t41;

    // 0x180ef7f15: imul rax, rsi
    rax = t42;

    // 0x180ef7f19: mov rcx, rax
    rcx = v6396;

    // 0x180ef7f1c: shr rcx, 0x3c
    rcx = t43;

    // 0x180ef7f20: mov rbx, rax
    rbx = v6396;

    // 0x180ef7f23: shr rbx, 0x20
    rbx = t44;

    // 0x180ef7f27: shr rbx, cl
    rbx = t45;

    // 0x180ef7f2a: xor rbx, rax
    rbx = t46;

    // 0x180ef7f2d: imul rbx, rsi
    rbx = t47;

    // 0x180ef7f31: xor rbx, rdx
    rbx = t48;

    // 0x180ef7f38: add r8, rbx
    r8 = t49;

    // 0x180ef7f3b: sub r8, r11
    r8 = t50;

    // 0x180ef7f3e: sub r8, r9
    r8 = v6462;

    // 0x180ef7f41: sub r8, rdi
    r8 = v6470;

    // 0x180ef7f4e: add rax, r8
    rax = t51;

    // 0x180ef7f51: add r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x180ef7f5c: add r10, r14
    r10 = v6504;

    // 0x180ef7f63: add r10, rdi
    r10 = v6520;

    // 0x180ef7f77: add rcx, rax
    rcx = v6538;

    // 0x180ef7f86: mov rdx, rax
    rdx = v6569;

    // 0x180ef7fbc: or rdx, rsi
    rdx = v6627;

    // 0x180ef7fd1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5223;

    // 0x180ef7fd8: mov rax, r15
    rax = v6672;

    // 0x180ef7ff1: add rcx, rdi
    rcx = v6668;

    // 0x180ef7ffc: add rax, rdx
    rax = v6696;

    // 0x180ef800c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2995;

    // 0x180ef8013: imul rdx, rsi
    rdx = t52;

    // 0x180ef801b: lea rbx, [rax + rdx]
    rbx = t53;

    // 0x180ef801f: mov r13, qword ptr [rbp - 0x20]
    r13 = v5250;

    // 0x180ef8023: imul rbx, r13
    rbx = v6738;

    // 0x180ef8027: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x180ef802b: add r8, rax
    r8 = t54;

    // 0x180ef802e: sub r8, rbx
    r8 = t55;

    // 0x180ef8031: add rax, rsi
    rax = t56;

    // 0x180ef8034: sub rax, rbx
    rax = t57;

    // 0x180ef8037: add rbx, rcx
    rbx = t58;

    // 0x180ef803a: mov rsi, r8
    rsi = v6756;

    // 0x180ef803d: mov rcx, r8
    rcx = v6756;

    // 0x180ef8040: mov r11, qword ptr [rbp - 0x48]
    r11 = v5427;

    // 0x180ef8048: sub rax, rcx
    rax = v6772;

    // 0x180ef804b: sub rsi, rcx
    rsi = v6788;

    // 0x180ef804e: add rbx, rcx
    rbx = v6780;

    // 0x180ef8051: mov r10, qword ptr [rbp - 0x18]
    r10 = v5766;

    // 0x180ef8055: imul rax, r10
    rax = v6798;

    // 0x180ef8059: sub rsi, rax
    rsi = t59;

    // 0x180ef805c: add rbx, rax
    rbx = t60;

    // 0x180ef805f: mov rax, r12
    rax = v6353;

    // 0x180ef8062: or rax, qword ptr [rbp - 0x30]
    rax = v5873;

    // 0x180ef806a: mov rdx, rax
    rdx = v6846;

    // 0x180ef806d: add rbx, rsi
    rbx = v6836;

    // 0x180ef807e: mov rcx, rax
    rcx = v6869;

    // 0x180ef8081: mov rdi, rax
    rdi = v6869;

    // 0x180ef8088: mov r8, qword ptr [rbp - 0x80]
    r8 = v2944;

    // 0x180ef808c: sub rcx, r8
    rcx = t61;

    // 0x180ef8093: mov rax, qword ptr [rbp - 0x50]
    rax = v3978;

    // 0x180ef8097: sub rax, r8
    rax = t62;

    // 0x180ef809a: sub rax, rcx
    rax = v6908;

    // 0x180ef809d: mov rsi, rax
    rsi = v6916;

    // 0x180ef80a0: imul rsi, r13
    rsi = v6924;

    // 0x180ef80a4: add rcx, rsi
    rcx = v6926;

    // 0x180ef80a7: sub rax, rsi
    rax = t63;

    // 0x180ef80aa: add r8, rcx
    r8 = t64;

    // 0x180ef80ad: neg rcx
    rcx = t65;

    // 0x180ef80b0: mov rsi, rcx
    rsi = v6954;

    // 0x180ef80b7: mov r12, r11
    r12 = v6792;

    // 0x180ef80ba: add r8, rsi
    r8 = v6946;

    // 0x180ef80bd: sub rax, rsi
    rax = v6938;

    // 0x180ef80c0: sub rcx, rsi
    rcx = v6954;

    // 0x180ef80c3: imul rax, r10
    rax = v6978;

    // 0x180ef80c7: mov r11, r10
    r11 = v6822;

    // 0x180ef80ca: add r8, rax
    r8 = t66;

    // 0x180ef80cd: sub rcx, rax
    rcx = t67;

    // 0x180ef80d4: mov rsi, rdx
    rsi = v6857;

    // 0x180ef80db: add rcx, r8
    rcx = v7000;

    // 0x180ef80de: mov r8, rdi
    r8 = v6879;

    // 0x180ef80e1: mov r10, qword ptr [rbp - 0x88]
    r10 = v2969;

    // 0x180ef80e8: sub r8, r10
    r8 = t68;

    // 0x180ef80f9: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t69;

    // 0x180ef810f: mov rax, rdi
    rax = v7059;

    // 0x180ef8112: and rax, rdx
    rax = t70;

    // 0x180ef8119: mov r14, rdi
    r14 = v7059;

    // 0x180ef811c: shr r14, 0x24
    r14 = t71;

    // 0x180ef8120: lea rax, [rdi + 0x10]
    rax = t72;

    // 0x180ef8124: and rax, rdx
    rax = t73;

    // 0x180ef812b: mov r9d, r14d
    r9 = t74;

    // 0x180ef812e: adc r9d, 0
    r9 = t75;

    // 0x180ef8132: shl r9, 0x24
    r9 = t76;

    // 0x180ef8136: add r10, r8
    r10 = v7043;

    // 0x180ef8139: sub rax, r10
    rax = t77;

    // 0x180ef813c: add rax, r9
    rax = t78;

    // 0x180ef813f: imul rax, r13
    rax = v7157;

    // 0x180ef8143: add r8, rax
    r8 = v7165;

    // 0x180ef8146: mov r9, qword ptr [rbp - 0x98]
    r9 = v3034;

    // 0x180ef814d: sub r9, r10
    r9 = t79;

    // 0x180ef8150: sub r9, rax
    r9 = t80;

    // 0x180ef8153: add rax, r10
    rax = t81;

    // 0x180ef8156: neg r8
    r8 = t82;

    // 0x180ef8159: mov r10, r8
    r10 = v7203;

    // 0x180ef8160: sub r9, r10
    r9 = v7187;

    // 0x180ef8163: sub r8, r10
    r8 = v7203;

    // 0x180ef8166: add rax, r10
    rax = v7195;

    // 0x180ef8169: imul r9, r11
    r9 = v7217;

    // 0x180ef816d: mov rdi, r11
    rdi = v6998;

    // 0x180ef8170: sub r8, r9
    r8 = t83;

    // 0x180ef8173: add rax, r9
    rax = t84;

    // 0x180ef817a: add rax, r8
    rax = v7255;

    // 0x180ef818b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4231;

    // 0x180ef8196: mov r9, r15
    r9 = v6672;

    // 0x180ef819d: mov r15, rsi
    r15 = v7279;

    // 0x180ef81b2: add r8, r11
    r8 = v7281;

    // 0x180ef81bd: add r9, r13
    r9 = v7313;

    // 0x180ef81ca: mov r11, qword ptr [rbp - 0x90]
    r11 = v2982;

    // 0x180ef81d9: add r10, r9
    r10 = v7317;

    // 0x180ef81dc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5873;

    // 0x180ef81e0: or rsi, rdi
    rsi = v7245;

    // 0x180ef81e3: mov r11, rsi
    r11 = v7345;

    // 0x180ef81f5: or r11, r12
    r11 = v7365;

    // 0x180ef8203: sub r10, r13
    r10 = v7335;

    // 0x180ef8206: add r13, r8
    r13 = v7301;

    // 0x180ef8209: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6329;

    // 0x180ef8211: add r13, r10
    r13 = v7423;

    // 0x180ef822a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5403;

    // 0x180ef8238: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x180ef823f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6550;

    // 0x180ef8247: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6366;

    // 0x180ef826d: setne al
    rax = t85;

    // 0x180ef8270: or al, r9b
    rax = t85;

    // 0x180ef827a: or rax, rsi
    rax = v7345;

    // 0x180ef827d: imul rax, qword ptr [rbp - 0xa8]
    rax = v2995;

    // 0x180ef8292: imul rcx, rax
    rcx = t86;

    // 0x180ef8296: add rcx, qword ptr [rbp - 0x60]
    rcx = t87;

    // 0x180ef82a4: imul rax, rdi
    rax = t88;

    // 0x180ef82a8: add rax, qword ptr [rbp - 0x108]
    rax = t89;

    // 0x180ef82b3: add rax, rcx
    rax = v7580;

    // 0x180ef82dc: imul r10, qword ptr [rbp - 0x100]
    r10 = v7644;

    // 0x180ef8312: mov r9, qword ptr [rbp - 0x138]
    r9 = v3021;

    // 0x180ef8319: lea rdi, [rax + r9]
    rdi = t90;

    // 0x180ef831d: add rax, qword ptr [rbp - 0x140]
    rax = t91;

    // 0x180ef8324: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5223;

    // 0x180ef832f: sub rdi, rdx
    rdi = v7694;

    // 0x180ef833c: add rdi, r10
    rdi = t92;

    // 0x180ef833f: mov r13, rdi
    r13 = v7720;

    // 0x180ef8342: imul r13, qword ptr [rbp - 0x20]
    r13 = v7728;

    // 0x180ef8347: sub rax, rdx
    rax = v7696;

    // 0x180ef834a: sub rax, r13
    rax = t93;

    // 0x180ef834d: add rax, r10
    rax = t94;

    // 0x180ef8350: mov r10, rax
    r10 = v7750;

    // 0x180ef8353: mov r11, qword ptr [rbp - 0x48]
    r11 = v5427;

    // 0x180ef835b: sub rdi, r13
    rdi = t95;

    // 0x180ef835e: sub rdi, r10
    rdi = v7766;

    // 0x180ef8361: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7774;

    // 0x180ef8366: sub rax, r10
    rax = v7750;

    // 0x180ef8369: sub rax, rdi
    rax = t96;

    // 0x180ef837f: add rbx, rdx
    rbx = v7808;

    // 0x180ef8382: add rbx, r13
    rbx = t97;

    // 0x180ef8385: add rbx, r10
    rbx = v7820;

    // 0x180ef8388: add rbx, rdi
    rbx = t98;

    // 0x180ef8395: add rcx, rbx
    rcx = t99;

    // 0x180ef8398: add rcx, rax
    rcx = v7846;

    // 0x180ef83b1: mov r10, qword ptr [rbp - 0x118]
    r10 = v3429;

    // 0x180ef83b8: add r9, r10
    r9 = t100;

    // 0x180ef83bb: imul r9, rcx
    r9 = v7893;

    // 0x180ef83bf: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3452;

    // 0x180ef83c6: sub rdx, r9
    rdx = t101;

    // 0x180ef83c9: mov r13, qword ptr [rbp - 0x40]
    r13 = v6329;

    // 0x180ef83d1: add r9, qword ptr [rbp - 0x10]
    r9 = t102;

    // 0x180ef83d5: add r9, rdx
    r9 = v7921;

    // 0x180ef83e0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7059;

    // 0x180ef83e4: add rdx, 0x14
    rdx = t103;

    // 0x180ef83f2: and rdx, rax
    rdx = t104;

    // 0x180ef83f9: adc r14d, 0
    r14 = t105;

    // 0x180ef83fd: shl r14, 0x24
    r14 = t106;

    // 0x180ef8401: or r14, rdx
    r14 = t107;

    // 0x180ef8404: mov rax, qword ptr [rbp - 0x98]
    rax = v3034;

    // 0x180ef840b: sub rax, r14
    rax = t108;

    // 0x180ef840e: mov r15, qword ptr [rbp - 0x70]
    r15 = v7345;

    // 0x180ef8412: or r8, r15
    r8 = v8008;

    // 0x180ef8415: or r8, r11
    r8 = v8010;

    // 0x180ef8418: imul r8, rax
    r8 = v8000;

    // 0x180ef841c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3564;

    // 0x180ef8423: sub rdx, r14
    rdx = t109;

    // 0x180ef8426: sub rdx, r8
    rdx = t110;

    // 0x180ef842d: add rdx, r8
    rdx = v8024;

    // 0x180ef8430: add rdx, r14
    rdx = t111;

    // 0x180ef843b: mov rax, qword ptr [rbp - 0x148]
    rax = v3047;

    // 0x180ef8442: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3551;

    // 0x180ef8449: sub rdx, rax
    rdx = t112;

    // 0x180ef8450: add rdx, rax
    rdx = v8077;

    // 0x180ef8465: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3060;

    // 0x180ef846c: imul rax, r8
    rax = t113;

    // 0x180ef8470: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5250;

    // 0x180ef8474: or rdi, r11
    rdi = v8120;

    // 0x180ef8477: mov r9, r11
    r9 = v7760;

    // 0x180ef8484: mov r14, rsi
    r14 = v7704;

    // 0x180ef8495: add rdx, rbx
    rdx = v8139;

    // 0x180ef8498: mov rsi, rdi
    rsi = v8122;

    // 0x180ef849b: imul rdx, rdi
    rdx = v8141;

    // 0x180ef849f: imul rsi, r8
    rsi = v8114;

    // 0x180ef84ad: imul rdi, rsi
    rdi = t114;

    // 0x180ef84b1: add rdi, rax
    rdi = t115;

    // 0x180ef84c1: imul r11, r8
    r11 = t116;

    // 0x180ef84cf: imul rax, rsi
    rax = t117;

    // 0x180ef84d3: add r11, rax
    r11 = t118;

    // 0x180ef84d6: imul r11, r15
    r11 = v8192;

    // 0x180ef84da: add rax, qword ptr [rbp - 0x150]
    rax = t119;

    // 0x180ef84e1: add rdi, r11
    rdi = t120;

    // 0x180ef84e4: sub rax, r11
    rax = t121;

    // 0x180ef84eb: add rax, rdi
    rax = v8212;

    // 0x180ef84f6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3073;

    // 0x180ef84fd: lea rax, [r10 + rsi]
    rax = v7891;

    // 0x180ef8501: imul rax, rcx
    rax = v8253;

    // 0x180ef8513: add rcx, r10
    rcx = v7891;

    // 0x180ef8521: add rax, rcx
    rax = v8289;

    // 0x180ef852c: mov rax, qword ptr [rbp - 0x160]
    rax = v3086;

    // 0x180ef8533: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3525;

    // 0x180ef853a: sub rcx, rax
    rcx = t122;

    // 0x180ef8541: add rcx, rax
    rcx = v8312;

    // 0x180ef854c: mov rsi, r9
    rsi = v8129;

    // 0x180ef854f: or rsi, r13
    rsi = v7915;

    // 0x180ef8552: or rsi, qword ptr [rbp - 0x90]
    rsi = v7365;

    // 0x180ef8559: mov rax, qword ptr [rbp - 0x168]
    rax = v3099;

    // 0x180ef8560: mov r8, qword ptr [rbp - 0x50]
    r8 = v3978;

    // 0x180ef8564: sub rax, r8
    rax = v8363;

    // 0x180ef856b: add rsi, r8
    rsi = v8365;

    // 0x180ef8580: mov r11, qword ptr [rbp - 0x38]
    r11 = v3414;

    // 0x180ef8587: mov r10, qword ptr [rbp - 0x170]
    r10 = v2831;

    // 0x180ef858e: mov rcx, r10
    rcx = v8409;

    // 0x180ef8591: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2792;

    // 0x180ef85ab: mov rax, rdi
    rax = v8413;

    // 0x180ef85ae: mov r9, rdi
    r9 = v8413;

    // 0x180ef85b8: mov rcx, rax
    rcx = v8445;

    // 0x180ef85bb: sub rcx, rsi
    rcx = v8457;

    // 0x180ef85cb: add rcx, r8
    rcx = v8459;

    // 0x180ef85ce: mov r15, qword ptr [rbp - 0x30]
    r15 = v5873;

    // 0x180ef85d6: sub rcx, rdi
    rcx = v8477;

    // 0x180ef85e6: add rsi, r9
    rsi = v8443;

    // 0x180ef85e9: add rsi, rdi
    rsi = v8509;

    // 0x180ef85fd: add rcx, r8
    rcx = v8527;

    // 0x180ef8608: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5944;

    // 0x180ef8636: sub rax, rcx
    rax = v8595;

    // 0x180ef865a: add rcx, rax
    rcx = v8635;

    // 0x180ef865d: add rcx, rsi
    rcx = v8647;

    // 0x180ef8672: add rcx, qword ptr [rbp - 0x68]
    rcx = t123;

    // 0x180ef867e: add rax, rcx
    rax = v8635;

    // 0x180ef86a5: mov rsi, rbx
    rsi = v8135;

    // 0x180ef86b8: imul rax, qword ptr [rbp - 0x18]
    rax = v8743;

    // 0x180ef86d1: sub rsi, rcx
    rsi = v8755;

    // 0x180ef86d4: mov r9, rsi
    r9 = v8777;

    // 0x180ef86e8: add r8, r10
    r8 = v8409;

    // 0x180ef86f1: add r8, rcx
    r8 = v8817;

    // 0x180ef86f4: add r8, rsi
    r8 = v8825;

    // 0x180ef870f: pop rbp
    rbp = v2057;

    // 0x180393130: mov rsp, r12
    rsp = v7466;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7481;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6859;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7033;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7267;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7427;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7606;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7854;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7929;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8058;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8093;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8232;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8293;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8328;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8379;

    // 0x180019c50: mov r15, r8
    r15 = v8891;

    // 0x180019c53: mov rbp, rdx
    rbp = v8901;

    // 0x180019c56: mov rsi, rcx
    rsi = v8899;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5359;

    // 0x180019c6b: mov rdi, r9
    rdi = v8913;

    // 0x180019c6e: imul rdi, rdx
    rdi = t124;

    // 0x180019c72: mov r8, rdi
    r8 = v9079;

    // 0x180019c75: shr r8, 0x20
    r8 = t125;

    // 0x180019c79: mov rcx, rdi
    rcx = v9079;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t126;

    // 0x180019c80: shr r8, cl
    r8 = t127;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9118;

    // 0x180019c97: sub rcx, r12
    rcx = v9120;

    // 0x180019ca3: xor rdi, r8
    rdi = t128;

    // 0x180019ca6: imul rdi, rdx
    rdi = t129;

    // 0x180019caa: xor rdi, r9
    rdi = t130;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9116;

    // 0x180019cb8: sub rcx, r13
    rcx = v9170;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v9073;

    // 0x180019cc4: sub rax, r13
    rax = v9118;

    // 0x180019cd1: imul rcx, rdi
    rcx = t131;

    // 0x180019cdf: xor r15, rcx
    r15 = t132;

    // 0x180019ce7: mov rbp, rax
    rbp = v9193;

    // 0x180019cea: mov ecx, r15d
    rcx = t133;

    // 0x180019cfa: imul rcx, rdi
    rcx = t134;

    // 0x180019d08: xor rdx, rcx
    rdx = t135;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9247;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9254;

    // 0x180019d11: add rbp, rax
    rbp = v9193;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9191;

    // 0x180019d23: cmova rbp, rdx
    rbp = t136;

    // 0x180019d31: imul rax, rdi
    rax = t137;

    // 0x180019d44: xor rcx, r9
    rcx = t138;

    // 0x180019d47: xor rcx, rax
    rcx = t139;

    // 0x180019d54: imul rax, rdi
    rax = t140;

    // 0x180019d5f: sub r8, rax
    r8 = t141;

    // 0x180019d62: mov rdx, rbp
    rdx = v9300;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee7f = t149;
    *(uint8_t*)0x7fff001fee7e = t150;
    *(uint8_t*)0x7fff001fee7d = t151;
    *(uint8_t*)0x7fff001fee7c = t152;
    *(uint8_t*)0x7fff001fee7b = t153;
    *(uint8_t*)0x7fff001fee7a = t154;
    *(uint8_t*)0x7fff001fee79 = t155;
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
    *(uint8_t*)0x7fff001fee27 = t156;
    *(uint8_t*)0x7fff001fee26 = t157;
    *(uint8_t*)0x7fff001fee25 = t158;
    *(uint8_t*)0x7fff001fee24 = t159;
    *(uint8_t*)0x7fff001fee23 = t160;
    *(uint8_t*)0x7fff001fee22 = t161;
    *(uint8_t*)0x7fff001fee21 = t162;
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
    *(uint8_t*)0x7fff001feebf = t163;
    *(uint8_t*)0x7fff001feebe = t164;
    *(uint8_t*)0x7fff001feebd = t165;
    *(uint8_t*)0x7fff001feebc = t166;
    *(uint8_t*)0x7fff001feebb = t167;
    *(uint8_t*)0x7fff001feeba = t168;
    *(uint8_t*)0x7fff001feeb9 = t169;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t170;
    *(uint8_t*)0x7fff001feec6 = t171;
    *(uint8_t*)0x7fff001feec5 = t172;
    *(uint8_t*)0x7fff001feec4 = t173;
    *(uint8_t*)0x7fff001feec3 = t174;
    *(uint8_t*)0x7fff001feec2 = t175;
    *(uint8_t*)0x7fff001feec1 = t176;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t177;
    *(uint8_t*)0x7fff001feee6 = t178;
    *(uint8_t*)0x7fff001feee5 = t179;
    *(uint8_t*)0x7fff001feee4 = t180;
    *(uint8_t*)0x7fff001feee3 = t181;
    *(uint8_t*)0x7fff001feee2 = t182;
    *(uint8_t*)0x7fff001feee1 = t183;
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
    *(uint8_t*)0x7fff001feeff = t184;
    *(uint8_t*)0x7fff001feefe = t185;
    *(uint8_t*)0x7fff001feefd = t186;
    *(uint8_t*)0x7fff001feefc = t187;
    *(uint8_t*)0x7fff001feefb = t188;
    *(uint8_t*)0x7fff001feefa = t189;
    *(uint8_t*)0x7fff001feef9 = t190;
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
    *(uint8_t*)0x7fff001fef0f = t191;
    *(uint8_t*)0x7fff001fef0e = t192;
    *(uint8_t*)0x7fff001fef0d = t193;
    *(uint8_t*)0x7fff001fef0c = t194;
    *(uint8_t*)0x7fff001fef0b = t195;
    *(uint8_t*)0x7fff001fef0a = t196;
    *(uint8_t*)0x7fff001fef09 = t197;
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
    *(uint8_t*)0x7fff001fef37 = t198;
    *(uint8_t*)0x7fff001fef36 = t199;
    *(uint8_t*)0x7fff001fef35 = t200;
    *(uint8_t*)0x7fff001fef34 = t201;
    *(uint8_t*)0x7fff001fef33 = t202;
    *(uint8_t*)0x7fff001fef32 = t203;
    *(uint8_t*)0x7fff001fef31 = t204;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef7f = t212;
    *(uint8_t*)0x7fff001fef7e = t213;
    *(uint8_t*)0x7fff001fef7d = t214;
    *(uint8_t*)0x7fff001fef7c = t215;
    *(uint8_t*)0x7fff001fef7b = t216;
    *(uint8_t*)0x7fff001fef7a = t217;
    *(uint8_t*)0x7fff001fef79 = t218;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t219;
    *(uint8_t*)0x7fff001fefbe = t220;
    *(uint8_t*)0x7fff001fefbd = t221;
    *(uint8_t*)0x7fff001fefbc = t222;
    *(uint8_t*)0x7fff001fefbb = t223;
    *(uint8_t*)0x7fff001fefba = t224;
    *(uint8_t*)0x7fff001fefb9 = t225;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bc051: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d105c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d105d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ef732d: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ef733c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xda;
    *(uint8_t*)0x7fff001fed6d = 0xf5;
    *(uint8_t*)0x7fff001fed6c = 0x9e;
    *(uint8_t*)0x7fff001fed6b = 0xc8;
    *(uint8_t*)0x7fff001fed6a = 0x81;
    *(uint8_t*)0x7fff001fed69 = 0x79;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x180ef7348: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t226;
    *(uint8_t*)0x7fff001fedce = t227;
    *(uint8_t*)0x7fff001fedcd = t228;
    *(uint8_t*)0x7fff001fedcc = t229;
    *(uint8_t*)0x7fff001fedcb = t230;
    *(uint8_t*)0x7fff001fedca = t231;
    *(uint8_t*)0x7fff001fedc9 = t232;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x180ef7351: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t233;
    *(uint8_t*)0x7fff001fedbe = t234;
    *(uint8_t*)0x7fff001fedbd = t235;
    *(uint8_t*)0x7fff001fedbc = t236;
    *(uint8_t*)0x7fff001fedbb = t237;
    *(uint8_t*)0x7fff001fedba = t238;
    *(uint8_t*)0x7fff001fedb9 = t239;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x180ef735a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v2831;

    // 0x180ef7388: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x38c021b8d87afc61;

    // 0x180ef738b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ef739b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x38c021b8d87afc62;

    // 0x180ef73a5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2888;

    // 0x180ef73a9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x180ef73cf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t240;
    *(uint8_t*)0x7fff001fedb6 = t241;
    *(uint8_t*)0x7fff001fedb5 = t242;
    *(uint8_t*)0x7fff001fedb4 = t243;
    *(uint8_t*)0x7fff001fedb3 = t244;
    *(uint8_t*)0x7fff001fedb2 = t245;
    *(uint8_t*)0x7fff001fedb1 = t246;
    *(uint64_t*)0x7fff001fedb0 = v2944;

    // 0x180ef73e2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t247;
    *(uint8_t*)0x7fff001fedae = t248;
    *(uint8_t*)0x7fff001fedad = t249;
    *(uint8_t*)0x7fff001fedac = t250;
    *(uint8_t*)0x7fff001fedab = t251;
    *(uint8_t*)0x7fff001fedaa = t252;
    *(uint8_t*)0x7fff001feda9 = t253;
    *(uint64_t*)0x7fff001feda8 = v2969;

    // 0x180ef73f1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2982;

    // 0x180ef7400: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t254;
    *(uint8_t*)0x7fff001fed8e = t255;
    *(uint8_t*)0x7fff001fed8d = t256;
    *(uint8_t*)0x7fff001fed8c = t257;
    *(uint8_t*)0x7fff001fed8b = t258;
    *(uint8_t*)0x7fff001fed8a = t259;
    *(uint8_t*)0x7fff001fed89 = t260;
    *(uint64_t*)0x7fff001fed88 = v2995;

    // 0x180ef740f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t261;
    *(uint8_t*)0x7fff001fecf6 = t262;
    *(uint8_t*)0x7fff001fecf5 = t263;
    *(uint8_t*)0x7fff001fecf4 = t264;
    *(uint8_t*)0x7fff001fecf3 = t265;
    *(uint8_t*)0x7fff001fecf2 = t266;
    *(uint8_t*)0x7fff001fecf1 = t267;
    *(uint64_t*)0x7fff001fecf0 = v3008;

    // 0x180ef741e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t268;
    *(uint8_t*)0x7fff001fecfe = t269;
    *(uint8_t*)0x7fff001fecfd = t270;
    *(uint8_t*)0x7fff001fecfc = t271;
    *(uint8_t*)0x7fff001fecfb = t272;
    *(uint8_t*)0x7fff001fecfa = t273;
    *(uint8_t*)0x7fff001fecf9 = t274;
    *(uint64_t*)0x7fff001fecf8 = v3021;

    // 0x180ef742d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3034;

    // 0x180ef743c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t275;
    *(uint8_t*)0x7fff001fecee = t276;
    *(uint8_t*)0x7fff001feced = t277;
    *(uint8_t*)0x7fff001fecec = t278;
    *(uint8_t*)0x7fff001feceb = t279;
    *(uint8_t*)0x7fff001fecea = t280;
    *(uint8_t*)0x7fff001fece9 = t281;
    *(uint64_t*)0x7fff001fece8 = v3047;

    // 0x180ef744b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t282;
    *(uint8_t*)0x7fff001fed86 = t283;
    *(uint8_t*)0x7fff001fed85 = t284;
    *(uint8_t*)0x7fff001fed84 = t285;
    *(uint8_t*)0x7fff001fed83 = t286;
    *(uint8_t*)0x7fff001fed82 = t287;
    *(uint8_t*)0x7fff001fed81 = t288;
    *(uint64_t*)0x7fff001fed80 = v3060;

    // 0x180ef745a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3073;

    // 0x180ef7469: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t289;
    *(uint8_t*)0x7fff001fecd6 = t290;
    *(uint8_t*)0x7fff001fecd5 = t291;
    *(uint8_t*)0x7fff001fecd4 = t292;
    *(uint8_t*)0x7fff001fecd3 = t293;
    *(uint8_t*)0x7fff001fecd2 = t294;
    *(uint8_t*)0x7fff001fecd1 = t295;
    *(uint64_t*)0x7fff001fecd0 = v3086;

    // 0x180ef7478: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3099;

    // 0x180ef748d: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180ef749c: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xeca33071ee461914;

    // 0x180ef750d: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x180ef7585: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3352;

    // 0x180ef75be: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3407;

    // 0x180ef75cf: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x35;
    *(uint8_t*)0x7fff001fed1e = 0xe1;
    *(uint8_t*)0x7fff001fed1d = 0x98;
    *(uint8_t*)0x7fff001fed1c = 0x56;
    *(uint8_t*)0x7fff001fed1b = 0xb0;
    *(uint8_t*)0x7fff001fed1a = 0x32;
    *(uint8_t*)0x7fff001fed19 = 0x8;
    *(uint64_t*)0x7fff001fed18 = v3429;

    // 0x180ef75e4: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x35;
    *(uint8_t*)0x7fff001fed16 = 0xe1;
    *(uint8_t*)0x7fff001fed15 = 0x98;
    *(uint8_t*)0x7fff001fed14 = 0x56;
    *(uint8_t*)0x7fff001fed13 = 0xb0;
    *(uint8_t*)0x7fff001fed12 = 0x32;
    *(uint8_t*)0x7fff001fed11 = 0x8;
    *(uint64_t*)0x7fff001fed10 = v3452;

    // 0x180ef75eb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3140;

    // 0x180ef7617: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x311979d418b9a9a;

    // 0x180ef761e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3525;

    // 0x180ef7629: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3538;

    // 0x180ef7634: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3551;

    // 0x180ef7640: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3564;

    // 0x180ef7667: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t296;
    *(uint8_t*)0x7fff001fece6 = t297;
    *(uint8_t*)0x7fff001fece5 = t298;
    *(uint8_t*)0x7fff001fece4 = t299;
    *(uint8_t*)0x7fff001fece3 = t300;
    *(uint8_t*)0x7fff001fece2 = t301;
    *(uint8_t*)0x7fff001fece1 = t302;
    *(uint64_t*)0x7fff001fece0 = v3589;

    // 0x180ef7687: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t303;
    *(uint8_t*)0x7fff001fed2e = t304;
    *(uint8_t*)0x7fff001fed2d = t305;
    *(uint8_t*)0x7fff001fed2c = t306;
    *(uint8_t*)0x7fff001fed2b = t307;
    *(uint8_t*)0x7fff001fed2a = t308;
    *(uint8_t*)0x7fff001fed29 = t309;
    *(uint64_t*)0x7fff001fed28 = v3616;

    // 0x180ef771d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x9b;
    *(uint8_t*)0x7fff001fedfe = 0xe7;
    *(uint8_t*)0x7fff001fedfd = 0xa5;
    *(uint8_t*)0x7fff001fedfc = 0x90;
    *(uint8_t*)0x7fff001fedfb = 0x7;
    *(uint8_t*)0x7fff001fedfa = 0x78;
    *(uint8_t*)0x7fff001fedf9 = 0xeb;
    *(uint64_t*)0x7fff001fedf8 = v3414;

    // 0x180ef7738: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3579;

    // 0x180ef7781: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3893;

    // 0x180ef778f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3914;

    // 0x180ef77c8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3978;

    // 0x180ef77d2: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef77dd: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef7807: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef781c: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef7823: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef7859: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef787b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef7885: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef78f3: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4231;

    // 0x180ef7980: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4605;

    // 0x180ef79b4: cmp cx, ax
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x180ef79d0: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4668;

    // 0x180ef79f2: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x1d;

    // 0x180ef79fc: test r13d, r13d
    *(bytes<0>*)<sym> = 0xfc0;

    // 0x180ef7a09: cmp di, r13w
    *(bytes<0>*)<sym> = 0xf201;

    // 0x180ef7a31: cmp r12w, r8w
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x180ef7a3d: test ebx, 0xff1
    *(bytes<0>*)<sym> = 0xff0;

    // 0x180ef7a4b: test r11d, r11d
    *(bytes<0>*)<sym> = 0xfff;

    // 0x180ef7a51: cmp cx, 0xf
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180ef7a5e: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0xf001;

    // 0x180ef7a64: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180ef7b23: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5223;

    // 0x180ef7b4c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5250;

    // 0x180ef7b6f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5284;

    // 0x180ef7b76: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xad;
    *(uint8_t*)0x7fff001fed56 = 0xf6;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x2f;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0xdd;
    *(uint64_t*)0x7fff001fed50 = v5299;

    // 0x180ef7bad: mov qword ptr [r9 + rdx], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5359;

    // 0x180ef7bcd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xa2;
    *(uint8_t*)0x7fff001fed5e = 0x37;
    *(uint8_t*)0x7fff001fed5d = 0x37;
    *(uint8_t*)0x7fff001fed5c = 0x8b;
    *(uint8_t*)0x7fff001fed5b = 0xd9;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v5403;

    // 0x180ef7be4: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5427;

    // 0x180ef7ce6: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xfa;

    // 0x180ef7d05: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5766;

    // 0x180ef7d4f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf6c54e8a5c2bf4e6;

    // 0x180ef7d62: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5873;

    // 0x180ef7d95: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x2f;
    *(uint8_t*)0x7fff001fed46 = 0xe5;
    *(uint8_t*)0x7fff001fed45 = 0x24;
    *(uint8_t*)0x7fff001fed44 = 0x4f;
    *(uint8_t*)0x7fff001fed43 = 0x8;
    *(uint8_t*)0x7fff001fed42 = 0x61;
    *(uint8_t*)0x7fff001fed41 = 0x2;
    *(uint64_t*)0x7fff001fed40 = v5944;

    // 0x180ef7db8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5986;

    // 0x180ef7ee9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6315;

    // 0x180ef7ef7: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6329;

    // 0x180ef7efe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t310;
    *(uint8_t*)0x7fff001fed96 = t311;
    *(uint8_t*)0x7fff001fed95 = t312;
    *(uint8_t*)0x7fff001fed94 = t313;
    *(uint8_t*)0x7fff001fed93 = t314;
    *(uint8_t*)0x7fff001fed92 = t315;
    *(uint8_t*)0x7fff001fed91 = t316;
    *(uint64_t*)0x7fff001fed90 = v6366;

    // 0x180ef7f34: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t317;
    *(uint8_t*)0x7fff001fedce = t318;
    *(uint8_t*)0x7fff001fedcd = t319;
    *(uint8_t*)0x7fff001fedcc = t320;
    *(uint8_t*)0x7fff001fedcb = t321;
    *(uint8_t*)0x7fff001fedca = t322;
    *(uint8_t*)0x7fff001fedc9 = t323;
    *(uint64_t*)0x7fff001fedc8 = v6436;

    // 0x180ef7f7a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x5;
    *(uint8_t*)0x7fff001fee0e = 0xc7;
    *(uint8_t*)0x7fff001fee0d = 0x8f;
    *(uint8_t*)0x7fff001fee0c = 0x6d;
    *(uint8_t*)0x7fff001fee0b = 0x55;
    *(uint8_t*)0x7fff001fee0a = 0xb0;
    *(uint8_t*)0x7fff001fee09 = 0xa0;
    *(uint64_t*)0x7fff001fee08 = v6550;

    // 0x180ef7f9f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x63;

    // 0x180ef7fb2: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x180ef8017: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t324;
    *(uint8_t*)0x7fff001fedd6 = t325;
    *(uint8_t*)0x7fff001fedd5 = t326;
    *(uint8_t*)0x7fff001fedd4 = t327;
    *(uint8_t*)0x7fff001fedd3 = t328;
    *(uint8_t*)0x7fff001fedd2 = t329;
    *(uint8_t*)0x7fff001fedd1 = t330;
    *(uint64_t*)0x7fff001fedd0 = v6723;

    // 0x180ef8084: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xca;
    *(uint8_t*)0x7fff001fee26 = 0x1e;
    *(uint8_t*)0x7fff001fee25 = 0x67;
    *(uint8_t*)0x7fff001fee24 = 0xa9;
    *(uint8_t*)0x7fff001fee23 = 0x4f;
    *(uint8_t*)0x7fff001fee22 = 0xcd;
    *(uint8_t*)0x7fff001fee21 = 0xf7;
    *(uint64_t*)0x7fff001fee20 = v6869;

    // 0x180ef80d7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6857;

    // 0x180ef8101: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t331;
    *(uint8_t*)0x7fff001fedbe = t332;
    *(uint8_t*)0x7fff001fedbd = t333;
    *(uint8_t*)0x7fff001fedbc = t334;
    *(uint8_t*)0x7fff001fedbb = t335;
    *(uint8_t*)0x7fff001fedba = t336;
    *(uint8_t*)0x7fff001fedb9 = t337;
    *(uint64_t*)0x7fff001fedb8 = v7059;

    // 0x180ef8115: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t338;
    *(uint8_t*)0x7fff001fedb6 = t339;
    *(uint8_t*)0x7fff001fedb5 = t340;
    *(uint8_t*)0x7fff001fedb4 = t341;
    *(uint8_t*)0x7fff001fedb3 = t342;
    *(uint8_t*)0x7fff001fedb2 = t343;
    *(uint8_t*)0x7fff001fedb1 = t344;
    *(uint64_t*)0x7fff001fedb0 = v7078;

    // 0x180ef8127: cmp rax, 0x10
    *(bytes<0>*)<sym> = t345;

    // 0x180ef812b: mov r9d, r14d
    *(bytes<0>*)<sym> = t346;

    // 0x180ef812e: adc r9d, 0
    *(bytes<0>*)<sym> = t347;

    // 0x180ef81e6: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7345;

    // 0x180ef81ee: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7365;

    // 0x180ef81f8: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7383;

    // 0x180ef8243: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x5;
    *(uint8_t*)0x7fff001fee46 = 0xc7;
    *(uint8_t*)0x7fff001fee45 = 0x8f;
    *(uint8_t*)0x7fff001fee44 = 0x6d;
    *(uint8_t*)0x7fff001fee43 = 0x55;
    *(uint8_t*)0x7fff001fee42 = 0xb0;
    *(uint8_t*)0x7fff001fee41 = 0xa0;
    *(uint64_t*)0x7fff001fee40 = v7468;

    // 0x180ef824e: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
    *(uint64_t*)0x7fff001fee48 = v7481;

    // 0x180ef8253: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t355;
    *(uint8_t*)0x7fff001fee7e = t356;
    *(uint8_t*)0x7fff001fee7d = t357;
    *(uint8_t*)0x7fff001fee7c = t358;
    *(uint8_t*)0x7fff001fee7b = t359;
    *(uint8_t*)0x7fff001fee7a = t360;
    *(uint8_t*)0x7fff001fee79 = t361;
    *(uint64_t*)0x7fff001fee78 = v6859;

    // 0x180ef8258: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t362;
    *(uint8_t*)0x7fff001feebe = t363;
    *(uint8_t*)0x7fff001feebd = t364;
    *(uint8_t*)0x7fff001feebc = t365;
    *(uint8_t*)0x7fff001feebb = t366;
    *(uint8_t*)0x7fff001feeba = t367;
    *(uint8_t*)0x7fff001feeb9 = t368;
    *(uint64_t*)0x7fff001feeb8 = v7033;

    // 0x180ef825d: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t369;
    *(uint8_t*)0x7fff001feec6 = t370;
    *(uint8_t*)0x7fff001feec5 = t371;
    *(uint8_t*)0x7fff001feec4 = t372;
    *(uint8_t*)0x7fff001feec3 = t373;
    *(uint8_t*)0x7fff001feec2 = t374;
    *(uint8_t*)0x7fff001feec1 = t375;
    *(uint64_t*)0x7fff001feec0 = v7267;

    // 0x180ef8265: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7427;

    // 0x180ef82b6: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t376;
    *(uint8_t*)0x7fff001feefe = t377;
    *(uint8_t*)0x7fff001feefd = t378;
    *(uint8_t*)0x7fff001feefc = t379;
    *(uint8_t*)0x7fff001feefb = t380;
    *(uint8_t*)0x7fff001feefa = t381;
    *(uint8_t*)0x7fff001feef9 = t382;
    *(uint64_t*)0x7fff001feef8 = v7606;

    // 0x180ef839b: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t383;
    *(uint8_t*)0x7fff001fef0e = t384;
    *(uint8_t*)0x7fff001fef0d = t385;
    *(uint8_t*)0x7fff001fef0c = t386;
    *(uint8_t*)0x7fff001fef0b = t387;
    *(uint8_t*)0x7fff001fef0a = t388;
    *(uint8_t*)0x7fff001fef09 = t389;
    *(uint64_t*)0x7fff001fef08 = v7854;

    // 0x180ef83d8: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t390;
    *(uint8_t*)0x7fff001fef36 = t391;
    *(uint8_t*)0x7fff001fef35 = t392;
    *(uint8_t*)0x7fff001fef34 = t393;
    *(uint8_t*)0x7fff001fef33 = t394;
    *(uint8_t*)0x7fff001fef32 = t395;
    *(uint8_t*)0x7fff001fef31 = t396;
    *(uint64_t*)0x7fff001fef30 = v7929;

    // 0x180ef83f5: cmp rdx, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t397;

    // 0x180ef83f9: adc r14d, 0
    *(bytes<0>*)<sym> = t398;

    // 0x180ef8433: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t399;
    *(uint8_t*)0x7fff001fef3e = t400;
    *(uint8_t*)0x7fff001fef3d = t401;
    *(uint8_t*)0x7fff001fef3c = t402;
    *(uint8_t*)0x7fff001fef3b = t403;
    *(uint8_t*)0x7fff001fef3a = t404;
    *(uint8_t*)0x7fff001fef39 = t405;
    *(uint64_t*)0x7fff001fef38 = v8058;

    // 0x180ef8453: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v8093;

    // 0x180ef84ee: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t413;
    *(uint8_t*)0x7fff001fef7e = t414;
    *(uint8_t*)0x7fff001fef7d = t415;
    *(uint8_t*)0x7fff001fef7c = t416;
    *(uint8_t*)0x7fff001fef7b = t417;
    *(uint8_t*)0x7fff001fef7a = t418;
    *(uint8_t*)0x7fff001fef79 = t419;
    *(uint64_t*)0x7fff001fef78 = v8232;

    // 0x180ef8524: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8293;

    // 0x180ef8544: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t420;
    *(uint8_t*)0x7fff001fefbe = t421;
    *(uint8_t*)0x7fff001fefbd = t422;
    *(uint8_t*)0x7fff001fefbc = t423;
    *(uint8_t*)0x7fff001fefbb = t424;
    *(uint8_t*)0x7fff001fefba = t425;
    *(uint8_t*)0x7fff001fefb9 = t426;
    *(uint64_t*)0x7fff001fefb8 = v8328;

    // 0x180ef856e: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v8379;

    // 0x180ef8600: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8539;

    // 0x180ef8660: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8655;

    // 0x180ef8687: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8696;

    // 0x180393133: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x180393138;

    // 0x180393140: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x180393145;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t427;
    *(uint8_t*)0x7fff001feff6 = t428;
    *(uint8_t*)0x7fff001feff5 = t429;
    *(uint8_t*)0x7fff001feff4 = t430;
    *(uint8_t*)0x7fff001feff3 = t431;
    *(uint8_t*)0x7fff001feff2 = t432;
    *(uint8_t*)0x7fff001feff1 = t433;
    *(uint64_t*)0x7fff001feff0 = v8907;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t434;
    *(uint8_t*)0x7fff001fefee = t435;
    *(uint8_t*)0x7fff001fefed = t436;
    *(uint8_t*)0x7fff001fefec = t437;
    *(uint8_t*)0x7fff001fefeb = t438;
    *(uint8_t*)0x7fff001fefea = t439;
    *(uint8_t*)0x7fff001fefe9 = t440;
    *(uint64_t*)0x7fff001fefe8 = v8911;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t441;
    *(uint8_t*)0x7fff001fefe6 = t442;
    *(uint8_t*)0x7fff001fefe5 = t443;
    *(uint8_t*)0x7fff001fefe4 = t444;
    *(uint8_t*)0x7fff001fefe3 = t445;
    *(uint8_t*)0x7fff001fefe2 = t446;
    *(uint8_t*)0x7fff001fefe1 = t447;
    *(uint64_t*)0x7fff001fefe0 = v8931;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t448;
    *(uint8_t*)0x7fff001fefde = t449;
    *(uint8_t*)0x7fff001fefdd = t450;
    *(uint8_t*)0x7fff001fefdc = t451;
    *(uint8_t*)0x7fff001fefdb = t452;
    *(uint8_t*)0x7fff001fefda = t453;
    *(uint8_t*)0x7fff001fefd9 = t454;
    *(uint64_t*)0x7fff001fefd8 = v8921;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t455;
    *(uint8_t*)0x7fff001fefd6 = t456;
    *(uint8_t*)0x7fff001fefd5 = t457;
    *(uint8_t*)0x7fff001fefd4 = t458;
    *(uint8_t*)0x7fff001fefd3 = t459;
    *(uint8_t*)0x7fff001fefd2 = t460;
    *(uint8_t*)0x7fff001fefd1 = t461;
    *(uint64_t*)0x7fff001fefd0 = v8927;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t462;
    *(uint8_t*)0x7fff001fefce = t463;
    *(uint8_t*)0x7fff001fefcd = t464;
    *(uint8_t*)0x7fff001fefcc = t465;
    *(uint8_t*)0x7fff001fefcb = t466;
    *(uint8_t*)0x7fff001fefca = t467;
    *(uint8_t*)0x7fff001fefc9 = t468;
    *(uint64_t*)0x7fff001fefc8 = v8885;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t469;
    *(uint8_t*)0x7fff001fefc6 = t470;
    *(uint8_t*)0x7fff001fefc5 = t471;
    *(uint8_t*)0x7fff001fefc4 = t472;
    *(uint8_t*)0x7fff001fefc3 = t473;
    *(uint8_t*)0x7fff001fefc2 = t474;
    *(uint8_t*)0x7fff001fefc1 = t475;
    *(uint64_t*)0x7fff001fefc0 = v8941;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t476;
    *(uint8_t*)0x7fff001fefbe = t477;
    *(uint8_t*)0x7fff001fefbd = t478;
    *(uint8_t*)0x7fff001fefbc = t479;
    *(uint8_t*)0x7fff001fefbb = t480;
    *(uint8_t*)0x7fff001fefba = t481;
    *(uint8_t*)0x7fff001fefb9 = t482;
    *(uint64_t*)0x7fff001fefb8 = v8919;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9073;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v9073;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v9067;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9172;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t490;
    *(uint8_t*)0x7fff001fef86 = t491;
    *(uint8_t*)0x7fff001fef85 = t492;
    *(uint8_t*)0x7fff001fef84 = t493;
    *(uint8_t*)0x7fff001fef83 = t494;
    *(uint8_t*)0x7fff001fef82 = t495;
    *(uint8_t*)0x7fff001fef81 = t496;
    *(uint64_t*)0x7fff001fef80 = v9069;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9191;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t499;
    *(uint8_t*)0x7fff001fefa6 = t500;
    *(uint8_t*)0x7fff001fefa5 = t501;
    *(uint8_t*)0x7fff001fefa4 = t502;
    *(uint8_t*)0x7fff001fefa3 = t503;
    *(uint8_t*)0x7fff001fefa2 = t504;
    *(uint8_t*)0x7fff001fefa1 = t505;
    *(uint64_t*)0x7fff001fefa0 = v8913;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;
```
