# Devirtualized pseudocode — chain driver_140468642

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140468642` |
| seed | `0xf279e70dd2c58bf8` |
| insns_emulated | `1192` |
| expected_insns | `999` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1041 |
| raw mem_writes | 1636 |
| stmts after lifting | 2677 |
| constant-only writes before fold | 1619 |
| constant-only writes after fold  | 1619 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 990 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef50
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2998 - v2996)
    t2 = (v2987 + v3000)
    t3 = (v3016 + v3008)
    t4 = (v3043 + v3000)
    t5 = (v3058 + v3050)
    t6 = (v3165 + v3000)
    t7 = (v3180 + v3172)
    t8 = (v3203 + v3000)
    t9 = (v3218 + v3210)
   t10 = (v3241 + v3000)
   t11 = (v3256 + v3248)
   t12 = (v3279 + v3000)
   t13 = (v3294 + v3286)
   t14 = (v3317 + v3000)
   t15 = (v3332 + v3324)
   t16 = (v3355 + v3000)
   t17 = (v3370 + v3362)
   t18 = (v3458 + v3000)
   t19 = (v3465 - v3441)
   t20 = (v3481 + v3473)
   t21 = (v3651 + v3000)
   t22 = (v3666 + v3658)
   t23 = (v5494 ^ v5492)
   t24 = (v5496 * v5492)
   t25 = (v5507 >> 0x3c)
   t26 = (v5516 >> 0x20)
   t27 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t28 = (v5525 ^ v5503)
   t29 = (v5540 * v5492)
   t30 = (v5553 ^ v5551)
   t31 = (v5555 * v5551)
   t32 = (v5566 >> 0x3c)
   t33 = (v5575 >> 0x20)
   t34 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t35 = (v5584 ^ v5562)
   t36 = (v5591 * v5551)
   t37 = (v5598 ^ v5547)
   t38 = concat(0x0, ((v5662 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5666)
   t40 = (v5678 ^ v5676)
   t41 = (v5680 * v5676)
   t42 = (v5691 >> 0x3c)
   t43 = (v5700 >> 0x20)
   t44 = (v5702 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
   t45 = (v5709 ^ v5687)
   t46 = (v5733 * v5676)
   t47 = (v5740 ^ v5547)
   t48 = concat(0x0, ((v5766 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5770)
   t50 = (v5782 ^ v5780)
   t51 = (v5784 * v5780)
   t52 = (v5795 >> 0x3c)
   t53 = (v5804 >> 0x20)
   t54 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
   t55 = (v5813 ^ v5791)
   t56 = (v5820 * v5780)
   t57 = (v5827 ^ v5547)
   t58 = concat(0x0, ((v5846 == 1) ? 0x1 : 0x0))
   t59 = concat(extract<63:8>(v5859), (((v5766 == 1) ? 0x1 : 0x0) & ((v5662 == 1) ? 0x1 : 0x0)))
   t60 = zext<?>(v5868)
   t61 = zext<?>(v5871)
   t62 = zext<?>(v5880)
   t63 = zext<?>(v5883)
   t64 = (v4462 ^ v5902)
   t65 = (v5904 * v5902)
   t66 = (v5915 >> 0x3c)
   t67 = (v5924 >> 0x20)
   t68 = (v5926 >> (zext<64>(extract<7:0>(v5917)) & 0x3f))
   t69 = (v5933 ^ v5911)
   t70 = (v5940 * v5902)
   t71 = (v5947 ^ v5547)
   t72 = (v5969 - v5532)
   t73 = (v5971 - v5636)
   t74 = (v5987 + v5979)
   t75 = (v6001 ^ v5997)
   t76 = (v6003 * v5997)
   t77 = (v6014 >> 0x3c)
   t78 = (v6023 >> 0x20)
   t79 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
   t80 = (v6041 ^ v6039)
   t81 = (v6043 * v6039)
   t82 = (v6054 >> 0x3c)
   t83 = (v6063 >> 0x20)
   t84 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
   t85 = (v6032 ^ v6010)
   t86 = (v6079 * v5997)
   t87 = (v6072 ^ v6050)
   t88 = (v6090 * v6039)
   t89 = (v6097 ^ v6086)
   t90 = (v6108 ^ v6101)
   t91 = (v6119 ^ v6117)
   t92 = (v6121 * v6117)
   t93 = (v6132 >> 0x3c)
   t94 = (v6141 >> 0x20)
   t95 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
   t96 = (v6150 ^ v6128)
   t97 = (v6157 * v6117)
   t98 = (v6164 ^ v6086)
   t99 = (v6175 ^ v6168)
  t100 = (v5989 * v5884)
  t101 = (v5636 + v6184)
  t102 = (v6201 + v5532)
  t103 = (v6211 - v6203)
  t104 = (v6177 | v6110)
  t105 = concat(0x0, ((v6243 == 1) ? 0x1 : 0x0))
  t106 = (v6256 ^ v6254)
  t107 = (v6258 * v6254)
  t108 = (v6269 >> 0x3c)
  t109 = (v6278 >> 0x20)
  t110 = (v6280 >> (zext<64>(extract<7:0>(v6271)) & 0x3f))
  t111 = (v6287 ^ v6265)
  t112 = (v6294 * v6254)
  t113 = (v6301 ^ v6086)
  t114 = concat(0x0, ((v6327 == 1) ? 0x1 : 0x0))
  t115 = (v6399 ^ v6397)
  t116 = (v6401 * v6397)
  t117 = (v6412 >> 0x3c)
  t118 = (v6421 >> 0x20)
  t119 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
  t120 = (v6430 ^ v6408)
  t121 = (v6452 * v6397)
  t122 = (v6459 ^ v6086)
  t123 = (v6481 - v5532)
  t124 = (v6483 - v5636)
  t125 = (v6491 - v6184)
  t126 = (v6515 + v6507)
  t127 = (v6203 + v6534)
  t128 = (v6552 + v6544)
  t129 = (v6600 - v6593)
  t130 = (v6610 + v6602)
  t131 = (v6658 * v6612)
  t132 = (v6671 + v6665)
  t133 = (v6757 - v6759)
  t134 = (v6769 + v6759)
  t135 = (v6983 + v2919)
  t136 = (v6998 + v6990)
  t137 = (v7000 + v7032)
  t138 = (v7092 | v6649)
  t139 = (v7115 * v7054)
  t140 = (v7122 + v7052)
  t141 = zext<?>(v7136)
  t142 = (v7137 * v7141)
  t143 = (v7143 - v7126)
  t144 = -(v7126)
  t145 = (v7216 - v7218)
  t146 = (v7228 + v7218)
  t147 = (v7251 - v7253)
  t148 = (v7263 + v7253)
  t149 = (v7286 - v7134)
  t150 = (v7300 * v7134)
  t151 = (v7022 - v7068)
  t152 = (v7343 + v7353)
  t153 = (v7383 - v7385)
  t154 = (v7395 + v7387)
  t155 = (v7397 * v5884)
  t156 = (v7375 - v7405)
  t157 = (v7417 + v7409)
  t158 = (v7353 + v6463)
  t159 = (v7439 - v7405)
  t160 = (v7463 + v7455)
  t161 = (v7493 + v7351)
  t162 = (v7509 + v7405)
  t163 = zext<?>(v7556)
  t164 = zext<?>(v7559)
  t165 = zext<?>(v7567)
  t166 = zext<?>(v7570)
  t167 = zext<?>(v7578)
  t168 = zext<?>(v7605)
  t169 = zext<?>(v7610)
  t170 = zext<?>(v7619)
  t171 = zext<?>(v7661)
  t172 = zext<?>(v7666)
  t173 = zext<?>(v7699)
  t174 = zext<?>(v7704)
  t175 = (v7722 + v5951)
  t176 = (v7816 * v5884)
  t177 = (v7806 - v7824)
  t178 = (v7843 + v7835)
  t179 = (v7881 + v7824)
  t180 = (v7905 + v7897)
  t181 = (v7907 + v6568)
  t182 = (v8065 * v8063)
  t183 = (v8071 >> 0x20)
  t184 = (v8080 >> 0x3c)
  t185 = (v8073 >> (zext<64>(extract<7:0>(v8082)) & 0x3f))
  t186 = (v8089 ^ v8067)
  t187 = (v8096 * v8063)
  t188 = (v8103 ^ v8061)
  t189 = zext<?>(v8114)
  t190 = zext<?>(v8119)
  t191 = (v8127 * v8107)
  t192 = -(v8129)
  t193 = (v8170 * v8107)
  t194 = -(v8172)
  t195 = (v8193 * v8107)
  t196 = -(v8195)
  t197 = (v8220 * v8107)
  t198 = -(v8222)
  t199 = (v8243 * v8107)
  t200 = -(v8245)
  t201 = (v8261 * v8107)
  t202 = -(v8263)
  t203 = (v8279 * v8107)
  t204 = (v8061 ^ v8285)
  t205 = (v8287 ^ v8281)
  t206 = (v8317 * v8107)
  t207 = (v8323 - v8319)
  t208 = (v8407 * v8405)
  t209 = (v8413 >> 0x20)
  t210 = (v8422 >> 0x3c)
  t211 = (v8415 >> (zext<64>(extract<7:0>(v8424)) & 0x3f))
  t212 = (v8431 ^ v8409)
  t213 = (v8440 * v8405)
  t214 = (v8447 ^ v8401)
  t215 = (v8472 * v8451)
  t216 = -(v8474)
  t217 = (v8490 * v8451)
  t218 = (v8496 ^ v8401)
  t219 = (v8498 ^ v8492)
  t220 = (v8512 * v8451)
  t221 = (v8518 - v8514)
  t222 = (v8584 * v8582)
  t223 = (v8590 >> 0x20)
  t224 = (v8599 >> 0x3c)
  t225 = (v8592 >> (zext<64>(extract<7:0>(v8601)) & 0x3f))
  t226 = (v8608 ^ v8586)
  t227 = (v8615 * v8582)
  t228 = (v8622 ^ v8580)
  t229 = (v8633 * v8626)
  t230 = (v8639 ^ v8635)
  t231 = (v8648 * v8626)
  t232 = (v8654 ^ v8650)
  t233 = (v8663 * v8626)
  t234 = (v8669 ^ v8665)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2919)
  t320 = extract<55:48>(v2919)
  t321 = extract<47:40>(v2919)
  t322 = extract<39:32>(v2919)
  t323 = extract<31:24>(v2919)
  t324 = extract<23:16>(v2919)
  t325 = extract<15:8>(v2919)
  t326 = extract<63:56>(v3182)
  t327 = extract<55:48>(v3182)
  t328 = extract<47:40>(v3182)
  t329 = extract<39:32>(v3182)
  t330 = extract<31:24>(v3182)
  t331 = extract<23:16>(v3182)
  t332 = extract<15:8>(v3182)
  t333 = extract<63:56>(v3220)
  t334 = extract<55:48>(v3220)
  t335 = extract<47:40>(v3220)
  t336 = extract<39:32>(v3220)
  t337 = extract<31:24>(v3220)
  t338 = extract<23:16>(v3220)
  t339 = extract<15:8>(v3220)
  t340 = extract<63:56>(v3258)
  t341 = extract<55:48>(v3258)
  t342 = extract<47:40>(v3258)
  t343 = extract<39:32>(v3258)
  t344 = extract<31:24>(v3258)
  t345 = extract<23:16>(v3258)
  t346 = extract<15:8>(v3258)
  t347 = extract<63:56>(v3296)
  t348 = extract<55:48>(v3296)
  t349 = extract<47:40>(v3296)
  t350 = extract<39:32>(v3296)
  t351 = extract<31:24>(v3296)
  t352 = extract<23:16>(v3296)
  t353 = extract<15:8>(v3296)
  t354 = extract<63:56>(v3334)
  t355 = extract<55:48>(v3334)
  t356 = extract<47:40>(v3334)
  t357 = extract<39:32>(v3334)
  t358 = extract<31:24>(v3334)
  t359 = extract<23:16>(v3334)
  t360 = extract<15:8>(v3334)
  t361 = extract<63:56>(v3372)
  t362 = extract<55:48>(v3372)
  t363 = extract<47:40>(v3372)
  t364 = extract<39:32>(v3372)
  t365 = extract<31:24>(v3372)
  t366 = extract<23:16>(v3372)
  t367 = extract<15:8>(v3372)
  t368 = extract<63:56>(v3483)
  t369 = extract<55:48>(v3483)
  t370 = extract<47:40>(v3483)
  t371 = extract<39:32>(v3483)
  t372 = extract<31:24>(v3483)
  t373 = extract<23:16>(v3483)
  t374 = extract<15:8>(v3483)
  t375 = extract<63:56>(v3668)
  t376 = extract<55:48>(v3668)
  t377 = extract<47:40>(v3668)
  t378 = extract<39:32>(v3668)
  t379 = extract<31:24>(v3668)
  t380 = extract<23:16>(v3668)
  t381 = extract<15:8>(v3668)
  t382 = extract<63:56>(v4436)
  t383 = extract<55:48>(v4436)
  t384 = extract<47:40>(v4436)
  t385 = extract<39:32>(v4436)
  t386 = extract<31:24>(v4436)
  t387 = extract<23:16>(v4436)
  t388 = extract<15:8>(v4436)
  t389 = extract<63:56>(v4464)
  t390 = extract<55:48>(v4464)
  t391 = extract<47:40>(v4464)
  t392 = extract<39:32>(v4464)
  t393 = extract<31:24>(v4464)
  t394 = extract<23:16>(v4464)
  t395 = extract<15:8>(v4464)
  t396 = extract<63:56>(v4516)
  t397 = extract<55:48>(v4516)
  t398 = extract<47:40>(v4516)
  t399 = extract<39:32>(v4516)
  t400 = extract<31:24>(v4516)
  t401 = extract<23:16>(v4516)
  t402 = extract<15:8>(v4516)
  t403 = extract<63:56>(v4529)
  t404 = extract<55:48>(v4529)
  t405 = extract<47:40>(v4529)
  t406 = extract<39:32>(v4529)
  t407 = extract<31:24>(v4529)
  t408 = extract<23:16>(v4529)
  t409 = extract<15:8>(v4529)
  t410 = extract<63:56>(v4542)
  t411 = extract<55:48>(v4542)
  t412 = extract<47:40>(v4542)
  t413 = extract<39:32>(v4542)
  t414 = extract<31:24>(v4542)
  t415 = extract<23:16>(v4542)
  t416 = extract<15:8>(v4542)
  t417 = (v5640 - v5647)
  t418 = extract<31:0>(v5664)
  t419 = ((v5662 == 1) ? 0x1 : 0x0)
  t420 = (v5744 - v5751)
  t421 = extract<31:0>(v5768)
  t422 = (v5831 - v5838)
  t423 = extract<31:0>(v5850)
  t424 = (v5868 & 0x1)
  t425 = (((v5766 == 1) ? 0x1 : 0x0) & ((v5662 == 1) ? 0x1 : 0x0))
  t426 = zext<?>(v5879)
  t427 = (v5871 & v5880)
  t428 = extract<63:56>(v5884)
  t429 = extract<55:48>(v5884)
  t430 = extract<47:40>(v5884)
  t431 = extract<39:32>(v5884)
  t432 = extract<31:24>(v5883)
  t433 = extract<23:16>(v5883)
  t434 = extract<15:8>(v5883)
  t435 = extract<63:56>(v5951)
  t436 = extract<55:48>(v5951)
  t437 = extract<47:40>(v5951)
  t438 = extract<39:32>(v5951)
  t439 = extract<31:24>(v5951)
  t440 = extract<23:16>(v5951)
  t441 = extract<15:8>(v5951)
  t442 = (v6305 - v6312)
  t443 = extract<63:56>(v6463)
  t444 = extract<55:48>(v6463)
  t445 = extract<47:40>(v6463)
  t446 = extract<39:32>(v6463)
  t447 = extract<31:24>(v6463)
  t448 = extract<23:16>(v6463)
  t449 = extract<15:8>(v6463)
  t450 = extract<63:56>(v6568)
  t451 = extract<55:48>(v6568)
  t452 = extract<47:40>(v6568)
  t453 = extract<39:32>(v6568)
  t454 = extract<31:24>(v6568)
  t455 = extract<23:16>(v6568)
  t456 = extract<15:8>(v6568)
  t457 = extract<63:56>(v6576)
  t458 = extract<55:48>(v6576)
  t459 = extract<47:40>(v6576)
  t460 = extract<39:32>(v6576)
  t461 = extract<31:24>(v6576)
  t462 = extract<23:16>(v6576)
  t463 = extract<15:8>(v6576)
  t464 = extract<63:56>(v6679)
  t465 = extract<55:48>(v6679)
  t466 = extract<47:40>(v6679)
  t467 = extract<39:32>(v6679)
  t468 = extract<31:24>(v6679)
  t469 = extract<23:16>(v6679)
  t470 = extract<15:8>(v6679)
  t471 = extract<63:56>(v6773)
  t472 = extract<55:48>(v6773)
  t473 = extract<47:40>(v6773)
  t474 = extract<39:32>(v6773)
  t475 = extract<31:24>(v6773)
  t476 = extract<23:16>(v6773)
  t477 = extract<15:8>(v6773)
  t478 = (extract<31:0>(v7134) * 0x590bf097)
  t479 = extract<63:56>(v7195)
  t480 = extract<55:48>(v7195)
  t481 = extract<47:40>(v7195)
  t482 = extract<39:32>(v7195)
  t483 = extract<31:24>(v7195)
  t484 = extract<23:16>(v7195)
  t485 = extract<15:8>(v7195)
  t486 = extract<63:56>(v7232)
  t487 = extract<55:48>(v7232)
  t488 = extract<47:40>(v7232)
  t489 = extract<39:32>(v7232)
  t490 = extract<31:24>(v7232)
  t491 = extract<23:16>(v7232)
  t492 = extract<15:8>(v7232)
  t493 = extract<63:56>(v7267)
  t494 = extract<55:48>(v7267)
  t495 = extract<47:40>(v7267)
  t496 = extract<39:32>(v7267)
  t497 = extract<31:24>(v7267)
  t498 = extract<23:16>(v7267)
  t499 = extract<15:8>(v7267)
  t500 = extract<63:56>(v7322)
  t501 = extract<55:48>(v7322)
  t502 = extract<47:40>(v7322)
  t503 = extract<39:32>(v7322)
  t504 = extract<31:24>(v7322)
  t505 = extract<23:16>(v7322)
  t506 = extract<15:8>(v7322)
  t507 = extract<63:56>(v7537)
  t508 = extract<55:48>(v7537)
  t509 = extract<47:40>(v7537)
  t510 = extract<39:32>(v7537)
  t511 = extract<31:24>(v7537)
  t512 = extract<23:16>(v7537)
  t513 = extract<15:8>(v7537)
  t514 = (v7556 & extract<31:0>(v5850))
  t515 = (v7567 & 0x1)
  t516 = (v7570 & v7559)
  t517 = (0xe28542fb * v7578)
  t518 = (v7605 + 0x41c09a9c)
  t519 = (v7610 + 0x538a939)
  t520 = extract<31:24>(v7619)
  t521 = extract<23:16>(v7619)
  t522 = extract<15:8>(v7619)
  t523 = (0xc5514ba5 * v7578)
  t524 = (v7661 + 0x4042e195)
  t525 = extract<31:24>(v7666)
  t526 = extract<23:16>(v7666)
  t527 = extract<15:8>(v7666)
  t528 = extract<7:0>(v7666)
  t529 = (0x38897d85 * v7578)
  t530 = (v7699 + 0x1)
  t531 = extract<31:24>(v7704)
  t532 = extract<23:16>(v7704)
  t533 = extract<15:8>(v7704)
  t534 = extract<63:56>(v7730)
  t535 = extract<55:48>(v7730)
  t536 = extract<47:40>(v7730)
  t537 = extract<39:32>(v7730)
  t538 = extract<31:24>(v7730)
  t539 = extract<23:16>(v7730)
  t540 = extract<15:8>(v7730)
  t541 = extract<63:56>(v7971)
  t542 = extract<55:48>(v7971)
  t543 = extract<47:40>(v7971)
  t544 = extract<39:32>(v7971)
  t545 = extract<31:24>(v7971)
  t546 = extract<23:16>(v7971)
  t547 = extract<15:8>(v7971)
  t548 = extract<63:56>(v8003)
  t549 = extract<55:48>(v8003)
  t550 = extract<47:40>(v8003)
  t551 = extract<39:32>(v8003)
  t552 = extract<31:24>(v8003)
  t553 = extract<23:16>(v8003)
  t554 = extract<15:8>(v8003)
  t555 = (extract<31:0>(v8107) * 0x1644695a)
  t556 = (v8114 ^ 0xdbd5b1d3)
  t557 = extract<31:24>(v8119)
  t558 = extract<23:16>(v8119)
  t559 = extract<15:8>(v8119)
  t560 = extract<7:0>(v8119)
  t561 = extract<63:56>(v7963)
  t562 = extract<55:48>(v7963)
  t563 = extract<47:40>(v7963)
  t564 = extract<39:32>(v7963)
  t565 = extract<31:24>(v7963)
  t566 = extract<23:16>(v7963)
  t567 = extract<15:8>(v7963)
  t568 = extract<63:56>(v8120)
  t569 = extract<55:48>(v8120)
  t570 = extract<47:40>(v8120)
  t571 = extract<39:32>(v8120)
  t572 = extract<63:56>(v8107)
  t573 = extract<55:48>(v8107)
  t574 = extract<47:40>(v8107)
  t575 = extract<39:32>(v8107)
  t576 = extract<31:24>(v8107)
  t577 = extract<23:16>(v8107)
  t578 = extract<15:8>(v8107)
  t579 = extract<63:56>(v8001)
  t580 = extract<55:48>(v8001)
  t581 = extract<47:40>(v8001)
  t582 = extract<39:32>(v8001)
  t583 = extract<31:24>(v8001)
  t584 = extract<23:16>(v8001)
  t585 = extract<15:8>(v8001)
  t586 = extract<63:56>(v8401)
  t587 = extract<55:48>(v8401)
  t588 = extract<47:40>(v8401)
  t589 = extract<39:32>(v8401)
  t590 = extract<31:24>(v8401)
  t591 = extract<23:16>(v8401)
  t592 = extract<15:8>(v8401)
  t593 = extract<63:56>(v8451)
  t594 = extract<55:48>(v8451)
  t595 = extract<47:40>(v8451)
  t596 = extract<39:32>(v8451)
  t597 = extract<31:24>(v8451)
  t598 = extract<23:16>(v8451)
  t599 = extract<15:8>(v8451)
  t600 = (v8656 & v8641)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411c60cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140efb5f8: mov rbp, rsp
    rbp = v2809;

    // 0x140efb602: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x140efb651: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140efb659: mov r8, r12
    r8 = v2673;

    // 0x140efb675: mov rdi, rcx
    rdi = v2951;

    // 0x140efb6a0: mov r12, rsi
    r12 = v2831;

    // 0x140efb6aa: mov rax, rdx
    rax = v2919;

    // 0x140efb6ad: sub rax, r9
    rax = t1;

    // 0x140efb6b0: add rcx, rax
    rcx = t2;

    // 0x140efb6bd: add rdx, rcx
    rdx = t3;

    // 0x140efb6d5: add rcx, rax
    rcx = t4;

    // 0x140efb6e2: add rdx, rcx
    rdx = t5;

    // 0x140efb73a: add rcx, rax
    rcx = t6;

    // 0x140efb747: add rdx, rcx
    rdx = t7;

    // 0x140efb75b: add rcx, rax
    rcx = t8;

    // 0x140efb768: add rdx, rcx
    rdx = t9;

    // 0x140efb77c: add rcx, rax
    rcx = t10;

    // 0x140efb789: add rdx, rcx
    rdx = t11;

    // 0x140efb7a0: add rcx, rax
    rcx = t12;

    // 0x140efb7ad: add rdx, rcx
    rdx = t13;

    // 0x140efb7c1: add rcx, rax
    rcx = t14;

    // 0x140efb7ce: add rdx, rcx
    rdx = t15;

    // 0x140efb7e2: add rcx, rax
    rcx = t16;

    // 0x140efb7ef: add rdx, rcx
    rdx = t17;

    // 0x140efb7f6: mov rsi, r8
    rsi = v2921;

    // 0x140efb7f9: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x140efb827: imul rdx, rdi
    rdx = v3433;

    // 0x140efb83c: add r8, rax
    r8 = t18;

    // 0x140efb83f: sub r8, rdx
    r8 = t19;

    // 0x140efb84c: add rdx, r8
    rdx = t20;

    // 0x140efb881: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x140efb8bd: add rdx, r11
    rdx = v3601;

    // 0x140efb8c7: mov rdx, r15
    rdx = v2983;

    // 0x140efb8e2: add r8, rax
    r8 = t21;

    // 0x140efb8ef: add rax, r8
    rax = t22;

    // 0x140efb986: mov rdi, qword ptr [rsi + 0x1a8]
    rdi = v2755;

    // 0x140efb997: mov r13, rdi
    r13 = v3845;

    // 0x140efb9a1: mov rcx, r13
    rcx = v3858;

    // 0x140efb9a8: mov r8, r13
    r8 = v3858;

    // 0x140efb9d0: mov r11, rdi
    r11 = v3845;

    // 0x140efb9da: mov rcx, r11
    rcx = v3919;

    // 0x140efb9e1: mov rsi, r11
    rsi = v3919;

    // 0x140efb9f5: mov rdx, rdi
    rdx = v3845;

    // 0x140efb9ff: mov rcx, rdx
    rcx = v3959;

    // 0x140efba06: mov rax, rdx
    rax = v3959;

    // 0x140efba38: mov r10, rdi
    r10 = v3845;

    // 0x140efba42: mov rcx, r10
    rcx = v4037;

    // 0x140efba49: mov r11, r10
    r11 = v4037;

    // 0x140efba7e: mov rcx, rdi
    rcx = v4109;

    // 0x140efba85: mov rdx, rdi
    rdx = v4109;

    // 0x140efbab0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3182;

    // 0x140efbabc: mov r9, qword ptr [rbp - 0x50]
    r9 = v3220;

    // 0x140efbac4: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3258;

    // 0x140efbacf: mov rax, qword ptr [rbp - 0x20]
    rax = v3296;

    // 0x140efbadb: mov rax, qword ptr [rbp - 0x28]
    rax = v3334;

    // 0x140efbae7: mov rax, qword ptr [rbp - 0x18]
    rax = v3372;

    // 0x140efbafe: mov rax, qword ptr [rbp - 8]
    rax = v3483;

    // 0x140efbb0a: mov rax, qword ptr [rbp - 0x48]
    rax = v3668;

    // 0x140efbb16: mov rax, qword ptr [rbp - 0x40]
    rax = v3706;

    // 0x140efbb22: mov rax, qword ptr [rbp - 0x38]
    rax = v3744;

    // 0x140efbb2e: mov rax, qword ptr [rbp - 0x30]
    rax = v3782;

    // 0x140efbb62: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3391;

    // 0x140efbb69: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x140efbb70: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x140efbb86: mov r15, qword ptr [rsi + 0x50]
    r15 = v2054;

    // 0x140efbb8a: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x140efbbb4: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x140efbbc2: mov rcx, qword ptr [rsi + 0xf8]
    rcx = v2053;

    // 0x140efbbcd: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x140efbbdb: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x140efbbe9: mov rcx, qword ptr [rsi + 0x198]
    rcx = v2729;

    // 0x140efbbf7: mov r8, qword ptr [rsi + 0x1a0]
    r8 = v2742;

    // 0x140efbc01: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3026;

    // 0x140efbc19: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3092;

    // 0x140efbc2d: mov r14, rdx
    r14 = v4627;

    // 0x140efbc3a: mov rsi, r8
    rsi = v4568;

    // 0x140efbc44: mov rcx, rsi
    rcx = v4642;

    // 0x140efbc4b: mov rdi, rsi
    rdi = v4642;

    // 0x140efbc5a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3513;

    // 0x140efbc76: mov r9, r8
    r9 = v4568;

    // 0x140efbc80: mov rcx, r9
    rcx = v4725;

    // 0x140efbc87: mov rdx, r9
    rdx = v4725;

    // 0x140efbca5: mov r9, r8
    r9 = v4568;

    // 0x140efbcaf: mov rcx, r9
    rcx = v4783;

    // 0x140efbcb6: mov r10, r9
    r10 = v4783;

    // 0x140efbcf1: mov r9, r8
    r9 = v4568;

    // 0x140efbcfb: mov rcx, r9
    rcx = v4866;

    // 0x140efbd02: mov r10, r9
    r10 = v4866;

    // 0x140efbd3c: mov rdi, r8
    rdi = v4568;

    // 0x140efbd46: mov rcx, rdi
    rcx = v4967;

    // 0x140efbd4d: mov rdx, rdi
    rdx = v4967;

    // 0x140efbd61: mov r10, r8
    r10 = v4568;

    // 0x140efbd6b: mov rcx, r10
    rcx = v5007;

    // 0x140efbd72: mov rbx, r10
    rbx = v5007;

    // 0x140efbda4: mov r9, r8
    r9 = v4568;

    // 0x140efbdae: mov rcx, r9
    rcx = v5085;

    // 0x140efbdb5: mov r10, r9
    r10 = v5085;

    // 0x140efbe08: sub rsi, rax
    rsi = v5191;

    // 0x140efbe0b: imul rsi, r9
    rsi = v5193;

    // 0x140efbe12: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4214;

    // 0x140efbe1b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3634;

    // 0x140efbe27: mov r11, r13
    r11 = v4263;

    // 0x140efbe37: mov r9, r8
    r9 = v4568;

    // 0x140efbe41: mov rcx, r9
    rcx = v5269;

    // 0x140efbe48: mov r10, r9
    r10 = v5269;

    // 0x140efbe52: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4231;

    // 0x140efbe5e: mov r13, qword ptr [rbp - 0x18]
    r13 = v4248;

    // 0x140efbe93: mov r10, rdi
    r10 = v5373;

    // 0x140efbeab: mov rcx, r8
    rcx = v5402;

    // 0x140efbeb2: mov r9, r8
    r9 = v5402;

    // 0x140efbeca: add rsi, rax
    rsi = v5201;

    // 0x140efbecd: mov rax, r9
    rax = v5442;

    // 0x140efbeee: mov rdi, r15
    rdi = v4462;

    // 0x140efbef1: xor rdi, rdx
    rdi = t23;

    // 0x140efbef4: imul rdi, rdx
    rdi = t24;

    // 0x140efbef8: mov rcx, rdi
    rcx = v5503;

    // 0x140efbefb: shr rcx, 0x3c
    rcx = t25;

    // 0x140efbeff: mov rax, rdi
    rax = v5503;

    // 0x140efbf02: shr rax, 0x20
    rax = t26;

    // 0x140efbf06: shr rax, cl
    rax = t27;

    // 0x140efbf09: add r9, rsi
    r9 = v5460;

    // 0x140efbf0c: xor rax, rdi
    rax = t28;

    // 0x140efbf0f: imul rax, rdx
    rax = t29;

    // 0x140efbf1d: mov rsi, r15
    rsi = v4462;

    // 0x140efbf20: xor rsi, rdx
    rsi = t30;

    // 0x140efbf23: imul rsi, rdx
    rsi = t31;

    // 0x140efbf27: mov rcx, rsi
    rcx = v5562;

    // 0x140efbf2a: shr rcx, 0x3c
    rcx = t32;

    // 0x140efbf2e: mov rdi, rsi
    rdi = v5562;

    // 0x140efbf31: shr rdi, 0x20
    rdi = t33;

    // 0x140efbf35: shr rdi, cl
    rdi = t34;

    // 0x140efbf38: xor rdi, rsi
    rdi = t35;

    // 0x140efbf3b: imul rdi, rdx
    rdi = t36;

    // 0x140efbf3f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2951;

    // 0x140efbf60: imul r14, rcx
    r14 = v5615;

    // 0x140efbf64: xor rdi, rax
    rdi = t37;

    // 0x140efbf76: sete dl
    rdx = t38;

    // 0x140efbf79: mov ebx, edx
    rbx = t39;

    // 0x140efbf88: mov rsi, r15
    rsi = v4462;

    // 0x140efbf8b: xor rsi, rdx
    rsi = t40;

    // 0x140efbf8e: imul rsi, rdx
    rsi = t41;

    // 0x140efbf92: mov rcx, rsi
    rcx = v5687;

    // 0x140efbf95: shr rcx, 0x3c
    rcx = t42;

    // 0x140efbf99: mov rdi, rsi
    rdi = v5687;

    // 0x140efbf9c: shr rdi, 0x20
    rdi = t43;

    // 0x140efbfa0: shr rdi, cl
    rdi = t44;

    // 0x140efbfa7: mov r10, qword ptr [rbp - 8]
    r10 = v4284;

    // 0x140efbfab: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3613;

    // 0x140efbfb6: xor rdi, rsi
    rdi = t45;

    // 0x140efbfb9: imul rdi, rdx
    rdi = t46;

    // 0x140efbfbd: xor rdi, rax
    rdi = t47;

    // 0x140efbfcf: sete dl
    rdx = t48;

    // 0x140efbfd2: mov r10d, edx
    r10 = t49;

    // 0x140efbfe2: mov rsi, r15
    rsi = v4462;

    // 0x140efbfe5: xor rsi, rdx
    rsi = t50;

    // 0x140efbfe8: imul rsi, rdx
    rsi = t51;

    // 0x140efbfec: mov rcx, rsi
    rcx = v5791;

    // 0x140efbfef: shr rcx, 0x3c
    rcx = t52;

    // 0x140efbff3: mov rdi, rsi
    rdi = v5791;

    // 0x140efbff6: shr rdi, 0x20
    rdi = t53;

    // 0x140efbffa: shr rdi, cl
    rdi = t54;

    // 0x140efbffd: xor rdi, rsi
    rdi = t55;

    // 0x140efc000: imul rdi, rdx
    rdi = t56;

    // 0x140efc004: xor rdi, rax
    rdi = t57;

    // 0x140efc019: sete dl
    rdx = t58;

    // 0x140efc022: mov ecx, r10d
    rcx = t49;

    // 0x140efc025: and cl, bl
    rcx = t59;

    // 0x140efc027: mov r12d, edx
    r12 = t60;

    // 0x140efc02a: and r12d, r8d
    r12 = t61;

    // 0x140efc02d: movzx ecx, cl
    rcx = t62;

    // 0x140efc030: and r12d, ecx
    r12 = t63;

    // 0x140efc041: xor r15, rdx
    r15 = t64;

    // 0x140efc044: imul r15, rdx
    r15 = t65;

    // 0x140efc048: mov rcx, r15
    rcx = v5911;

    // 0x140efc04b: shr rcx, 0x3c
    rcx = t66;

    // 0x140efc04f: mov rsi, r15
    rsi = v5911;

    // 0x140efc052: shr rsi, 0x20
    rsi = t67;

    // 0x140efc056: shr rsi, cl
    rsi = t68;

    // 0x140efc059: xor rsi, r15
    rsi = t69;

    // 0x140efc05c: imul rsi, rdx
    rsi = t70;

    // 0x140efc060: xor rsi, rax
    rsi = t71;

    // 0x140efc06a: mov rax, rsi
    rax = v5951;

    // 0x140efc06d: sub rax, r9
    rax = t72;

    // 0x140efc070: sub rax, r14
    rax = t73;

    // 0x140efc07d: add r8, rax
    r8 = t74;

    // 0x140efc08a: mov r13, qword ptr [rbp - 0x50]
    r13 = v4516;

    // 0x140efc08e: mov rdx, r13
    rdx = v5999;

    // 0x140efc091: xor rdx, rax
    rdx = t75;

    // 0x140efc094: imul rdx, rax
    rdx = t76;

    // 0x140efc098: mov rcx, rdx
    rcx = v6010;

    // 0x140efc09b: shr rcx, 0x3c
    rcx = t77;

    // 0x140efc09f: mov rdi, rdx
    rdi = v6010;

    // 0x140efc0a2: shr rdi, 0x20
    rdi = t78;

    // 0x140efc0a6: shr rdi, cl
    rdi = t79;

    // 0x140efc0b3: mov r11, r13
    r11 = v5999;

    // 0x140efc0b6: xor r11, r10
    r11 = t80;

    // 0x140efc0b9: imul r11, r10
    r11 = t81;

    // 0x140efc0bd: mov rcx, r11
    rcx = v6050;

    // 0x140efc0c0: shr rcx, 0x3c
    rcx = t82;

    // 0x140efc0c4: mov rbx, r11
    rbx = v6050;

    // 0x140efc0c7: shr rbx, 0x20
    rbx = t83;

    // 0x140efc0cb: shr rbx, cl
    rbx = t84;

    // 0x140efc0ce: xor rdi, rdx
    rdi = t85;

    // 0x140efc0d1: imul rdi, rax
    rdi = t86;

    // 0x140efc0d5: xor rbx, r11
    rbx = t87;

    // 0x140efc0d8: imul rbx, r10
    rbx = t88;

    // 0x140efc0dc: xor rbx, rdi
    rbx = t89;

    // 0x140efc0e9: xor rdx, rbx
    rdx = t90;

    // 0x140efc0f6: mov r10, r13
    r10 = v5999;

    // 0x140efc0f9: xor r10, rax
    r10 = t91;

    // 0x140efc0fc: imul r10, rax
    r10 = t92;

    // 0x140efc100: mov rcx, r10
    rcx = v6128;

    // 0x140efc103: shr rcx, 0x3c
    rcx = t93;

    // 0x140efc107: mov r11, r10
    r11 = v6128;

    // 0x140efc10a: shr r11, 0x20
    r11 = t94;

    // 0x140efc10e: shr r11, cl
    r11 = t95;

    // 0x140efc111: xor r11, r10
    r11 = t96;

    // 0x140efc114: imul r11, rax
    r11 = t97;

    // 0x140efc118: xor r11, rdi
    r11 = t98;

    // 0x140efc125: xor rcx, r11
    rcx = t99;

    // 0x140efc128: imul r8, r12
    r8 = t100;

    // 0x140efc12c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2994;

    // 0x140efc136: mov r11, qword ptr [rbp - 0x78]
    r11 = v2983;

    // 0x140efc13d: lea rbx, [r14 + r8]
    rbx = t101;

    // 0x140efc141: add rbx, r9
    rbx = t102;

    // 0x140efc14e: sub rax, rbx
    rax = t103;

    // 0x140efc15d: or rcx, rdx
    rcx = t104;

    // 0x140efc160: sete sil
    rsi = t105;

    // 0x140efc171: mov r11, r13
    r11 = v5999;

    // 0x140efc174: xor r11, r10
    r11 = t106;

    // 0x140efc177: imul r11, r10
    r11 = t107;

    // 0x140efc17b: mov rcx, r11
    rcx = v6265;

    // 0x140efc17e: shr rcx, 0x3c
    rcx = t108;

    // 0x140efc182: mov r15, r11
    r15 = v6265;

    // 0x140efc185: shr r15, 0x20
    r15 = t109;

    // 0x140efc189: shr r15, cl
    r15 = t110;

    // 0x140efc18c: xor r15, r11
    r15 = t111;

    // 0x140efc18f: imul r15, r10
    r15 = t112;

    // 0x140efc193: xor r15, rdi
    r15 = t113;

    // 0x140efc1ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4301;

    // 0x140efc1b7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4318;

    // 0x140efc1c3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4335;

    // 0x140efc1cf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4352;

    // 0x140efc1db: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4367;

    // 0x140efc1ed: sete r10b
    r10 = t114;

    // 0x140efc1fb: mov r15, r13
    r15 = v5999;

    // 0x140efc1fe: xor r15, rdx
    r15 = t115;

    // 0x140efc201: imul r15, rdx
    r15 = t116;

    // 0x140efc205: mov rcx, r15
    rcx = v6408;

    // 0x140efc208: shr rcx, 0x3c
    rcx = t117;

    // 0x140efc20c: mov r13, r15
    r13 = v6408;

    // 0x140efc20f: shr r13, 0x20
    r13 = t118;

    // 0x140efc213: shr r13, cl
    r13 = t119;

    // 0x140efc216: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4382;

    // 0x140efc225: xor r13, r15
    r13 = t120;

    // 0x140efc228: imul r13, rdx
    r13 = t121;

    // 0x140efc22c: xor r13, rdi
    r13 = t122;

    // 0x140efc233: mov rcx, r13
    rcx = v6463;

    // 0x140efc236: sub rcx, r9
    rcx = t123;

    // 0x140efc239: sub rcx, r14
    rcx = t124;

    // 0x140efc23c: sub rcx, r8
    rcx = t125;

    // 0x140efc23f: sub rcx, rax
    rcx = v6499;

    // 0x140efc24c: add rdx, rcx
    rdx = t126;

    // 0x140efc256: mov r15, qword ptr [rbp - 0x60]
    r15 = v4423;

    // 0x140efc25a: add rbx, r15
    rbx = t127;

    // 0x140efc25d: add rbx, rax
    rbx = v6536;

    // 0x140efc26a: add rax, rbx
    rax = t128;

    // 0x140efc271: mov r11, r10
    r11 = v6527;

    // 0x140efc274: add rax, rdx
    rax = v6554;

    // 0x140efc277: mov r8, rax
    r8 = v6568;

    // 0x140efc288: mov r9, r12
    r9 = v6188;

    // 0x140efc28e: mov rax, qword ptr [rbp - 0xe8]
    rax = v4436;

    // 0x140efc295: sub rax, rcx
    rax = t129;

    // 0x140efc2a2: add rsi, rax
    rsi = t130;

    // 0x140efc2b1: or rdx, r10
    rdx = v6527;

    // 0x140efc2b4: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2880;

    // 0x140efc2bb: mov r10, qword ptr [rbp - 0x18]
    r10 = v6221;

    // 0x140efc2bf: or rdi, r10
    rdi = v6640;

    // 0x140efc2c2: mov r14, qword ptr [rbp - 8]
    r14 = v5884;

    // 0x140efc2c6: or rdi, r14
    rdi = v6649;

    // 0x140efc2c9: or rdi, rdx
    rdi = v6651;

    // 0x140efc2cc: imul rdi, rsi
    rdi = t131;

    // 0x140efc2dd: add rsi, rdi
    rsi = t132;

    // 0x140efc2e0: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3391;

    // 0x140efc2f0: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2850;

    // 0x140efc2f7: mov rbx, rsi
    rbx = v6711;

    // 0x140efc2fa: or rbx, rdx
    rbx = v6713;

    // 0x140efc2fd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4449;

    // 0x140efc304: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6382;

    // 0x140efc30e: imul rcx, rbx
    rcx = v6726;

    // 0x140efc31a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4464;

    // 0x140efc321: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6367;

    // 0x140efc325: sub rcx, rdx
    rcx = t133;

    // 0x140efc328: imul rcx, rbx
    rcx = v6761;

    // 0x140efc32c: add rcx, rdx
    rcx = t134;

    // 0x140efc341: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3393;

    // 0x140efc35d: add rdi, rdx
    rdi = v6794;

    // 0x140efc360: sub rcx, rdx
    rcx = v6796;

    // 0x140efc36e: add rcx, rdi
    rcx = v6814;

    // 0x140efc383: mov r8, qword ptr [rbp - 0x100]
    r8 = v4490;

    // 0x140efc392: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4477;

    // 0x140efc3a6: or rax, r11
    rax = v6899;

    // 0x140efc3a9: imul rdi, rax
    rdi = v6882;

    // 0x140efc3ad: imul rax, r8
    rax = v6870;

    // 0x140efc3c7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3541;

    // 0x140efc3ce: mov rax, qword ptr [rbp - 0x110]
    rax = v4149;

    // 0x140efc3f2: add rax, qword ptr [rbp - 0x148]
    rax = t135;

    // 0x140efc403: add rdx, rax
    rdx = t136;

    // 0x140efc406: mov r13, qword ptr [rbp - 0x58]
    r13 = v4938;

    // 0x140efc40e: add rcx, r8
    rcx = v6959;

    // 0x140efc414: mov rax, rcx
    rax = v7022;

    // 0x140efc41a: add rdx, rax
    rdx = t137;

    // 0x140efc41d: mov rax, qword ptr [rbp - 0x120]
    rax = v4503;

    // 0x140efc424: mov rdi, rax
    rdi = v7048;

    // 0x140efc427: mov r11, qword ptr [rbp - 0x118]
    r11 = v4555;

    // 0x140efc431: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5173;

    // 0x140efc438: imul rdx, r9
    rdx = v7040;

    // 0x140efc43c: mov r15, rdx
    r15 = v7064;

    // 0x140efc457: add r12, rdx
    r12 = v7076;

    // 0x140efc45a: mov rsi, r9
    rsi = v7062;

    // 0x140efc45d: imul r12, r9
    r12 = v7078;

    // 0x140efc465: or rsi, r14
    rsi = t138;

    // 0x140efc468: mov r9, qword ptr [rbp - 0x20]
    r9 = v5373;

    // 0x140efc46c: or rsi, r9
    rsi = v7099;

    // 0x140efc46f: or rsi, r13
    rsi = v7108;

    // 0x140efc472: imul rsi, rdi
    rsi = t139;

    // 0x140efc476: add rsi, r11
    rsi = t140;

    // 0x140efc479: mov r11, qword ptr [rbp - 0x128]
    r11 = v4542;

    // 0x140efc480: imul edi, r11d, 0x590bf097
    rdi = t141;

    // 0x140efc491: imul rdi, r14
    rdi = t142;

    // 0x140efc499: sub rdi, rsi
    rdi = t143;

    // 0x140efc49c: mov r13, r10
    r13 = v6640;

    // 0x140efc4a3: sub rax, rsi
    rax = t144;

    // 0x140efc4a6: sub rax, rdi
    rax = v7165;

    // 0x140efc4a9: add rdi, rsi
    rdi = v7126;

    // 0x140efc4ac: mov r14, qword ptr [rbp - 0x98]
    r14 = v6566;

    // 0x140efc4b7: add rdi, rax
    rdi = v7181;

    // 0x140efc4ba: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3391;

    // 0x140efc4c8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4516;

    // 0x140efc4cc: mov rax, qword ptr [rbp - 0x30]
    rax = v6439;

    // 0x140efc4d0: sub rsi, rax
    rsi = t145;

    // 0x140efc4d3: imul rsi, rbx
    rsi = v7220;

    // 0x140efc4d7: add rsi, rax
    rsi = t146;

    // 0x140efc4e1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4529;

    // 0x140efc4e8: mov rax, qword ptr [rbp - 0x80]
    rax = v6337;

    // 0x140efc4ec: sub rsi, rax
    rsi = t147;

    // 0x140efc4ef: imul rsi, rbx
    rsi = v7255;

    // 0x140efc4f3: add rsi, rax
    rsi = t148;

    // 0x140efc4fd: mov rax, qword ptr [rbp - 0x40]
    rax = v6352;

    // 0x140efc501: sub rax, r11
    rax = t149;

    // 0x140efc512: imul rsi, r11
    rsi = t150;

    // 0x140efc516: lea rdi, [rax + r11]
    rdi = v7134;

    // 0x140efc51a: sub rsi, rax
    rsi = v7302;

    // 0x140efc521: mov r11, r14
    r11 = v7189;

    // 0x140efc524: add rsi, rdi
    rsi = v7306;

    // 0x140efc53c: mov rax, r15
    rax = v7068;

    // 0x140efc53f: sub rcx, r15
    rcx = t151;

    // 0x140efc542: add rsi, rcx
    rsi = t152;

    // 0x140efc549: mov rdi, rcx
    rdi = v7353;

    // 0x140efc54c: sub rdi, rsi
    rdi = v7373;

    // 0x140efc54f: mov rbx, rdi
    rbx = v7375;

    // 0x140efc552: mov r9, qword ptr [rbp - 0x60]
    r9 = v4423;

    // 0x140efc556: sub rbx, r9
    rbx = t153;

    // 0x140efc563: add r14, rbx
    r14 = t154;

    // 0x140efc566: imul r14, qword ptr [rbp - 8]
    r14 = t155;

    // 0x140efc56b: sub rdi, r14
    rdi = t156;

    // 0x140efc578: add rbx, rdi
    rbx = t157;

    // 0x140efc57b: add rcx, qword ptr [rbp - 0x38]
    rcx = t158;

    // 0x140efc583: sub rcx, rsi
    rcx = v7427;

    // 0x140efc586: sub rcx, r14
    rcx = t159;

    // 0x140efc589: sub rcx, rbx
    rcx = v7447;

    // 0x140efc596: add rdi, rcx
    rdi = t160;

    // 0x140efc599: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3541;

    // 0x140efc5ad: add r8, rcx
    r8 = v7475;

    // 0x140efc5b3: add r8, rax
    r8 = t161;

    // 0x140efc5b6: add r8, rsi
    r8 = v7501;

    // 0x140efc5b9: add r8, r14
    r8 = t162;

    // 0x140efc5bc: add r8, rbx
    r8 = v7517;

    // 0x140efc5c3: add r8, rdi
    r8 = v7525;

    // 0x140efc5cd: mov esi, dword ptr [rbp - 0x70]
    rsi = t163;

    // 0x140efc5d0: and esi, dword ptr [rbp - 0xb0]
    rsi = t164;

    // 0x140efc5d6: mov ebx, dword ptr [rbp - 0xc]
    rbx = t165;

    // 0x140efc5d9: and ebx, dword ptr [rbp - 0xd8]
    rbx = t166;

    // 0x140efc5df: and ebx, esi
    rbx = t167;

    // 0x140efc5e1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2994;

    // 0x140efc5f7: imul esi, ebx
    rsi = t168;

    // 0x140efc5fa: add esi, r8d
    rsi = t169;

    // 0x140efc5fd: add esi, 0x538a939
    rsi = t170;

    // 0x140efc61b: imul esi, ebx
    rsi = t171;

    // 0x140efc61e: add esi, ecx
    rsi = t172;

    // 0x140efc632: imul esi, ebx
    rsi = t173;

    // 0x140efc635: add esi, ecx
    rsi = t174;

    // 0x140efc64b: add rcx, qword ptr [rbp - 0xa8]
    rcx = t175;

    // 0x140efc688: sub rdx, rsi
    rdx = v7762;

    // 0x140efc698: imul rdi, qword ptr [rbp - 0x28]
    rdi = v7794;

    // 0x140efc6ad: imul r8, qword ptr [rbp - 8]
    r8 = t176;

    // 0x140efc6b2: or r11, qword ptr [rbp - 0x18]
    r11 = v6221;

    // 0x140efc6b6: sub rdx, r8
    rdx = t177;

    // 0x140efc6c3: add r9, rdx
    r9 = t178;

    // 0x140efc6ca: add rcx, qword ptr [rbp - 0xc8]
    rcx = v3541;

    // 0x140efc6d4: add rcx, rsi
    rcx = v7865;

    // 0x140efc6da: add rcx, r8
    rcx = t179;

    // 0x140efc6dd: add rcx, r9
    rcx = v7889;

    // 0x140efc6ea: add rax, rcx
    rax = t180;

    // 0x140efc6ed: add rax, qword ptr [rbp - 0x48]
    rax = t181;

    // 0x140efc6f1: mov r12, r10
    r12 = v7203;

    // 0x140efc6fb: pop rbp
    rbp = v2057;

    // 0x14049f7e4: mov rsp, r12
    rsp = v7923;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6679;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6738;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6773;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7195;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7232;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7267;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7322;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400193c7: mov r8, rcx
    r8 = v7951;

    // 0x1400193d4: mov rdx, rcx
    rdx = v7951;

    // 0x1400193d7: imul rdx, rax
    rdx = t182;

    // 0x1400193db: mov rdi, rdx
    rdi = v8067;

    // 0x1400193de: shr rdi, 0x20
    rdi = t183;

    // 0x1400193e2: mov rcx, rdx
    rcx = v8067;

    // 0x1400193e5: shr rcx, 0x3c
    rcx = t184;

    // 0x1400193e9: shr rdi, cl
    rdi = t185;

    // 0x1400193ec: xor rdi, rdx
    rdi = t186;

    // 0x1400193ef: imul rdi, rax
    rdi = t187;

    // 0x1400193f3: xor rdi, r8
    rdi = t188;

    // 0x1400193f6: imul esi, edi, 0x1644695a
    rsi = t189;

    // 0x1400193fc: xor esi, 0xdbd5b1d3
    rsi = t190;

    // 0x14001940c: imul rcx, rdi
    rcx = t191;

    // 0x140019417: neg rcx
    rcx = t192;

    // 0x14001941c: lock cmpxchg dword ptr [rdx + rcx], esi
    rax = v8143;

    // 0x140019431: imul rax, rdi
    rax = t193;

    // 0x14001943c: neg rax
    rax = t194;

    // 0x14001944c: imul rax, rdi
    rax = t195;

    // 0x140019457: neg rax
    rax = t196;

    // 0x14001946c: imul rax, rdi
    rax = t197;

    // 0x140019477: neg rax
    rax = t198;

    // 0x14001948b: imul rax, rdi
    rax = t199;

    // 0x140019496: neg rax
    rax = t200;

    // 0x1400194a7: imul rax, rdi
    rax = t201;

    // 0x1400194b2: neg rax
    rax = t202;

    // 0x1400194c3: imul rax, rdi
    rax = t203;

    // 0x1400194d1: xor r8, r9
    r8 = t204;

    // 0x1400194d4: xor r8, rax
    r8 = t205;

    // 0x1400194f2: imul rax, rdi
    rax = t206;

    // 0x1400194fd: sub r10, rax
    r10 = t207;

    // 0x14014ff78: mov rsi, r8
    rsi = v8294;

    // 0x14014ff7b: mov rax, rcx
    rax = v8310;

    // 0x14014ff88: mov r10, rsi
    r10 = v8401;

    // 0x14014ff8b: imul r10, r8
    r10 = t208;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8409;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t209;

    // 0x14014ff96: mov rcx, r10
    rcx = v8409;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t210;

    // 0x14014ff9d: shr rbx, cl
    rbx = t211;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8277;

    // 0x14014ffa3: xor rbx, r10
    rbx = t212;

    // 0x14014ffa6: imul rbx, r8
    rbx = t213;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t214;

    // 0x14014ffb1: or rax, r9
    rax = v8303;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t215;

    // 0x14014ffc9: neg rcx
    rcx = t216;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t217;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t218;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t219;

    // 0x14014fff8: imul rdx, rbx
    rdx = t220;

    // 0x140150003: sub r9, rdx
    r9 = t221;

    // 0x140150006: mov rdx, rax
    rdx = v8465;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef50;

    // 0x140097d91: mov r9, rdx
    r9 = v8528;

    // 0x140097d94: mov rax, rcx
    rax = v8505;

    // 0x140097da1: mov r10, rcx
    r10 = v8505;

    // 0x140097da4: imul r10, rdx
    r10 = t222;

    // 0x140097da8: mov rsi, r10
    rsi = v8586;

    // 0x140097dab: shr rsi, 0x20
    rsi = t223;

    // 0x140097daf: mov rcx, r10
    rcx = v8586;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t224;

    // 0x140097db6: shr rsi, cl
    rsi = t225;

    // 0x140097db9: xor rsi, r10
    rsi = t226;

    // 0x140097dbc: imul rsi, rdx
    rsi = t227;

    // 0x140097dc0: xor rsi, rax
    rsi = t228;

    // 0x140097dcd: imul rax, rsi
    rax = t229;

    // 0x140097ddb: xor rcx, rax
    rcx = t230;

    // 0x140097de8: imul rax, rsi
    rax = t231;

    // 0x140097df6: xor r11, rax
    r11 = t232;

    // 0x140097e03: imul rax, rsi
    rax = t233;

    // 0x140097e11: xor rsi, rax
    rsi = t234;

    // 0x140097e14: mov r10, rcx
    r10 = v8641;

    // 0x140097e1c: mov rax, r10
    rax = v8678;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x140468659: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411c60e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411c60ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1411c6100: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1411c6112: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1411c6127: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140efb5f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140efb616: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x92bbd40fa34bd997;

    // 0x140efb61c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2850;

    // 0x140efb62f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1c7c4d3d063d5ceb;

    // 0x140efb635: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2880;

    // 0x140efb648: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3adc93da0cce52a6;

    // 0x140efb65c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t319;
    *(uint8_t*)0x7fff001fecee = t320;
    *(uint8_t*)0x7fff001feced = t321;
    *(uint8_t*)0x7fff001fecec = t322;
    *(uint8_t*)0x7fff001feceb = t323;
    *(uint8_t*)0x7fff001fecea = t324;
    *(uint8_t*)0x7fff001fece9 = t325;
    *(uint64_t*)0x7fff001fece8 = v2919;

    // 0x140efb66f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1c7c4d3d063d5cec;

    // 0x140efb678: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2951;

    // 0x140efb68c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x92bbd40fa34bd998;

    // 0x140efb6c4: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3026;

    // 0x140efb6f4: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x2327c2d6;

    // 0x140efb6fb: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3092;

    // 0x140efb71e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x69;
    *(uint8_t*)0x7fff001fedae = 0xd3;
    *(uint8_t*)0x7fff001fedad = 0xc4;
    *(uint8_t*)0x7fff001fedac = 0xb7;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0x18;
    *(uint8_t*)0x7fff001feda9 = 0xbd;
    *(uint64_t*)0x7fff001feda8 = v3125;

    // 0x140efb729: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3144;

    // 0x140efb74a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t326;
    *(uint8_t*)0x7fff001fedd6 = t327;
    *(uint8_t*)0x7fff001fedd5 = t328;
    *(uint8_t*)0x7fff001fedd4 = t329;
    *(uint8_t*)0x7fff001fedd3 = t330;
    *(uint8_t*)0x7fff001fedd2 = t331;
    *(uint8_t*)0x7fff001fedd1 = t332;
    *(uint64_t*)0x7fff001fedd0 = v3182;

    // 0x140efb76b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t333;
    *(uint8_t*)0x7fff001fede6 = t334;
    *(uint8_t*)0x7fff001fede5 = t335;
    *(uint8_t*)0x7fff001fede4 = t336;
    *(uint8_t*)0x7fff001fede3 = t337;
    *(uint8_t*)0x7fff001fede2 = t338;
    *(uint8_t*)0x7fff001fede1 = t339;
    *(uint64_t*)0x7fff001fede0 = v3220;

    // 0x140efb78c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t340;
    *(uint8_t*)0x7fff001fed7e = t341;
    *(uint8_t*)0x7fff001fed7d = t342;
    *(uint8_t*)0x7fff001fed7c = t343;
    *(uint8_t*)0x7fff001fed7b = t344;
    *(uint8_t*)0x7fff001fed7a = t345;
    *(uint8_t*)0x7fff001fed79 = t346;
    *(uint64_t*)0x7fff001fed78 = v3258;

    // 0x140efb7b0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t347;
    *(uint8_t*)0x7fff001fee16 = t348;
    *(uint8_t*)0x7fff001fee15 = t349;
    *(uint8_t*)0x7fff001fee14 = t350;
    *(uint8_t*)0x7fff001fee13 = t351;
    *(uint8_t*)0x7fff001fee12 = t352;
    *(uint8_t*)0x7fff001fee11 = t353;
    *(uint64_t*)0x7fff001fee10 = v3296;

    // 0x140efb7d1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v3334;

    // 0x140efb7f2: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t361;
    *(uint8_t*)0x7fff001fee1e = t362;
    *(uint8_t*)0x7fff001fee1d = t363;
    *(uint8_t*)0x7fff001fee1c = t364;
    *(uint8_t*)0x7fff001fee1b = t365;
    *(uint8_t*)0x7fff001fee1a = t366;
    *(uint8_t*)0x7fff001fee19 = t367;
    *(uint64_t*)0x7fff001fee18 = v3372;

    // 0x140efb800: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v3393;

    // 0x140efb82b: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3441;

    // 0x140efb84f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2e = t369;
    *(uint8_t*)0x7fff001fee2d = t370;
    *(uint8_t*)0x7fff001fee2c = t371;
    *(uint8_t*)0x7fff001fee2b = t372;
    *(uint8_t*)0x7fff001fee2a = t373;
    *(uint8_t*)0x7fff001fee29 = t374;
    *(uint64_t*)0x7fff001fee28 = v3483;

    // 0x140efb86d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x9a;
    *(uint8_t*)0x7fff001fed56 = 0x2c;
    *(uint8_t*)0x7fff001fed55 = 0x2d;
    *(uint8_t*)0x7fff001fed54 = 0x2b;
    *(uint8_t*)0x7fff001fed53 = 0x2c;
    *(uint8_t*)0x7fff001fed52 = 0xe7;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3513;

    // 0x140efb888: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3391;

    // 0x140efb88f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3541;

    // 0x140efb8c0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v3613;

    // 0x140efb8ce: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3634;

    // 0x140efb8f2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v3668;

    // 0x140efb913: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3706;

    // 0x140efb934: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3744;

    // 0x140efb955: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3782;

    // 0x140efba99: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xe;
    *(uint8_t*)0x7fff001fed26 = 0x13;
    *(uint8_t*)0x7fff001fed25 = 0x20;
    *(uint8_t*)0x7fff001fed24 = 0x11;
    *(uint8_t*)0x7fff001fed23 = 0x58;
    *(uint8_t*)0x7fff001fed22 = 0x26;
    *(uint8_t*)0x7fff001fed21 = 0x40;
    *(uint64_t*)0x7fff001fed20 = v4149;

    // 0x140efbab4: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2983;

    // 0x140efbad7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4214;

    // 0x140efbae3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4231;

    // 0x140efbaef: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4248;

    // 0x140efbafa: add qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = 0x7fff001ff008;

    // 0x140efbb06: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4284;

    // 0x140efbb12: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4301;

    // 0x140efbb1e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4318;

    // 0x140efbb2a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4335;

    // 0x140efbb36: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4352;

    // 0x140efbb3e: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4367;

    // 0x140efbb49: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4382;

    // 0x140efbb6c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x82;
    *(uint8_t*)0x7fff001fedd6 = 0xb5;
    *(uint8_t*)0x7fff001fedd5 = 0xb3;
    *(uint8_t*)0x7fff001fedd4 = 0x9c;
    *(uint8_t*)0x7fff001fedd3 = 0xb2;
    *(uint8_t*)0x7fff001fedd2 = 0xcf;
    *(uint8_t*)0x7fff001fedd1 = 0x13;
    *(uint64_t*)0x7fff001fedd0 = v4423;

    // 0x140efbb74: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t382;
    *(uint8_t*)0x7fff001fed4e = t383;
    *(uint8_t*)0x7fff001fed4d = t384;
    *(uint8_t*)0x7fff001fed4c = t385;
    *(uint8_t*)0x7fff001fed4b = t386;
    *(uint8_t*)0x7fff001fed4a = t387;
    *(uint8_t*)0x7fff001fed49 = t388;
    *(uint64_t*)0x7fff001fed48 = v4436;

    // 0x140efbb7f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v4449;

    // 0x140efbb91: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t389;
    *(uint8_t*)0x7fff001fed3e = t390;
    *(uint8_t*)0x7fff001fed3d = t391;
    *(uint8_t*)0x7fff001fed3c = t392;
    *(uint8_t*)0x7fff001fed3b = t393;
    *(uint8_t*)0x7fff001fed3a = t394;
    *(uint8_t*)0x7fff001fed39 = t395;
    *(uint64_t*)0x7fff001fed38 = v4464;

    // 0x140efbb9f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4477;

    // 0x140efbbad: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4490;

    // 0x140efbbbb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4503;

    // 0x140efbbc9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t396;
    *(uint8_t*)0x7fff001fede6 = t397;
    *(uint8_t*)0x7fff001fede5 = t398;
    *(uint8_t*)0x7fff001fede4 = t399;
    *(uint8_t*)0x7fff001fede3 = t400;
    *(uint8_t*)0x7fff001fede2 = t401;
    *(uint8_t*)0x7fff001fede1 = t402;
    *(uint64_t*)0x7fff001fede0 = v4516;

    // 0x140efbbd4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t403;
    *(uint8_t*)0x7fff001fed7e = t404;
    *(uint8_t*)0x7fff001fed7d = t405;
    *(uint8_t*)0x7fff001fed7c = t406;
    *(uint8_t*)0x7fff001fed7b = t407;
    *(uint8_t*)0x7fff001fed7a = t408;
    *(uint8_t*)0x7fff001fed79 = t409;
    *(uint64_t*)0x7fff001fed78 = v4529;

    // 0x140efbbe2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v4542;

    // 0x140efbbf0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb9;
    *(uint8_t*)0x7fff001fed1e = 0xb8;
    *(uint8_t*)0x7fff001fed1d = 0x63;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0x2f;
    *(uint8_t*)0x7fff001fed1a = 0x6;
    *(uint8_t*)0x7fff001fed19 = 0x9c;
    *(uint64_t*)0x7fff001fed18 = v4555;

    // 0x140efbc61: mov qword ptr [r11 + r13], rcx
    *(uint64_t*)0x7fff001fecd0 = v4690;

    // 0x140efbd2e: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4938;

    // 0x140efbde9: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x77;
    *(uint8_t*)0x7fff001fed66 = 0xcf;
    *(uint8_t*)0x7fff001fed65 = 0x2b;
    *(uint8_t*)0x7fff001fed64 = 0xe2;
    *(uint8_t*)0x7fff001fed63 = 0x87;
    *(uint8_t*)0x7fff001fed62 = 0xec;
    *(uint8_t*)0x7fff001fed61 = 0x88;
    *(uint64_t*)0x7fff001fed60 = v2994;

    // 0x140efbdf7: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5173;

    // 0x140efbe56: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x69;
    *(uint8_t*)0x7fff001fecd6 = 0xd3;
    *(uint8_t*)0x7fff001fecd5 = 0xc4;
    *(uint8_t*)0x7fff001fecd4 = 0xb7;
    *(uint128_t*)0x7fff001fecd0 = 0x69d3c4b75318bd66;

    // 0x140efbe62: mov dword ptr [r13 + r11], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x23;
    *(uint8_t*)0x7fff001fecd2 = 0x27;
    *(uint8_t*)0x7fff001fecd1 = 0xc2;
    *(uint32_t*)0x7fff001fecd0 = 0x2327c2d6;

    // 0x140efbe81: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9e9cf812beeb72cd;

    // 0x140efbe96: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5373;

    // 0x140efbec6: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xcb;
    *(uint8_t*)0x7fff001fedce = 0xf1;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x3;
    *(uint8_t*)0x7fff001fedcb = 0x84;
    *(uint8_t*)0x7fff001fedca = 0xf6;
    *(uint8_t*)0x7fff001fedc9 = 0x15;
    *(uint64_t*)0x7fff001fedc8 = v5442;

    // 0x140efbf5c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5623;

    // 0x140efbf73: cmp rdi, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x140efbf79: mov ebx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x140efbf7b: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint32_t*)0x7fff001fee24 = t418;

    // 0x140efbfb2: mov qword ptr [r10 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x93;
    *(uint64_t*)0x7fff001ff008 = v5720;

    // 0x140efbfcc: cmp rdi, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x140efbfd2: mov r10d, edx
    *(bytes<0>*)<sym> = t421;

    // 0x140efbfd5: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = t421;

    // 0x140efc011: cmp rdi, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x140efc01c: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t423;

    // 0x140efc027: mov r12d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x140efc02a: and r12d, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x140efc02d: movzx ecx, cl
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x140efc030: and r12d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x140efc033: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t428;
    *(uint8_t*)0x7fff001fee2e = t429;
    *(uint8_t*)0x7fff001fee2d = t430;
    *(uint8_t*)0x7fff001fee2c = t431;
    *(uint8_t*)0x7fff001fee2b = t432;
    *(uint8_t*)0x7fff001fee2a = t433;
    *(uint8_t*)0x7fff001fee29 = t434;
    *(uint64_t*)0x7fff001fee28 = v5884;

    // 0x140efc063: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t435;
    *(uint8_t*)0x7fff001fed8e = t436;
    *(uint8_t*)0x7fff001fed8d = t437;
    *(uint8_t*)0x7fff001fed8c = t438;
    *(uint8_t*)0x7fff001fed8b = t439;
    *(uint8_t*)0x7fff001fed8a = t440;
    *(uint8_t*)0x7fff001fed89 = t441;
    *(uint64_t*)0x7fff001fed88 = v5951;

    // 0x140efc155: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6221;

    // 0x140efc1a3: cmp r15, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x140efc1bf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x69;
    *(uint8_t*)0x7fff001fedb6 = 0xd3;
    *(uint8_t*)0x7fff001fedb5 = 0xc4;
    *(uint8_t*)0x7fff001fedb4 = 0xb7;
    *(uint8_t*)0x7fff001fedb3 = 0x23;
    *(uint8_t*)0x7fff001fedb2 = 0x27;
    *(uint8_t*)0x7fff001fedb1 = 0xc2;
    *(uint64_t*)0x7fff001fedb0 = v6337;

    // 0x140efc1cb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x69;
    *(uint8_t*)0x7fff001fedf6 = 0xd3;
    *(uint8_t*)0x7fff001fedf5 = 0xc4;
    *(uint8_t*)0x7fff001fedf4 = 0xb7;
    *(uint8_t*)0x7fff001fedf3 = 0x23;
    *(uint8_t*)0x7fff001fedf2 = 0x27;
    *(uint8_t*)0x7fff001fedf1 = 0xc2;
    *(uint64_t*)0x7fff001fedf0 = v6352;

    // 0x140efc1d7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x69;
    *(uint8_t*)0x7fff001fedbe = 0xd3;
    *(uint8_t*)0x7fff001fedbd = 0xc4;
    *(uint8_t*)0x7fff001fedbc = 0xb7;
    *(uint8_t*)0x7fff001fedbb = 0x23;
    *(uint8_t*)0x7fff001fedba = 0x27;
    *(uint8_t*)0x7fff001fedb9 = 0xc2;
    *(uint64_t*)0x7fff001fedb8 = v6367;

    // 0x140efc1e6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x69;
    *(uint8_t*)0x7fff001feda6 = 0xd3;
    *(uint8_t*)0x7fff001feda5 = 0xc4;
    *(uint8_t*)0x7fff001feda4 = 0xb7;
    *(uint8_t*)0x7fff001feda3 = 0x23;
    *(uint8_t*)0x7fff001feda2 = 0x27;
    *(uint8_t*)0x7fff001feda1 = 0xc2;
    *(uint64_t*)0x7fff001feda0 = v6382;

    // 0x140efc221: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x69;
    *(uint8_t*)0x7fff001fee06 = 0xd3;
    *(uint8_t*)0x7fff001fee05 = 0xc4;
    *(uint8_t*)0x7fff001fee04 = 0xb7;
    *(uint8_t*)0x7fff001fee03 = 0x23;
    *(uint8_t*)0x7fff001fee02 = 0x27;
    *(uint8_t*)0x7fff001fee01 = 0xc2;
    *(uint64_t*)0x7fff001fee00 = v6439;

    // 0x140efc22f: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t443;
    *(uint8_t*)0x7fff001fedfe = t444;
    *(uint8_t*)0x7fff001fedfd = t445;
    *(uint8_t*)0x7fff001fedfc = t446;
    *(uint8_t*)0x7fff001fedfb = t447;
    *(uint8_t*)0x7fff001fedfa = t448;
    *(uint8_t*)0x7fff001fedf9 = t449;
    *(uint64_t*)0x7fff001fedf8 = v6463;

    // 0x140efc27a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v6568;

    // 0x140efc2e7: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t457;
    *(uint8_t*)0x7fff001fee46 = t458;
    *(uint8_t*)0x7fff001fee45 = t459;
    *(uint8_t*)0x7fff001fee44 = t460;
    *(uint8_t*)0x7fff001fee43 = t461;
    *(uint8_t*)0x7fff001fee42 = t462;
    *(uint8_t*)0x7fff001fee41 = t463;
    *(uint64_t*)0x7fff001fee40 = v6576;

    // 0x140efc2eb: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v6679;

    // 0x140efc315: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6738;

    // 0x140efc32f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
    *(uint64_t*)0x7fff001feec8 = v6773;

    // 0x140efc363: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6566;

    // 0x140efc371: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6845;

    // 0x140efc3b7: mov qword ptr [r12 + 0xe0], rdi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6929;

    // 0x140efc3bf: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6921;

    // 0x140efc480: imul edi, r11d, 0x590bf097
    *(bytes<0>*)<sym> = t478;

    // 0x140efc4c1: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t479;
    *(uint8_t*)0x7fff001fef36 = t480;
    *(uint8_t*)0x7fff001fef35 = t481;
    *(uint8_t*)0x7fff001fef34 = t482;
    *(uint8_t*)0x7fff001fef33 = t483;
    *(uint8_t*)0x7fff001fef32 = t484;
    *(uint8_t*)0x7fff001fef31 = t485;
    *(uint64_t*)0x7fff001fef30 = v7195;

    // 0x140efc4da: mov qword ptr [r10 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t486;
    *(uint8_t*)0x7fff001fef3e = t487;
    *(uint8_t*)0x7fff001fef3d = t488;
    *(uint8_t*)0x7fff001fef3c = t489;
    *(uint8_t*)0x7fff001fef3b = t490;
    *(uint8_t*)0x7fff001fef3a = t491;
    *(uint8_t*)0x7fff001fef39 = t492;
    *(uint64_t*)0x7fff001fef38 = v7232;

    // 0x140efc4f6: mov qword ptr [r10 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t493;
    *(uint8_t*)0x7fff001fef96 = t494;
    *(uint8_t*)0x7fff001fef95 = t495;
    *(uint8_t*)0x7fff001fef94 = t496;
    *(uint8_t*)0x7fff001fef93 = t497;
    *(uint8_t*)0x7fff001fef92 = t498;
    *(uint8_t*)0x7fff001fef91 = t499;
    *(uint64_t*)0x7fff001fef90 = v7267;

    // 0x140efc527: mov qword ptr [r10 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t500;
    *(uint8_t*)0x7fff001fef9e = t501;
    *(uint8_t*)0x7fff001fef9d = t502;
    *(uint8_t*)0x7fff001fef9c = t503;
    *(uint8_t*)0x7fff001fef9b = t504;
    *(uint8_t*)0x7fff001fef9a = t505;
    *(uint8_t*)0x7fff001fef99 = t506;
    *(uint64_t*)0x7fff001fef98 = v7322;

    // 0x140efc5c6: mov qword ptr [r10 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v7537;

    // 0x140efc5cd: mov esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t421;

    // 0x140efc5d0: and esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t514;

    // 0x140efc5d6: mov ebx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t418;

    // 0x140efc5d9: and ebx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t515;

    // 0x140efc5df: and ebx, esi
    *(bytes<0>*)<sym> = t516;

    // 0x140efc5f7: imul esi, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x140efc5fa: add esi, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x140efc5fd: add esi, 0x538a939
    *(bytes<0>*)<sym> = t519;

    // 0x140efc603: mov dword ptr [r10 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = t520;
    *(uint8_t*)0x7fff001fefe2 = t521;
    *(uint8_t*)0x7fff001fefe1 = t522;
    *(uint32_t*)0x7fff001fefe0 = v7619;

    // 0x140efc61b: imul esi, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x140efc61e: add esi, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x140efc620: mov dword ptr [r10 + 0x1a4], esi
    *(uint8_t*)0x7fff001fefe7 = t525;
    *(uint8_t*)0x7fff001fefe6 = t526;
    *(uint8_t*)0x7fff001fefe5 = t527;
    *(uint8_t*)0x7fff001fefe4 = t528;
    *(uint32_t*)0x7fff001fefe4 = v7666;

    // 0x140efc632: imul esi, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x140efc635: add esi, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x140efc637: mov dword ptr [r10 + 0x1a8], esi
    *(uint8_t*)0x7fff001fefeb = t531;
    *(uint8_t*)0x7fff001fefea = t532;
    *(uint8_t*)0x7fff001fefe9 = t533;
    *(uint32_t*)0x7fff001fefe8 = v7704;

    // 0x140efc652: mov dword ptr [r10 + 0x1ac], 0x2b9b66da
    *(uint32_t*)0x7fff001fefec = 0x2b9b66da;

    // 0x140efc65d: mov qword ptr [r10 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t534;
    *(uint8_t*)0x7fff001feff6 = t535;
    *(uint8_t*)0x7fff001feff5 = t536;
    *(uint8_t*)0x7fff001feff4 = t537;
    *(uint8_t*)0x7fff001feff3 = t538;
    *(uint8_t*)0x7fff001feff2 = t539;
    *(uint8_t*)0x7fff001feff1 = t540;
    *(uint64_t*)0x7fff001feff0 = v7730;

    // 0x14049f7e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14049f7ec;

    // 0x14049f7f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x14049f7f8;

    // 0x1400193c1: push rsi
    *(uint8_t*)0x7fff001feff7 = t541;
    *(uint8_t*)0x7fff001feff6 = t542;
    *(uint8_t*)0x7fff001feff5 = t543;
    *(uint8_t*)0x7fff001feff4 = t544;
    *(uint8_t*)0x7fff001feff3 = t545;
    *(uint8_t*)0x7fff001feff2 = t546;
    *(uint8_t*)0x7fff001feff1 = t547;
    *(uint64_t*)0x7fff001feff0 = v7971;

    // 0x1400193c2: push rdi
    *(uint8_t*)0x7fff001fefef = t548;
    *(uint8_t*)0x7fff001fefee = t549;
    *(uint8_t*)0x7fff001fefed = t550;
    *(uint8_t*)0x7fff001fefec = t551;
    *(uint8_t*)0x7fff001fefeb = t552;
    *(uint8_t*)0x7fff001fefea = t553;
    *(uint8_t*)0x7fff001fefe9 = t554;
    *(uint64_t*)0x7fff001fefe8 = v8003;

    // 0x1400193f6: imul esi, edi, 0x1644695a
    *(bytes<0>*)<sym> = t555;

    // 0x1400193fc: xor esi, 0xdbd5b1d3
    *(bytes<0>*)<sym> = t556;

    // 0x14001941c: lock cmpxchg dword ptr [rdx + rcx], esi
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v8119;
    *(bytes<0>*)<sym> = v8143;
    *(bytes<0>*)<sym> = 0x0;
    *(bytes<0>*)<sym> = v8143;
    *(uint8_t*)0x140329497 = t557;
    *(uint8_t*)0x140329496 = t558;
    *(uint8_t*)0x140329495 = t559;
    *(uint8_t*)0x140329494 = t560;
    *(uint32_t*)0x140329494 = v8119;

    // 0x14001943f: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x14032949b = t557;
    *(uint8_t*)0x14032949a = t558;
    *(uint8_t*)0x140329499 = t559;
    *(uint8_t*)0x140329498 = t560;
    *(uint32_t*)0x140329498 = v8119;

    // 0x14001945a: mov qword ptr [rcx + rax], 0
    *(uint8_t*)0x1403294a7 = 0x0;
    *(uint8_t*)0x1403294a6 = 0x0;
    *(uint8_t*)0x1403294a5 = 0x0;
    *(uint8_t*)0x1403294a4 = 0x0;
    *(uint8_t*)0x1403294a3 = 0x0;
    *(uint8_t*)0x1403294a2 = 0x0;
    *(uint8_t*)0x1403294a1 = 0x0;
    *(uint64_t*)0x1403294a0 = 0x0;

    // 0x14001947a: mov dword ptr [rcx + rax], 0
    *(uint8_t*)0x1403294ab = 0x0;
    *(uint8_t*)0x1403294aa = 0x0;
    *(uint8_t*)0x1403294a9 = 0x0;
    *(uint8_t*)0x1403294a8 = 0x0;
    *(uint32_t*)0x1403294a8 = 0x0;

    // 0x140019500: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x95;
    *(uint64_t*)0x7fff001fefb8 = 0x140019503;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v7963;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefaf = t568;
    *(uint8_t*)0x7fff001fefae = t569;
    *(uint8_t*)0x7fff001fefad = t570;
    *(uint8_t*)0x7fff001fefac = t571;
    *(uint8_t*)0x7fff001fefab = t557;
    *(uint8_t*)0x7fff001fefaa = t558;
    *(uint8_t*)0x7fff001fefa9 = t559;
    *(uint64_t*)0x7fff001fefa8 = v8120;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefa7 = t572;
    *(uint8_t*)0x7fff001fefa6 = t573;
    *(uint8_t*)0x7fff001fefa5 = t574;
    *(uint8_t*)0x7fff001fefa4 = t575;
    *(uint8_t*)0x7fff001fefa3 = t576;
    *(uint8_t*)0x7fff001fefa2 = t577;
    *(uint8_t*)0x7fff001fefa1 = t578;
    *(uint64_t*)0x7fff001fefa0 = v8107;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef9f = t579;
    *(uint8_t*)0x7fff001fef9e = t580;
    *(uint8_t*)0x7fff001fef9d = t581;
    *(uint8_t*)0x7fff001fef9c = t582;
    *(uint8_t*)0x7fff001fef9b = t583;
    *(uint8_t*)0x7fff001fef9a = t584;
    *(uint8_t*)0x7fff001fef99 = t585;
    *(uint64_t*)0x7fff001fef98 = v8001;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x15;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef67 = t586;
    *(uint8_t*)0x7fff001fef66 = t587;
    *(uint8_t*)0x7fff001fef65 = t588;
    *(uint8_t*)0x7fff001fef64 = t589;
    *(uint8_t*)0x7fff001fef63 = t590;
    *(uint8_t*)0x7fff001fef62 = t591;
    *(uint8_t*)0x7fff001fef61 = t592;
    *(uint64_t*)0x7fff001fef60 = v8401;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8438;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef57 = t593;
    *(uint8_t*)0x7fff001fef56 = t594;
    *(uint8_t*)0x7fff001fef55 = t595;
    *(uint8_t*)0x7fff001fef54 = t596;
    *(uint8_t*)0x7fff001fef53 = t597;
    *(uint8_t*)0x7fff001fef52 = t598;
    *(uint8_t*)0x7fff001fef51 = t599;
    *(uint64_t*)0x7fff001fef50 = v8451;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t600;
```
