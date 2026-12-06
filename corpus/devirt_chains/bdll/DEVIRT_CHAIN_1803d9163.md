# Devirtualized pseudocode — chain bdll_1803d9163

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d9163` |
| seed | `0x792530ba96acc450` |
| insns_emulated | `4000` |
| expected_insns | `2911` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ff5a4fe94482cb2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2698 |
| raw mem_writes | 4975 |
| stmts after lifting | 5799 |
| constant-only writes before fold | 3492 |
| constant-only writes after fold  | 3492 |
| byte-stores coalesced | 332 |
| stmts killed by DCE | 2501 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.43 |

## Final register state (meta.final_regs)

```
   rax = 0x9826e43120359dca
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x2ff5a4fe94482cb4
```

## CSE common sub-expressions

```
    t1 = (v2947 ^ v2792)
    t2 = (v2955 >> 0x13)
    t3 = (v2980 * v2962)
    t4 = (v2982 + v2247)
    t5 = zext<?>(v3064)
    t6 = (v3065 ^ v3056)
    t7 = (v3067 & v3024)
    t8 = (v3117 * v3099)
    t9 = (v3119 + v2057)
   t10 = (v3473 & v3460)
   t11 = (v3493 >> 0x29)
   t12 = (0x19 + v3246)
   t13 = (v3513 & v3460)
   t14 = zext<?>(v3530)
   t15 = (v3531 << 0x29)
   t16 = (v3515 - v2853)
   t17 = (v3546 + v3539)
   t18 = (v4582 + 0x20)
   t19 = (v4584 & v4592)
   t20 = zext<?>(v4611)
   t21 = (v4612 << 0x29)
   t22 = (v4594 - v4627)
   t23 = (v4640 + v4620)
   t24 = (v5252 >> 0x29)
   t25 = (v5304 & v5293)
   t26 = zext<?>(v5338)
   t27 = zext<?>(v5341)
   t28 = zext<?>(v5358)
   t29 = (v5384 >> 0x3f)
   t30 = zext<?>(v5393)
   t31 = (v5367 << 0x29)
   t32 = (v5418 | v5323)
   t33 = zext<?>(v5432)
   t34 = zext<?>(v5440)
   t35 = (v5450 ^ v5448)
   t36 = (v5452 * v5448)
   t37 = (v5463 >> 0x4)
   t38 = zext<?>(v5476)
   t39 = concat(extract<63:8>(v5477), (extract<7:0>(v5396) ^ extract<7:0>(v5440)))
   t40 = (v5486 >> 0x20)
   t41 = zext<?>(v5495)
   t42 = (v5488 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
   t43 = concat(extract<63:8>(v5477), ((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)))
   t44 = concat(extract<63:8>(v5477), (((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440)))
   t45 = (v5498 ^ v5459)
   t46 = (v5528 ^ v5526)
   t47 = (v5530 * v5526)
   t48 = (v5541 >> 0x4)
   t49 = (v5519 * v5448)
   t50 = (v5556 >> 0x20)
   t51 = zext<?>(v5565)
   t52 = (v5558 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t53 = (v5568 ^ v5537)
   t54 = (v5575 * v5526)
   t55 = (v5582 ^ v5552)
   t56 = (v5595 ^ v5593)
   t57 = (v5597 * v5593)
   t58 = (v5608 >> 0x4)
   t59 = (v5619 ^ v5586)
   t60 = (v5628 >> 0x20)
   t61 = zext<?>(v5637)
   t62 = (v5630 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
   t63 = (v5640 ^ v5604)
   t64 = (v5647 * v5593)
   t65 = (v5654 ^ v5552)
   t66 = (v5665 ^ v5658)
   t67 = (v5425 ^ v5674)
   t68 = (v5676 * v5674)
   t69 = (v5687 >> 0x4)
   t70 = (v5667 | v5621)
   t71 = (v5705 >> 0x20)
   t72 = zext<?>(v5714)
   t73 = (v5707 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
   t74 = (v5717 ^ v5683)
   t75 = (v5724 * v5674)
   t76 = (v5731 ^ v5552)
   t77 = (v5742 ^ v5735)
   t78 = (v5744 | v5698)
   t79 = concat(extract<63:8>(v5477), ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440))))
   t80 = concat(extract<63:8>(v5751), ((v5756 == 0) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v5751), (((v5756 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440)))))
   t82 = concat(extract<63:8>(v5769), (extract<7:0>(v5769) ^ (((v5756 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440))))))
   t83 = concat(extract<63:8>(v5769), ((extract<7:0>(v5769) ^ (((v5756 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440))))) & extract<7:0>(v5386)))
   t84 = concat(extract<63:8>(v5769), (((extract<7:0>(v5769) ^ (((v5756 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440))))) & extract<7:0>(v5386)) ^ (((v5756 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440))))))
   t85 = zext<?>(v5793)
   t86 = zext<?>(v5807)
   t87 = (v5808 + v3246)
   t88 = (v5815 & v5823)
   t89 = zext<?>(v5842)
   t90 = (v5825 - v5853)
   t91 = (v5843 << 0x29)
   t92 = (v5861 + v5869)
   t93 = -(v6977)
   t94 = (v6979 & v6987)
   t95 = -(v6975)
   t96 = zext<?>(v7025)
   t97 = zext<?>(v7034)
   t98 = (v7009 & v6987)
   t99 = zext<?>(v7058)
  t100 = (v7059 << 0x29)
  t101 = (v7069 | v7043)
  t102 = zext<?>(v7083)
  t103 = zext<?>(v7091)
  t104 = concat(0x0, extract<7:0>(v7091))
  t105 = (v7137 ^ v7135)
  t106 = (v7139 * v7135)
  t107 = (v7150 >> 0x4)
  t108 = concat(0x0, (extract<7:0>(v7091) & extract<7:0>(v7108)))
  t109 = (v7170 >> 0x20)
  t110 = zext<?>(v7179)
  t111 = (v7172 >> (zext<64>(extract<7:0>(v7156)) & 0x3f))
  t112 = (v7191 ^ v7189)
  t113 = (v7193 * v7189)
  t114 = (v7204 >> 0x4)
  t115 = concat(0x0, ((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))
  t116 = (v7182 ^ v7146)
  t117 = (v7229 >> 0x20)
  t118 = zext<?>(v7238)
  t119 = (v7231 >> (zext<64>(extract<7:0>(v7208)) & 0x3f))
  t120 = (v7222 * v7135)
  t121 = (v7241 ^ v7200)
  t122 = (v7252 * v7189)
  t123 = (v7265 ^ v7263)
  t124 = (v7267 * v7263)
  t125 = (v7278 >> 0x4)
  t126 = (v7259 ^ v7248)
  t127 = (v7296 >> 0x20)
  t128 = zext<?>(v7305)
  t129 = (v7298 >> (zext<64>(extract<7:0>(v7282)) & 0x3f))
  t130 = (v7315 ^ v7289)
  t131 = (v7308 ^ v7274)
  t132 = (v7324 * v7263)
  t133 = (v7331 ^ v7248)
  t134 = (v7076 ^ v7342)
  t135 = (v7344 * v7342)
  t136 = (v7355 >> 0x4)
  t137 = (v7366 ^ v7335)
  t138 = (v7375 >> 0x20)
  t139 = zext<?>(v7384)
  t140 = (v7377 >> (zext<64>(extract<7:0>(v7359)) & 0x3f))
  t141 = (v7368 | v7317)
  t142 = (v7387 ^ v7351)
  t143 = (v7401 * v7342)
  t144 = (v7408 ^ v7248)
  t145 = (v7419 ^ v7412)
  t146 = (v7421 | v7394)
  t147 = concat(0x0, ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))
  t148 = concat(extract<63:8>(v7428), ((v7433 == 0) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v7428), (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))))
  t150 = concat(0x0, (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))))
  t151 = concat(0x0, ((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123))
  t152 = concat(0x0, (((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123) ^ (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))))
  t153 = zext<?>(v7500)
  t154 = concat(extract<63:8>(v7501), ((((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123) ^ (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))) ^ 0x1))
  t155 = concat(0x7bf767731d72b1, (0x1 | ((((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123) ^ (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))) ^ 0x1)))
  t156 = zext<?>(v7524)
  t157 = zext<?>(v9014)
  t158 = (v9249 + v3155)
  t159 = (v9342 + v9243)
  t160 = concat(0x0, ((((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123) ^ (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))) ^ 0x1))
  t161 = concat(0x0, (((((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123) ^ (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))) ^ 0x1) | 0x1))
  t162 = zext<?>(v9419)
  t163 = zext<?>(v9422)
  t164 = (v9495 - v9497)
  t165 = (v9499 * v9507)
  t166 = (v9538 + v9497)
  t167 = (v10009 - v10016)
  t168 = -(v10016)
  t169 = (v10116 - v10109)
  t170 = (v10118 * v9507)
  t171 = (v10126 + v10109)
  t172 = (v9497 + v10273)
  t173 = (v10275 + v10297)
  t174 = (v10341 - v10331)
  t175 = (v10415 ^ v10423)
  t176 = (v10432 * v10425)
  t177 = (v10438 * v10425)
  t178 = (v10440 + v10423)
  t179 = (v10454 + v10434)
  t180 = (v10466 - v10468)
  t181 = (v10470 * v9507)
  t182 = (v10478 + v10468)
  t183 = (v10490 * v2962)
  t184 = (v10498 + v10492)
  t185 = (v10987 + v10977)
  t186 = (v11027 - v11035)
  t187 = -(v11675)
  t188 = (v11685 * v11677)
  t189 = (v11687 + v11675)
  t190 = (v11699 * v11691)
  t191 = (v11808 * v3099)
  t192 = (v11816 + v11810)
  t193 = (v13560 ^ v13558)
  t194 = (v13564 * v13558)
  t195 = (v13594 >> 0x24)
  t196 = (v13623 >> 0x20)
  t197 = zext<?>(v13632)
  t198 = (v13625 >> (zext<64>(extract<7:0>(v13598)) & 0x3f))
  t199 = (v13644 ^ v13642)
  t200 = (v13646 * v13642)
  t201 = (v13657 >> 0x24)
  t202 = (v13635 ^ v13571)
  t203 = (v13668 * v13558)
  t204 = (v13679 >> 0x20)
  t205 = zext<?>(v13688)
  t206 = (v13681 >> (zext<64>(extract<7:0>(v13661)) & 0x3f))
  t207 = (v13691 ^ v13653)
  t208 = (v13698 * v13642)
  t209 = (v13705 ^ v13675)
  t210 = (v13718 ^ v13716)
  t211 = (v13731 * v13716)
  t212 = (v13742 >> 0x24)
  t213 = (v13757 ^ v13709)
  t214 = (v13766 >> 0x20)
  t215 = zext<?>(v13775)
  t216 = (v13768 >> (zext<64>(extract<7:0>(v13750)) & 0x3f))
  t217 = (v13778 ^ v13738)
  t218 = (v13785 * v13716)
  t219 = (v13792 ^ v13675)
  t220 = (v13814 ^ v13796)
  t221 = (v13816 | v13759)
  t222 = concat(0xe6d6a72c5aacb6, ((v13828 == 1) ? 0x1 : 0x0))
  t223 = (v13834 ^ v13832)
  t224 = (v13836 * v13832)
  t225 = (v13847 >> 0x24)
  t226 = (v13858 >> 0x20)
  t227 = zext<?>(v13867)
  t228 = (v13860 >> (zext<64>(extract<7:0>(v13851)) & 0x3f))
  t229 = (v13870 ^ v13843)
  t230 = (v13877 * v13832)
  t231 = concat(0x0, (0x1 & ((v13828 == 1) ? 0x1 : 0x0)))
  t232 = (v13884 ^ v13675)
  t233 = concat(0x0, ((v13919 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v13982)
  t235 = zext<?>(v13985)
  t236 = (v14204 ^ v14200)
  t237 = (v14206 * v14200)
  t238 = (v14234 >> 0x3c)
  t239 = (v14256 >> 0x20)
  t240 = zext<?>(v14265)
  t241 = (v14258 >> (zext<64>(extract<7:0>(v14238)) & 0x3f))
  t242 = (v14268 ^ v14213)
  t243 = (v14299 ^ v14295)
  t244 = (v14301 * v14295)
  t245 = (v14312 >> 0x3c)
  t246 = (v14293 * v14325)
  t247 = (v14331 >> 0x20)
  t248 = zext<?>(v14340)
  t249 = (v14333 >> (zext<64>(extract<7:0>(v14318)) & 0x3f))
  t250 = (v14343 ^ v14308)
  t251 = (v14350 * v14295)
  t252 = (v14357 ^ v14327)
  t253 = (v14372 ^ v14370)
  t254 = (v14376 * v14370)
  t255 = (v14387 >> 0x3c)
  t256 = (v14402 ^ v14361)
  t257 = (v14411 >> 0x20)
  t258 = zext<?>(v14420)
  t259 = (v14413 >> (zext<64>(extract<7:0>(v14395)) & 0x3f))
  t260 = (v14423 ^ v14383)
  t261 = (v14430 * v14370)
  t262 = (v14437 ^ v14368)
  t263 = (v14461 ^ v14454)
  t264 = (v14463 | v14404)
  t265 = concat(0xfe1bf8930357d3, ((v14520 == 1) ? 0x1 : 0x0))
  t266 = (v14526 ^ v14524)
  t267 = (v14528 * v14524)
  t268 = (v14539 >> 0x3c)
  t269 = (v14550 >> 0x20)
  t270 = zext<?>(v14559)
  t271 = (v14552 >> (zext<64>(extract<7:0>(v14543)) & 0x3f))
  t272 = (v14562 ^ v14535)
  t273 = (v14569 * v14524)
  t274 = concat(extract<63:8>(v14383), 0x0)
  t275 = (v14576 ^ v14441)
  t276 = concat(0x0, ((v14604 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v14966)
  t278 = (v15063 | v13986)
  t279 = (v15077 * v15070)
  t280 = (v15083 + v15079)
  t281 = zext<?>(v15499)
  t282 = zext<?>(v15502)
  t283 = zext<?>(v15517)
  t284 = zext<?>(v15522)
  t285 = zext<?>(v15527)
  t286 = zext<?>(v15535)
  t287 = zext<?>(v15544)
  t288 = zext<?>(v15547)
  t289 = zext<?>(v15556)
  t290 = (v15564 >> 0x17)
  t291 = (v15573 >> 0x16)
  t292 = zext<?>(v15582)
  t293 = concat(0x0, ((v15599 == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, (((~(v15616) & ~(v15620)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v15624)
  t296 = zext<?>(v15635)
  t297 = zext<?>(v15640)
  t298 = zext<?>(v15648)
  t299 = zext<?>(v15657)
  t300 = zext<?>(v15668)
  t301 = (v15658 << 0x17)
  t302 = (v15676 | v15557)
  t303 = (v15690 >> 0x2e)
  t304 = (v15200 >> 0x2d)
  t305 = zext<?>(v15706)
  t306 = concat(0x0, ((v15726 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v15730)
  t308 = concat(0x0, ((v15747 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v15755)
  t310 = zext<?>(v15770)
  t311 = concat(0x0, ((v15777 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v15781)
  t313 = concat(0x0, (((~(v15798) & ~(v15802)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v15806)
  t315 = zext<?>(v15814)
  t316 = zext<?>(v15822)
  t317 = zext<?>(v15831)
  t318 = (v15840 & v15683)
  t319 = zext<?>(v15849)
  t320 = (v15850 << 0x2e)
  t321 = (v15842 | v15858)
  t322 = concat(extract<63:8>(v15683), 0xc4)
  t323 = (v15966 ^ v15962)
  t324 = (v15968 * v15962)
  t325 = (v15979 >> 0x24)
  t326 = (v16000 >> 0x20)
  t327 = zext<?>(v16009)
  t328 = (v16002 >> (zext<64>(extract<7:0>(v15983)) & 0x3f))
  t329 = (v16012 ^ v15975)
  t330 = (v16019 * v15962)
  t331 = (v16026 ^ v13675)
  t332 = (v16152 + v16030)
  t333 = (v16173 - v16075)
  t334 = (v16207 + v16175)
  t335 = (v16209 * v16217)
  t336 = (v16219 + v16075)
  t337 = (v16278 - v16241)
  t338 = (v16260 - v16241)
  t339 = (v16294 - v16290)
  t340 = (v16312 ^ v16314)
  t341 = (v16316 * v16314)
  t342 = (v16327 >> 0x3c)
  t343 = (v16338 + v16302)
  t344 = (v16348 >> 0x20)
  t345 = zext<?>(v16357)
  t346 = (v16350 >> (zext<64>(extract<7:0>(v16331)) & 0x3f))
  t347 = (v16360 ^ v16323)
  t348 = (v16367 * v16314)
  t349 = (v16374 ^ v14368)
  t350 = (v16391 + v16241)
  t351 = (v16378 - v16241)
  t352 = (v16401 - v16290)
  t353 = (v16425 - v16393)
  t354 = (v16447 + v16439)
  t355 = (v16393 + v15135)
  t356 = (v16473 + v16465)
  t357 = (v16519 - v16521)
  t358 = (v16523 - v16512)
  t359 = (v16539 + v16531)
  t360 = (v16674 * v16676)
  t361 = (v16678 - v16682)
  t362 = (v16694 + v16682)
  t363 = (v16706 * v16708)
  t364 = (v16708 - v16714)
  t365 = (v16724 | v16692)
  t366 = (v16733 * v16716)
  t367 = (v16714 + v16735)
  t368 = (v16747 - v16739)
  t369 = (v16710 - v16739)
  t370 = (v16739 + v16757)
  t371 = (v16761 - v16757)
  t372 = (v16757 + v16735)
  t373 = (v16716 - v16807)
  t374 = (v16840 - v16832)
  t375 = (v16861 + v16842)
  t376 = (v16726 * v16863)
  t377 = (v16884 - v16880)
  t378 = (v16900 + v16892)
  t379 = (v16927 * v16676)
  t380 = (v16933 * v16676)
  t381 = (v16939 - v16698)
  t382 = (v16949 * v16217)
  t383 = (v16990 * v16217)
  t384 = (v17013 | v17015)
  t385 = (v16863 - v16880)
  t386 = (v17070 - v17057)
  t387 = (v17099 * v16941)
  t388 = (v16929 - v16698)
  t389 = (v17105 - v17101)
  t390 = (v16935 - v16698)
  t391 = (v17127 - v17101)
  t392 = (v17143 + v16698)
  t393 = (v16941 - v17143)
  t394 = (v16880 + v16832)
  t395 = (v17247 + v17086)
  t396 = (v17263 + v17255)
  t397 = (v17292 * v17294)
  t398 = (v17296 - v17300)
  t399 = (v17294 - v17300)
  t400 = (v17300 + v17310)
  t401 = (v17314 - v17310)
  t402 = (v17092 * v17330)
  t403 = (v17338 + v17322)
  t404 = (v17495 - v17493)
  t405 = (v17505 + v17497)
  t406 = (v17527 - v17519)
  t407 = (v17519 + v15135)
  t408 = (v17545 + v17537)
  t409 = (v16980 - v17578)
  t410 = (v17588 + v17580)
  t411 = (v17580 - v17598)
  t412 = (v17610 + v17602)
  t413 = (v17632 + v17624)
  t414 = (v17654 + v17646)
  t415 = (v17668 + v17578)
  t416 = (v17676 + v17598)
  t417 = (v17716 + v17708)
  t418 = (v17718 + v16487)
  t419 = (v17926 * v17924)
  t420 = (v17932 >> 0x20)
  t421 = (v17941 >> 0x3c)
  t422 = (v17934 >> (zext<64>(extract<7:0>(v17943)) & 0x3f))
  t423 = (v17950 ^ v17928)
  t424 = (v17957 * v17924)
  t425 = (v17964 ^ v17922)
  t426 = (v17975 * v17968)
  t427 = -(v17977)
  t428 = (v17993 * v17968)
  t429 = -(v17995)
  t430 = (v18011 * v17968)
  t431 = -(v18013)
  t432 = (v18029 * v17968)
  t433 = -(v18031)
  t434 = (v18047 * v17968)
  t435 = (v18053 ^ v17922)
  t436 = (v18055 ^ v18049)
  t437 = (v18069 * v17968)
  t438 = (v18075 - v18071)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2050)
  t447 = extract<55:48>(v2050)
  t448 = extract<47:40>(v2050)
  t449 = extract<39:32>(v2050)
  t450 = extract<31:24>(v2050)
  t451 = extract<23:16>(v2050)
  t452 = extract<15:8>(v2050)
  t453 = extract<63:56>(v2056)
  t454 = extract<55:48>(v2056)
  t455 = extract<47:40>(v2056)
  t456 = extract<39:32>(v2056)
  t457 = extract<31:24>(v2056)
  t458 = extract<23:16>(v2056)
  t459 = extract<15:8>(v2056)
  t460 = extract<63:56>(v2048)
  t461 = extract<55:48>(v2048)
  t462 = extract<47:40>(v2048)
  t463 = extract<39:32>(v2048)
  t464 = extract<31:24>(v2048)
  t465 = extract<23:16>(v2048)
  t466 = extract<15:8>(v2048)
  t467 = extract<63:56>(v2049)
  t468 = extract<55:48>(v2049)
  t469 = extract<47:40>(v2049)
  t470 = extract<39:32>(v2049)
  t471 = extract<31:24>(v2049)
  t472 = extract<23:16>(v2049)
  t473 = extract<15:8>(v2049)
  t474 = extract<63:56>(v2055)
  t475 = extract<55:48>(v2055)
  t476 = extract<47:40>(v2055)
  t477 = extract<39:32>(v2055)
  t478 = extract<31:24>(v2055)
  t479 = extract<23:16>(v2055)
  t480 = extract<15:8>(v2055)
  t481 = extract<63:56>(v2054)
  t482 = extract<55:48>(v2054)
  t483 = extract<47:40>(v2054)
  t484 = extract<39:32>(v2054)
  t485 = extract<31:24>(v2054)
  t486 = extract<23:16>(v2054)
  t487 = extract<15:8>(v2054)
  t488 = extract<63:56>(v2051)
  t489 = extract<55:48>(v2051)
  t490 = extract<47:40>(v2051)
  t491 = extract<39:32>(v2051)
  t492 = extract<31:24>(v2051)
  t493 = extract<23:16>(v2051)
  t494 = extract<15:8>(v2051)
  t495 = extract<63:56>(v2247)
  t496 = extract<55:48>(v2247)
  t497 = extract<47:40>(v2247)
  t498 = extract<39:32>(v2247)
  t499 = extract<31:24>(v2247)
  t500 = extract<23:16>(v2247)
  t501 = extract<15:8>(v2247)
  t502 = extract<63:56>(v2058)
  t503 = extract<55:48>(v2058)
  t504 = extract<47:40>(v2058)
  t505 = extract<39:32>(v2058)
  t506 = extract<31:24>(v2058)
  t507 = extract<23:16>(v2058)
  t508 = extract<15:8>(v2058)
  t509 = extract<63:56>(v2053)
  t510 = extract<55:48>(v2053)
  t511 = extract<47:40>(v2053)
  t512 = extract<39:32>(v2053)
  t513 = extract<31:24>(v2053)
  t514 = extract<23:16>(v2053)
  t515 = extract<15:8>(v2053)
  t516 = extract<63:56>(v2057)
  t517 = extract<55:48>(v2057)
  t518 = extract<47:40>(v2057)
  t519 = extract<39:32>(v2057)
  t520 = extract<31:24>(v2057)
  t521 = extract<23:16>(v2057)
  t522 = extract<15:8>(v2057)
  t523 = extract<63:56>(v2792)
  t524 = extract<55:48>(v2792)
  t525 = extract<47:40>(v2792)
  t526 = extract<39:32>(v2792)
  t527 = extract<31:24>(v2792)
  t528 = extract<23:16>(v2792)
  t529 = extract<15:8>(v2792)
  t530 = extract<63:56>(v2962)
  t531 = extract<55:48>(v2962)
  t532 = extract<47:40>(v2962)
  t533 = extract<39:32>(v2962)
  t534 = extract<31:24>(v2962)
  t535 = extract<23:16>(v2962)
  t536 = extract<15:8>(v2962)
  t537 = extract<63:56>(v2986)
  t538 = extract<55:48>(v2986)
  t539 = extract<47:40>(v2986)
  t540 = extract<39:32>(v2986)
  t541 = extract<31:24>(v2986)
  t542 = extract<23:16>(v2986)
  t543 = extract<15:8>(v2986)
  t544 = extract<31:0>(v2792)
  t545 = extract<63:56>(v3099)
  t546 = extract<55:48>(v3099)
  t547 = extract<47:40>(v3099)
  t548 = extract<39:32>(v3099)
  t549 = extract<31:24>(v3099)
  t550 = extract<23:16>(v3099)
  t551 = extract<15:8>(v3099)
  t552 = extract<63:56>(v3123)
  t553 = extract<55:48>(v3123)
  t554 = extract<47:40>(v3123)
  t555 = extract<39:32>(v3123)
  t556 = extract<31:24>(v3123)
  t557 = extract<23:16>(v3123)
  t558 = extract<15:8>(v3123)
  t559 = extract<63:56>(v3155)
  t560 = extract<55:48>(v3155)
  t561 = extract<47:40>(v3155)
  t562 = extract<39:32>(v3155)
  t563 = extract<31:24>(v3155)
  t564 = extract<23:16>(v3155)
  t565 = extract<15:8>(v3155)
  t566 = extract<63:56>(v3168)
  t567 = extract<55:48>(v3168)
  t568 = extract<47:40>(v3168)
  t569 = extract<39:32>(v3168)
  t570 = extract<31:24>(v3168)
  t571 = extract<23:16>(v3168)
  t572 = extract<15:8>(v3168)
  t573 = extract<63:56>(v3248)
  t574 = extract<55:48>(v3248)
  t575 = extract<47:40>(v3248)
  t576 = extract<39:32>(v3248)
  t577 = extract<31:24>(v3248)
  t578 = extract<23:16>(v3248)
  t579 = extract<15:8>(v3248)
  t580 = extract<63:56>(v3287)
  t581 = extract<55:48>(v3287)
  t582 = extract<47:40>(v3287)
  t583 = extract<39:32>(v3287)
  t584 = extract<31:24>(v3287)
  t585 = extract<23:16>(v3287)
  t586 = extract<15:8>(v3287)
  t587 = extract<63:56>(v3300)
  t588 = extract<55:48>(v3300)
  t589 = extract<47:40>(v3300)
  t590 = extract<39:32>(v3300)
  t591 = extract<31:24>(v3300)
  t592 = extract<23:16>(v3300)
  t593 = extract<15:8>(v3300)
  t594 = extract<63:56>(v3313)
  t595 = extract<55:48>(v3313)
  t596 = extract<47:40>(v3313)
  t597 = extract<39:32>(v3313)
  t598 = extract<31:24>(v3313)
  t599 = extract<23:16>(v3313)
  t600 = extract<15:8>(v3313)
  t601 = extract<63:56>(v3352)
  t602 = extract<55:48>(v3352)
  t603 = extract<47:40>(v3352)
  t604 = extract<39:32>(v3352)
  t605 = extract<31:24>(v3352)
  t606 = extract<23:16>(v3352)
  t607 = extract<15:8>(v3352)
  t608 = extract<63:56>(v3246)
  t609 = extract<55:48>(v3246)
  t610 = extract<47:40>(v3246)
  t611 = extract<39:32>(v3246)
  t612 = extract<31:24>(v3246)
  t613 = extract<23:16>(v3246)
  t614 = extract<15:8>(v3246)
  t615 = extract<63:56>(v3475)
  t616 = extract<55:48>(v3475)
  t617 = extract<47:40>(v3475)
  t618 = extract<39:32>(v3475)
  t619 = extract<31:24>(v3475)
  t620 = extract<23:16>(v3475)
  t621 = extract<15:8>(v3475)
  t622 = extract<63:56>(v3495)
  t623 = extract<55:48>(v3495)
  t624 = extract<47:40>(v3495)
  t625 = extract<39:32>(v3495)
  t626 = extract<31:24>(v3495)
  t627 = extract<23:16>(v3495)
  t628 = extract<15:8>(v3495)
  t629 = (v3515 - 0x19)
  t630 = (extract<31:0>(v3495) + zext<?>(v3524))
  t631 = (v4594 - 0x20)
  t632 = (extract<31:0>(v4609) + zext<?>(v4603))
  t633 = extract<63:56>(v5254)
  t634 = extract<55:48>(v5254)
  t635 = extract<47:40>(v5254)
  t636 = extract<39:32>(v5254)
  t637 = extract<31:24>(v5254)
  t638 = extract<23:16>(v5254)
  t639 = extract<15:8>(v5254)
  t640 = extract<31:0>(v5261)
  t641 = (v5338 + zext<?>(v5332))
  t642 = ((v5341 + 0xffffffff) + 0x1)
  t643 = extract<31:0>(v5386)
  t644 = extract<63:56>(v5386)
  t645 = extract<55:48>(v5386)
  t646 = extract<47:40>(v5386)
  t647 = extract<39:32>(v5386)
  t648 = extract<31:24>(v5386)
  t649 = extract<23:16>(v5386)
  t650 = extract<15:8>(v5386)
  t651 = (v5358 >> 0x16)
  t652 = (v5432 & 0x1)
  t653 = extract<31:0>(v5396)
  t654 = extract<31:0>(v5469)
  t655 = extract<31:0>(v5545)
  t656 = extract<31:0>(v5612)
  t657 = extract<31:0>(v5691)
  t658 = (((extract<7:0>(v5769) ^ (((v5756 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440))))) & extract<7:0>(v5386)) ^ (((v5756 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5396) ^ extract<7:0>(v5440)) & extract<7:0>(v5386)) ^ extract<7:0>(v5440)))))
  t659 = zext<?>(v5792)
  t660 = extract<63:56>(v5794)
  t661 = extract<55:48>(v5794)
  t662 = extract<47:40>(v5794)
  t663 = extract<39:32>(v5794)
  t664 = extract<31:24>(v5793)
  t665 = extract<23:16>(v5793)
  t666 = extract<15:8>(v5793)
  t667 = (v5793 << 0x4)
  t668 = (v5825 - v3475)
  t669 = (extract<31:0>(v5840) + zext<?>(v5834))
  t670 = (v6989 - 0x1)
  t671 = (0xffffffff + zext<?>(v7019))
  t672 = (v7025 - extract<31:0>(v5254))
  t673 = (v7043 - v6989)
  t674 = (v7034 + zext<?>(v7052))
  t675 = (v7058 >> 0x16)
  t676 = (v7083 & 0x1)
  t677 = extract<63:56>(v7108)
  t678 = extract<55:48>(v7108)
  t679 = extract<47:40>(v7108)
  t680 = extract<39:32>(v7108)
  t681 = extract<31:24>(v7108)
  t682 = extract<23:16>(v7108)
  t683 = extract<15:8>(v7108)
  t684 = extract<31:0>(v7156)
  t685 = extract<31:0>(v7208)
  t686 = extract<31:0>(v7282)
  t687 = extract<31:0>(v7359)
  t688 = extract<31:0>(v7482)
  t689 = (0x1 | ((((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123) ^ (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))) ^ 0x1))
  t690 = zext<?>(v7523)
  t691 = zext<?>(v7497)
  t692 = extract<63:56>(v9346)
  t693 = extract<55:48>(v9346)
  t694 = extract<47:40>(v9346)
  t695 = extract<39:32>(v9346)
  t696 = extract<31:24>(v9346)
  t697 = extract<23:16>(v9346)
  t698 = extract<15:8>(v9346)
  t699 = (((((((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091)))) & v7123) ^ (((v7433 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7091) & extract<7:0>(v7108)) ^ extract<7:0>(v7091))))) ^ 0x1) | 0x1)
  t700 = zext<?>(v9418)
  t701 = (v9419 & 0x1)
  t702 = extract<63:56>(v9507)
  t703 = extract<55:48>(v9507)
  t704 = extract<47:40>(v9507)
  t705 = extract<39:32>(v9507)
  t706 = extract<31:24>(v9422)
  t707 = extract<23:16>(v9422)
  t708 = extract<15:8>(v9422)
  t709 = extract<63:56>(v9542)
  t710 = extract<55:48>(v9542)
  t711 = extract<47:40>(v9542)
  t712 = extract<39:32>(v9542)
  t713 = extract<31:24>(v9542)
  t714 = extract<23:16>(v9542)
  t715 = extract<15:8>(v9542)
  t716 = extract<63:56>(v10130)
  t717 = extract<55:48>(v10130)
  t718 = extract<47:40>(v10130)
  t719 = extract<39:32>(v10130)
  t720 = extract<31:24>(v10130)
  t721 = extract<23:16>(v10130)
  t722 = extract<15:8>(v10130)
  t723 = extract<63:56>(v10605)
  t724 = extract<55:48>(v10605)
  t725 = extract<47:40>(v10605)
  t726 = extract<39:32>(v10605)
  t727 = extract<31:24>(v10605)
  t728 = extract<23:16>(v10605)
  t729 = extract<15:8>(v10605)
  t730 = extract<63:56>(v10618)
  t731 = extract<55:48>(v10618)
  t732 = extract<47:40>(v10618)
  t733 = extract<39:32>(v10618)
  t734 = extract<31:24>(v10618)
  t735 = extract<23:16>(v10618)
  t736 = extract<15:8>(v10618)
  t737 = extract<63:56>(v10069)
  t738 = extract<55:48>(v10069)
  t739 = extract<47:40>(v10069)
  t740 = extract<39:32>(v10069)
  t741 = extract<31:24>(v10069)
  t742 = extract<23:16>(v10069)
  t743 = extract<15:8>(v10069)
  t744 = extract<63:56>(v10692)
  t745 = extract<55:48>(v10692)
  t746 = extract<47:40>(v10692)
  t747 = extract<39:32>(v10692)
  t748 = extract<31:24>(v10692)
  t749 = extract<23:16>(v10692)
  t750 = extract<15:8>(v10692)
  t751 = extract<63:56>(v10458)
  t752 = extract<55:48>(v10458)
  t753 = extract<47:40>(v10458)
  t754 = extract<39:32>(v10458)
  t755 = extract<31:24>(v10458)
  t756 = extract<23:16>(v10458)
  t757 = extract<15:8>(v10458)
  t758 = extract<63:56>(v10482)
  t759 = extract<55:48>(v10482)
  t760 = extract<47:40>(v10482)
  t761 = extract<39:32>(v10482)
  t762 = extract<31:24>(v10482)
  t763 = extract<23:16>(v10482)
  t764 = extract<15:8>(v10482)
  t765 = extract<63:56>(v10502)
  t766 = extract<55:48>(v10502)
  t767 = extract<47:40>(v10502)
  t768 = extract<39:32>(v10502)
  t769 = extract<31:24>(v10502)
  t770 = extract<23:16>(v10502)
  t771 = extract<15:8>(v10502)
  t772 = extract<63:56>(v10817)
  t773 = extract<55:48>(v10817)
  t774 = extract<47:40>(v10817)
  t775 = extract<39:32>(v10817)
  t776 = extract<31:24>(v10817)
  t777 = extract<23:16>(v10817)
  t778 = extract<15:8>(v10817)
  t779 = extract<63:56>(v11059)
  t780 = extract<55:48>(v11059)
  t781 = extract<47:40>(v11059)
  t782 = extract<39:32>(v11059)
  t783 = extract<31:24>(v11059)
  t784 = extract<23:16>(v11059)
  t785 = extract<15:8>(v11059)
  t786 = extract<63:56>(v11417)
  t787 = extract<55:48>(v11417)
  t788 = extract<47:40>(v11417)
  t789 = extract<39:32>(v11417)
  t790 = extract<31:24>(v11417)
  t791 = extract<23:16>(v11417)
  t792 = extract<15:8>(v11417)
  t793 = extract<63:56>(v11820)
  t794 = extract<55:48>(v11820)
  t795 = extract<47:40>(v11820)
  t796 = extract<39:32>(v11820)
  t797 = extract<31:24>(v11820)
  t798 = extract<23:16>(v11820)
  t799 = extract<15:8>(v11820)
  t800 = extract<63:56>(v12118)
  t801 = extract<55:48>(v12118)
  t802 = extract<47:40>(v12118)
  t803 = extract<39:32>(v12118)
  t804 = extract<31:24>(v12118)
  t805 = extract<23:16>(v12118)
  t806 = extract<15:8>(v12118)
  t807 = extract<63:56>(v12982)
  t808 = extract<55:48>(v12982)
  t809 = extract<47:40>(v12982)
  t810 = extract<39:32>(v12982)
  t811 = extract<31:24>(v12982)
  t812 = extract<23:16>(v12982)
  t813 = extract<15:8>(v12982)
  t814 = extract<31:0>(v13598)
  t815 = extract<31:0>(v13661)
  t816 = extract<63:56>(v13562)
  t817 = extract<55:48>(v13562)
  t818 = extract<47:40>(v13562)
  t819 = extract<39:32>(v13562)
  t820 = extract<31:24>(v13562)
  t821 = extract<23:16>(v13562)
  t822 = extract<15:8>(v13562)
  t823 = extract<31:0>(v13750)
  t824 = extract<63:56>(v13675)
  t825 = extract<55:48>(v13675)
  t826 = extract<47:40>(v13675)
  t827 = extract<39:32>(v13675)
  t828 = extract<31:24>(v13675)
  t829 = extract<23:16>(v13675)
  t830 = extract<15:8>(v13675)
  t831 = extract<31:0>(v13851)
  t832 = (v13897 - v13904)
  t833 = (0x1 & ((v13828 == 1) ? 0x1 : 0x0))
  t834 = zext<?>(v13981)
  t835 = (extract<31:0>(v13923) & v13982)
  t836 = extract<63:56>(v13986)
  t837 = extract<55:48>(v13986)
  t838 = extract<47:40>(v13986)
  t839 = extract<39:32>(v13986)
  t840 = extract<31:24>(v13985)
  t841 = extract<23:16>(v13985)
  t842 = extract<15:8>(v13985)
  t843 = extract<31:0>(v14238)
  t844 = extract<31:0>(v14318)
  t845 = extract<31:0>(v14395)
  t846 = extract<63:56>(v14368)
  t847 = extract<55:48>(v14368)
  t848 = extract<47:40>(v14368)
  t849 = extract<39:32>(v14368)
  t850 = extract<31:24>(v14368)
  t851 = extract<23:16>(v14368)
  t852 = extract<15:8>(v14368)
  t853 = extract<31:0>(v14543)
  t854 = (v14589 - v14596)
  t855 = extract<31:0>(v14580)
  t856 = extract<63:56>(v15161)
  t857 = extract<55:48>(v15161)
  t858 = extract<47:40>(v15161)
  t859 = extract<39:32>(v15161)
  t860 = extract<31:24>(v15161)
  t861 = extract<23:16>(v15161)
  t862 = extract<15:8>(v15161)
  t863 = extract<63:56>(v15174)
  t864 = extract<55:48>(v15174)
  t865 = extract<47:40>(v15174)
  t866 = extract<39:32>(v15174)
  t867 = extract<31:24>(v15174)
  t868 = extract<23:16>(v15174)
  t869 = extract<15:8>(v15174)
  t870 = extract<63:56>(v15187)
  t871 = extract<55:48>(v15187)
  t872 = extract<47:40>(v15187)
  t873 = extract<39:32>(v15187)
  t874 = extract<31:24>(v15187)
  t875 = extract<23:16>(v15187)
  t876 = extract<15:8>(v15187)
  t877 = extract<63:56>(v15202)
  t878 = extract<55:48>(v15202)
  t879 = extract<47:40>(v15202)
  t880 = extract<39:32>(v15202)
  t881 = extract<31:24>(v15202)
  t882 = extract<23:16>(v15202)
  t883 = extract<15:8>(v15202)
  t884 = extract<63:56>(v15215)
  t885 = extract<55:48>(v15215)
  t886 = extract<47:40>(v15215)
  t887 = extract<39:32>(v15215)
  t888 = extract<31:24>(v15215)
  t889 = extract<23:16>(v15215)
  t890 = extract<15:8>(v15215)
  t891 = extract<31:0>(v15200)
  t892 = (v15499 & 0x37dc3b)
  t893 = extract<31:0>((v15503 * 0x2))
  t894 = extract<31:0>((v15200 + v15520))
  t895 = (v15522 & 0x7fffff)
  t896 = -(v15517)
  t897 = extract<31:0>((v15200 + v15536))
  t898 = (v15544 + 0x77dc3b)
  t899 = (v15547 & 0x7fffff)
  t900 = (extract<31:0>(v15575) & 0x8e143)
  t901 = (v15527 - 0x77dc3b)
  t902 = (v15556 - v15527)
  t903 = (extract<31:0>(v15566) + extract<31:0>(v15605))
  t904 = extract<31:0>((v15625 + v15633))
  t905 = (v15635 & 0x7fffff)
  t906 = (v15635 - v15582)
  t907 = (v15648 - extract<31:0>(v15622))
  t908 = (v15657 & 0x7fffff)
  t909 = (extract<31:0>(v15699) & 0x1d734)
  t910 = (v15624 & 0x7fffff)
  t911 = (extract<31:0>(v15728) & extract<31:0>(v15605))
  t912 = (v15640 - 0x470a1)
  t913 = (extract<31:0>(v15753) | v15730)
  t914 = (v15582 + extract<31:0>(v15622))
  t915 = (extract<31:0>(v15779) & extract<31:0>(v15622))
  t916 = (v15668 - v15640)
  t917 = (extract<31:0>(v15804) | v15781)
  t918 = (v15806 | v15706)
  t919 = (v15755 + extract<31:0>(v15692))
  t920 = (v15822 - v15814)
  t921 = (v15831 + 0x2eb9a)
  t922 = extract<63:56>(v15865)
  t923 = extract<55:48>(v15865)
  t924 = extract<47:40>(v15865)
  t925 = extract<39:32>(v15865)
  t926 = extract<31:24>(v15865)
  t927 = extract<23:16>(v15865)
  t928 = extract<15:8>(v15865)
  t929 = extract<63:56>(v15872)
  t930 = extract<55:48>(v15872)
  t931 = extract<47:40>(v15872)
  t932 = extract<39:32>(v15872)
  t933 = extract<31:24>(v15872)
  t934 = extract<23:16>(v15872)
  t935 = extract<15:8>(v15872)
  t936 = extract<31:0>(v15983)
  t937 = extract<63:56>(v16154)
  t938 = extract<55:48>(v16154)
  t939 = extract<47:40>(v16154)
  t940 = extract<39:32>(v16154)
  t941 = extract<31:24>(v16154)
  t942 = extract<23:16>(v16154)
  t943 = extract<15:8>(v16154)
  t944 = extract<31:0>(v16331)
  t945 = extract<63:56>(v16487)
  t946 = extract<55:48>(v16487)
  t947 = extract<47:40>(v16487)
  t948 = extract<39:32>(v16487)
  t949 = extract<31:24>(v16487)
  t950 = extract<23:16>(v16487)
  t951 = extract<15:8>(v16487)
  t952 = extract<63:56>(v16495)
  t953 = extract<55:48>(v16495)
  t954 = extract<47:40>(v16495)
  t955 = extract<39:32>(v16495)
  t956 = extract<31:24>(v16495)
  t957 = extract<23:16>(v16495)
  t958 = extract<15:8>(v16495)
  t959 = extract<63:56>(v16769)
  t960 = extract<55:48>(v16769)
  t961 = extract<47:40>(v16769)
  t962 = extract<39:32>(v16769)
  t963 = extract<31:24>(v16769)
  t964 = extract<23:16>(v16769)
  t965 = extract<15:8>(v16769)
  t966 = extract<63:56>(v16788)
  t967 = extract<55:48>(v16788)
  t968 = extract<47:40>(v16788)
  t969 = extract<39:32>(v16788)
  t970 = extract<31:24>(v16788)
  t971 = extract<23:16>(v16788)
  t972 = extract<15:8>(v16788)
  t973 = extract<63:56>(v16902)
  t974 = extract<55:48>(v16902)
  t975 = extract<47:40>(v16902)
  t976 = extract<39:32>(v16902)
  t977 = extract<31:24>(v16902)
  t978 = extract<23:16>(v16902)
  t979 = extract<15:8>(v16902)
  t980 = extract<63:56>(v16951)
  t981 = extract<55:48>(v16951)
  t982 = extract<47:40>(v16951)
  t983 = extract<39:32>(v16951)
  t984 = extract<31:24>(v16951)
  t985 = extract<23:16>(v16951)
  t986 = extract<15:8>(v16951)
  t987 = extract<63:56>(v16998)
  t988 = extract<55:48>(v16998)
  t989 = extract<47:40>(v16998)
  t990 = extract<39:32>(v16998)
  t991 = extract<31:24>(v16998)
  t992 = extract<23:16>(v16998)
  t993 = extract<15:8>(v16998)
  t994 = extract<63:56>(v17197)
  t995 = extract<55:48>(v17197)
  t996 = extract<47:40>(v17197)
  t997 = extract<39:32>(v17197)
  t998 = extract<31:24>(v17197)
  t999 = extract<23:16>(v17197)
  t1000 = extract<15:8>(v17197)
  t1001 = extract<63:56>(v17228)
  t1002 = extract<55:48>(v17228)
  t1003 = extract<47:40>(v17228)
  t1004 = extract<39:32>(v17228)
  t1005 = extract<31:24>(v17228)
  t1006 = extract<23:16>(v17228)
  t1007 = extract<15:8>(v17228)
  t1008 = extract<63:56>(v17273)
  t1009 = extract<55:48>(v17273)
  t1010 = extract<47:40>(v17273)
  t1011 = extract<39:32>(v17273)
  t1012 = extract<31:24>(v17273)
  t1013 = extract<23:16>(v17273)
  t1014 = extract<15:8>(v17273)
  t1015 = extract<63:56>(v17342)
  t1016 = extract<55:48>(v17342)
  t1017 = extract<47:40>(v17342)
  t1018 = extract<39:32>(v17342)
  t1019 = extract<31:24>(v17342)
  t1020 = extract<23:16>(v17342)
  t1021 = extract<15:8>(v17342)
  t1022 = extract<63:56>(v17559)
  t1023 = extract<55:48>(v17559)
  t1024 = extract<47:40>(v17559)
  t1025 = extract<39:32>(v17559)
  t1026 = extract<31:24>(v17559)
  t1027 = extract<23:16>(v17559)
  t1028 = extract<15:8>(v17559)
  t1029 = extract<63:56>(v17788)
  t1030 = extract<55:48>(v17788)
  t1031 = extract<47:40>(v17788)
  t1032 = extract<39:32>(v17788)
  t1033 = extract<31:24>(v17788)
  t1034 = extract<23:16>(v17788)
  t1035 = extract<15:8>(v17788)
  t1036 = extract<63:56>(v17804)
  t1037 = extract<55:48>(v17804)
  t1038 = extract<47:40>(v17804)
  t1039 = extract<39:32>(v17804)
  t1040 = extract<31:24>(v17804)
  t1041 = extract<23:16>(v17804)
  t1042 = extract<15:8>(v17804)
  t1043 = extract<63:56>(v17796)
  t1044 = extract<55:48>(v17796)
  t1045 = extract<47:40>(v17796)
  t1046 = extract<39:32>(v17796)
  t1047 = extract<31:24>(v17796)
  t1048 = extract<23:16>(v17796)
  t1049 = extract<15:8>(v17796)
  t1050 = extract<7:0>(v18071)
  t1051 = (0x2 * extract<7:0>(v18071))
  t1052 = (0x3 * extract<7:0>(v18071))
  t1053 = (0x4 * extract<7:0>(v18071))
  t1054 = (0x5 * extract<7:0>(v18071))
  t1055 = (0x6 * extract<7:0>(v18071))
  t1056 = (0x7 * extract<7:0>(v18071))
  t1057 = (0x8 * extract<7:0>(v18071))
  t1058 = (0x9 * extract<7:0>(v18071))
  t1059 = (0xa * extract<7:0>(v18071))
  t1060 = (0xb * extract<7:0>(v18071))
  t1061 = (0xc * extract<7:0>(v18071))
  t1062 = (0xd * extract<7:0>(v18071))
  t1063 = (0xe * extract<7:0>(v18071))
  t1064 = (0xf * extract<7:0>(v18071))
  t1065 = (0x10 * extract<7:0>(v18071))
  t1066 = (0x11 * extract<7:0>(v18071))
  t1067 = (0x12 * extract<7:0>(v18071))
  t1068 = (0x13 * extract<7:0>(v18071))
  t1069 = (0x14 * extract<7:0>(v18071))
  t1070 = (0x15 * extract<7:0>(v18071))
  t1071 = (0x16 * extract<7:0>(v18071))
  t1072 = (0x17 * extract<7:0>(v18071))
  t1073 = (0x18 * extract<7:0>(v18071))
  t1074 = (0x19 * extract<7:0>(v18071))
  t1075 = (0x1a * extract<7:0>(v18071))
  t1076 = (0x1b * extract<7:0>(v18071))
  t1077 = (0x1c * extract<7:0>(v18071))
  t1078 = (0x1d * extract<7:0>(v18071))
  t1079 = (0x1e * extract<7:0>(v18071))
  t1080 = (0x1f * extract<7:0>(v18071))
  t1081 = (0x20 * extract<7:0>(v18071))
  t1082 = (0x21 * extract<7:0>(v18071))
  t1083 = (0x22 * extract<7:0>(v18071))
  t1084 = (0x23 * extract<7:0>(v18071))
  t1085 = (0x24 * extract<7:0>(v18071))
  t1086 = (0x25 * extract<7:0>(v18071))
  t1087 = (0x26 * extract<7:0>(v18071))
  t1088 = (0x27 * extract<7:0>(v18071))
  t1089 = (0x28 * extract<7:0>(v18071))
  t1090 = (0x29 * extract<7:0>(v18071))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813fee56: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181479598: mov rbp, rsp
    rbp = v2770;

    // 0x1814795a2: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1814795b1: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1814795c2: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x181479606: mov rcx, r14
    rcx = v2853;

    // 0x181479620: mov rbx, r9
    rbx = v2851;

    // 0x181479650: xor r9, r8
    r9 = t1;

    // 0x181479653: shr r9, cl
    r9 = t2;

    // 0x181479667: imul rcx, r9
    rcx = t3;

    // 0x18147966b: add rcx, qword ptr [r12 + 0xf0]
    rcx = t4;

    // 0x18147967a: add rax, rdx
    rax = v2900;

    // 0x1814796a4: mov r9, rdi
    r9 = v2809;

    // 0x1814796b8: mov ecx, r8d
    rcx = t5;

    // 0x1814796bb: xor rcx, rsi
    rcx = t6;

    // 0x1814796db: and rcx, rdx
    rcx = t7;

    // 0x1814796ef: imul rdx, rcx
    rdx = t8;

    // 0x1814796f3: add rdx, qword ptr [r12 + 0x178]
    rdx = t9;

    // 0x181479702: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18147970d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181479719: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181479725: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181479761: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x181479766: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181479793: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1814797a2: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1814797b1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814797de: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181479829: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x181479875: mov rax, rdx
    rax = v3246;

    // 0x181479878: and rax, r8
    rax = t10;

    // 0x18147987f: mov rcx, rdx
    rcx = v3246;

    // 0x181479882: shr rcx, 0x29
    rcx = t11;

    // 0x18147988a: lea rax, [rdx + 0x19]
    rax = t12;

    // 0x18147988e: and rax, r8
    rax = t13;

    // 0x181479895: adc ecx, 0
    rcx = t14;

    // 0x181479898: shl rcx, 0x29
    rcx = t15;

    // 0x18147989c: sub rax, r14
    rax = t16;

    // 0x18147989f: add rax, rcx
    rax = t17;

    // 0x1814798c7: mov rdx, rax
    rdx = v3570;

    // 0x1814798ca: mov rcx, r8
    rcx = v3460;

    // 0x1814798d4: mov rdx, rax
    rdx = v3570;

    // 0x1814798fb: mov r10, rdi
    r10 = v3566;

    // 0x1814798fe: xor r10, rsi
    r10 = v3670;

    // 0x181479916: mov rax, r10
    rax = v3681;

    // 0x18147991f: or rdx, r8
    rdx = v3640;

    // 0x181479922: mov r8, r10
    r8 = v3681;

    // 0x181479938: mov rbx, rdi
    rbx = v3566;

    // 0x18147993b: xor rbx, r11
    rbx = v3738;

    // 0x181479942: mov rax, rbx
    rax = v3749;

    // 0x18147994b: xor r8, r10
    r8 = v3681;

    // 0x181479952: mov rsi, rbx
    rsi = v3749;

    // 0x18147999a: mov rbx, rdi
    rbx = v3566;

    // 0x1814799a4: mov r10, rdi
    r10 = v3566;

    // 0x1814799a7: xor r10, r8
    r10 = v3855;

    // 0x1814799ae: mov rax, r10
    rax = v3879;

    // 0x1814799bb: mov r11, r10
    r11 = v3879;

    // 0x1814799f9: mov r10, rbx
    r10 = v3857;

    // 0x1814799fc: xor r10, r8
    r10 = v3976;

    // 0x181479a03: mov rax, r10
    rax = v3987;

    // 0x181479a0c: mov r11, r10
    r11 = v3987;

    // 0x181479a18: xor r11, r10
    r11 = v3987;

    // 0x181479a52: add r9, rdx
    r9 = v3814;

    // 0x181479a55: mov r8, r9
    r8 = v4099;

    // 0x181479a62: mov r14, qword ptr [rbp - 0x38]
    r14 = v2809;

    // 0x181479a74: mov rbx, rax
    rbx = v4122;

    // 0x181479a89: mov r11, rcx
    r11 = v4143;

    // 0x181479a8c: mov r9, rcx
    r9 = v4143;

    // 0x181479a8f: xor r11, rax
    r11 = v4145;

    // 0x181479aa1: mov rdx, r11
    rdx = v4158;

    // 0x181479aac: mov rsi, r11
    rsi = v4158;

    // 0x181479ad2: mov rbx, r9
    rbx = v4149;

    // 0x181479ad5: mov r14, r9
    r14 = v4149;

    // 0x181479ad8: xor rbx, r11
    rbx = v4233;

    // 0x181479adf: mov rdx, rbx
    rdx = v4246;

    // 0x181479aeb: mov rax, rbx
    rax = v4246;

    // 0x181479b0a: mov r9, rsi
    r9 = v4261;

    // 0x181479b32: mov r11, r14
    r11 = v4237;

    // 0x181479b35: mov r15, r14
    r15 = v4237;

    // 0x181479b3f: xor r11, rsi
    r11 = v4344;

    // 0x181479b46: mov rdx, r11
    rdx = v4368;

    // 0x181479b52: mov rbx, r11
    rbx = v4368;

    // 0x181479b68: mov r14, r9
    r14 = v4316;

    // 0x181479b97: mov r11, r15
    r11 = v4348;

    // 0x181479b9a: xor r11, rsi
    r11 = v4464;

    // 0x181479ba1: mov rdx, r11
    rdx = v4475;

    // 0x181479ba9: mov rbx, r11
    rbx = v4475;

    // 0x181479be2: mov rax, rcx
    rax = v4556;

    // 0x181479be5: mov rsi, rcx
    rsi = v4556;

    // 0x181479bec: imul rax, r10
    rax = v4218;

    // 0x181479bf0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3246;

    // 0x181479bf7: add rcx, 0x20
    rcx = t18;

    // 0x181479c05: and rcx, r8
    rcx = t19;

    // 0x181479c0c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3495;

    // 0x181479c10: adc edx, 0
    rdx = t20;

    // 0x181479c13: shl rdx, 0x29
    rdx = t21;

    // 0x181479c22: sub rcx, rdi
    rcx = t22;

    // 0x181479c25: add rcx, rdx
    rcx = t23;

    // 0x181479c2d: add rcx, r10
    rcx = v4218;

    // 0x181479c3f: add r13, rcx
    r13 = v4684;

    // 0x181479c42: mov r10, r13
    r10 = v4696;

    // 0x181479c5a: mov rax, qword ptr [rbp - 0x28]
    rax = v4122;

    // 0x181479c6e: imul rsi, rbx
    rsi = v4738;

    // 0x181479c79: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3570;

    // 0x181479c8b: mov rdx, qword ptr [rbp - 8]
    rdx = v3620;

    // 0x181479c99: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4294;

    // 0x181479ca5: mov r8, rdx
    r8 = v4796;

    // 0x181479cb5: mov r14, rcx
    r14 = v4794;

    // 0x181479cb8: mov r11, rcx
    r11 = v4794;

    // 0x181479cbb: xor r14, rax
    r14 = v4813;

    // 0x181479cc2: mov rdx, r14
    rdx = v4826;

    // 0x181479ccf: add r15, r8
    r15 = v4805;

    // 0x181479cd2: mov rdi, r14
    rdi = v4826;

    // 0x181479cef: mov r12, r11
    r12 = v4817;

    // 0x181479cf2: xor r12, r9
    r12 = v4869;

    // 0x181479cf9: mov rdx, r12
    rdx = v4891;

    // 0x181479d02: xor rdi, r14
    rdi = v4826;

    // 0x181479d09: mov rax, r12
    rax = v4891;

    // 0x181479d4e: mov r9, r11
    r9 = v4817;

    // 0x181479d51: xor r9, rax
    r9 = v4991;

    // 0x181479d58: mov rdx, r9
    rdx = v5013;

    // 0x181479d61: mov r14, r9
    r14 = v5013;

    // 0x181479d6d: xor r14, r9
    r14 = v5013;

    // 0x181479d77: mov r12, rdi
    r12 = v4913;

    // 0x181479dac: mov r9, r11
    r9 = v4817;

    // 0x181479daf: xor r9, rax
    r9 = v5115;

    // 0x181479db6: mov rdx, r9
    rdx = v5126;

    // 0x181479dbf: mov r14, r9
    r14 = v5126;

    // 0x181479e16: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3155;

    // 0x181479e1d: mov rax, rsi
    rax = v5250;

    // 0x181479e20: shr rax, 0x29
    rax = t24;

    // 0x181479e24: mov r8, rax
    r8 = v5254;

    // 0x181479e2e: mov r9, rdx
    r9 = v5161;

    // 0x181479e31: mov rcx, rdx
    rcx = v5161;

    // 0x181479e48: mov rax, rsi
    rax = v5250;

    // 0x181479e4b: sub rax, r9
    rax = v5302;

    // 0x181479e55: and rax, rdi
    rax = t25;

    // 0x181479e5b: mov edi, r8d
    rdi = t26;

    // 0x181479e5e: adc edi, 0
    rdi = t27;

    // 0x181479e65: adc edi, -1
    rdi = t28;

    // 0x181479e68: sub edi, ecx
    rdi = t28;

    // 0x181479e6a: mov rcx, r9
    rcx = v5274;

    // 0x181479e71: mov rdx, rsi
    rdx = v5250;

    // 0x181479e74: shr rdx, 0x3f
    rdx = t29;

    // 0x181479e78: mov r11d, edx
    r11 = t30;

    // 0x181479e7b: mov r14, rdx
    r14 = v5386;

    // 0x181479e82: xor r11d, ecx
    r11 = t30;

    // 0x181479e85: mov r12d, edi
    r12 = t28;

    // 0x181479e88: shl rdi, 0x29
    rdi = t31;

    // 0x181479e8c: or rdi, rax
    rdi = t32;

    // 0x181479e8f: shr r12d, 0x16
    r12 = t33;

    // 0x181479e93: and r12d, 1
    r12 = t34;

    // 0x181479ea1: mov r8, rdi
    r8 = v5425;

    // 0x181479ea4: xor r8, rsi
    r8 = t35;

    // 0x181479ea7: imul r8, rsi
    r8 = t36;

    // 0x181479eab: mov rdx, r8
    rdx = v5459;

    // 0x181479eb4: shr rdx, cl
    rdx = t37;

    // 0x181479eb7: mov eax, r14d
    rax = t38;

    // 0x181479eba: xor al, r12b
    rax = t39;

    // 0x181479ebd: mov r13, r8
    r13 = v5459;

    // 0x181479ec0: shr r13, 0x20
    r13 = t40;

    // 0x181479ec4: mov ecx, edx
    rcx = t41;

    // 0x181479ec6: shr r13, cl
    r13 = t42;

    // 0x181479ec9: and al, r11b
    rax = t43;

    // 0x181479ecc: xor al, r12b
    rax = t44;

    // 0x181479ecf: xor r13, r8
    r13 = t45;

    // 0x181479edc: mov r12, rdi
    r12 = v5425;

    // 0x181479edf: xor r12, r8
    r12 = t46;

    // 0x181479ee2: imul r12, r8
    r12 = t47;

    // 0x181479ee6: mov rdx, r12
    rdx = v5537;

    // 0x181479eec: shr rdx, cl
    rdx = t48;

    // 0x181479eef: imul r13, rsi
    r13 = t49;

    // 0x181479ef3: mov rsi, r12
    rsi = v5537;

    // 0x181479ef6: shr rsi, 0x20
    rsi = t50;

    // 0x181479efa: mov ecx, edx
    rcx = t51;

    // 0x181479efc: shr rsi, cl
    rsi = t52;

    // 0x181479eff: xor rsi, r12
    rsi = t53;

    // 0x181479f02: imul rsi, r8
    rsi = t54;

    // 0x181479f06: xor rsi, r13
    rsi = t55;

    // 0x181479f13: mov r14, rdi
    r14 = v5425;

    // 0x181479f16: xor r14, r10
    r14 = t56;

    // 0x181479f19: imul r14, r10
    r14 = t57;

    // 0x181479f1d: mov rdx, r14
    rdx = v5604;

    // 0x181479f23: shr rdx, cl
    rdx = t58;

    // 0x181479f30: xor r8, rsi
    r8 = t59;

    // 0x181479f33: mov r12, r14
    r12 = v5604;

    // 0x181479f36: shr r12, 0x20
    r12 = t60;

    // 0x181479f3a: mov ecx, edx
    rcx = t61;

    // 0x181479f3c: shr r12, cl
    r12 = t62;

    // 0x181479f3f: xor r12, r14
    r12 = t63;

    // 0x181479f42: imul r12, r10
    r12 = t64;

    // 0x181479f46: xor r12, r13
    r12 = t65;

    // 0x181479f53: xor rsi, r12
    rsi = t66;

    // 0x181479f60: xor rdi, r10
    rdi = t67;

    // 0x181479f63: imul rdi, r10
    rdi = t68;

    // 0x181479f67: mov rdx, rdi
    rdx = v5683;

    // 0x181479f6d: shr rdx, cl
    rdx = t69;

    // 0x181479f70: or rsi, r8
    rsi = t70;

    // 0x181479f73: mov r8, rdi
    r8 = v5683;

    // 0x181479f76: shr r8, 0x20
    r8 = t71;

    // 0x181479f7a: mov ecx, edx
    rcx = t72;

    // 0x181479f7c: shr r8, cl
    r8 = t73;

    // 0x181479f7f: xor r8, rdi
    r8 = t74;

    // 0x181479f82: imul r8, r10
    r8 = t75;

    // 0x181479f86: xor r8, r13
    r8 = t76;

    // 0x181479f93: xor rcx, r8
    rcx = t77;

    // 0x181479f96: or rcx, rsi
    rcx = t78;

    // 0x181479f99: not al
    rax = t79;

    // 0x181479f9b: setne cl
    rcx = t80;

    // 0x181479f9e: and cl, al
    rcx = t81;

    // 0x181479fa0: mov rax, qword ptr [rbp - 8]
    rax = v5386;

    // 0x181479fa4: xor al, cl
    rax = t82;

    // 0x181479fa6: and al, r11b
    rax = t83;

    // 0x181479fa9: xor al, cl
    rax = t84;

    // 0x181479fab: movzx eax, al
    rax = t85;

    // 0x181479fb5: shl eax, 4
    rax = t86;

    // 0x181479fb8: add rax, qword ptr [rbp - 0xe0]
    rax = t87;

    // 0x181479fc9: and rax, rcx
    rax = t88;

    // 0x181479fd0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3495;

    // 0x181479fd4: adc edx, 0
    rdx = t89;

    // 0x181479fd7: lea rcx, [r15 + rbp]
    rcx = v2782;

    // 0x181479fe2: sub rax, rcx
    rax = t90;

    // 0x181479fe5: shl rdx, 0x29
    rdx = t91;

    // 0x181479fe9: add rax, rdx
    rax = t92;

    // 0x181479fec: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4746;

    // 0x181479ff6: add rbx, r15
    rbx = v5246;

    // 0x181479ffe: add rbx, rax
    rbx = v5902;

    // 0x18147a001: mov rax, qword ptr [rbp - 0xa0]
    rax = v4708;

    // 0x18147a014: add rax, rbx
    rax = v5924;

    // 0x18147a017: mov rcx, rax
    rcx = v5936;

    // 0x18147a036: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v3181;

    // 0x18147a058: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5274;

    // 0x18147a05f: mov rax, rdx
    rax = v5990;

    // 0x18147a06c: mov rax, r12
    rax = v5948;

    // 0x18147a075: mov rcx, rdx
    rcx = v5990;

    // 0x18147a078: sub rcx, r12
    rcx = v6029;

    // 0x18147a07b: mov r15, rdx
    r15 = v5990;

    // 0x18147a089: mov rdx, r12
    rdx = v5948;

    // 0x18147a0a9: or r15, rcx
    r15 = v6068;

    // 0x18147a0b6: mov rsi, r15
    rsi = v6122;

    // 0x18147a0b9: xor rsi, r10
    rsi = v6129;

    // 0x18147a0c0: mov rdx, rsi
    rdx = v6140;

    // 0x18147a0cb: mov rax, rsi
    rax = v6140;

    // 0x18147a0e1: mov r9, r15
    r9 = v6122;

    // 0x18147a0e4: xor r9, rdi
    r9 = v6175;

    // 0x18147a0eb: mov rdx, r9
    rdx = v6186;

    // 0x18147a0fa: mov rsi, rax
    rsi = v6208;

    // 0x18147a0fd: mov rax, r9
    rax = v6186;

    // 0x18147a113: mov r9, rsi
    r9 = v6212;

    // 0x18147a142: mov rsi, r15
    rsi = v6122;

    // 0x18147a14c: xor rsi, rax
    rsi = v6288;

    // 0x18147a153: mov rdx, rsi
    rdx = v6310;

    // 0x18147a15b: mov rdi, rsi
    rdi = v6310;

    // 0x18147a171: mov r10, r9
    r10 = v6250;

    // 0x18147a1a4: mov rsi, r15
    rsi = v6122;

    // 0x18147a1a7: xor rsi, rax
    rsi = v6412;

    // 0x18147a1ae: mov rdx, rsi
    rdx = v6423;

    // 0x18147a1b6: mov rdi, rsi
    rdi = v6423;

    // 0x18147a1fa: mov rdx, rax
    rdx = v6514;

    // 0x18147a209: imul rcx, rdx
    rcx = v6543;

    // 0x18147a20d: mov r9, rdx
    r9 = v6534;

    // 0x18147a217: mov rax, rdi
    rax = v6551;

    // 0x18147a226: mov rsi, r14
    rsi = v5959;

    // 0x18147a22c: mov r14, qword ptr [rbp - 0x58]
    r14 = v2851;

    // 0x18147a234: add r13, r8
    r13 = v6589;

    // 0x18147a248: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2809;

    // 0x18147a260: imul rdx, r9
    rdx = v6643;

    // 0x18147a274: add r10, rcx
    r10 = v6673;

    // 0x18147a29c: imul rdx, r9
    rdx = v6723;

    // 0x18147a2b7: add r10, rcx
    r10 = v6764;

    // 0x18147a2db: mov rdx, r11
    rdx = v6541;

    // 0x18147a2e4: imul rdx, r9
    rdx = v6816;

    // 0x18147a2f5: add r8, rcx
    r8 = v6852;

    // 0x18147a30c: mov rax, qword ptr [rbp - 0x28]
    rax = v4122;

    // 0x18147a327: mov rax, qword ptr [rbp - 0x98]
    rax = v5086;

    // 0x18147a332: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x18147a34b: mov r11, r12
    r11 = v5948;

    // 0x18147a34e: mov rdi, r12
    rdi = v5948;

    // 0x18147a355: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3155;

    // 0x18147a35c: mov rcx, rdx
    rcx = v6975;

    // 0x18147a35f: neg rcx
    rcx = t93;

    // 0x18147a36c: and rcx, r8
    rcx = t94;

    // 0x18147a36f: mov rax, r12
    rax = v5948;

    // 0x18147a379: sub rax, rdx
    rax = t95;

    // 0x18147a380: adc edi, -1
    rdi = t96;

    // 0x18147a383: sub edi, dword ptr [rbp - 0x138]
    rdi = t97;

    // 0x18147a389: and rax, r8
    rax = t98;

    // 0x18147a38f: adc edi, 0
    rdi = t99;

    // 0x18147a392: mov r12d, edi
    r12 = t99;

    // 0x18147a395: shl rdi, 0x29
    rdi = t100;

    // 0x18147a399: or rdi, rax
    rdi = t101;

    // 0x18147a39c: shr r12d, 0x16
    r12 = t102;

    // 0x18147a3a0: and r12d, 1
    r12 = t103;

    // 0x18147a3a8: mov rdx, qword ptr [rbp - 8]
    rdx = v5386;

    // 0x18147a3ac: xor dl, r11b
    rdx = v7106;

    // 0x18147a3b6: xor al, r12b
    rax = t104;

    // 0x18147a3c3: mov r9, rdi
    r9 = v7076;

    // 0x18147a3c6: xor r9, r14
    r9 = t105;

    // 0x18147a3c9: imul r9, r14
    r9 = t106;

    // 0x18147a3cd: mov r10, r9
    r10 = v7146;

    // 0x18147a3d5: shr r10, cl
    r10 = t107;

    // 0x18147a3d8: and al, dl
    rax = t108;

    // 0x18147a3da: mov r13, r9
    r13 = v7146;

    // 0x18147a3dd: shr r13, 0x20
    r13 = t109;

    // 0x18147a3e1: mov ecx, r10d
    rcx = t110;

    // 0x18147a3e4: shr r13, cl
    r13 = t111;

    // 0x18147a3f1: mov rdx, rdi
    rdx = v7076;

    // 0x18147a3f4: xor rdx, rsi
    rdx = t112;

    // 0x18147a3f7: imul rdx, rsi
    rdx = t113;

    // 0x18147a3fb: mov r10, rdx
    r10 = v7200;

    // 0x18147a400: shr r10, cl
    r10 = t114;

    // 0x18147a403: xor al, r12b
    rax = t115;

    // 0x18147a406: xor r13, r9
    r13 = t116;

    // 0x18147a409: mov r12, rdx
    r12 = v7200;

    // 0x18147a40c: shr r12, 0x20
    r12 = t117;

    // 0x18147a410: mov ecx, r10d
    rcx = t118;

    // 0x18147a413: shr r12, cl
    r12 = t119;

    // 0x18147a416: imul r13, r14
    r13 = t120;

    // 0x18147a41a: xor r12, rdx
    r12 = t121;

    // 0x18147a41d: imul r12, rsi
    r12 = t122;

    // 0x18147a42b: mov r8, rdi
    r8 = v7076;

    // 0x18147a42e: xor r8, rdx
    r8 = t123;

    // 0x18147a431: imul r8, rdx
    r8 = t124;

    // 0x18147a435: mov rsi, r8
    rsi = v7274;

    // 0x18147a43a: shr rsi, cl
    rsi = t125;

    // 0x18147a43d: xor r12, r13
    r12 = t126;

    // 0x18147a440: mov r10, r8
    r10 = v7274;

    // 0x18147a443: shr r10, 0x20
    r10 = t127;

    // 0x18147a447: mov ecx, esi
    rcx = t128;

    // 0x18147a449: shr r10, cl
    r10 = t129;

    // 0x18147a456: xor rsi, r12
    rsi = t130;

    // 0x18147a459: xor r10, r8
    r10 = t131;

    // 0x18147a45c: imul r10, rdx
    r10 = t132;

    // 0x18147a460: xor r10, r13
    r10 = t133;

    // 0x18147a46d: xor rdi, rdx
    rdi = t134;

    // 0x18147a470: imul rdi, rdx
    rdi = t135;

    // 0x18147a474: mov r9, rdi
    r9 = v7351;

    // 0x18147a479: shr r9, cl
    r9 = t136;

    // 0x18147a486: xor r8, r10
    r8 = t137;

    // 0x18147a489: mov r10, rdi
    r10 = v7351;

    // 0x18147a48c: shr r10, 0x20
    r10 = t138;

    // 0x18147a490: mov ecx, r9d
    rcx = t139;

    // 0x18147a493: shr r10, cl
    r10 = t140;

    // 0x18147a496: or r8, rsi
    r8 = t141;

    // 0x18147a499: xor r10, rdi
    r10 = t142;

    // 0x18147a49c: imul r10, rdx
    r10 = t143;

    // 0x18147a4a0: xor r10, r13
    r10 = t144;

    // 0x18147a4ad: xor rcx, r10
    rcx = t145;

    // 0x18147a4b0: or rcx, r8
    rcx = t146;

    // 0x18147a4b3: not al
    rax = t147;

    // 0x18147a4b5: setne cl
    rcx = t148;

    // 0x18147a4b8: and cl, al
    rcx = t149;

    // 0x18147a4ba: xor r11b, cl
    r11 = t150;

    // 0x18147a4bd: and r11b, byte ptr [rbp - 8]
    r11 = t151;

    // 0x18147a4c1: mov r9, qword ptr [rbp - 0x88]
    r9 = v6934;

    // 0x18147a4d8: mov rdx, rax
    rdx = v7472;

    // 0x18147a4db: xor r11b, cl
    r11 = t152;

    // 0x18147a4e5: mov ecx, r11d
    rcx = t153;

    // 0x18147a4e8: xor cl, 1
    rcx = t154;

    // 0x18147a4f4: or al, cl
    rax = t155;

    // 0x18147a4f6: movzx ecx, al
    rcx = t156;

    // 0x18147a4ff: mov rax, qword ptr [rbp - 0x100]
    rax = v6904;

    // 0x18147a50a: add rdx, rax
    rdx = v7480;

    // 0x18147a51b: mov r8, qword ptr [rbp - 0x38]
    r8 = v2809;

    // 0x18147a522: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4122;

    // 0x18147a526: mov rdx, rdi
    rdx = v7577;

    // 0x18147a539: mov r11, r9
    r11 = v7460;

    // 0x18147a550: add rdx, rsi
    rdx = v7611;

    // 0x18147a567: mov rdx, rdi
    rdx = v7577;

    // 0x18147a58e: add rdx, rsi
    rdx = v7681;

    // 0x18147a5a5: mov rdx, rdi
    rdx = v7577;

    // 0x18147a5cc: add r12, rsi
    r12 = v7751;

    // 0x18147a5fd: mov rdx, rdi
    rdx = v7577;

    // 0x18147a624: add rdx, rsi
    rdx = v7840;

    // 0x18147a627: mov r15, rdx
    r15 = v7852;

    // 0x18147a637: mov r13, r8
    r13 = v7568;

    // 0x18147a63a: mov rdx, rdi
    rdx = v7577;

    // 0x18147a65b: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3447;

    // 0x18147a662: mov rdi, rbx
    rdi = v7899;

    // 0x18147a665: xor rdi, r9
    rdi = v7897;

    // 0x18147a66c: mov rdx, rdi
    rdx = v7910;

    // 0x18147a68d: mov rsi, rdi
    rsi = v7910;

    // 0x18147a69c: add r11, rax
    r11 = v7966;

    // 0x18147a6ac: mov rdi, rbx
    rdi = v7899;

    // 0x18147a6af: xor rdi, rax
    rdi = v7989;

    // 0x18147a6b6: mov rdx, rdi
    rdx = v8000;

    // 0x18147a6c3: mov r10, rdi
    r10 = v8000;

    // 0x18147a6d9: mov r9, rbx
    r9 = v7899;

    // 0x18147a6dc: xor r9, r8
    r9 = v8037;

    // 0x18147a6e3: mov rdx, r9
    rdx = v8048;

    // 0x18147a6f3: mov rax, r9
    rax = v8048;

    // 0x18147a706: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2851;

    // 0x18147a70a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7547;

    // 0x18147a716: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7623;

    // 0x18147a728: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7693;

    // 0x18147a770: mov r11, rcx
    r11 = v8103;

    // 0x18147a7b2: mov rdi, rbx
    rdi = v7899;

    // 0x18147a7b5: xor rdi, rax
    rdi = v8290;

    // 0x18147a7bc: mov rdx, rdi
    rdx = v8301;

    // 0x18147a7c5: mov r8, rdi
    r8 = v8301;

    // 0x18147a800: xor rbx, rax
    rbx = v8380;

    // 0x18147a807: mov rdx, rbx
    rdx = v8389;

    // 0x18147a810: mov r8, rbx
    r8 = v8389;

    // 0x18147a826: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6603;

    // 0x18147a85b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6685;

    // 0x18147a876: mov rcx, qword ptr [rbp - 0x210]
    rcx = v6776;

    // 0x18147a89c: mov r8, qword ptr [rbp - 0x128]
    r8 = v6122;

    // 0x18147a8a3: xor r8, rax
    r8 = v8517;

    // 0x18147a8aa: mov rdx, r8
    rdx = v8528;

    // 0x18147a8bd: mov rdi, qword ptr [rbp - 0x208]
    rdi = v6864;

    // 0x18147a8c9: mov rdi, r8
    rdi = v8528;

    // 0x18147a8e0: mov r8, rdi
    r8 = v8578;

    // 0x18147a8fe: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4237;

    // 0x18147a905: xor rdi, rax
    rdi = v8620;

    // 0x18147a90c: mov rdx, rdi
    rdx = v8631;

    // 0x18147a915: mov rsi, r8
    rsi = v8585;

    // 0x18147a918: sub rsi, r13
    rsi = v8646;

    // 0x18147a91b: mov r8, rdi
    r8 = v8631;

    // 0x18147a945: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4817;

    // 0x18147a94c: xor rcx, r10
    rcx = v8695;

    // 0x18147a953: mov rax, rcx
    rax = v8706;

    // 0x18147a956: mov r15, rcx
    r15 = v8706;

    // 0x18147a961: mov rdi, r8
    rdi = v8691;

    // 0x18147a972: imul r9, qword ptr [rbp - 0x70]
    r9 = v8676;

    // 0x18147a977: lea r8, [r9 + r13]
    r8 = v8745;

    // 0x18147a97e: mov r12, r15
    r12 = v8712;

    // 0x18147a997: imul rsi, qword ptr [rbp - 0x80]
    rsi = v8779;

    // 0x18147a9d2: mov r14, qword ptr [rbp - 0x30]
    r14 = v5228;

    // 0x18147a9d9: mov r10, r12
    r10 = v8820;

    // 0x18147a9e2: sub r10, rdi
    r10 = v8883;

    // 0x18147aa00: mov r12, qword ptr [rbp - 0x140]
    r12 = v3566;

    // 0x18147aa07: xor r12, rdx
    r12 = v8913;

    // 0x18147aa0e: mov rax, r12
    rax = v8924;

    // 0x18147aa16: sub r10, r15
    r10 = v8891;

    // 0x18147aa19: mov r11, r12
    r11 = v8924;

    // 0x18147aa32: xor r11, r12
    r11 = v8924;

    // 0x18147aa47: mov rcx, r11
    rcx = v8986;

    // 0x18147aa4d: movzx r12d, byte ptr [rbp - 0x200]
    r12 = t157;

    // 0x18147aa55: mov r8d, r12d
    r8 = t157;

    // 0x18147aa5f: mov r10, r8
    r10 = v9019;

    // 0x18147aa69: sub rcx, rdi
    rcx = v9043;

    // 0x18147aa6c: sub rcx, r15
    rcx = v9051;

    // 0x18147aa6f: sub rcx, rax
    rcx = v9059;

    // 0x18147aa7f: add r13, qword ptr [rbp - 0x1d0]
    r13 = v3142;

    // 0x18147aa8c: add r13, rdi
    r13 = v9101;

    // 0x18147aa8f: add r13, r15
    r13 = v9109;

    // 0x18147aa92: add r13, rax
    r13 = v9117;

    // 0x18147aa95: mov rax, qword ptr [rbp - 0x60]
    rax = v4077;

    // 0x18147aa99: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2851;

    // 0x18147aaa3: mov rdx, rax
    rdx = v9137;

    // 0x18147aab3: add r13, r8
    r13 = v9152;

    // 0x18147aabd: mov rax, qword ptr [rbp - 0x150]
    rax = v5274;

    // 0x18147aadc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6041;

    // 0x18147aaea: or rcx, rax
    rcx = v9191;

    // 0x18147ab10: add rsi, qword ptr [rbp - 0xd0]
    rsi = t158;

    // 0x18147ab17: mov rdi, rdx
    rdi = v9148;

    // 0x18147ab1a: mov r8, rdx
    r8 = v9148;

    // 0x18147ab1d: or rdi, qword ptr [rbp - 0x18]
    rdi = v8847;

    // 0x18147ab28: mov rcx, qword ptr [rbp - 8]
    rcx = v8598;

    // 0x18147ab2c: or rcx, qword ptr [rbp - 0x80]
    rcx = v4556;

    // 0x18147ab30: or rcx, rdi
    rcx = v9285;

    // 0x18147ab37: or rcx, r14
    rcx = v9292;

    // 0x18147ab3e: or rcx, r10
    rcx = v9317;

    // 0x18147ab45: imul rsi, rcx
    rsi = v9253;

    // 0x18147ab49: add rsi, rax
    rsi = t159;

    // 0x18147ab53: mov r15, qword ptr [rbp - 0x38]
    r15 = v2809;

    // 0x18147ab75: mov cl, byte ptr [rbp - 0xf0]
    rcx = t160;

    // 0x18147ab7b: or cl, dl
    rcx = t161;

    // 0x18147ab7d: movzx r9d, cl
    r9 = t162;

    // 0x18147ab81: and r9d, eax
    r9 = t163;

    // 0x18147ab8e: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v8476;

    // 0x18147ab95: mov rax, rsi
    rax = v9432;

    // 0x18147aba2: mov rdi, rdx
    rdi = v9437;

    // 0x18147abb3: add rdi, rax
    rdi = v9456;

    // 0x18147abce: mov rax, rsi
    rax = v9432;

    // 0x18147abd4: mov r14, rax
    r14 = v9478;

    // 0x18147abd7: mov r11, rdx
    r11 = v9479;

    // 0x18147abda: add r11, r10
    r11 = v9470;

    // 0x18147abdd: mov rax, qword ptr [rbp - 0x158]
    rax = v3168;

    // 0x18147abe4: mov rsi, qword ptr [rbp - 0x258]
    rsi = v3287;

    // 0x18147abeb: sub rax, rsi
    rax = t164;

    // 0x18147abee: or r9d, r8d
    r9 = t163;

    // 0x18147abf8: mov r13, r8
    r13 = v9263;

    // 0x18147abff: imul rax, r9
    rax = t165;

    // 0x18147ac03: add rax, rsi
    rax = t166;

    // 0x18147ac0d: add r14, qword ptr [rbp - 0xb8]
    r14 = v3207;

    // 0x18147ac3a: mov r8, rbx
    r8 = v9135;

    // 0x18147ac5e: mov r9, r15
    r9 = v9365;

    // 0x18147aca4: or rbx, rcx
    rbx = v9728;

    // 0x18147acaa: or rbx, r12
    rbx = v9753;

    // 0x18147acad: mov rax, rbx
    rax = v9760;

    // 0x18147acb7: add r11, rdx
    r11 = v9770;

    // 0x18147acba: add rax, qword ptr [rbp - 0xf0]
    rax = v9436;

    // 0x18147acd5: mov rdx, qword ptr [rbp - 0x260]
    rdx = v3233;

    // 0x18147acdc: sub rdx, rcx
    rdx = v9817;

    // 0x18147ace4: mov r8, qword ptr [rbp - 0x160]
    r8 = v3220;

    // 0x18147aceb: sbb r8, r10
    r8 = v9829;

    // 0x18147acf5: mov rax, qword ptr [rbp - 0x40]
    rax = v8107;

    // 0x18147acfe: mov rax, rbx
    rax = v9760;

    // 0x18147ad04: mov rdi, rax
    rdi = v9864;

    // 0x18147ad07: mov rax, qword ptr [rbp - 0x90]
    rax = v8124;

    // 0x18147ad13: mov rax, r8
    rax = v9831;

    // 0x18147ad1a: add rax, rdx
    rax = v9865;

    // 0x18147ad1d: add rdi, rcx
    rdi = v9815;

    // 0x18147ad2e: mov rax, qword ptr [rbp - 0x98]
    rax = v8141;

    // 0x18147ad3a: mov rax, qword ptr [rbp - 0x18]
    rax = v8847;

    // 0x18147ad41: mov r8, r9
    r8 = v9644;

    // 0x18147ad4d: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x18147ad51: mov r9, qword ptr [rbp - 0x228]
    r9 = v7929;

    // 0x18147ad5b: mov rdx, r9
    rdx = v9997;

    // 0x18147ad5e: mov r14, r9
    r14 = v9997;

    // 0x18147ad64: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3246;

    // 0x18147ad6b: sub rdx, r9
    rdx = t167;

    // 0x18147ad78: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5948;

    // 0x18147ad7f: sub rcx, r9
    rcx = t168;

    // 0x18147ad82: sub rcx, rax
    rcx = v10041;

    // 0x18147ad85: add rax, r9
    rax = v10016;

    // 0x18147ad8c: add rcx, rax
    rcx = v10057;

    // 0x18147ad9c: mov rdi, r8
    rdi = v9974;

    // 0x18147adb3: mov rax, qword ptr [rbp - 0x168]
    rax = v3248;

    // 0x18147adba: sub rax, r14
    rax = t169;

    // 0x18147adbd: imul rax, qword ptr [rbp - 0xb0]
    rax = t170;

    // 0x18147adc5: add rax, r14
    rax = t171;

    // 0x18147add9: mov rdx, qword ptr [rbp - 0x268]
    rdx = v3274;

    // 0x18147ade0: sub rdx, r10
    rdx = v10153;

    // 0x18147ade8: mov r13, qword ptr [rbp - 0x170]
    r13 = v3261;

    // 0x18147adef: sbb r13, r14
    r13 = v10165;

    // 0x18147adf2: mov rax, qword ptr [rbp - 0x100]
    rax = v7782;

    // 0x18147adf9: mov r8, qword ptr [rbp - 0x218]
    r8 = v8156;

    // 0x18147ae0b: mov rax, rbx
    rax = v9760;

    // 0x18147ae11: mov r8, rax
    r8 = v10203;

    // 0x18147ae14: mov rax, qword ptr [rbp - 0x220]
    rax = v8171;

    // 0x18147ae26: mov rax, r13
    rax = v10167;

    // 0x18147ae2d: add rax, rdx
    rax = v10204;

    // 0x18147ae30: add r8, r10
    r8 = v10151;

    // 0x18147ae3d: mov rax, qword ptr [rbp - 0x88]
    rax = v8210;

    // 0x18147ae55: add rsi, rdx
    rsi = t172;

    // 0x18147ae58: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3447;

    // 0x18147ae5f: add rax, rdx
    rax = v10273;

    // 0x18147ae6c: mov r15, r12
    r15 = v9993;

    // 0x18147ae73: add rsi, rdx
    rsi = t173;

    // 0x18147ae76: mov r10, qword ptr [rbp - 8]
    r10 = v8598;

    // 0x18147ae7e: sub rdx, r10
    rdx = v10297;

    // 0x18147ae84: imul rax, qword ptr [rbp - 0x230]
    rax = v10323;

    // 0x18147ae9a: sub rsi, r10
    rsi = v10301;

    // 0x18147ae9d: add r10, rdx
    r10 = v10337;

    // 0x18147aea0: sub rsi, rax
    rsi = t174;

    // 0x18147aeb3: mov r9, qword ptr [rbp - 0x108]
    r9 = v9265;

    // 0x18147aeba: or r9, qword ptr [rbp - 0x30]
    r9 = v8866;

    // 0x18147aec2: add rdx, rsi
    rdx = v10392;

    // 0x18147aedf: mov r13, qword ptr [rbp - 0x278]
    r13 = v2792;

    // 0x18147aee6: xor r12, r13
    r12 = t175;

    // 0x18147aef3: imul r10, r12
    r10 = t176;

    // 0x18147af01: imul r14, r12
    r14 = t177;

    // 0x18147af05: add r14, r13
    r14 = t178;

    // 0x18147af08: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9324;

    // 0x18147af0c: imul r14, rdi
    r14 = v10444;

    // 0x18147af10: add r14, r10
    r14 = t179;

    // 0x18147af13: mov rax, qword ptr [rbp - 0x270]
    rax = v3300;

    // 0x18147af1a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3155;

    // 0x18147af21: sub rax, rsi
    rax = t180;

    // 0x18147af24: imul rax, qword ptr [rbp - 0xb0]
    rax = t181;

    // 0x18147af2c: add rax, rsi
    rax = t182;

    // 0x18147af39: imul rsi, qword ptr [rbp - 0x298]
    rsi = t183;

    // 0x18147af41: mov r13, qword ptr [rbp - 0x290]
    r13 = v2986;

    // 0x18147af48: imul r13, rdi
    r13 = v10496;

    // 0x18147af4c: add r13, rsi
    r13 = t184;

    // 0x18147af7b: imul r12, rdi
    r12 = v10518;

    // 0x18147af82: mov r10, qword ptr [rbp - 0x240]
    r10 = v6383;

    // 0x18147af89: or r10, qword ptr [rbp - 0x248]
    r10 = v6261;

    // 0x18147af90: mov r12, qword ptr [rbp - 0x280]
    r12 = v3313;

    // 0x18147af97: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v5948;

    // 0x18147af9e: sub r12, rbx
    r12 = v10557;

    // 0x18147afa1: or r9, qword ptr [rbp - 0x80]
    r9 = v4556;

    // 0x18147afa8: or r10, qword ptr [rbp - 0x238]
    r10 = v6485;

    // 0x18147afaf: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2673;

    // 0x18147afb6: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9160;

    // 0x18147afc0: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9346;

    // 0x18147afcb: mov rdi, qword ptr [rbp - 0x158]
    rdi = v9542;

    // 0x18147afda: mov rdi, qword ptr [rbp - 0x148]
    rdi = v9786;

    // 0x18147afe5: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9925;

    // 0x18147aff0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9906;

    // 0x18147affc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10130;

    // 0x18147b00a: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10243;

    // 0x18147b049: mov rdi, qword ptr [rbp - 8]
    rdi = v8598;

    // 0x18147b04f: or rax, r9
    rax = v10569;

    // 0x18147b052: mov r14, r9
    r14 = v10569;

    // 0x18147b055: or rax, qword ptr [rbp - 0x28]
    rax = v10797;

    // 0x18147b059: imul rax, r12
    rax = v10561;

    // 0x18147b05d: add rax, rbx
    rax = v10813;

    // 0x18147b071: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8493;

    // 0x18147b078: mov rax, r8
    rax = v10838;

    // 0x18147b07e: mov r11, rax
    r11 = v10842;

    // 0x18147b081: mov rcx, rdx
    rcx = v10843;

    // 0x18147b092: add rcx, rax
    rcx = v10853;

    // 0x18147b0ad: mov rax, r8
    rax = v10838;

    // 0x18147b0b3: mov r9, rax
    r9 = v10875;

    // 0x18147b0b6: mov rbx, rdx
    rbx = v10876;

    // 0x18147b0b9: add rbx, rsi
    rbx = v10867;

    // 0x18147b0bc: add r9, qword ptr [rbp - 0x2a0]
    r9 = v3339;

    // 0x18147b0ca: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9760;

    // 0x18147b0d1: mov rax, rsi
    rax = v10908;

    // 0x18147b0db: add rbx, rdx
    rbx = v10913;

    // 0x18147b0de: add rax, r11
    rax = v10847;

    // 0x18147b0fc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9223;

    // 0x18147b127: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3352;

    // 0x18147b12e: add rsi, rcx
    rsi = t185;

    // 0x18147b131: add rdx, rcx
    rdx = v10977;

    // 0x18147b134: mov rcx, rsi
    rcx = v10989;

    // 0x18147b13b: add rax, rcx
    rax = v10971;

    // 0x18147b13e: sub rdx, rcx
    rdx = v10997;

    // 0x18147b141: sub rsi, rcx
    rsi = v10989;

    // 0x18147b144: imul rdx, qword ptr [rbp - 0x70]
    rdx = v11019;

    // 0x18147b14c: sub rsi, rdx
    rsi = t186;

    // 0x18147b14f: imul rsi, r14
    rsi = v11047;

    // 0x18147b153: add rsi, rax
    rsi = v11055;

    // 0x18147b167: mov r9, qword ptr [rbp - 0x2b8]
    r9 = v3378;

    // 0x18147b16e: mov rax, r9
    rax = v11080;

    // 0x18147b182: mov rax, r9
    rax = v11080;

    // 0x18147b189: add rdx, rax
    rdx = v11104;

    // 0x18147b18c: mov r12, qword ptr [rbp - 0x2c0]
    r12 = v3365;

    // 0x18147b197: add rsi, rdx
    rsi = v11108;

    // 0x18147b19a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9588;

    // 0x18147b1a1: mov r11, rdi
    r11 = v11130;

    // 0x18147b1b2: mov rcx, r11
    rcx = v11134;

    // 0x18147b1c3: mov rax, r11
    rax = v11134;

    // 0x18147b1c9: mov rbx, rax
    rbx = v11150;

    // 0x18147b1cc: add rdx, rcx
    rdx = v11142;

    // 0x18147b1d3: mov r8, rdi
    r8 = v11165;

    // 0x18147b1da: add r8, rdx
    r8 = v11157;

    // 0x18147b1dd: add rbx, qword ptr [rbp - 0x50]
    rbx = v11084;

    // 0x18147b1fc: mov rax, r9
    rax = v11080;

    // 0x18147b1ff: mov r13, r9
    r13 = v11080;

    // 0x18147b205: mov r9, rax
    r9 = v11211;

    // 0x18147b208: add rdx, rcx
    rdx = v11201;

    // 0x18147b20f: add rsi, rdx
    rsi = v11218;

    // 0x18147b220: mov rax, r11
    rax = v11134;

    // 0x18147b226: mov r11, rax
    r11 = v11246;

    // 0x18147b229: add rdx, r10
    rdx = v11238;

    // 0x18147b230: add rdi, rdx
    rdi = v11253;

    // 0x18147b233: add r9, rax
    r9 = v11246;

    // 0x18147b239: mov rax, qword ptr [rbp - 0xc0]
    rax = v9703;

    // 0x18147b248: add rbx, r9
    rbx = v11295;

    // 0x18147b252: mov rax, r13
    rax = v11209;

    // 0x18147b262: add rdx, r14
    rdx = v11315;

    // 0x18147b269: add r12, rdx
    r12 = v11328;

    // 0x18147b26c: add rax, r11
    rax = v11251;

    // 0x18147b272: sub rax, r9
    rax = v11348;

    // 0x18147b275: sbb r12, rsi
    r12 = v11356;

    // 0x18147b278: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9728;

    // 0x18147b286: add rdx, r12
    rdx = v11382;

    // 0x18147b289: add rax, rbx
    rax = v11299;

    // 0x18147b28f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2673;

    // 0x18147b296: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11059;

    // 0x18147b2b9: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v3391;

    // 0x18147b2cd: mov rdi, qword ptr [rbp - 0x2d0]
    rdi = v3404;

    // 0x18147b2ee: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9760;

    // 0x18147b2f5: mov rax, r8
    rax = v11501;

    // 0x18147b2ff: add rdx, rdi
    rdx = v11510;

    // 0x18147b302: add rax, rcx
    rax = v11443;

    // 0x18147b305: adc rdx, rsi
    rdx = v11460;

    // 0x18147b33e: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v3417;

    // 0x18147b349: or r15, qword ptr [rbp - 0x80]
    r15 = v4556;

    // 0x18147b363: add rcx, rsi
    rcx = v11586;

    // 0x18147b37c: add rax, r15
    rax = v11617;

    // 0x18147b37f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10090;

    // 0x18147b383: add rdi, rax
    rdi = v11639;

    // 0x18147b386: mov rdx, rdi
    rdx = v11641;

    // 0x18147b389: mov r8, rdi
    r8 = v11641;

    // 0x18147b391: sub r15, rdx
    r15 = v11617;

    // 0x18147b394: add r15, rsi
    r15 = v11627;

    // 0x18147b397: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3570;

    // 0x18147b39e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3246;

    // 0x18147b3a5: sub rsi, r9
    rsi = t187;

    // 0x18147b3a8: mov rdi, qword ptr [rbp - 0x250]
    rdi = v5794;

    // 0x18147b3af: imul rdi, rsi
    rdi = t188;

    // 0x18147b3b3: add rdi, r9
    rdi = t189;

    // 0x18147b3c0: imul rsi, rdi
    rsi = t190;

    // 0x18147b3c4: sub rax, rdx
    rax = v11631;

    // 0x18147b3c7: add rax, rsi
    rax = v11701;

    // 0x18147b3ca: sub r8, rdx
    r8 = v11651;

    // 0x18147b3cd: add rdx, rcx
    rdx = v11609;

    // 0x18147b3d5: sub r8, r15
    r8 = v11721;

    // 0x18147b3d8: sub rax, r15
    rax = v11713;

    // 0x18147b3db: add rdx, r15
    rdx = v11737;

    // 0x18147b3e3: sub rax, r8
    rax = v11749;

    // 0x18147b3e6: add rdx, r8
    rdx = v11765;

    // 0x18147b3ee: add rdx, rax
    rdx = v11785;

    // 0x18147b402: imul rax, qword ptr [rbp - 0x2f0]
    rax = t191;

    // 0x18147b40a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9324;

    // 0x18147b40e: imul rcx, qword ptr [rbp - 0x2e8]
    rcx = v3123;

    // 0x18147b416: add rcx, rax
    rcx = t192;

    // 0x18147b427: mov r13, qword ptr [rbp - 0x2d8]
    r13 = v3432;

    // 0x18147b42e: mov rcx, r13
    rcx = v11841;

    // 0x18147b43f: mov rax, r13
    rax = v11841;

    // 0x18147b445: mov rdi, rax
    rdi = v11853;

    // 0x18147b448: add rdx, rcx
    rdx = v11845;

    // 0x18147b44b: mov r12, qword ptr [rbp - 0x2e0]
    r12 = v3419;

    // 0x18147b456: add r8, rdx
    r8 = v11860;

    // 0x18147b459: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9588;

    // 0x18147b460: mov rsi, r15
    rsi = v11882;

    // 0x18147b471: mov rax, r15
    rax = v11886;

    // 0x18147b477: mov rcx, rax
    rcx = v11894;

    // 0x18147b484: mov rax, r15
    rax = v11886;

    // 0x18147b48b: add rdx, rax
    rdx = v11905;

    // 0x18147b492: mov r9, rsi
    r9 = v11917;

    // 0x18147b499: add r9, rdx
    r9 = v11909;

    // 0x18147b49c: add rcx, rdi
    rcx = v11858;

    // 0x18147b4ac: mov rax, r13
    rax = v11841;

    // 0x18147b4b2: mov rdi, rax
    rdi = v11955;

    // 0x18147b4c3: add rdx, rax
    rdx = v11964;

    // 0x18147b4ca: add r14, rdx
    r14 = v11968;

    // 0x18147b4db: mov rax, r15
    rax = v11886;

    // 0x18147b4e1: mov r8, rax
    r8 = v11996;

    // 0x18147b4e4: add rdx, r11
    rdx = v11988;

    // 0x18147b4eb: add rsi, rdx
    rsi = v12003;

    // 0x18147b4ee: add rdi, rax
    rdi = v11996;

    // 0x18147b4f4: mov rax, qword ptr [rbp - 0xc0]
    rax = v9703;

    // 0x18147b503: add rcx, rdi
    rcx = v12045;

    // 0x18147b50d: mov rax, r13
    rax = v11841;

    // 0x18147b51d: add rdx, rbx
    rdx = v12065;

    // 0x18147b520: mov r11, r12
    r11 = v11868;

    // 0x18147b527: add r11, rdx
    r11 = v12078;

    // 0x18147b52a: add rax, r8
    rax = v12001;

    // 0x18147b530: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2673;

    // 0x18147b537: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11820;

    // 0x18147b542: sub rax, rdi
    rax = v12100;

    // 0x18147b545: sbb r11, r14
    r11 = v12108;

    // 0x18147b548: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9728;

    // 0x18147b556: add rdx, r11
    rdx = v12149;

    // 0x18147b559: add rax, rcx
    rax = v12049;

    // 0x18147b577: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v3142;

    // 0x18147b5ee: mov r11, qword ptr [rbp - 8]
    r11 = v8598;

    // 0x18147b601: mov r13, qword ptr [rbp - 0x70]
    r13 = v6514;

    // 0x18147b625: mov r15, qword ptr [rbp - 0x80]
    r15 = v4556;

    // 0x18147b649: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x18147b6e4: mov r8, r13
    r8 = v12359;

    // 0x18147b6fe: mov rcx, qword ptr [rbp - 8]
    rcx = v8598;

    // 0x18147b71e: add rcx, rdx
    rcx = v12774;

    // 0x18147b721: imul rcx, r13
    rcx = v12776;

    // 0x18147b735: imul rdi, r15
    rdi = v12798;

    // 0x18147b74f: sub rdx, r8
    rdx = v12810;

    // 0x18147b764: sub rdx, r9
    rdx = v12826;

    // 0x18147b76f: sub rdx, rsi
    rdx = v12848;

    // 0x18147b78b: add rax, qword ptr [rbp - 0x1c0]
    rax = v3181;

    // 0x18147b798: add rax, r8
    rax = v12914;

    // 0x18147b79b: add rax, r9
    rax = v12922;

    // 0x18147b7a1: add rax, rsi
    rax = v12938;

    // 0x18147b7b1: add rcx, rdx
    rcx = v12956;

    // 0x18147b7b4: mov r12, r14
    r12 = v12491;

    // 0x18147b7be: pop rbp
    rbp = v2057;

    // 0x180af4303: mov rbp, rsp
    rbp = v12987;

    // 0x180af430d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180af4319: mov r14, qword ptr [r12 + 0x170]
    r14 = v11789;

    // 0x180af435e: mov rsi, rcx
    rsi = v13082;

    // 0x180af437f: imul rcx, rsi
    rcx = v13117;

    // 0x180af4383: mov r9, rsi
    r9 = v13084;

    // 0x180af43c9: mov r11, rdx
    r11 = v13024;

    // 0x180af43dc: mov rsi, r14
    rsi = v13022;

    // 0x180af43df: xor rsi, rdx
    rsi = v13230;

    // 0x180af43e6: mov rax, rsi
    rax = v13241;

    // 0x180af43ee: mov rdi, rsi
    rdi = v13241;

    // 0x180af43fa: mov r10, rdi
    r10 = v13267;

    // 0x180af4407: mov r8, r14
    r8 = v13022;

    // 0x180af440a: xor r8, rdi
    r8 = v13276;

    // 0x180af4411: mov rax, r8
    rax = v13287;

    // 0x180af4419: xor r10, rsi
    r10 = v13241;

    // 0x180af441c: mov rsi, r8
    rsi = v13287;

    // 0x180af443d: mov rdi, r14
    rdi = v13022;

    // 0x180af4440: xor rdi, rdx
    rdi = v13342;

    // 0x180af4447: mov rax, rdi
    rax = v13353;

    // 0x180af4455: mov r8, rdi
    r8 = v13353;

    // 0x180af446e: xor r8, rdi
    r8 = v13353;

    // 0x180af44a4: mov rdi, r14
    rdi = v13022;

    // 0x180af44a7: xor rdi, rsi
    rdi = v13473;

    // 0x180af44ae: mov rax, rdi
    rax = v13484;

    // 0x180af44b6: mov r8, rdi
    r8 = v13484;

    // 0x180af44de: mov r8, rcx
    r8 = v13552;

    // 0x180af44e1: mov rax, qword ptr [r12 + 8]
    rax = v10605;

    // 0x180af44f0: mov rdi, rax
    rdi = v13556;

    // 0x180af44f3: mov r13, rax
    r13 = v13556;

    // 0x180af44f6: xor rdi, rsi
    rdi = t193;

    // 0x180af44f9: imul rdi, rsi
    rdi = t194;

    // 0x180af4500: mov r15, r11
    r15 = v13213;

    // 0x180af4509: mov rax, rdi
    rax = v13571;

    // 0x180af450e: shr rax, cl
    rax = t195;

    // 0x180af4518: mov r10, rdi
    r10 = v13571;

    // 0x180af451b: shr r10, 0x20
    r10 = t196;

    // 0x180af451f: mov ecx, eax
    rcx = t197;

    // 0x180af4521: shr r10, cl
    r10 = t198;

    // 0x180af452e: mov r8, r13
    r8 = v13562;

    // 0x180af4531: xor r8, rdx
    r8 = t199;

    // 0x180af4534: imul r8, rdx
    r8 = t200;

    // 0x180af4538: mov rax, r8
    rax = v13653;

    // 0x180af453d: shr rax, cl
    rax = t201;

    // 0x180af4540: xor r10, rdi
    r10 = t202;

    // 0x180af4543: imul r10, rsi
    r10 = t203;

    // 0x180af4547: mov rsi, r8
    rsi = v13653;

    // 0x180af454a: shr rsi, 0x20
    rsi = t204;

    // 0x180af454e: mov ecx, eax
    rcx = t205;

    // 0x180af4550: shr rsi, cl
    rsi = t206;

    // 0x180af4553: xor rsi, r8
    rsi = t207;

    // 0x180af4556: imul rsi, rdx
    rsi = t208;

    // 0x180af455a: xor rsi, r10
    rsi = t209;

    // 0x180af4567: mov rdi, r13
    rdi = v13562;

    // 0x180af4571: xor rdi, rdx
    rdi = t210;

    // 0x180af4574: imul rdi, rdx
    rdi = t211;

    // 0x180af4578: mov rax, rdi
    rax = v13738;

    // 0x180af4580: shr rax, cl
    rax = t212;

    // 0x180af458d: xor r8, rsi
    r8 = t213;

    // 0x180af4590: mov rsi, rdi
    rsi = v13738;

    // 0x180af4593: shr rsi, 0x20
    rsi = t214;

    // 0x180af4597: mov ecx, eax
    rcx = t215;

    // 0x180af4599: shr rsi, cl
    rsi = t216;

    // 0x180af459c: xor rsi, rdi
    rsi = t217;

    // 0x180af459f: imul rsi, rdx
    rsi = t218;

    // 0x180af45a3: xor rsi, r10
    rsi = t219;

    // 0x180af45b7: xor rax, rsi
    rax = t220;

    // 0x180af45ba: or rax, r8
    rax = t221;

    // 0x180af45bd: sete dl
    rdx = t222;

    // 0x180af45ca: mov rdi, r13
    rdi = v13562;

    // 0x180af45cd: xor rdi, rsi
    rdi = t223;

    // 0x180af45d0: imul rdi, rsi
    rdi = t224;

    // 0x180af45d4: mov rax, rdi
    rax = v13843;

    // 0x180af45d9: shr rax, cl
    rax = t225;

    // 0x180af45dc: mov r8, rdi
    r8 = v13843;

    // 0x180af45df: shr r8, 0x20
    r8 = t226;

    // 0x180af45e3: mov ecx, eax
    rcx = t227;

    // 0x180af45e5: shr r8, cl
    r8 = t228;

    // 0x180af45e8: xor r8, rdi
    r8 = t229;

    // 0x180af45eb: imul r8, rsi
    r8 = t230;

    // 0x180af45f2: and bl, dl
    rbx = t231;

    // 0x180af45f4: xor r8, r10
    r8 = t232;

    // 0x180af4606: sete cl
    rcx = t233;

    // 0x180af4609: mov rsi, rcx
    rsi = v13921;

    // 0x180af4616: mov rdx, r14
    rdx = v13022;

    // 0x180af4619: xor rdx, r11
    rdx = v13925;

    // 0x180af4623: mov r9, r15
    r9 = v13577;

    // 0x180af4632: mov rax, rdx
    rax = v13936;

    // 0x180af463b: movzx ecx, bl
    rcx = t234;

    // 0x180af463e: and esi, ecx
    rsi = t235;

    // 0x180af4647: mov rsi, rdx
    rsi = v13936;

    // 0x180af465d: mov r13, r14
    r13 = v13022;

    // 0x180af4660: xor r13, rbx
    r13 = v14022;

    // 0x180af4667: mov rax, r13
    rax = v14033;

    // 0x180af4673: mov rdx, r13
    rdx = v14033;

    // 0x180af4689: mov r15, r14
    r15 = v13022;

    // 0x180af4693: xor r15, r10
    r15 = v14073;

    // 0x180af469a: mov rax, r15
    rax = v14095;

    // 0x180af46ab: mov r11, r15
    r11 = v14095;

    // 0x180af46b4: shr r11, cl
    r11 = v14120;

    // 0x180af46c1: xor r14, rdi
    r14 = v14136;

    // 0x180af46c8: mov rax, r14
    rax = v14145;

    // 0x180af46d8: mov rbx, r14
    rbx = v14145;

    // 0x180af46f5: mov r13, qword ptr [rbp - 0x90]
    r13 = v13562;

    // 0x180af46fc: mov r8, r13
    r8 = v14202;

    // 0x180af46ff: xor r8, rax
    r8 = t236;

    // 0x180af4702: imul r8, rax
    r8 = t237;

    // 0x180af4711: mov rax, r8
    rax = v14213;

    // 0x180af4717: shr rax, cl
    rax = t238;

    // 0x180af4721: mov r9, r8
    r9 = v14213;

    // 0x180af4724: shr r9, 0x20
    r9 = t239;

    // 0x180af4728: mov ecx, eax
    rcx = t240;

    // 0x180af472a: shr r9, cl
    r9 = t241;

    // 0x180af4734: xor r9, r8
    r9 = t242;

    // 0x180af4737: mov r10, r9
    r10 = v14286;

    // 0x180af4744: mov r9, r13
    r9 = v14202;

    // 0x180af4747: mov rdi, r13
    rdi = v14202;

    // 0x180af474a: xor rdi, r14
    rdi = t243;

    // 0x180af474d: imul rdi, r14
    rdi = t244;

    // 0x180af4751: mov rax, rdi
    rax = v14308;

    // 0x180af475a: shr rax, cl
    rax = t245;

    // 0x180af4767: imul r10, rcx
    r10 = t246;

    // 0x180af476b: mov r8, rdi
    r8 = v14308;

    // 0x180af476e: shr r8, 0x20
    r8 = t247;

    // 0x180af4772: mov ecx, eax
    rcx = t248;

    // 0x180af4774: shr r8, cl
    r8 = t249;

    // 0x180af4777: xor r8, rdi
    r8 = t250;

    // 0x180af477a: imul r8, r14
    r8 = t251;

    // 0x180af477e: xor r8, r10
    r8 = t252;

    // 0x180af4781: mov r15, r10
    r15 = v14327;

    // 0x180af478e: mov rdi, r9
    rdi = v14297;

    // 0x180af4791: mov r12, r9
    r12 = v14297;

    // 0x180af4794: xor rdi, r10
    rdi = t253;

    // 0x180af4797: imul rdi, r10
    rdi = t254;

    // 0x180af479b: mov rax, rdi
    rax = v14383;

    // 0x180af47a5: shr rax, cl
    rax = t255;

    // 0x180af47b2: xor r14, r8
    r14 = t256;

    // 0x180af47b5: mov r8, rdi
    r8 = v14383;

    // 0x180af47b8: shr r8, 0x20
    r8 = t257;

    // 0x180af47bc: mov ecx, eax
    rcx = t258;

    // 0x180af47be: shr r8, cl
    r8 = t259;

    // 0x180af47c1: xor r8, rdi
    r8 = t260;

    // 0x180af47c4: imul r8, r10
    r8 = t261;

    // 0x180af47c8: mov r9, r15
    r9 = v14368;

    // 0x180af47d2: xor r8, r15
    r8 = t262;

    // 0x180af47df: xor rax, r8
    rax = t263;

    // 0x180af47e2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13577;

    // 0x180af47fc: or rax, r14
    rax = t264;

    // 0x180af47ff: sete sil
    rsi = t265;

    // 0x180af480d: mov r14, r12
    r14 = v14374;

    // 0x180af4810: xor r14, r8
    r14 = t266;

    // 0x180af4813: imul r14, r8
    r14 = t267;

    // 0x180af4817: mov rax, r14
    rax = v14535;

    // 0x180af481d: shr rax, cl
    rax = t268;

    // 0x180af4820: mov r15, r14
    r15 = v14535;

    // 0x180af4823: shr r15, 0x20
    r15 = t269;

    // 0x180af4827: mov ecx, eax
    rcx = t270;

    // 0x180af4829: shr r15, cl
    r15 = t271;

    // 0x180af482c: xor r15, r14
    r15 = t272;

    // 0x180af482f: imul r15, r8
    r15 = t273;

    // 0x180af4833: mov dil, byte ptr [rbp - 0x60]
    rdi = t274;

    // 0x180af483a: xor r15, r9
    r15 = t275;

    // 0x180af484f: sete cl
    rcx = t276;

    // 0x180af4858: mov rax, rcx
    rax = v14612;

    // 0x180af486e: or r8, rax
    r8 = v14634;

    // 0x180af4871: mov r9, rax
    r9 = v14619;

    // 0x180af4885: imul rax, r8
    rax = v14661;

    // 0x180af4893: imul rsi, r8
    rsi = v14667;

    // 0x180af48a1: imul r14, r8
    r14 = v14673;

    // 0x180af48af: imul r15, r8
    r15 = v14679;

    // 0x180af48bd: imul r12, r8
    r12 = v14685;

    // 0x180af48cb: imul r13, r8
    r13 = v14691;

    // 0x180af48dc: mov r13, r8
    r13 = v14699;

    // 0x180af4907: mov r15, r8
    r15 = v14743;

    // 0x180af496e: mov r10, rsi
    r10 = v14864;

    // 0x180af49bc: mov rbx, qword ptr [rbp - 0x28]
    rbx = v13577;

    // 0x180af49c2: mov r11d, edi
    r11 = t277;

    // 0x180af49db: or r9, rax
    r9 = v14996;

    // 0x180af49e5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13052;

    // 0x180af49e9: or rsi, rdx
    rsi = v14978;

    // 0x180af49f7: or rsi, rax
    rsi = v15036;

    // 0x180af49fa: or rsi, r10
    rsi = v15049;

    // 0x180af49fd: or rsi, r9
    rsi = v15056;

    // 0x180af4a00: or rsi, qword ptr [rbp - 0xb0]
    rsi = t278;

    // 0x180af4a11: imul rax, rsi
    rax = t279;

    // 0x180af4a1f: add rdx, rax
    rdx = t280;

    // 0x180af4a22: mov rax, qword ptr [rbp - 0x98]
    rax = v12972;

    // 0x180af4a47: add rdx, qword ptr [rax + 0x50]
    rdx = v2234;

    // 0x180af4a52: mov rdx, qword ptr [rax]
    rdx = v10592;

    // 0x180af4a64: mov rdx, qword ptr [rax + 0x38]
    rdx = v10618;

    // 0x180af4a6f: mov rdx, qword ptr [rax + 0x78]
    rdx = v10069;

    // 0x180af4a7a: mov rdx, qword ptr [rax + 0x80]
    rdx = v10692;

    // 0x180af4a88: mov r10, qword ptr [rax + 0xb8]
    r10 = v10458;

    // 0x180af4a8f: mov rdx, qword ptr [rax + 0xc8]
    rdx = v10482;

    // 0x180af4a9d: mov rdx, qword ptr [rax + 0x138]
    rdx = v11417;

    // 0x180af4aab: mov rdx, qword ptr [rax + 0x140]
    rdx = v11399;

    // 0x180af4ab9: mov rdx, qword ptr [rax + 0x180]
    rdx = v12166;

    // 0x180af4acb: mov rsi, qword ptr [rax + 0x148]
    rsi = v11407;

    // 0x180af4ad2: mov rdx, qword ptr [rax + 0x188]
    rdx = v12174;

    // 0x180af4ae3: mov r9, qword ptr [rbp - 0x80]
    r9 = v13150;

    // 0x180af4b17: mov r13, rbx
    r13 = v14962;

    // 0x180af4b37: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13088;

    // 0x180af4b3b: mov rdx, rbx
    rdx = v15363;

    // 0x180af4b5a: mov r8, qword ptr [rbp - 0x40]
    r8 = v13009;

    // 0x180af4b61: add rax, rsi
    rax = v15402;

    // 0x180af4b99: mov rsi, rbx
    rsi = v15363;

    // 0x180af4bb3: add r11, rax
    r11 = v15483;

    // 0x180af4bb6: mov eax, r10d
    rax = t281;

    // 0x180af4bb9: and eax, 0x37dc3b
    rax = t282;

    // 0x180af4bc1: lea eax, [rcx + rax*2]
    rax = t283;

    // 0x180af4bc9: lea edx, [r10 + rcx]
    rdx = t284;

    // 0x180af4bd2: and edx, esi
    rdx = t285;

    // 0x180af4bd4: neg eax
    rax = t286;

    // 0x180af4bd6: lea r12d, [r10 + rax]
    r12 = t287;

    // 0x180af4bda: add r12d, 0x77dc3b
    r12 = t288;

    // 0x180af4be1: and r12d, esi
    r12 = t289;

    // 0x180af4be4: mov r14, r10
    r14 = v15200;

    // 0x180af4be7: shr r14, 0x17
    r14 = t290;

    // 0x180af4beb: mov rdi, r10
    rdi = v15200;

    // 0x180af4bee: shr rdi, 0x16
    rdi = t291;

    // 0x180af4bf2: and edi, 0x8e143
    rdi = t292;

    // 0x180af4bfc: setb al
    rax = t293;

    // 0x180af4c04: seta bl
    rbx = t294;

    // 0x180af4c07: add r14d, eax
    r14 = t295;

    // 0x180af4c10: lea ecx, [r14 + r8]
    rcx = t296;

    // 0x180af4c14: mov r15d, ecx
    r15 = t296;

    // 0x180af4c17: and r15d, esi
    r15 = t297;

    // 0x180af4c1a: sub ecx, edi
    rcx = t298;

    // 0x180af4c1c: sub ecx, ebx
    rcx = t299;

    // 0x180af4c1e: mov edx, ecx
    rdx = t299;

    // 0x180af4c20: and edx, esi
    rdx = t300;

    // 0x180af4c22: shl rcx, 0x17
    rcx = t301;

    // 0x180af4c26: or rcx, r12
    rcx = t302;

    // 0x180af4c29: mov rsi, r10
    rsi = v15200;

    // 0x180af4c2c: shr rsi, 0x2e
    rsi = t303;

    // 0x180af4c30: shr r10, 0x2d
    r10 = t304;

    // 0x180af4c34: and r10d, 0x1d734
    r10 = t305;

    // 0x180af4c45: sete r12b
    r12 = t306;

    // 0x180af4c49: and r12d, eax
    r12 = t307;

    // 0x180af4c51: setb al
    rax = t308;

    // 0x180af4c54: or eax, r12d
    rax = t309;

    // 0x180af4c5a: add edi, ebx
    rdi = t310;

    // 0x180af4c5c: sete r8b
    r8 = t311;

    // 0x180af4c60: and r8d, ebx
    r8 = t312;

    // 0x180af4c68: seta dil
    rdi = t313;

    // 0x180af4c6c: or edi, r8d
    rdi = t314;

    // 0x180af4c6f: or edi, r10d
    rdi = t315;

    // 0x180af4c72: add eax, esi
    rax = t316;

    // 0x180af4c74: sub eax, edi
    rax = t317;

    // 0x180af4c80: and rdx, rcx
    rdx = t318;

    // 0x180af4c83: add eax, 0x2eb9a
    rax = t319;

    // 0x180af4c88: shl rax, 0x2e
    rax = t320;

    // 0x180af4c8c: or rdx, rax
    rdx = t321;

    // 0x180af4c8f: mov rsi, rdx
    rsi = v15865;

    // 0x180af4ca0: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v13022;

    // 0x180af4ca7: mov rdi, rbx
    rdi = v15887;

    // 0x180af4caa: xor rdi, rdx
    rdi = v15885;

    // 0x180af4cb1: mov r10, rdi
    r10 = v15898;

    // 0x180af4cb4: mov cl, byte ptr [rbp - 0x70]
    rcx = t322;

    // 0x180af4cc8: mov rax, rdi
    rax = v15898;

    // 0x180af4cea: mov r14, qword ptr [rbp - 0x90]
    r14 = v13562;

    // 0x180af4cf1: mov rdi, r14
    rdi = v15964;

    // 0x180af4cf4: xor rdi, rdx
    rdi = t323;

    // 0x180af4cf7: imul rdi, rdx
    rdi = t324;

    // 0x180af4cfb: mov r10, rdi
    r10 = v15975;

    // 0x180af4d01: shr r10, cl
    r10 = t325;

    // 0x180af4d11: mov r9, rdi
    r9 = v15975;

    // 0x180af4d14: shr r9, 0x20
    r9 = t326;

    // 0x180af4d18: mov ecx, r10d
    rcx = t327;

    // 0x180af4d1b: shr r9, cl
    r9 = t328;

    // 0x180af4d1e: xor r9, rdi
    r9 = t329;

    // 0x180af4d21: imul r9, rdx
    r9 = t330;

    // 0x180af4d25: xor r9, qword ptr [rbp - 0xc8]
    r9 = t331;

    // 0x180af4d31: mov rax, qword ptr [rbp - 0x58]
    rax = v13084;

    // 0x180af4d46: sub r8, r11
    r8 = v16061;

    // 0x180af4d49: imul r8, rax
    r8 = v16063;

    // 0x180af4d4d: add r8, r11
    r8 = v16071;

    // 0x180af4d50: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v14913;

    // 0x180af4d5e: mov rax, qword ptr [rbp - 0xe0]
    rax = v14851;

    // 0x180af4d68: mov r13, qword ptr [rbp - 0xc0]
    r13 = v15350;

    // 0x180af4d6f: or r13, qword ptr [rbp - 0xa0]
    r13 = v15009;

    // 0x180af4d76: or rax, r13
    rax = v16094;

    // 0x180af4d79: mov rcx, rax
    rcx = v16110;

    // 0x180af4d86: imul rax, rcx
    rax = v16119;

    // 0x180af4d97: mov rdx, rbx
    rdx = v15887;

    // 0x180af4dac: add rax, r9
    rax = t332;

    // 0x180af4db3: mov rdi, r9
    rdi = v16030;

    // 0x180af4db6: sub rdi, r8
    rdi = t333;

    // 0x180af4dc3: xor rdx, r10
    rdx = v16183;

    // 0x180af4dca: mov r9, rdx
    r9 = v16192;

    // 0x180af4ddd: add rax, rdi
    rax = t334;

    // 0x180af4de0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13986;

    // 0x180af4de7: imul rax, rsi
    rax = t335;

    // 0x180af4deb: mov rdi, rdx
    rdi = v16192;

    // 0x180af4df8: add rax, r8
    rax = t336;

    // 0x180af4e14: sub rdx, rax
    rdx = t337;

    // 0x180af4e17: mov r12, qword ptr [rbp - 0x30]
    r12 = v15036;

    // 0x180af4e1b: imul rdx, r12
    rdx = v16280;

    // 0x180af4e1f: sub rdi, rax
    rdi = t338;

    // 0x180af4e22: sub rdi, rdx
    rdi = t339;

    // 0x180af4e25: mov rbx, r14
    rbx = v15964;

    // 0x180af4e28: mov r9, r14
    r9 = v15964;

    // 0x180af4e35: xor r9, r10
    r9 = t340;

    // 0x180af4e38: imul r9, r10
    r9 = t341;

    // 0x180af4e3c: mov r8, r9
    r8 = v16323;

    // 0x180af4e42: shr r8, cl
    r8 = t342;

    // 0x180af4e4f: add r11, rdi
    r11 = t343;

    // 0x180af4e52: mov rdi, r9
    rdi = v16323;

    // 0x180af4e55: shr rdi, 0x20
    rdi = t344;

    // 0x180af4e59: mov ecx, r8d
    rcx = t345;

    // 0x180af4e5c: shr rdi, cl
    rdi = t346;

    // 0x180af4e5f: xor rdi, r9
    rdi = t347;

    // 0x180af4e62: imul rdi, r10
    rdi = t348;

    // 0x180af4e66: xor rdi, qword ptr [rbp - 0x138]
    rdi = t349;

    // 0x180af4e6d: mov r14, qword ptr [rbp - 0xe8]
    r14 = v14944;

    // 0x180af4e78: lea rcx, [rdx + r11]
    rcx = v16290;

    // 0x180af4e7c: add rcx, rax
    rcx = t350;

    // 0x180af4e7f: sub rdi, rax
    rdi = t351;

    // 0x180af4e82: sub rdi, rdx
    rdi = t352;

    // 0x180af4e85: sub rdi, r11
    rdi = v16409;

    // 0x180af4e92: sub rax, rcx
    rax = t353;

    // 0x180af4e9a: sub rdi, rax
    rdi = v16417;

    // 0x180af4ea7: add rdx, rdi
    rdx = t354;

    // 0x180af4eaa: add rcx, qword ptr [rbp - 0x50]
    rcx = t355;

    // 0x180af4eae: add rcx, rax
    rcx = v16457;

    // 0x180af4ebb: add rax, rcx
    rax = t356;

    // 0x180af4ec6: add rax, rdx
    rax = v16475;

    // 0x180af4ec9: mov r10, rax
    r10 = v16487;

    // 0x180af4eda: mov r9, qword ptr [rbp - 0x28]
    r9 = v13577;

    // 0x180af4ee1: mov rcx, rbx
    rcx = v16310;

    // 0x180af4ee4: mov r11, qword ptr [rbp - 0x40]
    r11 = v13009;

    // 0x180af4ee8: sub rcx, r11
    rcx = t357;

    // 0x180af4eeb: sub rcx, rax
    rcx = t358;

    // 0x180af4ef8: add rdx, rcx
    rdx = t359;

    // 0x180af4efb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14978;

    // 0x180af4f02: or rcx, r14
    rcx = v16385;

    // 0x180af4f05: or rcx, r13
    rcx = v16103;

    // 0x180af4f0c: mov rdx, rcx
    rdx = v16565;

    // 0x180af4f1f: add rcx, rdx
    rcx = v16581;

    // 0x180af4f22: mov r8, qword ptr [rbp - 0x98]
    r8 = v12972;

    // 0x180af4f30: mov rcx, qword ptr [rbp - 0x130]
    rcx = v14808;

    // 0x180af4f37: mov rdx, qword ptr [rbp - 0x100]
    rdx = v15148;

    // 0x180af4f42: mov rax, qword ptr [rbp - 0xf0]
    rax = v14787;

    // 0x180af4f4c: add rdx, rcx
    rdx = v16625;

    // 0x180af4f4f: add rdx, qword ptr [rbp - 0xf8]
    rdx = v15277;

    // 0x180af4f68: mov rdi, qword ptr [rbp - 0x110]
    rdi = v15161;

    // 0x180af4f6f: imul r10, rdi
    r10 = t360;

    // 0x180af4f73: mov rax, qword ptr [rbp - 0x108]
    rax = v15215;

    // 0x180af4f7a: sub r10, rax
    r10 = t361;

    // 0x180af4f7d: mov r8, qword ptr [rbp - 0x58]
    r8 = v16043;

    // 0x180af4f81: imul r10, r8
    r10 = v16684;

    // 0x180af4f85: add r10, rax
    r10 = t362;

    // 0x180af4f92: mov r13, qword ptr [rbp - 0x120]
    r13 = v15174;

    // 0x180af4f99: imul rbx, r13
    rbx = t363;

    // 0x180af4f9d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15264;

    // 0x180af4fa1: sub r13, rcx
    r13 = t364;

    // 0x180af4fa4: mov r15, rsi
    r15 = v16217;

    // 0x180af4fa7: or r15, r8
    r15 = t365;

    // 0x180af4faa: mov rax, r15
    rax = v16726;

    // 0x180af4fad: imul rax, r13
    rax = t366;

    // 0x180af4fb1: add rcx, rax
    rcx = t367;

    // 0x180af4fb4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15865;

    // 0x180af4fb8: sub rdx, rcx
    rdx = t368;

    // 0x180af4fbb: imul rdx, r12
    rdx = v16749;

    // 0x180af4fbf: sub rbx, rcx
    rbx = t369;

    // 0x180af4fc2: add rcx, rdx
    rcx = t370;

    // 0x180af4fc9: sub rbx, rdx
    rbx = t371;

    // 0x180af4fd0: add rdx, rax
    rdx = t372;

    // 0x180af4fd3: sub r13, rdx
    r13 = t373;

    // 0x180af4fe6: mov rax, qword ptr [rbp - 0x128]
    rax = v15187;

    // 0x180af4fed: sub rax, rdx
    rax = t374;

    // 0x180af4ffe: add r12, rax
    r12 = t375;

    // 0x180af500e: imul r15, r12
    r15 = t376;

    // 0x180af5015: sub rax, r15
    rax = t377;

    // 0x180af5022: add rcx, rax
    rcx = t378;

    // 0x180af5042: imul rdx, rdi
    rdx = t379;

    // 0x180af5050: imul rax, rdi
    rax = t380;

    // 0x180af5054: mov rcx, rdi
    rcx = v16676;

    // 0x180af5057: sub rcx, r10
    rcx = t381;

    // 0x180af505a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v16154;

    // 0x180af505e: imul rdi, rsi
    rdi = t382;

    // 0x180af5070: add rbx, r11
    rbx = v16966;

    // 0x180af5073: imul rbx, r8
    rbx = v16968;

    // 0x180af5087: imul rdi, rsi
    rdi = t383;

    // 0x180af508f: mov r8, rsi
    r8 = v16217;

    // 0x180af5092: mov r9, qword ptr [rbp - 0x30]
    r9 = v15036;

    // 0x180af5096: or r8, r9
    r8 = t384;

    // 0x180af5099: mov rsi, qword ptr [rbp - 0x18]
    rsi = v16788;

    // 0x180af50a5: sub r13, rsi
    r13 = v16815;

    // 0x180af50a8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v15009;

    // 0x180af50b3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16902;

    // 0x180af50b7: imul rsi, r9
    rsi = v17055;

    // 0x180af50bb: mov r9, r14
    r9 = v16385;

    // 0x180af50be: or rdi, r14
    rdi = v16385;

    // 0x180af50c1: sub r12, r15
    r12 = t385;

    // 0x180af50c4: sub r12, rsi
    r12 = t386;

    // 0x180af50c7: mov r14, rsi
    r14 = v17057;

    // 0x180af50ce: or rdi, r8
    rdi = v17017;

    // 0x180af50d1: mov rsi, r8
    rsi = v17017;

    // 0x180af50d4: imul rsi, rcx
    rsi = t387;

    // 0x180af50d8: sub rdx, r10
    rdx = t388;

    // 0x180af50db: sub rdx, rsi
    rdx = t389;

    // 0x180af50e2: mov r8, r9
    r8 = v17061;

    // 0x180af50e5: sub rax, r10
    rax = t390;

    // 0x180af50e8: sub rax, rsi
    rax = t391;

    // 0x180af50eb: add rsi, rdx
    rsi = v17101;

    // 0x180af50ee: sub rax, rdx
    rax = v17135;

    // 0x180af50f1: lea rdx, [rsi + r10]
    rdx = t392;

    // 0x180af50f5: sub rcx, rsi
    rcx = t393;

    // 0x180af50f8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14996;

    // 0x180af5100: add rdx, rax
    rdx = v17159;

    // 0x180af5103: sub rcx, rax
    rcx = v17161;

    // 0x180af5106: mov r9, qword ptr [rbp - 0xa8]
    r9 = v14619;

    // 0x180af5111: add rcx, rdx
    rcx = v17175;

    // 0x180af5114: mov r10, qword ptr [rbp - 0x98]
    r10 = v12972;

    // 0x180af511f: mov rax, qword ptr [rbp - 0x10]
    rax = v16769;

    // 0x180af5123: add rax, qword ptr [rbp - 0x18]
    rax = v17218;

    // 0x180af5127: add r13, rax
    r13 = v17220;

    // 0x180af512e: add r15, qword ptr [rbp - 0x40]
    r15 = t394;

    // 0x180af5132: add r15, r14
    r15 = t395;

    // 0x180af513f: add rax, r15
    rax = t396;

    // 0x180af5142: add rax, r12
    rax = v17265;

    // 0x180af5156: mov rdx, qword ptr [rbp - 0x140]
    rdx = v15202;

    // 0x180af515d: imul rax, rdx
    rax = t397;

    // 0x180af5161: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13562;

    // 0x180af5168: sub rax, rcx
    rax = t398;

    // 0x180af516b: imul rax, qword ptr [rbp - 0x58]
    rax = v17302;

    // 0x180af5170: sub rdx, rcx
    rdx = t399;

    // 0x180af5173: add rcx, rax
    rcx = t400;

    // 0x180af5176: sub rdx, rax
    rdx = t401;

    // 0x180af5179: imul rdi, rdx
    rdi = t402;

    // 0x180af517d: add rdi, rcx
    rdi = t403;

    // 0x180af5187: mov rcx, qword ptr [rbp - 0x178]
    rcx = v14766;

    // 0x180af518e: mov rdx, qword ptr [rbp - 0x158]
    rdx = v15228;

    // 0x180af5199: mov rax, qword ptr [rbp - 0x148]
    rax = v14743;

    // 0x180af51a3: add rdx, rcx
    rdx = v17365;

    // 0x180af51a6: add rdx, qword ptr [rbp - 0x150]
    rdx = v15292;

    // 0x180af51bb: mov rax, qword ptr [rbp - 0x70]
    rax = v16137;

    // 0x180af51c6: mov rcx, qword ptr [rbp - 0x180]
    rcx = v14722;

    // 0x180af51cd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v15241;

    // 0x180af51d8: mov rax, qword ptr [rbp - 0x160]
    rax = v14699;

    // 0x180af51e2: add rdx, rcx
    rdx = v17431;

    // 0x180af51e5: add rdx, qword ptr [rbp - 0x80]
    rdx = v15307;

    // 0x180af51f7: mov rax, qword ptr [rbp - 0x170]
    rax = v15095;

    // 0x180af5205: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16951;

    // 0x180af5209: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16260;

    // 0x180af520d: sub rdx, rcx
    rdx = t404;

    // 0x180af521a: add rax, rdx
    rax = t405;

    // 0x180af5221: add rax, rcx
    rax = v17493;

    // 0x180af522e: sub rcx, rax
    rcx = t406;

    // 0x180af5231: add rax, qword ptr [rbp - 0x50]
    rax = t407;

    // 0x180af523f: add rdx, rax
    rdx = t408;

    // 0x180af5246: add rdx, rcx
    rdx = v17547;

    // 0x180af5250: mov rdi, qword ptr [rbp - 0x38]
    rdi = v16998;

    // 0x180af5254: sub r11, rdi
    r11 = t409;

    // 0x180af5261: add rax, r11
    rax = t410;

    // 0x180af5264: imul rax, qword ptr [rbp - 0x30]
    rax = v17590;

    // 0x180af5269: sub r11, rax
    r11 = t411;

    // 0x180af5276: add rcx, r11
    rcx = t412;

    // 0x180af527d: sub r11, rcx
    r11 = v17602;

    // 0x180af528a: add rdx, r11
    rdx = t413;

    // 0x180af5291: sub r11, rdx
    r11 = v17624;

    // 0x180af529e: add rsi, r11
    rsi = t414;

    // 0x180af52ac: add rbx, rdi
    rbx = t415;

    // 0x180af52af: add rbx, rax
    rbx = t416;

    // 0x180af52b2: add rbx, rcx
    rbx = v17684;

    // 0x180af52b5: add rbx, rdx
    rbx = v17692;

    // 0x180af52b8: add rbx, rsi
    rbx = v17700;

    // 0x180af52c5: add rax, rbx
    rax = t417;

    // 0x180af52c8: add rax, qword ptr [rbp - 0x78]
    rax = t418;

    // 0x180af52cc: mov r12, r10
    r12 = v17205;

    // 0x180af52d6: pop rbp
    rbp = v12982;

    // 0x1803cbe52: mov rsp, r12
    rsp = v17734;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v16589;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v17197;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17228;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17273;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10396;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10458;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v17342;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10502;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10540;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10817;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11417;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17414;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12118;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v17480;

    // 0x180185a9d: mov rsi, rdx
    rsi = v17778;

    // 0x180185aa0: mov rbx, rcx
    rbx = v17776;

    // 0x180185aad: mov rdx, rcx
    rdx = v17776;

    // 0x180185ab0: imul rdx, rax
    rdx = t419;

    // 0x180185ab4: mov r15, rdx
    r15 = v17928;

    // 0x180185ab7: shr r15, 0x20
    r15 = t420;

    // 0x180185abb: mov rcx, rdx
    rcx = v17928;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t421;

    // 0x180185ac2: shr r15, cl
    r15 = t422;

    // 0x180185ac5: xor r15, rdx
    r15 = t423;

    // 0x180185ac8: imul r15, rax
    r15 = t424;

    // 0x180185acc: xor r15, rbx
    r15 = t425;

    // 0x180185ad9: imul rax, r15
    rax = t426;

    // 0x180185ae4: neg rax
    rax = t427;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t428;

    // 0x180185b00: neg rax
    rax = t429;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t430;

    // 0x180185b1c: neg rax
    rax = t431;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t432;

    // 0x180185b38: neg rax
    rax = t433;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t434;

    // 0x180185b57: xor r8, rbx
    r8 = t435;

    // 0x180185b5a: xor r8, rax
    r8 = t436;

    // 0x180185b67: imul rax, r15
    rax = t437;

    // 0x180185b72: sub r9, rax
    r9 = t438;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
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
    *(uint8_t*)0x7fff001fee7f = t446;
    *(uint8_t*)0x7fff001fee7e = t447;
    *(uint8_t*)0x7fff001fee7d = t448;
    *(uint8_t*)0x7fff001fee7c = t449;
    *(uint8_t*)0x7fff001fee7b = t450;
    *(uint8_t*)0x7fff001fee7a = t451;
    *(uint8_t*)0x7fff001fee79 = t452;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t460;
    *(uint8_t*)0x7fff001feebe = t461;
    *(uint8_t*)0x7fff001feebd = t462;
    *(uint8_t*)0x7fff001feebc = t463;
    *(uint8_t*)0x7fff001feebb = t464;
    *(uint8_t*)0x7fff001feeba = t465;
    *(uint8_t*)0x7fff001feeb9 = t466;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t467;
    *(uint8_t*)0x7fff001feec6 = t468;
    *(uint8_t*)0x7fff001feec5 = t469;
    *(uint8_t*)0x7fff001feec4 = t470;
    *(uint8_t*)0x7fff001feec3 = t471;
    *(uint8_t*)0x7fff001feec2 = t472;
    *(uint8_t*)0x7fff001feec1 = t473;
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
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t474;
    *(uint8_t*)0x7fff001feee6 = t475;
    *(uint8_t*)0x7fff001feee5 = t476;
    *(uint8_t*)0x7fff001feee4 = t477;
    *(uint8_t*)0x7fff001feee3 = t478;
    *(uint8_t*)0x7fff001feee2 = t479;
    *(uint8_t*)0x7fff001feee1 = t480;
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
    *(uint8_t*)0x7fff001feeff = t481;
    *(uint8_t*)0x7fff001feefe = t482;
    *(uint8_t*)0x7fff001feefd = t483;
    *(uint8_t*)0x7fff001feefc = t484;
    *(uint8_t*)0x7fff001feefb = t485;
    *(uint8_t*)0x7fff001feefa = t486;
    *(uint8_t*)0x7fff001feef9 = t487;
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
    *(uint8_t*)0x7fff001fef0f = t488;
    *(uint8_t*)0x7fff001fef0e = t489;
    *(uint8_t*)0x7fff001fef0d = t490;
    *(uint8_t*)0x7fff001fef0c = t491;
    *(uint8_t*)0x7fff001fef0b = t492;
    *(uint8_t*)0x7fff001fef0a = t493;
    *(uint8_t*)0x7fff001fef09 = t494;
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
    *(uint8_t*)0x7fff001fef37 = t495;
    *(uint8_t*)0x7fff001fef36 = t496;
    *(uint8_t*)0x7fff001fef35 = t497;
    *(uint8_t*)0x7fff001fef34 = t498;
    *(uint8_t*)0x7fff001fef33 = t499;
    *(uint8_t*)0x7fff001fef32 = t500;
    *(uint8_t*)0x7fff001fef31 = t501;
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
    *(uint8_t*)0x7fff001fef67 = t502;
    *(uint8_t*)0x7fff001fef66 = t503;
    *(uint8_t*)0x7fff001fef65 = t504;
    *(uint8_t*)0x7fff001fef64 = t505;
    *(uint8_t*)0x7fff001fef63 = t506;
    *(uint8_t*)0x7fff001fef62 = t507;
    *(uint8_t*)0x7fff001fef61 = t508;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t509;
    *(uint8_t*)0x7fff001fef7e = t510;
    *(uint8_t*)0x7fff001fef7d = t511;
    *(uint8_t*)0x7fff001fef7c = t512;
    *(uint8_t*)0x7fff001fef7b = t513;
    *(uint8_t*)0x7fff001fef7a = t514;
    *(uint8_t*)0x7fff001fef79 = t515;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t516;
    *(uint8_t*)0x7fff001fefbe = t517;
    *(uint8_t*)0x7fff001fefbd = t518;
    *(uint8_t*)0x7fff001fefbc = t519;
    *(uint8_t*)0x7fff001fefbb = t520;
    *(uint8_t*)0x7fff001fefba = t521;
    *(uint8_t*)0x7fff001fefb9 = t522;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d917a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813fee67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813fee78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181479597: push rbp
    *(uint8_t*)0x7fff001fee37 = t516;
    *(uint8_t*)0x7fff001fee36 = t517;
    *(uint8_t*)0x7fff001fee35 = t518;
    *(uint8_t*)0x7fff001fee34 = t519;
    *(uint8_t*)0x7fff001fee33 = t520;
    *(uint8_t*)0x7fff001fee32 = t521;
    *(uint8_t*)0x7fff001fee31 = t522;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814795aa: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = t523;
    *(uint8_t*)0x7fff001febbe = t524;
    *(uint8_t*)0x7fff001febbd = t525;
    *(uint8_t*)0x7fff001febbc = t526;
    *(uint8_t*)0x7fff001febbb = t527;
    *(uint8_t*)0x7fff001febba = t528;
    *(uint8_t*)0x7fff001febb9 = t529;
    *(uint64_t*)0x7fff001febb8 = v2792;

    // 0x1814795e1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf4bb2220dafc49c7;

    // 0x1814795f8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf4bb2220dafc49c8;

    // 0x181479623: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2851;

    // 0x18147962a: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x181479656: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = t530;
    *(uint8_t*)0x7fff001feb9e = t531;
    *(uint8_t*)0x7fff001feb9d = t532;
    *(uint8_t*)0x7fff001feb9c = t533;
    *(uint8_t*)0x7fff001feb9b = t534;
    *(uint8_t*)0x7fff001feb9a = t535;
    *(uint8_t*)0x7fff001feb99 = t536;
    *(uint64_t*)0x7fff001feb98 = v2962;

    // 0x181479673: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = t537;
    *(uint8_t*)0x7fff001feba6 = t538;
    *(uint8_t*)0x7fff001feba5 = t539;
    *(uint8_t*)0x7fff001feba4 = t540;
    *(uint8_t*)0x7fff001feba3 = t541;
    *(uint8_t*)0x7fff001feba2 = t542;
    *(uint8_t*)0x7fff001feba1 = t543;
    *(uint64_t*)0x7fff001feba0 = v2986;

    // 0x1814796a7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x1814796b8: mov ecx, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x1814796d4: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = 0xc0;
    *(uint8_t*)0x7fff001febae = 0xd3;
    *(uint8_t*)0x7fff001febad = 0x5d;
    *(uint8_t*)0x7fff001febac = 0x23;
    *(uint8_t*)0x7fff001febab = 0xa6;
    *(uint8_t*)0x7fff001febaa = 0xa3;
    *(uint8_t*)0x7fff001feba9 = 0x94;
    *(uint64_t*)0x7fff001feba8 = v3080;

    // 0x1814796de: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t545;
    *(uint8_t*)0x7fff001feb46 = t546;
    *(uint8_t*)0x7fff001feb45 = t547;
    *(uint8_t*)0x7fff001feb44 = t548;
    *(uint8_t*)0x7fff001feb43 = t549;
    *(uint8_t*)0x7fff001feb42 = t550;
    *(uint8_t*)0x7fff001feb41 = t551;
    *(uint64_t*)0x7fff001feb40 = v3099;

    // 0x1814796fb: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = t552;
    *(uint8_t*)0x7fff001feb4e = t553;
    *(uint8_t*)0x7fff001feb4d = t554;
    *(uint8_t*)0x7fff001feb4c = t555;
    *(uint8_t*)0x7fff001feb4b = t556;
    *(uint8_t*)0x7fff001feb4a = t557;
    *(uint8_t*)0x7fff001feb49 = t558;
    *(uint64_t*)0x7fff001feb48 = v3123;

    // 0x181479706: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0xd;
    *(uint8_t*)0x7fff001fec66 = 0xcd;
    *(uint8_t*)0x7fff001fec65 = 0x74;
    *(uint8_t*)0x7fff001fec64 = 0x9f;
    *(uint8_t*)0x7fff001fec63 = 0x2d;
    *(uint8_t*)0x7fff001fec62 = 0xe6;
    *(uint8_t*)0x7fff001fec61 = 0x4f;
    *(uint64_t*)0x7fff001fec60 = v3142;

    // 0x181479712: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t559;
    *(uint8_t*)0x7fff001fed66 = t560;
    *(uint8_t*)0x7fff001fed65 = t561;
    *(uint8_t*)0x7fff001fed64 = t562;
    *(uint8_t*)0x7fff001fed63 = t563;
    *(uint8_t*)0x7fff001fed62 = t564;
    *(uint8_t*)0x7fff001fed61 = t565;
    *(uint64_t*)0x7fff001fed60 = v3155;

    // 0x18147971e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t566;
    *(uint8_t*)0x7fff001fecde = t567;
    *(uint8_t*)0x7fff001fecdd = t568;
    *(uint8_t*)0x7fff001fecdc = t569;
    *(uint8_t*)0x7fff001fecdb = t570;
    *(uint8_t*)0x7fff001fecda = t571;
    *(uint8_t*)0x7fff001fecd9 = t572;
    *(uint64_t*)0x7fff001fecd8 = v3168;

    // 0x18147972a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x7f;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xb6;
    *(uint64_t*)0x7fff001fec70 = v3181;

    // 0x181479736: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3194;

    // 0x181479742: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3207;

    // 0x18147974e: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3220;

    // 0x18147975a: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3233;

    // 0x18147976e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t573;
    *(uint8_t*)0x7fff001fecce = t574;
    *(uint8_t*)0x7fff001feccd = t575;
    *(uint8_t*)0x7fff001feccc = t576;
    *(uint8_t*)0x7fff001feccb = t577;
    *(uint8_t*)0x7fff001fecca = t578;
    *(uint8_t*)0x7fff001fecc9 = t579;
    *(uint64_t*)0x7fff001fecc8 = v3248;

    // 0x18147977d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3261;

    // 0x18147978c: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3274;

    // 0x18147979b: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t580;
    *(uint8_t*)0x7fff001febde = t581;
    *(uint8_t*)0x7fff001febdd = t582;
    *(uint8_t*)0x7fff001febdc = t583;
    *(uint8_t*)0x7fff001febdb = t584;
    *(uint8_t*)0x7fff001febda = t585;
    *(uint8_t*)0x7fff001febd9 = t586;
    *(uint64_t*)0x7fff001febd8 = v3287;

    // 0x1814797aa: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t587;
    *(uint8_t*)0x7fff001febc6 = t588;
    *(uint8_t*)0x7fff001febc5 = t589;
    *(uint8_t*)0x7fff001febc4 = t590;
    *(uint8_t*)0x7fff001febc3 = t591;
    *(uint8_t*)0x7fff001febc2 = t592;
    *(uint8_t*)0x7fff001febc1 = t593;
    *(uint64_t*)0x7fff001febc0 = v3300;

    // 0x1814797b9: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = t594;
    *(uint8_t*)0x7fff001febb6 = t595;
    *(uint8_t*)0x7fff001febb5 = t596;
    *(uint8_t*)0x7fff001febb4 = t597;
    *(uint8_t*)0x7fff001febb3 = t598;
    *(uint8_t*)0x7fff001febb2 = t599;
    *(uint8_t*)0x7fff001febb1 = t600;
    *(uint64_t*)0x7fff001febb0 = v3313;

    // 0x1814797c8: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v3326;

    // 0x1814797d7: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3339;

    // 0x1814797e6: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t601;
    *(uint8_t*)0x7fff001fecbe = t602;
    *(uint8_t*)0x7fff001fecbd = t603;
    *(uint8_t*)0x7fff001fecbc = t604;
    *(uint8_t*)0x7fff001fecbb = t605;
    *(uint8_t*)0x7fff001fecba = t606;
    *(uint8_t*)0x7fff001fecb9 = t607;
    *(uint64_t*)0x7fff001fecb8 = v3352;

    // 0x1814797f5: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3365;

    // 0x181479804: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v3378;

    // 0x181479813: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3391;

    // 0x181479822: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v3404;

    // 0x181479839: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v3419;

    // 0x181479848: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v3432;

    // 0x18147985d: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3447;

    // 0x18147986e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t608;
    *(uint8_t*)0x7fff001fed56 = t609;
    *(uint8_t*)0x7fff001fed55 = t610;
    *(uint8_t*)0x7fff001fed54 = t611;
    *(uint8_t*)0x7fff001fed53 = t612;
    *(uint8_t*)0x7fff001fed52 = t613;
    *(uint8_t*)0x7fff001fed51 = t614;
    *(uint64_t*)0x7fff001fed50 = v3246;

    // 0x18147987b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t615;
    *(uint8_t*)0x7fff001fedc6 = t616;
    *(uint8_t*)0x7fff001fedc5 = t617;
    *(uint8_t*)0x7fff001fedc4 = t618;
    *(uint8_t*)0x7fff001fedc3 = t619;
    *(uint8_t*)0x7fff001fedc2 = t620;
    *(uint8_t*)0x7fff001fedc1 = t621;
    *(uint64_t*)0x7fff001fedc0 = v3475;

    // 0x181479886: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v3495;

    // 0x181479891: cmp rax, 0x19
    *(bytes<0>*)<sym> = t629;

    // 0x181479895: adc ecx, 0
    *(bytes<0>*)<sym> = t630;

    // 0x1814798b9: mov qword ptr [rbp - 0x2b0], r15
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v3417;

    // 0x1814798c0: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3570;

    // 0x1814798d0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3600;

    // 0x1814798db: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3620;

    // 0x1814798e6: cmp r8, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x181479982: cmp r8, rax
    *(bytes<0>*)<sym> = 0x519e604eb9e2f518;

    // 0x181479989: mov dword ptr [rbp - 0x1a8], r14d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x18147999d: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v3566;

    // 0x1814799b4: mov dword ptr [rbp - 0x1c], r13d
    *(uint32_t*)0x7fff001fee14 = 0xd2735544;

    // 0x1814799d1: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3800;

    // 0x1814799e4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x984f46ff946403f1;

    // 0x181479a31: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x283811c6d71154ac;

    // 0x181479a42: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181479a4a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4077;

    // 0x181479a77: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4122;

    // 0x181479b03: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4294;

    // 0x181479b1a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181479b21: mov dword ptr [rbp - 0x19c], r8d
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint32_t*)0x7fff001fec94 = 0x1;

    // 0x181479b38: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v4237;

    // 0x181479b6b: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v4316;

    // 0x181479b7e: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181479b87: mov dword ptr [rbp - 0x148], ecx
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x181479bcf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181479bda: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x1;
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x181479be8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4556;

    // 0x181479c08: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t631;

    // 0x181479c10: adc edx, 0
    *(bytes<0>*)<sym> = t632;

    // 0x181479c1e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4627;

    // 0x181479c53: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4708;

    // 0x181479c72: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4746;

    // 0x181479c87: cmp r15, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = v4765;

    // 0x181479ce8: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x181479d2e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4962;

    // 0x181479d37: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x181479d47: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v4817;

    // 0x181479d7a: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v4913;

    // 0x181479d90: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5086;

    // 0x181479d9c: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x181479de2: mov dword ptr [rbp - 0x194], edi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x181479df8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5197;

    // 0x181479e0e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5228;

    // 0x181479e27: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t633;
    *(uint8_t*)0x7fff001fecfe = t634;
    *(uint8_t*)0x7fff001fecfd = t635;
    *(uint8_t*)0x7fff001fecfc = t636;
    *(uint8_t*)0x7fff001fecfb = t637;
    *(uint8_t*)0x7fff001fecfa = t638;
    *(uint8_t*)0x7fff001fecf9 = t639;
    *(uint64_t*)0x7fff001fecf8 = v5254;

    // 0x181479e4e: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v5274;

    // 0x181479e58: cmp rax, rdx
    *(bytes<0>*)<sym> = v5323;

    // 0x181479e5b: mov edi, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x181479e5e: adc edi, 0
    *(bytes<0>*)<sym> = t641;

    // 0x181479e61: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181479e65: adc edi, -1
    *(bytes<0>*)<sym> = t642;

    // 0x181479e78: mov r11d, edx
    *(bytes<0>*)<sym> = t643;

    // 0x181479e7e: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t644;
    *(uint8_t*)0x7fff001fee2e = t645;
    *(uint8_t*)0x7fff001fee2d = t646;
    *(uint8_t*)0x7fff001fee2c = t647;
    *(uint8_t*)0x7fff001fee2b = t648;
    *(uint8_t*)0x7fff001fee2a = t649;
    *(uint8_t*)0x7fff001fee29 = t650;
    *(uint64_t*)0x7fff001fee28 = v5386;

    // 0x181479e8f: shr r12d, 0x16
    *(bytes<0>*)<sym> = t651;

    // 0x181479e93: and r12d, 1
    *(bytes<0>*)<sym> = t652;

    // 0x181479eb7: mov eax, r14d
    *(bytes<0>*)<sym> = t653;

    // 0x181479ec4: mov ecx, edx
    *(bytes<0>*)<sym> = t654;

    // 0x181479efa: mov ecx, edx
    *(bytes<0>*)<sym> = t655;

    // 0x181479f3a: mov ecx, edx
    *(bytes<0>*)<sym> = t656;

    // 0x181479f7a: mov ecx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x181479fab: movzx eax, al
    *(bytes<0>*)<sym> = t658;
    *(bytes<0>*)<sym> = t659;

    // 0x181479fae: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = t660;
    *(uint8_t*)0x7fff001febe6 = t661;
    *(uint8_t*)0x7fff001febe5 = t662;
    *(uint8_t*)0x7fff001febe4 = t663;
    *(uint8_t*)0x7fff001febe3 = t664;
    *(uint8_t*)0x7fff001febe2 = t665;
    *(uint8_t*)0x7fff001febe1 = t666;
    *(uint64_t*)0x7fff001febe0 = v5794;

    // 0x181479fb5: shl eax, 4
    *(bytes<0>*)<sym> = t667;

    // 0x181479fcc: cmp rax, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t668;

    // 0x181479fd4: adc edx, 0
    *(bytes<0>*)<sym> = t669;

    // 0x18147a065: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5994;

    // 0x18147a082: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v6041;

    // 0x18147a093: cmp rcx, rax
    *(bytes<0>*)<sym> = v6068;

    // 0x18147a09a: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18147a126: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v6261;

    // 0x18147a131: mov dword ptr [rbp - 0x190], r11d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x1;
    *(uint32_t*)0x7fff001feca0 = 0x1;

    // 0x18147a145: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v6122;

    // 0x18147a174: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6250;

    // 0x18147a187: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v6383;

    // 0x18147a194: mov dword ptr [rbp - 0x18c], ecx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint32_t*)0x7fff001feca4 = 0x1;

    // 0x18147a1df: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6485;

    // 0x18147a1ee: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x1;
    *(uint32_t*)0x7fff001feca8 = 0x1;

    // 0x18147a1f6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6514;

    // 0x18147a237: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v6603;

    // 0x18147a277: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v6685;

    // 0x18147a2a0: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6549;

    // 0x18147a2ba: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = 0x97;
    *(uint8_t*)0x7fff001fec26 = 0x5e;
    *(uint8_t*)0x7fff001fec25 = 0x77;
    *(uint8_t*)0x7fff001fec24 = 0x9d;
    *(uint8_t*)0x7fff001fec23 = 0x8b;
    *(uint8_t*)0x7fff001fec22 = 0x90;
    *(uint8_t*)0x7fff001fec21 = 0x7b;
    *(uint64_t*)0x7fff001fec20 = v6776;

    // 0x18147a2f8: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0xef;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xb0;
    *(uint8_t*)0x7fff001fec2c = 0xf8;
    *(uint8_t*)0x7fff001fec2b = 0xb0;
    *(uint8_t*)0x7fff001fec2a = 0x21;
    *(uint8_t*)0x7fff001fec29 = 0xe6;
    *(uint64_t*)0x7fff001fec28 = v6864;

    // 0x18147a320: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6904;

    // 0x18147a339: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6934;

    // 0x18147a372: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5948;

    // 0x18147a37c: cmp rcx, 1
    *(bytes<0>*)<sym> = t670;

    // 0x18147a380: adc edi, -1
    *(bytes<0>*)<sym> = t671;

    // 0x18147a383: sub edi, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t672;

    // 0x18147a38c: cmp rax, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x18147a38f: adc edi, 0
    *(bytes<0>*)<sym> = t674;

    // 0x18147a39c: shr r12d, 0x16
    *(bytes<0>*)<sym> = t675;

    // 0x18147a3a0: and r12d, 1
    *(bytes<0>*)<sym> = t676;

    // 0x18147a3af: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t677;
    *(uint8_t*)0x7fff001fee2e = t678;
    *(uint8_t*)0x7fff001fee2d = t679;
    *(uint8_t*)0x7fff001fee2c = t680;
    *(uint8_t*)0x7fff001fee2b = t681;
    *(uint8_t*)0x7fff001fee2a = t682;
    *(uint8_t*)0x7fff001fee29 = t683;
    *(uint64_t*)0x7fff001fee28 = v7108;

    // 0x18147a3e1: mov ecx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x18147a410: mov ecx, r10d
    *(bytes<0>*)<sym> = t685;

    // 0x18147a447: mov ecx, esi
    *(bytes<0>*)<sym> = t686;

    // 0x18147a490: mov ecx, r9d
    *(bytes<0>*)<sym> = t687;

    // 0x18147a4de: mov qword ptr [rbp - 0x200], r11
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v7482;

    // 0x18147a4e5: mov ecx, r11d
    *(bytes<0>*)<sym> = t688;

    // 0x18147a4f6: movzx ecx, al
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x18147a50d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7547;

    // 0x18147a553: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7623;

    // 0x18147a591: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v7693;

    // 0x18147a5e9: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v7782;

    // 0x18147a686: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = 0x7b;
    *(uint8_t*)0x7fff001fec0e = 0xf9;
    *(uint8_t*)0x7fff001fec0d = 0x68;
    *(uint8_t*)0x7fff001fec0c = 0x8c;
    *(uint8_t*)0x7fff001fec0b = 0xe8;
    *(uint8_t*)0x7fff001fec0a = 0x6d;
    *(uint8_t*)0x7fff001fec09 = 0x3b;
    *(uint64_t*)0x7fff001fec08 = v7929;

    // 0x18147a712: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8107;

    // 0x18147a721: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v8124;

    // 0x18147a733: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8141;

    // 0x18147a73e: mov qword ptr [rbp - 0x218], r12
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v8156;

    // 0x18147a749: mov qword ptr [rbp - 0x220], r15
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8171;

    // 0x18147a75f: mov dword ptr [rbp - 0x184], edx
    *(uint8_t*)0x7fff001fecaf = 0x1b;
    *(uint8_t*)0x7fff001fecae = 0x72;
    *(uint8_t*)0x7fff001fecad = 0xd2;
    *(uint8_t*)0x7fff001fecac = 0xe8;
    *(uint32_t*)0x7fff001fecac = 0x1b72d2e8;

    // 0x18147a769: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v8210;

    // 0x18147a776: mov qword ptr [rbp - 0x138], r10
    *(uint64_t*)0x7fff001fecf8 = v8227;

    // 0x18147a799: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xec1fbc7041ff09f4;

    // 0x18147a7a2: mov dword ptr [rbp - 0x180], edx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18147a7e7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3d254d17508426d4;

    // 0x18147a7f0: mov dword ptr [rbp - 0x17c], ecx
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x18147a84e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3e69b53a5f2f217a;

    // 0x18147a865: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v8476;

    // 0x18147a880: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v8493;

    // 0x18147a88c: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18147a8e3: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v8578;

    // 0x18147a8ec: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8598;

    // 0x18147a96b: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v8727;

    // 0x18147a9ba: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v8820;

    // 0x18147a9ca: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8847;

    // 0x18147aa40: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v8986;

    // 0x18147aa4d: movzx r12d, byte ptr [rbp - 0x200]
    *(bytes<0>*)<sym> = t691;

    // 0x18147aa62: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9019;

    // 0x18147aab6: mov qword ptr [rbp - 0x118], r13
    *(uint64_t*)0x7fff001fed18 = v9160;

    // 0x18147aad5: cmp rax, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v9191;

    // 0x18147aaed: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9223;

    // 0x18147ab21: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v9265;

    // 0x18147ab33: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v8866;

    // 0x18147ab41: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9324;

    // 0x18147ab4c: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t692;
    *(uint8_t*)0x7fff001fed26 = t693;
    *(uint8_t*)0x7fff001fed25 = t694;
    *(uint8_t*)0x7fff001fed24 = t695;
    *(uint8_t*)0x7fff001fed23 = t696;
    *(uint8_t*)0x7fff001fed22 = t697;
    *(uint8_t*)0x7fff001fed21 = t698;
    *(uint64_t*)0x7fff001fed20 = v9346;

    // 0x18147ab7d: movzx r9d, cl
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x18147ab81: and r9d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x18147ab9b: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v9436;

    // 0x18147abf1: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t702;
    *(uint8_t*)0x7fff001fed86 = t703;
    *(uint8_t*)0x7fff001fed85 = t704;
    *(uint8_t*)0x7fff001fed84 = t705;
    *(uint8_t*)0x7fff001fed83 = t706;
    *(uint8_t*)0x7fff001fed82 = t707;
    *(uint8_t*)0x7fff001fed81 = t708;
    *(uint64_t*)0x7fff001fed80 = v9507;

    // 0x18147abfb: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v9263;

    // 0x18147ac06: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t709;
    *(uint8_t*)0x7fff001fecde = t710;
    *(uint8_t*)0x7fff001fecdd = t711;
    *(uint8_t*)0x7fff001fecdc = t712;
    *(uint8_t*)0x7fff001fecdb = t713;
    *(uint8_t*)0x7fff001fecda = t714;
    *(uint8_t*)0x7fff001fecd9 = t715;
    *(uint64_t*)0x7fff001fecd8 = v9542;

    // 0x18147ac30: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9588;

    // 0x18147ac6c: mov dword ptr [rbp - 0x64], edx
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x18147ac91: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v9703;

    // 0x18147ac9d: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v9728;

    // 0x18147acc1: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v9786;

    // 0x18147ad20: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9906;

    // 0x18147ad27: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v9925;

    // 0x18147ad35: movups xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x18147adac: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10090;

    // 0x18147adc8: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t716;
    *(uint8_t*)0x7fff001fecce = t717;
    *(uint8_t*)0x7fff001feccd = t718;
    *(uint8_t*)0x7fff001feccc = t719;
    *(uint8_t*)0x7fff001feccb = t720;
    *(uint8_t*)0x7fff001fecca = t721;
    *(uint8_t*)0x7fff001fecc9 = t722;
    *(uint64_t*)0x7fff001fecc8 = v10130;

    // 0x18147ae00: mov qword ptr [r8 + r15], rax
    *(uint8_t*)0x7fff001fec47 = 0x7b;
    *(uint8_t*)0x7fff001fec46 = 0xfb;
    *(uint8_t*)0x7fff001fec45 = 0x98;
    *(uint8_t*)0x7fff001fec44 = 0x8d;
    *(uint64_t*)0x7fff001fec40 = v10175;

    // 0x18147ae04: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v9760;

    // 0x18147ae36: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v10243;

    // 0x18147ae47: mov dword ptr [rax + r15], edx
    *(uint8_t*)0x7fff001fec43 = 0xd2;
    *(uint8_t*)0x7fff001fec42 = 0x73;
    *(uint8_t*)0x7fff001fec41 = 0x55;
    *(uint32_t*)0x7fff001fec40 = 0xd2735544;

    // 0x18147afbd: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fee40 = v10592;

    // 0x18147afc7: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t723;
    *(uint8_t*)0x7fff001fee4e = t724;
    *(uint8_t*)0x7fff001fee4d = t725;
    *(uint8_t*)0x7fff001fee4c = t726;
    *(uint8_t*)0x7fff001fee4b = t727;
    *(uint8_t*)0x7fff001fee4a = t728;
    *(uint8_t*)0x7fff001fee49 = t729;
    *(uint64_t*)0x7fff001fee48 = v10605;

    // 0x18147afd2: mov qword ptr [r10 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t730;
    *(uint8_t*)0x7fff001fee7e = t731;
    *(uint8_t*)0x7fff001fee7d = t732;
    *(uint8_t*)0x7fff001fee7c = t733;
    *(uint8_t*)0x7fff001fee7b = t734;
    *(uint8_t*)0x7fff001fee7a = t735;
    *(uint8_t*)0x7fff001fee79 = t736;
    *(uint64_t*)0x7fff001fee78 = v10618;

    // 0x18147afd6: mov qword ptr [r10 + 0x60], r11
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9805;

    // 0x18147afe1: mov qword ptr [r10 + 0x58], rdi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v10642;

    // 0x18147afec: mov qword ptr [r10 + 0x70], rdi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v10655;

    // 0x18147aff4: mov qword ptr [r10 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10668;

    // 0x18147aff8: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t737;
    *(uint8_t*)0x7fff001feebe = t738;
    *(uint8_t*)0x7fff001feebd = t739;
    *(uint8_t*)0x7fff001feebc = t740;
    *(uint8_t*)0x7fff001feebb = t741;
    *(uint8_t*)0x7fff001feeba = t742;
    *(uint8_t*)0x7fff001feeb9 = t743;
    *(uint64_t*)0x7fff001feeb8 = v10069;

    // 0x18147b003: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t744;
    *(uint8_t*)0x7fff001feec6 = t745;
    *(uint8_t*)0x7fff001feec5 = t746;
    *(uint8_t*)0x7fff001feec4 = t747;
    *(uint8_t*)0x7fff001feec3 = t748;
    *(uint8_t*)0x7fff001feec2 = t749;
    *(uint8_t*)0x7fff001feec1 = t750;
    *(uint64_t*)0x7fff001feec0 = v10692;

    // 0x18147b011: mov qword ptr [r10 + 0x98], rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v10705;

    // 0x18147b018: mov qword ptr [r10 + 0x90], r8
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10235;

    // 0x18147b01f: mov qword ptr [r10 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v10396;

    // 0x18147b026: mov qword ptr [r10 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t751;
    *(uint8_t*)0x7fff001feefe = t752;
    *(uint8_t*)0x7fff001feefd = t753;
    *(uint8_t*)0x7fff001feefc = t754;
    *(uint8_t*)0x7fff001feefb = t755;
    *(uint8_t*)0x7fff001feefa = t756;
    *(uint8_t*)0x7fff001feef9 = t757;
    *(uint64_t*)0x7fff001feef8 = v10458;

    // 0x18147b02d: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t758;
    *(uint8_t*)0x7fff001fef0e = t759;
    *(uint8_t*)0x7fff001fef0d = t760;
    *(uint8_t*)0x7fff001fef0c = t761;
    *(uint8_t*)0x7fff001fef0b = t762;
    *(uint8_t*)0x7fff001fef0a = t763;
    *(uint8_t*)0x7fff001fef09 = t764;
    *(uint64_t*)0x7fff001fef08 = v10482;

    // 0x18147b034: mov qword ptr [r10 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t765;
    *(uint8_t*)0x7fff001fef36 = t766;
    *(uint8_t*)0x7fff001fef35 = t767;
    *(uint8_t*)0x7fff001fef34 = t768;
    *(uint8_t*)0x7fff001fef33 = t769;
    *(uint8_t*)0x7fff001fef32 = t770;
    *(uint8_t*)0x7fff001fef31 = t771;
    *(uint64_t*)0x7fff001fef30 = v10502;

    // 0x18147b03b: mov qword ptr [r10 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10540;

    // 0x18147b060: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t772;
    *(uint8_t*)0x7fff001fef66 = t773;
    *(uint8_t*)0x7fff001fef65 = t774;
    *(uint8_t*)0x7fff001fef64 = t775;
    *(uint8_t*)0x7fff001fef63 = t776;
    *(uint8_t*)0x7fff001fef62 = t777;
    *(uint8_t*)0x7fff001fef61 = t778;
    *(uint64_t*)0x7fff001fef60 = v10817;

    // 0x18147b0e4: mov qword ptr [r10 + 0x130], rbx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v10937;

    // 0x18147b0eb: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10929;

    // 0x18147b156: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t779;
    *(uint8_t*)0x7fff001fecbe = t780;
    *(uint8_t*)0x7fff001fecbd = t781;
    *(uint8_t*)0x7fff001fecbc = t782;
    *(uint8_t*)0x7fff001fecbb = t783;
    *(uint8_t*)0x7fff001fecba = t784;
    *(uint8_t*)0x7fff001fecb9 = t785;
    *(uint64_t*)0x7fff001fecb8 = v11059;

    // 0x18147b174: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11084;

    // 0x18147b29d: mov qword ptr [r10 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t786;
    *(uint8_t*)0x7fff001fef7e = t787;
    *(uint8_t*)0x7fff001fef7d = t788;
    *(uint8_t*)0x7fff001fef7c = t789;
    *(uint8_t*)0x7fff001fef7b = t790;
    *(uint8_t*)0x7fff001fef7a = t791;
    *(uint8_t*)0x7fff001fef79 = t792;
    *(uint64_t*)0x7fff001fef78 = v11417;

    // 0x18147b2a4: mov qword ptr [r10 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v11407;

    // 0x18147b2e7: mov qword ptr [r10 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v11399;

    // 0x18147b322: mov qword ptr [r10 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v11550;

    // 0x18147b329: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11540;

    // 0x18147b3f1: mov qword ptr [r10 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v11789;

    // 0x18147b419: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t793;
    *(uint8_t*)0x7fff001fedee = t794;
    *(uint8_t*)0x7fff001feded = t795;
    *(uint8_t*)0x7fff001fedec = t796;
    *(uint8_t*)0x7fff001fedeb = t797;
    *(uint8_t*)0x7fff001fedea = t798;
    *(uint8_t*)0x7fff001fede9 = t799;
    *(uint64_t*)0x7fff001fede8 = v11820;

    // 0x18147b53b: mov qword ptr [rsi + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t800;
    *(uint8_t*)0x7fff001fefbe = t801;
    *(uint8_t*)0x7fff001fefbd = t802;
    *(uint8_t*)0x7fff001fefbc = t803;
    *(uint8_t*)0x7fff001fefbb = t804;
    *(uint8_t*)0x7fff001fefba = t805;
    *(uint8_t*)0x7fff001fefb9 = t806;
    *(uint64_t*)0x7fff001fefb8 = v12118;

    // 0x18147b55f: mov qword ptr [rsi + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v12174;

    // 0x18147b566: mov qword ptr [rsi + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v12166;

    // 0x18147b59c: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18147b5c2: mov dword ptr [rbp - 0x68], r14d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18147b650: mov dword ptr [r14 + 0x198], r10d
    *(uint32_t*)0x7fff001fefd8 = 0x631dbd9d;

    // 0x18147b6d3: mov dword ptr [r14 + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0xd154e1fa;

    // 0x18147b6ed: mov dword ptr [r14 + 0x1a0], edi
    *(uint32_t*)0x7fff001fefe0 = 0xe90f95ab;

    // 0x180af4302: push rbp
    *(uint8_t*)0x7fff001fee37 = t807;
    *(uint8_t*)0x7fff001fee36 = t808;
    *(uint8_t*)0x7fff001fee35 = t809;
    *(uint8_t*)0x7fff001fee34 = t810;
    *(uint8_t*)0x7fff001fee33 = t811;
    *(uint8_t*)0x7fff001fee32 = t812;
    *(uint8_t*)0x7fff001fee31 = t813;
    *(uint64_t*)0x7fff001fee30 = v12982;

    // 0x180af4315: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v13009;

    // 0x180af4342: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x167dbd6cd22bb397;

    // 0x180af4348: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13052;

    // 0x180af4358: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x167dbd6cd22bb398;

    // 0x180af436b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13088;

    // 0x180af4386: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v13084;

    // 0x180af4390: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v13150;

    // 0x180af439e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xff5db5d74a600b2d;

    // 0x180af43af: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xff5db5d74a600b2e;

    // 0x180af43c0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa219cd068f24eb0;

    // 0x180af4478: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v13327;

    // 0x180af44d8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4c172dcd1ad3dfe7;

    // 0x180af4514: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v13605;

    // 0x180af451f: mov ecx, eax
    *(bytes<0>*)<sym> = t814;

    // 0x180af454e: mov ecx, eax
    *(bytes<0>*)<sym> = t815;

    // 0x180af456a: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t816;
    *(uint8_t*)0x7fff001feda6 = t817;
    *(uint8_t*)0x7fff001feda5 = t818;
    *(uint8_t*)0x7fff001feda4 = t819;
    *(uint8_t*)0x7fff001feda3 = t820;
    *(uint8_t*)0x7fff001feda2 = t821;
    *(uint8_t*)0x7fff001feda1 = t822;
    *(uint64_t*)0x7fff001feda0 = v13562;

    // 0x180af457b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xa4;

    // 0x180af4597: mov ecx, eax
    *(bytes<0>*)<sym> = t823;

    // 0x180af45a6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t824;
    *(uint8_t*)0x7fff001fed6e = t825;
    *(uint8_t*)0x7fff001fed6d = t826;
    *(uint8_t*)0x7fff001fed6c = t827;
    *(uint8_t*)0x7fff001fed6b = t828;
    *(uint8_t*)0x7fff001fed6a = t829;
    *(uint8_t*)0x7fff001fed69 = t830;
    *(uint64_t*)0x7fff001fed68 = v13675;

    // 0x180af45e3: mov ecx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x180af4603: cmp r8, rax
    *(bytes<0>*)<sym> = t832;

    // 0x180af4626: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v13577;

    // 0x180af463b: movzx ecx, bl
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x180af463e: and esi, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x180af4640: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t836;
    *(uint8_t*)0x7fff001fed86 = t837;
    *(uint8_t*)0x7fff001fed85 = t838;
    *(uint8_t*)0x7fff001fed84 = t839;
    *(uint8_t*)0x7fff001fed83 = t840;
    *(uint8_t*)0x7fff001fed82 = t841;
    *(uint8_t*)0x7fff001fed81 = t842;
    *(uint64_t*)0x7fff001fed80 = v13986;

    // 0x180af468c: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13022;

    // 0x180af46e4: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v12972;

    // 0x180af4728: mov ecx, eax
    *(bytes<0>*)<sym> = t843;

    // 0x180af4772: mov ecx, eax
    *(bytes<0>*)<sym> = t844;

    // 0x180af47a1: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x7c;

    // 0x180af47bc: mov ecx, eax
    *(bytes<0>*)<sym> = t845;

    // 0x180af47cb: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t846;
    *(uint8_t*)0x7fff001fecfe = t847;
    *(uint8_t*)0x7fff001fecfd = t848;
    *(uint8_t*)0x7fff001fecfc = t849;
    *(uint8_t*)0x7fff001fecfb = t850;
    *(uint8_t*)0x7fff001fecfa = t851;
    *(uint8_t*)0x7fff001fecf9 = t852;
    *(uint64_t*)0x7fff001fecf8 = v14368;

    // 0x180af47ef: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v14114;

    // 0x180af4827: mov ecx, eax
    *(bytes<0>*)<sym> = t853;

    // 0x180af4847: cmp r15, rax
    *(bytes<0>*)<sym> = t854;

    // 0x180af4874: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14619;

    // 0x180af48df: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v14699;

    // 0x180af48f3: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14722;

    // 0x180af490a: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14743;

    // 0x180af491e: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14766;

    // 0x180af4932: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14787;

    // 0x180af4946: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v14808;

    // 0x180af495c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x40d1fff0fbafeecc;

    // 0x180af4963: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14851;

    // 0x180af4984: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14884;

    // 0x180af499f: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14913;

    // 0x180af49b5: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14944;

    // 0x180af49c2: mov r11d, edi
    *(bytes<0>*)<sym> = t855;

    // 0x180af49cd: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14978;

    // 0x180af49d7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14996;

    // 0x180af49de: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15009;

    // 0x180af49f3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15036;

    // 0x180af4a31: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15095;

    // 0x180af4a4b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v15116;

    // 0x180af4a55: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x25;
    *(uint8_t*)0x7fff001fede6 = 0xca;
    *(uint8_t*)0x7fff001fede5 = 0x5c;
    *(uint8_t*)0x7fff001fede4 = 0x7e;
    *(uint8_t*)0x7fff001fede3 = 0xfa;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0xe6;
    *(uint64_t*)0x7fff001fede0 = v15135;

    // 0x180af4a5d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15148;

    // 0x180af4a68: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t856;
    *(uint8_t*)0x7fff001fed26 = t857;
    *(uint8_t*)0x7fff001fed25 = t858;
    *(uint8_t*)0x7fff001fed24 = t859;
    *(uint8_t*)0x7fff001fed23 = t860;
    *(uint8_t*)0x7fff001fed22 = t861;
    *(uint8_t*)0x7fff001fed21 = t862;
    *(uint64_t*)0x7fff001fed20 = v15161;

    // 0x180af4a73: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t863;
    *(uint8_t*)0x7fff001fed16 = t864;
    *(uint8_t*)0x7fff001fed15 = t865;
    *(uint8_t*)0x7fff001fed14 = t866;
    *(uint8_t*)0x7fff001fed13 = t867;
    *(uint8_t*)0x7fff001fed12 = t868;
    *(uint8_t*)0x7fff001fed11 = t869;
    *(uint64_t*)0x7fff001fed10 = v15174;

    // 0x180af4a81: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t870;
    *(uint8_t*)0x7fff001fed0e = t871;
    *(uint8_t*)0x7fff001fed0d = t872;
    *(uint8_t*)0x7fff001fed0c = t873;
    *(uint8_t*)0x7fff001fed0b = t874;
    *(uint8_t*)0x7fff001fed0a = t875;
    *(uint8_t*)0x7fff001fed09 = t876;
    *(uint64_t*)0x7fff001fed08 = v15187;

    // 0x180af4a96: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t877;
    *(uint8_t*)0x7fff001fecf6 = t878;
    *(uint8_t*)0x7fff001fecf5 = t879;
    *(uint8_t*)0x7fff001fecf4 = t880;
    *(uint8_t*)0x7fff001fecf3 = t881;
    *(uint8_t*)0x7fff001fecf2 = t882;
    *(uint8_t*)0x7fff001fecf1 = t883;
    *(uint64_t*)0x7fff001fecf0 = v15202;

    // 0x180af4aa4: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t884;
    *(uint8_t*)0x7fff001fed2e = t885;
    *(uint8_t*)0x7fff001fed2d = t886;
    *(uint8_t*)0x7fff001fed2c = t887;
    *(uint8_t*)0x7fff001fed2b = t888;
    *(uint8_t*)0x7fff001fed2a = t889;
    *(uint8_t*)0x7fff001fed29 = t890;
    *(uint64_t*)0x7fff001fed28 = v15215;

    // 0x180af4ab2: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15228;

    // 0x180af4ac0: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15241;

    // 0x180af4aeb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15264;

    // 0x180af4af3: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15277;

    // 0x180af4afe: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v15292;

    // 0x180af4b09: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15307;

    // 0x180af4b29: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xa219cd068f24eaf;

    // 0x180af4b30: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15350;

    // 0x180af4b88: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint64_t*)0x7fff001ff2e8 = v15429;

    // 0x180af4bb6: mov eax, r10d
    *(bytes<0>*)<sym> = t891;

    // 0x180af4bb9: and eax, 0x37dc3b
    *(bytes<0>*)<sym> = t892;

    // 0x180af4bc1: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t893;

    // 0x180af4bc9: lea edx, [r10 + rcx]
    *(bytes<0>*)<sym> = t894;

    // 0x180af4bd2: and edx, esi
    *(bytes<0>*)<sym> = t895;

    // 0x180af4bd4: neg eax
    *(bytes<0>*)<sym> = t896;

    // 0x180af4bd6: lea r12d, [r10 + rax]
    *(bytes<0>*)<sym> = t897;

    // 0x180af4bda: add r12d, 0x77dc3b
    *(bytes<0>*)<sym> = t898;

    // 0x180af4be1: and r12d, esi
    *(bytes<0>*)<sym> = t899;

    // 0x180af4bf2: and edi, 0x8e143
    *(bytes<0>*)<sym> = t900;

    // 0x180af4bfa: cmp edx, ecx
    *(bytes<0>*)<sym> = t901;

    // 0x180af4c01: cmp r12d, edx
    *(bytes<0>*)<sym> = t902;

    // 0x180af4c07: add r14d, eax
    *(bytes<0>*)<sym> = t903;

    // 0x180af4c10: lea ecx, [r14 + r8]
    *(bytes<0>*)<sym> = t904;

    // 0x180af4c17: and r15d, esi
    *(bytes<0>*)<sym> = t905;

    // 0x180af4c1a: sub ecx, edi
    *(bytes<0>*)<sym> = t906;

    // 0x180af4c1c: sub ecx, ebx
    *(bytes<0>*)<sym> = t907;

    // 0x180af4c20: and edx, esi
    *(bytes<0>*)<sym> = t908;

    // 0x180af4c34: and r10d, 0x1d734
    *(bytes<0>*)<sym> = t909;

    // 0x180af4c3e: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = t910;

    // 0x180af4c49: and r12d, eax
    *(bytes<0>*)<sym> = t911;

    // 0x180af4c4e: cmp r15d, r8d
    *(bytes<0>*)<sym> = t912;

    // 0x180af4c54: or eax, r12d
    *(bytes<0>*)<sym> = t913;

    // 0x180af4c5a: add edi, ebx
    *(bytes<0>*)<sym> = t914;

    // 0x180af4c60: and r8d, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x180af4c65: cmp edx, r15d
    *(bytes<0>*)<sym> = t916;

    // 0x180af4c6c: or edi, r8d
    *(bytes<0>*)<sym> = t917;

    // 0x180af4c6f: or edi, r10d
    *(bytes<0>*)<sym> = t918;

    // 0x180af4c72: add eax, esi
    *(bytes<0>*)<sym> = t919;

    // 0x180af4c74: sub eax, edi
    *(bytes<0>*)<sym> = t920;

    // 0x180af4c83: add eax, 0x2eb9a
    *(bytes<0>*)<sym> = t921;

    // 0x180af4c92: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t922;
    *(uint8_t*)0x7fff001fedd6 = t923;
    *(uint8_t*)0x7fff001fedd5 = t924;
    *(uint8_t*)0x7fff001fedd4 = t925;
    *(uint8_t*)0x7fff001fedd3 = t926;
    *(uint8_t*)0x7fff001fedd2 = t927;
    *(uint8_t*)0x7fff001fedd1 = t928;
    *(uint64_t*)0x7fff001fedd0 = v15865;

    // 0x180af4cc4: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001ff1df = t929;
    *(uint8_t*)0x7fff001ff1de = t930;
    *(uint8_t*)0x7fff001ff1dd = t931;
    *(uint8_t*)0x7fff001ff1dc = t932;
    *(uint8_t*)0x7fff001ff1db = t933;
    *(uint8_t*)0x7fff001ff1da = t934;
    *(uint8_t*)0x7fff001ff1d9 = t935;
    *(uint64_t*)0x7fff001ff1d8 = v15872;

    // 0x180af4d18: mov ecx, r10d
    *(bytes<0>*)<sym> = t936;

    // 0x180af4d38: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16043;

    // 0x180af4d9e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16137;

    // 0x180af4daf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t937;
    *(uint8_t*)0x7fff001fee16 = t938;
    *(uint8_t*)0x7fff001fee15 = t939;
    *(uint8_t*)0x7fff001fee14 = t940;
    *(uint8_t*)0x7fff001fee13 = t941;
    *(uint8_t*)0x7fff001fee12 = t942;
    *(uint8_t*)0x7fff001fee11 = t943;
    *(uint64_t*)0x7fff001fee10 = v16154;

    // 0x180af4e06: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x92;
    *(uint8_t*)0x7fff001fedce = 0xdb;
    *(uint8_t*)0x7fff001fedcd = 0x85;
    *(uint8_t*)0x7fff001fedcc = 0x18;
    *(uint8_t*)0x7fff001fedcb = 0x49;
    *(uint8_t*)0x7fff001fedca = 0xb7;
    *(uint8_t*)0x7fff001fedc9 = 0x6d;
    *(uint64_t*)0x7fff001fedc8 = v16260;

    // 0x180af4e59: mov ecx, r8d
    *(bytes<0>*)<sym> = t944;

    // 0x180af4ecc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t945;
    *(uint8_t*)0x7fff001fedbe = t946;
    *(uint8_t*)0x7fff001fedbd = t947;
    *(uint8_t*)0x7fff001fedbc = t948;
    *(uint8_t*)0x7fff001fedbb = t949;
    *(uint8_t*)0x7fff001fedba = t950;
    *(uint8_t*)0x7fff001fedb9 = t951;
    *(uint64_t*)0x7fff001fedb8 = v16487;

    // 0x180af4f29: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t952;
    *(uint8_t*)0x7fff001fee46 = t953;
    *(uint8_t*)0x7fff001fee45 = t954;
    *(uint8_t*)0x7fff001fee44 = t955;
    *(uint8_t*)0x7fff001fee43 = t956;
    *(uint8_t*)0x7fff001fee42 = t957;
    *(uint8_t*)0x7fff001fee41 = t958;
    *(uint64_t*)0x7fff001fee40 = v16495;

    // 0x180af4f2c: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf2;
    *(uint64_t*)0x7fff001fee48 = v16589;

    // 0x180af4f56: mov qword ptr [r8 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v16644;

    // 0x180af4f5a: mov qword ptr [r8 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v16631;

    // 0x180af4fc5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t959;
    *(uint8_t*)0x7fff001fee26 = t960;
    *(uint8_t*)0x7fff001fee25 = t961;
    *(uint8_t*)0x7fff001fee24 = t962;
    *(uint8_t*)0x7fff001fee23 = t963;
    *(uint8_t*)0x7fff001fee22 = t964;
    *(uint8_t*)0x7fff001fee21 = t965;
    *(uint64_t*)0x7fff001fee20 = v16769;

    // 0x180af4fcc: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t966;
    *(uint8_t*)0x7fff001fee1e = t967;
    *(uint8_t*)0x7fff001fee1d = t968;
    *(uint8_t*)0x7fff001fee1c = t969;
    *(uint8_t*)0x7fff001fee1b = t970;
    *(uint8_t*)0x7fff001fee1a = t971;
    *(uint8_t*)0x7fff001fee19 = t972;
    *(uint64_t*)0x7fff001fee18 = v16788;

    // 0x180af4ff0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xc;
    *(uint8_t*)0x7fff001fedf6 = 0xed;
    *(uint8_t*)0x7fff001fedf5 = 0x63;
    *(uint8_t*)0x7fff001fedf4 = 0xee;
    *(uint8_t*)0x7fff001fedf3 = 0x99;
    *(uint8_t*)0x7fff001fedf2 = 0x5d;
    *(uint8_t*)0x7fff001fedf1 = 0x8c;
    *(uint64_t*)0x7fff001fedf0 = v16832;

    // 0x180af5025: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t973;
    *(uint8_t*)0x7fff001fee0e = t974;
    *(uint8_t*)0x7fff001fee0d = t975;
    *(uint8_t*)0x7fff001fee0c = t976;
    *(uint8_t*)0x7fff001fee0b = t977;
    *(uint8_t*)0x7fff001fee0a = t978;
    *(uint8_t*)0x7fff001fee09 = t979;
    *(uint64_t*)0x7fff001fee08 = v16902;

    // 0x180af5062: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t980;
    *(uint8_t*)0x7fff001fee16 = t981;
    *(uint8_t*)0x7fff001fee15 = t982;
    *(uint8_t*)0x7fff001fee14 = t983;
    *(uint8_t*)0x7fff001fee13 = t984;
    *(uint8_t*)0x7fff001fee12 = t985;
    *(uint8_t*)0x7fff001fee11 = t986;
    *(uint64_t*)0x7fff001fee10 = v16951;

    // 0x180af508b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t987;
    *(uint8_t*)0x7fff001fedfe = t988;
    *(uint8_t*)0x7fff001fedfd = t989;
    *(uint8_t*)0x7fff001fedfc = t990;
    *(uint8_t*)0x7fff001fedfb = t991;
    *(uint8_t*)0x7fff001fedfa = t992;
    *(uint8_t*)0x7fff001fedf9 = t993;
    *(uint64_t*)0x7fff001fedf8 = v16998;

    // 0x180af50a1: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17026;

    // 0x180af511b: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t994;
    *(uint8_t*)0x7fff001fee7e = t995;
    *(uint8_t*)0x7fff001fee7d = t996;
    *(uint8_t*)0x7fff001fee7c = t997;
    *(uint8_t*)0x7fff001fee7b = t998;
    *(uint8_t*)0x7fff001fee7a = t999;
    *(uint8_t*)0x7fff001fee79 = t1000;
    *(uint64_t*)0x7fff001fee78 = v17197;

    // 0x180af512a: mov qword ptr [r10 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t1001;
    *(uint8_t*)0x7fff001feebe = t1002;
    *(uint8_t*)0x7fff001feebd = t1003;
    *(uint8_t*)0x7fff001feebc = t1004;
    *(uint8_t*)0x7fff001feebb = t1005;
    *(uint8_t*)0x7fff001feeba = t1006;
    *(uint8_t*)0x7fff001feeb9 = t1007;
    *(uint64_t*)0x7fff001feeb8 = v17228;

    // 0x180af5145: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1008;
    *(uint8_t*)0x7fff001feec6 = t1009;
    *(uint8_t*)0x7fff001feec5 = t1010;
    *(uint8_t*)0x7fff001feec4 = t1011;
    *(uint8_t*)0x7fff001feec3 = t1012;
    *(uint8_t*)0x7fff001feec2 = t1013;
    *(uint8_t*)0x7fff001feec1 = t1014;
    *(uint64_t*)0x7fff001feec0 = v17273;

    // 0x180af5180: mov qword ptr [r10 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t1015;
    *(uint8_t*)0x7fff001fef0e = t1016;
    *(uint8_t*)0x7fff001fef0d = t1017;
    *(uint8_t*)0x7fff001fef0c = t1018;
    *(uint8_t*)0x7fff001fef0b = t1019;
    *(uint8_t*)0x7fff001fef0a = t1020;
    *(uint8_t*)0x7fff001fef09 = t1021;
    *(uint64_t*)0x7fff001fef08 = v17342;

    // 0x180af51ad: mov qword ptr [r10 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v17371;

    // 0x180af51b4: mov qword ptr [r10 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v17384;

    // 0x180af51bf: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v17414;

    // 0x180af51e9: mov qword ptr [r10 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v17450;

    // 0x180af51f0: mov qword ptr [r10 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v17437;

    // 0x180af51fe: mov qword ptr [r10 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v17480;

    // 0x180af5249: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1022;
    *(uint8_t*)0x7fff001fefde = t1023;
    *(uint8_t*)0x7fff001fefdd = t1024;
    *(uint8_t*)0x7fff001fefdc = t1025;
    *(uint8_t*)0x7fff001fefdb = t1026;
    *(uint8_t*)0x7fff001fefda = t1027;
    *(uint8_t*)0x7fff001fefd9 = t1028;
    *(uint64_t*)0x7fff001fefd8 = v17559;

    // 0x1803cbe55: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x1803cbe5a;

    // 0x1803cbe62: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x1803cbe67;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v17784;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t1029;
    *(uint8_t*)0x7fff001fefee = t1030;
    *(uint8_t*)0x7fff001fefed = t1031;
    *(uint8_t*)0x7fff001fefec = t1032;
    *(uint8_t*)0x7fff001fefeb = t1033;
    *(uint8_t*)0x7fff001fefea = t1034;
    *(uint8_t*)0x7fff001fefe9 = t1035;
    *(uint64_t*)0x7fff001fefe8 = v17788;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v17798;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t1036;
    *(uint8_t*)0x7fff001fefde = t1037;
    *(uint8_t*)0x7fff001fefdd = t1038;
    *(uint8_t*)0x7fff001fefdc = t1039;
    *(uint8_t*)0x7fff001fefdb = t1040;
    *(uint8_t*)0x7fff001fefda = t1041;
    *(uint8_t*)0x7fff001fefd9 = t1042;
    *(uint64_t*)0x7fff001fefd8 = v17804;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf2;
    *(uint64_t*)0x7fff001fefd0 = v17762;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t1043;
    *(uint8_t*)0x7fff001fefce = t1044;
    *(uint8_t*)0x7fff001fefcd = t1045;
    *(uint8_t*)0x7fff001fefcc = t1046;
    *(uint8_t*)0x7fff001fefcb = t1047;
    *(uint8_t*)0x7fff001fefca = t1048;
    *(uint8_t*)0x7fff001fefc9 = t1049;
    *(uint64_t*)0x7fff001fefc8 = v17796;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x2ff5a4fe94482510: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1050;
    *(uint8_t*)0x9826e43120359dca = t1050;

    // 0x2ff5a4fe94482512: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1051;
    *(uint8_t*)0x9826e43120359dca = t1051;

    // 0x2ff5a4fe94482514: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1052;
    *(uint8_t*)0x9826e43120359dca = t1052;

    // 0x2ff5a4fe94482516: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1053;
    *(uint8_t*)0x9826e43120359dca = t1053;

    // 0x2ff5a4fe94482518: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1054;
    *(uint8_t*)0x9826e43120359dca = t1054;

    // 0x2ff5a4fe9448251a: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1055;
    *(uint8_t*)0x9826e43120359dca = t1055;

    // 0x2ff5a4fe9448251c: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1056;
    *(uint8_t*)0x9826e43120359dca = t1056;

    // 0x2ff5a4fe9448251e: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1057;
    *(uint8_t*)0x9826e43120359dca = t1057;

    // 0x2ff5a4fe94482520: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1058;
    *(uint8_t*)0x9826e43120359dca = t1058;

    // 0x2ff5a4fe94482522: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1059;
    *(uint8_t*)0x9826e43120359dca = t1059;

    // 0x2ff5a4fe94482524: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1060;
    *(uint8_t*)0x9826e43120359dca = t1060;

    // 0x2ff5a4fe94482526: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1061;
    *(uint8_t*)0x9826e43120359dca = t1061;

    // 0x2ff5a4fe94482528: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1062;
    *(uint8_t*)0x9826e43120359dca = t1062;

    // 0x2ff5a4fe9448252a: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1063;
    *(uint8_t*)0x9826e43120359dca = t1063;

    // 0x2ff5a4fe9448252c: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1064;
    *(uint8_t*)0x9826e43120359dca = t1064;

    // 0x2ff5a4fe9448252e: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1065;
    *(uint8_t*)0x9826e43120359dca = t1065;

    // 0x2ff5a4fe94482530: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1066;
    *(uint8_t*)0x9826e43120359dca = t1066;

    // 0x2ff5a4fe94482532: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1067;
    *(uint8_t*)0x9826e43120359dca = t1067;

    // 0x2ff5a4fe94482534: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1068;
    *(uint8_t*)0x9826e43120359dca = t1068;

    // 0x2ff5a4fe94482536: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1069;
    *(uint8_t*)0x9826e43120359dca = t1069;

    // 0x2ff5a4fe94482538: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1070;
    *(uint8_t*)0x9826e43120359dca = t1070;

    // 0x2ff5a4fe9448253a: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1071;
    *(uint8_t*)0x9826e43120359dca = t1071;

    // 0x2ff5a4fe9448253c: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1072;
    *(uint8_t*)0x9826e43120359dca = t1072;

    // 0x2ff5a4fe9448253e: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1073;
    *(uint8_t*)0x9826e43120359dca = t1073;

    // 0x2ff5a4fe94482540: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1074;
    *(uint8_t*)0x9826e43120359dca = t1074;

    // 0x2ff5a4fe94482542: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1075;
    *(uint8_t*)0x9826e43120359dca = t1075;

    // 0x2ff5a4fe94482544: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1076;
    *(uint8_t*)0x9826e43120359dca = t1076;

    // 0x2ff5a4fe94482546: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1077;
    *(uint8_t*)0x9826e43120359dca = t1077;

    // 0x2ff5a4fe94482548: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1078;
    *(uint8_t*)0x9826e43120359dca = t1078;

    // 0x2ff5a4fe9448254a: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1079;
    *(uint8_t*)0x9826e43120359dca = t1079;

    // 0x2ff5a4fe9448254c: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1080;
    *(uint8_t*)0x9826e43120359dca = t1080;

    // 0x2ff5a4fe9448254e: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1081;
    *(uint8_t*)0x9826e43120359dca = t1081;

    // 0x2ff5a4fe94482550: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1082;
    *(uint8_t*)0x9826e43120359dca = t1082;

    // 0x2ff5a4fe94482552: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1083;
    *(uint8_t*)0x9826e43120359dca = t1083;

    // 0x2ff5a4fe94482554: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1084;
    *(uint8_t*)0x9826e43120359dca = t1084;

    // 0x2ff5a4fe94482556: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1085;
    *(uint8_t*)0x9826e43120359dca = t1085;

    // 0x2ff5a4fe94482558: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1086;
    *(uint8_t*)0x9826e43120359dca = t1086;

    // 0x2ff5a4fe9448255a: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1087;
    *(uint8_t*)0x9826e43120359dca = t1087;

    // 0x2ff5a4fe9448255c: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1088;
    *(uint8_t*)0x9826e43120359dca = t1088;

    // 0x2ff5a4fe9448255e: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1089;
    *(uint8_t*)0x9826e43120359dca = t1089;

    // 0x2ff5a4fe94482560: add byte ptr [rax], al
    *(uint8_t*)0x9826e43120359dca = t1090;
    *(uint8_t*)0x9826e43120359dca = t1090;
```
