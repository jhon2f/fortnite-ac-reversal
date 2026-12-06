# Devirtualized pseudocode — chain bdll_1803f2cea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f2cea` |
| seed | `0x305b9ca67341e114` |
| insns_emulated | `4000` |
| expected_insns | `1136` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa3c0eb28d0a9591b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2216 |
| raw mem_writes | 5686 |
| stmts after lifting | 4926 |
| constant-only writes before fold | 2482 |
| constant-only writes after fold  | 2482 |
| byte-stores coalesced | 255 |
| stmts killed by DCE | 1968 |
| CSE duplicate RHS avoided | 129 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.10 |

## Final register state (meta.final_regs)

```
   rax = 0xa3c0eb28d0a94d2b
   rcx = 0x7fff001ff030
   rdx = 0x0
   r12 = 0x0
   r13 = 0x2db34a2a0291b54e
   rsp = 0x7fff001feff8
   rip = 0xa3c0eb28d0a9591d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2869)
    t2 = zext<?>(v2872)
    t3 = zext<?>(v2880)
    t4 = zext<?>(v2883)
    t5 = (v2891 >> 0x1e)
    t6 = zext<?>(v2913)
    t7 = zext<?>(v2916)
    t8 = zext<?>(v2945)
    t9 = zext<?>(v2954)
   t10 = (v2946 << 0x1e)
   t11 = (v2884 | v2962)
   t12 = (v2976 >> 0x3c)
   t13 = concat(extract<63:8>(v2978), (extract<7:0>(v2978) + zext<?>(v2987)))
   t14 = zext<?>(v3015)
   t15 = (v3016 << 0x3c)
   t16 = (v3025 & v2969)
   t17 = (v3027 - v3034)
   t18 = (v3036 + v3018)
   t19 = (v3516 - v3155)
   t20 = (v3666 - v3155)
   t21 = (v3679 + v3646)
   t22 = (v3687 - v3706)
   t23 = (v3718 + v3710)
   t24 = (v3706 + v3155)
   t25 = (v4011 + v3088)
   t26 = (v4026 - v4018)
   t27 = (v4036 + v4028)
   t28 = (v4028 + v4167)
   t29 = (v3101 - v4018)
   t30 = (v4204 + v4195)
   t31 = (v4220 - v4189)
   t32 = (v4236 + v4228)
   t33 = (v4246 + v4189)
   t34 = (v5146 ^ v5142)
   t35 = (v5148 * v5142)
   t36 = (v5159 >> 0x3c)
   t37 = (v5168 >> 0x20)
   t38 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t39 = (v5177 ^ v5155)
   t40 = (v5194 * v5142)
   t41 = (v5207 ^ v5205)
   t42 = (v5209 * v5205)
   t43 = (v5220 >> 0x3c)
   t44 = (v5229 >> 0x20)
   t45 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t46 = (v5238 ^ v5216)
   t47 = (v5245 * v5205)
   t48 = (v5252 ^ v5201)
   t49 = (v5263 ^ v5256)
   t50 = (v5274 ^ v5272)
   t51 = (v5276 * v5272)
   t52 = (v5287 >> 0x3c)
   t53 = (v5296 >> 0x20)
   t54 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t55 = (v5305 ^ v5283)
   t56 = (v5312 * v5272)
   t57 = (v5319 ^ v5201)
   t58 = (v5332 ^ v5330)
   t59 = (v5334 * v5330)
   t60 = (v5345 >> 0x3c)
   t61 = (v5354 >> 0x20)
   t62 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t63 = (v5370 ^ v5323)
   t64 = (v5372 | v5265)
   t65 = (v5363 ^ v5341)
   t66 = (v5386 * v5330)
   t67 = (v5393 ^ v5201)
   t68 = (v5404 ^ v5397)
   t69 = (v5406 | v5379)
   t70 = concat(0x0, ((v5476 == 1) ? 0x1 : 0x0))
   t71 = (v5482 ^ v5480)
   t72 = (v5484 * v5480)
   t73 = (v5495 >> 0x3c)
   t74 = (v5504 >> 0x20)
   t75 = (v5506 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
   t76 = (v5513 ^ v5491)
   t77 = (v5538 * v5480)
   t78 = (v5545 ^ v5201)
   t79 = (v5627 + v5577)
   t80 = (v6111 - v6113)
   t81 = (v6166 - v6159)
   t82 = (v6176 + v6168)
   t83 = (v6258 + v6252)
   t84 = (v6308 * v6310)
   t85 = (v6310 - v6316)
   t86 = (v6295 - v6316)
   t87 = (v6312 - v6365)
   t88 = (v6461 ^ v6469)
   t89 = (v6478 * v6480)
   t90 = (v6480 - v6471)
   t91 = (v6482 - v6509)
   t92 = (v6525 - v6509)
   t93 = (v6616 - v6618)
   t94 = (v6651 - v6653)
   t95 = (v6780 - v6469)
   t96 = (v6813 - v6471)
   t97 = (v6827 - v6471)
   t98 = (v7740 + v3155)
   t99 = (v7754 - v7750)
  t100 = (v7750 + v6287)
  t101 = (v8700 * v8698)
  t102 = (v8706 >> 0x20)
  t103 = (v8715 >> 0x3c)
  t104 = (v8708 >> (zext<64>(extract<7:0>(v8717)) & 0x3f))
  t105 = (v8724 ^ v8702)
  t106 = (v8731 * v8698)
  t107 = (v8738 ^ v8598)
  t108 = (v8749 * v8742)
  t109 = (v8755 ^ v8751)
  t110 = (v8764 * v8742)
  t111 = (v8770 ^ v8766)
  t112 = (v8779 * v8742)
  t113 = (v8785 ^ v8781)
  t114 = (v8794 * v8742)
  t115 = (v8800 ^ v8796)
  t116 = (v8819 * v8696)
  t117 = extract<127:64>((zext<?>(v8819) * zext<?>(v8696)))
  t118 = extract<63:0>(bvudiv(concat(v8822, v8821), zext<?>(v8787)))
  t119 = extract<63:0>(bvurem(concat(v8822, v8821), zext<?>(v8787)))
  t120 = (v8839 * v8696)
  t121 = extract<127:64>((zext<?>(v8839) * zext<?>(v8696)))
  t122 = (v8858 >> (zext<64>(extract<7:0>(v8757)) & 0x3f))
  t123 = extract<63:0>(bvudiv(concat(v8867, v8841), zext<?>(v8787)))
  t124 = extract<63:0>(bvurem(concat(v8867, v8841), zext<?>(v8787)))
  t125 = (v8899 * v8878)
  t126 = extract<127:64>((zext<?>(v8899) * zext<?>(v8878)))
  t127 = extract<63:0>(bvudiv(concat(v8902, v8901), zext<?>(v8787)))
  t128 = extract<63:0>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t129 = (v8919 * v8878)
  t130 = extract<127:64>((zext<?>(v8919) * zext<?>(v8878)))
  t131 = (v8938 >> (zext<64>(extract<7:0>(v8757)) & 0x3f))
  t132 = extract<63:0>(bvudiv(concat(v8947, v8921), zext<?>(v8787)))
  t133 = extract<63:0>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t134 = zext<?>(v9022)
  t135 = zext<?>(v9794)
  t136 = zext<?>(v9797)
  t137 = zext<?>(v9805)
  t138 = zext<?>(v9808)
  t139 = (v9816 >> 0x1e)
  t140 = zext<?>(v9838)
  t141 = zext<?>(v9841)
  t142 = zext<?>(v9870)
  t143 = zext<?>(v9879)
  t144 = (v9871 << 0x1e)
  t145 = (v9809 | v9887)
  t146 = (v9901 >> 0x3c)
  t147 = concat(extract<63:8>(v9903), (extract<7:0>(v9903) + zext<?>(v9912)))
  t148 = zext<?>(v9940)
  t149 = (v9941 << 0x3c)
  t150 = (v9950 & v9894)
  t151 = (v9952 - v9959)
  t152 = (v9961 + v9943)
  t153 = (v9981 * v9918)
  t154 = (v10441 - v10080)
  t155 = (v10591 - v10080)
  t156 = (v10604 + v10571)
  t157 = (v10612 - v10631)
  t158 = (v10643 + v10635)
  t159 = (v10631 + v10080)
  t160 = (v10936 + v10013)
  t161 = (v10951 - v10943)
  t162 = (v10961 + v10953)
  t163 = (v10953 + v11092)
  t164 = (v10026 - v10943)
  t165 = (v11129 + v11120)
  t166 = (v11145 - v11114)
  t167 = (v11161 + v11153)
  t168 = (v11171 + v11114)
  t169 = (v11203 ^ v11199)
  t170 = (v11205 * v11199)
  t171 = (v11216 >> 0x3c)
  t172 = (v11225 >> 0x20)
  t173 = (v11227 >> (zext<64>(extract<7:0>(v11218)) & 0x3f))
  t174 = (v11243 ^ v11241)
  t175 = (v11245 * v11241)
  t176 = (v11256 >> 0x3c)
  t177 = (v11265 >> 0x20)
  t178 = (v11267 >> (zext<64>(extract<7:0>(v11258)) & 0x3f))
  t179 = (v11234 ^ v11212)
  t180 = (v11281 * v11199)
  t181 = (v11274 ^ v11252)
  t182 = (v11292 * v11241)
  t183 = (v11305 ^ v11303)
  t184 = (v11307 * v11303)
  t185 = (v11318 >> 0x3c)
  t186 = (v11327 >> 0x20)
  t187 = (v11329 >> (zext<64>(extract<7:0>(v11320)) & 0x3f))
  t188 = (v11336 ^ v11314)
  t189 = (v11343 * v11303)
  t190 = (v11350 ^ v11288)
  t191 = (v11363 ^ v11361)
  t192 = (v11365 * v11361)
  t193 = (v11376 >> 0x3c)
  t194 = (v11385 >> 0x20)
  t195 = (v11387 >> (zext<64>(extract<7:0>(v11378)) & 0x3f))
  t196 = (v11401 ^ v11354)
  t197 = (v11394 ^ v11372)
  t198 = (v11410 * v11361)
  t199 = (v11417 ^ v11288)
  t200 = (v11428 ^ v11421)
  t201 = (v11437 ^ v11288)
  t202 = (v11457 + v11439)
  t203 = (v11430 | v11403)
  t204 = concat(0x0, ((v11479 == 1) ? 0x1 : 0x0))
  t205 = (v11485 ^ v11483)
  t206 = (v11487 * v11483)
  t207 = (v11498 >> 0x3c)
  t208 = (v11507 >> 0x20)
  t209 = (v11509 >> (zext<64>(extract<7:0>(v11500)) & 0x3f))
  t210 = (v11516 ^ v11494)
  t211 = (v11523 * v11483)
  t212 = (v11530 ^ v11288)
  t213 = concat(0x0, ((v11556 == 1) ? 0x1 : 0x0))
  t214 = (v11564 ^ v11562)
  t215 = (v11566 * v11562)
  t216 = (v11577 >> 0x3c)
  t217 = (v11586 >> 0x20)
  t218 = (v11588 >> (zext<64>(extract<7:0>(v11579)) & 0x3f))
  t219 = zext<?>(v11602)
  t220 = (v11595 ^ v11573)
  t221 = (v11623 * v11562)
  t222 = (v11638 ^ v11634)
  t223 = (v11640 * v11634)
  t224 = (v11651 >> 0x3c)
  t225 = (v11660 >> 0x20)
  t226 = (v11662 >> (zext<64>(extract<7:0>(v11653)) & 0x3f))
  t227 = (v11669 ^ v11647)
  t228 = (v11676 * v11634)
  t229 = (v11630 ^ v11683)
  t230 = (v11694 ^ v11687)
  t231 = (v11718 ^ v11716)
  t232 = (v11720 * v11716)
  t233 = (v11731 >> 0x3c)
  t234 = (v11740 >> 0x20)
  t235 = (v11742 >> (zext<64>(extract<7:0>(v11733)) & 0x3f))
  t236 = (v11749 ^ v11727)
  t237 = (v11756 * v11716)
  t238 = (v11763 ^ v11683)
  t239 = (v11776 ^ v11774)
  t240 = (v11778 * v11774)
  t241 = (v11789 >> 0x3c)
  t242 = (v11798 >> 0x20)
  t243 = (v11800 >> (zext<64>(extract<7:0>(v11791)) & 0x3f))
  t244 = (v11814 ^ v11767)
  t245 = (v11807 ^ v11785)
  t246 = (v11836 * v11774)
  t247 = (v11843 ^ v11683)
  t248 = (v11854 ^ v11847)
  t249 = (v11459 * v11610)
  t250 = (v11904 - v11876)
  t251 = (v11918 | v11703)
  t252 = (v11920 | v11863)
  t253 = concat(0x0, ((v11932 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v11938)
  t255 = zext<?>(v11946)
  t256 = (v11914 + v11876)
  t257 = (v12044 - v12036)
  t258 = (v12054 + v12046)
  t259 = (v12056 * v11954)
  t260 = (v12074 ^ v12070)
  t261 = (v12076 * v12070)
  t262 = (v12087 >> 0x3c)
  t263 = (v12096 >> 0x20)
  t264 = (v12098 >> (zext<64>(extract<7:0>(v12089)) & 0x3f))
  t265 = (v12068 + v12036)
  t266 = (v12105 ^ v12083)
  t267 = (v12122 * v12070)
  t268 = (v12135 ^ v12133)
  t269 = (v12137 * v12133)
  t270 = (v12148 >> 0x3c)
  t271 = (v12157 >> 0x20)
  t272 = (v12159 >> (zext<64>(extract<7:0>(v12150)) & 0x3f))
  t273 = (v12166 ^ v12144)
  t274 = (v12173 * v12133)
  t275 = (v12180 ^ v12129)
  t276 = (v12191 ^ v12184)
  t277 = (v12202 ^ v12200)
  t278 = (v12204 * v12200)
  t279 = (v12215 >> 0x3c)
  t280 = (v12224 >> 0x20)
  t281 = (v12226 >> (zext<64>(extract<7:0>(v12217)) & 0x3f))
  t282 = (v12233 ^ v12211)
  t283 = (v12240 * v12200)
  t284 = (v12247 ^ v12129)
  t285 = (v12260 ^ v12258)
  t286 = (v12262 * v12258)
  t287 = (v12273 >> 0x3c)
  t288 = (v12282 >> 0x20)
  t289 = (v12284 >> (zext<64>(extract<7:0>(v12275)) & 0x3f))
  t290 = (v12298 ^ v12251)
  t291 = (v12300 | v12193)
  t292 = (v12291 ^ v12269)
  t293 = (v12314 * v12258)
  t294 = (v12321 ^ v12129)
  t295 = (v12332 ^ v12325)
  t296 = (v12365 - v12120)
  t297 = (v12334 | v12307)
  t298 = concat(0x0, ((v12404 == 1) ? 0x1 : 0x0))
  t299 = (v12410 ^ v12408)
  t300 = (v12412 * v12408)
  t301 = (v12423 >> 0x3c)
  t302 = (v12432 >> 0x20)
  t303 = (v12434 >> (zext<64>(extract<7:0>(v12425)) & 0x3f))
  t304 = zext<?>(v12448)
  t305 = (v12441 ^ v12419)
  t306 = (v12467 * v12408)
  t307 = (v12474 ^ v12129)
  t308 = (v12478 - v12120)
  t309 = (v12485 - v12388)
  t310 = (v12556 + v12506)
  t311 = (v12558 * v12449)
  t312 = (v12388 + v12711)
  t313 = (v12726 + v12493)
  t314 = (v12736 - v12728)
  t315 = (v12936 - v12120)
  t316 = (v12938 - v12388)
  t317 = (v12946 - v12711)
  t318 = (v12970 + v12962)
  t319 = (v12728 + v9717)
  t320 = (v12996 + v12988)
  t321 = (v13040 - v13042)
  t322 = (v13095 - v13088)
  t323 = (v13105 + v13097)
  t324 = (v13174 * v13107)
  t325 = (v13187 + v13181)
  t326 = (v13237 * v13239)
  t327 = (v13239 - v13245)
  t328 = (v13257 | v13259)
  t329 = (v13261 * v13247)
  t330 = (v13224 - v13245)
  t331 = (v13272 - v13268)
  t332 = (v13245 + v13268)
  t333 = (v13268 + v13290)
  t334 = (v13247 - v13302)
  t335 = (v13241 - v13294)
  t336 = (v13294 + v13290)
  t337 = (v13318 - v13290)
  t338 = (v13310 * v13139)
  t339 = (v13326 + v13336)
  t340 = (v13328 - v13336)
  t341 = (v13390 ^ v13398)
  t342 = (v13407 * v13409)
  t343 = (v13409 - v13400)
  t344 = (v13423 | v13259)
  t345 = (v13425 * v13415)
  t346 = (v13434 + v13400)
  t347 = (v13411 - v13438)
  t348 = (v13440 * v13255)
  t349 = (v13454 - v13438)
  t350 = (v13438 + v13448)
  t351 = (v13456 - v13448)
  t352 = (v13448 + v13434)
  t353 = (v13415 - v13480)
  t354 = (v13464 + v13500)
  t355 = (v13488 - v13500)
  t356 = (v13512 * v13526)
  t357 = (v13533 + v13504)
  t358 = (v13545 - v13547)
  t359 = (v13580 - v13582)
  t360 = zext<?>(v13619)
  t361 = -(v13620)
  t362 = (v13636 | v13524)
  t363 = (v13643 | v13452)
  t364 = (v13626 * v13650)
  t365 = (v13661 - v13620)
  t366 = (v13620 + v13657)
  t367 = (v13663 - v13657)
  t368 = (v13710 - v13398)
  t369 = (v13743 - v13400)
  t370 = (v13745 * v13650)
  t371 = (v13757 - v13400)
  t372 = (v13759 - v13753)
  t373 = (v13779 + v13400)
  t374 = (v13806 >> 0x1a)
  t375 = zext<?>(v13815)
  t376 = zext<?>(v13825)
  t377 = zext<?>(v13828)
  t378 = zext<?>(v13831)
  t379 = zext<?>(v13839)
  t380 = zext<?>(v13847)
  t381 = (v13823 - v12845)
  t382 = (v13870 * v13855)
  t383 = zext<?>(v13881)
  t384 = zext<?>(v13889)
  t385 = zext<?>(v13897)
  t386 = zext<?>(v13905)
  t387 = zext<?>(v13913)
  t388 = zext<?>(v13934)
  t389 = zext<?>(v13950)
  t390 = zext<?>(v13961)
  t391 = zext<?>(v13969)
  t392 = (v13990 << 0x1b)
  t393 = zext<?>(v14023)
  t394 = zext<?>(v14033)
  t395 = zext<?>(v14041)
  t396 = zext<?>(v14058)
  t397 = concat(extract<63:16>(v14059), (extract<15:0>(v14058) + zext<?>(v14093)))
  t398 = zext<?>(v14107)
  t399 = (v14108 << 0x36)
  t400 = zext<?>(v14130)
  t401 = (v14016 & v14139)
  t402 = (v14141 | v14116)
  t403 = (v14155 & v14148)
  t404 = (v14148 >> 0x23)
  t405 = (v14173 * v14171)
  t406 = extract<127:64>((zext<?>(v14173) * 0x658147c800000000))
  t407 = zext<?>(v14184)
  t408 = zext<?>(v14189)
  t409 = (v14200 * v14198)
  t410 = extract<127:64>((zext<?>(v14200) * 0x974c5d2eacb028f9))
  t411 = zext<?>(v14207)
  t412 = (v14202 + v14180)
  t413 = zext<?>(v14224)
  t414 = zext<?>(v14235)
  t415 = zext<?>(v14238)
  t416 = zext<?>(v14246)
  t417 = zext<?>(v14255)
  t418 = zext<?>(v14258)
  t419 = zext<?>(v14266)
  t420 = zext<?>(v14275)
  t421 = zext<?>(v14278)
  t422 = zext<?>(v14287)
  t423 = (v14295 >> 0x1b)
  t424 = (v14304 >> 0x1a)
  t425 = zext<?>(v14313)
  t426 = concat(0x0, ((v14330 == 1) ? 0x1 : 0x0))
  t427 = concat(0x0, (((~(v14347) & ~(v14351)) == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v14355)
  t429 = zext<?>(v14366)
  t430 = zext<?>(v14377)
  t431 = zext<?>(v14385)
  t432 = zext<?>(v14394)
  t433 = zext<?>(v14405)
  t434 = (v14395 << 0x1b)
  t435 = (v14413 | v14288)
  t436 = zext<?>(v14427)
  t437 = (v14435 >> 0x36)
  t438 = zext<?>(v14444)
  t439 = (v14216 >> 0x35)
  t440 = zext<?>(v14459)
  t441 = concat(0x0, ((v14479 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v14483)
  t443 = concat(0x0, ((v14502 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v14510)
  t445 = zext<?>(v14525)
  t446 = concat(0x0, ((v14531 == 1) ? 0x1 : 0x0))
  t447 = zext<?>(v14535)
  t448 = concat(0x0, (((~(v14552) & ~(v14556)) == 1) ? 0x1 : 0x0))
  t449 = zext<?>(v14560)
  t450 = zext<?>(v14568)
  t451 = zext<?>(v14576)
  t452 = zext<?>(v14585)
  t453 = (v14420 & v14594)
  t454 = zext<?>(v14603)
  t455 = (v14604 << 0x36)
  t456 = (v14619 + v13877)
  t457 = (v14596 - v14621)
  t458 = (v14623 + v14612)
  t459 = (v13877 + v14641)
  t460 = (v13855 - v14645)
  t461 = (v14653 * v14661)
  t462 = (v14667 - v14621)
  t463 = (v14669 - v14663)
  t464 = (v14677 - v14641)
  t465 = (v14641 + v14621)
  t466 = (v14693 + v14663)
  t467 = (v14723 + v10080)
  t468 = (v14725 * v13141)
  t469 = (v14737 - v14733)
  t470 = (v14733 + v13216)
  t471 = (v14769 | v11816)
  t472 = (v14771 | v11696)
  t473 = concat(0x0, ((v14790 == 0) ? 0x1 : 0x0))
  t474 = zext<?>(v14966)
  t475 = (v14976 | v14661)
  t476 = (v14992 | v14967)
  t477 = (v15006 * v14999)
  t478 = (v15012 + v15008)
  t479 = (v15014 * v10082)
  t480 = (v15066 * v15074)
  t481 = (v15082 - v15076)
  t482 = (v15100 + v15098)
  t483 = (v15076 + v15060)
  t484 = (v15118 + v15110)
  t485 = (v15153 - v15155)
  t486 = (v15165 + v15157)
  t487 = (v15175 + v15155)
  t488 = (v15187 - v15179)
  t489 = (v15197 + v15189)
  t490 = (v15199 * v15074)
  t491 = (v15209 - v15179)
  t492 = (v15220 - v15216)
  t493 = (v15230 - v15228)
  t494 = (v15246 + v15238)
  t495 = (v15179 + v15228)
  t496 = (v15256 + v15216)
  t497 = (v15272 + v15264)
  t498 = (v15358 * v15360)
  t499 = (v15366 * v15360)
  t500 = (v15372 + v15368)
  t501 = (v15368 - v15382)
  t502 = (v15394 + v15386)
  t503 = (v15396 * v15074)
  t504 = (v15386 - v15404)
  t505 = (v15416 + v15408)
  t506 = (v15408 - v15426)
  t507 = (v15438 + v15430)
  t508 = (v15440 * v14990)
  t509 = (v15430 - v15448)
  t510 = (v15460 + v15452)
  t511 = (v15362 + v15327)
  t512 = (v15474 + v15382)
  t513 = (v15482 + v15404)
  t514 = (v15490 + v15426)
  t515 = (v15498 + v15448)
  t516 = (v15522 + v15514)
  t517 = (v15524 + v14812)
  t518 = extract<63:56>(v2059)
  t519 = extract<55:48>(v2059)
  t520 = extract<47:40>(v2059)
  t521 = extract<39:32>(v2059)
  t522 = extract<31:24>(v2059)
  t523 = extract<23:16>(v2059)
  t524 = extract<15:8>(v2059)
  t525 = extract<63:56>(v2050)
  t526 = extract<55:48>(v2050)
  t527 = extract<47:40>(v2050)
  t528 = extract<39:32>(v2050)
  t529 = extract<31:24>(v2050)
  t530 = extract<23:16>(v2050)
  t531 = extract<15:8>(v2050)
  t532 = extract<63:56>(v2056)
  t533 = extract<55:48>(v2056)
  t534 = extract<47:40>(v2056)
  t535 = extract<39:32>(v2056)
  t536 = extract<31:24>(v2056)
  t537 = extract<23:16>(v2056)
  t538 = extract<15:8>(v2056)
  t539 = extract<63:56>(v2048)
  t540 = extract<55:48>(v2048)
  t541 = extract<47:40>(v2048)
  t542 = extract<39:32>(v2048)
  t543 = extract<31:24>(v2048)
  t544 = extract<23:16>(v2048)
  t545 = extract<15:8>(v2048)
  t546 = extract<63:56>(v2049)
  t547 = extract<55:48>(v2049)
  t548 = extract<47:40>(v2049)
  t549 = extract<39:32>(v2049)
  t550 = extract<31:24>(v2049)
  t551 = extract<23:16>(v2049)
  t552 = extract<15:8>(v2049)
  t553 = extract<63:56>(v2055)
  t554 = extract<55:48>(v2055)
  t555 = extract<47:40>(v2055)
  t556 = extract<39:32>(v2055)
  t557 = extract<31:24>(v2055)
  t558 = extract<23:16>(v2055)
  t559 = extract<15:8>(v2055)
  t560 = extract<63:56>(v2054)
  t561 = extract<55:48>(v2054)
  t562 = extract<47:40>(v2054)
  t563 = extract<39:32>(v2054)
  t564 = extract<31:24>(v2054)
  t565 = extract<23:16>(v2054)
  t566 = extract<15:8>(v2054)
  t567 = extract<63:56>(v2051)
  t568 = extract<55:48>(v2051)
  t569 = extract<47:40>(v2051)
  t570 = extract<39:32>(v2051)
  t571 = extract<31:24>(v2051)
  t572 = extract<23:16>(v2051)
  t573 = extract<15:8>(v2051)
  t574 = extract<63:56>(v2247)
  t575 = extract<55:48>(v2247)
  t576 = extract<47:40>(v2247)
  t577 = extract<39:32>(v2247)
  t578 = extract<31:24>(v2247)
  t579 = extract<23:16>(v2247)
  t580 = extract<15:8>(v2247)
  t581 = extract<63:56>(v2058)
  t582 = extract<55:48>(v2058)
  t583 = extract<47:40>(v2058)
  t584 = extract<39:32>(v2058)
  t585 = extract<31:24>(v2058)
  t586 = extract<23:16>(v2058)
  t587 = extract<15:8>(v2058)
  t588 = extract<63:56>(v2053)
  t589 = extract<55:48>(v2053)
  t590 = extract<47:40>(v2053)
  t591 = extract<39:32>(v2053)
  t592 = extract<31:24>(v2053)
  t593 = extract<23:16>(v2053)
  t594 = extract<15:8>(v2053)
  t595 = extract<63:56>(v2057)
  t596 = extract<55:48>(v2057)
  t597 = extract<47:40>(v2057)
  t598 = extract<39:32>(v2057)
  t599 = extract<31:24>(v2057)
  t600 = extract<23:16>(v2057)
  t601 = extract<15:8>(v2057)
  t602 = extract<63:56>(v2807)
  t603 = extract<55:48>(v2807)
  t604 = extract<47:40>(v2807)
  t605 = extract<39:32>(v2807)
  t606 = extract<31:24>(v2807)
  t607 = extract<23:16>(v2807)
  t608 = extract<15:8>(v2807)
  t609 = extract<63:56>(v2854)
  t610 = extract<55:48>(v2854)
  t611 = extract<47:40>(v2854)
  t612 = extract<39:32>(v2854)
  t613 = extract<31:24>(v2854)
  t614 = extract<23:16>(v2854)
  t615 = extract<15:8>(v2854)
  t616 = extract<31:0>(v2805)
  t617 = (v2869 & 0x3fffffff)
  t618 = extract<31:0>((0x8 + v2805))
  t619 = (v2880 & 0x3fffffff)
  t620 = extract<63:56>(v2805)
  t621 = extract<55:48>(v2805)
  t622 = extract<47:40>(v2805)
  t623 = extract<39:32>(v2805)
  t624 = extract<31:24>(v2805)
  t625 = extract<23:16>(v2805)
  t626 = extract<15:8>(v2805)
  t627 = extract<31:0>(v2906)
  t628 = (v2913 & 0x3fffffff)
  t629 = (v2883 - v2872)
  t630 = extract<63:56>(v2932)
  t631 = extract<55:48>(v2932)
  t632 = extract<47:40>(v2932)
  t633 = extract<39:32>(v2932)
  t634 = extract<31:24>(v2932)
  t635 = extract<23:16>(v2932)
  t636 = extract<15:8>(v2932)
  t637 = (extract<31:0>(v2906) + zext<?>(v2926))
  t638 = (0x3fffffff & v2945)
  t639 = (v2954 - v2916)
  t640 = (extract<7:0>(v2978) + zext<?>(v2987))
  t641 = zext<?>(v3014)
  t642 = extract<63:56>(v3075)
  t643 = extract<55:48>(v3075)
  t644 = extract<47:40>(v3075)
  t645 = extract<39:32>(v3075)
  t646 = extract<31:24>(v3075)
  t647 = extract<23:16>(v3075)
  t648 = extract<15:8>(v3075)
  t649 = extract<63:56>(v3088)
  t650 = extract<55:48>(v3088)
  t651 = extract<47:40>(v3088)
  t652 = extract<39:32>(v3088)
  t653 = extract<31:24>(v3088)
  t654 = extract<23:16>(v3088)
  t655 = extract<15:8>(v3088)
  t656 = extract<63:56>(v3103)
  t657 = extract<55:48>(v3103)
  t658 = extract<47:40>(v3103)
  t659 = extract<39:32>(v3103)
  t660 = extract<31:24>(v3103)
  t661 = extract<23:16>(v3103)
  t662 = extract<15:8>(v3103)
  t663 = extract<63:56>(v3129)
  t664 = extract<55:48>(v3129)
  t665 = extract<47:40>(v3129)
  t666 = extract<39:32>(v3129)
  t667 = extract<31:24>(v3129)
  t668 = extract<23:16>(v3129)
  t669 = extract<15:8>(v3129)
  t670 = extract<63:56>(v3142)
  t671 = extract<55:48>(v3142)
  t672 = extract<47:40>(v3142)
  t673 = extract<39:32>(v3142)
  t674 = extract<31:24>(v3142)
  t675 = extract<23:16>(v3142)
  t676 = extract<15:8>(v3142)
  t677 = extract<63:56>(v3155)
  t678 = extract<55:48>(v3155)
  t679 = extract<47:40>(v3155)
  t680 = extract<39:32>(v3155)
  t681 = extract<31:24>(v3155)
  t682 = extract<23:16>(v3155)
  t683 = extract<15:8>(v3155)
  t684 = extract<63:56>(v6136)
  t685 = extract<55:48>(v6136)
  t686 = extract<47:40>(v6136)
  t687 = extract<39:32>(v6136)
  t688 = extract<31:24>(v6136)
  t689 = extract<23:16>(v6136)
  t690 = extract<15:8>(v6136)
  t691 = extract<63:56>(v6266)
  t692 = extract<55:48>(v6266)
  t693 = extract<47:40>(v6266)
  t694 = extract<39:32>(v6266)
  t695 = extract<31:24>(v6266)
  t696 = extract<23:16>(v6266)
  t697 = extract<15:8>(v6266)
  t698 = extract<63:56>(v6431)
  t699 = extract<55:48>(v6431)
  t700 = extract<47:40>(v6431)
  t701 = extract<39:32>(v6431)
  t702 = extract<31:24>(v6431)
  t703 = extract<23:16>(v6431)
  t704 = extract<15:8>(v6431)
  t705 = extract<63:56>(v6632)
  t706 = extract<55:48>(v6632)
  t707 = extract<47:40>(v6632)
  t708 = extract<39:32>(v6632)
  t709 = extract<31:24>(v6632)
  t710 = extract<23:16>(v6632)
  t711 = extract<15:8>(v6632)
  t712 = extract<63:56>(v6669)
  t713 = extract<55:48>(v6669)
  t714 = extract<47:40>(v6669)
  t715 = extract<39:32>(v6669)
  t716 = extract<31:24>(v6669)
  t717 = extract<23:16>(v6669)
  t718 = extract<15:8>(v6669)
  t719 = extract<63:56>(v6794)
  t720 = extract<55:48>(v6794)
  t721 = extract<47:40>(v6794)
  t722 = extract<39:32>(v6794)
  t723 = extract<31:24>(v6794)
  t724 = extract<23:16>(v6794)
  t725 = extract<15:8>(v6794)
  t726 = extract<63:56>(v6857)
  t727 = extract<55:48>(v6857)
  t728 = extract<47:40>(v6857)
  t729 = extract<39:32>(v6857)
  t730 = extract<31:24>(v6857)
  t731 = extract<23:16>(v6857)
  t732 = extract<15:8>(v6857)
  t733 = extract<63:56>(v7842)
  t734 = extract<55:48>(v7842)
  t735 = extract<47:40>(v7842)
  t736 = extract<39:32>(v7842)
  t737 = extract<31:24>(v7842)
  t738 = extract<23:16>(v7842)
  t739 = extract<15:8>(v7842)
  t740 = extract<63:56>(v7855)
  t741 = extract<55:48>(v7855)
  t742 = extract<47:40>(v7855)
  t743 = extract<39:32>(v7855)
  t744 = extract<31:24>(v7855)
  t745 = extract<23:16>(v7855)
  t746 = extract<15:8>(v7855)
  t747 = extract<63:56>(v7868)
  t748 = extract<55:48>(v7868)
  t749 = extract<47:40>(v7868)
  t750 = extract<39:32>(v7868)
  t751 = extract<31:24>(v7868)
  t752 = extract<23:16>(v7868)
  t753 = extract<15:8>(v7868)
  t754 = extract<63:56>(v6608)
  t755 = extract<55:48>(v6608)
  t756 = extract<47:40>(v6608)
  t757 = extract<39:32>(v6608)
  t758 = extract<31:24>(v6608)
  t759 = extract<23:16>(v6608)
  t760 = extract<15:8>(v6608)
  t761 = extract<63:56>(v7892)
  t762 = extract<55:48>(v7892)
  t763 = extract<47:40>(v7892)
  t764 = extract<39:32>(v7892)
  t765 = extract<31:24>(v7892)
  t766 = extract<23:16>(v7892)
  t767 = extract<15:8>(v7892)
  t768 = extract<63:56>(v7905)
  t769 = extract<55:48>(v7905)
  t770 = extract<47:40>(v7905)
  t771 = extract<39:32>(v7905)
  t772 = extract<31:24>(v7905)
  t773 = extract<23:16>(v7905)
  t774 = extract<15:8>(v7905)
  t775 = extract<63:56>(v7931)
  t776 = extract<55:48>(v7931)
  t777 = extract<47:40>(v7931)
  t778 = extract<39:32>(v7931)
  t779 = extract<31:24>(v7931)
  t780 = extract<23:16>(v7931)
  t781 = extract<15:8>(v7931)
  t782 = extract<63:56>(v7944)
  t783 = extract<55:48>(v7944)
  t784 = extract<47:40>(v7944)
  t785 = extract<39:32>(v7944)
  t786 = extract<31:24>(v7944)
  t787 = extract<23:16>(v7944)
  t788 = extract<15:8>(v7944)
  t789 = extract<63:56>(v7784)
  t790 = extract<55:48>(v7784)
  t791 = extract<47:40>(v7784)
  t792 = extract<39:32>(v7784)
  t793 = extract<31:24>(v7784)
  t794 = extract<23:16>(v7784)
  t795 = extract<15:8>(v7784)
  t796 = extract<63:56>(v8624)
  t797 = extract<55:48>(v8624)
  t798 = extract<47:40>(v8624)
  t799 = extract<39:32>(v8624)
  t800 = extract<31:24>(v8624)
  t801 = extract<23:16>(v8624)
  t802 = extract<15:8>(v8624)
  t803 = extract<63:56>(v8582)
  t804 = extract<55:48>(v8582)
  t805 = extract<47:40>(v8582)
  t806 = extract<39:32>(v8582)
  t807 = extract<31:24>(v8582)
  t808 = extract<23:16>(v8582)
  t809 = extract<15:8>(v8582)
  t810 = extract<63:56>(v8616)
  t811 = extract<55:48>(v8616)
  t812 = extract<47:40>(v8616)
  t813 = extract<39:32>(v8616)
  t814 = extract<31:24>(v8616)
  t815 = extract<23:16>(v8616)
  t816 = extract<15:8>(v8616)
  t817 = (v8772 & v8757)
  t818 = (v8772 - v8802)
  t819 = (v8888 & v8757)
  t820 = (v8888 - v8802)
  t821 = extract<63:56>(v8976)
  t822 = extract<55:48>(v8976)
  t823 = extract<47:40>(v8976)
  t824 = extract<39:32>(v8976)
  t825 = extract<31:24>(v8976)
  t826 = extract<23:16>(v8976)
  t827 = extract<15:8>(v8976)
  t828 = extract<63:56>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t829 = extract<55:48>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t830 = extract<47:40>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t831 = extract<39:32>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t832 = extract<31:24>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t833 = extract<23:16>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t834 = extract<15:8>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t835 = extract<63:56>(zext<?>(v9022))
  t836 = extract<55:48>(zext<?>(v9022))
  t837 = extract<47:40>(zext<?>(v9022))
  t838 = extract<39:32>(zext<?>(v9022))
  t839 = extract<31:24>(zext<?>(v9022))
  t840 = extract<23:16>(zext<?>(v9022))
  t841 = extract<15:8>(v9022)
  t842 = extract<63:56>(v9034)
  t843 = extract<55:48>(v9034)
  t844 = extract<47:40>(v9034)
  t845 = extract<39:32>(v9034)
  t846 = extract<31:24>(v9034)
  t847 = extract<23:16>(v9034)
  t848 = extract<63:56>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t849 = extract<55:48>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t850 = extract<47:40>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t851 = extract<39:32>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t852 = extract<31:24>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t853 = extract<23:16>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t854 = extract<15:8>(bvurem(concat(v8947, v8921), zext<?>(v8787)))
  t855 = extract<63:56>(v8973)
  t856 = extract<55:48>(v8973)
  t857 = extract<47:40>(v8973)
  t858 = extract<39:32>(v8973)
  t859 = extract<31:24>(v8973)
  t860 = extract<23:16>(v8973)
  t861 = extract<15:8>(v8973)
  t862 = extract<63:56>(v8757)
  t863 = extract<55:48>(v8757)
  t864 = extract<47:40>(v8757)
  t865 = extract<39:32>(v8757)
  t866 = extract<31:24>(v8757)
  t867 = extract<23:16>(v8757)
  t868 = extract<15:8>(v8757)
  t869 = extract<63:56>(v8787)
  t870 = extract<55:48>(v8787)
  t871 = extract<47:40>(v8787)
  t872 = extract<39:32>(v8787)
  t873 = extract<31:24>(v8787)
  t874 = extract<23:16>(v8787)
  t875 = extract<15:8>(v8787)
  t876 = extract<63:56>(v8604)
  t877 = extract<55:48>(v8604)
  t878 = extract<47:40>(v8604)
  t879 = extract<39:32>(v8604)
  t880 = extract<31:24>(v8604)
  t881 = extract<23:16>(v8604)
  t882 = extract<15:8>(v8604)
  t883 = extract<63:56>(v8608)
  t884 = extract<55:48>(v8608)
  t885 = extract<47:40>(v8608)
  t886 = extract<39:32>(v8608)
  t887 = extract<31:24>(v8608)
  t888 = extract<23:16>(v8608)
  t889 = extract<15:8>(v8608)
  t890 = extract<63:56>(v9172)
  t891 = extract<55:48>(v9172)
  t892 = extract<47:40>(v9172)
  t893 = extract<39:32>(v9172)
  t894 = extract<31:24>(v9172)
  t895 = extract<23:16>(v9172)
  t896 = extract<15:8>(v9172)
  t897 = extract<63:56>(v8979)
  t898 = extract<55:48>(v8979)
  t899 = extract<47:40>(v8979)
  t900 = extract<39:32>(v8979)
  t901 = extract<31:24>(v8979)
  t902 = extract<23:16>(v8979)
  t903 = extract<15:8>(v8979)
  t904 = extract<63:56>(v8628)
  t905 = extract<55:48>(v8628)
  t906 = extract<47:40>(v8628)
  t907 = extract<39:32>(v8628)
  t908 = extract<31:24>(v8628)
  t909 = extract<23:16>(v8628)
  t910 = extract<15:8>(v8628)
  t911 = extract<63:56>(v8638)
  t912 = extract<55:48>(v8638)
  t913 = extract<47:40>(v8638)
  t914 = extract<39:32>(v8638)
  t915 = extract<31:24>(v8638)
  t916 = extract<23:16>(v8638)
  t917 = extract<15:8>(v8638)
  t918 = extract<63:56>(v8968)
  t919 = extract<55:48>(v8968)
  t920 = extract<47:40>(v8968)
  t921 = extract<39:32>(v8968)
  t922 = extract<31:24>(v8968)
  t923 = extract<23:16>(v8968)
  t924 = extract<15:8>(v8968)
  t925 = extract<63:56>(v9779)
  t926 = extract<55:48>(v9779)
  t927 = extract<47:40>(v9779)
  t928 = extract<39:32>(v9779)
  t929 = extract<31:24>(v9779)
  t930 = extract<23:16>(v9779)
  t931 = extract<15:8>(v9779)
  t932 = extract<31:0>(v9730)
  t933 = (v9794 & 0x3fffffff)
  t934 = extract<31:0>((0x8 + v9730))
  t935 = (v9805 & 0x3fffffff)
  t936 = extract<63:56>(v9730)
  t937 = extract<55:48>(v9730)
  t938 = extract<47:40>(v9730)
  t939 = extract<39:32>(v9730)
  t940 = extract<31:24>(v9730)
  t941 = extract<23:16>(v9730)
  t942 = extract<15:8>(v9730)
  t943 = extract<31:0>(v9831)
  t944 = (v9838 & 0x3fffffff)
  t945 = (v9808 - v9797)
  t946 = (extract<31:0>(v9831) + zext<?>(v9851))
  t947 = (0x3fffffff & v9870)
  t948 = (v9879 - v9841)
  t949 = (extract<7:0>(v9903) + zext<?>(v9912))
  t950 = zext<?>(v9939)
  t951 = extract<63:56>(v9983)
  t952 = extract<55:48>(v9983)
  t953 = extract<47:40>(v9983)
  t954 = extract<39:32>(v9983)
  t955 = extract<31:24>(v9983)
  t956 = extract<23:16>(v9983)
  t957 = extract<15:8>(v9983)
  t958 = extract<63:56>(v10000)
  t959 = extract<55:48>(v10000)
  t960 = extract<47:40>(v10000)
  t961 = extract<39:32>(v10000)
  t962 = extract<31:24>(v10000)
  t963 = extract<23:16>(v10000)
  t964 = extract<15:8>(v10000)
  t965 = extract<63:56>(v10013)
  t966 = extract<55:48>(v10013)
  t967 = extract<47:40>(v10013)
  t968 = extract<39:32>(v10013)
  t969 = extract<31:24>(v10013)
  t970 = extract<23:16>(v10013)
  t971 = extract<15:8>(v10013)
  t972 = extract<63:56>(v10028)
  t973 = extract<55:48>(v10028)
  t974 = extract<47:40>(v10028)
  t975 = extract<39:32>(v10028)
  t976 = extract<31:24>(v10028)
  t977 = extract<23:16>(v10028)
  t978 = extract<15:8>(v10028)
  t979 = extract<63:56>(v10054)
  t980 = extract<55:48>(v10054)
  t981 = extract<47:40>(v10054)
  t982 = extract<39:32>(v10054)
  t983 = extract<31:24>(v10054)
  t984 = extract<23:16>(v10054)
  t985 = extract<15:8>(v10054)
  t986 = extract<63:56>(v10067)
  t987 = extract<55:48>(v10067)
  t988 = extract<47:40>(v10067)
  t989 = extract<39:32>(v10067)
  t990 = extract<31:24>(v10067)
  t991 = extract<23:16>(v10067)
  t992 = extract<15:8>(v10067)
  t993 = extract<63:56>(v10082)
  t994 = extract<55:48>(v10082)
  t995 = extract<47:40>(v10082)
  t996 = extract<39:32>(v10082)
  t997 = extract<31:24>(v10082)
  t998 = extract<23:16>(v10082)
  t999 = extract<15:8>(v10082)
  t1000 = extract<63:56>(v10080)
  t1001 = extract<55:48>(v10080)
  t1002 = extract<47:40>(v10080)
  t1003 = extract<39:32>(v10080)
  t1004 = extract<31:24>(v10080)
  t1005 = extract<23:16>(v10080)
  t1006 = extract<15:8>(v10080)
  t1007 = extract<63:56>(v11439)
  t1008 = extract<55:48>(v11439)
  t1009 = extract<47:40>(v11439)
  t1010 = extract<39:32>(v11439)
  t1011 = extract<31:24>(v11439)
  t1012 = extract<23:16>(v11439)
  t1013 = extract<15:8>(v11439)
  t1014 = (v11534 - v11541)
  t1015 = (extract<31:0>(v11560) & extract<31:0>(v11481))
  t1016 = extract<63:56>(v11603)
  t1017 = extract<55:48>(v11603)
  t1018 = extract<47:40>(v11603)
  t1019 = extract<39:32>(v11603)
  t1020 = extract<31:24>(v11602)
  t1021 = extract<23:16>(v11602)
  t1022 = extract<15:8>(v11602)
  t1023 = extract<63:56>(v11696)
  t1024 = extract<55:48>(v11696)
  t1025 = extract<47:40>(v11696)
  t1026 = extract<39:32>(v11696)
  t1027 = extract<31:24>(v11696)
  t1028 = extract<23:16>(v11696)
  t1029 = extract<15:8>(v11696)
  t1030 = extract<63:56>(v11816)
  t1031 = extract<55:48>(v11816)
  t1032 = extract<47:40>(v11816)
  t1033 = extract<39:32>(v11816)
  t1034 = extract<31:24>(v11816)
  t1035 = extract<23:16>(v11816)
  t1036 = extract<15:8>(v11816)
  t1037 = extract<63:56>(v11856)
  t1038 = extract<55:48>(v11856)
  t1039 = extract<47:40>(v11856)
  t1040 = extract<39:32>(v11856)
  t1041 = extract<31:24>(v11856)
  t1042 = extract<23:16>(v11856)
  t1043 = extract<15:8>(v11856)
  t1044 = extract<31:0>(v11936)
  t1045 = (v11938 & 0x1)
  t1046 = extract<63:56>(v11947)
  t1047 = extract<55:48>(v11947)
  t1048 = extract<47:40>(v11947)
  t1049 = extract<39:32>(v11947)
  t1050 = extract<31:24>(v11946)
  t1051 = extract<23:16>(v11946)
  t1052 = extract<15:8>(v11946)
  t1053 = (0x1 & extract<31:0>(v12406))
  t1054 = extract<63:56>(v12449)
  t1055 = extract<55:48>(v12449)
  t1056 = extract<47:40>(v12449)
  t1057 = extract<39:32>(v12449)
  t1058 = extract<31:24>(v12448)
  t1059 = extract<23:16>(v12448)
  t1060 = extract<15:8>(v12448)
  t1061 = extract<63:56>(v12120)
  t1062 = extract<55:48>(v12120)
  t1063 = extract<47:40>(v12120)
  t1064 = extract<39:32>(v12120)
  t1065 = extract<31:24>(v12120)
  t1066 = extract<23:16>(v12120)
  t1067 = extract<15:8>(v12120)
  t1068 = extract<63:56>(v13021)
  t1069 = extract<55:48>(v13021)
  t1070 = extract<47:40>(v13021)
  t1071 = extract<39:32>(v13021)
  t1072 = extract<31:24>(v13021)
  t1073 = extract<23:16>(v13021)
  t1074 = extract<15:8>(v13021)
  t1075 = extract<63:56>(v13065)
  t1076 = extract<55:48>(v13065)
  t1077 = extract<47:40>(v13065)
  t1078 = extract<39:32>(v13065)
  t1079 = extract<31:24>(v13065)
  t1080 = extract<23:16>(v13065)
  t1081 = extract<15:8>(v13065)
  t1082 = extract<63:56>(v13141)
  t1083 = extract<55:48>(v13141)
  t1084 = extract<47:40>(v13141)
  t1085 = extract<39:32>(v13141)
  t1086 = extract<63:56>(v13195)
  t1087 = extract<55:48>(v13195)
  t1088 = extract<47:40>(v13195)
  t1089 = extract<39:32>(v13195)
  t1090 = extract<31:24>(v13195)
  t1091 = extract<23:16>(v13195)
  t1092 = extract<15:8>(v13195)
  t1093 = extract<63:56>(v13360)
  t1094 = extract<55:48>(v13360)
  t1095 = extract<47:40>(v13360)
  t1096 = extract<39:32>(v13360)
  t1097 = extract<31:24>(v13360)
  t1098 = extract<23:16>(v13360)
  t1099 = extract<15:8>(v13360)
  t1100 = extract<63:56>(v13561)
  t1101 = extract<55:48>(v13561)
  t1102 = extract<47:40>(v13561)
  t1103 = extract<39:32>(v13561)
  t1104 = extract<31:24>(v13561)
  t1105 = extract<23:16>(v13561)
  t1106 = extract<15:8>(v13561)
  t1107 = extract<63:56>(v13598)
  t1108 = extract<55:48>(v13598)
  t1109 = extract<47:40>(v13598)
  t1110 = extract<39:32>(v13598)
  t1111 = extract<31:24>(v13598)
  t1112 = extract<23:16>(v13598)
  t1113 = extract<15:8>(v13598)
  t1114 = extract<31:0>(bvurem(concat(v8902, v8901), zext<?>(v8787)))
  t1115 = extract<63:56>(v13691)
  t1116 = extract<55:48>(v13691)
  t1117 = extract<47:40>(v13691)
  t1118 = extract<39:32>(v13691)
  t1119 = extract<31:24>(v13691)
  t1120 = extract<23:16>(v13691)
  t1121 = extract<15:8>(v13691)
  t1122 = extract<63:56>(v13724)
  t1123 = extract<55:48>(v13724)
  t1124 = extract<47:40>(v13724)
  t1125 = extract<39:32>(v13724)
  t1126 = extract<31:24>(v13724)
  t1127 = extract<23:16>(v13724)
  t1128 = extract<15:8>(v13724)
  t1129 = extract<63:56>(v13787)
  t1130 = extract<55:48>(v13787)
  t1131 = extract<47:40>(v13787)
  t1132 = extract<39:32>(v13787)
  t1133 = extract<31:24>(v13787)
  t1134 = extract<23:16>(v13787)
  t1135 = extract<15:8>(v13787)
  t1136 = (extract<31:0>(v13808) << 0x6)
  t1137 = (extract<31:0>(bvurem(concat(v8902, v8901), zext<?>(v8787))) >> 0x14)
  t1138 = (v13831 & 0x3f)
  t1139 = (v13839 | v13815)
  t1140 = (v13825 & 0x1fff)
  t1141 = (v13881 << 0x6)
  t1142 = (v13828 << 0x6)
  t1143 = (v13897 & 0x3f80000)
  t1144 = (v13905 | v13889)
  t1145 = (v13913 >> 0x1)
  t1146 = (v13913 - v13889)
  t1147 = (v13847 + zext<?>(v13944))
  t1148 = (v13950 << 0x19)
  t1149 = (v13961 | v13934)
  t1150 = (v13969 & 0x7ffffe0)
  t1151 = (v13969 & 0x7ffffff)
  t1152 = (v13950 >> 0x2)
  t1153 = (v14033 - v14023)
  t1154 = extract<31:0>(v14099)
  t1155 = -(extract<31:0>(v14016))
  t1156 = (extract<31:0>(v14164) * 0x35)
  t1157 = (extract<95:64>((zext<?>(v14173) * 0x658147c800000000)) + v14184)
  t1158 = (v14130 + extract<95:64>((zext<?>(v14200) * 0x974c5d2eacb028f9)))
  t1159 = ((v14207 + v14189) + zext<?>(v14218))
  t1160 = extract<31:0>(v14216)
  t1161 = (v14235 & 0xa94d2b)
  t1162 = (v14238 + v14238)
  t1163 = extract<31:0>((v14216 + v14233))
  t1164 = (v14255 & 0x7ffffff)
  t1165 = -(v14246)
  t1166 = extract<31:0>((v14216 + v14267))
  t1167 = (v14275 + 0xa94d2b)
  t1168 = (v14278 & 0x7ffffff)
  t1169 = (extract<31:0>(v14306) & 0x3aca34)
  t1170 = (v14258 - 0xa94d2b)
  t1171 = (v14287 - v14258)
  t1172 = (extract<31:0>(v14297) + extract<31:0>(v14336))
  t1173 = (0x1d651a + v14355)
  t1174 = (v14366 & 0x7ffffff)
  t1175 = (v14366 - v14313)
  t1176 = (v14385 - extract<31:0>(v14353))
  t1177 = (v14394 & 0x7ffffff)
  t1178 = (v14224 << 0xa)
  t1179 = (extract<31:0>(v14437) | v14427)
  t1180 = (extract<31:0>(v14452) & 0x11e)
  t1181 = (v14355 & 0x7ffffff)
  t1182 = (extract<31:0>(v14481) & extract<31:0>(v14336))
  t1183 = (v14377 - 0x1d651a)
  t1184 = (extract<31:0>(v14508) | v14483)
  t1185 = (v14313 | extract<31:0>(v14353))
  t1186 = (extract<31:0>(v14533) & extract<31:0>(v14353))
  t1187 = (v14405 - v14377)
  t1188 = (extract<31:0>(v14558) | v14535)
  t1189 = (v14560 | v14459)
  t1190 = (v14510 + v14444)
  t1191 = (v14576 - v14568)
  t1192 = (v14585 + 0x28f)
  t1193 = extract<63:56>(v14812)
  t1194 = extract<55:48>(v14812)
  t1195 = extract<47:40>(v14812)
  t1196 = extract<39:32>(v14812)
  t1197 = extract<31:24>(v14812)
  t1198 = extract<23:16>(v14812)
  t1199 = extract<15:8>(v14812)
  t1200 = extract<63:56>(v14825)
  t1201 = extract<55:48>(v14825)
  t1202 = extract<47:40>(v14825)
  t1203 = extract<39:32>(v14825)
  t1204 = extract<31:24>(v14825)
  t1205 = extract<23:16>(v14825)
  t1206 = extract<15:8>(v14825)
  t1207 = extract<63:56>(v14838)
  t1208 = extract<55:48>(v14838)
  t1209 = extract<47:40>(v14838)
  t1210 = extract<39:32>(v14838)
  t1211 = extract<31:24>(v14838)
  t1212 = extract<23:16>(v14838)
  t1213 = extract<15:8>(v14838)
  t1214 = extract<63:56>(v14851)
  t1215 = extract<55:48>(v14851)
  t1216 = extract<47:40>(v14851)
  t1217 = extract<39:32>(v14851)
  t1218 = extract<31:24>(v14851)
  t1219 = extract<23:16>(v14851)
  t1220 = extract<15:8>(v14851)
  t1221 = extract<63:56>(v13537)
  t1222 = extract<55:48>(v13537)
  t1223 = extract<47:40>(v13537)
  t1224 = extract<39:32>(v13537)
  t1225 = extract<31:24>(v13537)
  t1226 = extract<23:16>(v13537)
  t1227 = extract<15:8>(v13537)
  t1228 = extract<63:56>(v14875)
  t1229 = extract<55:48>(v14875)
  t1230 = extract<47:40>(v14875)
  t1231 = extract<39:32>(v14875)
  t1232 = extract<31:24>(v14875)
  t1233 = extract<23:16>(v14875)
  t1234 = extract<15:8>(v14875)
  t1235 = extract<63:56>(v14888)
  t1236 = extract<55:48>(v14888)
  t1237 = extract<47:40>(v14888)
  t1238 = extract<39:32>(v14888)
  t1239 = extract<31:24>(v14888)
  t1240 = extract<23:16>(v14888)
  t1241 = extract<15:8>(v14888)
  t1242 = extract<63:56>(v14901)
  t1243 = extract<55:48>(v14901)
  t1244 = extract<47:40>(v14901)
  t1245 = extract<39:32>(v14901)
  t1246 = extract<31:24>(v14901)
  t1247 = extract<23:16>(v14901)
  t1248 = extract<15:8>(v14901)
  t1249 = extract<63:56>(v14914)
  t1250 = extract<55:48>(v14914)
  t1251 = extract<47:40>(v14914)
  t1252 = extract<39:32>(v14914)
  t1253 = extract<31:24>(v14914)
  t1254 = extract<23:16>(v14914)
  t1255 = extract<15:8>(v14914)
  t1256 = extract<63:56>(v14927)
  t1257 = extract<55:48>(v14927)
  t1258 = extract<47:40>(v14927)
  t1259 = extract<39:32>(v14927)
  t1260 = extract<31:24>(v14927)
  t1261 = extract<23:16>(v14927)
  t1262 = extract<15:8>(v14927)
  t1263 = extract<63:56>(v14715)
  t1264 = extract<55:48>(v14715)
  t1265 = extract<47:40>(v14715)
  t1266 = extract<39:32>(v14715)
  t1267 = extract<31:24>(v14715)
  t1268 = extract<23:16>(v14715)
  t1269 = extract<15:8>(v14715)
  t1270 = extract<63:56>(v14767)
  t1271 = extract<55:48>(v14767)
  t1272 = extract<47:40>(v14767)
  t1273 = extract<39:32>(v14767)
  t1274 = extract<31:24>(v14767)
  t1275 = extract<23:16>(v14767)
  t1276 = extract<15:8>(v14767)
  t1277 = (extract<31:0>(v14792) & 0x1)
  t1278 = extract<63:56>(v15022)
  t1279 = extract<55:48>(v15022)
  t1280 = extract<47:40>(v15022)
  t1281 = extract<39:32>(v15022)
  t1282 = extract<31:24>(v15022)
  t1283 = extract<23:16>(v15022)
  t1284 = extract<15:8>(v15022)
  t1285 = extract<63:56>(v15132)
  t1286 = extract<55:48>(v15132)
  t1287 = extract<47:40>(v15132)
  t1288 = extract<39:32>(v15132)
  t1289 = extract<31:24>(v15132)
  t1290 = extract<23:16>(v15132)
  t1291 = extract<15:8>(v15132)
  t1292 = extract<63:56>(v15286)
  t1293 = extract<55:48>(v15286)
  t1294 = extract<47:40>(v15286)
  t1295 = extract<39:32>(v15286)
  t1296 = extract<31:24>(v15286)
  t1297 = extract<23:16>(v15286)
  t1298 = extract<15:8>(v15286)
  t1299 = extract<7:0>(v15620)
  t1300 = (0x2 * extract<7:0>(v15620))
  t1301 = (0x3 * extract<7:0>(v15620))
  t1302 = (0x4 * extract<7:0>(v15620))
  t1303 = (0x5 * extract<7:0>(v15620))
  t1304 = (0x6 * extract<7:0>(v15620))
  t1305 = (0x7 * extract<7:0>(v15620))
  t1306 = (0x8 * extract<7:0>(v15620))
  t1307 = (0x9 * extract<7:0>(v15620))
  t1308 = (0xa * extract<7:0>(v15620))
  t1309 = (0xb * extract<7:0>(v15620))
  t1310 = (0xc * extract<7:0>(v15620))
  t1311 = (0xd * extract<7:0>(v15620))
  t1312 = (0xe * extract<7:0>(v15620))
  t1313 = (0xf * extract<7:0>(v15620))
  t1314 = (0x10 * extract<7:0>(v15620))
  t1315 = (0x11 * extract<7:0>(v15620))
  t1316 = (0x12 * extract<7:0>(v15620))
  t1317 = (0x13 * extract<7:0>(v15620))
  t1318 = (0x14 * extract<7:0>(v15620))
  t1319 = (0x15 * extract<7:0>(v15620))
  t1320 = (0x16 * extract<7:0>(v15620))
  t1321 = (0x17 * extract<7:0>(v15620))
  t1322 = (0x18 * extract<7:0>(v15620))
  t1323 = (0x19 * extract<7:0>(v15620))
  t1324 = (0x1a * extract<7:0>(v15620))
  t1325 = (0x1b * extract<7:0>(v15620))
  t1326 = (0x1c * extract<7:0>(v15620))
  t1327 = (0x1d * extract<7:0>(v15620))
  t1328 = (0x1e * extract<7:0>(v15620))
  t1329 = (0x1f * extract<7:0>(v15620))
  t1330 = (0x20 * extract<7:0>(v15620))
  t1331 = (0x21 * extract<7:0>(v15620))
  t1332 = (0x22 * extract<7:0>(v15620))
  t1333 = (0x23 * extract<7:0>(v15620))
  t1334 = (0x24 * extract<7:0>(v15620))
  t1335 = (0x25 * extract<7:0>(v15620))
  t1336 = (0x26 * extract<7:0>(v15620))
  t1337 = (0x27 * extract<7:0>(v15620))
  t1338 = (0x28 * extract<7:0>(v15620))
  t1339 = (0x29 * extract<7:0>(v15620))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18100990c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ce56f4: mov rbp, rsp
    rbp = v2770;

    // 0x180ce56fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ce5709: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180ce570e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ce5717: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ce5723: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ce573f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ce574d: mov edx, edi
    rdx = t1;

    // 0x180ce574f: and edx, ecx
    rdx = t2;

    // 0x180ce5751: lea eax, [rdi + 8]
    rax = t3;

    // 0x180ce5754: and eax, ecx
    rax = t4;

    // 0x180ce5756: mov rsi, rdi
    rsi = v2805;

    // 0x180ce5759: mov r8, rdi
    r8 = v2805;

    // 0x180ce5760: shr rsi, 0x1e
    rsi = t5;

    // 0x180ce5764: mov edi, esi
    rdi = t6;

    // 0x180ce5766: and edi, ecx
    rdi = t7;

    // 0x180ce576a: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ce5779: adc esi, 0
    rsi = t8;

    // 0x180ce577c: and ecx, esi
    rcx = t9;

    // 0x180ce577e: shl rsi, 0x1e
    rsi = t10;

    // 0x180ce5782: or rax, rsi
    rax = t11;

    // 0x180ce5785: mov rdx, r8
    rdx = v2893;

    // 0x180ce5788: shr rdx, 0x3c
    rdx = t12;

    // 0x180ce578e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180ce579d: adc dl, 0
    rdx = t13;

    // 0x180ce57a0: movzx ecx, dl
    rcx = t14;

    // 0x180ce57a3: shl rcx, 0x3c
    rcx = t15;

    // 0x180ce57b1: and rdx, rax
    rdx = t16;

    // 0x180ce57bb: sub rdx, rdi
    rdx = t17;

    // 0x180ce57be: add rdx, rcx
    rdx = t18;

    // 0x180ce57d3: mov rcx, rax
    rcx = v3058;

    // 0x180ce57dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ce57ec: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ce57fb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180ce5803: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ce5821: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180ce5830: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180ce583f: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180ce5859: mov r8, r11
    r8 = v3101;

    // 0x180ce5950: mov rdx, qword ptr [rdx + rdi]
    rdx = v3222;

    // 0x180ce598b: mov rdx, qword ptr [rbx + rdi]
    rdx = v3222;

    // 0x180ce59a5: mov r8, r14
    r8 = v2852;

    // 0x180ce59a8: mov rdx, rdi
    rdx = v3034;

    // 0x180ce59ab: sub rdx, r13
    rdx = t19;

    // 0x180ce59d8: mov rbx, rdi
    rbx = v3573;

    // 0x180ce5a1c: mov r14, r15
    r14 = v2833;

    // 0x180ce5a26: mov r12, r11
    r12 = v3101;

    // 0x180ce5a30: sub r12, r13
    r12 = t20;

    // 0x180ce5a33: add r12, rsi
    r12 = t21;

    // 0x180ce5a3f: imul rdx, r15
    rdx = v3518;

    // 0x180ce5a43: sub r12, rdx
    r12 = t22;

    // 0x180ce5a50: add rsi, r12
    rsi = t23;

    // 0x180ce5a5a: mov rcx, qword ptr [rcx + rdi]
    rcx = v3222;

    // 0x180ce5a62: mov rcx, qword ptr [r9 + rdi]
    rcx = v3222;

    // 0x180ce5a6a: mov rax, qword ptr [rax + rdi]
    rax = v3222;

    // 0x180ce5a72: mov rax, qword ptr [r10 + rdi]
    rax = v3222;

    // 0x180ce5a7a: add rdx, r13
    rdx = t24;

    // 0x180ce5a81: mov rbx, r8
    rbx = v3514;

    // 0x180ce5a88: mov rax, qword ptr [rsi + rdx]
    rax = v3222;

    // 0x180ce5a96: mov rsi, rax
    rsi = v3807;

    // 0x180ce5a99: mov rdi, rax
    rdi = v3807;

    // 0x180ce5aa3: mov rcx, rsi
    rcx = v3822;

    // 0x180ce5aaa: mov rax, rsi
    rax = v3822;

    // 0x180ce5ac5: mov rsi, rdi
    rsi = v3813;

    // 0x180ce5acf: mov rcx, rsi
    rcx = v3873;

    // 0x180ce5ad6: mov r10, rsi
    r10 = v3873;

    // 0x180ce5af4: mov rsi, rdi
    rsi = v3813;

    // 0x180ce5af7: mov r8, rdi
    r8 = v3813;

    // 0x180ce5b05: mov rcx, rsi
    rcx = v3944;

    // 0x180ce5b0c: mov r9, rsi
    r9 = v3944;

    // 0x180ce5b47: add rsi, qword ptr [rbp - 0xa0]
    rsi = t25;

    // 0x180ce5b58: sub rdx, rsi
    rdx = t26;

    // 0x180ce5b62: add r9, rdx
    r9 = t27;

    // 0x180ce5b7f: mov rax, r8
    rax = v3924;

    // 0x180ce5b89: mov rcx, rax
    rcx = v4084;

    // 0x180ce5b90: mov r13, rax
    r13 = v4084;

    // 0x180ce5bc9: add rdx, rax
    rdx = t28;

    // 0x180ce5bd0: sub rdx, r9
    rdx = v4169;

    // 0x180ce5bd3: imul rdx, r15
    rdx = v4181;

    // 0x180ce5be4: mov r13, r14
    r13 = v3653;

    // 0x180ce5be7: sub r11, rsi
    r11 = t29;

    // 0x180ce5bea: add r11, rax
    r11 = t30;

    // 0x180ce5bed: sub r11, r9
    r11 = v4212;

    // 0x180ce5bf0: sub r11, rdx
    r11 = t31;

    // 0x180ce5bfd: add rax, r11
    rax = t32;

    // 0x180ce5c00: add r9, rsi
    r9 = v4018;

    // 0x180ce5c03: add r9, rdx
    r9 = t33;

    // 0x180ce5c0a: add r9, rax
    r9 = v4254;

    // 0x180ce5c17: mov r8, qword ptr [rbp - 0x90]
    r8 = v2993;

    // 0x180ce5c1e: mov rdx, r8
    rdx = v4276;

    // 0x180ce5c21: xor rdx, rax
    rdx = v4274;

    // 0x180ce5c28: mov rcx, rdx
    rcx = v4287;

    // 0x180ce5c2f: mov r14, rdx
    r14 = v4287;

    // 0x180ce5c43: mov rdi, r8
    rdi = v4276;

    // 0x180ce5c46: xor rdi, rsi
    rdi = v4316;

    // 0x180ce5c4d: mov rcx, rdi
    rcx = v4327;

    // 0x180ce5c54: mov r11, rdi
    r11 = v4327;

    // 0x180ce5c76: mov rsi, r8
    rsi = v4276;

    // 0x180ce5c79: xor rsi, rdx
    rsi = v4378;

    // 0x180ce5c80: mov rcx, rsi
    rcx = v4389;

    // 0x180ce5c87: mov rax, rsi
    rax = v4389;

    // 0x180ce5ca5: mov rsi, r8
    rsi = v4276;

    // 0x180ce5ca8: xor rsi, rdx
    rsi = v4436;

    // 0x180ce5caf: mov rcx, rsi
    rcx = v4447;

    // 0x180ce5cb6: mov rdi, rsi
    rdi = v4447;

    // 0x180ce5ce4: mov rax, r11
    rax = v4374;

    // 0x180ce5d10: mov rsi, r8
    rsi = v4276;

    // 0x180ce5d13: xor rsi, rdx
    rsi = v4558;

    // 0x180ce5d1a: mov rcx, rsi
    rcx = v4569;

    // 0x180ce5d21: mov rdi, rsi
    rdi = v4569;

    // 0x180ce5d47: mov r14, rdx
    r14 = v4633;

    // 0x180ce5d54: mov rdi, r8
    rdi = v4276;

    // 0x180ce5d57: xor rdi, rsi
    rdi = v4637;

    // 0x180ce5d5e: mov rcx, rdi
    rcx = v4648;

    // 0x180ce5d65: mov rdx, rdi
    rdx = v4648;

    // 0x180ce5d6c: shr rdx, cl
    rdx = v4663;

    // 0x180ce5d72: mov r15, r14
    r15 = v4677;

    // 0x180ce5d8d: mov rbx, r8
    rbx = v4276;

    // 0x180ce5d90: mov rdi, r8
    rdi = v4276;

    // 0x180ce5d93: xor rdi, rsi
    rdi = v4708;

    // 0x180ce5d9a: mov rcx, rdi
    rcx = v4721;

    // 0x180ce5da1: mov rax, rdi
    rax = v4721;

    // 0x180ce5dc2: mov r8, rcx
    r8 = v4770;

    // 0x180ce5dd6: mov rdi, rbx
    rdi = v4710;

    // 0x180ce5dd9: xor rdi, rsi
    rdi = v4790;

    // 0x180ce5de0: mov rcx, rdi
    rcx = v4801;

    // 0x180ce5de7: mov rdx, rdi
    rdx = v4801;

    // 0x180ce5e05: mov rdi, rbx
    rdi = v4710;

    // 0x180ce5e08: xor rdi, rsi
    rdi = v4848;

    // 0x180ce5e0f: mov rcx, rdi
    rcx = v4859;

    // 0x180ce5e16: mov r14, rdi
    r14 = v4859;

    // 0x180ce5e2d: mov rdx, rcx
    rdx = v4890;

    // 0x180ce5e4e: mov rsi, rax
    rsi = v4930;

    // 0x180ce5e5c: mov r14, r13
    r14 = v4202;

    // 0x180ce5e75: sub rax, r11
    rax = v4978;

    // 0x180ce5e7c: mov rcx, rdx
    rcx = v4897;

    // 0x180ce5e92: mov r8, rcx
    r8 = v5019;

    // 0x180ce5ea3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3813;

    // 0x180ce5eae: mov rcx, rsi
    rcx = v5050;

    // 0x180ce5eb5: mov rdi, rsi
    rdi = v5050;

    // 0x180ce5ed0: add rax, r11
    rax = v4950;

    // 0x180ce5ed3: mov rcx, rdi
    rcx = v5090;

    // 0x180ce5ed6: sub rcx, rax
    rcx = v5116;

    // 0x180ce5eea: mov rdi, rdx
    rdi = v5136;

    // 0x180ce5ef7: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x180ce5efb: mov rsi, r13
    rsi = v5144;

    // 0x180ce5efe: xor rsi, rdx
    rsi = t34;

    // 0x180ce5f01: imul rsi, rdx
    rsi = t35;

    // 0x180ce5f05: mov rcx, rsi
    rcx = v5155;

    // 0x180ce5f08: shr rcx, 0x3c
    rcx = t36;

    // 0x180ce5f0c: mov rbx, rsi
    rbx = v5155;

    // 0x180ce5f0f: shr rbx, 0x20
    rbx = t37;

    // 0x180ce5f13: shr rbx, cl
    rbx = t38;

    // 0x180ce5f16: add rdi, rax
    rdi = v5108;

    // 0x180ce5f19: mov r8, rdi
    r8 = v5184;

    // 0x180ce5f1c: xor rbx, rsi
    rbx = t39;

    // 0x180ce5f1f: imul rbx, rdx
    rbx = t40;

    // 0x180ce5f2d: mov rdx, r13
    rdx = v5144;

    // 0x180ce5f30: xor rdx, rax
    rdx = t41;

    // 0x180ce5f33: imul rdx, rax
    rdx = t42;

    // 0x180ce5f37: mov rcx, rdx
    rcx = v5216;

    // 0x180ce5f3a: shr rcx, 0x3c
    rcx = t43;

    // 0x180ce5f3e: mov rsi, rdx
    rsi = v5216;

    // 0x180ce5f41: shr rsi, 0x20
    rsi = t44;

    // 0x180ce5f45: shr rsi, cl
    rsi = t45;

    // 0x180ce5f48: xor rsi, rdx
    rsi = t46;

    // 0x180ce5f4b: imul rsi, rax
    rsi = t47;

    // 0x180ce5f4f: xor rsi, rbx
    rsi = t48;

    // 0x180ce5f5c: xor rax, rsi
    rax = t49;

    // 0x180ce5f69: mov rdi, r13
    rdi = v5144;

    // 0x180ce5f6c: xor rdi, rsi
    rdi = t50;

    // 0x180ce5f6f: imul rdi, rsi
    rdi = t51;

    // 0x180ce5f73: mov rcx, rdi
    rcx = v5283;

    // 0x180ce5f76: shr rcx, 0x3c
    rcx = t52;

    // 0x180ce5f7a: mov rdx, rdi
    rdx = v5283;

    // 0x180ce5f7d: shr rdx, 0x20
    rdx = t53;

    // 0x180ce5f81: shr rdx, cl
    rdx = t54;

    // 0x180ce5f84: xor rdx, rdi
    rdx = t55;

    // 0x180ce5f87: imul rdx, rsi
    rdx = t56;

    // 0x180ce5f8b: xor rdx, rbx
    rdx = t57;

    // 0x180ce5f98: mov rdi, r13
    rdi = v5144;

    // 0x180ce5f9b: xor rdi, rsi
    rdi = t58;

    // 0x180ce5f9e: imul rdi, rsi
    rdi = t59;

    // 0x180ce5fa2: mov rcx, rdi
    rcx = v5341;

    // 0x180ce5fa5: shr rcx, 0x3c
    rcx = t60;

    // 0x180ce5fa9: mov r11, rdi
    r11 = v5341;

    // 0x180ce5fac: shr r11, 0x20
    r11 = t61;

    // 0x180ce5fb0: shr r11, cl
    r11 = t62;

    // 0x180ce5fbd: xor rcx, rdx
    rcx = t63;

    // 0x180ce5fc0: or rcx, rax
    rcx = t64;

    // 0x180ce5fc3: xor r11, rdi
    r11 = t65;

    // 0x180ce5fc6: imul r11, rsi
    r11 = t66;

    // 0x180ce5fca: xor r11, rbx
    r11 = t67;

    // 0x180ce5fd7: xor rax, r11
    rax = t68;

    // 0x180ce5fda: mov r12, r14
    r12 = v4954;

    // 0x180ce5fe7: mov r14, qword ptr [rbp - 8]
    r14 = v3573;

    // 0x180ce5ff8: sub r11, r8
    r11 = v5437;

    // 0x180ce6008: or rax, rcx
    rax = t69;

    // 0x180ce600b: sete dl
    rdx = t70;

    // 0x180ce6018: mov rdi, r13
    rdi = v5144;

    // 0x180ce601b: xor rdi, rsi
    rdi = t71;

    // 0x180ce601e: imul rdi, rsi
    rdi = t72;

    // 0x180ce6022: mov rcx, rdi
    rcx = v5491;

    // 0x180ce6025: shr rcx, 0x3c
    rcx = t73;

    // 0x180ce6029: mov rax, rdi
    rax = v5491;

    // 0x180ce602c: shr rax, 0x20
    rax = t74;

    // 0x180ce6030: shr rax, cl
    rax = t75;

    // 0x180ce603a: xor rax, rdi
    rax = t76;

    // 0x180ce603d: imul rax, rsi
    rax = t77;

    // 0x180ce6041: xor rax, rbx
    rax = t78;

    // 0x180ce6044: sub rax, r8
    rax = v5549;

    // 0x180ce6047: mov r13, r8
    r13 = v5192;

    // 0x180ce604e: sub rax, r11
    rax = v5556;

    // 0x180ce605b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3411;

    // 0x180ce605f: mov rdi, r8
    rdi = v5587;

    // 0x180ce6069: mov rcx, rdi
    rcx = v5598;

    // 0x180ce6070: mov r15, rdi
    r15 = v5598;

    // 0x180ce6084: add r10, rax
    r10 = t79;

    // 0x180ce6098: mov rdx, r8
    rdx = v5587;

    // 0x180ce60a2: mov rcx, rdx
    rcx = v5659;

    // 0x180ce60a9: mov rdi, rdx
    rdi = v5659;

    // 0x180ce60d4: mov rdx, r8
    rdx = v5587;

    // 0x180ce60de: mov rcx, rdx
    rcx = v5726;

    // 0x180ce60e5: mov rdi, rdx
    rdi = v5726;

    // 0x180ce610d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3514;

    // 0x180ce6118: add rax, r13
    rax = v5564;

    // 0x180ce6125: sub rdx, rax
    rdx = v5807;

    // 0x180ce6140: mov r14, r8
    r14 = v5587;

    // 0x180ce614a: mov rcx, r14
    rcx = v5843;

    // 0x180ce6151: mov r12, r14
    r12 = v5843;

    // 0x180ce6182: mov rcx, qword ptr [rcx + r9]
    rcx = v3222;

    // 0x180ce619f: mov rcx, r8
    rcx = v5940;

    // 0x180ce61a6: mov rsi, r8
    rsi = v5940;

    // 0x180ce61c7: mov rcx, rsi
    rcx = v5989;

    // 0x180ce61ca: sub rcx, qword ptr [rbp - 0x10]
    rcx = v6007;

    // 0x180ce61ce: sub rcx, r11
    rcx = v6009;

    // 0x180ce61d1: sub rcx, r10
    rcx = v6017;

    // 0x180ce61d4: sub rcx, rdx
    rcx = v6025;

    // 0x180ce61e4: add rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x180ce61eb: add rax, rdx
    rax = v6051;

    // 0x180ce6206: add rcx, rsi
    rcx = v6069;

    // 0x180ce6210: mov rax, qword ptr [rbp - 0x50]
    rax = v3730;

    // 0x180ce6214: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x180ce6218: sub rax, rcx
    rax = t80;

    // 0x180ce621b: or r13, r14
    r13 = v5971;

    // 0x180ce6222: mov r8, r13
    r8 = v6123;

    // 0x180ce6225: add rax, rcx
    rax = v6113;

    // 0x180ce6236: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4954;

    // 0x180ce6240: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2807;

    // 0x180ce6244: sub rdx, rax
    rdx = t81;

    // 0x180ce6251: add rcx, rdx
    rcx = t82;

    // 0x180ce6256: mov r10, rsi
    r10 = v6157;

    // 0x180ce6263: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3543;

    // 0x180ce6267: or rsi, r13
    rsi = v6201;

    // 0x180ce626a: mov rdi, qword ptr [rbp - 8]
    rdi = v5520;

    // 0x180ce626e: or rsi, rdi
    rsi = v6203;

    // 0x180ce6275: mov rdx, r8
    rdx = v6134;

    // 0x180ce6278: mov r14, r8
    r14 = v6134;

    // 0x180ce627f: or rdx, rsi
    rdx = v6212;

    // 0x180ce6282: imul rdx, rcx
    rdx = v6178;

    // 0x180ce6293: add rcx, rdx
    rcx = t83;

    // 0x180ce62ab: mov rdx, rax
    rdx = v6287;

    // 0x180ce62bc: mov rax, qword ptr [rbp - 0x48]
    rax = v2854;

    // 0x180ce62c0: imul rbx, rax
    rbx = t84;

    // 0x180ce62c4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3155;

    // 0x180ce62cb: sub rax, rsi
    rax = t85;

    // 0x180ce62ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v5019;

    // 0x180ce62d2: mov rcx, r11
    rcx = v6326;

    // 0x180ce62d5: mov r9, qword ptr [rbp - 0x80]
    r9 = v4960;

    // 0x180ce62d9: or rcx, r9
    rcx = v6330;

    // 0x180ce62e0: sub rdx, rsi
    rdx = t86;

    // 0x180ce62e3: sub rdx, rcx
    rdx = v6343;

    // 0x180ce62e6: mov r8, qword ptr [rbp - 0x78]
    r8 = v5447;

    // 0x180ce62ee: add rsi, rcx
    rsi = v6316;

    // 0x180ce62f1: add rcx, rdx
    rcx = v6361;

    // 0x180ce62f4: sub rax, rcx
    rax = v6318;

    // 0x180ce62f7: sub rbx, rsi
    rbx = t87;

    // 0x180ce62fa: lea rcx, [rsi + rdx]
    rcx = v6365;

    // 0x180ce62fe: sub rbx, rdx
    rbx = v6389;

    // 0x180ce6305: add rcx, rax
    rcx = v6397;

    // 0x180ce6308: sub rbx, rax
    rbx = v6399;

    // 0x180ce630f: add rbx, rcx
    rbx = v6411;

    // 0x180ce6330: mov r10, qword ptr [rbp - 0x108]
    r10 = v3129;

    // 0x180ce6337: xor rcx, r10
    rcx = t88;

    // 0x180ce6344: mov r12, qword ptr [rbp - 0x118]
    r12 = v2932;

    // 0x180ce634b: imul rdx, r12
    rdx = t89;

    // 0x180ce634f: sub r12, rcx
    r12 = t90;

    // 0x180ce6352: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4677;

    // 0x180ce6359: or rsi, r9
    rsi = v6330;

    // 0x180ce635c: mov r14, r9
    r14 = v6330;

    // 0x180ce6363: lea rax, [rsi + rcx]
    rax = v6471;

    // 0x180ce6367: sub rdx, rax
    rdx = t91;

    // 0x180ce636e: mov r15, r11
    r15 = v6326;

    // 0x180ce6371: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3075;

    // 0x180ce6378: sub rdi, rax
    rdi = t92;

    // 0x180ce637b: add rax, rdx
    rax = v6509;

    // 0x180ce637e: sub rdi, rdx
    rdi = v6527;

    // 0x180ce6381: add rdx, rsi
    rdx = v6505;

    // 0x180ce6384: sub r12, rdx
    r12 = v6486;

    // 0x180ce6387: mov rdx, rdi
    rdx = v6543;

    // 0x180ce638a: mov rdi, r8
    rdi = v6359;

    // 0x180ce6391: add rax, rdx
    rax = v6535;

    // 0x180ce6394: sub r12, rdx
    r12 = v6559;

    // 0x180ce6397: mov r8, qword ptr [rbp - 0x10]
    r8 = v6134;

    // 0x180ce639b: mov rdx, r8
    rdx = v6591;

    // 0x180ce639e: mov r11, qword ptr [rbp - 8]
    r11 = v5520;

    // 0x180ce63a2: or rdx, r11
    rdx = v6595;

    // 0x180ce63a9: add r12, rax
    r12 = v6575;

    // 0x180ce63ac: mov rax, qword ptr [rbp - 0x38]
    rax = v3813;

    // 0x180ce63b0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3088;

    // 0x180ce63b7: sub rax, rdx
    rax = t93;

    // 0x180ce63be: add rax, rdx
    rax = v6618;

    // 0x180ce63c5: mov rax, qword ptr [rbp - 0x30]
    rax = v3411;

    // 0x180ce63c9: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3103;

    // 0x180ce63d0: sub rax, rdx
    rax = t94;

    // 0x180ce63d7: mov rbx, r8
    rbx = v6591;

    // 0x180ce63da: add rax, rdx
    rax = v6653;

    // 0x180ce63e1: mov r8, qword ptr [rbp - 0x90]
    r8 = v2993;

    // 0x180ce63eb: mov r9, qword ptr [rbp - 0x128]
    r9 = v3116;

    // 0x180ce63f2: mov rsi, r9
    rsi = v6692;

    // 0x180ce63f5: sub rsi, rdx
    rsi = v6694;

    // 0x180ce63f8: mov rax, rdi
    rax = v6569;

    // 0x180ce63fb: or rax, r14
    rax = v6503;

    // 0x180ce63fe: or rax, r11
    rax = v6595;

    // 0x180ce6401: or rax, r15
    rax = v6523;

    // 0x180ce6408: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3756;

    // 0x180ce640c: sub rdi, rdx
    rdi = v6731;

    // 0x180ce640f: add rdx, rsi
    rdx = v6727;

    // 0x180ce6412: sub rdi, rsi
    rdi = v6733;

    // 0x180ce6419: add rdi, rdx
    rdi = v6741;

    // 0x180ce6420: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3743;

    // 0x180ce6424: sub rdx, r10
    rdx = t95;

    // 0x180ce642b: add rdx, r10
    rdx = v6469;

    // 0x180ce6432: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3142;

    // 0x180ce6439: sub rsi, rcx
    rsi = t96;

    // 0x180ce6440: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3769;

    // 0x180ce6444: sub rdx, rcx
    rdx = t97;

    // 0x180ce6447: sub rdx, rsi
    rdx = v6829;

    // 0x180ce644e: add rdx, rsi
    rdx = v6823;

    // 0x180ce6451: add rdx, rcx
    rdx = v6471;

    // 0x180ce6458: mov rax, r8
    rax = v6688;

    // 0x180ce6462: mov r14, r8
    r14 = v6688;

    // 0x180ce647a: or r13, qword ptr [rbp - 0xb0]
    r13 = v3631;

    // 0x180ce6481: or r13, r15
    r13 = v6927;

    // 0x180ce6484: imul r13, r14
    r13 = v6919;

    // 0x180ce649c: mov rsi, r9
    rsi = v6692;

    // 0x180ce649f: mov r10, r9
    r10 = v6692;

    // 0x180ce64e6: mov rdi, r9
    rdi = v6692;

    // 0x180ce651d: or rcx, r8
    rcx = v7190;

    // 0x180ce653b: mov rax, rcx
    rax = v7213;

    // 0x180ce6541: mov rdi, rax
    rdi = v7224;

    // 0x180ce6544: mov r8, rdx
    r8 = v7225;

    // 0x180ce6557: mov rax, rsi
    rax = v7206;

    // 0x180ce6586: mov rdi, rax
    rdi = v7262;

    // 0x180ce658d: mov rdx, rax
    rdx = v7262;

    // 0x180ce65d1: mov r15, rax
    r15 = v7262;

    // 0x180ce6636: mov r8, qword ptr [rbp - 0x20]
    r8 = v5916;

    // 0x180ce663e: sub rcx, rax
    rcx = v7614;

    // 0x180ce6644: mov r15, qword ptr [rbp - 0x78]
    r15 = v5447;

    // 0x180ce664c: add r13, rcx
    r13 = v6941;

    // 0x180ce6652: mov r10, qword ptr [rbp - 8]
    r10 = v5520;

    // 0x180ce665a: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3058;

    // 0x180ce6661: sub rdx, rax
    rdx = v7684;

    // 0x180ce6664: sub rdx, r14
    rdx = v7686;

    // 0x180ce6667: sub rdx, rcx
    rdx = v7694;

    // 0x180ce666a: add rcx, rax
    rcx = v7638;

    // 0x180ce666d: add rcx, r14
    rcx = v7680;

    // 0x180ce6670: mov r13, qword ptr [rbp - 0x10]
    r13 = v6134;

    // 0x180ce6678: add rcx, rdx
    rcx = v7728;

    // 0x180ce667b: mov rax, qword ptr [rbp - 0x158]
    rax = v3462;

    // 0x180ce6682: add rax, qword ptr [rbp - 0x98]
    rax = t98;

    // 0x180ce6689: imul rax, qword ptr [rbp - 0x58]
    rax = v7742;

    // 0x180ce668e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3483;

    // 0x180ce6695: sub rdx, rax
    rdx = t99;

    // 0x180ce6698: add rax, qword ptr [rbp - 0x40]
    rax = t100;

    // 0x180ce66a0: add rax, rdx
    rax = v7764;

    // 0x180ce66a3: mov rdi, rax
    rdi = v7776;

    // 0x180ce66a6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4930;

    // 0x180ce66c2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4140;

    // 0x180ce66d0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2673;

    // 0x180ce66d7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6092;

    // 0x180ce66e1: mov r9, qword ptr [rbp - 0x50]
    r9 = v6136;

    // 0x180ce66e9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6266;

    // 0x180ce66f1: mov r9, qword ptr [rbp - 0x48]
    r9 = v6431;

    // 0x180ce6700: mov r9, qword ptr [rbp - 0x38]
    r9 = v6632;

    // 0x180ce670b: mov r9, qword ptr [rbp - 0x30]
    r9 = v6669;

    // 0x180ce6716: mov r9, qword ptr [rbp - 0x60]
    r9 = v6761;

    // 0x180ce6721: mov r9, qword ptr [rbp - 0x68]
    r9 = v6794;

    // 0x180ce672c: mov r9, qword ptr [rbp - 0x70]
    r9 = v6857;

    // 0x180ce6745: mov r12, rsi
    r12 = v7827;

    // 0x180ce674d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3631;

    // 0x180ce6754: or rcx, r15
    rcx = v7990;

    // 0x180ce6757: or rcx, r10
    rcx = v7992;

    // 0x180ce675a: mov r14, r10
    r14 = v7678;

    // 0x180ce675d: or rcx, r13
    rcx = v7999;

    // 0x180ce676d: imul rax, rcx
    rax = v8022;

    // 0x180ce6797: mov r10, qword ptr [rbp - 0x88]
    r10 = v4954;

    // 0x180ce67ae: mov r9, qword ptr [rbp - 0x80]
    r9 = v4960;

    // 0x180ce67c0: sub rax, rcx
    rax = v8080;

    // 0x180ce67c3: mov r11, qword ptr [rbp - 0x18]
    r11 = v5019;

    // 0x180ce67cb: mov rdx, r8
    rdx = v7636;

    // 0x180ce67ce: sub rdx, rcx
    rdx = v8096;

    // 0x180ce67d1: sub rdx, rax
    rdx = v8098;

    // 0x180ce67d4: mov rsi, rdx
    rsi = v8106;

    // 0x180ce67e4: add rax, rcx
    rax = v8076;

    // 0x180ce67f1: add rcx, rax
    rcx = v8134;

    // 0x180ce67f8: add rcx, rdx
    rcx = v8136;

    // 0x180ce6803: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2820;

    // 0x180ce680a: mov rcx, rdi
    rcx = v8167;

    // 0x180ce680d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4514;

    // 0x180ce6828: add rax, rdx
    rax = v8171;

    // 0x180ce682b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5090;

    // 0x180ce6856: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x180ce685d: sub rdx, rcx
    rdx = v8236;

    // 0x180ce6873: add rax, rcx
    rax = v8272;

    // 0x180ce6887: add rcx, rsi
    rcx = v8290;

    // 0x180ce68ae: mov r10, rdi
    r10 = v8167;

    // 0x180ce68be: add rcx, rax
    rcx = v8347;

    // 0x180ce68d3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4677;

    // 0x180ce68f6: add rcx, rdx
    rcx = v8388;

    // 0x180ce68fd: sub rdx, rcx
    rdx = v8384;

    // 0x180ce690a: add rsi, rdx
    rsi = v8410;

    // 0x180ce6911: sub rdx, rsi
    rdx = v8402;

    // 0x180ce691e: add rdi, rdx
    rdi = v8432;

    // 0x180ce6925: sub rdx, rdi
    rdx = v8424;

    // 0x180ce6932: add r8, rdx
    r8 = v8454;

    // 0x180ce6939: sub rdx, r8
    rdx = v8446;

    // 0x180ce6946: add r9, rdx
    r9 = v8476;

    // 0x180ce694d: add rax, r10
    rax = v8343;

    // 0x180ce6950: add rax, rcx
    rax = v8490;

    // 0x180ce6953: add rax, rsi
    rax = v8498;

    // 0x180ce6956: add rax, rdi
    rax = v8506;

    // 0x180ce6959: add rax, r8
    rax = v8514;

    // 0x180ce695c: add rax, r9
    rax = v8522;

    // 0x180ce6976: pop rbp
    rbp = v2057;

    // 0x1803c1325: mov rsp, r12
    rsp = v7979;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7842;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7855;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7868;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6608;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7892;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7905;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7918;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7931;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7944;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7732;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7784;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8038;

    // 0x18000fc45: mov r8, rcx
    r8 = v8596;

    // 0x18000fc52: mov r10, rdx
    r10 = v8598;

    // 0x18000fc55: imul r10, r9
    r10 = t101;

    // 0x18000fc59: mov rax, r10
    rax = v8702;

    // 0x18000fc5c: shr rax, 0x20
    rax = t102;

    // 0x18000fc60: mov rcx, r10
    rcx = v8702;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t103;

    // 0x18000fc67: shr rax, cl
    rax = t104;

    // 0x18000fc6a: xor rax, r10
    rax = t105;

    // 0x18000fc6d: imul rax, r9
    rax = t106;

    // 0x18000fc71: xor rax, rdx
    rax = t107;

    // 0x18000fc7e: imul rdx, rax
    rdx = t108;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t109;

    // 0x18000fc99: imul rdx, rax
    rdx = t110;

    // 0x18000fca7: xor r10, rdx
    r10 = t111;

    // 0x18000fcb4: imul rdx, rax
    rdx = t112;

    // 0x18000fcc2: xor r11, rdx
    r11 = t113;

    // 0x18000fccf: imul rdx, rax
    rdx = t114;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t115;

    // 0x18000fce0: mov r9, rcx
    r9 = v8757;

    // 0x18000fce8: mov rax, r9
    rax = v8809;

    // 0x18000fceb: mul r8
    rax = t116;
    rdx = t117;

    // 0x18000fcee: div r11
    rax = t118;
    rdx = t119;

    // 0x18000fcf3: mov r9, rdx
    r9 = v8827;

    // 0x18000fcfa: mov rax, r8
    rax = v8696;

    // 0x18000fcfd: mul r8
    rax = t120;
    rdx = t121;

    // 0x18000fd04: add rdx, rdi
    rdx = v8842;

    // 0x18000fd07: mov rbx, r10
    rbx = v8772;

    // 0x18000fd0a: shr rbx, cl
    rbx = t122;

    // 0x18000fd0d: add rdx, rdi
    rdx = v8850;

    // 0x18000fd10: div r11
    rax = t123;
    rdx = t124;

    // 0x18000fd13: mov r8, rdx
    r8 = v8876;

    // 0x18000fd19: mov r10, rbx
    r10 = v8860;

    // 0x18000fce8: mov rax, r9
    rax = v8836;

    // 0x18000fceb: mul r8
    rax = t125;
    rdx = t126;

    // 0x18000fcee: div r11
    rax = t127;
    rdx = t128;

    // 0x18000fcf3: mov r9, rdx
    r9 = v8907;

    // 0x18000fcfa: mov rax, r8
    rax = v8878;

    // 0x18000fcfd: mul r8
    rax = t129;
    rdx = t130;

    // 0x18000fd04: add rdx, rdi
    rdx = v8922;

    // 0x18000fd07: mov rbx, r10
    rbx = v8888;

    // 0x18000fd0a: shr rbx, cl
    rbx = t131;

    // 0x18000fd0d: add rdx, rdi
    rdx = v8930;

    // 0x18000fd10: div r11
    rax = t132;
    rdx = t133;

    // 0x18000fd13: mov r8, rdx
    r8 = v8956;

    // 0x18000fd19: mov r10, rbx
    r10 = v8940;

    // 0x18000fd1e: mov rax, r9
    rax = v8916;

    // 0x18000fd21: pop rbx
    rbx = v8616;

    // 0x18000fd22: pop rdi
    rdi = v8582;

    // 0x18000fd23: pop rsi
    rsi = v8624;

    // 0x18039013d: pop rax
    rax = t134;

    // 0x180390143: pop rax
    rax = v8971;

    // 0x18039025e: pop rbx
    rbx = v8973;

    // 0x18039025f: pop rax
    rax = v9048;

    // 0x1803901b4: pop rax
    rax = v9175;

    // 0x1813e98e9: mov rax, qword ptr [r12]
    rax = v9602;

    // 0x180ce56f4: mov rbp, rsp
    rbp = v9695;

    // 0x180ce56fe: mov rax, qword ptr [r12]
    rax = v9635;

    // 0x180ce5709: mov rdi, qword ptr [r12 + 8]
    rdi = v8976;

    // 0x180ce570e: mov rax, qword ptr [r12 + 0x38]
    rax = v8958;

    // 0x180ce5717: mov rax, qword ptr [r12 + 0x50]
    rax = v9159;

    // 0x180ce5723: mov r15, qword ptr [r12 + 0x198]
    r15 = v9656;

    // 0x180ce573f: mov rax, qword ptr [r12 + 0x78]
    rax = v8757;

    // 0x180ce574d: mov edx, edi
    rdx = t135;

    // 0x180ce574f: and edx, ecx
    rdx = t136;

    // 0x180ce5751: lea eax, [rdi + 8]
    rax = t137;

    // 0x180ce5754: and eax, ecx
    rax = t138;

    // 0x180ce5756: mov rsi, rdi
    rsi = v9730;

    // 0x180ce5759: mov r8, rdi
    r8 = v9730;

    // 0x180ce5760: shr rsi, 0x1e
    rsi = t139;

    // 0x180ce5764: mov edi, esi
    rdi = t140;

    // 0x180ce5766: and edi, ecx
    rdi = t141;

    // 0x180ce576a: mov rdx, qword ptr [r12 + 0x80]
    rdx = v8956;

    // 0x180ce5779: adc esi, 0
    rsi = t142;

    // 0x180ce577c: and ecx, esi
    rcx = t143;

    // 0x180ce577e: shl rsi, 0x1e
    rsi = t144;

    // 0x180ce5782: or rax, rsi
    rax = t145;

    // 0x180ce5785: mov rdx, r8
    rdx = v9818;

    // 0x180ce5788: shr rdx, 0x3c
    rdx = t146;

    // 0x180ce578e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v9336;

    // 0x180ce579d: adc dl, 0
    rdx = t147;

    // 0x180ce57a0: movzx ecx, dl
    rcx = t148;

    // 0x180ce57a3: shl rcx, 0x3c
    rcx = t149;

    // 0x180ce57b1: and rdx, rax
    rdx = t150;

    // 0x180ce57bb: sub rdx, rdi
    rdx = t151;

    // 0x180ce57be: add rdx, rcx
    rdx = t152;

    // 0x180ce57cf: imul rax, rsi
    rax = t153;

    // 0x180ce57d3: mov rcx, rax
    rcx = v9983;

    // 0x180ce57dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v8604;

    // 0x180ce57ec: mov rax, qword ptr [r12 + 0xb8]
    rax = v8608;

    // 0x180ce57fb: mov r11, qword ptr [r12 + 0xc0]
    r11 = v9323;

    // 0x180ce5803: mov rax, qword ptr [r12 + 0xf0]
    rax = v9172;

    // 0x180ce5812: mov rax, qword ptr [r12 + 0xf8]
    rax = v8618;

    // 0x180ce5821: mov rax, qword ptr [r12 + 0x120]
    rax = v8979;

    // 0x180ce5830: mov rax, qword ptr [r12 + 0x138]
    rax = v8628;

    // 0x180ce583f: mov r13, qword ptr [r12 + 0x178]
    r13 = v8638;

    // 0x180ce5847: mov rax, qword ptr [r12 + 0x190]
    rax = v8968;

    // 0x180ce5859: mov r8, r11
    r8 = v10026;

    // 0x180ce5950: mov rdx, qword ptr [rdx + rdi]
    rdx = v10147;

    // 0x180ce598b: mov rdx, qword ptr [rbx + rdi]
    rdx = v10147;

    // 0x180ce59a5: mov r8, r14
    r8 = v9777;

    // 0x180ce59a8: mov rdx, rdi
    rdx = v9959;

    // 0x180ce59ab: sub rdx, r13
    rdx = t154;

    // 0x180ce59d8: mov rbx, rdi
    rbx = v10498;

    // 0x180ce5a1c: mov r14, r15
    r14 = v9758;

    // 0x180ce5a26: mov r12, r11
    r12 = v10026;

    // 0x180ce5a30: sub r12, r13
    r12 = t155;

    // 0x180ce5a33: add r12, rsi
    r12 = t156;

    // 0x180ce5a3f: imul rdx, r15
    rdx = v10443;

    // 0x180ce5a43: sub r12, rdx
    r12 = t157;

    // 0x180ce5a50: add rsi, r12
    rsi = t158;

    // 0x180ce5a5a: mov rcx, qword ptr [rcx + rdi]
    rcx = v10147;

    // 0x180ce5a62: mov rcx, qword ptr [r9 + rdi]
    rcx = v10147;

    // 0x180ce5a6a: mov rax, qword ptr [rax + rdi]
    rax = v10147;

    // 0x180ce5a72: mov rax, qword ptr [r10 + rdi]
    rax = v10147;

    // 0x180ce5a7a: add rdx, r13
    rdx = t159;

    // 0x180ce5a81: mov rbx, r8
    rbx = v10439;

    // 0x180ce5a88: mov rax, qword ptr [rsi + rdx]
    rax = v10147;

    // 0x180ce5a96: mov rsi, rax
    rsi = v10732;

    // 0x180ce5a99: mov rdi, rax
    rdi = v10732;

    // 0x180ce5aa3: mov rcx, rsi
    rcx = v10747;

    // 0x180ce5aaa: mov rax, rsi
    rax = v10747;

    // 0x180ce5ac5: mov rsi, rdi
    rsi = v10738;

    // 0x180ce5acf: mov rcx, rsi
    rcx = v10798;

    // 0x180ce5ad6: mov r10, rsi
    r10 = v10798;

    // 0x180ce5af4: mov rsi, rdi
    rsi = v10738;

    // 0x180ce5af7: mov r8, rdi
    r8 = v10738;

    // 0x180ce5b05: mov rcx, rsi
    rcx = v10869;

    // 0x180ce5b0c: mov r9, rsi
    r9 = v10869;

    // 0x180ce5b47: add rsi, qword ptr [rbp - 0xa0]
    rsi = t160;

    // 0x180ce5b58: sub rdx, rsi
    rdx = t161;

    // 0x180ce5b62: add r9, rdx
    r9 = t162;

    // 0x180ce5b7f: mov rax, r8
    rax = v10849;

    // 0x180ce5b89: mov rcx, rax
    rcx = v11009;

    // 0x180ce5b90: mov r13, rax
    r13 = v11009;

    // 0x180ce5bc9: add rdx, rax
    rdx = t163;

    // 0x180ce5bd0: sub rdx, r9
    rdx = v11094;

    // 0x180ce5bd3: imul rdx, r15
    rdx = v11106;

    // 0x180ce5be4: mov r13, r14
    r13 = v10578;

    // 0x180ce5be7: sub r11, rsi
    r11 = t164;

    // 0x180ce5bea: add r11, rax
    r11 = t165;

    // 0x180ce5bed: sub r11, r9
    r11 = v11137;

    // 0x180ce5bf0: sub r11, rdx
    r11 = t166;

    // 0x180ce5bfd: add rax, r11
    rax = t167;

    // 0x180ce5c00: add r9, rsi
    r9 = v10943;

    // 0x180ce5c03: add r9, rdx
    r9 = t168;

    // 0x180ce5c0a: add r9, rax
    r9 = v11179;

    // 0x180ce5c17: mov r8, qword ptr [rbp - 0x90]
    r8 = v9918;

    // 0x180ce5c1e: mov rdx, r8
    rdx = v11201;

    // 0x180ce5c21: xor rdx, rax
    rdx = t169;

    // 0x180ce5c24: imul rdx, rax
    rdx = t170;

    // 0x180ce5c28: mov rcx, rdx
    rcx = v11212;

    // 0x180ce5c2b: shr rcx, 0x3c
    rcx = t171;

    // 0x180ce5c2f: mov r14, rdx
    r14 = v11212;

    // 0x180ce5c32: shr r14, 0x20
    r14 = t172;

    // 0x180ce5c36: shr r14, cl
    r14 = t173;

    // 0x180ce5c43: mov rdi, r8
    rdi = v11201;

    // 0x180ce5c46: xor rdi, rsi
    rdi = t174;

    // 0x180ce5c49: imul rdi, rsi
    rdi = t175;

    // 0x180ce5c4d: mov rcx, rdi
    rcx = v11252;

    // 0x180ce5c50: shr rcx, 0x3c
    rcx = t176;

    // 0x180ce5c54: mov r11, rdi
    r11 = v11252;

    // 0x180ce5c57: shr r11, 0x20
    r11 = t177;

    // 0x180ce5c5b: shr r11, cl
    r11 = t178;

    // 0x180ce5c5e: xor r14, rdx
    r14 = t179;

    // 0x180ce5c61: imul r14, rax
    r14 = t180;

    // 0x180ce5c65: xor r11, rdi
    r11 = t181;

    // 0x180ce5c68: imul r11, rsi
    r11 = t182;

    // 0x180ce5c76: mov rsi, r8
    rsi = v11201;

    // 0x180ce5c79: xor rsi, rdx
    rsi = t183;

    // 0x180ce5c7c: imul rsi, rdx
    rsi = t184;

    // 0x180ce5c80: mov rcx, rsi
    rcx = v11314;

    // 0x180ce5c83: shr rcx, 0x3c
    rcx = t185;

    // 0x180ce5c87: mov rax, rsi
    rax = v11314;

    // 0x180ce5c8a: shr rax, 0x20
    rax = t186;

    // 0x180ce5c8e: shr rax, cl
    rax = t187;

    // 0x180ce5c91: xor rax, rsi
    rax = t188;

    // 0x180ce5c94: imul rax, rdx
    rax = t189;

    // 0x180ce5c98: xor rax, r14
    rax = t190;

    // 0x180ce5ca5: mov rsi, r8
    rsi = v11201;

    // 0x180ce5ca8: xor rsi, rdx
    rsi = t191;

    // 0x180ce5cab: imul rsi, rdx
    rsi = t192;

    // 0x180ce5caf: mov rcx, rsi
    rcx = v11372;

    // 0x180ce5cb2: shr rcx, 0x3c
    rcx = t193;

    // 0x180ce5cb6: mov rdi, rsi
    rdi = v11372;

    // 0x180ce5cb9: shr rdi, 0x20
    rdi = t194;

    // 0x180ce5cbd: shr rdi, cl
    rdi = t195;

    // 0x180ce5cca: xor rcx, rax
    rcx = t196;

    // 0x180ce5ccd: xor rdi, rsi
    rdi = t197;

    // 0x180ce5cd0: imul rdi, rdx
    rdi = t198;

    // 0x180ce5cd4: xor rdi, r14
    rdi = t199;

    // 0x180ce5ce1: xor rdx, rdi
    rdx = t200;

    // 0x180ce5ce4: mov rax, r11
    rax = v11299;

    // 0x180ce5ce7: xor rax, r14
    rax = t201;

    // 0x180ce5cfb: add r11, rax
    r11 = t202;

    // 0x180ce5d00: or rdx, rcx
    rdx = t203;

    // 0x180ce5d03: sete al
    rax = t204;

    // 0x180ce5d10: mov rsi, r8
    rsi = v11201;

    // 0x180ce5d13: xor rsi, rdx
    rsi = t205;

    // 0x180ce5d16: imul rsi, rdx
    rsi = t206;

    // 0x180ce5d1a: mov rcx, rsi
    rcx = v11494;

    // 0x180ce5d1d: shr rcx, 0x3c
    rcx = t207;

    // 0x180ce5d21: mov rdi, rsi
    rdi = v11494;

    // 0x180ce5d24: shr rdi, 0x20
    rdi = t208;

    // 0x180ce5d28: shr rdi, cl
    rdi = t209;

    // 0x180ce5d2b: xor rdi, rsi
    rdi = t210;

    // 0x180ce5d2e: imul rdi, rdx
    rdi = t211;

    // 0x180ce5d32: xor rdi, r14
    rdi = t212;

    // 0x180ce5d44: sete dl
    rdx = t213;

    // 0x180ce5d47: mov r14, rdx
    r14 = v11558;

    // 0x180ce5d54: mov rdi, r8
    rdi = v11201;

    // 0x180ce5d57: xor rdi, rsi
    rdi = t214;

    // 0x180ce5d5a: imul rdi, rsi
    rdi = t215;

    // 0x180ce5d5e: mov rcx, rdi
    rcx = v11573;

    // 0x180ce5d61: shr rcx, 0x3c
    rcx = t216;

    // 0x180ce5d65: mov rdx, rdi
    rdx = v11573;

    // 0x180ce5d68: shr rdx, 0x20
    rdx = t217;

    // 0x180ce5d6c: shr rdx, cl
    rdx = t218;

    // 0x180ce5d6f: and r14d, eax
    r14 = t219;

    // 0x180ce5d72: mov r15, r14
    r15 = v11603;

    // 0x180ce5d7c: xor rdx, rdi
    rdx = t220;

    // 0x180ce5d7f: imul rdx, rsi
    rdx = t221;

    // 0x180ce5d8d: mov rbx, r8
    rbx = v11201;

    // 0x180ce5d90: mov rdi, r8
    rdi = v11201;

    // 0x180ce5d93: xor rdi, rsi
    rdi = t222;

    // 0x180ce5d96: imul rdi, rsi
    rdi = t223;

    // 0x180ce5d9a: mov rcx, rdi
    rcx = v11647;

    // 0x180ce5d9d: shr rcx, 0x3c
    rcx = t224;

    // 0x180ce5da1: mov rax, rdi
    rax = v11647;

    // 0x180ce5da4: shr rax, 0x20
    rax = t225;

    // 0x180ce5da8: shr rax, cl
    rax = t226;

    // 0x180ce5dab: xor rax, rdi
    rax = t227;

    // 0x180ce5dae: imul rax, rsi
    rax = t228;

    // 0x180ce5db2: xor rdx, rax
    rdx = t229;

    // 0x180ce5dbf: xor rcx, rdx
    rcx = t230;

    // 0x180ce5dc2: mov r8, rcx
    r8 = v11696;

    // 0x180ce5dd6: mov rdi, rbx
    rdi = v11636;

    // 0x180ce5dd9: xor rdi, rsi
    rdi = t231;

    // 0x180ce5ddc: imul rdi, rsi
    rdi = t232;

    // 0x180ce5de0: mov rcx, rdi
    rcx = v11727;

    // 0x180ce5de3: shr rcx, 0x3c
    rcx = t233;

    // 0x180ce5de7: mov rdx, rdi
    rdx = v11727;

    // 0x180ce5dea: shr rdx, 0x20
    rdx = t234;

    // 0x180ce5dee: shr rdx, cl
    rdx = t235;

    // 0x180ce5df1: xor rdx, rdi
    rdx = t236;

    // 0x180ce5df4: imul rdx, rsi
    rdx = t237;

    // 0x180ce5df8: xor rdx, rax
    rdx = t238;

    // 0x180ce5e05: mov rdi, rbx
    rdi = v11636;

    // 0x180ce5e08: xor rdi, rsi
    rdi = t239;

    // 0x180ce5e0b: imul rdi, rsi
    rdi = t240;

    // 0x180ce5e0f: mov rcx, rdi
    rcx = v11785;

    // 0x180ce5e12: shr rcx, 0x3c
    rcx = t241;

    // 0x180ce5e16: mov r14, rdi
    r14 = v11785;

    // 0x180ce5e19: shr r14, 0x20
    r14 = t242;

    // 0x180ce5e1d: shr r14, cl
    r14 = t243;

    // 0x180ce5e2a: xor rcx, rdx
    rcx = t244;

    // 0x180ce5e2d: mov rdx, rcx
    rdx = v11816;

    // 0x180ce5e37: xor r14, rdi
    r14 = t245;

    // 0x180ce5e3a: imul r14, rsi
    r14 = t246;

    // 0x180ce5e3e: xor r14, rax
    r14 = t247;

    // 0x180ce5e4b: xor rax, r14
    rax = t248;

    // 0x180ce5e4e: mov rsi, rax
    rsi = v11856;

    // 0x180ce5e58: imul r11, r15
    r11 = t249;

    // 0x180ce5e5c: mov r14, r13
    r14 = v11127;

    // 0x180ce5e75: sub rax, r11
    rax = t250;

    // 0x180ce5e78: imul rax, rcx
    rax = v11906;

    // 0x180ce5e7c: mov rcx, rdx
    rcx = v11823;

    // 0x180ce5e7f: or rcx, r8
    rcx = t251;

    // 0x180ce5e82: or rcx, rsi
    rcx = t252;

    // 0x180ce5e8a: sete cl
    rcx = t253;

    // 0x180ce5e8d: or ecx, r12d
    rcx = t254;

    // 0x180ce5e90: and ecx, edi
    rcx = t255;

    // 0x180ce5e92: mov r8, rcx
    r8 = v11947;

    // 0x180ce5ea3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10738;

    // 0x180ce5eae: mov rcx, rsi
    rcx = v11978;

    // 0x180ce5eb5: mov rdi, rsi
    rdi = v11978;

    // 0x180ce5ed0: add rax, r11
    rax = t256;

    // 0x180ce5ed3: mov rcx, rdi
    rcx = v12018;

    // 0x180ce5ed6: sub rcx, rax
    rcx = t257;

    // 0x180ce5ee3: add rdx, rcx
    rdx = t258;

    // 0x180ce5ee6: imul rdx, r8
    rdx = t259;

    // 0x180ce5eea: mov rdi, rdx
    rdi = v12064;

    // 0x180ce5ef7: mov r13, qword ptr [rbp - 0x28]
    r13 = v9730;

    // 0x180ce5efb: mov rsi, r13
    rsi = v12072;

    // 0x180ce5efe: xor rsi, rdx
    rsi = t260;

    // 0x180ce5f01: imul rsi, rdx
    rsi = t261;

    // 0x180ce5f05: mov rcx, rsi
    rcx = v12083;

    // 0x180ce5f08: shr rcx, 0x3c
    rcx = t262;

    // 0x180ce5f0c: mov rbx, rsi
    rbx = v12083;

    // 0x180ce5f0f: shr rbx, 0x20
    rbx = t263;

    // 0x180ce5f13: shr rbx, cl
    rbx = t264;

    // 0x180ce5f16: add rdi, rax
    rdi = t265;

    // 0x180ce5f19: mov r8, rdi
    r8 = v12112;

    // 0x180ce5f1c: xor rbx, rsi
    rbx = t266;

    // 0x180ce5f1f: imul rbx, rdx
    rbx = t267;

    // 0x180ce5f2d: mov rdx, r13
    rdx = v12072;

    // 0x180ce5f30: xor rdx, rax
    rdx = t268;

    // 0x180ce5f33: imul rdx, rax
    rdx = t269;

    // 0x180ce5f37: mov rcx, rdx
    rcx = v12144;

    // 0x180ce5f3a: shr rcx, 0x3c
    rcx = t270;

    // 0x180ce5f3e: mov rsi, rdx
    rsi = v12144;

    // 0x180ce5f41: shr rsi, 0x20
    rsi = t271;

    // 0x180ce5f45: shr rsi, cl
    rsi = t272;

    // 0x180ce5f48: xor rsi, rdx
    rsi = t273;

    // 0x180ce5f4b: imul rsi, rax
    rsi = t274;

    // 0x180ce5f4f: xor rsi, rbx
    rsi = t275;

    // 0x180ce5f5c: xor rax, rsi
    rax = t276;

    // 0x180ce5f69: mov rdi, r13
    rdi = v12072;

    // 0x180ce5f6c: xor rdi, rsi
    rdi = t277;

    // 0x180ce5f6f: imul rdi, rsi
    rdi = t278;

    // 0x180ce5f73: mov rcx, rdi
    rcx = v12211;

    // 0x180ce5f76: shr rcx, 0x3c
    rcx = t279;

    // 0x180ce5f7a: mov rdx, rdi
    rdx = v12211;

    // 0x180ce5f7d: shr rdx, 0x20
    rdx = t280;

    // 0x180ce5f81: shr rdx, cl
    rdx = t281;

    // 0x180ce5f84: xor rdx, rdi
    rdx = t282;

    // 0x180ce5f87: imul rdx, rsi
    rdx = t283;

    // 0x180ce5f8b: xor rdx, rbx
    rdx = t284;

    // 0x180ce5f98: mov rdi, r13
    rdi = v12072;

    // 0x180ce5f9b: xor rdi, rsi
    rdi = t285;

    // 0x180ce5f9e: imul rdi, rsi
    rdi = t286;

    // 0x180ce5fa2: mov rcx, rdi
    rcx = v12269;

    // 0x180ce5fa5: shr rcx, 0x3c
    rcx = t287;

    // 0x180ce5fa9: mov r11, rdi
    r11 = v12269;

    // 0x180ce5fac: shr r11, 0x20
    r11 = t288;

    // 0x180ce5fb0: shr r11, cl
    r11 = t289;

    // 0x180ce5fbd: xor rcx, rdx
    rcx = t290;

    // 0x180ce5fc0: or rcx, rax
    rcx = t291;

    // 0x180ce5fc3: xor r11, rdi
    r11 = t292;

    // 0x180ce5fc6: imul r11, rsi
    r11 = t293;

    // 0x180ce5fca: xor r11, rbx
    r11 = t294;

    // 0x180ce5fd7: xor rax, r11
    rax = t295;

    // 0x180ce5fda: mov r12, r14
    r12 = v11880;

    // 0x180ce5fe7: mov r14, qword ptr [rbp - 8]
    r14 = v10498;

    // 0x180ce5ff8: sub r11, r8
    r11 = t296;

    // 0x180ce6002: imul r11, rdx
    r11 = v12367;

    // 0x180ce6008: or rax, rcx
    rax = t297;

    // 0x180ce600b: sete dl
    rdx = t298;

    // 0x180ce6018: mov rdi, r13
    rdi = v12072;

    // 0x180ce601b: xor rdi, rsi
    rdi = t299;

    // 0x180ce601e: imul rdi, rsi
    rdi = t300;

    // 0x180ce6022: mov rcx, rdi
    rcx = v12419;

    // 0x180ce6025: shr rcx, 0x3c
    rcx = t301;

    // 0x180ce6029: mov rax, rdi
    rax = v12419;

    // 0x180ce602c: shr rax, 0x20
    rax = t302;

    // 0x180ce6030: shr rax, cl
    rax = t303;

    // 0x180ce6033: and r14d, edx
    r14 = t304;

    // 0x180ce603a: xor rax, rdi
    rax = t305;

    // 0x180ce603d: imul rax, rsi
    rax = t306;

    // 0x180ce6041: xor rax, rbx
    rax = t307;

    // 0x180ce6044: sub rax, r8
    rax = t308;

    // 0x180ce6047: mov r13, r8
    r13 = v12120;

    // 0x180ce604e: sub rax, r11
    rax = t309;

    // 0x180ce605b: mov r8, qword ptr [rbp - 0x30]
    r8 = v10336;

    // 0x180ce605f: mov rdi, r8
    rdi = v12516;

    // 0x180ce6069: mov rcx, rdi
    rcx = v12527;

    // 0x180ce6070: mov r15, rdi
    r15 = v12527;

    // 0x180ce6084: add r10, rax
    r10 = t310;

    // 0x180ce6098: mov rdx, r8
    rdx = v12516;

    // 0x180ce60a2: mov rcx, rdx
    rcx = v12588;

    // 0x180ce60a9: mov rdi, rdx
    rdi = v12588;

    // 0x180ce60d4: mov rdx, r8
    rdx = v12516;

    // 0x180ce60de: mov rcx, rdx
    rcx = v12655;

    // 0x180ce60e5: mov rdi, rdx
    rdi = v12655;

    // 0x180ce6106: imul r10, r14
    r10 = t311;

    // 0x180ce610d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10439;

    // 0x180ce6114: lea rax, [r11 + r10]
    rax = t312;

    // 0x180ce6118: add rax, r13
    rax = t313;

    // 0x180ce6125: sub rdx, rax
    rdx = t314;

    // 0x180ce6140: mov r14, r8
    r14 = v12516;

    // 0x180ce614a: mov rcx, r14
    rcx = v12772;

    // 0x180ce6151: mov r12, r14
    r12 = v12772;

    // 0x180ce6182: mov rcx, qword ptr [rcx + r9]
    rcx = v10147;

    // 0x180ce619f: mov rcx, r8
    rcx = v12869;

    // 0x180ce61a6: mov rsi, r8
    rsi = v12869;

    // 0x180ce61c7: mov rcx, rsi
    rcx = v12918;

    // 0x180ce61ca: sub rcx, qword ptr [rbp - 0x10]
    rcx = t315;

    // 0x180ce61ce: sub rcx, r11
    rcx = t316;

    // 0x180ce61d1: sub rcx, r10
    rcx = t317;

    // 0x180ce61d4: sub rcx, rdx
    rcx = v12954;

    // 0x180ce61e1: add rsi, rcx
    rsi = t318;

    // 0x180ce61e4: add rax, qword ptr [rbp - 0xb8]
    rax = t319;

    // 0x180ce61eb: add rax, rdx
    rax = v12980;

    // 0x180ce61f8: add rcx, rax
    rcx = t320;

    // 0x180ce6206: add rcx, rsi
    rcx = v12998;

    // 0x180ce6210: mov rax, qword ptr [rbp - 0x50]
    rax = v10655;

    // 0x180ce6214: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9730;

    // 0x180ce6218: sub rax, rcx
    rax = t321;

    // 0x180ce621b: or r13, r14
    r13 = v12900;

    // 0x180ce6222: mov r8, r13
    r8 = v13052;

    // 0x180ce6225: add rax, rcx
    rax = v13042;

    // 0x180ce6236: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11880;

    // 0x180ce6240: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9732;

    // 0x180ce6244: sub rdx, rax
    rdx = t322;

    // 0x180ce6251: add rcx, rdx
    rcx = t323;

    // 0x180ce6256: mov r10, rsi
    r10 = v13086;

    // 0x180ce6263: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10468;

    // 0x180ce6267: or rsi, r13
    rsi = v13123;

    // 0x180ce626a: mov rdi, qword ptr [rbp - 8]
    rdi = v12449;

    // 0x180ce626e: or rsi, rdi
    rsi = v13139;

    // 0x180ce6275: mov rdx, r8
    rdx = v13063;

    // 0x180ce6278: mov r14, r8
    r14 = v13063;

    // 0x180ce627f: or rdx, rsi
    rdx = v13141;

    // 0x180ce6282: imul rdx, rcx
    rdx = t324;

    // 0x180ce6293: add rcx, rdx
    rcx = t325;

    // 0x180ce62ab: mov rdx, rax
    rdx = v13216;

    // 0x180ce62bc: mov rax, qword ptr [rbp - 0x48]
    rax = v9779;

    // 0x180ce62c0: imul rbx, rax
    rbx = t326;

    // 0x180ce62c4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10080;

    // 0x180ce62cb: sub rax, rsi
    rax = t327;

    // 0x180ce62ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v11947;

    // 0x180ce62d2: mov rcx, r11
    rcx = v13255;

    // 0x180ce62d5: mov r9, qword ptr [rbp - 0x80]
    r9 = v11886;

    // 0x180ce62d9: or rcx, r9
    rcx = t328;

    // 0x180ce62dc: imul rcx, rax
    rcx = t329;

    // 0x180ce62e0: sub rdx, rsi
    rdx = t330;

    // 0x180ce62e3: sub rdx, rcx
    rdx = t331;

    // 0x180ce62e6: mov r8, qword ptr [rbp - 0x78]
    r8 = v12375;

    // 0x180ce62ea: imul rdx, r8
    rdx = v13280;

    // 0x180ce62ee: add rsi, rcx
    rsi = t332;

    // 0x180ce62f1: add rcx, rdx
    rcx = t333;

    // 0x180ce62f4: sub rax, rcx
    rax = t334;

    // 0x180ce62f7: sub rbx, rsi
    rbx = t335;

    // 0x180ce62fa: lea rcx, [rsi + rdx]
    rcx = t336;

    // 0x180ce62fe: sub rbx, rdx
    rbx = t337;

    // 0x180ce6301: imul rax, rdi
    rax = t338;

    // 0x180ce6305: add rcx, rax
    rcx = t339;

    // 0x180ce6308: sub rbx, rax
    rbx = t340;

    // 0x180ce630f: add rbx, rcx
    rbx = v13340;

    // 0x180ce6330: mov r10, qword ptr [rbp - 0x108]
    r10 = v10054;

    // 0x180ce6337: xor rcx, r10
    rcx = t341;

    // 0x180ce6344: mov r12, qword ptr [rbp - 0x118]
    r12 = v9857;

    // 0x180ce634b: imul rdx, r12
    rdx = t342;

    // 0x180ce634f: sub r12, rcx
    r12 = t343;

    // 0x180ce6352: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11603;

    // 0x180ce6359: or rsi, r9
    rsi = t344;

    // 0x180ce635c: mov r14, r9
    r14 = v13259;

    // 0x180ce635f: imul rsi, r12
    rsi = t345;

    // 0x180ce6363: lea rax, [rsi + rcx]
    rax = t346;

    // 0x180ce6367: sub rdx, rax
    rdx = t347;

    // 0x180ce636a: imul rdx, r11
    rdx = t348;

    // 0x180ce636e: mov r15, r11
    r15 = v13255;

    // 0x180ce6371: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10000;

    // 0x180ce6378: sub rdi, rax
    rdi = t349;

    // 0x180ce637b: add rax, rdx
    rax = t350;

    // 0x180ce637e: sub rdi, rdx
    rdi = t351;

    // 0x180ce6381: add rdx, rsi
    rdx = t352;

    // 0x180ce6384: sub r12, rdx
    r12 = t353;

    // 0x180ce6387: mov rdx, rdi
    rdx = v13472;

    // 0x180ce638a: mov rdi, r8
    rdi = v13288;

    // 0x180ce638d: imul rdx, r8
    rdx = v13496;

    // 0x180ce6391: add rax, rdx
    rax = t354;

    // 0x180ce6394: sub r12, rdx
    r12 = t355;

    // 0x180ce6397: mov r8, qword ptr [rbp - 0x10]
    r8 = v13063;

    // 0x180ce639b: mov rdx, r8
    rdx = v13520;

    // 0x180ce639e: mov r11, qword ptr [rbp - 8]
    r11 = v12449;

    // 0x180ce63a2: or rdx, r11
    rdx = v13524;

    // 0x180ce63a5: imul r12, rdx
    r12 = t356;

    // 0x180ce63a9: add r12, rax
    r12 = t357;

    // 0x180ce63ac: mov rax, qword ptr [rbp - 0x38]
    rax = v10738;

    // 0x180ce63b0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10013;

    // 0x180ce63b7: sub rax, rdx
    rax = t358;

    // 0x180ce63be: add rax, rdx
    rax = v13547;

    // 0x180ce63c5: mov rax, qword ptr [rbp - 0x30]
    rax = v10336;

    // 0x180ce63c9: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10028;

    // 0x180ce63d0: sub rax, rdx
    rax = t359;

    // 0x180ce63d7: mov rbx, r8
    rbx = v13520;

    // 0x180ce63da: add rax, rdx
    rax = v13582;

    // 0x180ce63e1: mov r8, qword ptr [rbp - 0x90]
    r8 = v9918;

    // 0x180ce63e8: mov edx, r8d
    rdx = t360;

    // 0x180ce63eb: mov r9, qword ptr [rbp - 0x128]
    r9 = v10041;

    // 0x180ce63f2: mov rsi, r9
    rsi = v13622;

    // 0x180ce63f5: sub rsi, rdx
    rsi = t361;

    // 0x180ce63f8: mov rax, rdi
    rax = v13498;

    // 0x180ce63fe: or rax, r11
    rax = t362;

    // 0x180ce6401: or rax, r15
    rax = t363;

    // 0x180ce6404: imul rsi, rax
    rsi = t364;

    // 0x180ce6408: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10681;

    // 0x180ce640c: sub rdi, rdx
    rdi = t365;

    // 0x180ce640f: add rdx, rsi
    rdx = t366;

    // 0x180ce6412: sub rdi, rsi
    rdi = t367;

    // 0x180ce6419: add rdi, rdx
    rdi = v13671;

    // 0x180ce6420: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10668;

    // 0x180ce6424: sub rdx, r10
    rdx = t368;

    // 0x180ce642b: add rdx, r10
    rdx = v13398;

    // 0x180ce6432: mov rsi, qword ptr [rbp - 0x130]
    rsi = v10067;

    // 0x180ce6439: sub rsi, rcx
    rsi = t369;

    // 0x180ce643c: imul rsi, rax
    rsi = t370;

    // 0x180ce6440: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10694;

    // 0x180ce6444: sub rdx, rcx
    rdx = t371;

    // 0x180ce6447: sub rdx, rsi
    rdx = t372;

    // 0x180ce644e: add rdx, rsi
    rdx = v13753;

    // 0x180ce6451: add rdx, rcx
    rdx = t373;

    // 0x180ce6458: mov rax, r8
    rax = v13617;

    // 0x180ce645b: shr rax, 0x1a
    rax = t374;

    // 0x180ce645f: shl eax, 6
    rax = t375;

    // 0x180ce6462: mov r14, r8
    r14 = v13617;

    // 0x180ce6465: mov ecx, r8d
    rcx = t376;

    // 0x180ce6468: mov edx, r8d
    rdx = t377;

    // 0x180ce646b: shr r8d, 0x14
    r8 = t378;

    // 0x180ce646f: and r8d, 0x3f
    r8 = t379;

    // 0x180ce6473: or r8d, eax
    r8 = t380;

    // 0x180ce6476: sub r14, qword ptr [rbp - 0x20]
    r14 = t381;

    // 0x180ce647a: or r13, qword ptr [rbp - 0xb0]
    r13 = v10556;

    // 0x180ce6481: or r13, r15
    r13 = v13452;

    // 0x180ce6484: imul r13, r14
    r13 = t382;

    // 0x180ce6488: and ecx, 0x1fff
    rcx = t383;

    // 0x180ce648e: shl ecx, 6
    rcx = t384;

    // 0x180ce6491: shl edx, 6
    rdx = t385;

    // 0x180ce6494: and edx, 0x3f80000
    rdx = t386;

    // 0x180ce649a: or edx, ecx
    rdx = t387;

    // 0x180ce649c: mov rsi, r9
    rsi = v13622;

    // 0x180ce649f: mov r10, r9
    r10 = v13622;

    // 0x180ce64a6: mov eax, edx
    rax = t387;

    // 0x180ce64a8: shr eax, 1
    rax = t388;

    // 0x180ce64ac: adc r8d, 0
    r8 = t389;

    // 0x180ce64b0: mov ecx, r8d
    rcx = t389;

    // 0x180ce64b3: shl ecx, 0x19
    rcx = t390;

    // 0x180ce64b6: or ecx, eax
    rcx = t391;

    // 0x180ce64b8: mov eax, ecx
    rax = t391;

    // 0x180ce64ba: lea edi, [rcx + rsi]
    rdi = t391;

    // 0x180ce64bf: mov edx, edi
    rdx = t391;

    // 0x180ce64c1: sub edi, ecx
    rdi = t391;

    // 0x180ce64c3: mov esi, edi
    rsi = t391;

    // 0x180ce64c5: shl rdi, 0x1b
    rdi = t392;

    // 0x180ce64d2: or rcx, rdi
    rcx = v14000;

    // 0x180ce64d5: and eax, 0x7ffffe0
    rax = t393;

    // 0x180ce64e0: and edx, r15d
    rdx = t394;

    // 0x180ce64e3: and esi, r15d
    rsi = t395;

    // 0x180ce64e6: mov rdi, r9
    rdi = v13622;

    // 0x180ce64ed: shr r8d, 2
    r8 = t396;

    // 0x180ce64f1: mov ebx, r8d
    rbx = t396;

    // 0x180ce64fe: adc r8w, di
    r8 = t397;

    // 0x180ce6502: sub r8d, ebx
    r8 = t398;

    // 0x180ce6505: shl r8, 0x36
    r8 = t399;

    // 0x180ce650d: sub r10d, ecx
    r10 = t400;

    // 0x180ce651a: and rcx, rax
    rcx = t401;

    // 0x180ce651d: or rcx, r8
    rcx = t402;

    // 0x180ce652a: and rsi, rcx
    rsi = t403;

    // 0x180ce652d: shr rcx, 0x23
    rcx = t404;

    // 0x180ce653b: mov rax, rcx
    rax = v14164;

    // 0x180ce653e: mul rdx
    rax = t405;
    rdx = t406;

    // 0x180ce6541: mov rdi, rax
    rdi = v14175;

    // 0x180ce6544: mov r8, rdx
    r8 = v14176;

    // 0x180ce6547: imul eax, ecx, 0x35
    rax = t407;

    // 0x180ce654a: add r8d, eax
    r8 = t408;

    // 0x180ce6557: mov rax, rsi
    rax = v14157;

    // 0x180ce655a: mul rcx
    rax = t409;
    rdx = t410;

    // 0x180ce655d: add r10d, edx
    r10 = t411;

    // 0x180ce6560: add rax, rdi
    rax = t412;

    // 0x180ce6563: adc r10d, r8d
    r10 = t413;

    // 0x180ce656b: mov edx, eax
    rdx = t414;

    // 0x180ce656d: and edx, ecx
    rdx = t415;

    // 0x180ce656f: add edx, edx
    rdx = t416;

    // 0x180ce6571: lea r9d, [rax + rcx]
    r9 = t417;

    // 0x180ce6575: and r9d, r15d
    r9 = t418;

    // 0x180ce6578: neg edx
    rdx = t419;

    // 0x180ce657a: lea esi, [rax + rdx]
    rsi = t420;

    // 0x180ce657d: add esi, 0xa94d2b
    rsi = t421;

    // 0x180ce6583: and esi, r15d
    rsi = t422;

    // 0x180ce6586: mov rdi, rax
    rdi = v14216;

    // 0x180ce6589: shr rdi, 0x1b
    rdi = t423;

    // 0x180ce658d: mov rdx, rax
    rdx = v14216;

    // 0x180ce6590: shr rdx, 0x1a
    rdx = t424;

    // 0x180ce6594: and edx, 0x3aca34
    rdx = t425;

    // 0x180ce65a0: setb r8b
    r8 = t426;

    // 0x180ce65a9: seta bl
    rbx = t427;

    // 0x180ce65ac: add edi, r8d
    rdi = t428;

    // 0x180ce65b4: add ecx, edi
    rcx = t429;

    // 0x180ce65b6: mov r9d, ecx
    r9 = t429;

    // 0x180ce65b9: and r9d, r15d
    r9 = t430;

    // 0x180ce65bc: sub ecx, edx
    rcx = t431;

    // 0x180ce65be: sub ecx, ebx
    rcx = t432;

    // 0x180ce65c0: mov r11d, ecx
    r11 = t432;

    // 0x180ce65c3: and r11d, r15d
    r11 = t433;

    // 0x180ce65c6: shl rcx, 0x1b
    rcx = t434;

    // 0x180ce65ca: or rcx, rsi
    rcx = t435;

    // 0x180ce65cd: shl r10d, 0xa
    r10 = t436;

    // 0x180ce65d1: mov r15, rax
    r15 = v14216;

    // 0x180ce65d4: shr r15, 0x36
    r15 = t437;

    // 0x180ce65d8: or r15d, r10d
    r15 = t438;

    // 0x180ce65db: shr rax, 0x35
    rax = t439;

    // 0x180ce65df: and eax, 0x11e
    rax = t440;

    // 0x180ce65ec: sete sil
    rsi = t441;

    // 0x180ce65f0: and esi, r8d
    rsi = t442;

    // 0x180ce65fe: setb dil
    rdi = t443;

    // 0x180ce6602: or edi, esi
    rdi = t444;

    // 0x180ce6606: or edx, ebx
    rdx = t445;

    // 0x180ce6608: sete sil
    rsi = t446;

    // 0x180ce660c: and esi, ebx
    rsi = t447;

    // 0x180ce6613: seta dl
    rdx = t448;

    // 0x180ce6616: or edx, esi
    rdx = t449;

    // 0x180ce6618: or edx, eax
    rdx = t450;

    // 0x180ce661a: add edi, r15d
    rdi = t451;

    // 0x180ce661d: sub edi, edx
    rdi = t452;

    // 0x180ce6629: and rcx, rax
    rcx = t453;

    // 0x180ce662c: add edi, 0x28f
    rdi = t454;

    // 0x180ce6632: shl rdi, 0x36
    rdi = t455;

    // 0x180ce6636: mov r8, qword ptr [rbp - 0x20]
    r8 = v12845;

    // 0x180ce663a: lea rax, [r8 + r13]
    rax = t456;

    // 0x180ce663e: sub rcx, rax
    rcx = t457;

    // 0x180ce6641: add rcx, rdi
    rcx = t458;

    // 0x180ce6644: mov r15, qword ptr [rbp - 0x78]
    r15 = v12375;

    // 0x180ce6648: imul rcx, r15
    rcx = v14631;

    // 0x180ce664c: add r13, rcx
    r13 = t459;

    // 0x180ce664f: sub r14, r13
    r14 = t460;

    // 0x180ce6652: mov r10, qword ptr [rbp - 8]
    r10 = v12449;

    // 0x180ce6656: imul r14, r10
    r14 = t461;

    // 0x180ce665a: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9983;

    // 0x180ce6661: sub rdx, rax
    rdx = t462;

    // 0x180ce6664: sub rdx, r14
    rdx = t463;

    // 0x180ce6667: sub rdx, rcx
    rdx = t464;

    // 0x180ce666a: add rcx, rax
    rcx = t465;

    // 0x180ce666d: add rcx, r14
    rcx = t466;

    // 0x180ce6670: mov r13, qword ptr [rbp - 0x10]
    r13 = v13063;

    // 0x180ce6678: add rcx, rdx
    rcx = v14701;

    // 0x180ce667b: mov rax, qword ptr [rbp - 0x158]
    rax = v10387;

    // 0x180ce6682: add rax, qword ptr [rbp - 0x98]
    rax = t467;

    // 0x180ce6689: imul rax, qword ptr [rbp - 0x58]
    rax = t468;

    // 0x180ce668e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v10408;

    // 0x180ce6695: sub rdx, rax
    rdx = t469;

    // 0x180ce6698: add rax, qword ptr [rbp - 0x40]
    rax = t470;

    // 0x180ce66a0: add rax, rdx
    rax = v14747;

    // 0x180ce66a3: mov rdi, rax
    rdi = v14759;

    // 0x180ce66a6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11856;

    // 0x180ce66ad: or rdx, qword ptr [rbp - 0xf0]
    rdx = t471;

    // 0x180ce66b6: or rdx, qword ptr [rbp - 0xf8]
    rdx = t472;

    // 0x180ce66bd: setne al
    rax = t473;

    // 0x180ce66c2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v11065;

    // 0x180ce66d0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9598;

    // 0x180ce66d7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v13021;

    // 0x180ce66e1: mov r9, qword ptr [rbp - 0x50]
    r9 = v13065;

    // 0x180ce66e9: mov r9, qword ptr [rbp - 0x28]
    r9 = v13195;

    // 0x180ce66f1: mov r9, qword ptr [rbp - 0x48]
    r9 = v13360;

    // 0x180ce6700: mov r9, qword ptr [rbp - 0x38]
    r9 = v13561;

    // 0x180ce670b: mov r9, qword ptr [rbp - 0x30]
    r9 = v13598;

    // 0x180ce6716: mov r9, qword ptr [rbp - 0x60]
    r9 = v13691;

    // 0x180ce6721: mov r9, qword ptr [rbp - 0x68]
    r9 = v13724;

    // 0x180ce672c: mov r9, qword ptr [rbp - 0x70]
    r9 = v13787;

    // 0x180ce6745: mov r12, rsi
    r12 = v14810;

    // 0x180ce674b: and eax, edx
    rax = t474;

    // 0x180ce674d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10556;

    // 0x180ce6754: or rcx, r15
    rcx = v14639;

    // 0x180ce6757: or rcx, r10
    rcx = t475;

    // 0x180ce675a: mov r14, r10
    r14 = v14661;

    // 0x180ce675d: or rcx, r13
    rcx = v14983;

    // 0x180ce6760: or rcx, rax
    rcx = t476;

    // 0x180ce676d: imul rax, rcx
    rax = t477;

    // 0x180ce677b: add rcx, rax
    rcx = t478;

    // 0x180ce677e: imul rcx, qword ptr [rbp - 0x170]
    rcx = t479;

    // 0x180ce6797: mov r10, qword ptr [rbp - 0x88]
    r10 = v11880;

    // 0x180ce67ae: mov r9, qword ptr [rbp - 0x80]
    r9 = v11886;

    // 0x180ce67b2: imul rcx, r9
    rcx = v15050;

    // 0x180ce67c3: mov r11, qword ptr [rbp - 0x18]
    r11 = v11947;

    // 0x180ce67c7: imul rax, r11
    rax = t480;

    // 0x180ce67cb: mov rdx, r8
    rdx = v14619;

    // 0x180ce67d1: sub rdx, rax
    rdx = t481;

    // 0x180ce67d4: mov rsi, rdx
    rsi = v15090;

    // 0x180ce67e1: add rdx, rsi
    rdx = t482;

    // 0x180ce67e4: add rax, rcx
    rax = t483;

    // 0x180ce67f1: add rcx, rax
    rcx = t484;

    // 0x180ce67f8: add rcx, rdx
    rcx = v15120;

    // 0x180ce6803: mov rdi, qword ptr [rbp - 0x178]
    rdi = v9745;

    // 0x180ce680a: mov rcx, rdi
    rcx = v15151;

    // 0x180ce680d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v11439;

    // 0x180ce6814: sub rcx, rdx
    rcx = t485;

    // 0x180ce6821: add rax, rcx
    rax = t486;

    // 0x180ce6824: imul rax, r9
    rax = v15167;

    // 0x180ce6828: add rax, rdx
    rax = t487;

    // 0x180ce682b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12018;

    // 0x180ce6832: sub rdx, rax
    rdx = t488;

    // 0x180ce683f: add rcx, rdx
    rcx = t489;

    // 0x180ce684f: imul rcx, r11
    rcx = t490;

    // 0x180ce6853: sub rdx, rax
    rdx = t491;

    // 0x180ce6856: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9717;

    // 0x180ce685d: sub rdx, rcx
    rdx = t492;

    // 0x180ce6860: sub rdx, r8
    rdx = t493;

    // 0x180ce686d: add rsi, rdx
    rsi = t494;

    // 0x180ce6870: add rax, r8
    rax = t495;

    // 0x180ce6873: add rax, rcx
    rax = t496;

    // 0x180ce6880: add rcx, rax
    rcx = t497;

    // 0x180ce6887: add rcx, rsi
    rcx = v15274;

    // 0x180ce68ae: mov r10, rdi
    r10 = v15151;

    // 0x180ce68be: add rcx, rax
    rcx = v15331;

    // 0x180ce68d3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11603;

    // 0x180ce68da: imul rax, rcx
    rax = t498;

    // 0x180ce68e8: imul rdx, rcx
    rdx = t499;

    // 0x180ce68f6: add rcx, rdx
    rcx = t500;

    // 0x180ce68f9: imul rcx, r9
    rcx = v15374;

    // 0x180ce68fd: sub rdx, rcx
    rdx = t501;

    // 0x180ce690a: add rsi, rdx
    rsi = t502;

    // 0x180ce690d: imul rsi, r11
    rsi = t503;

    // 0x180ce6911: sub rdx, rsi
    rdx = t504;

    // 0x180ce691e: add rdi, rdx
    rdi = t505;

    // 0x180ce6921: imul rdi, r15
    rdi = v15418;

    // 0x180ce6925: sub rdx, rdi
    rdx = t506;

    // 0x180ce6932: add r8, rdx
    r8 = t507;

    // 0x180ce6935: imul r8, r14
    r8 = t508;

    // 0x180ce6939: sub rdx, r8
    rdx = t509;

    // 0x180ce6946: add r9, rdx
    r9 = t510;

    // 0x180ce694d: add rax, r10
    rax = t511;

    // 0x180ce6950: add rax, rcx
    rax = t512;

    // 0x180ce6953: add rax, rsi
    rax = t513;

    // 0x180ce6956: add rax, rdi
    rax = t514;

    // 0x180ce6959: add rax, r8
    rax = t515;

    // 0x180ce695c: add rax, r9
    rax = v15506;

    // 0x180ce6969: add rcx, rax
    rcx = t516;

    // 0x180ce696c: add rcx, rbx
    rcx = t517;

    // 0x180ce6976: pop rbp
    rbp = v8638;

    // 0x1803d5d65: mov rsp, r12
    rsp = v14962;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14825;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14838;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14851;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13537;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8787;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8604;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14875;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8916;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14888;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14901;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14914;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14927;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14715;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14767;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15022;

    // 0x1803d5d75: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t525;
    *(uint8_t*)0x7fff001fee7e = t526;
    *(uint8_t*)0x7fff001fee7d = t527;
    *(uint8_t*)0x7fff001fee7c = t528;
    *(uint8_t*)0x7fff001fee7b = t529;
    *(uint8_t*)0x7fff001fee7a = t530;
    *(uint8_t*)0x7fff001fee79 = t531;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t539;
    *(uint8_t*)0x7fff001feebe = t540;
    *(uint8_t*)0x7fff001feebd = t541;
    *(uint8_t*)0x7fff001feebc = t542;
    *(uint8_t*)0x7fff001feebb = t543;
    *(uint8_t*)0x7fff001feeba = t544;
    *(uint8_t*)0x7fff001feeb9 = t545;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t546;
    *(uint8_t*)0x7fff001feec6 = t547;
    *(uint8_t*)0x7fff001feec5 = t548;
    *(uint8_t*)0x7fff001feec4 = t549;
    *(uint8_t*)0x7fff001feec3 = t550;
    *(uint8_t*)0x7fff001feec2 = t551;
    *(uint8_t*)0x7fff001feec1 = t552;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t553;
    *(uint8_t*)0x7fff001feee6 = t554;
    *(uint8_t*)0x7fff001feee5 = t555;
    *(uint8_t*)0x7fff001feee4 = t556;
    *(uint8_t*)0x7fff001feee3 = t557;
    *(uint8_t*)0x7fff001feee2 = t558;
    *(uint8_t*)0x7fff001feee1 = t559;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t560;
    *(uint8_t*)0x7fff001feefe = t561;
    *(uint8_t*)0x7fff001feefd = t562;
    *(uint8_t*)0x7fff001feefc = t563;
    *(uint8_t*)0x7fff001feefb = t564;
    *(uint8_t*)0x7fff001feefa = t565;
    *(uint8_t*)0x7fff001feef9 = t566;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t567;
    *(uint8_t*)0x7fff001fef0e = t568;
    *(uint8_t*)0x7fff001fef0d = t569;
    *(uint8_t*)0x7fff001fef0c = t570;
    *(uint8_t*)0x7fff001fef0b = t571;
    *(uint8_t*)0x7fff001fef0a = t572;
    *(uint8_t*)0x7fff001fef09 = t573;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t581;
    *(uint8_t*)0x7fff001fef66 = t582;
    *(uint8_t*)0x7fff001fef65 = t583;
    *(uint8_t*)0x7fff001fef64 = t584;
    *(uint8_t*)0x7fff001fef63 = t585;
    *(uint8_t*)0x7fff001fef62 = t586;
    *(uint8_t*)0x7fff001fef61 = t587;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t588;
    *(uint8_t*)0x7fff001fef7e = t589;
    *(uint8_t*)0x7fff001fef7d = t590;
    *(uint8_t*)0x7fff001fef7c = t591;
    *(uint8_t*)0x7fff001fef7b = t592;
    *(uint8_t*)0x7fff001fef7a = t593;
    *(uint8_t*)0x7fff001fef79 = t594;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t595;
    *(uint8_t*)0x7fff001fefbe = t596;
    *(uint8_t*)0x7fff001fefbd = t597;
    *(uint8_t*)0x7fff001fefbc = t598;
    *(uint8_t*)0x7fff001fefbb = t599;
    *(uint8_t*)0x7fff001fefba = t600;
    *(uint8_t*)0x7fff001fefb9 = t601;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f2d01: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18100991d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18100992e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ce56f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t595;
    *(uint8_t*)0x7fff001fee36 = t596;
    *(uint8_t*)0x7fff001fee35 = t597;
    *(uint8_t*)0x7fff001fee34 = t598;
    *(uint8_t*)0x7fff001fee33 = t599;
    *(uint8_t*)0x7fff001fee32 = t600;
    *(uint8_t*)0x7fff001fee31 = t601;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ce5702: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x180ce5713: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t602;
    *(uint8_t*)0x7fff001fedf6 = t603;
    *(uint8_t*)0x7fff001fedf5 = t604;
    *(uint8_t*)0x7fff001fedf4 = t605;
    *(uint8_t*)0x7fff001fedf3 = t606;
    *(uint8_t*)0x7fff001fedf2 = t607;
    *(uint8_t*)0x7fff001fedf1 = t608;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x180ce571c: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v2820;

    // 0x180ce5738: cmp r15, rax
    *(bytes<0>*)<sym> = 0x68fc06c11ecf1828;

    // 0x180ce5744: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t609;
    *(uint8_t*)0x7fff001fedee = t610;
    *(uint8_t*)0x7fff001feded = t611;
    *(uint8_t*)0x7fff001fedec = t612;
    *(uint8_t*)0x7fff001fedeb = t613;
    *(uint8_t*)0x7fff001fedea = t614;
    *(uint8_t*)0x7fff001fede9 = t615;
    *(uint64_t*)0x7fff001fede8 = v2854;

    // 0x180ce574d: mov edx, edi
    *(bytes<0>*)<sym> = t616;

    // 0x180ce574f: and edx, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x180ce5751: lea eax, [rdi + 8]
    *(bytes<0>*)<sym> = t618;

    // 0x180ce5754: and eax, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x180ce575c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t620;
    *(uint8_t*)0x7fff001fee0e = t621;
    *(uint8_t*)0x7fff001fee0d = t622;
    *(uint8_t*)0x7fff001fee0c = t623;
    *(uint8_t*)0x7fff001fee0b = t624;
    *(uint8_t*)0x7fff001fee0a = t625;
    *(uint8_t*)0x7fff001fee09 = t626;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x180ce5764: mov edi, esi
    *(bytes<0>*)<sym> = t627;

    // 0x180ce5766: and edi, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x180ce5768: cmp eax, edx
    *(bytes<0>*)<sym> = t629;

    // 0x180ce5772: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t630;
    *(uint8_t*)0x7fff001fed1e = t631;
    *(uint8_t*)0x7fff001fed1d = t632;
    *(uint8_t*)0x7fff001fed1c = t633;
    *(uint8_t*)0x7fff001fed1b = t634;
    *(uint8_t*)0x7fff001fed1a = t635;
    *(uint8_t*)0x7fff001fed19 = t636;
    *(uint64_t*)0x7fff001fed18 = v2932;

    // 0x180ce5779: adc esi, 0
    *(bytes<0>*)<sym> = t637;

    // 0x180ce577c: and ecx, esi
    *(bytes<0>*)<sym> = t638;

    // 0x180ce578c: cmp ecx, edi
    *(bytes<0>*)<sym> = t639;

    // 0x180ce5796: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2993;

    // 0x180ce57a0: movzx ecx, dl
    *(bytes<0>*)<sym> = t640;
    *(bytes<0>*)<sym> = t641;

    // 0x180ce57d6: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v3058;

    // 0x180ce57e5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t642;
    *(uint8_t*)0x7fff001fed26 = t643;
    *(uint8_t*)0x7fff001fed25 = t644;
    *(uint8_t*)0x7fff001fed24 = t645;
    *(uint8_t*)0x7fff001fed23 = t646;
    *(uint8_t*)0x7fff001fed22 = t647;
    *(uint8_t*)0x7fff001fed21 = t648;
    *(uint64_t*)0x7fff001fed20 = v3075;

    // 0x180ce57f4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t649;
    *(uint8_t*)0x7fff001fed96 = t650;
    *(uint8_t*)0x7fff001fed95 = t651;
    *(uint8_t*)0x7fff001fed94 = t652;
    *(uint8_t*)0x7fff001fed93 = t653;
    *(uint8_t*)0x7fff001fed92 = t654;
    *(uint8_t*)0x7fff001fed91 = t655;
    *(uint64_t*)0x7fff001fed90 = v3088;

    // 0x180ce580b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t656;
    *(uint8_t*)0x7fff001fed16 = t657;
    *(uint8_t*)0x7fff001fed15 = t658;
    *(uint8_t*)0x7fff001fed14 = t659;
    *(uint8_t*)0x7fff001fed13 = t660;
    *(uint8_t*)0x7fff001fed12 = t661;
    *(uint8_t*)0x7fff001fed11 = t662;
    *(uint64_t*)0x7fff001fed10 = v3103;

    // 0x180ce581a: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3116;

    // 0x180ce5829: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t663;
    *(uint8_t*)0x7fff001fed2e = t664;
    *(uint8_t*)0x7fff001fed2d = t665;
    *(uint8_t*)0x7fff001fed2c = t666;
    *(uint8_t*)0x7fff001fed2b = t667;
    *(uint8_t*)0x7fff001fed2a = t668;
    *(uint8_t*)0x7fff001fed29 = t669;
    *(uint64_t*)0x7fff001fed28 = v3129;

    // 0x180ce5838: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t670;
    *(uint8_t*)0x7fff001fed06 = t671;
    *(uint8_t*)0x7fff001fed05 = t672;
    *(uint8_t*)0x7fff001fed04 = t673;
    *(uint8_t*)0x7fff001fed03 = t674;
    *(uint8_t*)0x7fff001fed02 = t675;
    *(uint8_t*)0x7fff001fed01 = t676;
    *(uint64_t*)0x7fff001fed00 = v3142;

    // 0x180ce584f: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3157;

    // 0x180ce589a: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed70 = v3222;

    // 0x180ce5954: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3411;

    // 0x180ce5970: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3441;

    // 0x180ce5984: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v3462;

    // 0x180ce5992: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v3483;

    // 0x180ce59ba: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x916f637535cf3ebd;

    // 0x180ce59c1: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3543;

    // 0x180ce59d1: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x916f637535cf3ebe;

    // 0x180ce59db: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3573;

    // 0x180ce59eb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe4ad50939a5326c4;

    // 0x180ce5a01: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe4ad50939a5326c3;

    // 0x180ce5a08: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3631;

    // 0x180ce5a1f: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x180ce5a29: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t677;
    *(uint8_t*)0x7fff001fed9e = t678;
    *(uint8_t*)0x7fff001fed9d = t679;
    *(uint8_t*)0x7fff001fed9c = t680;
    *(uint8_t*)0x7fff001fed9b = t681;
    *(uint8_t*)0x7fff001fed9a = t682;
    *(uint8_t*)0x7fff001fed99 = t683;
    *(uint64_t*)0x7fff001fed98 = v3155;

    // 0x180ce5a5e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3730;

    // 0x180ce5a66: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3743;

    // 0x180ce5a6e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3756;

    // 0x180ce5a76: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3769;

    // 0x180ce5a84: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3514;

    // 0x180ce5afa: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3813;

    // 0x180ce5b6a: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v4053;

    // 0x180ce5bb4: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4140;

    // 0x180ce5cea: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v4514;

    // 0x180ce5d41: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58c6be004aa5cc02;

    // 0x180ce5d75: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4677;

    // 0x180ce5dc5: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4770;

    // 0x180ce5e30: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4890;

    // 0x180ce5e51: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4930;

    // 0x180ce5e67: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4960;

    // 0x180ce5e95: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5019;

    // 0x180ce5ec9: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v5090;

    // 0x180ce5fdd: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4954;

    // 0x180ce5ffe: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5447;

    // 0x180ce6036: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v5520;

    // 0x180ce604a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5192;

    // 0x180ce6175: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xec5620f1f6d1bd23;

    // 0x180ce6186: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5916;

    // 0x180ce61c0: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v5989;

    // 0x180ce61fb: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v5971;

    // 0x180ce6209: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6092;

    // 0x180ce6228: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t684;
    *(uint8_t*)0x7fff001fede6 = t685;
    *(uint8_t*)0x7fff001fede5 = t686;
    *(uint8_t*)0x7fff001fede4 = t687;
    *(uint8_t*)0x7fff001fede3 = t688;
    *(uint8_t*)0x7fff001fede2 = t689;
    *(uint8_t*)0x7fff001fede1 = t690;
    *(uint64_t*)0x7fff001fede0 = v6136;

    // 0x180ce6271: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v6212;

    // 0x180ce627b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6134;

    // 0x180ce6296: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t691;
    *(uint8_t*)0x7fff001fee0e = t692;
    *(uint8_t*)0x7fff001fee0d = t693;
    *(uint8_t*)0x7fff001fee0c = t694;
    *(uint8_t*)0x7fff001fee0b = t695;
    *(uint8_t*)0x7fff001fee0a = t696;
    *(uint8_t*)0x7fff001fee09 = t697;
    *(uint64_t*)0x7fff001fee08 = v6266;

    // 0x180ce62ae: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6287;

    // 0x180ce6312: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t698;
    *(uint8_t*)0x7fff001fedee = t699;
    *(uint8_t*)0x7fff001feded = t700;
    *(uint8_t*)0x7fff001fedec = t701;
    *(uint8_t*)0x7fff001fedeb = t702;
    *(uint8_t*)0x7fff001fedea = t703;
    *(uint8_t*)0x7fff001fede9 = t704;
    *(uint64_t*)0x7fff001fede8 = v6431;

    // 0x180ce63c1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t705;
    *(uint8_t*)0x7fff001fedfe = t706;
    *(uint8_t*)0x7fff001fedfd = t707;
    *(uint8_t*)0x7fff001fedfc = t708;
    *(uint8_t*)0x7fff001fedfb = t709;
    *(uint8_t*)0x7fff001fedfa = t710;
    *(uint8_t*)0x7fff001fedf9 = t711;
    *(uint64_t*)0x7fff001fedf8 = v6632;

    // 0x180ce63dd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t712;
    *(uint8_t*)0x7fff001fee06 = t713;
    *(uint8_t*)0x7fff001fee05 = t714;
    *(uint8_t*)0x7fff001fee04 = t715;
    *(uint8_t*)0x7fff001fee03 = t716;
    *(uint8_t*)0x7fff001fee02 = t717;
    *(uint8_t*)0x7fff001fee01 = t718;
    *(uint64_t*)0x7fff001fee00 = v6669;

    // 0x180ce641c: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6761;

    // 0x180ce642e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t719;
    *(uint8_t*)0x7fff001fedce = t720;
    *(uint8_t*)0x7fff001fedcd = t721;
    *(uint8_t*)0x7fff001fedcc = t722;
    *(uint8_t*)0x7fff001fedcb = t723;
    *(uint8_t*)0x7fff001fedca = t724;
    *(uint8_t*)0x7fff001fedc9 = t725;
    *(uint64_t*)0x7fff001fedc8 = v6794;

    // 0x180ce6454: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t726;
    *(uint8_t*)0x7fff001fedc6 = t727;
    *(uint8_t*)0x7fff001fedc5 = t728;
    *(uint8_t*)0x7fff001fedc4 = t729;
    *(uint8_t*)0x7fff001fedc3 = t730;
    *(uint8_t*)0x7fff001fedc2 = t731;
    *(uint8_t*)0x7fff001fedc1 = t732;
    *(uint64_t*)0x7fff001fedc0 = v6857;

    // 0x180ce64aa: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce64f6: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce64fc: cmp edx, eax
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x180ce659d: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xa3e400;

    // 0x180ce65a6: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfebd7800;

    // 0x180ce65e6: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x2435658;

    // 0x180ce65fb: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x2435658;

    // 0x180ce6610: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xfffd77d0;

    // 0x180ce66de: mov qword ptr [rsi], rbx
    *(uint64_t*)0x7fff001fee40 = v7829;

    // 0x180ce66e5: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t733;
    *(uint8_t*)0x7fff001fee4e = t734;
    *(uint8_t*)0x7fff001fee4d = t735;
    *(uint8_t*)0x7fff001fee4c = t736;
    *(uint8_t*)0x7fff001fee4b = t737;
    *(uint8_t*)0x7fff001fee4a = t738;
    *(uint8_t*)0x7fff001fee49 = t739;
    *(uint64_t*)0x7fff001fee48 = v7842;

    // 0x180ce66ed: mov qword ptr [rsi + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t740;
    *(uint8_t*)0x7fff001fee7e = t741;
    *(uint8_t*)0x7fff001fee7d = t742;
    *(uint8_t*)0x7fff001fee7c = t743;
    *(uint8_t*)0x7fff001fee7b = t744;
    *(uint8_t*)0x7fff001fee7a = t745;
    *(uint8_t*)0x7fff001fee79 = t746;
    *(uint64_t*)0x7fff001fee78 = v7855;

    // 0x180ce66f5: mov qword ptr [rsi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t747;
    *(uint8_t*)0x7fff001feebe = t748;
    *(uint8_t*)0x7fff001feebd = t749;
    *(uint8_t*)0x7fff001feebc = t750;
    *(uint8_t*)0x7fff001feebb = t751;
    *(uint8_t*)0x7fff001feeba = t752;
    *(uint8_t*)0x7fff001feeb9 = t753;
    *(uint64_t*)0x7fff001feeb8 = v7868;

    // 0x180ce66f9: mov qword ptr [rsi + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t754;
    *(uint8_t*)0x7fff001feec6 = t755;
    *(uint8_t*)0x7fff001feec5 = t756;
    *(uint8_t*)0x7fff001feec4 = t757;
    *(uint8_t*)0x7fff001feec3 = t758;
    *(uint8_t*)0x7fff001feec2 = t759;
    *(uint8_t*)0x7fff001feec1 = t760;
    *(uint64_t*)0x7fff001feec0 = v6608;

    // 0x180ce6704: mov qword ptr [rsi + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t761;
    *(uint8_t*)0x7fff001feefe = t762;
    *(uint8_t*)0x7fff001feefd = t763;
    *(uint8_t*)0x7fff001feefc = t764;
    *(uint8_t*)0x7fff001feefb = t765;
    *(uint8_t*)0x7fff001feefa = t766;
    *(uint8_t*)0x7fff001feef9 = t767;
    *(uint64_t*)0x7fff001feef8 = v7892;

    // 0x180ce670f: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t768;
    *(uint8_t*)0x7fff001fef36 = t769;
    *(uint8_t*)0x7fff001fef35 = t770;
    *(uint8_t*)0x7fff001fef34 = t771;
    *(uint8_t*)0x7fff001fef33 = t772;
    *(uint8_t*)0x7fff001fef32 = t773;
    *(uint8_t*)0x7fff001fef31 = t774;
    *(uint64_t*)0x7fff001fef30 = v7905;

    // 0x180ce671a: mov qword ptr [rsi + 0xf8], r9
    *(uint64_t*)0x7fff001fef38 = v7918;

    // 0x180ce6725: mov qword ptr [rsi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t775;
    *(uint8_t*)0x7fff001fef66 = t776;
    *(uint8_t*)0x7fff001fef65 = t777;
    *(uint8_t*)0x7fff001fef64 = t778;
    *(uint8_t*)0x7fff001fef63 = t779;
    *(uint8_t*)0x7fff001fef62 = t780;
    *(uint8_t*)0x7fff001fef61 = t781;
    *(uint64_t*)0x7fff001fef60 = v7931;

    // 0x180ce6730: mov qword ptr [rsi + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t782;
    *(uint8_t*)0x7fff001fef7e = t783;
    *(uint8_t*)0x7fff001fef7d = t784;
    *(uint8_t*)0x7fff001fef7c = t785;
    *(uint8_t*)0x7fff001fef7b = t786;
    *(uint8_t*)0x7fff001fef7a = t787;
    *(uint8_t*)0x7fff001fef79 = t788;
    *(uint64_t*)0x7fff001fef78 = v7944;

    // 0x180ce6737: mov qword ptr [rsi + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7732;

    // 0x180ce673e: mov qword ptr [rsi + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t789;
    *(uint8_t*)0x7fff001fefbe = t790;
    *(uint8_t*)0x7fff001fefbd = t791;
    *(uint8_t*)0x7fff001fefbc = t792;
    *(uint8_t*)0x7fff001fefbb = t793;
    *(uint8_t*)0x7fff001fefba = t794;
    *(uint8_t*)0x7fff001fefb9 = t795;
    *(uint64_t*)0x7fff001fefb8 = v7784;

    // 0x180ce6786: mov qword ptr [rsi + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8038;

    // 0x180ce67fb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8148;

    // 0x180ce688a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8302;

    // 0x180ce68c1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8355;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t796;
    *(uint8_t*)0x7fff001feff6 = t797;
    *(uint8_t*)0x7fff001feff5 = t798;
    *(uint8_t*)0x7fff001feff4 = t799;
    *(uint8_t*)0x7fff001feff3 = t800;
    *(uint8_t*)0x7fff001feff2 = t801;
    *(uint8_t*)0x7fff001feff1 = t802;
    *(uint64_t*)0x7fff001feff0 = v8624;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t803;
    *(uint8_t*)0x7fff001fefee = t804;
    *(uint8_t*)0x7fff001fefed = t805;
    *(uint8_t*)0x7fff001fefec = t806;
    *(uint8_t*)0x7fff001fefeb = t807;
    *(uint8_t*)0x7fff001fefea = t808;
    *(uint8_t*)0x7fff001fefe9 = t809;
    *(uint64_t*)0x7fff001fefe8 = v8582;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t810;
    *(uint8_t*)0x7fff001fefe6 = t811;
    *(uint8_t*)0x7fff001fefe5 = t812;
    *(uint8_t*)0x7fff001fefe4 = t813;
    *(uint8_t*)0x7fff001fefe3 = t814;
    *(uint8_t*)0x7fff001fefe2 = t815;
    *(uint8_t*)0x7fff001fefe1 = t816;
    *(uint64_t*)0x7fff001fefe0 = v8616;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t817;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t818;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t819;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t820;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t821;
    *(uint8_t*)0x7fff001fee4e = t822;
    *(uint8_t*)0x7fff001fee4d = t823;
    *(uint8_t*)0x7fff001fee4c = t824;
    *(uint8_t*)0x7fff001fee4b = t825;
    *(uint8_t*)0x7fff001fee4a = t826;
    *(uint8_t*)0x7fff001fee49 = t827;
    *(uint64_t*)0x7fff001fee48 = v8976;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t828;
    *(uint8_t*)0x7fff001fee36 = t829;
    *(uint8_t*)0x7fff001fee35 = t830;
    *(uint8_t*)0x7fff001fee34 = t831;
    *(uint8_t*)0x7fff001fee33 = t832;
    *(uint8_t*)0x7fff001fee32 = t833;
    *(uint8_t*)0x7fff001fee31 = t834;
    *(uint64_t*)0x7fff001fee30 = v8971;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t835;
    *(uint8_t*)0x7fff001fee2e = t836;
    *(uint8_t*)0x7fff001fee2d = t837;
    *(uint8_t*)0x7fff001fee2c = t838;
    *(uint8_t*)0x7fff001fee2b = t839;
    *(uint8_t*)0x7fff001fee2a = t840;
    *(uint8_t*)0x7fff001fee29 = t841;
    *(uint64_t*)0x7fff001fee28 = t134;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t842;
    *(uint8_t*)0x7fff001fee56 = t843;
    *(uint8_t*)0x7fff001fee55 = t844;
    *(uint8_t*)0x7fff001fee54 = t845;
    *(uint8_t*)0x7fff001fee53 = t846;
    *(uint8_t*)0x7fff001fee52 = t847;
    *(uint8_t*)0x7fff001fee51 = t841;
    *(uint64_t*)0x7fff001fee50 = v9034;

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
    *(uint8_t*)0x7fff001fee7f = t848;
    *(uint8_t*)0x7fff001fee7e = t849;
    *(uint8_t*)0x7fff001fee7d = t850;
    *(uint8_t*)0x7fff001fee7c = t851;
    *(uint8_t*)0x7fff001fee7b = t852;
    *(uint8_t*)0x7fff001fee7a = t853;
    *(uint8_t*)0x7fff001fee79 = t854;
    *(uint64_t*)0x7fff001fee78 = v8958;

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
    *(uint8_t*)0x7fff001fee2f = t828;
    *(uint8_t*)0x7fff001fee2e = t829;
    *(uint8_t*)0x7fff001fee2d = t830;
    *(uint8_t*)0x7fff001fee2c = t831;
    *(uint8_t*)0x7fff001fee2b = t832;
    *(uint8_t*)0x7fff001fee2a = t833;
    *(uint8_t*)0x7fff001fee29 = t834;
    *(uint64_t*)0x7fff001fee28 = v9048;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t855;
    *(uint8_t*)0x7fff001fee26 = t856;
    *(uint8_t*)0x7fff001fee25 = t857;
    *(uint8_t*)0x7fff001fee24 = t858;
    *(uint8_t*)0x7fff001fee23 = t859;
    *(uint8_t*)0x7fff001fee22 = t860;
    *(uint8_t*)0x7fff001fee21 = t861;
    *(uint64_t*)0x7fff001fee20 = v8973;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9159;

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
    *(uint8_t*)0x7fff001feebf = t862;
    *(uint8_t*)0x7fff001feebe = t863;
    *(uint8_t*)0x7fff001feebd = t864;
    *(uint8_t*)0x7fff001feebc = t865;
    *(uint8_t*)0x7fff001feebb = t866;
    *(uint8_t*)0x7fff001feeba = t867;
    *(uint8_t*)0x7fff001feeb9 = t868;
    *(uint64_t*)0x7fff001feeb8 = v8757;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t848;
    *(uint8_t*)0x7fff001feec6 = t849;
    *(uint8_t*)0x7fff001feec5 = t850;
    *(uint8_t*)0x7fff001feec4 = t851;
    *(uint8_t*)0x7fff001feec3 = t852;
    *(uint8_t*)0x7fff001feec2 = t853;
    *(uint8_t*)0x7fff001feec1 = t854;
    *(uint64_t*)0x7fff001feec0 = v8956;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t869;
    *(uint8_t*)0x7fff001feece = t870;
    *(uint8_t*)0x7fff001feecd = t871;
    *(uint8_t*)0x7fff001feecc = t872;
    *(uint8_t*)0x7fff001feecb = t873;
    *(uint8_t*)0x7fff001feeca = t874;
    *(uint8_t*)0x7fff001feec9 = t875;
    *(uint64_t*)0x7fff001feec8 = v8787;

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
    *(uint8_t*)0x7fff001feee7 = t876;
    *(uint8_t*)0x7fff001feee6 = t877;
    *(uint8_t*)0x7fff001feee5 = t878;
    *(uint8_t*)0x7fff001feee4 = t879;
    *(uint8_t*)0x7fff001feee3 = t880;
    *(uint8_t*)0x7fff001feee2 = t881;
    *(uint8_t*)0x7fff001feee1 = t882;
    *(uint64_t*)0x7fff001feee0 = v8604;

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
    *(uint8_t*)0x7fff001feeff = t883;
    *(uint8_t*)0x7fff001feefe = t884;
    *(uint8_t*)0x7fff001feefd = t885;
    *(uint8_t*)0x7fff001feefc = t886;
    *(uint8_t*)0x7fff001feefb = t887;
    *(uint8_t*)0x7fff001feefa = t888;
    *(uint8_t*)0x7fff001feef9 = t889;
    *(uint64_t*)0x7fff001feef8 = v8608;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t828;
    *(uint8_t*)0x7fff001fee36 = t829;
    *(uint8_t*)0x7fff001fee35 = t830;
    *(uint8_t*)0x7fff001fee34 = t831;
    *(uint8_t*)0x7fff001fee33 = t832;
    *(uint8_t*)0x7fff001fee32 = t833;
    *(uint8_t*)0x7fff001fee31 = t834;
    *(uint64_t*)0x7fff001fee30 = v9175;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9323;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t828;
    *(uint8_t*)0x7fff001fef0e = t829;
    *(uint8_t*)0x7fff001fef0d = t830;
    *(uint8_t*)0x7fff001fef0c = t831;
    *(uint8_t*)0x7fff001fef0b = t832;
    *(uint8_t*)0x7fff001fef0a = t833;
    *(uint8_t*)0x7fff001fef09 = t834;
    *(uint64_t*)0x7fff001fef08 = v8916;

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
    *(uint8_t*)0x7fff001fef37 = t890;
    *(uint8_t*)0x7fff001fef36 = t891;
    *(uint8_t*)0x7fff001fef35 = t892;
    *(uint8_t*)0x7fff001fef34 = t893;
    *(uint8_t*)0x7fff001fef33 = t894;
    *(uint8_t*)0x7fff001fef32 = t895;
    *(uint8_t*)0x7fff001fef31 = t896;
    *(uint64_t*)0x7fff001fef30 = v9172;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8618;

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
    *(uint8_t*)0x7fff001fef67 = t897;
    *(uint8_t*)0x7fff001fef66 = t898;
    *(uint8_t*)0x7fff001fef65 = t899;
    *(uint8_t*)0x7fff001fef64 = t900;
    *(uint8_t*)0x7fff001fef63 = t901;
    *(uint8_t*)0x7fff001fef62 = t902;
    *(uint8_t*)0x7fff001fef61 = t903;
    *(uint64_t*)0x7fff001fef60 = v8979;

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
    *(uint8_t*)0x7fff001fef7f = t904;
    *(uint8_t*)0x7fff001fef7e = t905;
    *(uint8_t*)0x7fff001fef7d = t906;
    *(uint8_t*)0x7fff001fef7c = t907;
    *(uint8_t*)0x7fff001fef7b = t908;
    *(uint8_t*)0x7fff001fef7a = t909;
    *(uint8_t*)0x7fff001fef79 = t910;
    *(uint64_t*)0x7fff001fef78 = v8628;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefb7 = t828;
    *(uint8_t*)0x7fff001fefb6 = t829;
    *(uint8_t*)0x7fff001fefb5 = t830;
    *(uint8_t*)0x7fff001fefb4 = t831;
    *(uint8_t*)0x7fff001fefb3 = t832;
    *(uint8_t*)0x7fff001fefb2 = t833;
    *(uint8_t*)0x7fff001fefb1 = t834;
    *(uint64_t*)0x7fff001fefb0 = v9336;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t911;
    *(uint8_t*)0x7fff001fefbe = t912;
    *(uint8_t*)0x7fff001fefbd = t913;
    *(uint8_t*)0x7fff001fefbc = t914;
    *(uint8_t*)0x7fff001fefbb = t915;
    *(uint8_t*)0x7fff001fefba = t916;
    *(uint8_t*)0x7fff001fefb9 = t917;
    *(uint64_t*)0x7fff001fefb8 = v8638;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t918;
    *(uint8_t*)0x7fff001fefd6 = t919;
    *(uint8_t*)0x7fff001fefd5 = t920;
    *(uint8_t*)0x7fff001fefd4 = t921;
    *(uint8_t*)0x7fff001fefd3 = t922;
    *(uint8_t*)0x7fff001fefd2 = t923;
    *(uint8_t*)0x7fff001fefd1 = t924;
    *(uint64_t*)0x7fff001fefd0 = v8968;

    // 0x1803c1351: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9602;

    // 0x1813e98fa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9635;

    // 0x1813e990b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9656;

    // 0x180ce56f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t911;
    *(uint8_t*)0x7fff001fee36 = t912;
    *(uint8_t*)0x7fff001fee35 = t913;
    *(uint8_t*)0x7fff001fee34 = t914;
    *(uint8_t*)0x7fff001fee33 = t915;
    *(uint8_t*)0x7fff001fee32 = t916;
    *(uint8_t*)0x7fff001fee31 = t917;
    *(uint64_t*)0x7fff001fee30 = v8638;

    // 0x180ce5702: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x7e;
    *(uint8_t*)0x7fff001fed7e = 0x1d;
    *(uint8_t*)0x7fff001fed7d = 0xb0;
    *(uint8_t*)0x7fff001fed7c = 0x45;
    *(uint8_t*)0x7fff001fed7b = 0x94;
    *(uint8_t*)0x7fff001fed7a = 0xa1;
    *(uint8_t*)0x7fff001fed79 = 0x43;
    *(uint64_t*)0x7fff001fed78 = v9717;

    // 0x180ce5713: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t848;
    *(uint8_t*)0x7fff001fedf6 = t849;
    *(uint8_t*)0x7fff001fedf5 = t850;
    *(uint8_t*)0x7fff001fedf4 = t851;
    *(uint8_t*)0x7fff001fedf3 = t852;
    *(uint8_t*)0x7fff001fedf2 = t853;
    *(uint8_t*)0x7fff001fedf1 = t854;
    *(uint64_t*)0x7fff001fedf0 = v9732;

    // 0x180ce571c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v9745;

    // 0x180ce5738: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec4866e5ad2e2dfc;

    // 0x180ce5744: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t925;
    *(uint8_t*)0x7fff001fedee = t926;
    *(uint8_t*)0x7fff001feded = t927;
    *(uint8_t*)0x7fff001fedec = t928;
    *(uint8_t*)0x7fff001fedeb = t929;
    *(uint8_t*)0x7fff001fedea = t930;
    *(uint8_t*)0x7fff001fede9 = t931;
    *(uint64_t*)0x7fff001fede8 = v9779;

    // 0x180ce574d: mov edx, edi
    *(bytes<0>*)<sym> = t932;

    // 0x180ce574f: and edx, ecx
    *(bytes<0>*)<sym> = t933;

    // 0x180ce5751: lea eax, [rdi + 8]
    *(bytes<0>*)<sym> = t934;

    // 0x180ce5754: and eax, ecx
    *(bytes<0>*)<sym> = t935;

    // 0x180ce575c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t936;
    *(uint8_t*)0x7fff001fee0e = t937;
    *(uint8_t*)0x7fff001fee0d = t938;
    *(uint8_t*)0x7fff001fee0c = t939;
    *(uint8_t*)0x7fff001fee0b = t940;
    *(uint8_t*)0x7fff001fee0a = t941;
    *(uint8_t*)0x7fff001fee09 = t942;
    *(uint64_t*)0x7fff001fee08 = v9730;

    // 0x180ce5764: mov edi, esi
    *(bytes<0>*)<sym> = t943;

    // 0x180ce5766: and edi, ecx
    *(bytes<0>*)<sym> = t944;

    // 0x180ce5768: cmp eax, edx
    *(bytes<0>*)<sym> = t945;

    // 0x180ce5772: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t848;
    *(uint8_t*)0x7fff001fed1e = t849;
    *(uint8_t*)0x7fff001fed1d = t850;
    *(uint8_t*)0x7fff001fed1c = t851;
    *(uint8_t*)0x7fff001fed1b = t852;
    *(uint8_t*)0x7fff001fed1a = t853;
    *(uint8_t*)0x7fff001fed19 = t854;
    *(uint64_t*)0x7fff001fed18 = v9857;

    // 0x180ce5779: adc esi, 0
    *(bytes<0>*)<sym> = t946;

    // 0x180ce577c: and ecx, esi
    *(bytes<0>*)<sym> = t947;

    // 0x180ce578c: cmp ecx, edi
    *(bytes<0>*)<sym> = t948;

    // 0x180ce5796: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t828;
    *(uint8_t*)0x7fff001feda6 = t829;
    *(uint8_t*)0x7fff001feda5 = t830;
    *(uint8_t*)0x7fff001feda4 = t831;
    *(uint8_t*)0x7fff001feda3 = t832;
    *(uint8_t*)0x7fff001feda2 = t833;
    *(uint8_t*)0x7fff001feda1 = t834;
    *(uint64_t*)0x7fff001feda0 = v9918;

    // 0x180ce57a0: movzx ecx, dl
    *(bytes<0>*)<sym> = t949;
    *(bytes<0>*)<sym> = t950;

    // 0x180ce57d6: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t951;
    *(uint8_t*)0x7fff001fecce = t952;
    *(uint8_t*)0x7fff001feccd = t953;
    *(uint8_t*)0x7fff001feccc = t954;
    *(uint8_t*)0x7fff001feccb = t955;
    *(uint8_t*)0x7fff001fecca = t956;
    *(uint8_t*)0x7fff001fecc9 = t957;
    *(uint64_t*)0x7fff001fecc8 = v9983;

    // 0x180ce57e5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t958;
    *(uint8_t*)0x7fff001fed26 = t959;
    *(uint8_t*)0x7fff001fed25 = t960;
    *(uint8_t*)0x7fff001fed24 = t961;
    *(uint8_t*)0x7fff001fed23 = t962;
    *(uint8_t*)0x7fff001fed22 = t963;
    *(uint8_t*)0x7fff001fed21 = t964;
    *(uint64_t*)0x7fff001fed20 = v10000;

    // 0x180ce57f4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t965;
    *(uint8_t*)0x7fff001fed96 = t966;
    *(uint8_t*)0x7fff001fed95 = t967;
    *(uint8_t*)0x7fff001fed94 = t968;
    *(uint8_t*)0x7fff001fed93 = t969;
    *(uint8_t*)0x7fff001fed92 = t970;
    *(uint8_t*)0x7fff001fed91 = t971;
    *(uint64_t*)0x7fff001fed90 = v10013;

    // 0x180ce580b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t972;
    *(uint8_t*)0x7fff001fed16 = t973;
    *(uint8_t*)0x7fff001fed15 = t974;
    *(uint8_t*)0x7fff001fed14 = t975;
    *(uint8_t*)0x7fff001fed13 = t976;
    *(uint8_t*)0x7fff001fed12 = t977;
    *(uint8_t*)0x7fff001fed11 = t978;
    *(uint64_t*)0x7fff001fed10 = v10028;

    // 0x180ce581a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10041;

    // 0x180ce5829: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t979;
    *(uint8_t*)0x7fff001fed2e = t980;
    *(uint8_t*)0x7fff001fed2d = t981;
    *(uint8_t*)0x7fff001fed2c = t982;
    *(uint8_t*)0x7fff001fed2b = t983;
    *(uint8_t*)0x7fff001fed2a = t984;
    *(uint8_t*)0x7fff001fed29 = t985;
    *(uint64_t*)0x7fff001fed28 = v10054;

    // 0x180ce5838: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t986;
    *(uint8_t*)0x7fff001fed06 = t987;
    *(uint8_t*)0x7fff001fed05 = t988;
    *(uint8_t*)0x7fff001fed04 = t989;
    *(uint8_t*)0x7fff001fed03 = t990;
    *(uint8_t*)0x7fff001fed02 = t991;
    *(uint8_t*)0x7fff001fed01 = t992;
    *(uint64_t*)0x7fff001fed00 = v10067;

    // 0x180ce584f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t993;
    *(uint8_t*)0x7fff001fecc6 = t994;
    *(uint8_t*)0x7fff001fecc5 = t995;
    *(uint8_t*)0x7fff001fecc4 = t996;
    *(uint8_t*)0x7fff001fecc3 = t997;
    *(uint8_t*)0x7fff001fecc2 = t998;
    *(uint8_t*)0x7fff001fecc1 = t999;
    *(uint64_t*)0x7fff001fecc0 = v10082;

    // 0x180ce589a: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001fed77 = 0x37;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0x61;
    *(uint8_t*)0x7fff001fed74 = 0x9f;
    *(uint8_t*)0x7fff001fed73 = 0x6a;
    *(uint8_t*)0x7fff001fed72 = 0x26;
    *(uint8_t*)0x7fff001fed71 = 0xd2;
    *(uint64_t*)0x7fff001fed70 = v10147;

    // 0x180ce5954: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10336;

    // 0x180ce5970: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x44;
    *(uint8_t*)0x7fff001fed56 = 0x70;
    *(uint8_t*)0x7fff001fed55 = 0x65;
    *(uint8_t*)0x7fff001fed54 = 0x69;
    *(uint8_t*)0x7fff001fed53 = 0x1a;
    *(uint8_t*)0x7fff001fed52 = 0xe7;
    *(uint8_t*)0x7fff001fed51 = 0x77;
    *(uint64_t*)0x7fff001fed50 = v10366;

    // 0x180ce5984: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0xf;
    *(uint64_t*)0x7fff001fecd8 = v10387;

    // 0x180ce5992: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x37;
    *(uint8_t*)0x7fff001fecd6 = 0xfa;
    *(uint8_t*)0x7fff001fecd5 = 0xe1;
    *(uint8_t*)0x7fff001fecd4 = 0xa0;
    *(uint8_t*)0x7fff001fecd3 = 0x6a;
    *(uint8_t*)0x7fff001fecd2 = 0x6;
    *(uint8_t*)0x7fff001fecd1 = 0xe1;
    *(uint64_t*)0x7fff001fecd0 = v10408;

    // 0x180ce59ba: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x14bbc399c42e5491;

    // 0x180ce59c1: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v10468;

    // 0x180ce59d1: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x14bbc399c42e5492;

    // 0x180ce59db: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10498;

    // 0x180ce59eb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x67f9b0b828b23c98;

    // 0x180ce59f2: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x180ce5a01: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x67f9b0b828b23c97;

    // 0x180ce5a08: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10556;

    // 0x180ce5a1f: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v9598;

    // 0x180ce5a29: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t1000;
    *(uint8_t*)0x7fff001fed9e = t1001;
    *(uint8_t*)0x7fff001fed9d = t1002;
    *(uint8_t*)0x7fff001fed9c = t1003;
    *(uint8_t*)0x7fff001fed9b = t1004;
    *(uint8_t*)0x7fff001fed9a = t1005;
    *(uint8_t*)0x7fff001fed99 = t1006;
    *(uint64_t*)0x7fff001fed98 = v10080;

    // 0x180ce5a5e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10655;

    // 0x180ce5a66: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10668;

    // 0x180ce5a6e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10681;

    // 0x180ce5a76: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10694;

    // 0x180ce5a84: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10439;

    // 0x180ce5afa: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v10738;

    // 0x180ce5b6a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x9b;
    *(uint8_t*)0x7fff001fecee = 0xaf;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0x99;
    *(uint8_t*)0x7fff001feceb = 0xc3;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xe8;
    *(uint64_t*)0x7fff001fece8 = v10978;

    // 0x180ce5bb4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x28;
    *(uint8_t*)0x7fff001fecf6 = 0x17;
    *(uint8_t*)0x7fff001fecf5 = 0xbf;
    *(uint8_t*)0x7fff001fecf4 = 0x35;
    *(uint8_t*)0x7fff001fecf3 = 0x3a;
    *(uint8_t*)0x7fff001fecf2 = 0xa4;
    *(uint8_t*)0x7fff001fecf1 = 0xa;
    *(uint64_t*)0x7fff001fecf0 = v11065;

    // 0x180ce5cea: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1007;
    *(uint8_t*)0x7fff001fecfe = t1008;
    *(uint8_t*)0x7fff001fecfd = t1009;
    *(uint8_t*)0x7fff001fecfc = t1010;
    *(uint8_t*)0x7fff001fecfb = t1011;
    *(uint8_t*)0x7fff001fecfa = t1012;
    *(uint8_t*)0x7fff001fecf9 = t1013;
    *(uint64_t*)0x7fff001fecf8 = v11439;

    // 0x180ce5d41: cmp rdi, rcx
    *(bytes<0>*)<sym> = t1014;

    // 0x180ce5d6f: and r14d, eax
    *(bytes<0>*)<sym> = t1015;

    // 0x180ce5d75: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t1016;
    *(uint8_t*)0x7fff001fed8e = t1017;
    *(uint8_t*)0x7fff001fed8d = t1018;
    *(uint8_t*)0x7fff001fed8c = t1019;
    *(uint8_t*)0x7fff001fed8b = t1020;
    *(uint8_t*)0x7fff001fed8a = t1021;
    *(uint8_t*)0x7fff001fed89 = t1022;
    *(uint64_t*)0x7fff001fed88 = v11603;

    // 0x180ce5dc5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t1023;
    *(uint8_t*)0x7fff001fed3e = t1024;
    *(uint8_t*)0x7fff001fed3d = t1025;
    *(uint8_t*)0x7fff001fed3c = t1026;
    *(uint8_t*)0x7fff001fed3b = t1027;
    *(uint8_t*)0x7fff001fed3a = t1028;
    *(uint8_t*)0x7fff001fed39 = t1029;
    *(uint64_t*)0x7fff001fed38 = v11696;

    // 0x180ce5e30: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1030;
    *(uint8_t*)0x7fff001fed46 = t1031;
    *(uint8_t*)0x7fff001fed45 = t1032;
    *(uint8_t*)0x7fff001fed44 = t1033;
    *(uint8_t*)0x7fff001fed43 = t1034;
    *(uint8_t*)0x7fff001fed42 = t1035;
    *(uint8_t*)0x7fff001fed41 = t1036;
    *(uint64_t*)0x7fff001fed40 = v11816;

    // 0x180ce5e51: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1037;
    *(uint8_t*)0x7fff001fed4e = t1038;
    *(uint8_t*)0x7fff001fed4d = t1039;
    *(uint8_t*)0x7fff001fed4c = t1040;
    *(uint8_t*)0x7fff001fed4b = t1041;
    *(uint8_t*)0x7fff001fed4a = t1042;
    *(uint8_t*)0x7fff001fed49 = t1043;
    *(uint64_t*)0x7fff001fed48 = v11856;

    // 0x180ce5e67: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11886;

    // 0x180ce5e8d: or ecx, r12d
    *(bytes<0>*)<sym> = t1044;

    // 0x180ce5e90: and ecx, edi
    *(bytes<0>*)<sym> = t1045;

    // 0x180ce5e95: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1046;
    *(uint8_t*)0x7fff001fee1e = t1047;
    *(uint8_t*)0x7fff001fee1d = t1048;
    *(uint8_t*)0x7fff001fee1c = t1049;
    *(uint8_t*)0x7fff001fee1b = t1050;
    *(uint8_t*)0x7fff001fee1a = t1051;
    *(uint8_t*)0x7fff001fee19 = t1052;
    *(uint64_t*)0x7fff001fee18 = v11947;

    // 0x180ce5ec9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x1b;
    *(uint8_t*)0x7fff001fed36 = 0x38;
    *(uint8_t*)0x7fff001fed35 = 0xba;
    *(uint8_t*)0x7fff001fed34 = 0x32;
    *(uint8_t*)0x7fff001fed33 = 0x44;
    *(uint8_t*)0x7fff001fed32 = 0x3e;
    *(uint8_t*)0x7fff001fed31 = 0xde;
    *(uint64_t*)0x7fff001fed30 = v12018;

    // 0x180ce5fdd: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0xd7;
    *(uint8_t*)0x7fff001fedac = 0x5f;
    *(uint8_t*)0x7fff001fedab = 0x63;
    *(uint8_t*)0x7fff001fedaa = 0x10;
    *(uint8_t*)0x7fff001feda9 = 0xaa;
    *(uint64_t*)0x7fff001feda8 = v11880;

    // 0x180ce5ffe: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12375;

    // 0x180ce6033: and r14d, edx
    *(bytes<0>*)<sym> = t1053;

    // 0x180ce6036: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t1054;
    *(uint8_t*)0x7fff001fee2e = t1055;
    *(uint8_t*)0x7fff001fee2d = t1056;
    *(uint8_t*)0x7fff001fee2c = t1057;
    *(uint8_t*)0x7fff001fee2b = t1058;
    *(uint8_t*)0x7fff001fee2a = t1059;
    *(uint8_t*)0x7fff001fee29 = t1060;
    *(uint64_t*)0x7fff001fee28 = v12449;

    // 0x180ce604a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t1061;
    *(uint8_t*)0x7fff001fee26 = t1062;
    *(uint8_t*)0x7fff001fee25 = t1063;
    *(uint8_t*)0x7fff001fee24 = t1064;
    *(uint8_t*)0x7fff001fee23 = t1065;
    *(uint8_t*)0x7fff001fee22 = t1066;
    *(uint8_t*)0x7fff001fee21 = t1067;
    *(uint64_t*)0x7fff001fee20 = v12120;

    // 0x180ce6175: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x104f0496dcb2ea9;

    // 0x180ce6186: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x37;
    *(uint8_t*)0x7fff001fee16 = 0xfb;
    *(uint8_t*)0x7fff001fee15 = 0x61;
    *(uint8_t*)0x7fff001fee14 = 0x9f;
    *(uint8_t*)0x7fff001fee13 = 0x6a;
    *(uint8_t*)0x7fff001fee12 = 0x26;
    *(uint8_t*)0x7fff001fee11 = 0xd2;
    *(uint64_t*)0x7fff001fee10 = v12845;

    // 0x180ce61c0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x7c;
    *(uint8_t*)0x7fff001fed5e = 0xc3;
    *(uint8_t*)0x7fff001fed5d = 0x50;
    *(uint8_t*)0x7fff001fed5c = 0xc3;
    *(uint8_t*)0x7fff001fed5b = 0xbe;
    *(uint8_t*)0x7fff001fed5a = 0xf1;
    *(uint8_t*)0x7fff001fed59 = 0x45;
    *(uint64_t*)0x7fff001fed58 = v12918;

    // 0x180ce61fb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12900;

    // 0x180ce6209: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1068;
    *(uint8_t*)0x7fff001fed6e = t1069;
    *(uint8_t*)0x7fff001fed6d = t1070;
    *(uint8_t*)0x7fff001fed6c = t1071;
    *(uint8_t*)0x7fff001fed6b = t1072;
    *(uint8_t*)0x7fff001fed6a = t1073;
    *(uint8_t*)0x7fff001fed69 = t1074;
    *(uint64_t*)0x7fff001fed68 = v13021;

    // 0x180ce6228: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1075;
    *(uint8_t*)0x7fff001fede6 = t1076;
    *(uint8_t*)0x7fff001fede5 = t1077;
    *(uint8_t*)0x7fff001fede4 = t1078;
    *(uint8_t*)0x7fff001fede3 = t1079;
    *(uint8_t*)0x7fff001fede2 = t1080;
    *(uint8_t*)0x7fff001fede1 = t1081;
    *(uint64_t*)0x7fff001fede0 = v13065;

    // 0x180ce6271: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t1082;
    *(uint8_t*)0x7fff001fedde = t1083;
    *(uint8_t*)0x7fff001feddd = t1084;
    *(uint8_t*)0x7fff001feddc = t1085;
    *(uint8_t*)0x7fff001feddb = t1058;
    *(uint8_t*)0x7fff001fedda = t1059;
    *(uint8_t*)0x7fff001fedd9 = t1060;
    *(uint64_t*)0x7fff001fedd8 = v13141;

    // 0x180ce627b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13063;

    // 0x180ce6296: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1086;
    *(uint8_t*)0x7fff001fee0e = t1087;
    *(uint8_t*)0x7fff001fee0d = t1088;
    *(uint8_t*)0x7fff001fee0c = t1089;
    *(uint8_t*)0x7fff001fee0b = t1090;
    *(uint8_t*)0x7fff001fee0a = t1091;
    *(uint8_t*)0x7fff001fee09 = t1092;
    *(uint64_t*)0x7fff001fee08 = v13195;

    // 0x180ce62ae: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v13216;

    // 0x180ce6312: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t1093;
    *(uint8_t*)0x7fff001fedee = t1094;
    *(uint8_t*)0x7fff001feded = t1095;
    *(uint8_t*)0x7fff001fedec = t1096;
    *(uint8_t*)0x7fff001fedeb = t1097;
    *(uint8_t*)0x7fff001fedea = t1098;
    *(uint8_t*)0x7fff001fede9 = t1099;
    *(uint64_t*)0x7fff001fede8 = v13360;

    // 0x180ce63c1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1100;
    *(uint8_t*)0x7fff001fedfe = t1101;
    *(uint8_t*)0x7fff001fedfd = t1102;
    *(uint8_t*)0x7fff001fedfc = t1103;
    *(uint8_t*)0x7fff001fedfb = t1104;
    *(uint8_t*)0x7fff001fedfa = t1105;
    *(uint8_t*)0x7fff001fedf9 = t1106;
    *(uint64_t*)0x7fff001fedf8 = v13561;

    // 0x180ce63dd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1107;
    *(uint8_t*)0x7fff001fee06 = t1108;
    *(uint8_t*)0x7fff001fee05 = t1109;
    *(uint8_t*)0x7fff001fee04 = t1110;
    *(uint8_t*)0x7fff001fee03 = t1111;
    *(uint8_t*)0x7fff001fee02 = t1112;
    *(uint8_t*)0x7fff001fee01 = t1113;
    *(uint64_t*)0x7fff001fee00 = v13598;

    // 0x180ce63e8: mov edx, r8d
    *(bytes<0>*)<sym> = t1114;

    // 0x180ce641c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t1115;
    *(uint8_t*)0x7fff001fedd6 = t1116;
    *(uint8_t*)0x7fff001fedd5 = t1117;
    *(uint8_t*)0x7fff001fedd4 = t1118;
    *(uint8_t*)0x7fff001fedd3 = t1119;
    *(uint8_t*)0x7fff001fedd2 = t1120;
    *(uint8_t*)0x7fff001fedd1 = t1121;
    *(uint64_t*)0x7fff001fedd0 = v13691;

    // 0x180ce642e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t1122;
    *(uint8_t*)0x7fff001fedce = t1123;
    *(uint8_t*)0x7fff001fedcd = t1124;
    *(uint8_t*)0x7fff001fedcc = t1125;
    *(uint8_t*)0x7fff001fedcb = t1126;
    *(uint8_t*)0x7fff001fedca = t1127;
    *(uint8_t*)0x7fff001fedc9 = t1128;
    *(uint64_t*)0x7fff001fedc8 = v13724;

    // 0x180ce6454: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t1129;
    *(uint8_t*)0x7fff001fedc6 = t1130;
    *(uint8_t*)0x7fff001fedc5 = t1131;
    *(uint8_t*)0x7fff001fedc4 = t1132;
    *(uint8_t*)0x7fff001fedc3 = t1133;
    *(uint8_t*)0x7fff001fedc2 = t1134;
    *(uint8_t*)0x7fff001fedc1 = t1135;
    *(uint64_t*)0x7fff001fedc0 = v13787;

    // 0x180ce645f: shl eax, 6
    *(bytes<0>*)<sym> = t1136;

    // 0x180ce6465: mov ecx, r8d
    *(bytes<0>*)<sym> = t1114;

    // 0x180ce6468: mov edx, r8d
    *(bytes<0>*)<sym> = t1114;

    // 0x180ce646b: shr r8d, 0x14
    *(bytes<0>*)<sym> = t1137;

    // 0x180ce646f: and r8d, 0x3f
    *(bytes<0>*)<sym> = t1138;

    // 0x180ce6473: or r8d, eax
    *(bytes<0>*)<sym> = t1139;

    // 0x180ce6488: and ecx, 0x1fff
    *(bytes<0>*)<sym> = t1140;

    // 0x180ce648e: shl ecx, 6
    *(bytes<0>*)<sym> = t1141;

    // 0x180ce6491: shl edx, 6
    *(bytes<0>*)<sym> = t1142;

    // 0x180ce6494: and edx, 0x3f80000
    *(bytes<0>*)<sym> = t1143;

    // 0x180ce649a: or edx, ecx
    *(bytes<0>*)<sym> = t1144;

    // 0x180ce64a8: shr eax, 1
    *(bytes<0>*)<sym> = t1145;

    // 0x180ce64aa: cmp edx, ecx
    *(bytes<0>*)<sym> = t1146;

    // 0x180ce64ac: adc r8d, 0
    *(bytes<0>*)<sym> = t1147;

    // 0x180ce64b3: shl ecx, 0x19
    *(bytes<0>*)<sym> = t1148;

    // 0x180ce64b6: or ecx, eax
    *(bytes<0>*)<sym> = t1149;

    // 0x180ce64d5: and eax, 0x7ffffe0
    *(bytes<0>*)<sym> = t1150;

    // 0x180ce64e0: and edx, r15d
    *(bytes<0>*)<sym> = t1151;

    // 0x180ce64e3: and esi, r15d
    *(bytes<0>*)<sym> = t1151;

    // 0x180ce64ed: shr r8d, 2
    *(bytes<0>*)<sym> = t1152;

    // 0x180ce64f6: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce64fc: cmp edx, eax
    *(bytes<0>*)<sym> = t1153;

    // 0x180ce6502: sub r8d, ebx
    *(bytes<0>*)<sym> = t1154;

    // 0x180ce650d: sub r10d, ecx
    *(bytes<0>*)<sym> = t1155;

    // 0x180ce6547: imul eax, ecx, 0x35
    *(bytes<0>*)<sym> = t1156;

    // 0x180ce654a: add r8d, eax
    *(bytes<0>*)<sym> = t1157;

    // 0x180ce655d: add r10d, edx
    *(bytes<0>*)<sym> = t1158;

    // 0x180ce6563: adc r10d, r8d
    *(bytes<0>*)<sym> = t1159;

    // 0x180ce656b: mov edx, eax
    *(bytes<0>*)<sym> = t1160;

    // 0x180ce656d: and edx, ecx
    *(bytes<0>*)<sym> = t1161;

    // 0x180ce656f: add edx, edx
    *(bytes<0>*)<sym> = t1162;

    // 0x180ce6571: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t1163;

    // 0x180ce6575: and r9d, r15d
    *(bytes<0>*)<sym> = t1164;

    // 0x180ce6578: neg edx
    *(bytes<0>*)<sym> = t1165;

    // 0x180ce657a: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t1166;

    // 0x180ce657d: add esi, 0xa94d2b
    *(bytes<0>*)<sym> = t1167;

    // 0x180ce6583: and esi, r15d
    *(bytes<0>*)<sym> = t1168;

    // 0x180ce6594: and edx, 0x3aca34
    *(bytes<0>*)<sym> = t1169;

    // 0x180ce659d: cmp r9d, ecx
    *(bytes<0>*)<sym> = t1170;

    // 0x180ce65a6: cmp esi, r9d
    *(bytes<0>*)<sym> = t1171;

    // 0x180ce65ac: add edi, r8d
    *(bytes<0>*)<sym> = t1172;

    // 0x180ce65b4: add ecx, edi
    *(bytes<0>*)<sym> = t1173;

    // 0x180ce65b9: and r9d, r15d
    *(bytes<0>*)<sym> = t1174;

    // 0x180ce65bc: sub ecx, edx
    *(bytes<0>*)<sym> = t1175;

    // 0x180ce65be: sub ecx, ebx
    *(bytes<0>*)<sym> = t1176;

    // 0x180ce65c3: and r11d, r15d
    *(bytes<0>*)<sym> = t1177;

    // 0x180ce65cd: shl r10d, 0xa
    *(bytes<0>*)<sym> = t1178;

    // 0x180ce65d8: or r15d, r10d
    *(bytes<0>*)<sym> = t1179;

    // 0x180ce65df: and eax, 0x11e
    *(bytes<0>*)<sym> = t1180;

    // 0x180ce65e6: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t1181;

    // 0x180ce65f0: and esi, r8d
    *(bytes<0>*)<sym> = t1182;

    // 0x180ce65fb: cmp r9d, r8d
    *(bytes<0>*)<sym> = t1183;

    // 0x180ce6602: or edi, esi
    *(bytes<0>*)<sym> = t1184;

    // 0x180ce6606: or edx, ebx
    *(bytes<0>*)<sym> = t1185;

    // 0x180ce660c: and esi, ebx
    *(bytes<0>*)<sym> = t1186;

    // 0x180ce6610: cmp r11d, r9d
    *(bytes<0>*)<sym> = t1187;

    // 0x180ce6616: or edx, esi
    *(bytes<0>*)<sym> = t1188;

    // 0x180ce6618: or edx, eax
    *(bytes<0>*)<sym> = t1189;

    // 0x180ce661a: add edi, r15d
    *(bytes<0>*)<sym> = t1190;

    // 0x180ce661d: sub edi, edx
    *(bytes<0>*)<sym> = t1191;

    // 0x180ce662c: add edi, 0x28f
    *(bytes<0>*)<sym> = t1192;

    // 0x180ce66de: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = t1193;
    *(uint8_t*)0x7fff001fee46 = t1194;
    *(uint8_t*)0x7fff001fee45 = t1195;
    *(uint8_t*)0x7fff001fee44 = t1196;
    *(uint8_t*)0x7fff001fee43 = t1197;
    *(uint8_t*)0x7fff001fee42 = t1198;
    *(uint8_t*)0x7fff001fee41 = t1199;
    *(uint64_t*)0x7fff001fee40 = v14812;

    // 0x180ce66e5: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t1200;
    *(uint8_t*)0x7fff001fee4e = t1201;
    *(uint8_t*)0x7fff001fee4d = t1202;
    *(uint8_t*)0x7fff001fee4c = t1203;
    *(uint8_t*)0x7fff001fee4b = t1204;
    *(uint8_t*)0x7fff001fee4a = t1205;
    *(uint8_t*)0x7fff001fee49 = t1206;
    *(uint64_t*)0x7fff001fee48 = v14825;

    // 0x180ce66ed: mov qword ptr [rsi + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t1207;
    *(uint8_t*)0x7fff001fee7e = t1208;
    *(uint8_t*)0x7fff001fee7d = t1209;
    *(uint8_t*)0x7fff001fee7c = t1210;
    *(uint8_t*)0x7fff001fee7b = t1211;
    *(uint8_t*)0x7fff001fee7a = t1212;
    *(uint8_t*)0x7fff001fee79 = t1213;
    *(uint64_t*)0x7fff001fee78 = v14838;

    // 0x180ce66f5: mov qword ptr [rsi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t1214;
    *(uint8_t*)0x7fff001feebe = t1215;
    *(uint8_t*)0x7fff001feebd = t1216;
    *(uint8_t*)0x7fff001feebc = t1217;
    *(uint8_t*)0x7fff001feebb = t1218;
    *(uint8_t*)0x7fff001feeba = t1219;
    *(uint8_t*)0x7fff001feeb9 = t1220;
    *(uint64_t*)0x7fff001feeb8 = v14851;

    // 0x180ce66f9: mov qword ptr [rsi + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t1221;
    *(uint8_t*)0x7fff001feec6 = t1222;
    *(uint8_t*)0x7fff001feec5 = t1223;
    *(uint8_t*)0x7fff001feec4 = t1224;
    *(uint8_t*)0x7fff001feec3 = t1225;
    *(uint8_t*)0x7fff001feec2 = t1226;
    *(uint8_t*)0x7fff001feec1 = t1227;
    *(uint64_t*)0x7fff001feec0 = v13537;

    // 0x180ce6704: mov qword ptr [rsi + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t1228;
    *(uint8_t*)0x7fff001feefe = t1229;
    *(uint8_t*)0x7fff001feefd = t1230;
    *(uint8_t*)0x7fff001feefc = t1231;
    *(uint8_t*)0x7fff001feefb = t1232;
    *(uint8_t*)0x7fff001feefa = t1233;
    *(uint8_t*)0x7fff001feef9 = t1234;
    *(uint64_t*)0x7fff001feef8 = v14875;

    // 0x180ce670f: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t1235;
    *(uint8_t*)0x7fff001fef36 = t1236;
    *(uint8_t*)0x7fff001fef35 = t1237;
    *(uint8_t*)0x7fff001fef34 = t1238;
    *(uint8_t*)0x7fff001fef33 = t1239;
    *(uint8_t*)0x7fff001fef32 = t1240;
    *(uint8_t*)0x7fff001fef31 = t1241;
    *(uint64_t*)0x7fff001fef30 = v14888;

    // 0x180ce671a: mov qword ptr [rsi + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t1242;
    *(uint8_t*)0x7fff001fef3e = t1243;
    *(uint8_t*)0x7fff001fef3d = t1244;
    *(uint8_t*)0x7fff001fef3c = t1245;
    *(uint8_t*)0x7fff001fef3b = t1246;
    *(uint8_t*)0x7fff001fef3a = t1247;
    *(uint8_t*)0x7fff001fef39 = t1248;
    *(uint64_t*)0x7fff001fef38 = v14901;

    // 0x180ce6725: mov qword ptr [rsi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t1249;
    *(uint8_t*)0x7fff001fef66 = t1250;
    *(uint8_t*)0x7fff001fef65 = t1251;
    *(uint8_t*)0x7fff001fef64 = t1252;
    *(uint8_t*)0x7fff001fef63 = t1253;
    *(uint8_t*)0x7fff001fef62 = t1254;
    *(uint8_t*)0x7fff001fef61 = t1255;
    *(uint64_t*)0x7fff001fef60 = v14914;

    // 0x180ce6730: mov qword ptr [rsi + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t1256;
    *(uint8_t*)0x7fff001fef7e = t1257;
    *(uint8_t*)0x7fff001fef7d = t1258;
    *(uint8_t*)0x7fff001fef7c = t1259;
    *(uint8_t*)0x7fff001fef7b = t1260;
    *(uint8_t*)0x7fff001fef7a = t1261;
    *(uint8_t*)0x7fff001fef79 = t1262;
    *(uint64_t*)0x7fff001fef78 = v14927;

    // 0x180ce6737: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1263;
    *(uint8_t*)0x7fff001fefb6 = t1264;
    *(uint8_t*)0x7fff001fefb5 = t1265;
    *(uint8_t*)0x7fff001fefb4 = t1266;
    *(uint8_t*)0x7fff001fefb3 = t1267;
    *(uint8_t*)0x7fff001fefb2 = t1268;
    *(uint8_t*)0x7fff001fefb1 = t1269;
    *(uint64_t*)0x7fff001fefb0 = v14715;

    // 0x180ce673e: mov qword ptr [rsi + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t1270;
    *(uint8_t*)0x7fff001fefbe = t1271;
    *(uint8_t*)0x7fff001fefbd = t1272;
    *(uint8_t*)0x7fff001fefbc = t1273;
    *(uint8_t*)0x7fff001fefbb = t1274;
    *(uint8_t*)0x7fff001fefba = t1275;
    *(uint8_t*)0x7fff001fefb9 = t1276;
    *(uint64_t*)0x7fff001fefb8 = v14767;

    // 0x180ce674b: and eax, edx
    *(bytes<0>*)<sym> = t1277;

    // 0x180ce6786: mov qword ptr [rsi + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t1278;
    *(uint8_t*)0x7fff001fefd6 = t1279;
    *(uint8_t*)0x7fff001fefd5 = t1280;
    *(uint8_t*)0x7fff001fefd4 = t1281;
    *(uint8_t*)0x7fff001fefd3 = t1282;
    *(uint8_t*)0x7fff001fefd2 = t1283;
    *(uint8_t*)0x7fff001fefd1 = t1284;
    *(uint64_t*)0x7fff001fefd0 = v15022;

    // 0x180ce67fb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1285;
    *(uint8_t*)0x7fff001fefde = t1286;
    *(uint8_t*)0x7fff001fefdd = t1287;
    *(uint8_t*)0x7fff001fefdc = t1288;
    *(uint8_t*)0x7fff001fefdb = t1289;
    *(uint8_t*)0x7fff001fefda = t1290;
    *(uint8_t*)0x7fff001fefd9 = t1291;
    *(uint64_t*)0x7fff001fefd8 = v15132;

    // 0x180ce688a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1292;
    *(uint8_t*)0x7fff001fefe6 = t1293;
    *(uint8_t*)0x7fff001fefe5 = t1294;
    *(uint8_t*)0x7fff001fefe4 = t1295;
    *(uint8_t*)0x7fff001fefe3 = t1296;
    *(uint8_t*)0x7fff001fefe2 = t1297;
    *(uint8_t*)0x7fff001fefe1 = t1298;
    *(uint64_t*)0x7fff001fefe0 = v15286;

    // 0x180ce68c1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0xe2;
    *(uint64_t*)0x7fff001fefe8 = v15339;

    // 0x1803d5d68: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5d6d;

    // 0x1803d5d75: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5d77;

    // 0xa3c0eb28d0a94d2b: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1299;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1299;

    // 0xa3c0eb28d0a94d2d: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1300;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1300;

    // 0xa3c0eb28d0a94d2f: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1301;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1301;

    // 0xa3c0eb28d0a94d31: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1302;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1302;

    // 0xa3c0eb28d0a94d33: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1303;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1303;

    // 0xa3c0eb28d0a94d35: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1304;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1304;

    // 0xa3c0eb28d0a94d37: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1305;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1305;

    // 0xa3c0eb28d0a94d39: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1306;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1306;

    // 0xa3c0eb28d0a94d3b: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1307;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1307;

    // 0xa3c0eb28d0a94d3d: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1308;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1308;

    // 0xa3c0eb28d0a94d3f: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1309;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1309;

    // 0xa3c0eb28d0a94d41: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1310;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1310;

    // 0xa3c0eb28d0a94d43: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1311;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1311;

    // 0xa3c0eb28d0a94d45: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1312;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1312;

    // 0xa3c0eb28d0a94d47: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1313;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1313;

    // 0xa3c0eb28d0a94d49: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1314;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1314;

    // 0xa3c0eb28d0a94d4b: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1315;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1315;

    // 0xa3c0eb28d0a94d4d: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1316;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1316;

    // 0xa3c0eb28d0a94d4f: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1317;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1317;

    // 0xa3c0eb28d0a94d51: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1318;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1318;

    // 0xa3c0eb28d0a94d53: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1319;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1319;

    // 0xa3c0eb28d0a94d55: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1320;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1320;

    // 0xa3c0eb28d0a94d57: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1321;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1321;

    // 0xa3c0eb28d0a94d59: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1322;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1322;

    // 0xa3c0eb28d0a94d5b: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1323;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1323;

    // 0xa3c0eb28d0a94d5d: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1324;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1324;

    // 0xa3c0eb28d0a94d5f: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1325;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1325;

    // 0xa3c0eb28d0a94d61: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1326;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1326;

    // 0xa3c0eb28d0a94d63: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1327;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1327;

    // 0xa3c0eb28d0a94d65: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1328;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1328;

    // 0xa3c0eb28d0a94d67: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1329;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1329;

    // 0xa3c0eb28d0a94d69: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1330;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1330;

    // 0xa3c0eb28d0a94d6b: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1331;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1331;

    // 0xa3c0eb28d0a94d6d: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1332;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1332;

    // 0xa3c0eb28d0a94d6f: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1333;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1333;

    // 0xa3c0eb28d0a94d71: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1334;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1334;

    // 0xa3c0eb28d0a94d73: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1335;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1335;

    // 0xa3c0eb28d0a94d75: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1336;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1336;

    // 0xa3c0eb28d0a94d77: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1337;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1337;

    // 0xa3c0eb28d0a94d79: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1338;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1338;

    // 0xa3c0eb28d0a94d7b: add byte ptr [rax], al
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1339;
    *(uint8_t*)0xa3c0eb28d0a94d2b = t1339;
```
