# Devirtualized pseudocode — chain bdll_1803f74cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f74cb` |
| seed | `0xb25161ad4a6f248e` |
| insns_emulated | `1705` |
| expected_insns | `812` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1459 |
| raw mem_writes | 1982 |
| stmts after lifting | 3432 |
| constant-only writes before fold | 1549 |
| constant-only writes after fold  | 1549 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 887 |
| CSE duplicate RHS avoided | 138 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x9
   r13 = 0x3cdc784f5a55db75
   rsp = 0x7fff001fe8c0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v3223 - v3022)
    t4 = (v3225 + v3216)
    t5 = (v2916 - v3022)
    t6 = (v3233 - v3262)
    t7 = (v3274 + v3266)
    t8 = (v3241 - v3262)
    t9 = (v3262 + v3022)
   t10 = (v3292 + v3302)
   t11 = (v3284 - v3302)
   t12 = (v3818 ^ v3816)
   t13 = (v3820 * v3816)
   t14 = (v3831 >> 0x3c)
   t15 = (v3840 >> 0x20)
   t16 = (v3842 >> (zext<64>(extract<7:0>(v3833)) & 0x3f))
   t17 = (v3849 ^ v3827)
   t18 = (v3860 * v3816)
   t19 = (v3873 ^ v3871)
   t20 = (v3875 * v3871)
   t21 = (v3886 >> 0x3c)
   t22 = (v3895 >> 0x20)
   t23 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t24 = (v3904 ^ v3882)
   t25 = (v3911 * v3871)
   t26 = (v3867 ^ v3918)
   t27 = (v3929 ^ v3922)
   t28 = (v3940 ^ v3938)
   t29 = (v3942 * v3938)
   t30 = (v3953 >> 0x3c)
   t31 = (v3962 >> 0x20)
   t32 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t33 = (v3971 ^ v3949)
   t34 = (v3978 * v3938)
   t35 = (v3985 ^ v3918)
   t36 = (v3998 ^ v3996)
   t37 = (v4000 * v3996)
   t38 = (v4011 >> 0x3c)
   t39 = (v4020 >> 0x20)
   t40 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t41 = (v4036 ^ v3989)
   t42 = (v4038 | v3931)
   t43 = (v4029 ^ v4007)
   t44 = (v4052 * v3996)
   t45 = (v4059 ^ v3918)
   t46 = (v4070 ^ v4063)
   t47 = (v4072 | v4045)
   t48 = concat(0x0, ((v4140 == 1) ? 0x1 : 0x0))
   t49 = (v2818 ^ v4144)
   t50 = (v4146 * v4144)
   t51 = (v4157 >> 0x3c)
   t52 = (v4166 >> 0x20)
   t53 = (v4168 >> (zext<64>(extract<7:0>(v4159)) & 0x3f))
   t54 = zext<?>(v4197)
   t55 = (v4175 ^ v4153)
   t56 = (v4216 * v4144)
   t57 = (v4223 ^ v3918)
   t58 = (v4253 - v4245)
   t59 = (v4263 + v4255)
   t60 = (v4265 * v4198)
   t61 = (v4273 + v4245)
   t62 = (v4291 ^ v4287)
   t63 = (v4293 * v4287)
   t64 = (v4304 >> 0x3c)
   t65 = (v4313 >> 0x20)
   t66 = (v4315 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t67 = (v4331 ^ v4329)
   t68 = (v4333 * v4329)
   t69 = (v4344 >> 0x3c)
   t70 = (v4353 >> 0x20)
   t71 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t72 = (v4322 ^ v4300)
   t73 = (v4369 * v4287)
   t74 = (v4362 ^ v4340)
   t75 = (v4380 * v4329)
   t76 = (v4376 ^ v4387)
   t77 = (v4398 ^ v4391)
   t78 = (v4409 ^ v4407)
   t79 = (v4411 * v4407)
   t80 = (v4422 >> 0x3c)
   t81 = (v4431 >> 0x20)
   t82 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t83 = (v4440 ^ v4418)
   t84 = (v4447 * v4407)
   t85 = (v4454 ^ v4387)
   t86 = (v4465 ^ v4458)
   t87 = (v4487 - v4285)
   t88 = (v4467 | v4400)
   t89 = concat(extract<63:8>(v4516), ((v4521 == 1) ? 0x1 : 0x0))
   t90 = (v4538 ^ v4536)
   t91 = (v4540 * v4536)
   t92 = (v4551 >> 0x3c)
   t93 = (v4560 >> 0x20)
   t94 = (v4562 >> (zext<64>(extract<7:0>(v4553)) & 0x3f))
   t95 = concat(extract<63:8>(v4516), (((v4521 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v4569 ^ v4547)
   t97 = (v4596 * v4536)
   t98 = (v4603 ^ v4387)
   t99 = (v4614 ^ v4607)
  t100 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
  t101 = (v4647 ^ v4645)
  t102 = (v4649 * v4645)
  t103 = (v4660 >> 0x3c)
  t104 = (v4669 >> 0x20)
  t105 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
  t106 = zext<?>(v4686)
  t107 = zext<?>(v4689)
  t108 = (v4678 ^ v4656)
  t109 = (v4710 * v4645)
  t110 = (v4717 ^ v4387)
  t111 = (v4721 - v4285)
  t112 = (v4728 - v4514)
  t113 = (v4788 + v4736)
  t114 = (v4790 * v4697)
  t115 = (v4744 + v4945)
  t116 = (v4285 + v4962)
  t117 = (v5003 - v5001)
  t118 = (v5214 - v4988)
  t119 = (v5216 - v4975)
  t120 = (v5224 - v4945)
  t121 = (v5232 - v5026)
  t122 = (v5248 + v5240)
  t123 = (v5001 + v5283)
  t124 = (v5344 - v5296)
  t125 = (v5667 - v5674)
  t126 = (v5676 - v4744)
  t127 = (v5684 - v4945)
  t128 = (v5692 - v5026)
  t129 = (v5724 + v5716)
  t130 = (v5736 + v5734)
  t131 = (v5738 + v4962)
  t132 = (v5746 + v5283)
  t133 = (v5762 + v5774)
  t134 = (v5807 - v5814)
  t135 = (v5824 + v5816)
  t136 = (v5834 | v4497)
  t137 = (v5826 * v5836)
  t138 = (v5860 - v5814)
  t139 = (v5869 - v5854)
  t140 = (v5885 + v5877)
  t141 = (v5906 + v5854)
  t142 = (v5814 + v5910)
  t143 = -(v5910)
  t144 = (v5973 - v5955)
  t145 = (v5983 + v5975)
  t146 = (v6008 | v4516)
  t147 = concat(extract<63:8>(v5945), ((v6015 == 0) ? 0x1 : 0x0))
  t148 = (v6060 + v3022)
  t149 = concat(extract<63:8>(v5945), (((v6015 == 0) ? 0x1 : 0x0) & 0xae))
  t150 = zext<?>(v6085)
  t151 = (v5899 | v6086)
  t152 = (v6062 * v6088)
  t153 = (v6152 + v4227)
  t154 = (v6170 - v6180)
  t155 = (v6192 + v6184)
  t156 = (v6194 * v6202)
  t157 = (v6202 | v6178)
  t158 = (v6217 * v6208)
  t159 = (v6229 + v6225)
  t160 = (v6231 * v5836)
  t161 = (v6225 - v6239)
  t162 = (v6251 + v6243)
  t163 = (v6243 - v6263)
  t164 = (v6267 + v6275)
  t165 = (v6277 + 0x61ec5)
  t166 = (v6312 + v6304)
  t167 = (v6322 - v6095)
  t168 = (v6349 | v6342)
  t169 = (v5985 * v6356)
  t170 = (v6365 + v6373)
  t171 = (v6398 + v3176)
  t172 = (v6460 * v6356)
  t173 = (v6482 + v6468)
  t174 = (v6530 * v6208)
  t175 = (v6538 + v6518)
  t176 = (v6550 - v6542)
  t177 = (v6605 - v6204)
  t178 = (v6623 + v6621)
  t179 = (v6637 + v6204)
  t180 = (v6653 + v6645)
  t181 = (v6703 * v6208)
  t182 = (v6705 + v2970)
  t183 = (v6709 + v6239)
  t184 = (v6717 + v6263)
  t185 = (v6749 + v6741)
  t186 = (v6751 + v5784)
  t187 = (v6981 * v6979)
  t188 = (v6987 >> 0x20)
  t189 = (v6996 >> 0x3c)
  t190 = (v6989 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
  t191 = (v7005 ^ v6983)
  t192 = (v7012 * v6979)
  t193 = (v7019 ^ v6977)
  t194 = (v7030 * v7023)
  t195 = (v7036 ^ v7032)
  t196 = (v7162 * v7023)
  t197 = (v7168 ^ v7164)
  t198 = (v7199 * v7023)
  t199 = (v7205 ^ v7201)
  t200 = (v7214 * v7023)
  t201 = (v7220 - v7216)
  t202 = zext<?>(v7328)
  t203 = zext<?>(v7333)
  t204 = zext<?>(v7341)
  t205 = zext<?>(v7346)
  t206 = zext<?>(v7354)
  t207 = zext<?>(v7359)
  t208 = zext<?>(v7367)
  t209 = zext<?>(v7372)
  t210 = zext<?>(v7380)
  t211 = zext<?>(v7383)
  t212 = zext<?>(v7386)
  t213 = (v7394 * v7023)
  t214 = (v7400 ^ v7396)
  t215 = (v7409 * v7023)
  t216 = zext<?>(v7421)
  t217 = zext<?>(v7429)
  t218 = zext<?>(v7441)
  t219 = zext<?>(v7449)
  t220 = zext<?>(v7461)
  t221 = zext<?>(v7469)
  t222 = zext<?>(v7479)
  t223 = zext<?>(v7488)
  t224 = (v7513 ^ v7505)
  t225 = zext<?>(v7535)
  t226 = zext<?>(v7543)
  t227 = zext<?>(v7555)
  t228 = zext<?>(v7563)
  t229 = zext<?>(v7575)
  t230 = zext<?>(v7583)
  t231 = zext<?>(v7593)
  t232 = zext<?>(v7602)
  t233 = (v7505 + v7402)
  t234 = (v7627 ^ v7619)
  t235 = zext<?>(v7649)
  t236 = zext<?>(v7657)
  t237 = zext<?>(v7669)
  t238 = zext<?>(v7677)
  t239 = zext<?>(v7689)
  t240 = zext<?>(v7697)
  t241 = zext<?>(v7707)
  t242 = zext<?>(v7716)
  t243 = (v7619 + v7402)
  t244 = (v7741 ^ v7733)
  t245 = (v7770 * v7023)
  t246 = (v7776 - v7772)
  t247 = zext<?>(v7892)
  t248 = zext<?>(v7897)
  t249 = zext<?>(v7905)
  t250 = zext<?>(v7910)
  t251 = zext<?>(v7918)
  t252 = zext<?>(v7923)
  t253 = zext<?>(v7931)
  t254 = zext<?>(v7934)
  t255 = (v7942 * v7023)
  t256 = zext<?>(v7968)
  t257 = zext<?>(v7973)
  t258 = zext<?>(v7982)
  t259 = zext<?>(v7991)
  t260 = (v8016 ^ v8008)
  t261 = zext<?>(v8034)
  t262 = zext<?>(v8039)
  t263 = zext<?>(v8048)
  t264 = zext<?>(v8057)
  t265 = (v8008 + v7402)
  t266 = (v8082 ^ v8074)
  t267 = zext<?>(v8100)
  t268 = zext<?>(v8105)
  t269 = zext<?>(v8114)
  t270 = zext<?>(v8123)
  t271 = (v8074 + v7402)
  t272 = (v8148 ^ v8140)
  t273 = zext<?>(v8166)
  t274 = zext<?>(v8171)
  t275 = zext<?>(v8180)
  t276 = zext<?>(v8189)
  t277 = (v8140 + v7402)
  t278 = (v8214 ^ v8206)
  t279 = zext<?>(v8232)
  t280 = zext<?>(v8237)
  t281 = zext<?>(v8246)
  t282 = zext<?>(v8255)
  t283 = (v8206 + v7402)
  t284 = (v8280 ^ v8272)
  t285 = zext<?>(v8298)
  t286 = zext<?>(v8303)
  t287 = zext<?>(v8312)
  t288 = zext<?>(v8321)
  t289 = (v8272 + v7402)
  t290 = (v8346 ^ v8338)
  t291 = (v8366 * v8368)
  t292 = (v8374 ^ v8364)
  t293 = (v8383 * v8368)
  t294 = (v8389 - v8385)
  t295 = (v8391 + v8376)
  t296 = (((v8452 | v8456) == 1) ? v8401 : v8448)
  t297 = (0xf + v8376)
  t298 = (v8500 & 0xfffffffffffffff0)
  t299 = (v8509 >> 0x4)
  t300 = zext<?>(v8654)
  t301 = zext<?>(v8659)
  t302 = zext<?>(v8667)
  t303 = (v8672 * v8368)
  t304 = zext<?>(v8691)
  t305 = zext<?>(v8705)
  t306 = zext<?>(v8728)
  t307 = zext<?>(v8740)
  t308 = zext<?>(v8748)
  t309 = zext<?>(v8758)
  t310 = zext<?>(v8768)
  t311 = zext<?>(v8776)
  t312 = zext<?>(v8784)
  t313 = (v8792 ^ v8720)
  t314 = zext<?>(v8814)
  t315 = zext<?>(v8828)
  t316 = (v8720 + v7402)
  t317 = zext<?>(v8851)
  t318 = zext<?>(v8863)
  t319 = zext<?>(v8871)
  t320 = zext<?>(v8881)
  t321 = zext<?>(v8891)
  t322 = zext<?>(v8899)
  t323 = zext<?>(v8907)
  t324 = (v8915 ^ v8843)
  t325 = zext<?>(v8937)
  t326 = zext<?>(v8951)
  t327 = (v8843 + v7402)
  t328 = zext<?>(v8974)
  t329 = zext<?>(v8986)
  t330 = zext<?>(v8994)
  t331 = zext<?>(v9004)
  t332 = zext<?>(v9014)
  t333 = zext<?>(v9022)
  t334 = zext<?>(v9030)
  t335 = (v9038 ^ v8966)
  t336 = zext<?>(v9060)
  t337 = zext<?>(v9074)
  t338 = (v8966 + v7402)
  t339 = zext<?>(v9097)
  t340 = zext<?>(v9109)
  t341 = zext<?>(v9117)
  t342 = zext<?>(v9127)
  t343 = zext<?>(v9137)
  t344 = zext<?>(v9145)
  t345 = zext<?>(v9153)
  t346 = (v9161 ^ v9089)
  t347 = zext<?>(v9183)
  t348 = zext<?>(v9197)
  t349 = (v9089 + v7402)
  t350 = zext<?>(v9220)
  t351 = zext<?>(v9232)
  t352 = zext<?>(v9240)
  t353 = zext<?>(v9250)
  t354 = zext<?>(v9260)
  t355 = zext<?>(v9268)
  t356 = zext<?>(v9276)
  t357 = (v9284 ^ v9212)
  t358 = zext<?>(v9306)
  t359 = zext<?>(v9320)
  t360 = (v9212 + v7402)
  t361 = zext<?>(v9343)
  t362 = zext<?>(v9355)
  t363 = zext<?>(v9363)
  t364 = zext<?>(v9373)
  t365 = zext<?>(v9383)
  t366 = zext<?>(v9391)
  t367 = zext<?>(v9399)
  t368 = (v9407 ^ v9335)
  t369 = zext<?>(v9429)
  t370 = zext<?>(v9443)
  t371 = (v9335 + v7402)
  t372 = zext<?>(v9466)
  t373 = zext<?>(v9478)
  t374 = zext<?>(v9486)
  t375 = zext<?>(v9496)
  t376 = zext<?>(v9506)
  t377 = zext<?>(v9514)
  t378 = zext<?>(v9522)
  t379 = (v9530 ^ v9458)
  t380 = zext<?>(v9552)
  t381 = zext<?>(v9566)
  t382 = (v9458 + v7402)
  t383 = zext<?>(v9589)
  t384 = zext<?>(v9601)
  t385 = zext<?>(v9609)
  t386 = zext<?>(v9619)
  t387 = zext<?>(v9629)
  t388 = zext<?>(v9637)
  t389 = zext<?>(v9645)
  t390 = (v9653 ^ v9581)
  t391 = zext<?>(v9675)
  t392 = zext<?>(v9689)
  t393 = (v9581 + v7402)
  t394 = zext<?>(v9712)
  t395 = zext<?>(v9724)
  t396 = zext<?>(v9732)
  t397 = zext<?>(v9742)
  t398 = zext<?>(v9752)
  t399 = zext<?>(v9760)
  t400 = zext<?>(v9768)
  t401 = (v9776 ^ v9704)
  t402 = zext<?>(v9798)
  t403 = zext<?>(v9812)
  t404 = (v9704 + v7402)
  t405 = zext<?>(v9835)
  t406 = zext<?>(v9847)
  t407 = zext<?>(v9855)
  t408 = zext<?>(v9865)
  t409 = zext<?>(v9875)
  t410 = zext<?>(v9883)
  t411 = zext<?>(v9891)
  t412 = (v9899 ^ v9827)
  t413 = zext<?>(v9921)
  t414 = zext<?>(v9935)
  t415 = (v9827 + v7402)
  t416 = zext<?>(v9958)
  t417 = zext<?>(v9970)
  t418 = zext<?>(v9978)
  t419 = zext<?>(v9988)
  t420 = zext<?>(v9998)
  t421 = zext<?>(v10006)
  t422 = zext<?>(v10014)
  t423 = (v10022 ^ v9950)
  t424 = zext<?>(v10044)
  t425 = zext<?>(v10058)
  t426 = (v9950 + v7402)
  t427 = zext<?>(v10081)
  t428 = zext<?>(v10093)
  t429 = zext<?>(v10101)
  t430 = zext<?>(v10111)
  t431 = zext<?>(v10121)
  t432 = zext<?>(v10129)
  t433 = zext<?>(v10137)
  t434 = (v10145 ^ v10073)
  t435 = zext<?>(v10167)
  t436 = zext<?>(v10181)
  t437 = (v10073 + v7402)
  t438 = zext<?>(v10204)
  t439 = zext<?>(v10216)
  t440 = zext<?>(v10224)
  t441 = zext<?>(v10234)
  t442 = zext<?>(v10244)
  t443 = zext<?>(v10252)
  t444 = zext<?>(v10260)
  t445 = (v10268 ^ v10196)
  t446 = (v10310 * v10312)
  t447 = (v10318 ^ v10314)
  t448 = zext<?>(v10327)
  t449 = zext<?>(v10332)
  t450 = zext<?>(v10340)
  t451 = zext<?>(v10345)
  t452 = concat(0x7fff001fea, (0x86 ^ extract<7:0>(v10332)))
  t453 = zext<?>(v10370)
  t454 = (v10320 + v7402)
  t455 = (v10386 ^ v10378)
  t456 = concat(0x7fff001fea, (0xa8 ^ extract<7:0>(v10370)))
  t457 = zext<?>(v10421)
  t458 = (v10378 + v7402)
  t459 = (v10437 ^ v10429)
  t460 = (v10455 * v10457)
  t461 = (v10463 ^ v10465)
  t462 = (v10467 ^ v10459)
  t463 = zext<?>(v10481)
  t464 = zext<?>(v10486)
  t465 = (v10494 * v10457)
  t466 = (v10500 - v10496)
  t467 = (v10474 * v10656)
  t468 = (v10662 >> 0x20)
  t469 = (v10671 >> 0x3c)
  t470 = (v10664 >> (zext<64>(extract<7:0>(v10673)) & 0x3f))
  t471 = (v10680 ^ v10658)
  t472 = (v10691 * v10656)
  t473 = (v10698 ^ v10641)
  t474 = zext<?>(v10935)
  t475 = concat(extract<63:8>(v10936), (extract<7:0>(v10935) ^ 0x9d))
  t476 = (v10933 << (zext<64>((extract<7:0>(v10935) ^ 0x9d)) & 0x3f))
  t477 = (v10947 >>a (zext<64>((extract<7:0>(v10935) ^ 0x9d)) & 0x3f))
  t478 = (v10961 * v10702)
  t479 = -(v10963)
  t480 = (v10979 * v10702)
  t481 = -(v10981)
  t482 = (v10654 * v10702)
  t483 = -(v11008)
  t484 = (v11024 * v10702)
  t485 = (v11030 ^ v10641)
  t486 = (v11032 ^ v11026)
  t487 = (v10689 * v10702)
  t488 = (v11050 - v11046)
  t489 = (v11127 * v11125)
  t490 = (v11133 >> 0x20)
  t491 = (v11142 >> 0x3c)
  t492 = (v11135 >> (zext<64>(extract<7:0>(v11144)) & 0x3f))
  t493 = (v11151 ^ v11129)
  t494 = (v11158 * v11125)
  t495 = (v11165 ^ v11071)
  t496 = (v11176 * v11169)
  t497 = (v11182 ^ v11178)
  t498 = (v11191 * v11169)
  t499 = (v11197 ^ v11193)
  t500 = (v11206 * v11169)
  t501 = (v11212 ^ v11208)
  t502 = extract<63:56>(v2059)
  t503 = extract<55:48>(v2059)
  t504 = extract<47:40>(v2059)
  t505 = extract<39:32>(v2059)
  t506 = extract<31:24>(v2059)
  t507 = extract<23:16>(v2059)
  t508 = extract<15:8>(v2059)
  t509 = extract<63:56>(v2050)
  t510 = extract<55:48>(v2050)
  t511 = extract<47:40>(v2050)
  t512 = extract<39:32>(v2050)
  t513 = extract<31:24>(v2050)
  t514 = extract<23:16>(v2050)
  t515 = extract<15:8>(v2050)
  t516 = extract<63:56>(v2056)
  t517 = extract<55:48>(v2056)
  t518 = extract<47:40>(v2056)
  t519 = extract<39:32>(v2056)
  t520 = extract<31:24>(v2056)
  t521 = extract<23:16>(v2056)
  t522 = extract<15:8>(v2056)
  t523 = extract<63:56>(v2048)
  t524 = extract<55:48>(v2048)
  t525 = extract<47:40>(v2048)
  t526 = extract<39:32>(v2048)
  t527 = extract<31:24>(v2048)
  t528 = extract<23:16>(v2048)
  t529 = extract<15:8>(v2048)
  t530 = extract<63:56>(v2049)
  t531 = extract<55:48>(v2049)
  t532 = extract<47:40>(v2049)
  t533 = extract<39:32>(v2049)
  t534 = extract<31:24>(v2049)
  t535 = extract<23:16>(v2049)
  t536 = extract<15:8>(v2049)
  t537 = extract<63:56>(v2055)
  t538 = extract<55:48>(v2055)
  t539 = extract<47:40>(v2055)
  t540 = extract<39:32>(v2055)
  t541 = extract<31:24>(v2055)
  t542 = extract<23:16>(v2055)
  t543 = extract<15:8>(v2055)
  t544 = extract<63:56>(v2054)
  t545 = extract<55:48>(v2054)
  t546 = extract<47:40>(v2054)
  t547 = extract<39:32>(v2054)
  t548 = extract<31:24>(v2054)
  t549 = extract<23:16>(v2054)
  t550 = extract<15:8>(v2054)
  t551 = extract<63:56>(v2051)
  t552 = extract<55:48>(v2051)
  t553 = extract<47:40>(v2051)
  t554 = extract<39:32>(v2051)
  t555 = extract<31:24>(v2051)
  t556 = extract<23:16>(v2051)
  t557 = extract<15:8>(v2051)
  t558 = extract<63:56>(v2247)
  t559 = extract<55:48>(v2247)
  t560 = extract<47:40>(v2247)
  t561 = extract<39:32>(v2247)
  t562 = extract<31:24>(v2247)
  t563 = extract<23:16>(v2247)
  t564 = extract<15:8>(v2247)
  t565 = extract<63:56>(v2058)
  t566 = extract<55:48>(v2058)
  t567 = extract<47:40>(v2058)
  t568 = extract<39:32>(v2058)
  t569 = extract<31:24>(v2058)
  t570 = extract<23:16>(v2058)
  t571 = extract<15:8>(v2058)
  t572 = extract<63:56>(v2053)
  t573 = extract<55:48>(v2053)
  t574 = extract<47:40>(v2053)
  t575 = extract<39:32>(v2053)
  t576 = extract<31:24>(v2053)
  t577 = extract<23:16>(v2053)
  t578 = extract<15:8>(v2053)
  t579 = extract<63:56>(v2057)
  t580 = extract<55:48>(v2057)
  t581 = extract<47:40>(v2057)
  t582 = extract<39:32>(v2057)
  t583 = extract<31:24>(v2057)
  t584 = extract<23:16>(v2057)
  t585 = extract<15:8>(v2057)
  t586 = extract<63:56>(v2983)
  t587 = extract<55:48>(v2983)
  t588 = extract<47:40>(v2983)
  t589 = extract<39:32>(v2983)
  t590 = extract<31:24>(v2983)
  t591 = extract<23:16>(v2983)
  t592 = extract<15:8>(v2983)
  t593 = extract<63:56>(v2996)
  t594 = extract<55:48>(v2996)
  t595 = extract<47:40>(v2996)
  t596 = extract<39:32>(v2996)
  t597 = extract<31:24>(v2996)
  t598 = extract<23:16>(v2996)
  t599 = extract<15:8>(v2996)
  t600 = extract<63:56>(v3009)
  t601 = extract<55:48>(v3009)
  t602 = extract<47:40>(v3009)
  t603 = extract<39:32>(v3009)
  t604 = extract<31:24>(v3009)
  t605 = extract<23:16>(v3009)
  t606 = extract<15:8>(v3009)
  t607 = extract<63:56>(v3022)
  t608 = extract<55:48>(v3022)
  t609 = extract<47:40>(v3022)
  t610 = extract<39:32>(v3022)
  t611 = extract<31:24>(v3022)
  t612 = extract<23:16>(v3022)
  t613 = extract<15:8>(v3022)
  t614 = extract<63:56>(v3306)
  t615 = extract<55:48>(v3306)
  t616 = extract<47:40>(v3306)
  t617 = extract<39:32>(v3306)
  t618 = extract<31:24>(v3306)
  t619 = extract<23:16>(v3306)
  t620 = extract<15:8>(v3306)
  t621 = (extract<31:0>(v4142) & 0x1)
  t622 = extract<63:56>(v4198)
  t623 = extract<55:48>(v4198)
  t624 = extract<47:40>(v4198)
  t625 = extract<39:32>(v4198)
  t626 = extract<31:24>(v4197)
  t627 = extract<23:16>(v4197)
  t628 = extract<15:8>(v4197)
  t629 = extract<63:56>(v4227)
  t630 = extract<55:48>(v4227)
  t631 = extract<47:40>(v4227)
  t632 = extract<39:32>(v4227)
  t633 = extract<31:24>(v4227)
  t634 = extract<23:16>(v4227)
  t635 = extract<15:8>(v4227)
  t636 = extract<63:56>(v4516)
  t637 = extract<55:48>(v4516)
  t638 = extract<47:40>(v4516)
  t639 = extract<39:32>(v4516)
  t640 = extract<31:24>(v4516)
  t641 = extract<23:16>(v4516)
  t642 = extract<15:8>(v4516)
  t643 = extract<63:56>(v4623)
  t644 = extract<55:48>(v4623)
  t645 = extract<47:40>(v4623)
  t646 = extract<39:32>(v4623)
  t647 = extract<31:24>(v4623)
  t648 = extract<23:16>(v4623)
  t649 = extract<15:8>(v4623)
  t650 = (((v4521 == 1) ? 0x1 : 0x0) & 0x1)
  t651 = zext<?>(v4685)
  t652 = (extract<31:0>(v4643) & v4686)
  t653 = extract<63:56>(v4690)
  t654 = extract<55:48>(v4690)
  t655 = extract<47:40>(v4690)
  t656 = extract<39:32>(v4690)
  t657 = extract<31:24>(v4689)
  t658 = extract<23:16>(v4689)
  t659 = extract<15:8>(v4689)
  t660 = extract<63:56>(v4962)
  t661 = extract<55:48>(v4962)
  t662 = extract<47:40>(v4962)
  t663 = extract<39:32>(v4962)
  t664 = extract<31:24>(v4962)
  t665 = extract<23:16>(v4962)
  t666 = extract<15:8>(v4962)
  t667 = extract<63:56>(v4744)
  t668 = extract<55:48>(v4744)
  t669 = extract<47:40>(v4744)
  t670 = extract<39:32>(v4744)
  t671 = extract<31:24>(v4744)
  t672 = extract<23:16>(v4744)
  t673 = extract<15:8>(v4744)
  t674 = extract<63:56>(v4285)
  t675 = extract<55:48>(v4285)
  t676 = extract<47:40>(v4285)
  t677 = extract<39:32>(v4285)
  t678 = extract<31:24>(v4285)
  t679 = extract<23:16>(v4285)
  t680 = extract<15:8>(v4285)
  t681 = extract<63:56>(v5283)
  t682 = extract<55:48>(v5283)
  t683 = extract<47:40>(v5283)
  t684 = extract<39:32>(v5283)
  t685 = extract<31:24>(v5283)
  t686 = extract<23:16>(v5283)
  t687 = extract<15:8>(v5283)
  t688 = extract<63:56>(v5784)
  t689 = extract<55:48>(v5784)
  t690 = extract<47:40>(v5784)
  t691 = extract<39:32>(v5784)
  t692 = extract<31:24>(v5784)
  t693 = extract<23:16>(v5784)
  t694 = extract<15:8>(v5784)
  t695 = extract<63:56>(v5836)
  t696 = extract<55:48>(v5836)
  t697 = extract<47:40>(v5836)
  t698 = extract<39:32>(v5836)
  t699 = extract<31:24>(v5836)
  t700 = extract<23:16>(v5836)
  t701 = extract<15:8>(v5836)
  t702 = extract<63:56>(v5792)
  t703 = extract<55:48>(v5792)
  t704 = extract<47:40>(v5792)
  t705 = extract<39:32>(v5792)
  t706 = extract<31:24>(v5792)
  t707 = extract<23:16>(v5792)
  t708 = extract<15:8>(v5792)
  t709 = extract<63:56>(v5945)
  t710 = extract<55:48>(v5945)
  t711 = extract<47:40>(v5945)
  t712 = extract<39:32>(v5945)
  t713 = extract<31:24>(v5945)
  t714 = extract<23:16>(v5945)
  t715 = extract<15:8>(v5945)
  t716 = (((v6015 == 0) ? 0x1 : 0x0) & 0xae)
  t717 = zext<?>(v6084)
  t718 = extract<63:56>(v6377)
  t719 = extract<55:48>(v6377)
  t720 = extract<47:40>(v6377)
  t721 = extract<39:32>(v6377)
  t722 = extract<31:24>(v6377)
  t723 = extract<23:16>(v6377)
  t724 = extract<15:8>(v6377)
  t725 = extract<63:56>(v6408)
  t726 = extract<55:48>(v6408)
  t727 = extract<47:40>(v6408)
  t728 = extract<39:32>(v6408)
  t729 = extract<31:24>(v6408)
  t730 = extract<23:16>(v6408)
  t731 = extract<15:8>(v6408)
  t732 = extract<63:56>(v6490)
  t733 = extract<55:48>(v6490)
  t734 = extract<47:40>(v6490)
  t735 = extract<39:32>(v6490)
  t736 = extract<31:24>(v6490)
  t737 = extract<23:16>(v6490)
  t738 = extract<15:8>(v6490)
  t739 = extract<63:56>(v6566)
  t740 = extract<55:48>(v6566)
  t741 = extract<47:40>(v6566)
  t742 = extract<39:32>(v6566)
  t743 = extract<31:24>(v6566)
  t744 = extract<23:16>(v6566)
  t745 = extract<15:8>(v6566)
  t746 = extract<63:56>(v6663)
  t747 = extract<55:48>(v6663)
  t748 = extract<47:40>(v6663)
  t749 = extract<39:32>(v6663)
  t750 = extract<31:24>(v6663)
  t751 = extract<23:16>(v6663)
  t752 = extract<15:8>(v6663)
  t753 = extract<63:56>(v6817)
  t754 = extract<55:48>(v6817)
  t755 = extract<47:40>(v6817)
  t756 = extract<39:32>(v6817)
  t757 = extract<31:24>(v6817)
  t758 = extract<23:16>(v6817)
  t759 = extract<15:8>(v6817)
  t760 = extract<63:56>(v6821)
  t761 = extract<55:48>(v6821)
  t762 = extract<47:40>(v6821)
  t763 = extract<39:32>(v6821)
  t764 = extract<31:24>(v6821)
  t765 = extract<23:16>(v6821)
  t766 = extract<15:8>(v6821)
  t767 = extract<63:56>(v6841)
  t768 = extract<55:48>(v6841)
  t769 = extract<47:40>(v6841)
  t770 = extract<39:32>(v6841)
  t771 = extract<31:24>(v6841)
  t772 = extract<23:16>(v6841)
  t773 = extract<15:8>(v6841)
  t774 = extract<63:56>(v6837)
  t775 = extract<55:48>(v6837)
  t776 = extract<47:40>(v6837)
  t777 = extract<39:32>(v6837)
  t778 = extract<31:24>(v6837)
  t779 = extract<23:16>(v6837)
  t780 = extract<15:8>(v6837)
  t781 = extract<63:56>(v6795)
  t782 = extract<55:48>(v6795)
  t783 = extract<47:40>(v6795)
  t784 = extract<39:32>(v6795)
  t785 = extract<31:24>(v6795)
  t786 = extract<23:16>(v6795)
  t787 = extract<15:8>(v6795)
  t788 = extract<63:56>(v6851)
  t789 = extract<55:48>(v6851)
  t790 = extract<47:40>(v6851)
  t791 = extract<39:32>(v6851)
  t792 = extract<31:24>(v6851)
  t793 = extract<23:16>(v6851)
  t794 = extract<15:8>(v6851)
  t795 = extract<63:56>(v6829)
  t796 = extract<55:48>(v6829)
  t797 = extract<47:40>(v6829)
  t798 = extract<39:32>(v6829)
  t799 = extract<31:24>(v6829)
  t800 = extract<23:16>(v6829)
  t801 = extract<15:8>(v6829)
  t802 = extract<63:56>(v7038)
  t803 = extract<55:48>(v7038)
  t804 = extract<47:40>(v7038)
  t805 = extract<39:32>(v7038)
  t806 = extract<31:24>(v7038)
  t807 = extract<23:16>(v7038)
  t808 = extract<15:8>(v7038)
  t809 = (v7038 - 0xf)
  t810 = (v7038 - 0x20)
  t811 = extract<63:56>(v7170)
  t812 = extract<55:48>(v7170)
  t813 = extract<47:40>(v7170)
  t814 = extract<39:32>(v7170)
  t815 = extract<31:24>(v7170)
  t816 = extract<23:16>(v7170)
  t817 = extract<15:8>(v7170)
  t818 = extract<63:56>(v7207)
  t819 = extract<55:48>(v7207)
  t820 = extract<47:40>(v7207)
  t821 = extract<39:32>(v7207)
  t822 = extract<31:24>(v7207)
  t823 = extract<23:16>(v7207)
  t824 = extract<15:8>(v7207)
  t825 = (v7207 - 0xf)
  t826 = (extract<31:0>(v7023) * 0x72eb10ff)
  t827 = (v7328 ^ 0x46b57ff6)
  t828 = (extract<31:0>(v7023) * 0xda0d0794)
  t829 = (v7341 ^ 0x91ae1c25)
  t830 = (extract<31:0>(v7023) * 0xe8fe9569)
  t831 = (v7354 ^ 0xc8051715)
  t832 = (extract<31:0>(v7023) * 0x1433067)
  t833 = (v7367 ^ 0x26a7889f)
  t834 = extract<31:0>((v7023 + v7023))
  t835 = extract<31:0>((v7381 + (v7381 * 0x4)))
  t836 = (v7383 ^ 0x17)
  t837 = (v7333 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t838 = (v7421 ^ v7333)
  t839 = (v7429 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t840 = (v7441 ^ v7429)
  t841 = (v7449 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t842 = (v7461 ^ v7449)
  t843 = (0xb0166c14 ^ v7479)
  t844 = extract<31:24>(v7488)
  t845 = extract<23:16>(v7488)
  t846 = extract<15:8>(v7488)
  t847 = (v7515 - v7415)
  t848 = (v7479 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t849 = (v7535 ^ v7479)
  t850 = (v7543 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t851 = (v7555 ^ v7543)
  t852 = (v7563 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t853 = (v7575 ^ v7563)
  t854 = (0xcbf090bb ^ v7593)
  t855 = extract<31:24>(v7602)
  t856 = extract<23:16>(v7602)
  t857 = extract<15:8>(v7602)
  t858 = extract<7:0>(v7602)
  t859 = (v7629 - v7415)
  t860 = (v7593 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t861 = (v7649 ^ v7593)
  t862 = (v7657 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t863 = (v7669 ^ v7657)
  t864 = (v7677 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t865 = (v7689 ^ v7677)
  t866 = (0x4e1a41d1 ^ v7707)
  t867 = extract<31:24>(v7716)
  t868 = extract<23:16>(v7716)
  t869 = extract<15:8>(v7716)
  t870 = extract<7:0>(v7716)
  t871 = (v7743 - v7415)
  t872 = extract<63:56>(v6977)
  t873 = extract<55:48>(v6977)
  t874 = extract<47:40>(v6977)
  t875 = extract<39:32>(v6977)
  t876 = extract<31:24>(v6977)
  t877 = extract<23:16>(v6977)
  t878 = extract<15:8>(v6977)
  t879 = (v7790 - 0xf)
  t880 = (v7790 - 0x20)
  t881 = (extract<31:0>(v7023) * 0x735636a7)
  t882 = (v7892 ^ 0xf9d6b242)
  t883 = (extract<31:0>(v7023) * 0x56758913)
  t884 = (v7905 ^ 0x9a80b5bb)
  t885 = (extract<31:0>(v7023) * 0x2d69bbc7)
  t886 = (v7918 ^ 0xb1cb2002)
  t887 = extract<31:0>((v7023 + (v7023 * 0x8)))
  t888 = (v7931 ^ 0x16)
  t889 = extract<63:56>(v7023)
  t890 = extract<55:48>(v7023)
  t891 = extract<47:40>(v7023)
  t892 = extract<39:32>(v7023)
  t893 = extract<31:24>(v7023)
  t894 = extract<23:16>(v7023)
  t895 = extract<15:8>(v7023)
  t896 = (v7897 * v7910)
  t897 = (v7968 + v7923)
  t898 = (0xd0629edc ^ v7982)
  t899 = extract<31:24>(v7991)
  t900 = extract<23:16>(v7991)
  t901 = extract<15:8>(v7991)
  t902 = (v8018 - v7966)
  t903 = (v7982 * v7910)
  t904 = (v8034 + v7923)
  t905 = (0x247e9687 ^ v8048)
  t906 = extract<31:24>(v8057)
  t907 = extract<23:16>(v8057)
  t908 = extract<15:8>(v8057)
  t909 = extract<7:0>(v8057)
  t910 = (v8084 - v7966)
  t911 = (v8048 * v7910)
  t912 = (v8100 + v7923)
  t913 = (0x4c82dad3 ^ v8114)
  t914 = extract<31:24>(v8123)
  t915 = extract<23:16>(v8123)
  t916 = extract<15:8>(v8123)
  t917 = (v8150 - v7966)
  t918 = (v8114 * v7910)
  t919 = (v8166 + v7923)
  t920 = (0x130016ea ^ v8180)
  t921 = extract<31:24>(v8189)
  t922 = extract<23:16>(v8189)
  t923 = extract<15:8>(v8189)
  t924 = extract<7:0>(v8189)
  t925 = (v8216 - v7966)
  t926 = (v8180 * v7910)
  t927 = (v8232 + v7923)
  t928 = (0x78343b6d ^ v8246)
  t929 = extract<31:24>(v8255)
  t930 = extract<23:16>(v8255)
  t931 = extract<15:8>(v8255)
  t932 = extract<7:0>(v8255)
  t933 = (v8282 - v7966)
  t934 = (v8246 * v7910)
  t935 = (v8298 + v7923)
  t936 = (0x73aa88df ^ v8312)
  t937 = extract<31:24>(v8321)
  t938 = extract<23:16>(v8321)
  t939 = extract<15:8>(v8321)
  t940 = extract<7:0>(v8321)
  t941 = (v8348 - v7966)
  t942 = extract<63:56>(v8376)
  t943 = extract<55:48>(v8376)
  t944 = extract<47:40>(v8376)
  t945 = extract<39:32>(v8376)
  t946 = extract<31:24>(v8376)
  t947 = extract<23:16>(v8376)
  t948 = extract<15:8>(v8376)
  t949 = (v8376 - 0xf)
  t950 = (v8376 - 0x20)
  t951 = (v8401 - v8391)
  t952 = (v8401 - v8458)
  t953 = (v8376 - 0x800)
  t954 = (v8376 - 0x80)
  t955 = (extract<31:0>(v8368) * 0xfb55ff2c)
  t956 = (v8654 ^ 0xc544a7cd)
  t957 = (extract<31:0>(v8368) * 0xb6416615)
  t958 = (0x96b486c9 ^ v8659)
  t959 = (v8659 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t960 = extract<31:24>(v8691)
  t961 = extract<23:16>(v8691)
  t962 = extract<15:8>(v8691)
  t963 = (v8705 ^ v8659)
  t964 = (v8728 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t965 = (v8740 ^ v8728)
  t966 = (v8667 ^ v8748)
  t967 = (v8748 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t968 = (v8768 ^ v8758)
  t969 = (v8776 ^ 0xdcf2c495)
  t970 = (v8794 - v8685)
  t971 = (0xd1cf9b46 ^ v8784)
  t972 = (v8784 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t973 = extract<31:24>(v8814)
  t974 = extract<23:16>(v8814)
  t975 = extract<15:8>(v8814)
  t976 = extract<7:0>(v8814)
  t977 = (v8828 ^ v8784)
  t978 = (v8851 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t979 = (v8863 ^ v8851)
  t980 = (v8667 ^ v8871)
  t981 = (v8871 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t982 = (v8891 ^ v8881)
  t983 = (v8899 ^ 0xdcf2c495)
  t984 = (v8917 - v8685)
  t985 = (0x93d1084b ^ v8907)
  t986 = (v8907 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t987 = extract<31:24>(v8937)
  t988 = extract<23:16>(v8937)
  t989 = extract<15:8>(v8937)
  t990 = extract<7:0>(v8937)
  t991 = (v8951 ^ v8907)
  t992 = (v8974 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t993 = (v8986 ^ v8974)
  t994 = (v8667 ^ v8994)
  t995 = (v8994 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t996 = (v9014 ^ v9004)
  t997 = (v9022 ^ 0xdcf2c495)
  t998 = (v9040 - v8685)
  t999 = (0x52d80037 ^ v9030)
  t1000 = (v9030 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1001 = extract<31:24>(v9060)
  t1002 = extract<23:16>(v9060)
  t1003 = extract<15:8>(v9060)
  t1004 = extract<7:0>(v9060)
  t1005 = (v9074 ^ v9030)
  t1006 = (v9097 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1007 = (v9109 ^ v9097)
  t1008 = (v8667 ^ v9117)
  t1009 = (v9117 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1010 = (v9137 ^ v9127)
  t1011 = (v9145 ^ 0xdcf2c495)
  t1012 = (v9163 - v8685)
  t1013 = (0x98c1b58c ^ v9153)
  t1014 = (v9153 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1015 = extract<31:24>(v9183)
  t1016 = extract<23:16>(v9183)
  t1017 = extract<15:8>(v9183)
  t1018 = (v9197 ^ v9153)
  t1019 = (v9220 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1020 = (v9232 ^ v9220)
  t1021 = (v8667 ^ v9240)
  t1022 = (v9240 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1023 = (v9260 ^ v9250)
  t1024 = (v9268 ^ 0xdcf2c495)
  t1025 = (v9286 - v8685)
  t1026 = (0x73e2ae8b ^ v9276)
  t1027 = (v9276 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1028 = extract<31:24>(v9306)
  t1029 = extract<23:16>(v9306)
  t1030 = extract<15:8>(v9306)
  t1031 = extract<7:0>(v9306)
  t1032 = (v9320 ^ v9276)
  t1033 = (v9343 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1034 = (v9355 ^ v9343)
  t1035 = (v8667 ^ v9363)
  t1036 = (v9363 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1037 = (v9383 ^ v9373)
  t1038 = (v9391 ^ 0xdcf2c495)
  t1039 = (v9409 - v8685)
  t1040 = (0x3fbe9c9a ^ v9399)
  t1041 = (v9399 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1042 = extract<31:24>(v9429)
  t1043 = extract<23:16>(v9429)
  t1044 = extract<15:8>(v9429)
  t1045 = extract<7:0>(v9429)
  t1046 = (v9443 ^ v9399)
  t1047 = (v9466 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1048 = (v9478 ^ v9466)
  t1049 = (v8667 ^ v9486)
  t1050 = (v9486 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1051 = (v9506 ^ v9496)
  t1052 = (v9514 ^ 0xdcf2c495)
  t1053 = (v9532 - v8685)
  t1054 = (0x80a3e660 ^ v9522)
  t1055 = (v9522 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1056 = extract<31:24>(v9552)
  t1057 = extract<23:16>(v9552)
  t1058 = extract<15:8>(v9552)
  t1059 = extract<7:0>(v9552)
  t1060 = (v9566 ^ v9522)
  t1061 = (v9589 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1062 = (v9601 ^ v9589)
  t1063 = (v8667 ^ v9609)
  t1064 = (v9609 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1065 = (v9629 ^ v9619)
  t1066 = (v9637 ^ 0xdcf2c495)
  t1067 = (v9655 - v8685)
  t1068 = (0xd7f7d5d8 ^ v9645)
  t1069 = (v9645 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1070 = extract<31:24>(v9675)
  t1071 = extract<23:16>(v9675)
  t1072 = extract<15:8>(v9675)
  t1073 = (v9689 ^ v9645)
  t1074 = (v9712 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1075 = (v9724 ^ v9712)
  t1076 = (v8667 ^ v9732)
  t1077 = (v9732 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1078 = (v9752 ^ v9742)
  t1079 = (v9760 ^ 0xdcf2c495)
  t1080 = (v9778 - v8685)
  t1081 = (0xb0c9eecc ^ v9768)
  t1082 = (v9768 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1083 = extract<31:24>(v9798)
  t1084 = extract<15:8>(v9798)
  t1085 = extract<7:0>(v9798)
  t1086 = (v9812 ^ v9768)
  t1087 = (v9835 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1088 = (v9847 ^ v9835)
  t1089 = (v8667 ^ v9855)
  t1090 = (v9855 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1091 = (v9875 ^ v9865)
  t1092 = (v9883 ^ 0xdcf2c495)
  t1093 = (v9901 - v8685)
  t1094 = (0x1557ecfd ^ v9891)
  t1095 = (v9891 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1096 = extract<31:24>(v9921)
  t1097 = extract<23:16>(v9921)
  t1098 = extract<15:8>(v9921)
  t1099 = extract<7:0>(v9921)
  t1100 = (v9935 ^ v9891)
  t1101 = (v9958 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1102 = (v9970 ^ v9958)
  t1103 = (v8667 ^ v9978)
  t1104 = (v9978 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1105 = (v9998 ^ v9988)
  t1106 = (v10006 ^ 0xdcf2c495)
  t1107 = (v10024 - v8685)
  t1108 = (0x64148603 ^ v10014)
  t1109 = (v10014 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1110 = extract<31:24>(v10044)
  t1111 = extract<23:16>(v10044)
  t1112 = extract<15:8>(v10044)
  t1113 = extract<7:0>(v10044)
  t1114 = (v10058 ^ v10014)
  t1115 = (v10081 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1116 = (v10093 ^ v10081)
  t1117 = (v8667 ^ v10101)
  t1118 = (v10101 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1119 = (v10121 ^ v10111)
  t1120 = (v10129 ^ 0xdcf2c495)
  t1121 = (v10147 - v8685)
  t1122 = (0x130db3f2 ^ v10137)
  t1123 = (v10137 << (zext<32>(extract<7:0>(v7346)) & 0x1f))
  t1124 = extract<31:24>(v10167)
  t1125 = extract<23:16>(v10167)
  t1126 = extract<15:8>(v10167)
  t1127 = extract<7:0>(v10167)
  t1128 = (v10181 ^ v10137)
  t1129 = (v10204 >> (zext<32>(extract<7:0>(v7359)) & 0x1f))
  t1130 = (v10216 ^ v10204)
  t1131 = (v8667 ^ v10224)
  t1132 = (v10224 << (zext<32>(extract<7:0>(v7372)) & 0x1f))
  t1133 = (v10244 ^ v10234)
  t1134 = (v10252 ^ 0xdcf2c495)
  t1135 = (v10270 - v8685)
  t1136 = (extract<31:0>(v10312) * 0x301245d8)
  t1137 = (v10327 ^ 0x292e1936)
  t1138 = (extract<31:0>(v10312) * 0x330e5ae1)
  t1139 = (v10340 ^ 0x4b32f00a)
  t1140 = (0x86 ^ extract<7:0>(v10332))
  t1141 = (v10332 >> (zext<32>(extract<7:0>(v10345)) & 0x1f))
  t1142 = (v10388 - v8364)
  t1143 = (0xa8 ^ extract<7:0>(v10370))
  t1144 = (v10370 >> (zext<32>(extract<7:0>(v10345)) & 0x1f))
  t1145 = (v10439 - v8364)
  t1146 = (extract<31:0>(v10457) * 0x722bfcb1)
  t1147 = (v10481 ^ 0x934646a6)
  t1148 = extract<63:56>(v7402)
  t1149 = extract<55:48>(v7402)
  t1150 = extract<47:40>(v7402)
  t1151 = extract<39:32>(v7402)
  t1152 = extract<31:24>(v7402)
  t1153 = extract<23:16>(v7402)
  t1154 = extract<15:8>(v7402)
  t1155 = extract<63:56>(v7360)
  t1156 = extract<55:48>(v7360)
  t1157 = extract<47:40>(v7360)
  t1158 = extract<39:32>(v7360)
  t1159 = extract<31:24>(v7359)
  t1160 = extract<23:16>(v7359)
  t1161 = extract<15:8>(v7359)
  t1162 = extract<63:56>(v10457)
  t1163 = extract<55:48>(v10457)
  t1164 = extract<47:40>(v10457)
  t1165 = extract<39:32>(v10457)
  t1166 = extract<31:24>(v10457)
  t1167 = extract<23:16>(v10457)
  t1168 = extract<15:8>(v10457)
  t1169 = extract<63:56>(v10465)
  t1170 = extract<55:48>(v10465)
  t1171 = extract<47:40>(v10465)
  t1172 = extract<39:32>(v10465)
  t1173 = extract<31:24>(v10465)
  t1174 = extract<23:16>(v10465)
  t1175 = extract<15:8>(v10465)
  t1176 = extract<63:56>(v7347)
  t1177 = extract<55:48>(v7347)
  t1178 = extract<47:40>(v7347)
  t1179 = extract<39:32>(v7347)
  t1180 = extract<31:24>(v7346)
  t1181 = extract<23:16>(v7346)
  t1182 = extract<15:8>(v7346)
  t1183 = extract<63:56>(v7373)
  t1184 = extract<55:48>(v7373)
  t1185 = extract<47:40>(v7373)
  t1186 = extract<39:32>(v7373)
  t1187 = extract<31:24>(v7372)
  t1188 = extract<23:16>(v7372)
  t1189 = extract<15:8>(v7372)
  t1190 = extract<63:56>(v10722)
  t1191 = extract<55:48>(v10722)
  t1192 = extract<47:40>(v10722)
  t1193 = extract<39:32>(v10722)
  t1194 = extract<31:24>(v10486)
  t1195 = extract<23:16>(v10486)
  t1196 = extract<15:8>(v10486)
  t1197 = (extract<31:0>(v10702) * 0xffffffcc)
  t1198 = extract<63:56>(v11046)
  t1199 = extract<55:48>(v11046)
  t1200 = extract<47:40>(v11046)
  t1201 = extract<39:32>(v11046)
  t1202 = extract<31:24>(v11046)
  t1203 = extract<23:16>(v11046)
  t1204 = extract<15:8>(v11046)
  t1205 = extract<63:56>(v11039)
  t1206 = extract<55:48>(v11039)
  t1207 = extract<47:40>(v11039)
  t1208 = extract<39:32>(v11039)
  t1209 = extract<31:24>(v11039)
  t1210 = extract<23:16>(v11039)
  t1211 = extract<15:8>(v11039)
  t1212 = (v11199 & v11184)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180055d37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181357624: mov rbp, rsp
    rbp = v2783;

    // 0x18135762e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181357636: mov r15, qword ptr [r12 + 0x38]
    r15 = v2050;

    // 0x18135763b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x181357643: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x181357692: setb bl
    rbx = t1;

    // 0x181357698: or bl, al
    rbx = t2;

    // 0x1813576a1: mov rcx, r13
    rcx = v2916;

    // 0x1813576a7: mov rsi, rcx
    rsi = v2920;

    // 0x1813576bd: imul r8, rdi
    r8 = v2940;

    // 0x1813576c7: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1813576d0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813576d9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813576e5: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813576f1: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813576f9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x181357705: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x181357735: mov r8, rsi
    r8 = v3063;

    // 0x18135773b: imul rsi, rdi
    rsi = v3073;

    // 0x181357771: mov rbx, r9
    rbx = v2820;

    // 0x1813577ac: mov r9, r10
    r9 = v2970;

    // 0x1813577af: sub r9, rax
    r9 = t3;

    // 0x1813577b2: add r9, r8
    r9 = t4;

    // 0x1813577b5: sub r13, rax
    r13 = t5;

    // 0x1813577bf: mov r8, rdi
    r8 = v3212;

    // 0x1813577c2: imul r8, r13
    r8 = v3241;

    // 0x1813577c6: sub r9, r8
    r9 = t6;

    // 0x1813577d3: add r10, r9
    r10 = t7;

    // 0x1813577d6: sub r13, r8
    r13 = t8;

    // 0x1813577d9: add r8, rax
    r8 = t9;

    // 0x1813577dc: mov rax, qword ptr [rbp - 8]
    rax = v2880;

    // 0x1813577e0: imul r10, rax
    r10 = v3276;

    // 0x1813577e4: add r8, r10
    r8 = t10;

    // 0x1813577eb: sub r13, r10
    r13 = t11;

    // 0x18135781c: imul r9, rax
    r9 = v3363;

    // 0x181357840: imul rdx, rdi
    rdx = v3412;

    // 0x18135785b: mov r14, qword ptr [rbp - 0x50]
    r14 = v3024;

    // 0x18135785f: mov r8, r14
    r8 = v3453;

    // 0x181357862: xor r8, rdx
    r8 = v3451;

    // 0x181357869: mov rcx, r8
    rcx = v3464;

    // 0x181357870: mov r9, r8
    r9 = v3464;

    // 0x181357887: mov rbx, r14
    rbx = v3453;

    // 0x18135788a: xor rbx, r10
    rbx = v3500;

    // 0x181357891: mov rcx, rbx
    rcx = v3511;

    // 0x181357898: mov r8, rbx
    r8 = v3511;

    // 0x1813578ba: mov rbx, r14
    rbx = v3453;

    // 0x1813578bd: xor rbx, r10
    rbx = v3562;

    // 0x1813578c4: mov rcx, rbx
    rcx = v3573;

    // 0x1813578cf: mov r12, rbx
    r12 = v3573;

    // 0x181357907: mov rbx, r14
    rbx = v3453;

    // 0x18135790a: xor rbx, r10
    rbx = v3650;

    // 0x181357911: mov rcx, rbx
    rcx = v3661;

    // 0x181357918: mov r12, rbx
    r12 = v3661;

    // 0x181357939: imul r13, qword ptr [rbp - 0x10]
    r13 = v3325;

    // 0x181357950: mov r10, r14
    r10 = v3453;

    // 0x181357953: xor r10, r9
    r10 = v3737;

    // 0x18135795a: mov rcx, r10
    rcx = v3748;

    // 0x181357961: mov r12, r10
    r12 = v3748;

    // 0x181357996: mov r10, r15
    r10 = v2818;

    // 0x181357999: xor r10, r8
    r10 = t12;

    // 0x18135799c: imul r10, r8
    r10 = t13;

    // 0x1813579a0: mov rcx, r10
    rcx = v3827;

    // 0x1813579a3: shr rcx, 0x3c
    rcx = t14;

    // 0x1813579a7: mov r9, r10
    r9 = v3827;

    // 0x1813579aa: shr r9, 0x20
    r9 = t15;

    // 0x1813579ae: shr r9, cl
    r9 = t16;

    // 0x1813579b5: xor r9, r10
    r9 = t17;

    // 0x1813579b8: imul r9, r8
    r9 = t18;

    // 0x1813579c6: mov r10, r15
    r10 = v2818;

    // 0x1813579c9: xor r10, r8
    r10 = t19;

    // 0x1813579cc: imul r10, r8
    r10 = t20;

    // 0x1813579d0: mov rcx, r10
    rcx = v3882;

    // 0x1813579d3: shr rcx, 0x3c
    rcx = t21;

    // 0x1813579d7: mov rdx, r10
    rdx = v3882;

    // 0x1813579da: shr rdx, 0x20
    rdx = t22;

    // 0x1813579de: shr rdx, cl
    rdx = t23;

    // 0x1813579e1: xor rdx, r10
    rdx = t24;

    // 0x1813579e4: imul rdx, r8
    rdx = t25;

    // 0x1813579e8: xor r9, rdx
    r9 = t26;

    // 0x1813579f5: xor r8, r9
    r8 = t27;

    // 0x181357a02: mov rbx, r15
    rbx = v2818;

    // 0x181357a05: xor rbx, r10
    rbx = t28;

    // 0x181357a08: imul rbx, r10
    rbx = t29;

    // 0x181357a0c: mov rcx, rbx
    rcx = v3949;

    // 0x181357a0f: shr rcx, 0x3c
    rcx = t30;

    // 0x181357a13: mov r9, rbx
    r9 = v3949;

    // 0x181357a16: shr r9, 0x20
    r9 = t31;

    // 0x181357a1a: shr r9, cl
    r9 = t32;

    // 0x181357a1d: xor r9, rbx
    r9 = t33;

    // 0x181357a20: imul r9, r10
    r9 = t34;

    // 0x181357a24: xor r9, rdx
    r9 = t35;

    // 0x181357a31: mov rbx, r15
    rbx = v2818;

    // 0x181357a34: xor rbx, r10
    rbx = t36;

    // 0x181357a37: imul rbx, r10
    rbx = t37;

    // 0x181357a3b: mov rcx, rbx
    rcx = v4007;

    // 0x181357a3e: shr rcx, 0x3c
    rcx = t38;

    // 0x181357a42: mov r12, rbx
    r12 = v4007;

    // 0x181357a45: shr r12, 0x20
    r12 = t39;

    // 0x181357a49: shr r12, cl
    r12 = t40;

    // 0x181357a56: xor rcx, r9
    rcx = t41;

    // 0x181357a59: or rcx, r8
    rcx = t42;

    // 0x181357a5c: xor r12, rbx
    r12 = t43;

    // 0x181357a5f: imul r12, r10
    r12 = t44;

    // 0x181357a63: xor r12, rdx
    r12 = t45;

    // 0x181357a70: xor r9, r12
    r9 = t46;

    // 0x181357a75: mov r12, qword ptr [rbp - 0x58]
    r12 = v2822;

    // 0x181357a8d: sub r8, rax
    r8 = v4090;

    // 0x181357a9b: imul r8, r10
    r8 = v4103;

    // 0x181357aa2: or r9, rcx
    r9 = t47;

    // 0x181357aa5: sete r10b
    r10 = t48;

    // 0x181357ab3: xor r15, r9
    r15 = t49;

    // 0x181357ab6: imul r15, r9
    r15 = t50;

    // 0x181357aba: mov rcx, r15
    rcx = v4153;

    // 0x181357abd: shr rcx, 0x3c
    rcx = t51;

    // 0x181357ac1: mov rbx, r15
    rbx = v4153;

    // 0x181357ac4: shr rbx, 0x20
    rbx = t52;

    // 0x181357ac8: shr rbx, cl
    rbx = t53;

    // 0x181357acb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3176;

    // 0x181357acf: mov r14, qword ptr [rbp - 0x18]
    r14 = v3096;

    // 0x181357ad7: and r10d, edi
    r10 = t54;

    // 0x181357ae1: xor rbx, r15
    rbx = t55;

    // 0x181357ae4: imul rbx, r9
    rbx = t56;

    // 0x181357ae8: xor rbx, rdx
    rbx = t57;

    // 0x181357af2: add r8, rax
    r8 = v4124;

    // 0x181357af5: mov rax, rbx
    rax = v4227;

    // 0x181357af8: sub rax, r8
    rax = t58;

    // 0x181357b05: add rcx, rax
    rcx = t59;

    // 0x181357b08: imul rcx, r10
    rcx = t60;

    // 0x181357b0c: add rcx, r8
    rcx = t61;

    // 0x181357b0f: mov r9, rcx
    r9 = v4277;

    // 0x181357b1c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3009;

    // 0x181357b20: mov rdi, rbx
    rdi = v4289;

    // 0x181357b23: xor rdi, rsi
    rdi = t62;

    // 0x181357b26: imul rdi, rsi
    rdi = t63;

    // 0x181357b2a: mov rcx, rdi
    rcx = v4300;

    // 0x181357b2d: shr rcx, 0x3c
    rcx = t64;

    // 0x181357b31: mov rdx, rdi
    rdx = v4300;

    // 0x181357b34: shr rdx, 0x20
    rdx = t65;

    // 0x181357b38: shr rdx, cl
    rdx = t66;

    // 0x181357b45: mov r10, rbx
    r10 = v4289;

    // 0x181357b48: xor r10, r8
    r10 = t67;

    // 0x181357b4b: imul r10, r8
    r10 = t68;

    // 0x181357b4f: mov rcx, r10
    rcx = v4340;

    // 0x181357b52: shr rcx, 0x3c
    rcx = t69;

    // 0x181357b56: mov rax, r10
    rax = v4340;

    // 0x181357b59: shr rax, 0x20
    rax = t70;

    // 0x181357b5d: shr rax, cl
    rax = t71;

    // 0x181357b60: xor rdx, rdi
    rdx = t72;

    // 0x181357b63: imul rdx, rsi
    rdx = t73;

    // 0x181357b67: xor rax, r10
    rax = t74;

    // 0x181357b6a: imul rax, r8
    rax = t75;

    // 0x181357b6e: xor rdx, rax
    rdx = t76;

    // 0x181357b7b: xor rsi, rdx
    rsi = t77;

    // 0x181357b88: mov rdi, rbx
    rdi = v4289;

    // 0x181357b8b: xor rdi, rdx
    rdi = t78;

    // 0x181357b8e: imul rdi, rdx
    rdi = t79;

    // 0x181357b92: mov rcx, rdi
    rcx = v4418;

    // 0x181357b95: shr rcx, 0x3c
    rcx = t80;

    // 0x181357b99: mov r8, rdi
    r8 = v4418;

    // 0x181357b9c: shr r8, 0x20
    r8 = t81;

    // 0x181357ba0: shr r8, cl
    r8 = t82;

    // 0x181357ba3: xor r8, rdi
    r8 = t83;

    // 0x181357ba6: imul r8, rdx
    r8 = t84;

    // 0x181357baa: xor r8, rax
    r8 = t85;

    // 0x181357bb7: xor rdx, r8
    rdx = t86;

    // 0x181357bbd: mov r15, r12
    r15 = v4081;

    // 0x181357bc0: mov r10, qword ptr [rbp - 8]
    r10 = v2880;

    // 0x181357bd1: sub rdi, r9
    rdi = t87;

    // 0x181357bde: imul rdi, rcx
    rdi = v4489;

    // 0x181357be2: mov r12, rdi
    r12 = v4510;

    // 0x181357be5: or rdx, rsi
    rdx = t88;

    // 0x181357bef: sete dl
    rdx = t89;

    // 0x181357bfc: mov rdi, rbx
    rdi = v4289;

    // 0x181357bff: xor rdi, rsi
    rdi = t90;

    // 0x181357c02: imul rdi, rsi
    rdi = t91;

    // 0x181357c06: mov rcx, rdi
    rcx = v4547;

    // 0x181357c09: shr rcx, 0x3c
    rcx = t92;

    // 0x181357c0d: mov r8, rdi
    r8 = v4547;

    // 0x181357c10: shr r8, 0x20
    r8 = t93;

    // 0x181357c14: shr r8, cl
    r8 = t94;

    // 0x181357c17: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3306;

    // 0x181357c20: and dl, r10b
    rdx = t95;

    // 0x181357c23: xor r8, rdi
    r8 = t96;

    // 0x181357c26: imul r8, rsi
    r8 = t97;

    // 0x181357c2a: xor r8, rax
    r8 = t98;

    // 0x181357c39: xor rcx, r8
    rcx = t99;

    // 0x181357c43: sete sil
    rsi = t100;

    // 0x181357c47: mov r10, rsi
    r10 = v4641;

    // 0x181357c54: mov r8, rbx
    r8 = v4289;

    // 0x181357c57: xor r8, rsi
    r8 = t101;

    // 0x181357c5a: imul r8, rsi
    r8 = t102;

    // 0x181357c5e: mov rcx, r8
    rcx = v4656;

    // 0x181357c61: shr rcx, 0x3c
    rcx = t103;

    // 0x181357c65: mov rdi, r8
    rdi = v4656;

    // 0x181357c68: shr rdi, 0x20
    rdi = t104;

    // 0x181357c6c: shr rdi, cl
    rdi = t105;

    // 0x181357c6f: movzx ecx, dl
    rcx = t106;

    // 0x181357c72: and r10d, ecx
    r10 = t107;

    // 0x181357c75: mov rbx, r10
    rbx = v4690;

    // 0x181357c7c: xor rdi, r8
    rdi = t108;

    // 0x181357c7f: imul rdi, rsi
    rdi = t109;

    // 0x181357c83: xor rdi, rax
    rdi = t110;

    // 0x181357c86: sub rdi, r9
    rdi = t111;

    // 0x181357c89: sub rdi, r12
    rdi = t112;

    // 0x181357c8c: mov r14, r12
    r14 = v4514;

    // 0x181357c99: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3024;

    // 0x181357c9d: mov rdx, rsi
    rdx = v4748;

    // 0x181357ca0: xor rdx, rax
    rdx = v4746;

    // 0x181357ca7: mov rcx, rdx
    rcx = v4759;

    // 0x181357cae: mov r8, rdx
    r8 = v4759;

    // 0x181357cc2: add r10, rdi
    r10 = t113;

    // 0x181357cd6: mov rdi, rsi
    rdi = v4748;

    // 0x181357cd9: mov r12, rsi
    r12 = v4748;

    // 0x181357cdc: xor rdi, rdx
    rdi = v4809;

    // 0x181357ce3: mov rcx, rdi
    rcx = v4822;

    // 0x181357cea: mov rax, rdi
    rax = v4822;

    // 0x181357d15: mov r8, rsi
    r8 = v4748;

    // 0x181357d18: xor r8, rdi
    r8 = v4878;

    // 0x181357d1f: mov rcx, r8
    rcx = v4889;

    // 0x181357d26: mov r11, r8
    r11 = v4889;

    // 0x181357d47: imul r10, rbx
    r10 = t114;

    // 0x181357d4b: mov rsi, r15
    rsi = v4476;

    // 0x181357d50: mov r15, qword ptr [rbp - 0x10]
    r15 = v2850;

    // 0x181357d57: lea r8, [r14 + r10]
    r8 = t115;

    // 0x181357d62: mov r13, r14
    r13 = v4744;

    // 0x181357d6c: mov rdi, r9
    rdi = v4285;

    // 0x181357d73: lea r14, [r9 + r8]
    r14 = t116;

    // 0x181357d81: sub r9, r14
    r9 = t117;

    // 0x181357d8c: imul r9, r8
    r9 = v5005;

    // 0x181357da0: mov r11, r12
    r11 = v4813;

    // 0x181357da3: xor r11, r8
    r11 = v5039;

    // 0x181357daa: mov rcx, r11
    rcx = v5050;

    // 0x181357db1: mov rbx, r11
    rbx = v5050;

    // 0x181357ddc: mov r15, r8
    r15 = v5121;

    // 0x181357de9: mov r11, r12
    r11 = v4813;

    // 0x181357dec: xor r11, r8
    r11 = v5125;

    // 0x181357df3: mov rcx, r11
    rcx = v5136;

    // 0x181357dfa: mov rbx, r11
    rbx = v5136;

    // 0x181357e1c: mov rax, rbx
    rax = v5196;

    // 0x181357e1f: sub rax, rdi
    rax = t118;

    // 0x181357e22: sub rax, r13
    rax = t119;

    // 0x181357e25: sub rax, r10
    rax = t120;

    // 0x181357e28: sub rax, r9
    rax = t121;

    // 0x181357e35: add r13, rax
    r13 = t122;

    // 0x181357e4c: mov rbx, rsi
    rbx = v4949;

    // 0x181357e53: lea rax, [r9 + r13]
    rax = v5026;

    // 0x181357e5b: add r14, rax
    r14 = t123;

    // 0x181357e68: mov r11, r12
    r11 = v4813;

    // 0x181357e6b: xor r11, r8
    r11 = v5304;

    // 0x181357e72: mov rcx, r11
    rcx = v5315;

    // 0x181357e79: mov rdx, r11
    rdx = v5315;

    // 0x181357e8d: sub rdi, r14
    rdi = t124;

    // 0x181357ea1: mov r14, r12
    r14 = v4813;

    // 0x181357ea4: xor r14, r11
    r14 = v5365;

    // 0x181357eab: mov rcx, r14
    rcx = v5376;

    // 0x181357eb2: mov r8, r14
    r8 = v5376;

    // 0x181357ed0: mov r14, r12
    r14 = v4813;

    // 0x181357ed3: mov rax, r12
    rax = v4813;

    // 0x181357ed6: xor r14, r11
    r14 = v5423;

    // 0x181357edd: mov rcx, r14
    rcx = v5436;

    // 0x181357ee4: mov r12, r14
    r12 = v5436;

    // 0x181357f31: mov rsi, rax
    rsi = v5427;

    // 0x181357f34: xor rax, r11
    rax = v5525;

    // 0x181357f3b: mov rcx, rax
    rcx = v5536;

    // 0x181357f42: mov r14, rax
    r14 = v5536;

    // 0x181357f49: shr r14, cl
    r14 = v5551;

    // 0x181357f77: xor rsi, rax
    rsi = v5609;

    // 0x181357f7e: mov rcx, rsi
    rcx = v5618;

    // 0x181357f85: mov r14, rsi
    r14 = v5618;

    // 0x181357fa0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4285;

    // 0x181357fa4: sub r14, rcx
    r14 = t125;

    // 0x181357fa7: sub r14, qword ptr [rbp - 0x88]
    r14 = t126;

    // 0x181357fae: sub r14, r10
    r14 = t127;

    // 0x181357fb1: sub r14, r9
    r14 = t128;

    // 0x181357fb4: sub r14, r13
    r14 = v5700;

    // 0x181357fb7: sub r14, rdi
    r14 = v5708;

    // 0x181357fc4: add rax, r14
    rax = t129;

    // 0x181357fc7: mov r10, qword ptr [rbp - 0x68]
    r10 = v2805;

    // 0x181357fcb: mov r9, rcx
    r9 = v5674;

    // 0x181357fce: add r9, r10
    r9 = t130;

    // 0x181357fd1: add r9, qword ptr [rbp - 0x90]
    r9 = t131;

    // 0x181357fd8: add r9, qword ptr [rbp - 0x80]
    r9 = t132;

    // 0x181357fdc: add r9, rdi
    r9 = v5754;

    // 0x181357fed: add r9, rcx
    r9 = t133;

    // 0x181357ff0: add r9, rax
    r9 = v5776;

    // 0x181357ff3: mov rdi, r9
    rdi = v5784;

    // 0x181358007: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2983;

    // 0x18135800b: sub rax, rsi
    rax = t134;

    // 0x181358018: add rdx, rax
    rdx = t135;

    // 0x18135801b: mov rax, qword ptr [rbp - 8]
    rax = v4690;

    // 0x18135801f: or rax, qword ptr [rbp - 0x98]
    rax = t136;

    // 0x18135802a: imul rdx, rax
    rdx = t137;

    // 0x18135803b: mov r8, rbx
    r8 = v5279;

    // 0x18135803e: sub rax, rsi
    rax = t138;

    // 0x181358041: sub rax, rdx
    rax = t139;

    // 0x18135804e: add rcx, rax
    rcx = t140;

    // 0x181358051: mov rax, qword ptr [rbp - 0x10]
    rax = v5167;

    // 0x181358055: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5013;

    // 0x181358059: or rax, rbx
    rax = v5897;

    // 0x18135805c: imul rcx, rax
    rcx = v5887;

    // 0x181358060: add rcx, rdx
    rcx = t141;

    // 0x181358063: or r11, r12
    r11 = v5510;

    // 0x181358066: add rsi, rcx
    rsi = t142;

    // 0x181358069: neg rcx
    rcx = t143;

    // 0x181358070: add rcx, rsi
    rcx = v5925;

    // 0x181358084: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2996;

    // 0x181358088: sub rdx, rsi
    rdx = t144;

    // 0x181358095: add r14, rdx
    r14 = t145;

    // 0x18135809b: mov r15, r8
    r15 = v5867;

    // 0x1813580a7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4623;

    // 0x1813580ae: or rsi, qword ptr [rbp - 0xa8]
    rsi = t146;

    // 0x1813580bf: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3432;

    // 0x1813580c6: mov rsi, qword ptr [rsi + r9]
    rsi = v3385;

    // 0x1813580ce: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1813580d9: setne cl
    rcx = t147;

    // 0x1813580dc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3115;

    // 0x1813580e0: add rdi, qword ptr [rbp - 0xd8]
    rdi = t148;

    // 0x1813580e7: or cl, r8b
    rcx = t147;

    // 0x1813580ea: and cl, dl
    rcx = t149;

    // 0x1813580ec: movzx r13d, cl
    r13 = t150;

    // 0x1813580f0: or rax, r13
    rax = t151;

    // 0x1813580f3: imul rdi, rax
    rdi = t152;

    // 0x181358104: mov rcx, rax
    rcx = v6101;

    // 0x18135810b: mov rax, qword ptr [rbp - 0x78]
    rax = v2970;

    // 0x181358133: add rax, qword ptr [rbp - 0xb8]
    rax = t153;

    // 0x18135813a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4111;

    // 0x181358141: imul r15, rdx
    r15 = v6162;

    // 0x181358145: sub rax, r15
    rax = t154;

    // 0x181358152: add rsi, rax
    rsi = t155;

    // 0x181358155: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4198;

    // 0x18135815c: imul rsi, r12
    rsi = t156;

    // 0x181358160: or r12, rdx
    r12 = t157;

    // 0x181358173: imul rax, r12
    rax = t158;

    // 0x181358181: add r10, rax
    r10 = t159;

    // 0x181358184: imul r10, qword ptr [rbp - 8]
    r10 = t160;

    // 0x181358189: sub rax, r10
    rax = t161;

    // 0x181358196: add r9, rax
    r9 = t162;

    // 0x181358199: mov rcx, rbx
    rcx = v5897;

    // 0x18135819c: imul r9, rbx
    r9 = v6253;

    // 0x1813581a0: sub rax, r9
    rax = t163;

    // 0x1813581ad: lea rdx, [rax + r8]
    rdx = t164;

    // 0x1813581b1: add rdx, 0x61ec5
    rdx = t165;

    // 0x1813581b8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5167;

    // 0x1813581c4: sub rax, rdx
    rax = v6267;

    // 0x1813581d1: add r8, rax
    r8 = t166;

    // 0x1813581d4: mov rax, qword ptr [rbp - 0xe8]
    rax = v3134;

    // 0x1813581db: mov rdx, rdi
    rdx = v6095;

    // 0x1813581de: sub rax, rdi
    rax = t167;

    // 0x1813581e9: or r11, rcx
    r11 = v6261;

    // 0x1813581ec: or r13, rbx
    r13 = v6086;

    // 0x1813581ef: or r13, r11
    r13 = t168;

    // 0x181358200: imul r14, r13
    r14 = t169;

    // 0x181358204: add r11, r14
    r11 = t170;

    // 0x181358207: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x181358212: mov r11, rdx
    r11 = v6324;

    // 0x181358215: add r11, qword ptr [rbp - 0x70]
    r11 = t171;

    // 0x181358219: add r11, rax
    r11 = v6400;

    // 0x18135822d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2822;

    // 0x181358234: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3024;

    // 0x181358238: mov rax, qword ptr [rbp - 0xe0]
    rax = v2820;

    // 0x181358252: imul r14, r13
    r14 = t172;

    // 0x181358266: add r13, r14
    r13 = t173;

    // 0x18135827d: mov rax, qword ptr [rbp - 0x40]
    rax = v6021;

    // 0x181358291: imul r14, r12
    r14 = t174;

    // 0x181358295: add r14, rax
    r14 = t175;

    // 0x1813582a2: sub r11, r14
    r11 = t176;

    // 0x1813582a5: mov rax, rbx
    rax = v6287;

    // 0x1813582ac: add r11, r14
    r11 = v6542;

    // 0x1813582b6: mov r11, qword ptr [rbp - 0x68]
    r11 = v2805;

    // 0x1813582ba: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6101;

    // 0x1813582c8: sub r11, rsi
    r11 = t177;

    // 0x1813582cb: mov rbx, r11
    rbx = v6613;

    // 0x1813582d8: add r11, rbx
    r11 = t178;

    // 0x1813582e2: add r15, rsi
    r15 = t179;

    // 0x1813582ef: add rsi, r15
    rsi = t180;

    // 0x1813582f2: add rsi, r11
    rsi = v6655;

    // 0x1813582fc: mov rax, qword ptr [rbp - 0x48]
    rax = v6133;

    // 0x181358300: add rax, qword ptr [rbp - 0xc8]
    rax = v6682;

    // 0x181358318: imul rsi, r12
    rsi = t181;

    // 0x18135831c: add rsi, qword ptr [rbp - 0x78]
    rsi = t182;

    // 0x181358320: add rsi, r10
    rsi = t183;

    // 0x181358323: add rsi, r9
    rsi = t184;

    // 0x181358326: add rsi, qword ptr [rbp - 8]
    rsi = v6725;

    // 0x18135832a: add rsi, r8
    rsi = v6733;

    // 0x181358337: add rax, rsi
    rax = t185;

    // 0x18135833a: add rax, qword ptr [rbp - 0x18]
    rax = t186;

    // 0x18135833e: mov r12, rdi
    r12 = v6385;

    // 0x181358348: pop rbp
    rbp = v2057;

    // 0x1803d6c02: mov rsp, r12
    rsp = v6767;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5945;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6377;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6408;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6490;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1801d3e9d: mov rdi, rcx
    rdi = v6809;

    // 0x1801d3eaa: mov rdx, rcx
    rdx = v6809;

    // 0x1801d3ead: imul rdx, rax
    rdx = t187;

    // 0x1801d3eb1: mov r12, rdx
    r12 = v6983;

    // 0x1801d3eb4: shr r12, 0x20
    r12 = t188;

    // 0x1801d3eb8: mov rcx, rdx
    rcx = v6983;

    // 0x1801d3ebb: shr rcx, 0x3c
    rcx = t189;

    // 0x1801d3ebf: shr r12, cl
    r12 = t190;

    // 0x1801d3ec2: xor r12, rdx
    r12 = t191;

    // 0x1801d3ec5: imul r12, rax
    r12 = t192;

    // 0x1801d3ec9: xor r12, rdi
    r12 = t193;

    // 0x1801d3ed6: imul rax, r12
    rax = t194;

    // 0x1801d3ee4: xor r8, rax
    r8 = t195;

    // 0x1801d3eee: mov rcx, rbx
    rcx = v7052;

    // 0x1802925d0: mov rax, rcx
    rax = v7054;

    // 0x1802925d3: mov r9, rcx
    r9 = v7054;

    // 0x1801d3f07: imul rax, r12
    rax = t196;

    // 0x1801d3f15: xor rcx, rax
    rcx = t197;

    // 0x1801d3f2b: imul rax, r12
    rax = t198;

    // 0x1801d3f39: xor r8, rax
    r8 = t199;

    // 0x1801d3f46: imul rax, r12
    rax = t200;

    // 0x1801d3f51: sub rdx, rax
    rdx = t201;

    // 0x1801d3f5c: mov rcx, rbx
    rcx = v7230;

    // 0x180291f30: mov rax, rcx
    rax = v7232;

    // 0x1801d3f79: imul edx, r12d, 0x72eb10ff
    rdx = t202;

    // 0x1801d3f80: xor edx, 0x46b57ff6
    rdx = t203;

    // 0x1801d3f86: imul ebp, r12d, 0xda0d0794
    rbp = t204;

    // 0x1801d3f8d: xor ebp, 0x91ae1c25
    rbp = t205;

    // 0x1801d3f93: imul r13d, r12d, 0xe8fe9569
    r13 = t206;

    // 0x1801d3f9a: xor r13d, 0xc8051715
    r13 = t207;

    // 0x1801d3fa1: imul ebx, r12d, 0x1433067
    rbx = t208;

    // 0x1801d3fa8: xor ebx, 0x26a7889f
    rbx = t209;

    // 0x1801d3fae: lea eax, [r12 + r12]
    rax = t210;

    // 0x1801d3fb2: lea eax, [rax + rax*4]
    rax = t211;

    // 0x1801d3fb5: xor eax, 0x17
    rax = t212;

    // 0x1801d3fc2: imul rcx, r12
    rcx = t213;

    // 0x1801d3fd0: xor r14, rcx
    r14 = t214;

    // 0x1801d3fdd: imul r8, r12
    r8 = t215;

    // 0x1801d3feb: mov r10d, edx
    r10 = t203;

    // 0x1801d3fee: mov ecx, ebp
    rcx = t205;

    // 0x1801d3ff0: shl r10d, cl
    r10 = t216;

    // 0x1801d3ff3: xor r10d, edx
    r10 = t217;

    // 0x1801d3ff6: mov r11d, r10d
    r11 = t217;

    // 0x1801d3ff9: mov ecx, r13d
    rcx = t207;

    // 0x1801d3ffc: shr r11d, cl
    r11 = t218;

    // 0x1801d3fff: xor r11d, r10d
    r11 = t219;

    // 0x1801d4002: mov edx, r11d
    rdx = t219;

    // 0x1801d4005: mov ecx, ebx
    rcx = t209;

    // 0x1801d4007: shl edx, cl
    rdx = t220;

    // 0x1801d4009: xor edx, r11d
    rdx = t221;

    // 0x1801d400c: mov ecx, eax
    rcx = t212;

    // 0x1801d400e: rol edx, cl
    rdx = t222;

    // 0x1801d4010: mov rcx, qword ptr [rsp + 0x300]
    rcx = v7230;

    // 0x1801d401b: xor ecx, edx
    rcx = t223;

    // 0x1801d401d: mov r10, qword ptr [rsp + 0xf0]
    r10 = v7230;

    // 0x1801d4029: add rsi, r14
    rsi = v7402;

    // 0x1801d402c: mov rcx, r8
    rcx = v7411;

    // 0x1801d402f: xor rcx, rsi
    rcx = t224;

    // 0x1801d3feb: mov r10d, edx
    r10 = t222;

    // 0x1801d3fee: mov ecx, ebp
    rcx = t205;

    // 0x1801d3ff0: shl r10d, cl
    r10 = t225;

    // 0x1801d3ff3: xor r10d, edx
    r10 = t226;

    // 0x1801d3ff6: mov r11d, r10d
    r11 = t226;

    // 0x1801d3ff9: mov ecx, r13d
    rcx = t207;

    // 0x1801d3ffc: shr r11d, cl
    r11 = t227;

    // 0x1801d3fff: xor r11d, r10d
    r11 = t228;

    // 0x1801d4002: mov edx, r11d
    rdx = t228;

    // 0x1801d4005: mov ecx, ebx
    rcx = t209;

    // 0x1801d4007: shl edx, cl
    rdx = t229;

    // 0x1801d4009: xor edx, r11d
    rdx = t230;

    // 0x1801d400c: mov ecx, eax
    rcx = t212;

    // 0x1801d400e: rol edx, cl
    rdx = t231;

    // 0x1801d4010: mov rcx, qword ptr [rsp + 0x300]
    rcx = v7230;

    // 0x1801d401b: xor ecx, edx
    rcx = t232;

    // 0x1801d401d: mov r10, qword ptr [rsp + 0xf0]
    r10 = v7230;

    // 0x1801d4029: add rsi, r14
    rsi = t233;

    // 0x1801d402c: mov rcx, r8
    rcx = v7411;

    // 0x1801d402f: xor rcx, rsi
    rcx = t234;

    // 0x1801d3feb: mov r10d, edx
    r10 = t231;

    // 0x1801d3fee: mov ecx, ebp
    rcx = t205;

    // 0x1801d3ff0: shl r10d, cl
    r10 = t235;

    // 0x1801d3ff3: xor r10d, edx
    r10 = t236;

    // 0x1801d3ff6: mov r11d, r10d
    r11 = t236;

    // 0x1801d3ff9: mov ecx, r13d
    rcx = t207;

    // 0x1801d3ffc: shr r11d, cl
    r11 = t237;

    // 0x1801d3fff: xor r11d, r10d
    r11 = t238;

    // 0x1801d4002: mov edx, r11d
    rdx = t238;

    // 0x1801d4005: mov ecx, ebx
    rcx = t209;

    // 0x1801d4007: shl edx, cl
    rdx = t239;

    // 0x1801d4009: xor edx, r11d
    rdx = t240;

    // 0x1801d400c: mov ecx, eax
    rcx = t212;

    // 0x1801d400e: rol edx, cl
    rdx = t241;

    // 0x1801d4010: mov rcx, qword ptr [rsp + 0x300]
    rcx = v7230;

    // 0x1801d401b: xor ecx, edx
    rcx = t242;

    // 0x1801d401d: mov r10, qword ptr [rsp + 0xf0]
    r10 = v7230;

    // 0x1801d4029: add rsi, r14
    rsi = t243;

    // 0x1801d402c: mov rcx, r8
    rcx = v7411;

    // 0x1801d402f: xor rcx, rsi
    rcx = t244;

    // 0x1801d4049: imul rax, r12
    rax = t245;

    // 0x1801d4054: sub rdx, rax
    rdx = t246;

    // 0x1801d405f: mov rcx, r15
    rcx = v7786;

    // 0x1801d4062: mov r8, qword ptr [rsp + 0x40]
    r8 = v7038;

    // 0x180291f30: mov rax, rcx
    rax = v7788;

    // 0x18029205a: movdqu xmm2, xmmword ptr [rdx + r8 - 0x10]
    zmm2 = 0x73aa88df78343b6d130016ea4c82dad3;

    // 0x1801d407c: imul eax, r12d, 0x735636a7
    rax = t247;

    // 0x1801d4083: xor eax, 0xf9d6b242
    rax = t248;

    // 0x1801d4088: imul edx, r12d, 0x56758913
    rdx = t249;

    // 0x1801d408f: xor edx, 0x9a80b5bb
    rdx = t250;

    // 0x1801d4095: imul r8d, r12d, 0x2d69bbc7
    r8 = t251;

    // 0x1801d409c: xor r8d, 0xb1cb2002
    r8 = t252;

    // 0x1801d40a3: lea ecx, [r12 + r12*8]
    rcx = t253;

    // 0x1801d40a7: xor ecx, 0x16
    rcx = t254;

    // 0x1801d40b9: imul r9, r12
    r9 = t255;

    // 0x1801d40ca: imul eax, edx
    rax = t256;

    // 0x1801d40cd: add eax, r8d
    rax = t257;

    // 0x1801d40d0: rol eax, cl
    rax = t258;

    // 0x1801d40d2: mov rsi, qword ptr [rsp + 0x300]
    rsi = v7786;

    // 0x1801d40de: xor esi, eax
    rsi = t259;

    // 0x1801d40e0: mov r15, qword ptr [rsp + 0xf0]
    r15 = v7786;

    // 0x1801d40ec: add r10, r14
    r10 = v7402;

    // 0x1801d40ef: mov rsi, r9
    rsi = v7955;

    // 0x1801d40f2: xor rsi, r10
    rsi = t260;

    // 0x1801d40ca: imul eax, edx
    rax = t261;

    // 0x1801d40cd: add eax, r8d
    rax = t262;

    // 0x1801d40d0: rol eax, cl
    rax = t263;

    // 0x1801d40d2: mov rsi, qword ptr [rsp + 0x300]
    rsi = v7786;

    // 0x1801d40de: xor esi, eax
    rsi = t264;

    // 0x1801d40e0: mov r15, qword ptr [rsp + 0xf0]
    r15 = v7786;

    // 0x1801d40ec: add r10, r14
    r10 = t265;

    // 0x1801d40ef: mov rsi, r9
    rsi = v7955;

    // 0x1801d40f2: xor rsi, r10
    rsi = t266;

    // 0x1801d40ca: imul eax, edx
    rax = t267;

    // 0x1801d40cd: add eax, r8d
    rax = t268;

    // 0x1801d40d0: rol eax, cl
    rax = t269;

    // 0x1801d40d2: mov rsi, qword ptr [rsp + 0x300]
    rsi = v7786;

    // 0x1801d40de: xor esi, eax
    rsi = t270;

    // 0x1801d40e0: mov r15, qword ptr [rsp + 0xf0]
    r15 = v7786;

    // 0x1801d40ec: add r10, r14
    r10 = t271;

    // 0x1801d40ef: mov rsi, r9
    rsi = v7955;

    // 0x1801d40f2: xor rsi, r10
    rsi = t272;

    // 0x1801d40ca: imul eax, edx
    rax = t273;

    // 0x1801d40cd: add eax, r8d
    rax = t274;

    // 0x1801d40d0: rol eax, cl
    rax = t275;

    // 0x1801d40d2: mov rsi, qword ptr [rsp + 0x300]
    rsi = v7786;

    // 0x1801d40de: xor esi, eax
    rsi = t276;

    // 0x1801d40e0: mov r15, qword ptr [rsp + 0xf0]
    r15 = v7786;

    // 0x1801d40ec: add r10, r14
    r10 = t277;

    // 0x1801d40ef: mov rsi, r9
    rsi = v7955;

    // 0x1801d40f2: xor rsi, r10
    rsi = t278;

    // 0x1801d40ca: imul eax, edx
    rax = t279;

    // 0x1801d40cd: add eax, r8d
    rax = t280;

    // 0x1801d40d0: rol eax, cl
    rax = t281;

    // 0x1801d40d2: mov rsi, qword ptr [rsp + 0x300]
    rsi = v7786;

    // 0x1801d40de: xor esi, eax
    rsi = t282;

    // 0x1801d40e0: mov r15, qword ptr [rsp + 0xf0]
    r15 = v7786;

    // 0x1801d40ec: add r10, r14
    r10 = t283;

    // 0x1801d40ef: mov rsi, r9
    rsi = v7955;

    // 0x1801d40f2: xor rsi, r10
    rsi = t284;

    // 0x1801d40ca: imul eax, edx
    rax = t285;

    // 0x1801d40cd: add eax, r8d
    rax = t286;

    // 0x1801d40d0: rol eax, cl
    rax = t287;

    // 0x1801d40d2: mov rsi, qword ptr [rsp + 0x300]
    rsi = v7786;

    // 0x1801d40de: xor esi, eax
    rsi = t288;

    // 0x1801d40e0: mov r15, qword ptr [rsp + 0xf0]
    r15 = v7786;

    // 0x1801d40ec: add r10, r14
    r10 = t289;

    // 0x1801d40ef: mov rsi, r9
    rsi = v7955;

    // 0x1801d40f2: xor rsi, r10
    rsi = t290;

    // 0x1801d410e: mov rdi, qword ptr [rsp + 0x30]
    rdi = v7023;

    // 0x1801d4113: imul r12, rdi
    r12 = t291;

    // 0x1801d4117: mov r8, r12
    r8 = v8370;

    // 0x1801d411a: xor r8, rsi
    r8 = t292;

    // 0x1801d4127: imul rax, rdi
    rax = t293;

    // 0x1801d4132: sub rdx, rax
    rdx = t294;

    // 0x1801d413d: mov rcx, r15
    rcx = v8399;

    // 0x180291f30: mov rax, rcx
    rax = v8401;

    // 0x18029206d: lea r9, [rdx + r8]
    r9 = t295;

    // 0x180292074: cmovbe r9, rcx
    r9 = t296;

    // 0x180292386: movdqu xmm0, xmmword ptr [rdx]
    zmm0 = 0x52d8003793d1084bd1cf9b4696b486c9;

    // 0x18029238a: movdqu xmm5, xmmword ptr [rdx + r8 - 0x10]
    zmm5 = 0xa886130db3f2641486031557ecfdb0c9;

    // 0x18029242c: lea r9, [r8 + 0xf]
    r9 = t297;

    // 0x180292430: and r9, 0xfffffffffffffff0
    r9 = t298;

    // 0x180292434: mov r11, r9
    r11 = v8502;

    // 0x180292437: shr r11, 4
    r11 = t299;

    // 0x18029249d: movdqu xmm1, xmmword ptr [rdx + r9 - 0x20]
    zmm1 = 0x641486031557ecfdb0c9eeccd7f7d5d8;

    // 0x1801d415a: imul eax, edi, 0xfb55ff2c
    rax = t300;

    // 0x1801d4160: xor eax, 0xc544a7cd
    rax = t301;

    // 0x1801d4165: imul edx, edi, 0xb6416615
    rdx = t302;

    // 0x1801d4175: imul r8, rdi
    r8 = t303;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t304;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t301;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t305;

    // 0x1801d41a7: add r9, r14
    r9 = v7402;

    // 0x1801d41aa: xor edi, eax
    rdi = t306;

    // 0x1801d41ac: mov eax, edi
    rax = t306;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t307;

    // 0x1801d41b3: xor eax, edi
    rax = t308;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t309;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t310;

    // 0x1801d41bf: xor eax, r11d
    rax = t311;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t312;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t313;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t314;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t312;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t315;

    // 0x1801d41a7: add r9, r14
    r9 = t316;

    // 0x1801d41aa: xor edi, eax
    rdi = t317;

    // 0x1801d41ac: mov eax, edi
    rax = t317;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t318;

    // 0x1801d41b3: xor eax, edi
    rax = t319;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t320;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t321;

    // 0x1801d41bf: xor eax, r11d
    rax = t322;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t323;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t324;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t325;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t323;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t326;

    // 0x1801d41a7: add r9, r14
    r9 = t327;

    // 0x1801d41aa: xor edi, eax
    rdi = t328;

    // 0x1801d41ac: mov eax, edi
    rax = t328;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t329;

    // 0x1801d41b3: xor eax, edi
    rax = t330;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t331;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t332;

    // 0x1801d41bf: xor eax, r11d
    rax = t333;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t334;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t335;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t336;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t334;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t337;

    // 0x1801d41a7: add r9, r14
    r9 = t338;

    // 0x1801d41aa: xor edi, eax
    rdi = t339;

    // 0x1801d41ac: mov eax, edi
    rax = t339;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t340;

    // 0x1801d41b3: xor eax, edi
    rax = t341;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t342;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t343;

    // 0x1801d41bf: xor eax, r11d
    rax = t344;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t345;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t346;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t347;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t345;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t348;

    // 0x1801d41a7: add r9, r14
    r9 = t349;

    // 0x1801d41aa: xor edi, eax
    rdi = t350;

    // 0x1801d41ac: mov eax, edi
    rax = t350;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t351;

    // 0x1801d41b3: xor eax, edi
    rax = t352;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t353;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t354;

    // 0x1801d41bf: xor eax, r11d
    rax = t355;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t356;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t357;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t358;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t356;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t359;

    // 0x1801d41a7: add r9, r14
    r9 = t360;

    // 0x1801d41aa: xor edi, eax
    rdi = t361;

    // 0x1801d41ac: mov eax, edi
    rax = t361;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t362;

    // 0x1801d41b3: xor eax, edi
    rax = t363;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t364;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t365;

    // 0x1801d41bf: xor eax, r11d
    rax = t366;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t367;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t368;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t369;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t367;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t370;

    // 0x1801d41a7: add r9, r14
    r9 = t371;

    // 0x1801d41aa: xor edi, eax
    rdi = t372;

    // 0x1801d41ac: mov eax, edi
    rax = t372;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t373;

    // 0x1801d41b3: xor eax, edi
    rax = t374;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t375;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t376;

    // 0x1801d41bf: xor eax, r11d
    rax = t377;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t378;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t379;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t380;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t378;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t381;

    // 0x1801d41a7: add r9, r14
    r9 = t382;

    // 0x1801d41aa: xor edi, eax
    rdi = t383;

    // 0x1801d41ac: mov eax, edi
    rax = t383;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t384;

    // 0x1801d41b3: xor eax, edi
    rax = t385;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t386;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t387;

    // 0x1801d41bf: xor eax, r11d
    rax = t388;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t389;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t390;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t391;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t389;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t392;

    // 0x1801d41a7: add r9, r14
    r9 = t393;

    // 0x1801d41aa: xor edi, eax
    rdi = t394;

    // 0x1801d41ac: mov eax, edi
    rax = t394;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t395;

    // 0x1801d41b3: xor eax, edi
    rax = t396;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t397;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t398;

    // 0x1801d41bf: xor eax, r11d
    rax = t399;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t400;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t401;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t402;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t400;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t403;

    // 0x1801d41a7: add r9, r14
    r9 = t404;

    // 0x1801d41aa: xor edi, eax
    rdi = t405;

    // 0x1801d41ac: mov eax, edi
    rax = t405;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t406;

    // 0x1801d41b3: xor eax, edi
    rax = t407;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t408;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t409;

    // 0x1801d41bf: xor eax, r11d
    rax = t410;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t411;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t412;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t413;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t411;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t414;

    // 0x1801d41a7: add r9, r14
    r9 = t415;

    // 0x1801d41aa: xor edi, eax
    rdi = t416;

    // 0x1801d41ac: mov eax, edi
    rax = t416;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t417;

    // 0x1801d41b3: xor eax, edi
    rax = t418;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t419;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t420;

    // 0x1801d41bf: xor eax, r11d
    rax = t421;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t422;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t423;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t424;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t422;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t425;

    // 0x1801d41a7: add r9, r14
    r9 = t426;

    // 0x1801d41aa: xor edi, eax
    rdi = t427;

    // 0x1801d41ac: mov eax, edi
    rax = t427;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t428;

    // 0x1801d41b3: xor eax, edi
    rax = t429;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t430;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t431;

    // 0x1801d41bf: xor eax, r11d
    rax = t432;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t433;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t434;

    // 0x1801d4186: mov rcx, qword ptr [rsp + 0x300]
    rcx = v8399;

    // 0x1801d4192: xor r11d, eax
    r11 = t435;

    // 0x1801d4195: mov r15, qword ptr [rsp + 0xf0]
    r15 = v8399;

    // 0x1801d419d: mov edi, eax
    rdi = t433;

    // 0x1801d419f: mov ecx, ebp
    rcx = t205;

    // 0x1801d41a1: shl edi, cl
    rdi = t436;

    // 0x1801d41a7: add r9, r14
    r9 = t437;

    // 0x1801d41aa: xor edi, eax
    rdi = t438;

    // 0x1801d41ac: mov eax, edi
    rax = t438;

    // 0x1801d41ae: mov ecx, r13d
    rcx = t207;

    // 0x1801d41b1: shr eax, cl
    rax = t439;

    // 0x1801d41b3: xor eax, edi
    rax = t440;

    // 0x1801d41b5: mov r11d, edx
    r11 = t302;

    // 0x1801d41b8: xor r11d, eax
    r11 = t441;

    // 0x1801d41bb: mov ecx, ebx
    rcx = t209;

    // 0x1801d41bd: shl eax, cl
    rax = t442;

    // 0x1801d41bf: xor eax, r11d
    rax = t443;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    rax = t444;

    // 0x1801d41c7: mov rcx, r8
    rcx = v8674;

    // 0x1801d41ca: xor rcx, r9
    rcx = t445;

    // 0x1801d41f1: mov r8, qword ptr [rsp + 0x30]
    r8 = v7023;

    // 0x1801d41f6: imul rcx, r8
    rcx = t446;

    // 0x1801d4204: xor rax, rcx
    rax = t447;

    // 0x1801d4207: imul edx, r8d, 0x301245d8
    rdx = t448;

    // 0x1801d420e: xor edx, 0x292e1936
    rdx = t449;

    // 0x1801d4214: imul ecx, r8d, 0x330e5ae1
    rcx = t450;

    // 0x1801d421b: xor ecx, 0x4b32f00a
    rcx = t451;

    // 0x1801d4221: mov r8, qword ptr [rsp + 0x38]
    r8 = v10286;

    // 0x1801d422a: xor r8b, dl
    r8 = t452;

    // 0x1801d422d: mov r9, qword ptr [rsp + 0x88]
    r9 = v10286;

    // 0x1801d4239: shr edx, cl
    rdx = t453;

    // 0x1801d423b: add rax, r14
    rax = t454;

    // 0x1801d423e: mov r8, r12
    r8 = v8370;

    // 0x1801d4241: xor r8, rax
    r8 = t455;

    // 0x1801d4221: mov r8, qword ptr [rsp + 0x38]
    r8 = v10286;

    // 0x1801d422a: xor r8b, dl
    r8 = t456;

    // 0x1801d422d: mov r9, qword ptr [rsp + 0x88]
    r9 = v10286;

    // 0x1801d4239: shr edx, cl
    rdx = t457;

    // 0x1801d423b: add rax, r14
    rax = t458;

    // 0x1801d423e: mov r8, r12
    r8 = v8370;

    // 0x1801d4241: xor r8, rax
    r8 = t459;

    // 0x1801d4253: mov r12, qword ptr [rsp + 0x30]
    r12 = v7023;

    // 0x1801d4258: imul rax, r12
    rax = t460;

    // 0x1801d4266: mov rdi, qword ptr [rsp + 0x80]
    rdi = v6977;

    // 0x1801d426e: xor r8, rdi
    r8 = t461;

    // 0x1801d4271: xor r8, rax
    r8 = t462;

    // 0x1801d4274: imul edx, r12d, 0x722bfcb1
    rdx = t463;

    // 0x1801d427b: xor edx, 0x934646a6
    rdx = t464;

    // 0x1801d428b: imul rax, r12
    rax = t465;

    // 0x1801d4296: sub r10, rax
    r10 = t466;

    // 0x18019f61d: mov r15, r8
    r15 = v10474;

    // 0x18019f639: imul r8, rax
    r8 = t467;

    // 0x18019f63d: mov rbp, r8
    rbp = v10658;

    // 0x18019f640: shr rbp, 0x20
    rbp = t468;

    // 0x18019f644: mov rcx, r8
    rcx = v10658;

    // 0x18019f647: shr rcx, 0x3c
    rcx = t469;

    // 0x18019f64b: shr rbp, cl
    rbp = t470;

    // 0x18019f64e: movabs r13, 0x3cdc784f5a55db75
    r13 = 0x3cdc784f5a55db75;

    // 0x18019f662: xor rbp, r8
    rbp = t471;

    // 0x18019f665: imul rbp, rax
    rbp = t472;

    // 0x18019f669: xor rbp, r15
    rbp = t473;

    // 0x18019f678: mov eax, edx
    rax = t464;

    // 0x18019f67f: mov rcx, r9
    rcx = v10510;

    // 0x18022df34: mov rax, rcx
    rax = v10735;

    // 0x18022df50: mov rax, rcx
    rax = v10922;

    // 0x18019f687: mov r12, rax
    r12 = v10929;

    // 0x18019f68a: imul ecx, ebp, -0x34
    rcx = t474;

    // 0x18019f68d: xor cl, 0x9d
    rcx = t475;

    // 0x18019f690: shl r12, cl
    r12 = t476;

    // 0x18019f693: sar r12, cl
    r12 = t477;

    // 0x18019f6a0: imul rax, rbp
    rax = t478;

    // 0x18019f6ab: neg rax
    rax = t479;

    // 0x18019f6bc: imul rax, rbp
    rax = t480;

    // 0x18019f6c7: neg rax
    rax = t481;

    // 0x18019f6d3: imul r14, rbp
    r14 = t482;

    // 0x18019f6de: neg r14
    r14 = t483;

    // 0x18019f6ef: imul rax, rbp
    rax = t484;

    // 0x18019f6fd: xor rsi, r15
    rsi = t485;

    // 0x18019f700: xor rsi, rax
    rsi = t486;

    // 0x18019f703: imul rdi, rbp
    rdi = t487;

    // 0x18019f713: sub rax, rdi
    rax = t488;

    // 0x18019f716: mov r8, rsi
    r8 = v11039;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fe8c0;

    // 0x18000fb79: mov r11, rdx
    r11 = v11022;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10977;

    // 0x18000fb89: mov rdx, r8
    rdx = v11071;

    // 0x18000fb8c: imul rdx, rax
    rdx = t489;

    // 0x18000fb90: mov r10, rdx
    r10 = v11129;

    // 0x18000fb93: shr r10, 0x20
    r10 = t490;

    // 0x18000fb97: mov rcx, rdx
    rcx = v11129;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t491;

    // 0x18000fb9e: shr r10, cl
    r10 = t492;

    // 0x18000fba1: xor r10, rdx
    r10 = t493;

    // 0x18000fba4: imul r10, rax
    r10 = t494;

    // 0x18000fba8: xor r10, r8
    r10 = t495;

    // 0x18000fbb5: imul rax, r10
    rax = t496;

    // 0x18000fbc3: xor rcx, rax
    rcx = t497;

    // 0x18000fbd0: imul rax, r10
    rax = t498;

    // 0x18000fbde: xor r8, rax
    r8 = t499;

    // 0x18000fbeb: imul rax, r10
    rax = t500;

    // 0x18000fbf9: xor rsi, rax
    rsi = t501;

    // 0x18000fbfc: mov r10, rcx
    r10 = v11184;

    // 0x18000fc04: mov rax, r10
    rax = v11221;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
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
    *(uint8_t*)0x7fff001fee7f = t509;
    *(uint8_t*)0x7fff001fee7e = t510;
    *(uint8_t*)0x7fff001fee7d = t511;
    *(uint8_t*)0x7fff001fee7c = t512;
    *(uint8_t*)0x7fff001fee7b = t513;
    *(uint8_t*)0x7fff001fee7a = t514;
    *(uint8_t*)0x7fff001fee79 = t515;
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
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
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
    *(uint8_t*)0x7fff001feebf = t523;
    *(uint8_t*)0x7fff001feebe = t524;
    *(uint8_t*)0x7fff001feebd = t525;
    *(uint8_t*)0x7fff001feebc = t526;
    *(uint8_t*)0x7fff001feebb = t527;
    *(uint8_t*)0x7fff001feeba = t528;
    *(uint8_t*)0x7fff001feeb9 = t529;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t530;
    *(uint8_t*)0x7fff001feec6 = t531;
    *(uint8_t*)0x7fff001feec5 = t532;
    *(uint8_t*)0x7fff001feec4 = t533;
    *(uint8_t*)0x7fff001feec3 = t534;
    *(uint8_t*)0x7fff001feec2 = t535;
    *(uint8_t*)0x7fff001feec1 = t536;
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
    *(uint8_t*)0x7fff001feee7 = t537;
    *(uint8_t*)0x7fff001feee6 = t538;
    *(uint8_t*)0x7fff001feee5 = t539;
    *(uint8_t*)0x7fff001feee4 = t540;
    *(uint8_t*)0x7fff001feee3 = t541;
    *(uint8_t*)0x7fff001feee2 = t542;
    *(uint8_t*)0x7fff001feee1 = t543;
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
    *(uint8_t*)0x7fff001feeff = t544;
    *(uint8_t*)0x7fff001feefe = t545;
    *(uint8_t*)0x7fff001feefd = t546;
    *(uint8_t*)0x7fff001feefc = t547;
    *(uint8_t*)0x7fff001feefb = t548;
    *(uint8_t*)0x7fff001feefa = t549;
    *(uint8_t*)0x7fff001feef9 = t550;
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
    *(uint8_t*)0x7fff001fef0f = t551;
    *(uint8_t*)0x7fff001fef0e = t552;
    *(uint8_t*)0x7fff001fef0d = t553;
    *(uint8_t*)0x7fff001fef0c = t554;
    *(uint8_t*)0x7fff001fef0b = t555;
    *(uint8_t*)0x7fff001fef0a = t556;
    *(uint8_t*)0x7fff001fef09 = t557;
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
    *(uint8_t*)0x7fff001fef37 = t558;
    *(uint8_t*)0x7fff001fef36 = t559;
    *(uint8_t*)0x7fff001fef35 = t560;
    *(uint8_t*)0x7fff001fef34 = t561;
    *(uint8_t*)0x7fff001fef33 = t562;
    *(uint8_t*)0x7fff001fef32 = t563;
    *(uint8_t*)0x7fff001fef31 = t564;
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
    *(uint8_t*)0x7fff001fef67 = t565;
    *(uint8_t*)0x7fff001fef66 = t566;
    *(uint8_t*)0x7fff001fef65 = t567;
    *(uint8_t*)0x7fff001fef64 = t568;
    *(uint8_t*)0x7fff001fef63 = t569;
    *(uint8_t*)0x7fff001fef62 = t570;
    *(uint8_t*)0x7fff001fef61 = t571;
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
    *(uint8_t*)0x7fff001fef7f = t572;
    *(uint8_t*)0x7fff001fef7e = t573;
    *(uint8_t*)0x7fff001fef7d = t574;
    *(uint8_t*)0x7fff001fef7c = t575;
    *(uint8_t*)0x7fff001fef7b = t576;
    *(uint8_t*)0x7fff001fef7a = t577;
    *(uint8_t*)0x7fff001fef79 = t578;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t579;
    *(uint8_t*)0x7fff001fefbe = t580;
    *(uint8_t*)0x7fff001fefbd = t581;
    *(uint8_t*)0x7fff001fefbc = t582;
    *(uint8_t*)0x7fff001fefbb = t583;
    *(uint8_t*)0x7fff001fefba = t584;
    *(uint8_t*)0x7fff001fefb9 = t585;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f74e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180055d48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180055d56: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180055d6b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181357623: push rbp
    *(uint8_t*)0x7fff001fee37 = t579;
    *(uint8_t*)0x7fff001fee36 = t580;
    *(uint8_t*)0x7fff001fee35 = t581;
    *(uint8_t*)0x7fff001fee34 = t582;
    *(uint8_t*)0x7fff001fee33 = t583;
    *(uint8_t*)0x7fff001fee32 = t584;
    *(uint8_t*)0x7fff001fee31 = t585;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181357632: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x23;
    *(uint8_t*)0x7fff001fedce = 0xe1;
    *(uint8_t*)0x7fff001fedcd = 0x7e;
    *(uint8_t*)0x7fff001fedcc = 0x81;
    *(uint8_t*)0x7fff001fedcb = 0x8c;
    *(uint8_t*)0x7fff001fedca = 0x5f;
    *(uint8_t*)0x7fff001fedc9 = 0x35;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x181357664: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x56df436faefde7a4;

    // 0x18135766a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2850;

    // 0x18135767a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9693fc663e8b1240;

    // 0x181357681: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2880;

    // 0x18135768f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9693fc663e8b123f;

    // 0x1813576cc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v2970;

    // 0x1813576d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v2983;

    // 0x1813576e1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t593;
    *(uint8_t*)0x7fff001fedf6 = t594;
    *(uint8_t*)0x7fff001fedf5 = t595;
    *(uint8_t*)0x7fff001fedf4 = t596;
    *(uint8_t*)0x7fff001fedf3 = t597;
    *(uint8_t*)0x7fff001fedf2 = t598;
    *(uint8_t*)0x7fff001fedf1 = t599;
    *(uint64_t*)0x7fff001fedf0 = v2996;

    // 0x1813576ed: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t600;
    *(uint8_t*)0x7fff001fee16 = t601;
    *(uint8_t*)0x7fff001fee15 = t602;
    *(uint8_t*)0x7fff001fee14 = t603;
    *(uint8_t*)0x7fff001fee13 = t604;
    *(uint8_t*)0x7fff001fee12 = t605;
    *(uint8_t*)0x7fff001fee11 = t606;
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x181357701: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3024;

    // 0x181357717: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed47 = t607;
    *(uint8_t*)0x7fff001fed46 = t608;
    *(uint8_t*)0x7fff001fed45 = t609;
    *(uint8_t*)0x7fff001fed44 = t610;
    *(uint8_t*)0x7fff001fed43 = t611;
    *(uint8_t*)0x7fff001fed42 = t612;
    *(uint8_t*)0x7fff001fed41 = t613;
    *(uint64_t*)0x7fff001fed40 = v3022;

    // 0x181357759: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3096;

    // 0x181357760: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3115;

    // 0x181357767: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x97;
    *(uint8_t*)0x7fff001fed4e = 0x1d;
    *(uint8_t*)0x7fff001fed4d = 0x88;
    *(uint8_t*)0x7fff001fed4c = 0x2f;
    *(uint8_t*)0x7fff001fed4b = 0xcd;
    *(uint8_t*)0x7fff001fed4a = 0x5;
    *(uint8_t*)0x7fff001fed49 = 0x7a;
    *(uint64_t*)0x7fff001fed48 = v3134;

    // 0x181357774: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x181357788: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x5c;
    *(uint8_t*)0x7fff001fedc6 = 0xce;
    *(uint8_t*)0x7fff001fedc5 = 0xc4;
    *(uint8_t*)0x7fff001fedc4 = 0x38;
    *(uint8_t*)0x7fff001fedc3 = 0x7c;
    *(uint8_t*)0x7fff001fedc2 = 0x66;
    *(uint8_t*)0x7fff001fedc1 = 0x14;
    *(uint64_t*)0x7fff001fedc0 = v3176;

    // 0x181357798: cmp r14, r8
    *(bytes<0>*)<sym> = 0xa0774479be4ce502;

    // 0x1813577b8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t607;
    *(uint8_t*)0x7fff001fed5e = t608;
    *(uint8_t*)0x7fff001fed5d = t609;
    *(uint8_t*)0x7fff001fed5c = t610;
    *(uint8_t*)0x7fff001fed5b = t611;
    *(uint8_t*)0x7fff001fed5a = t612;
    *(uint8_t*)0x7fff001fed59 = t613;
    *(uint64_t*)0x7fff001fed58 = v3022;

    // 0x1813577e7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t614;
    *(uint8_t*)0x7fff001fee0e = t615;
    *(uint8_t*)0x7fff001fee0d = t616;
    *(uint8_t*)0x7fff001fee0c = t617;
    *(uint8_t*)0x7fff001fee0b = t618;
    *(uint8_t*)0x7fff001fee0a = t619;
    *(uint8_t*)0x7fff001fee09 = t620;
    *(uint64_t*)0x7fff001fee08 = v3306;

    // 0x1813577f8: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xbf;
    *(uint8_t*)0x7fff001fedde = 0xfa;
    *(uint8_t*)0x7fff001feddd = 0x4d;
    *(uint8_t*)0x7fff001feddc = 0x8a;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0xeb;
    *(uint8_t*)0x7fff001fedd9 = 0xde;
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x18135784a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5e;
    *(uint8_t*)0x7fff001fed66 = 0xc5;
    *(uint8_t*)0x7fff001fed65 = 0x12;
    *(uint8_t*)0x7fff001fed64 = 0xb;
    *(uint8_t*)0x7fff001fed63 = 0xed;
    *(uint8_t*)0x7fff001fed62 = 0xb5;
    *(uint8_t*)0x7fff001fed61 = 0xc9;
    *(uint64_t*)0x7fff001fed60 = v3432;

    // 0x1813578cb: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x18135797f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5cc21caaa73eb43d;

    // 0x181357a86: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3856;

    // 0x181357a94: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4111;

    // 0x181357ad3: mov qword ptr [rsi + rcx], r14
    *(uint64_t*)0x7fff001fed40 = v4184;

    // 0x181357ad7: and r10d, edi
    *(bytes<0>*)<sym> = t621;

    // 0x181357ada: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t622;
    *(uint8_t*)0x7fff001fed86 = t623;
    *(uint8_t*)0x7fff001fed85 = t624;
    *(uint8_t*)0x7fff001fed84 = t625;
    *(uint8_t*)0x7fff001fed83 = t626;
    *(uint8_t*)0x7fff001fed82 = t627;
    *(uint8_t*)0x7fff001fed81 = t628;
    *(uint64_t*)0x7fff001fed80 = v4198;

    // 0x181357aeb: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t629;
    *(uint8_t*)0x7fff001fed7e = t630;
    *(uint8_t*)0x7fff001fed7d = t631;
    *(uint8_t*)0x7fff001fed7c = t632;
    *(uint8_t*)0x7fff001fed7b = t633;
    *(uint8_t*)0x7fff001fed7a = t634;
    *(uint8_t*)0x7fff001fed79 = t635;
    *(uint64_t*)0x7fff001fed78 = v4227;

    // 0x181357bd7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4497;

    // 0x181357be8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t636;
    *(uint8_t*)0x7fff001fed8e = t637;
    *(uint8_t*)0x7fff001fed8d = t638;
    *(uint8_t*)0x7fff001fed8c = t639;
    *(uint8_t*)0x7fff001fed8b = t640;
    *(uint8_t*)0x7fff001fed8a = t641;
    *(uint8_t*)0x7fff001fed89 = t642;
    *(uint64_t*)0x7fff001fed88 = v4516;

    // 0x181357c1b: mov qword ptr [r13 + rcx], r11
    *(uint8_t*)0x7fff001fed47 = 0x5c;
    *(uint8_t*)0x7fff001fed46 = 0xce;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0x38;
    *(uint8_t*)0x7fff001fed43 = 0x7c;
    *(uint8_t*)0x7fff001fed42 = 0x66;
    *(uint8_t*)0x7fff001fed41 = 0x14;
    *(uint64_t*)0x7fff001fed40 = v3385;

    // 0x181357c3c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t643;
    *(uint8_t*)0x7fff001fed96 = t644;
    *(uint8_t*)0x7fff001fed95 = t645;
    *(uint8_t*)0x7fff001fed94 = t646;
    *(uint8_t*)0x7fff001fed93 = t647;
    *(uint8_t*)0x7fff001fed92 = t648;
    *(uint8_t*)0x7fff001fed91 = t649;
    *(uint64_t*)0x7fff001fed90 = v4623;

    // 0x181357c6f: movzx ecx, dl
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x181357c72: and r10d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x181357c78: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t653;
    *(uint8_t*)0x7fff001fee2e = t654;
    *(uint8_t*)0x7fff001fee2d = t655;
    *(uint8_t*)0x7fff001fee2c = t656;
    *(uint8_t*)0x7fff001fee2b = t657;
    *(uint8_t*)0x7fff001fee2a = t658;
    *(uint8_t*)0x7fff001fee29 = t659;
    *(uint64_t*)0x7fff001fee28 = v4690;

    // 0x181357d5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t660;
    *(uint8_t*)0x7fff001feda6 = t661;
    *(uint8_t*)0x7fff001feda5 = t662;
    *(uint8_t*)0x7fff001feda4 = t663;
    *(uint8_t*)0x7fff001feda3 = t664;
    *(uint8_t*)0x7fff001feda2 = t665;
    *(uint8_t*)0x7fff001feda1 = t666;
    *(uint64_t*)0x7fff001feda0 = v4962;

    // 0x181357d65: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t667;
    *(uint8_t*)0x7fff001fedae = t668;
    *(uint8_t*)0x7fff001fedad = t669;
    *(uint8_t*)0x7fff001fedac = t670;
    *(uint8_t*)0x7fff001fedab = t671;
    *(uint8_t*)0x7fff001fedaa = t672;
    *(uint8_t*)0x7fff001feda9 = t673;
    *(uint64_t*)0x7fff001feda8 = v4744;

    // 0x181357d6f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t674;
    *(uint8_t*)0x7fff001fee1e = t675;
    *(uint8_t*)0x7fff001fee1d = t676;
    *(uint8_t*)0x7fff001fee1c = t677;
    *(uint8_t*)0x7fff001fee1b = t678;
    *(uint8_t*)0x7fff001fee1a = t679;
    *(uint8_t*)0x7fff001fee19 = t680;
    *(uint64_t*)0x7fff001fee18 = v4285;

    // 0x181357d88: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5013;

    // 0x181357dd5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbb83b33a9ad2d94e;

    // 0x181357e0a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5167;

    // 0x181357e18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x55;
    *(uint8_t*)0x7fff001fee0e = 0xe8;
    *(uint8_t*)0x7fff001fee0d = 0x20;
    *(uint8_t*)0x7fff001fee0c = 0x6b;
    *(uint8_t*)0x7fff001fee0b = 0x65;
    *(uint8_t*)0x7fff001fee0a = 0xd2;
    *(uint8_t*)0x7fff001fee09 = 0xf8;
    *(uint64_t*)0x7fff001fee08 = v5196;

    // 0x181357e49: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xea45a6dc18e6171c;

    // 0x181357e57: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t681;
    *(uint8_t*)0x7fff001fedb6 = t682;
    *(uint8_t*)0x7fff001fedb5 = t683;
    *(uint8_t*)0x7fff001fedb4 = t684;
    *(uint8_t*)0x7fff001fedb3 = t685;
    *(uint8_t*)0x7fff001fedb2 = t686;
    *(uint8_t*)0x7fff001fedb1 = t687;
    *(uint64_t*)0x7fff001fedb0 = v5283;

    // 0x181357f66: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1eb64eb527c16e80;

    // 0x181357ff6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t688;
    *(uint8_t*)0x7fff001fee1e = t689;
    *(uint8_t*)0x7fff001fee1d = t690;
    *(uint8_t*)0x7fff001fee1c = t691;
    *(uint8_t*)0x7fff001fee1b = t692;
    *(uint8_t*)0x7fff001fee1a = t693;
    *(uint8_t*)0x7fff001fee19 = t694;
    *(uint64_t*)0x7fff001fee18 = v5784;

    // 0x181358026: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t695;
    *(uint8_t*)0x7fff001fee2e = t696;
    *(uint8_t*)0x7fff001fee2d = t697;
    *(uint8_t*)0x7fff001fee2c = t698;
    *(uint8_t*)0x7fff001fee2b = t699;
    *(uint8_t*)0x7fff001fee2a = t700;
    *(uint8_t*)0x7fff001fee29 = t701;
    *(uint64_t*)0x7fff001fee28 = v5836;

    // 0x181358080: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xdb;
    *(uint8_t*)0x7fff001fee06 = 0x6c;
    *(uint8_t*)0x7fff001fee05 = 0x5f;
    *(uint8_t*)0x7fff001fee04 = 0xa5;
    *(uint8_t*)0x7fff001fee03 = 0x94;
    *(uint8_t*)0x7fff001fee02 = 0xd3;
    *(uint8_t*)0x7fff001fee01 = 0xb6;
    *(uint64_t*)0x7fff001fee00 = v5955;

    // 0x1813580ca: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x5c;
    *(uint8_t*)0x7fff001fedf6 = 0xce;
    *(uint8_t*)0x7fff001fedf5 = 0xc4;
    *(uint8_t*)0x7fff001fedf4 = 0x38;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0x66;
    *(uint8_t*)0x7fff001fedf1 = 0x14;
    *(uint64_t*)0x7fff001fedf0 = v6021;

    // 0x1813580d2: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t702;
    *(uint8_t*)0x7fff001fee46 = t703;
    *(uint8_t*)0x7fff001fee45 = t704;
    *(uint8_t*)0x7fff001fee44 = t705;
    *(uint8_t*)0x7fff001fee43 = t706;
    *(uint8_t*)0x7fff001fee42 = t707;
    *(uint8_t*)0x7fff001fee41 = t708;
    *(uint64_t*)0x7fff001fee40 = v5792;

    // 0x1813580d5: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t709;
    *(uint8_t*)0x7fff001feebe = t710;
    *(uint8_t*)0x7fff001feebd = t711;
    *(uint8_t*)0x7fff001feebc = t712;
    *(uint8_t*)0x7fff001feebb = t713;
    *(uint8_t*)0x7fff001feeba = t714;
    *(uint8_t*)0x7fff001feeb9 = t715;
    *(uint64_t*)0x7fff001feeb8 = v5945;

    // 0x1813580ec: movzx r13d, cl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x181358107: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x9f;
    *(uint8_t*)0x7fff001fedfe = 0x11;
    *(uint8_t*)0x7fff001fedfd = 0x2d;
    *(uint8_t*)0x7fff001fedfc = 0x20;
    *(uint8_t*)0x7fff001fedfb = 0x33;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xa2;
    *(uint64_t*)0x7fff001fedf8 = v6101;

    // 0x18135811f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0x3f;
    *(uint8_t*)0x7fff001fede9 = 0xda;
    *(uint64_t*)0x7fff001fede8 = v6133;

    // 0x1813581c0: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6289;

    // 0x18135820b: mov qword ptr [rdi + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t718;
    *(uint8_t*)0x7fff001feec6 = t719;
    *(uint8_t*)0x7fff001feec5 = t720;
    *(uint8_t*)0x7fff001feec4 = t721;
    *(uint8_t*)0x7fff001feec3 = t722;
    *(uint8_t*)0x7fff001feec2 = t723;
    *(uint8_t*)0x7fff001feec1 = t724;
    *(uint64_t*)0x7fff001feec0 = v6377;

    // 0x18135821c: mov qword ptr [rdi + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t725;
    *(uint8_t*)0x7fff001fef66 = t726;
    *(uint8_t*)0x7fff001fef65 = t727;
    *(uint8_t*)0x7fff001fef64 = t728;
    *(uint8_t*)0x7fff001fef63 = t729;
    *(uint8_t*)0x7fff001fef62 = t730;
    *(uint8_t*)0x7fff001fef61 = t731;
    *(uint64_t*)0x7fff001fef60 = v6408;

    // 0x181358269: mov qword ptr [rdi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v6490;

    // 0x1813582af: mov qword ptr [rdi + 0x198], r11
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v6566;

    // 0x1813582f5: mov qword ptr [rdi + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t746;
    *(uint8_t*)0x7fff001fefe6 = t747;
    *(uint8_t*)0x7fff001fefe5 = t748;
    *(uint8_t*)0x7fff001fefe4 = t749;
    *(uint8_t*)0x7fff001fefe3 = t750;
    *(uint8_t*)0x7fff001fefe2 = t751;
    *(uint8_t*)0x7fff001fefe1 = t752;
    *(uint64_t*)0x7fff001fefe0 = v6663;

    // 0x181358307: mov qword ptr [rdi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6684;

    // 0x1803d6c05: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1803d6c0a;

    // 0x1803d6c12: call 0x1801d3e8a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1803d6c17;

    // 0x1801d3e8a: push r15
    *(uint8_t*)0x7fff001feff7 = t753;
    *(uint8_t*)0x7fff001feff6 = t754;
    *(uint8_t*)0x7fff001feff5 = t755;
    *(uint8_t*)0x7fff001feff4 = t756;
    *(uint8_t*)0x7fff001feff3 = t757;
    *(uint8_t*)0x7fff001feff2 = t758;
    *(uint8_t*)0x7fff001feff1 = t759;
    *(uint64_t*)0x7fff001feff0 = v6817;

    // 0x1801d3e8c: push r14
    *(uint8_t*)0x7fff001fefef = t760;
    *(uint8_t*)0x7fff001fefee = t761;
    *(uint8_t*)0x7fff001fefed = t762;
    *(uint8_t*)0x7fff001fefec = t763;
    *(uint8_t*)0x7fff001fefeb = t764;
    *(uint8_t*)0x7fff001fefea = t765;
    *(uint8_t*)0x7fff001fefe9 = t766;
    *(uint64_t*)0x7fff001fefe8 = v6821;

    // 0x1801d3e8e: push r13
    *(uint8_t*)0x7fff001fefe7 = t767;
    *(uint8_t*)0x7fff001fefe6 = t768;
    *(uint8_t*)0x7fff001fefe5 = t769;
    *(uint8_t*)0x7fff001fefe4 = t770;
    *(uint8_t*)0x7fff001fefe3 = t771;
    *(uint8_t*)0x7fff001fefe2 = t772;
    *(uint8_t*)0x7fff001fefe1 = t773;
    *(uint64_t*)0x7fff001fefe0 = v6841;

    // 0x1801d3e90: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6831;

    // 0x1801d3e92: push rsi
    *(uint8_t*)0x7fff001fefd7 = t774;
    *(uint8_t*)0x7fff001fefd6 = t775;
    *(uint8_t*)0x7fff001fefd5 = t776;
    *(uint8_t*)0x7fff001fefd4 = t777;
    *(uint8_t*)0x7fff001fefd3 = t778;
    *(uint8_t*)0x7fff001fefd2 = t779;
    *(uint8_t*)0x7fff001fefd1 = t780;
    *(uint64_t*)0x7fff001fefd0 = v6837;

    // 0x1801d3e93: push rdi
    *(uint8_t*)0x7fff001fefcf = t781;
    *(uint8_t*)0x7fff001fefce = t782;
    *(uint8_t*)0x7fff001fefcd = t783;
    *(uint8_t*)0x7fff001fefcc = t784;
    *(uint8_t*)0x7fff001fefcb = t785;
    *(uint8_t*)0x7fff001fefca = t786;
    *(uint8_t*)0x7fff001fefc9 = t787;
    *(uint64_t*)0x7fff001fefc8 = v6795;

    // 0x1801d3e94: push rbp
    *(uint8_t*)0x7fff001fefc7 = t788;
    *(uint8_t*)0x7fff001fefc6 = t789;
    *(uint8_t*)0x7fff001fefc5 = t790;
    *(uint8_t*)0x7fff001fefc4 = t791;
    *(uint8_t*)0x7fff001fefc3 = t792;
    *(uint8_t*)0x7fff001fefc2 = t793;
    *(uint8_t*)0x7fff001fefc1 = t794;
    *(uint64_t*)0x7fff001fefc0 = v6851;

    // 0x1801d3e95: push rbx
    *(uint8_t*)0x7fff001fefbf = t795;
    *(uint8_t*)0x7fff001fefbe = t796;
    *(uint8_t*)0x7fff001fefbd = t797;
    *(uint8_t*)0x7fff001fefbc = t798;
    *(uint8_t*)0x7fff001fefbb = t799;
    *(uint8_t*)0x7fff001fefba = t800;
    *(uint8_t*)0x7fff001fefb9 = t801;
    *(uint64_t*)0x7fff001fefb8 = v6829;

    // 0x1801d3ef3: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fe9d7 = t802;
    *(uint8_t*)0x7fff001fe9d6 = t803;
    *(uint8_t*)0x7fff001fe9d5 = t804;
    *(uint8_t*)0x7fff001fe9d4 = t805;
    *(uint8_t*)0x7fff001fe9d3 = t806;
    *(uint8_t*)0x7fff001fe9d2 = t807;
    *(uint8_t*)0x7fff001fe9d1 = t808;
    *(uint64_t*)0x7fff001fe9d0 = v7038;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t809;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t810;

    // 0x18029268a: movdqu xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint128_t*)0x7fff001fe9d8 = 0x0;

    // 0x18029268e: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint8_t*)0x7fff001fe9e8 = 0x0;
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint128_t*)0x7fff001fe9e0 = 0x0;

    // 0x1801d3f18: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001fea0f = t811;
    *(uint8_t*)0x7fff001fea0e = t812;
    *(uint8_t*)0x7fff001fea0d = t813;
    *(uint8_t*)0x7fff001fea0c = t814;
    *(uint8_t*)0x7fff001fea0b = t815;
    *(uint8_t*)0x7fff001fea0a = t816;
    *(uint8_t*)0x7fff001fea09 = t817;
    *(uint64_t*)0x7fff001fea08 = v7170;

    // 0x1801d3f1d: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001fe9f7 = t811;
    *(uint8_t*)0x7fff001fe9f6 = t812;
    *(uint8_t*)0x7fff001fe9f5 = t813;
    *(uint8_t*)0x7fff001fe9f4 = t814;
    *(uint8_t*)0x7fff001fe9f3 = t815;
    *(uint8_t*)0x7fff001fe9f2 = t816;
    *(uint8_t*)0x7fff001fe9f1 = t817;
    *(uint64_t*)0x7fff001fe9f0 = v7170;

    // 0x1801d3f5f: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001fea07 = t818;
    *(uint8_t*)0x7fff001fea06 = t819;
    *(uint8_t*)0x7fff001fea05 = t820;
    *(uint8_t*)0x7fff001fea04 = t821;
    *(uint8_t*)0x7fff001fea03 = t822;
    *(uint8_t*)0x7fff001fea02 = t823;
    *(uint8_t*)0x7fff001fea01 = t824;
    *(uint64_t*)0x7fff001fea00 = v7207;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t825;

    // 0x180292019: mov qword ptr [rax], r8
    *(uint64_t*)0x7fff001fea26 = v7282;

    // 0x1801d3f69: mov qword ptr [rsp + 0x300], rbx
    *(uint64_t*)0x7fff001fec90 = v7230;

    // 0x1801d3f71: mov qword ptr [rsp + 0xf0], rbx
    *(uint64_t*)0x7fff001fea80 = v7230;

    // 0x1801d3f79: imul edx, r12d, 0x72eb10ff
    *(bytes<0>*)<sym> = t826;

    // 0x1801d3f80: xor edx, 0x46b57ff6
    *(bytes<0>*)<sym> = t827;

    // 0x1801d3f86: imul ebp, r12d, 0xda0d0794
    *(bytes<0>*)<sym> = t828;

    // 0x1801d3f8d: xor ebp, 0x91ae1c25
    *(bytes<0>*)<sym> = t829;

    // 0x1801d3f93: imul r13d, r12d, 0xe8fe9569
    *(bytes<0>*)<sym> = t830;

    // 0x1801d3f9a: xor r13d, 0xc8051715
    *(bytes<0>*)<sym> = t831;

    // 0x1801d3fa1: imul ebx, r12d, 0x1433067
    *(bytes<0>*)<sym> = t832;

    // 0x1801d3fa8: xor ebx, 0x26a7889f
    *(bytes<0>*)<sym> = t833;

    // 0x1801d3fae: lea eax, [r12 + r12]
    *(bytes<0>*)<sym> = t834;

    // 0x1801d3fb2: lea eax, [rax + rax*4]
    *(bytes<0>*)<sym> = t835;

    // 0x1801d3fb5: xor eax, 0x17
    *(bytes<0>*)<sym> = t836;

    // 0x1801d3ff0: shl r10d, cl
    *(bytes<0>*)<sym> = t837;

    // 0x1801d3ff3: xor r10d, edx
    *(bytes<0>*)<sym> = t838;

    // 0x1801d3ffc: shr r11d, cl
    *(bytes<0>*)<sym> = t839;

    // 0x1801d3fff: xor r11d, r10d
    *(bytes<0>*)<sym> = t840;

    // 0x1801d4007: shl edx, cl
    *(bytes<0>*)<sym> = t841;

    // 0x1801d4009: xor edx, r11d
    *(bytes<0>*)<sym> = t842;

    // 0x1801d401b: xor ecx, edx
    *(bytes<0>*)<sym> = t843;

    // 0x1801d4025: mov dword ptr [r10 + rsi*4], ecx
    *(uint8_t*)0x7fff001fea29 = t844;
    *(uint8_t*)0x7fff001fea28 = t845;
    *(uint8_t*)0x7fff001fea27 = t846;
    *(uint32_t*)0x7fff001fea26 = v7488;

    // 0x1801d4032: cmp rcx, r9
    *(bytes<0>*)<sym> = t847;

    // 0x1801d3ff0: shl r10d, cl
    *(bytes<0>*)<sym> = t848;

    // 0x1801d3ff3: xor r10d, edx
    *(bytes<0>*)<sym> = t849;

    // 0x1801d3ffc: shr r11d, cl
    *(bytes<0>*)<sym> = t850;

    // 0x1801d3fff: xor r11d, r10d
    *(bytes<0>*)<sym> = t851;

    // 0x1801d4007: shl edx, cl
    *(bytes<0>*)<sym> = t852;

    // 0x1801d4009: xor edx, r11d
    *(bytes<0>*)<sym> = t853;

    // 0x1801d401b: xor ecx, edx
    *(bytes<0>*)<sym> = t854;

    // 0x1801d4025: mov dword ptr [r10 + rsi*4], ecx
    *(uint8_t*)0x7fff001fea2d = t855;
    *(uint8_t*)0x7fff001fea2c = t856;
    *(uint8_t*)0x7fff001fea2b = t857;
    *(uint8_t*)0x7fff001fea2a = t858;
    *(uint32_t*)0x7fff001fea2a = v7602;

    // 0x1801d4032: cmp rcx, r9
    *(bytes<0>*)<sym> = t859;

    // 0x1801d3ff0: shl r10d, cl
    *(bytes<0>*)<sym> = t860;

    // 0x1801d3ff3: xor r10d, edx
    *(bytes<0>*)<sym> = t861;

    // 0x1801d3ffc: shr r11d, cl
    *(bytes<0>*)<sym> = t862;

    // 0x1801d3fff: xor r11d, r10d
    *(bytes<0>*)<sym> = t863;

    // 0x1801d4007: shl edx, cl
    *(bytes<0>*)<sym> = t864;

    // 0x1801d4009: xor edx, r11d
    *(bytes<0>*)<sym> = t865;

    // 0x1801d401b: xor ecx, edx
    *(bytes<0>*)<sym> = t866;

    // 0x1801d4025: mov dword ptr [r10 + rsi*4], ecx
    *(uint8_t*)0x7fff001fea31 = t867;
    *(uint8_t*)0x7fff001fea30 = t868;
    *(uint8_t*)0x7fff001fea2f = t869;
    *(uint8_t*)0x7fff001fea2e = t870;
    *(uint32_t*)0x7fff001fea2e = v7716;

    // 0x1801d4032: cmp rcx, r9
    *(bytes<0>*)<sym> = t871;

    // 0x1801d4037: mov qword ptr [rsp + 0x80], rdi
    *(uint8_t*)0x7fff001fea17 = t872;
    *(uint8_t*)0x7fff001fea16 = t873;
    *(uint8_t*)0x7fff001fea15 = t874;
    *(uint8_t*)0x7fff001fea14 = t875;
    *(uint8_t*)0x7fff001fea13 = t876;
    *(uint8_t*)0x7fff001fea12 = t877;
    *(uint8_t*)0x7fff001fea11 = t878;
    *(uint64_t*)0x7fff001fea10 = v6977;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t879;

    // 0x180292050: cmp r8, 0x20
    *(bytes<0>*)<sym> = t880;

    // 0x180292061: movdqu xmmword ptr [rcx], xmm1
    *(uint128_t*)0x7fff001fea32 = 0x130016ea4c82dad3247e9687d0629edc;

    // 0x180292065: movdqu xmmword ptr [rcx + r8 - 0x10], xmm2
    *(uint128_t*)0x7fff001fea3a = 0x73aa88df78343b6d130016ea4c82dad3;

    // 0x1801d406c: mov qword ptr [rsp + 0x300], r15
    *(uint64_t*)0x7fff001fec90 = v7786;

    // 0x1801d4074: mov qword ptr [rsp + 0xf0], r15
    *(uint64_t*)0x7fff001fea80 = v7786;

    // 0x1801d407c: imul eax, r12d, 0x735636a7
    *(bytes<0>*)<sym> = t881;

    // 0x1801d4083: xor eax, 0xf9d6b242
    *(bytes<0>*)<sym> = t882;

    // 0x1801d4088: imul edx, r12d, 0x56758913
    *(bytes<0>*)<sym> = t883;

    // 0x1801d408f: xor edx, 0x9a80b5bb
    *(bytes<0>*)<sym> = t884;

    // 0x1801d4095: imul r8d, r12d, 0x2d69bbc7
    *(bytes<0>*)<sym> = t885;

    // 0x1801d409c: xor r8d, 0xb1cb2002
    *(bytes<0>*)<sym> = t886;

    // 0x1801d40a3: lea ecx, [r12 + r12*8]
    *(bytes<0>*)<sym> = t887;

    // 0x1801d40a7: xor ecx, 0x16
    *(bytes<0>*)<sym> = t888;

    // 0x1801d40b4: mov qword ptr [rsp + 0x30], r12
    *(uint8_t*)0x7fff001fe9c7 = t889;
    *(uint8_t*)0x7fff001fe9c6 = t890;
    *(uint8_t*)0x7fff001fe9c5 = t891;
    *(uint8_t*)0x7fff001fe9c4 = t892;
    *(uint8_t*)0x7fff001fe9c3 = t893;
    *(uint8_t*)0x7fff001fe9c2 = t894;
    *(uint8_t*)0x7fff001fe9c1 = t895;
    *(uint64_t*)0x7fff001fe9c0 = v7023;

    // 0x1801d40ca: imul eax, edx
    *(bytes<0>*)<sym> = t896;

    // 0x1801d40cd: add eax, r8d
    *(bytes<0>*)<sym> = t897;

    // 0x1801d40de: xor esi, eax
    *(bytes<0>*)<sym> = t898;

    // 0x1801d40e8: mov dword ptr [r15 + r10*4], esi
    *(uint8_t*)0x7fff001fea35 = t899;
    *(uint8_t*)0x7fff001fea34 = t900;
    *(uint8_t*)0x7fff001fea33 = t901;
    *(uint32_t*)0x7fff001fea32 = v7991;

    // 0x1801d40f5: cmp rsi, r11
    *(bytes<0>*)<sym> = t902;

    // 0x1801d40ca: imul eax, edx
    *(bytes<0>*)<sym> = t903;

    // 0x1801d40cd: add eax, r8d
    *(bytes<0>*)<sym> = t904;

    // 0x1801d40de: xor esi, eax
    *(bytes<0>*)<sym> = t905;

    // 0x1801d40e8: mov dword ptr [r15 + r10*4], esi
    *(uint8_t*)0x7fff001fea39 = t906;
    *(uint8_t*)0x7fff001fea38 = t907;
    *(uint8_t*)0x7fff001fea37 = t908;
    *(uint8_t*)0x7fff001fea36 = t909;
    *(uint32_t*)0x7fff001fea36 = v8057;

    // 0x1801d40f5: cmp rsi, r11
    *(bytes<0>*)<sym> = t910;

    // 0x1801d40ca: imul eax, edx
    *(bytes<0>*)<sym> = t911;

    // 0x1801d40cd: add eax, r8d
    *(bytes<0>*)<sym> = t912;

    // 0x1801d40de: xor esi, eax
    *(bytes<0>*)<sym> = t913;

    // 0x1801d40e8: mov dword ptr [r15 + r10*4], esi
    *(uint8_t*)0x7fff001fea3d = t914;
    *(uint8_t*)0x7fff001fea3c = t915;
    *(uint8_t*)0x7fff001fea3b = t916;
    *(uint32_t*)0x7fff001fea3a = v8123;

    // 0x1801d40f5: cmp rsi, r11
    *(bytes<0>*)<sym> = t917;

    // 0x1801d40ca: imul eax, edx
    *(bytes<0>*)<sym> = t918;

    // 0x1801d40cd: add eax, r8d
    *(bytes<0>*)<sym> = t919;

    // 0x1801d40de: xor esi, eax
    *(bytes<0>*)<sym> = t920;

    // 0x1801d40e8: mov dword ptr [r15 + r10*4], esi
    *(uint8_t*)0x7fff001fea41 = t921;
    *(uint8_t*)0x7fff001fea40 = t922;
    *(uint8_t*)0x7fff001fea3f = t923;
    *(uint8_t*)0x7fff001fea3e = t924;
    *(uint32_t*)0x7fff001fea3e = v8189;

    // 0x1801d40f5: cmp rsi, r11
    *(bytes<0>*)<sym> = t925;

    // 0x1801d40ca: imul eax, edx
    *(bytes<0>*)<sym> = t926;

    // 0x1801d40cd: add eax, r8d
    *(bytes<0>*)<sym> = t927;

    // 0x1801d40de: xor esi, eax
    *(bytes<0>*)<sym> = t928;

    // 0x1801d40e8: mov dword ptr [r15 + r10*4], esi
    *(uint8_t*)0x7fff001fea45 = t929;
    *(uint8_t*)0x7fff001fea44 = t930;
    *(uint8_t*)0x7fff001fea43 = t931;
    *(uint8_t*)0x7fff001fea42 = t932;
    *(uint32_t*)0x7fff001fea42 = v8255;

    // 0x1801d40f5: cmp rsi, r11
    *(bytes<0>*)<sym> = t933;

    // 0x1801d40ca: imul eax, edx
    *(bytes<0>*)<sym> = t934;

    // 0x1801d40cd: add eax, r8d
    *(bytes<0>*)<sym> = t935;

    // 0x1801d40de: xor esi, eax
    *(bytes<0>*)<sym> = t936;

    // 0x1801d40e8: mov dword ptr [r15 + r10*4], esi
    *(uint8_t*)0x7fff001fea49 = t937;
    *(uint8_t*)0x7fff001fea48 = t938;
    *(uint8_t*)0x7fff001fea47 = t939;
    *(uint8_t*)0x7fff001fea46 = t940;
    *(uint32_t*)0x7fff001fea46 = v8321;

    // 0x1801d40f5: cmp rsi, r11
    *(bytes<0>*)<sym> = t941;

    // 0x1801d4140: mov qword ptr [rsp + 0x68], r8
    *(uint8_t*)0x7fff001fe9ff = t942;
    *(uint8_t*)0x7fff001fe9fe = t943;
    *(uint8_t*)0x7fff001fe9fd = t944;
    *(uint8_t*)0x7fff001fe9fc = t945;
    *(uint8_t*)0x7fff001fe9fb = t946;
    *(uint8_t*)0x7fff001fe9fa = t947;
    *(uint8_t*)0x7fff001fe9f9 = t948;
    *(uint64_t*)0x7fff001fe9f8 = v8376;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t949;

    // 0x180292050: cmp r8, 0x20
    *(bytes<0>*)<sym> = t950;

    // 0x180292071: cmp rcx, rdx
    *(bytes<0>*)<sym> = t951;

    // 0x180292078: cmp rcx, r9
    *(bytes<0>*)<sym> = t952;

    // 0x180292081: cmp dword ptr [rip + 0x77f90], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292370: cmp r8, 0x800
    *(bytes<0>*)<sym> = t953;

    // 0x180292391: cmp r8, 0x80
    *(bytes<0>*)<sym> = t954;

    // 0x180292496: movdqu xmmword ptr [rcx + r9 - 0x30], xmm1
    *(uint128_t*)0x7fff001fea5a = 0x80a3e6603fbe9c9a73e2ae8b98c1b58c;

    // 0x1802924a4: movdqu xmmword ptr [rcx + r9 - 0x20], xmm1
    *(uint128_t*)0x7fff001fea6a = 0x641486031557ecfdb0c9eeccd7f7d5d8;

    // 0x1802924ab: movdqu xmmword ptr [rcx + r8 - 0x10], xmm5
    *(uint128_t*)0x7fff001fea70 = 0xa886130db3f2641486031557ecfdb0c9;

    // 0x1802924b2: movdqu xmmword ptr [rax], xmm0
    *(uint128_t*)0x7fff001fea4a = 0x52d8003793d1084bd1cf9b4696b486c9;

    // 0x1801d414a: mov qword ptr [rsp + 0x300], r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xea;
    *(uint64_t*)0x7fff001fec90 = v8399;

    // 0x1801d4152: mov qword ptr [rsp + 0xf0], r15
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x7f;
    *(uint8_t*)0x7fff001fea84 = 0xff;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x1f;
    *(uint8_t*)0x7fff001fea81 = 0xea;
    *(uint64_t*)0x7fff001fea80 = v8399;

    // 0x1801d415a: imul eax, edi, 0xfb55ff2c
    *(bytes<0>*)<sym> = t955;

    // 0x1801d4160: xor eax, 0xc544a7cd
    *(bytes<0>*)<sym> = t956;

    // 0x1801d4165: imul edx, edi, 0xb6416615
    *(bytes<0>*)<sym> = t957;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t958;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t959;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea4d = t960;
    *(uint8_t*)0x7fff001fea4c = t961;
    *(uint8_t*)0x7fff001fea4b = t962;
    *(uint32_t*)0x7fff001fea4a = v8691;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t963;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t964;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t965;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t966;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t967;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t968;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t969;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t970;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t971;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t972;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea51 = t973;
    *(uint8_t*)0x7fff001fea50 = t974;
    *(uint8_t*)0x7fff001fea4f = t975;
    *(uint8_t*)0x7fff001fea4e = t976;
    *(uint32_t*)0x7fff001fea4e = v8814;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t977;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t978;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t979;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t980;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t981;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t982;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t983;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t984;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t985;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t986;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea55 = t987;
    *(uint8_t*)0x7fff001fea54 = t988;
    *(uint8_t*)0x7fff001fea53 = t989;
    *(uint8_t*)0x7fff001fea52 = t990;
    *(uint32_t*)0x7fff001fea52 = v8937;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t991;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t992;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t993;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t994;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t995;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t996;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t997;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t998;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t999;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1000;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea59 = t1001;
    *(uint8_t*)0x7fff001fea58 = t1002;
    *(uint8_t*)0x7fff001fea57 = t1003;
    *(uint8_t*)0x7fff001fea56 = t1004;
    *(uint32_t*)0x7fff001fea56 = v9060;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1005;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1006;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1007;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1008;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1009;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1010;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1011;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1012;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1013;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1014;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea5d = t1015;
    *(uint8_t*)0x7fff001fea5c = t1016;
    *(uint8_t*)0x7fff001fea5b = t1017;
    *(uint32_t*)0x7fff001fea5a = v9183;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1018;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1019;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1020;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1021;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1022;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1023;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1024;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1025;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1026;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1027;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea61 = t1028;
    *(uint8_t*)0x7fff001fea60 = t1029;
    *(uint8_t*)0x7fff001fea5f = t1030;
    *(uint8_t*)0x7fff001fea5e = t1031;
    *(uint32_t*)0x7fff001fea5e = v9306;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1032;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1033;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1034;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1035;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1036;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1037;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1038;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1039;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1040;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1041;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea65 = t1042;
    *(uint8_t*)0x7fff001fea64 = t1043;
    *(uint8_t*)0x7fff001fea63 = t1044;
    *(uint8_t*)0x7fff001fea62 = t1045;
    *(uint32_t*)0x7fff001fea62 = v9429;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1046;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1047;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1048;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1050;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1051;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1052;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1053;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1054;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1055;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea69 = t1056;
    *(uint8_t*)0x7fff001fea68 = t1057;
    *(uint8_t*)0x7fff001fea67 = t1058;
    *(uint8_t*)0x7fff001fea66 = t1059;
    *(uint32_t*)0x7fff001fea66 = v9552;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1060;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1061;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1062;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1063;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1064;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1065;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1066;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1067;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1068;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1069;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea6d = t1070;
    *(uint8_t*)0x7fff001fea6c = t1071;
    *(uint8_t*)0x7fff001fea6b = t1072;
    *(uint32_t*)0x7fff001fea6a = v9675;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1073;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1074;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1075;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1076;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1077;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1078;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1079;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1080;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1081;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1082;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea71 = t1083;
    *(uint8_t*)0x7fff001fea6f = t1084;
    *(uint8_t*)0x7fff001fea6e = t1085;
    *(uint32_t*)0x7fff001fea6e = v9798;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1086;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1087;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1088;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1089;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1090;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1091;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1092;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1093;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1094;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1095;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea75 = t1096;
    *(uint8_t*)0x7fff001fea74 = t1097;
    *(uint8_t*)0x7fff001fea73 = t1098;
    *(uint8_t*)0x7fff001fea72 = t1099;
    *(uint32_t*)0x7fff001fea72 = v9921;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1100;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1101;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1102;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1103;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1104;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1105;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1106;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1107;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1108;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1109;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea79 = t1110;
    *(uint8_t*)0x7fff001fea78 = t1111;
    *(uint8_t*)0x7fff001fea77 = t1112;
    *(uint8_t*)0x7fff001fea76 = t1113;
    *(uint32_t*)0x7fff001fea76 = v10044;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1114;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1115;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1116;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1117;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1118;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1119;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1120;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1121;

    // 0x1801d4192: xor r11d, eax
    *(bytes<0>*)<sym> = t1122;

    // 0x1801d41a1: shl edi, cl
    *(bytes<0>*)<sym> = t1123;

    // 0x1801d41a3: mov dword ptr [r15 + r9*4], r11d
    *(uint8_t*)0x7fff001fea7d = t1124;
    *(uint8_t*)0x7fff001fea7c = t1125;
    *(uint8_t*)0x7fff001fea7b = t1126;
    *(uint8_t*)0x7fff001fea7a = t1127;
    *(uint32_t*)0x7fff001fea7a = v10167;

    // 0x1801d41aa: xor edi, eax
    *(bytes<0>*)<sym> = t1128;

    // 0x1801d41b1: shr eax, cl
    *(bytes<0>*)<sym> = t1129;

    // 0x1801d41b3: xor eax, edi
    *(bytes<0>*)<sym> = t1130;

    // 0x1801d41b8: xor r11d, eax
    *(bytes<0>*)<sym> = t1131;

    // 0x1801d41bd: shl eax, cl
    *(bytes<0>*)<sym> = t1132;

    // 0x1801d41bf: xor eax, r11d
    *(bytes<0>*)<sym> = t1133;

    // 0x1801d41c2: xor eax, 0xdcf2c495
    *(bytes<0>*)<sym> = t1134;

    // 0x1801d41cd: cmp rcx, r10
    *(bytes<0>*)<sym> = t1135;

    // 0x1801d41da: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x7f;
    *(uint8_t*)0x7fff001fe9cc = 0xff;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x1f;
    *(uint8_t*)0x7fff001fe9c9 = 0xea;
    *(uint64_t*)0x7fff001fe9c8 = v10286;

    // 0x1801d41df: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x7f;
    *(uint8_t*)0x7fff001fea1c = 0xff;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x1f;
    *(uint8_t*)0x7fff001fea19 = 0xea;
    *(uint64_t*)0x7fff001fea18 = v10286;

    // 0x1801d4207: imul edx, r8d, 0x301245d8
    *(bytes<0>*)<sym> = t1136;

    // 0x1801d420e: xor edx, 0x292e1936
    *(bytes<0>*)<sym> = t1137;

    // 0x1801d4214: imul ecx, r8d, 0x330e5ae1
    *(bytes<0>*)<sym> = t1138;

    // 0x1801d421b: xor ecx, 0x4b32f00a
    *(bytes<0>*)<sym> = t1139;

    // 0x1801d4235: mov byte ptr [r9 + rax], r8b
    *(uint8_t*)0x7fff001fea7e = t1140;
    *(uint8_t*)0x7fff001fea7e = t1140;

    // 0x1801d4239: shr edx, cl
    *(bytes<0>*)<sym> = t1141;

    // 0x1801d4244: cmp r8, rsi
    *(bytes<0>*)<sym> = t1142;

    // 0x1801d4235: mov byte ptr [r9 + rax], r8b
    *(uint8_t*)0x7fff001fea7f = t1143;
    *(uint8_t*)0x7fff001fea7f = t1143;

    // 0x1801d4239: shr edx, cl
    *(bytes<0>*)<sym> = t1144;

    // 0x1801d4244: cmp r8, rsi
    *(bytes<0>*)<sym> = t1145;

    // 0x1801d4274: imul edx, r12d, 0x722bfcb1
    *(bytes<0>*)<sym> = t1146;

    // 0x1801d427b: xor edx, 0x934646a6
    *(bytes<0>*)<sym> = t1147;

    // 0x1801d42a8: call r10
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x1;
    *(uint8_t*)0x7fff001fe98b = 0x80;
    *(uint8_t*)0x7fff001fe98a = 0x1d;
    *(uint8_t*)0x7fff001fe989 = 0x42;
    *(uint64_t*)0x7fff001fe988 = 0x1801d42ab;

    // 0x18019f608: push r15
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x7f;
    *(uint8_t*)0x7fff001fe984 = 0xff;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x1f;
    *(uint8_t*)0x7fff001fe981 = 0xea;
    *(uint64_t*)0x7fff001fe980 = v10175;

    // 0x18019f60a: push r14
    *(uint8_t*)0x7fff001fe97f = t1148;
    *(uint8_t*)0x7fff001fe97e = t1149;
    *(uint8_t*)0x7fff001fe97d = t1150;
    *(uint8_t*)0x7fff001fe97c = t1151;
    *(uint8_t*)0x7fff001fe97b = t1152;
    *(uint8_t*)0x7fff001fe97a = t1153;
    *(uint8_t*)0x7fff001fe979 = t1154;
    *(uint64_t*)0x7fff001fe978 = v7402;

    // 0x18019f60c: push r13
    *(uint8_t*)0x7fff001fe977 = t1155;
    *(uint8_t*)0x7fff001fe976 = t1156;
    *(uint8_t*)0x7fff001fe975 = t1157;
    *(uint8_t*)0x7fff001fe974 = t1158;
    *(uint8_t*)0x7fff001fe973 = t1159;
    *(uint8_t*)0x7fff001fe972 = t1160;
    *(uint8_t*)0x7fff001fe971 = t1161;
    *(uint64_t*)0x7fff001fe970 = v7360;

    // 0x18019f60e: push r12
    *(uint8_t*)0x7fff001fe96f = t1162;
    *(uint8_t*)0x7fff001fe96e = t1163;
    *(uint8_t*)0x7fff001fe96d = t1164;
    *(uint8_t*)0x7fff001fe96c = t1165;
    *(uint8_t*)0x7fff001fe96b = t1166;
    *(uint8_t*)0x7fff001fe96a = t1167;
    *(uint8_t*)0x7fff001fe969 = t1168;
    *(uint64_t*)0x7fff001fe968 = v10457;

    // 0x18019f610: push rsi
    *(uint8_t*)0x7fff001fe967 = 0xba;
    *(uint8_t*)0x7fff001fe966 = 0x78;
    *(uint8_t*)0x7fff001fe965 = 0x7b;
    *(uint8_t*)0x7fff001fe964 = 0x52;
    *(uint8_t*)0x7fff001fe963 = 0x6c;
    *(uint8_t*)0x7fff001fe962 = 0xfe;
    *(uint8_t*)0x7fff001fe961 = 0x3f;
    *(uint64_t*)0x7fff001fe960 = v8364;

    // 0x18019f611: push rdi
    *(uint8_t*)0x7fff001fe95f = t1169;
    *(uint8_t*)0x7fff001fe95e = t1170;
    *(uint8_t*)0x7fff001fe95d = t1171;
    *(uint8_t*)0x7fff001fe95c = t1172;
    *(uint8_t*)0x7fff001fe95b = t1173;
    *(uint8_t*)0x7fff001fe95a = t1174;
    *(uint8_t*)0x7fff001fe959 = t1175;
    *(uint64_t*)0x7fff001fe958 = v10465;

    // 0x18019f612: push rbp
    *(uint8_t*)0x7fff001fe957 = t1176;
    *(uint8_t*)0x7fff001fe956 = t1177;
    *(uint8_t*)0x7fff001fe955 = t1178;
    *(uint8_t*)0x7fff001fe954 = t1179;
    *(uint8_t*)0x7fff001fe953 = t1180;
    *(uint8_t*)0x7fff001fe952 = t1181;
    *(uint8_t*)0x7fff001fe951 = t1182;
    *(uint64_t*)0x7fff001fe950 = v7347;

    // 0x18019f613: push rbx
    *(uint8_t*)0x7fff001fe94f = t1183;
    *(uint8_t*)0x7fff001fe94e = t1184;
    *(uint8_t*)0x7fff001fe94d = t1185;
    *(uint8_t*)0x7fff001fe94c = t1186;
    *(uint8_t*)0x7fff001fe94b = t1187;
    *(uint8_t*)0x7fff001fe94a = t1188;
    *(uint8_t*)0x7fff001fe949 = t1189;
    *(uint64_t*)0x7fff001fe948 = v7373;

    // 0x18019f618: mov qword ptr [rsp + 0x58], r9
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x1;
    *(uint8_t*)0x7fff001fe93b = 0x80;
    *(uint8_t*)0x7fff001fe93a = 0x30;
    *(uint8_t*)0x7fff001fe939 = 0x47;
    *(uint64_t*)0x7fff001fe938 = v10510;

    // 0x18019f620: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x7f;
    *(uint8_t*)0x7fff001fe944 = 0xff;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x1f;
    *(uint8_t*)0x7fff001fe941 = 0xea;
    *(uint64_t*)0x7fff001fe940 = v10512;

    // 0x18019f671: mov qword ptr [rax], 0
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = 0x0;

    // 0x18019f67a: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fe937 = t1190;
    *(uint8_t*)0x7fff001fe936 = t1191;
    *(uint8_t*)0x7fff001fe935 = t1192;
    *(uint8_t*)0x7fff001fe934 = t1193;
    *(uint8_t*)0x7fff001fe933 = t1194;
    *(uint8_t*)0x7fff001fe932 = t1195;
    *(uint8_t*)0x7fff001fe931 = t1196;
    *(uint64_t*)0x7fff001fe930 = v10722;

    // 0x18022df30: cmp word ptr [rcx], 0
    *(bytes<0>*)<sym> = 0x53;

    // 0x18022df44: cmp word ptr [rcx], 0
    *(bytes<0>*)<sym> = 0x74;
    *(bytes<0>*)<sym> = 0x65;
    *(bytes<0>*)<sym> = 0x61;
    *(bytes<0>*)<sym> = 0x6d;
    *(bytes<0>*)<sym> = 0x50;
    *(bytes<0>*)<sym> = 0x61;
    *(bytes<0>*)<sym> = 0x74;
    *(bytes<0>*)<sym> = 0x68;
    *(bytes<0>*)<sym> = 0x0;

    // 0x18019f68a: imul ecx, ebp, -0x34
    *(bytes<0>*)<sym> = t1197;

    // 0x18019f6ce: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v10995;

    // 0x18019f70e: mov qword ptr [rsp + 0x30], rdi
    *(uint8_t*)0x7fff001fe917 = t1198;
    *(uint8_t*)0x7fff001fe916 = t1199;
    *(uint8_t*)0x7fff001fe915 = t1200;
    *(uint8_t*)0x7fff001fe914 = t1201;
    *(uint8_t*)0x7fff001fe913 = t1202;
    *(uint8_t*)0x7fff001fe912 = t1203;
    *(uint8_t*)0x7fff001fe911 = t1204;
    *(uint64_t*)0x7fff001fe910 = v11046;

    // 0x18019f719: call rax
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x1;
    *(uint8_t*)0x7fff001fe8db = 0x80;
    *(uint8_t*)0x7fff001fe8da = 0x19;
    *(uint8_t*)0x7fff001fe8d9 = 0xf7;
    *(uint64_t*)0x7fff001fe8d8 = 0x18019f71b;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fe8d7 = t1205;
    *(uint8_t*)0x7fff001fe8d6 = t1206;
    *(uint8_t*)0x7fff001fe8d5 = t1207;
    *(uint8_t*)0x7fff001fe8d4 = t1208;
    *(uint8_t*)0x7fff001fe8d3 = t1209;
    *(uint8_t*)0x7fff001fe8d2 = t1210;
    *(uint8_t*)0x7fff001fe8d1 = t1211;
    *(uint64_t*)0x7fff001fe8d0 = v11039;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fe8cf = t1198;
    *(uint8_t*)0x7fff001fe8ce = t1199;
    *(uint8_t*)0x7fff001fe8cd = t1200;
    *(uint8_t*)0x7fff001fe8cc = t1201;
    *(uint8_t*)0x7fff001fe8cb = t1202;
    *(uint8_t*)0x7fff001fe8ca = t1203;
    *(uint8_t*)0x7fff001fe8c9 = t1204;
    *(uint64_t*)0x7fff001fe8c8 = v11046;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fe8c7 = t1183;
    *(uint8_t*)0x7fff001fe8c6 = t1184;
    *(uint8_t*)0x7fff001fe8c5 = t1185;
    *(uint8_t*)0x7fff001fe8c4 = t1186;
    *(uint8_t*)0x7fff001fe8c3 = t1187;
    *(uint8_t*)0x7fff001fe8c2 = t1188;
    *(uint8_t*)0x7fff001fe8c1 = t1189;
    *(uint64_t*)0x7fff001fe8c0 = v7373;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t1212;
```
