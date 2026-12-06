# Devirtualized pseudocode — chain bdll_1803b1d3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1d3a` |
| seed | `0x18ca114e00a4f065` |
| insns_emulated | `2565` |
| expected_insns | `934` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803bb104` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2259 |
| raw mem_writes | 2463 |
| stmts after lifting | 4722 |
| constant-only writes before fold | 2558 |
| constant-only writes after fold  | 2558 |
| byte-stores coalesced | 240 |
| stmts killed by DCE | 1870 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff1c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2059)
    t2 = (v2876 - v2868)
    t3 = (v2886 + v2878)
    t4 = concat(extract<63:8>(v2054), 0x1)
    t5 = (v5421 ^ v5417)
    t6 = (v5423 * v5417)
    t7 = (v5434 >> 0x3c)
    t8 = (v5443 >> 0x20)
    t9 = (v5445 >> (zext<64>(extract<7:0>(v5436)) & 0x3f))
   t10 = (v5452 ^ v5430)
   t11 = (v5468 ^ v5466)
   t12 = (v5470 * v5466)
   t13 = (v5481 >> 0x3c)
   t14 = (v5490 >> 0x20)
   t15 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
   t16 = (v5459 * v5417)
   t17 = (v5499 ^ v5477)
   t18 = (v5510 * v5466)
   t19 = (v5506 ^ v5517)
   t20 = (v5530 ^ v5528)
   t21 = (v5532 * v5528)
   t22 = (v5543 >> 0x3c)
   t23 = (v5552 >> 0x20)
   t24 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t25 = (v5568 ^ v5521)
   t26 = (v5561 ^ v5539)
   t27 = (v5577 * v5528)
   t28 = (v5584 ^ v5517)
   t29 = (v5595 ^ v5588)
   t30 = (v5597 | v5570)
   t31 = (v5613 ^ v5611)
   t32 = (v5615 * v5611)
   t33 = (v5626 >> 0x3c)
   t34 = (v5635 >> 0x20)
   t35 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
   t36 = (v5644 ^ v5622)
   t37 = (v5651 * v5611)
   t38 = (v5658 ^ v5517)
   t39 = (v5669 ^ v5662)
   t40 = (v5671 | v5604)
   t41 = concat(0x0, ((v5718 == 1) ? 0x1 : 0x0))
   t42 = (v5419 ^ v5750)
   t43 = (v5752 * v5750)
   t44 = (v5763 >> 0x3c)
   t45 = (v5772 >> 0x20)
   t46 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
   t47 = (v5781 ^ v5759)
   t48 = (v5788 * v5750)
   t49 = (v5795 ^ v5517)
   t50 = (v5799 - v5377)
   t51 = (v5817 - v5395)
   t52 = (v5841 + v5833)
   t53 = -(v6140)
   t54 = (v6373 - v6158)
   t55 = (v6389 + v6158)
   t56 = (v6363 + v6393)
   t57 = -(v6393)
   t58 = (v6455 + v6401)
   t59 = (v6545 ^ v3052)
   t60 = (v6554 - v6547)
   t61 = (v6580 + v6547)
   t62 = (v6694 - v6701)
   t63 = (v6735 - v6701)
   t64 = (v6759 - v6767)
   t65 = (v6781 + v6767)
   t66 = (v6793 + v6785)
   t67 = -(v6785)
   t68 = (v6811 + v6795)
   t69 = (v6854 - v6856)
   t70 = (v6866 + v6856)
   t71 = -(v6924)
   t72 = (v6947 - v6943)
   t73 = (v6963 + v6943)
   t74 = (v6924 + v6967)
   t75 = -(v6967)
   t76 = (v6991 + v6975)
   t77 = (v7014 - v6547)
   t78 = (v7024 + v6547)
   t79 = (v7298 + v5799)
   t80 = (v8243 ^ v8241)
   t81 = (v8245 * v8241)
   t82 = (v8256 >> 0x3c)
   t83 = (v8265 >> 0x20)
   t84 = (v8267 >> (zext<64>(extract<7:0>(v8258)) & 0x3f))
   t85 = (v8283 ^ v8281)
   t86 = (v8285 * v8281)
   t87 = (v8296 >> 0x3c)
   t88 = (v8305 >> 0x20)
   t89 = (v8307 >> (zext<64>(extract<7:0>(v8298)) & 0x3f))
   t90 = (v8274 ^ v8252)
   t91 = (v8321 * v8241)
   t92 = (v8314 ^ v8292)
   t93 = (v8332 * v8281)
   t94 = (v8339 ^ v8328)
   t95 = (v8350 ^ v8343)
   t96 = (v8361 ^ v8359)
   t97 = (v8363 * v8359)
   t98 = (v8374 >> 0x3c)
   t99 = (v8383 >> 0x20)
  t100 = (v8385 >> (zext<64>(extract<7:0>(v8376)) & 0x3f))
  t101 = (v8392 ^ v8370)
  t102 = (v8399 * v8359)
  t103 = (v8406 ^ v8328)
  t104 = (v8417 ^ v8410)
  t105 = (v8419 | v8352)
  t106 = concat(extract<63:8>(v8410), ((v8465 == 1) ? 0x1 : 0x0))
  t107 = (v8471 ^ v8469)
  t108 = (v8486 * v8469)
  t109 = (v8497 >> 0x3c)
  t110 = (v8506 >> 0x20)
  t111 = (v8508 >> (zext<64>(extract<7:0>(v8499)) & 0x3f))
  t112 = (v8515 ^ v8493)
  t113 = (v8669 * v8469)
  t114 = concat(0x0, (0x1 & ((v8465 == 1) ? 0x1 : 0x0)))
  t115 = (v8676 ^ v8328)
  t116 = concat(0x0, ((v8702 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v8709)
  t118 = zext<?>(v8712)
  t119 = (v8735 ^ v8733)
  t120 = (v8737 * v8733)
  t121 = (v8748 >> 0x3c)
  t122 = (v8757 >> 0x20)
  t123 = (v8759 >> (zext<64>(extract<7:0>(v8750)) & 0x3f))
  t124 = (v8766 ^ v8744)
  t125 = (v8773 * v8733)
  t126 = (v8780 ^ v8328)
  t127 = (v8784 - v8802)
  t128 = (v8818 + v8810)
  t129 = (v8820 * v8720)
  t130 = (v8895 - v8849)
  t131 = (v9299 - v8849)
  t132 = (v9307 - v9078)
  t133 = (v9323 + v9315)
  t134 = (v9335 + v8849)
  t135 = (v9343 + v9078)
  t136 = (v9359 + v9351)
  t137 = -(v9414)
  t138 = (v9444 + v9414)
  t139 = (v9480 ^ v9488)
  t140 = (v9497 - v9490)
  t141 = (v9528 - v9490)
  t142 = (v9551 + v9543)
  t143 = (v9563 - v9561)
  t144 = (v9573 + v9565)
  t145 = (v9575 * v9583)
  t146 = (v9600 - v9585)
  t147 = (v9608 - v9333)
  t148 = (v9624 + v9616)
  t149 = (v9683 * v9583)
  t150 = (v9675 - v9691)
  t151 = (v9703 + v9695)
  t152 = -(v8239)
  t153 = -(v8626)
  t154 = -(v9488)
  t155 = (v9800 | v8713)
  t156 = (v9809 + v9823)
  t157 = (v9813 - v9823)
  t158 = (v9835 * v9802)
  t159 = (v9843 + v9827)
  t160 = (v9885 - v9887)
  t161 = (v9877 ^ v9754)
  t162 = (v9905 - v9887)
  t163 = (v9920 + v9946)
  t164 = (v9944 - v9946)
  t165 = (v9958 * v9802)
  t166 = (v9966 + v9950)
  t167 = (v10035 - v10043)
  t168 = (v10055 * v9802)
  t169 = (v10063 + v10047)
  t170 = (v9725 + v10086)
  t171 = (v10107 - v10007)
  t172 = (v10086 - v10007)
  t173 = (v10141 + v10137)
  t174 = (v10143 - v10137)
  t175 = (v10159 * v9802)
  t176 = (v10167 + v10151)
  t177 = (v10190 + v8626)
  t178 = (v9766 + v9754)
  t179 = (v10234 + v9585)
  t180 = (v10252 + v10250)
  t181 = (v10254 + v9770)
  t182 = (v10364 + v9691)
  t183 = (v10372 + v9785)
  t184 = (v10388 + v10380)
  t185 = (v10390 + v9384)
  t186 = zext<?>(v10444)
  t187 = zext<?>(v10505)
  t188 = zext<?>(v10626)
  t189 = zext<?>(v10657)
  t190 = zext<?>(v10748)
  t191 = zext<?>(v10839)
  t192 = zext<?>(v10870)
  t193 = zext<?>(v10901)
  t194 = zext<?>(v10962)
  t195 = zext<?>(v10993)
  t196 = zext<?>(v11114)
  t197 = zext<?>(v11205)
  t198 = (v11258 + v11256)
  t199 = (v11279 + v11256)
  t200 = (v11260 + 0x17fffb669)
  t201 = (v11308 + v11300)
  t202 = (v11396 ^ v11394)
  t203 = (v11398 + v9448)
  t204 = (v11413 - v11405)
  t205 = (v11423 + v11415)
  t206 = concat(0x0, (((~(v11444) & ~(v11448)) == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((~(v11474) & ~(v11478)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x6009e8db5f39e1, ((v11493 == 1) ? 0x1 : 0x0))
  t209 = concat(0x6009e8db5f39e1, (((v11493 == 1) ? 0x1 : 0x0) | (((~(v11444) & ~(v11448)) == 1) ? 0x1 : 0x0)))
  t210 = zext<?>(v11524)
  t211 = (v11425 * v11525)
  t212 = (v11538 + v11405)
  t213 = (v11893 ^ v11394)
  t214 = (v11914 - v11895)
  t215 = concat(extract<63:8>(v9691), 0x1)
  t216 = (v12184 - v11895)
  t217 = (v11895 + v11576)
  t218 = (v12192 - v12238)
  t219 = (v12200 + v12238)
  t220 = (v12253 * v11525)
  t221 = (v12261 + v12269)
  t222 = (v13025 * v11525)
  t223 = (v13052 ^ v13048)
  t224 = (v13054 * v13048)
  t225 = (v13065 >> 0x3c)
  t226 = (v13074 >> 0x20)
  t227 = (v13076 >> (zext<64>(extract<7:0>(v13067)) & 0x3f))
  t228 = (v13083 ^ v13061)
  t229 = (v13099 ^ v13097)
  t230 = (v13101 * v13097)
  t231 = (v13112 >> 0x3c)
  t232 = (v13121 >> 0x20)
  t233 = (v13123 >> (zext<64>(extract<7:0>(v13114)) & 0x3f))
  t234 = (v13090 * v13048)
  t235 = (v13130 ^ v13108)
  t236 = (v13141 * v13097)
  t237 = (v13148 ^ v13137)
  t238 = (v13161 ^ v13159)
  t239 = (v13165 * v13159)
  t240 = (v13176 >> 0x3c)
  t241 = (v13185 >> 0x20)
  t242 = (v13187 >> (zext<64>(extract<7:0>(v13178)) & 0x3f))
  t243 = (v13201 + v13152)
  t244 = (v13194 ^ v13172)
  t245 = (v13211 * v13159)
  t246 = (v13218 ^ v13137)
  t247 = (v13229 ^ v13222)
  t248 = (v13240 ^ v13238)
  t249 = (v13242 * v13238)
  t250 = (v13253 >> 0x3c)
  t251 = (v13262 >> 0x20)
  t252 = (v13264 >> (zext<64>(extract<7:0>(v13255)) & 0x3f))
  t253 = (v13271 ^ v13249)
  t254 = (v13278 * v13238)
  t255 = (v13285 ^ v13137)
  t256 = (v13296 ^ v13289)
  t257 = (v13298 | v13231)
  t258 = concat(0x0, ((v13317 == 1) ? 0x1 : 0x0))
  t259 = (v13323 ^ v13321)
  t260 = (v13325 * v13321)
  t261 = (v13336 >> 0x3c)
  t262 = (v13345 >> 0x20)
  t263 = (v13347 >> (zext<64>(extract<7:0>(v13338)) & 0x3f))
  t264 = (v13354 ^ v13332)
  t265 = (v13361 * v13321)
  t266 = (v13368 ^ v13137)
  t267 = concat(0x0, ((v13394 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v13398)
  t269 = (v13399 * v13203)
  t270 = (v13597 - v13406)
  t271 = (v13599 + 0x2c5b8)
  t272 = zext<?>(v13617)
  t273 = zext<?>(v13620)
  t274 = zext<?>(v13623)
  t275 = zext<?>(v13632)
  t276 = concat(0x0, (0x1 & (((~(v11474) & ~(v11478)) == 1) ? 0x1 : 0x0)))
  t277 = zext<?>(v13656)
  t278 = (v13657 | v13633)
  t279 = (v13607 * v13670)
  t280 = (v13406 + v13688)
  t281 = (v13878 - v13876)
  t282 = (v13888 + v13880)
  t283 = zext<?>(v13912)
  t284 = (v13934 - v13926)
  t285 = (v13936 * v13913)
  t286 = (v13948 - v13926)
  t287 = (v13950 - v13944)
  t288 = (v13970 ^ v13966)
  t289 = (v13972 * v13966)
  t290 = (v13983 >> 0x3c)
  t291 = (v13992 >> 0x20)
  t292 = (v13994 >> (zext<64>(extract<7:0>(v13985)) & 0x3f))
  t293 = (v14001 ^ v13979)
  t294 = (v14017 ^ v14015)
  t295 = (v14019 * v14015)
  t296 = (v14030 >> 0x3c)
  t297 = (v14039 >> 0x20)
  t298 = (v14041 >> (zext<64>(extract<7:0>(v14032)) & 0x3f))
  t299 = (v14008 * v13966)
  t300 = (v14048 ^ v14026)
  t301 = (v14059 * v14015)
  t302 = (v14055 ^ v14066)
  t303 = (v14079 ^ v14077)
  t304 = (v14081 * v14077)
  t305 = (v14092 >> 0x3c)
  t306 = (v14101 >> 0x20)
  t307 = (v14103 >> (zext<64>(extract<7:0>(v14094)) & 0x3f))
  t308 = (v14117 ^ v14070)
  t309 = (v14110 ^ v14088)
  t310 = (v14126 * v14077)
  t311 = (v14133 ^ v14066)
  t312 = (v14144 ^ v14137)
  t313 = (v14146 | v14119)
  t314 = (v14162 ^ v14160)
  t315 = (v14164 * v14160)
  t316 = (v14175 >> 0x3c)
  t317 = (v14184 >> 0x20)
  t318 = (v14186 >> (zext<64>(extract<7:0>(v14177)) & 0x3f))
  t319 = (v14193 ^ v14171)
  t320 = (v14200 * v14160)
  t321 = (v14207 ^ v14066)
  t322 = (v14218 ^ v14211)
  t323 = concat(extract<63:8>(v14227), (extract<7:0>(v14227) & (((~(v11444) & ~(v11448)) == 1) ? 0x1 : 0x0)))
  t324 = zext<?>(v14239)
  t325 = (v13958 * v14240)
  t326 = (v14220 | v14153)
  t327 = concat(0x0, ((v14269 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v14294)
  t329 = (v13968 ^ v14302)
  t330 = (v14304 * v14302)
  t331 = (v14315 >> 0x3c)
  t332 = (v14324 >> 0x20)
  t333 = (v14326 >> (zext<64>(extract<7:0>(v14317)) & 0x3f))
  t334 = (v14333 ^ v14311)
  t335 = (v14340 * v14302)
  t336 = (v14347 ^ v14066)
  t337 = (v14351 - v13926)
  t338 = (v14369 - v13944)
  t339 = (v14377 - v14253)
  t340 = (v14393 + v14385)
  t341 = (v13406 + v11342)
  t342 = (v14403 + v13688)
  t343 = (v14419 + v13944)
  t344 = (v14427 + v14253)
  t345 = (v14443 + v14435)
  t346 = (v14395 * v14295)
  t347 = (v14445 + v14453)
  t348 = concat(extract<63:8>(v14435), 0x1)
  t349 = -(v14692)
  t350 = (v14702 * v13633)
  t351 = (v14925 - v14710)
  t352 = (v14933 * v13657)
  t353 = (v14941 + v14710)
  t354 = (v14915 + v14945)
  t355 = (v14961 | v14457)
  t356 = (v14988 | v14990)
  t357 = -(v14945)
  t358 = (v14999 * v14992)
  t359 = (v15007 + v14953)
  t360 = (v15045 ^ v15047)
  t361 = (v15056 + v15049)
  t362 = zext<?>(v15066)
  t363 = concat(extract<63:8>(v15067), ~(extract<7:0>(v15047)))
  t364 = concat(0x0, ((v11493 == 1) ? 0x1 : 0x0))
  t365 = concat(extract<63:8>(v15067), (~(extract<7:0>(v15047)) | ((v11493 == 1) ? 0x1 : 0x0)))
  t366 = concat(extract<63:8>(v15021), 0x1)
  t367 = concat(extract<63:8>(v15021), 0xfe)
  t368 = concat(extract<63:8>(v15021), (0xfe | ((v11493 == 1) ? 0x1 : 0x0)))
  t369 = concat(extract<63:8>(v15021), ((0xfe | ((v11493 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v15047)) | ((v11493 == 1) ? 0x1 : 0x0))))
  t370 = (v15098 ^ v11591)
  t371 = (v15107 - v15100)
  t372 = zext<?>(v15118)
  t373 = zext<?>(v15121)
  t374 = (v15122 | v14992)
  t375 = (v15109 * v15129)
  t376 = (v15136 + v15100)
  t377 = (v15250 - v15257)
  t378 = (v15291 - v15257)
  t379 = (v15267 * v13633)
  t380 = (v15315 - v15323)
  t381 = (v15327 * v15335)
  t382 = (v15337 + v15323)
  t383 = (v15349 + v15341)
  t384 = -(v15341)
  t385 = (v15359 * v14992)
  t386 = (v15367 + v15351)
  t387 = (v15392 | v14990)
  t388 = (v15396 | v14981)
  t389 = (v15410 - v15412)
  t390 = (v15403 * v15414)
  t391 = (v15422 + v15412)
  t392 = (v15445 ^ v15047)
  t393 = zext<?>(v15454)
  t394 = concat(extract<63:8>(v15455), (extract<7:0>(v15047) ^ 0xb4))
  t395 = concat(extract<63:8>(v15455), ((extract<7:0>(v15047) ^ 0xb4) + 0x62))
  t396 = -(v15481)
  t397 = (v15483 * v13633)
  t398 = (v15504 - v15500)
  t399 = (v15512 * v15335)
  t400 = (v15520 + v15500)
  t401 = (v15481 + v15524)
  t402 = -(v15524)
  t403 = (v15540 * v14992)
  t404 = (v15548 + v15532)
  t405 = (v15571 - v15100)
  t406 = (v15573 * v15129)
  t407 = (v15581 + v15100)
  t408 = (v15606 * v15390)
  t409 = (v15620 * v15390)
  t410 = (v15614 * v15626)
  t411 = (v15636 * v15394)
  t412 = (v15650 + v15628)
  t413 = (v15674 + v15666)
  t414 = (v15676 * v15394)
  t415 = -(v15616)
  t416 = (v15705 * v15688)
  t417 = (v15713 + v15616)
  t418 = -(v15717)
  t419 = (v15735 * v15743)
  t420 = (v15745 + v15727)
  t421 = (v15447 - v15634)
  t422 = (v15770 - v15646)
  t423 = (v15780 - v15778)
  t424 = (v15796 + v15788)
  t425 = (v15768 + v15778)
  t426 = (v15806 + v15646)
  t427 = (v15822 + v15814)
  t428 = (v15798 * v15743)
  t429 = (v15824 + v15832)
  t430 = (v15855 + v14351)
  t431 = (v15857 * v14295)
  t432 = (v15778 + v15869)
  t433 = (v15879 + v15871)
  t434 = (v15881 + v15865)
  t435 = (v15908 - v15684)
  t436 = (v15918 + v15910)
  t437 = (v15920 * v15743)
  t438 = (v15622 + v15869)
  t439 = (v15940 + v15684)
  t440 = (v15948 + v15928)
  t441 = (v15964 + v15956)
  t442 = (v15966 + v14470)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2818)
  t528 = extract<55:48>(v2818)
  t529 = extract<47:40>(v2818)
  t530 = extract<39:32>(v2818)
  t531 = extract<31:24>(v2818)
  t532 = extract<23:16>(v2818)
  t533 = extract<15:8>(v2818)
  t534 = extract<63:56>(v2844)
  t535 = extract<55:48>(v2844)
  t536 = extract<47:40>(v2844)
  t537 = extract<39:32>(v2844)
  t538 = extract<31:24>(v2844)
  t539 = extract<23:16>(v2844)
  t540 = extract<15:8>(v2844)
  t541 = extract<63:56>(v3011)
  t542 = extract<55:48>(v3011)
  t543 = extract<47:40>(v3011)
  t544 = extract<39:32>(v3011)
  t545 = extract<31:24>(v3011)
  t546 = extract<23:16>(v3011)
  t547 = extract<15:8>(v3011)
  t548 = extract<63:56>(v3024)
  t549 = extract<55:48>(v3024)
  t550 = extract<47:40>(v3024)
  t551 = extract<39:32>(v3024)
  t552 = extract<31:24>(v3024)
  t553 = extract<23:16>(v3024)
  t554 = extract<15:8>(v3024)
  t555 = extract<63:56>(v3039)
  t556 = extract<55:48>(v3039)
  t557 = extract<47:40>(v3039)
  t558 = extract<39:32>(v3039)
  t559 = extract<31:24>(v3039)
  t560 = extract<23:16>(v3039)
  t561 = extract<15:8>(v3039)
  t562 = extract<63:56>(v3052)
  t563 = extract<55:48>(v3052)
  t564 = extract<47:40>(v3052)
  t565 = extract<39:32>(v3052)
  t566 = extract<31:24>(v3052)
  t567 = extract<23:16>(v3052)
  t568 = extract<15:8>(v3052)
  t569 = extract<63:56>(v5799)
  t570 = extract<55:48>(v5799)
  t571 = extract<47:40>(v5799)
  t572 = extract<39:32>(v5799)
  t573 = extract<31:24>(v5799)
  t574 = extract<23:16>(v5799)
  t575 = extract<15:8>(v5799)
  t576 = extract<63:56>(v6459)
  t577 = extract<55:48>(v6459)
  t578 = extract<47:40>(v6459)
  t579 = extract<39:32>(v6459)
  t580 = extract<31:24>(v6459)
  t581 = extract<23:16>(v6459)
  t582 = extract<15:8>(v6459)
  t583 = extract<63:56>(v6584)
  t584 = extract<55:48>(v6584)
  t585 = extract<47:40>(v6584)
  t586 = extract<39:32>(v6584)
  t587 = extract<31:24>(v6584)
  t588 = extract<23:16>(v6584)
  t589 = extract<15:8>(v6584)
  t590 = extract<63:56>(v6815)
  t591 = extract<55:48>(v6815)
  t592 = extract<47:40>(v6815)
  t593 = extract<39:32>(v6815)
  t594 = extract<31:24>(v6815)
  t595 = extract<23:16>(v6815)
  t596 = extract<15:8>(v6815)
  t597 = extract<63:56>(v6870)
  t598 = extract<55:48>(v6870)
  t599 = extract<47:40>(v6870)
  t600 = extract<39:32>(v6870)
  t601 = extract<31:24>(v6870)
  t602 = extract<23:16>(v6870)
  t603 = extract<15:8>(v6870)
  t604 = extract<63:56>(v6995)
  t605 = extract<55:48>(v6995)
  t606 = extract<47:40>(v6995)
  t607 = extract<39:32>(v6995)
  t608 = extract<31:24>(v6995)
  t609 = extract<23:16>(v6995)
  t610 = extract<15:8>(v6995)
  t611 = extract<63:56>(v7028)
  t612 = extract<55:48>(v7028)
  t613 = extract<47:40>(v7028)
  t614 = extract<39:32>(v7028)
  t615 = extract<31:24>(v7028)
  t616 = extract<23:16>(v7028)
  t617 = extract<15:8>(v7028)
  t618 = extract<63:56>(v7435)
  t619 = extract<55:48>(v7435)
  t620 = extract<47:40>(v7435)
  t621 = extract<39:32>(v7435)
  t622 = extract<31:24>(v7435)
  t623 = extract<23:16>(v7435)
  t624 = extract<15:8>(v7435)
  t625 = extract<63:56>(v8239)
  t626 = extract<55:48>(v8239)
  t627 = extract<47:40>(v8239)
  t628 = extract<39:32>(v8239)
  t629 = extract<31:24>(v8239)
  t630 = extract<23:16>(v8239)
  t631 = extract<15:8>(v8239)
  t632 = extract<63:56>(v8535)
  t633 = extract<55:48>(v8535)
  t634 = extract<47:40>(v8535)
  t635 = extract<39:32>(v8535)
  t636 = extract<31:24>(v8535)
  t637 = extract<23:16>(v8535)
  t638 = extract<15:8>(v8535)
  t639 = extract<63:56>(v8548)
  t640 = extract<55:48>(v8548)
  t641 = extract<47:40>(v8548)
  t642 = extract<39:32>(v8548)
  t643 = extract<31:24>(v8548)
  t644 = extract<23:16>(v8548)
  t645 = extract<15:8>(v8548)
  t646 = extract<63:56>(v8574)
  t647 = extract<55:48>(v8574)
  t648 = extract<47:40>(v8574)
  t649 = extract<39:32>(v8574)
  t650 = extract<31:24>(v8574)
  t651 = extract<23:16>(v8574)
  t652 = extract<15:8>(v8574)
  t653 = extract<63:56>(v8587)
  t654 = extract<55:48>(v8587)
  t655 = extract<47:40>(v8587)
  t656 = extract<39:32>(v8587)
  t657 = extract<31:24>(v8587)
  t658 = extract<23:16>(v8587)
  t659 = extract<15:8>(v8587)
  t660 = extract<63:56>(v8600)
  t661 = extract<55:48>(v8600)
  t662 = extract<47:40>(v8600)
  t663 = extract<39:32>(v8600)
  t664 = extract<31:24>(v8600)
  t665 = extract<23:16>(v8600)
  t666 = extract<15:8>(v8600)
  t667 = extract<63:56>(v8613)
  t668 = extract<55:48>(v8613)
  t669 = extract<47:40>(v8613)
  t670 = extract<39:32>(v8613)
  t671 = extract<31:24>(v8613)
  t672 = extract<23:16>(v8613)
  t673 = extract<15:8>(v8613)
  t674 = extract<63:56>(v8626)
  t675 = extract<55:48>(v8626)
  t676 = extract<47:40>(v8626)
  t677 = extract<39:32>(v8626)
  t678 = extract<31:24>(v8626)
  t679 = extract<23:16>(v8626)
  t680 = extract<15:8>(v8626)
  t681 = extract<63:56>(v8639)
  t682 = extract<55:48>(v8639)
  t683 = extract<47:40>(v8639)
  t684 = extract<39:32>(v8639)
  t685 = extract<31:24>(v8639)
  t686 = extract<23:16>(v8639)
  t687 = extract<15:8>(v8639)
  t688 = (v8687 - v8694)
  t689 = (0x1 & ((v8465 == 1) ? 0x1 : 0x0))
  t690 = zext<?>(v8708)
  t691 = (extract<31:0>(v8706) & v8709)
  t692 = extract<63:56>(v8713)
  t693 = extract<55:48>(v8713)
  t694 = extract<47:40>(v8713)
  t695 = extract<39:32>(v8713)
  t696 = extract<31:24>(v8712)
  t697 = extract<23:16>(v8712)
  t698 = extract<15:8>(v8712)
  t699 = extract<63:56>(v8784)
  t700 = extract<55:48>(v8784)
  t701 = extract<47:40>(v8784)
  t702 = extract<39:32>(v8784)
  t703 = extract<31:24>(v8784)
  t704 = extract<23:16>(v8784)
  t705 = extract<15:8>(v8784)
  t706 = extract<63:56>(v9384)
  t707 = extract<55:48>(v9384)
  t708 = extract<47:40>(v9384)
  t709 = extract<39:32>(v9384)
  t710 = extract<31:24>(v9384)
  t711 = extract<23:16>(v9384)
  t712 = extract<15:8>(v9384)
  t713 = extract<63:56>(v9448)
  t714 = extract<55:48>(v9448)
  t715 = extract<47:40>(v9448)
  t716 = extract<39:32>(v9448)
  t717 = extract<31:24>(v9448)
  t718 = extract<23:16>(v9448)
  t719 = extract<15:8>(v9448)
  t720 = extract<63:56>(v9499)
  t721 = extract<55:48>(v9499)
  t722 = extract<47:40>(v9499)
  t723 = extract<39:32>(v9499)
  t724 = extract<31:24>(v9499)
  t725 = extract<23:16>(v9499)
  t726 = extract<15:8>(v9499)
  t727 = extract<63:56>(v9585)
  t728 = extract<55:48>(v9585)
  t729 = extract<47:40>(v9585)
  t730 = extract<39:32>(v9585)
  t731 = extract<31:24>(v9585)
  t732 = extract<23:16>(v9585)
  t733 = extract<15:8>(v9585)
  t734 = extract<63:56>(v9739)
  t735 = extract<55:48>(v9739)
  t736 = extract<47:40>(v9739)
  t737 = extract<39:32>(v9739)
  t738 = extract<31:24>(v9739)
  t739 = extract<23:16>(v9739)
  t740 = extract<15:8>(v9739)
  t741 = extract<63:56>(v9770)
  t742 = extract<55:48>(v9770)
  t743 = extract<47:40>(v9770)
  t744 = extract<39:32>(v9770)
  t745 = extract<31:24>(v9770)
  t746 = extract<23:16>(v9770)
  t747 = extract<15:8>(v9770)
  t748 = extract<63:56>(v9785)
  t749 = extract<55:48>(v9785)
  t750 = extract<47:40>(v9785)
  t751 = extract<39:32>(v9785)
  t752 = extract<31:24>(v9785)
  t753 = extract<23:16>(v9785)
  t754 = extract<15:8>(v9785)
  t755 = extract<63:56>(v9847)
  t756 = extract<55:48>(v9847)
  t757 = extract<47:40>(v9847)
  t758 = extract<39:32>(v9847)
  t759 = extract<31:24>(v9847)
  t760 = extract<23:16>(v9847)
  t761 = extract<15:8>(v9847)
  t762 = extract<63:56>(v9970)
  t763 = extract<55:48>(v9970)
  t764 = extract<47:40>(v9970)
  t765 = extract<39:32>(v9970)
  t766 = extract<31:24>(v9970)
  t767 = extract<23:16>(v9970)
  t768 = extract<15:8>(v9970)
  t769 = extract<63:56>(v10067)
  t770 = extract<55:48>(v10067)
  t771 = extract<47:40>(v10067)
  t772 = extract<39:32>(v10067)
  t773 = extract<31:24>(v10067)
  t774 = extract<23:16>(v10067)
  t775 = extract<15:8>(v10067)
  t776 = extract<63:56>(v10088)
  t777 = extract<55:48>(v10088)
  t778 = extract<47:40>(v10088)
  t779 = extract<39:32>(v10088)
  t780 = extract<31:24>(v10088)
  t781 = extract<23:16>(v10088)
  t782 = extract<15:8>(v10088)
  t783 = extract<63:56>(v10171)
  t784 = extract<55:48>(v10171)
  t785 = extract<47:40>(v10171)
  t786 = extract<39:32>(v10171)
  t787 = extract<31:24>(v10171)
  t788 = extract<23:16>(v10171)
  t789 = extract<15:8>(v10171)
  t790 = extract<63:56>(v10192)
  t791 = extract<55:48>(v10192)
  t792 = extract<47:40>(v10192)
  t793 = extract<39:32>(v10192)
  t794 = extract<31:24>(v10192)
  t795 = extract<23:16>(v10192)
  t796 = extract<15:8>(v10192)
  t797 = extract<63:56>(v10211)
  t798 = extract<55:48>(v10211)
  t799 = extract<47:40>(v10211)
  t800 = extract<39:32>(v10211)
  t801 = extract<31:24>(v10211)
  t802 = extract<23:16>(v10211)
  t803 = extract<15:8>(v10211)
  t804 = extract<63:56>(v10262)
  t805 = extract<55:48>(v10262)
  t806 = extract<47:40>(v10262)
  t807 = extract<39:32>(v10262)
  t808 = extract<31:24>(v10262)
  t809 = extract<23:16>(v10262)
  t810 = extract<15:8>(v10262)
  t811 = concat(v10271, v10272, v10273, v10274, v10275, v10276, v10277, v10278, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t812 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v7201, v7202, v7203, v7204, v7205, v7206, v7207, v7208)
  t813 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t814 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v10220, v10221, v10222, v10223, v10224, v10225, v10226, v10227)
  t815 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v10201, v10202, v10203, v10204, v10205, v10206, v10207, v10208)
  t816 = concat(v10180, v10181, v10182, v10183, v10184, v10185, v10186, v10187, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t817 = concat(v10097, v10098, v10099, v10100, v10101, v10102, v10103, v10104, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t818 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v6879, v6880, v6881, v6882, v6883, v6884, v6885, v6886)
  t819 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v10076, v10077, v10078, v10079, v10080, v10081, v10082, v10083)
  t820 = concat(v9979, v9980, v9981, v9982, v9983, v9984, v9985, v9986, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t821 = concat(v9856, v9857, v9858, v9859, v9860, v9861, v9862, v9863, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t822 = concat(v9457, v9458, v9459, v9460, v9461, v9462, v9463, v9464, v9404, v9405, v9406, v9407, v9408, v9409, v9410, v9411)
  t823 = extract<63:56>(v11260)
  t824 = extract<55:48>(v11260)
  t825 = extract<47:40>(v11260)
  t826 = extract<39:32>(v11260)
  t827 = extract<31:24>(v11260)
  t828 = extract<23:16>(v11260)
  t829 = extract<15:8>(v11260)
  t830 = extract<63:56>(v11281)
  t831 = extract<55:48>(v11281)
  t832 = extract<47:40>(v11281)
  t833 = extract<39:32>(v11281)
  t834 = extract<31:24>(v11281)
  t835 = extract<23:16>(v11281)
  t836 = extract<15:8>(v11281)
  t837 = extract<63:56>(v10414)
  t838 = extract<55:48>(v10414)
  t839 = extract<47:40>(v10414)
  t840 = extract<39:32>(v10414)
  t841 = extract<31:24>(v10414)
  t842 = extract<23:16>(v10414)
  t843 = extract<15:8>(v10414)
  t844 = extract<63:56>(v11342)
  t845 = extract<55:48>(v11342)
  t846 = extract<47:40>(v11342)
  t847 = extract<39:32>(v11342)
  t848 = extract<31:24>(v11342)
  t849 = extract<23:16>(v11342)
  t850 = extract<15:8>(v11342)
  t851 = extract<63:56>(v11355)
  t852 = extract<55:48>(v11355)
  t853 = extract<47:40>(v11355)
  t854 = extract<39:32>(v11355)
  t855 = extract<31:24>(v11355)
  t856 = extract<23:16>(v11355)
  t857 = extract<15:8>(v11355)
  t858 = extract<63:56>(v11381)
  t859 = extract<55:48>(v11381)
  t860 = extract<47:40>(v11381)
  t861 = extract<39:32>(v11381)
  t862 = extract<31:24>(v11381)
  t863 = extract<23:16>(v11381)
  t864 = extract<15:8>(v11381)
  t865 = (v11394 - v11433)
  t866 = (v11394 - v11463)
  t867 = extract<31:0>(v11480)
  t868 = (v11394 - v11489)
  t869 = extract<63:56>(v11394)
  t870 = extract<55:48>(v11394)
  t871 = extract<47:40>(v11394)
  t872 = extract<39:32>(v11394)
  t873 = extract<31:24>(v11394)
  t874 = extract<23:16>(v11394)
  t875 = extract<15:8>(v11394)
  t876 = ((v11493 == 1) ? 0x1 : 0x0)
  t877 = (((v11493 == 1) ? 0x1 : 0x0) | (((~(v11444) & ~(v11448)) == 1) ? 0x1 : 0x0))
  t878 = zext<?>(v11523)
  t879 = extract<63:56>(v11525)
  t880 = extract<55:48>(v11525)
  t881 = extract<47:40>(v11525)
  t882 = extract<39:32>(v11525)
  t883 = extract<31:24>(v11524)
  t884 = extract<23:16>(v11524)
  t885 = extract<15:8>(v11524)
  t886 = extract<63:56>(v11550)
  t887 = extract<55:48>(v11550)
  t888 = extract<47:40>(v11550)
  t889 = extract<39:32>(v11550)
  t890 = extract<31:24>(v11550)
  t891 = extract<23:16>(v11550)
  t892 = extract<15:8>(v11550)
  t893 = extract<63:56>(v11563)
  t894 = extract<55:48>(v11563)
  t895 = extract<47:40>(v11563)
  t896 = extract<39:32>(v11563)
  t897 = extract<31:24>(v11563)
  t898 = extract<23:16>(v11563)
  t899 = extract<15:8>(v11563)
  t900 = extract<63:56>(v11578)
  t901 = extract<55:48>(v11578)
  t902 = extract<47:40>(v11578)
  t903 = extract<39:32>(v11578)
  t904 = extract<31:24>(v11578)
  t905 = extract<23:16>(v11578)
  t906 = extract<15:8>(v11578)
  t907 = extract<63:56>(v11591)
  t908 = extract<55:48>(v11591)
  t909 = extract<47:40>(v11591)
  t910 = extract<39:32>(v11591)
  t911 = extract<31:24>(v11591)
  t912 = extract<23:16>(v11591)
  t913 = extract<15:8>(v11591)
  t914 = extract<63:56>(v11617)
  t915 = extract<55:48>(v11617)
  t916 = extract<47:40>(v11617)
  t917 = extract<39:32>(v11617)
  t918 = extract<31:24>(v11617)
  t919 = extract<23:16>(v11617)
  t920 = extract<15:8>(v11617)
  t921 = extract<63:56>(v13033)
  t922 = extract<55:48>(v13033)
  t923 = extract<47:40>(v13033)
  t924 = extract<39:32>(v13033)
  t925 = extract<31:24>(v13033)
  t926 = extract<23:16>(v13033)
  t927 = extract<15:8>(v13033)
  t928 = (v13372 - v13379)
  t929 = (extract<31:0>(v13396) & extract<31:0>(v13319))
  t930 = extract<31:0>(v13615)
  t931 = (v13617 & v13620)
  t932 = extract<7:0>(v13623)
  t933 = zext<?>(v13631)
  t934 = extract<63:56>(v13633)
  t935 = extract<55:48>(v13633)
  t936 = extract<47:40>(v13633)
  t937 = extract<39:32>(v13633)
  t938 = extract<31:24>(v13632)
  t939 = extract<23:16>(v13632)
  t940 = extract<15:8>(v13632)
  t941 = (0x1 & (((~(v11474) & ~(v11478)) == 1) ? 0x1 : 0x0))
  t942 = zext<?>(v13655)
  t943 = extract<63:56>(v13657)
  t944 = extract<55:48>(v13657)
  t945 = extract<47:40>(v13657)
  t946 = extract<39:32>(v13657)
  t947 = extract<31:24>(v13656)
  t948 = extract<23:16>(v13656)
  t949 = extract<15:8>(v13656)
  t950 = extract<63:56>(v13670)
  t951 = extract<55:48>(v13670)
  t952 = extract<47:40>(v13670)
  t953 = extract<39:32>(v13670)
  t954 = extract<31:24>(v13670)
  t955 = extract<23:16>(v13670)
  t956 = extract<15:8>(v13670)
  t957 = zext<?>(v13911)
  t958 = extract<63:56>(v13913)
  t959 = extract<55:48>(v13913)
  t960 = extract<47:40>(v13913)
  t961 = extract<39:32>(v13913)
  t962 = extract<31:24>(v13912)
  t963 = extract<23:16>(v13912)
  t964 = extract<15:8>(v13912)
  t965 = (extract<7:0>(v14227) & (((~(v11444) & ~(v11448)) == 1) ? 0x1 : 0x0))
  t966 = zext<?>(v14238)
  t967 = extract<63:56>(v14240)
  t968 = extract<55:48>(v14240)
  t969 = extract<47:40>(v14240)
  t970 = extract<39:32>(v14240)
  t971 = extract<31:24>(v14239)
  t972 = extract<23:16>(v14239)
  t973 = extract<15:8>(v14239)
  t974 = (extract<31:0>(v14229) & extract<31:0>(v14292))
  t975 = extract<63:56>(v14351)
  t976 = extract<55:48>(v14351)
  t977 = extract<47:40>(v14351)
  t978 = extract<39:32>(v14351)
  t979 = extract<31:24>(v14351)
  t980 = extract<23:16>(v14351)
  t981 = extract<15:8>(v14351)
  t982 = extract<63:56>(v14295)
  t983 = extract<55:48>(v14295)
  t984 = extract<47:40>(v14295)
  t985 = extract<39:32>(v14295)
  t986 = extract<31:24>(v14294)
  t987 = extract<23:16>(v14294)
  t988 = extract<15:8>(v14294)
  t989 = extract<63:56>(v14470)
  t990 = extract<55:48>(v14470)
  t991 = extract<47:40>(v14470)
  t992 = extract<39:32>(v14470)
  t993 = extract<31:24>(v14470)
  t994 = extract<23:16>(v14470)
  t995 = extract<15:8>(v14470)
  t996 = extract<63:56>(v14963)
  t997 = extract<55:48>(v14963)
  t998 = extract<47:40>(v14963)
  t999 = extract<39:32>(v14963)
  t1000 = extract<31:24>(v14963)
  t1001 = extract<23:16>(v14963)
  t1002 = extract<15:8>(v14963)
  t1003 = extract<63:56>(v15021)
  t1004 = extract<55:48>(v15021)
  t1005 = extract<47:40>(v15021)
  t1006 = extract<39:32>(v15021)
  t1007 = extract<31:24>(v15021)
  t1008 = extract<23:16>(v15021)
  t1009 = extract<15:8>(v15021)
  t1010 = extract<63:56>(v15011)
  t1011 = extract<55:48>(v15011)
  t1012 = extract<47:40>(v15011)
  t1013 = extract<39:32>(v15011)
  t1014 = extract<31:24>(v15011)
  t1015 = extract<23:16>(v15011)
  t1016 = extract<15:8>(v15011)
  t1017 = extract<31:0>(v15047)
  t1018 = ((0xfe | ((v11493 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v15047)) | ((v11493 == 1) ? 0x1 : 0x0)))
  t1019 = zext<?>(v15117)
  t1020 = (v15118 & 0x1)
  t1021 = extract<63:56>(v15140)
  t1022 = extract<55:48>(v15140)
  t1023 = extract<47:40>(v15140)
  t1024 = extract<39:32>(v15140)
  t1025 = extract<31:24>(v15140)
  t1026 = extract<23:16>(v15140)
  t1027 = extract<15:8>(v15140)
  t1028 = extract<63:56>(v15371)
  t1029 = extract<55:48>(v15371)
  t1030 = extract<47:40>(v15371)
  t1031 = extract<39:32>(v15371)
  t1032 = extract<31:24>(v15371)
  t1033 = extract<23:16>(v15371)
  t1034 = extract<15:8>(v15371)
  t1035 = extract<63:56>(v15426)
  t1036 = extract<55:48>(v15426)
  t1037 = extract<47:40>(v15426)
  t1038 = extract<39:32>(v15426)
  t1039 = extract<31:24>(v15426)
  t1040 = extract<23:16>(v15426)
  t1041 = extract<15:8>(v15426)
  t1042 = extract<63:56>(v15552)
  t1043 = extract<55:48>(v15552)
  t1044 = extract<47:40>(v15552)
  t1045 = extract<39:32>(v15552)
  t1046 = extract<31:24>(v15552)
  t1047 = extract<23:16>(v15552)
  t1048 = extract<15:8>(v15552)
  t1049 = extract<63:56>(v15585)
  t1050 = extract<55:48>(v15585)
  t1051 = extract<47:40>(v15585)
  t1052 = extract<39:32>(v15585)
  t1053 = extract<31:24>(v15585)
  t1054 = extract<23:16>(v15585)
  t1055 = extract<15:8>(v15585)
  t1056 = extract<63:56>(v15749)
  t1057 = extract<55:48>(v15749)
  t1058 = extract<47:40>(v15749)
  t1059 = extract<39:32>(v15749)
  t1060 = extract<31:24>(v15749)
  t1061 = extract<23:16>(v15749)
  t1062 = extract<15:8>(v15749)
  t1063 = extract<63:56>(v15836)
  t1064 = extract<55:48>(v15836)
  t1065 = extract<47:40>(v15836)
  t1066 = extract<39:32>(v15836)
  t1067 = extract<31:24>(v15836)
  t1068 = extract<23:16>(v15836)
  t1069 = extract<15:8>(v15836)
  t1070 = extract<63:56>(v15889)
  t1071 = extract<55:48>(v15889)
  t1072 = extract<47:40>(v15889)
  t1073 = extract<39:32>(v15889)
  t1074 = extract<31:24>(v15889)
  t1075 = extract<23:16>(v15889)
  t1076 = extract<15:8>(v15889)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a4ee8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812b400e: mov rbp, rsp
    rbp = v2783;

    // 0x1812b4018: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812b4023: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812b402f: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812b403b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1812b4044: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1812b4059: add rdx, qword ptr [r12 + 8]
    rdx = t1;

    // 0x1812b4065: sub rax, rdx
    rax = t2;

    // 0x1812b4072: add rcx, rax
    rcx = t3;

    // 0x1812b40c6: add rcx, rdx
    rcx = v2868;

    // 0x1812b40c9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1812b40d8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1812b40e7: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1812b40ef: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1812b40fe: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1812b410d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1812b411c: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1812b4140: mov rdi, rax
    rdi = v3093;

    // 0x1812b4143: xor rdi, rsi
    rdi = v3095;

    // 0x1812b414a: mov rcx, rdi
    rcx = v3106;

    // 0x1812b4151: mov rdx, rdi
    rdx = v3106;

    // 0x1812b416c: mov r9, rax
    r9 = v3093;

    // 0x1812b416f: xor r9, rdi
    r9 = v3146;

    // 0x1812b4176: mov rcx, r9
    rcx = v3157;

    // 0x1812b417d: mov rsi, r9
    rsi = v3157;

    // 0x1812b419b: mov r9, rax
    r9 = v3093;

    // 0x1812b419e: xor r9, rdi
    r9 = v3204;

    // 0x1812b41a5: mov rcx, r9
    rcx = v3215;

    // 0x1812b41ac: mov r10, r9
    r10 = v3215;

    // 0x1812b41e7: mov r9, rax
    r9 = v3093;

    // 0x1812b41ea: xor r9, rdi
    r9 = v3287;

    // 0x1812b41f1: mov rcx, r9
    rcx = v3298;

    // 0x1812b41f8: mov r10, r9
    r10 = v3298;

    // 0x1812b4244: setne r14b
    r14 = t4;

    // 0x1812b4248: mov rdx, rax
    rdx = v3093;

    // 0x1812b4253: mov rsi, rax
    rsi = v3093;

    // 0x1812b425a: mov rbx, rsi
    rbx = v3416;

    // 0x1812b42d7: mov r12, rax
    r12 = v3093;

    // 0x1812b4308: imul r11, r13
    r11 = v3377;

    // 0x1812b431b: add rcx, r10
    rcx = v3722;

    // 0x1812b433f: mov rdx, rcx
    rdx = v3744;

    // 0x1812b4342: mov r15, rcx
    r15 = v3744;

    // 0x1812b4359: mov r14, r10
    r14 = v3752;

    // 0x1812b4367: mov r11, r10
    r11 = v3813;

    // 0x1812b4371: mov r11, r15
    r11 = v3761;

    // 0x1812b43b1: mov rdx, r14
    rdx = v3900;

    // 0x1812b43be: mov r14, rax
    r14 = v3093;

    // 0x1812b43c1: xor r14, r10
    r14 = v3909;

    // 0x1812b43c8: mov rcx, r14
    rcx = v3920;

    // 0x1812b43cf: mov r11, r14
    r11 = v3920;

    // 0x1812b43ed: mov r14, rax
    r14 = v3093;

    // 0x1812b43f0: mov r15, rax
    r15 = v3093;

    // 0x1812b43f3: xor r14, r10
    r14 = v3967;

    // 0x1812b43fa: mov rcx, r14
    rcx = v3980;

    // 0x1812b4401: mov r8, r14
    r8 = v3980;

    // 0x1812b442c: mov r12, rax
    r12 = v3093;

    // 0x1812b442f: xor r12, r14
    r12 = v4036;

    // 0x1812b4436: mov rcx, r12
    rcx = v4047;

    // 0x1812b443d: mov r11, r12
    r11 = v4047;

    // 0x1812b445b: xor rax, r14
    rax = v4094;

    // 0x1812b4462: mov rcx, rax
    rcx = v4103;

    // 0x1812b4469: mov r12, rax
    r12 = v4103;

    // 0x1812b449a: mov r10, rdx
    r10 = v3949;

    // 0x1812b44f3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3416;

    // 0x1812b450c: mov rax, qword ptr [rbp - 0x80]
    rax = v3396;

    // 0x1812b453a: imul rcx, r11
    rcx = v4190;

    // 0x1812b4562: mov r9, qword ptr [rbp - 0x68]
    r9 = v3078;

    // 0x1812b4566: mov rsi, r9
    rsi = v4511;

    // 0x1812b4570: mov rcx, rsi
    rcx = v4522;

    // 0x1812b4577: mov rax, rsi
    rax = v4522;

    // 0x1812b458e: mov r8, r9
    r8 = v4511;

    // 0x1812b4598: mov rcx, r8
    rcx = v4569;

    // 0x1812b459f: mov rsi, r8
    rsi = v4569;

    // 0x1812b45c1: mov r8, r9
    r8 = v4511;

    // 0x1812b45c4: mov r10, r9
    r10 = v4511;

    // 0x1812b45ce: mov rcx, r8
    rcx = v4633;

    // 0x1812b45d5: mov r9, r8
    r9 = v4633;

    // 0x1812b460d: mov r8, r10
    r8 = v4624;

    // 0x1812b4617: mov rcx, r8
    rcx = v4710;

    // 0x1812b461e: mov r9, r8
    r9 = v4710;

    // 0x1812b4652: mov r8, r10
    r8 = v4624;

    // 0x1812b465c: mov rcx, r8
    rcx = v4793;

    // 0x1812b4663: mov r9, r8
    r9 = v4793;

    // 0x1812b469c: mov r13, qword ptr [rbp - 0x40]
    r13 = v3744;

    // 0x1812b46a0: mov r8, r13
    r8 = v4872;

    // 0x1812b46a3: xor r8, rax
    r8 = v4870;

    // 0x1812b46aa: mov rcx, r8
    rcx = v4883;

    // 0x1812b46b1: mov rdi, r8
    rdi = v4883;

    // 0x1812b46c5: mov r10, r13
    r10 = v4872;

    // 0x1812b46c8: xor r10, r9
    r10 = v4912;

    // 0x1812b46cf: mov rcx, r10
    rcx = v4923;

    // 0x1812b46d6: mov rdx, r10
    rdx = v4923;

    // 0x1812b4708: mov r8, r13
    r8 = v4872;

    // 0x1812b470b: xor r8, rdi
    r8 = v4990;

    // 0x1812b4712: mov rcx, r8
    rcx = v5001;

    // 0x1812b4719: mov r9, r8
    r9 = v5001;

    // 0x1812b4744: sub r15, r11
    r15 = v5057;

    // 0x1812b474e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2857;

    // 0x1812b476e: or rdi, r8
    rdi = v5110;

    // 0x1812b4778: imul r15, rdi
    r15 = v5067;

    // 0x1812b478c: mov r8, r13
    r8 = v4872;

    // 0x1812b478f: xor r8, rdi
    r8 = v5154;

    // 0x1812b4796: mov rcx, r8
    rcx = v5165;

    // 0x1812b479d: mov r9, r8
    r9 = v5165;

    // 0x1812b47c7: mov r9, rdi
    r9 = v5236;

    // 0x1812b47d4: mov r8, r13
    r8 = v4872;

    // 0x1812b47d7: xor r8, rdi
    r8 = v5240;

    // 0x1812b47de: mov rcx, r8
    rcx = v5251;

    // 0x1812b47e5: mov rbx, r8
    rbx = v5251;

    // 0x1812b480a: lea r10, [r11 + r15]
    r10 = v5141;

    // 0x1812b480e: mov rax, rbx
    rax = v5311;

    // 0x1812b4821: mov rax, qword ptr [rbp - 0x30]
    rax = v3697;

    // 0x1812b4833: add r10, r14
    r10 = v5329;

    // 0x1812b4843: imul r8, rax
    r8 = v5387;

    // 0x1812b4861: mov r13, qword ptr [rbp - 0x70]
    r13 = v2844;

    // 0x1812b4865: mov rdx, r13
    rdx = v5419;

    // 0x1812b4868: xor rdx, rbx
    rdx = t5;

    // 0x1812b486b: imul rdx, rbx
    rdx = t6;

    // 0x1812b486f: mov rcx, rdx
    rcx = v5430;

    // 0x1812b4872: shr rcx, 0x3c
    rcx = t7;

    // 0x1812b4876: mov rax, rdx
    rax = v5430;

    // 0x1812b4879: shr rax, 0x20
    rax = t8;

    // 0x1812b487d: shr rax, cl
    rax = t9;

    // 0x1812b4880: xor rax, rdx
    rax = t10;

    // 0x1812b488d: mov rdx, r13
    rdx = v5419;

    // 0x1812b4890: xor rdx, rdi
    rdx = t11;

    // 0x1812b4893: imul rdx, rdi
    rdx = t12;

    // 0x1812b4897: mov rcx, rdx
    rcx = v5477;

    // 0x1812b489a: shr rcx, 0x3c
    rcx = t13;

    // 0x1812b489e: mov rsi, rdx
    rsi = v5477;

    // 0x1812b48a1: shr rsi, 0x20
    rsi = t14;

    // 0x1812b48a5: shr rsi, cl
    rsi = t15;

    // 0x1812b48a8: imul rax, rbx
    rax = t16;

    // 0x1812b48ac: xor rsi, rdx
    rsi = t17;

    // 0x1812b48af: imul rsi, rdi
    rsi = t18;

    // 0x1812b48b3: xor rax, rsi
    rax = t19;

    // 0x1812b48c0: mov rdi, r13
    rdi = v5419;

    // 0x1812b48c3: xor rdi, rdx
    rdi = t20;

    // 0x1812b48c6: imul rdi, rdx
    rdi = t21;

    // 0x1812b48ca: mov rcx, rdi
    rcx = v5539;

    // 0x1812b48cd: shr rcx, 0x3c
    rcx = t22;

    // 0x1812b48d1: mov rbx, rdi
    rbx = v5539;

    // 0x1812b48d4: shr rbx, 0x20
    rbx = t23;

    // 0x1812b48d8: shr rbx, cl
    rbx = t24;

    // 0x1812b48e5: xor rcx, rax
    rcx = t25;

    // 0x1812b48e8: xor rbx, rdi
    rbx = t26;

    // 0x1812b48eb: imul rbx, rdx
    rbx = t27;

    // 0x1812b48ef: xor rbx, rsi
    rbx = t28;

    // 0x1812b48fc: xor rax, rbx
    rax = t29;

    // 0x1812b48ff: or rax, rcx
    rax = t30;

    // 0x1812b490c: mov rdi, r13
    rdi = v5419;

    // 0x1812b490f: xor rdi, rdx
    rdi = t31;

    // 0x1812b4912: imul rdi, rdx
    rdi = t32;

    // 0x1812b4916: mov rcx, rdi
    rcx = v5622;

    // 0x1812b4919: shr rcx, 0x3c
    rcx = t33;

    // 0x1812b491d: mov rbx, rdi
    rbx = v5622;

    // 0x1812b4920: shr rbx, 0x20
    rbx = t34;

    // 0x1812b4924: shr rbx, cl
    rbx = t35;

    // 0x1812b4927: xor rbx, rdi
    rbx = t36;

    // 0x1812b492a: imul rbx, rdx
    rbx = t37;

    // 0x1812b492e: xor rbx, rsi
    rbx = t38;

    // 0x1812b493b: xor rcx, rbx
    rcx = t39;

    // 0x1812b493e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2857;

    // 0x1812b4942: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2913;

    // 0x1812b4955: or rcx, rax
    rcx = t40;

    // 0x1812b4958: mov rax, qword ptr [rbp - 0x28]
    rax = v3949;

    // 0x1812b495c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4461;

    // 0x1812b4964: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4494;

    // 0x1812b4970: sete dl
    rdx = t41;

    // 0x1812b497f: xor r13, rdi
    r13 = t42;

    // 0x1812b4982: imul r13, rdi
    r13 = t43;

    // 0x1812b4986: mov rcx, r13
    rcx = v5759;

    // 0x1812b4989: shr rcx, 0x3c
    rcx = t44;

    // 0x1812b498d: mov rax, r13
    rax = v5759;

    // 0x1812b4990: shr rax, 0x20
    rax = t45;

    // 0x1812b4994: shr rax, cl
    rax = t46;

    // 0x1812b4997: xor rax, r13
    rax = t47;

    // 0x1812b499a: imul rax, rdi
    rax = t48;

    // 0x1812b499e: xor rax, rsi
    rax = t49;

    // 0x1812b49a5: sub rax, r10
    rax = t50;

    // 0x1812b49a8: sub rax, r8
    rax = t51;

    // 0x1812b49ab: sub rax, r9
    rax = v5825;

    // 0x1812b49b8: add rcx, rax
    rcx = t52;

    // 0x1812b49bb: add r11, qword ptr [rbp - 0x98]
    r11 = v2805;

    // 0x1812b49c5: add r11, r14
    r11 = v5859;

    // 0x1812b49cb: add r11, r9
    r11 = v5875;

    // 0x1812b49df: mov rdi, rbx
    rdi = v5743;

    // 0x1812b49e6: add rax, rcx
    rax = v5893;

    // 0x1812b49f2: mov r13, qword ptr [rbp - 0x20]
    r13 = v5728;

    // 0x1812b4a27: mov r10, r9
    r10 = v6028;

    // 0x1812b4a2e: or rax, r10
    rax = v6038;

    // 0x1812b4a6d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2818;

    // 0x1812b4a74: sub rax, r8
    rax = t53;

    // 0x1812b4a77: add rax, rdx
    rax = v6142;

    // 0x1812b4a7a: imul rax, qword ptr [rbp - 0x10]
    rax = v6150;

    // 0x1812b4a7f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3744;

    // 0x1812b4ab5: mov r10, r9
    r10 = v6251;

    // 0x1812b4abc: or rdx, r10
    rdx = v6261;

    // 0x1812b4abf: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3774;

    // 0x1812b4acf: mov r14, r10
    r14 = v6277;

    // 0x1812b4af9: mov rsi, r8
    rsi = v6140;

    // 0x1812b4afc: sub rdx, r8
    rdx = t53;

    // 0x1812b4aff: add rdx, rcx
    rdx = v6365;

    // 0x1812b4b02: sub rdx, rax
    rdx = t54;

    // 0x1812b4b05: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6381;

    // 0x1812b4b0a: add rdx, rax
    rdx = t55;

    // 0x1812b4b0d: add rsi, rdx
    rsi = t56;

    // 0x1812b4b10: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5689;

    // 0x1812b4b14: or rcx, rdi
    rcx = v5905;

    // 0x1812b4b1b: or rcx, qword ptr [rbp - 0x60]
    rcx = v5282;

    // 0x1812b4b1f: mov r9, rcx
    r9 = v6429;

    // 0x1812b4b22: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5364;

    // 0x1812b4b26: or r9, rdi
    r9 = v6438;

    // 0x1812b4b29: neg rdx
    rdx = t57;

    // 0x1812b4b2c: imul rdx, r9
    rdx = v6447;

    // 0x1812b4b30: add rdx, rsi
    rdx = t58;

    // 0x1812b4b33: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x1812b4b3a: mov rax, qword ptr [rbp - 0x28]
    rax = v5918;

    // 0x1812b4b4f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2857;

    // 0x1812b4b76: mov rdx, r8
    rdx = v6506;

    // 0x1812b4b79: xor rdx, qword ptr [rbp - 0x90]
    rdx = t59;

    // 0x1812b4b80: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2844;

    // 0x1812b4b84: sub rsi, rdx
    rsi = t60;

    // 0x1812b4b8d: or rbx, r9
    rbx = v6440;

    // 0x1812b4b90: imul rsi, rbx
    rsi = v6556;

    // 0x1812b4b94: add rsi, rdx
    rsi = t61;

    // 0x1812b4b9b: mov rax, qword ptr [rbp - 0x78]
    rax = v3971;

    // 0x1812b4bb3: mov rax, qword ptr [rbp - 0x88]
    rax = v3416;

    // 0x1812b4bbd: mov r11, rax
    r11 = v6635;

    // 0x1812b4bc4: or rsi, r11
    rsi = v6609;

    // 0x1812b4bec: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3011;

    // 0x1812b4bf3: sub rsi, r11
    rsi = t62;

    // 0x1812b4bf6: add rsi, r10
    rsi = v6703;

    // 0x1812b4bf9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4329;

    // 0x1812b4c04: or r12, r10
    r12 = v4312;

    // 0x1812b4c13: sub r12, r11
    r12 = t63;

    // 0x1812b4c16: add r12, r10
    r12 = v6751;

    // 0x1812b4c19: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6711;

    // 0x1812b4c1e: sub r12, rsi
    r12 = t64;

    // 0x1812b4c21: mov r15, qword ptr [rbp - 0x58]
    r15 = v5110;

    // 0x1812b4c25: imul r12, r15
    r12 = v6771;

    // 0x1812b4c29: add r12, rsi
    r12 = t65;

    // 0x1812b4c2c: mov rsi, r11
    rsi = v6701;

    // 0x1812b4c2f: add rsi, r12
    rsi = t66;

    // 0x1812b4c32: neg r12
    r12 = t67;

    // 0x1812b4c35: imul r12, r9
    r12 = v6803;

    // 0x1812b4c39: add r12, rsi
    r12 = t68;

    // 0x1812b4c43: mov rax, qword ptr [rbp - 0xb0]
    rax = v5123;

    // 0x1812b4c4a: mov rsi, rax
    rsi = v6834;

    // 0x1812b4c4d: mov r12, rdi
    r12 = v6438;

    // 0x1812b4c53: or rsi, rcx
    rsi = v6840;

    // 0x1812b4c56: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3024;

    // 0x1812b4c5d: mov r10, qword ptr [rbp - 0x68]
    r10 = v3078;

    // 0x1812b4c61: sub rcx, r10
    rcx = t69;

    // 0x1812b4c64: imul rsi, rcx
    rsi = v6858;

    // 0x1812b4c68: add rsi, r10
    rsi = t70;

    // 0x1812b4c88: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5728;

    // 0x1812b4c8f: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3039;

    // 0x1812b4c96: sub rdi, r10
    rdi = t71;

    // 0x1812b4c99: mov r11, qword ptr [rbp - 0x40]
    r11 = v3744;

    // 0x1812b4ca0: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6926;

    // 0x1812b4ca5: sub r11, r10
    r11 = t71;

    // 0x1812b4ca8: sub r11, rdi
    r11 = t72;

    // 0x1812b4cab: imul r11, r15
    r11 = v6955;

    // 0x1812b4caf: add r11, rdi
    r11 = t73;

    // 0x1812b4cb2: add r10, r11
    r10 = t74;

    // 0x1812b4cb5: neg r11
    r11 = t75;

    // 0x1812b4cb8: imul r11, r9
    r11 = v6983;

    // 0x1812b4cbc: add r11, r10
    r11 = t76;

    // 0x1812b4cc6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3052;

    // 0x1812b4ccd: sub rcx, rdx
    rcx = t77;

    // 0x1812b4cd0: imul rcx, rbx
    rcx = v7016;

    // 0x1812b4cd4: add rcx, rdx
    rcx = t78;

    // 0x1812b4cde: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3065;

    // 0x1812b4ce5: sub r8, rbx
    r8 = v6506;

    // 0x1812b4ce8: mov r15, rax
    r15 = v6834;

    // 0x1812b4ceb: imul r8, rax
    r8 = v7049;

    // 0x1812b4cf9: imul rcx, rax
    rcx = v7063;

    // 0x1812b4d07: imul r15, rax
    r15 = v7069;

    // 0x1812b4d15: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5311;

    // 0x1812b4d1f: mov r10, r12
    r10 = v6838;

    // 0x1812b4d22: imul r9, r12
    r9 = v7079;

    // 0x1812b4d33: mov rax, qword ptr [rbp - 0x60]
    rax = v5282;

    // 0x1812b4d3b: sub r15, rdx
    r15 = v7071;

    // 0x1812b4d4b: imul rdi, r12
    rdi = v7119;

    // 0x1812b4d4f: or r10, rax
    r10 = v7087;

    // 0x1812b4d52: mov r11, qword ptr [rbp - 0x78]
    r11 = v3971;

    // 0x1812b4d56: sub r11, rbx
    r11 = v7138;

    // 0x1812b4d5c: imul r11, r10
    r11 = v7148;

    // 0x1812b4d63: mov rax, rbx
    rax = v7047;

    // 0x1812b4d66: add rax, r11
    rax = v7160;

    // 0x1812b4d6c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6411;

    // 0x1812b4d74: add r11, rax
    r11 = v7170;

    // 0x1812b4d7e: mov r8, r13
    r8 = v7077;

    // 0x1812b4d84: mov r10, qword ptr [rbp - 0x98]
    r10 = v2805;

    // 0x1812b4db5: add rsi, rax
    rsi = v7267;

    // 0x1812b4dc9: add rax, qword ptr [rbp - 0x38]
    rax = t79;

    // 0x1812b4dd2: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2831;

    // 0x1812b4de9: add rsi, rax
    rsi = v7324;

    // 0x1812b4df3: mov rsi, r15
    rsi = v7109;

    // 0x1812b4e0d: add rcx, rdx
    rcx = v7375;

    // 0x1812b4e13: add rcx, rax
    rcx = v7391;

    // 0x1812b4e27: mov r12, r14
    r12 = v6467;

    // 0x1812b4e31: pop rbp
    rbp = v2057;

    // 0x181341ffb: mov rbp, rsp
    rbp = v7440;

    // 0x181342009: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181342011: mov rbx, qword ptr [r12 + 0x170]
    rbx = v7192;

    // 0x181342019: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7279;

    // 0x18134208b: mov rsi, rdx
    rsi = v7477;

    // 0x1813420e0: mov r13, rdx
    r13 = v7673;

    // 0x18134211a: mov rsi, rbx
    rsi = v7475;

    // 0x18134211d: xor rsi, rax
    rsi = v7727;

    // 0x181342124: mov rcx, rsi
    rcx = v7738;

    // 0x18134212b: mov r15, rsi
    r15 = v7738;

    // 0x181342153: mov rsi, rbx
    rsi = v7475;

    // 0x181342156: xor rsi, rdx
    rsi = v7788;

    // 0x18134215d: mov rcx, rsi
    rcx = v7799;

    // 0x181342164: mov rax, rsi
    rax = v7799;

    // 0x181342178: mov r10, rbx
    r10 = v7475;

    // 0x18134217b: xor r10, rdi
    r10 = v7828;

    // 0x181342182: mov rcx, r10
    rcx = v7839;

    // 0x181342189: mov r11, r10
    r11 = v7839;

    // 0x1813421c2: mov rdi, rbx
    rdi = v7475;

    // 0x1813421c5: xor rdi, rsi
    rdi = v7906;

    // 0x1813421cc: mov rcx, rdi
    rcx = v7928;

    // 0x1813421d3: mov r10, rdi
    r10 = v7928;

    // 0x1813421f4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7527;

    // 0x1813421f8: imul rsi, r12
    rsi = v7984;

    // 0x181342200: imul r14, r12
    r14 = v7608;

    // 0x181342208: mov rsi, qword ptr [rbp - 8]
    rsi = v7635;

    // 0x18134220c: imul rsi, r12
    rsi = v8016;

    // 0x181342214: imul r13, r12
    r13 = v7681;

    // 0x18134221c: imul r9, r12
    r9 = v7702;

    // 0x181342224: imul r8, r12
    r8 = v7769;

    // 0x181342256: mov r10, rbx
    r10 = v7475;

    // 0x181342259: xor r10, rdx
    r10 = v8122;

    // 0x181342260: mov rcx, r10
    rcx = v8133;

    // 0x181342267: mov r11, r10
    r11 = v8133;

    // 0x1813422a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v7477;

    // 0x1813422b1: mov r9, qword ptr [rbp - 0x58]
    r9 = v7425;

    // 0x1813422b5: mov rax, qword ptr [r9 + 0xb8]
    rax = v2054;

    // 0x1813422c6: mov r10, rax
    r10 = v8239;

    // 0x1813422c9: xor r10, rsi
    r10 = t80;

    // 0x1813422cc: imul r10, rsi
    r10 = t81;

    // 0x1813422d0: mov rcx, r10
    rcx = v8252;

    // 0x1813422d3: shr rcx, 0x3c
    rcx = t82;

    // 0x1813422d7: mov rdx, r10
    rdx = v8252;

    // 0x1813422da: shr rdx, 0x20
    rdx = t83;

    // 0x1813422de: shr rdx, cl
    rdx = t84;

    // 0x1813422eb: mov rbx, rax
    rbx = v8239;

    // 0x1813422ee: xor rbx, r11
    rbx = t85;

    // 0x1813422f1: imul rbx, r11
    rbx = t86;

    // 0x1813422f5: mov rcx, rbx
    rcx = v8292;

    // 0x1813422f8: shr rcx, 0x3c
    rcx = t87;

    // 0x1813422fc: mov r14, rbx
    r14 = v8292;

    // 0x1813422ff: shr r14, 0x20
    r14 = t88;

    // 0x181342303: shr r14, cl
    r14 = t89;

    // 0x181342306: xor rdx, r10
    rdx = t90;

    // 0x181342309: imul rdx, rsi
    rdx = t91;

    // 0x18134230d: xor r14, rbx
    r14 = t92;

    // 0x181342310: imul r14, r11
    r14 = t93;

    // 0x181342314: xor r14, rdx
    r14 = t94;

    // 0x181342321: xor r10, r14
    r10 = t95;

    // 0x18134232e: mov r11, rax
    r11 = v8239;

    // 0x181342331: xor r11, rsi
    r11 = t96;

    // 0x181342334: imul r11, rsi
    r11 = t97;

    // 0x181342338: mov rcx, r11
    rcx = v8370;

    // 0x18134233b: shr rcx, 0x3c
    rcx = t98;

    // 0x18134233f: mov rbx, r11
    rbx = v8370;

    // 0x181342342: shr rbx, 0x20
    rbx = t99;

    // 0x181342346: shr rbx, cl
    rbx = t100;

    // 0x181342349: xor rbx, r11
    rbx = t101;

    // 0x18134234c: imul rbx, rsi
    rbx = t102;

    // 0x181342350: xor rbx, rdx
    rbx = t103;

    // 0x18134235d: xor rcx, rbx
    rcx = t104;

    // 0x181342377: sub rsi, r8
    rsi = v8446;

    // 0x18134237a: imul rsi, r11
    rsi = v8448;

    // 0x18134237e: or rcx, r10
    rcx = t105;

    // 0x181342381: sete bl
    rbx = t106;

    // 0x18134238e: mov r11, rax
    r11 = v8239;

    // 0x181342391: mov r15, rax
    r15 = v8239;

    // 0x181342398: xor r11, r10
    r11 = t107;

    // 0x18134239b: imul r11, r10
    r11 = t108;

    // 0x18134239f: mov rcx, r11
    rcx = v8493;

    // 0x1813423a2: shr rcx, 0x3c
    rcx = t109;

    // 0x1813423a6: mov r14, r11
    r14 = v8493;

    // 0x1813423a9: shr r14, 0x20
    r14 = t110;

    // 0x1813423ad: shr r14, cl
    r14 = t111;

    // 0x1813423b0: mov rcx, qword ptr [r9]
    rcx = v6469;

    // 0x1813423b7: mov rcx, qword ptr [r9 + 8]
    rcx = v2059;

    // 0x1813423bf: mov rcx, qword ptr [r9 + 0x38]
    rcx = v6459;

    // 0x1813423c7: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x1813423d2: mov rcx, qword ptr [r9 + 0x78]
    rcx = v6584;

    // 0x1813423dd: mov rcx, qword ptr [r9 + 0x80]
    rcx = v6815;

    // 0x1813423eb: mov rcx, qword ptr [r9 + 0xa0]
    rcx = v6870;

    // 0x1813423f9: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v6995;

    // 0x181342407: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x181342412: mov rcx, qword ptr [r9 + 0x120]
    rcx = v7028;

    // 0x181342427: mov rax, qword ptr [rbp - 0x10]
    rax = v7986;

    // 0x18134242b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7557;

    // 0x181342433: xor r14, r11
    r14 = t112;

    // 0x181342436: imul r14, r10
    r14 = t113;

    // 0x18134243a: and dil, bl
    rdi = t114;

    // 0x18134243d: xor r14, rdx
    r14 = t115;

    // 0x181342453: sete r9b
    r9 = t116;

    // 0x181342457: movzx ecx, dil
    rcx = t117;

    // 0x18134245b: and r9d, ecx
    r9 = t118;

    // 0x18134245e: mov r11, r9
    r11 = v8713;

    // 0x18134246f: mov r10, r15
    r10 = v8473;

    // 0x181342472: xor r10, r9
    r10 = t119;

    // 0x181342475: imul r10, r9
    r10 = t120;

    // 0x181342479: mov rcx, r10
    rcx = v8744;

    // 0x18134247c: shr rcx, 0x3c
    rcx = t121;

    // 0x181342480: mov rax, r10
    rax = v8744;

    // 0x181342483: shr rax, 0x20
    rax = t122;

    // 0x181342487: shr rax, cl
    rax = t123;

    // 0x18134248a: xor rax, r10
    rax = t124;

    // 0x18134248d: imul rax, r9
    rax = t125;

    // 0x181342491: xor rax, rdx
    rax = t126;

    // 0x181342498: add rsi, r8
    rsi = v8456;

    // 0x18134249b: sub rax, rsi
    rax = t127;

    // 0x1813424a8: add r15, rax
    r15 = t128;

    // 0x1813424ab: mov rax, qword ptr [rbp - 0x38]
    rax = v8001;

    // 0x1813424b7: mov rax, qword ptr [rbp - 8]
    rax = v8018;

    // 0x1813424bf: mov r14, r13
    r14 = v8652;

    // 0x1813424c2: imul r15, r11
    r15 = t129;

    // 0x1813424d0: mov r10, rdi
    r10 = v8845;

    // 0x1813424d3: xor r10, r9
    r10 = v8853;

    // 0x1813424da: mov rcx, r10
    rcx = v8864;

    // 0x1813424e1: mov rax, r10
    rax = v8864;

    // 0x1813424e8: shr rax, cl
    rax = v8879;

    // 0x1813424f8: sub rdx, r15
    rdx = t130;

    // 0x18134250c: mov r11, rdi
    r11 = v8845;

    // 0x18134250f: xor r11, r10
    r11 = v8922;

    // 0x181342516: mov rcx, r11
    rcx = v8933;

    // 0x18134251d: mov r9, r11
    r9 = v8933;

    // 0x18134253b: mov r11, rdi
    r11 = v8845;

    // 0x18134253e: xor r11, r10
    r11 = v8980;

    // 0x181342545: mov rcx, r11
    rcx = v8991;

    // 0x18134254c: mov rbx, r11
    rbx = v8991;

    // 0x181342588: imul rdx, r8
    rdx = v8903;

    // 0x18134259c: mov r10, rdi
    r10 = v8845;

    // 0x18134259f: xor r10, rax
    r10 = v9091;

    // 0x1813425a6: mov rcx, r10
    rcx = v9102;

    // 0x1813425ad: mov r11, r10
    r11 = v9102;

    // 0x1813425d4: mov rax, qword ptr [rbp - 0x20]
    rax = v8033;

    // 0x1813425e0: mov rax, qword ptr [rbp - 0x18]
    rax = v8048;

    // 0x1813425ec: mov rax, qword ptr [rbp - 0x40]
    rax = v8063;

    // 0x181342602: mov r10, rdi
    r10 = v8845;

    // 0x181342605: xor r10, r8
    r10 = v9209;

    // 0x18134260c: mov rcx, r10
    rcx = v9220;

    // 0x181342613: mov rax, r10
    rax = v9220;

    // 0x18134262d: mov r12, qword ptr [rbp - 0x58]
    r12 = v7425;

    // 0x181342645: sub rax, r15
    rax = t131;

    // 0x181342648: sub rax, rdx
    rax = t132;

    // 0x181342655: add rcx, rax
    rcx = t133;

    // 0x181342658: mov r9, qword ptr [rbp - 0x60]
    r9 = v8522;

    // 0x18134265f: add rsi, r15
    rsi = t134;

    // 0x181342662: add rsi, rdx
    rsi = t135;

    // 0x18134266f: add rax, rsi
    rax = t136;

    // 0x18134267d: add rax, rcx
    rax = v9361;

    // 0x181342688: mov rax, qword ptr [rbp - 0x68]
    rax = v8535;

    // 0x18134268c: sub rdi, rax
    rdi = t137;

    // 0x18134268f: mov rcx, qword ptr [rbp - 8]
    rcx = v9065;

    // 0x181342693: or rcx, r13
    rcx = v9424;

    // 0x18134269a: imul rdi, rcx
    rdi = v9416;

    // 0x18134269e: add rdi, rax
    rdi = t138;

    // 0x1813426b0: mov rax, qword ptr [rbp - 0x28]
    rax = v7477;

    // 0x1813426c4: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8639;

    // 0x1813426cb: xor rsi, r15
    rsi = t139;

    // 0x1813426ce: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8548;

    // 0x1813426d2: sub rcx, rsi
    rcx = t140;

    // 0x1813426d9: mov r13, qword ptr [rbp - 0x78]
    r13 = v8194;

    // 0x1813426dd: mov r11, r13
    r11 = v9518;

    // 0x1813426f1: sub rdi, rsi
    rdi = t141;

    // 0x1813426f4: sub rdi, r11
    rdi = v9535;

    // 0x181342701: add rcx, rdi
    rcx = t142;

    // 0x181342704: mov rax, qword ptr [rbp - 0x88]
    rax = v8078;

    // 0x18134270b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8784;

    // 0x18134270f: sub rdx, rax
    rdx = t143;

    // 0x18134271c: add r10, rdx
    r10 = t144;

    // 0x18134271f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8713;

    // 0x181342723: imul r10, rdi
    r10 = t145;

    // 0x18134272e: sub r14, r10
    r14 = t146;

    // 0x181342731: sub r14, r9
    r14 = t147;

    // 0x18134273e: add rdx, r14
    rdx = t148;

    // 0x18134274b: mov r10, r13
    r10 = v9518;

    // 0x18134276a: add r8, rax
    r8 = v9648;

    // 0x18134276d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8428;

    // 0x181342774: imul r8, r9
    r8 = v9650;

    // 0x181342785: imul r14, rdi
    r14 = t149;

    // 0x181342789: sub rax, r14
    rax = t150;

    // 0x181342796: add rdi, rax
    rdi = t151;

    // 0x181342799: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9190;

    // 0x18134279d: sub rbx, qword ptr [rbp - 0x70]
    rbx = t152;

    // 0x1813427a1: mov rax, qword ptr [rbp - 8]
    rax = v9426;

    // 0x1813427a5: imul rbx, rax
    rbx = v9715;

    // 0x1813427a9: mov r8, qword ptr [rbp - 0x10]
    r8 = v8830;

    // 0x1813427ad: sub r8, qword ptr [rbp - 0x80]
    r8 = t153;

    // 0x1813427b1: imul r8, rax
    r8 = v9731;

    // 0x1813427b9: mov r8, r15
    r8 = v9488;

    // 0x1813427bc: mov r13, qword ptr [rbp - 0x20]
    r13 = v9175;

    // 0x1813427c0: sub r13, r15
    r13 = t154;

    // 0x1813427c3: imul r13, rax
    r13 = v9758;

    // 0x1813427c7: imul rdx, rax
    rdx = v9626;

    // 0x1813427cf: imul rdi, rax
    rdi = v9705;

    // 0x1813427d7: mov r15, rax
    r15 = v9723;

    // 0x1813427da: or r15, qword ptr [rbp - 0x30]
    r15 = t155;

    // 0x1813427de: lea rax, [r11 + rsi]
    rax = v9490;

    // 0x1813427e2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9499;

    // 0x1813427e6: sub rsi, r11
    rsi = v9811;

    // 0x1813427e9: mov r11, r9
    r11 = v9658;

    // 0x1813427ec: imul rcx, r9
    rcx = v9553;

    // 0x1813427f0: add rax, rcx
    rax = t156;

    // 0x1813427f3: sub rsi, rcx
    rsi = t157;

    // 0x1813427f6: imul rsi, r15
    rsi = t158;

    // 0x1813427fa: add rsi, rax
    rsi = t159;

    // 0x18134281d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8574;

    // 0x181342824: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8600;

    // 0x18134282b: sub r9, rsi
    r9 = t160;

    // 0x18134282e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8194;

    // 0x181342832: mov rax, rdx
    rax = v9897;

    // 0x181342839: xor rcx, r8
    rcx = t161;

    // 0x18134283c: sub rcx, rsi
    rcx = t162;

    // 0x18134283f: add rsi, rax
    rsi = v9887;

    // 0x181342842: sub rcx, rax
    rcx = v9912;

    // 0x181342845: sub r9, rax
    r9 = v9889;

    // 0x181342848: mov rax, r9
    rax = v9936;

    // 0x18134284b: imul rcx, r11
    rcx = v9928;

    // 0x18134284f: add rsi, rcx
    rsi = t163;

    // 0x181342852: sub rax, rcx
    rax = t164;

    // 0x181342855: imul rax, r15
    rax = t165;

    // 0x181342859: add rax, rsi
    rax = t166;

    // 0x181342861: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7475;

    // 0x181342868: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8587;

    // 0x18134286f: sub rdi, rsi
    rdi = v9991;

    // 0x181342872: mov rax, rdx
    rax = v9897;

    // 0x181342879: mov r9, qword ptr [rbp - 0x68]
    r9 = v8535;

    // 0x18134287d: mov rcx, r9
    rcx = v10007;

    // 0x181342880: sub rcx, rsi
    rcx = v10009;

    // 0x181342883: add rsi, rax
    rsi = v10003;

    // 0x181342886: sub rcx, rax
    rcx = v10011;

    // 0x181342889: sub rdi, rax
    rdi = v9993;

    // 0x18134288c: imul rcx, r11
    rcx = v10027;

    // 0x181342890: add rsi, rcx
    rsi = v10043;

    // 0x181342893: sub rdi, rcx
    rdi = t167;

    // 0x181342896: imul rdi, r15
    rdi = t168;

    // 0x18134289a: add rdi, rsi
    rdi = t169;

    // 0x1813428a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8239;

    // 0x1813428a9: add rbx, rsi
    rbx = t170;

    // 0x1813428b4: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8613;

    // 0x1813428bb: sub rdi, r9
    rdi = t171;

    // 0x1813428be: sub rsi, r9
    rsi = t172;

    // 0x1813428c5: sub rsi, rdx
    rsi = v10117;

    // 0x1813428c8: imul rsi, r11
    rsi = v10129;

    // 0x1813428cc: lea rcx, [rdx + r9]
    rcx = v10007;

    // 0x1813428d0: sub rdi, rdx
    rdi = v10109;

    // 0x1813428d3: add rcx, rsi
    rcx = t173;

    // 0x1813428d6: sub rdi, rsi
    rdi = t174;

    // 0x1813428d9: imul rdi, r15
    rdi = t175;

    // 0x1813428dd: add rdi, rcx
    rdi = t176;

    // 0x1813428e8: mov rax, qword ptr [rbp - 0x10]
    rax = v9739;

    // 0x1813428ec: add rax, qword ptr [rbp - 0x80]
    rax = t177;

    // 0x1813428f8: add r13, r8
    r13 = t178;

    // 0x181342903: mov rax, qword ptr [rbp - 0x88]
    rax = v8078;

    // 0x18134290a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8522;

    // 0x181342911: add rax, qword ptr [rbp - 0x48]
    rax = t179;

    // 0x181342915: mov rcx, rax
    rcx = v10242;

    // 0x181342922: add rax, rcx
    rax = t180;

    // 0x181342925: add rax, qword ptr [rbp - 0x18]
    rax = t181;

    // 0x181342954: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9280;

    // 0x181342960: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8561;

    // 0x181342977: add rax, rdi
    rax = v10329;

    // 0x181342982: add r10, rcx
    r10 = v10317;

    // 0x18134298c: add r10, r14
    r10 = t182;

    // 0x18134298f: add r10, qword ptr [rbp - 0x20]
    r10 = t183;

    // 0x18134299d: add rax, r10
    rax = t184;

    // 0x1813429a0: add rax, qword ptr [rbp - 0x40]
    rax = t185;

    // 0x1813429ab: pop rbp
    rbp = v7435;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10292;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10337;

    // 0x180390c4e: mov rsp, r12
    rsp = v9276;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;

    // 0x180390c85: mov r12, rsp
    r12 = v11228;

    // 0x18129f1ba: mov rax, qword ptr [r12]
    rax = v9384;

    // 0x18129f1c8: add rcx, rax
    rcx = t198;

    // 0x18129f1d9: add rdx, rax
    rdx = t199;

    // 0x18129f1e4: add rcx, qword ptr [r12 + 0x50]
    rcx = t200;

    // 0x18129f1f3: add rax, rcx
    rax = t201;

    // 0x1812b400e: mov rbp, rsp
    rbp = v11320;

    // 0x1812b4018: mov rax, qword ptr [r12]
    rax = v11260;

    // 0x1812b4023: mov rax, qword ptr [r12 + 0x38]
    rax = v9847;

    // 0x1812b403b: mov rax, qword ptr [r12 + 0x78]
    rax = v9970;

    // 0x1812b4044: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v11281;

    // 0x1812b4056: xor rdx, r11
    rdx = t202;

    // 0x1812b4059: add rdx, qword ptr [r12 + 8]
    rdx = t203;

    // 0x1812b4065: sub rax, rdx
    rax = t204;

    // 0x1812b4072: add rcx, rax
    rcx = t205;

    // 0x1812b4084: seta sil
    rsi = t206;

    // 0x1812b409b: seta bl
    rbx = t207;

    // 0x1812b40b2: setb al
    rax = t208;

    // 0x1812b40b8: or al, sil
    rax = t209;

    // 0x1812b40bb: movzx eax, al
    rax = t210;

    // 0x1812b40c2: imul rcx, rax
    rcx = t211;

    // 0x1812b40c6: add rcx, rdx
    rcx = t212;

    // 0x1812b40c9: mov rax, qword ptr [r12 + 0x80]
    rax = v10067;

    // 0x1812b40d8: mov rax, qword ptr [r12 + 0xa0]
    rax = v6870;

    // 0x1812b40ef: mov rax, qword ptr [r12 + 0xc8]
    rax = v10171;

    // 0x1812b40fe: mov rax, qword ptr [r12 + 0x120]
    rax = v10211;

    // 0x1812b411c: mov rax, qword ptr [r12 + 0x198]
    rax = v10262;

    // 0x1812b4140: mov rdi, rax
    rdi = v11632;

    // 0x1812b4143: xor rdi, rsi
    rdi = v11634;

    // 0x1812b414a: mov rcx, rdi
    rcx = v11645;

    // 0x1812b4151: mov rdx, rdi
    rdx = v11645;

    // 0x1812b416c: mov r9, rax
    r9 = v11632;

    // 0x1812b416f: xor r9, rdi
    r9 = v11685;

    // 0x1812b4176: mov rcx, r9
    rcx = v11696;

    // 0x1812b417d: mov rsi, r9
    rsi = v11696;

    // 0x1812b419b: mov r9, rax
    r9 = v11632;

    // 0x1812b419e: xor r9, rdi
    r9 = v11743;

    // 0x1812b41a5: mov rcx, r9
    rcx = v11754;

    // 0x1812b41ac: mov r10, r9
    r10 = v11754;

    // 0x1812b41e7: mov r9, rax
    r9 = v11632;

    // 0x1812b41ea: xor r9, rdi
    r9 = v11826;

    // 0x1812b41f1: mov rcx, r9
    rcx = v11837;

    // 0x1812b41f8: mov r10, r9
    r10 = v11837;

    // 0x1812b4223: xor rcx, r11
    rcx = t213;

    // 0x1812b423e: sub r11, rcx
    r11 = t214;

    // 0x1812b4244: setne r14b
    r14 = t215;

    // 0x1812b4248: mov rdx, rax
    rdx = v11632;

    // 0x1812b4253: mov rsi, rax
    rsi = v11632;

    // 0x1812b425a: mov rbx, rsi
    rbx = v11955;

    // 0x1812b42d7: mov r12, rax
    r12 = v11632;

    // 0x1812b42f1: sub r10, rcx
    r10 = t216;

    // 0x1812b42f4: add rcx, r8
    rcx = t217;

    // 0x1812b4308: imul r11, r13
    r11 = v11916;

    // 0x1812b4310: sub r10, r11
    r10 = t218;

    // 0x1812b4313: add rcx, r11
    rcx = t219;

    // 0x1812b4316: imul r10, qword ptr [rbp - 0x10]
    r10 = t220;

    // 0x1812b431b: add rcx, r10
    rcx = t221;

    // 0x1812b433f: mov rdx, rcx
    rdx = v12283;

    // 0x1812b4342: mov r15, rcx
    r15 = v12283;

    // 0x1812b4359: mov r14, r10
    r14 = v12291;

    // 0x1812b4367: mov r11, r10
    r11 = v12352;

    // 0x1812b4371: mov r11, r15
    r11 = v12300;

    // 0x1812b43b1: mov rdx, r14
    rdx = v12439;

    // 0x1812b43be: mov r14, rax
    r14 = v11632;

    // 0x1812b43c1: xor r14, r10
    r14 = v12448;

    // 0x1812b43c8: mov rcx, r14
    rcx = v12459;

    // 0x1812b43cf: mov r11, r14
    r11 = v12459;

    // 0x1812b43ed: mov r14, rax
    r14 = v11632;

    // 0x1812b43f0: mov r15, rax
    r15 = v11632;

    // 0x1812b43f3: xor r14, r10
    r14 = v12506;

    // 0x1812b43fa: mov rcx, r14
    rcx = v12519;

    // 0x1812b4401: mov r8, r14
    r8 = v12519;

    // 0x1812b442c: mov r12, rax
    r12 = v11632;

    // 0x1812b442f: xor r12, r14
    r12 = v12575;

    // 0x1812b4436: mov rcx, r12
    rcx = v12586;

    // 0x1812b443d: mov r11, r12
    r11 = v12586;

    // 0x1812b445b: xor rax, r14
    rax = v12633;

    // 0x1812b4462: mov rcx, rax
    rcx = v12642;

    // 0x1812b4469: mov r12, rax
    r12 = v12642;

    // 0x1812b449a: mov r10, rdx
    r10 = v12488;

    // 0x1812b44f3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11955;

    // 0x1812b450c: mov rax, qword ptr [rbp - 0x80]
    rax = v11935;

    // 0x1812b453a: imul rcx, r11
    rcx = v12729;

    // 0x1812b454f: imul rax, qword ptr [rbp - 0x10]
    rax = t222;

    // 0x1812b4562: mov r9, qword ptr [rbp - 0x68]
    r9 = v11617;

    // 0x1812b4566: mov rsi, r9
    rsi = v13050;

    // 0x1812b4569: xor rsi, rdx
    rsi = t223;

    // 0x1812b456c: imul rsi, rdx
    rsi = t224;

    // 0x1812b4570: mov rcx, rsi
    rcx = v13061;

    // 0x1812b4573: shr rcx, 0x3c
    rcx = t225;

    // 0x1812b4577: mov rax, rsi
    rax = v13061;

    // 0x1812b457a: shr rax, 0x20
    rax = t226;

    // 0x1812b457e: shr rax, cl
    rax = t227;

    // 0x1812b4581: xor rax, rsi
    rax = t228;

    // 0x1812b458e: mov r8, r9
    r8 = v13050;

    // 0x1812b4591: xor r8, rdi
    r8 = t229;

    // 0x1812b4594: imul r8, rdi
    r8 = t230;

    // 0x1812b4598: mov rcx, r8
    rcx = v13108;

    // 0x1812b459b: shr rcx, 0x3c
    rcx = t231;

    // 0x1812b459f: mov rsi, r8
    rsi = v13108;

    // 0x1812b45a2: shr rsi, 0x20
    rsi = t232;

    // 0x1812b45a6: shr rsi, cl
    rsi = t233;

    // 0x1812b45a9: imul rax, rdx
    rax = t234;

    // 0x1812b45ad: xor rsi, r8
    rsi = t235;

    // 0x1812b45b0: imul rsi, rdi
    rsi = t236;

    // 0x1812b45b4: xor rsi, rax
    rsi = t237;

    // 0x1812b45c1: mov r8, r9
    r8 = v13050;

    // 0x1812b45c4: mov r10, r9
    r10 = v13050;

    // 0x1812b45c7: xor r8, rdi
    r8 = t238;

    // 0x1812b45ca: imul r8, rdi
    r8 = t239;

    // 0x1812b45ce: mov rcx, r8
    rcx = v13172;

    // 0x1812b45d1: shr rcx, 0x3c
    rcx = t240;

    // 0x1812b45d5: mov r9, r8
    r9 = v13172;

    // 0x1812b45d8: shr r9, 0x20
    r9 = t241;

    // 0x1812b45dc: shr r9, cl
    r9 = t242;

    // 0x1812b45e9: add rdx, rsi
    rdx = t243;

    // 0x1812b45ec: xor r9, r8
    r9 = t244;

    // 0x1812b45ef: imul r9, rdi
    r9 = t245;

    // 0x1812b45f3: xor r9, rax
    r9 = t246;

    // 0x1812b4600: xor rsi, r9
    rsi = t247;

    // 0x1812b460d: mov r8, r10
    r8 = v13163;

    // 0x1812b4610: xor r8, rdi
    r8 = t248;

    // 0x1812b4613: imul r8, rdi
    r8 = t249;

    // 0x1812b4617: mov rcx, r8
    rcx = v13249;

    // 0x1812b461a: shr rcx, 0x3c
    rcx = t250;

    // 0x1812b461e: mov r9, r8
    r9 = v13249;

    // 0x1812b4621: shr r9, 0x20
    r9 = t251;

    // 0x1812b4625: shr r9, cl
    r9 = t252;

    // 0x1812b4628: xor r9, r8
    r9 = t253;

    // 0x1812b462b: imul r9, rdi
    r9 = t254;

    // 0x1812b462f: xor r9, rax
    r9 = t255;

    // 0x1812b463c: xor rcx, r9
    rcx = t256;

    // 0x1812b4641: or rcx, rsi
    rcx = t257;

    // 0x1812b4644: sete dil
    rdi = t258;

    // 0x1812b4652: mov r8, r10
    r8 = v13163;

    // 0x1812b4655: xor r8, rsi
    r8 = t259;

    // 0x1812b4658: imul r8, rsi
    r8 = t260;

    // 0x1812b465c: mov rcx, r8
    rcx = v13332;

    // 0x1812b465f: shr rcx, 0x3c
    rcx = t261;

    // 0x1812b4663: mov r9, r8
    r9 = v13332;

    // 0x1812b4666: shr r9, 0x20
    r9 = t262;

    // 0x1812b466a: shr r9, cl
    r9 = t263;

    // 0x1812b466d: xor r9, r8
    r9 = t264;

    // 0x1812b4670: imul r9, rsi
    r9 = t265;

    // 0x1812b4674: xor r9, rax
    r9 = t266;

    // 0x1812b4687: sete r11b
    r11 = t267;

    // 0x1812b468b: and r11d, edi
    r11 = t268;

    // 0x1812b468e: imul r11, rdx
    r11 = t269;

    // 0x1812b469c: mov r13, qword ptr [rbp - 0x40]
    r13 = v12283;

    // 0x1812b46a0: mov r8, r13
    r8 = v13412;

    // 0x1812b46a3: xor r8, rax
    r8 = v13410;

    // 0x1812b46aa: mov rcx, r8
    rcx = v13423;

    // 0x1812b46b1: mov rdi, r8
    rdi = v13423;

    // 0x1812b46c5: mov r10, r13
    r10 = v13412;

    // 0x1812b46c8: xor r10, r9
    r10 = v13452;

    // 0x1812b46cf: mov rcx, r10
    rcx = v13463;

    // 0x1812b46d6: mov rdx, r10
    rdx = v13463;

    // 0x1812b4708: mov r8, r13
    r8 = v13412;

    // 0x1812b470b: xor r8, rdi
    r8 = v13530;

    // 0x1812b4712: mov rcx, r8
    rcx = v13541;

    // 0x1812b4719: mov r9, r8
    r9 = v13541;

    // 0x1812b4744: sub r15, r11
    r15 = t270;

    // 0x1812b4747: add r15, 0x2c5b8
    r15 = t271;

    // 0x1812b474e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11394;

    // 0x1812b4752: mov edi, esi
    rdi = t272;

    // 0x1812b4754: mov esi, dword ptr [rbp - 0x18]
    rsi = t273;

    // 0x1812b4757: and edi, esi
    rdi = t274;

    // 0x1812b4759: movzx r8d, dil
    r8 = t275;

    // 0x1812b4763: and dil, sil
    rdi = t276;

    // 0x1812b4766: movzx edi, dil
    rdi = t277;

    // 0x1812b476e: or rdi, r8
    rdi = t278;

    // 0x1812b4778: imul r15, rdi
    r15 = t279;

    // 0x1812b478c: mov r8, r13
    r8 = v13412;

    // 0x1812b478f: xor r8, rdi
    r8 = v13701;

    // 0x1812b4796: mov rcx, r8
    rcx = v13712;

    // 0x1812b479d: mov r9, r8
    r9 = v13712;

    // 0x1812b47c7: mov r9, rdi
    r9 = v13783;

    // 0x1812b47d4: mov r8, r13
    r8 = v13412;

    // 0x1812b47d7: xor r8, rdi
    r8 = v13787;

    // 0x1812b47de: mov rcx, r8
    rcx = v13798;

    // 0x1812b47e5: mov rbx, r8
    rbx = v13798;

    // 0x1812b480a: lea r10, [r11 + r15]
    r10 = t280;

    // 0x1812b480e: mov rax, rbx
    rax = v13858;

    // 0x1812b4811: sub rax, r10
    rax = t281;

    // 0x1812b481e: add r14, rax
    r14 = t282;

    // 0x1812b4821: mov rax, qword ptr [rbp - 0x30]
    rax = v12236;

    // 0x1812b4825: and al, sil
    rax = t276;

    // 0x1812b482c: movzx eax, al
    rax = t283;

    // 0x1812b4833: add r10, r14
    r10 = v13876;

    // 0x1812b4840: sub r8, r10
    r8 = t284;

    // 0x1812b4843: imul r8, rax
    r8 = t285;

    // 0x1812b4851: sub r9, r10
    r9 = t286;

    // 0x1812b4854: sub r9, r8
    r9 = t287;

    // 0x1812b4861: mov r13, qword ptr [rbp - 0x70]
    r13 = v11381;

    // 0x1812b4865: mov rdx, r13
    rdx = v13968;

    // 0x1812b4868: xor rdx, rbx
    rdx = t288;

    // 0x1812b486b: imul rdx, rbx
    rdx = t289;

    // 0x1812b486f: mov rcx, rdx
    rcx = v13979;

    // 0x1812b4872: shr rcx, 0x3c
    rcx = t290;

    // 0x1812b4876: mov rax, rdx
    rax = v13979;

    // 0x1812b4879: shr rax, 0x20
    rax = t291;

    // 0x1812b487d: shr rax, cl
    rax = t292;

    // 0x1812b4880: xor rax, rdx
    rax = t293;

    // 0x1812b488d: mov rdx, r13
    rdx = v13968;

    // 0x1812b4890: xor rdx, rdi
    rdx = t294;

    // 0x1812b4893: imul rdx, rdi
    rdx = t295;

    // 0x1812b4897: mov rcx, rdx
    rcx = v14026;

    // 0x1812b489a: shr rcx, 0x3c
    rcx = t296;

    // 0x1812b489e: mov rsi, rdx
    rsi = v14026;

    // 0x1812b48a1: shr rsi, 0x20
    rsi = t297;

    // 0x1812b48a5: shr rsi, cl
    rsi = t298;

    // 0x1812b48a8: imul rax, rbx
    rax = t299;

    // 0x1812b48ac: xor rsi, rdx
    rsi = t300;

    // 0x1812b48af: imul rsi, rdi
    rsi = t301;

    // 0x1812b48b3: xor rax, rsi
    rax = t302;

    // 0x1812b48c0: mov rdi, r13
    rdi = v13968;

    // 0x1812b48c3: xor rdi, rdx
    rdi = t303;

    // 0x1812b48c6: imul rdi, rdx
    rdi = t304;

    // 0x1812b48ca: mov rcx, rdi
    rcx = v14088;

    // 0x1812b48cd: shr rcx, 0x3c
    rcx = t305;

    // 0x1812b48d1: mov rbx, rdi
    rbx = v14088;

    // 0x1812b48d4: shr rbx, 0x20
    rbx = t306;

    // 0x1812b48d8: shr rbx, cl
    rbx = t307;

    // 0x1812b48e5: xor rcx, rax
    rcx = t308;

    // 0x1812b48e8: xor rbx, rdi
    rbx = t309;

    // 0x1812b48eb: imul rbx, rdx
    rbx = t310;

    // 0x1812b48ef: xor rbx, rsi
    rbx = t311;

    // 0x1812b48fc: xor rax, rbx
    rax = t312;

    // 0x1812b48ff: or rax, rcx
    rax = t313;

    // 0x1812b490c: mov rdi, r13
    rdi = v13968;

    // 0x1812b490f: xor rdi, rdx
    rdi = t314;

    // 0x1812b4912: imul rdi, rdx
    rdi = t315;

    // 0x1812b4916: mov rcx, rdi
    rcx = v14171;

    // 0x1812b4919: shr rcx, 0x3c
    rcx = t316;

    // 0x1812b491d: mov rbx, rdi
    rbx = v14171;

    // 0x1812b4920: shr rbx, 0x20
    rbx = t317;

    // 0x1812b4924: shr rbx, cl
    rbx = t318;

    // 0x1812b4927: xor rbx, rdi
    rbx = t319;

    // 0x1812b492a: imul rbx, rdx
    rbx = t320;

    // 0x1812b492e: xor rbx, rsi
    rbx = t321;

    // 0x1812b493b: xor rcx, rbx
    rcx = t322;

    // 0x1812b493e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11394;

    // 0x1812b4942: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11450;

    // 0x1812b4946: and dl, bl
    rdx = t323;

    // 0x1812b4948: movzx edx, dl
    rdx = t324;

    // 0x1812b494f: imul r9, rdx
    r9 = t325;

    // 0x1812b4955: or rcx, rax
    rcx = t326;

    // 0x1812b4958: mov rax, qword ptr [rbp - 0x28]
    rax = v12488;

    // 0x1812b495c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13000;

    // 0x1812b4964: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13033;

    // 0x1812b4970: sete dl
    rdx = t327;

    // 0x1812b4973: and ebx, edx
    rbx = t328;

    // 0x1812b497f: xor r13, rdi
    r13 = t329;

    // 0x1812b4982: imul r13, rdi
    r13 = t330;

    // 0x1812b4986: mov rcx, r13
    rcx = v14311;

    // 0x1812b4989: shr rcx, 0x3c
    rcx = t331;

    // 0x1812b498d: mov rax, r13
    rax = v14311;

    // 0x1812b4990: shr rax, 0x20
    rax = t332;

    // 0x1812b4994: shr rax, cl
    rax = t333;

    // 0x1812b4997: xor rax, r13
    rax = t334;

    // 0x1812b499a: imul rax, rdi
    rax = t335;

    // 0x1812b499e: xor rax, rsi
    rax = t336;

    // 0x1812b49a5: sub rax, r10
    rax = t337;

    // 0x1812b49a8: sub rax, r8
    rax = t338;

    // 0x1812b49ab: sub rax, r9
    rax = t339;

    // 0x1812b49b8: add rcx, rax
    rcx = t340;

    // 0x1812b49bb: add r11, qword ptr [rbp - 0x98]
    r11 = t341;

    // 0x1812b49c2: add r11, r15
    r11 = t342;

    // 0x1812b49c5: add r11, r14
    r11 = v14411;

    // 0x1812b49c8: add r11, r8
    r11 = t343;

    // 0x1812b49cb: add r11, r9
    r11 = t344;

    // 0x1812b49d8: add rax, r11
    rax = t345;

    // 0x1812b49db: imul rcx, rbx
    rcx = t346;

    // 0x1812b49df: mov rdi, rbx
    rdi = v14295;

    // 0x1812b49e6: add rax, rcx
    rax = t347;

    // 0x1812b49f2: mov r13, qword ptr [rbp - 0x20]
    r13 = v14279;

    // 0x1812b4a27: mov r10, r9
    r10 = v14580;

    // 0x1812b4a2e: or rax, r10
    rax = v14590;

    // 0x1812b4a3d: sete r11b
    r11 = t348;

    // 0x1812b4a6d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11355;

    // 0x1812b4a74: sub rax, r8
    rax = t349;

    // 0x1812b4a77: add rax, rdx
    rax = v14694;

    // 0x1812b4a7a: imul rax, qword ptr [rbp - 0x10]
    rax = t350;

    // 0x1812b4a7f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12283;

    // 0x1812b4ab5: mov r10, r9
    r10 = v14803;

    // 0x1812b4abc: or rdx, r10
    rdx = v14813;

    // 0x1812b4abf: mov r10, qword ptr [rbp - 0xc0]
    r10 = v12313;

    // 0x1812b4acf: mov r14, r10
    r14 = v14829;

    // 0x1812b4af9: mov rsi, r8
    rsi = v14692;

    // 0x1812b4afc: sub rdx, r8
    rdx = t349;

    // 0x1812b4aff: add rdx, rcx
    rdx = v14917;

    // 0x1812b4b02: sub rdx, rax
    rdx = t351;

    // 0x1812b4b05: imul rdx, qword ptr [rbp - 0x58]
    rdx = t352;

    // 0x1812b4b0a: add rdx, rax
    rdx = t353;

    // 0x1812b4b0d: add rsi, rdx
    rsi = t354;

    // 0x1812b4b10: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14240;

    // 0x1812b4b14: or rcx, rdi
    rcx = t355;

    // 0x1812b4b1b: or rcx, qword ptr [rbp - 0x60]
    rcx = v14963;

    // 0x1812b4b1f: mov r9, rcx
    r9 = v14981;

    // 0x1812b4b22: mov rdi, qword ptr [rbp - 0x30]
    rdi = v13913;

    // 0x1812b4b26: or r9, rdi
    r9 = t356;

    // 0x1812b4b29: neg rdx
    rdx = t357;

    // 0x1812b4b2c: imul rdx, r9
    rdx = t358;

    // 0x1812b4b30: add rdx, rsi
    rdx = t359;

    // 0x1812b4b33: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11237;

    // 0x1812b4b3a: mov rax, qword ptr [rbp - 0x28]
    rax = v14470;

    // 0x1812b4b4f: mov r13, qword ptr [rbp - 0x50]
    r13 = v11394;

    // 0x1812b4b53: xor rdx, r13
    rdx = t360;

    // 0x1812b4b60: add r8, rdx
    r8 = t361;

    // 0x1812b4b63: mov edx, r13d
    rdx = t362;

    // 0x1812b4b66: not dl
    rdx = t363;

    // 0x1812b4b68: mov bl, byte ptr [rbp - 3]
    rbx = t364;

    // 0x1812b4b6b: or dl, bl
    rdx = t365;

    // 0x1812b4b6d: mov al, byte ptr [rbp - 1]
    rax = t366;

    // 0x1812b4b70: not al
    rax = t367;

    // 0x1812b4b72: or al, bl
    rax = t368;

    // 0x1812b4b74: and al, dl
    rax = t369;

    // 0x1812b4b76: mov rdx, r8
    rdx = v15058;

    // 0x1812b4b79: xor rdx, qword ptr [rbp - 0x90]
    rdx = t370;

    // 0x1812b4b80: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11381;

    // 0x1812b4b84: sub rsi, rdx
    rsi = t371;

    // 0x1812b4b87: movzx ebx, al
    rbx = t372;

    // 0x1812b4b8a: and ebx, 1
    rbx = t373;

    // 0x1812b4b8d: or rbx, r9
    rbx = t374;

    // 0x1812b4b90: imul rsi, rbx
    rsi = t375;

    // 0x1812b4b94: add rsi, rdx
    rsi = t376;

    // 0x1812b4b9b: mov rax, qword ptr [rbp - 0x78]
    rax = v12510;

    // 0x1812b4bb3: mov rax, qword ptr [rbp - 0x88]
    rax = v11955;

    // 0x1812b4bbd: mov r11, rax
    r11 = v15191;

    // 0x1812b4bc4: or rsi, r11
    rsi = v15165;

    // 0x1812b4bec: mov r11, qword ptr [rbp - 0xd8]
    r11 = v11550;

    // 0x1812b4bf3: sub rsi, r11
    rsi = t377;

    // 0x1812b4bf6: add rsi, r10
    rsi = v15259;

    // 0x1812b4bf9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v12868;

    // 0x1812b4c04: or r12, r10
    r12 = v12851;

    // 0x1812b4c13: sub r12, r11
    r12 = t378;

    // 0x1812b4c16: add r12, r10
    r12 = v15307;

    // 0x1812b4c19: imul rsi, qword ptr [rbp - 0x10]
    rsi = t379;

    // 0x1812b4c1e: sub r12, rsi
    r12 = t380;

    // 0x1812b4c21: mov r15, qword ptr [rbp - 0x58]
    r15 = v13657;

    // 0x1812b4c25: imul r12, r15
    r12 = t381;

    // 0x1812b4c29: add r12, rsi
    r12 = t382;

    // 0x1812b4c2c: mov rsi, r11
    rsi = v15257;

    // 0x1812b4c2f: add rsi, r12
    rsi = t383;

    // 0x1812b4c32: neg r12
    r12 = t384;

    // 0x1812b4c35: imul r12, r9
    r12 = t385;

    // 0x1812b4c39: add r12, rsi
    r12 = t386;

    // 0x1812b4c43: mov rax, qword ptr [rbp - 0xb0]
    rax = v13670;

    // 0x1812b4c4a: mov rsi, rax
    rsi = v15390;

    // 0x1812b4c4d: mov r12, rdi
    r12 = v14990;

    // 0x1812b4c50: or rsi, rdi
    rsi = t387;

    // 0x1812b4c53: or rsi, rcx
    rsi = t388;

    // 0x1812b4c56: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11563;

    // 0x1812b4c5d: mov r10, qword ptr [rbp - 0x68]
    r10 = v11617;

    // 0x1812b4c61: sub rcx, r10
    rcx = t389;

    // 0x1812b4c64: imul rsi, rcx
    rsi = t390;

    // 0x1812b4c68: add rsi, r10
    rsi = t391;

    // 0x1812b4c7c: xor rsi, r13
    rsi = t392;

    // 0x1812b4c7f: mov ecx, r13d
    rcx = t393;

    // 0x1812b4c82: xor cl, 0xb4
    rcx = t394;

    // 0x1812b4c85: add cl, 0x62
    rcx = t395;

    // 0x1812b4c88: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14279;

    // 0x1812b4c8f: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11578;

    // 0x1812b4c96: sub rdi, r10
    rdi = t396;

    // 0x1812b4c99: mov r11, qword ptr [rbp - 0x40]
    r11 = v12283;

    // 0x1812b4ca0: imul rdi, qword ptr [rbp - 0x10]
    rdi = t397;

    // 0x1812b4ca5: sub r11, r10
    r11 = t396;

    // 0x1812b4ca8: sub r11, rdi
    r11 = t398;

    // 0x1812b4cab: imul r11, r15
    r11 = t399;

    // 0x1812b4caf: add r11, rdi
    r11 = t400;

    // 0x1812b4cb2: add r10, r11
    r10 = t401;

    // 0x1812b4cb5: neg r11
    r11 = t402;

    // 0x1812b4cb8: imul r11, r9
    r11 = t403;

    // 0x1812b4cbc: add r11, r10
    r11 = t404;

    // 0x1812b4cc6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11591;

    // 0x1812b4ccd: sub rcx, rdx
    rcx = t405;

    // 0x1812b4cd0: imul rcx, rbx
    rcx = t406;

    // 0x1812b4cd4: add rcx, rdx
    rcx = t407;

    // 0x1812b4cde: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v11604;

    // 0x1812b4ce5: sub r8, rbx
    r8 = v15058;

    // 0x1812b4ce8: mov r15, rax
    r15 = v15390;

    // 0x1812b4ceb: imul r8, rax
    r8 = t408;

    // 0x1812b4cf9: imul rcx, rax
    rcx = t409;

    // 0x1812b4d07: imul r15, rax
    r15 = t410;

    // 0x1812b4d15: mov r13, qword ptr [rbp - 0xa8]
    r13 = v13858;

    // 0x1812b4d1f: mov r10, r12
    r10 = v15394;

    // 0x1812b4d22: imul r9, r12
    r9 = t411;

    // 0x1812b4d30: add rdx, r15
    rdx = t412;

    // 0x1812b4d33: mov rax, qword ptr [rbp - 0x60]
    rax = v13829;

    // 0x1812b4d3b: sub r15, rdx
    r15 = v15628;

    // 0x1812b4d48: add rdi, r15
    rdi = t413;

    // 0x1812b4d4b: imul rdi, r12
    rdi = t414;

    // 0x1812b4d4f: or r10, rax
    r10 = v15644;

    // 0x1812b4d52: mov r11, qword ptr [rbp - 0x78]
    r11 = v12510;

    // 0x1812b4d56: sub r11, rbx
    r11 = v15695;

    // 0x1812b4d59: sub r11, r8
    r11 = t415;

    // 0x1812b4d5c: imul r11, r10
    r11 = t416;

    // 0x1812b4d60: add r11, r8
    r11 = t417;

    // 0x1812b4d63: mov rax, rbx
    rax = v15604;

    // 0x1812b4d66: add rax, r11
    rax = v15717;

    // 0x1812b4d69: neg r11
    r11 = t418;

    // 0x1812b4d6c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v14963;

    // 0x1812b4d70: imul r11, rbx
    r11 = t419;

    // 0x1812b4d74: add r11, rax
    r11 = t420;

    // 0x1812b4d7e: mov r8, r13
    r8 = v15634;

    // 0x1812b4d81: sub rsi, r13
    rsi = t421;

    // 0x1812b4d84: mov r10, qword ptr [rbp - 0x98]
    r10 = v11342;

    // 0x1812b4d8b: sub rsi, r9
    rsi = t422;

    // 0x1812b4d8e: sub rsi, r10
    rsi = t423;

    // 0x1812b4d9b: add rax, rsi
    rax = t424;

    // 0x1812b4d9e: add r8, r10
    r8 = t425;

    // 0x1812b4da1: add r8, r9
    r8 = t426;

    // 0x1812b4dae: add rsi, r8
    rsi = t427;

    // 0x1812b4db1: imul rax, rbx
    rax = t428;

    // 0x1812b4db5: add rsi, rax
    rsi = t429;

    // 0x1812b4dc9: add rax, qword ptr [rbp - 0x38]
    rax = t430;

    // 0x1812b4dcd: imul rax, qword ptr [rbp - 0x48]
    rax = t431;

    // 0x1812b4dd2: mov r9, qword ptr [rbp - 0xf8]
    r9 = v11368;

    // 0x1812b4dd9: add r10, r9
    r10 = t432;

    // 0x1812b4de6: add rsi, r10
    rsi = t433;

    // 0x1812b4de9: add rsi, rax
    rsi = t434;

    // 0x1812b4df3: mov rsi, r15
    rsi = v15666;

    // 0x1812b4df6: sub rsi, rdi
    rsi = t435;

    // 0x1812b4e03: add rax, rsi
    rax = t436;

    // 0x1812b4e06: imul rax, rbx
    rax = t437;

    // 0x1812b4e0a: add rcx, r9
    rcx = t438;

    // 0x1812b4e0d: add rcx, rdx
    rcx = v15932;

    // 0x1812b4e10: add rcx, rdi
    rcx = t439;

    // 0x1812b4e13: add rcx, rax
    rcx = t440;

    // 0x1812b4e20: add rax, rcx
    rax = t441;

    // 0x1812b4e23: add rax, qword ptr [rbp - 0x28]
    rax = t442;

    // 0x1812b4e27: mov r12, r14
    r12 = v15019;

    // 0x1812b4e31: pop rbp
    rbp = v10414;

    // 0x1803bb0f4: mov rsp, r12
    rsp = v15982;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9448;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15011;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15140;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15371;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15426;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10088;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15552;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10192;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15585;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15749;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803bb104: ret
    rsp = 0x7fff001ff1c0;

    // 0x1803b1d42: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b1d47;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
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
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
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
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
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
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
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
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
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
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b1d51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a4ef9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a4f07: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801a4f1c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1812b400d: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812b401c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1812b4028: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t527;
    *(uint8_t*)0x7fff001fed66 = t528;
    *(uint8_t*)0x7fff001fed65 = t529;
    *(uint8_t*)0x7fff001fed64 = t530;
    *(uint8_t*)0x7fff001fed63 = t531;
    *(uint8_t*)0x7fff001fed62 = t532;
    *(uint8_t*)0x7fff001fed61 = t533;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x1812b4034: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x1812b4040: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t534;
    *(uint8_t*)0x7fff001fedc6 = t535;
    *(uint8_t*)0x7fff001fedc5 = t536;
    *(uint8_t*)0x7fff001fedc4 = t537;
    *(uint8_t*)0x7fff001fedc3 = t538;
    *(uint8_t*)0x7fff001fedc2 = t539;
    *(uint8_t*)0x7fff001fedc1 = t540;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x1812b4081: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd69da4f4f7d0a954;

    // 0x1812b4088: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2913;

    // 0x1812b4098: cmp r11, rax
    *(bytes<0>*)<sym> = 0x263bcac06f82e5e0;

    // 0x1812b409e: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1812b40ab: cmp r11, rax
    *(bytes<0>*)<sym> = 0x263bcac06f82e5df;

    // 0x1812b40ae: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2857;

    // 0x1812b40be: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2986;

    // 0x1812b40d1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t541;
    *(uint8_t*)0x7fff001fed5e = t542;
    *(uint8_t*)0x7fff001fed5d = t543;
    *(uint8_t*)0x7fff001fed5c = t544;
    *(uint8_t*)0x7fff001fed5b = t545;
    *(uint8_t*)0x7fff001fed5a = t546;
    *(uint8_t*)0x7fff001fed59 = t547;
    *(uint64_t*)0x7fff001fed58 = v3011;

    // 0x1812b40e0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t548;
    *(uint8_t*)0x7fff001fed56 = t549;
    *(uint8_t*)0x7fff001fed55 = t550;
    *(uint8_t*)0x7fff001fed54 = t551;
    *(uint8_t*)0x7fff001fed53 = t552;
    *(uint8_t*)0x7fff001fed52 = t553;
    *(uint8_t*)0x7fff001fed51 = t554;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x1812b40f7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t555;
    *(uint8_t*)0x7fff001fed4e = t556;
    *(uint8_t*)0x7fff001fed4d = t557;
    *(uint8_t*)0x7fff001fed4c = t558;
    *(uint8_t*)0x7fff001fed4b = t559;
    *(uint8_t*)0x7fff001fed4a = t560;
    *(uint8_t*)0x7fff001fed49 = t561;
    *(uint64_t*)0x7fff001fed48 = v3039;

    // 0x1812b4106: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t562;
    *(uint8_t*)0x7fff001feda6 = t563;
    *(uint8_t*)0x7fff001feda5 = t564;
    *(uint8_t*)0x7fff001feda4 = t565;
    *(uint8_t*)0x7fff001feda3 = t566;
    *(uint8_t*)0x7fff001feda2 = t567;
    *(uint8_t*)0x7fff001feda1 = t568;
    *(uint64_t*)0x7fff001feda0 = v3052;

    // 0x1812b4115: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3065;

    // 0x1812b4124: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x1812b424f: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3396;

    // 0x1812b425d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3416;

    // 0x1812b4284: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b428d: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b429e: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1812b42ab: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b42b9: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b430c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3697;

    // 0x1812b4345: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3744;

    // 0x1812b434d: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3774;

    // 0x1812b4356: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b437b: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4386: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b449d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3949;

    // 0x1812b44b6: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3971;

    // 0x1812b44c4: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1812b44d4: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b44ef: cmp r12d, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b44fd: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4329;

    // 0x1812b4509: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b453e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4461;

    // 0x1812b4554: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4494;

    // 0x1812b4684: cmp r9, rax
    *(bytes<0>*)<sym> = 0xae88ce6a779979fe;

    // 0x1812b475d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5088;

    // 0x1812b476a: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5110;

    // 0x1812b4771: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5123;

    // 0x1812b47c0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x98beb5645f6073e4;

    // 0x1812b47f5: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5282;

    // 0x1812b4803: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5311;

    // 0x1812b482f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5364;

    // 0x1812b494b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5689;

    // 0x1812b496c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5728;

    // 0x1812b49a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t569;
    *(uint8_t*)0x7fff001fedfe = t570;
    *(uint8_t*)0x7fff001fedfd = t571;
    *(uint8_t*)0x7fff001fedfc = t572;
    *(uint8_t*)0x7fff001fedfb = t573;
    *(uint8_t*)0x7fff001fedfa = t574;
    *(uint8_t*)0x7fff001fedf9 = t575;
    *(uint64_t*)0x7fff001fedf8 = v5799;

    // 0x1812b49e2: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5743;

    // 0x1812b49e9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5918;

    // 0x1812b4a14: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4a1b: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812b4a44: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4aa2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4aaa: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812b4ad9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4b17: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6411;

    // 0x1812b4b3e: mov qword ptr [r14], rax
    *(uint64_t*)0x7fff001fee40 = v6469;

    // 0x1812b4b41: mov qword ptr [r14 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t576;
    *(uint8_t*)0x7fff001fee7e = t577;
    *(uint8_t*)0x7fff001fee7d = t578;
    *(uint8_t*)0x7fff001fee7c = t579;
    *(uint8_t*)0x7fff001fee7b = t580;
    *(uint8_t*)0x7fff001fee7a = t581;
    *(uint8_t*)0x7fff001fee79 = t582;
    *(uint64_t*)0x7fff001fee78 = v6459;

    // 0x1812b4b97: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t583;
    *(uint8_t*)0x7fff001feebe = t584;
    *(uint8_t*)0x7fff001feebd = t585;
    *(uint8_t*)0x7fff001feebc = t586;
    *(uint8_t*)0x7fff001feebb = t587;
    *(uint8_t*)0x7fff001feeba = t588;
    *(uint8_t*)0x7fff001feeb9 = t589;
    *(uint64_t*)0x7fff001feeb8 = v6584;

    // 0x1812b4bac: cmp esi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4bc7: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4c3c: mov qword ptr [r14 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t590;
    *(uint8_t*)0x7fff001feec6 = t591;
    *(uint8_t*)0x7fff001feec5 = t592;
    *(uint8_t*)0x7fff001feec4 = t593;
    *(uint8_t*)0x7fff001feec3 = t594;
    *(uint8_t*)0x7fff001feec2 = t595;
    *(uint8_t*)0x7fff001feec1 = t596;
    *(uint64_t*)0x7fff001feec0 = v6815;

    // 0x1812b4c6b: mov qword ptr [r14 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t597;
    *(uint8_t*)0x7fff001feee6 = t598;
    *(uint8_t*)0x7fff001feee5 = t599;
    *(uint8_t*)0x7fff001feee4 = t600;
    *(uint8_t*)0x7fff001feee3 = t601;
    *(uint8_t*)0x7fff001feee2 = t602;
    *(uint8_t*)0x7fff001feee1 = t603;
    *(uint64_t*)0x7fff001feee0 = v6870;

    // 0x1812b4cbf: mov qword ptr [r14 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t604;
    *(uint8_t*)0x7fff001fef0e = t605;
    *(uint8_t*)0x7fff001fef0d = t606;
    *(uint8_t*)0x7fff001fef0c = t607;
    *(uint8_t*)0x7fff001fef0b = t608;
    *(uint8_t*)0x7fff001fef0a = t609;
    *(uint8_t*)0x7fff001fef09 = t610;
    *(uint64_t*)0x7fff001fef08 = v6995;

    // 0x1812b4cd7: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t611;
    *(uint8_t*)0x7fff001fef66 = t612;
    *(uint8_t*)0x7fff001fef65 = t613;
    *(uint8_t*)0x7fff001fef64 = t614;
    *(uint8_t*)0x7fff001fef63 = t615;
    *(uint8_t*)0x7fff001fef62 = t616;
    *(uint8_t*)0x7fff001fef61 = t617;
    *(uint64_t*)0x7fff001fef60 = v7028;

    // 0x1812b4d77: mov qword ptr [r14 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v7192;

    // 0x1812b4db8: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7279;

    // 0x1812b4dec: mov qword ptr [r14 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7332;

    // 0x181341ffa: push rbp
    *(uint8_t*)0x7fff001fee37 = t618;
    *(uint8_t*)0x7fff001fee36 = t619;
    *(uint8_t*)0x7fff001fee35 = t620;
    *(uint8_t*)0x7fff001fee34 = t621;
    *(uint8_t*)0x7fff001fee33 = t622;
    *(uint8_t*)0x7fff001fee32 = t623;
    *(uint8_t*)0x7fff001fee31 = t624;
    *(uint64_t*)0x7fff001fee30 = v7435;

    // 0x181342005: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v7425;

    // 0x18134202e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x51961c76f695ed52;

    // 0x18134205c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7527;

    // 0x18134207a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7557;

    // 0x18134208e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xd4;
    *(uint8_t*)0x7fff001fee0e = 0x4b;
    *(uint8_t*)0x7fff001fee0d = 0x38;
    *(uint8_t*)0x7fff001fee0c = 0xf9;
    *(uint8_t*)0x7fff001fee0b = 0x42;
    *(uint8_t*)0x7fff001fee0a = 0xae;
    *(uint8_t*)0x7fff001fee09 = 0x62;
    *(uint64_t*)0x7fff001fee08 = v7477;

    // 0x1813420bf: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7635;

    // 0x1813421bb: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7475;

    // 0x1813421fc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7986;

    // 0x181342204: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v8001;

    // 0x181342210: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8018;

    // 0x181342218: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8033;

    // 0x181342220: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v8048;

    // 0x181342228: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v8063;

    // 0x18134222f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0xb9;
    *(uint8_t*)0x7fff001fedad = 0x3;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x20;
    *(uint8_t*)0x7fff001fedaa = 0xb5;
    *(uint8_t*)0x7fff001feda9 = 0x9b;
    *(uint64_t*)0x7fff001feda8 = v8078;

    // 0x181342285: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc57ec00262e2ea18;

    // 0x181342292: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8194;

    // 0x1813422aa: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7de91b430ac2bdec;

    // 0x181342366: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8428;

    // 0x181342394: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t625;
    *(uint8_t*)0x7fff001fedc6 = t626;
    *(uint8_t*)0x7fff001fedc5 = t627;
    *(uint8_t*)0x7fff001fedc4 = t628;
    *(uint8_t*)0x7fff001fedc3 = t629;
    *(uint8_t*)0x7fff001fedc2 = t630;
    *(uint8_t*)0x7fff001fedc1 = t631;
    *(uint64_t*)0x7fff001fedc0 = v8239;

    // 0x1813423b3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xaf;
    *(uint8_t*)0x7fff001fedd6 = 0x96;
    *(uint8_t*)0x7fff001fedd5 = 0x15;
    *(uint8_t*)0x7fff001fedd4 = 0x3b;
    *(uint8_t*)0x7fff001fedd3 = 0x9d;
    *(uint8_t*)0x7fff001fedd2 = 0x9b;
    *(uint8_t*)0x7fff001fedd1 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v8522;

    // 0x1813423bb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t632;
    *(uint8_t*)0x7fff001fedce = t633;
    *(uint8_t*)0x7fff001fedcd = t634;
    *(uint8_t*)0x7fff001fedcc = t635;
    *(uint8_t*)0x7fff001fedcb = t636;
    *(uint8_t*)0x7fff001fedca = t637;
    *(uint8_t*)0x7fff001fedc9 = t638;
    *(uint64_t*)0x7fff001fedc8 = v8535;

    // 0x1813423c3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t639;
    *(uint8_t*)0x7fff001fede6 = t640;
    *(uint8_t*)0x7fff001fede5 = t641;
    *(uint8_t*)0x7fff001fede4 = t642;
    *(uint8_t*)0x7fff001fede3 = t643;
    *(uint8_t*)0x7fff001fede2 = t644;
    *(uint8_t*)0x7fff001fede1 = t645;
    *(uint64_t*)0x7fff001fede0 = v8548;

    // 0x1813423cb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v8561;

    // 0x1813423d6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t646;
    *(uint8_t*)0x7fff001fed7e = t647;
    *(uint8_t*)0x7fff001fed7d = t648;
    *(uint8_t*)0x7fff001fed7c = t649;
    *(uint8_t*)0x7fff001fed7b = t650;
    *(uint8_t*)0x7fff001fed7a = t651;
    *(uint8_t*)0x7fff001fed79 = t652;
    *(uint64_t*)0x7fff001fed78 = v8574;

    // 0x1813423e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t653;
    *(uint8_t*)0x7fff001fed76 = t654;
    *(uint8_t*)0x7fff001fed75 = t655;
    *(uint8_t*)0x7fff001fed74 = t656;
    *(uint8_t*)0x7fff001fed73 = t657;
    *(uint8_t*)0x7fff001fed72 = t658;
    *(uint8_t*)0x7fff001fed71 = t659;
    *(uint64_t*)0x7fff001fed70 = v8587;

    // 0x1813423f2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t660;
    *(uint8_t*)0x7fff001fed86 = t661;
    *(uint8_t*)0x7fff001fed85 = t662;
    *(uint8_t*)0x7fff001fed84 = t663;
    *(uint8_t*)0x7fff001fed83 = t664;
    *(uint8_t*)0x7fff001fed82 = t665;
    *(uint8_t*)0x7fff001fed81 = t666;
    *(uint64_t*)0x7fff001fed80 = v8600;

    // 0x181342400: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t667;
    *(uint8_t*)0x7fff001fed6e = t668;
    *(uint8_t*)0x7fff001fed6d = t669;
    *(uint8_t*)0x7fff001fed6c = t670;
    *(uint8_t*)0x7fff001fed6b = t671;
    *(uint8_t*)0x7fff001fed6a = t672;
    *(uint8_t*)0x7fff001fed69 = t673;
    *(uint64_t*)0x7fff001fed68 = v8613;

    // 0x18134240e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t674;
    *(uint8_t*)0x7fff001fedb6 = t675;
    *(uint8_t*)0x7fff001fedb5 = t676;
    *(uint8_t*)0x7fff001fedb4 = t677;
    *(uint8_t*)0x7fff001fedb3 = t678;
    *(uint8_t*)0x7fff001fedb2 = t679;
    *(uint8_t*)0x7fff001fedb1 = t680;
    *(uint64_t*)0x7fff001fedb0 = v8626;

    // 0x181342419: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t681;
    *(uint8_t*)0x7fff001fed96 = t682;
    *(uint8_t*)0x7fff001fed95 = t683;
    *(uint8_t*)0x7fff001fed94 = t684;
    *(uint8_t*)0x7fff001fed93 = t685;
    *(uint8_t*)0x7fff001fed92 = t686;
    *(uint8_t*)0x7fff001fed91 = t687;
    *(uint64_t*)0x7fff001fed90 = v8639;

    // 0x18134242f: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001ff078 = v8656;

    // 0x18134244a: cmp r14, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x181342457: movzx ecx, dil
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x18134245b: and r9d, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x181342461: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t692;
    *(uint8_t*)0x7fff001fee06 = t693;
    *(uint8_t*)0x7fff001fee05 = t694;
    *(uint8_t*)0x7fff001fee04 = t695;
    *(uint8_t*)0x7fff001fee03 = t696;
    *(uint8_t*)0x7fff001fee02 = t697;
    *(uint8_t*)0x7fff001fee01 = t698;
    *(uint64_t*)0x7fff001fee00 = v8713;

    // 0x181342494: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t699;
    *(uint8_t*)0x7fff001fedee = t700;
    *(uint8_t*)0x7fff001feded = t701;
    *(uint8_t*)0x7fff001fedec = t702;
    *(uint8_t*)0x7fff001fedeb = t703;
    *(uint8_t*)0x7fff001fedea = t704;
    *(uint8_t*)0x7fff001fede9 = t705;
    *(uint64_t*)0x7fff001fede8 = v8784;

    // 0x1813424b3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8830;

    // 0x181342584: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v9065;

    // 0x1813425d1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4a60aa0774551059;

    // 0x1813425dc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9175;

    // 0x1813425e8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9190;

    // 0x18134263e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x62;
    *(uint8_t*)0x7fff001fedfe = 0x9a;
    *(uint8_t*)0x7fff001fedfd = 0xea;
    *(uint8_t*)0x7fff001fedfc = 0xbe;
    *(uint8_t*)0x7fff001fedfb = 0x8e;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0x85;
    *(uint64_t*)0x7fff001fedf8 = v9280;

    // 0x181342672: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9251;

    // 0x181342680: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t706;
    *(uint8_t*)0x7fff001fedf6 = t707;
    *(uint8_t*)0x7fff001fedf5 = t708;
    *(uint8_t*)0x7fff001fedf4 = t709;
    *(uint8_t*)0x7fff001fedf3 = t710;
    *(uint8_t*)0x7fff001fedf2 = t711;
    *(uint8_t*)0x7fff001fedf1 = t712;
    *(uint64_t*)0x7fff001fedf0 = v9384;

    // 0x181342684: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t706;
    *(uint8_t*)0x7fff001fee46 = t707;
    *(uint8_t*)0x7fff001fee45 = t708;
    *(uint8_t*)0x7fff001fee44 = t709;
    *(uint8_t*)0x7fff001fee43 = t710;
    *(uint8_t*)0x7fff001fee42 = t711;
    *(uint8_t*)0x7fff001fee41 = t712;
    *(uint64_t*)0x7fff001fee40 = v9384;

    // 0x181342696: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9426;

    // 0x1813426a1: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t713;
    *(uint8_t*)0x7fff001fee4e = t714;
    *(uint8_t*)0x7fff001fee4d = t715;
    *(uint8_t*)0x7fff001fee4c = t716;
    *(uint8_t*)0x7fff001fee4b = t717;
    *(uint8_t*)0x7fff001fee4a = t718;
    *(uint8_t*)0x7fff001fee49 = t719;
    *(uint64_t*)0x7fff001fee48 = v9448;

    // 0x1813426d5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t720;
    *(uint8_t*)0x7fff001fede6 = t721;
    *(uint8_t*)0x7fff001fede5 = t722;
    *(uint8_t*)0x7fff001fede4 = t723;
    *(uint8_t*)0x7fff001fede3 = t724;
    *(uint8_t*)0x7fff001fede2 = t725;
    *(uint8_t*)0x7fff001fede1 = t726;
    *(uint64_t*)0x7fff001fede0 = v9499;

    // 0x181342727: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t727;
    *(uint8_t*)0x7fff001fedee = t728;
    *(uint8_t*)0x7fff001feded = t729;
    *(uint8_t*)0x7fff001fedec = t730;
    *(uint8_t*)0x7fff001fedeb = t731;
    *(uint8_t*)0x7fff001fedea = t732;
    *(uint8_t*)0x7fff001fede9 = t733;
    *(uint64_t*)0x7fff001fede8 = v9585;

    // 0x181342778: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xa9;
    *(uint8_t*)0x7fff001feda6 = 0xe3;
    *(uint8_t*)0x7fff001feda5 = 0xd0;
    *(uint8_t*)0x7fff001feda4 = 0x33;
    *(uint8_t*)0x7fff001feda3 = 0x6f;
    *(uint8_t*)0x7fff001feda2 = 0x33;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v9660;

    // 0x1813427b5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t734;
    *(uint8_t*)0x7fff001fee26 = t735;
    *(uint8_t*)0x7fff001fee25 = t736;
    *(uint8_t*)0x7fff001fee24 = t737;
    *(uint8_t*)0x7fff001fee23 = t738;
    *(uint8_t*)0x7fff001fee22 = t739;
    *(uint8_t*)0x7fff001fee21 = t740;
    *(uint64_t*)0x7fff001fee20 = v9739;

    // 0x1813427cb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t741;
    *(uint8_t*)0x7fff001fee1e = t742;
    *(uint8_t*)0x7fff001fee1d = t743;
    *(uint8_t*)0x7fff001fee1c = t744;
    *(uint8_t*)0x7fff001fee1b = t745;
    *(uint8_t*)0x7fff001fee1a = t746;
    *(uint8_t*)0x7fff001fee19 = t747;
    *(uint64_t*)0x7fff001fee18 = v9770;

    // 0x1813427d3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t748;
    *(uint8_t*)0x7fff001fee16 = t749;
    *(uint8_t*)0x7fff001fee15 = t750;
    *(uint8_t*)0x7fff001fee14 = t751;
    *(uint8_t*)0x7fff001fee13 = t752;
    *(uint8_t*)0x7fff001fee12 = t753;
    *(uint8_t*)0x7fff001fee11 = t754;
    *(uint64_t*)0x7fff001fee10 = v9785;

    // 0x1813427fd: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t755;
    *(uint8_t*)0x7fff001fee7e = t756;
    *(uint8_t*)0x7fff001fee7d = t757;
    *(uint8_t*)0x7fff001fee7c = t758;
    *(uint8_t*)0x7fff001fee7b = t759;
    *(uint8_t*)0x7fff001fee7a = t760;
    *(uint8_t*)0x7fff001fee79 = t761;
    *(uint64_t*)0x7fff001fee78 = v9847;

    // 0x18134285c: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t762;
    *(uint8_t*)0x7fff001feebe = t763;
    *(uint8_t*)0x7fff001feebd = t764;
    *(uint8_t*)0x7fff001feebc = t765;
    *(uint8_t*)0x7fff001feebb = t766;
    *(uint8_t*)0x7fff001feeba = t767;
    *(uint8_t*)0x7fff001feeb9 = t768;
    *(uint64_t*)0x7fff001feeb8 = v9970;

    // 0x18134289d: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t769;
    *(uint8_t*)0x7fff001feec6 = t770;
    *(uint8_t*)0x7fff001feec5 = t771;
    *(uint8_t*)0x7fff001feec4 = t772;
    *(uint8_t*)0x7fff001feec3 = t773;
    *(uint8_t*)0x7fff001feec2 = t774;
    *(uint8_t*)0x7fff001feec1 = t775;
    *(uint64_t*)0x7fff001feec0 = v10067;

    // 0x1813428ac: mov qword ptr [r12 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t776;
    *(uint8_t*)0x7fff001feefe = t777;
    *(uint8_t*)0x7fff001feefd = t778;
    *(uint8_t*)0x7fff001feefc = t779;
    *(uint8_t*)0x7fff001feefb = t780;
    *(uint8_t*)0x7fff001feefa = t781;
    *(uint8_t*)0x7fff001feef9 = t782;
    *(uint64_t*)0x7fff001feef8 = v10088;

    // 0x1813428e0: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t783;
    *(uint8_t*)0x7fff001fef0e = t784;
    *(uint8_t*)0x7fff001fef0d = t785;
    *(uint8_t*)0x7fff001fef0c = t786;
    *(uint8_t*)0x7fff001fef0b = t787;
    *(uint8_t*)0x7fff001fef0a = t788;
    *(uint8_t*)0x7fff001fef09 = t789;
    *(uint64_t*)0x7fff001fef08 = v10171;

    // 0x1813428f0: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t790;
    *(uint8_t*)0x7fff001fef36 = t791;
    *(uint8_t*)0x7fff001fef35 = t792;
    *(uint8_t*)0x7fff001fef34 = t793;
    *(uint8_t*)0x7fff001fef33 = t794;
    *(uint8_t*)0x7fff001fef32 = t795;
    *(uint8_t*)0x7fff001fef31 = t796;
    *(uint64_t*)0x7fff001fef30 = v10192;

    // 0x1813428fb: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t797;
    *(uint8_t*)0x7fff001fef66 = t798;
    *(uint8_t*)0x7fff001fef65 = t799;
    *(uint8_t*)0x7fff001fef64 = t800;
    *(uint8_t*)0x7fff001fef63 = t801;
    *(uint8_t*)0x7fff001fef62 = t802;
    *(uint8_t*)0x7fff001fef61 = t803;
    *(uint64_t*)0x7fff001fef60 = v10211;

    // 0x181342929: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t804;
    *(uint8_t*)0x7fff001fefde = t805;
    *(uint8_t*)0x7fff001fefdd = t806;
    *(uint8_t*)0x7fff001fefdc = t807;
    *(uint8_t*)0x7fff001fefdb = t808;
    *(uint8_t*)0x7fff001fefda = t809;
    *(uint8_t*)0x7fff001fefd9 = t810;
    *(uint64_t*)0x7fff001fefd8 = v10262;

    // 0x18134294c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10292;

    // 0x18134297a: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0xda;
    *(uint64_t*)0x7fff001fefe8 = v10337;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v10418;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t811;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v10271;
    *(uint8_t*)0x7fff001ff196 = v10272;
    *(uint8_t*)0x7fff001ff195 = v10273;
    *(uint8_t*)0x7fff001ff194 = v10274;
    *(uint8_t*)0x7fff001ff193 = v10275;
    *(uint8_t*)0x7fff001ff192 = v10276;
    *(uint8_t*)0x7fff001ff191 = v10277;
    *(uint8_t*)0x7fff001ff18f = v2663;
    *(uint8_t*)0x7fff001ff18e = v2664;
    *(uint8_t*)0x7fff001ff18d = v2665;
    *(uint8_t*)0x7fff001ff18c = v2666;
    *(uint8_t*)0x7fff001ff18b = v2667;
    *(uint8_t*)0x7fff001ff18a = v2668;
    *(uint8_t*)0x7fff001ff189 = v2669;
    *(uint128_t*)0x7fff001ff188 = v10444;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t812;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff177 = v2633;
    *(uint8_t*)0x7fff001ff176 = v2634;
    *(uint8_t*)0x7fff001ff175 = v2635;
    *(uint8_t*)0x7fff001ff174 = v2636;
    *(uint8_t*)0x7fff001ff173 = v2637;
    *(uint8_t*)0x7fff001ff172 = v2638;
    *(uint8_t*)0x7fff001ff171 = v2639;
    *(uint8_t*)0x7fff001ff170 = v2640;
    *(uint8_t*)0x7fff001ff16f = v7201;
    *(uint8_t*)0x7fff001ff16e = v7202;
    *(uint8_t*)0x7fff001ff16d = v7203;
    *(uint8_t*)0x7fff001ff16c = v7204;
    *(uint8_t*)0x7fff001ff16b = v7205;
    *(uint8_t*)0x7fff001ff16a = v7206;
    *(uint8_t*)0x7fff001ff169 = v7207;
    *(uint128_t*)0x7fff001ff168 = v10505;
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
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t813;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff137 = v2554;
    *(uint8_t*)0x7fff001ff136 = v2555;
    *(uint8_t*)0x7fff001ff135 = v2556;
    *(uint8_t*)0x7fff001ff134 = v2557;
    *(uint8_t*)0x7fff001ff133 = v2558;
    *(uint8_t*)0x7fff001ff132 = v2559;
    *(uint8_t*)0x7fff001ff131 = v2560;
    *(uint8_t*)0x7fff001ff130 = v2561;
    *(uint8_t*)0x7fff001ff12f = v2535;
    *(uint8_t*)0x7fff001ff12e = v2536;
    *(uint8_t*)0x7fff001ff12d = v2537;
    *(uint8_t*)0x7fff001ff12c = v2538;
    *(uint8_t*)0x7fff001ff12b = v2539;
    *(uint8_t*)0x7fff001ff12a = v2540;
    *(uint8_t*)0x7fff001ff129 = v2541;
    *(uint128_t*)0x7fff001ff128 = v10626;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t814;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff127 = v2543;
    *(uint8_t*)0x7fff001ff126 = v2544;
    *(uint8_t*)0x7fff001ff125 = v2545;
    *(uint8_t*)0x7fff001ff124 = v2546;
    *(uint8_t*)0x7fff001ff123 = v2547;
    *(uint8_t*)0x7fff001ff122 = v2548;
    *(uint8_t*)0x7fff001ff121 = v2549;
    *(uint8_t*)0x7fff001ff120 = v2550;
    *(uint8_t*)0x7fff001ff11f = v10220;
    *(uint8_t*)0x7fff001ff11e = v10221;
    *(uint8_t*)0x7fff001ff11d = v10222;
    *(uint8_t*)0x7fff001ff11c = v10223;
    *(uint8_t*)0x7fff001ff11b = v10224;
    *(uint8_t*)0x7fff001ff11a = v10225;
    *(uint8_t*)0x7fff001ff119 = v10226;
    *(uint128_t*)0x7fff001ff118 = v10657;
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
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t815;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v2475;
    *(uint8_t*)0x7fff001ff0f6 = v2476;
    *(uint8_t*)0x7fff001ff0f5 = v2477;
    *(uint8_t*)0x7fff001ff0f4 = v2478;
    *(uint8_t*)0x7fff001ff0f3 = v2479;
    *(uint8_t*)0x7fff001ff0f2 = v2480;
    *(uint8_t*)0x7fff001ff0f1 = v2481;
    *(uint8_t*)0x7fff001ff0f0 = v2482;
    *(uint8_t*)0x7fff001ff0ef = v10201;
    *(uint8_t*)0x7fff001ff0ee = v10202;
    *(uint8_t*)0x7fff001ff0ed = v10203;
    *(uint8_t*)0x7fff001ff0ec = v10204;
    *(uint8_t*)0x7fff001ff0eb = v10205;
    *(uint8_t*)0x7fff001ff0ea = v10206;
    *(uint8_t*)0x7fff001ff0e9 = v10207;
    *(uint128_t*)0x7fff001ff0e8 = v10748;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t816;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v10180;
    *(uint8_t*)0x7fff001ff0c6 = v10181;
    *(uint8_t*)0x7fff001ff0c5 = v10182;
    *(uint8_t*)0x7fff001ff0c4 = v10183;
    *(uint8_t*)0x7fff001ff0c3 = v10184;
    *(uint8_t*)0x7fff001ff0c2 = v10185;
    *(uint8_t*)0x7fff001ff0c1 = v10186;
    *(uint8_t*)0x7fff001ff0bf = v2401;
    *(uint8_t*)0x7fff001ff0be = v2402;
    *(uint8_t*)0x7fff001ff0bd = v2403;
    *(uint8_t*)0x7fff001ff0bc = v2404;
    *(uint8_t*)0x7fff001ff0bb = v2405;
    *(uint8_t*)0x7fff001ff0ba = v2406;
    *(uint8_t*)0x7fff001ff0b9 = v2407;
    *(uint128_t*)0x7fff001ff0b8 = v10839;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t817;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v10097;
    *(uint8_t*)0x7fff001ff0b6 = v10098;
    *(uint8_t*)0x7fff001ff0b5 = v10099;
    *(uint8_t*)0x7fff001ff0b4 = v10100;
    *(uint8_t*)0x7fff001ff0b3 = v10101;
    *(uint8_t*)0x7fff001ff0b2 = v10102;
    *(uint8_t*)0x7fff001ff0b1 = v10103;
    *(uint8_t*)0x7fff001ff0b0 = v10104;
    *(uint8_t*)0x7fff001ff0af = v2357;
    *(uint8_t*)0x7fff001ff0ae = v2358;
    *(uint8_t*)0x7fff001ff0ad = v2359;
    *(uint8_t*)0x7fff001ff0ac = v2360;
    *(uint8_t*)0x7fff001ff0ab = v2361;
    *(uint8_t*)0x7fff001ff0aa = v2362;
    *(uint8_t*)0x7fff001ff0a9 = v2363;
    *(uint128_t*)0x7fff001ff0a8 = v10870;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t818;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2365;
    *(uint8_t*)0x7fff001ff0a6 = v2366;
    *(uint8_t*)0x7fff001ff0a5 = v2367;
    *(uint8_t*)0x7fff001ff0a4 = v2368;
    *(uint8_t*)0x7fff001ff0a3 = v2369;
    *(uint8_t*)0x7fff001ff0a2 = v2370;
    *(uint8_t*)0x7fff001ff0a1 = v2371;
    *(uint8_t*)0x7fff001ff0a0 = v2372;
    *(uint8_t*)0x7fff001ff09f = v6879;
    *(uint8_t*)0x7fff001ff09e = v6880;
    *(uint8_t*)0x7fff001ff09d = v6881;
    *(uint8_t*)0x7fff001ff09c = v6882;
    *(uint8_t*)0x7fff001ff09b = v6883;
    *(uint8_t*)0x7fff001ff09a = v6884;
    *(uint8_t*)0x7fff001ff099 = v6885;
    *(uint128_t*)0x7fff001ff098 = v10901;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t819;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2316;
    *(uint8_t*)0x7fff001ff086 = v2317;
    *(uint8_t*)0x7fff001ff085 = v2318;
    *(uint8_t*)0x7fff001ff084 = v2319;
    *(uint8_t*)0x7fff001ff083 = v2320;
    *(uint8_t*)0x7fff001ff082 = v2321;
    *(uint8_t*)0x7fff001ff081 = v2322;
    *(uint8_t*)0x7fff001ff080 = v2323;
    *(uint8_t*)0x7fff001ff07f = v10076;
    *(uint8_t*)0x7fff001ff07e = v10077;
    *(uint8_t*)0x7fff001ff07d = v10078;
    *(uint8_t*)0x7fff001ff07c = v10079;
    *(uint8_t*)0x7fff001ff07b = v10080;
    *(uint8_t*)0x7fff001ff07a = v10081;
    *(uint8_t*)0x7fff001ff079 = v10082;
    *(uint128_t*)0x7fff001ff078 = v10962;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t820;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v9979;
    *(uint8_t*)0x7fff001ff076 = v9980;
    *(uint8_t*)0x7fff001ff075 = v9981;
    *(uint8_t*)0x7fff001ff074 = v9982;
    *(uint8_t*)0x7fff001ff073 = v9983;
    *(uint8_t*)0x7fff001ff072 = v9984;
    *(uint8_t*)0x7fff001ff071 = v9985;
    *(uint8_t*)0x7fff001ff06f = v2275;
    *(uint8_t*)0x7fff001ff06e = v2276;
    *(uint8_t*)0x7fff001ff06d = v2277;
    *(uint8_t*)0x7fff001ff06c = v2278;
    *(uint8_t*)0x7fff001ff06b = v2279;
    *(uint8_t*)0x7fff001ff06a = v2280;
    *(uint8_t*)0x7fff001ff069 = v2281;
    *(uint128_t*)0x7fff001ff068 = v10993;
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
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x1;
    *(uint8_t*)0x7fff001ff04b = 0x7f;
    *(uint8_t*)0x7fff001ff04a = 0xff;
    *(uint8_t*)0x7fff001ff049 = 0xb6;
    *(uint128_t*)0x7fff001ff048 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t821;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v9856;
    *(uint8_t*)0x7fff001ff036 = v9857;
    *(uint8_t*)0x7fff001ff035 = v9858;
    *(uint8_t*)0x7fff001ff034 = v9859;
    *(uint8_t*)0x7fff001ff033 = v9860;
    *(uint8_t*)0x7fff001ff032 = v9861;
    *(uint8_t*)0x7fff001ff031 = v9862;
    *(uint8_t*)0x7fff001ff02f = v2146;
    *(uint8_t*)0x7fff001ff02e = v2147;
    *(uint8_t*)0x7fff001ff02d = v2148;
    *(uint8_t*)0x7fff001ff02c = v2149;
    *(uint8_t*)0x7fff001ff02b = v2150;
    *(uint8_t*)0x7fff001ff02a = v2151;
    *(uint8_t*)0x7fff001ff029 = v2152;
    *(uint128_t*)0x7fff001ff028 = v11114;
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
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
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
    *(uint128_t*)0x7fff001ff008 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t822;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v9457;
    *(uint8_t*)0x7fff001ff006 = v9458;
    *(uint8_t*)0x7fff001ff005 = v9459;
    *(uint8_t*)0x7fff001ff004 = v9460;
    *(uint8_t*)0x7fff001ff003 = v9461;
    *(uint8_t*)0x7fff001ff002 = v9462;
    *(uint8_t*)0x7fff001ff001 = v9463;
    *(uint8_t*)0x7fff001ff000 = v9464;
    *(uint8_t*)0x7fff001fefff = v9404;
    *(uint8_t*)0x7fff001feffe = v9405;
    *(uint8_t*)0x7fff001feffd = v9406;
    *(uint8_t*)0x7fff001feffc = v9407;
    *(uint8_t*)0x7fff001feffb = v9408;
    *(uint8_t*)0x7fff001feffa = v9409;
    *(uint8_t*)0x7fff001feff9 = v9410;
    *(uint128_t*)0x7fff001feff8 = v11205;

    // 0x18129f1cb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fefff = t823;
    *(uint8_t*)0x7fff001feffe = t824;
    *(uint8_t*)0x7fff001feffd = t825;
    *(uint8_t*)0x7fff001feffc = t826;
    *(uint8_t*)0x7fff001feffb = t827;
    *(uint8_t*)0x7fff001feffa = t828;
    *(uint8_t*)0x7fff001feff9 = t829;
    *(uint64_t*)0x7fff001feff8 = v11260;

    // 0x18129f1dc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff19f = t830;
    *(uint8_t*)0x7fff001ff19e = t831;
    *(uint8_t*)0x7fff001ff19d = t832;
    *(uint8_t*)0x7fff001ff19c = t833;
    *(uint8_t*)0x7fff001ff19b = t834;
    *(uint8_t*)0x7fff001ff19a = t835;
    *(uint8_t*)0x7fff001ff199 = t836;
    *(uint64_t*)0x7fff001ff198 = v11281;

    // 0x1812b400d: push rbp
    *(uint8_t*)0x7fff001fefe7 = t837;
    *(uint8_t*)0x7fff001fefe6 = t838;
    *(uint8_t*)0x7fff001fefe5 = t839;
    *(uint8_t*)0x7fff001fefe4 = t840;
    *(uint8_t*)0x7fff001fefe3 = t841;
    *(uint8_t*)0x7fff001fefe2 = t842;
    *(uint8_t*)0x7fff001fefe1 = t843;
    *(uint64_t*)0x7fff001fefe0 = v10414;

    // 0x1812b401c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fef4f = t844;
    *(uint8_t*)0x7fff001fef4e = t845;
    *(uint8_t*)0x7fff001fef4d = t846;
    *(uint8_t*)0x7fff001fef4c = t847;
    *(uint8_t*)0x7fff001fef4b = t848;
    *(uint8_t*)0x7fff001fef4a = t849;
    *(uint8_t*)0x7fff001fef49 = t850;
    *(uint64_t*)0x7fff001fef48 = v11342;

    // 0x1812b4028: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fef17 = t851;
    *(uint8_t*)0x7fff001fef16 = t852;
    *(uint8_t*)0x7fff001fef15 = t853;
    *(uint8_t*)0x7fff001fef14 = t854;
    *(uint8_t*)0x7fff001fef13 = t855;
    *(uint8_t*)0x7fff001fef12 = t856;
    *(uint8_t*)0x7fff001fef11 = t857;
    *(uint64_t*)0x7fff001fef10 = v11355;

    // 0x1812b4034: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x7f;
    *(uint8_t*)0x7fff001feeea = 0xff;
    *(uint8_t*)0x7fff001feee9 = 0xb6;
    *(uint64_t*)0x7fff001feee8 = v11368;

    // 0x1812b4040: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef77 = t858;
    *(uint8_t*)0x7fff001fef76 = t859;
    *(uint8_t*)0x7fff001fef75 = t860;
    *(uint8_t*)0x7fff001fef74 = t861;
    *(uint8_t*)0x7fff001fef73 = t862;
    *(uint8_t*)0x7fff001fef72 = t863;
    *(uint8_t*)0x7fff001fef71 = t864;
    *(uint64_t*)0x7fff001fef70 = v11381;

    // 0x1812b4081: cmp r11, rax
    *(bytes<0>*)<sym> = t865;

    // 0x1812b4088: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fef98 = v11450;

    // 0x1812b4098: cmp r11, rax
    *(bytes<0>*)<sym> = t866;

    // 0x1812b409e: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fefc8 = t867;

    // 0x1812b40ab: cmp r11, rax
    *(bytes<0>*)<sym> = t868;

    // 0x1812b40ae: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fef97 = t869;
    *(uint8_t*)0x7fff001fef96 = t870;
    *(uint8_t*)0x7fff001fef95 = t871;
    *(uint8_t*)0x7fff001fef94 = t872;
    *(uint8_t*)0x7fff001fef93 = t873;
    *(uint8_t*)0x7fff001fef92 = t874;
    *(uint8_t*)0x7fff001fef91 = t875;
    *(uint64_t*)0x7fff001fef90 = v11394;

    // 0x1812b40b5: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fefdd = t876;
    *(uint8_t*)0x7fff001fefdd = t876;

    // 0x1812b40bb: movzx eax, al
    *(bytes<0>*)<sym> = t877;
    *(bytes<0>*)<sym> = t878;

    // 0x1812b40be: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fefd7 = t879;
    *(uint8_t*)0x7fff001fefd6 = t880;
    *(uint8_t*)0x7fff001fefd5 = t881;
    *(uint8_t*)0x7fff001fefd4 = t882;
    *(uint8_t*)0x7fff001fefd3 = t883;
    *(uint8_t*)0x7fff001fefd2 = t884;
    *(uint8_t*)0x7fff001fefd1 = t885;
    *(uint64_t*)0x7fff001fefd0 = v11525;

    // 0x1812b40d1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef0f = t886;
    *(uint8_t*)0x7fff001fef0e = t887;
    *(uint8_t*)0x7fff001fef0d = t888;
    *(uint8_t*)0x7fff001fef0c = t889;
    *(uint8_t*)0x7fff001fef0b = t890;
    *(uint8_t*)0x7fff001fef0a = t891;
    *(uint8_t*)0x7fff001fef09 = t892;
    *(uint64_t*)0x7fff001fef08 = v11550;

    // 0x1812b40e0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fef07 = t893;
    *(uint8_t*)0x7fff001fef06 = t894;
    *(uint8_t*)0x7fff001fef05 = t895;
    *(uint8_t*)0x7fff001fef04 = t896;
    *(uint8_t*)0x7fff001fef03 = t897;
    *(uint8_t*)0x7fff001fef02 = t898;
    *(uint8_t*)0x7fff001fef01 = t899;
    *(uint64_t*)0x7fff001fef00 = v11563;

    // 0x1812b40f7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001feeff = t900;
    *(uint8_t*)0x7fff001feefe = t901;
    *(uint8_t*)0x7fff001feefd = t902;
    *(uint8_t*)0x7fff001feefc = t903;
    *(uint8_t*)0x7fff001feefb = t904;
    *(uint8_t*)0x7fff001feefa = t905;
    *(uint8_t*)0x7fff001feef9 = t906;
    *(uint64_t*)0x7fff001feef8 = v11578;

    // 0x1812b4106: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fef57 = t907;
    *(uint8_t*)0x7fff001fef56 = t908;
    *(uint8_t*)0x7fff001fef55 = t909;
    *(uint8_t*)0x7fff001fef54 = t910;
    *(uint8_t*)0x7fff001fef53 = t911;
    *(uint8_t*)0x7fff001fef52 = t912;
    *(uint8_t*)0x7fff001fef51 = t913;
    *(uint64_t*)0x7fff001fef50 = v11591;

    // 0x1812b4115: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v11604;

    // 0x1812b4124: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fef7f = t914;
    *(uint8_t*)0x7fff001fef7e = t915;
    *(uint8_t*)0x7fff001fef7d = t916;
    *(uint8_t*)0x7fff001fef7c = t917;
    *(uint8_t*)0x7fff001fef7b = t918;
    *(uint8_t*)0x7fff001fef7a = t919;
    *(uint8_t*)0x7fff001fef79 = t920;
    *(uint64_t*)0x7fff001fef78 = v11617;

    // 0x1812b424f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v11935;

    // 0x1812b425d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v11955;

    // 0x1812b4284: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b428d: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b429e: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x7f;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x1f;
    *(uint8_t*)0x7fff001fef19 = 0xef;
    *(uint64_t*)0x7fff001fef18 = v11237;

    // 0x1812b42ab: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b42b9: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b430c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fefb0 = v12236;

    // 0x1812b4345: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12283;

    // 0x1812b434d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v12313;

    // 0x1812b4356: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b437b: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4386: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b449d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fefb8 = v12488;

    // 0x1812b44b6: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12510;

    // 0x1812b44c4: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1812b44d4: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b44ef: cmp r12d, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b44fd: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12868;

    // 0x1812b4509: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4512: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fefde = 0x0;

    // 0x1812b4534: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fefdf = 0x1;

    // 0x1812b453e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fefc0 = v13000;

    // 0x1812b4554: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fefaf = t921;
    *(uint8_t*)0x7fff001fefae = t922;
    *(uint8_t*)0x7fff001fefad = t923;
    *(uint8_t*)0x7fff001fefac = t924;
    *(uint8_t*)0x7fff001fefab = t925;
    *(uint8_t*)0x7fff001fefaa = t926;
    *(uint8_t*)0x7fff001fefa9 = t927;
    *(uint64_t*)0x7fff001fefa8 = v13033;

    // 0x1812b4684: cmp r9, rax
    *(bytes<0>*)<sym> = t928;

    // 0x1812b468b: and r11d, edi
    *(bytes<0>*)<sym> = t929;

    // 0x1812b4752: mov edi, esi
    *(bytes<0>*)<sym> = t930;

    // 0x1812b4754: mov esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t867;

    // 0x1812b4757: and edi, esi
    *(bytes<0>*)<sym> = t931;

    // 0x1812b4759: movzx r8d, dil
    *(bytes<0>*)<sym> = t932;
    *(bytes<0>*)<sym> = t933;

    // 0x1812b475d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fefd7 = t934;
    *(uint8_t*)0x7fff001fefd6 = t935;
    *(uint8_t*)0x7fff001fefd5 = t936;
    *(uint8_t*)0x7fff001fefd4 = t937;
    *(uint8_t*)0x7fff001fefd3 = t938;
    *(uint8_t*)0x7fff001fefd2 = t939;
    *(uint8_t*)0x7fff001fefd1 = t940;
    *(uint64_t*)0x7fff001fefd0 = v13633;

    // 0x1812b4766: movzx edi, dil
    *(bytes<0>*)<sym> = t941;
    *(bytes<0>*)<sym> = t942;

    // 0x1812b476a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fef8f = t943;
    *(uint8_t*)0x7fff001fef8e = t944;
    *(uint8_t*)0x7fff001fef8d = t945;
    *(uint8_t*)0x7fff001fef8c = t946;
    *(uint8_t*)0x7fff001fef8b = t947;
    *(uint8_t*)0x7fff001fef8a = t948;
    *(uint8_t*)0x7fff001fef89 = t949;
    *(uint64_t*)0x7fff001fef88 = v13657;

    // 0x1812b4771: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fef37 = t950;
    *(uint8_t*)0x7fff001fef36 = t951;
    *(uint8_t*)0x7fff001fef35 = t952;
    *(uint8_t*)0x7fff001fef34 = t953;
    *(uint8_t*)0x7fff001fef33 = t954;
    *(uint8_t*)0x7fff001fef32 = t955;
    *(uint8_t*)0x7fff001fef31 = t956;
    *(uint64_t*)0x7fff001fef30 = v13670;

    // 0x1812b47c0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x98beb5645f6073e4;

    // 0x1812b47f5: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13829;

    // 0x1812b4803: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fef3f = 0x61;
    *(uint8_t*)0x7fff001fef3e = 0x88;
    *(uint8_t*)0x7fff001fef3d = 0x93;
    *(uint8_t*)0x7fff001fef3c = 0xd;
    *(uint8_t*)0x7fff001fef3b = 0xdf;
    *(uint8_t*)0x7fff001fef3a = 0xf1;
    *(uint8_t*)0x7fff001fef39 = 0xf;
    *(uint64_t*)0x7fff001fef38 = v13858;

    // 0x1812b482c: movzx eax, al
    *(bytes<0>*)<sym> = t941;
    *(bytes<0>*)<sym> = t957;

    // 0x1812b482f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fefb7 = t958;
    *(uint8_t*)0x7fff001fefb6 = t959;
    *(uint8_t*)0x7fff001fefb5 = t960;
    *(uint8_t*)0x7fff001fefb4 = t961;
    *(uint8_t*)0x7fff001fefb3 = t962;
    *(uint8_t*)0x7fff001fefb2 = t963;
    *(uint8_t*)0x7fff001fefb1 = t964;
    *(uint64_t*)0x7fff001fefb0 = v13913;

    // 0x1812b4948: movzx edx, dl
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x1812b494b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fefcf = t967;
    *(uint8_t*)0x7fff001fefce = t968;
    *(uint8_t*)0x7fff001fefcd = t969;
    *(uint8_t*)0x7fff001fefcc = t970;
    *(uint8_t*)0x7fff001fefcb = t971;
    *(uint8_t*)0x7fff001fefca = t972;
    *(uint8_t*)0x7fff001fefc9 = t973;
    *(uint64_t*)0x7fff001fefc8 = v14240;

    // 0x1812b496c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14279;

    // 0x1812b4973: and ebx, edx
    *(bytes<0>*)<sym> = t974;

    // 0x1812b49a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fefaf = t975;
    *(uint8_t*)0x7fff001fefae = t976;
    *(uint8_t*)0x7fff001fefad = t977;
    *(uint8_t*)0x7fff001fefac = t978;
    *(uint8_t*)0x7fff001fefab = t979;
    *(uint8_t*)0x7fff001fefaa = t980;
    *(uint8_t*)0x7fff001fefa9 = t981;
    *(uint64_t*)0x7fff001fefa8 = v14351;

    // 0x1812b49e2: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fef9f = t982;
    *(uint8_t*)0x7fff001fef9e = t983;
    *(uint8_t*)0x7fff001fef9d = t984;
    *(uint8_t*)0x7fff001fef9c = t985;
    *(uint8_t*)0x7fff001fef9b = t986;
    *(uint8_t*)0x7fff001fef9a = t987;
    *(uint8_t*)0x7fff001fef99 = t988;
    *(uint64_t*)0x7fff001fef98 = v14295;

    // 0x1812b49e9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fefbf = t989;
    *(uint8_t*)0x7fff001fefbe = t990;
    *(uint8_t*)0x7fff001fefbd = t991;
    *(uint8_t*)0x7fff001fefbc = t992;
    *(uint8_t*)0x7fff001fefbb = t993;
    *(uint8_t*)0x7fff001fefba = t994;
    *(uint8_t*)0x7fff001fefb9 = t995;
    *(uint64_t*)0x7fff001fefb8 = v14470;

    // 0x1812b4a14: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4a1b: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812b4a44: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4aa2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4aaa: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812b4ad9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4b17: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fefcf = t996;
    *(uint8_t*)0x7fff001fefce = t997;
    *(uint8_t*)0x7fff001fefcd = t998;
    *(uint8_t*)0x7fff001fefcc = t999;
    *(uint8_t*)0x7fff001fefcb = t1000;
    *(uint8_t*)0x7fff001fefca = t1001;
    *(uint8_t*)0x7fff001fefc9 = t1002;
    *(uint64_t*)0x7fff001fefc8 = v14963;

    // 0x1812b4b3e: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefff = t1003;
    *(uint8_t*)0x7fff001feffe = t1004;
    *(uint8_t*)0x7fff001feffd = t1005;
    *(uint8_t*)0x7fff001feffc = t1006;
    *(uint8_t*)0x7fff001feffb = t1007;
    *(uint8_t*)0x7fff001feffa = t1008;
    *(uint8_t*)0x7fff001feff9 = t1009;
    *(uint64_t*)0x7fff001feff8 = v15021;

    // 0x1812b4b41: mov qword ptr [r14 + 0x38], rdx
    *(uint8_t*)0x7fff001ff037 = t1010;
    *(uint8_t*)0x7fff001ff036 = t1011;
    *(uint8_t*)0x7fff001ff035 = t1012;
    *(uint8_t*)0x7fff001ff034 = t1013;
    *(uint8_t*)0x7fff001ff033 = t1014;
    *(uint8_t*)0x7fff001ff032 = t1015;
    *(uint8_t*)0x7fff001ff031 = t1016;
    *(uint64_t*)0x7fff001ff030 = v15011;

    // 0x1812b4b63: mov edx, r13d
    *(bytes<0>*)<sym> = t1017;

    // 0x1812b4b87: movzx ebx, al
    *(bytes<0>*)<sym> = t1018;
    *(bytes<0>*)<sym> = t1019;

    // 0x1812b4b8a: and ebx, 1
    *(bytes<0>*)<sym> = t1020;

    // 0x1812b4b97: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001ff077 = t1021;
    *(uint8_t*)0x7fff001ff076 = t1022;
    *(uint8_t*)0x7fff001ff075 = t1023;
    *(uint8_t*)0x7fff001ff074 = t1024;
    *(uint8_t*)0x7fff001ff073 = t1025;
    *(uint8_t*)0x7fff001ff072 = t1026;
    *(uint8_t*)0x7fff001ff071 = t1027;
    *(uint64_t*)0x7fff001ff070 = v15140;

    // 0x1812b4bac: cmp esi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4bc7: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b4c3c: mov qword ptr [r14 + 0x80], r12
    *(uint8_t*)0x7fff001ff07f = t1028;
    *(uint8_t*)0x7fff001ff07e = t1029;
    *(uint8_t*)0x7fff001ff07d = t1030;
    *(uint8_t*)0x7fff001ff07c = t1031;
    *(uint8_t*)0x7fff001ff07b = t1032;
    *(uint8_t*)0x7fff001ff07a = t1033;
    *(uint8_t*)0x7fff001ff079 = t1034;
    *(uint64_t*)0x7fff001ff078 = v15371;

    // 0x1812b4c6b: mov qword ptr [r14 + 0xa0], rsi
    *(uint8_t*)0x7fff001ff09f = t1035;
    *(uint8_t*)0x7fff001ff09e = t1036;
    *(uint8_t*)0x7fff001ff09d = t1037;
    *(uint8_t*)0x7fff001ff09c = t1038;
    *(uint8_t*)0x7fff001ff09b = t1039;
    *(uint8_t*)0x7fff001ff09a = t1040;
    *(uint8_t*)0x7fff001ff099 = t1041;
    *(uint64_t*)0x7fff001ff098 = v15426;

    // 0x1812b4c7f: mov ecx, r13d
    *(bytes<0>*)<sym> = t1017;

    // 0x1812b4cbf: mov qword ptr [r14 + 0xc8], r11
    *(uint8_t*)0x7fff001ff0c7 = t1042;
    *(uint8_t*)0x7fff001ff0c6 = t1043;
    *(uint8_t*)0x7fff001ff0c5 = t1044;
    *(uint8_t*)0x7fff001ff0c4 = t1045;
    *(uint8_t*)0x7fff001ff0c3 = t1046;
    *(uint8_t*)0x7fff001ff0c2 = t1047;
    *(uint8_t*)0x7fff001ff0c1 = t1048;
    *(uint64_t*)0x7fff001ff0c0 = v15552;

    // 0x1812b4cd7: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001ff11f = t1049;
    *(uint8_t*)0x7fff001ff11e = t1050;
    *(uint8_t*)0x7fff001ff11d = t1051;
    *(uint8_t*)0x7fff001ff11c = t1052;
    *(uint8_t*)0x7fff001ff11b = t1053;
    *(uint8_t*)0x7fff001ff11a = t1054;
    *(uint8_t*)0x7fff001ff119 = t1055;
    *(uint64_t*)0x7fff001ff118 = v15585;

    // 0x1812b4d77: mov qword ptr [r14 + 0x170], r11
    *(uint8_t*)0x7fff001ff16f = t1056;
    *(uint8_t*)0x7fff001ff16e = t1057;
    *(uint8_t*)0x7fff001ff16d = t1058;
    *(uint8_t*)0x7fff001ff16c = t1059;
    *(uint8_t*)0x7fff001ff16b = t1060;
    *(uint8_t*)0x7fff001ff16a = t1061;
    *(uint8_t*)0x7fff001ff169 = t1062;
    *(uint64_t*)0x7fff001ff168 = v15749;

    // 0x1812b4db8: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001ff197 = t1063;
    *(uint8_t*)0x7fff001ff196 = t1064;
    *(uint8_t*)0x7fff001ff195 = t1065;
    *(uint8_t*)0x7fff001ff194 = t1066;
    *(uint8_t*)0x7fff001ff193 = t1067;
    *(uint8_t*)0x7fff001ff192 = t1068;
    *(uint8_t*)0x7fff001ff191 = t1069;
    *(uint64_t*)0x7fff001ff190 = v15836;

    // 0x1812b4dec: mov qword ptr [r14 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff19f = t1070;
    *(uint8_t*)0x7fff001ff19e = t1071;
    *(uint8_t*)0x7fff001ff19d = t1072;
    *(uint8_t*)0x7fff001ff19c = t1073;
    *(uint8_t*)0x7fff001ff19b = t1074;
    *(uint8_t*)0x7fff001ff19a = t1075;
    *(uint8_t*)0x7fff001ff199 = t1076;
    *(uint64_t*)0x7fff001ff198 = v15889;

    // 0x1803bb0f7: call 0x180390039
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x80;
    *(uint8_t*)0x7fff001feff2 = 0x3b;
    *(uint8_t*)0x7fff001feff1 = 0xb0;
    *(uint64_t*)0x7fff001feff0 = 0x1803bb0fc;
```
