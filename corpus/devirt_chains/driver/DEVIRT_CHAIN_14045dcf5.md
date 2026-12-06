# Devirtualized pseudocode — chain driver_14045dcf5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045dcf5` |
| seed | `0xc180c453bb8a5c82` |
| insns_emulated | `3850` |
| expected_insns | `1182` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x94bcfbc1001c86dd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1115 |
| raw mem_writes | 6382 |
| stmts after lifting | 2369 |
| constant-only writes before fold | 1272 |
| constant-only writes after fold  | 1272 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x94bcfbc1001c7281
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x94bcfbc1001c86df
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2976 ^ v2974)
    t3 = (v2978 * v2974)
    t4 = (v2989 >> 0x3c)
    t5 = (v2998 >> 0x20)
    t6 = (v3000 >> (zext<64>(extract<7:0>(v2991)) & 0x3f))
    t7 = (v3007 ^ v2985)
    t8 = (v3043 * v2974)
    t9 = (v2792 ^ v3054)
   t10 = (v3058 * v3054)
   t11 = (v3069 >> 0x3c)
   t12 = (v3078 >> 0x20)
   t13 = (v3080 >> (zext<64>(extract<7:0>(v3071)) & 0x3f))
   t14 = (v3096 ^ v3094)
   t15 = (v3111 * v3094)
   t16 = (v3122 >> 0x3c)
   t17 = (v3131 >> 0x20)
   t18 = (v3133 >> (zext<64>(extract<7:0>(v3124)) & 0x3f))
   t19 = (v3087 ^ v3065)
   t20 = (v3147 * v3054)
   t21 = (v3140 ^ v3118)
   t22 = (v3158 * v3094)
   t23 = (v3171 ^ v3169)
   t24 = (v3173 * v3169)
   t25 = (v3184 >> 0x3c)
   t26 = (v3193 >> 0x20)
   t27 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t28 = (v3202 ^ v3180)
   t29 = (v3209 * v3169)
   t30 = (v3154 ^ v3050)
   t31 = (v3165 ^ v3050)
   t32 = (v3216 ^ v3050)
   t33 = concat(0x0, ((v3274 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3274 == 1) ? 0x1 : 0x0))
   t35 = (v3291 ^ v3238)
   t36 = concat(0x0, ((v3305 == 0) ? 0x1 : 0x0))
   t37 = (v3320 ^ v3231)
   t38 = concat(0x0, ((v3334 == 0) ? 0x1 : 0x0))
   t39 = (v3329 | v3300)
   t40 = concat(0x0, ((v3361 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3365)
   t42 = (v3478 * v3366)
   t43 = (v3480 + v2390)
   t44 = (v5112 >> 0x21)
   t45 = (v5152 & v5150)
   t46 = (v5651 ^ v5649)
   t47 = (v5653 * v5649)
   t48 = (v5664 >> 0x3c)
   t49 = (v5673 >> 0x20)
   t50 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
   t51 = (v5682 ^ v5660)
   t52 = (v5701 * v5649)
   t53 = (v5716 ^ v5712)
   t54 = (v5718 * v5712)
   t55 = (v5729 >> 0x3c)
   t56 = (v5738 >> 0x20)
   t57 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t58 = (v5708 ^ v3050)
   t59 = (v5747 ^ v5725)
   t60 = (v5774 * v5712)
   t61 = (v5787 ^ v5785)
   t62 = (v5789 * v5785)
   t63 = (v5800 >> 0x3c)
   t64 = (v5809 >> 0x20)
   t65 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t66 = (v5818 ^ v5796)
   t67 = (v5825 * v5785)
   t68 = (v5781 ^ v5832)
   t69 = (v5843 ^ v5836)
   t70 = (v5867 ^ v5865)
   t71 = (v5869 * v5865)
   t72 = (v5880 >> 0x3c)
   t73 = (v5889 >> 0x20)
   t74 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t75 = (v5898 ^ v5876)
   t76 = (v5905 * v5865)
   t77 = (v5912 ^ v5832)
   t78 = (v5923 ^ v5916)
   t79 = (v5945 + v5761)
   t80 = (v5947 * v3366)
   t81 = (v5983 - v5955)
   t82 = (v5997 | v5932)
   t83 = concat(extract<63:8>(v5932), ((v6004 == 1) ? 0x1 : 0x0))
   t84 = (v6010 ^ v6008)
   t85 = (v6012 * v6008)
   t86 = (v6023 >> 0x3c)
   t87 = (v6032 >> 0x20)
   t88 = (v6034 >> (zext<64>(extract<7:0>(v6025)) & 0x3f))
   t89 = (v6041 ^ v6019)
   t90 = (v6063 * v6008)
   t91 = concat(0x0, (0x1 & ((v6004 == 1) ? 0x1 : 0x0)))
   t92 = (v6070 ^ v5832)
   t93 = (v6090 ^ v6083)
   t94 = concat(0x0, ((v6097 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6115)
   t96 = zext<?>(v6118)
   t97 = (v5714 ^ v6139)
   t98 = (v6141 * v6139)
   t99 = (v6152 >> 0x3c)
  t100 = (v6161 >> 0x20)
  t101 = (v6163 >> (zext<64>(extract<7:0>(v6154)) & 0x3f))
  t102 = (v6170 ^ v6148)
  t103 = (v6177 * v6139)
  t104 = (v6184 ^ v5832)
  t105 = (v5993 + v5955)
  t106 = (v6188 - v6195)
  t107 = (v6211 + v6203)
  t108 = (v6213 * v6126)
  t109 = (v6221 + v6195)
  t110 = (v6350 - v6267)
  t111 = (v6635 - v6267)
  t112 = (v6642 - v6373)
  t113 = (v6658 + v6650)
  t114 = (v6672 ^ v6668)
  t115 = (v6674 * v6668)
  t116 = (v6685 >> 0x3c)
  t117 = (v6694 >> 0x20)
  t118 = (v6696 >> (zext<64>(extract<7:0>(v6687)) & 0x3f))
  t119 = (v6712 ^ v6710)
  t120 = (v6714 * v6710)
  t121 = (v6725 >> 0x3c)
  t122 = (v6734 >> 0x20)
  t123 = (v6736 >> (zext<64>(extract<7:0>(v6727)) & 0x3f))
  t124 = (v6703 ^ v6681)
  t125 = (v6750 * v6668)
  t126 = (v6743 ^ v6721)
  t127 = (v6761 * v6710)
  t128 = (v6757 ^ v6768)
  t129 = (v6779 ^ v6772)
  t130 = (v6790 ^ v6788)
  t131 = (v6792 * v6788)
  t132 = (v6803 >> 0x3c)
  t133 = (v6812 >> 0x20)
  t134 = (v6814 >> (zext<64>(extract<7:0>(v6805)) & 0x3f))
  t135 = (v6821 ^ v6799)
  t136 = (v6828 * v6788)
  t137 = (v6835 ^ v6768)
  t138 = (v6846 ^ v6839)
  t139 = (v6872 + v6267)
  t140 = (v6882 - v6874)
  t141 = (v6848 | v6781)
  t142 = concat(0x0, ((v6914 == 1) ? 0x1 : 0x0))
  t143 = (v6927 ^ v6925)
  t144 = (v6929 * v6925)
  t145 = (v6940 >> 0x3c)
  t146 = (v6949 >> 0x20)
  t147 = (v6951 >> (zext<64>(extract<7:0>(v6942)) & 0x3f))
  t148 = (v6958 ^ v6936)
  t149 = (v6965 * v6925)
  t150 = (v6972 ^ v6768)
  t151 = concat(0x0, ((v6991 == 1) ? 0x1 : 0x0))
  t152 = (v7008 ^ v7006)
  t153 = (v7010 * v7006)
  t154 = (v7021 >> 0x3c)
  t155 = (v7030 >> 0x20)
  t156 = (v7032 >> (zext<64>(extract<7:0>(v7023)) & 0x3f))
  t157 = (v7039 ^ v7017)
  t158 = (v7046 * v7006)
  t159 = (v7053 ^ v6768)
  t160 = (v7075 - v6267)
  t161 = (v7077 - v6373)
  t162 = (v7109 + v7101)
  t163 = (v6874 + v4658)
  t164 = (v7135 + v7127)
  t165 = (v7168 * v7170)
  t166 = (v7172 - v7176)
  t167 = (v7178 * v3366)
  t168 = (v7186 + v7176)
  t169 = (v7198 | v5965)
  t170 = (v7207 - v7190)
  t171 = (v7209 * v7200)
  t172 = (v7223 - v7190)
  t173 = (v7233 * v7170)
  t174 = (v7239 * v7170)
  t175 = (v7170 - v7190)
  t176 = (v7235 - v7190)
  t177 = (v7241 - v7190)
  t178 = (v7190 + v7217)
  t179 = (v7225 - v7217)
  t180 = (v7245 - v7217)
  t181 = (v7253 - v7217)
  t182 = (v7261 - v7217)
  t183 = (v7269 + v7311)
  t184 = (v7285 - v7311)
  t185 = (v7293 - v7311)
  t186 = (v7301 - v7311)
  t187 = (v7433 - v7435)
  t188 = (v7437 + v7426)
  t189 = (v7453 + v7445)
  t190 = (v7455 * v7221)
  t191 = -(v7435)
  t192 = (v7471 - v7465)
  t193 = (v7489 + v7465)
  t194 = (v7503 * v7479)
  t195 = (v7509 * v7479)
  t196 = (v7495 + v7479)
  t197 = (v7505 - v7495)
  t198 = (v7511 - v7495)
  t199 = -(v7495)
  t200 = (v7607 - v7614)
  t201 = (v7624 + v7616)
  t202 = (v7626 * v7463)
  t203 = (v7653 - v7614)
  t204 = (v7660 - v7647)
  t205 = (v7676 + v7668)
  t206 = (v7686 + v7647)
  t207 = (v7614 + v7690)
  t208 = -(v7690)
  t209 = (v7756 * v3366)
  t210 = (v7768 - v7764)
  t211 = (v7770 * v7634)
  t212 = (v7778 + v7764)
  t213 = (v7790 - v7782)
  t214 = -(v7782)
  t215 = (v5609 - v7782)
  t216 = (v7754 + v7782)
  t217 = (v7808 - v7832)
  t218 = (v7824 - v7832)
  t219 = (v7834 + v7858)
  t220 = (v7842 - v7858)
  t221 = (v7816 - v7858)
  t222 = (v7850 - v7858)
  t223 = (v7965 | v3276)
  t224 = (v7974 | v7967)
  t225 = (v7976 | v7493)
  t226 = (v7983 | v5965)
  t227 = (v7997 | v6119)
  t228 = (v8018 * v8011)
  t229 = (v8024 + v8020)
  t230 = (v8026 * v4723)
  t231 = (v8038 * v8011)
  t232 = (v8044 + v8040)
  t233 = (v8060 - v8058)
  t234 = (v8062 - v8074)
  t235 = (v8089 + v8081)
  t236 = (v8099 | v5845)
  t237 = (v8101 | v5925)
  t238 = concat(extract<63:8>(v8165), ((v8146 == 0) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v8165), (((v8146 == 0) ? 0x1 : 0x0) & 0x94))
  t240 = zext<?>(v8272)
  t241 = (v8264 | v8273)
  t242 = (v8284 * v8091)
  t243 = (v8297 + v8291)
  t244 = (v8333 * v8335)
  t245 = (v8337 - v8326)
  t246 = (v8341 + v8349)
  t247 = (v8351 * v8359)
  t248 = (v8361 + v8326)
  t249 = (v8148 - v8365)
  t250 = (v8381 + v8373)
  t251 = (v8383 * v7463)
  t252 = (v8349 - v8365)
  t253 = (v8414 - v8391)
  t254 = (v8404 + v8335)
  t255 = (v8436 - v8391)
  t256 = (v8440 - v8430)
  t257 = (v8397 - v8365)
  t258 = (v8460 - v8391)
  t259 = (v8468 - v8430)
  t260 = (v8492 + v8484)
  t261 = (v8502 * v8438)
  t262 = (v8504 + v8404)
  t263 = (v8508 - v8391)
  t264 = (v8391 + v8365)
  t265 = (v8516 - v8430)
  t266 = (v8524 + v8430)
  t267 = (v8586 + v8578)
  t268 = (v8623 - v8621)
  t269 = (v8633 + v8625)
  t270 = (v8621 + v4658)
  t271 = (v8653 + v8651)
  t272 = (v8686 * v8359)
  t273 = (v8692 + v8688)
  t274 = (v8688 - v8702)
  t275 = (v8714 + v8706)
  t276 = (v8716 * v6119)
  t277 = (v8706 - v8724)
  t278 = (v8736 + v8728)
  t279 = (v8728 - v8746)
  t280 = (v8758 + v8750)
  t281 = (v8780 + v8772)
  t282 = (v8802 + v8794)
  t283 = (v8702 + v3484)
  t284 = (v8816 + v8724)
  t285 = (v8824 + v8746)
  t286 = (v8864 + v8856)
  t287 = (v8866 + v7149)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2403)
  t352 = extract<55:48>(v2403)
  t353 = extract<47:40>(v2403)
  t354 = extract<39:32>(v2403)
  t355 = extract<31:24>(v2403)
  t356 = extract<23:16>(v2403)
  t357 = extract<15:8>(v2403)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v3056)
  t373 = extract<55:48>(v3056)
  t374 = extract<47:40>(v3056)
  t375 = extract<39:32>(v3056)
  t376 = extract<31:24>(v3056)
  t377 = extract<23:16>(v3056)
  t378 = extract<15:8>(v3056)
  t379 = extract<63:56>(v3050)
  t380 = extract<55:48>(v3050)
  t381 = extract<47:40>(v3050)
  t382 = extract<39:32>(v3050)
  t383 = extract<31:24>(v3050)
  t384 = extract<23:16>(v3050)
  t385 = extract<15:8>(v3050)
  t386 = (v3245 - v3252)
  t387 = (extract<31:0>(v3289) & extract<31:0>(v3363))
  t388 = extract<63:56>(v3366)
  t389 = extract<55:48>(v3366)
  t390 = extract<47:40>(v3366)
  t391 = extract<39:32>(v3366)
  t392 = extract<31:24>(v3365)
  t393 = extract<23:16>(v3365)
  t394 = extract<15:8>(v3365)
  t395 = extract<63:56>(v3484)
  t396 = extract<55:48>(v3484)
  t397 = extract<47:40>(v3484)
  t398 = extract<39:32>(v3484)
  t399 = extract<31:24>(v3484)
  t400 = extract<23:16>(v3484)
  t401 = extract<15:8>(v3484)
  t402 = extract<63:56>(v4671)
  t403 = extract<55:48>(v4671)
  t404 = extract<47:40>(v4671)
  t405 = extract<39:32>(v4671)
  t406 = extract<31:24>(v4671)
  t407 = extract<23:16>(v4671)
  t408 = extract<15:8>(v4671)
  t409 = extract<63:56>(v4684)
  t410 = extract<55:48>(v4684)
  t411 = extract<47:40>(v4684)
  t412 = extract<39:32>(v4684)
  t413 = extract<31:24>(v4684)
  t414 = extract<23:16>(v4684)
  t415 = extract<15:8>(v4684)
  t416 = extract<63:56>(v4697)
  t417 = extract<55:48>(v4697)
  t418 = extract<47:40>(v4697)
  t419 = extract<39:32>(v4697)
  t420 = extract<31:24>(v4697)
  t421 = extract<23:16>(v4697)
  t422 = extract<15:8>(v4697)
  t423 = extract<63:56>(v4710)
  t424 = extract<55:48>(v4710)
  t425 = extract<47:40>(v4710)
  t426 = extract<39:32>(v4710)
  t427 = extract<31:24>(v4710)
  t428 = extract<23:16>(v4710)
  t429 = extract<15:8>(v4710)
  t430 = extract<63:56>(v4738)
  t431 = extract<55:48>(v4738)
  t432 = extract<47:40>(v4738)
  t433 = extract<39:32>(v4738)
  t434 = extract<31:24>(v4738)
  t435 = extract<23:16>(v4738)
  t436 = extract<15:8>(v4738)
  t437 = extract<63:56>(v4751)
  t438 = extract<55:48>(v4751)
  t439 = extract<47:40>(v4751)
  t440 = extract<39:32>(v4751)
  t441 = extract<31:24>(v4751)
  t442 = extract<23:16>(v4751)
  t443 = extract<15:8>(v4751)
  t444 = extract<63:56>(v4764)
  t445 = extract<55:48>(v4764)
  t446 = extract<47:40>(v4764)
  t447 = extract<39:32>(v4764)
  t448 = extract<31:24>(v4764)
  t449 = extract<23:16>(v4764)
  t450 = extract<15:8>(v4764)
  t451 = extract<63:56>(v4723)
  t452 = extract<55:48>(v4723)
  t453 = extract<47:40>(v4723)
  t454 = extract<39:32>(v4723)
  t455 = extract<31:24>(v4723)
  t456 = extract<23:16>(v4723)
  t457 = extract<15:8>(v4723)
  t458 = extract<63:56>(v5754)
  t459 = extract<55:48>(v5754)
  t460 = extract<47:40>(v5754)
  t461 = extract<39:32>(v5754)
  t462 = extract<31:24>(v5754)
  t463 = extract<23:16>(v5754)
  t464 = extract<15:8>(v5754)
  t465 = extract<63:56>(v5845)
  t466 = extract<55:48>(v5845)
  t467 = extract<47:40>(v5845)
  t468 = extract<39:32>(v5845)
  t469 = extract<31:24>(v5845)
  t470 = extract<23:16>(v5845)
  t471 = extract<15:8>(v5845)
  t472 = extract<63:56>(v5925)
  t473 = extract<55:48>(v5925)
  t474 = extract<47:40>(v5925)
  t475 = extract<39:32>(v5925)
  t476 = extract<31:24>(v5925)
  t477 = extract<23:16>(v5925)
  t478 = extract<15:8>(v5925)
  t479 = extract<63:56>(v6092)
  t480 = extract<55:48>(v6092)
  t481 = extract<47:40>(v6092)
  t482 = extract<39:32>(v6092)
  t483 = extract<31:24>(v6092)
  t484 = extract<23:16>(v6092)
  t485 = extract<15:8>(v6092)
  t486 = (0x1 & ((v6004 == 1) ? 0x1 : 0x0))
  t487 = zext<?>(v6114)
  t488 = (extract<31:0>(v6112) & v6115)
  t489 = extract<63:56>(v6119)
  t490 = extract<55:48>(v6119)
  t491 = extract<47:40>(v6119)
  t492 = extract<39:32>(v6119)
  t493 = extract<31:24>(v6118)
  t494 = extract<23:16>(v6118)
  t495 = extract<15:8>(v6118)
  t496 = (v6976 - v6983)
  t497 = extract<63:56>(v7057)
  t498 = extract<55:48>(v7057)
  t499 = extract<47:40>(v7057)
  t500 = extract<39:32>(v7057)
  t501 = extract<31:24>(v7057)
  t502 = extract<23:16>(v7057)
  t503 = extract<15:8>(v7057)
  t504 = extract<63:56>(v7149)
  t505 = extract<55:48>(v7149)
  t506 = extract<47:40>(v7149)
  t507 = extract<39:32>(v7149)
  t508 = extract<31:24>(v7149)
  t509 = extract<23:16>(v7149)
  t510 = extract<15:8>(v7149)
  t511 = extract<63:56>(v7403)
  t512 = extract<55:48>(v7403)
  t513 = extract<47:40>(v7403)
  t514 = extract<39:32>(v7403)
  t515 = extract<31:24>(v7403)
  t516 = extract<23:16>(v7403)
  t517 = extract<15:8>(v7403)
  t518 = extract<63:56>(v7463)
  t519 = extract<55:48>(v7463)
  t520 = extract<47:40>(v7463)
  t521 = extract<39:32>(v7463)
  t522 = extract<31:24>(v7463)
  t523 = extract<23:16>(v7463)
  t524 = extract<15:8>(v7463)
  t525 = extract<63:56>(v8152)
  t526 = extract<55:48>(v8152)
  t527 = extract<47:40>(v8152)
  t528 = extract<39:32>(v8152)
  t529 = extract<31:24>(v8152)
  t530 = extract<23:16>(v8152)
  t531 = extract<15:8>(v8152)
  t532 = extract<63:56>(v8165)
  t533 = extract<55:48>(v8165)
  t534 = extract<47:40>(v8165)
  t535 = extract<39:32>(v8165)
  t536 = extract<31:24>(v8165)
  t537 = extract<23:16>(v8165)
  t538 = extract<15:8>(v8165)
  t539 = extract<63:56>(v7595)
  t540 = extract<55:48>(v7595)
  t541 = extract<47:40>(v7595)
  t542 = extract<39:32>(v7595)
  t543 = extract<31:24>(v7595)
  t544 = extract<23:16>(v7595)
  t545 = extract<15:8>(v7595)
  t546 = extract<63:56>(v7738)
  t547 = extract<55:48>(v7738)
  t548 = extract<47:40>(v7738)
  t549 = extract<39:32>(v7738)
  t550 = extract<31:24>(v7738)
  t551 = extract<23:16>(v7738)
  t552 = extract<15:8>(v7738)
  t553 = extract<63:56>(v7957)
  t554 = extract<55:48>(v7957)
  t555 = extract<47:40>(v7957)
  t556 = extract<39:32>(v7957)
  t557 = extract<31:24>(v7957)
  t558 = extract<23:16>(v7957)
  t559 = extract<15:8>(v7957)
  t560 = extract<63:56>(v8034)
  t561 = extract<55:48>(v8034)
  t562 = extract<47:40>(v8034)
  t563 = extract<39:32>(v8034)
  t564 = extract<31:24>(v8034)
  t565 = extract<23:16>(v8034)
  t566 = extract<15:8>(v8034)
  t567 = (((v8146 == 0) ? 0x1 : 0x0) & 0x94)
  t568 = zext<?>(v8271)
  t569 = extract<63:56>(v8305)
  t570 = extract<55:48>(v8305)
  t571 = extract<47:40>(v8305)
  t572 = extract<39:32>(v8305)
  t573 = extract<31:24>(v8305)
  t574 = extract<23:16>(v8305)
  t575 = extract<15:8>(v8305)
  t576 = extract<63:56>(v8602)
  t577 = extract<55:48>(v8602)
  t578 = extract<47:40>(v8602)
  t579 = extract<39:32>(v8602)
  t580 = extract<31:24>(v8602)
  t581 = extract<23:16>(v8602)
  t582 = extract<15:8>(v8602)
  t583 = extract<63:56>(v8667)
  t584 = extract<55:48>(v8667)
  t585 = extract<47:40>(v8667)
  t586 = extract<39:32>(v8667)
  t587 = extract<31:24>(v8667)
  t588 = extract<23:16>(v8667)
  t589 = extract<15:8>(v8667)
  t590 = extract<7:0>(v8942)
  t591 = (0x2 * extract<7:0>(v8942))
  t592 = (0x3 * extract<7:0>(v8942))
  t593 = (0x4 * extract<7:0>(v8942))
  t594 = (0x5 * extract<7:0>(v8942))
  t595 = (0x6 * extract<7:0>(v8942))
  t596 = (0x7 * extract<7:0>(v8942))
  t597 = (0x8 * extract<7:0>(v8942))
  t598 = (0x9 * extract<7:0>(v8942))
  t599 = (0xa * extract<7:0>(v8942))
  t600 = (0xb * extract<7:0>(v8942))
  t601 = (0xc * extract<7:0>(v8942))
  t602 = (0xd * extract<7:0>(v8942))
  t603 = (0xe * extract<7:0>(v8942))
  t604 = (0xf * extract<7:0>(v8942))
  t605 = (0x10 * extract<7:0>(v8942))
  t606 = (0x11 * extract<7:0>(v8942))
  t607 = (0x12 * extract<7:0>(v8942))
  t608 = (0x13 * extract<7:0>(v8942))
  t609 = (0x14 * extract<7:0>(v8942))
  t610 = (0x15 * extract<7:0>(v8942))
  t611 = (0x16 * extract<7:0>(v8942))
  t612 = (0x17 * extract<7:0>(v8942))
  t613 = (0x18 * extract<7:0>(v8942))
  t614 = (0x19 * extract<7:0>(v8942))
  t615 = (0x1a * extract<7:0>(v8942))
  t616 = (0x1b * extract<7:0>(v8942))
  t617 = (0x1c * extract<7:0>(v8942))
  t618 = (0x1d * extract<7:0>(v8942))
  t619 = (0x1e * extract<7:0>(v8942))
  t620 = (0x1f * extract<7:0>(v8942))
  t621 = (0x20 * extract<7:0>(v8942))
  t622 = (0x21 * extract<7:0>(v8942))
  t623 = (0x22 * extract<7:0>(v8942))
  t624 = (0x23 * extract<7:0>(v8942))
  t625 = (0x24 * extract<7:0>(v8942))
  t626 = (0x25 * extract<7:0>(v8942))
  t627 = (0x26 * extract<7:0>(v8942))
  t628 = (0x27 * extract<7:0>(v8942))
  t629 = (0x28 * extract<7:0>(v8942))
  t630 = (0x29 * extract<7:0>(v8942))
  t631 = (0x2a * extract<7:0>(v8942))
  t632 = (0x2b * extract<7:0>(v8942))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021169e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419fd996: mov rbp, rsp
    rbp = v2770;

    // 0x1419fd9a0: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1419fd9a5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1419fd9c7: setb bl
    rbx = t1;

    // 0x1419fd9f7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1419fda21: mov rcx, rdi
    rcx = v2906;

    // 0x1419fda34: imul rdx, rax
    rdx = v2926;

    // 0x1419fda59: mov r8, r9
    r8 = v2792;

    // 0x1419fda5c: xor r8, rdx
    r8 = t2;

    // 0x1419fda5f: imul r8, rdx
    r8 = t3;

    // 0x1419fda63: mov rcx, r8
    rcx = v2985;

    // 0x1419fda66: shr rcx, 0x3c
    rcx = t4;

    // 0x1419fda6a: mov rsi, r8
    rsi = v2985;

    // 0x1419fda6d: shr rsi, 0x20
    rsi = t5;

    // 0x1419fda71: shr rsi, cl
    rsi = t6;

    // 0x1419fda88: xor rsi, r8
    rsi = t7;

    // 0x1419fda8b: imul rsi, rdx
    rsi = t8;

    // 0x1419fda99: mov rdx, r9
    rdx = v2792;

    // 0x1419fda9c: xor r9, r8
    r9 = t9;

    // 0x1419fda9f: imul r9, r8
    r9 = t10;

    // 0x1419fdaa3: mov rcx, r9
    rcx = v3065;

    // 0x1419fdaa6: shr rcx, 0x3c
    rcx = t11;

    // 0x1419fdaaa: mov rax, r9
    rax = v3065;

    // 0x1419fdaad: shr rax, 0x20
    rax = t12;

    // 0x1419fdab1: shr rax, cl
    rax = t13;

    // 0x1419fdabe: mov r11, rdx
    r11 = v3056;

    // 0x1419fdac1: mov r13, rdx
    r13 = v3056;

    // 0x1419fdac8: xor r11, r10
    r11 = t14;

    // 0x1419fdacb: imul r11, r10
    r11 = t15;

    // 0x1419fdacf: mov rcx, r11
    rcx = v3118;

    // 0x1419fdad2: shr rcx, 0x3c
    rcx = t16;

    // 0x1419fdad6: mov rdx, r11
    rdx = v3118;

    // 0x1419fdad9: shr rdx, 0x20
    rdx = t17;

    // 0x1419fdadd: shr rdx, cl
    rdx = t18;

    // 0x1419fdae0: xor rax, r9
    rax = t19;

    // 0x1419fdae3: imul rax, r8
    rax = t20;

    // 0x1419fdae7: xor rdx, r11
    rdx = t21;

    // 0x1419fdaea: imul rdx, r10
    rdx = t22;

    // 0x1419fdaf8: mov r9, r13
    r9 = v3098;

    // 0x1419fdafb: xor r9, r8
    r9 = t23;

    // 0x1419fdafe: imul r9, r8
    r9 = t24;

    // 0x1419fdb02: mov rcx, r9
    rcx = v3180;

    // 0x1419fdb05: shr rcx, 0x3c
    rcx = t25;

    // 0x1419fdb09: mov r10, r9
    r10 = v3180;

    // 0x1419fdb0c: shr r10, 0x20
    r10 = t26;

    // 0x1419fdb10: shr r10, cl
    r10 = t27;

    // 0x1419fdb13: xor r10, r9
    r10 = t28;

    // 0x1419fdb16: imul r10, r8
    r10 = t29;

    // 0x1419fdb1e: xor rax, rsi
    rax = t30;

    // 0x1419fdb21: xor rdx, rsi
    rdx = t31;

    // 0x1419fdb24: xor r10, rsi
    r10 = t32;

    // 0x1419fdb3a: setne r9b
    r9 = t33;

    // 0x1419fdb45: sete r8b
    r8 = t34;

    // 0x1419fdb56: xor rcx, rdx
    rcx = t35;

    // 0x1419fdb59: setne r9b
    r9 = t36;

    // 0x1419fdb71: xor rdx, rax
    rdx = t37;

    // 0x1419fdb74: setne r9b
    r9 = t38;

    // 0x1419fdb81: or rdx, rcx
    rdx = t39;

    // 0x1419fdb84: sete al
    rax = t40;

    // 0x1419fdb87: and r8d, eax
    r8 = t41;

    // 0x1419fdb8e: mov rax, r15
    rax = v2877;

    // 0x1419fdbc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v2864;

    // 0x1419fdbcc: imul rdx, r10
    rdx = v3415;

    // 0x1419fdbe0: mov r11, qword ptr [rbp - 0x18]
    r11 = v2834;

    // 0x1419fdbe4: imul r9, r11
    r9 = v3456;

    // 0x1419fdbf5: imul rax, r8
    rax = t42;

    // 0x1419fdbf9: add rax, qword ptr [r12 + 0xc0]
    rax = t43;

    // 0x1419fdc1a: mov rsi, rcx
    rsi = v3520;

    // 0x1419fdc2a: mov rax, rdi
    rax = v2906;

    // 0x1419fdc3d: or bl, sil
    rbx = t1;

    // 0x1419fdc4a: add rdx, rcx
    rdx = v3566;

    // 0x1419fdc7c: add rdx, rcx
    rdx = v3624;

    // 0x1419fdcad: imul r8, r10
    r8 = v3690;

    // 0x1419fdcd1: mov rdi, r11
    rdi = v3464;

    // 0x1419fdcd4: imul rcx, r11
    rcx = v3729;

    // 0x1419fdd06: add r8, rdx
    r8 = v3786;

    // 0x1419fdd0d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1419fdd1c: mov rax, rdx
    rax = v3828;

    // 0x1419fdd4c: add r8, rcx
    r8 = v3852;

    // 0x1419fdd68: mov r11, r14
    r11 = v2794;

    // 0x1419fddbb: mov r15, r8
    r15 = v3871;

    // 0x1419fddc2: mov rcx, r8
    rcx = v3871;

    // 0x1419fde0a: mov rbx, r8
    rbx = v3871;

    // 0x1419fde86: mov r9, qword ptr [rbp - 0x98]
    r9 = v3828;

    // 0x1419fde8d: mov rcx, r9
    rcx = v4359;

    // 0x1419fde93: mov r12, r9
    r12 = v4359;

    // 0x1419fdea4: mov rax, r8
    rax = v4386;

    // 0x1419fdeb2: mov rbx, r14
    rbx = v4399;

    // 0x1419fdec0: add rbx, r10
    rbx = v4412;

    // 0x1419fdec3: mov rdx, rbx
    rdx = v4416;

    // 0x1419fdec6: add rbx, rax
    rbx = v4392;

    // 0x1419fded6: mov rdi, rbx
    rdi = v4426;

    // 0x1419fdf1a: mov rcx, r9
    rcx = v4359;

    // 0x1419fdf40: mov rax, rdi
    rax = v4445;

    // 0x1419fdf57: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1419fdf5e: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1419fdf68: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1419fdf73: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x1419fdf7e: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1419fdf8c: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x1419fdf9a: mov r12, qword ptr [rcx + 0x120]
    r12 = v2057;

    // 0x1419fdfaf: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1419fdfbd: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1419fdfc8: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1419fdfe0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2946;

    // 0x1419fdfe4: mov r8, qword ptr [rbp - 0x80]
    r8 = v3024;

    // 0x1419fe062: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3938;

    // 0x1419fe071: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3881;

    // 0x1419fe075: mov r8, qword ptr [rbp - 0x68]
    r8 = v3908;

    // 0x1419fe09e: mov r13, qword ptr [rbp - 0x90]
    r13 = v4339;

    // 0x1419fe0ab: mov rsi, rcx
    rsi = v5080;

    // 0x1419fe0bc: mov rax, r12
    rax = v4723;

    // 0x1419fe0bf: shr rax, 0x21
    rax = t44;

    // 0x1419fe0c7: mov rdx, r9
    rdx = v4359;

    // 0x1419fe0d2: add r9, rax
    r9 = v5121;

    // 0x1419fe0d5: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5088;

    // 0x1419fe0e4: mov rax, r12
    rax = v4723;

    // 0x1419fe0e7: and rax, rcx
    rax = t45;

    // 0x1419fe0ed: mov r12, rdx
    r12 = v5125;

    // 0x1419fe0f3: mov rcx, r9
    rcx = v5138;

    // 0x1419fe0fe: add r9, rax
    r9 = v5170;

    // 0x1419fe12f: mov rdx, r9
    rdx = v5191;

    // 0x1419fe13a: mov r14, r9
    r14 = v5191;

    // 0x1419fe171: mov r11, r9
    r11 = v5191;

    // 0x1419fe1b1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3574;

    // 0x1419fe1cb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3643;

    // 0x1419fe213: mov rax, r15
    rax = v5609;

    // 0x1419fe21d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5595;

    // 0x1419fe232: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3056;

    // 0x1419fe236: xor rdi, rsi
    rdi = t46;

    // 0x1419fe239: imul rdi, rsi
    rdi = t47;

    // 0x1419fe23d: mov rcx, rdi
    rcx = v5660;

    // 0x1419fe240: shr rcx, 0x3c
    rcx = t48;

    // 0x1419fe244: mov r8, rdi
    r8 = v5660;

    // 0x1419fe247: shr r8, 0x20
    r8 = t49;

    // 0x1419fe24b: shr r8, cl
    r8 = t50;

    // 0x1419fe253: add rax, rdx
    rax = v5633;

    // 0x1419fe256: xor r8, rdi
    r8 = t51;

    // 0x1419fe259: imul r8, rsi
    r8 = t52;

    // 0x1419fe267: mov r14, qword ptr [rbp - 0x38]
    r14 = v4751;

    // 0x1419fe26b: mov rdi, r14
    rdi = v5714;

    // 0x1419fe26e: xor rdi, rdx
    rdi = t53;

    // 0x1419fe271: imul rdi, rdx
    rdi = t54;

    // 0x1419fe275: mov rcx, rdi
    rcx = v5725;

    // 0x1419fe278: shr rcx, 0x3c
    rcx = t55;

    // 0x1419fe27c: mov rsi, rdi
    rsi = v5725;

    // 0x1419fe27f: shr rsi, 0x20
    rsi = t56;

    // 0x1419fe283: shr rsi, cl
    rsi = t57;

    // 0x1419fe286: xor r8, qword ptr [rbp - 0x20]
    r8 = t58;

    // 0x1419fe28a: mov r9, r8
    r9 = v5754;

    // 0x1419fe291: xor rsi, rdi
    rsi = t59;

    // 0x1419fe294: imul rsi, rdx
    rsi = t60;

    // 0x1419fe2a2: mov r8, r14
    r8 = v5714;

    // 0x1419fe2a5: xor r8, rdi
    r8 = t61;

    // 0x1419fe2a8: imul r8, rdi
    r8 = t62;

    // 0x1419fe2ac: mov rcx, r8
    rcx = v5796;

    // 0x1419fe2af: shr rcx, 0x3c
    rcx = t63;

    // 0x1419fe2b3: mov rdx, r8
    rdx = v5796;

    // 0x1419fe2b6: shr rdx, 0x20
    rdx = t64;

    // 0x1419fe2ba: shr rdx, cl
    rdx = t65;

    // 0x1419fe2bd: xor rdx, r8
    rdx = t66;

    // 0x1419fe2c0: imul rdx, rdi
    rdx = t67;

    // 0x1419fe2c4: xor rsi, rdx
    rsi = t68;

    // 0x1419fe2d1: xor rcx, rsi
    rcx = t69;

    // 0x1419fe2d4: mov r10, rcx
    r10 = v5845;

    // 0x1419fe2e5: mov rdi, r14
    rdi = v5714;

    // 0x1419fe2e8: xor rdi, rsi
    rdi = t70;

    // 0x1419fe2eb: imul rdi, rsi
    rdi = t71;

    // 0x1419fe2ef: mov rcx, rdi
    rcx = v5876;

    // 0x1419fe2f2: shr rcx, 0x3c
    rcx = t72;

    // 0x1419fe2f6: mov r8, rdi
    r8 = v5876;

    // 0x1419fe2f9: shr r8, 0x20
    r8 = t73;

    // 0x1419fe2fd: shr r8, cl
    r8 = t74;

    // 0x1419fe300: xor r8, rdi
    r8 = t75;

    // 0x1419fe303: imul r8, rsi
    r8 = t76;

    // 0x1419fe307: xor r8, rdx
    r8 = t77;

    // 0x1419fe314: xor rcx, r8
    rcx = t78;

    // 0x1419fe317: mov rdi, rcx
    rdi = v5925;

    // 0x1419fe328: add rsi, r9
    rsi = t79;

    // 0x1419fe32b: imul rsi, qword ptr [rbp - 0x60]
    rsi = t80;

    // 0x1419fe330: mov r12, qword ptr [rbp - 0x88]
    r12 = v2794;

    // 0x1419fe33a: mov r13, qword ptr [rbp - 0x10]
    r13 = v2864;

    // 0x1419fe34f: sub r9, rsi
    r9 = t81;

    // 0x1419fe352: imul r9, rcx
    r9 = v5985;

    // 0x1419fe356: mov rcx, r10
    rcx = v5852;

    // 0x1419fe359: or rcx, rdi
    rcx = t82;

    // 0x1419fe35c: sete dil
    rdi = t83;

    // 0x1419fe36a: mov r10, r14
    r10 = v5714;

    // 0x1419fe36d: xor r10, r8
    r10 = t84;

    // 0x1419fe370: imul r10, r8
    r10 = t85;

    // 0x1419fe374: mov rcx, r10
    rcx = v6019;

    // 0x1419fe377: shr rcx, 0x3c
    rcx = t86;

    // 0x1419fe37b: mov r11, r10
    r11 = v6019;

    // 0x1419fe37e: shr r11, 0x20
    r11 = t87;

    // 0x1419fe382: shr r11, cl
    r11 = t88;

    // 0x1419fe38f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3809;

    // 0x1419fe397: xor r11, r10
    r11 = t89;

    // 0x1419fe39a: imul r11, r8
    r11 = t90;

    // 0x1419fe39e: mov rax, r13
    rax = v5963;

    // 0x1419fe3a1: and al, dil
    rax = t91;

    // 0x1419fe3a4: xor r11, rdx
    r11 = t92;

    // 0x1419fe3b1: xor rcx, r11
    rcx = t93;

    // 0x1419fe3c0: sete cl
    rcx = t94;

    // 0x1419fe3c3: movzx eax, al
    rax = t95;

    // 0x1419fe3c6: and ecx, eax
    rcx = t96;

    // 0x1419fe3c8: mov r8, rcx
    r8 = v6119;

    // 0x1419fe3d9: xor r14, rax
    r14 = t97;

    // 0x1419fe3dc: imul r14, rax
    r14 = t98;

    // 0x1419fe3e0: mov rcx, r14
    rcx = v6148;

    // 0x1419fe3e3: shr rcx, 0x3c
    rcx = t99;

    // 0x1419fe3e7: mov r10, r14
    r10 = v6148;

    // 0x1419fe3ea: shr r10, 0x20
    r10 = t100;

    // 0x1419fe3ee: shr r10, cl
    r10 = t101;

    // 0x1419fe3f1: xor r10, r14
    r10 = t102;

    // 0x1419fe3f4: imul r10, rax
    r10 = t103;

    // 0x1419fe3f8: xor r10, rdx
    r10 = t104;

    // 0x1419fe3fb: add r9, rsi
    r9 = t105;

    // 0x1419fe3fe: sub r10, r9
    r10 = t106;

    // 0x1419fe40b: add r11, r10
    r11 = t107;

    // 0x1419fe40e: imul r11, r8
    r11 = t108;

    // 0x1419fe41c: mov r8, qword ptr [rbp - 0x48]
    r8 = v5496;

    // 0x1419fe420: mov rdx, r8
    rdx = v6227;

    // 0x1419fe423: xor rdx, rax
    rdx = v6225;

    // 0x1419fe42a: mov rcx, rdx
    rcx = v6238;

    // 0x1419fe431: mov rsi, rdx
    rsi = v6238;

    // 0x1419fe43b: add r11, r9
    r11 = t109;

    // 0x1419fe44f: mov rdi, r8
    rdi = v6227;

    // 0x1419fe452: mov r9, r8
    r9 = v6227;

    // 0x1419fe455: xor rdi, rdx
    rdi = v6286;

    // 0x1419fe45c: mov rcx, rdi
    rcx = v6299;

    // 0x1419fe463: mov rax, rdi
    rax = v6299;

    // 0x1419fe46a: shr rax, cl
    rax = v6314;

    // 0x1419fe477: mov r8, qword ptr [rbp - 0x18]
    r8 = v2834;

    // 0x1419fe488: sub rbx, r11
    rbx = t110;

    // 0x1419fe492: imul rbx, rcx
    rbx = v6352;

    // 0x1419fe4b5: mov rdi, r9
    rdi = v6290;

    // 0x1419fe4b8: xor rdi, rsi
    rdi = v6403;

    // 0x1419fe4bf: mov rcx, rdi
    rcx = v6414;

    // 0x1419fe4c6: mov r10, rdi
    r10 = v6414;

    // 0x1419fe4fa: mov r10, r9
    r10 = v6290;

    // 0x1419fe4fd: xor r10, rdi
    r10 = v6487;

    // 0x1419fe504: mov rcx, r10
    rcx = v6498;

    // 0x1419fe50b: mov r13, r10
    r13 = v6498;

    // 0x1419fe543: mov rdi, r9
    rdi = v6290;

    // 0x1419fe546: xor rdi, rsi
    rdi = v6566;

    // 0x1419fe54d: mov rcx, rdi
    rcx = v6577;

    // 0x1419fe554: mov r10, rdi
    r10 = v6577;

    // 0x1419fe56f: sub r10, r11
    r10 = t111;

    // 0x1419fe572: sub r10, rbx
    r10 = t112;

    // 0x1419fe57f: add rdi, r10
    rdi = t113;

    // 0x1419fe58c: mov r9, qword ptr [rbp - 0x38]
    r9 = v4751;

    // 0x1419fe590: mov r10, r9
    r10 = v6670;

    // 0x1419fe593: xor r10, r8
    r10 = t114;

    // 0x1419fe596: imul r10, r8
    r10 = t115;

    // 0x1419fe59a: mov rcx, r10
    rcx = v6681;

    // 0x1419fe59d: shr rcx, 0x3c
    rcx = t116;

    // 0x1419fe5a1: mov rdx, r10
    rdx = v6681;

    // 0x1419fe5a4: shr rdx, 0x20
    rdx = t117;

    // 0x1419fe5a8: shr rdx, cl
    rdx = t118;

    // 0x1419fe5b5: mov rax, r9
    rax = v6670;

    // 0x1419fe5b8: xor rax, r13
    rax = t119;

    // 0x1419fe5bb: imul rax, r13
    rax = t120;

    // 0x1419fe5bf: mov rcx, rax
    rcx = v6721;

    // 0x1419fe5c2: shr rcx, 0x3c
    rcx = t121;

    // 0x1419fe5c6: mov rsi, rax
    rsi = v6721;

    // 0x1419fe5c9: shr rsi, 0x20
    rsi = t122;

    // 0x1419fe5cd: shr rsi, cl
    rsi = t123;

    // 0x1419fe5d0: xor rdx, r10
    rdx = t124;

    // 0x1419fe5d3: imul rdx, r8
    rdx = t125;

    // 0x1419fe5d7: xor rsi, rax
    rsi = t126;

    // 0x1419fe5da: imul rsi, r13
    rsi = t127;

    // 0x1419fe5de: xor rdx, rsi
    rdx = t128;

    // 0x1419fe5eb: xor r10, rdx
    r10 = t129;

    // 0x1419fe5f8: mov rdx, r9
    rdx = v6670;

    // 0x1419fe5fb: xor rdx, rax
    rdx = t130;

    // 0x1419fe5fe: imul rdx, rax
    rdx = t131;

    // 0x1419fe602: mov rcx, rdx
    rcx = v6799;

    // 0x1419fe605: shr rcx, 0x3c
    rcx = t132;

    // 0x1419fe609: mov r8, rdx
    r8 = v6799;

    // 0x1419fe60c: shr r8, 0x20
    r8 = t133;

    // 0x1419fe610: shr r8, cl
    r8 = t134;

    // 0x1419fe613: xor r8, rdx
    r8 = t135;

    // 0x1419fe616: imul r8, rax
    r8 = t136;

    // 0x1419fe61a: xor r8, rsi
    r8 = t137;

    // 0x1419fe627: xor rcx, r8
    rcx = t138;

    // 0x1419fe631: mov r14, r12
    r14 = v5959;

    // 0x1419fe634: mov r12, qword ptr [rbp - 0x50]
    r12 = v3522;

    // 0x1419fe63b: lea rdx, [rbx + rdi]
    rdx = v6373;

    // 0x1419fe63f: add rdx, r11
    rdx = t139;

    // 0x1419fe64c: sub rax, rdx
    rax = t140;

    // 0x1419fe65b: or rcx, r10
    rcx = t141;

    // 0x1419fe65e: sete r8b
    r8 = t142;

    // 0x1419fe66f: mov r12, r9
    r12 = v6670;

    // 0x1419fe672: xor r12, r10
    r12 = t143;

    // 0x1419fe675: imul r12, r10
    r12 = t144;

    // 0x1419fe679: mov rcx, r12
    rcx = v6936;

    // 0x1419fe67c: shr rcx, 0x3c
    rcx = t145;

    // 0x1419fe680: mov r13, r12
    r13 = v6936;

    // 0x1419fe683: shr r13, 0x20
    r13 = t146;

    // 0x1419fe687: shr r13, cl
    r13 = t147;

    // 0x1419fe68a: xor r13, r12
    r13 = t148;

    // 0x1419fe68d: imul r13, r10
    r13 = t149;

    // 0x1419fe691: xor r13, rsi
    r13 = t150;

    // 0x1419fe6a7: sete r12b
    r12 = t151;

    // 0x1419fe6bc: mov r10, r9
    r10 = v6670;

    // 0x1419fe6bf: xor r10, r8
    r10 = t152;

    // 0x1419fe6c2: imul r10, r8
    r10 = t153;

    // 0x1419fe6c6: mov rcx, r10
    rcx = v7017;

    // 0x1419fe6c9: shr rcx, 0x3c
    rcx = t154;

    // 0x1419fe6cd: mov r9, r10
    r9 = v7017;

    // 0x1419fe6d0: shr r9, 0x20
    r9 = t155;

    // 0x1419fe6d4: shr r9, cl
    r9 = t156;

    // 0x1419fe6d7: xor r9, r10
    r9 = t157;

    // 0x1419fe6da: imul r9, r8
    r9 = t158;

    // 0x1419fe6de: xor r9, rsi
    r9 = t159;

    // 0x1419fe6e5: mov rcx, r9
    rcx = v7057;

    // 0x1419fe6e8: sub rcx, r11
    rcx = t160;

    // 0x1419fe6eb: sub rcx, rbx
    rcx = t161;

    // 0x1419fe6ee: sub rcx, rdi
    rcx = v7085;

    // 0x1419fe6f1: sub rcx, rax
    rcx = v7093;

    // 0x1419fe6fe: add rsi, rcx
    rsi = t162;

    // 0x1419fe701: add rdx, qword ptr [rbp - 0xb8]
    rdx = t163;

    // 0x1419fe708: add rdx, rax
    rdx = v7119;

    // 0x1419fe715: add rax, rdx
    rax = t164;

    // 0x1419fe71c: add rax, rsi
    rax = v7137;

    // 0x1419fe72d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4671;

    // 0x1419fe734: imul rax, r8
    rax = t165;

    // 0x1419fe738: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3056;

    // 0x1419fe73c: sub rax, rdx
    rax = t166;

    // 0x1419fe73f: imul rax, qword ptr [rbp - 0x60]
    rax = t167;

    // 0x1419fe744: add rax, rdx
    rax = t168;

    // 0x1419fe747: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6119;

    // 0x1419fe74b: or rdx, qword ptr [rbp - 0x20]
    rdx = t169;

    // 0x1419fe74f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4710;

    // 0x1419fe756: sub rsi, rax
    rsi = t170;

    // 0x1419fe759: imul rsi, rdx
    rsi = t171;

    // 0x1419fe75d: mov rbx, rdx
    rbx = v7200;

    // 0x1419fe760: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4738;

    // 0x1419fe767: sub rdx, rax
    rdx = t172;

    // 0x1419fe774: imul rdi, r8
    rdi = t173;

    // 0x1419fe782: imul r10, r8
    r10 = t174;

    // 0x1419fe786: sub r8, rax
    r8 = t175;

    // 0x1419fe789: sub rdi, rax
    rdi = t176;

    // 0x1419fe78c: sub r10, rax
    r10 = t177;

    // 0x1419fe78f: add rax, rsi
    rax = t178;

    // 0x1419fe792: sub rdx, rsi
    rdx = t179;

    // 0x1419fe795: sub r8, rsi
    r8 = t180;

    // 0x1419fe798: sub rdi, rsi
    rdi = t181;

    // 0x1419fe79b: sub r10, rsi
    r10 = t182;

    // 0x1419fe79e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6360;

    // 0x1419fe7a2: imul rdx, r9
    rdx = v7277;

    // 0x1419fe7a6: add rax, rdx
    rax = t183;

    // 0x1419fe7a9: sub r8, rdx
    r8 = t184;

    // 0x1419fe7ac: sub rdi, rdx
    rdi = t185;

    // 0x1419fe7af: sub r10, rdx
    r10 = t186;

    // 0x1419fe7b2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6606;

    // 0x1419fe7ba: add rax, r8
    rax = v7315;

    // 0x1419fe7bd: sub rdi, r8
    rdi = v7331;

    // 0x1419fe7c0: sub r10, r8
    r10 = v7339;

    // 0x1419fe7c3: mov r11, qword ptr [rbp - 0x30]
    r11 = v6892;

    // 0x1419fe7cb: add rax, rdi
    rax = v7353;

    // 0x1419fe7ce: sub r10, rdi
    r10 = v7369;

    // 0x1419fe7d5: add r10, rax
    r10 = v7383;

    // 0x1419fe7e6: mov r8, r14
    r8 = v6861;

    // 0x1419fe7ec: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2877;

    // 0x1419fe7f3: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4684;

    // 0x1419fe7fa: sub rdx, rsi
    rdx = t187;

    // 0x1419fe7fd: add rdx, rax
    rdx = t188;

    // 0x1419fe80a: add rax, rdx
    rax = t189;

    // 0x1419fe80d: mov r10, rbx
    r10 = v7221;

    // 0x1419fe810: imul rax, rbx
    rax = t190;

    // 0x1419fe814: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5521;

    // 0x1419fe81b: sub rbx, rsi
    rbx = t191;

    // 0x1419fe81e: mov rdx, rsi
    rdx = v7435;

    // 0x1419fe821: sub rbx, rax
    rbx = t192;

    // 0x1419fe824: imul rbx, r9
    rbx = v7481;

    // 0x1419fe828: mov rsi, r9
    rsi = v7309;

    // 0x1419fe82b: add rbx, rax
    rbx = t193;

    // 0x1419fe838: imul rax, rdx
    rax = t194;

    // 0x1419fe846: imul r13, rdx
    r13 = t195;

    // 0x1419fe84a: lea rdi, [rbx + rdx]
    rdi = t196;

    // 0x1419fe84e: sub rax, rbx
    rax = t197;

    // 0x1419fe851: sub r13, rbx
    r13 = t198;

    // 0x1419fe854: neg rbx
    rbx = t199;

    // 0x1419fe85b: mov r14, rcx
    r14 = v7347;

    // 0x1419fe85e: add rdi, rbx
    rdi = v7515;

    // 0x1419fe861: sub rax, rbx
    rax = v7517;

    // 0x1419fe864: sub r13, rbx
    r13 = v7525;

    // 0x1419fe86b: add rdi, rax
    rdi = v7547;

    // 0x1419fe86e: sub r13, rax
    r13 = v7563;

    // 0x1419fe875: add r13, rdi
    r13 = v7575;

    // 0x1419fe882: mov rdx, r8
    rdx = v7424;

    // 0x1419fe888: mov r9, qword ptr [rbp - 0x100]
    r9 = v4697;

    // 0x1419fe88f: sub rax, r9
    rax = t200;

    // 0x1419fe89c: add rdi, rax
    rdi = t201;

    // 0x1419fe89f: mov rcx, r10
    rcx = v7463;

    // 0x1419fe8a6: imul rdi, r10
    rdi = t202;

    // 0x1419fe8b7: sub r8, r9
    r8 = t203;

    // 0x1419fe8ba: sub r8, rdi
    r8 = t204;

    // 0x1419fe8c7: add r10, r8
    r10 = t205;

    // 0x1419fe8ca: imul r10, rsi
    r10 = v7678;

    // 0x1419fe8ce: add r10, rdi
    r10 = t206;

    // 0x1419fe8d1: add r9, r10
    r9 = t207;

    // 0x1419fe8d4: mov rbx, r12
    rbx = v6999;

    // 0x1419fe8d7: mov rax, r11
    rax = v7377;

    // 0x1419fe8da: or rbx, r11
    rbx = v7377;

    // 0x1419fe8dd: mov rdi, rbx
    rdi = v7710;

    // 0x1419fe8e0: or rdi, r14
    rdi = v7545;

    // 0x1419fe8e3: neg r10
    r10 = t208;

    // 0x1419fe8ea: add r10, r9
    r10 = v7698;

    // 0x1419fe8f7: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3828;

    // 0x1419fe902: mov r9, qword ptr [rbp - 0x90]
    r9 = v4339;

    // 0x1419fe90c: imul rdi, qword ptr [rbp - 0x60]
    rdi = t209;

    // 0x1419fe911: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5080;

    // 0x1419fe918: sub r11, rdi
    r11 = t210;

    // 0x1419fe91b: imul r11, rcx
    r11 = t211;

    // 0x1419fe91f: add r11, rdi
    r11 = t212;

    // 0x1419fe922: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5576;

    // 0x1419fe926: sub rcx, r11
    rcx = t213;

    // 0x1419fe933: mov rdi, rdx
    rdi = v7748;

    // 0x1419fe93a: sub rdi, r11
    rdi = t214;

    // 0x1419fe93d: sub r15, r11
    r15 = t215;

    // 0x1419fe940: sub r8, r11
    r8 = t214;

    // 0x1419fe943: mov rdx, r9
    rdx = v7754;

    // 0x1419fe946: add r9, r11
    r9 = t216;

    // 0x1419fe949: sub rdi, rdx
    rdi = t217;

    // 0x1419fe94c: sub r8, rdx
    r8 = t218;

    // 0x1419fe94f: imul rcx, rsi
    rcx = v7792;

    // 0x1419fe953: add r9, rcx
    r9 = t219;

    // 0x1419fe956: sub rdi, rcx
    rdi = t220;

    // 0x1419fe959: sub r15, rcx
    r15 = t221;

    // 0x1419fe95c: sub r8, rcx
    r8 = t222;

    // 0x1419fe963: add r9, rdi
    r9 = v7862;

    // 0x1419fe966: sub r15, rdi
    r15 = v7878;

    // 0x1419fe969: sub r8, rdi
    r8 = v7886;

    // 0x1419fe970: add r9, r15
    r9 = v7898;

    // 0x1419fe973: sub r8, r15
    r8 = v7914;

    // 0x1419fe981: add r8, r9
    r8 = v7926;

    // 0x1419fe984: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3307;

    // 0x1419fe98b: or rdx, qword ptr [rbp - 0x130]
    rdx = t223;

    // 0x1419fe992: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3336;

    // 0x1419fe999: or rcx, rdx
    rcx = t224;

    // 0x1419fe99c: or rcx, rsi
    rcx = t225;

    // 0x1419fe99f: or rcx, qword ptr [rbp - 0x20]
    rcx = t226;

    // 0x1419fe9a3: or rcx, rbx
    rcx = v7990;

    // 0x1419fe9a6: or rcx, qword ptr [rbp - 0x10]
    rcx = t227;

    // 0x1419fe9aa: or rcx, r14
    rcx = v8004;

    // 0x1419fe9b7: imul rdi, rcx
    rdi = t228;

    // 0x1419fe9c5: add r9, rdi
    r9 = t229;

    // 0x1419fe9c8: imul r9, qword ptr [rbp - 0x108]
    r9 = t230;

    // 0x1419fe9da: imul rdi, rcx
    rdi = t231;

    // 0x1419fe9e8: add r14, rdi
    r14 = t232;

    // 0x1419fe9f3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2877;

    // 0x1419fe9fa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4738;

    // 0x1419fea01: sub rdx, rcx
    rdx = t233;

    // 0x1419fea0e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x1419fea18: sub rdx, rdi
    rdx = t234;

    // 0x1419fea25: add r15, rdx
    r15 = t235;

    // 0x1419fea28: mov rax, qword ptr [rbp - 0xe0]
    rax = v6092;

    // 0x1419fea2f: or rax, qword ptr [rbp - 0x68]
    rax = t236;

    // 0x1419fea45: add r11, rcx
    r11 = v8058;

    // 0x1419fea48: mov rdx, rcx
    rdx = v8058;

    // 0x1419fea57: or rax, qword ptr [rbp - 0x70]
    rax = t237;

    // 0x1419fea5f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x1419fea66: mov rax, qword ptr [rbp - 0x18]
    rax = v7149;

    // 0x1419fea6d: mov rax, qword ptr [rbp - 0x58]
    rax = v7403;

    // 0x1419fea9c: mov r10, rdx
    r10 = v8150;

    // 0x1419fea9f: setne al
    rax = t238;

    // 0x1419feaa2: or al, cl
    rax = t238;

    // 0x1419feaa4: and al, r12b
    rax = t239;

    // 0x1419feaa7: mov r11, qword ptr [rbp - 0x40]
    r11 = v6360;

    // 0x1419feaab: or rbx, r11
    rbx = v8262;

    // 0x1419feaae: movzx eax, al
    rax = t240;

    // 0x1419feab1: or rbx, rax
    rbx = t241;

    // 0x1419feab4: mov r14, qword ptr [rbp - 0x28]
    r14 = v6606;

    // 0x1419feab8: or rbx, r14
    rbx = v8275;

    // 0x1419feabb: imul rbx, r15
    rbx = t242;

    // 0x1419feacc: add rax, rbx
    rax = t243;

    // 0x1419feaed: mov r8, qword ptr [rbp - 0x118]
    r8 = v4764;

    // 0x1419feaf4: imul rax, r8
    rax = t244;

    // 0x1419feaf8: sub rax, rcx
    rax = t245;

    // 0x1419feb05: add rax, rdx
    rax = t246;

    // 0x1419feb08: mov r9, qword ptr [rbp - 0x60]
    r9 = v3366;

    // 0x1419feb0c: imul rax, r9
    rax = t247;

    // 0x1419feb10: add rax, rcx
    rax = t248;

    // 0x1419feb13: sub rdi, rax
    rdi = t249;

    // 0x1419feb20: add rcx, rdi
    rcx = t250;

    // 0x1419feb23: imul rcx, qword ptr [rbp - 0x38]
    rcx = t251;

    // 0x1419feb35: sub rdx, rax
    rdx = t252;

    // 0x1419feb38: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5496;

    // 0x1419feb3c: add rbx, rdx
    rbx = v8404;

    // 0x1419feb3f: sub rbx, rcx
    rbx = t253;

    // 0x1419feb42: imul rbx, r11
    rbx = v8422;

    // 0x1419feb46: mov r15, r11
    r15 = v8262;

    // 0x1419feb49: lea rsi, [rdx + r8]
    rsi = t254;

    // 0x1419feb4d: mov r11, r8
    r11 = v8335;

    // 0x1419feb50: sub rsi, rcx
    rsi = t255;

    // 0x1419feb53: sub rsi, rbx
    rsi = t256;

    // 0x1419feb5a: sub rdi, rax
    rdi = t257;

    // 0x1419feb5d: sub rdi, rcx
    rdi = t258;

    // 0x1419feb60: sub rdi, rbx
    rdi = t259;

    // 0x1419feb63: sub rdi, rsi
    rdi = v8476;

    // 0x1419feb70: add r8, rdi
    r8 = t260;

    // 0x1419feb7d: imul rdi, r11
    rdi = t261;

    // 0x1419feb81: add rdi, rdx
    rdi = t262;

    // 0x1419feb84: sub rdi, rcx
    rdi = t263;

    // 0x1419feb87: add rcx, rax
    rcx = t264;

    // 0x1419feb8a: sub rdi, rbx
    rdi = t265;

    // 0x1419feb8d: add rcx, rbx
    rcx = t266;

    // 0x1419feb90: sub rdi, rsi
    rdi = v8532;

    // 0x1419feb93: add rcx, rsi
    rcx = v8540;

    // 0x1419feb96: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6892;

    // 0x1419feb9e: sub rdi, r8
    rdi = v8548;

    // 0x1419feba1: add rcx, r8
    rcx = v8556;

    // 0x1419febae: add rax, rcx
    rax = t267;

    // 0x1419febb1: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6999;

    // 0x1419febbc: add rax, rdi
    rax = v8588;

    // 0x1419febc6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5754;

    // 0x1419febca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7057;

    // 0x1419febce: sub rdx, rcx
    rdx = t268;

    // 0x1419febdb: add rax, rdx
    rax = t269;

    // 0x1419febde: add rcx, qword ptr [rbp - 0xb8]
    rcx = t270;

    // 0x1419febe5: mov rdx, rcx
    rdx = v8643;

    // 0x1419febf2: add rcx, rdx
    rcx = t271;

    // 0x1419febf9: add rcx, rax
    rcx = v8655;

    // 0x1419fec0d: imul rcx, r9
    rcx = t272;

    // 0x1419fec1b: add rax, rcx
    rax = t273;

    // 0x1419fec1e: imul rax, qword ptr [rbp - 0x20]
    rax = v8694;

    // 0x1419fec23: sub rcx, rax
    rcx = t274;

    // 0x1419fec30: add rdx, rcx
    rdx = t275;

    // 0x1419fec33: imul rdx, qword ptr [rbp - 0x10]
    rdx = t276;

    // 0x1419fec38: sub rcx, rdx
    rcx = t277;

    // 0x1419fec45: add rsi, rcx
    rsi = t278;

    // 0x1419fec48: imul rsi, r15
    rsi = v8738;

    // 0x1419fec4c: sub rcx, rsi
    rcx = t279;

    // 0x1419fec59: add rdi, rcx
    rdi = t280;

    // 0x1419fec60: sub rcx, rdi
    rcx = v8750;

    // 0x1419fec6d: add r8, rcx
    r8 = t281;

    // 0x1419fec74: sub rcx, r8
    rcx = v8772;

    // 0x1419fec81: add r9, rcx
    r9 = t282;

    // 0x1419fec88: add rax, qword ptr [rbp - 0x138]
    rax = t283;

    // 0x1419fec8f: add rax, rdx
    rax = t284;

    // 0x1419fec92: add rax, rsi
    rax = t285;

    // 0x1419fec95: add rax, rdi
    rax = v8832;

    // 0x1419fec98: add rax, r8
    rax = v8840;

    // 0x1419fec9b: add rax, r9
    rax = v8848;

    // 0x1419feca8: add rcx, rax
    rcx = t286;

    // 0x1419fecab: add rcx, qword ptr [rbp - 0x18]
    rcx = t287;

    // 0x1419fecaf: mov r12, r10
    r12 = v8244;

    // 0x1419fecb9: pop rbp
    rbp = v2057;

    // 0x140483097: mov rsp, r12
    rsp = v8882;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8165;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7595;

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
    r9 = v7738;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7957;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8034;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8054;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8305;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8602;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404830a7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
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
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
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
    *(uint8_t*)0x7fff001feecf = t309;
    *(uint8_t*)0x7fff001feece = t310;
    *(uint8_t*)0x7fff001feecd = t311;
    *(uint8_t*)0x7fff001feecc = t312;
    *(uint8_t*)0x7fff001feecb = t313;
    *(uint8_t*)0x7fff001feeca = t314;
    *(uint8_t*)0x7fff001feec9 = t315;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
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
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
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
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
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

    // 0x14045dd0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402116af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402116c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419fd995: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419fd9c4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb75b8b6eed946b5;

    // 0x1419fd9d6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb75b8b6eed946b6;

    // 0x1419fd9dc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2834;

    // 0x1419fd9ec: cmp r14, rax
    *(bytes<0>*)<sym> = 0x56d92e4f6c60881c;

    // 0x1419fd9f3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x1419fda09: cmp r14, rax
    *(bytes<0>*)<sym> = 0x56d92e4f6c60881b;

    // 0x1419fda0f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1419fda3e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2946;

    // 0x1419fda84: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3024;

    // 0x1419fdac4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t372;
    *(uint8_t*)0x7fff001fedde = t373;
    *(uint8_t*)0x7fff001feddd = t374;
    *(uint8_t*)0x7fff001feddc = t375;
    *(uint8_t*)0x7fff001feddb = t376;
    *(uint8_t*)0x7fff001fedda = t377;
    *(uint8_t*)0x7fff001fedd9 = t378;
    *(uint64_t*)0x7fff001fedd8 = v3056;

    // 0x1419fdb1a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t379;
    *(uint8_t*)0x7fff001fee16 = t380;
    *(uint8_t*)0x7fff001fee15 = t381;
    *(uint8_t*)0x7fff001fee14 = t382;
    *(uint8_t*)0x7fff001fee13 = t383;
    *(uint8_t*)0x7fff001fee12 = t384;
    *(uint8_t*)0x7fff001fee11 = t385;
    *(uint64_t*)0x7fff001fee10 = v3050;

    // 0x1419fdb37: cmp r10, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x1419fdb3e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3276;

    // 0x1419fdb5d: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3307;

    // 0x1419fdb78: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3336;

    // 0x1419fdb87: and r8d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x1419fdb8a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t388;
    *(uint8_t*)0x7fff001fedd6 = t389;
    *(uint8_t*)0x7fff001fedd5 = t390;
    *(uint8_t*)0x7fff001fedd4 = t391;
    *(uint8_t*)0x7fff001fedd3 = t392;
    *(uint8_t*)0x7fff001fedd2 = t393;
    *(uint8_t*)0x7fff001fedd1 = t394;
    *(uint64_t*)0x7fff001fedd0 = v3366;

    // 0x1419fdc01: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t395;
    *(uint8_t*)0x7fff001fecfe = t396;
    *(uint8_t*)0x7fff001fecfd = t397;
    *(uint8_t*)0x7fff001fecfc = t398;
    *(uint8_t*)0x7fff001fecfb = t399;
    *(uint8_t*)0x7fff001fecfa = t400;
    *(uint8_t*)0x7fff001fecf9 = t401;
    *(uint64_t*)0x7fff001fecf8 = v3484;

    // 0x1419fdc14: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd9be207b726ae06e;

    // 0x1419fdc4d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3574;

    // 0x1419fdc75: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2877;

    // 0x1419fdc7f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3643;

    // 0x1419fdcfe: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3522;

    // 0x1419fdd09: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3809;

    // 0x1419fdd15: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3828;

    // 0x1419fdd59: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3881;

    // 0x1419fdd64: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3908;

    // 0x1419fdd6b: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xab;
    *(uint8_t*)0x7fff001fedae = 0x3d;
    *(uint8_t*)0x7fff001fedad = 0x89;
    *(uint8_t*)0x7fff001fedac = 0xdb;
    *(uint8_t*)0x7fff001fedab = 0xc9;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0xef;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1419fdd7a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3938;

    // 0x1419fddd1: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fddda: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fddf3: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1419fde1f: cmp r14d, 0x8a20ef
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fde2d: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fde40: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fde7a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd2;
    *(uint8_t*)0x7fff001feda6 = 0x39;
    *(uint8_t*)0x7fff001feda5 = 0x8a;
    *(uint8_t*)0x7fff001feda4 = 0x20;
    *(uint8_t*)0x7fff001feda3 = 0xef;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v4339;

    // 0x1419fdf05: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fdf0e: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fdf4a: cmp r10, rdx
    *(bytes<0>*)<sym> = v4412;

    // 0x1419fdf51: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4445;

    // 0x1419fdf61: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x93;
    *(uint8_t*)0x7fff001fed7e = 0x1b;
    *(uint8_t*)0x7fff001fed7d = 0xb2;
    *(uint8_t*)0x7fff001fed7c = 0x52;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x4a;
    *(uint8_t*)0x7fff001fed79 = 0xf4;
    *(uint64_t*)0x7fff001fed78 = v4658;

    // 0x1419fdf6c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t402;
    *(uint8_t*)0x7fff001fed4e = t403;
    *(uint8_t*)0x7fff001fed4d = t404;
    *(uint8_t*)0x7fff001fed4c = t405;
    *(uint8_t*)0x7fff001fed4b = t406;
    *(uint8_t*)0x7fff001fed4a = t407;
    *(uint8_t*)0x7fff001fed49 = t408;
    *(uint64_t*)0x7fff001fed48 = v4671;

    // 0x1419fdf77: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v4684;

    // 0x1419fdf85: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v4697;

    // 0x1419fdf93: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t423;
    *(uint8_t*)0x7fff001fed46 = t424;
    *(uint8_t*)0x7fff001fed45 = t425;
    *(uint8_t*)0x7fff001fed44 = t426;
    *(uint8_t*)0x7fff001fed43 = t427;
    *(uint8_t*)0x7fff001fed42 = t428;
    *(uint8_t*)0x7fff001fed41 = t429;
    *(uint64_t*)0x7fff001fed40 = v4710;

    // 0x1419fdfa8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4725;

    // 0x1419fdfb6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t430;
    *(uint8_t*)0x7fff001fed96 = t431;
    *(uint8_t*)0x7fff001fed95 = t432;
    *(uint8_t*)0x7fff001fed94 = t433;
    *(uint8_t*)0x7fff001fed93 = t434;
    *(uint8_t*)0x7fff001fed92 = t435;
    *(uint8_t*)0x7fff001fed91 = t436;
    *(uint64_t*)0x7fff001fed90 = v4738;

    // 0x1419fdfc4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t437;
    *(uint8_t*)0x7fff001fedfe = t438;
    *(uint8_t*)0x7fff001fedfd = t439;
    *(uint8_t*)0x7fff001fedfc = t440;
    *(uint8_t*)0x7fff001fedfb = t441;
    *(uint8_t*)0x7fff001fedfa = t442;
    *(uint8_t*)0x7fff001fedf9 = t443;
    *(uint64_t*)0x7fff001fedf8 = v4751;

    // 0x1419fdfcf: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t444;
    *(uint8_t*)0x7fff001fed1e = t445;
    *(uint8_t*)0x7fff001fed1d = t446;
    *(uint8_t*)0x7fff001fed1c = t447;
    *(uint8_t*)0x7fff001fed1b = t448;
    *(uint8_t*)0x7fff001fed1a = t449;
    *(uint8_t*)0x7fff001fed19 = t450;
    *(uint64_t*)0x7fff001fed18 = v4764;

    // 0x1419fdfe8: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fed77 = 0x32;
    *(uint8_t*)0x7fff001fed76 = 0x44;
    *(uint8_t*)0x7fff001fed75 = 0x54;
    *(uint8_t*)0x7fff001fed74 = 0xb5;
    *(uint8_t*)0x7fff001fed73 = 0x54;
    *(uint8_t*)0x7fff001fed72 = 0x93;
    *(uint8_t*)0x7fff001fed71 = 0xf4;
    *(uint64_t*)0x7fff001fed70 = v4781;

    // 0x1419fe03e: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe045: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe053: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe05f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe079: mov dword ptr [r8 + rdi], ecx
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint32_t*)0x7fff001ff0c0 = 0x0;

    // 0x1419fe0ae: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xa;
    *(uint8_t*)0x7fff001fed66 = 0x79;
    *(uint8_t*)0x7fff001fed65 = 0x5d;
    *(uint8_t*)0x7fff001fed64 = 0xc5;
    *(uint8_t*)0x7fff001fed63 = 0x22;
    *(uint8_t*)0x7fff001fed62 = 0x45;
    *(uint8_t*)0x7fff001fed61 = 0xd5;
    *(uint64_t*)0x7fff001fed60 = v5080;

    // 0x1419fe0b5: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t451;
    *(uint8_t*)0x7fff001fed2e = t452;
    *(uint8_t*)0x7fff001fed2d = t453;
    *(uint8_t*)0x7fff001fed2c = t454;
    *(uint8_t*)0x7fff001fed2b = t455;
    *(uint8_t*)0x7fff001fed2a = t456;
    *(uint8_t*)0x7fff001fed29 = t457;
    *(uint64_t*)0x7fff001fed28 = v4723;

    // 0x1419fe14b: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe152: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x1c7281;

    // 0x1419fe187: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe192: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419fe1a5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x5e7de08;

    // 0x1419fe1b9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5496;

    // 0x1419fe1d2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5521;

    // 0x1419fe1fb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xc2;
    *(uint8_t*)0x7fff001fedbe = 0x83;
    *(uint8_t*)0x7fff001fedbd = 0x71;
    *(uint8_t*)0x7fff001fedbc = 0xa0;
    *(uint8_t*)0x7fff001fedbb = 0x10;
    *(uint8_t*)0x7fff001fedba = 0xa8;
    *(uint8_t*)0x7fff001fedb9 = 0xd1;
    *(uint64_t*)0x7fff001fedb8 = v5576;

    // 0x1419fe28d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t458;
    *(uint8_t*)0x7fff001fedb6 = t459;
    *(uint8_t*)0x7fff001fedb5 = t460;
    *(uint8_t*)0x7fff001fedb4 = t461;
    *(uint8_t*)0x7fff001fedb3 = t462;
    *(uint8_t*)0x7fff001fedb2 = t463;
    *(uint8_t*)0x7fff001fedb1 = t464;
    *(uint64_t*)0x7fff001fedb0 = v5754;

    // 0x1419fe2d7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t465;
    *(uint8_t*)0x7fff001fedce = t466;
    *(uint8_t*)0x7fff001fedcd = t467;
    *(uint8_t*)0x7fff001fedcc = t468;
    *(uint8_t*)0x7fff001fedcb = t469;
    *(uint8_t*)0x7fff001fedca = t470;
    *(uint8_t*)0x7fff001fedc9 = t471;
    *(uint64_t*)0x7fff001fedc8 = v5845;

    // 0x1419fe31a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t472;
    *(uint8_t*)0x7fff001fedc6 = t473;
    *(uint8_t*)0x7fff001fedc5 = t474;
    *(uint8_t*)0x7fff001fedc4 = t475;
    *(uint8_t*)0x7fff001fedc3 = t476;
    *(uint8_t*)0x7fff001fedc2 = t477;
    *(uint8_t*)0x7fff001fedc1 = t478;
    *(uint64_t*)0x7fff001fedc0 = v5925;

    // 0x1419fe341: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5965;

    // 0x1419fe393: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = 0x94;
    *(uint8_t*)0x7fff001ff00e = 0xbc;
    *(uint8_t*)0x7fff001ff00d = 0xfb;
    *(uint8_t*)0x7fff001ff00c = 0xc1;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v5693;

    // 0x1419fe3b4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t479;
    *(uint8_t*)0x7fff001fed56 = t480;
    *(uint8_t*)0x7fff001fed55 = t481;
    *(uint8_t*)0x7fff001fed54 = t482;
    *(uint8_t*)0x7fff001fed53 = t483;
    *(uint8_t*)0x7fff001fed52 = t484;
    *(uint8_t*)0x7fff001fed51 = t485;
    *(uint64_t*)0x7fff001fed50 = v6092;

    // 0x1419fe3c3: movzx eax, al
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x1419fe3c6: and ecx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1419fe3cb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v6119;

    // 0x1419fe48e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6360;

    // 0x1419fe4a5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x86f8701a35d0af4e;

    // 0x1419fe4e9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x91f2b37db9aabad5;

    // 0x1419fe529: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6184fc7976a2c13;

    // 0x1419fe561: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6606;

    // 0x1419fe653: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6892;

    // 0x1419fe69e: cmp r13, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x1419fe6e1: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t497;
    *(uint8_t*)0x7fff001fede6 = t498;
    *(uint8_t*)0x7fff001fede5 = t499;
    *(uint8_t*)0x7fff001fede4 = t500;
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint64_t*)0x7fff001fede0 = v7057;

    // 0x1419fe71f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t504;
    *(uint8_t*)0x7fff001fee1e = t505;
    *(uint8_t*)0x7fff001fee1d = t506;
    *(uint8_t*)0x7fff001fee1c = t507;
    *(uint8_t*)0x7fff001fee1b = t508;
    *(uint8_t*)0x7fff001fee1a = t509;
    *(uint8_t*)0x7fff001fee19 = t510;
    *(uint64_t*)0x7fff001fee18 = v7149;

    // 0x1419fe7d8: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t511;
    *(uint8_t*)0x7fff001fedde = t512;
    *(uint8_t*)0x7fff001feddd = t513;
    *(uint8_t*)0x7fff001feddc = t514;
    *(uint8_t*)0x7fff001feddb = t515;
    *(uint8_t*)0x7fff001fedda = t516;
    *(uint8_t*)0x7fff001fedd9 = t517;
    *(uint64_t*)0x7fff001fedd8 = v7403;

    // 0x1419fe8a2: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t518;
    *(uint8_t*)0x7fff001fedfe = t519;
    *(uint8_t*)0x7fff001fedfd = t520;
    *(uint8_t*)0x7fff001fedfc = t521;
    *(uint8_t*)0x7fff001fedfb = t522;
    *(uint8_t*)0x7fff001fedfa = t523;
    *(uint8_t*)0x7fff001fedf9 = t524;
    *(uint64_t*)0x7fff001fedf8 = v7463;

    // 0x1419fe97a: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6999;

    // 0x1419fea6a: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v8152;

    // 0x1419fea71: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v8165;

    // 0x1419fea75: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
    *(uint64_t*)0x7fff001fee70 = v7595;

    // 0x1419fea79: mov qword ptr [rdx + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8118;

    // 0x1419fea80: mov qword ptr [rdx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v7738;

    // 0x1419fea87: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t553;
    *(uint8_t*)0x7fff001fef36 = t554;
    *(uint8_t*)0x7fff001fef35 = t555;
    *(uint8_t*)0x7fff001fef34 = t556;
    *(uint8_t*)0x7fff001fef33 = t557;
    *(uint8_t*)0x7fff001fef32 = t558;
    *(uint8_t*)0x7fff001fef31 = t559;
    *(uint64_t*)0x7fff001fef30 = v7957;

    // 0x1419fea8e: mov qword ptr [rdx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v8034;

    // 0x1419fea95: mov qword ptr [rdx + 0x128], r14
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8054;

    // 0x1419feaae: movzx eax, al
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x1419feacf: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t569;
    *(uint8_t*)0x7fff001fef96 = t570;
    *(uint8_t*)0x7fff001fef95 = t571;
    *(uint8_t*)0x7fff001fef94 = t572;
    *(uint8_t*)0x7fff001fef93 = t573;
    *(uint8_t*)0x7fff001fef92 = t574;
    *(uint8_t*)0x7fff001fef91 = t575;
    *(uint64_t*)0x7fff001fef90 = v8305;

    // 0x1419febbf: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t576;
    *(uint8_t*)0x7fff001fefb6 = t577;
    *(uint8_t*)0x7fff001fefb5 = t578;
    *(uint8_t*)0x7fff001fefb4 = t579;
    *(uint8_t*)0x7fff001fefb3 = t580;
    *(uint8_t*)0x7fff001fefb2 = t581;
    *(uint8_t*)0x7fff001fefb1 = t582;
    *(uint64_t*)0x7fff001fefb0 = v8602;

    // 0x1419febfc: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t583;
    *(uint8_t*)0x7fff001fefde = t584;
    *(uint8_t*)0x7fff001fefdd = t585;
    *(uint8_t*)0x7fff001fefdc = t586;
    *(uint8_t*)0x7fff001fefdb = t587;
    *(uint8_t*)0x7fff001fefda = t588;
    *(uint8_t*)0x7fff001fefd9 = t589;
    *(uint64_t*)0x7fff001fefd8 = v8667;

    // 0x14048309a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x14048309f;

    // 0x1404830a7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1404830ab;

    // 0x94bcfbc1001c7281: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t590;
    *(uint8_t*)0x94bcfbc1001c7281 = t590;

    // 0x94bcfbc1001c7283: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t591;
    *(uint8_t*)0x94bcfbc1001c7281 = t591;

    // 0x94bcfbc1001c7285: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t592;
    *(uint8_t*)0x94bcfbc1001c7281 = t592;

    // 0x94bcfbc1001c7287: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t593;
    *(uint8_t*)0x94bcfbc1001c7281 = t593;

    // 0x94bcfbc1001c7289: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t594;
    *(uint8_t*)0x94bcfbc1001c7281 = t594;

    // 0x94bcfbc1001c728b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t595;
    *(uint8_t*)0x94bcfbc1001c7281 = t595;

    // 0x94bcfbc1001c728d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t596;
    *(uint8_t*)0x94bcfbc1001c7281 = t596;

    // 0x94bcfbc1001c728f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t597;
    *(uint8_t*)0x94bcfbc1001c7281 = t597;

    // 0x94bcfbc1001c7291: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t598;
    *(uint8_t*)0x94bcfbc1001c7281 = t598;

    // 0x94bcfbc1001c7293: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t599;
    *(uint8_t*)0x94bcfbc1001c7281 = t599;

    // 0x94bcfbc1001c7295: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t600;
    *(uint8_t*)0x94bcfbc1001c7281 = t600;

    // 0x94bcfbc1001c7297: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t601;
    *(uint8_t*)0x94bcfbc1001c7281 = t601;

    // 0x94bcfbc1001c7299: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t602;
    *(uint8_t*)0x94bcfbc1001c7281 = t602;

    // 0x94bcfbc1001c729b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t603;
    *(uint8_t*)0x94bcfbc1001c7281 = t603;

    // 0x94bcfbc1001c729d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t604;
    *(uint8_t*)0x94bcfbc1001c7281 = t604;

    // 0x94bcfbc1001c729f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t605;
    *(uint8_t*)0x94bcfbc1001c7281 = t605;

    // 0x94bcfbc1001c72a1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t606;
    *(uint8_t*)0x94bcfbc1001c7281 = t606;

    // 0x94bcfbc1001c72a3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t607;
    *(uint8_t*)0x94bcfbc1001c7281 = t607;

    // 0x94bcfbc1001c72a5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t608;
    *(uint8_t*)0x94bcfbc1001c7281 = t608;

    // 0x94bcfbc1001c72a7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t609;
    *(uint8_t*)0x94bcfbc1001c7281 = t609;

    // 0x94bcfbc1001c72a9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t610;
    *(uint8_t*)0x94bcfbc1001c7281 = t610;

    // 0x94bcfbc1001c72ab: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t611;
    *(uint8_t*)0x94bcfbc1001c7281 = t611;

    // 0x94bcfbc1001c72ad: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t612;
    *(uint8_t*)0x94bcfbc1001c7281 = t612;

    // 0x94bcfbc1001c72af: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t613;
    *(uint8_t*)0x94bcfbc1001c7281 = t613;

    // 0x94bcfbc1001c72b1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t614;
    *(uint8_t*)0x94bcfbc1001c7281 = t614;

    // 0x94bcfbc1001c72b3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t615;
    *(uint8_t*)0x94bcfbc1001c7281 = t615;

    // 0x94bcfbc1001c72b5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t616;
    *(uint8_t*)0x94bcfbc1001c7281 = t616;

    // 0x94bcfbc1001c72b7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t617;
    *(uint8_t*)0x94bcfbc1001c7281 = t617;

    // 0x94bcfbc1001c72b9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t618;
    *(uint8_t*)0x94bcfbc1001c7281 = t618;

    // 0x94bcfbc1001c72bb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t619;
    *(uint8_t*)0x94bcfbc1001c7281 = t619;

    // 0x94bcfbc1001c72bd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t620;
    *(uint8_t*)0x94bcfbc1001c7281 = t620;

    // 0x94bcfbc1001c72bf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t621;
    *(uint8_t*)0x94bcfbc1001c7281 = t621;

    // 0x94bcfbc1001c72c1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t622;
    *(uint8_t*)0x94bcfbc1001c7281 = t622;

    // 0x94bcfbc1001c72c3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t623;
    *(uint8_t*)0x94bcfbc1001c7281 = t623;

    // 0x94bcfbc1001c72c5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t624;
    *(uint8_t*)0x94bcfbc1001c7281 = t624;

    // 0x94bcfbc1001c72c7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t625;
    *(uint8_t*)0x94bcfbc1001c7281 = t625;

    // 0x94bcfbc1001c72c9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t626;
    *(uint8_t*)0x94bcfbc1001c7281 = t626;

    // 0x94bcfbc1001c72cb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t627;
    *(uint8_t*)0x94bcfbc1001c7281 = t627;

    // 0x94bcfbc1001c72cd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t628;
    *(uint8_t*)0x94bcfbc1001c7281 = t628;

    // 0x94bcfbc1001c72cf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t629;
    *(uint8_t*)0x94bcfbc1001c7281 = t629;

    // 0x94bcfbc1001c72d1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t630;
    *(uint8_t*)0x94bcfbc1001c7281 = t630;

    // 0x94bcfbc1001c72d3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t631;
    *(uint8_t*)0x94bcfbc1001c7281 = t631;

    // 0x94bcfbc1001c72d5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t632;
    *(uint8_t*)0x94bcfbc1001c7281 = t632;
```
