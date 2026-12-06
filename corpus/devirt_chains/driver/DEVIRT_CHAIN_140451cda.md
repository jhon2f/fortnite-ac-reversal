# Devirtualized pseudocode — chain driver_140451cda

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140451cda` |
| seed | `0xc6eb13b7f1f9902d` |
| insns_emulated | `4000` |
| expected_insns | `1250` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14038d0d7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3620 |
| raw mem_writes | 3098 |
| stmts after lifting | 6718 |
| constant-only writes before fold | 4047 |
| constant-only writes after fold  | 4047 |
| byte-stores coalesced | 339 |
| stmts killed by DCE | 3356 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee30
   rip = 0x14038d0e0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = (v2820 >> 0x1d)
    t6 = zext<?>(v2831)
    t7 = zext<?>(v2834)
    t8 = concat(0x0, ((v2862 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2870)
   t10 = (v2873 << 0x1d)
   t11 = (v2813 | v2875)
   t12 = (v2889 >> 0x3a)
   t13 = concat(extract<63:8>(v2871), ((v2914 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2862 == 1) ? 0x1 : 0x0) & ((v2914 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2862 == 1) ? 0x1 : 0x0) & ((v2914 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2902)))
   t16 = zext<?>(v2936)
   t17 = (v2937 << 0x3a)
   t18 = (v2882 & v2946)
   t19 = (v2948 | v2939)
   t20 = (v3028 - v2955)
   t21 = zext<?>(v3042)
   t22 = zext<?>(v3045)
   t23 = zext<?>(v3068)
   t24 = zext<?>(v3071)
   t25 = (v3072 << 0x1d)
   t26 = (v3046 | v3082)
   t27 = zext<?>(v3096)
   t28 = zext<?>(v3255)
   t29 = concat(extract<63:8>(v3256), (extract<7:0>(v2933) + zext<?>(v3106)))
   t30 = zext<?>(v3278)
   t31 = (v3279 << 0x3a)
   t32 = (v3089 & v2946)
   t33 = (v3288 - v3295)
   t34 = (v3297 + v3281)
   t35 = zext<?>(v3638)
   t36 = zext<?>(v3647)
   t37 = zext<?>(v3663)
   t38 = zext<?>(v3666)
   t39 = (v3667 << 0x1d)
   t40 = (v3648 | v3677)
   t41 = zext<?>(v3691)
   t42 = zext<?>(v3707)
   t43 = concat(extract<63:8>(v3708), (extract<7:0>(v2933) + zext<?>(v3701)))
   t44 = zext<?>(v3719)
   t45 = (v3720 << 0x3a)
   t46 = (v3684 & v3729)
   t47 = (v3731 | v3722)
   t48 = (v4041 - v3738)
   t49 = (v4107 - v3738)
   t50 = (v3738 + v4103)
   t51 = (v4109 - v4103)
   t52 = zext<?>(v4616)
   t53 = zext<?>(v4621)
   t54 = zext<?>(v4637)
   t55 = zext<?>(v4646)
   t56 = (v4638 << 0x1d)
   t57 = (v4622 | v4654)
   t58 = concat(extract<63:8>(v4680), (extract<7:0>(v4680) + zext<?>(v4670)))
   t59 = (v4661 & v4690)
   t60 = zext<?>(v4700)
   t61 = (v4701 << 0x3a)
   t62 = (v4692 | v4703)
   t63 = (v4378 - v4710)
   t64 = (v5055 - v4560)
   t65 = (v5057 + v5048)
   t66 = (v5073 + v5065)
   t67 = (v5310 - v4710)
   t68 = (v5312 - v5040)
   t69 = (v5040 + v4710)
   t70 = (v7309 - v7228)
   t71 = (v7319 + v7311)
   t72 = (v7331 + v7339)
   t73 = concat(extract<63:8>(v7354), 0x0)
   t74 = (v8669 * v8671)
   t75 = (v8727 * v8671)
   t76 = (v8745 * v8671)
   t77 = (v8713 + v8741)
   t78 = (v8751 - v8741)
   t79 = (v8775 + v8759)
   t80 = (v8800 - v8798)
   t81 = (v8810 + v8798)
   t82 = zext<?>(v9135)
   t83 = zext<?>(v9138)
   t84 = zext<?>(v9146)
   t85 = zext<?>(v9149)
   t86 = (v9157 >> 0x1d)
   t87 = zext<?>(v9168)
   t88 = zext<?>(v9171)
   t89 = concat(0x0, ((v9199 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v9207)
   t91 = (v9210 << 0x1d)
   t92 = (v9150 | v9212)
   t93 = (v9226 >> 0x3a)
   t94 = concat(extract<63:8>(v9208), ((v9251 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (((v9199 == 1) ? 0x1 : 0x0) & ((v9251 == 1) ? 0x1 : 0x0)))
   t96 = concat(0x0, ((((v9199 == 1) ? 0x1 : 0x0) & ((v9251 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9239)))
   t97 = zext<?>(v9273)
   t98 = (v9274 << 0x3a)
   t99 = (v9219 & v9283)
  t100 = (v9285 | v9276)
  t101 = (v9365 - v9292)
  t102 = zext<?>(v9379)
  t103 = zext<?>(v9382)
  t104 = zext<?>(v9405)
  t105 = zext<?>(v9408)
  t106 = (v9409 << 0x1d)
  t107 = (v9383 | v9419)
  t108 = zext<?>(v9433)
  t109 = zext<?>(v9592)
  t110 = concat(extract<63:8>(v9593), (extract<7:0>(v9270) + zext<?>(v9443)))
  t111 = zext<?>(v9615)
  t112 = (v9616 << 0x3a)
  t113 = (v9426 & v9283)
  t114 = (v9625 - v9632)
  t115 = (v9634 + v9618)
  t116 = zext<?>(v9975)
  t117 = zext<?>(v9984)
  t118 = zext<?>(v10000)
  t119 = zext<?>(v10003)
  t120 = (v10004 << 0x1d)
  t121 = (v9985 | v10014)
  t122 = zext<?>(v10028)
  t123 = zext<?>(v10044)
  t124 = concat(extract<63:8>(v10045), (extract<7:0>(v9270) + zext<?>(v10038)))
  t125 = zext<?>(v10056)
  t126 = (v10057 << 0x3a)
  t127 = (v10021 & v10066)
  t128 = (v10068 | v10059)
  t129 = (v10378 - v10075)
  t130 = (v10444 - v10075)
  t131 = (v10075 + v10440)
  t132 = (v10446 - v10440)
  t133 = zext<?>(v10953)
  t134 = zext<?>(v10958)
  t135 = zext<?>(v10974)
  t136 = zext<?>(v10983)
  t137 = (v10975 << 0x1d)
  t138 = (v10959 | v10991)
  t139 = concat(extract<63:8>(v11017), (extract<7:0>(v11017) + zext<?>(v11007)))
  t140 = (v10998 & v11027)
  t141 = zext<?>(v11037)
  t142 = (v11038 << 0x3a)
  t143 = (v11029 | v11040)
  t144 = (v10715 - v11047)
  t145 = (v11392 - v10897)
  t146 = (v11394 + v11385)
  t147 = (v11410 + v11402)
  t148 = (v11647 - v11047)
  t149 = (v11649 - v11377)
  t150 = (v11377 + v11047)
  t151 = (v13646 - v13565)
  t152 = (v13656 + v13648)
  t153 = (v13668 + v13676)
  t154 = concat(extract<63:8>(v13691), 0x0)
  t155 = (v15006 * v15008)
  t156 = (v15064 * v15008)
  t157 = (v15082 * v15008)
  t158 = (v15137 - v15135)
  t159 = (v15147 + v15135)
  t160 = (v15617 * v2054)
  t161 = (0x18 + v15532)
  t162 = (v15532 >> 0x29)
  t163 = (v15710 & v15730)
  t164 = zext<?>(v15747)
  t165 = zext<?>(v15750)
  t166 = (v15751 << 0x29)
  t167 = (v15921 | v15732)
  t168 = (v15992 - v15928)
  t169 = (v16039 - v15538)
  t170 = (v16041 + v16032)
  t171 = (v16057 + v16049)
  t172 = (v16145 & v16121)
  t173 = (v16167 >> 0x26)
  t174 = zext<?>(v16184)
  t175 = (v16185 << 0x26)
  t176 = (v16193 | v16153)
  t177 = (v16209 ^ v16207)
  t178 = (v16211 * v16207)
  t179 = (v16222 >> 0x3c)
  t180 = (v16231 >> 0x20)
  t181 = (v16233 >> (zext<64>(extract<7:0>(v16224)) & 0x3f))
  t182 = (v16249 ^ v16247)
  t183 = (v16251 * v16247)
  t184 = (v16262 >> 0x3c)
  t185 = (v16271 >> 0x20)
  t186 = (v16273 >> (zext<64>(extract<7:0>(v16264)) & 0x3f))
  t187 = (v16240 ^ v16218)
  t188 = (v16287 * v16207)
  t189 = (v16280 ^ v16258)
  t190 = (v16298 * v16247)
  t191 = (v16294 ^ v16305)
  t192 = (v16318 ^ v16309)
  t193 = (v16342 ^ v16327)
  t194 = (v16344 * v16327)
  t195 = (v16355 >> 0x3c)
  t196 = (v16364 >> 0x20)
  t197 = (v16366 >> (zext<64>(extract<7:0>(v16357)) & 0x3f))
  t198 = (v16373 ^ v16351)
  t199 = (v16380 * v16327)
  t200 = (v16387 ^ v16316)
  t201 = (v16409 ^ v16391)
  t202 = (v16411 | v16320)
  t203 = concat(0x0, ((v16430 == 1) ? 0x1 : 0x0))
  t204 = (v16447 ^ v16445)
  t205 = (v16449 * v16445)
  t206 = (v16460 >> 0x3c)
  t207 = (v16469 >> 0x20)
  t208 = (v16471 >> (zext<64>(extract<7:0>(v16462)) & 0x3f))
  t209 = (v16478 ^ v16456)
  t210 = (v16485 * v16445)
  t211 = (v16492 ^ v16316)
  t212 = (v16503 ^ v16496)
  t213 = concat(0x0, ((v16510 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v16527)
  t215 = (v16109 * v16528)
  t216 = (v16069 + v16546)
  t217 = (v16554 - v16561)
  t218 = (v16582 + v16574)
  t219 = (v16594 - v16561)
  t220 = (v16978 - v16870)
  t221 = (v16992 + v17000)
  t222 = (v17018 + v16546)
  t223 = (v17026 + v16870)
  t224 = (v17079 * v17081)
  t225 = (v17089 - v17083)
  t226 = (v17105 + v17083)
  t227 = (v17115 + v17123)
  t228 = (v17348 * v17081)
  t229 = (v17356 - v17350)
  t230 = (v17374 + v17350)
  t231 = (v17382 + v17392)
  t232 = (v17569 * v17571)
  t233 = (v17577 - v17573)
  t234 = (v17593 + v17573)
  t235 = (v17601 + v17611)
  t236 = (v17777 * v17571)
  t237 = (v17785 - v17779)
  t238 = (v17801 + v17779)
  t239 = (v17809 + v17817)
  t240 = (v17987 * v17571)
  t241 = (v17993 - v17989)
  t242 = (v18009 + v17989)
  t243 = (v18017 + v18027)
  t244 = (v18187 * v17571)
  t245 = (v18195 - v18189)
  t246 = (v18211 + v18189)
  t247 = (v18219 + v18227)
  t248 = (v18415 * v17571)
  t249 = (v18421 - v18417)
  t250 = (v18437 + v18417)
  t251 = (v18445 + v18453)
  t252 = (v18712 * v18710)
  t253 = (v18673 - v18714)
  t254 = (v18714 + v18652)
  t255 = (v18683 - v18726)
  t256 = (v18746 - v18754)
  t257 = (v18766 + v18758)
  t258 = (v18726 + v18776)
  t259 = (v18778 + v18754)
  t260 = (v19171 * v18710)
  t261 = (v19152 + v19179)
  t262 = (v19239 - v19183)
  t263 = (v19254 + v19246)
  t264 = (v19266 - v19183)
  t265 = (v19291 - v19315)
  t266 = (v19305 + v19319)
  t267 = (v19185 + v19179)
  t268 = (v19335 + v19315)
  t269 = (v19981 ^ v19979)
  t270 = (v19983 * v19979)
  t271 = (v19994 >> 0x3c)
  t272 = (v20003 >> 0x20)
  t273 = (v20005 >> (zext<64>(extract<7:0>(v19996)) & 0x3f))
  t274 = (v20012 ^ v19990)
  t275 = (v20037 * v19979)
  t276 = (v20044 ^ v16316)
  t277 = (v20080 + v20072)
  t278 = (v20082 * v16528)
  t279 = (v20106 ^ v20102)
  t280 = (v20108 * v20102)
  t281 = (v20119 >> 0x3c)
  t282 = (v20128 >> 0x20)
  t283 = (v20130 >> (zext<64>(extract<7:0>(v20121)) & 0x3f))
  t284 = (v20137 ^ v20115)
  t285 = (v20153 ^ v20151)
  t286 = (v20155 * v20151)
  t287 = (v20166 >> 0x3c)
  t288 = (v20175 >> 0x20)
  t289 = (v20177 >> (zext<64>(extract<7:0>(v20168)) & 0x3f))
  t290 = (v20144 * v20102)
  t291 = (v20184 ^ v20162)
  t292 = (v20195 * v20151)
  t293 = (v20202 ^ v20191)
  t294 = (v20215 ^ v20213)
  t295 = (v20217 * v20213)
  t296 = (v20228 >> 0x3c)
  t297 = (v20237 >> 0x20)
  t298 = (v20239 >> (zext<64>(extract<7:0>(v20230)) & 0x3f))
  t299 = (v20253 ^ v20206)
  t300 = (v20246 ^ v20224)
  t301 = (v20262 * v20213)
  t302 = (v20269 ^ v20191)
  t303 = (v20280 ^ v20273)
  t304 = (v20282 | v20255)
  t305 = (v20298 ^ v20296)
  t306 = (v20302 * v20296)
  t307 = (v20313 >> 0x3c)
  t308 = (v20322 >> 0x20)
  t309 = (v20324 >> (zext<64>(extract<7:0>(v20315)) & 0x3f))
  t310 = (v20331 ^ v20309)
  t311 = (v20338 * v20296)
  t312 = (v20345 ^ v20191)
  t313 = (v20356 ^ v20349)
  t314 = (v20400 - v20094)
  t315 = (v20358 | v20289)
  t316 = concat(0x0, ((v20426 == 1) ? 0x1 : 0x0))
  t317 = (v20434 ^ v20432)
  t318 = (v20436 * v20432)
  t319 = (v20447 >> 0x3c)
  t320 = (v20456 >> 0x20)
  t321 = (v20458 >> (zext<64>(extract<7:0>(v20449)) & 0x3f))
  t322 = zext<?>(v20489)
  t323 = (v20465 ^ v20443)
  t324 = (v20510 * v20432)
  t325 = (v20517 ^ v20191)
  t326 = (v20521 - v20094)
  t327 = (v20528 - v20410)
  t328 = (v20548 ^ v20544)
  t329 = (v20550 * v20544)
  t330 = (v20561 >> 0x3c)
  t331 = (v20570 >> 0x20)
  t332 = (v20572 >> (zext<64>(extract<7:0>(v20563)) & 0x3f))
  t333 = (v20586 + v20536)
  t334 = (v20588 * v20497)
  t335 = (v20410 + v20596)
  t336 = (v20613 - v20600)
  t337 = (v20615 - v20094)
  t338 = (v20579 ^ v20557)
  t339 = (v20631 * v20544)
  t340 = (v20644 ^ v20642)
  t341 = (v20646 * v20642)
  t342 = (v20657 >> 0x3c)
  t343 = (v20666 >> 0x20)
  t344 = (v20668 >> (zext<64>(extract<7:0>(v20659)) & 0x3f))
  t345 = (v20675 ^ v20653)
  t346 = (v20682 * v20642)
  t347 = (v20689 ^ v20638)
  t348 = (v20702 ^ v20700)
  t349 = (v20704 * v20700)
  t350 = (v20715 >> 0x3c)
  t351 = (v20724 >> 0x20)
  t352 = (v20726 >> (zext<64>(extract<7:0>(v20717)) & 0x3f))
  t353 = (v20740 ^ v20693)
  t354 = (v20733 ^ v20711)
  t355 = (v20762 * v20700)
  t356 = (v20769 ^ v20638)
  t357 = (v20782 ^ v20780)
  t358 = (v20784 * v20780)
  t359 = (v20795 >> 0x3c)
  t360 = (v20804 >> 0x20)
  t361 = (v20806 >> (zext<64>(extract<7:0>(v20797)) & 0x3f))
  t362 = (v20820 ^ v20773)
  t363 = (v20813 ^ v20791)
  t364 = (v20840 * v20780)
  t365 = (v20847 ^ v20638)
  t366 = (v20858 ^ v20851)
  t367 = (v20906 | v20749)
  t368 = (v20908 | v20860)
  t369 = concat(0x0, ((v20927 == 1) ? 0x1 : 0x0))
  t370 = (v20546 ^ v20931)
  t371 = (v20933 * v20931)
  t372 = (v20944 >> 0x3c)
  t373 = (v20953 >> 0x20)
  t374 = (v20957 >> (zext<64>(extract<7:0>(v20946)) & 0x3f))
  t375 = (v20964 ^ v20955)
  t376 = (v21005 * v20931)
  t377 = (v21012 ^ v20638)
  t378 = (v21016 - v20094)
  t379 = (v21023 - v20410)
  t380 = (v21031 - v20596)
  t381 = (v21055 + v21047)
  t382 = (v21150 - v20094)
  t383 = (v21152 - v20410)
  t384 = (v21160 - v20596)
  t385 = (v21209 + v21201)
  t386 = (v20094 + v15759)
  t387 = (v21219 + v20600)
  t388 = (v21251 + v21243)
  t389 = (v21339 * v21332)
  t390 = -(v21341)
  t391 = (v21318 - v21341)
  t392 = (v21360 + v21391)
  t393 = (v21448 + 0x14)
  t394 = (v21450 & v21458)
  t395 = zext<?>(v21477)
  t396 = (v21478 << 0x29)
  t397 = (v21486 | v21460)
  t398 = (v21528 - v21493)
  t399 = (v21538 * v21530)
  t400 = (v21530 - v21540)
  t401 = (v21493 + v21540)
  t402 = (v21586 - v21552)
  t403 = (v21645 | v20382)
  t404 = (v21654 * v21656)
  t405 = (v21662 * v21658)
  t406 = (v21668 * v21658)
  t407 = (v21664 + v21656)
  t408 = (v21682 - v21656)
  t409 = (v21684 + v21391)
  t410 = (v21773 & 0xffffffffffff0000)
  t411 = (v21782 | v21775)
  t412 = (v21791 | v20742)
  t413 = (v21771 - v21784)
  t414 = (v21793 | v20822)
  t415 = concat(extract<63:8>(v21817), ((v21822 == 0) ? 0x1 : 0x0))
  t416 = concat(extract<63:8>(v21817), (((v21822 == 0) ? 0x1 : 0x0) | 0x1))
  t417 = concat(extract<63:8>(v21817), ((((v21822 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t418 = zext<?>(v21841)
  t419 = (v21844 * v21800)
  t420 = (v21851 + v21784)
  t421 = concat(extract<63:8>(v22045), 0x0)
  t422 = (v22368 + v15863)
  t423 = (v22384 | v22393)
  t424 = (v22418 | v16528)
  t425 = (v22425 * v22372)
  t426 = (v22432 + v22362)
  t427 = (v22463 | v16425)
  t428 = concat(0x0, ((v22470 == 0) ? 0x1 : 0x0))
  t429 = (v22572 * v22448)
  t430 = (v22630 * v22622)
  t431 = (v22660 - v22662)
  t432 = (v22672 * v22664)
  t433 = -(v22662)
  t434 = (v22662 + v22674)
  t435 = (v22680 - v22674)
  t436 = (v22664 - v22674)
  t437 = (v22767 + v22771)
  t438 = (v22775 * v22773)
  t439 = (v22771 & 0xffffffffffffff00)
  t440 = (v22767 - v22777)
  t441 = (v22788 + v22781)
  t442 = (v22823 + v22796)
  t443 = (v22777 + v22835)
  t444 = (v22761 + v22839)
  t445 = (v22773 - v22839)
  t446 = (v22878 + v22796)
  t447 = (v22880 - v22835)
  t448 = (v22896 * v22898)
  t449 = (v22888 - v22900)
  t450 = (v22847 + v22900)
  t451 = (v22855 - v22900)
  t452 = (v22971 + v20048)
  t453 = (v22973 * v22981)
  t454 = (v22987 - v22983)
  t455 = (v22997 + v22989)
  t456 = (v22983 + v15759)
  t457 = (v23015 + v23007)
  t458 = (v23062 * v22981)
  t459 = -(v23070)
  t460 = (v23082 + v23074)
  t461 = (v23074 - v23092)
  t462 = (v23104 + v23096)
  t463 = (v23106 * v22898)
  t464 = (v23096 - v23114)
  t465 = (v23126 + v23118)
  t466 = (v23148 + v23140)
  t467 = (v23170 + v23162)
  t468 = (v23184 + v23070)
  t469 = (v23192 + v23092)
  t470 = (v23200 + v23114)
  t471 = (v23240 + v23232)
  t472 = (v23242 + v21267)
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2050)
  t481 = extract<55:48>(v2050)
  t482 = extract<47:40>(v2050)
  t483 = extract<39:32>(v2050)
  t484 = extract<31:24>(v2050)
  t485 = extract<23:16>(v2050)
  t486 = extract<15:8>(v2050)
  t487 = extract<63:56>(v2054)
  t488 = extract<55:48>(v2054)
  t489 = extract<47:40>(v2054)
  t490 = extract<39:32>(v2054)
  t491 = extract<31:24>(v2054)
  t492 = extract<23:16>(v2054)
  t493 = extract<15:8>(v2054)
  t494 = extract<63:56>(v2058)
  t495 = extract<55:48>(v2058)
  t496 = extract<47:40>(v2058)
  t497 = extract<39:32>(v2058)
  t498 = extract<31:24>(v2058)
  t499 = extract<23:16>(v2058)
  t500 = extract<15:8>(v2058)
  t501 = extract<63:56>(v2056)
  t502 = extract<55:48>(v2056)
  t503 = extract<47:40>(v2056)
  t504 = extract<39:32>(v2056)
  t505 = extract<31:24>(v2056)
  t506 = extract<23:16>(v2056)
  t507 = extract<15:8>(v2056)
  t508 = extract<63:56>(v2051)
  t509 = extract<55:48>(v2051)
  t510 = extract<47:40>(v2051)
  t511 = extract<39:32>(v2051)
  t512 = extract<31:24>(v2051)
  t513 = extract<23:16>(v2051)
  t514 = extract<15:8>(v2051)
  t515 = extract<63:56>(v2053)
  t516 = extract<55:48>(v2053)
  t517 = extract<47:40>(v2053)
  t518 = extract<39:32>(v2053)
  t519 = extract<31:24>(v2053)
  t520 = extract<23:16>(v2053)
  t521 = extract<15:8>(v2053)
  t522 = extract<63:56>(v2055)
  t523 = extract<55:48>(v2055)
  t524 = extract<47:40>(v2055)
  t525 = extract<39:32>(v2055)
  t526 = extract<31:24>(v2055)
  t527 = extract<23:16>(v2055)
  t528 = extract<15:8>(v2055)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v2403)
  t537 = extract<55:48>(v2403)
  t538 = extract<47:40>(v2403)
  t539 = extract<39:32>(v2403)
  t540 = extract<31:24>(v2403)
  t541 = extract<23:16>(v2403)
  t542 = extract<15:8>(v2403)
  t543 = extract<63:56>(v2059)
  t544 = extract<55:48>(v2059)
  t545 = extract<47:40>(v2059)
  t546 = extract<39:32>(v2059)
  t547 = extract<31:24>(v2059)
  t548 = extract<23:16>(v2059)
  t549 = extract<15:8>(v2059)
  t550 = extract<63:56>(v2049)
  t551 = extract<55:48>(v2049)
  t552 = extract<47:40>(v2049)
  t553 = extract<39:32>(v2049)
  t554 = extract<31:24>(v2049)
  t555 = extract<23:16>(v2049)
  t556 = extract<15:8>(v2049)
  t557 = extract<31:0>(v2792)
  t558 = (v2798 & 0x1fffffff)
  t559 = extract<31:0>((0x1f + v2792))
  t560 = (v2809 & 0x1fffffff)
  t561 = extract<31:0>(v2824)
  t562 = (v2831 & 0x1fffffff)
  t563 = extract<31:24>(v2834)
  t564 = extract<23:16>(v2834)
  t565 = extract<15:8>(v2834)
  t566 = (v2812 - 0x1f)
  t567 = extract<31:0>((v2868 + v2824))
  t568 = extract<63:56>(v2822)
  t569 = extract<55:48>(v2822)
  t570 = extract<47:40>(v2822)
  t571 = extract<39:32>(v2822)
  t572 = extract<31:24>(v2822)
  t573 = extract<23:16>(v2822)
  t574 = extract<15:8>(v2822)
  t575 = (v2870 & 0x1fffffff)
  t576 = ((((v2862 == 1) ? 0x1 : 0x0) & ((v2914 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2902))
  t577 = zext<?>(v2935)
  t578 = extract<31:0>((0x1e + v2822))
  t579 = (v3042 & 0x1fffffff)
  t580 = (v3045 - v2801)
  t581 = extract<31:24>(v2801)
  t582 = extract<23:16>(v2801)
  t583 = extract<15:8>(v2801)
  t584 = (v3068 + zext<?>(v3055))
  t585 = (v3071 & 0x1fffffff)
  t586 = (v3096 - v2834)
  t587 = extract<63:56>(v3136)
  t588 = extract<55:48>(v3136)
  t589 = extract<47:40>(v3136)
  t590 = extract<39:32>(v3136)
  t591 = extract<31:24>(v3136)
  t592 = extract<23:16>(v3136)
  t593 = extract<15:8>(v3136)
  t594 = extract<63:56>(v3149)
  t595 = extract<55:48>(v3149)
  t596 = extract<47:40>(v3149)
  t597 = extract<39:32>(v3149)
  t598 = extract<31:24>(v3149)
  t599 = extract<23:16>(v3149)
  t600 = extract<15:8>(v3149)
  t601 = extract<63:56>(v3214)
  t602 = extract<55:48>(v3214)
  t603 = extract<47:40>(v3214)
  t604 = extract<39:32>(v3214)
  t605 = extract<31:24>(v3214)
  t606 = extract<23:16>(v3214)
  t607 = extract<15:8>(v3214)
  t608 = extract<63:56>(v3227)
  t609 = extract<55:48>(v3227)
  t610 = extract<47:40>(v3227)
  t611 = extract<39:32>(v3227)
  t612 = extract<31:24>(v3227)
  t613 = extract<23:16>(v3227)
  t614 = extract<15:8>(v3227)
  t615 = extract<63:56>(v3240)
  t616 = extract<55:48>(v3240)
  t617 = extract<47:40>(v3240)
  t618 = extract<39:32>(v3240)
  t619 = extract<31:24>(v3240)
  t620 = extract<23:16>(v3240)
  t621 = extract<15:8>(v3240)
  t622 = extract<31:0>(v2933)
  t623 = extract<63:56>(v2933)
  t624 = extract<55:48>(v2933)
  t625 = extract<47:40>(v2933)
  t626 = extract<39:32>(v2933)
  t627 = extract<31:24>(v2933)
  t628 = extract<23:16>(v2933)
  t629 = extract<15:8>(v2933)
  t630 = (extract<7:0>(v2933) + zext<?>(v3106))
  t631 = zext<?>(v3277)
  t632 = (extract<31:0>(v3636) + 0x22)
  t633 = (v3638 & 0x1fffffff)
  t634 = (v3647 - v2801)
  t635 = (v3663 + zext<?>(v3657))
  t636 = (v3666 & 0x1fffffff)
  t637 = (v3691 - v2834)
  t638 = (extract<7:0>(v2933) + zext<?>(v3701))
  t639 = zext<?>(v3718)
  t640 = extract<31:0>((0x1120 + v4614))
  t641 = (v4616 & 0x1fffffff)
  t642 = (v4621 - v2801)
  t643 = (extract<31:0>(v2824) + zext<?>(v4631))
  t644 = (0x1fffffff & v4637)
  t645 = (v4646 - v2834)
  t646 = (extract<7:0>(v4680) + zext<?>(v4670))
  t647 = zext<?>(v4699)
  t648 = extract<63:56>(v5334)
  t649 = extract<55:48>(v5334)
  t650 = extract<47:40>(v5334)
  t651 = extract<39:32>(v5334)
  t652 = extract<31:24>(v5334)
  t653 = extract<23:16>(v5334)
  t654 = extract<15:8>(v5334)
  t655 = extract<63:56>(v7506)
  t656 = extract<55:48>(v7506)
  t657 = extract<47:40>(v7506)
  t658 = extract<39:32>(v7506)
  t659 = extract<31:24>(v7506)
  t660 = extract<23:16>(v7506)
  t661 = extract<15:8>(v7506)
  t662 = extract<63:56>(v7785)
  t663 = extract<55:48>(v7785)
  t664 = extract<47:40>(v7785)
  t665 = extract<39:32>(v7785)
  t666 = extract<31:24>(v7785)
  t667 = extract<23:16>(v7785)
  t668 = extract<15:8>(v7785)
  t669 = extract<63:56>(v7354)
  t670 = extract<55:48>(v7354)
  t671 = extract<47:40>(v7354)
  t672 = extract<39:32>(v7354)
  t673 = extract<31:24>(v7354)
  t674 = extract<23:16>(v7354)
  t675 = extract<15:8>(v7354)
  t676 = extract<63:56>(v8779)
  t677 = extract<55:48>(v8779)
  t678 = extract<47:40>(v8779)
  t679 = extract<39:32>(v8779)
  t680 = extract<31:24>(v8779)
  t681 = extract<23:16>(v8779)
  t682 = extract<15:8>(v8779)
  t683 = extract<63:56>(v8814)
  t684 = extract<55:48>(v8814)
  t685 = extract<47:40>(v8814)
  t686 = extract<39:32>(v8814)
  t687 = extract<31:24>(v8814)
  t688 = extract<23:16>(v8814)
  t689 = extract<15:8>(v8814)
  t690 = extract<63:56>(v9102)
  t691 = extract<55:48>(v9102)
  t692 = extract<47:40>(v9102)
  t693 = extract<39:32>(v9102)
  t694 = extract<31:24>(v9102)
  t695 = extract<23:16>(v9102)
  t696 = extract<15:8>(v9102)
  t697 = extract<31:0>(v9129)
  t698 = (v9135 & 0x1fffffff)
  t699 = extract<31:0>((0x1f + v9129))
  t700 = (v9146 & 0x1fffffff)
  t701 = extract<31:0>(v9161)
  t702 = (v9168 & 0x1fffffff)
  t703 = extract<31:24>(v9171)
  t704 = extract<23:16>(v9171)
  t705 = extract<15:8>(v9171)
  t706 = (v9149 - 0x1f)
  t707 = extract<31:0>((v9205 + v9161))
  t708 = extract<63:56>(v9159)
  t709 = extract<55:48>(v9159)
  t710 = extract<47:40>(v9159)
  t711 = extract<39:32>(v9159)
  t712 = extract<31:24>(v9159)
  t713 = extract<23:16>(v9159)
  t714 = extract<15:8>(v9159)
  t715 = (v9207 & 0x1fffffff)
  t716 = ((((v9199 == 1) ? 0x1 : 0x0) & ((v9251 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9239))
  t717 = zext<?>(v9272)
  t718 = extract<31:0>((0x1e + v9159))
  t719 = (v9379 & 0x1fffffff)
  t720 = (v9382 - v9138)
  t721 = extract<31:24>(v9138)
  t722 = extract<23:16>(v9138)
  t723 = extract<15:8>(v9138)
  t724 = (v9405 + zext<?>(v9392))
  t725 = (v9408 & 0x1fffffff)
  t726 = (v9433 - v9171)
  t727 = extract<63:56>(v9473)
  t728 = extract<55:48>(v9473)
  t729 = extract<47:40>(v9473)
  t730 = extract<39:32>(v9473)
  t731 = extract<31:24>(v9473)
  t732 = extract<23:16>(v9473)
  t733 = extract<15:8>(v9473)
  t734 = extract<63:56>(v9486)
  t735 = extract<55:48>(v9486)
  t736 = extract<47:40>(v9486)
  t737 = extract<39:32>(v9486)
  t738 = extract<31:24>(v9486)
  t739 = extract<23:16>(v9486)
  t740 = extract<15:8>(v9486)
  t741 = extract<63:56>(v9551)
  t742 = extract<55:48>(v9551)
  t743 = extract<47:40>(v9551)
  t744 = extract<39:32>(v9551)
  t745 = extract<31:24>(v9551)
  t746 = extract<23:16>(v9551)
  t747 = extract<15:8>(v9551)
  t748 = extract<63:56>(v9564)
  t749 = extract<55:48>(v9564)
  t750 = extract<47:40>(v9564)
  t751 = extract<39:32>(v9564)
  t752 = extract<31:24>(v9564)
  t753 = extract<23:16>(v9564)
  t754 = extract<15:8>(v9564)
  t755 = extract<63:56>(v9577)
  t756 = extract<55:48>(v9577)
  t757 = extract<47:40>(v9577)
  t758 = extract<39:32>(v9577)
  t759 = extract<31:24>(v9577)
  t760 = extract<23:16>(v9577)
  t761 = extract<15:8>(v9577)
  t762 = extract<31:0>(v9270)
  t763 = extract<63:56>(v9270)
  t764 = extract<55:48>(v9270)
  t765 = extract<47:40>(v9270)
  t766 = extract<39:32>(v9270)
  t767 = extract<31:24>(v9270)
  t768 = extract<23:16>(v9270)
  t769 = extract<15:8>(v9270)
  t770 = (extract<7:0>(v9270) + zext<?>(v9443))
  t771 = zext<?>(v9614)
  t772 = (extract<31:0>(v9973) + 0x22)
  t773 = (v9975 & 0x1fffffff)
  t774 = (v9984 - v9138)
  t775 = (v10000 + zext<?>(v9994))
  t776 = (v10003 & 0x1fffffff)
  t777 = (v10028 - v9171)
  t778 = (extract<7:0>(v9270) + zext<?>(v10038))
  t779 = zext<?>(v10055)
  t780 = extract<31:0>((0x1120 + v10951))
  t781 = (v10953 & 0x1fffffff)
  t782 = (v10958 - v9138)
  t783 = (extract<31:0>(v9161) + zext<?>(v10968))
  t784 = (0x1fffffff & v10974)
  t785 = (v10983 - v9171)
  t786 = (extract<7:0>(v11017) + zext<?>(v11007))
  t787 = zext<?>(v11036)
  t788 = extract<63:56>(v13843)
  t789 = extract<55:48>(v13843)
  t790 = extract<47:40>(v13843)
  t791 = extract<39:32>(v13843)
  t792 = extract<31:24>(v13843)
  t793 = extract<23:16>(v13843)
  t794 = extract<15:8>(v13843)
  t795 = extract<63:56>(v14122)
  t796 = extract<55:48>(v14122)
  t797 = extract<47:40>(v14122)
  t798 = extract<39:32>(v14122)
  t799 = extract<31:24>(v14122)
  t800 = extract<23:16>(v14122)
  t801 = extract<15:8>(v14122)
  t802 = extract<63:56>(v13691)
  t803 = extract<55:48>(v13691)
  t804 = extract<47:40>(v13691)
  t805 = extract<39:32>(v13691)
  t806 = extract<31:24>(v13691)
  t807 = extract<23:16>(v13691)
  t808 = extract<15:8>(v13691)
  t809 = extract<63:56>(v15116)
  t810 = extract<55:48>(v15116)
  t811 = extract<47:40>(v15116)
  t812 = extract<39:32>(v15116)
  t813 = extract<31:24>(v15116)
  t814 = extract<23:16>(v15116)
  t815 = extract<15:8>(v15116)
  t816 = extract<63:56>(v15151)
  t817 = extract<55:48>(v15151)
  t818 = extract<47:40>(v15151)
  t819 = extract<39:32>(v15151)
  t820 = extract<31:24>(v15151)
  t821 = extract<23:16>(v15151)
  t822 = extract<15:8>(v15151)
  t823 = extract<63:56>(v15439)
  t824 = extract<55:48>(v15439)
  t825 = extract<47:40>(v15439)
  t826 = extract<39:32>(v15439)
  t827 = extract<31:24>(v15439)
  t828 = extract<23:16>(v15439)
  t829 = extract<15:8>(v15439)
  t830 = extract<63:56>(v15532)
  t831 = extract<55:48>(v15532)
  t832 = extract<47:40>(v15532)
  t833 = extract<39:32>(v15532)
  t834 = extract<31:24>(v15532)
  t835 = extract<23:16>(v15532)
  t836 = extract<15:8>(v15532)
  t837 = extract<63:56>(v15712)
  t838 = extract<55:48>(v15712)
  t839 = extract<47:40>(v15712)
  t840 = extract<39:32>(v15712)
  t841 = extract<31:24>(v15712)
  t842 = extract<23:16>(v15712)
  t843 = extract<15:8>(v15712)
  t844 = (v15732 - 0x18)
  t845 = extract<31:0>(v15712)
  t846 = (v15747 + zext<?>(v15741))
  t847 = extract<63:56>(v15772)
  t848 = extract<55:48>(v15772)
  t849 = extract<47:40>(v15772)
  t850 = extract<39:32>(v15772)
  t851 = extract<31:24>(v15772)
  t852 = extract<23:16>(v15772)
  t853 = extract<15:8>(v15772)
  t854 = extract<63:56>(v15785)
  t855 = extract<55:48>(v15785)
  t856 = extract<47:40>(v15785)
  t857 = extract<39:32>(v15785)
  t858 = extract<31:24>(v15785)
  t859 = extract<23:16>(v15785)
  t860 = extract<15:8>(v15785)
  t861 = extract<63:56>(v15811)
  t862 = extract<55:48>(v15811)
  t863 = extract<47:40>(v15811)
  t864 = extract<39:32>(v15811)
  t865 = extract<31:24>(v15811)
  t866 = extract<23:16>(v15811)
  t867 = extract<15:8>(v15811)
  t868 = extract<63:56>(v15837)
  t869 = extract<55:48>(v15837)
  t870 = extract<47:40>(v15837)
  t871 = extract<39:32>(v15837)
  t872 = extract<31:24>(v15837)
  t873 = extract<23:16>(v15837)
  t874 = extract<15:8>(v15837)
  t875 = extract<63:56>(v15863)
  t876 = extract<55:48>(v15863)
  t877 = extract<47:40>(v15863)
  t878 = extract<39:32>(v15863)
  t879 = extract<31:24>(v15863)
  t880 = extract<23:16>(v15863)
  t881 = extract<15:8>(v15863)
  t882 = extract<63:56>(v15876)
  t883 = extract<55:48>(v15876)
  t884 = extract<47:40>(v15876)
  t885 = extract<39:32>(v15876)
  t886 = extract<31:24>(v15876)
  t887 = extract<23:16>(v15876)
  t888 = extract<15:8>(v15876)
  t889 = extract<63:56>(v15889)
  t890 = extract<55:48>(v15889)
  t891 = extract<47:40>(v15889)
  t892 = extract<39:32>(v15889)
  t893 = extract<31:24>(v15889)
  t894 = extract<23:16>(v15889)
  t895 = extract<15:8>(v15889)
  t896 = extract<63:56>(v15902)
  t897 = extract<55:48>(v15902)
  t898 = extract<47:40>(v15902)
  t899 = extract<39:32>(v15902)
  t900 = extract<31:24>(v15902)
  t901 = extract<23:16>(v15902)
  t902 = extract<15:8>(v15902)
  t903 = (extract<31:0>(v16169) + zext<?>(v16178))
  t904 = extract<63:56>(v16200)
  t905 = extract<55:48>(v16200)
  t906 = extract<47:40>(v16200)
  t907 = extract<39:32>(v16200)
  t908 = extract<31:24>(v16200)
  t909 = extract<23:16>(v16200)
  t910 = extract<15:8>(v16200)
  t911 = extract<63:56>(v16316)
  t912 = extract<55:48>(v16316)
  t913 = extract<47:40>(v16316)
  t914 = extract<39:32>(v16316)
  t915 = extract<31:24>(v16316)
  t916 = extract<23:16>(v16316)
  t917 = extract<15:8>(v16316)
  t918 = extract<63:56>(v16425)
  t919 = extract<55:48>(v16425)
  t920 = extract<47:40>(v16425)
  t921 = extract<39:32>(v16425)
  t922 = extract<31:24>(v16425)
  t923 = extract<23:16>(v16425)
  t924 = extract<15:8>(v16425)
  t925 = extract<63:56>(v16505)
  t926 = extract<55:48>(v16505)
  t927 = extract<47:40>(v16505)
  t928 = extract<39:32>(v16505)
  t929 = extract<31:24>(v16505)
  t930 = extract<23:16>(v16505)
  t931 = extract<15:8>(v16505)
  t932 = (extract<31:0>(v16525) & extract<31:0>(v16443))
  t933 = extract<63:56>(v16528)
  t934 = extract<55:48>(v16528)
  t935 = extract<47:40>(v16528)
  t936 = extract<39:32>(v16528)
  t937 = extract<31:24>(v16527)
  t938 = extract<23:16>(v16527)
  t939 = extract<15:8>(v16527)
  t940 = extract<63:56>(v16561)
  t941 = extract<55:48>(v16561)
  t942 = extract<47:40>(v16561)
  t943 = extract<39:32>(v16561)
  t944 = extract<31:24>(v16561)
  t945 = extract<23:16>(v16561)
  t946 = extract<15:8>(v16561)
  t947 = extract<63:56>(v18233)
  t948 = extract<55:48>(v18233)
  t949 = extract<47:40>(v18233)
  t950 = extract<39:32>(v18233)
  t951 = extract<31:24>(v18233)
  t952 = extract<23:16>(v18233)
  t953 = extract<15:8>(v18233)
  t954 = extract<63:56>(v18457)
  t955 = extract<55:48>(v18457)
  t956 = extract<47:40>(v18457)
  t957 = extract<39:32>(v18457)
  t958 = extract<31:24>(v18457)
  t959 = extract<23:16>(v18457)
  t960 = extract<15:8>(v18457)
  t961 = extract<63:56>(v18800)
  t962 = extract<55:48>(v18800)
  t963 = extract<47:40>(v18800)
  t964 = extract<39:32>(v18800)
  t965 = extract<31:24>(v18800)
  t966 = extract<23:16>(v18800)
  t967 = extract<15:8>(v18800)
  t968 = extract<63:56>(v19357)
  t969 = extract<55:48>(v19357)
  t970 = extract<47:40>(v19357)
  t971 = extract<39:32>(v19357)
  t972 = extract<31:24>(v19357)
  t973 = extract<23:16>(v19357)
  t974 = extract<15:8>(v19357)
  t975 = extract<63:56>(v20048)
  t976 = extract<55:48>(v20048)
  t977 = extract<47:40>(v20048)
  t978 = extract<39:32>(v20048)
  t979 = extract<31:24>(v20048)
  t980 = extract<23:16>(v20048)
  t981 = extract<15:8>(v20048)
  t982 = (extract<31:0>(v20430) & 0x1)
  t983 = extract<63:56>(v20490)
  t984 = extract<55:48>(v20490)
  t985 = extract<47:40>(v20490)
  t986 = extract<39:32>(v20490)
  t987 = extract<31:24>(v20489)
  t988 = extract<23:16>(v20489)
  t989 = extract<15:8>(v20489)
  t990 = extract<63:56>(v20600)
  t991 = extract<55:48>(v20600)
  t992 = extract<47:40>(v20600)
  t993 = extract<39:32>(v20600)
  t994 = extract<31:24>(v20600)
  t995 = extract<23:16>(v20600)
  t996 = extract<15:8>(v20600)
  t997 = extract<63:56>(v20742)
  t998 = extract<55:48>(v20742)
  t999 = extract<47:40>(v20742)
  t1000 = extract<39:32>(v20742)
  t1001 = extract<31:24>(v20742)
  t1002 = extract<23:16>(v20742)
  t1003 = extract<15:8>(v20742)
  t1004 = extract<63:56>(v20822)
  t1005 = extract<55:48>(v20822)
  t1006 = extract<47:40>(v20822)
  t1007 = extract<39:32>(v20822)
  t1008 = extract<31:24>(v20822)
  t1009 = extract<23:16>(v20822)
  t1010 = extract<15:8>(v20822)
  t1011 = extract<63:56>(v20860)
  t1012 = extract<55:48>(v20860)
  t1013 = extract<47:40>(v20860)
  t1014 = extract<39:32>(v20860)
  t1015 = extract<31:24>(v20860)
  t1016 = extract<23:16>(v20860)
  t1017 = extract<15:8>(v20860)
  t1018 = extract<63:56>(v21267)
  t1019 = extract<55:48>(v21267)
  t1020 = extract<47:40>(v21267)
  t1021 = extract<39:32>(v21267)
  t1022 = extract<31:24>(v21267)
  t1023 = extract<23:16>(v21267)
  t1024 = extract<15:8>(v21267)
  t1025 = extract<63:56>(v21332)
  t1026 = extract<55:48>(v21332)
  t1027 = extract<47:40>(v21332)
  t1028 = extract<39:32>(v21332)
  t1029 = extract<63:56>(v21429)
  t1030 = extract<55:48>(v21429)
  t1031 = extract<47:40>(v21429)
  t1032 = extract<39:32>(v21429)
  t1033 = extract<31:24>(v21429)
  t1034 = extract<23:16>(v21429)
  t1035 = extract<15:8>(v21429)
  t1036 = (v21460 - 0x14)
  t1037 = (extract<31:0>(v21475) + zext<?>(v21469))
  t1038 = extract<63:56>(v21493)
  t1039 = extract<55:48>(v21493)
  t1040 = extract<47:40>(v21493)
  t1041 = extract<39:32>(v21493)
  t1042 = extract<31:24>(v21493)
  t1043 = extract<23:16>(v21493)
  t1044 = extract<15:8>(v21493)
  t1045 = extract<63:56>(v21626)
  t1046 = extract<55:48>(v21626)
  t1047 = extract<47:40>(v21626)
  t1048 = extract<39:32>(v21626)
  t1049 = extract<31:24>(v21626)
  t1050 = extract<23:16>(v21626)
  t1051 = extract<15:8>(v21626)
  t1052 = ((((v21822 == 0) ? 0x1 : 0x0) | 0x1) & 0x51)
  t1053 = zext<?>(v21840)
  t1054 = extract<63:56>(v21855)
  t1055 = extract<55:48>(v21855)
  t1056 = extract<47:40>(v21855)
  t1057 = extract<39:32>(v21855)
  t1058 = extract<31:24>(v21855)
  t1059 = extract<23:16>(v21855)
  t1060 = extract<15:8>(v21855)
  t1061 = extract<63:56>(v21892)
  t1062 = extract<55:48>(v21892)
  t1063 = extract<47:40>(v21892)
  t1064 = extract<39:32>(v21892)
  t1065 = extract<63:56>(v22474)
  t1066 = extract<55:48>(v22474)
  t1067 = extract<47:40>(v22474)
  t1068 = extract<39:32>(v22474)
  t1069 = extract<31:24>(v22474)
  t1070 = extract<23:16>(v22474)
  t1071 = extract<15:8>(v22474)
  t1072 = extract<63:56>(v22487)
  t1073 = extract<55:48>(v22487)
  t1074 = extract<47:40>(v22487)
  t1075 = extract<39:32>(v22487)
  t1076 = extract<31:24>(v22487)
  t1077 = extract<23:16>(v22487)
  t1078 = extract<15:8>(v22487)
  t1079 = extract<63:56>(v22500)
  t1080 = extract<55:48>(v22500)
  t1081 = extract<47:40>(v22500)
  t1082 = extract<39:32>(v22500)
  t1083 = extract<31:24>(v22500)
  t1084 = extract<23:16>(v22500)
  t1085 = extract<15:8>(v22500)
  t1086 = extract<63:56>(v21746)
  t1087 = extract<55:48>(v21746)
  t1088 = extract<47:40>(v21746)
  t1089 = extract<39:32>(v21746)
  t1090 = extract<31:24>(v21746)
  t1091 = extract<23:16>(v21746)
  t1092 = extract<15:8>(v21746)
  t1093 = extract<63:56>(v22524)
  t1094 = extract<55:48>(v22524)
  t1095 = extract<47:40>(v22524)
  t1096 = extract<39:32>(v22524)
  t1097 = extract<31:24>(v22524)
  t1098 = extract<23:16>(v22524)
  t1099 = extract<15:8>(v22524)
  t1100 = extract<63:56>(v22436)
  t1101 = extract<55:48>(v22436)
  t1102 = extract<47:40>(v22436)
  t1103 = extract<39:32>(v22436)
  t1104 = extract<31:24>(v22436)
  t1105 = extract<23:16>(v22436)
  t1106 = extract<15:8>(v22436)
  t1107 = extract<63:56>(v22583)
  t1108 = extract<55:48>(v22583)
  t1109 = extract<47:40>(v22583)
  t1110 = extract<39:32>(v22583)
  t1111 = extract<31:24>(v22583)
  t1112 = extract<23:16>(v22583)
  t1113 = extract<15:8>(v22583)
  t1114 = extract<63:56>(v22641)
  t1115 = extract<55:48>(v22641)
  t1116 = extract<47:40>(v22641)
  t1117 = extract<39:32>(v22641)
  t1118 = extract<31:24>(v22641)
  t1119 = extract<23:16>(v22641)
  t1120 = extract<15:8>(v22641)
  t1121 = extract<63:56>(v22738)
  t1122 = extract<55:48>(v22738)
  t1123 = extract<47:40>(v22738)
  t1124 = extract<39:32>(v22738)
  t1125 = extract<31:24>(v22738)
  t1126 = extract<23:16>(v22738)
  t1127 = extract<15:8>(v22738)
  t1128 = extract<63:56>(v22952)
  t1129 = extract<55:48>(v22952)
  t1130 = extract<47:40>(v22952)
  t1131 = extract<39:32>(v22952)
  t1132 = extract<31:24>(v22952)
  t1133 = extract<23:16>(v22952)
  t1134 = extract<15:8>(v22952)
  t1135 = extract<63:56>(v23029)
  t1136 = extract<55:48>(v23029)
  t1137 = extract<47:40>(v23029)
  t1138 = extract<39:32>(v23029)
  t1139 = extract<31:24>(v23029)
  t1140 = extract<23:16>(v23029)
  t1141 = extract<15:8>(v23029)
  t1142 = extract<63:56>(v23286)
  t1143 = extract<55:48>(v23286)
  t1144 = extract<47:40>(v23286)
  t1145 = extract<39:32>(v23286)
  t1146 = extract<31:24>(v23286)
  t1147 = extract<23:16>(v23286)
  t1148 = extract<15:8>(v23286)
  t1149 = extract<63:56>(v23292)
  t1150 = extract<55:48>(v23292)
  t1151 = extract<47:40>(v23292)
  t1152 = extract<39:32>(v23292)
  t1153 = extract<31:24>(v23292)
  t1154 = extract<23:16>(v23292)
  t1155 = extract<15:8>(v23292)
  t1156 = extract<63:56>(v23296)
  t1157 = extract<55:48>(v23296)
  t1158 = extract<47:40>(v23296)
  t1159 = extract<39:32>(v23296)
  t1160 = extract<31:24>(v23296)
  t1161 = extract<23:16>(v23296)
  t1162 = extract<15:8>(v23296)
  t1163 = extract<63:56>(v23298)
  t1164 = extract<55:48>(v23298)
  t1165 = extract<47:40>(v23298)
  t1166 = extract<39:32>(v23298)
  t1167 = extract<31:24>(v23298)
  t1168 = extract<23:16>(v23298)
  t1169 = extract<15:8>(v23298)
  t1170 = extract<63:56>(v23306)
  t1171 = extract<55:48>(v23306)
  t1172 = extract<47:40>(v23306)
  t1173 = extract<39:32>(v23306)
  t1174 = extract<31:24>(v23306)
  t1175 = extract<23:16>(v23306)
  t1176 = extract<15:8>(v23306)
  t1177 = extract<63:56>(v23336)
  t1178 = extract<55:48>(v23336)
  t1179 = extract<47:40>(v23336)
  t1180 = extract<39:32>(v23336)
  t1181 = extract<31:24>(v23336)
  t1182 = extract<23:16>(v23336)
  t1183 = extract<15:8>(v23336)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ab5a8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428bfa12: mov rbp, rsp
    rbp = v2770;

    // 0x1428bfa1c: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1428bfa24: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1428bfa31: mov r13d, eax
    r13 = t1;

    // 0x1428bfa34: and r13d, edx
    r13 = t2;

    // 0x1428bfa37: lea ecx, [rax + 0x1f]
    rcx = t3;

    // 0x1428bfa3a: and ecx, edx
    rcx = t4;

    // 0x1428bfa3c: mov rbx, rax
    rbx = v2792;

    // 0x1428bfa3f: mov r8, rax
    r8 = v2792;

    // 0x1428bfa42: shr rbx, 0x1d
    rbx = t5;

    // 0x1428bfa46: mov eax, ebx
    rax = t6;

    // 0x1428bfa48: and eax, edx
    rax = t7;

    // 0x1428bfa50: mov r9d, eax
    r9 = t7;

    // 0x1428bfa5b: setb al
    rax = t8;

    // 0x1428bfa5e: lea edx, [rax + rbx]
    rdx = t9;

    // 0x1428bfa61: mov rsi, rdx
    rsi = v2871;

    // 0x1428bfa64: shl rsi, 0x1d
    rsi = t10;

    // 0x1428bfa68: or rcx, rsi
    rcx = t11;

    // 0x1428bfa6b: mov rsi, r8
    rsi = v2822;

    // 0x1428bfa72: shr rsi, 0x3a
    rsi = t12;

    // 0x1428bfa7c: sete dl
    rdx = t13;

    // 0x1428bfa7f: and al, dl
    rax = t14;

    // 0x1428bfa81: add al, sil
    rax = t15;

    // 0x1428bfa84: mov r15, rsi
    r15 = v2902;

    // 0x1428bfa87: movzx eax, al
    rax = t16;

    // 0x1428bfa8a: shl rax, 0x3a
    rax = t17;

    // 0x1428bfa98: and rcx, r14
    rcx = t18;

    // 0x1428bfa9b: or rcx, rax
    rcx = t19;

    // 0x1428bfad6: sub rdx, rcx
    rdx = t20;

    // 0x1428bfad9: imul rdx, rsi
    rdx = v3030;

    // 0x1428bfadd: lea eax, [r8 + 0x1e]
    rax = t21;

    // 0x1428bfae1: and eax, r10d
    rax = t22;

    // 0x1428bfaeb: mov esi, ebx
    rsi = t23;

    // 0x1428bfaed: adc esi, 0
    rsi = t24;

    // 0x1428bfaf0: mov edi, esi
    rdi = t24;

    // 0x1428bfaf2: shl rsi, 0x1d
    rsi = t25;

    // 0x1428bfaf6: or rax, rsi
    rax = t26;

    // 0x1428bfaf9: and edi, r10d
    rdi = t27;

    // 0x1428bfb06: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1428bfb11: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1428bfb1a: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1428bfb32: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1428bfb3e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1428bfb4d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1428bfb59: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1428bfb68: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1428bfb77: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1428bfb8b: mov ecx, r15d
    rcx = t28;

    // 0x1428bfb92: adc cl, 0
    rcx = t29;

    // 0x1428bfb95: movzx esi, cl
    rsi = t30;

    // 0x1428bfb98: shl rsi, 0x3a
    rsi = t31;

    // 0x1428bfb9c: and rax, r14
    rax = t32;

    // 0x1428bfba6: sub rax, r9
    rax = t33;

    // 0x1428bfbb3: mov r8, r11
    r8 = v3253;

    // 0x1428bfbb6: xor r8, rdi
    r8 = v3305;

    // 0x1428bfbbd: mov rcx, r8
    rcx = v3316;

    // 0x1428bfbc4: mov rdx, r8
    rdx = v3316;

    // 0x1428bfbce: add rax, rsi
    rax = t34;

    // 0x1428bfbe2: mov rdi, r11
    rdi = v3253;

    // 0x1428bfbe5: xor rdi, rsi
    rdi = v3364;

    // 0x1428bfbec: mov rcx, rdi
    rcx = v3375;

    // 0x1428bfbf3: mov r8, rdi
    r8 = v3375;

    // 0x1428bfbfa: shr r8, cl
    r8 = v3390;

    // 0x1428bfc1e: mov r8, r11
    r8 = v3253;

    // 0x1428bfc21: xor r8, rdi
    r8 = v3431;

    // 0x1428bfc28: mov rcx, r8
    rcx = v3442;

    // 0x1428bfc2f: mov r14, r8
    r14 = v3442;

    // 0x1428bfc63: mov r8, r11
    r8 = v3253;

    // 0x1428bfc66: xor r8, rsi
    r8 = v3514;

    // 0x1428bfc6d: mov rcx, r8
    rcx = v3525;

    // 0x1428bfc74: mov r14, r8
    r14 = v3525;

    // 0x1428bfca7: sub rax, rdx
    rax = v3604;

    // 0x1428bfcaa: add rdx, r9
    rdx = v3295;

    // 0x1428bfcad: mov r12, qword ptr [rbp - 0x30]
    r12 = v3015;

    // 0x1428bfcb1: imul rax, r12
    rax = v3612;

    // 0x1428bfcb9: mov rax, qword ptr [rbp - 0x18]
    rax = v2822;

    // 0x1428bfcbd: add eax, 0x22
    rax = t35;

    // 0x1428bfcc0: and eax, r10d
    rax = t36;

    // 0x1428bfcc6: mov edx, ebx
    rdx = t37;

    // 0x1428bfcc8: adc edx, 0
    rdx = t38;

    // 0x1428bfccb: mov esi, edx
    rsi = t38;

    // 0x1428bfccd: shl rdx, 0x1d
    rdx = t39;

    // 0x1428bfcd1: or rax, rdx
    rax = t40;

    // 0x1428bfcd4: and esi, r10d
    rsi = t41;

    // 0x1428bfcda: mov edx, r15d
    rdx = t42;

    // 0x1428bfcdd: adc dl, 0
    rdx = t43;

    // 0x1428bfce0: movzx edx, dl
    rdx = t44;

    // 0x1428bfce3: shl rdx, 0x3a
    rdx = t45;

    // 0x1428bfcf1: and rax, rsi
    rax = t46;

    // 0x1428bfcf4: or rax, rdx
    rax = t47;

    // 0x1428bfcf7: mov rdi, r11
    rdi = v3253;

    // 0x1428bfcfd: or rdi, rcx
    rdi = v3634;

    // 0x1428bfd0a: mov rsi, rdi
    rsi = v3754;

    // 0x1428bfd0d: xor rsi, r9
    rsi = v3761;

    // 0x1428bfd14: mov rcx, rsi
    rcx = v3772;

    // 0x1428bfd1b: mov r8, rsi
    r8 = v3772;

    // 0x1428bfd2f: mov r11, rdi
    r11 = v3754;

    // 0x1428bfd32: xor r11, rdx
    r11 = v3801;

    // 0x1428bfd39: mov rcx, r11
    rcx = v3812;

    // 0x1428bfd40: mov r14, r11
    r14 = v3812;

    // 0x1428bfd5b: mov r9, r14
    r9 = v3859;

    // 0x1428bfd75: mov r14, rdi
    r14 = v3754;

    // 0x1428bfd78: xor rdi, rsi
    rdi = v3881;

    // 0x1428bfd7f: mov rcx, rdi
    rcx = v3892;

    // 0x1428bfd86: mov r8, rdi
    r8 = v3892;

    // 0x1428bfd8d: shr r8, cl
    r8 = v3907;

    // 0x1428bfdb5: mov rdi, r14
    rdi = v3883;

    // 0x1428bfdbf: xor rdi, rsi
    rdi = v3959;

    // 0x1428bfdc6: mov rcx, rdi
    rcx = v3981;

    // 0x1428bfdcd: mov r8, rdi
    r8 = v3981;

    // 0x1428bfdef: mov rcx, r13
    rcx = v4039;

    // 0x1428bfdf2: sub rcx, rax
    rcx = t48;

    // 0x1428bfe1b: imul rsi, rcx
    rsi = v4043;

    // 0x1428bfe23: sub rcx, rax
    rcx = t49;

    // 0x1428bfe26: add rax, rsi
    rax = t50;

    // 0x1428bfe29: sub rcx, rsi
    rcx = t51;

    // 0x1428bfe2c: imul rcx, r12
    rcx = v4125;

    // 0x1428bfe30: mov r15, r12
    r15 = v3628;

    // 0x1428bfe55: mov rax, rdx
    rax = v4161;

    // 0x1428bfe58: mov r8, rdx
    r8 = v4161;

    // 0x1428bfe5b: xor rax, rdi
    rax = v4168;

    // 0x1428bfe62: mov rcx, rax
    rcx = v4181;

    // 0x1428bfe69: mov r9, rax
    r9 = v4181;

    // 0x1428bfe7d: mov rsi, r8
    rsi = v4172;

    // 0x1428bfe80: mov r11, r8
    r11 = v4172;

    // 0x1428bfe83: xor rsi, rdx
    rsi = v4210;

    // 0x1428bfe8a: mov rcx, rsi
    rcx = v4223;

    // 0x1428bfe91: mov r8, rsi
    r8 = v4223;

    // 0x1428bfeb9: mov r12, rax
    r12 = v4283;

    // 0x1428bfeca: mov rdx, r11
    rdx = v4214;

    // 0x1428bfecd: mov rdi, r11
    rdi = v4214;

    // 0x1428bfed4: xor rdx, rax
    rdx = v4303;

    // 0x1428bfedb: mov rcx, rdx
    rcx = v4327;

    // 0x1428bfee2: mov rsi, rdx
    rsi = v4327;

    // 0x1428bff01: mov r8, r13
    r8 = v4039;

    // 0x1428bff04: mov r11, r13
    r11 = v4039;

    // 0x1428bff07: mov r10, qword ptr [rbp - 0x38]
    r10 = v3175;

    // 0x1428bff45: xor rdi, rsi
    rdi = v4447;

    // 0x1428bff4c: mov rcx, rdi
    rcx = v4456;

    // 0x1428bff53: mov r14, rdi
    r14 = v4456;

    // 0x1428bff8e: imul rcx, rsi
    rcx = v4541;

    // 0x1428bff92: mov r12, rsi
    r12 = v4539;

    // 0x1428bffaf: imul rdx, r15
    rdx = v4578;

    // 0x1428bffb6: mov r9, qword ptr [rbp - 0x18]
    r9 = v2822;

    // 0x1428bffba: lea esi, [r9 + 0x1120]
    rsi = t52;

    // 0x1428bffc6: and esi, ecx
    rsi = t53;

    // 0x1428bffcb: adc ebx, 0
    rbx = t54;

    // 0x1428bffce: and ecx, ebx
    rcx = t55;

    // 0x1428bffd0: shl rbx, 0x1d
    rbx = t56;

    // 0x1428bffd4: or rsi, rbx
    rsi = t57;

    // 0x1428bffe8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2933;

    // 0x1428bffec: adc dl, 0
    rdx = t58;

    // 0x1428bfff9: and rsi, rax
    rsi = t59;

    // 0x1428bfffc: movzx eax, dl
    rax = t60;

    // 0x1428bffff: shl rax, 0x3a
    rax = t61;

    // 0x1428c0003: or rsi, rax
    rsi = t62;

    // 0x1428c0010: mov rax, rcx
    rax = v4678;

    // 0x1428c0013: mov rbx, rcx
    rbx = v4678;

    // 0x1428c0016: xor rbx, rdx
    rbx = v4717;

    // 0x1428c001d: mov rcx, rbx
    rcx = v4730;

    // 0x1428c0024: mov r10, rbx
    r10 = v4730;

    // 0x1428c0038: mov r15, rax
    r15 = v4719;

    // 0x1428c003b: mov r14, rax
    r14 = v4719;

    // 0x1428c003e: xor r15, rdi
    r15 = v4759;

    // 0x1428c0045: mov rcx, r15
    rcx = v4772;

    // 0x1428c004c: mov rax, r15
    rax = v4772;

    // 0x1428c0053: shr rax, cl
    rax = v4787;

    // 0x1428c0082: mov r10, r14
    r10 = v4763;

    // 0x1428c0085: xor r10, rdi
    r10 = v4839;

    // 0x1428c008c: mov rcx, r10
    rcx = v4861;

    // 0x1428c0093: mov rbx, r10
    rbx = v4861;

    // 0x1428c00b4: sub r11, rsi
    r11 = t63;

    // 0x1428c00b9: or rcx, rdx
    rcx = v4832;

    // 0x1428c00c9: mov rdi, r14
    rdi = v4763;

    // 0x1428c00cc: xor rdi, rdx
    rdi = v4941;

    // 0x1428c00d3: mov rcx, rdi
    rcx = v4952;

    // 0x1428c00da: mov r10, rdi
    r10 = v4952;

    // 0x1428c0109: mov rbx, rax
    rbx = v5013;

    // 0x1428c010c: or rbx, r12
    rbx = v5031;

    // 0x1428c010f: imul rbx, r11
    rbx = v4917;

    // 0x1428c011d: mov rcx, qword ptr [rbp - 8]
    rcx = v2794;

    // 0x1428c0124: mov rdx, r9
    rdx = v4614;

    // 0x1428c0127: sub rdx, r13
    rdx = t64;

    // 0x1428c012a: add rdx, rax
    rdx = t65;

    // 0x1428c0137: add r9, rdx
    r9 = t66;

    // 0x1428c0161: mov r11, qword ptr [rbp - 0x60]
    r11 = v3201;

    // 0x1428c0165: mov rdx, r11
    rdx = v5112;

    // 0x1428c0168: xor rdx, r10
    rdx = v5110;

    // 0x1428c016f: mov rcx, rdx
    rcx = v5123;

    // 0x1428c0176: mov r14, rdx
    r14 = v5123;

    // 0x1428c018a: mov rax, r11
    rax = v5112;

    // 0x1428c018d: xor rax, rdi
    rax = v5152;

    // 0x1428c0194: mov rcx, rax
    rcx = v5163;

    // 0x1428c019b: mov r8, rax
    r8 = v5163;

    // 0x1428c01cd: mov rdi, r11
    rdi = v5112;

    // 0x1428c01d0: xor rdi, rdx
    rdi = v5230;

    // 0x1428c01d7: mov rcx, rdi
    rcx = v5241;

    // 0x1428c01de: mov r8, rdi
    r8 = v5241;

    // 0x1428c0206: mov r10, r13
    r10 = v4560;

    // 0x1428c0209: mov r8, r13
    r8 = v4560;

    // 0x1428c020c: sub r8, rsi
    r8 = t67;

    // 0x1428c020f: sub r8, rbx
    r8 = t68;

    // 0x1428c0212: mov r13, qword ptr [rbp - 0x30]
    r13 = v3015;

    // 0x1428c0216: imul r8, r13
    r8 = v5320;

    // 0x1428c021a: imul r9, r13
    r9 = v5075;

    // 0x1428c0227: or rcx, rax
    rcx = v5223;

    // 0x1428c0237: xor r11, rax
    r11 = v5365;

    // 0x1428c023e: mov rcx, r11
    rcx = v5374;

    // 0x1428c0245: mov r9, r11
    r9 = v5374;

    // 0x1428c0274: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3175;

    // 0x1428c028b: imul r15, rax
    r15 = v5102;

    // 0x1428c0292: mov r10, rdx
    r10 = v5485;

    // 0x1428c02ad: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3883;

    // 0x1428c02b4: xor r9, rdx
    r9 = v5504;

    // 0x1428c02bb: mov rcx, r9
    rcx = v5515;

    // 0x1428c02c2: mov rdi, r9
    rdi = v5515;

    // 0x1428c02fc: imul r10, r13
    r10 = v5493;

    // 0x1428c0311: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4074;

    // 0x1428c032e: mov rax, qword ptr [rbp - 0xf0]
    rax = v4505;

    // 0x1428c0339: lea rax, [rbx + rsi]
    rax = t69;

    // 0x1428c0345: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4434;

    // 0x1428c0355: mov r11, qword ptr [rbp - 0x80]
    r11 = v4214;

    // 0x1428c0359: xor r11, rsi
    r11 = v5705;

    // 0x1428c0360: mov rcx, r11
    rcx = v5716;

    // 0x1428c0367: mov rdx, r11
    rdx = v5716;

    // 0x1428c0374: mov r11, rdx
    r11 = v5745;

    // 0x1428c0381: mov r8, rax
    r8 = v5692;

    // 0x1428c0384: xor r8, rdi
    r8 = v5754;

    // 0x1428c038b: mov rcx, r8
    rcx = v5765;

    // 0x1428c0392: mov rdx, r8
    rdx = v5765;

    // 0x1428c03a7: mov r12, r11
    r12 = v5798;

    // 0x1428c03bb: mov r8, rax
    r8 = v5692;

    // 0x1428c03be: xor r8, rdi
    r8 = v5818;

    // 0x1428c03c5: mov rcx, r8
    rcx = v5829;

    // 0x1428c03cc: mov rsi, r8
    rsi = v5829;

    // 0x1428c03d3: shr rsi, cl
    rsi = v5844;

    // 0x1428c03ea: mov r8, rax
    r8 = v5692;

    // 0x1428c03ed: xor r8, rdi
    r8 = v5876;

    // 0x1428c03f4: mov rcx, r8
    rcx = v5887;

    // 0x1428c03fb: mov r11, r8
    r11 = v5887;

    // 0x1428c0429: sub r12, r15
    r12 = v5805;

    // 0x1428c044a: or r8, rcx
    r8 = v5918;

    // 0x1428c045b: xor rax, r8
    rax = v6012;

    // 0x1428c0462: mov rcx, rax
    rcx = v6021;

    // 0x1428c0469: mov r11, rax
    r11 = v6021;

    // 0x1428c04a5: mov r9, qword ptr [rbp - 0x78]
    r9 = v4763;

    // 0x1428c04a9: mov rsi, r9
    rsi = v6098;

    // 0x1428c04ac: xor rsi, rdi
    rsi = v6096;

    // 0x1428c04b3: mov rcx, rsi
    rcx = v6109;

    // 0x1428c04ba: mov rax, rsi
    rax = v6109;

    // 0x1428c04d1: mov r11, r9
    r11 = v6098;

    // 0x1428c04d4: xor r11, r8
    r11 = v6145;

    // 0x1428c04db: mov rcx, r11
    rcx = v6156;

    // 0x1428c04e2: mov rsi, r11
    rsi = v6156;

    // 0x1428c0504: mov r8, r9
    r8 = v6098;

    // 0x1428c0507: xor r8, rdi
    r8 = v6207;

    // 0x1428c050e: mov rcx, r8
    rcx = v6218;

    // 0x1428c0515: mov r11, r8
    r11 = v6218;

    // 0x1428c055e: sub rax, rdx
    rax = v6303;

    // 0x1428c0577: mov r8, r9
    r8 = v6098;

    // 0x1428c057a: xor r8, rdi
    r8 = v6350;

    // 0x1428c0581: mov rcx, r8
    rcx = v6361;

    // 0x1428c0588: mov r11, r8
    r11 = v6361;

    // 0x1428c05af: mov r8, rdi
    r8 = v6425;

    // 0x1428c05bc: xor r9, rdi
    r9 = v6429;

    // 0x1428c05c3: mov rcx, r9
    rcx = v6438;

    // 0x1428c05ca: mov r10, r9
    r10 = v6438;

    // 0x1428c05e5: add rax, rdx
    rax = v5981;

    // 0x1428c05e8: sub r10, r15
    r10 = v6496;

    // 0x1428c05f2: mov rcx, r10
    rcx = v6511;

    // 0x1428c05f5: sub rcx, rax
    rcx = v6530;

    // 0x1428c060d: add rcx, rdx
    rcx = v6550;

    // 0x1428c061a: sub rsi, rcx
    rsi = v6564;

    // 0x1428c0627: mov r12, qword ptr [rbp - 0x60]
    r12 = v3201;

    // 0x1428c062b: mov r11, r12
    r11 = v6576;

    // 0x1428c062e: xor r11, rdi
    r11 = v6574;

    // 0x1428c0635: mov rcx, r11
    rcx = v6587;

    // 0x1428c063c: mov r8, r11
    r8 = v6587;

    // 0x1428c0653: mov r14, r12
    r14 = v6576;

    // 0x1428c0656: xor r14, rbx
    r14 = v6623;

    // 0x1428c065d: mov rcx, r14
    rcx = v6634;

    // 0x1428c0664: mov r11, r14
    r11 = v6634;

    // 0x1428c0686: mov rbx, r12
    rbx = v6576;

    // 0x1428c0689: xor rbx, rdi
    rbx = v6685;

    // 0x1428c0690: mov rcx, rbx
    rcx = v6696;

    // 0x1428c0697: mov r14, rbx
    r14 = v6696;

    // 0x1428c06c5: mov r9, qword ptr [rbp - 8]
    r9 = v2794;

    // 0x1428c06d0: imul rsi, r9
    rsi = v6566;

    // 0x1428c06e4: mov r11, r12
    r11 = v6576;

    // 0x1428c06e7: xor r11, rdi
    r11 = v6794;

    // 0x1428c06ee: mov rcx, r11
    rcx = v6805;

    // 0x1428c06f5: mov r14, r11
    r14 = v6805;

    // 0x1428c0709: mov r9, r13
    r9 = v5328;

    // 0x1428c0722: mov rbx, r12
    rbx = v6576;

    // 0x1428c0729: mov r11, qword ptr [rbp - 0x90]
    r11 = v5334;

    // 0x1428c0738: mov r12, r10
    r12 = v6897;

    // 0x1428c073b: mov r11, rbx
    r11 = v6880;

    // 0x1428c073e: mov r13, rbx
    r13 = v6880;

    // 0x1428c074b: xor r11, r14
    r11 = v6905;

    // 0x1428c0752: mov rcx, r11
    rcx = v6914;

    // 0x1428c0759: mov r10, r11
    r10 = v6914;

    // 0x1428c0774: sub r10, r15
    r10 = v6963;

    // 0x1428c077e: mov rcx, r10
    rcx = v6970;

    // 0x1428c0781: sub rcx, rax
    rcx = v6989;

    // 0x1428c0784: sub rcx, rdx
    rcx = v6991;

    // 0x1428c0797: mov r10, qword ptr [rbp - 0x18]
    r10 = v5435;

    // 0x1428c07a8: mov r11, rbx
    r11 = v6880;

    // 0x1428c07ab: xor r11, rdi
    r11 = v7034;

    // 0x1428c07b2: mov rcx, r11
    rcx = v7045;

    // 0x1428c07b9: mov r14, r11
    r14 = v7045;

    // 0x1428c07d1: sub r14, r15
    r14 = v7085;

    // 0x1428c07df: mov rcx, r14
    rcx = v7092;

    // 0x1428c07e2: sub rcx, rax
    rcx = v7115;

    // 0x1428c07e5: sub rcx, rdx
    rcx = v7117;

    // 0x1428c07eb: sub rcx, r8
    rcx = v7133;

    // 0x1428c07fb: add rax, qword ptr [rbp - 0xc8]
    rax = v3123;

    // 0x1428c0802: add rax, rdx
    rax = v7159;

    // 0x1428c0808: add rax, r8
    rax = v7175;

    // 0x1428c0818: imul rdi, r10
    rdi = v7151;

    // 0x1428c082d: mov rax, qword ptr [rbp - 8]
    rax = v2794;

    // 0x1428c084b: or rax, qword ptr [rbp - 0x50]
    rax = v2990;

    // 0x1428c084f: mov rdi, r12
    rdi = v6945;

    // 0x1428c0856: mov r8, r12
    r8 = v6945;

    // 0x1428c0859: or r8, r10
    r8 = v7027;

    // 0x1428c0860: or r8, rax
    r8 = v7284;

    // 0x1428c0863: mov rax, qword ptr [rbp - 0xb0]
    rax = v3149;

    // 0x1428c086a: sub rax, rdx
    rax = t70;

    // 0x1428c0877: add rsi, rax
    rsi = t71;

    // 0x1428c0887: imul rsi, r8
    rsi = v7321;

    // 0x1428c088f: add r12, rsi
    r12 = t72;

    // 0x1428c089c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3162;

    // 0x1428c08ba: mov rax, qword ptr [rbp - 0xd0]
    rax = v4539;

    // 0x1428c08c1: or rax, qword ptr [rbp - 0x10]
    rax = v7396;

    // 0x1428c08cc: imul rdx, rax
    rdx = v7380;

    // 0x1428c08d0: or rdi, qword ptr [rbp - 0x58]
    rdi = v6763;

    // 0x1428c08de: or rdi, qword ptr [rbp - 0x38]
    rdi = v7438;

    // 0x1428c08e5: imul rsi, rdi
    rsi = v7452;

    // 0x1428c08fc: mov rax, r13
    rax = v6903;

    // 0x1428c08ff: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3136;

    // 0x1428c0903: sub rcx, r13
    rcx = v7492;

    // 0x1428c0906: imul rcx, r8
    rcx = v7494;

    // 0x1428c090a: add rcx, r13
    rcx = v7502;

    // 0x1428c092d: mov rcx, rax
    rcx = v7490;

    // 0x1428c0938: mov rax, qword ptr [rbp - 0xd8]
    rax = v4139;

    // 0x1428c095b: mov rdi, rax
    rdi = v7561;

    // 0x1428c0973: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5554;

    // 0x1428c0977: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5601;

    // 0x1428c09a0: mov rsi, rbx
    rsi = v7251;

    // 0x1428c09c6: mov rax, qword ptr [rbp - 0xe0]
    rax = v2673;

    // 0x1428c09cd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7205;

    // 0x1428c09d4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7506;

    // 0x1428c0a0e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3201;

    // 0x1428c0a24: or rax, rsi
    rax = v7914;

    // 0x1428c0a35: add rax, qword ptr [rbp - 0x50]
    rax = v7925;

    // 0x1428c0a4f: sub r9, rax
    r9 = v7943;

    // 0x1428c0a57: add r9, rax
    r9 = v7937;

    // 0x1428c0a5a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4139;

    // 0x1428c0a70: mov rdx, rax
    rdx = v7971;

    // 0x1428c0a73: xor rdx, rsi
    rdx = v7978;

    // 0x1428c0a7a: mov rcx, rdx
    rcx = v7989;

    // 0x1428c0a81: mov r8, rdx
    r8 = v7989;

    // 0x1428c0a9b: xor rax, rdx
    rax = v8029;

    // 0x1428c0aa2: mov rcx, rax
    rcx = v8038;

    // 0x1428c0aa9: mov r8, rax
    r8 = v8038;

    // 0x1428c0ac3: mov rcx, rdi
    rcx = v7967;

    // 0x1428c0b24: seta r12b
    r12 = t73;

    // 0x1428c0b68: add rax, qword ptr [rbp - 0x40]
    rax = v7896;

    // 0x1428c0b7a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7546;

    // 0x1428c0b7e: sub rdi, r9
    rdi = v8427;

    // 0x1428c0b81: add rdi, rax
    rdi = v8423;

    // 0x1428c0b8e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3201;

    // 0x1428c0bab: sub rax, r9
    rax = v8449;

    // 0x1428c0bae: sub r13, r9
    r13 = v8460;

    // 0x1428c0bb1: sub rcx, r9
    rcx = v8466;

    // 0x1428c0bb4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6283;

    // 0x1428c0bbc: mov rsi, qword ptr [rbp - 8]
    rsi = v7959;

    // 0x1428c0bc0: add rsi, rdi
    rsi = v8496;

    // 0x1428c0bc3: sub rax, rdi
    rax = v8470;

    // 0x1428c0bc6: sub r13, rdi
    r13 = v8478;

    // 0x1428c0bc9: sub rcx, rdi
    rcx = v8486;

    // 0x1428c0bcc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6467;

    // 0x1428c0bd4: add rsi, rax
    rsi = v8536;

    // 0x1428c0bd7: sub r13, rax
    r13 = v8518;

    // 0x1428c0bda: sub rcx, rax
    rcx = v8526;

    // 0x1428c0bdd: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7420;

    // 0x1428c0be8: add rsi, r13
    rsi = v8566;

    // 0x1428c0beb: sub rcx, r13
    rcx = v8556;

    // 0x1428c0bee: mov r14, qword ptr [rbp - 0x18]
    r14 = v7027;

    // 0x1428c0bf6: add rcx, rsi
    rcx = v8570;

    // 0x1428c0bf9: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1428c0c1e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6303;

    // 0x1428c0c25: sub r11, rax
    r11 = v8627;

    // 0x1428c0c2c: add r11, rax
    r11 = v8623;

    // 0x1428c0c2f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6511;

    // 0x1428c0c36: sub rcx, r11
    rcx = v8649;

    // 0x1428c0c50: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3227;

    // 0x1428c0c57: imul rsi, r10
    rsi = t74;

    // 0x1428c0c69: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7398;

    // 0x1428c0c70: imul rdx, rbx
    rdx = v8681;

    // 0x1428c0c97: add r8, rsi
    r8 = v8673;

    // 0x1428c0cb2: imul rdi, r10
    rdi = t75;

    // 0x1428c0cb6: add rdi, rsi
    rdi = v8729;

    // 0x1428c0cb9: imul rdi, r15
    rdi = v8733;

    // 0x1428c0cc7: imul r9, r10
    r9 = t76;

    // 0x1428c0ccb: add r9, rsi
    r9 = v8747;

    // 0x1428c0cce: add r8, rdi
    r8 = t77;

    // 0x1428c0cd1: sub r9, rdi
    r9 = t78;

    // 0x1428c0cd4: imul r9, r14
    r9 = v8767;

    // 0x1428c0cd8: add r9, r8
    r9 = t79;

    // 0x1428c0ce3: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3214;

    // 0x1428c0cea: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3240;

    // 0x1428c0cf1: sub rdi, rsi
    rdi = t80;

    // 0x1428c0cf4: imul rdi, qword ptr [rbp - 0x78]
    rdi = v8802;

    // 0x1428c0cf9: add rdi, rsi
    rdi = t81;

    // 0x1428c0d04: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6970;

    // 0x1428c0d0b: sub rsi, r11
    rsi = v8833;

    // 0x1428c0d0e: sub rsi, rax
    rsi = v8835;

    // 0x1428c0d11: mov rdi, rsi
    rdi = v8843;

    // 0x1428c0d21: mov r9, qword ptr [rbp - 0x80]
    r9 = v6945;

    // 0x1428c0d29: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7092;

    // 0x1428c0d30: sub rdi, r11
    rdi = v8869;

    // 0x1428c0d33: sub rdi, rax
    rdi = v8871;

    // 0x1428c0d36: sub rdi, rsi
    rdi = v8879;

    // 0x1428c0d39: mov r8, rdi
    r8 = v8887;

    // 0x1428c0d49: add r11, qword ptr [rbp - 0xc8]
    r11 = v3123;

    // 0x1428c0d50: add r11, rax
    r11 = v8907;

    // 0x1428c0d53: add r11, rsi
    r11 = v8915;

    // 0x1428c0d63: imul rdi, r14
    rdi = v8899;

    // 0x1428c0d7c: imul rax, rbx
    rax = v8964;

    // 0x1428c0d80: sub rdx, rcx
    rdx = v8685;

    // 0x1428c0d90: imul rsi, qword ptr [rbp - 0x58]
    rsi = v8980;

    // 0x1428c0da9: sub rdx, rdi
    rdx = v8992;

    // 0x1428c0db9: imul r8, r14
    r8 = v9024;

    // 0x1428c0dc4: add rax, rcx
    rax = v9036;

    // 0x1428c0dca: add rax, rdi
    rax = v9052;

    // 0x1428c0de8: pop rbp
    rbp = v2057;

    // 0x1428bfa12: mov rbp, rsp
    rbp = v9107;

    // 0x1428bfa1c: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1428bfa24: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8945;

    // 0x1428bfa31: mov r13d, eax
    r13 = t82;

    // 0x1428bfa34: and r13d, edx
    r13 = t83;

    // 0x1428bfa37: lea ecx, [rax + 0x1f]
    rcx = t84;

    // 0x1428bfa3a: and ecx, edx
    rcx = t85;

    // 0x1428bfa3c: mov rbx, rax
    rbx = v9129;

    // 0x1428bfa3f: mov r8, rax
    r8 = v9129;

    // 0x1428bfa42: shr rbx, 0x1d
    rbx = t86;

    // 0x1428bfa46: mov eax, ebx
    rax = t87;

    // 0x1428bfa48: and eax, edx
    rax = t88;

    // 0x1428bfa50: mov r9d, eax
    r9 = t88;

    // 0x1428bfa5b: setb al
    rax = t89;

    // 0x1428bfa5e: lea edx, [rax + rbx]
    rdx = t90;

    // 0x1428bfa61: mov rsi, rdx
    rsi = v9208;

    // 0x1428bfa64: shl rsi, 0x1d
    rsi = t91;

    // 0x1428bfa68: or rcx, rsi
    rcx = t92;

    // 0x1428bfa6b: mov rsi, r8
    rsi = v9159;

    // 0x1428bfa72: shr rsi, 0x3a
    rsi = t93;

    // 0x1428bfa7c: sete dl
    rdx = t94;

    // 0x1428bfa7f: and al, dl
    rax = t95;

    // 0x1428bfa81: add al, sil
    rax = t96;

    // 0x1428bfa84: mov r15, rsi
    r15 = v9239;

    // 0x1428bfa87: movzx eax, al
    rax = t97;

    // 0x1428bfa8a: shl rax, 0x3a
    rax = t98;

    // 0x1428bfa98: and rcx, r14
    rcx = t99;

    // 0x1428bfa9b: or rcx, rax
    rcx = t100;

    // 0x1428bfad6: sub rdx, rcx
    rdx = t101;

    // 0x1428bfadd: lea eax, [r8 + 0x1e]
    rax = t102;

    // 0x1428bfae1: and eax, r10d
    rax = t103;

    // 0x1428bfaeb: mov esi, ebx
    rsi = t104;

    // 0x1428bfaed: adc esi, 0
    rsi = t105;

    // 0x1428bfaf0: mov edi, esi
    rdi = t105;

    // 0x1428bfaf2: shl rsi, 0x1d
    rsi = t106;

    // 0x1428bfaf6: or rax, rsi
    rax = t107;

    // 0x1428bfaf9: and edi, r10d
    rdi = t108;

    // 0x1428bfb06: mov rsi, qword ptr [r12]
    rsi = v7772;

    // 0x1428bfb11: mov rsi, qword ptr [r12 + 8]
    rsi = v7785;

    // 0x1428bfb1a: mov rsi, qword ptr [r12 + 0x30]
    rsi = v7354;

    // 0x1428bfb26: mov rsi, qword ptr [r12 + 0x48]
    rsi = v7482;

    // 0x1428bfb32: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1428bfb3e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1428bfb4d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8592;

    // 0x1428bfb59: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1428bfb68: mov rsi, qword ptr [r12 + 0x150]
    rsi = v8779;

    // 0x1428bfb77: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8814;

    // 0x1428bfb8b: mov ecx, r15d
    rcx = t109;

    // 0x1428bfb92: adc cl, 0
    rcx = t110;

    // 0x1428bfb95: movzx esi, cl
    rsi = t111;

    // 0x1428bfb98: shl rsi, 0x3a
    rsi = t112;

    // 0x1428bfb9c: and rax, r14
    rax = t113;

    // 0x1428bfba6: sub rax, r9
    rax = t114;

    // 0x1428bfbb3: mov r8, r11
    r8 = v9590;

    // 0x1428bfbb6: xor r8, rdi
    r8 = v9642;

    // 0x1428bfbbd: mov rcx, r8
    rcx = v9653;

    // 0x1428bfbc4: mov rdx, r8
    rdx = v9653;

    // 0x1428bfbce: add rax, rsi
    rax = t115;

    // 0x1428bfbe2: mov rdi, r11
    rdi = v9590;

    // 0x1428bfbe5: xor rdi, rsi
    rdi = v9701;

    // 0x1428bfbec: mov rcx, rdi
    rcx = v9712;

    // 0x1428bfbf3: mov r8, rdi
    r8 = v9712;

    // 0x1428bfbfa: shr r8, cl
    r8 = v9727;

    // 0x1428bfc1e: mov r8, r11
    r8 = v9590;

    // 0x1428bfc21: xor r8, rdi
    r8 = v9768;

    // 0x1428bfc28: mov rcx, r8
    rcx = v9779;

    // 0x1428bfc2f: mov r14, r8
    r14 = v9779;

    // 0x1428bfc63: mov r8, r11
    r8 = v9590;

    // 0x1428bfc66: xor r8, rsi
    r8 = v9851;

    // 0x1428bfc6d: mov rcx, r8
    rcx = v9862;

    // 0x1428bfc74: mov r14, r8
    r14 = v9862;

    // 0x1428bfca7: sub rax, rdx
    rax = v9941;

    // 0x1428bfcaa: add rdx, r9
    rdx = v9632;

    // 0x1428bfcad: mov r12, qword ptr [rbp - 0x30]
    r12 = v9352;

    // 0x1428bfcb9: mov rax, qword ptr [rbp - 0x18]
    rax = v9159;

    // 0x1428bfcbd: add eax, 0x22
    rax = t116;

    // 0x1428bfcc0: and eax, r10d
    rax = t117;

    // 0x1428bfcc6: mov edx, ebx
    rdx = t118;

    // 0x1428bfcc8: adc edx, 0
    rdx = t119;

    // 0x1428bfccb: mov esi, edx
    rsi = t119;

    // 0x1428bfccd: shl rdx, 0x1d
    rdx = t120;

    // 0x1428bfcd1: or rax, rdx
    rax = t121;

    // 0x1428bfcd4: and esi, r10d
    rsi = t122;

    // 0x1428bfcda: mov edx, r15d
    rdx = t123;

    // 0x1428bfcdd: adc dl, 0
    rdx = t124;

    // 0x1428bfce0: movzx edx, dl
    rdx = t125;

    // 0x1428bfce3: shl rdx, 0x3a
    rdx = t126;

    // 0x1428bfcf1: and rax, rsi
    rax = t127;

    // 0x1428bfcf4: or rax, rdx
    rax = t128;

    // 0x1428bfcf7: mov rdi, r11
    rdi = v9590;

    // 0x1428bfcfd: or rdi, rcx
    rdi = v9971;

    // 0x1428bfd0a: mov rsi, rdi
    rsi = v10091;

    // 0x1428bfd14: mov rcx, rsi
    rcx = v10109;

    // 0x1428bfd1b: mov r8, rsi
    r8 = v10109;

    // 0x1428bfd2f: mov r11, rdi
    r11 = v10091;

    // 0x1428bfd39: mov rcx, r11
    rcx = v10149;

    // 0x1428bfd40: mov r14, r11
    r14 = v10149;

    // 0x1428bfd5b: mov r9, r14
    r9 = v10196;

    // 0x1428bfd75: mov r14, rdi
    r14 = v10091;

    // 0x1428bfd7f: mov rcx, rdi
    rcx = v10229;

    // 0x1428bfd86: mov r8, rdi
    r8 = v10229;

    // 0x1428bfdb5: mov rdi, r14
    rdi = v10220;

    // 0x1428bfdc6: mov rcx, rdi
    rcx = v10318;

    // 0x1428bfdcd: mov r8, rdi
    r8 = v10318;

    // 0x1428bfdef: mov rcx, r13
    rcx = v10376;

    // 0x1428bfdf2: sub rcx, rax
    rcx = t129;

    // 0x1428bfe1b: imul rsi, rcx
    rsi = v10380;

    // 0x1428bfe23: sub rcx, rax
    rcx = t130;

    // 0x1428bfe26: add rax, rsi
    rax = t131;

    // 0x1428bfe29: sub rcx, rsi
    rcx = t132;

    // 0x1428bfe30: mov r15, r12
    r15 = v9965;

    // 0x1428bfe55: mov rax, rdx
    rax = v10498;

    // 0x1428bfe58: mov r8, rdx
    r8 = v10498;

    // 0x1428bfe62: mov rcx, rax
    rcx = v10518;

    // 0x1428bfe69: mov r9, rax
    r9 = v10518;

    // 0x1428bfe7d: mov rsi, r8
    rsi = v10509;

    // 0x1428bfe80: mov r11, r8
    r11 = v10509;

    // 0x1428bfe8a: mov rcx, rsi
    rcx = v10560;

    // 0x1428bfe91: mov r8, rsi
    r8 = v10560;

    // 0x1428bfeb9: mov r12, rax
    r12 = v10620;

    // 0x1428bfeca: mov rdx, r11
    rdx = v10551;

    // 0x1428bfecd: mov rdi, r11
    rdi = v10551;

    // 0x1428bfedb: mov rcx, rdx
    rcx = v10664;

    // 0x1428bfee2: mov rsi, rdx
    rsi = v10664;

    // 0x1428bff01: mov r8, r13
    r8 = v10376;

    // 0x1428bff04: mov r11, r13
    r11 = v10376;

    // 0x1428bff07: mov r10, qword ptr [rbp - 0x38]
    r10 = v9512;

    // 0x1428bff4c: mov rcx, rdi
    rcx = v10793;

    // 0x1428bff53: mov r14, rdi
    r14 = v10793;

    // 0x1428bff8e: imul rcx, rsi
    rcx = v10878;

    // 0x1428bff92: mov r12, rsi
    r12 = v10876;

    // 0x1428bffb3: add rax, rdx
    rax = v10931;

    // 0x1428bffb6: mov r9, qword ptr [rbp - 0x18]
    r9 = v9159;

    // 0x1428bffba: lea esi, [r9 + 0x1120]
    rsi = t133;

    // 0x1428bffc6: and esi, ecx
    rsi = t134;

    // 0x1428bffcb: adc ebx, 0
    rbx = t135;

    // 0x1428bffce: and ecx, ebx
    rcx = t136;

    // 0x1428bffd0: shl rbx, 0x1d
    rbx = t137;

    // 0x1428bffd4: or rsi, rbx
    rsi = t138;

    // 0x1428bffe8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9270;

    // 0x1428bffec: adc dl, 0
    rdx = t139;

    // 0x1428bfff9: and rsi, rax
    rsi = t140;

    // 0x1428bfffc: movzx eax, dl
    rax = t141;

    // 0x1428bffff: shl rax, 0x3a
    rax = t142;

    // 0x1428c0003: or rsi, rax
    rsi = t143;

    // 0x1428c0010: mov rax, rcx
    rax = v11015;

    // 0x1428c0013: mov rbx, rcx
    rbx = v11015;

    // 0x1428c001d: mov rcx, rbx
    rcx = v11067;

    // 0x1428c0024: mov r10, rbx
    r10 = v11067;

    // 0x1428c0038: mov r15, rax
    r15 = v11056;

    // 0x1428c003b: mov r14, rax
    r14 = v11056;

    // 0x1428c0045: mov rcx, r15
    rcx = v11109;

    // 0x1428c004c: mov rax, r15
    rax = v11109;

    // 0x1428c0082: mov r10, r14
    r10 = v11100;

    // 0x1428c008c: mov rcx, r10
    rcx = v11198;

    // 0x1428c0093: mov rbx, r10
    rbx = v11198;

    // 0x1428c00b4: sub r11, rsi
    r11 = t144;

    // 0x1428c00c9: mov rdi, r14
    rdi = v11100;

    // 0x1428c00d3: mov rcx, rdi
    rcx = v11289;

    // 0x1428c00da: mov r10, rdi
    r10 = v11289;

    // 0x1428c0109: mov rbx, rax
    rbx = v11350;

    // 0x1428c010c: or rbx, r12
    rbx = v10884;

    // 0x1428c010f: imul rbx, r11
    rbx = v11254;

    // 0x1428c011d: mov rcx, qword ptr [rbp - 8]
    rcx = v9131;

    // 0x1428c0124: mov rdx, r9
    rdx = v10951;

    // 0x1428c0127: sub rdx, r13
    rdx = t145;

    // 0x1428c012a: add rdx, rax
    rdx = t146;

    // 0x1428c0137: add r9, rdx
    r9 = t147;

    // 0x1428c0161: mov r11, qword ptr [rbp - 0x60]
    r11 = v9538;

    // 0x1428c0165: mov rdx, r11
    rdx = v11449;

    // 0x1428c0168: xor rdx, r10
    rdx = v11447;

    // 0x1428c016f: mov rcx, rdx
    rcx = v11460;

    // 0x1428c0176: mov r14, rdx
    r14 = v11460;

    // 0x1428c018a: mov rax, r11
    rax = v11449;

    // 0x1428c018d: xor rax, rdi
    rax = v11489;

    // 0x1428c0194: mov rcx, rax
    rcx = v11500;

    // 0x1428c019b: mov r8, rax
    r8 = v11500;

    // 0x1428c01cd: mov rdi, r11
    rdi = v11449;

    // 0x1428c01d0: xor rdi, rdx
    rdi = v11567;

    // 0x1428c01d7: mov rcx, rdi
    rcx = v11578;

    // 0x1428c01de: mov r8, rdi
    r8 = v11578;

    // 0x1428c0206: mov r10, r13
    r10 = v10897;

    // 0x1428c0209: mov r8, r13
    r8 = v10897;

    // 0x1428c020c: sub r8, rsi
    r8 = t148;

    // 0x1428c020f: sub r8, rbx
    r8 = t149;

    // 0x1428c0212: mov r13, qword ptr [rbp - 0x30]
    r13 = v9352;

    // 0x1428c0227: or rcx, rax
    rcx = v11560;

    // 0x1428c0237: xor r11, rax
    r11 = v11702;

    // 0x1428c023e: mov rcx, r11
    rcx = v11711;

    // 0x1428c0245: mov r9, r11
    r9 = v11711;

    // 0x1428c0274: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9512;

    // 0x1428c028b: imul r15, rax
    r15 = v11439;

    // 0x1428c0292: mov r10, rdx
    r10 = v11822;

    // 0x1428c02ad: mov r9, qword ptr [rbp - 0xa0]
    r9 = v10220;

    // 0x1428c02bb: mov rcx, r9
    rcx = v11852;

    // 0x1428c02c2: mov rdi, r9
    rdi = v11852;

    // 0x1428c0311: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10411;

    // 0x1428c032e: mov rax, qword ptr [rbp - 0xf0]
    rax = v10842;

    // 0x1428c0339: lea rax, [rbx + rsi]
    rax = t150;

    // 0x1428c0345: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10771;

    // 0x1428c0355: mov r11, qword ptr [rbp - 0x80]
    r11 = v10551;

    // 0x1428c0360: mov rcx, r11
    rcx = v12053;

    // 0x1428c0367: mov rdx, r11
    rdx = v12053;

    // 0x1428c0374: mov r11, rdx
    r11 = v12082;

    // 0x1428c0381: mov r8, rax
    r8 = v12029;

    // 0x1428c038b: mov rcx, r8
    rcx = v12102;

    // 0x1428c0392: mov rdx, r8
    rdx = v12102;

    // 0x1428c03a7: mov r12, r11
    r12 = v12135;

    // 0x1428c03bb: mov r8, rax
    r8 = v12029;

    // 0x1428c03c5: mov rcx, r8
    rcx = v12166;

    // 0x1428c03cc: mov rsi, r8
    rsi = v12166;

    // 0x1428c03ea: mov r8, rax
    r8 = v12029;

    // 0x1428c03f4: mov rcx, r8
    rcx = v12224;

    // 0x1428c03fb: mov r11, r8
    r11 = v12224;

    // 0x1428c0402: shr r11, cl
    r11 = v12239;

    // 0x1428c0429: sub r12, r15
    r12 = v12142;

    // 0x1428c0462: mov rcx, rax
    rcx = v12358;

    // 0x1428c0469: mov r11, rax
    r11 = v12358;

    // 0x1428c0470: shr r11, cl
    r11 = v12373;

    // 0x1428c04a5: mov r9, qword ptr [rbp - 0x78]
    r9 = v11100;

    // 0x1428c04a9: mov rsi, r9
    rsi = v12435;

    // 0x1428c04b3: mov rcx, rsi
    rcx = v12446;

    // 0x1428c04ba: mov rax, rsi
    rax = v12446;

    // 0x1428c04d1: mov r11, r9
    r11 = v12435;

    // 0x1428c04db: mov rcx, r11
    rcx = v12493;

    // 0x1428c04e2: mov rsi, r11
    rsi = v12493;

    // 0x1428c0504: mov r8, r9
    r8 = v12435;

    // 0x1428c050e: mov rcx, r8
    rcx = v12555;

    // 0x1428c0515: mov r11, r8
    r11 = v12555;

    // 0x1428c055e: sub rax, rdx
    rax = v12640;

    // 0x1428c0577: mov r8, r9
    r8 = v12435;

    // 0x1428c0581: mov rcx, r8
    rcx = v12698;

    // 0x1428c0588: mov r11, r8
    r11 = v12698;

    // 0x1428c05af: mov r8, rdi
    r8 = v12762;

    // 0x1428c05c3: mov rcx, r9
    rcx = v12775;

    // 0x1428c05ca: mov r10, r9
    r10 = v12775;

    // 0x1428c05e5: add rax, rdx
    rax = v12318;

    // 0x1428c05e8: sub r10, r15
    r10 = v12833;

    // 0x1428c05f2: mov rcx, r10
    rcx = v12848;

    // 0x1428c05f5: sub rcx, rax
    rcx = v12867;

    // 0x1428c060d: add rcx, rdx
    rcx = v12887;

    // 0x1428c061a: sub rsi, rcx
    rsi = v12901;

    // 0x1428c0627: mov r12, qword ptr [rbp - 0x60]
    r12 = v9538;

    // 0x1428c062b: mov r11, r12
    r11 = v12913;

    // 0x1428c062e: xor r11, rdi
    r11 = v12911;

    // 0x1428c0635: mov rcx, r11
    rcx = v12924;

    // 0x1428c063c: mov r8, r11
    r8 = v12924;

    // 0x1428c0653: mov r14, r12
    r14 = v12913;

    // 0x1428c0656: xor r14, rbx
    r14 = v12960;

    // 0x1428c065d: mov rcx, r14
    rcx = v12971;

    // 0x1428c0664: mov r11, r14
    r11 = v12971;

    // 0x1428c0686: mov rbx, r12
    rbx = v12913;

    // 0x1428c0689: xor rbx, rdi
    rbx = v13022;

    // 0x1428c0690: mov rcx, rbx
    rcx = v13033;

    // 0x1428c0697: mov r14, rbx
    r14 = v13033;

    // 0x1428c06c5: mov r9, qword ptr [rbp - 8]
    r9 = v9131;

    // 0x1428c06e4: mov r11, r12
    r11 = v12913;

    // 0x1428c06e7: xor r11, rdi
    r11 = v13131;

    // 0x1428c06ee: mov rcx, r11
    rcx = v13142;

    // 0x1428c06f5: mov r14, r11
    r14 = v13142;

    // 0x1428c0709: mov r9, r13
    r9 = v11665;

    // 0x1428c0722: mov rbx, r12
    rbx = v12913;

    // 0x1428c0729: mov r11, qword ptr [rbp - 0x90]
    r11 = v11671;

    // 0x1428c0738: mov r12, r10
    r12 = v13234;

    // 0x1428c073b: mov r11, rbx
    r11 = v13217;

    // 0x1428c073e: mov r13, rbx
    r13 = v13217;

    // 0x1428c074b: xor r11, r14
    r11 = v13242;

    // 0x1428c0752: mov rcx, r11
    rcx = v13251;

    // 0x1428c0759: mov r10, r11
    r10 = v13251;

    // 0x1428c0774: sub r10, r15
    r10 = v13300;

    // 0x1428c077e: mov rcx, r10
    rcx = v13307;

    // 0x1428c0781: sub rcx, rax
    rcx = v13326;

    // 0x1428c0784: sub rcx, rdx
    rcx = v13328;

    // 0x1428c0787: sub rcx, rsi
    rcx = v13336;

    // 0x1428c0797: mov r10, qword ptr [rbp - 0x18]
    r10 = v11772;

    // 0x1428c07a8: mov r11, rbx
    r11 = v13217;

    // 0x1428c07ab: xor r11, rdi
    r11 = v13371;

    // 0x1428c07b2: mov rcx, r11
    rcx = v13382;

    // 0x1428c07b9: mov r14, r11
    r14 = v13382;

    // 0x1428c07d1: sub r14, r15
    r14 = v13422;

    // 0x1428c07df: mov rcx, r14
    rcx = v13429;

    // 0x1428c07e2: sub rcx, rax
    rcx = v13452;

    // 0x1428c07e5: sub rcx, rdx
    rcx = v13454;

    // 0x1428c07e8: sub rcx, rsi
    rcx = v13462;

    // 0x1428c07eb: sub rcx, r8
    rcx = v13470;

    // 0x1428c07fb: add rax, qword ptr [rbp - 0xc8]
    rax = v9460;

    // 0x1428c0802: add rax, rdx
    rax = v13496;

    // 0x1428c0805: add rax, rsi
    rax = v13504;

    // 0x1428c0808: add rax, r8
    rax = v13512;

    // 0x1428c081c: add rcx, rdi
    rcx = v13530;

    // 0x1428c082d: mov rax, qword ptr [rbp - 8]
    rax = v9131;

    // 0x1428c084b: or rax, qword ptr [rbp - 0x50]
    rax = v9327;

    // 0x1428c084f: mov rdi, r12
    rdi = v13282;

    // 0x1428c0856: mov r8, r12
    r8 = v13282;

    // 0x1428c0859: or r8, r10
    r8 = v13364;

    // 0x1428c0860: or r8, rax
    r8 = v13599;

    // 0x1428c0863: mov rax, qword ptr [rbp - 0xb0]
    rax = v9486;

    // 0x1428c086a: sub rax, rdx
    rax = t151;

    // 0x1428c0877: add rsi, rax
    rsi = t152;

    // 0x1428c0887: imul rsi, r8
    rsi = v13658;

    // 0x1428c088f: add r12, rsi
    r12 = t153;

    // 0x1428c089c: mov rax, qword ptr [rbp - 0xb8]
    rax = v9499;

    // 0x1428c08b4: add rdx, rsi
    rdx = v13703;

    // 0x1428c08b7: add rsi, rax
    rsi = v13701;

    // 0x1428c08ba: mov rax, qword ptr [rbp - 0xd0]
    rax = v10876;

    // 0x1428c08c1: or rax, qword ptr [rbp - 0x10]
    rax = v13733;

    // 0x1428c08cc: imul rdx, rax
    rdx = v13717;

    // 0x1428c08d0: or rdi, qword ptr [rbp - 0x58]
    rdi = v13100;

    // 0x1428c08db: or rdi, r10
    rdi = v13364;

    // 0x1428c08de: or rdi, qword ptr [rbp - 0x38]
    rdi = v12804;

    // 0x1428c08f9: add r10, rsi
    r10 = v13811;

    // 0x1428c08fc: mov rax, r13
    rax = v13240;

    // 0x1428c08ff: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9473;

    // 0x1428c0903: sub rcx, r13
    rcx = v13829;

    // 0x1428c0906: imul rcx, r8
    rcx = v13831;

    // 0x1428c090a: add rcx, r13
    rcx = v13839;

    // 0x1428c092d: mov rcx, rax
    rcx = v13827;

    // 0x1428c0938: mov rax, qword ptr [rbp - 0xd8]
    rax = v10476;

    // 0x1428c095b: mov rdi, rax
    rdi = v13898;

    // 0x1428c0973: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11891;

    // 0x1428c0977: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11938;

    // 0x1428c09a0: mov rsi, rbx
    rsi = v13588;

    // 0x1428c09c6: mov rax, qword ptr [rbp - 0xe0]
    rax = v8600;

    // 0x1428c09cd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13542;

    // 0x1428c09d4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13843;

    // 0x1428c0a0e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9538;

    // 0x1428c0a24: or rax, rsi
    rax = v14251;

    // 0x1428c0a35: add rax, qword ptr [rbp - 0x50]
    rax = v14262;

    // 0x1428c0a4f: sub r9, rax
    r9 = v14280;

    // 0x1428c0a57: add r9, rax
    r9 = v14274;

    // 0x1428c0a5a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10476;

    // 0x1428c0a70: mov rdx, rax
    rdx = v14308;

    // 0x1428c0a7a: mov rcx, rdx
    rcx = v14326;

    // 0x1428c0a81: mov r8, rdx
    r8 = v14326;

    // 0x1428c0aa2: mov rcx, rax
    rcx = v14375;

    // 0x1428c0aa9: mov r8, rax
    r8 = v14375;

    // 0x1428c0ac3: mov rcx, rdi
    rcx = v14304;

    // 0x1428c0b24: seta r12b
    r12 = t154;

    // 0x1428c0b68: add rax, qword ptr [rbp - 0x40]
    rax = v14748;

    // 0x1428c0b7a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v13883;

    // 0x1428c0b7e: sub rdi, r9
    rdi = v14764;

    // 0x1428c0b81: add rdi, rax
    rdi = v14760;

    // 0x1428c0b8e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9538;

    // 0x1428c0bab: sub rax, r9
    rax = v14786;

    // 0x1428c0bae: sub r13, r9
    r13 = v14797;

    // 0x1428c0bb1: sub rcx, r9
    rcx = v14803;

    // 0x1428c0bb4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12620;

    // 0x1428c0bbc: mov rsi, qword ptr [rbp - 8]
    rsi = v14296;

    // 0x1428c0bc0: add rsi, rdi
    rsi = v14833;

    // 0x1428c0bc3: sub rax, rdi
    rax = v14807;

    // 0x1428c0bc6: sub r13, rdi
    r13 = v14815;

    // 0x1428c0bc9: sub rcx, rdi
    rcx = v14823;

    // 0x1428c0bcc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12804;

    // 0x1428c0bd4: add rsi, rax
    rsi = v14873;

    // 0x1428c0bd7: sub r13, rax
    r13 = v14855;

    // 0x1428c0bda: sub rcx, rax
    rcx = v14863;

    // 0x1428c0bdd: mov r15, qword ptr [rbp - 0xb8]
    r15 = v13757;

    // 0x1428c0be8: add rsi, r13
    rsi = v14903;

    // 0x1428c0beb: sub rcx, r13
    rcx = v14893;

    // 0x1428c0bee: mov r14, qword ptr [rbp - 0x18]
    r14 = v13364;

    // 0x1428c0bf6: add rcx, rsi
    rcx = v14907;

    // 0x1428c0bf9: mov r12, qword ptr [rbp - 0xe0]
    r12 = v8600;

    // 0x1428c0c1e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v12640;

    // 0x1428c0c25: sub r11, rax
    r11 = v14964;

    // 0x1428c0c2c: add r11, rax
    r11 = v14960;

    // 0x1428c0c2f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12848;

    // 0x1428c0c36: sub rcx, r11
    rcx = v14986;

    // 0x1428c0c50: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9564;

    // 0x1428c0c57: imul rsi, r10
    rsi = t155;

    // 0x1428c0c69: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v13735;

    // 0x1428c0c70: imul rdx, rbx
    rdx = v15018;

    // 0x1428c0c97: add r8, rsi
    r8 = v15010;

    // 0x1428c0cb2: imul rdi, r10
    rdi = t156;

    // 0x1428c0cb6: add rdi, rsi
    rdi = v15066;

    // 0x1428c0cc7: imul r9, r10
    r9 = t157;

    // 0x1428c0ccb: add r9, rsi
    r9 = v15084;

    // 0x1428c0cce: add r8, rdi
    r8 = v15050;

    // 0x1428c0cd1: sub r9, rdi
    r9 = v15088;

    // 0x1428c0cd8: add r9, r8
    r9 = v15096;

    // 0x1428c0ce3: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9551;

    // 0x1428c0cea: mov rdi, qword ptr [rbp - 0x100]
    rdi = v9577;

    // 0x1428c0cf1: sub rdi, rsi
    rdi = t158;

    // 0x1428c0cf4: imul rdi, qword ptr [rbp - 0x78]
    rdi = v15139;

    // 0x1428c0cf9: add rdi, rsi
    rdi = t159;

    // 0x1428c0d04: mov rsi, qword ptr [rbp - 0x90]
    rsi = v13307;

    // 0x1428c0d0b: sub rsi, r11
    rsi = v15170;

    // 0x1428c0d0e: sub rsi, rax
    rsi = v15172;

    // 0x1428c0d11: mov rdi, rsi
    rdi = v15180;

    // 0x1428c0d21: mov r9, qword ptr [rbp - 0x80]
    r9 = v13282;

    // 0x1428c0d29: mov rdi, qword ptr [rbp - 0x88]
    rdi = v13429;

    // 0x1428c0d30: sub rdi, r11
    rdi = v15206;

    // 0x1428c0d33: sub rdi, rax
    rdi = v15208;

    // 0x1428c0d36: sub rdi, rsi
    rdi = v15216;

    // 0x1428c0d39: mov r8, rdi
    r8 = v15224;

    // 0x1428c0d49: add r11, qword ptr [rbp - 0xc8]
    r11 = v9460;

    // 0x1428c0d50: add r11, rax
    r11 = v15244;

    // 0x1428c0d53: add r11, rsi
    r11 = v15252;

    // 0x1428c0d67: add rax, rdi
    rax = v15270;

    // 0x1428c0d7c: imul rax, rbx
    rax = v15301;

    // 0x1428c0d80: sub rdx, rcx
    rdx = v15022;

    // 0x1428c0d95: sub rdx, rsi
    rdx = v15307;

    // 0x1428c0da9: sub rdx, rdi
    rdx = v15329;

    // 0x1428c0dc4: add rax, rcx
    rax = v15373;

    // 0x1428c0dc7: add rax, rsi
    rax = v15381;

    // 0x1428c0dca: add rax, rdi
    rax = v15389;

    // 0x1428c0dcd: add rax, r8
    rax = v15397;

    // 0x1428c0de8: pop rbp
    rbp = v9102;

    // 0x140776ea7: mov rbp, rsp
    rbp = v15444;

    // 0x140776eb1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140776eb9: mov r14, qword ptr [r12 + 0x198]
    r14 = v15282;

    // 0x140776ee0: mov r11, rdx
    r11 = v15496;

    // 0x140776efc: mov rdi, rdx
    rdi = v15528;

    // 0x140776eff: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140776f0e: mov rdx, rcx
    rdx = v15534;

    // 0x140776f11: mov rbx, rcx
    rbx = v15534;

    // 0x140776f17: mov rcx, rdx
    rcx = v15540;

    // 0x140776f1a: mov r10, rdx
    r10 = v15540;

    // 0x140776f31: imul rdx, rdi
    rdx = v15573;

    // 0x140776f35: mov r8, rdi
    r8 = v15530;

    // 0x140776f59: imul r13, qword ptr [r12 + 0x50]
    r13 = t160;

    // 0x140776f6f: mov rdx, r10
    rdx = v15550;

    // 0x140776f82: imul rdi, r8
    rdi = v15658;

    // 0x140776f89: mov r15, r9
    r15 = v15466;

    // 0x140776f9a: lea rdi, [rsi + 0x18]
    rdi = t161;

    // 0x140776f9e: shr rsi, 0x29
    rsi = t162;

    // 0x140776fb3: and rdi, rdx
    rdi = t163;

    // 0x140776fba: mov edx, esi
    rdx = t164;

    // 0x140776fbc: adc edx, 0
    rdx = t165;

    // 0x140776fbf: mov rsi, qword ptr [r12]
    rsi = v14109;

    // 0x140776fca: mov rsi, qword ptr [r12 + 8]
    rsi = v14122;

    // 0x140776fd6: mov rsi, qword ptr [r12 + 0x30]
    rsi = v13691;

    // 0x140776fdf: mov rsi, qword ptr [r12 + 0x48]
    rsi = v13819;

    // 0x140776feb: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140776ff7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140777006: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140777015: mov r9, qword ptr [r12 + 0xf0]
    r9 = v14929;

    // 0x140777024: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x140777033: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140777042: mov rsi, qword ptr [r12 + 0x150]
    rsi = v15116;

    // 0x140777051: mov rsi, qword ptr [r12 + 0x170]
    rsi = v15151;

    // 0x14077706e: shl rdx, 0x29
    rdx = t166;

    // 0x140777072: or rdx, rdi
    rdx = t167;

    // 0x1407770aa: mov rax, r11
    rax = v15498;

    // 0x1407770ad: or rax, rsi
    rax = v15966;

    // 0x1407770b4: mov rcx, rbx
    rcx = v15538;

    // 0x1407770b7: sub rcx, rdx
    rcx = t168;

    // 0x1407770da: mov rcx, r10
    rcx = v15863;

    // 0x1407770dd: sub rcx, rbx
    rcx = t169;

    // 0x1407770e0: add rcx, rax
    rcx = t170;

    // 0x1407770ed: add r8, rcx
    r8 = t171;

    // 0x140777107: mov rcx, rdx
    rcx = v16078;

    // 0x14077712c: mov r10, r9
    r10 = v15970;

    // 0x140777136: mov rcx, r9
    rcx = v15970;

    // 0x14077713c: add r9, r13
    r9 = v15625;

    // 0x14077713f: and r9, rax
    r9 = t172;

    // 0x140777146: mov rax, r13
    rax = v15625;

    // 0x140777149: shr rax, 0x26
    rax = t173;

    // 0x140777150: adc eax, r10d
    rax = t174;

    // 0x140777153: shl rax, 0x26
    rax = t175;

    // 0x140777157: or rax, r9
    rax = t176;

    // 0x140777164: mov r11, rax
    r11 = v16200;

    // 0x140777167: xor r11, r10
    r11 = t177;

    // 0x14077716a: imul r11, r10
    r11 = t178;

    // 0x14077716e: mov rcx, r11
    rcx = v16218;

    // 0x140777171: shr rcx, 0x3c
    rcx = t179;

    // 0x140777175: mov r9, r11
    r9 = v16218;

    // 0x140777178: shr r9, 0x20
    r9 = t180;

    // 0x14077717c: shr r9, cl
    r9 = t181;

    // 0x140777189: mov r14, rax
    r14 = v16200;

    // 0x14077718c: xor r14, rbx
    r14 = t182;

    // 0x14077718f: imul r14, rbx
    r14 = t183;

    // 0x140777193: mov rcx, r14
    rcx = v16258;

    // 0x140777196: shr rcx, 0x3c
    rcx = t184;

    // 0x14077719a: mov rsi, r14
    rsi = v16258;

    // 0x14077719d: shr rsi, 0x20
    rsi = t185;

    // 0x1407771a1: shr rsi, cl
    rsi = t186;

    // 0x1407771a4: xor r9, r11
    r9 = t187;

    // 0x1407771a7: imul r9, r10
    r9 = t188;

    // 0x1407771ab: xor rsi, r14
    rsi = t189;

    // 0x1407771ae: imul rsi, rbx
    rsi = t190;

    // 0x1407771b2: xor r9, rsi
    r9 = t191;

    // 0x1407771b5: mov r14, rsi
    r14 = v16305;

    // 0x1407771c2: xor r10, r9
    r10 = t192;

    // 0x1407771cf: mov rsi, rax
    rsi = v16200;

    // 0x1407771d9: mov r11, rax
    r11 = v16200;

    // 0x1407771dc: xor r11, r9
    r11 = t193;

    // 0x1407771df: imul r11, r9
    r11 = t194;

    // 0x1407771e3: mov rcx, r11
    rcx = v16351;

    // 0x1407771e6: shr rcx, 0x3c
    rcx = t195;

    // 0x1407771ea: mov rbx, r11
    rbx = v16351;

    // 0x1407771ed: shr rbx, 0x20
    rbx = t196;

    // 0x1407771f1: shr rbx, cl
    rbx = t197;

    // 0x1407771f4: xor rbx, r11
    rbx = t198;

    // 0x1407771f7: imul rbx, r9
    rbx = t199;

    // 0x1407771fb: xor rbx, r14
    rbx = t200;

    // 0x14077720f: xor rax, rbx
    rax = t201;

    // 0x140777214: or rax, r10
    rax = t202;

    // 0x14077721e: sete bl
    rbx = t203;

    // 0x14077722b: mov r10, rsi
    r10 = v16329;

    // 0x14077722e: xor r10, r9
    r10 = t204;

    // 0x140777231: imul r10, r9
    r10 = t205;

    // 0x140777235: mov rcx, r10
    rcx = v16456;

    // 0x140777238: shr rcx, 0x3c
    rcx = t206;

    // 0x14077723c: mov r11, r10
    r11 = v16456;

    // 0x14077723f: shr r11, 0x20
    r11 = t207;

    // 0x140777243: shr r11, cl
    r11 = t208;

    // 0x140777246: xor r11, r10
    r11 = t209;

    // 0x140777249: imul r11, r9
    r11 = t210;

    // 0x14077724d: xor r11, r14
    r11 = t211;

    // 0x14077725a: xor rax, r11
    rax = t212;

    // 0x140777269: sete al
    rax = t213;

    // 0x14077726c: and eax, ebx
    rax = t214;

    // 0x140777272: imul r15, rax
    r15 = t215;

    // 0x140777280: mov rax, qword ptr [rbp - 0x38]
    rax = v15468;

    // 0x140777287: lea rsi, [rdi + r15]
    rsi = t216;

    // 0x14077728f: sub rcx, rsi
    rcx = t217;

    // 0x14077729c: add r9, rcx
    r9 = t218;

    // 0x1407772df: mov r10, rsi
    r10 = v16643;

    // 0x1407772e2: xor r10, r8
    r10 = v16650;

    // 0x1407772e9: mov rcx, r10
    rcx = v16661;

    // 0x1407772f0: mov rdx, r10
    rdx = v16661;

    // 0x14077730b: mov rax, rsi
    rax = v16643;

    // 0x14077730e: xor rax, r12
    rax = v16701;

    // 0x140777315: mov rcx, rax
    rcx = v16712;

    // 0x14077731c: mov r13, rax
    r13 = v16712;

    // 0x140777355: mov r10, rsi
    r10 = v16643;

    // 0x140777358: xor r10, r8
    r10 = v16779;

    // 0x14077735f: mov rcx, r10
    rcx = v16801;

    // 0x140777366: mov r12, r10
    r12 = v16801;

    // 0x14077738e: mov r14, qword ptr [rbp - 0x10]
    r14 = v15530;

    // 0x140777392: imul r9, r14
    r9 = v16584;

    // 0x1407773aa: xor rsi, rax
    rsi = v16890;

    // 0x1407773b1: mov rcx, rsi
    rcx = v16899;

    // 0x1407773b8: mov r12, rsi
    r12 = v16899;

    // 0x1407773bf: shr r12, cl
    r12 = v16914;

    // 0x1407773e8: sub rbx, qword ptr [rbp - 8]
    rbx = t219;

    // 0x1407773fa: add rax, r11
    rax = v16990;

    // 0x1407773fd: sub rbx, r9
    rbx = t220;

    // 0x140777400: add rax, rbx
    rax = t221;

    // 0x140777403: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15466;

    // 0x14077740a: add rdi, r15
    rdi = t222;

    // 0x14077740d: add rdi, r9
    rdi = t223;

    // 0x140777415: add rdi, rax
    rdi = v17034;

    // 0x140777441: mov r13, qword ptr [rbp - 0x20]
    r13 = v16078;

    // 0x140777449: mov rdi, qword ptr [rbp - 0x30]
    rdi = v16528;

    // 0x14077744d: imul rdx, rdi
    rdx = t224;

    // 0x140777451: mov r11, qword ptr [rbp - 0x18]
    r11 = v15540;

    // 0x140777458: sub rcx, rdx
    rcx = t225;

    // 0x14077745e: mov r15, rsi
    r15 = v17016;

    // 0x140777461: add rax, rdx
    rax = t226;

    // 0x140777464: imul rcx, r14
    rcx = v17097;

    // 0x140777468: add rax, rcx
    rax = t227;

    // 0x140777475: mov rdx, r9
    rdx = v17056;

    // 0x14077747b: add rdx, rdx
    rdx = v17139;

    // 0x14077747e: lea rcx, [r9 + rsi]
    rcx = v17135;

    // 0x140777482: mov r8, rcx
    r8 = v17154;

    // 0x140777485: sub rcx, rdx
    rcx = v17154;

    // 0x14077748c: mov rdx, r9
    rdx = v17056;

    // 0x1407774a6: mov r14, r9
    r14 = v17056;

    // 0x1407774ad: mov r10, r9
    r10 = v17056;

    // 0x1407774fa: mov r12, qword ptr [rbp - 0x38]
    r12 = v15468;

    // 0x14077750e: mov r9, r13
    r9 = v17077;

    // 0x140777515: imul rdx, rdi
    rdx = t228;

    // 0x140777519: mov rbx, r11
    rbx = v17087;

    // 0x14077751f: sub rcx, rdx
    rcx = t229;

    // 0x140777522: mov r13, r15
    r13 = v17113;

    // 0x140777528: add rax, rdx
    rax = t230;

    // 0x14077752b: mov r15, qword ptr [rbp - 0x10]
    r15 = v15530;

    // 0x14077752f: imul rcx, r15
    rcx = v17364;

    // 0x140777533: add rax, rcx
    rax = t231;

    // 0x140777540: mov rsi, qword ptr [rbp - 8]
    rsi = v17056;

    // 0x140777547: add rcx, rcx
    rcx = v17408;

    // 0x140777554: add rdx, rsi
    rdx = v17423;

    // 0x140777557: mov rdi, rdx
    rdi = v17425;

    // 0x14077755a: sub rdx, rcx
    rdx = v17425;

    // 0x140777577: mov r11, qword ptr [rbp - 0xc0]
    r11 = v17181;

    // 0x1407775cb: mov r9, qword ptr [rbp - 0x30]
    r9 = v16528;

    // 0x1407775cf: imul rdx, r9
    rdx = t232;

    // 0x1407775d6: sub rcx, rdx
    rcx = t233;

    // 0x1407775dc: add rax, rdx
    rax = t234;

    // 0x1407775df: mov rsi, r15
    rsi = v17390;

    // 0x1407775e2: imul rcx, r15
    rcx = v17585;

    // 0x1407775e6: add rax, rcx
    rax = t235;

    // 0x1407775f3: mov r15, qword ptr [rbp - 8]
    r15 = v17056;

    // 0x1407775fa: add rcx, rcx
    rcx = v17627;

    // 0x140777607: add rdx, r15
    rdx = v17642;

    // 0x14077760a: mov rdi, rdx
    rdi = v17644;

    // 0x14077760d: sub rdx, rcx
    rdx = v17644;

    // 0x14077766f: mov r11, qword ptr [rbp - 0x20]
    r11 = v16078;

    // 0x140777677: imul rdx, r9
    rdx = t236;

    // 0x14077767b: mov r10, qword ptr [rbp - 0x18]
    r10 = v15540;

    // 0x140777682: sub rcx, rdx
    rcx = t237;

    // 0x140777688: add rax, rdx
    rax = t238;

    // 0x14077768b: imul rcx, rsi
    rcx = v17793;

    // 0x14077768f: add rax, rcx
    rax = t239;

    // 0x14077769c: mov rdx, r15
    rdx = v17625;

    // 0x1407776a2: add rdx, rdx
    rdx = v17833;

    // 0x1407776a5: lea rdi, [r15 + rcx]
    rdi = v17829;

    // 0x1407776a9: mov r8, rdi
    r8 = v17848;

    // 0x1407776ac: sub rdi, rdx
    rdi = v17848;

    // 0x1407776b2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17217;

    // 0x14077770d: imul rdx, r9
    rdx = t240;

    // 0x140777714: sub rcx, rdx
    rcx = t241;

    // 0x14077771a: add rax, rdx
    rax = t242;

    // 0x14077771d: mov rbx, rsi
    rbx = v17609;

    // 0x140777720: imul rcx, rsi
    rcx = v18001;

    // 0x140777724: add rax, rcx
    rax = t243;

    // 0x140777734: add rcx, rcx
    rcx = v18041;

    // 0x140777741: lea rdi, [r15 + rdx]
    rdi = v18056;

    // 0x140777745: mov r8, rdi
    r8 = v18058;

    // 0x140777748: sub rdi, rcx
    rdi = v18058;

    // 0x140777758: mov r10, qword ptr [rbp - 0x58]
    r10 = v17217;

    // 0x1407777ab: mov r8, r11
    r8 = v17775;

    // 0x1407777b2: imul rdx, r9
    rdx = t244;

    // 0x1407777b6: mov r12, qword ptr [rbp - 0x18]
    r12 = v15540;

    // 0x1407777bd: sub rcx, rdx
    rcx = t245;

    // 0x1407777c3: add rax, rdx
    rax = t246;

    // 0x1407777c6: imul rcx, rbx
    rcx = v18203;

    // 0x1407777ca: mov rsi, rbx
    rsi = v18025;

    // 0x1407777cd: add rax, rcx
    rax = t247;

    // 0x1407777e1: add rcx, rcx
    rcx = v18254;

    // 0x1407777ee: add rdx, r15
    rdx = v18269;

    // 0x1407777f1: mov rdi, rdx
    rdi = v18271;

    // 0x1407777f4: sub rdx, rcx
    rdx = v18271;

    // 0x14077780d: mov r11, qword ptr [rbp - 0xc0]
    r11 = v17181;

    // 0x140777846: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15468;

    // 0x14077785e: imul rdx, r9
    rdx = t248;

    // 0x140777865: sub rcx, rdx
    rcx = t249;

    // 0x14077786b: add rax, rdx
    rax = t250;

    // 0x14077786e: imul rcx, rsi
    rcx = v18429;

    // 0x140777872: add rax, rcx
    rax = t251;

    // 0x140777883: mov rcx, r15
    rcx = v17625;

    // 0x140777889: add rcx, rcx
    rcx = v18480;

    // 0x14077788c: add r9, r15
    r9 = v18476;

    // 0x14077788f: mov r8, r9
    r8 = v18495;

    // 0x140777892: sub r8, rcx
    r8 = v18503;

    // 0x1407778a3: mov rcx, r8
    rcx = v18505;

    // 0x1407778e8: mov r12, rdi
    r12 = v18396;

    // 0x1407778fb: mov r11, qword ptr [rbp - 0x20]
    r11 = v16078;

    // 0x140777914: mov r10, r11
    r10 = v18669;

    // 0x140777927: mov rdi, qword ptr [rbp - 0x30]
    rdi = v16528;

    // 0x14077792b: mov r10, rax
    r10 = v18671;

    // 0x14077792e: imul r10, rdi
    r10 = t252;

    // 0x140777932: sub r8, r10
    r8 = t253;

    // 0x140777935: add r10, rdx
    r10 = t254;

    // 0x14077793d: sub r9, r10
    r9 = t255;

    // 0x140777940: add r9, r14
    r9 = v18738;

    // 0x140777943: imul r8, qword ptr [rbp - 0x10]
    r8 = v18718;

    // 0x140777948: sub r9, r8
    r9 = t256;

    // 0x140777955: add rdx, r9
    rdx = t257;

    // 0x140777958: mov r14, qword ptr [rbp - 0x40]
    r14 = v15466;

    // 0x14077795c: add r10, r14
    r10 = t258;

    // 0x14077795f: add r10, r8
    r10 = t259;

    // 0x140777962: mov rax, qword ptr [rbp - 0x28]
    rax = v15966;

    // 0x14077796a: add r10, rdx
    r10 = v18786;

    // 0x1407779a1: add rdx, rdx
    rdx = v18892;

    // 0x1407779a9: lea r8, [r15 + rcx]
    r8 = v18907;

    // 0x1407779cb: mov rdx, r15
    rdx = v17625;

    // 0x140777a29: add rcx, rbx
    rcx = v18883;

    // 0x140777a40: mov rdx, r11
    rdx = v18669;

    // 0x140777a60: mov rdx, r11
    rdx = v18669;

    // 0x140777a73: imul rbx, rdi
    rbx = t260;

    // 0x140777a77: lea r13, [r9 + rbx]
    r13 = t261;

    // 0x140777a98: mov rsi, qword ptr [rbp - 0x48]
    rsi = v16960;

    // 0x140777aa0: add r10, r8
    r10 = v19213;

    // 0x140777aad: mov r14, r12
    r14 = v18650;

    // 0x140777ab3: sub rcx, r13
    rcx = t262;

    // 0x140777ac0: add rdx, rcx
    rdx = t263;

    // 0x140777ae0: sub rcx, r13
    rcx = t264;

    // 0x140777af1: add rsi, r8
    rsi = v19303;

    // 0x140777af4: mov r11, qword ptr [rbp - 0x10]
    r11 = v15530;

    // 0x140777af8: imul rdx, r11
    rdx = v19256;

    // 0x140777afc: sub rcx, rdx
    rcx = t265;

    // 0x140777aff: add rsi, rcx
    rsi = t266;

    // 0x140777b02: add r9, rbx
    r9 = t267;

    // 0x140777b05: add r9, rdx
    r9 = t268;

    // 0x140777b08: mov rdi, qword ptr [rbp - 0x28]
    rdi = v15966;

    // 0x140777b10: add r9, rsi
    r9 = v19343;

    // 0x140777b24: mov rax, qword ptr [rbp - 8]
    rax = v17056;

    // 0x140777b2b: add rcx, rcx
    rcx = v19380;

    // 0x140777b38: lea rsi, [rax + rdx]
    rsi = v19395;

    // 0x140777b3c: mov r8, rsi
    r8 = v19397;

    // 0x140777b3f: sub rsi, rcx
    rsi = v19397;

    // 0x140777b5a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17217;

    // 0x140777b69: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v17208;

    // 0x140777ba2: mov rdx, qword ptr [rbp - 0x108]
    rdx = v15824;

    // 0x140777bbf: imul rsi, r11
    rsi = v19536;

    // 0x140777bda: add rax, rcx
    rax = v19565;

    // 0x140777bee: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v15970;

    // 0x140777bf5: mov r9, rdi
    r9 = v19616;

    // 0x140777bf8: xor r9, r8
    r9 = v19614;

    // 0x140777bff: mov rcx, r9
    rcx = v19627;

    // 0x140777c06: mov rdx, r9
    rdx = v19627;

    // 0x140777c1a: mov rbx, rdi
    rbx = v19616;

    // 0x140777c1d: xor rbx, rsi
    rbx = v19656;

    // 0x140777c24: mov rcx, rbx
    rcx = v19667;

    // 0x140777c2b: mov r13, rbx
    r13 = v19667;

    // 0x140777c5d: mov r9, rdi
    r9 = v19616;

    // 0x140777c60: xor r9, rsi
    r9 = v19735;

    // 0x140777c67: mov rcx, r9
    rcx = v19746;

    // 0x140777c6e: mov rbx, r9
    rbx = v19746;

    // 0x140777c99: mov rbx, rdi
    rbx = v19616;

    // 0x140777c9c: xor rbx, r9
    rbx = v19802;

    // 0x140777ca3: mov rcx, rbx
    rcx = v19813;

    // 0x140777caa: mov r13, rbx
    r13 = v19813;

    // 0x140777cdd: mov r9, rdi
    r9 = v19616;

    // 0x140777ce0: xor r9, rsi
    r9 = v19885;

    // 0x140777ce7: mov rcx, r9
    rcx = v19896;

    // 0x140777cee: mov r13, r9
    r13 = v19896;

    // 0x140777d02: mov rax, qword ptr [rbp - 0x70]
    rax = v18233;

    // 0x140777d06: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18376;

    // 0x140777d35: mov rdx, qword ptr [rbp - 0x88]
    rdx = v16200;

    // 0x140777d3c: xor rdx, rax
    rdx = t269;

    // 0x140777d3f: imul rdx, rax
    rdx = t270;

    // 0x140777d43: mov rcx, rdx
    rcx = v19990;

    // 0x140777d46: shr rcx, 0x3c
    rcx = t271;

    // 0x140777d4a: mov rdi, rdx
    rdi = v19990;

    // 0x140777d4d: shr rdi, 0x20
    rdi = t272;

    // 0x140777d51: shr rdi, cl
    rdi = t273;

    // 0x140777d5a: xor rdi, rdx
    rdi = t274;

    // 0x140777d5d: imul rdi, rax
    rdi = t275;

    // 0x140777d61: xor rdi, qword ptr [rbp - 0x90]
    rdi = t276;

    // 0x140777d73: mov rax, rdi
    rax = v20048;

    // 0x140777d76: sub rax, r8
    rax = v20070;

    // 0x140777d83: add rdi, rax
    rdi = t277;

    // 0x140777d86: imul rdi, qword ptr [rbp - 0x30]
    rdi = t278;

    // 0x140777d8b: add rdi, r8
    rdi = v20090;

    // 0x140777d98: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15785;

    // 0x140777d9c: mov r8, rdx
    r8 = v20104;

    // 0x140777d9f: xor r8, rsi
    r8 = t279;

    // 0x140777da2: imul r8, rsi
    r8 = t280;

    // 0x140777da6: mov rcx, r8
    rcx = v20115;

    // 0x140777da9: shr rcx, 0x3c
    rcx = t281;

    // 0x140777dad: mov rax, r8
    rax = v20115;

    // 0x140777db0: shr rax, 0x20
    rax = t282;

    // 0x140777db4: shr rax, cl
    rax = t283;

    // 0x140777db7: xor rax, r8
    rax = t284;

    // 0x140777dc4: mov rbx, rdx
    rbx = v20104;

    // 0x140777dc7: xor rbx, r9
    rbx = t285;

    // 0x140777dca: imul rbx, r9
    rbx = t286;

    // 0x140777dce: mov rcx, rbx
    rcx = v20162;

    // 0x140777dd1: shr rcx, 0x3c
    rcx = t287;

    // 0x140777dd5: mov r8, rbx
    r8 = v20162;

    // 0x140777dd8: shr r8, 0x20
    r8 = t288;

    // 0x140777ddc: shr r8, cl
    r8 = t289;

    // 0x140777ddf: imul rax, rsi
    rax = t290;

    // 0x140777de3: xor r8, rbx
    r8 = t291;

    // 0x140777de6: imul r8, r9
    r8 = t292;

    // 0x140777dea: xor r8, rax
    r8 = t293;

    // 0x140777df7: mov r9, rdx
    r9 = v20104;

    // 0x140777dfa: xor r9, rsi
    r9 = t294;

    // 0x140777dfd: imul r9, rsi
    r9 = t295;

    // 0x140777e01: mov rcx, r9
    rcx = v20224;

    // 0x140777e04: shr rcx, 0x3c
    rcx = t296;

    // 0x140777e08: mov rbx, r9
    rbx = v20224;

    // 0x140777e0b: shr rbx, 0x20
    rbx = t297;

    // 0x140777e0f: shr rbx, cl
    rbx = t298;

    // 0x140777e1c: xor rcx, r8
    rcx = t299;

    // 0x140777e1f: xor rbx, r9
    rbx = t300;

    // 0x140777e22: imul rbx, rsi
    rbx = t301;

    // 0x140777e26: xor rbx, rax
    rbx = t302;

    // 0x140777e33: xor rsi, rbx
    rsi = t303;

    // 0x140777e36: or rsi, rcx
    rsi = t304;

    // 0x140777e43: mov r9, rdx
    r9 = v20104;

    // 0x140777e46: mov r13, rdx
    r13 = v20104;

    // 0x140777e49: xor r9, r8
    r9 = t305;

    // 0x140777e4c: imul r9, r8
    r9 = t306;

    // 0x140777e50: mov rcx, r9
    rcx = v20309;

    // 0x140777e53: shr rcx, 0x3c
    rcx = t307;

    // 0x140777e57: mov rbx, r9
    rbx = v20309;

    // 0x140777e5a: shr rbx, 0x20
    rbx = t308;

    // 0x140777e5e: shr rbx, cl
    rbx = t309;

    // 0x140777e61: xor rbx, r9
    rbx = t310;

    // 0x140777e64: imul rbx, r8
    rbx = t311;

    // 0x140777e68: xor rbx, rax
    rbx = t312;

    // 0x140777e75: xor rcx, rbx
    rcx = t313;

    // 0x140777e84: mov rdx, r11
    rdx = v19313;

    // 0x140777e98: sub r12, rdi
    r12 = t314;

    // 0x140777e9b: imul r12, r8
    r12 = v20402;

    // 0x140777ea2: or rcx, rsi
    rcx = t315;

    // 0x140777ea5: sete r8b
    r8 = t316;

    // 0x140777ea9: mov r11, r8
    r11 = v20428;

    // 0x140777eb6: mov r9, r13
    r9 = v20300;

    // 0x140777eb9: xor r9, rsi
    r9 = t317;

    // 0x140777ebc: imul r9, rsi
    r9 = t318;

    // 0x140777ec0: mov rcx, r9
    rcx = v20443;

    // 0x140777ec3: shr rcx, 0x3c
    rcx = t319;

    // 0x140777ec7: mov r8, r9
    r8 = v20443;

    // 0x140777eca: shr r8, 0x20
    r8 = t320;

    // 0x140777ece: shr r8, cl
    r8 = t321;

    // 0x140777edb: mov r10, qword ptr [rbp - 0xe0]
    r10 = v18834;

    // 0x140777ee2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v18457;

    // 0x140777eea: and r11d, edx
    r11 = t322;

    // 0x140777eed: mov r10, r11
    r10 = v20490;

    // 0x140777ef4: xor r8, r9
    r8 = t323;

    // 0x140777ef7: imul r8, rsi
    r8 = t324;

    // 0x140777efb: xor r8, rax
    r8 = t325;

    // 0x140777efe: sub r8, rdi
    r8 = t326;

    // 0x140777f01: sub r8, r12
    r8 = t327;

    // 0x140777f0e: mov r11, qword ptr [rbp - 0x50]
    r11 = v15811;

    // 0x140777f12: mov rbx, r11
    rbx = v20546;

    // 0x140777f15: xor rbx, r9
    rbx = t328;

    // 0x140777f18: imul rbx, r9
    rbx = t329;

    // 0x140777f1c: mov rcx, rbx
    rcx = v20557;

    // 0x140777f1f: shr rcx, 0x3c
    rcx = t330;

    // 0x140777f23: mov rdx, rbx
    rdx = v20557;

    // 0x140777f26: shr rdx, 0x20
    rdx = t331;

    // 0x140777f2a: shr rdx, cl
    rdx = t332;

    // 0x140777f37: add rsi, r8
    rsi = t333;

    // 0x140777f3a: imul rsi, r10
    rsi = t334;

    // 0x140777f3e: lea rax, [r12 + rsi]
    rax = t335;

    // 0x140777f53: sub r10, rax
    r10 = t336;

    // 0x140777f56: sub r10, rdi
    r10 = t337;

    // 0x140777f59: xor rdx, rbx
    rdx = t338;

    // 0x140777f5c: imul rdx, r9
    rdx = t339;

    // 0x140777f6a: mov rbx, r11
    rbx = v20546;

    // 0x140777f6d: xor rbx, r8
    rbx = t340;

    // 0x140777f70: imul rbx, r8
    rbx = t341;

    // 0x140777f74: mov rcx, rbx
    rcx = v20653;

    // 0x140777f77: shr rcx, 0x3c
    rcx = t342;

    // 0x140777f7b: mov r9, rbx
    r9 = v20653;

    // 0x140777f7e: shr r9, 0x20
    r9 = t343;

    // 0x140777f82: shr r9, cl
    r9 = t344;

    // 0x140777f85: xor r9, rbx
    r9 = t345;

    // 0x140777f88: imul r9, r8
    r9 = t346;

    // 0x140777f8c: xor r9, rdx
    r9 = t347;

    // 0x140777f99: mov r15, r11
    r15 = v20546;

    // 0x140777f9c: xor r15, rbx
    r15 = t348;

    // 0x140777f9f: imul r15, rbx
    r15 = t349;

    // 0x140777fa3: mov rcx, r15
    rcx = v20711;

    // 0x140777fa6: shr rcx, 0x3c
    rcx = t350;

    // 0x140777faa: mov r8, r15
    r8 = v20711;

    // 0x140777fad: shr r8, 0x20
    r8 = t351;

    // 0x140777fb1: shr r8, cl
    r8 = t352;

    // 0x140777fbe: xor rax, r9
    rax = t353;

    // 0x140777fc1: mov r13, rax
    r13 = v20742;

    // 0x140777fc8: xor r8, r15
    r8 = t354;

    // 0x140777fcb: imul r8, rbx
    r8 = t355;

    // 0x140777fcf: xor r8, rdx
    r8 = t356;

    // 0x140777fdc: mov rax, r11
    rax = v20546;

    // 0x140777fdf: xor rax, r9
    rax = t357;

    // 0x140777fe2: imul rax, r9
    rax = t358;

    // 0x140777fe6: mov rcx, rax
    rcx = v20791;

    // 0x140777fe9: shr rcx, 0x3c
    rcx = t359;

    // 0x140777fed: mov r15, rax
    r15 = v20791;

    // 0x140777ff0: shr r15, 0x20
    r15 = t360;

    // 0x140777ff4: shr r15, cl
    r15 = t361;

    // 0x140778001: xor rcx, r8
    rcx = t362;

    // 0x140778008: xor r15, rax
    r15 = t363;

    // 0x14077800b: imul r15, r9
    r15 = t364;

    // 0x14077800f: xor r15, rdx
    r15 = t365;

    // 0x14077801c: xor r9, r15
    r9 = t366;

    // 0x140778026: mov r8, qword ptr [rbp - 0x28]
    r8 = v15966;

    // 0x14077803f: mov rax, rcx
    rax = v20822;

    // 0x140778042: or rax, r13
    rax = t367;

    // 0x140778047: or rax, r9
    rax = t368;

    // 0x14077804a: sete bl
    rbx = t369;

    // 0x140778057: xor r11, rax
    r11 = t370;

    // 0x14077805a: imul r11, rax
    r11 = t371;

    // 0x14077805e: mov rcx, r11
    rcx = v20940;

    // 0x140778061: shr rcx, 0x3c
    rcx = t372;

    // 0x140778065: mov r9, r11
    r9 = v20940;

    // 0x140778068: mov r15, r11
    r15 = v20940;

    // 0x14077806b: shr r9, 0x20
    r9 = t373;

    // 0x14077806f: shr r9, cl
    r9 = t374;

    // 0x14077807c: mov r11, qword ptr [rbp - 0x80]
    r11 = v18800;

    // 0x140778080: mov r13, qword ptr [rbp - 0x130]
    r13 = v19102;

    // 0x140778092: mov r11, qword ptr [rbp - 0x128]
    r11 = v19409;

    // 0x140778099: mov rcx, qword ptr [r11 + rcx]
    rcx = v20975;

    // 0x1407780a1: xor r9, r15
    r9 = t375;

    // 0x1407780a4: imul r9, rax
    r9 = t376;

    // 0x1407780a8: xor r9, rdx
    r9 = t377;

    // 0x1407780ab: sub r9, rdi
    r9 = t378;

    // 0x1407780ae: sub r9, r12
    r9 = t379;

    // 0x1407780b1: sub r9, rsi
    r9 = t380;

    // 0x1407780b4: sub r9, r10
    r9 = v21039;

    // 0x1407780c1: add rax, r9
    rax = t381;

    // 0x1407780c7: mov r11, qword ptr [rbp - 0x48]
    r11 = v16960;

    // 0x1407780d8: mov r9, qword ptr [rbp - 0xa0]
    r9 = v16643;

    // 0x1407780df: xor r9, rdx
    r9 = v21081;

    // 0x1407780e6: mov rcx, r9
    rcx = v21092;

    // 0x1407780ed: mov r15, r9
    r15 = v21092;

    // 0x14077810c: mov rcx, r15
    rcx = v21132;

    // 0x14077810f: sub rcx, rdi
    rcx = t382;

    // 0x140778112: sub rcx, r12
    rcx = t383;

    // 0x140778115: sub rcx, rsi
    rcx = t384;

    // 0x14077811c: mov r8, rbx
    r8 = v21065;

    // 0x140778123: sub rcx, r10
    rcx = v21168;

    // 0x140778126: sub rcx, rax
    rcx = v21193;

    // 0x140778133: add rdx, rcx
    rdx = t385;

    // 0x140778136: add rdi, qword ptr [rbp - 0x100]
    rdi = t386;

    // 0x14077813d: add rdi, qword ptr [rbp - 0x110]
    rdi = t387;

    // 0x140778144: add rdi, r10
    rdi = v21227;

    // 0x140778147: add rdi, rax
    rdi = v21235;

    // 0x140778154: add rax, rdi
    rax = t388;

    // 0x140778157: mov rdi, r11
    rdi = v21074;

    // 0x14077815e: add rax, rdx
    rax = v21253;

    // 0x140778170: or r11, qword ptr [rbp - 0xa8]
    r11 = v15496;

    // 0x140778177: mov rcx, qword ptr [rbp - 8]
    rcx = v17056;

    // 0x14077817b: mov r13, rcx
    r13 = v21304;

    // 0x140778181: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v15772;

    // 0x140778188: sub rsi, rcx
    rsi = v21316;

    // 0x14077818b: mov r10, rcx
    r10 = v21304;

    // 0x14077818e: mov rdx, r11
    rdx = v21297;

    // 0x140778191: mov r9, qword ptr [rbp - 0x10]
    r9 = v20490;

    // 0x140778195: or rdx, r9
    rdx = v21330;

    // 0x140778198: mov rcx, rsi
    rcx = v21318;

    // 0x14077819b: imul rcx, rdx
    rcx = t389;

    // 0x14077819f: mov rbx, rdx
    rbx = v21332;

    // 0x1407781a9: mov rdx, r13
    rdx = v21308;

    // 0x1407781ac: sub rdx, rcx
    rdx = t390;

    // 0x1407781af: sub rsi, rcx
    rsi = t391;

    // 0x1407781b2: add rcx, r10
    rcx = v21341;

    // 0x1407781b5: or r8, r14
    r8 = v20889;

    // 0x1407781b8: mov r12, qword ptr [rbp - 0x80]
    r12 = v20992;

    // 0x1407781bc: add rdx, r12
    rdx = t392;

    // 0x1407781c3: mov r10, r8
    r10 = v21384;

    // 0x1407781c6: add rcx, rdx
    rcx = v21376;

    // 0x1407781c9: sub rsi, rdx
    rsi = v21368;

    // 0x1407781d0: mov r14, rdi
    r14 = v21261;

    // 0x1407781d3: add rsi, rcx
    rsi = v21407;

    // 0x1407781dd: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v15532;

    // 0x1407781e4: add rcx, 0x14
    rcx = t393;

    // 0x1407781f2: and rcx, rdx
    rcx = t394;

    // 0x1407781f9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v15712;

    // 0x140778200: adc edx, 0
    rdx = t395;

    // 0x140778203: shl rdx, 0x29
    rdx = t396;

    // 0x140778207: or rdx, rcx
    rdx = t397;

    // 0x140778211: mov r8, qword ptr [rbp - 0x120]
    r8 = v19027;

    // 0x140778223: mov rsi, qword ptr [rbp - 0x60]
    rsi = v15785;

    // 0x140778227: sub rsi, rdx
    rsi = t398;

    // 0x14077822a: mov rcx, rbx
    rcx = v21345;

    // 0x14077822d: imul rcx, rsi
    rcx = t399;

    // 0x140778231: sub rsi, rcx
    rsi = t400;

    // 0x140778234: add rdx, rcx
    rdx = t401;

    // 0x140778237: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15468;

    // 0x140778246: mov rcx, r8
    rcx = v21579;

    // 0x140778249: sub rcx, rdx
    rcx = t402;

    // 0x140778250: add rdx, rcx
    rdx = v21552;

    // 0x140778253: mov r8, rcx
    r8 = v21596;

    // 0x140778256: mov rcx, rsi
    rcx = v21544;

    // 0x140778259: sub rcx, r8
    rcx = v21610;

    // 0x14077825c: mov r8, r14
    r8 = v21427;

    // 0x140778263: add rcx, rdx
    rcx = v21600;

    // 0x14077826a: mov r14, r9
    r14 = v21330;

    // 0x14077826d: or r14, qword ptr [rbp - 0x20]
    r14 = t403;

    // 0x140778271: mov rcx, r14
    rcx = v21647;

    // 0x140778274: mov rsi, qword ptr [rbp - 0x158]
    rsi = v15798;

    // 0x14077827b: imul rcx, rsi
    rcx = t404;

    // 0x140778289: imul rdx, rcx
    rdx = t405;

    // 0x140778297: imul r15, rcx
    r15 = t406;

    // 0x14077829b: add rdx, rsi
    rdx = t407;

    // 0x14077829e: mov rcx, r15
    rcx = v21670;

    // 0x1407782a1: sub rcx, rsi
    rcx = t408;

    // 0x1407782a4: add rcx, r12
    rcx = t409;

    // 0x1407782b2: add rdx, rcx
    rdx = v21674;

    // 0x1407782b5: sub r15, rcx
    r15 = v21670;

    // 0x1407782c0: add r15, rdx
    r15 = v21715;

    // 0x1407782d1: mov rsi, qword ptr [rbp - 0x168]
    rsi = v15837;

    // 0x1407782d8: mov rdx, rsi
    rdx = v21771;

    // 0x1407782db: and rdx, 0xffffffffffff0000
    rdx = t410;

    // 0x1407782e5: or rcx, rdx
    rcx = t411;

    // 0x1407782e8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v20860;

    // 0x1407782ef: or rdx, qword ptr [rbp - 0x68]
    rdx = t412;

    // 0x1407782f3: sub rsi, rcx
    rsi = t413;

    // 0x140778300: or rdx, qword ptr [rbp - 0x78]
    rdx = t414;

    // 0x140778304: setne dl
    rdx = t415;

    // 0x140778307: or dl, dil
    rdx = t416;

    // 0x14077830a: and dl, al
    rdx = t417;

    // 0x14077830c: movzx eax, dl
    rax = t418;

    // 0x14077830f: or eax, r8d
    rax = t418;

    // 0x140778312: imul rax, rsi
    rax = t419;

    // 0x140778316: add rax, rcx
    rax = t420;

    // 0x14077832a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v15850;

    // 0x140778335: sub rdi, qword ptr [rbp - 8]
    rdi = v21876;

    // 0x140778339: mov rax, qword ptr [rbp - 0x30]
    rax = v16528;

    // 0x14077833d: or rax, qword ptr [rbp - 0x40]
    rax = v21890;

    // 0x14077834c: sub r13, rdi
    r13 = v21308;

    // 0x14077834f: add r8, r13
    r8 = v21914;

    // 0x140778356: sub r13, r8
    r13 = v21914;

    // 0x140778359: mov rax, qword ptr [rbp - 0x18]
    rax = v19072;

    // 0x14077835d: add rax, r13
    rax = v21942;

    // 0x14077836d: mov r9, qword ptr [rbp - 0x150]
    r9 = v16621;

    // 0x1407783aa: mov rsi, qword ptr [rbp - 0x148]
    rsi = v19357;

    // 0x1407783b1: mov r12, qword ptr [rbp - 0x138]
    r12 = v19595;

    // 0x1407783db: sete sil
    rsi = t421;

    // 0x140778409: add rax, r13
    rax = v22180;

    // 0x14077840c: mov rdx, qword ptr [rbp - 8]
    rdx = v17056;

    // 0x140778410: add rdi, rdx
    rdi = v22192;

    // 0x140778413: add rdi, r8
    rdi = v21930;

    // 0x140778416: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21952;

    // 0x14077841a: sub rax, rcx
    rax = v22184;

    // 0x14077841d: add rdi, rcx
    rdi = v22210;

    // 0x140778420: mov r12, qword ptr [rbp - 0x48]
    r12 = v21620;

    // 0x140778428: add rdi, rax
    rdi = v22230;

    // 0x140778438: add rax, rax
    rax = v22244;

    // 0x140778445: add rcx, rdx
    rcx = v22259;

    // 0x140778448: mov rdx, rcx
    rdx = v22261;

    // 0x14077844b: sub rcx, rax
    rcx = v22261;

    // 0x14077845b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v17217;

    // 0x14077846c: mov rax, qword ptr [rbp - 0xf0]
    rax = v17208;

    // 0x1407784a6: add rdx, qword ptr [rbp - 0x180]
    rdx = t422;

    // 0x1407784ad: mov rax, qword ptr [rbp - 0x20]
    rax = v20382;

    // 0x1407784b1: mov r10, qword ptr [rbp - 0x88]
    r10 = v20889;

    // 0x1407784b8: or rax, r10
    rax = v22380;

    // 0x1407784bb: mov r8, qword ptr [rbp - 0x50]
    r8 = v21065;

    // 0x1407784bf: or r8, qword ptr [rbp - 0x10]
    r8 = v20490;

    // 0x1407784c3: or rax, r8
    rax = t423;

    // 0x1407784c6: or rax, r12
    rax = v22400;

    // 0x1407784c9: mov rsi, rax
    rsi = v22407;

    // 0x1407784cc: mov r14, qword ptr [rbp - 0x40]
    r14 = v20019;

    // 0x1407784d0: or rsi, r14
    rsi = v22414;

    // 0x1407784d3: or rsi, qword ptr [rbp - 0x30]
    rsi = t424;

    // 0x1407784d7: imul rsi, rdx
    rsi = t425;

    // 0x1407784db: add rsi, rcx
    rsi = t426;

    // 0x1407784de: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15532;

    // 0x1407784e5: mov r13, qword ptr [rbp - 0xe8]
    r13 = v15970;

    // 0x1407784ec: sub rdx, r13
    rdx = v22444;

    // 0x1407784f1: mov r9, qword ptr [rbp - 0x170]
    r9 = v16505;

    // 0x1407784f8: or r9, qword ptr [rbp - 0x178]
    r9 = t427;

    // 0x1407784ff: mov r9, qword ptr [rbp - 0x160]
    r9 = v14937;

    // 0x140778506: mov rbx, qword ptr [rbp - 0x28]
    rbx = v21267;

    // 0x14077850d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v21429;

    // 0x140778518: mov rbx, qword ptr [rbp - 0x60]
    rbx = v21626;

    // 0x140778524: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v21855;

    // 0x140778540: mov rbx, r9
    rbx = v22472;

    // 0x140778543: setne cl
    rcx = t428;

    // 0x140778549: mov r9, r14
    r9 = v22416;

    // 0x14077854c: or rcx, rax
    rcx = v22407;

    // 0x14077854f: imul rcx, rdx
    rcx = t429;

    // 0x140778553: add rcx, r13
    rcx = v22579;

    // 0x14077855d: or r11, r10
    r11 = v22382;

    // 0x140778560: mov r14, r10
    r14 = v22382;

    // 0x140778563: or r11, r8
    r11 = v22393;

    // 0x140778566: mov rax, qword ptr [rbp - 0x190]
    rax = v15876;

    // 0x14077856d: mov rcx, qword ptr [rbp - 0x188]
    rcx = v16006;

    // 0x140778574: sub rax, rcx
    rax = v22618;

    // 0x140778577: or r11, r12
    r11 = v22611;

    // 0x14077857a: imul r11, rax
    r11 = t430;

    // 0x14077857e: add r11, rcx
    r11 = v22637;

    // 0x140778588: mov rcx, qword ptr [rbp - 0x198]
    rcx = v15889;

    // 0x14077858f: mov rax, qword ptr [rbp - 0xd0]
    rax = v21493;

    // 0x140778596: sub rcx, rax
    rcx = t431;

    // 0x140778599: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v21332;

    // 0x1407785a0: imul rdi, rcx
    rdi = t432;

    // 0x1407785a4: mov rdx, qword ptr [rbp - 8]
    rdx = v17056;

    // 0x1407785a8: sub rdx, rax
    rdx = t433;

    // 0x1407785ab: add rax, rdi
    rax = t434;

    // 0x1407785ae: sub rdx, rdi
    rdx = t435;

    // 0x1407785b1: sub rcx, rdi
    rcx = t436;

    // 0x1407785b4: mov r15, qword ptr [rbp - 0x98]
    r15 = v21405;

    // 0x1407785bf: add rax, rdx
    rax = v22688;

    // 0x1407785c2: sub rcx, rdx
    rcx = v22704;

    // 0x1407785c9: add rcx, rax
    rcx = v22718;

    // 0x1407785dd: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v18834;

    // 0x1407785f6: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v15902;

    // 0x1407785fd: lea rdx, [rsi + rcx]
    rdx = t437;

    // 0x140778601: mov r10, qword ptr [rbp - 0xb8]
    r10 = v21892;

    // 0x140778608: imul r10, rdx
    r10 = t438;

    // 0x14077860c: and rcx, 0xffffffffffffff00
    rcx = t439;

    // 0x140778613: sub rsi, r10
    rsi = t440;

    // 0x140778616: add rsi, rcx
    rsi = t441;

    // 0x140778619: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15468;

    // 0x140778628: add rcx, rsi
    rcx = t442;

    // 0x14077862b: mov r8, qword ptr [rbp - 0x20]
    r8 = v20382;

    // 0x14077862f: imul rcx, r8
    rcx = v22825;

    // 0x140778633: add r10, rcx
    r10 = t443;

    // 0x140778636: add rax, r10
    rax = t444;

    // 0x140778639: sub rdx, r10
    rdx = t445;

    // 0x140778648: add rdi, rsi
    rdi = t446;

    // 0x14077864b: sub rdi, rcx
    rdi = t447;

    // 0x14077864e: mov rcx, rdx
    rcx = v22855;

    // 0x140778651: mov r10, qword ptr [rbp - 0x10]
    r10 = v20490;

    // 0x140778655: imul rcx, r10
    rcx = t448;

    // 0x140778659: sub rdi, rcx
    rdi = t449;

    // 0x140778660: add rax, rcx
    rax = t450;

    // 0x140778663: sub rdx, rcx
    rdx = t451;

    // 0x140778666: add rax, rdi
    rax = v22916;

    // 0x140778669: sub rdx, rdi
    rdx = v22924;

    // 0x140778670: add rdx, rax
    rdx = v22932;

    // 0x140778684: add rax, qword ptr [rbp - 0x90]
    rax = t452;

    // 0x14077868b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16528;

    // 0x14077868f: imul rax, rsi
    rax = t453;

    // 0x140778693: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v21132;

    // 0x14077869a: sub rdx, rax
    rdx = t454;

    // 0x1407786a7: add rcx, rdx
    rcx = t455;

    // 0x1407786aa: add rax, qword ptr [rbp - 0x100]
    rax = t456;

    // 0x1407786bb: add rdx, rax
    rdx = t457;

    // 0x1407786c2: add rdx, rcx
    rdx = v23017;

    // 0x1407786f2: add rcx, rdx
    rcx = v23060;

    // 0x1407786f5: imul rcx, rsi
    rcx = t458;

    // 0x1407786f9: sub rdx, rcx
    rdx = t459;

    // 0x140778706: add rsi, rdx
    rsi = t460;

    // 0x140778709: imul rsi, r8
    rsi = v23084;

    // 0x14077870d: sub rdx, rsi
    rdx = t461;

    // 0x14077871a: add rdi, rdx
    rdi = t462;

    // 0x14077871d: imul rdi, r10
    rdi = t463;

    // 0x140778721: sub rdx, rdi
    rdx = t464;

    // 0x14077872e: add r8, rdx
    r8 = t465;

    // 0x140778735: sub rdx, r8
    rdx = v23118;

    // 0x140778742: add r9, rdx
    r9 = t466;

    // 0x14077874a: sub rdx, r9
    rdx = v23140;

    // 0x140778757: add r10, rdx
    r10 = t467;

    // 0x14077875e: add rax, qword ptr [rbp - 0x108]
    rax = v15824;

    // 0x140778765: add rax, rcx
    rax = t468;

    // 0x140778768: add rax, rsi
    rax = t469;

    // 0x14077876b: add rax, rdi
    rax = t470;

    // 0x14077876e: add rax, r8
    rax = v23208;

    // 0x140778771: add rax, r9
    rax = v23216;

    // 0x140778774: add rax, r10
    rax = v23224;

    // 0x140778781: add rcx, rax
    rcx = t471;

    // 0x140778784: add rcx, qword ptr [rbp - 0x28]
    rcx = t472;

    // 0x140778788: mov r12, rbx
    r12 = v22559;

    // 0x140778792: pop rbp
    rbp = v15439;

    // 0x1403a64e4: mov rsp, r12
    rsp = v23258;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v22487;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v22500;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v21746;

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
    r9 = v22524;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v22234;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v22436;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v22583;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v22641;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v22738;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v22952;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v23318;

    // 0x14038d0c9: pop rax
    rax = v23586;

    // 0x14038d18b: pop rbx
    rbx = v23336;

    // 0x14038d18c: pop rax
    rax = v23633;

    // 0x14038d18d: ret
    rsp = 0x7fff001fee30;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t508;
    *(uint8_t*)0x7fff001fef2e = t509;
    *(uint8_t*)0x7fff001fef2d = t510;
    *(uint8_t*)0x7fff001fef2c = t511;
    *(uint8_t*)0x7fff001fef2b = t512;
    *(uint8_t*)0x7fff001fef2a = t513;
    *(uint8_t*)0x7fff001fef29 = t514;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t515;
    *(uint8_t*)0x7fff001fef3e = t516;
    *(uint8_t*)0x7fff001fef3d = t517;
    *(uint8_t*)0x7fff001fef3c = t518;
    *(uint8_t*)0x7fff001fef3b = t519;
    *(uint8_t*)0x7fff001fef3a = t520;
    *(uint8_t*)0x7fff001fef39 = t521;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t522;
    *(uint8_t*)0x7fff001fef46 = t523;
    *(uint8_t*)0x7fff001fef45 = t524;
    *(uint8_t*)0x7fff001fef44 = t525;
    *(uint8_t*)0x7fff001fef43 = t526;
    *(uint8_t*)0x7fff001fef42 = t527;
    *(uint8_t*)0x7fff001fef41 = t528;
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
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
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
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t543;
    *(uint8_t*)0x7fff001fef9e = t544;
    *(uint8_t*)0x7fff001fef9d = t545;
    *(uint8_t*)0x7fff001fef9c = t546;
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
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
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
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

    // 0x140451cf1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414ab5b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414ab5ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428bfa11: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428bfa31: mov r13d, eax
    *(bytes<0>*)<sym> = t557;

    // 0x1428bfa34: and r13d, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1428bfa37: lea ecx, [rax + 0x1f]
    *(bytes<0>*)<sym> = t559;

    // 0x1428bfa3a: and ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1428bfa46: mov eax, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1428bfa48: and eax, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1428bfa53: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t563;
    *(uint8_t*)0x7fff001fee22 = t564;
    *(uint8_t*)0x7fff001fee21 = t565;
    *(uint32_t*)0x7fff001fee20 = v2834;

    // 0x1428bfa58: cmp ecx, 0x1f
    *(bytes<0>*)<sym> = t566;

    // 0x1428bfa5e: lea edx, [rax + rbx]
    *(bytes<0>*)<sym> = t567;

    // 0x1428bfa6e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t568;
    *(uint8_t*)0x7fff001fee1e = t569;
    *(uint8_t*)0x7fff001fee1d = t570;
    *(uint8_t*)0x7fff001fee1c = t571;
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x1428bfa76: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t575;

    // 0x1428bfa87: movzx eax, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x1428bfaaa: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x1428bfaae: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc3ddbfae06dd997;

    // 0x1428bfab4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2990;

    // 0x1428bfac2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc3ddbfae06dd998;

    // 0x1428bface: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3015;

    // 0x1428bfadd: lea eax, [r8 + 0x1e]
    *(bytes<0>*)<sym> = t578;

    // 0x1428bfae1: and eax, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x1428bfae4: cmp eax, r13d
    *(bytes<0>*)<sym> = t580;

    // 0x1428bfae7: mov dword ptr [rbp - 0x20], r13d
    *(uint8_t*)0x7fff001fee13 = t581;
    *(uint8_t*)0x7fff001fee12 = t582;
    *(uint8_t*)0x7fff001fee11 = t583;
    *(uint32_t*)0x7fff001fee10 = v2801;

    // 0x1428bfaeb: mov esi, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1428bfaed: adc esi, 0
    *(bytes<0>*)<sym> = t584;

    // 0x1428bfaf9: and edi, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x1428bfafc: cmp edi, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x1428bfaff: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1428bfb0a: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3123;

    // 0x1428bfb16: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t587;
    *(uint8_t*)0x7fff001fedf6 = t588;
    *(uint8_t*)0x7fff001fedf5 = t589;
    *(uint8_t*)0x7fff001fedf4 = t590;
    *(uint8_t*)0x7fff001fedf3 = t591;
    *(uint8_t*)0x7fff001fedf2 = t592;
    *(uint8_t*)0x7fff001fedf1 = t593;
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x1428bfb1f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t594;
    *(uint8_t*)0x7fff001fed86 = t595;
    *(uint8_t*)0x7fff001fed85 = t596;
    *(uint8_t*)0x7fff001fed84 = t597;
    *(uint8_t*)0x7fff001fed83 = t598;
    *(uint8_t*)0x7fff001fed82 = t599;
    *(uint8_t*)0x7fff001fed81 = t600;
    *(uint64_t*)0x7fff001fed80 = v3149;

    // 0x1428bfb2b: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3162;

    // 0x1428bfb3a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3175;

    // 0x1428bfb46: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3188;

    // 0x1428bfb55: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3201;

    // 0x1428bfb61: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t601;
    *(uint8_t*)0x7fff001fed2e = t602;
    *(uint8_t*)0x7fff001fed2d = t603;
    *(uint8_t*)0x7fff001fed2c = t604;
    *(uint8_t*)0x7fff001fed2b = t605;
    *(uint8_t*)0x7fff001fed2a = t606;
    *(uint8_t*)0x7fff001fed29 = t607;
    *(uint64_t*)0x7fff001fed28 = v3214;

    // 0x1428bfb70: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t608;
    *(uint8_t*)0x7fff001fed3e = t609;
    *(uint8_t*)0x7fff001fed3d = t610;
    *(uint8_t*)0x7fff001fed3c = t611;
    *(uint8_t*)0x7fff001fed3b = t612;
    *(uint8_t*)0x7fff001fed3a = t613;
    *(uint8_t*)0x7fff001fed39 = t614;
    *(uint64_t*)0x7fff001fed38 = v3227;

    // 0x1428bfb7f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t615;
    *(uint8_t*)0x7fff001fed36 = t616;
    *(uint8_t*)0x7fff001fed35 = t617;
    *(uint8_t*)0x7fff001fed34 = t618;
    *(uint8_t*)0x7fff001fed33 = t619;
    *(uint8_t*)0x7fff001fed32 = t620;
    *(uint8_t*)0x7fff001fed31 = t621;
    *(uint64_t*)0x7fff001fed30 = v3240;

    // 0x1428bfb8b: mov ecx, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x1428bfb8e: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t623;
    *(uint8_t*)0x7fff001fee0e = t624;
    *(uint8_t*)0x7fff001fee0d = t625;
    *(uint8_t*)0x7fff001fee0c = t626;
    *(uint8_t*)0x7fff001fee0b = t627;
    *(uint8_t*)0x7fff001fee0a = t628;
    *(uint8_t*)0x7fff001fee09 = t629;
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x1428bfb95: movzx esi, cl
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x1428bfc94: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd0d21c948c7a5ab;

    // 0x1428bfcbd: add eax, 0x22
    *(bytes<0>*)<sym> = t632;

    // 0x1428bfcc0: and eax, r10d
    *(bytes<0>*)<sym> = t633;

    // 0x1428bfcc3: cmp eax, r13d
    *(bytes<0>*)<sym> = t634;

    // 0x1428bfcc6: mov edx, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1428bfcc8: adc edx, 0
    *(bytes<0>*)<sym> = t635;

    // 0x1428bfcd4: and esi, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x1428bfcd7: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t637;

    // 0x1428bfcda: mov edx, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x1428bfce0: movzx edx, dl
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x1428bfd9a: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3870;

    // 0x1428bfdb8: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v3883;

    // 0x1428bfdda: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4010;

    // 0x1428bfe0b: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4074;

    // 0x1428bfe37: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4139;

    // 0x1428bfebc: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4283;

    // 0x1428bfed0: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v4214;

    // 0x1428bff1e: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4270;

    // 0x1428bff37: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4434;

    // 0x1428bff74: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4505;

    // 0x1428bff95: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4539;

    // 0x1428bffba: lea esi, [r9 + 0x1120]
    *(bytes<0>*)<sym> = t640;

    // 0x1428bffc6: and esi, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x1428bffc8: cmp esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t642;

    // 0x1428bffcb: adc ebx, 0
    *(bytes<0>*)<sym> = t643;

    // 0x1428bffce: and ecx, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x1428bffd7: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t645;

    // 0x1428bfffc: movzx eax, dl
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1428c007e: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v4763;

    // 0x1428c00f8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c0105: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5013;

    // 0x1428c01f2: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5199;

    // 0x1428c021e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t648;
    *(uint8_t*)0x7fff001feda6 = t649;
    *(uint8_t*)0x7fff001feda5 = t650;
    *(uint8_t*)0x7fff001feda4 = t651;
    *(uint8_t*)0x7fff001feda3 = t652;
    *(uint8_t*)0x7fff001feda2 = t653;
    *(uint8_t*)0x7fff001feda1 = t654;
    *(uint64_t*)0x7fff001feda0 = v5334;

    // 0x1428c0263: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c0270: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5435;

    // 0x1428c02e0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5554;

    // 0x1428c0300: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5601;

    // 0x1428c0306: cmp qword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = v4010;

    // 0x1428c031a: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5635;

    // 0x1428c0325: add qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3123;

    // 0x1428c0439: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5952;

    // 0x1428c0444: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5698;

    // 0x1428c0487: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c0546: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6283;

    // 0x1428c0557: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6303;

    // 0x1428c05a8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5edee37255201f3;

    // 0x1428c05d7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6467;

    // 0x1428c05eb: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v6511;

    // 0x1428c06cc: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6763;

    // 0x1428c071f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9b36f7eeda29bdb2;

    // 0x1428c0730: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x112f = 0x0;
    *(uint8_t*)0x112e = 0x0;
    *(uint8_t*)0x112d = 0x0;
    *(uint8_t*)0x112c = 0x0;
    *(uint8_t*)0x112b = 0x0;
    *(uint8_t*)0x112a = 0x0;
    *(uint8_t*)0x1129 = 0x0;
    *(uint64_t*)0x1128 = v6576;

    // 0x1428c0777: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v6970;

    // 0x1428c07d4: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v7092;

    // 0x1428c081f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7205;

    // 0x1428c0852: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v6945;

    // 0x1428c085c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7027;

    // 0x1428c088b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v7302;

    // 0x1428c08c5: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v7398;

    // 0x1428c08d4: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v7420;

    // 0x1428c090d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t655;
    *(uint8_t*)0x7fff001fedf6 = t656;
    *(uint8_t*)0x7fff001fedf5 = t657;
    *(uint8_t*)0x7fff001fedf4 = t658;
    *(uint8_t*)0x7fff001fedf3 = t659;
    *(uint8_t*)0x7fff001fedf2 = t660;
    *(uint8_t*)0x7fff001fedf1 = t661;
    *(uint64_t*)0x7fff001fedf0 = v7506;

    // 0x1428c091f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7527;

    // 0x1428c0934: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7546;

    // 0x1428c0958: cmp dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c0964: cmp al, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428c097b: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed20 = v7631;

    // 0x1428c09a7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7701;

    // 0x1428c09b1: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c09b7: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c09c4: cmp cl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428c09d1: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v7772;

    // 0x1428c09d8: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t662;
    *(uint8_t*)0x7fff001fee4e = t663;
    *(uint8_t*)0x7fff001fee4d = t664;
    *(uint8_t*)0x7fff001fee4c = t665;
    *(uint8_t*)0x7fff001fee4b = t666;
    *(uint8_t*)0x7fff001fee4a = t667;
    *(uint8_t*)0x7fff001fee49 = t668;
    *(uint64_t*)0x7fff001fee48 = v7785;

    // 0x1428c09dc: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t669;
    *(uint8_t*)0x7fff001fee76 = t670;
    *(uint8_t*)0x7fff001fee75 = t671;
    *(uint8_t*)0x7fff001fee74 = t672;
    *(uint8_t*)0x7fff001fee73 = t673;
    *(uint8_t*)0x7fff001fee72 = t674;
    *(uint8_t*)0x7fff001fee71 = t675;
    *(uint64_t*)0x7fff001fee70 = v7354;

    // 0x1428c09e0: mov qword ptr [rax + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v7482;

    // 0x1428c0a1d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7896;

    // 0x1428c0ad1: add qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v7959;

    // 0x1428c0ae5: cmp byte ptr [rbp - 0x70], r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428c0af1: cmp sil, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428c0b1d: cmp byte ptr [rbp - 0xb0], r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428c0b2b: test al, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1428c0b36: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428c0b43: test r14b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1428c0c00: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8592;

    // 0x1428c0cdb: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t676;
    *(uint8_t*)0x7fff001fef96 = t677;
    *(uint8_t*)0x7fff001fef95 = t678;
    *(uint8_t*)0x7fff001fef94 = t679;
    *(uint8_t*)0x7fff001fef93 = t680;
    *(uint8_t*)0x7fff001fef92 = t681;
    *(uint8_t*)0x7fff001fef91 = t682;
    *(uint64_t*)0x7fff001fef90 = v8779;

    // 0x1428c0cfc: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t683;
    *(uint8_t*)0x7fff001fefb6 = t684;
    *(uint8_t*)0x7fff001fefb5 = t685;
    *(uint8_t*)0x7fff001fefb4 = t686;
    *(uint8_t*)0x7fff001fefb3 = t687;
    *(uint8_t*)0x7fff001fefb2 = t688;
    *(uint8_t*)0x7fff001fefb1 = t689;
    *(uint64_t*)0x7fff001fefb0 = v8814;

    // 0x1428c0d6a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8945;

    // 0x1428bfa11: push rbp
    *(uint8_t*)0x7fff001fee37 = t690;
    *(uint8_t*)0x7fff001fee36 = t691;
    *(uint8_t*)0x7fff001fee35 = t692;
    *(uint8_t*)0x7fff001fee34 = t693;
    *(uint8_t*)0x7fff001fee33 = t694;
    *(uint8_t*)0x7fff001fee32 = t695;
    *(uint8_t*)0x7fff001fee31 = t696;
    *(uint64_t*)0x7fff001fee30 = v9102;

    // 0x1428bfa31: mov r13d, eax
    *(bytes<0>*)<sym> = t697;

    // 0x1428bfa34: and r13d, edx
    *(bytes<0>*)<sym> = t698;

    // 0x1428bfa37: lea ecx, [rax + 0x1f]
    *(bytes<0>*)<sym> = t699;

    // 0x1428bfa3a: and ecx, edx
    *(bytes<0>*)<sym> = t700;

    // 0x1428bfa46: mov eax, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x1428bfa48: and eax, edx
    *(bytes<0>*)<sym> = t702;

    // 0x1428bfa53: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint32_t*)0x7fff001fee20 = v9171;

    // 0x1428bfa58: cmp ecx, 0x1f
    *(bytes<0>*)<sym> = t706;

    // 0x1428bfa5e: lea edx, [rax + rbx]
    *(bytes<0>*)<sym> = t707;

    // 0x1428bfa6e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t708;
    *(uint8_t*)0x7fff001fee1e = t709;
    *(uint8_t*)0x7fff001fee1d = t710;
    *(uint8_t*)0x7fff001fee1c = t711;
    *(uint8_t*)0x7fff001fee1b = t712;
    *(uint8_t*)0x7fff001fee1a = t713;
    *(uint8_t*)0x7fff001fee19 = t714;
    *(uint64_t*)0x7fff001fee18 = v9159;

    // 0x1428bfa76: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t715;

    // 0x1428bfa87: movzx eax, al
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x1428bfaaa: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v9131;

    // 0x1428bfaae: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe08e6be9c27fef69;

    // 0x1428bfab4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9327;

    // 0x1428bfac2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe08e6be9c27fef6a;

    // 0x1428bface: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9352;

    // 0x1428bfadd: lea eax, [r8 + 0x1e]
    *(bytes<0>*)<sym> = t718;

    // 0x1428bfae1: and eax, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x1428bfae4: cmp eax, r13d
    *(bytes<0>*)<sym> = t720;

    // 0x1428bfae7: mov dword ptr [rbp - 0x20], r13d
    *(uint8_t*)0x7fff001fee13 = t721;
    *(uint8_t*)0x7fff001fee12 = t722;
    *(uint8_t*)0x7fff001fee11 = t723;
    *(uint32_t*)0x7fff001fee10 = v9138;

    // 0x1428bfaeb: mov esi, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x1428bfaed: adc esi, 0
    *(bytes<0>*)<sym> = t724;

    // 0x1428bfaf9: and edi, r10d
    *(bytes<0>*)<sym> = t725;

    // 0x1428bfafc: cmp edi, r9d
    *(bytes<0>*)<sym> = t726;

    // 0x1428bfaff: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v8600;

    // 0x1428bfb0a: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v9460;

    // 0x1428bfb16: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t727;
    *(uint8_t*)0x7fff001fedf6 = t728;
    *(uint8_t*)0x7fff001fedf5 = t729;
    *(uint8_t*)0x7fff001fedf4 = t730;
    *(uint8_t*)0x7fff001fedf3 = t731;
    *(uint8_t*)0x7fff001fedf2 = t732;
    *(uint8_t*)0x7fff001fedf1 = t733;
    *(uint64_t*)0x7fff001fedf0 = v9473;

    // 0x1428bfb1f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t734;
    *(uint8_t*)0x7fff001fed86 = t735;
    *(uint8_t*)0x7fff001fed85 = t736;
    *(uint8_t*)0x7fff001fed84 = t737;
    *(uint8_t*)0x7fff001fed83 = t738;
    *(uint8_t*)0x7fff001fed82 = t739;
    *(uint8_t*)0x7fff001fed81 = t740;
    *(uint64_t*)0x7fff001fed80 = v9486;

    // 0x1428bfb2b: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v9499;

    // 0x1428bfb3a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9512;

    // 0x1428bfb46: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v9525;

    // 0x1428bfb55: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9538;

    // 0x1428bfb61: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t741;
    *(uint8_t*)0x7fff001fed2e = t742;
    *(uint8_t*)0x7fff001fed2d = t743;
    *(uint8_t*)0x7fff001fed2c = t744;
    *(uint8_t*)0x7fff001fed2b = t745;
    *(uint8_t*)0x7fff001fed2a = t746;
    *(uint8_t*)0x7fff001fed29 = t747;
    *(uint64_t*)0x7fff001fed28 = v9551;

    // 0x1428bfb70: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t748;
    *(uint8_t*)0x7fff001fed3e = t749;
    *(uint8_t*)0x7fff001fed3d = t750;
    *(uint8_t*)0x7fff001fed3c = t751;
    *(uint8_t*)0x7fff001fed3b = t752;
    *(uint8_t*)0x7fff001fed3a = t753;
    *(uint8_t*)0x7fff001fed39 = t754;
    *(uint64_t*)0x7fff001fed38 = v9564;

    // 0x1428bfb7f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t755;
    *(uint8_t*)0x7fff001fed36 = t756;
    *(uint8_t*)0x7fff001fed35 = t757;
    *(uint8_t*)0x7fff001fed34 = t758;
    *(uint8_t*)0x7fff001fed33 = t759;
    *(uint8_t*)0x7fff001fed32 = t760;
    *(uint8_t*)0x7fff001fed31 = t761;
    *(uint64_t*)0x7fff001fed30 = v9577;

    // 0x1428bfb8b: mov ecx, r15d
    *(bytes<0>*)<sym> = t762;

    // 0x1428bfb8e: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t763;
    *(uint8_t*)0x7fff001fee0e = t764;
    *(uint8_t*)0x7fff001fee0d = t765;
    *(uint8_t*)0x7fff001fee0c = t766;
    *(uint8_t*)0x7fff001fee0b = t767;
    *(uint8_t*)0x7fff001fee0a = t768;
    *(uint8_t*)0x7fff001fee09 = t769;
    *(uint64_t*)0x7fff001fee08 = v9270;

    // 0x1428bfb95: movzx esi, cl
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x1428bfc94: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd0d21c948c7a5ab;

    // 0x1428bfcbd: add eax, 0x22
    *(bytes<0>*)<sym> = t772;

    // 0x1428bfcc0: and eax, r10d
    *(bytes<0>*)<sym> = t773;

    // 0x1428bfcc3: cmp eax, r13d
    *(bytes<0>*)<sym> = t774;

    // 0x1428bfcc6: mov edx, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x1428bfcc8: adc edx, 0
    *(bytes<0>*)<sym> = t775;

    // 0x1428bfcd4: and esi, r10d
    *(bytes<0>*)<sym> = t776;

    // 0x1428bfcd7: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t777;

    // 0x1428bfcda: mov edx, r15d
    *(bytes<0>*)<sym> = t762;

    // 0x1428bfce0: movzx edx, dl
    *(bytes<0>*)<sym> = t778;
    *(bytes<0>*)<sym> = t779;

    // 0x1428bfd9a: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v10207;

    // 0x1428bfdb8: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v10220;

    // 0x1428bfdda: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v10347;

    // 0x1428bfe0b: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v10411;

    // 0x1428bfe37: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v10476;

    // 0x1428bfebc: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10620;

    // 0x1428bfed0: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v10551;

    // 0x1428bff1e: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v10607;

    // 0x1428bff37: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10771;

    // 0x1428bff74: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10842;

    // 0x1428bff95: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v10876;

    // 0x1428bffba: lea esi, [r9 + 0x1120]
    *(bytes<0>*)<sym> = t780;

    // 0x1428bffc6: and esi, ecx
    *(bytes<0>*)<sym> = t781;

    // 0x1428bffc8: cmp esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t782;

    // 0x1428bffcb: adc ebx, 0
    *(bytes<0>*)<sym> = t783;

    // 0x1428bffce: and ecx, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x1428bffd7: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t785;

    // 0x1428bfffc: movzx eax, dl
    *(bytes<0>*)<sym> = t786;
    *(bytes<0>*)<sym> = t787;

    // 0x1428c007e: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v11100;

    // 0x1428c00f8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x714b65b916999c0;

    // 0x1428c0105: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11350;

    // 0x1428c01f2: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v11536;

    // 0x1428c021e: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v11671;

    // 0x1428c0263: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c0270: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11772;

    // 0x1428c02e0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11891;

    // 0x1428c0300: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v11938;

    // 0x1428c0306: cmp qword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = v10347;

    // 0x1428c031a: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v11972;

    // 0x1428c0325: add qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v9460;

    // 0x1428c0439: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v12289;

    // 0x1428c0444: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v12035;

    // 0x1428c0487: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6faf9461abb5bbd9;

    // 0x1428c0546: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v12620;

    // 0x1428c0557: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v12640;

    // 0x1428c05a8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x69aba3b421e2ad4;

    // 0x1428c05d7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v12804;

    // 0x1428c05eb: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v12848;

    // 0x1428c06cc: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v13100;

    // 0x1428c071f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9b36f7eeda29bdb2;

    // 0x1428c0730: mov qword ptr [r11 + rcx], r12
    *(uint64_t*)0x7fff001fede8 = v12913;

    // 0x1428c0777: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v13307;

    // 0x1428c07d4: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v13429;

    // 0x1428c081f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13542;

    // 0x1428c0852: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v13282;

    // 0x1428c085c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v13364;

    // 0x1428c088b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v13639;

    // 0x1428c08c5: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v13735;

    // 0x1428c08d4: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v13757;

    // 0x1428c090d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t788;
    *(uint8_t*)0x7fff001fedf6 = t789;
    *(uint8_t*)0x7fff001fedf5 = t790;
    *(uint8_t*)0x7fff001fedf4 = t791;
    *(uint8_t*)0x7fff001fedf3 = t792;
    *(uint8_t*)0x7fff001fedf2 = t793;
    *(uint8_t*)0x7fff001fedf1 = t794;
    *(uint64_t*)0x7fff001fedf0 = v13843;

    // 0x1428c091f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v13864;

    // 0x1428c0934: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v13883;

    // 0x1428c0958: cmp dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c0964: cmp al, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428c097b: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fede8 = v13968;

    // 0x1428c09a7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v14038;

    // 0x1428c09b1: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c09b7: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428c09c4: cmp cl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428c09d1: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v14109;

    // 0x1428c09d8: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t795;
    *(uint8_t*)0x7fff001fee4e = t796;
    *(uint8_t*)0x7fff001fee4d = t797;
    *(uint8_t*)0x7fff001fee4c = t798;
    *(uint8_t*)0x7fff001fee4b = t799;
    *(uint8_t*)0x7fff001fee4a = t800;
    *(uint8_t*)0x7fff001fee49 = t801;
    *(uint64_t*)0x7fff001fee48 = v14122;

    // 0x1428c09dc: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t802;
    *(uint8_t*)0x7fff001fee76 = t803;
    *(uint8_t*)0x7fff001fee75 = t804;
    *(uint8_t*)0x7fff001fee74 = t805;
    *(uint8_t*)0x7fff001fee73 = t806;
    *(uint8_t*)0x7fff001fee72 = t807;
    *(uint8_t*)0x7fff001fee71 = t808;
    *(uint64_t*)0x7fff001fee70 = v13691;

    // 0x1428c09e0: mov qword ptr [rax + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v13819;

    // 0x1428c0a1d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v14233;

    // 0x1428c0ad1: add qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v14296;

    // 0x1428c0ae5: cmp byte ptr [rbp - 0x70], r8b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1428c0af1: cmp sil, r8b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1428c0b1d: cmp byte ptr [rbp - 0xb0], r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428c0b2b: test al, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1428c0b36: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428c0b43: test r14b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1428c0c00: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v14929;

    // 0x1428c0cdb: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t809;
    *(uint8_t*)0x7fff001fef96 = t810;
    *(uint8_t*)0x7fff001fef95 = t811;
    *(uint8_t*)0x7fff001fef94 = t812;
    *(uint8_t*)0x7fff001fef93 = t813;
    *(uint8_t*)0x7fff001fef92 = t814;
    *(uint8_t*)0x7fff001fef91 = t815;
    *(uint64_t*)0x7fff001fef90 = v15116;

    // 0x1428c0cfc: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v15151;

    // 0x1428c0d6a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15282;

    // 0x140776ea6: push rbp
    *(uint8_t*)0x7fff001fee37 = t823;
    *(uint8_t*)0x7fff001fee36 = t824;
    *(uint8_t*)0x7fff001fee35 = t825;
    *(uint8_t*)0x7fff001fee34 = t826;
    *(uint8_t*)0x7fff001fee33 = t827;
    *(uint8_t*)0x7fff001fee32 = t828;
    *(uint8_t*)0x7fff001fee31 = t829;
    *(uint64_t*)0x7fff001fee30 = v15439;

    // 0x140776eda: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x41589572bac2f161;

    // 0x140776ee3: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v15496;

    // 0x140776ef6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x41589572bac2f162;

    // 0x140776f1d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v15540;

    // 0x140776f38: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v15530;

    // 0x140776f8c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v15466;

    // 0x140776f93: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t830;
    *(uint8_t*)0x7fff001fed3e = t831;
    *(uint8_t*)0x7fff001fed3d = t832;
    *(uint8_t*)0x7fff001fed3c = t833;
    *(uint8_t*)0x7fff001fed3b = t834;
    *(uint8_t*)0x7fff001fed3a = t835;
    *(uint8_t*)0x7fff001fed39 = t836;
    *(uint64_t*)0x7fff001fed38 = v15532;

    // 0x140776fa2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t837;
    *(uint8_t*)0x7fff001fed66 = t838;
    *(uint8_t*)0x7fff001fed65 = t839;
    *(uint8_t*)0x7fff001fed64 = t840;
    *(uint8_t*)0x7fff001fed63 = t841;
    *(uint8_t*)0x7fff001fed62 = t842;
    *(uint8_t*)0x7fff001fed61 = t843;
    *(uint64_t*)0x7fff001fed60 = v15712;

    // 0x140776fb6: cmp rdi, 0x18
    *(bytes<0>*)<sym> = t844;

    // 0x140776fba: mov edx, esi
    *(bytes<0>*)<sym> = t845;

    // 0x140776fbc: adc edx, 0
    *(bytes<0>*)<sym> = t846;

    // 0x140776fc3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb5;
    *(uint8_t*)0x7fff001fed36 = 0xa7;
    *(uint8_t*)0x7fff001fed35 = 0xf6;
    *(uint8_t*)0x7fff001fed34 = 0x95;
    *(uint8_t*)0x7fff001fed33 = 0x88;
    *(uint8_t*)0x7fff001fed32 = 0x3b;
    *(uint8_t*)0x7fff001fed31 = 0x1f;
    *(uint64_t*)0x7fff001fed30 = v15759;

    // 0x140776fcf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t847;
    *(uint8_t*)0x7fff001fed6e = t848;
    *(uint8_t*)0x7fff001fed6d = t849;
    *(uint8_t*)0x7fff001fed6c = t850;
    *(uint8_t*)0x7fff001fed6b = t851;
    *(uint8_t*)0x7fff001fed6a = t852;
    *(uint8_t*)0x7fff001fed69 = t853;
    *(uint64_t*)0x7fff001fed68 = v15772;

    // 0x140776fdb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t854;
    *(uint8_t*)0x7fff001fedd6 = t855;
    *(uint8_t*)0x7fff001fedd5 = t856;
    *(uint8_t*)0x7fff001fedd4 = t857;
    *(uint8_t*)0x7fff001fedd3 = t858;
    *(uint8_t*)0x7fff001fedd2 = t859;
    *(uint8_t*)0x7fff001fedd1 = t860;
    *(uint64_t*)0x7fff001fedd0 = v15785;

    // 0x140776fe4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x1e;
    *(uint8_t*)0x7fff001fecde = 0xc1;
    *(uint8_t*)0x7fff001fecdd = 0x54;
    *(uint8_t*)0x7fff001fecdc = 0x28;
    *(uint8_t*)0x7fff001fecdb = 0xbe;
    *(uint8_t*)0x7fff001fecda = 0xac;
    *(uint8_t*)0x7fff001fecd9 = 0xc4;
    *(uint64_t*)0x7fff001fecd8 = v15798;

    // 0x140776ff3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t861;
    *(uint8_t*)0x7fff001fede6 = t862;
    *(uint8_t*)0x7fff001fede5 = t863;
    *(uint8_t*)0x7fff001fede4 = t864;
    *(uint8_t*)0x7fff001fede3 = t865;
    *(uint8_t*)0x7fff001fede2 = t866;
    *(uint8_t*)0x7fff001fede1 = t867;
    *(uint64_t*)0x7fff001fede0 = v15811;

    // 0x140776fff: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v15824;

    // 0x14077700e: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t868;
    *(uint8_t*)0x7fff001fecce = t869;
    *(uint8_t*)0x7fff001feccd = t870;
    *(uint8_t*)0x7fff001feccc = t871;
    *(uint8_t*)0x7fff001feccb = t872;
    *(uint8_t*)0x7fff001fecca = t873;
    *(uint8_t*)0x7fff001fecc9 = t874;
    *(uint64_t*)0x7fff001fecc8 = v15837;

    // 0x14077701d: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v15850;

    // 0x14077702c: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t875;
    *(uint8_t*)0x7fff001fecb6 = t876;
    *(uint8_t*)0x7fff001fecb5 = t877;
    *(uint8_t*)0x7fff001fecb4 = t878;
    *(uint8_t*)0x7fff001fecb3 = t879;
    *(uint8_t*)0x7fff001fecb2 = t880;
    *(uint8_t*)0x7fff001fecb1 = t881;
    *(uint64_t*)0x7fff001fecb0 = v15863;

    // 0x14077703b: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t882;
    *(uint8_t*)0x7fff001feca6 = t883;
    *(uint8_t*)0x7fff001feca5 = t884;
    *(uint8_t*)0x7fff001feca4 = t885;
    *(uint8_t*)0x7fff001feca3 = t886;
    *(uint8_t*)0x7fff001feca2 = t887;
    *(uint8_t*)0x7fff001feca1 = t888;
    *(uint64_t*)0x7fff001feca0 = v15876;

    // 0x14077704a: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t889;
    *(uint8_t*)0x7fff001fec9e = t890;
    *(uint8_t*)0x7fff001fec9d = t891;
    *(uint8_t*)0x7fff001fec9c = t892;
    *(uint8_t*)0x7fff001fec9b = t893;
    *(uint8_t*)0x7fff001fec9a = t894;
    *(uint8_t*)0x7fff001fec99 = t895;
    *(uint64_t*)0x7fff001fec98 = v15889;

    // 0x140777059: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t896;
    *(uint8_t*)0x7fff001fec96 = t897;
    *(uint8_t*)0x7fff001fec95 = t898;
    *(uint8_t*)0x7fff001fec94 = t899;
    *(uint8_t*)0x7fff001fec93 = t900;
    *(uint8_t*)0x7fff001fec92 = t901;
    *(uint8_t*)0x7fff001fec91 = t902;
    *(uint64_t*)0x7fff001fec90 = v15902;

    // 0x14077707f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe8fecddb07a9266d;

    // 0x140777095: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe8fecddb07a9266e;

    // 0x1407770b0: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v15966;

    // 0x1407770c2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16006;

    // 0x1407770d3: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x88;
    *(uint8_t*)0x7fff001fedfe = 0x9b;
    *(uint8_t*)0x7fff001fedfd = 0xd3;
    *(uint8_t*)0x7fff001fedfc = 0x95;
    *(uint8_t*)0x7fff001fedfb = 0x8d;
    *(uint8_t*)0x7fff001fedfa = 0x2d;
    *(uint8_t*)0x7fff001fedf9 = 0x4c;
    *(uint64_t*)0x7fff001fedf8 = v15468;

    // 0x14077710a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16078;

    // 0x14077712f: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15970;

    // 0x14077714d: cmp r9, rcx
    *(bytes<0>*)<sym> = v16153;

    // 0x140777150: adc eax, r10d
    *(bytes<0>*)<sym> = t903;

    // 0x1407771d2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t904;
    *(uint8_t*)0x7fff001fedae = t905;
    *(uint8_t*)0x7fff001fedad = t906;
    *(uint8_t*)0x7fff001fedac = t907;
    *(uint8_t*)0x7fff001fedab = t908;
    *(uint8_t*)0x7fff001fedaa = t909;
    *(uint8_t*)0x7fff001feda9 = t910;
    *(uint64_t*)0x7fff001feda8 = v16200;

    // 0x1407771fe: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t911;
    *(uint8_t*)0x7fff001feda6 = t912;
    *(uint8_t*)0x7fff001feda5 = t913;
    *(uint8_t*)0x7fff001feda4 = t914;
    *(uint8_t*)0x7fff001feda3 = t915;
    *(uint8_t*)0x7fff001feda2 = t916;
    *(uint8_t*)0x7fff001feda1 = t917;
    *(uint64_t*)0x7fff001feda0 = v16316;

    // 0x140777217: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t918;
    *(uint8_t*)0x7fff001fecbe = t919;
    *(uint8_t*)0x7fff001fecbd = t920;
    *(uint8_t*)0x7fff001fecbc = t921;
    *(uint8_t*)0x7fff001fecbb = t922;
    *(uint8_t*)0x7fff001fecba = t923;
    *(uint8_t*)0x7fff001fecb9 = t924;
    *(uint64_t*)0x7fff001fecb8 = v16425;

    // 0x14077725d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t925;
    *(uint8_t*)0x7fff001fecc6 = t926;
    *(uint8_t*)0x7fff001fecc5 = t927;
    *(uint8_t*)0x7fff001fecc4 = t928;
    *(uint8_t*)0x7fff001fecc3 = t929;
    *(uint8_t*)0x7fff001fecc2 = t930;
    *(uint8_t*)0x7fff001fecc1 = t931;
    *(uint64_t*)0x7fff001fecc0 = v16505;

    // 0x14077726c: and eax, ebx
    *(bytes<0>*)<sym> = t932;

    // 0x14077726e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t933;
    *(uint8_t*)0x7fff001fee06 = t934;
    *(uint8_t*)0x7fff001fee05 = t935;
    *(uint8_t*)0x7fff001fee04 = t936;
    *(uint8_t*)0x7fff001fee03 = t937;
    *(uint8_t*)0x7fff001fee02 = t938;
    *(uint8_t*)0x7fff001fee01 = t939;
    *(uint64_t*)0x7fff001fee00 = v16528;

    // 0x14077728b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t940;
    *(uint8_t*)0x7fff001fee2e = t941;
    *(uint8_t*)0x7fff001fee2d = t942;
    *(uint8_t*)0x7fff001fee2c = t943;
    *(uint8_t*)0x7fff001fee2b = t944;
    *(uint8_t*)0x7fff001fee2a = t945;
    *(uint8_t*)0x7fff001fee29 = t946;
    *(uint64_t*)0x7fff001fee28 = v16561;

    // 0x1407772c7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16621;

    // 0x1407772fa: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v14937;

    // 0x14077734e: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v16643;

    // 0x140777377: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v16748;

    // 0x1407773d6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x48d9cb8001d4d126;

    // 0x1407773e4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v16960;

    // 0x140777488: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v17056;

    // 0x14077749c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17181;

    // 0x1407774c2: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407774ca: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407774ec: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed58 = v17305;

    // 0x14077756a: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17217;

    // 0x14077757e: cmp rdi, r11
    *(bytes<0>*)<sym> = v17445;

    // 0x14077758b: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407775a9: mov qword ptr [rcx + rax], r8
    *(uint64_t*)0x7fff001fed58 = v17530;

    // 0x140777626: cmp rdi, r11
    *(bytes<0>*)<sym> = v17664;

    // 0x140777633: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140777651: mov qword ptr [rcx + rax], r8
    *(uint64_t*)0x7fff001fed58 = v17736;

    // 0x1407776c1: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407776c9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407776eb: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed58 = v17948;

    // 0x140777765: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140777771: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14077778d: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed58 = v18146;

    // 0x1407777d0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t947;
    *(uint8_t*)0x7fff001fedc6 = t948;
    *(uint8_t*)0x7fff001fedc5 = t949;
    *(uint8_t*)0x7fff001fedc4 = t950;
    *(uint8_t*)0x7fff001fedc3 = t951;
    *(uint8_t*)0x7fff001fedc2 = t952;
    *(uint8_t*)0x7fff001fedc1 = t953;
    *(uint64_t*)0x7fff001fedc0 = v18233;

    // 0x140777814: cmp rdi, r11
    *(bytes<0>*)<sym> = v18291;

    // 0x14077781a: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17208;

    // 0x140777827: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140777838: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v18376;

    // 0x140777875: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t954;
    *(uint8_t*)0x7fff001fedbe = t955;
    *(uint8_t*)0x7fff001fedbd = t956;
    *(uint8_t*)0x7fff001fedbc = t957;
    *(uint8_t*)0x7fff001fedbb = t958;
    *(uint8_t*)0x7fff001fedba = t959;
    *(uint8_t*)0x7fff001fedb9 = t960;
    *(uint64_t*)0x7fff001fedb8 = v18457;

    // 0x1407778ac: cmp r9, r11
    *(bytes<0>*)<sym> = v18541;

    // 0x1407778ba: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xffffffd4c7303bf2;

    // 0x1407778c0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407778d9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14077796d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t961;
    *(uint8_t*)0x7fff001fedb6 = t962;
    *(uint8_t*)0x7fff001fedb5 = t963;
    *(uint8_t*)0x7fff001fedb4 = t964;
    *(uint8_t*)0x7fff001fedb3 = t965;
    *(uint8_t*)0x7fff001fedb2 = t966;
    *(uint8_t*)0x7fff001fedb1 = t967;
    *(uint64_t*)0x7fff001fedb0 = v18800;

    // 0x14077797e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x7;
    *(uint8_t*)0x7fff001fed55 = 0xd;
    *(uint8_t*)0x7fff001fed54 = 0x94;
    *(uint8_t*)0x7fff001fed53 = 0xc7;
    *(uint8_t*)0x7fff001fed52 = 0x30;
    *(uint8_t*)0x7fff001fed51 = 0x3b;
    *(uint64_t*)0x7fff001fed50 = v18834;

    // 0x1407779e0: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407779e3: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x6a;
    *(uint8_t*)0x7fff001fecf2 = 0x7a;
    *(uint8_t*)0x7fff001fecf1 = 0x6;
    *(uint64_t*)0x7fff001fecf0 = v18938;

    // 0x1407779f1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140777a00: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x62;
    *(uint8_t*)0x7fff001fed12 = 0x9f;
    *(uint8_t*)0x7fff001fed11 = 0x2b;
    *(uint64_t*)0x7fff001fed10 = v19027;

    // 0x140777a1e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v19072;

    // 0x140777a2c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x1c;
    *(uint64_t*)0x7fff001fed00 = v19102;

    // 0x140777b13: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t968;
    *(uint8_t*)0x7fff001fecee = t969;
    *(uint8_t*)0x7fff001feced = t970;
    *(uint8_t*)0x7fff001fecec = t971;
    *(uint8_t*)0x7fff001feceb = t972;
    *(uint8_t*)0x7fff001fecea = t973;
    *(uint8_t*)0x7fff001fece9 = t974;
    *(uint64_t*)0x7fff001fece8 = v19357;

    // 0x140777b46: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19409;

    // 0x140777b66: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140777b76: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140777bdd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x8;
    *(uint8_t*)0x7fff001fecf9 = 0xe;
    *(uint64_t*)0x7fff001fecf8 = v19595;

    // 0x140777d0a: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fed58 = v19929;

    // 0x140777d24: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfcfff558c726d84;

    // 0x140777d56: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20019;

    // 0x140777d68: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t975;
    *(uint8_t*)0x7fff001feda6 = t976;
    *(uint8_t*)0x7fff001feda5 = t977;
    *(uint8_t*)0x7fff001feda4 = t978;
    *(uint8_t*)0x7fff001feda3 = t979;
    *(uint8_t*)0x7fff001feda2 = t980;
    *(uint8_t*)0x7fff001feda1 = t981;
    *(uint64_t*)0x7fff001feda0 = v20048;

    // 0x140777e8a: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20382;

    // 0x140777ee6: mov qword ptr [rcx + rbx], r10
    *(uint64_t*)0x7fff001fed58 = v20474;

    // 0x140777eea: and r11d, edx
    *(bytes<0>*)<sym> = t982;

    // 0x140777ef0: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t983;
    *(uint8_t*)0x7fff001fee26 = t984;
    *(uint8_t*)0x7fff001fee25 = t985;
    *(uint8_t*)0x7fff001fee24 = t986;
    *(uint8_t*)0x7fff001fee23 = t987;
    *(uint8_t*)0x7fff001fee22 = t988;
    *(uint8_t*)0x7fff001fee21 = t989;
    *(uint64_t*)0x7fff001fee20 = v20490;

    // 0x140777f42: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t990;
    *(uint8_t*)0x7fff001fed26 = t991;
    *(uint8_t*)0x7fff001fed25 = t992;
    *(uint8_t*)0x7fff001fed24 = t993;
    *(uint8_t*)0x7fff001fed23 = t994;
    *(uint8_t*)0x7fff001fed22 = t995;
    *(uint8_t*)0x7fff001fed21 = t996;
    *(uint64_t*)0x7fff001fed20 = v20600;

    // 0x140777fc4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t997;
    *(uint8_t*)0x7fff001fedce = t998;
    *(uint8_t*)0x7fff001fedcd = t999;
    *(uint8_t*)0x7fff001fedcc = t1000;
    *(uint8_t*)0x7fff001fedcb = t1001;
    *(uint8_t*)0x7fff001fedca = t1002;
    *(uint8_t*)0x7fff001fedc9 = t1003;
    *(uint64_t*)0x7fff001fedc8 = v20742;

    // 0x140778004: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1004;
    *(uint8_t*)0x7fff001fedbe = t1005;
    *(uint8_t*)0x7fff001fedbd = t1006;
    *(uint8_t*)0x7fff001fedbc = t1007;
    *(uint8_t*)0x7fff001fedbb = t1008;
    *(uint8_t*)0x7fff001fedba = t1009;
    *(uint8_t*)0x7fff001fedb9 = t1010;
    *(uint64_t*)0x7fff001fedb8 = v20822;

    // 0x14077801f: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t1011;
    *(uint8_t*)0x7fff001fed1e = t1012;
    *(uint8_t*)0x7fff001fed1d = t1013;
    *(uint8_t*)0x7fff001fed1c = t1014;
    *(uint8_t*)0x7fff001fed1b = t1015;
    *(uint8_t*)0x7fff001fed1a = t1016;
    *(uint8_t*)0x7fff001fed19 = t1017;
    *(uint64_t*)0x7fff001fed18 = v20860;

    // 0x140778038: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20889;

    // 0x140778087: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x1c;
    *(uint64_t*)0x7fff001fed58 = v20975;

    // 0x14077809d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x1c;
    *(uint64_t*)0x7fff001fedb0 = v20992;

    // 0x140778105: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x47;
    *(uint8_t*)0x7fff001fed96 = 0xe3;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0xd0;
    *(uint8_t*)0x7fff001fed93 = 0x82;
    *(uint8_t*)0x7fff001fed92 = 0xcb;
    *(uint8_t*)0x7fff001fed91 = 0x32;
    *(uint64_t*)0x7fff001fed90 = v21132;

    // 0x14077811f: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21065;

    // 0x140778161: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1018;
    *(uint8_t*)0x7fff001fee0e = t1019;
    *(uint8_t*)0x7fff001fee0d = t1020;
    *(uint8_t*)0x7fff001fee0c = t1021;
    *(uint8_t*)0x7fff001fee0b = t1022;
    *(uint8_t*)0x7fff001fee0a = t1023;
    *(uint8_t*)0x7fff001fee09 = t1024;
    *(uint64_t*)0x7fff001fee08 = v21267;

    // 0x1407781a2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t1025;
    *(uint8_t*)0x7fff001fed8e = t1026;
    *(uint8_t*)0x7fff001fed8d = t1027;
    *(uint8_t*)0x7fff001fed8c = t1028;
    *(uint8_t*)0x7fff001fed8b = t987;
    *(uint8_t*)0x7fff001fed8a = t988;
    *(uint8_t*)0x7fff001fed89 = t989;
    *(uint64_t*)0x7fff001fed88 = v21332;

    // 0x1407781d6: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t1029;
    *(uint8_t*)0x7fff001fed6e = t1030;
    *(uint8_t*)0x7fff001fed6d = t1031;
    *(uint8_t*)0x7fff001fed6c = t1032;
    *(uint8_t*)0x7fff001fed6b = t1033;
    *(uint8_t*)0x7fff001fed6a = t1034;
    *(uint8_t*)0x7fff001fed69 = t1035;
    *(uint64_t*)0x7fff001fed68 = v21429;

    // 0x1407781f5: cmp rcx, 0x14
    *(bytes<0>*)<sym> = t1036;

    // 0x140778200: adc edx, 0
    *(bytes<0>*)<sym> = t1037;

    // 0x14077820a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t1038;
    *(uint8_t*)0x7fff001fed66 = t1039;
    *(uint8_t*)0x7fff001fed65 = t1040;
    *(uint8_t*)0x7fff001fed64 = t1041;
    *(uint8_t*)0x7fff001fed63 = t1042;
    *(uint8_t*)0x7fff001fed62 = t1043;
    *(uint8_t*)0x7fff001fed61 = t1044;
    *(uint64_t*)0x7fff001fed60 = v21493;

    // 0x140778266: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1045;
    *(uint8_t*)0x7fff001fedd6 = t1046;
    *(uint8_t*)0x7fff001fedd5 = t1047;
    *(uint8_t*)0x7fff001fedd4 = t1048;
    *(uint8_t*)0x7fff001fedd3 = t1049;
    *(uint8_t*)0x7fff001fedd2 = t1050;
    *(uint8_t*)0x7fff001fedd1 = t1051;
    *(uint64_t*)0x7fff001fedd0 = v21626;

    // 0x1407782ab: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21405;

    // 0x1407782bc: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21620;

    // 0x14077830c: movzx eax, dl
    *(bytes<0>*)<sym> = t1052;
    *(bytes<0>*)<sym> = t1053;

    // 0x140778319: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1054;
    *(uint8_t*)0x7fff001fed86 = t1055;
    *(uint8_t*)0x7fff001fed85 = t1056;
    *(uint8_t*)0x7fff001fed84 = t1057;
    *(uint8_t*)0x7fff001fed83 = t1058;
    *(uint8_t*)0x7fff001fed82 = t1059;
    *(uint8_t*)0x7fff001fed81 = t1060;
    *(uint64_t*)0x7fff001fed80 = v21855;

    // 0x140778341: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1061;
    *(uint8_t*)0x7fff001fed7e = t1062;
    *(uint8_t*)0x7fff001fed7d = t1063;
    *(uint8_t*)0x7fff001fed7c = t1064;
    *(uint8_t*)0x7fff001fed7b = t937;
    *(uint8_t*)0x7fff001fed7a = t938;
    *(uint8_t*)0x7fff001fed79 = t939;
    *(uint64_t*)0x7fff001fed78 = v21892;

    // 0x140778364: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v21952;

    // 0x140778398: cmp cx, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x1407783b8: mov qword ptr [rcx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xe;
    *(uint64_t*)0x7fff001ff008 = v22047;

    // 0x1407783d1: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x3fff;

    // 0x1407783e4: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140778465: cmp rdx, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = v22281;

    // 0x140778479: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14077850a: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t1065;
    *(uint8_t*)0x7fff001fee46 = t1066;
    *(uint8_t*)0x7fff001fee45 = t1067;
    *(uint8_t*)0x7fff001fee44 = t1068;
    *(uint8_t*)0x7fff001fee43 = t1069;
    *(uint8_t*)0x7fff001fee42 = t1070;
    *(uint8_t*)0x7fff001fee41 = t1071;
    *(uint64_t*)0x7fff001fee40 = v22474;

    // 0x140778514: mov qword ptr [r9 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t1072;
    *(uint8_t*)0x7fff001fee4e = t1073;
    *(uint8_t*)0x7fff001fee4d = t1074;
    *(uint8_t*)0x7fff001fee4c = t1075;
    *(uint8_t*)0x7fff001fee4b = t1076;
    *(uint8_t*)0x7fff001fee4a = t1077;
    *(uint8_t*)0x7fff001fee49 = t1078;
    *(uint64_t*)0x7fff001fee48 = v22487;

    // 0x14077851c: mov qword ptr [r9 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t1079;
    *(uint8_t*)0x7fff001fee76 = t1080;
    *(uint8_t*)0x7fff001fee75 = t1081;
    *(uint8_t*)0x7fff001fee74 = t1082;
    *(uint8_t*)0x7fff001fee73 = t1083;
    *(uint8_t*)0x7fff001fee72 = t1084;
    *(uint8_t*)0x7fff001fee71 = t1085;
    *(uint64_t*)0x7fff001fee70 = v22500;

    // 0x140778520: mov qword ptr [r9 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t1086;
    *(uint8_t*)0x7fff001fee8e = t1087;
    *(uint8_t*)0x7fff001fee8d = t1088;
    *(uint8_t*)0x7fff001fee8c = t1089;
    *(uint8_t*)0x7fff001fee8b = t1090;
    *(uint8_t*)0x7fff001fee8a = t1091;
    *(uint8_t*)0x7fff001fee89 = t1092;
    *(uint64_t*)0x7fff001fee88 = v21746;

    // 0x14077852b: mov qword ptr [r9 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t1093;
    *(uint8_t*)0x7fff001fef2e = t1094;
    *(uint8_t*)0x7fff001fef2d = t1095;
    *(uint8_t*)0x7fff001fef2c = t1096;
    *(uint8_t*)0x7fff001fef2b = t1097;
    *(uint8_t*)0x7fff001fef2a = t1098;
    *(uint8_t*)0x7fff001fef29 = t1099;
    *(uint64_t*)0x7fff001fef28 = v22524;

    // 0x140778532: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v22234;

    // 0x140778539: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t1100;
    *(uint8_t*)0x7fff001fef3e = t1101;
    *(uint8_t*)0x7fff001fef3d = t1102;
    *(uint8_t*)0x7fff001fef3c = t1103;
    *(uint8_t*)0x7fff001fef3b = t1104;
    *(uint8_t*)0x7fff001fef3a = t1105;
    *(uint8_t*)0x7fff001fef39 = t1106;
    *(uint64_t*)0x7fff001fef38 = v22436;

    // 0x140778556: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1107;
    *(uint8_t*)0x7fff001fef46 = t1108;
    *(uint8_t*)0x7fff001fef45 = t1109;
    *(uint8_t*)0x7fff001fef44 = t1110;
    *(uint8_t*)0x7fff001fef43 = t1111;
    *(uint8_t*)0x7fff001fef42 = t1112;
    *(uint8_t*)0x7fff001fef41 = t1113;
    *(uint64_t*)0x7fff001fef40 = v22583;

    // 0x140778581: mov qword ptr [rbx + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t1114;
    *(uint8_t*)0x7fff001fef66 = t1115;
    *(uint8_t*)0x7fff001fef65 = t1116;
    *(uint8_t*)0x7fff001fef64 = t1117;
    *(uint8_t*)0x7fff001fef63 = t1118;
    *(uint8_t*)0x7fff001fef62 = t1119;
    *(uint8_t*)0x7fff001fef61 = t1120;
    *(uint64_t*)0x7fff001fef60 = v22641;

    // 0x1407785cc: mov qword ptr [rbx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1121;
    *(uint8_t*)0x7fff001fef96 = t1122;
    *(uint8_t*)0x7fff001fef95 = t1123;
    *(uint8_t*)0x7fff001fef94 = t1124;
    *(uint8_t*)0x7fff001fef93 = t1125;
    *(uint8_t*)0x7fff001fef92 = t1126;
    *(uint8_t*)0x7fff001fef91 = t1127;
    *(uint64_t*)0x7fff001fef90 = v22738;

    // 0x140778673: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1128;
    *(uint8_t*)0x7fff001fefb6 = t1129;
    *(uint8_t*)0x7fff001fefb5 = t1130;
    *(uint8_t*)0x7fff001fefb4 = t1131;
    *(uint8_t*)0x7fff001fefb3 = t1132;
    *(uint8_t*)0x7fff001fefb2 = t1133;
    *(uint8_t*)0x7fff001fefb1 = t1134;
    *(uint64_t*)0x7fff001fefb0 = v22952;

    // 0x1407786c5: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1135;
    *(uint8_t*)0x7fff001fefde = t1136;
    *(uint8_t*)0x7fff001fefdd = t1137;
    *(uint8_t*)0x7fff001fefdc = t1138;
    *(uint8_t*)0x7fff001fefdb = t1139;
    *(uint8_t*)0x7fff001fefda = t1140;
    *(uint8_t*)0x7fff001fefd9 = t1141;
    *(uint64_t*)0x7fff001fefd8 = v23029;

    // 0x1403a64e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1403a64ec;

    // 0x1403a64f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1403a64f8;

    // 0x14049a8d7: call 0x14038d063
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x49;
    *(uint8_t*)0x7fff001fee31 = 0xa8;
    *(uint64_t*)0x7fff001fee30 = 0x14049a8dc;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee47 = t1142;
    *(uint8_t*)0x7fff001fee46 = t1143;
    *(uint8_t*)0x7fff001fee45 = t1144;
    *(uint8_t*)0x7fff001fee44 = t1145;
    *(uint8_t*)0x7fff001fee43 = t1146;
    *(uint8_t*)0x7fff001fee42 = t1147;
    *(uint8_t*)0x7fff001fee41 = t1148;
    *(uint64_t*)0x7fff001fee40 = v23286;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t1149;
    *(uint8_t*)0x7fff001fee6e = t1150;
    *(uint8_t*)0x7fff001fee6d = t1151;
    *(uint8_t*)0x7fff001fee6c = t1152;
    *(uint8_t*)0x7fff001fee6b = t1153;
    *(uint8_t*)0x7fff001fee6a = t1154;
    *(uint8_t*)0x7fff001fee69 = t1155;
    *(uint64_t*)0x7fff001fee68 = v23292;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee87 = t1156;
    *(uint8_t*)0x7fff001fee86 = t1157;
    *(uint8_t*)0x7fff001fee85 = t1158;
    *(uint8_t*)0x7fff001fee84 = t1159;
    *(uint8_t*)0x7fff001fee83 = t1160;
    *(uint8_t*)0x7fff001fee82 = t1161;
    *(uint8_t*)0x7fff001fee81 = t1162;
    *(uint64_t*)0x7fff001fee80 = v23296;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t1163;
    *(uint8_t*)0x7fff001fee8e = t1164;
    *(uint8_t*)0x7fff001fee8d = t1165;
    *(uint8_t*)0x7fff001fee8c = t1166;
    *(uint8_t*)0x7fff001fee8b = t1167;
    *(uint8_t*)0x7fff001fee8a = t1168;
    *(uint8_t*)0x7fff001fee89 = t1169;
    *(uint64_t*)0x7fff001fee88 = v23298;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t1170;
    *(uint8_t*)0x7fff001feec6 = t1171;
    *(uint8_t*)0x7fff001feec5 = t1172;
    *(uint8_t*)0x7fff001feec4 = t1173;
    *(uint8_t*)0x7fff001feec3 = t1174;
    *(uint8_t*)0x7fff001feec2 = t1175;
    *(uint8_t*)0x7fff001feec1 = t1176;
    *(uint64_t*)0x7fff001feec0 = v23306;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v23318;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v23572;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v23586;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xef;
    *(uint64_t*)0x7fff001feee0 = v23620;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd0;
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23633;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t1177;
    *(uint8_t*)0x7fff001fee1e = t1178;
    *(uint8_t*)0x7fff001fee1d = t1179;
    *(uint8_t*)0x7fff001fee1c = t1180;
    *(uint8_t*)0x7fff001fee1b = t1181;
    *(uint8_t*)0x7fff001fee1a = t1182;
    *(uint8_t*)0x7fff001fee19 = t1183;
    *(uint64_t*)0x7fff001fee18 = v23336;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x3d;
    *(uint64_t*)0x7fff001feef8 = v23695;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;
```
