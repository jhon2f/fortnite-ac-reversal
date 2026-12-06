# Devirtualized pseudocode — chain driver_1403c0738

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c0738` |
| seed | `0xb964236897b0da62` |
| insns_emulated | `4000` |
| expected_insns | `1878` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046eefce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1741 |
| raw mem_writes | 5676 |
| stmts after lifting | 3377 |
| constant-only writes before fold | 1808 |
| constant-only writes after fold  | 1808 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 1145 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x22000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046eefd0
```

## CSE common sub-expressions

```
    t1 = (v3214 - v3212)
    t2 = (v3349 - v2926)
    t3 = (v3351 - v2904)
    t4 = (v3370 - v2811)
    t5 = (v3378 + v3386)
    t6 = (v3388 + v3396)
    t7 = (v3630 - v3212)
    t8 = (v3643 - v3396)
    t9 = (v3396 + v3212)
   t10 = (v3889 - v3628)
   t11 = (v3923 + v3891)
   t12 = (v4019 - v3876)
   t13 = (v4609 - v4602)
   t14 = (v4619 + v4611)
   t15 = (v4602 + v4629)
   t16 = (v4639 + v4631)
   t17 = (v4641 + v4649)
   t18 = (v4672 - v3901)
   t19 = (v4682 + v4674)
   t20 = (v4713 + v4709)
   t21 = (v4729 + v4629)
   t22 = zext<?>(v4809)
   t23 = zext<?>(v5158)
   t24 = zext<?>(v5163)
   t25 = zext<?>(v5178)
   t26 = zext<?>(v5181)
   t27 = zext<?>(v5190)
   t28 = (v5156 >> 0x1b)
   t29 = zext<?>(v5216)
   t30 = zext<?>(v5219)
   t31 = concat(0x0, (((~(v5243) & ~(v5247)) == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((v5260 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v5445)
   t34 = zext<?>(v5448)
   t35 = zext<?>(v5453)
   t36 = (v5462 << 0x1b)
   t37 = (v5191 | v5464)
   t38 = (v5478 >> 0x36)
   t39 = zext<?>(v5494)
   t40 = concat(0x0, ((v5551 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5555)
   t42 = zext<?>(v5571)
   t43 = concat(0x0, (((~(v5588) & ~(v5592)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v5596)
   t45 = zext<?>(v5606)
   t46 = concat(0x0, ((v5634 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5638)
   t48 = zext<?>(v5646)
   t49 = (v5647 << 0x36)
   t50 = (v5471 & v5662)
   t51 = (v5664 | v5655)
   t52 = (v5678 - v5671)
   t53 = (v5696 - v5671)
   t54 = (v5690 + v5671)
   t55 = (v5698 - v5690)
   t56 = (v5740 - v5733)
   t57 = (v5750 + v5742)
   t58 = (v5733 + v3891)
   t59 = (v5768 + v5760)
   t60 = (v5770 + v5778)
   t61 = zext<?>(v5877)
   t62 = zext<?>(v5880)
   t63 = zext<?>(v5891)
   t64 = zext<?>(v5907)
   t65 = (v5929 << 0x1b)
   t66 = (v5892 | v5939)
   t67 = zext<?>(v5953)
   t68 = concat(extract<63:16>(v5597), ((extract<15:0>(v5596) + extract<15:0>(v5480)) + zext<?>(v5963)))
   t69 = zext<?>(v5991)
   t70 = (v5992 << 0x36)
   t71 = (v5946 & v6001)
   t72 = (v6003 | v5994)
   t73 = (v6017 - v6010)
   t74 = (v6033 - v6010)
   t75 = (v6010 + v6029)
   t76 = (v6035 - v6029)
   t77 = zext<?>(v6107)
   t78 = zext<?>(v6110)
   t79 = zext<?>(v6121)
   t80 = concat(0x0, ((v6138 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6146)
   t82 = zext<?>(v6149)
   t83 = (v6158 << 0x1b)
   t84 = (v6122 | v6160)
   t85 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6190)
   t87 = zext<?>(v6198)
   t88 = (v6199 << 0x36)
   t89 = (v6167 & v6001)
   t90 = (v6214 | v6207)
   t91 = (v6238 + v6221)
   t92 = (v6246 + v6089)
   t93 = (v6286 - v6221)
   t94 = (v6254 + v6298)
   t95 = (v6350 - v6221)
   t96 = (v6352 - v6298)
   t97 = (v7043 - v7036)
   t98 = (v7053 + v7045)
   t99 = (v6298 + v6221)
  t100 = (v7621 + v3576)
  t101 = (v7623 + v7036)
  t102 = (v7643 - v7645)
  t103 = (v7647 + v7639)
  t104 = (v7631 - v7815)
  t105 = (v7825 + v7829)
  t106 = (v7989 ^ v7985)
  t107 = (v7991 * v7985)
  t108 = (v8002 >> 0x3c)
  t109 = (v8011 >> 0x20)
  t110 = (v8013 >> (zext<64>(extract<7:0>(v8004)) & 0x3f))
  t111 = (v8020 ^ v7998)
  t112 = (v8027 * v7985)
  t113 = (v8040 ^ v8038)
  t114 = (v8042 * v8038)
  t115 = (v8053 >> 0x3c)
  t116 = (v8062 >> 0x20)
  t117 = (v8064 >> (zext<64>(extract<7:0>(v8055)) & 0x3f))
  t118 = (v8071 ^ v8049)
  t119 = (v8078 * v8038)
  t120 = (v8034 ^ v8085)
  t121 = (v8096 + v8089)
  t122 = (v8108 ^ v8106)
  t123 = (v8110 * v8106)
  t124 = (v8121 >> 0x3c)
  t125 = (v8130 >> 0x20)
  t126 = (v8132 >> (zext<64>(extract<7:0>(v8123)) & 0x3f))
  t127 = (v8139 ^ v8117)
  t128 = (v8146 * v8106)
  t129 = (v8153 ^ v8085)
  t130 = (v8166 ^ v8164)
  t131 = (v8168 * v8164)
  t132 = (v8179 >> 0x3c)
  t133 = (v8188 >> 0x20)
  t134 = (v8190 >> (zext<64>(extract<7:0>(v8181)) & 0x3f))
  t135 = (v8204 ^ v8157)
  t136 = (v8197 ^ v8175)
  t137 = (v8213 * v8164)
  t138 = (v8220 ^ v8085)
  t139 = (v8231 ^ v8224)
  t140 = (v8233 | v8206)
  t141 = concat(0x0, ((v8277 == 1) ? 0x1 : 0x0))
  t142 = (v8283 ^ v8281)
  t143 = (v8285 * v8281)
  t144 = (v8296 >> 0x3c)
  t145 = (v8305 >> 0x20)
  t146 = (v8307 >> (zext<64>(extract<7:0>(v8298)) & 0x3f))
  t147 = (v8314 ^ v8292)
  t148 = (v8321 * v8281)
  t149 = (v8328 ^ v8085)
  t150 = concat(0x0, ((v8354 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v8358)
  t152 = (v8368 ^ v8366)
  t153 = (v8370 * v8366)
  t154 = (v8381 >> 0x3c)
  t155 = (v8390 >> 0x20)
  t156 = (v8392 >> (zext<64>(extract<7:0>(v8383)) & 0x3f))
  t157 = (v8359 * v8098)
  t158 = (v8399 ^ v8377)
  t159 = (v8410 * v8366)
  t160 = (v8423 ^ v8421)
  t161 = (v8425 * v8421)
  t162 = (v8436 >> 0x3c)
  t163 = (v8445 >> 0x20)
  t164 = (v8447 >> (zext<64>(extract<7:0>(v8438)) & 0x3f))
  t165 = (v8454 ^ v8432)
  t166 = (v8461 * v8421)
  t167 = (v8468 ^ v8417)
  t168 = (v8479 ^ v8472)
  t169 = (v8503 ^ v8501)
  t170 = (v8505 * v8501)
  t171 = (v8516 >> 0x3c)
  t172 = (v8525 >> 0x20)
  t173 = (v8527 >> (zext<64>(extract<7:0>(v8518)) & 0x3f))
  t174 = (v8534 ^ v8512)
  t175 = (v8541 * v8501)
  t176 = (v8548 ^ v8417)
  t177 = (v8561 ^ v8559)
  t178 = (v8563 * v8559)
  t179 = (v8574 >> 0x3c)
  t180 = (v8583 >> 0x20)
  t181 = (v8585 >> (zext<64>(extract<7:0>(v8576)) & 0x3f))
  t182 = (v8599 ^ v8552)
  t183 = (v8592 ^ v8570)
  t184 = (v8621 * v8559)
  t185 = (v8628 ^ v8417)
  t186 = (v8639 ^ v8632)
  t187 = (v8674 - v8406)
  t188 = (v8701 | v8488)
  t189 = (v8703 | v8648)
  t190 = concat(0x0, ((v8715 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8721)
  t192 = (v8744 ^ v8742)
  t193 = (v8746 * v8742)
  t194 = (v8757 >> 0x3c)
  t195 = (v8766 >> 0x20)
  t196 = (v8768 >> (zext<64>(extract<7:0>(v8759)) & 0x3f))
  t197 = (v8775 ^ v8753)
  t198 = (v8782 * v8742)
  t199 = (v8789 ^ v8417)
  t200 = (v8697 + v8406)
  t201 = (v8819 - v8811)
  t202 = (v8829 + v8821)
  t203 = (v8831 * v8729)
  t204 = (v8839 + v8811)
  t205 = -(v9153)
  t206 = (v9163 - v8885)
  t207 = (v9318 + v9308)
  t208 = (v9396 + v9346)
  t209 = (v9741 + v9734)
  t210 = (v9765 + v9757)
  t211 = (v8885 + v3485)
  t212 = (v9799 + v9852)
  t213 = (v9946 - v9893)
  t214 = (v9964 - v9954)
  t215 = (v9974 * v9976)
  t216 = (v9954 + v9978)
  t217 = (v9956 - v9978)
  t218 = (v9966 - v9978)
  t219 = (v10084 & v10080)
  t220 = (v10086 + v10086)
  t221 = (v10080 + v10082)
  t222 = (v10101 - v10093)
  t223 = (v10103 & v10113)
  t224 = (v10122 >> 0x23)
  t225 = (v10131 >> 0x22)
  t226 = zext<?>(v10140)
  t227 = (v10105 & v10113)
  t228 = concat(0x0, (((~(v10164) & ~(v10168)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v10172)
  t230 = zext<?>(v10188)
  t231 = zext<?>(v10197)
  t232 = zext<?>(v10206)
  t233 = (v10207 << 0x23)
  t234 = (v10215 | v10148)
  t235 = (v10229 | v9891)
  t236 = (v10238 - v10222)
  t237 = (v10231 * v10240)
  t238 = -(v10222)
  t239 = (v10254 - v10248)
  t240 = (v10240 - v10248)
  t241 = (v10248 + v10222)
  t242 = zext<?>(v10329)
  t243 = zext<?>(v10332)
  t244 = zext<?>(v10340)
  t245 = zext<?>(v10351)
  t246 = zext<?>(v10356)
  t247 = zext<?>(v10364)
  t248 = zext<?>(v10373)
  t249 = zext<?>(v10376)
  t250 = zext<?>(v10385)
  t251 = (v10395 >> 0x1b)
  t252 = (v10404 >> 0x1a)
  t253 = zext<?>(v10413)
  t254 = concat(0x0, ((v10430 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((~(v10447) & ~(v10451)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v10455)
  t257 = zext<?>(v10466)
  t258 = zext<?>(v10471)
  t259 = zext<?>(v10480)
  t260 = (v10481 << 0x1b)
  t261 = (v10386 | v10491)
  t262 = zext<?>(v10505)
  t263 = zext<?>(v10513)
  t264 = (v10521 >> 0x36)
  t265 = (v10530 >> 0x35)
  t266 = zext<?>(v10539)
  t267 = concat(0x0, ((v10556 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, ((v10576 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v10580)
  t270 = zext<?>(v10588)
  t271 = concat(0x0, (((~(v10605) & ~(v10609)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v10613)
  t273 = zext<?>(v10622)
  t274 = concat(0x0, ((v10643 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v10647)
  t276 = zext<?>(v10655)
  t277 = zext<?>(v10663)
  t278 = zext<?>(v10672)
  t279 = zext<?>(v10681)
  t280 = zext<?>(v10690)
  t281 = (v10691 << 0x36)
  t282 = (v10498 & v10706)
  t283 = (v10708 | v10699)
  t284 = (v10082 - v10222)
  t285 = (v10736 | v10743)
  t286 = (v10722 * v10763)
  t287 = (v10770 + v10222)
  t288 = (v10793 | v8481)
  t289 = (v10851 - v10715)
  t290 = (v10861 + v10715)
  t291 = (v10795 | v8601)
  t292 = concat(0x0, ((v10889 == 0) ? 0x1 : 0x0))
  t293 = zext<?>(v10957)
  t294 = zext<?>(v10960)
  t295 = (v10975 * v10968)
  t296 = (v10981 + v10977)
  t297 = (v11058 * v10763)
  t298 = (v11156 * v10743)
  t299 = (v11102 - v11158)
  t300 = (v11162 - v11120)
  t301 = (v11178 + v11170)
  t302 = (v11148 - v11158)
  t303 = (v11158 + v11132)
  t304 = (v11264 + v11256)
  t305 = (v10983 * v11293)
  t306 = (v11310 - v11293)
  t307 = (v11312 - v9899)
  t308 = (v11328 + v11320)
  t309 = (v11338 + v9927)
  t310 = zext<?>(v11532)
  t311 = zext<?>(v11567)
  t312 = zext<?>(v11590)
  t313 = zext<?>(v11598)
  t314 = zext<?>(v11606)
  t315 = concat(0x0, (((~(v11625) & ~(v11629)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v11719)
  t317 = zext<?>(v11728)
  t318 = zext<?>(v11739)
  t319 = concat(0x0, (((~(v11756) & ~(v11760)) == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v11764)
  t321 = zext<?>(v11785)
  t322 = (v11786 << 0x1b)
  t323 = (v11607 | v11806)
  t324 = zext<?>(v11822)
  t325 = concat(0x0, (((~(v11846) & ~(v11850)) == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v11854)
  t327 = concat(0x0, ((v11875 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v11879)
  t329 = zext<?>(v11887)
  t330 = zext<?>(v11903)
  t331 = concat(0x0, ((v11923 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v11927)
  t333 = concat(0x0, (((~(v11944) & ~(v11948)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v11952)
  t335 = concat(extract<63:16>(v11960), ((extract<15:0>(v5480) + extract<15:0>(v11887)) + zext<?>(v11970)))
  t336 = zext<?>(v12101)
  t337 = (v11813 & v12110)
  t338 = (v12102 << 0x36)
  t339 = (v12112 | v12119)
  t340 = (v12133 - v12126)
  t341 = (v12145 + v12126)
  t342 = (v12246 - v12238)
  t343 = (v12256 * v12258)
  t344 = (v10715 - v12238)
  t345 = (v12238 + v12260)
  t346 = (v12264 - v12260)
  t347 = (v12248 - v12260)
  t348 = (v12382 - v12380)
  t349 = (v12392 + v12384)
  t350 = (v12380 + v12343)
  t351 = (v12412 + v12410)
  t352 = (v12469 * v12258)
  t353 = (v12463 - v12471)
  t354 = (v12483 + v12475)
  t355 = (v12467 + v12497)
  t356 = (v12525 + v12517)
  t357 = (v12527 + 0x761b1)
  t358 = (v12559 + v12471)
  t359 = (v12607 + v12599)
  t360 = (v12609 + v11978)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2056)
  t390 = extract<55:48>(v2056)
  t391 = extract<47:40>(v2056)
  t392 = extract<39:32>(v2056)
  t393 = extract<31:24>(v2056)
  t394 = extract<23:16>(v2056)
  t395 = extract<15:8>(v2056)
  t396 = extract<63:56>(v2051)
  t397 = extract<55:48>(v2051)
  t398 = extract<47:40>(v2051)
  t399 = extract<39:32>(v2051)
  t400 = extract<31:24>(v2051)
  t401 = extract<23:16>(v2051)
  t402 = extract<15:8>(v2051)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2055)
  t411 = extract<55:48>(v2055)
  t412 = extract<47:40>(v2055)
  t413 = extract<39:32>(v2055)
  t414 = extract<31:24>(v2055)
  t415 = extract<23:16>(v2055)
  t416 = extract<15:8>(v2055)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2403)
  t425 = extract<55:48>(v2403)
  t426 = extract<47:40>(v2403)
  t427 = extract<39:32>(v2403)
  t428 = extract<31:24>(v2403)
  t429 = extract<23:16>(v2403)
  t430 = extract<15:8>(v2403)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2049)
  t439 = extract<55:48>(v2049)
  t440 = extract<47:40>(v2049)
  t441 = extract<39:32>(v2049)
  t442 = extract<31:24>(v2049)
  t443 = extract<23:16>(v2049)
  t444 = extract<15:8>(v2049)
  t445 = extract<63:56>(v3498)
  t446 = extract<55:48>(v3498)
  t447 = extract<47:40>(v3498)
  t448 = extract<39:32>(v3498)
  t449 = extract<31:24>(v3498)
  t450 = extract<23:16>(v3498)
  t451 = extract<15:8>(v3498)
  t452 = extract<63:56>(v3511)
  t453 = extract<55:48>(v3511)
  t454 = extract<47:40>(v3511)
  t455 = extract<39:32>(v3511)
  t456 = extract<31:24>(v3511)
  t457 = extract<23:16>(v3511)
  t458 = extract<15:8>(v3511)
  t459 = extract<63:56>(v3524)
  t460 = extract<55:48>(v3524)
  t461 = extract<47:40>(v3524)
  t462 = extract<39:32>(v3524)
  t463 = extract<31:24>(v3524)
  t464 = extract<23:16>(v3524)
  t465 = extract<15:8>(v3524)
  t466 = extract<63:56>(v3550)
  t467 = extract<55:48>(v3550)
  t468 = extract<47:40>(v3550)
  t469 = extract<39:32>(v3550)
  t470 = extract<31:24>(v3550)
  t471 = extract<23:16>(v3550)
  t472 = extract<15:8>(v3550)
  t473 = extract<63:56>(v3563)
  t474 = extract<55:48>(v3563)
  t475 = extract<47:40>(v3563)
  t476 = extract<39:32>(v3563)
  t477 = extract<31:24>(v3563)
  t478 = extract<23:16>(v3563)
  t479 = extract<15:8>(v3563)
  t480 = extract<63:56>(v3578)
  t481 = extract<55:48>(v3578)
  t482 = extract<47:40>(v3578)
  t483 = extract<39:32>(v3578)
  t484 = extract<31:24>(v3578)
  t485 = extract<23:16>(v3578)
  t486 = extract<15:8>(v3578)
  t487 = extract<63:56>(v3591)
  t488 = extract<55:48>(v3591)
  t489 = extract<47:40>(v3591)
  t490 = extract<39:32>(v3591)
  t491 = extract<31:24>(v3591)
  t492 = extract<23:16>(v3591)
  t493 = extract<15:8>(v3591)
  t494 = extract<63:56>(v3212)
  t495 = extract<55:48>(v3212)
  t496 = extract<47:40>(v3212)
  t497 = extract<39:32>(v3212)
  t498 = extract<31:24>(v3212)
  t499 = extract<23:16>(v3212)
  t500 = extract<15:8>(v3212)
  t501 = extract<63:56>(v3576)
  t502 = extract<55:48>(v3576)
  t503 = extract<47:40>(v3576)
  t504 = extract<39:32>(v3576)
  t505 = extract<31:24>(v3576)
  t506 = extract<23:16>(v3576)
  t507 = extract<15:8>(v3576)
  t508 = extract<63:56>(v3891)
  t509 = extract<55:48>(v3891)
  t510 = extract<47:40>(v3891)
  t511 = extract<39:32>(v3891)
  t512 = extract<31:24>(v3891)
  t513 = extract<23:16>(v3891)
  t514 = extract<15:8>(v3891)
  t515 = extract<63:56>(v4029)
  t516 = extract<55:48>(v4029)
  t517 = extract<47:40>(v4029)
  t518 = extract<39:32>(v4029)
  t519 = extract<31:24>(v4029)
  t520 = extract<23:16>(v4029)
  t521 = extract<15:8>(v4029)
  t522 = (extract<31:0>(v4805) & 0x7ffffff)
  t523 = extract<31:24>(v4809)
  t524 = extract<23:16>(v4809)
  t525 = extract<15:8>(v4809)
  t526 = extract<7:0>(v4809)
  t527 = extract<31:0>(v5156)
  t528 = (v5158 & 0x7ffffff)
  t529 = extract<31:24>(v5163)
  t530 = extract<23:16>(v5163)
  t531 = extract<15:8>(v5163)
  t532 = (v5178 + 0xa)
  t533 = (v5181 & 0x7ffffff)
  t534 = extract<63:56>(v5198)
  t535 = extract<55:48>(v5198)
  t536 = extract<47:40>(v5198)
  t537 = extract<39:32>(v5198)
  t538 = extract<31:24>(v5198)
  t539 = extract<23:16>(v5198)
  t540 = extract<15:8>(v5198)
  t541 = extract<31:0>(v5198)
  t542 = (v5216 & 0x7ffffff)
  t543 = extract<31:24>(v5219)
  t544 = extract<23:16>(v5219)
  t545 = extract<15:8>(v5219)
  t546 = extract<7:0>(v5219)
  t547 = -(v5163)
  t548 = (v5190 - 0xa)
  t549 = extract<31:0>((v5249 + v5443))
  t550 = extract<31:0>(v5266)
  t551 = (v5448 + v5445)
  t552 = extract<31:0>(v5480)
  t553 = extract<31:24>(v5480)
  t554 = extract<23:16>(v5480)
  t555 = extract<15:8>(v5480)
  t556 = extract<63:56>(v5446)
  t557 = extract<55:48>(v5446)
  t558 = extract<47:40>(v5446)
  t559 = extract<39:32>(v5446)
  t560 = extract<31:24>((v5249 + v5443))
  t561 = extract<23:16>((v5249 + v5443))
  t562 = extract<15:8>((v5249 + v5443))
  t563 = (v5445 & 0x7ffffff)
  t564 = (extract<31:0>(v5553) & extract<31:0>(v5249))
  t565 = -(v5571)
  t566 = (extract<31:0>(v5594) | v5555)
  t567 = (v5596 + v5494)
  t568 = extract<31:24>(v5606)
  t569 = extract<23:16>(v5606)
  t570 = extract<15:8>(v5606)
  t571 = (v5453 & 0x7ffffff)
  t572 = (extract<31:0>(v5636) & extract<31:0>(v5266))
  t573 = (v5638 + v5606)
  t574 = extract<31:0>(v5875)
  t575 = (v5877 + 0x8)
  t576 = (v5880 & 0x7ffffff)
  t577 = (v5891 - v5163)
  t578 = ((extract<31:0>(v5249) + extract<31:0>(v5198)) + zext<?>(v5901))
  t579 = (v5907 & 0x7ffffff)
  t580 = (v5953 - v5571)
  t581 = ((extract<15:0>(v5596) + extract<15:0>(v5480)) + zext<?>(v5963))
  t582 = zext<?>(v5990)
  t583 = (v6107 + 0x10)
  t584 = (v6110 & 0x7ffffff)
  t585 = (v6121 - 0x10)
  t586 = extract<31:0>(v6144)
  t587 = (v6146 + extract<31:0>((v5249 + v5443)))
  t588 = (v6149 & 0x7ffffff)
  t589 = (extract<31:0>(v6188) & extract<31:0>(v6144))
  t590 = (v6190 + v5606)
  t591 = (v8332 - v8339)
  t592 = (extract<31:0>(v8356) & extract<31:0>(v8279))
  t593 = extract<63:56>(v8481)
  t594 = extract<55:48>(v8481)
  t595 = extract<47:40>(v8481)
  t596 = extract<39:32>(v8481)
  t597 = extract<31:24>(v8481)
  t598 = extract<23:16>(v8481)
  t599 = extract<15:8>(v8481)
  t600 = extract<63:56>(v8601)
  t601 = extract<55:48>(v8601)
  t602 = extract<47:40>(v8601)
  t603 = extract<39:32>(v8601)
  t604 = extract<31:24>(v8601)
  t605 = extract<23:16>(v8601)
  t606 = extract<15:8>(v8601)
  t607 = extract<63:56>(v8641)
  t608 = extract<55:48>(v8641)
  t609 = extract<47:40>(v8641)
  t610 = extract<39:32>(v8641)
  t611 = extract<31:24>(v8641)
  t612 = extract<23:16>(v8641)
  t613 = extract<15:8>(v8641)
  t614 = (extract<31:0>(v8719) & 0x1)
  t615 = extract<63:56>(v8722)
  t616 = extract<55:48>(v8722)
  t617 = extract<47:40>(v8722)
  t618 = extract<39:32>(v8722)
  t619 = extract<31:24>(v8721)
  t620 = extract<23:16>(v8721)
  t621 = extract<15:8>(v8721)
  t622 = extract<63:56>(v8793)
  t623 = extract<55:48>(v8793)
  t624 = extract<47:40>(v8793)
  t625 = extract<39:32>(v8793)
  t626 = extract<31:24>(v8793)
  t627 = extract<23:16>(v8793)
  t628 = extract<15:8>(v8793)
  t629 = extract<63:56>(v9862)
  t630 = extract<55:48>(v9862)
  t631 = extract<47:40>(v9862)
  t632 = extract<39:32>(v9862)
  t633 = extract<31:24>(v9862)
  t634 = extract<23:16>(v9862)
  t635 = extract<15:8>(v9862)
  t636 = extract<63:56>(v10061)
  t637 = extract<55:48>(v10061)
  t638 = extract<47:40>(v10061)
  t639 = extract<39:32>(v10061)
  t640 = extract<31:24>(v10061)
  t641 = extract<23:16>(v10061)
  t642 = extract<15:8>(v10061)
  t643 = (extract<31:0>(v10133) & 0x17a6fd60)
  t644 = (v10148 - v10115)
  t645 = (extract<31:0>(v10170) | v10140)
  t646 = (v10115 - v10080)
  t647 = (extract<31:0>(v10124) + zext<?>(v10182))
  t648 = (v10188 - v10172)
  t649 = (v10197 + 0x1bd37eb0)
  t650 = extract<63:56>(v10310)
  t651 = extract<55:48>(v10310)
  t652 = extract<47:40>(v10310)
  t653 = extract<39:32>(v10310)
  t654 = extract<31:24>(v10310)
  t655 = extract<23:16>(v10310)
  t656 = extract<15:8>(v10310)
  t657 = extract<31:0>(v10082)
  t658 = (v10329 & 0x16f9c2b)
  t659 = (v10332 + v10332)
  t660 = extract<31:0>((v10349 + v10082))
  t661 = (v10351 & 0x7ffffff)
  t662 = -(v10340)
  t663 = extract<31:0>((v10365 + v10082))
  t664 = (v10373 + 0x56f9c2b)
  t665 = (v10376 & 0x7ffffff)
  t666 = (extract<31:0>(v10406) & 0x3e1dc93)
  t667 = (v10356 - 0x56f9c2b)
  t668 = (v10385 - v10356)
  t669 = (extract<31:0>(v10397) + extract<31:0>(v10436))
  t670 = extract<31:0>((v10456 + v10464))
  t671 = (v10466 - v10413)
  t672 = (v10471 - extract<31:0>(v10453))
  t673 = (v10466 & 0x7ffffff)
  t674 = (v10480 & 0x7ffffff)
  t675 = (extract<31:0>(v10532) & 0x33f)
  t676 = (v10505 - 0x5f0ee49)
  t677 = (v10455 & 0x7ffffff)
  t678 = (extract<31:0>(v10578) & extract<31:0>(v10436))
  t679 = (v10580 | extract<31:0>(v10562))
  t680 = (v10513 - v10505)
  t681 = (v10413 + extract<31:0>(v10453))
  t682 = -(v10613)
  t683 = (v10622 & 0x7ffffff)
  t684 = (extract<31:0>(v10645) & extract<31:0>(v10453))
  t685 = (v10647 | extract<31:0>(v10611))
  t686 = (v10655 + v10539)
  t687 = (v10588 + extract<31:0>(v10523))
  t688 = (v10672 - v10663)
  t689 = (v10681 + 0x39f)
  t690 = extract<63:56>(v10774)
  t691 = extract<55:48>(v10774)
  t692 = extract<47:40>(v10774)
  t693 = extract<39:32>(v10774)
  t694 = extract<31:24>(v10774)
  t695 = extract<23:16>(v10774)
  t696 = extract<15:8>(v10774)
  t697 = extract<63:56>(v10865)
  t698 = extract<55:48>(v10865)
  t699 = extract<47:40>(v10865)
  t700 = extract<39:32>(v10865)
  t701 = extract<31:24>(v10865)
  t702 = extract<23:16>(v10865)
  t703 = extract<15:8>(v10865)
  t704 = ((v10889 == 0) ? 0x1 : 0x0)
  t705 = zext<?>(v10956)
  t706 = (0x1 & v10957)
  t707 = extract<63:56>(v11070)
  t708 = extract<55:48>(v11070)
  t709 = extract<47:40>(v11070)
  t710 = extract<39:32>(v11070)
  t711 = extract<31:24>(v11070)
  t712 = extract<23:16>(v11070)
  t713 = extract<15:8>(v11070)
  t714 = extract<63:56>(v11274)
  t715 = extract<55:48>(v11274)
  t716 = extract<47:40>(v11274)
  t717 = extract<39:32>(v11274)
  t718 = extract<31:24>(v11274)
  t719 = extract<23:16>(v11274)
  t720 = extract<15:8>(v11274)
  t721 = extract<63:56>(v11295)
  t722 = extract<55:48>(v11295)
  t723 = extract<47:40>(v11295)
  t724 = extract<39:32>(v11295)
  t725 = extract<31:24>(v11295)
  t726 = extract<23:16>(v11295)
  t727 = extract<15:8>(v11295)
  t728 = (0x7 + extract<31:0>(v3212))
  t729 = (v11532 + 0x18)
  t730 = (v11532 & 0x7ffffff)
  t731 = (v11567 & 0x7ffffff)
  t732 = (v4809 - v11590)
  t733 = extract<31:0>(v11717)
  t734 = (v11719 + extract<31:0>(v11631))
  t735 = (v11728 & 0x7ffffff)
  t736 = -(v11598)
  t737 = (v11728 + extract<31:0>(v11762))
  t738 = (v11606 - v11598)
  t739 = (v11764 + zext<?>(v11775))
  t740 = (v11785 & 0x7ffffff)
  t741 = (v5219 - v11739)
  t742 = extract<31:0>(v11631)
  t743 = (v11854 & 0x7ffffff)
  t744 = (extract<31:0>(v11877) & extract<31:0>(v11631))
  t745 = (v11879 | extract<31:0>(v11852))
  t746 = (v11764 & 0x7ffffff)
  t747 = (extract<31:0>(v11925) & extract<31:0>(v11762))
  t748 = -(v11903)
  t749 = (extract<31:0>(v11950) | v11927)
  t750 = (v11822 - v11903)
  t751 = extract<63:56>(v11978)
  t752 = extract<55:48>(v11978)
  t753 = extract<47:40>(v11978)
  t754 = extract<39:32>(v11978)
  t755 = extract<31:24>(v11978)
  t756 = extract<23:16>(v11978)
  t757 = extract<15:8>(v11978)
  t758 = extract<63:56>(v11991)
  t759 = extract<55:48>(v11991)
  t760 = extract<47:40>(v11991)
  t761 = extract<39:32>(v11991)
  t762 = extract<31:24>(v11991)
  t763 = extract<23:16>(v11991)
  t764 = extract<15:8>(v11991)
  t765 = extract<63:56>(v12004)
  t766 = extract<55:48>(v12004)
  t767 = extract<47:40>(v12004)
  t768 = extract<39:32>(v12004)
  t769 = extract<31:24>(v12004)
  t770 = extract<23:16>(v12004)
  t771 = extract<15:8>(v12004)
  t772 = extract<63:56>(v12017)
  t773 = extract<55:48>(v12017)
  t774 = extract<47:40>(v12017)
  t775 = extract<39:32>(v12017)
  t776 = extract<31:24>(v12017)
  t777 = extract<23:16>(v12017)
  t778 = extract<15:8>(v12017)
  t779 = extract<63:56>(v12030)
  t780 = extract<55:48>(v12030)
  t781 = extract<47:40>(v12030)
  t782 = extract<39:32>(v12030)
  t783 = extract<31:24>(v12030)
  t784 = extract<23:16>(v12030)
  t785 = extract<15:8>(v12030)
  t786 = extract<63:56>(v12043)
  t787 = extract<55:48>(v12043)
  t788 = extract<47:40>(v12043)
  t789 = extract<39:32>(v12043)
  t790 = extract<31:24>(v12043)
  t791 = extract<23:16>(v12043)
  t792 = extract<15:8>(v12043)
  t793 = extract<63:56>(v12056)
  t794 = extract<55:48>(v12056)
  t795 = extract<47:40>(v12056)
  t796 = extract<39:32>(v12056)
  t797 = extract<31:24>(v12056)
  t798 = extract<23:16>(v12056)
  t799 = extract<15:8>(v12056)
  t800 = extract<63:56>(v12069)
  t801 = extract<55:48>(v12069)
  t802 = extract<47:40>(v12069)
  t803 = extract<39:32>(v12069)
  t804 = extract<31:24>(v12069)
  t805 = extract<23:16>(v12069)
  t806 = extract<15:8>(v12069)
  t807 = extract<63:56>(v11342)
  t808 = extract<55:48>(v11342)
  t809 = extract<47:40>(v11342)
  t810 = extract<39:32>(v11342)
  t811 = extract<31:24>(v11342)
  t812 = extract<23:16>(v11342)
  t813 = extract<15:8>(v11342)
  t814 = (extract<31:0>(v12093) + v11952)
  t815 = extract<63:56>(v12149)
  t816 = extract<55:48>(v12149)
  t817 = extract<47:40>(v12149)
  t818 = extract<39:32>(v12149)
  t819 = extract<31:24>(v12149)
  t820 = extract<23:16>(v12149)
  t821 = extract<15:8>(v12149)
  t822 = extract<63:56>(v12184)
  t823 = extract<55:48>(v12184)
  t824 = extract<47:40>(v12184)
  t825 = extract<39:32>(v12184)
  t826 = extract<31:24>(v12184)
  t827 = extract<23:16>(v12184)
  t828 = extract<15:8>(v12184)
  t829 = extract<63:56>(v12322)
  t830 = extract<55:48>(v12322)
  t831 = extract<47:40>(v12322)
  t832 = extract<39:32>(v12322)
  t833 = extract<31:24>(v12322)
  t834 = extract<23:16>(v12322)
  t835 = extract<15:8>(v12322)
  t836 = extract<63:56>(v12428)
  t837 = extract<55:48>(v12428)
  t838 = extract<47:40>(v12428)
  t839 = extract<39:32>(v12428)
  t840 = extract<31:24>(v12428)
  t841 = extract<23:16>(v12428)
  t842 = extract<15:8>(v12428)
  t843 = extract<7:0>(v12683)
  t844 = (0x2 * extract<7:0>(v12683))
  t845 = (0x3 * extract<7:0>(v12683))
  t846 = (0x4 * extract<7:0>(v12683))
  t847 = (0x5 * extract<7:0>(v12683))
  t848 = (0x6 * extract<7:0>(v12683))
  t849 = (0x7 * extract<7:0>(v12683))
  t850 = (0x8 * extract<7:0>(v12683))
  t851 = (0x9 * extract<7:0>(v12683))
  t852 = (0xa * extract<7:0>(v12683))
  t853 = (0xb * extract<7:0>(v12683))
  t854 = (0xc * extract<7:0>(v12683))
  t855 = (0xd * extract<7:0>(v12683))
  t856 = (0xe * extract<7:0>(v12683))
  t857 = (0xf * extract<7:0>(v12683))
  t858 = (0x10 * extract<7:0>(v12683))
  t859 = (0x11 * extract<7:0>(v12683))
  t860 = (0x12 * extract<7:0>(v12683))
  t861 = (0x13 * extract<7:0>(v12683))
  t862 = (0x14 * extract<7:0>(v12683))
  t863 = (0x15 * extract<7:0>(v12683))
  t864 = (0x16 * extract<7:0>(v12683))
  t865 = (0x17 * extract<7:0>(v12683))
  t866 = (0x18 * extract<7:0>(v12683))
  t867 = (0x19 * extract<7:0>(v12683))
  t868 = (0x1a * extract<7:0>(v12683))
  t869 = (0x1b * extract<7:0>(v12683))
  t870 = (0x1c * extract<7:0>(v12683))
  t871 = (0x1d * extract<7:0>(v12683))
  t872 = (0x1e * extract<7:0>(v12683))
  t873 = (0x1f * extract<7:0>(v12683))
  t874 = (0x20 * extract<7:0>(v12683))
  t875 = (0x21 * extract<7:0>(v12683))
  t876 = (0x22 * extract<7:0>(v12683))
  t877 = (0x23 * extract<7:0>(v12683))
  t878 = (0x24 * extract<7:0>(v12683))
  t879 = (0x25 * extract<7:0>(v12683))
  t880 = (0x26 * extract<7:0>(v12683))
  t881 = (0x27 * extract<7:0>(v12683))
  t882 = (0x28 * extract<7:0>(v12683))
  t883 = (0x29 * extract<7:0>(v12683))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a0a0a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c0311e: mov rbp, rsp
    rbp = v2770;

    // 0x141c03128: mov r13, r12
    r13 = v2673;

    // 0x141c03132: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c0313a: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141c03177: mov rsi, rcx
    rsi = v2805;

    // 0x141c0318f: mov r14, rcx
    r14 = v2805;

    // 0x141c031a2: mov r15, rsi
    r15 = v2916;

    // 0x141c031a5: imul r15, rdi
    r15 = v2924;

    // 0x141c031dc: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141c031ee: mov r10, rdi
    r10 = v3001;

    // 0x141c031f1: xor r10, r9
    r10 = v3003;

    // 0x141c031f8: mov rcx, r10
    rcx = v3014;

    // 0x141c031ff: mov r8, r10
    r8 = v3014;

    // 0x141c03213: mov rax, rdi
    rax = v3001;

    // 0x141c03216: xor rax, r11
    rax = v3043;

    // 0x141c0321d: mov rcx, rax
    rcx = v3054;

    // 0x141c03224: mov rbx, rax
    rbx = v3054;

    // 0x141c03256: mov r10, rdi
    r10 = v3001;

    // 0x141c03260: xor r10, r8
    r10 = v3121;

    // 0x141c03267: mov rcx, r10
    rcx = v3143;

    // 0x141c0326e: mov r11, r10
    r11 = v3143;

    // 0x141c03282: mov rax, rbx
    rax = v3101;

    // 0x141c03299: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x141c032a2: sub r8, r12
    r8 = t1;

    // 0x141c032a7: or rcx, r9
    rcx = v3114;

    // 0x141c032be: xor rdi, r9
    rdi = v3251;

    // 0x141c032c5: mov rcx, rdi
    rcx = v3260;

    // 0x141c032cc: mov r11, rdi
    r11 = v3260;

    // 0x141c03302: mov rcx, r12
    rcx = v3212;

    // 0x141c03305: sub rcx, r15
    rcx = t2;

    // 0x141c0330f: sub rcx, r14
    rcx = t3;

    // 0x141c03312: sub rcx, rdx
    rcx = t4;

    // 0x141c0331f: add rcx, rdi
    rcx = t5;

    // 0x141c03322: imul r8, rax
    r8 = v3216;

    // 0x141c03326: add rcx, r8
    rcx = t6;

    // 0x141c0333b: mov r9, qword ptr [rbp - 0x68]
    r9 = v2807;

    // 0x141c0334f: sub rsi, rcx
    rsi = v3433;

    // 0x141c03352: add rdx, rcx
    rdx = v3449;

    // 0x141c03359: add rdx, rsi
    rdx = v3465;

    // 0x141c0335c: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141c03367: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x141c03372: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x141c0337d: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141c0338b: mov r10, qword ptr [r13 + 0xa8]
    r10 = v2315;

    // 0x141c03399: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x141c033a7: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x141c033b5: mov r15, qword ptr [r13 + 0x150]
    r15 = v2403;

    // 0x141c033bc: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x141c033ca: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x141c033e6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2958;

    // 0x141c033ed: or rcx, r11
    rcx = v3608;

    // 0x141c033fb: mov rax, r13
    rax = v3628;

    // 0x141c03402: sub rax, r12
    rax = t7;

    // 0x141c03405: sub rax, r8
    rax = t8;

    // 0x141c03408: add r8, r12
    r8 = t9;

    // 0x141c0340b: imul rax, rcx
    rax = v3651;

    // 0x141c0341d: mov rsi, rdi
    rsi = v3606;

    // 0x141c03420: mov r14, rdi
    r14 = v3606;

    // 0x141c0343a: or rcx, rsi
    rcx = v3684;

    // 0x141c0343f: mov rsi, r14
    rsi = v3693;

    // 0x141c03460: or rcx, rdx
    rcx = v3797;

    // 0x141c03471: mov rsi, r9
    rsi = v3421;

    // 0x141c03477: mov rcx, r10
    rcx = v3537;

    // 0x141c0347a: mov r12, r13
    r12 = v3628;

    // 0x141c03483: mov r8, rcx
    r8 = v3837;

    // 0x141c03497: mov r10, r15
    r10 = v3576;

    // 0x141c034a1: mov rdx, r15
    rdx = v3576;

    // 0x141c034a4: sub rdx, r13
    rdx = t10;

    // 0x141c034b4: mov r9, rdx
    r9 = v3891;

    // 0x141c034c8: add r14, rdx
    r14 = t11;

    // 0x141c034e8: mov rdx, r11
    rdx = v3431;

    // 0x141c0350a: mov r9, r14
    r9 = v3931;

    // 0x141c03519: sub r15, r10
    r15 = t12;

    // 0x141c0351c: mov r13, r15
    r13 = v4021;

    // 0x141c0355c: mov rbx, r12
    rbx = v3835;

    // 0x141c0356a: mov rax, rsi
    rax = v4156;

    // 0x141c03571: or r8, rax
    r8 = v4166;

    // 0x141c03595: or r8, rax
    r8 = v4215;

    // 0x141c035a2: mov rsi, r8
    rsi = v4231;

    // 0x141c035a5: xor rsi, rdx
    rsi = v4238;

    // 0x141c035ac: mov rcx, rsi
    rcx = v4249;

    // 0x141c035b3: mov rax, rsi
    rax = v4249;

    // 0x141c035ce: mov r9, r8
    r9 = v4231;

    // 0x141c035d1: xor r9, rsi
    r9 = v4289;

    // 0x141c035d8: mov rcx, r9
    rcx = v4300;

    // 0x141c035df: mov rdx, r9
    rdx = v4300;

    // 0x141c035fd: mov r9, r8
    r9 = v4231;

    // 0x141c03600: xor r9, rsi
    r9 = v4347;

    // 0x141c03607: mov rcx, r9
    rcx = v4358;

    // 0x141c0360e: mov r10, r9
    r10 = v4358;

    // 0x141c0363e: or rsi, rcx
    rsi = v4389;

    // 0x141c0364e: xor r8, rsi
    r8 = v4439;

    // 0x141c03655: mov rcx, r8
    rcx = v4448;

    // 0x141c0365c: mov r9, r8
    r9 = v4448;

    // 0x141c03687: mov rsi, rax
    rsi = v4509;

    // 0x141c03694: mov r8, qword ptr [rbp - 0x68]
    r8 = v2807;

    // 0x141c036ce: imul rdx, rsi
    rdx = v4560;

    // 0x141c036d5: mov r9, rcx
    r9 = v4590;

    // 0x141c036e5: mov rcx, r13
    rcx = v4029;

    // 0x141c036e8: sub rcx, rax
    rcx = t13;

    // 0x141c036f5: add rdx, rcx
    rdx = t14;

    // 0x141c036f8: mov r8, qword ptr [rbp - 0x30]
    r8 = v3891;

    // 0x141c036fc: add rax, r8
    rax = t15;

    // 0x141c03709: add r15, rax
    r15 = t16;

    // 0x141c0370c: imul rdx, qword ptr [rbp - 0x20]
    rdx = v4621;

    // 0x141c03711: add r15, rdx
    r15 = t17;

    // 0x141c0371b: mov rax, r13
    rax = v4029;

    // 0x141c0371e: sub rax, rdi
    rax = t18;

    // 0x141c0372b: add rcx, rax
    rcx = t19;

    // 0x141c03733: mov r12, rsi
    r12 = v4516;

    // 0x141c0373a: imul rcx, rsi
    rcx = v4684;

    // 0x141c0373e: sub r14, r15
    r14 = v3931;

    // 0x141c03741: add r14, rcx
    r14 = t20;

    // 0x141c03744: imul r12, r13
    r12 = v4029;

    // 0x141c03748: add r12, r8
    r12 = t21;

    // 0x141c03762: add r15, rbx
    r15 = v4135;

    // 0x141c03770: mov rax, qword ptr [rbp - 0x70]
    rax = v3212;

    // 0x141c03779: and eax, ecx
    rax = t22;

    // 0x141c03786: mov r14, qword ptr [rbp - 0x60]
    r14 = v3606;

    // 0x141c0379d: mov r8, r14
    r8 = v4826;

    // 0x141c037dd: mov rdx, r8
    rdx = v4843;

    // 0x141c03861: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3212;

    // 0x141c03865: lea edi, [rsi + r13]
    rdi = t23;

    // 0x141c0386f: and edi, r14d
    rdi = t24;

    // 0x141c03875: lea r8d, [rsi + r13]
    r8 = t25;

    // 0x141c03879: add r8d, 0xa
    r8 = t26;

    // 0x141c0387d: and r8d, r14d
    r8 = t27;

    // 0x141c03880: shr rsi, 0x1b
    rsi = t28;

    // 0x141c0388b: mov eax, esi
    rax = t29;

    // 0x141c0388d: and eax, r14d
    rax = t30;

    // 0x141c0389b: seta r14b
    r14 = t31;

    // 0x141c038a6: setb r13b
    r13 = t32;

    // 0x141c038be: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3606;

    // 0x141c038ec: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4752;

    // 0x141c038fb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4767;

    // 0x141c03906: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4790;

    // 0x141c0391f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5198;

    // 0x141c03926: lea r9d, [r14 + rcx]
    r9 = t33;

    // 0x141c0392a: lea esi, [rdx + r13]
    rsi = t34;

    // 0x141c0392e: mov rbx, rdx
    rbx = v5436;

    // 0x141c03931: add esi, r9d
    rsi = t35;

    // 0x141c03934: mov rdx, rsi
    rdx = v5454;

    // 0x141c03937: shl rdx, 0x1b
    rdx = t36;

    // 0x141c0393b: or r8, rdx
    r8 = t37;

    // 0x141c0393e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3212;

    // 0x141c03942: shr rdx, 0x36
    rdx = t38;

    // 0x141c03949: add eax, edx
    rax = t39;

    // 0x141c03970: sete dil
    rdi = t40;

    // 0x141c03974: and edi, r14d
    rdi = t41;

    // 0x141c03977: add r9d, ebx
    r9 = t33;

    // 0x141c0397a: and r9d, ecx
    r9 = t42;

    // 0x141c03983: seta r15b
    r15 = t43;

    // 0x141c03987: or r15d, edi
    r15 = t44;

    // 0x141c0398a: mov ecx, r15d
    rcx = t44;

    // 0x141c0398d: add ecx, eax
    rcx = t45;

    // 0x141c0399d: sete dil
    rdi = t46;

    // 0x141c039a1: and edi, r13d
    rdi = t47;

    // 0x141c039a4: add edi, ecx
    rdi = t48;

    // 0x141c039a6: shl rdi, 0x36
    rdi = t49;

    // 0x141c039b4: and r8, rax
    r8 = t50;

    // 0x141c039b7: or r8, rdi
    r8 = t51;

    // 0x141c039be: sub rsi, r8
    rsi = t52;

    // 0x141c039c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3331;

    // 0x141c039c5: imul rsi, rcx
    rsi = v5680;

    // 0x141c039c9: mov r13, r11
    r13 = v5383;

    // 0x141c039cc: mov rdi, r11
    rdi = v5383;

    // 0x141c039cf: sub rdi, r8
    rdi = t53;

    // 0x141c039d2: lea rax, [rsi + r8]
    rax = t54;

    // 0x141c039d6: sub rdi, rsi
    rdi = t55;

    // 0x141c039d9: mov r11, qword ptr [rbp - 0x88]
    r11 = v3610;

    // 0x141c039e0: imul rdi, r11
    rdi = v5708;

    // 0x141c039e4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5406;

    // 0x141c039f6: mov r12, qword ptr [rbp - 0x68]
    r12 = v2807;

    // 0x141c039fd: mov rax, qword ptr [rbp - 0xa0]
    rax = v4029;

    // 0x141c03a04: sub rax, rsi
    rax = t56;

    // 0x141c03a11: add rdi, rax
    rdi = t57;

    // 0x141c03a14: add rsi, qword ptr [rbp - 0x30]
    rsi = t58;

    // 0x141c03a22: add rax, rsi
    rax = t59;

    // 0x141c03a25: imul rdi, rcx
    rdi = v5752;

    // 0x141c03a29: add rax, rdi
    rax = t60;

    // 0x141c03a39: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4531;

    // 0x141c03a59: sub rsi, rax
    rsi = v5819;

    // 0x141c03a69: imul r8, qword ptr [rbp - 0x40]
    r8 = v5811;

    // 0x141c03a71: add rax, r13
    rax = v5694;

    // 0x141c03a79: mov r8, qword ptr [rbp - 0x138]
    r8 = v5115;

    // 0x141c03a80: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3212;

    // 0x141c03a84: lea esi, [rcx + r8]
    rsi = t61;

    // 0x141c03a88: add esi, 8
    rsi = t62;

    // 0x141c03a90: and esi, edx
    rsi = t63;

    // 0x141c03a95: adc r14d, dword ptr [rbp - 0x108]
    r14 = t64;

    // 0x141c03a9c: mov r13, rbx
    r13 = v5451;

    // 0x141c03aa6: add r14d, r13d
    r14 = t64;

    // 0x141c03aa9: mov ebx, r14d
    rbx = t64;

    // 0x141c03aac: shl r14, 0x1b
    r14 = t65;

    // 0x141c03ab0: or rsi, r14
    rsi = t66;

    // 0x141c03ab3: and ebx, edx
    rbx = t67;

    // 0x141c03ac0: adc r15w, word ptr [rbp - 0xa8]
    r15 = t68;

    // 0x141c03ac8: movzx eax, r15w
    rax = t69;

    // 0x141c03acc: shl rax, 0x36
    rax = t70;

    // 0x141c03ada: and rsi, r14
    rsi = t71;

    // 0x141c03add: or rsi, rax
    rsi = t72;

    // 0x141c03ae4: sub rax, rsi
    rax = t73;

    // 0x141c03ae7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3331;

    // 0x141c03aeb: imul rax, rbx
    rax = v6019;

    // 0x141c03af3: sub rdx, rsi
    rdx = t74;

    // 0x141c03af6: add rsi, rax
    rsi = t75;

    // 0x141c03af9: sub rdx, rax
    rdx = t76;

    // 0x141c03afc: imul rdx, r11
    rdx = v6051;

    // 0x141c03b11: mov r11, r12
    r11 = v5731;

    // 0x141c03b14: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2885;

    // 0x141c03b2b: mov r9, rdx
    r9 = v6091;

    // 0x141c03b2e: mov r12, qword ptr [rbp - 0x48]
    r12 = v2849;

    // 0x141c03b32: imul r9, r12
    r9 = v6099;

    // 0x141c03b36: lea r15d, [rcx + r8]
    r15 = t77;

    // 0x141c03b3a: add r15d, 0x10
    r15 = t78;

    // 0x141c03b43: and r15d, ecx
    r15 = t79;

    // 0x141c03b4c: setb dil
    rdi = t80;

    // 0x141c03b50: lea r8d, [rdi + r13]
    r8 = t81;

    // 0x141c03b54: add r8d, dword ptr [rbp - 0xd0]
    r8 = t82;

    // 0x141c03b5b: mov rcx, r8
    rcx = v6150;

    // 0x141c03b5e: shl rcx, 0x1b
    rcx = t83;

    // 0x141c03b62: or r15, rcx
    r15 = t84;

    // 0x141c03b6e: sete cl
    rcx = t85;

    // 0x141c03b71: and ecx, edi
    rcx = t86;

    // 0x141c03b73: add ecx, dword ptr [rbp - 0xc8]
    rcx = t87;

    // 0x141c03b79: shl rcx, 0x36
    rcx = t88;

    // 0x141c03b7d: and r15, r14
    r15 = t89;

    // 0x141c03b80: or r15, rcx
    r15 = t90;

    // 0x141c03b83: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2864;

    // 0x141c03b8d: add rcx, r15
    rcx = t91;

    // 0x141c03b90: add rcx, rsi
    rcx = t92;

    // 0x141c03ba4: sub r14, r15
    r14 = t93;

    // 0x141c03ba7: mov rdi, rbx
    rdi = v6027;

    // 0x141c03baa: imul r14, rbx
    r14 = v6288;

    // 0x141c03bae: add rcx, r14
    rcx = t94;

    // 0x141c03bb1: mov r9, qword ptr [rbp - 0x10]
    r9 = v2988;

    // 0x141c03bb9: sub rdx, rcx
    rdx = v6262;

    // 0x141c03bbc: add rax, rcx
    rax = v6278;

    // 0x141c03bbf: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3431;

    // 0x141c03bc7: add rax, rdx
    rax = v6324;

    // 0x141c03bdc: sub r13, r15
    r13 = t95;

    // 0x141c03bdf: sub r13, r14
    r13 = t96;

    // 0x141c03be2: imul r13, qword ptr [rbp - 0x88]
    r13 = v6360;

    // 0x141c03bf6: mov rax, rcx
    rax = v6348;

    // 0x141c03bf9: mov rsi, rcx
    rsi = v6348;

    // 0x141c03c0e: mov rdx, rax
    rdx = v6421;

    // 0x141c03c15: or r8, rdx
    r8 = v6376;

    // 0x141c03c18: mov rdx, rsi
    rdx = v6385;

    // 0x141c03c3f: or r8, rsi
    r8 = v6494;

    // 0x141c03c80: mov r8, qword ptr [rbp - 0x98]
    r8 = v4531;

    // 0x141c03c97: imul rsi, r12
    rsi = v6547;

    // 0x141c03cae: imul rdx, rdi
    rdx = v6576;

    // 0x141c03cc0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3537;

    // 0x141c03cca: sub rcx, rax
    rcx = v6642;

    // 0x141c03cdd: add rsi, rax
    rsi = v6668;

    // 0x141c03ce4: add rsi, rdx
    rsi = v6676;

    // 0x141c03ce7: mov r8, qword ptr [rbp - 0x90]
    r8 = v3001;

    // 0x141c03cee: mov rcx, r8
    rcx = v6696;

    // 0x141c03cff: mov rax, rcx
    rax = v6700;

    // 0x141c03d05: mov rdi, rax
    rdi = v6711;

    // 0x141c03d37: add rax, rdi
    rax = v6716;

    // 0x141c03d46: lea r9, [rax + rdi]
    r9 = v6771;

    // 0x141c03d57: add rdi, rdi
    rdi = v6777;

    // 0x141c03d5a: mov r8, r9
    r8 = v6773;

    // 0x141c03d5d: sub r9, rdi
    r9 = v6773;

    // 0x141c03d60: mov rdi, rax
    rdi = v6755;

    // 0x141c03d76: mov rbx, rax
    rbx = v6755;

    // 0x141c03daa: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2864;

    // 0x141c03dc1: imul rax, r12
    rax = v6949;

    // 0x141c03e01: add rdi, r8
    rdi = v7014;

    // 0x141c03e11: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4029;

    // 0x141c03e18: sub rcx, rax
    rcx = t97;

    // 0x141c03e25: add rdx, rcx
    rdx = t98;

    // 0x141c03e2b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5387;

    // 0x141c03e39: mov r11, r9
    r11 = v7065;

    // 0x141c03e70: lea rbx, [r14 + r15]
    rbx = t99;

    // 0x141c03e7e: mov r8, qword ptr [rbp - 0x38]
    r8 = v5406;

    // 0x141c03e82: mov r11, qword ptr [rbp - 0x30]
    r11 = v5969;

    // 0x141c03e8d: mov r9, r8
    r9 = v7198;

    // 0x141c03e99: mov r11, r8
    r11 = v7223;

    // 0x141c03ea0: or r10, r11
    r10 = v7233;

    // 0x141c03ead: mov r9, qword ptr [rbp - 0x88]
    r9 = v6501;

    // 0x141c03ed6: or r10, rcx
    r10 = v7304;

    // 0x141c03ee3: mov r11, r10
    r11 = v7311;

    // 0x141c03ee6: xor r11, r8
    r11 = v7318;

    // 0x141c03eed: mov rcx, r11
    rcx = v7329;

    // 0x141c03ef4: mov r9, r11
    r9 = v7329;

    // 0x141c03f1d: mov r8, r10
    r8 = v7311;

    // 0x141c03f20: xor r8, rdi
    r8 = v7382;

    // 0x141c03f27: mov rcx, r8
    rcx = v7393;

    // 0x141c03f2e: mov rsi, r8
    rsi = v7393;

    // 0x141c03f35: shr rsi, cl
    rsi = v7408;

    // 0x141c03f4c: mov r8, r10
    r8 = v7311;

    // 0x141c03f4f: xor r8, rdi
    r8 = v7440;

    // 0x141c03f56: mov rcx, r8
    rcx = v7451;

    // 0x141c03f5d: mov r11, r8
    r11 = v7451;

    // 0x141c03f8d: or r8, rcx
    r8 = v7482;

    // 0x141c03f9e: xor r10, r8
    r10 = v7532;

    // 0x141c03fa5: mov rcx, r10
    rcx = v7541;

    // 0x141c03fac: mov r9, r10
    r9 = v7541;

    // 0x141c03fe1: add r10, qword ptr [rbp - 0x140]
    r10 = t100;

    // 0x141c03fe8: add r10, rax
    r10 = t101;

    // 0x141c03feb: imul rdx, rcx
    rdx = v7055;

    // 0x141c03fef: mov rax, r10
    rax = v7631;

    // 0x141c03ff6: sub rax, rdi
    rax = t102;

    // 0x141c03ff9: add rax, rdx
    rax = t103;

    // 0x141c03ffc: mov r14, qword ptr [rbp - 0x18]
    r14 = v3431;

    // 0x141c0403b: mov r13, r11
    r13 = v7669;

    // 0x141c0405f: sub r10, rax
    r10 = t104;

    // 0x141c04062: imul r10, rcx
    r10 = v7817;

    // 0x141c04069: add r10, rax
    r10 = t105;

    // 0x141c040bf: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3524;

    // 0x141c040c6: mov rsi, r14
    rsi = v7987;

    // 0x141c040c9: xor rsi, rax
    rsi = t106;

    // 0x141c040cc: imul rsi, rax
    rsi = t107;

    // 0x141c040d0: mov rcx, rsi
    rcx = v7998;

    // 0x141c040d3: shr rcx, 0x3c
    rcx = t108;

    // 0x141c040d7: mov r8, rsi
    r8 = v7998;

    // 0x141c040da: shr r8, 0x20
    r8 = t109;

    // 0x141c040de: shr r8, cl
    r8 = t110;

    // 0x141c040e1: xor r8, rsi
    r8 = t111;

    // 0x141c040e4: imul r8, rax
    r8 = t112;

    // 0x141c040f2: mov r9, r14
    r9 = v7987;

    // 0x141c040f5: xor r9, rsi
    r9 = t113;

    // 0x141c040f8: imul r9, rsi
    r9 = t114;

    // 0x141c040fc: mov rcx, r9
    rcx = v8049;

    // 0x141c040ff: shr rcx, 0x3c
    rcx = t115;

    // 0x141c04103: mov rax, r9
    rax = v8049;

    // 0x141c04106: shr rax, 0x20
    rax = t116;

    // 0x141c0410a: shr rax, cl
    rax = t117;

    // 0x141c0410d: xor rax, r9
    rax = t118;

    // 0x141c04110: imul rax, rsi
    rax = t119;

    // 0x141c04114: xor r8, rax
    r8 = t120;

    // 0x141c04121: add rsi, r8
    rsi = t121;

    // 0x141c0412e: mov r10, r14
    r10 = v7987;

    // 0x141c04131: xor r10, r9
    r10 = t122;

    // 0x141c04134: imul r10, r9
    r10 = t123;

    // 0x141c04138: mov rcx, r10
    rcx = v8117;

    // 0x141c0413b: shr rcx, 0x3c
    rcx = t124;

    // 0x141c0413f: mov r8, r10
    r8 = v8117;

    // 0x141c04142: shr r8, 0x20
    r8 = t125;

    // 0x141c04146: shr r8, cl
    r8 = t126;

    // 0x141c04149: xor r8, r10
    r8 = t127;

    // 0x141c0414c: imul r8, r9
    r8 = t128;

    // 0x141c04150: xor r8, rax
    r8 = t129;

    // 0x141c0415d: mov r10, r14
    r10 = v7987;

    // 0x141c04160: xor r10, r9
    r10 = t130;

    // 0x141c04163: imul r10, r9
    r10 = t131;

    // 0x141c04167: mov rcx, r10
    rcx = v8175;

    // 0x141c0416a: shr rcx, 0x3c
    rcx = t132;

    // 0x141c0416e: mov r11, r10
    r11 = v8175;

    // 0x141c04171: shr r11, 0x20
    r11 = t133;

    // 0x141c04175: shr r11, cl
    r11 = t134;

    // 0x141c04182: xor rcx, r8
    rcx = t135;

    // 0x141c04185: xor r11, r10
    r11 = t136;

    // 0x141c04188: imul r11, r9
    r11 = t137;

    // 0x141c0418c: xor r11, rax
    r11 = t138;

    // 0x141c04199: xor r8, r11
    r8 = t139;

    // 0x141c041ac: or r8, rcx
    r8 = t140;

    // 0x141c041af: sete bl
    rbx = t141;

    // 0x141c041bc: mov r8, r14
    r8 = v7987;

    // 0x141c041bf: xor r8, rdx
    r8 = t142;

    // 0x141c041c2: imul r8, rdx
    r8 = t143;

    // 0x141c041c6: mov rcx, r8
    rcx = v8292;

    // 0x141c041c9: shr rcx, 0x3c
    rcx = t144;

    // 0x141c041cd: mov r9, r8
    r9 = v8292;

    // 0x141c041d0: shr r9, 0x20
    r9 = t145;

    // 0x141c041d4: shr r9, cl
    r9 = t146;

    // 0x141c041d7: xor r9, r8
    r9 = t147;

    // 0x141c041da: imul r9, rdx
    r9 = t148;

    // 0x141c041de: xor r9, rax
    r9 = t149;

    // 0x141c041f0: sete dl
    rdx = t150;

    // 0x141c041f3: and edx, ebx
    rdx = t151;

    // 0x141c041ff: mov r9, r14
    r9 = v7987;

    // 0x141c04202: xor r9, r8
    r9 = t152;

    // 0x141c04205: imul r9, r8
    r9 = t153;

    // 0x141c04209: mov rcx, r9
    rcx = v8377;

    // 0x141c0420c: shr rcx, 0x3c
    rcx = t154;

    // 0x141c04210: mov rax, r9
    rax = v8377;

    // 0x141c04213: shr rax, 0x20
    rax = t155;

    // 0x141c04217: shr rax, cl
    rax = t156;

    // 0x141c0421a: imul rdx, rsi
    rdx = t157;

    // 0x141c0421e: xor rax, r9
    rax = t158;

    // 0x141c04221: imul rax, r8
    rax = t159;

    // 0x141c0422f: mov r8, r14
    r8 = v7987;

    // 0x141c04232: xor r8, rsi
    r8 = t160;

    // 0x141c04235: imul r8, rsi
    r8 = t161;

    // 0x141c04239: mov rcx, r8
    rcx = v8432;

    // 0x141c0423c: shr rcx, 0x3c
    rcx = t162;

    // 0x141c04240: mov r9, r8
    r9 = v8432;

    // 0x141c04243: shr r9, 0x20
    r9 = t163;

    // 0x141c04247: shr r9, cl
    r9 = t164;

    // 0x141c0424a: xor r9, r8
    r9 = t165;

    // 0x141c0424d: imul r9, rsi
    r9 = t166;

    // 0x141c04251: xor r9, rax
    r9 = t167;

    // 0x141c0425e: xor rcx, r9
    rcx = t168;

    // 0x141c04261: mov rdi, rcx
    rdi = v8481;

    // 0x141c04272: mov r9, r14
    r9 = v7987;

    // 0x141c04275: xor r9, r8
    r9 = t169;

    // 0x141c04278: imul r9, r8
    r9 = t170;

    // 0x141c0427c: mov rcx, r9
    rcx = v8512;

    // 0x141c0427f: shr rcx, 0x3c
    rcx = t171;

    // 0x141c04283: mov rsi, r9
    rsi = v8512;

    // 0x141c04286: shr rsi, 0x20
    rsi = t172;

    // 0x141c0428a: shr rsi, cl
    rsi = t173;

    // 0x141c0428d: xor rsi, r9
    rsi = t174;

    // 0x141c04290: imul rsi, r8
    rsi = t175;

    // 0x141c04294: xor rsi, rax
    rsi = t176;

    // 0x141c042a1: mov r9, r14
    r9 = v7987;

    // 0x141c042a4: xor r9, r8
    r9 = t177;

    // 0x141c042a7: imul r9, r8
    r9 = t178;

    // 0x141c042ab: mov rcx, r9
    rcx = v8570;

    // 0x141c042ae: shr rcx, 0x3c
    rcx = t179;

    // 0x141c042b2: mov r10, r9
    r10 = v8570;

    // 0x141c042b5: shr r10, 0x20
    r10 = t180;

    // 0x141c042b9: shr r10, cl
    r10 = t181;

    // 0x141c042c6: xor rcx, rsi
    rcx = t182;

    // 0x141c042c9: mov r11, rcx
    r11 = v8601;

    // 0x141c042d3: xor r10, r9
    r10 = t183;

    // 0x141c042d6: imul r10, r8
    r10 = t184;

    // 0x141c042da: xor r10, rax
    r10 = t185;

    // 0x141c042e7: xor rcx, r10
    rcx = t186;

    // 0x141c042ea: mov r9, rcx
    r9 = v8641;

    // 0x141c042f4: mov r8, qword ptr [rbp - 0x48]
    r8 = v2849;

    // 0x141c042fb: mov r15, qword ptr [rbp - 0x68]
    r15 = v2807;

    // 0x141c0430c: sub rsi, rdx
    rsi = t187;

    // 0x141c04316: imul rsi, rcx
    rsi = v8676;

    // 0x141c0431a: mov rcx, r11
    rcx = v8608;

    // 0x141c0431d: or rcx, rdi
    rcx = t188;

    // 0x141c04320: or rcx, r9
    rcx = t189;

    // 0x141c04328: sete cl
    rcx = t190;

    // 0x141c0432b: and ecx, r8d
    rcx = t191;

    // 0x141c0432e: mov r10, rcx
    r10 = v8722;

    // 0x141c0433f: mov r9, r14
    r9 = v7987;

    // 0x141c04342: xor r9, r8
    r9 = t192;

    // 0x141c04345: imul r9, r8
    r9 = t193;

    // 0x141c04349: mov rcx, r9
    rcx = v8753;

    // 0x141c0434c: shr rcx, 0x3c
    rcx = t194;

    // 0x141c04350: mov rdi, r9
    rdi = v8753;

    // 0x141c04353: shr rdi, 0x20
    rdi = t195;

    // 0x141c04357: shr rdi, cl
    rdi = t196;

    // 0x141c0435a: xor rdi, r9
    rdi = t197;

    // 0x141c0435d: imul rdi, r8
    rdi = t198;

    // 0x141c04361: xor rdi, rax
    rdi = t199;

    // 0x141c04368: add rsi, rdx
    rsi = t200;

    // 0x141c0436b: mov rax, rdi
    rax = v8793;

    // 0x141c0436e: sub rax, rsi
    rax = t201;

    // 0x141c0437b: add rdi, rax
    rdi = t202;

    // 0x141c0437e: imul rdi, r10
    rdi = t203;

    // 0x141c0438c: mov r9, qword ptr [rbp - 0x58]
    r9 = v6348;

    // 0x141c04390: mov r8, r9
    r8 = v8845;

    // 0x141c0439a: mov rcx, r8
    rcx = v8856;

    // 0x141c043a1: mov rax, r8
    rax = v8856;

    // 0x141c043ab: add rdi, rsi
    rdi = t204;

    // 0x141c043bf: mov rsi, r9
    rsi = v8845;

    // 0x141c043c9: mov rcx, rsi
    rcx = v8915;

    // 0x141c043d0: mov r8, rsi
    r8 = v8915;

    // 0x141c043f1: mov r10, rcx
    r10 = v8964;

    // 0x141c04405: mov r8, r9
    r8 = v8845;

    // 0x141c0440f: mov rcx, r8
    rcx = v8995;

    // 0x141c04416: mov rdx, r8
    rdx = v8995;

    // 0x141c04434: mov r8, r9
    r8 = v8845;

    // 0x141c0443e: mov rcx, r8
    rcx = v9053;

    // 0x141c04445: mov r9, r8
    r9 = v9053;

    // 0x141c0447a: mov rdx, rax
    rdx = v9122;

    // 0x141c04484: mov r8, qword ptr [rbp - 0x10]
    r8 = v2988;

    // 0x141c0448e: mov r12, rdi
    r12 = v8885;

    // 0x141c04491: neg r12
    r12 = t205;

    // 0x141c0449e: sub r14, rdi
    r14 = t206;

    // 0x141c044ac: mov rax, rcx
    rax = v9084;

    // 0x141c044c0: mov rdx, rax
    rdx = v9210;

    // 0x141c044cd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3001;

    // 0x141c044d4: xor rsi, rax
    rsi = v9219;

    // 0x141c044db: mov rcx, rsi
    rcx = v9230;

    // 0x141c044e2: mov r10, rsi
    r10 = v9230;

    // 0x141c04508: mov r9, r12
    r9 = v9155;

    // 0x141c0450b: sub r9, r14
    r9 = v9306;

    // 0x141c0451b: add rsi, r9
    rsi = t207;

    // 0x141c04522: sub r12, r14
    r12 = v9155;

    // 0x141c04525: sub r12, rsi
    r12 = v9338;

    // 0x141c04532: mov rdx, r13
    rdx = v7749;

    // 0x141c04535: mov r10, r13
    r10 = v7749;

    // 0x141c0453f: mov rcx, r10
    rcx = v9367;

    // 0x141c04546: mov rax, r10
    rax = v9367;

    // 0x141c0455a: add r13, r12
    r13 = t208;

    // 0x141c0456e: mov r11, rdx
    r11 = v9356;

    // 0x141c04578: mov rcx, r11
    rcx = v9428;

    // 0x141c0457f: mov r8, r11
    r8 = v9428;

    // 0x141c0459d: mov r11, rdx
    r11 = v9356;

    // 0x141c045a7: mov rcx, r11
    rcx = v9486;

    // 0x141c045ae: mov rbx, r11
    rbx = v9486;

    // 0x141c045dc: mov r12, r15
    r12 = v8665;

    // 0x141c045e2: mov r15, qword ptr [rbp - 0x18]
    r15 = v3431;

    // 0x141c04606: mov r11, rdx
    r11 = v9356;

    // 0x141c04610: mov rcx, r11
    rcx = v9601;

    // 0x141c04617: mov rbx, r11
    rbx = v9601;

    // 0x141c04642: mov rbx, r8
    rbx = v9672;

    // 0x141c04656: mov rcx, rdx
    rcx = v9685;

    // 0x141c0465d: mov r11, rdx
    r11 = v9685;

    // 0x141c04677: sub r9, r13
    r9 = v9308;

    // 0x141c0467a: add r9, r11
    r9 = t209;

    // 0x141c0467d: sub r9, rsi
    r9 = v9749;

    // 0x141c0468a: add rax, r9
    rax = t210;

    // 0x141c0468d: add rdi, qword ptr [rbp - 0x150]
    rdi = t211;

    // 0x141c04694: add rdi, r14
    rdi = v9775;

    // 0x141c04697: add rdi, rsi
    rdi = v9783;

    // 0x141c0469a: add rdi, r13
    rdi = v9791;

    // 0x141c046a1: mov r9, rbx
    r9 = v9716;

    // 0x141c046ab: mov rsi, r12
    rsi = v9551;

    // 0x141c046b6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3606;

    // 0x141c046c7: add rdi, rcx
    rdi = t212;

    // 0x141c046ca: add rdi, rax
    rdi = v9854;

    // 0x141c046d4: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3578;

    // 0x141c046db: sub rcx, rdx
    rcx = v9881;

    // 0x141c046de: mov r15, qword ptr [rbp - 0x50]
    r15 = v8684;

    // 0x141c046e2: imul rcx, r15
    rcx = v9883;

    // 0x141c04715: sub rsi, rdx
    rsi = v9927;

    // 0x141c04718: lea rax, [rcx + rdx]
    rax = v9893;

    // 0x141c0471c: sub rsi, rcx
    rsi = t213;

    // 0x141c0471f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3498;

    // 0x141c04726: sub rdx, rax
    rdx = t214;

    // 0x141c04729: mov rcx, rdx
    rcx = v9966;

    // 0x141c0472c: mov r11, qword ptr [rbp - 0x48]
    r11 = v8722;

    // 0x141c04730: imul rcx, r11
    rcx = t215;

    // 0x141c04734: add rax, rcx
    rax = t216;

    // 0x141c04737: sub rsi, rcx
    rsi = t217;

    // 0x141c0473a: sub rdx, rcx
    rdx = t218;

    // 0x141c0473d: mov r12, qword ptr [rbp - 0x40]
    r12 = v9173;

    // 0x141c04745: add rax, rsi
    rax = v9982;

    // 0x141c04748: sub rdx, rsi
    rdx = v9998;

    // 0x141c0474b: or r9, qword ptr [rbp - 0x20]
    r9 = v9564;

    // 0x141c0474f: mov rcx, r9
    rcx = v10028;

    // 0x141c04752: or rcx, qword ptr [rbp - 0x10]
    rcx = v9259;

    // 0x141c0475a: mov r14, rcx
    r14 = v10037;

    // 0x141c04764: add rdx, rax
    rdx = v10012;

    // 0x141c04778: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3524;

    // 0x141c0477f: mov rcx, r13
    rcx = v10082;

    // 0x141c04782: and rcx, rdx
    rcx = t219;

    // 0x141c04785: add rcx, rcx
    rcx = t220;

    // 0x141c04788: lea rax, [rdx + r13]
    rax = t221;

    // 0x141c0478c: mov rsi, rax
    rsi = v10101;

    // 0x141c0478f: sub rax, rcx
    rax = t222;

    // 0x141c0479c: and rsi, rcx
    rsi = t223;

    // 0x141c0479f: mov r8, r13
    r8 = v10082;

    // 0x141c047a2: shr r8, 0x23
    r8 = t224;

    // 0x141c047a6: mov rdi, r13
    rdi = v10082;

    // 0x141c047a9: shr rdi, 0x22
    rdi = t225;

    // 0x141c047ad: and edi, 0x17a6fd60
    rdi = t226;

    // 0x141c047b3: and rax, rcx
    rax = t227;

    // 0x141c047bb: seta bl
    rbx = t228;

    // 0x141c047be: or ebx, edi
    rbx = t229;

    // 0x141c047c3: adc r8d, 0
    r8 = t230;

    // 0x141c047c7: sub r8d, ebx
    r8 = t231;

    // 0x141c047ca: add r8d, 0x1bd37eb0
    r8 = t232;

    // 0x141c047d1: shl r8, 0x23
    r8 = t233;

    // 0x141c047d5: or r8, rax
    r8 = t234;

    // 0x141c047d8: mov rax, r11
    rax = v9976;

    // 0x141c047db: or rax, r15
    rax = t235;

    // 0x141c047de: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3511;

    // 0x141c047e5: sub rcx, r8
    rcx = t236;

    // 0x141c047e8: imul rax, rcx
    rax = t237;

    // 0x141c047ec: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3001;

    // 0x141c047f3: sub rdx, r8
    rdx = t238;

    // 0x141c047f6: sub rdx, rax
    rdx = t239;

    // 0x141c047f9: sub rcx, rax
    rcx = t240;

    // 0x141c047fc: add rax, r8
    rax = t241;

    // 0x141c04803: add rax, rdx
    rax = v10278;

    // 0x141c04806: sub rcx, rdx
    rcx = v10270;

    // 0x141c0480d: add rcx, rax
    rcx = v10290;

    // 0x141c04817: mov eax, r13d
    rax = t242;

    // 0x141c0481a: and eax, 0x16f9c2b
    rax = t243;

    // 0x141c0481f: add eax, eax
    rax = t244;

    // 0x141c04826: lea ebx, [rsi + r13]
    rbx = t245;

    // 0x141c0482f: and ebx, edx
    rbx = t246;

    // 0x141c04831: neg eax
    rax = t247;

    // 0x141c04833: lea r15d, [rax + r13]
    r15 = t248;

    // 0x141c04837: add r15d, 0x56f9c2b
    r15 = t249;

    // 0x141c0483e: and r15d, edx
    r15 = t250;

    // 0x141c04847: mov r10, r13
    r10 = v10082;

    // 0x141c0484a: shr r10, 0x1b
    r10 = t251;

    // 0x141c0484e: mov rdx, r13
    rdx = v10082;

    // 0x141c04851: shr rdx, 0x1a
    rdx = t252;

    // 0x141c04855: and edx, 0x3e1dc93
    rdx = t253;

    // 0x141c04860: setb r12b
    r12 = t254;

    // 0x141c04869: seta dil
    rdi = t255;

    // 0x141c0486d: add r10d, r12d
    r10 = t256;

    // 0x141c04876: lea eax, [r10 + r14]
    rax = t257;

    // 0x141c0487a: mov ebx, eax
    rbx = t257;

    // 0x141c0487c: sub eax, edx
    rax = t258;

    // 0x141c0487e: sub eax, edi
    rax = t259;

    // 0x141c04880: mov esi, eax
    rsi = t259;

    // 0x141c04882: shl rax, 0x1b
    rax = t260;

    // 0x141c04886: or r15, rax
    r15 = t261;

    // 0x141c04889: and ebx, r11d
    rbx = t262;

    // 0x141c0488c: and esi, r11d
    rsi = t263;

    // 0x141c0488f: mov r11, r13
    r11 = v10082;

    // 0x141c04892: shr r11, 0x36
    r11 = t264;

    // 0x141c04896: mov rcx, r13
    rcx = v10082;

    // 0x141c04899: shr rcx, 0x35
    rcx = t265;

    // 0x141c0489d: and ecx, 0x33f
    rcx = t266;

    // 0x141c048a8: setb al
    rax = t267;

    // 0x141c048b5: sete r14b
    r14 = t268;

    // 0x141c048b9: and r14d, r12d
    r14 = t269;

    // 0x141c048bc: or r14d, eax
    r14 = t270;

    // 0x141c048c3: seta al
    rax = t271;

    // 0x141c048c6: add edx, edi
    rdx = t272;

    // 0x141c048c8: neg edx
    rdx = t273;

    // 0x141c048d2: sete sil
    rsi = t274;

    // 0x141c048d6: and esi, edi
    rsi = t275;

    // 0x141c048d8: or esi, eax
    rsi = t276;

    // 0x141c048da: add esi, ecx
    rsi = t277;

    // 0x141c048dc: add r14d, r11d
    r14 = t278;

    // 0x141c048df: sub r14d, esi
    r14 = t279;

    // 0x141c048e2: add r14d, 0x39f
    r14 = t280;

    // 0x141c048e9: shl r14, 0x36
    r14 = t281;

    // 0x141c048f7: and r15, rax
    r15 = t282;

    // 0x141c048fa: or r15, r14
    r15 = t283;

    // 0x141c048fd: sub r13, r8
    r13 = t284;

    // 0x141c04900: mov r14, qword ptr [rbp - 0x50]
    r14 = v8684;

    // 0x141c04904: mov rdi, r14
    rdi = v10730;

    // 0x141c04907: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9173;

    // 0x141c0490b: or rdi, rdx
    rdi = v10732;

    // 0x141c0490e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8722;

    // 0x141c04912: or rdi, rbx
    rdi = t285;

    // 0x141c04915: mov r12, qword ptr [rbp - 0x10]
    r12 = v9259;

    // 0x141c04919: or rdi, r12
    rdi = v10745;

    // 0x141c0491c: mov r10, r9
    r10 = v10028;

    // 0x141c0491f: or rdi, r9
    rdi = v10754;

    // 0x141c04922: imul r13, rdi
    r13 = t286;

    // 0x141c04926: add r13, r8
    r13 = t287;

    // 0x141c04930: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8641;

    // 0x141c04937: or r8, qword ptr [rbp - 0x80]
    r8 = t288;

    // 0x141c0493b: mov r11, qword ptr [rbp - 0x68]
    r11 = v2807;

    // 0x141c0494a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2958;

    // 0x141c04951: or rax, rsi
    rax = v10817;

    // 0x141c04954: or rax, r12
    rax = v10819;

    // 0x141c04957: or rax, r9
    rax = v10826;

    // 0x141c0495e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3212;

    // 0x141c04962: sub rcx, r15
    rcx = t289;

    // 0x141c04965: imul rcx, rax
    rcx = v10853;

    // 0x141c04969: add rcx, r15
    rcx = t290;

    // 0x141c04970: or r8, qword ptr [rbp - 0xd8]
    r8 = t291;

    // 0x141c04977: setne al
    rax = t292;

    // 0x141c0497a: mov r8, qword ptr [rbp - 0x168]
    r8 = v9122;

    // 0x141c0498a: mov r13, rdx
    r13 = v10734;

    // 0x141c04990: or cl, al
    rcx = t292;

    // 0x141c0499c: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3309;

    // 0x141c049a3: or rdx, qword ptr [rbp - 0x198]
    rdx = v3231;

    // 0x141c049b6: movzx ecx, cl
    rcx = t293;

    // 0x141c049b9: and eax, ecx
    rax = t294;

    // 0x141c049bb: or rax, r9
    rax = v10961;

    // 0x141c049c8: imul rcx, rax
    rcx = t295;

    // 0x141c049d6: add r9, rcx
    r9 = t296;

    // 0x141c049d9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3606;

    // 0x141c049dd: mov rax, rsi
    rax = v10991;

    // 0x141c049ef: mov rcx, rsi
    rcx = v10991;

    // 0x141c04a0a: or rcx, rax
    rcx = v11042;

    // 0x141c04a0d: mov rax, qword ptr [rbp - 0x120]
    rax = v3550;

    // 0x141c04a14: sub rax, rcx
    rax = v11056;

    // 0x141c04a17: imul rax, rdi
    rax = t297;

    // 0x141c04a1b: add rax, rcx
    rax = v11066;

    // 0x141c04a3c: mov rcx, rdx
    rcx = v11098;

    // 0x141c04a42: mov r11, qword ptr [rbp - 0x98]
    r11 = v6911;

    // 0x141c04a4c: imul r11, r14
    r11 = v11112;

    // 0x141c04a5a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3001;

    // 0x141c04a6e: mov rdx, rax
    rdx = v11148;

    // 0x141c04a71: imul rdx, rbx
    rdx = t298;

    // 0x141c04a75: sub rcx, rdx
    rcx = t299;

    // 0x141c04a78: sub rcx, r11
    rcx = t300;

    // 0x141c04a7b: mov r11, qword ptr [rbp - 0x88]
    r11 = v6501;

    // 0x141c04a82: add r11, rcx
    r11 = t301;

    // 0x141c04a89: sub rax, rdx
    rax = t302;

    // 0x141c04a8c: sub rax, r11
    rax = v11192;

    // 0x141c04a93: add rcx, r8
    rcx = v11170;

    // 0x141c04a96: sub rcx, r11
    rcx = v11212;

    // 0x141c04a99: sub rcx, rax
    rcx = v11220;

    // 0x141c04aa0: add rdx, rdi
    rdx = t303;

    // 0x141c04aa3: add rdx, r11
    rdx = v11240;

    // 0x141c04aa6: add rdx, rax
    rdx = v11248;

    // 0x141c04ab3: add rax, rdx
    rax = t304;

    // 0x141c04ab6: add rax, rcx
    rax = v11266;

    // 0x141c04abd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3537;

    // 0x141c04ac4: imul r9, rcx
    r9 = t305;

    // 0x141c04acf: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3563;

    // 0x141c04ad6: sub rax, rcx
    rax = t306;

    // 0x141c04ad9: sub rax, qword ptr [rbp - 0x158]
    rax = t307;

    // 0x141c04aea: add r11, rax
    r11 = t308;

    // 0x141c04aed: imul r11, qword ptr [rbp - 0x18]
    r11 = v11330;

    // 0x141c04af2: add r11, qword ptr [rbp - 0x160]
    r11 = t309;

    // 0x141c04af9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6348;

    // 0x141c04b0c: mov rdi, rdx
    rdi = v11350;

    // 0x141c04b24: mov rcx, rdi
    rcx = v11373;

    // 0x141c04b27: mov r10, rdi
    r10 = v11373;

    // 0x141c04b3d: mov rcx, rdx
    rcx = v11412;

    // 0x141c04b7b: add r12d, dword ptr [rbp - 0x70]
    r12 = t310;

    // 0x141c04b84: add r12d, ecx
    r12 = t310;

    // 0x141c04b87: mov rax, qword ptr [rbp - 0x138]
    rax = v5115;

    // 0x141c04b8e: lea r9d, [r12 + rax]
    r9 = t310;

    // 0x141c04b92: add r9d, 0x18
    r9 = t311;

    // 0x141c04b98: add edx, r12d
    rdx = t310;

    // 0x141c04b9b: mov eax, r12d
    rax = t310;

    // 0x141c04ba3: and eax, ecx
    rax = t312;

    // 0x141c04ba5: and edx, ecx
    rdx = t313;

    // 0x141c04ba7: and r9d, ecx
    r9 = t314;

    // 0x141c04bb9: seta r12b
    r12 = t315;

    // 0x141c04bbd: mov rax, r10
    rax = v11403;

    // 0x141c04be5: mov r10, qword ptr [rbp - 0x108]
    r10 = v5198;

    // 0x141c04bec: add r10d, eax
    r10 = t316;

    // 0x141c04bef: add r10d, r12d
    r10 = t317;

    // 0x141c04bf2: mov ebx, r10d
    rbx = t317;

    // 0x141c04bf5: and ebx, r14d
    rbx = t318;

    // 0x141c04c00: seta sil
    rsi = t319;

    // 0x141c04c04: add r10d, esi
    r10 = t320;

    // 0x141c04c0a: mov edx, r10d
    rdx = t320;

    // 0x141c04c0d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5451;

    // 0x141c04c14: adc edx, r8d
    rdx = t321;

    // 0x141c04c17: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7845;

    // 0x141c04c2a: mov ecx, edx
    rcx = t321;

    // 0x141c04c2c: shl rdx, 0x1b
    rdx = t322;

    // 0x141c04c30: or r9, rdx
    r9 = t323;

    // 0x141c04c39: and ecx, r14d
    rcx = t324;

    // 0x141c04c47: seta dl
    rdx = t325;

    // 0x141c04c4a: add eax, r12d
    rax = t326;

    // 0x141c04c55: sete r13b
    r13 = t327;

    // 0x141c04c59: and r13d, r12d
    r13 = t328;

    // 0x141c04c5c: or r13d, edx
    r13 = t329;

    // 0x141c04c5f: add r8d, r10d
    r8 = t320;

    // 0x141c04c62: and r8d, r14d
    r8 = t330;

    // 0x141c04c6e: sete al
    rax = t331;

    // 0x141c04c71: and eax, esi
    rax = t332;

    // 0x141c04c7c: seta dl
    rdx = t333;

    // 0x141c04c7f: or edx, eax
    rdx = t334;

    // 0x141c04c81: add edi, dword ptr [rbp - 0xa8]
    rdi = t39;

    // 0x141c04c8a: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x141c04c91: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9862;

    // 0x141c04c9c: mov rax, qword ptr [rbp - 0x110]
    rax = v10061;

    // 0x141c04ca8: mov rax, qword ptr [rbp - 0x118]
    rax = v10310;

    // 0x141c04cb4: mov rax, qword ptr [rbp - 0x80]
    rax = v10865;

    // 0x141c04cbd: mov rax, qword ptr [rbp - 0xb8]
    rax = v10774;

    // 0x141c04ccc: mov rax, qword ptr [rbp - 0xb0]
    rax = v11295;

    // 0x141c04cdb: mov rax, qword ptr [rbp - 0x120]
    rax = v11070;

    // 0x141c04cea: mov rax, qword ptr [rbp - 0x60]
    rax = v11274;

    // 0x141c04cfe: adc di, r13w
    rdi = t335;

    // 0x141c04d02: add edi, edx
    rdi = t336;

    // 0x141c04d0e: and r9, rax
    r9 = t337;

    // 0x141c04d11: shl rdi, 0x36
    rdi = t338;

    // 0x141c04d15: or r9, rdi
    r9 = t339;

    // 0x141c04d18: mov rax, qword ptr [rbp - 0x140]
    rax = v3576;

    // 0x141c04d1f: sub rax, r9
    rax = t340;

    // 0x141c04d22: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10833;

    // 0x141c04d26: imul rax, rdx
    rax = v12135;

    // 0x141c04d2a: add rax, r9
    rax = t341;

    // 0x141c04d35: mov rax, qword ptr [rbp - 0x90]
    rax = v3001;

    // 0x141c04d3c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3578;

    // 0x141c04d43: sub rcx, rax
    rcx = v12170;

    // 0x141c04d46: imul rcx, rdx
    rcx = v12172;

    // 0x141c04d4a: add rcx, rax
    rcx = v12180;

    // 0x141c04d63: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6348;

    // 0x141c04d77: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8684;

    // 0x141c04d7b: imul rax, rsi
    rax = v12224;

    // 0x141c04d82: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3591;

    // 0x141c04d89: sub rdx, rax
    rdx = t342;

    // 0x141c04d8c: mov rcx, rdx
    rcx = v12248;

    // 0x141c04d8f: mov r11, qword ptr [rbp - 0x48]
    r11 = v8722;

    // 0x141c04d93: imul rcx, r11
    rcx = t343;

    // 0x141c04d97: sub r15, rax
    r15 = t344;

    // 0x141c04d9a: add rax, rcx
    rax = t345;

    // 0x141c04d9d: sub r15, rcx
    r15 = t346;

    // 0x141c04da0: sub rdx, rcx
    rdx = t347;

    // 0x141c04da3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9173;

    // 0x141c04dab: add rax, r15
    rax = v12272;

    // 0x141c04dae: sub rdx, r15
    rdx = v12288;

    // 0x141c04db9: add rdx, rax
    rdx = v12302;

    // 0x141c04dce: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3485;

    // 0x141c04dd8: mov r9, qword ptr [rbp - 0x20]
    r9 = v9564;

    // 0x141c04dea: add rcx, rax
    rcx = v12359;

    // 0x141c04df5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8793;

    // 0x141c04df9: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v9288;

    // 0x141c04e00: sub rdi, rcx
    rdi = t348;

    // 0x141c04e0d: add rax, rdi
    rax = t349;

    // 0x141c04e10: add rcx, rdx
    rcx = t350;

    // 0x141c04e13: mov rdx, rcx
    rdx = v12402;

    // 0x141c04e20: add rcx, rdx
    rcx = t351;

    // 0x141c04e23: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9259;

    // 0x141c04e2b: add rcx, rax
    rcx = v12414;

    // 0x141c04e40: imul rax, rsi
    rax = v12447;

    // 0x141c04e55: imul r8, rsi
    r8 = v12455;

    // 0x141c04e67: imul rdx, r11
    rdx = t352;

    // 0x141c04e6b: sub r8, rdx
    r8 = t353;

    // 0x141c04e78: add rsi, r8
    rsi = t354;

    // 0x141c04e7f: sub r8, rsi
    r8 = v12475;

    // 0x141c04e82: add rcx, r8
    rcx = t355;

    // 0x141c04e89: sub r8, rcx
    r8 = v12497;

    // 0x141c04e96: add rdi, r8
    rdi = t356;

    // 0x141c04e99: add rdi, 0x761b1
    rdi = t357;

    // 0x141c04ea4: sub r8, rdi
    r8 = v12517;

    // 0x141c04eb6: add rax, rdx
    rax = t358;

    // 0x141c04eb9: add rax, rsi
    rax = v12567;

    // 0x141c04ebc: add rax, rcx
    rax = v12575;

    // 0x141c04ebf: add rax, rdi
    rax = v12583;

    // 0x141c04ec2: add rax, r8
    rax = v12591;

    // 0x141c04ecf: add rcx, rax
    rcx = t359;

    // 0x141c04ed2: add rcx, r10
    rcx = t360;

    // 0x141c04edc: pop rbp
    rbp = v2057;

    // 0x1403b4830: mov rsp, r12
    rsp = v11976;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11991;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12004;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12017;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12030;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12056;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12069;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11342;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12149;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12184;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12322;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b4840: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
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
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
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
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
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
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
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
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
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
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t403;
    *(uint8_t*)0x7fff001fef3e = t404;
    *(uint8_t*)0x7fff001fef3d = t405;
    *(uint8_t*)0x7fff001fef3c = t406;
    *(uint8_t*)0x7fff001fef3b = t407;
    *(uint8_t*)0x7fff001fef3a = t408;
    *(uint8_t*)0x7fff001fef39 = t409;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t410;
    *(uint8_t*)0x7fff001fef46 = t411;
    *(uint8_t*)0x7fff001fef45 = t412;
    *(uint8_t*)0x7fff001fef44 = t413;
    *(uint8_t*)0x7fff001fef43 = t414;
    *(uint8_t*)0x7fff001fef42 = t415;
    *(uint8_t*)0x7fff001fef41 = t416;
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
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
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
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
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
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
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

    // 0x1403c074f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a0a0b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a0a0c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c0311d: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c0312b: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x141c03159: cmp r9, rax
    *(bytes<0>*)<sym> = 0x17430815ae605591;

    // 0x141c0315c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141c0316c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x17430815ae605592;

    // 0x141c03173: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2849;

    // 0x141c0317d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2864;

    // 0x141c03188: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2885;

    // 0x141c031b5: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x42;
    *(uint8_t*)0x7fff001fedce = 0x59;
    *(uint8_t*)0x7fff001fedcd = 0x7c;
    *(uint8_t*)0x7fff001fedcc = 0xda;
    *(uint8_t*)0x7fff001fedcb = 0x26;
    *(uint8_t*)0x7fff001fedca = 0x4f;
    *(uint8_t*)0x7fff001fedc9 = 0xf9;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x141c031b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf110f01560051559;

    // 0x141c031bf: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2958;

    // 0x141c031d2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf110f0156005155a;

    // 0x141c031d8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x141c03259: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3001;

    // 0x141c03285: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v3101;

    // 0x141c032aa: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3231;

    // 0x141c032ed: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3309;

    // 0x141c032fe: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3331;

    // 0x141c03308: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2904;

    // 0x141c0333f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7e2d4a11052bb07a;

    // 0x141c03360: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x32;
    *(uint8_t*)0x7fff001fece6 = 0x11;
    *(uint8_t*)0x7fff001fece5 = 0x54;
    *(uint8_t*)0x7fff001fece4 = 0x63;
    *(uint8_t*)0x7fff001fece3 = 0x12;
    *(uint8_t*)0x7fff001fece2 = 0x96;
    *(uint8_t*)0x7fff001fece1 = 0xac;
    *(uint64_t*)0x7fff001fece0 = v3485;

    // 0x141c0336b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t445;
    *(uint8_t*)0x7fff001fed26 = t446;
    *(uint8_t*)0x7fff001fed25 = t447;
    *(uint8_t*)0x7fff001fed24 = t448;
    *(uint8_t*)0x7fff001fed23 = t449;
    *(uint8_t*)0x7fff001fed22 = t450;
    *(uint8_t*)0x7fff001fed21 = t451;
    *(uint64_t*)0x7fff001fed20 = v3498;

    // 0x141c03376: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t452;
    *(uint8_t*)0x7fff001fed1e = t453;
    *(uint8_t*)0x7fff001fed1d = t454;
    *(uint8_t*)0x7fff001fed1c = t455;
    *(uint8_t*)0x7fff001fed1b = t456;
    *(uint8_t*)0x7fff001fed1a = t457;
    *(uint8_t*)0x7fff001fed19 = t458;
    *(uint64_t*)0x7fff001fed18 = v3511;

    // 0x141c03384: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t459;
    *(uint8_t*)0x7fff001fed7e = t460;
    *(uint8_t*)0x7fff001fed7d = t461;
    *(uint8_t*)0x7fff001fed7c = t462;
    *(uint8_t*)0x7fff001fed7b = t463;
    *(uint8_t*)0x7fff001fed7a = t464;
    *(uint8_t*)0x7fff001fed79 = t465;
    *(uint64_t*)0x7fff001fed78 = v3524;

    // 0x141c03392: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3537;

    // 0x141c033a0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t466;
    *(uint8_t*)0x7fff001fed16 = t467;
    *(uint8_t*)0x7fff001fed15 = t468;
    *(uint8_t*)0x7fff001fed14 = t469;
    *(uint8_t*)0x7fff001fed13 = t470;
    *(uint8_t*)0x7fff001fed12 = t471;
    *(uint8_t*)0x7fff001fed11 = t472;
    *(uint64_t*)0x7fff001fed10 = v3550;

    // 0x141c033ae: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t473;
    *(uint8_t*)0x7fff001fec96 = t474;
    *(uint8_t*)0x7fff001fec95 = t475;
    *(uint8_t*)0x7fff001fec94 = t476;
    *(uint8_t*)0x7fff001fec93 = t477;
    *(uint8_t*)0x7fff001fec92 = t478;
    *(uint8_t*)0x7fff001fec91 = t479;
    *(uint64_t*)0x7fff001fec90 = v3563;

    // 0x141c033c3: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t480;
    *(uint8_t*)0x7fff001fecee = t481;
    *(uint8_t*)0x7fff001feced = t482;
    *(uint8_t*)0x7fff001fecec = t483;
    *(uint8_t*)0x7fff001feceb = t484;
    *(uint8_t*)0x7fff001fecea = t485;
    *(uint8_t*)0x7fff001fece9 = t486;
    *(uint64_t*)0x7fff001fece8 = v3578;

    // 0x141c033d1: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t487;
    *(uint8_t*)0x7fff001fec8e = t488;
    *(uint8_t*)0x7fff001fec8d = t489;
    *(uint8_t*)0x7fff001fec8c = t490;
    *(uint8_t*)0x7fff001fec8b = t491;
    *(uint8_t*)0x7fff001fec8a = t492;
    *(uint8_t*)0x7fff001fec89 = t493;
    *(uint64_t*)0x7fff001fec88 = v3591;

    // 0x141c033f0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3610;

    // 0x141c033fe: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t494;
    *(uint8_t*)0x7fff001fedc6 = t495;
    *(uint8_t*)0x7fff001fedc5 = t496;
    *(uint8_t*)0x7fff001fedc4 = t497;
    *(uint8_t*)0x7fff001fedc3 = t498;
    *(uint8_t*)0x7fff001fedc2 = t499;
    *(uint8_t*)0x7fff001fedc1 = t500;
    *(uint64_t*)0x7fff001fedc0 = v3212;

    // 0x141c03423: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3606;

    // 0x141c0342f: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c03446: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c03463: mov qword ptr [rax + r8], rcx
    *(uint64_t*)0x7fff001fee08 = v3804;

    // 0x141c03486: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3837;

    // 0x141c0349a: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t501;
    *(uint8_t*)0x7fff001fecf6 = t502;
    *(uint8_t*)0x7fff001fecf5 = t503;
    *(uint8_t*)0x7fff001fecf4 = t504;
    *(uint8_t*)0x7fff001fecf3 = t505;
    *(uint8_t*)0x7fff001fecf2 = t506;
    *(uint8_t*)0x7fff001fecf1 = t507;
    *(uint64_t*)0x7fff001fecf0 = v3576;

    // 0x141c034b7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t508;
    *(uint8_t*)0x7fff001fee06 = t509;
    *(uint8_t*)0x7fff001fee05 = t510;
    *(uint8_t*)0x7fff001fee04 = t511;
    *(uint8_t*)0x7fff001fee03 = t512;
    *(uint8_t*)0x7fff001fee02 = t513;
    *(uint8_t*)0x7fff001fee01 = t514;
    *(uint64_t*)0x7fff001fee00 = v3891;

    // 0x141c0353b: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x141c03541: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c03576: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141c0357b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x2;

    // 0x141c0367a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c036a6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4531;

    // 0x141c03714: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t515;
    *(uint8_t*)0x7fff001fed96 = t516;
    *(uint8_t*)0x7fff001fed95 = t517;
    *(uint8_t*)0x7fff001fed94 = t518;
    *(uint8_t*)0x7fff001fed93 = t519;
    *(uint8_t*)0x7fff001fed92 = t520;
    *(uint8_t*)0x7fff001fed91 = t521;
    *(uint64_t*)0x7fff001fed90 = v4029;

    // 0x141c03736: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4516;

    // 0x141c0374b: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3431;

    // 0x141c03753: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v4752;

    // 0x141c0375b: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4767;

    // 0x141c03769: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4790;

    // 0x141c03779: and eax, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x141c0377b: mov dword ptr [rbp - 0x12c], eax
    *(uint8_t*)0x7fff001fed07 = t523;
    *(uint8_t*)0x7fff001fed06 = t524;
    *(uint8_t*)0x7fff001fed05 = t525;
    *(uint8_t*)0x7fff001fed04 = t526;
    *(uint32_t*)0x7fff001fed04 = v4809;

    // 0x141c037f1: mov dword ptr [rbp - 0xe8], r9d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141c03812: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c03838: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c03848: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5115;

    // 0x141c0385b: mov dword ptr [rbp - 0x124], ebx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x141c03865: lea edi, [rsi + r13]
    *(bytes<0>*)<sym> = t527;

    // 0x141c0386f: and edi, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x141c03872: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = t529;
    *(uint8_t*)0x7fff001fedb2 = t530;
    *(uint8_t*)0x7fff001fedb1 = t531;
    *(uint32_t*)0x7fff001fedb0 = v5163;

    // 0x141c03875: lea r8d, [rsi + r13]
    *(bytes<0>*)<sym> = t527;

    // 0x141c03879: add r8d, 0xa
    *(bytes<0>*)<sym> = t532;

    // 0x141c0387d: and r8d, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x141c03884: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t534;
    *(uint8_t*)0x7fff001fed2e = t535;
    *(uint8_t*)0x7fff001fed2d = t536;
    *(uint8_t*)0x7fff001fed2c = t537;
    *(uint8_t*)0x7fff001fed2b = t538;
    *(uint8_t*)0x7fff001fed2a = t539;
    *(uint8_t*)0x7fff001fed29 = t540;
    *(uint64_t*)0x7fff001fed28 = v5198;

    // 0x141c0388b: mov eax, esi
    *(bytes<0>*)<sym> = t541;

    // 0x141c0388d: and eax, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x141c03890: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = t543;
    *(uint8_t*)0x7fff001fed0a = t544;
    *(uint8_t*)0x7fff001fed09 = t545;
    *(uint8_t*)0x7fff001fed08 = t546;
    *(uint32_t*)0x7fff001fed08 = v5219;

    // 0x141c03899: cmp ebx, edi
    *(bytes<0>*)<sym> = t547;

    // 0x141c038a2: cmp r8d, 0xa
    *(bytes<0>*)<sym> = t548;

    // 0x141c038b5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c038ce: cmp dword ptr [rbp - 0xe8], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c038d8: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c038e5: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c038f4: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5387;

    // 0x141c03912: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5406;

    // 0x141c03926: lea r9d, [r14 + rcx]
    *(bytes<0>*)<sym> = t549;

    // 0x141c0392a: lea esi, [rdx + r13]
    *(bytes<0>*)<sym> = t550;

    // 0x141c03931: add esi, r9d
    *(bytes<0>*)<sym> = t551;

    // 0x141c03949: add eax, edx
    *(bytes<0>*)<sym> = t552;

    // 0x141c0394b: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t553;
    *(uint8_t*)0x7fff001fed8a = t554;
    *(uint8_t*)0x7fff001fed89 = t555;
    *(uint32_t*)0x7fff001fed88 = v5494;

    // 0x141c0395a: mov dword ptr [rbp - 0xf8], edx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x141c03962: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t556;
    *(uint8_t*)0x7fff001fed66 = t557;
    *(uint8_t*)0x7fff001fed65 = t558;
    *(uint8_t*)0x7fff001fed64 = t559;
    *(uint8_t*)0x7fff001fed63 = t560;
    *(uint8_t*)0x7fff001fed62 = t561;
    *(uint8_t*)0x7fff001fed61 = t562;
    *(uint64_t*)0x7fff001fed60 = v5446;

    // 0x141c03969: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t563;

    // 0x141c03974: and edi, r14d
    *(bytes<0>*)<sym> = t564;

    // 0x141c0397a: and r9d, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x141c03980: cmp edx, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x141c03987: or r15d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x141c0398d: add ecx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x141c0398f: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = t568;
    *(uint8_t*)0x7fff001fed6a = t569;
    *(uint8_t*)0x7fff001fed69 = t570;
    *(uint32_t*)0x7fff001fed68 = v5606;

    // 0x141c03997: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t571;

    // 0x141c039a1: and edi, r13d
    *(bytes<0>*)<sym> = t572;

    // 0x141c039a4: add edi, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x141c03a84: lea esi, [rcx + r8]
    *(bytes<0>*)<sym> = t574;

    // 0x141c03a88: add esi, 8
    *(bytes<0>*)<sym> = t575;

    // 0x141c03a90: and esi, edx
    *(bytes<0>*)<sym> = t576;

    // 0x141c03a92: cmp esi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t577;

    // 0x141c03a95: adc r14d, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t578;

    // 0x141c03a9f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5451;

    // 0x141c03ab3: and ebx, edx
    *(bytes<0>*)<sym> = t579;

    // 0x141c03ab5: cmp ebx, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x141c03abc: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5969;

    // 0x141c03ac8: movzx eax, r15w
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x141c03b00: mov word ptr [rdx + rsi], di
    *(uint16_t*)0x7fff001fee08 = 0x1;

    // 0x141c03b36: lea r15d, [rcx + r8]
    *(bytes<0>*)<sym> = t574;

    // 0x141c03b3a: add r15d, 0x10
    *(bytes<0>*)<sym> = t583;

    // 0x141c03b43: and r15d, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x141c03b48: cmp r15d, 0x10
    *(bytes<0>*)<sym> = t585;

    // 0x141c03b50: lea r8d, [rdi + r13]
    *(bytes<0>*)<sym> = t586;

    // 0x141c03b54: add r8d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t587;

    // 0x141c03b67: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t588;

    // 0x141c03b71: and ecx, edi
    *(bytes<0>*)<sym> = t589;

    // 0x141c03b73: add ecx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t590;

    // 0x141c03bfc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6348;

    // 0x141c03c06: test r8d, r8d
    *(bytes<0>*)<sym> = 0x2;

    // 0x141c03c21: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c03c42: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6501;

    // 0x141c03d88: cmp r8, rbx
    *(bytes<0>*)<sym> = v6836;

    // 0x141c03d91: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c03da3: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x45;
    *(uint8_t*)0x7fff001fed9e = 0x8b;
    *(uint8_t*)0x7fff001fed9d = 0x65;
    *(uint8_t*)0x7fff001fed9c = 0xc3;
    *(uint8_t*)0x7fff001fed9b = 0x4;
    *(uint8_t*)0x7fff001fed9a = 0x6e;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = v6911;

    // 0x141c03e62: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x2;

    // 0x141c03e69: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c03ea6: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141c03eb4: mov qword ptr [r13 + rbx], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7264;

    // 0x141c03eb9: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x2;

    // 0x141c03f08: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v7026;

    // 0x141c03fcc: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c04041: cmp sil, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c04047: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c04070: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7845;

    // 0x141c040a9: cmp sil, bl
    *(bytes<0>*)<sym> = 0x2;

    // 0x141c040af: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c041ed: cmp r9, rax
    *(bytes<0>*)<sym> = t591;

    // 0x141c041f3: and edx, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x141c04264: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t593;
    *(uint8_t*)0x7fff001fedb6 = t594;
    *(uint8_t*)0x7fff001fedb5 = t595;
    *(uint8_t*)0x7fff001fedb4 = t596;
    *(uint8_t*)0x7fff001fedb3 = t597;
    *(uint8_t*)0x7fff001fedb2 = t598;
    *(uint8_t*)0x7fff001fedb1 = t599;
    *(uint64_t*)0x7fff001fedb0 = v8481;

    // 0x141c042cc: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t600;
    *(uint8_t*)0x7fff001fed5e = t601;
    *(uint8_t*)0x7fff001fed5d = t602;
    *(uint8_t*)0x7fff001fed5c = t603;
    *(uint8_t*)0x7fff001fed5b = t604;
    *(uint8_t*)0x7fff001fed5a = t605;
    *(uint8_t*)0x7fff001fed59 = t606;
    *(uint64_t*)0x7fff001fed58 = v8601;

    // 0x141c042ed: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t607;
    *(uint8_t*)0x7fff001fed66 = t608;
    *(uint8_t*)0x7fff001fed65 = t609;
    *(uint8_t*)0x7fff001fed64 = t610;
    *(uint8_t*)0x7fff001fed63 = t611;
    *(uint8_t*)0x7fff001fed62 = t612;
    *(uint8_t*)0x7fff001fed61 = t613;
    *(uint64_t*)0x7fff001fed60 = v8641;

    // 0x141c04312: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8684;

    // 0x141c0432b: and ecx, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x141c04331: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t615;
    *(uint8_t*)0x7fff001fedee = t616;
    *(uint8_t*)0x7fff001feded = t617;
    *(uint8_t*)0x7fff001fedec = t618;
    *(uint8_t*)0x7fff001fedeb = t619;
    *(uint8_t*)0x7fff001fedea = t620;
    *(uint8_t*)0x7fff001fede9 = t621;
    *(uint64_t*)0x7fff001fede8 = v8722;

    // 0x141c04364: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v8793;

    // 0x141c043f4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x31;
    *(uint8_t*)0x7fff001fecbe = 0x49;
    *(uint8_t*)0x7fff001fecbd = 0x3;
    *(uint8_t*)0x7fff001fecbc = 0x35;
    *(uint8_t*)0x7fff001fecbb = 0x27;
    *(uint8_t*)0x7fff001fecba = 0xca;
    *(uint8_t*)0x7fff001fecb9 = 0x10;
    *(uint64_t*)0x7fff001fecb8 = v8964;

    // 0x141c0445c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x39;
    *(uint8_t*)0x7fff001fecc6 = 0x81;
    *(uint8_t*)0x7fff001fecc5 = 0x53;
    *(uint8_t*)0x7fff001fecc4 = 0xf9;
    *(uint8_t*)0x7fff001fecc3 = 0xe5;
    *(uint8_t*)0x7fff001fecc2 = 0x14;
    *(uint8_t*)0x7fff001fecc1 = 0xa4;
    *(uint64_t*)0x7fff001fecc0 = v9084;

    // 0x141c0447d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb7;
    *(uint8_t*)0x7fff001fecce = 0x6c;
    *(uint8_t*)0x7fff001feccd = 0x83;
    *(uint8_t*)0x7fff001feccc = 0xe0;
    *(uint8_t*)0x7fff001feccb = 0xb3;
    *(uint8_t*)0x7fff001fecca = 0x77;
    *(uint8_t*)0x7fff001fecc9 = 0xcd;
    *(uint64_t*)0x7fff001fecc8 = v9122;

    // 0x141c044a4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9173;

    // 0x141c044ef: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9259;

    // 0x141c04501: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x43;
    *(uint8_t*)0x7fff001fed46 = 0x2d;
    *(uint8_t*)0x7fff001fed45 = 0xa;
    *(uint8_t*)0x7fff001fed44 = 0x60;
    *(uint8_t*)0x7fff001fed43 = 0xae;
    *(uint8_t*)0x7fff001fed42 = 0xfc;
    *(uint8_t*)0x7fff001fed41 = 0x9;
    *(uint64_t*)0x7fff001fed40 = v9288;

    // 0x141c045ed: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9564;

    // 0x141c0463b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf8efcc9c68c4ad87;

    // 0x141c046a4: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9716;

    // 0x141c046cd: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t629;
    *(uint8_t*)0x7fff001fed6e = t630;
    *(uint8_t*)0x7fff001fed6d = t631;
    *(uint8_t*)0x7fff001fed6c = t632;
    *(uint8_t*)0x7fff001fed6b = t633;
    *(uint8_t*)0x7fff001fed6a = t634;
    *(uint8_t*)0x7fff001fed69 = t635;
    *(uint64_t*)0x7fff001fed68 = v9862;

    // 0x141c046f3: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x82;
    *(uint8_t*)0x7fff001fecde = 0x7d;
    *(uint8_t*)0x7fff001fecdd = 0xb9;
    *(uint8_t*)0x7fff001fecdc = 0x9a;
    *(uint8_t*)0x7fff001fecdb = 0xea;
    *(uint8_t*)0x7fff001fecda = 0xfe;
    *(uint8_t*)0x7fff001fecd9 = 0xa2;
    *(uint64_t*)0x7fff001fecd8 = v9899;

    // 0x141c0470e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x2d;
    *(uint8_t*)0x7fff001fecd6 = 0x91;
    *(uint8_t*)0x7fff001fecd5 = 0x47;
    *(uint8_t*)0x7fff001fecd4 = 0x57;
    *(uint8_t*)0x7fff001fecd3 = 0x63;
    *(uint8_t*)0x7fff001fecd2 = 0x84;
    *(uint8_t*)0x7fff001fecd1 = 0x58;
    *(uint64_t*)0x7fff001fecd0 = v9927;

    // 0x141c0475d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10037;

    // 0x141c04767: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t636;
    *(uint8_t*)0x7fff001fed26 = t637;
    *(uint8_t*)0x7fff001fed25 = t638;
    *(uint8_t*)0x7fff001fed24 = t639;
    *(uint8_t*)0x7fff001fed23 = t640;
    *(uint8_t*)0x7fff001fed22 = t641;
    *(uint8_t*)0x7fff001fed21 = t642;
    *(uint64_t*)0x7fff001fed20 = v10061;

    // 0x141c047ad: and edi, 0x17a6fd60
    *(bytes<0>*)<sym> = t643;

    // 0x141c047b8: cmp rax, rsi
    *(bytes<0>*)<sym> = t644;

    // 0x141c047be: or ebx, edi
    *(bytes<0>*)<sym> = t645;

    // 0x141c047c0: cmp rsi, rdx
    *(bytes<0>*)<sym> = t646;

    // 0x141c047c3: adc r8d, 0
    *(bytes<0>*)<sym> = t647;

    // 0x141c047c7: sub r8d, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x141c047ca: add r8d, 0x1bd37eb0
    *(bytes<0>*)<sym> = t649;

    // 0x141c04810: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t650;
    *(uint8_t*)0x7fff001fed1e = t651;
    *(uint8_t*)0x7fff001fed1d = t652;
    *(uint8_t*)0x7fff001fed1c = t653;
    *(uint8_t*)0x7fff001fed1b = t654;
    *(uint8_t*)0x7fff001fed1a = t655;
    *(uint8_t*)0x7fff001fed19 = t656;
    *(uint64_t*)0x7fff001fed18 = v10310;

    // 0x141c04817: mov eax, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x141c0481a: and eax, 0x16f9c2b
    *(bytes<0>*)<sym> = t658;

    // 0x141c0481f: add eax, eax
    *(bytes<0>*)<sym> = t659;

    // 0x141c04826: lea ebx, [rsi + r13]
    *(bytes<0>*)<sym> = t660;

    // 0x141c0482f: and ebx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x141c04831: neg eax
    *(bytes<0>*)<sym> = t662;

    // 0x141c04833: lea r15d, [rax + r13]
    *(bytes<0>*)<sym> = t663;

    // 0x141c04837: add r15d, 0x56f9c2b
    *(bytes<0>*)<sym> = t664;

    // 0x141c0483e: and r15d, edx
    *(bytes<0>*)<sym> = t665;

    // 0x141c04855: and edx, 0x3e1dc93
    *(bytes<0>*)<sym> = t666;

    // 0x141c0485e: cmp ebx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x141c04866: cmp r15d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x141c0486d: add r10d, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x141c04876: lea eax, [r10 + r14]
    *(bytes<0>*)<sym> = t670;

    // 0x141c0487c: sub eax, edx
    *(bytes<0>*)<sym> = t671;

    // 0x141c0487e: sub eax, edi
    *(bytes<0>*)<sym> = t672;

    // 0x141c04889: and ebx, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x141c0488c: and esi, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x141c0489d: and ecx, 0x33f
    *(bytes<0>*)<sym> = t675;

    // 0x141c048a5: cmp ebx, r14d
    *(bytes<0>*)<sym> = t676;

    // 0x141c048ae: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t677;

    // 0x141c048b9: and r14d, r12d
    *(bytes<0>*)<sym> = t678;

    // 0x141c048bc: or r14d, eax
    *(bytes<0>*)<sym> = t679;

    // 0x141c048c1: cmp esi, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x141c048c6: add edx, edi
    *(bytes<0>*)<sym> = t681;

    // 0x141c048c8: neg edx
    *(bytes<0>*)<sym> = t682;

    // 0x141c048cc: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t683;

    // 0x141c048d6: and esi, edi
    *(bytes<0>*)<sym> = t684;

    // 0x141c048d8: or esi, eax
    *(bytes<0>*)<sym> = t685;

    // 0x141c048da: add esi, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x141c048dc: add r14d, r11d
    *(bytes<0>*)<sym> = t687;

    // 0x141c048df: sub r14d, esi
    *(bytes<0>*)<sym> = t688;

    // 0x141c048e2: add r14d, 0x39f
    *(bytes<0>*)<sym> = t689;

    // 0x141c04929: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t690;
    *(uint8_t*)0x7fff001fed7e = t691;
    *(uint8_t*)0x7fff001fed7d = t692;
    *(uint8_t*)0x7fff001fed7c = t693;
    *(uint8_t*)0x7fff001fed7b = t694;
    *(uint8_t*)0x7fff001fed7a = t695;
    *(uint8_t*)0x7fff001fed79 = t696;
    *(uint64_t*)0x7fff001fed78 = v10774;

    // 0x141c0495a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10833;

    // 0x141c0496c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t697;
    *(uint8_t*)0x7fff001fedb6 = t698;
    *(uint8_t*)0x7fff001fedb5 = t699;
    *(uint8_t*)0x7fff001fedb4 = t700;
    *(uint8_t*)0x7fff001fedb3 = t701;
    *(uint8_t*)0x7fff001fedb2 = t702;
    *(uint8_t*)0x7fff001fedb1 = t703;
    *(uint64_t*)0x7fff001fedb0 = v10865;

    // 0x141c049b6: movzx ecx, cl
    *(bytes<0>*)<sym> = t704;
    *(bytes<0>*)<sym> = t705;

    // 0x141c049b9: and eax, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x141c04a1e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t707;
    *(uint8_t*)0x7fff001fed16 = t708;
    *(uint8_t*)0x7fff001fed15 = t709;
    *(uint8_t*)0x7fff001fed14 = t710;
    *(uint8_t*)0x7fff001fed13 = t711;
    *(uint8_t*)0x7fff001fed12 = t712;
    *(uint8_t*)0x7fff001fed11 = t713;
    *(uint64_t*)0x7fff001fed10 = v11070;

    // 0x141c04ab9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t714;
    *(uint8_t*)0x7fff001fedd6 = t715;
    *(uint8_t*)0x7fff001fedd5 = t716;
    *(uint8_t*)0x7fff001fedd4 = t717;
    *(uint8_t*)0x7fff001fedd3 = t718;
    *(uint8_t*)0x7fff001fedd2 = t719;
    *(uint8_t*)0x7fff001fedd1 = t720;
    *(uint64_t*)0x7fff001fedd0 = v11274;

    // 0x141c04ac8: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t721;
    *(uint8_t*)0x7fff001fed86 = t722;
    *(uint8_t*)0x7fff001fed85 = t723;
    *(uint8_t*)0x7fff001fed84 = t724;
    *(uint8_t*)0x7fff001fed83 = t725;
    *(uint8_t*)0x7fff001fed82 = t726;
    *(uint8_t*)0x7fff001fed81 = t727;
    *(uint64_t*)0x7fff001fed80 = v11295;

    // 0x141c04b75: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c04b7b: add r12d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t728;

    // 0x141c04b92: add r9d, 0x18
    *(bytes<0>*)<sym> = t729;

    // 0x141c04ba3: and eax, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x141c04ba5: and edx, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x141c04ba7: and r9d, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x141c04bb3: cmp dword ptr [rbp - 0x12c], eax
    *(bytes<0>*)<sym> = t732;

    // 0x141c04bd2: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c04bd9: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c04bec: add r10d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x141c04bef: add r10d, r12d
    *(bytes<0>*)<sym> = t734;

    // 0x141c04bf5: and ebx, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x141c04bfa: cmp dword ptr [rbp - 0x124], edx
    *(bytes<0>*)<sym> = t736;

    // 0x141c04c04: add r10d, esi
    *(bytes<0>*)<sym> = t737;

    // 0x141c04c07: cmp r9d, edx
    *(bytes<0>*)<sym> = t738;

    // 0x141c04c14: adc edx, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x141c04c39: and ecx, r14d
    *(bytes<0>*)<sym> = t740;

    // 0x141c04c41: cmp dword ptr [rbp - 0x128], ebx
    *(bytes<0>*)<sym> = t741;

    // 0x141c04c4a: add eax, r12d
    *(bytes<0>*)<sym> = t742;

    // 0x141c04c50: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t743;

    // 0x141c04c59: and r13d, r12d
    *(bytes<0>*)<sym> = t744;

    // 0x141c04c5c: or r13d, edx
    *(bytes<0>*)<sym> = t745;

    // 0x141c04c62: and r8d, r14d
    *(bytes<0>*)<sym> = t746;

    // 0x141c04c67: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t746;

    // 0x141c04c71: and eax, esi
    *(bytes<0>*)<sym> = t747;

    // 0x141c04c75: cmp dword ptr [rbp - 0xf8], r8d
    *(bytes<0>*)<sym> = t748;

    // 0x141c04c7f: or edx, eax
    *(bytes<0>*)<sym> = t749;

    // 0x141c04c87: cmp ecx, r8d
    *(bytes<0>*)<sym> = t750;

    // 0x141c04c98: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t751;
    *(uint8_t*)0x7fff001fee46 = t752;
    *(uint8_t*)0x7fff001fee45 = t753;
    *(uint8_t*)0x7fff001fee44 = t754;
    *(uint8_t*)0x7fff001fee43 = t755;
    *(uint8_t*)0x7fff001fee42 = t756;
    *(uint8_t*)0x7fff001fee41 = t757;
    *(uint64_t*)0x7fff001fee40 = v11978;

    // 0x141c04ca3: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t758;
    *(uint8_t*)0x7fff001fee4e = t759;
    *(uint8_t*)0x7fff001fee4d = t760;
    *(uint8_t*)0x7fff001fee4c = t761;
    *(uint8_t*)0x7fff001fee4b = t762;
    *(uint8_t*)0x7fff001fee4a = t763;
    *(uint8_t*)0x7fff001fee49 = t764;
    *(uint64_t*)0x7fff001fee48 = v11991;

    // 0x141c04caf: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t765;
    *(uint8_t*)0x7fff001fee76 = t766;
    *(uint8_t*)0x7fff001fee75 = t767;
    *(uint8_t*)0x7fff001fee74 = t768;
    *(uint8_t*)0x7fff001fee73 = t769;
    *(uint8_t*)0x7fff001fee72 = t770;
    *(uint8_t*)0x7fff001fee71 = t771;
    *(uint64_t*)0x7fff001fee70 = v12004;

    // 0x141c04cb8: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t772;
    *(uint8_t*)0x7fff001fee96 = t773;
    *(uint8_t*)0x7fff001fee95 = t774;
    *(uint8_t*)0x7fff001fee94 = t775;
    *(uint8_t*)0x7fff001fee93 = t776;
    *(uint8_t*)0x7fff001fee92 = t777;
    *(uint8_t*)0x7fff001fee91 = t778;
    *(uint64_t*)0x7fff001fee90 = v12017;

    // 0x141c04cc4: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t779;
    *(uint8_t*)0x7fff001feece = t780;
    *(uint8_t*)0x7fff001feecd = t781;
    *(uint8_t*)0x7fff001feecc = t782;
    *(uint8_t*)0x7fff001feecb = t783;
    *(uint8_t*)0x7fff001feeca = t784;
    *(uint8_t*)0x7fff001feec9 = t785;
    *(uint64_t*)0x7fff001feec8 = v12030;

    // 0x141c04cd3: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t786;
    *(uint8_t*)0x7fff001feeee = t787;
    *(uint8_t*)0x7fff001feeed = t788;
    *(uint8_t*)0x7fff001feeec = t789;
    *(uint8_t*)0x7fff001feeeb = t790;
    *(uint8_t*)0x7fff001feeea = t791;
    *(uint8_t*)0x7fff001feee9 = t792;
    *(uint64_t*)0x7fff001feee8 = v12043;

    // 0x141c04ce2: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t793;
    *(uint8_t*)0x7fff001fef2e = t794;
    *(uint8_t*)0x7fff001fef2d = t795;
    *(uint8_t*)0x7fff001fef2c = t796;
    *(uint8_t*)0x7fff001fef2b = t797;
    *(uint8_t*)0x7fff001fef2a = t798;
    *(uint8_t*)0x7fff001fef29 = t799;
    *(uint64_t*)0x7fff001fef28 = v12056;

    // 0x141c04cee: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t800;
    *(uint8_t*)0x7fff001fef36 = t801;
    *(uint8_t*)0x7fff001fef35 = t802;
    *(uint8_t*)0x7fff001fef34 = t803;
    *(uint8_t*)0x7fff001fef33 = t804;
    *(uint8_t*)0x7fff001fef32 = t805;
    *(uint8_t*)0x7fff001fef31 = t806;
    *(uint64_t*)0x7fff001fef30 = v12069;

    // 0x141c04cf6: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t807;
    *(uint8_t*)0x7fff001fef46 = t808;
    *(uint8_t*)0x7fff001fef45 = t809;
    *(uint8_t*)0x7fff001fef44 = t810;
    *(uint8_t*)0x7fff001fef43 = t811;
    *(uint8_t*)0x7fff001fef42 = t812;
    *(uint8_t*)0x7fff001fef41 = t813;
    *(uint64_t*)0x7fff001fef40 = v11342;

    // 0x141c04d02: add edi, edx
    *(bytes<0>*)<sym> = t814;

    // 0x141c04d2d: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t815;
    *(uint8_t*)0x7fff001fef96 = t816;
    *(uint8_t*)0x7fff001fef95 = t817;
    *(uint8_t*)0x7fff001fef94 = t818;
    *(uint8_t*)0x7fff001fef93 = t819;
    *(uint8_t*)0x7fff001fef92 = t820;
    *(uint8_t*)0x7fff001fef91 = t821;
    *(uint64_t*)0x7fff001fef90 = v12149;

    // 0x141c04d4d: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t822;
    *(uint8_t*)0x7fff001fef9e = t823;
    *(uint8_t*)0x7fff001fef9d = t824;
    *(uint8_t*)0x7fff001fef9c = t825;
    *(uint8_t*)0x7fff001fef9b = t826;
    *(uint8_t*)0x7fff001fef9a = t827;
    *(uint8_t*)0x7fff001fef99 = t828;
    *(uint64_t*)0x7fff001fef98 = v12184;

    // 0x141c04dbc: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t829;
    *(uint8_t*)0x7fff001fefb6 = t830;
    *(uint8_t*)0x7fff001fefb5 = t831;
    *(uint8_t*)0x7fff001fefb4 = t832;
    *(uint8_t*)0x7fff001fefb3 = t833;
    *(uint8_t*)0x7fff001fefb2 = t834;
    *(uint8_t*)0x7fff001fefb1 = t835;
    *(uint64_t*)0x7fff001fefb0 = v12322;

    // 0x141c04ded: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0xbb;
    *(uint8_t*)0x7fff001fefdd = 0xf9;
    *(uint8_t*)0x7fff001fefdc = 0xdd;
    *(uint8_t*)0x7fff001fefdb = 0x58;
    *(uint8_t*)0x7fff001fefda = 0xa2;
    *(uint8_t*)0x7fff001fefd9 = 0x1b;
    *(uint64_t*)0x7fff001fefd8 = v12361;

    // 0x141c04e2e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t836;
    *(uint8_t*)0x7fff001fefe6 = t837;
    *(uint8_t*)0x7fff001fefe5 = t838;
    *(uint8_t*)0x7fff001fefe4 = t839;
    *(uint8_t*)0x7fff001fefe3 = t840;
    *(uint8_t*)0x7fff001fefe2 = t841;
    *(uint8_t*)0x7fff001fefe1 = t842;
    *(uint64_t*)0x7fff001fefe0 = v12428;

    // 0x1403b4833: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4838;

    // 0x1403b4840: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4844;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t843;
    *(uint8_t*)0x458b65c3046edfb6 = t843;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t844;
    *(uint8_t*)0x458b65c3046edfb6 = t844;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t845;
    *(uint8_t*)0x458b65c3046edfb6 = t845;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t846;
    *(uint8_t*)0x458b65c3046edfb6 = t846;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t847;
    *(uint8_t*)0x458b65c3046edfb6 = t847;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t848;
    *(uint8_t*)0x458b65c3046edfb6 = t848;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t849;
    *(uint8_t*)0x458b65c3046edfb6 = t849;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t850;
    *(uint8_t*)0x458b65c3046edfb6 = t850;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t851;
    *(uint8_t*)0x458b65c3046edfb6 = t851;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t852;
    *(uint8_t*)0x458b65c3046edfb6 = t852;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t853;
    *(uint8_t*)0x458b65c3046edfb6 = t853;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t854;
    *(uint8_t*)0x458b65c3046edfb6 = t854;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t855;
    *(uint8_t*)0x458b65c3046edfb6 = t855;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t856;
    *(uint8_t*)0x458b65c3046edfb6 = t856;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t857;
    *(uint8_t*)0x458b65c3046edfb6 = t857;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t858;
    *(uint8_t*)0x458b65c3046edfb6 = t858;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t859;
    *(uint8_t*)0x458b65c3046edfb6 = t859;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t860;
    *(uint8_t*)0x458b65c3046edfb6 = t860;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t861;
    *(uint8_t*)0x458b65c3046edfb6 = t861;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t862;
    *(uint8_t*)0x458b65c3046edfb6 = t862;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t863;
    *(uint8_t*)0x458b65c3046edfb6 = t863;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t864;
    *(uint8_t*)0x458b65c3046edfb6 = t864;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t865;
    *(uint8_t*)0x458b65c3046edfb6 = t865;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t866;
    *(uint8_t*)0x458b65c3046edfb6 = t866;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t867;
    *(uint8_t*)0x458b65c3046edfb6 = t867;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t868;
    *(uint8_t*)0x458b65c3046edfb6 = t868;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t869;
    *(uint8_t*)0x458b65c3046edfb6 = t869;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t870;
    *(uint8_t*)0x458b65c3046edfb6 = t870;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t871;
    *(uint8_t*)0x458b65c3046edfb6 = t871;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t872;
    *(uint8_t*)0x458b65c3046edfb6 = t872;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t873;
    *(uint8_t*)0x458b65c3046edfb6 = t873;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t874;
    *(uint8_t*)0x458b65c3046edfb6 = t874;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t875;
    *(uint8_t*)0x458b65c3046edfb6 = t875;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t876;
    *(uint8_t*)0x458b65c3046edfb6 = t876;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t877;
    *(uint8_t*)0x458b65c3046edfb6 = t877;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t878;
    *(uint8_t*)0x458b65c3046edfb6 = t878;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t879;
    *(uint8_t*)0x458b65c3046edfb6 = t879;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t880;
    *(uint8_t*)0x458b65c3046edfb6 = t880;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t881;
    *(uint8_t*)0x458b65c3046edfb6 = t881;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t882;
    *(uint8_t*)0x458b65c3046edfb6 = t882;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t883;
    *(uint8_t*)0x458b65c3046edfb6 = t883;
```
