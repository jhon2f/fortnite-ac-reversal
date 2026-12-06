# Devirtualized pseudocode — chain bdll_1803b74c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b74c9` |
| seed | `0x77642e83f85422a4` |
| insns_emulated | `4123` |
| expected_insns | `1576` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x50ab8a1ddaf710a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1537 |
| raw mem_writes | 6343 |
| stmts after lifting | 3078 |
| constant-only writes before fold | 1714 |
| constant-only writes after fold  | 1714 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 996 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0x2f965d4f2641098
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x50ab8a1ddaf710a2
```

## CSE common sub-expressions

```
    t1 = (v3084 + v2055)
    t2 = (v6937 ^ v6933)
    t3 = (v6939 * v6933)
    t4 = (v6950 >> 0x3c)
    t5 = (v6959 >> 0x20)
    t6 = (v6961 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
    t7 = (v6968 ^ v6946)
    t8 = (v6985 * v6933)
    t9 = (v6998 ^ v6996)
   t10 = (v7000 * v6996)
   t11 = (v7011 >> 0x3c)
   t12 = (v7020 >> 0x20)
   t13 = (v7022 >> (zext<64>(extract<7:0>(v7013)) & 0x3f))
   t14 = (v7029 ^ v7007)
   t15 = (v7036 * v6996)
   t16 = (v6992 ^ v7043)
   t17 = (v7054 ^ v7047)
   t18 = (v7065 ^ v7063)
   t19 = (v7069 * v7063)
   t20 = (v7080 >> 0x3c)
   t21 = (v7089 >> 0x20)
   t22 = (v7091 >> (zext<64>(extract<7:0>(v7082)) & 0x3f))
   t23 = (v7098 ^ v7076)
   t24 = (v7105 * v7063)
   t25 = (v7112 ^ v7043)
   t26 = (v6935 ^ v7123)
   t27 = (v7125 * v7123)
   t28 = (v7136 >> 0x3c)
   t29 = (v7145 >> 0x20)
   t30 = (v7147 >> (zext<64>(extract<7:0>(v7138)) & 0x3f))
   t31 = (v7161 ^ v7116)
   t32 = (v7163 | v7056)
   t33 = (v7154 ^ v7132)
   t34 = (v7177 * v7123)
   t35 = (v7184 ^ v7043)
   t36 = (v7195 ^ v7188)
   t37 = (v7197 | v7170)
   t38 = concat(0x0, ((v7346 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v7352)
   t40 = (v7375 ^ v7373)
   t41 = (v7377 * v7373)
   t42 = (v7388 >> 0x3c)
   t43 = (v7397 >> 0x20)
   t44 = (v7399 >> (zext<64>(extract<7:0>(v7390)) & 0x3f))
   t45 = (v7406 ^ v7384)
   t46 = (v7413 * v7373)
   t47 = (v7420 ^ v7043)
   t48 = (v7452 - v7252)
   t49 = (v7460 - v7275)
   t50 = (v7476 - v7224)
   t51 = (v7484 - v7492)
   t52 = (v7502 + v7494)
   t53 = (v7504 * v7360)
   t54 = (v7535 - v7512)
   t55 = (v7553 + v7545)
   t56 = (v7567 ^ v7563)
   t57 = (v7569 * v7563)
   t58 = (v7580 >> 0x3c)
   t59 = (v7589 >> 0x20)
   t60 = (v7591 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
   t61 = (v7598 ^ v7576)
   t62 = (v7614 ^ v7612)
   t63 = (v7616 * v7612)
   t64 = (v7627 >> 0x3c)
   t65 = (v7636 >> 0x20)
   t66 = (v7638 >> (zext<64>(extract<7:0>(v7629)) & 0x3f))
   t67 = (v7605 * v7563)
   t68 = (v7645 ^ v7623)
   t69 = (v7656 * v7612)
   t70 = (v7663 ^ v7652)
   t71 = (v7676 ^ v7674)
   t72 = (v7678 * v7674)
   t73 = (v7689 >> 0x3c)
   t74 = (v7698 >> 0x20)
   t75 = (v7700 >> (zext<64>(extract<7:0>(v7691)) & 0x3f))
   t76 = (v7714 ^ v7667)
   t77 = (v7707 ^ v7685)
   t78 = (v7723 * v7674)
   t79 = (v7730 ^ v7652)
   t80 = (v7741 ^ v7734)
   t81 = (v7743 | v7716)
   t82 = (v7759 ^ v7757)
   t83 = (v7761 * v7757)
   t84 = (v7772 >> 0x3c)
   t85 = (v7781 >> 0x20)
   t86 = (v7783 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
   t87 = (v7790 ^ v7768)
   t88 = (v7797 * v7757)
   t89 = (v7804 ^ v7652)
   t90 = (v7815 ^ v7808)
   t91 = (v7817 | v7750)
   t92 = concat(0x0, ((v7864 == 1) ? 0x1 : 0x0))
   t93 = (v7565 ^ v7868)
   t94 = (v7870 * v7868)
   t95 = (v7881 >> 0x3c)
   t96 = (v7890 >> 0x20)
   t97 = (v7892 >> (zext<64>(extract<7:0>(v7883)) & 0x3f))
   t98 = zext<?>(v7906)
   t99 = (v7899 ^ v7877)
  t100 = (v7914 * v7868)
  t101 = (v7921 ^ v7652)
  t102 = (v7948 - v6389)
  t103 = (v7956 - v7964)
  t104 = (v7976 - v7224)
  t105 = (v7984 - v7543)
  t106 = (v7992 - v7512)
  t107 = (v8000 - v7835)
  t108 = (v8016 + v8008)
  t109 = (v8068 + v7512)
  t110 = (v8076 + v7835)
  t111 = (v8094 + v8092)
  t112 = (v8018 * v7907)
  t113 = (v8096 + v8115)
  t114 = (v8140 | v7907)
  t115 = (v8147 | v7353)
  t116 = (v8154 | v3302)
  t117 = (v8179 | v4903)
  t118 = (v8237 | v8186)
  t119 = (v8352 & v8354)
  t120 = (v8356 + v8356)
  t121 = (v8344 + v8354)
  t122 = (v8371 - v8363)
  t123 = (v8383 >> 0x25)
  t124 = zext<?>(v8403)
  t125 = (v8423 | v7206)
  t126 = (v8425 | v8432)
  t127 = (v8415 * v8443)
  t128 = (v8486 - v8484)
  t129 = (v8488 + v8512)
  t130 = (v8522 & v8524)
  t131 = (v8373 & v8524)
  t132 = (v8385 >> 0x26)
  t133 = zext<?>(v8562)
  t134 = (v8375 & v8524)
  t135 = zext<?>(v8586)
  t136 = (v8587 << 0x26)
  t137 = (v8595 | v8571)
  t138 = (v8484 + v8518)
  t139 = (v8602 - v8620)
  t140 = (v8622 + v8512)
  t141 = (v8516 - v8518)
  t142 = (v8636 - v8632)
  t143 = (v8652 | v7833)
  t144 = (v8644 + v8512)
  t145 = (v8512 - v8713)
  t146 = (v8622 + v8717)
  t147 = (v8644 + v8717)
  t148 = (v8717 - v8484)
  t149 = (v8672 ^ v3497)
  t150 = (v8741 + v8749)
  t151 = (v8756 - v8518)
  t152 = (v8725 - v8632)
  t153 = (v8764 - v8632)
  t154 = (v8632 + v8620)
  t155 = (v8788 + v8713)
  t156 = (v8810 - v8806)
  t157 = (v8780 - v8806)
  t158 = (v8796 + v8806)
  t159 = (v8836 | v7353)
  t160 = (v8812 * v8838)
  t161 = (v8820 - v8845)
  t162 = (v8828 + v8845)
  t163 = (v8876 + v8868)
  t164 = (v8860 * v8654)
  t165 = (v8878 + v8897)
  t166 = (v8954 - v8947)
  t167 = (v8968 - v8947)
  t168 = (v8970 - v8964)
  t169 = (v8956 - v8964)
  t170 = (v8964 + v8947)
  t171 = (v8994 + v9006)
  t172 = (v8986 - v9006)
  t173 = (v8978 - v9006)
  t174 = (v9010 + v9036)
  t175 = (v9026 - v9036)
  t176 = (v9018 - v9036)
  t177 = (v9040 + v9066)
  t178 = (v9056 - v9066)
  t179 = (v9048 - v9066)
  t180 = (v9078 * v8838)
  t181 = (v9070 + v9094)
  t182 = (v9106 - v9094)
  t183 = (v9108 * v8654)
  t184 = (v9116 + v9098)
  t185 = (v9255 * v9134)
  t186 = (v9298 ^ v3497)
  t187 = (v9313 - v9306)
  t188 = (v9315 * v8443)
  t189 = (v9323 + v9306)
  t190 = (v9348 - v9355)
  t191 = (v9365 + v9357)
  t192 = (v9427 - v9355)
  t193 = (v9456 - v9452)
  t194 = (v9472 + v9464)
  t195 = (v9367 - v9452)
  t196 = (v9488 - v9484)
  t197 = (v9452 + v9484)
  t198 = (v9474 - v9484)
  t199 = (v9504 + v9520)
  t200 = (v9512 - v9520)
  t201 = (v9355 + v9524)
  t202 = -(v9524)
  t203 = (v9564 + v9590)
  t204 = (v9580 - v9590)
  t205 = (v9602 * v9610)
  t206 = (v9612 + v9594)
  t207 = (v9879 | v9588)
  t208 = (v9886 | v4167)
  t209 = (v9958 - v9960)
  t210 = (v9970 * v9962)
  t211 = (v8749 - v9960)
  t212 = (v9981 - v9977)
  t213 = (v9989 * v8654)
  t214 = (v9997 + v9977)
  t215 = (v10001 + v9960)
  t216 = (v10428 * v10444)
  t217 = (v10420 + v10446)
  t218 = -(v10446)
  t219 = (v10458 * v10466)
  t220 = (v10468 + v10450)
  t221 = (v10599 * v10444)
  t222 = (v10633 + v10641)
  t223 = (v10664 + v7424)
  t224 = (v10666 * v7353)
  t225 = (v10690 + v10674)
  t226 = (v10823 * v8838)
  t227 = (v10813 - v10831)
  t228 = (v10835 + v10755)
  t229 = (v10843 * v10466)
  t230 = (v10903 + v10831)
  t231 = (v10911 + v10851)
  t232 = (v10927 + v10919)
  t233 = (v10929 + v8119)
  t234 = (v11121 * v11119)
  t235 = (v11127 >> 0x20)
  t236 = (v11136 >> 0x3c)
  t237 = (v11129 >> (zext<64>(extract<7:0>(v11138)) & 0x3f))
  t238 = (v11145 ^ v11123)
  t239 = (v11154 * v11119)
  t240 = (v11161 ^ v11117)
  t241 = (v11172 * v11165)
  t242 = -(v11174)
  t243 = (v11190 * v11165)
  t244 = -(v11192)
  t245 = (v11208 * v11165)
  t246 = -(v11210)
  t247 = (v11226 * v11165)
  t248 = (v11232 ^ v11117)
  t249 = (v11234 ^ v11228)
  t250 = (v11248 * v11165)
  t251 = (v11254 - v11250)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2247)
  t309 = extract<55:48>(v2247)
  t310 = extract<47:40>(v2247)
  t311 = extract<39:32>(v2247)
  t312 = extract<31:24>(v2247)
  t313 = extract<23:16>(v2247)
  t314 = extract<15:8>(v2247)
  t315 = extract<63:56>(v2058)
  t316 = extract<55:48>(v2058)
  t317 = extract<47:40>(v2058)
  t318 = extract<39:32>(v2058)
  t319 = extract<31:24>(v2058)
  t320 = extract<23:16>(v2058)
  t321 = extract<15:8>(v2058)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v3102)
  t337 = extract<55:48>(v3102)
  t338 = extract<47:40>(v3102)
  t339 = extract<39:32>(v3102)
  t340 = extract<31:24>(v3102)
  t341 = extract<23:16>(v3102)
  t342 = extract<15:8>(v3102)
  t343 = extract<63:56>(v3393)
  t344 = extract<55:48>(v3393)
  t345 = extract<47:40>(v3393)
  t346 = extract<39:32>(v3393)
  t347 = extract<31:24>(v3393)
  t348 = extract<23:16>(v3393)
  t349 = extract<15:8>(v3393)
  t350 = extract<63:56>(v3406)
  t351 = extract<55:48>(v3406)
  t352 = extract<47:40>(v3406)
  t353 = extract<39:32>(v3406)
  t354 = extract<31:24>(v3406)
  t355 = extract<23:16>(v3406)
  t356 = extract<15:8>(v3406)
  t357 = extract<63:56>(v3432)
  t358 = extract<55:48>(v3432)
  t359 = extract<47:40>(v3432)
  t360 = extract<39:32>(v3432)
  t361 = extract<31:24>(v3432)
  t362 = extract<23:16>(v3432)
  t363 = extract<15:8>(v3432)
  t364 = extract<63:56>(v3445)
  t365 = extract<55:48>(v3445)
  t366 = extract<47:40>(v3445)
  t367 = extract<39:32>(v3445)
  t368 = extract<31:24>(v3445)
  t369 = extract<23:16>(v3445)
  t370 = extract<15:8>(v3445)
  t371 = extract<63:56>(v3458)
  t372 = extract<55:48>(v3458)
  t373 = extract<47:40>(v3458)
  t374 = extract<39:32>(v3458)
  t375 = extract<31:24>(v3458)
  t376 = extract<23:16>(v3458)
  t377 = extract<15:8>(v3458)
  t378 = extract<63:56>(v3471)
  t379 = extract<55:48>(v3471)
  t380 = extract<47:40>(v3471)
  t381 = extract<39:32>(v3471)
  t382 = extract<31:24>(v3471)
  t383 = extract<23:16>(v3471)
  t384 = extract<15:8>(v3471)
  t385 = extract<63:56>(v3484)
  t386 = extract<55:48>(v3484)
  t387 = extract<47:40>(v3484)
  t388 = extract<39:32>(v3484)
  t389 = extract<31:24>(v3484)
  t390 = extract<23:16>(v3484)
  t391 = extract<15:8>(v3484)
  t392 = extract<63:56>(v3497)
  t393 = extract<55:48>(v3497)
  t394 = extract<47:40>(v3497)
  t395 = extract<39:32>(v3497)
  t396 = extract<31:24>(v3497)
  t397 = extract<23:16>(v3497)
  t398 = extract<15:8>(v3497)
  t399 = (extract<31:0>(v7350) & 0x1)
  t400 = extract<63:56>(v7353)
  t401 = extract<55:48>(v7353)
  t402 = extract<47:40>(v7353)
  t403 = extract<39:32>(v7353)
  t404 = extract<31:24>(v7352)
  t405 = extract<23:16>(v7352)
  t406 = extract<15:8>(v7352)
  t407 = extract<63:56>(v7424)
  t408 = extract<55:48>(v7424)
  t409 = extract<47:40>(v7424)
  t410 = extract<39:32>(v7424)
  t411 = extract<31:24>(v7424)
  t412 = extract<23:16>(v7424)
  t413 = extract<15:8>(v7424)
  t414 = (0x1 & extract<31:0>(v7866))
  t415 = extract<63:56>(v7907)
  t416 = extract<55:48>(v7907)
  t417 = extract<47:40>(v7907)
  t418 = extract<39:32>(v7907)
  t419 = extract<31:24>(v7906)
  t420 = extract<23:16>(v7906)
  t421 = extract<15:8>(v7906)
  t422 = extract<63:56>(v8119)
  t423 = extract<55:48>(v8119)
  t424 = extract<47:40>(v8119)
  t425 = extract<39:32>(v8119)
  t426 = extract<31:24>(v8119)
  t427 = extract<23:16>(v8119)
  t428 = extract<15:8>(v8119)
  t429 = extract<63:56>(v8154)
  t430 = extract<55:48>(v8154)
  t431 = extract<47:40>(v8154)
  t432 = extract<39:32>(v8154)
  t433 = extract<31:24>(v8154)
  t434 = extract<23:16>(v8154)
  t435 = extract<15:8>(v8154)
  t436 = (extract<31:0>(v8387) & 0x1230e75)
  t437 = extract<63:56>(v8443)
  t438 = extract<55:48>(v8443)
  t439 = extract<47:40>(v8443)
  t440 = extract<39:32>(v8443)
  t441 = extract<31:24>(v8443)
  t442 = extract<23:16>(v8443)
  t443 = extract<15:8>(v8443)
  t444 = extract<63:56>(v8465)
  t445 = extract<55:48>(v8465)
  t446 = extract<47:40>(v8465)
  t447 = extract<39:32>(v8465)
  t448 = extract<31:24>(v8465)
  t449 = extract<23:16>(v8465)
  t450 = extract<15:8>(v8465)
  t451 = (v8533 - v8526)
  t452 = ((0x91873a + extract<31:0>(v8540)) + zext<?>(v8556))
  t453 = (v8533 - v8571)
  t454 = (v8562 - (v8403 + zext<?>(v8580)))
  t455 = extract<63:56>(v8602)
  t456 = extract<55:48>(v8602)
  t457 = extract<47:40>(v8602)
  t458 = extract<39:32>(v8602)
  t459 = extract<31:24>(v8602)
  t460 = extract<23:16>(v8602)
  t461 = extract<15:8>(v8602)
  t462 = extract<63:56>(v8838)
  t463 = extract<55:48>(v8838)
  t464 = extract<47:40>(v8838)
  t465 = extract<39:32>(v8838)
  t466 = extract<31:24>(v8838)
  t467 = extract<23:16>(v8838)
  t468 = extract<15:8>(v8838)
  t469 = extract<63:56>(v8654)
  t470 = extract<55:48>(v8654)
  t471 = extract<47:40>(v8654)
  t472 = extract<39:32>(v8654)
  t473 = extract<31:24>(v8654)
  t474 = extract<23:16>(v8654)
  t475 = extract<15:8>(v8654)
  t476 = extract<63:56>(v9185)
  t477 = extract<55:48>(v9185)
  t478 = extract<47:40>(v9185)
  t479 = extract<39:32>(v9185)
  t480 = extract<31:24>(v9185)
  t481 = extract<23:16>(v9185)
  t482 = extract<15:8>(v9185)
  t483 = extract<63:56>(v9198)
  t484 = extract<55:48>(v9198)
  t485 = extract<47:40>(v9198)
  t486 = extract<39:32>(v9198)
  t487 = extract<31:24>(v9198)
  t488 = extract<23:16>(v9198)
  t489 = extract<15:8>(v9198)
  t490 = extract<63:56>(v8901)
  t491 = extract<55:48>(v8901)
  t492 = extract<47:40>(v8901)
  t493 = extract<39:32>(v8901)
  t494 = extract<31:24>(v8901)
  t495 = extract<23:16>(v8901)
  t496 = extract<15:8>(v8901)
  t497 = extract<63:56>(v9128)
  t498 = extract<55:48>(v9128)
  t499 = extract<47:40>(v9128)
  t500 = extract<39:32>(v9128)
  t501 = extract<31:24>(v9128)
  t502 = extract<23:16>(v9128)
  t503 = extract<15:8>(v9128)
  t504 = extract<63:56>(v9266)
  t505 = extract<55:48>(v9266)
  t506 = extract<47:40>(v9266)
  t507 = extract<39:32>(v9266)
  t508 = extract<31:24>(v9266)
  t509 = extract<23:16>(v9266)
  t510 = extract<15:8>(v9266)
  t511 = extract<63:56>(v9327)
  t512 = extract<55:48>(v9327)
  t513 = extract<47:40>(v9327)
  t514 = extract<39:32>(v9327)
  t515 = extract<31:24>(v9327)
  t516 = extract<23:16>(v9327)
  t517 = extract<15:8>(v9327)
  t518 = extract<63:56>(v9658)
  t519 = extract<55:48>(v9658)
  t520 = extract<47:40>(v9658)
  t521 = extract<39:32>(v9658)
  t522 = extract<31:24>(v9658)
  t523 = extract<23:16>(v9658)
  t524 = extract<15:8>(v9658)
  t525 = extract<63:56>(v10009)
  t526 = extract<55:48>(v10009)
  t527 = extract<47:40>(v10009)
  t528 = extract<39:32>(v10009)
  t529 = extract<31:24>(v10009)
  t530 = extract<23:16>(v10009)
  t531 = extract<15:8>(v10009)
  t532 = extract<63:56>(v10472)
  t533 = extract<55:48>(v10472)
  t534 = extract<47:40>(v10472)
  t535 = extract<39:32>(v10472)
  t536 = extract<31:24>(v10472)
  t537 = extract<23:16>(v10472)
  t538 = extract<15:8>(v10472)
  t539 = extract<63:56>(v10645)
  t540 = extract<55:48>(v10645)
  t541 = extract<47:40>(v10645)
  t542 = extract<39:32>(v10645)
  t543 = extract<31:24>(v10645)
  t544 = extract<23:16>(v10645)
  t545 = extract<15:8>(v10645)
  t546 = extract<63:56>(v10698)
  t547 = extract<55:48>(v10698)
  t548 = extract<47:40>(v10698)
  t549 = extract<39:32>(v10698)
  t550 = extract<31:24>(v10698)
  t551 = extract<23:16>(v10698)
  t552 = extract<15:8>(v10698)
  t553 = extract<63:56>(v10993)
  t554 = extract<55:48>(v10993)
  t555 = extract<47:40>(v10993)
  t556 = extract<39:32>(v10993)
  t557 = extract<31:24>(v10993)
  t558 = extract<23:16>(v10993)
  t559 = extract<15:8>(v10993)
  t560 = extract<63:56>(v10997)
  t561 = extract<55:48>(v10997)
  t562 = extract<47:40>(v10997)
  t563 = extract<39:32>(v10997)
  t564 = extract<31:24>(v10997)
  t565 = extract<23:16>(v10997)
  t566 = extract<15:8>(v10997)
  t567 = extract<63:56>(v11013)
  t568 = extract<55:48>(v11013)
  t569 = extract<47:40>(v11013)
  t570 = extract<39:32>(v11013)
  t571 = extract<31:24>(v11013)
  t572 = extract<23:16>(v11013)
  t573 = extract<15:8>(v11013)
  t574 = extract<63:56>(v10971)
  t575 = extract<55:48>(v10971)
  t576 = extract<47:40>(v10971)
  t577 = extract<39:32>(v10971)
  t578 = extract<31:24>(v10971)
  t579 = extract<23:16>(v10971)
  t580 = extract<15:8>(v10971)
  t581 = extract<63:56>(v11005)
  t582 = extract<55:48>(v11005)
  t583 = extract<47:40>(v11005)
  t584 = extract<39:32>(v11005)
  t585 = extract<31:24>(v11005)
  t586 = extract<23:16>(v11005)
  t587 = extract<15:8>(v11005)
  t588 = extract<7:0>(v11250)
  t589 = (0x2 * extract<7:0>(v11250))
  t590 = (0x3 * extract<7:0>(v11250))
  t591 = (0x4 * extract<7:0>(v11250))
  t592 = (0x5 * extract<7:0>(v11250))
  t593 = (0x6 * extract<7:0>(v11250))
  t594 = (0x7 * extract<7:0>(v11250))
  t595 = (0x8 * extract<7:0>(v11250))
  t596 = (0x9 * extract<7:0>(v11250))
  t597 = (0xa * extract<7:0>(v11250))
  t598 = (0xb * extract<7:0>(v11250))
  t599 = (0xc * extract<7:0>(v11250))
  t600 = (0xd * extract<7:0>(v11250))
  t601 = (0xe * extract<7:0>(v11250))
  t602 = (0xf * extract<7:0>(v11250))
  t603 = (0x10 * extract<7:0>(v11250))
  t604 = (0x11 * extract<7:0>(v11250))
  t605 = (0x12 * extract<7:0>(v11250))
  t606 = (0x13 * extract<7:0>(v11250))
  t607 = (0x14 * extract<7:0>(v11250))
  t608 = (0x15 * extract<7:0>(v11250))
  t609 = (0x16 * extract<7:0>(v11250))
  t610 = (0x17 * extract<7:0>(v11250))
  t611 = (0x18 * extract<7:0>(v11250))
  t612 = (0x19 * extract<7:0>(v11250))
  t613 = (0x1a * extract<7:0>(v11250))
  t614 = (0x1b * extract<7:0>(v11250))
  t615 = (0x1c * extract<7:0>(v11250))
  t616 = (0x1d * extract<7:0>(v11250))
  t617 = (0x1e * extract<7:0>(v11250))
  t618 = (0x1f * extract<7:0>(v11250))
  t619 = (0x20 * extract<7:0>(v11250))
  t620 = (0x21 * extract<7:0>(v11250))
  t621 = (0x22 * extract<7:0>(v11250))
  t622 = (0x23 * extract<7:0>(v11250))
  t623 = (0x24 * extract<7:0>(v11250))
  t624 = (0x25 * extract<7:0>(v11250))
  t625 = (0x26 * extract<7:0>(v11250))
  t626 = (0x27 * extract<7:0>(v11250))
  t627 = (0x28 * extract<7:0>(v11250))
  t628 = (0x29 * extract<7:0>(v11250))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181588dc6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18067820f: mov rbp, rsp
    rbp = v2770;

    // 0x180678219: mov r10, r12
    r10 = v2673;

    // 0x180678224: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180678233: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18067825e: mov rsi, rax
    rsi = v2841;

    // 0x180678261: mov r11, rax
    r11 = v2841;

    // 0x180678264: xor rsi, rdx
    rsi = v2843;

    // 0x18067826b: mov rcx, rsi
    rcx = v2856;

    // 0x180678272: mov rax, rsi
    rax = v2856;

    // 0x180678286: mov r8, r11
    r8 = v2847;

    // 0x180678289: mov r15, r11
    r15 = v2847;

    // 0x18067828c: xor r8, rdi
    r8 = v2885;

    // 0x180678293: mov rcx, r8
    rcx = v2898;

    // 0x18067829a: mov r11, r8
    r11 = v2898;

    // 0x1806782bc: mov r8, r11
    r8 = v2947;

    // 0x1806782cc: mov r11, rcx
    r11 = v2962;

    // 0x1806782e0: mov rsi, r15
    rsi = v2889;

    // 0x1806782e3: mov r13, r15
    r13 = v2889;

    // 0x1806782ea: xor rsi, rdx
    rsi = v2982;

    // 0x1806782f1: mov rcx, rsi
    rcx = v3006;

    // 0x1806782f8: mov rdi, rsi
    rdi = v3006;

    // 0x1806782ff: mov rax, r14
    rax = v2920;

    // 0x180678308: mov r15, r9
    r15 = v2794;

    // 0x180678312: mov r12, qword ptr [rbp - 8]
    r12 = v2828;

    // 0x180678316: imul rax, r12
    rax = v3037;

    // 0x180678335: add rcx, qword ptr [r10 + 0xa0]
    rcx = t1;

    // 0x18067834a: mov r14, r8
    r14 = v2958;

    // 0x180678372: mov rdi, qword ptr [r10 + 0xc0]
    rdi = v2398;

    // 0x180678395: or rcx, r11
    rcx = v2969;

    // 0x1806783a5: mov r10, r13
    r10 = v2986;

    // 0x1806783a8: xor r10, r9
    r10 = v3220;

    // 0x1806783af: mov rcx, r10
    rcx = v3231;

    // 0x1806783b6: mov r11, r10
    r11 = v3231;

    // 0x1806783fb: imul r8, r13
    r8 = v3196;

    // 0x180678409: imul rsi, r12
    rsi = v3350;

    // 0x180678410: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2792;

    // 0x180678417: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180678421: mov rcx, qword ptr [r14 + 8]
    rcx = v2059;

    // 0x18067842c: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x180678434: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x18067843f: mov rcx, qword ptr [r14 + 0x78]
    rcx = v2048;

    // 0x18067844a: mov rcx, qword ptr [r14 + 0x80]
    rcx = v2049;

    // 0x180678458: mov rcx, qword ptr [r14 + 0xb8]
    rcx = v2054;

    // 0x180678466: mov rcx, qword ptr [r14 + 0xc8]
    rcx = v2051;

    // 0x180678474: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v2247;

    // 0x180678482: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2058;

    // 0x1806784a9: sub rdx, rcx
    rdx = v3516;

    // 0x1806784ac: mov rax, rcx
    rax = v3510;

    // 0x1806784b3: mov r9, rax
    r9 = v3528;

    // 0x1806784b6: mov r8, r11
    r8 = v3514;

    // 0x1806784c7: mov rax, rcx
    rax = v3510;

    // 0x1806784d4: mov rsi, r11
    rsi = v3514;

    // 0x1806784dd: mov rdi, rcx
    rdi = v3510;

    // 0x1806784e0: mov r14, rcx
    r14 = v3510;

    // 0x1806784e3: sub rdi, r11
    rdi = v3585;

    // 0x1806784e6: mov rbx, r11
    rbx = v3514;

    // 0x1806784ed: mov rcx, rdi
    rcx = v3589;

    // 0x1806784f3: mov r11, r10
    r11 = v3546;

    // 0x1806784fc: mov r10, r9
    r10 = v3535;

    // 0x180678528: mov rsi, r14
    rsi = v3587;

    // 0x180678531: mov r9, rbx
    r9 = v3597;

    // 0x180678534: sub r9, r14
    r9 = v3740;

    // 0x18067856f: or rax, rcx
    rax = v3612;

    // 0x18067857c: mov r9, rax
    r9 = v3858;

    // 0x18067857f: xor r9, r8
    r9 = v3865;

    // 0x180678586: mov rcx, r9
    rcx = v3876;

    // 0x18067858d: mov rdi, r9
    rdi = v3876;

    // 0x1806785a1: mov r11, rax
    r11 = v3858;

    // 0x1806785a4: xor r11, r10
    r11 = v3905;

    // 0x1806785ab: mov rcx, r11
    rcx = v3916;

    // 0x1806785b2: mov r15, r11
    r15 = v3916;

    // 0x1806785e4: mov r9, rax
    r9 = v3858;

    // 0x1806785e7: xor r9, r11
    r9 = v3983;

    // 0x1806785ee: mov rcx, r9
    rcx = v3994;

    // 0x1806785f5: mov r10, r9
    r10 = v3994;

    // 0x180678623: xor rax, r8
    rax = v4057;

    // 0x18067862a: mov rcx, rax
    rcx = v4066;

    // 0x180678631: mov r10, rax
    r10 = v4066;

    // 0x18067866d: or rax, r13
    rax = v4154;

    // 0x180678670: imul rdx, rax
    rdx = v3518;

    // 0x180678674: mov r11, rax
    r11 = v4167;

    // 0x180678689: sub rax, r14
    rax = v4191;

    // 0x18067868f: add rdx, r14
    rdx = v4174;

    // 0x180678692: imul rax, r12
    rax = v4212;

    // 0x1806786aa: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3550;

    // 0x1806786b4: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3535;

    // 0x1806786cf: mov r8, rbx
    r8 = v4232;

    // 0x1806786d2: xor r8, rdi
    r8 = v4274;

    // 0x1806786d9: mov rcx, r8
    rcx = v4285;

    // 0x1806786e0: mov rsi, r8
    rsi = v4285;

    // 0x1806786ea: or rax, rdx
    rax = v4238;

    // 0x1806786fe: mov rdi, rbx
    rdi = v4232;

    // 0x180678701: xor rdi, rdx
    rdi = v4332;

    // 0x180678708: mov rcx, rdi
    rcx = v4343;

    // 0x18067870f: mov r12, rdi
    r12 = v4343;

    // 0x180678743: mov r15, rcx
    r15 = v4427;

    // 0x180678757: mov rdi, rbx
    rdi = v4232;

    // 0x18067875a: xor rdi, rsi
    rdi = v4442;

    // 0x180678761: mov rcx, rdi
    rcx = v4453;

    // 0x180678768: mov r8, rdi
    r8 = v4453;

    // 0x180678792: mov rdx, rcx
    rdx = v4527;

    // 0x1806787a6: mov rdi, rbx
    rdi = v4232;

    // 0x1806787ad: xor rdi, rsi
    rdi = v4542;

    // 0x1806787b4: mov rcx, rdi
    rcx = v4564;

    // 0x1806787bb: mov r8, rdi
    r8 = v4564;

    // 0x1806787ec: mov rcx, r11
    rcx = v4178;

    // 0x1806787f2: mov rsi, rdx
    rsi = v4529;

    // 0x1806787f8: or rsi, rcx
    rsi = v4646;

    // 0x1806787fb: imul rsi, r9
    rsi = v4385;

    // 0x180678810: imul rcx, qword ptr [rbp - 8]
    rcx = v4676;

    // 0x180678815: mov rax, qword ptr [rbp - 0x68]
    rax = v3587;

    // 0x18067883b: mov r10, rbx
    r10 = v4232;

    // 0x180678842: or r10, rcx
    r10 = v4725;

    // 0x18067884f: mov r8, r10
    r8 = v4747;

    // 0x180678852: xor r8, rdi
    r8 = v4754;

    // 0x180678859: mov rcx, r8
    rcx = v4765;

    // 0x180678860: mov rdx, r8
    rdx = v4765;

    // 0x18067886e: or r13, rax
    r13 = v4700;

    // 0x180678882: mov rdi, r10
    rdi = v4747;

    // 0x180678885: xor rdi, rax
    rdi = v4819;

    // 0x18067888c: mov rcx, rdi
    rcx = v4830;

    // 0x180678893: mov r11, rdi
    r11 = v4830;

    // 0x1806788d6: mov rdi, r10
    rdi = v4747;

    // 0x1806788d9: xor rdi, rax
    rdi = v4916;

    // 0x1806788e0: mov rcx, rdi
    rcx = v4927;

    // 0x1806788e7: mov r11, rdi
    r11 = v4927;

    // 0x18067891e: mov r15, r10
    r15 = v4747;

    // 0x180678921: xor r15, rsi
    r15 = v5003;

    // 0x180678928: mov rcx, r15
    rcx = v5014;

    // 0x18067892f: mov r11, r15
    r11 = v5014;

    // 0x180678940: mov rsi, rax
    rsi = v4990;

    // 0x18067895b: mov r15, rcx
    r15 = v5087;

    // 0x18067896d: or rsi, rax
    rsi = v5056;

    // 0x180678977: mov rax, qword ptr [rbp - 0xf8]
    rax = v4167;

    // 0x180678981: imul rax, r8
    rax = v4872;

    // 0x18067898f: xor r10, r11
    r10 = v5137;

    // 0x180678996: mov rcx, r10
    rcx = v5146;

    // 0x18067899d: mov rsi, r10
    rsi = v5146;

    // 0x1806789be: mov r9, rcx
    r9 = v5195;

    // 0x1806789ce: imul rcx, qword ptr [rbp - 8]
    rcx = v5215;

    // 0x1806789ed: add rax, qword ptr [rbp - 0x80]
    rax = v4725;

    // 0x1806789fb: mov r8, rax
    r8 = v5265;

    // 0x1806789fe: xor r8, rdi
    r8 = v5273;

    // 0x180678a05: mov rcx, r8
    rcx = v5284;

    // 0x180678a0c: mov rsi, r8
    rsi = v5284;

    // 0x180678a35: mov rdi, rax
    rdi = v5265;

    // 0x180678a38: xor rdi, rdx
    rdi = v5349;

    // 0x180678a3f: mov rcx, rdi
    rcx = v5360;

    // 0x180678a46: mov r8, rdi
    r8 = v5360;

    // 0x180678a5b: mov rbx, r9
    rbx = v5400;

    // 0x180678a84: mov r8, rax
    r8 = v5265;

    // 0x180678a87: xor r8, rdi
    r8 = v5442;

    // 0x180678a8e: mov rcx, r8
    rcx = v5453;

    // 0x180678a95: mov r10, r8
    r10 = v5453;

    // 0x180678acc: mov r10, rax
    r10 = v5265;

    // 0x180678acf: xor r10, r8
    r10 = v5529;

    // 0x180678ad6: mov rcx, r10
    rcx = v5540;

    // 0x180678add: mov r11, r10
    r11 = v5540;

    // 0x180678b25: mov r10, r9
    r10 = v5656;

    // 0x180678b36: xor rax, rdi
    rax = v5676;

    // 0x180678b3d: mov rcx, rax
    rcx = v5685;

    // 0x180678b44: mov rdx, rax
    rdx = v5685;

    // 0x180678b5b: mov r9, qword ptr [rbp - 0x28]
    r9 = v4232;

    // 0x180678b5f: xor r9, rax
    r9 = v5721;

    // 0x180678b66: mov rcx, r9
    rcx = v5732;

    // 0x180678b6d: mov r8, r9
    r8 = v5732;

    // 0x180678b95: mov rax, r8
    rax = v5794;

    // 0x180678b98: mov r11, rbx
    r11 = v5404;

    // 0x180678ba2: sub rax, rbx
    rax = v5813;

    // 0x180678bbc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3587;

    // 0x180678bc0: mov rdi, rdx
    rdi = v5848;

    // 0x180678bc3: xor rdi, rsi
    rdi = v5846;

    // 0x180678bca: mov rcx, rdi
    rcx = v5859;

    // 0x180678bd1: mov rax, rdi
    rax = v5859;

    // 0x180678be5: mov r9, rdx
    r9 = v5848;

    // 0x180678be8: mov rbx, rdx
    rbx = v5848;

    // 0x180678beb: xor r9, r8
    r9 = v5888;

    // 0x180678bf2: mov rcx, r9
    rcx = v5901;

    // 0x180678bf9: mov rdx, r9
    rdx = v5901;

    // 0x180678c2b: mov r9, rbx
    r9 = v5892;

    // 0x180678c2e: mov rdi, rbx
    rdi = v5892;

    // 0x180678c31: xor rdi, rax
    rdi = v5968;

    // 0x180678c38: mov rcx, rdi
    rcx = v5981;

    // 0x180678c3f: mov r8, rdi
    r8 = v5981;

    // 0x180678c6f: mov r13, rcx
    r13 = v6052;

    // 0x180678c72: mov rdi, rcx
    rdi = v6052;

    // 0x180678c78: mov r10, qword ptr [rbp - 0x88]
    r10 = v4154;

    // 0x180678c7f: mov rcx, r10
    rcx = v6066;

    // 0x180678c86: mov r12, rcx
    r12 = v6070;

    // 0x180678c8b: or rax, rsi
    rax = v5961;

    // 0x180678c98: mov rsi, r9
    rsi = v5970;

    // 0x180678ca5: xor rsi, rax
    rsi = v6105;

    // 0x180678cac: mov rcx, rsi
    rcx = v6114;

    // 0x180678cb3: mov r8, rsi
    r8 = v6114;

    // 0x180678ce0: mov rax, rcx
    rax = v6188;

    // 0x180678ced: xor r9, r8
    r9 = v6192;

    // 0x180678cf4: mov rcx, r9
    rcx = v6201;

    // 0x180678cfb: mov rsi, r9
    rsi = v6201;

    // 0x180678d07: mov r11, rax
    r11 = v6230;

    // 0x180678d18: mov r9, rdi
    r9 = v6056;

    // 0x180678d1b: sub rsi, rdi
    rsi = v6261;

    // 0x180678d1e: mov rcx, rsi
    rcx = v6270;

    // 0x180678d21: sub rcx, r12
    rcx = v6278;

    // 0x180678d31: mov rdi, rax
    rdi = v6290;

    // 0x180678d3e: mov rax, qword ptr [rbp - 0x18]
    rax = v2889;

    // 0x180678d42: xor rax, rdx
    rax = v6300;

    // 0x180678d49: mov rcx, rax
    rcx = v6311;

    // 0x180678d50: mov r8, rax
    r8 = v6311;

    // 0x180678d73: imul rdi, rax
    rdi = v6298;

    // 0x180678d77: mov rcx, r8
    rcx = v6351;

    // 0x180678d7a: sub rcx, r9
    rcx = v6393;

    // 0x180678d7d: mov r14, r9
    r14 = v6268;

    // 0x180678d84: sub rcx, r12
    rcx = v6395;

    // 0x180678da1: mov r15, qword ptr [rbp - 0x60]
    r15 = v3514;

    // 0x180678da5: mov r9, r15
    r9 = v6444;

    // 0x180678da8: xor r9, r8
    r9 = v6442;

    // 0x180678daf: mov rcx, r9
    rcx = v6455;

    // 0x180678db6: mov rdx, r9
    rdx = v6455;

    // 0x180678dbd: shr rdx, cl
    rdx = v6470;

    // 0x180678dca: mov r11, r15
    r11 = v6444;

    // 0x180678dcd: xor r11, r10
    r11 = v6484;

    // 0x180678dd4: mov rcx, r11
    rcx = v6495;

    // 0x180678ddb: mov rbx, r11
    rbx = v6495;

    // 0x180678e0d: mov r10, r15
    r10 = v6444;

    // 0x180678e10: xor r10, r9
    r10 = v6562;

    // 0x180678e17: mov rcx, r10
    rcx = v6573;

    // 0x180678e1e: mov r11, r10
    r11 = v6573;

    // 0x180678e3f: imul rax, qword ptr [rbp - 0x38]
    rax = v6434;

    // 0x180678e56: mov r9, r15
    r9 = v6444;

    // 0x180678e59: xor r9, r8
    r9 = v6649;

    // 0x180678e60: mov rcx, r9
    rcx = v6660;

    // 0x180678e67: mov r10, r9
    r10 = v6660;

    // 0x180678e8f: mov r10, r8
    r10 = v6724;

    // 0x180678e9c: mov r8, r15
    r8 = v6444;

    // 0x180678e9f: xor r8, r9
    r8 = v6728;

    // 0x180678ea6: mov rcx, r8
    rcx = v6739;

    // 0x180678ea9: mov r15, r8
    r15 = v6739;

    // 0x180678ec8: sub r8, r14
    r8 = v6797;

    // 0x180678ecb: sub r8, r12
    r8 = v6804;

    // 0x180678ece: mov rcx, rdi
    rcx = v6389;

    // 0x180678edf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6351;

    // 0x180678efe: sub rdx, r12
    rdx = v6876;

    // 0x180678f01: mov r15, r12
    r15 = v6074;

    // 0x180678f0a: sub rdx, rdi
    rdx = v6917;

    // 0x180678f17: mov rax, qword ptr [rbp - 0x30]
    rax = v3406;

    // 0x180678f1b: mov r9, rax
    r9 = v6935;

    // 0x180678f1e: xor r9, rsi
    r9 = t2;

    // 0x180678f21: imul r9, rsi
    r9 = t3;

    // 0x180678f25: mov rcx, r9
    rcx = v6946;

    // 0x180678f28: shr rcx, 0x3c
    rcx = t4;

    // 0x180678f2c: mov r8, r9
    r8 = v6946;

    // 0x180678f2f: shr r8, 0x20
    r8 = t5;

    // 0x180678f33: shr r8, cl
    r8 = t6;

    // 0x180678f43: xor r8, r9
    r8 = t7;

    // 0x180678f46: imul r8, rsi
    r8 = t8;

    // 0x180678f54: mov r9, rax
    r9 = v6935;

    // 0x180678f57: xor r9, rsi
    r9 = t9;

    // 0x180678f5a: imul r9, rsi
    r9 = t10;

    // 0x180678f5e: mov rcx, r9
    rcx = v7007;

    // 0x180678f61: shr rcx, 0x3c
    rcx = t11;

    // 0x180678f65: mov r11, r9
    r11 = v7007;

    // 0x180678f68: shr r11, 0x20
    r11 = t12;

    // 0x180678f6c: shr r11, cl
    r11 = t13;

    // 0x180678f6f: xor r11, r9
    r11 = t14;

    // 0x180678f72: imul r11, rsi
    r11 = t15;

    // 0x180678f76: xor r8, r11
    r8 = t16;

    // 0x180678f83: xor rsi, r8
    rsi = t17;

    // 0x180678f90: mov rbx, rax
    rbx = v6935;

    // 0x180678f93: mov r10, rax
    r10 = v6935;

    // 0x180678f96: xor rbx, r9
    rbx = t18;

    // 0x180678f99: imul rbx, r9
    rbx = t19;

    // 0x180678f9d: mov rcx, rbx
    rcx = v7076;

    // 0x180678fa0: shr rcx, 0x3c
    rcx = t20;

    // 0x180678fa4: mov r8, rbx
    r8 = v7076;

    // 0x180678fa7: shr r8, 0x20
    r8 = t21;

    // 0x180678fab: shr r8, cl
    r8 = t22;

    // 0x180678fae: xor r8, rbx
    r8 = t23;

    // 0x180678fb1: imul r8, r9
    r8 = t24;

    // 0x180678fb5: xor r8, r11
    r8 = t25;

    // 0x180678fc2: xor rax, r9
    rax = t26;

    // 0x180678fc5: imul rax, r9
    rax = t27;

    // 0x180678fc9: mov rcx, rax
    rcx = v7132;

    // 0x180678fcc: shr rcx, 0x3c
    rcx = t28;

    // 0x180678fd0: mov rbx, rax
    rbx = v7132;

    // 0x180678fd3: shr rbx, 0x20
    rbx = t29;

    // 0x180678fd7: shr rbx, cl
    rbx = t30;

    // 0x180678fe4: xor rdx, r8
    rdx = t31;

    // 0x180678fe7: or rdx, rsi
    rdx = t32;

    // 0x180678fea: xor rbx, rax
    rbx = t33;

    // 0x180678fed: imul rbx, r9
    rbx = t34;

    // 0x180678ff1: xor rbx, r11
    rbx = t35;

    // 0x180678ffe: xor rcx, rbx
    rcx = t36;

    // 0x180679001: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6230;

    // 0x18067900c: imul r12, rsi
    r12 = v6977;

    // 0x180679010: mov r8, qword ptr [rbp - 8]
    r8 = v2828;

    // 0x180679017: mov r14, qword ptr [rbp - 0x70]
    r14 = v2809;

    // 0x180679025: mov r9, qword ptr [rbp - 0x48]
    r9 = v6389;

    // 0x180679029: lea rdi, [r15 + r9]
    rdi = v7252;

    // 0x180679037: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6629;

    // 0x18067903e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6884;

    // 0x180679042: sub r13, rbx
    r13 = v7277;

    // 0x18067905d: imul rax, rsi
    rax = v7305;

    // 0x180679068: or rcx, rdx
    rcx = t37;

    // 0x180679070: sete al
    rax = t38;

    // 0x180679073: and eax, r8d
    rax = t39;

    // 0x180679076: mov r8, rax
    r8 = v7353;

    // 0x180679087: mov rsi, r10
    rsi = v7067;

    // 0x18067908a: xor rsi, rax
    rsi = t40;

    // 0x18067908d: imul rsi, rax
    rsi = t41;

    // 0x180679091: mov rcx, rsi
    rcx = v7384;

    // 0x180679094: shr rcx, 0x3c
    rcx = t42;

    // 0x180679098: mov r10, rsi
    r10 = v7384;

    // 0x18067909b: shr r10, 0x20
    r10 = t43;

    // 0x18067909f: shr r10, cl
    r10 = t44;

    // 0x1806790a2: xor r10, rsi
    r10 = t45;

    // 0x1806790a5: imul r10, rax
    r10 = t46;

    // 0x1806790a9: xor r10, r11
    r10 = t47;

    // 0x1806790b3: mov rax, r10
    rax = v7424;

    // 0x1806790b6: sub rax, qword ptr [rbp - 0x50]
    rax = v7442;

    // 0x1806790ba: sub rax, r15
    rax = v7444;

    // 0x1806790bd: sub rax, r9
    rax = t48;

    // 0x1806790c0: sub rax, rdi
    rax = t49;

    // 0x1806790c3: sub rax, rbx
    rax = v7468;

    // 0x1806790c6: sub rax, r12
    rax = t50;

    // 0x1806790c9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7326;

    // 0x1806790d0: sub rax, rcx
    rax = t51;

    // 0x1806790dd: add r10, rax
    r10 = t52;

    // 0x1806790e0: imul r10, r8
    r10 = t53;

    // 0x1806790fb: mov r14, rcx
    r14 = v7492;

    // 0x1806790fe: sub r13, r10
    r13 = t54;

    // 0x18067910b: add r11, r13
    r11 = t55;

    // 0x180679118: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3393;

    // 0x18067911f: mov rax, rsi
    rax = v7565;

    // 0x180679122: xor rax, r9
    rax = t56;

    // 0x180679125: imul rax, r9
    rax = t57;

    // 0x180679129: mov rcx, rax
    rcx = v7576;

    // 0x18067912c: shr rcx, 0x3c
    rcx = t58;

    // 0x180679130: mov r8, rax
    r8 = v7576;

    // 0x180679133: shr r8, 0x20
    r8 = t59;

    // 0x180679137: shr r8, cl
    r8 = t60;

    // 0x18067913a: xor r8, rax
    r8 = t61;

    // 0x180679147: mov rdx, rsi
    rdx = v7565;

    // 0x18067914a: xor rdx, rdi
    rdx = t62;

    // 0x18067914d: imul rdx, rdi
    rdx = t63;

    // 0x180679151: mov rcx, rdx
    rcx = v7623;

    // 0x180679154: shr rcx, 0x3c
    rcx = t64;

    // 0x180679158: mov rax, rdx
    rax = v7623;

    // 0x18067915b: shr rax, 0x20
    rax = t65;

    // 0x18067915f: shr rax, cl
    rax = t66;

    // 0x180679162: imul r8, r9
    r8 = t67;

    // 0x180679166: xor rax, rdx
    rax = t68;

    // 0x180679169: imul rax, rdi
    rax = t69;

    // 0x18067916d: xor rax, r8
    rax = t70;

    // 0x18067917a: mov rdi, rsi
    rdi = v7565;

    // 0x18067917d: xor rdi, rdx
    rdi = t71;

    // 0x180679180: imul rdi, rdx
    rdi = t72;

    // 0x180679184: mov rcx, rdi
    rcx = v7685;

    // 0x180679187: shr rcx, 0x3c
    rcx = t73;

    // 0x18067918b: mov r9, rdi
    r9 = v7685;

    // 0x18067918e: shr r9, 0x20
    r9 = t74;

    // 0x180679192: shr r9, cl
    r9 = t75;

    // 0x18067919f: xor rcx, rax
    rcx = t76;

    // 0x1806791a2: xor r9, rdi
    r9 = t77;

    // 0x1806791a5: imul r9, rdx
    r9 = t78;

    // 0x1806791a9: xor r9, r8
    r9 = t79;

    // 0x1806791b6: xor rax, r9
    rax = t80;

    // 0x1806791b9: or rax, rcx
    rax = t81;

    // 0x1806791c6: mov rdi, rsi
    rdi = v7565;

    // 0x1806791c9: xor rdi, rdx
    rdi = t82;

    // 0x1806791cc: imul rdi, rdx
    rdi = t83;

    // 0x1806791d0: mov rcx, rdi
    rcx = v7768;

    // 0x1806791d3: shr rcx, 0x3c
    rcx = t84;

    // 0x1806791d7: mov r9, rdi
    r9 = v7768;

    // 0x1806791da: shr r9, 0x20
    r9 = t85;

    // 0x1806791de: shr r9, cl
    r9 = t86;

    // 0x1806791e1: xor r9, rdi
    r9 = t87;

    // 0x1806791e4: imul r9, rdx
    r9 = t88;

    // 0x1806791e8: xor r9, r8
    r9 = t89;

    // 0x1806791f5: xor rcx, r9
    rcx = t90;

    // 0x1806791f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2809;

    // 0x180679202: imul r11, rdx
    r11 = v7555;

    // 0x180679206: mov rbx, rdx
    rbx = v7833;

    // 0x180679212: or rcx, rax
    rcx = t91;

    // 0x180679215: sete dl
    rdx = t92;

    // 0x180679222: xor rsi, rdi
    rsi = t93;

    // 0x180679225: imul rsi, rdi
    rsi = t94;

    // 0x180679229: mov rcx, rsi
    rcx = v7877;

    // 0x18067922c: shr rcx, 0x3c
    rcx = t95;

    // 0x180679230: mov rax, rsi
    rax = v7877;

    // 0x180679233: shr rax, 0x20
    rax = t96;

    // 0x180679237: shr rax, cl
    rax = t97;

    // 0x18067923a: and r15d, edx
    r15 = t98;

    // 0x18067923d: xor rax, rsi
    rax = t99;

    // 0x180679240: imul rax, rdi
    rax = t100;

    // 0x180679244: xor rax, r8
    rax = t101;

    // 0x180679247: sub rax, qword ptr [rbp - 0x128]
    rax = v7925;

    // 0x18067924e: sub rax, qword ptr [rbp - 0x130]
    rax = v7932;

    // 0x180679255: sub rax, qword ptr [rbp - 0x110]
    rax = v7940;

    // 0x18067925c: sub rax, qword ptr [rbp - 0x48]
    rax = t102;

    // 0x180679260: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6629;

    // 0x180679264: sub rax, rdx
    rax = t103;

    // 0x180679267: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6884;

    // 0x18067926b: sub rax, rsi
    rax = v7966;

    // 0x18067926e: sub rax, r12
    rax = t104;

    // 0x180679271: sub rax, r14
    rax = t105;

    // 0x180679274: sub rax, r10
    rax = t106;

    // 0x180679277: sub rax, r11
    rax = t107;

    // 0x180679284: add rcx, rax
    rcx = t108;

    // 0x180679287: mov rax, qword ptr [rbp - 0x50]
    rax = v6268;

    // 0x18067928b: add rax, qword ptr [rbp - 0x100]
    rax = v3380;

    // 0x18067929c: add rax, rsi
    rax = v8044;

    // 0x1806792a5: add rax, r10
    rax = t109;

    // 0x1806792a8: add rax, r11
    rax = t110;

    // 0x1806792ab: mov rdx, rax
    rdx = v8084;

    // 0x1806792b8: add rax, rdx
    rax = t111;

    // 0x1806792bf: imul rcx, r15
    rcx = t112;

    // 0x1806792c3: add rax, rcx
    rax = t113;

    // 0x1806792ca: mov rax, rbx
    rax = v7839;

    // 0x1806792d1: or rax, r15
    rax = t114;

    // 0x1806792d4: or rax, qword ptr [rbp - 0x60]
    rax = t115;

    // 0x1806792dc: or rax, qword ptr [rbp - 0x38]
    rax = t116;

    // 0x1806792e0: or rax, qword ptr [rbp - 0x20]
    rax = v8172;

    // 0x1806792e4: or rax, qword ptr [rbp - 0x148]
    rax = t117;

    // 0x1806792f5: mov r8, qword ptr [rbp - 0x68]
    r8 = v3587;

    // 0x1806792f9: mov rdi, r8
    rdi = v8195;

    // 0x1806792fc: xor rdi, rsi
    rdi = v8193;

    // 0x180679303: mov rcx, rdi
    rcx = v8206;

    // 0x18067930a: mov rdx, rdi
    rdx = v8206;

    // 0x180679314: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4990;

    // 0x180679322: or rcx, rax
    rcx = t118;

    // 0x180679325: mov r11, rcx
    r11 = v8244;

    // 0x180679339: mov rdi, r8
    rdi = v8195;

    // 0x18067933c: xor rdi, rsi
    rdi = v8264;

    // 0x180679343: mov rcx, rdi
    rcx = v8275;

    // 0x18067934a: mov r10, rdi
    r10 = v8275;

    // 0x18067937c: mov r9, rcx
    r9 = v8344;

    // 0x18067937f: mov rax, qword ptr [rbp - 0x90]
    rax = v3497;

    // 0x180679386: and r9, rax
    r9 = t119;

    // 0x180679389: add r9, r9
    r9 = t120;

    // 0x18067938c: lea rdx, [rcx + rax]
    rdx = t121;

    // 0x180679390: mov rdi, rdx
    rdi = v8371;

    // 0x180679393: sub rdx, r9
    rdx = t122;

    // 0x180679396: mov rbx, rax
    rbx = v8354;

    // 0x180679399: mov r15, rax
    r15 = v8354;

    // 0x18067939c: shr rbx, 0x25
    rbx = t123;

    // 0x1806793a0: mov r12, rcx
    r12 = v8344;

    // 0x1806793a7: and ebx, ecx
    rbx = t124;

    // 0x1806793a9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3406;

    // 0x1806793ad: mov rax, qword ptr [rbp - 0xe0]
    rax = v5243;

    // 0x1806793b4: sub rcx, rax
    rcx = v8411;

    // 0x1806793b7: mov rsi, r11
    rsi = v8251;

    // 0x1806793ba: or rsi, qword ptr [rbp - 0x10]
    rsi = t125;

    // 0x1806793be: mov r8, qword ptr [rbp - 0x88]
    r8 = v4154;

    // 0x1806793c5: or rsi, r8
    rsi = t126;

    // 0x1806793c8: mov r11, qword ptr [rbp - 0x58]
    r11 = v5656;

    // 0x1806793cc: or rsi, r11
    rsi = v8434;

    // 0x1806793d6: imul rcx, rsi
    rcx = t127;

    // 0x1806793da: add rcx, rax
    rcx = v8461;

    // 0x1806793e1: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3102;

    // 0x1806793e8: mov rax, qword ptr [rbp - 0xa8]
    rax = v3432;

    // 0x1806793ef: sub rax, rsi
    rax = t128;

    // 0x1806793f2: mov rcx, r8
    rcx = v8432;

    // 0x1806793fc: or rcx, r11
    rcx = v8498;

    // 0x180679409: lea r14, [rax + r9]
    r14 = t129;

    // 0x18067940d: mov r8, rax
    r8 = v8488;

    // 0x180679410: imul r14, rcx
    r14 = v8514;

    // 0x180679414: mov r11, r15
    r11 = v8385;

    // 0x180679421: and r11, rax
    r11 = t130;

    // 0x180679424: and rdi, rax
    rdi = t131;

    // 0x180679427: shr r15, 0x26
    r15 = t132;

    // 0x180679432: adc r12d, r15d
    r12 = t133;

    // 0x180679435: and rdx, rax
    rdx = t134;

    // 0x18067943b: sbb r12d, ebx
    r12 = t135;

    // 0x18067943e: shl r12, 0x26
    r12 = t136;

    // 0x180679442: or r12, rdx
    r12 = t137;

    // 0x18067944c: lea rdx, [rsi + r14]
    rdx = t138;

    // 0x180679450: sub r12, rdx
    r12 = t139;

    // 0x180679453: lea rbx, [r12 + r9]
    rbx = t140;

    // 0x180679457: imul rbx, qword ptr [rbp - 0x28]
    rbx = v8630;

    // 0x18067945c: sub r8, r14
    r8 = t141;

    // 0x18067945f: sub r8, rbx
    r8 = t142;

    // 0x180679462: mov rax, qword ptr [rbp - 8]
    rax = v7907;

    // 0x180679466: or rax, qword ptr [rbp - 0x118]
    rax = t143;

    // 0x18067948f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6768;

    // 0x180679493: or rdi, qword ptr [rbp - 0x38]
    rdi = v3302;

    // 0x18067949b: lea r11, [r8 + r9]
    r11 = t144;

    // 0x18067949f: imul r11, rdi
    r11 = v8711;

    // 0x1806794a3: sub r9, r11
    r9 = t145;

    // 0x1806794a6: add r12, r9
    r12 = t146;

    // 0x1806794a9: add r8, r9
    r8 = t147;

    // 0x1806794ac: sub r9, rsi
    r9 = t148;

    // 0x1806794af: xor r13, qword ptr [rbp - 0x90]
    r13 = t149;

    // 0x1806794b6: add r9, r13
    r9 = t150;

    // 0x1806794b9: sub r9, r14
    r9 = t151;

    // 0x1806794bc: sub r12, rbx
    r12 = t152;

    // 0x1806794bf: sub r9, rbx
    r9 = t153;

    // 0x1806794c2: add rbx, rdx
    rbx = t154;

    // 0x1806794c5: add rbx, r11
    rbx = t155;

    // 0x1806794c8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7206;

    // 0x1806794cc: imul r12, rdi
    r12 = v8772;

    // 0x1806794d0: mov rdx, r8
    rdx = v8733;

    // 0x1806794d3: sub rdx, r12
    rdx = t156;

    // 0x1806794d6: sub r9, r12
    r9 = t157;

    // 0x1806794d9: add rbx, r12
    rbx = t158;

    // 0x1806794dc: mov r8, qword ptr [rbp - 0x18]
    r8 = v7313;

    // 0x1806794e0: or r8, qword ptr [rbp - 0x60]
    r8 = t159;

    // 0x1806794e4: imul rdx, r8
    rdx = t160;

    // 0x1806794ec: sub r9, rdx
    r9 = t161;

    // 0x1806794ef: add rbx, rdx
    rbx = t162;

    // 0x1806794fc: add r14, rbx
    r14 = t163;

    // 0x180679503: imul r9, rax
    r9 = t164;

    // 0x180679507: add r14, r9
    r14 = t165;

    // 0x18067950a: mov r12, qword ptr [rbp - 0x68]
    r12 = v3587;

    // 0x180679527: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3535;

    // 0x180679536: or r9, rdx
    r9 = v8915;

    // 0x180679539: mov r11, qword ptr [rbp - 0x198]
    r11 = v3445;

    // 0x180679540: sub r11, r9
    r11 = t166;

    // 0x180679543: imul rcx, r11
    rcx = v8956;

    // 0x180679547: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3393;

    // 0x18067954e: sub rsi, r9
    rsi = t167;

    // 0x180679551: sub rsi, rcx
    rsi = t168;

    // 0x180679554: sub r11, rcx
    r11 = t169;

    // 0x180679557: add rcx, r9
    rcx = t170;

    // 0x18067955a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6371;

    // 0x18067955e: mov rdx, rbx
    rdx = v9002;

    // 0x180679561: imul rdx, rsi
    rdx = v8978;

    // 0x180679565: add rcx, rdx
    rcx = t171;

    // 0x180679568: sub r11, rdx
    r11 = t172;

    // 0x18067956b: sub rsi, rdx
    rsi = t173;

    // 0x18067956e: mov rdx, r11
    rdx = v9018;

    // 0x180679571: imul rdx, qword ptr [rbp - 0x40]
    rdx = v9034;

    // 0x180679576: add rcx, rdx
    rcx = t174;

    // 0x180679579: sub rsi, rdx
    rsi = t175;

    // 0x18067957c: sub r11, rdx
    r11 = t176;

    // 0x18067957f: mov rdx, rsi
    rdx = v9048;

    // 0x180679582: imul rdx, rdi
    rdx = v9064;

    // 0x180679586: add rcx, rdx
    rcx = t177;

    // 0x180679589: sub r11, rdx
    r11 = t178;

    // 0x18067958c: sub rsi, rdx
    rsi = t179;

    // 0x18067958f: imul r11, r8
    r11 = t180;

    // 0x180679593: add rcx, r11
    rcx = t181;

    // 0x180679596: mov rdx, rsi
    rdx = v9086;

    // 0x180679599: sub rdx, r11
    rdx = t182;

    // 0x18067959c: imul rdx, rax
    rdx = t183;

    // 0x1806795a0: add rdx, rcx
    rdx = t184;

    // 0x1806795a3: mov rsi, rdx
    rsi = v9120;

    // 0x1806795a6: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3458;

    // 0x1806795ad: mov rdi, r12
    rdi = v8909;

    // 0x1806795b0: sub rdx, r12
    rdx = v9130;

    // 0x1806795b6: mov rax, qword ptr [rbp - 0x138]
    rax = v6170;

    // 0x1806795bd: or rax, qword ptr [rbp - 0x140]
    rax = v6083;

    // 0x1806795c8: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3280;

    // 0x1806795cf: or rcx, qword ptr [rbp - 0x1c0]
    rcx = v2962;

    // 0x1806795d6: or rcx, qword ptr [rbp - 0x1c8]
    rcx = v3147;

    // 0x1806795dd: or rcx, rax
    rcx = v9151;

    // 0x1806795e0: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2792;

    // 0x1806795e7: mov rax, qword ptr [rbp - 0x50]
    rax = v8119;

    // 0x1806795ef: mov rax, qword ptr [rbp - 0x30]
    rax = v8465;

    // 0x180679610: mov r11, qword ptr [rbp - 0x20]
    r11 = v6768;

    // 0x180679619: or rcx, qword ptr [rbp - 0x48]
    rcx = v8154;

    // 0x18067961d: imul rcx, rdx
    rcx = t185;

    // 0x180679621: add rcx, rdi
    rcx = v9262;

    // 0x180679636: mov rax, qword ptr [rbp - 0x70]
    rax = v2809;

    // 0x18067964a: xor rdx, qword ptr [rbp - 0x90]
    rdx = t186;

    // 0x180679651: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3471;

    // 0x180679658: sub rcx, rdx
    rcx = t187;

    // 0x18067965b: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t188;

    // 0x180679663: add rcx, rdx
    rcx = t189;

    // 0x18067967b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3484;

    // 0x180679682: sub rdx, rdi
    rdx = t190;

    // 0x18067968f: add rcx, rdx
    rcx = t191;

    // 0x180679692: mov rax, qword ptr [rbp - 0x160]
    rax = v5516;

    // 0x1806796a0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4527;

    // 0x1806796ae: or r14, qword ptr [rbp - 0x178]
    r14 = v9386;

    // 0x1806796bc: or r14, rax
    r14 = v9400;

    // 0x1806796d3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5106;

    // 0x1806796dd: mov r12, qword ptr [rbp - 0x88]
    r12 = v4154;

    // 0x1806796e7: imul r8, rcx
    r8 = v9367;

    // 0x1806796eb: sub rdx, rdi
    rdx = t192;

    // 0x1806796ee: sub rdx, r8
    rdx = t193;

    // 0x1806796fb: add rax, rdx
    rax = t194;

    // 0x1806796fe: mov rdx, rax
    rdx = v9474;

    // 0x180679701: imul rdx, rbx
    rdx = v9482;

    // 0x180679705: sub rcx, r8
    rcx = t195;

    // 0x180679708: sub rcx, rdx
    rcx = t196;

    // 0x18067970b: add r8, rdx
    r8 = t197;

    // 0x18067970e: sub rax, rdx
    rax = t198;

    // 0x180679711: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9496;

    // 0x180679716: add r8, rcx
    r8 = t199;

    // 0x180679719: sub rax, rcx
    rax = t200;

    // 0x18067971c: add rdi, r8
    rdi = t201;

    // 0x18067971f: neg r8
    r8 = t202;

    // 0x180679722: mov rcx, r8
    rcx = v9548;

    // 0x180679725: mov rbx, r11
    rbx = v9244;

    // 0x18067972c: add rdi, rcx
    rdi = v9540;

    // 0x18067972f: sub rax, rcx
    rax = v9532;

    // 0x180679732: sub r8, rcx
    r8 = v9548;

    // 0x180679735: mov r10, qword ptr [rbp - 0x10]
    r10 = v7206;

    // 0x180679739: imul rax, r10
    rax = v9572;

    // 0x18067973d: add rdi, rax
    rdi = t203;

    // 0x180679740: sub r8, rax
    r8 = t204;

    // 0x180679743: mov r14, qword ptr [rbp - 0x48]
    r14 = v8154;

    // 0x180679747: imul r8, r14
    r8 = t205;

    // 0x180679755: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5243;

    // 0x18067975c: mov r11, rsi
    r11 = v9618;

    // 0x18067975f: xor r11, rax
    r11 = v9616;

    // 0x180679766: mov rcx, r11
    rcx = v9629;

    // 0x18067976d: mov rdx, r11
    rdx = v9629;

    // 0x180679777: add r8, rdi
    r8 = t206;

    // 0x18067977a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x180679799: xor rsi, r11
    rsi = v9690;

    // 0x1806797a0: mov rcx, rsi
    rcx = v9699;

    // 0x1806797a7: mov rax, rsi
    rax = v9699;

    // 0x1806797d5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3587;

    // 0x1806797d9: add rcx, rdx
    rcx = v9757;

    // 0x1806797e9: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v2794;

    // 0x1806797f3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5313;

    // 0x1806797fe: add r11, r9
    r11 = v9784;

    // 0x180679816: or rdx, rcx
    rdx = v9777;

    // 0x18067982f: add r11, rcx
    r11 = v9800;

    // 0x180679832: add rcx, r9
    rcx = v9796;

    // 0x180679835: or r14, rbx
    r14 = v9610;

    // 0x180679838: or r14, r10
    r14 = t207;

    // 0x18067983b: or r14, qword ptr [rbp - 0xf8]
    r14 = t208;

    // 0x180679849: add r14, r11
    r14 = v9863;

    // 0x180679865: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3497;

    // 0x18067986c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8602;

    // 0x180679873: sub rdx, r8
    rdx = t209;

    // 0x180679876: or rcx, qword ptr [rbp - 0x18]
    rcx = v8838;

    // 0x18067987a: imul rcx, rdx
    rcx = t210;

    // 0x18067987e: sub r13, r8
    r13 = t211;

    // 0x180679881: sub r13, rcx
    r13 = t212;

    // 0x180679884: imul r13, qword ptr [rbp - 8]
    r13 = t213;

    // 0x180679889: add r13, rcx
    r13 = t214;

    // 0x18067988c: add r13, r8
    r13 = t215;

    // 0x180679896: mov r12, rdi
    r12 = v9666;

    // 0x180679899: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v3800;

    // 0x1806798a4: add rbx, qword ptr [rbp - 0x1e0]
    rbx = v3750;

    // 0x1806798b5: mov rdx, rbx
    rdx = v10039;

    // 0x1806798c6: mov r10, rsi
    r10 = v9794;

    // 0x1806798f1: add r9, rdx
    r9 = v10051;

    // 0x180679929: add r10, rax
    r10 = v10116;

    // 0x18067992f: add rbx, qword ptr [rbp - 0xa8]
    rbx = v8672;

    // 0x180679936: mov r14, qword ptr [rbp - 0x58]
    r14 = v5656;

    // 0x18067993e: add rbx, rdx
    rbx = v10134;

    // 0x180679941: sub rdx, r10
    rdx = v10110;

    // 0x180679944: mov r15, qword ptr [rbp - 0x88]
    r15 = v4154;

    // 0x18067994f: mov r13, qword ptr [rbp - 0x78]
    r13 = v8324;

    // 0x180679953: add r13, rax
    r13 = v10170;

    // 0x180679956: sub r13, r10
    r13 = v10172;

    // 0x180679959: sub r13, rdx
    r13 = v10180;

    // 0x180679969: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v2796;

    // 0x180679974: add rcx, rax
    rcx = v10114;

    // 0x180679977: add rax, r11
    rax = v10206;

    // 0x18067997a: add r9, r10
    r9 = v10144;

    // 0x18067997d: sub rcx, r10
    rcx = v10212;

    // 0x180679980: sub rax, r10
    rax = v10220;

    // 0x180679983: sub rbx, r10
    rbx = v10148;

    // 0x180679986: add r9, rdx
    r9 = v10166;

    // 0x180679989: sub rcx, rdx
    rcx = v10236;

    // 0x18067998c: sub rax, rdx
    rax = v10244;

    // 0x18067998f: mov r10, rbx
    r10 = v10252;

    // 0x180679992: sub r10, rdx
    r10 = v10284;

    // 0x180679995: mov rdx, r13
    rdx = v10198;

    // 0x180679998: imul rdx, qword ptr [rbp - 0x28]
    rdx = v10294;

    // 0x18067999d: add r9, rdx
    r9 = v10296;

    // 0x1806799ac: mov r11, qword ptr [rbp - 0x38]
    r11 = v3302;

    // 0x1806799b0: imul rcx, r11
    rcx = v10308;

    // 0x1806799c0: mov rcx, rax
    rcx = v10354;

    // 0x1806799c8: add r9, rcx
    r9 = v10380;

    // 0x1806799cb: sub r13, rcx
    r13 = v10362;

    // 0x1806799ce: sub rax, rcx
    rax = v10354;

    // 0x1806799d1: sub r10, rcx
    r10 = v10370;

    // 0x1806799d4: imul r13, qword ptr [rbp - 0x10]
    r13 = v10392;

    // 0x1806799d9: add r9, r13
    r9 = v10416;

    // 0x1806799e2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8838;

    // 0x1806799e6: imul rax, rbx
    rax = t216;

    // 0x1806799ea: add r9, rax
    r9 = t217;

    // 0x1806799ed: sub r10, rax
    r10 = t218;

    // 0x1806799f0: mov r13, qword ptr [rbp - 8]
    r13 = v8654;

    // 0x1806799f4: imul r10, r13
    r10 = t219;

    // 0x1806799f8: add r10, r9
    r10 = t220;

    // 0x1806799fb: mov rsi, r12
    rsi = v10028;

    // 0x180679a10: mov r10, qword ptr [rbp - 0x188]
    r10 = v5794;

    // 0x180679a1a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9407;

    // 0x180679a24: imul rcx, rax
    rcx = v10497;

    // 0x180679a28: mov rax, qword ptr [rbp - 0x80]
    rax = v6351;

    // 0x180679a32: mov r12, rcx
    r12 = v10514;

    // 0x180679a35: mov rcx, rax
    rcx = v10528;

    // 0x180679a5d: mov r9, qword ptr [rbp - 0x100]
    r9 = v3380;

    // 0x180679a64: sub rcx, rax
    rcx = v10571;

    // 0x180679a7d: add r10, rax
    r10 = v10615;

    // 0x180679a8d: imul rdx, rbx
    rdx = t221;

    // 0x180679a91: add rax, rdx
    rax = t222;

    // 0x180679aa5: add rax, qword ptr [rbp - 0x150]
    rax = t223;

    // 0x180679aac: imul rax, qword ptr [rbp - 0x60]
    rax = t224;

    // 0x180679ab1: mov rbx, qword ptr [rbp - 0x1e8]
    rbx = v3419;

    // 0x180679ac8: add rcx, rax
    rcx = t225;

    // 0x180679ad2: mov r12, rsi
    r12 = v10480;

    // 0x180679adf: add rax, r8
    rax = v10719;

    // 0x180679ae6: sub r8, rax
    r8 = v10065;

    // 0x180679ae9: mov r14, r15
    r14 = v10164;

    // 0x180679af0: sub r8, r14
    r8 = v10733;

    // 0x180679afd: lea rcx, [r8 + r9]
    rcx = v10755;

    // 0x180679b01: imul rcx, qword ptr [rbp - 0x28]
    rcx = v10757;

    // 0x180679b09: mov rdx, r8
    rdx = v10763;

    // 0x180679b0c: imul rdx, r11
    rdx = v10771;

    // 0x180679b1d: add rsi, r8
    rsi = v10785;

    // 0x180679b25: sub r8, rsi
    r8 = v10777;

    // 0x180679b28: lea r10, [r8 + r9]
    r10 = v10755;

    // 0x180679b2c: imul r10, qword ptr [rbp - 0x10]
    r10 = v10807;

    // 0x180679b41: imul r11, qword ptr [rbp - 0x18]
    r11 = t226;

    // 0x180679b46: sub r8, r11
    r8 = t227;

    // 0x180679b49: add r8, r9
    r8 = t228;

    // 0x180679b4c: imul r8, r13
    r8 = t229;

    // 0x180679b50: add rdi, rbx
    rdi = v10678;

    // 0x180679b53: add rdi, rax
    rdi = v10855;

    // 0x180679b56: add rdi, r14
    rdi = v10863;

    // 0x180679b5f: add rdi, rsi
    rdi = v10887;

    // 0x180679b65: add rdi, r11
    rdi = t230;

    // 0x180679b68: add rdi, r8
    rdi = t231;

    // 0x180679b75: add rax, rdi
    rax = t232;

    // 0x180679b78: add rax, qword ptr [rbp - 0x50]
    rax = t233;

    // 0x180679b83: pop rbp
    rbp = v2057;

    // 0x1803c802b: mov rsp, r12
    rsp = v10717;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9198;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8901;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9128;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9266;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9327;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9658;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9912;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10009;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10472;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v10985;

    // 0x180198970: mov r8, rcx
    r8 = v10985;

    // 0x180198973: imul r8, rax
    r8 = t234;

    // 0x180198977: mov r14, r8
    r14 = v11123;

    // 0x18019897a: shr r14, 0x20
    r14 = t235;

    // 0x18019897e: mov rcx, r8
    rcx = v11123;

    // 0x180198981: shr rcx, 0x3c
    rcx = t236;

    // 0x180198985: shr r14, cl
    r14 = t237;

    // 0x180198988: mov rsi, rdx
    rsi = v10987;

    // 0x18019898b: xor r14, r8
    r14 = t238;

    // 0x18019898e: imul r14, rax
    r14 = t239;

    // 0x180198992: xor r14, rdi
    r14 = t240;

    // 0x18019899f: imul rax, r14
    rax = t241;

    // 0x1801989aa: neg rax
    rax = t242;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t243;

    // 0x1801989c6: neg rax
    rax = t244;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t245;

    // 0x1801989e2: neg rax
    rax = t246;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t247;

    // 0x180198a01: xor r8, rdi
    r8 = t248;

    // 0x180198a04: xor r8, rax
    r8 = t249;

    // 0x180198a11: imul rax, r14
    rax = t250;

    // 0x180198a1c: sub r9, rax
    r9 = t251;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee7f = t259;
    *(uint8_t*)0x7fff001fee7e = t260;
    *(uint8_t*)0x7fff001fee7d = t261;
    *(uint8_t*)0x7fff001fee7c = t262;
    *(uint8_t*)0x7fff001fee7b = t263;
    *(uint8_t*)0x7fff001fee7a = t264;
    *(uint8_t*)0x7fff001fee79 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t280;
    *(uint8_t*)0x7fff001feec6 = t281;
    *(uint8_t*)0x7fff001feec5 = t282;
    *(uint8_t*)0x7fff001feec4 = t283;
    *(uint8_t*)0x7fff001feec3 = t284;
    *(uint8_t*)0x7fff001feec2 = t285;
    *(uint8_t*)0x7fff001feec1 = t286;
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
    *(uint8_t*)0x7fff001feee7 = t287;
    *(uint8_t*)0x7fff001feee6 = t288;
    *(uint8_t*)0x7fff001feee5 = t289;
    *(uint8_t*)0x7fff001feee4 = t290;
    *(uint8_t*)0x7fff001feee3 = t291;
    *(uint8_t*)0x7fff001feee2 = t292;
    *(uint8_t*)0x7fff001feee1 = t293;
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
    *(uint8_t*)0x7fff001feeff = t294;
    *(uint8_t*)0x7fff001feefe = t295;
    *(uint8_t*)0x7fff001feefd = t296;
    *(uint8_t*)0x7fff001feefc = t297;
    *(uint8_t*)0x7fff001feefb = t298;
    *(uint8_t*)0x7fff001feefa = t299;
    *(uint8_t*)0x7fff001feef9 = t300;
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
    *(uint8_t*)0x7fff001fef0f = t301;
    *(uint8_t*)0x7fff001fef0e = t302;
    *(uint8_t*)0x7fff001fef0d = t303;
    *(uint8_t*)0x7fff001fef0c = t304;
    *(uint8_t*)0x7fff001fef0b = t305;
    *(uint8_t*)0x7fff001fef0a = t306;
    *(uint8_t*)0x7fff001fef09 = t307;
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
    *(uint8_t*)0x7fff001fef37 = t308;
    *(uint8_t*)0x7fff001fef36 = t309;
    *(uint8_t*)0x7fff001fef35 = t310;
    *(uint8_t*)0x7fff001fef34 = t311;
    *(uint8_t*)0x7fff001fef33 = t312;
    *(uint8_t*)0x7fff001fef32 = t313;
    *(uint8_t*)0x7fff001fef31 = t314;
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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef7f = t322;
    *(uint8_t*)0x7fff001fef7e = t323;
    *(uint8_t*)0x7fff001fef7d = t324;
    *(uint8_t*)0x7fff001fef7c = t325;
    *(uint8_t*)0x7fff001fef7b = t326;
    *(uint8_t*)0x7fff001fef7a = t327;
    *(uint8_t*)0x7fff001fef79 = t328;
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
    *(uint8_t*)0x7fff001fefbf = t329;
    *(uint8_t*)0x7fff001fefbe = t330;
    *(uint8_t*)0x7fff001fefbd = t331;
    *(uint8_t*)0x7fff001fefbc = t332;
    *(uint8_t*)0x7fff001fefbb = t333;
    *(uint8_t*)0x7fff001fefba = t334;
    *(uint8_t*)0x7fff001fefb9 = t335;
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

    // 0x1803b74e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181588dd7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181588de8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18067820e: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18067822c: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v2796;

    // 0x180678247: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x74aef2d200ba2c4c;

    // 0x18067824d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2828;

    // 0x1806782cf: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v2962;

    // 0x1806782e6: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2889;

    // 0x18067830b: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x60;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x4;
    *(uint64_t*)0x7fff001fec60 = v2794;

    // 0x180678327: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xf7;
    *(uint8_t*)0x7fff001fedc6 = 0xd3;
    *(uint8_t*)0x7fff001fedc5 = 0x88;
    *(uint8_t*)0x7fff001fedc4 = 0xd7;
    *(uint8_t*)0x7fff001fedc3 = 0x95;
    *(uint8_t*)0x7fff001fedc2 = 0x72;
    *(uint8_t*)0x7fff001fedc1 = 0xd2;
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x18067832e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x18067833c: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t336;
    *(uint8_t*)0x7fff001feca6 = t337;
    *(uint8_t*)0x7fff001feca5 = t338;
    *(uint8_t*)0x7fff001feca4 = t339;
    *(uint8_t*)0x7fff001feca3 = t340;
    *(uint8_t*)0x7fff001feca2 = t341;
    *(uint8_t*)0x7fff001feca1 = t342;
    *(uint64_t*)0x7fff001feca0 = v3102;

    // 0x18067834d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2958;

    // 0x18067835e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3147;

    // 0x1806783d7: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3280;

    // 0x1806783ff: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3302;

    // 0x18067841a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe3;
    *(uint8_t*)0x7fff001fed36 = 0xe4;
    *(uint8_t*)0x7fff001fed35 = 0x40;
    *(uint8_t*)0x7fff001fed34 = 0xaa;
    *(uint8_t*)0x7fff001fed33 = 0x4d;
    *(uint8_t*)0x7fff001fed32 = 0x33;
    *(uint8_t*)0x7fff001fed31 = 0x58;
    *(uint64_t*)0x7fff001fed30 = v3380;

    // 0x180678425: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t343;
    *(uint8_t*)0x7fff001fed4e = t344;
    *(uint8_t*)0x7fff001fed4d = t345;
    *(uint8_t*)0x7fff001fed4c = t346;
    *(uint8_t*)0x7fff001fed4b = t347;
    *(uint8_t*)0x7fff001fed4a = t348;
    *(uint8_t*)0x7fff001fed49 = t349;
    *(uint64_t*)0x7fff001fed48 = v3393;

    // 0x180678430: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t350;
    *(uint8_t*)0x7fff001fee06 = t351;
    *(uint8_t*)0x7fff001fee05 = t352;
    *(uint8_t*)0x7fff001fee04 = t353;
    *(uint8_t*)0x7fff001fee03 = t354;
    *(uint8_t*)0x7fff001fee02 = t355;
    *(uint8_t*)0x7fff001fee01 = t356;
    *(uint64_t*)0x7fff001fee00 = v3406;

    // 0x180678438: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x7f;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0xb6;
    *(uint64_t*)0x7fff001fec48 = v3419;

    // 0x180678443: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t357;
    *(uint8_t*)0x7fff001fed8e = t358;
    *(uint8_t*)0x7fff001fed8d = t359;
    *(uint8_t*)0x7fff001fed8c = t360;
    *(uint8_t*)0x7fff001fed8b = t361;
    *(uint8_t*)0x7fff001fed8a = t362;
    *(uint8_t*)0x7fff001fed89 = t363;
    *(uint64_t*)0x7fff001fed88 = v3432;

    // 0x180678451: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t364;
    *(uint8_t*)0x7fff001fec9e = t365;
    *(uint8_t*)0x7fff001fec9d = t366;
    *(uint8_t*)0x7fff001fec9c = t367;
    *(uint8_t*)0x7fff001fec9b = t368;
    *(uint8_t*)0x7fff001fec9a = t369;
    *(uint8_t*)0x7fff001fec99 = t370;
    *(uint64_t*)0x7fff001fec98 = v3445;

    // 0x18067845f: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t371;
    *(uint8_t*)0x7fff001fec96 = t372;
    *(uint8_t*)0x7fff001fec95 = t373;
    *(uint8_t*)0x7fff001fec94 = t374;
    *(uint8_t*)0x7fff001fec93 = t375;
    *(uint8_t*)0x7fff001fec92 = t376;
    *(uint8_t*)0x7fff001fec91 = t377;
    *(uint64_t*)0x7fff001fec90 = v3458;

    // 0x18067846d: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t378;
    *(uint8_t*)0x7fff001fec8e = t379;
    *(uint8_t*)0x7fff001fec8d = t380;
    *(uint8_t*)0x7fff001fec8c = t381;
    *(uint8_t*)0x7fff001fec8b = t382;
    *(uint8_t*)0x7fff001fec8a = t383;
    *(uint8_t*)0x7fff001fec89 = t384;
    *(uint64_t*)0x7fff001fec88 = v3471;

    // 0x18067847b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t385;
    *(uint8_t*)0x7fff001fec7e = t386;
    *(uint8_t*)0x7fff001fec7d = t387;
    *(uint8_t*)0x7fff001fec7c = t388;
    *(uint8_t*)0x7fff001fec7b = t389;
    *(uint8_t*)0x7fff001fec7a = t390;
    *(uint8_t*)0x7fff001fec79 = t391;
    *(uint64_t*)0x7fff001fec78 = v3484;

    // 0x180678489: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t392;
    *(uint8_t*)0x7fff001feda6 = t393;
    *(uint8_t*)0x7fff001feda5 = t394;
    *(uint8_t*)0x7fff001feda4 = t395;
    *(uint8_t*)0x7fff001feda3 = t396;
    *(uint8_t*)0x7fff001feda2 = t397;
    *(uint8_t*)0x7fff001feda1 = t398;
    *(uint64_t*)0x7fff001feda0 = v3497;

    // 0x1806784cd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3550;

    // 0x1806784e9: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3514;

    // 0x1806784f6: cmp rcx, rax
    *(bytes<0>*)<sym> = v3612;

    // 0x1806784ff: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3535;

    // 0x180678509: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18067851a: cmp rdi, rcx
    *(bytes<0>*)<sym> = v3684;

    // 0x18067853a: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3750;

    // 0x180678541: cmp r9, rsi
    *(bytes<0>*)<sym> = v3750;

    // 0x180678548: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180678553: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3800;

    // 0x180678666: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4154;

    // 0x180678677: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4167;

    // 0x180678685: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3587;

    // 0x1806786b1: cmp rdx, r13
    *(bytes<0>*)<sym> = v4238;

    // 0x18067873c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4409;

    // 0x180678746: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4427;

    // 0x18067878b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4509;

    // 0x180678795: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4527;

    // 0x1806787a9: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4232;

    // 0x1806787e5: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4622;

    // 0x18067882a: cmp rax, r13
    *(bytes<0>*)<sym> = v4700;

    // 0x180678837: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4725;

    // 0x1806788c5: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4903;

    // 0x18067890d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4990;

    // 0x180678955: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb60a556e0343225f;

    // 0x180678966: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5093;

    // 0x180678970: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5106;

    // 0x1806789df: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5243;

    // 0x180678a19: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5313;

    // 0x180678a73: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5429;

    // 0x180678abb: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5516;

    // 0x180678b01: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf80029cb294fd9ca;

    // 0x180678b08: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5611;

    // 0x180678b28: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5656;

    // 0x180678b8e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x8f;
    *(uint8_t*)0x7fff001fecae = 0x5f;
    *(uint8_t*)0x7fff001fecad = 0xa;
    *(uint8_t*)0x7fff001fecac = 0xab;
    *(uint8_t*)0x7fff001fecab = 0x6c;
    *(uint8_t*)0x7fff001fecaa = 0x4e;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v5794;

    // 0x180678b9b: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5404;

    // 0x180678c64: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6037;

    // 0x180678c8e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6083;

    // 0x180678cd6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6170;

    // 0x180678d0a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6230;

    // 0x180678d65: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x19;
    *(uint8_t*)0x7fff001fedb6 = 0x3c;
    *(uint8_t*)0x7fff001fedb5 = 0x70;
    *(uint8_t*)0x7fff001fedb4 = 0x2e;
    *(uint8_t*)0x7fff001fedb3 = 0x79;
    *(uint8_t*)0x7fff001fedb2 = 0x35;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v6351;

    // 0x180678d6f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6371;

    // 0x180678d80: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6268;

    // 0x180678e88: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6c12de4fef9e19b0;

    // 0x180678eba: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6768;

    // 0x180678ed1: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6389;

    // 0x180678ed8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6629;

    // 0x180678efa: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6884;

    // 0x180679008: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7206;

    // 0x18067901e: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6907;

    // 0x18067902d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x94;
    *(uint8_t*)0x7fff001fed16 = 0x3c;
    *(uint8_t*)0x7fff001fed15 = 0xf8;
    *(uint8_t*)0x7fff001fed14 = 0x76;
    *(uint8_t*)0x7fff001fed13 = 0x3f;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v7254;

    // 0x180679059: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7313;

    // 0x180679061: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x5c;
    *(uint8_t*)0x7fff001fed2e = 0xe0;
    *(uint8_t*)0x7fff001fed2d = 0x37;
    *(uint8_t*)0x7fff001fed2c = 0x15;
    *(uint8_t*)0x7fff001fed2b = 0xfc;
    *(uint8_t*)0x7fff001fed2a = 0x6a;
    *(uint8_t*)0x7fff001fed29 = 0x37;
    *(uint64_t*)0x7fff001fed28 = v7326;

    // 0x180679073: and eax, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x180679079: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t400;
    *(uint8_t*)0x7fff001fedd6 = t401;
    *(uint8_t*)0x7fff001fedd5 = t402;
    *(uint8_t*)0x7fff001fedd4 = t403;
    *(uint8_t*)0x7fff001fedd3 = t404;
    *(uint8_t*)0x7fff001fedd2 = t405;
    *(uint8_t*)0x7fff001fedd1 = t406;
    *(uint64_t*)0x7fff001fedd0 = v7353;

    // 0x1806790ac: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t407;
    *(uint8_t*)0x7fff001fece6 = t408;
    *(uint8_t*)0x7fff001fece5 = t409;
    *(uint8_t*)0x7fff001fece4 = t410;
    *(uint8_t*)0x7fff001fece3 = t411;
    *(uint8_t*)0x7fff001fece2 = t412;
    *(uint8_t*)0x7fff001fece1 = t413;
    *(uint64_t*)0x7fff001fece0 = v7424;

    // 0x1806790f1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ae5af7d1ecc8ea6;

    // 0x180679209: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7833;

    // 0x18067923a: and r15d, edx
    *(bytes<0>*)<sym> = t414;

    // 0x1806792bb: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t415;
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2d = t417;
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2b = t419;
    *(uint8_t*)0x7fff001fee2a = t420;
    *(uint8_t*)0x7fff001fee29 = t421;
    *(uint64_t*)0x7fff001fee28 = v7907;

    // 0x1806792c6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t422;
    *(uint8_t*)0x7fff001fede6 = t423;
    *(uint8_t*)0x7fff001fede5 = t424;
    *(uint8_t*)0x7fff001fede4 = t425;
    *(uint8_t*)0x7fff001fede3 = t426;
    *(uint8_t*)0x7fff001fede2 = t427;
    *(uint8_t*)0x7fff001fede1 = t428;
    *(uint64_t*)0x7fff001fede0 = v8119;

    // 0x1806792d8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t429;
    *(uint8_t*)0x7fff001fedee = t430;
    *(uint8_t*)0x7fff001feded = t431;
    *(uint8_t*)0x7fff001fedec = t432;
    *(uint8_t*)0x7fff001fedeb = t433;
    *(uint8_t*)0x7fff001fedea = t434;
    *(uint8_t*)0x7fff001fede9 = t435;
    *(uint64_t*)0x7fff001fede8 = v8154;

    // 0x18067936b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x37;
    *(uint8_t*)0x7fff001fedbe = 0xd5;
    *(uint8_t*)0x7fff001fedbd = 0x34;
    *(uint8_t*)0x7fff001fedbc = 0x8d;
    *(uint8_t*)0x7fff001fedbb = 0x41;
    *(uint8_t*)0x7fff001fedba = 0x2c;
    *(uint8_t*)0x7fff001fedb9 = 0x9f;
    *(uint64_t*)0x7fff001fedb8 = v8324;

    // 0x1806793a7: and ebx, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x1806793cf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t437;
    *(uint8_t*)0x7fff001fed86 = t438;
    *(uint8_t*)0x7fff001fed85 = t439;
    *(uint8_t*)0x7fff001fed84 = t440;
    *(uint8_t*)0x7fff001fed83 = t441;
    *(uint8_t*)0x7fff001fed82 = t442;
    *(uint8_t*)0x7fff001fed81 = t443;
    *(uint64_t*)0x7fff001fed80 = v8443;

    // 0x1806793dd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t444;
    *(uint8_t*)0x7fff001fee06 = t445;
    *(uint8_t*)0x7fff001fee05 = t446;
    *(uint8_t*)0x7fff001fee04 = t447;
    *(uint8_t*)0x7fff001fee03 = t448;
    *(uint8_t*)0x7fff001fee02 = t449;
    *(uint8_t*)0x7fff001fee01 = t450;
    *(uint64_t*)0x7fff001fee00 = v8465;

    // 0x18067942f: cmp rdi, r11
    *(bytes<0>*)<sym> = t451;

    // 0x180679432: adc r12d, r15d
    *(bytes<0>*)<sym> = t452;

    // 0x180679438: cmp rdi, rdx
    *(bytes<0>*)<sym> = t453;

    // 0x18067943b: sbb r12d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x180679445: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t455;
    *(uint8_t*)0x7fff001fed96 = t456;
    *(uint8_t*)0x7fff001fed95 = t457;
    *(uint8_t*)0x7fff001fed94 = t458;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v8602;

    // 0x180679488: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x24;
    *(uint8_t*)0x7fff001fed8e = 0x61;
    *(uint8_t*)0x7fff001fed8d = 0xce;
    *(uint8_t*)0x7fff001fed8c = 0xb5;
    *(uint8_t*)0x7fff001fed8b = 0x5c;
    *(uint8_t*)0x7fff001fed8a = 0xb9;
    *(uint8_t*)0x7fff001fed89 = 0xdb;
    *(uint64_t*)0x7fff001fed88 = v8672;

    // 0x180679497: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8693;

    // 0x1806794e8: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t462;
    *(uint8_t*)0x7fff001fee1e = t463;
    *(uint8_t*)0x7fff001fee1d = t464;
    *(uint8_t*)0x7fff001fee1c = t465;
    *(uint8_t*)0x7fff001fee1b = t466;
    *(uint8_t*)0x7fff001fee1a = t467;
    *(uint8_t*)0x7fff001fee19 = t468;
    *(uint64_t*)0x7fff001fee18 = v8838;

    // 0x1806794ff: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t469;
    *(uint8_t*)0x7fff001fee2e = t470;
    *(uint8_t*)0x7fff001fee2d = t471;
    *(uint8_t*)0x7fff001fee2c = t472;
    *(uint8_t*)0x7fff001fee2b = t473;
    *(uint8_t*)0x7fff001fee2a = t474;
    *(uint8_t*)0x7fff001fee29 = t475;
    *(uint64_t*)0x7fff001fee28 = v8654;

    // 0x180679520: cmp rdx, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = v8915;

    // 0x1806795eb: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t476;
    *(uint8_t*)0x7fff001fee46 = t477;
    *(uint8_t*)0x7fff001fee45 = t478;
    *(uint8_t*)0x7fff001fee44 = t479;
    *(uint8_t*)0x7fff001fee43 = t480;
    *(uint8_t*)0x7fff001fee42 = t481;
    *(uint8_t*)0x7fff001fee41 = t482;
    *(uint64_t*)0x7fff001fee40 = v9185;

    // 0x1806795f3: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t483;
    *(uint8_t*)0x7fff001fee7e = t484;
    *(uint8_t*)0x7fff001fee7d = t485;
    *(uint8_t*)0x7fff001fee7c = t486;
    *(uint8_t*)0x7fff001fee7b = t487;
    *(uint8_t*)0x7fff001fee7a = t488;
    *(uint8_t*)0x7fff001fee79 = t489;
    *(uint64_t*)0x7fff001fee78 = v9198;

    // 0x1806795f8: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t490;
    *(uint8_t*)0x7fff001feebe = t491;
    *(uint8_t*)0x7fff001feebd = t492;
    *(uint8_t*)0x7fff001feebc = t493;
    *(uint8_t*)0x7fff001feebb = t494;
    *(uint8_t*)0x7fff001feeba = t495;
    *(uint8_t*)0x7fff001feeb9 = t496;
    *(uint64_t*)0x7fff001feeb8 = v8901;

    // 0x1806795fd: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t497;
    *(uint8_t*)0x7fff001feec6 = t498;
    *(uint8_t*)0x7fff001feec5 = t499;
    *(uint8_t*)0x7fff001feec4 = t500;
    *(uint8_t*)0x7fff001feec3 = t501;
    *(uint8_t*)0x7fff001feec2 = t502;
    *(uint8_t*)0x7fff001feec1 = t503;
    *(uint64_t*)0x7fff001feec0 = v9128;

    // 0x18067960d: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180679624: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t504;
    *(uint8_t*)0x7fff001feefe = t505;
    *(uint8_t*)0x7fff001feefd = t506;
    *(uint8_t*)0x7fff001feefc = t507;
    *(uint8_t*)0x7fff001feefb = t508;
    *(uint8_t*)0x7fff001feefa = t509;
    *(uint8_t*)0x7fff001feef9 = t510;
    *(uint64_t*)0x7fff001feef8 = v9266;

    // 0x180679666: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t511;
    *(uint8_t*)0x7fff001fef0e = t512;
    *(uint8_t*)0x7fff001fef0d = t513;
    *(uint8_t*)0x7fff001fef0c = t514;
    *(uint8_t*)0x7fff001fef0b = t515;
    *(uint8_t*)0x7fff001fef0a = t516;
    *(uint8_t*)0x7fff001fef09 = t517;
    *(uint64_t*)0x7fff001fef08 = v9327;

    // 0x1806796bf: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9407;

    // 0x180679781: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v9658;

    // 0x180679805: cmp rcx, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = v9777;

    // 0x18067984c: mov qword ptr [rdi + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9912;

    // 0x18067988f: mov qword ptr [rdi + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t525;
    *(uint8_t*)0x7fff001fef66 = t526;
    *(uint8_t*)0x7fff001fef65 = t527;
    *(uint8_t*)0x7fff001fef64 = t528;
    *(uint8_t*)0x7fff001fef63 = t529;
    *(uint8_t*)0x7fff001fef62 = t530;
    *(uint8_t*)0x7fff001fef61 = t531;
    *(uint64_t*)0x7fff001fef60 = v10009;

    // 0x1806799fe: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t532;
    *(uint8_t*)0x7fff001fefb6 = t533;
    *(uint8_t*)0x7fff001fefb5 = t534;
    *(uint8_t*)0x7fff001fefb4 = t535;
    *(uint8_t*)0x7fff001fefb3 = t536;
    *(uint8_t*)0x7fff001fefb2 = t537;
    *(uint8_t*)0x7fff001fefb1 = t538;
    *(uint64_t*)0x7fff001fefb0 = v10472;

    // 0x180679a94: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t539;
    *(uint8_t*)0x7fff001fefde = t540;
    *(uint8_t*)0x7fff001fefdd = t541;
    *(uint8_t*)0x7fff001fefdc = t542;
    *(uint8_t*)0x7fff001fefdb = t543;
    *(uint8_t*)0x7fff001fefda = t544;
    *(uint8_t*)0x7fff001fefd9 = t545;
    *(uint64_t*)0x7fff001fefd8 = v10645;

    // 0x180679acb: mov qword ptr [rsi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t546;
    *(uint8_t*)0x7fff001fefe6 = t547;
    *(uint8_t*)0x7fff001fefe5 = t548;
    *(uint8_t*)0x7fff001fefe4 = t549;
    *(uint8_t*)0x7fff001fefe3 = t550;
    *(uint8_t*)0x7fff001fefe2 = t551;
    *(uint8_t*)0x7fff001fefe1 = t552;
    *(uint64_t*)0x7fff001fefe0 = v10698;

    // 0x1803c802e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8033;

    // 0x1803c803b: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x1803c8040;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t553;
    *(uint8_t*)0x7fff001feff6 = t554;
    *(uint8_t*)0x7fff001feff5 = t555;
    *(uint8_t*)0x7fff001feff4 = t556;
    *(uint8_t*)0x7fff001feff3 = t557;
    *(uint8_t*)0x7fff001feff2 = t558;
    *(uint8_t*)0x7fff001feff1 = t559;
    *(uint64_t*)0x7fff001feff0 = v10993;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t560;
    *(uint8_t*)0x7fff001fefee = t561;
    *(uint8_t*)0x7fff001fefed = t562;
    *(uint8_t*)0x7fff001fefec = t563;
    *(uint8_t*)0x7fff001fefeb = t564;
    *(uint8_t*)0x7fff001fefea = t565;
    *(uint8_t*)0x7fff001fefe9 = t566;
    *(uint64_t*)0x7fff001fefe8 = v10997;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t567;
    *(uint8_t*)0x7fff001fefe6 = t568;
    *(uint8_t*)0x7fff001fefe5 = t569;
    *(uint8_t*)0x7fff001fefe4 = t570;
    *(uint8_t*)0x7fff001fefe3 = t571;
    *(uint8_t*)0x7fff001fefe2 = t572;
    *(uint8_t*)0x7fff001fefe1 = t573;
    *(uint64_t*)0x7fff001fefe0 = v11013;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v10971;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t581;
    *(uint8_t*)0x7fff001fefd6 = t582;
    *(uint8_t*)0x7fff001fefd5 = t583;
    *(uint8_t*)0x7fff001fefd4 = t584;
    *(uint8_t*)0x7fff001fefd3 = t585;
    *(uint8_t*)0x7fff001fefd2 = t586;
    *(uint8_t*)0x7fff001fefd1 = t587;
    *(uint64_t*)0x7fff001fefd0 = v11005;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x50ab8a1ddaf6fd8e: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t588;
    *(uint8_t*)0x2f965d4f2641098 = t588;

    // 0x50ab8a1ddaf6fd90: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t589;
    *(uint8_t*)0x2f965d4f2641098 = t589;

    // 0x50ab8a1ddaf6fd92: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t590;
    *(uint8_t*)0x2f965d4f2641098 = t590;

    // 0x50ab8a1ddaf6fd94: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t591;
    *(uint8_t*)0x2f965d4f2641098 = t591;

    // 0x50ab8a1ddaf6fd96: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t592;
    *(uint8_t*)0x2f965d4f2641098 = t592;

    // 0x50ab8a1ddaf6fd98: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t593;
    *(uint8_t*)0x2f965d4f2641098 = t593;

    // 0x50ab8a1ddaf6fd9a: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t594;
    *(uint8_t*)0x2f965d4f2641098 = t594;

    // 0x50ab8a1ddaf6fd9c: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t595;
    *(uint8_t*)0x2f965d4f2641098 = t595;

    // 0x50ab8a1ddaf6fd9e: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t596;
    *(uint8_t*)0x2f965d4f2641098 = t596;

    // 0x50ab8a1ddaf6fda0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t597;
    *(uint8_t*)0x2f965d4f2641098 = t597;

    // 0x50ab8a1ddaf6fda2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t598;
    *(uint8_t*)0x2f965d4f2641098 = t598;

    // 0x50ab8a1ddaf6fda4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t599;
    *(uint8_t*)0x2f965d4f2641098 = t599;

    // 0x50ab8a1ddaf6fda6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t600;
    *(uint8_t*)0x2f965d4f2641098 = t600;

    // 0x50ab8a1ddaf6fda8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t601;
    *(uint8_t*)0x2f965d4f2641098 = t601;

    // 0x50ab8a1ddaf6fdaa: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t602;
    *(uint8_t*)0x2f965d4f2641098 = t602;

    // 0x50ab8a1ddaf6fdac: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t603;
    *(uint8_t*)0x2f965d4f2641098 = t603;

    // 0x50ab8a1ddaf6fdae: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t604;
    *(uint8_t*)0x2f965d4f2641098 = t604;

    // 0x50ab8a1ddaf6fdb0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t605;
    *(uint8_t*)0x2f965d4f2641098 = t605;

    // 0x50ab8a1ddaf6fdb2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t606;
    *(uint8_t*)0x2f965d4f2641098 = t606;

    // 0x50ab8a1ddaf6fdb4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t607;
    *(uint8_t*)0x2f965d4f2641098 = t607;

    // 0x50ab8a1ddaf6fdb6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t608;
    *(uint8_t*)0x2f965d4f2641098 = t608;

    // 0x50ab8a1ddaf6fdb8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t609;
    *(uint8_t*)0x2f965d4f2641098 = t609;

    // 0x50ab8a1ddaf6fdba: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t610;
    *(uint8_t*)0x2f965d4f2641098 = t610;

    // 0x50ab8a1ddaf6fdbc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t611;
    *(uint8_t*)0x2f965d4f2641098 = t611;

    // 0x50ab8a1ddaf6fdbe: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t612;
    *(uint8_t*)0x2f965d4f2641098 = t612;

    // 0x50ab8a1ddaf6fdc0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t613;
    *(uint8_t*)0x2f965d4f2641098 = t613;

    // 0x50ab8a1ddaf6fdc2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t614;
    *(uint8_t*)0x2f965d4f2641098 = t614;

    // 0x50ab8a1ddaf6fdc4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t615;
    *(uint8_t*)0x2f965d4f2641098 = t615;

    // 0x50ab8a1ddaf6fdc6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t616;
    *(uint8_t*)0x2f965d4f2641098 = t616;

    // 0x50ab8a1ddaf6fdc8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t617;
    *(uint8_t*)0x2f965d4f2641098 = t617;

    // 0x50ab8a1ddaf6fdca: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t618;
    *(uint8_t*)0x2f965d4f2641098 = t618;

    // 0x50ab8a1ddaf6fdcc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t619;
    *(uint8_t*)0x2f965d4f2641098 = t619;

    // 0x50ab8a1ddaf6fdce: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t620;
    *(uint8_t*)0x2f965d4f2641098 = t620;

    // 0x50ab8a1ddaf6fdd0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t621;
    *(uint8_t*)0x2f965d4f2641098 = t621;

    // 0x50ab8a1ddaf6fdd2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t622;
    *(uint8_t*)0x2f965d4f2641098 = t622;

    // 0x50ab8a1ddaf6fdd4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t623;
    *(uint8_t*)0x2f965d4f2641098 = t623;

    // 0x50ab8a1ddaf6fdd6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t624;
    *(uint8_t*)0x2f965d4f2641098 = t624;

    // 0x50ab8a1ddaf6fdd8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t625;
    *(uint8_t*)0x2f965d4f2641098 = t625;

    // 0x50ab8a1ddaf6fdda: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t626;
    *(uint8_t*)0x2f965d4f2641098 = t626;

    // 0x50ab8a1ddaf6fddc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t627;
    *(uint8_t*)0x2f965d4f2641098 = t627;

    // 0x50ab8a1ddaf6fdde: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t628;
    *(uint8_t*)0x2f965d4f2641098 = t628;
```
