# Devirtualized pseudocode — chain driver_140429499

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140429499` |
| seed | `0x3cdfc51faca68704` |
| insns_emulated | `4000` |
| expected_insns | `1787` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25696` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1688 |
| raw mem_writes | 5957 |
| stmts after lifting | 3497 |
| constant-only writes before fold | 1713 |
| constant-only writes after fold  | 1713 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 992 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.80 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0xfffffffffffffed8
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25698
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3196)
    t2 = zext<?>(v3199)
    t3 = zext<?>(v3207)
    t4 = zext<?>(v3210)
    t5 = zext<?>(v3231)
    t6 = zext<?>(v3241)
    t7 = concat(0x0, (((~(v3258) & ~(v3262)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3266)
    t9 = zext<?>(v3275)
   t10 = zext<?>(v3284)
   t11 = zext<?>(v3292)
   t12 = zext<?>(v3300)
   t13 = zext<?>(v3308)
   t14 = zext<?>(v3311)
   t15 = concat(extract<63:8>(v3285), (((~(v3321) & ~(v3325)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, ((((~(v3258) & ~(v3262)) == 1) ? 0x1 : 0x0) | (((~(v3321) & ~(v3325)) == 1) ? 0x1 : 0x0)))
   t17 = concat(0x0, (((((~(v3258) & ~(v3262)) == 1) ? 0x1 : 0x0) | (((~(v3321) & ~(v3325)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3311)))
   t18 = concat(0x0, ((((((~(v3258) & ~(v3262)) == 1) ? 0x1 : 0x0) | (((~(v3321) & ~(v3325)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3311)) + 0xf))
   t19 = zext<?>(v3353)
   t20 = zext<?>(v3358)
   t21 = zext<?>(v3366)
   t22 = zext<?>(v3374)
   t23 = sext<?>(v3374)
   t24 = (v3397 & v3395)
   t25 = (v3399 * 0x128)
   t26 = (v3393 >> 0x15)
   t27 = (v3410 & v3395)
   t28 = (v3417 * 0x128)
   t29 = (v3428 << 0x15)
   t30 = (v3430 + v3406)
   t31 = (v3445 & v3437)
   t32 = zext<?>(v3467)
   t33 = zext<?>(v3470)
   t34 = zext<?>(v3473)
   t35 = zext<?>(v3482)
   t36 = zext<?>(v3485)
   t37 = zext<?>(v3495)
   t38 = zext<?>(v3503)
   t39 = (v3511 >> 0x1a)
   t40 = concat(0x0, (((~(v3540) & ~(v3544)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3556)
   t42 = zext<?>(v3559)
   t43 = concat(extract<63:8>(v3354), (v3352 >> 0x3))
   t44 = zext<?>(v3576)
   t45 = zext<?>(v3579)
   t46 = -(v3580)
   t47 = (v3395 & v3587)
   t48 = (v3595 * 0x128)
   t49 = (v3587 * 0x25000000)
   t50 = (v3606 + v3602)
   t51 = (v3629 >> 0x1a)
   t52 = zext<?>(v3638)
   t53 = ((v3610 + v3639) + zext<?>(v3648))
   t54 = zext<?>(v3662)
   t55 = zext<?>(v3678)
   t56 = zext<?>(v3686)
   t57 = zext<?>(v3694)
   t58 = (v3695 << 0x1a)
   t59 = (v3504 | v3705)
   t60 = zext<?>(v3723)
   t61 = zext<?>(v3731)
   t62 = (v3741 >> 0x34)
   t63 = zext<?>(v3750)
   t64 = zext<?>(v3753)
   t65 = zext<?>(v3761)
   t66 = zext<?>(v3770)
   t67 = concat(extract<63:16>(v3754), ((extract<15:0>(v3753) + extract<15:0>(v3743)) + zext<?>(v3780)))
   t68 = concat(0x0, ((v3806 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v3810)
   t70 = concat(0x0, (((~(v3827) & ~(v3831)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v3835)
   t72 = zext<?>(v3843)
   t73 = (v3844 << 0x34)
   t74 = (v3712 & v3859)
   t75 = (v3861 - v3868)
   t76 = (v3870 + v3852)
   t77 = (v4136 - v3886)
   t78 = (v5028 ^ v5026)
   t79 = (v5032 * v5026)
   t80 = (v5043 >> 0x3c)
   t81 = (v5052 >> 0x20)
   t82 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t83 = (v5061 ^ v5039)
   t84 = (v5068 * v5026)
   t85 = (v5081 ^ v5079)
   t86 = (v5083 * v5079)
   t87 = (v5094 >> 0x3c)
   t88 = (v5103 >> 0x20)
   t89 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
   t90 = (v5112 ^ v5090)
   t91 = (v5119 * v5079)
   t92 = (v5075 ^ v5126)
   t93 = (v5141 ^ v5139)
   t94 = (v5156 * v5139)
   t95 = (v5167 >> 0x3c)
   t96 = (v5176 >> 0x20)
   t97 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t98 = (v5192 ^ v5130)
   t99 = (v5185 ^ v5163)
  t100 = (v5201 * v5139)
  t101 = (v5208 ^ v5137)
  t102 = (v5230 ^ v5212)
  t103 = (v5232 | v5194)
  t104 = (v5143 ^ v5246)
  t105 = (v5248 * v5246)
  t106 = (v5259 >> 0x3c)
  t107 = (v5268 >> 0x20)
  t108 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t109 = (v5277 ^ v5255)
  t110 = (v5284 * v5246)
  t111 = (v5291 ^ v5137)
  t112 = (v5302 ^ v5295)
  t113 = (v5304 | v5239)
  t114 = concat(0x0, ((v5347 == 1) ? 0x1 : 0x0))
  t115 = (v3886 + v5498)
  t116 = (v6058 & v6054)
  t117 = (v6060 + v6060)
  t118 = (v6054 + v5541)
  t119 = (v6075 - v6067)
  t120 = (v6103 & v6101)
  t121 = (v6083 & v6101)
  t122 = (v6121 >> 0x2a)
  t123 = (v6132 >> 0x29)
  t124 = zext<?>(v6141)
  t125 = zext<?>(v6144)
  t126 = (v6085 & v6101)
  t127 = concat(0x0, (((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v6191)
  t129 = zext<?>(v6209)
  t130 = zext<?>(v6212)
  t131 = zext<?>(v6221)
  t132 = zext<?>(v6230)
  t133 = (v6231 << 0x2a)
  t134 = (v6239 | v6152)
  t135 = (v6295 & v6056)
  t136 = (v6297 + v6297)
  t137 = (v6056 + v6312)
  t138 = (v6314 - v6304)
  t139 = (v6316 & v6330)
  t140 = zext<?>(v6339)
  t141 = zext<?>(v6342)
  t142 = zext<?>(v6358)
  t143 = zext<?>(v6361)
  t144 = (v6318 & v6330)
  t145 = zext<?>(v6385)
  t146 = zext<?>(v6394)
  t147 = (v6395 << 0x2a)
  t148 = (v6403 | v6370)
  t149 = (v6455 & v6056)
  t150 = (v6457 + v6457)
  t151 = (v6056 + v6472)
  t152 = (v6474 - v6464)
  t153 = (v6476 & v6330)
  t154 = zext<?>(v6499)
  t155 = zext<?>(v6502)
  t156 = zext<?>(v6518)
  t157 = zext<?>(v6521)
  t158 = (v6478 & v6490)
  t159 = zext<?>(v6545)
  t160 = zext<?>(v6554)
  t161 = (v6555 << 0x2a)
  t162 = (v6563 | v6530)
  t163 = (v6606 & v6604)
  t164 = (v6608 + v6608)
  t165 = (v6604 + v6056)
  t166 = (v6623 - v6615)
  t167 = (v6631 & v6490)
  t168 = zext<?>(v6652)
  t169 = zext<?>(v6655)
  t170 = (v6633 & v6490)
  t171 = concat(0x0, (((~(v6679) & ~(v6683)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6687)
  t173 = zext<?>(v6703)
  t174 = zext<?>(v6706)
  t175 = zext<?>(v6728)
  t176 = zext<?>(v6737)
  t177 = (v6738 << 0x2a)
  t178 = (v6746 | v6663)
  t179 = (v6802 & v6056)
  t180 = (v6804 + v6804)
  t181 = (v6800 + v6056)
  t182 = (v6819 - v6811)
  t183 = (v6821 & v6835)
  t184 = (v6844 >> 0x2a)
  t185 = (v6800 >> 0x29)
  t186 = zext<?>(v6862)
  t187 = zext<?>(v6889)
  t188 = (v6823 & v6835)
  t189 = zext<?>(v6913)
  t190 = (v6914 << 0x2a)
  t191 = (v6922 | v6898)
  t192 = (v6980 & v6978)
  t193 = (v6982 + v6982)
  t194 = (v6978 + v6056)
  t195 = (v6997 - v6989)
  t196 = (v7005 & v7021)
  t197 = zext<?>(v7030)
  t198 = zext<?>(v7033)
  t199 = (v7007 & v7021)
  t200 = concat(0x0, (((~(v7057) & ~(v7061)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v7065)
  t202 = zext<?>(v7081)
  t203 = zext<?>(v7084)
  t204 = zext<?>(v7093)
  t205 = zext<?>(v7102)
  t206 = (v7103 << 0x2a)
  t207 = (v7111 | v7041)
  t208 = (v7167 & v7165)
  t209 = (v7169 + v7169)
  t210 = (v6056 + v7165)
  t211 = (v7184 - v7176)
  t212 = (v7186 & v7021)
  t213 = zext<?>(v7207)
  t214 = zext<?>(v7210)
  t215 = (v7188 & v7021)
  t216 = concat(0x0, (((~(v7234) & ~(v7238)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7242)
  t218 = zext<?>(v7258)
  t219 = zext<?>(v7261)
  t220 = zext<?>(v7270)
  t221 = zext<?>(v7279)
  t222 = (v7280 << 0x2a)
  t223 = (v7288 | v7218)
  t224 = (v7340 & v6056)
  t225 = (v7342 + v7342)
  t226 = (v6056 + v7357)
  t227 = (v7359 - v7349)
  t228 = (v7361 & v7021)
  t229 = zext<?>(v7382)
  t230 = zext<?>(v7385)
  t231 = zext<?>(v7401)
  t232 = zext<?>(v7404)
  t233 = (v7363 & v7021)
  t234 = zext<?>(v7428)
  t235 = zext<?>(v7437)
  t236 = (v7438 << 0x2a)
  t237 = (v7446 | v7413)
  t238 = (v7500 & v6056)
  t239 = (v7502 + v7502)
  t240 = (v6056 + v7517)
  t241 = (v7519 - v7509)
  t242 = (v7521 & v7021)
  t243 = zext<?>(v7542)
  t244 = zext<?>(v7547)
  t245 = zext<?>(v7563)
  t246 = zext<?>(v7566)
  t247 = (v7523 & v7021)
  t248 = zext<?>(v7592)
  t249 = zext<?>(v7601)
  t250 = (v7602 << 0x2a)
  t251 = (v7610 | v7575)
  t252 = (v7655 & v7653)
  t253 = (v7657 + v7657)
  t254 = (v7653 + v6056)
  t255 = (v7672 - v7664)
  t256 = (v7680 & v7582)
  t257 = zext<?>(v7725)
  t258 = zext<?>(v7728)
  t259 = (v7682 & v7582)
  t260 = concat(0x0, (((~(v7752) & ~(v7756)) == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v7771)
  t262 = zext<?>(v7787)
  t263 = zext<?>(v7792)
  t264 = zext<?>(v7801)
  t265 = zext<?>(v7810)
  t266 = (v7811 << 0x2a)
  t267 = (v7819 | v7736)
  t268 = (v7866 & v7864)
  t269 = (v7868 + v7868)
  t270 = (v6056 + v7864)
  t271 = (v7883 - v7875)
  t272 = (v7885 & v7582)
  t273 = zext<?>(v7917)
  t274 = zext<?>(v7920)
  t275 = (v7887 & v7582)
  t276 = concat(0x0, (((~(v7944) & ~(v7948)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v7952)
  t278 = zext<?>(v7968)
  t279 = zext<?>(v7977)
  t280 = zext<?>(v7986)
  t281 = (v7987 << 0x2a)
  t282 = (v7995 | v7928)
  t283 = (v8038 & v6056)
  t284 = (v8040 + v8040)
  t285 = (v6056 + v8055)
  t286 = (v8057 - v8047)
  t287 = (v8059 & v7582)
  t288 = zext<?>(v8082)
  t289 = zext<?>(v8085)
  t290 = zext<?>(v8101)
  t291 = zext<?>(v8115)
  t292 = (v8061 & v7582)
  t293 = zext<?>(v8139)
  t294 = zext<?>(v8163)
  t295 = (v8164 << 0x2a)
  t296 = (v8172 | v8124)
  t297 = (v8215 & v6056)
  t298 = (v8217 + v8217)
  t299 = (v6056 + v8232)
  t300 = (v8234 - v8224)
  t301 = (v8236 & v8261)
  t302 = zext<?>(v8270)
  t303 = zext<?>(v8273)
  t304 = zext<?>(v8289)
  t305 = zext<?>(v8292)
  t306 = (v8238 & v8261)
  t307 = zext<?>(v8318)
  t308 = zext<?>(v8327)
  t309 = (v8328 << 0x2a)
  t310 = (v8336 | v8301)
  t311 = zext<?>(v8381)
  t312 = zext<?>(v8384)
  t313 = zext<?>(v8392)
  t314 = zext<?>(v8401)
  t315 = (v8402 - v8393)
  t316 = (0x493d8abb + v8404)
  t317 = (v8429 | 0x3f)
  t318 = -(v8431)
  t319 = (v8404 + v8438)
  t320 = (v8446 + 0x493d8afa)
  t321 = (v8404 + 0x493d8afa)
  t322 = concat(0x0, (((~(v8473) & ~(v8477)) == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v8504)
  t324 = (v8505 << 0x2a)
  t325 = (v8448 & v8308)
  t326 = (v8531 | v8524)
  t327 = (v8793 & v8780)
  t328 = (v8795 + v8795)
  t329 = (v6056 + v8780)
  t330 = (v8810 - v8802)
  t331 = (v8812 & v8538)
  t332 = zext<?>(v8861)
  t333 = zext<?>(v8864)
  t334 = (v8814 & v8538)
  t335 = concat(0x0, (((~(v8888) & ~(v8892)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v8896)
  t337 = zext<?>(v8914)
  t338 = zext<?>(v8923)
  t339 = zext<?>(v8932)
  t340 = (v8933 << 0x2a)
  t341 = (v8941 | v8872)
  t342 = (v8948 >> 0x4)
  t343 = (v8955 - v8742)
  t344 = (v8972 - v8970)
  t345 = (v8988 + v8980)
  t346 = (v9460 ^ v9458)
  t347 = (v9462 * v9458)
  t348 = (v9473 >> 0x3c)
  t349 = (v9482 >> 0x20)
  t350 = (v9484 >> (zext<64>(extract<7:0>(v9475)) & 0x3f))
  t351 = (v9491 ^ v9469)
  t352 = (v9508 * v9458)
  t353 = (v9515 ^ v5137)
  t354 = (v9537 - v9214)
  t355 = (v9583 + v9575)
  t356 = -(v9683)
  t357 = (v9683 + v9693)
  t358 = (v10014 & v10010)
  t359 = (v10016 + v10016)
  t360 = (v10010 + v10012)
  t361 = (v10031 - v10023)
  t362 = -(v9697)
  t363 = -(v10065)
  t364 = (v10039 & v10099)
  t365 = zext<?>(v10110)
  t366 = zext<?>(v10113)
  t367 = (v10041 & v10099)
  t368 = concat(0x0, (((~(v10137) & ~(v10141)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v10145)
  t370 = zext<?>(v10163)
  t371 = zext<?>(v10189)
  t372 = zext<?>(v10198)
  t373 = (v10199 << 0x2a)
  t374 = (v10207 | v10121)
  t375 = (v10221 * v10214)
  t376 = (v10223 - v9697)
  t377 = (v10304 - v10306)
  t378 = (v10308 + v10297)
  t379 = -(v10306)
  t380 = (v10316 - v10336)
  t381 = (v10348 + v10340)
  t382 = (v10306 + v10364)
  t383 = -(v10364)
  t384 = (v10431 << 0x2a)
  t385 = (v10433 + v3447)
  t386 = (v10491 - v10448)
  t387 = (v10567 * v10569)
  t388 = (v10581 * v10579)
  t389 = (v10583 + v10571)
  t390 = (v10575 * v10565)
  t391 = (v10599 * v10569)
  t392 = (v10601 * v10579)
  t393 = (v10603 + v10595)
  t394 = (v10607 + v10595)
  t395 = -(v11010)
  t396 = (v11036 - v11030)
  t397 = (v11010 + v11058)
  t398 = -(v11058)
  t399 = (v11390 & v11392)
  t400 = (v11401 + v11392)
  t401 = (v11394 + v11394)
  t402 = (v11403 - v11411)
  t403 = (v11419 & v11467)
  t404 = zext<?>(v11478)
  t405 = zext<?>(v11496)
  t406 = (v11421 & v11467)
  t407 = zext<?>(v11520)
  t408 = zext<?>(v11529)
  t409 = (v11530 << 0x2a)
  t410 = (v11538 | v11505)
  t411 = (v11552 * v11545)
  t412 = (v11554 + v11292)
  t413 = (v11734 - v11712)
  t414 = (v11724 + v11760)
  t415 = -(v11760)
  t416 = (v11840 - v11842)
  t417 = (v11886 - v11884)
  t418 = (v11888 + v11877)
  t419 = -(v11884)
  t420 = (v11896 - v11914)
  t421 = (v11930 + v11920)
  t422 = (v11884 + v11944)
  t423 = -(v11944)
  t424 = (v12099 + v12097)
  t425 = (v12522 * v12520)
  t426 = (v12528 >> 0x20)
  t427 = (v12537 >> 0x3c)
  t428 = (v12530 >> (zext<64>(extract<7:0>(v12539)) & 0x3f))
  t429 = (v12546 ^ v12524)
  t430 = (v12555 * v12520)
  t431 = (v12562 ^ v12516)
  t432 = (v12518 << 0x30)
  t433 = (v12573 | v12412)
  t434 = (v12587 * v12566)
  t435 = -(v12589)
  t436 = (v12605 * v12566)
  t437 = (v12611 ^ v12516)
  t438 = (v12613 ^ v12607)
  t439 = (v12627 * v12566)
  t440 = (v12633 - v12629)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2054)
  t456 = extract<55:48>(v2054)
  t457 = extract<47:40>(v2054)
  t458 = extract<39:32>(v2054)
  t459 = extract<31:24>(v2054)
  t460 = extract<23:16>(v2054)
  t461 = extract<15:8>(v2054)
  t462 = extract<63:56>(v2058)
  t463 = extract<55:48>(v2058)
  t464 = extract<47:40>(v2058)
  t465 = extract<39:32>(v2058)
  t466 = extract<31:24>(v2058)
  t467 = extract<23:16>(v2058)
  t468 = extract<15:8>(v2058)
  t469 = extract<63:56>(v2056)
  t470 = extract<55:48>(v2056)
  t471 = extract<47:40>(v2056)
  t472 = extract<39:32>(v2056)
  t473 = extract<31:24>(v2056)
  t474 = extract<23:16>(v2056)
  t475 = extract<15:8>(v2056)
  t476 = extract<63:56>(v2051)
  t477 = extract<55:48>(v2051)
  t478 = extract<47:40>(v2051)
  t479 = extract<39:32>(v2051)
  t480 = extract<31:24>(v2051)
  t481 = extract<23:16>(v2051)
  t482 = extract<15:8>(v2051)
  t483 = extract<63:56>(v2053)
  t484 = extract<55:48>(v2053)
  t485 = extract<47:40>(v2053)
  t486 = extract<39:32>(v2053)
  t487 = extract<31:24>(v2053)
  t488 = extract<23:16>(v2053)
  t489 = extract<15:8>(v2053)
  t490 = extract<63:56>(v2055)
  t491 = extract<55:48>(v2055)
  t492 = extract<47:40>(v2055)
  t493 = extract<39:32>(v2055)
  t494 = extract<31:24>(v2055)
  t495 = extract<23:16>(v2055)
  t496 = extract<15:8>(v2055)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2403)
  t505 = extract<55:48>(v2403)
  t506 = extract<47:40>(v2403)
  t507 = extract<39:32>(v2403)
  t508 = extract<31:24>(v2403)
  t509 = extract<23:16>(v2403)
  t510 = extract<15:8>(v2403)
  t511 = extract<63:56>(v2059)
  t512 = extract<55:48>(v2059)
  t513 = extract<47:40>(v2059)
  t514 = extract<39:32>(v2059)
  t515 = extract<31:24>(v2059)
  t516 = extract<23:16>(v2059)
  t517 = extract<15:8>(v2059)
  t518 = extract<63:56>(v2049)
  t519 = extract<55:48>(v2049)
  t520 = extract<47:40>(v2049)
  t521 = extract<39:32>(v2049)
  t522 = extract<31:24>(v2049)
  t523 = extract<23:16>(v2049)
  t524 = extract<15:8>(v2049)
  t525 = extract<31:0>(v3194)
  t526 = (v3196 & 0x3fff)
  t527 = extract<31:0>((0xffffffffffffffff + v3118))
  t528 = (v3207 & 0x3fff)
  t529 = extract<63:56>(v3118)
  t530 = extract<55:48>(v3118)
  t531 = extract<47:40>(v3118)
  t532 = extract<39:32>(v3118)
  t533 = extract<31:24>(v3118)
  t534 = extract<23:16>(v3118)
  t535 = extract<15:8>(v3118)
  t536 = (extract<31:0>(v3118) >> 0xe)
  t537 = (v3231 & 0x3fff)
  t538 = (extract<15:0>(v3199) - extract<15:0>(v3210))
  t539 = (v3231 + 0x3fff)
  t540 = (v3266 + extract<31:0>(v3264))
  t541 = (0x3fff & v3275)
  t542 = (v3275 << 0xe)
  t543 = (v3292 | v3210)
  t544 = extract<31:0>(v3218)
  t545 = (v3308 >> 0x1c)
  t546 = (extract<15:0>(v3241) - extract<15:0>(v3284))
  t547 = ((((((~(v3258) & ~(v3262)) == 1) ? 0x1 : 0x0) | (((~(v3321) & ~(v3325)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3311)) + 0xf)
  t548 = zext<?>(v3352)
  t549 = (v3353 << 0x1c)
  t550 = (v3300 & 0xfffffff)
  t551 = (v3366 | v3358)
  t552 = extract<63:56>(v3375)
  t553 = extract<55:48>(v3375)
  t554 = extract<47:40>(v3375)
  t555 = extract<39:32>(v3375)
  t556 = extract<31:24>(v3374)
  t557 = extract<23:16>(v3374)
  t558 = extract<15:8>(v3374)
  t559 = extract<31:0>((v3454 + v3437))
  t560 = extract<31:0>((v3437 + v3454))
  t561 = (v3470 + 0x10)
  t562 = extract<31:0>(v3437)
  t563 = (v3482 & 0x3fffff8)
  t564 = (v3467 & 0x3ffffff)
  t565 = (v3473 & 0x3ffffff)
  t566 = extract<63:56>(v3454)
  t567 = extract<55:48>(v3454)
  t568 = extract<47:40>(v3454)
  t569 = extract<39:32>(v3454)
  t570 = extract<31:24>(v3454)
  t571 = extract<23:16>(v3454)
  t572 = extract<15:8>(v3454)
  t573 = (v3485 - v3495)
  t574 = (v3503 - v3495)
  t575 = extract<31:0>((v3546 + v3524))
  t576 = ((extract<31:0>(v3524) + extract<31:0>(v3546)) + zext<?>(v3550))
  t577 = (v3352 >> 0x3)
  t578 = zext<?>(v3575)
  t579 = (v3576 & 0x1)
  t580 = extract<63:56>(v3447)
  t581 = extract<55:48>(v3447)
  t582 = extract<47:40>(v3447)
  t583 = extract<39:32>(v3447)
  t584 = extract<31:24>(v3447)
  t585 = extract<23:16>(v3447)
  t586 = extract<15:8>(v3447)
  t587 = (extract<31:0>(v3424) >> 0x15)
  t588 = (v3447 - v3406)
  t589 = extract<31:0>(v3654)
  t590 = extract<63:56>(v3654)
  t591 = extract<55:48>(v3654)
  t592 = extract<47:40>(v3654)
  t593 = extract<39:32>(v3654)
  t594 = extract<31:24>(v3654)
  t595 = extract<23:16>(v3654)
  t596 = extract<15:8>(v3654)
  t597 = (v3662 << 0x10)
  t598 = (extract<31:0>(v3631) | v3678)
  t599 = (v3559 + v3686)
  t600 = (v3686 & 0x3ffffff)
  t601 = (v3694 & 0x3ffffff)
  t602 = extract<31:0>(v3665)
  t603 = (v3750 >> 0xa)
  t604 = (v3686 + v3556)
  t605 = (v3761 & 0x3ffffff)
  t606 = (v3731 - v3770)
  t607 = (v3556 & 0x3ffffff)
  t608 = (extract<31:0>(v3808) & extract<31:0>(v3546))
  t609 = (v3723 - v3770)
  t610 = (extract<31:0>(v3833) | v3810)
  t611 = (v3835 + extract<31:0>(v3786))
  t612 = extract<63:56>(v5030)
  t613 = extract<55:48>(v5030)
  t614 = extract<47:40>(v5030)
  t615 = extract<39:32>(v5030)
  t616 = extract<31:24>(v5030)
  t617 = extract<23:16>(v5030)
  t618 = extract<15:8>(v5030)
  t619 = extract<63:56>(v5137)
  t620 = extract<55:48>(v5137)
  t621 = extract<47:40>(v5137)
  t622 = extract<39:32>(v5137)
  t623 = extract<31:24>(v5137)
  t624 = extract<23:16>(v5137)
  t625 = extract<15:8>(v5137)
  t626 = extract<63:56>(v5483)
  t627 = extract<55:48>(v5483)
  t628 = extract<47:40>(v5483)
  t629 = extract<39:32>(v5483)
  t630 = extract<31:24>(v5483)
  t631 = extract<23:16>(v5483)
  t632 = extract<15:8>(v5483)
  t633 = extract<63:56>(v5515)
  t634 = extract<55:48>(v5515)
  t635 = extract<47:40>(v5515)
  t636 = extract<39:32>(v5515)
  t637 = extract<31:24>(v5515)
  t638 = extract<23:16>(v5515)
  t639 = extract<15:8>(v5515)
  t640 = extract<63:56>(v5528)
  t641 = extract<55:48>(v5528)
  t642 = extract<47:40>(v5528)
  t643 = extract<39:32>(v5528)
  t644 = extract<31:24>(v5528)
  t645 = extract<23:16>(v5528)
  t646 = extract<15:8>(v5528)
  t647 = extract<63:56>(v5558)
  t648 = extract<55:48>(v5558)
  t649 = extract<47:40>(v5558)
  t650 = extract<39:32>(v5558)
  t651 = extract<31:24>(v5558)
  t652 = extract<23:16>(v5558)
  t653 = extract<15:8>(v5558)
  t654 = extract<63:56>(v5571)
  t655 = extract<55:48>(v5571)
  t656 = extract<47:40>(v5571)
  t657 = extract<39:32>(v5571)
  t658 = extract<31:24>(v5571)
  t659 = extract<23:16>(v5571)
  t660 = extract<15:8>(v5571)
  t661 = extract<63:56>(v5584)
  t662 = extract<55:48>(v5584)
  t663 = extract<47:40>(v5584)
  t664 = extract<39:32>(v5584)
  t665 = extract<31:24>(v5584)
  t666 = extract<23:16>(v5584)
  t667 = extract<15:8>(v5584)
  t668 = extract<31:0>(v6134)
  t669 = (v6141 & 0x324572)
  t670 = (v6152 - v6114)
  t671 = (extract<31:0>(v6174) | v6144)
  t672 = (v6114 - v6112)
  t673 = extract<31:0>(v6130)
  t674 = (v6209 + zext<?>(v6201))
  t675 = (v6212 - v6191)
  t676 = (v6221 + 0x1922b9)
  t677 = extract<63:56>(v6246)
  t678 = extract<55:48>(v6246)
  t679 = extract<47:40>(v6246)
  t680 = extract<39:32>(v6246)
  t681 = extract<31:24>(v6246)
  t682 = extract<23:16>(v6246)
  t683 = extract<15:8>(v6246)
  t684 = (v6339 & 0xcf209)
  t685 = (v6332 - v6312)
  t686 = (v6358 + zext<?>(v6352))
  t687 = (v6332 - v6370)
  t688 = (v6361 - (v6342 + zext<?>(v6379)))
  t689 = (v6385 + 0x67904)
  t690 = extract<63:56>(v6410)
  t691 = extract<55:48>(v6410)
  t692 = extract<47:40>(v6410)
  t693 = extract<39:32>(v6410)
  t694 = extract<31:24>(v6410)
  t695 = extract<23:16>(v6410)
  t696 = extract<15:8>(v6410)
  t697 = (v6499 & 0x32c331)
  t698 = (v6492 - v6472)
  t699 = (v6518 + zext<?>(v6512))
  t700 = (v6492 - v6530)
  t701 = (v6521 - (v6502 + zext<?>(v6539)))
  t702 = (v6545 + 0x396198)
  t703 = (v6652 & 0x2af05e)
  t704 = (v6663 - v6645)
  t705 = (extract<31:0>(v6685) | v6655)
  t706 = (v6645 - v6207)
  t707 = (v6703 + zext<?>(v6697))
  t708 = extract<63:56>(v6570)
  t709 = extract<55:48>(v6570)
  t710 = extract<47:40>(v6570)
  t711 = extract<39:32>(v6570)
  t712 = extract<31:24>(v6570)
  t713 = extract<23:16>(v6570)
  t714 = extract<15:8>(v6570)
  t715 = (v6706 - v6687)
  t716 = (v6728 + 0x35782f)
  t717 = extract<63:56>(v6753)
  t718 = extract<55:48>(v6753)
  t719 = extract<47:40>(v6753)
  t720 = extract<39:32>(v6753)
  t721 = extract<31:24>(v6753)
  t722 = extract<23:16>(v6753)
  t723 = extract<15:8>(v6753)
  t724 = (extract<31:0>(v6853) & extract<31:0>(v6860))
  t725 = extract<63:56>(v6207)
  t726 = extract<55:48>(v6207)
  t727 = extract<47:40>(v6207)
  t728 = extract<39:32>(v6207)
  t729 = extract<31:24>(v6207)
  t730 = extract<23:16>(v6207)
  t731 = extract<15:8>(v6207)
  t732 = (v6837 - v6207)
  t733 = ((extract<31:0>(v6846) + extract<31:0>(v6130)) + zext<?>(v6883))
  t734 = (v6837 - v6898)
  t735 = (v6889 - (v6862 + zext<?>(v6907)))
  t736 = extract<63:56>(v6929)
  t737 = extract<55:48>(v6929)
  t738 = extract<47:40>(v6929)
  t739 = extract<39:32>(v6929)
  t740 = extract<31:24>(v6929)
  t741 = extract<23:16>(v6929)
  t742 = extract<15:8>(v6929)
  t743 = extract<31:0>(v6860)
  t744 = (v7030 & 0xc1218)
  t745 = (v7041 - v7023)
  t746 = (extract<31:0>(v7063) | v7033)
  t747 = (v7023 - v6207)
  t748 = (v7081 + zext<?>(v7075))
  t749 = (v7084 - v7065)
  t750 = (v7093 + 0x6090c)
  t751 = extract<63:56>(v7118)
  t752 = extract<55:48>(v7118)
  t753 = extract<47:40>(v7118)
  t754 = extract<39:32>(v7118)
  t755 = extract<31:24>(v7118)
  t756 = extract<23:16>(v7118)
  t757 = extract<15:8>(v7118)
  t758 = (v7207 & 0x3efc52)
  t759 = (v7218 - v7200)
  t760 = (extract<31:0>(v7240) | v7210)
  t761 = (v7200 - v7165)
  t762 = (v7258 + zext<?>(v7252))
  t763 = (v7261 - v7242)
  t764 = (v7270 + 0x1f7e29)
  t765 = extract<63:56>(v7295)
  t766 = extract<55:48>(v7295)
  t767 = extract<47:40>(v7295)
  t768 = extract<39:32>(v7295)
  t769 = extract<31:24>(v7295)
  t770 = extract<23:16>(v7295)
  t771 = extract<15:8>(v7295)
  t772 = (v7382 & 0x267fa9)
  t773 = (v7375 - v7357)
  t774 = (v7401 + zext<?>(v7395))
  t775 = (v7375 - v7413)
  t776 = (v7404 - (v7385 + zext<?>(v7422)))
  t777 = (v7428 + 0x133fd4)
  t778 = extract<63:56>(v7453)
  t779 = extract<55:48>(v7453)
  t780 = extract<47:40>(v7453)
  t781 = extract<39:32>(v7453)
  t782 = extract<31:24>(v7453)
  t783 = extract<23:16>(v7453)
  t784 = extract<15:8>(v7453)
  t785 = (v7542 & 0x5c313)
  t786 = (v7535 - v7517)
  t787 = (v7563 + zext<?>(v7557))
  t788 = (v7535 - v7575)
  t789 = (v7566 - (v7547 + zext<?>(v7586)))
  t790 = (v7592 + 0x22e189)
  t791 = extract<63:56>(v7545)
  t792 = extract<55:48>(v7545)
  t793 = extract<47:40>(v7545)
  t794 = extract<39:32>(v7545)
  t795 = extract<31:24>(v7545)
  t796 = extract<23:16>(v7545)
  t797 = extract<15:8>(v7545)
  t798 = extract<31:0>(v7712)
  t799 = (v7725 & 0x35af88)
  t800 = (v7736 - v7705)
  t801 = extract<63:56>(v7617)
  t802 = extract<55:48>(v7617)
  t803 = extract<47:40>(v7617)
  t804 = extract<39:32>(v7617)
  t805 = extract<31:24>(v7617)
  t806 = extract<23:16>(v7617)
  t807 = extract<15:8>(v7617)
  t808 = (extract<31:0>(v7758) | v7728)
  t809 = (v7705 - v6207)
  t810 = (v7787 + zext<?>(v7781))
  t811 = (v7792 - v7771)
  t812 = (v7801 + 0x3ad7c4)
  t813 = (v7917 & 0x2818a2)
  t814 = (v7928 - v7910)
  t815 = (extract<31:0>(v7950) | v7920)
  t816 = (v7910 - v7864)
  t817 = (extract<31:0>(v6130) + zext<?>(v7962))
  t818 = (v7968 - v7952)
  t819 = (v7977 + 0x340c51)
  t820 = extract<31:0>(v8080)
  t821 = (v8082 & 0x364345)
  t822 = (v8073 - v8055)
  t823 = extract<31:0>(v7790)
  t824 = extract<63:56>(v7790)
  t825 = extract<55:48>(v7790)
  t826 = extract<47:40>(v7790)
  t827 = extract<39:32>(v7790)
  t828 = extract<31:24>(v7790)
  t829 = extract<23:16>(v7790)
  t830 = extract<15:8>(v7790)
  t831 = (v8101 + zext<?>(v8095))
  t832 = (v8073 - v8124)
  t833 = (v8115 - (v8085 + zext<?>(v8133)))
  t834 = extract<63:56>(v7826)
  t835 = extract<55:48>(v7826)
  t836 = extract<47:40>(v7826)
  t837 = extract<39:32>(v7826)
  t838 = extract<31:24>(v7826)
  t839 = extract<23:16>(v7826)
  t840 = extract<15:8>(v7826)
  t841 = (v8139 + 0x1b21a2)
  t842 = (v8270 & 0x103527)
  t843 = (v8263 - v8232)
  t844 = (v8289 + zext<?>(v8283))
  t845 = (v8263 - v8301)
  t846 = (v8292 - (v8273 + zext<?>(v8312)))
  t847 = (v8318 + 0x281a93)
  t848 = extract<31:0>(v6056)
  t849 = (v8381 & 0x493d8abb)
  t850 = (v8384 + v8384)
  t851 = (v8427 - v8456)
  t852 = extract<63:56>(v8002)
  t853 = extract<55:48>(v8002)
  t854 = extract<47:40>(v8002)
  t855 = extract<39:32>(v8002)
  t856 = extract<31:24>(v8002)
  t857 = extract<23:16>(v8002)
  t858 = extract<15:8>(v8002)
  t859 = (v8456 - v8448)
  t860 = (extract<31:0>(v8479) - zext<?>(v8498))
  t861 = extract<63:56>(v8179)
  t862 = extract<55:48>(v8179)
  t863 = extract<47:40>(v8179)
  t864 = extract<39:32>(v8179)
  t865 = extract<31:24>(v8179)
  t866 = extract<23:16>(v8179)
  t867 = extract<15:8>(v8179)
  t868 = extract<63:56>(v8540)
  t869 = extract<55:48>(v8540)
  t870 = extract<47:40>(v8540)
  t871 = extract<39:32>(v8540)
  t872 = extract<31:24>(v8540)
  t873 = extract<23:16>(v8540)
  t874 = extract<15:8>(v8540)
  t875 = extract<63:56>(v6056)
  t876 = extract<55:48>(v6056)
  t877 = extract<47:40>(v6056)
  t878 = extract<39:32>(v6056)
  t879 = extract<31:24>(v6056)
  t880 = extract<23:16>(v6056)
  t881 = extract<15:8>(v6056)
  t882 = (v8861 & 0x268ff8)
  t883 = (v8872 - v8854)
  t884 = (extract<31:0>(v8894) | v8864)
  t885 = (v8854 - v8780)
  t886 = (extract<31:0>(v8912) + zext<?>(v8906))
  t887 = (v8914 - v8896)
  t888 = (v8923 + 0x3347fc)
  t889 = extract<63:56>(v9519)
  t890 = extract<55:48>(v9519)
  t891 = extract<47:40>(v9519)
  t892 = extract<39:32>(v9519)
  t893 = extract<31:24>(v9519)
  t894 = extract<23:16>(v9519)
  t895 = extract<15:8>(v9519)
  t896 = extract<63:56>(v8343)
  t897 = extract<55:48>(v8343)
  t898 = extract<47:40>(v8343)
  t899 = extract<39:32>(v8343)
  t900 = extract<31:24>(v8343)
  t901 = extract<23:16>(v8343)
  t902 = extract<15:8>(v8343)
  t903 = extract<63:56>(v9950)
  t904 = extract<55:48>(v9950)
  t905 = extract<47:40>(v9950)
  t906 = extract<39:32>(v9950)
  t907 = extract<31:24>(v9950)
  t908 = extract<23:16>(v9950)
  t909 = extract<15:8>(v9950)
  t910 = extract<31:0>(v10108)
  t911 = (v10110 & 0x1bc08c)
  t912 = (v10121 - v10101)
  t913 = (extract<31:0>(v10143) | v10113)
  t914 = (v10101 - v6207)
  t915 = (extract<31:0>(v10161) + zext<?>(v10155))
  t916 = (v10163 - v10145)
  t917 = (v10189 + 0x2de046)
  t918 = extract<63:56>(v10505)
  t919 = extract<55:48>(v10505)
  t920 = extract<47:40>(v10505)
  t921 = extract<39:32>(v10505)
  t922 = extract<31:24>(v10505)
  t923 = extract<23:16>(v10505)
  t924 = extract<15:8>(v10505)
  t925 = extract<63:56>(v10651)
  t926 = extract<55:48>(v10651)
  t927 = extract<47:40>(v10651)
  t928 = extract<39:32>(v10651)
  t929 = extract<31:24>(v10651)
  t930 = extract<23:16>(v10651)
  t931 = extract<15:8>(v10651)
  t932 = extract<63:56>(v10287)
  t933 = extract<55:48>(v10287)
  t934 = extract<47:40>(v10287)
  t935 = extract<39:32>(v10287)
  t936 = extract<31:24>(v10287)
  t937 = extract<23:16>(v10287)
  t938 = extract<15:8>(v10287)
  t939 = extract<63:56>(v10423)
  t940 = extract<55:48>(v10423)
  t941 = extract<47:40>(v10423)
  t942 = extract<39:32>(v10423)
  t943 = extract<31:24>(v10423)
  t944 = extract<23:16>(v10423)
  t945 = extract<15:8>(v10423)
  t946 = extract<63:56>(v10949)
  t947 = extract<55:48>(v10949)
  t948 = extract<47:40>(v10949)
  t949 = extract<39:32>(v10949)
  t950 = extract<31:24>(v10949)
  t951 = extract<23:16>(v10949)
  t952 = extract<15:8>(v10949)
  t953 = extract<63:56>(v10962)
  t954 = extract<55:48>(v10962)
  t955 = extract<47:40>(v10962)
  t956 = extract<39:32>(v10962)
  t957 = extract<31:24>(v10962)
  t958 = extract<23:16>(v10962)
  t959 = extract<15:8>(v10962)
  t960 = extract<63:56>(v11086)
  t961 = extract<55:48>(v11086)
  t962 = extract<47:40>(v11086)
  t963 = extract<39:32>(v11086)
  t964 = extract<31:24>(v11086)
  t965 = extract<23:16>(v11086)
  t966 = extract<15:8>(v11086)
  t967 = (extract<31:0>(v11476) & 0x2d15d9)
  t968 = (v11469 - v6207)
  t969 = (extract<31:0>(v11494) + zext<?>(v11488))
  t970 = (v11469 - v11505)
  t971 = (v11496 - (v11478 + zext<?>(v11514)))
  t972 = (v11520 + 0x368aec)
  t973 = extract<63:56>(v11671)
  t974 = extract<55:48>(v11671)
  t975 = extract<47:40>(v11671)
  t976 = extract<39:32>(v11671)
  t977 = extract<31:24>(v11671)
  t978 = extract<23:16>(v11671)
  t979 = extract<15:8>(v11671)
  t980 = extract<63:56>(v11784)
  t981 = extract<55:48>(v11784)
  t982 = extract<47:40>(v11784)
  t983 = extract<39:32>(v11784)
  t984 = extract<31:24>(v11784)
  t985 = extract<23:16>(v11784)
  t986 = extract<15:8>(v11784)
  t987 = extract<63:56>(v11856)
  t988 = extract<55:48>(v11856)
  t989 = extract<47:40>(v11856)
  t990 = extract<39:32>(v11856)
  t991 = extract<63:56>(v11972)
  t992 = extract<55:48>(v11972)
  t993 = extract<47:40>(v11972)
  t994 = extract<39:32>(v11972)
  t995 = extract<31:24>(v11972)
  t996 = extract<23:16>(v11972)
  t997 = extract<15:8>(v11972)
  t998 = extract<63:56>(v12394)
  t999 = extract<55:48>(v12394)
  t1000 = extract<47:40>(v12394)
  t1001 = extract<39:32>(v12394)
  t1002 = extract<31:24>(v12394)
  t1003 = extract<23:16>(v12394)
  t1004 = extract<15:8>(v12394)
  t1005 = extract<63:56>(v12402)
  t1006 = extract<55:48>(v12402)
  t1007 = extract<47:40>(v12402)
  t1008 = extract<39:32>(v12402)
  t1009 = extract<31:24>(v12402)
  t1010 = extract<23:16>(v12402)
  t1011 = extract<15:8>(v12402)
  t1012 = extract<63:56>(v12434)
  t1013 = extract<55:48>(v12434)
  t1014 = extract<47:40>(v12434)
  t1015 = extract<39:32>(v12434)
  t1016 = extract<7:0>(v12580)
  t1017 = (0x2 * extract<7:0>(v12580))
  t1018 = (0x3 * extract<7:0>(v12580))
  t1019 = (0x4 * extract<7:0>(v12580))
  t1020 = (0x5 * extract<7:0>(v12580))
  t1021 = (0x6 * extract<7:0>(v12580))
  t1022 = (0x7 * extract<7:0>(v12580))
  t1023 = (0x8 * extract<7:0>(v12580))
  t1024 = (0x9 * extract<7:0>(v12580))
  t1025 = (0xa * extract<7:0>(v12580))
  t1026 = (0xb * extract<7:0>(v12580))
  t1027 = (0xc * extract<7:0>(v12580))
  t1028 = (0xd * extract<7:0>(v12580))
  t1029 = (0xe * extract<7:0>(v12580))
  t1030 = (0xf * extract<7:0>(v12580))
  t1031 = (0x10 * extract<7:0>(v12580))
  t1032 = (0x11 * extract<7:0>(v12580))
  t1033 = (0x12 * extract<7:0>(v12580))
  t1034 = (0x13 * extract<7:0>(v12580))
  t1035 = (0x14 * extract<7:0>(v12580))
  t1036 = (0x15 * extract<7:0>(v12580))
  t1037 = (0x16 * extract<7:0>(v12580))
  t1038 = (0x17 * extract<7:0>(v12580))
  t1039 = (0x18 * extract<7:0>(v12580))
  t1040 = (0x19 * extract<7:0>(v12580))
  t1041 = (0x1a * extract<7:0>(v12580))
  t1042 = (0x1b * extract<7:0>(v12580))
  t1043 = (0x1c * extract<7:0>(v12580))
  t1044 = (0x1d * extract<7:0>(v12580))
  t1045 = (0x1e * extract<7:0>(v12580))
  t1046 = (0x1f * extract<7:0>(v12580))
  t1047 = (0x20 * extract<7:0>(v12580))
  t1048 = (0x21 * extract<7:0>(v12580))
  t1049 = (0x22 * extract<7:0>(v12580))
  t1050 = (0x23 * extract<7:0>(v12580))
  t1051 = (0x24 * extract<7:0>(v12580))
  t1052 = (0x25 * extract<7:0>(v12580))
  t1053 = (0x26 * extract<7:0>(v12580))
  t1054 = (0x27 * extract<7:0>(v12580))
  t1055 = (0x28 * extract<7:0>(v12580))
  t1056 = (0x29 * extract<7:0>(v12580))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14149add4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cc2117: mov rbp, rsp
    rbp = v2770;

    // 0x141cc2121: mov r15, r12
    r15 = v2673;

    // 0x141cc2124: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141cc213d: mov rsi, rcx
    rsi = v2807;

    // 0x141cc2140: mov r8, rcx
    r8 = v2807;

    // 0x141cc2143: xor rsi, rdx
    rsi = v2809;

    // 0x141cc214a: mov rcx, rsi
    rcx = v2822;

    // 0x141cc2151: mov rax, rsi
    rax = v2822;

    // 0x141cc2168: mov rdi, r8
    rdi = v2813;

    // 0x141cc216b: mov r9, r8
    r9 = v2813;

    // 0x141cc216e: xor rdi, rsi
    rdi = v2858;

    // 0x141cc2175: mov rcx, rdi
    rcx = v2871;

    // 0x141cc217c: mov r8, rdi
    r8 = v2871;

    // 0x141cc2194: mov r10, r8
    r10 = v2911;

    // 0x141cc21c1: mov rsi, r9
    rsi = v2862;

    // 0x141cc21c4: xor rsi, rax
    rsi = v2953;

    // 0x141cc21cb: mov rcx, rsi
    rcx = v2975;

    // 0x141cc21d2: mov rdi, rsi
    rdi = v2975;

    // 0x141cc2208: or rcx, rdx
    rcx = v2933;

    // 0x141cc2218: mov rsi, r9
    rsi = v2862;

    // 0x141cc221b: xor rsi, rdx
    rsi = v3078;

    // 0x141cc2222: mov rcx, rsi
    rcx = v3089;

    // 0x141cc2229: mov rdi, rsi
    rdi = v3089;

    // 0x141cc2233: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141cc2268: mov r13, rcx
    r13 = v3172;

    // 0x141cc2274: mov rsi, r8
    rsi = v3118;

    // 0x141cc2277: mov ecx, esi
    rcx = t1;

    // 0x141cc2279: and ecx, eax
    rcx = t2;

    // 0x141cc227b: lea edx, [r8 - 1]
    rdx = t3;

    // 0x141cc227f: and edx, eax
    rdx = t4;

    // 0x141cc2281: mov r9, r8
    r9 = v3118;

    // 0x141cc228b: shr r8d, 0xe
    r8 = t5;

    // 0x141cc228f: mov esi, r8d
    rsi = t5;

    // 0x141cc2292: and esi, eax
    rsi = t6;

    // 0x141cc2299: seta dil
    rdi = t7;

    // 0x141cc229d: add r8d, eax
    r8 = t8;

    // 0x141cc22a0: add r8d, edi
    r8 = t9;

    // 0x141cc22a3: and eax, r8d
    rax = t10;

    // 0x141cc22a6: shl r8d, 0xe
    r8 = t11;

    // 0x141cc22aa: or r8d, edx
    r8 = t12;

    // 0x141cc22ad: mov ecx, r9d
    rcx = t13;

    // 0x141cc22b0: shr ecx, 0x1c
    rcx = t14;

    // 0x141cc22b6: seta al
    rax = t15;

    // 0x141cc22b9: or dil, al
    rdi = t16;

    // 0x141cc22bc: add dil, cl
    rdi = t17;

    // 0x141cc22bf: add dil, 0xf
    rdi = t18;

    // 0x141cc22c3: movzx ebx, dil
    rbx = t19;

    // 0x141cc22c7: mov eax, ebx
    rax = t19;

    // 0x141cc22c9: shl eax, 0x1c
    rax = t20;

    // 0x141cc22cc: and r8d, 0xfffffff
    r8 = t21;

    // 0x141cc22d3: or r8d, eax
    r8 = t22;

    // 0x141cc22dd: movsxd rax, r8d
    rax = t23;

    // 0x141cc22e6: mov rcx, rax
    rcx = v3393;

    // 0x141cc22e9: and rcx, r8
    rcx = t24;

    // 0x141cc22ec: imul rdx, rcx, 0x128
    rdx = t25;

    // 0x141cc22f3: shr rax, 0x15
    rax = t26;

    // 0x141cc22f7: and rax, r8
    rax = t27;

    // 0x141cc22fa: imul rsi, rax, 0x128
    rsi = t28;

    // 0x141cc2301: mov rcx, rsi
    rcx = v3424;

    // 0x141cc2304: shl rcx, 0x15
    rcx = t29;

    // 0x141cc2308: add rcx, rdx
    rcx = t30;

    // 0x141cc2315: and r14, rcx
    r14 = t31;

    // 0x141cc2318: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141cc2327: lea edi, [r11 + rcx]
    rdi = t32;

    // 0x141cc232b: lea r12d, [rcx + r11]
    r12 = t33;

    // 0x141cc232f: add r12d, 0x10
    r12 = t34;

    // 0x141cc2333: mov r10d, ecx
    r10 = t35;

    // 0x141cc2336: and r10d, 0x3fffff8
    r10 = t36;

    // 0x141cc2342: and edi, ecx
    rdi = t37;

    // 0x141cc2344: and r12d, ecx
    r12 = t38;

    // 0x141cc2347: mov r9, r11
    r9 = v3454;

    // 0x141cc2351: shr r9, 0x1a
    r9 = t39;

    // 0x141cc235a: seta cl
    rcx = t40;

    // 0x141cc2360: lea edi, [rcx + r9]
    rdi = t41;

    // 0x141cc2364: adc r9d, ecx
    r9 = t42;

    // 0x141cc2367: shr bl, 3
    rbx = t43;

    // 0x141cc236a: movzx r10d, bl
    r10 = t44;

    // 0x141cc236e: and r10d, 1
    r10 = t45;

    // 0x141cc2372: neg r10
    r10 = t46;

    // 0x141cc2375: and r8, r10
    r8 = t47;

    // 0x141cc2378: imul r8, r8, 0x128
    r8 = t48;

    // 0x141cc237f: imul rbx, r10, 0x25000000
    rbx = t49;

    // 0x141cc2386: add rbx, r8
    rbx = t50;

    // 0x141cc2390: mov r8, r14
    r8 = v3447;

    // 0x141cc2393: shr r8, 0x1a
    r8 = t51;

    // 0x141cc2397: shr esi, 0x15
    rsi = t52;

    // 0x141cc239d: adc rbx, rsi
    rbx = t53;

    // 0x141cc23a0: mov edx, ebx
    rdx = t54;

    // 0x141cc23a2: mov r14, rbx
    r14 = v3654;

    // 0x141cc23ac: shl edx, 0x10
    rdx = t55;

    // 0x141cc23af: or r8d, edx
    r8 = t56;

    // 0x141cc23b2: add r9d, r8d
    r9 = t57;

    // 0x141cc23b5: mov edx, r9d
    rdx = t57;

    // 0x141cc23b8: shl r9, 0x1a
    r9 = t58;

    // 0x141cc23bc: or r12, r9
    r12 = t59;

    // 0x141cc23bf: mov esi, r8d
    rsi = t56;

    // 0x141cc23c7: and esi, ebx
    rsi = t60;

    // 0x141cc23c9: and edx, ebx
    rdx = t61;

    // 0x141cc23d1: mov r9, r11
    r9 = v3454;

    // 0x141cc23d4: shr r9, 0x34
    r9 = t62;

    // 0x141cc23d8: mov ebx, r14d
    rbx = t63;

    // 0x141cc23db: shr ebx, 0xa
    rbx = t64;

    // 0x141cc23de: add r8d, edi
    r8 = t65;

    // 0x141cc23e1: and r8d, r10d
    r8 = t66;

    // 0x141cc23e7: adc bx, r9w
    rbx = t67;

    // 0x141cc23f3: sete dl
    rdx = t68;

    // 0x141cc23f6: and edx, ecx
    rdx = t69;

    // 0x141cc23fd: seta cl
    rcx = t70;

    // 0x141cc2400: or ecx, edx
    rcx = t71;

    // 0x141cc2402: add ecx, ebx
    rcx = t72;

    // 0x141cc2404: shl rcx, 0x34
    rcx = t73;

    // 0x141cc2412: and r12, rdx
    r12 = t74;

    // 0x141cc241c: sub r12, r11
    r12 = t75;

    // 0x141cc241f: add r12, rcx
    r12 = t76;

    // 0x141cc2422: imul r12, r13
    r12 = v3878;

    // 0x141cc2426: mov rbx, qword ptr [r15 + 0x198]
    rbx = v2731;

    // 0x141cc2441: mov r15, qword ptr [rbp - 0x40]
    r15 = v2794;

    // 0x141cc2453: mov rdi, rcx
    rdi = v3913;

    // 0x141cc2456: mov r9, rcx
    r9 = v3913;

    // 0x141cc2459: xor rdi, rsi
    rdi = v3915;

    // 0x141cc2460: mov rcx, rdi
    rcx = v3928;

    // 0x141cc2467: mov rdx, rdi
    rdx = v3928;

    // 0x141cc247e: mov r8, r9
    r8 = v3919;

    // 0x141cc2481: xor r8, rdi
    r8 = v3964;

    // 0x141cc2488: mov rcx, r8
    rcx = v3975;

    // 0x141cc248f: mov rax, r8
    rax = v3975;

    // 0x141cc24b1: mov rdi, r9
    rdi = v3919;

    // 0x141cc24b4: mov r10, r9
    r10 = v3919;

    // 0x141cc24be: xor rdi, rsi
    rdi = v4026;

    // 0x141cc24c5: mov rcx, rdi
    rcx = v4050;

    // 0x141cc24cc: mov r8, rdi
    r8 = v4050;

    // 0x141cc2508: mov rdx, rsi
    rdx = v4128;

    // 0x141cc250b: sub rdx, r12
    rdx = t77;

    // 0x141cc2518: or r9, rcx
    r9 = v4081;

    // 0x141cc2528: mov r9, r10
    r9 = v4030;

    // 0x141cc252b: xor r9, r8
    r9 = v4177;

    // 0x141cc2532: mov rcx, r9
    rcx = v4188;

    // 0x141cc2539: mov r10, r9
    r10 = v4188;

    // 0x141cc258c: mov r8, r15
    r8 = v3911;

    // 0x141cc258f: xor r8, r9
    r8 = v4308;

    // 0x141cc2596: mov rcx, r8
    rcx = v4319;

    // 0x141cc259d: mov rax, r8
    rax = v4319;

    // 0x141cc25b4: mov r11, r15
    r11 = v3911;

    // 0x141cc25b7: xor r11, r10
    r11 = v4355;

    // 0x141cc25be: mov rcx, r11
    rcx = v4366;

    // 0x141cc25c5: mov r8, r11
    r8 = v4366;

    // 0x141cc25e4: mov r11, r15
    r11 = v3911;

    // 0x141cc25e7: mov r14, r15
    r14 = v3911;

    // 0x141cc25ea: xor r11, r10
    r11 = v4410;

    // 0x141cc25f1: mov rcx, r11
    rcx = v4423;

    // 0x141cc25f8: mov r9, r11
    r9 = v4423;

    // 0x141cc260f: xor r14, r11
    r14 = v4459;

    // 0x141cc2616: mov rcx, r14
    rcx = v4468;

    // 0x141cc261d: mov r15, r14
    r15 = v4468;

    // 0x141cc2664: mov rax, r10
    rax = v4581;

    // 0x141cc26a7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x141cc26bc: mov r11, r15
    r11 = v4661;

    // 0x141cc26c6: mov rcx, r11
    rcx = v4674;

    // 0x141cc26cd: mov r8, r11
    r8 = v4674;

    // 0x141cc26ef: mov r10, r15
    r10 = v4661;

    // 0x141cc26f9: mov rcx, r10
    rcx = v4743;

    // 0x141cc2700: mov rax, r10
    rax = v4743;

    // 0x141cc271e: mov r10, r15
    r10 = v4661;

    // 0x141cc272c: mov rcx, r10
    rcx = v4812;

    // 0x141cc2733: mov r11, r10
    r11 = v4812;

    // 0x141cc2775: mov r10, r15
    r10 = v4661;

    // 0x141cc277f: mov rcx, r10
    rcx = v4906;

    // 0x141cc2786: mov r11, r10
    r11 = v4906;

    // 0x141cc27a9: mov rbx, r13
    rbx = v3909;

    // 0x141cc27b5: mov r9, qword ptr [rbp - 0x10]
    r9 = v4249;

    // 0x141cc27bc: mov r15, r9
    r15 = v4986;

    // 0x141cc27cd: mov r14, r9
    r14 = v5020;

    // 0x141cc27d0: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x141cc27de: mov r10, rcx
    r10 = v5024;

    // 0x141cc27e1: mov r11, rcx
    r11 = v5024;

    // 0x141cc27e4: xor r10, r9
    r10 = t78;

    // 0x141cc27e7: imul r10, r9
    r10 = t79;

    // 0x141cc27eb: mov rcx, r10
    rcx = v5039;

    // 0x141cc27ee: shr rcx, 0x3c
    rcx = t80;

    // 0x141cc27f2: mov r8, r10
    r8 = v5039;

    // 0x141cc27f5: shr r8, 0x20
    r8 = t81;

    // 0x141cc27f9: shr r8, cl
    r8 = t82;

    // 0x141cc27fc: xor r8, r10
    r8 = t83;

    // 0x141cc27ff: imul r8, r9
    r8 = t84;

    // 0x141cc280d: mov r10, r11
    r10 = v5030;

    // 0x141cc2810: xor r10, r9
    r10 = t85;

    // 0x141cc2813: imul r10, r9
    r10 = t86;

    // 0x141cc2817: mov rcx, r10
    rcx = v5090;

    // 0x141cc281a: shr rcx, 0x3c
    rcx = t87;

    // 0x141cc281e: mov rax, r10
    rax = v5090;

    // 0x141cc2821: shr rax, 0x20
    rax = t88;

    // 0x141cc2825: shr rax, cl
    rax = t89;

    // 0x141cc2828: xor rax, r10
    rax = t90;

    // 0x141cc282b: imul rax, r9
    rax = t91;

    // 0x141cc282f: xor r8, rax
    r8 = t92;

    // 0x141cc2832: mov r13, rax
    r13 = v5126;

    // 0x141cc283f: mov r10, r11
    r10 = v5030;

    // 0x141cc2842: mov rax, r11
    rax = v5030;

    // 0x141cc2849: xor r10, r9
    r10 = t93;

    // 0x141cc284c: imul r10, r9
    r10 = t94;

    // 0x141cc2850: mov rcx, r10
    rcx = v5163;

    // 0x141cc2853: shr rcx, 0x3c
    rcx = t95;

    // 0x141cc2857: mov r11, r10
    r11 = v5163;

    // 0x141cc285a: shr r11, 0x20
    r11 = t96;

    // 0x141cc285e: shr r11, cl
    r11 = t97;

    // 0x141cc286b: xor rcx, r8
    rcx = t98;

    // 0x141cc286e: xor r11, r10
    r11 = t99;

    // 0x141cc2871: imul r11, r9
    r11 = t100;

    // 0x141cc2875: xor r11, r13
    r11 = t101;

    // 0x141cc2889: xor r8, r11
    r8 = t102;

    // 0x141cc288c: or r8, rcx
    r8 = t103;

    // 0x141cc2899: xor rax, r9
    rax = t104;

    // 0x141cc289c: imul rax, r9
    rax = t105;

    // 0x141cc28a0: mov rcx, rax
    rcx = v5255;

    // 0x141cc28a3: shr rcx, 0x3c
    rcx = t106;

    // 0x141cc28a7: mov r11, rax
    r11 = v5255;

    // 0x141cc28aa: shr r11, 0x20
    r11 = t107;

    // 0x141cc28ae: shr r11, cl
    r11 = t108;

    // 0x141cc28b1: xor r11, rax
    r11 = t109;

    // 0x141cc28b4: imul r11, r9
    r11 = t110;

    // 0x141cc28b8: xor r11, r13
    r11 = t111;

    // 0x141cc28c5: xor rcx, r11
    rcx = t112;

    // 0x141cc28d2: mov rax, qword ptr [rbp - 0x38]
    rax = v4295;

    // 0x141cc28d9: mov r10, qword ptr [rbp - 0x18]
    r10 = v3890;

    // 0x141cc28e0: or rcx, r8
    rcx = t113;

    // 0x141cc28e8: sete cl
    rcx = t114;

    // 0x141cc28f4: or r15, r14
    r15 = v5311;

    // 0x141cc2909: or rax, rdi
    rax = v4966;

    // 0x141cc290c: or rax, r15
    rax = v5371;

    // 0x141cc2916: mov r8, rax
    r8 = v5409;

    // 0x141cc2919: or r8, rcx
    r8 = v5353;

    // 0x141cc2923: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4703;

    // 0x141cc2927: mov r13, qword ptr [rbp - 0x30]
    r13 = v3172;

    // 0x141cc292b: or rcx, r13
    rcx = v5449;

    // 0x141cc292e: or rcx, r8
    rcx = v5451;

    // 0x141cc293b: imul r8, rcx
    r8 = v5465;

    // 0x141cc294c: mov r9, rdx
    r9 = v4659;

    // 0x141cc294f: imul rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x141cc2965: lea rax, [r12 + rdi]
    rax = t115;

    // 0x141cc2969: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x141cc2973: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x141cc297e: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x141cc2989: mov r12, qword ptr [rdx + 0x88]
    r12 = v2058;

    // 0x141cc2990: mov r8, qword ptr [rdx + 0xa8]
    r8 = v2315;

    // 0x141cc2997: mov rdx, qword ptr [rdx + 0xc0]
    rdx = v2390;

    // 0x141cc29a5: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x141cc29b3: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x141cc29c1: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x141cc29cf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4146;

    // 0x141cc29e8: mov r15, r10
    r15 = v5333;

    // 0x141cc29ee: mov rcx, rdx
    rcx = v5545;

    // 0x141cc29f1: mov rdx, rdi
    rdx = v5498;

    // 0x141cc2a07: imul rdi, r13
    rdi = v5645;

    // 0x141cc2a0b: mov rax, rsi
    rax = v4128;

    // 0x141cc2a40: imul rcx, r13
    rcx = v5711;

    // 0x141cc2a44: mov rax, rsi
    rax = v4128;

    // 0x141cc2a70: mov rax, r8
    rax = v5543;

    // 0x141cc2a79: mov r14, rax
    r14 = v5780;

    // 0x141cc2a9a: mov r10, rdx
    r10 = v5625;

    // 0x141cc2aa4: mov r11, r8
    r11 = v5543;

    // 0x141cc2aae: mov r8, r10
    r8 = v5830;

    // 0x141cc2ac1: imul r9, qword ptr [rbp - 0x10]
    r9 = v5874;

    // 0x141cc2acc: imul rax, r13
    rax = v5811;

    // 0x141cc2aea: add rax, r8
    rax = v5932;

    // 0x141cc2aed: sub rsi, r8
    rsi = v5924;

    // 0x141cc2af0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4295;

    // 0x141cc2b52: mov r11, r12
    r11 = v5541;

    // 0x141cc2b55: mov r8, r12
    r8 = v5541;

    // 0x141cc2b58: and r8, rdi
    r8 = t116;

    // 0x141cc2b5b: add r8, r8
    r8 = t117;

    // 0x141cc2b5e: add rdi, r12
    rdi = t118;

    // 0x141cc2b61: mov r9, rdi
    r9 = v6075;

    // 0x141cc2b64: sub rdi, r8
    rdi = t119;

    // 0x141cc2b79: mov r8, r12
    r8 = v5541;

    // 0x141cc2b7c: and r8, r13
    r8 = t120;

    // 0x141cc2b7f: mov r14, r8
    r14 = v6105;

    // 0x141cc2b82: and r9, r13
    r9 = t121;

    // 0x141cc2b85: mov rcx, r12
    rcx = v5541;

    // 0x141cc2b88: shr rcx, 0x2a
    rcx = t122;

    // 0x141cc2b8c: mov r12, rcx
    r12 = v6123;

    // 0x141cc2b8f: mov rbx, r11
    rbx = v6056;

    // 0x141cc2b92: shr rbx, 0x29
    rbx = t123;

    // 0x141cc2b96: mov r8d, ebx
    r8 = t124;

    // 0x141cc2b99: and r8d, 0x324572
    r8 = t125;

    // 0x141cc2ba0: and rdi, r13
    rdi = t126;

    // 0x141cc2ba9: seta r10b
    r10 = t127;

    // 0x141cc2bad: mov r13, qword ptr [rbp - 0x40]
    r13 = v2794;

    // 0x141cc2bb9: or r10d, r8d
    r10 = t128;

    // 0x141cc2bbf: mov r13, r14
    r13 = v6112;

    // 0x141cc2bc2: mov esi, r12d
    rsi = t129;

    // 0x141cc2bc5: adc esi, 0
    rsi = t130;

    // 0x141cc2bc8: sub esi, r10d
    rsi = t131;

    // 0x141cc2bcb: add esi, 0x1922b9
    rsi = t132;

    // 0x141cc2bd1: shl rsi, 0x2a
    rsi = t133;

    // 0x141cc2bd5: or rsi, rdi
    rsi = t134;

    // 0x141cc2bdc: mov r14, rcx
    r14 = v6178;

    // 0x141cc2bec: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5990;

    // 0x141cc2c0a: and rsi, r11
    rsi = t135;

    // 0x141cc2c0d: add rsi, rsi
    rsi = t136;

    // 0x141cc2c1a: lea r8, [r11 + rdi]
    r8 = t137;

    // 0x141cc2c1e: mov r9, r8
    r9 = v6314;

    // 0x141cc2c21: sub r8, rsi
    r8 = t138;

    // 0x141cc2c32: and r9, r10
    r9 = t139;

    // 0x141cc2c35: mov esi, ebx
    rsi = t140;

    // 0x141cc2c37: and esi, 0xcf209
    rsi = t141;

    // 0x141cc2c40: mov edi, r12d
    rdi = t142;

    // 0x141cc2c43: adc edi, 0
    rdi = t143;

    // 0x141cc2c46: and r8, r10
    r8 = t144;

    // 0x141cc2c4c: sbb edi, esi
    rdi = t145;

    // 0x141cc2c4e: add edi, 0x67904
    rdi = t146;

    // 0x141cc2c54: shl rdi, 0x2a
    rdi = t147;

    // 0x141cc2c58: or rdi, r8
    rdi = t148;

    // 0x141cc2c86: and rsi, r11
    rsi = t149;

    // 0x141cc2c89: add rsi, rsi
    rsi = t150;

    // 0x141cc2c96: lea r8, [r11 + rdi]
    r8 = t151;

    // 0x141cc2c9a: mov r9, r8
    r9 = v6474;

    // 0x141cc2c9d: sub r8, rsi
    r8 = t152;

    // 0x141cc2ca4: mov r14, r10
    r14 = v6330;

    // 0x141cc2ca7: and r9, r10
    r9 = t153;

    // 0x141cc2caa: mov r10d, ebx
    r10 = t154;

    // 0x141cc2cad: and r10d, 0x32c331
    r10 = t155;

    // 0x141cc2cb7: mov esi, r12d
    rsi = t156;

    // 0x141cc2cba: adc esi, 0
    rsi = t157;

    // 0x141cc2cbd: and r8, r14
    r8 = t158;

    // 0x141cc2cc3: sbb esi, r10d
    rsi = t159;

    // 0x141cc2cc6: add esi, 0x396198
    rsi = t160;

    // 0x141cc2ccc: shl rsi, 0x2a
    rsi = t161;

    // 0x141cc2cd0: or rsi, r8
    rsi = t162;

    // 0x141cc2cfa: mov r9, r11
    r9 = v6056;

    // 0x141cc2cfd: and r9, r8
    r9 = t163;

    // 0x141cc2d00: add r9, r9
    r9 = t164;

    // 0x141cc2d03: add r8, r11
    r8 = t165;

    // 0x141cc2d06: mov r10, r8
    r10 = v6623;

    // 0x141cc2d09: sub r8, r9
    r8 = t166;

    // 0x141cc2d10: and r10, r14
    r10 = t167;

    // 0x141cc2d13: mov r9d, ebx
    r9 = t168;

    // 0x141cc2d16: and r9d, 0x2af05e
    r9 = t169;

    // 0x141cc2d1d: and r8, r14
    r8 = t170;

    // 0x141cc2d26: seta r14b
    r14 = t171;

    // 0x141cc2d2a: or r14d, r9d
    r14 = t172;

    // 0x141cc2d30: mov r9d, r12d
    r9 = t173;

    // 0x141cc2d33: adc r9d, 0
    r9 = t174;

    // 0x141cc2d3f: sub r9d, r14d
    r9 = t175;

    // 0x141cc2d42: add r9d, 0x35782f
    r9 = t176;

    // 0x141cc2d49: shl r9, 0x2a
    r9 = t177;

    // 0x141cc2d4d: or r9, r8
    r9 = t178;

    // 0x141cc2d61: mov r14, rcx
    r14 = v6275;

    // 0x141cc2d74: mov r9, qword ptr [rbp - 0x108]
    r9 = v3118;

    // 0x141cc2d7b: mov rsi, r9
    rsi = v6800;

    // 0x141cc2d7e: and rsi, r11
    rsi = t179;

    // 0x141cc2d81: add rsi, rsi
    rsi = t180;

    // 0x141cc2d84: lea rdi, [r9 + r11]
    rdi = t181;

    // 0x141cc2d88: mov r8, rdi
    r8 = v6819;

    // 0x141cc2d8b: sub rdi, rsi
    rdi = t182;

    // 0x141cc2d9c: and r8, r10
    r8 = t183;

    // 0x141cc2d9f: mov rsi, r9
    rsi = v6800;

    // 0x141cc2da2: shr rsi, 0x2a
    rsi = t184;

    // 0x141cc2da6: shr r9, 0x29
    r9 = t185;

    // 0x141cc2daa: mov rcx, rbx
    rcx = v6134;

    // 0x141cc2dad: and r9d, ecx
    r9 = t186;

    // 0x141cc2db7: adc esi, r12d
    rsi = t187;

    // 0x141cc2dba: and rdi, r10
    rdi = t188;

    // 0x141cc2dc0: sbb esi, r9d
    rsi = t189;

    // 0x141cc2dc3: shl rsi, 0x2a
    rsi = t190;

    // 0x141cc2dc7: or rsi, rdi
    rsi = t191;

    // 0x141cc2ddf: mov rbx, r15
    rbx = v5614;

    // 0x141cc2dfc: mov rdi, r11
    rdi = v6056;

    // 0x141cc2dff: and rdi, rsi
    rdi = t192;

    // 0x141cc2e02: add rdi, rdi
    rdi = t193;

    // 0x141cc2e05: add rsi, r11
    rsi = t194;

    // 0x141cc2e08: mov r8, rsi
    r8 = v6997;

    // 0x141cc2e0b: sub rsi, rdi
    rsi = t195;

    // 0x141cc2e12: mov r15, rdx
    r15 = v5960;

    // 0x141cc2e1f: and r8, rdx
    r8 = t196;

    // 0x141cc2e22: mov edi, ecx
    rdi = t197;

    // 0x141cc2e24: and edi, 0xc1218
    rdi = t198;

    // 0x141cc2e2a: and rsi, rdx
    rsi = t199;

    // 0x141cc2e33: seta r9b
    r9 = t200;

    // 0x141cc2e37: or r9d, edi
    r9 = t201;

    // 0x141cc2e3d: mov edi, r12d
    rdi = t202;

    // 0x141cc2e40: adc edi, 0
    rdi = t203;

    // 0x141cc2e43: sub edi, r9d
    rdi = t204;

    // 0x141cc2e46: add edi, 0x6090c
    rdi = t205;

    // 0x141cc2e4c: shl rdi, 0x2a
    rdi = t206;

    // 0x141cc2e50: or rdi, rsi
    rdi = t207;

    // 0x141cc2e57: mov r13, r10
    r13 = v6936;

    // 0x141cc2e81: mov r8, r11
    r8 = v6056;

    // 0x141cc2e84: and r8, rdi
    r8 = t208;

    // 0x141cc2e87: add r8, r8
    r8 = t209;

    // 0x141cc2e8a: lea rsi, [r11 + rdi]
    rsi = t210;

    // 0x141cc2e8e: mov r9, rsi
    r9 = v7184;

    // 0x141cc2e91: sub rsi, r8
    rsi = t211;

    // 0x141cc2e98: and r9, rdx
    r9 = t212;

    // 0x141cc2e9b: mov r8d, ecx
    r8 = t213;

    // 0x141cc2e9e: and r8d, 0x3efc52
    r8 = t214;

    // 0x141cc2ea5: and rsi, rdx
    rsi = t215;

    // 0x141cc2eae: seta r10b
    r10 = t216;

    // 0x141cc2eb2: or r10d, r8d
    r10 = t217;

    // 0x141cc2eb8: mov edi, r12d
    rdi = t218;

    // 0x141cc2ebb: adc edi, 0
    rdi = t219;

    // 0x141cc2ebe: sub edi, r10d
    rdi = t220;

    // 0x141cc2ec1: add edi, 0x1f7e29
    rdi = t221;

    // 0x141cc2ec7: shl rdi, 0x2a
    rdi = t222;

    // 0x141cc2ecb: or rdi, rsi
    rdi = t223;

    // 0x141cc2ef9: and rsi, r11
    rsi = t224;

    // 0x141cc2efc: add rsi, rsi
    rsi = t225;

    // 0x141cc2f09: lea r8, [r11 + rdi]
    r8 = t226;

    // 0x141cc2f0d: mov r9, r8
    r9 = v7359;

    // 0x141cc2f10: sub r8, rsi
    r8 = t227;

    // 0x141cc2f17: and r9, rdx
    r9 = t228;

    // 0x141cc2f1a: mov esi, ecx
    rsi = t229;

    // 0x141cc2f1c: and esi, 0x267fa9
    rsi = t230;

    // 0x141cc2f25: mov edi, r12d
    rdi = t231;

    // 0x141cc2f28: adc edi, 0
    rdi = t232;

    // 0x141cc2f2b: and r8, rdx
    r8 = t233;

    // 0x141cc2f31: sbb edi, esi
    rdi = t234;

    // 0x141cc2f33: add edi, 0x133fd4
    rdi = t235;

    // 0x141cc2f39: shl rdi, 0x2a
    rdi = t236;

    // 0x141cc2f3d: or rdi, r8
    rdi = t237;

    // 0x141cc2f54: mov r10, r14
    r10 = v6780;

    // 0x141cc2f6e: and rax, r11
    rax = t238;

    // 0x141cc2f71: add rax, rax
    rax = t239;

    // 0x141cc2f7e: lea r8, [r11 + rdi]
    r8 = t240;

    // 0x141cc2f82: mov r9, r8
    r9 = v7519;

    // 0x141cc2f85: sub r8, rax
    r8 = t241;

    // 0x141cc2f8c: and r9, rdx
    r9 = t242;

    // 0x141cc2f8f: mov eax, ecx
    rax = t243;

    // 0x141cc2f91: mov r14, rcx
    r14 = v6860;

    // 0x141cc2f94: and eax, 0x5c313
    rax = t244;

    // 0x141cc2f9c: mov edi, r12d
    rdi = t245;

    // 0x141cc2f9f: adc edi, 0
    rdi = t246;

    // 0x141cc2fa2: and r8, rdx
    r8 = t247;

    // 0x141cc2fa5: mov rcx, rdx
    rcx = v7021;

    // 0x141cc2fab: sbb edi, eax
    rdi = t248;

    // 0x141cc2fad: add edi, 0x22e189
    rdi = t249;

    // 0x141cc2fb3: shl rdi, 0x2a
    rdi = t250;

    // 0x141cc2fb7: or rdi, r8
    rdi = t251;

    // 0x141cc2fc4: mov rdx, rbx
    rdx = v6958;

    // 0x141cc2fe4: mov r9, r11
    r9 = v6056;

    // 0x141cc2fe7: and r9, r8
    r9 = t252;

    // 0x141cc2fea: add r9, r9
    r9 = t253;

    // 0x141cc2fed: add r8, r11
    r8 = t254;

    // 0x141cc2ff0: mov r10, r8
    r10 = v7672;

    // 0x141cc2ff3: sub r8, r9
    r8 = t255;

    // 0x141cc2ffe: and r10, rcx
    r10 = t256;

    // 0x141cc3001: mov rax, r14
    rax = v7545;

    // 0x141cc300b: mov r9d, eax
    r9 = t257;

    // 0x141cc300e: and r9d, 0x35af88
    r9 = t258;

    // 0x141cc3015: and r8, rcx
    r8 = t259;

    // 0x141cc301e: seta r14b
    r14 = t260;

    // 0x141cc3026: or r14d, r9d
    r14 = t261;

    // 0x141cc302d: mov esi, r12d
    rsi = t262;

    // 0x141cc3030: mov r13, r12
    r13 = v6130;

    // 0x141cc3033: adc esi, 0
    rsi = t263;

    // 0x141cc3036: sub esi, r14d
    rsi = t264;

    // 0x141cc3039: add esi, 0x3ad7c4
    rsi = t265;

    // 0x141cc303f: shl rsi, 0x2a
    rsi = t266;

    // 0x141cc3043: or rsi, r8
    rsi = t267;

    // 0x141cc3053: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5990;

    // 0x141cc3067: mov r14, r8
    r14 = v7854;

    // 0x141cc3074: mov r9, r11
    r9 = v6056;

    // 0x141cc3077: and r9, r8
    r9 = t268;

    // 0x141cc307a: add r9, r9
    r9 = t269;

    // 0x141cc307d: lea rdi, [r11 + r8]
    rdi = t270;

    // 0x141cc3081: mov r10, rdi
    r10 = v7883;

    // 0x141cc3084: sub rdi, r9
    rdi = t271;

    // 0x141cc308f: and r10, rcx
    r10 = t272;

    // 0x141cc3092: mov r9d, eax
    r9 = t273;

    // 0x141cc3095: and r9d, 0x2818a2
    r9 = t274;

    // 0x141cc309c: and rdi, rcx
    rdi = t275;

    // 0x141cc30a4: seta al
    rax = t276;

    // 0x141cc30a7: or eax, r9d
    rax = t277;

    // 0x141cc30ad: adc r12d, 0
    r12 = t278;

    // 0x141cc30b1: sub r12d, eax
    r12 = t279;

    // 0x141cc30b4: add r12d, 0x340c51
    r12 = t280;

    // 0x141cc30bb: shl r12, 0x2a
    r12 = t281;

    // 0x141cc30bf: or r12, rdi
    r12 = t282;

    // 0x141cc30cc: mov r8, rdx
    r8 = v7626;

    // 0x141cc30ec: and rax, r11
    rax = t283;

    // 0x141cc30ef: add rax, rax
    rax = t284;

    // 0x141cc30fc: lea r9, [r11 + rdi]
    r9 = t285;

    // 0x141cc3100: mov r10, r9
    r10 = v8057;

    // 0x141cc3103: sub r9, rax
    r9 = t286;

    // 0x141cc310a: and r10, rcx
    r10 = t287;

    // 0x141cc310d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7545;

    // 0x141cc3114: mov eax, edx
    rax = t288;

    // 0x141cc3116: and eax, 0x364345
    rax = t289;

    // 0x141cc311e: mov edi, r13d
    rdi = t290;

    // 0x141cc3128: adc edi, 0
    rdi = t291;

    // 0x141cc312b: and r9, rcx
    r9 = t292;

    // 0x141cc3131: sbb edi, eax
    rdi = t293;

    // 0x141cc3137: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7690;

    // 0x141cc313f: add edi, 0x1b21a2
    rdi = t294;

    // 0x141cc3145: shl rdi, 0x2a
    rdi = t295;

    // 0x141cc3149: or rdi, r9
    rdi = t296;

    // 0x141cc3169: mov r10, rcx
    r10 = v8205;

    // 0x141cc3176: and rax, r11
    rax = t297;

    // 0x141cc3179: add rax, rax
    rax = t298;

    // 0x141cc3186: lea rsi, [r11 + r8]
    rsi = t299;

    // 0x141cc318a: mov r9, rsi
    r9 = v8234;

    // 0x141cc318d: sub rsi, rax
    rsi = t300;

    // 0x141cc31a5: and r9, rcx
    r9 = t301;

    // 0x141cc31a8: mov eax, edx
    rax = t302;

    // 0x141cc31aa: and eax, 0x103527
    rax = t303;

    // 0x141cc31b2: mov r10d, r13d
    r10 = t304;

    // 0x141cc31b5: adc r10d, 0
    r10 = t305;

    // 0x141cc31b9: and rsi, rcx
    rsi = t306;

    // 0x141cc31bc: mov r8, rcx
    r8 = v8261;

    // 0x141cc31c2: sbb r10d, eax
    r10 = t307;

    // 0x141cc31c5: add r10d, 0x281a93
    r10 = t308;

    // 0x141cc31cc: shl r10, 0x2a
    r10 = t309;

    // 0x141cc31d0: or r10, rsi
    r10 = t310;

    // 0x141cc31dd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3890;

    // 0x141cc31f5: mov rsi, rcx
    rsi = v8371;

    // 0x141cc31f8: mov eax, r11d
    rax = t311;

    // 0x141cc31fb: and eax, 0x493d8abb
    rax = t312;

    // 0x141cc3200: add eax, eax
    rax = t313;

    // 0x141cc3202: mov ecx, r11d
    rcx = t314;

    // 0x141cc3205: sub rcx, rax
    rcx = t315;

    // 0x141cc3210: lea rax, [rcx + 0x493d8abb]
    rax = t316;

    // 0x141cc3217: mov rsi, rax
    rsi = v8427;

    // 0x141cc321a: or rsi, 0x3f
    rsi = t317;

    // 0x141cc321e: neg rsi
    rsi = t318;

    // 0x141cc3221: lea r9, [rcx + rsi]
    r9 = t319;

    // 0x141cc3225: add r9, 0x493d8afa
    r9 = t320;

    // 0x141cc322c: add rcx, 0x493d8afa
    rcx = t321;

    // 0x141cc3238: seta sil
    rsi = t322;

    // 0x141cc3240: mov r13, qword ptr [rbp - 0x68]
    r13 = v7895;

    // 0x141cc324c: sbb esi, 0
    rsi = t323;

    // 0x141cc3253: shl rsi, 0x2a
    rsi = t324;

    // 0x141cc3257: and r9, r8
    r9 = t325;

    // 0x141cc325a: mov r13, r8
    r13 = v8308;

    // 0x141cc325d: or r9, rsi
    r9 = t326;

    // 0x141cc3271: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5780;

    // 0x141cc3292: mov r8, qword ptr [rbp - 0x80]
    r8 = v5830;

    // 0x141cc32a6: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8608;

    // 0x141cc32b1: mov r14, qword ptr [rbp - 0x30]
    r14 = v3172;

    // 0x141cc32b5: imul rax, r14
    rax = v8579;

    // 0x141cc32e6: mov r8, qword ptr [rbp - 0x88]
    r8 = v4964;

    // 0x141cc32f1: add rdi, rsi
    rdi = v8679;

    // 0x141cc32f8: sub rcx, rsi
    rcx = v8687;

    // 0x141cc3308: mov r12, rax
    r12 = v8730;

    // 0x141cc334a: mov rcx, r11
    rcx = v6056;

    // 0x141cc334d: and rcx, r8
    rcx = t327;

    // 0x141cc3350: add rcx, rcx
    rcx = t328;

    // 0x141cc3353: lea rsi, [r11 + r8]
    rsi = t329;

    // 0x141cc3357: mov r9, rsi
    r9 = v8810;

    // 0x141cc335a: sub rsi, rcx
    rsi = t330;

    // 0x141cc3370: and r9, r13
    r9 = t331;

    // 0x141cc3373: mov ebx, edx
    rbx = t332;

    // 0x141cc3375: and ebx, 0x268ff8
    rbx = t333;

    // 0x141cc337b: and rsi, r13
    rsi = t334;

    // 0x141cc3384: seta r11b
    r11 = t335;

    // 0x141cc3388: or r11d, ebx
    r11 = t336;

    // 0x141cc338e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7790;

    // 0x141cc3395: adc r8d, 0
    r8 = t337;

    // 0x141cc3399: sub r8d, r11d
    r8 = t338;

    // 0x141cc339c: add r8d, 0x3347fc
    r8 = t339;

    // 0x141cc33a3: shl r8, 0x2a
    r8 = t340;

    // 0x141cc33a7: or r8, rsi
    r8 = t341;

    // 0x141cc33aa: shr r8, cl
    r8 = t342;

    // 0x141cc33ad: sub r8, rdi
    r8 = t343;

    // 0x141cc33b0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5545;

    // 0x141cc33b7: sub r8, rax
    r8 = v8962;

    // 0x141cc33ba: sub r8, rdx
    r8 = t344;

    // 0x141cc33c7: add rsi, r8
    rsi = t345;

    // 0x141cc33d1: add rdi, rax
    rdi = v9002;

    // 0x141cc33de: mov r13, qword ptr [rbp - 0x40]
    r13 = v2794;

    // 0x141cc33e2: mov rdx, r13
    rdx = v9020;

    // 0x141cc33e5: xor rdx, rax
    rdx = v9018;

    // 0x141cc33ec: mov rcx, rdx
    rcx = v9031;

    // 0x141cc33f3: mov r8, rdx
    r8 = v9031;

    // 0x141cc340a: add rcx, rsi
    rcx = v9062;

    // 0x141cc3430: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2862;

    // 0x141cc3437: xor rsi, rax
    rsi = v9118;

    // 0x141cc343e: mov rcx, rsi
    rcx = v9129;

    // 0x141cc3445: mov rdx, rsi
    rdx = v9129;

    // 0x141cc346f: sub rdx, rax
    rdx = v9169;

    // 0x141cc347f: imul r12, r14
    r12 = v9200;

    // 0x141cc3483: mov r11, r14
    r11 = v8636;

    // 0x141cc3486: add r12, rax
    r12 = v9208;

    // 0x141cc3493: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3919;

    // 0x141cc349a: xor rdx, rax
    rdx = v9222;

    // 0x141cc34a1: mov rcx, rdx
    rcx = v9233;

    // 0x141cc34a8: mov rdi, rdx
    rdi = v9233;

    // 0x141cc34d9: mov rdx, rdi
    rdx = v9273;

    // 0x141cc34df: sub rdx, rsi
    rdx = v9307;

    // 0x141cc34ec: mov r8, qword ptr [rbp - 0x50]
    r8 = v4661;

    // 0x141cc34f7: mov rcx, r8
    rcx = v9334;

    // 0x141cc34fe: mov r9, r8
    r9 = v9334;

    // 0x141cc352c: mov rcx, r9
    rcx = v9384;

    // 0x141cc3532: sub rcx, rsi
    rcx = v9408;

    // 0x141cc3535: sub rcx, rax
    rcx = v9416;

    // 0x141cc3551: lea r8, [rdi + r12]
    r8 = v9214;

    // 0x141cc3555: add r8, rdx
    r8 = v9448;

    // 0x141cc3562: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5030;

    // 0x141cc3566: xor rbx, r9
    rbx = t346;

    // 0x141cc3569: imul rbx, r9
    rbx = t347;

    // 0x141cc356d: mov rcx, rbx
    rcx = v9469;

    // 0x141cc3570: shr rcx, 0x3c
    rcx = t348;

    // 0x141cc3574: mov r14, rbx
    r14 = v9469;

    // 0x141cc3577: shr r14, 0x20
    r14 = t349;

    // 0x141cc357b: shr r14, cl
    r14 = t350;

    // 0x141cc358b: xor r14, rbx
    r14 = t351;

    // 0x141cc358e: imul r14, r9
    r14 = t352;

    // 0x141cc3592: xor r14, qword ptr [rbp - 0x138]
    r14 = t353;

    // 0x141cc35a0: mov r8, r14
    r8 = v9519;

    // 0x141cc35a3: sub r8, r12
    r8 = t354;

    // 0x141cc35a6: sub r8, rsi
    r8 = v9539;

    // 0x141cc35a9: sub r8, rax
    r8 = v9547;

    // 0x141cc35b4: sub r8, rdx
    r8 = v9555;

    // 0x141cc35b7: sub r8, rcx
    r8 = v9567;

    // 0x141cc35c4: add rax, r8
    rax = t355;

    // 0x141cc35ce: add r12, rdi
    r12 = v9593;

    // 0x141cc35d1: add r12, rdx
    r12 = v9601;

    // 0x141cc35d4: add r12, rcx
    r12 = v9609;

    // 0x141cc35e4: mov rsi, rcx
    rsi = v9627;

    // 0x141cc35e7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3890;

    // 0x141cc35f2: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5679;

    // 0x141cc3604: add rsi, rax
    rsi = v9635;

    // 0x141cc360b: mov r14, qword ptr [rbp - 0x140]
    r14 = v5515;

    // 0x141cc3612: sub r12, r14
    r12 = t356;

    // 0x141cc3615: imul r12, r11
    r12 = v9685;

    // 0x141cc3619: add r14, r12
    r14 = t357;

    // 0x141cc362c: mov rax, r13
    rax = v9020;

    // 0x141cc3656: mov rbx, qword ptr [rbp - 0x130]
    rbx = v8246;

    // 0x141cc36ab: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8412;

    // 0x141cc36af: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8540;

    // 0x141cc36dc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6056;

    // 0x141cc36e3: mov rax, rdx
    rax = v10012;

    // 0x141cc36e6: and rax, rcx
    rax = t358;

    // 0x141cc36e9: add rax, rax
    rax = t359;

    // 0x141cc36ec: add rcx, rdx
    rcx = t360;

    // 0x141cc36ef: mov rdi, rcx
    rdi = v10031;

    // 0x141cc36f2: sub rcx, rax
    rcx = t361;

    // 0x141cc36f5: mov rdx, r13
    rdx = v10003;

    // 0x141cc36f8: sub rdx, r14
    rdx = t362;

    // 0x141cc36fb: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4966;

    // 0x141cc3706: add r12, rdx
    r12 = v9693;

    // 0x141cc3709: neg r12
    r12 = t363;

    // 0x141cc370c: mov rsi, r12
    rsi = v10073;

    // 0x141cc370f: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5371;

    // 0x141cc371a: lea rax, [r14 + rdx]
    rax = v9697;

    // 0x141cc371e: add rax, rsi
    rax = v10089;

    // 0x141cc372b: and rdi, r8
    rdi = t364;

    // 0x141cc372e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7545;

    // 0x141cc3735: mov ebx, r9d
    rbx = t365;

    // 0x141cc3738: and ebx, 0x1bc08c
    rbx = t366;

    // 0x141cc373e: and rcx, r8
    rcx = t367;

    // 0x141cc3747: seta r8b
    r8 = t368;

    // 0x141cc374b: or r8d, ebx
    r8 = t369;

    // 0x141cc3752: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7790;

    // 0x141cc3759: adc edi, 0
    rdi = t370;

    // 0x141cc375c: mov r9, qword ptr [rbp - 0x80]
    r9 = v8701;

    // 0x141cc3760: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8822;

    // 0x141cc3767: mov r15, qword ptr [rbp - 0x78]
    r15 = v9070;

    // 0x141cc376f: sub edi, r8d
    rdi = t371;

    // 0x141cc3772: add edi, 0x2de046
    rdi = t372;

    // 0x141cc3778: shl rdi, 0x2a
    rdi = t373;

    // 0x141cc377c: or rdi, rcx
    rdi = t374;

    // 0x141cc3789: imul rcx, rdi
    rcx = t375;

    // 0x141cc378d: sub rcx, r14
    rcx = t376;

    // 0x141cc3790: sub rcx, rdx
    rcx = v10227;

    // 0x141cc3793: sub rcx, rsi
    rcx = v10235;

    // 0x141cc3796: sub r12, rsi
    r12 = v10073;

    // 0x141cc3799: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5389;

    // 0x141cc37a4: add rax, rcx
    rax = v10091;

    // 0x141cc37a7: sub r12, rcx
    r12 = v10251;

    // 0x141cc37aa: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5353;

    // 0x141cc37b5: add r12, rax
    r12 = v10265;

    // 0x141cc37c6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5543;

    // 0x141cc37cd: mov rbx, qword ptr [rbp - 0x150]
    rbx = v5528;

    // 0x141cc37d4: sub rdx, rbx
    rdx = t377;

    // 0x141cc37d7: add rdx, rax
    rdx = t378;

    // 0x141cc37da: mov rax, qword ptr [rbp - 0x100]
    rax = v5966;

    // 0x141cc37e1: sub rax, rbx
    rax = t379;

    // 0x141cc37e4: mov r9, qword ptr [rbp - 0x30]
    r9 = v3172;

    // 0x141cc37e8: imul rax, r9
    rax = v10326;

    // 0x141cc37ec: sub rdx, rax
    rdx = t380;

    // 0x141cc37f9: add rcx, rdx
    rcx = t381;

    // 0x141cc37fc: mov rdx, r10
    rdx = v10059;

    // 0x141cc3803: add rcx, rax
    rcx = v10336;

    // 0x141cc3806: add rbx, rcx
    rbx = t382;

    // 0x141cc3809: mov rsi, rdi
    rsi = v10281;

    // 0x141cc380c: mov r10, rdi
    r10 = v10281;

    // 0x141cc380f: or rsi, r8
    rsi = v10259;

    // 0x141cc3812: mov r15, r11
    r15 = v10083;

    // 0x141cc3815: or r15, rsi
    r15 = v10384;

    // 0x141cc3818: neg rcx
    rcx = t383;

    // 0x141cc3826: add rcx, rbx
    rcx = v10372;

    // 0x141cc3829: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3654;

    // 0x141cc3830: shl rax, 0x2a
    rax = t384;

    // 0x141cc3834: add rax, qword ptr [rbp - 0x1c8]
    rax = t385;

    // 0x141cc383b: mov rdi, rax
    rdi = v10440;

    // 0x141cc383e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3049;

    // 0x141cc3845: or rax, qword ptr [rbp - 0x1d0]
    rax = v3155;

    // 0x141cc384c: or rax, r10
    rax = v10382;

    // 0x141cc384f: or rax, qword ptr [rbp - 0x1d8]
    rax = v2940;

    // 0x141cc3856: or rax, qword ptr [rbp - 0x160]
    rax = v5409;

    // 0x141cc3864: mov r8, qword ptr [rbp - 0x50]
    r8 = v4661;

    // 0x141cc3868: sub r8, rdi
    r8 = t386;

    // 0x141cc386f: add r8, rdi
    r8 = v10448;

    // 0x141cc3876: mov rax, qword ptr [rbp - 0x180]
    rax = v4568;

    // 0x141cc3884: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4630;

    // 0x141cc388e: mov rax, r9
    rax = v10334;

    // 0x141cc3891: or rax, rdx
    rax = v10542;

    // 0x141cc3894: or rax, qword ptr [rbp - 0x60]
    rax = v10544;

    // 0x141cc38a9: mov r10, qword ptr [rbp - 0x48]
    r10 = v5030;

    // 0x141cc38ad: imul r8, r10
    r8 = t387;

    // 0x141cc38b1: imul rax, r10
    rax = v10569;

    // 0x141cc38bf: mov rdx, rax
    rdx = v10575;

    // 0x141cc38c2: imul rdx, r9
    rdx = t388;

    // 0x141cc38c6: add rdx, r8
    rdx = t389;

    // 0x141cc38c9: imul rax, rdi
    rax = t390;

    // 0x141cc38d7: mov r8, r10
    r8 = v10569;

    // 0x141cc38da: imul rdi, r10
    rdi = t391;

    // 0x141cc38de: imul r8, r9
    r8 = t392;

    // 0x141cc38e2: add rdi, rax
    rdi = t393;

    // 0x141cc38e5: add r8, rax
    r8 = t394;

    // 0x141cc38f0: add rdx, rdi
    rdx = v10587;

    // 0x141cc38f3: sub r8, rdi
    r8 = v10619;

    // 0x141cc38fa: add r8, rdx
    r8 = v10631;

    // 0x141cc3901: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5679;

    // 0x141cc3912: mov rdi, r14
    rdi = v10670;

    // 0x141cc3962: or r14, r9
    r14 = v10790;

    // 0x141cc3995: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x141cc399c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9664;

    // 0x141cc39ab: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10505;

    // 0x141cc39b3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10651;

    // 0x141cc39cd: mov rcx, r14
    rcx = v10804;

    // 0x141cc39d7: mov rax, qword ptr [rbp - 0x168]
    rax = v5558;

    // 0x141cc39de: sub rcx, rax
    rcx = t395;

    // 0x141cc39e1: add rcx, r8
    rcx = v11012;

    // 0x141cc39e4: mov r14, qword ptr [rbp - 0x30]
    r14 = v3172;

    // 0x141cc39e8: imul rcx, r14
    rcx = v11020;

    // 0x141cc39ec: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5966;

    // 0x141cc39f3: sub rdx, rax
    rdx = t395;

    // 0x141cc39f6: sub rdx, rcx
    rdx = t396;

    // 0x141cc39f9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4966;

    // 0x141cc3a04: add rdx, rcx
    rdx = v11030;

    // 0x141cc3a07: add rax, rdx
    rax = t397;

    // 0x141cc3a0a: neg rdx
    rdx = t398;

    // 0x141cc3a11: add rdx, rax
    rdx = v11066;

    // 0x141cc3a1b: mov rax, qword ptr [rbp - 0x58]
    rax = v4703;

    // 0x141cc3a1f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2794;

    // 0x141cc3a43: add rsi, rcx
    rsi = v11107;

    // 0x141cc3a46: mov r12, r8
    r12 = v11121;

    // 0x141cc3a49: sub r12, rcx
    r12 = v11133;

    // 0x141cc3a71: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3919;

    // 0x141cc3a78: mov rdi, rbx
    rdi = v11164;

    // 0x141cc3a7b: xor rdi, rax
    rdi = v11162;

    // 0x141cc3a82: mov rcx, rdi
    rcx = v11175;

    // 0x141cc3a89: mov rdx, rdi
    rdx = v11175;

    // 0x141cc3aa0: xor rbx, rdi
    rbx = v11211;

    // 0x141cc3aa7: mov rcx, rbx
    rcx = v11220;

    // 0x141cc3aae: mov r9, rbx
    r9 = v11220;

    // 0x141cc3ad3: add r11, r12
    r11 = v11154;

    // 0x141cc3ad6: imul r11, r14
    r11 = v11280;

    // 0x141cc3add: add r13, r12
    r13 = v11292;

    // 0x141cc3ae4: mov r14, r10
    r14 = v11052;

    // 0x141cc3af8: sub rdx, r13
    rdx = v11320;

    // 0x141cc3b1e: sub rdx, r13
    rdx = v11356;

    // 0x141cc3b21: sub rdx, rcx
    rdx = v11364;

    // 0x141cc3b3b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6056;

    // 0x141cc3b42: and rdi, r9
    rdi = t399;

    // 0x141cc3b4f: add rdx, r9
    rdx = t400;

    // 0x141cc3b52: add rdi, rdi
    rdi = t401;

    // 0x141cc3b55: mov r9, rdx
    r9 = v11403;

    // 0x141cc3b58: sub rdx, rdi
    rdx = t402;

    // 0x141cc3b5b: add rsi, r11
    rsi = v11288;

    // 0x141cc3b5e: add rsi, r13
    rsi = v11429;

    // 0x141cc3b61: add rsi, rcx
    rsi = v11437;

    // 0x141cc3b64: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5311;

    // 0x141cc3b6f: add rsi, rax
    rsi = v11445;

    // 0x141cc3b7c: and r9, r10
    r9 = t403;

    // 0x141cc3b7f: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7545;

    // 0x141cc3b86: and r15d, 0x2d15d9
    r15 = t404;

    // 0x141cc3b91: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7790;

    // 0x141cc3b98: adc edi, 0
    rdi = t405;

    // 0x141cc3b9b: and rdx, r10
    rdx = t406;

    // 0x141cc3ba1: sbb edi, r15d
    rdi = t407;

    // 0x141cc3ba4: add edi, 0x368aec
    rdi = t408;

    // 0x141cc3baa: shl rdi, 0x2a
    rdi = t409;

    // 0x141cc3bae: or rdi, rdx
    rdi = t410;

    // 0x141cc3bbb: imul rdx, rdi
    rdx = t411;

    // 0x141cc3bbf: add rdx, r12
    rdx = t412;

    // 0x141cc3bc5: sub rdx, r13
    rdx = v11558;

    // 0x141cc3bc8: sub r8, r13
    r8 = v11566;

    // 0x141cc3bcb: sub rdx, rcx
    rdx = v11574;

    // 0x141cc3bce: sub r8, rcx
    r8 = v11582;

    // 0x141cc3bd1: sub rdx, rax
    rdx = v11590;

    // 0x141cc3bd4: sub r8, rax
    r8 = v11598;

    // 0x141cc3bd7: mov r15, qword ptr [rbp - 0xc8]
    r15 = v5389;

    // 0x141cc3be2: add rsi, rdx
    rsi = v11459;

    // 0x141cc3be5: sub r8, rdx
    r8 = v11614;

    // 0x141cc3be8: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5353;

    // 0x141cc3bf3: add r8, rsi
    r8 = v11628;

    // 0x141cc3bf6: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x141cc3c05: mov rax, qword ptr [rbp - 0x190]
    rax = v5483;

    // 0x141cc3c25: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4703;

    // 0x141cc3c49: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v5571;

    // 0x141cc3c62: add rdi, r9
    rdi = v11712;

    // 0x141cc3c65: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v3454;

    // 0x141cc3c6c: mov r8, r10
    r8 = v11732;

    // 0x141cc3c6f: sub r8, r9
    r8 = t413;

    // 0x141cc3c80: add r8, r9
    r8 = v11736;

    // 0x141cc3c83: mov r11, qword ptr [rbp - 0x30]
    r11 = v3172;

    // 0x141cc3c87: imul r8, r11
    r8 = v11750;

    // 0x141cc3c8b: add rdi, r8
    rdi = t414;

    // 0x141cc3c8e: sub r9, r8
    r9 = t415;

    // 0x141cc3c99: add r9, rdi
    r9 = v11764;

    // 0x141cc3ca4: mov rdx, r10
    rdx = v11732;

    // 0x141cc3ca7: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v5599;

    // 0x141cc3cae: sub rdx, rdi
    rdx = v11803;

    // 0x141cc3cb1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10473;

    // 0x141cc3cbc: add rdx, rdi
    rdx = v11805;

    // 0x141cc3cc7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3118;

    // 0x141cc3cce: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3375;

    // 0x141cc3cd5: sub rdx, rdi
    rdx = t416;

    // 0x141cc3cdc: add rdx, rdi
    rdx = v11842;

    // 0x141cc3cf5: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v5584;

    // 0x141cc3cfc: mov r8, qword ptr [rbp - 0x110]
    r8 = v5543;

    // 0x141cc3d03: sub r8, rdi
    r8 = t417;

    // 0x141cc3d06: add r8, rdx
    r8 = t418;

    // 0x141cc3d09: mov rdx, qword ptr [rbp - 0x198]
    rdx = v5756;

    // 0x141cc3d10: sub rdx, rdi
    rdx = t419;

    // 0x141cc3d13: imul rdx, r11
    rdx = v11906;

    // 0x141cc3d17: mov r10, r11
    r10 = v11758;

    // 0x141cc3d1a: sub r8, rdx
    r8 = t420;

    // 0x141cc3d1d: mov r9, rdx
    r9 = v11914;

    // 0x141cc3d2a: add rdx, r8
    rdx = t421;

    // 0x141cc3d31: add rdx, r9
    rdx = v11928;

    // 0x141cc3d34: add rdi, rdx
    rdi = t422;

    // 0x141cc3d37: neg rdx
    rdx = t423;

    // 0x141cc3d42: add rdx, rdi
    rdx = v11952;

    // 0x141cc3d4d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9273;

    // 0x141cc3d51: sub rdi, rsi
    rdi = v11991;

    // 0x141cc3d61: mov r8, qword ptr [rbp - 0x60]
    r8 = v4986;

    // 0x141cc3d69: add rdx, rsi
    rdx = v11696;

    // 0x141cc3d6c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9384;

    // 0x141cc3d70: sub rdi, rdx
    rdi = v12025;

    // 0x141cc3d84: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9519;

    // 0x141cc3d8b: sub rdi, rdx
    rdi = v12049;

    // 0x141cc3d8e: add rdx, rsi
    rdx = v12045;

    // 0x141cc3d91: sub rdi, rsi
    rdi = v12051;

    // 0x141cc3d9e: sub rsi, rdx
    rsi = v12075;

    // 0x141cc3da5: sub rdi, rsi
    rdi = v12067;

    // 0x141cc3da8: mov r11, rdi
    r11 = v12089;

    // 0x141cc3db5: add rdi, r11
    rdi = t424;

    // 0x141cc3db8: add rdx, qword ptr [rbp - 0x118]
    rdx = v5502;

    // 0x141cc3dbf: add rdx, rsi
    rdx = v12109;

    // 0x141cc3dd3: add rsi, rdi
    rsi = v12127;

    // 0x141cc3de8: add rdx, rcx
    rdx = v12158;

    // 0x141cc3deb: imul rdx, r10
    rdx = v12160;

    // 0x141cc3e03: sub rcx, rsi
    rcx = v12172;

    // 0x141cc3e17: sub rcx, rdi
    rcx = v12194;

    // 0x141cc3e2b: sub rcx, r8
    rcx = v12216;

    // 0x141cc3e3f: sub rcx, r9
    rcx = v12238;

    // 0x141cc3e53: add rax, qword ptr [rbp - 0xf0]
    rax = v5545;

    // 0x141cc3e5d: add rax, rsi
    rax = v12290;

    // 0x141cc3e60: add rax, rdi
    rax = v12298;

    // 0x141cc3e63: add rax, r8
    rax = v12306;

    // 0x141cc3e66: add rax, r9
    rax = v12314;

    // 0x141cc3e69: add rax, r10
    rax = v12322;

    // 0x141cc3e84: pop rbp
    rbp = v2057;

    // 0x1403e1541: mov rsp, r12
    rsp = v11658;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10287;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10423;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10949;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10962;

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
    r9 = v11086;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11650;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11671;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11784;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11821;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11856;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11972;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12388;

    // 0x14014ff7b: mov rax, rcx
    rax = v12382;

    // 0x14014ff88: mov r10, rsi
    r10 = v12516;

    // 0x14014ff8b: imul r10, r8
    r10 = t425;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12524;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t426;

    // 0x14014ff96: mov rcx, r10
    rcx = v12524;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t427;

    // 0x14014ff9d: shr rbx, cl
    rbx = t428;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12438;

    // 0x14014ffa3: xor rbx, r10
    rbx = t429;

    // 0x14014ffa6: imul rbx, r8
    rbx = t430;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t431;

    // 0x14014ffad: shl rax, 0x30
    rax = t432;

    // 0x14014ffb1: or rax, r9
    rax = t433;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t434;

    // 0x14014ffc9: neg rcx
    rcx = t435;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t436;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t437;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t438;

    // 0x14014fff8: imul rdx, rbx
    rdx = t439;

    // 0x140150003: sub r9, rdx
    r9 = t440;

    // 0x140150006: mov rdx, rax
    rdx = v12580;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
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
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t455;
    *(uint8_t*)0x7fff001fee96 = t456;
    *(uint8_t*)0x7fff001fee95 = t457;
    *(uint8_t*)0x7fff001fee94 = t458;
    *(uint8_t*)0x7fff001fee93 = t459;
    *(uint8_t*)0x7fff001fee92 = t460;
    *(uint8_t*)0x7fff001fee91 = t461;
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
    *(uint8_t*)0x7fff001feecf = t462;
    *(uint8_t*)0x7fff001feece = t463;
    *(uint8_t*)0x7fff001feecd = t464;
    *(uint8_t*)0x7fff001feecc = t465;
    *(uint8_t*)0x7fff001feecb = t466;
    *(uint8_t*)0x7fff001feeca = t467;
    *(uint8_t*)0x7fff001feec9 = t468;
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
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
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
    *(uint8_t*)0x7fff001fef2f = t476;
    *(uint8_t*)0x7fff001fef2e = t477;
    *(uint8_t*)0x7fff001fef2d = t478;
    *(uint8_t*)0x7fff001fef2c = t479;
    *(uint8_t*)0x7fff001fef2b = t480;
    *(uint8_t*)0x7fff001fef2a = t481;
    *(uint8_t*)0x7fff001fef29 = t482;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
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
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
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
    *(uint8_t*)0x7fff001fef97 = t504;
    *(uint8_t*)0x7fff001fef96 = t505;
    *(uint8_t*)0x7fff001fef95 = t506;
    *(uint8_t*)0x7fff001fef94 = t507;
    *(uint8_t*)0x7fff001fef93 = t508;
    *(uint8_t*)0x7fff001fef92 = t509;
    *(uint8_t*)0x7fff001fef91 = t510;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t511;
    *(uint8_t*)0x7fff001fef9e = t512;
    *(uint8_t*)0x7fff001fef9d = t513;
    *(uint8_t*)0x7fff001fef9c = t514;
    *(uint8_t*)0x7fff001fef9b = t515;
    *(uint8_t*)0x7fff001fef9a = t516;
    *(uint8_t*)0x7fff001fef99 = t517;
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
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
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

    // 0x1404294b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14149ade5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14149adf6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cc2116: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cc212c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x141cc21a9: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2940;

    // 0x141cc21ba: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v2862;

    // 0x141cc21e6: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x7a;
    *(uint8_t*)0x7fff001fecae = 0x65;
    *(uint8_t*)0x7fff001fecad = 0x52;
    *(uint8_t*)0x7fff001fecac = 0x85;
    *(uint8_t*)0x7fff001fecab = 0x14;
    *(uint8_t*)0x7fff001fecaa = 0xe3;
    *(uint8_t*)0x7fff001feca9 = 0x1a;
    *(uint64_t*)0x7fff001feca8 = v2911;

    // 0x141cc21ff: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3049;

    // 0x141cc2251: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc2257: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3155;

    // 0x141cc226b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3172;

    // 0x141cc2277: mov ecx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x141cc2279: and ecx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x141cc227b: lea edx, [r8 - 1]
    *(bytes<0>*)<sym> = t527;

    // 0x141cc227f: and edx, eax
    *(bytes<0>*)<sym> = t528;

    // 0x141cc2284: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t529;
    *(uint8_t*)0x7fff001fed2e = t530;
    *(uint8_t*)0x7fff001fed2d = t531;
    *(uint8_t*)0x7fff001fed2c = t532;
    *(uint8_t*)0x7fff001fed2b = t533;
    *(uint8_t*)0x7fff001fed2a = t534;
    *(uint8_t*)0x7fff001fed29 = t535;
    *(uint64_t*)0x7fff001fed28 = v3118;

    // 0x141cc228b: shr r8d, 0xe
    *(bytes<0>*)<sym> = t536;

    // 0x141cc2292: and esi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141cc2296: cmp cx, dx
    *(bytes<0>*)<sym> = t538;

    // 0x141cc229d: add r8d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141cc22a0: add r8d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x141cc22a3: and eax, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x141cc22a6: shl r8d, 0xe
    *(bytes<0>*)<sym> = t542;

    // 0x141cc22aa: or r8d, edx
    *(bytes<0>*)<sym> = t543;

    // 0x141cc22ad: mov ecx, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x141cc22b0: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t545;

    // 0x141cc22b3: cmp si, ax
    *(bytes<0>*)<sym> = t546;

    // 0x141cc22c3: movzx ebx, dil
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x141cc22c9: shl eax, 0x1c
    *(bytes<0>*)<sym> = t549;

    // 0x141cc22cc: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t550;

    // 0x141cc22d3: or r8d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x141cc22d6: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = t552;
    *(uint8_t*)0x7fff001fec4e = t553;
    *(uint8_t*)0x7fff001fec4d = t554;
    *(uint8_t*)0x7fff001fec4c = t555;
    *(uint8_t*)0x7fff001fec4b = t556;
    *(uint8_t*)0x7fff001fec4a = t557;
    *(uint8_t*)0x7fff001fec49 = t558;
    *(uint64_t*)0x7fff001fec48 = v3375;

    // 0x141cc2320: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141cc2327: lea edi, [r11 + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x141cc232b: lea r12d, [rcx + r11]
    *(bytes<0>*)<sym> = t560;

    // 0x141cc232f: add r12d, 0x10
    *(bytes<0>*)<sym> = t561;

    // 0x141cc2333: mov r10d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141cc2336: and r10d, 0x3fffff8
    *(bytes<0>*)<sym> = t563;

    // 0x141cc2342: and edi, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x141cc2344: and r12d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x141cc234a: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = t566;
    *(uint8_t*)0x7fff001fec56 = t567;
    *(uint8_t*)0x7fff001fec55 = t568;
    *(uint8_t*)0x7fff001fec54 = t569;
    *(uint8_t*)0x7fff001fec53 = t570;
    *(uint8_t*)0x7fff001fec52 = t571;
    *(uint8_t*)0x7fff001fec51 = t572;
    *(uint64_t*)0x7fff001fec50 = v3454;

    // 0x141cc2357: cmp r10d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x141cc235d: cmp r12d, edi
    *(bytes<0>*)<sym> = t574;

    // 0x141cc2360: lea edi, [rcx + r9]
    *(bytes<0>*)<sym> = t575;

    // 0x141cc2364: adc r9d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x141cc236a: movzx r10d, bl
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x141cc236e: and r10d, 1
    *(bytes<0>*)<sym> = t579;

    // 0x141cc2389: mov qword ptr [rbp - 0x1c8], r14
    *(uint8_t*)0x7fff001fec6f = t580;
    *(uint8_t*)0x7fff001fec6e = t581;
    *(uint8_t*)0x7fff001fec6d = t582;
    *(uint8_t*)0x7fff001fec6c = t583;
    *(uint8_t*)0x7fff001fec6b = t584;
    *(uint8_t*)0x7fff001fec6a = t585;
    *(uint8_t*)0x7fff001fec69 = t586;
    *(uint64_t*)0x7fff001fec68 = v3447;

    // 0x141cc2397: shr esi, 0x15
    *(bytes<0>*)<sym> = t587;

    // 0x141cc239a: cmp r14, rdx
    *(bytes<0>*)<sym> = t588;

    // 0x141cc23a0: mov edx, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x141cc23a5: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t590;
    *(uint8_t*)0x7fff001fec8e = t591;
    *(uint8_t*)0x7fff001fec8d = t592;
    *(uint8_t*)0x7fff001fec8c = t593;
    *(uint8_t*)0x7fff001fec8b = t594;
    *(uint8_t*)0x7fff001fec8a = t595;
    *(uint8_t*)0x7fff001fec89 = t596;
    *(uint64_t*)0x7fff001fec88 = v3654;

    // 0x141cc23ac: shl edx, 0x10
    *(bytes<0>*)<sym> = t597;

    // 0x141cc23af: or r8d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x141cc23b2: add r9d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x141cc23c7: and esi, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x141cc23c9: and edx, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x141cc23d8: mov ebx, r14d
    *(bytes<0>*)<sym> = t602;

    // 0x141cc23db: shr ebx, 0xa
    *(bytes<0>*)<sym> = t603;

    // 0x141cc23de: add r8d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x141cc23e1: and r8d, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x141cc23e4: cmp edx, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x141cc23ed: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t607;

    // 0x141cc23f6: and edx, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x141cc23fa: cmp esi, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x141cc2400: or ecx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x141cc2402: add ecx, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x141cc243a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf3b2596c1622ab8;

    // 0x141cc24b7: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3919;

    // 0x141cc24ed: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xb2;
    *(uint8_t*)0x7fff001fecde = 0x60;
    *(uint8_t*)0x7fff001fecdd = 0xe6;
    *(uint8_t*)0x7fff001fecdc = 0x22;
    *(uint8_t*)0x7fff001fecdb = 0xca;
    *(uint8_t*)0x7fff001fecda = 0x36;
    *(uint8_t*)0x7fff001fecd9 = 0x7;
    *(uint64_t*)0x7fff001fecd8 = v4015;

    // 0x141cc2512: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4146;

    // 0x141cc2557: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc2564: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4249;

    // 0x141cc2574: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa29861af8a62a834;

    // 0x141cc2577: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x62;
    *(uint8_t*)0x7fff001fee1e = 0xf;
    *(uint8_t*)0x7fff001fee1d = 0xf7;
    *(uint8_t*)0x7fff001fee1c = 0x91;
    *(uint8_t*)0x7fff001fee1b = 0xf0;
    *(uint8_t*)0x7fff001fee1a = 0xe1;
    *(uint8_t*)0x7fff001fee19 = 0xad;
    *(uint64_t*)0x7fff001fee18 = v3890;

    // 0x141cc257e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4295;

    // 0x141cc2632: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4395;

    // 0x141cc2652: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe399d92983a52ae;

    // 0x141cc2659: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4568;

    // 0x141cc267b: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4601;

    // 0x141cc2696: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4630;

    // 0x141cc26da: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4703;

    // 0x141cc2721: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4661;

    // 0x141cc2754: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xe8;
    *(uint8_t*)0x7fff001fecee = 0xde;
    *(uint8_t*)0x7fff001feced = 0x4d;
    *(uint8_t*)0x7fff001fecec = 0x29;
    *(uint8_t*)0x7fff001feceb = 0x75;
    *(uint8_t*)0x7fff001fecea = 0x8e;
    *(uint8_t*)0x7fff001fece9 = 0x46;
    *(uint64_t*)0x7fff001fece8 = v4779;

    // 0x141cc27ae: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4966;

    // 0x141cc27bf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4986;

    // 0x141cc2845: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t612;
    *(uint8_t*)0x7fff001fedee = t613;
    *(uint8_t*)0x7fff001feded = t614;
    *(uint8_t*)0x7fff001fedec = t615;
    *(uint8_t*)0x7fff001fedeb = t616;
    *(uint8_t*)0x7fff001fedea = t617;
    *(uint8_t*)0x7fff001fede9 = t618;
    *(uint64_t*)0x7fff001fede8 = v5030;

    // 0x141cc2878: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t619;
    *(uint8_t*)0x7fff001fecfe = t620;
    *(uint8_t*)0x7fff001fecfd = t621;
    *(uint8_t*)0x7fff001fecfc = t622;
    *(uint8_t*)0x7fff001fecfb = t623;
    *(uint8_t*)0x7fff001fecfa = t624;
    *(uint8_t*)0x7fff001fecf9 = t625;
    *(uint64_t*)0x7fff001fecf8 = v5137;

    // 0x141cc28cb: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5311;

    // 0x141cc28ed: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5353;

    // 0x141cc28f7: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v5371;

    // 0x141cc2902: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5389;

    // 0x141cc290f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5409;

    // 0x141cc291c: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5429;

    // 0x141cc2957: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t626;
    *(uint8_t*)0x7fff001feca6 = t627;
    *(uint8_t*)0x7fff001feca5 = t628;
    *(uint8_t*)0x7fff001feca4 = t629;
    *(uint8_t*)0x7fff001feca3 = t630;
    *(uint8_t*)0x7fff001feca2 = t631;
    *(uint8_t*)0x7fff001feca1 = t632;
    *(uint64_t*)0x7fff001feca0 = v5483;

    // 0x141cc296c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x83;
    *(uint8_t*)0x7fff001fed1e = 0xb4;
    *(uint8_t*)0x7fff001fed1d = 0xa3;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0x8;
    *(uint8_t*)0x7fff001fed1a = 0xbd;
    *(uint8_t*)0x7fff001fed19 = 0xc8;
    *(uint64_t*)0x7fff001fed18 = v5502;

    // 0x141cc2977: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t633;
    *(uint8_t*)0x7fff001fecf6 = t634;
    *(uint8_t*)0x7fff001fecf5 = t635;
    *(uint8_t*)0x7fff001fecf4 = t636;
    *(uint8_t*)0x7fff001fecf3 = t637;
    *(uint8_t*)0x7fff001fecf2 = t638;
    *(uint8_t*)0x7fff001fecf1 = t639;
    *(uint64_t*)0x7fff001fecf0 = v5515;

    // 0x141cc2982: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t640;
    *(uint8_t*)0x7fff001fece6 = t641;
    *(uint8_t*)0x7fff001fece5 = t642;
    *(uint8_t*)0x7fff001fece4 = t643;
    *(uint8_t*)0x7fff001fece3 = t644;
    *(uint8_t*)0x7fff001fece2 = t645;
    *(uint8_t*)0x7fff001fece1 = t646;
    *(uint64_t*)0x7fff001fece0 = v5528;

    // 0x141cc299e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v5545;

    // 0x141cc29ac: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t647;
    *(uint8_t*)0x7fff001fecce = t648;
    *(uint8_t*)0x7fff001feccd = t649;
    *(uint8_t*)0x7fff001feccc = t650;
    *(uint8_t*)0x7fff001feccb = t651;
    *(uint8_t*)0x7fff001fecca = t652;
    *(uint8_t*)0x7fff001fecc9 = t653;
    *(uint64_t*)0x7fff001fecc8 = v5558;

    // 0x141cc29ba: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t654;
    *(uint8_t*)0x7fff001fec96 = t655;
    *(uint8_t*)0x7fff001fec95 = t656;
    *(uint8_t*)0x7fff001fec94 = t657;
    *(uint8_t*)0x7fff001fec93 = t658;
    *(uint8_t*)0x7fff001fec92 = t659;
    *(uint8_t*)0x7fff001fec91 = t660;
    *(uint64_t*)0x7fff001fec90 = v5571;

    // 0x141cc29c8: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t661;
    *(uint8_t*)0x7fff001fec7e = t662;
    *(uint8_t*)0x7fff001fec7d = t663;
    *(uint8_t*)0x7fff001fec7c = t664;
    *(uint8_t*)0x7fff001fec7b = t665;
    *(uint8_t*)0x7fff001fec7a = t666;
    *(uint8_t*)0x7fff001fec79 = t667;
    *(uint64_t*)0x7fff001fec78 = v5584;

    // 0x141cc29d7: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5599;

    // 0x141cc2a1c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5679;

    // 0x141cc2a51: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4964;

    // 0x141cc2a5c: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5756;

    // 0x141cc2a7c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5780;

    // 0x141cc2aa0: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5830;

    // 0x141cc2aa7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v5543;

    // 0x141cc2afc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5966;

    // 0x141cc2b1a: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5990;

    // 0x141cc2b96: mov r8d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x141cc2b99: and r8d, 0x324572
    *(bytes<0>*)<sym> = t669;

    // 0x141cc2ba6: cmp rdi, r9
    *(bytes<0>*)<sym> = t670;

    // 0x141cc2bb5: mov qword ptr [rsi + rcx], r13
    *(uint64_t*)0x7fff001fee28 = v6176;

    // 0x141cc2bb9: or r10d, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x141cc2bbc: cmp r9, r14
    *(bytes<0>*)<sym> = t672;

    // 0x141cc2bc2: mov esi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2bc5: adc esi, 0
    *(bytes<0>*)<sym> = t674;

    // 0x141cc2bc8: sub esi, r10d
    *(bytes<0>*)<sym> = t675;

    // 0x141cc2bcb: add esi, 0x1922b9
    *(bytes<0>*)<sym> = t676;

    // 0x141cc2bd8: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fee2f = t677;
    *(uint8_t*)0x7fff001fee2e = t678;
    *(uint8_t*)0x7fff001fee2d = t679;
    *(uint8_t*)0x7fff001fee2c = t680;
    *(uint8_t*)0x7fff001fee2b = t681;
    *(uint8_t*)0x7fff001fee2a = t682;
    *(uint8_t*)0x7fff001fee29 = t683;
    *(uint64_t*)0x7fff001fee28 = v6246;

    // 0x141cc2c35: mov esi, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x141cc2c37: and esi, 0xcf209
    *(bytes<0>*)<sym> = t684;

    // 0x141cc2c3d: cmp r9, rdi
    *(bytes<0>*)<sym> = t685;

    // 0x141cc2c40: mov edi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2c43: adc edi, 0
    *(bytes<0>*)<sym> = t686;

    // 0x141cc2c49: cmp r9, r8
    *(bytes<0>*)<sym> = t687;

    // 0x141cc2c4c: sbb edi, esi
    *(bytes<0>*)<sym> = t688;

    // 0x141cc2c4e: add edi, 0x67904
    *(bytes<0>*)<sym> = t689;

    // 0x141cc2c5b: mov qword ptr [rax + r14], rdi
    *(uint8_t*)0x7fff001fee2f = t690;
    *(uint8_t*)0x7fff001fee2e = t691;
    *(uint8_t*)0x7fff001fee2d = t692;
    *(uint8_t*)0x7fff001fee2c = t693;
    *(uint8_t*)0x7fff001fee2b = t694;
    *(uint8_t*)0x7fff001fee2a = t695;
    *(uint8_t*)0x7fff001fee29 = t696;
    *(uint64_t*)0x7fff001fee28 = v6410;

    // 0x141cc2caa: mov r10d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x141cc2cad: and r10d, 0x32c331
    *(bytes<0>*)<sym> = t697;

    // 0x141cc2cb4: cmp r9, rdi
    *(bytes<0>*)<sym> = t698;

    // 0x141cc2cb7: mov esi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2cba: adc esi, 0
    *(bytes<0>*)<sym> = t699;

    // 0x141cc2cc0: cmp r9, r8
    *(bytes<0>*)<sym> = t700;

    // 0x141cc2cc3: sbb esi, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x141cc2cc6: add esi, 0x396198
    *(bytes<0>*)<sym> = t702;

    // 0x141cc2d13: mov r9d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x141cc2d16: and r9d, 0x2af05e
    *(bytes<0>*)<sym> = t703;

    // 0x141cc2d23: cmp r8, r10
    *(bytes<0>*)<sym> = t704;

    // 0x141cc2d2a: or r14d, r9d
    *(bytes<0>*)<sym> = t705;

    // 0x141cc2d2d: cmp r10, r13
    *(bytes<0>*)<sym> = t706;

    // 0x141cc2d30: mov r9d, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2d33: adc r9d, 0
    *(bytes<0>*)<sym> = t707;

    // 0x141cc2d3b: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7fff001fee2f = t708;
    *(uint8_t*)0x7fff001fee2e = t709;
    *(uint8_t*)0x7fff001fee2d = t710;
    *(uint8_t*)0x7fff001fee2c = t711;
    *(uint8_t*)0x7fff001fee2b = t712;
    *(uint8_t*)0x7fff001fee2a = t713;
    *(uint8_t*)0x7fff001fee29 = t714;
    *(uint64_t*)0x7fff001fee28 = v6570;

    // 0x141cc2d3f: sub r9d, r14d
    *(bytes<0>*)<sym> = t715;

    // 0x141cc2d42: add r9d, 0x35782f
    *(bytes<0>*)<sym> = t716;

    // 0x141cc2d50: mov qword ptr [rdi + r10], r9
    *(uint8_t*)0x7fff001fee2f = t717;
    *(uint8_t*)0x7fff001fee2e = t718;
    *(uint8_t*)0x7fff001fee2d = t719;
    *(uint8_t*)0x7fff001fee2c = t720;
    *(uint8_t*)0x7fff001fee2b = t721;
    *(uint8_t*)0x7fff001fee2a = t722;
    *(uint8_t*)0x7fff001fee29 = t723;
    *(uint64_t*)0x7fff001fee28 = v6753;

    // 0x141cc2dad: and r9d, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x141cc2db0: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t725;
    *(uint8_t*)0x7fff001fee0e = t726;
    *(uint8_t*)0x7fff001fee0d = t727;
    *(uint8_t*)0x7fff001fee0c = t728;
    *(uint8_t*)0x7fff001fee0b = t729;
    *(uint8_t*)0x7fff001fee0a = t730;
    *(uint8_t*)0x7fff001fee09 = t731;
    *(uint64_t*)0x7fff001fee08 = v6207;

    // 0x141cc2db4: cmp r8, r13
    *(bytes<0>*)<sym> = t732;

    // 0x141cc2db7: adc esi, r12d
    *(bytes<0>*)<sym> = t733;

    // 0x141cc2dbd: cmp r8, rdi
    *(bytes<0>*)<sym> = t734;

    // 0x141cc2dc0: sbb esi, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x141cc2dce: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7fff001fee2f = t736;
    *(uint8_t*)0x7fff001fee2e = t737;
    *(uint8_t*)0x7fff001fee2d = t738;
    *(uint8_t*)0x7fff001fee2c = t739;
    *(uint8_t*)0x7fff001fee2b = t740;
    *(uint8_t*)0x7fff001fee2a = t741;
    *(uint8_t*)0x7fff001fee29 = t742;
    *(uint64_t*)0x7fff001fee28 = v6929;

    // 0x141cc2e22: mov edi, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x141cc2e24: and edi, 0xc1218
    *(bytes<0>*)<sym> = t744;

    // 0x141cc2e30: cmp rsi, r8
    *(bytes<0>*)<sym> = t745;

    // 0x141cc2e37: or r9d, edi
    *(bytes<0>*)<sym> = t746;

    // 0x141cc2e3a: cmp r8, r13
    *(bytes<0>*)<sym> = t747;

    // 0x141cc2e3d: mov edi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2e40: adc edi, 0
    *(bytes<0>*)<sym> = t748;

    // 0x141cc2e43: sub edi, r9d
    *(bytes<0>*)<sym> = t749;

    // 0x141cc2e46: add edi, 0x6090c
    *(bytes<0>*)<sym> = t750;

    // 0x141cc2e53: mov qword ptr [rax + r10], rdi
    *(uint8_t*)0x7fff001fee2f = t751;
    *(uint8_t*)0x7fff001fee2e = t752;
    *(uint8_t*)0x7fff001fee2d = t753;
    *(uint8_t*)0x7fff001fee2c = t754;
    *(uint8_t*)0x7fff001fee2b = t755;
    *(uint8_t*)0x7fff001fee2a = t756;
    *(uint8_t*)0x7fff001fee29 = t757;
    *(uint64_t*)0x7fff001fee28 = v7118;

    // 0x141cc2e9b: mov r8d, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x141cc2e9e: and r8d, 0x3efc52
    *(bytes<0>*)<sym> = t758;

    // 0x141cc2eab: cmp rsi, r9
    *(bytes<0>*)<sym> = t759;

    // 0x141cc2eb2: or r10d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x141cc2eb5: cmp r9, rdi
    *(bytes<0>*)<sym> = t761;

    // 0x141cc2eb8: mov edi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2ebb: adc edi, 0
    *(bytes<0>*)<sym> = t762;

    // 0x141cc2ebe: sub edi, r10d
    *(bytes<0>*)<sym> = t763;

    // 0x141cc2ec1: add edi, 0x1f7e29
    *(bytes<0>*)<sym> = t764;

    // 0x141cc2ece: mov qword ptr [rax + r13], rdi
    *(uint8_t*)0x7fff001fee2f = t765;
    *(uint8_t*)0x7fff001fee2e = t766;
    *(uint8_t*)0x7fff001fee2d = t767;
    *(uint8_t*)0x7fff001fee2c = t768;
    *(uint8_t*)0x7fff001fee2b = t769;
    *(uint8_t*)0x7fff001fee2a = t770;
    *(uint8_t*)0x7fff001fee29 = t771;
    *(uint64_t*)0x7fff001fee28 = v7295;

    // 0x141cc2f1a: mov esi, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x141cc2f1c: and esi, 0x267fa9
    *(bytes<0>*)<sym> = t772;

    // 0x141cc2f22: cmp r9, rdi
    *(bytes<0>*)<sym> = t773;

    // 0x141cc2f25: mov edi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2f28: adc edi, 0
    *(bytes<0>*)<sym> = t774;

    // 0x141cc2f2e: cmp r9, r8
    *(bytes<0>*)<sym> = t775;

    // 0x141cc2f31: sbb edi, esi
    *(bytes<0>*)<sym> = t776;

    // 0x141cc2f33: add edi, 0x133fd4
    *(bytes<0>*)<sym> = t777;

    // 0x141cc2f40: mov qword ptr [rax + r13], rdi
    *(uint8_t*)0x7fff001fee2f = t778;
    *(uint8_t*)0x7fff001fee2e = t779;
    *(uint8_t*)0x7fff001fee2d = t780;
    *(uint8_t*)0x7fff001fee2c = t781;
    *(uint8_t*)0x7fff001fee2b = t782;
    *(uint8_t*)0x7fff001fee2a = t783;
    *(uint8_t*)0x7fff001fee29 = t784;
    *(uint64_t*)0x7fff001fee28 = v7453;

    // 0x141cc2f8f: mov eax, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x141cc2f94: and eax, 0x5c313
    *(bytes<0>*)<sym> = t785;

    // 0x141cc2f99: cmp r9, rdi
    *(bytes<0>*)<sym> = t786;

    // 0x141cc2f9c: mov edi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc2f9f: adc edi, 0
    *(bytes<0>*)<sym> = t787;

    // 0x141cc2fa8: cmp r9, r8
    *(bytes<0>*)<sym> = t788;

    // 0x141cc2fab: sbb edi, eax
    *(bytes<0>*)<sym> = t789;

    // 0x141cc2fad: add edi, 0x22e189
    *(bytes<0>*)<sym> = t790;

    // 0x141cc2ffa: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7690;

    // 0x141cc3004: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t791;
    *(uint8_t*)0x7fff001fed8e = t792;
    *(uint8_t*)0x7fff001fed8d = t793;
    *(uint8_t*)0x7fff001fed8c = t794;
    *(uint8_t*)0x7fff001fed8b = t795;
    *(uint8_t*)0x7fff001fed8a = t796;
    *(uint8_t*)0x7fff001fed89 = t797;
    *(uint64_t*)0x7fff001fed88 = v7545;

    // 0x141cc300b: mov r9d, eax
    *(bytes<0>*)<sym> = t798;

    // 0x141cc300e: and r9d, 0x35af88
    *(bytes<0>*)<sym> = t799;

    // 0x141cc301b: cmp r8, r10
    *(bytes<0>*)<sym> = t800;

    // 0x141cc3022: mov qword ptr [rsi + r13], rdi
    *(uint8_t*)0x7fff001fee2f = t801;
    *(uint8_t*)0x7fff001fee2e = t802;
    *(uint8_t*)0x7fff001fee2d = t803;
    *(uint8_t*)0x7fff001fee2c = t804;
    *(uint8_t*)0x7fff001fee2b = t805;
    *(uint8_t*)0x7fff001fee2a = t806;
    *(uint8_t*)0x7fff001fee29 = t807;
    *(uint64_t*)0x7fff001fee28 = v7617;

    // 0x141cc3026: or r14d, r9d
    *(bytes<0>*)<sym> = t808;

    // 0x141cc3029: cmp r10, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t809;

    // 0x141cc302d: mov esi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x141cc3033: adc esi, 0
    *(bytes<0>*)<sym> = t810;

    // 0x141cc3036: sub esi, r14d
    *(bytes<0>*)<sym> = t811;

    // 0x141cc3039: add esi, 0x3ad7c4
    *(bytes<0>*)<sym> = t812;

    // 0x141cc308b: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v7895;

    // 0x141cc3092: mov r9d, eax
    *(bytes<0>*)<sym> = t798;

    // 0x141cc3095: and r9d, 0x2818a2
    *(bytes<0>*)<sym> = t813;

    // 0x141cc30a1: cmp rdi, r10
    *(bytes<0>*)<sym> = t814;

    // 0x141cc30a7: or eax, r9d
    *(bytes<0>*)<sym> = t815;

    // 0x141cc30aa: cmp r10, r8
    *(bytes<0>*)<sym> = t816;

    // 0x141cc30ad: adc r12d, 0
    *(bytes<0>*)<sym> = t817;

    // 0x141cc30b1: sub r12d, eax
    *(bytes<0>*)<sym> = t818;

    // 0x141cc30b4: add r12d, 0x340c51
    *(bytes<0>*)<sym> = t819;

    // 0x141cc3114: mov eax, edx
    *(bytes<0>*)<sym> = t820;

    // 0x141cc3116: and eax, 0x364345
    *(bytes<0>*)<sym> = t821;

    // 0x141cc311b: cmp r10, rdi
    *(bytes<0>*)<sym> = t822;

    // 0x141cc311e: mov edi, r13d
    *(bytes<0>*)<sym> = t823;

    // 0x141cc3121: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t824;
    *(uint8_t*)0x7fff001fed96 = t825;
    *(uint8_t*)0x7fff001fed95 = t826;
    *(uint8_t*)0x7fff001fed94 = t827;
    *(uint8_t*)0x7fff001fed93 = t828;
    *(uint8_t*)0x7fff001fed92 = t829;
    *(uint8_t*)0x7fff001fed91 = t830;
    *(uint64_t*)0x7fff001fed90 = v7790;

    // 0x141cc3128: adc edi, 0
    *(bytes<0>*)<sym> = t831;

    // 0x141cc312e: cmp r10, r9
    *(bytes<0>*)<sym> = t832;

    // 0x141cc3131: sbb edi, eax
    *(bytes<0>*)<sym> = t833;

    // 0x141cc313b: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fee2f = t834;
    *(uint8_t*)0x7fff001fee2e = t835;
    *(uint8_t*)0x7fff001fee2d = t836;
    *(uint8_t*)0x7fff001fee2c = t837;
    *(uint8_t*)0x7fff001fee2b = t838;
    *(uint8_t*)0x7fff001fee2a = t839;
    *(uint8_t*)0x7fff001fee29 = t840;
    *(uint64_t*)0x7fff001fee28 = v7826;

    // 0x141cc313f: add edi, 0x1b21a2
    *(bytes<0>*)<sym> = t841;

    // 0x141cc3194: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8246;

    // 0x141cc31a8: mov eax, edx
    *(bytes<0>*)<sym> = t820;

    // 0x141cc31aa: and eax, 0x103527
    *(bytes<0>*)<sym> = t842;

    // 0x141cc31af: cmp r9, r8
    *(bytes<0>*)<sym> = t843;

    // 0x141cc31b2: mov r10d, r13d
    *(bytes<0>*)<sym> = t823;

    // 0x141cc31b5: adc r10d, 0
    *(bytes<0>*)<sym> = t844;

    // 0x141cc31bf: cmp r9, rsi
    *(bytes<0>*)<sym> = t845;

    // 0x141cc31c2: sbb r10d, eax
    *(bytes<0>*)<sym> = t846;

    // 0x141cc31c5: add r10d, 0x281a93
    *(bytes<0>*)<sym> = t847;

    // 0x141cc31f8: mov eax, r11d
    *(bytes<0>*)<sym> = t848;

    // 0x141cc31fb: and eax, 0x493d8abb
    *(bytes<0>*)<sym> = t849;

    // 0x141cc3200: add eax, eax
    *(bytes<0>*)<sym> = t850;

    // 0x141cc3202: mov ecx, r11d
    *(bytes<0>*)<sym> = t848;

    // 0x141cc320c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8412;

    // 0x141cc3235: cmp rax, rcx
    *(bytes<0>*)<sym> = t851;

    // 0x141cc3244: mov qword ptr [r13 + rax], r12
    *(uint8_t*)0x7fff001fee2f = t852;
    *(uint8_t*)0x7fff001fee2e = t853;
    *(uint8_t*)0x7fff001fee2d = t854;
    *(uint8_t*)0x7fff001fee2c = t855;
    *(uint8_t*)0x7fff001fee2b = t856;
    *(uint8_t*)0x7fff001fee2a = t857;
    *(uint8_t*)0x7fff001fee29 = t858;
    *(uint64_t*)0x7fff001fee28 = v8002;

    // 0x141cc3249: cmp rcx, r9
    *(bytes<0>*)<sym> = t859;

    // 0x141cc324c: sbb esi, 0
    *(bytes<0>*)<sym> = t860;

    // 0x141cc324f: mov qword ptr [r14 + rax], rdi
    *(uint8_t*)0x7fff001fee2f = t861;
    *(uint8_t*)0x7fff001fee2e = t862;
    *(uint8_t*)0x7fff001fee2d = t863;
    *(uint8_t*)0x7fff001fee2c = t864;
    *(uint8_t*)0x7fff001fee2b = t865;
    *(uint8_t*)0x7fff001fee2a = t866;
    *(uint8_t*)0x7fff001fee29 = t867;
    *(uint64_t*)0x7fff001fee28 = v8179;

    // 0x141cc3260: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t868;
    *(uint8_t*)0x7fff001fedce = t869;
    *(uint8_t*)0x7fff001fedcd = t870;
    *(uint8_t*)0x7fff001fedcc = t871;
    *(uint8_t*)0x7fff001fedcb = t872;
    *(uint8_t*)0x7fff001fedca = t873;
    *(uint8_t*)0x7fff001fedc9 = t874;
    *(uint64_t*)0x7fff001fedc8 = v8540;

    // 0x141cc32f4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v8701;

    // 0x141cc3343: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t875;
    *(uint8_t*)0x7fff001fed4e = t876;
    *(uint8_t*)0x7fff001fed4d = t877;
    *(uint8_t*)0x7fff001fed4c = t878;
    *(uint8_t*)0x7fff001fed4b = t879;
    *(uint8_t*)0x7fff001fed4a = t880;
    *(uint8_t*)0x7fff001fed49 = t881;
    *(uint64_t*)0x7fff001fed48 = v6056;

    // 0x141cc3361: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8822;

    // 0x141cc3373: mov ebx, edx
    *(bytes<0>*)<sym> = t820;

    // 0x141cc3375: and ebx, 0x268ff8
    *(bytes<0>*)<sym> = t882;

    // 0x141cc3381: cmp rsi, r9
    *(bytes<0>*)<sym> = t883;

    // 0x141cc3388: or r11d, ebx
    *(bytes<0>*)<sym> = t884;

    // 0x141cc338b: cmp r9, r8
    *(bytes<0>*)<sym> = t885;

    // 0x141cc3395: adc r8d, 0
    *(bytes<0>*)<sym> = t886;

    // 0x141cc3399: sub r8d, r11d
    *(bytes<0>*)<sym> = t887;

    // 0x141cc339c: add r8d, 0x3347fc
    *(bytes<0>*)<sym> = t888;

    // 0x141cc340d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v9070;

    // 0x141cc341f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xde;
    *(uint8_t*)0x7fff001feda6 = 0xaa;
    *(uint8_t*)0x7fff001feda5 = 0xd7;
    *(uint8_t*)0x7fff001feda4 = 0x6f;
    *(uint8_t*)0x7fff001feda3 = 0xa4;
    *(uint8_t*)0x7fff001feda2 = 0xa3;
    *(uint8_t*)0x7fff001feda1 = 0x26;
    *(uint64_t*)0x7fff001feda0 = v9100;

    // 0x141cc34c0: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xf1;
    *(uint8_t*)0x7fff001fee16 = 0xf6;
    *(uint8_t*)0x7fff001fee15 = 0xbe;
    *(uint8_t*)0x7fff001fee14 = 0x70;
    *(uint8_t*)0x7fff001fee13 = 0x8e;
    *(uint8_t*)0x7fff001fee12 = 0x2;
    *(uint8_t*)0x7fff001fee11 = 0xbd;
    *(uint64_t*)0x7fff001fee10 = v9273;

    // 0x141cc3523: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xe9;
    *(uint8_t*)0x7fff001fedfe = 0x55;
    *(uint8_t*)0x7fff001fedfd = 0x3b;
    *(uint8_t*)0x7fff001fedfc = 0x6f;
    *(uint8_t*)0x7fff001fedfb = 0x5a;
    *(uint8_t*)0x7fff001fedfa = 0x3c;
    *(uint8_t*)0x7fff001fedf9 = 0x14;
    *(uint64_t*)0x7fff001fedf8 = v9384;

    // 0x141cc3599: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t889;
    *(uint8_t*)0x7fff001fed9e = t890;
    *(uint8_t*)0x7fff001fed9d = t891;
    *(uint8_t*)0x7fff001fed9c = t892;
    *(uint8_t*)0x7fff001fed9b = t893;
    *(uint8_t*)0x7fff001fed9a = t894;
    *(uint8_t*)0x7fff001fed99 = t895;
    *(uint64_t*)0x7fff001fed98 = v9519;

    // 0x141cc3607: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x9d;
    *(uint8_t*)0x7fff001fee26 = 0x18;
    *(uint8_t*)0x7fff001fee25 = 0x8b;
    *(uint8_t*)0x7fff001fee24 = 0x7b;
    *(uint8_t*)0x7fff001fee23 = 0xdc;
    *(uint8_t*)0x7fff001fee22 = 0xe4;
    *(uint8_t*)0x7fff001fee21 = 0x7f;
    *(uint64_t*)0x7fff001fee20 = v9664;

    // 0x141cc3647: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc364e: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x141cc3661: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001fee2f = t896;
    *(uint8_t*)0x7fff001fee2e = t897;
    *(uint8_t*)0x7fff001fee2d = t898;
    *(uint8_t*)0x7fff001fee2c = t899;
    *(uint8_t*)0x7fff001fee2b = t900;
    *(uint8_t*)0x7fff001fee2a = t901;
    *(uint8_t*)0x7fff001fee29 = t902;
    *(uint64_t*)0x7fff001fee28 = v8343;

    // 0x141cc3683: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc368e: test ebx, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141cc3699: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x7fff;

    // 0x141cc36a5: cmp dx, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141cc36b3: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001fee2f = t903;
    *(uint8_t*)0x7fff001fee2e = t904;
    *(uint8_t*)0x7fff001fee2d = t905;
    *(uint8_t*)0x7fff001fee2c = t906;
    *(uint8_t*)0x7fff001fee2b = t907;
    *(uint8_t*)0x7fff001fee2a = t908;
    *(uint8_t*)0x7fff001fee29 = t909;
    *(uint64_t*)0x7fff001fee28 = v9950;

    // 0x141cc3735: mov ebx, r9d
    *(bytes<0>*)<sym> = t910;

    // 0x141cc3738: and ebx, 0x1bc08c
    *(bytes<0>*)<sym> = t911;

    // 0x141cc3744: cmp rcx, rdi
    *(bytes<0>*)<sym> = t912;

    // 0x141cc374b: or r8d, ebx
    *(bytes<0>*)<sym> = t913;

    // 0x141cc374e: cmp rdi, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t914;

    // 0x141cc3759: adc edi, 0
    *(bytes<0>*)<sym> = t915;

    // 0x141cc376b: mov qword ptr [rbx + r9], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10176;

    // 0x141cc376f: sub edi, r8d
    *(bytes<0>*)<sym> = t916;

    // 0x141cc3772: add edi, 0x2de046
    *(bytes<0>*)<sym> = t917;

    // 0x141cc381f: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10393;

    // 0x141cc385d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10473;

    // 0x141cc3872: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t918;
    *(uint8_t*)0x7fff001fede6 = t919;
    *(uint8_t*)0x7fff001fede5 = t920;
    *(uint8_t*)0x7fff001fede4 = t921;
    *(uint8_t*)0x7fff001fede3 = t922;
    *(uint8_t*)0x7fff001fede2 = t923;
    *(uint8_t*)0x7fff001fede1 = t924;
    *(uint64_t*)0x7fff001fede0 = v10505;

    // 0x141cc38fd: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t925;
    *(uint8_t*)0x7fff001fedee = t926;
    *(uint8_t*)0x7fff001feded = t927;
    *(uint8_t*)0x7fff001fedec = t928;
    *(uint8_t*)0x7fff001fedeb = t929;
    *(uint8_t*)0x7fff001fedea = t930;
    *(uint8_t*)0x7fff001fede9 = t931;
    *(uint64_t*)0x7fff001fede8 = v10651;

    // 0x141cc392d: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc393b: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x141cc3967: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc3970: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc3986: test eax, 0x3c00001
    *(bytes<0>*)<sym> = 0x3c00001;

    // 0x141cc3992: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x141cc39a0: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0x9d;
    *(uint8_t*)0x7fff001fee46 = 0x18;
    *(uint8_t*)0x7fff001fee45 = 0x8b;
    *(uint8_t*)0x7fff001fee44 = 0x7b;
    *(uint8_t*)0x7fff001fee43 = 0xdc;
    *(uint8_t*)0x7fff001fee42 = 0xe4;
    *(uint8_t*)0x7fff001fee41 = 0x7f;
    *(uint64_t*)0x7fff001fee40 = v10914;

    // 0x141cc39a3: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t932;
    *(uint8_t*)0x7fff001fee4e = t933;
    *(uint8_t*)0x7fff001fee4d = t934;
    *(uint8_t*)0x7fff001fee4c = t935;
    *(uint8_t*)0x7fff001fee4b = t936;
    *(uint8_t*)0x7fff001fee4a = t937;
    *(uint8_t*)0x7fff001fee49 = t938;
    *(uint64_t*)0x7fff001fee48 = v10287;

    // 0x141cc39a7: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t939;
    *(uint8_t*)0x7fff001fee76 = t940;
    *(uint8_t*)0x7fff001fee75 = t941;
    *(uint8_t*)0x7fff001fee74 = t942;
    *(uint8_t*)0x7fff001fee73 = t943;
    *(uint8_t*)0x7fff001fee72 = t944;
    *(uint8_t*)0x7fff001fee71 = t945;
    *(uint64_t*)0x7fff001fee70 = v10423;

    // 0x141cc39af: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t946;
    *(uint8_t*)0x7fff001fee8e = t947;
    *(uint8_t*)0x7fff001fee8d = t948;
    *(uint8_t*)0x7fff001fee8c = t949;
    *(uint8_t*)0x7fff001fee8b = t950;
    *(uint8_t*)0x7fff001fee8a = t951;
    *(uint8_t*)0x7fff001fee89 = t952;
    *(uint64_t*)0x7fff001fee88 = v10949;

    // 0x141cc39b7: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t953;
    *(uint8_t*)0x7fff001fee96 = t954;
    *(uint8_t*)0x7fff001fee95 = t955;
    *(uint8_t*)0x7fff001fee94 = t956;
    *(uint8_t*)0x7fff001fee93 = t957;
    *(uint8_t*)0x7fff001fee92 = t958;
    *(uint8_t*)0x7fff001fee91 = t959;
    *(uint64_t*)0x7fff001fee90 = v10962;

    // 0x141cc3a14: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t960;
    *(uint8_t*)0x7fff001fef2e = t961;
    *(uint8_t*)0x7fff001fef2d = t962;
    *(uint8_t*)0x7fff001fef2c = t963;
    *(uint8_t*)0x7fff001fef2b = t964;
    *(uint8_t*)0x7fff001fef2a = t965;
    *(uint8_t*)0x7fff001fef29 = t966;
    *(uint64_t*)0x7fff001fef28 = v11086;

    // 0x141cc3b86: and r15d, 0x2d15d9
    *(bytes<0>*)<sym> = t967;

    // 0x141cc3b8d: cmp r9, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t968;

    // 0x141cc3b98: adc edi, 0
    *(bytes<0>*)<sym> = t969;

    // 0x141cc3b9e: cmp r9, rdx
    *(bytes<0>*)<sym> = t970;

    // 0x141cc3ba1: sbb edi, r15d
    *(bytes<0>*)<sym> = t971;

    // 0x141cc3ba4: add edi, 0x368aec
    *(bytes<0>*)<sym> = t972;

    // 0x141cc3bfd: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11650;

    // 0x141cc3c0c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t973;
    *(uint8_t*)0x7fff001fef46 = t974;
    *(uint8_t*)0x7fff001fef45 = t975;
    *(uint8_t*)0x7fff001fef44 = t976;
    *(uint8_t*)0x7fff001fef43 = t977;
    *(uint8_t*)0x7fff001fef42 = t978;
    *(uint8_t*)0x7fff001fef41 = t979;
    *(uint64_t*)0x7fff001fef40 = v11671;

    // 0x141cc3c9c: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t980;
    *(uint8_t*)0x7fff001fef66 = t981;
    *(uint8_t*)0x7fff001fef65 = t982;
    *(uint8_t*)0x7fff001fef64 = t983;
    *(uint8_t*)0x7fff001fef63 = t984;
    *(uint8_t*)0x7fff001fef62 = t985;
    *(uint8_t*)0x7fff001fef61 = t986;
    *(uint64_t*)0x7fff001fef60 = v11784;

    // 0x141cc3cbf: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11821;

    // 0x141cc3cdf: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t987;
    *(uint8_t*)0x7fff001fef9e = t988;
    *(uint8_t*)0x7fff001fef9d = t989;
    *(uint8_t*)0x7fff001fef9c = t990;
    *(uint8_t*)0x7fff001fef9b = t556;
    *(uint8_t*)0x7fff001fef9a = t557;
    *(uint8_t*)0x7fff001fef99 = t558;
    *(uint64_t*)0x7fff001fef98 = v11856;

    // 0x141cc3d45: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t991;
    *(uint8_t*)0x7fff001fefb6 = t992;
    *(uint8_t*)0x7fff001fefb5 = t993;
    *(uint8_t*)0x7fff001fefb4 = t994;
    *(uint8_t*)0x7fff001fefb3 = t995;
    *(uint8_t*)0x7fff001fefb2 = t996;
    *(uint8_t*)0x7fff001fefb1 = t997;
    *(uint64_t*)0x7fff001fefb0 = v11972;

    // 0x141cc3dd6: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v12139;

    // 0x1403e1544: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1403e1549;

    // 0x1403e1551: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1403e1555;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t998;
    *(uint8_t*)0x7fff001feff6 = t999;
    *(uint8_t*)0x7fff001feff5 = t1000;
    *(uint8_t*)0x7fff001feff4 = t1001;
    *(uint8_t*)0x7fff001feff3 = t1002;
    *(uint8_t*)0x7fff001feff2 = t1003;
    *(uint8_t*)0x7fff001feff1 = t1004;
    *(uint64_t*)0x7fff001feff0 = v12394;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1005;
    *(uint8_t*)0x7fff001fefee = t1006;
    *(uint8_t*)0x7fff001fefed = t1007;
    *(uint8_t*)0x7fff001fefec = t1008;
    *(uint8_t*)0x7fff001fefeb = t1009;
    *(uint8_t*)0x7fff001fefea = t1010;
    *(uint8_t*)0x7fff001fefe9 = t1011;
    *(uint64_t*)0x7fff001fefe8 = v12402;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1012;
    *(uint8_t*)0x7fff001fefe6 = t1013;
    *(uint8_t*)0x7fff001fefe5 = t1014;
    *(uint8_t*)0x7fff001fefe4 = t1015;
    *(uint8_t*)0x7fff001fefe3 = t556;
    *(uint8_t*)0x7fff001fefe2 = t557;
    *(uint8_t*)0x7fff001fefe1 = t558;
    *(uint64_t*)0x7fff001fefe0 = v12434;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12432;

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
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;
```
