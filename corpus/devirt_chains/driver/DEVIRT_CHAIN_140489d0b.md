# Devirtualized pseudocode — chain driver_140489d0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140489d0b` |
| seed | `0x7c6dba187f1f8cd9` |
| insns_emulated | `3961` |
| expected_insns | `1295` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b42f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1195 |
| raw mem_writes | 6706 |
| stmts after lifting | 2777 |
| constant-only writes before fold | 1559 |
| constant-only writes after fold  | 1559 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 883 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x140335700
   rdx = 0x1
   r12 = 0xff5484389099fd7
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff548438909b431
```

## CSE common sub-expressions

```
    t1 = (v3398 ^ v3396)
    t2 = (v3400 * v3396)
    t3 = (v3411 >> 0x3c)
    t4 = (v3420 >> 0x20)
    t5 = (v3422 >> (zext<64>(extract<7:0>(v3413)) & 0x3f))
    t6 = (v3429 ^ v3407)
    t7 = (v3454 * v3396)
    t8 = (v3467 ^ v3465)
    t9 = (v3469 * v3465)
   t10 = (v3480 >> 0x3c)
   t11 = (v3489 >> 0x20)
   t12 = (v3491 >> (zext<64>(extract<7:0>(v3482)) & 0x3f))
   t13 = (v3498 ^ v3476)
   t14 = (v3505 * v3465)
   t15 = (v3512 ^ v3461)
   t16 = (v3554 ^ v3547)
   t17 = concat(extract<63:8>(v2053), ((v3561 == 1) ? 0x1 : 0x0))
   t18 = (v3578 ^ v3576)
   t19 = (v3591 * v3576)
   t20 = (v3602 >> 0x3c)
   t21 = (v3611 >> 0x20)
   t22 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t23 = (v3620 ^ v3598)
   t24 = (v3627 * v3576)
   t25 = (v3634 ^ v3461)
   t26 = (v3656 ^ v3638)
   t27 = concat(0x3499511d7639cf, ((v3663 == 1) ? 0x1 : 0x0))
   t28 = (v3684 ^ v3682)
   t29 = (v3686 * v3682)
   t30 = (v3697 >> 0x3c)
   t31 = (v3706 >> 0x20)
   t32 = (v3708 >> (zext<64>(extract<7:0>(v3699)) & 0x3f))
   t33 = (v3715 ^ v3693)
   t34 = (v3722 * v3682)
   t35 = (v3729 ^ v3461)
   t36 = (v3740 ^ v3733)
   t37 = concat(0x7fff001fee, ((v3747 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4062)
   t39 = concat(extract<63:8>(v4063), (((v3663 == 1) ? 0x1 : 0x0) & ((v3561 == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v4063), ((((v3663 == 1) ? 0x1 : 0x0) & ((v3561 == 1) ? 0x1 : 0x0)) & ((v3747 == 1) ? 0x1 : 0x0)))
   t41 = zext<?>(v4080)
   t42 = zext<?>(v4083)
   t43 = (v4635 | v4617)
   t44 = (v4655 | v4637)
   t45 = (v4669 * v4662)
   t46 = (v4675 + v4671)
   t47 = concat(extract<63:8>(v2053), (((v3561 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)))
   t48 = concat(extract<63:8>(v2053), ((((v3561 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)) & ((v3663 == 1) ? 0x1 : 0x0)))
   t49 = zext<?>(v4781)
   t50 = zext<?>(v4786)
   t51 = (v4794 | v4787)
   t52 = (v4801 | v4808)
   t53 = (v4824 * v4817)
   t54 = (v4817 * v4830)
   t55 = extract<127:64>((zext<?>(v4817) * 0xeb08bc47834d1bac))
   t56 = (v4833 + v4826)
   t57 = -(v4847)
   t58 = (v4902 + v4883)
   t59 = (v4677 * v2051)
   t60 = (v4832 + v4938)
   t61 = ((v4959 + v4837) + zext<?>(v4942))
   t62 = (v5010 * v4997)
   t63 = (v5027 >> 0x28)
   t64 = (v5012 + 0x20)
   t65 = (v5036 & v5044)
   t66 = zext<?>(v5061)
   t67 = (v5062 << 0x28)
   t68 = (v5193 | v5046)
   t69 = (v5250 - v5200)
   t70 = (v6611 ^ v6609)
   t71 = (v6613 * v6609)
   t72 = (v6624 >> 0x3c)
   t73 = (v6633 >> 0x20)
   t74 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
   t75 = (v6642 ^ v6620)
   t76 = (v6667 * v6609)
   t77 = (v6674 ^ v3461)
   t78 = (v6678 - v6715)
   t79 = (v6731 + v6723)
   t80 = (v6733 * v4084)
   t81 = (v6741 + v6715)
   t82 = (v6811 - v6745)
   t83 = (v6804 - v6745)
   t84 = (v6825 - v6821)
   t85 = (v6881 + v6833)
   t86 = (v6915 + v6745)
   t87 = (v6902 - v6745)
   t88 = (v6925 - v6821)
   t89 = (v6949 - v6917)
   t90 = (v6973 + v6965)
   t91 = (v6917 + v5070)
   t92 = (v6999 + v6991)
   t93 = (v7038 & v7034)
   t94 = (v7040 + v7040)
   t95 = (v7034 + v7036)
   t96 = (v7055 - v7047)
   t97 = (v7073 & v7075)
   t98 = (v7063 & v7075)
   t99 = (v7065 & v7075)
  t100 = (v7125 >> 0x28)
  t101 = (v7123 >> 0x27)
  t102 = zext<?>(v7141)
  t103 = concat(0x0, (((~(v7158) & ~(v7162)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7166)
  t105 = zext<?>(v7182)
  t106 = zext<?>(v7191)
  t107 = zext<?>(v7200)
  t108 = (v7201 << 0x28)
  t109 = (v7209 + v7091)
  t110 = (v7216 + v7224)
  t111 = (v7243 + v7224)
  t112 = (v7115 + v7259)
  t113 = (v7271 - v7259)
  t114 = (v7251 - v7259)
  t115 = (v7289 * v7291)
  t116 = (v7281 - v7293)
  t117 = (v7305 + v7297)
  t118 = (v7263 + v7293)
  t119 = (v7323 - v7293)
  t120 = (v7315 + v7335)
  t121 = (v7325 - v7335)
  t122 = (v7425 - v7418)
  t123 = (v7435 + v7427)
  t124 = (v7596 - v7589)
  t125 = (v7606 + v7598)
  t126 = (v7639 | v7646)
  t127 = (v7648 * v7608)
  t128 = (v7661 + v7655)
  t129 = (v7688 * v7690)
  t130 = (v7696 | v7700)
  t131 = (v7702 * v7690)
  t132 = (v7713 * v7709)
  t133 = (v7715 + v7692)
  t134 = (v7727 * v7690)
  t135 = (v7733 * v7709)
  t136 = (v7735 + v7729)
  t137 = (v7774 + v7719)
  t138 = (v7797 | v3556)
  t139 = (v7799 | v3742)
  t140 = concat(0x0, ((v7846 == 0) ? 0x1 : 0x0))
  t141 = concat(0x0, (((v7846 == 0) ? 0x1 : 0x0) & 0xce))
  t142 = zext<?>(v7865)
  t143 = (v7866 | v7767)
  t144 = (v7877 * v7868)
  t145 = (v8007 * v7698)
  t146 = (v7983 + v8011)
  t147 = (v7999 - v8011)
  t148 = (v7991 - v8011)
  t149 = (v8015 + v8041)
  t150 = (v8031 - v8041)
  t151 = (v8075 | v7646)
  t152 = (v8092 * v8084)
  t153 = (v8134 * v8136)
  t154 = (v8125 | v8009)
  t155 = (v8142 * v8136)
  t156 = (v8155 * v8153)
  t157 = (v8157 + v8138)
  t158 = (v8149 * v8132)
  t159 = (v8194 * v8136)
  t160 = (v8136 * v8153)
  t161 = (v8196 + v8169)
  t162 = (v8186 + v8204)
  t163 = (v8169 - v8220)
  t164 = (v8224 + v8200)
  t165 = (v8204 + v4157)
  t166 = (v8240 - v8220)
  t167 = (v8220 + v8161)
  t168 = (v8296 * v8298)
  t169 = (v8328 * v8326)
  t170 = (v8338 + v8332)
  t171 = (v8359 + v8345)
  t172 = (v8369 | v7646)
  t173 = (v8378 * v8330)
  t174 = (v8318 + v8407)
  t175 = (v8397 - v8407)
  t176 = (v8419 * v8371)
  t177 = (v8427 + v8411)
  t178 = (v8467 - v8455)
  t179 = (v8484 + v8476)
  t180 = (v8457 + v8502)
  t181 = -(v8502)
  t182 = (v8514 * v8431)
  t183 = (v8522 + v8506)
  t184 = (v8591 - v8536)
  t185 = (v8593 + v8603)
  t186 = (v8583 + v8637)
  t187 = -(v8637)
  t188 = (v8649 * v8431)
  t189 = (v8657 + v8641)
  t190 = (v7881 + v8554)
  t191 = (v9145 + v9106)
  t192 = (v9147 - v9141)
  t193 = (v9155 * v9163)
  t194 = (v9177 - v9165)
  t195 = (v9195 + v9185)
  t196 = (v9106 + v4997)
  t197 = (v9205 - v9141)
  t198 = (v9213 + v9193)
  t199 = (v9221 - v9193)
  t200 = (v9229 + v9247)
  t201 = (v9237 - v9247)
  t202 = (v9355 * v9163)
  t203 = (v9345 - v9363)
  t204 = (v9375 + v9367)
  t205 = (v9367 - v9385)
  t206 = (v9397 + v9389)
  t207 = (v9419 + v9411)
  t208 = (v9441 + v9363)
  t209 = (v9449 + v9385)
  t210 = (v9481 + v9473)
  t211 = (v9483 + v7015)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v3556)
  t297 = extract<55:48>(v3556)
  t298 = extract<47:40>(v3556)
  t299 = extract<39:32>(v3556)
  t300 = extract<31:24>(v3556)
  t301 = extract<23:16>(v3556)
  t302 = extract<15:8>(v3556)
  t303 = extract<63:56>(v3394)
  t304 = extract<55:48>(v3394)
  t305 = extract<47:40>(v3394)
  t306 = extract<39:32>(v3394)
  t307 = extract<31:24>(v3394)
  t308 = extract<23:16>(v3394)
  t309 = extract<15:8>(v3394)
  t310 = extract<63:56>(v3461)
  t311 = extract<55:48>(v3461)
  t312 = extract<47:40>(v3461)
  t313 = extract<39:32>(v3461)
  t314 = extract<31:24>(v3461)
  t315 = extract<23:16>(v3461)
  t316 = extract<15:8>(v3461)
  t317 = extract<63:56>(v3658)
  t318 = extract<55:48>(v3658)
  t319 = extract<47:40>(v3658)
  t320 = extract<39:32>(v3658)
  t321 = extract<31:24>(v3658)
  t322 = extract<23:16>(v3658)
  t323 = extract<15:8>(v3658)
  t324 = extract<63:56>(v3742)
  t325 = extract<55:48>(v3742)
  t326 = extract<47:40>(v3742)
  t327 = extract<39:32>(v3742)
  t328 = extract<31:24>(v3742)
  t329 = extract<23:16>(v3742)
  t330 = extract<15:8>(v3742)
  t331 = extract<31:0>(v3676)
  t332 = ((((v3663 == 1) ? 0x1 : 0x0) & ((v3561 == 1) ? 0x1 : 0x0)) & ((v3747 == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v4079)
  t334 = (v4080 & 0x1)
  t335 = extract<63:56>(v4084)
  t336 = extract<55:48>(v4084)
  t337 = extract<47:40>(v4084)
  t338 = extract<39:32>(v4084)
  t339 = extract<31:24>(v4083)
  t340 = extract<23:16>(v4083)
  t341 = extract<15:8>(v4083)
  t342 = extract<63:56>(v4523)
  t343 = extract<55:48>(v4523)
  t344 = extract<47:40>(v4523)
  t345 = extract<39:32>(v4523)
  t346 = ((((v3561 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)) & ((v3663 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v4780)
  t348 = (v4781 & 0x1)
  t349 = extract<63:56>(v4847)
  t350 = extract<55:48>(v4847)
  t351 = extract<47:40>(v4847)
  t352 = extract<39:32>(v4847)
  t353 = extract<31:24>(v4847)
  t354 = extract<23:16>(v4847)
  t355 = extract<15:8>(v4847)
  t356 = extract<63:56>(v4883)
  t357 = extract<55:48>(v4883)
  t358 = extract<47:40>(v4883)
  t359 = extract<39:32>(v4883)
  t360 = extract<31:24>(v4883)
  t361 = extract<23:16>(v4883)
  t362 = extract<15:8>(v4883)
  t363 = extract<63:56>(v4904)
  t364 = extract<55:48>(v4904)
  t365 = extract<47:40>(v4904)
  t366 = extract<39:32>(v4904)
  t367 = extract<31:24>(v4904)
  t368 = extract<23:16>(v4904)
  t369 = extract<15:8>(v4904)
  t370 = extract<63:56>(v4923)
  t371 = extract<55:48>(v4923)
  t372 = extract<47:40>(v4923)
  t373 = extract<39:32>(v4923)
  t374 = extract<31:24>(v4923)
  t375 = extract<23:16>(v4923)
  t376 = extract<15:8>(v4923)
  t377 = extract<63:56>(v4940)
  t378 = extract<55:48>(v4940)
  t379 = extract<47:40>(v4940)
  t380 = extract<39:32>(v4940)
  t381 = extract<31:24>(v4940)
  t382 = extract<23:16>(v4940)
  t383 = extract<15:8>(v4940)
  t384 = extract<63:56>(v4961)
  t385 = extract<55:48>(v4961)
  t386 = extract<47:40>(v4961)
  t387 = extract<39:32>(v4961)
  t388 = extract<31:24>(v4961)
  t389 = extract<23:16>(v4961)
  t390 = extract<15:8>(v4961)
  t391 = extract<63:56>(v4997)
  t392 = extract<55:48>(v4997)
  t393 = extract<47:40>(v4997)
  t394 = extract<39:32>(v4997)
  t395 = extract<31:24>(v4997)
  t396 = extract<23:16>(v4997)
  t397 = extract<15:8>(v4997)
  t398 = extract<63:56>(v5012)
  t399 = extract<55:48>(v5012)
  t400 = extract<47:40>(v5012)
  t401 = extract<39:32>(v5012)
  t402 = extract<31:24>(v5012)
  t403 = extract<23:16>(v5012)
  t404 = extract<15:8>(v5012)
  t405 = (v5046 - 0x20)
  t406 = (extract<31:0>(v5029) + zext<?>(v5055))
  t407 = extract<63:56>(v5083)
  t408 = extract<55:48>(v5083)
  t409 = extract<47:40>(v5083)
  t410 = extract<39:32>(v5083)
  t411 = extract<31:24>(v5083)
  t412 = extract<23:16>(v5083)
  t413 = extract<15:8>(v5083)
  t414 = extract<63:56>(v5096)
  t415 = extract<55:48>(v5096)
  t416 = extract<47:40>(v5096)
  t417 = extract<39:32>(v5096)
  t418 = extract<31:24>(v5096)
  t419 = extract<23:16>(v5096)
  t420 = extract<15:8>(v5096)
  t421 = extract<63:56>(v5111)
  t422 = extract<55:48>(v5111)
  t423 = extract<47:40>(v5111)
  t424 = extract<39:32>(v5111)
  t425 = extract<31:24>(v5111)
  t426 = extract<23:16>(v5111)
  t427 = extract<15:8>(v5111)
  t428 = extract<63:56>(v5124)
  t429 = extract<55:48>(v5124)
  t430 = extract<47:40>(v5124)
  t431 = extract<39:32>(v5124)
  t432 = extract<31:24>(v5124)
  t433 = extract<23:16>(v5124)
  t434 = extract<15:8>(v5124)
  t435 = extract<63:56>(v5137)
  t436 = extract<55:48>(v5137)
  t437 = extract<47:40>(v5137)
  t438 = extract<39:32>(v5137)
  t439 = extract<31:24>(v5137)
  t440 = extract<23:16>(v5137)
  t441 = extract<15:8>(v5137)
  t442 = extract<63:56>(v5150)
  t443 = extract<55:48>(v5150)
  t444 = extract<47:40>(v5150)
  t445 = extract<39:32>(v5150)
  t446 = extract<31:24>(v5150)
  t447 = extract<23:16>(v5150)
  t448 = extract<15:8>(v5150)
  t449 = extract<63:56>(v7015)
  t450 = extract<55:48>(v7015)
  t451 = extract<47:40>(v7015)
  t452 = extract<39:32>(v7015)
  t453 = extract<31:24>(v7015)
  t454 = extract<23:16>(v7015)
  t455 = extract<15:8>(v7015)
  t456 = (extract<31:0>(v7134) & 0xc63b78)
  t457 = (v7091 - v7084)
  t458 = (extract<31:0>(v7164) | v7141)
  t459 = (v7084 - v7077)
  t460 = (extract<31:0>(v7127) + zext<?>(v7176))
  t461 = (v7182 - v7166)
  t462 = (v7191 + 0x631dbc)
  t463 = extract<63:56>(v7397)
  t464 = extract<55:48>(v7397)
  t465 = extract<47:40>(v7397)
  t466 = extract<39:32>(v7397)
  t467 = extract<31:24>(v7397)
  t468 = extract<23:16>(v7397)
  t469 = extract<15:8>(v7397)
  t470 = extract<63:56>(v7669)
  t471 = extract<55:48>(v7669)
  t472 = extract<47:40>(v7669)
  t473 = extract<39:32>(v7669)
  t474 = extract<31:24>(v7669)
  t475 = extract<23:16>(v7669)
  t476 = extract<15:8>(v7669)
  t477 = extract<63:56>(v7778)
  t478 = extract<55:48>(v7778)
  t479 = extract<47:40>(v7778)
  t480 = extract<39:32>(v7778)
  t481 = extract<31:24>(v7778)
  t482 = extract<23:16>(v7778)
  t483 = extract<15:8>(v7778)
  t484 = (((v7846 == 0) ? 0x1 : 0x0) & 0xce)
  t485 = zext<?>(v7864)
  t486 = extract<63:56>(v7881)
  t487 = extract<55:48>(v7881)
  t488 = extract<47:40>(v7881)
  t489 = extract<39:32>(v7881)
  t490 = extract<31:24>(v7881)
  t491 = extract<23:16>(v7881)
  t492 = extract<15:8>(v7881)
  t493 = extract<63:56>(v8099)
  t494 = extract<55:48>(v8099)
  t495 = extract<47:40>(v8099)
  t496 = extract<39:32>(v8099)
  t497 = extract<31:24>(v8099)
  t498 = extract<23:16>(v8099)
  t499 = extract<15:8>(v8099)
  t500 = extract<63:56>((v7881 + v8554))
  t501 = extract<55:48>((v7881 + v8554))
  t502 = extract<47:40>((v7881 + v8554))
  t503 = extract<39:32>((v7881 + v8554))
  t504 = extract<31:24>((v7881 + v8554))
  t505 = extract<23:16>((v7881 + v8554))
  t506 = extract<15:8>((v7881 + v8554))
  t507 = extract<63:56>(v8844)
  t508 = extract<55:48>(v8844)
  t509 = extract<47:40>(v8844)
  t510 = extract<39:32>(v8844)
  t511 = extract<31:24>(v8844)
  t512 = extract<23:16>(v8844)
  t513 = extract<15:8>(v8844)
  t514 = extract<63:56>(v8857)
  t515 = extract<55:48>(v8857)
  t516 = extract<47:40>(v8857)
  t517 = extract<39:32>(v8857)
  t518 = extract<31:24>(v8857)
  t519 = extract<23:16>(v8857)
  t520 = extract<15:8>(v8857)
  t521 = extract<63:56>(v8896)
  t522 = extract<55:48>(v8896)
  t523 = extract<47:40>(v8896)
  t524 = extract<39:32>(v8896)
  t525 = extract<31:24>(v8896)
  t526 = extract<23:16>(v8896)
  t527 = extract<15:8>(v8896)
  t528 = extract<63:56>(v8909)
  t529 = extract<55:48>(v8909)
  t530 = extract<47:40>(v8909)
  t531 = extract<39:32>(v8909)
  t532 = extract<31:24>(v8909)
  t533 = extract<23:16>(v8909)
  t534 = extract<15:8>(v8909)
  t535 = extract<63:56>(v8922)
  t536 = extract<55:48>(v8922)
  t537 = extract<47:40>(v8922)
  t538 = extract<39:32>(v8922)
  t539 = extract<31:24>(v8922)
  t540 = extract<23:16>(v8922)
  t541 = extract<15:8>(v8922)
  t542 = extract<63:56>(v8935)
  t543 = extract<55:48>(v8935)
  t544 = extract<47:40>(v8935)
  t545 = extract<39:32>(v8935)
  t546 = extract<31:24>(v8935)
  t547 = extract<23:16>(v8935)
  t548 = extract<15:8>(v8935)
  t549 = extract<63:56>(v8065)
  t550 = extract<55:48>(v8065)
  t551 = extract<47:40>(v8065)
  t552 = extract<39:32>(v8065)
  t553 = extract<31:24>(v8065)
  t554 = extract<23:16>(v8065)
  t555 = extract<15:8>(v8065)
  t556 = extract<63:56>(v8779)
  t557 = extract<55:48>(v8779)
  t558 = extract<47:40>(v8779)
  t559 = extract<39:32>(v8779)
  t560 = extract<31:24>(v8779)
  t561 = extract<23:16>(v8779)
  t562 = extract<15:8>(v8779)
  t563 = extract<63:56>(v8288)
  t564 = extract<55:48>(v8288)
  t565 = extract<47:40>(v8288)
  t566 = extract<39:32>(v8288)
  t567 = extract<31:24>(v8288)
  t568 = extract<23:16>(v8288)
  t569 = extract<15:8>(v8288)
  t570 = extract<63:56>(v8433)
  t571 = extract<55:48>(v8433)
  t572 = extract<47:40>(v8433)
  t573 = extract<39:32>(v8433)
  t574 = extract<31:24>(v8433)
  t575 = extract<23:16>(v8433)
  t576 = extract<15:8>(v8433)
  t577 = extract<63:56>(v8526)
  t578 = extract<55:48>(v8526)
  t579 = extract<47:40>(v8526)
  t580 = extract<39:32>(v8526)
  t581 = extract<31:24>(v8526)
  t582 = extract<23:16>(v8526)
  t583 = extract<15:8>(v8526)
  t584 = extract<63:56>(v8661)
  t585 = extract<55:48>(v8661)
  t586 = extract<47:40>(v8661)
  t587 = extract<39:32>(v8661)
  t588 = extract<31:24>(v8661)
  t589 = extract<23:16>(v8661)
  t590 = extract<15:8>(v8661)
  t591 = extract<63:56>(v9271)
  t592 = extract<55:48>(v9271)
  t593 = extract<47:40>(v9271)
  t594 = extract<39:32>(v9271)
  t595 = extract<31:24>(v9271)
  t596 = extract<23:16>(v9271)
  t597 = extract<15:8>(v9271)
  t598 = extract<7:0>(v9559)
  t599 = (0x2 * extract<7:0>(v9559))
  t600 = (0x3 * extract<7:0>(v9559))
  t601 = (0x4 * extract<7:0>(v9559))
  t602 = (0x5 * extract<7:0>(v9559))
  t603 = (0x6 * extract<7:0>(v9559))
  t604 = (0x7 * extract<7:0>(v9559))
  t605 = (0x8 * extract<7:0>(v9559))
  t606 = (0x9 * extract<7:0>(v9559))
  t607 = (0xa * extract<7:0>(v9559))
  t608 = (0xb * extract<7:0>(v9559))
  t609 = (0xc * extract<7:0>(v9559))
  t610 = (0xd * extract<7:0>(v9559))
  t611 = (0xe * extract<7:0>(v9559))
  t612 = (0xf * extract<7:0>(v9559))
  t613 = (0x10 * extract<7:0>(v9559))
  t614 = (0x11 * extract<7:0>(v9559))
  t615 = (0x12 * extract<7:0>(v9559))
  t616 = (0x13 * extract<7:0>(v9559))
  t617 = (0x14 * extract<7:0>(v9559))
  t618 = (0x15 * extract<7:0>(v9559))
  t619 = (0x16 * extract<7:0>(v9559))
  t620 = (0x17 * extract<7:0>(v9559))
  t621 = (0x18 * extract<7:0>(v9559))
  t622 = (0x19 * extract<7:0>(v9559))
  t623 = (0x1a * extract<7:0>(v9559))
  t624 = (0x1b * extract<7:0>(v9559))
  t625 = (0x1c * extract<7:0>(v9559))
  t626 = (0x1d * extract<7:0>(v9559))
  t627 = (0x1e * extract<7:0>(v9559))
  t628 = (0x1f * extract<7:0>(v9559))
  t629 = (0x20 * extract<7:0>(v9559))
  t630 = (0x21 * extract<7:0>(v9559))
  t631 = (0x22 * extract<7:0>(v9559))
  t632 = (0x23 * extract<7:0>(v9559))
  t633 = (0x24 * extract<7:0>(v9559))
  t634 = (0x25 * extract<7:0>(v9559))
  t635 = (0x26 * extract<7:0>(v9559))
  t636 = (0x27 * extract<7:0>(v9559))
  t637 = (0x28 * extract<7:0>(v9559))
  t638 = (0x29 * extract<7:0>(v9559))
  t639 = (0x2a * extract<7:0>(v9559))
  t640 = (0x2b * extract<7:0>(v9559))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14137d158: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c58266: mov rbp, rsp
    rbp = v2783;

    // 0x140c58270: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140c58278: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x140c582dc: imul rcx, rsi
    rcx = v2909;

    // 0x140c582e0: mov rdi, rsi
    rdi = v2865;

    // 0x140c582ff: mov r15, rcx
    r15 = v2967;

    // 0x140c58318: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c5833f: mov rdx, rcx
    rdx = v3016;

    // 0x140c58342: mov r8, rcx
    r8 = v3016;

    // 0x140c58345: xor rdx, rax
    rdx = v3020;

    // 0x140c5834c: mov rcx, rdx
    rcx = v3033;

    // 0x140c58353: mov rsi, rdx
    rsi = v3033;

    // 0x140c58360: mov r11, rsi
    r11 = v3062;

    // 0x140c5836d: mov rsi, r8
    rsi = v3024;

    // 0x140c58370: mov r10, r8
    r10 = v3024;

    // 0x140c58373: xor rsi, rdx
    rsi = v3071;

    // 0x140c5837a: mov rcx, rsi
    rcx = v3084;

    // 0x140c58381: mov r8, rsi
    r8 = v3084;

    // 0x140c58399: mov rbx, r11
    rbx = v3113;

    // 0x140c583bc: mov r8, r10
    r8 = v3075;

    // 0x140c583bf: mov r11, r10
    r11 = v3075;

    // 0x140c583c6: xor r8, rax
    r8 = v3166;

    // 0x140c583cd: mov rcx, r8
    rcx = v3190;

    // 0x140c583d4: mov r10, r8
    r10 = v3190;

    // 0x140c58414: mov r8, r11
    r8 = v3170;

    // 0x140c58417: xor r8, rdx
    r8 = v3293;

    // 0x140c5841e: mov rcx, r8
    rcx = v3304;

    // 0x140c58425: mov r10, r8
    r10 = v3304;

    // 0x140c58458: mov r10, rdx
    r10 = v3388;

    // 0x140c5845b: mov r9, r12
    r9 = v2673;

    // 0x140c5845e: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x140c5846d: mov r8, r11
    r8 = v3394;

    // 0x140c58470: xor r8, rdx
    r8 = t1;

    // 0x140c58473: imul r8, rdx
    r8 = t2;

    // 0x140c58477: mov rcx, r8
    rcx = v3407;

    // 0x140c5847a: shr rcx, 0x3c
    rcx = t3;

    // 0x140c5847e: mov rsi, r8
    rsi = v3407;

    // 0x140c58481: shr rsi, 0x20
    rsi = t4;

    // 0x140c58485: shr rsi, cl
    rsi = t5;

    // 0x140c58492: xor rsi, r8
    rsi = t6;

    // 0x140c58495: imul rsi, rdx
    rsi = t7;

    // 0x140c584a3: mov rdx, r11
    rdx = v3394;

    // 0x140c584a6: xor rdx, rax
    rdx = t8;

    // 0x140c584a9: imul rdx, rax
    rdx = t9;

    // 0x140c584ad: mov rcx, rdx
    rcx = v3476;

    // 0x140c584b0: shr rcx, 0x3c
    rcx = t10;

    // 0x140c584b4: mov r8, rdx
    r8 = v3476;

    // 0x140c584b7: shr r8, 0x20
    r8 = t11;

    // 0x140c584bb: shr r8, cl
    r8 = t12;

    // 0x140c584be: xor r8, rdx
    r8 = t13;

    // 0x140c584c1: imul r8, rax
    r8 = t14;

    // 0x140c584d8: xor r8, rsi
    r8 = t15;

    // 0x140c584e5: xor rax, r8
    rax = t16;

    // 0x140c584ef: sete r13b
    r13 = t17;

    // 0x140c584fd: mov rdx, r11
    rdx = v3394;

    // 0x140c58504: xor rdx, rax
    rdx = t18;

    // 0x140c58507: imul rdx, rax
    rdx = t19;

    // 0x140c5850b: mov rcx, rdx
    rcx = v3598;

    // 0x140c5850e: shr rcx, 0x3c
    rcx = t20;

    // 0x140c58512: mov r8, rdx
    r8 = v3598;

    // 0x140c58515: shr r8, 0x20
    r8 = t21;

    // 0x140c58519: shr r8, cl
    r8 = t22;

    // 0x140c5851c: xor r8, rdx
    r8 = t23;

    // 0x140c5851f: imul r8, rax
    r8 = t24;

    // 0x140c58523: xor r8, rsi
    r8 = t25;

    // 0x140c58534: xor rax, r8
    rax = t26;

    // 0x140c5853e: sete bl
    rbx = t27;

    // 0x140c5854e: mov rdx, r11
    rdx = v3394;

    // 0x140c58551: xor rdx, rax
    rdx = t28;

    // 0x140c58554: imul rdx, rax
    rdx = t29;

    // 0x140c58558: mov rcx, rdx
    rcx = v3693;

    // 0x140c5855b: shr rcx, 0x3c
    rcx = t30;

    // 0x140c5855f: mov r8, rdx
    r8 = v3693;

    // 0x140c58562: shr r8, 0x20
    r8 = t31;

    // 0x140c58566: shr r8, cl
    r8 = t32;

    // 0x140c58569: xor r8, rdx
    r8 = t33;

    // 0x140c5856c: imul r8, rax
    r8 = t34;

    // 0x140c58570: xor r8, rsi
    r8 = t35;

    // 0x140c5857d: xor rax, r8
    rax = t36;

    // 0x140c58587: sete r12b
    r12 = t37;

    // 0x140c585a4: mov r8, rax
    r8 = v3766;

    // 0x140c585a7: mov r11, rax
    r11 = v3766;

    // 0x140c585b1: mov rcx, r8
    rcx = v3792;

    // 0x140c585b8: mov rax, r8
    rax = v3792;

    // 0x140c585cf: mov r10, r11
    r10 = v3783;

    // 0x140c585d9: mov rcx, r10
    rcx = v3839;

    // 0x140c585e0: mov rsi, r10
    rsi = v3839;

    // 0x140c58602: mov r8, r11
    r8 = v3783;

    // 0x140c58610: mov rcx, r8
    rcx = v3912;

    // 0x140c58617: mov r10, r8
    r10 = v3912;

    // 0x140c58659: mov r8, r11
    r8 = v3783;

    // 0x140c58663: mov rcx, r8
    rcx = v4006;

    // 0x140c5866a: mov r10, r8
    r10 = v4006;

    // 0x140c5868b: mov eax, ebx
    rax = t38;

    // 0x140c5868d: and al, r13b
    rax = t39;

    // 0x140c58690: and al, r12b
    rax = t40;

    // 0x140c58693: movzx eax, al
    rax = t41;

    // 0x140c58696: and eax, edi
    rax = t42;

    // 0x140c58698: mov rdi, rax
    rdi = v4084;

    // 0x140c586b8: mov rcx, qword ptr [r9 + 0x198]
    rcx = v2729;

    // 0x140c586c9: mov r10, rcx
    r10 = v4151;

    // 0x140c586cc: mov r11, rcx
    r11 = v4151;

    // 0x140c586d6: mov rcx, r10
    rcx = v4166;

    // 0x140c586dd: mov rdx, r10
    rdx = v4166;

    // 0x140c586f8: mov r10, r11
    r10 = v4157;

    // 0x140c58702: mov rcx, r10
    rcx = v4217;

    // 0x140c58709: mov r9, r10
    r9 = v4217;

    // 0x140c58720: mov r12, qword ptr [rbp - 8]
    r12 = v2988;

    // 0x140c58745: mov r10, r11
    r10 = v4157;

    // 0x140c58748: mov r15, r11
    r15 = v4157;

    // 0x140c58759: mov rcx, r10
    rcx = v4318;

    // 0x140c58760: mov r11, r10
    r11 = v4318;

    // 0x140c58799: mov r11, r15
    r11 = v4298;

    // 0x140c587a3: mov rcx, r11
    rcx = v4406;

    // 0x140c587aa: mov r15, r11
    r15 = v4406;

    // 0x140c587e6: mov r8, rax
    r8 = v4257;

    // 0x140c587e9: mov r9, rax
    r9 = v4257;

    // 0x140c587f3: or r8, rdi
    r8 = v4091;

    // 0x140c58812: mov rsi, rax
    rsi = v4541;

    // 0x140c58815: or rsi, rdi
    rsi = v4567;

    // 0x140c5881c: mov rax, rsi
    rax = v4569;

    // 0x140c5881f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3529;

    // 0x140c58829: mov r15, rax
    r15 = v4591;

    // 0x140c58833: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3153;

    // 0x140c58837: mov r11, rsi
    r11 = v4611;

    // 0x140c5883a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3264;

    // 0x140c58848: mov rax, r8
    rax = v4523;

    // 0x140c5884b: or rax, r11
    rax = t43;

    // 0x140c5884e: mov r11, qword ptr [rbp - 0x100]
    r11 = v3375;

    // 0x140c58855: mov r8, r11
    r8 = v4644;

    // 0x140c5885b: or r8, rdx
    r8 = v4648;

    // 0x140c5885e: or r8, rax
    r8 = t44;

    // 0x140c5886b: imul rax, r8
    rax = t45;

    // 0x140c58879: add r8, rax
    r8 = t46;

    // 0x140c58888: mov rax, rsi
    rax = v4611;

    // 0x140c58892: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2807;

    // 0x140c5889b: mov r15, r12
    r15 = v4266;

    // 0x140c588a0: mov r11, rsi
    r11 = v4726;

    // 0x140c588a3: mov r14, qword ptr [rbp - 0x18]
    r14 = v2969;

    // 0x140c588aa: or rax, rdi
    rax = v4589;

    // 0x140c588b0: and r13b, byte ptr [rbp - 0x60]
    r13 = t47;

    // 0x140c588b4: and r13b, byte ptr [rbp - 0x78]
    r13 = t48;

    // 0x140c588b8: movzx edx, r13b
    rdx = t49;

    // 0x140c588bc: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2921;

    // 0x140c588c3: and edx, r12d
    rdx = t50;

    // 0x140c588c6: or rax, r9
    rax = v4759;

    // 0x140c588c9: or rax, rdx
    rax = t51;

    // 0x140c588cf: or rax, rcx
    rax = t52;

    // 0x140c588d2: or rax, r10
    rax = v4810;

    // 0x140c588df: imul rcx, rax
    rcx = t53;

    // 0x140c588ed: mul rdx
    rax = t54;
    rdx = t55;

    // 0x140c588f0: add rdx, rcx
    rdx = t56;

    // 0x140c588f3: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3392;

    // 0x140c588fa: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x140c58905: mov r10, qword ptr [rbp - 0x98]
    r10 = v3436;

    // 0x140c58925: sub rdi, rcx
    rdi = t57;

    // 0x140c5892f: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x140c58933: add rcx, rdi
    rcx = t58;

    // 0x140c5893a: imul r8, qword ptr [rsi + 0xe8]
    r8 = t59;

    // 0x140c58953: add rax, rcx
    rax = t60;

    // 0x140c58967: adc rcx, rdx
    rcx = t61;

    // 0x140c58983: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x140c5899b: imul rcx, rax
    rcx = t62;

    // 0x140c589a6: mov rax, rcx
    rax = v5012;

    // 0x140c589a9: shr rax, 0x28
    rax = t63;

    // 0x140c589ad: add rcx, 0x20
    rcx = t64;

    // 0x140c589bb: and rcx, rdx
    rcx = t65;

    // 0x140c589c2: adc eax, 0
    rax = t66;

    // 0x140c589c5: mov rdx, qword ptr [rsi]
    rdx = v2710;

    // 0x140c589cc: mov rdx, qword ptr [rsi + 0x50]
    rdx = v2054;

    // 0x140c589d7: mov rdx, qword ptr [rsi + 0x88]
    rdx = v2058;

    // 0x140c589e5: mov r8, qword ptr [rsi + 0xc0]
    r8 = v2390;

    // 0x140c589ec: mov rdx, qword ptr [rsi + 0xf8]
    rdx = v2053;

    // 0x140c589fa: mov rdx, qword ptr [rsi + 0x100]
    rdx = v2055;

    // 0x140c58a08: mov rdx, qword ptr [rsi + 0x120]
    rdx = v2057;

    // 0x140c58a16: mov rdx, qword ptr [rsi + 0x158]
    rdx = v2059;

    // 0x140c58a3c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2931;

    // 0x140c58a48: shl rax, 0x28
    rax = t67;

    // 0x140c58a4c: or rax, rcx
    rax = t68;

    // 0x140c58a68: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2835;

    // 0x140c58a6c: or rcx, r14
    rcx = v4743;

    // 0x140c58a6f: mov r9, r14
    r9 = v4743;

    // 0x140c58a79: mov rdx, rsi
    rdx = v5248;

    // 0x140c58a7c: sub rdx, rax
    rdx = t69;

    // 0x140c58a7f: imul rdx, rcx
    rdx = v5252;

    // 0x140c58a97: mov rdx, rsi
    rdx = v5248;

    // 0x140c58aa0: mov rsi, rdx
    rsi = v5296;

    // 0x140c58ab0: imul rdx, rcx
    rdx = v5308;

    // 0x140c58b54: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2805;

    // 0x140c58b5b: mov rax, rdx
    rax = v5581;

    // 0x140c58b8f: imul r14, r12
    r14 = v5625;

    // 0x140c58bb3: imul rcx, r9
    rcx = v5664;

    // 0x140c58bb7: mov rax, qword ptr [rbp - 0x10]
    rax = v2880;

    // 0x140c58bc1: mov rdi, rax
    rdi = v5686;

    // 0x140c58bdb: add r14, rax
    r14 = v5718;

    // 0x140c58c0c: imul rcx, r12
    rcx = v5773;

    // 0x140c58c1c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3001;

    // 0x140c58c23: mov rdi, rcx
    rdi = v5798;

    // 0x140c58c29: mov rsi, rcx
    rsi = v5798;

    // 0x140c58c2c: mov rbx, rcx
    rbx = v5798;

    // 0x140c58c3d: mov rdx, rcx
    rdx = v5827;

    // 0x140c58c4b: mov rax, r9
    rax = v5840;

    // 0x140c58c5d: add rax, r8
    rax = v5853;

    // 0x140c58c60: mov r10, rax
    r10 = v5868;

    // 0x140c58c63: add rax, rdx
    rax = v5833;

    // 0x140c58c73: mov rdx, rax
    rdx = v5878;

    // 0x140c58cc4: mov r8, rdx
    r8 = v5897;

    // 0x140c58ccb: mov rax, rbx
    rax = v5811;

    // 0x140c58d98: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5538;

    // 0x140c58db9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5328;

    // 0x140c58dfa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5736;

    // 0x140c58e09: mov rax, rdx
    rax = v6465;

    // 0x140c58e0f: mov rdx, rcx
    rdx = v6493;

    // 0x140c58e1f: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6515;

    // 0x140c58e3e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3075;

    // 0x140c58e42: xor rdi, rsi
    rdi = v6545;

    // 0x140c58e49: mov rcx, rdi
    rcx = v6556;

    // 0x140c58e50: mov r8, rdi
    r8 = v6556;

    // 0x140c58e79: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3394;

    // 0x140c58e7d: xor rsi, rax
    rsi = t70;

    // 0x140c58e80: imul rsi, rax
    rsi = t71;

    // 0x140c58e84: mov rcx, rsi
    rcx = v6620;

    // 0x140c58e87: shr rcx, 0x3c
    rcx = t72;

    // 0x140c58e8b: mov rdi, rsi
    rdi = v6620;

    // 0x140c58e8e: shr rdi, 0x20
    rdi = t73;

    // 0x140c58e92: shr rdi, cl
    rdi = t74;

    // 0x140c58e9d: xor rdi, rsi
    rdi = t75;

    // 0x140c58ea0: imul rdi, rax
    rdi = t76;

    // 0x140c58ea4: xor rdi, qword ptr [rbp - 0x40]
    rdi = t77;

    // 0x140c58ec7: sub rcx, rax
    rcx = v6699;

    // 0x140c58eca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3529;

    // 0x140c58ed1: imul rcx, rdx
    rcx = v6701;

    // 0x140c58ed5: add rcx, rax
    rcx = v6711;

    // 0x140c58ed8: sub rdi, rcx
    rdi = t78;

    // 0x140c58ee5: add rax, rdi
    rax = t79;

    // 0x140c58ee8: imul rax, qword ptr [rbp - 0xd0]
    rax = t80;

    // 0x140c58ef0: add rax, rcx
    rax = t81;

    // 0x140c58efd: mov r8, qword ptr [rbp - 0x50]
    r8 = v3783;

    // 0x140c58f08: mov rcx, r8
    rcx = v6764;

    // 0x140c58f0f: mov rdi, r8
    rdi = v6764;

    // 0x140c58f31: sub rsi, rax
    rsi = t82;

    // 0x140c58f34: imul rsi, qword ptr [rbp - 0x90]
    rsi = v6813;

    // 0x140c58f3c: sub rdi, rax
    rdi = t83;

    // 0x140c58f3f: sub rdi, rsi
    rdi = t84;

    // 0x140c58f4c: mov r10, qword ptr [rbp - 0x110]
    r10 = v4157;

    // 0x140c58f5a: mov rcx, r10
    rcx = v6852;

    // 0x140c58f61: mov r8, r10
    r8 = v6852;

    // 0x140c58f75: add rcx, rdi
    rcx = t85;

    // 0x140c58f86: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4257;

    // 0x140c58f91: lea rdi, [rsi + rcx]
    rdi = v6821;

    // 0x140c58f95: add rdi, rax
    rdi = t86;

    // 0x140c58f98: sub r8, rax
    r8 = t87;

    // 0x140c58f9b: sub r8, rsi
    r8 = t88;

    // 0x140c58f9e: sub r8, rcx
    r8 = v6933;

    // 0x140c58fab: sub rax, rdi
    rax = t89;

    // 0x140c58fae: mov r11, qword ptr [rbp - 0x140]
    r11 = v4554;

    // 0x140c58fb9: sub r8, rax
    r8 = v6941;

    // 0x140c58fc6: add rcx, r8
    rcx = t90;

    // 0x140c58fc9: add rdi, qword ptr [rbp - 0x78]
    rdi = t91;

    // 0x140c58fcd: add rdi, rax
    rdi = v6983;

    // 0x140c58fda: add rax, rdi
    rax = t92;

    // 0x140c58fdd: mov r15, qword ptr [rbp - 0x130]
    r15 = v4490;

    // 0x140c58fe8: add rax, rcx
    rax = v7001;

    // 0x140c58ff9: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5111;

    // 0x140c59000: mov rax, r13
    rax = v7036;

    // 0x140c59003: and rax, rsi
    rax = t93;

    // 0x140c59006: add rax, rax
    rax = t94;

    // 0x140c59009: add rsi, r13
    rsi = t95;

    // 0x140c5900c: mov r8, rsi
    r8 = v7055;

    // 0x140c5900f: sub rsi, rax
    rsi = t96;

    // 0x140c59012: mov r9, r13
    r9 = v7036;

    // 0x140c5901f: and r9, rax
    r9 = t97;

    // 0x140c59022: and r8, rax
    r8 = t98;

    // 0x140c59025: and rsi, rax
    rsi = t99;

    // 0x140c59028: mov r14, qword ptr [rbp - 0x80]
    r14 = v2807;

    // 0x140c59043: add rcx, qword ptr [rbp - 0x60]
    rcx = v4847;

    // 0x140c59047: mov r10, r13
    r10 = v7036;

    // 0x140c5904a: mov rdi, r13
    rdi = v7036;

    // 0x140c5904d: shr rdi, 0x28
    rdi = t100;

    // 0x140c59051: shr r10, 0x27
    r10 = t101;

    // 0x140c59055: and r10d, 0xc63b78
    r10 = t102;

    // 0x140c59061: seta bl
    rbx = t103;

    // 0x140c59064: or ebx, r10d
    rbx = t104;

    // 0x140c5906a: adc edi, 0
    rdi = t105;

    // 0x140c5906d: sub edi, ebx
    rdi = t106;

    // 0x140c5906f: add edi, 0x631dbc
    rdi = t107;

    // 0x140c59075: shl rdi, 0x28
    rdi = t108;

    // 0x140c59079: add rdi, rsi
    rdi = t109;

    // 0x140c5907c: mov r8, qword ptr [rbp - 0x128]
    r8 = v4883;

    // 0x140c59083: add rdi, r8
    rdi = t110;

    // 0x140c59097: add rsi, r8
    rsi = t111;

    // 0x140c5909a: imul rdi, rdx
    rdi = v7226;

    // 0x140c5909e: add rcx, rdi
    rcx = t112;

    // 0x140c590a1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4904;

    // 0x140c590a5: sub rdx, rdi
    rdx = t113;

    // 0x140c590a8: sub rsi, rdi
    rsi = t114;

    // 0x140c590ab: mov rdi, rdx
    rdi = v7273;

    // 0x140c590ae: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4084;

    // 0x140c590b5: imul rdi, r10
    rdi = t115;

    // 0x140c590b9: sub rsi, rdi
    rsi = t116;

    // 0x140c590c6: add r8, rsi
    r8 = t117;

    // 0x140c590c9: add rcx, rdi
    rcx = t118;

    // 0x140c590cc: mov rsi, rdx
    rsi = v7273;

    // 0x140c590cf: sub rsi, rdi
    rsi = t119;

    // 0x140c590d2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4541;

    // 0x140c590d9: imul r8, rbx
    r8 = v7307;

    // 0x140c590dd: add rcx, r8
    rcx = t120;

    // 0x140c590e0: sub rsi, r8
    rsi = t121;

    // 0x140c590e3: mov rdx, r15
    rdx = v7009;

    // 0x140c590e6: or rdx, r11
    rdx = v6959;

    // 0x140c590ed: or rdx, r12
    rdx = v6909;

    // 0x140c590f8: add rsi, rcx
    rsi = v7339;

    // 0x140c5910c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3394;

    // 0x140c59110: sub rcx, rsi
    rcx = t122;

    // 0x140c5911d: add rdi, rcx
    rdi = t123;

    // 0x140c59128: mov r8, r15
    r8 = v7009;

    // 0x140c5912b: mov r13, r15
    r13 = v7009;

    // 0x140c5912e: or r8, r12
    r8 = v6909;

    // 0x140c59131: mov r15, r12
    r15 = v6909;

    // 0x140c59134: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5224;

    // 0x140c5913b: or rdx, rcx
    rdx = v7449;

    // 0x140c5913e: or rdx, r11
    rdx = v6959;

    // 0x140c59141: or rdx, r8
    rdx = v7460;

    // 0x140c59155: add r8, rdi
    r8 = v7502;

    // 0x140c59169: mov r8, qword ptr [rbp - 0x50]
    r8 = v3783;

    // 0x140c5918e: add rdx, rdi
    rdx = v7560;

    // 0x140c591a2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5083;

    // 0x140c591a9: sub rdx, rsi
    rdx = t124;

    // 0x140c591b6: add rdi, rdx
    rdi = t125;

    // 0x140c591b9: mov r8, qword ptr [rbp - 0x20]
    r8 = v2835;

    // 0x140c591bd: or rcx, r8
    rcx = v7616;

    // 0x140c591c0: or rcx, r11
    rcx = v6959;

    // 0x140c591c3: or rcx, rbx
    rcx = v7333;

    // 0x140c591c6: or rcx, r13
    rcx = v7632;

    // 0x140c591c9: mov r12, qword ptr [rbp - 0x158]
    r12 = v4523;

    // 0x140c591d0: or rcx, r12
    rcx = t126;

    // 0x140c591d3: imul rcx, rdi
    rcx = t127;

    // 0x140c591e4: add rdx, rcx
    rdx = t128;

    // 0x140c591f8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5096;

    // 0x140c591ff: imul rcx, rdx
    rcx = t129;

    // 0x140c59203: mov rsi, r10
    rsi = v7291;

    // 0x140c59206: mov r11, r10
    r11 = v7291;

    // 0x140c59209: mov r10, qword ptr [rbp - 0x88]
    r10 = v3529;

    // 0x140c59210: or rsi, r10
    rsi = t130;

    // 0x140c59213: imul rsi, rdx
    rsi = t131;

    // 0x140c59221: imul rdi, rsi
    rdi = t132;

    // 0x140c59225: add rdi, rcx
    rdi = t133;

    // 0x140c59232: imul rcx, rdx
    rcx = t134;

    // 0x140c59240: imul rdx, rsi
    rdx = t135;

    // 0x140c59244: add rdx, rcx
    rdx = t136;

    // 0x140c59247: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4569;

    // 0x140c5924b: or rcx, r13
    rcx = v7747;

    // 0x140c59252: or rcx, r15
    rcx = v7749;

    // 0x140c59255: imul rdx, rcx
    rdx = v7739;

    // 0x140c59259: add rdx, rdi
    rdx = t137;

    // 0x140c59263: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3658;

    // 0x140c5926a: or r9, qword ptr [rbp - 0xc0]
    r9 = t138;

    // 0x140c5927e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2805;

    // 0x140c59290: mov rsi, r8
    rsi = v7616;

    // 0x140c59296: or r9, qword ptr [rbp - 0x1a8]
    r9 = t139;

    // 0x140c5929d: setne bl
    rbx = t140;

    // 0x140c592a0: or bl, sil
    rbx = t140;

    // 0x140c592a3: and bl, al
    rbx = t141;

    // 0x140c592a5: movzx eax, bl
    rax = t142;

    // 0x140c592a8: or rax, rcx
    rax = t143;

    // 0x140c592b9: imul rcx, rax
    rcx = t144;

    // 0x140c592c1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3436;

    // 0x140c592c8: mov rcx, rdi
    rcx = v7896;

    // 0x140c592cb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3001;

    // 0x140c592e4: add rax, qword ptr [rbp - 0x70]
    rax = v3075;

    // 0x140c59300: mov rcx, rdx
    rcx = v7900;

    // 0x140c5930e: add rcx, rsi
    rcx = v7922;

    // 0x140c59311: add r14, rsi
    r14 = v7922;

    // 0x140c59314: mov rdx, qword ptr [rbp - 8]
    rdx = v6362;

    // 0x140c59318: add rdx, rcx
    rdx = v7961;

    // 0x140c5931b: add rcx, qword ptr [rbp - 0xa8]
    rcx = v6465;

    // 0x140c59322: imul rdx, r10
    rdx = v7963;

    // 0x140c59326: add rax, rdx
    rax = v7979;

    // 0x140c5932f: mov rdx, r14
    rdx = v7991;

    // 0x140c59332: mov rsi, r11
    rsi = v7698;

    // 0x140c59335: imul rdx, r11
    rdx = t145;

    // 0x140c59339: add rax, rdx
    rax = t146;

    // 0x140c5933c: sub rcx, rdx
    rcx = t147;

    // 0x140c5933f: sub r14, rdx
    r14 = t148;

    // 0x140c59342: mov r11, qword ptr [rbp - 0x90]
    r11 = v4541;

    // 0x140c59349: imul rcx, r11
    rcx = v8023;

    // 0x140c5934d: add rax, rcx
    rax = t149;

    // 0x140c59350: sub r14, rcx
    r14 = t150;

    // 0x140c59358: add r14, rax
    r14 = v8045;

    // 0x140c5935b: mov rax, qword ptr [rbp - 0xd8]
    rax = v4591;

    // 0x140c59362: or rax, r13
    rax = v8073;

    // 0x140c59365: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5111;

    // 0x140c5936c: sub rcx, qword ptr [rbp - 0x68]
    rcx = v8082;

    // 0x140c59370: or rax, r12
    rax = t151;

    // 0x140c59373: imul rax, rcx
    rax = t152;

    // 0x140c5937e: mov r8, qword ptr [rbp - 0x100]
    r8 = v3375;

    // 0x140c59385: or r8, r10
    r8 = v8114;

    // 0x140c59388: mov r9, r10
    r9 = v7700;

    // 0x140c593a0: mov rbx, qword ptr [rbp - 0x160]
    rbx = v5124;

    // 0x140c593a7: imul rdx, rbx
    rdx = t153;

    // 0x140c593ab: or r8, rsi
    r8 = t154;

    // 0x140c593ae: imul r8, rbx
    r8 = t155;

    // 0x140c593bc: mov rax, r8
    rax = v8149;

    // 0x140c593bf: imul rax, rsi
    rax = t156;

    // 0x140c593c3: add rax, rdx
    rax = t157;

    // 0x140c593c6: imul r8, rcx
    r8 = t158;

    // 0x140c593d4: mov r13, qword ptr [rbp - 0x80]
    r13 = v2807;

    // 0x140c593ec: imul rcx, rbx
    rcx = t159;

    // 0x140c593f0: imul rbx, rsi
    rbx = t160;

    // 0x140c593f4: add rcx, r8
    rcx = t161;

    // 0x140c593f7: add r15, rcx
    r15 = t162;

    // 0x140c593fa: imul r15, r11
    r15 = v8212;

    // 0x140c593fe: sub r8, r15
    r8 = t163;

    // 0x140c59401: add r8, rbx
    r8 = t164;

    // 0x140c59404: add rcx, qword ptr [rbp - 0x110]
    rcx = t165;

    // 0x140c5940b: sub rcx, r15
    rcx = t166;

    // 0x140c5940e: add r15, rax
    r15 = t167;

    // 0x140c59419: sub rcx, r8
    rcx = v8248;

    // 0x140c5941c: add r15, r8
    r15 = v8256;

    // 0x140c59424: add r15, rcx
    r15 = v8276;

    // 0x140c59431: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5137;

    // 0x140c59438: imul rcx, rsi
    rcx = t168;

    // 0x140c5943c: mov rdx, rdi
    rdx = v7896;

    // 0x140c5943f: mov r10, rdi
    r10 = v7896;

    // 0x140c59454: add rax, rcx
    rax = v8300;

    // 0x140c59461: mov rcx, rsi
    rcx = v8298;

    // 0x140c59464: mov rdi, rsi
    rdi = v8298;

    // 0x140c59467: imul rcx, r11
    rcx = t169;

    // 0x140c59478: add rsi, rcx
    rsi = t170;

    // 0x140c59493: add rdx, rsi
    rdx = t171;

    // 0x140c59496: mov r8, qword ptr [rbp - 0x38]
    r8 = v7749;

    // 0x140c5949a: or r8, r12
    r8 = t172;

    // 0x140c594a0: imul r11, rdi
    r11 = t173;

    // 0x140c594a4: add rdx, rcx
    rdx = v8361;

    // 0x140c594a7: add r11, rcx
    r11 = v8385;

    // 0x140c594aa: mov rsi, r9
    rsi = v8123;

    // 0x140c594ad: imul rdx, r9
    rdx = v8389;

    // 0x140c594b1: add rax, rdx
    rax = t174;

    // 0x140c594b4: sub r11, rdx
    r11 = t175;

    // 0x140c594b7: imul r11, r8
    r11 = t176;

    // 0x140c594bb: mov rdi, r8
    rdi = v8371;

    // 0x140c594be: add r11, rax
    r11 = t177;

    // 0x140c594cb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4862;

    // 0x140c594e4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4847;

    // 0x140c594e8: add rax, rdx
    rax = v8455;

    // 0x140c594f8: mov r9, r13
    r9 = v8175;

    // 0x140c594fb: sub rcx, rdx
    rcx = t178;

    // 0x140c59508: add rdx, rcx
    rdx = t179;

    // 0x140c5950b: add rdx, r8
    rdx = v8486;

    // 0x140c5950e: imul rdx, rsi
    rdx = v8494;

    // 0x140c59512: add rax, rdx
    rax = t180;

    // 0x140c59515: sub r8, rdx
    r8 = t181;

    // 0x140c59518: imul r8, rdi
    r8 = t182;

    // 0x140c5951c: add r8, rax
    r8 = t183;

    // 0x140c5951f: mov rcx, r10
    rcx = v8306;

    // 0x140c59522: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5150;

    // 0x140c59549: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7817;

    // 0x140c59561: add rax, rdx
    rax = v8536;

    // 0x140c59564: mov rcx, r13
    rcx = v8575;

    // 0x140c59567: sub rcx, rdx
    rcx = t184;

    // 0x140c5957b: add rcx, rdx
    rcx = t185;

    // 0x140c5957e: add rcx, rbx
    rcx = v8621;

    // 0x140c59581: imul rcx, rsi
    rcx = v8629;

    // 0x140c59585: add rax, rcx
    rax = t186;

    // 0x140c59588: sub rbx, rcx
    rbx = t187;

    // 0x140c5958b: imul rbx, rdi
    rbx = t188;

    // 0x140c5958f: add rbx, rax
    rbx = t189;

    // 0x140c59592: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4961;

    // 0x140c59599: mov rdx, qword ptr [rbp - 0x180]
    rdx = v5163;

    // 0x140c595a4: mov rax, qword ptr [rbp - 0x188]
    rax = v4940;

    // 0x140c595b2: mov r9, rdx
    r9 = v8680;

    // 0x140c595b5: add r9, rcx
    r9 = v8673;

    // 0x140c595b8: add r9, qword ptr [rbp - 0x198]
    r9 = v4982;

    // 0x140c595c9: mov r10, qword ptr [rbp - 0x68]
    r10 = v5180;

    // 0x140c595cd: mov rax, r10
    rax = v8715;

    // 0x140c595d3: add rax, rax
    rax = v8719;

    // 0x140c595d6: add r12, r10
    r12 = v8713;

    // 0x140c595d9: mov rdx, r12
    rdx = v8734;

    // 0x140c595dc: sub r12, rax
    r12 = v8734;

    // 0x140c595e9: mov rsi, r10
    rsi = v8715;

    // 0x140c595f5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8099;

    // 0x140c595fc: add rdi, r10
    rdi = v8777;

    // 0x140c595ff: mov rax, r10
    rax = v8715;

    // 0x140c5961f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3392;

    // 0x140c59626: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7015;

    // 0x140c5962d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7397;

    // 0x140c59635: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7506;

    // 0x140c5963d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7568;

    // 0x140c59645: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7669;

    // 0x140c59650: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7778;

    // 0x140c5965e: mov rsi, qword ptr [rbp - 0x20]
    rsi = t190;

    // 0x140c59669: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v4923;

    // 0x140c596a8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8679;

    // 0x140c596b3: mov r11, rdx
    r11 = v8842;

    // 0x140c596c7: mov rsi, rax
    rsi = v9071;

    // 0x140c596ca: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3436;

    // 0x140c596f1: add rdx, rax
    rdx = v9071;

    // 0x140c5970c: mov r10, qword ptr [rbp - 0x88]
    r10 = v3529;

    // 0x140c59713: imul r13, r10
    r13 = v9131;

    // 0x140c59717: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v5012;

    // 0x140c5971e: add rsi, rcx
    rsi = t191;

    // 0x140c59721: sub rsi, r13
    rsi = t192;

    // 0x140c59724: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4084;

    // 0x140c5972b: imul rsi, r9
    rsi = t193;

    // 0x140c59735: sub rax, rsi
    rax = t194;

    // 0x140c59738: mov r8, rsi
    r8 = v9165;

    // 0x140c59745: add rsi, rax
    rsi = t195;

    // 0x140c59748: add rcx, qword ptr [rbp - 0x1c0]
    rcx = t196;

    // 0x140c59752: sub rcx, r13
    rcx = t197;

    // 0x140c59755: add rdx, r8
    rdx = t198;

    // 0x140c59758: sub rcx, r8
    rcx = t199;

    // 0x140c5975b: mov r8, qword ptr [rbp - 0x90]
    r8 = v4541;

    // 0x140c59762: imul rsi, r8
    rsi = v9197;

    // 0x140c59766: add rdx, rsi
    rdx = t200;

    // 0x140c59769: sub rcx, rsi
    rcx = t201;

    // 0x140c59771: add rcx, rdx
    rcx = v9251;

    // 0x140c597ba: add rcx, rdx
    rcx = v9331;

    // 0x140c597bd: imul rcx, r10
    rcx = v9333;

    // 0x140c597d1: imul rsi, r9
    rsi = t202;

    // 0x140c597d5: sub rdx, rsi
    rdx = t203;

    // 0x140c597e2: add rdi, rdx
    rdi = t204;

    // 0x140c597e5: imul rdi, r8
    rdi = v9377;

    // 0x140c597e9: sub rdx, rdi
    rdx = t205;

    // 0x140c597f6: add r8, rdx
    r8 = t206;

    // 0x140c59801: sub rdx, r8
    rdx = v9389;

    // 0x140c5980e: add r9, rdx
    r9 = t207;

    // 0x140c59816: add rax, qword ptr [rbp - 0x28]
    rax = v5109;

    // 0x140c5981d: add rax, rsi
    rax = t208;

    // 0x140c59820: add rax, rdi
    rax = t209;

    // 0x140c59823: add rax, r8
    rax = v9457;

    // 0x140c59826: add rax, r9
    rax = v9465;

    // 0x140c59833: add rcx, rax
    rcx = t210;

    // 0x140c59836: add rcx, qword ptr [rbp - 0x18]
    rcx = t211;

    // 0x140c5983a: mov r12, r11
    r12 = v9038;

    // 0x140c59844: pop rbp
    rbp = v2057;

    // 0x1404201b6: mov rsp, r12
    rsp = v9499;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8857;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8870;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8883;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8896;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8909;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8935;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8065;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8779;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8288;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8433;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8526;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8661;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9271;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404201c6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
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
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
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
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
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
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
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

    // 0x140489d22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14137d169: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14137d177: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14137d18c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc3;
    *(uint8_t*)0x7fff001fefe6 = 0xbb;
    *(uint8_t*)0x7fff001fefe5 = 0xde;
    *(uint8_t*)0x7fff001fefe4 = 0x9c;
    *(uint8_t*)0x7fff001fefe3 = 0x3;
    *(uint8_t*)0x7fff001fefe2 = 0x31;
    *(uint8_t*)0x7fff001fefe1 = 0x23;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140c58265: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c58299: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2c4dc66afe47cecd;

    // 0x140c582a0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2835;

    // 0x140c582b0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2c4dc66afe47cece;

    // 0x140c582be: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140c582c8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2880;

    // 0x140c582e9: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2931;

    // 0x140c582f9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1018a94dbef6e468;

    // 0x140c5830e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe1a88147344062b4;

    // 0x140c58314: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2988;

    // 0x140c58320: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3001;

    // 0x140c583ae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x140c583c2: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3075;

    // 0x140c583e8: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3135;

    // 0x140c583fe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3264;

    // 0x140c58447: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf68076dd6b7704bd;

    // 0x140c5844e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3375;

    // 0x140c5848b: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3436;

    // 0x140c584c8: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v2921;

    // 0x140c584d1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3529;

    // 0x140c584e8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t296;
    *(uint8_t*)0x7fff001fed76 = t297;
    *(uint8_t*)0x7fff001fed75 = t298;
    *(uint8_t*)0x7fff001fed74 = t299;
    *(uint8_t*)0x7fff001fed73 = t300;
    *(uint8_t*)0x7fff001fed72 = t301;
    *(uint8_t*)0x7fff001fed71 = t302;
    *(uint64_t*)0x7fff001fed70 = v3556;

    // 0x140c58500: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t303;
    *(uint8_t*)0x7fff001fedde = t304;
    *(uint8_t*)0x7fff001feddd = t305;
    *(uint8_t*)0x7fff001feddc = t306;
    *(uint8_t*)0x7fff001feddb = t307;
    *(uint8_t*)0x7fff001fedda = t308;
    *(uint8_t*)0x7fff001fedd9 = t309;
    *(uint64_t*)0x7fff001fedd8 = v3394;

    // 0x140c58526: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t310;
    *(uint8_t*)0x7fff001fedf6 = t311;
    *(uint8_t*)0x7fff001fedf5 = t312;
    *(uint8_t*)0x7fff001fedf4 = t313;
    *(uint8_t*)0x7fff001fedf3 = t314;
    *(uint8_t*)0x7fff001fedf2 = t315;
    *(uint8_t*)0x7fff001fedf1 = t316;
    *(uint64_t*)0x7fff001fedf0 = v3461;

    // 0x140c58537: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t317;
    *(uint8_t*)0x7fff001fec86 = t318;
    *(uint8_t*)0x7fff001fec85 = t319;
    *(uint8_t*)0x7fff001fec84 = t320;
    *(uint8_t*)0x7fff001fec83 = t321;
    *(uint8_t*)0x7fff001fec82 = t322;
    *(uint8_t*)0x7fff001fec81 = t323;
    *(uint64_t*)0x7fff001fec80 = v3658;

    // 0x140c58580: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t324;
    *(uint8_t*)0x7fff001fec8e = t325;
    *(uint8_t*)0x7fff001fec8d = t326;
    *(uint8_t*)0x7fff001fec8c = t327;
    *(uint8_t*)0x7fff001fec8b = t328;
    *(uint8_t*)0x7fff001fec8a = t329;
    *(uint8_t*)0x7fff001fec89 = t330;
    *(uint64_t*)0x7fff001fec88 = v3742;

    // 0x140c58593: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v3392;

    // 0x140c58605: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3783;

    // 0x140c58638: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3879;

    // 0x140c5868b: mov eax, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x140c58693: movzx eax, al
    *(bytes<0>*)<sym> = t332;
    *(bytes<0>*)<sym> = t333;

    // 0x140c58696: and eax, edi
    *(bytes<0>*)<sym> = t334;

    // 0x140c5869b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t335;
    *(uint8_t*)0x7fff001fed66 = t336;
    *(uint8_t*)0x7fff001fed65 = t337;
    *(uint8_t*)0x7fff001fed64 = t338;
    *(uint8_t*)0x7fff001fed63 = t339;
    *(uint8_t*)0x7fff001fed62 = t340;
    *(uint8_t*)0x7fff001fed61 = t341;
    *(uint64_t*)0x7fff001fed60 = v4084;

    // 0x140c586a2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2969;

    // 0x140c586a9: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xc3;
    *(uint8_t*)0x7fff001fedb6 = 0xbb;
    *(uint8_t*)0x7fff001fedb5 = 0xde;
    *(uint8_t*)0x7fff001fedb4 = 0x9c;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0x31;
    *(uint8_t*)0x7fff001fedb1 = 0x23;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x140c58734: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x863bec5ba8aab0a7;

    // 0x140c5874b: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x14;
    *(uint8_t*)0x7fff001fed26 = 0x8e;
    *(uint8_t*)0x7fff001fed25 = 0x12;
    *(uint8_t*)0x7fff001fed24 = 0xd2;
    *(uint8_t*)0x7fff001fed23 = 0x7b;
    *(uint8_t*)0x7fff001fed22 = 0x6;
    *(uint8_t*)0x7fff001fed21 = 0xdc;
    *(uint64_t*)0x7fff001fed20 = v4157;

    // 0x140c58771: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x80;
    *(uint8_t*)0x7fff001fecee = 0x73;
    *(uint8_t*)0x7fff001feced = 0x73;
    *(uint8_t*)0x7fff001fecec = 0xe9;
    *(uint8_t*)0x7fff001feceb = 0xde;
    *(uint8_t*)0x7fff001fecea = 0xf5;
    *(uint8_t*)0x7fff001fece9 = 0xcb;
    *(uint64_t*)0x7fff001fece8 = v4253;

    // 0x140c58788: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x235c7e3448c7db2f;

    // 0x140c587d3: cmp r15, r11
    *(bytes<0>*)<sym> = 0xa7de5a2b5fb2dcf5;

    // 0x140c587df: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4490;

    // 0x140c587ec: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4257;

    // 0x140c587f6: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t342;
    *(uint8_t*)0x7fff001fecde = t343;
    *(uint8_t*)0x7fff001fecdd = t344;
    *(uint8_t*)0x7fff001fecdc = t345;
    *(uint8_t*)0x7fff001fecdb = t339;
    *(uint8_t*)0x7fff001fecda = t340;
    *(uint8_t*)0x7fff001fecd9 = t341;
    *(uint64_t*)0x7fff001fecd8 = v4523;

    // 0x140c58801: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4541;

    // 0x140c5880b: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4554;

    // 0x140c58818: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4569;

    // 0x140c5882c: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4591;

    // 0x140c58841: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4617;

    // 0x140c588b8: movzx edx, r13b
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x140c588c3: and edx, r12d
    *(bytes<0>*)<sym> = t348;

    // 0x140c58901: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v4847;

    // 0x140c58910: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4862;

    // 0x140c58928: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t356;
    *(uint8_t*)0x7fff001fed0e = t357;
    *(uint8_t*)0x7fff001fed0d = t358;
    *(uint8_t*)0x7fff001fed0c = t359;
    *(uint8_t*)0x7fff001fed0b = t360;
    *(uint8_t*)0x7fff001fed0a = t361;
    *(uint8_t*)0x7fff001fed09 = t362;
    *(uint64_t*)0x7fff001fed08 = v4883;

    // 0x140c58936: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t363;
    *(uint8_t*)0x7fff001fee06 = t364;
    *(uint8_t*)0x7fff001fee05 = t365;
    *(uint8_t*)0x7fff001fee04 = t366;
    *(uint8_t*)0x7fff001fee03 = t367;
    *(uint8_t*)0x7fff001fee02 = t368;
    *(uint8_t*)0x7fff001fee01 = t369;
    *(uint64_t*)0x7fff001fee00 = v4904;

    // 0x140c58942: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t370;
    *(uint8_t*)0x7fff001fec96 = t371;
    *(uint8_t*)0x7fff001fec95 = t372;
    *(uint8_t*)0x7fff001fec94 = t373;
    *(uint8_t*)0x7fff001fec93 = t374;
    *(uint8_t*)0x7fff001fec92 = t375;
    *(uint8_t*)0x7fff001fec91 = t376;
    *(uint64_t*)0x7fff001fec90 = v4923;

    // 0x140c58956: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t377;
    *(uint8_t*)0x7fff001fecae = t378;
    *(uint8_t*)0x7fff001fecad = t379;
    *(uint8_t*)0x7fff001fecac = t380;
    *(uint8_t*)0x7fff001fecab = t381;
    *(uint8_t*)0x7fff001fecaa = t382;
    *(uint8_t*)0x7fff001feca9 = t383;
    *(uint64_t*)0x7fff001feca8 = v4940;

    // 0x140c5896a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t384;
    *(uint8_t*)0x7fff001feca6 = t385;
    *(uint8_t*)0x7fff001feca5 = t386;
    *(uint8_t*)0x7fff001feca4 = t387;
    *(uint8_t*)0x7fff001feca3 = t388;
    *(uint8_t*)0x7fff001feca2 = t389;
    *(uint8_t*)0x7fff001feca1 = t390;
    *(uint64_t*)0x7fff001feca0 = v4961;

    // 0x140c5897c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4982;

    // 0x140c5898a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t391;
    *(uint8_t*)0x7fff001fec76 = t392;
    *(uint8_t*)0x7fff001fec75 = t393;
    *(uint8_t*)0x7fff001fec74 = t394;
    *(uint8_t*)0x7fff001fec73 = t395;
    *(uint8_t*)0x7fff001fec72 = t396;
    *(uint8_t*)0x7fff001fec71 = t397;
    *(uint64_t*)0x7fff001fec70 = v4997;

    // 0x140c5899f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t398;
    *(uint8_t*)0x7fff001fec7e = t399;
    *(uint8_t*)0x7fff001fec7d = t400;
    *(uint8_t*)0x7fff001fec7c = t401;
    *(uint8_t*)0x7fff001fec7b = t402;
    *(uint8_t*)0x7fff001fec7a = t403;
    *(uint8_t*)0x7fff001fec79 = t404;
    *(uint64_t*)0x7fff001fec78 = v5012;

    // 0x140c589be: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t405;

    // 0x140c589c2: adc eax, 0
    *(bytes<0>*)<sym> = t406;

    // 0x140c589c8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xb5;
    *(uint8_t*)0x7fff001fedbe = 0x66;
    *(uint8_t*)0x7fff001fedbd = 0x27;
    *(uint8_t*)0x7fff001fedbc = 0x4;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0x49;
    *(uint8_t*)0x7fff001fedb9 = 0xe;
    *(uint64_t*)0x7fff001fedb8 = v5070;

    // 0x140c589d0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t407;
    *(uint8_t*)0x7fff001fece6 = t408;
    *(uint8_t*)0x7fff001fece5 = t409;
    *(uint8_t*)0x7fff001fece4 = t410;
    *(uint8_t*)0x7fff001fece3 = t411;
    *(uint8_t*)0x7fff001fece2 = t412;
    *(uint8_t*)0x7fff001fece1 = t413;
    *(uint64_t*)0x7fff001fece0 = v5083;

    // 0x140c589de: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t414;
    *(uint8_t*)0x7fff001fed86 = t415;
    *(uint8_t*)0x7fff001fed85 = t416;
    *(uint8_t*)0x7fff001fed84 = t417;
    *(uint8_t*)0x7fff001fed83 = t418;
    *(uint8_t*)0x7fff001fed82 = t419;
    *(uint8_t*)0x7fff001fed81 = t420;
    *(uint64_t*)0x7fff001fed80 = v5096;

    // 0x140c589f3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t421;
    *(uint8_t*)0x7fff001fed4e = t422;
    *(uint8_t*)0x7fff001fed4d = t423;
    *(uint8_t*)0x7fff001fed4c = t424;
    *(uint8_t*)0x7fff001fed4b = t425;
    *(uint8_t*)0x7fff001fed4a = t426;
    *(uint8_t*)0x7fff001fed49 = t427;
    *(uint64_t*)0x7fff001fed48 = v5111;

    // 0x140c58a01: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t428;
    *(uint8_t*)0x7fff001fecd6 = t429;
    *(uint8_t*)0x7fff001fecd5 = t430;
    *(uint8_t*)0x7fff001fecd4 = t431;
    *(uint8_t*)0x7fff001fecd3 = t432;
    *(uint8_t*)0x7fff001fecd2 = t433;
    *(uint8_t*)0x7fff001fecd1 = t434;
    *(uint64_t*)0x7fff001fecd0 = v5124;

    // 0x140c58a0f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t435;
    *(uint8_t*)0x7fff001fecce = t436;
    *(uint8_t*)0x7fff001feccd = t437;
    *(uint8_t*)0x7fff001feccc = t438;
    *(uint8_t*)0x7fff001feccb = t439;
    *(uint8_t*)0x7fff001fecca = t440;
    *(uint8_t*)0x7fff001fecc9 = t441;
    *(uint64_t*)0x7fff001fecc8 = v5137;

    // 0x140c58a1d: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t442;
    *(uint8_t*)0x7fff001fecbe = t443;
    *(uint8_t*)0x7fff001fecbd = t444;
    *(uint8_t*)0x7fff001fecbc = t445;
    *(uint8_t*)0x7fff001fecbb = t446;
    *(uint8_t*)0x7fff001fecba = t447;
    *(uint8_t*)0x7fff001fecb9 = t448;
    *(uint64_t*)0x7fff001fecb8 = v5150;

    // 0x140c58a2b: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5163;

    // 0x140c58a44: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5180;

    // 0x140c58a5b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1018a94dbef6e467;

    // 0x140c58a61: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5224;

    // 0x140c58a93: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v5109;

    // 0x140c58aba: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5328;

    // 0x140c58af4: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58afa: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58b38: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x2;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v5538;

    // 0x140c58b43: cmp esi, eax
    *(bytes<0>*)<sym> = 0x91fb;

    // 0x140c58beb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5736;

    // 0x140c58c10: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x84;
    *(uint8_t*)0x7fff001fed96 = 0xf1;
    *(uint8_t*)0x7fff001fed95 = 0x13;
    *(uint8_t*)0x7fff001fed94 = 0xe0;
    *(uint8_t*)0x7fff001fed93 = 0xe5;
    *(uint8_t*)0x7fff001fed92 = 0x73;
    *(uint8_t*)0x7fff001fed91 = 0x38;
    *(uint64_t*)0x7fff001fed90 = v5781;

    // 0x140c58c59: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5853;

    // 0x140c58cac: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58cb6: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58cbd: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x140c58cef: cmp qword ptr [rbp - 8], r10
    *(bytes<0>*)<sym> = v5853;

    // 0x140c58d14: cmp rdx, r10
    *(bytes<0>*)<sym> = v5897;

    // 0x140c58d7a: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58d84: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58d96: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58da7: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x36;
    *(uint8_t*)0x7fff001fee2a = 0x3a;
    *(uint8_t*)0x7fff001fee29 = 0xaa;
    *(uint64_t*)0x7fff001fee28 = v6362;

    // 0x140c58dc0: mov dword ptr [r10 + r11], edx
    *(uint8_t*)0x7fff001fec6b = 0x36;
    *(uint8_t*)0x7fff001fec6a = 0x3a;
    *(uint8_t*)0x7fff001fec69 = 0xaa;
    *(uint8_t*)0x7fff001fec68 = 0xf2;
    *(uint32_t*)0x7fff001fec68 = 0x363aaaf2;

    // 0x140c58dc6: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c58df3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xf;
    *(uint8_t*)0x7fff001fed8e = 0xf5;
    *(uint8_t*)0x7fff001fed8d = 0x48;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0x89;
    *(uint8_t*)0x7fff001fed8a = 0x9;
    *(uint8_t*)0x7fff001fed89 = 0x9f;
    *(uint64_t*)0x7fff001fed88 = v6465;

    // 0x140c58e64: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v6537;

    // 0x140c58e99: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x53;
    *(uint8_t*)0x7fff001fee26 = 0xa8;
    *(uint8_t*)0x7fff001fee25 = 0x78;
    *(uint8_t*)0x7fff001fee24 = 0x93;
    *(uint8_t*)0x7fff001fee23 = 0xd6;
    *(uint8_t*)0x7fff001fee22 = 0xdd;
    *(uint8_t*)0x7fff001fee21 = 0xf5;
    *(uint64_t*)0x7fff001fee20 = v6649;

    // 0x140c58feb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t449;
    *(uint8_t*)0x7fff001fee1e = t450;
    *(uint8_t*)0x7fff001fee1d = t451;
    *(uint8_t*)0x7fff001fee1c = t452;
    *(uint8_t*)0x7fff001fee1b = t453;
    *(uint8_t*)0x7fff001fee1a = t454;
    *(uint8_t*)0x7fff001fee19 = t455;
    *(uint64_t*)0x7fff001fee18 = v7015;

    // 0x140c59055: and r10d, 0xc63b78
    *(bytes<0>*)<sym> = t456;

    // 0x140c5905e: cmp rsi, r8
    *(bytes<0>*)<sym> = t457;

    // 0x140c59064: or ebx, r10d
    *(bytes<0>*)<sym> = t458;

    // 0x140c59067: cmp r8, r9
    *(bytes<0>*)<sym> = t459;

    // 0x140c5906a: adc edi, 0
    *(bytes<0>*)<sym> = t460;

    // 0x140c5906d: sub edi, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x140c5906f: add edi, 0x631dbc
    *(bytes<0>*)<sym> = t462;

    // 0x140c590e9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7357;

    // 0x140c590f0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7375;

    // 0x140c590fb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t463;
    *(uint8_t*)0x7fff001fee06 = t464;
    *(uint8_t*)0x7fff001fee05 = t465;
    *(uint8_t*)0x7fff001fee04 = t466;
    *(uint8_t*)0x7fff001fee03 = t467;
    *(uint8_t*)0x7fff001fee02 = t468;
    *(uint8_t*)0x7fff001fee01 = t469;
    *(uint64_t*)0x7fff001fee00 = v7397;

    // 0x140c59158: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7506;

    // 0x140c59191: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xf;
    *(uint8_t*)0x7fff001fede6 = 0xf5;
    *(uint8_t*)0x7fff001fede5 = 0x48;
    *(uint8_t*)0x7fff001fede4 = 0x43;
    *(uint8_t*)0x7fff001fede3 = 0x89;
    *(uint8_t*)0x7fff001fede2 = 0x9;
    *(uint8_t*)0x7fff001fede1 = 0x9f;
    *(uint64_t*)0x7fff001fede0 = v7568;

    // 0x140c591e7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t470;
    *(uint8_t*)0x7fff001fed7e = t471;
    *(uint8_t*)0x7fff001fed7d = t472;
    *(uint8_t*)0x7fff001fed7c = t473;
    *(uint8_t*)0x7fff001fed7b = t474;
    *(uint8_t*)0x7fff001fed7a = t475;
    *(uint8_t*)0x7fff001fed79 = t476;
    *(uint64_t*)0x7fff001fed78 = v7669;

    // 0x140c5924e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7749;

    // 0x140c5925c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t477;
    *(uint8_t*)0x7fff001fed86 = t478;
    *(uint8_t*)0x7fff001fed85 = t479;
    *(uint8_t*)0x7fff001fed84 = t480;
    *(uint8_t*)0x7fff001fed83 = t481;
    *(uint8_t*)0x7fff001fed82 = t482;
    *(uint8_t*)0x7fff001fed81 = t483;
    *(uint64_t*)0x7fff001fed80 = v7778;

    // 0x140c59289: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xf;
    *(uint8_t*)0x7fff001fed76 = 0xde;
    *(uint8_t*)0x7fff001fed75 = 0x3b;
    *(uint8_t*)0x7fff001fed74 = 0xbf;
    *(uint8_t*)0x7fff001fed73 = 0x9e;
    *(uint8_t*)0x7fff001fed72 = 0x2c;
    *(uint8_t*)0x7fff001fed71 = 0x90;
    *(uint64_t*)0x7fff001fed70 = v7817;

    // 0x140c592a5: movzx eax, bl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x140c592bd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t486;
    *(uint8_t*)0x7fff001fee16 = t487;
    *(uint8_t*)0x7fff001fee15 = t488;
    *(uint8_t*)0x7fff001fee14 = t489;
    *(uint8_t*)0x7fff001fee13 = t490;
    *(uint8_t*)0x7fff001fee12 = t491;
    *(uint8_t*)0x7fff001fee11 = t492;
    *(uint64_t*)0x7fff001fee10 = v7881;

    // 0x140c59377: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t493;
    *(uint8_t*)0x7fff001fed5e = t494;
    *(uint8_t*)0x7fff001fed5d = t495;
    *(uint8_t*)0x7fff001fed5c = t496;
    *(uint8_t*)0x7fff001fed5b = t497;
    *(uint8_t*)0x7fff001fed5a = t498;
    *(uint8_t*)0x7fff001fed59 = t499;
    *(uint64_t*)0x7fff001fed58 = v8099;

    // 0x140c59550: add qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t500;
    *(uint8_t*)0x7fff001fee16 = t501;
    *(uint8_t*)0x7fff001fee15 = t502;
    *(uint8_t*)0x7fff001fee14 = t503;
    *(uint8_t*)0x7fff001fee13 = t504;
    *(uint8_t*)0x7fff001fee12 = t505;
    *(uint8_t*)0x7fff001fee11 = t506;
    *(uint64_t*)0x7fff001fee10 = t190;

    // 0x140c59577: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xb3;
    *(uint8_t*)0x7fff001fedfe = 0x8a;
    *(uint8_t*)0x7fff001fedfd = 0x30;
    *(uint8_t*)0x7fff001fedfc = 0x9a;
    *(uint8_t*)0x7fff001fedfb = 0xbd;
    *(uint8_t*)0x7fff001fedfa = 0x11;
    *(uint8_t*)0x7fff001fedf9 = 0x11;
    *(uint64_t*)0x7fff001fedf8 = v8603;

    // 0x140c595ae: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8679;

    // 0x140c59613: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5961c: cmp rdx, rsi
    *(bytes<0>*)<sym> = v8763;

    // 0x140c5962a: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t507;
    *(uint8_t*)0x7fff001fee46 = t508;
    *(uint8_t*)0x7fff001fee45 = t509;
    *(uint8_t*)0x7fff001fee44 = t510;
    *(uint8_t*)0x7fff001fee43 = t511;
    *(uint8_t*)0x7fff001fee42 = t512;
    *(uint8_t*)0x7fff001fee41 = t513;
    *(uint64_t*)0x7fff001fee40 = v8844;

    // 0x140c59631: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v8857;

    // 0x140c59639: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8870;

    // 0x140c59641: mov qword ptr [rdx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0xf;
    *(uint8_t*)0x7fff001fee8e = 0xf5;
    *(uint8_t*)0x7fff001fee8d = 0x48;
    *(uint8_t*)0x7fff001fee8c = 0x43;
    *(uint8_t*)0x7fff001fee8b = 0x89;
    *(uint8_t*)0x7fff001fee8a = 0x9;
    *(uint8_t*)0x7fff001fee89 = 0x9f;
    *(uint64_t*)0x7fff001fee88 = v8883;

    // 0x140c5964c: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t521;
    *(uint8_t*)0x7fff001fee96 = t522;
    *(uint8_t*)0x7fff001fee95 = t523;
    *(uint8_t*)0x7fff001fee94 = t524;
    *(uint8_t*)0x7fff001fee93 = t525;
    *(uint8_t*)0x7fff001fee92 = t526;
    *(uint8_t*)0x7fff001fee91 = t527;
    *(uint64_t*)0x7fff001fee90 = v8896;

    // 0x140c59657: mov qword ptr [rdx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t528;
    *(uint8_t*)0x7fff001feece = t529;
    *(uint8_t*)0x7fff001feecd = t530;
    *(uint8_t*)0x7fff001feecc = t531;
    *(uint8_t*)0x7fff001feecb = t532;
    *(uint8_t*)0x7fff001feeca = t533;
    *(uint8_t*)0x7fff001feec9 = t534;
    *(uint64_t*)0x7fff001feec8 = v8909;

    // 0x140c59662: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t535;
    *(uint8_t*)0x7fff001feeee = t536;
    *(uint8_t*)0x7fff001feeed = t537;
    *(uint8_t*)0x7fff001feeec = t538;
    *(uint8_t*)0x7fff001feeeb = t539;
    *(uint8_t*)0x7fff001feeea = t540;
    *(uint8_t*)0x7fff001feee9 = t541;
    *(uint64_t*)0x7fff001feee8 = v8922;

    // 0x140c59670: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t542;
    *(uint8_t*)0x7fff001fef2e = t543;
    *(uint8_t*)0x7fff001fef2d = t544;
    *(uint8_t*)0x7fff001fef2c = t545;
    *(uint8_t*)0x7fff001fef2b = t546;
    *(uint8_t*)0x7fff001fef2a = t547;
    *(uint8_t*)0x7fff001fef29 = t548;
    *(uint64_t*)0x7fff001fef28 = v8935;

    // 0x140c59677: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t549;
    *(uint8_t*)0x7fff001fef36 = t550;
    *(uint8_t*)0x7fff001fef35 = t551;
    *(uint8_t*)0x7fff001fef34 = t552;
    *(uint8_t*)0x7fff001fef33 = t553;
    *(uint8_t*)0x7fff001fef32 = t554;
    *(uint8_t*)0x7fff001fef31 = t555;
    *(uint64_t*)0x7fff001fef30 = v8065;

    // 0x140c5967e: mov qword ptr [rdx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t556;
    *(uint8_t*)0x7fff001fef3e = t557;
    *(uint8_t*)0x7fff001fef3d = t558;
    *(uint8_t*)0x7fff001fef3c = t559;
    *(uint8_t*)0x7fff001fef3b = t560;
    *(uint8_t*)0x7fff001fef3a = t561;
    *(uint8_t*)0x7fff001fef39 = t562;
    *(uint64_t*)0x7fff001fef38 = v8779;

    // 0x140c59685: mov qword ptr [rdx + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t563;
    *(uint8_t*)0x7fff001fef46 = t564;
    *(uint8_t*)0x7fff001fef45 = t565;
    *(uint8_t*)0x7fff001fef44 = t566;
    *(uint8_t*)0x7fff001fef43 = t567;
    *(uint8_t*)0x7fff001fef42 = t568;
    *(uint8_t*)0x7fff001fef41 = t569;
    *(uint64_t*)0x7fff001fef40 = v8288;

    // 0x140c5968c: mov qword ptr [rdx + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t570;
    *(uint8_t*)0x7fff001fef66 = t571;
    *(uint8_t*)0x7fff001fef65 = t572;
    *(uint8_t*)0x7fff001fef64 = t573;
    *(uint8_t*)0x7fff001fef63 = t574;
    *(uint8_t*)0x7fff001fef62 = t575;
    *(uint8_t*)0x7fff001fef61 = t576;
    *(uint64_t*)0x7fff001fef60 = v8433;

    // 0x140c59693: mov qword ptr [rdx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t577;
    *(uint8_t*)0x7fff001fef96 = t578;
    *(uint8_t*)0x7fff001fef95 = t579;
    *(uint8_t*)0x7fff001fef94 = t580;
    *(uint8_t*)0x7fff001fef93 = t581;
    *(uint8_t*)0x7fff001fef92 = t582;
    *(uint8_t*)0x7fff001fef91 = t583;
    *(uint64_t*)0x7fff001fef90 = v8526;

    // 0x140c5969a: mov qword ptr [rdx + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t584;
    *(uint8_t*)0x7fff001fef9e = t585;
    *(uint8_t*)0x7fff001fef9d = t586;
    *(uint8_t*)0x7fff001fef9c = t587;
    *(uint8_t*)0x7fff001fef9b = t588;
    *(uint8_t*)0x7fff001fef9a = t589;
    *(uint8_t*)0x7fff001fef99 = t590;
    *(uint64_t*)0x7fff001fef98 = v8661;

    // 0x140c596a1: mov qword ptr [rdx + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8705;

    // 0x140c596ac: mov qword ptr [rdx + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9025;

    // 0x140c59774: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v9271;

    // 0x140c5978d: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf1;
    *(uint8_t*)0x7fff001fefde = 0x3a;
    *(uint8_t*)0x7fff001fefdd = 0x4d;
    *(uint8_t*)0x7fff001fefdc = 0xd2;
    *(uint8_t*)0x7fff001fefdb = 0x2a;
    *(uint8_t*)0x7fff001fefda = 0xb8;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v9300;

    // 0x1404201b9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1404201be;

    // 0x1404201c6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1404201ca;

    // 0xff5484389099fd7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t598;
    *(uint8_t*)0xff5484389099fd7 = t598;

    // 0xff5484389099fd9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t599;
    *(uint8_t*)0xff5484389099fd7 = t599;

    // 0xff5484389099fdb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t600;
    *(uint8_t*)0xff5484389099fd7 = t600;

    // 0xff5484389099fdd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t601;
    *(uint8_t*)0xff5484389099fd7 = t601;

    // 0xff5484389099fdf: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t602;
    *(uint8_t*)0xff5484389099fd7 = t602;

    // 0xff5484389099fe1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t603;
    *(uint8_t*)0xff5484389099fd7 = t603;

    // 0xff5484389099fe3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t604;
    *(uint8_t*)0xff5484389099fd7 = t604;

    // 0xff5484389099fe5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t605;
    *(uint8_t*)0xff5484389099fd7 = t605;

    // 0xff5484389099fe7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t606;
    *(uint8_t*)0xff5484389099fd7 = t606;

    // 0xff5484389099fe9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t607;
    *(uint8_t*)0xff5484389099fd7 = t607;

    // 0xff5484389099feb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t608;
    *(uint8_t*)0xff5484389099fd7 = t608;

    // 0xff5484389099fed: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t609;
    *(uint8_t*)0xff5484389099fd7 = t609;

    // 0xff5484389099fef: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t610;
    *(uint8_t*)0xff5484389099fd7 = t610;

    // 0xff5484389099ff1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t611;
    *(uint8_t*)0xff5484389099fd7 = t611;

    // 0xff5484389099ff3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t612;
    *(uint8_t*)0xff5484389099fd7 = t612;

    // 0xff5484389099ff5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t613;
    *(uint8_t*)0xff5484389099fd7 = t613;

    // 0xff5484389099ff7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t614;
    *(uint8_t*)0xff5484389099fd7 = t614;

    // 0xff5484389099ff9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t615;
    *(uint8_t*)0xff5484389099fd7 = t615;

    // 0xff5484389099ffb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t616;
    *(uint8_t*)0xff5484389099fd7 = t616;

    // 0xff5484389099ffd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t617;
    *(uint8_t*)0xff5484389099fd7 = t617;

    // 0xff5484389099fff: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t618;
    *(uint8_t*)0xff5484389099fd7 = t618;

    // 0xff548438909a001: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t619;
    *(uint8_t*)0xff5484389099fd7 = t619;

    // 0xff548438909a003: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t620;
    *(uint8_t*)0xff5484389099fd7 = t620;

    // 0xff548438909a005: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t621;
    *(uint8_t*)0xff5484389099fd7 = t621;

    // 0xff548438909a007: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t622;
    *(uint8_t*)0xff5484389099fd7 = t622;

    // 0xff548438909a009: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t623;
    *(uint8_t*)0xff5484389099fd7 = t623;

    // 0xff548438909a00b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t624;
    *(uint8_t*)0xff5484389099fd7 = t624;

    // 0xff548438909a00d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t625;
    *(uint8_t*)0xff5484389099fd7 = t625;

    // 0xff548438909a00f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t626;
    *(uint8_t*)0xff5484389099fd7 = t626;

    // 0xff548438909a011: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t627;
    *(uint8_t*)0xff5484389099fd7 = t627;

    // 0xff548438909a013: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t628;
    *(uint8_t*)0xff5484389099fd7 = t628;

    // 0xff548438909a015: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t629;
    *(uint8_t*)0xff5484389099fd7 = t629;

    // 0xff548438909a017: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t630;
    *(uint8_t*)0xff5484389099fd7 = t630;

    // 0xff548438909a019: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t631;
    *(uint8_t*)0xff5484389099fd7 = t631;

    // 0xff548438909a01b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t632;
    *(uint8_t*)0xff5484389099fd7 = t632;

    // 0xff548438909a01d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t633;
    *(uint8_t*)0xff5484389099fd7 = t633;

    // 0xff548438909a01f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t634;
    *(uint8_t*)0xff5484389099fd7 = t634;

    // 0xff548438909a021: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t635;
    *(uint8_t*)0xff5484389099fd7 = t635;

    // 0xff548438909a023: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t636;
    *(uint8_t*)0xff5484389099fd7 = t636;

    // 0xff548438909a025: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t637;
    *(uint8_t*)0xff5484389099fd7 = t637;

    // 0xff548438909a027: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t638;
    *(uint8_t*)0xff5484389099fd7 = t638;

    // 0xff548438909a029: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t639;
    *(uint8_t*)0xff5484389099fd7 = t639;

    // 0xff548438909a02b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t640;
    *(uint8_t*)0xff5484389099fd7 = t640;
```
