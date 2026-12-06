# Devirtualized pseudocode — chain driver_1403a2c73

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a2c73` |
| seed | `0x3939fb063c2686f` |
| insns_emulated | `4381` |
| expected_insns | `725` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1873 |
| raw mem_writes | 7002 |
| stmts after lifting | 4387 |
| constant-only writes before fold | 2382 |
| constant-only writes after fold  | 2382 |
| byte-stores coalesced | 245 |
| stmts killed by DCE | 1790 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257ec
```

## CSE common sub-expressions

```
    t1 = (v2868 - v2866)
    t2 = (v2878 + v2866)
    t3 = (v2932 - v2878)
    t4 = (v2882 + v2950)
    t5 = (v3011 - v2878)
    t6 = (v3019 - v2950)
    t7 = (v3035 + v3027)
    t8 = (v3678 ^ v3676)
    t9 = (v3680 * v3676)
   t10 = (v3691 >> 0x3c)
   t11 = (v3700 >> 0x20)
   t12 = (v3702 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t13 = (v3709 ^ v3687)
   t14 = (v3738 * v3676)
   t15 = (v3751 ^ v3749)
   t16 = (v3753 * v3749)
   t17 = (v3764 >> 0x3c)
   t18 = (v3773 >> 0x20)
   t19 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t20 = (v3782 ^ v3760)
   t21 = (v3789 * v3749)
   t22 = (v3745 ^ v3796)
   t23 = (v3809 ^ v3807)
   t24 = (v3811 * v3807)
   t25 = (v3822 >> 0x3c)
   t26 = (v3831 >> 0x20)
   t27 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
   t28 = (v3847 ^ v3800)
   t29 = (v3840 ^ v3818)
   t30 = (v3856 * v3807)
   t31 = (v3863 ^ v3796)
   t32 = (v3874 ^ v3867)
   t33 = (v3876 | v3849)
   t34 = (v3892 ^ v3890)
   t35 = (v3894 * v3890)
   t36 = (v3905 >> 0x3c)
   t37 = (v3914 >> 0x20)
   t38 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t39 = (v3923 ^ v3901)
   t40 = (v3930 * v3890)
   t41 = (v3937 ^ v3796)
   t42 = (v3948 ^ v3941)
   t43 = (v3989 * v3368)
   t44 = (v3435 + v4014)
   t45 = (v3950 | v3883)
   t46 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t47 = (v3383 ^ v4138)
   t48 = (v4140 * v4138)
   t49 = (v4151 >> 0x3c)
   t50 = (v4160 >> 0x20)
   t51 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t52 = zext<?>(v4178)
   t53 = (v4169 ^ v4147)
   t54 = (v4197 * v4138)
   t55 = (v4204 ^ v3796)
   t56 = (v4234 - v4226)
   t57 = (v4244 + v4236)
   t58 = (v4246 * v4179)
   t59 = (v4254 + v4226)
   t60 = (v4381 - v4258)
   t61 = (v4750 - v4258)
   t62 = (v4752 - v4404)
   t63 = (v4810 + v4760)
   t64 = (v5008 + v4258)
   t65 = (v5018 - v5010)
   t66 = (v5204 * v3411)
   t67 = (v5252 - v4258)
   t68 = (v5254 - v4404)
   t69 = (v5270 - v5028)
   t70 = (v5286 + v5278)
   t71 = (v5010 + v3355)
   t72 = (v5296 + v5028)
   t73 = (v5312 + v5304)
   t74 = (v5347 * v5354)
   t75 = (v5402 + v5394)
   t76 = (v5404 * v5412)
   t77 = (v4743 - v5418)
   t78 = (v5434 + v5426)
   t79 = concat(extract<63:8>(v5436), 0xd3)
   t80 = concat(extract<63:8>(v5436), 0x2c)
   t81 = (v5497 * v5479)
   t82 = (v5503 + v5499)
   t83 = (v5499 - v5513)
   t84 = (v5553 + v5545)
   t85 = (v5595 * v5362)
   t86 = (v5601 | v5461)
   t87 = (v5610 * v5603)
   t88 = (v5368 + v5612)
   t89 = (v5587 - v5612)
   t90 = -(v5612)
   t91 = (v5634 + v5597)
   t92 = (v5616 + v5652)
   t93 = (v5642 - v5652)
   t94 = (v5719 | v5578)
   t95 = (v5744 * v5737)
   t96 = (v5750 + v5746)
   t97 = (v5752 * v3370)
   t98 = (v5728 * v5779)
   t99 = (v5789 * v5785)
  t100 = (v5791 + v5781)
  t101 = (v5785 * v5775)
  t102 = (v5809 + v5805)
  t103 = (v5866 * v5873)
  t104 = (v5875 * v5879)
  t105 = (v5887 + v5883)
  t106 = (v5920 + v5912)
  t107 = (v5997 * v5737)
  t108 = (v6003 + v5999)
  t109 = (v6005 * v2807)
  t110 = (v6028 * v5873)
  t111 = (v5881 * v6036)
  t112 = (v6038 + v6032)
  t113 = (v6030 * v6036)
  t114 = (v6050 + v5883)
  t115 = (v6042 + v6062)
  t116 = (v6054 - v6062)
  t117 = (v5245 - v5418)
  t118 = (v6121 + v6113)
  t119 = (v5418 + v3355)
  t120 = (v6147 + v6139)
  t121 = (v6182 * v5479)
  t122 = (v5912 - v5930)
  t123 = (v6202 + v6194)
  t124 = (v6190 + v3385)
  t125 = (v6216 + v5513)
  t126 = (v6232 + v5930)
  t127 = (v6256 + v6248)
  t128 = (v6258 + v5326)
  t129 = (v6476 * v6474)
  t130 = (v6482 >> 0x20)
  t131 = (v6491 >> 0x3c)
  t132 = (v6484 >> (zext<64>(extract<7:0>(v6493)) & 0x3f))
  t133 = (v6500 ^ v6478)
  t134 = (v6507 * v6474)
  t135 = (v6514 ^ v6472)
  t136 = (v6525 * v6518)
  t137 = -(v6527)
  t138 = (v8394 ^ v8392)
  t139 = (v8396 * v8392)
  t140 = (v8407 >> 0x3c)
  t141 = (v8416 >> 0x20)
  t142 = (v8418 >> (zext<64>(extract<7:0>(v8409)) & 0x3f))
  t143 = (v8434 ^ v8432)
  t144 = (v8436 * v8432)
  t145 = (v8447 >> 0x3c)
  t146 = (v8456 >> 0x20)
  t147 = (v8458 >> (zext<64>(extract<7:0>(v8449)) & 0x3f))
  t148 = (v8425 ^ v8403)
  t149 = (v8472 * v8392)
  t150 = (v8465 ^ v8443)
  t151 = (v8483 * v8432)
  t152 = (v8479 ^ v8490)
  t153 = (v8501 ^ v8494)
  t154 = (v8536 ^ v8523)
  t155 = (v8538 * v8523)
  t156 = (v8549 >> 0x3c)
  t157 = (v8558 >> 0x20)
  t158 = (v8560 >> (zext<64>(extract<7:0>(v8551)) & 0x3f))
  t159 = (v8567 ^ v8545)
  t160 = (v8574 * v8523)
  t161 = (v8581 ^ v8490)
  t162 = (v8603 ^ v8585)
  t163 = (v8605 | v8510)
  t164 = concat(0x0, ((v8635 == 1) ? 0x1 : 0x0))
  t165 = (v8641 ^ v8639)
  t166 = (v8643 * v8639)
  t167 = (v8654 >> 0x3c)
  t168 = (v8663 >> 0x20)
  t169 = (v8665 >> (zext<64>(extract<7:0>(v8656)) & 0x3f))
  t170 = (v8672 ^ v8650)
  t171 = (v8679 * v8639)
  t172 = (v8686 ^ v8490)
  t173 = (v8697 ^ v8690)
  t174 = concat(0x0, ((v8711 == 1) ? 0x1 : 0x0))
  t175 = (v8732 ^ v8730)
  t176 = (v8734 * v8730)
  t177 = (v8745 >> 0x3c)
  t178 = (v8754 >> 0x20)
  t179 = (v8756 >> (zext<64>(extract<7:0>(v8747)) & 0x3f))
  t180 = zext<?>(v8770)
  t181 = (v8763 ^ v8741)
  t182 = (v8789 * v8730)
  t183 = (v8802 ^ v8800)
  t184 = (v8804 * v8800)
  t185 = (v8815 >> 0x3c)
  t186 = (v8824 >> 0x20)
  t187 = (v8826 >> (zext<64>(extract<7:0>(v8817)) & 0x3f))
  t188 = (v8833 ^ v8811)
  t189 = (v8840 * v8800)
  t190 = (v8796 ^ v8847)
  t191 = (v8858 ^ v8851)
  t192 = (v8869 ^ v8867)
  t193 = (v8882 * v8867)
  t194 = (v8893 >> 0x3c)
  t195 = (v8902 >> 0x20)
  t196 = (v8904 >> (zext<64>(extract<7:0>(v8895)) & 0x3f))
  t197 = (v8911 ^ v8889)
  t198 = (v8918 * v8867)
  t199 = (v8925 ^ v8847)
  t200 = (v8949 ^ v8947)
  t201 = (v8951 * v8947)
  t202 = (v8962 >> 0x3c)
  t203 = (v8971 >> 0x20)
  t204 = (v8973 >> (zext<64>(extract<7:0>(v8964)) & 0x3f))
  t205 = (v8987 ^ v8940)
  t206 = (v8989 | v8860)
  t207 = (v8980 ^ v8958)
  t208 = (v9003 * v8947)
  t209 = (v9010 ^ v8847)
  t210 = (v9021 ^ v9014)
  t211 = (v9023 | v8996)
  t212 = concat(0x0, ((v9064 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v9266)
  t214 = (v9307 | v9267)
  t215 = (v9524 | v8771)
  t216 = (v9531 | v9497)
  t217 = (v9556 * v9538)
  t218 = (v9562 + v9558)
  t219 = (v10286 * v10299)
  t220 = (v10316 + v10301)
  t221 = (v10337 * v6934)
  t222 = (v11178 ^ v11176)
  t223 = (v11180 * v11176)
  t224 = (v11191 >> 0x3c)
  t225 = (v11200 >> 0x20)
  t226 = (v11202 >> (zext<64>(extract<7:0>(v11193)) & 0x3f))
  t227 = (v11209 ^ v11187)
  t228 = (v11216 * v11176)
  t229 = (v11223 ^ v8490)
  t230 = (v11227 - v11244)
  t231 = (v11256 + v11248)
  t232 = (v11258 * v11266)
  t233 = (v11274 ^ v11272)
  t234 = (v11276 * v11272)
  t235 = (v11287 >> 0x3c)
  t236 = (v11296 >> 0x20)
  t237 = (v11298 >> (zext<64>(extract<7:0>(v11289)) & 0x3f))
  t238 = (v11268 + v11244)
  t239 = (v11305 ^ v11283)
  t240 = (v11320 * v11272)
  t241 = (v11327 ^ v8847)
  t242 = (v11349 - v11312)
  t243 = (v11363 - v11312)
  t244 = (v11365 - v11359)
  t245 = (v11381 + v11373)
  t246 = (v11383 * v9267)
  t247 = (v11442 - v11312)
  t248 = (v11453 - v11359)
  t249 = (v11461 - v11449)
  t250 = (v11477 + v11469)
  t251 = (v11359 + v11449)
  t252 = (v11491 + v11312)
  t253 = (v11493 + v11487)
  t254 = (v11541 - v11495)
  t255 = (v11562 - v11312)
  t256 = (v11569 - v11359)
  t257 = (v11577 - v11449)
  t258 = (v11585 - v11487)
  t259 = (v11613 + v11605)
  t260 = (v11312 + v10851)
  t261 = (v11623 + v11491)
  t262 = (v11631 + v11487)
  t263 = (v11655 + v11647)
  t264 = (v11745 * v11755)
  t265 = (v11792 & v10877)
  t266 = (v11702 - v11762)
  t267 = (v11811 + v11818)
  t268 = (v11713 - v11762)
  t269 = (v11840 - v11836)
  t270 = (v11762 + v11694)
  t271 = (v11877 - v11836)
  t272 = (v11818 + v10877)
  t273 = (v11893 - v11836)
  t274 = (v11869 + v11836)
  t275 = (v11848 * v11917)
  t276 = (v11885 - v11919)
  t277 = (v11901 - v11919)
  t278 = (v11909 + v11919)
  t279 = (v11931 - v11949)
  t280 = (v11939 + v11949)
  t281 = (v11969 * v9538)
  t282 = (v11975 + v11971)
  t283 = (v11977 * v10877)
  t284 = (v12024 >> 0x29)
  t285 = (v12026 + v10301)
  t286 = (v12064 * v12079)
  t287 = (v12056 - v12081)
  t288 = (v12093 + v12081)
  t289 = (v12105 * v12107)
  t290 = (v12115 * v12107)
  t291 = (v12109 + v12097)
  t292 = (v12122 - v12097)
  t293 = (v12079 - v12097)
  t294 = (v12152 * v11917)
  t295 = (v12126 + v12154)
  t296 = (v12150 - v12154)
  t297 = (v12134 - v12154)
  t298 = (v12160 + v12184)
  t299 = (v12176 - v12184)
  t300 = (v12240 - v12231)
  t301 = (v12252 & v12250)
  t302 = (v12261 & v12250)
  t303 = (v12270 >> 0x23)
  t304 = zext<?>(v12290)
  t305 = zext<?>(v12306)
  t306 = (v12250 & v12242)
  t307 = zext<?>(v12330)
  t308 = (v12331 << 0x23)
  t309 = (v12315 - v12346)
  t310 = (v12348 + v12339)
  t311 = (v12356 * v12066)
  t312 = (v12346 + v12364)
  t313 = -(v12368)
  t314 = (v12364 + v12388)
  t315 = -(v12392)
  t316 = (v12408 * v12158)
  t317 = (v12416 & v12414)
  t318 = (v12238 & v12414)
  t319 = (v12229 >> 0x25)
  t320 = zext<?>(v12448)
  t321 = zext<?>(v12464)
  t322 = (v12242 & v12414)
  t323 = zext<?>(v12488)
  t324 = (v12489 << 0x25)
  t325 = (v12473 - v12386)
  t326 = (v12521 - v12388)
  t327 = (v12529 + v12514)
  t328 = (v12388 + v12386)
  t329 = (v12537 - v12410)
  t330 = (v12400 - v12410)
  t331 = (v12545 + v12410)
  t332 = (v12561 - v12577)
  t333 = (v12569 + v12577)
  t334 = (v12647 * v12656)
  t335 = (v12613 - v12658)
  t336 = (v12662 + v11016)
  t337 = (v12658 + v11792)
  t338 = (v12698 | v8503)
  t339 = (v12700 | v8605)
  t340 = concat(0x0, ((v12729 == 0) ? 0x1 : 0x0))
  t341 = zext<?>(v12733)
  t342 = (v12743 | v12734)
  t343 = (v12750 | v12645)
  t344 = (v12757 * v12709)
  t345 = zext<?>(v12803)
  t346 = zext<?>(v12813)
  t347 = concat(extract<63:8>(v12603), 0x0)
  t348 = (v12980 * v12976)
  t349 = (v12982 + v12787)
  t350 = (v13004 * v12988)
  t351 = (v12996 - v13006)
  t352 = (v13018 + v13006)
  t353 = (v13032 * v12978)
  t354 = (v13038 * v12978)
  t355 = (v13034 + v13024)
  t356 = (v13045 - v13024)
  t357 = (v12988 - v13024)
  t358 = (v13073 * v12801)
  t359 = (v13049 + v13075)
  t360 = (v13065 - v13075)
  t361 = (v13057 - v13075)
  t362 = (v13079 + v13107)
  t363 = (v13095 - v13107)
  t364 = (v13152 - v13150)
  t365 = (v13162 + v13154)
  t366 = (v13164 * v12801)
  t367 = (v13184 + v13192)
  t368 = (v13231 * v8771)
  t369 = (v13225 - v13239)
  t370 = (v13251 + v13243)
  t371 = (v13243 - v13261)
  t372 = (v13273 + v13265)
  t373 = (v13275 * v12801)
  t374 = (v13265 - v13283)
  t375 = (v13295 + v13287)
  t376 = (v13287 - v13305)
  t377 = (v13317 + v13309)
  t378 = (v13339 + v13331)
  t379 = (v13353 + v13239)
  t380 = (v13361 + v13261)
  t381 = (v13369 + v13283)
  t382 = (v13377 + v13305)
  t383 = (v13409 + v13401)
  t384 = (v13411 + v11671)
  t385 = (v13595 * v13593)
  t386 = (v13601 >> 0x20)
  t387 = (v13610 >> 0x3c)
  t388 = (v13603 >> (zext<64>(extract<7:0>(v13612)) & 0x3f))
  t389 = (v13619 ^ v13597)
  t390 = (v13628 * v13593)
  t391 = (v13635 ^ v13589)
  t392 = (v13591 << 0x30)
  t393 = (v13646 | v13485)
  t394 = (v13660 * v13639)
  t395 = -(v13662)
  t396 = (v13678 * v13639)
  t397 = (v13684 ^ v13589)
  t398 = (v13686 ^ v13680)
  t399 = (v13700 * v13639)
  t400 = (v13706 - v13702)
  t401 = extract<63:56>(v2048)
  t402 = extract<55:48>(v2048)
  t403 = extract<47:40>(v2048)
  t404 = extract<39:32>(v2048)
  t405 = extract<31:24>(v2048)
  t406 = extract<23:16>(v2048)
  t407 = extract<15:8>(v2048)
  t408 = extract<63:56>(v2050)
  t409 = extract<55:48>(v2050)
  t410 = extract<47:40>(v2050)
  t411 = extract<39:32>(v2050)
  t412 = extract<31:24>(v2050)
  t413 = extract<23:16>(v2050)
  t414 = extract<15:8>(v2050)
  t415 = extract<63:56>(v2054)
  t416 = extract<55:48>(v2054)
  t417 = extract<47:40>(v2054)
  t418 = extract<39:32>(v2054)
  t419 = extract<31:24>(v2054)
  t420 = extract<23:16>(v2054)
  t421 = extract<15:8>(v2054)
  t422 = extract<63:56>(v2058)
  t423 = extract<55:48>(v2058)
  t424 = extract<47:40>(v2058)
  t425 = extract<39:32>(v2058)
  t426 = extract<31:24>(v2058)
  t427 = extract<23:16>(v2058)
  t428 = extract<15:8>(v2058)
  t429 = extract<63:56>(v2056)
  t430 = extract<55:48>(v2056)
  t431 = extract<47:40>(v2056)
  t432 = extract<39:32>(v2056)
  t433 = extract<31:24>(v2056)
  t434 = extract<23:16>(v2056)
  t435 = extract<15:8>(v2056)
  t436 = extract<63:56>(v2051)
  t437 = extract<55:48>(v2051)
  t438 = extract<47:40>(v2051)
  t439 = extract<39:32>(v2051)
  t440 = extract<31:24>(v2051)
  t441 = extract<23:16>(v2051)
  t442 = extract<15:8>(v2051)
  t443 = extract<63:56>(v2053)
  t444 = extract<55:48>(v2053)
  t445 = extract<47:40>(v2053)
  t446 = extract<39:32>(v2053)
  t447 = extract<31:24>(v2053)
  t448 = extract<23:16>(v2053)
  t449 = extract<15:8>(v2053)
  t450 = extract<63:56>(v2055)
  t451 = extract<55:48>(v2055)
  t452 = extract<47:40>(v2055)
  t453 = extract<39:32>(v2055)
  t454 = extract<31:24>(v2055)
  t455 = extract<23:16>(v2055)
  t456 = extract<15:8>(v2055)
  t457 = extract<63:56>(v2057)
  t458 = extract<55:48>(v2057)
  t459 = extract<47:40>(v2057)
  t460 = extract<39:32>(v2057)
  t461 = extract<31:24>(v2057)
  t462 = extract<23:16>(v2057)
  t463 = extract<15:8>(v2057)
  t464 = extract<63:56>(v2403)
  t465 = extract<55:48>(v2403)
  t466 = extract<47:40>(v2403)
  t467 = extract<39:32>(v2403)
  t468 = extract<31:24>(v2403)
  t469 = extract<23:16>(v2403)
  t470 = extract<15:8>(v2403)
  t471 = extract<63:56>(v2059)
  t472 = extract<55:48>(v2059)
  t473 = extract<47:40>(v2059)
  t474 = extract<39:32>(v2059)
  t475 = extract<31:24>(v2059)
  t476 = extract<23:16>(v2059)
  t477 = extract<15:8>(v2059)
  t478 = extract<63:56>(v2049)
  t479 = extract<55:48>(v2049)
  t480 = extract<47:40>(v2049)
  t481 = extract<39:32>(v2049)
  t482 = extract<31:24>(v2049)
  t483 = extract<23:16>(v2049)
  t484 = extract<15:8>(v2049)
  t485 = extract<63:56>(v2807)
  t486 = extract<55:48>(v2807)
  t487 = extract<47:40>(v2807)
  t488 = extract<39:32>(v2807)
  t489 = extract<31:24>(v2807)
  t490 = extract<23:16>(v2807)
  t491 = extract<15:8>(v2807)
  t492 = extract<63:56>(v3370)
  t493 = extract<55:48>(v3370)
  t494 = extract<47:40>(v3370)
  t495 = extract<39:32>(v3370)
  t496 = extract<31:24>(v3370)
  t497 = extract<23:16>(v3370)
  t498 = extract<15:8>(v3370)
  t499 = extract<63:56>(v3398)
  t500 = extract<55:48>(v3398)
  t501 = extract<47:40>(v3398)
  t502 = extract<39:32>(v3398)
  t503 = extract<31:24>(v3398)
  t504 = extract<23:16>(v3398)
  t505 = extract<15:8>(v3398)
  t506 = extract<63:56>(v3411)
  t507 = extract<55:48>(v3411)
  t508 = extract<47:40>(v3411)
  t509 = extract<39:32>(v3411)
  t510 = extract<31:24>(v3411)
  t511 = extract<23:16>(v3411)
  t512 = extract<15:8>(v3411)
  t513 = extract<63:56>(v3368)
  t514 = extract<55:48>(v3368)
  t515 = extract<47:40>(v3368)
  t516 = extract<39:32>(v3368)
  t517 = extract<31:24>(v3368)
  t518 = extract<23:16>(v3368)
  t519 = extract<15:8>(v3368)
  t520 = extract<63:56>(v4014)
  t521 = extract<55:48>(v4014)
  t522 = extract<47:40>(v4014)
  t523 = extract<39:32>(v4014)
  t524 = extract<31:24>(v4014)
  t525 = extract<23:16>(v4014)
  t526 = extract<15:8>(v4014)
  t527 = extract<63:56>(v4033)
  t528 = extract<55:48>(v4033)
  t529 = extract<47:40>(v4033)
  t530 = extract<39:32>(v4033)
  t531 = extract<31:24>(v4033)
  t532 = extract<23:16>(v4033)
  t533 = extract<15:8>(v4033)
  t534 = (extract<31:0>(v4176) & 0x1)
  t535 = extract<63:56>(v4179)
  t536 = extract<55:48>(v4179)
  t537 = extract<47:40>(v4179)
  t538 = extract<39:32>(v4179)
  t539 = extract<31:24>(v4178)
  t540 = extract<23:16>(v4178)
  t541 = extract<15:8>(v4178)
  t542 = extract<63:56>(v4208)
  t543 = extract<55:48>(v4208)
  t544 = extract<47:40>(v4208)
  t545 = extract<39:32>(v4208)
  t546 = extract<31:24>(v4208)
  t547 = extract<23:16>(v4208)
  t548 = extract<15:8>(v4208)
  t549 = extract<63:56>(v5215)
  t550 = extract<55:48>(v5215)
  t551 = extract<47:40>(v5215)
  t552 = extract<39:32>(v5215)
  t553 = extract<31:24>(v5215)
  t554 = extract<23:16>(v5215)
  t555 = extract<15:8>(v5215)
  t556 = extract<63:56>(v5326)
  t557 = extract<55:48>(v5326)
  t558 = extract<47:40>(v5326)
  t559 = extract<39:32>(v5326)
  t560 = extract<31:24>(v5326)
  t561 = extract<23:16>(v5326)
  t562 = extract<15:8>(v5326)
  t563 = extract<63:56>(v5479)
  t564 = extract<55:48>(v5479)
  t565 = extract<47:40>(v5479)
  t566 = extract<39:32>(v5479)
  t567 = extract<63:56>(v5513)
  t568 = extract<55:48>(v5513)
  t569 = extract<47:40>(v5513)
  t570 = extract<39:32>(v5513)
  t571 = extract<31:24>(v5513)
  t572 = extract<23:16>(v5513)
  t573 = extract<15:8>(v5513)
  t574 = extract<63:56>(v5686)
  t575 = extract<55:48>(v5686)
  t576 = extract<47:40>(v5686)
  t577 = extract<39:32>(v5686)
  t578 = extract<31:24>(v5686)
  t579 = extract<23:16>(v5686)
  t580 = extract<15:8>(v5686)
  t581 = extract<63:56>(v5676)
  t582 = extract<55:48>(v5676)
  t583 = extract<47:40>(v5676)
  t584 = extract<39:32>(v5676)
  t585 = extract<31:24>(v5676)
  t586 = extract<23:16>(v5676)
  t587 = extract<15:8>(v5676)
  t588 = extract<63:56>(v5760)
  t589 = extract<55:48>(v5760)
  t590 = extract<47:40>(v5760)
  t591 = extract<39:32>(v5760)
  t592 = extract<31:24>(v5760)
  t593 = extract<23:16>(v5760)
  t594 = extract<15:8>(v5760)
  t595 = extract<63:56>(v5825)
  t596 = extract<55:48>(v5825)
  t597 = extract<47:40>(v5825)
  t598 = extract<39:32>(v5825)
  t599 = extract<31:24>(v5825)
  t600 = extract<23:16>(v5825)
  t601 = extract<15:8>(v5825)
  t602 = extract<63:56>(v5897)
  t603 = extract<55:48>(v5897)
  t604 = extract<47:40>(v5897)
  t605 = extract<39:32>(v5897)
  t606 = extract<31:24>(v5897)
  t607 = extract<23:16>(v5897)
  t608 = extract<15:8>(v5897)
  t609 = extract<63:56>(v5982)
  t610 = extract<55:48>(v5982)
  t611 = extract<47:40>(v5982)
  t612 = extract<39:32>(v5982)
  t613 = extract<31:24>(v5982)
  t614 = extract<23:16>(v5982)
  t615 = extract<15:8>(v5982)
  t616 = extract<63:56>(v6013)
  t617 = extract<55:48>(v6013)
  t618 = extract<47:40>(v6013)
  t619 = extract<39:32>(v6013)
  t620 = extract<31:24>(v6013)
  t621 = extract<23:16>(v6013)
  t622 = extract<15:8>(v6013)
  t623 = extract<63:56>(v6084)
  t624 = extract<55:48>(v6084)
  t625 = extract<47:40>(v6084)
  t626 = extract<39:32>(v6084)
  t627 = extract<31:24>(v6084)
  t628 = extract<23:16>(v6084)
  t629 = extract<15:8>(v6084)
  t630 = extract<63:56>(v6161)
  t631 = extract<55:48>(v6161)
  t632 = extract<47:40>(v6161)
  t633 = extract<39:32>(v6161)
  t634 = extract<31:24>(v6161)
  t635 = extract<23:16>(v6161)
  t636 = extract<15:8>(v6161)
  t637 = extract<63:56>(v6338)
  t638 = extract<55:48>(v6338)
  t639 = extract<47:40>(v6338)
  t640 = extract<39:32>(v6338)
  t641 = extract<31:24>(v6338)
  t642 = extract<23:16>(v6338)
  t643 = extract<15:8>(v6338)
  t644 = extract<63:56>(v6314)
  t645 = extract<55:48>(v6314)
  t646 = extract<47:40>(v6314)
  t647 = extract<39:32>(v6314)
  t648 = extract<31:24>(v6314)
  t649 = extract<23:16>(v6314)
  t650 = extract<15:8>(v6314)
  t651 = extract<63:56>(v6312)
  t652 = extract<55:48>(v6312)
  t653 = extract<47:40>(v6312)
  t654 = extract<39:32>(v6312)
  t655 = extract<31:24>(v6312)
  t656 = extract<23:16>(v6312)
  t657 = extract<15:8>(v6312)
  t658 = extract<63:56>(v6322)
  t659 = extract<55:48>(v6322)
  t660 = extract<47:40>(v6322)
  t661 = extract<39:32>(v6322)
  t662 = extract<31:24>(v6322)
  t663 = extract<23:16>(v6322)
  t664 = extract<15:8>(v6322)
  t665 = extract<63:56>(v6354)
  t666 = extract<55:48>(v6354)
  t667 = extract<47:40>(v6354)
  t668 = extract<39:32>(v6354)
  t669 = extract<31:24>(v6354)
  t670 = extract<23:16>(v6354)
  t671 = extract<15:8>(v6354)
  t672 = extract<63:56>(v6344)
  t673 = extract<55:48>(v6344)
  t674 = extract<47:40>(v6344)
  t675 = extract<39:32>(v6344)
  t676 = extract<31:24>(v6344)
  t677 = extract<23:16>(v6344)
  t678 = extract<15:8>(v6344)
  t679 = extract<63:56>(v6352)
  t680 = extract<55:48>(v6352)
  t681 = extract<47:40>(v6352)
  t682 = extract<39:32>(v6352)
  t683 = extract<31:24>(v6352)
  t684 = extract<23:16>(v6352)
  t685 = extract<15:8>(v6352)
  t686 = extract<63:56>(v6478)
  t687 = extract<55:48>(v6478)
  t688 = extract<47:40>(v6478)
  t689 = extract<39:32>(v6478)
  t690 = extract<31:24>(v6478)
  t691 = extract<23:16>(v6478)
  t692 = extract<15:8>(v6478)
  t693 = extract<63:56>(v6580)
  t694 = extract<55:48>(v6580)
  t695 = extract<47:40>(v6580)
  t696 = extract<39:32>(v6580)
  t697 = extract<31:24>(v6580)
  t698 = extract<23:16>(v6580)
  t699 = extract<15:8>(v6580)
  t700 = extract<63:56>(v6583)
  t701 = extract<55:48>(v6583)
  t702 = extract<47:40>(v6583)
  t703 = extract<39:32>(v6583)
  t704 = extract<31:24>(v6583)
  t705 = extract<23:16>(v6583)
  t706 = extract<15:8>(v6583)
  t707 = extract<63:56>(v6577)
  t708 = extract<55:48>(v6577)
  t709 = extract<47:40>(v6577)
  t710 = extract<39:32>(v6577)
  t711 = extract<31:24>(v6577)
  t712 = extract<23:16>(v6577)
  t713 = extract<15:8>(v6577)
  t714 = extract<63:56>(v6568)
  t715 = extract<55:48>(v6568)
  t716 = extract<47:40>(v6568)
  t717 = extract<39:32>(v6568)
  t718 = extract<31:24>(v6568)
  t719 = extract<23:16>(v6568)
  t720 = extract<15:8>(v6568)
  t721 = extract<63:56>(v6332)
  t722 = extract<55:48>(v6332)
  t723 = extract<47:40>(v6332)
  t724 = extract<39:32>(v6332)
  t725 = extract<31:24>(v6332)
  t726 = extract<23:16>(v6332)
  t727 = extract<15:8>(v6332)
  t728 = extract<63:56>(v6336)
  t729 = extract<55:48>(v6336)
  t730 = extract<47:40>(v6336)
  t731 = extract<39:32>(v6336)
  t732 = extract<31:24>(v6336)
  t733 = extract<23:16>(v6336)
  t734 = extract<15:8>(v6336)
  t735 = extract<63:56>(v6586)
  t736 = extract<55:48>(v6586)
  t737 = extract<47:40>(v6586)
  t738 = extract<39:32>(v6586)
  t739 = extract<31:24>(v6586)
  t740 = extract<23:16>(v6586)
  t741 = extract<15:8>(v6586)
  t742 = extract<63:56>(v6571)
  t743 = extract<55:48>(v6571)
  t744 = extract<47:40>(v6571)
  t745 = extract<39:32>(v6571)
  t746 = extract<31:24>(v6571)
  t747 = extract<23:16>(v6571)
  t748 = extract<15:8>(v6571)
  t749 = extract<63:56>(v6934)
  t750 = extract<55:48>(v6934)
  t751 = extract<47:40>(v6934)
  t752 = extract<39:32>(v6934)
  t753 = extract<31:24>(v6934)
  t754 = extract<23:16>(v6934)
  t755 = extract<15:8>(v6934)
  t756 = extract<63:56>(v6574)
  t757 = extract<55:48>(v6574)
  t758 = extract<47:40>(v6574)
  t759 = extract<39:32>(v6574)
  t760 = extract<31:24>(v6574)
  t761 = extract<23:16>(v6574)
  t762 = extract<15:8>(v6574)
  t763 = extract<63:56>(v6358)
  t764 = extract<55:48>(v6358)
  t765 = extract<47:40>(v6358)
  t766 = extract<39:32>(v6358)
  t767 = extract<31:24>(v6358)
  t768 = extract<23:16>(v6358)
  t769 = extract<15:8>(v6358)
  t770 = extract<63:56>(v8503)
  t771 = extract<55:48>(v8503)
  t772 = extract<47:40>(v8503)
  t773 = extract<39:32>(v8503)
  t774 = extract<31:24>(v8503)
  t775 = extract<23:16>(v8503)
  t776 = extract<15:8>(v8503)
  t777 = extract<63:56>(v8390)
  t778 = extract<55:48>(v8390)
  t779 = extract<47:40>(v8390)
  t780 = extract<39:32>(v8390)
  t781 = extract<31:24>(v8390)
  t782 = extract<23:16>(v8390)
  t783 = extract<15:8>(v8390)
  t784 = extract<63:56>(v8490)
  t785 = extract<55:48>(v8490)
  t786 = extract<47:40>(v8490)
  t787 = extract<39:32>(v8490)
  t788 = extract<31:24>(v8490)
  t789 = extract<23:16>(v8490)
  t790 = extract<15:8>(v8490)
  t791 = extract<63:56>(v8605)
  t792 = extract<55:48>(v8605)
  t793 = extract<47:40>(v8605)
  t794 = extract<39:32>(v8605)
  t795 = extract<31:24>(v8605)
  t796 = extract<23:16>(v8605)
  t797 = extract<15:8>(v8605)
  t798 = extract<63:56>(v8706)
  t799 = extract<55:48>(v8706)
  t800 = extract<47:40>(v8706)
  t801 = extract<39:32>(v8706)
  t802 = extract<31:24>(v8706)
  t803 = extract<23:16>(v8706)
  t804 = extract<15:8>(v8706)
  t805 = (extract<31:0>(v8726) & extract<31:0>(v8637))
  t806 = extract<63:56>(v8771)
  t807 = extract<55:48>(v8771)
  t808 = extract<47:40>(v8771)
  t809 = extract<39:32>(v8771)
  t810 = extract<31:24>(v8770)
  t811 = extract<23:16>(v8770)
  t812 = extract<15:8>(v8770)
  t813 = extract<63:56>(v8728)
  t814 = extract<55:48>(v8728)
  t815 = extract<47:40>(v8728)
  t816 = extract<39:32>(v8728)
  t817 = extract<31:24>(v8728)
  t818 = extract<23:16>(v8728)
  t819 = extract<15:8>(v8728)
  t820 = extract<63:56>(v8847)
  t821 = extract<55:48>(v8847)
  t822 = extract<47:40>(v8847)
  t823 = extract<39:32>(v8847)
  t824 = extract<31:24>(v8847)
  t825 = extract<23:16>(v8847)
  t826 = extract<15:8>(v8847)
  t827 = (extract<31:0>(v9066) & 0x1)
  t828 = extract<63:56>(v9267)
  t829 = extract<55:48>(v9267)
  t830 = extract<47:40>(v9267)
  t831 = extract<39:32>(v9267)
  t832 = extract<31:24>(v9266)
  t833 = extract<23:16>(v9266)
  t834 = extract<15:8>(v9266)
  t835 = extract<63:56>(v9497)
  t836 = extract<55:48>(v9497)
  t837 = extract<47:40>(v9497)
  t838 = extract<39:32>(v9497)
  t839 = extract<31:24>(v9497)
  t840 = extract<23:16>(v9497)
  t841 = extract<15:8>(v9497)
  t842 = extract<63:56>(v9538)
  t843 = extract<55:48>(v9538)
  t844 = extract<47:40>(v9538)
  t845 = extract<39:32>(v9538)
  t846 = extract<31:24>(v9538)
  t847 = extract<23:16>(v9538)
  t848 = extract<15:8>(v9538)
  t849 = extract<63:56>(v9564)
  t850 = extract<55:48>(v9564)
  t851 = extract<47:40>(v9564)
  t852 = extract<39:32>(v9564)
  t853 = extract<31:24>(v9564)
  t854 = extract<23:16>(v9564)
  t855 = extract<15:8>(v9564)
  t856 = extract<63:56>(v10286)
  t857 = extract<55:48>(v10286)
  t858 = extract<47:40>(v10286)
  t859 = extract<39:32>(v10286)
  t860 = extract<31:24>(v10286)
  t861 = extract<23:16>(v10286)
  t862 = extract<15:8>(v10286)
  t863 = extract<63:56>(v10301)
  t864 = extract<55:48>(v10301)
  t865 = extract<47:40>(v10301)
  t866 = extract<39:32>(v10301)
  t867 = extract<31:24>(v10301)
  t868 = extract<23:16>(v10301)
  t869 = extract<15:8>(v10301)
  t870 = extract<63:56>(v10318)
  t871 = extract<55:48>(v10318)
  t872 = extract<47:40>(v10318)
  t873 = extract<39:32>(v10318)
  t874 = extract<31:24>(v10318)
  t875 = extract<23:16>(v10318)
  t876 = extract<15:8>(v10318)
  t877 = extract<63:56>(v10339)
  t878 = extract<55:48>(v10339)
  t879 = extract<47:40>(v10339)
  t880 = extract<39:32>(v10339)
  t881 = extract<31:24>(v10339)
  t882 = extract<23:16>(v10339)
  t883 = extract<15:8>(v10339)
  t884 = extract<63:56>(v10879)
  t885 = extract<55:48>(v10879)
  t886 = extract<47:40>(v10879)
  t887 = extract<39:32>(v10879)
  t888 = extract<31:24>(v10879)
  t889 = extract<23:16>(v10879)
  t890 = extract<15:8>(v10879)
  t891 = extract<63:56>(v10892)
  t892 = extract<55:48>(v10892)
  t893 = extract<47:40>(v10892)
  t894 = extract<39:32>(v10892)
  t895 = extract<31:24>(v10892)
  t896 = extract<23:16>(v10892)
  t897 = extract<15:8>(v10892)
  t898 = extract<63:56>(v10905)
  t899 = extract<55:48>(v10905)
  t900 = extract<47:40>(v10905)
  t901 = extract<39:32>(v10905)
  t902 = extract<31:24>(v10905)
  t903 = extract<23:16>(v10905)
  t904 = extract<15:8>(v10905)
  t905 = extract<63:56>(v10918)
  t906 = extract<55:48>(v10918)
  t907 = extract<47:40>(v10918)
  t908 = extract<39:32>(v10918)
  t909 = extract<31:24>(v10918)
  t910 = extract<23:16>(v10918)
  t911 = extract<15:8>(v10918)
  t912 = extract<63:56>(v10931)
  t913 = extract<55:48>(v10931)
  t914 = extract<47:40>(v10931)
  t915 = extract<39:32>(v10931)
  t916 = extract<31:24>(v10931)
  t917 = extract<23:16>(v10931)
  t918 = extract<15:8>(v10931)
  t919 = extract<63:56>(v11331)
  t920 = extract<55:48>(v11331)
  t921 = extract<47:40>(v11331)
  t922 = extract<39:32>(v11331)
  t923 = extract<31:24>(v11331)
  t924 = extract<23:16>(v11331)
  t925 = extract<15:8>(v11331)
  t926 = extract<63:56>(v11671)
  t927 = extract<55:48>(v11671)
  t928 = extract<47:40>(v11671)
  t929 = extract<39:32>(v11671)
  t930 = extract<31:24>(v11671)
  t931 = extract<23:16>(v11671)
  t932 = extract<15:8>(v11671)
  t933 = extract<63:56>(v12009)
  t934 = extract<55:48>(v12009)
  t935 = extract<47:40>(v12009)
  t936 = extract<39:32>(v12009)
  t937 = extract<31:24>(v12009)
  t938 = extract<23:16>(v12009)
  t939 = extract<15:8>(v12009)
  t940 = extract<63:56>(v11766)
  t941 = extract<55:48>(v11766)
  t942 = extract<47:40>(v11766)
  t943 = extract<39:32>(v11766)
  t944 = extract<63:56>(v12208)
  t945 = extract<55:48>(v12208)
  t946 = extract<47:40>(v12208)
  t947 = extract<39:32>(v12208)
  t948 = extract<31:24>(v12208)
  t949 = extract<23:16>(v12208)
  t950 = extract<15:8>(v12208)
  t951 = extract<31:0>(v12272)
  t952 = (v12263 - v12254)
  t953 = (extract<31:0>(v12272) + zext<?>(v12300))
  t954 = (v12263 - v12315)
  t955 = (v12306 - (v12290 + zext<?>(v12324)))
  t956 = extract<31:0>(v12432)
  t957 = (v12425 - v12473)
  t958 = (v12464 - (v12448 + zext<?>(v12482)))
  t959 = (extract<31:0>(v12731) & 0x1)
  t960 = (v12733 | v9266)
  t961 = (v12803 | 0x1)
  t962 = extract<63:56>(v12830)
  t963 = extract<55:48>(v12830)
  t964 = extract<47:40>(v12830)
  t965 = extract<39:32>(v12830)
  t966 = extract<31:24>(v12830)
  t967 = extract<23:16>(v12830)
  t968 = extract<15:8>(v12830)
  t969 = extract<63:56>(v12048)
  t970 = extract<55:48>(v12048)
  t971 = extract<47:40>(v12048)
  t972 = extract<39:32>(v12048)
  t973 = extract<31:24>(v12048)
  t974 = extract<23:16>(v12048)
  t975 = extract<15:8>(v12048)
  t976 = extract<63:56>(v12854)
  t977 = extract<55:48>(v12854)
  t978 = extract<47:40>(v12854)
  t979 = extract<39:32>(v12854)
  t980 = extract<31:24>(v12854)
  t981 = extract<23:16>(v12854)
  t982 = extract<15:8>(v12854)
  t983 = extract<63:56>(v12867)
  t984 = extract<55:48>(v12867)
  t985 = extract<47:40>(v12867)
  t986 = extract<39:32>(v12867)
  t987 = extract<31:24>(v12867)
  t988 = extract<23:16>(v12867)
  t989 = extract<15:8>(v12867)
  t990 = extract<63:56>(v12603)
  t991 = extract<55:48>(v12603)
  t992 = extract<47:40>(v12603)
  t993 = extract<39:32>(v12603)
  t994 = extract<31:24>(v12603)
  t995 = extract<23:16>(v12603)
  t996 = extract<15:8>(v12603)
  t997 = extract<63:56>(v12690)
  t998 = extract<55:48>(v12690)
  t999 = extract<47:40>(v12690)
  t1000 = extract<39:32>(v12690)
  t1001 = extract<31:24>(v12690)
  t1002 = extract<23:16>(v12690)
  t1003 = extract<15:8>(v12690)
  t1004 = extract<63:56>(v12776)
  t1005 = extract<55:48>(v12776)
  t1006 = extract<47:40>(v12776)
  t1007 = extract<39:32>(v12776)
  t1008 = extract<31:24>(v12776)
  t1009 = extract<23:16>(v12776)
  t1010 = extract<15:8>(v12776)
  t1011 = extract<63:56>(v12963)
  t1012 = extract<55:48>(v12963)
  t1013 = extract<47:40>(v12963)
  t1014 = extract<39:32>(v12963)
  t1015 = extract<31:24>(v12963)
  t1016 = extract<23:16>(v12963)
  t1017 = extract<15:8>(v12963)
  t1018 = extract<63:56>(v13131)
  t1019 = extract<55:48>(v13131)
  t1020 = extract<47:40>(v13131)
  t1021 = extract<39:32>(v13131)
  t1022 = extract<31:24>(v13131)
  t1023 = extract<23:16>(v13131)
  t1024 = extract<15:8>(v13131)
  t1025 = extract<63:56>(v13196)
  t1026 = extract<55:48>(v13196)
  t1027 = extract<47:40>(v13196)
  t1028 = extract<39:32>(v13196)
  t1029 = extract<31:24>(v13196)
  t1030 = extract<23:16>(v13196)
  t1031 = extract<15:8>(v13196)
  t1032 = extract<63:56>(v13467)
  t1033 = extract<55:48>(v13467)
  t1034 = extract<47:40>(v13467)
  t1035 = extract<39:32>(v13467)
  t1036 = extract<31:24>(v13467)
  t1037 = extract<23:16>(v13467)
  t1038 = extract<15:8>(v13467)
  t1039 = extract<63:56>(v13475)
  t1040 = extract<55:48>(v13475)
  t1041 = extract<47:40>(v13475)
  t1042 = extract<39:32>(v13475)
  t1043 = extract<31:24>(v13475)
  t1044 = extract<23:16>(v13475)
  t1045 = extract<15:8>(v13475)
  t1046 = extract<63:56>(v13507)
  t1047 = extract<55:48>(v13507)
  t1048 = extract<47:40>(v13507)
  t1049 = extract<39:32>(v13507)
  t1050 = extract<31:24>(v13507)
  t1051 = extract<23:16>(v13507)
  t1052 = extract<15:8>(v13507)
  t1053 = extract<63:56>(v13505)
  t1054 = extract<55:48>(v13505)
  t1055 = extract<47:40>(v13505)
  t1056 = extract<39:32>(v13505)
  t1057 = extract<31:24>(v13505)
  t1058 = extract<23:16>(v13505)
  t1059 = extract<15:8>(v13505)
  t1060 = extract<7:0>(v13653)
  t1061 = (0x2 * extract<7:0>(v13653))
  t1062 = (0x3 * extract<7:0>(v13653))
  t1063 = (0x4 * extract<7:0>(v13653))
  t1064 = (0x5 * extract<7:0>(v13653))
  t1065 = (0x6 * extract<7:0>(v13653))
  t1066 = (0x7 * extract<7:0>(v13653))
  t1067 = (0x8 * extract<7:0>(v13653))
  t1068 = (0x9 * extract<7:0>(v13653))
  t1069 = (0xa * extract<7:0>(v13653))
  t1070 = (0xb * extract<7:0>(v13653))
  t1071 = (0xc * extract<7:0>(v13653))
  t1072 = (0xd * extract<7:0>(v13653))
  t1073 = (0xe * extract<7:0>(v13653))
  t1074 = (0xf * extract<7:0>(v13653))
  t1075 = (0x10 * extract<7:0>(v13653))
  t1076 = (0x11 * extract<7:0>(v13653))
  t1077 = (0x12 * extract<7:0>(v13653))
  t1078 = (0x13 * extract<7:0>(v13653))
  t1079 = (0x14 * extract<7:0>(v13653))
  t1080 = (0x15 * extract<7:0>(v13653))
  t1081 = (0x16 * extract<7:0>(v13653))
  t1082 = (0x17 * extract<7:0>(v13653))
  t1083 = (0x18 * extract<7:0>(v13653))
  t1084 = (0x19 * extract<7:0>(v13653))
  t1085 = (0x1a * extract<7:0>(v13653))
  t1086 = (0x1b * extract<7:0>(v13653))
  t1087 = (0x1c * extract<7:0>(v13653))
  t1088 = (0x1d * extract<7:0>(v13653))
  t1089 = (0x1e * extract<7:0>(v13653))
  t1090 = (0x1f * extract<7:0>(v13653))
  t1091 = (0x20 * extract<7:0>(v13653))
  t1092 = (0x21 * extract<7:0>(v13653))
  t1093 = (0x22 * extract<7:0>(v13653))
  t1094 = (0x23 * extract<7:0>(v13653))
  t1095 = (0x24 * extract<7:0>(v13653))
  t1096 = (0x25 * extract<7:0>(v13653))
  t1097 = (0x26 * extract<7:0>(v13653))
  t1098 = (0x27 * extract<7:0>(v13653))
  t1099 = (0x28 * extract<7:0>(v13653))
  t1100 = (0x29 * extract<7:0>(v13653))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fe419: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417ebd94: mov rbp, rsp
    rbp = v2770;

    // 0x1417ebd9e: mov r13, r12
    r13 = v2673;

    // 0x1417ebdad: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1417ebdbc: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1417ebdf3: mov rcx, rdx
    rcx = v2807;

    // 0x1417ebdf6: sub rcx, rax
    rcx = t1;

    // 0x1417ebdf9: imul rcx, rsi
    rcx = v2870;

    // 0x1417ebdfd: lea r10, [rcx + rax]
    r10 = t2;

    // 0x1417ebe01: mov rdx, rax
    rdx = v2866;

    // 0x1417ebe2b: mov rsi, rdi
    rsi = v2794;

    // 0x1417ebe31: mov r9, rdx
    r9 = v2884;

    // 0x1417ebe34: sub rsi, rcx
    rsi = t3;

    // 0x1417ebe37: imul rsi, rax
    rsi = v2942;

    // 0x1417ebe3b: add r10, rsi
    r10 = t4;

    // 0x1417ebe4d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1417ebe6f: sub r9, rcx
    r9 = t5;

    // 0x1417ebe72: sub r9, rsi
    r9 = t6;

    // 0x1417ebe7f: add r11, r9
    r11 = t7;

    // 0x1417ebe82: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1417ebe94: mov rbx, rax
    rbx = v3045;

    // 0x1417ebe97: xor rbx, r9
    rbx = v3047;

    // 0x1417ebe9e: mov rcx, rbx
    rcx = v3058;

    // 0x1417ebea5: mov rsi, rbx
    rsi = v3058;

    // 0x1417ebeb9: mov r15, rax
    r15 = v3045;

    // 0x1417ebebc: xor r15, r14
    r15 = v3087;

    // 0x1417ebec3: mov rcx, r15
    rcx = v3098;

    // 0x1417ebeca: mov r12, r15
    r12 = v3098;

    // 0x1417ebefc: mov r14, rax
    r14 = v3045;

    // 0x1417ebeff: xor r14, rbx
    r14 = v3165;

    // 0x1417ebf06: mov rcx, r14
    rcx = v3176;

    // 0x1417ebf0d: mov r15, r14
    r15 = v3176;

    // 0x1417ebf2e: imul r11, rdx
    r11 = v3037;

    // 0x1417ebf44: mov r14, rax
    r14 = v3045;

    // 0x1417ebf4b: xor r14, r9
    r14 = v3252;

    // 0x1417ebf52: mov rcx, r14
    rcx = v3274;

    // 0x1417ebf59: mov r15, r14
    r15 = v3274;

    // 0x1417ebf60: shr r15, cl
    r15 = v3289;

    // 0x1417ebf88: mov rdx, r13
    rdx = v2792;

    // 0x1417ebf8b: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1417ebf93: mov r13, qword ptr [r13 + 8]
    r13 = v2048;

    // 0x1417ebf97: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1417ebfa2: mov r9, qword ptr [rdx + 0x88]
    r9 = v2058;

    // 0x1417ebfa9: mov rbx, qword ptr [rdx + 0xc0]
    rbx = v2390;

    // 0x1417ebfb7: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1417ebfc5: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1417ebfd7: mov r12, qword ptr [rdx + 0xf8]
    r12 = v2053;

    // 0x1417ebfff: imul r10, qword ptr [rbp - 0x18]
    r10 = v3458;

    // 0x1417ec041: imul r11, qword ptr [rbp - 0x10]
    r11 = v3497;

    // 0x1417ec071: sub rcx, r14
    rcx = v3601;

    // 0x1417ec074: mov rdi, r14
    rdi = v3437;

    // 0x1417ec08e: mov r11, rax
    r11 = v3045;

    // 0x1417ec091: xor r11, r10
    r11 = v3629;

    // 0x1417ec098: mov rcx, r11
    rcx = v3640;

    // 0x1417ec09f: mov rax, r11
    rax = v3640;

    // 0x1417ec0b6: mov r14, r9
    r14 = v3383;

    // 0x1417ec0b9: xor r14, rbx
    r14 = t8;

    // 0x1417ec0bc: imul r14, rbx
    r14 = t9;

    // 0x1417ec0c0: mov rcx, r14
    rcx = v3687;

    // 0x1417ec0c3: shr rcx, 0x3c
    rcx = t10;

    // 0x1417ec0c7: mov r11, r14
    r11 = v3687;

    // 0x1417ec0ca: shr r11, 0x20
    r11 = t11;

    // 0x1417ec0ce: shr r11, cl
    r11 = t12;

    // 0x1417ec0dc: xor r11, r14
    r11 = t13;

    // 0x1417ec0df: imul r11, rbx
    r11 = t14;

    // 0x1417ec0ed: mov rbx, r9
    rbx = v3383;

    // 0x1417ec0f0: xor rbx, rsi
    rbx = t15;

    // 0x1417ec0f3: imul rbx, rsi
    rbx = t16;

    // 0x1417ec0f7: mov rcx, rbx
    rcx = v3760;

    // 0x1417ec0fa: shr rcx, 0x3c
    rcx = t17;

    // 0x1417ec0fe: mov r10, rbx
    r10 = v3760;

    // 0x1417ec101: shr r10, 0x20
    r10 = t18;

    // 0x1417ec105: shr r10, cl
    r10 = t19;

    // 0x1417ec108: xor r10, rbx
    r10 = t20;

    // 0x1417ec10b: imul r10, rsi
    r10 = t21;

    // 0x1417ec10f: xor r11, r10
    r11 = t22;

    // 0x1417ec11c: mov rbx, r9
    rbx = v3383;

    // 0x1417ec11f: xor rbx, rsi
    rbx = t23;

    // 0x1417ec122: imul rbx, rsi
    rbx = t24;

    // 0x1417ec126: mov rcx, rbx
    rcx = v3818;

    // 0x1417ec129: shr rcx, 0x3c
    rcx = t25;

    // 0x1417ec12d: mov r14, rbx
    r14 = v3818;

    // 0x1417ec130: shr r14, 0x20
    r14 = t26;

    // 0x1417ec134: shr r14, cl
    r14 = t27;

    // 0x1417ec141: xor rcx, r11
    rcx = t28;

    // 0x1417ec144: xor r14, rbx
    r14 = t29;

    // 0x1417ec147: imul r14, rsi
    r14 = t30;

    // 0x1417ec14b: xor r14, r10
    r14 = t31;

    // 0x1417ec158: xor rsi, r14
    rsi = t32;

    // 0x1417ec15b: or rsi, rcx
    rsi = t33;

    // 0x1417ec168: mov rbx, r9
    rbx = v3383;

    // 0x1417ec16b: xor rbx, r11
    rbx = t34;

    // 0x1417ec16e: imul rbx, r11
    rbx = t35;

    // 0x1417ec172: mov rcx, rbx
    rcx = v3901;

    // 0x1417ec175: shr rcx, 0x3c
    rcx = t36;

    // 0x1417ec179: mov r14, rbx
    r14 = v3901;

    // 0x1417ec17c: shr r14, 0x20
    r14 = t37;

    // 0x1417ec180: shr r14, cl
    r14 = t38;

    // 0x1417ec183: xor r14, rbx
    r14 = t39;

    // 0x1417ec186: imul r14, r11
    r14 = t40;

    // 0x1417ec18a: xor r14, r10
    r14 = t41;

    // 0x1417ec197: xor rcx, r14
    rcx = t42;

    // 0x1417ec19a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3335;

    // 0x1417ec19e: mov r14, rdx
    r14 = v3957;

    // 0x1417ec1be: imul rbx, r13
    rbx = t43;

    // 0x1417ec1cc: mov r11, r14
    r11 = v3972;

    // 0x1417ec1da: add rbx, r11
    rbx = v3991;

    // 0x1417ec1e4: add r12, rbx
    r12 = t44;

    // 0x1417ec1ee: mov r11, qword ptr [rbp - 0x20]
    r11 = v2981;

    // 0x1417ec1f2: mov r13, qword ptr [rbp - 0x40]
    r13 = v3573;

    // 0x1417ec1f6: imul r13, r11
    r13 = v4054;

    // 0x1417ec1fa: imul r15, r11
    r15 = v3621;

    // 0x1417ec1fe: add r15, rdi
    r15 = v4060;

    // 0x1417ec215: mov r11, qword ptr [rbp - 0x18]
    r11 = v2853;

    // 0x1417ec22d: sub rbx, r12
    rbx = v4108;

    // 0x1417ec230: imul rbx, rax
    rbx = v4110;

    // 0x1417ec236: or rcx, rsi
    rcx = t45;

    // 0x1417ec239: sete al
    rax = t46;

    // 0x1417ec246: xor r9, rsi
    r9 = t47;

    // 0x1417ec249: imul r9, rsi
    r9 = t48;

    // 0x1417ec24d: mov rcx, r9
    rcx = v4147;

    // 0x1417ec250: shr rcx, 0x3c
    rcx = t49;

    // 0x1417ec254: mov rdx, r9
    rdx = v4147;

    // 0x1417ec257: shr rdx, 0x20
    rdx = t50;

    // 0x1417ec25b: shr rdx, cl
    rdx = t51;

    // 0x1417ec25e: mov rcx, rax
    rcx = v4136;

    // 0x1417ec261: and ecx, r11d
    rcx = t52;

    // 0x1417ec26b: xor rdx, r9
    rdx = t53;

    // 0x1417ec26e: imul rdx, rsi
    rdx = t54;

    // 0x1417ec272: xor rdx, r10
    rdx = t55;

    // 0x1417ec27c: add rbx, r12
    rbx = v4118;

    // 0x1417ec27f: mov rax, rdx
    rax = v4208;

    // 0x1417ec282: sub rax, rbx
    rax = t56;

    // 0x1417ec28f: add r12, rax
    r12 = t57;

    // 0x1417ec292: imul r12, rcx
    r12 = t58;

    // 0x1417ec296: add r12, rbx
    r12 = t59;

    // 0x1417ec2a3: mov r9, rdi
    r9 = v3617;

    // 0x1417ec2a6: xor r9, rsi
    r9 = v4266;

    // 0x1417ec2ad: mov rcx, r9
    rcx = v4277;

    // 0x1417ec2b4: mov rdx, r9
    rdx = v4277;

    // 0x1417ec2c8: mov rax, rdi
    rax = v3617;

    // 0x1417ec2cb: mov r11, rdi
    r11 = v3617;

    // 0x1417ec2ce: xor rax, r10
    rax = v4306;

    // 0x1417ec2d5: mov rcx, rax
    rcx = v4319;

    // 0x1417ec2dc: mov rbx, rax
    rbx = v4319;

    // 0x1417ec2f7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2917;

    // 0x1417ec308: sub r14, r12
    r14 = t60;

    // 0x1417ec315: imul r14, rax
    r14 = v4383;

    // 0x1417ec33c: mov r9, r11
    r9 = v4310;

    // 0x1417ec33f: xor r9, rax
    r9 = v4444;

    // 0x1417ec346: mov rcx, r9
    rcx = v4455;

    // 0x1417ec34d: mov r10, r9
    r10 = v4455;

    // 0x1417ec391: mov rsi, r11
    rsi = v4310;

    // 0x1417ec394: xor rsi, rax
    rsi = v4540;

    // 0x1417ec39b: mov rcx, rsi
    rcx = v4562;

    // 0x1417ec3a2: mov r9, rsi
    r9 = v4562;

    // 0x1417ec3ac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3544;

    // 0x1417ec3de: mov rdi, rsi
    rdi = v4666;

    // 0x1417ec3eb: mov rsi, r11
    rsi = v4310;

    // 0x1417ec3ee: xor rsi, rax
    rsi = v4670;

    // 0x1417ec3f5: mov rcx, rsi
    rcx = v4681;

    // 0x1417ec3fc: mov r15, rsi
    r15 = v4681;

    // 0x1417ec40b: mov rbx, rdi
    rbx = v4712;

    // 0x1417ec41c: mov rdx, r15
    rdx = v4743;

    // 0x1417ec41f: sub rdx, r12
    rdx = t61;

    // 0x1417ec422: sub rdx, r14
    rdx = t62;

    // 0x1417ec42f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3045;

    // 0x1417ec433: mov r9, rdi
    r9 = v4770;

    // 0x1417ec436: xor r9, rsi
    r9 = v4768;

    // 0x1417ec43d: mov rcx, r9
    rcx = v4781;

    // 0x1417ec444: mov rax, r9
    rax = v4781;

    // 0x1417ec458: add r13, rdx
    r13 = t63;

    // 0x1417ec46c: mov rsi, rdi
    rsi = v4770;

    // 0x1417ec46f: mov r11, rdi
    r11 = v4770;

    // 0x1417ec472: xor rsi, rdx
    rsi = v4831;

    // 0x1417ec479: mov rcx, rsi
    rcx = v4844;

    // 0x1417ec480: mov r9, rsi
    r9 = v4844;

    // 0x1417ec4ab: mov r9, rdi
    r9 = v4770;

    // 0x1417ec4ae: xor r9, rsi
    r9 = v4900;

    // 0x1417ec4b5: mov rcx, r9
    rcx = v4911;

    // 0x1417ec4bc: mov r10, r9
    r10 = v4911;

    // 0x1417ec4e9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2981;

    // 0x1417ec4f8: lea r8, [r14 + r13]
    r8 = v4404;

    // 0x1417ec4fc: add r8, r12
    r8 = t64;

    // 0x1417ec509: sub rdi, r8
    rdi = t65;

    // 0x1417ec50c: imul rdi, rsi
    rdi = v5020;

    // 0x1417ec520: mov r10, r11
    r10 = v4835;

    // 0x1417ec523: xor r10, rsi
    r10 = v5041;

    // 0x1417ec52a: mov rcx, r10
    rcx = v5052;

    // 0x1417ec531: mov r9, r10
    r9 = v5052;

    // 0x1417ec56b: mov rcx, r11
    rcx = v4835;

    // 0x1417ec57c: mov rdx, rcx
    rdx = v5131;

    // 0x1417ec57f: mov rsi, rcx
    rsi = v5131;

    // 0x1417ec582: xor rdx, r11
    rdx = v5137;

    // 0x1417ec589: mov rcx, rdx
    rcx = v5150;

    // 0x1417ec590: mov r13, rdx
    r13 = v5150;

    // 0x1417ec59e: add r10, rsi
    r10 = v5141;

    // 0x1417ec5b2: imul rcx, qword ptr [rbp - 0x58]
    rcx = t66;

    // 0x1417ec5b7: add rcx, rsi
    rcx = v5211;

    // 0x1417ec5c8: mov rax, r13
    rax = v5245;

    // 0x1417ec5cb: sub rax, r12
    rax = t67;

    // 0x1417ec5ce: sub rax, r14
    rax = t68;

    // 0x1417ec5d1: sub rax, qword ptr [rbp - 0x10]
    rax = v5262;

    // 0x1417ec5d5: sub rax, rdi
    rax = t69;

    // 0x1417ec5e2: add r12, rax
    r12 = t70;

    // 0x1417ec5e5: add r8, qword ptr [rbp - 0x60]
    r8 = t71;

    // 0x1417ec5e9: add r8, rdi
    r8 = t72;

    // 0x1417ec5f6: add rax, r8
    rax = t73;

    // 0x1417ec5fd: add rax, r12
    rax = v5314;

    // 0x1417ec611: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3368;

    // 0x1417ec618: imul rax, rdi
    rax = t74;

    // 0x1417ec61c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3972;

    // 0x1417ec62e: add rsi, rax
    rsi = v5356;

    // 0x1417ec63f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3335;

    // 0x1417ec647: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4208;

    // 0x1417ec64e: sub rcx, rax
    rcx = v5392;

    // 0x1417ec65b: add r8, rcx
    r8 = t75;

    // 0x1417ec65e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4179;

    // 0x1417ec665: imul r8, rcx
    r8 = t76;

    // 0x1417ec669: add r8, rax
    r8 = v5414;

    // 0x1417ec66c: sub r15, r8
    r15 = t77;

    // 0x1417ec679: add rax, r15
    rax = t78;

    // 0x1417ec67c: mov r11, rax
    r11 = v5436;

    // 0x1417ec67f: mov al, byte ptr [rbp - 1]
    rax = t79;

    // 0x1417ec682: not al
    rax = t80;

    // 0x1417ec684: or al, byte ptr [rbp - 0x48]
    rax = t80;

    // 0x1417ec687: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4391;

    // 0x1417ec68e: mov r14, qword ptr [rbp - 0x90]
    r14 = v4090;

    // 0x1417ec695: or r14, r10
    r14 = v5459;

    // 0x1417ec6a0: mov rax, rcx
    rax = v5412;

    // 0x1417ec6a3: or r15, rcx
    r15 = v5412;

    // 0x1417ec6b4: imul r12, r15
    r12 = t81;

    // 0x1417ec6c2: add r15, r12
    r15 = t82;

    // 0x1417ec6c5: imul r15, r10
    r15 = v5505;

    // 0x1417ec6cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4712;

    // 0x1417ec6d9: sub r12, r15
    r12 = t83;

    // 0x1417ec6e6: add r10, r12
    r10 = t84;

    // 0x1417ec6f1: or rcx, rax
    rcx = v5477;

    // 0x1417ec6f4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4014;

    // 0x1417ec6fb: add r10, qword ptr [rbp - 0x98]
    r10 = v5585;

    // 0x1417ec702: mov r15, rdi
    r15 = v5354;

    // 0x1417ec705: imul r15, rdx
    r15 = t85;

    // 0x1417ec709: mov rdx, rcx
    rdx = v5578;

    // 0x1417ec70c: or rdx, r14
    rdx = t86;

    // 0x1417ec70f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4033;

    // 0x1417ec716: imul rax, rdx
    rax = t87;

    // 0x1417ec71a: add rsi, rax
    rsi = t88;

    // 0x1417ec71d: sub r10, rax
    r10 = t89;

    // 0x1417ec720: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3999;

    // 0x1417ec727: sub rdi, rax
    rdi = t90;

    // 0x1417ec72a: add rdi, r15
    rdi = t91;

    // 0x1417ec72d: mov r11, qword ptr [rbp - 0x70]
    r11 = v4995;

    // 0x1417ec731: imul r10, r11
    r10 = v5624;

    // 0x1417ec735: add rsi, r10
    rsi = t92;

    // 0x1417ec738: sub rdi, r10
    rdi = t93;

    // 0x1417ec73f: add rdi, rsi
    rdi = v5656;

    // 0x1417ec742: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3353;

    // 0x1417ec749: mov rax, qword ptr [rbp - 0x10]
    rax = v5326;

    // 0x1417ec754: mov rax, r14
    rax = v5461;

    // 0x1417ec75a: or rax, r9
    rax = v5712;

    // 0x1417ec75d: mov r14, r9
    r14 = v5386;

    // 0x1417ec760: or rax, rcx
    rax = t94;

    // 0x1417ec763: mov r15, rax
    r15 = v5728;

    // 0x1417ec766: or r15, rbx
    r15 = v5735;

    // 0x1417ec773: imul rcx, r15
    rcx = t95;

    // 0x1417ec781: add r10, rcx
    r10 = t96;

    // 0x1417ec784: imul r10, qword ptr [rbp - 0xe0]
    r10 = t97;

    // 0x1417ec79e: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2794;

    // 0x1417ec7a9: imul rax, rdi
    rax = t98;

    // 0x1417ec7b7: imul rcx, rax
    rcx = t99;

    // 0x1417ec7bb: add rcx, r10
    rcx = t100;

    // 0x1417ec7cc: imul rax, r9
    rax = t101;

    // 0x1417ec7d0: add rax, r10
    rax = t102;

    // 0x1417ec7d7: add rax, rcx
    rax = v5795;

    // 0x1417ec7de: mov rax, qword ptr [rbp - 0x68]
    rax = v5183;

    // 0x1417ec7e9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4653;

    // 0x1417ec7f4: or rdx, r14
    rdx = v5603;

    // 0x1417ec7f7: mov r10, qword ptr [rbp - 0x58]
    r10 = v3411;

    // 0x1417ec7fb: imul rdx, r10
    rdx = t103;

    // 0x1417ec809: mov r14, rdx
    r14 = v5875;

    // 0x1417ec80c: imul rdx, rdi
    rdx = t104;

    // 0x1417ec810: mov rax, qword ptr [rbp - 0x18]
    rax = v5215;

    // 0x1417ec814: add rax, rdx
    rax = t105;

    // 0x1417ec817: imul rax, r11
    rax = v5889;

    // 0x1417ec81f: sub r12, qword ptr [rbp - 0x20]
    r12 = v5545;

    // 0x1417ec82d: add r9, r12
    r9 = t106;

    // 0x1417ec830: imul r9, r11
    r9 = v5922;

    // 0x1417ec83d: or rax, rbx
    rax = v5943;

    // 0x1417ec844: or rax, rcx
    rax = v5952;

    // 0x1417ec851: imul rcx, rax
    rcx = v5966;

    // 0x1417ec862: imul rax, qword ptr [rbp - 0xf0]
    rax = v3398;

    // 0x1417ec87b: imul rax, r15
    rax = t107;

    // 0x1417ec889: add rcx, rax
    rcx = t108;

    // 0x1417ec88c: imul rcx, qword ptr [rbp - 0x100]
    rcx = t109;

    // 0x1417ec89f: mov rcx, r10
    rcx = v5873;

    // 0x1417ec8a2: imul rax, r10
    rax = t110;

    // 0x1417ec8b0: imul r14, rdi
    r14 = t111;

    // 0x1417ec8b4: add r14, rax
    r14 = t112;

    // 0x1417ec8b7: imul rcx, rdi
    rcx = t113;

    // 0x1417ec8bb: add rcx, rdx
    rcx = t114;

    // 0x1417ec8be: mov rax, qword ptr [rbp - 0x18]
    rax = v5897;

    // 0x1417ec8c2: add r14, rax
    r14 = t115;

    // 0x1417ec8c5: sub rcx, rax
    rcx = t116;

    // 0x1417ec8cc: add rcx, r14
    rcx = v6064;

    // 0x1417ec8d6: sub r13, r8
    r13 = t117;

    // 0x1417ec8d9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5530;

    // 0x1417ec8dd: sub r13, rcx
    r13 = v6103;

    // 0x1417ec8ea: add rax, r13
    rax = t118;

    // 0x1417ec8ed: add r8, qword ptr [rbp - 0x60]
    r8 = t119;

    // 0x1417ec8f1: add r8, rcx
    r8 = v6131;

    // 0x1417ec8fe: add rcx, r8
    rcx = t120;

    // 0x1417ec905: add rcx, rax
    rcx = v6149;

    // 0x1417ec920: imul rcx, qword ptr [rbp - 0x38]
    rcx = t121;

    // 0x1417ec925: sub r12, r9
    r12 = t122;

    // 0x1417ec932: add rax, r12
    rax = t123;

    // 0x1417ec939: add rcx, qword ptr [rbp - 0xe8]
    rcx = t124;

    // 0x1417ec940: add rcx, qword ptr [rbp - 0x48]
    rcx = t125;

    // 0x1417ec944: add rcx, qword ptr [rbp - 0x20]
    rcx = v6224;

    // 0x1417ec948: add rcx, r9
    rcx = t126;

    // 0x1417ec94b: add rcx, rax
    rcx = v6240;

    // 0x1417ec958: add rax, rcx
    rax = t127;

    // 0x1417ec95b: add rax, qword ptr [rbp - 0x10]
    rax = t128;

    // 0x1417ec95f: mov r12, rsi
    r12 = v5684;

    // 0x1417ec969: pop rbp
    rbp = v2057;

    // 0x14044154c: mov rsp, r12
    rsp = v6274;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5676;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5760;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5825;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5844;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5982;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6013;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6084;

    // 0x14001da04: mov rsi, rcx
    rsi = v6302;

    // 0x14001da11: mov r8, rcx
    r8 = v6302;

    // 0x14001da14: imul r8, rax
    r8 = t129;

    // 0x14001da18: mov r14, r8
    r14 = v6478;

    // 0x14001da1b: shr r14, 0x20
    r14 = t130;

    // 0x14001da1f: mov rcx, r8
    rcx = v6478;

    // 0x14001da22: shr rcx, 0x3c
    rcx = t131;

    // 0x14001da26: shr r14, cl
    r14 = t132;

    // 0x14001da29: xor r14, r8
    r14 = t133;

    // 0x14001da2c: imul r14, rax
    r14 = t134;

    // 0x14001da30: xor r14, rsi
    r14 = t135;

    // 0x14001da3d: imul rax, r14
    rax = t136;

    // 0x14001da48: neg rax
    rax = t137;

    // 0x14001dc4c: pop rbx
    rbx = v6352;

    // 0x14001dc4d: pop rbp
    rbp = v6344;

    // 0x14001dc4e: pop rdi
    rdi = v6354;

    // 0x14001dc4f: pop rsi
    rsi = v6322;

    // 0x14001dc50: pop r12
    r12 = v6312;

    // 0x14001dc52: pop r14
    r14 = v6314;

    // 0x14001dc54: pop r15
    r15 = v6338;

    // 0x14038d0ae: pop rax
    rax = v6558;

    // 0x14038d0c9: pop rax
    rax = v6812;

    // 0x14038d18b: pop rbx
    rbx = v6568;

    // 0x14038d18c: pop rax
    rax = v6859;

    // 0x14171c45b: mov rax, qword ptr [r12]
    rax = v7208;

    // 0x14235fd67: mov rbp, rsp
    rbp = v7301;

    // 0x14235fd71: mov r15, qword ptr [r12 + 0xa8]
    r15 = v6846;

    // 0x14235fd79: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6937;

    // 0x14235fd81: mov r13, qword ptr [r12 + 0x198]
    r13 = v7262;

    // 0x14235fdb9: mov rdi, r8
    rdi = v7325;

    // 0x14235fdbc: xor rdi, rsi
    rdi = v7381;

    // 0x14235fdc3: mov rcx, rdi
    rcx = v7392;

    // 0x14235fdca: mov rdx, rdi
    rdx = v7392;

    // 0x14235fde8: mov rdi, r8
    rdi = v7325;

    // 0x14235fdeb: xor r8, rsi
    r8 = v7440;

    // 0x14235fdf2: mov rcx, r8
    rcx = v7451;

    // 0x14235fdf9: mov r9, r8
    r9 = v7451;

    // 0x14235fe1a: mov rbx, r9
    rbx = v7497;

    // 0x14235fe3d: mov rsi, rdi
    rsi = v7442;

    // 0x14235fe40: xor rsi, rdx
    rsi = v7539;

    // 0x14235fe47: mov rcx, rsi
    rcx = v7550;

    // 0x14235fe4e: mov r11, rsi
    r11 = v7550;

    // 0x14235fe5f: mov rax, rbx
    rax = v7508;

    // 0x14235fe84: or rcx, r9
    rcx = v7519;

    // 0x14235fe95: mov r11, rdi
    r11 = v7442;

    // 0x14235fe9c: xor r11, r9
    r11 = v7655;

    // 0x14235fea3: mov rcx, r11
    rcx = v7677;

    // 0x14235feaa: mov rbx, r11
    rbx = v7677;

    // 0x14235fedf: mov rbx, rax
    rbx = v7763;

    // 0x14235fee2: imul rbx, r10
    rbx = v7482;

    // 0x14235ff49: mov r11, rdx
    r11 = v7873;

    // 0x14235ff4c: xor r11, rsi
    r11 = v7875;

    // 0x14235ff53: mov rcx, r11
    rcx = v7886;

    // 0x14235ff5a: mov rax, r11
    rax = v7886;

    // 0x14235ff6e: mov r15, rdx
    r15 = v7873;

    // 0x14235ff71: xor r15, r14
    r15 = v7915;

    // 0x14235ff78: mov rcx, r15
    rcx = v7926;

    // 0x14235ff7f: mov rdi, r12
    rdi = v7204;

    // 0x14235ff82: mov r12, r15
    r12 = v7926;

    // 0x14235ffaa: mov r15, rcx
    r15 = v7988;

    // 0x14235ffc5: mov r11, rdx
    r11 = v7873;

    // 0x14235ffc8: xor r11, rsi
    r11 = v8008;

    // 0x14235ffcf: mov rcx, r11
    rcx = v8030;

    // 0x14235ffd6: mov r14, r11
    r14 = v8030;

    // 0x142360007: or rcx, r15
    rcx = v7995;

    // 0x142360018: xor rdx, r11
    rdx = v8124;

    // 0x14236001f: mov rcx, rdx
    rcx = v8133;

    // 0x142360026: mov r15, rdx
    r15 = v8133;

    // 0x142360058: imul r9, rax
    r9 = v7865;

    // 0x14236005c: mov r15, rax
    r15 = v8204;

    // 0x142360066: add r10, r9
    r10 = v8211;

    // 0x142360069: mov r14, r8
    r14 = v7834;

    // 0x14236006c: imul r10, r8
    r10 = v8236;

    // 0x142360082: mov rsi, rax
    rsi = v8267;

    // 0x142360093: mov rdx, qword ptr [rbp - 8]
    rdx = v7323;

    // 0x14236009a: mov rax, qword ptr [rbp - 0x10]
    rax = v7331;

    // 0x1423600be: add rax, rcx
    rax = v8346;

    // 0x1423600c5: mov rsi, rdi
    rsi = v7939;

    // 0x1423600cc: mov rax, qword ptr [rdi + 0x158]
    rax = v6574;

    // 0x1423600dd: mov r10, rax
    r10 = v8390;

    // 0x1423600e0: xor r10, r9
    r10 = t138;

    // 0x1423600e3: imul r10, r9
    r10 = t139;

    // 0x1423600e7: mov rcx, r10
    rcx = v8403;

    // 0x1423600ea: shr rcx, 0x3c
    rcx = t140;

    // 0x1423600ee: mov rdi, r10
    rdi = v8403;

    // 0x1423600f1: shr rdi, 0x20
    rdi = t141;

    // 0x1423600f5: shr rdi, cl
    rdi = t142;

    // 0x142360102: mov rbx, rax
    rbx = v8390;

    // 0x142360105: xor rbx, r11
    rbx = t143;

    // 0x142360108: imul rbx, r11
    rbx = t144;

    // 0x14236010c: mov rcx, rbx
    rcx = v8443;

    // 0x14236010f: shr rcx, 0x3c
    rcx = t145;

    // 0x142360113: mov rdx, rbx
    rdx = v8443;

    // 0x142360116: shr rdx, 0x20
    rdx = t146;

    // 0x14236011a: shr rdx, cl
    rdx = t147;

    // 0x14236011d: xor rdi, r10
    rdi = t148;

    // 0x142360120: imul rdi, r9
    rdi = t149;

    // 0x142360124: xor rdx, rbx
    rdx = t150;

    // 0x142360127: imul rdx, r11
    rdx = t151;

    // 0x14236012b: xor rdi, rdx
    rdi = t152;

    // 0x142360138: xor rcx, rdi
    rcx = t153;

    // 0x14236013b: mov r11, rcx
    r11 = v8503;

    // 0x142360153: mov r9, rax
    r9 = v8390;

    // 0x142360156: xor r9, rdi
    r9 = t154;

    // 0x142360159: imul r9, rdi
    r9 = t155;

    // 0x14236015d: mov rcx, r9
    rcx = v8545;

    // 0x142360160: shr rcx, 0x3c
    rcx = t156;

    // 0x142360164: mov r10, r9
    r10 = v8545;

    // 0x142360167: shr r10, 0x20
    r10 = t157;

    // 0x14236016b: shr r10, cl
    r10 = t158;

    // 0x14236016e: xor r10, r9
    r10 = t159;

    // 0x142360171: imul r10, rdi
    r10 = t160;

    // 0x142360175: xor r10, rdx
    r10 = t161;

    // 0x142360186: xor rcx, r10
    rcx = t162;

    // 0x142360192: or rcx, r11
    rcx = t163;

    // 0x142360195: sete dil
    rdi = t164;

    // 0x1423601a3: mov r10, rax
    r10 = v8390;

    // 0x1423601a6: xor r10, r9
    r10 = t165;

    // 0x1423601a9: imul r10, r9
    r10 = t166;

    // 0x1423601ad: mov rcx, r10
    rcx = v8650;

    // 0x1423601b0: shr rcx, 0x3c
    rcx = t167;

    // 0x1423601b4: mov r11, r10
    r11 = v8650;

    // 0x1423601b7: shr r11, 0x20
    r11 = t168;

    // 0x1423601bb: shr r11, cl
    r11 = t169;

    // 0x1423601be: xor r11, r10
    r11 = t170;

    // 0x1423601c1: imul r11, r9
    r11 = t171;

    // 0x1423601c5: xor r11, rdx
    r11 = t172;

    // 0x1423601d4: xor r9, r11
    r9 = t173;

    // 0x1423601de: sete cl
    rcx = t174;

    // 0x1423601e1: mov rdx, rcx
    rdx = v8724;

    // 0x1423601e4: mov rax, qword ptr [rsi + 0x88]
    rax = v6577;

    // 0x1423601f5: mov r11, rax
    r11 = v8728;

    // 0x1423601f8: xor r11, r10
    r11 = t175;

    // 0x1423601fb: imul r11, r10
    r11 = t176;

    // 0x1423601ff: mov rcx, r11
    rcx = v8741;

    // 0x142360202: shr rcx, 0x3c
    rcx = t177;

    // 0x142360206: mov r9, r11
    r9 = v8741;

    // 0x142360209: shr r9, 0x20
    r9 = t178;

    // 0x14236020d: shr r9, cl
    r9 = t179;

    // 0x142360210: and edx, edi
    rdx = t180;

    // 0x142360219: xor r9, r11
    r9 = t181;

    // 0x14236021c: imul r9, r10
    r9 = t182;

    // 0x14236022a: mov r10, rax
    r10 = v8728;

    // 0x14236022d: xor r10, rdi
    r10 = t183;

    // 0x142360230: imul r10, rdi
    r10 = t184;

    // 0x142360234: mov rcx, r10
    rcx = v8811;

    // 0x142360237: shr rcx, 0x3c
    rcx = t185;

    // 0x14236023b: mov rdx, r10
    rdx = v8811;

    // 0x14236023e: shr rdx, 0x20
    rdx = t186;

    // 0x142360242: shr rdx, cl
    rdx = t187;

    // 0x142360245: xor rdx, r10
    rdx = t188;

    // 0x142360248: imul rdx, rdi
    rdx = t189;

    // 0x14236024c: xor r9, rdx
    r9 = t190;

    // 0x142360259: xor rdi, r9
    rdi = t191;

    // 0x142360266: mov r11, rax
    r11 = v8728;

    // 0x142360270: xor r11, r10
    r11 = t192;

    // 0x142360273: imul r11, r10
    r11 = t193;

    // 0x142360277: mov rcx, r11
    rcx = v8889;

    // 0x14236027a: shr rcx, 0x3c
    rcx = t194;

    // 0x14236027e: mov r9, r11
    r9 = v8889;

    // 0x142360281: shr r9, 0x20
    r9 = t195;

    // 0x142360285: shr r9, cl
    r9 = t196;

    // 0x142360288: xor r9, r11
    r9 = t197;

    // 0x14236028b: imul r9, r10
    r9 = t198;

    // 0x142360296: xor r9, rdx
    r9 = t199;

    // 0x1423602a3: mov r11, rax
    r11 = v8728;

    // 0x1423602a6: xor r11, r10
    r11 = t200;

    // 0x1423602a9: imul r11, r10
    r11 = t201;

    // 0x1423602ad: mov rcx, r11
    rcx = v8958;

    // 0x1423602b0: shr rcx, 0x3c
    rcx = t202;

    // 0x1423602b4: mov rbx, r11
    rbx = v8958;

    // 0x1423602b7: shr rbx, 0x20
    rbx = t203;

    // 0x1423602bb: shr rbx, cl
    rbx = t204;

    // 0x1423602c8: xor rcx, r9
    rcx = t205;

    // 0x1423602cb: or rcx, rdi
    rcx = t206;

    // 0x1423602ce: xor rbx, r11
    rbx = t207;

    // 0x1423602d1: imul rbx, r10
    rbx = t208;

    // 0x1423602d5: xor rbx, rdx
    rbx = t209;

    // 0x1423602e2: xor rdi, rbx
    rdi = t210;

    // 0x1423602e8: mov r8, r14
    r8 = v8244;

    // 0x1423602f8: or rdi, rcx
    rdi = t211;

    // 0x1423602fb: sete r14b
    r14 = t212;

    // 0x142360309: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7442;

    // 0x14236030d: mov r9, rdx
    r9 = v9070;

    // 0x142360310: xor r9, rdi
    r9 = v9068;

    // 0x142360317: mov rcx, r9
    rcx = v9081;

    // 0x14236031e: mov rsi, r9
    rsi = v9081;

    // 0x142360332: mov r11, rdx
    r11 = v9070;

    // 0x142360335: xor r11, r10
    r11 = v9110;

    // 0x14236033c: mov rcx, r11
    rcx = v9121;

    // 0x142360343: mov rbx, r11
    rbx = v9121;

    // 0x142360375: mov r10, rdx
    r10 = v9070;

    // 0x142360378: xor r10, r9
    r10 = v9188;

    // 0x14236037f: mov rcx, r10
    rcx = v9199;

    // 0x142360386: mov r11, r10
    r11 = v9199;

    // 0x1423603ae: and r14d, r8d
    r14 = t213;

    // 0x1423603be: mov r15, r8
    r15 = v9032;

    // 0x1423603c5: mov rax, r9
    rax = v9287;

    // 0x1423603cf: mov r8, qword ptr [rbp - 0x18]
    r8 = v8267;

    // 0x1423603e7: xor rdx, r9
    rdx = v9340;

    // 0x1423603ee: mov rcx, rdx
    rcx = v9349;

    // 0x1423603f5: mov r11, rdx
    r11 = v9349;

    // 0x142360431: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7626;

    // 0x142360435: or rdx, qword ptr [rbp - 0x28]
    rdx = v7526;

    // 0x142360439: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7748;

    // 0x14236043d: or rcx, rdx
    rcx = v9439;

    // 0x14236044b: or r12, rdx
    r12 = v9034;

    // 0x142360455: or rax, r14
    rax = t214;

    // 0x14236045f: mov rdx, rcx
    rdx = v9448;

    // 0x142360462: or rdx, r12
    rdx = v9479;

    // 0x142360465: or rdx, r9
    rdx = v9517;

    // 0x142360468: or rdx, qword ptr [rbp - 0xb8]
    rdx = t215;

    // 0x14236046f: or rdx, rax
    rdx = t216;

    // 0x142360483: imul rcx, rdx
    rcx = t217;

    // 0x142360491: add rax, rcx
    rax = t218;

    // 0x142360498: mov rax, qword ptr [rbp - 0x40]
    rax = v7939;

    // 0x14236049c: mov rdx, qword ptr [rax + 0xc0]
    rdx = v6921;

    // 0x1423604a3: mov rcx, rdx
    rcx = v9585;

    // 0x1423604a6: mov r8, rdx
    r8 = v9585;

    // 0x1423604e0: mov rdx, r10
    rdx = v9637;

    // 0x1423604f3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7763;

    // 0x1423604f7: mov r11, rbx
    r11 = v9665;

    // 0x1423604fa: imul r11, rdx
    r11 = v9657;

    // 0x1423604fe: mov r12, qword ptr [rbp - 0x68]
    r12 = v8204;

    // 0x142360502: imul rcx, r12
    rcx = v9620;

    // 0x142360509: add rdx, rcx
    rdx = v9675;

    // 0x14236050c: imul rdx, r15
    rdx = v9687;

    // 0x14236054f: mov r9, qword ptr [rbp - 0x18]
    r9 = v8267;

    // 0x142360557: add rax, rsi
    rax = v9792;

    // 0x14236056b: mov rsi, r8
    rsi = v9589;

    // 0x14236056e: mov rax, r8
    rax = v9589;

    // 0x142360571: mov r14, qword ptr [rbp - 8]
    r14 = v7323;

    // 0x142360598: imul rdi, r12
    rdi = v9875;

    // 0x1423605b9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7351;

    // 0x1423605d0: imul r8, rbx
    r8 = v9926;

    // 0x1423605d7: mov rsi, r10
    rsi = v9728;

    // 0x1423605da: imul rsi, rbx
    rsi = v9946;

    // 0x1423605e1: mov r10, rsi
    r10 = v9948;

    // 0x1423605f4: mov r11, r8
    r11 = v9938;

    // 0x142360607: mov r8, r14
    r8 = v9838;

    // 0x142360620: mov r8, qword ptr [rbp - 0x70]
    r8 = v9032;

    // 0x142360624: imul rdx, r8
    rdx = v10035;

    // 0x142360635: add r15, rcx
    r15 = v10073;

    // 0x142360645: imul rax, r8
    rax = v10095;

    // 0x142360660: add r11, rcx
    r11 = v10125;

    // 0x14236069b: imul rdx, r12
    rdx = v10195;

    // 0x1423606bf: imul rcx, r8
    rcx = v10234;

    // 0x1423606cc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7442;

    // 0x1423606d0: mov rdi, rcx
    rdi = v10259;

    // 0x1423606dd: mov rax, qword ptr [rbp - 0x40]
    rax = v7939;

    // 0x1423606e1: mov rsi, qword ptr [rax + 0x30]
    rsi = v6478;

    // 0x1423606f6: imul rsi, rdx
    rsi = t219;

    // 0x142360701: mov rdx, qword ptr [rax + 0x100]
    rdx = v6586;

    // 0x142360708: add rdx, rsi
    rdx = t220;

    // 0x142360712: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9564;

    // 0x142360716: imul rdx, qword ptr [rax + 0x150]
    rdx = t221;

    // 0x142360729: mov r8, r11
    r8 = v10354;

    // 0x14236073b: add r8, rax
    r8 = v10367;

    // 0x142360745: mov rsi, r9
    rsi = v10390;

    // 0x14236074c: add rsi, r8
    rsi = v10382;

    // 0x1423607b2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7442;

    // 0x1423607c6: mov rdi, rdx
    rdi = v10420;

    // 0x14236081a: mov rax, qword ptr [rbp - 0xb0]
    rax = v7327;

    // 0x142360853: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7939;

    // 0x142360857: mov r13, qword ptr [rcx]
    r13 = v7241;

    // 0x142360861: mov rdx, qword ptr [rcx + 8]
    rdx = v6531;

    // 0x14236086c: mov r10, qword ptr [rcx + 0x48]
    r10 = v6580;

    // 0x142360870: mov rdx, qword ptr [rcx + 0x50]
    rdx = v6583;

    // 0x14236087b: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v6332;

    // 0x142360889: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v6336;

    // 0x142360897: mov rdx, qword ptr [rcx + 0x120]
    rdx = v6571;

    // 0x1423608a2: mov rdx, qword ptr [rcx + 0x170]
    rdx = v6358;

    // 0x1423608b7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8358;

    // 0x1423608d0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9806;

    // 0x142360915: mov rax, rcx
    rax = v11016;

    // 0x14236093a: mov r9, rax
    r9 = v11076;

    // 0x142360947: mov r15, qword ptr [rbp - 0x30]
    r15 = v7442;

    // 0x14236094b: mov rdi, r15
    rdi = v11088;

    // 0x14236094e: xor rdi, rax
    rdi = v11086;

    // 0x142360955: mov rcx, rdi
    rcx = v11099;

    // 0x14236095c: mov r8, rdi
    r8 = v11099;

    // 0x142360966: add r9, rdx
    r9 = v11084;

    // 0x142360989: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8390;

    // 0x14236098d: xor rdx, rax
    rdx = t222;

    // 0x142360990: imul rdx, rax
    rdx = t223;

    // 0x142360994: mov rcx, rdx
    rcx = v11187;

    // 0x142360997: shr rcx, 0x3c
    rcx = t224;

    // 0x14236099b: mov rdi, rdx
    rdi = v11187;

    // 0x14236099e: shr rdi, 0x20
    rdi = t225;

    // 0x1423609a2: shr rdi, cl
    rdi = t226;

    // 0x1423609a5: xor rdi, rdx
    rdi = t227;

    // 0x1423609a8: imul rdi, rax
    rdi = t228;

    // 0x1423609ac: xor rdi, qword ptr [rbp - 0x78]
    rdi = t229;

    // 0x1423609bd: imul rdx, qword ptr [rbp - 0x50]
    rdx = v11236;

    // 0x1423609c2: sub rdi, rdx
    rdi = t230;

    // 0x1423609cf: add rax, rdi
    rax = t231;

    // 0x1423609d2: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8771;

    // 0x1423609d9: imul rax, rbx
    rax = t232;

    // 0x1423609e7: mov r8, qword ptr [rbp - 0x140]
    r8 = v8728;

    // 0x1423609ee: xor r8, rdi
    r8 = t233;

    // 0x1423609f1: imul r8, rdi
    r8 = t234;

    // 0x1423609f5: mov rcx, r8
    rcx = v11283;

    // 0x1423609f8: shr rcx, 0x3c
    rcx = t235;

    // 0x1423609fc: mov r9, r8
    r9 = v11283;

    // 0x1423609ff: shr r9, 0x20
    r9 = t236;

    // 0x142360a03: shr r9, cl
    r9 = t237;

    // 0x142360a06: add rax, rdx
    rax = t238;

    // 0x142360a09: xor r9, r8
    r9 = t239;

    // 0x142360a0c: imul r9, rdi
    r9 = t240;

    // 0x142360a10: xor r9, qword ptr [rbp - 0x138]
    r9 = t241;

    // 0x142360a28: sub rdx, rax
    rdx = t242;

    // 0x142360a2b: imul rdx, qword ptr [rbp - 0xc8]
    rdx = v11351;

    // 0x142360a33: mov rcx, r9
    rcx = v11331;

    // 0x142360a36: sub rcx, rax
    rcx = t243;

    // 0x142360a39: sub rcx, rdx
    rcx = t244;

    // 0x142360a46: add rdi, rcx
    rdi = t245;

    // 0x142360a53: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7873;

    // 0x142360a5a: xor r11, r8
    r11 = v11391;

    // 0x142360a61: mov rcx, r11
    rcx = v11402;

    // 0x142360a68: mov r9, r11
    r9 = v11402;

    // 0x142360a80: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t246;

    // 0x142360a88: sub r9, rax
    r9 = t247;

    // 0x142360a8b: sub r9, rdx
    r9 = t248;

    // 0x142360a8e: sub r9, rdi
    r9 = t249;

    // 0x142360a9b: add r8, r9
    r8 = t250;

    // 0x142360a9e: imul r8, qword ptr [rbp - 0x48]
    r8 = v11479;

    // 0x142360aa3: lea r9, [rdx + rdi]
    r9 = t251;

    // 0x142360aa7: lea r11, [r9 + rax]
    r11 = t252;

    // 0x142360aab: add r11, r8
    r11 = t253;

    // 0x142360ab8: xor r15, r14
    r15 = v11503;

    // 0x142360abf: mov rcx, r15
    rcx = v11512;

    // 0x142360ac6: mov r12, r15
    r12 = v11512;

    // 0x142360ada: sub rcx, r11
    rcx = t254;

    // 0x142360aeb: sub r12, rax
    r12 = t255;

    // 0x142360aee: sub r12, rdx
    r12 = t256;

    // 0x142360af1: sub r12, rdi
    r12 = t257;

    // 0x142360af9: sub r12, r8
    r12 = t258;

    // 0x142360afc: sub r12, rcx
    r12 = v11597;

    // 0x142360b09: add rdx, r12
    rdx = t259;

    // 0x142360b0c: add rax, r13
    rax = t260;

    // 0x142360b0f: add rax, r9
    rax = t261;

    // 0x142360b12: add rax, r8
    rax = t262;

    // 0x142360b15: add rax, rcx
    rax = v11639;

    // 0x142360b22: add rcx, rax
    rcx = t263;

    // 0x142360b25: mov r13, qword ptr [rbp - 0xc0]
    r13 = v9419;

    // 0x142360b30: add rcx, rdx
    rcx = v11657;

    // 0x142360b41: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10864;

    // 0x142360b56: mov rax, rcx
    rax = v11692;

    // 0x142360b64: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7327;

    // 0x142360b74: mov r14, rsi
    r14 = v10965;

    // 0x142360b7a: add r14, rax
    r14 = v11702;

    // 0x142360b7d: mov r12, qword ptr [rbp - 0x38]
    r12 = v9448;

    // 0x142360b81: or r12, rbx
    r12 = v11266;

    // 0x142360b84: imul r14, r12
    r14 = t264;

    // 0x142360b88: mov rbx, r12
    rbx = v11755;

    // 0x142360b9f: mov r9, r8
    r9 = v11717;

    // 0x142360bb6: and r8, r10
    r8 = t265;

    // 0x142360bb9: sub rax, r14
    rax = t266;

    // 0x142360bbc: add r8, rax
    r8 = t267;

    // 0x142360bbf: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9034;

    // 0x142360bc6: imul r8, r12
    r8 = v11826;

    // 0x142360bca: sub rdx, r14
    rdx = t268;

    // 0x142360bcd: sub rdx, r8
    rdx = t269;

    // 0x142360bd4: mov r15, r9
    r15 = v11788;

    // 0x142360bd7: mov r9, rsi
    r9 = v10965;

    // 0x142360bdd: add r14, rdi
    r14 = t270;

    // 0x142360be0: add r9, rax
    r9 = v11818;

    // 0x142360be3: sub r9, r8
    r9 = t271;

    // 0x142360be6: add rax, r10
    rax = t272;

    // 0x142360be9: sub rax, r8
    rax = t273;

    // 0x142360bec: add r14, r8
    r14 = t274;

    // 0x142360bef: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9267;

    // 0x142360bf6: imul rdx, r8
    rdx = t275;

    // 0x142360bfa: sub r9, rdx
    r9 = t276;

    // 0x142360bfd: sub rax, rdx
    rax = t277;

    // 0x142360c00: add r14, rdx
    r14 = t278;

    // 0x142360c03: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9287;

    // 0x142360c07: imul r9, rdx
    r9 = v11923;

    // 0x142360c0b: sub rax, r9
    rax = t279;

    // 0x142360c0e: add r14, r9
    r14 = t280;

    // 0x142360c1b: imul rcx, qword ptr [rbp - 0x90]
    rcx = t281;

    // 0x142360c2d: add r9, rcx
    r9 = t282;

    // 0x142360c30: or r13, qword ptr [rbp - 0x28]
    r13 = v9466;

    // 0x142360c3d: imul r9, r10
    r9 = t283;

    // 0x142360c48: mov rdi, r10
    rdi = v10877;

    // 0x142360c4b: shr rdi, cl
    rdi = t284;

    // 0x142360c56: add r14, rax
    r14 = v11961;

    // 0x142360c59: add rdi, qword ptr [rbp - 0x108]
    rdi = t285;

    // 0x142360c60: mov rax, rbx
    rax = v11766;

    // 0x142360c63: mov r10, rbx
    r10 = v11766;

    // 0x142360c6a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10318;

    // 0x142360c71: imul rax, rcx
    rax = t286;

    // 0x142360c75: sub rdi, rax
    rdi = t287;

    // 0x142360c78: imul rdi, r12
    rdi = v12085;

    // 0x142360c7c: add rdi, rax
    rdi = t288;

    // 0x142360c89: mov r11, qword ptr [rbp - 0x118]
    r11 = v10286;

    // 0x142360c90: imul rax, r11
    rax = t289;

    // 0x142360ca1: imul r9, r11
    r9 = t290;

    // 0x142360ca5: add rax, rdi
    rax = t291;

    // 0x142360ca8: sub r9, rdi
    r9 = t292;

    // 0x142360cab: sub rcx, rdi
    rcx = t293;

    // 0x142360cae: mov rdi, rcx
    rdi = v12142;

    // 0x142360cb1: mov rcx, r9
    rcx = v12134;

    // 0x142360cb4: imul rcx, r8
    rcx = t294;

    // 0x142360cb8: mov r15, r8
    r15 = v11917;

    // 0x142360cbb: add rax, rcx
    rax = t295;

    // 0x142360cbe: sub rdi, rcx
    rdi = t296;

    // 0x142360cc1: sub r9, rcx
    r9 = t297;

    // 0x142360cc4: imul rdi, rdx
    rdi = v12168;

    // 0x142360cc8: add rax, rdi
    rax = t298;

    // 0x142360ccb: sub r9, rdi
    r9 = t299;

    // 0x142360cd2: add r9, rax
    r9 = v12188;

    // 0x142360cd9: mov rax, rsi
    rax = v10965;

    // 0x142360cdc: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v10879;

    // 0x142360ce3: or rax, rbx
    rax = v12229;

    // 0x142360ce6: lea r8, [rsi + rbx]
    r8 = v12229;

    // 0x142360cea: mov rdi, r8
    rdi = v12238;

    // 0x142360ced: sub rdi, rax
    rdi = t300;

    // 0x142360cfa: mov rdx, rbx
    rdx = v12229;

    // 0x142360cfd: and rdx, rcx
    rdx = t301;

    // 0x142360d00: mov r9, r8
    r9 = v12238;

    // 0x142360d03: and r9, rcx
    r9 = t302;

    // 0x142360d06: mov r11, rbx
    r11 = v12229;

    // 0x142360d09: shr r11, 0x23
    r11 = t303;

    // 0x142360d0d: mov r13, rsi
    r13 = v10965;

    // 0x142360d17: or eax, r11d
    rax = t304;

    // 0x142360d1d: adc r13d, r11d
    r13 = t305;

    // 0x142360d20: and rcx, rdi
    rcx = t306;

    // 0x142360d26: sbb r13d, eax
    r13 = t307;

    // 0x142360d29: shl r13, 0x23
    r13 = t308;

    // 0x142360d2d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10892;

    // 0x142360d34: sub rcx, rdx
    rcx = t309;

    // 0x142360d37: add rcx, r13
    rcx = t310;

    // 0x142360d3a: imul rcx, r10
    rcx = t311;

    // 0x142360d3e: add rdx, rcx
    rdx = t312;

    // 0x142360d41: mov rax, qword ptr [rbp - 8]
    rax = v10977;

    // 0x142360d45: sub rax, rdx
    rax = t313;

    // 0x142360d48: mov r10, rdx
    r10 = v12368;

    // 0x142360d4b: imul rax, r12
    rax = v12378;

    // 0x142360d4f: add rcx, rax
    rcx = t314;

    // 0x142360d52: neg rcx
    rcx = t315;

    // 0x142360d55: mov r9, rcx
    r9 = v12400;

    // 0x142360d58: imul r9, r15
    r9 = t316;

    // 0x142360d66: mov r11, rbx
    r11 = v12229;

    // 0x142360d69: and r11, rdx
    r11 = t317;

    // 0x142360d6c: and r8, rdx
    r8 = t318;

    // 0x142360d6f: shr rbx, 0x25
    rbx = t319;

    // 0x142360d7a: or r13d, ebx
    r13 = t320;

    // 0x142360d80: adc esi, ebx
    rsi = t321;

    // 0x142360d82: and rdi, rdx
    rdi = t322;

    // 0x142360d88: sbb esi, r13d
    rsi = t323;

    // 0x142360d95: mov r8, qword ptr [rbp - 0x88]
    r8 = v10137;

    // 0x142360d9c: mov r11, qword ptr [rbp - 0x58]
    r11 = v11128;

    // 0x142360da4: shl rsi, 0x25
    rsi = t324;

    // 0x142360da8: sub rdi, r10
    rdi = t325;

    // 0x142360dab: sub rdi, rax
    rdi = t326;

    // 0x142360dae: add rdi, rsi
    rdi = t327;

    // 0x142360db1: add rax, r10
    rax = t328;

    // 0x142360db4: sub rdi, r9
    rdi = t329;

    // 0x142360db7: sub rcx, r9
    rcx = t330;

    // 0x142360dba: add rax, r9
    rax = t331;

    // 0x142360dbd: imul rdi, qword ptr [rbp - 0x48]
    rdi = v12553;

    // 0x142360dc2: sub rcx, rdi
    rcx = t332;

    // 0x142360dc5: add rax, rdi
    rax = t333;

    // 0x142360dc8: mov r12, qword ptr [rbp - 0x78]
    r12 = v11985;

    // 0x142360dd0: add rax, rcx
    rax = v12589;

    // 0x142360de4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7327;

    // 0x142360df3: mov r15, qword ptr [rbp - 0x188]
    r15 = v7804;

    // 0x142360dfa: mov rcx, r15
    rcx = v12634;

    // 0x142360dfd: or rcx, rdx
    rcx = v12627;

    // 0x142360e00: mov r8, qword ptr [rbp - 0x148]
    r8 = v9497;

    // 0x142360e07: or rcx, r8
    rcx = v12645;

    // 0x142360e0a: mov r9, qword ptr [rbp - 0x30]
    r9 = v7442;

    // 0x142360e0e: lea rdx, [rdi + r9]
    rdx = v12613;

    // 0x142360e12: imul rcx, rdx
    rcx = t334;

    // 0x142360e16: sub rdi, rcx
    rdi = t335;

    // 0x142360e19: add rdi, qword ptr [rbp - 0x60]
    rdi = t336;

    // 0x142360e1d: add rcx, qword ptr [rbp - 0xa0]
    rcx = t337;

    // 0x142360e28: add rcx, rdi
    rcx = v12678;

    // 0x142360e2b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8706;

    // 0x142360e32: or rdx, qword ptr [rbp - 0x160]
    rdx = t338;

    // 0x142360e39: mov rsi, qword ptr [rbp - 0x120]
    rsi = v10905;

    // 0x142360e40: sub rsi, r9
    rsi = v12707;

    // 0x142360e45: or rdx, qword ptr [rbp - 0x168]
    rdx = t339;

    // 0x142360e4c: setne dil
    rdi = t340;

    // 0x142360e50: and edi, dword ptr [rbp - 0x50]
    rdi = t341;

    // 0x142360e53: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9479;

    // 0x142360e5a: or rdx, qword ptr [rbp - 0xc0]
    rdx = v12741;

    // 0x142360e61: or rdx, rdi
    rdx = t342;

    // 0x142360e64: or rdx, r8
    rdx = t343;

    // 0x142360e67: imul rdx, rsi
    rdx = t344;

    // 0x142360e6b: add rdx, r9
    rdx = v12764;

    // 0x142360e6e: mov r13, rdx
    r13 = v12768;

    // 0x142360e71: mov r8, qword ptr [rbp - 0x170]
    r8 = v8182;

    // 0x142360e78: or r8, qword ptr [rbp - 0x178]
    r8 = v7988;

    // 0x142360e7f: mov r10, qword ptr [rbp - 0x68]
    r10 = v10918;

    // 0x142360e83: mov rdx, r10
    rdx = v12787;

    // 0x142360e86: mov rsi, qword ptr [rbp - 0x128]
    rsi = v10948;

    // 0x142360e8d: sub rdx, rsi
    rdx = v12789;

    // 0x142360e90: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9267;

    // 0x142360e97: or edi, r11d
    rdi = t345;

    // 0x142360e9a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9034;

    // 0x142360ea1: or edi, r9d
    rdi = t346;

    // 0x142360ea4: or r8, qword ptr [rbp - 0x180]
    r8 = v8090;

    // 0x142360eab: mov r8, qword ptr [rbp - 0x40]
    r8 = v7939;

    // 0x142360eaf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11671;

    // 0x142360eba: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12208;

    // 0x142360ec2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v12009;

    // 0x142360ee2: mov rbx, r8
    rbx = v12828;

    // 0x142360ee5: setne al
    rax = t347;

    // 0x142360ef1: or rax, r12
    rax = v12597;

    // 0x142360ef8: add rax, rsi
    rax = v12791;

    // 0x142360f02: mov rax, qword ptr [rbp - 0x20]
    rax = v10339;

    // 0x142360f17: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10931;

    // 0x142360f1b: mov rdx, rsi
    rdx = v12978;

    // 0x142360f1e: imul rdx, rax
    rdx = t348;

    // 0x142360f22: mov r8, qword ptr [rbp - 8]
    r8 = v10977;

    // 0x142360f26: add r8, rdx
    r8 = v12982;

    // 0x142360f29: add rdx, r10
    rdx = t349;

    // 0x142360f2c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11766;

    // 0x142360f30: imul rcx, r8
    rcx = t350;

    // 0x142360f34: sub rdx, rcx
    rdx = t351;

    // 0x142360f37: imul rdx, r9
    rdx = v13010;

    // 0x142360f3b: mov rdi, r9
    rdi = v12811;

    // 0x142360f3e: add rdx, rcx
    rdx = t352;

    // 0x142360f4b: imul rcx, rsi
    rcx = t353;

    // 0x142360f52: imul rax, rsi
    rax = t354;

    // 0x142360f56: add rcx, rdx
    rcx = t355;

    // 0x142360f59: sub rax, rdx
    rax = t356;

    // 0x142360f5c: sub r8, rdx
    r8 = t357;

    // 0x142360f5f: mov rdx, rax
    rdx = v13057;

    // 0x142360f62: imul rdx, r11
    rdx = t358;

    // 0x142360f66: add rcx, rdx
    rcx = t359;

    // 0x142360f69: sub r8, rdx
    r8 = t360;

    // 0x142360f6c: sub rax, rdx
    rax = t361;

    // 0x142360f6f: mov r9, qword ptr [rbp - 0x48]
    r9 = v9287;

    // 0x142360f73: mov rdx, r8
    rdx = v13087;

    // 0x142360f76: imul rdx, r9
    rdx = v13105;

    // 0x142360f7a: add rcx, rdx
    rcx = t362;

    // 0x142360f7d: sub rax, rdx
    rax = t363;

    // 0x142360f84: add rax, rcx
    rax = v13111;

    // 0x142360f8e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11158;

    // 0x142360f92: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11331;

    // 0x142360f99: sub rdx, rcx
    rdx = t364;

    // 0x142360fa6: add rax, rdx
    rax = t365;

    // 0x142360fb0: mov rdx, rcx
    rdx = v13172;

    // 0x142360fc0: imul rax, r11
    rax = t366;

    // 0x142360fc4: add rcx, rax
    rcx = t367;

    // 0x142360fd8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7763;

    // 0x142360fdc: imul rax, rcx
    rax = v13215;

    // 0x142360fea: imul rdx, rcx
    rdx = v13223;

    // 0x142360ffb: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t368;

    // 0x142361003: sub rdx, rcx
    rdx = t369;

    // 0x142361010: add rsi, rdx
    rsi = t370;

    // 0x142361013: imul rsi, rdi
    rsi = v13253;

    // 0x142361017: sub rdx, rsi
    rdx = t371;

    // 0x142361024: add rdi, rdx
    rdi = t372;

    // 0x142361027: imul rdi, r11
    rdi = t373;

    // 0x14236102b: sub rdx, rdi
    rdx = t374;

    // 0x142361038: add r8, rdx
    r8 = t375;

    // 0x14236103b: imul r8, r9
    r8 = v13297;

    // 0x14236103f: sub rdx, r8
    rdx = t376;

    // 0x14236104c: add r9, rdx
    r9 = t377;

    // 0x142361054: sub rdx, r9
    rdx = v13309;

    // 0x142361061: add r10, rdx
    r10 = t378;

    // 0x142361073: add rax, rcx
    rax = t379;

    // 0x142361076: add rax, rsi
    rax = t380;

    // 0x142361079: add rax, rdi
    rax = t381;

    // 0x14236107c: add rax, r8
    rax = t382;

    // 0x14236107f: add rax, r9
    rax = v13385;

    // 0x142361082: add rax, r10
    rax = v13393;

    // 0x14236108f: add rcx, rax
    rcx = t383;

    // 0x142361092: add rcx, qword ptr [rbp - 0x10]
    rcx = t384;

    // 0x142361096: mov r12, rbx
    r12 = v12913;

    // 0x1423610a0: pop rbp
    rbp = v6571;

    // 0x1403a17a8: mov rsp, r12
    rsp = v13427;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12854;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12867;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6583;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6577;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12603;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12690;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12776;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6586;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6340;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12944;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6346;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12963;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6574;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13131;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13461;

    // 0x14014ff7b: mov rax, rcx
    rax = v13455;

    // 0x14014ff88: mov r10, rsi
    r10 = v13589;

    // 0x14014ff8b: imul r10, r8
    r10 = t385;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13597;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t386;

    // 0x14014ff96: mov rcx, r10
    rcx = v13597;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t387;

    // 0x14014ff9d: shr rbx, cl
    rbx = t388;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13511;

    // 0x14014ffa3: xor rbx, r10
    rbx = t389;

    // 0x14014ffa6: imul rbx, r8
    rbx = t390;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t391;

    // 0x14014ffad: shl rax, 0x30
    rax = t392;

    // 0x14014ffb1: or rax, r9
    rax = t393;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t394;

    // 0x14014ffc9: neg rcx
    rcx = t395;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t396;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t397;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t398;

    // 0x14014fff8: imul rdx, rbx
    rdx = t399;

    // 0x140150003: sub r9, rdx
    r9 = t400;

    // 0x140150006: mov rdx, rax
    rdx = v13653;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t415;
    *(uint8_t*)0x7fff001fee96 = t416;
    *(uint8_t*)0x7fff001fee95 = t417;
    *(uint8_t*)0x7fff001fee94 = t418;
    *(uint8_t*)0x7fff001fee93 = t419;
    *(uint8_t*)0x7fff001fee92 = t420;
    *(uint8_t*)0x7fff001fee91 = t421;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t422;
    *(uint8_t*)0x7fff001feece = t423;
    *(uint8_t*)0x7fff001feecd = t424;
    *(uint8_t*)0x7fff001feecc = t425;
    *(uint8_t*)0x7fff001feecb = t426;
    *(uint8_t*)0x7fff001feeca = t427;
    *(uint8_t*)0x7fff001feec9 = t428;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t443;
    *(uint8_t*)0x7fff001fef3e = t444;
    *(uint8_t*)0x7fff001fef3d = t445;
    *(uint8_t*)0x7fff001fef3c = t446;
    *(uint8_t*)0x7fff001fef3b = t447;
    *(uint8_t*)0x7fff001fef3a = t448;
    *(uint8_t*)0x7fff001fef39 = t449;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t450;
    *(uint8_t*)0x7fff001fef46 = t451;
    *(uint8_t*)0x7fff001fef45 = t452;
    *(uint8_t*)0x7fff001fef44 = t453;
    *(uint8_t*)0x7fff001fef43 = t454;
    *(uint8_t*)0x7fff001fef42 = t455;
    *(uint8_t*)0x7fff001fef41 = t456;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t457;
    *(uint8_t*)0x7fff001fef66 = t458;
    *(uint8_t*)0x7fff001fef65 = t459;
    *(uint8_t*)0x7fff001fef64 = t460;
    *(uint8_t*)0x7fff001fef63 = t461;
    *(uint8_t*)0x7fff001fef62 = t462;
    *(uint8_t*)0x7fff001fef61 = t463;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t464;
    *(uint8_t*)0x7fff001fef96 = t465;
    *(uint8_t*)0x7fff001fef95 = t466;
    *(uint8_t*)0x7fff001fef94 = t467;
    *(uint8_t*)0x7fff001fef93 = t468;
    *(uint8_t*)0x7fff001fef92 = t469;
    *(uint8_t*)0x7fff001fef91 = t470;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t471;
    *(uint8_t*)0x7fff001fef9e = t472;
    *(uint8_t*)0x7fff001fef9d = t473;
    *(uint8_t*)0x7fff001fef9c = t474;
    *(uint8_t*)0x7fff001fef9b = t475;
    *(uint8_t*)0x7fff001fef9a = t476;
    *(uint8_t*)0x7fff001fef99 = t477;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403a2c8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fe42a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fe43b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417ebd93: push rbp
    *(uint8_t*)0x7fff001fee37 = t457;
    *(uint8_t*)0x7fff001fee36 = t458;
    *(uint8_t*)0x7fff001fee35 = t459;
    *(uint8_t*)0x7fff001fee34 = t460;
    *(uint8_t*)0x7fff001fee33 = t461;
    *(uint8_t*)0x7fff001fee32 = t462;
    *(uint8_t*)0x7fff001fee31 = t463;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417ebda6: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x1417ebdb5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v2807;

    // 0x1417ebdce: cmp r8, rax
    *(bytes<0>*)<sym> = 0x60651a1493466155;

    // 0x1417ebde1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x60651a1493466156;

    // 0x1417ebde8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2853;

    // 0x1417ebe0e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x49e3923bb691df43;

    // 0x1417ebe21: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x49e3923bb691df44;

    // 0x1417ebe27: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2917;

    // 0x1417ebe4a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf3c7cdf48e3ca3c;

    // 0x1417ebe58: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x1417ebf47: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3045;

    // 0x1417ebf77: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x33297b1d5bd480f1;

    // 0x1417ebf84: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3335;

    // 0x1417ebf8f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3355;

    // 0x1417ebf9b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t492;
    *(uint8_t*)0x7fff001fed56 = t493;
    *(uint8_t*)0x7fff001fed55 = t494;
    *(uint8_t*)0x7fff001fed54 = t495;
    *(uint8_t*)0x7fff001fed53 = t496;
    *(uint8_t*)0x7fff001fed52 = t497;
    *(uint8_t*)0x7fff001fed51 = t498;
    *(uint64_t*)0x7fff001fed50 = v3370;

    // 0x1417ebfb0: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v3385;

    // 0x1417ebfbe: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t499;
    *(uint8_t*)0x7fff001fed46 = t500;
    *(uint8_t*)0x7fff001fed45 = t501;
    *(uint8_t*)0x7fff001fed44 = t502;
    *(uint8_t*)0x7fff001fed43 = t503;
    *(uint8_t*)0x7fff001fed42 = t504;
    *(uint8_t*)0x7fff001fed41 = t505;
    *(uint64_t*)0x7fff001fed40 = v3398;

    // 0x1417ebfcc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t506;
    *(uint8_t*)0x7fff001fedde = t507;
    *(uint8_t*)0x7fff001feddd = t508;
    *(uint8_t*)0x7fff001feddc = t509;
    *(uint8_t*)0x7fff001feddb = t510;
    *(uint8_t*)0x7fff001fedda = t511;
    *(uint8_t*)0x7fff001fedd9 = t512;
    *(uint64_t*)0x7fff001fedd8 = v3411;

    // 0x1417ebfd0: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3353;

    // 0x1417ec049: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3544;

    // 0x1417ec05d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3573;

    // 0x1417ec0d8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3720;

    // 0x1417ec1a1: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t513;
    *(uint8_t*)0x7fff001fed7e = t514;
    *(uint8_t*)0x7fff001fed7d = t515;
    *(uint8_t*)0x7fff001fed7c = t516;
    *(uint8_t*)0x7fff001fed7b = t517;
    *(uint8_t*)0x7fff001fed7a = t518;
    *(uint8_t*)0x7fff001fed79 = t519;
    *(uint64_t*)0x7fff001fed78 = v3368;

    // 0x1417ec1ac: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3972;

    // 0x1417ec1d3: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3999;

    // 0x1417ec1dd: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t520;
    *(uint8_t*)0x7fff001fed76 = t521;
    *(uint8_t*)0x7fff001fed75 = t522;
    *(uint8_t*)0x7fff001fed74 = t523;
    *(uint8_t*)0x7fff001fed73 = t524;
    *(uint8_t*)0x7fff001fed72 = t525;
    *(uint8_t*)0x7fff001fed71 = t526;
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x1417ec1e7: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t527;
    *(uint8_t*)0x7fff001fed6e = t528;
    *(uint8_t*)0x7fff001fed6d = t529;
    *(uint8_t*)0x7fff001fed6c = t530;
    *(uint8_t*)0x7fff001fed6b = t531;
    *(uint8_t*)0x7fff001fed6a = t532;
    *(uint8_t*)0x7fff001fed69 = t533;
    *(uint64_t*)0x7fff001fed68 = v4033;

    // 0x1417ec21c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4090;

    // 0x1417ec261: and ecx, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x1417ec264: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t535;
    *(uint8_t*)0x7fff001fed8e = t536;
    *(uint8_t*)0x7fff001fed8d = t537;
    *(uint8_t*)0x7fff001fed8c = t538;
    *(uint8_t*)0x7fff001fed8b = t539;
    *(uint8_t*)0x7fff001fed8a = t540;
    *(uint8_t*)0x7fff001fed89 = t541;
    *(uint64_t*)0x7fff001fed88 = v4179;

    // 0x1417ec275: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t542;
    *(uint8_t*)0x7fff001fedae = t543;
    *(uint8_t*)0x7fff001fedad = t544;
    *(uint8_t*)0x7fff001fedac = t545;
    *(uint8_t*)0x7fff001fedab = t546;
    *(uint8_t*)0x7fff001fedaa = t547;
    *(uint8_t*)0x7fff001feda9 = t548;
    *(uint64_t*)0x7fff001feda8 = v4208;

    // 0x1417ec30e: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4391;

    // 0x1417ec32e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4431;

    // 0x1417ec373: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4518;

    // 0x1417ec38a: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4310;

    // 0x1417ec3b0: mov qword ptr [r13 + rcx], r15
    *(uint64_t*)0x7fff001ff008 = v4064;

    // 0x1417ec3d0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2fac3d1621509a86;

    // 0x1417ec3d6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4653;

    // 0x1417ec40e: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4712;

    // 0x1417ec4e1: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4967;

    // 0x1417ec4f4: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4995;

    // 0x1417ec551: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8644b42bdcaeec02;

    // 0x1417ec5a1: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5183;

    // 0x1417ec5ba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t549;
    *(uint8_t*)0x7fff001fee1e = t550;
    *(uint8_t*)0x7fff001fee1d = t551;
    *(uint8_t*)0x7fff001fee1c = t552;
    *(uint8_t*)0x7fff001fee1b = t553;
    *(uint8_t*)0x7fff001fee1a = t554;
    *(uint8_t*)0x7fff001fee19 = t555;
    *(uint64_t*)0x7fff001fee18 = v5215;

    // 0x1417ec600: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v5326;

    // 0x1417ec6a6: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t563;
    *(uint8_t*)0x7fff001fedfe = t564;
    *(uint8_t*)0x7fff001fedfd = t565;
    *(uint8_t*)0x7fff001fedfc = t566;
    *(uint8_t*)0x7fff001fedfb = t539;
    *(uint8_t*)0x7fff001fedfa = t540;
    *(uint8_t*)0x7fff001fedf9 = t541;
    *(uint64_t*)0x7fff001fedf8 = v5479;

    // 0x1417ec6c9: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t567;
    *(uint8_t*)0x7fff001fedee = t568;
    *(uint8_t*)0x7fff001feded = t569;
    *(uint8_t*)0x7fff001fedec = t570;
    *(uint8_t*)0x7fff001fedeb = t571;
    *(uint8_t*)0x7fff001fedea = t572;
    *(uint8_t*)0x7fff001fede9 = t573;
    *(uint64_t*)0x7fff001fede8 = v5513;

    // 0x1417ec6d5: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5530;

    // 0x1417ec6ed: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5563;

    // 0x1417ec74d: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t574;
    *(uint8_t*)0x7fff001fee46 = t575;
    *(uint8_t*)0x7fff001fee45 = t576;
    *(uint8_t*)0x7fff001fee44 = t577;
    *(uint8_t*)0x7fff001fee43 = t578;
    *(uint8_t*)0x7fff001fee42 = t579;
    *(uint8_t*)0x7fff001fee41 = t580;
    *(uint64_t*)0x7fff001fee40 = v5686;

    // 0x1417ec750: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t581;
    *(uint8_t*)0x7fff001fee4e = t582;
    *(uint8_t*)0x7fff001fee4d = t583;
    *(uint8_t*)0x7fff001fee4c = t584;
    *(uint8_t*)0x7fff001fee4b = t585;
    *(uint8_t*)0x7fff001fee4a = t586;
    *(uint8_t*)0x7fff001fee49 = t587;
    *(uint64_t*)0x7fff001fee48 = v5676;

    // 0x1417ec78c: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t588;
    *(uint8_t*)0x7fff001fee76 = t589;
    *(uint8_t*)0x7fff001fee75 = t590;
    *(uint8_t*)0x7fff001fee74 = t591;
    *(uint8_t*)0x7fff001fee73 = t592;
    *(uint8_t*)0x7fff001fee72 = t593;
    *(uint8_t*)0x7fff001fee71 = t594;
    *(uint64_t*)0x7fff001fee70 = v5760;

    // 0x1417ec7da: mov qword ptr [rsi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t595;
    *(uint8_t*)0x7fff001fee8e = t596;
    *(uint8_t*)0x7fff001fee8d = t597;
    *(uint8_t*)0x7fff001fee8c = t598;
    *(uint8_t*)0x7fff001fee8b = t599;
    *(uint8_t*)0x7fff001fee8a = t600;
    *(uint8_t*)0x7fff001fee89 = t601;
    *(uint64_t*)0x7fff001fee88 = v5825;

    // 0x1417ec7e2: mov qword ptr [rsi + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5844;

    // 0x1417ec81b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t602;
    *(uint8_t*)0x7fff001fee1e = t603;
    *(uint8_t*)0x7fff001fee1d = t604;
    *(uint8_t*)0x7fff001fee1c = t605;
    *(uint8_t*)0x7fff001fee1b = t606;
    *(uint8_t*)0x7fff001fee1a = t607;
    *(uint8_t*)0x7fff001fee19 = t608;
    *(uint64_t*)0x7fff001fee18 = v5897;

    // 0x1417ec86a: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t609;
    *(uint8_t*)0x7fff001fef66 = t610;
    *(uint8_t*)0x7fff001fef65 = t611;
    *(uint8_t*)0x7fff001fef64 = t612;
    *(uint8_t*)0x7fff001fef63 = t613;
    *(uint8_t*)0x7fff001fef62 = t614;
    *(uint8_t*)0x7fff001fef61 = t615;
    *(uint64_t*)0x7fff001fef60 = v5982;

    // 0x1417ec894: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t616;
    *(uint8_t*)0x7fff001fef96 = t617;
    *(uint8_t*)0x7fff001fef95 = t618;
    *(uint8_t*)0x7fff001fef94 = t619;
    *(uint8_t*)0x7fff001fef93 = t620;
    *(uint8_t*)0x7fff001fef92 = t621;
    *(uint8_t*)0x7fff001fef91 = t622;
    *(uint64_t*)0x7fff001fef90 = v6013;

    // 0x1417ec8cf: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t623;
    *(uint8_t*)0x7fff001fefb6 = t624;
    *(uint8_t*)0x7fff001fefb5 = t625;
    *(uint8_t*)0x7fff001fefb4 = t626;
    *(uint8_t*)0x7fff001fefb3 = t627;
    *(uint8_t*)0x7fff001fefb2 = t628;
    *(uint8_t*)0x7fff001fefb1 = t629;
    *(uint64_t*)0x7fff001fefb0 = v6084;

    // 0x1417ec908: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t630;
    *(uint8_t*)0x7fff001fefde = t631;
    *(uint8_t*)0x7fff001fefdd = t632;
    *(uint8_t*)0x7fff001fefdc = t633;
    *(uint8_t*)0x7fff001fefdb = t634;
    *(uint8_t*)0x7fff001fefda = t635;
    *(uint8_t*)0x7fff001fefd9 = t636;
    *(uint64_t*)0x7fff001fefd8 = v6161;

    // 0x14001d9f6: push r15
    *(uint8_t*)0x7fff001feff7 = t637;
    *(uint8_t*)0x7fff001feff6 = t638;
    *(uint8_t*)0x7fff001feff5 = t639;
    *(uint8_t*)0x7fff001feff4 = t640;
    *(uint8_t*)0x7fff001feff3 = t641;
    *(uint8_t*)0x7fff001feff2 = t642;
    *(uint8_t*)0x7fff001feff1 = t643;
    *(uint64_t*)0x7fff001feff0 = v6338;

    // 0x14001d9f8: push r14
    *(uint8_t*)0x7fff001fefef = t644;
    *(uint8_t*)0x7fff001fefee = t645;
    *(uint8_t*)0x7fff001fefed = t646;
    *(uint8_t*)0x7fff001fefec = t647;
    *(uint8_t*)0x7fff001fefeb = t648;
    *(uint8_t*)0x7fff001fefea = t649;
    *(uint8_t*)0x7fff001fefe9 = t650;
    *(uint64_t*)0x7fff001fefe8 = v6314;

    // 0x14001d9fa: push r12
    *(uint8_t*)0x7fff001fefe7 = t651;
    *(uint8_t*)0x7fff001fefe6 = t652;
    *(uint8_t*)0x7fff001fefe5 = t653;
    *(uint8_t*)0x7fff001fefe4 = t654;
    *(uint8_t*)0x7fff001fefe3 = t655;
    *(uint8_t*)0x7fff001fefe2 = t656;
    *(uint8_t*)0x7fff001fefe1 = t657;
    *(uint64_t*)0x7fff001fefe0 = v6312;

    // 0x14001d9fc: push rsi
    *(uint8_t*)0x7fff001fefdf = t658;
    *(uint8_t*)0x7fff001fefde = t659;
    *(uint8_t*)0x7fff001fefdd = t660;
    *(uint8_t*)0x7fff001fefdc = t661;
    *(uint8_t*)0x7fff001fefdb = t662;
    *(uint8_t*)0x7fff001fefda = t663;
    *(uint8_t*)0x7fff001fefd9 = t664;
    *(uint64_t*)0x7fff001fefd8 = v6322;

    // 0x14001d9fd: push rdi
    *(uint8_t*)0x7fff001fefd7 = t665;
    *(uint8_t*)0x7fff001fefd6 = t666;
    *(uint8_t*)0x7fff001fefd5 = t667;
    *(uint8_t*)0x7fff001fefd4 = t668;
    *(uint8_t*)0x7fff001fefd3 = t669;
    *(uint8_t*)0x7fff001fefd2 = t670;
    *(uint8_t*)0x7fff001fefd1 = t671;
    *(uint64_t*)0x7fff001fefd0 = v6354;

    // 0x14001d9fe: push rbp
    *(uint8_t*)0x7fff001fefcf = t672;
    *(uint8_t*)0x7fff001fefce = t673;
    *(uint8_t*)0x7fff001fefcd = t674;
    *(uint8_t*)0x7fff001fefcc = t675;
    *(uint8_t*)0x7fff001fefcb = t676;
    *(uint8_t*)0x7fff001fefca = t677;
    *(uint8_t*)0x7fff001fefc9 = t678;
    *(uint64_t*)0x7fff001fefc8 = v6344;

    // 0x14001d9ff: push rbx
    *(uint8_t*)0x7fff001fefc7 = t679;
    *(uint8_t*)0x7fff001fefc6 = t680;
    *(uint8_t*)0x7fff001fefc5 = t681;
    *(uint8_t*)0x7fff001fefc4 = t682;
    *(uint8_t*)0x7fff001fefc3 = t683;
    *(uint8_t*)0x7fff001fefc2 = t684;
    *(uint8_t*)0x7fff001fefc1 = t685;
    *(uint64_t*)0x7fff001fefc0 = v6352;

    // 0x14001da50: test rdx, rdx
    *(bytes<0>*)<sym> = v6358;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v6531;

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
    *(uint8_t*)0x7fff001fee77 = t686;
    *(uint8_t*)0x7fff001fee76 = t687;
    *(uint8_t*)0x7fff001fee75 = t688;
    *(uint8_t*)0x7fff001fee74 = t689;
    *(uint8_t*)0x7fff001fee73 = t690;
    *(uint8_t*)0x7fff001fee72 = t691;
    *(uint8_t*)0x7fff001fee71 = t692;
    *(uint64_t*)0x7fff001fee70 = v6478;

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
    *(uint8_t*)0x7fff001fee8f = t693;
    *(uint8_t*)0x7fff001fee8e = t694;
    *(uint8_t*)0x7fff001fee8d = t695;
    *(uint8_t*)0x7fff001fee8c = t696;
    *(uint8_t*)0x7fff001fee8b = t697;
    *(uint8_t*)0x7fff001fee8a = t698;
    *(uint8_t*)0x7fff001fee89 = t699;
    *(uint64_t*)0x7fff001fee88 = v6580;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t700;
    *(uint8_t*)0x7fff001fee96 = t701;
    *(uint8_t*)0x7fff001fee95 = t702;
    *(uint8_t*)0x7fff001fee94 = t703;
    *(uint8_t*)0x7fff001fee93 = t704;
    *(uint8_t*)0x7fff001fee92 = t705;
    *(uint8_t*)0x7fff001fee91 = t706;
    *(uint64_t*)0x7fff001fee90 = v6583;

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
    *(uint8_t*)0x7fff001feecf = t707;
    *(uint8_t*)0x7fff001feece = t708;
    *(uint8_t*)0x7fff001feecd = t709;
    *(uint8_t*)0x7fff001feecc = t710;
    *(uint8_t*)0x7fff001feecb = t711;
    *(uint8_t*)0x7fff001feeca = t712;
    *(uint8_t*)0x7fff001feec9 = t713;
    *(uint64_t*)0x7fff001feec8 = v6577;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6558;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v6798;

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
    *(uint64_t*)0x7fff001fee30 = v6812;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6846;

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
    *(uint64_t*)0x7fff001fee28 = v6859;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t714;
    *(uint8_t*)0x7fff001fee26 = t715;
    *(uint8_t*)0x7fff001fee25 = t716;
    *(uint8_t*)0x7fff001fee24 = t717;
    *(uint8_t*)0x7fff001fee23 = t718;
    *(uint8_t*)0x7fff001fee22 = t719;
    *(uint8_t*)0x7fff001fee21 = t720;
    *(uint64_t*)0x7fff001fee20 = v6568;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v6921;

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
    *(uint8_t*)0x7fff001fef2f = t721;
    *(uint8_t*)0x7fff001fef2e = t722;
    *(uint8_t*)0x7fff001fef2d = t723;
    *(uint8_t*)0x7fff001fef2c = t724;
    *(uint8_t*)0x7fff001fef2b = t725;
    *(uint8_t*)0x7fff001fef2a = t726;
    *(uint8_t*)0x7fff001fef29 = t727;
    *(uint64_t*)0x7fff001fef28 = v6332;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v6937;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t728;
    *(uint8_t*)0x7fff001fef3e = t729;
    *(uint8_t*)0x7fff001fef3d = t730;
    *(uint8_t*)0x7fff001fef3c = t731;
    *(uint8_t*)0x7fff001fef3b = t732;
    *(uint8_t*)0x7fff001fef3a = t733;
    *(uint8_t*)0x7fff001fef39 = t734;
    *(uint64_t*)0x7fff001fef38 = v6336;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t735;
    *(uint8_t*)0x7fff001fef46 = t736;
    *(uint8_t*)0x7fff001fef45 = t737;
    *(uint8_t*)0x7fff001fef44 = t738;
    *(uint8_t*)0x7fff001fef43 = t739;
    *(uint8_t*)0x7fff001fef42 = t740;
    *(uint8_t*)0x7fff001fef41 = t741;
    *(uint64_t*)0x7fff001fef40 = v6586;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6340;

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
    *(uint8_t*)0x7fff001fef67 = t742;
    *(uint8_t*)0x7fff001fef66 = t743;
    *(uint8_t*)0x7fff001fef65 = t744;
    *(uint8_t*)0x7fff001fef64 = t745;
    *(uint8_t*)0x7fff001fef63 = t746;
    *(uint8_t*)0x7fff001fef62 = t747;
    *(uint8_t*)0x7fff001fef61 = t748;
    *(uint64_t*)0x7fff001fef60 = v6571;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6346;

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
    *(uint8_t*)0x7fff001fef97 = t749;
    *(uint8_t*)0x7fff001fef96 = t750;
    *(uint8_t*)0x7fff001fef95 = t751;
    *(uint8_t*)0x7fff001fef94 = t752;
    *(uint8_t*)0x7fff001fef93 = t753;
    *(uint8_t*)0x7fff001fef92 = t754;
    *(uint8_t*)0x7fff001fef91 = t755;
    *(uint64_t*)0x7fff001fef90 = v6934;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t756;
    *(uint8_t*)0x7fff001fef9e = t757;
    *(uint8_t*)0x7fff001fef9d = t758;
    *(uint8_t*)0x7fff001fef9c = t759;
    *(uint8_t*)0x7fff001fef9b = t760;
    *(uint8_t*)0x7fff001fef9a = t761;
    *(uint8_t*)0x7fff001fef99 = t762;
    *(uint64_t*)0x7fff001fef98 = v6574;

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
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v6358;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140441577: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7208;

    // 0x14171c46c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7241;

    // 0x14171c47d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7262;

    // 0x14235fd66: push rbp
    *(uint8_t*)0x7fff001fee37 = t742;
    *(uint8_t*)0x7fff001fee36 = t743;
    *(uint8_t*)0x7fff001fee35 = t744;
    *(uint8_t*)0x7fff001fee34 = t745;
    *(uint8_t*)0x7fff001fee33 = t746;
    *(uint8_t*)0x7fff001fee32 = t747;
    *(uint8_t*)0x7fff001fee31 = t748;
    *(uint64_t*)0x7fff001fee30 = v6571;

    // 0x14235fd96: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7331;

    // 0x14235fda4: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v7323;

    // 0x14235fda8: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v7351;

    // 0x14235fe2f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7526;

    // 0x14235fe62: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v7508;

    // 0x14235fe7e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7626;

    // 0x14235fe98: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7442;

    // 0x14235fecc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14235fed2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7748;

    // 0x14235fedb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7763;

    // 0x14235fef2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd50711d5085d1a9;

    // 0x14235fef9: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7804;

    // 0x14235ff0d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd50711d5085d1aa;

    // 0x14235ffad: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7988;

    // 0x14235ffbe: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7873;

    // 0x14235ffe7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7964;

    // 0x14235fffe: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8090;

    // 0x142360047: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8182;

    // 0x14236005f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8204;

    // 0x14236007c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd2ca760f86aab09c;

    // 0x142360085: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8267;

    // 0x1423600c1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8358;

    // 0x1423600c8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v7939;

    // 0x14236013e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t770;
    *(uint8_t*)0x7fff001fecd6 = t771;
    *(uint8_t*)0x7fff001fecd5 = t772;
    *(uint8_t*)0x7fff001fecd4 = t773;
    *(uint8_t*)0x7fff001fecd3 = t774;
    *(uint8_t*)0x7fff001fecd2 = t775;
    *(uint8_t*)0x7fff001fecd1 = t776;
    *(uint64_t*)0x7fff001fecd0 = v8503;

    // 0x14236014f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t777;
    *(uint8_t*)0x7fff001fedb6 = t778;
    *(uint8_t*)0x7fff001fedb5 = t779;
    *(uint8_t*)0x7fff001fedb4 = t780;
    *(uint8_t*)0x7fff001fedb3 = t781;
    *(uint8_t*)0x7fff001fedb2 = t782;
    *(uint8_t*)0x7fff001fedb1 = t783;
    *(uint64_t*)0x7fff001fedb0 = v8390;

    // 0x142360178: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t784;
    *(uint8_t*)0x7fff001fedbe = t785;
    *(uint8_t*)0x7fff001fedbd = t786;
    *(uint8_t*)0x7fff001fedbc = t787;
    *(uint8_t*)0x7fff001fedbb = t788;
    *(uint8_t*)0x7fff001fedba = t789;
    *(uint8_t*)0x7fff001fedb9 = t790;
    *(uint64_t*)0x7fff001fedb8 = v8490;

    // 0x142360189: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t791;
    *(uint8_t*)0x7fff001fecce = t792;
    *(uint8_t*)0x7fff001feccd = t793;
    *(uint8_t*)0x7fff001feccc = t794;
    *(uint8_t*)0x7fff001feccb = t795;
    *(uint8_t*)0x7fff001fecca = t796;
    *(uint8_t*)0x7fff001fecc9 = t797;
    *(uint64_t*)0x7fff001fecc8 = v8605;

    // 0x1423601d7: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t798;
    *(uint8_t*)0x7fff001fecde = t799;
    *(uint8_t*)0x7fff001fecdd = t800;
    *(uint8_t*)0x7fff001fecdc = t801;
    *(uint8_t*)0x7fff001fecdb = t802;
    *(uint8_t*)0x7fff001fecda = t803;
    *(uint8_t*)0x7fff001fecd9 = t804;
    *(uint64_t*)0x7fff001fecd8 = v8706;

    // 0x142360210: and edx, edi
    *(bytes<0>*)<sym> = t805;

    // 0x142360212: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t806;
    *(uint8_t*)0x7fff001fed7e = t807;
    *(uint8_t*)0x7fff001fed7d = t808;
    *(uint8_t*)0x7fff001fed7c = t809;
    *(uint8_t*)0x7fff001fed7b = t810;
    *(uint8_t*)0x7fff001fed7a = t811;
    *(uint8_t*)0x7fff001fed79 = t812;
    *(uint64_t*)0x7fff001fed78 = v8771;

    // 0x142360269: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t813;
    *(uint8_t*)0x7fff001fecf6 = t814;
    *(uint8_t*)0x7fff001fecf5 = t815;
    *(uint8_t*)0x7fff001fecf4 = t816;
    *(uint8_t*)0x7fff001fecf3 = t817;
    *(uint8_t*)0x7fff001fecf2 = t818;
    *(uint8_t*)0x7fff001fecf1 = t819;
    *(uint64_t*)0x7fff001fecf0 = v8728;

    // 0x14236028f: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t820;
    *(uint8_t*)0x7fff001fecfe = t821;
    *(uint8_t*)0x7fff001fecfd = t822;
    *(uint8_t*)0x7fff001fecfc = t823;
    *(uint8_t*)0x7fff001fecfb = t824;
    *(uint8_t*)0x7fff001fecfa = t825;
    *(uint8_t*)0x7fff001fecf9 = t826;
    *(uint64_t*)0x7fff001fecf8 = v8847;

    // 0x1423602ee: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9034;

    // 0x14236039a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x40;
    *(uint8_t*)0x7fff001fed06 = 0x8f;
    *(uint8_t*)0x7fff001fed05 = 0xa1;
    *(uint8_t*)0x7fff001fed04 = 0x26;
    *(uint8_t*)0x7fff001fed03 = 0xfd;
    *(uint8_t*)0x7fff001fed02 = 0x96;
    *(uint8_t*)0x7fff001fed01 = 0x7d;
    *(uint64_t*)0x7fff001fed00 = v9157;

    // 0x1423603ae: and r14d, r8d
    *(bytes<0>*)<sym> = t827;

    // 0x1423603b1: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t828;
    *(uint8_t*)0x7fff001fed66 = t829;
    *(uint8_t*)0x7fff001fed65 = t830;
    *(uint8_t*)0x7fff001fed64 = t831;
    *(uint8_t*)0x7fff001fed63 = t832;
    *(uint8_t*)0x7fff001fed62 = t833;
    *(uint8_t*)0x7fff001fed61 = t834;
    *(uint64_t*)0x7fff001fed60 = v9267;

    // 0x1423603c1: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9032;

    // 0x1423603c8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9287;

    // 0x142360416: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc11189bd17d9ba1b;

    // 0x14236042a: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9419;

    // 0x142360440: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9448;

    // 0x142360447: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9466;

    // 0x14236044e: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9479;

    // 0x142360458: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t835;
    *(uint8_t*)0x7fff001fecee = t836;
    *(uint8_t*)0x7fff001feced = t837;
    *(uint8_t*)0x7fff001fecec = t838;
    *(uint8_t*)0x7fff001feceb = t839;
    *(uint8_t*)0x7fff001fecea = t840;
    *(uint8_t*)0x7fff001fece9 = t841;
    *(uint64_t*)0x7fff001fece8 = v9497;

    // 0x142360472: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t842;
    *(uint8_t*)0x7fff001feda6 = t843;
    *(uint8_t*)0x7fff001feda5 = t844;
    *(uint8_t*)0x7fff001feda4 = t845;
    *(uint8_t*)0x7fff001feda3 = t846;
    *(uint8_t*)0x7fff001feda2 = t847;
    *(uint8_t*)0x7fff001feda1 = t848;
    *(uint64_t*)0x7fff001feda0 = v9538;

    // 0x142360494: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t849;
    *(uint8_t*)0x7fff001fee16 = t850;
    *(uint8_t*)0x7fff001fee15 = t851;
    *(uint8_t*)0x7fff001fee14 = t852;
    *(uint8_t*)0x7fff001fee13 = t853;
    *(uint8_t*)0x7fff001fee12 = t854;
    *(uint8_t*)0x7fff001fee11 = t855;
    *(uint64_t*)0x7fff001fee10 = v9564;

    // 0x14236055a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9806;

    // 0x142360610: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v9836;

    // 0x142360663: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x37;
    *(uint8_t*)0x7fff001fedae = 0x89;
    *(uint8_t*)0x7fff001fedad = 0xa3;
    *(uint8_t*)0x7fff001fedac = 0xb1;
    *(uint8_t*)0x7fff001fedab = 0x2d;
    *(uint8_t*)0x7fff001fedaa = 0x5d;
    *(uint8_t*)0x7fff001feda9 = 0x61;
    *(uint64_t*)0x7fff001feda8 = v10137;

    // 0x142360684: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x9c;
    *(uint8_t*)0x7fff001fed86 = 0x29;
    *(uint8_t*)0x7fff001fed85 = 0xf;
    *(uint8_t*)0x7fff001fed84 = 0xf6;
    *(uint8_t*)0x7fff001fed83 = 0xcf;
    *(uint8_t*)0x7fff001fed82 = 0x3c;
    *(uint8_t*)0x7fff001fed81 = 0xd6;
    *(uint64_t*)0x7fff001fed80 = v7327;

    // 0x1423606c3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10242;

    // 0x1423606e5: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t856;
    *(uint8_t*)0x7fff001fed1e = t857;
    *(uint8_t*)0x7fff001fed1d = t858;
    *(uint8_t*)0x7fff001fed1c = t859;
    *(uint8_t*)0x7fff001fed1b = t860;
    *(uint8_t*)0x7fff001fed1a = t861;
    *(uint8_t*)0x7fff001fed19 = t862;
    *(uint64_t*)0x7fff001fed18 = v10286;

    // 0x1423606fa: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t863;
    *(uint8_t*)0x7fff001fed2e = t864;
    *(uint8_t*)0x7fff001fed2d = t865;
    *(uint8_t*)0x7fff001fed2c = t866;
    *(uint8_t*)0x7fff001fed2b = t867;
    *(uint8_t*)0x7fff001fed2a = t868;
    *(uint8_t*)0x7fff001fed29 = t869;
    *(uint64_t*)0x7fff001fed28 = v10301;

    // 0x14236070b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t870;
    *(uint8_t*)0x7fff001fed26 = t871;
    *(uint8_t*)0x7fff001fed25 = t872;
    *(uint8_t*)0x7fff001fed24 = t873;
    *(uint8_t*)0x7fff001fed23 = t874;
    *(uint8_t*)0x7fff001fed22 = t875;
    *(uint8_t*)0x7fff001fed21 = t876;
    *(uint64_t*)0x7fff001fed20 = v10318;

    // 0x14236071e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t877;
    *(uint8_t*)0x7fff001fee16 = t878;
    *(uint8_t*)0x7fff001fee15 = t879;
    *(uint8_t*)0x7fff001fee14 = t880;
    *(uint8_t*)0x7fff001fee13 = t881;
    *(uint8_t*)0x7fff001fee12 = t882;
    *(uint8_t*)0x7fff001fee11 = t883;
    *(uint64_t*)0x7fff001fee10 = v10339;

    // 0x142360737: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10367;

    // 0x142360792: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423607cf: cmp qword ptr [rbp - 8], r8
    *(bytes<0>*)<sym> = v10367;

    // 0x1423607d6: cmp rdx, r8
    *(bytes<0>*)<sym> = v10420;

    // 0x1423607f9: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x142360836: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142360842: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142360850: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x73ee7ac;

    // 0x14236085a: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x1f;
    *(uint8_t*)0x7fff001fed36 = 0xec;
    *(uint8_t*)0x7fff001fed35 = 0x1c;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xb6;
    *(uint8_t*)0x7fff001fed32 = 0x4f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v10851;

    // 0x142360865: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xc8;
    *(uint8_t*)0x7fff001fed4e = 0x98;
    *(uint8_t*)0x7fff001fed4d = 0x66;
    *(uint8_t*)0x7fff001fed4c = 0xdb;
    *(uint8_t*)0x7fff001fed4b = 0xe5;
    *(uint8_t*)0x7fff001fed4a = 0xc4;
    *(uint8_t*)0x7fff001fed49 = 0x6e;
    *(uint64_t*)0x7fff001fed48 = v10864;

    // 0x142360874: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t884;
    *(uint8_t*)0x7fff001fed46 = t885;
    *(uint8_t*)0x7fff001fed45 = t886;
    *(uint8_t*)0x7fff001fed44 = t887;
    *(uint8_t*)0x7fff001fed43 = t888;
    *(uint8_t*)0x7fff001fed42 = t889;
    *(uint8_t*)0x7fff001fed41 = t890;
    *(uint64_t*)0x7fff001fed40 = v10879;

    // 0x142360882: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t891;
    *(uint8_t*)0x7fff001fed3e = t892;
    *(uint8_t*)0x7fff001fed3d = t893;
    *(uint8_t*)0x7fff001fed3c = t894;
    *(uint8_t*)0x7fff001fed3b = t895;
    *(uint8_t*)0x7fff001fed3a = t896;
    *(uint8_t*)0x7fff001fed39 = t897;
    *(uint64_t*)0x7fff001fed38 = v10892;

    // 0x142360890: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t898;
    *(uint8_t*)0x7fff001fed16 = t899;
    *(uint8_t*)0x7fff001fed15 = t900;
    *(uint8_t*)0x7fff001fed14 = t901;
    *(uint8_t*)0x7fff001fed13 = t902;
    *(uint8_t*)0x7fff001fed12 = t903;
    *(uint8_t*)0x7fff001fed11 = t904;
    *(uint64_t*)0x7fff001fed10 = v10905;

    // 0x14236089e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t905;
    *(uint8_t*)0x7fff001fedce = t906;
    *(uint8_t*)0x7fff001fedcd = t907;
    *(uint8_t*)0x7fff001fedcc = t908;
    *(uint8_t*)0x7fff001fedcb = t909;
    *(uint8_t*)0x7fff001fedca = t910;
    *(uint8_t*)0x7fff001fedc9 = t911;
    *(uint64_t*)0x7fff001fedc8 = v10918;

    // 0x1423608a9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t912;
    *(uint8_t*)0x7fff001fedc6 = t913;
    *(uint8_t*)0x7fff001fedc5 = t914;
    *(uint8_t*)0x7fff001fedc4 = t915;
    *(uint8_t*)0x7fff001fedc3 = t916;
    *(uint8_t*)0x7fff001fedc2 = t917;
    *(uint8_t*)0x7fff001fedc1 = t918;
    *(uint64_t*)0x7fff001fedc0 = v10931;

    // 0x1423608bf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10948;

    // 0x1423608e9: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10977;

    // 0x142360906: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb4;
    *(uint8_t*)0x7fff001fedd6 = 0x73;
    *(uint8_t*)0x7fff001fedd5 = 0xee;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0xba;
    *(uint64_t*)0x7fff001fedd0 = v11016;

    // 0x142360969: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x14;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v11128;

    // 0x14236097b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x26;
    *(uint8_t*)0x7fff001fee1e = 0xdb;
    *(uint8_t*)0x7fff001fee1d = 0x23;
    *(uint8_t*)0x7fff001fee1c = 0x6f;
    *(uint8_t*)0x7fff001fee1b = 0xcf;
    *(uint8_t*)0x7fff001fee1a = 0x33;
    *(uint8_t*)0x7fff001fee19 = 0xef;
    *(uint64_t*)0x7fff001fee18 = v11158;

    // 0x142360a17: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t919;
    *(uint8_t*)0x7fff001fed8e = t920;
    *(uint8_t*)0x7fff001fed8d = t921;
    *(uint8_t*)0x7fff001fed8c = t922;
    *(uint8_t*)0x7fff001fed8b = t923;
    *(uint8_t*)0x7fff001fed8a = t924;
    *(uint8_t*)0x7fff001fed89 = t925;
    *(uint64_t*)0x7fff001fed88 = v11331;

    // 0x142360b33: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t926;
    *(uint8_t*)0x7fff001fee26 = t927;
    *(uint8_t*)0x7fff001fee25 = t928;
    *(uint8_t*)0x7fff001fee24 = t929;
    *(uint8_t*)0x7fff001fee23 = t930;
    *(uint8_t*)0x7fff001fee22 = t931;
    *(uint8_t*)0x7fff001fee21 = t932;
    *(uint64_t*)0x7fff001fee20 = v11671;

    // 0x142360b98: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0xbb;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0xd8;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0x4d;
    *(uint8_t*)0x7fff001fed99 = 0x1f;
    *(uint64_t*)0x7fff001fed98 = v11770;

    // 0x142360baf: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x1;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v11792;

    // 0x142360c41: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t933;
    *(uint8_t*)0x7fff001feda6 = t934;
    *(uint8_t*)0x7fff001feda5 = t935;
    *(uint8_t*)0x7fff001feda4 = t936;
    *(uint8_t*)0x7fff001feda3 = t937;
    *(uint8_t*)0x7fff001feda2 = t938;
    *(uint8_t*)0x7fff001feda1 = t939;
    *(uint64_t*)0x7fff001feda0 = v12009;

    // 0x142360c52: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11985;

    // 0x142360c66: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t940;
    *(uint8_t*)0x7fff001fedfe = t941;
    *(uint8_t*)0x7fff001fedfd = t942;
    *(uint8_t*)0x7fff001fedfc = t943;
    *(uint8_t*)0x7fff001fedfb = t810;
    *(uint8_t*)0x7fff001fedfa = t811;
    *(uint8_t*)0x7fff001fedf9 = t812;
    *(uint64_t*)0x7fff001fedf8 = v11766;

    // 0x142360cd5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t944;
    *(uint8_t*)0x7fff001fedb6 = t945;
    *(uint8_t*)0x7fff001fedb5 = t946;
    *(uint8_t*)0x7fff001fedb4 = t947;
    *(uint8_t*)0x7fff001fedb3 = t948;
    *(uint8_t*)0x7fff001fedb2 = t949;
    *(uint8_t*)0x7fff001fedb1 = t950;
    *(uint64_t*)0x7fff001fedb0 = v12208;

    // 0x142360d17: or eax, r11d
    *(bytes<0>*)<sym> = t951;

    // 0x142360d1a: cmp r9, rdx
    *(bytes<0>*)<sym> = t952;

    // 0x142360d1d: adc r13d, r11d
    *(bytes<0>*)<sym> = t953;

    // 0x142360d23: cmp r9, rcx
    *(bytes<0>*)<sym> = t954;

    // 0x142360d26: sbb r13d, eax
    *(bytes<0>*)<sym> = t955;

    // 0x142360d7a: or r13d, ebx
    *(bytes<0>*)<sym> = t956;

    // 0x142360d7d: cmp r8, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142360d80: adc esi, ebx
    *(bytes<0>*)<sym> = t956;

    // 0x142360d85: cmp r8, rdi
    *(bytes<0>*)<sym> = t957;

    // 0x142360d88: sbb esi, r13d
    *(bytes<0>*)<sym> = t958;

    // 0x142360da0: mov qword ptr [rdx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12501;

    // 0x142360e50: and edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t959;

    // 0x142360e97: or edi, r11d
    *(bytes<0>*)<sym> = t960;

    // 0x142360ea1: or edi, r9d
    *(bytes<0>*)<sym> = t961;

    // 0x142360eb3: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = t962;
    *(uint8_t*)0x7fff001fee46 = t963;
    *(uint8_t*)0x7fff001fee45 = t964;
    *(uint8_t*)0x7fff001fee44 = t965;
    *(uint8_t*)0x7fff001fee43 = t966;
    *(uint8_t*)0x7fff001fee42 = t967;
    *(uint8_t*)0x7fff001fee41 = t968;
    *(uint64_t*)0x7fff001fee40 = v12830;

    // 0x142360eb6: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t969;
    *(uint8_t*)0x7fff001fee4e = t970;
    *(uint8_t*)0x7fff001fee4d = t971;
    *(uint8_t*)0x7fff001fee4c = t972;
    *(uint8_t*)0x7fff001fee4b = t973;
    *(uint8_t*)0x7fff001fee4a = t974;
    *(uint8_t*)0x7fff001fee49 = t975;
    *(uint64_t*)0x7fff001fee48 = v12048;

    // 0x142360ebe: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t976;
    *(uint8_t*)0x7fff001fee76 = t977;
    *(uint8_t*)0x7fff001fee75 = t978;
    *(uint8_t*)0x7fff001fee74 = t979;
    *(uint8_t*)0x7fff001fee73 = t980;
    *(uint8_t*)0x7fff001fee72 = t981;
    *(uint8_t*)0x7fff001fee71 = t982;
    *(uint64_t*)0x7fff001fee70 = v12854;

    // 0x142360ec9: mov qword ptr [r8 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t983;
    *(uint8_t*)0x7fff001fee8e = t984;
    *(uint8_t*)0x7fff001fee8d = t985;
    *(uint8_t*)0x7fff001fee8c = t986;
    *(uint8_t*)0x7fff001fee8b = t987;
    *(uint8_t*)0x7fff001fee8a = t988;
    *(uint8_t*)0x7fff001fee89 = t989;
    *(uint64_t*)0x7fff001fee88 = v12867;

    // 0x142360ecd: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t990;
    *(uint8_t*)0x7fff001fef2e = t991;
    *(uint8_t*)0x7fff001fef2d = t992;
    *(uint8_t*)0x7fff001fef2c = t993;
    *(uint8_t*)0x7fff001fef2b = t994;
    *(uint8_t*)0x7fff001fef2a = t995;
    *(uint8_t*)0x7fff001fef29 = t996;
    *(uint64_t*)0x7fff001fef28 = v12603;

    // 0x142360ed4: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t997;
    *(uint8_t*)0x7fff001fef36 = t998;
    *(uint8_t*)0x7fff001fef35 = t999;
    *(uint8_t*)0x7fff001fef34 = t1000;
    *(uint8_t*)0x7fff001fef33 = t1001;
    *(uint8_t*)0x7fff001fef32 = t1002;
    *(uint8_t*)0x7fff001fef31 = t1003;
    *(uint64_t*)0x7fff001fef30 = v12690;

    // 0x142360edb: mov qword ptr [r8 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t1004;
    *(uint8_t*)0x7fff001fef3e = t1005;
    *(uint8_t*)0x7fff001fef3d = t1006;
    *(uint8_t*)0x7fff001fef3c = t1007;
    *(uint8_t*)0x7fff001fef3b = t1008;
    *(uint8_t*)0x7fff001fef3a = t1009;
    *(uint8_t*)0x7fff001fef39 = t1010;
    *(uint64_t*)0x7fff001fef38 = v12776;

    // 0x142360efb: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12944;

    // 0x142360f06: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1011;
    *(uint8_t*)0x7fff001fef96 = t1012;
    *(uint8_t*)0x7fff001fef95 = t1013;
    *(uint8_t*)0x7fff001fef94 = t1014;
    *(uint8_t*)0x7fff001fef93 = t1015;
    *(uint8_t*)0x7fff001fef92 = t1016;
    *(uint8_t*)0x7fff001fef91 = t1017;
    *(uint64_t*)0x7fff001fef90 = v12963;

    // 0x142360f87: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1018;
    *(uint8_t*)0x7fff001fefb6 = t1019;
    *(uint8_t*)0x7fff001fefb5 = t1020;
    *(uint8_t*)0x7fff001fefb4 = t1021;
    *(uint8_t*)0x7fff001fefb3 = t1022;
    *(uint8_t*)0x7fff001fefb2 = t1023;
    *(uint8_t*)0x7fff001fefb1 = t1024;
    *(uint64_t*)0x7fff001fefb0 = v13131;

    // 0x142360fc7: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1025;
    *(uint8_t*)0x7fff001fefde = t1026;
    *(uint8_t*)0x7fff001fefdd = t1027;
    *(uint8_t*)0x7fff001fefdc = t1028;
    *(uint8_t*)0x7fff001fefdb = t1029;
    *(uint8_t*)0x7fff001fefda = t1030;
    *(uint8_t*)0x7fff001fefd9 = t1031;
    *(uint64_t*)0x7fff001fefd8 = v13196;

    // 0x1403a17ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1403a17b0;

    // 0x1403a17b8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1403a17bc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1032;
    *(uint8_t*)0x7fff001feff6 = t1033;
    *(uint8_t*)0x7fff001feff5 = t1034;
    *(uint8_t*)0x7fff001feff4 = t1035;
    *(uint8_t*)0x7fff001feff3 = t1036;
    *(uint8_t*)0x7fff001feff2 = t1037;
    *(uint8_t*)0x7fff001feff1 = t1038;
    *(uint64_t*)0x7fff001feff0 = v13467;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1039;
    *(uint8_t*)0x7fff001fefee = t1040;
    *(uint8_t*)0x7fff001fefed = t1041;
    *(uint8_t*)0x7fff001fefec = t1042;
    *(uint8_t*)0x7fff001fefeb = t1043;
    *(uint8_t*)0x7fff001fefea = t1044;
    *(uint8_t*)0x7fff001fefe9 = t1045;
    *(uint64_t*)0x7fff001fefe8 = v13475;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1046;
    *(uint8_t*)0x7fff001fefe6 = t1047;
    *(uint8_t*)0x7fff001fefe5 = t1048;
    *(uint8_t*)0x7fff001fefe4 = t1049;
    *(uint8_t*)0x7fff001fefe3 = t1050;
    *(uint8_t*)0x7fff001fefe2 = t1051;
    *(uint8_t*)0x7fff001fefe1 = t1052;
    *(uint64_t*)0x7fff001fefe0 = v13507;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1053;
    *(uint8_t*)0x7fff001fefde = t1054;
    *(uint8_t*)0x7fff001fefdd = t1055;
    *(uint8_t*)0x7fff001fefdc = t1056;
    *(uint8_t*)0x7fff001fefdb = t1057;
    *(uint8_t*)0x7fff001fefda = t1058;
    *(uint8_t*)0x7fff001fefd9 = t1059;
    *(uint64_t*)0x7fff001fefd8 = v13505;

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
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;
```
