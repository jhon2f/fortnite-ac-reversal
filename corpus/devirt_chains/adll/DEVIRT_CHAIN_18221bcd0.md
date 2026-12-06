# Devirtualized pseudocode — chain adll_18221bcd0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221bcd0` |
| seed | `0x27912fb72acd8f76` |
| insns_emulated | `1050` |
| expected_insns | `959` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 940 |
| raw mem_writes | 1113 |
| stmts after lifting | 2053 |
| constant-only writes before fold | 1096 |
| constant-only writes after fold  | 1096 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 535 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x4306f7e179d44b4c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2815 - v2809)
    t2 = (v3523 - v2807)
    t3 = (v3956 + v3056)
    t4 = -(v3963)
    t5 = (v3981 + v3971)
    t6 = (v4023 - v3979)
    t7 = (v4030 - v4004)
    t8 = (v4057 + v4049)
    t9 = (v4071 - v4004)
   t10 = (v4073 - v4067)
   t11 = (v4089 + v3979)
   t12 = (v4004 + v4091)
   t13 = (v4110 + v4067)
   t14 = (v2813 - v4149)
   t15 = (v4151 - v4178)
   t16 = (v4193 + v4185)
   t17 = (v4218 - v4205)
   t18 = (v4234 + v4226)
   t19 = (v4195 - v4205)
   t20 = (v4178 + v4149)
   t21 = (v4252 + v4205)
   t22 = (v4244 - v4279)
   t23 = (v4260 + v4279)
   t24 = (v4357 ^ v4353)
   t25 = (v4359 * v4353)
   t26 = (v4370 >> 0x3c)
   t27 = (v4379 >> 0x20)
   t28 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
   t29 = (v4388 ^ v4366)
   t30 = (v4411 * v4353)
   t31 = (v4424 ^ v4422)
   t32 = (v4426 * v4422)
   t33 = (v4437 >> 0x3c)
   t34 = (v4446 >> 0x20)
   t35 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t36 = (v4455 ^ v4433)
   t37 = (v4462 * v4422)
   t38 = (v4469 ^ v4418)
   t39 = (v4355 ^ v4480)
   t40 = (v4484 * v4480)
   t41 = (v4495 >> 0x3c)
   t42 = (v4504 >> 0x20)
   t43 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
   t44 = (v4520 + v4473)
   t45 = (v4513 ^ v4491)
   t46 = (v4530 * v4480)
   t47 = (v4537 ^ v4418)
   t48 = concat(0x0, ((v4563 == 1) ? 0x1 : 0x0))
   t49 = (v4569 ^ v4567)
   t50 = (v4571 * v4567)
   t51 = (v4582 >> 0x3c)
   t52 = (v4591 >> 0x20)
   t53 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t54 = (v4600 ^ v4578)
   t55 = (v4607 * v4567)
   t56 = (v4614 ^ v4418)
   t57 = concat(0x0, ((v4633 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4639)
   t59 = (v4656 ^ v4654)
   t60 = (v4658 * v4654)
   t61 = (v4669 >> 0x3c)
   t62 = (v4678 >> 0x20)
   t63 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t64 = (v4687 ^ v4665)
   t65 = (v4694 * v4654)
   t66 = (v4701 ^ v4418)
   t67 = concat(0x0, ((v4727 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5018)
   t69 = (v4522 * v5019)
   t70 = (v5052 - v5037)
   t71 = (v5075 + v5037)
   t72 = (v5182 - v5189)
   t73 = (v5205 + v5197)
   t74 = (v5447 - v5219)
   t75 = (v5648 - v5219)
   t76 = (v5655 - v5470)
   t77 = (v5671 + v5663)
   t78 = (v5685 ^ v5681)
   t79 = (v5687 * v5681)
   t80 = (v5698 >> 0x3c)
   t81 = (v5707 >> 0x20)
   t82 = (v5709 >> (zext<64>(extract<7:0>(v5700)) & 0x3f))
   t83 = (v5716 ^ v5694)
   t84 = (v5732 ^ v5730)
   t85 = (v5736 * v5730)
   t86 = (v5747 >> 0x3c)
   t87 = (v5756 >> 0x20)
   t88 = (v5758 >> (zext<64>(extract<7:0>(v5749)) & 0x3f))
   t89 = (v5723 * v5681)
   t90 = (v5765 ^ v5743)
   t91 = (v5776 * v5730)
   t92 = (v5772 ^ v5783)
   t93 = (v5796 ^ v5794)
   t94 = (v5798 * v5794)
   t95 = (v5809 >> 0x3c)
   t96 = (v5818 >> 0x20)
   t97 = (v5820 >> (zext<64>(extract<7:0>(v5811)) & 0x3f))
   t98 = (v5834 ^ v5787)
   t99 = (v5827 ^ v5805)
  t100 = (v5843 * v5794)
  t101 = (v5850 ^ v5783)
  t102 = (v5861 ^ v5854)
  t103 = (v5896 + v5219)
  t104 = (v5912 - v5904)
  t105 = (v5863 | v5836)
  t106 = concat(extract<63:8>(v5939), ((v5944 == 1) ? 0x1 : 0x0))
  t107 = concat(extract<63:8>(v5939), 0x0)
  t108 = (v5959 ^ v5955)
  t109 = (v5961 * v5955)
  t110 = (v5972 >> 0x3c)
  t111 = (v5981 >> 0x20)
  t112 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
  t113 = (v5990 ^ v5968)
  t114 = (v5997 * v5955)
  t115 = (v6004 ^ v5783)
  t116 = concat(0x0, ((v6032 == 1) ? 0x1 : 0x0))
  t117 = (v6053 ^ v6051)
  t118 = (v6055 * v6051)
  t119 = (v6066 >> 0x3c)
  t120 = (v6075 >> 0x20)
  t121 = (v6077 >> (zext<64>(extract<7:0>(v6068)) & 0x3f))
  t122 = (v6084 ^ v6062)
  t123 = (v6100 * v6051)
  t124 = (v6107 ^ v5783)
  t125 = (v6122 + v6111)
  t126 = (v6111 - v5219)
  t127 = (v6149 - v5470)
  t128 = (v6181 + v6173)
  t129 = (v5904 + v6120)
  t130 = (v6207 + v6199)
  t131 = (v6253 - v6255)
  t132 = (v6257 - v6246)
  t133 = (v6273 + v6265)
  t134 = concat(extract<63:8>(v6265), 0x1)
  t135 = concat(extract<63:8>(v6265), 0xf7)
  t136 = (v6333 + v6327)
  t137 = zext<?>(v6391)
  t138 = zext<?>(v6399)
  t139 = zext<?>(v6418)
  t140 = (v6426 - v6428)
  t141 = (v6440 * v6430)
  t142 = (v6451 - v6428)
  t143 = (v6428 + v6447)
  t144 = (v6453 - v6447)
  t145 = (v6430 - v6447)
  t146 = (v6539 - v6255)
  t147 = (v6541 - v6532)
  t148 = (v6559 + v6557)
  t149 = (v6569 + v6583)
  t150 = (v6622 * v6624)
  t151 = (v6632 - v6630)
  t152 = (v6630 + v6642)
  t153 = (v6642 + v6626)
  t154 = (v6614 - v6654)
  t155 = -(v6676)
  t156 = (v6646 + v6694)
  t157 = (v6662 - v6694)
  t158 = (v6583 - v6678)
  t159 = (v6728 - v6690)
  t160 = (v6821 - v6823)
  t161 = (v6825 + v6833)
  t162 = (v6843 * v6835)
  t163 = (v6851 - v6845)
  t164 = (v6859 + v6833)
  t165 = (v6845 + v6877)
  t166 = (v6835 - v6881)
  t167 = (v6899 - v6881)
  t168 = (v6921 - v6917)
  t169 = (v6283 - v6881)
  t170 = (v6937 - v6823)
  t171 = (v6959 - v6917)
  t172 = (v6983 + v6975)
  t173 = (v6845 + v3772)
  t174 = (v6993 + v6877)
  t175 = (v7009 + v6917)
  t176 = (v7088 - v7090)
  t177 = (v7100 * v7102)
  t178 = (v7104 + v7090)
  t179 = (v7110 - v7108)
  t180 = (v7108 + v7120)
  t181 = (v7120 + v7104)
  t182 = (v7092 - v7132)
  t183 = -(v7154)
  t184 = (v7124 + v7170)
  t185 = (v7140 - v7170)
  t186 = (v7188 - v7156)
  t187 = (v7190 - v7090)
  t188 = (v7206 - v7166)
  t189 = (v7240 * v7102)
  t190 = (v7246 + v7242)
  t191 = (v7242 - v7258)
  t192 = (v7270 + v7262)
  t193 = (v7292 + v7284)
  t194 = (v7284 - v7302)
  t195 = (v7314 + v7306)
  t196 = (v7401 * v7403)
  t197 = (v7403 | v7256)
  t198 = (v7423 - v3979)
  t199 = (v7416 * v7433)
  t200 = (v7425 - v7435)
  t201 = (v7449 + v7447)
  t202 = (v7433 - v7435)
  t203 = (v7463 - v7459)
  t204 = (v7435 + v4091)
  t205 = (v7483 + v7459)
  t206 = (v7539 + v7531)
  t207 = (v7561 + v7553)
  t208 = (v7405 + v3136)
  t209 = (v7575 + v7258)
  t210 = (v7591 + v7302)
  t211 = (v7631 + v7623)
  t212 = (v7633 + v6221)
  t213 = (v7793 * v7791)
  t214 = (v7799 >> 0x20)
  t215 = (v7808 >> 0x3c)
  t216 = (v7801 >> (zext<64>(extract<7:0>(v7810)) & 0x3f))
  t217 = (v7817 ^ v7795)
  t218 = (v7824 * v7791)
  t219 = (v7831 ^ v7683)
  t220 = (v7842 * v7835)
  t221 = (v7848 ^ v7844)
  t222 = (v7835 * v7865)
  t223 = (v7871 ^ v7867)
  t224 = (v7890 * v7789)
  t225 = extract<127:64>((zext<?>(v7890) * zext<?>(v7789)))
  t226 = extract<63:0>(bvudiv(concat(v7893, v7892), zext<?>(v7693)))
  t227 = extract<63:0>(bvurem(concat(v7893, v7892), zext<?>(v7693)))
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2809)
  t306 = extract<55:48>(v2809)
  t307 = extract<47:40>(v2809)
  t308 = extract<39:32>(v2809)
  t309 = extract<31:24>(v2809)
  t310 = extract<23:16>(v2809)
  t311 = extract<15:8>(v2809)
  t312 = extract<63:56>(v3004)
  t313 = extract<55:48>(v3004)
  t314 = extract<47:40>(v3004)
  t315 = extract<39:32>(v3004)
  t316 = extract<31:24>(v3004)
  t317 = extract<23:16>(v3004)
  t318 = extract<15:8>(v3004)
  t319 = extract<63:56>(v3017)
  t320 = extract<55:48>(v3017)
  t321 = extract<47:40>(v3017)
  t322 = extract<39:32>(v3017)
  t323 = extract<31:24>(v3017)
  t324 = extract<23:16>(v3017)
  t325 = extract<15:8>(v3017)
  t326 = extract<63:56>(v3030)
  t327 = extract<55:48>(v3030)
  t328 = extract<47:40>(v3030)
  t329 = extract<39:32>(v3030)
  t330 = extract<31:24>(v3030)
  t331 = extract<23:16>(v3030)
  t332 = extract<15:8>(v3030)
  t333 = extract<63:56>(v3043)
  t334 = extract<55:48>(v3043)
  t335 = extract<47:40>(v3043)
  t336 = extract<39:32>(v3043)
  t337 = extract<31:24>(v3043)
  t338 = extract<23:16>(v3043)
  t339 = extract<15:8>(v3043)
  t340 = extract<63:56>(v3056)
  t341 = extract<55:48>(v3056)
  t342 = extract<47:40>(v3056)
  t343 = extract<39:32>(v3056)
  t344 = extract<31:24>(v3056)
  t345 = extract<23:16>(v3056)
  t346 = extract<15:8>(v3056)
  t347 = extract<63:56>(v3069)
  t348 = extract<55:48>(v3069)
  t349 = extract<47:40>(v3069)
  t350 = extract<39:32>(v3069)
  t351 = extract<31:24>(v3069)
  t352 = extract<23:16>(v3069)
  t353 = extract<15:8>(v3069)
  t354 = extract<63:56>(v3082)
  t355 = extract<55:48>(v3082)
  t356 = extract<47:40>(v3082)
  t357 = extract<39:32>(v3082)
  t358 = extract<31:24>(v3082)
  t359 = extract<23:16>(v3082)
  t360 = extract<15:8>(v3082)
  t361 = extract<63:56>(v3108)
  t362 = extract<55:48>(v3108)
  t363 = extract<47:40>(v3108)
  t364 = extract<39:32>(v3108)
  t365 = extract<31:24>(v3108)
  t366 = extract<23:16>(v3108)
  t367 = extract<15:8>(v3108)
  t368 = extract<63:56>(v3121)
  t369 = extract<55:48>(v3121)
  t370 = extract<47:40>(v3121)
  t371 = extract<39:32>(v3121)
  t372 = extract<31:24>(v3121)
  t373 = extract<23:16>(v3121)
  t374 = extract<15:8>(v3121)
  t375 = extract<63:56>(v2807)
  t376 = extract<55:48>(v2807)
  t377 = extract<47:40>(v2807)
  t378 = extract<39:32>(v2807)
  t379 = extract<31:24>(v2807)
  t380 = extract<23:16>(v2807)
  t381 = extract<15:8>(v2807)
  t382 = extract<63:56>(v3983)
  t383 = extract<55:48>(v3983)
  t384 = extract<47:40>(v3983)
  t385 = extract<39:32>(v3983)
  t386 = extract<31:24>(v3983)
  t387 = extract<23:16>(v3983)
  t388 = extract<15:8>(v3983)
  t389 = extract<63:56>(v3979)
  t390 = extract<55:48>(v3979)
  t391 = extract<47:40>(v3979)
  t392 = extract<39:32>(v3979)
  t393 = extract<31:24>(v3979)
  t394 = extract<23:16>(v3979)
  t395 = extract<15:8>(v3979)
  t396 = extract<63:56>(v4091)
  t397 = extract<55:48>(v4091)
  t398 = extract<47:40>(v4091)
  t399 = extract<39:32>(v4091)
  t400 = extract<31:24>(v4091)
  t401 = extract<23:16>(v4091)
  t402 = extract<15:8>(v4091)
  t403 = (v4541 - v4548)
  t404 = (v4618 - v4625)
  t405 = (extract<31:0>(v4637) & extract<31:0>(v4565))
  t406 = extract<31:24>(v4639)
  t407 = extract<23:16>(v4639)
  t408 = extract<15:8>(v4639)
  t409 = extract<7:0>(v4639)
  t410 = (v4705 - v4712)
  t411 = ((v4727 == 1) ? 0x1 : 0x0)
  t412 = extract<31:0>(v4729)
  t413 = extract<63:56>(v4141)
  t414 = extract<55:48>(v4141)
  t415 = extract<47:40>(v4141)
  t416 = extract<39:32>(v4141)
  t417 = extract<31:24>(v4141)
  t418 = extract<23:16>(v4141)
  t419 = extract<15:8>(v4141)
  t420 = (v4639 & extract<31:0>(v4729))
  t421 = extract<63:56>(v5019)
  t422 = extract<55:48>(v5019)
  t423 = extract<47:40>(v5019)
  t424 = extract<39:32>(v5019)
  t425 = extract<31:24>(v5018)
  t426 = extract<23:16>(v5018)
  t427 = extract<15:8>(v5018)
  t428 = (v6008 - v6015)
  t429 = extract<63:56>(v6130)
  t430 = extract<55:48>(v6130)
  t431 = extract<47:40>(v6130)
  t432 = extract<39:32>(v6130)
  t433 = extract<31:24>(v6130)
  t434 = extract<23:16>(v6130)
  t435 = extract<15:8>(v6130)
  t436 = extract<63:56>(v6221)
  t437 = extract<55:48>(v6221)
  t438 = extract<47:40>(v6221)
  t439 = extract<39:32>(v6221)
  t440 = extract<31:24>(v6221)
  t441 = extract<23:16>(v6221)
  t442 = extract<15:8>(v6221)
  t443 = extract<63:56>(v6229)
  t444 = extract<55:48>(v6229)
  t445 = extract<47:40>(v6229)
  t446 = extract<39:32>(v6229)
  t447 = extract<31:24>(v6229)
  t448 = extract<23:16>(v6229)
  t449 = extract<15:8>(v6229)
  t450 = extract<63:56>(v6341)
  t451 = extract<55:48>(v6341)
  t452 = extract<47:40>(v6341)
  t453 = extract<39:32>(v6341)
  t454 = extract<31:24>(v6341)
  t455 = extract<23:16>(v6341)
  t456 = extract<15:8>(v6341)
  t457 = (0xf6 & extract<31:0>(v4729))
  t458 = (v6391 & v4639)
  t459 = (0xf6 & v6399)
  t460 = extract<63:56>(v6511)
  t461 = extract<55:48>(v6511)
  t462 = extract<47:40>(v6511)
  t463 = extract<39:32>(v6511)
  t464 = extract<31:24>(v6511)
  t465 = extract<23:16>(v6511)
  t466 = extract<15:8>(v6511)
  t467 = extract<63:56>(v6591)
  t468 = extract<55:48>(v6591)
  t469 = extract<47:40>(v6591)
  t470 = extract<39:32>(v6591)
  t471 = extract<31:24>(v6591)
  t472 = extract<23:16>(v6591)
  t473 = extract<15:8>(v6591)
  t474 = extract<63:56>(v6802)
  t475 = extract<55:48>(v6802)
  t476 = extract<47:40>(v6802)
  t477 = extract<39:32>(v6802)
  t478 = extract<31:24>(v6802)
  t479 = extract<23:16>(v6802)
  t480 = extract<15:8>(v6802)
  t481 = extract<63:56>(v7067)
  t482 = extract<55:48>(v7067)
  t483 = extract<47:40>(v7067)
  t484 = extract<39:32>(v7067)
  t485 = extract<31:24>(v7067)
  t486 = extract<23:16>(v7067)
  t487 = extract<15:8>(v7067)
  t488 = extract<63:56>(v7380)
  t489 = extract<55:48>(v7380)
  t490 = extract<47:40>(v7380)
  t491 = extract<39:32>(v7380)
  t492 = extract<31:24>(v7380)
  t493 = extract<23:16>(v7380)
  t494 = extract<15:8>(v7380)
  t495 = extract<63:56>(v7499)
  t496 = extract<55:48>(v7499)
  t497 = extract<47:40>(v7499)
  t498 = extract<39:32>(v7499)
  t499 = extract<31:24>(v7499)
  t500 = extract<23:16>(v7499)
  t501 = extract<15:8>(v7499)
  t502 = extract<63:56>(v7518)
  t503 = extract<55:48>(v7518)
  t504 = extract<47:40>(v7518)
  t505 = extract<39:32>(v7518)
  t506 = extract<31:24>(v7518)
  t507 = extract<23:16>(v7518)
  t508 = extract<15:8>(v7518)
  t509 = extract<63:56>(v7719)
  t510 = extract<55:48>(v7719)
  t511 = extract<47:40>(v7719)
  t512 = extract<39:32>(v7719)
  t513 = extract<31:24>(v7719)
  t514 = extract<23:16>(v7719)
  t515 = extract<15:8>(v7719)
  t516 = extract<63:56>(v7709)
  t517 = extract<55:48>(v7709)
  t518 = extract<47:40>(v7709)
  t519 = extract<39:32>(v7709)
  t520 = extract<31:24>(v7709)
  t521 = extract<23:16>(v7709)
  t522 = extract<15:8>(v7709)
  t523 = extract<63:56>(v7675)
  t524 = extract<55:48>(v7675)
  t525 = extract<47:40>(v7675)
  t526 = extract<39:32>(v7675)
  t527 = extract<31:24>(v7675)
  t528 = extract<23:16>(v7675)
  t529 = extract<15:8>(v7675)
  t530 = (v7731 & v7850)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182287aa4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18224d4a0: mov rbp, rsp
    rbp = v2770;

    // 0x18224d4aa: mov r9, r12
    r9 = v2673;

    // 0x18224d4ad: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18224d4b5: mov r8, qword ptr [r12 + 8]
    r8 = v2056;

    // 0x18224d4ba: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18224d4bf: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18224d4ce: mov rcx, r13
    rcx = v2813;

    // 0x18224d4d1: sub rcx, rdx
    rcx = t1;

    // 0x18224d551: or rax, r15
    rax = v2867;

    // 0x18224d558: mov r14, rax
    r14 = v2956;

    // 0x18224d56b: mov rax, qword ptr [r9 + 0x28]
    rax = v2055;

    // 0x18224d576: mov rax, qword ptr [r9 + 0x30]
    rax = v2049;

    // 0x18224d581: mov rax, qword ptr [r9 + 0x38]
    rax = v2053;

    // 0x18224d589: mov rax, qword ptr [r9 + 0x68]
    rax = v2050;

    // 0x18224d594: mov rax, qword ptr [r9 + 0xd8]
    rax = v2059;

    // 0x18224d59f: mov rax, qword ptr [r9 + 0x118]
    rax = v2058;

    // 0x18224d5ad: mov rax, qword ptr [r9 + 0x130]
    rax = v2057;

    // 0x18224d5b8: mov rax, qword ptr [r9 + 0x148]
    rax = v2484;

    // 0x18224d5c6: mov rax, qword ptr [r9 + 0x160]
    rax = v2048;

    // 0x18224d5d4: mov rax, qword ptr [r9 + 0x168]
    rax = v2051;

    // 0x18224d5e2: mov rax, qword ptr [r9 + 0x188]
    rax = v2598;

    // 0x18224d5e9: mov rdi, qword ptr [r9 + 0x190]
    rdi = v2652;

    // 0x18224d5fd: mov r9, rcx
    r9 = v3138;

    // 0x18224d610: mov r11, r9
    r11 = v3175;

    // 0x18224d617: or rdx, r11
    rdx = v3142;

    // 0x18224d61a: mov r11, rcx
    r11 = v3138;

    // 0x18224d647: or r9, rdx
    r9 = v3234;

    // 0x18224d65b: mov rdx, r13
    rdx = v2813;

    // 0x18224d661: mov r11, rdx
    r11 = v3270;

    // 0x18224d664: imul r11, rbx
    r11 = v3278;

    // 0x18224d677: or rcx, rsi
    rcx = v3261;

    // 0x18224d686: imul rcx, r10
    rcx = v3337;

    // 0x18224d6ca: imul r11, r10
    r11 = v3401;

    // 0x18224d717: imul rsi, r10
    rsi = v3493;

    // 0x18224d71e: mov rcx, r13
    rcx = v2813;

    // 0x18224d728: sub rcx, r8
    rcx = t2;

    // 0x18224d740: mov rcx, r13
    rcx = v2813;

    // 0x18224d746: mov rsi, rcx
    rsi = v3570;

    // 0x18224d759: mov rsi, r9
    rsi = v3590;

    // 0x18224d75c: imul rsi, rbx
    rsi = v3598;

    // 0x18224d78d: imul r14, r10
    r14 = v3631;

    // 0x18224d79b: add rdx, r9
    rdx = v3686;

    // 0x18224d7d6: mov rsi, r8
    rsi = v3745;

    // 0x18224d7d9: imul rsi, r10
    rsi = v3764;

    // 0x18224d82c: imul r11, rbx
    r11 = v3840;

    // 0x18224d850: imul rsi, r10
    rsi = v3879;

    // 0x18224d87e: add r11, r9
    r11 = v3934;

    // 0x18224d88e: add rdx, qword ptr [rbp - 0x80]
    rdx = t3;

    // 0x18224d892: sub rax, rdx
    rax = t4;

    // 0x18224d895: mov rsi, rdx
    rsi = v3963;

    // 0x18224d8a2: add rdx, rax
    rdx = t5;

    // 0x18224d8a5: mov r14, rbx
    r14 = v2900;

    // 0x18224d8ac: imul r14, rdx
    r14 = v3983;

    // 0x18224d8b0: mov rdi, rdx
    rdi = v3983;

    // 0x18224d8c7: sub rax, rsi
    rax = t6;

    // 0x18224d8d1: sub rax, r14
    rax = t7;

    // 0x18224d8de: add rdx, rax
    rdx = t8;

    // 0x18224d8e1: imul rdx, r10
    rdx = v4059;

    // 0x18224d8e5: mov rax, rdi
    rax = v4008;

    // 0x18224d8e8: sub rax, r14
    rax = t9;

    // 0x18224d8eb: sub rax, rdx
    rax = t10;

    // 0x18224d8f8: add rdi, rsi
    rdi = t11;

    // 0x18224d902: add r14, rdi
    r14 = t12;

    // 0x18224d905: add r14, rdx
    r14 = t13;

    // 0x18224d910: add r14, rax
    r14 = v4118;

    // 0x18224d913: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3030;

    // 0x18224d917: sub r13, rdi
    r13 = t14;

    // 0x18224d91a: mov rax, qword ptr [rbp - 0x10]
    rax = v2956;

    // 0x18224d933: sub r13, r9
    r13 = t15;

    // 0x18224d940: add rax, r13
    rax = t16;

    // 0x18224d943: mov rdx, rax
    rdx = v4195;

    // 0x18224d946: imul rdx, rbx
    rdx = v4203;

    // 0x18224d95a: sub rsi, rdx
    rsi = t17;

    // 0x18224d967: add r13, rsi
    r13 = t18;

    // 0x18224d96a: sub rax, rdx
    rax = t19;

    // 0x18224d96d: add r9, rdi
    r9 = t20;

    // 0x18224d970: add r9, rdx
    r9 = t21;

    // 0x18224d977: imul r13, r10
    r13 = v4236;

    // 0x18224d97b: sub rax, r13
    rax = t22;

    // 0x18224d97e: add r9, r13
    r9 = t23;

    // 0x18224d985: add r9, rax
    r9 = v4291;

    // 0x18224d9ae: imul rdx, rax
    rdx = v4330;

    // 0x18224d9bc: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3082;

    // 0x18224d9c0: mov rax, rsi
    rax = v4355;

    // 0x18224d9c3: xor rax, rdi
    rax = t24;

    // 0x18224d9c6: imul rax, rdi
    rax = t25;

    // 0x18224d9ca: mov rcx, rax
    rcx = v4366;

    // 0x18224d9cd: shr rcx, 0x3c
    rcx = t26;

    // 0x18224d9d1: mov r8, rax
    r8 = v4366;

    // 0x18224d9d4: shr r8, 0x20
    r8 = t27;

    // 0x18224d9d8: shr r8, cl
    r8 = t28;

    // 0x18224d9e2: xor r8, rax
    r8 = t29;

    // 0x18224d9e5: imul r8, rdi
    r8 = t30;

    // 0x18224d9f3: mov rdi, rsi
    rdi = v4355;

    // 0x18224d9f6: xor rdi, rax
    rdi = t31;

    // 0x18224d9f9: imul rdi, rax
    rdi = t32;

    // 0x18224d9fd: mov rcx, rdi
    rcx = v4433;

    // 0x18224da00: shr rcx, 0x3c
    rcx = t33;

    // 0x18224da04: mov rdx, rdi
    rdx = v4433;

    // 0x18224da07: shr rdx, 0x20
    rdx = t34;

    // 0x18224da0b: shr rdx, cl
    rdx = t35;

    // 0x18224da0e: xor rdx, rdi
    rdx = t36;

    // 0x18224da11: imul rdx, rax
    rdx = t37;

    // 0x18224da15: xor rdx, r8
    rdx = t38;

    // 0x18224da22: mov rbx, rsi
    rbx = v4355;

    // 0x18224da25: xor rsi, rdi
    rsi = t39;

    // 0x18224da28: imul rsi, rdi
    rsi = t40;

    // 0x18224da2c: mov rcx, rsi
    rcx = v4491;

    // 0x18224da2f: shr rcx, 0x3c
    rcx = t41;

    // 0x18224da33: mov rax, rsi
    rax = v4491;

    // 0x18224da36: shr rax, 0x20
    rax = t42;

    // 0x18224da3a: shr rax, cl
    rax = t43;

    // 0x18224da47: add r10, rdx
    r10 = t44;

    // 0x18224da4a: xor rax, rsi
    rax = t45;

    // 0x18224da4d: imul rax, rdi
    rax = t46;

    // 0x18224da51: xor rax, r8
    rax = t47;

    // 0x18224da63: sete dl
    rdx = t48;

    // 0x18224da70: mov rsi, rbx
    rsi = v4482;

    // 0x18224da73: xor rsi, rax
    rsi = t49;

    // 0x18224da76: imul rsi, rax
    rsi = t50;

    // 0x18224da7a: mov rcx, rsi
    rcx = v4578;

    // 0x18224da7d: shr rcx, 0x3c
    rcx = t51;

    // 0x18224da81: mov rdi, rsi
    rdi = v4578;

    // 0x18224da84: shr rdi, 0x20
    rdi = t52;

    // 0x18224da88: shr rdi, cl
    rdi = t53;

    // 0x18224da8b: xor rdi, rsi
    rdi = t54;

    // 0x18224da8e: imul rdi, rax
    rdi = t55;

    // 0x18224da92: xor rdi, r8
    rdi = t56;

    // 0x18224daa8: sete r15b
    r15 = t57;

    // 0x18224daac: and r15d, edx
    r15 = t58;

    // 0x18224dabd: mov rdx, rbx
    rdx = v4482;

    // 0x18224dac0: xor rdx, rax
    rdx = t59;

    // 0x18224dac3: imul rdx, rax
    rdx = t60;

    // 0x18224dac7: mov rcx, rdx
    rcx = v4665;

    // 0x18224daca: shr rcx, 0x3c
    rcx = t61;

    // 0x18224dace: mov rsi, rdx
    rsi = v4665;

    // 0x18224dad1: shr rsi, 0x20
    rsi = t62;

    // 0x18224dad5: shr rsi, cl
    rsi = t63;

    // 0x18224dad8: xor rsi, rdx
    rsi = t64;

    // 0x18224dadb: imul rsi, rax
    rsi = t65;

    // 0x18224dadf: xor rsi, r8
    rsi = t66;

    // 0x18224daf1: sete bl
    rbx = t67;

    // 0x18224db01: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2991;

    // 0x18224db05: mov rsi, rdi
    rsi = v4740;

    // 0x18224db0f: mov rcx, rsi
    rcx = v4751;

    // 0x18224db16: mov rax, rsi
    rax = v4751;

    // 0x18224db3f: mov rsi, rdi
    rsi = v4740;

    // 0x18224db42: mov r8, rdi
    r8 = v4740;

    // 0x18224db4c: mov rcx, rsi
    rcx = v4817;

    // 0x18224db53: mov rdi, rsi
    rdi = v4817;

    // 0x18224db7e: mov rdi, r8
    rdi = v4808;

    // 0x18224db88: mov rcx, rdi
    rcx = v4884;

    // 0x18224db8f: mov rdx, rdi
    rdx = v4884;

    // 0x18224dbad: mov rdi, r8
    rdi = v4808;

    // 0x18224dbb0: mov r14, r8
    r14 = v4808;

    // 0x18224dbba: mov rcx, rdi
    rcx = v4944;

    // 0x18224dbc1: mov r8, rdi
    r8 = v4944;

    // 0x18224dbf2: mov esi, r15d
    rsi = t58;

    // 0x18224dbf5: and esi, ebx
    rsi = t68;

    // 0x18224dbfb: imul r10, rsi
    r10 = t69;

    // 0x18224dbff: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2900;

    // 0x18224dc12: sub r11, r10
    r11 = t70;

    // 0x18224dc1d: imul r11, rsi
    r11 = v5054;

    // 0x18224dc24: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4161;

    // 0x18224dc28: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3030;

    // 0x18224dc2c: mov rcx, qword ptr [rcx + rdx]
    rcx = v3515;

    // 0x18224dc4f: mov r8, rcx
    r8 = v5111;

    // 0x18224dc60: mov rsi, r14
    rsi = v4935;

    // 0x18224dc6a: mov rcx, rsi
    rcx = v5142;

    // 0x18224dc71: mov rdi, rsi
    rdi = v5142;

    // 0x18224dc85: add r11, r10
    r11 = t71;

    // 0x18224dc88: sub rdi, r11
    rdi = t72;

    // 0x18224dc95: add r14, rdi
    r14 = t73;

    // 0x18224dc9c: add r14, r11
    r14 = v5189;

    // 0x18224dca9: mov rsi, r9
    rsi = v5105;

    // 0x18224dcac: xor rsi, rdx
    rsi = v5227;

    // 0x18224dcb3: mov rcx, rsi
    rcx = v5238;

    // 0x18224dcba: mov rax, rsi
    rax = v5238;

    // 0x18224dcce: mov r8, r9
    r8 = v5105;

    // 0x18224dcd1: mov r10, r9
    r10 = v5105;

    // 0x18224dcd4: xor r8, rdi
    r8 = v5267;

    // 0x18224dcdb: mov rcx, r8
    rcx = v5280;

    // 0x18224dce2: mov r9, r8
    r9 = v5280;

    // 0x18224dd14: mov rdi, r10
    rdi = v5271;

    // 0x18224dd17: xor rdi, rsi
    rdi = v5347;

    // 0x18224dd1e: mov rcx, rdi
    rcx = v5358;

    // 0x18224dd25: mov r8, rdi
    r8 = v5358;

    // 0x18224dd4f: mov r11, r12
    r11 = v2811;

    // 0x18224dd59: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2919;

    // 0x18224dd6a: sub r12, r14
    r12 = t74;

    // 0x18224dd75: imul r12, rsi
    r12 = v5449;

    // 0x18224dd8c: mov r8, r10
    r8 = v5271;

    // 0x18224dd96: mov rdi, r10
    rdi = v5271;

    // 0x18224dd99: xor rdi, rsi
    rdi = v5490;

    // 0x18224dda0: mov rcx, rdi
    rcx = v5514;

    // 0x18224dda7: mov r10, rdi
    r10 = v5514;

    // 0x18224ddd6: mov r15, rsi
    r15 = v5577;

    // 0x18224dde7: mov rsi, r8
    rsi = v5492;

    // 0x18224ddea: xor rsi, rdx
    rsi = v5597;

    // 0x18224ddf1: mov rcx, rsi
    rcx = v5608;

    // 0x18224ddf8: mov rdi, rsi
    rdi = v5608;

    // 0x18224de0c: sub rdi, r14
    rdi = t75;

    // 0x18224de0f: sub rdi, r12
    rdi = t76;

    // 0x18224de1c: add r8, rdi
    r8 = t77;

    // 0x18224de29: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3082;

    // 0x18224de2d: mov rsi, rdi
    rsi = v5683;

    // 0x18224de30: xor rsi, rdx
    rsi = t78;

    // 0x18224de33: imul rsi, rdx
    rsi = t79;

    // 0x18224de37: mov rcx, rsi
    rcx = v5694;

    // 0x18224de3a: shr rcx, 0x3c
    rcx = t80;

    // 0x18224de3e: mov rax, rsi
    rax = v5694;

    // 0x18224de41: shr rax, 0x20
    rax = t81;

    // 0x18224de45: shr rax, cl
    rax = t82;

    // 0x18224de48: xor rax, rsi
    rax = t83;

    // 0x18224de55: mov r10, rdi
    r10 = v5683;

    // 0x18224de58: mov r9, rdi
    r9 = v5683;

    // 0x18224de5b: xor r10, rsi
    r10 = t84;

    // 0x18224de5e: imul r10, rsi
    r10 = t85;

    // 0x18224de62: mov rcx, r10
    rcx = v5743;

    // 0x18224de65: shr rcx, 0x3c
    rcx = t86;

    // 0x18224de69: mov rdi, r10
    rdi = v5743;

    // 0x18224de6c: shr rdi, 0x20
    rdi = t87;

    // 0x18224de70: shr rdi, cl
    rdi = t88;

    // 0x18224de73: imul rax, rdx
    rax = t89;

    // 0x18224de77: xor rdi, r10
    rdi = t90;

    // 0x18224de7a: imul rdi, rsi
    rdi = t91;

    // 0x18224de7e: xor rax, rdi
    rax = t92;

    // 0x18224de8b: mov rsi, r9
    rsi = v5734;

    // 0x18224de8e: xor rsi, rdx
    rsi = t93;

    // 0x18224de91: imul rsi, rdx
    rsi = t94;

    // 0x18224de95: mov rcx, rsi
    rcx = v5805;

    // 0x18224de98: shr rcx, 0x3c
    rcx = t95;

    // 0x18224de9c: mov r10, rsi
    r10 = v5805;

    // 0x18224de9f: shr r10, 0x20
    r10 = t96;

    // 0x18224dea3: shr r10, cl
    r10 = t97;

    // 0x18224deb0: xor rcx, rax
    rcx = t98;

    // 0x18224deb3: xor r10, rsi
    r10 = t99;

    // 0x18224deb6: imul r10, rdx
    r10 = t100;

    // 0x18224deba: xor r10, rdi
    r10 = t101;

    // 0x18224dec7: xor rax, r10
    rax = t102;

    // 0x18224ded8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2867;

    // 0x18224dedf: add r8, r12
    r8 = v5470;

    // 0x18224dee2: add r8, r14
    r8 = t103;

    // 0x18224deef: sub r11, r8
    r11 = t104;

    // 0x18224defd: or rax, rcx
    rax = t105;

    // 0x18224df00: sete al
    rax = t106;

    // 0x18224df03: and al, sil
    rax = t107;

    // 0x18224df10: mov rsi, r9
    rsi = v5734;

    // 0x18224df13: mov r15, r9
    r15 = v5734;

    // 0x18224df16: xor r15, rdx
    r15 = t108;

    // 0x18224df19: imul r15, rdx
    r15 = t109;

    // 0x18224df1d: mov rcx, r15
    rcx = v5968;

    // 0x18224df20: shr rcx, 0x3c
    rcx = t110;

    // 0x18224df24: mov r10, r15
    r10 = v5968;

    // 0x18224df27: shr r10, 0x20
    r10 = t111;

    // 0x18224df2b: shr r10, cl
    r10 = t112;

    // 0x18224df2e: xor r10, r15
    r10 = t113;

    // 0x18224df31: imul r10, rdx
    r10 = t114;

    // 0x18224df35: xor r10, rdi
    r10 = t115;

    // 0x18224df42: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x18224df5e: sete r15b
    r15 = t116;

    // 0x18224df6c: mov rdx, rsi
    rdx = v5957;

    // 0x18224df6f: xor rdx, r10
    rdx = t117;

    // 0x18224df72: imul rdx, r10
    rdx = t118;

    // 0x18224df76: mov rcx, rdx
    rcx = v6062;

    // 0x18224df79: shr rcx, 0x3c
    rcx = t119;

    // 0x18224df7d: mov rsi, rdx
    rsi = v6062;

    // 0x18224df80: shr rsi, 0x20
    rsi = t120;

    // 0x18224df84: shr rsi, cl
    rsi = t121;

    // 0x18224df8d: xor rsi, rdx
    rsi = t122;

    // 0x18224df90: imul rsi, r10
    rsi = t123;

    // 0x18224df94: xor rsi, rdi
    rsi = t124;

    // 0x18224dfa1: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x18224dfa8: add rcx, rsi
    rcx = t125;

    // 0x18224dfb2: sub rsi, r14
    rsi = t126;

    // 0x18224dfb5: sub rsi, r12
    rsi = t127;

    // 0x18224dfb8: sub rsi, qword ptr [rbp - 0x98]
    rsi = v6157;

    // 0x18224dfbf: sub rsi, r11
    rsi = v6165;

    // 0x18224dfcc: add rdx, rsi
    rdx = t128;

    // 0x18224dfcf: add r8, rax
    r8 = t129;

    // 0x18224dfd2: add r8, r11
    r8 = v6191;

    // 0x18224dfdf: add rax, r8
    rax = t130;

    // 0x18224dfe6: add rax, rdx
    rax = v6209;

    // 0x18224dfe9: mov rcx, rax
    rcx = v6221;

    // 0x18224dffa: mov rax, qword ptr [rbp - 0xa0]
    rax = v2811;

    // 0x18224e004: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2807;

    // 0x18224e00b: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3095;

    // 0x18224e012: sub rsi, r11
    rsi = t131;

    // 0x18224e015: sub rsi, rdx
    rsi = t132;

    // 0x18224e022: add rdi, rsi
    rdi = t133;

    // 0x18224e028: mov sil, byte ptr [rbp - 2]
    rsi = t134;

    // 0x18224e02c: or sil, bl
    rsi = t135;

    // 0x18224e036: or rsi, r15
    rsi = v6302;

    // 0x18224e040: imul rdi, rsi
    rdi = v6275;

    // 0x18224e051: add r8, rdi
    r8 = t136;

    // 0x18224e05b: mov rcx, r9
    rcx = v6017;

    // 0x18224e06b: and edi, dword ptr [rbp - 0x5c]
    rdi = t137;

    // 0x18224e06e: and edi, dword ptr [rbp - 0x60]
    rdi = t138;

    // 0x18224e071: mov r9, qword ptr [rbp - 0x10]
    r9 = v5111;

    // 0x18224e075: or edi, r9d
    rdi = t138;

    // 0x18224e07c: and r8d, edi
    r8 = t139;

    // 0x18224e07f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3017;

    // 0x18224e086: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2991;

    // 0x18224e08a: sub r10, rdi
    r10 = t140;

    // 0x18224e08d: mov r12, qword ptr [rbp - 0x18]
    r12 = v5577;

    // 0x18224e091: or r8d, r12d
    r8 = t139;

    // 0x18224e094: imul r8, r10
    r8 = t141;

    // 0x18224e098: mov r14, qword ptr [rbp - 0x80]
    r14 = v3056;

    // 0x18224e09c: sub r14, rdi
    r14 = t142;

    // 0x18224e09f: add rdi, r8
    rdi = t143;

    // 0x18224e0a2: sub r14, r8
    r14 = t144;

    // 0x18224e0a5: sub r10, r8
    r10 = t145;

    // 0x18224e0a8: mov r13, qword ptr [rbp - 0x20]
    r13 = v5922;

    // 0x18224e0b0: add rdi, r14
    rdi = v6461;

    // 0x18224e0b3: sub r10, r14
    r10 = v6477;

    // 0x18224e0ba: add r10, rdi
    r10 = v6491;

    // 0x18224e0ce: mov r8, qword ptr [rbp - 0x100]
    r8 = v2809;

    // 0x18224e0d5: sub r8, r11
    r8 = t146;

    // 0x18224e0d8: sub r8, rdi
    r8 = t147;

    // 0x18224e0db: mov r10, r8
    r10 = v6549;

    // 0x18224e0e8: add r8, r10
    r8 = t148;

    // 0x18224e0eb: imul r8, rsi
    r8 = v6561;

    // 0x18224e0ff: add r8, rsi
    r8 = t149;

    // 0x18224e106: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3043;

    // 0x18224e10d: mov rax, qword ptr [rbp - 0xa8]
    rax = v5271;

    // 0x18224e114: sub rbx, rax
    rbx = v6610;

    // 0x18224e117: mov rdi, rbx
    rdi = v6614;

    // 0x18224e11a: mov r15, qword ptr [rbp - 0x50]
    r15 = v5019;

    // 0x18224e11e: imul rdi, r15
    rdi = t150;

    // 0x18224e122: lea r8, [rdi + rax]
    r8 = v6626;

    // 0x18224e126: mov r11, qword ptr [rbp - 0x110]
    r11 = v3069;

    // 0x18224e12d: sub r11, r8
    r11 = t151;

    // 0x18224e130: imul r11, qword ptr [rbp - 0x48]
    r11 = v6634;

    // 0x18224e135: add r8, r11
    r8 = t152;

    // 0x18224e138: add r11, rdi
    r11 = t153;

    // 0x18224e13b: sub rbx, r11
    rbx = t154;

    // 0x18224e13e: mov rdi, rbx
    rdi = v6662;

    // 0x18224e145: lea r10, [r11 + rdi]
    r10 = v6654;

    // 0x18224e149: mov r14, r11
    r14 = v6654;

    // 0x18224e14c: neg r10
    r10 = t155;

    // 0x18224e14f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5457;

    // 0x18224e153: imul r10, r9
    r10 = v6680;

    // 0x18224e157: lea r11, [rdi + r10]
    r11 = v6690;

    // 0x18224e15b: add r8, r11
    r8 = t156;

    // 0x18224e15e: sub rbx, r11
    rbx = t157;

    // 0x18224e161: sub rsi, r14
    rsi = t158;

    // 0x18224e164: sub rsi, rax
    rsi = v6712;

    // 0x18224e167: sub rsi, rdi
    rsi = v6720;

    // 0x18224e16a: sub rsi, r10
    rsi = t159;

    // 0x18224e16d: mov rdi, r12
    rdi = v6438;

    // 0x18224e174: add r8, rdi
    r8 = v6696;

    // 0x18224e177: sub rsi, rdi
    rsi = v6736;

    // 0x18224e17a: sub rbx, rdi
    rbx = v6704;

    // 0x18224e17d: mov r12, r13
    r12 = v6485;

    // 0x18224e184: add r8, rsi
    r8 = v6750;

    // 0x18224e187: sub rbx, rsi
    rbx = v6766;

    // 0x18224e18a: mov r13, qword ptr [rbp - 0x88]
    r13 = v6093;

    // 0x18224e195: add rbx, r8
    rbx = v6780;

    // 0x18224e19c: mov r11, qword ptr [rbp - 0x120]
    r11 = v3108;

    // 0x18224e1a3: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3708;

    // 0x18224e1aa: sub r11, rbx
    r11 = t160;

    // 0x18224e1b7: add r11, rdi
    r11 = t161;

    // 0x18224e1ba: mov rsi, r15
    rsi = v6624;

    // 0x18224e1bd: imul rsi, r11
    rsi = t162;

    // 0x18224e1c1: mov r15, qword ptr [rbp - 0x30]
    r15 = v6036;

    // 0x18224e1c8: sub r15, rsi
    r15 = t163;

    // 0x18224e1cb: add r15, rdi
    r15 = t164;

    // 0x18224e1ce: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5062;

    // 0x18224e1d2: imul r15, rcx
    r15 = v6867;

    // 0x18224e1d6: lea rdi, [rsi + r15]
    rdi = t165;

    // 0x18224e1da: sub r11, rdi
    r11 = t166;

    // 0x18224e1dd: mov r8, r11
    r8 = v6883;

    // 0x18224e1e0: mov r14, qword ptr [rbp - 0x10]
    r14 = v5111;

    // 0x18224e1e8: mov rax, qword ptr [rbp - 0xc8]
    rax = v3745;

    // 0x18224e1ef: sub rax, rdi
    rax = t167;

    // 0x18224e1f2: sub rax, r8
    rax = v6901;

    // 0x18224e1f5: imul rax, r9
    rax = v6909;

    // 0x18224e1f9: sub r11, r8
    r11 = v6883;

    // 0x18224e1fc: sub r11, rax
    r11 = t168;

    // 0x18224e1ff: sub rdx, rdi
    rdx = t169;

    // 0x18224e202: sub rdx, rbx
    rdx = t170;

    // 0x18224e205: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5577;

    // 0x18224e20d: sub rdx, r8
    rdx = v6945;

    // 0x18224e210: sub rdx, rax
    rdx = t171;

    // 0x18224e213: sub rdx, rdi
    rdx = v6967;

    // 0x18224e220: add r10, rdx
    r10 = t172;

    // 0x18224e223: add rsi, qword ptr [rbp - 0xd0]
    rsi = t173;

    // 0x18224e22a: add rsi, r15
    rsi = t174;

    // 0x18224e22d: add rsi, r8
    rsi = v7001;

    // 0x18224e230: add rsi, rax
    rsi = t175;

    // 0x18224e233: sub r11, rdi
    r11 = v6929;

    // 0x18224e236: add rsi, rdi
    rsi = v7017;

    // 0x18224e23d: sub r11, r10
    r11 = v7025;

    // 0x18224e240: add rsi, r10
    rsi = v7033;

    // 0x18224e247: mov r15, r13
    r15 = v6796;

    // 0x18224e24a: add rsi, r11
    rsi = v7053;

    // 0x18224e24d: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x18224e258: mov r8, qword ptr [rbp - 0x128]
    r8 = v3121;

    // 0x18224e25f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5090;

    // 0x18224e266: sub r8, rbx
    r8 = t176;

    // 0x18224e269: mov rdx, r8
    rdx = v7092;

    // 0x18224e26c: mov rax, qword ptr [rbp - 0x50]
    rax = v5019;

    // 0x18224e270: imul rdx, rax
    rdx = t177;

    // 0x18224e274: lea r10, [rdx + rbx]
    r10 = t178;

    // 0x18224e278: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3004;

    // 0x18224e27f: sub rdi, r10
    rdi = t179;

    // 0x18224e282: imul rdi, rcx
    rdi = v7112;

    // 0x18224e286: add r10, rdi
    r10 = t180;

    // 0x18224e289: add rdi, rdx
    rdi = t181;

    // 0x18224e28c: sub r8, rdi
    r8 = t182;

    // 0x18224e28f: mov rdx, r8
    rdx = v7140;

    // 0x18224e296: lea rsi, [rdi + rdx]
    rsi = v7132;

    // 0x18224e29a: mov r11, rdi
    r11 = v7132;

    // 0x18224e29d: neg rsi
    rsi = t183;

    // 0x18224e2a0: imul rsi, r9
    rsi = v7158;

    // 0x18224e2a4: lea rdi, [rdx + rsi]
    rdi = v7166;

    // 0x18224e2a8: add r10, rdi
    r10 = t184;

    // 0x18224e2ab: sub r8, rdi
    r8 = t185;

    // 0x18224e2ae: mov r13, qword ptr [rbp - 0x40]
    r13 = v3082;

    // 0x18224e2b2: sub r13, r11
    r13 = t186;

    // 0x18224e2b5: sub r13, rbx
    r13 = t187;

    // 0x18224e2b8: sub r13, rdx
    r13 = v7198;

    // 0x18224e2bb: sub r13, rsi
    r13 = t188;

    // 0x18224e2be: mov rbx, r15
    rbx = v7065;

    // 0x18224e2c1: or rbx, r12
    rbx = v6774;

    // 0x18224e2c4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5577;

    // 0x18224e2c8: or rbx, rcx
    rbx = v7231;

    // 0x18224e2d5: imul rsi, rax
    rsi = t189;

    // 0x18224e2e3: add rdx, rsi
    rdx = t190;

    // 0x18224e2e6: mov rax, qword ptr [rbp - 0x48]
    rax = v5062;

    // 0x18224e2ea: imul rdx, rax
    rdx = v7248;

    // 0x18224e2ee: sub rsi, rdx
    rsi = t191;

    // 0x18224e2fb: add rdi, rsi
    rdi = t192;

    // 0x18224e302: sub rsi, rdi
    rsi = v7262;

    // 0x18224e30f: add r11, rsi
    r11 = t193;

    // 0x18224e312: imul r11, r9
    r11 = v7294;

    // 0x18224e316: sub rsi, r11
    rsi = t194;

    // 0x18224e323: add r14, rsi
    r14 = t195;

    // 0x18224e32e: add r10, rcx
    r10 = v7172;

    // 0x18224e331: sub r13, rcx
    r13 = v7214;

    // 0x18224e334: sub r8, rcx
    r8 = v7180;

    // 0x18224e33b: add r10, r13
    r10 = v7332;

    // 0x18224e33e: sub r8, r13
    r8 = v7348;

    // 0x18224e345: add r8, r10
    r8 = v7360;

    // 0x18224e348: mov r12, qword ptr [rbp - 0x58]
    r12 = v2792;

    // 0x18224e35e: mov r9, qword ptr [rbp - 0x50]
    r9 = v5019;

    // 0x18224e362: imul r8, r9
    r8 = t196;

    // 0x18224e366: or r9, rax
    r9 = t197;

    // 0x18224e369: or r9, qword ptr [rbp - 0x10]
    r9 = v7409;

    // 0x18224e36d: mov r10, qword ptr [rbp - 0x118]
    r10 = v3465;

    // 0x18224e374: sub r10, qword ptr [rbp - 0xd8]
    r10 = t198;

    // 0x18224e37b: mov rax, qword ptr [rbp - 0xe8]
    rax = v3983;

    // 0x18224e382: imul r9, rax
    r9 = t199;

    // 0x18224e386: sub r10, r9
    r10 = t200;

    // 0x18224e389: mov r13, r10
    r13 = v7439;

    // 0x18224e396: add r10, r13
    r10 = t201;

    // 0x18224e399: imul r10, qword ptr [rbp - 0x28]
    r10 = v7451;

    // 0x18224e39e: sub rax, r9
    rax = t202;

    // 0x18224e3a1: sub rax, r10
    rax = t203;

    // 0x18224e3a8: add r9, qword ptr [rbp - 0xe0]
    r9 = t204;

    // 0x18224e3af: add r9, r10
    r9 = t205;

    // 0x18224e3b2: add r9, rax
    r9 = v7491;

    // 0x18224e3bd: mov rax, qword ptr [rbp - 0x90]
    rax = v6130;

    // 0x18224e3cc: sub rsi, r14
    rsi = v7306;

    // 0x18224e3d9: add rcx, rsi
    rcx = t206;

    // 0x18224e3e1: sub rsi, rcx
    rsi = v7531;

    // 0x18224e3ee: add r9, rsi
    r9 = t207;

    // 0x18224e3f5: add r8, qword ptr [rbp - 0x78]
    r8 = t208;

    // 0x18224e3f9: add r8, rdx
    r8 = t209;

    // 0x18224e3fc: add r8, rdi
    r8 = v7583;

    // 0x18224e3ff: add r8, r11
    r8 = t210;

    // 0x18224e402: add r8, r14
    r8 = v7599;

    // 0x18224e405: add r8, rcx
    r8 = v7607;

    // 0x18224e408: add r8, r9
    r8 = v7615;

    // 0x18224e415: add rcx, r8
    rcx = t211;

    // 0x18224e418: add rcx, qword ptr [rbp - 0x38]
    rcx = t212;

    // 0x18224e423: pop rbp
    rbp = v2057;

    // 0x1822201ab: mov rsp, r12
    rsp = v7388;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6341;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6511;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6591;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6802;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7067;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7380;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7499;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7729;

    // 0x18005c632: mov rsi, rdx
    rsi = v7683;

    // 0x18005c635: imul rsi, r11
    rsi = t213;

    // 0x18005c639: mov rax, rsi
    rax = v7795;

    // 0x18005c63c: shr rax, 0x20
    rax = t214;

    // 0x18005c640: mov rcx, rsi
    rcx = v7795;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t215;

    // 0x18005c647: shr rax, cl
    rax = t216;

    // 0x18005c64a: xor rax, rsi
    rax = t217;

    // 0x18005c64d: imul rax, r11
    rax = t218;

    // 0x18005c651: xor rax, rdx
    rax = t219;

    // 0x18005c65e: imul rdx, rax
    rdx = t220;

    // 0x18005c66c: xor rcx, rdx
    rcx = t221;

    // 0x18005c67e: imul rax, rdx
    rax = t222;

    // 0x18005c68c: xor rsi, rax
    rsi = t223;

    // 0x18005c68f: mov r11, rcx
    r11 = v7850;

    // 0x18005c697: mov rax, r11
    rax = v7880;

    // 0x18005c69a: mul r10
    rax = t224;
    rdx = t225;

    // 0x18005c69d: div r8
    rax = t226;
    rdx = t227;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t235;
    *(uint8_t*)0x7fff001fee6e = t236;
    *(uint8_t*)0x7fff001fee6d = t237;
    *(uint8_t*)0x7fff001fee6c = t238;
    *(uint8_t*)0x7fff001fee6b = t239;
    *(uint8_t*)0x7fff001fee6a = t240;
    *(uint8_t*)0x7fff001fee69 = t241;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t249;
    *(uint8_t*)0x7fff001fee7e = t250;
    *(uint8_t*)0x7fff001fee7d = t251;
    *(uint8_t*)0x7fff001fee7c = t252;
    *(uint8_t*)0x7fff001fee7b = t253;
    *(uint8_t*)0x7fff001fee7a = t254;
    *(uint8_t*)0x7fff001fee79 = t255;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t263;
    *(uint8_t*)0x7fff001feeae = t264;
    *(uint8_t*)0x7fff001feead = t265;
    *(uint8_t*)0x7fff001feeac = t266;
    *(uint8_t*)0x7fff001feeab = t267;
    *(uint8_t*)0x7fff001feeaa = t268;
    *(uint8_t*)0x7fff001feea9 = t269;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t270;
    *(uint8_t*)0x7fff001fef1e = t271;
    *(uint8_t*)0x7fff001fef1d = t272;
    *(uint8_t*)0x7fff001fef1c = t273;
    *(uint8_t*)0x7fff001fef1b = t274;
    *(uint8_t*)0x7fff001fef1a = t275;
    *(uint8_t*)0x7fff001fef19 = t276;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t277;
    *(uint8_t*)0x7fff001fef5e = t278;
    *(uint8_t*)0x7fff001fef5d = t279;
    *(uint8_t*)0x7fff001fef5c = t280;
    *(uint8_t*)0x7fff001fef5b = t281;
    *(uint8_t*)0x7fff001fef5a = t282;
    *(uint8_t*)0x7fff001fef59 = t283;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t284;
    *(uint8_t*)0x7fff001fef76 = t285;
    *(uint8_t*)0x7fff001fef75 = t286;
    *(uint8_t*)0x7fff001fef74 = t287;
    *(uint8_t*)0x7fff001fef73 = t288;
    *(uint8_t*)0x7fff001fef72 = t289;
    *(uint8_t*)0x7fff001fef71 = t290;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t291;
    *(uint8_t*)0x7fff001fefa6 = t292;
    *(uint8_t*)0x7fff001fefa5 = t293;
    *(uint8_t*)0x7fff001fefa4 = t294;
    *(uint8_t*)0x7fff001fefa3 = t295;
    *(uint8_t*)0x7fff001fefa2 = t296;
    *(uint8_t*)0x7fff001fefa1 = t297;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t298;
    *(uint8_t*)0x7fff001fefae = t299;
    *(uint8_t*)0x7fff001fefad = t300;
    *(uint8_t*)0x7fff001fefac = t301;
    *(uint8_t*)0x7fff001fefab = t302;
    *(uint8_t*)0x7fff001fefaa = t303;
    *(uint8_t*)0x7fff001fefa9 = t304;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221bce7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182287ab5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182287ac6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18224d49f: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18224d4b1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x18224d4d4: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t305;
    *(uint8_t*)0x7fff001fed36 = t306;
    *(uint8_t*)0x7fff001fed35 = t307;
    *(uint8_t*)0x7fff001fed34 = t308;
    *(uint8_t*)0x7fff001fed33 = t309;
    *(uint8_t*)0x7fff001fed32 = t310;
    *(uint8_t*)0x7fff001fed31 = t311;
    *(uint64_t*)0x7fff001fed30 = v2809;

    // 0x18224d4e5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xeddf5ba283871fe1;

    // 0x18224d4e8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18224d4f9: cmp r12, rax
    *(bytes<0>*)<sym> = 0xeddf5ba283871fe2;

    // 0x18224d50a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4bf8607a901b0e7d;

    // 0x18224d50d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18224d51d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4bf8607a901b0e7e;

    // 0x18224d530: cmp r12, rax
    *(bytes<0>*)<sym> = 0x10b4907d6df96bda;

    // 0x18224d543: cmp r12, rax
    *(bytes<0>*)<sym> = 0x10b4907d6df96bd9;

    // 0x18224d54a: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x18224d55b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2956;

    // 0x18224d55f: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18224d567: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2991;

    // 0x18224d56f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t312;
    *(uint8_t*)0x7fff001fed06 = t313;
    *(uint8_t*)0x7fff001fed05 = t314;
    *(uint8_t*)0x7fff001fed04 = t315;
    *(uint8_t*)0x7fff001fed03 = t316;
    *(uint8_t*)0x7fff001fed02 = t317;
    *(uint8_t*)0x7fff001fed01 = t318;
    *(uint64_t*)0x7fff001fed00 = v3004;

    // 0x18224d57a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t319;
    *(uint8_t*)0x7fff001fed3e = t320;
    *(uint8_t*)0x7fff001fed3d = t321;
    *(uint8_t*)0x7fff001fed3c = t322;
    *(uint8_t*)0x7fff001fed3b = t323;
    *(uint8_t*)0x7fff001fed3a = t324;
    *(uint8_t*)0x7fff001fed39 = t325;
    *(uint64_t*)0x7fff001fed38 = v3017;

    // 0x18224d585: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t326;
    *(uint8_t*)0x7fff001fee1e = t327;
    *(uint8_t*)0x7fff001fee1d = t328;
    *(uint8_t*)0x7fff001fee1c = t329;
    *(uint8_t*)0x7fff001fee1b = t330;
    *(uint8_t*)0x7fff001fee1a = t331;
    *(uint8_t*)0x7fff001fee19 = t332;
    *(uint64_t*)0x7fff001fee18 = v3030;

    // 0x18224d58d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t333;
    *(uint8_t*)0x7fff001fed2e = t334;
    *(uint8_t*)0x7fff001fed2d = t335;
    *(uint8_t*)0x7fff001fed2c = t336;
    *(uint8_t*)0x7fff001fed2b = t337;
    *(uint8_t*)0x7fff001fed2a = t338;
    *(uint8_t*)0x7fff001fed29 = t339;
    *(uint64_t*)0x7fff001fed28 = v3043;

    // 0x18224d59b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t340;
    *(uint8_t*)0x7fff001fedb6 = t341;
    *(uint8_t*)0x7fff001fedb5 = t342;
    *(uint8_t*)0x7fff001fedb4 = t343;
    *(uint8_t*)0x7fff001fedb3 = t344;
    *(uint8_t*)0x7fff001fedb2 = t345;
    *(uint8_t*)0x7fff001fedb1 = t346;
    *(uint64_t*)0x7fff001fedb0 = v3056;

    // 0x18224d5a6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t347;
    *(uint8_t*)0x7fff001fed26 = t348;
    *(uint8_t*)0x7fff001fed25 = t349;
    *(uint8_t*)0x7fff001fed24 = t350;
    *(uint8_t*)0x7fff001fed23 = t351;
    *(uint8_t*)0x7fff001fed22 = t352;
    *(uint8_t*)0x7fff001fed21 = t353;
    *(uint64_t*)0x7fff001fed20 = v3069;

    // 0x18224d5b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t354;
    *(uint8_t*)0x7fff001fedf6 = t355;
    *(uint8_t*)0x7fff001fedf5 = t356;
    *(uint8_t*)0x7fff001fedf4 = t357;
    *(uint8_t*)0x7fff001fedf3 = t358;
    *(uint8_t*)0x7fff001fedf2 = t359;
    *(uint8_t*)0x7fff001fedf1 = t360;
    *(uint64_t*)0x7fff001fedf0 = v3082;

    // 0x18224d5bf: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3095;

    // 0x18224d5cd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t361;
    *(uint8_t*)0x7fff001fed16 = t362;
    *(uint8_t*)0x7fff001fed15 = t363;
    *(uint8_t*)0x7fff001fed14 = t364;
    *(uint8_t*)0x7fff001fed13 = t365;
    *(uint8_t*)0x7fff001fed12 = t366;
    *(uint8_t*)0x7fff001fed11 = t367;
    *(uint64_t*)0x7fff001fed10 = v3108;

    // 0x18224d5db: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t368;
    *(uint8_t*)0x7fff001fed0e = t369;
    *(uint8_t*)0x7fff001fed0d = t370;
    *(uint8_t*)0x7fff001fed0c = t371;
    *(uint8_t*)0x7fff001fed0b = t372;
    *(uint8_t*)0x7fff001fed0a = t373;
    *(uint8_t*)0x7fff001fed09 = t374;
    *(uint64_t*)0x7fff001fed08 = v3121;

    // 0x18224d606: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18224d621: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18224d66c: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18224d6d5: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3431;

    // 0x18224d6f3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x35;
    *(uint8_t*)0x7fff001fed1e = 0x7d;
    *(uint8_t*)0x7fff001fed1d = 0x32;
    *(uint8_t*)0x7fff001fed1c = 0x8a;
    *(uint8_t*)0x7fff001fed1b = 0xa9;
    *(uint8_t*)0x7fff001fed1a = 0xad;
    *(uint8_t*)0x7fff001fed19 = 0xe4;
    *(uint64_t*)0x7fff001fed18 = v3465;

    // 0x18224d721: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t375;
    *(uint8_t*)0x7fff001fed7e = t376;
    *(uint8_t*)0x7fff001fed7d = t377;
    *(uint8_t*)0x7fff001fed7c = t378;
    *(uint8_t*)0x7fff001fed7b = t379;
    *(uint8_t*)0x7fff001fed7a = t380;
    *(uint8_t*)0x7fff001fed79 = t381;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x18224d72f: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7 = 0x93;
    *(uint8_t*)0x6 = 0x13;
    *(uint8_t*)0x5 = 0x4c;
    *(uint8_t*)0x4 = 0x3f;
    *(uint8_t*)0x3 = 0x4a;
    *(uint8_t*)0x2 = 0xbe;
    *(uint8_t*)0x1 = 0x54;
    *(uint64_t*)0x0 = v3515;

    // 0x18224d786: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xbd;
    *(uint64_t*)0x7fff001fedb8 = v3136;

    // 0x18224d7ab: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x69;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0x4b;
    *(uint8_t*)0x7fff001fed74 = 0xa6;
    *(uint8_t*)0x7fff001fed73 = 0xa2;
    *(uint8_t*)0x7fff001fed72 = 0x21;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v3708;

    // 0x18224d7cf: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x1d;
    *(uint8_t*)0x7fff001fed6e = 0x41;
    *(uint8_t*)0x7fff001fed6d = 0xfc;
    *(uint8_t*)0x7fff001fed6c = 0x81;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x5b;
    *(uint8_t*)0x7fff001fed69 = 0x57;
    *(uint64_t*)0x7fff001fed68 = v3745;

    // 0x18224d7ea: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xe2;
    *(uint8_t*)0x7fff001fed66 = 0xbe;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0x7f;
    *(uint8_t*)0x7fff001fed63 = 0x61;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0x7f;
    *(uint64_t*)0x7fff001fed60 = v3772;

    // 0x18224d7fe: mov qword ptr [r9 + rdx], rsi
    *(uint8_t*)0x1821d38d7 = 0x0;
    *(uint8_t*)0x1821d38d6 = 0x0;
    *(uint8_t*)0x1821d38d5 = 0x0;
    *(uint8_t*)0x1821d38d4 = 0x0;
    *(uint8_t*)0x1821d38d3 = 0x61;
    *(uint8_t*)0x1821d38d2 = 0xcb;
    *(uint8_t*)0x1821d38d1 = 0xd7;
    *(uint64_t*)0x1821d38d0 = v3791;

    // 0x18224d8a8: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2900;

    // 0x18224d8b3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t382;
    *(uint8_t*)0x7fff001fed4e = t383;
    *(uint8_t*)0x7fff001fed4d = t384;
    *(uint8_t*)0x7fff001fed4c = t385;
    *(uint8_t*)0x7fff001fed4b = t386;
    *(uint8_t*)0x7fff001fed4a = t387;
    *(uint8_t*)0x7fff001fed49 = t388;
    *(uint64_t*)0x7fff001fed48 = v3983;

    // 0x18224d8ca: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t389;
    *(uint8_t*)0x7fff001fed5e = t390;
    *(uint8_t*)0x7fff001fed5d = t391;
    *(uint8_t*)0x7fff001fed5c = t392;
    *(uint8_t*)0x7fff001fed5b = t393;
    *(uint8_t*)0x7fff001fed5a = t394;
    *(uint8_t*)0x7fff001fed59 = t395;
    *(uint64_t*)0x7fff001fed58 = v3979;

    // 0x18224d8fb: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t396;
    *(uint8_t*)0x7fff001fed56 = t397;
    *(uint8_t*)0x7fff001fed55 = t398;
    *(uint8_t*)0x7fff001fed54 = t399;
    *(uint8_t*)0x7fff001fed53 = t400;
    *(uint8_t*)0x7fff001fed52 = t401;
    *(uint8_t*)0x7fff001fed51 = t402;
    *(uint64_t*)0x7fff001fed50 = v4091;

    // 0x18224d90c: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2867;

    // 0x18224d922: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4161;

    // 0x18224d973: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x18224da60: cmp rax, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x18224da9f: cmp rdi, rax
    *(bytes<0>*)<sym> = t404;

    // 0x18224daac: and r15d, edx
    *(bytes<0>*)<sym> = t405;

    // 0x18224daaf: mov dword ptr [rbp - 0x60], r15d
    *(uint8_t*)0x7fff001fedd3 = t406;
    *(uint8_t*)0x7fff001fedd2 = t407;
    *(uint8_t*)0x7fff001fedd1 = t408;
    *(uint8_t*)0x7fff001fedd0 = t409;
    *(uint32_t*)0x7fff001fedd0 = v4639;

    // 0x18224daee: cmp rsi, rax
    *(bytes<0>*)<sym> = t410;

    // 0x18224daf4: mov dword ptr [rbp - 0x5c], ebx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t411;
    *(uint32_t*)0x7fff001fedd4 = t412;

    // 0x18224db2a: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x1821d38df = t413;
    *(uint8_t*)0x1821d38de = t414;
    *(uint8_t*)0x1821d38dd = t415;
    *(uint8_t*)0x1821d38dc = t416;
    *(uint8_t*)0x1821d38db = t417;
    *(uint8_t*)0x1821d38da = t418;
    *(uint8_t*)0x1821d38d9 = t419;
    *(uint64_t*)0x1821d38d8 = v4141;

    // 0x18224dbf5: and esi, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x18224dbf7: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v5019;

    // 0x18224dc19: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5062;

    // 0x18224dc30: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x93;
    *(uint8_t*)0x7fff001fed86 = 0x13;
    *(uint8_t*)0x7fff001fed85 = 0x4c;
    *(uint8_t*)0x7fff001fed84 = 0x3f;
    *(uint8_t*)0x7fff001fed83 = 0x4a;
    *(uint8_t*)0x7fff001fed82 = 0xbe;
    *(uint8_t*)0x7fff001fed81 = 0x54;
    *(uint64_t*)0x7fff001fed80 = v5090;

    // 0x18224dc52: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5111;

    // 0x18224dd52: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xb1;
    *(uint8_t*)0x7fff001fed96 = 0x7a;
    *(uint8_t*)0x7fff001fed95 = 0x3;
    *(uint8_t*)0x7fff001fed94 = 0xaa;
    *(uint8_t*)0x7fff001fed93 = 0x75;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0x1a;
    *(uint64_t*)0x7fff001fed90 = v2811;

    // 0x18224dd71: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5457;

    // 0x18224dd8f: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5271;

    // 0x18224ddc5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf245d2e5cfd27817;

    // 0x18224ddd9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5577;

    // 0x18224dece: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5870;

    // 0x18224def5: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5922;

    // 0x18224df49: cmp r10, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x18224df5a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6036;

    // 0x18224dfab: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t429;
    *(uint8_t*)0x7fff001feda6 = t430;
    *(uint8_t*)0x7fff001feda5 = t431;
    *(uint8_t*)0x7fff001feda4 = t432;
    *(uint8_t*)0x7fff001feda3 = t433;
    *(uint8_t*)0x7fff001feda2 = t434;
    *(uint8_t*)0x7fff001feda1 = t435;
    *(uint64_t*)0x7fff001feda0 = v6130;

    // 0x18224dfec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t436;
    *(uint8_t*)0x7fff001fedfe = t437;
    *(uint8_t*)0x7fff001fedfd = t438;
    *(uint8_t*)0x7fff001fedfc = t439;
    *(uint8_t*)0x7fff001fedfb = t440;
    *(uint8_t*)0x7fff001fedfa = t441;
    *(uint8_t*)0x7fff001fedf9 = t442;
    *(uint64_t*)0x7fff001fedf8 = v6221;

    // 0x18224e039: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6093;

    // 0x18224e054: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t443;
    *(uint8_t*)0x7fff001fee46 = t444;
    *(uint8_t*)0x7fff001fee45 = t445;
    *(uint8_t*)0x7fff001fee44 = t446;
    *(uint8_t*)0x7fff001fee43 = t447;
    *(uint8_t*)0x7fff001fee42 = t448;
    *(uint8_t*)0x7fff001fee41 = t449;
    *(uint64_t*)0x7fff001fee40 = v6229;

    // 0x18224e057: mov qword ptr [r9 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v6341;

    // 0x18224e06b: and edi, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t457;

    // 0x18224e06e: and edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t458;

    // 0x18224e07c: and r8d, edi
    *(bytes<0>*)<sym> = t459;

    // 0x18224e0bd: mov qword ptr [rcx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t460;
    *(uint8_t*)0x7fff001fee76 = t461;
    *(uint8_t*)0x7fff001fee75 = t462;
    *(uint8_t*)0x7fff001fee74 = t463;
    *(uint8_t*)0x7fff001fee73 = t464;
    *(uint8_t*)0x7fff001fee72 = t465;
    *(uint8_t*)0x7fff001fee71 = t466;
    *(uint64_t*)0x7fff001fee70 = v6511;

    // 0x18224e102: mov qword ptr [rcx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t467;
    *(uint8_t*)0x7fff001fee96 = t468;
    *(uint8_t*)0x7fff001fee95 = t469;
    *(uint8_t*)0x7fff001fee94 = t470;
    *(uint8_t*)0x7fff001fee93 = t471;
    *(uint8_t*)0x7fff001fee92 = t472;
    *(uint8_t*)0x7fff001fee91 = t473;
    *(uint64_t*)0x7fff001fee90 = v6591;

    // 0x18224e198: mov qword ptr [rcx + 0x68], rbx
    *(uint8_t*)0x7fff001feeaf = t474;
    *(uint8_t*)0x7fff001feeae = t475;
    *(uint8_t*)0x7fff001feead = t476;
    *(uint8_t*)0x7fff001feeac = t477;
    *(uint8_t*)0x7fff001feeab = t478;
    *(uint8_t*)0x7fff001feeaa = t479;
    *(uint8_t*)0x7fff001feea9 = t480;
    *(uint64_t*)0x7fff001feea8 = v6802;

    // 0x18224e251: mov qword ptr [rax + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t481;
    *(uint8_t*)0x7fff001fefa6 = t482;
    *(uint8_t*)0x7fff001fefa5 = t483;
    *(uint8_t*)0x7fff001fefa4 = t484;
    *(uint8_t*)0x7fff001fefa3 = t485;
    *(uint8_t*)0x7fff001fefa2 = t486;
    *(uint8_t*)0x7fff001fefa1 = t487;
    *(uint64_t*)0x7fff001fefa0 = v7067;

    // 0x18224e34c: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t488;
    *(uint8_t*)0x7fff001fefae = t489;
    *(uint8_t*)0x7fff001fefad = t490;
    *(uint8_t*)0x7fff001fefac = t491;
    *(uint8_t*)0x7fff001fefab = t492;
    *(uint8_t*)0x7fff001fefaa = t493;
    *(uint8_t*)0x7fff001fefa9 = t494;
    *(uint64_t*)0x7fff001fefa8 = v7380;

    // 0x18224e3b5: mov qword ptr [r12 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = t495;
    *(uint8_t*)0x7fff001fefce = t496;
    *(uint8_t*)0x7fff001fefcd = t497;
    *(uint8_t*)0x7fff001fefcc = t498;
    *(uint8_t*)0x7fff001fefcb = t499;
    *(uint8_t*)0x7fff001fefca = t500;
    *(uint8_t*)0x7fff001fefc9 = t501;
    *(uint64_t*)0x7fff001fefc8 = v7499;

    // 0x18224e3c4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v7518;

    // 0x1822201ae: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1822201b3;

    // 0x1822201bb: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1822201c0;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v7719;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v7709;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v7675;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7731;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t530;
```
