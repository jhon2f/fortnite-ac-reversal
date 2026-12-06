# Devirtualized pseudocode — chain driver_14044bdc6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044bdc6` |
| seed | `0xf1b8fca3fa04183f` |
| insns_emulated | `4000` |
| expected_insns | `1877` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1756 |
| raw mem_writes | 5987 |
| stmts after lifting | 3775 |
| constant-only writes before fold | 1877 |
| constant-only writes after fold  | 1877 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 1293 |
| CSE duplicate RHS avoided | 89 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255e4
```

## CSE common sub-expressions

```
    t1 = (v2820 - v2818)
    t2 = (v2835 + v2811)
    t3 = (v2851 + v2843)
    t4 = (v3300 - v3220)
    t5 = (v3220 + v2818)
    t6 = (v3459 & v3446)
    t7 = (0x38f + v3372)
    t8 = (v3468 & v3446)
    t9 = (v3477 >> 0x26)
   t10 = zext<?>(v3494)
   t11 = (v3495 << 0x26)
   t12 = (v3503 | v3470)
   t13 = (v3579 - v3510)
   t14 = (v3723 + v2822)
   t15 = (v3725 + v3705)
   t16 = (v3733 - v2818)
   t17 = (v4296 - v4298)
   t18 = (v4310 + v4300)
   t19 = (v4659 - v4298)
   t20 = (v4669 - v4655)
   t21 = (v4278 + v4298)
   t22 = (v4685 + v4655)
   t23 = (v4693 + v4703)
   t24 = (v4300 - v3705)
   t25 = (v4723 + v4715)
   t26 = (v4737 - v3288)
   t27 = (v4739 + v4733)
   t28 = (v4667 - v3288)
   t29 = (v4766 + v4759)
   t30 = (v4774 - v4782)
   t31 = (v4794 + v4786)
   t32 = (v4782 + v3288)
   t33 = (v4997 ^ v4993)
   t34 = (v4999 * v4993)
   t35 = (v5010 >> 0x3c)
   t36 = (v5019 >> 0x20)
   t37 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t38 = (v5028 ^ v5006)
   t39 = (v5043 * v4993)
   t40 = (v5056 ^ v5054)
   t41 = (v5058 * v5054)
   t42 = (v5069 >> 0x3c)
   t43 = (v5078 >> 0x20)
   t44 = (v5080 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
   t45 = (v5087 ^ v5065)
   t46 = (v5105 ^ v5103)
   t47 = (v5107 * v5103)
   t48 = (v5118 >> 0x3c)
   t49 = (v5127 >> 0x20)
   t50 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t51 = (v5101 * v5054)
   t52 = (v5136 ^ v5114)
   t53 = (v5147 * v5103)
   t54 = (v5143 ^ v5050)
   t55 = (v5180 + v5162)
   t56 = (v5154 ^ v5050)
   t57 = concat(0x0, ((v5212 == 1) ? 0x1 : 0x0))
   t58 = (v5235 ^ v5233)
   t59 = (v5237 * v5233)
   t60 = (v5248 >> 0x3c)
   t61 = (v5257 >> 0x20)
   t62 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
   t63 = (v5266 ^ v5244)
   t64 = (v5286 * v5233)
   t65 = (v5293 ^ v5050)
   t66 = concat(0x0, ((v5319 == 1) ? 0x1 : 0x0))
   t67 = (v4995 ^ v5323)
   t68 = (v5325 * v5323)
   t69 = (v5336 >> 0x3c)
   t70 = (v5345 >> 0x20)
   t71 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t72 = zext<?>(v5361)
   t73 = (v5354 ^ v5332)
   t74 = (v5369 * v5323)
   t75 = (v5376 ^ v5050)
   t76 = concat(0x0, ((v5402 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5459)
   t78 = (v5182 * v5460)
   t79 = (v5511 - v5507)
   t80 = (v5521 + v5513)
   t81 = (v5531 + v5507)
   t82 = (v5696 - v5535)
   t83 = (v5710 - v5535)
   t84 = (v5737 + v5712)
   t85 = (v5712 - v5706)
   t86 = (v5757 + v5749)
   t87 = (v5741 - v5706)
   t88 = (v5845 + v5837)
   t89 = (v5859 + v5535)
   t90 = (v5888 - v5880)
   t91 = (v6314 - v5535)
   t92 = (v6316 - v5706)
   t93 = (v6340 - v6041)
   t94 = (v6356 + v6348)
   t95 = (v5535 + v6366)
   t96 = (v6368 + v5859)
   t97 = (v6384 + v6041)
   t98 = (v6400 + v6392)
   t99 = (v6448 - v6441)
  t100 = (v6458 + v6450)
  t101 = (v6520 + v6546)
  t102 = (v6560 & v6562)
  t103 = (v6564 + v6564)
  t104 = (v6562 + v6579)
  t105 = (v6581 - v6571)
  t106 = (v6583 & v6593)
  t107 = (v6602 >> 0x26)
  t108 = (v6611 >> 0x25)
  t109 = zext<?>(v6620)
  t110 = zext<?>(v6636)
  t111 = (v6585 & v6593)
  t112 = zext<?>(v6660)
  t113 = zext<?>(v6693)
  t114 = (v6694 << 0x26)
  t115 = (v6702 | v6645)
  t116 = (v6716 - v6709)
  t117 = (v6737 + v6709)
  t118 = concat(extract<63:8>(v6741), 0x0)
  t119 = concat(extract<63:8>(v6741), 0x5a)
  t120 = (v6829 - v6709)
  t121 = (v6839 + v6709)
  t122 = (v6899 + v2805)
  t123 = (v6901 + v6892)
  t124 = zext<?>(v6962)
  t125 = zext<?>(v6971)
  t126 = zext<?>(v6976)
  t127 = zext<?>(v6987)
  t128 = zext<?>(v7000)
  t129 = (v7074 + v5162)
  t130 = zext<?>(v7120)
  t131 = zext<?>(v7133)
  t132 = (v7082 >> 0x20)
  t133 = zext<?>(v7167)
  t134 = zext<?>(v7180)
  t135 = zext<?>(v7204)
  t136 = zext<?>(v7235)
  t137 = zext<?>(v7268)
  t138 = zext<?>(v7281)
  t139 = zext<?>(v7299)
  t140 = zext<?>(v7312)
  t141 = (v6909 >> 0x20)
  t142 = zext<?>(v7337)
  t143 = zext<?>(v7348)
  t144 = zext<?>(v7353)
  t145 = zext<?>(v7369)
  t146 = zext<?>(v7382)
  t147 = zext<?>(v7393)
  t148 = zext<?>(v7406)
  t149 = zext<?>(v7417)
  t150 = zext<?>(v7430)
  t151 = zext<?>(v7476)
  t152 = zext<?>(v7483)
  t153 = zext<?>(v7494)
  t154 = zext<?>(v7507)
  t155 = zext<?>(v7518)
  t156 = zext<?>(v7531)
  t157 = zext<?>(v7564)
  t158 = zext<?>(v7569)
  t159 = zext<?>(v7580)
  t160 = zext<?>(v7593)
  t161 = zext<?>(v7604)
  t162 = zext<?>(v7617)
  t163 = (v7661 * v7481)
  t164 = (v7667 + v7663)
  t165 = (v7663 - v7677)
  t166 = (v7740 + v7732)
  t167 = (v7732 - v7750)
  t168 = (v7773 + v7765)
  t169 = (v7808 + v7800)
  t170 = (v7800 - v7820)
  t171 = (v7843 + v7835)
  t172 = zext<?>(v7855)
  t173 = zext<?>(v7879)
  t174 = zext<?>(v7901)
  t175 = zext<?>(v7916)
  t176 = zext<?>(v8043)
  t177 = zext<?>(v8073)
  t178 = zext<?>(v8090)
  t179 = (v8201 - v8203)
  t180 = (v8213 + v8205)
  t181 = (v8225 + v8233)
  t182 = (v8404 - v8406)
  t183 = (v8416 + v8406)
  t184 = zext<?>(v8579)
  t185 = zext<?>(v8612)
  t186 = zext<?>(v8643)
  t187 = (v8659 * v5460)
  t188 = (v8661 + v3400)
  t189 = (v8665 + v7677)
  t190 = (v8673 + v7750)
  t191 = (v8689 + v7820)
  t192 = (v8713 + v8705)
  t193 = (v8715 + v6416)
  t194 = concat(v8653, v8654, v8655, v8656, v8597, v8598, v8599, v8600)
  t195 = (v8774 ^ v8772)
  t196 = concat(0x0, (((~(v8794) & ~(v8798)) == 1) ? 0x1 : 0x0))
  t197 = (v8814 - v8776)
  t198 = (v8824 + v8816)
  t199 = (v8826 * v8800)
  t200 = (v8776 + v8768)
  t201 = (v8846 ^ v8772)
  t202 = (v8848 + v8184)
  t203 = (v8838 + v8834)
  t204 = (v8882 ^ v8772)
  t205 = (v8806 - v8884)
  t206 = (v8899 + v8891)
  t207 = (v8901 * v8800)
  t208 = (v8884 + v8768)
  t209 = (v8924 + v8909)
  t210 = (v8802 - v8855)
  t211 = (v8959 + v8951)
  t212 = (v8961 * v8800)
  t213 = (v8969 + v8855)
  t214 = (v8992 ^ v8772)
  t215 = (v9003 + v8994)
  t216 = (v9032 ^ v9030)
  t217 = (v9034 * v9030)
  t218 = (v9045 >> 0x3c)
  t219 = (v9054 >> 0x20)
  t220 = (v9056 >> (zext<64>(extract<7:0>(v9047)) & 0x3f))
  t221 = (v9063 ^ v9041)
  t222 = (v9079 ^ v9077)
  t223 = (v9081 * v9077)
  t224 = (v9092 >> 0x3c)
  t225 = (v9101 >> 0x20)
  t226 = (v9103 >> (zext<64>(extract<7:0>(v9094)) & 0x3f))
  t227 = (v9070 * v9030)
  t228 = (v9110 ^ v9088)
  t229 = (v9121 * v9077)
  t230 = (v9128 ^ v9117)
  t231 = (v9141 ^ v9139)
  t232 = (v9145 * v9139)
  t233 = (v9156 >> 0x3c)
  t234 = (v9165 >> 0x20)
  t235 = (v9167 >> (zext<64>(extract<7:0>(v9158)) & 0x3f))
  t236 = (v9181 + v9132)
  t237 = (v9174 ^ v9152)
  t238 = (v9191 * v9139)
  t239 = (v9198 ^ v9117)
  t240 = (v9209 ^ v9202)
  t241 = (v9220 ^ v9218)
  t242 = (v9222 * v9218)
  t243 = (v9233 >> 0x3c)
  t244 = (v9242 >> 0x20)
  t245 = (v9244 >> (zext<64>(extract<7:0>(v9235)) & 0x3f))
  t246 = (v9251 ^ v9229)
  t247 = (v9258 * v9218)
  t248 = (v9265 ^ v9117)
  t249 = (v9276 ^ v9269)
  t250 = (v9278 | v9211)
  t251 = concat(0x0, ((v9297 == 1) ? 0x1 : 0x0))
  t252 = (v9303 ^ v9301)
  t253 = (v9307 * v9301)
  t254 = (v9318 >> 0x3c)
  t255 = (v9327 >> 0x20)
  t256 = (v9329 >> (zext<64>(extract<7:0>(v9320)) & 0x3f))
  t257 = (v9336 ^ v9314)
  t258 = (v9343 * v9301)
  t259 = (v9350 ^ v9117)
  t260 = concat(0x0, ((v9369 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v9375)
  t262 = (v9398 ^ v9396)
  t263 = (v9400 * v9396)
  t264 = (v9411 >> 0x3c)
  t265 = (v9420 >> 0x20)
  t266 = (v9422 >> (zext<64>(extract<7:0>(v9413)) & 0x3f))
  t267 = (v9429 ^ v9407)
  t268 = (v9445 ^ v9443)
  t269 = (v9447 * v9443)
  t270 = (v9458 >> 0x3c)
  t271 = (v9467 >> 0x20)
  t272 = (v9469 >> (zext<64>(extract<7:0>(v9460)) & 0x3f))
  t273 = (v9436 * v9396)
  t274 = (v9476 ^ v9454)
  t275 = (v9487 * v9443)
  t276 = (v9483 ^ v9494)
  t277 = (v9507 ^ v9505)
  t278 = (v9511 * v9505)
  t279 = (v9522 >> 0x3c)
  t280 = (v9531 >> 0x20)
  t281 = (v9533 >> (zext<64>(extract<7:0>(v9524)) & 0x3f))
  t282 = (v9547 ^ v9498)
  t283 = (v9540 ^ v9518)
  t284 = (v9556 * v9505)
  t285 = (v9563 ^ v9494)
  t286 = (v9574 ^ v9567)
  t287 = (v9183 * v9383)
  t288 = zext<?>(v9587)
  t289 = concat(extract<63:8>(v9588), ((((~(v8794) & ~(v8798)) == 1) ? 0x1 : 0x0) & v8600))
  t290 = (v9597 - v9583)
  t291 = zext<?>(v9608)
  t292 = (v9599 * v9609)
  t293 = (v9576 | v9549)
  t294 = concat(extract<63:8>(v9588), ((v9631 == 1) ? 0x1 : 0x0))
  t295 = (v9637 ^ v9635)
  t296 = (v9650 * v9635)
  t297 = (v9661 >> 0x3c)
  t298 = (v9670 >> 0x20)
  t299 = (v9672 >> (zext<64>(extract<7:0>(v9663)) & 0x3f))
  t300 = (v9679 ^ v9657)
  t301 = (v9686 * v9635)
  t302 = concat(extract<63:8>(v9588), (((v9631 == 1) ? 0x1 : 0x0) & (((~(v8794) & ~(v8798)) == 1) ? 0x1 : 0x0)))
  t303 = (v9693 ^ v9494)
  t304 = concat(0x0, ((v9719 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v9726)
  t306 = zext<?>(v9729)
  t307 = (v9752 ^ v9750)
  t308 = (v9754 * v9750)
  t309 = (v9765 >> 0x3c)
  t310 = (v9774 >> 0x20)
  t311 = (v9776 >> (zext<64>(extract<7:0>(v9767)) & 0x3f))
  t312 = (v9783 ^ v9761)
  t313 = (v9790 * v9750)
  t314 = (v9797 ^ v9494)
  t315 = (v9622 + v9583)
  t316 = (v9827 - v9819)
  t317 = (v9881 + v9829)
  t318 = (v9883 * v9737)
  t319 = concat(extract<63:8>(v9737), 0x0)
  t320 = (v10036 + v9819)
  t321 = (v10227 - v10219)
  t322 = (v10237 + v10229)
  t323 = concat(0xb8bab3cde2435a, (((~(v10271) & ~(v10275)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v10475)
  t325 = concat(extract<63:8>(v10476), (v8600 & (((~(v10271) & ~(v10275)) == 1) ? 0x1 : 0x0)))
  t326 = (v10520 - v10507)
  t327 = zext<?>(v10531)
  t328 = (v10522 * v10532)
  t329 = concat(extract<63:8>(v10476), 0x0)
  t330 = (v10744 - v10219)
  t331 = (v10759 - v10549)
  t332 = (v10775 + v10767)
  t333 = concat(v8467, v8468, v8469, v8470, v8450, v8451, v8452, v8453)
  t334 = concat(v8497, v8498, v8499, v8500, v8482, v8483, v8484, v8485)
  t335 = (v11253 - v10219)
  t336 = (v11263 - v11271)
  t337 = (v11289 + v11281)
  t338 = (v11299 + v11071)
  t339 = (v11301 + v11271)
  t340 = (v11327 + v11325)
  t341 = concat(extract<63:8>(v11371), (v8600 ^ 0x4c))
  t342 = concat(extract<63:8>(v11371), ((v8600 ^ 0x4c) + 0x83))
  t343 = (v11429 | v10532)
  t344 = (v11431 | v9730)
  t345 = (v11401 * v11452)
  t346 = (v11484 - v11482)
  t347 = (v11486 * v11452)
  t348 = (v11494 + v11482)
  t349 = (v11582 * v11452)
  t350 = (v11590 + v11575)
  t351 = (v11613 & v11506)
  t352 = (v11639 >> 0x28)
  t353 = zext<?>(v11657)
  t354 = zext<?>(v11673)
  t355 = zext<?>(v11697)
  t356 = (v11698 << 0x28)
  t357 = concat(extract<63:8>(v11632), v8600)
  t358 = concat(extract<63:8>(v11632), ~(v8600))
  t359 = (v11724 - v11713)
  t360 = (v11726 * v11452)
  t361 = (v11734 + v11713)
  t362 = -(v11144)
  t363 = concat(0x0, ((v10257 == 1) ? 0x1 : 0x0))
  t364 = concat(extract<63:8>(v11632), (~(v8600) | ((v10257 == 1) ? 0x1 : 0x0)))
  t365 = concat(extract<63:8>(v11789), 0x1)
  t366 = concat(extract<63:8>(v11789), (0x1 | ((v10257 == 1) ? 0x1 : 0x0)))
  t367 = concat(extract<63:8>(v11789), ((0x1 | ((v10257 == 1) ? 0x1 : 0x0)) & (~(v8600) | ((v10257 == 1) ? 0x1 : 0x0))))
  t368 = zext<?>(v11852)
  t369 = (v11857 * v11750)
  t370 = (v11864 + v11144)
  t371 = (v11129 - v11713)
  t372 = (v11887 * v11452)
  t373 = (v11895 + v11713)
  t374 = (v11922 * v11452)
  t375 = (v11144 + v11944)
  t376 = (v11948 & v11946)
  t377 = (v11957 >> 0x27)
  t378 = zext<?>(v11974)
  t379 = (v11975 << 0x27)
  t380 = (v11994 | v11950)
  t381 = (v11144 - v12001)
  t382 = (v12008 * v12016)
  t383 = (v12018 + v12001)
  t384 = (v12030 + v12032)
  t385 = (v12036 - v12034)
  t386 = (v12046 + v12038)
  t387 = (v12056 - v12022)
  t388 = (v12048 * v12016)
  t389 = (v12074 + v12034)
  t390 = (v12034 - v12022)
  t391 = (v12102 + v12118)
  t392 = (v12120 + 0x2bc89)
  t393 = (v12128 * v12136)
  t394 = (v12094 + v12138)
  t395 = (v12110 - v12138)
  t396 = (v12183 - v12078)
  t397 = (v12078 + v12118)
  t398 = (v12263 - v12261)
  t399 = (v12273 + v12265)
  t400 = (v11246 - v12261)
  t401 = (v12303 + v12295)
  t402 = (v12261 + v12032)
  t403 = (v12333 + v12325)
  t404 = (v12362 * v12364)
  t405 = (v12370 * v12364)
  t406 = (v12376 + v12372)
  t407 = (v12378 * v9609)
  t408 = (v12372 - v12386)
  t409 = (v12398 + v12390)
  t410 = (v12400 * v12016)
  t411 = (v12390 - v12408)
  t412 = (v12412 + v12420)
  t413 = (v12436 + v12428)
  t414 = (v12438 * v12136)
  t415 = (v12428 - v12446)
  t416 = (v12458 + v12450)
  t417 = (v12472 + v12420)
  t418 = (v12366 + v12030)
  t419 = (v12492 + v12386)
  t420 = (v12500 + v12408)
  t421 = (v12516 + v12446)
  t422 = (v12548 + v12540)
  t423 = (v12550 + v11352)
  t424 = (v12734 * v12732)
  t425 = (v12740 >> 0x20)
  t426 = (v12749 >> 0x3c)
  t427 = (v12742 >> (zext<64>(extract<7:0>(v12751)) & 0x3f))
  t428 = (v12758 ^ v12736)
  t429 = (v12767 * v12732)
  t430 = (v12774 ^ v12728)
  t431 = (v12730 << 0x30)
  t432 = (v12785 | v12624)
  t433 = (v12799 * v12778)
  t434 = -(v12801)
  t435 = (v12817 * v12778)
  t436 = (v12823 ^ v12728)
  t437 = (v12825 ^ v12819)
  t438 = (v12839 * v12778)
  t439 = (v12845 - v12841)
  t440 = extract<63:56>(v2048)
  t441 = extract<55:48>(v2048)
  t442 = extract<47:40>(v2048)
  t443 = extract<39:32>(v2048)
  t444 = extract<31:24>(v2048)
  t445 = extract<23:16>(v2048)
  t446 = extract<15:8>(v2048)
  t447 = extract<63:56>(v2050)
  t448 = extract<55:48>(v2050)
  t449 = extract<47:40>(v2050)
  t450 = extract<39:32>(v2050)
  t451 = extract<31:24>(v2050)
  t452 = extract<23:16>(v2050)
  t453 = extract<15:8>(v2050)
  t454 = extract<63:56>(v2054)
  t455 = extract<55:48>(v2054)
  t456 = extract<47:40>(v2054)
  t457 = extract<39:32>(v2054)
  t458 = extract<31:24>(v2054)
  t459 = extract<23:16>(v2054)
  t460 = extract<15:8>(v2054)
  t461 = extract<63:56>(v2058)
  t462 = extract<55:48>(v2058)
  t463 = extract<47:40>(v2058)
  t464 = extract<39:32>(v2058)
  t465 = extract<31:24>(v2058)
  t466 = extract<23:16>(v2058)
  t467 = extract<15:8>(v2058)
  t468 = extract<63:56>(v2056)
  t469 = extract<55:48>(v2056)
  t470 = extract<47:40>(v2056)
  t471 = extract<39:32>(v2056)
  t472 = extract<31:24>(v2056)
  t473 = extract<23:16>(v2056)
  t474 = extract<15:8>(v2056)
  t475 = extract<63:56>(v2051)
  t476 = extract<55:48>(v2051)
  t477 = extract<47:40>(v2051)
  t478 = extract<39:32>(v2051)
  t479 = extract<31:24>(v2051)
  t480 = extract<23:16>(v2051)
  t481 = extract<15:8>(v2051)
  t482 = extract<63:56>(v2053)
  t483 = extract<55:48>(v2053)
  t484 = extract<47:40>(v2053)
  t485 = extract<39:32>(v2053)
  t486 = extract<31:24>(v2053)
  t487 = extract<23:16>(v2053)
  t488 = extract<15:8>(v2053)
  t489 = extract<63:56>(v2055)
  t490 = extract<55:48>(v2055)
  t491 = extract<47:40>(v2055)
  t492 = extract<39:32>(v2055)
  t493 = extract<31:24>(v2055)
  t494 = extract<23:16>(v2055)
  t495 = extract<15:8>(v2055)
  t496 = extract<63:56>(v2057)
  t497 = extract<55:48>(v2057)
  t498 = extract<47:40>(v2057)
  t499 = extract<39:32>(v2057)
  t500 = extract<31:24>(v2057)
  t501 = extract<23:16>(v2057)
  t502 = extract<15:8>(v2057)
  t503 = extract<63:56>(v2403)
  t504 = extract<55:48>(v2403)
  t505 = extract<47:40>(v2403)
  t506 = extract<39:32>(v2403)
  t507 = extract<31:24>(v2403)
  t508 = extract<23:16>(v2403)
  t509 = extract<15:8>(v2403)
  t510 = extract<63:56>(v2059)
  t511 = extract<55:48>(v2059)
  t512 = extract<47:40>(v2059)
  t513 = extract<39:32>(v2059)
  t514 = extract<31:24>(v2059)
  t515 = extract<23:16>(v2059)
  t516 = extract<15:8>(v2059)
  t517 = extract<63:56>(v2049)
  t518 = extract<55:48>(v2049)
  t519 = extract<47:40>(v2049)
  t520 = extract<39:32>(v2049)
  t521 = extract<31:24>(v2049)
  t522 = extract<23:16>(v2049)
  t523 = extract<15:8>(v2049)
  t524 = extract<63:56>(v2805)
  t525 = extract<55:48>(v2805)
  t526 = extract<47:40>(v2805)
  t527 = extract<39:32>(v2805)
  t528 = extract<31:24>(v2805)
  t529 = extract<23:16>(v2805)
  t530 = extract<15:8>(v2805)
  t531 = extract<63:56>(v3346)
  t532 = extract<55:48>(v3346)
  t533 = extract<47:40>(v3346)
  t534 = extract<39:32>(v3346)
  t535 = extract<31:24>(v3346)
  t536 = extract<23:16>(v3346)
  t537 = extract<15:8>(v3346)
  t538 = extract<63:56>(v3359)
  t539 = extract<55:48>(v3359)
  t540 = extract<47:40>(v3359)
  t541 = extract<39:32>(v3359)
  t542 = extract<31:24>(v3359)
  t543 = extract<23:16>(v3359)
  t544 = extract<15:8>(v3359)
  t545 = extract<63:56>(v3374)
  t546 = extract<55:48>(v3374)
  t547 = extract<47:40>(v3374)
  t548 = extract<39:32>(v3374)
  t549 = extract<31:24>(v3374)
  t550 = extract<23:16>(v3374)
  t551 = extract<15:8>(v3374)
  t552 = extract<63:56>(v3413)
  t553 = extract<55:48>(v3413)
  t554 = extract<47:40>(v3413)
  t555 = extract<39:32>(v3413)
  t556 = extract<31:24>(v3413)
  t557 = extract<23:16>(v3413)
  t558 = extract<15:8>(v3413)
  t559 = extract<63:56>(v3426)
  t560 = extract<55:48>(v3426)
  t561 = extract<47:40>(v3426)
  t562 = extract<39:32>(v3426)
  t563 = extract<31:24>(v3426)
  t564 = extract<23:16>(v3426)
  t565 = extract<15:8>(v3426)
  t566 = extract<63:56>(v3372)
  t567 = extract<55:48>(v3372)
  t568 = extract<47:40>(v3372)
  t569 = extract<39:32>(v3372)
  t570 = extract<31:24>(v3372)
  t571 = extract<23:16>(v3372)
  t572 = extract<15:8>(v3372)
  t573 = (v3470 - v3461)
  t574 = (extract<31:0>(v3479) + zext<?>(v3488))
  t575 = extract<63:56>(v3733)
  t576 = extract<55:48>(v3733)
  t577 = extract<47:40>(v3733)
  t578 = extract<39:32>(v3733)
  t579 = extract<31:24>(v3733)
  t580 = extract<23:16>(v3733)
  t581 = extract<15:8>(v3733)
  t582 = extract<63:56>(v5162)
  t583 = extract<55:48>(v5162)
  t584 = extract<47:40>(v5162)
  t585 = extract<39:32>(v5162)
  t586 = extract<31:24>(v5162)
  t587 = extract<23:16>(v5162)
  t588 = extract<15:8>(v5162)
  t589 = (v5190 - v5197)
  t590 = (v5297 - v5304)
  t591 = (extract<31:0>(v5231) & extract<31:0>(v5321))
  t592 = (v5380 - v5387)
  t593 = (extract<31:0>(v5404) & v5361)
  t594 = extract<63:56>(v5460)
  t595 = extract<55:48>(v5460)
  t596 = extract<47:40>(v5460)
  t597 = extract<39:32>(v5460)
  t598 = extract<31:24>(v5459)
  t599 = extract<23:16>(v5459)
  t600 = extract<15:8>(v5459)
  t601 = extract<63:56>(v5859)
  t602 = extract<55:48>(v5859)
  t603 = extract<47:40>(v5859)
  t604 = extract<39:32>(v5859)
  t605 = extract<31:24>(v5859)
  t606 = extract<23:16>(v5859)
  t607 = extract<15:8>(v5859)
  t608 = extract<63:56>(v6416)
  t609 = extract<55:48>(v6416)
  t610 = extract<47:40>(v6416)
  t611 = extract<39:32>(v6416)
  t612 = extract<31:24>(v6416)
  t613 = extract<23:16>(v6416)
  t614 = extract<15:8>(v6416)
  t615 = (extract<31:0>(v6613) & 0x857b49)
  t616 = (v6595 - v6579)
  t617 = (extract<31:0>(v6604) + zext<?>(v6630))
  t618 = (v6595 - v6645)
  t619 = (v6636 - (v6620 + zext<?>(v6654)))
  t620 = extract<63:56>(v6424)
  t621 = extract<55:48>(v6424)
  t622 = extract<47:40>(v6424)
  t623 = extract<39:32>(v6424)
  t624 = extract<31:24>(v6424)
  t625 = extract<23:16>(v6424)
  t626 = extract<15:8>(v6424)
  t627 = extract<63:56>(v6552)
  t628 = extract<55:48>(v6552)
  t629 = extract<47:40>(v6552)
  t630 = extract<39:32>(v6552)
  t631 = extract<31:24>(v6552)
  t632 = extract<23:16>(v6552)
  t633 = extract<15:8>(v6552)
  t634 = (v6660 + 0x42bda4)
  t635 = extract<63:56>(v6741)
  t636 = extract<55:48>(v6741)
  t637 = extract<47:40>(v6741)
  t638 = extract<39:32>(v6741)
  t639 = extract<31:24>(v6741)
  t640 = extract<23:16>(v6741)
  t641 = extract<15:8>(v6741)
  t642 = extract<63:56>(v6843)
  t643 = extract<55:48>(v6843)
  t644 = extract<47:40>(v6843)
  t645 = extract<39:32>(v6843)
  t646 = extract<31:24>(v6843)
  t647 = extract<23:16>(v6843)
  t648 = extract<15:8>(v6843)
  t649 = (0xde02d2c5 - extract<31:0>(v6909))
  t650 = (v6962 * v5459)
  t651 = (v6971 + extract<31:0>(v6909))
  t652 = (0xad644b4b - v6976)
  t653 = (v6987 + v6976)
  t654 = (0x80ba3af5 - extract<31:0>(v7082))
  t655 = (v7120 + extract<31:0>(v7082))
  t656 = extract<63:56>(v7134)
  t657 = extract<55:48>(v7134)
  t658 = extract<47:40>(v7134)
  t659 = extract<39:32>(v7134)
  t660 = extract<31:24>(v7133)
  t661 = extract<23:16>(v7133)
  t662 = extract<15:8>(v7133)
  t663 = (0xadd9e3f2 - extract<31:0>(v7153))
  t664 = (v7167 + extract<31:0>(v7153))
  t665 = extract<63:56>(v7181)
  t666 = extract<55:48>(v7181)
  t667 = extract<47:40>(v7181)
  t668 = extract<39:32>(v7181)
  t669 = extract<31:24>(v7180)
  t670 = extract<23:16>(v7180)
  t671 = extract<15:8>(v7180)
  t672 = (0x218bdfad - v7133)
  t673 = (0x34411234 - v7180)
  t674 = (0xd75f5762 - v7000)
  t675 = (v7268 + v7000)
  t676 = (0xbff08ccf - v7281)
  t677 = (v7299 + v7281)
  t678 = extract<31:24>(v7312)
  t679 = extract<23:16>(v7312)
  t680 = extract<15:8>(v7312)
  t681 = (0xab5c2c47 - extract<31:0>(v7328))
  t682 = (v7337 * v5459)
  t683 = (v7348 + extract<31:0>(v7328))
  t684 = (0xbcf9916f - v7353)
  t685 = (v7369 + v7353)
  t686 = (0x26f3e689 - v7382)
  t687 = (v7393 + v7382)
  t688 = (0xc3fd5f5 - v7406)
  t689 = (v7417 + v7406)
  t690 = extract<31:24>(v7430)
  t691 = extract<23:16>(v7430)
  t692 = extract<15:8>(v7430)
  t693 = extract<7:0>(v7430)
  t694 = (0x37aed6a * v5459)
  t695 = (v7476 + 0x403cb541)
  t696 = (0xe984a0a6 - v7483)
  t697 = (v7494 + v7483)
  t698 = (0x9218c530 - v7507)
  t699 = (v7518 + v7507)
  t700 = extract<31:24>(v7531)
  t701 = extract<23:16>(v7531)
  t702 = extract<15:8>(v7531)
  t703 = (0x6481c7f6 * v5459)
  t704 = (v7564 + 0x1)
  t705 = (0xeacaf705 - v7569)
  t706 = (v7580 + v7569)
  t707 = (0x6bfc4c64 - v7593)
  t708 = (v7604 + v7593)
  t709 = extract<31:24>(v7617)
  t710 = extract<23:16>(v7617)
  t711 = extract<15:8>(v7617)
  t712 = extract<63:56>(v7677)
  t713 = extract<55:48>(v7677)
  t714 = extract<47:40>(v7677)
  t715 = extract<39:32>(v7677)
  t716 = extract<31:24>(v7677)
  t717 = extract<23:16>(v7677)
  t718 = extract<15:8>(v7677)
  t719 = extract<63:56>(v7750)
  t720 = extract<55:48>(v7750)
  t721 = extract<47:40>(v7750)
  t722 = extract<39:32>(v7750)
  t723 = extract<31:24>(v7750)
  t724 = extract<23:16>(v7750)
  t725 = extract<15:8>(v7750)
  t726 = extract<63:56>(v7820)
  t727 = extract<55:48>(v7820)
  t728 = extract<47:40>(v7820)
  t729 = extract<39:32>(v7820)
  t730 = extract<31:24>(v7820)
  t731 = extract<23:16>(v7820)
  t732 = extract<15:8>(v7820)
  t733 = (0x99e658aa - v7312)
  t734 = (0x9ed665bf - v7430)
  t735 = (0xb90a87d1 - v7531)
  t736 = (0xf6d5b79d - v7617)
  t737 = (0xfb1d08e1 - v7133)
  t738 = (0xb7d5f858 - v7133)
  t739 = (v8073 - v8043)
  t740 = extract<63:56>(v8237)
  t741 = extract<55:48>(v8237)
  t742 = extract<47:40>(v8237)
  t743 = extract<39:32>(v8237)
  t744 = extract<31:24>(v8237)
  t745 = extract<23:16>(v8237)
  t746 = extract<15:8>(v8237)
  t747 = extract<63:56>(v8389)
  t748 = extract<55:48>(v8389)
  t749 = extract<47:40>(v8389)
  t750 = extract<39:32>(v8389)
  t751 = extract<31:24>(v8389)
  t752 = extract<23:16>(v8389)
  t753 = extract<15:8>(v8389)
  t754 = extract<63:56>(v8420)
  t755 = extract<55:48>(v8420)
  t756 = extract<47:40>(v8420)
  t757 = extract<39:32>(v8420)
  t758 = extract<31:24>(v8420)
  t759 = extract<23:16>(v8420)
  t760 = extract<15:8>(v8420)
  t761 = extract<7:0>(v7617)
  t762 = (v7133 + v8043)
  t763 = extract<31:24>(v8579)
  t764 = extract<23:16>(v8579)
  t765 = extract<15:8>(v8579)
  t766 = (0x55763f31 - v7180)
  t767 = (v8612 + v7180)
  t768 = extract<31:24>(v8643)
  t769 = extract<23:16>(v8643)
  t770 = extract<15:8>(v8643)
  t771 = extract<7:0>(v8643)
  t772 = extract<63:56>(v8741)
  t773 = extract<55:48>(v8741)
  t774 = extract<47:40>(v8741)
  t775 = extract<39:32>(v8741)
  t776 = extract<31:24>(v8741)
  t777 = extract<23:16>(v8741)
  t778 = extract<15:8>(v8741)
  t779 = (v8772 - v8783)
  t780 = extract<63:56>(v8863)
  t781 = extract<55:48>(v8863)
  t782 = extract<47:40>(v8863)
  t783 = extract<39:32>(v8863)
  t784 = extract<31:24>(v8863)
  t785 = extract<23:16>(v8863)
  t786 = extract<15:8>(v8863)
  t787 = extract<63:56>(v8932)
  t788 = extract<55:48>(v8932)
  t789 = extract<47:40>(v8932)
  t790 = extract<39:32>(v8932)
  t791 = extract<31:24>(v8932)
  t792 = extract<23:16>(v8932)
  t793 = extract<15:8>(v8932)
  t794 = extract<63:56>(v8973)
  t795 = extract<55:48>(v8973)
  t796 = extract<47:40>(v8973)
  t797 = extract<39:32>(v8973)
  t798 = extract<31:24>(v8973)
  t799 = extract<23:16>(v8973)
  t800 = extract<15:8>(v8973)
  t801 = extract<63:56>(v9011)
  t802 = extract<55:48>(v9011)
  t803 = extract<47:40>(v9011)
  t804 = extract<39:32>(v9011)
  t805 = extract<31:24>(v9011)
  t806 = extract<23:16>(v9011)
  t807 = extract<15:8>(v9011)
  t808 = (v9354 - v9361)
  t809 = (extract<31:0>(v9373) & extract<31:0>(v9299))
  t810 = extract<63:56>(v9376)
  t811 = extract<55:48>(v9376)
  t812 = extract<47:40>(v9376)
  t813 = extract<39:32>(v9376)
  t814 = extract<31:24>(v9375)
  t815 = extract<23:16>(v9375)
  t816 = extract<15:8>(v9375)
  t817 = extract<31:0>(v8800)
  t818 = ((((~(v8794) & ~(v8798)) == 1) ? 0x1 : 0x0) & v8600)
  t819 = zext<?>(v9607)
  t820 = extract<63:56>(v9609)
  t821 = extract<55:48>(v9609)
  t822 = extract<47:40>(v9609)
  t823 = extract<39:32>(v9609)
  t824 = extract<31:24>(v9608)
  t825 = extract<23:16>(v9608)
  t826 = extract<15:8>(v9608)
  t827 = extract<63:56>(v9509)
  t828 = extract<55:48>(v9509)
  t829 = extract<47:40>(v9509)
  t830 = extract<39:32>(v9509)
  t831 = extract<31:24>(v9509)
  t832 = extract<23:16>(v9509)
  t833 = extract<15:8>(v9509)
  t834 = (v9704 - v9711)
  t835 = (((v9631 == 1) ? 0x1 : 0x0) & (((~(v8794) & ~(v8798)) == 1) ? 0x1 : 0x0))
  t836 = zext<?>(v9725)
  t837 = (extract<31:0>(v9723) & v9726)
  t838 = extract<63:56>(v9730)
  t839 = extract<55:48>(v9730)
  t840 = extract<47:40>(v9730)
  t841 = extract<39:32>(v9730)
  t842 = extract<31:24>(v9729)
  t843 = extract<23:16>(v9729)
  t844 = extract<15:8>(v9729)
  t845 = extract<63:56>(v9801)
  t846 = extract<55:48>(v9801)
  t847 = extract<47:40>(v9801)
  t848 = extract<39:32>(v9801)
  t849 = extract<31:24>(v9801)
  t850 = extract<23:16>(v9801)
  t851 = extract<15:8>(v9801)
  t852 = (v8772 - v10253)
  t853 = ((v10257 == 1) ? 0x1 : 0x0)
  t854 = (v8772 - v10267)
  t855 = extract<31:0>(v8772)
  t856 = extract<63:56>(v10219)
  t857 = extract<55:48>(v10219)
  t858 = extract<47:40>(v10219)
  t859 = extract<39:32>(v10219)
  t860 = extract<31:24>(v10219)
  t861 = extract<23:16>(v10219)
  t862 = extract<15:8>(v10219)
  t863 = extract<63:56>(v10507)
  t864 = extract<55:48>(v10507)
  t865 = extract<47:40>(v10507)
  t866 = extract<39:32>(v10507)
  t867 = extract<31:24>(v10507)
  t868 = extract<23:16>(v10507)
  t869 = extract<15:8>(v10507)
  t870 = (v8600 & (((~(v10271) & ~(v10275)) == 1) ? 0x1 : 0x0))
  t871 = zext<?>(v10530)
  t872 = extract<63:56>(v10532)
  t873 = extract<55:48>(v10532)
  t874 = extract<47:40>(v10532)
  t875 = extract<39:32>(v10532)
  t876 = extract<31:24>(v10531)
  t877 = extract<23:16>(v10531)
  t878 = extract<15:8>(v10531)
  t879 = extract<63:56>(v10545)
  t880 = extract<55:48>(v10545)
  t881 = extract<47:40>(v10545)
  t882 = extract<39:32>(v10545)
  t883 = extract<31:24>(v10545)
  t884 = extract<23:16>(v10545)
  t885 = extract<15:8>(v10545)
  t886 = extract<63:56>(v11071)
  t887 = extract<55:48>(v11071)
  t888 = extract<47:40>(v11071)
  t889 = extract<39:32>(v11071)
  t890 = extract<31:24>(v11071)
  t891 = extract<23:16>(v11071)
  t892 = extract<15:8>(v11071)
  t893 = extract<63:56>(v11086)
  t894 = extract<55:48>(v11086)
  t895 = extract<47:40>(v11086)
  t896 = extract<39:32>(v11086)
  t897 = extract<31:24>(v11086)
  t898 = extract<23:16>(v11086)
  t899 = extract<15:8>(v11086)
  t900 = extract<63:56>(v11101)
  t901 = extract<55:48>(v11101)
  t902 = extract<47:40>(v11101)
  t903 = extract<39:32>(v11101)
  t904 = extract<31:24>(v11101)
  t905 = extract<23:16>(v11101)
  t906 = extract<15:8>(v11101)
  t907 = extract<63:56>(v11131)
  t908 = extract<55:48>(v11131)
  t909 = extract<47:40>(v11131)
  t910 = extract<39:32>(v11131)
  t911 = extract<31:24>(v11131)
  t912 = extract<23:16>(v11131)
  t913 = extract<15:8>(v11131)
  t914 = extract<63:56>(v11352)
  t915 = extract<55:48>(v11352)
  t916 = extract<47:40>(v11352)
  t917 = extract<39:32>(v11352)
  t918 = extract<31:24>(v11352)
  t919 = extract<23:16>(v11352)
  t920 = extract<15:8>(v11352)
  t921 = extract<63:56>(v11463)
  t922 = extract<55:48>(v11463)
  t923 = extract<47:40>(v11463)
  t924 = extract<39:32>(v11463)
  t925 = extract<31:24>(v11463)
  t926 = extract<23:16>(v11463)
  t927 = extract<15:8>(v11463)
  t928 = extract<63:56>(v11555)
  t929 = extract<55:48>(v11555)
  t930 = extract<47:40>(v11555)
  t931 = extract<39:32>(v11555)
  t932 = extract<31:24>(v11555)
  t933 = extract<23:16>(v11555)
  t934 = extract<15:8>(v11555)
  t935 = extract<31:0>(v11641)
  t936 = (extract<31:0>(v11641) + zext<?>(v11667))
  t937 = (v11673 - (v11657 + zext<?>(v11691)))
  t938 = extract<63:56>(v11776)
  t939 = extract<55:48>(v11776)
  t940 = extract<47:40>(v11776)
  t941 = extract<39:32>(v11776)
  t942 = extract<31:24>(v11776)
  t943 = extract<23:16>(v11776)
  t944 = extract<15:8>(v11776)
  t945 = extract<63:56>(v11789)
  t946 = extract<55:48>(v11789)
  t947 = extract<47:40>(v11789)
  t948 = extract<39:32>(v11789)
  t949 = extract<31:24>(v11789)
  t950 = extract<23:16>(v11789)
  t951 = extract<15:8>(v11789)
  t952 = extract<63:56>(v11498)
  t953 = extract<55:48>(v11498)
  t954 = extract<47:40>(v11498)
  t955 = extract<39:32>(v11498)
  t956 = extract<31:24>(v11498)
  t957 = extract<23:16>(v11498)
  t958 = extract<15:8>(v11498)
  t959 = extract<63:56>(v11594)
  t960 = extract<55:48>(v11594)
  t961 = extract<47:40>(v11594)
  t962 = extract<39:32>(v11594)
  t963 = extract<31:24>(v11594)
  t964 = extract<23:16>(v11594)
  t965 = extract<15:8>(v11594)
  t966 = extract<63:56>(v11746)
  t967 = extract<55:48>(v11746)
  t968 = extract<47:40>(v11746)
  t969 = extract<39:32>(v11746)
  t970 = extract<31:24>(v11746)
  t971 = extract<23:16>(v11746)
  t972 = extract<15:8>(v11746)
  t973 = ((0x1 | ((v10257 == 1) ? 0x1 : 0x0)) & (~(v8600) | ((v10257 == 1) ? 0x1 : 0x0)))
  t974 = zext<?>(v11851)
  t975 = extract<63:56>(v11868)
  t976 = extract<55:48>(v11868)
  t977 = extract<47:40>(v11868)
  t978 = extract<39:32>(v11868)
  t979 = extract<31:24>(v11868)
  t980 = extract<23:16>(v11868)
  t981 = extract<15:8>(v11868)
  t982 = extract<63:56>(v11899)
  t983 = extract<55:48>(v11899)
  t984 = extract<47:40>(v11899)
  t985 = extract<39:32>(v11899)
  t986 = extract<31:24>(v11899)
  t987 = extract<23:16>(v11899)
  t988 = extract<15:8>(v11899)
  t989 = (v11950 - v11944)
  t990 = (extract<31:0>(v11959) + zext<?>(v11968))
  t991 = extract<63:56>(v11942)
  t992 = extract<55:48>(v11942)
  t993 = extract<47:40>(v11942)
  t994 = extract<39:32>(v11942)
  t995 = extract<31:24>(v11942)
  t996 = extract<23:16>(v11942)
  t997 = extract<15:8>(v11942)
  t998 = extract<63:56>(v12164)
  t999 = extract<55:48>(v12164)
  t1000 = extract<47:40>(v12164)
  t1001 = extract<39:32>(v12164)
  t1002 = extract<31:24>(v12164)
  t1003 = extract<23:16>(v12164)
  t1004 = extract<15:8>(v12164)
  t1005 = extract<63:56>(v12207)
  t1006 = extract<55:48>(v12207)
  t1007 = extract<47:40>(v12207)
  t1008 = extract<39:32>(v12207)
  t1009 = extract<31:24>(v12207)
  t1010 = extract<23:16>(v12207)
  t1011 = extract<15:8>(v12207)
  t1012 = extract<63:56>(v12343)
  t1013 = extract<55:48>(v12343)
  t1014 = extract<47:40>(v12343)
  t1015 = extract<39:32>(v12343)
  t1016 = extract<31:24>(v12343)
  t1017 = extract<23:16>(v12343)
  t1018 = extract<15:8>(v12343)
  t1019 = extract<63:56>(v12606)
  t1020 = extract<55:48>(v12606)
  t1021 = extract<47:40>(v12606)
  t1022 = extract<39:32>(v12606)
  t1023 = extract<31:24>(v12606)
  t1024 = extract<23:16>(v12606)
  t1025 = extract<15:8>(v12606)
  t1026 = extract<63:56>(v12614)
  t1027 = extract<55:48>(v12614)
  t1028 = extract<47:40>(v12614)
  t1029 = extract<39:32>(v12614)
  t1030 = extract<31:24>(v12614)
  t1031 = extract<23:16>(v12614)
  t1032 = extract<15:8>(v12614)
  t1033 = extract<63:56>(v12646)
  t1034 = extract<55:48>(v12646)
  t1035 = extract<47:40>(v12646)
  t1036 = extract<39:32>(v12646)
  t1037 = extract<31:24>(v12646)
  t1038 = extract<23:16>(v12646)
  t1039 = extract<15:8>(v12646)
  t1040 = extract<63:56>(v12644)
  t1041 = extract<55:48>(v12644)
  t1042 = extract<47:40>(v12644)
  t1043 = extract<39:32>(v12644)
  t1044 = extract<31:24>(v12644)
  t1045 = extract<23:16>(v12644)
  t1046 = extract<15:8>(v12644)
  t1047 = extract<7:0>(v12792)
  t1048 = (0x2 * extract<7:0>(v12792))
  t1049 = (0x3 * extract<7:0>(v12792))
  t1050 = (0x4 * extract<7:0>(v12792))
  t1051 = (0x5 * extract<7:0>(v12792))
  t1052 = (0x6 * extract<7:0>(v12792))
  t1053 = (0x7 * extract<7:0>(v12792))
  t1054 = (0x8 * extract<7:0>(v12792))
  t1055 = (0x9 * extract<7:0>(v12792))
  t1056 = (0xa * extract<7:0>(v12792))
  t1057 = (0xb * extract<7:0>(v12792))
  t1058 = (0xc * extract<7:0>(v12792))
  t1059 = (0xd * extract<7:0>(v12792))
  t1060 = (0xe * extract<7:0>(v12792))
  t1061 = (0xf * extract<7:0>(v12792))
  t1062 = (0x10 * extract<7:0>(v12792))
  t1063 = (0x11 * extract<7:0>(v12792))
  t1064 = (0x12 * extract<7:0>(v12792))
  t1065 = (0x13 * extract<7:0>(v12792))
  t1066 = (0x14 * extract<7:0>(v12792))
  t1067 = (0x15 * extract<7:0>(v12792))
  t1068 = (0x16 * extract<7:0>(v12792))
  t1069 = (0x17 * extract<7:0>(v12792))
  t1070 = (0x18 * extract<7:0>(v12792))
  t1071 = (0x19 * extract<7:0>(v12792))
  t1072 = (0x1a * extract<7:0>(v12792))
  t1073 = (0x1b * extract<7:0>(v12792))
  t1074 = (0x1c * extract<7:0>(v12792))
  t1075 = (0x1d * extract<7:0>(v12792))
  t1076 = (0x1e * extract<7:0>(v12792))
  t1077 = (0x1f * extract<7:0>(v12792))
  t1078 = (0x20 * extract<7:0>(v12792))
  t1079 = (0x21 * extract<7:0>(v12792))
  t1080 = (0x22 * extract<7:0>(v12792))
  t1081 = (0x23 * extract<7:0>(v12792))
  t1082 = (0x24 * extract<7:0>(v12792))
  t1083 = (0x25 * extract<7:0>(v12792))
  t1084 = (0x26 * extract<7:0>(v12792))
  t1085 = (0x27 * extract<7:0>(v12792))
  t1086 = (0x28 * extract<7:0>(v12792))
  t1087 = (0x29 * extract<7:0>(v12792))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a9c1a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d834b2: mov rbp, rsp
    rbp = v2770;

    // 0x141d834bc: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141d834cb: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141d834d3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141d834ef: mov rcx, rsi
    rcx = v2805;

    // 0x141d834f2: mov r15, rsi
    r15 = v2805;

    // 0x141d834fc: sub rcx, rbx
    rcx = t1;

    // 0x141d834ff: add rcx, rax
    rcx = t2;

    // 0x141d8350c: add rsi, rcx
    rsi = t3;

    // 0x141d8351c: mov rdx, rcx
    rdx = v2861;

    // 0x141d8351f: mov r9, rcx
    r9 = v2861;

    // 0x141d83522: xor rdx, rax
    rdx = v2863;

    // 0x141d83529: mov rcx, rdx
    rcx = v2876;

    // 0x141d83530: mov rdi, rdx
    rdi = v2876;

    // 0x141d83547: mov r8, r9
    r8 = v2867;

    // 0x141d8354a: mov r14, r9
    r14 = v2867;

    // 0x141d8354d: xor r8, rdx
    r8 = v2912;

    // 0x141d83554: mov rcx, r8
    rcx = v2925;

    // 0x141d8355b: mov r9, r8
    r9 = v2925;

    // 0x141d83573: mov r11, rdi
    r11 = v2954;

    // 0x141d83597: mov rdx, r14
    rdx = v2916;

    // 0x141d8359e: xor rdx, rax
    rdx = v3006;

    // 0x141d835a5: mov rcx, rdx
    rcx = v3028;

    // 0x141d835ac: mov r8, rdx
    r8 = v3028;

    // 0x141d835e9: mov rdx, r14
    rdx = v2916;

    // 0x141d835ec: xor rdx, rax
    rdx = v3114;

    // 0x141d835f3: mov rcx, rdx
    rcx = v3125;

    // 0x141d835fa: mov r8, rdx
    r8 = v3125;

    // 0x141d83637: imul rsi, rcx
    rsi = v2853;

    // 0x141d8364d: mov r8, rcx
    r8 = v3241;

    // 0x141d83669: mov rdi, rcx
    rdi = v3273;

    // 0x141d83677: mov rax, r13
    rax = v3288;

    // 0x141d8367d: mov rcx, rax
    rcx = v3292;

    // 0x141d83680: sub rcx, rsi
    rcx = t4;

    // 0x141d83683: lea rdx, [rsi + rbx]
    rdx = t5;

    // 0x141d83687: imul rcx, rdi
    rcx = v3302;

    // 0x141d8369a: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141d836a5: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141d836ae: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141d836ba: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141d836bf: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141d836ce: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141d836dd: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d836ec: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141d836fb: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141d8371b: mov rdx, r9
    rdx = v3372;

    // 0x141d8371e: and rdx, rcx
    rdx = t6;

    // 0x141d83721: lea rsi, [r9 + 0x38f]
    rsi = t7;

    // 0x141d83728: and rsi, rcx
    rsi = t8;

    // 0x141d8372b: mov rcx, r9
    rcx = v3372;

    // 0x141d8372e: shr rcx, 0x26
    rcx = t9;

    // 0x141d83735: adc ecx, 0
    rcx = t10;

    // 0x141d83738: shl rcx, 0x26
    rcx = t11;

    // 0x141d8373c: or rcx, rsi
    rcx = t12;

    // 0x141d8376b: or r8, rsi
    r8 = v3559;

    // 0x141d8376e: mov rdx, r13
    rdx = v3288;

    // 0x141d83771: sub rdx, rcx
    rdx = t13;

    // 0x141d83774: imul rdx, r8
    rdx = v3581;

    // 0x141d83778: mov r14, r8
    r14 = v3572;

    // 0x141d83789: mov r8, rcx
    r8 = v3595;

    // 0x141d8378c: mov rdi, rcx
    rdi = v3595;

    // 0x141d83796: mov rcx, r8
    rcx = v3610;

    // 0x141d8379d: mov rdx, r8
    rdx = v3610;

    // 0x141d837b8: mov r8, rdi
    r8 = v3601;

    // 0x141d837bb: mov r9, rdi
    r9 = v3601;

    // 0x141d837c5: mov rcx, r8
    rcx = v3663;

    // 0x141d837cc: mov rdi, r8
    rdi = v3663;

    // 0x141d837f8: add r8, r15
    r8 = t14;

    // 0x141d837fb: add r8, rcx
    r8 = t15;

    // 0x141d83805: sub r8, rbx
    r8 = t16;

    // 0x141d8380b: mov r10, rdi
    r10 = v3699;

    // 0x141d8383e: mov rsi, r9
    rsi = v3654;

    // 0x141d83841: mov r15, r9
    r15 = v3654;

    // 0x141d8384f: mov rcx, rsi
    rcx = v3839;

    // 0x141d83856: mov r9, rsi
    r9 = v3839;

    // 0x141d8386a: mov r11, r10
    r11 = v3767;

    // 0x141d8389a: mov rsi, r15
    rsi = v3819;

    // 0x141d838a4: mov rcx, rsi
    rcx = v3948;

    // 0x141d838ab: mov r9, rsi
    r9 = v3948;

    // 0x141d838e9: mov rdi, rcx
    rdi = v4026;

    // 0x141d838f3: mov rcx, rax
    rcx = v3292;

    // 0x141d838f6: sub rcx, r8
    rcx = v4050;

    // 0x141d838f9: add r8, rbx
    r8 = v2818;

    // 0x141d83900: imul rcx, r14
    rcx = v4052;

    // 0x141d8392f: add r8, rcx
    r8 = v4128;

    // 0x141d83936: sub rax, r8
    rax = v3292;

    // 0x141d83939: add r8, rbx
    r8 = v2818;

    // 0x141d8393c: imul rax, r14
    rax = v4148;

    // 0x141d8394e: mov r8, rcx
    r8 = v4168;

    // 0x141d83951: mov rsi, rcx
    rsi = v4168;

    // 0x141d8395b: mov rcx, r8
    rcx = v4183;

    // 0x141d83962: mov rdx, r8
    rdx = v4183;

    // 0x141d8397d: mov r8, rsi
    r8 = v4174;

    // 0x141d83980: mov rax, rsi
    rax = v4174;

    // 0x141d8398a: mov rcx, r8
    rcx = v4236;

    // 0x141d83991: mov r9, r8
    r9 = v4236;

    // 0x141d839b7: mov r12, rbx
    r12 = v2818;

    // 0x141d839ba: mov r15, qword ptr [rbp - 0x108]
    r15 = v2805;

    // 0x141d839c1: sub r12, r15
    r12 = t17;

    // 0x141d83a07: mov rdx, rax
    rdx = v4227;

    // 0x141d83a0a: mov rdi, rax
    rdi = v4227;

    // 0x141d83a1b: mov rcx, rdx
    rcx = v4399;

    // 0x141d83a22: mov rax, rdx
    rax = v4399;

    // 0x141d83a61: mov rax, rdi
    rax = v4379;

    // 0x141d83a6b: mov rcx, rax
    rcx = v4503;

    // 0x141d83a72: mov rdi, rax
    rdi = v4503;

    // 0x141d83aa6: mov rax, rcx
    rax = v4583;

    // 0x141d83ac0: or rcx, qword ptr [rbp - 0x110]
    rcx = v4601;

    // 0x141d83aca: or rcx, rax
    rcx = v4639;

    // 0x141d83acd: lea rax, [rsi + r12]
    rax = t18;

    // 0x141d83ad1: imul rax, rcx
    rax = v4653;

    // 0x141d83ad8: mov rdx, r15
    rdx = v4298;

    // 0x141d83adb: sub rsi, r15
    rsi = t19;

    // 0x141d83ade: sub rsi, rax
    rsi = t20;

    // 0x141d83ae1: add r14, r15
    r14 = t21;

    // 0x141d83ae4: add r14, rax
    r14 = t22;

    // 0x141d83ae7: mov r8, qword ptr [rbp - 0x28]
    r8 = v3593;

    // 0x141d83aeb: imul rsi, r8
    rsi = v4677;

    // 0x141d83aef: add r14, rsi
    r14 = t23;

    // 0x141d83af2: sub r12, qword ptr [rbp - 0x40]
    r12 = t24;

    // 0x141d83b00: add rax, r12
    rax = t25;

    // 0x141d83b03: imul rax, rcx
    rax = v4725;

    // 0x141d83b07: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3733;

    // 0x141d83b0e: sub r9, r13
    r9 = t26;

    // 0x141d83b11: add r9, rax
    r9 = t27;

    // 0x141d83b1e: mov rdi, qword ptr [rbp - 8]
    rdi = v2807;

    // 0x141d83b25: sub rdx, r13
    rdx = t28;

    // 0x141d83b28: add rdx, rax
    rdx = t29;

    // 0x141d83b2b: imul r9, qword ptr [rbp - 0x20]
    r9 = v4747;

    // 0x141d83b30: sub rdx, r9
    rdx = t30;

    // 0x141d83b3d: add r12, rdx
    r12 = t31;

    // 0x141d83b40: add r9, r13
    r9 = t32;

    // 0x141d83b50: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3387;

    // 0x141d83b6b: imul rdx, rcx
    rdx = v4841;

    // 0x141d83b7e: imul rax, r8
    rax = v4863;

    // 0x141d83ba2: imul rbx, rcx
    rbx = v4918;

    // 0x141d83bac: imul rax, r8
    rax = v4938;

    // 0x141d83be1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3372;

    // 0x141d83be5: mov r8, rsi
    r8 = v4995;

    // 0x141d83be8: xor r8, rdi
    r8 = t33;

    // 0x141d83beb: imul r8, rdi
    r8 = t34;

    // 0x141d83bef: mov rcx, r8
    rcx = v5006;

    // 0x141d83bf2: shr rcx, 0x3c
    rcx = t35;

    // 0x141d83bf6: mov rdx, r8
    rdx = v5006;

    // 0x141d83bf9: shr rdx, 0x20
    rdx = t36;

    // 0x141d83bfd: shr rdx, cl
    rdx = t37;

    // 0x141d83c03: xor rdx, r8
    rdx = t38;

    // 0x141d83c06: imul rdx, rdi
    rdx = t39;

    // 0x141d83c14: mov rdi, rsi
    rdi = v4995;

    // 0x141d83c17: xor rdi, rax
    rdi = t40;

    // 0x141d83c1a: imul rdi, rax
    rdi = t41;

    // 0x141d83c1e: mov rcx, rdi
    rcx = v5065;

    // 0x141d83c21: shr rcx, 0x3c
    rcx = t42;

    // 0x141d83c25: mov r8, rdi
    r8 = v5065;

    // 0x141d83c28: shr r8, 0x20
    r8 = t43;

    // 0x141d83c2c: shr r8, cl
    r8 = t44;

    // 0x141d83c2f: xor r8, rdi
    r8 = t45;

    // 0x141d83c32: mov r13, r8
    r13 = v5094;

    // 0x141d83c3f: mov r8, rsi
    r8 = v4995;

    // 0x141d83c42: xor r8, rdi
    r8 = t46;

    // 0x141d83c45: imul r8, rdi
    r8 = t47;

    // 0x141d83c49: mov rcx, r8
    rcx = v5114;

    // 0x141d83c4c: shr rcx, 0x3c
    rcx = t48;

    // 0x141d83c50: mov rbx, r8
    rbx = v5114;

    // 0x141d83c53: shr rbx, 0x20
    rbx = t49;

    // 0x141d83c57: shr rbx, cl
    rbx = t50;

    // 0x141d83c5a: imul r13, rax
    r13 = t51;

    // 0x141d83c5e: xor rbx, r8
    rbx = t52;

    // 0x141d83c61: imul rbx, rdi
    rbx = t53;

    // 0x141d83c65: imul r12, qword ptr [rbp - 0x60]
    r12 = v4796;

    // 0x141d83c6a: xor r13, rdx
    r13 = t54;

    // 0x141d83c7b: add rdi, r13
    rdi = t55;

    // 0x141d83c7e: xor rbx, rdx
    rbx = t56;

    // 0x141d83ca9: sete al
    rax = t57;

    // 0x141d83cb6: mov r9, rsi
    r9 = v4995;

    // 0x141d83cb9: xor r9, r8
    r9 = t58;

    // 0x141d83cbc: imul r9, r8
    r9 = t59;

    // 0x141d83cc0: mov rcx, r9
    rcx = v5244;

    // 0x141d83cc3: shr rcx, 0x3c
    rcx = t60;

    // 0x141d83cc7: mov rbx, r9
    rbx = v5244;

    // 0x141d83cca: shr rbx, 0x20
    rbx = t61;

    // 0x141d83cce: shr rbx, cl
    rbx = t62;

    // 0x141d83cdf: xor rbx, r9
    rbx = t63;

    // 0x141d83ce2: imul rbx, r8
    rbx = t64;

    // 0x141d83ce6: xor rbx, rdx
    rbx = t65;

    // 0x141d83cf9: sete r8b
    r8 = t66;

    // 0x141d83d07: xor rsi, r9
    rsi = t67;

    // 0x141d83d0a: imul rsi, r9
    rsi = t68;

    // 0x141d83d0e: mov rcx, rsi
    rcx = v5332;

    // 0x141d83d11: shr rcx, 0x3c
    rcx = t69;

    // 0x141d83d15: mov rbx, rsi
    rbx = v5332;

    // 0x141d83d18: shr rbx, 0x20
    rbx = t70;

    // 0x141d83d1c: shr rbx, cl
    rbx = t71;

    // 0x141d83d1f: and eax, r8d
    rax = t72;

    // 0x141d83d22: xor rbx, rsi
    rbx = t73;

    // 0x141d83d25: imul rbx, r9
    rbx = t74;

    // 0x141d83d29: xor rbx, rdx
    rbx = t75;

    // 0x141d83d3c: sete r9b
    r9 = t76;

    // 0x141d83d4a: mov r11, qword ptr [rbp - 0x50]
    r11 = v2916;

    // 0x141d83d4e: xor r11, r8
    r11 = v5406;

    // 0x141d83d55: mov rcx, r11
    rcx = v5417;

    // 0x141d83d5c: mov rdx, r11
    rdx = v5417;

    // 0x141d83d74: and r9d, eax
    r9 = t77;

    // 0x141d83d8d: imul rdi, r9
    rdi = t78;

    // 0x141d83d91: mov rax, rdx
    rax = v5489;

    // 0x141d83d94: sub rax, rdi
    rax = t79;

    // 0x141d83da1: add r10, rax
    r10 = t80;

    // 0x141d83da4: imul r10, qword ptr [rbp - 0x88]
    r10 = v5523;

    // 0x141d83dac: add r10, rdi
    r10 = t81;

    // 0x141d83db9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3654;

    // 0x141d83dc4: mov rcx, rsi
    rcx = v5554;

    // 0x141d83dcb: mov rdi, rsi
    rdi = v5554;

    // 0x141d83de0: mov r11, rdi
    r11 = v5594;

    // 0x141d83df1: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4227;

    // 0x141d83dff: mov rcx, rsi
    rcx = v5625;

    // 0x141d83e06: mov rdi, rsi
    rdi = v5625;

    // 0x141d83e1b: mov r8, qword ptr [rbp - 8]
    r8 = v2807;

    // 0x141d83e22: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3273;

    // 0x141d83e36: sub rax, r10
    rax = t82;

    // 0x141d83e39: imul rax, rcx
    rax = v5698;

    // 0x141d83e3d: mov rsi, r11
    rsi = v5601;

    // 0x141d83e40: sub rsi, r10
    rsi = t83;

    // 0x141d83e52: add rdi, rsi
    rdi = t84;

    // 0x141d83e55: sub rsi, rax
    rsi = t85;

    // 0x141d83e62: add r8, rsi
    r8 = t86;

    // 0x141d83e65: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4349;

    // 0x141d83e6f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4026;

    // 0x141d83e89: mov r9, rsi
    r9 = v5805;

    // 0x141d83e97: sub rdi, rax
    rdi = t87;

    // 0x141d83e9a: sub rdi, r8
    rdi = v5829;

    // 0x141d83ea7: add rsi, rdi
    rsi = t88;

    // 0x141d83eae: lea rcx, [rax + r8]
    rcx = v5706;

    // 0x141d83eb6: add rcx, r10
    rcx = t89;

    // 0x141d83eb9: add rcx, rsi
    rcx = v5872;

    // 0x141d83ec6: sub r9, rcx
    r9 = t90;

    // 0x141d83ed3: mov rdi, r14
    rdi = v5229;

    // 0x141d83ed6: mov r15, r14
    r15 = v5229;

    // 0x141d83ed9: xor r15, r11
    r15 = v5898;

    // 0x141d83ee0: mov rcx, r15
    rcx = v5911;

    // 0x141d83ee7: mov r14, r15
    r14 = v5911;

    // 0x141d83efb: mov r13, rdi
    r13 = v5900;

    // 0x141d83efe: xor r13, r12
    r13 = v5940;

    // 0x141d83f05: mov rcx, r13
    rcx = v5951;

    // 0x141d83f0c: mov rbx, r13
    rbx = v5951;

    // 0x141d83f24: mov r11, qword ptr [rbp - 8]
    r11 = v2807;

    // 0x141d83f31: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3559;

    // 0x141d83f41: imul r9, rcx
    r9 = v5890;

    // 0x141d83f66: mov r15, rdi
    r15 = v5900;

    // 0x141d83f69: xor r15, r14
    r15 = v6071;

    // 0x141d83f70: mov rcx, r15
    rcx = v6082;

    // 0x141d83f77: mov r12, r15
    r12 = v6082;

    // 0x141d83fac: mov r12, rdi
    r12 = v5900;

    // 0x141d83faf: xor r12, r15
    r12 = v6155;

    // 0x141d83fb6: mov rcx, r12
    rcx = v6166;

    // 0x141d83fbd: mov r13, r12
    r13 = v6166;

    // 0x141d83fec: mov r12, rcx
    r12 = v6234;

    // 0x141d83ff9: mov r15, rdi
    r15 = v5900;

    // 0x141d83ffc: mov r11, rdi
    r11 = v5900;

    // 0x141d83fff: xor r15, r14
    r15 = v6243;

    // 0x141d84006: mov rcx, r15
    rcx = v6256;

    // 0x141d8400d: mov rdx, r15
    rdx = v6256;

    // 0x141d84028: mov rcx, rdx
    rcx = v6296;

    // 0x141d8402b: sub rcx, r10
    rcx = t91;

    // 0x141d8402e: sub rcx, rax
    rcx = t92;

    // 0x141d84031: sub rcx, r8
    rcx = v6324;

    // 0x141d84034: sub rcx, rsi
    rcx = v6332;

    // 0x141d84037: sub rcx, r9
    rcx = t93;

    // 0x141d84044: add rax, rcx
    rax = t94;

    // 0x141d84047: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3333;

    // 0x141d8404e: add r10, r14
    r10 = t95;

    // 0x141d84051: add r10, qword ptr [rbp - 0x30]
    r10 = t96;

    // 0x141d84055: add r10, rsi
    r10 = v6376;

    // 0x141d84058: add r10, r9
    r10 = t97;

    // 0x141d84065: add rcx, r10
    rcx = t98;

    // 0x141d84068: mov rdx, r12
    rdx = v6241;

    // 0x141d8406f: add rcx, rax
    rcx = v6402;

    // 0x141d84072: mov r15, rcx
    r15 = v6416;

    // 0x141d84083: mov r12, qword ptr [rbp - 8]
    r12 = v2807;

    // 0x141d8408a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3346;

    // 0x141d8408e: sub rcx, rax
    rcx = t99;

    // 0x141d8409b: add rsi, rcx
    rsi = t100;

    // 0x141d8409e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4601;

    // 0x141d840a2: or rcx, qword ptr [rbp - 0x130]
    rcx = v6468;

    // 0x141d840ad: mov r8, qword ptr [rbp - 0x70]
    r8 = v6028;

    // 0x141d840bb: or r8, qword ptr [rbp - 0xb0]
    r8 = v6497;

    // 0x141d840d6: or r8, rdx
    r8 = v6511;

    // 0x141d840e0: imul rsi, r8
    rsi = v6460;

    // 0x141d840e4: mov r13, r8
    r13 = v6528;

    // 0x141d840e7: add rcx, rsi
    rcx = t101;

    // 0x141d840f4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3374;

    // 0x141d840fb: and rax, r10
    rax = t102;

    // 0x141d840fe: add rax, rax
    rax = t103;

    // 0x141d8410b: lea rsi, [r10 + rdi]
    rsi = t104;

    // 0x141d8410f: mov r8, rsi
    r8 = v6581;

    // 0x141d84112: sub rsi, rax
    rsi = t105;

    // 0x141d8411f: and r8, rbx
    r8 = t106;

    // 0x141d84122: mov rax, r10
    rax = v6562;

    // 0x141d84125: shr rax, 0x26
    rax = t107;

    // 0x141d84129: mov r9, r10
    r9 = v6562;

    // 0x141d8412c: shr r9, 0x25
    r9 = t108;

    // 0x141d84130: and r9d, 0x857b49
    r9 = t109;

    // 0x141d8413a: adc eax, 0
    rax = t110;

    // 0x141d8413d: and rsi, rbx
    rsi = t111;

    // 0x141d84143: sbb eax, r9d
    rax = t112;

    // 0x141d84146: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2673;

    // 0x141d84154: add eax, 0x42bda4
    rax = t113;

    // 0x141d84159: shl rax, 0x26
    rax = t114;

    // 0x141d8415d: or rax, rsi
    rax = t115;

    // 0x141d84160: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3359;

    // 0x141d84167: sub rcx, rax
    rcx = t116;

    // 0x141d8416e: imul rcx, r13
    rcx = v6718;

    // 0x141d84172: add rcx, rax
    rcx = t117;

    // 0x141d84180: mov r8, qword ptr [rbp - 0x48]
    r8 = v3372;

    // 0x141d84184: sub r8, r11
    r8 = v6771;

    // 0x141d84187: mov cl, byte ptr [rbp - 0xc]
    rcx = t118;

    // 0x141d8418a: or cl, byte ptr [rbp - 0x80]
    rcx = t119;

    // 0x141d84193: or rcx, rdx
    rcx = v6410;

    // 0x141d8419a: add rcx, r11
    rcx = v6247;

    // 0x141d841a1: mov rcx, r10
    rcx = v6562;

    // 0x141d841a4: sub rcx, rax
    rcx = t120;

    // 0x141d841a7: imul rcx, r13
    rcx = v6831;

    // 0x141d841ab: add rcx, rax
    rcx = t121;

    // 0x141d841b5: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x141d841c2: add rax, qword ptr [rbp - 0x18]
    rax = v3654;

    // 0x141d841e1: add rdi, qword ptr [rbp - 0x108]
    rdi = t122;

    // 0x141d841e8: add rdi, rax
    rdi = t123;

    // 0x141d8420a: mov r15, r14
    r15 = v6366;

    // 0x141d84219: sub edx, edi
    rdx = t124;

    // 0x141d8421b: imul edx, dword ptr [rbp - 0x50]
    rdx = t125;

    // 0x141d8421f: add edx, edi
    rdx = t126;

    // 0x141d84224: sub r11d, edx
    r11 = t127;

    // 0x141d84227: imul r11d, ebx
    r11 = t127;

    // 0x141d8422b: add r11d, edx
    r11 = t128;

    // 0x141d84249: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3273;

    // 0x141d84277: add rsi, qword ptr [rbp - 0x40]
    rsi = t129;

    // 0x141d8429b: sub ecx, esi
    rcx = t130;

    // 0x141d8429d: imul ecx, ebx
    rcx = t130;

    // 0x141d842a0: add ecx, esi
    rcx = t131;

    // 0x141d842a6: shr rsi, 0x20
    rsi = t132;

    // 0x141d842ae: sub edx, esi
    rdx = t133;

    // 0x141d842b0: imul edx, ebx
    rdx = t133;

    // 0x141d842b3: add edx, esi
    rdx = t134;

    // 0x141d842b5: mov rax, rdx
    rax = v7181;

    // 0x141d842c2: sub edx, ecx
    rdx = t135;

    // 0x141d842d0: sub r10d, eax
    r10 = t136;

    // 0x141d842e6: sub edx, r11d
    rdx = t137;

    // 0x141d842e9: imul edx, r9d
    rdx = t137;

    // 0x141d842ed: add edx, r11d
    rdx = t138;

    // 0x141d842fa: sub r8d, edx
    r8 = t139;

    // 0x141d842fd: imul r8d, r12d
    r8 = t139;

    // 0x141d84301: add r8d, edx
    r8 = t140;

    // 0x141d8430b: shr rdi, 0x20
    rdi = t141;

    // 0x141d84314: sub eax, edi
    rax = t142;

    // 0x141d84316: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5460;

    // 0x141d8431a: imul eax, edx
    rax = t143;

    // 0x141d8431d: add eax, edi
    rax = t144;

    // 0x141d84323: sub r13d, eax
    r13 = t145;

    // 0x141d84326: imul r13d, dword ptr [rbp - 0x68]
    r13 = t145;

    // 0x141d8432b: add r13d, eax
    r13 = t146;

    // 0x141d84333: sub eax, r13d
    rax = t147;

    // 0x141d84336: imul eax, r9d
    rax = t147;

    // 0x141d8433a: add eax, r13d
    rax = t148;

    // 0x141d84343: sub r14d, eax
    r14 = t149;

    // 0x141d84346: imul r14d, r12d
    r14 = t149;

    // 0x141d8434a: add r14d, eax
    r14 = t150;

    // 0x141d84351: mov rax, qword ptr [rbp - 0x118]
    rax = v3400;

    // 0x141d8436f: imul eax, edx
    rax = t151;

    // 0x141d84372: mov rsi, rdx
    rsi = v7346;

    // 0x141d84375: add eax, ecx
    rax = t152;

    // 0x141d8437c: sub edx, eax
    rdx = t153;

    // 0x141d8437e: imul edx, r9d
    rdx = t153;

    // 0x141d84382: add edx, eax
    rdx = t154;

    // 0x141d84389: sub ebx, edx
    rbx = t155;

    // 0x141d8438b: imul ebx, r12d
    rbx = t155;

    // 0x141d8438f: add ebx, edx
    rbx = t156;

    // 0x141d8439f: imul eax, esi
    rax = t157;

    // 0x141d843a2: add eax, ecx
    rax = t158;

    // 0x141d843a9: sub ecx, eax
    rcx = t159;

    // 0x141d843ab: imul ecx, r9d
    rcx = t159;

    // 0x141d843af: add ecx, eax
    rcx = t160;

    // 0x141d843b7: sub r10d, ecx
    r10 = t161;

    // 0x141d843ba: imul r10d, r12d
    r10 = t161;

    // 0x141d843be: add r10d, ecx
    r10 = t162;

    // 0x141d843f0: imul rax, rsi
    rax = t163;

    // 0x141d843fe: add rdx, rax
    rdx = t164;

    // 0x141d84401: imul rdx, qword ptr [rbp - 0x88]
    rdx = v7669;

    // 0x141d84417: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6871;

    // 0x141d8441f: sub rsi, qword ptr [rbp - 0x100]
    rsi = v7696;

    // 0x141d84426: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5678;

    // 0x141d8442a: imul rsi, rcx
    rsi = v7700;

    // 0x141d84432: or rcx, qword ptr [rbp - 0x98]
    rcx = v7708;

    // 0x141d84439: sub rax, rdx
    rax = t165;

    // 0x141d84446: add rdx, rax
    rdx = t166;

    // 0x141d84449: imul rdx, rcx
    rdx = v7742;

    // 0x141d84451: sub rax, rdx
    rax = t167;

    // 0x141d8445e: add rdx, rax
    rdx = t168;

    // 0x141d84461: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5805;

    // 0x141d84473: sub rax, rdx
    rax = v7765;

    // 0x141d84480: add rsi, rax
    rsi = t169;

    // 0x141d84483: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6028;

    // 0x141d84487: imul rsi, rdx
    rsi = v7810;

    // 0x141d84492: sub rax, rsi
    rax = t170;

    // 0x141d8449f: add rcx, rax
    rcx = t171;

    // 0x141d844a7: sub eax, r8d
    rax = t172;

    // 0x141d844aa: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6410;

    // 0x141d844c0: sub eax, r14d
    rax = t173;

    // 0x141d844d3: sub r15d, ebx
    r15 = t174;

    // 0x141d844e0: sub r14d, r10d
    r14 = t175;

    // 0x141d84542: mov rax, qword ptr [rbp - 0x48]
    rax = v7134;

    // 0x141d84546: sub ebx, eax
    rbx = t176;

    // 0x141d84548: mov r10, qword ptr [rbp - 0x20]
    r10 = v7213;

    // 0x141d8454c: sub ebx, r10d
    rbx = t176;

    // 0x141d8454f: imul ebx, r12d
    rbx = t176;

    // 0x141d84557: sub r13d, eax
    r13 = t177;

    // 0x141d8455a: sub r13d, r10d
    r13 = t177;

    // 0x141d8455d: sub r13d, ebx
    r13 = t178;

    // 0x141d8456f: or r8, rdx
    r8 = v7818;

    // 0x141d84572: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6470;

    // 0x141d8457c: mov rax, qword ptr [rbp - 0x130]
    rax = v3241;

    // 0x141d8458e: or rdx, rdi
    rdx = v7783;

    // 0x141d84591: or rdx, r8
    rdx = v8118;

    // 0x141d8459e: imul rax, rdx
    rax = v8168;

    // 0x141d845af: imul r12, qword ptr [rbp - 0x128]
    r12 = v3387;

    // 0x141d845b7: mov r10, qword ptr [rbp - 0x120]
    r10 = v2673;

    // 0x141d845c5: mov r12, qword ptr [rbp - 0x158]
    r12 = v3413;

    // 0x141d845cc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7011;

    // 0x141d845d3: sub r12, rcx
    r12 = t179;

    // 0x141d845e0: add rax, r12
    rax = t180;

    // 0x141d845f0: imul rax, qword ptr [rbp - 0x78]
    rax = v8215;

    // 0x141d845f5: add r12, rax
    r12 = t181;

    // 0x141d845ff: mov r12, qword ptr [rbp - 0x138]
    r12 = v4227;

    // 0x141d84614: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x141d8461b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7710;

    // 0x141d8461f: add rax, rdi
    rax = v8266;

    // 0x141d8462d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6247;

    // 0x141d84637: sub rcx, r12
    rcx = v8290;

    // 0x141d84642: add rax, r12
    rax = v8268;

    // 0x141d84645: add r12, rdi
    r12 = v8266;

    // 0x141d84648: add rax, rcx
    rax = v8310;

    // 0x141d8464b: add r12, rcx
    r12 = v8318;

    // 0x141d84651: imul r12, r8
    r12 = v8342;

    // 0x141d84669: imul rax, rdx
    rax = v8373;

    // 0x141d8467a: imul rcx, qword ptr [rbp - 0x108]
    rcx = v2805;

    // 0x141d84689: mov rax, qword ptr [rbp - 0x160]
    rax = v3426;

    // 0x141d84690: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5216;

    // 0x141d84697: sub rax, rcx
    rax = t182;

    // 0x141d8469a: imul rax, qword ptr [rbp - 0x78]
    rax = v8408;

    // 0x141d8469f: add rax, rcx
    rax = t183;

    // 0x141d846af: add eax, dword ptr [rbp - 0xc8]
    rax = t140;

    // 0x141d846c2: add eax, dword ptr [rbp - 0xc]
    rax = t150;

    // 0x141d846cc: add r15d, dword ptr [rbp - 0x40]
    r15 = t156;

    // 0x141d846d7: add r14d, dword ptr [rbp - 0x28]
    r14 = t162;

    // 0x141d846ee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7944;

    // 0x141d8470a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7985;

    // 0x141d84722: mov rax, qword ptr [rbp - 0x48]
    rax = v7134;

    // 0x141d84726: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7213;

    // 0x141d8472a: add eax, ecx
    rax = t131;

    // 0x141d8472c: add eax, ebx
    rax = t184;

    // 0x141d8472e: add r13d, eax
    r13 = t184;

    // 0x141d8473c: mov rax, qword ptr [rbp - 0xf0]
    rax = v7181;

    // 0x141d84743: sub r11d, eax
    r11 = t185;

    // 0x141d84746: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7244;

    // 0x141d8474d: add eax, ecx
    rax = t134;

    // 0x141d8474f: sub r11d, ecx
    r11 = t185;

    // 0x141d84752: imul r11d, dword ptr [rbp - 8]
    r11 = t185;

    // 0x141d84757: add r11d, eax
    r11 = t186;

    // 0x141d8476b: imul rax, qword ptr [rbp - 0x50]
    rax = t187;

    // 0x141d84770: add rax, qword ptr [rbp - 0x118]
    rax = t188;

    // 0x141d84777: add rax, qword ptr [rbp - 0x68]
    rax = t189;

    // 0x141d8477b: add rax, qword ptr [rbp - 0x60]
    rax = t190;

    // 0x141d8477f: add rax, qword ptr [rbp - 0x88]
    rax = v8681;

    // 0x141d84786: add rax, qword ptr [rbp - 0xd8]
    rax = t191;

    // 0x141d8478d: add rax, qword ptr [rbp - 0xd0]
    rax = v8697;

    // 0x141d8479e: add rcx, rax
    rcx = t192;

    // 0x141d847a1: add rcx, qword ptr [rbp - 0x30]
    rcx = t193;

    // 0x141d847a5: mov r12, r10
    r12 = v8188;

    // 0x141d847af: pop rbp
    rbp = v2057;

    // 0x141086787: mov rbp, rsp
    rbp = v8746;

    // 0x141086791: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141086799: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1410867a1: mov r15, qword ptr [r12 + 0x1b0]
    r15 = t194;

    // 0x1410867b3: xor r9, r15
    r9 = t195;

    // 0x1410867c5: seta al
    rax = t196;

    // 0x1410867cf: mov rsi, rcx
    rsi = v8802;

    // 0x1410867d5: mov rdx, rsi
    rdx = v8806;

    // 0x1410867d8: sub rdx, r9
    rdx = t197;

    // 0x1410867e5: add rdi, rdx
    rdi = t198;

    // 0x1410867e8: imul rdi, rax
    rdi = t199;

    // 0x1410867ec: add r9, r8
    r9 = t200;

    // 0x1410867f9: xor rdx, r15
    rdx = t201;

    // 0x1410867fc: add rdx, qword ptr [r12 + 0xa8]
    rdx = t202;

    // 0x141086804: add r9, rdi
    r9 = t203;

    // 0x141086815: xor r9, r15
    r9 = t204;

    // 0x141086818: sub rsi, r9
    rsi = t205;

    // 0x141086825: add rdi, rsi
    rdi = t206;

    // 0x141086828: imul rdi, rax
    rdi = t207;

    // 0x141086833: add r9, r8
    r9 = t208;

    // 0x141086836: add r9, rdi
    r9 = t209;

    // 0x14108683d: sub rcx, rdx
    rcx = t210;

    // 0x14108684a: add rsi, rcx
    rsi = t211;

    // 0x14108684d: imul rsi, rax
    rsi = t212;

    // 0x141086851: add rsi, rdx
    rsi = t213;

    // 0x141086865: xor rcx, r15
    rcx = t214;

    // 0x141086875: add rdx, rcx
    rdx = t215;

    // 0x141086889: mov rdi, r10
    rdi = v8770;

    // 0x14108688c: xor rdi, rdx
    rdi = t216;

    // 0x14108688f: imul rdi, rdx
    rdi = t217;

    // 0x141086893: mov rcx, rdi
    rcx = v9041;

    // 0x141086896: shr rcx, 0x3c
    rcx = t218;

    // 0x14108689a: mov rsi, rdi
    rsi = v9041;

    // 0x14108689d: shr rsi, 0x20
    rsi = t219;

    // 0x1410868a1: shr rsi, cl
    rsi = t220;

    // 0x1410868a4: xor rsi, rdi
    rsi = t221;

    // 0x1410868b1: mov r9, r10
    r9 = v8770;

    // 0x1410868b4: xor r9, r8
    r9 = t222;

    // 0x1410868b7: imul r9, r8
    r9 = t223;

    // 0x1410868bb: mov rcx, r9
    rcx = v9088;

    // 0x1410868be: shr rcx, 0x3c
    rcx = t224;

    // 0x1410868c2: mov rdi, r9
    rdi = v9088;

    // 0x1410868c5: shr rdi, 0x20
    rdi = t225;

    // 0x1410868c9: shr rdi, cl
    rdi = t226;

    // 0x1410868cc: imul rsi, rdx
    rsi = t227;

    // 0x1410868d0: xor rdi, r9
    rdi = t228;

    // 0x1410868d3: imul rdi, r8
    rdi = t229;

    // 0x1410868d7: xor rdi, rsi
    rdi = t230;

    // 0x1410868e4: mov r9, r10
    r9 = v8770;

    // 0x1410868e7: mov r11, r10
    r11 = v8770;

    // 0x1410868ea: xor r9, r8
    r9 = t231;

    // 0x1410868ed: imul r9, r8
    r9 = t232;

    // 0x1410868f1: mov rcx, r9
    rcx = v9152;

    // 0x1410868f4: shr rcx, 0x3c
    rcx = t233;

    // 0x1410868f8: mov r10, r9
    r10 = v9152;

    // 0x1410868fb: shr r10, 0x20
    r10 = t234;

    // 0x1410868ff: shr r10, cl
    r10 = t235;

    // 0x14108690c: add rdx, rdi
    rdx = t236;

    // 0x14108690f: xor r10, r9
    r10 = t237;

    // 0x141086912: imul r10, r8
    r10 = t238;

    // 0x141086916: xor r10, rsi
    r10 = t239;

    // 0x141086923: xor r8, r10
    r8 = t240;

    // 0x141086930: mov r9, r11
    r9 = v9143;

    // 0x141086933: xor r9, rdi
    r9 = t241;

    // 0x141086936: imul r9, rdi
    r9 = t242;

    // 0x14108693a: mov rcx, r9
    rcx = v9229;

    // 0x14108693d: shr rcx, 0x3c
    rcx = t243;

    // 0x141086941: mov r10, r9
    r10 = v9229;

    // 0x141086944: shr r10, 0x20
    r10 = t244;

    // 0x141086948: shr r10, cl
    r10 = t245;

    // 0x14108694b: xor r10, r9
    r10 = t246;

    // 0x14108694e: imul r10, rdi
    r10 = t247;

    // 0x141086952: xor r10, rsi
    r10 = t248;

    // 0x14108695f: xor rcx, r10
    rcx = t249;

    // 0x141086964: or rcx, r8
    rcx = t250;

    // 0x141086967: sete dil
    rdi = t251;

    // 0x141086975: mov r9, r11
    r9 = v9143;

    // 0x141086978: mov rbx, r11
    rbx = v9143;

    // 0x14108697b: xor r9, r8
    r9 = t252;

    // 0x14108697e: imul r9, r8
    r9 = t253;

    // 0x141086982: mov rcx, r9
    rcx = v9314;

    // 0x141086985: shr rcx, 0x3c
    rcx = t254;

    // 0x141086989: mov r10, r9
    r10 = v9314;

    // 0x14108698c: shr r10, 0x20
    r10 = t255;

    // 0x141086990: shr r10, cl
    r10 = t256;

    // 0x141086993: xor r10, r9
    r10 = t257;

    // 0x141086996: imul r10, r8
    r10 = t258;

    // 0x14108699a: xor r10, rsi
    r10 = t259;

    // 0x1410869af: sete cl
    rcx = t260;

    // 0x1410869b2: and ecx, edi
    rcx = t261;

    // 0x1410869b4: mov r11, rcx
    r11 = v9376;

    // 0x1410869c8: mov rdi, rbx
    rdi = v9305;

    // 0x1410869cb: xor rdi, r8
    rdi = t262;

    // 0x1410869ce: imul rdi, r8
    rdi = t263;

    // 0x1410869d2: mov rcx, rdi
    rcx = v9407;

    // 0x1410869d5: shr rcx, 0x3c
    rcx = t264;

    // 0x1410869d9: mov rsi, rdi
    rsi = v9407;

    // 0x1410869dc: shr rsi, 0x20
    rsi = t265;

    // 0x1410869e0: shr rsi, cl
    rsi = t266;

    // 0x1410869e3: xor rsi, rdi
    rsi = t267;

    // 0x1410869f0: mov r10, rbx
    r10 = v9305;

    // 0x1410869f3: xor r10, r9
    r10 = t268;

    // 0x1410869f6: imul r10, r9
    r10 = t269;

    // 0x1410869fa: mov rcx, r10
    rcx = v9454;

    // 0x1410869fd: shr rcx, 0x3c
    rcx = t270;

    // 0x141086a01: mov rdi, r10
    rdi = v9454;

    // 0x141086a04: shr rdi, 0x20
    rdi = t271;

    // 0x141086a08: shr rdi, cl
    rdi = t272;

    // 0x141086a0b: imul rsi, r8
    rsi = t273;

    // 0x141086a0f: xor rdi, r10
    rdi = t274;

    // 0x141086a12: imul rdi, r9
    rdi = t275;

    // 0x141086a16: xor rsi, rdi
    rsi = t276;

    // 0x141086a23: mov r9, rbx
    r9 = v9305;

    // 0x141086a26: mov r14, rbx
    r14 = v9305;

    // 0x141086a29: xor r9, r8
    r9 = t277;

    // 0x141086a2c: imul r9, r8
    r9 = t278;

    // 0x141086a30: mov rcx, r9
    rcx = v9518;

    // 0x141086a33: shr rcx, 0x3c
    rcx = t279;

    // 0x141086a37: mov r10, r9
    r10 = v9518;

    // 0x141086a3a: shr r10, 0x20
    r10 = t280;

    // 0x141086a3e: shr r10, cl
    r10 = t281;

    // 0x141086a4b: xor rcx, rsi
    rcx = t282;

    // 0x141086a4e: xor r10, r9
    r10 = t283;

    // 0x141086a51: imul r10, r8
    r10 = t284;

    // 0x141086a55: xor r10, rdi
    r10 = t285;

    // 0x141086a62: xor r8, r10
    r8 = t286;

    // 0x141086a65: imul rdx, r11
    rdx = t287;

    // 0x141086a69: mov ebx, eax
    rbx = t288;

    // 0x141086a6b: and bl, r15b
    rbx = t289;

    // 0x141086a78: sub rsi, rdx
    rsi = t290;

    // 0x141086a7b: movzx r9d, bl
    r9 = t291;

    // 0x141086a83: imul rsi, r9
    rsi = t292;

    // 0x141086a87: or r8, rcx
    r8 = t293;

    // 0x141086a8a: sete bl
    rbx = t294;

    // 0x141086a97: mov r9, r14
    r9 = v9509;

    // 0x141086aa1: xor r9, r8
    r9 = t295;

    // 0x141086aa4: imul r9, r8
    r9 = t296;

    // 0x141086aa8: mov rcx, r9
    rcx = v9657;

    // 0x141086aab: shr rcx, 0x3c
    rcx = t297;

    // 0x141086aaf: mov r10, r9
    r10 = v9657;

    // 0x141086ab2: shr r10, 0x20
    r10 = t298;

    // 0x141086ab6: shr r10, cl
    r10 = t299;

    // 0x141086ab9: xor r10, r9
    r10 = t300;

    // 0x141086abc: imul r10, r8
    r10 = t301;

    // 0x141086ac0: and bl, al
    rbx = t302;

    // 0x141086ac2: xor r10, rdi
    r10 = t303;

    // 0x141086ad8: sete r8b
    r8 = t304;

    // 0x141086adc: movzx ecx, bl
    rcx = t305;

    // 0x141086adf: and r8d, ecx
    r8 = t306;

    // 0x141086ae2: mov rbx, r8
    rbx = v9730;

    // 0x141086af3: mov r9, r14
    r9 = v9509;

    // 0x141086af6: xor r9, r8
    r9 = t307;

    // 0x141086af9: imul r9, r8
    r9 = t308;

    // 0x141086afd: mov rcx, r9
    rcx = v9761;

    // 0x141086b00: shr rcx, 0x3c
    rcx = t309;

    // 0x141086b04: mov r10, r9
    r10 = v9761;

    // 0x141086b07: shr r10, 0x20
    r10 = t310;

    // 0x141086b0b: shr r10, cl
    r10 = t311;

    // 0x141086b0e: xor r10, r9
    r10 = t312;

    // 0x141086b11: imul r10, r8
    r10 = t313;

    // 0x141086b15: xor r10, rdi
    r10 = t314;

    // 0x141086b1f: add rsi, rdx
    rsi = t315;

    // 0x141086b22: mov rdi, r10
    rdi = v9801;

    // 0x141086b25: sub rdi, rsi
    rdi = t316;

    // 0x141086b3a: mov r9, rcx
    r9 = v9837;

    // 0x141086b3d: mov r11, rcx
    r11 = v9837;

    // 0x141086b47: mov rcx, r9
    rcx = v9852;

    // 0x141086b4e: mov rdx, r9
    rdx = v9852;

    // 0x141086b62: add r13, rdi
    r13 = t317;

    // 0x141086b76: mov r8, r11
    r8 = v9843;

    // 0x141086b80: mov rcx, r8
    rcx = v9913;

    // 0x141086b87: mov r9, r8
    r9 = v9913;

    // 0x141086bb2: mov r9, r11
    r9 = v9843;

    // 0x141086bbc: mov rcx, r9
    rcx = v9980;

    // 0x141086bc3: mov r10, r9
    r10 = v9980;

    // 0x141086be4: imul r13, rbx
    r13 = t318;

    // 0x141086beb: sete bl
    rbx = t319;

    // 0x141086bf8: mov r8, r11
    r8 = v9843;

    // 0x141086c02: mov rcx, r8
    rcx = v10060;

    // 0x141086c09: mov r9, r8
    r9 = v10060;

    // 0x141086c13: and bl, al
    rbx = t319;

    // 0x141086c39: mov r9, rcx
    r9 = v10130;

    // 0x141086c4a: mov rdi, r11
    rdi = v9843;

    // 0x141086c54: mov rcx, rdi
    rcx = v10161;

    // 0x141086c5b: mov r8, rdi
    r8 = v10161;

    // 0x141086c76: add r13, rsi
    r13 = t320;

    // 0x141086c79: mov rax, r8
    rax = v10201;

    // 0x141086c7c: sub rax, r13
    rax = t321;

    // 0x141086c89: add rcx, rax
    rcx = t322;

    // 0x141086c90: mov r10, rcx
    r10 = v10247;

    // 0x141086cb5: seta dl
    rdx = t323;

    // 0x141086cc2: mov rax, r11
    rax = v9843;

    // 0x141086ccc: mov rcx, rax
    rcx = v10301;

    // 0x141086cd3: mov rsi, rax
    rsi = v10301;

    // 0x141086cea: mov r9, r11
    r9 = v9843;

    // 0x141086cf4: mov rcx, r9
    rcx = v10348;

    // 0x141086cfb: mov rax, r9
    rax = v10348;

    // 0x141086d1d: mov r8, r11
    r8 = v9843;

    // 0x141086d27: mov rcx, r8
    rcx = v10410;

    // 0x141086d2e: mov r9, r8
    r9 = v10410;

    // 0x141086d5c: mov ebx, r15d
    rbx = t324;

    // 0x141086d5f: and bl, dl
    rbx = t325;

    // 0x141086d69: lea rsi, [r10 + r13]
    rsi = v10219;

    // 0x141086d7b: sub r8, rsi
    r8 = t326;

    // 0x141086d7e: movzx esi, bl
    rsi = t327;

    // 0x141086d85: imul r8, rsi
    r8 = t328;

    // 0x141086d89: mov r9, r8
    r9 = v10545;

    // 0x141086d9a: sete bl
    rbx = t329;

    // 0x141086da7: mov rdi, r11
    rdi = v9843;

    // 0x141086db1: mov rcx, rdi
    rcx = v10593;

    // 0x141086db8: mov r8, rdi
    r8 = v10593;

    // 0x141086dc9: and bl, dl
    rbx = t329;

    // 0x141086df0: mov r14, rsi
    r14 = v10673;

    // 0x141086e01: mov rdi, r11
    rdi = v9843;

    // 0x141086e0b: mov rcx, rdi
    rcx = v10704;

    // 0x141086e12: mov r8, rdi
    r8 = v10704;

    // 0x141086e26: sub r8, r13
    r8 = t330;

    // 0x141086e29: sub r8, r10
    r8 = v10751;

    // 0x141086e2c: sub r8, r9
    r8 = t331;

    // 0x141086e39: add rbx, r8
    rbx = t332;

    // 0x141086e46: mov r8, r11
    r8 = v9843;

    // 0x141086e50: mov rcx, r8
    rcx = v10796;

    // 0x141086e57: mov rsi, r8
    rsi = v10796;

    // 0x141086e6b: mov r10, r11
    r10 = v9843;

    // 0x141086e75: mov rcx, r10
    rcx = v10836;

    // 0x141086e7c: mov rax, r10
    rax = v10836;

    // 0x141086eae: mov r8, r11
    r8 = v9843;

    // 0x141086eb8: mov rcx, r8
    rcx = v10914;

    // 0x141086ebf: mov r9, r8
    r9 = v10914;

    // 0x141086ef5: mov rdi, r11
    rdi = v9843;

    // 0x141086ef8: mov r15, r11
    r15 = v9843;

    // 0x141086f09: mov rcx, rdi
    rcx = v11007;

    // 0x141086f10: mov r9, rdi
    r9 = v11007;

    // 0x141086f34: mov rdi, qword ptr [r12]
    rdi = v6424;

    // 0x141086f3f: mov r14, qword ptr [r12 + 8]
    r14 = v6552;

    // 0x141086f44: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6741;

    // 0x141086f4d: mov r10, qword ptr [r12 + 0x50]
    r10 = v6810;

    // 0x141086f52: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v8237;

    // 0x141086f5e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8354;

    // 0x141086f6d: mov r13, r12
    r13 = v8731;

    // 0x141086f70: mov r12, qword ptr [r12 + 0x150]
    r12 = v2403;

    // 0x141086f78: mov rcx, qword ptr [r13 + 0x170]
    rcx = v8420;

    // 0x141086f86: mov r9, qword ptr [r13 + 0x198]
    r9 = t333;

    // 0x141086f8d: mov rcx, qword ptr [r13 + 0x1a0]
    rcx = t334;

    // 0x141086fa5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8863;

    // 0x141086fb7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8932;

    // 0x141086fde: mov r8, r15
    r8 = v10987;

    // 0x141086fe8: mov rcx, r8
    rcx = v11206;

    // 0x141086fef: mov r15, r8
    r15 = v11206;

    // 0x141087003: mov rax, r15
    rax = v11246;

    // 0x141087006: sub rax, qword ptr [rbp - 0x78]
    rax = t335;

    // 0x14108700a: sub rax, qword ptr [rbp - 0x70]
    rax = v11255;

    // 0x14108700e: mov r8, qword ptr [rbp - 0x68]
    r8 = v10545;

    // 0x141087012: sub rax, r8
    rax = t336;

    // 0x141087015: sub rax, rbx
    rax = v11273;

    // 0x141087022: add rcx, rax
    rcx = t337;

    // 0x141087025: mov rax, qword ptr [rbp - 0x18]
    rax = v10507;

    // 0x141087029: add rax, rdi
    rax = t338;

    // 0x14108702c: add rax, r8
    rax = t339;

    // 0x14108702f: add rax, rbx
    rax = v11309;

    // 0x141087032: mov rdi, rax
    rdi = v11317;

    // 0x14108703f: add rax, rdi
    rax = t340;

    // 0x14108704a: add rax, rcx
    rax = v11329;

    // 0x141087051: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8772;

    // 0x141087058: xor cl, 0x4c
    rcx = t341;

    // 0x14108705b: add cl, 0x83
    rcx = t342;

    // 0x14108705e: mov r8, rsi
    r8 = v11163;

    // 0x141087064: sub r14, r8
    r14 = v11084;

    // 0x141087067: mov rax, qword ptr [rbp - 0x40]
    rax = v10130;

    // 0x14108706b: or rax, rdx
    rax = v11188;

    // 0x141087072: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9609;

    // 0x141087076: or rbx, qword ptr [rbp - 0x38]
    rbx = t343;

    // 0x14108707a: or rbx, qword ptr [rbp - 0x48]
    rbx = t344;

    // 0x14108707e: or rbx, rax
    rbx = v11438;

    // 0x141087081: or rbx, qword ptr [rbp - 0x30]
    rbx = v11445;

    // 0x141087085: imul r14, rbx
    r14 = t345;

    // 0x141087089: add r14, r8
    r14 = v11459;

    // 0x141087090: mov rax, qword ptr [rbp - 0xc8]
    rax = v9509;

    // 0x141087097: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11086;

    // 0x14108709b: sub rcx, rax
    rcx = t346;

    // 0x14108709e: imul rcx, rbx
    rcx = t347;

    // 0x1410870a2: add rcx, rax
    rcx = t348;

    // 0x1410870af: mov r11, r10
    r11 = v11099;

    // 0x1410870bc: mov rdi, r10
    rdi = v11099;

    // 0x1410870d3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8973;

    // 0x1410870da: mov r14, qword ptr [rbp - 0xe0]
    r14 = v9011;

    // 0x1410870e9: or rdi, rax
    rdi = v11519;

    // 0x1410870ef: imul r10, rbx
    r10 = t349;

    // 0x1410870f3: add r10, rdi
    r10 = t350;

    // 0x1410870f6: mov rax, rsi
    rax = v11163;

    // 0x1410870f9: or rax, r12
    rax = v11129;

    // 0x1410870fc: lea rdi, [rsi + r12]
    rdi = v11129;

    // 0x141087100: mov r11, rdi
    r11 = v11611;

    // 0x141087106: mov rdx, rsi
    rdx = v11163;

    // 0x14108710c: and r11, r8
    r11 = t351;

    // 0x14108710f: mov r14, r12
    r14 = v11129;

    // 0x141087112: shr r14, 0x28
    r14 = t352;

    // 0x14108711c: or eax, r14d
    rax = t353;

    // 0x141087122: adc esi, r14d
    rsi = t354;

    // 0x14108712b: sbb esi, eax
    rsi = t355;

    // 0x14108712d: shl rsi, 0x28
    rsi = t356;

    // 0x141087131: or rsi, rdi
    rsi = v11706;

    // 0x141087134: mov r11b, byte ptr [rbp - 0x18]
    r11 = t357;

    // 0x141087138: not r11b
    r11 = t358;

    // 0x14108713b: mov rax, qword ptr [rbp - 0x80]
    rax = v11101;

    // 0x14108713f: sub rax, rsi
    rax = t359;

    // 0x141087142: imul rax, rbx
    rax = t360;

    // 0x141087146: add rax, rsi
    rax = t361;

    // 0x141087149: mov r8, rax
    r8 = v11738;

    // 0x14108714c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11114;

    // 0x141087153: sub rdi, r9
    rdi = t362;

    // 0x141087156: mov dl, byte ptr [rbp - 1]
    rdx = t363;

    // 0x141087159: or r11b, dl
    r11 = t364;

    // 0x14108715c: mov rax, qword ptr [rbp - 0xb8]
    rax = v10649;

    // 0x14108716a: mov rax, qword ptr [rbp - 0x10]
    rax = v11352;

    // 0x141087172: mov rax, qword ptr [rbp - 0x20]
    rax = v11463;

    // 0x141087189: setne al
    rax = t365;

    // 0x14108718c: or al, dl
    rax = t366;

    // 0x14108718e: and al, r11b
    rax = t367;

    // 0x141087191: movzx eax, al
    rax = t368;

    // 0x141087194: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11188;

    // 0x141087198: or eax, ecx
    rax = t368;

    // 0x14108719a: imul rax, rdi
    rax = t369;

    // 0x14108719e: add rax, r9
    rax = t370;

    // 0x1410871a8: sub r12, rsi
    r12 = t371;

    // 0x1410871ab: imul r12, rbx
    r12 = t372;

    // 0x1410871af: add r12, rsi
    r12 = t373;

    // 0x1410871b9: mov rax, qword ptr [rbp - 0xa0]
    rax = v11131;

    // 0x1410871c0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11169;

    // 0x1410871c7: sub rax, rdx
    rax = v11918;

    // 0x1410871ca: imul rax, rbx
    rax = t374;

    // 0x1410871ce: add rax, rdx
    rax = v11930;

    // 0x1410871d1: mov rdi, rax
    rdi = v11934;

    // 0x1410871d9: lea rdx, [r9 + rax]
    rdx = t375;

    // 0x1410871e7: and rsi, rdx
    rsi = t376;

    // 0x1410871ea: mov rdx, r9
    rdx = v11144;

    // 0x1410871ed: shr rdx, 0x27
    rdx = t377;

    // 0x1410871f4: adc edx, 0
    rdx = t378;

    // 0x1410871fe: shl rdx, 0x27
    rdx = t379;

    // 0x141087202: or rdx, rsi
    rdx = t380;

    // 0x141087205: sub r9, rdx
    r9 = t381;

    // 0x141087208: mov r8, qword ptr [rbp - 0x48]
    r8 = v9730;

    // 0x14108720c: imul r9, r8
    r9 = t382;

    // 0x141087210: add r9, rdx
    r9 = t383;

    // 0x141087213: mov r14, qword ptr [rbp - 0xf8]
    r14 = v8768;

    // 0x14108721a: mov r11, qword ptr [rbp - 0x90]
    r11 = v11071;

    // 0x141087221: lea rdx, [r14 + r11]
    rdx = t384;

    // 0x141087225: mov rax, qword ptr [rbp - 0xa8]
    rax = v11146;

    // 0x14108722c: sub rax, rdx
    rax = t385;

    // 0x141087239: add rdi, rax
    rdi = t386;

    // 0x141087246: sub rax, r9
    rax = t387;

    // 0x141087249: mov rsi, rax
    rsi = v12058;

    // 0x14108724c: mov r10, qword ptr [rbp - 0x40]
    r10 = v10130;

    // 0x141087254: imul rdi, r8
    rdi = t388;

    // 0x141087258: add rdi, rdx
    rdi = t389;

    // 0x14108725b: sub rdx, r9
    rdx = t390;

    // 0x14108725e: add r9, rsi
    r9 = v12022;

    // 0x141087261: sub rdx, rsi
    rdx = v12086;

    // 0x141087264: sub rax, rsi
    rax = v12058;

    // 0x141087271: add rdx, rsi
    rdx = t391;

    // 0x141087274: add rdx, 0x2bc89
    rdx = t392;

    // 0x14108727b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10532;

    // 0x14108727f: imul rdx, rbx
    rdx = t393;

    // 0x141087283: add r9, rdx
    r9 = t394;

    // 0x141087286: sub rax, rdx
    rax = t395;

    // 0x141087289: mov r12, rcx
    r12 = v11855;

    // 0x141087290: add rax, r9
    rax = v12142;

    // 0x1410872a4: sub rax, rdi
    rax = t396;

    // 0x1410872a7: add rdi, rsi
    rdi = t397;

    // 0x1410872aa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11411;

    // 0x1410872b2: add rdi, rax
    rdi = v12193;

    // 0x1410872c6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9843;

    // 0x1410872d4: add rax, rdx
    rax = v12228;

    // 0x1410872de: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9801;

    // 0x1410872e5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10201;

    // 0x1410872ec: sub rcx, rdx
    rcx = t398;

    // 0x1410872f9: add rax, rcx
    rax = t399;

    // 0x141087300: sub r15, rdx
    r15 = t400;

    // 0x141087303: sub r15, rax
    r15 = v12287;

    // 0x141087310: add rcx, r15
    rcx = t401;

    // 0x141087313: add rdx, r11
    rdx = t402;

    // 0x14108731a: add rdx, rax
    rdx = v12313;

    // 0x141087327: add rax, rdx
    rax = t403;

    // 0x14108732a: add rax, rcx
    rax = v12335;

    // 0x14108733e: mov rax, qword ptr [rbp - 0xf0]
    rax = v9376;

    // 0x141087345: imul rcx, rax
    rcx = t404;

    // 0x141087353: imul rdx, rax
    rdx = t405;

    // 0x141087361: add rsi, rdx
    rsi = t406;

    // 0x141087364: imul rsi, qword ptr [rbp - 0x50]
    rsi = t407;

    // 0x141087369: sub rdx, rsi
    rdx = t408;

    // 0x141087376: add rdi, rdx
    rdi = t409;

    // 0x141087379: imul rdi, r8
    rdi = t410;

    // 0x14108737d: sub rdx, rdi
    rdx = t411;

    // 0x14108738a: lea r8, [rdx + rax]
    r8 = t412;

    // 0x141087392: sub rdx, r8
    rdx = v12412;

    // 0x14108739f: add r9, rdx
    r9 = t413;

    // 0x1410873a2: imul r9, rbx
    r9 = t414;

    // 0x1410873a6: sub rdx, r9
    rdx = t415;

    // 0x1410873b3: add r10, rdx
    r10 = t416;

    // 0x1410873bb: sub rdx, r10
    rdx = v12450;

    // 0x1410873be: add rdx, rax
    rdx = t417;

    // 0x1410873c5: add rcx, r14
    rcx = t418;

    // 0x1410873c8: add rcx, rsi
    rcx = t419;

    // 0x1410873cb: add rcx, rdi
    rcx = t420;

    // 0x1410873ce: add rcx, r8
    rcx = v12508;

    // 0x1410873d1: add rcx, r9
    rcx = t421;

    // 0x1410873d4: add rcx, r10
    rcx = v12524;

    // 0x1410873d7: add rcx, rdx
    rcx = v12532;

    // 0x1410873e4: add rax, rcx
    rax = t422;

    // 0x1410873e7: add rax, qword ptr [rbp - 0x10]
    rax = t423;

    // 0x1410873eb: mov r12, r13
    r12 = v11127;

    // 0x1410873f5: pop rbp
    rbp = v8741;

    // 0x1403bb92d: mov rsp, r12
    rsp = v12566;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11789;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11498;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11594;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6843;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11746;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11868;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8389;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11899;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11942;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12600;

    // 0x14014ff7b: mov rax, rcx
    rax = v12594;

    // 0x14014ff88: mov r10, rsi
    r10 = v12728;

    // 0x14014ff8b: imul r10, r8
    r10 = t424;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12736;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t425;

    // 0x14014ff96: mov rcx, r10
    rcx = v12736;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t426;

    // 0x14014ff9d: shr rbx, cl
    rbx = t427;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12650;

    // 0x14014ffa3: xor rbx, r10
    rbx = t428;

    // 0x14014ffa6: imul rbx, r8
    rbx = t429;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t430;

    // 0x14014ffad: shl rax, 0x30
    rax = t431;

    // 0x14014ffb1: or rax, r9
    rax = t432;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t433;

    // 0x14014ffc9: neg rcx
    rcx = t434;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t435;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t436;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t437;

    // 0x14014fff8: imul rdx, rbx
    rdx = t438;

    // 0x140150003: sub r9, rdx
    r9 = t439;

    // 0x140150006: mov rdx, rax
    rdx = v12792;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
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
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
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
    *(uint8_t*)0x7fff001fee97 = t454;
    *(uint8_t*)0x7fff001fee96 = t455;
    *(uint8_t*)0x7fff001fee95 = t456;
    *(uint8_t*)0x7fff001fee94 = t457;
    *(uint8_t*)0x7fff001fee93 = t458;
    *(uint8_t*)0x7fff001fee92 = t459;
    *(uint8_t*)0x7fff001fee91 = t460;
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
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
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
    *(uint8_t*)0x7fff001fee27 = t468;
    *(uint8_t*)0x7fff001fee26 = t469;
    *(uint8_t*)0x7fff001fee25 = t470;
    *(uint8_t*)0x7fff001fee24 = t471;
    *(uint8_t*)0x7fff001fee23 = t472;
    *(uint8_t*)0x7fff001fee22 = t473;
    *(uint8_t*)0x7fff001fee21 = t474;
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
    *(uint8_t*)0x7fff001fef2f = t475;
    *(uint8_t*)0x7fff001fef2e = t476;
    *(uint8_t*)0x7fff001fef2d = t477;
    *(uint8_t*)0x7fff001fef2c = t478;
    *(uint8_t*)0x7fff001fef2b = t479;
    *(uint8_t*)0x7fff001fef2a = t480;
    *(uint8_t*)0x7fff001fef29 = t481;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t482;
    *(uint8_t*)0x7fff001fef3e = t483;
    *(uint8_t*)0x7fff001fef3d = t484;
    *(uint8_t*)0x7fff001fef3c = t485;
    *(uint8_t*)0x7fff001fef3b = t486;
    *(uint8_t*)0x7fff001fef3a = t487;
    *(uint8_t*)0x7fff001fef39 = t488;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t489;
    *(uint8_t*)0x7fff001fef46 = t490;
    *(uint8_t*)0x7fff001fef45 = t491;
    *(uint8_t*)0x7fff001fef44 = t492;
    *(uint8_t*)0x7fff001fef43 = t493;
    *(uint8_t*)0x7fff001fef42 = t494;
    *(uint8_t*)0x7fff001fef41 = t495;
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
    *(uint8_t*)0x7fff001fef67 = t496;
    *(uint8_t*)0x7fff001fef66 = t497;
    *(uint8_t*)0x7fff001fef65 = t498;
    *(uint8_t*)0x7fff001fef64 = t499;
    *(uint8_t*)0x7fff001fef63 = t500;
    *(uint8_t*)0x7fff001fef62 = t501;
    *(uint8_t*)0x7fff001fef61 = t502;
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
    *(uint8_t*)0x7fff001fef97 = t503;
    *(uint8_t*)0x7fff001fef96 = t504;
    *(uint8_t*)0x7fff001fef95 = t505;
    *(uint8_t*)0x7fff001fef94 = t506;
    *(uint8_t*)0x7fff001fef93 = t507;
    *(uint8_t*)0x7fff001fef92 = t508;
    *(uint8_t*)0x7fff001fef91 = t509;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t510;
    *(uint8_t*)0x7fff001fef9e = t511;
    *(uint8_t*)0x7fff001fef9d = t512;
    *(uint8_t*)0x7fff001fef9c = t513;
    *(uint8_t*)0x7fff001fef9b = t514;
    *(uint8_t*)0x7fff001fef9a = t515;
    *(uint8_t*)0x7fff001fef99 = t516;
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
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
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

    // 0x14044bddd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a9c2b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a9c3c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d834b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t496;
    *(uint8_t*)0x7fff001fee36 = t497;
    *(uint8_t*)0x7fff001fee35 = t498;
    *(uint8_t*)0x7fff001fee34 = t499;
    *(uint8_t*)0x7fff001fee33 = t500;
    *(uint8_t*)0x7fff001fee32 = t501;
    *(uint8_t*)0x7fff001fee31 = t502;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d834c4: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x141d834f5: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t524;
    *(uint8_t*)0x7fff001fed2e = t525;
    *(uint8_t*)0x7fff001fed2d = t526;
    *(uint8_t*)0x7fff001fed2c = t527;
    *(uint8_t*)0x7fff001fed2b = t528;
    *(uint8_t*)0x7fff001fed2a = t529;
    *(uint8_t*)0x7fff001fed29 = t530;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x141d83582: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d8359a: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2916;

    // 0x141d835c0: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2976;

    // 0x141d835d0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d835d9: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x141d8361d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d83628: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x141d83630: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3202;

    // 0x141d83647: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8441d7b37a8f4a77;

    // 0x141d83650: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3241;

    // 0x141d83663: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8441d7b37a8f4a78;

    // 0x141d8366c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3273;

    // 0x141d8369e: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3333;

    // 0x141d836aa: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v3346;

    // 0x141d836b3: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t538;
    *(uint8_t*)0x7fff001fed6e = t539;
    *(uint8_t*)0x7fff001fed6d = t540;
    *(uint8_t*)0x7fff001fed6c = t541;
    *(uint8_t*)0x7fff001fed6b = t542;
    *(uint8_t*)0x7fff001fed6a = t543;
    *(uint8_t*)0x7fff001fed69 = t544;
    *(uint64_t*)0x7fff001fed68 = v3359;

    // 0x141d836c7: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t545;
    *(uint8_t*)0x7fff001fed76 = t546;
    *(uint8_t*)0x7fff001fed75 = t547;
    *(uint8_t*)0x7fff001fed74 = t548;
    *(uint8_t*)0x7fff001fed73 = t549;
    *(uint8_t*)0x7fff001fed72 = t550;
    *(uint8_t*)0x7fff001fed71 = t551;
    *(uint64_t*)0x7fff001fed70 = v3374;

    // 0x141d836d6: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v3387;

    // 0x141d836e5: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3400;

    // 0x141d836f4: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t552;
    *(uint8_t*)0x7fff001fecde = t553;
    *(uint8_t*)0x7fff001fecdd = t554;
    *(uint8_t*)0x7fff001fecdc = t555;
    *(uint8_t*)0x7fff001fecdb = t556;
    *(uint8_t*)0x7fff001fecda = t557;
    *(uint8_t*)0x7fff001fecd9 = t558;
    *(uint64_t*)0x7fff001fecd8 = v3413;

    // 0x141d83703: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t559;
    *(uint8_t*)0x7fff001fecd6 = t560;
    *(uint8_t*)0x7fff001fecd5 = t561;
    *(uint8_t*)0x7fff001fecd4 = t562;
    *(uint8_t*)0x7fff001fecd3 = t563;
    *(uint8_t*)0x7fff001fecd2 = t564;
    *(uint8_t*)0x7fff001fecd1 = t565;
    *(uint64_t*)0x7fff001fecd0 = v3426;

    // 0x141d8370a: mov dword ptr [rcx + rdx], esi
    *(uint32_t*)0x7fff001fecc0 = 0x6607f299;

    // 0x141d83717: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v3372;

    // 0x141d83732: cmp rsi, rdx
    *(bytes<0>*)<sym> = t573;

    // 0x141d83735: adc ecx, 0
    *(bytes<0>*)<sym> = t574;

    // 0x141d83749: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x25a5128e6458879d;

    // 0x141d8375c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x25a5128e6458879e;

    // 0x141d8375f: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x141d83767: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3559;

    // 0x141d837ea: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3705;

    // 0x141d837fe: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t575;
    *(uint8_t*)0x7fff001fed4e = t576;
    *(uint8_t*)0x7fff001fed4d = t577;
    *(uint8_t*)0x7fff001fed4c = t578;
    *(uint8_t*)0x7fff001fed4b = t579;
    *(uint8_t*)0x7fff001fed4a = t580;
    *(uint8_t*)0x7fff001fed49 = t581;
    *(uint64_t*)0x7fff001fed48 = v3733;

    // 0x141d8381c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x67333eedfc86c2d8;

    // 0x141d83823: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3793;

    // 0x141d8382e: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141d83844: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3654;

    // 0x141d8386d: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3767;

    // 0x141d83880: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3908;

    // 0x141d8388a: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141d838da: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141d838ec: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4026;

    // 0x141d838fc: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3593;

    // 0x141d83922: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6607f299;

    // 0x141d839b0: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141d839e4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x303160f36d4adbf4;

    // 0x141d839eb: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4349;

    // 0x141d839f6: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v4362;

    // 0x141d83a0d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x66;
    *(uint8_t*)0x7fff001fecfa = 0x7;
    *(uint8_t*)0x7fff001fecf9 = 0xf2;
    *(uint64_t*)0x7fff001fecf8 = v4227;

    // 0x141d83a36: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4272;

    // 0x141d83a49: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xad5c3c6a13b106e1;

    // 0x141d83a50: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141d83a95: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x79f62fb1de0f50f8;

    // 0x141d83a9c: mov dword ptr [rbp - 0xa0], r8d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141d83ab2: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4601;

    // 0x141d83ab9: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4614;

    // 0x141d83c6d: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t582;
    *(uint8_t*)0x7fff001fedf6 = t583;
    *(uint8_t*)0x7fff001fedf5 = t584;
    *(uint8_t*)0x7fff001fedf4 = t585;
    *(uint8_t*)0x7fff001fedf3 = t586;
    *(uint8_t*)0x7fff001fedf2 = t587;
    *(uint8_t*)0x7fff001fedf1 = t588;
    *(uint64_t*)0x7fff001fedf0 = v5162;

    // 0x141d83c8d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x141d83c9e: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5216;

    // 0x141d83cdb: mov qword ptr [rcx + r11], r14
    *(uint64_t*)0x7fff001fecc0 = v5229;

    // 0x141d83cf6: cmp rbx, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x141d83d1f: and eax, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x141d83d39: cmp rbx, rcx
    *(bytes<0>*)<sym> = t592;

    // 0x141d83d70: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fecc7 = 0x52;
    *(uint8_t*)0x7fff001fecc6 = 0x8;
    *(uint8_t*)0x7fff001fecc5 = 0x47;
    *(uint8_t*)0x7fff001fecc4 = 0x86;
    *(uint8_t*)0x7fff001fecc3 = 0xcd;
    *(uint8_t*)0x7fff001fecc2 = 0xe0;
    *(uint8_t*)0x7fff001fecc1 = 0x67;
    *(uint64_t*)0x7fff001fecc0 = v5035;

    // 0x141d83d74: and r9d, eax
    *(bytes<0>*)<sym> = t593;

    // 0x141d83d77: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t594;
    *(uint8_t*)0x7fff001fede6 = t595;
    *(uint8_t*)0x7fff001fede5 = t596;
    *(uint8_t*)0x7fff001fede4 = t597;
    *(uint8_t*)0x7fff001fede3 = t598;
    *(uint8_t*)0x7fff001fede2 = t599;
    *(uint8_t*)0x7fff001fede1 = t600;
    *(uint64_t*)0x7fff001fede0 = v5460;

    // 0x141d83d86: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x5a;
    *(uint8_t*)0x7fff001fecee = 0x1a;
    *(uint8_t*)0x7fff001feced = 0x2c;
    *(uint8_t*)0x7fff001fecec = 0x3b;
    *(uint8_t*)0x7fff001feceb = 0x4e;
    *(uint8_t*)0x7fff001fecea = 0x2f;
    *(uint8_t*)0x7fff001fece9 = 0x33;
    *(uint64_t*)0x7fff001fece8 = v5489;

    // 0x141d83de3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5594;

    // 0x141d83e28: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5678;

    // 0x141d83e78: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5778;

    // 0x141d83e8c: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5805;

    // 0x141d83eb2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t601;
    *(uint8_t*)0x7fff001fee06 = t602;
    *(uint8_t*)0x7fff001fee05 = t603;
    *(uint8_t*)0x7fff001fee04 = t604;
    *(uint8_t*)0x7fff001fee03 = t605;
    *(uint8_t*)0x7fff001fee02 = t606;
    *(uint8_t*)0x7fff001fee01 = t607;
    *(uint64_t*)0x7fff001fee00 = v5859;

    // 0x141d83f3d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6028;

    // 0x141d83f55: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9ee2e7d51094d292;

    // 0x141d83f9b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x22b09ce4b5769719;

    // 0x141d83fdb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9f93713dc69be00b;

    // 0x141d84021: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x33;
    *(uint8_t*)0x7fff001fecf6 = 0xd5;
    *(uint8_t*)0x7fff001fecf5 = 0x6b;
    *(uint8_t*)0x7fff001fecf4 = 0x36;
    *(uint8_t*)0x7fff001fecf3 = 0x85;
    *(uint8_t*)0x7fff001fecf2 = 0x33;
    *(uint8_t*)0x7fff001fecf1 = 0x87;
    *(uint64_t*)0x7fff001fecf0 = v6296;

    // 0x141d84075: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t608;
    *(uint8_t*)0x7fff001fee06 = t609;
    *(uint8_t*)0x7fff001fee05 = t610;
    *(uint8_t*)0x7fff001fee04 = t611;
    *(uint8_t*)0x7fff001fee03 = t612;
    *(uint8_t*)0x7fff001fee02 = t613;
    *(uint8_t*)0x7fff001fee01 = t614;
    *(uint64_t*)0x7fff001fee00 = v6416;

    // 0x141d840a9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6470;

    // 0x141d840d9: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6410;

    // 0x141d84130: and r9d, 0x857b49
    *(bytes<0>*)<sym> = t615;

    // 0x141d84137: cmp r8, rdi
    *(bytes<0>*)<sym> = t616;

    // 0x141d8413a: adc eax, 0
    *(bytes<0>*)<sym> = t617;

    // 0x141d84140: cmp r8, rsi
    *(bytes<0>*)<sym> = t618;

    // 0x141d84143: sbb eax, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x141d8414d: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v6424;

    // 0x141d84150: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v6552;

    // 0x141d84154: add eax, 0x42bda4
    *(bytes<0>*)<sym> = t634;

    // 0x141d8416a: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v6550;

    // 0x141d84175: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t635;
    *(uint8_t*)0x7fff001fee76 = t636;
    *(uint8_t*)0x7fff001fee75 = t637;
    *(uint8_t*)0x7fff001fee74 = t638;
    *(uint8_t*)0x7fff001fee73 = t639;
    *(uint8_t*)0x7fff001fee72 = t640;
    *(uint8_t*)0x7fff001fee71 = t641;
    *(uint64_t*)0x7fff001fee70 = v6741;

    // 0x141d84179: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6247;

    // 0x141d8419d: mov qword ptr [rdi + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v6810;

    // 0x141d841ae: mov qword ptr [rdi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t642;
    *(uint8_t*)0x7fff001feece = t643;
    *(uint8_t*)0x7fff001feecd = t644;
    *(uint8_t*)0x7fff001feecc = t645;
    *(uint8_t*)0x7fff001feecb = t646;
    *(uint8_t*)0x7fff001feeca = t647;
    *(uint8_t*)0x7fff001feec9 = t648;
    *(uint64_t*)0x7fff001feec8 = v6843;

    // 0x141d841c6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6871;

    // 0x141d841fa: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x141d84219: sub edx, edi
    *(bytes<0>*)<sym> = t649;

    // 0x141d8421b: imul edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t650;

    // 0x141d8421f: add edx, edi
    *(bytes<0>*)<sym> = t651;

    // 0x141d84224: sub r11d, edx
    *(bytes<0>*)<sym> = t652;

    // 0x141d8422b: add r11d, edx
    *(bytes<0>*)<sym> = t653;

    // 0x141d8423b: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v7011;

    // 0x141d8429b: sub ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x141d842a0: add ecx, esi
    *(bytes<0>*)<sym> = t655;

    // 0x141d842a2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t656;
    *(uint8_t*)0x7fff001fedee = t657;
    *(uint8_t*)0x7fff001feded = t658;
    *(uint8_t*)0x7fff001fedec = t659;
    *(uint8_t*)0x7fff001fedeb = t660;
    *(uint8_t*)0x7fff001fedea = t661;
    *(uint8_t*)0x7fff001fede9 = t662;
    *(uint64_t*)0x7fff001fede8 = v7134;

    // 0x141d842ae: sub edx, esi
    *(bytes<0>*)<sym> = t663;

    // 0x141d842b3: add edx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x141d842b8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t665;
    *(uint8_t*)0x7fff001fed46 = t666;
    *(uint8_t*)0x7fff001fed45 = t667;
    *(uint8_t*)0x7fff001fed44 = t668;
    *(uint8_t*)0x7fff001fed43 = t669;
    *(uint8_t*)0x7fff001fed42 = t670;
    *(uint8_t*)0x7fff001fed41 = t671;
    *(uint64_t*)0x7fff001fed40 = v7181;

    // 0x141d842c2: sub edx, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x141d842c8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7213;

    // 0x141d842d0: sub r10d, eax
    *(bytes<0>*)<sym> = t673;

    // 0x141d842d7: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v7244;

    // 0x141d842e6: sub edx, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x141d842ed: add edx, r11d
    *(bytes<0>*)<sym> = t675;

    // 0x141d842fa: sub r8d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x141d84301: add r8d, edx
    *(bytes<0>*)<sym> = t677;

    // 0x141d84304: mov dword ptr [rbp - 0xc8], r8d
    *(uint8_t*)0x7fff001fed6b = t678;
    *(uint8_t*)0x7fff001fed6a = t679;
    *(uint8_t*)0x7fff001fed69 = t680;
    *(uint32_t*)0x7fff001fed68 = v7312;

    // 0x141d84314: sub eax, edi
    *(bytes<0>*)<sym> = t681;

    // 0x141d8431a: imul eax, edx
    *(bytes<0>*)<sym> = t682;

    // 0x141d8431d: add eax, edi
    *(bytes<0>*)<sym> = t683;

    // 0x141d84323: sub r13d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x141d8432b: add r13d, eax
    *(bytes<0>*)<sym> = t685;

    // 0x141d84333: sub eax, r13d
    *(bytes<0>*)<sym> = t686;

    // 0x141d8433a: add eax, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x141d84343: sub r14d, eax
    *(bytes<0>*)<sym> = t688;

    // 0x141d8434a: add r14d, eax
    *(bytes<0>*)<sym> = t689;

    // 0x141d8434d: mov dword ptr [rbp - 0xc], r14d
    *(uint8_t*)0x7fff001fee27 = t690;
    *(uint8_t*)0x7fff001fee26 = t691;
    *(uint8_t*)0x7fff001fee25 = t692;
    *(uint8_t*)0x7fff001fee24 = t693;
    *(uint32_t*)0x7fff001fee24 = v7430;

    // 0x141d8436f: imul eax, edx
    *(bytes<0>*)<sym> = t694;

    // 0x141d84375: add eax, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x141d8437c: sub edx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x141d84382: add edx, eax
    *(bytes<0>*)<sym> = t697;

    // 0x141d84389: sub ebx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x141d8438f: add ebx, edx
    *(bytes<0>*)<sym> = t699;

    // 0x141d84391: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = t700;
    *(uint8_t*)0x7fff001fedf2 = t701;
    *(uint8_t*)0x7fff001fedf1 = t702;
    *(uint32_t*)0x7fff001fedf0 = v7531;

    // 0x141d8439f: imul eax, esi
    *(bytes<0>*)<sym> = t703;

    // 0x141d843a2: add eax, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x141d843a9: sub ecx, eax
    *(bytes<0>*)<sym> = t705;

    // 0x141d843af: add ecx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x141d843b7: sub r10d, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x141d843be: add r10d, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x141d843c1: mov dword ptr [rbp - 0x28], r10d
    *(uint8_t*)0x7fff001fee0b = t709;
    *(uint8_t*)0x7fff001fee0a = t710;
    *(uint8_t*)0x7fff001fee09 = t711;
    *(uint32_t*)0x7fff001fee08 = v7617;

    // 0x141d84409: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t712;
    *(uint8_t*)0x7fff001fedce = t713;
    *(uint8_t*)0x7fff001fedcd = t714;
    *(uint8_t*)0x7fff001fedcc = t715;
    *(uint8_t*)0x7fff001fedcb = t716;
    *(uint8_t*)0x7fff001fedca = t717;
    *(uint8_t*)0x7fff001fedc9 = t718;
    *(uint64_t*)0x7fff001fedc8 = v7677;

    // 0x141d8442e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7710;

    // 0x141d8444d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t719;
    *(uint8_t*)0x7fff001fedd6 = t720;
    *(uint8_t*)0x7fff001fedd5 = t721;
    *(uint8_t*)0x7fff001fedd4 = t722;
    *(uint8_t*)0x7fff001fedd3 = t723;
    *(uint8_t*)0x7fff001fedd2 = t724;
    *(uint8_t*)0x7fff001fedd1 = t725;
    *(uint64_t*)0x7fff001fedd0 = v7750;

    // 0x141d8446c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7785;

    // 0x141d8448b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t726;
    *(uint8_t*)0x7fff001fed5e = t727;
    *(uint8_t*)0x7fff001fed5d = t728;
    *(uint8_t*)0x7fff001fed5c = t729;
    *(uint8_t*)0x7fff001fed5b = t730;
    *(uint8_t*)0x7fff001fed5a = t731;
    *(uint8_t*)0x7fff001fed59 = t732;
    *(uint64_t*)0x7fff001fed58 = v7820;

    // 0x141d844a7: sub eax, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x141d844b5: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141d844c0: sub eax, r14d
    *(bytes<0>*)<sym> = t734;

    // 0x141d844c7: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141d844d3: sub r15d, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x141d844e0: sub r14d, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x141d844ea: mov dword ptr [rbp - 0xa8], r9d
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x141d84503: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7944;

    // 0x141d84525: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v7985;

    // 0x141d8452c: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7290;

    // 0x141d84546: sub ebx, eax
    *(bytes<0>*)<sym> = t737;

    // 0x141d84557: sub r13d, eax
    *(bytes<0>*)<sym> = t738;

    // 0x141d8455d: sub r13d, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x141d84568: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8103;

    // 0x141d845be: mov qword ptr [r10 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8184;

    // 0x141d845f8: mov qword ptr [r10 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t740;
    *(uint8_t*)0x7fff001fef2e = t741;
    *(uint8_t*)0x7fff001fef2d = t742;
    *(uint8_t*)0x7fff001fef2c = t743;
    *(uint8_t*)0x7fff001fef2b = t744;
    *(uint8_t*)0x7fff001fef2a = t745;
    *(uint8_t*)0x7fff001fef29 = t746;
    *(uint64_t*)0x7fff001fef28 = v8237;

    // 0x141d84658: mov qword ptr [r10 + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v8354;

    // 0x141d84682: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v8389;

    // 0x141d846a2: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t754;
    *(uint8_t*)0x7fff001fefb6 = t755;
    *(uint8_t*)0x7fff001fefb5 = t756;
    *(uint8_t*)0x7fff001fefb4 = t757;
    *(uint8_t*)0x7fff001fefb3 = t758;
    *(uint8_t*)0x7fff001fefb2 = t759;
    *(uint8_t*)0x7fff001fefb1 = t760;
    *(uint64_t*)0x7fff001fefb0 = v8420;

    // 0x141d846b5: mov dword ptr [r10 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t678;
    *(uint8_t*)0x7fff001fefda = t679;
    *(uint8_t*)0x7fff001fefd9 = t680;
    *(uint32_t*)0x7fff001fefd8 = v7312;

    // 0x141d846c5: mov dword ptr [r10 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t690;
    *(uint8_t*)0x7fff001fefde = t691;
    *(uint8_t*)0x7fff001fefdd = t692;
    *(uint8_t*)0x7fff001fefdc = t693;
    *(uint32_t*)0x7fff001fefdc = v7430;

    // 0x141d846d0: mov dword ptr [r10 + 0x1a0], r15d
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint32_t*)0x7fff001fefe0 = v7531;

    // 0x141d846db: mov dword ptr [r10 + 0x1a4], r14d
    *(uint8_t*)0x7fff001fefe7 = t709;
    *(uint8_t*)0x7fff001fefe6 = t710;
    *(uint8_t*)0x7fff001fefe5 = t711;
    *(uint8_t*)0x7fff001fefe4 = t761;
    *(uint32_t*)0x7fff001fefe4 = v7617;

    // 0x141d846fd: mov dword ptr [r10 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0x9e735ae9;

    // 0x141d8471b: mov dword ptr [r10 + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0x34a48041;

    // 0x141d8472c: add eax, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x141d84731: mov dword ptr [r10 + 0x1b0], r13d
    *(uint8_t*)0x7fff001feff3 = t763;
    *(uint8_t*)0x7fff001feff2 = t764;
    *(uint8_t*)0x7fff001feff1 = t765;
    *(uint32_t*)0x7fff001feff0 = v8579;

    // 0x141d84743: sub r11d, eax
    *(bytes<0>*)<sym> = t766;

    // 0x141d84757: add r11d, eax
    *(bytes<0>*)<sym> = t767;

    // 0x141d8475a: mov dword ptr [r10 + 0x1b4], r11d
    *(uint8_t*)0x7fff001feff7 = t768;
    *(uint8_t*)0x7fff001feff6 = t769;
    *(uint8_t*)0x7fff001feff5 = t770;
    *(uint8_t*)0x7fff001feff4 = t771;
    *(uint32_t*)0x7fff001feff4 = v8643;

    // 0x141086786: push rbp
    *(uint8_t*)0x7fff001fee37 = t772;
    *(uint8_t*)0x7fff001fee36 = t773;
    *(uint8_t*)0x7fff001fee35 = t774;
    *(uint8_t*)0x7fff001fee34 = t775;
    *(uint8_t*)0x7fff001fee33 = t776;
    *(uint8_t*)0x7fff001fee32 = t777;
    *(uint8_t*)0x7fff001fee31 = t778;
    *(uint64_t*)0x7fff001fee30 = v8741;

    // 0x1410867c2: cmp r15, rcx
    *(bytes<0>*)<sym> = t779;

    // 0x141086807: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t780;
    *(uint8_t*)0x7fff001fee26 = t781;
    *(uint8_t*)0x7fff001fee25 = t782;
    *(uint8_t*)0x7fff001fee24 = t783;
    *(uint8_t*)0x7fff001fee23 = t784;
    *(uint8_t*)0x7fff001fee22 = t785;
    *(uint8_t*)0x7fff001fee21 = t786;
    *(uint64_t*)0x7fff001fee20 = v8863;

    // 0x14108682c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v8768;

    // 0x141086839: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t787;
    *(uint8_t*)0x7fff001fee0e = t788;
    *(uint8_t*)0x7fff001fee0d = t789;
    *(uint8_t*)0x7fff001fee0c = t790;
    *(uint8_t*)0x7fff001fee0b = t791;
    *(uint8_t*)0x7fff001fee0a = t792;
    *(uint8_t*)0x7fff001fee09 = t793;
    *(uint64_t*)0x7fff001fee08 = v8932;

    // 0x141086854: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t794;
    *(uint8_t*)0x7fff001fed4e = t795;
    *(uint8_t*)0x7fff001fed4d = t796;
    *(uint8_t*)0x7fff001fed4c = t797;
    *(uint8_t*)0x7fff001fed4b = t798;
    *(uint8_t*)0x7fff001fed4a = t799;
    *(uint8_t*)0x7fff001fed49 = t800;
    *(uint64_t*)0x7fff001fed48 = v8973;

    // 0x141086878: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t801;
    *(uint8_t*)0x7fff001fed56 = t802;
    *(uint8_t*)0x7fff001fed55 = t803;
    *(uint8_t*)0x7fff001fed54 = t804;
    *(uint8_t*)0x7fff001fed53 = t805;
    *(uint8_t*)0x7fff001fed52 = t806;
    *(uint8_t*)0x7fff001fed51 = t807;
    *(uint64_t*)0x7fff001fed50 = v9011;

    // 0x1410869a7: cmp r10, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x1410869b2: and ecx, edi
    *(bytes<0>*)<sym> = t809;

    // 0x1410869b7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t810;
    *(uint8_t*)0x7fff001fed46 = t811;
    *(uint8_t*)0x7fff001fed45 = t812;
    *(uint8_t*)0x7fff001fed44 = t813;
    *(uint8_t*)0x7fff001fed43 = t814;
    *(uint8_t*)0x7fff001fed42 = t815;
    *(uint8_t*)0x7fff001fed41 = t816;
    *(uint64_t*)0x7fff001fed40 = v9376;

    // 0x141086a69: mov ebx, eax
    *(bytes<0>*)<sym> = t817;

    // 0x141086a7b: movzx r9d, bl
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x141086a7f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t820;
    *(uint8_t*)0x7fff001fede6 = t821;
    *(uint8_t*)0x7fff001fede5 = t822;
    *(uint8_t*)0x7fff001fede4 = t823;
    *(uint8_t*)0x7fff001fede3 = t824;
    *(uint8_t*)0x7fff001fede2 = t825;
    *(uint8_t*)0x7fff001fede1 = t826;
    *(uint64_t*)0x7fff001fede0 = v9609;

    // 0x141086a9a: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t827;
    *(uint8_t*)0x7fff001fed6e = t828;
    *(uint8_t*)0x7fff001fed6d = t829;
    *(uint8_t*)0x7fff001fed6c = t830;
    *(uint8_t*)0x7fff001fed6b = t831;
    *(uint8_t*)0x7fff001fed6a = t832;
    *(uint8_t*)0x7fff001fed69 = t833;
    *(uint64_t*)0x7fff001fed68 = v9509;

    // 0x141086acf: cmp r10, rcx
    *(bytes<0>*)<sym> = t834;

    // 0x141086adc: movzx ecx, bl
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x141086adf: and r8d, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x141086ae5: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t838;
    *(uint8_t*)0x7fff001fedee = t839;
    *(uint8_t*)0x7fff001feded = t840;
    *(uint8_t*)0x7fff001fedec = t841;
    *(uint8_t*)0x7fff001fedeb = t842;
    *(uint8_t*)0x7fff001fedea = t843;
    *(uint8_t*)0x7fff001fede9 = t844;
    *(uint64_t*)0x7fff001fede8 = v9730;

    // 0x141086b18: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t845;
    *(uint8_t*)0x7fff001fed5e = t846;
    *(uint8_t*)0x7fff001fed5d = t847;
    *(uint8_t*)0x7fff001fed5c = t848;
    *(uint8_t*)0x7fff001fed5b = t849;
    *(uint8_t*)0x7fff001fed5a = t850;
    *(uint8_t*)0x7fff001fed59 = t851;
    *(uint64_t*)0x7fff001fed58 = v9801;

    // 0x141086c29: cmp r9, rax
    *(bytes<0>*)<sym> = 0x328a02e0674f286c;

    // 0x141086c3c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10130;

    // 0x141086c6f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x80;
    *(uint8_t*)0x7fff001fed66 = 0xd1;
    *(uint8_t*)0x7fff001fed65 = 0x75;
    *(uint8_t*)0x7fff001fed64 = 0x8a;
    *(uint8_t*)0x7fff001fed63 = 0x7;
    *(uint8_t*)0x7fff001fed62 = 0x66;
    *(uint8_t*)0x7fff001fed61 = 0x7f;
    *(uint64_t*)0x7fff001fed60 = v10201;

    // 0x141086c9d: cmp r15, rax
    *(bytes<0>*)<sym> = t852;

    // 0x141086ca0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t853;
    *(uint8_t*)0x7fff001fee2f = t853;

    // 0x141086cae: cmp r15, rax
    *(bytes<0>*)<sym> = t854;

    // 0x141086cb1: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = v8653;
    *(uint8_t*)0x7fff001fee16 = v8654;
    *(uint8_t*)0x7fff001fee15 = v8655;
    *(uint8_t*)0x7fff001fee14 = v8656;
    *(uint8_t*)0x7fff001fee13 = v8597;
    *(uint8_t*)0x7fff001fee12 = v8598;
    *(uint8_t*)0x7fff001fee11 = v8599;
    *(uint64_t*)0x7fff001fee10 = v8772;

    // 0x141086d5c: mov ebx, r15d
    *(bytes<0>*)<sym> = t855;

    // 0x141086d61: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t856;
    *(uint8_t*)0x7fff001fedbe = t857;
    *(uint8_t*)0x7fff001fedbd = t858;
    *(uint8_t*)0x7fff001fedbc = t859;
    *(uint8_t*)0x7fff001fedbb = t860;
    *(uint8_t*)0x7fff001fedba = t861;
    *(uint8_t*)0x7fff001fedb9 = t862;
    *(uint64_t*)0x7fff001fedb8 = v10219;

    // 0x141086d65: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10251;

    // 0x141086d6d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t863;
    *(uint8_t*)0x7fff001fee1e = t864;
    *(uint8_t*)0x7fff001fee1d = t865;
    *(uint8_t*)0x7fff001fee1c = t866;
    *(uint8_t*)0x7fff001fee1b = t867;
    *(uint8_t*)0x7fff001fee1a = t868;
    *(uint8_t*)0x7fff001fee19 = t869;
    *(uint64_t*)0x7fff001fee18 = v10507;

    // 0x141086d7e: movzx esi, bl
    *(bytes<0>*)<sym> = t870;
    *(bytes<0>*)<sym> = t871;

    // 0x141086d81: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t872;
    *(uint8_t*)0x7fff001fedfe = t873;
    *(uint8_t*)0x7fff001fedfd = t874;
    *(uint8_t*)0x7fff001fedfc = t875;
    *(uint8_t*)0x7fff001fedfb = t876;
    *(uint8_t*)0x7fff001fedfa = t877;
    *(uint8_t*)0x7fff001fedf9 = t878;
    *(uint64_t*)0x7fff001fedf8 = v10532;

    // 0x141086d8c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t879;
    *(uint8_t*)0x7fff001fedce = t880;
    *(uint8_t*)0x7fff001fedcd = t881;
    *(uint8_t*)0x7fff001fedcc = t882;
    *(uint8_t*)0x7fff001fedcb = t883;
    *(uint8_t*)0x7fff001fedca = t884;
    *(uint8_t*)0x7fff001fedc9 = t885;
    *(uint64_t*)0x7fff001fedc8 = v10545;

    // 0x141086d93: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xfe;
    *(uint8_t*)0x7fff001fed76 = 0xfd;
    *(uint8_t*)0x7fff001fed75 = 0xfe;
    *(uint8_t*)0x7fff001fed74 = 0x7f;
    *(uint8_t*)0x7fff001fed73 = 0xbf;
    *(uint8_t*)0x7fff001fed72 = 0xf7;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v10562;

    // 0x141086ddb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x8a;
    *(uint8_t*)0x7fff001fed7e = 0x7a;
    *(uint8_t*)0x7fff001fed7d = 0x90;
    *(uint8_t*)0x7fff001fed7c = 0x64;
    *(uint8_t*)0x7fff001fed7b = 0x32;
    *(uint8_t*)0x7fff001fed7a = 0x71;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10649;

    // 0x141086df3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10673;

    // 0x141086efb: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x34;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x80;
    *(uint8_t*)0x7fff001fed84 = 0x41;
    *(uint8_t*)0x7fff001fed83 = 0x9e;
    *(uint8_t*)0x7fff001fed82 = 0x73;
    *(uint8_t*)0x7fff001fed81 = 0x5a;
    *(uint64_t*)0x7fff001fed80 = v9843;

    // 0x141086f31: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1689963f43e9537e;

    // 0x141086f38: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t886;
    *(uint8_t*)0x7fff001feda6 = t887;
    *(uint8_t*)0x7fff001feda5 = t888;
    *(uint8_t*)0x7fff001feda4 = t889;
    *(uint8_t*)0x7fff001feda3 = t890;
    *(uint8_t*)0x7fff001feda2 = t891;
    *(uint8_t*)0x7fff001feda1 = t892;
    *(uint64_t*)0x7fff001feda0 = v11071;

    // 0x141086f49: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t893;
    *(uint8_t*)0x7fff001fedde = t894;
    *(uint8_t*)0x7fff001feddd = t895;
    *(uint8_t*)0x7fff001feddc = t896;
    *(uint8_t*)0x7fff001feddb = t897;
    *(uint8_t*)0x7fff001fedda = t898;
    *(uint8_t*)0x7fff001fedd9 = t899;
    *(uint64_t*)0x7fff001fedd8 = v11086;

    // 0x141086f5a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t900;
    *(uint8_t*)0x7fff001fedb6 = t901;
    *(uint8_t*)0x7fff001fedb5 = t902;
    *(uint8_t*)0x7fff001fedb4 = t903;
    *(uint8_t*)0x7fff001fedb3 = t904;
    *(uint8_t*)0x7fff001fedb2 = t905;
    *(uint8_t*)0x7fff001fedb1 = t906;
    *(uint64_t*)0x7fff001fedb0 = v11101;

    // 0x141086f66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11114;

    // 0x141086f7f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t907;
    *(uint8_t*)0x7fff001fed96 = t908;
    *(uint8_t*)0x7fff001fed95 = t909;
    *(uint8_t*)0x7fff001fed94 = t910;
    *(uint8_t*)0x7fff001fed93 = t911;
    *(uint8_t*)0x7fff001fed92 = t912;
    *(uint8_t*)0x7fff001fed91 = t913;
    *(uint64_t*)0x7fff001fed90 = v11131;

    // 0x141086f94: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = v8497;
    *(uint8_t*)0x7fff001fed8e = v8498;
    *(uint8_t*)0x7fff001fed8d = v8499;
    *(uint8_t*)0x7fff001fed8c = v8500;
    *(uint8_t*)0x7fff001fed8b = v8482;
    *(uint8_t*)0x7fff001fed8a = v8483;
    *(uint8_t*)0x7fff001fed89 = v8484;
    *(uint64_t*)0x7fff001fed88 = v11146;

    // 0x141086fbf: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11169;

    // 0x141087042: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11188;

    // 0x14108704d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t914;
    *(uint8_t*)0x7fff001fee26 = t915;
    *(uint8_t*)0x7fff001fee25 = t916;
    *(uint8_t*)0x7fff001fee24 = t917;
    *(uint8_t*)0x7fff001fee23 = t918;
    *(uint8_t*)0x7fff001fee22 = t919;
    *(uint8_t*)0x7fff001fee21 = t920;
    *(uint64_t*)0x7fff001fee20 = v11352;

    // 0x14108706e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11411;

    // 0x14108708c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t921;
    *(uint8_t*)0x7fff001fee16 = t922;
    *(uint8_t*)0x7fff001fee15 = t923;
    *(uint8_t*)0x7fff001fee14 = t924;
    *(uint8_t*)0x7fff001fee13 = t925;
    *(uint8_t*)0x7fff001fee12 = t926;
    *(uint8_t*)0x7fff001fee11 = t927;
    *(uint64_t*)0x7fff001fee10 = v11463;

    // 0x1410870c3: cmp rax, r11
    *(bytes<0>*)<sym> = v11519;

    // 0x1410870e1: mov qword ptr [r11 + rdx], r14
    *(uint8_t*)0x7fff001ff00f = t928;
    *(uint8_t*)0x7fff001ff00e = t929;
    *(uint8_t*)0x7fff001ff00d = t930;
    *(uint8_t*)0x7fff001ff00c = t931;
    *(uint8_t*)0x7fff001ff00b = t932;
    *(uint8_t*)0x7fff001ff00a = t933;
    *(uint8_t*)0x7fff001ff009 = t934;
    *(uint64_t*)0x7fff001ff008 = v11555;

    // 0x14108711c: or eax, r14d
    *(bytes<0>*)<sym> = t935;

    // 0x14108711f: cmp r11, rdx
    *(bytes<0>*)<sym> = v11632;

    // 0x141087122: adc esi, r14d
    *(bytes<0>*)<sym> = t936;

    // 0x141087128: cmp r11, rdi
    *(bytes<0>*)<sym> = v11632;

    // 0x14108712b: sbb esi, eax
    *(bytes<0>*)<sym> = t937;

    // 0x14108716e: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t938;
    *(uint8_t*)0x7fff001fee46 = t939;
    *(uint8_t*)0x7fff001fee45 = t940;
    *(uint8_t*)0x7fff001fee44 = t941;
    *(uint8_t*)0x7fff001fee43 = t942;
    *(uint8_t*)0x7fff001fee42 = t943;
    *(uint8_t*)0x7fff001fee41 = t944;
    *(uint64_t*)0x7fff001fee40 = v11776;

    // 0x141087176: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t945;
    *(uint8_t*)0x7fff001fee4e = t946;
    *(uint8_t*)0x7fff001fee4d = t947;
    *(uint8_t*)0x7fff001fee4c = t948;
    *(uint8_t*)0x7fff001fee4b = t949;
    *(uint8_t*)0x7fff001fee4a = t950;
    *(uint8_t*)0x7fff001fee49 = t951;
    *(uint64_t*)0x7fff001fee48 = v11789;

    // 0x14108717a: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t952;
    *(uint8_t*)0x7fff001fee76 = t953;
    *(uint8_t*)0x7fff001fee75 = t954;
    *(uint8_t*)0x7fff001fee74 = t955;
    *(uint8_t*)0x7fff001fee73 = t956;
    *(uint8_t*)0x7fff001fee72 = t957;
    *(uint8_t*)0x7fff001fee71 = t958;
    *(uint64_t*)0x7fff001fee70 = v11498;

    // 0x14108717e: mov qword ptr [r13 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t959;
    *(uint8_t*)0x7fff001fee96 = t960;
    *(uint8_t*)0x7fff001fee95 = t961;
    *(uint8_t*)0x7fff001fee94 = t962;
    *(uint8_t*)0x7fff001fee93 = t963;
    *(uint8_t*)0x7fff001fee92 = t964;
    *(uint8_t*)0x7fff001fee91 = t965;
    *(uint64_t*)0x7fff001fee90 = v11594;

    // 0x141087182: mov qword ptr [r13 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t966;
    *(uint8_t*)0x7fff001fef2e = t967;
    *(uint8_t*)0x7fff001fef2d = t968;
    *(uint8_t*)0x7fff001fef2c = t969;
    *(uint8_t*)0x7fff001fef2b = t970;
    *(uint8_t*)0x7fff001fef2a = t971;
    *(uint8_t*)0x7fff001fef29 = t972;
    *(uint64_t*)0x7fff001fef28 = v11746;

    // 0x141087191: movzx eax, al
    *(bytes<0>*)<sym> = t973;
    *(bytes<0>*)<sym> = t974;

    // 0x1410871a1: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t975;
    *(uint8_t*)0x7fff001fef36 = t976;
    *(uint8_t*)0x7fff001fef35 = t977;
    *(uint8_t*)0x7fff001fef34 = t978;
    *(uint8_t*)0x7fff001fef33 = t979;
    *(uint8_t*)0x7fff001fef32 = t980;
    *(uint8_t*)0x7fff001fef31 = t981;
    *(uint64_t*)0x7fff001fef30 = v11868;

    // 0x1410871b2: mov qword ptr [r13 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t982;
    *(uint8_t*)0x7fff001fef96 = t983;
    *(uint8_t*)0x7fff001fef95 = t984;
    *(uint8_t*)0x7fff001fef94 = t985;
    *(uint8_t*)0x7fff001fef93 = t986;
    *(uint8_t*)0x7fff001fef92 = t987;
    *(uint8_t*)0x7fff001fef91 = t988;
    *(uint64_t*)0x7fff001fef90 = v11899;

    // 0x1410871f1: cmp rsi, rax
    *(bytes<0>*)<sym> = t989;

    // 0x1410871f4: adc edx, 0
    *(bytes<0>*)<sym> = t990;

    // 0x1410871f7: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t991;
    *(uint8_t*)0x7fff001fefb6 = t992;
    *(uint8_t*)0x7fff001fefb5 = t993;
    *(uint8_t*)0x7fff001fefb4 = t994;
    *(uint8_t*)0x7fff001fefb3 = t995;
    *(uint8_t*)0x7fff001fefb2 = t996;
    *(uint8_t*)0x7fff001fefb1 = t997;
    *(uint64_t*)0x7fff001fefb0 = v11942;

    // 0x141087293: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t998;
    *(uint8_t*)0x7fff001fefde = t999;
    *(uint8_t*)0x7fff001fefdd = t1000;
    *(uint8_t*)0x7fff001fefdc = t1001;
    *(uint8_t*)0x7fff001fefdb = t1002;
    *(uint8_t*)0x7fff001fefda = t1003;
    *(uint8_t*)0x7fff001fefd9 = t1004;
    *(uint64_t*)0x7fff001fefd8 = v12164;

    // 0x1410872b5: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t1005;
    *(uint8_t*)0x7fff001fefe6 = t1006;
    *(uint8_t*)0x7fff001fefe5 = t1007;
    *(uint8_t*)0x7fff001fefe4 = t1008;
    *(uint8_t*)0x7fff001fefe3 = t1009;
    *(uint8_t*)0x7fff001fefe2 = t1010;
    *(uint8_t*)0x7fff001fefe1 = t1011;
    *(uint64_t*)0x7fff001fefe0 = v12207;

    // 0x1410872d7: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12242;

    // 0x14108732d: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1012;
    *(uint8_t*)0x7fff001feff6 = t1013;
    *(uint8_t*)0x7fff001feff5 = t1014;
    *(uint8_t*)0x7fff001feff4 = t1015;
    *(uint8_t*)0x7fff001feff3 = t1016;
    *(uint8_t*)0x7fff001feff2 = t1017;
    *(uint8_t*)0x7fff001feff1 = t1018;
    *(uint64_t*)0x7fff001feff0 = v12343;

    // 0x1403bb930: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb935;

    // 0x1403bb93d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb941;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1019;
    *(uint8_t*)0x7fff001feff6 = t1020;
    *(uint8_t*)0x7fff001feff5 = t1021;
    *(uint8_t*)0x7fff001feff4 = t1022;
    *(uint8_t*)0x7fff001feff3 = t1023;
    *(uint8_t*)0x7fff001feff2 = t1024;
    *(uint8_t*)0x7fff001feff1 = t1025;
    *(uint64_t*)0x7fff001feff0 = v12606;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1026;
    *(uint8_t*)0x7fff001fefee = t1027;
    *(uint8_t*)0x7fff001fefed = t1028;
    *(uint8_t*)0x7fff001fefec = t1029;
    *(uint8_t*)0x7fff001fefeb = t1030;
    *(uint8_t*)0x7fff001fefea = t1031;
    *(uint8_t*)0x7fff001fefe9 = t1032;
    *(uint64_t*)0x7fff001fefe8 = v12614;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1033;
    *(uint8_t*)0x7fff001fefe6 = t1034;
    *(uint8_t*)0x7fff001fefe5 = t1035;
    *(uint8_t*)0x7fff001fefe4 = t1036;
    *(uint8_t*)0x7fff001fefe3 = t1037;
    *(uint8_t*)0x7fff001fefe2 = t1038;
    *(uint8_t*)0x7fff001fefe1 = t1039;
    *(uint64_t*)0x7fff001fefe0 = v12646;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1040;
    *(uint8_t*)0x7fff001fefde = t1041;
    *(uint8_t*)0x7fff001fefdd = t1042;
    *(uint8_t*)0x7fff001fefdc = t1043;
    *(uint8_t*)0x7fff001fefdb = t1044;
    *(uint8_t*)0x7fff001fefda = t1045;
    *(uint8_t*)0x7fff001fefd9 = t1046;
    *(uint64_t*)0x7fff001fefd8 = v12644;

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
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;
```
