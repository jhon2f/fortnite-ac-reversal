# Devirtualized pseudocode — chain driver_1403f92f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f92f8` |
| seed | `0x4e6c6deb83407040` |
| insns_emulated | `3738` |
| expected_insns | `6105` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef04` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1048 |
| raw mem_writes | 6598 |
| stmts after lifting | 2656 |
| constant-only writes before fold | 1648 |
| constant-only writes after fold  | 1648 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 962 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef06
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3165)
    t2 = zext<?>(v3206)
    t3 = (v3059 + v3262)
    t4 = -(v3271)
    t5 = (v3279 + v2782)
    t6 = (v3287 + 0xfffffffffffffe60)
    t7 = (v3303 + v3295)
    t8 = (v3269 - v2908)
    t9 = (v3333 + v3315)
   t10 = (v3341 + v3343)
   t11 = (v3262 + v3333)
   t12 = (v3680 + v3672)
   t13 = (v3682 + v3697)
   t14 = (v5364 ^ v5360)
   t15 = (v5366 * v5360)
   t16 = (v5377 >> 0x3c)
   t17 = (v5386 >> 0x20)
   t18 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t19 = (v5395 ^ v5373)
   t20 = (v5421 * v5360)
   t21 = (v5434 ^ v5432)
   t22 = (v5436 * v5432)
   t23 = (v5447 >> 0x3c)
   t24 = (v5456 >> 0x20)
   t25 = (v5458 >> (zext<64>(extract<7:0>(v5449)) & 0x3f))
   t26 = (v5465 ^ v5443)
   t27 = (v5483 ^ v5481)
   t28 = (v5487 * v5481)
   t29 = (v5498 >> 0x3c)
   t30 = (v5507 >> 0x20)
   t31 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
   t32 = (v5479 * v5432)
   t33 = (v5516 ^ v5494)
   t34 = (v5527 * v5481)
   t35 = (v5523 ^ v5428)
   t36 = (v5575 + v5557)
   t37 = (v5534 ^ v5428)
   t38 = concat(0x0, ((v5600 == 1) ? 0x1 : 0x0))
   t39 = (v5610 ^ v5608)
   t40 = (v5612 * v5608)
   t41 = (v5623 >> 0x3c)
   t42 = (v5632 >> 0x20)
   t43 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
   t44 = (v5641 ^ v5619)
   t45 = (v5648 * v5608)
   t46 = (v5655 ^ v5428)
   t47 = concat(0x0, ((v5681 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5685)
   t49 = (v5697 ^ v5695)
   t50 = (v5699 * v5695)
   t51 = (v5710 >> 0x3c)
   t52 = (v5719 >> 0x20)
   t53 = (v5721 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
   t54 = (v5728 ^ v5706)
   t55 = (v5735 * v5695)
   t56 = (v5742 ^ v5428)
   t57 = concat(extract<63:8>(v5753), (((v5681 == 1) ? 0x1 : 0x0) & ((v5600 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((v5777 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v5781)
   t60 = zext<?>(v5896)
   t61 = zext<?>(v5899)
   t62 = (v5577 * v5900)
   t63 = (v5942 - v5918)
   t64 = concat(extract<63:8>(v5782), 0x0)
   t65 = (v5952 + v5918)
   t66 = (v6204 - v6196)
   t67 = (v6214 + v6206)
   t68 = zext<?>(v6282)
   t69 = concat(extract<63:8>(v6283), 0x0)
   t70 = (v6275 - v6323)
   t71 = (v6352 + v6331)
   t72 = (v6339 + v6440)
   t73 = (v6472 - v6470)
   t74 = (v6510 - v6470)
   t75 = (v6568 + v6520)
   t76 = (v6926 * v6928)
   t77 = (v7007 | v5924)
   t78 = (v7009 | v6901)
   t79 = (v7050 * v7043)
   t80 = (v7056 + v7052)
   t81 = (v7066 - v6942)
   t82 = (v7143 - v6323)
   t83 = (v7150 - v6440)
   t84 = (v7186 + v7178)
   t85 = (v6470 + v2792)
   t86 = (v7220 + v7212)
   t87 = -(v7255)
   t88 = (v7279 * v7255)
   t89 = (v7255 + v7265)
   t90 = (v7271 - v7265)
   t91 = (v7281 - v7265)
   t92 = (v7371 * v7373)
   t93 = (v7375 - v7379)
   t94 = (v7393 * v7379)
   t95 = (v7369 * v7373)
   t96 = (v7550 * v7552)
   t97 = (v7581 * v7583)
   t98 = zext<?>(v7601)
   t99 = concat(extract<63:8>(v7602), (((v5777 == 1) ? 0x1 : 0x0) & ((v5600 == 1) ? 0x1 : 0x0)))
  t100 = zext<?>(v7612)
  t101 = zext<?>(v7615)
  t102 = zext<?>(v7618)
  t103 = concat(extract<63:8>(v7613), 0x0)
  t104 = zext<?>(v7734)
  t105 = zext<?>(v7749)
  t106 = (v7764 * v7757)
  t107 = (v7772 * v7770)
  t108 = extract<127:64>((zext<?>(v7772) * 0x519a7a48766e2962))
  t109 = (v7775 + v7766)
  t110 = (v7774 + v7787)
  t111 = ((v7797 + v7779) + zext<?>(v7791))
  t112 = (v7875 - v7882)
  t113 = (v7892 + v7884)
  t114 = (v7908 * v7882)
  t115 = (v7882 + v7904)
  t116 = (v7910 - v7904)
  t117 = -(v7914)
  t118 = (v7983 * v7757)
  t119 = (v7991 * v7989)
  t120 = extract<127:64>((zext<?>(v7991) * 0xfb476a2bdb1dcb48))
  t121 = (v7994 + v7985)
  t122 = (v7993 + v8006)
  t123 = ((v8016 + v7998) + zext<?>(v8010))
  t124 = (v8081 + v5557)
  t125 = (v8083 * v5900)
  t126 = (v8095 - v8091)
  t127 = (v8107 + v8091)
  t128 = (v8119 - v8111)
  t129 = (v8129 + v8121)
  t130 = (v8153 - v8145)
  t131 = (v8163 + v8155)
  t132 = (v8145 + v2792)
  t133 = (v8181 + v8173)
  t134 = (v8390 + v7234)
  t135 = (v8560 * v8558)
  t136 = (v8566 >> 0x20)
  t137 = (v8575 >> 0x3c)
  t138 = (v8568 >> (zext<64>(extract<7:0>(v8577)) & 0x3f))
  t139 = (v8584 ^ v8562)
  t140 = (v8591 * v8558)
  t141 = (v8598 ^ v8556)
  t142 = (v8609 * v8602)
  t143 = (v8615 ^ v8556)
  t144 = (v8617 ^ v8611)
  t145 = (v8631 * v8602)
  t146 = (v8637 ^ v8633)
  t147 = (v8646 * v8602)
  t148 = (v8652 - v8648)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v2805)
  t234 = extract<55:48>(v2805)
  t235 = extract<47:40>(v2805)
  t236 = extract<39:32>(v2805)
  t237 = extract<31:24>(v2805)
  t238 = extract<23:16>(v2805)
  t239 = extract<15:8>(v2805)
  t240 = extract<63:56>(v2818)
  t241 = extract<55:48>(v2818)
  t242 = extract<47:40>(v2818)
  t243 = extract<39:32>(v2818)
  t244 = extract<31:24>(v2818)
  t245 = extract<23:16>(v2818)
  t246 = extract<15:8>(v2818)
  t247 = extract<63:56>(v2949)
  t248 = extract<55:48>(v2949)
  t249 = extract<47:40>(v2949)
  t250 = extract<39:32>(v2949)
  t251 = extract<31:24>(v2949)
  t252 = extract<23:16>(v2949)
  t253 = extract<15:8>(v2949)
  t254 = extract<63:56>(v2968)
  t255 = extract<55:48>(v2968)
  t256 = extract<47:40>(v2968)
  t257 = extract<39:32>(v2968)
  t258 = extract<31:24>(v2968)
  t259 = extract<23:16>(v2968)
  t260 = extract<15:8>(v2968)
  t261 = extract<63:56>(v3020)
  t262 = extract<55:48>(v3020)
  t263 = extract<47:40>(v3020)
  t264 = extract<39:32>(v3020)
  t265 = extract<31:24>(v3020)
  t266 = extract<23:16>(v3020)
  t267 = extract<15:8>(v3020)
  t268 = extract<63:56>(v3046)
  t269 = extract<55:48>(v3046)
  t270 = extract<47:40>(v3046)
  t271 = extract<39:32>(v3046)
  t272 = extract<31:24>(v3046)
  t273 = extract<23:16>(v3046)
  t274 = extract<15:8>(v3046)
  t275 = extract<63:56>(v3061)
  t276 = extract<55:48>(v3061)
  t277 = extract<47:40>(v3061)
  t278 = extract<39:32>(v3061)
  t279 = extract<31:24>(v3061)
  t280 = extract<23:16>(v3061)
  t281 = extract<15:8>(v3061)
  t282 = extract<63:56>(v3100)
  t283 = extract<55:48>(v3100)
  t284 = extract<47:40>(v3100)
  t285 = extract<39:32>(v3100)
  t286 = extract<31:24>(v3100)
  t287 = extract<23:16>(v3100)
  t288 = extract<15:8>(v3100)
  t289 = (extract<31:0>(v2805) * 0x7487)
  t290 = extract<15:8>(v3165)
  t291 = extract<15:0>(v3165)
  t292 = (extract<31:0>(v3100) * 0x796b)
  t293 = extract<15:8>(v3206)
  t294 = extract<15:0>(v3206)
  t295 = extract<63:56>(v5557)
  t296 = extract<55:48>(v5557)
  t297 = extract<47:40>(v5557)
  t298 = extract<39:32>(v5557)
  t299 = extract<31:24>(v5557)
  t300 = extract<23:16>(v5557)
  t301 = extract<15:8>(v5557)
  t302 = (v5585 - v5592)
  t303 = (v5659 - v5666)
  t304 = extract<31:0>(v5683)
  t305 = (v5746 - v5762)
  t306 = extract<31:0>(v5779)
  t307 = ((v5777 == 1) ? 0x1 : 0x0)
  t308 = (((v5681 == 1) ? 0x1 : 0x0) & ((v5600 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v5895)
  t310 = (v5896 & v5781)
  t311 = extract<63:56>(v5900)
  t312 = extract<55:48>(v5900)
  t313 = extract<47:40>(v5900)
  t314 = extract<39:32>(v5900)
  t315 = extract<31:24>(v5899)
  t316 = extract<23:16>(v5899)
  t317 = extract<15:8>(v5899)
  t318 = extract<31:0>(v6047)
  t319 = extract<63:56>(v6323)
  t320 = extract<55:48>(v6323)
  t321 = extract<47:40>(v6323)
  t322 = extract<39:32>(v6323)
  t323 = extract<31:24>(v6323)
  t324 = extract<23:16>(v6323)
  t325 = extract<15:8>(v6323)
  t326 = extract<63:56>(v6440)
  t327 = extract<55:48>(v6440)
  t328 = extract<47:40>(v6440)
  t329 = extract<39:32>(v6440)
  t330 = extract<31:24>(v6440)
  t331 = extract<23:16>(v6440)
  t332 = extract<15:8>(v6440)
  t333 = extract<63:56>(v7234)
  t334 = extract<55:48>(v7234)
  t335 = extract<47:40>(v7234)
  t336 = extract<39:32>(v7234)
  t337 = extract<31:24>(v7234)
  t338 = extract<23:16>(v7234)
  t339 = extract<15:8>(v7234)
  t340 = extract<63:56>(v7337)
  t341 = extract<55:48>(v7337)
  t342 = extract<47:40>(v7337)
  t343 = extract<39:32>(v7337)
  t344 = extract<31:24>(v7337)
  t345 = extract<23:16>(v7337)
  t346 = extract<15:8>(v7337)
  t347 = extract<63:56>(v7419)
  t348 = extract<55:48>(v7419)
  t349 = extract<47:40>(v7419)
  t350 = extract<39:32>(v7419)
  t351 = extract<31:24>(v7419)
  t352 = extract<23:16>(v7419)
  t353 = extract<15:8>(v7419)
  t354 = extract<63:56>(v7442)
  t355 = extract<55:48>(v7442)
  t356 = extract<47:40>(v7442)
  t357 = extract<39:32>(v7442)
  t358 = extract<31:24>(v7442)
  t359 = extract<23:16>(v7442)
  t360 = extract<15:8>(v7442)
  t361 = extract<63:56>(v7469)
  t362 = extract<55:48>(v7469)
  t363 = extract<47:40>(v7469)
  t364 = extract<39:32>(v7469)
  t365 = extract<31:24>(v7469)
  t366 = extract<23:16>(v7469)
  t367 = extract<15:8>(v7469)
  t368 = extract<63:56>(v7520)
  t369 = extract<55:48>(v7520)
  t370 = extract<47:40>(v7520)
  t371 = extract<39:32>(v7520)
  t372 = extract<31:24>(v7520)
  t373 = extract<23:16>(v7520)
  t374 = extract<15:8>(v7520)
  t375 = extract<63:56>(v7562)
  t376 = extract<55:48>(v7562)
  t377 = extract<47:40>(v7562)
  t378 = extract<39:32>(v7562)
  t379 = extract<31:24>(v7562)
  t380 = extract<23:16>(v7562)
  t381 = extract<15:8>(v7562)
  t382 = (((v5777 == 1) ? 0x1 : 0x0) & ((v5600 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v7611)
  t384 = (v7615 & v7612)
  t385 = (0x1 | v7618)
  t386 = (v7734 | 0x1)
  t387 = extract<63:56>(v7593)
  t388 = extract<55:48>(v7593)
  t389 = extract<47:40>(v7593)
  t390 = extract<39:32>(v7593)
  t391 = extract<31:24>(v7593)
  t392 = extract<23:16>(v7593)
  t393 = extract<15:8>(v7593)
  t394 = extract<63:56>(v7964)
  t395 = extract<55:48>(v7964)
  t396 = extract<47:40>(v7964)
  t397 = extract<39:32>(v7964)
  t398 = extract<31:24>(v7964)
  t399 = extract<23:16>(v7964)
  t400 = extract<15:8>(v7964)
  t401 = extract<63:56>(v8197)
  t402 = extract<55:48>(v8197)
  t403 = extract<47:40>(v8197)
  t404 = extract<39:32>(v8197)
  t405 = extract<31:24>(v8197)
  t406 = extract<23:16>(v8197)
  t407 = extract<15:8>(v8197)
  t408 = extract<63:56>(v8452)
  t409 = extract<55:48>(v8452)
  t410 = extract<47:40>(v8452)
  t411 = extract<39:32>(v8452)
  t412 = extract<31:24>(v8452)
  t413 = extract<23:16>(v8452)
  t414 = extract<15:8>(v8452)
  t415 = extract<63:56>(v8484)
  t416 = extract<55:48>(v8484)
  t417 = extract<47:40>(v8484)
  t418 = extract<39:32>(v8484)
  t419 = extract<31:24>(v8484)
  t420 = extract<23:16>(v8484)
  t421 = extract<15:8>(v8484)
  t422 = extract<63:56>(v8482)
  t423 = extract<55:48>(v8482)
  t424 = extract<47:40>(v8482)
  t425 = extract<39:32>(v8482)
  t426 = extract<31:24>(v8482)
  t427 = extract<23:16>(v8482)
  t428 = extract<15:8>(v8482)
  t429 = extract<7:0>(v8648)
  t430 = (0x2 * extract<7:0>(v8648))
  t431 = (0x3 * extract<7:0>(v8648))
  t432 = (0x4 * extract<7:0>(v8648))
  t433 = (0x5 * extract<7:0>(v8648))
  t434 = (0x6 * extract<7:0>(v8648))
  t435 = (0x7 * extract<7:0>(v8648))
  t436 = (0x8 * extract<7:0>(v8648))
  t437 = (0x9 * extract<7:0>(v8648))
  t438 = (0xa * extract<7:0>(v8648))
  t439 = (0xb * extract<7:0>(v8648))
  t440 = (0xc * extract<7:0>(v8648))
  t441 = (0xd * extract<7:0>(v8648))
  t442 = (0xe * extract<7:0>(v8648))
  t443 = (0xf * extract<7:0>(v8648))
  t444 = (0x10 * extract<7:0>(v8648))
  t445 = (0x11 * extract<7:0>(v8648))
  t446 = (0x12 * extract<7:0>(v8648))
  t447 = (0x13 * extract<7:0>(v8648))
  t448 = (0x14 * extract<7:0>(v8648))
  t449 = (0x15 * extract<7:0>(v8648))
  t450 = (0x16 * extract<7:0>(v8648))
  t451 = (0x17 * extract<7:0>(v8648))
  t452 = (0x18 * extract<7:0>(v8648))
  t453 = (0x19 * extract<7:0>(v8648))
  t454 = (0x1a * extract<7:0>(v8648))
  t455 = (0x1b * extract<7:0>(v8648))
  t456 = (0x1c * extract<7:0>(v8648))
  t457 = (0x1d * extract<7:0>(v8648))
  t458 = (0x1e * extract<7:0>(v8648))
  t459 = (0x1f * extract<7:0>(v8648))
  t460 = (0x20 * extract<7:0>(v8648))
  t461 = (0x21 * extract<7:0>(v8648))
  t462 = (0x22 * extract<7:0>(v8648))
  t463 = (0x23 * extract<7:0>(v8648))
  t464 = (0x24 * extract<7:0>(v8648))
  t465 = (0x25 * extract<7:0>(v8648))
  t466 = (0x26 * extract<7:0>(v8648))
  t467 = (0x27 * extract<7:0>(v8648))
  t468 = (0x28 * extract<7:0>(v8648))
  t469 = (0x29 * extract<7:0>(v8648))
  t470 = (0x2a * extract<7:0>(v8648))
  t471 = (0x2b * extract<7:0>(v8648))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e75eee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142233834: mov rbp, rsp
    rbp = v2770;

    // 0x14223383e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142233849: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142233855: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14223386a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142233876: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1422338b2: mov rax, rdx
    rax = v2844;

    // 0x1422338c8: mov r9, rax
    r9 = v2912;

    // 0x1422338d8: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1422338ee: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1422338fd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142233924: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142233933: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14223393f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14223394e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142233956: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142233983: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1422339c8: imul esi, esi, 0x7487
    rsi = t1;

    // 0x1422339f4: imul edx, edi, 0x796b
    rdx = t2;

    // 0x142233a0f: mov r14, r9
    r14 = v2937;

    // 0x142233a34: mov rsi, rcx
    rsi = v3059;

    // 0x142233a37: add rcx, rdi
    rcx = t3;

    // 0x142233a3a: neg rcx
    rcx = t4;

    // 0x142233a3d: add rcx, rbp
    rcx = t5;

    // 0x142233a40: add rcx, -0x1a0
    rcx = t6;

    // 0x142233a51: add r9, rcx
    r9 = t7;

    // 0x142233a65: sub rsi, r11
    rsi = t8;

    // 0x142233a68: lea rcx, [rsi + rax]
    rcx = t9;

    // 0x142233a76: add rcx, rax
    rcx = t10;

    // 0x142233a7d: mov rax, qword ptr [rcx + r11]
    rax = v3033;

    // 0x142233a8b: mov r15, rax
    r15 = v3357;

    // 0x142233a8e: xor r15, rdx
    r15 = v3359;

    // 0x142233a95: mov rcx, r15
    rcx = v3370;

    // 0x142233a9c: mov r11, r15
    r11 = v3370;

    // 0x142233ab3: mov r13, rax
    r13 = v3357;

    // 0x142233ab6: xor r13, r15
    r13 = v3406;

    // 0x142233abd: mov rcx, r13
    rcx = v3417;

    // 0x142233ac4: mov rbx, r13
    rbx = v3417;

    // 0x142233adc: mov rdx, rbx
    rdx = v3457;

    // 0x142233afb: mov r15, rax
    r15 = v3357;

    // 0x142233b05: xor r15, r11
    r15 = v3489;

    // 0x142233b0c: mov rcx, r15
    rcx = v3511;

    // 0x142233b13: mov r13, r15
    r13 = v3511;

    // 0x142233b4c: xor rax, r15
    rax = v3588;

    // 0x142233b53: mov rcx, rax
    rcx = v3597;

    // 0x142233b5a: mov r13, rax
    r13 = v3597;

    // 0x142233b86: add rdi, rsi
    rdi = t11;

    // 0x142233b93: add rcx, rdi
    rcx = t12;

    // 0x142233b99: imul r9, r15
    r9 = v3305;

    // 0x142233b9d: mov rsi, r15
    rsi = v3690;

    // 0x142233ba0: add rcx, r9
    rcx = t13;

    // 0x142233ba3: mov rdx, rcx
    rdx = v3703;

    // 0x142233bc0: mov r9, rcx
    r9 = v3724;

    // 0x142233bea: imul r15, rsi
    r15 = v3743;

    // 0x142233c0b: mov r8, qword ptr [rbp - 0x30]
    r8 = v2994;

    // 0x142233c0f: mov r13, qword ptr [rbp - 0x20]
    r13 = v3152;

    // 0x142233c13: sub r8, r13
    r8 = v3833;

    // 0x142233c16: mov r9, qword ptr [rbp - 0x28]
    r9 = v3007;

    // 0x142233c1a: mov r15, qword ptr [rbp - 0x58]
    r15 = v3139;

    // 0x142233c1e: sbb r9, r15
    r9 = v3845;

    // 0x142233c34: mov rdi, r9
    rdi = v3849;

    // 0x142233c3f: add r8, r13
    r8 = v3835;

    // 0x142233c8e: imul r9, rsi
    r9 = v3962;

    // 0x142233c9b: mov r12, r10
    r12 = v2857;

    // 0x142233ccf: mov r9, r14
    r9 = v4087;

    // 0x142233cd2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2831;

    // 0x142233ce6: mov rdx, r9
    rdx = v4093;

    // 0x142233d13: imul r15, rsi
    r15 = v4122;

    // 0x142233d1a: mov rax, r9
    rax = v4093;

    // 0x142233d1d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3315;

    // 0x142233d41: imul rdx, rsi
    rdx = v4184;

    // 0x142233d48: mov r10, rdi
    r10 = v4214;

    // 0x142233d4b: mov rax, r9
    rax = v4093;

    // 0x142233d6e: imul rdx, rsi
    rdx = v4236;

    // 0x142233d75: mov rdi, rsi
    rdi = v3701;

    // 0x142233d78: mov rax, rsi
    rax = v3701;

    // 0x142233d7f: imul rdi, r9
    rdi = v4093;

    // 0x142233db3: imul r15, rax
    r15 = v4312;

    // 0x142233dba: mov rax, qword ptr [rbp - 0x40]
    rax = v2906;

    // 0x142233e21: mov rax, qword ptr [rbp - 0x38]
    rax = v2844;

    // 0x142233e39: mov r9, qword ptr [rbp - 0x50]
    r9 = v3033;

    // 0x142233e3d: mov r15, r9
    r15 = v4517;

    // 0x142233e40: xor r15, rdx
    r15 = v4515;

    // 0x142233e47: mov rcx, r15
    rcx = v4528;

    // 0x142233e4e: mov rbx, r15
    rbx = v4528;

    // 0x142233e7a: mov r15, r9
    r15 = v4517;

    // 0x142233e7d: xor r15, rdx
    r15 = v4589;

    // 0x142233e84: mov rcx, r15
    rcx = v4600;

    // 0x142233e8b: mov r13, r15
    r13 = v4600;

    // 0x142233ea9: mov rax, r9
    rax = v4517;

    // 0x142233eac: xor rax, rdx
    rax = v4647;

    // 0x142233eb3: mov rcx, rax
    rcx = v4658;

    // 0x142233eba: mov r15, rax
    r15 = v4658;

    // 0x142233eec: mov r13, r14
    r13 = v4087;

    // 0x142233efc: or rax, rcx
    rax = v4689;

    // 0x142233f09: mov rax, qword ptr [rbp - 0xb8]
    rax = v3803;

    // 0x142233f1f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3818;

    // 0x142233f40: mov rdx, r9
    rdx = v4517;

    // 0x142233f43: xor rdx, rax
    rdx = v4811;

    // 0x142233f4a: mov rcx, rdx
    rcx = v4822;

    // 0x142233f51: mov r15, rdx
    r15 = v4822;

    // 0x142233f5b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4029;

    // 0x142233f62: mov r9, qword ptr [rbp - 0x88]
    r9 = v4072;

    // 0x142233f72: mov r9, qword ptr [rbp - 0x78]
    r9 = v4360;

    // 0x142233f9d: mov rax, qword ptr [rbp - 0x18]
    rax = v4383;

    // 0x142233fb0: mov rdi, r12
    rdi = v4736;

    // 0x142233fcc: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4025;

    // 0x142233fd6: mov rcx, r14
    rcx = v5025;

    // 0x142233fee: mov r9, qword ptr [rbp - 0x10]
    r9 = v4559;

    // 0x142233ff2: imul r9, rcx
    r9 = v5073;

    // 0x142233ff6: mov r10, rcx
    r10 = v5066;

    // 0x142234000: mov r15, qword ptr [rbp - 0x58]
    r15 = v4464;

    // 0x142234004: imul r9, r15
    r9 = v5092;

    // 0x142234008: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3233;

    // 0x142234022: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3701;

    // 0x142234026: imul rdx, rsi
    rdx = v5056;

    // 0x14223404b: imul rcx, r10
    rcx = v5167;

    // 0x14223405f: mov r13, rbx
    r13 = v5035;

    // 0x14223407c: imul rcx, r15
    rcx = v5179;

    // 0x142234097: imul rdx, rsi
    rdx = v5208;

    // 0x14223409e: mov rdi, rcx
    rdi = v5288;

    // 0x1422340df: mov r10, rcx
    r10 = v5344;

    // 0x1422340e2: mov r11, qword ptr [rbp - 0x40]
    r11 = v2906;

    // 0x1422340f4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2968;

    // 0x1422340fb: mov r8, r9
    r8 = v5362;

    // 0x1422340fe: xor r8, rax
    r8 = t14;

    // 0x142234101: imul r8, rax
    r8 = t15;

    // 0x142234105: mov rcx, r8
    rcx = v5373;

    // 0x142234108: shr rcx, 0x3c
    rcx = t16;

    // 0x14223410c: mov rdx, r8
    rdx = v5373;

    // 0x14223410f: shr rdx, 0x20
    rdx = t17;

    // 0x142234113: shr rdx, cl
    rdx = t18;

    // 0x142234116: add r10, rsi
    r10 = v5352;

    // 0x14223411d: xor rdx, r8
    rdx = t19;

    // 0x142234120: imul rdx, rax
    rdx = t20;

    // 0x14223412e: mov rsi, r9
    rsi = v5362;

    // 0x142234131: xor rsi, rax
    rsi = t21;

    // 0x142234134: imul rsi, rax
    rsi = t22;

    // 0x142234138: mov rcx, rsi
    rcx = v5443;

    // 0x14223413b: shr rcx, 0x3c
    rcx = t23;

    // 0x14223413f: mov r8, rsi
    r8 = v5443;

    // 0x142234142: shr r8, 0x20
    r8 = t24;

    // 0x142234146: shr r8, cl
    r8 = t25;

    // 0x142234149: xor r8, rsi
    r8 = t26;

    // 0x14223414c: mov r10, r8
    r10 = v5472;

    // 0x142234159: mov r8, r9
    r8 = v5362;

    // 0x14223415c: mov r14, r9
    r14 = v5362;

    // 0x14223415f: xor r8, rsi
    r8 = t27;

    // 0x142234162: imul r8, rsi
    r8 = t28;

    // 0x142234166: mov rcx, r8
    rcx = v5494;

    // 0x142234169: shr rcx, 0x3c
    rcx = t29;

    // 0x14223416d: mov r9, r8
    r9 = v5494;

    // 0x142234170: shr r9, 0x20
    r9 = t30;

    // 0x142234174: shr r9, cl
    r9 = t31;

    // 0x142234177: imul r10, rax
    r10 = t32;

    // 0x14223417b: xor r9, r8
    r9 = t33;

    // 0x14223417e: imul r9, rsi
    r9 = t34;

    // 0x142234191: xor r10, rdx
    r10 = t35;

    // 0x1422341a5: add rax, r10
    rax = t36;

    // 0x1422341a8: xor r9, rdx
    r9 = t37;

    // 0x1422341b8: sete r11b
    r11 = t38;

    // 0x1422341ca: mov r8, r14
    r8 = v5485;

    // 0x1422341cd: xor r8, rsi
    r8 = t39;

    // 0x1422341d0: imul r8, rsi
    r8 = t40;

    // 0x1422341d4: mov rcx, r8
    rcx = v5619;

    // 0x1422341d7: shr rcx, 0x3c
    rcx = t41;

    // 0x1422341db: mov r9, r8
    r9 = v5619;

    // 0x1422341de: shr r9, 0x20
    r9 = t42;

    // 0x1422341e2: shr r9, cl
    r9 = t43;

    // 0x1422341e5: xor r9, r8
    r9 = t44;

    // 0x1422341e8: imul r9, rsi
    r9 = t45;

    // 0x1422341ec: xor r9, rdx
    r9 = t46;

    // 0x1422341fe: sete sil
    rsi = t47;

    // 0x142234202: mov r10d, esi
    r10 = t48;

    // 0x142234212: mov r8, r14
    r8 = v5485;

    // 0x142234215: xor r8, rsi
    r8 = t49;

    // 0x142234218: imul r8, rsi
    r8 = t50;

    // 0x14223421c: mov rcx, r8
    rcx = v5706;

    // 0x14223421f: shr rcx, 0x3c
    rcx = t51;

    // 0x142234223: mov r9, r8
    r9 = v5706;

    // 0x142234226: shr r9, 0x20
    r9 = t52;

    // 0x14223422a: shr r9, cl
    r9 = t53;

    // 0x14223422d: xor r9, r8
    r9 = t54;

    // 0x142234230: imul r9, rsi
    r9 = t55;

    // 0x142234234: xor r9, rdx
    r9 = t56;

    // 0x142234237: mov edx, r10d
    rdx = t48;

    // 0x14223423a: and dl, r11b
    rdx = t57;

    // 0x14223424c: sete sil
    rsi = t58;

    // 0x142234250: mov r14d, esi
    r14 = t59;

    // 0x142234263: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3033;

    // 0x142234267: mov r9, rdi
    r9 = v5793;

    // 0x14223426a: xor r9, r8
    r9 = v5791;

    // 0x142234271: mov rcx, r9
    rcx = v5804;

    // 0x142234278: mov rsi, r9
    rsi = v5804;

    // 0x14223428f: mov r10, rdi
    r10 = v5793;

    // 0x142234292: xor r10, r9
    r10 = v5840;

    // 0x142234299: mov rcx, r10
    rcx = v5851;

    // 0x1422342a0: mov r11, r10
    r11 = v5851;

    // 0x1422342b5: movzx ecx, dl
    rcx = t60;

    // 0x1422342b8: and ecx, r14d
    rcx = t61;

    // 0x1422342bf: imul rax, rcx
    rax = t62;

    // 0x1422342d7: sub rdx, rax
    rdx = t63;

    // 0x1422342da: imul rdx, rcx
    rdx = v5944;

    // 0x142234300: mov r9, rdi
    r9 = v5793;

    // 0x142234303: xor r9, r8
    r9 = v5979;

    // 0x14223430a: mov rcx, r9
    rcx = v5990;

    // 0x142234311: mov r10, r9
    r10 = v5990;

    // 0x142234332: sete r14b
    r14 = t64;

    // 0x142234344: mov r9, rdi
    r9 = v5793;

    // 0x142234347: xor r9, r8
    r9 = v6053;

    // 0x14223434e: mov rcx, r9
    rcx = v6064;

    // 0x142234355: mov r10, r9
    r10 = v6064;

    // 0x142234386: mov r9, rdi
    r9 = v5793;

    // 0x142234389: xor r9, r8
    r9 = v6127;

    // 0x142234390: mov rcx, r9
    rcx = v6138;

    // 0x142234397: mov r10, r9
    r10 = v6138;

    // 0x1422343b2: add rdx, rax
    rdx = t65;

    // 0x1422343b5: mov rax, r10
    rax = v6178;

    // 0x1422343b8: sub rax, rdx
    rax = t66;

    // 0x1422343c5: add r9, rax
    r9 = t67;

    // 0x1422343d2: mov rsi, rdi
    rsi = v5793;

    // 0x1422343d5: xor rsi, rax
    rsi = v6224;

    // 0x1422343dc: mov rcx, rsi
    rcx = v6235;

    // 0x1422343e3: mov r8, rsi
    r8 = v6235;

    // 0x1422343ea: shr r8, cl
    r8 = v6250;

    // 0x1422343f8: mov eax, r14d
    rax = t68;

    // 0x1422343fb: and al, r11b
    rax = t69;

    // 0x1422343fe: and al, bl
    rax = t69;

    // 0x14223440e: add r9, rdx
    r9 = v6196;

    // 0x142234411: sub r8, r9
    r8 = t70;

    // 0x142234414: mov r10, r9
    r10 = v6323;

    // 0x142234428: add r9, r8
    r9 = t71;

    // 0x142234435: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3357;

    // 0x14223443c: xor rdx, rax
    rdx = v6362;

    // 0x142234443: mov rcx, rdx
    rcx = v6373;

    // 0x14223444a: mov r8, rdx
    r8 = v6373;

    // 0x142234469: mov rax, qword ptr [rbp - 0x18]
    rax = v5066;

    // 0x142234470: imul r9, rax
    r9 = v6354;

    // 0x14223447b: mov rsi, rax
    rsi = v6433;

    // 0x14223447e: mov r14, qword ptr [rbp - 0x40]
    r14 = v2906;

    // 0x142234485: mov rbx, r13
    rbx = v5196;

    // 0x14223448a: lea r13, [r10 + r9]
    r13 = t72;

    // 0x142234498: sub rcx, r13
    rcx = t73;

    // 0x1422344ad: mov rax, r8
    rax = v6413;

    // 0x1422344b0: sub rax, r13
    rax = t74;

    // 0x1422344b3: sub rax, rcx
    rax = v6512;

    // 0x1422344c0: mov r8, rdi
    r8 = v5793;

    // 0x1422344c3: xor r8, rdx
    r8 = v6528;

    // 0x1422344ca: mov rcx, r8
    rcx = v6539;

    // 0x1422344d1: mov r9, r8
    r9 = v6539;

    // 0x1422344e5: add rcx, rax
    rcx = t75;

    // 0x1422344e8: mov r11, rcx
    r11 = v6570;

    // 0x1422344fc: mov rdx, rdi
    rdx = v5793;

    // 0x1422344ff: xor rdx, rax
    rdx = v6591;

    // 0x142234506: mov rcx, rdx
    rcx = v6602;

    // 0x14223450d: mov r8, rdx
    r8 = v6602;

    // 0x14223451e: mov rax, qword ptr [rbp - 0x60]
    rax = v3701;

    // 0x142234530: mov r11, rax
    r11 = v6644;

    // 0x142234547: mov rax, qword ptr [rbp - 0x10]
    rax = v5224;

    // 0x142234565: mov r10, rdi
    r10 = v5793;

    // 0x142234568: mov rdx, rdi
    rdx = v5793;

    // 0x14223456b: xor rdx, rax
    rdx = v6717;

    // 0x142234572: mov rcx, rdx
    rcx = v6730;

    // 0x142234579: mov rdi, rdx
    rdi = v6730;

    // 0x142234580: shr rdi, cl
    rdi = v6745;

    // 0x142234583: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5247;

    // 0x142234587: mov r14, qword ptr [rbp - 0x68]
    r14 = v5402;

    // 0x14223458b: mov r15, qword ptr [rbp - 0x110]
    r15 = v5542;

    // 0x1422345bf: mov rdx, r10
    rdx = v6719;

    // 0x1422345c2: xor rdx, rax
    rdx = v6810;

    // 0x1422345c9: mov rcx, rdx
    rcx = v6821;

    // 0x1422345d0: mov rdi, rdx
    rdi = v6821;

    // 0x142234603: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6301;

    // 0x142234607: mov rax, rdx
    rax = v6897;

    // 0x14223460a: mov rdi, rsi
    rdi = v6455;

    // 0x14223460d: or rax, rsi
    rax = v6455;

    // 0x142234610: mov r15, qword ptr [rbp - 0x90]
    r15 = v4423;

    // 0x142234617: or r15, rbx
    r15 = v6890;

    // 0x14223461a: or r15, rax
    r15 = v6903;

    // 0x142234627: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2949;

    // 0x14223462b: imul rsi, rcx
    rsi = t76;

    // 0x14223462f: sub rcx, r10
    rcx = v6928;

    // 0x142234632: imul r15, rcx
    r15 = v6934;

    // 0x142234649: or r11, rax
    r11 = v6964;

    // 0x142234653: or r11, qword ptr [rbp - 0x38]
    r11 = v6482;

    // 0x142234657: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5900;

    // 0x14223465b: or rcx, qword ptr [rbp - 0x28]
    rcx = t77;

    // 0x14223465f: or rcx, rdi
    rcx = t78;

    // 0x142234662: mov r14, rdi
    r14 = v6901;

    // 0x142234669: or rcx, rdx
    rcx = v7016;

    // 0x14223466c: or rcx, r11
    rcx = v7036;

    // 0x142234679: imul r12, rcx
    r12 = t79;

    // 0x142234687: add r8, r12
    r8 = t80;

    // 0x14223468a: sub rsi, r10
    rsi = v6930;

    // 0x14223468d: sub rsi, r15
    rsi = t81;

    // 0x142234690: add r15, r10
    r15 = v6942;

    // 0x1422346a1: xor r10, rdx
    r10 = v7094;

    // 0x1422346a8: mov rcx, r10
    rcx = v7103;

    // 0x1422346af: mov r12, r10
    r12 = v7103;

    // 0x1422346c3: sub r12, qword ptr [rbp - 0x100]
    r12 = t82;

    // 0x1422346ca: sub r12, qword ptr [rbp - 0x108]
    r12 = t83;

    // 0x1422346d1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6495;

    // 0x1422346d8: sub r12, rcx
    r12 = v7158;

    // 0x1422346db: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6651;

    // 0x1422346e2: sub r12, rdx
    r12 = v7168;

    // 0x1422346ef: add rax, r12
    rax = t84;

    // 0x1422346f2: add r13, qword ptr [rbp - 0xe0]
    r13 = t85;

    // 0x1422346f9: add r13, rcx
    r13 = v7196;

    // 0x1422346fc: add r13, rdx
    r13 = v7204;

    // 0x142234709: add rdi, r13
    rdi = t86;

    // 0x142234711: add rdi, rax
    rdi = v7222;

    // 0x142234718: mov rax, qword ptr [rbp - 0x10]
    rax = v6698;

    // 0x14223471c: mov r9, qword ptr [rbp - 0x128]
    r9 = v2805;

    // 0x142234723: sub rax, r9
    rax = t87;

    // 0x142234726: imul rax, r14
    rax = v7257;

    // 0x14223472a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3357;

    // 0x142234731: sub r10, r9
    r10 = t87;

    // 0x14223473e: imul rcx, r9
    rcx = t88;

    // 0x142234742: add r9, rax
    r9 = t89;

    // 0x142234745: sub r10, rax
    r10 = t90;

    // 0x142234748: sub rcx, rax
    rcx = t91;

    // 0x14223474b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6482;

    // 0x142234753: add r9, r10
    r9 = v7285;

    // 0x142234756: sub rcx, r10
    rcx = v7301;

    // 0x142234759: mov r13, qword ptr [rbp - 0x90]
    r13 = v6982;

    // 0x142234764: add rcx, r9
    rcx = v7315;

    // 0x142234767: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x142234785: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2968;

    // 0x14223478c: imul rcx, rdi
    rcx = t92;

    // 0x142234790: mov r10, qword ptr [rbp - 0x150]
    r10 = v2818;

    // 0x142234797: sub rcx, r10
    rcx = t93;

    // 0x1422347a8: imul r9, r10
    r9 = t94;

    // 0x1422347ac: add r10, rcx
    r10 = v7379;

    // 0x1422347af: sub r9, rcx
    r9 = v7395;

    // 0x1422347b6: add r9, r10
    r9 = v7399;

    // 0x1422347c2: add rsi, r15
    rsi = v7082;

    // 0x1422347ca: imul rax, rdi
    rax = t95;

    // 0x1422347d2: add rax, rdi
    rax = v7373;

    // 0x1422347dd: mov rax, qword ptr [rbp - 0x148]
    rax = v2876;

    // 0x1422347e4: or rax, rbx
    rax = v7488;

    // 0x1422347e7: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3020;

    // 0x1422347ee: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4766;

    // 0x1422347f5: sub rcx, rdx
    rcx = v7497;

    // 0x1422347f8: or rax, r13
    rax = v7490;

    // 0x1422347fb: imul rax, rcx
    rax = v7501;

    // 0x1422347ff: add rax, rdx
    rax = v7516;

    // 0x14223481c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3046;

    // 0x142234823: imul rax, rcx
    rax = t96;

    // 0x14223482b: add rax, rcx
    rax = v7552;

    // 0x142234840: mov rax, qword ptr [rbp - 0x140]
    rax = v3061;

    // 0x142234847: imul rsi, rax
    rsi = t97;

    // 0x14223484f: add rsi, rax
    rsi = v7583;

    // 0x142234852: mov eax, dword ptr [rbp - 0xbc]
    rax = t98;

    // 0x142234858: and al, byte ptr [rbp - 0x78]
    rax = t99;

    // 0x14223485b: movzx eax, al
    rax = t100;

    // 0x14223485e: mov edi, dword ptr [rbp - 0x80]
    rdi = t101;

    // 0x142234861: and edi, eax
    rdi = t102;

    // 0x142234863: mov al, byte ptr [rbp - 1]
    rax = t103;

    // 0x142234866: and al, byte ptr [rbp - 0x68]
    rax = t103;

    // 0x142234869: and al, byte ptr [rbp - 0x70]
    rax = t103;

    // 0x14223486c: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4025;

    // 0x142234876: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2906;

    // 0x142234881: mov r9, qword ptr [rbp - 0x120]
    r9 = v3868;

    // 0x1422348a5: mov r10, qword ptr [rbp - 0x58]
    r10 = v4464;

    // 0x1422348b6: mov r10, qword ptr [rbp - 0x28]
    r10 = v5924;

    // 0x1422348bd: or ecx, edi
    rcx = t104;

    // 0x1422348bf: or ecx, edx
    rcx = t104;

    // 0x1422348c1: or ecx, r8d
    rcx = t105;

    // 0x1422348c4: or ecx, r9d
    rcx = t105;

    // 0x1422348d1: imul r8, rcx
    r8 = t106;

    // 0x1422348df: mov rax, rcx
    rax = v7757;

    // 0x1422348e2: mul rdx
    rax = t107;
    rdx = t108;

    // 0x1422348e5: add rdx, r8
    rdx = t109;

    // 0x1422348f2: add rax, r8
    rax = t110;

    // 0x1422348ff: adc r8, rdx
    r8 = t111;

    // 0x14223490a: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3087;

    // 0x142234915: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3074;

    // 0x142234923: add rdx, rsi
    rdx = v7826;

    // 0x142234926: add rdx, r8
    rdx = v7820;

    // 0x142234946: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3100;

    // 0x14223494d: sub rax, rsi
    rax = t112;

    // 0x14223495a: add rdx, rax
    rdx = t113;

    // 0x14223495d: mov r8, qword ptr [rbp - 0x18]
    r8 = v6901;

    // 0x142234961: imul rdx, r8
    rdx = v7894;

    // 0x14223496f: imul rax, rsi
    rax = t114;

    // 0x142234973: add rsi, rdx
    rsi = t115;

    // 0x142234976: sub rax, rdx
    rax = t116;

    // 0x142234979: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6698;

    // 0x14223497d: sub rdx, rsi
    rdx = t117;

    // 0x142234984: add rsi, rdx
    rsi = v7914;

    // 0x142234987: sub rax, rdx
    rax = v7922;

    // 0x14223498e: add rax, rsi
    rax = v7944;

    // 0x1422349a3: imul rsi, rcx
    rsi = t118;

    // 0x1422349b1: mov rax, rcx
    rax = v7757;

    // 0x1422349b4: mul rdx
    rax = t119;
    rdx = t120;

    // 0x1422349b7: add rdx, rsi
    rdx = t121;

    // 0x1422349c4: add rax, rcx
    rax = t122;

    // 0x1422349d1: adc rcx, rdx
    rcx = t123;

    // 0x1422349d4: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3126;

    // 0x1422349df: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3113;

    // 0x1422349ed: add rdx, rsi
    rdx = v8034;

    // 0x1422349f0: add rdx, rcx
    rdx = v8028;

    // 0x142234a0d: add rax, qword ptr [rbp - 0xa0]
    rax = t124;

    // 0x142234a14: imul rax, qword ptr [rbp - 0x30]
    rax = t125;

    // 0x142234a23: sub rcx, rax
    rcx = t126;

    // 0x142234a26: mov rsi, r10
    rsi = v7725;

    // 0x142234a29: imul rcx, r10
    rcx = v8097;

    // 0x142234a2d: add rcx, rax
    rcx = t127;

    // 0x142234a30: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6178;

    // 0x142234a37: sub rdx, rcx
    rdx = t128;

    // 0x142234a44: add rax, rdx
    rax = t129;

    // 0x142234a47: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6301;

    // 0x142234a4f: add rax, rcx
    rax = v8111;

    // 0x142234a52: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6413;

    // 0x142234a59: sub rdx, rax
    rdx = t130;

    // 0x142234a66: add rcx, rdx
    rcx = t131;

    // 0x142234a69: add rax, qword ptr [rbp - 0xe0]
    rax = t132;

    // 0x142234a7a: add rdx, rax
    rdx = t133;

    // 0x142234a7d: mov r10, qword ptr [rbp - 0x60]
    r10 = v6644;

    // 0x142234a85: add rdx, rcx
    rdx = v8183;

    // 0x142234a9a: imul rax, rsi
    rax = v8216;

    // 0x142234aaf: imul r9, rsi
    r9 = v8224;

    // 0x142234ac4: sub r9, rcx
    r9 = v8232;

    // 0x142234ad4: imul rdx, r8
    rdx = v8260;

    // 0x142234aec: sub r9, rsi
    r9 = v8272;

    // 0x142234b00: sub r9, r8
    r9 = v8294;

    // 0x142234b03: mov r10, r9
    r10 = v8316;

    // 0x142234b1f: add rax, rcx
    rax = v8340;

    // 0x142234b25: add rax, rsi
    rax = v8356;

    // 0x142234b28: add rax, r8
    rax = v8364;

    // 0x142234b2b: add rax, r9
    rax = v8372;

    // 0x142234b3b: add rcx, qword ptr [rbp - 0x50]
    rcx = t134;

    // 0x142234b46: pop rbp
    rbp = v2057;

    // 0x1403d0303: mov rsp, r12
    rsp = v7345;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7337;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7419;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7442;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7469;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7520;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7090;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7562;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7593;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7964;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8488;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8432;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8432;

    // 0x1401b0898: imul rdx, rax
    rdx = t135;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8562;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t136;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8562;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t137;

    // 0x1401b08aa: shr rbx, cl
    rbx = t138;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t139;

    // 0x1401b08b0: imul rbx, rax
    rbx = t140;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t141;

    // 0x1401b08c1: imul rax, rbx
    rax = t142;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t143;

    // 0x1401b08d2: xor rcx, rax
    rcx = t144;

    // 0x1401b08df: imul rax, rbx
    rax = t145;

    // 0x1401b08ed: xor r8, rax
    r8 = t146;

    // 0x1401b08fa: imul rax, rbx
    rax = t147;

    // 0x1401b0905: sub r9, rax
    r9 = t148;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403f930f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e75eff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e75f10: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142233833: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142233842: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x90;
    *(uint8_t*)0x7fff001fed56 = 0x76;
    *(uint8_t*)0x7fff001fed55 = 0xbf;
    *(uint8_t*)0x7fff001fed54 = 0xe3;
    *(uint8_t*)0x7fff001fed53 = 0xe9;
    *(uint8_t*)0x7fff001fed52 = 0xc1;
    *(uint8_t*)0x7fff001fed51 = 0x2b;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x14223384e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t233;
    *(uint8_t*)0x7fff001fed0e = t234;
    *(uint8_t*)0x7fff001fed0d = t235;
    *(uint8_t*)0x7fff001fed0c = t236;
    *(uint8_t*)0x7fff001fed0b = t237;
    *(uint8_t*)0x7fff001fed0a = t238;
    *(uint8_t*)0x7fff001fed09 = t239;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x14223385a: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t240;
    *(uint8_t*)0x7fff001fece6 = t241;
    *(uint8_t*)0x7fff001fece5 = t242;
    *(uint8_t*)0x7fff001fece4 = t243;
    *(uint8_t*)0x7fff001fece3 = t244;
    *(uint8_t*)0x7fff001fece2 = t245;
    *(uint8_t*)0x7fff001fece1 = t246;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x142233866: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x142233872: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2844;

    // 0x14223388a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbe2c0ebb314117cd;

    // 0x142233890: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2876;

    // 0x1422338a4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbe2c0ebb314117ce;

    // 0x1422338dd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t247;
    *(uint8_t*)0x7fff001fedee = t248;
    *(uint8_t*)0x7fff001feded = t249;
    *(uint8_t*)0x7fff001fedec = t250;
    *(uint8_t*)0x7fff001fedeb = t251;
    *(uint8_t*)0x7fff001fedea = t252;
    *(uint8_t*)0x7fff001fede9 = t253;
    *(uint64_t*)0x7fff001fede8 = v2949;

    // 0x1422338f6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t254;
    *(uint8_t*)0x7fff001fed66 = t255;
    *(uint8_t*)0x7fff001fed65 = t256;
    *(uint8_t*)0x7fff001fed64 = t257;
    *(uint8_t*)0x7fff001fed63 = t258;
    *(uint8_t*)0x7fff001fed62 = t259;
    *(uint8_t*)0x7fff001fed61 = t260;
    *(uint64_t*)0x7fff001fed60 = v2968;

    // 0x142233905: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2981;

    // 0x142233914: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2994;

    // 0x142233920: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3007;

    // 0x14223392c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t261;
    *(uint8_t*)0x7fff001fed06 = t262;
    *(uint8_t*)0x7fff001fed05 = t263;
    *(uint8_t*)0x7fff001fed04 = t264;
    *(uint8_t*)0x7fff001fed03 = t265;
    *(uint8_t*)0x7fff001fed02 = t266;
    *(uint8_t*)0x7fff001fed01 = t267;
    *(uint64_t*)0x7fff001fed00 = v3020;

    // 0x14223393b: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3033;

    // 0x142233947: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t268;
    *(uint8_t*)0x7fff001fecfe = t269;
    *(uint8_t*)0x7fff001fecfd = t270;
    *(uint8_t*)0x7fff001fecfc = t271;
    *(uint8_t*)0x7fff001fecfb = t272;
    *(uint8_t*)0x7fff001fecfa = t273;
    *(uint8_t*)0x7fff001fecf9 = t274;
    *(uint64_t*)0x7fff001fecf8 = v3046;

    // 0x14223395e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t275;
    *(uint8_t*)0x7fff001fecf6 = t276;
    *(uint8_t*)0x7fff001fecf5 = t277;
    *(uint8_t*)0x7fff001fecf4 = t278;
    *(uint8_t*)0x7fff001fecf3 = t279;
    *(uint8_t*)0x7fff001fecf2 = t280;
    *(uint8_t*)0x7fff001fecf1 = t281;
    *(uint64_t*)0x7fff001fecf0 = v3061;

    // 0x14223396d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3074;

    // 0x14223397c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3087;

    // 0x14223398b: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t282;
    *(uint8_t*)0x7fff001fecde = t283;
    *(uint8_t*)0x7fff001fecdd = t284;
    *(uint8_t*)0x7fff001fecdc = t285;
    *(uint8_t*)0x7fff001fecdb = t286;
    *(uint8_t*)0x7fff001fecda = t287;
    *(uint8_t*)0x7fff001fecd9 = t288;
    *(uint64_t*)0x7fff001fecd8 = v3100;

    // 0x14223399a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3113;

    // 0x1422339a9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3126;

    // 0x1422339b8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3139;

    // 0x1422339c4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3152;

    // 0x1422339c8: imul esi, esi, 0x7487
    *(bytes<0>*)<sym> = t289;

    // 0x1422339ce: mov word ptr [rdx + r11], si
    *(uint8_t*)0x7fff001feca1 = t290;
    *(uint16_t*)0x7fff001feca0 = t291;

    // 0x1422339f4: imul edx, edi, 0x796b
    *(bytes<0>*)<sym> = t292;

    // 0x1422339fa: mov word ptr [rsi + r11], dx
    *(uint8_t*)0x7fff001feca1 = t293;
    *(uint16_t*)0x7fff001feca0 = t294;

    // 0x142233a23: mov qword ptr [rsi + r11], rbx
    *(uint64_t*)0x7fff001feca0 = v3033;

    // 0x142233a61: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3315;

    // 0x142233aeb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142233afe: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3357;

    // 0x142233b27: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3468;

    // 0x142233b3b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142233b80: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142233bd3: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v3233;

    // 0x142233bf1: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x142233bf9: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3803;

    // 0x142233c04: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3818;

    // 0x142233c2d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3868;

    // 0x142233c42: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3896;

    // 0x142233c49: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3915;

    // 0x142233c7a: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x142233ca7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4029;

    // 0x142233cc1: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4072;

    // 0x142233d7b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3701;

    // 0x142233dc2: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4360;

    // 0x142233dd2: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4383;

    // 0x142233dea: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x36ffb0a6c4f4534b;

    // 0x142233df0: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4423;

    // 0x142233e03: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x36ffb0a6c4f4534c;

    // 0x142233e06: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x77;
    *(uint8_t*)0x7fff001fed6e = 0xe4;
    *(uint8_t*)0x7fff001fed6d = 0x62;
    *(uint8_t*)0x7fff001fed6c = 0x53;
    *(uint8_t*)0x7fff001fed6b = 0xc0;
    *(uint8_t*)0x7fff001fed6a = 0xae;
    *(uint8_t*)0x7fff001fed69 = 0x68;
    *(uint64_t*)0x7fff001fed68 = v4025;

    // 0x142233e10: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4464;

    // 0x142233e28: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4488;

    // 0x142233e65: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4559;

    // 0x142233edb: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4585;

    // 0x142233f15: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4766;

    // 0x142233f2f: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x142233f76: mov dword ptr [r9 + r12], ecx
    *(uint32_t*)0x7fff001feca0 = 0xabc6c4dc;

    // 0x142233f90: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142233fab: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x142233fb8: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x142233ff9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5066;

    // 0x142234078: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5224;

    // 0x142234083: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v5247;

    // 0x142234119: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x1b;
    *(uint8_t*)0x7fff001fedc9 = 0x8;
    *(uint64_t*)0x7fff001fedc8 = v5402;

    // 0x14223418a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5542;

    // 0x142234194: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t295;
    *(uint8_t*)0x7fff001fed96 = t296;
    *(uint8_t*)0x7fff001fed95 = t297;
    *(uint8_t*)0x7fff001fed94 = t298;
    *(uint8_t*)0x7fff001fed93 = t299;
    *(uint8_t*)0x7fff001fed92 = t300;
    *(uint8_t*)0x7fff001fed91 = t301;
    *(uint64_t*)0x7fff001fed90 = v5557;

    // 0x1422341b5: cmp r9, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x1422341fb: cmp r9, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x142234202: mov r10d, esi
    *(bytes<0>*)<sym> = t304;

    // 0x142234205: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t304;

    // 0x142234249: cmp r9, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x142234250: mov r14d, esi
    *(bytes<0>*)<sym> = t306;

    // 0x142234253: mov dword ptr [rbp - 0xbc], esi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t307;
    *(uint32_t*)0x7fff001fed74 = t306;

    // 0x1422342b5: movzx ecx, dl
    *(bytes<0>*)<sym> = t308;
    *(bytes<0>*)<sym> = t309;

    // 0x1422342b8: and ecx, r14d
    *(bytes<0>*)<sym> = t310;

    // 0x1422342bb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t311;
    *(uint8_t*)0x7fff001fee06 = t312;
    *(uint8_t*)0x7fff001fee05 = t313;
    *(uint8_t*)0x7fff001fee04 = t314;
    *(uint8_t*)0x7fff001fee03 = t315;
    *(uint8_t*)0x7fff001fee02 = t316;
    *(uint8_t*)0x7fff001fee01 = t317;
    *(uint64_t*)0x7fff001fee00 = v5900;

    // 0x1422342c9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5924;

    // 0x1422342eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xff580852681234a0;

    // 0x1422342f2: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14223432f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa438988e67811420;

    // 0x142234336: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142234373: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe3df49cb750d5c34;

    // 0x142234379: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1422343ab: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xf4;
    *(uint8_t*)0x7fff001fedae = 0xf3;
    *(uint8_t*)0x7fff001fedad = 0xf5;
    *(uint8_t*)0x7fff001fedac = 0x36;
    *(uint8_t*)0x7fff001fedab = 0x82;
    *(uint8_t*)0x7fff001fedaa = 0xab;
    *(uint8_t*)0x7fff001feda9 = 0xd2;
    *(uint64_t*)0x7fff001feda8 = v6178;

    // 0x1422343f8: mov eax, r14d
    *(bytes<0>*)<sym> = t318;

    // 0x142234406: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6301;

    // 0x142234417: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t319;
    *(uint8_t*)0x7fff001fed36 = t320;
    *(uint8_t*)0x7fff001fed35 = t321;
    *(uint8_t*)0x7fff001fed34 = t322;
    *(uint8_t*)0x7fff001fed33 = t323;
    *(uint8_t*)0x7fff001fed32 = t324;
    *(uint8_t*)0x7fff001fed31 = t325;
    *(uint64_t*)0x7fff001fed30 = v6323;

    // 0x142234462: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x73;
    *(uint8_t*)0x7fff001fed9e = 0xa3;
    *(uint8_t*)0x7fff001fed9d = 0xda;
    *(uint8_t*)0x7fff001fed9c = 0x65;
    *(uint8_t*)0x7fff001fed9b = 0x6b;
    *(uint8_t*)0x7fff001fed9a = 0xe4;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v6413;

    // 0x142234474: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t326;
    *(uint8_t*)0x7fff001fed2e = t327;
    *(uint8_t*)0x7fff001fed2d = t328;
    *(uint8_t*)0x7fff001fed2c = t329;
    *(uint8_t*)0x7fff001fed2b = t330;
    *(uint8_t*)0x7fff001fed2a = t331;
    *(uint8_t*)0x7fff001fed29 = t332;
    *(uint64_t*)0x7fff001fed28 = v6440;

    // 0x14223449e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6482;

    // 0x1422344a6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6495;

    // 0x142234529: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6651;

    // 0x142234533: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6644;

    // 0x142234544: cmp r8, rax
    *(bytes<0>*)<sym> = 0x238f28c04c847774;

    // 0x14223454f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6698;

    // 0x142234557: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142234592: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6761;

    // 0x1422345aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x892ba6b50bb85126;

    // 0x1422345ee: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5ed7366a68bb03f2;

    // 0x142234645: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6964;

    // 0x14223464c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6982;

    // 0x142234665: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6901;

    // 0x142234714: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t333;
    *(uint8_t*)0x7fff001fede6 = t334;
    *(uint8_t*)0x7fff001fede5 = t335;
    *(uint8_t*)0x7fff001fede4 = t336;
    *(uint8_t*)0x7fff001fede3 = t337;
    *(uint8_t*)0x7fff001fede2 = t338;
    *(uint8_t*)0x7fff001fede1 = t339;
    *(uint64_t*)0x7fff001fede0 = v7234;

    // 0x14223476e: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t333;
    *(uint8_t*)0x7fff001fee46 = t334;
    *(uint8_t*)0x7fff001fee45 = t335;
    *(uint8_t*)0x7fff001fee44 = t336;
    *(uint8_t*)0x7fff001fee43 = t337;
    *(uint8_t*)0x7fff001fee42 = t338;
    *(uint8_t*)0x7fff001fee41 = t339;
    *(uint64_t*)0x7fff001fee40 = v7234;

    // 0x142234772: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
    *(uint64_t*)0x7fff001fee48 = v7337;

    // 0x1422347b9: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
    *(uint64_t*)0x7fff001fee70 = v7419;

    // 0x1422347c5: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
    *(uint64_t*)0x7fff001fee90 = v7442;

    // 0x1422347d5: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
    *(uint64_t*)0x7fff001feec8 = v7469;

    // 0x142234802: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v7520;

    // 0x14223480a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7090;

    // 0x14223482e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v7562;

    // 0x142234852: mov eax, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t306;

    // 0x14223485b: movzx eax, al
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x14223485e: mov edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t304;

    // 0x142234861: and edi, eax
    *(bytes<0>*)<sym> = t384;

    // 0x1422348bd: or ecx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x1422348c1: or ecx, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x142234902: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
    *(uint64_t*)0x7fff001fef60 = v7593;

    // 0x142234929: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7843;

    // 0x142234931: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7830;

    // 0x142234991: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
    *(uint64_t*)0x7fff001fefb0 = v7964;

    // 0x1422349f3: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8051;

    // 0x1422349fb: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8038;

    // 0x142234a88: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t401;
    *(uint8_t*)0x7fff001fefde = t402;
    *(uint8_t*)0x7fff001fefdd = t403;
    *(uint8_t*)0x7fff001fefdc = t404;
    *(uint8_t*)0x7fff001fefdb = t405;
    *(uint8_t*)0x7fff001fefda = t406;
    *(uint8_t*)0x7fff001fefd9 = t407;
    *(uint64_t*)0x7fff001fefd8 = v8197;

    // 0x1403d0306: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1403d030b;

    // 0x1403d0313: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x1403d0317;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t408;
    *(uint8_t*)0x7fff001feff6 = t409;
    *(uint8_t*)0x7fff001feff5 = t410;
    *(uint8_t*)0x7fff001feff4 = t411;
    *(uint8_t*)0x7fff001feff3 = t412;
    *(uint8_t*)0x7fff001feff2 = t413;
    *(uint8_t*)0x7fff001feff1 = t414;
    *(uint64_t*)0x7fff001feff0 = v8452;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t415;
    *(uint8_t*)0x7fff001fefee = t416;
    *(uint8_t*)0x7fff001fefed = t417;
    *(uint8_t*)0x7fff001fefec = t418;
    *(uint8_t*)0x7fff001fefeb = t419;
    *(uint8_t*)0x7fff001fefea = t420;
    *(uint8_t*)0x7fff001fefe9 = t421;
    *(uint64_t*)0x7fff001fefe8 = v8484;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t422;
    *(uint8_t*)0x7fff001fefe6 = t423;
    *(uint8_t*)0x7fff001fefe5 = t424;
    *(uint8_t*)0x7fff001fefe4 = t425;
    *(uint8_t*)0x7fff001fefe3 = t426;
    *(uint8_t*)0x7fff001fefe2 = t427;
    *(uint8_t*)0x7fff001fefe1 = t428;
    *(uint64_t*)0x7fff001fefe0 = v8482;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;
```
