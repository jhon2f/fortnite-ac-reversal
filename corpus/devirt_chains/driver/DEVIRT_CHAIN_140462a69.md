# Devirtualized pseudocode — chain driver_140462a69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462a69` |
| seed | `0x4c106dd73bea08e5` |
| insns_emulated | `4000` |
| expected_insns | `1162` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14038d262` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3454 |
| raw mem_writes | 3542 |
| stmts after lifting | 6995 |
| constant-only writes before fold | 4577 |
| constant-only writes after fold  | 4577 |
| byte-stores coalesced | 379 |
| stmts killed by DCE | 3442 |
| CSE duplicate RHS avoided | 126 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xde428ad4ef783800
   rdx = 0x70
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x14038d26a
```

## CSE common sub-expressions

```
    t1 = (v2871 - v2869)
    t2 = (v2862 + v2873)
    t3 = (v2900 + v2892)
    t4 = zext<?>(v2910)
    t5 = zext<?>(v2952)
    t6 = zext<?>(v2957)
    t7 = zext<?>(v2960)
    t8 = zext<?>(v3020)
    t9 = (v3036 * v3021)
   t10 = (v2980 * v3087)
   t11 = (v3214 & v3212)
   t12 = (v3223 & v3212)
   t13 = (v3239 >> 0x2a)
   t14 = zext<?>(v3256)
   t15 = (v3257 << 0x2a)
   t16 = (v3225 - v3204)
   t17 = (v3272 + v3265)
   t18 = (v3363 - v2805)
   t19 = (v3365 - v3294)
   t20 = (v3381 + v3373)
   t21 = (v3294 + v2805)
   t22 = (v3501 & v3212)
   t23 = zext<?>(v3533)
   t24 = (v3534 << 0x2a)
   t25 = (v3509 - v3473)
   t26 = (v3549 + v3542)
   t27 = zext<?>(v3600)
   t28 = zext<?>(v3608)
   t29 = zext<?>(v3616)
   t30 = zext<?>(v3648)
   t31 = concat(extract<63:16>(v3649), extract<15:0>(v3648))
   t32 = zext<?>(v3695)
   t33 = zext<?>(v3704)
   t34 = zext<?>(v3712)
   t35 = (v3742 - v2805)
   t36 = (v3752 - v3733)
   t37 = (v3762 + v3754)
   t38 = (v3733 + v2873)
   t39 = (v3780 + v3772)
   t40 = (v3790 * v3191)
   t41 = zext<?>(v3807)
   t42 = (v3764 * v3808)
   t43 = (v3782 + v3815)
   t44 = (v4040 * v3074)
   t45 = (v3744 - v4179)
   t46 = (v4194 + v4186)
   t47 = (v4196 * v3808)
   t48 = (v2805 - v4059)
   t49 = (v4208 + v4179)
   t50 = (v4216 + v4204)
   t51 = (v4224 - v4232)
   t52 = (v4274 + v4266)
   t53 = (v5316 ^ v5312)
   t54 = (v5318 * v5312)
   t55 = (v5329 >> 0x3c)
   t56 = (v5338 >> 0x20)
   t57 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t58 = (v5347 ^ v5325)
   t59 = (v5364 * v5312)
   t60 = (v5377 ^ v5375)
   t61 = (v5379 * v5375)
   t62 = (v5390 >> 0x3c)
   t63 = (v5399 >> 0x20)
   t64 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t65 = (v5408 ^ v5386)
   t66 = (v5415 * v5375)
   t67 = (v5371 ^ v5422)
   t68 = concat(0x0, ((v5452 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5456)
   t70 = (v5468 ^ v5466)
   t71 = (v5470 * v5466)
   t72 = (v5481 >> 0x3c)
   t73 = (v5490 >> 0x20)
   t74 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
   t75 = (v5499 ^ v5477)
   t76 = (v5506 * v5466)
   t77 = (v5513 ^ v5422)
   t78 = concat(0x0, ((v5539 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5543)
   t80 = (v5555 ^ v5553)
   t81 = (v5557 * v5553)
   t82 = (v5568 >> 0x3c)
   t83 = (v5577 >> 0x20)
   t84 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
   t85 = (v5586 ^ v5564)
   t86 = (v5621 * v5553)
   t87 = (v5628 ^ v5422)
   t88 = concat(0x0, ((v5647 == 1) ? 0x1 : 0x0))
   t89 = concat(extract<63:8>(v5660), (((v5539 == 1) ? 0x1 : 0x0) & ((v5452 == 1) ? 0x1 : 0x0)))
   t90 = zext<?>(v5677)
   t91 = (v5314 ^ v5700)
   t92 = (v5702 * v5700)
   t93 = (v5713 >> 0x3c)
   t94 = (v5722 >> 0x20)
   t95 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t96 = (v5731 ^ v5709)
   t97 = (v5738 * v5700)
   t98 = (v5745 ^ v5422)
   t99 = (v5775 - v5767)
  t100 = (v5785 + v5777)
  t101 = concat(extract<63:8>(v5969), 0x0)
  t102 = (v6383 & v6385)
  t103 = (v6387 + v6387)
  t104 = (v6402 + v6385)
  t105 = (v6404 - v6394)
  t106 = (v6424 & v6422)
  t107 = (v6412 & v6422)
  t108 = (v6440 >> 0x26)
  t109 = (v6385 >> 0x25)
  t110 = zext<?>(v6456)
  t111 = zext<?>(v6472)
  t112 = (v6414 & v6422)
  t113 = zext<?>(v6496)
  t114 = zext<?>(v6505)
  t115 = (v6506 << 0x26)
  t116 = (v6514 | v6481)
  t117 = (v6589 - v6521)
  t118 = (v6868 - v6521)
  t119 = (v6521 + v6864)
  t120 = (v6870 - v6864)
  t121 = (v6591 - v6900)
  t122 = (v6918 - v6878)
  t123 = (v7013 - v7006)
  t124 = (v7023 + v7015)
  t125 = zext<?>(v7035)
  t126 = concat(extract<63:8>(v7036), ~(extract<7:0>(v7033)))
  t127 = zext<?>(v7041)
  t128 = zext<?>(v7044)
  t129 = (v7045 | v7065)
  t130 = (v7083 * v7025)
  t131 = (v7096 + v7090)
  t132 = (v7338 - v7319)
  t133 = -(v7398)
  t134 = (v7420 * v7422)
  t135 = (v7424 + v7412)
  t136 = (v7398 * v7436)
  t137 = (v7622 * v7422)
  t138 = (v7659 + v7624)
  t139 = (v7748 * v7750)
  t140 = (v7789 - v6849)
  t141 = zext<?>(v7864)
  t142 = zext<?>(v7867)
  t143 = zext<?>(v7877)
  t144 = (v8330 + v5749)
  t145 = zext<?>(v8366)
  t146 = (v8338 >> 0x20)
  t147 = zext<?>(v8498)
  t148 = (v8857 - v8853)
  t149 = (v8853 ^ v9031)
  t150 = (v9035 * v9031)
  t151 = (v9046 >> 0x3c)
  t152 = (v9055 >> 0x20)
  t153 = (v9057 >> (zext<64>(extract<7:0>(v9048)) & 0x3f))
  t154 = (v9064 ^ v9042)
  t155 = (v9082 ^ v9080)
  t156 = (v9086 * v9080)
  t157 = (v9097 >> 0x3c)
  t158 = (v9106 >> 0x20)
  t159 = (v9108 >> (zext<64>(extract<7:0>(v9099)) & 0x3f))
  t160 = (v9078 * v9031)
  t161 = (v9115 ^ v9093)
  t162 = (v9126 * v9080)
  t163 = (v9133 ^ v9122)
  t164 = (v9144 ^ v9137)
  t165 = concat(0x0, ((v9158 == 0) ? 0x1 : 0x0))
  t166 = (v9175 ^ v9173)
  t167 = (v9188 * v9173)
  t168 = (v9199 >> 0x3c)
  t169 = (v9208 >> 0x20)
  t170 = (v9210 >> (zext<64>(extract<7:0>(v9201)) & 0x3f))
  t171 = (v9217 ^ v9195)
  t172 = (v9224 * v9173)
  t173 = (v9231 ^ v9122)
  t174 = (v9253 ^ v9235)
  t175 = concat(0x0, ((v9267 == 0) ? 0x1 : 0x0))
  t176 = (v9284 ^ v9282)
  t177 = (v9286 * v9282)
  t178 = (v9297 >> 0x3c)
  t179 = (v9306 >> 0x20)
  t180 = (v9308 >> (zext<64>(extract<7:0>(v9299)) & 0x3f))
  t181 = (v9315 ^ v9293)
  t182 = (v9322 * v9282)
  t183 = (v9329 ^ v9122)
  t184 = (v9340 ^ v9333)
  t185 = concat(0x0, ((v9354 == 0) ? 0x1 : 0x0))
  t186 = (v9367 | v9171)
  t187 = (v9280 | v9683)
  t188 = (v9748 | v9730)
  t189 = (v9762 * v9755)
  t190 = (v9808 + v9764)
  t191 = (v9818 * v7490)
  t192 = (v13122 >> 0x2)
  t193 = zext<?>(v13150)
  t194 = zext<?>(v13210)
  t195 = zext<?>(v13262)
  t196 = zext<?>(v13356)
  t197 = zext<?>(v13373)
  t198 = zext<?>(v13385)
  t199 = zext<?>(v13393)
  t200 = zext<?>(v13402)
  t201 = zext<?>(v13411)
  t202 = zext<?>(v13420)
  t203 = zext<?>(v13429)
  t204 = zext<?>(v13438)
  t205 = zext<?>(v13446)
  t206 = concat(extract<63:16>(v13288), extract<15:0>(v13210))
  t207 = zext<?>(v13488)
  t208 = zext<?>(v13491)
  t209 = zext<?>(v13499)
  t210 = concat(0x0, (((~(v13516) & ~(v13520)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v13545)
  t212 = concat(extract<63:16>(v13288), (extract<15:0>(v13210) + zext<?>(v13526)))
  t213 = zext<?>(v13556)
  t214 = zext<?>(v13565)
  t215 = zext<?>(v13573)
  t216 = zext<?>(v13576)
  t217 = (v13617 - v13312)
  t218 = (v13619 + v13610)
  t219 = (v13635 + v13627)
  t220 = concat(extract<63:8>(v13447), 0x1)
  t221 = (v14660 - v14658)
  t222 = (v14662 + v14683)
  t223 = (v14632 - v14658)
  t224 = (v14683 + v14703)
  t225 = (v14722 - v14699)
  t226 = (v14651 + v14658)
  t227 = (v14738 + v14699)
  t228 = (v14746 + v14754)
  t229 = zext<?>(v15165)
  t230 = zext<?>(v15173)
  t231 = zext<?>(v15198)
  t232 = zext<?>(v15209)
  t233 = zext<?>(v15410)
  t234 = zext<?>(v15457)
  t235 = zext<?>(v15472)
  t236 = concat(extract<63:16>(v16419), extract<15:0>(v13210))
  t237 = zext<?>(v16447)
  t238 = concat(extract<63:16>(v16448), extract<15:0>(v13210))
  t239 = zext<?>(v16588)
  t240 = zext<?>(v16601)
  t241 = zext<?>(v16622)
  t242 = zext<?>(v16630)
  t243 = zext<?>(v16633)
  t244 = concat(extract<63:16>(v16634), (extract<15:0>(v16633) + zext<?>(v16645)))
  t245 = concat(extract<63:16>(v16589), (extract<15:0>(v13210) + zext<?>(v16661)))
  t246 = zext<?>(v16675)
  t247 = (v16705 + v16697)
  t248 = (v16697 + v14703)
  t249 = (v16715 - v16725)
  t250 = (v16688 + v10200)
  t251 = (v16743 + v16737)
  t252 = (v16793 + v16739)
  t253 = zext<?>(v16937)
  t254 = (v17675 | v9153)
  t255 = (v17677 | v9349)
  t256 = concat(0x0, ((v17747 == 1) ? 0x1 : 0x0))
  t257 = (v17757 ^ v17753)
  t258 = (v17759 * v17753)
  t259 = (v17770 >> 0x3c)
  t260 = (v17779 >> 0x20)
  t261 = (v17781 >> (zext<64>(extract<7:0>(v17772)) & 0x3f))
  t262 = zext<?>(v17795)
  t263 = (v17788 ^ v17766)
  t264 = (v17803 * v17753)
  t265 = (v17810 ^ v9122)
  t266 = (v17832 - v17667)
  t267 = (v17834 - v17731)
  t268 = (v17890 + v17842)
  t269 = (v17892 * v17796)
  t270 = (v17731 + v17929)
  t271 = (v17933 + v17667)
  t272 = (v17951 - v17929)
  t273 = (v17967 - v17935)
  t274 = (v17959 - v17977)
  t275 = (v17989 + v17981)
  t276 = (v17935 + v10122)
  t277 = (v17999 + v17977)
  t278 = (v18007 + v18019)
  t279 = (v18048 - v17755)
  t280 = (v18076 * v18050)
  t281 = (v17755 + v18094)
  t282 = (v18410 - v18098)
  t283 = (v18444 + v18435)
  t284 = (v18460 - v18094)
  t285 = (v18442 + v18470)
  t286 = (v18462 - v18470)
  t287 = zext<?>(v18964)
  t288 = zext<?>(v18972)
  t289 = zext<?>(v18991)
  t290 = zext<?>(v19002)
  t291 = zext<?>(v19086)
  t292 = zext<?>(v19269)
  t293 = zext<?>(v19316)
  t294 = zext<?>(v19335)
  t295 = zext<?>(v19350)
  t296 = zext<?>(v19608)
  t297 = zext<?>(v20942)
  t298 = zext<?>(v21067)
  t299 = zext<?>(v21175)
  t300 = zext<?>(v21204)
  t301 = zext<?>(v21213)
  t302 = zext<?>(v21221)
  t303 = zext<?>(v21224)
  t304 = concat(0x0, (((~(v21252) & ~(v21256)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v21262)
  t306 = zext<?>(v21271)
  t307 = (v21272 << 0x1d)
  t308 = (v21248 | v21282)
  t309 = zext<?>(v21309)
  t310 = zext<?>(v21324)
  t311 = zext<?>(v21824)
  t312 = concat(extract<63:8>(v21822), 0x0)
  t313 = concat(extract<63:8>(v21825), 0x1)
  t314 = concat(extract<63:8>(v21825), (((~(v21870) & ~(v21874)) == 1) ? 0x1 : 0x0))
  t315 = concat(0x0, (((~(v21870) & ~(v21874)) == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, ((v22014 == 1) ? 0x1 : 0x0))
  t317 = concat(0x0, ((((~(v21252) & ~(v21256)) == 1) ? 0x1 : 0x0) & ((v22014 == 1) ? 0x1 : 0x0)))
  t318 = concat(0x0, (((~(v22029) & ~(v22033)) == 1) ? 0x1 : 0x0))
  t319 = concat(0x0, ((((~(v22029) & ~(v22033)) == 1) ? 0x1 : 0x0) | ((((~(v21252) & ~(v21256)) == 1) ? 0x1 : 0x0) & ((v22014 == 1) ? 0x1 : 0x0))))
  t320 = concat(0x0, ((((~(v21870) & ~(v21874)) == 1) ? 0x1 : 0x0) + zext<?>(v22144)))
  t321 = concat(0x0, (((((~(v21870) & ~(v21874)) == 1) ? 0x1 : 0x0) + zext<?>(v22144)) - ((((~(v22029) & ~(v22033)) == 1) ? 0x1 : 0x0) | ((((~(v21252) & ~(v21256)) == 1) ? 0x1 : 0x0) & ((v22014 == 1) ? 0x1 : 0x0)))))
  t322 = zext<?>(v22167)
  t323 = (v22168 << 0x3a)
  t324 = (v22179 & v22177)
  t325 = (v22181 | v22170)
  t326 = (v22317 * v22315)
  t327 = (v22319 - v22323)
  t328 = (v22339 - v22323)
  t329 = (v22343 - v22335)
  t330 = (v22359 + v22351)
  t331 = (v22371 + v22335)
  t332 = (v22383 * v22323)
  t333 = (v22323 + v22375)
  t334 = (v22385 - v22375)
  t335 = -(v22405)
  t336 = (v22389 + v22419)
  t337 = (v22397 - v22419)
  t338 = (v22407 - v22419)
  t339 = (v22431 * v22447)
  t340 = (v22423 + v22449)
  t341 = (v22439 - v22449)
  t342 = (v22471 + v22453)
  t343 = (v22595 * v22447)
  t344 = (v22579 + v22603)
  t345 = (v22587 - v22603)
  t346 = (v22623 + v22607)
  t347 = (v23284 - v23282)
  t348 = (v23286 + v23275)
  t349 = (v23302 - v23282)
  t350 = (v23312 * v23304)
  t351 = (v23294 - v23314)
  t352 = (v23326 + v23318)
  t353 = (v23282 + v23314)
  t354 = (v23304 - v23314)
  t355 = (v23340 + v23336)
  t356 = (v23348 - v23336)
  t357 = concat(extract<63:8>(v23336), 0x1)
  t358 = zext<?>(v23497)
  t359 = zext<?>(v23502)
  t360 = zext<?>(v23581)
  t361 = zext<?>(v23586)
  t362 = zext<?>(v23643)
  t363 = zext<?>(v23648)
  t364 = zext<?>(v23698)
  t365 = zext<?>(v23703)
  t366 = (v23721 + v17814)
  t367 = zext<?>(v23758)
  t368 = zext<?>(v23761)
  t369 = zext<?>(v23770)
  t370 = zext<?>(v23779)
  t371 = zext<?>(v23784)
  t372 = zext<?>(v23793)
  t373 = (v23729 >> 0x20)
  t374 = zext<?>(v23848)
  t375 = zext<?>(v23857)
  t376 = zext<?>(v23866)
  t377 = zext<?>(v23871)
  t378 = zext<?>(v23880)
  t379 = (v24108 * v23164)
  t380 = (v24098 - v24116)
  t381 = (v24128 + v24120)
  t382 = (v24160 + v24116)
  t383 = (v24168 + v24138)
  t384 = (v24186 + v24184)
  t385 = (v24188 + v18029)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2050)
  t394 = extract<55:48>(v2050)
  t395 = extract<47:40>(v2050)
  t396 = extract<39:32>(v2050)
  t397 = extract<31:24>(v2050)
  t398 = extract<23:16>(v2050)
  t399 = extract<15:8>(v2050)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2058)
  t408 = extract<55:48>(v2058)
  t409 = extract<47:40>(v2058)
  t410 = extract<39:32>(v2058)
  t411 = extract<31:24>(v2058)
  t412 = extract<23:16>(v2058)
  t413 = extract<15:8>(v2058)
  t414 = extract<63:56>(v2056)
  t415 = extract<55:48>(v2056)
  t416 = extract<47:40>(v2056)
  t417 = extract<39:32>(v2056)
  t418 = extract<31:24>(v2056)
  t419 = extract<23:16>(v2056)
  t420 = extract<15:8>(v2056)
  t421 = extract<63:56>(v2051)
  t422 = extract<55:48>(v2051)
  t423 = extract<47:40>(v2051)
  t424 = extract<39:32>(v2051)
  t425 = extract<31:24>(v2051)
  t426 = extract<23:16>(v2051)
  t427 = extract<15:8>(v2051)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2055)
  t436 = extract<55:48>(v2055)
  t437 = extract<47:40>(v2055)
  t438 = extract<39:32>(v2055)
  t439 = extract<31:24>(v2055)
  t440 = extract<23:16>(v2055)
  t441 = extract<15:8>(v2055)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v2403)
  t450 = extract<55:48>(v2403)
  t451 = extract<47:40>(v2403)
  t452 = extract<39:32>(v2403)
  t453 = extract<31:24>(v2403)
  t454 = extract<23:16>(v2403)
  t455 = extract<15:8>(v2403)
  t456 = extract<63:56>(v2059)
  t457 = extract<55:48>(v2059)
  t458 = extract<47:40>(v2059)
  t459 = extract<39:32>(v2059)
  t460 = extract<31:24>(v2059)
  t461 = extract<23:16>(v2059)
  t462 = extract<15:8>(v2059)
  t463 = extract<63:56>(v2049)
  t464 = extract<55:48>(v2049)
  t465 = extract<47:40>(v2049)
  t466 = extract<39:32>(v2049)
  t467 = extract<31:24>(v2049)
  t468 = extract<23:16>(v2049)
  t469 = extract<15:8>(v2049)
  t470 = extract<63:56>(v2792)
  t471 = extract<55:48>(v2792)
  t472 = extract<47:40>(v2792)
  t473 = extract<39:32>(v2792)
  t474 = extract<31:24>(v2792)
  t475 = extract<23:16>(v2792)
  t476 = extract<15:8>(v2792)
  t477 = extract<63:56>(v2873)
  t478 = extract<55:48>(v2873)
  t479 = extract<47:40>(v2873)
  t480 = extract<39:32>(v2873)
  t481 = extract<31:24>(v2873)
  t482 = extract<23:16>(v2873)
  t483 = extract<15:8>(v2873)
  t484 = (extract<31:0>(v2792) * 0x526979a7)
  t485 = extract<63:56>(v2911)
  t486 = extract<55:48>(v2911)
  t487 = extract<47:40>(v2911)
  t488 = extract<39:32>(v2911)
  t489 = extract<31:24>(v2910)
  t490 = extract<23:16>(v2910)
  t491 = extract<15:8>(v2910)
  t492 = (0x4b1e0847 * v2910)
  t493 = extract<31:0>((v2928 + v2953))
  t494 = (v2957 + 0xaf05a788)
  t495 = extract<63:56>(v3021)
  t496 = extract<55:48>(v3021)
  t497 = extract<47:40>(v3021)
  t498 = extract<39:32>(v3021)
  t499 = extract<31:24>(v3020)
  t500 = extract<23:16>(v3020)
  t501 = extract<15:8>(v3020)
  t502 = extract<63:56>(v3042)
  t503 = extract<55:48>(v3042)
  t504 = extract<47:40>(v3042)
  t505 = extract<39:32>(v3042)
  t506 = extract<31:24>(v3042)
  t507 = extract<23:16>(v3042)
  t508 = extract<15:8>(v3042)
  t509 = extract<63:56>(v3074)
  t510 = extract<55:48>(v3074)
  t511 = extract<47:40>(v3074)
  t512 = extract<39:32>(v3074)
  t513 = extract<31:24>(v3074)
  t514 = extract<23:16>(v3074)
  t515 = extract<15:8>(v3074)
  t516 = extract<63:56>(v3087)
  t517 = extract<55:48>(v3087)
  t518 = extract<47:40>(v3087)
  t519 = extract<39:32>(v3087)
  t520 = extract<31:24>(v3087)
  t521 = extract<23:16>(v3087)
  t522 = extract<15:8>(v3087)
  t523 = extract<63:56>(v3100)
  t524 = extract<55:48>(v3100)
  t525 = extract<47:40>(v3100)
  t526 = extract<39:32>(v3100)
  t527 = extract<31:24>(v3100)
  t528 = extract<23:16>(v3100)
  t529 = extract<15:8>(v3100)
  t530 = extract<63:56>(v3113)
  t531 = extract<55:48>(v3113)
  t532 = extract<47:40>(v3113)
  t533 = extract<39:32>(v3113)
  t534 = extract<31:24>(v3113)
  t535 = extract<23:16>(v3113)
  t536 = extract<15:8>(v3113)
  t537 = extract<63:56>(v3165)
  t538 = extract<55:48>(v3165)
  t539 = extract<47:40>(v3165)
  t540 = extract<39:32>(v3165)
  t541 = extract<31:24>(v3165)
  t542 = extract<23:16>(v3165)
  t543 = extract<15:8>(v3165)
  t544 = extract<63:56>(v3178)
  t545 = extract<55:48>(v3178)
  t546 = extract<47:40>(v3178)
  t547 = extract<39:32>(v3178)
  t548 = extract<31:24>(v3178)
  t549 = extract<23:16>(v3178)
  t550 = extract<15:8>(v3178)
  t551 = extract<63:56>(v3191)
  t552 = extract<55:48>(v3191)
  t553 = extract<47:40>(v3191)
  t554 = extract<39:32>(v3191)
  t555 = extract<31:24>(v3191)
  t556 = extract<23:16>(v3191)
  t557 = extract<15:8>(v3191)
  t558 = extract<31:0>(v3241)
  t559 = (extract<31:0>(v3241) + zext<?>(v3527))
  t560 = (v2910 & 0x1ffff)
  t561 = (v2910 >> 0x11)
  t562 = extract<31:0>(v3687)
  t563 = (v3695 << 0x11)
  t564 = (v3704 | v3616)
  t565 = extract<63:56>(v3713)
  t566 = extract<55:48>(v3713)
  t567 = extract<47:40>(v3713)
  t568 = extract<39:32>(v3713)
  t569 = extract<31:24>(v3712)
  t570 = extract<23:16>(v3712)
  t571 = extract<15:8>(v3712)
  t572 = extract<63:56>(v3792)
  t573 = extract<55:48>(v3792)
  t574 = extract<47:40>(v3792)
  t575 = extract<39:32>(v3792)
  t576 = extract<31:24>(v3792)
  t577 = extract<23:16>(v3792)
  t578 = extract<15:8>(v3792)
  t579 = (extract<31:0>(v3792) & 0x1)
  t580 = extract<63:56>(v4042)
  t581 = extract<55:48>(v4042)
  t582 = extract<47:40>(v4042)
  t583 = extract<39:32>(v4042)
  t584 = extract<31:24>(v4042)
  t585 = extract<23:16>(v4042)
  t586 = extract<15:8>(v4042)
  t587 = (v5430 - v5437)
  t588 = extract<31:0>(v5454)
  t589 = ((v5452 == 1) ? 0x1 : 0x0)
  t590 = (v5517 - v5524)
  t591 = extract<31:0>(v5541)
  t592 = extract<63:56>(v5606)
  t593 = extract<55:48>(v5606)
  t594 = extract<47:40>(v5606)
  t595 = extract<39:32>(v5606)
  t596 = extract<31:24>(v5606)
  t597 = extract<23:16>(v5606)
  t598 = extract<15:8>(v5606)
  t599 = (v5632 - v5639)
  t600 = ((v5647 == 1) ? 0x1 : 0x0)
  t601 = extract<31:0>(v5651)
  t602 = (((v5539 == 1) ? 0x1 : 0x0) & ((v5452 == 1) ? 0x1 : 0x0))
  t603 = zext<?>(v5676)
  t604 = extract<63:56>(v5749)
  t605 = extract<55:48>(v5749)
  t606 = extract<47:40>(v5749)
  t607 = extract<39:32>(v5749)
  t608 = extract<31:24>(v5749)
  t609 = extract<23:16>(v5749)
  t610 = extract<15:8>(v5749)
  t611 = (extract<31:0>(v6449) & 0x37edeab)
  t612 = (v6433 - v6426)
  t613 = (extract<31:0>(v6442) + zext<?>(v6466))
  t614 = (v6433 - v6481)
  t615 = (v6472 - (v6456 + zext<?>(v6490)))
  t616 = (v6496 + 0x3bf6f55)
  t617 = extract<63:56>(v6849)
  t618 = extract<55:48>(v6849)
  t619 = extract<47:40>(v6849)
  t620 = extract<39:32>(v6849)
  t621 = extract<31:24>(v6849)
  t622 = extract<23:16>(v6849)
  t623 = extract<15:8>(v6849)
  t624 = extract<63:56>(v6970)
  t625 = extract<55:48>(v6970)
  t626 = extract<47:40>(v6970)
  t627 = extract<39:32>(v6970)
  t628 = extract<31:24>(v6970)
  t629 = extract<23:16>(v6970)
  t630 = extract<15:8>(v6970)
  t631 = extract<31:0>(v7033)
  t632 = ~(extract<7:0>(v7033))
  t633 = zext<?>(v7040)
  t634 = (v7041 & 0x1)
  t635 = extract<63:56>(v7104)
  t636 = extract<55:48>(v7104)
  t637 = extract<47:40>(v7104)
  t638 = extract<39:32>(v7104)
  t639 = extract<31:24>(v7104)
  t640 = extract<23:16>(v7104)
  t641 = extract<15:8>(v7104)
  t642 = extract<63:56>(v7205)
  t643 = extract<55:48>(v7205)
  t644 = extract<47:40>(v7205)
  t645 = extract<39:32>(v7205)
  t646 = extract<31:24>(v7205)
  t647 = extract<23:16>(v7205)
  t648 = extract<15:8>(v7205)
  t649 = extract<63:56>(v7319)
  t650 = extract<55:48>(v7319)
  t651 = extract<47:40>(v7319)
  t652 = extract<39:32>(v7319)
  t653 = extract<31:24>(v7319)
  t654 = extract<23:16>(v7319)
  t655 = extract<15:8>(v7319)
  t656 = extract<63:56>(v7490)
  t657 = extract<55:48>(v7490)
  t658 = extract<47:40>(v7490)
  t659 = extract<39:32>(v7490)
  t660 = extract<31:24>(v7490)
  t661 = extract<23:16>(v7490)
  t662 = extract<15:8>(v7490)
  t663 = extract<63:56>(v7663)
  t664 = extract<55:48>(v7663)
  t665 = extract<47:40>(v7663)
  t666 = extract<39:32>(v7663)
  t667 = extract<31:24>(v7663)
  t668 = extract<23:16>(v7663)
  t669 = extract<15:8>(v7663)
  t670 = extract<63:56>(v7733)
  t671 = extract<55:48>(v7733)
  t672 = extract<47:40>(v7733)
  t673 = extract<39:32>(v7733)
  t674 = extract<31:24>(v7733)
  t675 = extract<23:16>(v7733)
  t676 = extract<15:8>(v7733)
  t677 = extract<63:56>(v7760)
  t678 = extract<55:48>(v7760)
  t679 = extract<47:40>(v7760)
  t680 = extract<39:32>(v7760)
  t681 = extract<31:24>(v7760)
  t682 = extract<23:16>(v7760)
  t683 = extract<15:8>(v7760)
  t684 = extract<63:56>(v7845)
  t685 = extract<55:48>(v7845)
  t686 = extract<47:40>(v7845)
  t687 = extract<39:32>(v7845)
  t688 = extract<31:24>(v7845)
  t689 = extract<23:16>(v7845)
  t690 = extract<15:8>(v7845)
  t691 = (v7864 & extract<31:0>(v5651))
  t692 = extract<31:0>((v8338 + v8364))
  t693 = (extract<31:0>(v8491) - 0x46a298bf)
  t694 = extract<63:56>(v8824)
  t695 = extract<55:48>(v8824)
  t696 = extract<47:40>(v8824)
  t697 = extract<39:32>(v8824)
  t698 = extract<31:24>(v8824)
  t699 = extract<23:16>(v8824)
  t700 = extract<15:8>(v8824)
  t701 = extract<63:56>(v9153)
  t702 = extract<55:48>(v9153)
  t703 = extract<47:40>(v9153)
  t704 = extract<39:32>(v9153)
  t705 = extract<31:24>(v9153)
  t706 = extract<23:16>(v9153)
  t707 = extract<15:8>(v9153)
  t708 = extract<63:56>(v9084)
  t709 = extract<55:48>(v9084)
  t710 = extract<47:40>(v9084)
  t711 = extract<39:32>(v9084)
  t712 = extract<31:24>(v9084)
  t713 = extract<23:16>(v9084)
  t714 = extract<15:8>(v9084)
  t715 = extract<63:56>(v9122)
  t716 = extract<55:48>(v9122)
  t717 = extract<47:40>(v9122)
  t718 = extract<39:32>(v9122)
  t719 = extract<31:24>(v9122)
  t720 = extract<23:16>(v9122)
  t721 = extract<15:8>(v9122)
  t722 = extract<63:56>(v9262)
  t723 = extract<55:48>(v9262)
  t724 = extract<47:40>(v9262)
  t725 = extract<39:32>(v9262)
  t726 = extract<31:24>(v9262)
  t727 = extract<23:16>(v9262)
  t728 = extract<15:8>(v9262)
  t729 = extract<63:56>(v9349)
  t730 = extract<55:48>(v9349)
  t731 = extract<47:40>(v9349)
  t732 = extract<39:32>(v9349)
  t733 = extract<31:24>(v9349)
  t734 = extract<23:16>(v9349)
  t735 = extract<15:8>(v9349)
  t736 = extract<63:56>(v9882)
  t737 = extract<55:48>(v9882)
  t738 = extract<47:40>(v9882)
  t739 = extract<39:32>(v9882)
  t740 = extract<31:24>(v9882)
  t741 = extract<23:16>(v9882)
  t742 = extract<15:8>(v9882)
  t743 = extract<63:56>(v10135)
  t744 = extract<55:48>(v10135)
  t745 = extract<47:40>(v10135)
  t746 = extract<39:32>(v10135)
  t747 = extract<31:24>(v10135)
  t748 = extract<23:16>(v10135)
  t749 = extract<15:8>(v10135)
  t750 = extract<63:56>(v10148)
  t751 = extract<55:48>(v10148)
  t752 = extract<47:40>(v10148)
  t753 = extract<39:32>(v10148)
  t754 = extract<31:24>(v10148)
  t755 = extract<23:16>(v10148)
  t756 = extract<15:8>(v10148)
  t757 = extract<63:56>(v10200)
  t758 = extract<55:48>(v10200)
  t759 = extract<47:40>(v10200)
  t760 = extract<39:32>(v10200)
  t761 = extract<31:24>(v10200)
  t762 = extract<23:16>(v10200)
  t763 = extract<15:8>(v10200)
  t764 = extract<63:56>(v10226)
  t765 = extract<55:48>(v10226)
  t766 = extract<47:40>(v10226)
  t767 = extract<39:32>(v10226)
  t768 = extract<31:24>(v10226)
  t769 = extract<23:16>(v10226)
  t770 = extract<15:8>(v10226)
  t771 = extract<63:56>(v10239)
  t772 = extract<55:48>(v10239)
  t773 = extract<47:40>(v10239)
  t774 = extract<39:32>(v10239)
  t775 = extract<31:24>(v10239)
  t776 = extract<23:16>(v10239)
  t777 = extract<15:8>(v10239)
  t778 = extract<63:56>(v10252)
  t779 = extract<55:48>(v10252)
  t780 = extract<47:40>(v10252)
  t781 = extract<39:32>(v10252)
  t782 = extract<31:24>(v10252)
  t783 = extract<23:16>(v10252)
  t784 = extract<15:8>(v10252)
  t785 = (extract<31:0>(v13124) * 0xff06ff1f)
  t786 = (v13150 >> 0x11)
  t787 = extract<63:56>(v13211)
  t788 = extract<55:48>(v13211)
  t789 = extract<47:40>(v13211)
  t790 = extract<39:32>(v13211)
  t791 = extract<31:24>(v13210)
  t792 = extract<23:16>(v13210)
  t793 = extract<15:8>(v13210)
  t794 = extract<63:56>(v13151)
  t795 = extract<55:48>(v13151)
  t796 = extract<47:40>(v13151)
  t797 = extract<39:32>(v13151)
  t798 = extract<31:24>(v13150)
  t799 = extract<23:16>(v13150)
  t800 = extract<15:8>(v13150)
  t801 = (v13150 >> 0x10)
  t802 = extract<31:24>(v13262)
  t803 = extract<23:16>(v13262)
  t804 = extract<15:8>(v13262)
  t805 = (v13150 & 0x1ffff)
  t806 = extract<31:24>(v13356)
  t807 = extract<23:16>(v13356)
  t808 = extract<15:8>(v13356)
  t809 = (v13150 & 0x3e3c)
  t810 = (v13385 + v13385)
  t811 = (0x3e3c + v13150)
  t812 = -(v13393)
  t813 = (v13411 + v13150)
  t814 = (v13420 + 0x3e3c)
  t815 = (v13402 & 0x1ffff)
  t816 = extract<31:0>(v13480)
  t817 = (v13488 & 0x3efc)
  t818 = (v13429 & 0x1ffff)
  t819 = (v13499 - v13446)
  t820 = (v13446 - v13438)
  t821 = extract<31:0>((v13522 + (v13492 * 0x2)))
  t822 = (extract<31:0>(v13548) - v13545)
  t823 = (v13556 << 0x11)
  t824 = extract<31:0>((v13566 + v13500))
  t825 = (v13573 + 0x7df80000)
  t826 = extract<31:24>(v13576)
  t827 = extract<23:16>(v13576)
  t828 = extract<15:8>(v13576)
  t829 = extract<63:56>(v13647)
  t830 = extract<55:48>(v13647)
  t831 = extract<47:40>(v13647)
  t832 = extract<39:32>(v13647)
  t833 = extract<31:24>(v13647)
  t834 = extract<23:16>(v13647)
  t835 = extract<15:8>(v13647)
  t836 = extract<63:56>(v14662)
  t837 = extract<55:48>(v14662)
  t838 = extract<47:40>(v14662)
  t839 = extract<39:32>(v14662)
  t840 = extract<31:24>(v14662)
  t841 = extract<23:16>(v14662)
  t842 = extract<15:8>(v14662)
  t843 = extract<63:56>(v14703)
  t844 = extract<55:48>(v14703)
  t845 = extract<47:40>(v14703)
  t846 = extract<39:32>(v14703)
  t847 = extract<31:24>(v14703)
  t848 = extract<23:16>(v14703)
  t849 = extract<15:8>(v14703)
  t850 = extract<63:56>(v14758)
  t851 = extract<55:48>(v14758)
  t852 = extract<47:40>(v14758)
  t853 = extract<39:32>(v14758)
  t854 = extract<31:24>(v14758)
  t855 = extract<23:16>(v14758)
  t856 = extract<15:8>(v14758)
  t857 = (v13150 & 0x7fffde26)
  t858 = (v15165 + v15165)
  t859 = (v13150 + 0x1de26)
  t860 = (v15198 - v15173)
  t861 = extract<63:56>(v15210)
  t862 = extract<55:48>(v15210)
  t863 = extract<47:40>(v15210)
  t864 = extract<39:32>(v15210)
  t865 = extract<31:24>(v15209)
  t866 = extract<23:16>(v15209)
  t867 = extract<15:8>(v15209)
  t868 = extract<31:24>(v15410)
  t869 = extract<23:16>(v15410)
  t870 = extract<15:8>(v15410)
  t871 = extract<31:24>(v15457)
  t872 = extract<23:16>(v15457)
  t873 = extract<15:8>(v15457)
  t874 = (v15198 & 0x1ffff)
  t875 = extract<31:24>(v15472)
  t876 = extract<23:16>(v15472)
  t877 = extract<15:8>(v15472)
  t878 = extract<31:0>(v16437)
  t879 = extract<31:0>(v16466)
  t880 = (v15209 & 0x1ffff)
  t881 = extract<63:56>(v16602)
  t882 = extract<55:48>(v16602)
  t883 = extract<47:40>(v16602)
  t884 = extract<39:32>(v16602)
  t885 = extract<31:24>(v16601)
  t886 = extract<23:16>(v16601)
  t887 = extract<15:8>(v16601)
  t888 = (v15457 >> 0x10)
  t889 = extract<31:0>((v16623 + (v16589 * 0x2)))
  t890 = (v16630 & 0x50bb)
  t891 = (v15472 - v16601)
  t892 = (v15472 - v15457)
  t893 = (extract<31:0>(v16667) - extract<31:0>(v16651))
  t894 = extract<63:56>(v16801)
  t895 = extract<55:48>(v16801)
  t896 = extract<47:40>(v16801)
  t897 = extract<39:32>(v16801)
  t898 = extract<31:24>(v16801)
  t899 = extract<23:16>(v16801)
  t900 = extract<15:8>(v16801)
  t901 = (v16675 << 0x11)
  t902 = extract<63:56>(v16938)
  t903 = extract<55:48>(v16938)
  t904 = extract<47:40>(v16938)
  t905 = extract<39:32>(v16938)
  t906 = extract<31:24>(v16937)
  t907 = extract<23:16>(v16937)
  t908 = extract<15:8>(v16937)
  t909 = (extract<31:0>(v17751) & 0x1)
  t910 = extract<63:56>(v17814)
  t911 = extract<55:48>(v17814)
  t912 = extract<47:40>(v17814)
  t913 = extract<39:32>(v17814)
  t914 = extract<31:24>(v17814)
  t915 = extract<23:16>(v17814)
  t916 = extract<15:8>(v17814)
  t917 = extract<63:56>(v17796)
  t918 = extract<55:48>(v17796)
  t919 = extract<47:40>(v17796)
  t920 = extract<39:32>(v17796)
  t921 = extract<31:24>(v17795)
  t922 = extract<23:16>(v17795)
  t923 = extract<15:8>(v17795)
  t924 = extract<63:56>(v18029)
  t925 = extract<55:48>(v18029)
  t926 = extract<47:40>(v18029)
  t927 = extract<39:32>(v18029)
  t928 = extract<31:24>(v18029)
  t929 = extract<23:16>(v18029)
  t930 = extract<15:8>(v18029)
  t931 = extract<63:56>(v18076)
  t932 = extract<55:48>(v18076)
  t933 = extract<47:40>(v18076)
  t934 = extract<39:32>(v18076)
  t935 = extract<63:56>(v18494)
  t936 = extract<55:48>(v18494)
  t937 = extract<47:40>(v18494)
  t938 = extract<39:32>(v18494)
  t939 = extract<31:24>(v18494)
  t940 = extract<23:16>(v18494)
  t941 = extract<15:8>(v18494)
  t942 = (v13150 & 0xbbde26)
  t943 = (v18964 + v18964)
  t944 = (v13150 + 0x10bbde26)
  t945 = (v18991 - v18972)
  t946 = (v13150 & 0x1fffffff)
  t947 = extract<31:24>(v19086)
  t948 = extract<23:16>(v19086)
  t949 = extract<15:8>(v19086)
  t950 = extract<31:24>(v19269)
  t951 = extract<23:16>(v19269)
  t952 = extract<15:8>(v19269)
  t953 = extract<63:56>(v19317)
  t954 = extract<55:48>(v19317)
  t955 = extract<47:40>(v19317)
  t956 = extract<39:32>(v19317)
  t957 = extract<31:24>(v19316)
  t958 = extract<23:16>(v19316)
  t959 = extract<15:8>(v19316)
  t960 = (v18991 & 0x1fffffff)
  t961 = extract<31:24>(v19335)
  t962 = extract<23:16>(v19335)
  t963 = extract<15:8>(v19335)
  t964 = (v19002 & 0x1fffffff)
  t965 = extract<63:56>(v19351)
  t966 = extract<55:48>(v19351)
  t967 = extract<47:40>(v19351)
  t968 = extract<39:32>(v19351)
  t969 = extract<31:24>(v19350)
  t970 = extract<23:16>(v19350)
  t971 = extract<15:8>(v19350)
  t972 = (v13150 >> 0x1d)
  t973 = extract<63:56>(v19609)
  t974 = extract<55:48>(v19609)
  t975 = extract<47:40>(v19609)
  t976 = extract<39:32>(v19609)
  t977 = extract<31:24>(v19608)
  t978 = extract<23:16>(v19608)
  t979 = extract<15:8>(v19608)
  t980 = (v19608 & 0x1fffffff)
  t981 = extract<31:24>(v20942)
  t982 = extract<23:16>(v20942)
  t983 = extract<15:8>(v20942)
  t984 = extract<7:0>(v20942)
  t985 = (v13150 >> 0x1c)
  t986 = extract<31:24>(v21175)
  t987 = extract<23:16>(v21175)
  t988 = extract<15:8>(v21175)
  t989 = (v19335 - v19316)
  t990 = ((v19608 + 0x2) + zext<?>(v21196))
  t991 = (v19316 >> 0x1c)
  t992 = extract<31:0>((v21214 + (v21165 * 0x2)))
  t993 = (v21221 & 0x5)
  t994 = extract<31:24>(v21224)
  t995 = extract<23:16>(v21224)
  t996 = extract<15:8>(v21224)
  t997 = (v19350 - v19335)
  t998 = (v21204 - extract<31:0>(v21258))
  t999 = (v21262 - v21224)
  t1000 = extract<63:56>(v21289)
  t1001 = extract<55:48>(v21289)
  t1002 = extract<47:40>(v21289)
  t1003 = extract<39:32>(v21289)
  t1004 = extract<31:24>(v21289)
  t1005 = extract<23:16>(v21289)
  t1006 = extract<15:8>(v21289)
  t1007 = (v21204 & 0x1fffffff)
  t1008 = extract<31:24>(v21309)
  t1009 = extract<23:16>(v21309)
  t1010 = extract<15:8>(v21309)
  t1011 = (v21271 & 0x1fffffff)
  t1012 = extract<31:24>(v21324)
  t1013 = extract<23:16>(v21324)
  t1014 = extract<15:8>(v21324)
  t1015 = extract<31:0>((0x50ba0000 + (v21822 + v21820)))
  t1016 = extract<31:24>((0x50ba0000 + (v21822 + v21820)))
  t1017 = extract<23:16>((0x50ba0000 + (v21822 + v21820)))
  t1018 = extract<15:8>((0x50ba0000 + (v21822 + v21820)))
  t1019 = (v19608 - v20942)
  t1020 = extract<31:24>((v21224 + extract<31:0>(v21258)))
  t1021 = extract<23:16>((v21224 + extract<31:0>(v21258)))
  t1022 = extract<15:8>((v21224 + extract<31:0>(v21258)))
  t1023 = (v21224 + extract<31:0>(v21258))
  t1024 = (v21324 - v21309)
  t1025 = (v21309 - v21175)
  t1026 = (((((~(v21870) & ~(v21874)) == 1) ? 0x1 : 0x0) + zext<?>(v22144)) - ((((~(v22029) & ~(v22033)) == 1) ? 0x1 : 0x0) | ((((~(v21252) & ~(v21256)) == 1) ? 0x1 : 0x0) & ((v22014 == 1) ? 0x1 : 0x0))))
  t1027 = zext<?>(v22166)
  t1028 = extract<63:56>(v22960)
  t1029 = extract<55:48>(v22960)
  t1030 = extract<47:40>(v22960)
  t1031 = extract<39:32>(v22960)
  t1032 = extract<31:24>(v22960)
  t1033 = extract<23:16>(v22960)
  t1034 = extract<15:8>(v22960)
  t1035 = extract<63:56>(v22973)
  t1036 = extract<55:48>(v22973)
  t1037 = extract<47:40>(v22973)
  t1038 = extract<39:32>(v22973)
  t1039 = extract<31:24>(v22973)
  t1040 = extract<23:16>(v22973)
  t1041 = extract<15:8>(v22973)
  t1042 = extract<63:56>(v22475)
  t1043 = extract<55:48>(v22475)
  t1044 = extract<47:40>(v22475)
  t1045 = extract<39:32>(v22475)
  t1046 = extract<31:24>(v22475)
  t1047 = extract<23:16>(v22475)
  t1048 = extract<15:8>(v22475)
  t1049 = extract<63:56>(v22997)
  t1050 = extract<55:48>(v22997)
  t1051 = extract<47:40>(v22997)
  t1052 = extract<39:32>(v22997)
  t1053 = extract<31:24>(v22997)
  t1054 = extract<23:16>(v22997)
  t1055 = extract<15:8>(v22997)
  t1056 = extract<63:56>(v22627)
  t1057 = extract<55:48>(v22627)
  t1058 = extract<47:40>(v22627)
  t1059 = extract<39:32>(v22627)
  t1060 = extract<31:24>(v22627)
  t1061 = extract<23:16>(v22627)
  t1062 = extract<15:8>(v22627)
  t1063 = extract<63:56>(v23376)
  t1064 = extract<55:48>(v23376)
  t1065 = extract<47:40>(v23376)
  t1066 = extract<39:32>(v23376)
  t1067 = extract<31:24>(v23376)
  t1068 = extract<23:16>(v23376)
  t1069 = extract<15:8>(v23376)
  t1070 = (0xcb9acd46 * v17795)
  t1071 = (v23497 + 0xd8c36414)
  t1072 = extract<31:24>(v23502)
  t1073 = extract<23:16>(v23502)
  t1074 = extract<15:8>(v23502)
  t1075 = (0x869822eb * v17795)
  t1076 = (v23581 + 0x5d6a7272)
  t1077 = extract<31:24>(v23586)
  t1078 = extract<23:16>(v23586)
  t1079 = extract<15:8>(v23586)
  t1080 = extract<7:0>(v23586)
  t1081 = (0x1222aebd * v17795)
  t1082 = (v23643 + 0xbf2e1542)
  t1083 = extract<31:24>(v23648)
  t1084 = extract<23:16>(v23648)
  t1085 = extract<15:8>(v23648)
  t1086 = extract<7:0>(v23648)
  t1087 = (0x4e530772 * v17795)
  t1088 = (v23698 + 0xc149b739)
  t1089 = extract<31:24>(v23703)
  t1090 = extract<23:16>(v23703)
  t1091 = extract<15:8>(v23703)
  t1092 = extract<7:0>(v23703)
  t1093 = extract<31:0>(v23729)
  t1094 = (v23758 - 0xe4cb1b0d)
  t1095 = (v23761 - 0x5e2eddd0)
  t1096 = (v23770 * v17795)
  t1097 = (v23779 + 0x5e2eddd0)
  t1098 = (v23784 + 0xe4cb1b0d)
  t1099 = extract<31:24>(v23793)
  t1100 = extract<23:16>(v23793)
  t1101 = extract<15:8>(v23793)
  t1102 = extract<7:0>(v23793)
  t1103 = (extract<31:0>(v23841) - 0x7ef4d9a3)
  t1104 = (v23848 - 0x7917ed01)
  t1105 = (v23857 * v17795)
  t1106 = (v23866 + 0x7917ed01)
  t1107 = (v23871 + 0x7ef4d9a3)
  t1108 = extract<31:24>(v23880)
  t1109 = extract<23:16>(v23880)
  t1110 = extract<15:8>(v23880)
  t1111 = extract<7:0>(v23880)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f8d9a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d8813: mov rbp, rsp
    rbp = v2770;

    // 0x1428d881d: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1428d882c: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1428d8834: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1428d8867: mov rsi, rcx
    rsi = v2856;

    // 0x1428d887e: mov rcx, r9
    rcx = v2805;

    // 0x1428d8881: sub rcx, r10
    rcx = t1;

    // 0x1428d8888: add rdx, rcx
    rdx = t2;

    // 0x1428d8895: add rax, rdx
    rax = t3;

    // 0x1428d8898: imul ecx, edi, 0x526979a7
    rcx = t4;

    // 0x1428d88bc: imul r8d, ecx
    r8 = t5;

    // 0x1428d88c0: lea edx, [rdi + r8]
    rdx = t6;

    // 0x1428d88c4: add edx, 0xaf05a788
    rdx = t7;

    // 0x1428d8901: rol edx, 0x1e
    rdx = t8;

    // 0x1428d8915: imul r8, rdx
    r8 = t9;

    // 0x1428d8919: add r8, qword ptr [r12 + 0x108]
    r8 = v3038;

    // 0x1428d8928: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1428d8933: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1428d893c: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1428d8945: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1428d8951: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1428d895d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428d896c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1428d8987: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1428d8996: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1428d89a5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1428d89b1: mov rcx, r10
    rcx = v2869;

    // 0x1428d89b8: imul r13, r8
    r13 = t10;

    // 0x1428d89c6: mov rbx, r13
    rbx = v3208;

    // 0x1428d89c9: and rbx, rax
    rbx = t11;

    // 0x1428d89cc: lea r10, [r11 + r13]
    r10 = v3208;

    // 0x1428d89d0: and r10, rax
    r10 = t12;

    // 0x1428d89d7: mov r8, r13
    r8 = v3208;

    // 0x1428d89da: shr r8, 0x2a
    r8 = t13;

    // 0x1428d89e1: adc r11d, r8d
    r11 = t14;

    // 0x1428d89e4: shl r11, 0x2a
    r11 = t15;

    // 0x1428d89e8: sub r10, rcx
    r10 = t16;

    // 0x1428d89eb: add r10, r11
    r10 = t17;

    // 0x1428d8a27: mov r15, r14
    r15 = v2807;

    // 0x1428d8a34: mov rbx, rcx
    rbx = v3204;

    // 0x1428d8a37: sub rbx, r9
    rbx = t18;

    // 0x1428d8a3a: sub rbx, r11
    rbx = t19;

    // 0x1428d8a47: add r14, rbx
    r14 = t20;

    // 0x1428d8a5b: mov rcx, r15
    rcx = v3348;

    // 0x1428d8a68: sub rbx, r14
    rbx = v3417;

    // 0x1428d8a78: add r11, r9
    r11 = t21;

    // 0x1428d8a7b: add r11, r14
    r11 = v3443;

    // 0x1428d8a82: mov rdi, rsi
    rdi = v2858;

    // 0x1428d8a85: add r11, r15
    r11 = v3451;

    // 0x1428d8aa5: mov r11, rdx
    r11 = v3479;

    // 0x1428d8aab: add r13, rdx
    r13 = v3208;

    // 0x1428d8aae: and r13, rax
    r13 = t22;

    // 0x1428d8ab1: mov rax, rdx
    rax = v3479;

    // 0x1428d8abb: adc eax, r8d
    rax = t23;

    // 0x1428d8abe: shl rax, 0x2a
    rax = t24;

    // 0x1428d8ac2: sub r13, rsi
    r13 = t25;

    // 0x1428d8ac5: add r13, rax
    r13 = t26;

    // 0x1428d8acb: mov rdx, qword ptr [rbp - 8]
    rdx = v2911;

    // 0x1428d8ad2: lea eax, [r10 + rdx]
    rax = t4;

    // 0x1428d8ad6: mov ebx, eax
    rbx = t4;

    // 0x1428d8ad8: sub eax, r8d
    rax = t4;

    // 0x1428d8adb: sub eax, r8d
    rax = t4;

    // 0x1428d8ae4: mov r14d, edx
    r14 = t4;

    // 0x1428d8ae7: and r14d, r11d
    r14 = t27;

    // 0x1428d8aea: and ebx, r11d
    rbx = t28;

    // 0x1428d8aed: and eax, r11d
    rax = t29;

    // 0x1428d8af8: mov r13, rdi
    r13 = v3463;

    // 0x1428d8aff: shr edx, 0x11
    rdx = t30;

    // 0x1428d8b10: adc dx, r10w
    rdx = t31;

    // 0x1428d8b14: sub edx, r8d
    rdx = t32;

    // 0x1428d8b17: shl edx, 0x11
    rdx = t33;

    // 0x1428d8b1a: or edx, eax
    rdx = t34;

    // 0x1428d8b34: mov r14, r8
    r14 = v3740;

    // 0x1428d8b37: sub r14, r9
    r14 = t35;

    // 0x1428d8b3a: mov r10, r14
    r10 = v3744;

    // 0x1428d8b3d: sub r10, rax
    r10 = t36;

    // 0x1428d8b4a: add r11, r10
    r11 = t37;

    // 0x1428d8b4d: add rax, qword ptr [rbp - 0x28]
    rax = t38;

    // 0x1428d8b5b: add rdi, rax
    rdi = t39;

    // 0x1428d8b68: imul r15, qword ptr [rbp - 0x30]
    r15 = t40;

    // 0x1428d8b71: and r15d, 1
    r15 = t41;

    // 0x1428d8b75: imul r11, r15
    r11 = t42;

    // 0x1428d8b79: add rdi, r11
    rdi = t43;

    // 0x1428d8b86: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3479;

    // 0x1428d8b8a: mov r10, rsi
    r10 = v3829;

    // 0x1428d8b8d: xor r10, rax
    r10 = v3827;

    // 0x1428d8b94: mov rcx, r10
    rcx = v3840;

    // 0x1428d8b9b: mov rbx, r10
    rbx = v3840;

    // 0x1428d8bb9: mov r12, rsi
    r12 = v3829;

    // 0x1428d8bbc: xor r12, r11
    r12 = v3876;

    // 0x1428d8bc3: mov rcx, r12
    rcx = v3898;

    // 0x1428d8bca: mov r10, r12
    r10 = v3898;

    // 0x1428d8bec: mov r11, rsi
    r11 = v3829;

    // 0x1428d8bef: xor r11, rax
    r11 = v3949;

    // 0x1428d8bf6: mov rcx, r11
    rcx = v3960;

    // 0x1428d8bfd: mov r12, r11
    r12 = v3960;

    // 0x1428d8c3d: imul rax, qword ptr [rbp - 0x18]
    rax = t44;

    // 0x1428d8c50: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2997;

    // 0x1428d8c5d: or r11, rcx
    r11 = v3991;

    // 0x1428d8c6e: xor rsi, r11
    rsi = v4093;

    // 0x1428d8c75: mov rcx, rsi
    rcx = v4102;

    // 0x1428d8c7c: mov r12, rsi
    r12 = v4102;

    // 0x1428d8cb1: mov r10, qword ptr [rbp - 0x90]
    r10 = v3348;

    // 0x1428d8cbb: sub r14, rax
    r14 = t45;

    // 0x1428d8cc8: add rcx, r14
    rcx = t46;

    // 0x1428d8ccb: imul rcx, r15
    rcx = t47;

    // 0x1428d8ccf: sub r9, rdi
    r9 = t48;

    // 0x1428d8cd2: add r9, rax
    r9 = t49;

    // 0x1428d8cd5: add r9, rcx
    r9 = t50;

    // 0x1428d8cd8: imul r8, r11
    r8 = v4069;

    // 0x1428d8cf1: sub r9, r8
    r9 = t51;

    // 0x1428d8cf4: sub r9, rdx
    r9 = v4258;

    // 0x1428d8d01: add rax, r9
    rax = t52;

    // 0x1428d8d07: add r8, rdx
    r8 = v4284;

    // 0x1428d8d15: add r8, rax
    r8 = v4292;

    // 0x1428d8d29: mov r8, r10
    r8 = v4177;

    // 0x1428d8d36: mov r9, qword ptr [rbp - 0x10]
    r9 = v3139;

    // 0x1428d8d6d: add rcx, rdx
    rcx = v4392;

    // 0x1428d8d7e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3479;

    // 0x1428d8d82: xor rdx, rax
    rdx = v4423;

    // 0x1428d8d89: mov rcx, rdx
    rcx = v4434;

    // 0x1428d8d90: mov rsi, rdx
    rsi = v4434;

    // 0x1428d8da4: mov r14, rsi
    r14 = v4474;

    // 0x1428d8db8: mov rdx, r9
    rdx = v4347;

    // 0x1428d8dbb: xor rdx, rsi
    rdx = v4494;

    // 0x1428d8dc2: mov rcx, rdx
    rcx = v4505;

    // 0x1428d8dc9: mov rax, rdx
    rax = v4505;

    // 0x1428d8de0: mov r10, r9
    r10 = v4347;

    // 0x1428d8de3: mov rdi, r9
    rdi = v4347;

    // 0x1428d8de6: xor r10, rdx
    r10 = v4541;

    // 0x1428d8ded: mov rcx, r10
    rcx = v4554;

    // 0x1428d8df4: mov r9, r10
    r9 = v4554;

    // 0x1428d8e16: mov rsi, rdi
    rsi = v4545;

    // 0x1428d8e19: xor rsi, rdx
    rsi = v4605;

    // 0x1428d8e20: mov rcx, rsi
    rcx = v4616;

    // 0x1428d8e27: mov r10, rsi
    r10 = v4616;

    // 0x1428d8e74: mov rsi, rdi
    rsi = v4545;

    // 0x1428d8e77: xor rsi, rdx
    rsi = v4707;

    // 0x1428d8e7e: mov rcx, rsi
    rcx = v4718;

    // 0x1428d8e85: mov r10, rsi
    r10 = v4718;

    // 0x1428d8ebb: mov rsi, r14
    rsi = v4784;

    // 0x1428d8ebe: xor rsi, rdx
    rsi = v4786;

    // 0x1428d8ec5: mov rcx, rsi
    rcx = v4797;

    // 0x1428d8ecc: mov r15, rsi
    r15 = v4797;

    // 0x1428d8ef1: mov rdx, r14
    rdx = v4784;

    // 0x1428d8ef4: xor rdx, rax
    rdx = v4862;

    // 0x1428d8efb: mov rcx, rdx
    rcx = v4873;

    // 0x1428d8f02: mov rsi, rdx
    rsi = v4873;

    // 0x1428d8f13: imul rbx, r9
    rbx = v4683;

    // 0x1428d8f1a: mov r12, qword ptr [rbp - 0x98]
    r12 = v3350;

    // 0x1428d8f65: mov rsi, r14
    rsi = v4784;

    // 0x1428d8f68: xor rsi, rdx
    rsi = v4999;

    // 0x1428d8f6f: mov rcx, rsi
    rcx = v5010;

    // 0x1428d8f76: mov r11, rsi
    r11 = v5010;

    // 0x1428d8fb7: mov rsi, r14
    rsi = v4784;

    // 0x1428d8fba: xor rsi, rdx
    rsi = v5103;

    // 0x1428d8fc1: mov rcx, rsi
    rcx = v5114;

    // 0x1428d8fc8: mov r11, rsi
    r11 = v5114;

    // 0x1428d9004: xor r14, rdx
    r14 = v5200;

    // 0x1428d900b: mov rcx, r14
    rcx = v5209;

    // 0x1428d9012: mov r11, r14
    r11 = v5209;

    // 0x1428d9021: mov rsi, rax
    rsi = v5245;

    // 0x1428d9039: add r9, rbx
    r9 = v4913;

    // 0x1428d903c: mov rdx, r11
    rdx = v5276;

    // 0x1428d904c: mov r8, qword ptr [rbp - 0x40]
    r8 = v3113;

    // 0x1428d9050: mov r11, r8
    r11 = v5314;

    // 0x1428d9053: xor r11, r10
    r11 = t53;

    // 0x1428d9056: imul r11, r10
    r11 = t54;

    // 0x1428d905a: mov rcx, r11
    rcx = v5325;

    // 0x1428d905d: shr rcx, 0x3c
    rcx = t55;

    // 0x1428d9061: mov rax, r11
    rax = v5325;

    // 0x1428d9064: shr rax, 0x20
    rax = t56;

    // 0x1428d9068: shr rax, cl
    rax = t57;

    // 0x1428d9078: xor rax, r11
    rax = t58;

    // 0x1428d907b: imul rax, r10
    rax = t59;

    // 0x1428d9089: mov r10, r8
    r10 = v5314;

    // 0x1428d908c: xor r10, rdx
    r10 = t60;

    // 0x1428d908f: imul r10, rdx
    r10 = t61;

    // 0x1428d9093: mov rcx, r10
    rcx = v5386;

    // 0x1428d9096: shr rcx, 0x3c
    rcx = t62;

    // 0x1428d909a: mov rbx, r10
    rbx = v5386;

    // 0x1428d909d: shr rbx, 0x20
    rbx = t63;

    // 0x1428d90a1: shr rbx, cl
    rbx = t64;

    // 0x1428d90a4: xor rbx, r10
    rbx = t65;

    // 0x1428d90a7: imul rbx, rdx
    rbx = t66;

    // 0x1428d90af: xor rax, rbx
    rax = t67;

    // 0x1428d90c1: sete dl
    rdx = t68;

    // 0x1428d90c4: mov r11d, edx
    r11 = t69;

    // 0x1428d90d7: mov rdx, r8
    rdx = v5314;

    // 0x1428d90da: xor rdx, rax
    rdx = t70;

    // 0x1428d90dd: imul rdx, rax
    rdx = t71;

    // 0x1428d90e1: mov rcx, rdx
    rcx = v5477;

    // 0x1428d90e4: shr rcx, 0x3c
    rcx = t72;

    // 0x1428d90e8: mov r10, rdx
    r10 = v5477;

    // 0x1428d90eb: shr r10, 0x20
    r10 = t73;

    // 0x1428d90ef: shr r10, cl
    r10 = t74;

    // 0x1428d90f2: xor r10, rdx
    r10 = t75;

    // 0x1428d90f5: imul r10, rax
    r10 = t76;

    // 0x1428d90f9: xor r10, rbx
    r10 = t77;

    // 0x1428d910b: sete cl
    rcx = t78;

    // 0x1428d910e: mov r15d, ecx
    r15 = t79;

    // 0x1428d9121: mov rdx, r8
    rdx = v5314;

    // 0x1428d9124: xor rdx, rax
    rdx = t80;

    // 0x1428d9127: imul rdx, rax
    rdx = t81;

    // 0x1428d912b: mov rcx, rdx
    rcx = v5564;

    // 0x1428d912e: shr rcx, 0x3c
    rcx = t82;

    // 0x1428d9132: mov r10, rdx
    r10 = v5564;

    // 0x1428d9135: shr r10, 0x20
    r10 = t83;

    // 0x1428d9139: shr r10, cl
    r10 = t84;

    // 0x1428d9143: mov rcx, qword ptr [rbp - 8]
    rcx = v3713;

    // 0x1428d9147: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3624;

    // 0x1428d914e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4042;

    // 0x1428d9152: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4025;

    // 0x1428d915a: xor r10, rdx
    r10 = t85;

    // 0x1428d915d: imul r10, rax
    r10 = t86;

    // 0x1428d9161: xor r10, rbx
    r10 = t87;

    // 0x1428d9176: sete cl
    rcx = t88;

    // 0x1428d917f: mov eax, r15d
    rax = t79;

    // 0x1428d9182: and al, r11b
    rax = t89;

    // 0x1428d9188: movzx eax, al
    rax = t90;

    // 0x1428d918d: mov rsi, rcx
    rsi = v5680;

    // 0x1428d91a1: xor r8, rax
    r8 = t91;

    // 0x1428d91a4: imul r8, rax
    r8 = t92;

    // 0x1428d91a8: mov rcx, r8
    rcx = v5709;

    // 0x1428d91ab: shr rcx, 0x3c
    rcx = t93;

    // 0x1428d91af: mov rdi, r8
    rdi = v5709;

    // 0x1428d91b2: shr rdi, 0x20
    rdi = t94;

    // 0x1428d91b6: shr rdi, cl
    rdi = t95;

    // 0x1428d91b9: xor rdi, r8
    rdi = t96;

    // 0x1428d91bc: imul rdi, rax
    rdi = t97;

    // 0x1428d91c0: xor rdi, rbx
    rdi = t98;

    // 0x1428d91c7: add r14, r9
    r14 = v5294;

    // 0x1428d91ca: mov rax, rdi
    rax = v5749;

    // 0x1428d91cd: sub rax, r14
    rax = t99;

    // 0x1428d91da: add r13, rax
    r13 = t100;

    // 0x1428d91e1: add r13, r14
    r13 = v5767;

    // 0x1428d91e4: mov r15, qword ptr [rbp - 0x90]
    r15 = v3348;

    // 0x1428d91ee: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3639;

    // 0x1428d921d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3479;

    // 0x1428d9221: mov r9, rsi
    r9 = v5849;

    // 0x1428d9224: xor r9, rax
    r9 = v5847;

    // 0x1428d922b: mov rcx, r9
    rcx = v5860;

    // 0x1428d9232: mov r10, r9
    r10 = v5860;

    // 0x1428d9249: sub rdi, rdx
    rdi = v5891;

    // 0x1428d925d: mov r11, rsi
    r11 = v5849;

    // 0x1428d9260: xor r11, rax
    r11 = v5918;

    // 0x1428d9267: mov rcx, r11
    rcx = v5929;

    // 0x1428d926e: mov r9, r11
    r9 = v5929;

    // 0x1428d927f: mov rax, qword ptr [rbp - 0x28]
    rax = v3792;

    // 0x1428d9283: mov rbx, r14
    rbx = v5811;

    // 0x1428d9286: and al, bl
    rax = t101;

    // 0x1428d92b2: mov r11, rsi
    r11 = v5849;

    // 0x1428d92b5: xor r11, r10
    r11 = v6023;

    // 0x1428d92bc: mov rcx, r11
    rcx = v6034;

    // 0x1428d92c3: mov r14, r11
    r14 = v6034;

    // 0x1428d92f5: mov r11, rsi
    r11 = v5849;

    // 0x1428d92f8: xor r11, r10
    r11 = v6107;

    // 0x1428d92ff: mov rcx, r11
    rcx = v6118;

    // 0x1428d9306: mov r14, r11
    r14 = v6118;

    // 0x1428d931a: mov r12, qword ptr [rbp - 0x38]
    r12 = v4404;

    // 0x1428d931e: mov r8, qword ptr [rbp - 0x70]
    r8 = v4315;

    // 0x1428d934e: mov r10, rsi
    r10 = v5849;

    // 0x1428d9351: mov r12, rsi
    r12 = v5849;

    // 0x1428d9354: xor r10, r8
    r10 = v6201;

    // 0x1428d935b: mov rcx, r10
    rcx = v6214;

    // 0x1428d9362: mov rsi, r10
    rsi = v6214;

    // 0x1428d9372: mov r14, r11
    r14 = v6250;

    // 0x1428d9383: mov rax, rsi
    rax = v6270;

    // 0x1428d9389: sub rax, rdx
    rax = v6290;

    // 0x1428d938c: sub rax, rdi
    rax = v6298;

    // 0x1428d939c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3061;

    // 0x1428d93a6: add r13, rdx
    r13 = v6326;

    // 0x1428d93a9: add r13, rdi
    r13 = v6334;

    // 0x1428d93bd: add r13, rcx
    r13 = v6356;

    // 0x1428d93ce: mov r10, qword ptr [rbp - 0x40]
    r10 = v3113;

    // 0x1428d93d2: and rax, r10
    rax = t102;

    // 0x1428d93d5: add rax, rax
    rax = t103;

    // 0x1428d93e2: add rcx, r10
    rcx = t104;

    // 0x1428d93e5: mov rdx, rcx
    rdx = v6404;

    // 0x1428d93e8: sub rcx, rax
    rcx = t105;

    // 0x1428d93f5: mov r8, r10
    r8 = v6385;

    // 0x1428d93f8: and r8, rdi
    r8 = t106;

    // 0x1428d93fb: and rdx, rdi
    rdx = t107;

    // 0x1428d93fe: mov rax, r10
    rax = v6385;

    // 0x1428d9401: shr rax, 0x26
    rax = t108;

    // 0x1428d9405: shr r10, 0x25
    r10 = t109;

    // 0x1428d9409: and r10d, 0x37edeab
    r10 = t110;

    // 0x1428d9413: adc eax, 0
    rax = t111;

    // 0x1428d9416: and rcx, rdi
    rcx = t112;

    // 0x1428d941c: sbb eax, r10d
    rax = t113;

    // 0x1428d941f: add eax, 0x3bf6f55
    rax = t114;

    // 0x1428d9424: shl rax, 0x26
    rax = t115;

    // 0x1428d9428: or rax, rcx
    rax = t116;

    // 0x1428d942b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4833;

    // 0x1428d942f: or rdx, qword ptr [rbp - 0x60]
    rdx = v6528;

    // 0x1428d9440: mov rbx, r15
    rbx = v5807;

    // 0x1428d9450: mov r11, rsi
    r11 = v6550;

    // 0x1428d946b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3074;

    // 0x1428d946f: sub rdi, rax
    rdi = t117;

    // 0x1428d9489: mov r13, qword ptr [rbp - 0x10]
    r13 = v3139;

    // 0x1428d94a1: mov r10, rdx
    r10 = v6530;

    // 0x1428d94a4: mov rsi, rdx
    rsi = v6530;

    // 0x1428d94a7: imul r10, r13
    r10 = v6626;

    // 0x1428d94bc: add r9, r15
    r9 = v6672;

    // 0x1428d94bf: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5245;

    // 0x1428d9504: imul rdx, rsi
    rdx = v6760;

    // 0x1428d9521: mov rdx, r8
    rdx = v6688;

    // 0x1428d9524: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5680;

    // 0x1428d952b: or rdx, rcx
    rdx = v6821;

    // 0x1428d952e: or rdx, rsi
    rdx = v6636;

    // 0x1428d9531: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3191;

    // 0x1428d9535: mov r10, r12
    r10 = v6205;

    // 0x1428d9538: sub rsi, r12
    rsi = v6837;

    // 0x1428d953b: imul rsi, rdx
    rsi = v6841;

    // 0x1428d9543: imul rdx, rdi
    rdx = v6591;

    // 0x1428d9547: mov rsi, r11
    rsi = v6558;

    // 0x1428d954a: sub rsi, rax
    rsi = t118;

    // 0x1428d954d: add rax, rdx
    rax = t119;

    // 0x1428d9550: sub rsi, rdx
    rsi = t120;

    // 0x1428d9553: mov r9, qword ptr [rbp - 0x100]
    r9 = v5830;

    // 0x1428d955e: add rdx, rsi
    rdx = v6864;

    // 0x1428d9561: sub rdi, rdx
    rdi = t121;

    // 0x1428d9564: mov rdx, rdi
    rdx = v6908;

    // 0x1428d9567: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4042;

    // 0x1428d956b: sub rdi, rax
    rdi = t122;

    // 0x1428d956e: add rax, rsi
    rax = v6878;

    // 0x1428d9571: sub rdi, rsi
    rdi = v6920;

    // 0x1428d9574: mov r11, qword ptr [rbp - 0x48]
    r11 = v5980;

    // 0x1428d957c: add rax, rdx
    rax = v6928;

    // 0x1428d957f: sub rdi, rdx
    rdi = v6936;

    // 0x1428d9586: add rdi, rax
    rdi = v6950;

    // 0x1428d9589: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x1428d9590: mov rax, qword ptr [rbp - 0x38]
    rax = v6364;

    // 0x1428d95aa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3087;

    // 0x1428d95ae: sub rsi, rax
    rsi = t123;

    // 0x1428d95bb: add rdx, rsi
    rdx = t124;

    // 0x1428d95be: mov r8, qword ptr [rbp - 0x28]
    r8 = v3792;

    // 0x1428d95c2: mov ebx, r8d
    rbx = t125;

    // 0x1428d95c5: not bl
    rbx = t126;

    // 0x1428d95c7: movzx esi, bl
    rsi = t127;

    // 0x1428d95ca: and esi, 1
    rsi = t128;

    // 0x1428d95cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2826;

    // 0x1428d95db: or rdi, r14
    rdi = v7052;

    // 0x1428d95e5: or rsi, rdi
    rsi = t129;

    // 0x1428d95e8: imul rsi, rdx
    rsi = t130;

    // 0x1428d95f9: add rdx, rsi
    rdx = t131;

    // 0x1428d9601: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3318;

    // 0x1428d9608: or rdx, r11
    rdx = v7123;

    // 0x1428d960b: or rdx, r9
    rdx = v7125;

    // 0x1428d960e: mov rdi, r9
    rdi = v6894;

    // 0x1428d9611: or rdx, qword ptr [rbp - 0x118]
    rdx = v7132;

    // 0x1428d9618: or rdx, qword ptr [rbp - 0x110]
    rdx = v7141;

    // 0x1428d961f: or rdx, qword ptr [rbp - 0x120]
    rdx = v7148;

    // 0x1428d9626: mov rsi, rcx
    rsi = v6821;

    // 0x1428d9629: or rdx, rcx
    rdx = v7155;

    // 0x1428d962c: or rdx, r14
    rdx = v7164;

    // 0x1428d9640: imul rax, rdx
    rax = v7189;

    // 0x1428d9651: imul rdx, qword ptr [rbp - 0x88]
    rdx = v3100;

    // 0x1428d965e: mov rax, qword ptr [rbp - 0x18]
    rax = v6690;

    // 0x1428d9662: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6638;

    // 0x1428d9669: add rdx, rax
    rdx = v7222;

    // 0x1428d966f: mov r14, r13
    r14 = v7232;

    // 0x1428d9676: mov rcx, qword ptr [rbp - 8]
    rcx = v6779;

    // 0x1428d967a: sub rcx, qword ptr [rbp - 0x10]
    rcx = v7246;

    // 0x1428d968f: mov r11, r9
    r11 = v7266;

    // 0x1428d9696: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6653;

    // 0x1428d969a: add rbx, rax
    rbx = v7283;

    // 0x1428d969d: add rbx, r14
    rbx = v7285;

    // 0x1428d96ad: mov rdx, rdi
    rdx = v7139;

    // 0x1428d96b4: mov rax, qword ptr [rbp - 0x30]
    rax = v6849;

    // 0x1428d96b8: add rax, r10
    rax = v7317;

    // 0x1428d96bf: mov r10, r8
    r10 = v7033;

    // 0x1428d96c2: sub r10, rax
    r10 = t132;

    // 0x1428d96c5: mov r9, r10
    r9 = v7340;

    // 0x1428d96cc: sub rcx, r11
    rcx = v7248;

    // 0x1428d96eb: mov rax, qword ptr [rbp - 0x150]
    rax = v2792;

    // 0x1428d9704: mov rdi, r8
    rdi = v7406;

    // 0x1428d9707: sub rdi, rax
    rdi = t133;

    // 0x1428d9714: mov r11, qword ptr [rbp - 0x140]
    r11 = v3021;

    // 0x1428d971b: imul rcx, r11
    rcx = t134;

    // 0x1428d971f: add rcx, rdi
    rcx = t135;

    // 0x1428d9730: add rdx, rax
    rdx = v7398;

    // 0x1428d9733: imul rax, rdi
    rax = t136;

    // 0x1428d9737: add rax, r8
    rax = v7450;

    // 0x1428d973a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5980;

    // 0x1428d9742: add rdx, rcx
    rdx = v7442;

    // 0x1428d9745: sub rax, rcx
    rax = v7454;

    // 0x1428d9748: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6257;

    // 0x1428d9753: add rax, rdx
    rax = v7468;

    // 0x1428d975e: add r15, qword ptr [rbp - 0x128]
    r15 = v4349;

    // 0x1428d9765: sub r15, qword ptr [rbp - 0x18]
    r15 = v7509;

    // 0x1428d9769: sub r13, r14
    r13 = v7232;

    // 0x1428d976c: sub r15, r14
    r15 = v7517;

    // 0x1428d976f: sub r13, rsi
    r13 = v7525;

    // 0x1428d9772: sub r15, rsi
    r15 = v7533;

    // 0x1428d9775: add rsi, rbx
    rsi = v7293;

    // 0x1428d977c: mov r14, rdi
    r14 = v7462;

    // 0x1428d977f: sub r15, r13
    r15 = v7549;

    // 0x1428d9782: add rsi, r13
    rsi = v7557;

    // 0x1428d9796: mov r13, rcx
    r13 = v7484;

    // 0x1428d9799: add rax, r15
    rax = v7597;

    // 0x1428d97ae: imul rax, r11
    rax = t137;

    // 0x1428d97b2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3348;

    // 0x1428d97c3: or rcx, rdi
    rcx = v7462;

    // 0x1428d97c6: or rcx, qword ptr [rbp - 0xa8]
    rcx = v7065;

    // 0x1428d97cd: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3042;

    // 0x1428d97d4: imul rdx, rcx
    rdx = v7657;

    // 0x1428d97d8: add rdx, rax
    rdx = t138;

    // 0x1428d97e3: mov rax, qword ptr [rbp - 0x148]
    rax = v3152;

    // 0x1428d97ea: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3479;

    // 0x1428d97ee: sub rax, rdx
    rax = v7682;

    // 0x1428d97f5: add rax, rdx
    rax = v7684;

    // 0x1428d980a: imul rax, qword ptr [rbp - 0xa0]
    rax = v7717;

    // 0x1428d981f: imul rcx, qword ptr [rbp - 0x160]
    rcx = v3165;

    // 0x1428d9839: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3178;

    // 0x1428d9840: imul rax, rcx
    rax = t139;

    // 0x1428d9848: add rax, rcx
    rax = v7750;

    // 0x1428d9853: mov rax, qword ptr [rbp - 0xe8]
    rax = v6550;

    // 0x1428d985a: sub rax, rdx
    rax = v7779;

    // 0x1428d985d: sub rax, r9
    rax = v7781;

    // 0x1428d9860: sub rax, qword ptr [rbp - 0x30]
    rax = t140;

    // 0x1428d9864: sub r10, r9
    r10 = v7340;

    // 0x1428d9867: add r9, qword ptr [rbp - 0x80]
    r9 = v7319;

    // 0x1428d986f: sub r10, rax
    r10 = v7805;

    // 0x1428d9872: add r9, rax
    r9 = v7813;

    // 0x1428d9879: add r9, r10
    r9 = v7833;

    // 0x1428d9884: mov eax, dword ptr [rbp - 0xb8]
    rax = t141;

    // 0x1428d988a: and eax, dword ptr [rbp - 0xb4]
    rax = t142;

    // 0x1428d9890: mov r11, qword ptr [rbp - 0x98]
    r11 = v3350;

    // 0x1428d9897: mov ebx, dword ptr [rbp - 0xbc]
    rbx = t143;

    // 0x1428d98b1: mov r9, rsi
    r9 = v7628;

    // 0x1428d98b8: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3639;

    // 0x1428d98bf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3792;

    // 0x1428d98e0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3061;

    // 0x1428d98f8: mov rdi, rsi
    rdi = v7931;

    // 0x1428d9923: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6743;

    // 0x1428d9959: mov r15, r13
    r15 = v7601;

    // 0x1428d99e0: add rcx, qword ptr [rbp - 0x78]
    rcx = t144;

    // 0x1428d99fa: lea esi, [rcx + rdx]
    rsi = t145;

    // 0x1428d9a56: shr rcx, 0x20
    rcx = t146;

    // 0x1428d9a5a: sub ecx, edi
    rcx = t147;

    // 0x1428d9acd: imul rax, qword ptr [rbp - 0x20]
    rax = v8686;

    // 0x1428d9ad2: mov rdx, qword ptr [rbp - 8]
    rdx = v7354;

    // 0x1428d9ad6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7383;

    // 0x1428d9add: sub rdx, rdi
    rdx = v8692;

    // 0x1428d9af8: sub rdx, rcx
    rdx = v8696;

    // 0x1428d9afb: mov rsi, rdx
    rsi = v8726;

    // 0x1428d9b16: add rax, qword ptr [rbp - 0x10]
    rax = v8750;

    // 0x1428d9b1a: add rax, qword ptr [rbp - 0x50]
    rax = v8758;

    // 0x1428d9b1e: add rax, rdi
    rax = v8766;

    // 0x1428d9b21: add rax, rcx
    rax = v8774;

    // 0x1428d9b24: add rax, rdx
    rax = v8782;

    // 0x1428d9b3f: pop rbp
    rbp = v2057;

    // 0x140d91513: mov rbp, rsp
    rbp = v8829;

    // 0x140d9151d: mov r15, r12
    r15 = v6978;

    // 0x140d91520: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140d91537: sub rax, rsi
    rax = t148;

    // 0x140d9154c: mov rbx, rdx
    rbx = v8884;

    // 0x140d91568: mov rdi, rdx
    rdi = v8916;

    // 0x140d915aa: imul rax, rcx
    rax = v8859;

    // 0x140d915c0: mov r12, rdx
    r12 = v9027;

    // 0x140d915cd: mov r8, rsi
    r8 = v8853;

    // 0x140d915d0: xor rsi, rdx
    rsi = t149;

    // 0x140d915d3: imul rsi, rdx
    rsi = t150;

    // 0x140d915d7: mov rcx, rsi
    rcx = v9042;

    // 0x140d915da: shr rcx, 0x3c
    rcx = t151;

    // 0x140d915de: mov rdi, rsi
    rdi = v9042;

    // 0x140d915e1: shr rdi, 0x20
    rdi = t152;

    // 0x140d915e5: shr rdi, cl
    rdi = t153;

    // 0x140d915e8: xor rdi, rsi
    rdi = t154;

    // 0x140d915eb: mov r10, rdi
    r10 = v9071;

    // 0x140d915f8: mov rdi, r8
    rdi = v9033;

    // 0x140d915fb: mov r9, r8
    r9 = v9033;

    // 0x140d915fe: xor rdi, rsi
    rdi = t155;

    // 0x140d91601: imul rdi, rsi
    rdi = t156;

    // 0x140d91605: mov rcx, rdi
    rcx = v9093;

    // 0x140d91608: shr rcx, 0x3c
    rcx = t157;

    // 0x140d9160c: mov r8, rdi
    r8 = v9093;

    // 0x140d9160f: shr r8, 0x20
    r8 = t158;

    // 0x140d91613: shr r8, cl
    r8 = t159;

    // 0x140d91616: imul r10, rdx
    r10 = t160;

    // 0x140d9161a: xor r8, rdi
    r8 = t161;

    // 0x140d9161d: imul r8, rsi
    r8 = t162;

    // 0x140d91621: xor r8, r10
    r8 = t163;

    // 0x140d91630: xor rcx, r8
    rcx = t164;

    // 0x140d9163a: setne dl
    rdx = t165;

    // 0x140d91647: mov rdi, r9
    rdi = v9084;

    // 0x140d9164e: xor rdi, rsi
    rdi = t166;

    // 0x140d91651: imul rdi, rsi
    rdi = t167;

    // 0x140d91655: mov rcx, rdi
    rcx = v9195;

    // 0x140d91658: shr rcx, 0x3c
    rcx = t168;

    // 0x140d9165c: mov r8, rdi
    r8 = v9195;

    // 0x140d9165f: shr r8, 0x20
    r8 = t169;

    // 0x140d91663: shr r8, cl
    r8 = t170;

    // 0x140d91666: xor r8, rdi
    r8 = t171;

    // 0x140d91669: imul r8, rsi
    r8 = t172;

    // 0x140d9166d: xor r8, r10
    r8 = t173;

    // 0x140d91683: xor rcx, r8
    rcx = t174;

    // 0x140d9168d: setne sil
    rsi = t175;

    // 0x140d9169b: mov r8, r9
    r8 = v9084;

    // 0x140d9169e: xor r8, rdi
    r8 = t176;

    // 0x140d916a1: imul r8, rdi
    r8 = t177;

    // 0x140d916a5: mov rcx, r8
    rcx = v9293;

    // 0x140d916a8: shr rcx, 0x3c
    rcx = t178;

    // 0x140d916ac: mov r9, r8
    r9 = v9293;

    // 0x140d916af: shr r9, 0x20
    r9 = t179;

    // 0x140d916b3: shr r9, cl
    r9 = t180;

    // 0x140d916b6: xor r9, r8
    r9 = t181;

    // 0x140d916b9: imul r9, rdi
    r9 = t182;

    // 0x140d916bd: xor r9, r10
    r9 = t183;

    // 0x140d916cc: xor rcx, r9
    rcx = t184;

    // 0x140d916d6: setne dil
    rdi = t185;

    // 0x140d916da: mov r14, qword ptr [r15 + 0xf0]
    r14 = v7603;

    // 0x140d916eb: mov r9, r14
    r9 = v9369;

    // 0x140d916ee: xor r9, r8
    r9 = v9371;

    // 0x140d916f5: mov rcx, r9
    rcx = v9382;

    // 0x140d916fc: mov r10, r9
    r10 = v9382;

    // 0x140d9170d: mov r11, r10
    r11 = v9418;

    // 0x140d9171a: mov r10, r14
    r10 = v9369;

    // 0x140d9171d: xor r10, r9
    r10 = v9424;

    // 0x140d91724: mov rcx, r10
    rcx = v9435;

    // 0x140d9172b: mov r8, r10
    r8 = v9435;

    // 0x140d9173f: mov r13, r11
    r13 = v9422;

    // 0x140d9174c: mov r10, r14
    r10 = v9369;

    // 0x140d9174f: xor r10, r9
    r10 = v9484;

    // 0x140d91756: mov rcx, r10
    rcx = v9495;

    // 0x140d9175d: mov r11, r10
    r11 = v9495;

    // 0x140d9179f: mov r10, r14
    r10 = v9369;

    // 0x140d917a2: xor r10, r9
    r10 = v9578;

    // 0x140d917a9: mov rcx, r10
    rcx = v9589;

    // 0x140d917b0: mov r11, r10
    r11 = v9589;

    // 0x140d917d8: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v8855;

    // 0x140d917ec: or rdi, rdx
    rdi = t186;

    // 0x140d917ef: or rsi, rdi
    rsi = t187;

    // 0x140d91806: mov rcx, r10
    rcx = v9697;

    // 0x140d91809: or rcx, rdx
    rcx = v9715;

    // 0x140d91813: or rsi, rbx
    rsi = v9690;

    // 0x140d91816: or rsi, rcx
    rsi = t188;

    // 0x140d91823: imul rdx, rsi
    rdx = t189;

    // 0x140d91831: mov r8, r14
    r8 = v9369;

    // 0x140d91834: xor r8, rsi
    r8 = v9768;

    // 0x140d9183b: mov rcx, r8
    rcx = v9779;

    // 0x140d91842: mov rdi, r8
    rdi = v9779;

    // 0x140d91856: add rcx, rdx
    rcx = t190;

    // 0x140d91859: mov r9, rcx
    r9 = v9810;

    // 0x140d9186d: mov rsi, r14
    rsi = v9369;

    // 0x140d91870: xor rsi, rdx
    rsi = v9831;

    // 0x140d91877: mov rcx, rsi
    rcx = v9842;

    // 0x140d9187e: mov r8, rsi
    r8 = v9842;

    // 0x140d9188f: imul r9, qword ptr [r15 + 0xe8]
    r9 = t191;

    // 0x140d918ab: mov r12, r11
    r12 = v9658;

    // 0x140d918be: mov r10, r8
    r10 = v9878;

    // 0x140d918df: mov r8, r14
    r8 = v9369;

    // 0x140d918e2: xor r8, rdi
    r8 = v9946;

    // 0x140d918e9: mov rcx, r8
    rcx = v9957;

    // 0x140d918f0: mov r9, r8
    r9 = v9957;

    // 0x140d918f7: shr r9, cl
    r9 = v9972;

    // 0x140d91904: mov rbx, r10
    rbx = v9925;

    // 0x140d9192b: mov r9, r14
    r9 = v9369;

    // 0x140d9192e: xor r9, r8
    r9 = v10036;

    // 0x140d91935: mov rcx, r9
    rcx = v10047;

    // 0x140d9193c: mov r10, r9
    r10 = v10047;

    // 0x140d91966: mov rcx, qword ptr [r15]
    rcx = v6980;

    // 0x140d91970: mov rcx, qword ptr [r15 + 8]
    rcx = v6970;

    // 0x140d9197b: mov rcx, qword ptr [r15 + 0x30]
    rcx = v7104;

    // 0x140d91991: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x140d9199c: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x140d919aa: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x140d919b8: mov rcx, qword ptr [r15 + 0x128]
    rcx = v7698;

    // 0x140d919c6: mov rcx, qword ptr [r15 + 0x150]
    rcx = v7733;

    // 0x140d919d4: mov rcx, qword ptr [r15 + 0x158]
    rcx = v7760;

    // 0x140d919e2: mov rcx, qword ptr [r15 + 0x170]
    rcx = v7845;

    // 0x140d91a19: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9084;

    // 0x140d91a24: mov r8, r11
    r8 = v9944;

    // 0x140d91a38: imul rax, r8
    rax = v10333;

    // 0x140d91a4c: mov r13, qword ptr [rbp - 0x10]
    r13 = v8993;

    // 0x140d91a50: imul rdx, r13
    rdx = v10349;

    // 0x140d91a89: imul rdx, r8
    rdx = v10413;

    // 0x140d91a96: imul rcx, r13
    rcx = v10427;

    // 0x140d91acf: imul rdx, r8
    rdx = v10489;

    // 0x140d91adc: imul rcx, r13
    rcx = v10503;

    // 0x140d91b12: imul rdx, r8
    rdx = v10565;

    // 0x140d91b1f: imul rcx, r13
    rcx = v10579;

    // 0x140d91b58: imul rdx, r8
    rdx = v10641;

    // 0x140d91b65: imul rcx, r13
    rcx = v10655;

    // 0x140d91b9e: imul rdx, r8
    rdx = v10717;

    // 0x140d91bab: imul rcx, r13
    rcx = v10731;

    // 0x140d91bdd: mov rdx, r10
    rdx = v10331;

    // 0x140d91be0: sub rdx, r14
    rdx = v10793;

    // 0x140d91be3: imul rdx, r8
    rdx = v10795;

    // 0x140d91be7: mov rsi, r9
    rsi = v10339;

    // 0x140d91bea: sub rsi, r14
    rsi = v10807;

    // 0x140d91bf0: add rdx, r14
    rdx = v10803;

    // 0x140d91bf3: imul rsi, r13
    rsi = v10817;

    // 0x140d91c0e: mov r10, r14
    r10 = v9369;

    // 0x140d91c3c: or r11, rdi
    r11 = v10857;

    // 0x140d91c42: mov rdi, r14
    rdi = v9369;

    // 0x140d91c55: mov r9, rdi
    r9 = v10958;

    // 0x140d91c77: or r11, rcx
    r11 = v11018;

    // 0x140d91c84: imul rax, r8
    rax = v11034;

    // 0x140d91c8f: mov rcx, r8
    rcx = v10324;

    // 0x140d91ca6: mov rax, r13
    rax = v10365;

    // 0x140d91ca9: imul r15, r13
    r15 = v11080;

    // 0x140d91cd8: mov r8, rdi
    r8 = v11146;

    // 0x140d91cdf: or r12, r8
    r12 = v11122;

    // 0x140d91cfa: or r12, rdx
    r12 = v11197;

    // 0x140d91cfd: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10457;

    // 0x140d91d07: mov r13, qword ptr [rbp - 0x160]
    r13 = v10381;

    // 0x140d91d2d: imul rdx, rcx
    rdx = v11253;

    // 0x140d91d45: imul rcx, rax
    rcx = v11286;

    // 0x140d91d60: mov rax, r13
    rax = v11215;

    // 0x140d91e0a: mov rax, qword ptr [rbp - 0x88]
    rax = v11042;

    // 0x140d91e26: mov r8, qword ptr [rbp - 0x158]
    r8 = v9369;

    // 0x140d91e40: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10866;

    // 0x140d91e49: mov rsi, rcx
    rsi = v11667;

    // 0x140d91e50: or rdi, rsi
    rdi = v11641;

    // 0x140d91e75: or rdi, rax
    rdi = v11726;

    // 0x140d91e78: mov r14, rdi
    r14 = v11733;

    // 0x140d91e7b: mov rsi, r8
    rsi = v11635;

    // 0x140d91ebe: mov r9, rdi
    r9 = v11828;

    // 0x140d91ec1: mov r13, qword ptr [rbp - 0x70]
    r13 = v10533;

    // 0x140d91ee5: imul rbx, qword ptr [rbp - 0xb8]
    rbx = v11888;

    // 0x140d91f01: imul r11, qword ptr [rbp - 0x10]
    r11 = v11921;

    // 0x140d91f7e: mov r9, qword ptr [rbp - 0x98]
    r9 = v11261;

    // 0x140d91f96: mov rax, qword ptr [rbp - 0x78]
    rax = v11557;

    // 0x140d91fbd: mov r9, qword ptr [rbp - 0x158]
    r9 = v9369;

    // 0x140d91fc4: mov rsi, r9
    rsi = v12189;

    // 0x140d92044: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12035;

    // 0x140d92059: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11294;

    // 0x140d9205d: mov rdx, qword ptr [rbp - 0x228]
    rdx = v12110;

    // 0x140d92086: mov r12, qword ptr [rbp - 0xf0]
    r12 = v10866;

    // 0x140d92099: or rdx, rax
    rdx = v12483;

    // 0x140d920a1: mov rax, qword ptr [rbp - 8]
    rax = v10958;

    // 0x140d920bb: or rdx, rax
    rdx = v12562;

    // 0x140d920be: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10685;

    // 0x140d920c7: mov rax, qword ptr [rbp - 0xb0]
    rax = v10609;

    // 0x140d920d5: mov r8, rdi
    r8 = v12576;

    // 0x140d920d8: mov rdi, rax
    rdi = v12580;

    // 0x140d920e5: mov r9, rcx
    r9 = v12615;

    // 0x140d920f4: mov r14, rcx
    r14 = v12637;

    // 0x140d920fe: mov rbx, r8
    rbx = v12599;

    // 0x140d9210d: mov r10, rdi
    r10 = v12601;

    // 0x140d92136: imul r8, qword ptr [rbp - 0xb8]
    r8 = v12721;

    // 0x140d9214b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v12743;

    // 0x140d9219f: mov r9, qword ptr [rbp - 0x148]
    r9 = v11740;

    // 0x140d921a6: mov r14, qword ptr [rbp - 0x238]
    r14 = v11896;

    // 0x140d921b7: mov rax, qword ptr [rbp - 0x30]
    rax = v12403;

    // 0x140d921da: mov r11, qword ptr [rbp - 0x38]
    r11 = v11929;

    // 0x140d92201: mov rax, qword ptr [rbp - 0x158]
    rax = v9369;

    // 0x140d9221e: mov rsi, rdx
    rsi = v13055;

    // 0x140d92225: or rax, rsi
    rax = v13031;

    // 0x140d9224a: or rax, rcx
    rax = v13108;

    // 0x140d9224d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9084;

    // 0x140d92251: shr rdi, 2
    rdi = t192;

    // 0x140d92255: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v8855;

    // 0x140d9226b: imul edi, ecx
    rdi = t193;

    // 0x140d9226e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10761;

    // 0x140d92278: lea esi, [rcx + rdi]
    rsi = t193;

    // 0x140d9227b: mov r11d, esi
    r11 = t193;

    // 0x140d9227e: sub esi, edx
    rsi = t193;

    // 0x140d92285: mov r10, rdx
    r10 = v13188;

    // 0x140d9228f: mov edx, edi
    rdx = t193;

    // 0x140d92291: shr edx, 0x11
    rdx = t194;

    // 0x140d92294: mov r9, rdx
    r9 = v13211;

    // 0x140d922a9: mov edx, edi
    rdx = t193;

    // 0x140d922ab: mov r8, rdi
    r8 = v13151;

    // 0x140d922b2: shr edx, 0x10
    rdx = t195;

    // 0x140d922bf: lea edx, [r10 + r9]
    rdx = t194;

    // 0x140d922c3: sub edx, edi
    rdx = t194;

    // 0x140d922cf: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10324;

    // 0x140d922d6: imul rdi, r10
    rdi = v13298;

    // 0x140d922e1: mov r13, r15
    r13 = v13312;

    // 0x140d922ea: imul r13, qword ptr [rbp - 0x10]
    r13 = v13324;

    // 0x140d922fe: mov ebx, r8d
    rbx = t193;

    // 0x140d92301: and ebx, ecx
    rbx = t196;

    // 0x140d92303: mov r9d, ebx
    r9 = t196;

    // 0x140d9230c: and r11d, ecx
    r11 = t197;

    // 0x140d92314: mov r8d, esi
    r8 = t193;

    // 0x140d92317: and r8d, ebx
    r8 = t198;

    // 0x140d9231a: add r8d, r8d
    r8 = t199;

    // 0x140d9231d: add ebx, esi
    rbx = t200;

    // 0x140d9231f: neg r8d
    r8 = t201;

    // 0x140d92322: add r8d, esi
    r8 = t202;

    // 0x140d92325: add r8d, 0x3e3c
    r8 = t203;

    // 0x140d9232c: and esi, ecx
    rsi = t204;

    // 0x140d9232e: and ebx, ecx
    rbx = t205;

    // 0x140d92339: adc dx, 0
    rdx = t206;

    // 0x140d92340: sbb dx, 0
    rdx = t206;

    // 0x140d92344: mov ecx, edx
    rcx = t207;

    // 0x140d92346: and ecx, 0x3efc
    rcx = t208;

    // 0x140d9234c: and r8d, r14d
    r8 = t209;

    // 0x140d92355: seta r9b
    r9 = t210;

    // 0x140d92363: lea eax, [r9 + rcx*2]
    rax = t211;

    // 0x140d92367: adc dx, 0
    rdx = t212;

    // 0x140d9236b: sub edx, eax
    rdx = t213;

    // 0x140d9236d: shl edx, 0x11
    rdx = t214;

    // 0x140d92370: lea eax, [rdx + r8]
    rax = t215;

    // 0x140d92374: add eax, 0x7df80000
    rax = t216;

    // 0x140d92389: mov rcx, r12
    rcx = v13131;

    // 0x140d923a3: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v10200;

    // 0x140d923aa: sub rsi, r15
    rsi = t217;

    // 0x140d923ad: add rsi, rax
    rsi = t218;

    // 0x140d923ba: add rax, rsi
    rax = t219;

    // 0x140d923bd: mov r12, qword ptr [rbp - 0x28]
    r12 = v9029;

    // 0x140d923c1: imul rax, r12
    rax = v13637;

    // 0x140d923c9: mov r11, qword ptr [rbp - 0x158]
    r11 = v9369;

    // 0x140d923e3: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10866;

    // 0x140d923ed: mov rdi, r9
    rdi = v13694;

    // 0x140d923f4: or rsi, rdi
    rsi = v13668;

    // 0x140d923fe: sete bl
    rbx = t220;

    // 0x140d9241a: or rsi, rax
    rsi = v13753;

    // 0x140d9242a: imul rdi, r10
    rdi = v13769;

    // 0x140d92431: imul rdi, qword ptr [rbp - 0x258]
    rdi = v13789;

    // 0x140d92439: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10174;

    // 0x140d9244a: mov rdx, rcx
    rdx = v13594;

    // 0x140d92453: mov r8, rsi
    r8 = v13803;

    // 0x140d9247d: imul rsi, qword ptr [rbp - 0x50]
    rsi = v13842;

    // 0x140d9249c: mov r10, rcx
    r10 = v13910;

    // 0x140d924a4: mov r8, r11
    r8 = v13662;

    // 0x140d924aa: mov r15, r11
    r15 = v13662;

    // 0x140d924bb: mov rax, rsi
    rax = v13947;

    // 0x140d924c9: mov r14, rdi
    r14 = v13960;

    // 0x140d924d7: add r14, rbx
    r14 = v13973;

    // 0x140d924da: mov r9, r14
    r9 = v13977;

    // 0x140d924dd: add r14, rax
    r14 = v13953;

    // 0x140d924fc: mov rax, r11
    rax = v13662;

    // 0x140d9250d: imul r10, r12
    r10 = v13918;

    // 0x140d92563: mov r12, r8
    r12 = v14095;

    // 0x140d92574: mov r11, qword ptr [rbp - 0x18]
    r11 = v13532;

    // 0x140d92578: mov edx, dword ptr [rbp - 0x148]
    rdx = t216;

    // 0x140d92649: imul rcx, qword ptr [rbp - 0x50]
    rcx = v14534;

    // 0x140d92658: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v8855;

    // 0x140d9267c: imul rsi, qword ptr [rbp - 0x28]
    rsi = v14583;

    // 0x140d926a2: mov rax, qword ptr [rbp - 0x38]
    rax = v13647;

    // 0x140d926be: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v10200;

    // 0x140d926cc: sub rcx, rdx
    rcx = t221;

    // 0x140d926e3: add rcx, rax
    rcx = t222;

    // 0x140d926e6: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v14691;

    // 0x140d926ee: sub rsi, rdx
    rsi = t223;

    // 0x140d926f8: add rax, rsi
    rax = t224;

    // 0x140d926fb: sub rax, rcx
    rax = t225;

    // 0x140d926fe: add rdi, rdx
    rdi = t226;

    // 0x140d92701: add rdi, rcx
    rdi = t227;

    // 0x140d92704: imul rax, qword ptr [rbp - 0x10]
    rax = v14730;

    // 0x140d92709: add rdi, rax
    rdi = t228;

    // 0x140d92713: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10533;

    // 0x140d92719: mov rsi, qword ptr [rbp - 0x160]
    rsi = v10381;

    // 0x140d92724: mov r12, qword ptr [rbp - 0xa8]
    r12 = v10685;

    // 0x140d9272b: mov r10, qword ptr [rbp - 0x80]
    r10 = v10761;

    // 0x140d92737: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10609;

    // 0x140d92773: mov r14, qword ptr [rbp - 0xf8]
    r14 = v10457;

    // 0x140d927c2: mov r14, qword ptr [rbp - 0x150]
    r14 = v11836;

    // 0x140d927db: mov r14, qword ptr [rbp - 0x30]
    r14 = v13151;

    // 0x140d927df: lea ecx, [rbx + r14]
    rcx = t193;

    // 0x140d927e3: sub ecx, r9d
    rcx = t193;

    // 0x140d927f3: mov r9d, ecx
    r9 = t193;

    // 0x140d927f6: sub r9d, ebx
    r9 = t193;

    // 0x140d927f9: mov r15d, r9d
    r15 = t193;

    // 0x140d927fc: and r9d, 0x7fffde26
    r9 = t229;

    // 0x140d92803: add r9d, r9d
    r9 = t230;

    // 0x140d92808: add ebx, ecx
    rbx = t193;

    // 0x140d9280a: add ebx, 0x1de26
    rbx = t231;

    // 0x140d92810: mov r12d, ebx
    r12 = t231;

    // 0x140d92813: sub ebx, r9d
    rbx = t232;

    // 0x140d92825: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12074;

    // 0x140d92833: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11412;

    // 0x140d9284f: mov r8, qword ptr [rbp - 0x178]
    r8 = v14870;

    // 0x140d92866: mov r11, qword ptr [rbp - 0x28]
    r11 = v14972;

    // 0x140d92874: mov r11, qword ptr [rbp - 0x48]
    r11 = v15023;

    // 0x140d92882: mov r11, qword ptr [rbp - 8]
    r11 = v15086;

    // 0x140d9288d: and ecx, ebx
    rcx = t233;

    // 0x140d928a5: and r15d, ebx
    r15 = t234;

    // 0x140d928af: and r12d, ebx
    r12 = t235;

    // 0x140d928bf: mov rbx, qword ptr [rbp - 0x1f8]
    rbx = v13188;

    // 0x140d928eb: mov r12, rax
    r12 = v15552;

    // 0x140d928f7: mov rdi, r8
    rdi = v15296;

    // 0x140d92912: mov rdx, r13
    rdx = v15310;

    // 0x140d9291f: mov r13, qword ptr [rbp - 0x60]
    r13 = v15240;

    // 0x140d92954: mov rcx, rax
    rcx = v15703;

    // 0x140d92960: mov r9, qword ptr [rbp - 0x28]
    r9 = v15328;

    // 0x140d929a4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15360;

    // 0x140d929b4: mov rax, qword ptr [rbp - 0x20]
    rax = v12637;

    // 0x140d92a11: mov rax, r13
    rax = v15762;

    // 0x140d92a5e: mov r13, qword ptr [rbp - 0x198]
    r13 = v13211;

    // 0x140d92a65: add r13d, dword ptr [rbp - 0x98]
    r13 = t194;

    // 0x140d92a6c: add r13d, r14d
    r13 = t194;

    // 0x140d92a78: mov r11, qword ptr [rbp - 0xa0]
    r11 = v15499;

    // 0x140d92a7f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15552;

    // 0x140d92a8c: mov rcx, qword ptr [rbp - 8]
    rcx = v15392;

    // 0x140d92aa3: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v15703;

    // 0x140d92ae2: add r13d, r8d
    r13 = t194;

    // 0x140d92ae5: sub r13d, ebx
    r13 = t194;

    // 0x140d92ae8: add r13d, r11d
    r13 = t194;

    // 0x140d92aeb: add r13d, r9d
    r13 = t194;

    // 0x140d92aee: sub r13d, dword ptr [rbp - 0x118]
    r13 = t194;

    // 0x140d92af5: sub r13d, dword ptr [rbp - 0x54]
    r13 = t194;

    // 0x140d92af9: add r13d, esi
    r13 = t194;

    // 0x140d92afc: sub r13d, edx
    r13 = t194;

    // 0x140d92aff: sub r13d, r15d
    r13 = t194;

    // 0x140d92b02: add r13d, edi
    r13 = t194;

    // 0x140d92b0b: sub r13d, r8d
    r13 = t194;

    // 0x140d92b11: sub r13d, ebx
    r13 = t194;

    // 0x140d92b17: add r13d, edi
    r13 = t194;

    // 0x140d92b1a: sub r13d, r10d
    r13 = t194;

    // 0x140d92b1d: sub r13d, r12d
    r13 = t194;

    // 0x140d92b20: mov ecx, dword ptr [rbp - 0x170]
    rcx = t233;

    // 0x140d92b2c: adc r13w, 0
    r13 = t236;

    // 0x140d92b35: sub r13d, r11d
    r13 = t237;

    // 0x140d92b38: mov edx, dword ptr [rbp - 0x178]
    rdx = t234;

    // 0x140d92b40: sbb r13w, ax
    r13 = t238;

    // 0x140d92b71: mov rax, qword ptr [rbp - 0x40]
    rax = v15439;

    // 0x140d92b82: sub r13d, eax
    r13 = t239;

    // 0x140d92b85: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v15210;

    // 0x140d92b91: and ecx, eax
    rcx = t240;

    // 0x140d92b9a: mov eax, edx
    rax = t234;

    // 0x140d92b9c: shr eax, 0x10
    rax = t241;

    // 0x140d92b9f: lea eax, [rax + r13*2]
    rax = t242;

    // 0x140d92ba3: and eax, 0x50bb
    rax = t243;

    // 0x140d92ba8: mov esi, dword ptr [rbp - 0x180]
    rsi = t235;

    // 0x140d92bb0: adc ax, 0
    rax = t244;

    // 0x140d92bb6: adc r13w, 0
    r13 = t245;

    // 0x140d92bbb: sub r13d, eax
    r13 = t246;

    // 0x140d92bc8: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v8855;

    // 0x140d92bdf: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v14662;

    // 0x140d92be6: add rcx, rax
    rcx = t247;

    // 0x140d92be9: add rax, qword ptr [rbp - 0x1e8]
    rax = t248;

    // 0x140d92bf0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10324;

    // 0x140d92bf7: imul rcx, r14
    rcx = v16707;

    // 0x140d92bfb: sub rax, rcx
    rax = t249;

    // 0x140d92bfe: mov r9, rcx
    r9 = v16725;

    // 0x140d92c01: imul rax, qword ptr [rbp - 0x10]
    rax = v16729;

    // 0x140d92c06: add r10, qword ptr [rbp - 0x1b8]
    r10 = t250;

    // 0x140d92c17: mov rdi, qword ptr [rbp - 0x158]
    rdi = v9369;

    // 0x140d92c1e: mov rsi, rdi
    rsi = v16753;

    // 0x140d92c21: xor rsi, rdx
    rsi = v16751;

    // 0x140d92c28: mov rcx, rsi
    rcx = v16764;

    // 0x140d92c2f: mov r8, rsi
    r8 = v16764;

    // 0x140d92c39: add r10, r9
    r10 = t251;

    // 0x140d92c3c: add r10, rax
    r10 = t252;

    // 0x140d92c4d: mov r10, r8
    r10 = v16827;

    // 0x140d92c5a: mov rsi, rdi
    rsi = v16753;

    // 0x140d92c5d: mov r11, rdi
    r11 = v16753;

    // 0x140d92c60: xor rsi, rax
    rsi = v16833;

    // 0x140d92c67: mov rcx, rsi
    rcx = v16846;

    // 0x140d92c6e: mov rdx, rsi
    rdx = v16846;

    // 0x140d92c82: mov r8, r11
    r8 = v16837;

    // 0x140d92c85: xor r8, rdi
    r8 = v16875;

    // 0x140d92c8c: mov rcx, r8
    rcx = v16886;

    // 0x140d92c93: mov r9, r8
    r9 = v16886;

    // 0x140d92cab: shl r13d, 0x11
    r13 = t253;

    // 0x140d92cfd: mov r8, r11
    r8 = v16837;

    // 0x140d92d00: xor r8, rdi
    r8 = v17034;

    // 0x140d92d07: mov rcx, r8
    rcx = v17045;

    // 0x140d92d0e: mov r9, r8
    r9 = v17045;

    // 0x140d92d3f: mov r9, r11
    r9 = v16837;

    // 0x140d92d42: xor r9, r8
    r9 = v17111;

    // 0x140d92d49: mov rcx, r9
    rcx = v17122;

    // 0x140d92d50: mov r10, r9
    r10 = v17122;

    // 0x140d92d78: mov r10, rdx
    r10 = v17193;

    // 0x140d92d85: mov r9, qword ptr [rbp - 0x90]
    r9 = v10161;

    // 0x140d92d8c: mov r8, r9
    r8 = v17199;

    // 0x140d92d96: mov rcx, r8
    rcx = v17210;

    // 0x140d92d9d: mov rdx, r8
    rdx = v17210;

    // 0x140d92dc2: mov rdi, r9
    rdi = v17199;

    // 0x140d92dcc: mov rcx, rdi
    rcx = v17279;

    // 0x140d92dd3: mov r8, rdi
    r8 = v17279;

    // 0x140d92e0b: mov rdi, r9
    rdi = v17199;

    // 0x140d92e15: mov rcx, rdi
    rcx = v17357;

    // 0x140d92e1c: mov r8, rdi
    r8 = v17357;

    // 0x140d92e52: mov r8, r9
    r8 = v17199;

    // 0x140d92e5c: mov rcx, r8
    rcx = v17431;

    // 0x140d92e63: mov rdi, r8
    rdi = v17431;

    // 0x140d92e9c: mov rdi, r11
    rdi = v16837;

    // 0x140d92e9f: xor rdi, rsi
    rdi = v17503;

    // 0x140d92ea6: mov rcx, rdi
    rcx = v17514;

    // 0x140d92ead: mov r8, rdi
    r8 = v17514;

    // 0x140d92ece: mov rsi, qword ptr [rbp - 0x258]
    rsi = v8948;

    // 0x140d92ee2: sub rcx, rax
    rcx = v17588;

    // 0x140d92eec: imul rcx, rdx
    rcx = v17590;

    // 0x140d92ef0: add rcx, rax
    rcx = v17611;

    // 0x140d92ef3: mov rdx, r8
    rdx = v17554;

    // 0x140d92f06: mov rdx, r14
    rdx = v16723;

    // 0x140d92f16: add rax, rcx
    rax = v17615;

    // 0x140d92f19: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9262;

    // 0x140d92f20: or rsi, qword ptr [rbp - 0x1b0]
    rsi = t254;

    // 0x140d92f27: mov rcx, r15
    rcx = v16686;

    // 0x140d92f37: mov r8, qword ptr [rbp - 0x50]
    r8 = v8916;

    // 0x140d92f52: imul rdx, rcx
    rdx = v17723;

    // 0x140d92f58: or rsi, qword ptr [rbp - 0xd8]
    rsi = t255;

    // 0x140d92f5f: sete cl
    rcx = t256;

    // 0x140d92f62: mov r10, rcx
    r10 = v17749;

    // 0x140d92f6f: mov r12, qword ptr [rbp - 0x68]
    r12 = v9084;

    // 0x140d92f73: mov rdi, r12
    rdi = v17755;

    // 0x140d92f76: xor rdi, rsi
    rdi = t257;

    // 0x140d92f79: imul rdi, rsi
    rdi = t258;

    // 0x140d92f7d: mov rcx, rdi
    rcx = v17766;

    // 0x140d92f80: shr rcx, 0x3c
    rcx = t259;

    // 0x140d92f84: mov r9, rdi
    r9 = v17766;

    // 0x140d92f87: shr r9, 0x20
    r9 = t260;

    // 0x140d92f8b: shr r9, cl
    r9 = t261;

    // 0x140d92f8e: and r10d, r8d
    r10 = t262;

    // 0x140d92f91: xor r9, rdi
    r9 = t263;

    // 0x140d92f94: imul r9, rsi
    r9 = t264;

    // 0x140d92f98: xor r9, qword ptr [rbp - 0x140]
    r9 = t265;

    // 0x140d92fa6: mov rsi, r9
    rsi = v17814;

    // 0x140d92fa9: sub rsi, rax
    rsi = t266;

    // 0x140d92fac: sub rsi, rdx
    rsi = t267;

    // 0x140d92fb9: mov r9, r11
    r9 = v16837;

    // 0x140d92fbc: xor r9, r8
    r9 = v17850;

    // 0x140d92fc3: mov rcx, r9
    rcx = v17861;

    // 0x140d92fca: mov rdi, r9
    rdi = v17861;

    // 0x140d92fde: add rcx, rsi
    rcx = t268;

    // 0x140d92ff6: imul rcx, r10
    rcx = t269;

    // 0x140d92ffa: lea rsi, [rdx + rcx]
    rsi = t270;

    // 0x140d92ffe: add rsi, rax
    rsi = t271;

    // 0x140d93007: sub rdi, rcx
    rdi = t272;

    // 0x140d93014: sub rax, rsi
    rax = t273;

    // 0x140d93017: imul rax, qword ptr [rbp - 0x248]
    rax = v17969;

    // 0x140d9301f: sub rdi, rax
    rdi = t274;

    // 0x140d9302c: add rcx, rdi
    rcx = t275;

    // 0x140d9302f: add rsi, qword ptr [rbp - 0x280]
    rsi = t276;

    // 0x140d93036: add rsi, rax
    rsi = t277;

    // 0x140d9304b: add rsi, rax
    rsi = t278;

    // 0x140d9304e: add rsi, rcx
    rsi = v18021;

    // 0x140d93055: mov r13, qword ptr [rbp - 0x240]
    r13 = v10135;

    // 0x140d9305c: sub r13, r12
    r13 = t279;

    // 0x140d9305f: mov rax, qword ptr [rbp - 0xc8]
    rax = v8884;

    // 0x140d93070: or r14, r10
    r14 = v17796;

    // 0x140d9307a: imul r14, r13
    r14 = t280;

    // 0x140d9307e: add r12, r14
    r12 = t281;

    // 0x140d93081: mov r11, qword ptr [rbp - 0x148]
    r11 = v14636;

    // 0x140d930b6: mov r8, r11
    r8 = v18106;

    // 0x140d930bd: mov rdx, r11
    rdx = v18106;

    // 0x140d930fd: mov rax, r11
    rax = v18106;

    // 0x140d9315f: mov rdx, r12
    rdx = v18098;

    // 0x140d93162: sub rsi, r12
    rsi = t282;

    // 0x140d93165: add rsi, rcx
    rsi = t283;

    // 0x140d93168: mov rcx, r13
    rcx = v18050;

    // 0x140d9316b: sub rcx, r14
    rcx = t284;

    // 0x140d9316e: imul rsi, qword ptr [rbp - 0x248]
    rsi = v18452;

    // 0x140d93176: add rdx, rsi
    rdx = t285;

    // 0x140d93179: sub rcx, rsi
    rcx = t286;

    // 0x140d93184: add rcx, rdx
    rcx = v18474;

    // 0x140d9318e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10685;

    // 0x140d93198: mov rax, qword ptr [rbp - 0x160]
    rax = v10381;

    // 0x140d931a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10533;

    // 0x140d931e6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10609;

    // 0x140d931f1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10457;

    // 0x140d931f8: mov r12, qword ptr [rbp - 0x80]
    r12 = v10761;

    // 0x140d9322d: mov r14, r15
    r14 = v18623;

    // 0x140d93269: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13151;

    // 0x140d9326d: mov r15d, ecx
    r15 = t193;

    // 0x140d93270: sub r15d, r13d
    r15 = t193;

    // 0x140d93273: add r15d, ebx
    r15 = t193;

    // 0x140d93276: sub r15d, r8d
    r15 = t193;

    // 0x140d93279: sub r15d, edx
    r15 = t193;

    // 0x140d9327c: sub r15d, r9d
    r15 = t193;

    // 0x140d9328a: sub r15d, eax
    r15 = t193;

    // 0x140d93299: mov eax, r15d
    rax = t193;

    // 0x140d9329c: sub eax, esi
    rax = t193;

    // 0x140d9329e: mov r9d, eax
    r9 = t193;

    // 0x140d932a1: and eax, 0xbbde26
    rax = t287;

    // 0x140d932a6: add eax, eax
    rax = t288;

    // 0x140d932aa: lea edx, [r15 + rsi]
    rdx = t193;

    // 0x140d932ae: add edx, 0x10bbde26
    rdx = t289;

    // 0x140d932b4: mov esi, edx
    rsi = t289;

    // 0x140d932b6: sub edx, eax
    rdx = t290;

    // 0x140d932db: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10761;

    // 0x140d932e6: mov ebx, ecx
    rbx = t193;

    // 0x140d932e8: and ebx, eax
    rbx = t291;

    // 0x140d932f0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18578;

    // 0x140d93300: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18667;

    // 0x140d9331b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18710;

    // 0x140d9332b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18763;

    // 0x140d9333f: mov rcx, qword ptr [rbp - 8]
    rcx = v18827;

    // 0x140d93349: mov ecx, r15d
    rcx = t193;

    // 0x140d9334c: and ecx, eax
    rcx = t292;

    // 0x140d93368: and r9d, eax
    r9 = t293;

    // 0x140d93372: and esi, eax
    rsi = t294;

    // 0x140d9337a: and edx, eax
    rdx = t295;

    // 0x140d93380: mov rax, qword ptr [rbp - 0x70]
    rax = v10533;

    // 0x140d93396: mov r15, rax
    r15 = v19393;

    // 0x140d933a0: mov rax, qword ptr [rbp - 0x160]
    rax = v10381;

    // 0x140d933ac: mov r8, rcx
    r8 = v19417;

    // 0x140d933bf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10609;

    // 0x140d933c9: mov rbx, rcx
    rbx = v19459;

    // 0x140d933d3: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10457;

    // 0x140d93406: mov r9, r11
    r9 = v19543;

    // 0x140d93427: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13151;

    // 0x140d9342b: shr ecx, 0x1d
    rcx = t296;

    // 0x140d93437: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19103;

    // 0x140d93451: mov r14, rdx
    r14 = v19634;

    // 0x140d93457: mov rdx, rcx
    rdx = v19672;

    // 0x140d93477: mov r10, qword ptr [rbp - 0x18]
    r10 = v19135;

    // 0x140d93485: mov r11, qword ptr [rbp - 0x70]
    r11 = v10533;

    // 0x140d934a1: mov rdi, rbx
    rdi = v19784;

    // 0x140d934f4: mov r11, qword ptr [rbp - 0x40]
    r11 = v19183;

    // 0x140d934fe: mov rdi, rcx
    rdi = v19917;

    // 0x140d9351d: mov r12, qword ptr [rbp - 0x80]
    r12 = v10761;

    // 0x140d9352c: mov r8, qword ptr [rbp - 0x50]
    r8 = v19734;

    // 0x140d9354f: mov r12, rdx
    r12 = v20019;

    // 0x140d9356c: mov r15, qword ptr [rbp - 0x20]
    r15 = v19215;

    // 0x140d9359e: mov r8, qword ptr [rbp - 0x150]
    r8 = v19577;

    // 0x140d935ab: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10609;

    // 0x140d935b5: mov r14, r11
    r14 = v19907;

    // 0x140d935bc: mov r11, qword ptr [rbp - 0xa0]
    r11 = v19672;

    // 0x140d935c6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v19704;

    // 0x140d935f5: mov r14, rbx
    r14 = v20248;

    // 0x140d93631: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10457;

    // 0x140d93646: mov rdx, qword ptr [rbp - 0x28]
    rdx = v19481;

    // 0x140d9365c: mov r13, r11
    r13 = v20174;

    // 0x140d93667: mov r10, qword ptr [rbp - 0x10]
    r10 = v19887;

    // 0x140d93682: mov r12, qword ptr [rbp - 0xd8]
    r12 = v20107;

    // 0x140d936aa: mov r15, rdx
    r15 = v20525;

    // 0x140d936af: mov ecx, dword ptr [rbp - 0x1e0]
    rcx = t291;

    // 0x140d936de: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v20372;

    // 0x140d936f2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v20079;

    // 0x140d936ff: mov rax, qword ptr [rbp - 8]
    rax = v19249;

    // 0x140d9370c: mov r14, r15
    r14 = v20532;

    // 0x140d93716: mov r8, qword ptr [rbp - 0x80]
    r8 = v20330;

    // 0x140d9373b: mov rax, qword ptr [rbp - 0x1b0]
    rax = v19609;

    // 0x140d93742: mov r10, qword ptr [rbp - 0xd0]
    r10 = v19852;

    // 0x140d93749: add eax, r10d
    rax = t296;

    // 0x140d9374c: add eax, edx
    rax = t296;

    // 0x140d9374e: sub eax, r13d
    rax = t296;

    // 0x140d93751: add eax, r11d
    rax = t296;

    // 0x140d93754: add eax, esi
    rax = t296;

    // 0x140d93756: sub eax, dword ptr [rbp - 0x1d8]
    rax = t296;

    // 0x140d9377f: sub eax, dword ptr [rbp - 0x50]
    rax = t296;

    // 0x140d93782: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19887;

    // 0x140d93786: add eax, edx
    rax = t296;

    // 0x140d93788: mov r15, qword ptr [rbp - 0x70]
    r15 = v19919;

    // 0x140d9378c: sub eax, r15d
    rax = t296;

    // 0x140d9378f: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v20026;

    // 0x140d93796: sub eax, r11d
    rax = t296;

    // 0x140d93799: add eax, r9d
    rax = t296;

    // 0x140d9379c: sub eax, r12d
    rax = t296;

    // 0x140d9379f: sub eax, dword ptr [rbp - 0x90]
    rax = t296;

    // 0x140d937a8: add eax, ebx
    rax = t296;

    // 0x140d937aa: mov r9, qword ptr [rbp - 0x80]
    r9 = v20330;

    // 0x140d937ae: sub eax, r9d
    rax = t296;

    // 0x140d937b1: sub eax, r14d
    rax = t296;

    // 0x140d937b4: add eax, dword ptr [rbp - 0xb0]
    rax = t296;

    // 0x140d937bd: sub eax, esi
    rax = t296;

    // 0x140d937bf: sub eax, edi
    rax = t296;

    // 0x140d937c1: mov r8d, eax
    r8 = t296;

    // 0x140d937c4: and r8d, r13d
    r8 = t297;

    // 0x140d937d1: mov r14, qword ptr [rbp - 0x168]
    r14 = v19317;

    // 0x140d937f5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v20079;

    // 0x140d93813: mov r11, qword ptr [rbp - 0x30]
    r11 = v13151;

    // 0x140d93817: shr r11d, 0x1c
    r11 = t298;

    // 0x140d9381b: mov rbx, qword ptr [rbp - 0x138]
    rbx = v19298;

    // 0x140d9383a: sub eax, r8d
    rax = t296;

    // 0x140d93854: sub eax, edx
    rax = t296;

    // 0x140d93856: mov edx, eax
    rdx = t296;

    // 0x140d93858: and edx, ebx
    rdx = t299;

    // 0x140d93860: mov r11, r14
    r11 = v20964;

    // 0x140d93863: mov r14d, dword ptr [rbp - 0xc0]
    r14 = t294;

    // 0x140d9386d: mov r13d, eax
    r13 = t296;

    // 0x140d93870: adc r13d, 2
    r13 = t300;

    // 0x140d93874: shr r11d, 0x1c
    r11 = t301;

    // 0x140d93878: lea eax, [r11 + rax*2]
    rax = t302;

    // 0x140d9387c: and eax, 5
    rax = t303;

    // 0x140d9387f: mov esi, eax
    rsi = t303;

    // 0x140d93889: mov rax, qword ptr [rbp - 0x48]
    rax = v19351;

    // 0x140d93890: seta bl
    rbx = t304;

    // 0x140d93893: mov edx, r13d
    rdx = t300;

    // 0x140d93896: sub r13d, ebx
    r13 = t305;

    // 0x140d93899: sub r13d, esi
    r13 = t306;

    // 0x140d9389c: mov esi, r13d
    rsi = t306;

    // 0x140d9389f: shl r13, 0x1d
    r13 = t307;

    // 0x140d938a3: or rax, r13
    rax = t308;

    // 0x140d938af: and edx, eax
    rdx = t309;

    // 0x140d938b7: and esi, eax
    rsi = t310;

    // 0x140d938bf: mov r12, qword ptr [rbp - 0x170]
    r12 = v19763;

    // 0x140d938fb: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v19373;

    // 0x140d9392b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v19672;

    // 0x140d93948: mov r13, qword ptr [rbp - 0x228]
    r13 = v13881;

    // 0x140d9394f: mov r14, qword ptr [rbp - 0x2a8]
    r14 = v14062;

    // 0x140d93956: mov r12, qword ptr [rbp - 0x298]
    r12 = v14613;

    // 0x140d93969: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19734;

    // 0x140d93981: mov r8, qword ptr [rbp - 0x68]
    r8 = v19704;

    // 0x140d93985: mov rdi, qword ptr [rbp - 0x290]
    rdi = v19991;

    // 0x140d939b2: mov r11, qword ptr [rbp - 0x10]
    r11 = v19887;

    // 0x140d939b6: mov r8, qword ptr [rbp - 0x150]
    r8 = v20227;

    // 0x140d939e9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v19919;

    // 0x140d93a2d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v20107;

    // 0x140d93a4e: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v20703;

    // 0x140d93a6f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v16602;

    // 0x140d93a76: mov r8, qword ptr [rbp - 0x198]
    r8 = v16938;

    // 0x140d93a7d: lea esi, [r8 + rsi + 0x50ba0000]
    rsi = t311;

    // 0x140d93a85: seta r8b
    r8 = t312;

    // 0x140d93a93: mov r14, qword ptr [rbp - 0x2a0]
    r14 = v14758;

    // 0x140d93aa2: sete sil
    rsi = t313;

    // 0x140d93aa6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v20330;

    // 0x140d93ab0: mov r8d, dword ptr [rbp - 0x10c]
    r8 = t297;

    // 0x140d93abe: seta sil
    rsi = t314;

    // 0x140d93ad8: or r14b, sil
    r14 = t315;

    // 0x140d93ae8: sete sil
    rsi = t313;

    // 0x140d93af6: mov eax, dword ptr [rbp - 0x90]
    rax = t299;

    // 0x140d93b0c: mov r8, qword ptr [rbp - 0x208]
    r8 = v16801;

    // 0x140d93b39: sete cl
    rcx = t316;

    // 0x140d93b3c: and bl, cl
    rbx = t317;

    // 0x140d93b3e: mov r10d, dword ptr [rbp - 0xc0]
    r10 = t309;

    // 0x140d93b4c: seta cl
    rcx = t318;

    // 0x140d93b4f: or cl, bl
    rcx = t319;

    // 0x140d93b7e: add dl, cl
    rdx = t319;

    // 0x140d93b83: adc sil, r14b
    rsi = t320;

    // 0x140d93b86: sub sil, dl
    rsi = t321;

    // 0x140d93b89: movzx eax, sil
    rax = t322;

    // 0x140d93b8d: shl rax, 0x3a
    rax = t323;

    // 0x140d93b9b: mov r11, qword ptr [rbp - 0x48]
    r11 = v21289;

    // 0x140d93b9f: and r11, rcx
    r11 = t324;

    // 0x140d93ba2: or r11, rax
    r11 = t325;

    // 0x140d93baf: mov r10, qword ptr [rbp - 0x158]
    r10 = v9369;

    // 0x140d93bb6: mov rsi, r10
    rsi = v22197;

    // 0x140d93bb9: xor rsi, rax
    rsi = v22195;

    // 0x140d93bc0: mov rcx, rsi
    rcx = v22208;

    // 0x140d93bc7: mov rdx, rsi
    rdx = v22208;

    // 0x140d93bdb: mov r8, r10
    r8 = v22197;

    // 0x140d93bde: xor r8, rdi
    r8 = v22237;

    // 0x140d93be5: mov rcx, r8
    rcx = v22248;

    // 0x140d93bec: mov r9, r8
    r9 = v22248;

    // 0x140d93c1e: mov rsi, r11
    rsi = v22188;

    // 0x140d93c21: imul rsi, rax
    rsi = t326;

    // 0x140d93c25: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v10148;

    // 0x140d93c2c: sub rsi, rdi
    rsi = t327;

    // 0x140d93c2f: mov r8, qword ptr [rbp - 0x60]
    r8 = v17598;

    // 0x140d93c33: imul rsi, r8
    rsi = v22325;

    // 0x140d93c3b: sub rax, rdi
    rax = t328;

    // 0x140d93c3e: sub rax, rsi
    rax = t329;

    // 0x140d93c4b: add rdx, rax
    rdx = t330;

    // 0x140d93c4e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v17645;

    // 0x140d93c55: imul rdx, r11
    rdx = v22361;

    // 0x140d93c59: add rdx, rsi
    rdx = t331;

    // 0x140d93c66: imul rsi, rdi
    rsi = t332;

    // 0x140d93c6a: add rdi, rdx
    rdi = t333;

    // 0x140d93c6d: sub rsi, rdx
    rsi = t334;

    // 0x140d93c70: mov rax, rdx
    rax = v22375;

    // 0x140d93c73: neg rax
    rax = t335;

    // 0x140d93c76: mov rdx, rax
    rdx = v22407;

    // 0x140d93c79: mov r9, qword ptr [rbp - 0xe8]
    r9 = v17703;

    // 0x140d93c80: imul rdx, r9
    rdx = v22415;

    // 0x140d93c84: add rdi, rdx
    rdi = t336;

    // 0x140d93c87: sub rsi, rdx
    rsi = t337;

    // 0x140d93c8a: sub rax, rdx
    rax = t338;

    // 0x140d93c8d: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v17796;

    // 0x140d93c94: imul rsi, rbx
    rsi = t339;

    // 0x140d93c98: add rdi, rsi
    rdi = t340;

    // 0x140d93c9b: sub rax, rsi
    rax = t341;

    // 0x140d93c9e: mov r14, qword ptr [rbp - 0x278]
    r14 = v9730;

    // 0x140d93ca5: imul rax, r14
    rax = v22461;

    // 0x140d93ca9: add rax, rdi
    rax = t342;

    // 0x140d93cc4: sub rdi, r10
    rdi = v22489;

    // 0x140d93cc7: imul rdi, r8
    rdi = v22491;

    // 0x140d93ccb: lea rdx, [rdi + r10]
    rdx = v22499;

    // 0x140d93cdf: imul rcx, r11
    rcx = v22515;

    // 0x140d93cec: mov rsi, rcx
    rsi = v22543;

    // 0x140d93cef: sub rsi, r10
    rsi = v22551;

    // 0x140d93cf2: add rsi, qword ptr [rbp - 0x230]
    rsi = v14506;

    // 0x140d93d07: imul rsi, r9
    rsi = v22561;

    // 0x140d93d0b: add rdx, rsi
    rdx = v22575;

    // 0x140d93d11: add rdi, rcx
    rdi = v22587;

    // 0x140d93d14: imul rdi, rbx
    rdi = t343;

    // 0x140d93d18: add rdx, rdi
    rdx = t344;

    // 0x140d93d1b: sub rcx, rdi
    rcx = t345;

    // 0x140d93d1e: imul rcx, r14
    rcx = v22615;

    // 0x140d93d22: add rcx, rdx
    rcx = t346;

    // 0x140d93d2a: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v11243;

    // 0x140d93d38: mov r9, rdi
    r9 = v22637;

    // 0x140d93d7e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v20345;

    // 0x140d93d8c: mov r13, qword ptr [rbp - 0x78]
    r13 = v19417;

    // 0x140d93d93: mov r14, qword ptr [rbp - 0x28]
    r14 = v19481;

    // 0x140d93dcd: or rdx, r8
    rdx = v22715;

    // 0x140d93e02: mov r12, qword ptr [rbp - 0x2b0]
    r12 = v8851;

    // 0x140d93e09: mov r8, qword ptr [rbp - 0x38]
    r8 = v18029;

    // 0x140d93e11: mov r8, qword ptr [rbp - 0x240]
    r8 = v18494;

    // 0x140d93e22: mov rax, qword ptr [rbp - 0x2d0]
    rax = v9882;

    // 0x140d93e51: or rdx, rax
    rdx = v23031;

    // 0x140d93e66: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v10213;

    // 0x140d93e6d: sub rcx, rdx
    rcx = v23058;

    // 0x140d93e70: imul rcx, qword ptr [rbp - 0x60]
    rcx = v23064;

    // 0x140d93e7c: mov r14, qword ptr [rbp - 0xb8]
    r14 = v17645;

    // 0x140d93e83: imul rax, r14
    rax = v23080;

    // 0x140d93e98: add rdx, rax
    rdx = v23094;

    // 0x140d93e9b: sub rcx, rax
    rcx = v23104;

    // 0x140d93ea1: mov rsi, rax
    rsi = v23124;

    // 0x140d93ea4: mov r15, qword ptr [rbp - 0xe8]
    r15 = v17703;

    // 0x140d93eaf: add rdx, rsi
    rdx = v23136;

    // 0x140d93eb2: sub rcx, rsi
    rcx = v23116;

    // 0x140d93eb5: sub rax, rsi
    rax = v23124;

    // 0x140d93eb8: mov r11, qword ptr [rbp - 0xe0]
    r11 = v17796;

    // 0x140d93ec3: add rdx, rcx
    rdx = v23166;

    // 0x140d93ec6: sub rax, rcx
    rax = v23156;

    // 0x140d93ec9: mov r13, qword ptr [rbp - 0x278]
    r13 = v9730;

    // 0x140d93ed4: add rax, rdx
    rax = v23170;

    // 0x140d93eeb: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v10226;

    // 0x140d93ef2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v14636;

    // 0x140d93ef9: sub rcx, rsi
    rcx = v23220;

    // 0x140d93f02: mov rdx, qword ptr [rbp - 0x250]
    rdx = v9697;

    // 0x140d93f09: or rax, rdx
    rax = v23241;

    // 0x140d93f10: add rax, rsi
    rax = v23222;

    // 0x140d93f2c: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v10239;

    // 0x140d93f33: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v10200;

    // 0x140d93f3a: sub rdi, rcx
    rdi = t347;

    // 0x140d93f3d: add rdi, rax
    rdi = t348;

    // 0x140d93f40: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v10252;

    // 0x140d93f47: sub rsi, rcx
    rsi = t349;

    // 0x140d93f4a: mov r8, qword ptr [rbp - 0x188]
    r8 = v18076;

    // 0x140d93f51: imul r8, rsi
    r8 = t350;

    // 0x140d93f55: sub rdi, r8
    rdi = t351;

    // 0x140d93f62: add rax, rdi
    rax = t352;

    // 0x140d93f65: imul rax, qword ptr [rbp - 0x248]
    rax = v23328;

    // 0x140d93f6d: add rcx, r8
    rcx = t353;

    // 0x140d93f70: sub rsi, r8
    rsi = t354;

    // 0x140d93f73: add rcx, rax
    rcx = t355;

    // 0x140d93f76: sub rsi, rax
    rsi = t356;

    // 0x140d93f7d: add rsi, rcx
    rsi = v23356;

    // 0x140d93f88: mov al, byte ptr [rbp - 0x124]
    rax = t357;

    // 0x140d93f8e: or al, byte ptr [rbp - 0x128]
    rax = t357;

    // 0x140d93f94: or al, byte ptr [rbp - 0x12c]
    rax = t357;

    // 0x140d93f9a: and al, byte ptr [rbp - 0x258]
    rax = t357;

    // 0x140d93faa: mov r8, qword ptr [rbp - 0x280]
    r8 = v10122;

    // 0x140d93fbc: mov r10, qword ptr [rbp - 0x218]
    r10 = v17239;

    // 0x140d93fe4: imul edi, r11d
    rdi = t358;

    // 0x140d93fe8: add edi, esi
    rdi = t359;

    // 0x140d93ff6: mov rdi, qword ptr [rbp - 0x2f0]
    rdi = v10274;

    // 0x140d9401a: imul esi, r11d
    rsi = t360;

    // 0x140d9401e: add esi, edx
    rsi = t361;

    // 0x140d94028: mov rsi, rdi
    rsi = v23525;

    // 0x140d94042: imul esi, r11d
    rsi = t362;

    // 0x140d94046: add esi, edx
    rsi = t363;

    // 0x140d94055: mov r9, qword ptr [rbp - 0x2f8]
    r9 = v10287;

    // 0x140d9406c: imul esi, r11d
    rsi = t364;

    // 0x140d94070: add esi, edx
    rsi = t365;

    // 0x140d94087: add rsi, qword ptr [rbp - 0x210]
    rsi = t366;

    // 0x140d9409d: mov edi, esi
    rdi = t367;

    // 0x140d9409f: sub edi, r9d
    rdi = t368;

    // 0x140d940a2: sub edi, edx
    rdi = t369;

    // 0x140d940a4: imul edi, r11d
    rdi = t370;

    // 0x140d940a8: add edi, edx
    rdi = t371;

    // 0x140d940aa: add edi, r9d
    rdi = t372;

    // 0x140d940d3: shr rsi, 0x20
    rsi = t373;

    // 0x140d940d7: sub esi, edx
    rsi = t374;

    // 0x140d940d9: sub esi, edi
    rsi = t375;

    // 0x140d940db: imul esi, r11d
    rsi = t376;

    // 0x140d940df: add esi, edi
    rsi = t377;

    // 0x140d940e1: add esi, edx
    rsi = t378;

    // 0x140d94168: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17598;

    // 0x140d9416c: or rdx, r14
    rdx = v24051;

    // 0x140d94179: add rcx, rax
    rcx = v24060;

    // 0x140d9417c: imul rdx, rcx
    rdx = v24062;

    // 0x140d94183: mov rdi, rdx
    rdi = v24070;

    // 0x140d94193: imul rcx, r15
    rcx = v24086;

    // 0x140d941a7: imul rdx, r11
    rdx = t379;

    // 0x140d941ab: sub rax, rdx
    rax = t380;

    // 0x140d941b8: add rsi, rax
    rsi = t381;

    // 0x140d941bb: imul rsi, r13
    rsi = v24130;

    // 0x140d941bf: mov rax, r8
    rax = v24041;

    // 0x140d941c2: add rax, qword ptr [rbp - 0x288]
    rax = v10187;

    // 0x140d941cf: add rax, rdx
    rax = t382;

    // 0x140d941d2: add rax, rsi
    rax = t383;

    // 0x140d941d5: mov rcx, rax
    rcx = v24176;

    // 0x140d941e2: add rax, rcx
    rax = t384;

    // 0x140d941e5: add rax, qword ptr [rbp - 0x38]
    rax = t385;

    // 0x140d941f0: pop rbp
    rbp = v8824;

    // 0x1404258d4: mov rsp, r12
    rsp = v22958;

    // 0x1404258d7: call 0x14038d18e
    rsp = 0x7fff001fee38;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v22973;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v22475;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7205;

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
    r9 = v22997;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v22627;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7663;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v23192;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v23254;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7760;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v23376;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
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
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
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
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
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
    *(uint8_t*)0x7fff001feecf = t407;
    *(uint8_t*)0x7fff001feece = t408;
    *(uint8_t*)0x7fff001feecd = t409;
    *(uint8_t*)0x7fff001feecc = t410;
    *(uint8_t*)0x7fff001feecb = t411;
    *(uint8_t*)0x7fff001feeca = t412;
    *(uint8_t*)0x7fff001feec9 = t413;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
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
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t428;
    *(uint8_t*)0x7fff001fef3e = t429;
    *(uint8_t*)0x7fff001fef3d = t430;
    *(uint8_t*)0x7fff001fef3c = t431;
    *(uint8_t*)0x7fff001fef3b = t432;
    *(uint8_t*)0x7fff001fef3a = t433;
    *(uint8_t*)0x7fff001fef39 = t434;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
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
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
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
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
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

    // 0x140462a80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f8d9b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f8d9c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d8812: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d8825: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t470;
    *(uint8_t*)0x7fff001fece6 = t471;
    *(uint8_t*)0x7fff001fece5 = t472;
    *(uint8_t*)0x7fff001fece4 = t473;
    *(uint8_t*)0x7fff001fece3 = t474;
    *(uint8_t*)0x7fff001fece2 = t475;
    *(uint8_t*)0x7fff001fece1 = t476;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1428d8848: cmp r14, rax
    *(bytes<0>*)<sym> = 0xca6636baa2672743;

    // 0x1428d884e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2826;

    // 0x1428d8861: cmp r14, rax
    *(bytes<0>*)<sym> = 0xca6636baa2672744;

    // 0x1428d8884: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t477;
    *(uint8_t*)0x7fff001fee0e = t478;
    *(uint8_t*)0x7fff001fee0d = t479;
    *(uint8_t*)0x7fff001fee0c = t480;
    *(uint8_t*)0x7fff001fee0b = t481;
    *(uint8_t*)0x7fff001fee0a = t482;
    *(uint8_t*)0x7fff001fee09 = t483;
    *(uint64_t*)0x7fff001fee08 = v2873;

    // 0x1428d8898: imul ecx, edi, 0x526979a7
    *(bytes<0>*)<sym> = t484;

    // 0x1428d889e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2d = t487;
    *(uint8_t*)0x7fff001fee2c = t488;
    *(uint8_t*)0x7fff001fee2b = t489;
    *(uint8_t*)0x7fff001fee2a = t490;
    *(uint8_t*)0x7fff001fee29 = t491;
    *(uint64_t*)0x7fff001fee28 = v2911;

    // 0x1428d88bc: imul r8d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1428d88c0: lea edx, [rdi + r8]
    *(bytes<0>*)<sym> = t493;

    // 0x1428d88c4: add edx, 0xaf05a788
    *(bytes<0>*)<sym> = t494;

    // 0x1428d88f9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2997;

    // 0x1428d8904: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t495;
    *(uint8_t*)0x7fff001fecf6 = t496;
    *(uint8_t*)0x7fff001fecf5 = t497;
    *(uint8_t*)0x7fff001fecf4 = t498;
    *(uint8_t*)0x7fff001fecf3 = t499;
    *(uint8_t*)0x7fff001fecf2 = t500;
    *(uint8_t*)0x7fff001fecf1 = t501;
    *(uint64_t*)0x7fff001fecf0 = v3021;

    // 0x1428d8921: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t502;
    *(uint8_t*)0x7fff001fecde = t503;
    *(uint8_t*)0x7fff001fecdd = t504;
    *(uint8_t*)0x7fff001fecdc = t505;
    *(uint8_t*)0x7fff001fecdb = t506;
    *(uint8_t*)0x7fff001fecda = t507;
    *(uint8_t*)0x7fff001fecd9 = t508;
    *(uint64_t*)0x7fff001fecd8 = v3042;

    // 0x1428d892c: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3061;

    // 0x1428d8938: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t509;
    *(uint8_t*)0x7fff001fee1e = t510;
    *(uint8_t*)0x7fff001fee1d = t511;
    *(uint8_t*)0x7fff001fee1c = t512;
    *(uint8_t*)0x7fff001fee1b = t513;
    *(uint8_t*)0x7fff001fee1a = t514;
    *(uint8_t*)0x7fff001fee19 = t515;
    *(uint64_t*)0x7fff001fee18 = v3074;

    // 0x1428d8941: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t516;
    *(uint8_t*)0x7fff001fedb6 = t517;
    *(uint8_t*)0x7fff001fedb5 = t518;
    *(uint8_t*)0x7fff001fedb4 = t519;
    *(uint8_t*)0x7fff001fedb3 = t520;
    *(uint8_t*)0x7fff001fedb2 = t521;
    *(uint8_t*)0x7fff001fedb1 = t522;
    *(uint64_t*)0x7fff001fedb0 = v3087;

    // 0x1428d894a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t523;
    *(uint8_t*)0x7fff001fedae = t524;
    *(uint8_t*)0x7fff001fedad = t525;
    *(uint8_t*)0x7fff001fedac = t526;
    *(uint8_t*)0x7fff001fedab = t527;
    *(uint8_t*)0x7fff001fedaa = t528;
    *(uint8_t*)0x7fff001feda9 = t529;
    *(uint64_t*)0x7fff001feda8 = v3100;

    // 0x1428d8959: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t530;
    *(uint8_t*)0x7fff001fedf6 = t531;
    *(uint8_t*)0x7fff001fedf5 = t532;
    *(uint8_t*)0x7fff001fedf4 = t533;
    *(uint8_t*)0x7fff001fedf3 = t534;
    *(uint8_t*)0x7fff001fedf2 = t535;
    *(uint8_t*)0x7fff001fedf1 = t536;
    *(uint64_t*)0x7fff001fedf0 = v3113;

    // 0x1428d8965: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3126;

    // 0x1428d8974: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3139;

    // 0x1428d8980: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3152;

    // 0x1428d898f: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t537;
    *(uint8_t*)0x7fff001fecd6 = t538;
    *(uint8_t*)0x7fff001fecd5 = t539;
    *(uint8_t*)0x7fff001fecd4 = t540;
    *(uint8_t*)0x7fff001fecd3 = t541;
    *(uint8_t*)0x7fff001fecd2 = t542;
    *(uint8_t*)0x7fff001fecd1 = t543;
    *(uint64_t*)0x7fff001fecd0 = v3165;

    // 0x1428d899e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t544;
    *(uint8_t*)0x7fff001fecce = t545;
    *(uint8_t*)0x7fff001feccd = t546;
    *(uint8_t*)0x7fff001feccc = t547;
    *(uint8_t*)0x7fff001feccb = t548;
    *(uint8_t*)0x7fff001fecca = t549;
    *(uint8_t*)0x7fff001fecc9 = t550;
    *(uint64_t*)0x7fff001fecc8 = v3178;

    // 0x1428d89ad: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t551;
    *(uint8_t*)0x7fff001fee06 = t552;
    *(uint8_t*)0x7fff001fee05 = t553;
    *(uint8_t*)0x7fff001fee04 = t554;
    *(uint8_t*)0x7fff001fee03 = t555;
    *(uint8_t*)0x7fff001fee02 = t556;
    *(uint8_t*)0x7fff001fee01 = t557;
    *(uint64_t*)0x7fff001fee00 = v3191;

    // 0x1428d89de: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d89e1: adc r11d, r8d
    *(bytes<0>*)<sym> = t558;

    // 0x1428d8a0b: cmp r14, rbx
    *(bytes<0>*)<sym> = 0xee77e1ec1d8badf1;

    // 0x1428d8a11: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3318;

    // 0x1428d8a24: cmp r14, rbx
    *(bytes<0>*)<sym> = 0xee77e1ec1d8badf2;

    // 0x1428d8a2d: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3350;

    // 0x1428d8a5e: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3348;

    // 0x1428d8aa1: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3479;

    // 0x1428d8ab8: cmp r13, r11
    *(bytes<0>*)<sym> = v3509;

    // 0x1428d8abb: adc eax, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x1428d8ae7: and r14d, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x1428d8aea: and ebx, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x1428d8aed: and eax, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x1428d8af4: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3624;

    // 0x1428d8aff: shr edx, 0x11
    *(bytes<0>*)<sym> = t561;

    // 0x1428d8b06: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d8b0d: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d8b14: sub edx, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x1428d8b17: shl edx, 0x11
    *(bytes<0>*)<sym> = t563;

    // 0x1428d8b1a: or edx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x1428d8b1c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t565;
    *(uint8_t*)0x7fff001fee2e = t566;
    *(uint8_t*)0x7fff001fee2d = t567;
    *(uint8_t*)0x7fff001fee2c = t568;
    *(uint8_t*)0x7fff001fee2b = t569;
    *(uint8_t*)0x7fff001fee2a = t570;
    *(uint8_t*)0x7fff001fee29 = t571;
    *(uint64_t*)0x7fff001fee28 = v3713;

    // 0x1428d8b6d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t572;
    *(uint8_t*)0x7fff001fee0e = t573;
    *(uint8_t*)0x7fff001fee0d = t574;
    *(uint8_t*)0x7fff001fee0c = t575;
    *(uint8_t*)0x7fff001fee0b = t576;
    *(uint8_t*)0x7fff001fee0a = t577;
    *(uint8_t*)0x7fff001fee09 = t578;
    *(uint64_t*)0x7fff001fee08 = v3792;

    // 0x1428d8b71: and r15d, 1
    *(bytes<0>*)<sym> = t579;

    // 0x1428d8bb2: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1428d8c2f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4025;

    // 0x1428d8c42: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t580;
    *(uint8_t*)0x7fff001fede6 = t581;
    *(uint8_t*)0x7fff001fede5 = t582;
    *(uint8_t*)0x7fff001fede4 = t583;
    *(uint8_t*)0x7fff001fede3 = t584;
    *(uint8_t*)0x7fff001fede2 = t585;
    *(uint8_t*)0x7fff001fede1 = t586;
    *(uint64_t*)0x7fff001fede0 = v4042;

    // 0x1428d8c9d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d8d0a: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v3639;

    // 0x1428d8d18: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4315;

    // 0x1428d8d3e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4349;

    // 0x1428d8d70: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4404;

    // 0x1428d8da7: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v4474;

    // 0x1428d8ea6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x99580aaefc39b2e;

    // 0x1428d8edc: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4833;

    // 0x1428d8f24: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4921;

    // 0x1428d8f4a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d8f50: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4984;

    // 0x1428d8f9c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d8fa2: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5088;

    // 0x1428d8fea: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d8ff0: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v5185;

    // 0x1428d9024: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5245;

    // 0x1428d9035: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5276;

    // 0x1428d90be: cmp rax, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x1428d90c4: mov r11d, edx
    *(bytes<0>*)<sym> = t588;

    // 0x1428d90c7: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed74 = t589;
    *(uint32_t*)0x7fff001fed74 = t588;

    // 0x1428d9108: cmp r10, rax
    *(bytes<0>*)<sym> = t590;

    // 0x1428d910e: mov r15d, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1428d9111: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = t591;

    // 0x1428d914b: mov dword ptr [rdi + rsi], ecx
    *(uint8_t*)0x7fff001fed83 = t569;
    *(uint8_t*)0x7fff001fed82 = t570;
    *(uint8_t*)0x7fff001fed81 = t571;
    *(uint32_t*)0x7fff001fed80 = v3712;

    // 0x1428d9156: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fed87 = t592;
    *(uint8_t*)0x7fff001fed86 = t593;
    *(uint8_t*)0x7fff001fed85 = t594;
    *(uint8_t*)0x7fff001fed84 = t595;
    *(uint8_t*)0x7fff001fed83 = t596;
    *(uint8_t*)0x7fff001fed82 = t597;
    *(uint8_t*)0x7fff001fed81 = t598;
    *(uint64_t*)0x7fff001fed80 = v5606;

    // 0x1428d916e: cmp r10, rax
    *(bytes<0>*)<sym> = t599;

    // 0x1428d9179: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7c = t600;
    *(uint32_t*)0x7fff001fed7c = t601;

    // 0x1428d9188: movzx eax, al
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x1428d9190: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5680;

    // 0x1428d91c3: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t604;
    *(uint8_t*)0x7fff001fedbe = t605;
    *(uint8_t*)0x7fff001fedbd = t606;
    *(uint8_t*)0x7fff001fedbc = t607;
    *(uint8_t*)0x7fff001fedbb = t608;
    *(uint8_t*)0x7fff001fedba = t609;
    *(uint8_t*)0x7fff001fedb9 = t610;
    *(uint64_t*)0x7fff001fedb8 = v5749;

    // 0x1428d9208: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5830;

    // 0x1428d928b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5980;

    // 0x1428d92a2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8a9e8cb7af1374e4;

    // 0x1428d92e5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x882b027ebcd7efe;

    // 0x1428d9322: mov qword ptr [rcx + r8], r12
    *(uint64_t*)0x7fff001fecc0 = v6149;

    // 0x1428d933d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5b4ae2c1f9aa4890;

    // 0x1428d937f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6270;

    // 0x1428d93c0: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v6364;

    // 0x1428d9409: and r10d, 0x37edeab
    *(bytes<0>*)<sym> = t611;

    // 0x1428d9410: cmp rdx, r8
    *(bytes<0>*)<sym> = t612;

    // 0x1428d9413: adc eax, 0
    *(bytes<0>*)<sym> = t613;

    // 0x1428d9419: cmp rdx, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x1428d941c: sbb eax, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x1428d941f: add eax, 0x3bf6f55
    *(bytes<0>*)<sym> = t616;

    // 0x1428d9453: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v6550;

    // 0x1428d94ab: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v6638;

    // 0x1428d94b5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6653;

    // 0x1428d94ca: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6690;

    // 0x1428d94eb: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6743;

    // 0x1428d9500: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6636;

    // 0x1428d9508: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6779;

    // 0x1428d951d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6804;

    // 0x1428d953f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t617;
    *(uint8_t*)0x7fff001fee06 = t618;
    *(uint8_t*)0x7fff001fee05 = t619;
    *(uint8_t*)0x7fff001fee04 = t620;
    *(uint8_t*)0x7fff001fee03 = t621;
    *(uint8_t*)0x7fff001fee02 = t622;
    *(uint8_t*)0x7fff001fee01 = t623;
    *(uint64_t*)0x7fff001fee00 = v6849;

    // 0x1428d9594: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6980;

    // 0x1428d9598: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t624;
    *(uint8_t*)0x7fff001fee4e = t625;
    *(uint8_t*)0x7fff001fee4d = t626;
    *(uint8_t*)0x7fff001fee4c = t627;
    *(uint8_t*)0x7fff001fee4b = t628;
    *(uint8_t*)0x7fff001fee4a = t629;
    *(uint8_t*)0x7fff001fee49 = t630;
    *(uint64_t*)0x7fff001fee48 = v6970;

    // 0x1428d95c2: mov ebx, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x1428d95c7: movzx esi, bl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x1428d95ca: and esi, 1
    *(bytes<0>*)<sym> = t634;

    // 0x1428d95d4: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v6257;

    // 0x1428d95de: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v7065;

    // 0x1428d95fc: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t635;
    *(uint8_t*)0x7fff001fee76 = t636;
    *(uint8_t*)0x7fff001fee75 = t637;
    *(uint8_t*)0x7fff001fee74 = t638;
    *(uint8_t*)0x7fff001fee73 = t639;
    *(uint8_t*)0x7fff001fee72 = t640;
    *(uint8_t*)0x7fff001fee71 = t641;
    *(uint64_t*)0x7fff001fee70 = v7104;

    // 0x1428d962f: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7171;

    // 0x1428d9659: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t642;
    *(uint8_t*)0x7fff001fee96 = t643;
    *(uint8_t*)0x7fff001fee95 = t644;
    *(uint8_t*)0x7fff001fee94 = t645;
    *(uint8_t*)0x7fff001fee93 = t646;
    *(uint8_t*)0x7fff001fee92 = t647;
    *(uint8_t*)0x7fff001fee91 = t648;
    *(uint64_t*)0x7fff001fee90 = v7205;

    // 0x1428d9692: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v7266;

    // 0x1428d96bb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t649;
    *(uint8_t*)0x7fff001fedb6 = t650;
    *(uint8_t*)0x7fff001fedb5 = t651;
    *(uint8_t*)0x7fff001fedb4 = t652;
    *(uint8_t*)0x7fff001fedb3 = t653;
    *(uint8_t*)0x7fff001fedb2 = t654;
    *(uint8_t*)0x7fff001fedb1 = t655;
    *(uint64_t*)0x7fff001fedb0 = v7319;

    // 0x1428d96cf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7354;

    // 0x1428d96e4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v7383;

    // 0x1428d9756: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t656;
    *(uint8_t*)0x7fff001fef2e = t657;
    *(uint8_t*)0x7fff001fef2d = t658;
    *(uint8_t*)0x7fff001fef2c = t659;
    *(uint8_t*)0x7fff001fef2b = t660;
    *(uint8_t*)0x7fff001fef2a = t661;
    *(uint8_t*)0x7fff001fef29 = t662;
    *(uint64_t*)0x7fff001fef28 = v7490;

    // 0x1428d979c: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7603;

    // 0x1428d97db: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = t663;
    *(uint8_t*)0x7fff001fef4e = t664;
    *(uint8_t*)0x7fff001fef4d = t665;
    *(uint8_t*)0x7fff001fef4c = t666;
    *(uint8_t*)0x7fff001fef4b = t667;
    *(uint8_t*)0x7fff001fef4a = t668;
    *(uint8_t*)0x7fff001fef49 = t669;
    *(uint64_t*)0x7fff001fef48 = v7663;

    // 0x1428d97f8: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v7698;

    // 0x1428d9827: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t670;
    *(uint8_t*)0x7fff001fef96 = t671;
    *(uint8_t*)0x7fff001fef95 = t672;
    *(uint8_t*)0x7fff001fef94 = t673;
    *(uint8_t*)0x7fff001fef93 = t674;
    *(uint8_t*)0x7fff001fef92 = t675;
    *(uint8_t*)0x7fff001fef91 = t676;
    *(uint64_t*)0x7fff001fef90 = v7733;

    // 0x1428d984b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t677;
    *(uint8_t*)0x7fff001fef9e = t678;
    *(uint8_t*)0x7fff001fef9d = t679;
    *(uint8_t*)0x7fff001fef9c = t680;
    *(uint8_t*)0x7fff001fef9b = t681;
    *(uint8_t*)0x7fff001fef9a = t682;
    *(uint8_t*)0x7fff001fef99 = t683;
    *(uint64_t*)0x7fff001fef98 = v7760;

    // 0x1428d987c: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t684;
    *(uint8_t*)0x7fff001fefb6 = t685;
    *(uint8_t*)0x7fff001fefb5 = t686;
    *(uint8_t*)0x7fff001fefb4 = t687;
    *(uint8_t*)0x7fff001fefb3 = t688;
    *(uint8_t*)0x7fff001fefb2 = t689;
    *(uint8_t*)0x7fff001fefb1 = t690;
    *(uint64_t*)0x7fff001fefb0 = v7845;

    // 0x1428d9884: mov eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t591;

    // 0x1428d988a: and eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t691;

    // 0x1428d9897: mov ebx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t588;

    // 0x1428d99fa: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t692;

    // 0x1428d9a5a: sub ecx, edi
    *(bytes<0>*)<sym> = t693;

    // 0x140d91512: push rbp
    *(uint8_t*)0x7fff001fee37 = t694;
    *(uint8_t*)0x7fff001fee36 = t695;
    *(uint8_t*)0x7fff001fee35 = t696;
    *(uint8_t*)0x7fff001fee34 = t697;
    *(uint8_t*)0x7fff001fee33 = t698;
    *(uint8_t*)0x7fff001fee32 = t699;
    *(uint8_t*)0x7fff001fee31 = t700;
    *(uint64_t*)0x7fff001fee30 = v8824;

    // 0x140d91546: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x42ab07e0ce566aad;

    // 0x140d9154f: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8884;

    // 0x140d91562: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x42ab07e0ce566aae;

    // 0x140d9156b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8916;

    // 0x140d9157b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71beb579a56650a2;

    // 0x140d91581: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v8948;

    // 0x140d91592: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71beb579a56650a1;

    // 0x140d91595: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xd4;
    *(uint8_t*)0x7fff001fec96 = 0x3c;
    *(uint8_t*)0x7fff001fec95 = 0x4d;
    *(uint8_t*)0x7fff001fec94 = 0x53;
    *(uint8_t*)0x7fff001fec93 = 0x46;
    *(uint8_t*)0x7fff001fec92 = 0xa2;
    *(uint8_t*)0x7fff001fec91 = 0x98;
    *(uint64_t*)0x7fff001fec90 = v8855;

    // 0x140d915a6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8993;

    // 0x140d915ba: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6cb587906f92964;

    // 0x140d91633: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t701;
    *(uint8_t*)0x7fff001fec86 = t702;
    *(uint8_t*)0x7fff001fec85 = t703;
    *(uint8_t*)0x7fff001fec84 = t704;
    *(uint8_t*)0x7fff001fec83 = t705;
    *(uint8_t*)0x7fff001fec82 = t706;
    *(uint8_t*)0x7fff001fec81 = t707;
    *(uint64_t*)0x7fff001fec80 = v9153;

    // 0x140d9164a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t708;
    *(uint8_t*)0x7fff001fedce = t709;
    *(uint8_t*)0x7fff001fedcd = t710;
    *(uint8_t*)0x7fff001fedcc = t711;
    *(uint8_t*)0x7fff001fedcb = t712;
    *(uint8_t*)0x7fff001fedca = t713;
    *(uint8_t*)0x7fff001fedc9 = t714;
    *(uint64_t*)0x7fff001fedc8 = v9084;

    // 0x140d91670: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t715;
    *(uint8_t*)0x7fff001fecf6 = t716;
    *(uint8_t*)0x7fff001fecf5 = t717;
    *(uint8_t*)0x7fff001fecf4 = t718;
    *(uint8_t*)0x7fff001fecf3 = t719;
    *(uint8_t*)0x7fff001fecf2 = t720;
    *(uint8_t*)0x7fff001fecf1 = t721;
    *(uint64_t*)0x7fff001fecf0 = v9122;

    // 0x140d91686: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t722;
    *(uint8_t*)0x7fff001fecfe = t723;
    *(uint8_t*)0x7fff001fecfd = t724;
    *(uint8_t*)0x7fff001fecfc = t725;
    *(uint8_t*)0x7fff001fecfb = t726;
    *(uint8_t*)0x7fff001fecfa = t727;
    *(uint8_t*)0x7fff001fecf9 = t728;
    *(uint64_t*)0x7fff001fecf8 = v9262;

    // 0x140d916cf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t729;
    *(uint8_t*)0x7fff001fed5e = t730;
    *(uint8_t*)0x7fff001fed5d = t731;
    *(uint8_t*)0x7fff001fed5c = t732;
    *(uint8_t*)0x7fff001fed5b = t733;
    *(uint8_t*)0x7fff001fed5a = t734;
    *(uint8_t*)0x7fff001fed59 = t735;
    *(uint64_t*)0x7fff001fed58 = v9349;

    // 0x140d9177e: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v9482;

    // 0x140d917d1: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v9029;

    // 0x140d917f5: mov qword ptr [rbp - 0x250], r10
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9697;

    // 0x140d917ff: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9715;

    // 0x140d9180c: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v9730;

    // 0x140d91897: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = t736;
    *(uint8_t*)0x7fff001feb66 = t737;
    *(uint8_t*)0x7fff001feb65 = t738;
    *(uint8_t*)0x7fff001feb64 = t739;
    *(uint8_t*)0x7fff001feb63 = t740;
    *(uint8_t*)0x7fff001feb62 = t741;
    *(uint8_t*)0x7fff001feb61 = t742;
    *(uint64_t*)0x7fff001feb60 = v9882;

    // 0x140d918ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91907: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0xf3;
    *(uint8_t*)0x7fff001fec8e = 0xcd;
    *(uint8_t*)0x7fff001fec8d = 0x88;
    *(uint8_t*)0x7fff001fec8c = 0xcc;
    *(uint64_t*)0x7fff001fec88 = v9925;

    // 0x140d9191a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9195c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9195f: mov qword ptr [rbp - 0x2b0], r15
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x7f;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x1f;
    *(uint8_t*)0x7fff001feb81 = 0xee;
    *(uint64_t*)0x7fff001feb80 = v8851;

    // 0x140d91969: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0xcc;
    *(uint8_t*)0x7fff001febb6 = 0x94;
    *(uint8_t*)0x7fff001febb5 = 0x12;
    *(uint8_t*)0x7fff001febb4 = 0x77;
    *(uint8_t*)0x7fff001febb3 = 0x20;
    *(uint8_t*)0x7fff001febb2 = 0x6;
    *(uint8_t*)0x7fff001febb1 = 0x97;
    *(uint64_t*)0x7fff001febb0 = v10122;

    // 0x140d91974: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t743;
    *(uint8_t*)0x7fff001febf6 = t744;
    *(uint8_t*)0x7fff001febf5 = t745;
    *(uint8_t*)0x7fff001febf4 = t746;
    *(uint8_t*)0x7fff001febf3 = t747;
    *(uint8_t*)0x7fff001febf2 = t748;
    *(uint8_t*)0x7fff001febf1 = t749;
    *(uint64_t*)0x7fff001febf0 = v10135;

    // 0x140d9197f: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t750;
    *(uint8_t*)0x7fff001feb76 = t751;
    *(uint8_t*)0x7fff001feb75 = t752;
    *(uint8_t*)0x7fff001feb74 = t753;
    *(uint8_t*)0x7fff001feb73 = t754;
    *(uint8_t*)0x7fff001feb72 = t755;
    *(uint8_t*)0x7fff001feb71 = t756;
    *(uint64_t*)0x7fff001feb70 = v10148;

    // 0x140d9198a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10161;

    // 0x140d91998: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10174;

    // 0x140d919a3: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint8_t*)0x7fff001febab = 0x40;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x3d;
    *(uint64_t*)0x7fff001feba8 = v10187;

    // 0x140d919b1: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t757;
    *(uint8_t*)0x7fff001fec7e = t758;
    *(uint8_t*)0x7fff001fec7d = t759;
    *(uint8_t*)0x7fff001fec7c = t760;
    *(uint8_t*)0x7fff001fec7b = t761;
    *(uint8_t*)0x7fff001fec7a = t762;
    *(uint8_t*)0x7fff001fec79 = t763;
    *(uint64_t*)0x7fff001fec78 = v10200;

    // 0x140d919bf: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10213;

    // 0x140d919cd: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t764;
    *(uint8_t*)0x7fff001feb5e = t765;
    *(uint8_t*)0x7fff001feb5d = t766;
    *(uint8_t*)0x7fff001feb5c = t767;
    *(uint8_t*)0x7fff001feb5b = t768;
    *(uint8_t*)0x7fff001feb5a = t769;
    *(uint8_t*)0x7fff001feb59 = t770;
    *(uint64_t*)0x7fff001feb58 = v10226;

    // 0x140d919db: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t771;
    *(uint8_t*)0x7fff001feb56 = t772;
    *(uint8_t*)0x7fff001feb55 = t773;
    *(uint8_t*)0x7fff001feb54 = t774;
    *(uint8_t*)0x7fff001feb53 = t775;
    *(uint8_t*)0x7fff001feb52 = t776;
    *(uint8_t*)0x7fff001feb51 = t777;
    *(uint64_t*)0x7fff001feb50 = v10239;

    // 0x140d919e9: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t778;
    *(uint8_t*)0x7fff001feb4e = t779;
    *(uint8_t*)0x7fff001feb4d = t780;
    *(uint8_t*)0x7fff001feb4c = t781;
    *(uint8_t*)0x7fff001feb4b = t782;
    *(uint8_t*)0x7fff001feb4a = t783;
    *(uint8_t*)0x7fff001feb49 = t784;
    *(uint64_t*)0x7fff001feb48 = v10252;

    // 0x140d919f7: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x7d;
    *(uint8_t*)0x7fff001febc2 = 0x76;
    *(uint8_t*)0x7fff001febc1 = 0xfd;
    *(uint8_t*)0x7fff001febc0 = 0xcf;
    *(uint32_t*)0x7fff001febc0 = 0x7d76fdcf;

    // 0x140d91a04: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x80;
    *(uint8_t*)0x7fff001feb46 = 0x2f;
    *(uint8_t*)0x7fff001feb45 = 0x93;
    *(uint8_t*)0x7fff001feb44 = 0xd7;
    *(uint8_t*)0x7fff001feb43 = 0xe9;
    *(uint8_t*)0x7fff001feb42 = 0x10;
    *(uint8_t*)0x7fff001feb41 = 0x35;
    *(uint64_t*)0x7fff001feb40 = v10274;

    // 0x140d91a12: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0xe4;
    *(uint8_t*)0x7fff001feb3e = 0xcb;
    *(uint8_t*)0x7fff001feb3d = 0x1b;
    *(uint8_t*)0x7fff001feb3c = 0xd;
    *(uint8_t*)0x7fff001feb3b = 0x46;
    *(uint8_t*)0x7fff001feb3a = 0x98;
    *(uint8_t*)0x7fff001feb39 = 0x54;
    *(uint64_t*)0x7fff001feb38 = v10287;

    // 0x140d91a1d: mov qword ptr [rax + rcx], r14
    *(uint64_t*)0x7fff001fed28 = v9369;

    // 0x140d91a64: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v10381;

    // 0x140d91aaa: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v10457;

    // 0x140d91af0: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10533;

    // 0x140d91b33: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10609;

    // 0x140d91b79: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v10685;

    // 0x140d91bbf: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10761;

    // 0x140d91c01: mov dword ptr [rbp - 0x198], eax
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140d91c26: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x140d91c2c: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v10866;

    // 0x140d91c45: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9369;

    // 0x140d91c50: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91c58: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10958;

    // 0x140d91c5f: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed2f = 0x31;
    *(uint8_t*)0x7fff001fed2e = 0x19;
    *(uint8_t*)0x7fff001fed2d = 0x3b;
    *(uint8_t*)0x7fff001fed2c = 0x71;
    *(uint64_t*)0x7fff001fed28 = v10785;

    // 0x140d91c88: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint64_t*)0x7fff001feda8 = v11042;

    // 0x140d91c92: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v10324;

    // 0x140d91ccd: cmp r12d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91ce2: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91d1a: mov dword ptr [rbp - 0x26c], edi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x140d91d31: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v11261;

    // 0x140d91d49: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11294;

    // 0x140d91d8b: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11243;

    // 0x140d91d9d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v11412;

    // 0x140d91da9: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140d91db6: mov dword ptr [rbp - 0x220], r14d
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x140d91dc9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91dd0: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91dfd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11557;

    // 0x140d91e01: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91e08: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x16d07;

    // 0x140d91e3a: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91e53: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91eb1: mov dword ptr [rbp - 0x230], ebx
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x140d91edb: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v11740;

    // 0x140d91eed: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xed;
    *(uint64_t*)0x7fff001febf8 = v11896;

    // 0x140d91f06: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v11929;

    // 0x140d91f13: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v11836;

    // 0x140d91f32: mov dword ptr [rbp - 0x12c], ebx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140d91f55: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v12035;

    // 0x140d91f72: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v12074;

    // 0x140d91f76: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91f88: mov qword ptr [rbp - 0x228], r9
    *(uint64_t*)0x7fff001fec08 = v12110;

    // 0x140d91f8f: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91fe0: cmp dword ptr [rbp - 0x230], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91ff9: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92018: mov dword ptr [rbp - 0x218], ecx
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140d92031: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12302;

    // 0x140d9204f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12403;

    // 0x140d92053: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92068: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1f966;

    // 0x140d92080: cmp edx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = 0x14;

    // 0x140d9209e: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d920e8: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v12615;

    // 0x140d920f7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12637;

    // 0x140d92104: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x140d92124: mov dword ptr [rbp - 0x210], ecx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140d9215c: mov dword ptr [rbp - 0x120], r9d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140d92198: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921b1: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921d3: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921e2: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x2f87;

    // 0x140d92214: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92228: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9226b: imul edi, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x140d92288: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v13188;

    // 0x140d92291: shr edx, 0x11
    *(bytes<0>*)<sym> = t786;

    // 0x140d92297: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t787;
    *(uint8_t*)0x7fff001fec9e = t788;
    *(uint8_t*)0x7fff001fec9d = t789;
    *(uint8_t*)0x7fff001fec9c = t790;
    *(uint8_t*)0x7fff001fec9b = t791;
    *(uint8_t*)0x7fff001fec9a = t792;
    *(uint8_t*)0x7fff001fec99 = t793;
    *(uint64_t*)0x7fff001fec98 = v13211;

    // 0x140d922a3: mov dword ptr [rbp - 0x200], ebx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x140d922ae: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t794;
    *(uint8_t*)0x7fff001fee06 = t795;
    *(uint8_t*)0x7fff001fee05 = t796;
    *(uint8_t*)0x7fff001fee04 = t797;
    *(uint8_t*)0x7fff001fee03 = t798;
    *(uint8_t*)0x7fff001fee02 = t799;
    *(uint8_t*)0x7fff001fee01 = t800;
    *(uint64_t*)0x7fff001fee00 = v13151;

    // 0x140d922b2: shr edx, 0x10
    *(bytes<0>*)<sym> = t801;

    // 0x140d922b5: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = t802;
    *(uint8_t*)0x7fff001fed0a = t803;
    *(uint8_t*)0x7fff001fed09 = t804;
    *(uint32_t*)0x7fff001fed08 = v13262;

    // 0x140d92301: and ebx, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x140d92306: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = t806;
    *(uint8_t*)0x7fff001fec2a = t807;
    *(uint8_t*)0x7fff001fec29 = t808;
    *(uint32_t*)0x7fff001fec28 = v13356;

    // 0x140d9230c: and r11d, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x140d92317: and r8d, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x140d9231a: add r8d, r8d
    *(bytes<0>*)<sym> = t810;

    // 0x140d9231d: add ebx, esi
    *(bytes<0>*)<sym> = t811;

    // 0x140d9231f: neg r8d
    *(bytes<0>*)<sym> = t812;

    // 0x140d92322: add r8d, esi
    *(bytes<0>*)<sym> = t813;

    // 0x140d92325: add r8d, 0x3e3c
    *(bytes<0>*)<sym> = t814;

    // 0x140d9232c: and esi, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x140d9232e: and ebx, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x140d92336: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9233d: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92344: mov ecx, edx
    *(bytes<0>*)<sym> = t816;

    // 0x140d92346: and ecx, 0x3efc
    *(bytes<0>*)<sym> = t817;

    // 0x140d9234c: and r8d, r14d
    *(bytes<0>*)<sym> = t818;

    // 0x140d92352: cmp r8d, ebx
    *(bytes<0>*)<sym> = t819;

    // 0x140d92359: cmp ebx, esi
    *(bytes<0>*)<sym> = t820;

    // 0x140d9235f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13532;

    // 0x140d92363: lea eax, [r9 + rcx*2]
    *(bytes<0>*)<sym> = t821;

    // 0x140d9236b: sub edx, eax
    *(bytes<0>*)<sym> = t822;

    // 0x140d9236d: shl edx, 0x11
    *(bytes<0>*)<sym> = t823;

    // 0x140d92370: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t824;

    // 0x140d92374: add eax, 0x7df80000
    *(bytes<0>*)<sym> = t825;

    // 0x140d92379: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = t826;
    *(uint8_t*)0x7fff001fecea = t827;
    *(uint8_t*)0x7fff001fece9 = t828;
    *(uint32_t*)0x7fff001fece8 = v13576;

    // 0x140d9238c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6cb587906f92963;

    // 0x140d923c5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t829;
    *(uint8_t*)0x7fff001fedfe = t830;
    *(uint8_t*)0x7fff001fedfd = t831;
    *(uint8_t*)0x7fff001fedfc = t832;
    *(uint8_t*)0x7fff001fedfb = t833;
    *(uint8_t*)0x7fff001fedfa = t834;
    *(uint8_t*)0x7fff001fedf9 = t835;
    *(uint64_t*)0x7fff001fedf8 = v13647;

    // 0x140d923dd: cmp esi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d923f7: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92485: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x23;
    *(uint8_t*)0x7fff001fec0e = 0xd7;
    *(uint8_t*)0x7fff001fec0d = 0x4;
    *(uint8_t*)0x7fff001fec0c = 0xda;
    *(uint8_t*)0x7fff001fec0b = 0xb;
    *(uint8_t*)0x7fff001fec0a = 0x80;
    *(uint8_t*)0x7fff001fec09 = 0x8;
    *(uint64_t*)0x7fff001fec08 = v13881;

    // 0x140d92511: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0xdc;
    *(uint8_t*)0x7fff001feb8e = 0x29;
    *(uint8_t*)0x7fff001feb8d = 0x7b;
    *(uint8_t*)0x7fff001feb8c = 0x24;
    *(uint8_t*)0x7fff001feb8b = 0xf4;
    *(uint8_t*)0x7fff001feb8a = 0x9f;
    *(uint8_t*)0x7fff001feb89 = 0xe7;
    *(uint64_t*)0x7fff001feb88 = v14062;

    // 0x140d9256d: cmp rbx, r9
    *(bytes<0>*)<sym> = v13973;

    // 0x140d9257e: mov dword ptr [r13 + r11], edx
    *(uint8_t*)0x7fff001fed2b = t826;
    *(uint8_t*)0x7fff001fed2a = t827;
    *(uint8_t*)0x7fff001fed29 = t828;
    *(uint32_t*)0x7fff001fed28 = v13576;

    // 0x140d92583: cmp r8, r9
    *(bytes<0>*)<sym> = v14095;

    // 0x140d92598: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x6edfb6;

    // 0x140d925a4: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d925e9: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d925f9: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9260d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1b2e182;

    // 0x140d92632: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x45;
    *(uint8_t*)0x7fff001fec06 = 0x8b;
    *(uint8_t*)0x7fff001fec05 = 0x65;
    *(uint8_t*)0x7fff001fec04 = 0xc3;
    *(uint8_t*)0x7fff001fec03 = 0x4;
    *(uint8_t*)0x7fff001fec02 = 0x6e;
    *(uint8_t*)0x7fff001fec01 = 0xdf;
    *(uint64_t*)0x7fff001fec00 = v14506;

    // 0x140d92694: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x40;
    *(uint8_t*)0x7fff001feb9a = 0x22;
    *(uint8_t*)0x7fff001feb99 = 0x72;
    *(uint64_t*)0x7fff001feb98 = v14613;

    // 0x140d926aa: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14636;

    // 0x140d926cf: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t836;
    *(uint8_t*)0x7fff001fec46 = t837;
    *(uint8_t*)0x7fff001fec45 = t838;
    *(uint8_t*)0x7fff001fec44 = t839;
    *(uint8_t*)0x7fff001fec43 = t840;
    *(uint8_t*)0x7fff001fec42 = t841;
    *(uint8_t*)0x7fff001fec41 = t842;
    *(uint64_t*)0x7fff001fec40 = v14662;

    // 0x140d926f1: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t843;
    *(uint8_t*)0x7fff001fec4e = t844;
    *(uint8_t*)0x7fff001fec4d = t845;
    *(uint8_t*)0x7fff001fec4c = t846;
    *(uint8_t*)0x7fff001fec4b = t847;
    *(uint8_t*)0x7fff001fec4a = t848;
    *(uint8_t*)0x7fff001fec49 = t849;
    *(uint64_t*)0x7fff001fec48 = v14703;

    // 0x140d9270c: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = t850;
    *(uint8_t*)0x7fff001feb96 = t851;
    *(uint8_t*)0x7fff001feb95 = t852;
    *(uint8_t*)0x7fff001feb94 = t853;
    *(uint8_t*)0x7fff001feb93 = t854;
    *(uint8_t*)0x7fff001feb92 = t855;
    *(uint8_t*)0x7fff001feb91 = t856;
    *(uint64_t*)0x7fff001feb90 = v14758;

    // 0x140d9275d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14870;

    // 0x140d9279e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14972;

    // 0x140d927b0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15023;

    // 0x140d927d1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15086;

    // 0x140d927fc: and r9d, 0x7fffde26
    *(bytes<0>*)<sym> = t857;

    // 0x140d92803: add r9d, r9d
    *(bytes<0>*)<sym> = t858;

    // 0x140d9280a: add ebx, 0x1de26
    *(bytes<0>*)<sym> = t859;

    // 0x140d92813: sub ebx, r9d
    *(bytes<0>*)<sym> = t860;

    // 0x140d92816: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t861;
    *(uint8_t*)0x7fff001fed46 = t862;
    *(uint8_t*)0x7fff001fed45 = t863;
    *(uint8_t*)0x7fff001fed44 = t864;
    *(uint8_t*)0x7fff001fed43 = t865;
    *(uint8_t*)0x7fff001fed42 = t866;
    *(uint8_t*)0x7fff001fed41 = t867;
    *(uint64_t*)0x7fff001fed40 = v15210;

    // 0x140d9282f: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v15240;

    // 0x140d9286d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v15328;

    // 0x140d9287b: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15360;

    // 0x140d92889: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v15392;

    // 0x140d9288d: and ecx, ebx
    *(bytes<0>*)<sym> = t805;

    // 0x140d9288f: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = t868;
    *(uint8_t*)0x7fff001fecc2 = t869;
    *(uint8_t*)0x7fff001fecc1 = t870;
    *(uint32_t*)0x7fff001fecc0 = v15410;

    // 0x140d928a1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v15439;

    // 0x140d928a5: and r15d, ebx
    *(bytes<0>*)<sym> = t805;

    // 0x140d928a8: mov dword ptr [rbp - 0x178], r15d
    *(uint8_t*)0x7fff001fecbb = t871;
    *(uint8_t*)0x7fff001fecba = t872;
    *(uint8_t*)0x7fff001fecb9 = t873;
    *(uint32_t*)0x7fff001fecb8 = v15457;

    // 0x140d928af: and r12d, ebx
    *(bytes<0>*)<sym> = t874;

    // 0x140d928b2: mov dword ptr [rbp - 0x180], r12d
    *(uint8_t*)0x7fff001fecb3 = t875;
    *(uint8_t*)0x7fff001fecb2 = t876;
    *(uint8_t*)0x7fff001fecb1 = t877;
    *(uint32_t*)0x7fff001fecb0 = v15472;

    // 0x140d928c9: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v15499;

    // 0x140d928d3: cmp dword ptr [rbp - 0xe8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d928e2: cmp dword ptr [rbp - 0xc0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d928ee: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15552;

    // 0x140d928fa: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92901: cmp dword ptr [rbp - 0x54], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9290a: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140d92915: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9294a: cmp dword ptr [rbp - 0x120], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92957: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v15703;

    // 0x140d92964: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92993: cmp dword ptr [rbp - 0x190], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9299c: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140d929a8: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d929cf: mov dword ptr [rbp - 0x78], r10d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140d929d9: mov dword ptr [rbp - 0x188], r12d
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x140d929ed: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140d929f9: cmp dword ptr [rbp - 0x12c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a03: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140d92a08: cmp dword ptr [rbp - 8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a40: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140d92a54: cmp dword ptr [rbp - 0x40], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a5b: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140d92b26: cmp ecx, dword ptr [rbp - 0x208]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92b35: sub r13d, r11d
    *(bytes<0>*)<sym> = t878;

    // 0x140d92b3e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92b82: sub r13d, eax
    *(bytes<0>*)<sym> = t879;

    // 0x140d92b91: and ecx, eax
    *(bytes<0>*)<sym> = t880;

    // 0x140d92b93: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t881;
    *(uint8_t*)0x7fff001fed46 = t882;
    *(uint8_t*)0x7fff001fed45 = t883;
    *(uint8_t*)0x7fff001fed44 = t884;
    *(uint8_t*)0x7fff001fed43 = t885;
    *(uint8_t*)0x7fff001fed42 = t886;
    *(uint8_t*)0x7fff001fed41 = t887;
    *(uint64_t*)0x7fff001fed40 = v16602;

    // 0x140d92b9c: shr eax, 0x10
    *(bytes<0>*)<sym> = t888;

    // 0x140d92b9f: lea eax, [rax + r13*2]
    *(bytes<0>*)<sym> = t889;

    // 0x140d92ba3: and eax, 0x50bb
    *(bytes<0>*)<sym> = t890;

    // 0x140d92bae: cmp esi, ecx
    *(bytes<0>*)<sym> = t891;

    // 0x140d92bb4: cmp esi, edx
    *(bytes<0>*)<sym> = t892;

    // 0x140d92bbb: sub r13d, eax
    *(bytes<0>*)<sym> = t893;

    // 0x140d92c3f: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = t894;
    *(uint8_t*)0x7fff001fec2e = t895;
    *(uint8_t*)0x7fff001fec2d = t896;
    *(uint8_t*)0x7fff001fec2c = t897;
    *(uint8_t*)0x7fff001fec2b = t898;
    *(uint8_t*)0x7fff001fec2a = t899;
    *(uint8_t*)0x7fff001fec29 = t900;
    *(uint64_t*)0x7fff001fec28 = v16801;

    // 0x140d92cab: shl r13d, 0x11
    *(bytes<0>*)<sym> = t901;

    // 0x140d92caf: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t902;
    *(uint8_t*)0x7fff001fec9e = t903;
    *(uint8_t*)0x7fff001fec9d = t904;
    *(uint8_t*)0x7fff001fec9c = t905;
    *(uint8_t*)0x7fff001fec9b = t906;
    *(uint8_t*)0x7fff001fec9a = t907;
    *(uint8_t*)0x7fff001fec99 = t908;
    *(uint64_t*)0x7fff001fec98 = v16938;

    // 0x140d92cc3: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0xd5;
    *(uint8_t*)0x7fff001fedde = 0xa0;
    *(uint8_t*)0x7fff001feddd = 0xbc;
    *(uint8_t*)0x7fff001feddc = 0x2;
    *(uint32_t*)0x7fff001feddc = 0xd5a0bc02;

    // 0x140d92cc9: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0xf;
    *(uint8_t*)0x7fff001fec16 = 0xa0;
    *(uint8_t*)0x7fff001fec15 = 0x41;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xbb;
    *(uint8_t*)0x7fff001fec12 = 0xa0;
    *(uint8_t*)0x7fff001fec11 = 0x50;
    *(uint64_t*)0x7fff001fec10 = v16980;

    // 0x140d92cec: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x609d0f037c51d2e7;

    // 0x140d92d2e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3d4466f01942f788;

    // 0x140d92d72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3f2299ba1667181c;

    // 0x140d92daa: mov qword ptr [rbp - 0x218], r10
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17239;

    // 0x140d92df5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc3a0a6fe51cd0db6;

    // 0x140d92e3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x35d2f42fdfc06d11;

    // 0x140d92e41: mov byte ptr [rbp - 0x12c], r10b
    *(uint8_t*)0x7fff001fed04 = 0x1;

    // 0x140d92e86: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe3c4be7f6324d758;

    // 0x140d92e8c: mov byte ptr [rbp - 0x124], bl
    *(uint8_t*)0x7fff001fed0c = 0x1;

    // 0x140d92ec5: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x38;
    *(uint8_t*)0x7fff001feca6 = 0x61;
    *(uint8_t*)0x7fff001feca5 = 0xbe;
    *(uint8_t*)0x7fff001feca4 = 0xcd;
    *(uint8_t*)0x7fff001feca3 = 0x8b;
    *(uint8_t*)0x7fff001feca2 = 0xce;
    *(uint8_t*)0x7fff001feca1 = 0x4d;
    *(uint64_t*)0x7fff001feca0 = v17554;

    // 0x140d92ee8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17598;

    // 0x140d92f0b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17645;

    // 0x140d92f3e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17703;

    // 0x140d92f8e: and r10d, r8d
    *(bytes<0>*)<sym> = t909;

    // 0x140d92f9f: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = t910;
    *(uint8_t*)0x7fff001fec26 = t911;
    *(uint8_t*)0x7fff001fec25 = t912;
    *(uint8_t*)0x7fff001fec24 = t913;
    *(uint8_t*)0x7fff001fec23 = t914;
    *(uint8_t*)0x7fff001fec22 = t915;
    *(uint8_t*)0x7fff001fec21 = t916;
    *(uint64_t*)0x7fff001fec20 = v17814;

    // 0x140d92fef: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t917;
    *(uint8_t*)0x7fff001fed56 = t918;
    *(uint8_t*)0x7fff001fed55 = t919;
    *(uint8_t*)0x7fff001fed54 = t920;
    *(uint8_t*)0x7fff001fed53 = t921;
    *(uint8_t*)0x7fff001fed52 = t922;
    *(uint8_t*)0x7fff001fed51 = t923;
    *(uint64_t*)0x7fff001fed50 = v17796;

    // 0x140d93051: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t924;
    *(uint8_t*)0x7fff001fedfe = t925;
    *(uint8_t*)0x7fff001fedfd = t926;
    *(uint8_t*)0x7fff001fedfc = t927;
    *(uint8_t*)0x7fff001fedfb = t928;
    *(uint8_t*)0x7fff001fedfa = t929;
    *(uint8_t*)0x7fff001fedf9 = t930;
    *(uint64_t*)0x7fff001fedf8 = v18029;

    // 0x140d93073: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = t931;
    *(uint8_t*)0x7fff001fecae = t932;
    *(uint8_t*)0x7fff001fecad = t933;
    *(uint8_t*)0x7fff001fecac = t934;
    *(uint8_t*)0x7fff001fecab = t921;
    *(uint8_t*)0x7fff001fecaa = t922;
    *(uint8_t*)0x7fff001feca9 = t923;
    *(uint64_t*)0x7fff001feca8 = v18076;

    // 0x140d930cc: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d930d4: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9310c: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9311a: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93128: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93134: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93187: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t935;
    *(uint8_t*)0x7fff001febf6 = t936;
    *(uint8_t*)0x7fff001febf5 = t937;
    *(uint8_t*)0x7fff001febf4 = t938;
    *(uint8_t*)0x7fff001febf3 = t939;
    *(uint8_t*)0x7fff001febf2 = t940;
    *(uint8_t*)0x7fff001febf1 = t941;
    *(uint64_t*)0x7fff001febf0 = v18494;

    // 0x140d931d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18578;

    // 0x140d93211: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18667;

    // 0x140d93226: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v18710;

    // 0x140d93242: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18763;

    // 0x140d9325f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18827;

    // 0x140d932a1: and eax, 0xbbde26
    *(bytes<0>*)<sym> = t942;

    // 0x140d932a6: add eax, eax
    *(bytes<0>*)<sym> = t943;

    // 0x140d932ae: add edx, 0x10bbde26
    *(bytes<0>*)<sym> = t944;

    // 0x140d932b6: sub edx, eax
    *(bytes<0>*)<sym> = t945;

    // 0x140d932ce: and dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140d932d5: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140d932e3: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140d932e8: and ebx, eax
    *(bytes<0>*)<sym> = t946;

    // 0x140d932ea: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = t947;
    *(uint8_t*)0x7fff001fec52 = t948;
    *(uint8_t*)0x7fff001fec51 = t949;
    *(uint32_t*)0x7fff001fec50 = v19086;

    // 0x140d932f6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19103;

    // 0x140d932fa: and dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140d93306: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19135;

    // 0x140d93315: and dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140d93321: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19183;

    // 0x140d93325: and dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140d93331: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19215;

    // 0x140d93345: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19249;

    // 0x140d9334c: and ecx, eax
    *(bytes<0>*)<sym> = t946;

    // 0x140d9334e: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = t950;
    *(uint8_t*)0x7fff001fecf2 = t951;
    *(uint8_t*)0x7fff001fecf1 = t952;
    *(uint32_t*)0x7fff001fecf0 = v19269;

    // 0x140d93361: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v19298;

    // 0x140d93368: and r9d, eax
    *(bytes<0>*)<sym> = t946;

    // 0x140d9336b: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t953;
    *(uint8_t*)0x7fff001fecce = t954;
    *(uint8_t*)0x7fff001feccd = t955;
    *(uint8_t*)0x7fff001feccc = t956;
    *(uint8_t*)0x7fff001feccb = t957;
    *(uint8_t*)0x7fff001fecca = t958;
    *(uint8_t*)0x7fff001fecc9 = t959;
    *(uint64_t*)0x7fff001fecc8 = v19317;

    // 0x140d93372: and esi, eax
    *(bytes<0>*)<sym> = t960;

    // 0x140d93374: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = t961;
    *(uint8_t*)0x7fff001fed72 = t962;
    *(uint8_t*)0x7fff001fed71 = t963;
    *(uint32_t*)0x7fff001fed70 = v19335;

    // 0x140d9337a: and edx, eax
    *(bytes<0>*)<sym> = t964;

    // 0x140d9337c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t965;
    *(uint8_t*)0x7fff001fedee = t966;
    *(uint8_t*)0x7fff001feded = t967;
    *(uint8_t*)0x7fff001fedec = t968;
    *(uint8_t*)0x7fff001fedeb = t969;
    *(uint8_t*)0x7fff001fedea = t970;
    *(uint8_t*)0x7fff001fede9 = t971;
    *(uint64_t*)0x7fff001fede8 = v19351;

    // 0x140d93389: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v19373;

    // 0x140d93399: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v19393;

    // 0x140d933af: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19417;

    // 0x140d933b8: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v19439;

    // 0x140d933cc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19459;

    // 0x140d933dd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19481;

    // 0x140d933e8: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d933f6: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v19525;

    // 0x140d93409: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19543;

    // 0x140d9341c: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v19577;

    // 0x140d9342b: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t972;

    // 0x140d9342e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t973;
    *(uint8_t*)0x7fff001fec86 = t974;
    *(uint8_t*)0x7fff001fec85 = t975;
    *(uint8_t*)0x7fff001fec84 = t976;
    *(uint8_t*)0x7fff001fec83 = t977;
    *(uint8_t*)0x7fff001fec82 = t978;
    *(uint8_t*)0x7fff001fec81 = t979;
    *(uint64_t*)0x7fff001fec80 = v19609;

    // 0x140d93441: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93446: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x140d9344e: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9345a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v19672;

    // 0x140d9346a: cmp dword ptr [rbp - 0x68], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93471: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v19704;

    // 0x140d9347b: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93481: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19734;

    // 0x140d93494: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19763;

    // 0x140d934a6: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v19788;

    // 0x140d934af: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x140d934c5: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140d934d6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19852;

    // 0x140d934e5: cmp dword ptr [rbp - 0x90], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d934ee: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19887;

    // 0x140d934f8: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93534: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v19818;

    // 0x140d9353e: mov qword ptr [rbp - 0x290], r15
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v19991;

    // 0x140d93545: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140d93559: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x140d93564: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140d93577: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9357d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20079;

    // 0x140d93586: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9358c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20107;

    // 0x140d935d0: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v20026;

    // 0x140d935db: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140d935e1: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v19919;

    // 0x140d935e8: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v20227;

    // 0x140d935ff: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140d9360a: mov dword ptr [rbp - 0x268], ecx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x140d93618: cmp dword ptr [rbp - 0x114], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93621: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140d93626: cmp dword ptr [rbp - 8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9362d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20330;

    // 0x140d9363b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20345;

    // 0x140d9364c: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20372;

    // 0x140d9367c: mov dword ptr [rbp - 0x25c], edx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x140d93689: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20255;

    // 0x140d93694: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140d936a2: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140d936b5: cmp ecx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d936be: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140d936c6: cmp dword ptr [rbp - 0x138], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d936cf: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140d9370f: mov qword ptr [rbp - 0x1c0], r15
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20532;

    // 0x140d9371e: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140d9372e: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v20703;

    // 0x140d93764: mov dword ptr [rbp - 0x1d8], r8d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x140d93770: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140d937c4: and r8d, r13d
    *(bytes<0>*)<sym> = t980;

    // 0x140d937c7: mov dword ptr [rbp - 0x10c], r8d
    *(uint8_t*)0x7fff001fed27 = t981;
    *(uint8_t*)0x7fff001fed26 = t982;
    *(uint8_t*)0x7fff001fed25 = t983;
    *(uint8_t*)0x7fff001fed24 = t984;
    *(uint32_t*)0x7fff001fed24 = v20942;

    // 0x140d937d8: cmp r14d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d937e3: mov dword ptr [rbp - 0x140], r8d
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140d93817: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t985;

    // 0x140d93827: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140d93844: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x140d9384e: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x140d93858: and edx, ebx
    *(bytes<0>*)<sym> = t980;

    // 0x140d9385a: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = t986;
    *(uint8_t*)0x7fff001feda2 = t987;
    *(uint8_t*)0x7fff001feda1 = t988;
    *(uint32_t*)0x7fff001feda0 = v21175;

    // 0x140d9386a: cmp r14d, r11d
    *(bytes<0>*)<sym> = t989;

    // 0x140d93870: adc r13d, 2
    *(bytes<0>*)<sym> = t990;

    // 0x140d93874: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t991;

    // 0x140d93878: lea eax, [r11 + rax*2]
    *(bytes<0>*)<sym> = t992;

    // 0x140d9387c: and eax, 5
    *(bytes<0>*)<sym> = t993;

    // 0x140d93881: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = t994;
    *(uint8_t*)0x7fff001fecca = t995;
    *(uint8_t*)0x7fff001fecc9 = t996;
    *(uint32_t*)0x7fff001fecc8 = v21224;

    // 0x140d9388d: cmp eax, r14d
    *(bytes<0>*)<sym> = t997;

    // 0x140d93896: sub r13d, ebx
    *(bytes<0>*)<sym> = t998;

    // 0x140d93899: sub r13d, esi
    *(bytes<0>*)<sym> = t999;

    // 0x140d938a6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1000;
    *(uint8_t*)0x7fff001fedee = t1001;
    *(uint8_t*)0x7fff001feded = t1002;
    *(uint8_t*)0x7fff001fedec = t1003;
    *(uint8_t*)0x7fff001fedeb = t1004;
    *(uint8_t*)0x7fff001fedea = t1005;
    *(uint8_t*)0x7fff001fede9 = t1006;
    *(uint64_t*)0x7fff001fede8 = v21289;

    // 0x140d938af: and edx, eax
    *(bytes<0>*)<sym> = t1007;

    // 0x140d938b1: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = t1008;
    *(uint8_t*)0x7fff001fed72 = t1009;
    *(uint8_t*)0x7fff001fed71 = t1010;
    *(uint32_t*)0x7fff001fed70 = v21309;

    // 0x140d938b7: and esi, eax
    *(bytes<0>*)<sym> = t1011;

    // 0x140d938b9: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = t1012;
    *(uint8_t*)0x7fff001fec6a = t1013;
    *(uint8_t*)0x7fff001fec69 = t1014;
    *(uint32_t*)0x7fff001fec68 = v21324;

    // 0x140d938c6: cmp dword ptr [rbp - 0x1f0], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d938e6: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140d938f2: cmp dword ptr [rbp - 0x178], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93916: cmp dword ptr [rbp - 0x1e8], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93920: cmp dword ptr [rbp - 0x11c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93938: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21455;

    // 0x140d9393f: cmp dword ptr [rbp - 0x118], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9395d: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v21487;

    // 0x140d93961: cmp dword ptr [rbp - 0x18], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93978: cmp dword ptr [rbp - 0x200], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9398f: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9399f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21566;

    // 0x140d939a9: cmp dword ptr [rbp - 0x180], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939c0: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939d1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21624;

    // 0x140d939d5: cmp dword ptr [rbp - 0x268], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939de: cmp dword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939f3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21671;

    // 0x140d93a11: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a1b: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a22: cmp dword ptr [rbp - 0x114], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a40: cmp dword ptr [rbp - 0xd0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a58: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a68: cmp dword ptr [rbp - 0x88], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a7d: lea esi, [r8 + rsi + 0x50ba0000]
    *(bytes<0>*)<sym> = t1015;

    // 0x140d93a9a: mov dword ptr [r15 + r14], esi
    *(uint8_t*)0x7fff001fed2b = t1016;
    *(uint8_t*)0x7fff001fed2a = t1017;
    *(uint8_t*)0x7fff001fed29 = t1018;
    *(uint32_t*)0x7fff001fed28 = v21824;

    // 0x140d93a9e: cmp dword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93ab7: cmp dword ptr [rbp - 0x1b0], r8d
    *(bytes<0>*)<sym> = t1019;

    // 0x140d93acc: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93adb: cmp dword ptr [rbp - 0x1d0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93ae4: cmp dword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93afc: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93b17: mov dword ptr [rsi + r8], r10d
    *(uint8_t*)0x7fff001fed2b = 0xd5;
    *(uint8_t*)0x7fff001fed2a = 0xa0;
    *(uint8_t*)0x7fff001fed29 = 0xbc;
    *(uint32_t*)0x7fff001fed28 = 0xd5a0bc02;

    // 0x140d93b22: add dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140d93b33: add dword ptr [rbp - 0x168], ebx
    *(uint8_t*)0x7fff001feccb = t1020;
    *(uint8_t*)0x7fff001fecca = t1021;
    *(uint8_t*)0x7fff001fecc9 = t1022;
    *(uint32_t*)0x7fff001fecc8 = t1023;

    // 0x140d93b45: cmp dword ptr [rbp - 0x1c8], r10d
    *(bytes<0>*)<sym> = t1024;

    // 0x140d93b80: cmp r10d, eax
    *(bytes<0>*)<sym> = t1025;

    // 0x140d93b89: movzx eax, sil
    *(bytes<0>*)<sym> = t1026;
    *(bytes<0>*)<sym> = t1027;

    // 0x140d93d71: cmp dword ptr [rbp - 0x130], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93da3: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dac: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x3556d07;

    // 0x140d93dbc: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dd0: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dd7: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93de4: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93df8: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dff: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93e0d: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t1028;
    *(uint8_t*)0x7fff001fee46 = t1029;
    *(uint8_t*)0x7fff001fee45 = t1030;
    *(uint8_t*)0x7fff001fee44 = t1031;
    *(uint8_t*)0x7fff001fee43 = t1032;
    *(uint8_t*)0x7fff001fee42 = t1033;
    *(uint8_t*)0x7fff001fee41 = t1034;
    *(uint64_t*)0x7fff001fee40 = v22960;

    // 0x140d93e18: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1035;
    *(uint8_t*)0x7fff001fee4e = t1036;
    *(uint8_t*)0x7fff001fee4d = t1037;
    *(uint8_t*)0x7fff001fee4c = t1038;
    *(uint8_t*)0x7fff001fee4b = t1039;
    *(uint8_t*)0x7fff001fee4a = t1040;
    *(uint8_t*)0x7fff001fee49 = t1041;
    *(uint64_t*)0x7fff001fee48 = v22973;

    // 0x140d93e1d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1042;
    *(uint8_t*)0x7fff001fee76 = t1043;
    *(uint8_t*)0x7fff001fee75 = t1044;
    *(uint8_t*)0x7fff001fee74 = t1045;
    *(uint8_t*)0x7fff001fee73 = t1046;
    *(uint8_t*)0x7fff001fee72 = t1047;
    *(uint8_t*)0x7fff001fee71 = t1048;
    *(uint64_t*)0x7fff001fee70 = v22475;

    // 0x140d93e29: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1049;
    *(uint8_t*)0x7fff001fef2e = t1050;
    *(uint8_t*)0x7fff001fef2d = t1051;
    *(uint8_t*)0x7fff001fef2c = t1052;
    *(uint8_t*)0x7fff001fef2b = t1053;
    *(uint8_t*)0x7fff001fef2a = t1054;
    *(uint8_t*)0x7fff001fef29 = t1055;
    *(uint64_t*)0x7fff001fef28 = v22997;

    // 0x140d93e31: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1056;
    *(uint8_t*)0x7fff001fef36 = t1057;
    *(uint8_t*)0x7fff001fef35 = t1058;
    *(uint8_t*)0x7fff001fef34 = t1059;
    *(uint8_t*)0x7fff001fef33 = t1060;
    *(uint8_t*)0x7fff001fef32 = t1061;
    *(uint8_t*)0x7fff001fef31 = t1062;
    *(uint64_t*)0x7fff001fef30 = v22627;

    // 0x140d93ed7: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v23192;

    // 0x140d93f13: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v23254;

    // 0x140d93f80: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1063;
    *(uint8_t*)0x7fff001fefb6 = t1064;
    *(uint8_t*)0x7fff001fefb5 = t1065;
    *(uint8_t*)0x7fff001fefb4 = t1066;
    *(uint8_t*)0x7fff001fefb3 = t1067;
    *(uint8_t*)0x7fff001fefb2 = t1068;
    *(uint8_t*)0x7fff001fefb1 = t1069;
    *(uint64_t*)0x7fff001fefb0 = v23376;

    // 0x140d93fe4: imul edi, r11d
    *(bytes<0>*)<sym> = t1070;

    // 0x140d93fe8: add edi, esi
    *(bytes<0>*)<sym> = t1071;

    // 0x140d93fea: mov dword ptr [r12 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t1072;
    *(uint8_t*)0x7fff001fefda = t1073;
    *(uint8_t*)0x7fff001fefd9 = t1074;
    *(uint32_t*)0x7fff001fefd8 = v23502;

    // 0x140d9401a: imul esi, r11d
    *(bytes<0>*)<sym> = t1075;

    // 0x140d9401e: add esi, edx
    *(bytes<0>*)<sym> = t1076;

    // 0x140d94020: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t1077;
    *(uint8_t*)0x7fff001fefde = t1078;
    *(uint8_t*)0x7fff001fefdd = t1079;
    *(uint8_t*)0x7fff001fefdc = t1080;
    *(uint32_t*)0x7fff001fefdc = v23586;

    // 0x140d94042: imul esi, r11d
    *(bytes<0>*)<sym> = t1081;

    // 0x140d94046: add esi, edx
    *(bytes<0>*)<sym> = t1082;

    // 0x140d94048: mov dword ptr [r12 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = t1083;
    *(uint8_t*)0x7fff001fefe2 = t1084;
    *(uint8_t*)0x7fff001fefe1 = t1085;
    *(uint8_t*)0x7fff001fefe0 = t1086;
    *(uint32_t*)0x7fff001fefe0 = v23648;

    // 0x140d9406c: imul esi, r11d
    *(bytes<0>*)<sym> = t1087;

    // 0x140d94070: add esi, edx
    *(bytes<0>*)<sym> = t1088;

    // 0x140d94072: mov dword ptr [r12 + 0x1a4], esi
    *(uint8_t*)0x7fff001fefe7 = t1089;
    *(uint8_t*)0x7fff001fefe6 = t1090;
    *(uint8_t*)0x7fff001fefe5 = t1091;
    *(uint8_t*)0x7fff001fefe4 = t1092;
    *(uint32_t*)0x7fff001fefe4 = v23703;

    // 0x140d9409d: mov edi, esi
    *(bytes<0>*)<sym> = t1093;

    // 0x140d9409f: sub edi, r9d
    *(bytes<0>*)<sym> = t1094;

    // 0x140d940a2: sub edi, edx
    *(bytes<0>*)<sym> = t1095;

    // 0x140d940a4: imul edi, r11d
    *(bytes<0>*)<sym> = t1096;

    // 0x140d940a8: add edi, edx
    *(bytes<0>*)<sym> = t1097;

    // 0x140d940aa: add edi, r9d
    *(bytes<0>*)<sym> = t1098;

    // 0x140d940ad: mov dword ptr [r12 + 0x1a8], edi
    *(uint8_t*)0x7fff001fefeb = t1099;
    *(uint8_t*)0x7fff001fefea = t1100;
    *(uint8_t*)0x7fff001fefe9 = t1101;
    *(uint8_t*)0x7fff001fefe8 = t1102;
    *(uint32_t*)0x7fff001fefe8 = v23793;

    // 0x140d940d7: sub esi, edx
    *(bytes<0>*)<sym> = t1103;

    // 0x140d940d9: sub esi, edi
    *(bytes<0>*)<sym> = t1104;

    // 0x140d940db: imul esi, r11d
    *(bytes<0>*)<sym> = t1105;

    // 0x140d940df: add esi, edi
    *(bytes<0>*)<sym> = t1106;

    // 0x140d940e1: add esi, edx
    *(bytes<0>*)<sym> = t1107;

    // 0x140d940e3: mov dword ptr [r12 + 0x1ac], esi
    *(uint8_t*)0x7fff001fefef = t1108;
    *(uint8_t*)0x7fff001fefee = t1109;
    *(uint8_t*)0x7fff001fefed = t1110;
    *(uint8_t*)0x7fff001fefec = t1111;
    *(uint32_t*)0x7fff001fefec = v23880;

    // 0x140d94125: mov dword ptr [r12 + 0x1b0], edi
    *(uint8_t*)0x7fff001feff3 = 0x89;
    *(uint8_t*)0x7fff001feff2 = 0xb9;
    *(uint8_t*)0x7fff001feff1 = 0xb7;
    *(uint8_t*)0x7fff001feff0 = 0xc9;
    *(uint32_t*)0x7fff001feff0 = 0x89b9b7c9;

    // 0x140d9413d: mov dword ptr [r12 + 0x1b4], eax
    *(uint8_t*)0x7fff001feff7 = 0x32;
    *(uint8_t*)0x7fff001feff6 = 0x45;
    *(uint8_t*)0x7fff001feff5 = 0x4d;
    *(uint8_t*)0x7fff001feff4 = 0x71;
    *(uint32_t*)0x7fff001feff4 = 0x32454d71;

    // 0x1404258d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1404258dc;
```
