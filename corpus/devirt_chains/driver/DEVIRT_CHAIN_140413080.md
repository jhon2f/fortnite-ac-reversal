# Devirtualized pseudocode — chain driver_140413080

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413080` |
| seed | `0x5965f1250795bddb` |
| insns_emulated | `3850` |
| expected_insns | `1597` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bbeb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1513 |
| raw mem_writes | 5821 |
| stmts after lifting | 3106 |
| constant-only writes before fold | 1828 |
| constant-only writes after fold  | 1828 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 1137 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.92 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bbeb6
```

## CSE common sub-expressions

```
    t1 = (v4170 - v4172)
    t2 = concat(v3190, v3191, v3192, v3193, v3194, v3195, v3741, v3742)
    t3 = (v4315 - v4307)
    t4 = (v4346 - v4307)
    t5 = (v4348 - v4325)
    t6 = (v4364 + v4356)
    t7 = (v4325 + v4307)
    t8 = (v6247 ^ v6243)
    t9 = (v6249 * v6243)
   t10 = (v6260 >> 0x3c)
   t11 = (v6269 >> 0x20)
   t12 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t13 = (v6278 ^ v6256)
   t14 = (v6294 ^ v6292)
   t15 = (v6296 * v6292)
   t16 = (v6307 >> 0x3c)
   t17 = (v6316 >> 0x20)
   t18 = (v6318 >> (zext<64>(extract<7:0>(v6309)) & 0x3f))
   t19 = (v6285 * v6243)
   t20 = (v6325 ^ v6303)
   t21 = (v6336 * v6292)
   t22 = (v6343 ^ v6332)
   t23 = concat(0x0, ((v6429 == 1) ? 0x1 : 0x0))
   t24 = (v6435 ^ v6433)
   t25 = (v6437 * v6433)
   t26 = (v6448 >> 0x3c)
   t27 = (v6457 >> 0x20)
   t28 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
   t29 = (v6466 ^ v6444)
   t30 = (v6473 * v6433)
   t31 = zext<?>(v6484)
   t32 = (v6480 ^ v6332)
   t33 = concat(0x0, ((v6514 == 1) ? 0x1 : 0x0))
   t34 = (v6520 ^ v6518)
   t35 = (v6522 * v6518)
   t36 = (v6533 >> 0x3c)
   t37 = (v6542 >> 0x20)
   t38 = (v6544 >> (zext<64>(extract<7:0>(v6535)) & 0x3f))
   t39 = (v6551 ^ v6529)
   t40 = (v6558 * v6518)
   t41 = (v6565 ^ v6332)
   t42 = concat(0x0, ((v6584 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v6590)
   t44 = zext<?>(v6598)
   t45 = (v6245 ^ v6619)
   t46 = (v6621 * v6619)
   t47 = (v6632 >> 0x3c)
   t48 = (v6641 >> 0x20)
   t49 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
   t50 = (v6650 ^ v6628)
   t51 = (v6657 * v6619)
   t52 = (v6664 ^ v6332)
   t53 = (v6688 - v6403)
   t54 = (v6704 + v6696)
   t55 = (v6706 * v6606)
   t56 = (v6828 - v6803)
   t57 = (v6844 + v6836)
   t58 = (v6403 + v6803)
   t59 = (v6871 + v6854)
   t60 = (v6887 - v6879)
   t61 = concat(extract<63:8>(v6529), 0x0)
   t62 = (v7339 - v6803)
   t63 = (v7347 - v6854)
   t64 = (v7355 - v7023)
   t65 = (v7371 + v7363)
   t66 = (v7381 + v6858)
   t67 = (v7389 + v6854)
   t68 = (v7397 + v7023)
   t69 = (v7413 + v7405)
   t70 = (v7485 * v7487)
   t71 = (v7648 | v6599)
   t72 = (v7598 * v7650)
   t73 = -(v7657)
   t74 = (v7632 - v7657)
   t75 = (v7669 - v7687)
   t76 = (v7677 + v7687)
   t77 = (v7901 | v7650)
   t78 = (v7924 * v7855)
   t79 = (v7959 - v7953)
   t80 = (v7855 - v7953)
   t81 = (v7983 + v7991)
   t82 = (v7975 - v7991)
   t83 = (v7922 * v8038)
   t84 = zext<?>(v8075)
   t85 = zext<?>(v8083)
   t86 = zext<?>(v8098)
   t87 = zext<?>(v8103)
   t88 = zext<?>(v8111)
   t89 = (v8126 >> 0x1d)
   t90 = zext<?>(v8137)
   t91 = zext<?>(v8140)
   t92 = zext<?>(v8159)
   t93 = zext<?>(v8162)
   t94 = concat(0x0, (((~(v8196) & ~(v8200)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v8214)
   t96 = zext<?>(v8230)
   t97 = zext<?>(v8239)
   t98 = (v8231 << 0x1d)
   t99 = (v8128 >> 0x3a)
  t100 = concat(0x0, extract<7:0>(v8270))
  t101 = concat(extract<63:8>(v8141), 0x0)
  t102 = concat(extract<63:8>(v8215), (((~(v8329) & ~(v8333)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v8337)
  t104 = zext<?>(v8346)
  t105 = concat(extract<63:8>(v8347), ((v8360 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, ((((~(v8196) & ~(v8200)) == 1) ? 0x1 : 0x0) & ((v8360 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, (((((~(v8196) & ~(v8200)) == 1) ? 0x1 : 0x0) & ((v8360 == 1) ? 0x1 : 0x0)) | (((~(v8329) & ~(v8333)) == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, ((((((~(v8196) & ~(v8200)) == 1) ? 0x1 : 0x0) & ((v8360 == 1) ? 0x1 : 0x0)) | (((~(v8329) & ~(v8333)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8270)))
  t109 = concat(0x0, (extract<7:0>(v8270) - ((((((~(v8196) & ~(v8200)) == 1) ? 0x1 : 0x0) & ((v8360 == 1) ? 0x1 : 0x0)) | (((~(v8329) & ~(v8333)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8270))))
  t110 = (v8254 & v8410)
  t111 = zext<?>(v8420)
  t112 = (v8421 << 0x3a)
  t113 = (v8412 | v8423)
  t114 = (v8473 - v8430)
  t115 = (v8499 & v8497)
  t116 = (v8463 & v8497)
  t117 = (v8439 >> 0x25)
  t118 = zext<?>(v8531)
  t119 = zext<?>(v8547)
  t120 = zext<?>(v8571)
  t121 = (v8572 << 0x25)
  t122 = -(v8489)
  t123 = (v8587 + v8580)
  t124 = (v8615 - v8607)
  t125 = zext<?>(v8642)
  t126 = zext<?>(v8650)
  t127 = (v8665 * v7650)
  t128 = (v8603 + v8489)
  t129 = (v8682 + v8667)
  t130 = zext<?>(v8703)
  t131 = zext<?>(v8708)
  t132 = zext<?>(v8716)
  t133 = (v8731 >> 0x1a)
  t134 = zext<?>(v8742)
  t135 = zext<?>(v8745)
  t136 = zext<?>(v8764)
  t137 = zext<?>(v8767)
  t138 = concat(0x0, (((~(v8801) & ~(v8805)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v8827)
  t140 = (v8828 << 0x1a)
  t141 = zext<?>(v8854)
  t142 = zext<?>(v8862)
  t143 = (v8733 >> 0x34)
  t144 = zext<?>(v8888)
  t145 = concat(0x0, (((~(v8960) & ~(v8964)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v8968)
  t147 = zext<?>(v8977)
  t148 = concat(0x0, ((v8998 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v9002)
  t150 = zext<?>(v9010)
  t151 = zext<?>(v9018)
  t152 = zext<?>(v9027)
  t153 = zext<?>(v9044)
  t154 = (v8845 & v9053)
  t155 = (v9055 - v8489)
  t156 = (v9045 << 0x34)
  t157 = (v9062 + v9070)
  t158 = (v9077 - v8603)
  t159 = (v9085 - v9093)
  t160 = (v9103 - v9093)
  t161 = (v9117 + v9113)
  t162 = (v9105 - v9113)
  t163 = (v10117 | v10115)
  t164 = (v10126 - v10091)
  t165 = (v10136 * v10119)
  t166 = (v10166 - v10144)
  t167 = (v10182 - v10144)
  t168 = (v10190 + v10144)
  t169 = (v10206 - v10224)
  t170 = (v10214 + v10224)
  t171 = (v10433 - v10417)
  t172 = (v10581 * v10573)
  t173 = -(v10583)
  t174 = (v10573 - v10583)
  t175 = (v10597 + v10621)
  t176 = (v10613 - v10621)
  t177 = (v10668 - v10666)
  t178 = (v10678 + v10670)
  t179 = (v10680 * v10688)
  t180 = (v10690 + v10666)
  t181 = (v10702 - v10694)
  t182 = (v10712 + v10704)
  t183 = (v10728 - v10694)
  t184 = (v10730 - v10724)
  t185 = (v10748 + v10746)
  t186 = (v10694 + v2792)
  t187 = (v10758 + v10724)
  t188 = (v10774 + v10766)
  t189 = (v10865 * v10688)
  t190 = (v10855 - v10873)
  t191 = (v10885 + v10877)
  t192 = (v10877 - v10895)
  t193 = (v10907 + v10899)
  t194 = (v10899 - v10917)
  t195 = (v10929 + v10921)
  t196 = (v10959 + v10873)
  t197 = (v10967 + v10895)
  t198 = (v10975 + v10917)
  t199 = (v10991 + v7438)
  t200 = (v11007 + v10999)
  t201 = (v11185 * v11183)
  t202 = (v11191 >> 0x20)
  t203 = (v11200 >> 0x3c)
  t204 = (v11193 >> (zext<64>(extract<7:0>(v11202)) & 0x3f))
  t205 = (v11209 ^ v11187)
  t206 = (v11218 * v11183)
  t207 = (v11225 ^ v11179)
  t208 = (v11181 << 0x30)
  t209 = (v11236 | v11075)
  t210 = (v11250 * v11229)
  t211 = -(v11252)
  t212 = (v11268 * v11229)
  t213 = (v11274 ^ v11179)
  t214 = (v11276 ^ v11270)
  t215 = (v11290 * v11229)
  t216 = (v11296 - v11292)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2805)
  t302 = extract<55:48>(v2805)
  t303 = extract<47:40>(v2805)
  t304 = extract<39:32>(v2805)
  t305 = extract<31:24>(v2805)
  t306 = extract<23:16>(v2805)
  t307 = extract<15:8>(v2805)
  t308 = extract<63:56>(v2990)
  t309 = extract<55:48>(v2990)
  t310 = extract<47:40>(v2990)
  t311 = extract<39:32>(v2990)
  t312 = extract<31:24>(v2990)
  t313 = extract<23:16>(v2990)
  t314 = extract<15:8>(v2990)
  t315 = extract<63:56>(v3005)
  t316 = extract<55:48>(v3005)
  t317 = extract<47:40>(v3005)
  t318 = extract<39:32>(v3005)
  t319 = extract<31:24>(v3005)
  t320 = extract<23:16>(v3005)
  t321 = extract<15:8>(v3005)
  t322 = extract<63:56>(v3018)
  t323 = extract<55:48>(v3018)
  t324 = extract<47:40>(v3018)
  t325 = extract<39:32>(v3018)
  t326 = extract<31:24>(v3018)
  t327 = extract<23:16>(v3018)
  t328 = extract<15:8>(v3018)
  t329 = extract<63:56>(v3044)
  t330 = extract<55:48>(v3044)
  t331 = extract<47:40>(v3044)
  t332 = extract<39:32>(v3044)
  t333 = extract<31:24>(v3044)
  t334 = extract<23:16>(v3044)
  t335 = extract<15:8>(v3044)
  t336 = extract<63:56>(v3070)
  t337 = extract<55:48>(v3070)
  t338 = extract<47:40>(v3070)
  t339 = extract<39:32>(v3070)
  t340 = extract<31:24>(v3070)
  t341 = extract<23:16>(v3070)
  t342 = extract<15:8>(v3070)
  t343 = extract<63:56>(v3083)
  t344 = extract<55:48>(v3083)
  t345 = extract<47:40>(v3083)
  t346 = extract<39:32>(v3083)
  t347 = extract<31:24>(v3083)
  t348 = extract<23:16>(v3083)
  t349 = extract<15:8>(v3083)
  t350 = extract<63:56>(v3096)
  t351 = extract<55:48>(v3096)
  t352 = extract<47:40>(v3096)
  t353 = extract<39:32>(v3096)
  t354 = extract<31:24>(v3096)
  t355 = extract<23:16>(v3096)
  t356 = extract<15:8>(v3096)
  t357 = extract<63:56>(v3122)
  t358 = extract<55:48>(v3122)
  t359 = extract<47:40>(v3122)
  t360 = extract<39:32>(v3122)
  t361 = extract<31:24>(v3122)
  t362 = extract<23:16>(v3122)
  t363 = extract<15:8>(v3122)
  t364 = extract<63:56>(v3135)
  t365 = extract<55:48>(v3135)
  t366 = extract<47:40>(v3135)
  t367 = extract<39:32>(v3135)
  t368 = extract<31:24>(v3135)
  t369 = extract<23:16>(v3135)
  t370 = extract<15:8>(v3135)
  t371 = extract<63:56>(v3174)
  t372 = extract<55:48>(v3174)
  t373 = extract<47:40>(v3174)
  t374 = extract<39:32>(v3174)
  t375 = extract<31:24>(v3174)
  t376 = extract<23:16>(v3174)
  t377 = extract<15:8>(v3174)
  t378 = (v6407 - v6414)
  t379 = (extract<31:0>(v6431) & 0x1)
  t380 = (v6492 - v6499)
  t381 = (v6569 - v6576)
  t382 = (extract<31:0>(v6588) & extract<31:0>(v6516))
  t383 = (v6590 & v6484)
  t384 = extract<63:56>(v6599)
  t385 = extract<55:48>(v6599)
  t386 = extract<47:40>(v6599)
  t387 = extract<39:32>(v6599)
  t388 = extract<31:24>(v6598)
  t389 = extract<23:16>(v6598)
  t390 = extract<15:8>(v6598)
  t391 = extract<63:56>(v6668)
  t392 = extract<55:48>(v6668)
  t393 = extract<47:40>(v6668)
  t394 = extract<39:32>(v6668)
  t395 = extract<31:24>(v6668)
  t396 = extract<23:16>(v6668)
  t397 = extract<15:8>(v6668)
  t398 = extract<63:56>(v6858)
  t399 = extract<55:48>(v6858)
  t400 = extract<47:40>(v6858)
  t401 = extract<39:32>(v6858)
  t402 = extract<31:24>(v6858)
  t403 = extract<23:16>(v6858)
  t404 = extract<15:8>(v6858)
  t405 = extract<63:56>(v7438)
  t406 = extract<55:48>(v7438)
  t407 = extract<47:40>(v7438)
  t408 = extract<39:32>(v7438)
  t409 = extract<31:24>(v7438)
  t410 = extract<23:16>(v7438)
  t411 = extract<15:8>(v7438)
  t412 = extract<63:56>(v7711)
  t413 = extract<55:48>(v7711)
  t414 = extract<47:40>(v7711)
  t415 = extract<39:32>(v7711)
  t416 = extract<31:24>(v7711)
  t417 = extract<23:16>(v7711)
  t418 = extract<15:8>(v7711)
  t419 = extract<63:56>(v7650)
  t420 = extract<55:48>(v7650)
  t421 = extract<47:40>(v7650)
  t422 = extract<39:32>(v7650)
  t423 = extract<31:24>(v7650)
  t424 = extract<23:16>(v7650)
  t425 = extract<15:8>(v7650)
  t426 = extract<63:56>(v7924)
  t427 = extract<55:48>(v7924)
  t428 = extract<47:40>(v7924)
  t429 = extract<39:32>(v7924)
  t430 = extract<31:24>(v7924)
  t431 = extract<23:16>(v7924)
  t432 = extract<15:8>(v7924)
  t433 = extract<63:56>(v8015)
  t434 = extract<55:48>(v8015)
  t435 = extract<47:40>(v8015)
  t436 = extract<39:32>(v8015)
  t437 = extract<31:24>(v8015)
  t438 = extract<23:16>(v8015)
  t439 = extract<15:8>(v8015)
  t440 = extract<63:56>(v8050)
  t441 = extract<55:48>(v8050)
  t442 = extract<47:40>(v8050)
  t443 = extract<39:32>(v8050)
  t444 = extract<31:24>(v8050)
  t445 = extract<23:16>(v8050)
  t446 = extract<15:8>(v8050)
  t447 = extract<31:0>(v8073)
  t448 = (v8098 & 0x1fffffff)
  t449 = (v8083 & 0x1fffffff)
  t450 = extract<31:0>(v8130)
  t451 = (v8137 & 0x1fffffff)
  t452 = -(v8111)
  t453 = (v8159 & 0x1fffffff)
  t454 = -(extract<31:0>(v8202))
  t455 = (0x1fffffff & v8230)
  t456 = (v8239 - v8214)
  t457 = (v8162 + extract<31:0>(v8202))
  t458 = -(v8337)
  t459 = (v8346 & 0x1fffffff)
  t460 = (extract<7:0>(v8270) - ((((((~(v8196) & ~(v8200)) == 1) ? 0x1 : 0x0) & ((v8360 == 1) ? 0x1 : 0x0)) | (((~(v8329) & ~(v8333)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8270)))
  t461 = zext<?>(v8419)
  t462 = extract<31:0>(v8522)
  t463 = (v8508 - v8501)
  t464 = (extract<31:0>(v8522) + zext<?>(v8541))
  t465 = (v8547 - (v8531 + zext<?>(v8565)))
  t466 = extract<63:56>(v8617)
  t467 = extract<55:48>(v8617)
  t468 = extract<47:40>(v8617)
  t469 = extract<39:32>(v8617)
  t470 = extract<31:24>(v8617)
  t471 = extract<23:16>(v8617)
  t472 = extract<15:8>(v8617)
  t473 = extract<31:0>(v8640)
  t474 = extract<63:56>(v8667)
  t475 = extract<55:48>(v8667)
  t476 = extract<47:40>(v8667)
  t477 = extract<39:32>(v8667)
  t478 = extract<31:24>(v8667)
  t479 = extract<23:16>(v8667)
  t480 = extract<15:8>(v8667)
  t481 = extract<63:56>(v8684)
  t482 = extract<55:48>(v8684)
  t483 = extract<47:40>(v8684)
  t484 = extract<39:32>(v8684)
  t485 = extract<31:24>(v8684)
  t486 = extract<23:16>(v8684)
  t487 = extract<15:8>(v8684)
  t488 = (v8703 & 0x3ffffff)
  t489 = (v8650 & 0x3ffffff)
  t490 = extract<31:0>(v8735)
  t491 = (v8742 & 0x3ffffff)
  t492 = -(v8716)
  t493 = -(extract<31:0>(v8807))
  t494 = (v8764 & 0x3ffffff)
  t495 = (v8827 & 0x3ffffff)
  t496 = extract<31:0>(v8870)
  t497 = (v8862 - v8854)
  t498 = (v8767 + extract<31:0>(v8807))
  t499 = -(v8968)
  t500 = (v8977 & 0x3ffffff)
  t501 = (extract<31:0>(v9000) & extract<31:0>(v8807))
  t502 = (v9002 | extract<31:0>(v8966))
  t503 = (v9010 + v8888)
  t504 = (v9027 - v9018)
  t505 = extract<63:56>(v9139)
  t506 = extract<55:48>(v9139)
  t507 = extract<47:40>(v9139)
  t508 = extract<39:32>(v9139)
  t509 = extract<31:24>(v9139)
  t510 = extract<23:16>(v9139)
  t511 = extract<15:8>(v9139)
  t512 = extract<63:56>(v9628)
  t513 = extract<55:48>(v9628)
  t514 = extract<47:40>(v9628)
  t515 = extract<39:32>(v9628)
  t516 = extract<31:24>(v9628)
  t517 = extract<23:16>(v9628)
  t518 = extract<15:8>(v9628)
  t519 = extract<63:56>(v9641)
  t520 = extract<55:48>(v9641)
  t521 = extract<47:40>(v9641)
  t522 = extract<39:32>(v9641)
  t523 = extract<31:24>(v9641)
  t524 = extract<23:16>(v9641)
  t525 = extract<15:8>(v9641)
  t526 = extract<63:56>(v9680)
  t527 = extract<55:48>(v9680)
  t528 = extract<47:40>(v9680)
  t529 = extract<39:32>(v9680)
  t530 = extract<31:24>(v9680)
  t531 = extract<23:16>(v9680)
  t532 = extract<15:8>(v9680)
  t533 = extract<63:56>(v9894)
  t534 = extract<55:48>(v9894)
  t535 = extract<47:40>(v9894)
  t536 = extract<39:32>(v9894)
  t537 = extract<31:24>(v9894)
  t538 = extract<23:16>(v9894)
  t539 = extract<15:8>(v9894)
  t540 = extract<63:56>(v10028)
  t541 = extract<55:48>(v10028)
  t542 = extract<47:40>(v10028)
  t543 = extract<39:32>(v10028)
  t544 = extract<31:24>(v10028)
  t545 = extract<23:16>(v10028)
  t546 = extract<15:8>(v10028)
  t547 = extract<63:56>(v10250)
  t548 = extract<55:48>(v10250)
  t549 = extract<47:40>(v10250)
  t550 = extract<39:32>(v10250)
  t551 = extract<31:24>(v10250)
  t552 = extract<23:16>(v10250)
  t553 = extract<15:8>(v10250)
  t554 = extract<63:56>(v10647)
  t555 = extract<55:48>(v10647)
  t556 = extract<47:40>(v10647)
  t557 = extract<39:32>(v10647)
  t558 = extract<31:24>(v10647)
  t559 = extract<23:16>(v10647)
  t560 = extract<15:8>(v10647)
  t561 = extract<63:56>(v10788)
  t562 = extract<55:48>(v10788)
  t563 = extract<47:40>(v10788)
  t564 = extract<39:32>(v10788)
  t565 = extract<31:24>(v10788)
  t566 = extract<23:16>(v10788)
  t567 = extract<15:8>(v10788)
  t568 = extract<63:56>(v11057)
  t569 = extract<55:48>(v11057)
  t570 = extract<47:40>(v11057)
  t571 = extract<39:32>(v11057)
  t572 = extract<31:24>(v11057)
  t573 = extract<23:16>(v11057)
  t574 = extract<15:8>(v11057)
  t575 = extract<63:56>(v11065)
  t576 = extract<55:48>(v11065)
  t577 = extract<47:40>(v11065)
  t578 = extract<39:32>(v11065)
  t579 = extract<31:24>(v11065)
  t580 = extract<23:16>(v11065)
  t581 = extract<15:8>(v11065)
  t582 = extract<63:56>(v11097)
  t583 = extract<55:48>(v11097)
  t584 = extract<47:40>(v11097)
  t585 = extract<39:32>(v11097)
  t586 = extract<31:24>(v11097)
  t587 = extract<23:16>(v11097)
  t588 = extract<15:8>(v11097)
  t589 = extract<7:0>(v11243)
  t590 = (0x2 * extract<7:0>(v11243))
  t591 = (0x3 * extract<7:0>(v11243))
  t592 = (0x4 * extract<7:0>(v11243))
  t593 = (0x5 * extract<7:0>(v11243))
  t594 = (0x6 * extract<7:0>(v11243))
  t595 = (0x7 * extract<7:0>(v11243))
  t596 = (0x8 * extract<7:0>(v11243))
  t597 = (0x9 * extract<7:0>(v11243))
  t598 = (0xa * extract<7:0>(v11243))
  t599 = (0xb * extract<7:0>(v11243))
  t600 = (0xc * extract<7:0>(v11243))
  t601 = (0xd * extract<7:0>(v11243))
  t602 = (0xe * extract<7:0>(v11243))
  t603 = (0xf * extract<7:0>(v11243))
  t604 = (0x10 * extract<7:0>(v11243))
  t605 = (0x11 * extract<7:0>(v11243))
  t606 = (0x12 * extract<7:0>(v11243))
  t607 = (0x13 * extract<7:0>(v11243))
  t608 = (0x14 * extract<7:0>(v11243))
  t609 = (0x15 * extract<7:0>(v11243))
  t610 = (0x16 * extract<7:0>(v11243))
  t611 = (0x17 * extract<7:0>(v11243))
  t612 = (0x18 * extract<7:0>(v11243))
  t613 = (0x19 * extract<7:0>(v11243))
  t614 = (0x1a * extract<7:0>(v11243))
  t615 = (0x1b * extract<7:0>(v11243))
  t616 = (0x1c * extract<7:0>(v11243))
  t617 = (0x1d * extract<7:0>(v11243))
  t618 = (0x1e * extract<7:0>(v11243))
  t619 = (0x1f * extract<7:0>(v11243))
  t620 = (0x20 * extract<7:0>(v11243))
  t621 = (0x21 * extract<7:0>(v11243))
  t622 = (0x22 * extract<7:0>(v11243))
  t623 = (0x23 * extract<7:0>(v11243))
  t624 = (0x24 * extract<7:0>(v11243))
  t625 = (0x25 * extract<7:0>(v11243))
  t626 = (0x26 * extract<7:0>(v11243))
  t627 = (0x27 * extract<7:0>(v11243))
  t628 = (0x28 * extract<7:0>(v11243))
  t629 = (0x29 * extract<7:0>(v11243))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141badfd9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411ccfc9: mov rbp, rsp
    rbp = v2770;

    // 0x1411ccfd3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411ccfde: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411ccff6: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1411cd002: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1411cd044: mov rsi, rax
    rsi = v2888;

    // 0x1411cd047: mov rbx, rax
    rbx = v2888;

    // 0x1411cd051: mov rax, rsi
    rax = v2894;

    // 0x1411cd070: imul rsi, rdx
    rsi = v2925;

    // 0x1411cd074: mov r8, rdx
    r8 = v2886;

    // 0x1411cd088: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1411cd099: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1411cd0a5: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1411cd0b4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1411cd0c3: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1411cd0cf: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1411cd0de: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1411cd0ea: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1411cd0f9: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1411cd114: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1411cd123: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1411cd150: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1411cd172: mov rcx, rsi
    rcx = v3003;

    // 0x1411cd188: mov rdi, rsi
    rdi = v3003;

    // 0x1411cd18b: mov r12, rsi
    r12 = v3003;

    // 0x1411cd1a8: mov r9, rax
    r9 = v3286;

    // 0x1411cd1d7: or r14, rax
    r14 = v3346;

    // 0x1411cd1da: mov r9, rbx
    r9 = v2892;

    // 0x1411cd1e0: imul r9, r8
    r9 = v3362;

    // 0x1411cd201: mov rbx, rcx
    rbx = v3393;

    // 0x1411cd2c1: mov rax, qword ptr [rbp - 0x80]
    rax = v3003;

    // 0x1411cd2fc: or rax, rcx
    rax = v3830;

    // 0x1411cd309: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2886;

    // 0x1411cd30d: imul rcx, rbx
    rcx = v3846;

    // 0x1411cd31f: mov r12, r11
    r12 = v2844;

    // 0x1411cd348: mov r15, rcx
    r15 = v3904;

    // 0x1411cd34b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2894;

    // 0x1411cd36b: imul rax, rcx
    rax = v3920;

    // 0x1411cd36f: mov r13, qword ptr [rbp - 0x38]
    r13 = v2831;

    // 0x1411cd380: mov rsi, rdi
    rsi = v3860;

    // 0x1411cd38a: mov rcx, rsi
    rcx = v3964;

    // 0x1411cd391: mov r9, rsi
    r9 = v3964;

    // 0x1411cd3af: mov rdx, rdi
    rdx = v3860;

    // 0x1411cd3b9: mov rcx, rdx
    rcx = v4023;

    // 0x1411cd3c0: mov rsi, rdx
    rsi = v4023;

    // 0x1411cd3d4: mov r10, r9
    r10 = v4008;

    // 0x1411cd3ee: mov rdx, rdi
    rdx = v3860;

    // 0x1411cd3ff: mov rcx, rdx
    rcx = v4103;

    // 0x1411cd406: mov rsi, rdx
    rsi = v4103;

    // 0x1411cd432: mov r14, qword ptr [rbp - 0x40]
    r14 = v3070;

    // 0x1411cd436: sub rdx, r14
    rdx = t1;

    // 0x1411cd44b: mov r9, rdi
    r9 = v3860;

    // 0x1411cd455: mov rcx, r9
    rcx = v4209;

    // 0x1411cd45c: mov r11, r9
    r11 = v4209;

    // 0x1411cd487: mov rsi, qword ptr [rcx + r8]
    rsi = t2;

    // 0x1411cd4a4: add rdx, r14
    rdx = v4172;

    // 0x1411cd4a7: mov rax, rsi
    rax = v4268;

    // 0x1411cd4aa: sub rax, rdx
    rax = t3;

    // 0x1411cd4ad: imul rax, rbx
    rax = v4317;

    // 0x1411cd4c1: mov rcx, r10
    rcx = v4338;

    // 0x1411cd4c4: sub rcx, rdx
    rcx = t4;

    // 0x1411cd4c7: sub rcx, rax
    rcx = t5;

    // 0x1411cd4d4: add r8, rcx
    r8 = t6;

    // 0x1411cd4d7: add rax, rdx
    rax = t7;

    // 0x1411cd4de: imul r8, r15
    r8 = v4366;

    // 0x1411cd4f3: mov rdx, r13
    rdx = v3943;

    // 0x1411cd510: imul rcx, r15
    rcx = v4430;

    // 0x1411cd51e: mov rax, rdi
    rax = v4397;

    // 0x1411cd532: mov r9, rax
    r9 = v4479;

    // 0x1411cd539: or rdx, r9
    rdx = v4446;

    // 0x1411cd53c: mov r9, rdi
    r9 = v4397;

    // 0x1411cd53f: mov r15, rdi
    r15 = v4397;

    // 0x1411cd569: or rdx, r11
    rdx = v4554;

    // 0x1411cd58b: mov rcx, rdi
    rcx = v4590;

    // 0x1411cd5ab: mov rcx, rdi
    rcx = v4590;

    // 0x1411cd5c8: mov rsi, r15
    rsi = v4505;

    // 0x1411cd5cb: xor r15, r11
    r15 = v4647;

    // 0x1411cd5d2: mov rcx, r15
    rcx = v4658;

    // 0x1411cd5d9: mov rdx, r15
    rdx = v4658;

    // 0x1411cd5f0: mov rax, rsi
    rax = v4649;

    // 0x1411cd5f3: xor rax, r15
    rax = v4694;

    // 0x1411cd5fa: mov rcx, rax
    rcx = v4705;

    // 0x1411cd601: mov r13, rax
    r13 = v4705;

    // 0x1411cd608: shr r13, cl
    r13 = v4720;

    // 0x1411cd623: mov r11, rsi
    r11 = v4649;

    // 0x1411cd62a: xor r11, rax
    r11 = v4756;

    // 0x1411cd631: mov rcx, r11
    rcx = v4778;

    // 0x1411cd638: mov r15, r11
    r15 = v4778;

    // 0x1411cd675: or rax, rcx
    rax = v4809;

    // 0x1411cd686: xor rsi, rax
    rsi = v4874;

    // 0x1411cd68d: mov rcx, rsi
    rcx = v4883;

    // 0x1411cd694: mov r13, rsi
    r13 = v4883;

    // 0x1411cd6c0: mov rcx, rax
    rcx = v4944;

    // 0x1411cd6c3: add r8, r14
    r8 = v4581;

    // 0x1411cd6d6: imul rbx, rcx
    rbx = v4639;

    // 0x1411cd6da: mov r11, rcx
    r11 = v4951;

    // 0x1411cd6e0: mov r13, qword ptr [rbp - 0x30]
    r13 = v2886;

    // 0x1411cd6e4: imul rax, r13
    rax = v4985;

    // 0x1411cd6e8: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3031;

    // 0x1411cd708: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3906;

    // 0x1411cd70c: imul rcx, rsi
    rcx = v5027;

    // 0x1411cd724: mov rcx, rdi
    rcx = v4590;

    // 0x1411cd754: mov r8, qword ptr [rbp - 0x48]
    r8 = v4285;

    // 0x1411cd75c: add r9, rax
    r9 = v5070;

    // 0x1411cd76f: imul rdx, r11
    rdx = v5116;

    // 0x1411cd773: mov rbx, r11
    rbx = v4983;

    // 0x1411cd779: imul rax, r13
    rax = v5162;

    // 0x1411cd7a3: imul rdx, rsi
    rdx = v5201;

    // 0x1411cd7a7: mov r11, rsi
    r11 = v5043;

    // 0x1411cd7c5: mov r9, qword ptr [rbp - 0x38]
    r9 = v2831;

    // 0x1411cd7cc: mov rcx, r14
    rcx = v5263;

    // 0x1411cd7ec: mov rdx, r14
    rdx = v5263;

    // 0x1411cd803: add r10, rax
    r10 = v5252;

    // 0x1411cd816: imul rsi, rbx
    rsi = v5312;

    // 0x1411cd82e: mov rdx, r15
    rdx = v4999;

    // 0x1411cd83a: imul rax, r13
    rax = v5365;

    // 0x1411cd854: imul rcx, r11
    rcx = v5422;

    // 0x1411cd86f: mov rcx, r14
    rcx = v5263;

    // 0x1411cd8a3: mov r10, r8
    r10 = v5124;

    // 0x1411cd8a6: add rsi, rax
    rsi = v5471;

    // 0x1411cd8b9: imul rdx, rbx
    rdx = v5517;

    // 0x1411cd8c0: imul rax, r13
    rax = v5561;

    // 0x1411cd8ea: imul rdx, r11
    rdx = v5600;

    // 0x1411cd912: mov rbx, r12
    rbx = v3864;

    // 0x1411cd925: imul rsi, r13
    rsi = v5677;

    // 0x1411cd95c: mov r8, rcx
    r8 = v5742;

    // 0x1411cd969: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3860;

    // 0x1411cd977: mov rcx, rsi
    rcx = v5763;

    // 0x1411cd97e: mov rdi, rsi
    rdi = v5763;

    // 0x1411cd988: imul rdx, r11
    rdx = v5716;

    // 0x1411cd9a7: mov r12, qword ptr [rbp - 0x10]
    r12 = v4649;

    // 0x1411cd9ab: mov rsi, r12
    rsi = v5828;

    // 0x1411cd9ae: xor rsi, rax
    rsi = v5826;

    // 0x1411cd9b5: mov rcx, rsi
    rcx = v5839;

    // 0x1411cd9bc: mov rdx, rsi
    rdx = v5839;

    // 0x1411cd9ca: mov r11, rdi
    r11 = v5868;

    // 0x1411cd9e5: mov rdi, r12
    rdi = v5828;

    // 0x1411cd9e8: xor rdi, rsi
    rdi = v5899;

    // 0x1411cd9ef: mov rcx, rdi
    rcx = v5910;

    // 0x1411cd9f6: mov rax, rdi
    rax = v5910;

    // 0x1411cda21: mov rsi, r12
    rsi = v5828;

    // 0x1411cda24: xor rsi, rdx
    rsi = v5966;

    // 0x1411cda2b: mov rcx, rsi
    rcx = v5977;

    // 0x1411cda32: mov r8, rsi
    r8 = v5977;

    // 0x1411cda76: mov r8, r12
    r8 = v5828;

    // 0x1411cda79: xor r8, rdi
    r8 = v6063;

    // 0x1411cda80: mov rcx, r8
    rcx = v6074;

    // 0x1411cda87: mov r10, r8
    r10 = v6074;

    // 0x1411cdab2: mov r10, rcx
    r10 = v6135;

    // 0x1411cdac6: mov rdi, r12
    rdi = v5828;

    // 0x1411cdac9: xor rdi, rdx
    rdi = v6155;

    // 0x1411cdad0: mov rcx, rdi
    rcx = v6166;

    // 0x1411cdad7: mov r8, rdi
    r8 = v6166;

    // 0x1411cdaeb: sub r8, rsi
    r8 = v6206;

    // 0x1411cdaff: add rdi, rsi
    rdi = v6043;

    // 0x1411cdb0c: mov r9, qword ptr [rbp - 0x78]
    r9 = v3096;

    // 0x1411cdb10: mov rsi, r9
    rsi = v6245;

    // 0x1411cdb13: xor rsi, rdx
    rsi = t8;

    // 0x1411cdb16: imul rsi, rdx
    rsi = t9;

    // 0x1411cdb1a: mov rcx, rsi
    rcx = v6256;

    // 0x1411cdb1d: shr rcx, 0x3c
    rcx = t10;

    // 0x1411cdb21: mov rax, rsi
    rax = v6256;

    // 0x1411cdb24: shr rax, 0x20
    rax = t11;

    // 0x1411cdb28: shr rax, cl
    rax = t12;

    // 0x1411cdb2b: xor rax, rsi
    rax = t13;

    // 0x1411cdb38: mov r8, r9
    r8 = v6245;

    // 0x1411cdb3b: xor r8, rsi
    r8 = t14;

    // 0x1411cdb3e: imul r8, rsi
    r8 = t15;

    // 0x1411cdb42: mov rcx, r8
    rcx = v6303;

    // 0x1411cdb45: shr rcx, 0x3c
    rcx = t16;

    // 0x1411cdb49: mov r10, r8
    r10 = v6303;

    // 0x1411cdb4c: shr r10, 0x20
    r10 = t17;

    // 0x1411cdb50: shr r10, cl
    r10 = t18;

    // 0x1411cdb53: imul rax, rdx
    rax = t19;

    // 0x1411cdb57: xor r10, r8
    r10 = t20;

    // 0x1411cdb5a: imul r10, rsi
    r10 = t21;

    // 0x1411cdb5e: mov rdx, rbx
    rdx = v5665;

    // 0x1411cdb80: sub r14, rdi
    r14 = v6393;

    // 0x1411cdb83: imul r14, rcx
    r14 = v6395;

    // 0x1411cdb87: xor r10, rax
    r10 = t22;

    // 0x1411cdb99: sete dl
    rdx = t23;

    // 0x1411cdba6: mov r10, r9
    r10 = v6245;

    // 0x1411cdba9: xor r10, rsi
    r10 = t24;

    // 0x1411cdbac: imul r10, rsi
    r10 = t25;

    // 0x1411cdbb0: mov rcx, r10
    rcx = v6444;

    // 0x1411cdbb3: shr rcx, 0x3c
    rcx = t26;

    // 0x1411cdbb7: mov rbx, r10
    rbx = v6444;

    // 0x1411cdbba: shr rbx, 0x20
    rbx = t27;

    // 0x1411cdbbe: shr rbx, cl
    rbx = t28;

    // 0x1411cdbc1: xor rbx, r10
    rbx = t29;

    // 0x1411cdbc4: imul rbx, rsi
    rbx = t30;

    // 0x1411cdbc8: and edx, r13d
    rdx = t31;

    // 0x1411cdbcb: xor rbx, rax
    rbx = t32;

    // 0x1411cdbdd: sete sil
    rsi = t33;

    // 0x1411cdbeb: mov rbx, r9
    rbx = v6245;

    // 0x1411cdbee: xor rbx, r10
    rbx = t34;

    // 0x1411cdbf1: imul rbx, r10
    rbx = t35;

    // 0x1411cdbf5: mov rcx, rbx
    rcx = v6529;

    // 0x1411cdbf8: shr rcx, 0x3c
    rcx = t36;

    // 0x1411cdbfc: mov r15, rbx
    r15 = v6529;

    // 0x1411cdbff: shr r15, 0x20
    r15 = t37;

    // 0x1411cdc03: shr r15, cl
    r15 = t38;

    // 0x1411cdc06: xor r15, rbx
    r15 = t39;

    // 0x1411cdc09: imul r15, r10
    r15 = t40;

    // 0x1411cdc0d: xor r15, rax
    r15 = t41;

    // 0x1411cdc22: sete cl
    rcx = t42;

    // 0x1411cdc25: and ecx, esi
    rcx = t43;

    // 0x1411cdc27: and ecx, edx
    rcx = t44;

    // 0x1411cdc29: mov rsi, rcx
    rsi = v6599;

    // 0x1411cdc3d: xor r9, rdx
    r9 = t45;

    // 0x1411cdc40: imul r9, rdx
    r9 = t46;

    // 0x1411cdc44: mov rcx, r9
    rcx = v6628;

    // 0x1411cdc47: shr rcx, 0x3c
    rcx = t47;

    // 0x1411cdc4b: mov r8, r9
    r8 = v6628;

    // 0x1411cdc4e: shr r8, 0x20
    r8 = t48;

    // 0x1411cdc52: shr r8, cl
    r8 = t49;

    // 0x1411cdc55: xor r8, r9
    r8 = t50;

    // 0x1411cdc58: imul r8, rdx
    r8 = t51;

    // 0x1411cdc5c: xor r8, rax
    r8 = t52;

    // 0x1411cdc66: mov rax, r8
    rax = v6668;

    // 0x1411cdc69: sub rax, rdi
    rax = v6686;

    // 0x1411cdc6c: sub rax, r14
    rax = t53;

    // 0x1411cdc79: add r11, rax
    r11 = t54;

    // 0x1411cdc7c: mov r9, qword ptr [rbp - 0x40]
    r9 = v5160;

    // 0x1411cdc91: mov rdx, r12
    rdx = v5828;

    // 0x1411cdc94: xor rdx, rax
    rdx = v6734;

    // 0x1411cdc9b: mov rcx, rdx
    rcx = v6745;

    // 0x1411cdca2: mov r8, rdx
    r8 = v6745;

    // 0x1411cdcc1: imul r11, rsi
    r11 = t55;

    // 0x1411cdcc5: mov rax, r8
    rax = v6785;

    // 0x1411cdcc8: sub rax, rdi
    rax = v6807;

    // 0x1411cdcd5: sub rax, r11
    rax = t56;

    // 0x1411cdce2: add r8, rax
    r8 = t57;

    // 0x1411cdce5: imul r8, r9
    r8 = v6846;

    // 0x1411cdce9: lea rax, [r14 + r11]
    rax = t58;

    // 0x1411cdcf4: add rax, rdi
    rax = v6858;

    // 0x1411cdcf7: add rax, r8
    rax = t59;

    // 0x1411cdd04: sub r10, rax
    r10 = t60;

    // 0x1411cdd11: mov r15, r12
    r15 = v5828;

    // 0x1411cdd14: xor r15, r9
    r15 = v6897;

    // 0x1411cdd1b: mov rcx, r15
    rcx = v6908;

    // 0x1411cdd22: mov rsi, r15
    rsi = v6908;

    // 0x1411cdd36: mov rdx, r12
    rdx = v5828;

    // 0x1411cdd39: xor rdx, r13
    rdx = v6937;

    // 0x1411cdd40: mov rcx, rdx
    rcx = v6948;

    // 0x1411cdd47: mov rax, rdx
    rax = v6948;

    // 0x1411cdd5f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5665;

    // 0x1411cdd63: mov r15, qword ptr [rbp - 0x18]
    r15 = v3906;

    // 0x1411cdd71: imul r10, rcx
    r10 = v6889;

    // 0x1411cdd85: sete bl
    rbx = t61;

    // 0x1411cdd95: mov rdx, r12
    rdx = v5828;

    // 0x1411cdd98: xor rdx, rax
    rdx = v7050;

    // 0x1411cdd9f: mov rcx, rdx
    rcx = v7061;

    // 0x1411cdda6: mov r9, rdx
    r9 = v7061;

    // 0x1411cddd8: mov rdx, r12
    rdx = v5828;

    // 0x1411cdddb: mov r14, r12
    r14 = v5828;

    // 0x1411cddde: xor rdx, rax
    rdx = v7127;

    // 0x1411cdde5: mov rcx, rdx
    rcx = v7140;

    // 0x1411cddec: mov r9, rdx
    r9 = v7140;

    // 0x1411cddfd: and bl, r13b
    rbx = t61;

    // 0x1411cde00: and bl, r15b
    rbx = t61;

    // 0x1411cde20: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5049;

    // 0x1411cde32: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5231;

    // 0x1411cde48: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5450;

    // 0x1411cde65: mov r9, r14
    r9 = v7131;

    // 0x1411cde68: xor r9, rdx
    r9 = v7260;

    // 0x1411cde6f: mov rcx, r9
    rcx = v7271;

    // 0x1411cde76: mov r14, r9
    r14 = v7271;

    // 0x1411cde91: mov rcx, r14
    rcx = v7311;

    // 0x1411cde94: sub rcx, rdi
    rcx = v7329;

    // 0x1411cde9e: sub rcx, r11
    rcx = t62;

    // 0x1411cdea1: sub rcx, r8
    rcx = t63;

    // 0x1411cdea4: sub rcx, r10
    rcx = t64;

    // 0x1411cdeb1: add rdx, rcx
    rdx = t65;

    // 0x1411cdeb4: add rdi, qword ptr [rbp - 0x100]
    rdi = v2792;

    // 0x1411cdebb: add rdi, qword ptr [rbp - 0x98]
    rdi = t66;

    // 0x1411cdec2: add rdi, r8
    rdi = t67;

    // 0x1411cdec5: add rdi, r10
    rdi = t68;

    // 0x1411cded2: add rcx, rdi
    rcx = t69;

    // 0x1411cdedf: mov r9, rax
    r9 = v7425;

    // 0x1411cdee2: add rcx, rdx
    rcx = v7415;

    // 0x1411cdee9: mov r8, qword ptr [rbp - 0x50]
    r8 = v5665;

    // 0x1411cdef6: mov rax, r12
    rax = v7222;

    // 0x1411cdf06: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2805;

    // 0x1411cdf0d: imul rdx, rdi
    rdx = t70;

    // 0x1411cdf11: sub rdi, rax
    rdi = v7487;

    // 0x1411cdf14: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6135;

    // 0x1411cdf1b: or r11, qword ptr [rbp - 0x48]
    r11 = v4285;

    // 0x1411cdf1f: mov rsi, r11
    rsi = v7503;

    // 0x1411cdf2f: mov r10, r12
    r10 = v7222;

    // 0x1411cdf32: mov r14, r12
    r14 = v7222;

    // 0x1411cdf38: add rax, rsi
    rax = v7512;

    // 0x1411cdf3b: sub r10, rax
    r10 = v7537;

    // 0x1411cdf43: add rsi, r10
    rsi = v7560;

    // 0x1411cdf4f: mov r8, qword ptr [rbp - 0x30]
    r8 = v7228;

    // 0x1411cdf56: sub rdi, rsi
    rdi = v7493;

    // 0x1411cdf59: sub r8, rax
    r8 = v7591;

    // 0x1411cdf5c: mov rcx, r10
    rcx = v7560;

    // 0x1411cdf5f: sub r8, r10
    r8 = v7606;

    // 0x1411cdf62: sub rdx, rax
    rdx = v7489;

    // 0x1411cdf65: sub rdx, r10
    rdx = v7624;

    // 0x1411cdf68: add rcx, rax
    rcx = v7544;

    // 0x1411cdf6b: mov r12, qword ptr [rbp - 0x40]
    r12 = v6716;

    // 0x1411cdf6f: or r12, qword ptr [rbp - 0xe8]
    r12 = t71;

    // 0x1411cdf76: imul rdi, r12
    rdi = t72;

    // 0x1411cdf7a: sub r8, rdi
    r8 = t73;

    // 0x1411cdf7d: sub rdx, rdi
    rdx = t74;

    // 0x1411cdf80: add rcx, rdi
    rcx = v7657;

    // 0x1411cdf83: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7010;

    // 0x1411cdf87: imul r8, rbx
    r8 = v7661;

    // 0x1411cdf8b: sub rdx, r8
    rdx = t75;

    // 0x1411cdf8e: add rcx, r8
    rcx = t76;

    // 0x1411cdf95: add rcx, rdx
    rcx = v7699;

    // 0x1411cdfae: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2818;

    // 0x1411cdfb5: mov rcx, rsi
    rcx = v7753;

    // 0x1411cdfca: mov rax, rcx
    rax = v7757;

    // 0x1411cdfde: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2933;

    // 0x1411cdfed: add rdi, rdx
    rdi = v7777;

    // 0x1411cdff0: add rdi, r8
    rdi = v7783;

    // 0x1411cdff3: add rax, rsi
    rax = v7753;

    // 0x1411ce007: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2990;

    // 0x1411ce00e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7245;

    // 0x1411ce012: sub rcx, rsi
    rcx = v7851;

    // 0x1411ce027: mov rdx, rbx
    rdx = v7685;

    // 0x1411ce02e: or rdx, r9
    rdx = v7888;

    // 0x1411ce031: or rdx, r12
    rdx = t77;

    // 0x1411ce034: or rdx, rax
    rdx = v7908;

    // 0x1411ce037: mov r8, rdx
    r8 = v7915;

    // 0x1411ce03a: or rax, r12
    rax = v7650;

    // 0x1411ce04b: imul rax, rcx
    rax = t78;

    // 0x1411ce04f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3003;

    // 0x1411ce053: sub rdx, rsi
    rdx = v7957;

    // 0x1411ce056: sub rdx, rax
    rdx = t79;

    // 0x1411ce059: sub rcx, rax
    rcx = t80;

    // 0x1411ce05c: add rax, rsi
    rax = v7953;

    // 0x1411ce05f: imul rdx, rbx
    rdx = v7967;

    // 0x1411ce063: add rax, rdx
    rax = t81;

    // 0x1411ce066: sub rcx, rdx
    rcx = t82;

    // 0x1411ce06d: add rcx, rax
    rcx = v7995;

    // 0x1411ce077: mov rax, qword ptr [rbp - 0x148]
    rax = v3018;

    // 0x1411ce07e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4649;

    // 0x1411ce082: sub rax, rcx
    rax = v8034;

    // 0x1411ce085: imul r8, rax
    r8 = t83;

    // 0x1411ce089: add r8, rcx
    r8 = v8046;

    // 0x1411ce090: mov rcx, r14
    rcx = v7535;

    // 0x1411ce095: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3005;

    // 0x1411ce09c: or eax, edx
    rax = t84;

    // 0x1411ce09e: lea r13d, [r14 + rdx]
    r13 = t85;

    // 0x1411ce0a2: mov r15, r14
    r15 = v7535;

    // 0x1411ce0a5: mov r8d, r13d
    r8 = t85;

    // 0x1411ce0ab: mov eax, edx
    rax = t86;

    // 0x1411ce0b2: and eax, edi
    rax = t87;

    // 0x1411ce0b4: and r8d, edi
    r8 = t88;

    // 0x1411ce0ba: mov rcx, rdx
    rcx = v8073;

    // 0x1411ce0bd: mov rsi, rdx
    rsi = v8073;

    // 0x1411ce0c0: shr rcx, 0x1d
    rcx = t89;

    // 0x1411ce0c4: mov ebx, ecx
    rbx = t90;

    // 0x1411ce0c6: and ebx, edi
    rbx = t91;

    // 0x1411ce0ce: mov r9, r15
    r9 = v8086;

    // 0x1411ce0d5: lea r10d, [r9 + rcx]
    r10 = t92;

    // 0x1411ce0d9: or ecx, r9d
    rcx = t93;

    // 0x1411ce0e9: seta dil
    rdi = t94;

    // 0x1411ce0ed: add r10d, edx
    r10 = t92;

    // 0x1411ce0f0: mov eax, r10d
    rax = t92;

    // 0x1411ce0f3: and eax, r14d
    rax = t95;

    // 0x1411ce0f9: sub r10d, edi
    r10 = t96;

    // 0x1411ce0fc: and r14d, r10d
    r14 = t97;

    // 0x1411ce0ff: shl r10, 0x1d
    r10 = t98;

    // 0x1411ce103: or r13, r10
    r13 = v8247;

    // 0x1411ce106: mov r8, r15
    r8 = v8086;

    // 0x1411ce10d: shr rsi, 0x3a
    rsi = t99;

    // 0x1411ce114: or r10b, sil
    r10 = t100;

    // 0x1411ce119: seta bl
    rbx = t101;

    // 0x1411ce132: seta al
    rax = t102;

    // 0x1411ce135: add ecx, edi
    rcx = t103;

    // 0x1411ce137: neg ecx
    rcx = t104;

    // 0x1411ce13f: sete cl
    rcx = t105;

    // 0x1411ce142: add r8b, sil
    r8 = t100;

    // 0x1411ce145: add r8b, dl
    r8 = t100;

    // 0x1411ce148: and dil, cl
    rdi = t106;

    // 0x1411ce14b: or dil, al
    rdi = t107;

    // 0x1411ce14e: add dil, r10b
    rdi = t108;

    // 0x1411ce151: sub r8b, dil
    r8 = t109;

    // 0x1411ce15e: and r13, rax
    r13 = t110;

    // 0x1411ce161: movzx eax, r8b
    rax = t111;

    // 0x1411ce165: shl rax, 0x3a
    rax = t112;

    // 0x1411ce169: or r13, rax
    r13 = t113;

    // 0x1411ce16c: mov rax, r15
    rax = v8086;

    // 0x1411ce16f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3135;

    // 0x1411ce176: or rax, rsi
    rax = v8439;

    // 0x1411ce179: lea rcx, [r15 + rsi]
    rcx = v8439;

    // 0x1411ce17d: mov r8, r15
    r8 = v8086;

    // 0x1411ce187: mov rdx, rcx
    rdx = v8448;

    // 0x1411ce18d: mov rax, qword ptr [rbp - 0x58]
    rax = v3044;

    // 0x1411ce191: sub rax, r13
    rax = t114;

    // 0x1411ce198: mov r9, rax
    r9 = v8475;

    // 0x1411ce19b: add r13, r11
    r13 = v8430;

    // 0x1411ce1a8: mov rdi, rsi
    rdi = v8439;

    // 0x1411ce1ab: and rdi, rax
    rdi = t115;

    // 0x1411ce1ae: and rdx, rax
    rdx = t116;

    // 0x1411ce1b5: shr rsi, 0x25
    rsi = t117;

    // 0x1411ce1bc: or ebx, esi
    rbx = t118;

    // 0x1411ce1c1: adc r8d, esi
    r8 = t119;

    // 0x1411ce1ca: sbb r8d, ebx
    r8 = t120;

    // 0x1411ce1cd: shl r8, 0x25
    r8 = t121;

    // 0x1411ce1d1: sub rcx, r13
    rcx = t122;

    // 0x1411ce1d4: add rcx, r8
    rcx = t123;

    // 0x1411ce1d7: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8595;

    // 0x1411ce1dc: add r11, rcx
    r11 = v8603;

    // 0x1411ce1df: mov rsi, r9
    rsi = v8487;

    // 0x1411ce1e2: sub rsi, r11
    rsi = t124;

    // 0x1411ce1e9: mov rax, qword ptr [rbp - 0x30]
    rax = v7228;

    // 0x1411ce1ef: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3083;

    // 0x1411ce1f6: or edi, r9d
    rdi = t125;

    // 0x1411ce1f9: lea edx, [rax + r9]
    rdx = t126;

    // 0x1411ce1fd: mov r11, rax
    r11 = v8636;

    // 0x1411ce200: mov eax, edx
    rax = t126;

    // 0x1411ce204: mov rdi, rsi
    rdi = v8617;

    // 0x1411ce207: imul rdi, r12
    rdi = t127;

    // 0x1411ce212: lea rsi, [rcx + r13]
    rsi = t128;

    // 0x1411ce216: add rsi, rdi
    rsi = t129;

    // 0x1411ce21d: mov ebx, r9d
    rbx = t130;

    // 0x1411ce225: and ebx, esi
    rbx = t131;

    // 0x1411ce227: and eax, esi
    rax = t132;

    // 0x1411ce22b: mov r8, r9
    r8 = v8640;

    // 0x1411ce22e: mov rdi, r9
    rdi = v8640;

    // 0x1411ce231: shr r8, 0x1a
    r8 = t133;

    // 0x1411ce235: mov r14d, r8d
    r14 = t134;

    // 0x1411ce238: and r14d, esi
    r14 = t135;

    // 0x1411ce23b: mov r10, r11
    r10 = v8653;

    // 0x1411ce23e: mov r12, r11
    r12 = v8653;

    // 0x1411ce245: lea r9d, [r10 + r8]
    r9 = t136;

    // 0x1411ce249: or r8d, r10d
    r8 = t137;

    // 0x1411ce259: seta bl
    rbx = t138;

    // 0x1411ce25c: add r9d, r11d
    r9 = t136;

    // 0x1411ce25f: mov r15d, r9d
    r15 = t136;

    // 0x1411ce265: sub r9d, ebx
    r9 = t139;

    // 0x1411ce268: mov esi, r9d
    rsi = t139;

    // 0x1411ce26b: shl r9, 0x1a
    r9 = t140;

    // 0x1411ce26f: or rdx, r9
    rdx = v8838;

    // 0x1411ce277: and r15d, eax
    r15 = t141;

    // 0x1411ce27a: and esi, eax
    rsi = t142;

    // 0x1411ce27c: shr rdi, 0x34
    rdi = t143;

    // 0x1411ce280: mov r9, r12
    r9 = v8755;

    // 0x1411ce28a: or r12d, edi
    r12 = t144;

    // 0x1411ce2b1: seta al
    rax = t145;

    // 0x1411ce2b4: add r8d, ebx
    r8 = t146;

    // 0x1411ce2b7: neg r8d
    r8 = t147;

    // 0x1411ce2c3: sete sil
    rsi = t148;

    // 0x1411ce2c7: and esi, ebx
    rsi = t149;

    // 0x1411ce2c9: or esi, eax
    rsi = t150;

    // 0x1411ce2cb: add esi, r12d
    rsi = t151;

    // 0x1411ce2ce: add r9d, edi
    r9 = t152;

    // 0x1411ce2d1: add r9d, r14d
    r9 = t152;

    // 0x1411ce2d4: sub r9d, esi
    r9 = t153;

    // 0x1411ce2e1: and rdx, rax
    rdx = t154;

    // 0x1411ce2e4: sub rdx, r13
    rdx = t155;

    // 0x1411ce2e7: shl r9, 0x34
    r9 = t156;

    // 0x1411ce2eb: add rdx, r9
    rdx = t157;

    // 0x1411ce2ee: sub rdx, rcx
    rdx = t158;

    // 0x1411ce2f1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8667;

    // 0x1411ce2f8: sub rdx, rcx
    rdx = t159;

    // 0x1411ce2fb: mov rax, qword ptr [rbp - 0x58]
    rax = v8617;

    // 0x1411ce2ff: sub rax, rcx
    rax = t160;

    // 0x1411ce302: imul rdx, qword ptr [rbp - 0x38]
    rdx = v9095;

    // 0x1411ce307: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8684;

    // 0x1411ce30b: add rcx, rdx
    rcx = t161;

    // 0x1411ce30e: sub rax, rdx
    rax = t162;

    // 0x1411ce316: add rax, rcx
    rax = v9119;

    // 0x1411ce31d: mov rax, qword ptr [rbp - 0xf8]
    rax = v3401;

    // 0x1411ce34b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3860;

    // 0x1411ce352: mov rdi, rdx
    rdi = v9202;

    // 0x1411ce35c: mov rcx, rdi
    rcx = v9213;

    // 0x1411ce363: mov r8, rdi
    r8 = v9213;

    // 0x1411ce384: mov rcx, rdx
    rcx = v9262;

    // 0x1411ce38b: mov r8, rdx
    r8 = v9262;

    // 0x1411ce39d: mov rax, qword ptr [rbp - 0x50]
    rax = v5665;

    // 0x1411ce3a9: mov rdx, rax
    rdx = v9318;

    // 0x1411ce489: mov r10, qword ptr [rbp - 0x138]
    r10 = v5628;

    // 0x1411ce490: mov r13, qword ptr [rbp - 0x128]
    r13 = v5796;

    // 0x1411ce49b: mov r13, qword ptr [rbp - 0x168]
    r13 = v2673;

    // 0x1411ce4a2: mov r10, qword ptr [rbp - 0x70]
    r10 = v7438;

    // 0x1411ce4aa: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7711;

    // 0x1411ce4b5: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7813;

    // 0x1411ce4c0: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7832;

    // 0x1411ce4cb: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8015;

    // 0x1411ce524: mov r10, qword ptr [rbp - 0x160]
    r10 = v3722;

    // 0x1411ce550: mov rax, qword ptr [rbp - 0x80]
    rax = v8050;

    // 0x1411ce59f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9139;

    // 0x1411ce5c8: mov r9, qword ptr [rbp - 0x48]
    r9 = v4285;

    // 0x1411ce5d0: add rax, r10
    rax = v9843;

    // 0x1411ce5d3: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3401;

    // 0x1411ce5dd: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6135;

    // 0x1411ce5e8: mov r11, qword ptr [rbp - 0x20]
    r11 = v6375;

    // 0x1411ce5ec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7650;

    // 0x1411ce5f3: or rcx, r11
    rcx = t163;

    // 0x1411ce5f6: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4268;

    // 0x1411ce5fd: sub rdi, rax
    rdi = t164;

    // 0x1411ce600: sub rdi, rsi
    rdi = v10128;

    // 0x1411ce603: imul rdi, rcx
    rdi = t165;

    // 0x1411ce619: mov r8, qword ptr [rbp - 0x120]
    r8 = v8086;

    // 0x1411ce620: mov rdx, r8
    rdx = v10154;

    // 0x1411ce626: sub rdx, rsi
    rdx = v10158;

    // 0x1411ce62c: sub rcx, rsi
    rcx = v10174;

    // 0x1411ce62f: add rsi, rax
    rsi = v10091;

    // 0x1411ce632: sub rdx, rdi
    rdx = t166;

    // 0x1411ce635: sub rcx, rdi
    rcx = t167;

    // 0x1411ce638: add rsi, rdi
    rsi = t168;

    // 0x1411ce63b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7010;

    // 0x1411ce63f: imul rdx, rbx
    rdx = v10198;

    // 0x1411ce643: sub rcx, rdx
    rcx = t169;

    // 0x1411ce646: add rsi, rdx
    rsi = t170;

    // 0x1411ce649: mov r14, qword ptr [rbp - 0x68]
    r14 = v7436;

    // 0x1411ce651: add rsi, rcx
    rsi = v10236;

    // 0x1411ce665: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3109;

    // 0x1411ce674: add rax, rcx
    rax = v10271;

    // 0x1411ce689: mov rcx, r8
    rcx = v10154;

    // 0x1411ce68c: mov rdi, r8
    rdi = v10154;

    // 0x1411ce69d: mov rsi, rcx
    rsi = v10339;

    // 0x1411ce6a4: or rax, rsi
    rax = v10304;

    // 0x1411ce6cc: or rax, rsi
    rax = v10403;

    // 0x1411ce6d5: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3122;

    // 0x1411ce6dc: sub rdx, rax
    rdx = t171;

    // 0x1411ce6e5: or rcx, r14
    rcx = v10244;

    // 0x1411ce6ec: add rcx, rax
    rcx = v10417;

    // 0x1411ce6f6: mov r8, qword ptr [rbp - 0x188]
    r8 = v3148;

    // 0x1411ce6fd: mov rax, r8
    rax = v10482;

    // 0x1411ce700: mov r15, qword ptr [rbp - 0x18]
    r15 = v7746;

    // 0x1411ce723: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3161;

    // 0x1411ce732: add rsi, rdx
    rsi = v10501;

    // 0x1411ce735: add rsi, rcx
    rsi = v10494;

    // 0x1411ce738: add rax, r8
    rax = v10482;

    // 0x1411ce74c: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3174;

    // 0x1411ce753: mov rax, qword ptr [rbp - 0x30]
    rax = v7228;

    // 0x1411ce757: sub rcx, rax
    rcx = v10569;

    // 0x1411ce75a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7924;

    // 0x1411ce761: imul rsi, rcx
    rsi = t172;

    // 0x1411ce765: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7245;

    // 0x1411ce769: sub rdx, rax
    rdx = v10587;

    // 0x1411ce76c: add rax, rsi
    rax = v10583;

    // 0x1411ce76f: sub rdx, rsi
    rdx = t173;

    // 0x1411ce772: sub rcx, rsi
    rcx = t174;

    // 0x1411ce775: imul rdx, rbx
    rdx = v10605;

    // 0x1411ce779: mov r15, rbx
    r15 = v10222;

    // 0x1411ce77c: add rax, rdx
    rax = t175;

    // 0x1411ce77f: sub rcx, rdx
    rcx = t176;

    // 0x1411ce786: add rcx, rax
    rcx = v10627;

    // 0x1411ce790: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5868;

    // 0x1411ce797: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6668;

    // 0x1411ce79e: sub rdx, rcx
    rdx = t177;

    // 0x1411ce7ab: add rax, rdx
    rax = t178;

    // 0x1411ce7ae: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6599;

    // 0x1411ce7b5: imul rax, r8
    rax = t179;

    // 0x1411ce7b9: add rax, rcx
    rax = t180;

    // 0x1411ce7bc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6785;

    // 0x1411ce7c3: sub rdx, rax
    rdx = t181;

    // 0x1411ce7d0: add rcx, rdx
    rcx = t182;

    // 0x1411ce7d3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6716;

    // 0x1411ce7d7: imul rcx, rbx
    rcx = v10714;

    // 0x1411ce7db: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7311;

    // 0x1411ce7e2: sub rdx, rax
    rdx = t183;

    // 0x1411ce7e5: sub rdx, rcx
    rdx = t184;

    // 0x1411ce7e8: mov rsi, rdx
    rsi = v10738;

    // 0x1411ce7f5: add rdx, rsi
    rdx = t185;

    // 0x1411ce7f8: add rax, qword ptr [rbp - 0x100]
    rax = t186;

    // 0x1411ce7ff: add rax, rcx
    rax = t187;

    // 0x1411ce80c: add rcx, rax
    rcx = t188;

    // 0x1411ce813: add rcx, rdx
    rcx = v10776;

    // 0x1411ce843: add rcx, rdx
    rcx = v10819;

    // 0x1411ce84a: sub rdx, rcx
    rdx = v10815;

    // 0x1411ce857: add rsi, rdx
    rsi = v10841;

    // 0x1411ce85a: imul rsi, r11
    rsi = v10843;

    // 0x1411ce86e: imul rdi, r8
    rdi = t189;

    // 0x1411ce872: sub rdx, rdi
    rdx = t190;

    // 0x1411ce87f: add r8, rdx
    r8 = t191;

    // 0x1411ce882: imul r8, rbx
    r8 = v10887;

    // 0x1411ce886: sub rdx, r8
    rdx = t192;

    // 0x1411ce893: add r9, rdx
    r9 = t193;

    // 0x1411ce896: imul r9, r15
    r9 = v10909;

    // 0x1411ce89a: sub rdx, r9
    rdx = t194;

    // 0x1411ce8a7: add r10, rdx
    r10 = t195;

    // 0x1411ce8ae: add rax, qword ptr [rbp - 0xe0]
    rax = v3031;

    // 0x1411ce8b5: add rax, rcx
    rax = v10943;

    // 0x1411ce8bb: add rax, rdi
    rax = t196;

    // 0x1411ce8be: add rax, r8
    rax = t197;

    // 0x1411ce8c1: add rax, r9
    rax = t198;

    // 0x1411ce8c4: add rax, r10
    rax = v10983;

    // 0x1411ce8c7: add rax, qword ptr [rbp - 0x70]
    rax = t199;

    // 0x1411ce8d5: add rcx, rax
    rcx = t200;

    // 0x1411ce8d8: mov r12, r13
    r12 = v9626;

    // 0x1411ce8e2: pop rbp
    rbp = v2057;

    // 0x140489948: mov rsp, r12
    rsp = v11017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9641;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9680;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9894;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10028;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10250;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10281;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10463;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10647;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11051;

    // 0x14014ff7b: mov rax, rcx
    rax = v11045;

    // 0x14014ff88: mov r10, rsi
    r10 = v11179;

    // 0x14014ff8b: imul r10, r8
    r10 = t201;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11187;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t202;

    // 0x14014ff96: mov rcx, r10
    rcx = v11187;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t203;

    // 0x14014ff9d: shr rbx, cl
    rbx = t204;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11101;

    // 0x14014ffa3: xor rbx, r10
    rbx = t205;

    // 0x14014ffa6: imul rbx, r8
    rbx = t206;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t207;

    // 0x14014ffad: shl rax, 0x30
    rax = t208;

    // 0x14014ffb1: or rax, r9
    rax = t209;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t210;

    // 0x14014ffc9: neg rcx
    rcx = t211;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t212;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t213;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t214;

    // 0x14014fff8: imul rdx, rbx
    rdx = t215;

    // 0x140150003: sub r9, rdx
    r9 = t216;

    // 0x140150006: mov rdx, rax
    rdx = v11243;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x140413097: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141badfea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141badffb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411ccfc8: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411ccfd7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x24;
    *(uint8_t*)0x7fff001fed36 = 0xee;
    *(uint8_t*)0x7fff001fed35 = 0xd0;
    *(uint8_t*)0x7fff001fed34 = 0xd0;
    *(uint8_t*)0x7fff001fed33 = 0x7a;
    *(uint8_t*)0x7fff001fed32 = 0x57;
    *(uint8_t*)0x7fff001fed31 = 0x5b;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1411ccfe3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t301;
    *(uint8_t*)0x7fff001fed86 = t302;
    *(uint8_t*)0x7fff001fed85 = t303;
    *(uint8_t*)0x7fff001fed84 = t304;
    *(uint8_t*)0x7fff001fed83 = t305;
    *(uint8_t*)0x7fff001fed82 = t306;
    *(uint8_t*)0x7fff001fed81 = t307;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1411ccfef: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x1411ccffe: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x1411cd021: cmp r11, rax
    *(bytes<0>*)<sym> = 0x521bca995384f0ff;

    // 0x1411cd037: cmp r11, rax
    *(bytes<0>*)<sym> = 0x521bca995384f100;

    // 0x1411cd04d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2894;

    // 0x1411cd069: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2933;

    // 0x1411cd077: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2886;

    // 0x1411cd081: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1411cd08d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t308;
    *(uint8_t*)0x7fff001fed5e = t309;
    *(uint8_t*)0x7fff001fed5d = t310;
    *(uint8_t*)0x7fff001fed5c = t311;
    *(uint8_t*)0x7fff001fed5b = t312;
    *(uint8_t*)0x7fff001fed5a = t313;
    *(uint8_t*)0x7fff001fed59 = t314;
    *(uint64_t*)0x7fff001fed58 = v2990;

    // 0x1411cd09e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t315;
    *(uint8_t*)0x7fff001fece6 = t316;
    *(uint8_t*)0x7fff001fece5 = t317;
    *(uint8_t*)0x7fff001fece4 = t318;
    *(uint8_t*)0x7fff001fece3 = t319;
    *(uint8_t*)0x7fff001fece2 = t320;
    *(uint8_t*)0x7fff001fece1 = t321;
    *(uint64_t*)0x7fff001fece0 = v3005;

    // 0x1411cd0ad: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t322;
    *(uint8_t*)0x7fff001fecee = t323;
    *(uint8_t*)0x7fff001feced = t324;
    *(uint8_t*)0x7fff001fecec = t325;
    *(uint8_t*)0x7fff001feceb = t326;
    *(uint8_t*)0x7fff001fecea = t327;
    *(uint8_t*)0x7fff001fece9 = t328;
    *(uint64_t*)0x7fff001fece8 = v3018;

    // 0x1411cd0bc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3031;

    // 0x1411cd0cb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t329;
    *(uint8_t*)0x7fff001fedde = t330;
    *(uint8_t*)0x7fff001feddd = t331;
    *(uint8_t*)0x7fff001feddc = t332;
    *(uint8_t*)0x7fff001feddb = t333;
    *(uint8_t*)0x7fff001fedda = t334;
    *(uint8_t*)0x7fff001fedd9 = t335;
    *(uint64_t*)0x7fff001fedd8 = v3044;

    // 0x1411cd0d7: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3057;

    // 0x1411cd0e6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t336;
    *(uint8_t*)0x7fff001fedf6 = t337;
    *(uint8_t*)0x7fff001fedf5 = t338;
    *(uint8_t*)0x7fff001fedf4 = t339;
    *(uint8_t*)0x7fff001fedf3 = t340;
    *(uint8_t*)0x7fff001fedf2 = t341;
    *(uint8_t*)0x7fff001fedf1 = t342;
    *(uint64_t*)0x7fff001fedf0 = v3070;

    // 0x1411cd0f2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t343;
    *(uint8_t*)0x7fff001fed66 = t344;
    *(uint8_t*)0x7fff001fed65 = t345;
    *(uint8_t*)0x7fff001fed64 = t346;
    *(uint8_t*)0x7fff001fed63 = t347;
    *(uint8_t*)0x7fff001fed62 = t348;
    *(uint8_t*)0x7fff001fed61 = t349;
    *(uint64_t*)0x7fff001fed60 = v3083;

    // 0x1411cd101: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t350;
    *(uint8_t*)0x7fff001fedbe = t351;
    *(uint8_t*)0x7fff001fedbd = t352;
    *(uint8_t*)0x7fff001fedbc = t353;
    *(uint8_t*)0x7fff001fedbb = t354;
    *(uint8_t*)0x7fff001fedba = t355;
    *(uint8_t*)0x7fff001fedb9 = t356;
    *(uint64_t*)0x7fff001fedb8 = v3096;

    // 0x1411cd10d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3109;

    // 0x1411cd11c: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t357;
    *(uint8_t*)0x7fff001fecb6 = t358;
    *(uint8_t*)0x7fff001fecb5 = t359;
    *(uint8_t*)0x7fff001fecb4 = t360;
    *(uint8_t*)0x7fff001fecb3 = t361;
    *(uint8_t*)0x7fff001fecb2 = t362;
    *(uint8_t*)0x7fff001fecb1 = t363;
    *(uint64_t*)0x7fff001fecb0 = v3122;

    // 0x1411cd12b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t364;
    *(uint8_t*)0x7fff001fed6e = t365;
    *(uint8_t*)0x7fff001fed6d = t366;
    *(uint8_t*)0x7fff001fed6c = t367;
    *(uint8_t*)0x7fff001fed6b = t368;
    *(uint8_t*)0x7fff001fed6a = t369;
    *(uint8_t*)0x7fff001fed69 = t370;
    *(uint64_t*)0x7fff001fed68 = v3135;

    // 0x1411cd13a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3148;

    // 0x1411cd149: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3161;

    // 0x1411cd158: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t371;
    *(uint8_t*)0x7fff001fec9e = t372;
    *(uint8_t*)0x7fff001fec9d = t373;
    *(uint8_t*)0x7fff001fec9c = t374;
    *(uint8_t*)0x7fff001fec9b = t375;
    *(uint8_t*)0x7fff001fec9a = t376;
    *(uint8_t*)0x7fff001fec99 = t377;
    *(uint64_t*)0x7fff001fec98 = v3174;

    // 0x1411cd169: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed27 = t357;
    *(uint8_t*)0x7fff001fed26 = t358;
    *(uint8_t*)0x7fff001fed25 = t359;
    *(uint8_t*)0x7fff001fed24 = t360;
    *(uint8_t*)0x7fff001fed23 = t361;
    *(uint8_t*)0x7fff001fed22 = t362;
    *(uint8_t*)0x7fff001fed21 = t363;
    *(uint64_t*)0x7fff001fed20 = v3122;

    // 0x1411cd179: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x400;

    // 0x1411cd18e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3003;

    // 0x1411cd19a: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x30000;

    // 0x1411cd19f: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x1411cd1b6: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x1411cd210: mov byte ptr [rbp - 5], cl
    *(uint8_t*)0x7fff001fee2b = 0xa;

    // 0x1411cd21a: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x1;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x100;

    // 0x1411cd220: mov dword ptr [rbp - 0x24], esi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1ff;

    // 0x1411cd227: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0xf;

    // 0x1411cd24a: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3401;

    // 0x1411cd263: cmp r15w, 1
    *(bytes<0>*)<sym> = 0x1fe;

    // 0x1411cd26a: cmp si, 1
    *(bytes<0>*)<sym> = 0x1fe;

    // 0x1411cd281: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint32_t*)0x7fff001fedd4 = 0xff;

    // 0x1411cd29c: cmp dx, bx
    *(bytes<0>*)<sym> = 0xff06;

    // 0x1411cd2a5: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfe06;

    // 0x1411cd2b5: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0xf;
    *(uint64_t*)0x7fff001fecd0 = v3722;

    // 0x1411cd2bc: mov word ptr [r9 + r14], ax
    *(uint8_t*)0x7fff001fed21 = 0xf;
    *(uint16_t*)0x7fff001fed20 = 0xfff;

    // 0x1411cd2cf: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x31;

    // 0x1411cd2e0: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cd32f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x22c862f29ab03267;

    // 0x1411cd332: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1411cd342: cmp r11, rax
    *(bytes<0>*)<sym> = 0x22c862f29ab03268;

    // 0x1411cd3f1: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3860;

    // 0x1411cd41a: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4070;

    // 0x1411cd47a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x87639a291dab4704;

    // 0x1411cd48b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = v3190;
    *(uint8_t*)0x7fff001fecde = v3191;
    *(uint8_t*)0x7fff001fecdd = v3192;
    *(uint8_t*)0x7fff001fecdc = v3193;
    *(uint8_t*)0x7fff001fecdb = v3194;
    *(uint8_t*)0x7fff001fecda = v3195;
    *(uint8_t*)0x7fff001fecd9 = v3741;
    *(uint64_t*)0x7fff001fecd8 = v4268;

    // 0x1411cd49c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4285;

    // 0x1411cd4da: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3906;

    // 0x1411cd528: cmp edx, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cd549: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cd56c: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v4561;

    // 0x1411cd626: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4649;

    // 0x1411cd659: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4734;

    // 0x1411cd6b2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cd713: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5049;

    // 0x1411cd7ad: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5231;

    // 0x1411cd81a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5160;

    // 0x1411cd85b: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v5450;

    // 0x1411cd8f1: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x1e;
    *(uint8_t*)0x7fff001fecfe = 0x6a;
    *(uint8_t*)0x7fff001fecfd = 0x9d;
    *(uint8_t*)0x7fff001fecfc = 0xec;
    *(uint8_t*)0x7fff001fecfb = 0xe;
    *(uint8_t*)0x7fff001fecfa = 0xb4;
    *(uint8_t*)0x7fff001fecf9 = 0xbd;
    *(uint64_t*)0x7fff001fecf8 = v5628;

    // 0x1411cd98f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5796;

    // 0x1411cd9cd: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x9e;
    *(uint8_t*)0x7fff001fecf6 = 0xc3;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0x10;
    *(uint8_t*)0x7fff001fecf3 = 0x4c;
    *(uint8_t*)0x7fff001fecf2 = 0x3b;
    *(uint8_t*)0x7fff001fecf1 = 0x29;
    *(uint64_t*)0x7fff001fecf0 = v5868;

    // 0x1411cdaa5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe0fbcec79fee74ce;

    // 0x1411cdab5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6135;

    // 0x1411cdb61: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xe8;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0xbb;
    *(uint8_t*)0x7fff001fede4 = 0xbb;
    *(uint8_t*)0x7fff001fede3 = 0x3f;
    *(uint8_t*)0x7fff001fede2 = 0xe6;
    *(uint8_t*)0x7fff001fede1 = 0x85;
    *(uint64_t*)0x7fff001fede0 = v5665;

    // 0x1411cdb6a: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x94;

    // 0x1411cdb72: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6375;

    // 0x1411cdb96: cmp r10, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x1411cdbc8: and edx, r13d
    *(bytes<0>*)<sym> = t379;

    // 0x1411cdbda: cmp rbx, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x1411cdc1a: cmp r15, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x1411cdc25: and ecx, esi
    *(bytes<0>*)<sym> = t382;

    // 0x1411cdc27: and ecx, edx
    *(bytes<0>*)<sym> = t383;

    // 0x1411cdc2c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t384;
    *(uint8_t*)0x7fff001fed4e = t385;
    *(uint8_t*)0x7fff001fed4d = t386;
    *(uint8_t*)0x7fff001fed4c = t387;
    *(uint8_t*)0x7fff001fed4b = t388;
    *(uint8_t*)0x7fff001fed4a = t389;
    *(uint8_t*)0x7fff001fed49 = t390;
    *(uint64_t*)0x7fff001fed48 = v6599;

    // 0x1411cdc5f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t391;
    *(uint8_t*)0x7fff001fed06 = t392;
    *(uint8_t*)0x7fff001fed05 = t393;
    *(uint8_t*)0x7fff001fed04 = t394;
    *(uint8_t*)0x7fff001fed03 = t395;
    *(uint8_t*)0x7fff001fed02 = t396;
    *(uint8_t*)0x7fff001fed01 = t397;
    *(uint64_t*)0x7fff001fed00 = v6668;

    // 0x1411cdc83: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6716;

    // 0x1411cdcba: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x67;
    *(uint8_t*)0x7fff001fed8e = 0x1f;
    *(uint8_t*)0x7fff001fed8d = 0x84;
    *(uint8_t*)0x7fff001fed8c = 0xa7;
    *(uint8_t*)0x7fff001fed8b = 0x39;
    *(uint8_t*)0x7fff001fed8a = 0x7d;
    *(uint8_t*)0x7fff001fed89 = 0xd8;
    *(uint64_t*)0x7fff001fed88 = v6785;

    // 0x1411cdccb: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x74;
    *(uint8_t*)0x7fff001fed1e = 0xbe;
    *(uint8_t*)0x7fff001fed1d = 0x71;
    *(uint8_t*)0x7fff001fed1c = 0xa3;
    *(uint8_t*)0x7fff001fed1b = 0x35;
    *(uint8_t*)0x7fff001fed1a = 0x3;
    *(uint8_t*)0x7fff001fed19 = 0x8;
    *(uint64_t*)0x7fff001fed18 = v6403;

    // 0x1411cdced: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t398;
    *(uint8_t*)0x7fff001fed9e = t399;
    *(uint8_t*)0x7fff001fed9d = t400;
    *(uint8_t*)0x7fff001fed9c = t401;
    *(uint8_t*)0x7fff001fed9b = t402;
    *(uint8_t*)0x7fff001fed9a = t403;
    *(uint8_t*)0x7fff001fed99 = t404;
    *(uint64_t*)0x7fff001fed98 = v6858;

    // 0x1411cdd6d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7010;

    // 0x1411cdd82: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x9da60cbe3313aa53;

    // 0x1411cdd88: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1411cddc7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd6b143dcfdeebe36;

    // 0x1411cde13: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4a16a09a8107bda9;

    // 0x1411cde3a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7228;

    // 0x1411cde53: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7245;

    // 0x1411cde8a: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0x8b;
    *(uint8_t*)0x7fff001fed95 = 0x35;
    *(uint8_t*)0x7fff001fed94 = 0x37;
    *(uint8_t*)0x7fff001fed93 = 0xe7;
    *(uint8_t*)0x7fff001fed92 = 0xd7;
    *(uint8_t*)0x7fff001fed91 = 0x11;
    *(uint64_t*)0x7fff001fed90 = v7311;

    // 0x1411cdee5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t405;
    *(uint8_t*)0x7fff001fedc6 = t406;
    *(uint8_t*)0x7fff001fedc5 = t407;
    *(uint8_t*)0x7fff001fedc4 = t408;
    *(uint8_t*)0x7fff001fedc3 = t409;
    *(uint8_t*)0x7fff001fedc2 = t410;
    *(uint8_t*)0x7fff001fedc1 = t411;
    *(uint64_t*)0x7fff001fedc0 = v7438;

    // 0x1411cdf98: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t412;
    *(uint8_t*)0x7fff001fed86 = t413;
    *(uint8_t*)0x7fff001fed85 = t414;
    *(uint8_t*)0x7fff001fed84 = t415;
    *(uint8_t*)0x7fff001fed83 = t416;
    *(uint8_t*)0x7fff001fed82 = t417;
    *(uint8_t*)0x7fff001fed81 = t418;
    *(uint64_t*)0x7fff001fed80 = v7711;

    // 0x1411cdfbc: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7746;

    // 0x1411cdff6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7813;

    // 0x1411ce000: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7832;

    // 0x1411ce02a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7436;

    // 0x1411ce03d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v7650;

    // 0x1411ce044: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v7924;

    // 0x1411ce070: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v8015;

    // 0x1411ce08c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v8050;

    // 0x1411ce09c: or eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x1411ce09e: lea r13d, [r14 + rdx]
    *(bytes<0>*)<sym> = t447;

    // 0x1411ce0ab: mov eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x1411ce0b2: and eax, edi
    *(bytes<0>*)<sym> = t448;

    // 0x1411ce0b4: and r8d, edi
    *(bytes<0>*)<sym> = t449;

    // 0x1411ce0c4: mov ebx, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x1411ce0c6: and ebx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x1411ce0d5: lea r10d, [r9 + rcx]
    *(bytes<0>*)<sym> = t450;

    // 0x1411ce0d9: or ecx, r9d
    *(bytes<0>*)<sym> = t450;

    // 0x1411ce0de: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce0e6: cmp r13d, r8d
    *(bytes<0>*)<sym> = t452;

    // 0x1411ce0f3: and eax, r14d
    *(bytes<0>*)<sym> = t453;

    // 0x1411ce0f9: sub r10d, edi
    *(bytes<0>*)<sym> = t454;

    // 0x1411ce0fc: and r14d, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1411ce117: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce11f: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce12f: cmp r14d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x1411ce135: add ecx, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1411ce137: neg ecx
    *(bytes<0>*)<sym> = t458;

    // 0x1411ce139: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t459;

    // 0x1411ce161: movzx eax, r8b
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x1411ce180: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8086;

    // 0x1411ce1bc: or ebx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x1411ce1be: cmp rdx, rdi
    *(bytes<0>*)<sym> = t463;

    // 0x1411ce1c1: adc r8d, esi
    *(bytes<0>*)<sym> = t464;

    // 0x1411ce1c7: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8508;

    // 0x1411ce1ca: sbb r8d, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x1411ce1e5: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v8617;

    // 0x1411ce1f6: or edi, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x1411ce1f9: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t473;

    // 0x1411ce20b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t474;
    *(uint8_t*)0x7fff001fed6e = t475;
    *(uint8_t*)0x7fff001fed6d = t476;
    *(uint8_t*)0x7fff001fed6c = t477;
    *(uint8_t*)0x7fff001fed6b = t478;
    *(uint8_t*)0x7fff001fed6a = t479;
    *(uint8_t*)0x7fff001fed69 = t480;
    *(uint64_t*)0x7fff001fed68 = v8667;

    // 0x1411ce219: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
    *(uint64_t*)0x7fff001fee20 = v8684;

    // 0x1411ce21d: mov ebx, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x1411ce225: and ebx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1411ce227: and eax, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1411ce235: mov r14d, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x1411ce238: and r14d, esi
    *(bytes<0>*)<sym> = t491;

    // 0x1411ce245: lea r9d, [r10 + r8]
    *(bytes<0>*)<sym> = t490;

    // 0x1411ce249: or r8d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x1411ce24f: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce257: cmp edx, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1411ce265: sub r9d, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1411ce277: and r15d, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1411ce27a: and esi, eax
    *(bytes<0>*)<sym> = t495;

    // 0x1411ce28a: or r12d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1411ce28f: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce29b: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce2ae: cmp esi, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x1411ce2b4: add r8d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1411ce2b7: neg r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1411ce2bc: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t500;

    // 0x1411ce2c7: and esi, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x1411ce2c9: or esi, eax
    *(bytes<0>*)<sym> = t502;

    // 0x1411ce2cb: add esi, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x1411ce2ce: add r9d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1411ce2d4: sub r9d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x1411ce319: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t505;
    *(uint8_t*)0x7fff001fedde = t506;
    *(uint8_t*)0x7fff001feddd = t507;
    *(uint8_t*)0x7fff001feddc = t508;
    *(uint8_t*)0x7fff001feddb = t509;
    *(uint8_t*)0x7fff001fedda = t510;
    *(uint8_t*)0x7fff001fedd9 = t511;
    *(uint64_t*)0x7fff001fedd8 = v9139;

    // 0x1411ce336: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x1;
    *(uint8_t*)0x7fff001fee08 = 0xff;
    *(uint32_t*)0x7fff001fee08 = 0x1ff;

    // 0x1411ce446: mov byte ptr [rbp - 0x24], r13b
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x1411ce44d: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1411ce497: mov qword ptr [rax + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9613;

    // 0x1411ce4a6: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v9628;

    // 0x1411ce4b1: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v9641;

    // 0x1411ce4bc: mov qword ptr [r13 + 0x10], r10
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9654;

    // 0x1411ce4c7: mov qword ptr [r13 + 0x18], r10
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9667;

    // 0x1411ce4d2: mov qword ptr [r13 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t526;
    *(uint8_t*)0x7fff001fee76 = t527;
    *(uint8_t*)0x7fff001fee75 = t528;
    *(uint8_t*)0x7fff001fee74 = t529;
    *(uint8_t*)0x7fff001fee73 = t530;
    *(uint8_t*)0x7fff001fee72 = t531;
    *(uint8_t*)0x7fff001fee71 = t532;
    *(uint64_t*)0x7fff001fee70 = v9680;

    // 0x1411ce547: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce554: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t533;
    *(uint8_t*)0x7fff001feece = t534;
    *(uint8_t*)0x7fff001feecd = t535;
    *(uint8_t*)0x7fff001feecc = t536;
    *(uint8_t*)0x7fff001feecb = t537;
    *(uint8_t*)0x7fff001feeca = t538;
    *(uint8_t*)0x7fff001feec9 = t539;
    *(uint64_t*)0x7fff001feec8 = v9894;

    // 0x1411ce590: cmp bx, di
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x1411ce599: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce5a3: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v10028;

    // 0x1411ce654: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v10250;

    // 0x1411ce677: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10281;

    // 0x1411ce695: cmp eax, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce6ad: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ce6ef: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10463;

    // 0x1411ce73e: mov qword ptr [r13 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v10539;

    // 0x1411ce745: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10531;

    // 0x1411ce789: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t554;
    *(uint8_t*)0x7fff001fefb6 = t555;
    *(uint8_t*)0x7fff001fefb5 = t556;
    *(uint8_t*)0x7fff001fefb4 = t557;
    *(uint8_t*)0x7fff001fefb3 = t558;
    *(uint8_t*)0x7fff001fefb2 = t559;
    *(uint8_t*)0x7fff001fefb1 = t560;
    *(uint64_t*)0x7fff001fefb0 = v10647;

    // 0x1411ce816: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t561;
    *(uint8_t*)0x7fff001fefde = t562;
    *(uint8_t*)0x7fff001fefdd = t563;
    *(uint8_t*)0x7fff001fefdc = t564;
    *(uint8_t*)0x7fff001fefdb = t565;
    *(uint8_t*)0x7fff001fefda = t566;
    *(uint8_t*)0x7fff001fefd9 = t567;
    *(uint64_t*)0x7fff001fefd8 = v10788;

    // 0x14048994b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x140489950;

    // 0x140489958: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x99;
    *(uint64_t*)0x7fff001feff8 = 0x14048995c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t568;
    *(uint8_t*)0x7fff001feff6 = t569;
    *(uint8_t*)0x7fff001feff5 = t570;
    *(uint8_t*)0x7fff001feff4 = t571;
    *(uint8_t*)0x7fff001feff3 = t572;
    *(uint8_t*)0x7fff001feff2 = t573;
    *(uint8_t*)0x7fff001feff1 = t574;
    *(uint64_t*)0x7fff001feff0 = v11057;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t575;
    *(uint8_t*)0x7fff001fefee = t576;
    *(uint8_t*)0x7fff001fefed = t577;
    *(uint8_t*)0x7fff001fefec = t578;
    *(uint8_t*)0x7fff001fefeb = t579;
    *(uint8_t*)0x7fff001fefea = t580;
    *(uint8_t*)0x7fff001fefe9 = t581;
    *(uint64_t*)0x7fff001fefe8 = v11065;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t582;
    *(uint8_t*)0x7fff001fefe6 = t583;
    *(uint8_t*)0x7fff001fefe5 = t584;
    *(uint8_t*)0x7fff001fefe4 = t585;
    *(uint8_t*)0x7fff001fefe3 = t586;
    *(uint8_t*)0x7fff001fefe2 = t587;
    *(uint8_t*)0x7fff001fefe1 = t588;
    *(uint64_t*)0x7fff001fefe0 = v11097;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v11095;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;
```
