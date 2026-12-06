# Devirtualized pseudocode — chain bdll_180390d35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180390d35` |
| seed | `0xd06e4476d9c51877` |
| insns_emulated | `3277` |
| expected_insns | `1054` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd358` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 999 |
| raw mem_writes | 5758 |
| stmts after lifting | 2619 |
| constant-only writes before fold | 1492 |
| constant-only writes after fold  | 1492 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 797 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd35a
```

## CSE common sub-expressions

```
    t1 = (v3142 ^ v3140)
    t2 = (v3146 * v3140)
    t3 = (v3157 >> 0x3c)
    t4 = (v3166 >> 0x20)
    t5 = (v3168 >> (zext<64>(extract<7:0>(v3159)) & 0x3f))
    t6 = (v3175 ^ v3153)
    t7 = (v3193 ^ v3191)
    t8 = (v3195 * v3191)
    t9 = (v3206 >> 0x3c)
   t10 = (v3215 >> 0x20)
   t11 = (v3217 >> (zext<64>(extract<7:0>(v3208)) & 0x3f))
   t12 = (v3189 * v3140)
   t13 = (v3224 ^ v3202)
   t14 = (v3235 * v3191)
   t15 = (v3242 ^ v3231)
   t16 = (v3266 ^ v3253)
   t17 = (v3268 * v3253)
   t18 = (v3279 >> 0x3c)
   t19 = (v3288 >> 0x20)
   t20 = (v3290 >> (zext<64>(extract<7:0>(v3281)) & 0x3f))
   t21 = (v3304 ^ v3246)
   t22 = (v3297 ^ v3275)
   t23 = (v3313 * v3253)
   t24 = (v3320 ^ v3231)
   t25 = (v3342 ^ v3324)
   t26 = (v3344 | v3306)
   t27 = (v3360 ^ v3358)
   t28 = (v3362 * v3358)
   t29 = (v3373 >> 0x3c)
   t30 = (v3382 >> 0x20)
   t31 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
   t32 = (v3391 ^ v3369)
   t33 = (v3398 * v3358)
   t34 = (v3405 ^ v3231)
   t35 = (v3416 ^ v3409)
   t36 = (v3418 | v3351)
   t37 = concat(0x0, ((v3430 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3436)
   t39 = (v3711 * v3437)
   t40 = (v5207 ^ v5203)
   t41 = (v5209 * v5203)
   t42 = (v5220 >> 0x3c)
   t43 = (v5229 >> 0x20)
   t44 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t45 = (v5238 ^ v5216)
   t46 = (v5245 * v5203)
   t47 = (v5252 ^ v3231)
   t48 = (v5320 - v5312)
   t49 = (v5330 + v5322)
   t50 = (v5332 * v3437)
   t51 = (v5340 + v5312)
   t52 = (v5354 ^ v5352)
   t53 = (v5356 * v5352)
   t54 = (v5367 >> 0x3c)
   t55 = (v5376 >> 0x20)
   t56 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
   t57 = (v5385 ^ v5363)
   t58 = (v5401 ^ v5399)
   t59 = (v5403 * v5399)
   t60 = (v5414 >> 0x3c)
   t61 = (v5423 >> 0x20)
   t62 = (v5425 >> (zext<64>(extract<7:0>(v5416)) & 0x3f))
   t63 = (v5392 * v5352)
   t64 = (v5432 ^ v5410)
   t65 = (v5443 * v5399)
   t66 = -(v5465)
   t67 = (v5475 - v5344)
   t68 = (v5439 ^ v5450)
   t69 = (v5538 ^ v5534)
   t70 = (v5540 * v5534)
   t71 = (v5551 >> 0x3c)
   t72 = (v5560 >> 0x20)
   t73 = (v5562 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
   t74 = (v5569 ^ v5547)
   t75 = (v5576 * v5534)
   t76 = (v5583 ^ v5450)
   t77 = concat(0x0, ((v5602 == 1) ? 0x1 : 0x0))
   t78 = (v5618 ^ v5616)
   t79 = (v5620 * v5616)
   t80 = (v5631 >> 0x3c)
   t81 = (v5640 >> 0x20)
   t82 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t83 = (v5649 ^ v5627)
   t84 = (v5696 * v5616)
   t85 = (v5703 ^ v5450)
   t86 = concat(0x7fff001fed, ((v5722 == 1) ? 0x1 : 0x0))
   t87 = (v5536 ^ v5730)
   t88 = (v5732 * v5730)
   t89 = (v5743 >> 0x3c)
   t90 = (v5752 >> 0x20)
   t91 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
   t92 = (v5761 ^ v5739)
   t93 = (v5774 * v5730)
   t94 = (v5781 ^ v5450)
   t95 = concat(0x0, (((v5602 == 1) ? 0x1 : 0x0) & ((v5528 == 1) ? 0x1 : 0x0)))
   t96 = concat(0x0, ((((v5602 == 1) ? 0x1 : 0x0) & ((v5528 == 1) ? 0x1 : 0x0)) & ((v5722 == 1) ? 0x1 : 0x0)))
   t97 = zext<?>(v5908)
   t98 = zext<?>(v5911)
   t99 = (v5930 - v5932)
  t100 = (v5942 + v5785)
  t101 = (v5944 + v5934)
  t102 = (v5952 * v5912)
  t103 = (v5932 + v5960)
  t104 = (v5467 - v5964)
  t105 = (v6031 + v5983)
  t106 = concat(extract<63:8>(v5627), 0x0)
  t107 = zext<?>(v6312)
  t108 = concat(extract<63:8>(v6313), 0x0)
  t109 = (v5934 + v6423)
  t110 = (v6441 - v5960)
  t111 = (v6465 + v6457)
  t112 = (v5344 + v3512)
  t113 = (v6475 + v5964)
  t114 = (v6499 + v6491)
  t115 = (v6549 * v6577)
  t116 = (v6614 - v6584)
  t117 = (v6674 - v6676)
  t118 = (v6678 * v6693)
  t119 = (v6700 + v6676)
  t120 = (v6734 - v6725)
  t121 = (v6744 + v6736)
  t122 = (v6746 * v6693)
  t123 = (v6760 + v6754)
  t124 = (v5891 - v6787)
  t125 = (v6853 - v6851)
  t126 = (v6923 - v6921)
  t127 = (v6947 - v6945)
  t128 = concat(extract<63:8>(v6945), ((v5722 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v6945), (((v5722 == 1) ? 0x1 : 0x0) & ((v5602 == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v6945), ((((v5722 == 1) ? 0x1 : 0x0) & ((v5602 == 1) ? 0x1 : 0x0)) & ((v5528 == 1) ? 0x1 : 0x0)))
  t131 = zext<?>(v6988)
  t132 = zext<?>(v6993)
  t133 = (v7240 - v7238)
  t134 = (v7344 | v3437)
  t135 = (v7358 * v7309)
  t136 = (v7351 * v7297)
  t137 = (v7364 + v7288)
  t138 = (v7387 + zext<?>(v7381))
  t139 = (v7432 - v7448)
  t140 = (v7440 - (v7360 + zext<?>(v7452)))
  t141 = (v7458 * v7466)
  t142 = (v7450 * v7466)
  t143 = (v7379 + v7472)
  t144 = ((v7389 + v7468) + zext<?>(v7478))
  t145 = (v7297 - v7448)
  t146 = (v7309 - (v7360 + zext<?>(v7507)))
  t147 = (v7505 - v7472)
  t148 = (v7513 - (v7468 + zext<?>(v7523)))
  t149 = (v7484 + zext<?>(v7549))
  t150 = (v7604 * v7611)
  t151 = (v7613 | v7286)
  t152 = (v7624 - v7617)
  t153 = (v7626 * v7634)
  t154 = (v7636 + v7617)
  t155 = (v7648 - v7640)
  t156 = (v7692 - v7694)
  t157 = (v7696 * v7634)
  t158 = (v7685 - v7694)
  t159 = (v7694 + v7704)
  t160 = (v7708 - v7704)
  t161 = (v7732 + v7724)
  t162 = (v7849 + v5256)
  t163 = (v7857 * v7611)
  t164 = (v7865 + v7817)
  t165 = (v7877 - v7869)
  t166 = (v7831 + v7879)
  t167 = (v7286 + v7869)
  t168 = (v7795 - v7869)
  t169 = (v7887 * v7634)
  t170 = (v7895 + v7911)
  t171 = (v7903 - v7911)
  t172 = (v7923 + v7803)
  t173 = (v7955 + v7945)
  t174 = (v8068 * v7611)
  t175 = (v8058 - v8076)
  t176 = (v8088 + v8080)
  t177 = (v8080 - v8098)
  t178 = (v8110 + v8102)
  t179 = (v8112 * v7634)
  t180 = (v8102 - v8120)
  t181 = (v8132 + v8124)
  t182 = (v8154 + v8076)
  t183 = (v8162 + v8098)
  t184 = (v8170 + v8120)
  t185 = (v8194 + v8186)
  t186 = (v8196 + v6524)
  t187 = zext<?>(v8298)
  t188 = (v8405 * v8403)
  t189 = (v8411 >> 0x20)
  t190 = (v8420 >> 0x3c)
  t191 = (v8413 >> (zext<64>(extract<7:0>(v8422)) & 0x3f))
  t192 = (v8429 ^ v8407)
  t193 = (v8436 * v8403)
  t194 = (v8443 ^ v8401)
  t195 = (v8454 * v8447)
  t196 = -(v8456)
  t197 = (v8472 * v8447)
  t198 = -(v8474)
  t199 = (v8490 * v8447)
  t200 = -(v8492)
  t201 = (v8508 * v8447)
  t202 = -(v8510)
  t203 = (v8526 * v8447)
  t204 = (v8532 ^ v8401)
  t205 = (v8534 ^ v8528)
  t206 = (v8548 * v8447)
  t207 = (v8554 - v8550)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2247)
  t265 = extract<55:48>(v2247)
  t266 = extract<47:40>(v2247)
  t267 = extract<39:32>(v2247)
  t268 = extract<31:24>(v2247)
  t269 = extract<23:16>(v2247)
  t270 = extract<15:8>(v2247)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v3144)
  t293 = extract<55:48>(v3144)
  t294 = extract<47:40>(v3144)
  t295 = extract<39:32>(v3144)
  t296 = extract<31:24>(v3144)
  t297 = extract<23:16>(v3144)
  t298 = extract<15:8>(v3144)
  t299 = extract<63:56>(v3231)
  t300 = extract<55:48>(v3231)
  t301 = extract<47:40>(v3231)
  t302 = extract<39:32>(v3231)
  t303 = extract<31:24>(v3231)
  t304 = extract<23:16>(v3231)
  t305 = extract<15:8>(v3231)
  t306 = (extract<31:0>(v3434) & 0x1)
  t307 = extract<63:56>(v3437)
  t308 = extract<55:48>(v3437)
  t309 = extract<47:40>(v3437)
  t310 = extract<39:32>(v3437)
  t311 = extract<31:24>(v3436)
  t312 = extract<23:16>(v3436)
  t313 = extract<15:8>(v3436)
  t314 = extract<63:56>(v3538)
  t315 = extract<55:48>(v3538)
  t316 = extract<47:40>(v3538)
  t317 = extract<39:32>(v3538)
  t318 = extract<31:24>(v3538)
  t319 = extract<23:16>(v3538)
  t320 = extract<15:8>(v3538)
  t321 = extract<63:56>(v3551)
  t322 = extract<55:48>(v3551)
  t323 = extract<47:40>(v3551)
  t324 = extract<39:32>(v3551)
  t325 = extract<31:24>(v3551)
  t326 = extract<23:16>(v3551)
  t327 = extract<15:8>(v3551)
  t328 = extract<63:56>(v3564)
  t329 = extract<55:48>(v3564)
  t330 = extract<47:40>(v3564)
  t331 = extract<39:32>(v3564)
  t332 = extract<31:24>(v3564)
  t333 = extract<23:16>(v3564)
  t334 = extract<15:8>(v3564)
  t335 = extract<63:56>(v3577)
  t336 = extract<55:48>(v3577)
  t337 = extract<47:40>(v3577)
  t338 = extract<39:32>(v3577)
  t339 = extract<31:24>(v3577)
  t340 = extract<23:16>(v3577)
  t341 = extract<15:8>(v3577)
  t342 = extract<63:56>(v3603)
  t343 = extract<55:48>(v3603)
  t344 = extract<47:40>(v3603)
  t345 = extract<39:32>(v3603)
  t346 = extract<31:24>(v3603)
  t347 = extract<23:16>(v3603)
  t348 = extract<15:8>(v3603)
  t349 = extract<63:56>(v3629)
  t350 = extract<55:48>(v3629)
  t351 = extract<47:40>(v3629)
  t352 = extract<39:32>(v3629)
  t353 = extract<31:24>(v3629)
  t354 = extract<23:16>(v3629)
  t355 = extract<15:8>(v3629)
  t356 = extract<63:56>(v3642)
  t357 = extract<55:48>(v3642)
  t358 = extract<47:40>(v3642)
  t359 = extract<39:32>(v3642)
  t360 = extract<31:24>(v3642)
  t361 = extract<23:16>(v3642)
  t362 = extract<15:8>(v3642)
  t363 = extract<63:56>(v3655)
  t364 = extract<55:48>(v3655)
  t365 = extract<47:40>(v3655)
  t366 = extract<39:32>(v3655)
  t367 = extract<31:24>(v3655)
  t368 = extract<23:16>(v3655)
  t369 = extract<15:8>(v3655)
  t370 = extract<63:56>(v3758)
  t371 = extract<55:48>(v3758)
  t372 = extract<47:40>(v3758)
  t373 = extract<39:32>(v3758)
  t374 = extract<31:24>(v3758)
  t375 = extract<23:16>(v3758)
  t376 = extract<15:8>(v3758)
  t377 = extract<63:56>(v5256)
  t378 = extract<55:48>(v5256)
  t379 = extract<47:40>(v5256)
  t380 = extract<39:32>(v5256)
  t381 = extract<31:24>(v5256)
  t382 = extract<23:16>(v5256)
  t383 = extract<15:8>(v5256)
  t384 = extract<63:56>(v5498)
  t385 = extract<55:48>(v5498)
  t386 = extract<47:40>(v5498)
  t387 = extract<39:32>(v5498)
  t388 = extract<31:24>(v5498)
  t389 = extract<23:16>(v5498)
  t390 = extract<15:8>(v5498)
  t391 = (v5513 - v5520)
  t392 = ((v5528 == 1) ? 0x1 : 0x0)
  t393 = (v5587 - v5594)
  t394 = ((v5602 == 1) ? 0x1 : 0x0)
  t395 = (v5707 - v5714)
  t396 = ((v5722 == 1) ? 0x1 : 0x0)
  t397 = extract<63:56>(v5785)
  t398 = extract<55:48>(v5785)
  t399 = extract<47:40>(v5785)
  t400 = extract<39:32>(v5785)
  t401 = extract<31:24>(v5785)
  t402 = extract<23:16>(v5785)
  t403 = extract<15:8>(v5785)
  t404 = ((((v5602 == 1) ? 0x1 : 0x0) & ((v5528 == 1) ? 0x1 : 0x0)) & ((v5722 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v5907)
  t406 = (v5908 & 0x1)
  t407 = extract<63:56>(v5912)
  t408 = extract<55:48>(v5912)
  t409 = extract<47:40>(v5912)
  t410 = extract<39:32>(v5912)
  t411 = extract<31:24>(v5911)
  t412 = extract<23:16>(v5911)
  t413 = extract<15:8>(v5911)
  t414 = extract<63:56>(v5964)
  t415 = extract<55:48>(v5964)
  t416 = extract<47:40>(v5964)
  t417 = extract<39:32>(v5964)
  t418 = extract<31:24>(v5964)
  t419 = extract<23:16>(v5964)
  t420 = extract<15:8>(v5964)
  t421 = extract<31:0>(v6165)
  t422 = extract<63:56>(v6524)
  t423 = extract<55:48>(v6524)
  t424 = extract<47:40>(v6524)
  t425 = extract<39:32>(v6524)
  t426 = extract<31:24>(v6524)
  t427 = extract<23:16>(v6524)
  t428 = extract<15:8>(v6524)
  t429 = extract<63:56>(v6532)
  t430 = extract<55:48>(v6532)
  t431 = extract<47:40>(v6532)
  t432 = extract<39:32>(v6532)
  t433 = extract<31:24>(v6532)
  t434 = extract<23:16>(v6532)
  t435 = extract<15:8>(v6532)
  t436 = extract<63:56>(v6642)
  t437 = extract<55:48>(v6642)
  t438 = extract<47:40>(v6642)
  t439 = extract<39:32>(v6642)
  t440 = extract<31:24>(v6642)
  t441 = extract<23:16>(v6642)
  t442 = extract<15:8>(v6642)
  t443 = extract<63:56>(v6704)
  t444 = extract<55:48>(v6704)
  t445 = extract<47:40>(v6704)
  t446 = extract<39:32>(v6704)
  t447 = extract<31:24>(v6704)
  t448 = extract<23:16>(v6704)
  t449 = extract<15:8>(v6704)
  t450 = extract<63:56>(v6768)
  t451 = extract<55:48>(v6768)
  t452 = extract<47:40>(v6768)
  t453 = extract<39:32>(v6768)
  t454 = extract<31:24>(v6768)
  t455 = extract<23:16>(v6768)
  t456 = extract<15:8>(v6768)
  t457 = extract<63:56>(v6801)
  t458 = extract<55:48>(v6801)
  t459 = extract<47:40>(v6801)
  t460 = extract<39:32>(v6801)
  t461 = extract<31:24>(v6801)
  t462 = extract<23:16>(v6801)
  t463 = extract<15:8>(v6801)
  t464 = extract<63:56>(v6867)
  t465 = extract<55:48>(v6867)
  t466 = extract<47:40>(v6867)
  t467 = extract<39:32>(v6867)
  t468 = extract<31:24>(v6867)
  t469 = extract<23:16>(v6867)
  t470 = extract<15:8>(v6867)
  t471 = ((((v5722 == 1) ? 0x1 : 0x0) & ((v5602 == 1) ? 0x1 : 0x0)) & ((v5528 == 1) ? 0x1 : 0x0))
  t472 = zext<?>(v6987)
  t473 = (v6988 & 0x1)
  t474 = extract<63:56>(v6994)
  t475 = extract<55:48>(v6994)
  t476 = extract<47:40>(v6994)
  t477 = extract<39:32>(v6994)
  t478 = extract<31:24>(v6993)
  t479 = extract<23:16>(v6993)
  t480 = extract<15:8>(v6993)
  t481 = extract<63:56>(v6937)
  t482 = extract<55:48>(v6937)
  t483 = extract<47:40>(v6937)
  t484 = extract<39:32>(v6937)
  t485 = extract<31:24>(v6937)
  t486 = extract<23:16>(v6937)
  t487 = extract<15:8>(v6937)
  t488 = extract<63:56>(v6963)
  t489 = extract<55:48>(v6963)
  t490 = extract<47:40>(v6963)
  t491 = extract<39:32>(v6963)
  t492 = extract<31:24>(v6963)
  t493 = extract<23:16>(v6963)
  t494 = extract<15:8>(v6963)
  t495 = extract<63:56>(v7254)
  t496 = extract<55:48>(v7254)
  t497 = extract<47:40>(v7254)
  t498 = extract<39:32>(v7254)
  t499 = extract<31:24>(v7254)
  t500 = extract<23:16>(v7254)
  t501 = extract<15:8>(v7254)
  t502 = extract<63:56>(v7364)
  t503 = extract<55:48>(v7364)
  t504 = extract<47:40>(v7364)
  t505 = extract<39:32>(v7364)
  t506 = extract<31:24>(v7364)
  t507 = extract<23:16>(v7364)
  t508 = extract<15:8>(v7364)
  t509 = extract<63:56>(v7563)
  t510 = extract<55:48>(v7563)
  t511 = extract<47:40>(v7563)
  t512 = extract<39:32>(v7563)
  t513 = extract<31:24>(v7563)
  t514 = extract<23:16>(v7563)
  t515 = extract<15:8>(v7563)
  t516 = extract<63:56>(v7547)
  t517 = extract<55:48>(v7547)
  t518 = extract<47:40>(v7547)
  t519 = extract<39:32>(v7547)
  t520 = extract<31:24>(v7547)
  t521 = extract<23:16>(v7547)
  t522 = extract<15:8>(v7547)
  t523 = extract<63:56>(v7555)
  t524 = extract<55:48>(v7555)
  t525 = extract<47:40>(v7555)
  t526 = extract<39:32>(v7555)
  t527 = extract<31:24>(v7555)
  t528 = extract<23:16>(v7555)
  t529 = extract<15:8>(v7555)
  t530 = extract<63:56>(v7664)
  t531 = extract<55:48>(v7664)
  t532 = extract<47:40>(v7664)
  t533 = extract<39:32>(v7664)
  t534 = extract<31:24>(v7664)
  t535 = extract<23:16>(v7664)
  t536 = extract<15:8>(v7664)
  t537 = extract<63:56>(v7746)
  t538 = extract<55:48>(v7746)
  t539 = extract<47:40>(v7746)
  t540 = extract<39:32>(v7746)
  t541 = extract<31:24>(v7746)
  t542 = extract<23:16>(v7746)
  t543 = extract<15:8>(v7746)
  t544 = extract<63:56>(v7975)
  t545 = extract<55:48>(v7975)
  t546 = extract<47:40>(v7975)
  t547 = extract<39:32>(v7975)
  t548 = extract<31:24>(v7975)
  t549 = extract<23:16>(v7975)
  t550 = extract<15:8>(v7975)
  t551 = concat(v7588, v7589, v7590, v7591, v7592, v7593, v7594, v7595, v7577, v7578, v7579, v7580, v7581, v7582, v7583, v7584)
  t552 = extract<63:56>(v8262)
  t553 = extract<55:48>(v8262)
  t554 = extract<47:40>(v8262)
  t555 = extract<39:32>(v8262)
  t556 = extract<31:24>(v8262)
  t557 = extract<23:16>(v8262)
  t558 = extract<15:8>(v8262)
  t559 = extract<63:56>(v8266)
  t560 = extract<55:48>(v8266)
  t561 = extract<47:40>(v8266)
  t562 = extract<39:32>(v8266)
  t563 = extract<31:24>(v8266)
  t564 = extract<23:16>(v8266)
  t565 = extract<15:8>(v8266)
  t566 = extract<63:56>(v8282)
  t567 = extract<55:48>(v8282)
  t568 = extract<47:40>(v8282)
  t569 = extract<39:32>(v8282)
  t570 = extract<31:24>(v8282)
  t571 = extract<23:16>(v8282)
  t572 = extract<15:8>(v8282)
  t573 = extract<63:56>(v8240)
  t574 = extract<55:48>(v8240)
  t575 = extract<47:40>(v8240)
  t576 = extract<39:32>(v8240)
  t577 = extract<31:24>(v8240)
  t578 = extract<23:16>(v8240)
  t579 = extract<15:8>(v8240)
  t580 = extract<63:56>(v8274)
  t581 = extract<55:48>(v8274)
  t582 = extract<47:40>(v8274)
  t583 = extract<39:32>(v8274)
  t584 = extract<31:24>(v8274)
  t585 = extract<23:16>(v8274)
  t586 = extract<15:8>(v8274)
  t587 = extract<7:0>(v8550)
  t588 = (0x2 * extract<7:0>(v8550))
  t589 = (0x3 * extract<7:0>(v8550))
  t590 = (0x4 * extract<7:0>(v8550))
  t591 = (0x5 * extract<7:0>(v8550))
  t592 = (0x6 * extract<7:0>(v8550))
  t593 = (0x7 * extract<7:0>(v8550))
  t594 = (0x8 * extract<7:0>(v8550))
  t595 = (0x9 * extract<7:0>(v8550))
  t596 = (0xa * extract<7:0>(v8550))
  t597 = (0xb * extract<7:0>(v8550))
  t598 = (0xc * extract<7:0>(v8550))
  t599 = (0xd * extract<7:0>(v8550))
  t600 = (0xe * extract<7:0>(v8550))
  t601 = (0xf * extract<7:0>(v8550))
  t602 = (0x10 * extract<7:0>(v8550))
  t603 = (0x11 * extract<7:0>(v8550))
  t604 = (0x12 * extract<7:0>(v8550))
  t605 = (0x13 * extract<7:0>(v8550))
  t606 = (0x14 * extract<7:0>(v8550))
  t607 = (0x15 * extract<7:0>(v8550))
  t608 = (0x16 * extract<7:0>(v8550))
  t609 = (0x17 * extract<7:0>(v8550))
  t610 = (0x18 * extract<7:0>(v8550))
  t611 = (0x19 * extract<7:0>(v8550))
  t612 = (0x1a * extract<7:0>(v8550))
  t613 = (0x1b * extract<7:0>(v8550))
  t614 = (0x1c * extract<7:0>(v8550))
  t615 = (0x1d * extract<7:0>(v8550))
  t616 = (0x1e * extract<7:0>(v8550))
  t617 = (0x1f * extract<7:0>(v8550))
  t618 = (0x20 * extract<7:0>(v8550))
  t619 = (0x21 * extract<7:0>(v8550))
  t620 = (0x22 * extract<7:0>(v8550))
  t621 = (0x23 * extract<7:0>(v8550))
  t622 = (0x24 * extract<7:0>(v8550))
  t623 = (0x25 * extract<7:0>(v8550))
  t624 = (0x26 * extract<7:0>(v8550))
  t625 = (0x27 * extract<7:0>(v8550))
  t626 = (0x28 * extract<7:0>(v8550))
  t627 = (0x29 * extract<7:0>(v8550))
  t628 = (0x2a * extract<7:0>(v8550))
  t629 = (0x2b * extract<7:0>(v8550))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ae468a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18068aabe: mov rbp, rsp
    rbp = v2791;

    // 0x18068aac8: mov r15, r12
    r15 = v2673;

    // 0x18068aacb: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18068aae7: mov r9, r11
    r9 = v2815;

    // 0x18068ab0a: mov rax, rsi
    rax = v2897;

    // 0x18068ab11: or r14, rax
    r14 = v2837;

    // 0x18068ab3c: or r14, r8
    r14 = v2962;

    // 0x18068ab3f: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2752;

    // 0x18068ab59: mov rsi, rax
    rsi = v2995;

    // 0x18068abcf: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18068abde: mov r12, rax
    r12 = v3138;

    // 0x18068abe1: mov r8, rax
    r8 = v3138;

    // 0x18068abe4: xor r12, r10
    r12 = t1;

    // 0x18068abe7: imul r12, r10
    r12 = t2;

    // 0x18068abeb: mov rcx, r12
    rcx = v3153;

    // 0x18068abee: shr rcx, 0x3c
    rcx = t3;

    // 0x18068abf2: mov rax, r12
    rax = v3153;

    // 0x18068abf5: shr rax, 0x20
    rax = t4;

    // 0x18068abf9: shr rax, cl
    rax = t5;

    // 0x18068abfc: xor rax, r12
    rax = t6;

    // 0x18068abff: mov rsi, rax
    rsi = v3182;

    // 0x18068ac0c: mov rax, r8
    rax = v3144;

    // 0x18068ac0f: xor rax, r13
    rax = t7;

    // 0x18068ac12: imul rax, r13
    rax = t8;

    // 0x18068ac16: mov rcx, rax
    rcx = v3202;

    // 0x18068ac19: shr rcx, 0x3c
    rcx = t9;

    // 0x18068ac1d: mov r12, rax
    r12 = v3202;

    // 0x18068ac20: shr r12, 0x20
    r12 = t10;

    // 0x18068ac24: shr r12, cl
    r12 = t11;

    // 0x18068ac27: imul rsi, r10
    rsi = t12;

    // 0x18068ac2b: xor r12, rax
    r12 = t13;

    // 0x18068ac2e: imul r12, r13
    r12 = t14;

    // 0x18068ac32: xor r12, rsi
    r12 = t15;

    // 0x18068ac43: mov r10, r8
    r10 = v3144;

    // 0x18068ac46: xor r10, rax
    r10 = t16;

    // 0x18068ac49: imul r10, rax
    r10 = t17;

    // 0x18068ac4d: mov rcx, r10
    rcx = v3275;

    // 0x18068ac50: shr rcx, 0x3c
    rcx = t18;

    // 0x18068ac54: mov r13, r10
    r13 = v3275;

    // 0x18068ac57: shr r13, 0x20
    r13 = t19;

    // 0x18068ac5b: shr r13, cl
    r13 = t20;

    // 0x18068ac68: xor rcx, r12
    rcx = t21;

    // 0x18068ac6b: xor r13, r10
    r13 = t22;

    // 0x18068ac6e: imul r13, rax
    r13 = t23;

    // 0x18068ac72: xor r13, rsi
    r13 = t24;

    // 0x18068ac83: xor r10, r13
    r10 = t25;

    // 0x18068ac86: or r10, rcx
    r10 = t26;

    // 0x18068ac93: mov r12, r8
    r12 = v3144;

    // 0x18068ac96: xor r12, rax
    r12 = t27;

    // 0x18068ac99: imul r12, rax
    r12 = t28;

    // 0x18068ac9d: mov rcx, r12
    rcx = v3369;

    // 0x18068aca0: shr rcx, 0x3c
    rcx = t29;

    // 0x18068aca4: mov r13, r12
    r13 = v3369;

    // 0x18068aca7: shr r13, 0x20
    r13 = t30;

    // 0x18068acab: shr r13, cl
    r13 = t31;

    // 0x18068acae: xor r13, r12
    r13 = t32;

    // 0x18068acb1: imul r13, rax
    r13 = t33;

    // 0x18068acb5: xor r13, rsi
    r13 = t34;

    // 0x18068acc2: xor rax, r13
    rax = t35;

    // 0x18068acc5: or rax, r10
    rax = t36;

    // 0x18068accd: sete sil
    rsi = t37;

    // 0x18068acd1: and esi, edx
    rsi = t38;

    // 0x18068ace7: mov r13, rcx
    r13 = v3457;

    // 0x18068acfe: mov r10, rcx
    r10 = v3480;

    // 0x18068ad0f: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x18068ad19: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x18068ad24: mov rax, qword ptr [r15 + 0x78]
    rax = v2048;

    // 0x18068ad2f: mov rax, qword ptr [r15 + 0x80]
    rax = v2049;

    // 0x18068ad3d: mov rax, qword ptr [r15 + 0xa0]
    rax = v2055;

    // 0x18068ad4b: mov rax, qword ptr [r15 + 0xb8]
    rax = v2054;

    // 0x18068ad59: mov r8, qword ptr [r15 + 0xc0]
    r8 = v2398;

    // 0x18068ad67: mov rax, qword ptr [r15 + 0xf0]
    rax = v2247;

    // 0x18068ad83: mov rax, qword ptr [r15 + 0x120]
    rax = v2058;

    // 0x18068ad91: mov rax, qword ptr [r15 + 0x138]
    rax = v2053;

    // 0x18068ad9f: mov rcx, qword ptr [r15 + 0x178]
    rcx = v2057;

    // 0x18068adf0: add rax, r13
    rax = v3465;

    // 0x18068ae04: imul rcx, rsi
    rcx = t39;

    // 0x18068ae0f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2815;

    // 0x18068ae30: or rcx, rax
    rcx = v3779;

    // 0x18068ae59: or rcx, rax
    rcx = v3858;

    // 0x18068ae6a: mov r12, r15
    r12 = v3881;

    // 0x18068ae70: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3073;

    // 0x18068ae78: mov r13, qword ptr [rbp - 0x98]
    r13 = v2976;

    // 0x18068ae9b: mov r10, r9
    r10 = v3935;

    // 0x18068aea2: or rdx, r10
    rdx = v3874;

    // 0x18068aec0: or rdx, r10
    rdx = v3990;

    // 0x18068aec7: mov rax, r15
    rax = v3881;

    // 0x18068af0c: mov r8, r11
    r8 = v4098;

    // 0x18068af19: mov rdi, r11
    rdi = v4098;

    // 0x18068af32: mov r10, r9
    r10 = v4164;

    // 0x18068af56: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2995;

    // 0x18068af86: mov r10, r9
    r10 = v4204;

    // 0x18068b013: mov rbx, r15
    rbx = v3881;

    // 0x18068b06d: mov r9, r10
    r9 = v4286;

    // 0x18068b0ac: mov rbx, r11
    rbx = v4782;

    // 0x18068b0b9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2815;

    // 0x18068b0c0: mov rax, r10
    rax = v4794;

    // 0x18068b0c3: xor rax, rsi
    rax = v4792;

    // 0x18068b0ca: mov rcx, rax
    rcx = v4805;

    // 0x18068b0d1: mov rdi, rax
    rdi = v4805;

    // 0x18068b0de: mov r11, rdi
    r11 = v4834;

    // 0x18068b0eb: mov r8, r10
    r8 = v4794;

    // 0x18068b0ee: xor r8, rdi
    r8 = v4843;

    // 0x18068b0f5: mov rcx, r8
    rcx = v4854;

    // 0x18068b0fc: mov rax, r8
    rax = v4854;

    // 0x18068b11b: mov rdi, r10
    rdi = v4794;

    // 0x18068b11e: mov r12, r10
    r12 = v4794;

    // 0x18068b121: xor rdi, rsi
    rdi = v4898;

    // 0x18068b128: mov rcx, rdi
    rcx = v4911;

    // 0x18068b12f: mov r10, rdi
    r10 = v4911;

    // 0x18068b15a: mov rdi, r12
    rdi = v4902;

    // 0x18068b15d: xor rdi, rsi
    rdi = v4967;

    // 0x18068b164: mov rcx, rdi
    rcx = v4978;

    // 0x18068b16b: mov r10, rdi
    r10 = v4978;

    // 0x18068b1c1: mov r10, r12
    r10 = v4902;

    // 0x18068b1c4: xor r10, r8
    r10 = v5093;

    // 0x18068b1cb: mov rcx, r10
    rcx = v5104;

    // 0x18068b1d2: mov rbx, r10
    rbx = v5104;

    // 0x18068b212: mov r8, r13
    r8 = v3899;

    // 0x18068b226: mov r11, qword ptr [rbp - 0x40]
    r11 = v3144;

    // 0x18068b22a: mov rdi, r11
    rdi = v5205;

    // 0x18068b22d: xor rdi, rax
    rdi = t40;

    // 0x18068b230: imul rdi, rax
    rdi = t41;

    // 0x18068b234: mov rcx, rdi
    rcx = v5216;

    // 0x18068b237: shr rcx, 0x3c
    rcx = t42;

    // 0x18068b23b: mov r10, rdi
    r10 = v5216;

    // 0x18068b23e: shr r10, 0x20
    r10 = t43;

    // 0x18068b242: shr r10, cl
    r10 = t44;

    // 0x18068b245: xor r10, rdi
    r10 = t45;

    // 0x18068b248: imul r10, rax
    r10 = t46;

    // 0x18068b24c: xor r10, qword ptr [rbp - 0x20]
    r10 = t47;

    // 0x18068b25d: mov rdx, r13
    rdx = v3899;

    // 0x18068b274: sub rax, rsi
    rax = v5298;

    // 0x18068b277: imul rax, rcx
    rax = v5300;

    // 0x18068b27b: add rax, rsi
    rax = v5308;

    // 0x18068b27e: mov rcx, r10
    rcx = v5256;

    // 0x18068b281: sub rcx, rax
    rcx = t48;

    // 0x18068b28e: add r8, rcx
    r8 = t49;

    // 0x18068b291: imul r8, qword ptr [rbp - 0xb0]
    r8 = t50;

    // 0x18068b299: add r8, rax
    r8 = t51;

    // 0x18068b2a6: mov rax, r11
    rax = v5205;

    // 0x18068b2a9: xor rax, rdi
    rax = t52;

    // 0x18068b2ac: imul rax, rdi
    rax = t53;

    // 0x18068b2b0: mov rcx, rax
    rcx = v5363;

    // 0x18068b2b3: shr rcx, 0x3c
    rcx = t54;

    // 0x18068b2b7: mov rsi, rax
    rsi = v5363;

    // 0x18068b2ba: shr rsi, 0x20
    rsi = t55;

    // 0x18068b2be: shr rsi, cl
    rsi = t56;

    // 0x18068b2c1: xor rsi, rax
    rsi = t57;

    // 0x18068b2ce: mov rbx, r11
    rbx = v5205;

    // 0x18068b2d1: xor rbx, r10
    rbx = t58;

    // 0x18068b2d4: imul rbx, r10
    rbx = t59;

    // 0x18068b2d8: mov rcx, rbx
    rcx = v5410;

    // 0x18068b2db: shr rcx, 0x3c
    rcx = t60;

    // 0x18068b2df: mov rax, rbx
    rax = v5410;

    // 0x18068b2e2: shr rax, 0x20
    rax = t61;

    // 0x18068b2e6: shr rax, cl
    rax = t62;

    // 0x18068b2e9: imul rsi, rdi
    rsi = t63;

    // 0x18068b2ed: xor rax, rbx
    rax = t64;

    // 0x18068b2f0: imul rax, r10
    rax = t65;

    // 0x18068b2f6: mov r12, qword ptr [rbp - 0x58]
    r12 = v3027;

    // 0x18068b2fd: mov r13, r8
    r13 = v5344;

    // 0x18068b300: neg r13
    r13 = t66;

    // 0x18068b30d: sub rdx, r8
    rdx = t67;

    // 0x18068b31a: imul rdx, rcx
    rdx = v5477;

    // 0x18068b322: xor rsi, rax
    rsi = t68;

    // 0x18068b340: mov rdx, r11
    rdx = v5205;

    // 0x18068b343: mov rdi, r11
    rdi = v5205;

    // 0x18068b346: xor rdi, rsi
    rdi = t69;

    // 0x18068b349: imul rdi, rsi
    rdi = t70;

    // 0x18068b34d: mov rcx, rdi
    rcx = v5547;

    // 0x18068b350: shr rcx, 0x3c
    rcx = t71;

    // 0x18068b354: mov r10, rdi
    r10 = v5547;

    // 0x18068b357: shr r10, 0x20
    r10 = t72;

    // 0x18068b35b: shr r10, cl
    r10 = t73;

    // 0x18068b35e: xor r10, rdi
    r10 = t74;

    // 0x18068b361: imul r10, rsi
    r10 = t75;

    // 0x18068b365: xor r10, rax
    r10 = t76;

    // 0x18068b382: sete r9b
    r9 = t77;

    // 0x18068b394: mov rdi, r11
    rdi = v5205;

    // 0x18068b397: xor rdi, rsi
    rdi = t78;

    // 0x18068b39a: imul rdi, rsi
    rdi = t79;

    // 0x18068b39e: mov rcx, rdi
    rcx = v5627;

    // 0x18068b3a1: shr rcx, 0x3c
    rcx = t80;

    // 0x18068b3a5: mov r10, rdi
    r10 = v5627;

    // 0x18068b3a8: shr r10, 0x20
    r10 = t81;

    // 0x18068b3ac: shr r10, cl
    r10 = t82;

    // 0x18068b3af: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4004;

    // 0x18068b3b3: mov r11, qword ptr [rbp - 0x30]
    r11 = v4032;

    // 0x18068b3bc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4185;

    // 0x18068b3c3: mov r11, qword ptr [rbp - 0x80]
    r11 = v4206;

    // 0x18068b3d2: xor r10, rdi
    r10 = t83;

    // 0x18068b3d5: imul r10, rsi
    r10 = t84;

    // 0x18068b3d9: xor r10, rax
    r10 = t85;

    // 0x18068b3e9: sete bl
    rbx = t86;

    // 0x18068b3f9: xor rdx, rsi
    rdx = t87;

    // 0x18068b3fc: imul rdx, rsi
    rdx = t88;

    // 0x18068b400: mov rcx, rdx
    rcx = v5739;

    // 0x18068b403: shr rcx, 0x3c
    rcx = t89;

    // 0x18068b407: mov r10, rdx
    r10 = v5739;

    // 0x18068b40a: shr r10, 0x20
    r10 = t90;

    // 0x18068b40e: shr r10, cl
    r10 = t91;

    // 0x18068b418: mov r11, qword ptr [rbp - 0x28]
    r11 = v4271;

    // 0x18068b422: xor r10, rdx
    r10 = t92;

    // 0x18068b425: imul r10, rsi
    r10 = t93;

    // 0x18068b429: xor r10, rax
    r10 = t94;

    // 0x18068b433: mov rax, qword ptr [rbp - 0x88]
    rax = v4338;

    // 0x18068b43a: mov rax, qword ptr [rax + rcx]
    rax = v5679;

    // 0x18068b445: mov rax, qword ptr [rbp - 0x78]
    rax = v4403;

    // 0x18068b449: mov rax, qword ptr [rax + rcx]
    rax = v5679;

    // 0x18068b451: mov rax, qword ptr [rbp - 0x70]
    rax = v4468;

    // 0x18068b455: mov rax, qword ptr [rax + rcx]
    rax = v5679;

    // 0x18068b460: mov rax, qword ptr [rbp - 0x68]
    rax = v4535;

    // 0x18068b464: mov rax, qword ptr [rax + rcx]
    rax = v5679;

    // 0x18068b46f: mov rax, qword ptr [rbp - 0x60]
    rax = v4607;

    // 0x18068b473: mov rax, qword ptr [rax + rcx]
    rax = v5679;

    // 0x18068b47b: mov rax, qword ptr [r15 + rcx]
    rax = v5679;

    // 0x18068b483: mov r11, qword ptr [r14 + rcx]
    r11 = v5679;

    // 0x18068b487: and r9b, byte ptr [rbp - 1]
    r9 = t95;

    // 0x18068b48b: and r9b, bl
    r9 = t96;

    // 0x18068b48e: movzx eax, r9b
    rax = t97;

    // 0x18068b492: and eax, r12d
    rax = t98;

    // 0x18068b499: mov r15, r13
    r15 = v5467;

    // 0x18068b49c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5498;

    // 0x18068b4a0: sub r15, rcx
    r15 = t99;

    // 0x18068b4ad: add rsi, r10
    rsi = t100;

    // 0x18068b4b0: add rsi, r15
    rsi = t101;

    // 0x18068b4b3: imul rsi, rax
    rsi = t102;

    // 0x18068b4b7: add rcx, rsi
    rcx = t103;

    // 0x18068b4be: sub r13, rcx
    r13 = t104;

    // 0x18068b4cb: mov r14, r11
    r14 = v5891;

    // 0x18068b4d5: mov rcx, r14
    rcx = v6002;

    // 0x18068b4dc: mov rdx, r14
    rdx = v6002;

    // 0x18068b4f0: add r10, r13
    r10 = t105;

    // 0x18068b504: mov r12, r11
    r12 = v5891;

    // 0x18068b50e: mov rcx, r12
    rcx = v6063;

    // 0x18068b515: mov rax, r12
    rax = v6063;

    // 0x18068b526: mov r9, qword ptr [rbp - 0x98]
    r9 = v2976;

    // 0x18068b539: mov rbx, r9
    rbx = v6103;

    // 0x18068b53c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2995;

    // 0x18068b561: sete dil
    rdi = t106;

    // 0x18068b573: mov r14, r11
    r14 = v5891;

    // 0x18068b57d: mov rcx, r14
    rcx = v6182;

    // 0x18068b584: mov r13, r14
    r13 = v6182;

    // 0x18068b5aa: mov r12, rdx
    r12 = v6246;

    // 0x18068b5bb: mov r13, r11
    r13 = v5891;

    // 0x18068b5c5: mov rcx, r13
    rcx = v6272;

    // 0x18068b5cc: mov r14, r13
    r14 = v6272;

    // 0x18068b5d3: shr r14, cl
    r14 = v6287;

    // 0x18068b5dd: mov edx, edi
    rdx = t107;

    // 0x18068b5df: and dl, r12b
    rdx = t108;

    // 0x18068b5e2: and dl, r9b
    rdx = t108;

    // 0x18068b606: mov rdi, r11
    rdi = v5891;

    // 0x18068b610: mov rcx, rdi
    rcx = v6366;

    // 0x18068b617: mov r9, rdi
    r9 = v6366;

    // 0x18068b621: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5034;

    // 0x18068b62f: mov rcx, qword ptr [rcx + r12]
    rcx = v5679;

    // 0x18068b645: add r15, r9
    r15 = t109;

    // 0x18068b648: sub r15, rsi
    r15 = t110;

    // 0x18068b64b: sub r15, r10
    r15 = v6449;

    // 0x18068b658: add rax, r15
    rax = t111;

    // 0x18068b65b: add r8, qword ptr [rbp - 0xc8]
    r8 = t112;

    // 0x18068b662: add r8, qword ptr [rbp - 0x10]
    r8 = t113;

    // 0x18068b666: add r8, r10
    r8 = v6483;

    // 0x18068b673: add rcx, r8
    rcx = t114;

    // 0x18068b680: mov r9, rdx
    r9 = v6511;

    // 0x18068b683: add rcx, rax
    rcx = v6501;

    // 0x18068b686: mov rsi, rcx
    rsi = v6524;

    // 0x18068b690: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2815;

    // 0x18068b697: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3144;

    // 0x18068b69b: sub rdx, r15
    rdx = v6547;

    // 0x18068b6aa: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5912;

    // 0x18068b6ae: or rcx, rax
    rcx = v6575;

    // 0x18068b6b1: imul rdx, rcx
    rdx = t115;

    // 0x18068b6b5: mov rdi, r9
    rdi = v6522;

    // 0x18068b6b8: mov r10, r9
    r10 = v6522;

    // 0x18068b6bf: mov r9, qword ptr [rbp - 0x30]
    r9 = v6131;

    // 0x18068b6c3: or rdi, r9
    rdi = v6603;

    // 0x18068b6c6: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5835;

    // 0x18068b6cd: sub r14, r15
    r14 = v6612;

    // 0x18068b6d0: sub r14, rdx
    r14 = t116;

    // 0x18068b6d3: add rdx, r15
    rdx = v6584;

    // 0x18068b6da: add r14, rdx
    r14 = v6630;

    // 0x18068b6dd: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2813;

    // 0x18068b6ed: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3538;

    // 0x18068b6f4: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3564;

    // 0x18068b6fb: sub rdx, rsi
    rdx = t117;

    // 0x18068b6fe: or rcx, r9
    rcx = v6577;

    // 0x18068b701: or rcx, r10
    rcx = v6686;

    // 0x18068b704: imul rdx, rcx
    rdx = t118;

    // 0x18068b708: add rdx, rsi
    rdx = t119;

    // 0x18068b71d: mov r8, rbx
    r8 = v6120;

    // 0x18068b720: mov r9, qword ptr [rbp - 0x148]
    r9 = v3551;

    // 0x18068b727: sub r9, rdx
    r9 = t120;

    // 0x18068b734: add rsi, r9
    rsi = t121;

    // 0x18068b737: imul rsi, rcx
    rsi = t122;

    // 0x18068b748: add rcx, rsi
    rcx = t123;

    // 0x18068b753: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3577;

    // 0x18068b75a: sub r11, rcx
    r11 = t124;

    // 0x18068b761: add r11, rcx
    r11 = v6787;

    // 0x18068b76c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3590;

    // 0x18068b785: add rdx, rcx
    rdx = v6820;

    // 0x18068b790: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3603;

    // 0x18068b797: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5805;

    // 0x18068b79e: sub rdx, rcx
    rdx = t125;

    // 0x18068b7a5: add rdx, rcx
    rdx = v6851;

    // 0x18068b7b0: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3616;

    // 0x18068b7b7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5865;

    // 0x18068b7c2: add rdx, rcx
    rdx = v6886;

    // 0x18068b7cd: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3629;

    // 0x18068b7d4: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5850;

    // 0x18068b7db: sub r14, rcx
    r14 = t126;

    // 0x18068b7e2: add r14, rcx
    r14 = v6921;

    // 0x18068b7e5: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3642;

    // 0x18068b7ec: mov r10, qword ptr [rbp - 0x68]
    r10 = v5878;

    // 0x18068b7f0: sub r10, rcx
    r10 = t127;

    // 0x18068b7f7: mov r11, rdi
    r11 = v6605;

    // 0x18068b7fa: add r10, rcx
    r10 = v6945;

    // 0x18068b7fd: mov cl, byte ptr [rbp - 3]
    rcx = t128;

    // 0x18068b800: and cl, byte ptr [rbp - 4]
    rcx = t129;

    // 0x18068b803: and cl, byte ptr [rbp - 1]
    rcx = t130;

    // 0x18068b806: movzx ecx, cl
    rcx = t131;

    // 0x18068b809: mov r9, qword ptr [rbp - 0x58]
    r9 = v3027;

    // 0x18068b80d: and ecx, r9d
    rcx = t132;

    // 0x18068b814: or rax, rcx
    rax = v6994;

    // 0x18068b817: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3739;

    // 0x18068b82e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2995;

    // 0x18068b83c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6246;

    // 0x18068b844: mov rdi, r8
    rdi = v6732;

    // 0x18068b854: add rcx, qword ptr [rbp - 0x188]
    rcx = v7085;

    // 0x18068b86c: sub rcx, rax
    rcx = v7087;

    // 0x18068b86f: sbb rdx, rsi
    rdx = v7099;

    // 0x18068b87a: add rax, qword ptr [rbp - 0x50]
    rax = v4056;

    // 0x18068b88a: add rax, rcx
    rax = v7127;

    // 0x18068b88d: mov rcx, rsi
    rcx = v7139;

    // 0x18068b8c1: add r10, r15
    r10 = v6545;

    // 0x18068b8c4: mov rax, qword ptr [rbp - 0x198]
    rax = v3655;

    // 0x18068b8cb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5820;

    // 0x18068b8cf: sub rcx, rax
    rcx = t133;

    // 0x18068b8d6: add rcx, rax
    rcx = v7238;

    // 0x18068b8e7: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3681;

    // 0x18068b8ee: mov rbx, r14
    rbx = v7275;

    // 0x18068b8fb: or rbx, r12
    rbx = v7286;

    // 0x18068b8fe: mov r11, r14
    r11 = v7275;

    // 0x18068b904: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v3668;

    // 0x18068b90b: mov r13, r15
    r13 = v7305;

    // 0x18068b91d: mov r8, r9
    r8 = v6991;

    // 0x18068b923: or r8, rax
    r8 = v7337;

    // 0x18068b926: or r8, qword ptr [rbp - 0xb0]
    r8 = t134;

    // 0x18068b92d: mov rdi, r8
    rdi = v7351;

    // 0x18068b930: imul rdi, r13
    rdi = t135;

    // 0x18068b934: imul r8, r11
    r8 = t136;

    // 0x18068b93c: add r8, rbx
    r8 = t137;

    // 0x18068b93f: mov r9, rdi
    r9 = v7360;

    // 0x18068b942: adc r9, r15
    r9 = t138;

    // 0x18068b95d: mov rax, r14
    rax = v7275;

    // 0x18068b963: add rdx, rsi
    rdx = v7399;

    // 0x18068b96a: add rcx, rdx
    rcx = v7412;

    // 0x18068b973: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7364;

    // 0x18068b977: sub rax, rsi
    rax = t139;

    // 0x18068b97a: sbb rcx, rdi
    rcx = t140;

    // 0x18068b97d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6994;

    // 0x18068b981: imul rcx, rdx
    rcx = t141;

    // 0x18068b985: imul rax, rdx
    rax = t142;

    // 0x18068b989: add r8, rax
    r8 = t143;

    // 0x18068b98c: adc r9, rcx
    r9 = t144;

    // 0x18068b98f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2813;

    // 0x18068b99d: sub r11, rsi
    r11 = t145;

    // 0x18068b9a0: sbb r13, rdi
    r13 = t146;

    // 0x18068b9a3: sub r11, rax
    r11 = t147;

    // 0x18068b9a6: sbb r13, rcx
    r13 = t148;

    // 0x18068b9a9: mov rax, qword ptr [rbp - 0x18]
    rax = v7067;

    // 0x18068b9b5: add r11, r8
    r11 = v7476;

    // 0x18068b9b8: adc r13, r9
    r13 = t149;

    // 0x18068b9bb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7254;

    // 0x18068b9d4: mov r13, rdx
    r13 = v7492;

    // 0x18068b9d7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3698;

    // 0x18068b9eb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3437;

    // 0x18068b9f2: imul rcx, r11
    rcx = t150;

    // 0x18068b9f6: or rcx, r12
    rcx = t151;

    // 0x18068ba03: sub rax, rcx
    rax = t152;

    // 0x18068ba06: mov r15, qword ptr [rbp - 0x38]
    r15 = v5912;

    // 0x18068ba0a: imul rax, r15
    rax = t153;

    // 0x18068ba0e: add rax, rcx
    rax = t154;

    // 0x18068ba11: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6399;

    // 0x18068ba15: sub rcx, rax
    rcx = t155;

    // 0x18068ba18: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6961;

    // 0x18068ba20: add rcx, rax
    rcx = v7640;

    // 0x18068ba45: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3758;

    // 0x18068ba4c: sub rcx, rdx
    rcx = t156;

    // 0x18068ba4f: imul rcx, r15
    rcx = t157;

    // 0x18068ba53: sub rax, rdx
    rax = t158;

    // 0x18068ba56: add rdx, rcx
    rdx = t159;

    // 0x18068ba59: sub rax, rcx
    rax = t160;

    // 0x18068ba66: add rcx, rax
    rcx = t161;

    // 0x18068ba6d: add rcx, rdx
    rcx = v7716;

    // 0x18068ba88: mov rbx, qword ptr [rbp - 0x120]
    rbx = v5165;

    // 0x18068ba93: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v3525;

    // 0x18068ba9a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3512;

    // 0x18068baa5: add rax, rdx
    rax = v7785;

    // 0x18068bac0: mov r14, qword ptr [rbp - 0x110]
    r14 = v5285;

    // 0x18068bac7: imul rsi, r14
    rsi = v7807;

    // 0x18068baeb: add r9, qword ptr [rbp - 0x118]
    r9 = t162;

    // 0x18068baf2: imul r9, r11
    r9 = t163;

    // 0x18068baf6: add r9, rsi
    r9 = t164;

    // 0x18068baf9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5785;

    // 0x18068bb00: sub rsi, r9
    rsi = t165;

    // 0x18068bb03: add rdi, rsi
    rdi = t166;

    // 0x18068bb06: add r12, r9
    r12 = t167;

    // 0x18068bb09: sub rdx, r9
    rdx = t168;

    // 0x18068bb0c: imul rdi, r15
    rdi = t169;

    // 0x18068bb10: add r12, rdi
    r12 = t170;

    // 0x18068bb13: sub rdx, rdi
    rdx = t171;

    // 0x18068bb16: lea rsi, [rdx + rcx]
    rsi = t172;

    // 0x18068bb1f: add r12, rsi
    r12 = v7915;

    // 0x18068bb22: sub rdx, rsi
    rdx = v7923;

    // 0x18068bb33: add rsi, rdx
    rsi = t173;

    // 0x18068bb3b: add rsi, r12
    rsi = v7937;

    // 0x18068bb86: add rcx, rdx
    rcx = v8044;

    // 0x18068bb89: imul rcx, r14
    rcx = v8046;

    // 0x18068bb9d: imul rsi, r11
    rsi = t174;

    // 0x18068bba1: sub rdx, rsi
    rdx = t175;

    // 0x18068bbae: add rdi, rdx
    rdi = t176;

    // 0x18068bbb1: imul rdi, qword ptr [rbp - 0x108]
    rdi = v8090;

    // 0x18068bbb9: sub rdx, rdi
    rdx = t177;

    // 0x18068bbc6: add r8, rdx
    r8 = t178;

    // 0x18068bbc9: imul r8, r15
    r8 = t179;

    // 0x18068bbcd: sub rdx, r8
    rdx = t180;

    // 0x18068bbda: add r9, rdx
    r9 = t181;

    // 0x18068bbe2: add rax, r10
    rax = v7781;

    // 0x18068bbe8: add rax, rsi
    rax = t182;

    // 0x18068bbeb: add rax, rdi
    rax = t183;

    // 0x18068bbee: add rax, r8
    rax = t184;

    // 0x18068bbf1: add rax, r9
    rax = v8178;

    // 0x18068bbfe: add rcx, rax
    rcx = t185;

    // 0x18068bc01: add rcx, qword ptr [rbp - 0x88]
    rcx = t186;

    // 0x18068bc08: mov r12, r13
    r12 = v7598;

    // 0x18068bc12: pop rbp
    rbp = v2057;

    // 0x18040bf18: mov rsp, r12
    rsp = v8212;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6642;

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
    rcx = v6704;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6768;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6801;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6867;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6902;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6937;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6963;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7230;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7563;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t187;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8256;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8254;

    // 0x180185aad: mov rdx, rcx
    rdx = v8254;

    // 0x180185ab0: imul rdx, rax
    rdx = t188;

    // 0x180185ab4: mov r15, rdx
    r15 = v8407;

    // 0x180185ab7: shr r15, 0x20
    r15 = t189;

    // 0x180185abb: mov rcx, rdx
    rcx = v8407;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t190;

    // 0x180185ac2: shr r15, cl
    r15 = t191;

    // 0x180185ac5: xor r15, rdx
    r15 = t192;

    // 0x180185ac8: imul r15, rax
    r15 = t193;

    // 0x180185acc: xor r15, rbx
    r15 = t194;

    // 0x180185ad9: imul rax, r15
    rax = t195;

    // 0x180185ae4: neg rax
    rax = t196;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t197;

    // 0x180185b00: neg rax
    rax = t198;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t199;

    // 0x180185b1c: neg rax
    rax = t200;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t201;

    // 0x180185b38: neg rax
    rax = t202;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t203;

    // 0x180185b57: xor r8, rbx
    r8 = t204;

    // 0x180185b5a: xor r8, rax
    r8 = t205;

    // 0x180185b67: imul rax, r15
    rax = t206;

    // 0x180185b72: sub r9, rax
    r9 = t207;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee7f = t215;
    *(uint8_t*)0x7fff001fee7e = t216;
    *(uint8_t*)0x7fff001fee7d = t217;
    *(uint8_t*)0x7fff001fee7c = t218;
    *(uint8_t*)0x7fff001fee7b = t219;
    *(uint8_t*)0x7fff001fee7a = t220;
    *(uint8_t*)0x7fff001fee79 = t221;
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
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001feebf = t229;
    *(uint8_t*)0x7fff001feebe = t230;
    *(uint8_t*)0x7fff001feebd = t231;
    *(uint8_t*)0x7fff001feebc = t232;
    *(uint8_t*)0x7fff001feebb = t233;
    *(uint8_t*)0x7fff001feeba = t234;
    *(uint8_t*)0x7fff001feeb9 = t235;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t236;
    *(uint8_t*)0x7fff001feec6 = t237;
    *(uint8_t*)0x7fff001feec5 = t238;
    *(uint8_t*)0x7fff001feec4 = t239;
    *(uint8_t*)0x7fff001feec3 = t240;
    *(uint8_t*)0x7fff001feec2 = t241;
    *(uint8_t*)0x7fff001feec1 = t242;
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
    *(uint8_t*)0x7fff001feee7 = t243;
    *(uint8_t*)0x7fff001feee6 = t244;
    *(uint8_t*)0x7fff001feee5 = t245;
    *(uint8_t*)0x7fff001feee4 = t246;
    *(uint8_t*)0x7fff001feee3 = t247;
    *(uint8_t*)0x7fff001feee2 = t248;
    *(uint8_t*)0x7fff001feee1 = t249;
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
    *(uint8_t*)0x7fff001feeff = t250;
    *(uint8_t*)0x7fff001feefe = t251;
    *(uint8_t*)0x7fff001feefd = t252;
    *(uint8_t*)0x7fff001feefc = t253;
    *(uint8_t*)0x7fff001feefb = t254;
    *(uint8_t*)0x7fff001feefa = t255;
    *(uint8_t*)0x7fff001feef9 = t256;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t257;
    *(uint8_t*)0x7fff001fef0e = t258;
    *(uint8_t*)0x7fff001fef0d = t259;
    *(uint8_t*)0x7fff001fef0c = t260;
    *(uint8_t*)0x7fff001fef0b = t261;
    *(uint8_t*)0x7fff001fef0a = t262;
    *(uint8_t*)0x7fff001fef09 = t263;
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
    *(uint8_t*)0x7fff001fef37 = t264;
    *(uint8_t*)0x7fff001fef36 = t265;
    *(uint8_t*)0x7fff001fef35 = t266;
    *(uint8_t*)0x7fff001fef34 = t267;
    *(uint8_t*)0x7fff001fef33 = t268;
    *(uint8_t*)0x7fff001fef32 = t269;
    *(uint8_t*)0x7fff001fef31 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef7f = t278;
    *(uint8_t*)0x7fff001fef7e = t279;
    *(uint8_t*)0x7fff001fef7d = t280;
    *(uint8_t*)0x7fff001fef7c = t281;
    *(uint8_t*)0x7fff001fef7b = t282;
    *(uint8_t*)0x7fff001fef7a = t283;
    *(uint8_t*)0x7fff001fef79 = t284;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t285;
    *(uint8_t*)0x7fff001fefbe = t286;
    *(uint8_t*)0x7fff001fefbd = t287;
    *(uint8_t*)0x7fff001fefbc = t288;
    *(uint8_t*)0x7fff001fefbb = t289;
    *(uint8_t*)0x7fff001fefba = t290;
    *(uint8_t*)0x7fff001fefb9 = t291;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390d4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ae469b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ae46a6: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x72891643175d374eda362e52e3ba29e7;

    // 0x180ae46bc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x18068aabd: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18068aadd: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18068aaea: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2815;

    // 0x18068aafa: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18068aaff: cmp r14d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068ab1b: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068ab53: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf4a4f4d335a4503e;

    // 0x18068ab5c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2995;

    // 0x18068ab6f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfa064300830c654;

    // 0x18068ab75: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3027;

    // 0x18068ab83: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfa064300830c653;

    // 0x18068ab89: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x18068ab9c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3073;

    // 0x18068abae: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x99;
    *(uint8_t*)0x7fff001fed9e = 0xfc;
    *(uint8_t*)0x7fff001fed9d = 0x7d;
    *(uint8_t*)0x7fff001fed9c = 0xc7;
    *(uint8_t*)0x7fff001fed9b = 0x35;
    *(uint8_t*)0x7fff001fed9a = 0x9b;
    *(uint8_t*)0x7fff001fed99 = 0x34;
    *(uint64_t*)0x7fff001fed98 = v2976;

    // 0x18068abc4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3f7660f689ea5152;

    // 0x18068abcc: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x18068ac3f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t292;
    *(uint8_t*)0x7fff001fedf6 = t293;
    *(uint8_t*)0x7fff001fedf5 = t294;
    *(uint8_t*)0x7fff001fedf4 = t295;
    *(uint8_t*)0x7fff001fedf3 = t296;
    *(uint8_t*)0x7fff001fedf2 = t297;
    *(uint8_t*)0x7fff001fedf1 = t298;
    *(uint64_t*)0x7fff001fedf0 = v3144;

    // 0x18068ac75: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t299;
    *(uint8_t*)0x7fff001fee16 = t300;
    *(uint8_t*)0x7fff001fee15 = t301;
    *(uint8_t*)0x7fff001fee14 = t302;
    *(uint8_t*)0x7fff001fee13 = t303;
    *(uint8_t*)0x7fff001fee12 = t304;
    *(uint8_t*)0x7fff001fee11 = t305;
    *(uint64_t*)0x7fff001fee10 = v3231;

    // 0x18068acd1: and esi, edx
    *(bytes<0>*)<sym> = t306;

    // 0x18068acd3: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t307;
    *(uint8_t*)0x7fff001fed86 = t308;
    *(uint8_t*)0x7fff001fed85 = t309;
    *(uint8_t*)0x7fff001fed84 = t310;
    *(uint8_t*)0x7fff001fed83 = t311;
    *(uint8_t*)0x7fff001fed82 = t312;
    *(uint8_t*)0x7fff001fed81 = t313;
    *(uint64_t*)0x7fff001fed80 = v3437;

    // 0x18068acea: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3457;

    // 0x18068ad01: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3480;

    // 0x18068ad08: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2813;

    // 0x18068ad12: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xa1;
    *(uint8_t*)0x7fff001fed6e = 0x61;
    *(uint8_t*)0x7fff001fed6d = 0x19;
    *(uint8_t*)0x7fff001fed6c = 0x94;
    *(uint8_t*)0x7fff001fed6b = 0xf6;
    *(uint8_t*)0x7fff001fed6a = 0x9e;
    *(uint8_t*)0x7fff001fed69 = 0x79;
    *(uint64_t*)0x7fff001fed68 = v3512;

    // 0x18068ad1d: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v3525;

    // 0x18068ad28: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t314;
    *(uint8_t*)0x7fff001fecf6 = t315;
    *(uint8_t*)0x7fff001fecf5 = t316;
    *(uint8_t*)0x7fff001fecf4 = t317;
    *(uint8_t*)0x7fff001fecf3 = t318;
    *(uint8_t*)0x7fff001fecf2 = t319;
    *(uint8_t*)0x7fff001fecf1 = t320;
    *(uint64_t*)0x7fff001fecf0 = v3538;

    // 0x18068ad36: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t321;
    *(uint8_t*)0x7fff001fecee = t322;
    *(uint8_t*)0x7fff001feced = t323;
    *(uint8_t*)0x7fff001fecec = t324;
    *(uint8_t*)0x7fff001feceb = t325;
    *(uint8_t*)0x7fff001fecea = t326;
    *(uint8_t*)0x7fff001fece9 = t327;
    *(uint64_t*)0x7fff001fece8 = v3551;

    // 0x18068ad44: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t328;
    *(uint8_t*)0x7fff001fecfe = t329;
    *(uint8_t*)0x7fff001fecfd = t330;
    *(uint8_t*)0x7fff001fecfc = t331;
    *(uint8_t*)0x7fff001fecfb = t332;
    *(uint8_t*)0x7fff001fecfa = t333;
    *(uint8_t*)0x7fff001fecf9 = t334;
    *(uint64_t*)0x7fff001fecf8 = v3564;

    // 0x18068ad52: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t335;
    *(uint8_t*)0x7fff001fece6 = t336;
    *(uint8_t*)0x7fff001fece5 = t337;
    *(uint8_t*)0x7fff001fece4 = t338;
    *(uint8_t*)0x7fff001fece3 = t339;
    *(uint8_t*)0x7fff001fece2 = t340;
    *(uint8_t*)0x7fff001fece1 = t341;
    *(uint64_t*)0x7fff001fece0 = v3577;

    // 0x18068ad60: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v3590;

    // 0x18068ad6e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t342;
    *(uint8_t*)0x7fff001fecd6 = t343;
    *(uint8_t*)0x7fff001fecd5 = t344;
    *(uint8_t*)0x7fff001fecd4 = t345;
    *(uint8_t*)0x7fff001fecd3 = t346;
    *(uint8_t*)0x7fff001fecd2 = t347;
    *(uint8_t*)0x7fff001fecd1 = t348;
    *(uint64_t*)0x7fff001fecd0 = v3603;

    // 0x18068ad7c: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3616;

    // 0x18068ad8a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t349;
    *(uint8_t*)0x7fff001fecce = t350;
    *(uint8_t*)0x7fff001feccd = t351;
    *(uint8_t*)0x7fff001feccc = t352;
    *(uint8_t*)0x7fff001feccb = t353;
    *(uint8_t*)0x7fff001fecca = t354;
    *(uint8_t*)0x7fff001fecc9 = t355;
    *(uint64_t*)0x7fff001fecc8 = v3629;

    // 0x18068ad98: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t356;
    *(uint8_t*)0x7fff001fecc6 = t357;
    *(uint8_t*)0x7fff001fecc5 = t358;
    *(uint8_t*)0x7fff001fecc4 = t359;
    *(uint8_t*)0x7fff001fecc3 = t360;
    *(uint8_t*)0x7fff001fecc2 = t361;
    *(uint8_t*)0x7fff001fecc1 = t362;
    *(uint64_t*)0x7fff001fecc0 = v3642;

    // 0x18068ada6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t363;
    *(uint8_t*)0x7fff001fec9e = t364;
    *(uint8_t*)0x7fff001fec9d = t365;
    *(uint8_t*)0x7fff001fec9c = t366;
    *(uint8_t*)0x7fff001fec9b = t367;
    *(uint8_t*)0x7fff001fec9a = t368;
    *(uint8_t*)0x7fff001fec99 = t369;
    *(uint64_t*)0x7fff001fec98 = v3655;

    // 0x18068adb4: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3668;

    // 0x18068adc2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3681;

    // 0x18068adde: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x2e;
    *(uint8_t*)0x7fff001fed74 = 0x52;
    *(uint8_t*)0x7fff001fed73 = 0xe3;
    *(uint8_t*)0x7fff001fed72 = 0xba;
    *(uint8_t*)0x7fff001fed71 = 0x29;
    *(uint64_t*)0x7fff001fed70 = v3698;

    // 0x18068adec: mov dword ptr [rdi + r14], edx
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x4;
    *(uint8_t*)0x10 = 0x0;
    *(uint32_t*)0x10 = 0x400;

    // 0x18068adf3: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3720;

    // 0x18068adfd: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3739;

    // 0x18068ae08: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t370;
    *(uint8_t*)0x7fff001fec86 = t371;
    *(uint8_t*)0x7fff001fec85 = t372;
    *(uint8_t*)0x7fff001fec84 = t373;
    *(uint8_t*)0x7fff001fec83 = t374;
    *(uint8_t*)0x7fff001fec82 = t375;
    *(uint8_t*)0x7fff001fec81 = t376;
    *(uint64_t*)0x7fff001fec80 = v3758;

    // 0x18068ae21: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18068ae3b: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068ae92: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068aea8: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18068aec3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4004;

    // 0x18068aed1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4032;

    // 0x18068aee4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4056;

    // 0x18068aeec: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4075;

    // 0x18068af20: cmp r9, r8
    *(bytes<0>*)<sym> = 0x68;

    // 0x18068af4f: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4185;

    // 0x18068af61: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4206;

    // 0x18068af6c: cmp r10, r8
    *(bytes<0>*)<sym> = 0x70;

    // 0x18068af82: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4271;

    // 0x18068af93: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x88;

    // 0x18068afa9: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4338;

    // 0x18068afba: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x90;

    // 0x18068afd0: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4403;

    // 0x18068afde: cmp r9, r8
    *(bytes<0>*)<sym> = 0x98;

    // 0x18068aff4: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4468;

    // 0x18068b002: cmp rdx, r8
    *(bytes<0>*)<sym> = 0xa0;

    // 0x18068b01d: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4535;

    // 0x18068b02b: cmp rdx, r8
    *(bytes<0>*)<sym> = 0xa8;

    // 0x18068b035: mov dword ptr [r12 + rcx], r14d
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint32_t*)0x18 = 0x0;

    // 0x18068b047: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4607;

    // 0x18068b057: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1aee727000;

    // 0x18068b07c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1aee727000;

    // 0x18068b09c: cmp r11, r8
    *(bytes<0>*)<sym> = 0xc0;

    // 0x18068b190: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5034;

    // 0x18068b19a: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x5d;
    *(uint8_t*)0x7fff001fed06 = 0x98;
    *(uint8_t*)0x7fff001fed05 = 0x9f;
    *(uint8_t*)0x7fff001fed04 = 0x6c;
    *(uint8_t*)0x7fff001fed03 = 0x8;
    *(uint8_t*)0x7fff001fed02 = 0x84;
    *(uint8_t*)0x7fff001fed01 = 0xae;
    *(uint64_t*)0x7fff001fed00 = v5049;

    // 0x18068b1f0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6aed32bfd528dcac;

    // 0x18068b1fd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5165;

    // 0x18068b215: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3f7660f689ea5151;

    // 0x18068b218: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18068b250: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t377;
    *(uint8_t*)0x7fff001fed1e = t378;
    *(uint8_t*)0x7fff001fed1d = t379;
    *(uint8_t*)0x7fff001fed1c = t380;
    *(uint8_t*)0x7fff001fed1b = t381;
    *(uint8_t*)0x7fff001fed1a = t382;
    *(uint8_t*)0x7fff001fed19 = t383;
    *(uint64_t*)0x7fff001fed18 = v5256;

    // 0x18068b263: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5285;

    // 0x18068b313: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5485;

    // 0x18068b31e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
    *(uint64_t*)0x7fff001fee20 = v5498;

    // 0x18068b32f: cmp rsi, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x18068b332: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t392;
    *(uint8_t*)0x7fff001fee2f = t392;

    // 0x18068b372: cmp r10, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x18068b386: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t394;
    *(uint8_t*)0x7fff001fee2c = t394;

    // 0x18068b3b7: movups xmmword ptr [r11 + rcx], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x18068b3ce: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7fff001fed57 = 0x5c;
    *(uint8_t*)0x7fff001fed56 = 0xee;
    *(uint8_t*)0x7fff001fed55 = 0x44;
    *(uint8_t*)0x7fff001fed54 = 0x2b;
    *(uint8_t*)0x7fff001fed53 = 0xd;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5679;

    // 0x18068b3e6: cmp r10, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x18068b3ec: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t396;
    *(uint8_t*)0x7fff001fee2d = t396;

    // 0x18068b42c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t397;
    *(uint8_t*)0x7fff001feda6 = t398;
    *(uint8_t*)0x7fff001feda5 = t399;
    *(uint8_t*)0x7fff001feda4 = t400;
    *(uint8_t*)0x7fff001feda3 = t401;
    *(uint8_t*)0x7fff001feda2 = t402;
    *(uint8_t*)0x7fff001feda1 = t403;
    *(uint64_t*)0x7fff001feda0 = v5785;

    // 0x18068b43e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x5c;
    *(uint8_t*)0x7fff001fed46 = 0xee;
    *(uint8_t*)0x7fff001fed45 = 0x44;
    *(uint8_t*)0x7fff001fed44 = 0x2b;
    *(uint8_t*)0x7fff001fed43 = 0xd;
    *(uint8_t*)0x7fff001fed42 = 0xd7;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5805;

    // 0x18068b44d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5820;

    // 0x18068b459: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x5c;
    *(uint8_t*)0x7fff001fed4e = 0xee;
    *(uint8_t*)0x7fff001fed4d = 0x44;
    *(uint8_t*)0x7fff001fed4c = 0x2b;
    *(uint8_t*)0x7fff001fed4b = 0xd;
    *(uint8_t*)0x7fff001fed4a = 0xd7;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5835;

    // 0x18068b468: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x5c;
    *(uint8_t*)0x7fff001fed3e = 0xee;
    *(uint8_t*)0x7fff001fed3d = 0x44;
    *(uint8_t*)0x7fff001fed3c = 0x2b;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0xd7;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5850;

    // 0x18068b477: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x5c;
    *(uint8_t*)0x7fff001fedd6 = 0xee;
    *(uint8_t*)0x7fff001fedd5 = 0x44;
    *(uint8_t*)0x7fff001fedd4 = 0x2b;
    *(uint8_t*)0x7fff001fedd3 = 0xd;
    *(uint8_t*)0x7fff001fedd2 = 0xd7;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5865;

    // 0x18068b47f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x5c;
    *(uint8_t*)0x7fff001fedce = 0xee;
    *(uint8_t*)0x7fff001fedcd = 0x44;
    *(uint8_t*)0x7fff001fedcc = 0x2b;
    *(uint8_t*)0x7fff001fedcb = 0xd;
    *(uint8_t*)0x7fff001fedca = 0xd7;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5878;

    // 0x18068b48e: movzx eax, r9b
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x18068b492: and eax, r12d
    *(bytes<0>*)<sym> = t406;

    // 0x18068b495: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t407;
    *(uint8_t*)0x7fff001fedfe = t408;
    *(uint8_t*)0x7fff001fedfd = t409;
    *(uint8_t*)0x7fff001fedfc = t410;
    *(uint8_t*)0x7fff001fedfb = t411;
    *(uint8_t*)0x7fff001fedfa = t412;
    *(uint8_t*)0x7fff001fedf9 = t413;
    *(uint64_t*)0x7fff001fedf8 = v5912;

    // 0x18068b4ba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v5964;

    // 0x18068b549: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6131;

    // 0x18068b55e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xeb1dcc78e536d120;

    // 0x18068b565: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18068b5a4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf917b73840d550b6;

    // 0x18068b5ad: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6246;

    // 0x18068b5dd: mov edx, edi
    *(bytes<0>*)<sym> = t421;

    // 0x18068b5f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4ab06a223e893531;

    // 0x18068b633: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x5c;
    *(uint8_t*)0x7fff001fedc6 = 0xee;
    *(uint8_t*)0x7fff001fedc5 = 0x44;
    *(uint8_t*)0x7fff001fedc4 = 0x2b;
    *(uint8_t*)0x7fff001fedc3 = 0xd;
    *(uint8_t*)0x7fff001fedc2 = 0xd7;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6399;

    // 0x18068b641: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xd0;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0x28;
    *(uint8_t*)0x7fff001fedb3 = 0x2a;
    *(uint8_t*)0x7fff001fedb2 = 0x1c;
    *(uint8_t*)0x7fff001fedb1 = 0x5;
    *(uint64_t*)0x7fff001fedb0 = v6423;

    // 0x18068b689: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t422;
    *(uint8_t*)0x7fff001fedae = t423;
    *(uint8_t*)0x7fff001fedad = t424;
    *(uint8_t*)0x7fff001fedac = t425;
    *(uint8_t*)0x7fff001fedab = t426;
    *(uint8_t*)0x7fff001fedaa = t427;
    *(uint8_t*)0x7fff001feda9 = t428;
    *(uint64_t*)0x7fff001feda8 = v6524;

    // 0x18068b6bb: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6522;

    // 0x18068b6e4: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v6532;

    // 0x18068b6e8: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
    *(uint64_t*)0x7fff001fee48 = v6642;

    // 0x18068b70b: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t443;
    *(uint8_t*)0x7fff001feebe = t444;
    *(uint8_t*)0x7fff001feebd = t445;
    *(uint8_t*)0x7fff001feebc = t446;
    *(uint8_t*)0x7fff001feebb = t447;
    *(uint8_t*)0x7fff001feeba = t448;
    *(uint8_t*)0x7fff001feeb9 = t449;
    *(uint64_t*)0x7fff001feeb8 = v6704;

    // 0x18068b74b: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t450;
    *(uint8_t*)0x7fff001feec6 = t451;
    *(uint8_t*)0x7fff001feec5 = t452;
    *(uint8_t*)0x7fff001feec4 = t453;
    *(uint8_t*)0x7fff001feec3 = t454;
    *(uint8_t*)0x7fff001feec2 = t455;
    *(uint8_t*)0x7fff001feec1 = t456;
    *(uint64_t*)0x7fff001feec0 = v6768;

    // 0x18068b764: mov qword ptr [r12 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t457;
    *(uint8_t*)0x7fff001feefe = t458;
    *(uint8_t*)0x7fff001feefd = t459;
    *(uint8_t*)0x7fff001feefc = t460;
    *(uint8_t*)0x7fff001feefb = t461;
    *(uint8_t*)0x7fff001feefa = t462;
    *(uint8_t*)0x7fff001feef9 = t463;
    *(uint64_t*)0x7fff001feef8 = v6801;

    // 0x18068b788: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6832;

    // 0x18068b7a8: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t464;
    *(uint8_t*)0x7fff001fef36 = t465;
    *(uint8_t*)0x7fff001fef35 = t466;
    *(uint8_t*)0x7fff001fef34 = t467;
    *(uint8_t*)0x7fff001fef33 = t468;
    *(uint8_t*)0x7fff001fef32 = t469;
    *(uint8_t*)0x7fff001fef31 = t470;
    *(uint64_t*)0x7fff001fef30 = v6867;

    // 0x18068b7c5: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6902;

    // 0x18068b806: movzx ecx, cl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x18068b80d: and ecx, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x18068b810: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v6994;

    // 0x18068b84b: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7067;

    // 0x18068b882: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
    *(uint64_t*)0x7fff001fef60 = v6937;

    // 0x18068b893: mov qword ptr [r12 + 0x138], r10
    *(uint8_t*)0x7fff001fef7f = t488;
    *(uint8_t*)0x7fff001fef7e = t489;
    *(uint8_t*)0x7fff001fef7d = t490;
    *(uint8_t*)0x7fff001fef7c = t491;
    *(uint8_t*)0x7fff001fef7b = t492;
    *(uint8_t*)0x7fff001fef7a = t493;
    *(uint8_t*)0x7fff001fef79 = t494;
    *(uint64_t*)0x7fff001fef78 = v6963;

    // 0x18068b89b: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7158;

    // 0x18068b8a3: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v7168;

    // 0x18068b8b9: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6961;

    // 0x18068b8d9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t495;
    *(uint8_t*)0x7fff001fee16 = t496;
    *(uint8_t*)0x7fff001fee15 = t497;
    *(uint8_t*)0x7fff001fee14 = t498;
    *(uint8_t*)0x7fff001fee13 = t499;
    *(uint8_t*)0x7fff001fee12 = t500;
    *(uint8_t*)0x7fff001fee11 = t501;
    *(uint64_t*)0x7fff001fee10 = v7254;

    // 0x18068b938: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t502;
    *(uint8_t*)0x7fff001fedde = t503;
    *(uint8_t*)0x7fff001feddd = t504;
    *(uint8_t*)0x7fff001feddc = t505;
    *(uint8_t*)0x7fff001feddb = t506;
    *(uint8_t*)0x7fff001fedda = t507;
    *(uint8_t*)0x7fff001fedd9 = t508;
    *(uint64_t*)0x7fff001fedd8 = v7364;

    // 0x18068b996: mov qword ptr [rdx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7230;

    // 0x18068b9bf: mov qword ptr [rdx + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t509;
    *(uint8_t*)0x7fff001fefbe = t510;
    *(uint8_t*)0x7fff001fefbd = t511;
    *(uint8_t*)0x7fff001fefbc = t512;
    *(uint8_t*)0x7fff001fefbb = t513;
    *(uint8_t*)0x7fff001fefba = t514;
    *(uint8_t*)0x7fff001fefb9 = t515;
    *(uint64_t*)0x7fff001fefb8 = v7563;

    // 0x18068b9c6: mov qword ptr [rdx + 0x180], r11
    *(uint8_t*)0x7fff001fefc7 = t516;
    *(uint8_t*)0x7fff001fefc6 = t517;
    *(uint8_t*)0x7fff001fefc5 = t518;
    *(uint8_t*)0x7fff001fefc4 = t519;
    *(uint8_t*)0x7fff001fefc3 = t520;
    *(uint8_t*)0x7fff001fefc2 = t521;
    *(uint8_t*)0x7fff001fefc1 = t522;
    *(uint64_t*)0x7fff001fefc0 = v7547;

    // 0x18068b9cd: mov qword ptr [rdx + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = t523;
    *(uint8_t*)0x7fff001fefce = t524;
    *(uint8_t*)0x7fff001fefcd = t525;
    *(uint8_t*)0x7fff001fefcc = t526;
    *(uint8_t*)0x7fff001fefcb = t527;
    *(uint8_t*)0x7fff001fefca = t528;
    *(uint8_t*)0x7fff001fefc9 = t529;
    *(uint64_t*)0x7fff001fefc8 = v7555;

    // 0x18068ba23: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v7664;

    // 0x18068ba70: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t537;
    *(uint8_t*)0x7fff001fefe6 = t538;
    *(uint8_t*)0x7fff001fefe5 = t539;
    *(uint8_t*)0x7fff001fefe4 = t540;
    *(uint8_t*)0x7fff001fefe3 = t541;
    *(uint8_t*)0x7fff001fefe2 = t542;
    *(uint8_t*)0x7fff001fefe1 = t543;
    *(uint64_t*)0x7fff001fefe0 = v7746;

    // 0x18068bb3e: mov qword ptr [r13 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t544;
    *(uint8_t*)0x7fff001fefee = t545;
    *(uint8_t*)0x7fff001fefed = t546;
    *(uint8_t*)0x7fff001fefec = t547;
    *(uint8_t*)0x7fff001fefeb = t548;
    *(uint8_t*)0x7fff001fefea = t549;
    *(uint8_t*)0x7fff001fefe9 = t550;
    *(uint64_t*)0x7fff001fefe8 = v7975;

    // 0x18068bb59: mov qword ptr [r13 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v8013;

    // 0x18040bf1b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x18040bf20;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t551;

    // 0x18040bf28: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x18040bf2d;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t552;
    *(uint8_t*)0x7fff001feff6 = t553;
    *(uint8_t*)0x7fff001feff5 = t554;
    *(uint8_t*)0x7fff001feff4 = t555;
    *(uint8_t*)0x7fff001feff3 = t556;
    *(uint8_t*)0x7fff001feff2 = t557;
    *(uint8_t*)0x7fff001feff1 = t558;
    *(uint64_t*)0x7fff001feff0 = v8262;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t559;
    *(uint8_t*)0x7fff001fefee = t560;
    *(uint8_t*)0x7fff001fefed = t561;
    *(uint8_t*)0x7fff001fefec = t562;
    *(uint8_t*)0x7fff001fefeb = t563;
    *(uint8_t*)0x7fff001fefea = t564;
    *(uint8_t*)0x7fff001fefe9 = t565;
    *(uint64_t*)0x7fff001fefe8 = v8266;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8276;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v8282;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t573;
    *(uint8_t*)0x7fff001fefd6 = t574;
    *(uint8_t*)0x7fff001fefd5 = t575;
    *(uint8_t*)0x7fff001fefd4 = t576;
    *(uint8_t*)0x7fff001fefd3 = t577;
    *(uint8_t*)0x7fff001fefd2 = t578;
    *(uint8_t*)0x7fff001fefd1 = t579;
    *(uint64_t*)0x7fff001fefd0 = v8240;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t580;
    *(uint8_t*)0x7fff001fefce = t581;
    *(uint8_t*)0x7fff001fefcd = t582;
    *(uint8_t*)0x7fff001fefcc = t583;
    *(uint8_t*)0x7fff001fefcb = t584;
    *(uint8_t*)0x7fff001fefca = t585;
    *(uint8_t*)0x7fff001fefc9 = t586;
    *(uint64_t*)0x7fff001fefc8 = v8274;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;
```
