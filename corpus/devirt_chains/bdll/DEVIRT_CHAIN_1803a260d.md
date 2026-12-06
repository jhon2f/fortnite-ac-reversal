# Devirtualized pseudocode — chain bdll_1803a260d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a260d` |
| seed | `0x3222d6fb8405dc9` |
| insns_emulated | `1938` |
| expected_insns | `1877` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803bc6a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1684 |
| raw mem_writes | 2097 |
| stmts after lifting | 3781 |
| constant-only writes before fold | 2548 |
| constant-only writes after fold  | 2548 |
| byte-stores coalesced | 208 |
| stmts killed by DCE | 1495 |
| CSE duplicate RHS avoided | 11 |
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
   rsp = 0x7fff001ff190
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2053), 0x0)
    t3 = (v3366 ^ v3364)
    t4 = (v3368 * v3364)
    t5 = (v3379 >> 0x3c)
    t6 = (v3388 >> 0x20)
    t7 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
    t8 = (v3397 ^ v3375)
    t9 = (v3404 * v3364)
   t10 = (v3417 ^ v3415)
   t11 = (v3419 * v3415)
   t12 = (v3430 >> 0x3c)
   t13 = (v3439 >> 0x20)
   t14 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t15 = (v3448 ^ v3426)
   t16 = (v3455 * v3415)
   t17 = zext<?>(v3468)
   t18 = concat(extract<63:8>(v3469), 0x0)
   t19 = (v3411 ^ v3466)
   t20 = concat(0x0, ((v3533 == 1) ? 0x1 : 0x0))
   t21 = (v3556 ^ v3541)
   t22 = (v3558 * v3541)
   t23 = (v3569 >> 0x3c)
   t24 = (v3578 >> 0x20)
   t25 = (v3580 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t26 = (v3587 ^ v3565)
   t27 = (v3594 * v3541)
   t28 = (v3601 ^ v3523)
   t29 = concat(extract<63:8>(v3523), ((v3633 == 1) ? 0x1 : 0x0))
   t30 = (v3643 ^ v3641)
   t31 = (v3645 * v3641)
   t32 = (v3656 >> 0x3c)
   t33 = (v3665 >> 0x20)
   t34 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
   t35 = (v3674 ^ v3652)
   t36 = (v3681 * v3641)
   t37 = (v3688 ^ v3612)
   t38 = concat(0x93a27531974451, ((v3707 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3722)
   t40 = concat(extract<63:8>(v3723), (((v3633 == 1) ? 0x1 : 0x0) & ((v3533 == 1) ? 0x1 : 0x0)))
   t41 = concat(extract<63:8>(v3723), ((((v3633 == 1) ? 0x1 : 0x0) & ((v3533 == 1) ? 0x1 : 0x0)) & ((v3707 == 1) ? 0x1 : 0x0)))
   t42 = zext<?>(v3740)
   t43 = (v7579 ^ v7575)
   t44 = (v7581 * v7575)
   t45 = (v7592 >> 0x3c)
   t46 = (v7601 >> 0x20)
   t47 = (v7603 >> (zext<64>(extract<7:0>(v7594)) & 0x3f))
   t48 = (v7610 ^ v7588)
   t49 = (v7628 * v7575)
   t50 = (v7641 ^ v7639)
   t51 = (v7643 * v7639)
   t52 = (v7654 >> 0x3c)
   t53 = (v7663 >> 0x20)
   t54 = (v7665 >> (zext<64>(extract<7:0>(v7656)) & 0x3f))
   t55 = (v7672 ^ v7650)
   t56 = (v7679 * v7639)
   t57 = (v7686 ^ v7635)
   t58 = (v7754 ^ v7747)
   t59 = concat(0x0, ((v7768 == 0) ? 0x1 : 0x0))
   t60 = (v7774 ^ v7772)
   t61 = (v7776 * v7772)
   t62 = (v7787 >> 0x3c)
   t63 = (v7796 >> 0x20)
   t64 = (v7798 >> (zext<64>(extract<7:0>(v7789)) & 0x3f))
   t65 = (v7805 ^ v7783)
   t66 = (v7821 * v7772)
   t67 = (v7828 ^ v7635)
   t68 = (v7839 ^ v7832)
   t69 = concat(0x0, ((v7853 == 0) ? 0x1 : 0x0))
   t70 = (v7859 ^ v7857)
   t71 = (v7861 * v7857)
   t72 = (v7872 >> 0x3c)
   t73 = (v7881 >> 0x20)
   t74 = (v7883 >> (zext<64>(extract<7:0>(v7874)) & 0x3f))
   t75 = (v7890 ^ v7868)
   t76 = (v7914 * v7857)
   t77 = (v7921 ^ v7635)
   t78 = (v7932 ^ v7925)
   t79 = concat(0x0, ((v7946 == 0) ? 0x1 : 0x0))
   t80 = (v7848 | v7763)
   t81 = (v7950 | v7941)
   t82 = concat(0x0, ((v7969 == 1) ? 0x1 : 0x0))
   t83 = (v7975 ^ v7973)
   t84 = (v7977 * v7973)
   t85 = (v7988 >> 0x3c)
   t86 = (v7997 >> 0x20)
   t87 = (v7999 >> (zext<64>(extract<7:0>(v7990)) & 0x3f))
   t88 = (v8006 ^ v7984)
   t89 = (v8023 * v7973)
   t90 = (v8030 ^ v7635)
   t91 = (v8093 + v8085)
   t92 = (v7770 | v7855)
   t93 = (v7948 | v8286)
   t94 = (v8293 | v2824)
   t95 = (v8332 * v8325)
   t96 = (v8338 + v8334)
   t97 = (v8340 * v8348)
   t98 = (v8348 ^ v8354)
   t99 = (v8356 * v8354)
  t100 = (v8367 >> 0x3c)
  t101 = (v8376 >> 0x20)
  t102 = (v8378 >> (zext<64>(extract<7:0>(v8369)) & 0x3f))
  t103 = (v8385 ^ v8363)
  t104 = (v8416 * v8354)
  t105 = (v8423 ^ v3523)
  t106 = (v8485 + v8477)
  t107 = (v8566 * v8568)
  t108 = (v8786 * v8751)
  t109 = -(v8751)
  t110 = (v8841 + v8822)
  t111 = (v8935 * v8915)
  t112 = (v9081 * v9061)
  t113 = (v9218 * v9220)
  t114 = (v9226 * v9220)
  t115 = (v9364 * v9366)
  t116 = (v9372 * v9366)
  t117 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((v3707 == 1) ? 0x1 : 0x0) & ((v3633 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, ((((v3707 == 1) ? 0x1 : 0x0) & ((v3633 == 1) ? 0x1 : 0x0)) & ((v3533 == 1) ? 0x1 : 0x0)))
  t120 = zext<?>(v9592)
  t121 = zext<?>(v9691)
  t122 = -(v9692)
  t123 = -(v9714)
  t124 = (v9742 - v9734)
  t125 = (v9764 - v9756)
  t126 = (v9845 + v8034)
  t127 = (v9857 + v9855)
  t128 = (v9847 + v9893)
  t129 = (v10111 - v10104)
  t130 = (v10121 + v10113)
  t131 = zext<?>(v10479)
  t132 = zext<?>(v10810)
  t133 = zext<?>(v10871)
  t134 = zext<?>(v10932)
  t135 = zext<?>(v10963)
  t136 = zext<?>(v11084)
  t137 = concat(v10491, v10492, v10493, v10494, v10495, v10496, v10497, v10498)
  t138 = -(v12344)
  t139 = (v12390 - v12397)
  t140 = (v12407 + v12399)
  t141 = (v12504 * v12506)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2056)
  t157 = extract<55:48>(v2056)
  t158 = extract<47:40>(v2056)
  t159 = extract<39:32>(v2056)
  t160 = extract<31:24>(v2056)
  t161 = extract<23:16>(v2056)
  t162 = extract<15:8>(v2056)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<63:56>(v2055)
  t178 = extract<55:48>(v2055)
  t179 = extract<47:40>(v2055)
  t180 = extract<39:32>(v2055)
  t181 = extract<31:24>(v2055)
  t182 = extract<23:16>(v2055)
  t183 = extract<15:8>(v2055)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2247)
  t199 = extract<55:48>(v2247)
  t200 = extract<47:40>(v2247)
  t201 = extract<39:32>(v2247)
  t202 = extract<31:24>(v2247)
  t203 = extract<23:16>(v2247)
  t204 = extract<15:8>(v2247)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<31:0>(v3283)
  t227 = (v3516 - v3525)
  t228 = ((v3533 == 1) ? 0x1 : 0x0)
  t229 = extract<63:56>(v3362)
  t230 = extract<55:48>(v3362)
  t231 = extract<47:40>(v3362)
  t232 = extract<39:32>(v3362)
  t233 = extract<31:24>(v3362)
  t234 = extract<23:16>(v3362)
  t235 = extract<15:8>(v3362)
  t236 = extract<63:56>(v3523)
  t237 = extract<55:48>(v3523)
  t238 = extract<47:40>(v3523)
  t239 = extract<39:32>(v3523)
  t240 = extract<31:24>(v3523)
  t241 = extract<23:16>(v3523)
  t242 = extract<15:8>(v3523)
  t243 = (v3605 - v3625)
  t244 = ((v3633 == 1) ? 0x1 : 0x0)
  t245 = (v3692 - v3699)
  t246 = ((v3707 == 1) ? 0x1 : 0x0)
  t247 = extract<31:0>(v3635)
  t248 = ((((v3633 == 1) ? 0x1 : 0x0) & ((v3533 == 1) ? 0x1 : 0x0)) & ((v3707 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v3739)
  t250 = extract<63:56>(v3864)
  t251 = extract<55:48>(v3864)
  t252 = extract<47:40>(v3864)
  t253 = extract<39:32>(v3864)
  t254 = extract<31:24>(v3864)
  t255 = extract<23:16>(v3864)
  t256 = extract<15:8>(v3864)
  t257 = extract<63:56>(v3955)
  t258 = extract<55:48>(v3955)
  t259 = extract<47:40>(v3955)
  t260 = extract<39:32>(v3955)
  t261 = extract<31:24>(v3955)
  t262 = extract<23:16>(v3955)
  t263 = extract<15:8>(v3955)
  t264 = extract<63:56>(v3981)
  t265 = extract<55:48>(v3981)
  t266 = extract<47:40>(v3981)
  t267 = extract<39:32>(v3981)
  t268 = extract<31:24>(v3981)
  t269 = extract<23:16>(v3981)
  t270 = extract<15:8>(v3981)
  t271 = extract<63:56>(v3994)
  t272 = extract<55:48>(v3994)
  t273 = extract<47:40>(v3994)
  t274 = extract<39:32>(v3994)
  t275 = extract<31:24>(v3994)
  t276 = extract<23:16>(v3994)
  t277 = extract<15:8>(v3994)
  t278 = extract<63:56>(v4007)
  t279 = extract<55:48>(v4007)
  t280 = extract<47:40>(v4007)
  t281 = extract<39:32>(v4007)
  t282 = extract<31:24>(v4007)
  t283 = extract<23:16>(v4007)
  t284 = extract<15:8>(v4007)
  t285 = extract<63:56>(v4020)
  t286 = extract<55:48>(v4020)
  t287 = extract<47:40>(v4020)
  t288 = extract<39:32>(v4020)
  t289 = extract<31:24>(v4020)
  t290 = extract<23:16>(v4020)
  t291 = extract<15:8>(v4020)
  t292 = extract<63:56>(v4033)
  t293 = extract<55:48>(v4033)
  t294 = extract<47:40>(v4033)
  t295 = extract<39:32>(v4033)
  t296 = extract<31:24>(v4033)
  t297 = extract<23:16>(v4033)
  t298 = extract<15:8>(v4033)
  t299 = extract<63:56>(v4059)
  t300 = extract<55:48>(v4059)
  t301 = extract<47:40>(v4059)
  t302 = extract<39:32>(v4059)
  t303 = extract<31:24>(v4059)
  t304 = extract<23:16>(v4059)
  t305 = extract<15:8>(v4059)
  t306 = extract<63:56>(v4072)
  t307 = extract<55:48>(v4072)
  t308 = extract<47:40>(v4072)
  t309 = extract<39:32>(v4072)
  t310 = extract<31:24>(v4072)
  t311 = extract<23:16>(v4072)
  t312 = extract<15:8>(v4072)
  t313 = extract<63:56>(v4124)
  t314 = extract<55:48>(v4124)
  t315 = extract<47:40>(v4124)
  t316 = extract<39:32>(v4124)
  t317 = extract<31:24>(v4124)
  t318 = extract<23:16>(v4124)
  t319 = extract<15:8>(v4124)
  t320 = extract<63:56>(v8034)
  t321 = extract<55:48>(v8034)
  t322 = extract<47:40>(v8034)
  t323 = extract<39:32>(v8034)
  t324 = extract<31:24>(v8034)
  t325 = extract<23:16>(v8034)
  t326 = extract<15:8>(v8034)
  t327 = extract<63:56>(v8427)
  t328 = extract<55:48>(v8427)
  t329 = extract<47:40>(v8427)
  t330 = extract<39:32>(v8427)
  t331 = extract<31:24>(v8427)
  t332 = extract<23:16>(v8427)
  t333 = extract<15:8>(v8427)
  t334 = extract<63:56>(v8734)
  t335 = extract<55:48>(v8734)
  t336 = extract<47:40>(v8734)
  t337 = extract<39:32>(v8734)
  t338 = extract<31:24>(v8734)
  t339 = extract<23:16>(v8734)
  t340 = extract<15:8>(v8734)
  t341 = extract<63:56>(v8883)
  t342 = extract<55:48>(v8883)
  t343 = extract<47:40>(v8883)
  t344 = extract<39:32>(v8883)
  t345 = extract<31:24>(v8883)
  t346 = extract<23:16>(v8883)
  t347 = extract<15:8>(v8883)
  t348 = extract<63:56>(v8981)
  t349 = extract<55:48>(v8981)
  t350 = extract<47:40>(v8981)
  t351 = extract<39:32>(v8981)
  t352 = extract<31:24>(v8981)
  t353 = extract<23:16>(v8981)
  t354 = extract<15:8>(v8981)
  t355 = extract<63:56>(v8350)
  t356 = extract<55:48>(v8350)
  t357 = extract<47:40>(v8350)
  t358 = extract<39:32>(v8350)
  t359 = extract<31:24>(v8350)
  t360 = extract<23:16>(v8350)
  t361 = extract<15:8>(v8350)
  t362 = extract<63:56>(v9127)
  t363 = extract<55:48>(v9127)
  t364 = extract<47:40>(v9127)
  t365 = extract<39:32>(v9127)
  t366 = extract<31:24>(v9127)
  t367 = extract<23:16>(v9127)
  t368 = extract<15:8>(v9127)
  t369 = ((((v3707 == 1) ? 0x1 : 0x0) & ((v3633 == 1) ? 0x1 : 0x0)) & ((v3533 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v9591)
  t371 = extract<31:0>(v9146)
  t372 = extract<63:56>(v9778)
  t373 = extract<55:48>(v9778)
  t374 = extract<47:40>(v9778)
  t375 = extract<39:32>(v9778)
  t376 = extract<31:24>(v9146)
  t377 = extract<23:16>(v9146)
  t378 = extract<15:8>(v9146)
  t379 = concat(v9822, v9823, v9824, v9825, v9826, v9827, v9828, v9829, v9787, v9788, v9789, v9790, v9791, v9792, v9793, v9794)
  t380 = concat(v9136, v9137, v9138, v9139, v9140, v9141, v9142, v9143, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t381 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v9012, v9013, v9014, v9015, v9016, v9017, v9018, v9019)
  t382 = concat(v9001, v9002, v9003, v9004, v9005, v9006, v9007, v9008, v8990, v8991, v8992, v8993, v8994, v8995, v8996, v8997)
  t383 = concat(v8892, v8893, v8894, v8895, v8896, v8897, v8898, v8899, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t384 = concat(v8737, v8738, v8739, v8740, v8741, v8742, v8743, v8744, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t385 = extract<63:56>(v10389)
  t386 = extract<55:48>(v10389)
  t387 = extract<47:40>(v10389)
  t388 = extract<39:32>(v10389)
  t389 = extract<31:24>(v10389)
  t390 = extract<23:16>(v10389)
  t391 = extract<15:8>(v10389)
  t392 = extract<63:56>(v12113)
  t393 = extract<55:48>(v12113)
  t394 = extract<47:40>(v12113)
  t395 = extract<39:32>(v12113)
  t396 = extract<31:24>(v12113)
  t397 = extract<23:16>(v12113)
  t398 = extract<15:8>(v12113)
  t399 = extract<63:56>(v12126)
  t400 = extract<55:48>(v12126)
  t401 = extract<47:40>(v12126)
  t402 = extract<39:32>(v12126)
  t403 = extract<31:24>(v12126)
  t404 = extract<23:16>(v12126)
  t405 = extract<15:8>(v12126)
  t406 = extract<63:56>(v12358)
  t407 = extract<55:48>(v12358)
  t408 = extract<47:40>(v12358)
  t409 = extract<39:32>(v12358)
  t410 = extract<31:24>(v12358)
  t411 = extract<23:16>(v12358)
  t412 = extract<15:8>(v12358)
  t413 = extract<63:56>(v12421)
  t414 = extract<55:48>(v12421)
  t415 = extract<47:40>(v12421)
  t416 = extract<39:32>(v12421)
  t417 = extract<31:24>(v12421)
  t418 = extract<23:16>(v12421)
  t419 = extract<15:8>(v12421)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eed290: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181747ba0: mov rbp, rsp
    rbp = v2770;

    // 0x181747bb2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181747bba: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x181747bf7: mov rdx, rcx
    rdx = v2796;

    // 0x181747c2b: add r14, rcx
    r14 = v2923;

    // 0x181747c69: mov rsi, rdx
    rsi = v2854;

    // 0x181747c81: mov rdx, r8
    rdx = v2792;

    // 0x181747c84: xor rdx, rax
    rdx = v3042;

    // 0x181747c8b: mov rcx, rdx
    rcx = v3053;

    // 0x181747c92: mov rdi, rdx
    rdi = v3053;

    // 0x181747cad: mov rdx, r8
    rdx = v2792;

    // 0x181747cb0: xor rdx, rax
    rdx = v3093;

    // 0x181747cb7: mov rcx, rdx
    rcx = v3104;

    // 0x181747cbe: mov r9, rdx
    r9 = v3104;

    // 0x181747cd9: mov r10, r9
    r10 = v3140;

    // 0x181747ced: sete bl
    rbx = t1;

    // 0x181747cfd: mov rax, r8
    rax = v2792;

    // 0x181747d07: xor r8, rdi
    r8 = v3192;

    // 0x181747d0e: mov rcx, r8
    rcx = v3214;

    // 0x181747d15: mov r9, r8
    r9 = v3214;

    // 0x181747d29: mov rdx, r10
    rdx = v3164;

    // 0x181747d3d: sete r13b
    r13 = t2;

    // 0x181747d4f: mov r9, rax
    r9 = v3194;

    // 0x181747d52: xor r9, r8
    r9 = v3289;

    // 0x181747d59: mov rcx, r9
    rcx = v3300;

    // 0x181747d60: mov r10, r9
    r10 = v3300;

    // 0x181747d87: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x181747d99: mov r11, rsi
    r11 = v3362;

    // 0x181747d9c: xor r11, r10
    r11 = t3;

    // 0x181747d9f: imul r11, r10
    r11 = t4;

    // 0x181747da3: mov rcx, r11
    rcx = v3375;

    // 0x181747da6: shr rcx, 0x3c
    rcx = t5;

    // 0x181747daa: mov r8, r11
    r8 = v3375;

    // 0x181747dad: shr r8, 0x20
    r8 = t6;

    // 0x181747db1: shr r8, cl
    r8 = t7;

    // 0x181747db4: xor r8, r11
    r8 = t8;

    // 0x181747db7: imul r8, r10
    r8 = t9;

    // 0x181747dc5: mov r11, rsi
    r11 = v3362;

    // 0x181747dc8: xor r11, r10
    r11 = t10;

    // 0x181747dcb: imul r11, r10
    r11 = t11;

    // 0x181747dcf: mov rcx, r11
    rcx = v3426;

    // 0x181747dd2: shr rcx, 0x3c
    rcx = t12;

    // 0x181747dd6: mov rax, r11
    rax = v3426;

    // 0x181747dd9: shr rax, 0x20
    rax = t13;

    // 0x181747ddd: shr rax, cl
    rax = t14;

    // 0x181747de0: xor rax, r11
    rax = t15;

    // 0x181747de3: imul rax, r10
    rax = t16;

    // 0x181747de7: mov r10, rax
    r10 = v3462;

    // 0x181747dea: mov ecx, r13d
    rcx = t17;

    // 0x181747ded: and cl, bl
    rcx = t18;

    // 0x181747def: and cl, dl
    rcx = t18;

    // 0x181747dfb: mov r9, qword ptr [rbp - 0x68]
    r9 = v2956;

    // 0x181747e05: xor r8, r10
    r8 = t19;

    // 0x181747e08: mov r13, r10
    r13 = v3466;

    // 0x181747e18: sete al
    rax = t20;

    // 0x181747e28: mov rdx, rsi
    rdx = v3362;

    // 0x181747e32: mov r10, rsi
    r10 = v3362;

    // 0x181747e35: xor r10, r8
    r10 = t21;

    // 0x181747e38: imul r10, r8
    r10 = t22;

    // 0x181747e3c: mov rcx, r10
    rcx = v3565;

    // 0x181747e3f: shr rcx, 0x3c
    rcx = t23;

    // 0x181747e43: mov r11, r10
    r11 = v3565;

    // 0x181747e46: shr r11, 0x20
    r11 = t24;

    // 0x181747e4a: shr r11, cl
    r11 = t25;

    // 0x181747e4d: xor r11, r10
    r11 = t26;

    // 0x181747e50: imul r11, r8
    r11 = t27;

    // 0x181747e54: xor r11, r13
    r11 = t28;

    // 0x181747e57: mov rsi, r13
    rsi = v3523;

    // 0x181747e6e: sete r13b
    r13 = t29;

    // 0x181747e80: mov r10, rdx
    r10 = v3543;

    // 0x181747e83: xor r10, r8
    r10 = t30;

    // 0x181747e86: imul r10, r8
    r10 = t31;

    // 0x181747e8a: mov rcx, r10
    rcx = v3652;

    // 0x181747e8d: shr rcx, 0x3c
    rcx = t32;

    // 0x181747e91: mov r11, r10
    r11 = v3652;

    // 0x181747e94: shr r11, 0x20
    r11 = t33;

    // 0x181747e98: shr r11, cl
    r11 = t34;

    // 0x181747e9b: xor r11, r10
    r11 = t35;

    // 0x181747e9e: imul r11, r8
    r11 = t36;

    // 0x181747ea2: xor r11, rsi
    r11 = t37;

    // 0x181747eb2: sete r8b
    r8 = t38;

    // 0x181747ebe: mov ecx, r13d
    rcx = t39;

    // 0x181747ec1: and cl, al
    rcx = t40;

    // 0x181747ec3: and cl, r8b
    rcx = t41;

    // 0x181747ec6: movzx eax, cl
    rax = t42;

    // 0x181747ec9: mov r13, r9
    r13 = v3505;

    // 0x181747edd: or rax, rcx
    rax = v3763;

    // 0x181747ee0: mov r8, rax
    r8 = v3776;

    // 0x181747eec: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3029;

    // 0x181747f08: or rax, r8
    rax = v3828;

    // 0x181747f15: imul rcx, rax
    rcx = v3848;

    // 0x181747f26: imul rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181747f33: or rdx, rsi
    rdx = v3796;

    // 0x181747f36: or rdx, qword ptr [rbp - 0x78]
    rdx = v3879;

    // 0x181747f3a: or rdx, r8
    rdx = v3886;

    // 0x181747f4e: imul rax, rdx
    rax = v3911;

    // 0x181747f6f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181747f77: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181747f83: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181747f8f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181747f9b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181747faa: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181747fb9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181747fc8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181747fe6: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181747ff5: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x181748022: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181748031: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18174805a: mov r14, qword ptr [rbp - 0x18]
    r14 = v2854;

    // 0x181748061: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2882;

    // 0x181748065: mov rcx, rsi
    rcx = v4152;

    // 0x181748078: mov r15, qword ptr [rbp - 0x58]
    r15 = v2856;

    // 0x181748080: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x181748087: add rax, rdx
    rax = v4182;

    // 0x1817480ac: mov rcx, rsi
    rcx = v4152;

    // 0x1817480c6: add rax, rdx
    rax = v4246;

    // 0x1817480eb: mov rcx, rsi
    rcx = v4152;

    // 0x181748105: add rax, rdx
    rax = v4310;

    // 0x18174812a: mov rcx, rsi
    rcx = v4152;

    // 0x18174812d: mov r11, rsi
    r11 = v4152;

    // 0x181748147: add rax, rdx
    rax = v4376;

    // 0x181748179: mov rax, rdi
    rax = v4180;

    // 0x18174817c: mov r10, rdi
    r10 = v4180;

    // 0x18174819a: mov rdi, rax
    rdi = v4432;

    // 0x1817481aa: mov r8, r13
    r8 = v3743;

    // 0x181748202: mov r13, rdx
    r13 = v4546;

    // 0x18174823c: mov rbx, rdx
    rbx = v4622;

    // 0x181748265: mov rcx, r11
    rcx = v4352;

    // 0x18174827c: mov rcx, r13
    rcx = v4555;

    // 0x181748282: sub rcx, rdx
    rcx = v4704;

    // 0x181748295: add rax, rdx
    rax = v4730;

    // 0x18174829c: add rax, rsi
    rax = v4738;

    // 0x1817482c1: mov rcx, r11
    rcx = v4352;

    // 0x1817482d8: mov rcx, rbx
    rcx = v4631;

    // 0x1817482de: sub rcx, rdx
    rcx = v4808;

    // 0x1817482f1: add rax, rdx
    rax = v4834;

    // 0x1817482f8: add rax, rsi
    rax = v4842;

    // 0x1817482fb: mov rcx, rdi
    rcx = v4760;

    // 0x181748488: mov rax, qword ptr [rbp - 0x90]
    rax = v4901;

    // 0x18174849d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2854;

    // 0x1817484a4: mov r14, qword ptr [rbp - 0x10]
    r14 = v2882;

    // 0x1817484a8: mov rcx, r14
    rcx = v5497;

    // 0x1817484bb: mov r8, qword ptr [rbp - 0x58]
    r8 = v2856;

    // 0x1817484c3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4546;

    // 0x1817484cd: sub rcx, rdx
    rcx = v5527;

    // 0x1817484d0: mov rsi, rcx
    rsi = v5535;

    // 0x1817484e0: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x1817484e7: add rax, rdx
    rax = v5557;

    // 0x1817484ea: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2956;

    // 0x1817484f2: add rax, rcx
    rax = v5565;

    // 0x18174850f: mov rcx, rsi
    rcx = v5589;

    // 0x181748512: mov r9, rsi
    r9 = v5589;

    // 0x18174852b: mov rdi, rcx
    rdi = v5641;

    // 0x181748532: or rax, rdi
    rax = v5595;

    // 0x181748535: mov rdi, r9
    rdi = v5604;

    // 0x181748563: add rax, rcx
    rax = v5716;

    // 0x181748573: mov r9, r14
    r9 = v5497;

    // 0x181748576: mov rsi, r14
    rsi = v5497;

    // 0x18174858d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4622;

    // 0x181748594: sub rsi, rdi
    rsi = v5769;

    // 0x181748597: mov r8, rsi
    r8 = v5777;

    // 0x1817485aa: add rcx, rdi
    rcx = v5797;

    // 0x1817485b1: add rcx, rsi
    rcx = v5805;

    // 0x1817485d7: mov rcx, r14
    rcx = v5497;

    // 0x1817485ea: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3029;

    // 0x1817485ee: or rcx, rdx
    rcx = v5864;

    // 0x1817485f1: mov r14, rdx
    r14 = v5573;

    // 0x1817485f4: imul rsi, rcx
    rsi = v5856;

    // 0x1817485f8: mov r10, rcx
    r10 = v5866;

    // 0x1817485fb: mov rdi, r15
    rdi = v5555;

    // 0x181748630: mov rdx, rbx
    rdx = v5488;

    // 0x181748633: mov rcx, r9
    rcx = v5741;

    // 0x181748646: imul rsi, r10
    rsi = v5953;

    // 0x18174867c: mov r15, rbx
    r15 = v6003;

    // 0x181748690: mov rcx, r9
    rcx = v5741;

    // 0x1817486a3: imul rsi, r10
    rsi = v6058;

    // 0x1817486a7: mov rbx, r10
    rbx = v5879;

    // 0x1817486ae: mov r10, rdi
    r10 = v5881;

    // 0x1817486c4: mov rcx, r9
    rcx = v5741;

    // 0x1817486d7: imul rsi, rbx
    rsi = v6122;

    // 0x1817486e1: mov rsi, r8
    rsi = v5833;

    // 0x1817486ed: mov r10, rsi
    r10 = v6150;

    // 0x181748710: or r8, rsi
    r8 = v6171;

    // 0x181748713: mov rcx, r10
    rcx = v6169;

    // 0x181748745: add r8, rax
    r8 = v6298;

    // 0x1817488ad: mov r8, qword ptr [rbp - 0x18]
    r8 = v2854;

    // 0x1817488b4: mov r10, qword ptr [rbp - 0x88]
    r10 = v4451;

    // 0x1817488cb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2986;

    // 0x1817488e3: sub rcx, rax
    rcx = v6891;

    // 0x1817488f3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4582;

    // 0x181748908: mov r11, qword ptr [rbp - 0x68]
    r11 = v2956;

    // 0x181748910: add rdx, qword ptr [rbp - 0x80]
    rdx = v6003;

    // 0x181748925: mov r14, qword ptr [rbp - 0x10]
    r14 = v2882;

    // 0x181748929: mov rcx, r14
    rcx = v6971;

    // 0x18174893c: mov r12, qword ptr [rbp - 0x28]
    r12 = v5879;

    // 0x181748940: imul rsi, r12
    rsi = v6985;

    // 0x181748944: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x18174897b: mov r10, rbx
    r10 = v6836;

    // 0x18174897e: add rax, rbx
    rax = v6836;

    // 0x181748985: add r10, rsi
    r10 = v7061;

    // 0x18174898f: sub rcx, rsi
    rcx = v7053;

    // 0x1817489ac: mov rsi, r14
    rsi = v6971;

    // 0x1817489bf: imul rcx, r12
    rcx = v7133;

    // 0x1817489d7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4394;

    // 0x1817489de: mov r10, rdi
    r10 = v7174;

    // 0x1817489e1: xor r10, r8
    r10 = v7172;

    // 0x1817489e8: mov rcx, r10
    rcx = v7185;

    // 0x1817489ef: mov rsi, r10
    rsi = v7185;

    // 0x181748a06: mov r14, rdi
    r14 = v7174;

    // 0x181748a09: xor r14, rbx
    r14 = v7221;

    // 0x181748a10: mov rcx, r14
    rcx = v7232;

    // 0x181748a17: mov r10, r14
    r10 = v7232;

    // 0x181748a39: mov r14, rdi
    r14 = v7174;

    // 0x181748a3c: xor r14, rbx
    r14 = v7283;

    // 0x181748a43: mov rcx, r14
    rcx = v7294;

    // 0x181748a4a: mov r15, r14
    r15 = v7294;

    // 0x181748a82: mov rbx, rdi
    rbx = v7174;

    // 0x181748a85: xor rbx, r10
    rbx = v7360;

    // 0x181748a8c: mov rcx, rbx
    rcx = v7371;

    // 0x181748a93: mov r15, rbx
    r15 = v7371;

    // 0x181748ac0: mov r11, qword ptr [rbp - 0x18]
    r11 = v2854;

    // 0x181748ae2: mov r15, rdi
    r15 = v7174;

    // 0x181748ae5: xor r15, r14
    r15 = v7485;

    // 0x181748aec: mov rcx, r15
    rcx = v7496;

    // 0x181748af3: mov r12, r15
    r12 = v7496;

    // 0x181748afd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6943;

    // 0x181748b2c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4007;

    // 0x181748b33: mov r14, r10
    r14 = v7577;

    // 0x181748b36: xor r14, rax
    r14 = t43;

    // 0x181748b39: imul r14, rax
    r14 = t44;

    // 0x181748b3d: mov rcx, r14
    rcx = v7588;

    // 0x181748b40: shr rcx, 0x3c
    rcx = t45;

    // 0x181748b44: mov rsi, r14
    rsi = v7588;

    // 0x181748b47: shr rsi, 0x20
    rsi = t46;

    // 0x181748b4b: shr rsi, cl
    rsi = t47;

    // 0x181748b54: xor rsi, r14
    rsi = t48;

    // 0x181748b57: imul rsi, rax
    rsi = t49;

    // 0x181748b65: mov r8, r10
    r8 = v7577;

    // 0x181748b68: xor r8, rax
    r8 = t50;

    // 0x181748b6b: imul r8, rax
    r8 = t51;

    // 0x181748b6f: mov rcx, r8
    rcx = v7650;

    // 0x181748b72: shr rcx, 0x3c
    rcx = t52;

    // 0x181748b76: mov r14, r8
    r14 = v7650;

    // 0x181748b79: shr r14, 0x20
    r14 = t53;

    // 0x181748b7d: shr r14, cl
    r14 = t54;

    // 0x181748b80: xor r14, r8
    r14 = t55;

    // 0x181748b83: imul r14, rax
    r14 = t56;

    // 0x181748b87: mov rax, qword ptr [rbp - 0x58]
    rax = v2856;

    // 0x181748b9a: sub r11, rdi
    r11 = v7701;

    // 0x181748bb3: xor r14, rsi
    r14 = t57;

    // 0x181748bc2: xor r15, r14
    r15 = t58;

    // 0x181748bc5: setne bl
    rbx = t59;

    // 0x181748bd2: mov rax, r10
    rax = v7577;

    // 0x181748bd5: xor rax, r14
    rax = t60;

    // 0x181748bd8: imul rax, r14
    rax = t61;

    // 0x181748bdc: mov rcx, rax
    rcx = v7783;

    // 0x181748bdf: shr rcx, 0x3c
    rcx = t62;

    // 0x181748be3: mov r12, rax
    r12 = v7783;

    // 0x181748be6: shr r12, 0x20
    r12 = t63;

    // 0x181748bea: shr r12, cl
    r12 = t64;

    // 0x181748bff: xor r12, rax
    r12 = t65;

    // 0x181748c02: imul r12, r14
    r12 = t66;

    // 0x181748c06: xor r12, rsi
    r12 = t67;

    // 0x181748c16: xor rdx, r12
    rdx = t68;

    // 0x181748c19: setne r8b
    r8 = t69;

    // 0x181748c27: mov rax, r10
    rax = v7577;

    // 0x181748c2a: xor rax, r12
    rax = t70;

    // 0x181748c2d: imul rax, r12
    rax = t71;

    // 0x181748c31: mov rcx, rax
    rcx = v7868;

    // 0x181748c34: shr rcx, 0x3c
    rcx = t72;

    // 0x181748c38: mov r13, rax
    r13 = v7868;

    // 0x181748c3b: shr r13, 0x20
    r13 = t73;

    // 0x181748c3f: shr r13, cl
    r13 = t74;

    // 0x181748c42: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7075;

    // 0x181748c49: mov r9, qword ptr [rbp - 0x38]
    r9 = v6943;

    // 0x181748c4d: mov r14, qword ptr [rbp - 0x80]
    r14 = v7431;

    // 0x181748c55: xor r13, rax
    r13 = t75;

    // 0x181748c58: imul r13, r12
    r13 = t76;

    // 0x181748c5c: xor r13, rsi
    r13 = t77;

    // 0x181748c6c: xor rax, r13
    rax = t78;

    // 0x181748c6f: setne r9b
    r9 = t79;

    // 0x181748c73: or rdx, r15
    rdx = t80;

    // 0x181748c79: or rdx, rax
    rdx = t81;

    // 0x181748c7c: sete r13b
    r13 = t82;

    // 0x181748c8a: mov rdx, r10
    rdx = v7577;

    // 0x181748c8d: xor rdx, rax
    rdx = t83;

    // 0x181748c90: imul rdx, rax
    rdx = t84;

    // 0x181748c94: mov rcx, rdx
    rcx = v7984;

    // 0x181748c97: shr rcx, 0x3c
    rcx = t85;

    // 0x181748c9b: mov r15, rdx
    r15 = v7984;

    // 0x181748c9e: shr r15, 0x20
    r15 = t86;

    // 0x181748ca2: shr r15, cl
    r15 = t87;

    // 0x181748caf: mov r10, qword ptr [rbp - 0x10]
    r10 = v7153;

    // 0x181748cbb: xor r15, rdx
    r15 = t88;

    // 0x181748cbe: imul r15, rax
    r15 = t89;

    // 0x181748cc2: xor r15, rsi
    r15 = t90;

    // 0x181748cc9: mov rax, qword ptr [rbp - 0x60]
    rax = v3942;

    // 0x181748ccd: mov r14, rdi
    r14 = v7624;

    // 0x181748cd0: add rax, rdi
    rax = v8052;

    // 0x181748cd7: add r14, r11
    r14 = v7732;

    // 0x181748cda: mov rax, r15
    rax = v8034;

    // 0x181748cdd: sub rax, r14
    rax = v8083;

    // 0x181748cea: add rsi, rax
    rsi = t91;

    // 0x181748cf7: imul rax, qword ptr [rbp - 0xf0]
    rax = v8103;

    // 0x181748d0c: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x181748d21: xor rax, r12
    rax = v8125;

    // 0x181748d28: mov rcx, rax
    rcx = v8134;

    // 0x181748d2f: mov rdx, rax
    rdx = v8134;

    // 0x181748d44: mov rcx, rdx
    rcx = v8174;

    // 0x181748d5e: mov rax, qword ptr [rbp - 0x70]
    rax = v2986;

    // 0x181748d65: add r14, rsi
    r14 = v8212;

    // 0x181748d72: sub r12, r14
    r12 = v8244;

    // 0x181748d7d: sub rcx, r14
    rcx = v8181;

    // 0x181748d80: sub rcx, r12
    rcx = v8260;

    // 0x181748d90: or rbx, r8
    rbx = t92;

    // 0x181748d93: or r9, rbx
    r9 = t93;

    // 0x181748d96: or r9, qword ptr [rbp - 0xb0]
    r9 = t94;

    // 0x181748d9d: or r9, r10
    r9 = v8300;

    // 0x181748da0: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3783;

    // 0x181748da7: or r9, r8
    r9 = v8307;

    // 0x181748daa: mov r13, qword ptr [rbp - 0x78]
    r13 = v3487;

    // 0x181748dae: or r9, r13
    r9 = v8316;

    // 0x181748dbb: imul rcx, r9
    rcx = t95;

    // 0x181748dc9: add r11, rcx
    r11 = t96;

    // 0x181748dcc: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3362;

    // 0x181748dd3: imul r11, rbx
    r11 = t97;

    // 0x181748de1: xor rbx, rdi
    rbx = t98;

    // 0x181748de4: imul rbx, rdi
    rbx = t99;

    // 0x181748de8: mov rcx, rbx
    rcx = v8363;

    // 0x181748deb: shr rcx, 0x3c
    rcx = t100;

    // 0x181748def: mov r9, rbx
    r9 = v8363;

    // 0x181748df2: shr r9, 0x20
    r9 = t101;

    // 0x181748df6: shr r9, cl
    r9 = t102;

    // 0x181748e0b: sub rax, r14
    rax = v8398;

    // 0x181748e0e: sub rax, rsi
    rax = v8400;

    // 0x181748e11: xor r9, rbx
    r9 = t103;

    // 0x181748e14: imul r9, rdi
    r9 = t104;

    // 0x181748e18: xor r9, qword ptr [rbp - 0xa0]
    r9 = t105;

    // 0x181748e26: mov rcx, r9
    rcx = v8427;

    // 0x181748e29: sub rcx, r14
    rcx = v8445;

    // 0x181748e2c: sub rcx, r12
    rcx = v8447;

    // 0x181748e2f: sub rcx, rdx
    rcx = v8455;

    // 0x181748e32: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3763;

    // 0x181748e3d: sub rcx, rax
    rcx = v8463;

    // 0x181748e4a: add rdx, rcx
    rdx = t106;

    // 0x181748e4d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7732;

    // 0x181748e51: add rcx, qword ptr [rbp - 0x20]
    rcx = v8056;

    // 0x181748e55: add rcx, qword ptr [rbp - 0x48]
    rcx = v8497;

    // 0x181748e59: add rcx, rsi
    rcx = v8505;

    // 0x181748e5c: add rcx, rax
    rcx = v8513;

    // 0x181748e6c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3745;

    // 0x181748e74: add rax, rdx
    rax = v8531;

    // 0x181748e77: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x181748e8b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3955;

    // 0x181748e92: imul rax, rcx
    rax = t107;

    // 0x181748e96: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4328;

    // 0x181748e9d: sub rcx, rsi
    rcx = v8568;

    // 0x181748ea0: mov rdx, rcx
    rdx = v8576;

    // 0x181748ea3: mov r12, qword ptr [rbp - 0x28]
    r12 = v7719;

    // 0x181748eab: sub rax, rsi
    rax = v8570;

    // 0x181748eae: add rsi, rdx
    rsi = v8588;

    // 0x181748eb1: sub rax, rdx
    rax = v8592;

    // 0x181748eb4: sub rcx, rdx
    rcx = v8576;

    // 0x181748eb7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8194;

    // 0x181748ebf: add rsi, rax
    rsi = v8626;

    // 0x181748ec2: sub rcx, rax
    rcx = v8616;

    // 0x181748ec5: mov rax, r8
    rax = v8314;

    // 0x181748ec8: mov r8, r10
    r8 = v8254;

    // 0x181748ecf: or rax, r10
    rax = v8254;

    // 0x181748ed2: or r12, rdx
    r12 = v8624;

    // 0x181748edc: or r12, r13
    r12 = v8323;

    // 0x181748edf: or r12, rax
    r12 = v8661;

    // 0x181748ee2: or rax, r13
    rax = v8323;

    // 0x181748ee5: mov rdi, r13
    rdi = v8323;

    // 0x181748eec: add rcx, rsi
    rcx = v8630;

    // 0x181748eef: mov r10, r9
    r10 = v8553;

    // 0x181748ef6: mov rax, qword ptr [rbp - 0x120]
    rax = v3864;

    // 0x181748f01: mov rax, rdx
    rax = v8624;

    // 0x181748f04: mov r13, rdx
    r13 = v8624;

    // 0x181748f07: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3981;

    // 0x181748f2e: add rcx, rsi
    rcx = v8751;

    // 0x181748f31: mov r9, rdi
    r9 = v8707;

    // 0x181748f34: or r9, r8
    r9 = v8648;

    // 0x181748f41: imul rax, rsi
    rax = t108;

    // 0x181748f45: add rax, rdx
    rax = v8788;

    // 0x181748f4c: add rcx, rax
    rcx = v8769;

    // 0x181748f4f: sub rdx, rax
    rdx = v8765;

    // 0x181748f52: mov rax, rdx
    rax = v8812;

    // 0x181748f55: sub rax, rsi
    rax = t109;

    // 0x181748f73: add rdi, rax
    rdi = t110;

    // 0x181748f7a: add rcx, rdi
    rcx = v8804;

    // 0x181748f7d: sub rdx, rdi
    rdx = v8812;

    // 0x181748f80: mov rdi, rbx
    rdi = v8539;

    // 0x181748f87: add rdx, rcx
    rdx = v8861;

    // 0x181748f8e: mov rax, r9
    rax = v8779;

    // 0x181748f95: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3994;

    // 0x181748fae: add rcx, rsi
    rcx = v8915;

    // 0x181748fbb: imul rdx, rsi
    rdx = t111;

    // 0x181748fcd: add rdx, rsi
    rdx = v8937;

    // 0x181748fd4: mov rbx, r14
    rbx = v8471;

    // 0x181748fd7: add rcx, rdx
    rcx = v8927;

    // 0x181748fda: sub rsi, rdx
    rsi = v8943;

    // 0x181748fe1: add rsi, rcx
    rsi = v8961;

    // 0x181748ff9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4007;

    // 0x181749000: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5589;

    // 0x181749007: sub rcx, rdx
    rcx = v9022;

    // 0x18174900e: add rcx, rdx
    rcx = v9024;

    // 0x181749018: mov r15, r10
    r15 = v8721;

    // 0x18174901b: mov rax, r13
    rax = v8749;

    // 0x18174901e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4020;

    // 0x181749037: add rcx, rsi
    rcx = v9061;

    // 0x181749044: imul rdx, rsi
    rdx = t112;

    // 0x181749056: add rdx, rsi
    rdx = v9083;

    // 0x18174905d: add rcx, rdx
    rcx = v9073;

    // 0x181749060: sub rsi, rdx
    rsi = v9089;

    // 0x181749063: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3783;

    // 0x18174906e: add rsi, rcx
    rsi = v9105;

    // 0x181749078: mov r11, qword ptr [rbp - 0x148]
    r11 = v4033;

    // 0x18174907f: mov rax, r11
    rax = v9146;

    // 0x181749082: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4200;

    // 0x181749089: sub rax, rcx
    rax = v9148;

    // 0x181749090: add rax, rcx
    rax = v9150;

    // 0x18174909a: mov rax, qword ptr [rbp - 0x150]
    rax = v4046;

    // 0x1817490a1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4760;

    // 0x1817490a8: sub rax, rcx
    rax = v9183;

    // 0x1817490af: add rax, rcx
    rax = v9185;

    // 0x1817490c3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4059;

    // 0x1817490ca: imul rax, rcx
    rax = t113;

    // 0x1817490d8: imul rdx, rcx
    rdx = t114;

    // 0x1817490dc: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4394;

    // 0x1817490e3: sub rcx, r8
    rcx = v9220;

    // 0x1817490e6: mov rsi, rcx
    rsi = v9234;

    // 0x1817490ee: add r8, rsi
    r8 = v9244;

    // 0x1817490f1: sub rax, r8
    rax = v9222;

    // 0x1817490f8: sub rdx, r8
    rdx = v9228;

    // 0x1817490fb: add r8, rax
    r8 = v9264;

    // 0x1817490fe: sub rdx, rax
    rdx = v9268;

    // 0x181749101: add rax, rsi
    rax = v9244;

    // 0x181749104: sub rcx, rax
    rcx = v9234;

    // 0x181749107: mov r10, qword ptr [rbp - 0x10]
    r10 = v8254;

    // 0x18174910f: add r8, rdx
    r8 = v9310;

    // 0x181749112: sub rcx, rdx
    rcx = v9300;

    // 0x181749115: mov rax, rdi
    rax = v9121;

    // 0x181749118: mov r9, qword ptr [rbp - 0x78]
    r9 = v3487;

    // 0x18174911c: or rax, r9
    rax = v9332;

    // 0x181749123: add rcx, r8
    rcx = v9314;

    // 0x181749137: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4072;

    // 0x18174913e: imul rax, rdx
    rax = t115;

    // 0x18174914c: imul rcx, rdx
    rcx = t116;

    // 0x181749150: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4880;

    // 0x181749157: sub rdx, rdi
    rdx = v9366;

    // 0x18174915a: mov rsi, rdx
    rsi = v9380;

    // 0x18174915d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8668;

    // 0x181749168: add rdi, rsi
    rdi = v9392;

    // 0x18174916b: sub rax, rdi
    rax = v9368;

    // 0x181749172: add rsi, rax
    rsi = v9412;

    // 0x181749175: sub rdx, rsi
    rdx = v9380;

    // 0x181749178: mov rsi, r9
    rsi = v9332;

    // 0x18174917b: or rsi, rbx
    rsi = v8959;

    // 0x181749182: sub rcx, rdi
    rcx = v9374;

    // 0x181749189: sub rcx, rax
    rcx = v9445;

    // 0x18174918c: add rsi, rdx
    rsi = v9441;

    // 0x18174918f: sub rcx, rdx
    rcx = v9455;

    // 0x181749192: mov r13, qword ptr [rbp - 0x50]
    r13 = v3745;

    // 0x18174919a: add rcx, rsi
    rcx = v9463;

    // 0x1817491ae: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4098;

    // 0x1817491b5: sub rdi, r8
    rdi = v9508;

    // 0x1817491bd: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4085;

    // 0x1817491c4: sbb rsi, r9
    rsi = v9520;

    // 0x1817491d0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2856;

    // 0x1817491d4: mov r10, qword ptr [rbp - 0x68]
    r10 = v2956;

    // 0x1817491db: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2986;

    // 0x1817491e6: mov cl, byte ptr [rbp - 1]
    rcx = t117;

    // 0x1817491e9: and cl, byte ptr [rbp - 2]
    rcx = t118;

    // 0x1817491ec: and cl, byte ptr [rbp - 3]
    rcx = t119;

    // 0x1817491ef: movzx ecx, cl
    rcx = t120;

    // 0x1817491fa: mov r10, qword ptr [rbp - 0x30]
    r10 = v8194;

    // 0x181749203: mov rax, rcx
    rax = v9625;

    // 0x18174920d: mov rcx, rsi
    rcx = v9639;

    // 0x181749210: add rcx, rdx
    rcx = v9635;

    // 0x181749213: add rax, r8
    rax = v9506;

    // 0x181749227: mov eax, r11d
    rax = t121;

    // 0x181749234: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4111;

    // 0x18174923f: sub rdx, rax
    rdx = t122;

    // 0x181749246: add rdx, rax
    rdx = v9692;

    // 0x181749249: sub rcx, rdx
    rcx = t123;

    // 0x181749251: add rcx, rdx
    rcx = v9714;

    // 0x18174925e: sub rax, rcx
    rax = t124;

    // 0x181749265: add rax, rcx
    rax = v9734;

    // 0x181749272: sub rcx, rax
    rcx = t125;

    // 0x181749279: add rcx, rax
    rcx = v9756;

    // 0x181749283: mov rax, qword ptr [rbp - 0x188]
    rax = v4124;

    // 0x18174928a: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4264;

    // 0x181749291: sub rax, rcx
    rax = v9797;

    // 0x181749298: add rax, rcx
    rax = v9799;

    // 0x1817492a2: mov rax, qword ptr [rbp - 0x190]
    rax = v3927;

    // 0x1817492ba: add rax, qword ptr [rbp - 0x38]
    rax = t126;

    // 0x1817492be: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3942;

    // 0x1817492c2: mov r14, qword ptr [rbp - 0xb0]
    r14 = v8427;

    // 0x1817492c9: add r14, rcx
    r14 = t127;

    // 0x1817492cc: mov r9, qword ptr [rbp - 0x98]
    r9 = v6150;

    // 0x1817492d3: sub rcx, r9
    rcx = v9855;

    // 0x1817492e3: mov r11, qword ptr [rbp - 0x28]
    r11 = v7719;

    // 0x1817492eb: sub rcx, rdx
    rcx = v9869;

    // 0x1817492ee: add rax, rcx
    rax = t128;

    // 0x1817492f1: mov rbx, r10
    rbx = v9616;

    // 0x1817492f8: sub rcx, rax
    rcx = v9893;

    // 0x18174930d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8174;

    // 0x181749317: sub rdi, rsi
    rdi = v9939;

    // 0x18174931a: mov r8, rdi
    r8 = v9947;

    // 0x18174932e: mov r10, r9
    r10 = v9867;

    // 0x181749331: add r8, rax
    r8 = v9911;

    // 0x181749334: mov r13, qword ptr [rbp - 0x78]
    r13 = v3487;

    // 0x181749340: add r8, r9
    r8 = v9985;

    // 0x181749343: sub rcx, r9
    rcx = v9915;

    // 0x181749353: add rax, r10
    rax = v9969;

    // 0x181749356: add rax, rdx
    rax = v9889;

    // 0x181749359: add rax, rsi
    rax = v9933;

    // 0x18174935c: add rax, rdi
    rax = v9981;

    // 0x18174935f: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3763;

    // 0x18174936a: add r8, r9
    r8 = v10047;

    // 0x18174936d: add rax, r9
    rax = v10047;

    // 0x18174937a: sub rcx, rax
    rcx = v10067;

    // 0x18174937d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3745;

    // 0x181749385: add rcx, r8
    rcx = v10051;

    // 0x18174939d: mov rdx, r14
    rdx = v9859;

    // 0x1817493a0: sub rdx, rax
    rdx = t129;

    // 0x1817493ad: add rcx, rdx
    rcx = t130;

    // 0x1817493c1: add rdx, rcx
    rdx = v10133;

    // 0x1817493d5: mov r10, qword ptr [rbp - 0x198]
    r10 = v3968;

    // 0x1817493f4: mov r8, r11
    r8 = v9887;

    // 0x181749413: add rcx, r8
    rcx = v10209;

    // 0x18174941a: sub r8, rcx
    r8 = v10205;

    // 0x181749427: add rdx, r8
    rdx = v10231;

    // 0x18174942f: sub r8, rdx
    r8 = v10223;

    // 0x18174943c: add rsi, r8
    rsi = v10253;

    // 0x181749443: sub r8, rsi
    r8 = v10245;

    // 0x181749450: add rdi, r8
    rdi = v10275;

    // 0x181749457: sub r8, rdi
    r8 = v10267;

    // 0x18174945a: mov r11, r8
    r11 = v10289;

    // 0x181749467: add r8, r11
    r8 = v10299;

    // 0x18174946e: add rax, r10
    rax = v10166;

    // 0x181749471: add rax, rcx
    rax = v10313;

    // 0x181749474: add rax, rdx
    rax = v10321;

    // 0x181749477: add rax, rsi
    rax = v10329;

    // 0x18174947a: add rax, rdi
    rax = v10337;

    // 0x18174947d: add rax, r8
    rax = v10345;

    // 0x181749490: mov r12, r15
    r12 = v9057;

    // 0x18174949a: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10145;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10176;

    // 0x180390c4e: mov rsp, r12
    rsp = v10379;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t131;
    zmm0 = t132;
    zmm0 = t133;
    zmm0 = t134;
    zmm0 = t135;
    zmm0 = t136;

    // 0x180390c85: mov r12, rsp
    r12 = v11197;

    // 0x1812db9e3: mov rbp, rsp
    rbp = v11289;

    // 0x1812db9f2: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v11250;

    // 0x1812dba0c: mov rdi, rcx
    rdi = v11332;

    // 0x1812dba3f: mov r9, rcx
    r9 = v11378;

    // 0x1812dba4c: mov rsi, r8
    rsi = v11311;

    // 0x1812dba4f: xor rsi, rax
    rsi = v11388;

    // 0x1812dba56: mov rcx, rsi
    rcx = v11399;

    // 0x1812dba5d: mov rdx, rsi
    rdx = v11399;

    // 0x1812dba6f: mov r13, rdi
    r13 = v11334;

    // 0x1812dba83: mov rsi, r8
    rsi = v11311;

    // 0x1812dba86: xor rsi, rax
    rsi = v11456;

    // 0x1812dba8d: mov rcx, rsi
    rcx = v11467;

    // 0x1812dba94: mov rdi, rsi
    rdi = v11467;

    // 0x1812dba9b: shr rdi, cl
    rdi = v11482;

    // 0x1812dbabf: mov r9, r8
    r9 = v11311;

    // 0x1812dbac2: xor r9, rdi
    r9 = v11524;

    // 0x1812dbac9: mov rcx, r9
    rcx = v11535;

    // 0x1812dbad0: mov rsi, r9
    rsi = v11535;

    // 0x1812dbaee: mov r9, r8
    r9 = v11311;

    // 0x1812dbaf1: xor r9, rdi
    r9 = v11582;

    // 0x1812dbaf8: mov rcx, r9
    rcx = v11593;

    // 0x1812dbaff: mov r10, r9
    r10 = v11593;

    // 0x1812dbb40: xor r8, r10
    r8 = v11674;

    // 0x1812dbb47: mov rcx, r8
    rcx = v11683;

    // 0x1812dbb4e: mov r9, r8
    r9 = v11683;

    // 0x1812dbb88: mov r8, r14
    r8 = v11712;

    // 0x1812dbb8b: xor r8, r10
    r8 = v11751;

    // 0x1812dbb92: mov rcx, r8
    rcx = v11762;

    // 0x1812dbb99: mov rdx, r8
    rdx = v11762;

    // 0x1812dbbb7: mov r9, r14
    r9 = v11712;

    // 0x1812dbbba: xor r9, rsi
    r9 = v11809;

    // 0x1812dbbc1: mov rcx, r9
    rcx = v11820;

    // 0x1812dbbc8: mov rax, r9
    rax = v11820;

    // 0x1812dbbd2: mov r11, r13
    r11 = v11443;

    // 0x1812dbbfd: mov rsi, r14
    rsi = v11712;

    // 0x1812dbc00: xor rsi, rdx
    rsi = v11889;

    // 0x1812dbc07: mov rcx, rsi
    rcx = v11900;

    // 0x1812dbc0e: mov r9, rsi
    r9 = v11900;

    // 0x1812dbc1b: mov rcx, qword ptr [r12]
    rcx = v11229;

    // 0x1812dbc1f: add rcx, r15
    rcx = v11936;

    // 0x1812dbc44: mov rdx, rbx
    rdx = v11851;

    // 0x1812dbc5e: mov rbx, r8
    rbx = v12004;

    // 0x1812dbc61: sub rbx, r15
    rbx = v12006;

    // 0x1812dbc78: mov rdi, r14
    rdi = v11712;

    // 0x1812dbc7b: xor rdi, r13
    rdi = v12029;

    // 0x1812dbc82: mov rcx, rdi
    rcx = v12040;

    // 0x1812dbc89: mov r10, rdi
    r10 = v12040;

    // 0x1812dbc9a: mov rdi, r11
    rdi = v11849;

    // 0x1812dbcb2: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8883;

    // 0x1812dbcbb: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8981;

    // 0x1812dbcc7: mov r13, qword ptr [r12 + 0xa0]
    r13 = v8350;

    // 0x1812dbcdb: mov rcx, qword ptr [r12 + 0x170]
    rcx = t137;

    // 0x1812dbcf7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11428;

    // 0x1812dbcfb: mov rdx, qword ptr [rdx + rcx]
    rdx = v9345;

    // 0x1812dbd11: xor r14, r10
    r14 = v12190;

    // 0x1812dbd18: mov rcx, r14
    rcx = v12199;

    // 0x1812dbd1f: mov r11, r14
    r11 = v12199;

    // 0x1812dbd26: shr r11, cl
    r11 = v12214;

    // 0x1812dbd35: sub r11, r15
    r11 = v12246;

    // 0x1812dbd38: sub r11, rbx
    r11 = v12253;

    // 0x1812dbd48: add rbx, qword ptr [rbp - 8]
    rbx = v11938;

    // 0x1812dbd5d: add rax, rcx
    rax = v12289;

    // 0x1812dbd67: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11851;

    // 0x1812dbd79: add rcx, r8
    rcx = v12323;

    // 0x1812dbd80: or rsi, rdi
    rsi = v12317;

    // 0x1812dbd83: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12113;

    // 0x1812dbd87: sub rdx, rdi
    rdx = t138;

    // 0x1812dbd8e: add rdx, rdi
    rdx = v12344;

    // 0x1812dbda8: mov r8, qword ptr [rbp - 0x18]
    r8 = v12126;

    // 0x1812dbdac: sub rdx, r8
    rdx = t139;

    // 0x1812dbdb9: add rdi, rdx
    rdi = t140;

    // 0x1812dbdc0: add rdi, r8
    rdi = v12397;

    // 0x1812dbdcb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12167;

    // 0x1812dbdcf: sub r13, rdx
    r13 = v12139;

    // 0x1812dbdd6: add r13, rdx
    r13 = v12440;

    // 0x1812dbdeb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12141;

    // 0x1812dbdf7: add rdx, rdi
    rdx = v12475;

    // 0x1812dbe0c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12154;

    // 0x1812dbe10: imul rdx, rdi
    rdx = t141;

    // 0x1812dbe18: add rdx, rdi
    rdx = v12506;

    // 0x1812dbe23: add rcx, r9
    rcx = v11996;

    // 0x1812dbe3a: pop rbp
    rbp = v10389;

    // 0x1803bc690: mov rsp, r12
    rsp = v11206;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8734;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12358;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12421;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12454;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9127;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12485;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12516;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803bc6a0: ret
    rsp = 0x7fff001ff190;

    // 0x1803a2615: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x1803a261a;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee7f = t149;
    *(uint8_t*)0x7fff001fee7e = t150;
    *(uint8_t*)0x7fff001fee7d = t151;
    *(uint8_t*)0x7fff001fee7c = t152;
    *(uint8_t*)0x7fff001fee7b = t153;
    *(uint8_t*)0x7fff001fee7a = t154;
    *(uint8_t*)0x7fff001fee79 = t155;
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
    *(uint8_t*)0x7fff001fee27 = t156;
    *(uint8_t*)0x7fff001fee26 = t157;
    *(uint8_t*)0x7fff001fee25 = t158;
    *(uint8_t*)0x7fff001fee24 = t159;
    *(uint8_t*)0x7fff001fee23 = t160;
    *(uint8_t*)0x7fff001fee22 = t161;
    *(uint8_t*)0x7fff001fee21 = t162;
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
    *(uint8_t*)0x7fff001feebf = t163;
    *(uint8_t*)0x7fff001feebe = t164;
    *(uint8_t*)0x7fff001feebd = t165;
    *(uint8_t*)0x7fff001feebc = t166;
    *(uint8_t*)0x7fff001feebb = t167;
    *(uint8_t*)0x7fff001feeba = t168;
    *(uint8_t*)0x7fff001feeb9 = t169;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t170;
    *(uint8_t*)0x7fff001feec6 = t171;
    *(uint8_t*)0x7fff001feec5 = t172;
    *(uint8_t*)0x7fff001feec4 = t173;
    *(uint8_t*)0x7fff001feec3 = t174;
    *(uint8_t*)0x7fff001feec2 = t175;
    *(uint8_t*)0x7fff001feec1 = t176;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t177;
    *(uint8_t*)0x7fff001feee6 = t178;
    *(uint8_t*)0x7fff001feee5 = t179;
    *(uint8_t*)0x7fff001feee4 = t180;
    *(uint8_t*)0x7fff001feee3 = t181;
    *(uint8_t*)0x7fff001feee2 = t182;
    *(uint8_t*)0x7fff001feee1 = t183;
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
    *(uint8_t*)0x7fff001feeff = t184;
    *(uint8_t*)0x7fff001feefe = t185;
    *(uint8_t*)0x7fff001feefd = t186;
    *(uint8_t*)0x7fff001feefc = t187;
    *(uint8_t*)0x7fff001feefb = t188;
    *(uint8_t*)0x7fff001feefa = t189;
    *(uint8_t*)0x7fff001feef9 = t190;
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
    *(uint8_t*)0x7fff001fef0f = t191;
    *(uint8_t*)0x7fff001fef0e = t192;
    *(uint8_t*)0x7fff001fef0d = t193;
    *(uint8_t*)0x7fff001fef0c = t194;
    *(uint8_t*)0x7fff001fef0b = t195;
    *(uint8_t*)0x7fff001fef0a = t196;
    *(uint8_t*)0x7fff001fef09 = t197;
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
    *(uint8_t*)0x7fff001fef37 = t198;
    *(uint8_t*)0x7fff001fef36 = t199;
    *(uint8_t*)0x7fff001fef35 = t200;
    *(uint8_t*)0x7fff001fef34 = t201;
    *(uint8_t*)0x7fff001fef33 = t202;
    *(uint8_t*)0x7fff001fef32 = t203;
    *(uint8_t*)0x7fff001fef31 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t212;
    *(uint8_t*)0x7fff001fef7e = t213;
    *(uint8_t*)0x7fff001fef7d = t214;
    *(uint8_t*)0x7fff001fef7c = t215;
    *(uint8_t*)0x7fff001fef7b = t216;
    *(uint8_t*)0x7fff001fef7a = t217;
    *(uint8_t*)0x7fff001fef79 = t218;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t219;
    *(uint8_t*)0x7fff001fefbe = t220;
    *(uint8_t*)0x7fff001fefbd = t221;
    *(uint8_t*)0x7fff001fefbc = t222;
    *(uint8_t*)0x7fff001fefbb = t223;
    *(uint8_t*)0x7fff001fefba = t224;
    *(uint8_t*)0x7fff001fefb9 = t225;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a2624: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eed2a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eed2b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181747b9f: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181747bdb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdd18223b97aad3a3;

    // 0x181747be1: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2824;

    // 0x181747bf4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdd18223b97aad3a4;

    // 0x181747bfe: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2856;

    // 0x181747c09: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x181747c10: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x181747c3a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x68d9c9d1ce50eac6;

    // 0x181747c40: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2956;

    // 0x181747c50: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbc5ea9796874b5ce;

    // 0x181747c56: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2986;

    // 0x181747c66: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbc5ea9796874b5cd;

    // 0x181747c6c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x21;
    *(uint8_t*)0x7fff001fee1e = 0x96;
    *(uint8_t*)0x7fff001fee1d = 0x13;
    *(uint8_t*)0x7fff001fee1c = 0xcf;
    *(uint8_t*)0x7fff001fee1b = 0x86;
    *(uint8_t*)0x7fff001fee1a = 0xf;
    *(uint8_t*)0x7fff001fee19 = 0x8a;
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x181747c73: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3029;

    // 0x181747ce9: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3168;

    // 0x181747cf0: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x181747d00: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x181747d2c: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3164;

    // 0x181747d41: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181747d84: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181747dea: mov ecx, r13d
    *(bytes<0>*)<sym> = t226;

    // 0x181747df7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3487;

    // 0x181747e15: cmp r8, rcx
    *(bytes<0>*)<sym> = t227;

    // 0x181747e1b: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t228;
    *(uint8_t*)0x7fff001fee2d = t228;

    // 0x181747e2b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t229;
    *(uint8_t*)0x7fff001fed0e = t230;
    *(uint8_t*)0x7fff001fed0d = t231;
    *(uint8_t*)0x7fff001fed0c = t232;
    *(uint8_t*)0x7fff001fed0b = t233;
    *(uint8_t*)0x7fff001fed0a = t234;
    *(uint8_t*)0x7fff001fed09 = t235;
    *(uint64_t*)0x7fff001fed08 = v3362;

    // 0x181747e5a: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t236;
    *(uint8_t*)0x7fff001fed96 = t237;
    *(uint8_t*)0x7fff001fed95 = t238;
    *(uint8_t*)0x7fff001fed94 = t239;
    *(uint8_t*)0x7fff001fed93 = t240;
    *(uint8_t*)0x7fff001fed92 = t241;
    *(uint8_t*)0x7fff001fed91 = t242;
    *(uint64_t*)0x7fff001fed90 = v3523;

    // 0x181747e6b: cmp r11, rcx
    *(bytes<0>*)<sym> = t243;

    // 0x181747e72: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t244;
    *(uint8_t*)0x7fff001fee2e = t244;

    // 0x181747eaf: cmp r11, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x181747eb6: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t246;
    *(uint8_t*)0x7fff001fee2f = t246;

    // 0x181747ebe: mov ecx, r13d
    *(bytes<0>*)<sym> = t247;

    // 0x181747ec6: movzx eax, cl
    *(bytes<0>*)<sym> = t248;
    *(bytes<0>*)<sym> = t249;

    // 0x181747ecf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3745;

    // 0x181747ed6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3763;

    // 0x181747f01: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3783;

    // 0x181747f2c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t250;
    *(uint8_t*)0x7fff001fed16 = t251;
    *(uint8_t*)0x7fff001fed15 = t252;
    *(uint8_t*)0x7fff001fed14 = t253;
    *(uint8_t*)0x7fff001fed13 = t254;
    *(uint8_t*)0x7fff001fed12 = t255;
    *(uint8_t*)0x7fff001fed11 = t256;
    *(uint64_t*)0x7fff001fed10 = v3864;

    // 0x181747f3d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3893;

    // 0x181747f68: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3927;

    // 0x181747f73: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xab;
    *(uint8_t*)0x7fff001fedd6 = 0x3d;
    *(uint8_t*)0x7fff001fedd5 = 0x39;
    *(uint8_t*)0x7fff001fedd4 = 0xe6;
    *(uint8_t*)0x7fff001fedd3 = 0x92;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0x2a;
    *(uint64_t*)0x7fff001fedd0 = v3942;

    // 0x181747f7c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t257;
    *(uint8_t*)0x7fff001fed26 = t258;
    *(uint8_t*)0x7fff001fed25 = t259;
    *(uint8_t*)0x7fff001fed24 = t260;
    *(uint8_t*)0x7fff001fed23 = t261;
    *(uint8_t*)0x7fff001fed22 = t262;
    *(uint8_t*)0x7fff001fed21 = t263;
    *(uint64_t*)0x7fff001fed20 = v3955;

    // 0x181747f88: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v3968;

    // 0x181747f94: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t264;
    *(uint8_t*)0x7fff001fed1e = t265;
    *(uint8_t*)0x7fff001fed1d = t266;
    *(uint8_t*)0x7fff001fed1c = t267;
    *(uint8_t*)0x7fff001fed1b = t268;
    *(uint8_t*)0x7fff001fed1a = t269;
    *(uint8_t*)0x7fff001fed19 = t270;
    *(uint64_t*)0x7fff001fed18 = v3981;

    // 0x181747fa3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t271;
    *(uint8_t*)0x7fff001fed06 = t272;
    *(uint8_t*)0x7fff001fed05 = t273;
    *(uint8_t*)0x7fff001fed04 = t274;
    *(uint8_t*)0x7fff001fed03 = t275;
    *(uint8_t*)0x7fff001fed02 = t276;
    *(uint8_t*)0x7fff001fed01 = t277;
    *(uint64_t*)0x7fff001fed00 = v3994;

    // 0x181747fb2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t278;
    *(uint8_t*)0x7fff001fed76 = t279;
    *(uint8_t*)0x7fff001fed75 = t280;
    *(uint8_t*)0x7fff001fed74 = t281;
    *(uint8_t*)0x7fff001fed73 = t282;
    *(uint8_t*)0x7fff001fed72 = t283;
    *(uint8_t*)0x7fff001fed71 = t284;
    *(uint64_t*)0x7fff001fed70 = v4007;

    // 0x181747fc1: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t285;
    *(uint8_t*)0x7fff001fecf6 = t286;
    *(uint8_t*)0x7fff001fecf5 = t287;
    *(uint8_t*)0x7fff001fecf4 = t288;
    *(uint8_t*)0x7fff001fecf3 = t289;
    *(uint8_t*)0x7fff001fecf2 = t290;
    *(uint8_t*)0x7fff001fecf1 = t291;
    *(uint64_t*)0x7fff001fecf0 = v4020;

    // 0x181747fd0: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t292;
    *(uint8_t*)0x7fff001fecee = t293;
    *(uint8_t*)0x7fff001feced = t294;
    *(uint8_t*)0x7fff001fecec = t295;
    *(uint8_t*)0x7fff001feceb = t296;
    *(uint8_t*)0x7fff001fecea = t297;
    *(uint8_t*)0x7fff001fece9 = t298;
    *(uint64_t*)0x7fff001fece8 = v4033;

    // 0x181747fdf: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v4046;

    // 0x181747fee: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t299;
    *(uint8_t*)0x7fff001fecde = t300;
    *(uint8_t*)0x7fff001fecdd = t301;
    *(uint8_t*)0x7fff001fecdc = t302;
    *(uint8_t*)0x7fff001fecdb = t303;
    *(uint8_t*)0x7fff001fecda = t304;
    *(uint8_t*)0x7fff001fecd9 = t305;
    *(uint64_t*)0x7fff001fecd8 = v4059;

    // 0x181747ffd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t306;
    *(uint8_t*)0x7fff001fecd6 = t307;
    *(uint8_t*)0x7fff001fecd5 = t308;
    *(uint8_t*)0x7fff001fecd4 = t309;
    *(uint8_t*)0x7fff001fecd3 = t310;
    *(uint8_t*)0x7fff001fecd2 = t311;
    *(uint8_t*)0x7fff001fecd1 = t312;
    *(uint64_t*)0x7fff001fecd0 = v4072;

    // 0x18174800c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4085;

    // 0x18174801b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4098;

    // 0x18174802a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4111;

    // 0x181748039: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t313;
    *(uint8_t*)0x7fff001fecae = t314;
    *(uint8_t*)0x7fff001fecad = t315;
    *(uint8_t*)0x7fff001fecac = t316;
    *(uint8_t*)0x7fff001fecab = t317;
    *(uint8_t*)0x7fff001fecaa = t318;
    *(uint8_t*)0x7fff001feca9 = t319;
    *(uint64_t*)0x7fff001feca8 = v4124;

    // 0x181748098: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4200;

    // 0x1817480d7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4264;

    // 0x181748116: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4328;

    // 0x181748158: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4394;

    // 0x1817481b1: mov qword ptr [rdx + r9], rcx
    *(uint64_t*)0x7fff001fed50 = v4418;

    // 0x1817481c5: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4451;

    // 0x181748205: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4546;

    // 0x181748220: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4582;

    // 0x181748227: mov qword ptr [rdx + r9], rax
    *(uint64_t*)0x7fff001fed50 = v4601;

    // 0x18174823f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4622;

    // 0x181748254: mov qword ptr [rdx + r9], rax
    *(uint64_t*)0x7fff001fed50 = v4601;

    // 0x1817482ad: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4760;

    // 0x181748317: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4880;

    // 0x181748325: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4901;

    // 0x181748367: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1c6;

    // 0x18174836d: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x181748376: cmp ax, di
    *(bytes<0>*)<sym> = 0xfdfc;

    // 0x1817483b9: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x6f;

    // 0x1817483ca: cmp di, 0x41
    *(bytes<0>*)<sym> = 0x6f;

    // 0x1817483d7: mov dword ptr [rbp - 0x40], r12d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1817483ed: cmp bx, di
    *(bytes<0>*)<sym> = 0xff7e;

    // 0x181748435: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xffffff3f;

    // 0x181748442: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x33f;

    // 0x18174845e: cmp r14w, di
    *(bytes<0>*)<sym> = 0xffd8;

    // 0x181748515: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5589;

    // 0x181748522: cmp eax, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174853c: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181748612: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x79f03e02;

    // 0x18174865d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5983;

    // 0x181748678: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fed50 = v6003;

    // 0x18174867f: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v6003;

    // 0x1817486aa: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5879;

    // 0x1817486f3: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6150;

    // 0x181748703: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x4;

    // 0x18174871a: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174872a: mov qword ptr [rdx + rax], r15
    *(uint64_t*)0x7fff001fed50 = v6024;

    // 0x181748798: cmp si, dx
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x18174879f: cmp dx, cx
    *(bytes<0>*)<sym> = 0x20f;

    // 0x1817487e2: cmp ax, r10w
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x181748805: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x3f0;

    // 0x181748816: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x399;

    // 0x181748862: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x1be;

    // 0x18174886e: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x1be;

    // 0x18174887c: cmp r15w, bx
    *(bytes<0>*)<sym> = 0xff61;

    // 0x18174889f: mov dword ptr [r8 + rbx], edx
    *(uint32_t*)0x7fff001fed50 = 0x24aededb;

    // 0x181748914: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6943;

    // 0x181748988: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v7075;

    // 0x1817489c9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7153;

    // 0x181748abc: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7431;

    // 0x181748b01: mov qword ptr [r9 + rax], rcx
    *(uint64_t*)0x7fff001fed50 = v7525;

    // 0x181748b1b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6dae226a28b9c722;

    // 0x181748ba7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7719;

    // 0x181748baf: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7732;

    // 0x181748bfa: mov word ptr [rcx + r13], dx
    *(uint16_t*)0x7fff001fed50 = 0x3e02;

    // 0x181748c51: mov qword ptr [r14 + rcx], r9
    *(uint8_t*)0x7fff001fed57 = 0x43;
    *(uint8_t*)0x7fff001fed56 = 0x9a;
    *(uint8_t*)0x7fff001fed55 = 0xe4;
    *(uint8_t*)0x7fff001fed54 = 0x24;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xda;
    *(uint8_t*)0x7fff001fed51 = 0x31;
    *(uint64_t*)0x7fff001fed50 = v7899;

    // 0x181748cc5: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t320;
    *(uint8_t*)0x7fff001fedfe = t321;
    *(uint8_t*)0x7fff001fedfd = t322;
    *(uint8_t*)0x7fff001fedfc = t323;
    *(uint8_t*)0x7fff001fedfb = t324;
    *(uint8_t*)0x7fff001fedfa = t325;
    *(uint8_t*)0x7fff001fedf9 = t326;
    *(uint64_t*)0x7fff001fedf8 = v8034;

    // 0x181748cd3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xab;
    *(uint8_t*)0x7fff001fee16 = 0x3d;
    *(uint8_t*)0x7fff001fee15 = 0x39;
    *(uint8_t*)0x7fff001fee14 = 0xe6;
    *(uint8_t*)0x7fff001fee13 = 0x92;
    *(uint8_t*)0x7fff001fee12 = 0xbf;
    *(uint8_t*)0x7fff001fee11 = 0x2a;
    *(uint64_t*)0x7fff001fee10 = v8056;

    // 0x181748d47: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xa3;
    *(uint8_t*)0x7fff001fed8e = 0xb5;
    *(uint8_t*)0x7fff001fed8d = 0x3a;
    *(uint8_t*)0x7fff001fed8c = 0x62;
    *(uint8_t*)0x7fff001fed8b = 0x94;
    *(uint8_t*)0x7fff001fed8a = 0xf3;
    *(uint8_t*)0x7fff001fed89 = 0x9a;
    *(uint64_t*)0x7fff001fed88 = v8174;

    // 0x181748d52: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8194;

    // 0x181748d5a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8212;

    // 0x181748e1f: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t327;
    *(uint8_t*)0x7fff001fed86 = t328;
    *(uint8_t*)0x7fff001fed85 = t329;
    *(uint8_t*)0x7fff001fed84 = t330;
    *(uint8_t*)0x7fff001fed83 = t331;
    *(uint8_t*)0x7fff001fed82 = t332;
    *(uint8_t*)0x7fff001fed81 = t333;
    *(uint64_t*)0x7fff001fed80 = v8427;

    // 0x181748e7e: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = 0xeb;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0x15;
    *(uint8_t*)0x7fff001fee44 = 0x22;
    *(uint8_t*)0x7fff001fee43 = 0xe6;
    *(uint8_t*)0x7fff001fee42 = 0x68;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v8545;

    // 0x181748ecb: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8254;

    // 0x181748ed5: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8668;

    // 0x181748ef2: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8713;

    // 0x181748efd: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t334;
    *(uint8_t*)0x7fff001fee7e = t335;
    *(uint8_t*)0x7fff001fee7d = t336;
    *(uint8_t*)0x7fff001fee7c = t337;
    *(uint8_t*)0x7fff001fee7b = t338;
    *(uint8_t*)0x7fff001fee7a = t339;
    *(uint8_t*)0x7fff001fee79 = t340;
    *(uint64_t*)0x7fff001fee78 = v8734;

    // 0x181748f8a: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t341;
    *(uint8_t*)0x7fff001feebe = t342;
    *(uint8_t*)0x7fff001feebd = t343;
    *(uint8_t*)0x7fff001feebc = t344;
    *(uint8_t*)0x7fff001feebb = t345;
    *(uint8_t*)0x7fff001feeba = t346;
    *(uint8_t*)0x7fff001feeb9 = t347;
    *(uint64_t*)0x7fff001feeb8 = v8883;

    // 0x181748f91: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8779;

    // 0x181748fe4: mov qword ptr [r10 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t348;
    *(uint8_t*)0x7fff001feec6 = t349;
    *(uint8_t*)0x7fff001feec5 = t350;
    *(uint8_t*)0x7fff001feec4 = t351;
    *(uint8_t*)0x7fff001feec3 = t352;
    *(uint8_t*)0x7fff001feec2 = t353;
    *(uint8_t*)0x7fff001feec1 = t354;
    *(uint64_t*)0x7fff001feec0 = v8981;

    // 0x181748feb: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8121;

    // 0x181748ff2: mov qword ptr [r10 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t355;
    *(uint8_t*)0x7fff001feee6 = t356;
    *(uint8_t*)0x7fff001feee5 = t357;
    *(uint8_t*)0x7fff001feee4 = t358;
    *(uint8_t*)0x7fff001feee3 = t359;
    *(uint8_t*)0x7fff001feee2 = t360;
    *(uint8_t*)0x7fff001feee1 = t361;
    *(uint64_t*)0x7fff001feee0 = v8350;

    // 0x181749011: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v9038;

    // 0x181749071: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t362;
    *(uint8_t*)0x7fff001fef0e = t363;
    *(uint8_t*)0x7fff001fef0d = t364;
    *(uint8_t*)0x7fff001fef0c = t365;
    *(uint8_t*)0x7fff001fef0b = t366;
    *(uint8_t*)0x7fff001fef0a = t367;
    *(uint8_t*)0x7fff001fef09 = t368;
    *(uint64_t*)0x7fff001fef08 = v9127;

    // 0x181749093: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9164;

    // 0x1817490b2: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9199;

    // 0x181749126: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v9345;

    // 0x18174919d: mov qword ptr [r15 + 0x138], rcx
    *(uint64_t*)0x7fff001fef78 = v9485;

    // 0x1817491ef: movzx ecx, cl
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x181749219: mov qword ptr [r15 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v9661;

    // 0x181749220: mov qword ptr [r15 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v9653;

    // 0x181749227: mov eax, r11d
    *(bytes<0>*)<sym> = t371;

    // 0x18174927c: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v9778;

    // 0x18174929b: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9813;

    // 0x1817492a9: mov qword ptr [r15 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v9832;

    // 0x181749388: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10083;

    // 0x1817493c4: mov qword ptr [r15 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10145;

    // 0x1817493e3: mov qword ptr [r15 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10176;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v10393;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v9822;
    *(uint8_t*)0x7fff001ff146 = v9823;
    *(uint8_t*)0x7fff001ff145 = v9824;
    *(uint8_t*)0x7fff001ff144 = v9825;
    *(uint8_t*)0x7fff001ff143 = v9826;
    *(uint8_t*)0x7fff001ff142 = v9827;
    *(uint8_t*)0x7fff001ff141 = v9828;
    *(uint8_t*)0x7fff001ff140 = v9829;
    *(uint8_t*)0x7fff001ff13f = v9787;
    *(uint8_t*)0x7fff001ff13e = v9788;
    *(uint8_t*)0x7fff001ff13d = v9789;
    *(uint8_t*)0x7fff001ff13c = v9790;
    *(uint8_t*)0x7fff001ff13b = v9791;
    *(uint8_t*)0x7fff001ff13a = v9792;
    *(uint8_t*)0x7fff001ff139 = v9793;
    *(uint128_t*)0x7fff001ff138 = v10479;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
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
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t380;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v9136;
    *(uint8_t*)0x7fff001ff096 = v9137;
    *(uint8_t*)0x7fff001ff095 = v9138;
    *(uint8_t*)0x7fff001ff094 = v9139;
    *(uint8_t*)0x7fff001ff093 = v9140;
    *(uint8_t*)0x7fff001ff092 = v9141;
    *(uint8_t*)0x7fff001ff091 = v9142;
    *(uint8_t*)0x7fff001ff090 = v9143;
    *(uint8_t*)0x7fff001ff08f = v2401;
    *(uint8_t*)0x7fff001ff08e = v2402;
    *(uint8_t*)0x7fff001ff08d = v2403;
    *(uint8_t*)0x7fff001ff08c = v2404;
    *(uint8_t*)0x7fff001ff08b = v2405;
    *(uint8_t*)0x7fff001ff08a = v2406;
    *(uint8_t*)0x7fff001ff089 = v2407;
    *(uint128_t*)0x7fff001ff088 = v10810;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t381;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2365;
    *(uint8_t*)0x7fff001ff076 = v2366;
    *(uint8_t*)0x7fff001ff075 = v2367;
    *(uint8_t*)0x7fff001ff074 = v2368;
    *(uint8_t*)0x7fff001ff073 = v2369;
    *(uint8_t*)0x7fff001ff072 = v2370;
    *(uint8_t*)0x7fff001ff071 = v2371;
    *(uint8_t*)0x7fff001ff070 = v2372;
    *(uint8_t*)0x7fff001ff06f = v9012;
    *(uint8_t*)0x7fff001ff06e = v9013;
    *(uint8_t*)0x7fff001ff06d = v9014;
    *(uint8_t*)0x7fff001ff06c = v9015;
    *(uint8_t*)0x7fff001ff06b = v9016;
    *(uint8_t*)0x7fff001ff06a = v9017;
    *(uint8_t*)0x7fff001ff069 = v9018;
    *(uint128_t*)0x7fff001ff068 = v10871;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t382;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v9001;
    *(uint8_t*)0x7fff001ff056 = v9002;
    *(uint8_t*)0x7fff001ff055 = v9003;
    *(uint8_t*)0x7fff001ff054 = v9004;
    *(uint8_t*)0x7fff001ff053 = v9005;
    *(uint8_t*)0x7fff001ff052 = v9006;
    *(uint8_t*)0x7fff001ff051 = v9007;
    *(uint8_t*)0x7fff001ff050 = v9008;
    *(uint8_t*)0x7fff001ff04f = v8990;
    *(uint8_t*)0x7fff001ff04e = v8991;
    *(uint8_t*)0x7fff001ff04d = v8992;
    *(uint8_t*)0x7fff001ff04c = v8993;
    *(uint8_t*)0x7fff001ff04b = v8994;
    *(uint8_t*)0x7fff001ff04a = v8995;
    *(uint8_t*)0x7fff001ff049 = v8996;
    *(uint128_t*)0x7fff001ff048 = v10932;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t383;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v8892;
    *(uint8_t*)0x7fff001ff046 = v8893;
    *(uint8_t*)0x7fff001ff045 = v8894;
    *(uint8_t*)0x7fff001ff044 = v8895;
    *(uint8_t*)0x7fff001ff043 = v8896;
    *(uint8_t*)0x7fff001ff042 = v8897;
    *(uint8_t*)0x7fff001ff041 = v8898;
    *(uint8_t*)0x7fff001ff03f = v2275;
    *(uint8_t*)0x7fff001ff03e = v2276;
    *(uint8_t*)0x7fff001ff03d = v2277;
    *(uint8_t*)0x7fff001ff03c = v2278;
    *(uint8_t*)0x7fff001ff03b = v2279;
    *(uint8_t*)0x7fff001ff03a = v2280;
    *(uint8_t*)0x7fff001ff039 = v2281;
    *(uint128_t*)0x7fff001ff038 = v10963;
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
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x1;
    *(uint8_t*)0x7fff001ff01b = 0x7f;
    *(uint8_t*)0x7fff001ff01a = 0xff;
    *(uint8_t*)0x7fff001ff019 = 0xb6;
    *(uint128_t*)0x7fff001ff018 = 0x17fffb669;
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
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t384;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v8737;
    *(uint8_t*)0x7fff001ff006 = v8738;
    *(uint8_t*)0x7fff001ff005 = v8739;
    *(uint8_t*)0x7fff001ff004 = v8740;
    *(uint8_t*)0x7fff001ff003 = v8741;
    *(uint8_t*)0x7fff001ff002 = v8742;
    *(uint8_t*)0x7fff001ff001 = v8743;
    *(uint8_t*)0x7fff001ff000 = v8744;
    *(uint8_t*)0x7fff001fefff = v2146;
    *(uint8_t*)0x7fff001feffe = v2147;
    *(uint8_t*)0x7fff001feffd = v2148;
    *(uint8_t*)0x7fff001feffc = v2149;
    *(uint8_t*)0x7fff001feffb = v2150;
    *(uint8_t*)0x7fff001feffa = v2151;
    *(uint8_t*)0x7fff001feff9 = v2152;
    *(uint128_t*)0x7fff001feff8 = v11084;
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
    *(uint128_t*)0x7fff001fefd8 = 0x2;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0xebd61522e668ca7c;

    // 0x1817424de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefc8 = v11229;

    // 0x1817424ef: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff16f = 0x61;
    *(uint8_t*)0x7fff001ff16e = 0x1f;
    *(uint8_t*)0x7fff001ff16d = 0x74;
    *(uint8_t*)0x7fff001ff16c = 0xae;
    *(uint8_t*)0x7fff001ff16b = 0x6c;
    *(uint8_t*)0x7fff001ff16a = 0xa6;
    *(uint8_t*)0x7fff001ff169 = 0xbd;
    *(uint64_t*)0x7fff001ff168 = v11250;

    // 0x1812db9e2: push rbp
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
    *(uint64_t*)0x7fff001fefb0 = v10389;

    // 0x1812dba06: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa690680a90560d48;

    // 0x1812dba24: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fef77 = 0x61;
    *(uint8_t*)0x7fff001fef76 = 0x1f;
    *(uint8_t*)0x7fff001fef75 = 0x74;
    *(uint8_t*)0x7fff001fef74 = 0xae;
    *(uint8_t*)0x7fff001fef73 = 0x6c;
    *(uint8_t*)0x7fff001fef72 = 0xa6;
    *(uint8_t*)0x7fff001fef71 = 0xbd;
    *(uint64_t*)0x7fff001fef70 = v11313;

    // 0x1812dba6b: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11428;

    // 0x1812dbb77: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9a0ad7d4819adae5;

    // 0x1812dbc22: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fefaf = 0x9a;
    *(uint8_t*)0x7fff001fefae = 0x61;
    *(uint8_t*)0x7fff001fefad = 0xf9;
    *(uint8_t*)0x7fff001fefac = 0x92;
    *(uint8_t*)0x7fff001fefab = 0x1b;
    *(uint8_t*)0x7fff001fefaa = 0x42;
    *(uint8_t*)0x7fff001fefa9 = 0xf6;
    *(uint64_t*)0x7fff001fefa8 = v11938;

    // 0x1812dbc47: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v11851;

    // 0x1812dbcaf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8df8abbf6fd226c8;

    // 0x1812dbcb7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fefa7 = t392;
    *(uint8_t*)0x7fff001fefa6 = t393;
    *(uint8_t*)0x7fff001fefa5 = t394;
    *(uint8_t*)0x7fff001fefa4 = t395;
    *(uint8_t*)0x7fff001fefa3 = t396;
    *(uint8_t*)0x7fff001fefa2 = t397;
    *(uint8_t*)0x7fff001fefa1 = t398;
    *(uint64_t*)0x7fff001fefa0 = v12113;

    // 0x1812dbcc3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
    *(uint64_t*)0x7fff001fef98 = v12126;

    // 0x1812dbcd7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v12141;

    // 0x1812dbce3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fef87 = v10491;
    *(uint8_t*)0x7fff001fef86 = v10492;
    *(uint8_t*)0x7fff001fef85 = v10493;
    *(uint8_t*)0x7fff001fef84 = v10494;
    *(uint8_t*)0x7fff001fef83 = v10495;
    *(uint8_t*)0x7fff001fef82 = v10496;
    *(uint8_t*)0x7fff001fef81 = v10497;
    *(uint64_t*)0x7fff001fef80 = v12154;

    // 0x1812dbcef: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12167;

    // 0x1812dbd91: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fefcf = 0x55;
    *(uint8_t*)0x7fff001fefce = 0x95;
    *(uint8_t*)0x7fff001fefcd = 0x29;
    *(uint8_t*)0x7fff001fefcc = 0xe4;
    *(uint8_t*)0x7fff001fefcb = 0xb1;
    *(uint8_t*)0x7fff001fefca = 0x89;
    *(uint8_t*)0x7fff001fefc9 = 0x8d;
    *(uint64_t*)0x7fff001fefc8 = v12301;

    // 0x1812dbd95: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001ff047 = t406;
    *(uint8_t*)0x7fff001ff046 = t407;
    *(uint8_t*)0x7fff001ff045 = t408;
    *(uint8_t*)0x7fff001ff044 = t409;
    *(uint8_t*)0x7fff001ff043 = t410;
    *(uint8_t*)0x7fff001ff042 = t411;
    *(uint8_t*)0x7fff001ff041 = t412;
    *(uint64_t*)0x7fff001ff040 = v12358;

    // 0x1812dbdc3: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001ff04f = t413;
    *(uint8_t*)0x7fff001ff04e = t414;
    *(uint8_t*)0x7fff001ff04d = t415;
    *(uint8_t*)0x7fff001ff04c = t416;
    *(uint8_t*)0x7fff001ff04b = t417;
    *(uint8_t*)0x7fff001ff04a = t418;
    *(uint8_t*)0x7fff001ff049 = t419;
    *(uint64_t*)0x7fff001ff048 = v12421;

    // 0x1812dbdd9: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v12454;

    // 0x1812dbdfa: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v12485;

    // 0x1812dbe1b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001ff13f = v10491;
    *(uint8_t*)0x7fff001ff13e = v10492;
    *(uint8_t*)0x7fff001ff13d = v10493;
    *(uint8_t*)0x7fff001ff13c = v10494;
    *(uint8_t*)0x7fff001ff13b = v10495;
    *(uint8_t*)0x7fff001ff13a = v10496;
    *(uint8_t*)0x7fff001ff139 = v10497;
    *(uint64_t*)0x7fff001ff138 = v12516;

    // 0x1803bc693: call 0x180390039
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x1;
    *(uint8_t*)0x7fff001fefc3 = 0x80;
    *(uint8_t*)0x7fff001fefc2 = 0x3b;
    *(uint8_t*)0x7fff001fefc1 = 0xc6;
    *(uint64_t*)0x7fff001fefc0 = 0x1803bc698;
```
