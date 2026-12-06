# Devirtualized pseudocode — chain driver_1404816cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404816cb` |
| seed | `0xfa79c1fe10916bcc` |
| insns_emulated | `4000` |
| expected_insns | `1920` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9d09099088b427b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1984 |
| raw mem_writes | 6148 |
| stmts after lifting | 4834 |
| constant-only writes before fold | 3236 |
| constant-only writes after fold  | 3236 |
| byte-stores coalesced | 301 |
| stmts killed by DCE | 2375 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.37 |

## Final register state (meta.final_regs)

```
   rax = 0xf2673ac81d58c0b2
   rcx = 0x90943fabb9d5fe43
   rdx = 0x0
   r12 = 0x7fff001fefb4
   r13 = 0x2000000
   rsp = 0x7fff001feee8
   rip = 0x9d09099088b427b4
```

## CSE common sub-expressions

```
    t1 = (v2891 - v2831)
    t2 = (v2895 - v2837)
    t3 = (v2911 + v2903)
    t4 = (v2925 * v2049)
    t5 = (v2837 + v2831)
    t6 = (v2972 * v2048)
    t7 = (v2997 * v2050)
    t8 = (v3118 - v2893)
    t9 = (v3141 + v3120)
   t10 = (v3156 + v3148)
   t11 = (v3448 - v2831)
   t12 = (v3603 - v3585)
   t13 = (v3630 + v3622)
   t14 = (v3640 + v3585)
   t15 = (v3650 + v3642)
   t16 = (v4217 - v4208)
   t17 = (v4227 + v4219)
   t18 = (v4208 + v3120)
   t19 = (v4620 + v4544)
   t20 = (v4652 - v4645)
   t21 = (v4662 + v4654)
   t22 = (v4645 + v3120)
   t23 = (v5132 + v5124)
   t24 = (v7411 - v7404)
   t25 = (v7421 + v7413)
   t26 = (v7404 + v3120)
   t27 = (v7488 + v7480)
   t28 = (v9048 ^ v9044)
   t29 = (v9050 * v9044)
   t30 = (v9061 >> 0x3c)
   t31 = (v9070 >> 0xc)
   t32 = zext<?>(v9081)
   t33 = (v9074 >> (zext<64>(extract<7:0>(v9063)) & 0x3f))
   t34 = (v9084 ^ v9057)
   t35 = (v9091 * v9044)
   t36 = (v9104 ^ v9102)
   t37 = (v9106 * v9102)
   t38 = (v9117 >> 0x3c)
   t39 = (v9126 >> 0xc)
   t40 = zext<?>(v9137)
   t41 = (v9130 >> (zext<64>(extract<7:0>(v9119)) & 0x3f))
   t42 = (v9140 ^ v9113)
   t43 = (v9147 * v9102)
   t44 = (v9098 ^ v9154)
   t45 = concat(0x0, ((v9204 == 1) ? 0x1 : 0x0))
   t46 = (v9210 ^ v9208)
   t47 = (v9212 * v9208)
   t48 = (v9223 >> 0x3c)
   t49 = (v9232 >> 0xc)
   t50 = zext<?>(v9243)
   t51 = (v9236 >> (zext<64>(extract<7:0>(v9225)) & 0x3f))
   t52 = (v9246 ^ v9219)
   t53 = (v9260 * v9208)
   t54 = (v9267 ^ v9154)
   t55 = concat(0x0, ((v9293 == 1) ? 0x1 : 0x0))
   t56 = (v9299 ^ v9297)
   t57 = (v9303 * v9297)
   t58 = (v9314 >> 0x3c)
   t59 = (v9323 >> 0xc)
   t60 = zext<?>(v9334)
   t61 = (v9327 >> (zext<64>(extract<7:0>(v9316)) & 0x3f))
   t62 = (v9337 ^ v9310)
   t63 = (v9344 * v9297)
   t64 = (v9351 ^ v9154)
   t65 = concat(0x0, ((v9370 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v9376)
   t67 = (v9395 ^ v9393)
   t68 = (v9397 * v9393)
   t69 = (v9408 >> 0x3c)
   t70 = (v9417 >> 0xc)
   t71 = zext<?>(v9428)
   t72 = (v9421 >> (zext<64>(extract<7:0>(v9410)) & 0x3f))
   t73 = (v9431 ^ v9404)
   t74 = (v9438 * v9393)
   t75 = (v9445 ^ v9154)
   t76 = (v9545 + v9537)
   t77 = (v9688 - v9661)
   t78 = (v9698 + v9678)
   t79 = (v9754 + v9678)
   t80 = (v9936 + v2831)
   t81 = (v9943 - v9953)
   t82 = (v9968 + v9960)
   t83 = (v9986 & 0xffffffffffffff00)
   t84 = (v9995 | v9988)
   t85 = (v9997 * v10004)
   t86 = (v10006 + v10022)
   t87 = (v9988 + v7048)
   t88 = (v10058 * v10004)
   t89 = (v10066 - v10076)
   t90 = (v10084 + v10018)
   t91 = (v10022 + v9984)
   t92 = (v10648 - v10678)
   t93 = -(v10678)
   t94 = (v10800 * v10678)
   t95 = (v10806 * v10678)
   t96 = (v11579 - v11581)
   t97 = (v11581 * v11666)
   t98 = -(v11674)
   t99 = (v11886 ^ v3079)
  t100 = (v11918 - v11894)
  t101 = -(v11959)
  t102 = (v12083 - v11959)
  t103 = (v12374 + v9449)
  t104 = zext<?>(v13567)
  t105 = zext<?>(v13720)
  t106 = zext<?>(v13949)
  t107 = zext<?>(v13988)
  t108 = zext<?>(v14065)
  t109 = zext<?>(v14180)
  t110 = zext<?>(v14219)
  t111 = zext<?>(v14258)
  t112 = (v14568 ^ v14416)
  t113 = (v14634 ^ v14416)
  t114 = (v14673 ^ v14416)
  t115 = (v14897 * v14895)
  t116 = (v14903 >> 0x20)
  t117 = (v14912 >> 0x3c)
  t118 = (v14905 >> (zext<64>(extract<7:0>(v14914)) & 0x3f))
  t119 = (v14921 ^ v14899)
  t120 = (v14928 * v14895)
  t121 = (v14935 ^ v14893)
  t122 = (v14946 * v14939)
  t123 = (v14952 ^ v14893)
  t124 = (v14954 ^ v14948)
  t125 = (v14968 * v14939)
  t126 = (v14974 ^ v14970)
  t127 = (v14983 * v14939)
  t128 = (v14989 - v14985)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v2805)
  t214 = extract<55:48>(v2805)
  t215 = extract<47:40>(v2805)
  t216 = extract<39:32>(v2805)
  t217 = extract<31:24>(v2805)
  t218 = extract<23:16>(v2805)
  t219 = extract<15:8>(v2805)
  t220 = extract<63:56>(v2938)
  t221 = extract<55:48>(v2938)
  t222 = extract<47:40>(v2938)
  t223 = extract<39:32>(v2938)
  t224 = extract<31:24>(v2938)
  t225 = extract<23:16>(v2938)
  t226 = extract<15:8>(v2938)
  t227 = extract<63:56>(v2831)
  t228 = extract<55:48>(v2831)
  t229 = extract<47:40>(v2831)
  t230 = extract<39:32>(v2831)
  t231 = extract<31:24>(v2831)
  t232 = extract<23:16>(v2831)
  t233 = extract<15:8>(v2831)
  t234 = extract<63:56>(v2974)
  t235 = extract<55:48>(v2974)
  t236 = extract<47:40>(v2974)
  t237 = extract<39:32>(v2974)
  t238 = extract<31:24>(v2974)
  t239 = extract<23:16>(v2974)
  t240 = extract<15:8>(v2974)
  t241 = extract<63:56>(v2999)
  t242 = extract<55:48>(v2999)
  t243 = extract<47:40>(v2999)
  t244 = extract<39:32>(v2999)
  t245 = extract<31:24>(v2999)
  t246 = extract<23:16>(v2999)
  t247 = extract<15:8>(v2999)
  t248 = extract<63:56>(v3027)
  t249 = extract<55:48>(v3027)
  t250 = extract<47:40>(v3027)
  t251 = extract<39:32>(v3027)
  t252 = extract<31:24>(v3027)
  t253 = extract<23:16>(v3027)
  t254 = extract<15:8>(v3027)
  t255 = extract<63:56>(v3079)
  t256 = extract<55:48>(v3079)
  t257 = extract<47:40>(v3079)
  t258 = extract<39:32>(v3079)
  t259 = extract<31:24>(v3079)
  t260 = extract<23:16>(v3079)
  t261 = extract<15:8>(v3079)
  t262 = extract<63:56>(v3092)
  t263 = extract<55:48>(v3092)
  t264 = extract<47:40>(v3092)
  t265 = extract<39:32>(v3092)
  t266 = extract<31:24>(v3092)
  t267 = extract<23:16>(v3092)
  t268 = extract<15:8>(v3092)
  t269 = extract<63:56>(v3120)
  t270 = extract<55:48>(v3120)
  t271 = extract<47:40>(v3120)
  t272 = extract<39:32>(v3120)
  t273 = extract<31:24>(v3120)
  t274 = extract<23:16>(v3120)
  t275 = extract<15:8>(v3120)
  t276 = extract<63:56>(v3603)
  t277 = extract<55:48>(v3603)
  t278 = extract<47:40>(v3603)
  t279 = extract<39:32>(v3603)
  t280 = extract<31:24>(v3603)
  t281 = extract<23:16>(v3603)
  t282 = extract<15:8>(v3603)
  t283 = extract<63:56>(v4229)
  t284 = extract<55:48>(v4229)
  t285 = extract<47:40>(v4229)
  t286 = extract<39:32>(v4229)
  t287 = extract<31:24>(v4229)
  t288 = extract<23:16>(v4229)
  t289 = extract<15:8>(v4229)
  t290 = extract<63:56>(v4622)
  t291 = extract<55:48>(v4622)
  t292 = extract<47:40>(v4622)
  t293 = extract<39:32>(v4622)
  t294 = extract<31:24>(v4622)
  t295 = extract<23:16>(v4622)
  t296 = extract<15:8>(v4622)
  t297 = extract<31:0>(v9063)
  t298 = extract<31:0>(v9119)
  t299 = (v9182 - v9189)
  t300 = extract<31:0>(v9225)
  t301 = (v9271 - v9278)
  t302 = extract<31:0>(v9316)
  t303 = (v9355 - v9362)
  t304 = (extract<31:0>(v9374) & extract<31:0>(v9295))
  t305 = extract<31:0>(v9410)
  t306 = extract<63:56>(v9449)
  t307 = extract<55:48>(v9449)
  t308 = extract<47:40>(v9449)
  t309 = extract<39:32>(v9449)
  t310 = extract<31:24>(v9449)
  t311 = extract<23:16>(v9449)
  t312 = extract<15:8>(v9449)
  t313 = extract<63:56>(v10565)
  t314 = extract<55:48>(v10565)
  t315 = extract<47:40>(v10565)
  t316 = extract<39:32>(v10565)
  t317 = extract<31:24>(v10565)
  t318 = extract<23:16>(v10565)
  t319 = extract<15:8>(v10565)
  t320 = extract<63:56>(v10918)
  t321 = extract<55:48>(v10918)
  t322 = extract<47:40>(v10918)
  t323 = extract<39:32>(v10918)
  t324 = extract<31:24>(v10918)
  t325 = extract<23:16>(v10918)
  t326 = extract<15:8>(v10918)
  t327 = extract<63:56>(v11854)
  t328 = extract<55:48>(v11854)
  t329 = extract<47:40>(v11854)
  t330 = extract<39:32>(v11854)
  t331 = extract<31:24>(v11854)
  t332 = extract<23:16>(v11854)
  t333 = extract<15:8>(v11854)
  t334 = extract<63:56>(v12151)
  t335 = extract<55:48>(v12151)
  t336 = extract<47:40>(v12151)
  t337 = extract<39:32>(v12151)
  t338 = extract<31:24>(v12151)
  t339 = extract<23:16>(v12151)
  t340 = extract<15:8>(v12151)
  t341 = extract<63:56>(v12382)
  t342 = extract<55:48>(v12382)
  t343 = extract<47:40>(v12382)
  t344 = extract<39:32>(v12382)
  t345 = extract<31:24>(v12382)
  t346 = extract<23:16>(v12382)
  t347 = extract<15:8>(v12382)
  t348 = extract<63:56>(v12647)
  t349 = extract<55:48>(v12647)
  t350 = extract<47:40>(v12647)
  t351 = extract<39:32>(v12647)
  t352 = extract<31:24>(v12647)
  t353 = extract<23:16>(v12647)
  t354 = extract<15:8>(v12647)
  t355 = extract<63:56>(v12655)
  t356 = extract<55:48>(v12655)
  t357 = extract<47:40>(v12655)
  t358 = extract<39:32>(v12655)
  t359 = extract<31:24>(v12655)
  t360 = extract<23:16>(v12655)
  t361 = extract<15:8>(v12655)
  t362 = extract<63:56>(v12685)
  t363 = extract<55:48>(v12685)
  t364 = extract<47:40>(v12685)
  t365 = extract<39:32>(v12685)
  t366 = extract<31:24>(v12685)
  t367 = extract<23:16>(v12685)
  t368 = extract<15:8>(v12685)
  t369 = extract<63:56>(v12665)
  t370 = extract<55:48>(v12665)
  t371 = extract<47:40>(v12665)
  t372 = extract<39:32>(v12665)
  t373 = extract<31:24>(v12665)
  t374 = extract<23:16>(v12665)
  t375 = extract<15:8>(v12665)
  t376 = extract<63:56>(v12669)
  t377 = extract<55:48>(v12669)
  t378 = extract<47:40>(v12669)
  t379 = extract<39:32>(v12669)
  t380 = extract<31:24>(v12669)
  t381 = extract<23:16>(v12669)
  t382 = extract<15:8>(v12669)
  t383 = extract<63:56>(v12671)
  t384 = extract<55:48>(v12671)
  t385 = extract<47:40>(v12671)
  t386 = extract<39:32>(v12671)
  t387 = extract<31:24>(v12671)
  t388 = extract<23:16>(v12671)
  t389 = extract<15:8>(v12671)
  t390 = extract<63:56>(v12677)
  t391 = extract<55:48>(v12677)
  t392 = extract<47:40>(v12677)
  t393 = extract<39:32>(v12677)
  t394 = extract<31:24>(v12677)
  t395 = extract<23:16>(v12677)
  t396 = extract<15:8>(v12677)
  t397 = extract<63:56>(v13057)
  t398 = extract<55:48>(v13057)
  t399 = extract<47:40>(v13057)
  t400 = extract<39:32>(v13057)
  t401 = extract<31:24>(v13057)
  t402 = extract<23:16>(v13057)
  t403 = extract<15:8>(v13057)
  t404 = extract<63:56>(v12687)
  t405 = extract<55:48>(v12687)
  t406 = extract<47:40>(v12687)
  t407 = extract<39:32>(v12687)
  t408 = extract<31:24>(v12687)
  t409 = extract<23:16>(v12687)
  t410 = extract<15:8>(v12687)
  t411 = extract<63:56>(v12691)
  t412 = extract<55:48>(v12691)
  t413 = extract<47:40>(v12691)
  t414 = extract<39:32>(v12691)
  t415 = extract<31:24>(v12691)
  t416 = extract<23:16>(v12691)
  t417 = extract<15:8>(v12691)
  t418 = concat(v12819, v12820, v12821, v12822, v12823, v12824, v12825, v12826, v12808, v12809, v12810, v12811, v12812, v12813, v12814, v12815)
  t419 = concat(v12925, v12926, v12927, v12928, v12929, v12930, v12931, v12932, v12887, v12888, v12889, v12890, v12891, v12892, v12893, v12894)
  t420 = concat(v13115, v13116, v13117, v13118, v13119, v13120, v13121, v13122, v13104, v13105, v13106, v13107, v13108, v13109, v13110, v13111)
  t421 = concat(v13137, v13138, v13139, v13140, v13141, v13142, v13143, v13144, v13126, v13127, v13128, v13129, v13130, v13131, v13132, v13133)
  t422 = concat(v13178, v13179, v13180, v13181, v13182, v13183, v13184, v13185, v13159, v13160, v13161, v13162, v13163, v13164, v13165, v13166)
  t423 = concat(v13238, v13239, v13240, v13241, v13242, v13243, v13244, v13245, v13219, v13220, v13221, v13222, v13223, v13224, v13225, v13226)
  t424 = concat(v13268, v13269, v13270, v13271, v13272, v13273, v13274, v13275, v13249, v13250, v13251, v13252, v13253, v13254, v13255, v13256)
  t425 = concat(v13279, v13280, v13281, v13282, v13283, v13284, v13285, v13286, v13260, v13261, v13262, v13263, v13264, v13265, v13266, v13267)
  t426 = extract<63:56>(v14410)
  t427 = extract<55:48>(v14410)
  t428 = extract<47:40>(v14410)
  t429 = extract<39:32>(v14410)
  t430 = extract<31:24>(v14410)
  t431 = extract<23:16>(v14410)
  t432 = extract<15:8>(v14410)
  t433 = extract<63:56>(v14408)
  t434 = extract<55:48>(v14408)
  t435 = extract<47:40>(v14408)
  t436 = extract<39:32>(v14408)
  t437 = extract<31:24>(v14408)
  t438 = extract<23:16>(v14408)
  t439 = extract<15:8>(v14408)
  t440 = extract<63:56>(v14398)
  t441 = extract<55:48>(v14398)
  t442 = extract<47:40>(v14398)
  t443 = extract<39:32>(v14398)
  t444 = extract<31:24>(v14398)
  t445 = extract<23:16>(v14398)
  t446 = extract<15:8>(v14398)
  t447 = extract<63:56>(v14406)
  t448 = extract<55:48>(v14406)
  t449 = extract<47:40>(v14406)
  t450 = extract<39:32>(v14406)
  t451 = extract<31:24>(v14406)
  t452 = extract<23:16>(v14406)
  t453 = extract<15:8>(v14406)
  t454 = extract<63:56>(v14400)
  t455 = extract<55:48>(v14400)
  t456 = extract<47:40>(v14400)
  t457 = extract<39:32>(v14400)
  t458 = extract<31:24>(v14400)
  t459 = extract<23:16>(v14400)
  t460 = extract<15:8>(v14400)
  t461 = extract<63:56>(v14414)
  t462 = extract<55:48>(v14414)
  t463 = extract<47:40>(v14414)
  t464 = extract<39:32>(v14414)
  t465 = extract<31:24>(v14414)
  t466 = extract<23:16>(v14414)
  t467 = extract<15:8>(v14414)
  t468 = extract<63:56>(v14412)
  t469 = extract<55:48>(v14412)
  t470 = extract<47:40>(v14412)
  t471 = extract<39:32>(v14412)
  t472 = extract<31:24>(v14412)
  t473 = extract<23:16>(v14412)
  t474 = extract<15:8>(v14412)
  t475 = extract<63:56>(v14570)
  t476 = extract<55:48>(v14570)
  t477 = extract<47:40>(v14570)
  t478 = extract<39:32>(v14570)
  t479 = extract<31:24>(v14570)
  t480 = extract<23:16>(v14570)
  t481 = extract<15:8>(v14570)
  t482 = extract<63:56>(v14636)
  t483 = extract<55:48>(v14636)
  t484 = extract<47:40>(v14636)
  t485 = extract<39:32>(v14636)
  t486 = extract<31:24>(v14636)
  t487 = extract<23:16>(v14636)
  t488 = extract<15:8>(v14636)
  t489 = extract<63:56>(v14675)
  t490 = extract<55:48>(v14675)
  t491 = extract<47:40>(v14675)
  t492 = extract<39:32>(v14675)
  t493 = extract<31:24>(v14675)
  t494 = extract<23:16>(v14675)
  t495 = extract<15:8>(v14675)
  t496 = extract<63:56>(v14709)
  t497 = extract<55:48>(v14709)
  t498 = extract<47:40>(v14709)
  t499 = extract<39:32>(v14709)
  t500 = extract<31:24>(v14709)
  t501 = extract<23:16>(v14709)
  t502 = extract<15:8>(v14709)
  t503 = extract<63:56>(v14821)
  t504 = extract<55:48>(v14821)
  t505 = extract<47:40>(v14821)
  t506 = extract<39:32>(v14821)
  t507 = extract<31:24>(v14821)
  t508 = extract<23:16>(v14821)
  t509 = extract<15:8>(v14821)
  t510 = extract<63:56>(v14819)
  t511 = extract<55:48>(v14819)
  t512 = extract<47:40>(v14819)
  t513 = extract<39:32>(v14819)
  t514 = extract<31:24>(v14819)
  t515 = extract<23:16>(v14819)
  t516 = extract<15:8>(v14819)
  t517 = extract<7:0>(v14985)
  t518 = (0x2 * extract<7:0>(v14985))
  t519 = (0x3 * extract<7:0>(v14985))
  t520 = (0x4 * extract<7:0>(v14985))
  t521 = (0x5 * extract<7:0>(v14985))
  t522 = (0x6 * extract<7:0>(v14985))
  t523 = (0x7 * extract<7:0>(v14985))
  t524 = (0x8 * extract<7:0>(v14985))
  t525 = (0x9 * extract<7:0>(v14985))
  t526 = (0xa * extract<7:0>(v14985))
  t527 = (0xb * extract<7:0>(v14985))
  t528 = (0xc * extract<7:0>(v14985))
  t529 = (0xd * extract<7:0>(v14985))
  t530 = (0xe * extract<7:0>(v14985))
  t531 = (0xf * extract<7:0>(v14985))
  t532 = (0x10 * extract<7:0>(v14985))
  t533 = (0x11 * extract<7:0>(v14985))
  t534 = (0x12 * extract<7:0>(v14985))
  t535 = (0x13 * extract<7:0>(v14985))
  t536 = (0x14 * extract<7:0>(v14985))
  t537 = (0x15 * extract<7:0>(v14985))
  t538 = (0x16 * extract<7:0>(v14985))
  t539 = (0x17 * extract<7:0>(v14985))
  t540 = (0x18 * extract<7:0>(v14985))
  t541 = (0x19 * extract<7:0>(v14985))
  t542 = (0x1a * extract<7:0>(v14985))
  t543 = (0x1b * extract<7:0>(v14985))
  t544 = (0x1c * extract<7:0>(v14985))
  t545 = (0x1d * extract<7:0>(v14985))
  t546 = (0x1e * extract<7:0>(v14985))
  t547 = (0x1f * extract<7:0>(v14985))
  t548 = (0x20 * extract<7:0>(v14985))
  t549 = (0x21 * extract<7:0>(v14985))
  t550 = (0x22 * extract<7:0>(v14985))
  t551 = (0x23 * extract<7:0>(v14985))
  t552 = (0x24 * extract<7:0>(v14985))
  t553 = (0x25 * extract<7:0>(v14985))
  t554 = (0x26 * extract<7:0>(v14985))
  t555 = (0x27 * extract<7:0>(v14985))
  t556 = (0x28 * extract<7:0>(v14985))
  t557 = (0x29 * extract<7:0>(v14985))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141184876: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e45b80: mov rbp, rsp
    rbp = v2770;

    // 0x140e45b8a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e45b95: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140e45ba4: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140e45bb3: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140e45bbb: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140e45c01: mov rcx, rdx
    rcx = v2889;

    // 0x140e45c04: mov rsi, rdx
    rsi = v2889;

    // 0x140e45c07: sub rcx, rdi
    rcx = t1;

    // 0x140e45c0a: sub rcx, rax
    rcx = t2;

    // 0x140e45c17: add rdx, rcx
    rdx = t3;

    // 0x140e45c2f: imul rcx, qword ptr [r12 + 0x170]
    rcx = t4;

    // 0x140e45c3f: add rax, rdi
    rax = t5;

    // 0x140e45c53: imul rcx, qword ptr [r12 + 8]
    rcx = t6;

    // 0x140e45c60: add rax, rdx
    rax = v2953;

    // 0x140e45c6d: imul rcx, qword ptr [r12 + 0x30]
    rcx = t7;

    // 0x140e45c7a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e45c89: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140e45c98: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140e45cc5: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140e45cd4: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140e45cf1: mov rcx, rdi
    rcx = v2831;

    // 0x140e45cf4: sub rcx, rsi
    rcx = t8;

    // 0x140e45d08: add rax, rcx
    rax = t9;

    // 0x140e45d15: add rcx, rax
    rcx = t10;

    // 0x140e45d20: mov r10, rsi
    r10 = v2893;

    // 0x140e45d2d: mov rdi, r11
    rdi = v3170;

    // 0x140e45d30: xor rdi, rdx
    rdi = v3174;

    // 0x140e45d37: mov rsi, rdi
    rsi = v3185;

    // 0x140e45d4b: mov rax, rdi
    rax = v3185;

    // 0x140e45d55: shr rax, cl
    rax = v3230;

    // 0x140e45d69: mov rdi, r11
    rdi = v3170;

    // 0x140e45d6c: xor rdi, rdx
    rdi = v3257;

    // 0x140e45d73: mov rsi, rdi
    rsi = v3268;

    // 0x140e45d7a: mov r8, rdi
    r8 = v3268;

    // 0x140e45d91: mov r9, r8
    r9 = v3308;

    // 0x140e45da1: mov r8, rcx
    r8 = v3323;

    // 0x140e45db5: mov rdx, r11
    rdx = v3170;

    // 0x140e45db8: xor rdx, rax
    rdx = v3343;

    // 0x140e45dbf: mov rsi, rdx
    rsi = v3354;

    // 0x140e45dc6: mov rdi, rdx
    rdi = v3354;

    // 0x140e45ddd: mov r14, r9
    r14 = v3319;

    // 0x140e45dfb: mov rdx, r11
    rdx = v3170;

    // 0x140e45e08: mov rax, r12
    rax = v3448;

    // 0x140e45e0b: sub rax, r11
    rax = v3450;

    // 0x140e45e21: mov r9, r11
    r9 = v3170;

    // 0x140e45e24: xor r9, r8
    r9 = v3476;

    // 0x140e45e2b: mov rsi, r9
    rsi = v3487;

    // 0x140e45e32: mov r10, r9
    r10 = v3487;

    // 0x140e45e6b: mov rdi, rcx
    rdi = v3562;

    // 0x140e45e6e: add rax, rdx
    rax = v3440;

    // 0x140e45e85: sub r12, qword ptr [rbp - 0x138]
    r12 = t11;

    // 0x140e45e93: sub r12, rdx
    r12 = t12;

    // 0x140e45ea0: add rsi, r12
    rsi = t13;

    // 0x140e45ea3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3120;

    // 0x140e45ea7: add rcx, rdx
    rcx = t14;

    // 0x140e45eb4: add rdx, rcx
    rdx = t15;

    // 0x140e45ebb: mov r12, rdi
    r12 = v3573;

    // 0x140e45ec2: add rdx, rsi
    rdx = v3652;

    // 0x140e45ed8: mov r8, r11
    r8 = v3170;

    // 0x140e45f03: or r8, rcx
    r8 = v3739;

    // 0x140e45f1c: mov rdi, rcx
    rdi = v3780;

    // 0x140e45f1f: mov r14, rcx
    r14 = v3780;

    // 0x140e45f22: xor rdi, rax
    rdi = v3787;

    // 0x140e45f29: mov rsi, rdi
    rsi = v3800;

    // 0x140e45f30: mov r9, rdi
    r9 = v3800;

    // 0x140e45f40: mov r11, r9
    r11 = v3833;

    // 0x140e45f4d: mov r10, r14
    r10 = v3791;

    // 0x140e45f50: xor r10, r9
    r10 = v3842;

    // 0x140e45f57: mov rsi, r10
    rsi = v3853;

    // 0x140e45f5e: mov rdi, r10
    rdi = v3853;

    // 0x140e45f83: mov r9, r14
    r9 = v3791;

    // 0x140e45f8d: xor r9, rax
    r9 = v3908;

    // 0x140e45f94: mov rsi, r9
    rsi = v3930;

    // 0x140e45f9b: mov r10, r9
    r10 = v3930;

    // 0x140e45fb5: mov rsi, rcx
    rsi = v3965;

    // 0x140e45fc9: mov r13, r11
    r13 = v3886;

    // 0x140e46007: mov r10, r14
    r10 = v3791;

    // 0x140e4600a: xor r10, r9
    r10 = v4070;

    // 0x140e46011: mov rsi, r10
    rsi = v4081;

    // 0x140e46018: mov r11, r10
    r11 = v4081;

    // 0x140e46022: shr r11, cl
    r11 = v4098;

    // 0x140e46054: or rcx, r12
    rcx = v3664;

    // 0x140e4605f: add rax, r8
    rax = v4046;

    // 0x140e4606c: mov r12, qword ptr [rbp - 0x38]
    r12 = v2833;

    // 0x140e46073: mov r15, qword ptr [rbp - 0x88]
    r15 = v3603;

    // 0x140e4607a: mov rcx, r15
    rcx = v4215;

    // 0x140e4607d: sub rcx, r8
    rcx = t16;

    // 0x140e4608a: add rsi, rcx
    rsi = t17;

    // 0x140e460a3: mov r9, rcx
    r9 = v4250;

    // 0x140e460a6: mov r11, rcx
    r11 = v4250;

    // 0x140e460a9: xor r9, rdi
    r9 = v4252;

    // 0x140e460b0: mov rsi, r9
    rsi = v4265;

    // 0x140e460b7: mov rdx, r9
    rdx = v4265;

    // 0x140e460c4: shr rdx, cl
    rdx = v4284;

    // 0x140e460d4: mov r10, r11
    r10 = v4256;

    // 0x140e460d7: mov r13, r11
    r13 = v4256;

    // 0x140e460da: xor r10, r9
    r10 = v4307;

    // 0x140e460e1: mov rsi, r10
    rsi = v4320;

    // 0x140e460e8: mov r11, r10
    r11 = v4320;

    // 0x140e46103: mov rbx, r11
    rbx = v4364;

    // 0x140e46110: mov r11, r13
    r11 = v4311;

    // 0x140e4611a: xor r11, r10
    r11 = v4377;

    // 0x140e46121: mov rsi, r11
    rsi = v4399;

    // 0x140e46128: mov r9, r11
    r9 = v4399;

    // 0x140e46162: mov r10, r13
    r10 = v4311;

    // 0x140e46165: xor r10, rdx
    r10 = v4474;

    // 0x140e4616c: mov rsi, r10
    rsi = v4485;

    // 0x140e46173: mov r11, r10
    r11 = v4485;

    // 0x140e46195: mov r14, qword ptr [rbp - 0x20]
    r14 = v2887;

    // 0x140e4619d: add r8, qword ptr [rbp - 0x18]
    r8 = t18;

    // 0x140e461d9: add rcx, r8
    rcx = t19;

    // 0x140e461dc: mov rdx, rcx
    rdx = v4622;

    // 0x140e461f3: mov rcx, r15
    rcx = v4215;

    // 0x140e461f6: sub rcx, r9
    rcx = t20;

    // 0x140e46203: add r10, rcx
    r10 = t21;

    // 0x140e46214: or r13, qword ptr [rbp - 0x10]
    r13 = v4174;

    // 0x140e46218: mov rcx, r13
    rcx = v4687;

    // 0x140e46220: add rcx, rdx
    rcx = v4630;

    // 0x140e46234: add rcx, rdx
    rcx = v4714;

    // 0x140e46259: mov r8, rdx
    r8 = v4712;

    // 0x140e4625c: mov r15, rdx
    r15 = v4712;

    // 0x140e4625f: xor r8, r12
    r8 = v4749;

    // 0x140e46266: mov rsi, r8
    rsi = v4762;

    // 0x140e4626d: mov rdx, r8
    rdx = v4762;

    // 0x140e4627a: shr rdx, cl
    rdx = v4781;

    // 0x140e46287: mov r14, r15
    r14 = v4753;

    // 0x140e4628a: xor r14, rbx
    r14 = v4797;

    // 0x140e46291: mov rsi, r14
    rsi = v4808;

    // 0x140e46298: mov r11, r14
    r11 = v4808;

    // 0x140e462c7: mov r8, r15
    r8 = v4753;

    // 0x140e462ca: xor r8, r12
    r8 = v4870;

    // 0x140e462d1: mov rsi, r8
    rsi = v4892;

    // 0x140e462d8: mov rbx, r8
    rbx = v4892;

    // 0x140e462f2: mov r14, rcx
    r14 = v4927;

    // 0x140e46325: mov r11, r15
    r11 = v4753;

    // 0x140e46328: xor r11, r8
    r11 = v4990;

    // 0x140e4632f: mov rsi, r11
    rsi = v5001;

    // 0x140e46336: mov rbx, r11
    rbx = v5001;

    // 0x140e46378: or rdx, r13
    rdx = v4687;

    // 0x140e4637f: add r9, qword ptr [rbp - 0x18]
    r9 = t22;

    // 0x140e4638d: add rcx, r9
    rcx = t23;

    // 0x140e46394: add rcx, r10
    rcx = v5134;

    // 0x140e463bf: mov rcx, rax
    rcx = v5171;

    // 0x140e463c7: mov rdi, rcx
    rdi = v5212;

    // 0x140e463d3: mov r9, rsi
    r9 = v5214;

    // 0x140e46444: add rdx, rcx
    rdx = v5388;

    // 0x140e4646f: mov r8, rdx
    r8 = v5398;

    // 0x140e464d3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2833;

    // 0x140e46611: mov rdx, rax
    rdx = v6137;

    // 0x140e46688: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4311;

    // 0x140e4668f: mov rax, rsi
    rax = v6373;

    // 0x140e4669f: mov r11, qword ptr [rbp - 0x118]
    r11 = v4753;

    // 0x140e466ad: mov rdx, rsi
    rdx = v6373;

    // 0x140e466be: or rdx, rcx
    rdx = v6390;

    // 0x140e466c8: sub r10, rdx
    r10 = v6436;

    // 0x140e466d7: add r10, rdx
    r10 = v6448;

    // 0x140e466e4: mov r8, qword ptr [rbp - 0x100]
    r8 = v4674;

    // 0x140e466eb: mov rdi, r8
    rdi = v6470;

    // 0x140e466ee: xor rdi, rdx
    rdi = v6468;

    // 0x140e466f5: mov rsi, rdi
    rsi = v6481;

    // 0x140e466fc: mov rax, rdi
    rax = v6481;

    // 0x140e46709: shr rax, cl
    rax = v6500;

    // 0x140e4671d: mov rdi, r8
    rdi = v6470;

    // 0x140e46720: mov r12, r8
    r12 = v6470;

    // 0x140e46723: xor rdi, rdx
    rdi = v6527;

    // 0x140e4672a: mov rsi, rdi
    rsi = v6540;

    // 0x140e46731: mov r8, rdi
    r8 = v6540;

    // 0x140e4676f: mov rdi, r12
    rdi = v6531;

    // 0x140e46772: xor rdi, rdx
    rdi = v6616;

    // 0x140e46779: mov rsi, rdi
    rsi = v6627;

    // 0x140e46780: mov r8, rdi
    r8 = v6627;

    // 0x140e46797: mov r9, rax
    r9 = v6523;

    // 0x140e467c7: mov rdi, r12
    rdi = v6531;

    // 0x140e467ca: xor rdi, rdx
    rdi = v6728;

    // 0x140e467d1: mov rsi, rdi
    rsi = v6739;

    // 0x140e467d8: mov r8, rdi
    r8 = v6739;

    // 0x140e46808: mov r12, qword ptr [rbp - 0x68]
    r12 = v5154;

    // 0x140e46878: mov r10, qword ptr [rbp - 0x38]
    r10 = v2833;

    // 0x140e468ca: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5106;

    // 0x140e468d3: add rdx, qword ptr [rbp - 0xc8]
    rdx = v4622;

    // 0x140e468da: mov rax, qword ptr [rbp - 0x20]
    rax = v2887;

    // 0x140e468e6: mov rdi, rdx
    rdi = v7204;

    // 0x140e46901: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3170;

    // 0x140e4691d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3717;

    // 0x140e46932: or rdx, rcx
    rdx = v7277;

    // 0x140e46948: mov r9, qword ptr [rbp - 0x10]
    r9 = v4174;

    // 0x140e4694c: or r9, rsi
    r9 = v7350;

    // 0x140e4694f: mov rdi, rsi
    rdi = v7350;

    // 0x140e4695a: add rcx, rdx
    rcx = v7340;

    // 0x140e4696e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3603;

    // 0x140e46975: sub rsi, rcx
    rsi = t24;

    // 0x140e46982: add rdx, rsi
    rdx = t25;

    // 0x140e46985: mov rsi, rdi
    rsi = v7366;

    // 0x140e46988: or rsi, qword ptr [rbp - 0x90]
    rsi = v4156;

    // 0x140e46993: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3585;

    // 0x140e4699d: sub rdx, rsi
    rdx = v7446;

    // 0x140e469ad: add rcx, qword ptr [rbp - 0x18]
    rcx = t26;

    // 0x140e469b1: add rcx, rsi
    rcx = v7472;

    // 0x140e469be: add rdx, rcx
    rdx = t27;

    // 0x140e469c6: add rdx, rdi
    rdx = v7490;

    // 0x140e469d6: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2818;

    // 0x140e46a1c: add rsi, rdi
    rsi = v7580;

    // 0x140e46a22: mov r8, rax
    r8 = v7202;

    // 0x140e46a29: add r9, rsi
    r9 = v7596;

    // 0x140e46a46: mov rax, r10
    rax = v7020;

    // 0x140e46a71: add r10, rdi
    r10 = v7666;

    // 0x140e46a7e: mov r12, qword ptr [rbp - 0x128]
    r12 = v3040;

    // 0x140e46a85: mov r15, r12
    r15 = v7688;

    // 0x140e46a88: xor r15, rdi
    r15 = v7686;

    // 0x140e46a8f: mov rsi, r15
    rsi = v7699;

    // 0x140e46a9e: mov r14, r15
    r14 = v7699;

    // 0x140e46abc: mov r15, r12
    r15 = v7688;

    // 0x140e46abf: mov rax, r12
    rax = v7688;

    // 0x140e46ac2: xor r15, rdi
    r15 = v7760;

    // 0x140e46ac9: mov rsi, r15
    rsi = v7773;

    // 0x140e46ad0: mov r12, r15
    r12 = v7773;

    // 0x140e46afe: mov r15, rax
    r15 = v7764;

    // 0x140e46b01: xor r15, rdi
    r15 = v7834;

    // 0x140e46b08: mov rsi, r15
    rsi = v7845;

    // 0x140e46b0f: mov r12, r15
    r12 = v7845;

    // 0x140e46b3d: mov r12, rax
    r12 = v7764;

    // 0x140e46b40: xor r12, rdi
    r12 = v7905;

    // 0x140e46b47: mov rsi, r12
    rsi = v7916;

    // 0x140e46b4e: mov r13, r12
    r13 = v7916;

    // 0x140e46b72: mov r12, qword ptr [rbp - 0x10]
    r12 = v7383;

    // 0x140e46b7e: mov r13, r8
    r13 = v7604;

    // 0x140e46bae: xor rax, rdx
    rax = v8032;

    // 0x140e46bb5: mov rsi, rax
    rsi = v8041;

    // 0x140e46bbc: mov r12, rax
    r12 = v8041;

    // 0x140e46bf8: mov r9, rcx
    r9 = v8119;

    // 0x140e46c0c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4674;

    // 0x140e46c13: xor rdi, rdx
    rdi = v8139;

    // 0x140e46c1a: mov rsi, rdi
    rsi = v8150;

    // 0x140e46c21: mov r10, rdi
    r10 = v8150;

    // 0x140e46c4c: mov r14, qword ptr [rbp - 0x38]
    r14 = v2833;

    // 0x140e46c67: mov rdx, r8
    rdx = v8249;

    // 0x140e46c6a: sub rdx, r11
    rdx = v8251;

    // 0x140e46c7c: mov rax, r10
    rax = v8194;

    // 0x140e46c7f: sub rax, r15
    rax = v8278;

    // 0x140e46c8f: mov r10, qword ptr [rbp - 0x40]
    r10 = v4602;

    // 0x140e46c9d: mov r11, qword ptr [rbp - 0x28]
    r11 = v7350;

    // 0x140e46cb2: mov rbx, r12
    rbx = v8290;

    // 0x140e46cb9: sub r8, r15
    r8 = v8249;

    // 0x140e46cbc: sub r8, rbx
    r8 = v8366;

    // 0x140e46ccf: mov r11, rcx
    r11 = v8397;

    // 0x140e46cde: mov r9, rax
    r9 = v8431;

    // 0x140e46cef: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4311;

    // 0x140e46cf6: xor rdx, rax
    rdx = v8451;

    // 0x140e46cfd: mov rsi, rdx
    rsi = v8462;

    // 0x140e46d04: mov rdi, rdx
    rdi = v8462;

    // 0x140e46d33: mov rax, qword ptr [rbp - 0x80]
    rax = v8194;

    // 0x140e46d42: sub r12, rcx
    r12 = v8290;

    // 0x140e46d53: sub rdi, r15
    rdi = v8508;

    // 0x140e46d56: sub rdi, rbx
    rdi = v8586;

    // 0x140e46d59: sub rdi, r8
    rdi = v8594;

    // 0x140e46d5c: sub rdi, r12
    rdi = v8602;

    // 0x140e46d70: sub rax, r15
    rax = v8567;

    // 0x140e46d73: sub rax, rbx
    rax = v8632;

    // 0x140e46d76: mov r10, rbx
    r10 = v8362;

    // 0x140e46d79: sub rax, r8
    rax = v8640;

    // 0x140e46d7c: sub rax, r12
    rax = v8650;

    // 0x140e46d7f: sub rax, rcx
    rax = v8658;

    // 0x140e46d82: mov r11, rcx
    r11 = v8628;

    // 0x140e46d8f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3791;

    // 0x140e46d96: xor rcx, rdi
    rcx = v8676;

    // 0x140e46d9d: mov rsi, rcx
    rsi = v8687;

    // 0x140e46da4: mov r9, rcx
    r9 = v8687;

    // 0x140e46da7: mov rdx, rcx
    rdx = v8687;

    // 0x140e46ddf: mov rax, r9
    rax = v8745;

    // 0x140e46de2: sub rax, r15
    rax = v8767;

    // 0x140e46dec: sub rax, r10
    rax = v8769;

    // 0x140e46def: sub rax, r8
    rax = v8788;

    // 0x140e46df2: mov r14, r8
    r14 = v8515;

    // 0x140e46df9: mov r8, r12
    r8 = v8563;

    // 0x140e46e03: sub rax, r12
    rax = v8796;

    // 0x140e46e06: sub rax, r11
    rax = v8830;

    // 0x140e46e10: sub rax, r13
    rax = v8838;

    // 0x140e46e1d: mov r9, qword ptr [rbp - 0x108]
    r9 = v3170;

    // 0x140e46e24: xor r9, rdi
    r9 = v8865;

    // 0x140e46e2b: mov rsi, r9
    rsi = v8876;

    // 0x140e46e32: mov rdx, r9
    rdx = v8876;

    // 0x140e46e3f: shr rdx, cl
    rdx = v8895;

    // 0x140e46e64: mov rax, qword ptr [rbp - 0x90]
    rax = v4156;

    // 0x140e46e6b: mov r9, qword ptr [rbp - 0x20]
    r9 = v2887;

    // 0x140e46e7d: mov rax, rdx
    rax = v8932;

    // 0x140e46e80: sub rax, r15
    rax = v8976;

    // 0x140e46e83: sub rax, r10
    rax = v8978;

    // 0x140e46e86: sub rax, r14
    rax = v8986;

    // 0x140e46e89: sub rax, r8
    rax = v8994;

    // 0x140e46e8c: sub rax, r11
    rax = v9002;

    // 0x140e46e8f: sub rax, r13
    rax = v9010;

    // 0x140e46e92: sub rax, rbx
    rax = v9018;

    // 0x140e46eac: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2938;

    // 0x140e46eb3: mov rdi, rdx
    rdi = v9046;

    // 0x140e46eb6: xor rdi, rax
    rdi = t28;

    // 0x140e46eb9: imul rdi, rax
    rdi = t29;

    // 0x140e46ebd: mov rsi, rdi
    rsi = v9057;

    // 0x140e46ec0: shr rsi, 0x3c
    rsi = t30;

    // 0x140e46ec4: mov r11, rdi
    r11 = v9057;

    // 0x140e46eca: shr r11, cl
    r11 = t31;

    // 0x140e46ecd: mov ecx, esi
    rcx = t32;

    // 0x140e46ecf: shr r11, cl
    r11 = t33;

    // 0x140e46ed2: xor r11, rdi
    r11 = t34;

    // 0x140e46ed5: imul r11, rax
    r11 = t35;

    // 0x140e46ee3: mov rsi, rdx
    rsi = v9046;

    // 0x140e46ee6: xor rsi, rdi
    rsi = t36;

    // 0x140e46ee9: imul rsi, rdi
    rsi = t37;

    // 0x140e46eed: mov r10, rsi
    r10 = v9113;

    // 0x140e46ef0: shr r10, 0x3c
    r10 = t38;

    // 0x140e46ef4: mov rax, rsi
    rax = v9113;

    // 0x140e46efa: shr rax, cl
    rax = t39;

    // 0x140e46efd: mov ecx, r10d
    rcx = t40;

    // 0x140e46f00: shr rax, cl
    rax = t41;

    // 0x140e46f03: xor rax, rsi
    rax = t42;

    // 0x140e46f06: imul rax, rdi
    rax = t43;

    // 0x140e46f0a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3573;

    // 0x140e46f19: xor r11, rax
    r11 = t44;

    // 0x140e46f2b: sete dil
    rdi = t45;

    // 0x140e46f39: mov rsi, rdx
    rsi = v9046;

    // 0x140e46f3c: xor rsi, r8
    rsi = t46;

    // 0x140e46f3f: imul rsi, r8
    rsi = t47;

    // 0x140e46f43: mov r10, rsi
    r10 = v9219;

    // 0x140e46f46: shr r10, 0x3c
    r10 = t48;

    // 0x140e46f4a: mov r11, rsi
    r11 = v9219;

    // 0x140e46f50: shr r11, cl
    r11 = t49;

    // 0x140e46f53: mov ecx, r10d
    rcx = t50;

    // 0x140e46f56: shr r11, cl
    r11 = t51;

    // 0x140e46f5c: xor r11, rsi
    r11 = t52;

    // 0x140e46f5f: imul r11, r8
    r11 = t53;

    // 0x140e46f63: xor r11, rax
    r11 = t54;

    // 0x140e46f76: sete r10b
    r10 = t55;

    // 0x140e46f84: mov rsi, rdx
    rsi = v9046;

    // 0x140e46f87: mov r8, rdx
    r8 = v9046;

    // 0x140e46f8a: xor rsi, r9
    rsi = t56;

    // 0x140e46f8d: imul rsi, r9
    rsi = t57;

    // 0x140e46f91: mov rdx, rsi
    rdx = v9310;

    // 0x140e46f94: shr rdx, 0x3c
    rdx = t58;

    // 0x140e46f98: mov r11, rsi
    r11 = v9310;

    // 0x140e46f9e: shr r11, cl
    r11 = t59;

    // 0x140e46fa1: mov ecx, edx
    rcx = t60;

    // 0x140e46fa3: shr r11, cl
    r11 = t61;

    // 0x140e46fa6: xor r11, rsi
    r11 = t62;

    // 0x140e46fa9: imul r11, r9
    r11 = t63;

    // 0x140e46fad: xor r11, rax
    r11 = t64;

    // 0x140e46fc2: sete cl
    rcx = t65;

    // 0x140e46fc5: and ecx, r10d
    rcx = t66;

    // 0x140e46fca: mov r9, rcx
    r9 = v9384;

    // 0x140e46fd7: mov rdi, r8
    rdi = v9301;

    // 0x140e46fda: xor rdi, rdx
    rdi = t67;

    // 0x140e46fdd: imul rdi, rdx
    rdi = t68;

    // 0x140e46fe1: mov rsi, rdi
    rsi = v9404;

    // 0x140e46fe4: shr rsi, 0x3c
    rsi = t69;

    // 0x140e46fe8: mov r8, rdi
    r8 = v9404;

    // 0x140e46fee: shr r8, cl
    r8 = t70;

    // 0x140e46ff1: mov ecx, esi
    rcx = t71;

    // 0x140e46ff3: shr r8, cl
    r8 = t72;

    // 0x140e46ff6: xor r8, rdi
    r8 = t73;

    // 0x140e46ff9: imul r8, rdx
    r8 = t74;

    // 0x140e46ffd: xor r8, rax
    r8 = t75;

    // 0x140e47007: mov rax, r8
    rax = v9449;

    // 0x140e4700a: sub rax, qword ptr [rbp - 0xc0]
    rax = v9467;

    // 0x140e47011: sub rax, qword ptr [rbp - 0xc8]
    rax = v9469;

    // 0x140e47018: sub rax, qword ptr [rbp - 0x160]
    rax = v9477;

    // 0x140e4701f: sub rax, qword ptr [rbp - 0x68]
    rax = v9485;

    // 0x140e47023: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8563;

    // 0x140e4702a: sub rax, rdx
    rax = v9493;

    // 0x140e4702d: mov rsi, qword ptr [rbp - 0x150]
    rsi = v8674;

    // 0x140e47034: sub rax, rsi
    rax = v9503;

    // 0x140e47037: sub rax, r13
    rax = v9513;

    // 0x140e4703a: sub rax, rbx
    rax = v9521;

    // 0x140e4703d: sub rax, r14
    rax = v9529;

    // 0x140e4704a: add rcx, rax
    rcx = t76;

    // 0x140e4704d: add r15, qword ptr [rbp - 0x140]
    r15 = v2792;

    // 0x140e47054: add r15, qword ptr [rbp - 0x70]
    r15 = v9555;

    // 0x140e47058: add r15, rdx
    r15 = v9563;

    // 0x140e4705b: add r15, rsi
    r15 = v9571;

    // 0x140e4705e: add r15, r13
    r15 = v9579;

    // 0x140e47061: add r15, rbx
    r15 = v9587;

    // 0x140e47064: add r15, r14
    r15 = v9595;

    // 0x140e47074: mov r11, r9
    r11 = v9391;

    // 0x140e4707f: add rax, rcx
    rax = v9613;

    // 0x140e47090: mov r12, qword ptr [rbp - 0x38]
    r12 = v2833;

    // 0x140e47097: mov rax, qword ptr [rbp - 0xa8]
    rax = v8017;

    // 0x140e470af: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8231;

    // 0x140e470ba: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2974;

    // 0x140e470c1: sub rdi, rdx
    rdi = t77;

    // 0x140e470c4: sub rdi, rcx
    rdi = v9690;

    // 0x140e470c7: lea r8, [rdi + rsi]
    r8 = t78;

    // 0x140e470cb: mov r15, qword ptr [rbp - 0x28]
    r15 = v8342;

    // 0x140e470d3: sub rax, rcx
    rax = v9670;

    // 0x140e470d6: sub rax, r8
    rax = v9714;

    // 0x140e470dc: mov r9, rax
    r9 = v9730;

    // 0x140e470df: mov r14, qword ptr [rbp - 0x58]
    r14 = v8397;

    // 0x140e470e7: sub rdi, r8
    rdi = v9698;

    // 0x140e470ea: sub rdi, r9
    rdi = v9746;

    // 0x140e470ed: add rdi, rsi
    rdi = t79;

    // 0x140e470f0: mov r10, rdi
    r10 = v9762;

    // 0x140e470f8: sub rax, r9
    rax = v9730;

    // 0x140e470fb: sub rax, r10
    rax = v9776;

    // 0x140e47103: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8954;

    // 0x140e4710a: or rsi, qword ptr [rbp - 0x60]
    rsi = v9160;

    // 0x140e47115: or rsi, r11
    rsi = v9621;

    // 0x140e4711c: mov r13, qword ptr [rbp - 0x10]
    r13 = v8322;

    // 0x140e47120: mov r11, r13
    r11 = v9834;

    // 0x140e47123: or r11, rsi
    r11 = v9816;

    // 0x140e47126: sub rdi, r10
    rdi = v9762;

    // 0x140e47129: sub rdi, rax
    rdi = v9845;

    // 0x140e47130: add rcx, rdx
    rcx = v9661;

    // 0x140e47133: add rcx, r8
    rcx = v9865;

    // 0x140e47136: add rcx, r9
    rcx = v9873;

    // 0x140e47139: add rcx, r10
    rcx = v9881;

    // 0x140e4713c: add rcx, rax
    rcx = v9889;

    // 0x140e4714c: add rax, rdi
    rax = v9861;

    // 0x140e47160: add rcx, qword ptr [rbp - 0x138]
    rcx = t80;

    // 0x140e47174: sub rcx, r10
    rcx = t81;

    // 0x140e47181: add rdx, rcx
    rdx = t82;

    // 0x140e47184: mov r11, rdx
    r11 = v9970;

    // 0x140e4718b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v2999;

    // 0x140e47192: mov r8, rdi
    r8 = v9984;

    // 0x140e47195: and r8, 0xffffffffffffff00
    r8 = t83;

    // 0x140e471a0: or rcx, r8
    rcx = t84;

    // 0x140e471ad: imul rcx, rbx
    rcx = t85;

    // 0x140e471b1: add r10, r11
    r10 = v9953;

    // 0x140e471be: mov r9, rax
    r9 = v10018;

    // 0x140e471c4: add rcx, r9
    rcx = t86;

    // 0x140e471cb: add r11, rcx
    r11 = v10038;

    // 0x140e471ce: sub rdx, r11
    rdx = v9970;

    // 0x140e471d1: add r8, qword ptr [rbp - 0x120]
    r8 = t87;

    // 0x140e471d8: imul r8, rbx
    r8 = t88;

    // 0x140e471e4: add rbx, r10
    rbx = v10010;

    // 0x140e471e7: sub r8, rbx
    r8 = t89;

    // 0x140e471ea: add r8, rax
    r8 = t90;

    // 0x140e471ed: add r9, rdi
    r9 = t91;

    // 0x140e471f0: sub r9, r14
    r9 = v10100;

    // 0x140e471f3: sub r9, rcx
    r9 = v10108;

    // 0x140e471f6: add rcx, r10
    rcx = v10010;

    // 0x140e471f9: sub rdx, r14
    rdx = v10050;

    // 0x140e471fc: add rcx, r14
    rcx = v10124;

    // 0x140e471ff: mov r10, r8
    r10 = v10092;

    // 0x140e47207: sub rdx, r10
    rdx = v10132;

    // 0x140e4720a: sub r8, r10
    r8 = v10092;

    // 0x140e4720d: sub r9, r10
    r9 = v10116;

    // 0x140e47210: add rcx, r10
    rcx = v10140;

    // 0x140e47218: sub r8, rdx
    r8 = v10162;

    // 0x140e4721b: sub r9, rdx
    r9 = v10170;

    // 0x140e4721e: add rcx, rdx
    rcx = v10178;

    // 0x140e47225: sub r9, r8
    r9 = v10198;

    // 0x140e47228: add rcx, r8
    rcx = v10206;

    // 0x140e4723d: add rax, r9
    rax = v10236;

    // 0x140e47245: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v2805;

    // 0x140e4724c: mov r12, qword ptr [rbp - 0x108]
    r12 = v3170;

    // 0x140e47253: sub rdi, r12
    rdi = v10260;

    // 0x140e47269: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5054;

    // 0x140e47285: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3540;

    // 0x140e472a5: mov r15, qword ptr [rbp - 0x180]
    r15 = v4134;

    // 0x140e472e4: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x140e472eb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9638;

    // 0x140e472f2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9915;

    // 0x140e4732e: mov r13, qword ptr [rbp - 0x78]
    r13 = v9391;

    // 0x140e47335: imul rcx, rdi
    rcx = v10264;

    // 0x140e47339: add rcx, r12
    rcx = v10561;

    // 0x140e4734e: mov rax, rcx
    rax = v10584;

    // 0x140e47385: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3027;

    // 0x140e4738c: sub rax, rdi
    rax = t92;

    // 0x140e4738f: add rax, r8
    rax = v10680;

    // 0x140e473a4: mov rdx, rax
    rdx = v10688;

    // 0x140e473a7: mov r15, qword ptr [rbp - 0x98]
    r15 = v8231;

    // 0x140e473b2: sub rcx, rdi
    rcx = t93;

    // 0x140e473b5: sub rcx, rdx
    rcx = v10710;

    // 0x140e473b8: mov r8, rcx
    r8 = v10718;

    // 0x140e473bb: mov r12, qword ptr [rbp - 0x28]
    r12 = v8342;

    // 0x140e473c3: add rdx, r8
    rdx = v10730;

    // 0x140e473c6: sub rax, rdx
    rax = v10688;

    // 0x140e473c9: mov r9, rax
    r9 = v10742;

    // 0x140e473cc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8397;

    // 0x140e473d4: add r8, r9
    r8 = v10754;

    // 0x140e473d7: sub rcx, r8
    rcx = v10718;

    // 0x140e473da: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8431;

    // 0x140e473e2: lea r8, [rdx + rdi]
    r8 = v10678;

    // 0x140e473ea: add r8, r10
    r8 = v10780;

    // 0x140e473ed: sub rax, r10
    rax = v10742;

    // 0x140e473fa: imul r10, rdi
    r10 = t94;

    // 0x140e47408: imul r11, rdi
    r11 = t95;

    // 0x140e4740c: sub r10, rdx
    r10 = v10802;

    // 0x140e4740f: sub r11, rdx
    r11 = v10808;

    // 0x140e47412: sub r10, r9
    r10 = v10812;

    // 0x140e47415: sub r11, r9
    r11 = v10820;

    // 0x140e47418: sub r10, rcx
    r10 = v10828;

    // 0x140e4741b: sub r11, rcx
    r11 = v10836;

    // 0x140e4741e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8300;

    // 0x140e47426: add r8, rax
    r8 = v10784;

    // 0x140e47429: sub r10, rax
    r10 = v10844;

    // 0x140e4742c: sub r11, rax
    r11 = v10852;

    // 0x140e4742f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8322;

    // 0x140e47437: add r8, r10
    r8 = v10866;

    // 0x140e4743a: sub r11, r10
    r11 = v10882;

    // 0x140e4743d: mov r14, qword ptr [rbp - 0x20]
    r14 = v9816;

    // 0x140e47445: add r11, r8
    r11 = v10896;

    // 0x140e47448: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x140e47456: mov rax, rcx
    rax = v10860;

    // 0x140e47459: mov r10, rcx
    r10 = v10860;

    // 0x140e4745c: or rax, r15
    rax = v10704;

    // 0x140e4745f: or rax, qword ptr [rbp - 0x90]
    rax = v8954;

    // 0x140e47466: or rax, r12
    rax = v10728;

    // 0x140e47469: or rax, rbx
    rax = v10774;

    // 0x140e4746c: mov rdi, rsi
    rdi = v10752;

    // 0x140e4746f: mov rcx, rsi
    rcx = v10752;

    // 0x140e47472: or rcx, rdx
    rcx = v10890;

    // 0x140e47475: mov rsi, rdx
    rsi = v10890;

    // 0x140e47478: or rcx, rax
    rcx = v10964;

    // 0x140e4747b: mov rax, qword ptr [rbp - 0x128]
    rax = v3040;

    // 0x140e47482: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4311;

    // 0x140e47489: sub rdx, rax
    rdx = v10993;

    // 0x140e47490: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8017;

    // 0x140e47497: sub r8, rax
    r8 = v11007;

    // 0x140e4749a: mov rdx, rax
    rdx = v10991;

    // 0x140e474ab: add rdx, rcx
    rdx = v11003;

    // 0x140e474ae: sub r8, rcx
    r8 = v11009;

    // 0x140e474b1: sub rax, rcx
    rax = v11021;

    // 0x140e474b9: add rdx, r8
    rdx = v11049;

    // 0x140e474bc: sub rax, r8
    rax = v11041;

    // 0x140e474c3: add rax, rdx
    rax = v11053;

    // 0x140e474db: mov rax, qword ptr [rbp - 0x168]
    rax = v6833;

    // 0x140e474e6: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3053;

    // 0x140e474ed: sub rax, r8
    rax = v11096;

    // 0x140e474f4: sub rdx, r8
    rdx = v11098;

    // 0x140e474f7: sub rdx, rax
    rdx = v11116;

    // 0x140e474fe: add rdx, rax
    rdx = v11112;

    // 0x140e47509: sub r8, rdx
    r8 = v11146;

    // 0x140e4750c: mov rcx, rdx
    rcx = v11136;

    // 0x140e47512: mov rdx, rcx
    rdx = v11160;

    // 0x140e47519: mov r11, rdi
    r11 = v10971;

    // 0x140e4751c: add rax, rdx
    rax = v11170;

    // 0x140e4751f: sub r8, rdx
    r8 = v11150;

    // 0x140e47522: sub rcx, rdx
    rcx = v11160;

    // 0x140e47525: mov rdx, r8
    rdx = v11184;

    // 0x140e47528: mov r13, rbx
    r13 = v10774;

    // 0x140e4752f: add rax, rdx
    rax = v11204;

    // 0x140e47532: sub rcx, rdx
    rcx = v11192;

    // 0x140e47535: sub r8, rdx
    r8 = v11184;

    // 0x140e47538: mov rdx, rcx
    rdx = v11216;

    // 0x140e4753f: add rax, rdx
    rax = v11234;

    // 0x140e47542: sub r8, rdx
    r8 = v11224;

    // 0x140e47545: sub rcx, rdx
    rcx = v11216;

    // 0x140e4754c: add rax, r8
    rax = v11262;

    // 0x140e4754f: sub rcx, r8
    rcx = v11254;

    // 0x140e47552: mov rdi, r14
    rdi = v10912;

    // 0x140e47559: add rcx, rax
    rcx = v11266;

    // 0x140e47597: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v3066;

    // 0x140e4759e: sub rcx, r9
    rcx = v11333;

    // 0x140e475a5: sub r8, r9
    r8 = v11343;

    // 0x140e475a8: sub r8, rcx
    r8 = v11361;

    // 0x140e475af: add r8, rcx
    r8 = v11357;

    // 0x140e475d2: sub rax, r8
    rax = v11391;

    // 0x140e475d5: sub rdx, r8
    rdx = v11397;

    // 0x140e475d8: mov r8, rax
    r8 = v11403;

    // 0x140e475db: mov r14, r11
    r14 = v11174;

    // 0x140e475e2: add rcx, r8
    rcx = v11423;

    // 0x140e475e5: sub rdx, r8
    rdx = v11411;

    // 0x140e475e8: sub rax, r8
    rax = v11403;

    // 0x140e475eb: mov r8, rdx
    r8 = v11435;

    // 0x140e475f2: add rcx, r8
    rcx = v11453;

    // 0x140e475f5: sub rax, r8
    rax = v11443;

    // 0x140e475f8: sub rdx, r8
    rdx = v11435;

    // 0x140e475fb: mov r8, rax
    r8 = v11465;

    // 0x140e47602: mov r12, r10
    r12 = v10941;

    // 0x140e47605: add rcx, r8
    rcx = v11483;

    // 0x140e47608: sub rdx, r8
    rdx = v11473;

    // 0x140e4760b: sub rax, r8
    rax = v11465;

    // 0x140e47612: add rcx, rdx
    rcx = v11513;

    // 0x140e47615: sub rax, rdx
    rax = v11505;

    // 0x140e4761c: add rax, rcx
    rax = v11517;

    // 0x140e4761f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5212;

    // 0x140e47626: mov r11, qword ptr [rbp - 0x198]
    r11 = v5192;

    // 0x140e4762d: add r10, r11
    r10 = v11547;

    // 0x140e47630: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5214;

    // 0x140e47637: add rcx, rcx
    rcx = v11557;

    // 0x140e4763a: mov r8, r10
    r8 = v11549;

    // 0x140e4763d: sub r8, rcx
    r8 = v11567;

    // 0x140e47640: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8004;

    // 0x140e47647: mov rdx, rdi
    rdx = v11577;

    // 0x140e4764a: mov rbx, qword ptr [rbp - 0x1f0]
    rbx = v3092;

    // 0x140e47651: sub rdx, rbx
    rdx = t96;

    // 0x140e47654: mov rcx, rdx
    rcx = v11583;

    // 0x140e47679: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x140e4768b: or r9, r8
    r9 = v11616;

    // 0x140e476a0: lea r8, [rcx + rbx]
    r8 = v11581;

    // 0x140e476a4: imul rbx, r10
    rbx = t97;

    // 0x140e476a8: sub rax, r8
    rax = t98;

    // 0x140e476b0: add rcx, rax
    rcx = v11688;

    // 0x140e476b3: sub rdx, rcx
    rdx = v11583;

    // 0x140e476b6: mov r9, rdx
    r9 = v11700;

    // 0x140e476bd: add rcx, r9
    rcx = v11710;

    // 0x140e476c0: sub rbx, rcx
    rbx = v11676;

    // 0x140e476c3: mov r10, rbx
    r10 = v11722;

    // 0x140e476ca: sub rdx, r9
    rdx = v11700;

    // 0x140e476cd: sub rdx, r10
    rdx = v11736;

    // 0x140e476d4: sub rbx, r10
    rbx = v11722;

    // 0x140e476d7: sub rbx, rdx
    rbx = v11756;

    // 0x140e476da: add r9, r8
    r9 = v11674;

    // 0x140e476dd: add r9, rax
    r9 = v11772;

    // 0x140e476e3: sub rcx, rdx
    rcx = v11788;

    // 0x140e476e6: sub rcx, r10
    rcx = v11796;

    // 0x140e476e9: add r9, r10
    r9 = v11780;

    // 0x140e476ec: add r9, rdx
    r9 = v11812;

    // 0x140e476ef: mov rax, rbx
    rax = v11764;

    // 0x140e476f7: sub rcx, rax
    rcx = v11804;

    // 0x140e476fa: add r9, rax
    r9 = v11820;

    // 0x140e47702: add r9, rcx
    r9 = v11842;

    // 0x140e47716: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2833;

    // 0x140e4772a: xor rax, qword ptr [rbp - 0x1f8]
    rax = t99;

    // 0x140e47737: mov rsi, rdi
    rsi = v11577;

    // 0x140e4774f: sub rsi, rax
    rsi = t100;

    // 0x140e47752: mov rdx, rsi
    rdx = v11931;

    // 0x140e47775: lea r11, [r14 + r8]
    r11 = v11951;

    // 0x140e4777d: add rax, rdx
    rax = v11894;

    // 0x140e47780: sub rcx, rax
    rcx = t101;

    // 0x140e47783: sub r14, r11
    r14 = v11947;

    // 0x140e47790: lea r15, [r14 + r9]
    r15 = v11983;

    // 0x140e47794: mov r10, qword ptr [rbp - 0x28]
    r10 = v8342;

    // 0x140e477a0: add rdx, r10
    rdx = v11993;

    // 0x140e477a3: sub rsi, rdx
    rsi = v11931;

    // 0x140e477a6: mov rdx, rsi
    rdx = v12005;

    // 0x140e477a9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8397;

    // 0x140e477b5: sub rcx, rbx
    rcx = v11967;

    // 0x140e477b8: mov r12, rcx
    r12 = v12023;

    // 0x140e477c0: sub rsi, rdx
    rsi = v12005;

    // 0x140e477c3: sub rsi, r12
    rsi = v12037;

    // 0x140e477c6: add rbx, rax
    rbx = v11959;

    // 0x140e477d2: add rbx, r13
    rbx = v12053;

    // 0x140e477d5: sub rcx, r13
    rcx = v12023;

    // 0x140e477d8: mov r13, qword ptr [rbp - 0x130]
    r13 = v2938;

    // 0x140e477df: sub r13, rax
    r13 = t102;

    // 0x140e477e2: sub r13, r10
    r13 = v12085;

    // 0x140e477e5: sub r13, rdx
    r13 = v12093;

    // 0x140e477e8: sub r13, r12
    r13 = v12101;

    // 0x140e477eb: sub r13, rsi
    r13 = v12109;

    // 0x140e477ee: mov r10, qword ptr [rbp - 0x10]
    r10 = v8322;

    // 0x140e477f6: add rbx, rcx
    rbx = v12067;

    // 0x140e477f9: sub r13, rcx
    r13 = v12117;

    // 0x140e47801: add r13, rbx
    r13 = v12131;

    // 0x140e47804: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x140e47813: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8194;

    // 0x140e47817: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8567;

    // 0x140e47832: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2792;

    // 0x140e4783c: add rcx, rax
    rcx = v12200;

    // 0x140e4784c: mov r13, qword ptr [rbp - 0xf0]
    r13 = v9798;

    // 0x140e47857: add rax, rcx
    rax = v12208;

    // 0x140e47874: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9391;

    // 0x140e4787c: add rdx, rcx
    rdx = v12252;

    // 0x140e47887: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8745;

    // 0x140e4788e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8932;

    // 0x140e478ad: add rcx, rax
    rcx = v12311;

    // 0x140e478bd: mov rdx, rcx
    rdx = v12319;

    // 0x140e478d1: add rcx, rax
    rcx = v12341;

    // 0x140e478e9: add rax, qword ptr [rbp - 0xd8]
    rax = t103;

    // 0x140e4790a: sub r14, r15
    r14 = v11975;

    // 0x140e4790d: lea rcx, [r14 + r8]
    rcx = v11951;

    // 0x140e47915: sub r14, rcx
    r14 = v12407;

    // 0x140e47918: lea rdx, [r14 + r9]
    rdx = v11983;

    // 0x140e47921: sub r14, rdx
    r14 = v12421;

    // 0x140e47924: add r8, r14
    r8 = v11951;

    // 0x140e4792c: sub r14, r8
    r14 = v12435;

    // 0x140e4792f: add r9, r14
    r9 = v11983;

    // 0x140e47936: sub r14, r9
    r14 = v12455;

    // 0x140e47943: add rsi, r14
    rsi = v12483;

    // 0x140e4794a: sub r14, rsi
    r14 = v12475;

    // 0x140e47957: add r10, r14
    r10 = v12505;

    // 0x140e4795e: add rax, qword ptr [rbp - 0x148]
    rax = v3014;

    // 0x140e47965: add rax, r11
    rax = v12519;

    // 0x140e47968: add rax, r15
    rax = v12527;

    // 0x140e4796b: add rax, rcx
    rax = v12535;

    // 0x140e4796e: add rax, rdx
    rax = v12543;

    // 0x140e47971: add rax, r8
    rax = v12551;

    // 0x140e47974: add rax, r9
    rax = v12559;

    // 0x140e47977: add rax, rsi
    rax = v12567;

    // 0x140e4797a: add rax, r10
    rax = v12575;

    // 0x140e47995: pop rbp
    rbp = v2057;

    // 0x14045a7fd: mov rsp, r12
    rsp = v12159;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10431;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10248;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10565;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10918;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11073;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11288;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11537;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11854;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12151;

    // 0x14038d2f8: pop rax
    rax = v12667;

    // 0x14038d313: pop rax
    rax = v12935;

    // 0x14038d3d5: pop rbx
    rbx = v12685;

    // 0x14038d3d6: pop rax
    rax = v12982;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v13044;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13360;

    // 0x14038efcd: mov rsp, r12
    rsp = v13327;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t104;
    zmm0 = t105;
    zmm0 = t106;
    zmm0 = t107;
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = t110;
    zmm0 = t111;

    // 0x14038f004: mov r12, rsp
    r12 = v13400;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v12647;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v12655;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v12669;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v12671;

    // 0x141d0f88a: mov r14, qword ptr [r12 + 0x118]
    r14 = v12677;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v13057;

    // 0x141d0f89a: mov r13, qword ptr [r12 + 0x150]
    r13 = v12687;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v12691;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t112;

    // 0x141d0f943: xor rsi, rdx
    rsi = t113;

    // 0x141d0f964: xor rcx, rdx
    rcx = t114;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v14599;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v14675;

    // 0x14045d391: mov rsp, r12
    rsp = v14373;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14709;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v14555;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v14570;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12665;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v14636;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v14654;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14675;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v12687;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v14707;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14825;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14769;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14769;

    // 0x1401b0898: imul rdx, rax
    rdx = t115;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14899;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t116;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14899;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t117;

    // 0x1401b08aa: shr rbx, cl
    rbx = t118;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t119;

    // 0x1401b08b0: imul rbx, rax
    rbx = t120;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t121;

    // 0x1401b08c1: imul rax, rbx
    rax = t122;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t123;

    // 0x1401b08d2: xor rcx, rax
    rcx = t124;

    // 0x1401b08df: imul rax, rbx
    rax = t125;

    // 0x1401b08ed: xor r8, rax
    r8 = t126;

    // 0x1401b08fa: imul rax, rbx
    rax = t127;

    // 0x1401b0905: sub r9, rax
    r9 = t128;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001feee8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404816e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141184887: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141184898: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e45b7f: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e45b8e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xef;
    *(uint8_t*)0x7fff001fecf6 = 0x9d;
    *(uint8_t*)0x7fff001fecf5 = 0x45;
    *(uint8_t*)0x7fff001fecf4 = 0xd6;
    *(uint8_t*)0x7fff001fecf3 = 0x9b;
    *(uint8_t*)0x7fff001fecf2 = 0xc0;
    *(uint8_t*)0x7fff001fecf1 = 0x1;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x140e45b9d: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t213;
    *(uint8_t*)0x7fff001fec66 = t214;
    *(uint8_t*)0x7fff001fec65 = t215;
    *(uint8_t*)0x7fff001fec64 = t216;
    *(uint8_t*)0x7fff001fec63 = t217;
    *(uint8_t*)0x7fff001fec62 = t218;
    *(uint8_t*)0x7fff001fec61 = t219;
    *(uint64_t*)0x7fff001fec60 = v2805;

    // 0x140e45bac: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x140e45bdc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf1bc06782ce13f7d;

    // 0x140e45be3: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x1;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x140e45bf6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf1bc06782ce13f7e;

    // 0x140e45c28: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140e45c38: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t220;
    *(uint8_t*)0x7fff001fed06 = t221;
    *(uint8_t*)0x7fff001fed05 = t222;
    *(uint8_t*)0x7fff001fed04 = t223;
    *(uint8_t*)0x7fff001fed03 = t224;
    *(uint8_t*)0x7fff001fed02 = t225;
    *(uint8_t*)0x7fff001fed01 = t226;
    *(uint64_t*)0x7fff001fed00 = v2938;

    // 0x140e45c42: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t227;
    *(uint8_t*)0x7fff001fecfe = t228;
    *(uint8_t*)0x7fff001fecfd = t229;
    *(uint8_t*)0x7fff001fecfc = t230;
    *(uint8_t*)0x7fff001fecfb = t231;
    *(uint8_t*)0x7fff001fecfa = t232;
    *(uint8_t*)0x7fff001fecf9 = t233;
    *(uint64_t*)0x7fff001fecf8 = v2831;

    // 0x140e45c59: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t234;
    *(uint8_t*)0x7fff001fed46 = t235;
    *(uint8_t*)0x7fff001fed45 = t236;
    *(uint8_t*)0x7fff001fed44 = t237;
    *(uint8_t*)0x7fff001fed43 = t238;
    *(uint8_t*)0x7fff001fed42 = t239;
    *(uint8_t*)0x7fff001fed41 = t240;
    *(uint64_t*)0x7fff001fed40 = v2974;

    // 0x140e45c73: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t241;
    *(uint8_t*)0x7fff001fec7e = t242;
    *(uint8_t*)0x7fff001fec7d = t243;
    *(uint8_t*)0x7fff001fec7c = t244;
    *(uint8_t*)0x7fff001fec7b = t245;
    *(uint8_t*)0x7fff001fec7a = t246;
    *(uint8_t*)0x7fff001fec79 = t247;
    *(uint64_t*)0x7fff001fec78 = v2999;

    // 0x140e45c82: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3014;

    // 0x140e45c91: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t248;
    *(uint8_t*)0x7fff001fec5e = t249;
    *(uint8_t*)0x7fff001fec5d = t250;
    *(uint8_t*)0x7fff001fec5c = t251;
    *(uint8_t*)0x7fff001fec5b = t252;
    *(uint8_t*)0x7fff001fec5a = t253;
    *(uint8_t*)0x7fff001fec59 = t254;
    *(uint64_t*)0x7fff001fec58 = v3027;

    // 0x140e45ca0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3040;

    // 0x140e45caf: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3053;

    // 0x140e45cbe: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3066;

    // 0x140e45ccd: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t255;
    *(uint8_t*)0x7fff001fec3e = t256;
    *(uint8_t*)0x7fff001fec3d = t257;
    *(uint8_t*)0x7fff001fec3c = t258;
    *(uint8_t*)0x7fff001fec3b = t259;
    *(uint8_t*)0x7fff001fec3a = t260;
    *(uint8_t*)0x7fff001fec39 = t261;
    *(uint64_t*)0x7fff001fec38 = v3079;

    // 0x140e45cdc: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t262;
    *(uint8_t*)0x7fff001fec46 = t263;
    *(uint8_t*)0x7fff001fec45 = t264;
    *(uint8_t*)0x7fff001fec44 = t265;
    *(uint8_t*)0x7fff001fec43 = t266;
    *(uint8_t*)0x7fff001fec42 = t267;
    *(uint8_t*)0x7fff001fec41 = t268;
    *(uint64_t*)0x7fff001fec40 = v3092;

    // 0x140e45ced: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x347 = t255;
    *(uint8_t*)0x346 = t256;
    *(uint8_t*)0x345 = t257;
    *(uint8_t*)0x344 = t258;
    *(uint8_t*)0x343 = t259;
    *(uint8_t*)0x342 = t260;
    *(uint8_t*)0x341 = t261;
    *(uint64_t*)0x340 = v3079;

    // 0x140e45cf7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t269;
    *(uint8_t*)0x7fff001fee1e = t270;
    *(uint8_t*)0x7fff001fee1d = t271;
    *(uint8_t*)0x7fff001fee1c = t272;
    *(uint8_t*)0x7fff001fee1b = t273;
    *(uint8_t*)0x7fff001fee1a = t274;
    *(uint8_t*)0x7fff001fee19 = t275;
    *(uint64_t*)0x7fff001fee18 = v3120;

    // 0x140e45d41: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x140e45da4: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0xb9;
    *(uint8_t*)0x7fff001fec6e = 0xa0;
    *(uint8_t*)0x7fff001fec6d = 0x20;
    *(uint8_t*)0x7fff001fec6c = 0xa0;
    *(uint8_t*)0x7fff001fec6b = 0x5c;
    *(uint8_t*)0x7fff001fec6a = 0x8c;
    *(uint8_t*)0x7fff001fec69 = 0xae;
    *(uint64_t*)0x7fff001fec68 = v3323;

    // 0x140e45de0: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3319;

    // 0x140e45df4: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x2c;
    *(uint8_t*)0x7fff001fec76 = 0xc0;
    *(uint8_t*)0x7fff001fec75 = 0x66;
    *(uint8_t*)0x7fff001fec74 = 0xc3;
    *(uint8_t*)0x7fff001fec73 = 0xfb;
    *(uint8_t*)0x7fff001fec72 = 0x65;
    *(uint8_t*)0x7fff001fec71 = 0x37;
    *(uint64_t*)0x7fff001fec70 = v3420;

    // 0x140e45e56: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xac;
    *(uint8_t*)0x7fff001fec86 = 0x43;
    *(uint8_t*)0x7fff001fec85 = 0xa6;
    *(uint8_t*)0x7fff001fec84 = 0xf4;
    *(uint8_t*)0x7fff001fec83 = 0x2f;
    *(uint8_t*)0x7fff001fec82 = 0xf4;
    *(uint8_t*)0x7fff001fec81 = 0x69;
    *(uint64_t*)0x7fff001fec80 = v3540;

    // 0x140e45e7e: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3585;

    // 0x140e45e8c: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t276;
    *(uint8_t*)0x7fff001fedae = t277;
    *(uint8_t*)0x7fff001fedad = t278;
    *(uint8_t*)0x7fff001fedac = t279;
    *(uint8_t*)0x7fff001fedab = t280;
    *(uint8_t*)0x7fff001fedaa = t281;
    *(uint8_t*)0x7fff001feda9 = t282;
    *(uint64_t*)0x7fff001feda8 = v3603;

    // 0x140e45ebe: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3573;

    // 0x140e45ec5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2887;

    // 0x140e45ed1: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3170;

    // 0x140e45edf: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3717;

    // 0x140e45ef7: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e45f86: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v3791;

    // 0x140e45fb8: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xc1;
    *(uint8_t*)0x7fff001fec8e = 0xc8;
    *(uint8_t*)0x7fff001fec8d = 0xa;
    *(uint8_t*)0x7fff001fec8c = 0x81;
    *(uint8_t*)0x7fff001fec8b = 0xf;
    *(uint8_t*)0x7fff001fec8a = 0xcb;
    *(uint8_t*)0x7fff001fec89 = 0x17;
    *(uint64_t*)0x7fff001fec88 = v3965;

    // 0x140e45fcc: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v3886;

    // 0x140e45fe0: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xdd;
    *(uint8_t*)0x7fff001fecae = 0x5d;
    *(uint8_t*)0x7fff001fecad = 0x9d;
    *(uint8_t*)0x7fff001fecac = 0x91;
    *(uint8_t*)0x7fff001fecab = 0x58;
    *(uint8_t*)0x7fff001fecaa = 0x9;
    *(uint8_t*)0x7fff001feca9 = 0x50;
    *(uint64_t*)0x7fff001feca8 = v4018;

    // 0x140e4603c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xf5;
    *(uint8_t*)0x7fff001fecb6 = 0x34;
    *(uint8_t*)0x7fff001fecb5 = 0xc4;
    *(uint8_t*)0x7fff001fecb4 = 0xf8;
    *(uint8_t*)0x7fff001fecb3 = 0x7c;
    *(uint8_t*)0x7fff001fecb2 = 0xad;
    *(uint8_t*)0x7fff001fecb1 = 0x87;
    *(uint64_t*)0x7fff001fecb0 = v4134;

    // 0x140e4604d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4156;

    // 0x140e46057: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4174;

    // 0x140e4608d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t283;
    *(uint8_t*)0x7fff001fee0e = t284;
    *(uint8_t*)0x7fff001fee0d = t285;
    *(uint8_t*)0x7fff001fee0c = t286;
    *(uint8_t*)0x7fff001fee0b = t287;
    *(uint8_t*)0x7fff001fee0a = t288;
    *(uint8_t*)0x7fff001fee09 = t289;
    *(uint64_t*)0x7fff001fee08 = v4229;

    // 0x140e46113: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4311;

    // 0x140e46151: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v4375;

    // 0x140e461b1: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb6bf25c39113897a;

    // 0x140e461cb: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4602;

    // 0x140e461df: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t290;
    *(uint8_t*)0x7fff001fed6e = t291;
    *(uint8_t*)0x7fff001fed6d = t292;
    *(uint8_t*)0x7fff001fed6c = t293;
    *(uint8_t*)0x7fff001fed6b = t294;
    *(uint8_t*)0x7fff001fed6a = t295;
    *(uint8_t*)0x7fff001fed69 = t296;
    *(uint64_t*)0x7fff001fed68 = v4622;

    // 0x140e4620d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4674;

    // 0x140e46244: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffc00007fff;

    // 0x140e462c0: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4753;

    // 0x140e462f5: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x4a;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x47;
    *(uint8_t*)0x7fff001fecbc = 0x12;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0xdf;
    *(uint8_t*)0x7fff001fecb9 = 0xcf;
    *(uint64_t*)0x7fff001fecb8 = v4927;

    // 0x140e4635a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xb4;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x20;
    *(uint8_t*)0x7fff001fecc4 = 0xfc;
    *(uint8_t*)0x7fff001fecc3 = 0xe8;
    *(uint8_t*)0x7fff001fecc2 = 0xa5;
    *(uint8_t*)0x7fff001fecc1 = 0xfc;
    *(uint64_t*)0x7fff001fecc0 = v5054;

    // 0x140e4636f: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x140e4637b: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5106;

    // 0x140e4639c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5154;

    // 0x140e463b5: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5192;

    // 0x140e463ca: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5212;

    // 0x140e463d6: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5214;

    // 0x140e46407: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e4640d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e46476: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x1b4c5;

    // 0x140e464e8: cmp cx, r14w
    *(bytes<0>*)<sym> = 0xfa34;

    // 0x140e46521: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffe6882;

    // 0x140e46528: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xfffe7769;

    // 0x140e4658d: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x140e46593: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffc3ac;

    // 0x140e465e8: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x12418;

    // 0x140e465ee: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffff9bac;

    // 0x140e46627: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffffd51;

    // 0x140e46643: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x2334;

    // 0x140e4667a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef;

    // 0x140e466b4: cmp rcx, rax
    *(bytes<0>*)<sym> = v6390;

    // 0x140e4675a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe7451095db465720;

    // 0x140e4679a: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v6523;

    // 0x140e467af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1c71084b280cd1b6;

    // 0x140e467b5: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140e46801: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc7b1f63c03ae67a1;

    // 0x140e46822: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x9b;
    *(uint8_t*)0x7fff001fecca = 0x2;
    *(uint8_t*)0x7fff001fecc9 = 0x81;
    *(uint64_t*)0x7fff001fecc8 = v6833;

    // 0x140e4683a: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x140e46859: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140e46861: cmp sil, bl
    *(bytes<0>*)<sym> = 0x2;

    // 0x140e4688e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7048;

    // 0x140e468b3: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140e468bb: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e468f1: cmp edx, 1
    *(bytes<0>*)<sym> = 0x81ef;

    // 0x140e468fd: mov dword ptr [rdi + r8], ecx
    *(uint32_t*)0x7fff001fede8 = 0x9b0281f0;

    // 0x140e46919: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e4692a: mov dword ptr [rbp - 0x68], r9d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140e46952: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7350;

    // 0x140e4695d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7383;

    // 0x140e46b8e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8004;

    // 0x140e46b99: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v8017;

    // 0x140e46bd3: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf7;
    *(uint64_t*)0x7fff001ff008 = v7678;

    // 0x140e46beb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7ce0e1c0dfe912b7;

    // 0x140e46bfb: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8119;

    // 0x140e46c3d: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v8194;

    // 0x140e46c45: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v8212;

    // 0x140e46c56: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8231;

    // 0x140e46c71: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8261;

    // 0x140e46c99: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v8300;

    // 0x140e46ca4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8322;

    // 0x140e46cae: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8342;

    // 0x140e46cd2: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8397;

    // 0x140e46ce1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8431;

    // 0x140e46d3e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8542;

    // 0x140e46d4c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xa1;
    *(uint8_t*)0x7fff001fed66 = 0xe;
    *(uint8_t*)0x7fff001fed65 = 0x69;
    *(uint8_t*)0x7fff001fed64 = 0x6d;
    *(uint8_t*)0x7fff001fed63 = 0x7c;
    *(uint8_t*)0x7fff001fed62 = 0x9c;
    *(uint8_t*)0x7fff001fed61 = 0x76;
    *(uint64_t*)0x7fff001fed60 = v8567;

    // 0x140e46dd3: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x81;
    *(uint8_t*)0x7fff001fed56 = 0xa7;
    *(uint8_t*)0x7fff001fed55 = 0x6a;
    *(uint8_t*)0x7fff001fed54 = 0xb8;
    *(uint8_t*)0x7fff001fed53 = 0xb7;
    *(uint8_t*)0x7fff001fed52 = 0x5e;
    *(uint8_t*)0x7fff001fed51 = 0x9d;
    *(uint64_t*)0x7fff001fed50 = v8745;

    // 0x140e46de5: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8648;

    // 0x140e46df5: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v8515;

    // 0x140e46dfc: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8563;

    // 0x140e46e09: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8674;

    // 0x140e46e5d: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xef;
    *(uint8_t*)0x7fff001fed4e = 0x9f;
    *(uint8_t*)0x7fff001fed4d = 0x2a;
    *(uint8_t*)0x7fff001fed4c = 0x98;
    *(uint8_t*)0x7fff001fed4b = 0xae;
    *(uint8_t*)0x7fff001fed4a = 0x8e;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v8932;

    // 0x140e46e72: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v8954;

    // 0x140e46ecd: mov ecx, esi
    *(bytes<0>*)<sym> = t297;

    // 0x140e46efd: mov ecx, r10d
    *(bytes<0>*)<sym> = t298;

    // 0x140e46f11: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9160;

    // 0x140e46f28: cmp r11, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x140e46f53: mov ecx, r10d
    *(bytes<0>*)<sym> = t300;

    // 0x140e46f73: cmp r11, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x140e46fa1: mov ecx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x140e46fba: cmp r11, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x140e46fc5: and ecx, r10d
    *(bytes<0>*)<sym> = t304;

    // 0x140e46ff1: mov ecx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x140e47000: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t306;
    *(uint8_t*)0x7fff001fed5e = t307;
    *(uint8_t*)0x7fff001fed5d = t308;
    *(uint8_t*)0x7fff001fed5c = t309;
    *(uint8_t*)0x7fff001fed5b = t310;
    *(uint8_t*)0x7fff001fed5a = t311;
    *(uint8_t*)0x7fff001fed59 = t312;
    *(uint64_t*)0x7fff001fed58 = v9449;

    // 0x140e47077: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v9391;

    // 0x140e47082: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9638;

    // 0x140e4710e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9798;

    // 0x140e47118: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9816;

    // 0x140e4714f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9915;

    // 0x140e47281: mov dword ptr [rbp - 0x4c], r9d
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x140e472ef: mov qword ptr [r15], rsi
    *(uint64_t*)0x7fff001fee40 = v10418;

    // 0x140e472f6: mov qword ptr [r15 + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v10431;

    // 0x140e472fa: mov qword ptr [r15 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v10248;

    // 0x140e4733c: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
    *(uint64_t*)0x7fff001feec8 = v10565;

    // 0x140e47366: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x9b0281f0;

    // 0x140e4737a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9b0283ff;

    // 0x140e4744f: mov qword ptr [r9 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v10918;

    // 0x140e474c6: mov qword ptr [r9 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v11073;

    // 0x140e4755c: mov qword ptr [r9 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v11288;

    // 0x140e4765e: cmp r11, r10
    *(bytes<0>*)<sym> = v11547;

    // 0x140e47672: cmp r10, r8
    *(bytes<0>*)<sym> = v11549;

    // 0x140e47680: mov qword ptr [rsi + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v11537;

    // 0x140e47705: mov qword ptr [rsi + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v11854;

    // 0x140e4780b: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v12151;

    // 0x140e4787f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12266;

    // 0x140e478d4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12353;

    // 0x140e478f0: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t341;
    *(uint8_t*)0x7fff001fefee = t342;
    *(uint8_t*)0x7fff001fefed = t343;
    *(uint8_t*)0x7fff001fefec = t344;
    *(uint8_t*)0x7fff001fefeb = t345;
    *(uint8_t*)0x7fff001fefea = t346;
    *(uint8_t*)0x7fff001fefe9 = t347;
    *(uint64_t*)0x7fff001fefe8 = v12382;

    // 0x14045a80d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14045a811;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v12635;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fee60 = v12641;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v12645;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t348;
    *(uint8_t*)0x7fff001fee86 = t349;
    *(uint8_t*)0x7fff001fee85 = t350;
    *(uint8_t*)0x7fff001fee84 = t351;
    *(uint8_t*)0x7fff001fee83 = t352;
    *(uint8_t*)0x7fff001fee82 = t353;
    *(uint8_t*)0x7fff001fee81 = t354;
    *(uint64_t*)0x7fff001fee80 = v12647;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t355;
    *(uint8_t*)0x7fff001feebe = t356;
    *(uint8_t*)0x7fff001feebd = t357;
    *(uint8_t*)0x7fff001feebc = t358;
    *(uint8_t*)0x7fff001feebb = t359;
    *(uint8_t*)0x7fff001feeba = t360;
    *(uint8_t*)0x7fff001feeb9 = t361;
    *(uint64_t*)0x7fff001feeb8 = v12655;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v12667;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v12921;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v12935;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v12969;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v12982;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v12685;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v13044;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t369;
    *(uint8_t*)0x7fff001fef1e = t370;
    *(uint8_t*)0x7fff001fef1d = t371;
    *(uint8_t*)0x7fff001fef1c = t372;
    *(uint8_t*)0x7fff001fef1b = t373;
    *(uint8_t*)0x7fff001fef1a = t374;
    *(uint8_t*)0x7fff001fef19 = t375;
    *(uint64_t*)0x7fff001fef18 = v12665;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v13060;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v12669;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t383;
    *(uint8_t*)0x7fff001fef36 = t384;
    *(uint8_t*)0x7fff001fef35 = t385;
    *(uint8_t*)0x7fff001fef34 = t386;
    *(uint8_t*)0x7fff001fef33 = t387;
    *(uint8_t*)0x7fff001fef32 = t388;
    *(uint8_t*)0x7fff001fef31 = t389;
    *(uint64_t*)0x7fff001fef30 = v12671;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v12673;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t390;
    *(uint8_t*)0x7fff001fef56 = t391;
    *(uint8_t*)0x7fff001fef55 = t392;
    *(uint8_t*)0x7fff001fef54 = t393;
    *(uint8_t*)0x7fff001fef53 = t394;
    *(uint8_t*)0x7fff001fef52 = t395;
    *(uint8_t*)0x7fff001fef51 = t396;
    *(uint64_t*)0x7fff001fef50 = v12677;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v12679;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t397;
    *(uint8_t*)0x7fff001fef86 = t398;
    *(uint8_t*)0x7fff001fef85 = t399;
    *(uint8_t*)0x7fff001fef84 = t400;
    *(uint8_t*)0x7fff001fef83 = t401;
    *(uint8_t*)0x7fff001fef82 = t402;
    *(uint8_t*)0x7fff001fef81 = t403;
    *(uint64_t*)0x7fff001fef80 = v13057;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t404;
    *(uint8_t*)0x7fff001fef8e = t405;
    *(uint8_t*)0x7fff001fef8d = t406;
    *(uint8_t*)0x7fff001fef8c = t407;
    *(uint8_t*)0x7fff001fef8b = t408;
    *(uint8_t*)0x7fff001fef8a = t409;
    *(uint8_t*)0x7fff001fef89 = t410;
    *(uint64_t*)0x7fff001fef88 = v12687;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t411;
    *(uint8_t*)0x7fff001fefa6 = t412;
    *(uint8_t*)0x7fff001fefa5 = t413;
    *(uint8_t*)0x7fff001fefa4 = t414;
    *(uint8_t*)0x7fff001fefa3 = t415;
    *(uint8_t*)0x7fff001fefa2 = t416;
    *(uint8_t*)0x7fff001fefa1 = t417;
    *(uint64_t*)0x7fff001fefa0 = v12691;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v13360;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13382;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x50000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t418;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v12819;
    *(uint8_t*)0x7fff001fedbe = v12820;
    *(uint8_t*)0x7fff001fedbd = v12821;
    *(uint8_t*)0x7fff001fedbc = v12822;
    *(uint8_t*)0x7fff001fedbb = v12823;
    *(uint8_t*)0x7fff001fedba = v12824;
    *(uint8_t*)0x7fff001fedb9 = v12825;
    *(uint8_t*)0x7fff001fedb7 = v12808;
    *(uint8_t*)0x7fff001fedb6 = v12809;
    *(uint8_t*)0x7fff001fedb5 = v12810;
    *(uint8_t*)0x7fff001fedb4 = v12811;
    *(uint8_t*)0x7fff001fedb3 = v12812;
    *(uint8_t*)0x7fff001fedb2 = v12813;
    *(uint8_t*)0x7fff001fedb1 = v12814;
    *(uint128_t*)0x7fff001fedb0 = v13567;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t419;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v12925;
    *(uint8_t*)0x7fff001fedfe = v12926;
    *(uint8_t*)0x7fff001fedfd = v12927;
    *(uint8_t*)0x7fff001fedfc = v12928;
    *(uint8_t*)0x7fff001fedfb = v12929;
    *(uint8_t*)0x7fff001fedfa = v12930;
    *(uint8_t*)0x7fff001fedf9 = v12931;
    *(uint8_t*)0x7fff001fedf7 = v12887;
    *(uint8_t*)0x7fff001fedf6 = v12888;
    *(uint8_t*)0x7fff001fedf5 = v12889;
    *(uint8_t*)0x7fff001fedf4 = v12890;
    *(uint8_t*)0x7fff001fedf3 = v12891;
    *(uint8_t*)0x7fff001fedf2 = v12892;
    *(uint8_t*)0x7fff001fedf1 = v12893;
    *(uint128_t*)0x7fff001fedf0 = v13720;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t420;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v13115;
    *(uint8_t*)0x7fff001fee5e = v13116;
    *(uint8_t*)0x7fff001fee5d = v13117;
    *(uint8_t*)0x7fff001fee5c = v13118;
    *(uint8_t*)0x7fff001fee5b = v13119;
    *(uint8_t*)0x7fff001fee5a = v13120;
    *(uint8_t*)0x7fff001fee59 = v13121;
    *(uint8_t*)0x7fff001fee57 = v13104;
    *(uint8_t*)0x7fff001fee56 = v13105;
    *(uint8_t*)0x7fff001fee55 = v13106;
    *(uint8_t*)0x7fff001fee54 = v13107;
    *(uint8_t*)0x7fff001fee53 = v13108;
    *(uint8_t*)0x7fff001fee52 = v13109;
    *(uint8_t*)0x7fff001fee51 = v13110;
    *(uint128_t*)0x7fff001fee50 = v13949;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t421;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v13137;
    *(uint8_t*)0x7fff001fee6e = v13138;
    *(uint8_t*)0x7fff001fee6d = v13139;
    *(uint8_t*)0x7fff001fee6c = v13140;
    *(uint8_t*)0x7fff001fee6b = v13141;
    *(uint8_t*)0x7fff001fee6a = v13142;
    *(uint8_t*)0x7fff001fee69 = v13143;
    *(uint8_t*)0x7fff001fee67 = v13126;
    *(uint8_t*)0x7fff001fee66 = v13127;
    *(uint8_t*)0x7fff001fee65 = v13128;
    *(uint8_t*)0x7fff001fee64 = v13129;
    *(uint8_t*)0x7fff001fee63 = v13130;
    *(uint8_t*)0x7fff001fee62 = v13131;
    *(uint8_t*)0x7fff001fee61 = v13132;
    *(uint128_t*)0x7fff001fee60 = v13988;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t422;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v13178;
    *(uint8_t*)0x7fff001fee8e = v13179;
    *(uint8_t*)0x7fff001fee8d = v13180;
    *(uint8_t*)0x7fff001fee8c = v13181;
    *(uint8_t*)0x7fff001fee8b = v13182;
    *(uint8_t*)0x7fff001fee8a = v13183;
    *(uint8_t*)0x7fff001fee89 = v13184;
    *(uint8_t*)0x7fff001fee87 = v13159;
    *(uint8_t*)0x7fff001fee86 = v13160;
    *(uint8_t*)0x7fff001fee85 = v13161;
    *(uint8_t*)0x7fff001fee84 = v13162;
    *(uint8_t*)0x7fff001fee83 = v13163;
    *(uint8_t*)0x7fff001fee82 = v13164;
    *(uint8_t*)0x7fff001fee81 = v13165;
    *(uint128_t*)0x7fff001fee80 = v14065;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t423;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v13238;
    *(uint8_t*)0x7fff001feebe = v13239;
    *(uint8_t*)0x7fff001feebd = v13240;
    *(uint8_t*)0x7fff001feebc = v13241;
    *(uint8_t*)0x7fff001feebb = v13242;
    *(uint8_t*)0x7fff001feeba = v13243;
    *(uint8_t*)0x7fff001feeb9 = v13244;
    *(uint8_t*)0x7fff001feeb7 = v13219;
    *(uint8_t*)0x7fff001feeb6 = v13220;
    *(uint8_t*)0x7fff001feeb5 = v13221;
    *(uint8_t*)0x7fff001feeb4 = v13222;
    *(uint8_t*)0x7fff001feeb3 = v13223;
    *(uint8_t*)0x7fff001feeb2 = v13224;
    *(uint8_t*)0x7fff001feeb1 = v13225;
    *(uint128_t*)0x7fff001feeb0 = v14180;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t424;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v13268;
    *(uint8_t*)0x7fff001feece = v13269;
    *(uint8_t*)0x7fff001feecd = v13270;
    *(uint8_t*)0x7fff001feecc = v13271;
    *(uint8_t*)0x7fff001feecb = v13272;
    *(uint8_t*)0x7fff001feeca = v13273;
    *(uint8_t*)0x7fff001feec9 = v13274;
    *(uint8_t*)0x7fff001feec7 = v13249;
    *(uint8_t*)0x7fff001feec6 = v13250;
    *(uint8_t*)0x7fff001feec5 = v13251;
    *(uint8_t*)0x7fff001feec4 = v13252;
    *(uint8_t*)0x7fff001feec3 = v13253;
    *(uint8_t*)0x7fff001feec2 = v13254;
    *(uint8_t*)0x7fff001feec1 = v13255;
    *(uint128_t*)0x7fff001feec0 = v14219;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t425;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v13279;
    *(uint8_t*)0x7fff001feede = v13280;
    *(uint8_t*)0x7fff001feedd = v13281;
    *(uint8_t*)0x7fff001feedc = v13282;
    *(uint8_t*)0x7fff001feedb = v13283;
    *(uint8_t*)0x7fff001feeda = v13284;
    *(uint8_t*)0x7fff001feed9 = v13285;
    *(uint8_t*)0x7fff001feed7 = v13260;
    *(uint8_t*)0x7fff001feed6 = v13261;
    *(uint8_t*)0x7fff001feed5 = v13262;
    *(uint8_t*)0x7fff001feed4 = v13263;
    *(uint8_t*)0x7fff001feed3 = v13264;
    *(uint8_t*)0x7fff001feed2 = v13265;
    *(uint8_t*)0x7fff001feed1 = v13266;
    *(uint128_t*)0x7fff001feed0 = v14258;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001feff7 = t426;
    *(uint8_t*)0x7fff001feff6 = t427;
    *(uint8_t*)0x7fff001feff5 = t428;
    *(uint8_t*)0x7fff001feff4 = t429;
    *(uint8_t*)0x7fff001feff3 = t430;
    *(uint8_t*)0x7fff001feff2 = t431;
    *(uint8_t*)0x7fff001feff1 = t432;
    *(uint64_t*)0x7fff001feff0 = v14410;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001fefef = t433;
    *(uint8_t*)0x7fff001fefee = t434;
    *(uint8_t*)0x7fff001fefed = t435;
    *(uint8_t*)0x7fff001fefec = t436;
    *(uint8_t*)0x7fff001fefeb = t437;
    *(uint8_t*)0x7fff001fefea = t438;
    *(uint8_t*)0x7fff001fefe9 = t439;
    *(uint64_t*)0x7fff001fefe8 = v14408;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t440;
    *(uint8_t*)0x7fff001fefe6 = t441;
    *(uint8_t*)0x7fff001fefe5 = t442;
    *(uint8_t*)0x7fff001fefe4 = t443;
    *(uint8_t*)0x7fff001fefe3 = t444;
    *(uint8_t*)0x7fff001fefe2 = t445;
    *(uint8_t*)0x7fff001fefe1 = t446;
    *(uint64_t*)0x7fff001fefe0 = v14398;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v14406;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x60;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x4;
    *(uint64_t*)0x7fff001fefd0 = v14396;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t454;
    *(uint8_t*)0x7fff001fefce = t455;
    *(uint8_t*)0x7fff001fefcd = t456;
    *(uint8_t*)0x7fff001fefcc = t457;
    *(uint8_t*)0x7fff001fefcb = t458;
    *(uint8_t*)0x7fff001fefca = t459;
    *(uint8_t*)0x7fff001fefc9 = t460;
    *(uint64_t*)0x7fff001fefc8 = v14400;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001fefc7 = t461;
    *(uint8_t*)0x7fff001fefc6 = t462;
    *(uint8_t*)0x7fff001fefc5 = t463;
    *(uint8_t*)0x7fff001fefc4 = t464;
    *(uint8_t*)0x7fff001fefc3 = t465;
    *(uint8_t*)0x7fff001fefc2 = t466;
    *(uint8_t*)0x7fff001fefc1 = t467;
    *(uint64_t*)0x7fff001fefc0 = v14414;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001fefbf = t468;
    *(uint8_t*)0x7fff001fefbe = t469;
    *(uint8_t*)0x7fff001fefbd = t470;
    *(uint8_t*)0x7fff001fefbc = t471;
    *(uint8_t*)0x7fff001fefbb = t472;
    *(uint8_t*)0x7fff001fefba = t473;
    *(uint8_t*)0x7fff001fefb9 = t474;
    *(uint64_t*)0x7fff001fefb8 = v14412;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14392;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint32_t*)0x7fff001fef98 = 0x5;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xde;
    *(uint64_t*)0x7fff001fef88 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v14524;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x10;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint32_t*)0x7fff001fefac = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v14555;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fedbf = t475;
    *(uint8_t*)0x7fff001fedbe = t476;
    *(uint8_t*)0x7fff001fedbd = t477;
    *(uint8_t*)0x7fff001fedbc = t478;
    *(uint8_t*)0x7fff001fedbb = t479;
    *(uint8_t*)0x7fff001fedba = t480;
    *(uint8_t*)0x7fff001fedb9 = t481;
    *(uint64_t*)0x7fff001fedb8 = v14570;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xef;
    *(uint64_t*)0x7fff001fee10 = v14599;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x10;
    *(uint64_t*)0x7fff001fee58 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x2;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fee6f = t482;
    *(uint8_t*)0x7fff001fee6e = t483;
    *(uint8_t*)0x7fff001fee6d = t484;
    *(uint8_t*)0x7fff001fee6c = t485;
    *(uint8_t*)0x7fff001fee6b = t486;
    *(uint8_t*)0x7fff001fee6a = t487;
    *(uint8_t*)0x7fff001fee69 = t488;
    *(uint64_t*)0x7fff001fee68 = v14636;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xef;
    *(uint64_t*)0x7fff001fee88 = v14654;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001feebf = t489;
    *(uint8_t*)0x7fff001feebe = t490;
    *(uint8_t*)0x7fff001feebd = t491;
    *(uint8_t*)0x7fff001feebc = t492;
    *(uint8_t*)0x7fff001feebb = t493;
    *(uint8_t*)0x7fff001feeba = t494;
    *(uint8_t*)0x7fff001feeb9 = t495;
    *(uint64_t*)0x7fff001feeb8 = v14675;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x1b;
    *(uint8_t*)0x7fff001fef39 = 0x8;
    *(uint64_t*)0x7fff001fef38 = v14711;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fed77 = t496;
    *(uint8_t*)0x7fff001fed76 = t497;
    *(uint8_t*)0x7fff001fed75 = t498;
    *(uint8_t*)0x7fff001fed74 = t499;
    *(uint8_t*)0x7fff001fed73 = t500;
    *(uint8_t*)0x7fff001fed72 = t501;
    *(uint8_t*)0x7fff001fed71 = t502;
    *(uint64_t*)0x7fff001fed70 = v14709;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x10;
    *(uint64_t*)0x7fff001feed8 = v14707;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x45;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint64_t*)0x7fff001fed68 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x45;
    *(uint8_t*)0x7fff001fef29 = 0xd3;
    *(uint64_t*)0x7fff001fef28 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v14789;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fef1f = t503;
    *(uint8_t*)0x7fff001fef1e = t504;
    *(uint8_t*)0x7fff001fef1d = t505;
    *(uint8_t*)0x7fff001fef1c = t506;
    *(uint8_t*)0x7fff001fef1b = t507;
    *(uint8_t*)0x7fff001fef1a = t508;
    *(uint8_t*)0x7fff001fef19 = t509;
    *(uint64_t*)0x7fff001fef18 = v14821;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fef17 = t510;
    *(uint8_t*)0x7fff001fef16 = t511;
    *(uint8_t*)0x7fff001fef15 = t512;
    *(uint8_t*)0x7fff001fef14 = t513;
    *(uint8_t*)0x7fff001fef13 = t514;
    *(uint8_t*)0x7fff001fef12 = t515;
    *(uint8_t*)0x7fff001fef11 = t516;
    *(uint64_t*)0x7fff001fef10 = v14819;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0x1b;
    *(uint8_t*)0x7fff001feee9 = 0x9;
    *(uint64_t*)0x7fff001feee8 = 0x1401b090d;

    // 0x9d09099088b41a80: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t517;
    *(uint8_t*)0xf2673ac81d58c0b2 = t517;

    // 0x9d09099088b41a82: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t518;
    *(uint8_t*)0xf2673ac81d58c0b2 = t518;

    // 0x9d09099088b41a84: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t519;
    *(uint8_t*)0xf2673ac81d58c0b2 = t519;

    // 0x9d09099088b41a86: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t520;
    *(uint8_t*)0xf2673ac81d58c0b2 = t520;

    // 0x9d09099088b41a88: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t521;
    *(uint8_t*)0xf2673ac81d58c0b2 = t521;

    // 0x9d09099088b41a8a: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t522;
    *(uint8_t*)0xf2673ac81d58c0b2 = t522;

    // 0x9d09099088b41a8c: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t523;
    *(uint8_t*)0xf2673ac81d58c0b2 = t523;

    // 0x9d09099088b41a8e: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t524;
    *(uint8_t*)0xf2673ac81d58c0b2 = t524;

    // 0x9d09099088b41a90: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t525;
    *(uint8_t*)0xf2673ac81d58c0b2 = t525;

    // 0x9d09099088b41a92: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t526;
    *(uint8_t*)0xf2673ac81d58c0b2 = t526;

    // 0x9d09099088b41a94: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t527;
    *(uint8_t*)0xf2673ac81d58c0b2 = t527;

    // 0x9d09099088b41a96: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t528;
    *(uint8_t*)0xf2673ac81d58c0b2 = t528;

    // 0x9d09099088b41a98: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t529;
    *(uint8_t*)0xf2673ac81d58c0b2 = t529;

    // 0x9d09099088b41a9a: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t530;
    *(uint8_t*)0xf2673ac81d58c0b2 = t530;

    // 0x9d09099088b41a9c: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t531;
    *(uint8_t*)0xf2673ac81d58c0b2 = t531;

    // 0x9d09099088b41a9e: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t532;
    *(uint8_t*)0xf2673ac81d58c0b2 = t532;

    // 0x9d09099088b41aa0: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t533;
    *(uint8_t*)0xf2673ac81d58c0b2 = t533;

    // 0x9d09099088b41aa2: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t534;
    *(uint8_t*)0xf2673ac81d58c0b2 = t534;

    // 0x9d09099088b41aa4: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t535;
    *(uint8_t*)0xf2673ac81d58c0b2 = t535;

    // 0x9d09099088b41aa6: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t536;
    *(uint8_t*)0xf2673ac81d58c0b2 = t536;

    // 0x9d09099088b41aa8: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t537;
    *(uint8_t*)0xf2673ac81d58c0b2 = t537;

    // 0x9d09099088b41aaa: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t538;
    *(uint8_t*)0xf2673ac81d58c0b2 = t538;

    // 0x9d09099088b41aac: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t539;
    *(uint8_t*)0xf2673ac81d58c0b2 = t539;

    // 0x9d09099088b41aae: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t540;
    *(uint8_t*)0xf2673ac81d58c0b2 = t540;

    // 0x9d09099088b41ab0: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t541;
    *(uint8_t*)0xf2673ac81d58c0b2 = t541;

    // 0x9d09099088b41ab2: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t542;
    *(uint8_t*)0xf2673ac81d58c0b2 = t542;

    // 0x9d09099088b41ab4: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t543;
    *(uint8_t*)0xf2673ac81d58c0b2 = t543;

    // 0x9d09099088b41ab6: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t544;
    *(uint8_t*)0xf2673ac81d58c0b2 = t544;

    // 0x9d09099088b41ab8: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t545;
    *(uint8_t*)0xf2673ac81d58c0b2 = t545;

    // 0x9d09099088b41aba: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t546;
    *(uint8_t*)0xf2673ac81d58c0b2 = t546;

    // 0x9d09099088b41abc: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t547;
    *(uint8_t*)0xf2673ac81d58c0b2 = t547;

    // 0x9d09099088b41abe: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t548;
    *(uint8_t*)0xf2673ac81d58c0b2 = t548;

    // 0x9d09099088b41ac0: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t549;
    *(uint8_t*)0xf2673ac81d58c0b2 = t549;

    // 0x9d09099088b41ac2: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t550;
    *(uint8_t*)0xf2673ac81d58c0b2 = t550;

    // 0x9d09099088b41ac4: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t551;
    *(uint8_t*)0xf2673ac81d58c0b2 = t551;

    // 0x9d09099088b41ac6: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t552;
    *(uint8_t*)0xf2673ac81d58c0b2 = t552;

    // 0x9d09099088b41ac8: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t553;
    *(uint8_t*)0xf2673ac81d58c0b2 = t553;

    // 0x9d09099088b41aca: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t554;
    *(uint8_t*)0xf2673ac81d58c0b2 = t554;

    // 0x9d09099088b41acc: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t555;
    *(uint8_t*)0xf2673ac81d58c0b2 = t555;

    // 0x9d09099088b41ace: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t556;
    *(uint8_t*)0xf2673ac81d58c0b2 = t556;

    // 0x9d09099088b41ad0: add byte ptr [rax], al
    *(uint8_t*)0xf2673ac81d58c0b2 = t557;
    *(uint8_t*)0xf2673ac81d58c0b2 = t557;
```
