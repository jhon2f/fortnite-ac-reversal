# Devirtualized pseudocode — chain bdll_1803e603e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e603e` |
| seed | `0x95b718473ae60c9a` |
| insns_emulated | `4000` |
| expected_insns | `4008` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x558fb31bcbbf6912` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2601 |
| raw mem_writes | 4607 |
| stmts after lifting | 5056 |
| constant-only writes before fold | 3255 |
| constant-only writes after fold  | 3255 |
| byte-stores coalesced | 243 |
| stmts killed by DCE | 2443 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfc87ae51f4b4cf9a
   rdx = 0xf71fc8afcf260000
   r12 = 0x96047b8fe457e793
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x558fb31bcbbf6914
```

## CSE common sub-expressions

```
    t1 = (0x28 + v2792)
    t2 = (v2796 >> 0x27)
    t3 = (v2818 & v2794)
    t4 = zext<?>(v2835)
    t5 = (v2836 << 0x27)
    t6 = (v2844 | v2820)
    t7 = (v2895 - v2851)
    t8 = (v2798 - v2893)
    t9 = (v2949 + v2939)
   t10 = (v2964 + v2956)
   t11 = (v2974 + v2931)
   t12 = (v3382 + v2939)
   t13 = (v3397 + v3389)
   t14 = (v3665 + v2939)
   t15 = (v3680 + v3672)
   t16 = (v3696 + v2939)
   t17 = (v3719 + v3711)
   t18 = (v3827 + v2939)
   t19 = (v3842 + v3834)
   t20 = (v3860 + v2939)
   t21 = (v3883 + v3875)
   t22 = (v3916 - v3909)
   t23 = (v3926 + v3918)
   t24 = (v2893 - v3993)
   t25 = (v2931 + v3995)
   t26 = (v4024 + v3993)
   t27 = (v4026 + v2911)
   t28 = (v4074 + v2939)
   t29 = (v4089 + v4081)
   t30 = (v4105 + v2939)
   t31 = (v4128 + v4120)
   t32 = (v4243 + v2939)
   t33 = (v4258 + v4250)
   t34 = (v4285 + v2939)
   t35 = (v4308 + v4300)
   t36 = (v4381 + v2939)
   t37 = (v4396 + v4388)
   t38 = (v4408 + v2939)
   t39 = (v4435 + v4427)
   t40 = (v3995 - v4459)
   t41 = (v4474 + v4466)
   t42 = (v4508 - v3993)
   t43 = (v4510 + v4501)
   t44 = (v4518 - v4459)
   t45 = (v4526 - v4495)
   t46 = (v4542 + v4534)
   t47 = (v4459 + v3993)
   t48 = (v4552 + v4495)
   t49 = zext<?>(v4750)
   t50 = zext<?>(v4753)
   t51 = (v4761 >> 0x1d)
   t52 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4787)
   t54 = (v4796 << 0x1d)
   t55 = (v4754 | v4798)
   t56 = (v4812 >> 0x3a)
   t57 = concat(extract<63:8>(v4788), ((v4828 == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, (((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4816)))
   t60 = (v4847 & v4805)
   t61 = zext<?>(v4857)
   t62 = (v4858 << 0x3a)
   t63 = (v4849 | v4860)
   t64 = (v4814 - zext<?>(v4889))
   t65 = (v7041 - v7043)
   t66 = (v7076 + v4034)
   t67 = (v7090 - v7088)
   t68 = -(v7088)
   t69 = (v7216 - v7223)
   t70 = (v7233 + v7225)
   t71 = (v7249 - v7256)
   t72 = (v7272 + v7264)
   t73 = (v7308 - v7256)
   t74 = (v7339 + v7331)
   t75 = (v7485 - v7043)
   t76 = (v7540 - zext<?>(v7534))
   t77 = concat(extract<63:8>(v7475), 0x1)
   t78 = concat(extract<63:8>(v7669), 0x1)
   t79 = -(zext<?>(v7807))
   t80 = (v8347 - v8266)
   t81 = (v8380 + v8266)
   t82 = (v8382 + v8274)
   t83 = (v8361 + v8351)
   t84 = (v8661 + v8351)
   t85 = (v8837 + v8266)
   t86 = (v8839 + v8674)
   t87 = (v8879 - v8881)
   t88 = (v8742 - v8895)
   t89 = (v8895 + v8881)
   t90 = (v8928 + v8883)
   t91 = (v8943 + v8935)
   t92 = (v9087 - v9083)
   t93 = (v9083 + v8881)
   t94 = zext<?>(v9122)
   t95 = zext<?>(v9125)
   t96 = zext<?>(v9133)
   t97 = zext<?>(v9136)
   t98 = (v9144 >> 0x17)
   t99 = zext<?>(v9177)
  t100 = zext<?>(v9180)
  t101 = zext<?>(v9196)
  t102 = zext<?>(v9199)
  t103 = (v9200 << 0x17)
  t104 = (v9137 | v9210)
  t105 = zext<?>(v9224)
  t106 = (v9232 >> 0x2e)
  t107 = zext<?>(v9260)
  t108 = (v9261 << 0x2e)
  t109 = (v9217 & v9287)
  t110 = (v9289 - v9296)
  t111 = (v9298 + v9280)
  t112 = (v10445 + v8266)
  t113 = (v10469 - v10461)
  t114 = (v10471 + v10465)
  t115 = (v10461 + v10116)
  t116 = (v11386 - v11388)
  t117 = (v11378 + v8351)
  t118 = (v11414 - v11424)
  t119 = (v11340 + v11388)
  t120 = (v11436 + v11424)
  t121 = (v11446 + v11456)
  t122 = (v11730 - v11444)
  t123 = (v11752 - v11687)
  t124 = zext<?>(v11776)
  t125 = zext<?>(v11781)
  t126 = concat(0x0, ((v11798 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v11808)
  t128 = (v11817 << 0x17)
  t129 = (v11782 | v11819)
  t130 = concat(0x0, ((v11845 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v11849)
  t132 = zext<?>(v11857)
  t133 = (v11858 << 0x2e)
  t134 = (v11826 & v11661)
  t135 = (v11873 | v11866)
  t136 = (v11889 - v11762)
  t137 = (v11772 + v11762)
  t138 = (v11901 - v11882)
  t139 = (v11891 + v11911)
  t140 = (v11915 - v11772)
  t141 = (v11943 + v11779)
  t142 = (v11882 - v11978)
  t143 = (v11986 + v11923)
  t144 = (v11996 - v12004)
  t145 = (v12016 + v12008)
  t146 = (v11994 + v12004)
  t147 = (v12026 + v12034)
  t148 = concat(extract<63:8>(v11923), 0x36)
  t149 = zext<?>(v12822)
  t150 = zext<?>(v12880)
  t151 = zext<?>(v12954)
  t152 = zext<?>(v13077)
  t153 = zext<?>(v13166)
  t154 = zext<?>(v13275)
  t155 = (v14606 - v14414)
  t156 = (v14414 + v14616)
  t157 = (v14825 - v14616)
  t158 = (v14833 + v14861)
  t159 = -(v14861)
  t160 = (v14906 - v14908)
  t161 = (v14942 - v14908)
  t162 = (v14908 + v14938)
  t163 = (v14944 - v14938)
  t164 = (v14910 - v14938)
  t165 = (v14984 + v15012)
  t166 = (v15000 - v15012)
  t167 = (v14992 - v15012)
  t168 = (v15016 + v15040)
  t169 = (v15052 - v15040)
  t170 = (v15096 - v15089)
  t171 = (v15098 + v15106)
  t172 = (v15114 - v15089)
  t173 = (v15116 - v15110)
  t174 = (v15124 + v15106)
  t175 = (v15098 - v15110)
  t176 = (v15154 + v15106)
  t177 = (v15110 + v15089)
  t178 = (v15180 - v15198)
  t179 = (v15170 - v15198)
  t180 = (v15188 + v15198)
  t181 = (v15210 - v15226)
  t182 = (v15218 + v15226)
  t183 = (v15246 + v15238)
  t184 = (v15420 - v8266)
  t185 = (v15422 + v8519)
  t186 = (v15466 + v8390)
  t187 = (v16997 * v17169)
  t188 = (v17175 >> 0x20)
  t189 = (v17184 >> 0x3c)
  t190 = (v17177 >> (zext<64>(extract<7:0>(v17186)) & 0x3f))
  t191 = (v17193 ^ v17171)
  t192 = (v17200 * v17169)
  t193 = (v17207 ^ v17165)
  t194 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t195 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
  t196 = (v17220 - v17218)
  t197 = zext<?>(v17232)
  t198 = concat(extract<63:8>(v17233), (extract<7:0>(v17232) ^ 0x51))
  t199 = zext<?>(v17244)
  t200 = (v17224 >>a (zext<64>((extract<7:0>(v17232) ^ 0x51)) & 0x3f))
  t201 = -(v17218)
  t202 = (v17262 * v17211)
  t203 = (v17268 ^ v17264)
  t204 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t205 = (v17277 - v17218)
  t206 = zext<?>(v17287)
  t207 = (v17279 >>a (zext<64>((extract<7:0>(v17232) ^ 0x51)) & 0x3f))
  t208 = zext<?>(v17299)
  t209 = (v17297 >> (zext<64>(extract<7:0>(v17270)) & 0x3f))
  t210 = (v17247 + v17270)
  t211 = (v17317 * v17211)
  t212 = (v17323 ^ v17319)
  t213 = (v17332 - v17302)
  t214 = (v17302 + v17290)
  t215 = (((v17352 | v17356) == 1) ? v17309 : v17342)
  t216 = (((~(v17362) & ~(v17366)) == 1) ? v17325 : v17358)
  t217 = zext<?>(v17374)
  t218 = (v17372 << (zext<64>((extract<7:0>(v17232) ^ 0x51)) & 0x3f))
  t219 = (v17384 * v17211)
  t220 = (v17390 ^ v17165)
  t221 = (v17403 ^ v17386)
  t222 = (v17417 * v17211)
  t223 = (v17423 - v17419)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2247)
  t281 = extract<55:48>(v2247)
  t282 = extract<47:40>(v2247)
  t283 = extract<39:32>(v2247)
  t284 = extract<31:24>(v2247)
  t285 = extract<23:16>(v2247)
  t286 = extract<15:8>(v2247)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2792)
  t309 = extract<55:48>(v2792)
  t310 = extract<47:40>(v2792)
  t311 = extract<39:32>(v2792)
  t312 = extract<31:24>(v2792)
  t313 = extract<23:16>(v2792)
  t314 = extract<15:8>(v2792)
  t315 = (v2820 - 0x28)
  t316 = (extract<31:0>(v2811) + zext<?>(v2829))
  t317 = extract<63:56>(v2976)
  t318 = extract<55:48>(v2976)
  t319 = extract<47:40>(v2976)
  t320 = extract<39:32>(v2976)
  t321 = extract<31:24>(v2976)
  t322 = extract<23:16>(v2976)
  t323 = extract<15:8>(v2976)
  t324 = extract<63:56>(v3076)
  t325 = extract<55:48>(v3076)
  t326 = extract<47:40>(v3076)
  t327 = extract<39:32>(v3076)
  t328 = extract<31:24>(v3076)
  t329 = extract<23:16>(v3076)
  t330 = extract<15:8>(v3076)
  t331 = extract<63:56>(v3089)
  t332 = extract<55:48>(v3089)
  t333 = extract<47:40>(v3089)
  t334 = extract<39:32>(v3089)
  t335 = extract<31:24>(v3089)
  t336 = extract<23:16>(v3089)
  t337 = extract<15:8>(v3089)
  t338 = extract<63:56>(v3102)
  t339 = extract<55:48>(v3102)
  t340 = extract<47:40>(v3102)
  t341 = extract<39:32>(v3102)
  t342 = extract<31:24>(v3102)
  t343 = extract<23:16>(v3102)
  t344 = extract<15:8>(v3102)
  t345 = extract<63:56>(v3128)
  t346 = extract<55:48>(v3128)
  t347 = extract<47:40>(v3128)
  t348 = extract<39:32>(v3128)
  t349 = extract<31:24>(v3128)
  t350 = extract<23:16>(v3128)
  t351 = extract<15:8>(v3128)
  t352 = extract<63:56>(v3141)
  t353 = extract<55:48>(v3141)
  t354 = extract<47:40>(v3141)
  t355 = extract<39:32>(v3141)
  t356 = extract<31:24>(v3141)
  t357 = extract<23:16>(v3141)
  t358 = extract<15:8>(v3141)
  t359 = extract<63:56>(v4034)
  t360 = extract<55:48>(v4034)
  t361 = extract<47:40>(v4034)
  t362 = extract<39:32>(v4034)
  t363 = extract<31:24>(v4034)
  t364 = extract<23:16>(v4034)
  t365 = extract<15:8>(v4034)
  t366 = extract<63:56>(v4572)
  t367 = extract<55:48>(v4572)
  t368 = extract<47:40>(v4572)
  t369 = extract<39:32>(v4572)
  t370 = extract<31:24>(v4572)
  t371 = extract<23:16>(v4572)
  t372 = extract<15:8>(v4572)
  t373 = extract<31:0>((0x10 + v3993))
  t374 = (v4750 & 0x1fffffff)
  t375 = (v4753 - 0x10)
  t376 = (extract<31:0>(v4763) + extract<31:0>(v4785))
  t377 = (v4787 & 0x1fffffff)
  t378 = ((((v4779 == 1) ? 0x1 : 0x0) & ((v4828 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4816))
  t379 = zext<?>(v4856)
  t380 = extract<63:56>(v4867)
  t381 = extract<55:48>(v4867)
  t382 = extract<47:40>(v4867)
  t383 = extract<39:32>(v4867)
  t384 = extract<31:24>(v4867)
  t385 = extract<23:16>(v4867)
  t386 = extract<15:8>(v4867)
  t387 = extract<63:56>(v7193)
  t388 = extract<55:48>(v7193)
  t389 = extract<47:40>(v7193)
  t390 = extract<39:32>(v7193)
  t391 = extract<31:24>(v7193)
  t392 = extract<23:16>(v7193)
  t393 = extract<15:8>(v7193)
  t394 = extract<63:56>(v7080)
  t395 = extract<55:48>(v7080)
  t396 = extract<47:40>(v7080)
  t397 = extract<39:32>(v7080)
  t398 = extract<31:24>(v7080)
  t399 = extract<23:16>(v7080)
  t400 = extract<15:8>(v7080)
  t401 = extract<63:56>(v7669)
  t402 = extract<55:48>(v7669)
  t403 = extract<47:40>(v7669)
  t404 = extract<39:32>(v7669)
  t405 = extract<31:24>(v7669)
  t406 = extract<23:16>(v7669)
  t407 = extract<15:8>(v7669)
  t408 = extract<63:56>(v7369)
  t409 = extract<55:48>(v7369)
  t410 = extract<47:40>(v7369)
  t411 = extract<39:32>(v7369)
  t412 = extract<31:24>(v7369)
  t413 = extract<23:16>(v7369)
  t414 = extract<15:8>(v7369)
  t415 = extract<63:56>(v7522)
  t416 = extract<55:48>(v7522)
  t417 = extract<47:40>(v7522)
  t418 = extract<39:32>(v7522)
  t419 = extract<31:24>(v7522)
  t420 = extract<23:16>(v7522)
  t421 = extract<15:8>(v7522)
  t422 = extract<63:56>(v8200)
  t423 = extract<55:48>(v8200)
  t424 = extract<47:40>(v8200)
  t425 = extract<39:32>(v8200)
  t426 = extract<31:24>(v8200)
  t427 = extract<23:16>(v8200)
  t428 = extract<15:8>(v8200)
  t429 = extract<63:56>(v8240)
  t430 = extract<55:48>(v8240)
  t431 = extract<47:40>(v8240)
  t432 = extract<39:32>(v8240)
  t433 = extract<31:24>(v8240)
  t434 = extract<23:16>(v8240)
  t435 = extract<15:8>(v8240)
  t436 = extract<63:56>(v8390)
  t437 = extract<55:48>(v8390)
  t438 = extract<47:40>(v8390)
  t439 = extract<39:32>(v8390)
  t440 = extract<31:24>(v8390)
  t441 = extract<23:16>(v8390)
  t442 = extract<15:8>(v8390)
  t443 = extract<63:56>(v8351)
  t444 = extract<55:48>(v8351)
  t445 = extract<47:40>(v8351)
  t446 = extract<39:32>(v8351)
  t447 = extract<31:24>(v8351)
  t448 = extract<23:16>(v8351)
  t449 = extract<15:8>(v8351)
  t450 = extract<63:56>(v8428)
  t451 = extract<55:48>(v8428)
  t452 = extract<47:40>(v8428)
  t453 = extract<39:32>(v8428)
  t454 = extract<31:24>(v8428)
  t455 = extract<23:16>(v8428)
  t456 = extract<15:8>(v8428)
  t457 = extract<63:56>(v8441)
  t458 = extract<55:48>(v8441)
  t459 = extract<47:40>(v8441)
  t460 = extract<39:32>(v8441)
  t461 = extract<31:24>(v8441)
  t462 = extract<23:16>(v8441)
  t463 = extract<15:8>(v8441)
  t464 = extract<63:56>(v8454)
  t465 = extract<55:48>(v8454)
  t466 = extract<47:40>(v8454)
  t467 = extract<39:32>(v8454)
  t468 = extract<31:24>(v8454)
  t469 = extract<23:16>(v8454)
  t470 = extract<15:8>(v8454)
  t471 = extract<63:56>(v8506)
  t472 = extract<55:48>(v8506)
  t473 = extract<47:40>(v8506)
  t474 = extract<39:32>(v8506)
  t475 = extract<31:24>(v8506)
  t476 = extract<23:16>(v8506)
  t477 = extract<15:8>(v8506)
  t478 = extract<63:56>(v8519)
  t479 = extract<55:48>(v8519)
  t480 = extract<47:40>(v8519)
  t481 = extract<39:32>(v8519)
  t482 = extract<31:24>(v8519)
  t483 = extract<23:16>(v8519)
  t484 = extract<15:8>(v8519)
  t485 = extract<63:56>(v8847)
  t486 = extract<55:48>(v8847)
  t487 = extract<47:40>(v8847)
  t488 = extract<39:32>(v8847)
  t489 = extract<31:24>(v8847)
  t490 = extract<23:16>(v8847)
  t491 = extract<15:8>(v8847)
  t492 = extract<31:0>(v8266)
  t493 = (v9122 & 0x7fffff)
  t494 = extract<31:0>((0x30 + v8266))
  t495 = (v9133 & 0x7fffff)
  t496 = extract<63:56>(v8266)
  t497 = extract<55:48>(v8266)
  t498 = extract<47:40>(v8266)
  t499 = extract<39:32>(v8266)
  t500 = extract<31:24>(v8266)
  t501 = extract<23:16>(v8266)
  t502 = extract<15:8>(v8266)
  t503 = extract<63:56>(v9159)
  t504 = extract<55:48>(v9159)
  t505 = extract<47:40>(v9159)
  t506 = extract<39:32>(v9159)
  t507 = extract<31:24>(v9159)
  t508 = extract<23:16>(v9159)
  t509 = extract<15:8>(v9159)
  t510 = extract<31:0>(v9159)
  t511 = (v9177 & 0x7fffff)
  t512 = (v9136 - v9125)
  t513 = (v9196 + zext<?>(v9190))
  t514 = (v9199 & 0x7fffff)
  t515 = extract<63:56>(v9234)
  t516 = extract<55:48>(v9234)
  t517 = extract<47:40>(v9234)
  t518 = extract<39:32>(v9234)
  t519 = extract<31:24>(v9234)
  t520 = extract<23:16>(v9234)
  t521 = extract<15:8>(v9234)
  t522 = (v9224 - v9180)
  t523 = (extract<31:0>(v9234) + zext<?>(v9254))
  t524 = extract<31:0>((0x28 + v11738))
  t525 = (v11776 & 0x7fffff)
  t526 = (v11781 - 0x28)
  t527 = (extract<31:0>(v11806) + extract<31:0>(v11804))
  t528 = (v11808 & 0x7fffff)
  t529 = (extract<31:0>(v11847) & extract<31:0>(v11804))
  t530 = (v11849 + extract<31:0>(v9234))
  t531 = extract<63:56>(v12040)
  t532 = extract<55:48>(v12040)
  t533 = extract<47:40>(v12040)
  t534 = extract<39:32>(v12040)
  t535 = extract<31:24>(v12040)
  t536 = extract<23:16>(v12040)
  t537 = extract<15:8>(v12040)
  t538 = extract<31:0>(v12820)
  t539 = extract<63:56>(v14887)
  t540 = extract<55:48>(v14887)
  t541 = extract<47:40>(v14887)
  t542 = extract<39:32>(v14887)
  t543 = extract<31:24>(v14887)
  t544 = extract<23:16>(v14887)
  t545 = extract<15:8>(v14887)
  t546 = extract<63:56>(v15066)
  t547 = extract<55:48>(v15066)
  t548 = extract<47:40>(v15066)
  t549 = extract<39:32>(v15066)
  t550 = extract<31:24>(v15066)
  t551 = extract<23:16>(v15066)
  t552 = extract<15:8>(v15066)
  t553 = extract<63:56>(v15260)
  t554 = extract<55:48>(v15260)
  t555 = extract<47:40>(v15260)
  t556 = extract<39:32>(v15260)
  t557 = extract<31:24>(v15260)
  t558 = extract<23:16>(v15260)
  t559 = extract<15:8>(v15260)
  t560 = extract<63:56>(v15470)
  t561 = extract<55:48>(v15470)
  t562 = extract<47:40>(v15470)
  t563 = extract<39:32>(v15470)
  t564 = extract<31:24>(v15470)
  t565 = extract<23:16>(v15470)
  t566 = extract<15:8>(v15470)
  t567 = extract<63:56>(v16259)
  t568 = extract<55:48>(v16259)
  t569 = extract<47:40>(v16259)
  t570 = extract<39:32>(v16259)
  t571 = extract<31:24>(v16259)
  t572 = extract<23:16>(v16259)
  t573 = extract<15:8>(v16259)
  t574 = extract<63:56>(v16272)
  t575 = extract<55:48>(v16272)
  t576 = extract<47:40>(v16272)
  t577 = extract<39:32>(v16272)
  t578 = extract<31:24>(v16272)
  t579 = extract<23:16>(v16272)
  t580 = extract<15:8>(v16272)
  t581 = extract<63:56>(v16285)
  t582 = extract<55:48>(v16285)
  t583 = extract<47:40>(v16285)
  t584 = extract<39:32>(v16285)
  t585 = extract<31:24>(v16285)
  t586 = extract<23:16>(v16285)
  t587 = extract<15:8>(v16285)
  t588 = extract<63:56>(v16309)
  t589 = extract<55:48>(v16309)
  t590 = extract<47:40>(v16309)
  t591 = extract<39:32>(v16309)
  t592 = extract<31:24>(v16309)
  t593 = extract<23:16>(v16309)
  t594 = extract<15:8>(v16309)
  t595 = extract<63:56>(v17003)
  t596 = extract<55:48>(v17003)
  t597 = extract<47:40>(v17003)
  t598 = extract<39:32>(v17003)
  t599 = extract<31:24>(v17003)
  t600 = extract<23:16>(v17003)
  t601 = extract<15:8>(v17003)
  t602 = extract<63:56>(v17007)
  t603 = extract<55:48>(v17007)
  t604 = extract<47:40>(v17007)
  t605 = extract<39:32>(v17007)
  t606 = extract<31:24>(v17007)
  t607 = extract<23:16>(v17007)
  t608 = extract<15:8>(v17007)
  t609 = extract<63:56>(v17027)
  t610 = extract<55:48>(v17027)
  t611 = extract<47:40>(v17027)
  t612 = extract<39:32>(v17027)
  t613 = extract<31:24>(v17027)
  t614 = extract<23:16>(v17027)
  t615 = extract<15:8>(v17027)
  t616 = extract<63:56>(v17023)
  t617 = extract<55:48>(v17023)
  t618 = extract<47:40>(v17023)
  t619 = extract<39:32>(v17023)
  t620 = extract<31:24>(v17023)
  t621 = extract<23:16>(v17023)
  t622 = extract<15:8>(v17023)
  t623 = extract<63:56>(v16981)
  t624 = extract<55:48>(v16981)
  t625 = extract<47:40>(v16981)
  t626 = extract<39:32>(v16981)
  t627 = extract<31:24>(v16981)
  t628 = extract<23:16>(v16981)
  t629 = extract<15:8>(v16981)
  t630 = extract<63:56>(v17037)
  t631 = extract<55:48>(v17037)
  t632 = extract<47:40>(v17037)
  t633 = extract<39:32>(v17037)
  t634 = extract<31:24>(v17037)
  t635 = extract<23:16>(v17037)
  t636 = extract<15:8>(v17037)
  t637 = extract<63:56>(v17015)
  t638 = extract<55:48>(v17015)
  t639 = extract<47:40>(v17015)
  t640 = extract<39:32>(v17015)
  t641 = extract<31:24>(v17015)
  t642 = extract<23:16>(v17015)
  t643 = extract<15:8>(v17015)
  t644 = (extract<31:0>(v17211) * 0xffffffc9)
  t645 = extract<31:0>(v17237)
  t646 = extract<31:0>(v17270)
  t647 = (v17342 - v17309)
  t648 = (v17290 - v17334)
  t649 = extract<63:56>(v17165)
  t650 = extract<55:48>(v17165)
  t651 = extract<47:40>(v17165)
  t652 = extract<39:32>(v17165)
  t653 = extract<31:24>(v17165)
  t654 = extract<23:16>(v17165)
  t655 = extract<15:8>(v17165)
  t656 = extract<7:0>(v17419)
  t657 = (0x2 * extract<7:0>(v17419))
  t658 = (0x3 * extract<7:0>(v17419))
  t659 = (0x4 * extract<7:0>(v17419))
  t660 = (0x5 * extract<7:0>(v17419))
  t661 = (0x6 * extract<7:0>(v17419))
  t662 = (0x7 * extract<7:0>(v17419))
  t663 = (0x8 * extract<7:0>(v17419))
  t664 = (0x9 * extract<7:0>(v17419))
  t665 = (0xa * extract<7:0>(v17419))
  t666 = (0xb * extract<7:0>(v17419))
  t667 = (0xc * extract<7:0>(v17419))
  t668 = (0xd * extract<7:0>(v17419))
  t669 = (0xe * extract<7:0>(v17419))
  t670 = (0xf * extract<7:0>(v17419))
  t671 = (0x10 * extract<7:0>(v17419))
  t672 = (0x11 * extract<7:0>(v17419))
  t673 = (0x12 * extract<7:0>(v17419))
  t674 = (0x13 * extract<7:0>(v17419))
  t675 = (0x14 * extract<7:0>(v17419))
  t676 = (0x15 * extract<7:0>(v17419))
  t677 = (0x16 * extract<7:0>(v17419))
  t678 = (0x17 * extract<7:0>(v17419))
  t679 = (0x18 * extract<7:0>(v17419))
  t680 = (0x19 * extract<7:0>(v17419))
  t681 = (0x1a * extract<7:0>(v17419))
  t682 = (0x1b * extract<7:0>(v17419))
  t683 = (0x1c * extract<7:0>(v17419))
  t684 = (0x1d * extract<7:0>(v17419))
  t685 = (0x1e * extract<7:0>(v17419))
  t686 = (0x1f * extract<7:0>(v17419))
  t687 = (0x20 * extract<7:0>(v17419))
  t688 = (0x21 * extract<7:0>(v17419))
  t689 = (0x22 * extract<7:0>(v17419))
  t690 = (0x23 * extract<7:0>(v17419))
  t691 = (0x24 * extract<7:0>(v17419))
  t692 = (0x25 * extract<7:0>(v17419))
  t693 = (0x26 * extract<7:0>(v17419))
  t694 = (0x27 * extract<7:0>(v17419))
  t695 = (0x28 * extract<7:0>(v17419))
  t696 = (0x29 * extract<7:0>(v17419))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f339dd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180834017: mov rbp, rsp
    rbp = v2770;

    // 0x180834021: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180834029: lea rax, [rcx + 0x28]
    rax = t1;

    // 0x18083402d: mov r11, rcx
    r11 = v2792;

    // 0x180834030: mov r8, rcx
    r8 = v2792;

    // 0x180834037: shr r11, 0x27
    r11 = t2;

    // 0x180834045: and rcx, rax
    rcx = t3;

    // 0x18083404c: adc r11d, 0
    r11 = t4;

    // 0x180834050: shl r11, 0x27
    r11 = t5;

    // 0x180834054: or r11, rcx
    r11 = t6;

    // 0x180834057: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180834087: mov rbx, r10
    rbx = v2893;

    // 0x18083408a: sub rbx, r11
    rbx = t7;

    // 0x1808340af: sub r8, r10
    r8 = t8;

    // 0x1808340bf: add rax, r8
    rax = t9;

    // 0x1808340cc: add r15, rax
    r15 = t10;

    // 0x1808340cf: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808340d4: add rax, r9
    rax = t11;

    // 0x180834116: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180834121: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18083412d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180834139: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180834148: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180834154: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180834160: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18083416f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1808341b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1808341e2: mov r11, rcx
    r11 = v3206;

    // 0x1808341e8: sub r11, r15
    r11 = v3249;

    // 0x1808341ef: add r11, r15
    r11 = v2995;

    // 0x180834213: mov r14, rcx
    r14 = v3206;

    // 0x180834237: add r14, r15
    r14 = v3327;

    // 0x18083423a: lea rbx, [r11 + rbp]
    rbx = v2782;

    // 0x18083425a: add rbx, r8
    rbx = t12;

    // 0x180834267: add r11, rbx
    r11 = t13;

    // 0x180834287: mov r12, rcx
    r12 = v3206;

    // 0x1808342a1: or r15, r12
    r15 = v3424;

    // 0x1808342a4: mov r14, rcx
    r14 = v3206;

    // 0x1808342c6: lea r15, [r11 + r10]
    r15 = v2893;

    // 0x1808342cd: add rbx, rax
    rbx = v3542;

    // 0x1808342d4: add r15, rbx
    r15 = v3540;

    // 0x1808342d7: add rbx, r11
    rbx = v3407;

    // 0x1808342e7: mov r11, rcx
    r11 = v3206;

    // 0x180834312: add r11, r14
    r11 = v3620;

    // 0x18083432d: add rax, r8
    rax = t14;

    // 0x18083433a: add rbx, rax
    rbx = t15;

    // 0x18083434e: add rax, r8
    rax = t16;

    // 0x180834351: sub rax, rbx
    rax = v3703;

    // 0x18083435e: add r11, rax
    r11 = t17;

    // 0x180834365: add r11, rbx
    r11 = v3690;

    // 0x180834396: mov rcx, rdx
    rcx = v3046;

    // 0x180834399: add rbx, r14
    rbx = v3770;

    // 0x18083439c: lea rax, [r11 + rbp]
    rax = v2782;

    // 0x1808343bc: add rax, r8
    rax = t18;

    // 0x1808343c9: add rbx, rax
    rbx = t19;

    // 0x1808343d0: mov rdx, rdi
    rdx = v2891;

    // 0x1808343e0: add rax, r8
    rax = t20;

    // 0x1808343e3: sub rax, rbx
    rax = v3867;

    // 0x1808343f0: add r11, rax
    r11 = t21;

    // 0x1808343f3: mov rdi, rcx
    rdi = v3782;

    // 0x1808343fa: add r11, rbx
    r11 = v3852;

    // 0x18083440a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3102;

    // 0x18083440e: sub rcx, rax
    rcx = t22;

    // 0x18083441b: add rbx, rcx
    rbx = t23;

    // 0x18083442f: mov r14, rdi
    r14 = v3893;

    // 0x180834432: add rcx, rbx
    rcx = v3938;

    // 0x180834435: lea rax, [r11 + rbp]
    rax = v2782;

    // 0x180834448: mov r12, qword ptr [rbp - 0x60]
    r12 = v2792;

    // 0x18083444c: sub r10, r12
    r10 = t24;

    // 0x18083444f: add r9, r10
    r9 = t25;

    // 0x180834452: mov rax, qword ptr [rbp - 0xa0]
    rax = v3016;

    // 0x180834459: or rax, r13
    rax = v4011;

    // 0x18083445c: imul rax, r9
    rax = v4003;

    // 0x18083446a: add rcx, r12
    rcx = t26;

    // 0x18083446d: add rcx, qword ptr [rbp - 0x18]
    rcx = t27;

    // 0x180834489: add rax, r8
    rax = t28;

    // 0x180834496: add rcx, rax
    rcx = t29;

    // 0x1808344aa: add rdi, r8
    rdi = t30;

    // 0x1808344ad: sub rdi, rcx
    rdi = v4112;

    // 0x1808344ba: add rax, rdi
    rax = t31;

    // 0x1808344c1: add rax, rcx
    rax = v4099;

    // 0x1808344ff: add rdi, r9
    rdi = v4188;

    // 0x180834502: lea rcx, [rax + rbp]
    rcx = v2782;

    // 0x180834522: add rax, r8
    rax = t32;

    // 0x18083452f: add rcx, rax
    rcx = t33;

    // 0x180834547: add rax, r8
    rax = t34;

    // 0x18083454a: sub rax, rcx
    rax = v4292;

    // 0x180834557: add rdi, rax
    rdi = t35;

    // 0x18083455e: add rdi, rcx
    rdi = v4268;

    // 0x18083457e: mov rbx, rax
    rbx = v4332;

    // 0x1808345a2: add rcx, r8
    rcx = t36;

    // 0x1808345af: add r11, rcx
    r11 = t37;

    // 0x1808345bf: add rcx, r8
    rcx = t38;

    // 0x1808345c6: sub rcx, r11
    rcx = v4415;

    // 0x1808345d3: add r15, rcx
    r15 = t39;

    // 0x1808345da: add r15, r11
    r15 = v4423;

    // 0x1808345ea: sub r10, r8
    r10 = t40;

    // 0x1808345f7: add rcx, r10
    rcx = t41;

    // 0x180834603: imul rcx, rdx
    rcx = v4476;

    // 0x180834614: mov r9, qword ptr [rbp - 0x40]
    r9 = v3115;

    // 0x180834618: sub r9, r12
    r9 = t42;

    // 0x18083461b: add r9, rdx
    r9 = t43;

    // 0x18083461e: sub r9, r8
    r9 = t44;

    // 0x180834621: sub r9, rcx
    r9 = t45;

    // 0x18083462e: add rdx, r9
    rdx = t46;

    // 0x180834631: add r8, r12
    r8 = t47;

    // 0x180834634: add r8, rcx
    r8 = t48;

    // 0x18083463b: add r8, rdx
    r8 = v4560;

    // 0x180834642: lea rdx, [rdi + rbp]
    rdx = v2782;

    // 0x180834670: add rax, rcx
    rax = v4630;

    // 0x180834673: lea rcx, [r15 + rbp]
    rcx = v2782;

    // 0x180834686: mov r9, rsi
    r9 = v2858;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    rsi = t49;

    // 0x1808346b7: and esi, 0x1fffffff
    rsi = t50;

    // 0x1808346bd: mov rcx, r12
    rcx = v3993;

    // 0x1808346c0: shr rcx, 0x1d
    rcx = t51;

    // 0x1808346ca: setb r8b
    r8 = t52;

    // 0x1808346ce: add ecx, r8d
    rcx = t53;

    // 0x1808346d1: mov r11, rcx
    r11 = v4788;

    // 0x1808346d4: shl r11, 0x1d
    r11 = t54;

    // 0x1808346d8: or rsi, r11
    rsi = t55;

    // 0x1808346db: mov r11, r12
    r11 = v3993;

    // 0x1808346de: mov r14, r12
    r14 = v3993;

    // 0x1808346e1: shr r11, 0x3a
    r11 = t56;

    // 0x1808346eb: sete cl
    rcx = t57;

    // 0x1808346ee: and r8b, cl
    r8 = t58;

    // 0x1808346f1: add r8b, r11b
    r8 = t59;

    // 0x1808346fe: and r10, rsi
    r10 = t60;

    // 0x180834701: movzx ecx, r8b
    rcx = t61;

    // 0x180834705: shl rcx, 0x3a
    rcx = t62;

    // 0x180834709: or r10, rcx
    r10 = t63;

    // 0x180834713: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3180;

    // 0x180834717: sub r10, rsi
    r10 = v4867;

    // 0x18083471a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3193;

    // 0x18083471e: sbb r14, rcx
    r14 = t64;

    // 0x180834730: add r10, rsi
    r10 = v4885;

    // 0x180834752: mov r10, qword ptr [rbp - 0x98]
    r10 = v3234;

    // 0x180834759: mov rdi, r10
    rdi = v4975;

    // 0x18083475c: xor rdi, rsi
    rdi = v4973;

    // 0x180834763: mov rdx, rdi
    rdx = v4986;

    // 0x180834771: mov r8, rdi
    r8 = v4986;

    // 0x180834785: mov r12, r8
    r12 = v5043;

    // 0x180834792: mov r8, r10
    r8 = v4975;

    // 0x180834795: xor r8, rsi
    r8 = v5049;

    // 0x18083479c: mov rdx, r8
    rdx = v5060;

    // 0x1808347a3: mov rdi, r8
    rdi = v5060;

    // 0x1808347ad: shr rdi, cl
    rdi = v5077;

    // 0x1808347bd: mov r14, r10
    r14 = v4975;

    // 0x1808347c0: xor r14, r11
    r14 = v5100;

    // 0x1808347c7: mov rdx, r14
    rdx = v5111;

    // 0x1808347ce: mov r8, r14
    r8 = v5111;

    // 0x1808347f3: mov r11, r10
    r11 = v4975;

    // 0x1808347f6: xor r11, rsi
    r11 = v5166;

    // 0x1808347fd: mov rdx, r11
    rdx = v5177;

    // 0x180834804: mov r14, r11
    r14 = v5177;

    // 0x180834860: mov r14, r10
    r14 = v4975;

    // 0x180834863: xor r14, r11
    r14 = v5290;

    // 0x18083486a: mov rdx, r14
    rdx = v5301;

    // 0x180834871: mov r12, r14
    r12 = v5301;

    // 0x1808348a0: mov r13, rax
    r13 = v5366;

    // 0x1808348b1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3206;

    // 0x1808348b8: mov rdi, rbx
    rdi = v5388;

    // 0x1808348bb: xor rdi, r11
    rdi = v5386;

    // 0x1808348c2: mov rdx, rdi
    rdx = v5399;

    // 0x1808348d2: mov r8, rdi
    r8 = v5399;

    // 0x1808348ec: mov r12, rbx
    r12 = v5388;

    // 0x1808348ef: xor r12, r14
    r12 = v5459;

    // 0x1808348f6: mov rdx, r12
    rdx = v5470;

    // 0x1808348fd: mov rdi, r12
    rdi = v5470;

    // 0x180834922: mov r14, rbx
    r14 = v5388;

    // 0x180834925: xor r14, r11
    r14 = v5525;

    // 0x18083492c: mov rdx, r14
    rdx = v5536;

    // 0x180834933: mov r12, r14
    r12 = v5536;

    // 0x18083494d: mov r10, rcx
    r10 = v5571;

    // 0x180834979: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3856;

    // 0x18083498c: sub r8, rsi
    r8 = v5644;

    // 0x18083499a: mov rcx, r10
    rcx = v5578;

    // 0x1808349b1: mov r12, rbx
    r12 = v5388;

    // 0x1808349b4: xor r12, r14
    r12 = v5689;

    // 0x1808349bb: mov rdx, r12
    rdx = v5700;

    // 0x1808349c2: mov r13, r12
    r13 = v5700;

    // 0x1808349fb: mov r10, rdx
    r10 = v5777;

    // 0x180834a0c: mov r14, rbx
    r14 = v5388;

    // 0x180834a0f: xor r14, r11
    r14 = v5797;

    // 0x180834a16: mov rdx, r14
    rdx = v5808;

    // 0x180834a1d: mov r12, r14
    r12 = v5808;

    // 0x180834a3b: add r8, rsi
    r8 = v5629;

    // 0x180834a3e: mov rax, r12
    rax = v5852;

    // 0x180834a41: sub rax, r8
    rax = v5878;

    // 0x180834a55: add rcx, r8
    rcx = v5870;

    // 0x180834a58: mov r13, rcx
    r13 = v5902;

    // 0x180834a65: mov rdi, rbx
    rdi = v5388;

    // 0x180834a68: xor rdi, r8
    rdi = v5912;

    // 0x180834a6f: mov rdx, rdi
    rdx = v5923;

    // 0x180834a76: mov r10, qword ptr [rbp - 0x58]
    r10 = v4690;

    // 0x180834a81: mov r12, rdi
    r12 = v5923;

    // 0x180834a9b: mov r14, rbx
    r14 = v5388;

    // 0x180834a9e: mov rsi, rbx
    rsi = v5388;

    // 0x180834aa1: xor r14, r11
    r14 = v5982;

    // 0x180834aa8: mov rdx, r14
    rdx = v5995;

    // 0x180834aaf: mov rdi, r14
    rdi = v5995;

    // 0x180834ab9: shr rdi, cl
    rdi = v6012;

    // 0x180834ac7: mov rdx, r10
    rdx = v5936;

    // 0x180834ad4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3950;

    // 0x180834ae8: sub rdx, r13
    rdx = v6069;

    // 0x180834aeb: mov r10, r13
    r10 = v5910;

    // 0x180834b14: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4692;

    // 0x180834b18: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4735;

    // 0x180834b34: mov r12, rsi
    r12 = v5986;

    // 0x180834b37: xor r12, r11
    r12 = v6152;

    // 0x180834b3e: mov rdx, r12
    rdx = v6163;

    // 0x180834b45: mov r13, r12
    r13 = v6163;

    // 0x180834b4f: shr r13, cl
    r13 = v6180;

    // 0x180834b52: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4659;

    // 0x180834b96: mov r11, rsi
    r11 = v5986;

    // 0x180834b99: xor r11, r9
    r11 = v6255;

    // 0x180834ba0: mov rdx, r11
    rdx = v6266;

    // 0x180834ba7: mov r12, r11
    r12 = v6266;

    // 0x180834bbe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4572;

    // 0x180834be7: mov rbx, rcx
    rbx = v6354;

    // 0x180834bf4: mov r11, rsi
    r11 = v5986;

    // 0x180834bf7: xor r11, r9
    r11 = v6363;

    // 0x180834bfe: mov rdx, r11
    rdx = v6374;

    // 0x180834c05: mov r13, r11
    r13 = v6374;

    // 0x180834c15: mov r14, rbx
    r14 = v6407;

    // 0x180834c26: mov rax, r13
    rax = v6438;

    // 0x180834c29: sub rax, r10
    rax = v6445;

    // 0x180834c2c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6105;

    // 0x180834c30: sub rax, rbx
    rax = v6447;

    // 0x180834c4a: mov r9, rsi
    r9 = v5986;

    // 0x180834c4d: xor r9, r8
    r9 = v6475;

    // 0x180834c54: mov rdx, r9
    rdx = v6486;

    // 0x180834c5b: mov r10, qword ptr [rbp - 0x58]
    r10 = v4690;

    // 0x180834c66: mov rdi, r9
    rdi = v6486;

    // 0x180834c84: mov r9, rsi
    r9 = v5986;

    // 0x180834c87: xor r9, r8
    r9 = v6549;

    // 0x180834c8e: mov rdx, r9
    rdx = v6560;

    // 0x180834c95: mov r11, r9
    r11 = v6560;

    // 0x180834cc3: mov r9, rsi
    r9 = v5986;

    // 0x180834cc6: xor r9, r8
    r9 = v6620;

    // 0x180834ccd: mov rdx, r9
    rdx = v6631;

    // 0x180834cd4: mov r11, r9
    r11 = v6631;

    // 0x180834cff: mov r10, qword ptr [rbp - 0x90]
    r10 = v3294;

    // 0x180834d0d: add r8, qword ptr [rbp - 0x30]
    r8 = v5910;

    // 0x180834d1b: sub r9, r8
    r9 = v6716;

    // 0x180834d3a: mov r12, rsi
    r12 = v5986;

    // 0x180834d3d: mov rbx, rsi
    rbx = v5986;

    // 0x180834d40: xor r12, r14
    r12 = v6752;

    // 0x180834d47: mov rsi, r12
    rsi = v6765;

    // 0x180834d4e: mov rdx, r12
    rdx = v6765;

    // 0x180834d83: mov r12, rdx
    r12 = v6839;

    // 0x180834d90: mov r10, rbx
    r10 = v6756;

    // 0x180834d93: xor r10, rsi
    r10 = v6848;

    // 0x180834d9a: mov rdx, r10
    rdx = v6859;

    // 0x180834da1: mov r11, r10
    r11 = v6859;

    // 0x180834db8: sub r11, qword ptr [rbp - 0x30]
    r11 = v6903;

    // 0x180834dbc: sub r11, qword ptr [rbp - 0x20]
    r11 = v6910;

    // 0x180834dc0: sub r11, r15
    r11 = v6918;

    // 0x180834dc3: sub r11, r9
    r11 = v6926;

    // 0x180834dd3: add r8, qword ptr [rbp - 0xa8]
    r8 = v3050;

    // 0x180834dda: add r8, r9
    r8 = v6952;

    // 0x180834dea: mov rdx, r12
    rdx = v6846;

    // 0x180834df5: add rax, rcx
    rax = v6970;

    // 0x180834e07: or rsi, qword ptr [rbp - 0xa0]
    rsi = v3016;

    // 0x180834e0e: mov rax, qword ptr [rbp - 0x120]
    rax = v2976;

    // 0x180834e15: mov r12, qword ptr [rbp - 0x60]
    r12 = v2792;

    // 0x180834e19: sub rax, r12
    rax = t65;

    // 0x180834e1c: or rdx, qword ptr [rbp - 0x18]
    rdx = v6726;

    // 0x180834e20: mov r14, qword ptr [rbp - 0x28]
    r14 = v6407;

    // 0x180834e24: or rsi, r14
    rsi = v7034;

    // 0x180834e27: or rsi, rdx
    rsi = v7062;

    // 0x180834e2a: imul rsi, rax
    rsi = v7045;

    // 0x180834e2e: add rsi, qword ptr [rbp - 0x110]
    rsi = t66;

    // 0x180834e35: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3076;

    // 0x180834e3c: mov rax, qword ptr [rbp - 0x68]
    rax = v3141;

    // 0x180834e40: sub rax, rcx
    rax = t67;

    // 0x180834e43: mov r8, qword ptr [rbp - 0x40]
    r8 = v5777;

    // 0x180834e47: or r8, qword ptr [rbp - 0x50]
    r8 = v5654;

    // 0x180834e4b: mov rdi, r8
    rdi = v7102;

    // 0x180834e52: sub rbx, rcx
    rbx = t68;

    // 0x180834e55: sub rbx, rdi
    rbx = v7115;

    // 0x180834e58: mov r15, qword ptr [rbp - 0x38]
    r15 = v6092;

    // 0x180834e60: add rbx, rdi
    rbx = v7111;

    // 0x180834e63: add rcx, rbx
    rcx = v7088;

    // 0x180834e66: sub rax, rbx
    rax = v7092;

    // 0x180834e70: add rcx, rbx
    rcx = v7145;

    // 0x180834e73: sub rax, rbx
    rax = v7153;

    // 0x180834e7a: add rax, rcx
    rax = v7173;

    // 0x180834e8b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4690;

    // 0x180834e92: mov rax, qword ptr [rbp - 0x128]
    rax = v3089;

    // 0x180834e99: sub rdi, rax
    rdi = t69;

    // 0x180834ea6: add r9, rdi
    r9 = t70;

    // 0x180834eba: add rax, r9
    rax = v7223;

    // 0x180834ebd: sub r10, rax
    r10 = t71;

    // 0x180834eca: add rdi, r10
    rdi = t72;

    // 0x180834ed1: add r9, rdi
    r9 = v7282;

    // 0x180834ee8: sub r10, rax
    r10 = t73;

    // 0x180834eeb: sub r10, rdi
    r10 = v7315;

    // 0x180834eee: sub r10, r9
    r10 = v7323;

    // 0x180834efb: add r11, r10
    r11 = t74;

    // 0x180834efe: add rdi, rax
    rdi = v7256;

    // 0x180834f01: add rdi, r9
    rdi = v7349;

    // 0x180834f08: add rdi, r11
    rdi = v7357;

    // 0x180834f15: mov rax, qword ptr [rbp - 0x98]
    rax = v3234;

    // 0x180834f2e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3128;

    // 0x180834f35: add rcx, r10
    rcx = v7391;

    // 0x180834f45: add r11, r10
    r11 = v7403;

    // 0x180834f48: or r8, qword ptr [rbp - 0x48]
    r8 = v5366;

    // 0x180834f50: sub r11, r8
    r11 = v7410;

    // 0x180834f60: add r9, r8
    r9 = v7425;

    // 0x180834f63: sub rcx, r8
    rcx = v7393;

    // 0x180834f6a: add r9, r10
    r9 = v7463;

    // 0x180834f6d: sub rcx, r10
    rcx = v7455;

    // 0x180834f70: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4867;

    // 0x180834f77: mov r8, r15
    r8 = v7483;

    // 0x180834f7a: mov rax, r12
    rax = v7043;

    // 0x180834f7d: sub r8, r12
    r8 = t75;

    // 0x180834f84: or rdx, r14
    rdx = v7060;

    // 0x180834f87: mov r12, rcx
    r12 = v7475;

    // 0x180834f8e: add r12, r9
    r12 = v7467;

    // 0x180834f91: add r8, rax
    r8 = v7487;

    // 0x180834f94: mov r10, qword ptr [rbp - 0x140]
    r10 = v3167;

    // 0x180834f9b: sub r15, r10
    r15 = v7483;

    // 0x180834f9e: mov r9, rax
    r9 = v7487;

    // 0x180834fa1: mov rax, qword ptr [rbp - 0x148]
    rax = v3154;

    // 0x180834fa8: sbb r9, rax
    r9 = t76;

    // 0x180834fab: mov r11, qword ptr [rbp - 0x90]
    r11 = v3294;

    // 0x180834fc1: mov rbx, r11
    rbx = v7561;

    // 0x180834fc4: add r15, r10
    r15 = v7530;

    // 0x180834fc7: mov r11, r15
    r11 = v7578;

    // 0x180834fcd: mov rax, qword ptr [rbp - 0x88]
    rax = v3206;

    // 0x180834fe8: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5753;

    // 0x180834ff6: mov cl, byte ptr [rbp - 1]
    rcx = t77;

    // 0x180834ff9: mov rax, qword ptr [rbp - 0x20]
    rax = v7014;

    // 0x180835006: mov r15, qword ptr [rbp - 0x138]
    r15 = v2673;

    // 0x18083500d: mov r14, qword ptr [rbp - 0x30]
    r14 = v6995;

    // 0x180835018: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7193;

    // 0x180835043: setne sil
    rsi = t78;

    // 0x180835047: or sil, cl
    rsi = t78;

    // 0x18083504a: and sil, al
    rsi = t78;

    // 0x180835051: mov r11, qword ptr [rbp - 0x38]
    r11 = v6092;

    // 0x180835055: or rcx, r11
    rcx = v7753;

    // 0x180835058: or rcx, rdx
    rcx = v7757;

    // 0x18083505b: imul rcx, r10
    rcx = v7608;

    // 0x18083506f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x180835073: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3221;

    // 0x18083507a: sub rdx, rsi
    rdx = v7801;

    // 0x18083507d: mov rax, qword ptr [rbp - 0x158]
    rax = v3208;

    // 0x180835084: sbb rcx, rax
    rcx = t79;

    // 0x18083508f: add rdx, rsi
    rdx = v7803;

    // 0x1808350b4: mov rax, qword ptr [rbp - 0x48]
    rax = v5366;

    // 0x1808350bc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5852;

    // 0x1808350c3: sub rsi, rcx
    rsi = v7885;

    // 0x1808350d3: mov r9, qword ptr [rbp - 0x40]
    r9 = v5777;

    // 0x1808350db: sub r13, rcx
    r13 = v6438;

    // 0x1808350de: sub r13, rdx
    r13 = v7911;

    // 0x1808350ee: add rcx, qword ptr [rbp - 0xa8]
    rcx = v3050;

    // 0x1808350f5: add rcx, rdx
    rcx = v7937;

    // 0x180835105: mov r10, qword ptr [rbp - 0x28]
    r10 = v6407;

    // 0x18083510d: add rdx, rsi
    rdx = v7955;

    // 0x180835125: add rdx, qword ptr [rbp - 0x160]
    rdx = v3063;

    // 0x180835144: add rcx, rsi
    rcx = v8008;

    // 0x18083514c: sub rsi, rcx
    rsi = v8004;

    // 0x180835159: lea r8, [rsi + rdi]
    r8 = v8030;

    // 0x180835161: sub rsi, r8
    rsi = v8022;

    // 0x18083516e: add r9, rsi
    r9 = v8046;

    // 0x180835175: sub rsi, r9
    rsi = v8038;

    // 0x180835178: add rdi, rsi
    rdi = v8030;

    // 0x18083517f: sub rsi, rdi
    rsi = v8060;

    // 0x18083518c: add r10, rsi
    r10 = v8088;

    // 0x180835194: sub rsi, r10
    rsi = v8080;

    // 0x1808351a1: add r11, rsi
    r11 = v8110;

    // 0x1808351a9: add rcx, rdx
    rcx = v7994;

    // 0x1808351ac: add rcx, r8
    rcx = v8124;

    // 0x1808351af: add rcx, r9
    rcx = v8132;

    // 0x1808351b2: add rcx, rdi
    rcx = v8140;

    // 0x1808351b5: add rcx, r10
    rcx = v8148;

    // 0x1808351b8: add rcx, r11
    rcx = v8156;

    // 0x1808351cb: mov r12, r15
    r12 = v7643;

    // 0x1808351d5: pop rbp
    rbp = v2057;

    // 0x180879582: mov rbp, rsp
    rbp = v8205;

    // 0x18087958c: mov rax, qword ptr [r12]
    rax = v7645;

    // 0x180879597: mov rax, qword ptr [r12 + 0x38]
    rax = v7080;

    // 0x1808795a3: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1808795af: mov r10, qword ptr [r12 + 0xb8]
    r10 = v7522;

    // 0x1808795c0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7969;

    // 0x1808795e8: mov rbx, rsi
    rbx = v8298;

    // 0x180879605: mov r8, rsi
    r8 = v8330;

    // 0x180879613: mov r15, rsi
    r15 = v8345;

    // 0x180879616: mov r14, rsi
    r14 = v8345;

    // 0x180879619: sub r15, r10
    r15 = t80;

    // 0x18087963a: add rcx, r10
    rcx = t81;

    // 0x18087963d: add rcx, rax
    rcx = t82;

    // 0x180879640: mov rsi, rcx
    rsi = v8390;

    // 0x18087964a: lea rax, [rdi + r15]
    rax = t83;

    // 0x180879655: imul rax, r8
    rax = v8411;

    // 0x180879659: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7669;

    // 0x180879665: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7369;

    // 0x180879674: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180879683: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18087968f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v7514;

    // 0x1808796aa: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1808796b9: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x1808796c8: mov rcx, qword ptr [r12 + 0x148]
    rcx = v7588;

    // 0x1808796d7: mov rcx, qword ptr [r12 + 0x140]
    rcx = v7586;

    // 0x180879704: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7775;

    // 0x180879713: mov rcx, qword ptr [r12 + 0x188]
    rcx = v7839;

    // 0x180879722: mov rcx, qword ptr [r12 + 0x180]
    rcx = v7831;

    // 0x18087974f: mov r11, rcx
    r11 = v8653;

    // 0x180879759: mov rsi, rax
    rsi = v8644;

    // 0x180879772: mov r8, rdx
    r8 = v8270;

    // 0x18087978c: mov r14, rdi
    r14 = v8717;

    // 0x1808797c7: or rbx, rcx
    rbx = v8706;

    // 0x1808797d1: lea rdx, [r11 + r15]
    rdx = t84;

    // 0x1808797d5: imul rdx, rbx
    rdx = v8831;

    // 0x1808797e3: add r11, r10
    r11 = t85;

    // 0x1808797e6: add r11, rsi
    r11 = t86;

    // 0x1808797f8: mov rdx, r9
    rdx = v8519;

    // 0x180879802: sub rdx, r9
    rdx = t87;

    // 0x180879805: mov r15, qword ptr [rbp - 0x18]
    r15 = v8330;

    // 0x180879809: mov rsi, r15
    rsi = v8891;

    // 0x18087980c: imul rsi, rdx
    rsi = v8883;

    // 0x180879810: sub rdi, rsi
    rdi = t88;

    // 0x180879813: add rsi, r9
    rsi = t89;

    // 0x180879816: imul rdi, rcx
    rdi = v8899;

    // 0x18087982a: add rsi, rdx
    rsi = t90;

    // 0x180879837: add rax, rsi
    rax = t91;

    // 0x18087985f: mov rdi, rsi
    rdi = v8994;

    // 0x1808798a4: mov r14, rcx
    r14 = v8706;

    // 0x1808798a7: imul r8, rcx
    r8 = v9043;

    // 0x1808798ae: imul rax, r15
    rax = v8945;

    // 0x1808798b2: mov r8, rdi
    r8 = v9002;

    // 0x1808798b5: sub r8, rax
    r8 = t92;

    // 0x1808798b8: add rax, r9
    rax = t93;

    // 0x1808798bb: imul r8, rcx
    r8 = v9089;

    // 0x1808798c8: mov r9d, r10d
    r9 = t94;

    // 0x1808798cb: and r9d, ebx
    r9 = t95;

    // 0x1808798ce: lea edx, [r10 + 0x30]
    rdx = t96;

    // 0x1808798d2: and edx, ebx
    rdx = t97;

    // 0x1808798d4: mov rdi, r10
    rdi = v8266;

    // 0x1808798d7: mov r11, r10
    r11 = v8266;

    // 0x1808798de: shr rdi, 0x17
    rdi = t98;

    // 0x1808798e9: mov r10d, edi
    r10 = t99;

    // 0x1808798ec: and r10d, ebx
    r10 = t100;

    // 0x1808798f2: mov r9d, edi
    r9 = t101;

    // 0x1808798f5: adc r9d, 0
    r9 = t102;

    // 0x1808798f9: mov r15d, r9d
    r15 = t102;

    // 0x1808798fc: shl r9, 0x17
    r9 = t103;

    // 0x180879900: or rdx, r9
    rdx = t104;

    // 0x180879903: and r15d, ebx
    r15 = t105;

    // 0x180879906: mov r9, r11
    r9 = v9146;

    // 0x180879909: shr r9, 0x2e
    r9 = t106;

    // 0x180879917: adc r9d, 0
    r9 = t107;

    // 0x18087991f: shl r9, 0x2e
    r9 = t108;

    // 0x18087992d: and rdx, r8
    rdx = t109;

    // 0x180879937: sub rdx, rcx
    rdx = t110;

    // 0x18087993a: add rdx, r9
    rdx = t111;

    // 0x18087995c: imul rdx, r14
    rdx = v9306;

    // 0x18087997c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8480;

    // 0x18087998b: mov rdx, r14
    rdx = v9382;

    // 0x180879992: mov rax, rdx
    rax = v9405;

    // 0x180879999: mov rsi, rdi
    rsi = v9357;

    // 0x1808799cd: or rcx, r12
    rcx = v9500;

    // 0x1808799d2: mov r11, r14
    r11 = v9382;

    // 0x180879a28: or rcx, r9
    rcx = v9681;

    // 0x180879a35: mov r9, rcx
    r9 = v9695;

    // 0x180879a38: mov r8, rcx
    r8 = v9695;

    // 0x180879a3b: xor r9, r11
    r9 = v9702;

    // 0x180879a42: mov rdx, r9
    rdx = v9715;

    // 0x180879a49: mov r13, qword ptr [rbp - 0x28]
    r13 = v8704;

    // 0x180879a56: mov rax, r9
    rax = v9715;

    // 0x180879a6d: mov r10, r8
    r10 = v9706;

    // 0x180879a70: xor r10, rsi
    r10 = v9767;

    // 0x180879a77: mov rdx, r10
    rdx = v9778;

    // 0x180879a7e: mov r12, r10
    r12 = v9778;

    // 0x180879a9c: mov r11, rax
    r11 = v9818;

    // 0x180879acb: mov rsi, r8
    rsi = v9706;

    // 0x180879ace: xor rsi, rax
    rsi = v9870;

    // 0x180879ad5: mov rdx, rsi
    rdx = v9892;

    // 0x180879adc: mov r9, rsi
    r9 = v9892;

    // 0x180879ae9: shr r9, cl
    r9 = v9913;

    // 0x180879b0c: mov r12, rcx
    r12 = v9975;

    // 0x180879b20: xor r8, rax
    r8 = v9990;

    // 0x180879b27: mov rdx, r8
    rdx = v9999;

    // 0x180879b2e: mov r9, r8
    r9 = v9999;

    // 0x180879b6b: imul r15, rax
    r15 = v9345;

    // 0x180879b6f: mov rdx, rax
    rdx = v10082;

    // 0x180879b7d: mov rax, r14
    rax = v9382;

    // 0x180879ba0: add rcx, r10
    rcx = v10132;

    // 0x180879ba3: imul rcx, rdx
    rcx = v10134;

    // 0x180879ba7: mov rdi, rdx
    rdi = v10093;

    // 0x180879bad: mov r11, qword ptr [rbp - 0x38]
    r11 = v8706;

    // 0x180879bb1: imul r15, r11
    r15 = v10095;

    // 0x180879bb9: imul rcx, r11
    rcx = v10148;

    // 0x180879bcd: mov r15, qword ptr [rbp - 0x10]
    r15 = v9316;

    // 0x180879bd1: mov rcx, r15
    rcx = v10184;

    // 0x180879bf8: imul rdx, rdi
    rdx = v10198;

    // 0x180879bff: imul rcx, r11
    rcx = v10228;

    // 0x180879c16: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9405;

    // 0x180879c1c: mov r9, rsi
    r9 = v10270;

    // 0x180879c23: or rdx, r9
    rdx = v10244;

    // 0x180879c4b: or rdx, r9
    rdx = v10334;

    // 0x180879c4e: mov rax, r10
    rax = v10132;

    // 0x180879c5b: imul rax, rdi
    rax = v10350;

    // 0x180879c65: imul rax, r11
    rax = v10381;

    // 0x180879c6c: mov rsi, r15
    rsi = v10184;

    // 0x180879c6f: mov rax, r15
    rax = v10184;

    // 0x180879c9d: mov rdx, r15
    rdx = v10435;

    // 0x180879ca3: add rdx, qword ptr [rbp - 0x60]
    rdx = t112;

    // 0x180879ca7: imul rdx, qword ptr [rbp - 0x18]
    rdx = v10453;

    // 0x180879cac: imul rcx, rdi
    rcx = v10416;

    // 0x180879cb0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8994;

    // 0x180879cb4: sub rdi, rdx
    rdi = t113;

    // 0x180879cb7: add rdi, rcx
    rdi = t114;

    // 0x180879cba: add rdx, rbx
    rdx = t115;

    // 0x180879cbd: imul rdi, r11
    rdi = v10479;

    // 0x180879cde: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8866;

    // 0x180879cf5: mov r10, rbx
    r10 = v10532;

    // 0x180879d02: mov rcx, r11
    rcx = v10499;

    // 0x180879d35: or r13, r10
    r13 = v10669;

    // 0x180879d42: mov r10, rbx
    r10 = v10532;

    // 0x180879d96: or r13, r9
    r13 = v10826;

    // 0x180879da3: mov rax, r13
    rax = v10842;

    // 0x180879da6: xor rax, rdx
    rax = v10849;

    // 0x180879dad: mov rdi, rax
    rdi = v10860;

    // 0x180879db4: mov r10, qword ptr [rbp - 0x28]
    r10 = v8704;

    // 0x180879dbf: mov rsi, rax
    rsi = v10860;

    // 0x180879dd0: mov r14, rsi
    r14 = v10904;

    // 0x180879ddd: mov rsi, r13
    rsi = v10842;

    // 0x180879de0: xor rsi, rax
    rsi = v10913;

    // 0x180879de7: mov rdi, rsi
    rdi = v10924;

    // 0x180879dee: mov r9, rsi
    r9 = v10924;

    // 0x180879e0a: mov r12, r14
    r12 = v10957;

    // 0x180879e38: mov rdx, r13
    rdx = v10842;

    // 0x180879e3f: xor rdx, rax
    rdx = v11017;

    // 0x180879e46: mov rdi, rdx
    rdi = v11039;

    // 0x180879e4d: mov rsi, rdx
    rsi = v11039;

    // 0x180879e91: mov r11, rcx
    r11 = v11144;

    // 0x180879ea5: mov rdx, r13
    rdx = v10842;

    // 0x180879ea8: xor rdx, rax
    rdx = v11159;

    // 0x180879eaf: mov rdi, rdx
    rdi = v11170;

    // 0x180879eb6: mov rsi, rdx
    rsi = v11170;

    // 0x180879ec4: xor rsi, rdx
    rsi = v11170;

    // 0x180879f00: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10511;

    // 0x180879f08: mov rdx, rax
    rdx = v11273;

    // 0x180879f15: mov rax, qword ptr [rbp - 0x58]
    rax = v8467;

    // 0x180879f1c: sub r8, rcx
    r8 = v11300;

    // 0x180879f1f: imul r8, qword ptr [rbp - 0xd8]
    r8 = v11308;

    // 0x180879f2a: add r15, rcx
    r15 = v11320;

    // 0x180879f47: mov rax, r14
    rax = v11347;

    // 0x180879f4a: sub rax, rbx
    rax = v11349;

    // 0x180879f51: mov r15, rdx
    r15 = v11286;

    // 0x180879f65: mov rsi, rdx
    rsi = v11378;

    // 0x180879f68: mov r8, qword ptr [rbp - 0x60]
    r8 = v8266;

    // 0x180879f6c: sub rsi, r8
    rsi = t116;

    // 0x180879f6f: add rsi, rbx
    rsi = v11390;

    // 0x180879f72: add rsi, rax
    rsi = v11398;

    // 0x180879f75: add rdx, qword ptr [rbp - 0xe0]
    rdx = t117;

    // 0x180879f7c: mov r12, qword ptr [rbp - 0x18]
    r12 = v8330;

    // 0x180879f80: imul rsi, r12
    rsi = v11406;

    // 0x180879f84: sub rdx, rsi
    rdx = t118;

    // 0x180879f87: add rcx, r8
    rcx = t119;

    // 0x180879f8a: mov rbx, r8
    rbx = v11388;

    // 0x180879f8d: add rcx, rsi
    rcx = t120;

    // 0x180879f90: mov r13, qword ptr [rbp - 0x38]
    r13 = v8706;

    // 0x180879f94: imul rdx, r13
    rdx = v11428;

    // 0x180879f98: add rcx, rdx
    rcx = t121;

    // 0x180879fac: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8558;

    // 0x180879fb3: sub rax, r9
    rax = v11470;

    // 0x180879fc2: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8571;

    // 0x180879fc9: sbb rdx, r8
    rdx = v11493;

    // 0x180879fd4: add rax, r9
    rax = v11483;

    // 0x180879ff7: mov rax, qword ptr [rbp - 0x120]
    rax = v9382;

    // 0x18087a010: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9405;

    // 0x18087a016: mov rdx, rsi
    rdx = v11599;

    // 0x18087a01d: or rcx, rdx
    rcx = v11573;

    // 0x18087a041: or rcx, rdx
    rcx = v11663;

    // 0x18087a044: mov rax, r14
    rax = v11347;

    // 0x18087a04a: mov rdx, r11
    rdx = v11288;

    // 0x18087a050: mov r9, qword ptr [rbp - 0x70]
    r9 = v10146;

    // 0x18087a054: imul rax, r9
    rax = v11679;

    // 0x18087a05b: imul rax, r13
    rax = v11703;

    // 0x18087a05f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10499;

    // 0x18087a06a: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8653;

    // 0x18087a074: mov rax, rbx
    rax = v11444;

    // 0x18087a077: sub r11, rbx
    r11 = t122;

    // 0x18087a07e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8847;

    // 0x18087a085: sub rbx, rdx
    rbx = t123;

    // 0x18087a088: mov r15, rdx
    r15 = v11687;

    // 0x18087a08b: add rbx, r11
    rbx = v11754;

    // 0x18087a08e: imul rbx, r12
    rbx = v11764;

    // 0x18087a092: lea ecx, [rax + 0x28]
    rcx = t124;

    // 0x18087a095: mov r8, rax
    r8 = v11738;

    // 0x18087a098: and ecx, edi
    rcx = t125;

    // 0x18087a09f: setb al
    rax = t126;

    // 0x18087a0a2: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9159;

    // 0x18087a0a9: add edi, eax
    rdi = t127;

    // 0x18087a0ab: mov rdx, rdi
    rdx = v11809;

    // 0x18087a0ae: shl rdx, 0x17
    rdx = t128;

    // 0x18087a0b2: or rcx, rdx
    rcx = t129;

    // 0x18087a0bd: sete dl
    rdx = t130;

    // 0x18087a0c0: and edx, eax
    rdx = t131;

    // 0x18087a0c2: add edx, dword ptr [rbp - 0xb0]
    rdx = t132;

    // 0x18087a0c8: shl rdx, 0x2e
    rdx = t133;

    // 0x18087a0cc: and rcx, rsi
    rcx = t134;

    // 0x18087a0cf: mov rdi, rsi
    rdi = v11661;

    // 0x18087a0d2: or rcx, rdx
    rcx = t135;

    // 0x18087a0d5: mov rax, rcx
    rax = v11882;

    // 0x18087a0d8: sub rax, r15
    rax = t136;

    // 0x18087a0db: lea rdx, [rbx + r15]
    rdx = t137;

    // 0x18087a0df: mov rsi, r14
    rsi = v11347;

    // 0x18087a0e2: sub rsi, rcx
    rsi = t138;

    // 0x18087a0e5: imul rsi, r9
    rsi = v11903;

    // 0x18087a0e9: add rax, rsi
    rax = t139;

    // 0x18087a0ec: mov r14, rsi
    r14 = v11911;

    // 0x18087a0ef: sub rax, rbx
    rax = t140;

    // 0x18087a0f2: mov r9, r13
    r9 = v11454;

    // 0x18087a0f5: imul rax, r13
    rax = v11925;

    // 0x18087a0f9: mov r13, qword ptr [rax + rdx]
    r13 = v11715;

    // 0x18087a10a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8644;

    // 0x18087a121: add rax, r11
    rax = v11962;

    // 0x18087a124: add rdx, r8
    rdx = t141;

    // 0x18087a127: sub rcx, rdx
    rcx = t142;

    // 0x18087a12a: mov rsi, rdx
    rsi = v11978;

    // 0x18087a12d: add rcx, r14
    rcx = t143;

    // 0x18087a130: imul rax, r12
    rax = v11970;

    // 0x18087a134: sub rcx, rax
    rcx = t144;

    // 0x18087a141: add rdx, rcx
    rdx = t145;

    // 0x18087a144: add rsi, rax
    rsi = t146;

    // 0x18087a147: imul rdx, r9
    rdx = v12018;

    // 0x18087a14b: mov r11, r9
    r11 = v11933;

    // 0x18087a14e: add rsi, rdx
    rsi = t147;

    // 0x18087a167: mov rax, r13
    rax = v11939;

    // 0x18087a179: mov rdx, rax
    rdx = v12098;

    // 0x18087a180: or r9, rdx
    r9 = v12065;

    // 0x18087a183: mov rdx, r13
    rdx = v11939;

    // 0x18087a19d: mov rax, r9
    rax = v12115;

    // 0x18087a1ad: or rax, rsi
    rax = v12173;

    // 0x18087a1b7: mov r9, qword ptr [rbp - 0x118]
    r9 = v8493;

    // 0x18087a1c1: imul rax, r12
    rax = v12200;

    // 0x18087a1d7: mov rdx, r13
    rdx = v11939;

    // 0x18087a1ee: or r8, rdx
    r8 = v12223;

    // 0x18087a1f3: mov rdx, r13
    rdx = v11939;

    // 0x18087a209: add r8, rdx
    r8 = v12328;

    // 0x18087a216: add r8, rax
    r8 = v12352;

    // 0x18087a22a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v8584;

    // 0x18087a231: mov rax, r11
    rax = v12385;

    // 0x18087a234: xor rax, r9
    rax = v12383;

    // 0x18087a23b: mov r8, rax
    r8 = v12396;

    // 0x18087a24b: mov rdx, rax
    rdx = v12396;

    // 0x18087a266: mov rsi, r11
    rsi = v12385;

    // 0x18087a269: xor rsi, rax
    rsi = v12453;

    // 0x18087a270: mov r8, rsi
    r8 = v12464;

    // 0x18087a277: mov rdi, rsi
    rdi = v12464;

    // 0x18087a293: mov r15, r11
    r15 = v12385;

    // 0x18087a296: xor r15, r10
    r15 = v12501;

    // 0x18087a29d: mov r8, r15
    r8 = v12512;

    // 0x18087a2a4: mov r9, r15
    r9 = v12512;

    // 0x18087a2cd: mov rsi, r11
    rsi = v12385;

    // 0x18087a2d0: xor rsi, rax
    rsi = v12574;

    // 0x18087a2d7: mov r8, rsi
    r8 = v12585;

    // 0x18087a2de: mov r10, rsi
    r10 = v12585;

    // 0x18087a33a: xor r11, r9
    r11 = v12698;

    // 0x18087a341: mov r8, r11
    r8 = v12707;

    // 0x18087a348: mov r15, r11
    r15 = v12707;

    // 0x18087a377: mov rdi, rcx
    rdi = v12772;

    // 0x18087a388: mov r10, qword ptr [rbp - 0x50]
    r10 = v8866;

    // 0x18087a38c: mov r9, r10
    r9 = v12794;

    // 0x18087a38f: xor r9, rsi
    r9 = v12792;

    // 0x18087a396: mov r8, r9
    r8 = v12805;

    // 0x18087a39d: mov rdx, r9
    rdx = v12805;

    // 0x18087a3a0: mov r14b, byte ptr [rbp - 0x80]
    r14 = t148;

    // 0x18087a3a4: mov ecx, r14d
    rcx = t149;

    // 0x18087a3c1: mov r9, r10
    r9 = v12794;

    // 0x18087a3c4: mov r11, r10
    r11 = v12794;

    // 0x18087a3c7: xor r9, rsi
    r9 = v12852;

    // 0x18087a3ce: mov r8, r9
    r8 = v12865;

    // 0x18087a3d5: mov r10, r9
    r10 = v12865;

    // 0x18087a3d8: mov ecx, r14d
    rcx = t150;

    // 0x18087a405: mov r10, r11
    r10 = v12856;

    // 0x18087a408: mov r15, r11
    r15 = v12856;

    // 0x18087a40b: xor r10, r9
    r10 = v12926;

    // 0x18087a412: mov r8, r10
    r8 = v12939;

    // 0x18087a419: mov rbx, r10
    rbx = v12939;

    // 0x18087a41c: mov ecx, r14d
    rcx = t151;

    // 0x18087a443: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8704;

    // 0x18087a447: mov r11, qword ptr [rbp - 0x18]
    r11 = v8330;

    // 0x18087a45c: sub r10, r12
    r10 = v13026;

    // 0x18087a45f: imul r10, rdi
    r10 = v13028;

    // 0x18087a473: mov r9, r15
    r9 = v12930;

    // 0x18087a476: mov rax, r15
    rax = v12930;

    // 0x18087a479: xor r9, rsi
    r9 = v13049;

    // 0x18087a480: mov r8, r9
    r8 = v13062;

    // 0x18087a487: mov r15, r9
    r15 = v13062;

    // 0x18087a48a: mov ecx, r14d
    rcx = t152;

    // 0x18087a4b6: mov rdi, rsi
    rdi = v13138;

    // 0x18087a4c3: xor rax, rsi
    rax = v13142;

    // 0x18087a4ca: mov r8, rax
    r8 = v13151;

    // 0x18087a4d1: mov r15, rax
    r15 = v13151;

    // 0x18087a4d4: mov ecx, r14d
    rcx = t153;

    // 0x18087a4f6: add r10, r12
    r10 = v13036;

    // 0x18087a513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10842;

    // 0x18087a517: xor rdx, rax
    rdx = v13249;

    // 0x18087a51e: mov r8, rdx
    r8 = v13260;

    // 0x18087a525: mov r9, rdx
    r9 = v13260;

    // 0x18087a528: mov ecx, r14d
    rcx = t154;

    // 0x18087a546: add rsi, r10
    rsi = v13223;

    // 0x18087a559: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11286;

    // 0x18087a575: sub rdx, rax
    rdx = v13368;

    // 0x18087a582: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9706;

    // 0x18087a589: xor rbx, r10
    rbx = v13384;

    // 0x18087a590: mov r8, rbx
    r8 = v13395;

    // 0x18087a597: mov r9, rbx
    r9 = v13395;

    // 0x18087a5b5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8706;

    // 0x18087a5c5: imul rdx, rcx
    rdx = v13376;

    // 0x18087a5cc: sub r9, rax
    r9 = v13476;

    // 0x18087a5dc: mov r14, r13
    r14 = v11939;

    // 0x18087a5df: xor r14, r10
    r14 = v13500;

    // 0x18087a5e6: mov r8, r14
    r8 = v13511;

    // 0x18087a5ed: mov rbx, r14
    rbx = v13511;

    // 0x18087a61a: mov r14, r13
    r14 = v11939;

    // 0x18087a61d: xor r14, r9
    r14 = v13565;

    // 0x18087a624: mov r8, r14
    r8 = v13576;

    // 0x18087a62b: mov r10, r14
    r10 = v13576;

    // 0x18087a641: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10146;

    // 0x18087a64b: imul r12, rcx
    r12 = v13546;

    // 0x18087a67a: mov rbx, r13
    rbx = v11939;

    // 0x18087a67d: xor rbx, r9
    rbx = v13679;

    // 0x18087a684: mov r8, rbx
    r8 = v13690;

    // 0x18087a68b: mov r14, rbx
    r14 = v13690;

    // 0x18087a6cd: mov r14, r13
    r14 = v11939;

    // 0x18087a6d0: xor r14, rbx
    r14 = v13776;

    // 0x18087a6d7: mov r8, r14
    r8 = v13787;

    // 0x18087a6de: mov r15, r14
    r15 = v13787;

    // 0x18087a71d: mov rdi, rcx
    rdi = v13872;

    // 0x18087a72e: xor r13, r9
    r13 = v13892;

    // 0x18087a735: mov r8, r13
    r8 = v13901;

    // 0x18087a73c: mov rbx, r13
    rbx = v13901;

    // 0x18087a758: sub rbx, rax
    rbx = v13952;

    // 0x18087a775: add rsi, rax
    rsi = v13994;

    // 0x18087a78f: add rax, rcx
    rax = v14028;

    // 0x18087a7a3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10842;

    // 0x18087a7a7: mov rsi, rdi
    rsi = v14061;

    // 0x18087a7aa: xor rsi, rdx
    rsi = v14059;

    // 0x18087a7b1: mov r8, rsi
    r8 = v14072;

    // 0x18087a7b8: mov rax, rsi
    rax = v14072;

    // 0x18087a7c9: xor rax, rsi
    rax = v14072;

    // 0x18087a7da: mov rcx, rdi
    rcx = v14061;

    // 0x18087a7dd: xor rcx, rdx
    rcx = v14118;

    // 0x18087a7e4: mov r8, rcx
    r8 = v14129;

    // 0x18087a7eb: mov rdi, rcx
    rdi = v14129;

    // 0x18087a7ee: mov rsi, rcx
    rsi = v14129;

    // 0x18087a824: mov r15, qword ptr [rbp - 0x58]
    r15 = v8467;

    // 0x18087a838: mov r9, r15
    r9 = v14212;

    // 0x18087a84a: mov rsi, rcx
    rsi = v14204;

    // 0x18087a867: mov r9, r15
    r9 = v14212;

    // 0x18087a8ab: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13459;

    // 0x18087a8af: or rcx, qword ptr [rbp - 0x128]
    rcx = v14421;

    // 0x18087a8b6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v11247;

    // 0x18087a8c0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v11131;

    // 0x18087a8ce: or rdi, rdx
    rdi = v14441;

    // 0x18087a8db: mov r10, qword ptr [rbp - 0x90]
    r10 = v9706;

    // 0x18087a8e2: mov r9, r10
    r9 = v14457;

    // 0x18087a8e5: xor r9, r8
    r9 = v14455;

    // 0x18087a8ec: mov rdx, r9
    rdx = v14468;

    // 0x18087a8f3: mov rsi, r9
    rsi = v14468;

    // 0x18087a912: mov rcx, r10
    rcx = v14457;

    // 0x18087a915: xor rcx, r8
    rcx = v14512;

    // 0x18087a91c: mov rdx, rcx
    rdx = v14523;

    // 0x18087a923: mov r9, rcx
    r9 = v14523;

    // 0x18087a926: mov r10, rcx
    r10 = v14523;

    // 0x18087a95f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v8240;

    // 0x18087a966: sub r14, rax
    r14 = t155;

    // 0x18087a969: imul rdi, r14
    rdi = v14608;

    // 0x18087a97d: mov r11, r15
    r11 = v14212;

    // 0x18087a990: mov r8, rdx
    r8 = v14598;

    // 0x18087a9f5: add rax, rdi
    rax = t156;

    // 0x18087a9f8: sub rcx, rdi
    rcx = t157;

    // 0x18087a9fb: mov rdx, r14
    rdx = v14608;

    // 0x18087aa01: mov r12, qword ptr [rbp - 0x70]
    r12 = v13622;

    // 0x18087aa05: imul rcx, r12
    rcx = v14841;

    // 0x18087aa09: add rax, rcx
    rax = t158;

    // 0x18087aa0c: sub rdx, rcx
    rdx = t159;

    // 0x18087aa0f: mov r9, qword ptr [rbp - 0x78]
    r9 = v13872;

    // 0x18087aa17: add rdx, rax
    rdx = v14865;

    // 0x18087aa21: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8428;

    // 0x18087aa28: mov rax, qword ptr [rbp - 0x178]
    rax = v8506;

    // 0x18087aa2f: sub rdx, rax
    rdx = t160;

    // 0x18087aa32: mov r13, qword ptr [rbp - 0x48]
    r13 = v12772;

    // 0x18087aa36: or r13, qword ptr [rbp - 0x40]
    r13 = v13008;

    // 0x18087aa3a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v13187;

    // 0x18087aa41: or r13, rdi
    r13 = v14920;

    // 0x18087aa44: mov rcx, r13
    rcx = v14929;

    // 0x18087aa47: imul rcx, rdx
    rcx = v14910;

    // 0x18087aa4b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v8493;

    // 0x18087aa52: sub rsi, rax
    rsi = t161;

    // 0x18087aa55: add rax, rcx
    rax = t162;

    // 0x18087aa58: sub rsi, rcx
    rsi = t163;

    // 0x18087aa5b: sub rdx, rcx
    rdx = t164;

    // 0x18087aa5e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v13344;

    // 0x18087aa62: mov rcx, rbx
    rcx = v14976;

    // 0x18087aa69: add rax, rcx
    rax = v14952;

    // 0x18087aa6c: sub rdx, rcx
    rdx = v14968;

    // 0x18087aa6f: sub rsi, rcx
    rsi = v14960;

    // 0x18087aa72: mov rcx, rdx
    rcx = v14992;

    // 0x18087aa75: mov r14, qword ptr [rbp - 0x10]
    r14 = v13459;

    // 0x18087aa79: imul rcx, r14
    rcx = v15008;

    // 0x18087aa7d: add rax, rcx
    rax = t165;

    // 0x18087aa80: sub rsi, rcx
    rsi = t166;

    // 0x18087aa83: sub rdx, rcx
    rdx = t167;

    // 0x18087aa86: imul rsi, r12
    rsi = v15024;

    // 0x18087aa8a: add rax, rsi
    rax = t168;

    // 0x18087aa8d: mov rcx, rdx
    rcx = v15032;

    // 0x18087aa90: sub rcx, rsi
    rcx = t169;

    // 0x18087aa97: add rcx, rax
    rcx = v15044;

    // 0x18087aaab: mov r11, qword ptr [rbp - 0x28]
    r11 = v8704;

    // 0x18087aab2: mov r8, qword ptr [rbp - 0x180]
    r8 = v8441;

    // 0x18087aab9: sub r8, rcx
    r8 = t170;

    // 0x18087aac6: lea rax, [r8 + rdx]
    rax = t171;

    // 0x18087aaca: imul rax, r13
    rax = v15108;

    // 0x18087aace: mov r10, qword ptr [rbp - 0x188]
    r10 = v8454;

    // 0x18087aad5: sub r10, rcx
    r10 = t172;

    // 0x18087aad8: sub r10, rax
    r10 = t173;

    // 0x18087aadb: add r10, rdx
    r10 = t174;

    // 0x18087aade: mov rsi, rbx
    rsi = v14976;

    // 0x18087aae5: sub r8, rax
    r8 = t175;

    // 0x18087aae8: sub r8, rsi
    r8 = v15146;

    // 0x18087aaeb: add r8, rdx
    r8 = t176;

    // 0x18087aaee: mov rdx, r8
    rdx = v15162;

    // 0x18087aaf1: add rax, rcx
    rax = t177;

    // 0x18087aaf4: sub r10, rsi
    r10 = v15132;

    // 0x18087aaf7: add rax, rsi
    rax = v15172;

    // 0x18087aafa: mov rcx, r8
    rcx = v15162;

    // 0x18087aafd: imul rcx, r14
    rcx = v15196;

    // 0x18087ab01: sub r10, rcx
    r10 = t178;

    // 0x18087ab04: sub rdx, rcx
    rdx = t179;

    // 0x18087ab07: add rax, rcx
    rax = t180;

    // 0x18087ab0a: imul r10, r12
    r10 = v15202;

    // 0x18087ab0e: sub rdx, r10
    rdx = t181;

    // 0x18087ab11: add rax, r10
    rax = t182;

    // 0x18087ab1e: add rcx, rax
    rcx = t183;

    // 0x18087ab25: add rcx, rdx
    rcx = v15248;

    // 0x18087ab36: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12180;

    // 0x18087ab52: mov rsi, r11
    rsi = v15087;

    // 0x18087ab57: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8298;

    // 0x18087ab60: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8480;

    // 0x18087ab64: add rcx, r15
    rcx = v15289;

    // 0x18087ab6f: or r11, rdi
    r11 = v14927;

    // 0x18087ab76: add rax, rcx
    rax = v15283;

    // 0x18087ab79: sub r15, rcx
    r15 = v15289;

    // 0x18087ab7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8866;

    // 0x18087ab80: add rcx, r15
    rcx = v15346;

    // 0x18087ab83: add r15, qword ptr [rbp - 0x120]
    r15 = v15346;

    // 0x18087ab8e: add rax, rcx
    rax = v15338;

    // 0x18087ab91: sub r15, rcx
    r15 = v15364;

    // 0x18087ab94: mov rcx, r14
    rcx = v15010;

    // 0x18087ab9a: or rcx, r9
    rcx = v15394;

    // 0x18087ab9d: imul r15, rcx
    r15 = v15384;

    // 0x18087aba4: mov rax, qword ptr [rbp - 0x1a0]
    rax = v8361;

    // 0x18087abab: sub rax, qword ptr [rbp - 0x60]
    rax = t184;

    // 0x18087abaf: add rax, qword ptr [rbp - 0x190]
    rax = t185;

    // 0x18087abbc: or r13, rbx
    r13 = v15445;

    // 0x18087abbf: or r13, r9
    r13 = v15452;

    // 0x18087abc2: imul r13, rax
    r13 = v15430;

    // 0x18087abc6: add r13, qword ptr [rbp - 0x198]
    r13 = t186;

    // 0x18087abd1: mov rdi, qword ptr [rbp - 0x148]
    rdi = v13850;

    // 0x18087abde: mov rax, qword ptr [rbp - 0x38]
    rax = v8706;

    // 0x18087abec: mov rcx, rsi
    rcx = v15295;

    // 0x18087abf9: mov rax, qword ptr [rbp - 0x170]
    rax = v9975;

    // 0x18087ac08: mov rdx, rax
    rdx = v15543;

    // 0x18087ac1a: mov rsi, qword ptr [rbp - 0x168]
    rsi = v11144;

    // 0x18087ac23: mov rax, rcx
    rax = v15518;

    // 0x18087ac26: or rax, r11
    rax = v15579;

    // 0x18087ac2c: or rax, rsi
    rax = v15588;

    // 0x18087ac2f: or rax, rdi
    rax = v15595;

    // 0x18087ac3c: imul rcx, rax
    rcx = v15609;

    // 0x18087ac4e: mul rdx
    rax = v15626;

    // 0x18087ac51: add rdx, rcx
    rdx = v15611;

    // 0x18087ac6e: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v8545;

    // 0x18087ac79: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v8532;

    // 0x18087ac8b: add rdx, rsi
    rdx = v15669;

    // 0x18087ac8e: add rdx, rcx
    rdx = v15663;

    // 0x18087aca3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8584;

    // 0x18087acbc: mov rdx, r11
    rdx = v15726;

    // 0x18087acc3: add rdx, rcx
    rdx = v15722;

    // 0x18087acf1: add r12, r11
    r12 = v15757;

    // 0x18087acf4: mov r14, qword ptr [rbp - 0x100]
    r14 = v8253;

    // 0x18087ad0c: mov rax, r14
    rax = v15794;

    // 0x18087ad1e: mov rdx, rsi
    rdx = v15772;

    // 0x18087ad38: mov r8, qword ptr [rbp - 0xc8]
    r8 = v12040;

    // 0x18087ad3f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v12364;

    // 0x18087ad57: mov rax, r14
    rax = v15794;

    // 0x18087ad8e: add r13, r12
    r13 = v15997;

    // 0x18087adc9: add rdi, r12
    rdi = v15786;

    // 0x18087adcc: sub rdi, r13
    rdi = v16056;

    // 0x18087adf0: mov rax, r14
    rax = v15794;

    // 0x18087adfd: mov r9, rsi
    r9 = v16044;

    // 0x18087ae2c: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v8190;

    // 0x18087ae33: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v14040;

    // 0x18087ae3d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v14887;

    // 0x18087ae48: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15066;

    // 0x18087ae53: mov r8, qword ptr [rbp - 0x58]
    r8 = v15260;

    // 0x18087ae65: mov r8, qword ptr [rbp - 0x68]
    r8 = v15470;

    // 0x18087ae70: mov r8, qword ptr [rbp - 0x38]
    r8 = v15673;

    // 0x18087ae7b: mov r8, qword ptr [rbp - 0x60]
    r8 = v15697;

    // 0x18087aead: add rcx, rdx
    rcx = v16390;

    // 0x18087aeb0: sub r12, qword ptr [rbp - 0x50]
    r12 = v15786;

    // 0x18087aeb4: add r12, rcx
    r12 = v16404;

    // 0x18087aeb7: mov rax, qword ptr [rbp - 0xe8]
    rax = v8584;

    // 0x18087aecc: sub r11, r13
    r11 = v15757;

    // 0x18087aecf: add r11, rax
    r11 = v16432;

    // 0x18087aed2: sub r11, rdi
    r11 = v16444;

    // 0x18087aed5: mov r13, qword ptr [rbp - 0x70]
    r13 = v13622;

    // 0x18087aed9: imul r12, r13
    r12 = v16420;

    // 0x18087aedd: mov rax, qword ptr [rbp - 0x18]
    rax = v16076;

    // 0x18087aee1: add rax, r12
    rax = v16462;

    // 0x18087aee7: mov r15, qword ptr [rbp - 0x78]
    r15 = v13872;

    // 0x18087aeef: add r11, rax
    r11 = v16468;

    // 0x18087af03: mov r11, qword ptr [rbp - 0xd8]
    r11 = v11470;

    // 0x18087af18: mov rax, r11
    rax = v16511;

    // 0x18087af1e: mov rcx, rax
    rcx = v16521;

    // 0x18087af21: add rdx, rdi
    rdx = v16513;

    // 0x18087af24: mov r10, qword ptr [rbp - 0xe0]
    r10 = v11493;

    // 0x18087af2f: add rsi, rdx
    rsi = v16528;

    // 0x18087af4a: mov rax, r11
    rax = v16511;

    // 0x18087af50: mov rdi, rax
    rdi = v16560;

    // 0x18087af53: add rdx, r8
    rdx = v16552;

    // 0x18087af56: mov r8, r10
    r8 = v16536;

    // 0x18087af5d: add r8, rdx
    r8 = v16567;

    // 0x18087af60: add rdi, qword ptr [rbp - 0x1c0]
    rdi = v8610;

    // 0x18087af6e: mov rax, qword ptr [rbp - 0x28]
    rax = v15602;

    // 0x18087af79: add rdx, r8
    rdx = v16607;

    // 0x18087af7c: add rax, rcx
    rax = v16526;

    // 0x18087af9a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12654;

    // 0x18087afa4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13008;

    // 0x18087afa8: imul rax, rsi
    rax = v16666;

    // 0x18087afd0: mov r9, qword ptr [rbp - 0x10]
    r9 = v13459;

    // 0x18087afd4: imul rcx, r9
    rcx = v16690;

    // 0x18087afec: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12772;

    // 0x18087b00c: add rcx, rdx
    rcx = v16755;

    // 0x18087b00f: imul rcx, rsi
    rcx = v16757;

    // 0x18087b02b: sub rdx, rsi
    rdx = v16769;

    // 0x18087b040: sub rdx, rdi
    rdx = v16791;

    // 0x18087b050: imul r8, r9
    r8 = v16823;

    // 0x18087b064: imul r9, r13
    r9 = v16845;

    // 0x18087b07c: add rax, qword ptr [rbp - 0x100]
    rax = v8253;

    // 0x18087b086: add rax, rsi
    rax = v16887;

    // 0x18087b089: add rax, rdi
    rax = v16895;

    // 0x18087b092: add rax, r10
    rax = v16919;

    // 0x18087b0a5: mov r12, r14
    r12 = v16244;

    // 0x18087b0af: pop rbp
    rbp = v8200;

    // 0x180391a79: mov rsp, r12
    rsp = v16953;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16259;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16272;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16285;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7522;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15412;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v16309;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16490;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801ab428: mov rbx, r9
    rbx = v17009;

    // 0x1801ab42b: mov r11, rdx
    r11 = v16997;

    // 0x1801ab42e: mov rsi, rcx
    rsi = v16995;

    // 0x1801ab43b: imul rdx, rax
    rdx = t187;

    // 0x1801ab43f: mov r13, rdx
    r13 = v17171;

    // 0x1801ab442: shr r13, 0x20
    r13 = t188;

    // 0x1801ab446: mov rcx, rdx
    rcx = v17171;

    // 0x1801ab449: shr rcx, 0x3c
    rcx = t189;

    // 0x1801ab44d: shr r13, cl
    r13 = t190;

    // 0x1801ab450: xor r13, rdx
    r13 = t191;

    // 0x1801ab453: imul r13, rax
    r13 = t192;

    // 0x1801ab457: xor r13, r11
    r13 = t193;

    // 0x1801ab45a: mov r9, qword ptr [rsi]
    r9 = t194;

    // 0x1801ab45d: mov r12, qword ptr [rsi + 8]
    r12 = t195;

    // 0x1801ab461: mov r15, rbx
    r15 = v17163;

    // 0x1801ab464: sub r12, r9
    r12 = t196;

    // 0x1801ab467: imul eax, r13d, -0x37
    rax = t197;

    // 0x1801ab46b: xor al, 0x51
    rax = t198;

    // 0x1801ab46d: mov ecx, eax
    rcx = t199;

    // 0x1801ab46f: sar r12, cl
    r12 = t200;

    // 0x1801ab472: sub r15, r9
    r15 = t201;

    // 0x1801ab47f: imul rcx, r13
    rcx = t202;

    // 0x1801ab48d: xor rdx, rcx
    rdx = t203;

    // 0x1801ab490: mov r10, qword ptr [rsi + 0x10]
    r10 = t204;

    // 0x1801ab494: sub r10, r9
    r10 = t205;

    // 0x1801ab497: mov ecx, eax
    rcx = t206;

    // 0x1801ab499: sar r10, cl
    r10 = t207;

    // 0x1801ab49c: mov rbp, r10
    rbp = v17290;

    // 0x1801ab49f: mov ecx, edx
    rcx = t208;

    // 0x1801ab4a1: shr rbp, cl
    rbp = t209;

    // 0x1801ab4a4: add r12, rdx
    r12 = t210;

    // 0x1801ab4b1: imul rcx, r13
    rcx = t211;

    // 0x1801ab4bf: xor rdx, rcx
    rdx = t212;

    // 0x1801ab4c2: mov rcx, rdx
    rcx = v17325;

    // 0x1801ab4c5: sub rcx, rbp
    rcx = t213;

    // 0x1801ab4c8: add rbp, r10
    rbp = t214;

    // 0x1801ab4ce: cmovbe rbp, r12
    rbp = t215;

    // 0x1801ab4d5: cmova rbp, rdx
    rbp = t216;

    // 0x1801ab4d9: mov rdi, r8
    rdi = v16987;

    // 0x1801ab4dc: mov rdx, rbp
    rdx = v17368;

    // 0x1801ab4df: mov ecx, eax
    rcx = t217;

    // 0x1801ab4e1: shl rdx, cl
    rdx = t218;

    // 0x1801ab4ee: imul rax, r13
    rax = t219;

    // 0x1801ab501: xor rcx, r11
    rcx = t220;

    // 0x1801ab504: xor rcx, rax
    rcx = t221;

    // 0x1801ab511: imul rax, r13
    rax = t222;

    // 0x1801ab51c: sub r8, rax
    r8 = t223;

    // 0x1801ab51f: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee7f = t231;
    *(uint8_t*)0x7fff001fee7e = t232;
    *(uint8_t*)0x7fff001fee7d = t233;
    *(uint8_t*)0x7fff001fee7c = t234;
    *(uint8_t*)0x7fff001fee7b = t235;
    *(uint8_t*)0x7fff001fee7a = t236;
    *(uint8_t*)0x7fff001fee79 = t237;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001feebf = t245;
    *(uint8_t*)0x7fff001feebe = t246;
    *(uint8_t*)0x7fff001feebd = t247;
    *(uint8_t*)0x7fff001feebc = t248;
    *(uint8_t*)0x7fff001feebb = t249;
    *(uint8_t*)0x7fff001feeba = t250;
    *(uint8_t*)0x7fff001feeb9 = t251;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t252;
    *(uint8_t*)0x7fff001feec6 = t253;
    *(uint8_t*)0x7fff001feec5 = t254;
    *(uint8_t*)0x7fff001feec4 = t255;
    *(uint8_t*)0x7fff001feec3 = t256;
    *(uint8_t*)0x7fff001feec2 = t257;
    *(uint8_t*)0x7fff001feec1 = t258;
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
    *(uint8_t*)0x7fff001feee7 = t259;
    *(uint8_t*)0x7fff001feee6 = t260;
    *(uint8_t*)0x7fff001feee5 = t261;
    *(uint8_t*)0x7fff001feee4 = t262;
    *(uint8_t*)0x7fff001feee3 = t263;
    *(uint8_t*)0x7fff001feee2 = t264;
    *(uint8_t*)0x7fff001feee1 = t265;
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
    *(uint8_t*)0x7fff001feeff = t266;
    *(uint8_t*)0x7fff001feefe = t267;
    *(uint8_t*)0x7fff001feefd = t268;
    *(uint8_t*)0x7fff001feefc = t269;
    *(uint8_t*)0x7fff001feefb = t270;
    *(uint8_t*)0x7fff001feefa = t271;
    *(uint8_t*)0x7fff001feef9 = t272;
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
    *(uint8_t*)0x7fff001fef0f = t273;
    *(uint8_t*)0x7fff001fef0e = t274;
    *(uint8_t*)0x7fff001fef0d = t275;
    *(uint8_t*)0x7fff001fef0c = t276;
    *(uint8_t*)0x7fff001fef0b = t277;
    *(uint8_t*)0x7fff001fef0a = t278;
    *(uint8_t*)0x7fff001fef09 = t279;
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
    *(uint8_t*)0x7fff001fef37 = t280;
    *(uint8_t*)0x7fff001fef36 = t281;
    *(uint8_t*)0x7fff001fef35 = t282;
    *(uint8_t*)0x7fff001fef34 = t283;
    *(uint8_t*)0x7fff001fef33 = t284;
    *(uint8_t*)0x7fff001fef32 = t285;
    *(uint8_t*)0x7fff001fef31 = t286;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef7f = t294;
    *(uint8_t*)0x7fff001fef7e = t295;
    *(uint8_t*)0x7fff001fef7d = t296;
    *(uint8_t*)0x7fff001fef7c = t297;
    *(uint8_t*)0x7fff001fef7b = t298;
    *(uint8_t*)0x7fff001fef7a = t299;
    *(uint8_t*)0x7fff001fef79 = t300;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t301;
    *(uint8_t*)0x7fff001fefbe = t302;
    *(uint8_t*)0x7fff001fefbd = t303;
    *(uint8_t*)0x7fff001fefbc = t304;
    *(uint8_t*)0x7fff001fefbb = t305;
    *(uint8_t*)0x7fff001fefba = t306;
    *(uint8_t*)0x7fff001fefb9 = t307;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e6055: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f339ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f339ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180834016: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180834033: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t308;
    *(uint8_t*)0x7fff001fedd6 = t309;
    *(uint8_t*)0x7fff001fedd5 = t310;
    *(uint8_t*)0x7fff001fedd4 = t311;
    *(uint8_t*)0x7fff001fedd3 = t312;
    *(uint8_t*)0x7fff001fedd2 = t313;
    *(uint8_t*)0x7fff001fedd1 = t314;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180834048: cmp rcx, 0x28
    *(bytes<0>*)<sym> = t315;

    // 0x18083404c: adc r11d, 0
    *(bytes<0>*)<sym> = t316;

    // 0x180834069: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xeb93faf2601cb003;

    // 0x18083407c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xeb93faf2601cb004;

    // 0x18083409e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x1808340d7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t317;
    *(uint8_t*)0x7fff001fed16 = t318;
    *(uint8_t*)0x7fff001fed15 = t319;
    *(uint8_t*)0x7fff001fed14 = t320;
    *(uint8_t*)0x7fff001fed13 = t321;
    *(uint8_t*)0x7fff001fed12 = t322;
    *(uint8_t*)0x7fff001fed11 = t323;
    *(uint64_t*)0x7fff001fed10 = v2976;

    // 0x1808340ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb154dc9a7c950d3b;

    // 0x1808340f4: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x180834107: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb154dc9a7c950d3c;

    // 0x18083411a: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3050;

    // 0x180834126: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3063;

    // 0x180834132: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t324;
    *(uint8_t*)0x7fff001fed1e = t325;
    *(uint8_t*)0x7fff001fed1d = t326;
    *(uint8_t*)0x7fff001fed1c = t327;
    *(uint8_t*)0x7fff001fed1b = t328;
    *(uint8_t*)0x7fff001fed1a = t329;
    *(uint8_t*)0x7fff001fed19 = t330;
    *(uint64_t*)0x7fff001fed18 = v3076;

    // 0x180834141: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t331;
    *(uint8_t*)0x7fff001fed0e = t332;
    *(uint8_t*)0x7fff001fed0d = t333;
    *(uint8_t*)0x7fff001fed0c = t334;
    *(uint8_t*)0x7fff001fed0b = t335;
    *(uint8_t*)0x7fff001fed0a = t336;
    *(uint8_t*)0x7fff001fed09 = t337;
    *(uint64_t*)0x7fff001fed08 = v3089;

    // 0x180834150: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
    *(uint64_t*)0x7fff001fee20 = v3102;

    // 0x18083415c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3115;

    // 0x180834168: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t345;
    *(uint8_t*)0x7fff001fed06 = t346;
    *(uint8_t*)0x7fff001fed05 = t347;
    *(uint8_t*)0x7fff001fed04 = t348;
    *(uint8_t*)0x7fff001fed03 = t349;
    *(uint8_t*)0x7fff001fed02 = t350;
    *(uint8_t*)0x7fff001fed01 = t351;
    *(uint64_t*)0x7fff001fed00 = v3128;

    // 0x180834177: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t352;
    *(uint8_t*)0x7fff001fedce = t353;
    *(uint8_t*)0x7fff001fedcd = t354;
    *(uint8_t*)0x7fff001fedcc = t355;
    *(uint8_t*)0x7fff001fedcb = t356;
    *(uint8_t*)0x7fff001fedca = t357;
    *(uint8_t*)0x7fff001fedc9 = t358;
    *(uint64_t*)0x7fff001fedc8 = v3141;

    // 0x180834183: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3154;

    // 0x180834192: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3167;

    // 0x1808341a1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3180;

    // 0x1808341ad: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3193;

    // 0x1808341c1: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3208;

    // 0x1808341d0: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3221;

    // 0x1808341db: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3234;

    // 0x1808341ff: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x3649d10da13faf16;

    // 0x180834249: mov qword ptr [r11 + rbx], r14
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x180834280: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x180834293: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1808342ab: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808342ea: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3206;

    // 0x18083431c: mov qword ptr [rbx + r15], r11
    *(uint64_t*)0x7fff001fedb0 = v3632;

    // 0x1808343ab: mov qword ptr [r11 + rax], rbx
    *(uint64_t*)0x7fff001fedb0 = v3784;

    // 0x180834444: mov qword ptr [r11 + rax], rcx
    *(uint64_t*)0x7fff001fedb0 = v3952;

    // 0x180834471: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t359;
    *(uint8_t*)0x7fff001fed26 = t360;
    *(uint8_t*)0x7fff001fed25 = t361;
    *(uint8_t*)0x7fff001fed24 = t362;
    *(uint8_t*)0x7fff001fed23 = t363;
    *(uint8_t*)0x7fff001fed22 = t364;
    *(uint8_t*)0x7fff001fed21 = t365;
    *(uint64_t*)0x7fff001fed20 = v4034;

    // 0x180834511: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001fedb0 = v4200;

    // 0x180834536: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3856;

    // 0x180834581: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4332;

    // 0x18083463e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t366;
    *(uint8_t*)0x7fff001fee1e = t367;
    *(uint8_t*)0x7fff001fee1d = t368;
    *(uint8_t*)0x7fff001fee1c = t369;
    *(uint8_t*)0x7fff001fee1b = t370;
    *(uint8_t*)0x7fff001fee1a = t371;
    *(uint8_t*)0x7fff001fee19 = t372;
    *(uint64_t*)0x7fff001fee18 = v4572;

    // 0x180834651: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v3950;

    // 0x180834669: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4630;

    // 0x18083467b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4659;

    // 0x18083468f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4692;

    // 0x1808346ab: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4735;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    *(bytes<0>*)<sym> = t373;

    // 0x1808346b7: and esi, 0x1fffffff
    *(bytes<0>*)<sym> = t374;

    // 0x1808346c7: cmp esi, 0x10
    *(bytes<0>*)<sym> = t375;

    // 0x1808346ce: add ecx, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x1808346e5: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t377;

    // 0x180834701: movzx ecx, r8b
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x18083470c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t380;
    *(uint8_t*)0x7fff001fed3e = t381;
    *(uint8_t*)0x7fff001fed3d = t382;
    *(uint8_t*)0x7fff001fed3c = t383;
    *(uint8_t*)0x7fff001fed3b = t384;
    *(uint8_t*)0x7fff001fed3a = t385;
    *(uint8_t*)0x7fff001fed39 = t386;
    *(uint64_t*)0x7fff001fed38 = v4867;

    // 0x180834721: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3294;

    // 0x180834733: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4924;

    // 0x18083473d: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v4943;

    // 0x180834744: mov qword ptr [rdi + rdx], rax
    *(uint64_t*)0x7fff001fedb0 = v4649;

    // 0x180834838: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5246;

    // 0x180834892: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc067eba4660b3436;

    // 0x1808348a3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5366;

    // 0x1808348c9: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4690;

    // 0x180834950: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5571;

    // 0x18083496e: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v5611;

    // 0x180834992: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5654;

    // 0x1808349e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5753;

    // 0x1808349fe: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x180834a34: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v5852;

    // 0x180834aee: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5910;

    // 0x180834af5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6092;

    // 0x180834afd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6105;

    // 0x180834b11: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x21a767a6d76026b2;

    // 0x180834b56: mov dword ptr [r15 + rcx], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x8b51f822;

    // 0x180834b73: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x59130c9a833beefb;

    // 0x180834bc2: movups xmmword ptr [rcx + rdx], xmm1
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x180834bda: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xafe5f6aa9818edc6;

    // 0x180834c18: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v6407;

    // 0x180834d21: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6726;

    // 0x180834d72: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x125f3aaee52a3386;

    // 0x180834ded: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v6846;

    // 0x180834df8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6995;

    // 0x180834e00: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7014;

    // 0x180834e7d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t387;
    *(uint8_t*)0x7fff001fedce = t388;
    *(uint8_t*)0x7fff001fedcd = t389;
    *(uint8_t*)0x7fff001fedcc = t390;
    *(uint8_t*)0x7fff001fedcb = t391;
    *(uint8_t*)0x7fff001fedca = t392;
    *(uint8_t*)0x7fff001fedc9 = t393;
    *(uint64_t*)0x7fff001fedc8 = v7193;

    // 0x180835011: mov qword ptr [r15], r14
    *(uint64_t*)0x7fff001fee40 = v7645;

    // 0x180835014: mov qword ptr [r15 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t394;
    *(uint8_t*)0x7fff001fee7e = t395;
    *(uint8_t*)0x7fff001fee7d = t396;
    *(uint8_t*)0x7fff001fee7c = t397;
    *(uint8_t*)0x7fff001fee7b = t398;
    *(uint8_t*)0x7fff001fee7a = t399;
    *(uint8_t*)0x7fff001fee79 = t400;
    *(uint64_t*)0x7fff001fee78 = v7080;

    // 0x18083501c: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t401;
    *(uint8_t*)0x7fff001feebe = t402;
    *(uint8_t*)0x7fff001feebd = t403;
    *(uint8_t*)0x7fff001feebc = t404;
    *(uint8_t*)0x7fff001feebb = t405;
    *(uint8_t*)0x7fff001feeba = t406;
    *(uint8_t*)0x7fff001feeb9 = t407;
    *(uint64_t*)0x7fff001feeb8 = v7669;

    // 0x180835020: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t408;
    *(uint8_t*)0x7fff001feec6 = t409;
    *(uint8_t*)0x7fff001feec5 = t410;
    *(uint8_t*)0x7fff001feec4 = t411;
    *(uint8_t*)0x7fff001feec3 = t412;
    *(uint8_t*)0x7fff001feec2 = t413;
    *(uint8_t*)0x7fff001feec1 = t414;
    *(uint64_t*)0x7fff001feec0 = v7369;

    // 0x180835027: mov qword ptr [r15 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t415;
    *(uint8_t*)0x7fff001feefe = t416;
    *(uint8_t*)0x7fff001feefd = t417;
    *(uint8_t*)0x7fff001feefc = t418;
    *(uint8_t*)0x7fff001feefb = t419;
    *(uint8_t*)0x7fff001feefa = t420;
    *(uint8_t*)0x7fff001feef9 = t421;
    *(uint64_t*)0x7fff001feef8 = v7522;

    // 0x18083502e: mov qword ptr [r15 + 0xc8], r12
    *(uint64_t*)0x7fff001fef08 = v7514;

    // 0x180835035: mov qword ptr [r15 + 0x148], r9
    *(uint64_t*)0x7fff001fef88 = v7588;

    // 0x18083503c: mov qword ptr [r15 + 0x140], r11
    *(uint64_t*)0x7fff001fef80 = v7586;

    // 0x180835066: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7775;

    // 0x180835095: mov qword ptr [r15 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v7839;

    // 0x18083509c: mov qword ptr [r15 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v7831;

    // 0x180835110: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7969;

    // 0x180879581: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v8200;

    // 0x180879590: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x22;
    *(uint8_t*)0x7fff001fed06 = 0x3a;
    *(uint8_t*)0x7fff001fed05 = 0x34;
    *(uint8_t*)0x7fff001fed04 = 0xac;
    *(uint8_t*)0x7fff001fed03 = 0xd2;
    *(uint8_t*)0x7fff001fed02 = 0xe;
    *(uint8_t*)0x7fff001fed01 = 0x66;
    *(uint64_t*)0x7fff001fed00 = v8227;

    // 0x18087959c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t429;
    *(uint8_t*)0x7fff001fed46 = t430;
    *(uint8_t*)0x7fff001fed45 = t431;
    *(uint8_t*)0x7fff001fed44 = t432;
    *(uint8_t*)0x7fff001fed43 = t433;
    *(uint8_t*)0x7fff001fed42 = t434;
    *(uint8_t*)0x7fff001fed41 = t435;
    *(uint64_t*)0x7fff001fed40 = v8240;

    // 0x1808795a8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v8253;

    // 0x1808795e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6354cb8a226df2ed;

    // 0x1808795eb: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8298;

    // 0x1808795fe: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6354cb8a226df2ee;

    // 0x180879608: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8330;

    // 0x180879629: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x64;
    *(uint8_t*)0x7fff001fec96 = 0xbf;
    *(uint8_t*)0x7fff001fec95 = 0x71;
    *(uint8_t*)0x7fff001fec94 = 0x4f;
    *(uint8_t*)0x7fff001fec93 = 0x19;
    *(uint8_t*)0x7fff001fec92 = 0xdc;
    *(uint8_t*)0x7fff001fec91 = 0x4b;
    *(uint64_t*)0x7fff001fec90 = v8361;

    // 0x180879643: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t436;
    *(uint8_t*)0x7fff001fec9e = t437;
    *(uint8_t*)0x7fff001fec9d = t438;
    *(uint8_t*)0x7fff001fec9c = t439;
    *(uint8_t*)0x7fff001fec9b = t440;
    *(uint8_t*)0x7fff001fec9a = t441;
    *(uint8_t*)0x7fff001fec99 = t442;
    *(uint64_t*)0x7fff001fec98 = v8390;

    // 0x18087964e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t443;
    *(uint8_t*)0x7fff001fed56 = t444;
    *(uint8_t*)0x7fff001fed55 = t445;
    *(uint8_t*)0x7fff001fed54 = t446;
    *(uint8_t*)0x7fff001fed53 = t447;
    *(uint8_t*)0x7fff001fed52 = t448;
    *(uint8_t*)0x7fff001fed51 = t449;
    *(uint64_t*)0x7fff001fed50 = v8351;

    // 0x18087965e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t450;
    *(uint8_t*)0x7fff001fed3e = t451;
    *(uint8_t*)0x7fff001fed3d = t452;
    *(uint8_t*)0x7fff001fed3c = t453;
    *(uint8_t*)0x7fff001fed3b = t454;
    *(uint8_t*)0x7fff001fed3a = t455;
    *(uint8_t*)0x7fff001fed39 = t456;
    *(uint64_t*)0x7fff001fed38 = v8428;

    // 0x18087966d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t457;
    *(uint8_t*)0x7fff001fecb6 = t458;
    *(uint8_t*)0x7fff001fecb5 = t459;
    *(uint8_t*)0x7fff001fecb4 = t460;
    *(uint8_t*)0x7fff001fecb3 = t461;
    *(uint8_t*)0x7fff001fecb2 = t462;
    *(uint8_t*)0x7fff001fecb1 = t463;
    *(uint64_t*)0x7fff001fecb0 = v8441;

    // 0x18087967c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t464;
    *(uint8_t*)0x7fff001fecae = t465;
    *(uint8_t*)0x7fff001fecad = t466;
    *(uint8_t*)0x7fff001fecac = t467;
    *(uint8_t*)0x7fff001fecab = t468;
    *(uint8_t*)0x7fff001fecaa = t469;
    *(uint8_t*)0x7fff001feca9 = t470;
    *(uint64_t*)0x7fff001feca8 = v8454;

    // 0x18087968b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8467;

    // 0x180879697: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8480;

    // 0x1808796a3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v8493;

    // 0x1808796b2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t471;
    *(uint8_t*)0x7fff001fecbe = t472;
    *(uint8_t*)0x7fff001fecbd = t473;
    *(uint8_t*)0x7fff001fecbc = t474;
    *(uint8_t*)0x7fff001fecbb = t475;
    *(uint8_t*)0x7fff001fecba = t476;
    *(uint8_t*)0x7fff001fecb9 = t477;
    *(uint64_t*)0x7fff001fecb8 = v8506;

    // 0x1808796c1: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t478;
    *(uint8_t*)0x7fff001feca6 = t479;
    *(uint8_t*)0x7fff001feca5 = t480;
    *(uint8_t*)0x7fff001feca4 = t481;
    *(uint8_t*)0x7fff001feca3 = t482;
    *(uint8_t*)0x7fff001feca2 = t483;
    *(uint8_t*)0x7fff001feca1 = t484;
    *(uint64_t*)0x7fff001feca0 = v8519;

    // 0x1808796d0: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8532;

    // 0x1808796df: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8545;

    // 0x1808796ee: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v8558;

    // 0x1808796fd: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8571;

    // 0x18087970c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8584;

    // 0x18087971b: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8597;

    // 0x18087972a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8610;

    // 0x180879752: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8653;

    // 0x18087975c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8644;

    // 0x18087976f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1530f32f66193442;

    // 0x18087978f: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v8717;

    // 0x1808797a3: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8742;

    // 0x1808797ca: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v8813;

    // 0x1808797e9: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t485;
    *(uint8_t*)0x7fff001fed76 = t486;
    *(uint8_t*)0x7fff001fed75 = t487;
    *(uint8_t*)0x7fff001fed74 = t488;
    *(uint8_t*)0x7fff001fed73 = t489;
    *(uint8_t*)0x7fff001fed72 = t490;
    *(uint8_t*)0x7fff001fed71 = t491;
    *(uint64_t*)0x7fff001fed70 = v8847;

    // 0x1808797f4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8866;

    // 0x18087981a: mov dword ptr [rdi + rsi], eax
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x3;
    *(uint32_t*)0x7fff001ff030 = 0x3;

    // 0x180879847: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8955;

    // 0x18087984b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8704;

    // 0x180879862: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3;
    *(uint64_t*)0x7fff001fedb0 = v8994;

    // 0x1808798bf: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8706;

    // 0x1808798c8: mov r9d, r10d
    *(bytes<0>*)<sym> = t492;

    // 0x1808798cb: and r9d, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1808798ce: lea edx, [r10 + 0x30]
    *(bytes<0>*)<sym> = t494;

    // 0x1808798d2: and edx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1808798da: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t496;
    *(uint8_t*)0x7fff001fedd6 = t497;
    *(uint8_t*)0x7fff001fedd5 = t498;
    *(uint8_t*)0x7fff001fedd4 = t499;
    *(uint8_t*)0x7fff001fedd3 = t500;
    *(uint8_t*)0x7fff001fedd2 = t501;
    *(uint8_t*)0x7fff001fedd1 = t502;
    *(uint64_t*)0x7fff001fedd0 = v8266;

    // 0x1808798e2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t503;
    *(uint8_t*)0x7fff001fed8e = t504;
    *(uint8_t*)0x7fff001fed8d = t505;
    *(uint8_t*)0x7fff001fed8c = t506;
    *(uint8_t*)0x7fff001fed8b = t507;
    *(uint8_t*)0x7fff001fed8a = t508;
    *(uint8_t*)0x7fff001fed89 = t509;
    *(uint64_t*)0x7fff001fed88 = v9159;

    // 0x1808798e9: mov r10d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x1808798ec: and r10d, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x1808798ef: cmp edx, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x1808798f2: mov r9d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x1808798f5: adc r9d, 0
    *(bytes<0>*)<sym> = t513;

    // 0x180879903: and r15d, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x18087990d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t515;
    *(uint8_t*)0x7fff001fed86 = t516;
    *(uint8_t*)0x7fff001fed85 = t517;
    *(uint8_t*)0x7fff001fed84 = t518;
    *(uint8_t*)0x7fff001fed83 = t519;
    *(uint8_t*)0x7fff001fed82 = t520;
    *(uint8_t*)0x7fff001fed81 = t521;
    *(uint64_t*)0x7fff001fed80 = v9234;

    // 0x180879914: cmp r15d, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x180879917: adc r9d, 0
    *(bytes<0>*)<sym> = t523;

    // 0x18087991b: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x1;
    *(uint8_t*)0x7fff001ff03b = 0x80;
    *(uint8_t*)0x7fff001ff03a = 0x22;
    *(uint8_t*)0x7fff001ff039 = 0xa2;
    *(uint64_t*)0x7fff001ff038 = v9075;

    // 0x180879948: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9316;

    // 0x180879995: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9405;

    // 0x1808799a2: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808799ab: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808799b6: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v8190;

    // 0x1808799d9: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v9523;

    // 0x1808799e4: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808799fb: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879a09: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879aab: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879ab4: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x180879ac4: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v9706;

    // 0x180879ae1: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x180879af3: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v9840;

    // 0x180879b06: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879b0f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9975;

    // 0x180879b55: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879b60: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x180879b76: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9382;

    // 0x180879c10: cmp edx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879c29: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879c57: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v10146;

    // 0x180879c69: mov dword ptr [rax + rbx], ecx
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180879cd5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10511;

    // 0x180879d05: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10499;

    // 0x180879d12: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d1a: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d4f: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d58: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d6c: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879e19: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1647c153a04a248a;

    // 0x180879e1f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10998;

    // 0x180879e2a: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180879e3b: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v10842;

    // 0x180879e6c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xda;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0x93;
    *(uint8_t*)0x7fff001fed94 = 0xc4;
    *(uint64_t*)0x7fff001fed90 = v10979;

    // 0x180879e81: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x26b76549f5599aa9;

    // 0x180879e87: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11131;

    // 0x180879e94: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11144;

    // 0x180879ee0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x50cef60f8debb884;

    // 0x180879ee6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11247;

    // 0x180879ef5: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180879f54: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11286;

    // 0x180879fa5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11470;

    // 0x180879fbb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11493;

    // 0x180879ff2: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x18087a00a: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a022: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a066: mov qword ptr [rax + r11], rcx
    *(uint64_t*)0x7fff001fec50 = v11715;

    // 0x18087a092: lea ecx, [rax + 0x28]
    *(bytes<0>*)<sym> = t524;

    // 0x18087a098: and ecx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x18087a09c: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t526;

    // 0x18087a0a9: add edi, eax
    *(bytes<0>*)<sym> = t527;

    // 0x18087a0b7: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t528;

    // 0x18087a0c0: and edx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x18087a0c2: add edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t530;

    // 0x18087a151: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t531;
    *(uint8_t*)0x7fff001fed6e = t532;
    *(uint8_t*)0x7fff001fed6d = t533;
    *(uint8_t*)0x7fff001fed6c = t534;
    *(uint8_t*)0x7fff001fed6b = t535;
    *(uint8_t*)0x7fff001fed6a = t536;
    *(uint8_t*)0x7fff001fed69 = t537;
    *(uint64_t*)0x7fff001fed68 = v12040;

    // 0x18087a170: cmp r9d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a18c: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a1b0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12180;

    // 0x18087a1e2: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x18087a1fa: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a219: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12364;

    // 0x18087a313: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x80;
    *(uint8_t*)0x7fff001fed66 = 0x1;
    *(uint8_t*)0x7fff001fed65 = 0x48;
    *(uint8_t*)0x7fff001fed64 = 0xa8;
    *(uint8_t*)0x7fff001fed63 = 0x3f;
    *(uint8_t*)0x7fff001fed62 = 0x7f;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v12654;

    // 0x18087a36a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x68014515dab439cb;

    // 0x18087a37a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12772;

    // 0x18087a3a4: mov ecx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x18087a3d8: mov ecx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x18087a41c: mov ecx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x18087a44e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13008;

    // 0x18087a48a: mov ecx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x18087a4af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfdee724e54c554d5;

    // 0x18087a4d4: mov ecx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x18087a4e5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13187;

    // 0x18087a528: mov ecx, r14d
    *(bytes<0>*)<sym> = t538;

    // 0x18087a560: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13344;

    // 0x18087a5c1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13459;

    // 0x18087a647: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13622;

    // 0x18087a65f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4314811a98461e1c;

    // 0x18087a669: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18087a6b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3ba6d58fa8325eed;

    // 0x18087a6bd: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18087a701: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd83d836b069c3e08;

    // 0x18087a70e: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v13850;

    // 0x18087a720: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13872;

    // 0x18087a792: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x9;
    *(uint8_t*)0x7fff001fed86 = 0x3b;
    *(uint8_t*)0x7fff001fed85 = 0xb0;
    *(uint8_t*)0x7fff001fed84 = 0xed;
    *(uint8_t*)0x7fff001fed83 = 0x3f;
    *(uint8_t*)0x7fff001fed82 = 0xe1;
    *(uint8_t*)0x7fff001fed81 = 0x93;
    *(uint64_t*)0x7fff001fed80 = v14040;

    // 0x18087a806: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x73;
    *(uint8_t*)0x7fff001fee06 = 0x34;
    *(uint8_t*)0x7fff001fee05 = 0x7d;
    *(uint8_t*)0x7fff001fee04 = 0x71;
    *(uint8_t*)0x7fff001fee03 = 0xb7;
    *(uint8_t*)0x7fff001fee02 = 0x33;
    *(uint8_t*)0x7fff001fee01 = 0xa0;
    *(uint64_t*)0x7fff001fee00 = v14175;

    // 0x18087a853: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfeb9be5e;

    // 0x18087a87a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xff6c1fad;

    // 0x18087a884: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x93e053;

    // 0x18087a93e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xf;
    *(uint8_t*)0x7fff001feda6 = 0x6d;
    *(uint8_t*)0x7fff001feda5 = 0x83;
    *(uint8_t*)0x7fff001feda4 = 0x5f;
    *(uint8_t*)0x7fff001feda3 = 0xbe;
    *(uint8_t*)0x7fff001feda2 = 0x4e;
    *(uint8_t*)0x7fff001feda1 = 0xfd;
    *(uint64_t*)0x7fff001feda0 = v14569;

    // 0x18087a999: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x18087a9c0: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a9ca: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087aa1a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t539;
    *(uint8_t*)0x7fff001fed46 = t540;
    *(uint8_t*)0x7fff001fed45 = t541;
    *(uint8_t*)0x7fff001fed44 = t542;
    *(uint8_t*)0x7fff001fed43 = t543;
    *(uint8_t*)0x7fff001fed42 = t544;
    *(uint8_t*)0x7fff001fed41 = t545;
    *(uint64_t*)0x7fff001fed40 = v14887;

    // 0x18087aa9a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t546;
    *(uint8_t*)0x7fff001fed3e = t547;
    *(uint8_t*)0x7fff001fed3d = t548;
    *(uint8_t*)0x7fff001fed3c = t549;
    *(uint8_t*)0x7fff001fed3b = t550;
    *(uint8_t*)0x7fff001fed3a = t551;
    *(uint8_t*)0x7fff001fed39 = t552;
    *(uint64_t*)0x7fff001fed38 = v15066;

    // 0x18087ab28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t553;
    *(uint8_t*)0x7fff001fedde = t554;
    *(uint8_t*)0x7fff001feddd = t555;
    *(uint8_t*)0x7fff001feddc = t556;
    *(uint8_t*)0x7fff001feddb = t557;
    *(uint8_t*)0x7fff001fedda = t558;
    *(uint8_t*)0x7fff001fedd9 = t559;
    *(uint64_t*)0x7fff001fedd8 = v15260;

    // 0x18087abcd: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t560;
    *(uint8_t*)0x7fff001fedce = t561;
    *(uint8_t*)0x7fff001fedcd = t562;
    *(uint8_t*)0x7fff001fedcc = t563;
    *(uint8_t*)0x7fff001fedcb = t564;
    *(uint8_t*)0x7fff001fedca = t565;
    *(uint8_t*)0x7fff001fedc9 = t566;
    *(uint64_t*)0x7fff001fedc8 = v15470;

    // 0x18087ac40: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15602;

    // 0x18087ac87: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15673;

    // 0x18087ac91: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15697;

    // 0x18087acc6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v15738;

    // 0x18087ad27: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xa3d561;

    // 0x18087ad46: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v15866;

    // 0x18087ad66: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfeb31e14;

    // 0x18087ad6e: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x14ce1ec;

    // 0x18087add8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16076;

    // 0x18087addc: add qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16076;

    // 0x18087ae07: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x5d1453;

    // 0x18087ae29: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18087ae3a: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0x3b;
    *(uint8_t*)0x7fff001fee45 = 0xb0;
    *(uint8_t*)0x7fff001fee44 = 0xed;
    *(uint8_t*)0x7fff001fee43 = 0x3f;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v16246;

    // 0x18087ae44: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t567;
    *(uint8_t*)0x7fff001fee7e = t568;
    *(uint8_t*)0x7fff001fee7d = t569;
    *(uint8_t*)0x7fff001fee7c = t570;
    *(uint8_t*)0x7fff001fee7b = t571;
    *(uint8_t*)0x7fff001fee7a = t572;
    *(uint8_t*)0x7fff001fee79 = t573;
    *(uint64_t*)0x7fff001fee78 = v16259;

    // 0x18087ae4f: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t574;
    *(uint8_t*)0x7fff001feebe = t575;
    *(uint8_t*)0x7fff001feebd = t576;
    *(uint8_t*)0x7fff001feebc = t577;
    *(uint8_t*)0x7fff001feebb = t578;
    *(uint8_t*)0x7fff001feeba = t579;
    *(uint8_t*)0x7fff001feeb9 = t580;
    *(uint64_t*)0x7fff001feeb8 = v16272;

    // 0x18087ae57: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t581;
    *(uint8_t*)0x7fff001feec6 = t582;
    *(uint8_t*)0x7fff001feec5 = t583;
    *(uint8_t*)0x7fff001feec4 = t584;
    *(uint8_t*)0x7fff001feec3 = t585;
    *(uint8_t*)0x7fff001feec2 = t586;
    *(uint8_t*)0x7fff001feec1 = t587;
    *(uint64_t*)0x7fff001feec0 = v16285;

    // 0x18087ae5e: mov qword ptr [r14 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v15412;

    // 0x18087ae69: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t588;
    *(uint8_t*)0x7fff001fef7e = t589;
    *(uint8_t*)0x7fff001fef7d = t590;
    *(uint8_t*)0x7fff001fef7c = t591;
    *(uint8_t*)0x7fff001fef7b = t592;
    *(uint8_t*)0x7fff001fef7a = t593;
    *(uint8_t*)0x7fff001fef79 = t594;
    *(uint64_t*)0x7fff001fef78 = v16309;

    // 0x18087ae74: mov qword ptr [r14 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v16322;

    // 0x18087ae7f: mov qword ptr [r14 + 0x148], r8
    *(uint64_t*)0x7fff001fef88 = v16335;

    // 0x18087ae8b: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18087aef2: mov qword ptr [r14 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v16490;

    // 0x18087af82: mov qword ptr [r14 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v16632;

    // 0x18087af89: mov qword ptr [r14 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v16624;

    // 0x18087afdb: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16722;

    // 0x180391a7c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x180391a81;

    // 0x180391a89: call 0x1801ab418
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x180391a8e;

    // 0x1801ab418: push r15
    *(uint8_t*)0x7fff001feff7 = t595;
    *(uint8_t*)0x7fff001feff6 = t596;
    *(uint8_t*)0x7fff001feff5 = t597;
    *(uint8_t*)0x7fff001feff4 = t598;
    *(uint8_t*)0x7fff001feff3 = t599;
    *(uint8_t*)0x7fff001feff2 = t600;
    *(uint8_t*)0x7fff001feff1 = t601;
    *(uint64_t*)0x7fff001feff0 = v17003;

    // 0x1801ab41a: push r14
    *(uint8_t*)0x7fff001fefef = t602;
    *(uint8_t*)0x7fff001fefee = t603;
    *(uint8_t*)0x7fff001fefed = t604;
    *(uint8_t*)0x7fff001fefec = t605;
    *(uint8_t*)0x7fff001fefeb = t606;
    *(uint8_t*)0x7fff001fefea = t607;
    *(uint8_t*)0x7fff001fefe9 = t608;
    *(uint64_t*)0x7fff001fefe8 = v17007;

    // 0x1801ab41c: push r13
    *(uint8_t*)0x7fff001fefe7 = t609;
    *(uint8_t*)0x7fff001fefe6 = t610;
    *(uint8_t*)0x7fff001fefe5 = t611;
    *(uint8_t*)0x7fff001fefe4 = t612;
    *(uint8_t*)0x7fff001fefe3 = t613;
    *(uint8_t*)0x7fff001fefe2 = t614;
    *(uint8_t*)0x7fff001fefe1 = t615;
    *(uint64_t*)0x7fff001fefe0 = v17027;

    // 0x1801ab41e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v17017;

    // 0x1801ab420: push rsi
    *(uint8_t*)0x7fff001fefd7 = t616;
    *(uint8_t*)0x7fff001fefd6 = t617;
    *(uint8_t*)0x7fff001fefd5 = t618;
    *(uint8_t*)0x7fff001fefd4 = t619;
    *(uint8_t*)0x7fff001fefd3 = t620;
    *(uint8_t*)0x7fff001fefd2 = t621;
    *(uint8_t*)0x7fff001fefd1 = t622;
    *(uint64_t*)0x7fff001fefd0 = v17023;

    // 0x1801ab421: push rdi
    *(uint8_t*)0x7fff001fefcf = t623;
    *(uint8_t*)0x7fff001fefce = t624;
    *(uint8_t*)0x7fff001fefcd = t625;
    *(uint8_t*)0x7fff001fefcc = t626;
    *(uint8_t*)0x7fff001fefcb = t627;
    *(uint8_t*)0x7fff001fefca = t628;
    *(uint8_t*)0x7fff001fefc9 = t629;
    *(uint64_t*)0x7fff001fefc8 = v16981;

    // 0x1801ab422: push rbp
    *(uint8_t*)0x7fff001fefc7 = t630;
    *(uint8_t*)0x7fff001fefc6 = t631;
    *(uint8_t*)0x7fff001fefc5 = t632;
    *(uint8_t*)0x7fff001fefc4 = t633;
    *(uint8_t*)0x7fff001fefc3 = t634;
    *(uint8_t*)0x7fff001fefc2 = t635;
    *(uint8_t*)0x7fff001fefc1 = t636;
    *(uint64_t*)0x7fff001fefc0 = v17037;

    // 0x1801ab423: push rbx
    *(uint8_t*)0x7fff001fefbf = t637;
    *(uint8_t*)0x7fff001fefbe = t638;
    *(uint8_t*)0x7fff001fefbd = t639;
    *(uint8_t*)0x7fff001fefbc = t640;
    *(uint8_t*)0x7fff001fefbb = t641;
    *(uint8_t*)0x7fff001fefba = t642;
    *(uint8_t*)0x7fff001fefb9 = t643;
    *(uint64_t*)0x7fff001fefb8 = v17015;

    // 0x1801ab467: imul eax, r13d, -0x37
    *(bytes<0>*)<sym> = t644;

    // 0x1801ab46d: mov ecx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1801ab497: mov ecx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1801ab49f: mov ecx, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1801ab4cb: cmp rbp, r12
    *(bytes<0>*)<sym> = t647;

    // 0x1801ab4d2: cmp r10, rcx
    *(bytes<0>*)<sym> = t648;

    // 0x1801ab4df: mov ecx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1801ab4fc: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v17165;

    // 0x1801ab51f: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x1a;
    *(uint8_t*)0x7fff001fef89 = 0xb5;
    *(uint64_t*)0x7fff001fef88 = 0x1801ab522;

    // 0x558fb31bcbbf605a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x558fb31bcbbf605c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x558fb31bcbbf605e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x558fb31bcbbf6060: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x558fb31bcbbf6062: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x558fb31bcbbf6064: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x558fb31bcbbf6066: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x558fb31bcbbf6068: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x558fb31bcbbf606a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x558fb31bcbbf606c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x558fb31bcbbf606e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x558fb31bcbbf6070: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x558fb31bcbbf6072: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x558fb31bcbbf6074: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x558fb31bcbbf6076: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x558fb31bcbbf6078: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x558fb31bcbbf607a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x558fb31bcbbf607c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x558fb31bcbbf607e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x558fb31bcbbf6080: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x558fb31bcbbf6082: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x558fb31bcbbf6084: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x558fb31bcbbf6086: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x558fb31bcbbf6088: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x558fb31bcbbf608a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x558fb31bcbbf608c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x558fb31bcbbf608e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x558fb31bcbbf6090: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x558fb31bcbbf6092: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x558fb31bcbbf6094: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x558fb31bcbbf6096: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x558fb31bcbbf6098: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x558fb31bcbbf609a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x558fb31bcbbf609c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x558fb31bcbbf609e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x558fb31bcbbf60a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x558fb31bcbbf60a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x558fb31bcbbf60a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x558fb31bcbbf60a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x558fb31bcbbf60a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x558fb31bcbbf60aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;
```
