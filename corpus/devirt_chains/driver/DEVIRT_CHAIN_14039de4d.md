# Devirtualized pseudocode — chain driver_14039de4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039de4d` |
| seed | `0x8344035a69433de4` |
| insns_emulated | `3972` |
| expected_insns | `1593` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1538 |
| raw mem_writes | 5958 |
| stmts after lifting | 3016 |
| constant-only writes before fold | 1749 |
| constant-only writes after fold  | 1749 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 1224 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257e4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x1)
    t2 = (v3523 ^ v3521)
    t3 = (v3525 * v3521)
    t4 = (v3536 >> 0x3c)
    t5 = (v3545 >> 0x20)
    t6 = (v3547 >> (zext<64>(extract<7:0>(v3538)) & 0x3f))
    t7 = (v3554 ^ v3532)
    t8 = (v3579 * v3521)
    t9 = (v3592 ^ v3590)
   t10 = (v3594 * v3590)
   t11 = (v3605 >> 0x3c)
   t12 = (v3614 >> 0x20)
   t13 = (v3616 >> (zext<64>(extract<7:0>(v3607)) & 0x3f))
   t14 = (v3623 ^ v3601)
   t15 = (v3630 * v3590)
   t16 = (v3637 ^ v3586)
   t17 = (v3648 + v3641)
   t18 = (v3660 ^ v3658)
   t19 = (v3662 * v3658)
   t20 = (v3673 >> 0x3c)
   t21 = (v3682 >> 0x20)
   t22 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
   t23 = (v3691 ^ v3669)
   t24 = (v3698 * v3658)
   t25 = (v3705 ^ v3586)
   t26 = (v3718 ^ v3716)
   t27 = (v3720 * v3716)
   t28 = (v3731 >> 0x3c)
   t29 = (v3740 >> 0x20)
   t30 = (v3742 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t31 = (v3756 ^ v3709)
   t32 = (v3749 ^ v3727)
   t33 = (v3765 * v3716)
   t34 = (v3772 ^ v3586)
   t35 = (v3783 ^ v3776)
   t36 = (v3785 | v3758)
   t37 = concat(0x0, ((v3804 == 1) ? 0x1 : 0x0))
   t38 = (v3475 ^ v3808)
   t39 = (v3810 * v3808)
   t40 = (v3821 >> 0x3c)
   t41 = (v3830 >> 0x20)
   t42 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
   t43 = (v3839 ^ v3817)
   t44 = (v3846 * v3808)
   t45 = (v3853 ^ v3586)
   t46 = concat(0x0, ((v3879 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3938)
   t48 = (v3939 * v3650)
   t49 = (v4119 - v3946)
   t50 = (v4121 + 0x5543a)
   t51 = (v4309 + v3946)
   t52 = (v3946 + v4137)
   t53 = (v4302 - v4341)
   t54 = (v4399 + v4349)
   t55 = concat(extract<63:8>(v4401), 0x1)
   t56 = zext<?>(v4599)
   t57 = concat(extract<63:8>(v4600), 0x1)
   t58 = (v4617 - v4609)
   t59 = (v4819 - v4609)
   t60 = (v4826 - v4640)
   t61 = (v4853 + v4845)
   t62 = (v4923 + v4609)
   t63 = (v4944 - v4936)
   t64 = (v5373 - v4609)
   t65 = (v5375 - v4640)
   t66 = (v5391 - v5134)
   t67 = (v5407 + v5399)
   t68 = (v4137 + v4322)
   t69 = (v5425 + v4923)
   t70 = (v5433 + v5134)
   t71 = (v5449 + v5441)
   t72 = (v5587 - v5585)
   t73 = concat(extract<63:8>(v5544), 0x1)
   t74 = concat(extract<63:8>(v5544), 0x0)
   t75 = (v5673 + v5585)
   t76 = (v5802 + v4322)
   t77 = (v5976 + v5463)
   t78 = (v6256 + v6208)
   t79 = (v7753 ^ v7751)
   t80 = (v7755 * v7751)
   t81 = (v7766 >> 0x3c)
   t82 = (v7775 >> 0x20)
   t83 = (v7777 >> (zext<64>(extract<7:0>(v7768)) & 0x3f))
   t84 = (v7784 ^ v7762)
   t85 = (v7800 ^ v7798)
   t86 = (v7802 * v7798)
   t87 = (v7813 >> 0x3c)
   t88 = (v7822 >> 0x20)
   t89 = (v7824 >> (zext<64>(extract<7:0>(v7815)) & 0x3f))
   t90 = (v7791 * v7751)
   t91 = (v7831 ^ v7809)
   t92 = (v7842 * v7798)
   t93 = (v7849 ^ v7838)
   t94 = (v7862 ^ v7860)
   t95 = (v7864 * v7860)
   t96 = (v7875 >> 0x3c)
   t97 = (v7884 >> 0x20)
   t98 = (v7886 >> (zext<64>(extract<7:0>(v7877)) & 0x3f))
   t99 = (v7900 + v7853)
  t100 = (v7893 ^ v7871)
  t101 = (v7910 * v7860)
  t102 = (v7917 ^ v7838)
  t103 = (v7928 ^ v7921)
  t104 = (v7939 ^ v7937)
  t105 = (v7941 * v7937)
  t106 = (v7952 >> 0x3c)
  t107 = (v7961 >> 0x20)
  t108 = (v7963 >> (zext<64>(extract<7:0>(v7954)) & 0x3f))
  t109 = (v7970 ^ v7948)
  t110 = (v7977 * v7937)
  t111 = (v7984 ^ v7838)
  t112 = (v7995 ^ v7988)
  t113 = (v7997 | v7930)
  t114 = concat(0x0, ((v8016 == 1) ? 0x1 : 0x0))
  t115 = (v8022 ^ v8020)
  t116 = (v8024 * v8020)
  t117 = (v8035 >> 0x3c)
  t118 = (v8044 >> 0x20)
  t119 = (v8046 >> (zext<64>(extract<7:0>(v8037)) & 0x3f))
  t120 = (v8053 ^ v8031)
  t121 = (v8077 * v8020)
  t122 = (v8084 ^ v7838)
  t123 = concat(0x0, ((v8110 == 1) ? 0x1 : 0x0))
  t124 = (v8145 ^ v8143)
  t125 = (v8147 * v8143)
  t126 = (v8158 >> 0x3c)
  t127 = (v8167 >> 0x20)
  t128 = (v8169 >> (zext<64>(extract<7:0>(v8160)) & 0x3f))
  t129 = zext<?>(v8196)
  t130 = (v8176 ^ v8154)
  t131 = (v8215 * v8143)
  t132 = (v8228 ^ v8226)
  t133 = (v8230 * v8226)
  t134 = (v8241 >> 0x3c)
  t135 = (v8250 >> 0x20)
  t136 = (v8252 >> (zext<64>(extract<7:0>(v8243)) & 0x3f))
  t137 = (v8259 ^ v8237)
  t138 = (v8266 * v8226)
  t139 = (v8273 ^ v8222)
  t140 = (v8286 ^ v8284)
  t141 = (v8288 * v8284)
  t142 = (v8299 >> 0x3c)
  t143 = (v8308 >> 0x20)
  t144 = (v8310 >> (zext<64>(extract<7:0>(v8301)) & 0x3f))
  t145 = (v8324 ^ v8277)
  t146 = (v8317 ^ v8295)
  t147 = (v8333 * v8284)
  t148 = (v8340 ^ v8222)
  t149 = (v8351 ^ v8344)
  t150 = (v7902 * v8197)
  t151 = (v8399 - v8360)
  t152 = (v8353 | v8326)
  t153 = concat(extract<63:8>(v8413), ((v8418 == 1) ? 0x1 : 0x0))
  t154 = (v8424 ^ v8422)
  t155 = (v8426 * v8422)
  t156 = (v8437 >> 0x3c)
  t157 = (v8446 >> 0x20)
  t158 = (v8448 >> (zext<64>(extract<7:0>(v8439)) & 0x3f))
  t159 = (v8455 ^ v8433)
  t160 = (v8462 * v8422)
  t161 = concat(0x0, (0x1 & ((v8418 == 1) ? 0x1 : 0x0)))
  t162 = (v8469 ^ v8222)
  t163 = concat(0x0, ((v8504 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v8511)
  t165 = (v7463 ^ v8514)
  t166 = (v8516 * v8514)
  t167 = (v8527 >> 0x3c)
  t168 = (v8536 >> 0x20)
  t169 = (v8538 >> (zext<64>(extract<7:0>(v8529)) & 0x3f))
  t170 = zext<?>(v8552)
  t171 = (v8545 ^ v8523)
  t172 = (v8571 * v8514)
  t173 = (v8578 ^ v8222)
  t174 = (v8409 + v8360)
  t175 = (v8608 - v8600)
  t176 = (v8618 + v8610)
  t177 = (v8620 * v8553)
  t178 = (v8628 + v8600)
  t179 = (v8851 - v8632)
  t180 = (v9044 - v8632)
  t181 = (v9051 - v8878)
  t182 = (v9078 + v9059)
  t183 = (v9290 + v8632)
  t184 = (v9300 - v9292)
  t185 = zext<?>(v9457)
  t186 = zext<?>(v9467)
  t187 = zext<?>(v9485)
  t188 = zext<?>(v9513)
  t189 = (v9477 * v9521)
  t190 = (v9620 - v8632)
  t191 = (v9622 - v8878)
  t192 = (v9654 + v9646)
  t193 = (v9292 + v7437)
  t194 = (v9800 * v9802)
  t195 = (v9724 - v9804)
  t196 = (v9758 - v9804)
  t197 = (v9792 - v9804)
  t198 = (v9804 + v9816)
  t199 = (v9820 - v9816)
  t200 = (v9828 - v9816)
  t201 = (v9802 - v9836)
  t202 = (v9868 * v9455)
  t203 = (v9844 - v9870)
  t204 = (v9852 - v9870)
  t205 = (v9870 + v9882)
  t206 = (v9886 - v9882)
  t207 = (v9910 + v9836)
  t208 = (v9860 - v9894)
  t209 = (v9912 + v9894)
  t210 = (v9988 + v9986)
  t211 = (v10012 + v9714)
  t212 = (v10014 + 0xfffffffffff18820)
  t213 = (v9504 * v10139)
  t214 = -(v10147)
  t215 = (v10269 - v10147)
  t216 = (v10340 * v10342)
  t217 = (v10330 + v10344)
  t218 = (v10360 - v10348)
  t219 = (v10375 + v10367)
  t220 = (v10344 + v10385)
  t221 = (v10332 - v10389)
  t222 = (v10405 * v8553)
  t223 = (v10413 - v10348)
  t224 = (v10420 - v10385)
  t225 = (v10428 - v10407)
  t226 = (v10444 + v10436)
  t227 = (v10348 + v10385)
  t228 = (v10407 + v10456)
  t229 = (v10460 + v10462)
  t230 = (v10397 - v10462)
  t231 = (v10482 - v10348)
  t232 = (v10489 - v10385)
  t233 = (v10497 - v10407)
  t234 = (v10505 - v10456)
  t235 = (v10537 + v10529)
  t236 = (v9613 - v10608)
  t237 = (v10618 + v10610)
  t238 = (v10628 * v10342)
  t239 = (v10634 + v10630)
  t240 = (v10630 - v10644)
  t241 = (v10648 + v10656)
  t242 = (v10658 * v8553)
  t243 = (v10648 - v10660)
  t244 = (v10672 + v10664)
  t245 = (v10664 - v10682)
  t246 = (v10694 + v10686)
  t247 = (v10716 + v10708)
  t248 = (v10730 + v10656)
  t249 = (v10761 * v10763)
  t250 = (v10798 * v9521)
  t251 = (v10829 + v7437)
  t252 = (v10839 + v10831)
  t253 = (v10868 * v10342)
  t254 = (v10870 + v6382)
  t255 = (v10874 + v10644)
  t256 = (v10882 + v10660)
  t257 = (v10890 + v10682)
  t258 = (v10930 + v10922)
  t259 = (v10932 + v10022)
  t260 = (v11114 * v11112)
  t261 = (v11120 >> 0x20)
  t262 = (v11129 >> 0x3c)
  t263 = (v11122 >> (zext<64>(extract<7:0>(v11131)) & 0x3f))
  t264 = (v11138 ^ v11116)
  t265 = (v11147 * v11112)
  t266 = (v11154 ^ v11108)
  t267 = (v11110 << 0x30)
  t268 = (v11165 | v11004)
  t269 = (v11179 * v11158)
  t270 = -(v11181)
  t271 = (v11197 * v11158)
  t272 = (v11203 ^ v11108)
  t273 = (v11205 ^ v11199)
  t274 = (v11219 * v11158)
  t275 = (v11225 - v11221)
  t276 = extract<63:56>(v2048)
  t277 = extract<55:48>(v2048)
  t278 = extract<47:40>(v2048)
  t279 = extract<39:32>(v2048)
  t280 = extract<31:24>(v2048)
  t281 = extract<23:16>(v2048)
  t282 = extract<15:8>(v2048)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2054)
  t291 = extract<55:48>(v2054)
  t292 = extract<47:40>(v2054)
  t293 = extract<39:32>(v2054)
  t294 = extract<31:24>(v2054)
  t295 = extract<23:16>(v2054)
  t296 = extract<15:8>(v2054)
  t297 = extract<63:56>(v2058)
  t298 = extract<55:48>(v2058)
  t299 = extract<47:40>(v2058)
  t300 = extract<39:32>(v2058)
  t301 = extract<31:24>(v2058)
  t302 = extract<23:16>(v2058)
  t303 = extract<15:8>(v2058)
  t304 = extract<63:56>(v2056)
  t305 = extract<55:48>(v2056)
  t306 = extract<47:40>(v2056)
  t307 = extract<39:32>(v2056)
  t308 = extract<31:24>(v2056)
  t309 = extract<23:16>(v2056)
  t310 = extract<15:8>(v2056)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2053)
  t319 = extract<55:48>(v2053)
  t320 = extract<47:40>(v2053)
  t321 = extract<39:32>(v2053)
  t322 = extract<31:24>(v2053)
  t323 = extract<23:16>(v2053)
  t324 = extract<15:8>(v2053)
  t325 = extract<63:56>(v2055)
  t326 = extract<55:48>(v2055)
  t327 = extract<47:40>(v2055)
  t328 = extract<39:32>(v2055)
  t329 = extract<31:24>(v2055)
  t330 = extract<23:16>(v2055)
  t331 = extract<15:8>(v2055)
  t332 = extract<63:56>(v2057)
  t333 = extract<55:48>(v2057)
  t334 = extract<47:40>(v2057)
  t335 = extract<39:32>(v2057)
  t336 = extract<31:24>(v2057)
  t337 = extract<23:16>(v2057)
  t338 = extract<15:8>(v2057)
  t339 = extract<63:56>(v2403)
  t340 = extract<55:48>(v2403)
  t341 = extract<47:40>(v2403)
  t342 = extract<39:32>(v2403)
  t343 = extract<31:24>(v2403)
  t344 = extract<23:16>(v2403)
  t345 = extract<15:8>(v2403)
  t346 = extract<63:56>(v2059)
  t347 = extract<55:48>(v2059)
  t348 = extract<47:40>(v2059)
  t349 = extract<39:32>(v2059)
  t350 = extract<31:24>(v2059)
  t351 = extract<23:16>(v2059)
  t352 = extract<15:8>(v2059)
  t353 = extract<63:56>(v2049)
  t354 = extract<55:48>(v2049)
  t355 = extract<47:40>(v2049)
  t356 = extract<39:32>(v2049)
  t357 = extract<31:24>(v2049)
  t358 = extract<23:16>(v2049)
  t359 = extract<15:8>(v2049)
  t360 = (v3857 - v3864)
  t361 = (extract<31:0>(v3896) & extract<31:0>(v3806))
  t362 = extract<63:56>(v4322)
  t363 = extract<55:48>(v4322)
  t364 = extract<47:40>(v4322)
  t365 = extract<39:32>(v4322)
  t366 = extract<31:24>(v4322)
  t367 = extract<23:16>(v4322)
  t368 = extract<15:8>(v4322)
  t369 = extract<31:0>(v4597)
  t370 = extract<63:56>(v4640)
  t371 = extract<55:48>(v4640)
  t372 = extract<47:40>(v4640)
  t373 = extract<39:32>(v4640)
  t374 = extract<31:24>(v4640)
  t375 = extract<23:16>(v4640)
  t376 = extract<15:8>(v4640)
  t377 = extract<63:56>(v4923)
  t378 = extract<55:48>(v4923)
  t379 = extract<47:40>(v4923)
  t380 = extract<39:32>(v4923)
  t381 = extract<31:24>(v4923)
  t382 = extract<23:16>(v4923)
  t383 = extract<15:8>(v4923)
  t384 = extract<63:56>(v5162)
  t385 = extract<55:48>(v5162)
  t386 = extract<47:40>(v5162)
  t387 = extract<39:32>(v5162)
  t388 = extract<31:24>(v5162)
  t389 = extract<23:16>(v5162)
  t390 = extract<15:8>(v5162)
  t391 = extract<63:56>(v5463)
  t392 = extract<55:48>(v5463)
  t393 = extract<47:40>(v5463)
  t394 = extract<39:32>(v5463)
  t395 = extract<31:24>(v5463)
  t396 = extract<23:16>(v5463)
  t397 = extract<15:8>(v5463)
  t398 = extract<63:56>(v5544)
  t399 = extract<55:48>(v5544)
  t400 = extract<47:40>(v5544)
  t401 = extract<39:32>(v5544)
  t402 = extract<31:24>(v5544)
  t403 = extract<23:16>(v5544)
  t404 = extract<15:8>(v5544)
  t405 = extract<63:56>(v5677)
  t406 = extract<55:48>(v5677)
  t407 = extract<47:40>(v5677)
  t408 = extract<39:32>(v5677)
  t409 = extract<31:24>(v5677)
  t410 = extract<23:16>(v5677)
  t411 = extract<15:8>(v5677)
  t412 = extract<63:56>(v5810)
  t413 = extract<55:48>(v5810)
  t414 = extract<47:40>(v5810)
  t415 = extract<39:32>(v5810)
  t416 = extract<31:24>(v5810)
  t417 = extract<23:16>(v5810)
  t418 = extract<15:8>(v5810)
  t419 = extract<63:56>(v6000)
  t420 = extract<55:48>(v6000)
  t421 = extract<47:40>(v6000)
  t422 = extract<39:32>(v6000)
  t423 = extract<31:24>(v6000)
  t424 = extract<23:16>(v6000)
  t425 = extract<15:8>(v6000)
  t426 = extract<63:56>(v6258)
  t427 = extract<55:48>(v6258)
  t428 = extract<47:40>(v6258)
  t429 = extract<39:32>(v6258)
  t430 = extract<31:24>(v6258)
  t431 = extract<23:16>(v6258)
  t432 = extract<15:8>(v6258)
  t433 = extract<63:56>(v7437)
  t434 = extract<55:48>(v7437)
  t435 = extract<47:40>(v7437)
  t436 = extract<39:32>(v7437)
  t437 = extract<31:24>(v7437)
  t438 = extract<23:16>(v7437)
  t439 = extract<15:8>(v7437)
  t440 = extract<63:56>(v7450)
  t441 = extract<55:48>(v7450)
  t442 = extract<47:40>(v7450)
  t443 = extract<39:32>(v7450)
  t444 = extract<31:24>(v7450)
  t445 = extract<23:16>(v7450)
  t446 = extract<15:8>(v7450)
  t447 = extract<63:56>(v7465)
  t448 = extract<55:48>(v7465)
  t449 = extract<47:40>(v7465)
  t450 = extract<39:32>(v7465)
  t451 = extract<31:24>(v7465)
  t452 = extract<23:16>(v7465)
  t453 = extract<15:8>(v7465)
  t454 = extract<63:56>(v7478)
  t455 = extract<55:48>(v7478)
  t456 = extract<47:40>(v7478)
  t457 = extract<39:32>(v7478)
  t458 = extract<31:24>(v7478)
  t459 = extract<23:16>(v7478)
  t460 = extract<15:8>(v7478)
  t461 = extract<63:56>(v7491)
  t462 = extract<55:48>(v7491)
  t463 = extract<47:40>(v7491)
  t464 = extract<39:32>(v7491)
  t465 = extract<31:24>(v7491)
  t466 = extract<23:16>(v7491)
  t467 = extract<15:8>(v7491)
  t468 = extract<31:24>(v7463)
  t469 = extract<23:16>(v7463)
  t470 = extract<15:8>(v7463)
  t471 = extract<7:0>(v7463)
  t472 = extract<31:0>(v7463)
  t473 = (v8088 - v8095)
  t474 = (extract<31:0>(v8141) & extract<31:0>(v8018))
  t475 = extract<63:56>(v8197)
  t476 = extract<55:48>(v8197)
  t477 = extract<47:40>(v8197)
  t478 = extract<39:32>(v8197)
  t479 = extract<31:24>(v8196)
  t480 = extract<23:16>(v8196)
  t481 = extract<15:8>(v8196)
  t482 = (v8482 - v8489)
  t483 = (0x1 & ((v8418 == 1) ? 0x1 : 0x0))
  t484 = zext<?>(v8510)
  t485 = (extract<31:0>(v8508) & v8511)
  t486 = extract<63:56>(v8553)
  t487 = extract<55:48>(v8553)
  t488 = extract<47:40>(v8553)
  t489 = extract<39:32>(v8553)
  t490 = extract<31:24>(v8552)
  t491 = extract<23:16>(v8552)
  t492 = extract<15:8>(v8552)
  t493 = extract<63:56>(v8582)
  t494 = extract<55:48>(v8582)
  t495 = extract<47:40>(v8582)
  t496 = extract<39:32>(v8582)
  t497 = extract<31:24>(v8582)
  t498 = extract<23:16>(v8582)
  t499 = extract<15:8>(v8582)
  t500 = extract<63:56>(v8878)
  t501 = extract<55:48>(v8878)
  t502 = extract<47:40>(v8878)
  t503 = extract<39:32>(v8878)
  t504 = extract<31:24>(v8878)
  t505 = extract<23:16>(v8878)
  t506 = extract<15:8>(v8878)
  t507 = (0xf2 | v8552)
  t508 = (0xf2 & v9457)
  t509 = (v9467 & 0x1)
  t510 = (0xf3 & v9485)
  t511 = extract<63:56>(v9521)
  t512 = extract<55:48>(v9521)
  t513 = extract<47:40>(v9521)
  t514 = extract<39:32>(v9521)
  t515 = extract<31:24>(v9513)
  t516 = extract<23:16>(v9513)
  t517 = extract<15:8>(v9513)
  t518 = extract<63:56>(v9545)
  t519 = extract<55:48>(v9545)
  t520 = extract<47:40>(v9545)
  t521 = extract<39:32>(v9545)
  t522 = extract<31:24>(v9545)
  t523 = extract<23:16>(v9545)
  t524 = extract<15:8>(v9545)
  t525 = extract<63:56>(v10022)
  t526 = extract<55:48>(v10022)
  t527 = extract<47:40>(v10022)
  t528 = extract<39:32>(v10022)
  t529 = extract<31:24>(v10022)
  t530 = extract<23:16>(v10022)
  t531 = extract<15:8>(v10022)
  t532 = extract<63:56>(v10004)
  t533 = extract<55:48>(v10004)
  t534 = extract<47:40>(v10004)
  t535 = extract<39:32>(v10004)
  t536 = extract<31:24>(v10004)
  t537 = extract<23:16>(v10004)
  t538 = extract<15:8>(v10004)
  t539 = extract<63:56>(v10065)
  t540 = extract<55:48>(v10065)
  t541 = extract<47:40>(v10065)
  t542 = extract<39:32>(v10065)
  t543 = extract<31:24>(v10065)
  t544 = extract<23:16>(v10065)
  t545 = extract<15:8>(v10065)
  t546 = extract<63:56>(v10307)
  t547 = extract<55:48>(v10307)
  t548 = extract<47:40>(v10307)
  t549 = extract<39:32>(v10307)
  t550 = extract<31:24>(v10307)
  t551 = extract<23:16>(v10307)
  t552 = extract<15:8>(v10307)
  t553 = extract<63:56>(v10589)
  t554 = extract<55:48>(v10589)
  t555 = extract<47:40>(v10589)
  t556 = extract<39:32>(v10589)
  t557 = extract<31:24>(v10589)
  t558 = extract<23:16>(v10589)
  t559 = extract<15:8>(v10589)
  t560 = extract<63:56>(v10773)
  t561 = extract<55:48>(v10773)
  t562 = extract<47:40>(v10773)
  t563 = extract<39:32>(v10773)
  t564 = extract<31:24>(v10773)
  t565 = extract<23:16>(v10773)
  t566 = extract<15:8>(v10773)
  t567 = extract<63:56>(v10810)
  t568 = extract<55:48>(v10810)
  t569 = extract<47:40>(v10810)
  t570 = extract<39:32>(v10810)
  t571 = extract<31:24>(v10810)
  t572 = extract<23:16>(v10810)
  t573 = extract<15:8>(v10810)
  t574 = extract<63:56>(v10849)
  t575 = extract<55:48>(v10849)
  t576 = extract<47:40>(v10849)
  t577 = extract<39:32>(v10849)
  t578 = extract<31:24>(v10849)
  t579 = extract<23:16>(v10849)
  t580 = extract<15:8>(v10849)
  t581 = extract<63:56>(v10986)
  t582 = extract<55:48>(v10986)
  t583 = extract<47:40>(v10986)
  t584 = extract<39:32>(v10986)
  t585 = extract<31:24>(v10986)
  t586 = extract<23:16>(v10986)
  t587 = extract<15:8>(v10986)
  t588 = extract<63:56>(v10994)
  t589 = extract<55:48>(v10994)
  t590 = extract<47:40>(v10994)
  t591 = extract<39:32>(v10994)
  t592 = extract<31:24>(v10994)
  t593 = extract<23:16>(v10994)
  t594 = extract<15:8>(v10994)
  t595 = extract<63:56>(v11026)
  t596 = extract<55:48>(v11026)
  t597 = extract<47:40>(v11026)
  t598 = extract<39:32>(v11026)
  t599 = extract<31:24>(v11026)
  t600 = extract<23:16>(v11026)
  t601 = extract<15:8>(v11026)
  t602 = extract<63:56>(v11024)
  t603 = extract<55:48>(v11024)
  t604 = extract<47:40>(v11024)
  t605 = extract<39:32>(v11024)
  t606 = extract<31:24>(v11024)
  t607 = extract<23:16>(v11024)
  t608 = extract<15:8>(v11024)
  t609 = extract<7:0>(v11172)
  t610 = (0x2 * extract<7:0>(v11172))
  t611 = (0x3 * extract<7:0>(v11172))
  t612 = (0x4 * extract<7:0>(v11172))
  t613 = (0x5 * extract<7:0>(v11172))
  t614 = (0x6 * extract<7:0>(v11172))
  t615 = (0x7 * extract<7:0>(v11172))
  t616 = (0x8 * extract<7:0>(v11172))
  t617 = (0x9 * extract<7:0>(v11172))
  t618 = (0xa * extract<7:0>(v11172))
  t619 = (0xb * extract<7:0>(v11172))
  t620 = (0xc * extract<7:0>(v11172))
  t621 = (0xd * extract<7:0>(v11172))
  t622 = (0xe * extract<7:0>(v11172))
  t623 = (0xf * extract<7:0>(v11172))
  t624 = (0x10 * extract<7:0>(v11172))
  t625 = (0x11 * extract<7:0>(v11172))
  t626 = (0x12 * extract<7:0>(v11172))
  t627 = (0x13 * extract<7:0>(v11172))
  t628 = (0x14 * extract<7:0>(v11172))
  t629 = (0x15 * extract<7:0>(v11172))
  t630 = (0x16 * extract<7:0>(v11172))
  t631 = (0x17 * extract<7:0>(v11172))
  t632 = (0x18 * extract<7:0>(v11172))
  t633 = (0x19 * extract<7:0>(v11172))
  t634 = (0x1a * extract<7:0>(v11172))
  t635 = (0x1b * extract<7:0>(v11172))
  t636 = (0x1c * extract<7:0>(v11172))
  t637 = (0x1d * extract<7:0>(v11172))
  t638 = (0x1e * extract<7:0>(v11172))
  t639 = (0x1f * extract<7:0>(v11172))
  t640 = (0x20 * extract<7:0>(v11172))
  t641 = (0x21 * extract<7:0>(v11172))
  t642 = (0x22 * extract<7:0>(v11172))
  t643 = (0x23 * extract<7:0>(v11172))
  t644 = (0x24 * extract<7:0>(v11172))
  t645 = (0x25 * extract<7:0>(v11172))
  t646 = (0x26 * extract<7:0>(v11172))
  t647 = (0x27 * extract<7:0>(v11172))
  t648 = (0x28 * extract<7:0>(v11172))
  t649 = (0x29 * extract<7:0>(v11172))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422f30b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14169714b: mov rbp, rsp
    rbp = v2783;

    // 0x141697155: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14169715d: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141697165: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141697198: seta sil
    rsi = t1;

    // 0x1416971e2: mov rsi, rdx
    rsi = v2916;

    // 0x1416971f5: imul rdi, rcx
    rdi = v2936;

    // 0x141697220: imul rsi, rcx
    rsi = v2994;

    // 0x14169723e: mov rsi, r8
    rsi = v2807;

    // 0x14169724f: mov rax, rsi
    rax = v3044;

    // 0x141697255: mov rdi, rax
    rdi = v3055;

    // 0x141697260: mov rax, r8
    rax = v2807;

    // 0x141697278: mov rax, rcx
    rax = v3035;

    // 0x141697281: add rax, rdi
    rax = v3060;

    // 0x1416972b1: mov r9, rax
    r9 = v3119;

    // 0x1416972b8: mov rdi, rax
    rdi = v3119;

    // 0x1416972ff: mov r14, rax
    r14 = v3119;

    // 0x141697312: mov r13, r12
    r13 = v2673;

    // 0x141697354: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x14169735b: mov r11, r13
    r11 = v3357;

    // 0x14169737a: mov r9, rsi
    r9 = v3512;

    // 0x141697387: mov r8, rax
    r8 = v3475;

    // 0x14169738a: xor r8, rdi
    r8 = t2;

    // 0x14169738d: imul r8, rdi
    r8 = t3;

    // 0x141697391: mov rcx, r8
    rcx = v3532;

    // 0x141697394: shr rcx, 0x3c
    rcx = t4;

    // 0x141697398: mov rsi, r8
    rsi = v3532;

    // 0x14169739b: shr rsi, 0x20
    rsi = t5;

    // 0x14169739f: shr rsi, cl
    rsi = t6;

    // 0x1416973a9: xor rsi, r8
    rsi = t7;

    // 0x1416973ac: imul rsi, rdi
    rsi = t8;

    // 0x1416973ba: mov rdi, rax
    rdi = v3475;

    // 0x1416973bd: xor rdi, rdx
    rdi = t9;

    // 0x1416973c0: imul rdi, rdx
    rdi = t10;

    // 0x1416973c4: mov rcx, rdi
    rcx = v3601;

    // 0x1416973c7: shr rcx, 0x3c
    rcx = t11;

    // 0x1416973cb: mov r8, rdi
    r8 = v3601;

    // 0x1416973ce: shr r8, 0x20
    r8 = t12;

    // 0x1416973d2: shr r8, cl
    r8 = t13;

    // 0x1416973d5: xor r8, rdi
    r8 = t14;

    // 0x1416973d8: imul r8, rdx
    r8 = t15;

    // 0x1416973dc: xor r8, rsi
    r8 = t16;

    // 0x1416973e9: add rdx, r8
    rdx = t17;

    // 0x1416973f6: mov r9, rax
    r9 = v3475;

    // 0x1416973f9: xor r9, r8
    r9 = t18;

    // 0x1416973fc: imul r9, r8
    r9 = t19;

    // 0x141697400: mov rcx, r9
    rcx = v3669;

    // 0x141697403: shr rcx, 0x3c
    rcx = t20;

    // 0x141697407: mov rdi, r9
    rdi = v3669;

    // 0x14169740a: shr rdi, 0x20
    rdi = t21;

    // 0x14169740e: shr rdi, cl
    rdi = t22;

    // 0x141697411: xor rdi, r9
    rdi = t23;

    // 0x141697414: imul rdi, r8
    rdi = t24;

    // 0x141697418: xor rdi, rsi
    rdi = t25;

    // 0x141697425: mov r9, rax
    r9 = v3475;

    // 0x141697428: xor r9, r8
    r9 = t26;

    // 0x14169742b: imul r9, r8
    r9 = t27;

    // 0x14169742f: mov rcx, r9
    rcx = v3727;

    // 0x141697432: shr rcx, 0x3c
    rcx = t28;

    // 0x141697436: mov r10, r9
    r10 = v3727;

    // 0x141697439: shr r10, 0x20
    r10 = t29;

    // 0x14169743d: shr r10, cl
    r10 = t30;

    // 0x14169744a: xor rcx, rdi
    rcx = t31;

    // 0x14169744d: xor r10, r9
    r10 = t32;

    // 0x141697450: imul r10, r8
    r10 = t33;

    // 0x141697454: xor r10, rsi
    r10 = t34;

    // 0x141697461: xor r8, r10
    r8 = t35;

    // 0x141697466: or r8, rcx
    r8 = t36;

    // 0x141697469: sete dil
    rdi = t37;

    // 0x141697477: xor rax, r8
    rax = t38;

    // 0x14169747a: imul rax, r8
    rax = t39;

    // 0x14169747e: mov rcx, rax
    rcx = v3817;

    // 0x141697481: shr rcx, 0x3c
    rcx = t40;

    // 0x141697485: mov r9, rax
    r9 = v3817;

    // 0x141697488: shr r9, 0x20
    r9 = t41;

    // 0x14169748c: shr r9, cl
    r9 = t42;

    // 0x14169748f: xor r9, rax
    r9 = t43;

    // 0x141697492: imul r9, r8
    r9 = t44;

    // 0x141697496: xor r9, rsi
    r9 = t45;

    // 0x1416974a9: mov r14, r11
    r14 = v3477;

    // 0x1416974b4: sete r13b
    r13 = t46;

    // 0x1416974c2: mov r8, r12
    r8 = v3894;

    // 0x1416974cc: mov rcx, r8
    rcx = v3909;

    // 0x1416974d3: mov rsi, r8
    rsi = v3909;

    // 0x1416974dd: and r13d, edi
    r13 = t47;

    // 0x1416974e0: imul r13, rdx
    r13 = t48;

    // 0x1416974f5: mov rdi, r12
    rdi = v3894;

    // 0x1416974ff: mov rcx, rdi
    rcx = v3972;

    // 0x141697506: mov rax, rdi
    rax = v3972;

    // 0x141697524: mov rdi, r12
    rdi = v3894;

    // 0x14169752e: mov rcx, rdi
    rcx = v4030;

    // 0x141697535: mov r8, rdi
    r8 = v4030;

    // 0x14169753c: shr r8, cl
    r8 = v4045;

    // 0x141697563: mov r15, qword ptr [rbp - 0x40]
    r15 = v2809;

    // 0x141697581: sub r8, r13
    r8 = t49;

    // 0x141697584: add r8, 0x5543a
    r8 = t50;

    // 0x14169758b: imul r8, rsi
    r8 = v4129;

    // 0x14169759f: mov rdi, r12
    rdi = v3894;

    // 0x1416975a9: mov rcx, rdi
    rcx = v4161;

    // 0x1416975b0: mov r9, rdi
    r9 = v4161;

    // 0x1416975e0: mov r11, rdx
    r11 = v4231;

    // 0x1416975f1: mov rdi, r12
    rdi = v3894;

    // 0x1416975fb: mov rcx, rdi
    rcx = v4262;

    // 0x141697602: mov rdx, rdi
    rdx = v4262;

    // 0x141697616: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x141697620: add rax, r13
    rax = t51;

    // 0x141697627: add r13, r8
    r13 = t52;

    // 0x14169762a: sub rdx, r13
    rdx = t53;

    // 0x141697637: mov r9, qword ptr [rbp - 0x48]
    r9 = v2807;

    // 0x14169763b: mov rdi, r9
    rdi = v4359;

    // 0x14169763e: xor rdi, rsi
    rdi = v4357;

    // 0x141697645: mov rcx, rdi
    rcx = v4370;

    // 0x14169764c: mov rax, rdi
    rax = v4370;

    // 0x141697660: add rbx, rdx
    rbx = t54;

    // 0x141697674: mov rsi, r9
    rsi = v4359;

    // 0x141697677: xor rsi, rdx
    rsi = v4420;

    // 0x14169767e: mov rcx, rsi
    rcx = v4431;

    // 0x141697685: mov rdi, rsi
    rdi = v4431;

    // 0x1416976a6: mov r14, rcx
    r14 = v4480;

    // 0x1416976ba: mov rsi, r9
    rsi = v4359;

    // 0x1416976bd: xor rsi, rdx
    rsi = v4500;

    // 0x1416976c4: mov rcx, rsi
    rcx = v4511;

    // 0x1416976cb: mov rdi, rsi
    rdi = v4511;

    // 0x1416976ec: mov rdx, rcx
    rdx = v4560;

    // 0x1416976f6: mov rsi, rbx
    rsi = v4401;

    // 0x141697704: mov bl, byte ptr [rbp - 0x10]
    rbx = t55;

    // 0x141697707: mov ecx, ebx
    rcx = t56;

    // 0x141697709: and cl, r15b
    rcx = t57;

    // 0x14169770c: add r13, rsi
    r13 = v4341;

    // 0x141697719: sub r10, r13
    r10 = t58;

    // 0x141697723: imul r10, rcx
    r10 = v4619;

    // 0x141697727: mov rcx, r14
    rcx = v4487;

    // 0x14169773a: mov r14, r9
    r14 = v4359;

    // 0x14169773d: mov rdi, r9
    rdi = v4359;

    // 0x141697740: xor rdi, rsi
    rdi = v4655;

    // 0x141697747: mov rcx, rdi
    rcx = v4668;

    // 0x14169774e: mov r9, rdi
    r9 = v4668;

    // 0x141697783: mov r11, rsi
    r11 = v4748;

    // 0x141697797: mov rsi, r14
    rsi = v4657;

    // 0x14169779a: xor rsi, rdx
    rsi = v4768;

    // 0x1416977a1: mov rcx, rsi
    rcx = v4779;

    // 0x1416977a8: mov rdi, rsi
    rdi = v4779;

    // 0x1416977bc: sub rdi, r13
    rdi = t59;

    // 0x1416977c3: sub rdi, r10
    rdi = t60;

    // 0x1416977d0: add r9, rdi
    r9 = t61;

    // 0x1416977f6: mov r11, r12
    r11 = v3894;

    // 0x141697800: mov rcx, r11
    rcx = v4894;

    // 0x141697807: mov rax, r11
    rax = v4894;

    // 0x141697811: lea rcx, [r10 + r9]
    rcx = v4640;

    // 0x141697819: add rcx, r13
    rcx = t62;

    // 0x141697826: sub rdi, rcx
    rdi = t63;

    // 0x14169783a: mov rbx, r12
    rbx = v3894;

    // 0x141697844: mov rcx, rbx
    rcx = v4976;

    // 0x14169784b: mov rdx, rbx
    rdx = v4976;

    // 0x141697869: mov r10, r12
    r10 = v3894;

    // 0x141697873: mov rcx, r10
    rcx = v5034;

    // 0x14169787a: mov rbx, r10
    rbx = v5034;

    // 0x1416978bf: imul rdi, rsi
    rdi = v4946;

    // 0x1416978c6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3477;

    // 0x1416978ca: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1416978ce: mov rsi, qword ptr [rcx + 0xc0]
    rsi = v2390;

    // 0x1416978d9: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x1416978e4: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x1416978f9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2956;

    // 0x141697913: mov r15, r12
    r15 = v3894;

    // 0x14169791d: mov rcx, r15
    rcx = v5218;

    // 0x141697924: mov r14, r15
    r14 = v5218;

    // 0x141697938: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3014;

    // 0x14169793f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3561;

    // 0x14169797f: mov rcx, r12
    rcx = v5326;

    // 0x141697986: mov r11, r12
    r11 = v5326;

    // 0x14169799a: mov rax, r11
    rax = v5366;

    // 0x14169799d: sub rax, r13
    rax = t64;

    // 0x1416979a0: sub rax, qword ptr [rbp - 0x68]
    rax = t65;

    // 0x1416979a4: sub rax, r9
    rax = v5383;

    // 0x1416979a7: sub rax, rdi
    rax = t66;

    // 0x1416979b4: add r9, rax
    r9 = t67;

    // 0x1416979b7: add r8, qword ptr [rbp - 0x38]
    r8 = t68;

    // 0x1416979bb: add r8, qword ptr [rbp - 0x90]
    r8 = v5417;

    // 0x1416979c2: add r8, qword ptr [rbp - 0x78]
    r8 = t69;

    // 0x1416979c6: add r8, rdi
    r8 = t70;

    // 0x1416979d3: add r14, r8
    r14 = t71;

    // 0x1416979da: add r14, r9
    r14 = v5451;

    // 0x1416979e8: or r8, qword ptr [rbp - 0xc0]
    r8 = v2892;

    // 0x1416979ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5192;

    // 0x1416979f3: sub rdx, rcx
    rdx = v5147;

    // 0x1416979f6: mov rdi, rsi
    rdi = v5310;

    // 0x1416979f9: mov r15, qword ptr [rbp - 0x58]
    r15 = v5121;

    // 0x1416979fd: or rdi, r15
    rdi = v5501;

    // 0x141697a00: or r8, qword ptr [rbp - 0x28]
    r8 = v4627;

    // 0x141697a04: or r8, qword ptr [rbp - 0x30]
    r8 = v5510;

    // 0x141697a08: or r8, rdi
    r8 = v5517;

    // 0x141697a0b: mov r13, qword ptr [rbp - 0x88]
    r13 = v4748;

    // 0x141697a12: or r8, r13
    r8 = v5524;

    // 0x141697a15: imul rdx, r8
    rdx = v5491;

    // 0x141697a19: add rdx, rcx
    rdx = v5540;

    // 0x141697a1c: mov r9, qword ptr [rbp - 0x48]
    r9 = v2807;

    // 0x141697a20: mov r10, qword ptr [rbp - 0x50]
    r10 = v3561;

    // 0x141697a27: imul r9, r8
    r9 = v5556;

    // 0x141697a2e: mov r8, qword ptr [rbp - 0x10]
    r8 = v4724;

    // 0x141697a39: mov r10, qword ptr [rbp - 0x60]
    r10 = v5175;

    // 0x141697a3d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5162;

    // 0x141697a41: sub rcx, r10
    rcx = t72;

    // 0x141697a50: mov r12, qword ptr [rbp - 0x20]
    r12 = v3477;

    // 0x141697a65: setne dl
    rdx = t73;

    // 0x141697a68: or dl, bl
    rdx = t73;

    // 0x141697a6a: and dl, al
    rdx = t74;

    // 0x141697a6f: or rax, rdi
    rax = v5503;

    // 0x141697a72: imul rax, rcx
    rax = v5589;

    // 0x141697a76: add rax, r10
    rax = t75;

    // 0x141697a8f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4309;

    // 0x141697aa9: imul rdx, r15
    rdx = v5717;

    // 0x141697ab0: mov r8, rdi
    r8 = v5737;

    // 0x141697ad4: add rax, rdi
    rax = v5767;

    // 0x141697ae9: mov r11, qword ptr [rbp - 0x80]
    r11 = v5149;

    // 0x141697af0: add rax, qword ptr [rbp - 0x38]
    rax = t76;

    // 0x141697b06: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4106;

    // 0x141697b0d: imul rax, r9
    rax = v5829;

    // 0x141697b1b: imul r9, rdx
    r9 = v5837;

    // 0x141697b31: mov r8, r13
    r8 = v5531;

    // 0x141697b34: or r8, qword ptr [rbp - 0x28]
    r8 = v4627;

    // 0x141697b38: sub r9, rdx
    r9 = v5839;

    // 0x141697b48: imul rdi, r8
    rdi = v5876;

    // 0x141697b5c: imul r8, r15
    r8 = v5898;

    // 0x141697b63: mov r10, r9
    r10 = v5910;

    // 0x141697b7a: add rax, rdx
    rax = v5934;

    // 0x141697b83: add rax, r9
    rax = v5958;

    // 0x141697b93: add rdx, r14
    rdx = t77;

    // 0x141697b9d: pop rbp
    rbp = v2057;

    // 0x14280d2d3: mov rbp, rsp
    rbp = v6005;

    // 0x14280d2dd: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14280d2e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v5779;

    // 0x14280d301: mov rcx, rdx
    rcx = v6040;

    // 0x14280d304: mov r11, rdx
    r11 = v6040;

    // 0x14280d30a: mov rdx, rcx
    rdx = v6046;

    // 0x14280d357: mov r9, rdi
    r9 = v6126;

    // 0x14280d373: imul rdx, rsi
    rdx = v6066;

    // 0x14280d3b9: mov rdi, rdx
    rdi = v6229;

    // 0x14280d3c9: mov rcx, qword ptr [r12 + 8]
    rcx = v5544;

    // 0x14280d3ce: add rcx, rsi
    rcx = t78;

    // 0x14280d40c: add rdi, rcx
    rdi = v6325;

    // 0x14280d431: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14280d47a: mov rbx, r9
    rbx = v6128;

    // 0x14280d47d: imul r13, r9
    r13 = v6422;

    // 0x14280d4ca: imul rdx, r14
    rdx = v6514;

    // 0x14280d4f2: imul rcx, rbx
    rcx = v6590;

    // 0x14280d50c: mov r9, r11
    r9 = v6044;

    // 0x14280d50f: imul rdx, r14
    rdx = v6612;

    // 0x14280d55c: imul r11, rbx
    r11 = v6718;

    // 0x14280d5a6: imul rdi, rbx
    rdi = v6818;

    // 0x14280d5e1: imul rdi, r14
    rdi = v6865;

    // 0x14280d5fc: mov r9, rax
    r9 = v6934;

    // 0x14280d60c: imul rax, r14
    rax = v6946;

    // 0x14280d627: add r11, rcx
    r11 = v6976;

    // 0x14280d62a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v5568;

    // 0x14280d632: mov rsi, r8
    rsi = v6996;

    // 0x14280d643: mov rax, rsi
    rax = v7000;

    // 0x14280d649: mov rdi, rax
    rdi = v7011;

    // 0x14280d67e: mov rsi, rax
    rsi = v7069;

    // 0x14280d681: mov r8, rdx
    r8 = v7070;

    // 0x14280d68b: mov rax, qword ptr [rbp - 0x18]
    rax = v6569;

    // 0x14280d697: mov rax, qword ptr [rbp - 0x10]
    rax = v6671;

    // 0x14280d6ab: add rsi, rdi
    rsi = v7016;

    // 0x14280d6c5: mov r14, r12
    r14 = v5613;

    // 0x14280d6de: mov rdx, rsi
    rdx = v7146;

    // 0x14280d6eb: mov rcx, rsi
    rcx = v7146;

    // 0x14280d721: mov rax, rsi
    rax = v7146;

    // 0x14280d752: mov r8, qword ptr [r14]
    r8 = v5463;

    // 0x14280d759: mov r8, qword ptr [r14 + 0x30]
    r8 = v2050;

    // 0x14280d761: mov r10, qword ptr [r14 + 0x88]
    r10 = v2058;

    // 0x14280d768: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x14280d776: mov r8, qword ptr [r14 + 0x158]
    r8 = v2059;

    // 0x14280d784: mov r8, qword ptr [r14 + 0x170]
    r8 = v2049;

    // 0x14280d79c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6167;

    // 0x14280d7e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6382;

    // 0x14280d7ee: mov rdi, rdx
    rdi = v7580;

    // 0x14280d7f8: imul rax, qword ptr [rbp - 0x20]
    rax = v7629;

    // 0x14280d833: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7668;

    // 0x14280d850: add rsi, rax
    rsi = v7713;

    // 0x14280d85d: mov rdx, r10
    rdx = v7463;

    // 0x14280d860: xor rdx, rax
    rdx = t79;

    // 0x14280d863: imul rdx, rax
    rdx = t80;

    // 0x14280d867: mov rcx, rdx
    rcx = v7762;

    // 0x14280d86a: shr rcx, 0x3c
    rcx = t81;

    // 0x14280d86e: mov r9, rdx
    r9 = v7762;

    // 0x14280d871: shr r9, 0x20
    r9 = t82;

    // 0x14280d875: shr r9, cl
    r9 = t83;

    // 0x14280d878: xor r9, rdx
    r9 = t84;

    // 0x14280d885: mov r8, r10
    r8 = v7463;

    // 0x14280d888: xor r8, rdi
    r8 = t85;

    // 0x14280d88b: imul r8, rdi
    r8 = t86;

    // 0x14280d88f: mov rcx, r8
    rcx = v7809;

    // 0x14280d892: shr rcx, 0x3c
    rcx = t87;

    // 0x14280d896: mov rdx, r8
    rdx = v7809;

    // 0x14280d899: shr rdx, 0x20
    rdx = t88;

    // 0x14280d89d: shr rdx, cl
    rdx = t89;

    // 0x14280d8a0: imul r9, rax
    r9 = t90;

    // 0x14280d8a4: xor rdx, r8
    rdx = t91;

    // 0x14280d8a7: imul rdx, rdi
    rdx = t92;

    // 0x14280d8ab: xor rdx, r9
    rdx = t93;

    // 0x14280d8b8: mov r8, r10
    r8 = v7463;

    // 0x14280d8bb: xor r8, rdi
    r8 = t94;

    // 0x14280d8be: imul r8, rdi
    r8 = t95;

    // 0x14280d8c2: mov rcx, r8
    rcx = v7871;

    // 0x14280d8c5: shr rcx, 0x3c
    rcx = t96;

    // 0x14280d8c9: mov rbx, r8
    rbx = v7871;

    // 0x14280d8cc: shr rbx, 0x20
    rbx = t97;

    // 0x14280d8d0: shr rbx, cl
    rbx = t98;

    // 0x14280d8dd: add rax, rdx
    rax = t99;

    // 0x14280d8e0: xor rbx, r8
    rbx = t100;

    // 0x14280d8e3: imul rbx, rdi
    rbx = t101;

    // 0x14280d8e7: xor rbx, r9
    rbx = t102;

    // 0x14280d8f4: xor rdx, rbx
    rdx = t103;

    // 0x14280d901: mov r8, r10
    r8 = v7463;

    // 0x14280d904: xor r8, rdi
    r8 = t104;

    // 0x14280d907: imul r8, rdi
    r8 = t105;

    // 0x14280d90b: mov rcx, r8
    rcx = v7948;

    // 0x14280d90e: shr rcx, 0x3c
    rcx = t106;

    // 0x14280d912: mov rbx, r8
    rbx = v7948;

    // 0x14280d915: shr rbx, 0x20
    rbx = t107;

    // 0x14280d919: shr rbx, cl
    rbx = t108;

    // 0x14280d91c: xor rbx, r8
    rbx = t109;

    // 0x14280d91f: imul rbx, rdi
    rbx = t110;

    // 0x14280d923: xor rbx, r9
    rbx = t111;

    // 0x14280d930: xor rcx, rbx
    rcx = t112;

    // 0x14280d936: or rcx, rdx
    rcx = t113;

    // 0x14280d939: sete r12b
    r12 = t114;

    // 0x14280d947: mov rdi, r10
    rdi = v7463;

    // 0x14280d94a: xor rdi, rdx
    rdi = t115;

    // 0x14280d94d: imul rdi, rdx
    rdi = t116;

    // 0x14280d951: mov rcx, rdi
    rcx = v8031;

    // 0x14280d954: shr rcx, 0x3c
    rcx = t117;

    // 0x14280d958: mov r8, rdi
    r8 = v8031;

    // 0x14280d95b: shr r8, 0x20
    r8 = t118;

    // 0x14280d95f: shr r8, cl
    r8 = t119;

    // 0x14280d96c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6333;

    // 0x14280d970: mov r14, qword ptr [rbp - 0x58]
    r14 = v6363;

    // 0x14280d978: xor r8, rdi
    r8 = t120;

    // 0x14280d97b: imul r8, rdx
    r8 = t121;

    // 0x14280d97f: xor r8, r9
    r8 = t122;

    // 0x14280d991: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7099;

    // 0x14280d999: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6642;

    // 0x14280d99d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7116;

    // 0x14280d9a5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6905;

    // 0x14280d9a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7131;

    // 0x14280d9b5: sete dl
    rdx = t123;

    // 0x14280d9b8: mov r9, rdx
    r9 = v8139;

    // 0x14280d9c5: mov rdi, r10
    rdi = v7463;

    // 0x14280d9c8: xor rdi, rdx
    rdi = t124;

    // 0x14280d9cb: imul rdi, rdx
    rdi = t125;

    // 0x14280d9cf: mov rcx, rdi
    rcx = v8154;

    // 0x14280d9d2: shr rcx, 0x3c
    rcx = t126;

    // 0x14280d9d6: mov r8, rdi
    r8 = v8154;

    // 0x14280d9d9: shr r8, 0x20
    r8 = t127;

    // 0x14280d9dd: shr r8, cl
    r8 = t128;

    // 0x14280d9ee: and r9d, r12d
    r9 = t129;

    // 0x14280d9f5: xor r8, rdi
    r8 = t130;

    // 0x14280d9f8: imul r8, rdx
    r8 = t131;

    // 0x14280da06: mov rdi, r10
    rdi = v7463;

    // 0x14280da09: xor rdi, rsi
    rdi = t132;

    // 0x14280da0c: imul rdi, rsi
    rdi = t133;

    // 0x14280da10: mov rcx, rdi
    rcx = v8237;

    // 0x14280da13: shr rcx, 0x3c
    rcx = t134;

    // 0x14280da17: mov rdx, rdi
    rdx = v8237;

    // 0x14280da1a: shr rdx, 0x20
    rdx = t135;

    // 0x14280da1e: shr rdx, cl
    rdx = t136;

    // 0x14280da21: xor rdx, rdi
    rdx = t137;

    // 0x14280da24: imul rdx, rsi
    rdx = t138;

    // 0x14280da28: xor rdx, r8
    rdx = t139;

    // 0x14280da35: mov rdi, r10
    rdi = v7463;

    // 0x14280da38: xor rdi, rsi
    rdi = t140;

    // 0x14280da3b: imul rdi, rsi
    rdi = t141;

    // 0x14280da3f: mov rcx, rdi
    rcx = v8295;

    // 0x14280da42: shr rcx, 0x3c
    rcx = t142;

    // 0x14280da46: mov r11, rdi
    r11 = v8295;

    // 0x14280da49: shr r11, 0x20
    r11 = t143;

    // 0x14280da4d: shr r11, cl
    r11 = t144;

    // 0x14280da5a: xor rcx, rdx
    rcx = t145;

    // 0x14280da5d: xor r11, rdi
    r11 = t146;

    // 0x14280da60: imul r11, rsi
    r11 = t147;

    // 0x14280da64: xor r11, r8
    r11 = t148;

    // 0x14280da71: xor rdx, r11
    rdx = t149;

    // 0x14280da74: imul rax, r9
    rax = t150;

    // 0x14280da84: mov r9, qword ptr [rbp - 0x20]
    r9 = v6449;

    // 0x14280da99: sub rsi, rax
    rsi = t151;

    // 0x14280da9c: imul rsi, rdi
    rsi = v8401;

    // 0x14280daa0: or rdx, rcx
    rdx = t152;

    // 0x14280daa3: sete dl
    rdx = t153;

    // 0x14280dab0: mov r11, r10
    r11 = v7463;

    // 0x14280dab3: xor r11, rdi
    r11 = t154;

    // 0x14280dab6: imul r11, rdi
    r11 = t155;

    // 0x14280daba: mov rcx, r11
    rcx = v8433;

    // 0x14280dabd: shr rcx, 0x3c
    rcx = t156;

    // 0x14280dac1: mov rbx, r11
    rbx = v8433;

    // 0x14280dac4: shr rbx, 0x20
    rbx = t157;

    // 0x14280dac8: shr rbx, cl
    rbx = t158;

    // 0x14280dacb: xor rbx, r11
    rbx = t159;

    // 0x14280dace: imul rbx, rdi
    rbx = t160;

    // 0x14280dad2: mov rdi, r9
    rdi = v8379;

    // 0x14280dad5: and dil, dl
    rdi = t161;

    // 0x14280dad8: xor rbx, r8
    rbx = t162;

    // 0x14280daea: sete dl
    rdx = t163;

    // 0x14280daed: mov r11, rdx
    r11 = v8506;

    // 0x14280daf0: movzx edx, dil
    rdx = t164;

    // 0x14280dafe: xor r10, rdi
    r10 = t165;

    // 0x14280db01: imul r10, rdi
    r10 = t166;

    // 0x14280db05: mov rcx, r10
    rcx = v8523;

    // 0x14280db08: shr rcx, 0x3c
    rcx = t167;

    // 0x14280db0c: mov r9, r10
    r9 = v8523;

    // 0x14280db0f: shr r9, 0x20
    r9 = t168;

    // 0x14280db13: shr r9, cl
    r9 = t169;

    // 0x14280db16: and r11d, edx
    r11 = t170;

    // 0x14280db1d: xor r9, r10
    r9 = t171;

    // 0x14280db20: imul r9, rdi
    r9 = t172;

    // 0x14280db24: xor r9, r8
    r9 = t173;

    // 0x14280db2b: add rsi, rax
    rsi = t174;

    // 0x14280db2e: mov rax, r9
    rax = v8582;

    // 0x14280db31: sub rax, rsi
    rax = t175;

    // 0x14280db3e: add r10, rax
    r10 = t176;

    // 0x14280db41: imul r10, r11
    r10 = t177;

    // 0x14280db45: add r10, rsi
    r10 = t178;

    // 0x14280db52: mov r9, r14
    r9 = v8120;

    // 0x14280db55: mov rax, r14
    rax = v8120;

    // 0x14280db58: xor rax, rsi
    rax = v8640;

    // 0x14280db5f: mov rcx, rax
    rcx = v8653;

    // 0x14280db66: mov rdx, rax
    rdx = v8653;

    // 0x14280db7d: mov r8, r14
    r8 = v8120;

    // 0x14280db80: xor r8, rdi
    r8 = v8689;

    // 0x14280db87: mov rcx, r8
    rcx = v8700;

    // 0x14280db8e: mov rax, r8
    rax = v8700;

    // 0x14280dbb0: mov rdi, r14
    rdi = v8120;

    // 0x14280dbb3: xor rdi, rsi
    rdi = v8751;

    // 0x14280dbba: mov rcx, rdi
    rcx = v8762;

    // 0x14280dbc1: mov r8, rdi
    r8 = v8762;

    // 0x14280dbef: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6107;

    // 0x14280dbf8: mov r14, r15
    r14 = v6029;

    // 0x14280dc09: sub r8, r10
    r8 = t179;

    // 0x14280dc13: imul r8, rsi
    r8 = v8853;

    // 0x14280dc17: mov rbx, r8
    rbx = v8874;

    // 0x14280dc31: mov rdi, r9
    rdi = v8642;

    // 0x14280dc34: xor rdi, rsi
    rdi = v8896;

    // 0x14280dc3b: mov rcx, rdi
    rcx = v8918;

    // 0x14280dc42: mov r8, rdi
    r8 = v8918;

    // 0x14280dc74: mov rdi, r9
    rdi = v8642;

    // 0x14280dc77: xor rdi, rsi
    rdi = v8984;

    // 0x14280dc7e: mov rcx, rdi
    rcx = v8995;

    // 0x14280dc85: mov r8, rdi
    r8 = v8995;

    // 0x14280dc9f: sub r8, r10
    r8 = t180;

    // 0x14280dca2: sub r8, rbx
    r8 = t181;

    // 0x14280dcb6: add r12, r8
    r12 = t182;

    // 0x14280dcc3: mov r9, qword ptr [rbp - 0x40]
    r9 = v8126;

    // 0x14280dcc7: mov rdi, r9
    rdi = v9090;

    // 0x14280dcca: xor rdi, rax
    rdi = v9088;

    // 0x14280dcd1: mov rcx, rdi
    rcx = v9101;

    // 0x14280dcd8: mov rdx, rdi
    rdx = v9101;

    // 0x14280dcdf: shr rdx, cl
    rdx = v9116;

    // 0x14280dcec: mov r15, r9
    r15 = v9090;

    // 0x14280dcef: xor r15, r8
    r15 = v9130;

    // 0x14280dcf6: mov rcx, r15
    rcx = v9141;

    // 0x14280dcfd: mov rsi, r15
    rsi = v9141;

    // 0x14280dd2f: mov rdi, r9
    rdi = v9090;

    // 0x14280dd32: xor rdi, rdx
    rdi = v9208;

    // 0x14280dd39: mov rcx, rdi
    rcx = v9219;

    // 0x14280dd40: mov r8, rdi
    r8 = v9219;

    // 0x14280dd65: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6308;

    // 0x14280dd6e: lea r14, [rbx + r12]
    r14 = v8878;

    // 0x14280dd72: add r14, r10
    r14 = t183;

    // 0x14280dd7f: sub r8, r14
    r8 = t184;

    // 0x14280dda3: mov rbx, r9
    rbx = v9090;

    // 0x14280dda6: xor rbx, rdx
    rbx = v9343;

    // 0x14280ddad: mov rcx, rbx
    rcx = v9354;

    // 0x14280ddb4: mov r15, rbx
    r15 = v9354;

    // 0x14280dde2: mov rbx, rcx
    rbx = v9417;

    // 0x14280ddf8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8553;

    // 0x14280ddfc: or ecx, edi
    rcx = t185;

    // 0x14280de01: and eax, ecx
    rax = t186;

    // 0x14280de03: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7450;

    // 0x14280de07: sub rcx, r9
    rcx = v9475;

    // 0x14280de0a: and eax, 1
    rax = t187;

    // 0x14280de14: or eax, r11d
    rax = t187;

    // 0x14280de1a: and edx, eax
    rdx = t188;

    // 0x14280de1c: or edx, ebx
    rdx = t188;

    // 0x14280de22: imul rcx, rdx
    rcx = t189;

    // 0x14280de26: mov r15, r9
    r15 = v9090;

    // 0x14280de29: add rcx, r9
    rcx = v9539;

    // 0x14280de3a: xor r15, rdx
    r15 = v9564;

    // 0x14280de41: mov rcx, r15
    rcx = v9573;

    // 0x14280de48: mov r9, r15
    r9 = v9573;

    // 0x14280de5c: mov rcx, r9
    rcx = v9613;

    // 0x14280de5f: sub rcx, r10
    rcx = t190;

    // 0x14280de62: sub rcx, qword ptr [rbp - 0x98]
    rcx = t191;

    // 0x14280de69: sub rcx, r12
    rcx = v9630;

    // 0x14280de6c: sub rcx, r8
    rcx = v9638;

    // 0x14280de79: add rdx, rcx
    rdx = t192;

    // 0x14280de7c: add r14, qword ptr [rbp - 0x80]
    r14 = t193;

    // 0x14280de80: add r14, r8
    r14 = v9664;

    // 0x14280de83: mov r15, qword ptr [rbp - 0x70]
    r15 = v6029;

    // 0x14280de90: mov r8, r13
    r8 = v8114;

    // 0x14280de9a: mov r12, rbx
    r12 = v9424;

    // 0x14280de9d: add r14, rdx
    r14 = v9672;

    // 0x14280dea0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6208;

    // 0x14280dea7: add r8, r10
    r8 = v9722;

    // 0x14280deb3: mov rdx, r13
    rdx = v8114;

    // 0x14280deb9: add rdx, r10
    rdx = v9722;

    // 0x14280dec5: mov rsi, r13
    rsi = v8114;

    // 0x14280decb: add rsi, r10
    rsi = v9722;

    // 0x14280dece: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8197;

    // 0x14280ded2: mov r10, qword ptr [rbp - 0xd0]
    r10 = v6258;

    // 0x14280ded9: imul rcx, r10
    rcx = t194;

    // 0x14280dedd: sub r8, rcx
    r8 = t195;

    // 0x14280dee0: imul r8, qword ptr [rbp - 0x18]
    r8 = v9808;

    // 0x14280dee5: sub rdx, rcx
    rdx = t196;

    // 0x14280dee8: sub rsi, rcx
    rsi = t197;

    // 0x14280deeb: add rcx, r8
    rcx = t198;

    // 0x14280deee: sub rdx, r8
    rdx = t199;

    // 0x14280def1: sub rsi, r8
    rsi = t200;

    // 0x14280def4: sub r10, rcx
    r10 = t201;

    // 0x14280def7: mov r8, r10
    r8 = v9860;

    // 0x14280defa: imul r8, rdi
    r8 = t202;

    // 0x14280defe: sub rdx, r8
    rdx = t203;

    // 0x14280df01: imul rdx, qword ptr [rbp - 0x20]
    rdx = v9874;

    // 0x14280df06: sub rsi, r8
    rsi = t204;

    // 0x14280df09: add r8, rdx
    r8 = t205;

    // 0x14280df0c: sub rsi, rdx
    rsi = t206;

    // 0x14280df0f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6188;

    // 0x14280df16: add rdx, rcx
    rdx = t207;

    // 0x14280df19: sub r10, r8
    r10 = t208;

    // 0x14280df1c: add rdx, r8
    rdx = t209;

    // 0x14280df23: sub rsi, r11
    rsi = v9902;

    // 0x14280df26: sub r10, r11
    r10 = v9920;

    // 0x14280df29: add rdx, r11
    rdx = v9928;

    // 0x14280df2c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v9310;

    // 0x14280df37: sub r10, rsi
    r10 = v9948;

    // 0x14280df3a: add rdx, rsi
    rdx = v9956;

    // 0x14280df3d: mov rcx, rdx
    rcx = v9978;

    // 0x14280df4a: add rdx, rcx
    rdx = t210;

    // 0x14280df51: mov rsi, r12
    rsi = v9712;

    // 0x14280df54: add rdx, r10
    rdx = v9990;

    // 0x14280df61: add rcx, r14
    rcx = t211;

    // 0x14280df64: add rcx, -0xe77e0
    rcx = t212;

    // 0x14280df6f: mov r12, qword ptr [rbp - 0x78]
    r12 = v7190;

    // 0x14280df7c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9545;

    // 0x14280df85: mov rdx, r13
    rdx = v8114;

    // 0x14280dfad: or rdi, rdx
    rdi = v10114;

    // 0x14280dfb0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7465;

    // 0x14280dfb7: sub rcx, rdi
    rcx = v10137;

    // 0x14280dfba: imul rax, rcx
    rax = t213;

    // 0x14280dfbe: mov rdx, r13
    rdx = v8114;

    // 0x14280dfda: and r10, r11
    r10 = v10171;

    // 0x14280dffb: sub r13, rdi
    r13 = v10205;

    // 0x14280dffe: add r13, r15
    r13 = v10236;

    // 0x14280e001: lea rdx, [rax + rdi]
    rdx = v10147;

    // 0x14280e005: sub r13, rax
    r13 = t214;

    // 0x14280e008: mov rdi, rcx
    rdi = v10139;

    // 0x14280e00b: sub rdi, rax
    rdi = t215;

    // 0x14280e00e: mov rcx, rbx
    rcx = v9964;

    // 0x14280e015: add rdx, r13
    rdx = v10259;

    // 0x14280e018: sub rdi, r13
    rdi = v10271;

    // 0x14280e01b: mov rbx, rsi
    rbx = v10002;

    // 0x14280e022: add rdi, rdx
    rdi = v10285;

    // 0x14280e025: mov rsi, r12
    rsi = v10041;

    // 0x14280e030: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6996;

    // 0x14280e037: mov r14, qword ptr [rbp - 0x60]
    r14 = v7580;

    // 0x14280e03e: mov rdx, r11
    rdx = v10332;

    // 0x14280e041: mov r15, qword ptr [rbp - 0x30]
    r15 = v8197;

    // 0x14280e045: imul rdx, r15
    rdx = t216;

    // 0x14280e049: add r14, rdx
    r14 = t217;

    // 0x14280e056: mov r13, qword ptr [rbp - 0x70]
    r13 = v6029;

    // 0x14280e05d: sub rdi, r14
    rdi = t218;

    // 0x14280e06a: add rax, rdi
    rax = t219;

    // 0x14280e06d: imul rax, qword ptr [rbp - 0x18]
    rax = v10377;

    // 0x14280e072: add rdx, rax
    rdx = t220;

    // 0x14280e075: sub r11, rdx
    r11 = t221;

    // 0x14280e078: mov r8, r11
    r8 = v10397;

    // 0x14280e07b: imul r8, qword ptr [rbp - 0x10]
    r8 = t222;

    // 0x14280e08d: sub rdx, r14
    rdx = t223;

    // 0x14280e090: sub rdx, rax
    rdx = t224;

    // 0x14280e093: sub rdx, r8
    rdx = t225;

    // 0x14280e0a0: add r10, rdx
    r10 = t226;

    // 0x14280e0a3: mov r12, qword ptr [rbp - 0x20]
    r12 = v8861;

    // 0x14280e0a7: imul r10, r12
    r10 = v10446;

    // 0x14280e0ab: lea rdi, [r14 + rax]
    rdi = t227;

    // 0x14280e0af: lea rdx, [r8 + r10]
    rdx = t228;

    // 0x14280e0b3: add rdi, rdx
    rdi = t229;

    // 0x14280e0b6: sub r11, rdx
    r11 = t230;

    // 0x14280e0c6: sub rdx, r14
    rdx = t231;

    // 0x14280e0c9: sub rdx, rax
    rdx = t232;

    // 0x14280e0cc: sub rdx, r8
    rdx = t233;

    // 0x14280e0cf: sub rdx, r10
    rdx = t234;

    // 0x14280e0d2: mov rax, r11
    rax = v10472;

    // 0x14280e0d5: mov r14, qword ptr [rbp - 0x90]
    r14 = v9026;

    // 0x14280e0e0: sub rdx, rax
    rdx = v10513;

    // 0x14280e0ed: add r8, rdx
    r8 = t235;

    // 0x14280e0f0: add rdi, rax
    rdi = v10464;

    // 0x14280e0f3: mov rdx, r11
    rdx = v10472;

    // 0x14280e0f6: sub rdx, rax
    rdx = v10555;

    // 0x14280e0fd: add rdi, r8
    rdi = v10547;

    // 0x14280e100: sub rdx, r8
    rdx = v10557;

    // 0x14280e107: add rdx, rdi
    rdx = v10569;

    // 0x14280e111: mov r13, qword ptr [rbp - 0x58]
    r13 = v8582;

    // 0x14280e115: sub r9, r13
    r9 = t236;

    // 0x14280e122: add rdi, r9
    rdi = t237;

    // 0x14280e12f: imul rax, r15
    rax = t238;

    // 0x14280e13d: add rdx, rax
    rdx = t239;

    // 0x14280e140: imul rdx, qword ptr [rbp - 0x18]
    rdx = v10636;

    // 0x14280e145: sub rax, rdx
    rax = t240;

    // 0x14280e152: lea r8, [rax + rsi]
    r8 = t241;

    // 0x14280e156: imul r8, qword ptr [rbp - 0x10]
    r8 = t242;

    // 0x14280e15b: sub rax, r8
    rax = t243;

    // 0x14280e168: add r9, rax
    r9 = t244;

    // 0x14280e16b: imul r9, r12
    r9 = v10674;

    // 0x14280e16f: sub rax, r9
    rax = t245;

    // 0x14280e17c: add r10, rax
    r10 = t246;

    // 0x14280e183: sub rax, r10
    rax = v10686;

    // 0x14280e190: add r11, rax
    r11 = t247;

    // 0x14280e197: sub rax, r11
    rax = v10708;

    // 0x14280e19a: add rax, rsi
    rax = t248;

    // 0x14280e1a5: or rbx, rcx
    rbx = v10279;

    // 0x14280e1b2: mov r14, qword ptr [rbp - 0xb8]
    r14 = v7478;

    // 0x14280e1b9: imul rsi, r14
    rsi = t249;

    // 0x14280e1c1: add rsi, r14
    rsi = v10763;

    // 0x14280e1c4: mov r12, qword ptr [rbp - 0x78]
    r12 = v7190;

    // 0x14280e1d0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7491;

    // 0x14280e1d7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8642;

    // 0x14280e1db: sub rsi, rcx
    rsi = v10794;

    // 0x14280e1de: imul rsi, qword ptr [rbp - 0x38]
    rsi = t250;

    // 0x14280e1e3: add rsi, rcx
    rsi = v10806;

    // 0x14280e1ee: mov rcx, r13
    rcx = v10608;

    // 0x14280e1f1: add rcx, qword ptr [rbp - 0x80]
    rcx = t251;

    // 0x14280e1ff: add rsi, rcx
    rsi = t252;

    // 0x14280e202: add rsi, rdi
    rsi = v10841;

    // 0x14280e217: imul rsi, r15
    rsi = t253;

    // 0x14280e21b: add rsi, qword ptr [rbp - 0x88]
    rsi = t254;

    // 0x14280e222: add rsi, rdx
    rsi = t255;

    // 0x14280e225: add rsi, r8
    rsi = t256;

    // 0x14280e228: add rsi, r9
    rsi = t257;

    // 0x14280e22b: add rsi, r10
    rsi = v10898;

    // 0x14280e22e: add rsi, r11
    rsi = v10906;

    // 0x14280e231: add rsi, rax
    rsi = v10914;

    // 0x14280e23e: add rax, rsi
    rax = t258;

    // 0x14280e241: add rax, qword ptr [rbp - 0x28]
    rax = t259;

    // 0x14280e24c: pop rbp
    rbp = v6000;

    // 0x14049a58d: mov rsp, r12
    rsp = v10781;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10004;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10065;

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
    r9 = v10307;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10589;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5677;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10773;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10810;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10980;

    // 0x14014ff7b: mov rax, rcx
    rax = v10974;

    // 0x14014ff88: mov r10, rsi
    r10 = v11108;

    // 0x14014ff8b: imul r10, r8
    r10 = t260;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11116;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t261;

    // 0x14014ff96: mov rcx, r10
    rcx = v11116;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t262;

    // 0x14014ff9d: shr rbx, cl
    rbx = t263;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11030;

    // 0x14014ffa3: xor rbx, r10
    rbx = t264;

    // 0x14014ffa6: imul rbx, r8
    rbx = t265;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t266;

    // 0x14014ffad: shl rax, 0x30
    rax = t267;

    // 0x14014ffb1: or rax, r9
    rax = t268;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t269;

    // 0x14014ffc9: neg rcx
    rcx = t270;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t271;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t272;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t273;

    // 0x14014fff8: imul rdx, rbx
    rdx = t274;

    // 0x140150003: sub r9, rdx
    r9 = t275;

    // 0x140150006: mov rdx, rax
    rdx = v11172;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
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
    *(uint8_t*)0x7fff001fee77 = t283;
    *(uint8_t*)0x7fff001fee76 = t284;
    *(uint8_t*)0x7fff001fee75 = t285;
    *(uint8_t*)0x7fff001fee74 = t286;
    *(uint8_t*)0x7fff001fee73 = t287;
    *(uint8_t*)0x7fff001fee72 = t288;
    *(uint8_t*)0x7fff001fee71 = t289;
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
    *(uint8_t*)0x7fff001fee97 = t290;
    *(uint8_t*)0x7fff001fee96 = t291;
    *(uint8_t*)0x7fff001fee95 = t292;
    *(uint8_t*)0x7fff001fee94 = t293;
    *(uint8_t*)0x7fff001fee93 = t294;
    *(uint8_t*)0x7fff001fee92 = t295;
    *(uint8_t*)0x7fff001fee91 = t296;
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
    *(uint8_t*)0x7fff001feecf = t297;
    *(uint8_t*)0x7fff001feece = t298;
    *(uint8_t*)0x7fff001feecd = t299;
    *(uint8_t*)0x7fff001feecc = t300;
    *(uint8_t*)0x7fff001feecb = t301;
    *(uint8_t*)0x7fff001feeca = t302;
    *(uint8_t*)0x7fff001feec9 = t303;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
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
    *(uint8_t*)0x7fff001fef2f = t311;
    *(uint8_t*)0x7fff001fef2e = t312;
    *(uint8_t*)0x7fff001fef2d = t313;
    *(uint8_t*)0x7fff001fef2c = t314;
    *(uint8_t*)0x7fff001fef2b = t315;
    *(uint8_t*)0x7fff001fef2a = t316;
    *(uint8_t*)0x7fff001fef29 = t317;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t318;
    *(uint8_t*)0x7fff001fef3e = t319;
    *(uint8_t*)0x7fff001fef3d = t320;
    *(uint8_t*)0x7fff001fef3c = t321;
    *(uint8_t*)0x7fff001fef3b = t322;
    *(uint8_t*)0x7fff001fef3a = t323;
    *(uint8_t*)0x7fff001fef39 = t324;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t325;
    *(uint8_t*)0x7fff001fef46 = t326;
    *(uint8_t*)0x7fff001fef45 = t327;
    *(uint8_t*)0x7fff001fef44 = t328;
    *(uint8_t*)0x7fff001fef43 = t329;
    *(uint8_t*)0x7fff001fef42 = t330;
    *(uint8_t*)0x7fff001fef41 = t331;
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
    *(uint8_t*)0x7fff001fef67 = t332;
    *(uint8_t*)0x7fff001fef66 = t333;
    *(uint8_t*)0x7fff001fef65 = t334;
    *(uint8_t*)0x7fff001fef64 = t335;
    *(uint8_t*)0x7fff001fef63 = t336;
    *(uint8_t*)0x7fff001fef62 = t337;
    *(uint8_t*)0x7fff001fef61 = t338;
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
    *(uint8_t*)0x7fff001fef97 = t339;
    *(uint8_t*)0x7fff001fef96 = t340;
    *(uint8_t*)0x7fff001fef95 = t341;
    *(uint8_t*)0x7fff001fef94 = t342;
    *(uint8_t*)0x7fff001fef93 = t343;
    *(uint8_t*)0x7fff001fef92 = t344;
    *(uint8_t*)0x7fff001fef91 = t345;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t346;
    *(uint8_t*)0x7fff001fef9e = t347;
    *(uint8_t*)0x7fff001fef9d = t348;
    *(uint8_t*)0x7fff001fef9c = t349;
    *(uint8_t*)0x7fff001fef9b = t350;
    *(uint8_t*)0x7fff001fef9a = t351;
    *(uint8_t*)0x7fff001fef99 = t352;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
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

    // 0x14039de64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422f30ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422f30d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1422f30ed: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14169714a: push rbp
    *(uint8_t*)0x7fff001fee37 = t332;
    *(uint8_t*)0x7fff001fee36 = t333;
    *(uint8_t*)0x7fff001fee35 = t334;
    *(uint8_t*)0x7fff001fee34 = t335;
    *(uint8_t*)0x7fff001fee33 = t336;
    *(uint8_t*)0x7fff001fee32 = t337;
    *(uint8_t*)0x7fff001fee31 = t338;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141697184: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x43d30c031a629889;

    // 0x141697195: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x43d30c031a62988a;

    // 0x1416971ac: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9241253f9c1e1dd2;

    // 0x1416971bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9241253f9c1e1dd1;

    // 0x1416971bf: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x1416971cb: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2892;

    // 0x1416971ff: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2956;

    // 0x14169722a: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x141697263: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1416972c8: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416972d2: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697318: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697321: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697339: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697348: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416973a5: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3561;

    // 0x1416974a6: cmp r9, rax
    *(bytes<0>*)<sym> = t360;

    // 0x1416974ac: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3477;

    // 0x1416974dd: and r13d, edi
    *(bytes<0>*)<sym> = t361;

    // 0x141697570: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4106;

    // 0x1416975d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1bdc19e9710ef5cc;

    // 0x1416975e3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4231;

    // 0x141697619: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4309;

    // 0x141697623: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t362;
    *(uint8_t*)0x7fff001fedfe = t363;
    *(uint8_t*)0x7fff001fedfd = t364;
    *(uint8_t*)0x7fff001fedfc = t365;
    *(uint8_t*)0x7fff001fedfb = t366;
    *(uint8_t*)0x7fff001fedfa = t367;
    *(uint8_t*)0x7fff001fedf9 = t368;
    *(uint64_t*)0x7fff001fedf8 = v4322;

    // 0x1416976a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4480;

    // 0x1416976ef: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4560;

    // 0x1416976fd: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4582;

    // 0x141697707: mov ecx, ebx
    *(bytes<0>*)<sym> = t369;

    // 0x14169771f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4627;

    // 0x141697771: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4724;

    // 0x141697786: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4748;

    // 0x1416977bf: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v4640;

    // 0x1416977e1: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2a739bf83d61a634;

    // 0x141697815: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t377;
    *(uint8_t*)0x7fff001fedbe = t378;
    *(uint8_t*)0x7fff001fedbd = t379;
    *(uint8_t*)0x7fff001fedbc = t380;
    *(uint8_t*)0x7fff001fedbb = t381;
    *(uint8_t*)0x7fff001fedba = t382;
    *(uint8_t*)0x7fff001fedb9 = t383;
    *(uint64_t*)0x7fff001fedb8 = v4923;

    // 0x1416978bb: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5121;

    // 0x1416978d5: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5149;

    // 0x1416978e0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t384;
    *(uint8_t*)0x7fff001fedc6 = t385;
    *(uint8_t*)0x7fff001fedc5 = t386;
    *(uint8_t*)0x7fff001fedc4 = t387;
    *(uint8_t*)0x7fff001fedc3 = t388;
    *(uint8_t*)0x7fff001fedc2 = t389;
    *(uint8_t*)0x7fff001fedc1 = t390;
    *(uint64_t*)0x7fff001fedc0 = v5162;

    // 0x1416978eb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5175;

    // 0x141697901: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5192;

    // 0x141697943: mov qword ptr [rcx + rsi], rbx
    *(uint64_t*)0x7fff001fed68 = v5251;

    // 0x141697961: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7e99170991d99c6b;

    // 0x141697a54: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t391;
    *(uint8_t*)0x7fff001fee46 = t392;
    *(uint8_t*)0x7fff001fee45 = t393;
    *(uint8_t*)0x7fff001fee44 = t394;
    *(uint8_t*)0x7fff001fee43 = t395;
    *(uint8_t*)0x7fff001fee42 = t396;
    *(uint8_t*)0x7fff001fee41 = t397;
    *(uint64_t*)0x7fff001fee40 = v5463;

    // 0x141697a58: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v5544;

    // 0x141697a5d: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v5568;

    // 0x141697a79: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t405;
    *(uint8_t*)0x7fff001fef46 = t406;
    *(uint8_t*)0x7fff001fef45 = t407;
    *(uint8_t*)0x7fff001fef44 = t408;
    *(uint8_t*)0x7fff001fef43 = t409;
    *(uint8_t*)0x7fff001fef42 = t410;
    *(uint8_t*)0x7fff001fef41 = t411;
    *(uint64_t*)0x7fff001fef40 = v5677;

    // 0x141697ad7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5779;

    // 0x141697af4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t412;
    *(uint8_t*)0x7fff001fefe6 = t413;
    *(uint8_t*)0x7fff001fefe5 = t414;
    *(uint8_t*)0x7fff001fefe4 = t415;
    *(uint8_t*)0x7fff001fefe3 = t416;
    *(uint8_t*)0x7fff001fefe2 = t417;
    *(uint8_t*)0x7fff001fefe1 = t418;
    *(uint64_t*)0x7fff001fefe0 = v5810;

    // 0x14280d2d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t419;
    *(uint8_t*)0x7fff001fee36 = t420;
    *(uint8_t*)0x7fff001fee35 = t421;
    *(uint8_t*)0x7fff001fee34 = t422;
    *(uint8_t*)0x7fff001fee33 = t423;
    *(uint8_t*)0x7fff001fee32 = t424;
    *(uint8_t*)0x7fff001fee31 = t425;
    *(uint64_t*)0x7fff001fee30 = v6000;

    // 0x14280d327: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1b037f271e13af3d;

    // 0x14280d32d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14280d33d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1b037f271e13af3e;

    // 0x14280d350: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x330fe47328b9378e;

    // 0x14280d364: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x330fe47328b9378d;

    // 0x14280d36a: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14280d37d: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6167;

    // 0x14280d38e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x54;
    *(uint8_t*)0x7fff001fed5e = 0x8c;
    *(uint8_t*)0x7fff001fed5d = 0x64;
    *(uint8_t*)0x7fff001fed5c = 0xdb;
    *(uint8_t*)0x7fff001fed5b = 0x7b;
    *(uint8_t*)0x7fff001fed5a = 0xe7;
    *(uint8_t*)0x7fff001fed59 = 0xb9;
    *(uint64_t*)0x7fff001fed58 = v6188;

    // 0x14280d3a2: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xaa;
    *(uint8_t*)0x7fff001fed6e = 0xdf;
    *(uint8_t*)0x7fff001fed6d = 0x69;
    *(uint8_t*)0x7fff001fed6c = 0x5e;
    *(uint8_t*)0x7fff001fed6b = 0x9d;
    *(uint8_t*)0x7fff001fed6a = 0x52;
    *(uint8_t*)0x7fff001fed69 = 0x75;
    *(uint64_t*)0x7fff001fed68 = v6208;

    // 0x14280d3d1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t426;
    *(uint8_t*)0x7fff001fed66 = t427;
    *(uint8_t*)0x7fff001fed65 = t428;
    *(uint8_t*)0x7fff001fed64 = t429;
    *(uint8_t*)0x7fff001fed63 = t430;
    *(uint8_t*)0x7fff001fed62 = t431;
    *(uint8_t*)0x7fff001fed61 = t432;
    *(uint64_t*)0x7fff001fed60 = v6258;

    // 0x14280d3e2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf76ad8c91dad8e47;

    // 0x14280d3e5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14280d3f6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf76ad8c91dad8e48;

    // 0x14280d40f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6333;

    // 0x14280d42d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6363;

    // 0x14280d439: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v6382;

    // 0x14280d4e1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6569;

    // 0x14280d516: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6642;

    // 0x14280d52a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6671;

    // 0x14280d558: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6449;

    // 0x14280d5dd: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v6107;

    // 0x14280d5e8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v6905;

    // 0x14280d65e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6996;

    // 0x14280d687: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6308;

    // 0x14280d693: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7099;

    // 0x14280d69f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7116;

    // 0x14280d6a7: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7131;

    // 0x14280d6fa: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d701: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x3fec4445;

    // 0x14280d73d: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d749: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280d74e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v7190;

    // 0x14280d755: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t433;
    *(uint8_t*)0x7fff001fedb6 = t434;
    *(uint8_t*)0x7fff001fedb5 = t435;
    *(uint8_t*)0x7fff001fedb4 = t436;
    *(uint8_t*)0x7fff001fedb3 = t437;
    *(uint8_t*)0x7fff001fedb2 = t438;
    *(uint8_t*)0x7fff001fedb1 = t439;
    *(uint64_t*)0x7fff001fedb0 = v7437;

    // 0x14280d75d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v7450;

    // 0x14280d76f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t447;
    *(uint8_t*)0x7fff001fed8e = t448;
    *(uint8_t*)0x7fff001fed8d = t449;
    *(uint8_t*)0x7fff001fed8c = t450;
    *(uint8_t*)0x7fff001fed8b = t451;
    *(uint8_t*)0x7fff001fed8a = t452;
    *(uint8_t*)0x7fff001fed89 = t453;
    *(uint64_t*)0x7fff001fed88 = v7465;

    // 0x14280d77d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v7478;

    // 0x14280d78b: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t461;
    *(uint8_t*)0x7fff001fed76 = t462;
    *(uint8_t*)0x7fff001fed75 = t463;
    *(uint8_t*)0x7fff001fed74 = t464;
    *(uint8_t*)0x7fff001fed73 = t465;
    *(uint8_t*)0x7fff001fed72 = t466;
    *(uint8_t*)0x7fff001fed71 = t467;
    *(uint64_t*)0x7fff001fed70 = v7491;

    // 0x14280d7a0: mov dword ptr [r8 + rbx], r10d
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint8_t*)0x7fff001fed50 = t471;
    *(uint32_t*)0x7fff001fed50 = t472;

    // 0x14280d7aa: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x3cbd618c;

    // 0x14280d7f1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x2f;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x63;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0xec;
    *(uint8_t*)0x7fff001fedd1 = 0x44;
    *(uint64_t*)0x7fff001fedd0 = v7580;

    // 0x14280d974: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff08f = 0xff;
    *(uint8_t*)0x7fff001ff08e = 0xff;
    *(uint8_t*)0x7fff001ff08d = 0xff;
    *(uint8_t*)0x7fff001ff08c = 0xff;
    *(uint8_t*)0x7fff001ff08b = 0xff;
    *(uint8_t*)0x7fff001ff08a = 0xf0;
    *(uint8_t*)0x7fff001ff089 = 0xbd;
    *(uint64_t*)0x7fff001ff088 = v8064;

    // 0x14280d98e: cmp r8, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x14280d9b1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8126;

    // 0x14280d9ea: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7743;

    // 0x14280d9ee: and r9d, r12d
    *(bytes<0>*)<sym> = t474;

    // 0x14280d9f1: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t475;
    *(uint8_t*)0x7fff001fee06 = t476;
    *(uint8_t*)0x7fff001fee05 = t477;
    *(uint8_t*)0x7fff001fee04 = t478;
    *(uint8_t*)0x7fff001fee03 = t479;
    *(uint8_t*)0x7fff001fee02 = t480;
    *(uint8_t*)0x7fff001fee01 = t481;
    *(uint64_t*)0x7fff001fee00 = v8197;

    // 0x14280da8b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8381;

    // 0x14280dae7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x14280daf0: movzx edx, dil
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x14280db16: and r11d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x14280db19: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v8553;

    // 0x14280db27: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t493;
    *(uint8_t*)0x7fff001fedde = t494;
    *(uint8_t*)0x7fff001feddd = t495;
    *(uint8_t*)0x7fff001feddc = t496;
    *(uint8_t*)0x7fff001feddb = t497;
    *(uint8_t*)0x7fff001fedda = t498;
    *(uint8_t*)0x7fff001fedd9 = t499;
    *(uint64_t*)0x7fff001fedd8 = v8582;

    // 0x14280dbfb: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x82;
    *(uint8_t*)0x7fff001fedc6 = 0x14;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0x51;
    *(uint8_t*)0x7fff001fedc3 = 0x14;
    *(uint8_t*)0x7fff001fedc2 = 0xf1;
    *(uint8_t*)0x7fff001fedc1 = 0x4d;
    *(uint64_t*)0x7fff001fedc0 = v6029;

    // 0x14280dc0f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8861;

    // 0x14280dc2d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8642;

    // 0x14280dc63: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b7968aaedf07782;

    // 0x14280dca5: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t500;
    *(uint8_t*)0x7fff001fed9e = t501;
    *(uint8_t*)0x7fff001fed9d = t502;
    *(uint8_t*)0x7fff001fed9c = t503;
    *(uint8_t*)0x7fff001fed9b = t504;
    *(uint8_t*)0x7fff001fed9a = t505;
    *(uint8_t*)0x7fff001fed99 = t506;
    *(uint64_t*)0x7fff001fed98 = v8878;

    // 0x14280dd85: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9310;

    // 0x14280ddd2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3e6a6a1958aac66f;

    // 0x14280ddfc: or ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x14280de01: and eax, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x14280de0a: and eax, 1
    *(bytes<0>*)<sym> = t509;

    // 0x14280de0d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9026;

    // 0x14280de1a: and edx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x14280de1e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v9521;

    // 0x14280de2c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t518;
    *(uint8_t*)0x7fff001fedce = t519;
    *(uint8_t*)0x7fff001fedcd = t520;
    *(uint8_t*)0x7fff001fedcc = t521;
    *(uint8_t*)0x7fff001fedcb = t522;
    *(uint8_t*)0x7fff001fedca = t523;
    *(uint8_t*)0x7fff001fedc9 = t524;
    *(uint64_t*)0x7fff001fedc8 = v9545;

    // 0x14280df6b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t525;
    *(uint8_t*)0x7fff001fee0e = t526;
    *(uint8_t*)0x7fff001fee0d = t527;
    *(uint8_t*)0x7fff001fee0c = t528;
    *(uint8_t*)0x7fff001fee0b = t529;
    *(uint8_t*)0x7fff001fee0a = t530;
    *(uint8_t*)0x7fff001fee09 = t531;
    *(uint64_t*)0x7fff001fee08 = v10022;

    // 0x14280df73: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v10022;

    // 0x14280df77: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v10004;

    // 0x14280df80: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
    *(uint64_t*)0x7fff001fee70 = v10065;

    // 0x14280dfe0: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280dfed: cmp r10, r13
    *(bytes<0>*)<sym> = v10173;

    // 0x14280e028: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v10307;

    // 0x14280e10a: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t553;
    *(uint8_t*)0x7fff001fef36 = t554;
    *(uint8_t*)0x7fff001fef35 = t555;
    *(uint8_t*)0x7fff001fef34 = t556;
    *(uint8_t*)0x7fff001fef33 = t557;
    *(uint8_t*)0x7fff001fef32 = t558;
    *(uint8_t*)0x7fff001fef31 = t559;
    *(uint64_t*)0x7fff001fef30 = v10589;

    // 0x14280e1c8: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t560;
    *(uint8_t*)0x7fff001fef9e = t561;
    *(uint8_t*)0x7fff001fef9d = t562;
    *(uint8_t*)0x7fff001fef9c = t563;
    *(uint8_t*)0x7fff001fef9b = t564;
    *(uint8_t*)0x7fff001fef9a = t565;
    *(uint8_t*)0x7fff001fef99 = t566;
    *(uint64_t*)0x7fff001fef98 = v10773;

    // 0x14280e1e6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t567;
    *(uint8_t*)0x7fff001fefb6 = t568;
    *(uint8_t*)0x7fff001fefb5 = t569;
    *(uint8_t*)0x7fff001fefb4 = t570;
    *(uint8_t*)0x7fff001fefb3 = t571;
    *(uint8_t*)0x7fff001fefb2 = t572;
    *(uint8_t*)0x7fff001fefb1 = t573;
    *(uint64_t*)0x7fff001fefb0 = v10810;

    // 0x14280e205: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v10849;

    // 0x14049a590: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14049a595;

    // 0x14049a59d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14049a5a1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t581;
    *(uint8_t*)0x7fff001feff6 = t582;
    *(uint8_t*)0x7fff001feff5 = t583;
    *(uint8_t*)0x7fff001feff4 = t584;
    *(uint8_t*)0x7fff001feff3 = t585;
    *(uint8_t*)0x7fff001feff2 = t586;
    *(uint8_t*)0x7fff001feff1 = t587;
    *(uint64_t*)0x7fff001feff0 = v10986;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t588;
    *(uint8_t*)0x7fff001fefee = t589;
    *(uint8_t*)0x7fff001fefed = t590;
    *(uint8_t*)0x7fff001fefec = t591;
    *(uint8_t*)0x7fff001fefeb = t592;
    *(uint8_t*)0x7fff001fefea = t593;
    *(uint8_t*)0x7fff001fefe9 = t594;
    *(uint64_t*)0x7fff001fefe8 = v10994;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t595;
    *(uint8_t*)0x7fff001fefe6 = t596;
    *(uint8_t*)0x7fff001fefe5 = t597;
    *(uint8_t*)0x7fff001fefe4 = t598;
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint64_t*)0x7fff001fefe0 = v11026;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t602;
    *(uint8_t*)0x7fff001fefde = t603;
    *(uint8_t*)0x7fff001fefdd = t604;
    *(uint8_t*)0x7fff001fefdc = t605;
    *(uint8_t*)0x7fff001fefdb = t606;
    *(uint8_t*)0x7fff001fefda = t607;
    *(uint8_t*)0x7fff001fefd9 = t608;
    *(uint64_t*)0x7fff001fefd8 = v11024;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;
```
