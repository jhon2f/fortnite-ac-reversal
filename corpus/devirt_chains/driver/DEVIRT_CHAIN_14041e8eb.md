# Devirtualized pseudocode — chain driver_14041e8eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041e8eb` |
| seed | `0x18ca6e58aad8897d` |
| insns_emulated | `2244` |
| expected_insns | `2183` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14049c4aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1983 |
| raw mem_writes | 2250 |
| stmts after lifting | 4233 |
| constant-only writes before fold | 2745 |
| constant-only writes after fold  | 2745 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 1736 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff140
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3928 & v3926)
    t2 = (0x18 + v3332)
    t3 = (v3937 & v3926)
    t4 = (v3332 >> 0x25)
    t5 = zext<?>(v3961)
    t6 = (v3962 << 0x25)
    t7 = (v3939 - v3977)
    t8 = (v3979 + v3970)
    t9 = (v4068 - v4075)
   t10 = (v4085 + v4077)
   t11 = (v4118 * v4120)
   t12 = -(v4222)
   t13 = (v5124 * v5109)
   t14 = (v5525 * v5510)
   t15 = zext<?>(v5651)
   t16 = zext<?>(v5654)
   t17 = zext<?>(v5662)
   t18 = zext<?>(v5671)
   t19 = zext<?>(v5680)
   t20 = (v5638 >> 0x1a)
   t21 = concat(0x0, (((~(v5724) & ~(v5728)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v5732)
   t23 = zext<?>(v5743)
   t24 = zext<?>(v5759)
   t25 = (v5760 << 0x1a)
   t26 = (v5681 | v5930)
   t27 = zext<?>(v5969)
   t28 = (v5977 >> 0x34)
   t29 = concat(0x0, (extract<15:0>(v5979) + zext<?>(v5988)))
   t30 = concat(0x0, (((~(v6011) & ~(v6015)) == 1) ? 0x1 : 0x0))
   t31 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v6065)
   t33 = zext<?>(v6073)
   t34 = zext<?>(v6081)
   t35 = (v5937 & v6090)
   t36 = (v6092 - v6111)
   t37 = (v6119 + v6127)
   t38 = (v6082 << 0x34)
   t39 = (v6129 + v6137)
   t40 = (v7262 ^ v7258)
   t41 = (v7264 * v7258)
   t42 = (v7275 >> 0x3c)
   t43 = (v7284 >> 0x20)
   t44 = (v7286 >> (zext<64>(extract<7:0>(v7277)) & 0x3f))
   t45 = (v7293 ^ v7271)
   t46 = (v7311 * v7258)
   t47 = (v7324 ^ v7322)
   t48 = (v7326 * v7322)
   t49 = (v7337 >> 0x3c)
   t50 = (v7346 >> 0x20)
   t51 = (v7348 >> (zext<64>(extract<7:0>(v7339)) & 0x3f))
   t52 = (v7355 ^ v7333)
   t53 = (v7362 * v7322)
   t54 = (v7318 ^ v7369)
   t55 = (v7382 ^ v7380)
   t56 = (v7384 * v7380)
   t57 = (v7395 >> 0x3c)
   t58 = (v7404 >> 0x20)
   t59 = (v7406 >> (zext<64>(extract<7:0>(v7397)) & 0x3f))
   t60 = (v7420 ^ v7373)
   t61 = (v7413 ^ v7391)
   t62 = (v7429 * v7380)
   t63 = (v7436 ^ v7369)
   t64 = (v7447 ^ v7440)
   t65 = (v7449 | v7422)
   t66 = (v7465 ^ v7463)
   t67 = (v7467 * v7463)
   t68 = (v7478 >> 0x3c)
   t69 = (v7487 >> 0x20)
   t70 = (v7489 >> (zext<64>(extract<7:0>(v7480)) & 0x3f))
   t71 = (v7496 ^ v7474)
   t72 = (v7503 * v7463)
   t73 = (v7510 ^ v7369)
   t74 = (v7521 ^ v7514)
   t75 = (v7523 | v7456)
   t76 = concat(0x0, ((v7581 == 1) ? 0x1 : 0x0))
   t77 = (v7609 ^ v7607)
   t78 = (v7611 * v7607)
   t79 = (v7622 >> 0x3c)
   t80 = (v7631 >> 0x20)
   t81 = (v7633 >> (zext<64>(extract<7:0>(v7624)) & 0x3f))
   t82 = (v7640 ^ v7618)
   t83 = (v7647 * v7607)
   t84 = (v7654 ^ v7369)
   t85 = (v7715 + v7707)
   t86 = (v7729 ^ v7725)
   t87 = (v7731 * v7725)
   t88 = (v7742 >> 0x3c)
   t89 = (v7751 >> 0x20)
   t90 = (v7753 >> (zext<64>(extract<7:0>(v7744)) & 0x3f))
   t91 = (v7769 ^ v7767)
   t92 = (v7771 * v7767)
   t93 = (v7782 >> 0x3c)
   t94 = (v7791 >> 0x20)
   t95 = (v7793 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
   t96 = (v7760 ^ v7738)
   t97 = (v7807 * v7725)
   t98 = (v7800 ^ v7778)
   t99 = (v7818 * v7767)
  t100 = (v7825 ^ v7814)
  t101 = (v7836 ^ v7829)
  t102 = (v7847 ^ v7845)
  t103 = (v7849 * v7845)
  t104 = (v7860 >> 0x3c)
  t105 = (v7869 >> 0x20)
  t106 = (v7871 >> (zext<64>(extract<7:0>(v7862)) & 0x3f))
  t107 = (v7878 ^ v7856)
  t108 = (v7885 * v7845)
  t109 = (v7892 ^ v7814)
  t110 = (v7903 ^ v7896)
  t111 = (v7905 | v7838)
  t112 = concat(extract<63:8>(v7838), ((v7978 == 1) ? 0x1 : 0x0))
  t113 = concat(extract<63:8>(v7838), 0x0)
  t114 = (v7991 ^ v7989)
  t115 = (v7993 * v7989)
  t116 = (v8004 >> 0x3c)
  t117 = (v8013 >> 0x20)
  t118 = (v8015 >> (zext<64>(extract<7:0>(v8006)) & 0x3f))
  t119 = (v8022 ^ v8000)
  t120 = (v8029 * v7989)
  t121 = (v8036 ^ v7814)
  t122 = concat(0x0, ((v8055 == 1) ? 0x1 : 0x0))
  t123 = (v8085 ^ v8083)
  t124 = (v8087 * v8083)
  t125 = (v8098 >> 0x3c)
  t126 = (v8107 >> 0x20)
  t127 = (v8109 >> (zext<64>(extract<7:0>(v8100)) & 0x3f))
  t128 = (v8116 ^ v8094)
  t129 = (v8123 * v8083)
  t130 = (v8130 ^ v7814)
  t131 = (v8170 + v8162)
  t132 = (v8217 ^ v8215)
  t133 = (v8219 * v8215)
  t134 = (v8230 >> 0x3c)
  t135 = (v8239 >> 0x20)
  t136 = (v8241 >> (zext<64>(extract<7:0>(v8232)) & 0x3f))
  t137 = (v8257 ^ v8255)
  t138 = (v8259 * v8255)
  t139 = (v8270 >> 0x3c)
  t140 = (v8279 >> 0x20)
  t141 = (v8281 >> (zext<64>(extract<7:0>(v8272)) & 0x3f))
  t142 = (v8248 ^ v8226)
  t143 = (v8295 * v8215)
  t144 = (v8288 ^ v8266)
  t145 = (v8306 * v8255)
  t146 = (v8313 ^ v8302)
  t147 = (v8324 ^ v8317)
  t148 = (v8335 ^ v8333)
  t149 = (v8337 * v8333)
  t150 = (v8348 >> 0x3c)
  t151 = (v8357 >> 0x20)
  t152 = (v8359 >> (zext<64>(extract<7:0>(v8350)) & 0x3f))
  t153 = (v8366 ^ v8344)
  t154 = (v8373 * v8333)
  t155 = (v8380 ^ v8302)
  t156 = (v8391 ^ v8384)
  t157 = (v8402 ^ v8400)
  t158 = (v8404 * v8400)
  t159 = (v8415 >> 0x3c)
  t160 = (v8424 >> 0x20)
  t161 = (v8426 >> (zext<64>(extract<7:0>(v8417)) & 0x3f))
  t162 = (v8393 | v8326)
  t163 = (v8433 ^ v8411)
  t164 = (v8447 * v8400)
  t165 = (v8454 ^ v8302)
  t166 = (v8465 ^ v8458)
  t167 = (v8467 | v8440)
  t168 = concat(0x0, ((v8518 == 1) ? 0x1 : 0x0))
  t169 = (v8535 ^ v8533)
  t170 = (v8537 * v8533)
  t171 = (v8548 >> 0x3c)
  t172 = (v8557 >> 0x20)
  t173 = (v8559 >> (zext<64>(extract<7:0>(v8550)) & 0x3f))
  t174 = (v8566 ^ v8544)
  t175 = (v8573 * v8533)
  t176 = (v8580 ^ v8302)
  t177 = (v8623 + v8615)
  t178 = (v8698 - v7260)
  t179 = (v8735 + v7260)
  t180 = -(v8765)
  t181 = (v8700 - v8781)
  t182 = (v8958 - v8952)
  t183 = (v8913 - v8952)
  t184 = (v9909 + v7658)
  t185 = (v9911 + v9974)
  t186 = (v10031 - v10163)
  t187 = (v10177 * v10163)
  t188 = (v10242 * v10244)
  t189 = -(v10450)
  t190 = (v10466 * v10450)
  t191 = (v10492 - v10450)
  t192 = (v9974 + v8134)
  t193 = (v10597 + v10589)
  t194 = zext<?>(v10951)
  t195 = zext<?>(v11162)
  t196 = zext<?>(v11223)
  t197 = zext<?>(v11554)
  t198 = zext<?>(v11645)
  t199 = -(v13872)
  t200 = (v14025 + v13872)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v3210)
  t286 = extract<55:48>(v3210)
  t287 = extract<47:40>(v3210)
  t288 = extract<39:32>(v3210)
  t289 = extract<31:24>(v3210)
  t290 = extract<23:16>(v3210)
  t291 = extract<15:8>(v3210)
  t292 = extract<63:56>(v3237)
  t293 = extract<55:48>(v3237)
  t294 = extract<47:40>(v3237)
  t295 = extract<39:32>(v3237)
  t296 = extract<31:24>(v3237)
  t297 = extract<23:16>(v3237)
  t298 = extract<15:8>(v3237)
  t299 = extract<63:56>(v3271)
  t300 = extract<55:48>(v3271)
  t301 = extract<47:40>(v3271)
  t302 = extract<39:32>(v3271)
  t303 = extract<31:24>(v3271)
  t304 = extract<23:16>(v3271)
  t305 = extract<15:8>(v3271)
  t306 = extract<63:56>(v3284)
  t307 = extract<55:48>(v3284)
  t308 = extract<47:40>(v3284)
  t309 = extract<39:32>(v3284)
  t310 = extract<31:24>(v3284)
  t311 = extract<23:16>(v3284)
  t312 = extract<15:8>(v3284)
  t313 = extract<63:56>(v3334)
  t314 = extract<55:48>(v3334)
  t315 = extract<47:40>(v3334)
  t316 = extract<39:32>(v3334)
  t317 = extract<31:24>(v3334)
  t318 = extract<23:16>(v3334)
  t319 = extract<15:8>(v3334)
  t320 = (v3939 - v3930)
  t321 = (extract<31:0>(v3946) + zext<?>(v3955))
  t322 = extract<63:56>(v4036)
  t323 = extract<55:48>(v4036)
  t324 = extract<47:40>(v4036)
  t325 = extract<39:32>(v4036)
  t326 = extract<31:24>(v4036)
  t327 = extract<23:16>(v4036)
  t328 = extract<15:8>(v4036)
  t329 = extract<63:56>(v4099)
  t330 = extract<55:48>(v4099)
  t331 = extract<47:40>(v4099)
  t332 = extract<39:32>(v4099)
  t333 = extract<31:24>(v4099)
  t334 = extract<23:16>(v4099)
  t335 = extract<15:8>(v4099)
  t336 = extract<63:56>(v4130)
  t337 = extract<55:48>(v4130)
  t338 = extract<47:40>(v4130)
  t339 = extract<39:32>(v4130)
  t340 = extract<31:24>(v4130)
  t341 = extract<23:16>(v4130)
  t342 = extract<15:8>(v4130)
  t343 = extract<63:56>(v4236)
  t344 = extract<55:48>(v4236)
  t345 = extract<47:40>(v4236)
  t346 = extract<39:32>(v4236)
  t347 = extract<31:24>(v4236)
  t348 = extract<23:16>(v4236)
  t349 = extract<15:8>(v4236)
  t350 = extract<63:56>(v4326)
  t351 = extract<55:48>(v4326)
  t352 = extract<47:40>(v4326)
  t353 = extract<39:32>(v4326)
  t354 = extract<31:24>(v4326)
  t355 = extract<23:16>(v4326)
  t356 = extract<15:8>(v4326)
  t357 = extract<63:56>(v5109)
  t358 = extract<55:48>(v5109)
  t359 = extract<47:40>(v5109)
  t360 = extract<39:32>(v5109)
  t361 = extract<31:24>(v5109)
  t362 = extract<23:16>(v5109)
  t363 = extract<15:8>(v5109)
  t364 = extract<63:56>(v5131)
  t365 = extract<55:48>(v5131)
  t366 = extract<47:40>(v5131)
  t367 = extract<39:32>(v5131)
  t368 = extract<31:24>(v5131)
  t369 = extract<23:16>(v5131)
  t370 = extract<15:8>(v5131)
  t371 = extract<63:56>(v5510)
  t372 = extract<55:48>(v5510)
  t373 = extract<47:40>(v5510)
  t374 = extract<39:32>(v5510)
  t375 = extract<31:24>(v5510)
  t376 = extract<23:16>(v5510)
  t377 = extract<15:8>(v5510)
  t378 = extract<63:56>(v5527)
  t379 = extract<55:48>(v5527)
  t380 = extract<47:40>(v5527)
  t381 = extract<39:32>(v5527)
  t382 = extract<31:24>(v5527)
  t383 = extract<23:16>(v5527)
  t384 = extract<15:8>(v5527)
  t385 = extract<31:0>(v5527)
  t386 = (v5651 & 0x3ffffff)
  t387 = (v5662 + 0x10)
  t388 = (v5671 & 0x3ffffff)
  t389 = -(v5654)
  t390 = (extract<31:0>(v5688) + extract<31:0>(v5730))
  t391 = (v5732 & 0x3ffffff)
  t392 = (v5680 - v5654)
  t393 = (v5732 + zext<?>(v5753))
  t394 = extract<63:56>(v5781)
  t395 = extract<55:48>(v5781)
  t396 = extract<47:40>(v5781)
  t397 = extract<39:32>(v5781)
  t398 = extract<31:24>(v5781)
  t399 = extract<23:16>(v5781)
  t400 = extract<15:8>(v5781)
  t401 = extract<63:56>(v5794)
  t402 = extract<55:48>(v5794)
  t403 = extract<47:40>(v5794)
  t404 = extract<39:32>(v5794)
  t405 = extract<31:24>(v5794)
  t406 = extract<23:16>(v5794)
  t407 = extract<15:8>(v5794)
  t408 = extract<63:56>(v5820)
  t409 = extract<55:48>(v5820)
  t410 = extract<47:40>(v5820)
  t411 = extract<39:32>(v5820)
  t412 = extract<31:24>(v5820)
  t413 = extract<23:16>(v5820)
  t414 = extract<15:8>(v5820)
  t415 = extract<63:56>(v5846)
  t416 = extract<55:48>(v5846)
  t417 = extract<47:40>(v5846)
  t418 = extract<39:32>(v5846)
  t419 = extract<31:24>(v5846)
  t420 = extract<23:16>(v5846)
  t421 = extract<15:8>(v5846)
  t422 = extract<63:56>(v5859)
  t423 = extract<55:48>(v5859)
  t424 = extract<47:40>(v5859)
  t425 = extract<39:32>(v5859)
  t426 = extract<31:24>(v5859)
  t427 = extract<23:16>(v5859)
  t428 = extract<15:8>(v5859)
  t429 = extract<63:56>(v5872)
  t430 = extract<55:48>(v5872)
  t431 = extract<47:40>(v5872)
  t432 = extract<39:32>(v5872)
  t433 = extract<31:24>(v5872)
  t434 = extract<23:16>(v5872)
  t435 = extract<15:8>(v5872)
  t436 = extract<63:56>(v5885)
  t437 = extract<55:48>(v5885)
  t438 = extract<47:40>(v5885)
  t439 = extract<39:32>(v5885)
  t440 = extract<31:24>(v5885)
  t441 = extract<23:16>(v5885)
  t442 = extract<15:8>(v5885)
  t443 = extract<63:56>(v5898)
  t444 = extract<55:48>(v5898)
  t445 = extract<47:40>(v5898)
  t446 = extract<39:32>(v5898)
  t447 = extract<31:24>(v5898)
  t448 = extract<23:16>(v5898)
  t449 = extract<15:8>(v5898)
  t450 = (v5759 & 0x3ffffff)
  t451 = (v5969 - v5743)
  t452 = -(v5743)
  t453 = (extract<31:0>(v6063) & extract<31:0>(v5730))
  t454 = (v6065 | extract<31:0>(v6047))
  t455 = (v6073 + extract<31:0>(v5994))
  t456 = extract<63:56>(v7658)
  t457 = extract<55:48>(v7658)
  t458 = extract<47:40>(v7658)
  t459 = extract<39:32>(v7658)
  t460 = extract<31:24>(v7658)
  t461 = extract<23:16>(v7658)
  t462 = extract<15:8>(v7658)
  t463 = (v8040 - v8047)
  t464 = extract<63:56>(v8134)
  t465 = extract<55:48>(v8134)
  t466 = extract<47:40>(v8134)
  t467 = extract<39:32>(v8134)
  t468 = extract<31:24>(v8134)
  t469 = extract<23:16>(v8134)
  t470 = extract<15:8>(v8134)
  t471 = extract<63:56>(v8885)
  t472 = extract<55:48>(v8885)
  t473 = extract<47:40>(v8885)
  t474 = extract<39:32>(v8885)
  t475 = extract<31:24>(v8885)
  t476 = extract<23:16>(v8885)
  t477 = extract<15:8>(v8885)
  t478 = extract<63:56>(v9027)
  t479 = extract<55:48>(v9027)
  t480 = extract<47:40>(v9027)
  t481 = extract<39:32>(v9027)
  t482 = extract<31:24>(v9027)
  t483 = extract<23:16>(v9027)
  t484 = extract<15:8>(v9027)
  t485 = extract<63:56>(v9662)
  t486 = extract<55:48>(v9662)
  t487 = extract<47:40>(v9662)
  t488 = extract<39:32>(v9662)
  t489 = extract<31:24>(v9662)
  t490 = extract<23:16>(v9662)
  t491 = extract<15:8>(v9662)
  t492 = extract<63:56>(v9675)
  t493 = extract<55:48>(v9675)
  t494 = extract<47:40>(v9675)
  t495 = extract<39:32>(v9675)
  t496 = extract<31:24>(v9675)
  t497 = extract<23:16>(v9675)
  t498 = extract<15:8>(v9675)
  t499 = extract<63:56>(v9864)
  t500 = extract<55:48>(v9864)
  t501 = extract<47:40>(v9864)
  t502 = extract<39:32>(v9864)
  t503 = extract<31:24>(v9864)
  t504 = extract<23:16>(v9864)
  t505 = extract<15:8>(v9864)
  t506 = extract<63:56>(v10223)
  t507 = extract<55:48>(v10223)
  t508 = extract<47:40>(v10223)
  t509 = extract<39:32>(v10223)
  t510 = extract<31:24>(v10223)
  t511 = extract<23:16>(v10223)
  t512 = extract<15:8>(v10223)
  t513 = extract<63:56>(v10552)
  t514 = extract<55:48>(v10552)
  t515 = extract<47:40>(v10552)
  t516 = extract<39:32>(v10552)
  t517 = extract<31:24>(v10552)
  t518 = extract<23:16>(v10552)
  t519 = extract<15:8>(v10552)
  t520 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10561, v10562, v10563, v10564, v10565, v10566, v10567, v10568)
  t521 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v10232, v10233, v10234, v10235, v10236, v10237, v10238, v10239)
  t522 = concat(v9873, v9874, v9875, v9876, v9877, v9878, v9879, v9880, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t523 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v9678, v9679, v9680, v9681, v9682, v9683, v9684, v9685)
  t524 = concat(v9665, v9666, v9667, v9668, v9669, v9670, v9671, v9672, v9652, v9653, v9654, v9655, v9656, v9657, v9658, v9659)
  t525 = extract<63:56>(v10861)
  t526 = extract<55:48>(v10861)
  t527 = extract<47:40>(v10861)
  t528 = extract<39:32>(v10861)
  t529 = extract<31:24>(v10861)
  t530 = extract<23:16>(v10861)
  t531 = extract<15:8>(v10861)
  t532 = extract<63:56>(v14029)
  t533 = extract<55:48>(v14029)
  t534 = extract<47:40>(v14029)
  t535 = extract<39:32>(v14029)
  t536 = extract<31:24>(v14029)
  t537 = extract<23:16>(v14029)
  t538 = extract<15:8>(v14029)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142050cfd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14136b3cb: mov rbp, rsp
    rbp = v2770;

    // 0x14136b3d2: mov r13, r12
    r13 = v2673;

    // 0x14136b3d5: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14136b3dd: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14136b3e5: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14136b435: add r8, rdx
    r8 = v2870;

    // 0x14136b442: mov rdi, r11
    rdi = v2796;

    // 0x14136b445: xor rdi, rsi
    rdi = v2886;

    // 0x14136b44c: mov rcx, rdi
    rcx = v2897;

    // 0x14136b453: mov rdx, rdi
    rdx = v2897;

    // 0x14136b46a: mov r10, r11
    r10 = v2796;

    // 0x14136b46d: xor r10, r9
    r10 = v2933;

    // 0x14136b474: mov rcx, r10
    rcx = v2944;

    // 0x14136b47b: mov rdi, r10
    rdi = v2944;

    // 0x14136b49d: mov r9, r11
    r9 = v2796;

    // 0x14136b4a0: xor r9, rsi
    r9 = v2995;

    // 0x14136b4a7: mov rcx, r9
    rcx = v3006;

    // 0x14136b4ae: mov r10, r9
    r10 = v3006;

    // 0x14136b4ea: mov r9, r11
    r9 = v2796;

    // 0x14136b4f1: xor r9, rsi
    r9 = v3083;

    // 0x14136b4f8: mov rcx, r9
    rcx = v3105;

    // 0x14136b4ff: mov r10, r9
    r10 = v3105;

    // 0x14136b533: mov r9, r11
    r9 = v2796;

    // 0x14136b536: xor r9, rdi
    r9 = v3177;

    // 0x14136b53d: mov rcx, r9
    rcx = v3188;

    // 0x14136b544: mov r11, r9
    r11 = v3188;

    // 0x14136b54b: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14136b554: shr r11, cl
    r11 = v3203;

    // 0x14136b55a: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14136b577: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14136b580: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14136b59d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14136b5a9: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x14136b5b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14136b5bd: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x14136b61b: mov r11, r9
    r11 = v3351;

    // 0x14136b61e: xor r11, rdx
    r11 = v3420;

    // 0x14136b625: mov rcx, r11
    rcx = v3431;

    // 0x14136b62c: mov r8, r11
    r8 = v3431;

    // 0x14136b64a: mov r11, r9
    r11 = v3351;

    // 0x14136b64d: xor r11, rdx
    r11 = v3479;

    // 0x14136b654: mov rcx, r11
    rcx = v3490;

    // 0x14136b65b: mov rax, r11
    rax = v3490;

    // 0x14136b686: mov r11, r9
    r11 = v3351;

    // 0x14136b689: xor r11, r8
    r11 = v3546;

    // 0x14136b690: mov rcx, r11
    rcx = v3557;

    // 0x14136b697: mov rbx, r11
    rbx = v3557;

    // 0x14136b69e: shr rbx, cl
    rbx = v3572;

    // 0x14136b6b8: mov rbx, qword ptr [rbp - 8]
    rbx = v3037;

    // 0x14136b6c4: add rdi, rbx
    rdi = v3347;

    // 0x14136b6cb: mov r15, qword ptr [rbp - 0x38]
    r15 = v2826;

    // 0x14136b6d3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2798;

    // 0x14136b6e0: mov rdx, r15
    rdx = v3649;

    // 0x14136b6ed: mov r8, r11
    r8 = v3679;

    // 0x14136b6f0: sub r8, rbx
    r8 = v3681;

    // 0x14136b707: mov rdi, r9
    rdi = v3351;

    // 0x14136b70a: xor rdi, rsi
    rdi = v3704;

    // 0x14136b711: mov rcx, rdi
    rcx = v3715;

    // 0x14136b718: mov r15, rdi
    r15 = v3715;

    // 0x14136b758: mov rdi, r9
    rdi = v3351;

    // 0x14136b75b: xor rdi, rdx
    rdi = v3810;

    // 0x14136b762: mov rcx, rdi
    rcx = v3821;

    // 0x14136b769: mov rbx, rdi
    rbx = v3821;

    // 0x14136b77d: sub rbx, qword ptr [rbp - 8]
    rbx = v3861;

    // 0x14136b781: sub rbx, r8
    rbx = v3868;

    // 0x14136b791: mov r10, qword ptr [rbp - 0x18]
    r10 = v3630;

    // 0x14136b795: add r8, r10
    r8 = v3894;

    // 0x14136b7a9: add rcx, rax
    rcx = v3906;

    // 0x14136b7b6: mov rdi, r14
    rdi = v3332;

    // 0x14136b7b9: and rdi, rdx
    rdi = t1;

    // 0x14136b7bc: lea rax, [r14 + 0x18]
    rax = t2;

    // 0x14136b7c0: and rax, rdx
    rax = t3;

    // 0x14136b7c3: shr r14, 0x25
    r14 = t4;

    // 0x14136b7ca: adc r14d, 0
    r14 = t5;

    // 0x14136b7ce: shl r14, 0x25
    r14 = t6;

    // 0x14136b7d2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3210;

    // 0x14136b7d6: sub rax, rdi
    rax = t7;

    // 0x14136b7d9: add rax, r14
    rax = t8;

    // 0x14136b7e3: mov r8, qword ptr [rbp - 0x20]
    r8 = v3659;

    // 0x14136b7f5: add rdx, r11
    rdx = v4009;

    // 0x14136b7fc: or rsi, r8
    rsi = v4003;

    // 0x14136b7ff: mov r11, r8
    r11 = v4003;

    // 0x14136b806: add rax, rdi
    rax = v3977;

    // 0x14136b81f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3237;

    // 0x14136b823: sub rax, r8
    rax = t9;

    // 0x14136b830: add rdi, rax
    rdi = t10;

    // 0x14136b837: add rdi, r8
    rdi = v4075;

    // 0x14136b848: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3271;

    // 0x14136b84c: imul rax, rdi
    rax = t11;

    // 0x14136b854: add rax, rdi
    rax = v4120;

    // 0x14136b85b: mov rax, qword ptr [rbp - 0x58]
    rax = v3284;

    // 0x14136b85f: sub rax, r9
    rax = v4149;

    // 0x14136b862: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3301;

    // 0x14136b866: or rdi, rsi
    rdi = v4023;

    // 0x14136b86d: add rdi, r9
    rdi = v3351;

    // 0x14136b881: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2796;

    // 0x14136b88d: add rax, rdi
    rax = v4193;

    // 0x14136b897: mov rax, qword ptr [rbp - 0x60]
    rax = v3334;

    // 0x14136b89b: sub r9, rax
    r9 = t12;

    // 0x14136b8a2: add r9, rax
    r9 = v4222;

    // 0x14136b8ce: add rax, qword ptr [rbp - 0x40]
    rax = v3319;

    // 0x14136b8d2: add rax, rdx
    rax = v4282;

    // 0x14136b8e5: mov r12, r13
    r12 = v2792;

    // 0x14136b8ec: pop rbp
    rbp = v2057;

    // 0x1424cfe9b: mov rbp, rsp
    rbp = v4331;

    // 0x1424cfea5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v4257;

    // 0x1424cfee4: mov r8, rcx
    r8 = v4400;

    // 0x1424cfeeb: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1424cfef3: mov r10, r12
    r10 = v4316;

    // 0x1424cff0f: mov rsi, rcx
    rsi = v4447;

    // 0x1424cff28: mov r11, rcx
    r11 = v4479;

    // 0x1424cff45: mov r12, rdx
    r12 = v4353;

    // 0x1424cff69: add rdx, rax
    rdx = v4485;

    // 0x1424cff6f: mov r9, rdx
    r9 = v4534;

    // 0x1424cff94: sub rcx, rax
    rcx = v4587;

    // 0x1424cffa4: mov rdx, qword ptr [r10 + 0xf0]
    rdx = v4203;

    // 0x1424cffb2: add r9, rax
    r9 = v4619;

    // 0x1424cffb5: mov rcx, rdx
    rcx = v4613;

    // 0x1424cffb8: mov r8, rdx
    r8 = v4613;

    // 0x1424cffd0: mov rax, rcx
    rax = v4650;

    // 0x1424cffd6: mov rsi, rax
    rsi = v4661;

    // 0x1424cffd9: add r9, rdi
    r9 = v4627;

    // 0x1424d000f: add rax, rsi
    rax = v4666;

    // 0x1424d0044: mov rsi, rax
    rsi = v4724;

    // 0x1424d0050: mov r9, rax
    r9 = v4724;

    // 0x1424d0082: mov r15, rax
    r15 = v4724;

    // 0x1424d00f7: lea rdx, [rax + rsi]
    rdx = v5073;

    // 0x1424d00ff: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4316;

    // 0x1424d0106: mov rdi, qword ptr [r9 + 0x100]
    rdi = v2055;

    // 0x1424d0121: imul rsi, rdi
    rsi = t13;

    // 0x1424d0129: add rax, rsi
    rax = v5131;

    // 0x1424d012c: sub rax, rdx
    rax = v5146;

    // 0x1424d012f: add rdx, rcx
    rdx = v4717;

    // 0x1424d0144: add rcx, rax
    rcx = v5180;

    // 0x1424d0158: mov rsi, qword ptr [rbp - 8]
    rsi = v4568;

    // 0x1424d015c: mov rax, rsi
    rax = v5212;

    // 0x1424d016f: mov rdx, r11
    rdx = v4481;

    // 0x1424d0179: add r14, rcx
    r14 = v5240;

    // 0x1424d0189: mov rax, rsi
    rax = v5212;

    // 0x1424d018c: mov rdi, rsi
    rdi = v5212;

    // 0x1424d01a6: add r11, rcx
    r11 = v5291;

    // 0x1424d01b6: mov rax, rdi
    rax = v5267;

    // 0x1424d01d4: add rsi, rcx
    rsi = v5340;

    // 0x1424d01e8: mov rax, rdi
    rax = v5267;

    // 0x1424d0206: add rsi, rcx
    rsi = v5422;

    // 0x1424d021a: mov r10, r12
    r10 = v4501;

    // 0x1424d0221: mov r13, rdi
    r13 = v5267;

    // 0x1424d0234: mov rax, r13
    rax = v5483;

    // 0x1424d023f: mov r12, r9
    r12 = v5107;

    // 0x1424d0242: mov rcx, qword ptr [r9 + 0x170]
    rcx = v4236;

    // 0x1424d025e: imul r9, rcx
    r9 = t14;

    // 0x1424d0262: mov rax, qword ptr [r12 + 0x88]
    rax = v4172;

    // 0x1424d02b4: mov rdi, rdx
    rdi = v5602;

    // 0x1424d02c4: mov rsi, r9
    rsi = v5527;

    // 0x1424d02cb: lea ecx, [r9 + rax]
    rcx = t15;

    // 0x1424d02cf: and ecx, r10d
    rcx = t16;

    // 0x1424d02d2: add r9d, eax
    r9 = t17;

    // 0x1424d02d5: add r9d, 0x10
    r9 = t18;

    // 0x1424d02d9: and r9d, r10d
    r9 = t19;

    // 0x1424d02dc: shr rsi, 0x1a
    rsi = t20;

    // 0x1424d02ef: mov r10, r12
    r10 = v5508;

    // 0x1424d02f7: seta r12b
    r12 = t21;

    // 0x1424d02fb: add esi, r12d
    rsi = t22;

    // 0x1424d02fe: lea edx, [rsi + rax]
    rdx = t22;

    // 0x1424d0301: and edx, r15d
    rdx = t23;

    // 0x1424d0307: adc eax, esi
    rax = t24;

    // 0x1424d0309: mov rcx, qword ptr [r10]
    rcx = v3918;

    // 0x1424d0313: mov rcx, qword ptr [r10 + 8]
    rcx = v4036;

    // 0x1424d031e: mov rcx, qword ptr [r10 + 0x30]
    rcx = v4099;

    // 0x1424d0331: mov rcx, qword ptr [r10 + 0x50]
    rcx = v4130;

    // 0x1424d033c: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x1424d034a: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x1424d0358: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v2053;

    // 0x1424d0366: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2057;

    // 0x1424d0374: mov rcx, qword ptr [r10 + 0x150]
    rcx = v2403;

    // 0x1424d0382: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x1424d039a: mov r10, qword ptr [rbp - 0x60]
    r10 = v4668;

    // 0x1424d039e: mov r15, qword ptr [rbp - 0x10]
    r15 = v5184;

    // 0x1424d03a6: mov ecx, eax
    rcx = t24;

    // 0x1424d03a8: shl rax, 0x1a
    rax = t25;

    // 0x1424d03ac: or r9, rax
    r9 = t26;

    // 0x1424d03b2: mov rax, qword ptr [rbp - 0xd0]
    rax = v5601;

    // 0x1424d03c4: and ecx, edi
    rcx = t27;

    // 0x1424d03c6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5527;

    // 0x1424d03ca: shr rdi, 0x34
    rdi = t28;

    // 0x1424d03d0: adc ax, di
    rax = t29;

    // 0x1424d03fe: seta cl
    rcx = t30;

    // 0x1424d0409: sete dl
    rdx = t31;

    // 0x1424d040c: and edx, r12d
    rdx = t32;

    // 0x1424d040f: or edx, ecx
    rdx = t33;

    // 0x1424d0411: add edx, eax
    rdx = t34;

    // 0x1424d041d: and r9, rax
    r9 = t35;

    // 0x1424d0420: mov r11, qword ptr [rbp - 0x50]
    r11 = v4415;

    // 0x1424d0427: mov rax, qword ptr [rbp - 0x48]
    rax = v5493;

    // 0x1424d042b: add r8, rax
    r8 = v6101;

    // 0x1424d042e: sub r9, r8
    r9 = t36;

    // 0x1424d043b: add r9, rcx
    r9 = t37;

    // 0x1424d043e: shl rdx, 0x34
    rdx = t38;

    // 0x1424d0442: add r9, rdx
    r9 = t39;

    // 0x1424d0445: sub r13, rax
    r13 = v5483;

    // 0x1424d0448: mov r12, qword ptr [rbp - 0x18]
    r12 = v4447;

    // 0x1424d0450: sub r13, r9
    r13 = v6152;

    // 0x1424d0453: add r9, r8
    r9 = v6111;

    // 0x1424d0456: mov r10, qword ptr [rbp - 0x20]
    r10 = v4400;

    // 0x1424d045e: add r9, r13
    r9 = v6174;

    // 0x1424d046b: mov r14, qword ptr [rbp - 0x68]
    r14 = v4501;

    // 0x1424d0472: mov rdx, qword ptr [rbp - 8]
    rdx = v4568;

    // 0x1424d0476: mov rax, rdx
    rax = v6207;

    // 0x1424d0489: mov rsi, rcx
    rsi = v6221;

    // 0x1424d048c: mov r15, qword ptr [rbp - 0x28]
    r15 = v5234;

    // 0x1424d04a1: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5833;

    // 0x1424d04a8: mov rax, rbx
    rax = v6246;

    // 0x1424d04b4: sub rdi, rsi
    rdi = v6266;

    // 0x1424d04c4: sub rcx, rsi
    rcx = v6221;

    // 0x1424d04c7: mov rdi, r13
    rdi = v6200;

    // 0x1424d04cd: add rdi, rsi
    rdi = v6302;

    // 0x1424d04d0: mov r13, r12
    r13 = v6160;

    // 0x1424d04d7: sub rcx, r8
    rcx = v6292;

    // 0x1424d04da: add rdi, r8
    rdi = v6310;

    // 0x1424d04e1: add rdi, rcx
    rdi = v6332;

    // 0x1424d04f5: mov rsi, rdx
    rsi = v6207;

    // 0x1424d0518: mov rax, rcx
    rax = v6384;

    // 0x1424d051f: mov r12, r15
    r12 = v6231;

    // 0x1424d0525: sub rsi, rax
    rsi = v6417;

    // 0x1424d0535: sub rcx, rax
    rcx = v6384;

    // 0x1424d053b: add rdi, rax
    rdi = v6451;

    // 0x1424d0542: sub rcx, r8
    rcx = v6443;

    // 0x1424d0545: add rdi, r8
    rdi = v6459;

    // 0x1424d054c: mov r15, r10
    r15 = v6182;

    // 0x1424d054f: add rdi, rcx
    rdi = v6479;

    // 0x1424d0573: add rax, rcx
    rax = v6503;

    // 0x1424d05a7: sub rcx, rsi
    rcx = v6580;

    // 0x1424d05ba: add rax, rsi
    rax = v6606;

    // 0x1424d05c1: add rax, r8
    rax = v6614;

    // 0x1424d05ff: add rdx, rsi
    rdx = v6634;

    // 0x1424d0606: sub rcx, rsi
    rcx = v6680;

    // 0x1424d0654: add r8, r10
    r8 = v6775;

    // 0x1424d0661: mov r12, qword ptr [rbp - 0x60]
    r12 = v6034;

    // 0x1424d0665: mov r11, r12
    r11 = v6797;

    // 0x1424d0668: xor r11, r10
    r11 = v6795;

    // 0x1424d066f: mov rcx, r11
    rcx = v6808;

    // 0x1424d0676: mov rbx, r11
    rbx = v6808;

    // 0x1424d068d: mov r15, r12
    r15 = v6797;

    // 0x1424d0690: xor r15, r14
    r15 = v6844;

    // 0x1424d0697: mov rcx, r15
    rcx = v6855;

    // 0x1424d069e: mov r11, r15
    r11 = v6855;

    // 0x1424d06c0: mov r15, r12
    r15 = v6797;

    // 0x1424d06c3: mov r13, r12
    r13 = v6797;

    // 0x1424d06c6: xor r15, r14
    r15 = v6906;

    // 0x1424d06cd: mov rcx, r15
    rcx = v6919;

    // 0x1424d06d4: mov r12, r15
    r12 = v6919;

    // 0x1424d070c: mov r15, r13
    r15 = v6910;

    // 0x1424d070f: xor r15, rbx
    r15 = v6985;

    // 0x1424d0716: mov rcx, r15
    rcx = v6996;

    // 0x1424d071d: mov r12, r15
    r12 = v6996;

    // 0x1424d0752: mov r14, qword ptr [rbp - 0x38]
    r14 = v5359;

    // 0x1424d076b: mov r14, qword ptr [rbp - 0x30]
    r14 = v5430;

    // 0x1424d0799: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6344;

    // 0x1424d07d6: mov rdx, r13
    rdx = v6910;

    // 0x1424d07d9: xor rdx, rax
    rdx = v7168;

    // 0x1424d07e0: mov rcx, rdx
    rcx = v7179;

    // 0x1424d07e7: mov r9, rdx
    r9 = v7179;

    // 0x1424d07f1: mov rcx, qword ptr [rbp - 8]
    rcx = v6692;

    // 0x1424d0820: mov r13, qword ptr [rbp - 0x90]
    r13 = v5820;

    // 0x1424d0827: mov rsi, r13
    rsi = v7260;

    // 0x1424d082a: xor rsi, rax
    rsi = t40;

    // 0x1424d082d: imul rsi, rax
    rsi = t41;

    // 0x1424d0831: mov rcx, rsi
    rcx = v7271;

    // 0x1424d0834: shr rcx, 0x3c
    rcx = t42;

    // 0x1424d0838: mov rdx, rsi
    rdx = v7271;

    // 0x1424d083b: shr rdx, 0x20
    rdx = t43;

    // 0x1424d083f: shr rdx, cl
    rdx = t44;

    // 0x1424d0848: xor rdx, rsi
    rdx = t45;

    // 0x1424d084b: imul rdx, rax
    rdx = t46;

    // 0x1424d0859: mov r8, r13
    r8 = v7260;

    // 0x1424d085c: xor r8, rsi
    r8 = t47;

    // 0x1424d085f: imul r8, rsi
    r8 = t48;

    // 0x1424d0863: mov rcx, r8
    rcx = v7333;

    // 0x1424d0866: shr rcx, 0x3c
    rcx = t49;

    // 0x1424d086a: mov rax, r8
    rax = v7333;

    // 0x1424d086d: shr rax, 0x20
    rax = t50;

    // 0x1424d0871: shr rax, cl
    rax = t51;

    // 0x1424d0874: xor rax, r8
    rax = t52;

    // 0x1424d0877: imul rax, rsi
    rax = t53;

    // 0x1424d087b: xor rdx, rax
    rdx = t54;

    // 0x1424d0888: mov r8, r13
    r8 = v7260;

    // 0x1424d088b: xor r8, rsi
    r8 = t55;

    // 0x1424d088e: imul r8, rsi
    r8 = t56;

    // 0x1424d0892: mov rcx, r8
    rcx = v7391;

    // 0x1424d0895: shr rcx, 0x3c
    rcx = t57;

    // 0x1424d0899: mov r9, r8
    r9 = v7391;

    // 0x1424d089c: shr r9, 0x20
    r9 = t58;

    // 0x1424d08a0: shr r9, cl
    r9 = t59;

    // 0x1424d08ad: xor rcx, rdx
    rcx = t60;

    // 0x1424d08b0: xor r9, r8
    r9 = t61;

    // 0x1424d08b3: imul r9, rsi
    r9 = t62;

    // 0x1424d08b7: xor r9, rax
    r9 = t63;

    // 0x1424d08c4: xor rdx, r9
    rdx = t64;

    // 0x1424d08c7: or rdx, rcx
    rdx = t65;

    // 0x1424d08d4: mov r8, r13
    r8 = v7260;

    // 0x1424d08d7: xor r8, rsi
    r8 = t66;

    // 0x1424d08da: imul r8, rsi
    r8 = t67;

    // 0x1424d08de: mov rcx, r8
    rcx = v7474;

    // 0x1424d08e1: shr rcx, 0x3c
    rcx = t68;

    // 0x1424d08e5: mov r9, r8
    r9 = v7474;

    // 0x1424d08e8: shr r9, 0x20
    r9 = t69;

    // 0x1424d08ec: shr r9, cl
    r9 = t70;

    // 0x1424d08ef: xor r9, r8
    r9 = t71;

    // 0x1424d08f2: imul r9, rsi
    r9 = t72;

    // 0x1424d08f6: xor r9, rax
    r9 = t73;

    // 0x1424d0903: xor rcx, r9
    rcx = t74;

    // 0x1424d0906: mov r10, qword ptr [rbp - 0x68]
    r10 = v4501;

    // 0x1424d090d: mov r8, qword ptr [rbp - 0x28]
    r8 = v5234;

    // 0x1424d0922: sub r12, rdi
    r12 = v7554;

    // 0x1424d0930: or rcx, rdx
    rcx = t75;

    // 0x1424d0938: sete cl
    rcx = t76;

    // 0x1424d093e: mov rbx, rcx
    rbx = v7587;

    // 0x1424d094f: mov rsi, r13
    rsi = v7260;

    // 0x1424d0952: xor rsi, rdx
    rsi = t77;

    // 0x1424d0955: imul rsi, rdx
    rsi = t78;

    // 0x1424d0959: mov rcx, rsi
    rcx = v7618;

    // 0x1424d095c: shr rcx, 0x3c
    rcx = t79;

    // 0x1424d0960: mov r8, rsi
    r8 = v7618;

    // 0x1424d0963: shr r8, 0x20
    r8 = t80;

    // 0x1424d0967: shr r8, cl
    r8 = t81;

    // 0x1424d096a: xor r8, rsi
    r8 = t82;

    // 0x1424d096d: imul r8, rdx
    r8 = t83;

    // 0x1424d0971: xor r8, rax
    r8 = t84;

    // 0x1424d097b: mov rax, qword ptr [rbp - 0xc8]
    rax = v5768;

    // 0x1424d0982: add rax, rdi
    rax = v7676;

    // 0x1424d0989: add rdi, r12
    rdi = v7572;

    // 0x1424d098c: mov rax, r8
    rax = v7658;

    // 0x1424d098f: sub rax, rdi
    rax = v7705;

    // 0x1424d099c: add r15, rax
    r15 = t85;

    // 0x1424d09a9: mov r14, qword ptr [rbp - 0x78]
    r14 = v5131;

    // 0x1424d09ad: mov rsi, r14
    rsi = v7727;

    // 0x1424d09b0: xor rsi, rdx
    rsi = t86;

    // 0x1424d09b3: imul rsi, rdx
    rsi = t87;

    // 0x1424d09b7: mov rcx, rsi
    rcx = v7738;

    // 0x1424d09ba: shr rcx, 0x3c
    rcx = t88;

    // 0x1424d09be: mov rax, rsi
    rax = v7738;

    // 0x1424d09c1: shr rax, 0x20
    rax = t89;

    // 0x1424d09c5: shr rax, cl
    rax = t90;

    // 0x1424d09d2: mov r9, r14
    r9 = v7727;

    // 0x1424d09d5: xor r9, r8
    r9 = t91;

    // 0x1424d09d8: imul r9, r8
    r9 = t92;

    // 0x1424d09dc: mov rcx, r9
    rcx = v7778;

    // 0x1424d09df: shr rcx, 0x3c
    rcx = t93;

    // 0x1424d09e3: mov r11, r9
    r11 = v7778;

    // 0x1424d09e6: shr r11, 0x20
    r11 = t94;

    // 0x1424d09ea: shr r11, cl
    r11 = t95;

    // 0x1424d09ed: xor rax, rsi
    rax = t96;

    // 0x1424d09f0: imul rax, rdx
    rax = t97;

    // 0x1424d09f4: xor r11, r9
    r11 = t98;

    // 0x1424d09f7: imul r11, r8
    r11 = t99;

    // 0x1424d09fb: xor r11, rax
    r11 = t100;

    // 0x1424d0a08: xor rdx, r11
    rdx = t101;

    // 0x1424d0a15: mov r8, r14
    r8 = v7727;

    // 0x1424d0a18: xor r8, rsi
    r8 = t102;

    // 0x1424d0a1b: imul r8, rsi
    r8 = t103;

    // 0x1424d0a1f: mov rcx, r8
    rcx = v7856;

    // 0x1424d0a22: shr rcx, 0x3c
    rcx = t104;

    // 0x1424d0a26: mov r9, r8
    r9 = v7856;

    // 0x1424d0a29: shr r9, 0x20
    r9 = t105;

    // 0x1424d0a2d: shr r9, cl
    r9 = t106;

    // 0x1424d0a30: xor r9, r8
    r9 = t107;

    // 0x1424d0a33: imul r9, rsi
    r9 = t108;

    // 0x1424d0a37: xor r9, rax
    r9 = t109;

    // 0x1424d0a44: xor rcx, r9
    rcx = t110;

    // 0x1424d0a52: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4447;

    // 0x1424d0a59: add rdi, r15
    rdi = v7912;

    // 0x1424d0a66: sub r10, rdi
    r10 = v7946;

    // 0x1424d0a75: or rcx, rdx
    rcx = t111;

    // 0x1424d0a78: sete dl
    rdx = t112;

    // 0x1424d0a7b: and dl, sil
    rdx = t113;

    // 0x1424d0a88: mov r9, r14
    r9 = v7727;

    // 0x1424d0a8b: xor r9, rsi
    r9 = t114;

    // 0x1424d0a8e: imul r9, rsi
    r9 = t115;

    // 0x1424d0a92: mov rcx, r9
    rcx = v8000;

    // 0x1424d0a95: shr rcx, 0x3c
    rcx = t116;

    // 0x1424d0a99: mov r11, r9
    r11 = v8000;

    // 0x1424d0a9c: shr r11, 0x20
    r11 = t117;

    // 0x1424d0aa0: shr r11, cl
    r11 = t118;

    // 0x1424d0aa3: xor r11, r9
    r11 = t119;

    // 0x1424d0aa6: imul r11, rsi
    r11 = t120;

    // 0x1424d0aaa: xor r11, rax
    r11 = t121;

    // 0x1424d0abf: sete sil
    rsi = t122;

    // 0x1424d0ac8: mov r9, rsi
    r9 = v8063;

    // 0x1424d0adc: mov rsi, r14
    rsi = v7727;

    // 0x1424d0adf: xor rsi, rdx
    rsi = t123;

    // 0x1424d0ae2: imul rsi, rdx
    rsi = t124;

    // 0x1424d0ae6: mov rcx, rsi
    rcx = v8094;

    // 0x1424d0ae9: shr rcx, 0x3c
    rcx = t125;

    // 0x1424d0aed: mov r8, rsi
    r8 = v8094;

    // 0x1424d0af0: shr r8, 0x20
    r8 = t126;

    // 0x1424d0af4: shr r8, cl
    r8 = t127;

    // 0x1424d0af7: xor r8, rsi
    r8 = t128;

    // 0x1424d0afa: imul r8, rdx
    r8 = t129;

    // 0x1424d0afe: xor r8, rax
    r8 = t130;

    // 0x1424d0b05: mov rax, r8
    rax = v8134;

    // 0x1424d0b08: sub rax, rdi
    rax = v8152;

    // 0x1424d0b0b: sub rax, r10
    rax = v8154;

    // 0x1424d0b18: add rsi, rax
    rsi = t131;

    // 0x1424d0b2a: add rax, rdi
    rax = v7938;

    // 0x1424d0b37: sub r14, rax
    r14 = v8205;

    // 0x1424d0b44: mov r9, r13
    r9 = v7260;

    // 0x1424d0b47: xor r9, r8
    r9 = t132;

    // 0x1424d0b4a: imul r9, r8
    r9 = t133;

    // 0x1424d0b4e: mov rcx, r9
    rcx = v8226;

    // 0x1424d0b51: shr rcx, 0x3c
    rcx = t134;

    // 0x1424d0b55: mov rdx, r9
    rdx = v8226;

    // 0x1424d0b58: shr rdx, 0x20
    rdx = t135;

    // 0x1424d0b5c: shr rdx, cl
    rdx = t136;

    // 0x1424d0b69: mov rax, r13
    rax = v7260;

    // 0x1424d0b6c: xor rax, r11
    rax = t137;

    // 0x1424d0b6f: imul rax, r11
    rax = t138;

    // 0x1424d0b73: mov rcx, rax
    rcx = v8266;

    // 0x1424d0b76: shr rcx, 0x3c
    rcx = t139;

    // 0x1424d0b7a: mov r15, rax
    r15 = v8266;

    // 0x1424d0b7d: shr r15, 0x20
    r15 = t140;

    // 0x1424d0b81: shr r15, cl
    r15 = t141;

    // 0x1424d0b84: xor rdx, r9
    rdx = t142;

    // 0x1424d0b87: imul rdx, r8
    rdx = t143;

    // 0x1424d0b8b: xor r15, rax
    r15 = t144;

    // 0x1424d0b8e: imul r15, r11
    r15 = t145;

    // 0x1424d0b92: xor r15, rdx
    r15 = t146;

    // 0x1424d0b9f: xor rax, r15
    rax = t147;

    // 0x1424d0bac: mov r9, r13
    r9 = v7260;

    // 0x1424d0baf: xor r9, r8
    r9 = t148;

    // 0x1424d0bb2: imul r9, r8
    r9 = t149;

    // 0x1424d0bb6: mov rcx, r9
    rcx = v8344;

    // 0x1424d0bb9: shr rcx, 0x3c
    rcx = t150;

    // 0x1424d0bbd: mov r11, r9
    r11 = v8344;

    // 0x1424d0bc0: shr r11, 0x20
    r11 = t151;

    // 0x1424d0bc4: shr r11, cl
    r11 = t152;

    // 0x1424d0bc7: xor r11, r9
    r11 = t153;

    // 0x1424d0bca: imul r11, r8
    r11 = t154;

    // 0x1424d0bce: xor r11, rdx
    r11 = t155;

    // 0x1424d0bdb: xor r9, r11
    r9 = t156;

    // 0x1424d0be8: mov r11, r13
    r11 = v7260;

    // 0x1424d0beb: xor r11, r8
    r11 = t157;

    // 0x1424d0bee: imul r11, r8
    r11 = t158;

    // 0x1424d0bf2: mov rcx, r11
    rcx = v8411;

    // 0x1424d0bf5: shr rcx, 0x3c
    rcx = t159;

    // 0x1424d0bf9: mov r15, r11
    r15 = v8411;

    // 0x1424d0bfc: shr r15, 0x20
    r15 = t160;

    // 0x1424d0c00: shr r15, cl
    r15 = t161;

    // 0x1424d0c03: or r9, rax
    r9 = t162;

    // 0x1424d0c06: xor r15, r11
    r15 = t163;

    // 0x1424d0c09: imul r15, r8
    r15 = t164;

    // 0x1424d0c0d: xor r15, rdx
    r15 = t165;

    // 0x1424d0c1a: xor rcx, r15
    rcx = t166;

    // 0x1424d0c1d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4501;

    // 0x1424d0c25: mov r15, qword ptr [rbp - 0x20]
    r15 = v4400;

    // 0x1424d0c3b: or rcx, r9
    rcx = t167;

    // 0x1424d0c43: sete cl
    rcx = t168;

    // 0x1424d0c49: mov r15, rcx
    r15 = v8524;

    // 0x1424d0c56: mov r9, r13
    r9 = v7260;

    // 0x1424d0c59: xor r9, r8
    r9 = t169;

    // 0x1424d0c5c: imul r9, r8
    r9 = t170;

    // 0x1424d0c60: mov rcx, r9
    rcx = v8544;

    // 0x1424d0c63: shr rcx, 0x3c
    rcx = t171;

    // 0x1424d0c67: mov r11, r9
    r11 = v8544;

    // 0x1424d0c6a: shr r11, 0x20
    r11 = t172;

    // 0x1424d0c6e: shr r11, cl
    r11 = t173;

    // 0x1424d0c71: xor r11, r9
    r11 = t174;

    // 0x1424d0c74: imul r11, r8
    r11 = t175;

    // 0x1424d0c78: xor r11, rdx
    r11 = t176;

    // 0x1424d0c7b: sub r11, rdi
    r11 = v8584;

    // 0x1424d0c7e: sub r11, r10
    r11 = v8591;

    // 0x1424d0c81: sub r11, rsi
    r11 = v8599;

    // 0x1424d0c84: sub r11, r14
    r11 = v8607;

    // 0x1424d0c91: add rcx, r11
    rcx = t177;

    // 0x1424d0c94: add r12, qword ptr [rbp - 0x28]
    r12 = v7678;

    // 0x1424d0c98: add r12, qword ptr [rbp - 0x70]
    r12 = v8633;

    // 0x1424d0c9c: add r12, qword ptr [rbp - 0xd8]
    r12 = v8641;

    // 0x1424d0ca3: add r12, r14
    r12 = v8649;

    // 0x1424d0cb7: add r12, rcx
    r12 = v8671;

    // 0x1424d0cbe: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5781;

    // 0x1424d0cc5: sub rdi, r13
    rdi = t178;

    // 0x1424d0cd3: mov r8, qword ptr [rbp - 0x50]
    r8 = v7587;

    // 0x1424d0cd7: or rdx, r8
    rdx = v8719;

    // 0x1424d0cda: imul rdx, rdi
    rdx = v8700;

    // 0x1424d0ce6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7123;

    // 0x1424d0ced: lea rcx, [rdx + r13]
    rcx = t179;

    // 0x1424d0cf1: sub rsi, rcx
    rsi = t180;

    // 0x1424d0cf4: mov r11, qword ptr [rbp - 0x48]
    r11 = v7956;

    // 0x1424d0cfc: add rdx, rsi
    rdx = v8735;

    // 0x1424d0cff: sub rdi, rdx
    rdi = t181;

    // 0x1424d0d02: mov r12, qword ptr [rbp - 0x38]
    r12 = v7153;

    // 0x1424d0d06: mov rdx, r12
    rdx = v8797;

    // 0x1424d0d09: sub rdx, rcx
    rdx = t180;

    // 0x1424d0d0c: add rcx, rsi
    rcx = v8765;

    // 0x1424d0d0f: sub rdx, rsi
    rdx = v8801;

    // 0x1424d0d12: mov rsi, rdi
    rsi = v8789;

    // 0x1424d0d15: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8063;

    // 0x1424d0d20: add rcx, rsi
    rcx = v8809;

    // 0x1424d0d23: sub rdx, rsi
    rdx = v8817;

    // 0x1424d0d26: sub rdi, rsi
    rdi = v8789;

    // 0x1424d0d29: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8496;

    // 0x1424d0d31: add rcx, rdx
    rcx = v8833;

    // 0x1424d0d34: mov rsi, rdi
    rsi = v8849;

    // 0x1424d0d37: sub rsi, rdx
    rsi = v8871;

    // 0x1424d0d3e: add rsi, rcx
    rsi = v8863;

    // 0x1424d0d4e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5794;

    // 0x1424d0d52: sub rdx, r12
    rdx = v8911;

    // 0x1424d0d5f: mov rax, r9
    rax = v8827;

    // 0x1424d0d62: mov r10, r9
    r10 = v8827;

    // 0x1424d0d65: or rax, rcx
    rax = v8923;

    // 0x1424d0d68: imul rax, rdx
    rax = v8913;

    // 0x1424d0d6c: mov rcx, r13
    rcx = v7260;

    // 0x1424d0d6f: sub rcx, r12
    rcx = v8956;

    // 0x1424d0d72: sub rcx, rax
    rcx = t182;

    // 0x1424d0d75: sub rdx, rax
    rdx = t183;

    // 0x1424d0d78: add rax, r12
    rax = v8952;

    // 0x1424d0d7b: mov r9, rbx
    r9 = v8857;

    // 0x1424d0d82: add rax, rcx
    rax = v8982;

    // 0x1424d0d85: sub rdx, rcx
    rdx = v8974;

    // 0x1424d0d93: add rdx, rax
    rdx = v8996;

    // 0x1424d0d9a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5807;

    // 0x1424d0da1: mov r14, rsi
    r14 = v9046;

    // 0x1424d0da4: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v7106;

    // 0x1424d0dab: sub r14, rdi
    r14 = v9048;

    // 0x1424d0dae: mov rcx, r8
    rcx = v8726;

    // 0x1424d0db1: or rcx, qword ptr [rbp - 8]
    rcx = v7536;

    // 0x1424d0db5: mov rax, r14
    rax = v9052;

    // 0x1424d0dbc: mov rbx, rcx
    rbx = v9062;

    // 0x1424d0dbf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5527;

    // 0x1424d0dc3: sub rcx, rdi
    rcx = v9077;

    // 0x1424d0dc6: sub rcx, rax
    rcx = v9079;

    // 0x1424d0dc9: sub r14, rax
    r14 = v9052;

    // 0x1424d0dcc: add rax, rdi
    rax = v9050;

    // 0x1424d0dd3: add rax, rcx
    rax = v9111;

    // 0x1424d0dd6: sub r14, rcx
    r14 = v9095;

    // 0x1424d0dd9: or r15, r9
    r15 = v8990;

    // 0x1424d0ddc: mov r8, r10
    r8 = v8943;

    // 0x1424d0ddf: mov rcx, r10
    rcx = v8943;

    // 0x1424d0de2: or rcx, r15
    rcx = v9131;

    // 0x1424d0df1: add r14, rax
    r14 = v9115;

    // 0x1424d0df4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7138;

    // 0x1424d0df8: sub r13, rdx
    r13 = v7260;

    // 0x1424d0dfb: mov rax, r13
    rax = v9185;

    // 0x1424d0e09: sub rdi, rdx
    rdi = v9050;

    // 0x1424d0e0c: sub rdi, rax
    rdi = v9210;

    // 0x1424d0e0f: sub r13, rax
    r13 = v9185;

    // 0x1424d0e12: add rax, rdx
    rax = v9183;

    // 0x1424d0e19: add rax, rdi
    rax = v9242;

    // 0x1424d0e1c: sub r13, rdi
    r13 = v9226;

    // 0x1424d0e23: add r13, rax
    r13 = v9246;

    // 0x1424d0e2d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5531;

    // 0x1424d0e34: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7091;

    // 0x1424d0e3b: sub r10, rdi
    r10 = v9285;

    // 0x1424d0e3e: mov rax, r10
    rax = v9289;

    // 0x1424d0e45: mov rcx, r8
    rcx = v9138;

    // 0x1424d0e48: or rcx, r11
    rcx = v8775;

    // 0x1424d0e4b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5546;

    // 0x1424d0e52: sub rdx, rdi
    rdx = v9312;

    // 0x1424d0e55: sub rdx, rax
    rdx = v9314;

    // 0x1424d0e60: sub r10, rax
    r10 = v9289;

    // 0x1424d0e63: add rcx, rdx
    rcx = v9330;

    // 0x1424d0e66: sub r10, rdx
    r10 = v9336;

    // 0x1424d0e6d: add r10, rcx
    r10 = v9344;

    // 0x1424d0e70: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7123;

    // 0x1424d0e76: mov rcx, rsi
    rcx = v9046;

    // 0x1424d0e7e: mov r8, rdx
    r8 = v9372;

    // 0x1424d0e98: mov r15, r8
    r15 = v9387;

    // 0x1424d0e9b: mov r13, r8
    r13 = v9387;

    // 0x1424d0ea2: mov r8, rsi
    r8 = v9046;

    // 0x1424d0edd: or rdi, r9
    rdi = v9538;

    // 0x1424d0ee4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5807;

    // 0x1424d0f14: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4316;

    // 0x1424d0f1b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8679;

    // 0x1424d0f22: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8885;

    // 0x1424d0f2d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9027;

    // 0x1424d0f39: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9266;

    // 0x1424d0f4b: mov r10, rcx
    r10 = v9647;

    // 0x1424d0f85: or rdi, r13
    rdi = v9814;

    // 0x1424d0f88: mov r13, qword ptr [rbp - 0x70]
    r13 = v9131;

    // 0x1424d0f8c: mov rax, qword ptr [rbp - 0x80]
    rax = v8923;

    // 0x1424d0f90: or rax, r13
    rax = v9830;

    // 0x1424d0f93: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8063;

    // 0x1424d0f9a: or rax, r12
    rax = v9832;

    // 0x1424d0f9d: mov rcx, rax
    rcx = v9841;

    // 0x1424d0fa0: mov rax, qword ptr [rbp - 0x110]
    rax = v5846;

    // 0x1424d0fa7: sub rax, rdi
    rax = v9850;

    // 0x1424d0faa: imul rax, rcx
    rax = v9852;

    // 0x1424d0fae: add rax, rdi
    rax = v9860;

    // 0x1424d0fb8: mov r9, qword ptr [rbp - 0x118]
    r9 = v5073;

    // 0x1424d0fbf: mov rax, qword ptr [rbp - 0xc0]
    rax = v5531;

    // 0x1424d0fc6: sub r9, rax
    r9 = v9883;

    // 0x1424d0fc9: mov r14, qword ptr [rbp - 8]
    r14 = v7536;

    // 0x1424d0fd1: add r9, rax
    r9 = v9885;

    // 0x1424d0fde: add r11, qword ptr [rbp - 0xf8]
    r11 = t184;

    // 0x1424d0ff3: mov r8, r14
    r8 = v9895;

    // 0x1424d1008: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4613;

    // 0x1424d100f: sub rsi, r9
    rsi = v9944;

    // 0x1424d1012: mov r15, qword ptr [rbp - 0x48]
    r15 = v7956;

    // 0x1424d1016: or r8, r15
    r8 = v9954;

    // 0x1424d1019: mov rax, qword ptr [rbp - 0x50]
    rax = v7587;

    // 0x1424d101d: or r8, rax
    r8 = v9963;

    // 0x1424d1020: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5768;

    // 0x1424d1027: sub rbx, qword ptr [rbp - 0x38]
    rbx = v9972;

    // 0x1424d102b: add r11, rbx
    r11 = t185;

    // 0x1424d103c: add rcx, r14
    rcx = v9994;

    // 0x1424d1052: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5807;

    // 0x1424d1059: mov rcx, rdi
    rcx = v10031;

    // 0x1424d105c: sub rcx, r9
    rcx = v10033;

    // 0x1424d105f: sub rcx, rax
    rcx = v10035;

    // 0x1424d1062: sub rsi, rax
    rsi = v9946;

    // 0x1424d1065: add rax, r9
    rax = v9901;

    // 0x1424d106c: sub rsi, rcx
    rsi = v10051;

    // 0x1424d106f: add rax, rcx
    rax = v10067;

    // 0x1424d1072: mov r14, qword ptr [rbp - 0x58]
    r14 = v9142;

    // 0x1424d107a: add rax, rsi
    rax = v10089;

    // 0x1424d1084: mov rax, qword ptr [rbp - 0x128]
    rax = v5859;

    // 0x1424d108b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7123;

    // 0x1424d108f: sub rax, rsi
    rax = v10112;

    // 0x1424d1092: mov rcx, r13
    rcx = v9828;

    // 0x1424d1095: or rcx, r8
    rcx = v9965;

    // 0x1424d1098: or rcx, r12
    rcx = v9839;

    // 0x1424d109f: add rax, rsi
    rax = v10114;

    // 0x1424d10a9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5109;

    // 0x1424d10b0: sub rdi, rsi
    rdi = t186;

    // 0x1424d10c1: imul rax, rsi
    rax = t187;

    // 0x1424d10c5: sub rax, rdi
    rax = v10179;

    // 0x1424d10cc: add rax, rdi
    rax = v10173;

    // 0x1424d10cf: add rsi, rax
    rsi = v10163;

    // 0x1424d10d9: add rax, rsi
    rax = v10203;

    // 0x1424d10ed: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5872;

    // 0x1424d10f4: imul rax, rsi
    rax = t188;

    // 0x1424d10f8: mov r9, qword ptr [rbp - 0x60]
    r9 = v6034;

    // 0x1424d10fc: sub rsi, r9
    rsi = v10244;

    // 0x1424d10ff: or r8, r12
    r8 = v9839;

    // 0x1424d1106: mov rsi, rax
    rsi = v10246;

    // 0x1424d1109: sub rsi, r9
    rsi = v10271;

    // 0x1424d110c: add r9, r8
    r9 = v10267;

    // 0x1424d110f: sub rsi, r8
    rsi = v10273;

    // 0x1424d1116: add rsi, r9
    rsi = v10281;

    // 0x1424d1120: mov r9, qword ptr [rbp - 0x138]
    r9 = v5885;

    // 0x1424d1127: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6019;

    // 0x1424d112e: sub r9, rsi
    r9 = v10320;

    // 0x1424d1131: mov r13, qword ptr [rbp - 0x88]
    r13 = v9075;

    // 0x1424d113c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5601;

    // 0x1424d1143: sub r8, rsi
    r8 = v10338;

    // 0x1424d1146: add rsi, r13
    rsi = v10334;

    // 0x1424d1149: sub r8, r13
    r8 = v10340;

    // 0x1424d114c: sub r9, r13
    r9 = v10324;

    // 0x1424d1153: add rsi, r8
    rsi = v10372;

    // 0x1424d1156: sub r9, r8
    r9 = v10364;

    // 0x1424d115d: add r9, rsi
    r9 = v10376;

    // 0x1424d1167: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5898;

    // 0x1424d116e: mov r8, qword ptr [rbp - 0x100]
    r8 = v7074;

    // 0x1424d1175: sub rsi, r8
    rsi = v10415;

    // 0x1424d117c: add rsi, r8
    rsi = v10417;

    // 0x1424d1186: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5510;

    // 0x1424d118d: mov r8, qword ptr [rbp - 0x10]
    r8 = v7138;

    // 0x1424d1191: sub r8, rcx
    r8 = t189;

    // 0x1424d11a2: imul rsi, rcx
    rsi = t190;

    // 0x1424d11a6: sub rsi, r8
    rsi = v10468;

    // 0x1424d11ad: add rsi, r8
    rsi = v10462;

    // 0x1424d11b0: sub rax, rsi
    rax = v10246;

    // 0x1424d11b3: sub rax, rcx
    rax = t191;

    // 0x1424d11b6: add rcx, rsi
    rcx = v10450;

    // 0x1424d11b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v8496;

    // 0x1424d11c1: add rcx, rax
    rcx = v10508;

    // 0x1424d11c4: add rax, rsi
    rax = v10484;

    // 0x1424d11ca: mov r13, qword ptr [rbp - 0xe0]
    r13 = v8531;

    // 0x1424d11d5: add rax, rcx
    rax = v10522;

    // 0x1424d11df: add rbx, qword ptr [rbp - 0x78]
    rbx = t192;

    // 0x1424d11e3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7153;

    // 0x1424d11e7: add rcx, r11
    rcx = v9990;

    // 0x1424d11ea: sub rbx, r11
    rbx = v10571;

    // 0x1424d11f7: add rax, rbx
    rax = t193;

    // 0x1424d11fe: add rax, rcx
    rax = v10581;

    // 0x1424d1234: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5833;

    // 0x1424d1249: mov rdi, qword ptr [rbp - 8]
    rdi = v9929;

    // 0x1424d124d: mov r11, qword ptr [rbp - 0x40]
    r11 = v10012;

    // 0x1424d1251: sub rdi, r11
    rdi = v10691;

    // 0x1424d125e: add rax, rdi
    rax = v10703;

    // 0x1424d1265: sub rdi, rax
    rdi = v10695;

    // 0x1424d1272: add rcx, rdi
    rcx = v10725;

    // 0x1424d1279: sub rdi, rcx
    rdi = v10717;

    // 0x1424d1286: add rsi, rdi
    rsi = v10747;

    // 0x1424d128d: sub rdi, rsi
    rdi = v10739;

    // 0x1424d1290: mov r9, rdi
    r9 = v10761;

    // 0x1424d129d: add rdi, r9
    rdi = v10771;

    // 0x1424d12a4: add rdx, r8
    rdx = v10662;

    // 0x1424d12a7: add rdx, r11
    rdx = v10785;

    // 0x1424d12aa: add rdx, rax
    rdx = v10793;

    // 0x1424d12ad: add rdx, rcx
    rdx = v10801;

    // 0x1424d12b0: add rdx, rsi
    rdx = v10809;

    // 0x1424d12b3: add rdx, rdi
    rdx = v10817;

    // 0x1424d12c7: mov r12, r10
    r12 = v9723;

    // 0x1424d12d1: pop rbp
    rbp = v4326;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10641;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10672;

    // 0x14038d65a: mov rsp, r12
    rsp = v10851;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;

    // 0x14038d691: mov r12, rsp
    r12 = v11668;

    // 0x142126e03: mov rbp, rsp
    rbp = v11760;

    // 0x142126e0d: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v11721;

    // 0x142126ea3: imul rdi, rdx
    rdi = v11919;

    // 0x142126ed9: mov r8, r15
    r8 = v11853;

    // 0x142126edc: xor r8, rdi
    r8 = v11980;

    // 0x142126ee3: mov rcx, r8
    rcx = v11991;

    // 0x142126eea: mov rsi, r8
    rsi = v11991;

    // 0x142126efe: mov r10, r15
    r10 = v11853;

    // 0x142126f01: xor r10, r9
    r10 = v12020;

    // 0x142126f08: mov rcx, r10
    rcx = v12031;

    // 0x142126f0f: mov rdx, r10
    rdx = v12031;

    // 0x142126f31: mov r9, r15
    r9 = v11853;

    // 0x142126f34: xor r9, r8
    r9 = v12082;

    // 0x142126f3b: mov rcx, r9
    rcx = v12093;

    // 0x142126f42: mov rdi, r9
    rdi = v12093;

    // 0x142126f60: mov r9, r15
    r9 = v11853;

    // 0x142126f63: xor r9, r8
    r9 = v12140;

    // 0x142126f6a: mov rcx, r9
    rcx = v12151;

    // 0x142126f71: mov r10, r9
    r10 = v12151;

    // 0x142126fac: mov r9, r15
    r9 = v11853;

    // 0x142126faf: xor r9, r8
    r9 = v12223;

    // 0x142126fb6: mov rcx, r9
    rcx = v12234;

    // 0x142126fbd: mov r10, r9
    r10 = v12234;

    // 0x142127020: mov r8, rdi
    r8 = v12367;

    // 0x142127023: xor r8, r10
    r8 = v12369;

    // 0x14212702a: mov rcx, r8
    rcx = v12380;

    // 0x142127031: mov r9, r8
    r9 = v12380;

    // 0x142127048: mov rbx, rdi
    rbx = v12367;

    // 0x14212704b: xor rbx, r11
    rbx = v12416;

    // 0x142127052: mov rcx, rbx
    rcx = v12427;

    // 0x142127059: mov r8, rbx
    r8 = v12427;

    // 0x14212707b: mov r11, rdi
    r11 = v12367;

    // 0x14212707e: xor r11, r10
    r11 = v12478;

    // 0x142127085: mov rcx, r11
    rcx = v12489;

    // 0x14212708c: mov rbx, r11
    rbx = v12489;

    // 0x1421270c2: or r13, rax
    r13 = v12365;

    // 0x1421270c9: imul rsi, r13
    rsi = v12299;

    // 0x1421270dd: mov r10, rdi
    r10 = v12367;

    // 0x1421270e0: xor r10, r9
    r10 = v12607;

    // 0x1421270e7: mov rcx, r10
    rcx = v12618;

    // 0x1421270ee: mov r11, r10
    r11 = v12618;

    // 0x14212711b: mov r11, rax
    r11 = v12699;

    // 0x14212712c: xor rdi, r9
    rdi = v12705;

    // 0x142127133: mov rcx, rdi
    rcx = v12714;

    // 0x14212713a: mov r10, rdi
    r10 = v12714;

    // 0x142127172: mov rdi, r15
    rdi = v11853;

    // 0x142127175: xor rdi, rdx
    rdi = v12805;

    // 0x14212717c: mov rcx, rdi
    rcx = v12816;

    // 0x142127183: mov rax, rdi
    rax = v12816;

    // 0x142127191: add r13, rsi
    r13 = v12779;

    // 0x1421271a5: mov rdi, r15
    rdi = v11853;

    // 0x1421271a8: xor rdi, rsi
    rdi = v12868;

    // 0x1421271af: mov rcx, rdi
    rcx = v12879;

    // 0x1421271b6: mov rdx, rdi
    rdx = v12879;

    // 0x1421271d4: mov rdi, r15
    rdi = v11853;

    // 0x1421271d7: xor rdi, rsi
    rdi = v12926;

    // 0x1421271de: mov rcx, rdi
    rcx = v12937;

    // 0x1421271e5: mov r8, rdi
    r8 = v12937;

    // 0x1421271ec: shr r8, cl
    r8 = v12952;

    // 0x142127220: mov rdi, r15
    rdi = v11853;

    // 0x142127223: xor rdi, rsi
    rdi = v13009;

    // 0x14212722a: mov rcx, rdi
    rcx = v13020;

    // 0x142127231: mov r8, rdi
    r8 = v13020;

    // 0x142127252: mov r14, qword ptr [rbp - 0x10]
    r14 = v11840;

    // 0x142127259: mov r8, qword ptr [rbp - 0x28]
    r8 = v11782;

    // 0x142127274: imul r11, rsi
    r11 = v13091;

    // 0x14212728b: xor r15, rdx
    r15 = v13132;

    // 0x142127292: mov rcx, r15
    rcx = v13141;

    // 0x142127299: mov rdi, r15
    rdi = v13141;

    // 0x1421272a3: mov rcx, r14
    rcx = v13076;

    // 0x1421272ba: mov rax, rdi
    rax = v13201;

    // 0x1421272e3: mov rdi, r8
    rdi = v13080;

    // 0x1421272fb: mov rsi, rcx
    rsi = v13272;

    // 0x1421272fe: mov r14, rcx
    r14 = v13272;

    // 0x142127301: xor rsi, rax
    rsi = v13274;

    // 0x142127308: mov rcx, rsi
    rcx = v13287;

    // 0x14212730f: mov rdx, rsi
    rdx = v13287;

    // 0x14212732a: mov r8, r14
    r8 = v13278;

    // 0x14212732d: xor r8, rsi
    r8 = v13327;

    // 0x142127334: mov rcx, r8
    rcx = v13338;

    // 0x14212733b: mov rax, r8
    rax = v13338;

    // 0x142127366: mov rsi, r14
    rsi = v13278;

    // 0x142127369: mov r15, r14
    r15 = v13278;

    // 0x14212736c: xor rsi, rdx
    rsi = v13394;

    // 0x142127373: mov rcx, rsi
    rcx = v13407;

    // 0x14212737a: mov r14, rsi
    r14 = v13407;

    // 0x1421273a6: lea rdx, [r11 + r10]
    rdx = v13112;

    // 0x1421273ba: imul rsi, rdi
    rsi = v13497;

    // 0x1421273cf: mov r14, r12
    r14 = v11677;

    // 0x1421273d2: mov r12, r15
    r12 = v13398;

    // 0x1421273d5: mov rdi, r15
    rdi = v13398;

    // 0x1421273dc: xor r12, r8
    r12 = v13518;

    // 0x1421273e3: mov rcx, r12
    rcx = v13544;

    // 0x1421273ea: mov r15, r12
    r15 = v13544;

    // 0x142127423: xor rdi, rbx
    rdi = v13619;

    // 0x14212742a: mov rcx, rdi
    rcx = v13628;

    // 0x142127431: mov r12, rdi
    r12 = v13628;

    // 0x14212744e: sub r12, r10
    r12 = v13690;

    // 0x142127461: mov rcx, qword ptr [r14]
    rcx = v11700;

    // 0x14212747f: add rsi, rax
    rsi = v13755;

    // 0x142127482: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12681;

    // 0x142127499: or r8, qword ptr [rbp - 0x30]
    r8 = v13472;

    // 0x1421274a1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13099;

    // 0x1421274a5: mov rax, rcx
    rax = v13825;

    // 0x1421274a8: or rax, qword ptr [rbp - 0x10]
    rax = v13827;

    // 0x1421274b2: or rax, rdx
    rax = v13836;

    // 0x1421274bf: imul rdx, rax
    rdx = v13852;

    // 0x1421274d8: mov rdi, qword ptr [r14 + 0x100]
    rdi = v10223;

    // 0x1421274f1: mov r15, r14
    r15 = v13520;

    // 0x1421274fe: mov r10, qword ptr [rbp - 0x20]
    r10 = v11931;

    // 0x142127502: mov r11, qword ptr [rbp - 0x88]
    r11 = v11961;

    // 0x142127517: mov r12, qword ptr [rbp - 0x78]
    r12 = v12576;

    // 0x14212751b: imul r10, r12
    r10 = v13908;

    // 0x14212753b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12333;

    // 0x14212753f: imul rax, rbx
    rax = v13930;

    // 0x142127550: imul r13, rcx
    r13 = v13940;

    // 0x142127554: sub r10, r11
    r10 = v13912;

    // 0x142127564: imul r14, rcx
    r14 = v13962;

    // 0x142127579: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13398;

    // 0x14212757d: sub rcx, rdi
    rcx = t199;

    // 0x142127580: imul rcx, r8
    rcx = v14017;

    // 0x142127584: add rcx, rdi
    rcx = t200;

    // 0x14212759c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13874;

    // 0x1421275b7: mov r9, qword ptr [rbp - 0x90]
    r9 = v11810;

    // 0x1421275be: or r9, rsi
    r9 = v14079;

    // 0x1421275c1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13172;

    // 0x1421275c5: or r9, rdx
    r9 = v14095;

    // 0x1421275c8: or r9, r8
    r9 = v13804;

    // 0x1421275cb: imul r9, rdi
    r9 = v14069;

    // 0x1421275f0: imul rcx, rbx
    rcx = v14144;

    // 0x142127620: add rax, rsi
    rax = v14194;

    // 0x142127634: imul rax, r12
    rax = v14225;

    // 0x14212764c: sub r10, rcx
    r10 = v14231;

    // 0x14212765c: imul rsi, r8
    rsi = v14263;

    // 0x142127660: add r11, rax
    r11 = v14227;

    // 0x142127666: add r11, rcx
    r11 = v14283;

    // 0x14212767d: mov r12, r15
    r12 = v13889;

    // 0x142127687: pop rbp
    rbp = v10861;

    // 0x14049c49a: mov rsp, r12
    rsp = v14325;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9662;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9675;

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
    r9 = v9864;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13868;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14029;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14125;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10552;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049c4aa: ret
    rsp = 0x7fff001ff140;

    // 0x14041e8f3: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x14041e8f8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041e902: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142050d0e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142050d1f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14136b3ca: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14136b406: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf038afb9cea604a6;

    // 0x14136b40d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2826;

    // 0x14136b4c5: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3037;

    // 0x14136b4ed: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x14136b550: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t285;
    *(uint8_t*)0x7fff001fee06 = t286;
    *(uint8_t*)0x7fff001fee05 = t287;
    *(uint8_t*)0x7fff001fee04 = t288;
    *(uint8_t*)0x7fff001fee03 = t289;
    *(uint8_t*)0x7fff001fee02 = t290;
    *(uint8_t*)0x7fff001fee01 = t291;
    *(uint64_t*)0x7fff001fee00 = v3210;

    // 0x14136b55f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t292;
    *(uint8_t*)0x7fff001fede6 = t293;
    *(uint8_t*)0x7fff001fede5 = t294;
    *(uint8_t*)0x7fff001fede4 = t295;
    *(uint8_t*)0x7fff001fede3 = t296;
    *(uint8_t*)0x7fff001fede2 = t297;
    *(uint8_t*)0x7fff001fede1 = t298;
    *(uint64_t*)0x7fff001fede0 = v3237;

    // 0x14136b574: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x83bb354c5b1eba90;

    // 0x14136b57c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t299;
    *(uint8_t*)0x7fff001fedee = t300;
    *(uint8_t*)0x7fff001feded = t301;
    *(uint8_t*)0x7fff001fedec = t302;
    *(uint8_t*)0x7fff001fedeb = t303;
    *(uint8_t*)0x7fff001fedea = t304;
    *(uint8_t*)0x7fff001fede9 = t305;
    *(uint64_t*)0x7fff001fede8 = v3271;

    // 0x14136b588: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t306;
    *(uint8_t*)0x7fff001fedde = t307;
    *(uint8_t*)0x7fff001feddd = t308;
    *(uint8_t*)0x7fff001feddc = t309;
    *(uint8_t*)0x7fff001feddb = t310;
    *(uint8_t*)0x7fff001fedda = t311;
    *(uint8_t*)0x7fff001fedd9 = t312;
    *(uint64_t*)0x7fff001fedd8 = v3284;

    // 0x14136b599: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3301;

    // 0x14136b5a5: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3319;

    // 0x14136b5b9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t313;
    *(uint8_t*)0x7fff001fedd6 = t314;
    *(uint8_t*)0x7fff001fedd5 = t315;
    *(uint8_t*)0x7fff001fedd4 = t316;
    *(uint8_t*)0x7fff001fedd3 = t317;
    *(uint8_t*)0x7fff001fedd2 = t318;
    *(uint8_t*)0x7fff001fedd1 = t319;
    *(uint64_t*)0x7fff001fedd0 = v3334;

    // 0x14136b5d9: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2798;

    // 0x14136b6c0: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3615;

    // 0x14136b6c7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3630;

    // 0x14136b6dc: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3659;

    // 0x14136b726: mov qword ptr [r12 + rcx], r10
    *(uint64_t*)0x7fff001fedc0 = v3460;

    // 0x14136b742: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5c7b99fffa5ec87;

    // 0x14136b7c7: cmp rax, rdi
    *(bytes<0>*)<sym> = t320;

    // 0x14136b7ca: adc r14d, 0
    *(bytes<0>*)<sym> = t321;

    // 0x14136b809: mov qword ptr [r13], rcx
    *(uint64_t*)0x7fff001fee40 = v3918;

    // 0x14136b80d: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v4036;

    // 0x14136b83a: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
    *(uint64_t*)0x7fff001fee70 = v4099;

    // 0x14136b857: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
    *(uint64_t*)0x7fff001fee90 = v4130;

    // 0x14136b870: mov qword ptr [r13 + 0x88], rdi
    *(uint64_t*)0x7fff001feec8 = v4172;

    // 0x14136b890: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v4203;

    // 0x14136b8a5: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
    *(uint64_t*)0x7fff001fefb0 = v4236;

    // 0x14136b8b9: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4257;

    // 0x1424cfe9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v4326;

    // 0x1424cfeb7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb1a0579ffcdd864d;

    // 0x1424cfecb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe936845f751c0bd9;

    // 0x1424cfede: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4a6e591d1ca3404e;

    // 0x1424cfee7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4400;

    // 0x1424cfef6: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v4316;

    // 0x1424cff09: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb1a0579ffcdd864e;

    // 0x1424cff12: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4447;

    // 0x1424cff22: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe936845f751c0bda;

    // 0x1424cff8d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4568;

    // 0x1424cffbb: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4613;

    // 0x1424cffdc: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4668;

    // 0x1424d0060: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0066: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x3340ae;

    // 0x1424d00a7: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d00b7: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d00c2: cmp esi, edi
    *(bytes<0>*)<sym> = 0x303e55;

    // 0x1424d00e3: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xe5;
    *(uint8_t*)0x7fff001fed1e = 0xed;
    *(uint8_t*)0x7fff001fed1d = 0x4c;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0x40;
    *(uint64_t*)0x7fff001fed18 = v5073;

    // 0x1424d010d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t357;
    *(uint8_t*)0x7fff001fece6 = t358;
    *(uint8_t*)0x7fff001fece5 = t359;
    *(uint8_t*)0x7fff001fece4 = t360;
    *(uint8_t*)0x7fff001fece3 = t361;
    *(uint8_t*)0x7fff001fece2 = t362;
    *(uint8_t*)0x7fff001fece1 = t363;
    *(uint64_t*)0x7fff001fece0 = v5109;

    // 0x1424d0125: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t364;
    *(uint8_t*)0x7fff001fedbe = t365;
    *(uint8_t*)0x7fff001fedbd = t366;
    *(uint8_t*)0x7fff001fedbc = t367;
    *(uint8_t*)0x7fff001fedbb = t368;
    *(uint8_t*)0x7fff001fedba = t369;
    *(uint8_t*)0x7fff001fedb9 = t370;
    *(uint64_t*)0x7fff001fedb8 = v5131;

    // 0x1424d0147: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5184;

    // 0x1424d01d0: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4415;

    // 0x1424d01d7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5359;

    // 0x1424d01fb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5234;

    // 0x1424d0209: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5430;

    // 0x1424d021d: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x2b;
    *(uint8_t*)0x7fff001fedce = 0x96;
    *(uint8_t*)0x7fff001fedcd = 0x8;
    *(uint8_t*)0x7fff001fedcc = 0xa0;
    *(uint8_t*)0x7fff001fedcb = 0xc2;
    *(uint8_t*)0x7fff001fedca = 0xa0;
    *(uint8_t*)0x7fff001fedc9 = 0xb;
    *(uint64_t*)0x7fff001fedc8 = v4501;

    // 0x1424d023b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5493;

    // 0x1424d0249: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t371;
    *(uint8_t*)0x7fff001fecee = t372;
    *(uint8_t*)0x7fff001feced = t373;
    *(uint8_t*)0x7fff001fecec = t374;
    *(uint8_t*)0x7fff001feceb = t375;
    *(uint8_t*)0x7fff001fecea = t376;
    *(uint8_t*)0x7fff001fece9 = t377;
    *(uint64_t*)0x7fff001fece8 = v5510;

    // 0x1424d026a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5531;

    // 0x1424d027f: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5546;

    // 0x1424d02ad: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5601;

    // 0x1424d02c7: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t378;
    *(uint8_t*)0x7fff001fedde = t379;
    *(uint8_t*)0x7fff001feddd = t380;
    *(uint8_t*)0x7fff001feddc = t381;
    *(uint8_t*)0x7fff001feddb = t382;
    *(uint8_t*)0x7fff001fedda = t383;
    *(uint8_t*)0x7fff001fedd9 = t384;
    *(uint64_t*)0x7fff001fedd8 = v5527;

    // 0x1424d02cb: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t385;

    // 0x1424d02cf: and ecx, r10d
    *(bytes<0>*)<sym> = t386;

    // 0x1424d02d2: add r9d, eax
    *(bytes<0>*)<sym> = t385;

    // 0x1424d02d5: add r9d, 0x10
    *(bytes<0>*)<sym> = t387;

    // 0x1424d02d9: and r9d, r10d
    *(bytes<0>*)<sym> = t388;

    // 0x1424d02f5: cmp edx, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1424d02fb: add esi, r12d
    *(bytes<0>*)<sym> = t390;

    // 0x1424d0301: and edx, r15d
    *(bytes<0>*)<sym> = t391;

    // 0x1424d0304: cmp r9d, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x1424d0307: adc eax, esi
    *(bytes<0>*)<sym> = t393;

    // 0x1424d030c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x1c;
    *(uint8_t*)0x7fff001fed6e = 0xef;
    *(uint8_t*)0x7fff001fed6d = 0xca;
    *(uint8_t*)0x7fff001fed6c = 0x3c;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0x7;
    *(uint8_t*)0x7fff001fed69 = 0xb5;
    *(uint64_t*)0x7fff001fed68 = v5768;

    // 0x1424d0317: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t394;
    *(uint8_t*)0x7fff001fed9e = t395;
    *(uint8_t*)0x7fff001fed9d = t396;
    *(uint8_t*)0x7fff001fed9c = t397;
    *(uint8_t*)0x7fff001fed9b = t398;
    *(uint8_t*)0x7fff001fed9a = t399;
    *(uint8_t*)0x7fff001fed99 = t400;
    *(uint64_t*)0x7fff001fed98 = v5781;

    // 0x1424d0322: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t401;
    *(uint8_t*)0x7fff001fedf6 = t402;
    *(uint8_t*)0x7fff001fedf5 = t403;
    *(uint8_t*)0x7fff001fedf4 = t404;
    *(uint8_t*)0x7fff001fedf3 = t405;
    *(uint8_t*)0x7fff001fedf2 = t406;
    *(uint8_t*)0x7fff001fedf1 = t407;
    *(uint64_t*)0x7fff001fedf0 = v5794;

    // 0x1424d032a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v5807;

    // 0x1424d0335: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t408;
    *(uint8_t*)0x7fff001feda6 = t409;
    *(uint8_t*)0x7fff001feda5 = t410;
    *(uint8_t*)0x7fff001feda4 = t411;
    *(uint8_t*)0x7fff001feda3 = t412;
    *(uint8_t*)0x7fff001feda2 = t413;
    *(uint8_t*)0x7fff001feda1 = t414;
    *(uint64_t*)0x7fff001feda0 = v5820;

    // 0x1424d0343: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v5833;

    // 0x1424d0351: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t415;
    *(uint8_t*)0x7fff001fed26 = t416;
    *(uint8_t*)0x7fff001fed25 = t417;
    *(uint8_t*)0x7fff001fed24 = t418;
    *(uint8_t*)0x7fff001fed23 = t419;
    *(uint8_t*)0x7fff001fed22 = t420;
    *(uint8_t*)0x7fff001fed21 = t421;
    *(uint64_t*)0x7fff001fed20 = v5846;

    // 0x1424d035f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t422;
    *(uint8_t*)0x7fff001fed0e = t423;
    *(uint8_t*)0x7fff001fed0d = t424;
    *(uint8_t*)0x7fff001fed0c = t425;
    *(uint8_t*)0x7fff001fed0b = t426;
    *(uint8_t*)0x7fff001fed0a = t427;
    *(uint8_t*)0x7fff001fed09 = t428;
    *(uint64_t*)0x7fff001fed08 = v5859;

    // 0x1424d036d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t429;
    *(uint8_t*)0x7fff001fed06 = t430;
    *(uint8_t*)0x7fff001fed05 = t431;
    *(uint8_t*)0x7fff001fed04 = t432;
    *(uint8_t*)0x7fff001fed03 = t433;
    *(uint8_t*)0x7fff001fed02 = t434;
    *(uint8_t*)0x7fff001fed01 = t435;
    *(uint64_t*)0x7fff001fed00 = v5872;

    // 0x1424d037b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t436;
    *(uint8_t*)0x7fff001fecfe = t437;
    *(uint8_t*)0x7fff001fecfd = t438;
    *(uint8_t*)0x7fff001fecfc = t439;
    *(uint8_t*)0x7fff001fecfb = t440;
    *(uint8_t*)0x7fff001fecfa = t441;
    *(uint8_t*)0x7fff001fecf9 = t442;
    *(uint64_t*)0x7fff001fecf8 = v5885;

    // 0x1424d0389: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t443;
    *(uint8_t*)0x7fff001fecf6 = t444;
    *(uint8_t*)0x7fff001fecf5 = t445;
    *(uint8_t*)0x7fff001fecf4 = t446;
    *(uint8_t*)0x7fff001fecf3 = t447;
    *(uint8_t*)0x7fff001fecf2 = t448;
    *(uint8_t*)0x7fff001fecf1 = t449;
    *(uint64_t*)0x7fff001fecf0 = v5898;

    // 0x1424d03a2: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001ff0f0 = v5915;

    // 0x1424d03c4: and ecx, edi
    *(bytes<0>*)<sym> = t450;

    // 0x1424d03ce: cmp ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x1424d03d5: cmp ebx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x1424d03e5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6019;

    // 0x1424d03fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6034;

    // 0x1424d0403: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t391;

    // 0x1424d040c: and edx, r12d
    *(bytes<0>*)<sym> = t453;

    // 0x1424d040f: or edx, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x1424d0411: add edx, eax
    *(bytes<0>*)<sym> = t455;

    // 0x1424d04e4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6344;

    // 0x1424d0602: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6692;

    // 0x1424d075a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7074;

    // 0x1424d0773: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7091;

    // 0x1424d0788: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7106;

    // 0x1424d07a1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7123;

    // 0x1424d07b3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7138;

    // 0x1424d07c5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7153;

    // 0x1424d07f5: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fecd7 = 0x3a;
    *(uint8_t*)0x7fff001fecd6 = 0xc9;
    *(uint8_t*)0x7fff001fecd5 = 0x69;
    *(uint8_t*)0x7fff001fecd4 = 0xfb;
    *(uint8_t*)0x7fff001fecd3 = 0xe3;
    *(uint8_t*)0x7fff001fecd2 = 0xc;
    *(uint8_t*)0x7fff001fecd1 = 0x87;
    *(uint64_t*)0x7fff001fecd0 = v6787;

    // 0x1424d080f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc47812565bb39554;

    // 0x1424d0914: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7536;

    // 0x1424d0941: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7587;

    // 0x1424d0974: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t456;
    *(uint8_t*)0x7fff001fed3e = t457;
    *(uint8_t*)0x7fff001fed3d = t458;
    *(uint8_t*)0x7fff001fed3c = t459;
    *(uint8_t*)0x7fff001fed3b = t460;
    *(uint8_t*)0x7fff001fed3a = t461;
    *(uint8_t*)0x7fff001fed39 = t462;
    *(uint64_t*)0x7fff001fed38 = v7658;

    // 0x1424d0985: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x1c;
    *(uint8_t*)0x7fff001fee0e = 0xef;
    *(uint8_t*)0x7fff001fee0d = 0xca;
    *(uint8_t*)0x7fff001fee0c = 0x3c;
    *(uint8_t*)0x7fff001fee0b = 0x38;
    *(uint8_t*)0x7fff001fee0a = 0x7;
    *(uint8_t*)0x7fff001fee09 = 0xb5;
    *(uint64_t*)0x7fff001fee08 = v7678;

    // 0x1424d0a4b: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v7912;

    // 0x1424d0a6d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7956;

    // 0x1424d0ab7: cmp r11, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x1424d0acb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8063;

    // 0x1424d0b01: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t464;
    *(uint8_t*)0x7fff001fedbe = t465;
    *(uint8_t*)0x7fff001fedbd = t466;
    *(uint8_t*)0x7fff001fedbc = t467;
    *(uint8_t*)0x7fff001fedbb = t468;
    *(uint8_t*)0x7fff001fedba = t469;
    *(uint8_t*)0x7fff001fedb9 = t470;
    *(uint64_t*)0x7fff001fedb8 = v8134;

    // 0x1424d0b23: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8184;

    // 0x1424d0c33: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8496;

    // 0x1424d0cba: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0xa4;
    *(uint8_t*)0x7fff001fee16 = 0xad;
    *(uint8_t*)0x7fff001fee15 = 0x50;
    *(uint8_t*)0x7fff001fee14 = 0xeb;
    *(uint8_t*)0x7fff001fee13 = 0x91;
    *(uint8_t*)0x7fff001fee12 = 0xd0;
    *(uint8_t*)0x7fff001fee11 = 0x61;
    *(uint64_t*)0x7fff001fee10 = v8679;

    // 0x1424d0d41: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v8885;

    // 0x1424d0d5b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8923;

    // 0x1424d0d88: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8531;

    // 0x1424d0d96: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t478;
    *(uint8_t*)0x7fff001fedf6 = t479;
    *(uint8_t*)0x7fff001fedf5 = t480;
    *(uint8_t*)0x7fff001fedf4 = t481;
    *(uint8_t*)0x7fff001fedf3 = t482;
    *(uint8_t*)0x7fff001fedf2 = t483;
    *(uint8_t*)0x7fff001fedf1 = t484;
    *(uint64_t*)0x7fff001fedf0 = v9027;

    // 0x1424d0de5: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9131;

    // 0x1424d0ded: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9142;

    // 0x1424d0dfe: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9075;

    // 0x1424d0e26: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9266;

    // 0x1424d0eb8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0ec1: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1424d0ef7: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0f01: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d0f11: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x1424d0f1f: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0xad;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0xeb;
    *(uint8_t*)0x7fff001fee43 = 0x91;
    *(uint8_t*)0x7fff001fee42 = 0xd0;
    *(uint8_t*)0x7fff001fee41 = 0x61;
    *(uint64_t*)0x7fff001fee40 = v9649;

    // 0x1424d0f29: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v9662;

    // 0x1424d0f31: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
    *(uint64_t*)0x7fff001fee70 = v9675;

    // 0x1424d0f35: mov qword ptr [rcx + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v9175;

    // 0x1424d0f40: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9699;

    // 0x1424d0f44: mov qword ptr [rcx + 0x88], r10
    *(uint64_t*)0x7fff001feec8 = v9364;

    // 0x1424d0f59: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3e80000;

    // 0x1424d0fb1: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t499;
    *(uint8_t*)0x7fff001fef2e = t500;
    *(uint8_t*)0x7fff001fef2d = t501;
    *(uint8_t*)0x7fff001fef2c = t502;
    *(uint8_t*)0x7fff001fef2b = t503;
    *(uint8_t*)0x7fff001fef2a = t504;
    *(uint8_t*)0x7fff001fef29 = t505;
    *(uint64_t*)0x7fff001fef28 = v9864;

    // 0x1424d1004: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9929;

    // 0x1424d104a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10012;

    // 0x1424d107d: mov qword ptr [r10 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v10093;

    // 0x1424d10a2: mov qword ptr [r10 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v10144;

    // 0x1424d10dc: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
    *(uint64_t*)0x7fff001fef40 = v10223;

    // 0x1424d1119: mov qword ptr [r10 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v10301;

    // 0x1424d1160: mov qword ptr [r10 + 0x150], r9
    *(uint64_t*)0x7fff001fef90 = v10396;

    // 0x1424d117f: mov qword ptr [r10 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v10431;

    // 0x1424d11d8: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t513;
    *(uint8_t*)0x7fff001fefb6 = t514;
    *(uint8_t*)0x7fff001fefb5 = t515;
    *(uint8_t*)0x7fff001fefb4 = t516;
    *(uint8_t*)0x7fff001fefb3 = t517;
    *(uint8_t*)0x7fff001fefb2 = t518;
    *(uint8_t*)0x7fff001fefb1 = t519;
    *(uint64_t*)0x7fff001fefb0 = v10552;

    // 0x1424d1201: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10611;

    // 0x1424d1223: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10641;

    // 0x1424d1242: mov qword ptr [r10 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10672;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10865;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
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
    *(bytes<0>*)<sym> = t520;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v2644;
    *(uint8_t*)0x7fff001ff0f6 = v2645;
    *(uint8_t*)0x7fff001ff0f5 = v2646;
    *(uint8_t*)0x7fff001ff0f4 = v2647;
    *(uint8_t*)0x7fff001ff0f3 = v2648;
    *(uint8_t*)0x7fff001ff0f2 = v2649;
    *(uint8_t*)0x7fff001ff0f1 = v2650;
    *(uint8_t*)0x7fff001ff0ef = v10561;
    *(uint8_t*)0x7fff001ff0ee = v10562;
    *(uint8_t*)0x7fff001ff0ed = v10563;
    *(uint8_t*)0x7fff001ff0ec = v10564;
    *(uint8_t*)0x7fff001ff0eb = v10565;
    *(uint8_t*)0x7fff001ff0ea = v10566;
    *(uint8_t*)0x7fff001ff0e9 = v10567;
    *(uint128_t*)0x7fff001ff0e8 = v10951;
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
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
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
    *(bytes<0>*)<sym> = t521;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2494;
    *(uint8_t*)0x7fff001ff086 = v2495;
    *(uint8_t*)0x7fff001ff085 = v2496;
    *(uint8_t*)0x7fff001ff084 = v2497;
    *(uint8_t*)0x7fff001ff083 = v2498;
    *(uint8_t*)0x7fff001ff082 = v2499;
    *(uint8_t*)0x7fff001ff081 = v2500;
    *(uint8_t*)0x7fff001ff080 = v2501;
    *(uint8_t*)0x7fff001ff07f = v10232;
    *(uint8_t*)0x7fff001ff07e = v10233;
    *(uint8_t*)0x7fff001ff07d = v10234;
    *(uint8_t*)0x7fff001ff07c = v10235;
    *(uint8_t*)0x7fff001ff07b = v10236;
    *(uint8_t*)0x7fff001ff07a = v10237;
    *(uint8_t*)0x7fff001ff079 = v10238;
    *(uint128_t*)0x7fff001ff078 = v11162;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t522;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v9873;
    *(uint8_t*)0x7fff001ff066 = v9874;
    *(uint8_t*)0x7fff001ff065 = v9875;
    *(uint8_t*)0x7fff001ff064 = v9876;
    *(uint8_t*)0x7fff001ff063 = v9877;
    *(uint8_t*)0x7fff001ff062 = v9878;
    *(uint8_t*)0x7fff001ff061 = v9879;
    *(uint8_t*)0x7fff001ff060 = v9880;
    *(uint8_t*)0x7fff001ff05f = v2431;
    *(uint8_t*)0x7fff001ff05e = v2432;
    *(uint8_t*)0x7fff001ff05d = v2433;
    *(uint8_t*)0x7fff001ff05c = v2434;
    *(uint8_t*)0x7fff001ff05b = v2435;
    *(uint8_t*)0x7fff001ff05a = v2436;
    *(uint8_t*)0x7fff001ff059 = v2437;
    *(uint128_t*)0x7fff001ff058 = v11223;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x1;
    *(uint8_t*)0x7fff001ff03b = 0x40;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x3d;
    *(uint128_t*)0x7fff001ff038 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x2;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t523;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2143;
    *(uint8_t*)0x7fff001fefb6 = v2144;
    *(uint8_t*)0x7fff001fefb5 = v2145;
    *(uint8_t*)0x7fff001fefb4 = v2146;
    *(uint8_t*)0x7fff001fefb3 = v2147;
    *(uint8_t*)0x7fff001fefb2 = v2148;
    *(uint8_t*)0x7fff001fefb1 = v2149;
    *(uint8_t*)0x7fff001fefaf = v9678;
    *(uint8_t*)0x7fff001fefae = v9679;
    *(uint8_t*)0x7fff001fefad = v9680;
    *(uint8_t*)0x7fff001fefac = v9681;
    *(uint8_t*)0x7fff001fefab = v9682;
    *(uint8_t*)0x7fff001fefaa = v9683;
    *(uint8_t*)0x7fff001fefa9 = v9684;
    *(uint128_t*)0x7fff001fefa8 = v11554;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v9665;
    *(uint8_t*)0x7fff001fef86 = v9666;
    *(uint8_t*)0x7fff001fef85 = v9667;
    *(uint8_t*)0x7fff001fef84 = v9668;
    *(uint8_t*)0x7fff001fef83 = v9669;
    *(uint8_t*)0x7fff001fef82 = v9670;
    *(uint8_t*)0x7fff001fef81 = v9671;
    *(uint8_t*)0x7fff001fef7f = v9652;
    *(uint8_t*)0x7fff001fef7e = v9653;
    *(uint8_t*)0x7fff001fef7d = v9654;
    *(uint8_t*)0x7fff001fef7c = v9655;
    *(uint8_t*)0x7fff001fef7b = v9656;
    *(uint8_t*)0x7fff001fef7a = v9657;
    *(uint8_t*)0x7fff001fef79 = v9658;
    *(uint128_t*)0x7fff001fef78 = v11645;

    // 0x1417c13d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef78 = v11700;

    // 0x1417c13e7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff11f = 0xed;
    *(uint8_t*)0x7fff001ff11e = 0x79;
    *(uint8_t*)0x7fff001ff11d = 0x1;
    *(uint8_t*)0x7fff001ff11c = 0x17;
    *(uint8_t*)0x7fff001ff11b = 0xc9;
    *(uint8_t*)0x7fff001ff11a = 0x17;
    *(uint8_t*)0x7fff001ff119 = 0xca;
    *(uint64_t*)0x7fff001ff118 = v11721;

    // 0x142126e02: push rbp
    *(uint8_t*)0x7fff001fef67 = t525;
    *(uint8_t*)0x7fff001fef66 = t526;
    *(uint8_t*)0x7fff001fef65 = t527;
    *(uint8_t*)0x7fff001fef64 = t528;
    *(uint8_t*)0x7fff001fef63 = t529;
    *(uint8_t*)0x7fff001fef62 = t530;
    *(uint8_t*)0x7fff001fef61 = t531;
    *(uint64_t*)0x7fff001fef60 = v10861;

    // 0x142126e2e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x49f32710e8b23993;

    // 0x142126e34: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11810;

    // 0x142126e47: cmp r11, rax
    *(bytes<0>*)<sym> = 0x49f32710e8b23994;

    // 0x142126e4e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fef50 = v11840;

    // 0x142126e64: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x859bd7a2be0f5f32;

    // 0x142126e75: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x859bd7a2be0f5f31;

    // 0x142126eaa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fef40 = v11931;

    // 0x142126ec8: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001feedf = 0x91;
    *(uint8_t*)0x7fff001feede = 0x1c;
    *(uint8_t*)0x7fff001feedd = 0x19;
    *(uint8_t*)0x7fff001feedc = 0xec;
    *(uint8_t*)0x7fff001feedb = 0xd7;
    *(uint8_t*)0x7fff001feeda = 0x59;
    *(uint8_t*)0x7fff001feed9 = 0x8d;
    *(uint64_t*)0x7fff001feed8 = v11961;

    // 0x142126fee: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fef3f = 0xed;
    *(uint8_t*)0x7fff001fef3e = 0x79;
    *(uint8_t*)0x7fff001fef3d = 0x1;
    *(uint8_t*)0x7fff001fef3c = 0x17;
    *(uint8_t*)0x7fff001fef3b = 0xc9;
    *(uint8_t*)0x7fff001fef3a = 0x17;
    *(uint8_t*)0x7fff001fef39 = 0xca;
    *(uint64_t*)0x7fff001fef38 = v11782;

    // 0x142126ff7: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fef5f = 0xe2;

    // 0x142127000: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v12333;

    // 0x1421270a3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001feeff = 0x2a;
    *(uint8_t*)0x7fff001feefe = 0x44;
    *(uint8_t*)0x7fff001feefd = 0xe0;
    *(uint8_t*)0x7fff001feefc = 0x11;
    *(uint8_t*)0x7fff001feefb = 0x2;
    *(uint8_t*)0x7fff001feefa = 0x89;
    *(uint8_t*)0x7fff001feef9 = 0x47;
    *(uint64_t*)0x7fff001feef8 = v12520;

    // 0x1421270be: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fef07 = 0xf4;
    *(uint8_t*)0x7fff001fef06 = 0x63;
    *(uint8_t*)0x7fff001fef05 = 0xd5;
    *(uint8_t*)0x7fff001fef04 = 0x84;
    *(uint8_t*)0x7fff001fef03 = 0x4a;
    *(uint8_t*)0x7fff001fef02 = 0xbc;
    *(uint8_t*)0x7fff001fef01 = 0x4b;
    *(uint64_t*)0x7fff001fef00 = v12558;

    // 0x1421270c5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v12576;

    // 0x142127114: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fef17 = 0x69;
    *(uint8_t*)0x7fff001fef16 = 0x38;
    *(uint8_t*)0x7fff001fef15 = 0x35;
    *(uint8_t*)0x7fff001fef14 = 0x31;
    *(uint8_t*)0x7fff001fef13 = 0xa1;
    *(uint8_t*)0x7fff001fef12 = 0x42;
    *(uint8_t*)0x7fff001fef11 = 0x88;
    *(uint64_t*)0x7fff001fef10 = v12681;

    // 0x142127147: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v12743;

    // 0x142127270: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v13099;

    // 0x1421272a8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v13172;

    // 0x1421272b6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fef0f = 0x89;
    *(uint8_t*)0x7fff001fef0e = 0x7c;
    *(uint8_t*)0x7fff001fef0d = 0x1f;
    *(uint8_t*)0x7fff001fef0c = 0x55;
    *(uint8_t*)0x7fff001fef0b = 0xa8;
    *(uint8_t*)0x7fff001fef0a = 0x27;
    *(uint8_t*)0x7fff001fef09 = 0x6b;
    *(uint64_t*)0x7fff001fef08 = v13201;

    // 0x1421272e0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x331d4978acd74d4;

    // 0x1421273a2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13472;

    // 0x1421273d8: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v13398;

    // 0x14212740e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf97e119044640a5;

    // 0x142127464: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fef2f = 0xbb;
    *(uint8_t*)0x7fff001fef2e = 0x86;
    *(uint8_t*)0x7fff001fef2d = 0x95;
    *(uint8_t*)0x7fff001fef2c = 0xc2;
    *(uint8_t*)0x7fff001fef2b = 0x59;
    *(uint8_t*)0x7fff001fef2a = 0x98;
    *(uint8_t*)0x7fff001fef29 = 0x91;
    *(uint64_t*)0x7fff001fef28 = v13724;

    // 0x1421274e6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13874;

    // 0x142127509: mov qword ptr [rax + r10], r11
    *(uint8_t*)0x7fff001feecf = 0x91;
    *(uint8_t*)0x7fff001feece = 0x1c;
    *(uint8_t*)0x7fff001feecd = 0x19;
    *(uint8_t*)0x7fff001feecc = 0xec;
    *(uint8_t*)0x7fff001feecb = 0xd7;
    *(uint8_t*)0x7fff001feeca = 0x59;
    *(uint8_t*)0x7fff001feec9 = 0x8d;
    *(uint64_t*)0x7fff001feec8 = v13895;

    // 0x14212756b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fef47 = 0xaa;
    *(uint8_t*)0x7fff001fef46 = 0x42;
    *(uint8_t*)0x7fff001fef45 = 0x1b;
    *(uint8_t*)0x7fff001fef44 = 0x17;
    *(uint8_t*)0x7fff001fef43 = 0x46;
    *(uint8_t*)0x7fff001fef42 = 0xf6;
    *(uint8_t*)0x7fff001fef41 = 0xa8;
    *(uint64_t*)0x7fff001fef40 = v13974;

    // 0x14212756f: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fef7f = 0xaa;
    *(uint8_t*)0x7fff001fef7e = 0x42;
    *(uint8_t*)0x7fff001fef7d = 0x1b;
    *(uint8_t*)0x7fff001fef7c = 0x16;
    *(uint8_t*)0x7fff001fef7b = 0x6;
    *(uint8_t*)0x7fff001fef7a = 0xf6;
    *(uint8_t*)0x7fff001fef79 = 0x6a;
    *(uint64_t*)0x7fff001fef78 = v13767;

    // 0x142127572: mov qword ptr [r15 + 0xf8], r9
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v13868;

    // 0x142127587: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001ff07f = t532;
    *(uint8_t*)0x7fff001ff07e = t533;
    *(uint8_t*)0x7fff001ff07d = t534;
    *(uint8_t*)0x7fff001ff07c = t535;
    *(uint8_t*)0x7fff001ff07b = t536;
    *(uint8_t*)0x7fff001ff07a = t537;
    *(uint8_t*)0x7fff001ff079 = t538;
    *(uint64_t*)0x7fff001ff078 = v14029;

    // 0x1421275df: mov qword ptr [r15 + 0x120], rsi
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v14125;

    // 0x142127623: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001ff117 = 0x32;
    *(uint8_t*)0x7fff001ff116 = 0x18;
    *(uint8_t*)0x7fff001ff115 = 0xf7;
    *(uint8_t*)0x7fff001ff114 = 0x22;
    *(uint8_t*)0x7fff001ff113 = 0x33;
    *(uint8_t*)0x7fff001ff112 = 0x18;
    *(uint8_t*)0x7fff001ff111 = 0xa6;
    *(uint64_t*)0x7fff001ff110 = v14206;

    // 0x14049c49d: call 0x14038d18e
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x1;
    *(uint8_t*)0x7fff001fef73 = 0x40;
    *(uint8_t*)0x7fff001fef72 = 0x49;
    *(uint8_t*)0x7fff001fef71 = 0xc4;
    *(uint64_t*)0x7fff001fef70 = 0x14049c4a2;
```
