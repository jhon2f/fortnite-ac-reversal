# Devirtualized pseudocode — chain driver_14039a8de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039a8de` |
| seed | `0x10eca931cd1d2ea` |
| insns_emulated | `4657` |
| expected_insns | `4760` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ced30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2136 |
| raw mem_writes | 6572 |
| stmts after lifting | 4182 |
| constant-only writes before fold | 2057 |
| constant-only writes after fold  | 2057 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 1454 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ced32
```

## CSE common sub-expressions

```
    t1 = (v2932 * v2867)
    t2 = (v3017 - 0x1)
    t3 = (v3034 >> 0x22)
    t4 = (v3032 & v3043)
    t5 = (v3015 & v3043)
    t6 = (v3025 & v3043)
    t7 = zext<?>(v3102)
    t8 = zext<?>(v3105)
    t9 = (v3123 + v2963)
   t10 = (v3125 + v3116)
   t11 = (v3103 << 0x22)
   t12 = (v3141 | v3052)
   t13 = zext<?>(v3155)
   t14 = zext<?>(v3163)
   t15 = zext<?>(v3171)
   t16 = (v3133 >> 0x3f)
   t17 = (v3188 ^ v3186)
   t18 = (v3190 * v3186)
   t19 = (v3201 >> 0x3c)
   t20 = (v3210 >> 0x20)
   t21 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t22 = zext<?>(v3226)
   t23 = concat(extract<63:8>(v3227), (extract<7:0>(v3179) & extract<7:0>(v3171)))
   t24 = concat(extract<63:8>(v3227), ((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171)))
   t25 = (v3219 ^ v3197)
   t26 = (v3243 * v3186)
   t27 = (v3256 ^ v3254)
   t28 = (v3258 * v3254)
   t29 = (v3269 >> 0x3c)
   t30 = (v3278 >> 0x20)
   t31 = (v3280 >> (zext<64>(extract<7:0>(v3271)) & 0x3f))
   t32 = (v3287 ^ v3265)
   t33 = (v3294 * v3254)
   t34 = (v3250 ^ v3301)
   t35 = (v3314 ^ v3312)
   t36 = (v3316 * v3312)
   t37 = (v3327 >> 0x3c)
   t38 = (v3336 >> 0x20)
   t39 = (v3338 >> (zext<64>(extract<7:0>(v3329)) & 0x3f))
   t40 = (v3352 ^ v3305)
   t41 = (v3345 ^ v3323)
   t42 = (v3361 * v3312)
   t43 = (v3368 ^ v3301)
   t44 = (v3148 ^ v3379)
   t45 = (v3381 * v3379)
   t46 = (v3392 >> 0x3c)
   t47 = (v3401 >> 0x20)
   t48 = (v3403 >> (zext<64>(extract<7:0>(v3394)) & 0x3f))
   t49 = (v3417 ^ v3372)
   t50 = (v3419 | v3354)
   t51 = (v3410 ^ v3388)
   t52 = (v3433 * v3379)
   t53 = (v3440 ^ v3301)
   t54 = (v3451 ^ v3444)
   t55 = (v3453 | v3426)
   t56 = concat(extract<63:8>(v3460), ((v3465 == 0) ? 0x1 : 0x0))
   t57 = concat(extract<63:8>(v3227), ~(((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171))))
   t58 = concat(extract<63:8>(v3460), (((v3465 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171)))))
   t59 = concat(extract<63:8>(v3179), (extract<7:0>(v3179) & (((v3465 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171))))))
   t60 = concat(extract<63:8>(v3179), ((extract<7:0>(v3179) & (((v3465 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171))))) ^ (((v3465 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171))))))
   t61 = zext<?>(v3513)
   t62 = (v2913 * v3514)
   t63 = (v3481 + v3516)
   t64 = (v3578 - v3532)
   t65 = (v3594 + v3586)
   t66 = (v3532 + v3608)
   t67 = (v3610 + v3604)
   t68 = (v3662 - v3532)
   t69 = (v3670 - v3604)
   t70 = (v3686 + v3678)
   t71 = (v3870 * v3520)
   t72 = (v3889 + v3862)
   t73 = (v3862 - v3901)
   t74 = (v3913 + v3901)
   t75 = (v3957 * v3520)
   t76 = (v3975 + v3983)
   t77 = (v4004 - v4012)
   t78 = (v4024 + v4016)
   t79 = (v3832 - v3608)
   t80 = (v4012 + v3608)
   t81 = (v4034 - v4012)
   t82 = (v4042 + v4052)
   t83 = (v4044 - v4052)
   t84 = (v4076 ^ v4072)
   t85 = (v4078 * v4072)
   t86 = (v4089 >> 0x3c)
   t87 = (v4098 >> 0x20)
   t88 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
   t89 = (v4107 ^ v4085)
   t90 = (v4123 ^ v4121)
   t91 = (v4127 * v4121)
   t92 = (v4138 >> 0x3c)
   t93 = (v4147 >> 0x20)
   t94 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t95 = (v4114 * v4072)
   t96 = (v4156 ^ v4134)
   t97 = (v4167 * v4121)
   t98 = (v4174 ^ v4163)
   t99 = (v4187 ^ v4185)
  t100 = (v4191 * v4185)
  t101 = (v4202 >> 0x3c)
  t102 = (v4211 >> 0x20)
  t103 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
  t104 = (v4227 + v4178)
  t105 = (v4220 ^ v4198)
  t106 = (v4237 * v4185)
  t107 = (v4244 ^ v4163)
  t108 = (v4255 ^ v4248)
  t109 = (v4266 ^ v4264)
  t110 = (v4268 * v4264)
  t111 = (v4279 >> 0x3c)
  t112 = (v4288 >> 0x20)
  t113 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
  t114 = (v4297 ^ v4275)
  t115 = (v4304 * v4264)
  t116 = (v4311 ^ v4163)
  t117 = (v4322 ^ v4315)
  t118 = (v3917 + v2782)
  t119 = (v4331 + 0xffffffffffffff30)
  t120 = -(v3917)
  t121 = (v4324 | v4257)
  t122 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
  t123 = (v4386 ^ v4384)
  t124 = (v4388 * v4384)
  t125 = (v4399 >> 0x3c)
  t126 = (v4408 >> 0x20)
  t127 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
  t128 = (v4417 ^ v4395)
  t129 = (v4424 * v4384)
  t130 = (v4431 ^ v4163)
  t131 = concat(0x0, ((v4457 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v4518)
  t133 = (v4519 * v4229)
  t134 = (v4594 - v4526)
  t135 = (v4596 + 0xe45ad)
  t136 = (v4604 + v4953)
  t137 = (v4959 - v4957)
  t138 = concat(0x0, (0x1 & v3886))
  t139 = zext<?>(v4977)
  t140 = (v4961 * v4978)
  t141 = (v4957 + v4991)
  t142 = (v5019 - v5017)
  t143 = -(v5017)
  t144 = (v5328 - v4957)
  t145 = (v5330 - v4991)
  t146 = (v5338 - v5037)
  t147 = (v5354 + v5346)
  t148 = (v5029 - v5368)
  t149 = (v5420 + v5370)
  t150 = (v5764 - v4957)
  t151 = (v5766 - v4991)
  t152 = (v5774 - v5037)
  t153 = (v5790 - v5673)
  t154 = (v5806 + v5798)
  t155 = (v5816 + v5818)
  t156 = (v4953 + v5820)
  t157 = (v5839 + v4991)
  t158 = (v5847 + v5368)
  t159 = (v5855 + v5673)
  t160 = (v5871 + v5863)
  t161 = (v5976 * v5985)
  t162 = -(v5987)
  t163 = (v6001 + v5987)
  t164 = (v6013 * v5983)
  t165 = (v6019 * v5983)
  t166 = (v6015 - v6005)
  t167 = (v5985 - v6005)
  t168 = (v6021 - v6005)
  t169 = (v6079 + v6105)
  t170 = (v6095 - v6105)
  t171 = (v6202 * v6185)
  t172 = (v6208 * v6187)
  t173 = (v6204 + v6210)
  t174 = (v6214 * v5954)
  t175 = (v6210 - v6222)
  t176 = (v6262 * v6185)
  t177 = (v6264 + v6237)
  t178 = (v6268 - v6247)
  t179 = (v6237 - v6247)
  t180 = concat(extract<63:8>(v6364), (v3512 ^ 0x1))
  t181 = zext<?>(v6374)
  t182 = (v6375 | v6357)
  t183 = (v6357 | v5956)
  t184 = (v6395 * v6406)
  t185 = (v6420 * v6418)
  t186 = (v6418 + v6422)
  t187 = (v6426 + 0x1)
  t188 = -(v6617)
  t189 = (v6633 * v6617)
  t190 = (v6635 - v6627)
  t191 = (v6659 * v6617)
  t192 = (v6651 + v6617)
  t193 = (v6661 - v6651)
  t194 = -(v6651)
  t195 = (v6665 + v6683)
  t196 = (v6667 - v6683)
  t197 = (v6728 * v6377)
  t198 = (v6734 + v6730)
  t199 = (v6736 * v3741)
  t200 = (v6790 * v6570)
  t201 = (v6761 - v6798)
  t202 = (v6821 + v6813)
  t203 = (v6780 + v6798)
  t204 = (v6843 - v6835)
  t205 = (v6845 - v6831)
  t206 = (v6813 - v6878)
  t207 = (v6905 + v6897)
  t208 = (v6940 * v6570)
  t209 = (v6938 - v6948)
  t210 = (v6971 + v6963)
  t211 = (v6963 - v6981)
  t212 = (v7055 + v7047)
  t213 = (v7088 + v7080)
  t214 = (v7149 * v7151)
  t215 = (v7165 * v7161)
  t216 = (v7167 + v7153)
  t217 = (v7179 * v7151)
  t218 = (v7161 * v7147)
  t219 = (v7185 + v7181)
  t220 = (v7362 * v6377)
  t221 = (v7368 + v7364)
  t222 = (v7370 * v3793)
  t223 = (v7492 * v7488)
  t224 = (v7494 - v7498)
  t225 = (v7488 + v7500)
  t226 = (v7508 + 0x1)
  t227 = (v7516 * v4978)
  t228 = (v7523 + v7498)
  t229 = (v7490 + v7527)
  t230 = -(v7527)
  t231 = (v7551 + v7535)
  t232 = (v7574 * v6187)
  t233 = (v7576 + v3834)
  t234 = (v7580 + v6222)
  t235 = (v7588 + v6247)
  t236 = (v7612 + v7604)
  t237 = (v7635 - v6798)
  t238 = (v7643 - v6831)
  t239 = (v7659 - v7667)
  t240 = (v7679 + v7677)
  t241 = (v6835 + v6878)
  t242 = (v7689 + v7667)
  t243 = (v7705 + v7697)
  t244 = (v7738 - v4526)
  t245 = (v7740 - v7748)
  t246 = (v7760 + v7758)
  t247 = (v7774 + v7748)
  t248 = (v7786 + v7776)
  t249 = (v7098 - v7815)
  t250 = (v7825 + v7817)
  t251 = (v7839 + v6948)
  t252 = (v7847 + v6981)
  t253 = (v7863 + v7815)
  t254 = (v7887 + v7879)
  t255 = (v7889 + v5885)
  t256 = (v7959 ^ v7957)
  t257 = concat(0x0, ((v7979 == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, (((~(v8009) & ~(v8013)) == 1) ? 0x1 : 0x0))
  t259 = (v8034 - v7961)
  t260 = (v8050 + v8042)
  t261 = (v8052 * v8015)
  t262 = (v7961 + v7942)
  t263 = (v8064 + v8060)
  t264 = (v8080 ^ v7957)
  t265 = (v8089 + v8082)
  t266 = zext<?>(v8110)
  t267 = concat(extract<63:8>(v8111), (extract<7:0>(v7957) ^ 0xf))
  t268 = concat(extract<63:8>(v8111), ((extract<7:0>(v7957) ^ 0xf) + 0x5c))
  t269 = (v8404 ^ v8113)
  t270 = (v8413 + v8406)
  t271 = (v8415 * v2403)
  t272 = (v8501 & v8440)
  t273 = (v8510 & v8440)
  t274 = (v8499 >> 0x23)
  t275 = zext<?>(v8551)
  t276 = (v8552 << 0x23)
  t277 = (v8560 | v8529)
  t278 = (v8576 ^ v8574)
  t279 = (v8578 * v8574)
  t280 = (v8589 >> 0x3c)
  t281 = (v8598 >> 0x20)
  t282 = (v8600 >> (zext<64>(extract<7:0>(v8591)) & 0x3f))
  t283 = (v8607 ^ v8585)
  t284 = (v8744 * v8574)
  t285 = (v8757 ^ v8755)
  t286 = (v8759 * v8755)
  t287 = (v8770 >> 0x3c)
  t288 = (v8779 >> 0x20)
  t289 = (v8781 >> (zext<64>(extract<7:0>(v8772)) & 0x3f))
  t290 = (v8788 ^ v8766)
  t291 = (v8795 * v8755)
  t292 = (v8751 ^ v8802)
  t293 = (v8815 ^ v8806)
  t294 = (v8826 ^ v8824)
  t295 = (v8839 * v8824)
  t296 = (v8850 >> 0x3c)
  t297 = (v8859 >> 0x20)
  t298 = (v8861 >> (zext<64>(extract<7:0>(v8852)) & 0x3f))
  t299 = (v8868 ^ v8846)
  t300 = (v8875 * v8824)
  t301 = (v8882 ^ v8813)
  t302 = (v8904 ^ v8897)
  t303 = (v8906 | v8817)
  t304 = concat(0x0, ((v8925 == 1) ? 0x1 : 0x0))
  t305 = (v8931 ^ v8929)
  t306 = (v8933 * v8929)
  t307 = (v8944 >> 0x3c)
  t308 = (v8953 >> 0x20)
  t309 = (v8955 >> (zext<64>(extract<7:0>(v8946)) & 0x3f))
  t310 = (v8962 ^ v8940)
  t311 = (v8969 * v8929)
  t312 = (v8976 ^ v8813)
  t313 = concat(0x0, ((v8995 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v9001)
  t315 = (v8483 * v9002)
  t316 = (v9009 + v8491)
  t317 = (v9024 * v9032)
  t318 = (v9038 ^ v7957)
  t319 = (v9535 * v9094)
  t320 = (v9040 + v9546)
  t321 = (v9081 - v9548)
  t322 = (v9564 + v9556)
  t323 = (v9566 + v9542)
  t324 = (v9574 * v9032)
  t325 = (v9582 + v9548)
  t326 = (v9824 ^ v7957)
  t327 = (v9845 - v9826)
  t328 = (v10782 ^ v10784)
  t329 = (v10797 + v10786)
  t330 = (v10805 - v10813)
  t331 = (v10825 + v10817)
  t332 = (v10835 - v9826)
  t333 = (v10843 - v10851)
  t334 = (v10853 + v10813)
  t335 = (v10827 * v10869)
  t336 = (v10861 + v10871)
  t337 = (v9826 + v10883)
  t338 = (v10885 + v10851)
  t339 = (v10875 * v10901)
  t340 = (v10893 + v10903)
  t341 = (v10919 ^ v10784)
  t342 = (v10934 + v10921)
  t343 = (v10950 + v10942)
  t344 = (v10987 & v10996)
  t345 = concat(extract<63:8>(v10998), ((extract<7:0>(v7957) ^ 0xf) + 0x5c))
  t346 = (v10996 >> (zext<64>(((extract<7:0>(v7957) ^ 0xf) + 0x5c)) & 0x3f))
  t347 = (v10960 * v10869)
  t348 = (v11016 + v10964)
  t349 = (v11088 ^ v10928)
  t350 = (v11139 + v11090)
  t351 = (v11386 * v10901)
  t352 = zext<?>(v11883)
  t353 = zext<?>(v11888)
  t354 = zext<?>(v11932)
  t355 = zext<?>(v11935)
  t356 = zext<?>(v11943)
  t357 = (v11924 * v11896)
  t358 = (v11989 - v11967)
  t359 = (v12005 + v11997)
  t360 = zext<?>(v12204)
  t361 = (v12007 * v12205)
  t362 = zext<?>(v12287)
  t363 = concat(extract<63:8>(v12288), 0x0)
  t364 = (v12397 - v11967)
  t365 = (v12405 - v12223)
  t366 = (v12421 + v12413)
  t367 = (v12433 ^ v12431)
  t368 = (v12435 * v12431)
  t369 = (v12446 >> 0x3c)
  t370 = (v12455 >> 0x20)
  t371 = (v12457 >> (zext<64>(extract<7:0>(v12448)) & 0x3f))
  t372 = zext<?>(v12473)
  t373 = (v12464 ^ v12442)
  t374 = (v12481 * v12431)
  t375 = (v12488 ^ v8813)
  t376 = (v12492 - v11720)
  t377 = (v12507 - v11967)
  t378 = (v12530 - v12223)
  t379 = (v12554 + v12546)
  t380 = (v12564 + v8614)
  t381 = (v12566 + v11967)
  t382 = (v12574 + v12223)
  t383 = (v12556 * v12474)
  t384 = (v12590 + v12598)
  t385 = (v12698 | v12205)
  t386 = (v12690 * v12705)
  t387 = -(v12723)
  t388 = (v12743 * v12474)
  t389 = (v12751 + v12727)
  t390 = (v12874 ^ v7957)
  t391 = (v12883 - v12876)
  t392 = (v12916 - v12897)
  t393 = (v12928 + v12920)
  t394 = (v12897 + v13060)
  t395 = (v13056 - v13064)
  t396 = (v13074 + v13066)
  t397 = (v13084 - v12897)
  t398 = (v13086 - v13060)
  t399 = (v13118 + v13116)
  t400 = (v13136 + v13128)
  t401 = (v13146 | v12474)
  t402 = (v13120 * v13148)
  t403 = (v13138 + v13155)
  t404 = (v13195 + v13197)
  t405 = (v13199 + 0xc13d8)
  t406 = (v13197 + v13195)
  t407 = (v13411 - v13415)
  t408 = (v13425 + v13417)
  t409 = (v13448 - v13452)
  t410 = (v13468 + v13460)
  t411 = (v13452 + v13491)
  t412 = (v13487 - v13495)
  t413 = (v13511 + v13503)
  t414 = -(v13533)
  t415 = (v13549 * v13148)
  t416 = (v13541 + v13557)
  t417 = (v13694 * v13687)
  t418 = (v13700 + v13696)
  t419 = (v13702 * v8679)
  t420 = (v13725 ^ v13727)
  t421 = concat(extract<63:8>(v13727), ~(extract<7:0>(v13727)))
  t422 = zext<?>(v13739)
  t423 = zext<?>(v13742)
  t424 = (v13750 | v13752)
  t425 = (v13754 | v13743)
  t426 = (v13780 | v13787)
  t427 = (v13819 - v13821)
  t428 = (v13846 - v13850)
  t429 = (v13866 + v13858)
  t430 = (v13850 + v13891)
  t431 = (v13885 - v13895)
  t432 = (v13907 + v13899)
  t433 = -(v13929)
  t434 = (v13937 * v12705)
  t435 = (v13729 - v13897)
  t436 = (v13949 - v13891)
  t437 = (v13965 - v13945)
  t438 = (v13981 + v13973)
  t439 = (v13991 + v13945)
  t440 = (v13983 * v13752)
  t441 = (v13999 + v14007)
  t442 = (v14030 - v14032)
  t443 = (v14048 - v14044)
  t444 = (v14050 * v14058)
  t445 = (v14044 + v14060)
  t446 = (v14066 - v14064)
  t447 = (v14068 - v14032)
  t448 = (v12380 - v14064)
  t449 = (v14076 * v13787)
  t450 = (v14084 - v14092)
  t451 = (v14104 + v14096)
  t452 = (v14044 + v14032)
  t453 = (v14114 + v14060)
  t454 = (v14122 + v14092)
  t455 = (v14138 + v14130)
  t456 = (v14199 + v14032)
  t457 = (v14285 + v14277)
  t458 = (v14261 * v13787)
  t459 = (v14287 + v14295)
  t460 = (v14326 * v14058)
  t461 = (v14322 - v14334)
  t462 = (v14338 + v14344)
  t463 = (v14352 * v13787)
  t464 = (v14344 - v14360)
  t465 = (v14372 + v14364)
  t466 = (v14394 + v14386)
  t467 = (v14396 * v12474)
  t468 = (v14408 + v14410)
  t469 = (v14412 + 0xc13d8)
  t470 = (v14334 + v14340)
  t471 = (v14428 + v14360)
  t472 = (v14444 + v14404)
  t473 = (v14460 + v14452)
  t474 = (v14462 + v14420)
  t475 = (v14632 * v14630)
  t476 = (v14638 >> 0x20)
  t477 = (v14647 >> 0x3c)
  t478 = (v14640 >> (zext<64>(extract<7:0>(v14649)) & 0x3f))
  t479 = (v14656 ^ v14634)
  t480 = (v14663 * v14630)
  t481 = (v14670 ^ v14628)
  t482 = (v14681 * v14674)
  t483 = (v14687 ^ v14628)
  t484 = (v14689 ^ v14683)
  t485 = (v14703 * v14674)
  t486 = (v14709 ^ v14705)
  t487 = (v14718 * v14674)
  t488 = (v14724 - v14720)
  t489 = extract<63:56>(v2048)
  t490 = extract<55:48>(v2048)
  t491 = extract<47:40>(v2048)
  t492 = extract<39:32>(v2048)
  t493 = extract<31:24>(v2048)
  t494 = extract<23:16>(v2048)
  t495 = extract<15:8>(v2048)
  t496 = extract<63:56>(v2050)
  t497 = extract<55:48>(v2050)
  t498 = extract<47:40>(v2050)
  t499 = extract<39:32>(v2050)
  t500 = extract<31:24>(v2050)
  t501 = extract<23:16>(v2050)
  t502 = extract<15:8>(v2050)
  t503 = extract<63:56>(v2054)
  t504 = extract<55:48>(v2054)
  t505 = extract<47:40>(v2054)
  t506 = extract<39:32>(v2054)
  t507 = extract<31:24>(v2054)
  t508 = extract<23:16>(v2054)
  t509 = extract<15:8>(v2054)
  t510 = extract<63:56>(v2058)
  t511 = extract<55:48>(v2058)
  t512 = extract<47:40>(v2058)
  t513 = extract<39:32>(v2058)
  t514 = extract<31:24>(v2058)
  t515 = extract<23:16>(v2058)
  t516 = extract<15:8>(v2058)
  t517 = extract<63:56>(v2056)
  t518 = extract<55:48>(v2056)
  t519 = extract<47:40>(v2056)
  t520 = extract<39:32>(v2056)
  t521 = extract<31:24>(v2056)
  t522 = extract<23:16>(v2056)
  t523 = extract<15:8>(v2056)
  t524 = extract<63:56>(v2051)
  t525 = extract<55:48>(v2051)
  t526 = extract<47:40>(v2051)
  t527 = extract<39:32>(v2051)
  t528 = extract<31:24>(v2051)
  t529 = extract<23:16>(v2051)
  t530 = extract<15:8>(v2051)
  t531 = extract<63:56>(v2053)
  t532 = extract<55:48>(v2053)
  t533 = extract<47:40>(v2053)
  t534 = extract<39:32>(v2053)
  t535 = extract<31:24>(v2053)
  t536 = extract<23:16>(v2053)
  t537 = extract<15:8>(v2053)
  t538 = extract<63:56>(v2055)
  t539 = extract<55:48>(v2055)
  t540 = extract<47:40>(v2055)
  t541 = extract<39:32>(v2055)
  t542 = extract<31:24>(v2055)
  t543 = extract<23:16>(v2055)
  t544 = extract<15:8>(v2055)
  t545 = extract<63:56>(v2057)
  t546 = extract<55:48>(v2057)
  t547 = extract<47:40>(v2057)
  t548 = extract<39:32>(v2057)
  t549 = extract<31:24>(v2057)
  t550 = extract<23:16>(v2057)
  t551 = extract<15:8>(v2057)
  t552 = extract<63:56>(v2403)
  t553 = extract<55:48>(v2403)
  t554 = extract<47:40>(v2403)
  t555 = extract<39:32>(v2403)
  t556 = extract<31:24>(v2403)
  t557 = extract<23:16>(v2403)
  t558 = extract<15:8>(v2403)
  t559 = extract<63:56>(v2059)
  t560 = extract<55:48>(v2059)
  t561 = extract<47:40>(v2059)
  t562 = extract<39:32>(v2059)
  t563 = extract<31:24>(v2059)
  t564 = extract<23:16>(v2059)
  t565 = extract<15:8>(v2059)
  t566 = extract<63:56>(v2049)
  t567 = extract<55:48>(v2049)
  t568 = extract<47:40>(v2049)
  t569 = extract<39:32>(v2049)
  t570 = extract<31:24>(v2049)
  t571 = extract<23:16>(v2049)
  t572 = extract<15:8>(v2049)
  t573 = extract<63:56>(v2867)
  t574 = extract<55:48>(v2867)
  t575 = extract<47:40>(v2867)
  t576 = extract<39:32>(v2867)
  t577 = extract<31:24>(v2867)
  t578 = extract<23:16>(v2867)
  t579 = extract<15:8>(v2867)
  t580 = (v3087 - v3052)
  t581 = extract<31:0>(v3036)
  t582 = (extract<31:0>(v3036) + zext<?>(v3096))
  t583 = (v3105 - 0x1)
  t584 = (v3155 >> 0x1d)
  t585 = (v3163 & 0x1)
  t586 = extract<31:0>(v3179)
  t587 = ((extract<7:0>(v3179) & (((v3465 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171))))) ^ (((v3465 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3179) & extract<7:0>(v3171)) ^ extract<7:0>(v3171)))))
  t588 = zext<?>(v3512)
  t589 = extract<63:56>(v3715)
  t590 = extract<55:48>(v3715)
  t591 = extract<47:40>(v3715)
  t592 = extract<39:32>(v3715)
  t593 = extract<31:24>(v3715)
  t594 = extract<23:16>(v3715)
  t595 = extract<15:8>(v3715)
  t596 = extract<63:56>(v3728)
  t597 = extract<55:48>(v3728)
  t598 = extract<47:40>(v3728)
  t599 = extract<39:32>(v3728)
  t600 = extract<31:24>(v3728)
  t601 = extract<23:16>(v3728)
  t602 = extract<15:8>(v3728)
  t603 = extract<63:56>(v3754)
  t604 = extract<55:48>(v3754)
  t605 = extract<47:40>(v3754)
  t606 = extract<39:32>(v3754)
  t607 = extract<31:24>(v3754)
  t608 = extract<23:16>(v3754)
  t609 = extract<15:8>(v3754)
  t610 = extract<63:56>(v3780)
  t611 = extract<55:48>(v3780)
  t612 = extract<47:40>(v3780)
  t613 = extract<39:32>(v3780)
  t614 = extract<31:24>(v3780)
  t615 = extract<23:16>(v3780)
  t616 = extract<15:8>(v3780)
  t617 = extract<63:56>(v3793)
  t618 = extract<55:48>(v3793)
  t619 = extract<47:40>(v3793)
  t620 = extract<39:32>(v3793)
  t621 = extract<31:24>(v3793)
  t622 = extract<23:16>(v3793)
  t623 = extract<15:8>(v3793)
  t624 = extract<63:56>(v3806)
  t625 = extract<55:48>(v3806)
  t626 = extract<47:40>(v3806)
  t627 = extract<39:32>(v3806)
  t628 = extract<31:24>(v3806)
  t629 = extract<23:16>(v3806)
  t630 = extract<15:8>(v3806)
  t631 = extract<63:56>(v3819)
  t632 = extract<55:48>(v3819)
  t633 = extract<47:40>(v3819)
  t634 = extract<39:32>(v3819)
  t635 = extract<31:24>(v3819)
  t636 = extract<23:16>(v3819)
  t637 = extract<15:8>(v3819)
  t638 = extract<63:56>(v3834)
  t639 = extract<55:48>(v3834)
  t640 = extract<47:40>(v3834)
  t641 = extract<39:32>(v3834)
  t642 = extract<31:24>(v3834)
  t643 = extract<23:16>(v3834)
  t644 = extract<15:8>(v3834)
  t645 = extract<63:56>(v3520)
  t646 = extract<55:48>(v3520)
  t647 = extract<47:40>(v3520)
  t648 = extract<39:32>(v3520)
  t649 = extract<31:24>(v3513)
  t650 = extract<23:16>(v3513)
  t651 = extract<15:8>(v3513)
  t652 = (v4435 - v4442)
  t653 = (extract<31:0>(v4474) & extract<31:0>(v4382))
  t654 = extract<63:56>(v4526)
  t655 = extract<55:48>(v4526)
  t656 = extract<47:40>(v4526)
  t657 = extract<39:32>(v4526)
  t658 = extract<31:24>(v4526)
  t659 = extract<23:16>(v4526)
  t660 = extract<15:8>(v4526)
  t661 = (0x1 & v3886)
  t662 = zext<?>(v4976)
  t663 = extract<63:56>(v4978)
  t664 = extract<55:48>(v4978)
  t665 = extract<47:40>(v4978)
  t666 = extract<39:32>(v4978)
  t667 = extract<31:24>(v4977)
  t668 = extract<23:16>(v4977)
  t669 = extract<15:8>(v4977)
  t670 = extract<63:56>(v5820)
  t671 = extract<55:48>(v5820)
  t672 = extract<47:40>(v5820)
  t673 = extract<39:32>(v5820)
  t674 = extract<31:24>(v5820)
  t675 = extract<23:16>(v5820)
  t676 = extract<15:8>(v5820)
  t677 = extract<63:56>(v5885)
  t678 = extract<55:48>(v5885)
  t679 = extract<47:40>(v5885)
  t680 = extract<39:32>(v5885)
  t681 = extract<31:24>(v5885)
  t682 = extract<23:16>(v5885)
  t683 = extract<15:8>(v5885)
  t684 = extract<63:56>(v5956)
  t685 = extract<55:48>(v5956)
  t686 = extract<47:40>(v5956)
  t687 = extract<39:32>(v5956)
  t688 = extract<63:56>(v5893)
  t689 = extract<55:48>(v5893)
  t690 = extract<47:40>(v5893)
  t691 = extract<39:32>(v5893)
  t692 = extract<31:24>(v5893)
  t693 = extract<23:16>(v5893)
  t694 = extract<15:8>(v5893)
  t695 = extract<63:56>(v6140)
  t696 = extract<55:48>(v6140)
  t697 = extract<47:40>(v6140)
  t698 = extract<39:32>(v6140)
  t699 = extract<31:24>(v6140)
  t700 = extract<23:16>(v6140)
  t701 = extract<15:8>(v6140)
  t702 = extract<63:56>(v6187)
  t703 = extract<55:48>(v6187)
  t704 = extract<47:40>(v6187)
  t705 = extract<39:32>(v6187)
  t706 = extract<31:24>(v6187)
  t707 = extract<23:16>(v6187)
  t708 = extract<15:8>(v6187)
  t709 = extract<63:56>(v6222)
  t710 = extract<55:48>(v6222)
  t711 = extract<47:40>(v6222)
  t712 = extract<39:32>(v6222)
  t713 = extract<31:24>(v6222)
  t714 = extract<23:16>(v6222)
  t715 = extract<15:8>(v6222)
  t716 = extract<63:56>(v6247)
  t717 = extract<55:48>(v6247)
  t718 = extract<47:40>(v6247)
  t719 = extract<39:32>(v6247)
  t720 = extract<31:24>(v6247)
  t721 = extract<23:16>(v6247)
  t722 = extract<15:8>(v6247)
  t723 = extract<63:56>(v6315)
  t724 = extract<55:48>(v6315)
  t725 = extract<47:40>(v6315)
  t726 = extract<39:32>(v6315)
  t727 = extract<31:24>(v6315)
  t728 = extract<23:16>(v6315)
  t729 = extract<15:8>(v6315)
  t730 = (v3512 ^ 0x1)
  t731 = zext<?>(v6373)
  t732 = extract<63:56>(v6377)
  t733 = extract<55:48>(v6377)
  t734 = extract<47:40>(v6377)
  t735 = extract<39:32>(v6377)
  t736 = extract<31:24>(v6377)
  t737 = extract<23:16>(v6377)
  t738 = extract<15:8>(v6377)
  t739 = extract<63:56>(v6441)
  t740 = extract<55:48>(v6441)
  t741 = extract<47:40>(v6441)
  t742 = extract<39:32>(v6441)
  t743 = extract<31:24>(v6441)
  t744 = extract<23:16>(v6441)
  t745 = extract<15:8>(v6441)
  t746 = extract<63:56>(v6460)
  t747 = extract<55:48>(v6460)
  t748 = extract<47:40>(v6460)
  t749 = extract<39:32>(v6460)
  t750 = extract<31:24>(v6460)
  t751 = extract<23:16>(v6460)
  t752 = extract<15:8>(v6460)
  t753 = extract<63:56>(v6707)
  t754 = extract<55:48>(v6707)
  t755 = extract<47:40>(v6707)
  t756 = extract<39:32>(v6707)
  t757 = extract<31:24>(v6707)
  t758 = extract<23:16>(v6707)
  t759 = extract<15:8>(v6707)
  t760 = extract<63:56>(v6744)
  t761 = extract<55:48>(v6744)
  t762 = extract<47:40>(v6744)
  t763 = extract<39:32>(v6744)
  t764 = extract<31:24>(v6744)
  t765 = extract<23:16>(v6744)
  t766 = extract<15:8>(v6744)
  t767 = extract<63:56>(v6798)
  t768 = extract<55:48>(v6798)
  t769 = extract<47:40>(v6798)
  t770 = extract<39:32>(v6798)
  t771 = extract<31:24>(v6798)
  t772 = extract<23:16>(v6798)
  t773 = extract<15:8>(v6798)
  t774 = extract<63:56>(v6878)
  t775 = extract<55:48>(v6878)
  t776 = extract<47:40>(v6878)
  t777 = extract<39:32>(v6878)
  t778 = extract<31:24>(v6878)
  t779 = extract<23:16>(v6878)
  t780 = extract<15:8>(v6878)
  t781 = extract<63:56>(v6948)
  t782 = extract<55:48>(v6948)
  t783 = extract<47:40>(v6948)
  t784 = extract<39:32>(v6948)
  t785 = extract<31:24>(v6948)
  t786 = extract<23:16>(v6948)
  t787 = extract<15:8>(v6948)
  t788 = extract<63:56>(v6981)
  t789 = extract<55:48>(v6981)
  t790 = extract<47:40>(v6981)
  t791 = extract<39:32>(v6981)
  t792 = extract<31:24>(v6981)
  t793 = extract<23:16>(v6981)
  t794 = extract<15:8>(v6981)
  t795 = extract<63:56>(v7032)
  t796 = extract<55:48>(v7032)
  t797 = extract<47:40>(v7032)
  t798 = extract<39:32>(v7032)
  t799 = extract<31:24>(v7032)
  t800 = extract<23:16>(v7032)
  t801 = extract<15:8>(v7032)
  t802 = extract<63:56>(v7100)
  t803 = extract<55:48>(v7100)
  t804 = extract<47:40>(v7100)
  t805 = extract<39:32>(v7100)
  t806 = extract<31:24>(v7100)
  t807 = extract<23:16>(v7100)
  t808 = extract<15:8>(v7100)
  t809 = extract<63:56>(v7203)
  t810 = extract<55:48>(v7203)
  t811 = extract<47:40>(v7203)
  t812 = extract<39:32>(v7203)
  t813 = extract<31:24>(v7203)
  t814 = extract<23:16>(v7203)
  t815 = extract<15:8>(v7203)
  t816 = extract<63:56>(v7262)
  t817 = extract<55:48>(v7262)
  t818 = extract<47:40>(v7262)
  t819 = extract<39:32>(v7262)
  t820 = extract<31:24>(v7262)
  t821 = extract<23:16>(v7262)
  t822 = extract<15:8>(v7262)
  t823 = extract<63:56>(v7378)
  t824 = extract<55:48>(v7378)
  t825 = extract<47:40>(v7378)
  t826 = extract<39:32>(v7378)
  t827 = extract<31:24>(v7378)
  t828 = extract<23:16>(v7378)
  t829 = extract<15:8>(v7378)
  t830 = extract<63:56>(v7555)
  t831 = extract<55:48>(v7555)
  t832 = extract<47:40>(v7555)
  t833 = extract<39:32>(v7555)
  t834 = extract<31:24>(v7555)
  t835 = extract<23:16>(v7555)
  t836 = extract<15:8>(v7555)
  t837 = extract<63:56>(v7614)
  t838 = extract<55:48>(v7614)
  t839 = extract<47:40>(v7614)
  t840 = extract<39:32>(v7614)
  t841 = extract<31:24>(v7614)
  t842 = extract<23:16>(v7614)
  t843 = extract<15:8>(v7614)
  t844 = extract<63:56>(v7719)
  t845 = extract<55:48>(v7719)
  t846 = extract<47:40>(v7719)
  t847 = extract<39:32>(v7719)
  t848 = extract<31:24>(v7719)
  t849 = extract<23:16>(v7719)
  t850 = extract<15:8>(v7719)
  t851 = extract<63:56>(v7796)
  t852 = extract<55:48>(v7796)
  t853 = extract<47:40>(v7796)
  t854 = extract<39:32>(v7796)
  t855 = extract<31:24>(v7796)
  t856 = extract<23:16>(v7796)
  t857 = extract<15:8>(v7796)
  t858 = extract<63:56>(v7915)
  t859 = extract<55:48>(v7915)
  t860 = extract<47:40>(v7915)
  t861 = extract<39:32>(v7915)
  t862 = extract<31:24>(v7915)
  t863 = extract<23:16>(v7915)
  t864 = extract<15:8>(v7915)
  t865 = (v7957 - v7968)
  t866 = (v7957 - v7998)
  t867 = extract<63:56>(v8091)
  t868 = extract<55:48>(v8091)
  t869 = extract<47:40>(v8091)
  t870 = extract<39:32>(v8091)
  t871 = extract<31:24>(v8091)
  t872 = extract<23:16>(v8091)
  t873 = extract<15:8>(v8091)
  t874 = extract<31:0>(v7957)
  t875 = extract<63:56>(v7957)
  t876 = extract<55:48>(v7957)
  t877 = extract<47:40>(v7957)
  t878 = extract<39:32>(v7957)
  t879 = extract<31:24>(v7957)
  t880 = extract<23:16>(v7957)
  t881 = extract<15:8>(v7957)
  t882 = extract<31:0>(v8536)
  t883 = extract<63:56>(v8614)
  t884 = extract<55:48>(v8614)
  t885 = extract<47:40>(v8614)
  t886 = extract<39:32>(v8614)
  t887 = extract<31:24>(v8614)
  t888 = extract<23:16>(v8614)
  t889 = extract<15:8>(v8614)
  t890 = extract<63:56>(v8627)
  t891 = extract<55:48>(v8627)
  t892 = extract<47:40>(v8627)
  t893 = extract<39:32>(v8627)
  t894 = extract<31:24>(v8627)
  t895 = extract<23:16>(v8627)
  t896 = extract<15:8>(v8627)
  t897 = extract<63:56>(v8640)
  t898 = extract<55:48>(v8640)
  t899 = extract<47:40>(v8640)
  t900 = extract<39:32>(v8640)
  t901 = extract<31:24>(v8640)
  t902 = extract<23:16>(v8640)
  t903 = extract<15:8>(v8640)
  t904 = extract<63:56>(v8653)
  t905 = extract<55:48>(v8653)
  t906 = extract<47:40>(v8653)
  t907 = extract<39:32>(v8653)
  t908 = extract<31:24>(v8653)
  t909 = extract<23:16>(v8653)
  t910 = extract<15:8>(v8653)
  t911 = extract<63:56>(v8666)
  t912 = extract<55:48>(v8666)
  t913 = extract<47:40>(v8666)
  t914 = extract<39:32>(v8666)
  t915 = extract<31:24>(v8666)
  t916 = extract<23:16>(v8666)
  t917 = extract<15:8>(v8666)
  t918 = extract<63:56>(v8718)
  t919 = extract<55:48>(v8718)
  t920 = extract<47:40>(v8718)
  t921 = extract<39:32>(v8718)
  t922 = extract<31:24>(v8718)
  t923 = extract<23:16>(v8718)
  t924 = extract<15:8>(v8718)
  t925 = extract<63:56>(v8567)
  t926 = extract<55:48>(v8567)
  t927 = extract<47:40>(v8567)
  t928 = extract<39:32>(v8567)
  t929 = extract<31:24>(v8567)
  t930 = extract<23:16>(v8567)
  t931 = extract<15:8>(v8567)
  t932 = extract<63:56>(v8813)
  t933 = extract<55:48>(v8813)
  t934 = extract<47:40>(v8813)
  t935 = extract<39:32>(v8813)
  t936 = extract<31:24>(v8813)
  t937 = extract<23:16>(v8813)
  t938 = extract<15:8>(v8813)
  t939 = (v8980 - v8987)
  t940 = (extract<31:0>(v8999) & extract<31:0>(v8927))
  t941 = extract<63:56>(v9002)
  t942 = extract<55:48>(v9002)
  t943 = extract<47:40>(v9002)
  t944 = extract<39:32>(v9002)
  t945 = extract<31:24>(v9001)
  t946 = extract<23:16>(v9001)
  t947 = extract<15:8>(v9001)
  t948 = extract<63:56>(v10323)
  t949 = extract<55:48>(v10323)
  t950 = extract<47:40>(v10323)
  t951 = extract<39:32>(v10323)
  t952 = extract<31:24>(v10323)
  t953 = extract<23:16>(v10323)
  t954 = extract<15:8>(v10323)
  t955 = extract<63:56>(v11020)
  t956 = extract<55:48>(v11020)
  t957 = extract<47:40>(v11020)
  t958 = extract<39:32>(v11020)
  t959 = extract<31:24>(v11020)
  t960 = extract<23:16>(v11020)
  t961 = extract<15:8>(v11020)
  t962 = extract<63:56>(v11147)
  t963 = extract<55:48>(v11147)
  t964 = extract<47:40>(v11147)
  t965 = extract<39:32>(v11147)
  t966 = extract<31:24>(v11147)
  t967 = extract<23:16>(v11147)
  t968 = extract<15:8>(v11147)
  t969 = extract<63:56>(v11388)
  t970 = extract<55:48>(v11388)
  t971 = extract<47:40>(v11388)
  t972 = extract<39:32>(v11388)
  t973 = extract<31:24>(v11388)
  t974 = extract<23:16>(v11388)
  t975 = extract<15:8>(v11388)
  t976 = extract<31:0>(v10928)
  t977 = (v11883 & extract<31:0>(v11886))
  t978 = extract<63:56>(v11889)
  t979 = extract<55:48>(v11889)
  t980 = extract<47:40>(v11889)
  t981 = extract<39:32>(v11889)
  t982 = extract<31:24>(v11888)
  t983 = extract<23:16>(v11888)
  t984 = extract<15:8>(v11888)
  t985 = (v11932 ^ 0xd)
  t986 = (v11935 + 0xf464368b)
  t987 = (0x1 & extract<31:0>(v11886))
  t988 = extract<63:56>(v12205)
  t989 = extract<55:48>(v12205)
  t990 = extract<47:40>(v12205)
  t991 = extract<39:32>(v12205)
  t992 = extract<31:24>(v12204)
  t993 = extract<23:16>(v12204)
  t994 = extract<15:8>(v12204)
  t995 = extract<31:0>(v11886)
  t996 = (v9001 & extract<31:0>(v11886))
  t997 = extract<63:56>(v12474)
  t998 = extract<55:48>(v12474)
  t999 = extract<47:40>(v12474)
  t1000 = extract<39:32>(v12474)
  t1001 = extract<31:24>(v12473)
  t1002 = extract<23:16>(v12473)
  t1003 = extract<15:8>(v12473)
  t1004 = extract<63:56>(v12613)
  t1005 = extract<55:48>(v12613)
  t1006 = extract<47:40>(v12613)
  t1007 = extract<39:32>(v12613)
  t1008 = extract<31:24>(v12613)
  t1009 = extract<23:16>(v12613)
  t1010 = extract<15:8>(v12613)
  t1011 = extract<63:56>(v12705)
  t1012 = extract<55:48>(v12705)
  t1013 = extract<47:40>(v12705)
  t1014 = extract<39:32>(v12705)
  t1015 = extract<31:24>(v12705)
  t1016 = extract<23:16>(v12705)
  t1017 = extract<15:8>(v12705)
  t1018 = extract<63:56>(v13201)
  t1019 = extract<55:48>(v13201)
  t1020 = extract<47:40>(v13201)
  t1021 = extract<39:32>(v13201)
  t1022 = extract<31:24>(v13201)
  t1023 = extract<23:16>(v13201)
  t1024 = extract<15:8>(v13201)
  t1025 = extract<63:56>(v13220)
  t1026 = extract<55:48>(v13220)
  t1027 = extract<47:40>(v13220)
  t1028 = extract<39:32>(v13220)
  t1029 = extract<31:24>(v13220)
  t1030 = extract<23:16>(v13220)
  t1031 = extract<15:8>(v13220)
  t1032 = extract<63:56>(v13266)
  t1033 = extract<55:48>(v13266)
  t1034 = extract<47:40>(v13266)
  t1035 = extract<39:32>(v13266)
  t1036 = extract<31:24>(v13266)
  t1037 = extract<23:16>(v13266)
  t1038 = extract<15:8>(v13266)
  t1039 = extract<63:56>(v13630)
  t1040 = extract<55:48>(v13630)
  t1041 = extract<47:40>(v13630)
  t1042 = extract<39:32>(v13630)
  t1043 = extract<31:24>(v13630)
  t1044 = extract<23:16>(v13630)
  t1045 = extract<15:8>(v13630)
  t1046 = extract<63:56>(v12797)
  t1047 = extract<55:48>(v12797)
  t1048 = extract<47:40>(v12797)
  t1049 = extract<39:32>(v12797)
  t1050 = extract<31:24>(v12797)
  t1051 = extract<23:16>(v12797)
  t1052 = extract<15:8>(v12797)
  t1053 = extract<63:56>(v13159)
  t1054 = extract<55:48>(v13159)
  t1055 = extract<47:40>(v13159)
  t1056 = extract<39:32>(v13159)
  t1057 = extract<31:24>(v13159)
  t1058 = extract<23:16>(v13159)
  t1059 = extract<15:8>(v13159)
  t1060 = extract<63:56>(v13561)
  t1061 = extract<55:48>(v13561)
  t1062 = extract<47:40>(v13561)
  t1063 = extract<39:32>(v13561)
  t1064 = extract<31:24>(v13561)
  t1065 = extract<23:16>(v13561)
  t1066 = extract<15:8>(v13561)
  t1067 = extract<63:56>(v13710)
  t1068 = extract<55:48>(v13710)
  t1069 = extract<47:40>(v13710)
  t1070 = extract<39:32>(v13710)
  t1071 = extract<31:24>(v13710)
  t1072 = extract<23:16>(v13710)
  t1073 = extract<15:8>(v13710)
  t1074 = ~(extract<7:0>(v13727))
  t1075 = zext<?>(v13738)
  t1076 = (v13739 & 0x1)
  t1077 = extract<63:56>(v14011)
  t1078 = extract<55:48>(v14011)
  t1079 = extract<47:40>(v14011)
  t1080 = extract<39:32>(v14011)
  t1081 = extract<31:24>(v14011)
  t1082 = extract<23:16>(v14011)
  t1083 = extract<15:8>(v14011)
  t1084 = extract<63:56>(v14154)
  t1085 = extract<55:48>(v14154)
  t1086 = extract<47:40>(v14154)
  t1087 = extract<39:32>(v14154)
  t1088 = extract<31:24>(v14154)
  t1089 = extract<23:16>(v14154)
  t1090 = extract<15:8>(v14154)
  t1091 = extract<63:56>(v14299)
  t1092 = extract<55:48>(v14299)
  t1093 = extract<47:40>(v14299)
  t1094 = extract<39:32>(v14299)
  t1095 = extract<31:24>(v14299)
  t1096 = extract<23:16>(v14299)
  t1097 = extract<15:8>(v14299)
  t1098 = extract<63:56>(v14524)
  t1099 = extract<55:48>(v14524)
  t1100 = extract<47:40>(v14524)
  t1101 = extract<39:32>(v14524)
  t1102 = extract<31:24>(v14524)
  t1103 = extract<23:16>(v14524)
  t1104 = extract<15:8>(v14524)
  t1105 = extract<63:56>(v14556)
  t1106 = extract<55:48>(v14556)
  t1107 = extract<47:40>(v14556)
  t1108 = extract<39:32>(v14556)
  t1109 = extract<31:24>(v14556)
  t1110 = extract<23:16>(v14556)
  t1111 = extract<15:8>(v14556)
  t1112 = extract<63:56>(v14554)
  t1113 = extract<55:48>(v14554)
  t1114 = extract<47:40>(v14554)
  t1115 = extract<39:32>(v14554)
  t1116 = extract<31:24>(v14554)
  t1117 = extract<23:16>(v14554)
  t1118 = extract<15:8>(v14554)
  t1119 = extract<7:0>(v14720)
  t1120 = (0x2 * extract<7:0>(v14720))
  t1121 = (0x3 * extract<7:0>(v14720))
  t1122 = (0x4 * extract<7:0>(v14720))
  t1123 = (0x5 * extract<7:0>(v14720))
  t1124 = (0x6 * extract<7:0>(v14720))
  t1125 = (0x7 * extract<7:0>(v14720))
  t1126 = (0x8 * extract<7:0>(v14720))
  t1127 = (0x9 * extract<7:0>(v14720))
  t1128 = (0xa * extract<7:0>(v14720))
  t1129 = (0xb * extract<7:0>(v14720))
  t1130 = (0xc * extract<7:0>(v14720))
  t1131 = (0xd * extract<7:0>(v14720))
  t1132 = (0xe * extract<7:0>(v14720))
  t1133 = (0xf * extract<7:0>(v14720))
  t1134 = (0x10 * extract<7:0>(v14720))
  t1135 = (0x11 * extract<7:0>(v14720))
  t1136 = (0x12 * extract<7:0>(v14720))
  t1137 = (0x13 * extract<7:0>(v14720))
  t1138 = (0x14 * extract<7:0>(v14720))
  t1139 = (0x15 * extract<7:0>(v14720))
  t1140 = (0x16 * extract<7:0>(v14720))
  t1141 = (0x17 * extract<7:0>(v14720))
  t1142 = (0x18 * extract<7:0>(v14720))
  t1143 = (0x19 * extract<7:0>(v14720))
  t1144 = (0x1a * extract<7:0>(v14720))
  t1145 = (0x1b * extract<7:0>(v14720))
  t1146 = (0x1c * extract<7:0>(v14720))
  t1147 = (0x1d * extract<7:0>(v14720))
  t1148 = (0x1e * extract<7:0>(v14720))
  t1149 = (0x1f * extract<7:0>(v14720))
  t1150 = (0x20 * extract<7:0>(v14720))
  t1151 = (0x21 * extract<7:0>(v14720))
  t1152 = (0x22 * extract<7:0>(v14720))
  t1153 = (0x23 * extract<7:0>(v14720))
  t1154 = (0x24 * extract<7:0>(v14720))
  t1155 = (0x25 * extract<7:0>(v14720))
  t1156 = (0x26 * extract<7:0>(v14720))
  t1157 = (0x27 * extract<7:0>(v14720))
  t1158 = (0x28 * extract<7:0>(v14720))
  t1159 = (0x29 * extract<7:0>(v14720))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bba25f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141774c1e: mov rbp, rsp
    rbp = v2770;

    // 0x141774c28: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141774c37: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141774c6e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141774c91: mov rax, r11
    rax = v2880;

    // 0x141774ccc: imul rbx, rcx
    rbx = t1;

    // 0x141774cd0: mov rdx, rcx
    rdx = v2867;

    // 0x141774cda: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141774d00: lea rcx, [rbx + rax]
    rcx = v2959;

    // 0x141774d04: add rax, rbx
    rax = v2959;

    // 0x141774d07: dec rax
    rax = t2;

    // 0x141774d0a: mov r14, rbx
    r14 = v2959;

    // 0x141774d0d: mov r15, rbx
    r15 = v2959;

    // 0x141774d10: shr r15, 0x22
    r15 = t3;

    // 0x141774d1e: and r14, rbx
    r14 = t4;

    // 0x141774d21: and rcx, rbx
    rcx = t5;

    // 0x141774d32: and rax, rbx
    rax = t6;

    // 0x141774d38: lea esi, [r12 + r15]
    rsi = t7;

    // 0x141774d3c: adc r12d, r15d
    r12 = t8;

    // 0x141774d56: add r14, rdx
    r14 = t9;

    // 0x141774d59: add r14, rax
    r14 = t10;

    // 0x141774d5c: shl rsi, 0x22
    rsi = t11;

    // 0x141774d60: or rsi, rcx
    rsi = t12;

    // 0x141774d63: dec r12d
    r12 = t13;

    // 0x141774d66: shr r12d, 0x1d
    r12 = t14;

    // 0x141774d6a: and r12d, 1
    r12 = t15;

    // 0x141774d6e: shr r14, 0x3f
    r14 = t16;

    // 0x141774d7c: mov rbx, rsi
    rbx = v3148;

    // 0x141774d7f: xor rbx, rax
    rbx = t17;

    // 0x141774d82: imul rbx, rax
    rbx = t18;

    // 0x141774d86: mov rcx, rbx
    rcx = v3197;

    // 0x141774d89: shr rcx, 0x3c
    rcx = t19;

    // 0x141774d8d: mov r13, rbx
    r13 = v3197;

    // 0x141774d90: shr r13, 0x20
    r13 = t20;

    // 0x141774d94: shr r13, cl
    r13 = t21;

    // 0x141774d97: mov r15d, r14d
    r15 = t22;

    // 0x141774d9a: and r15b, r12b
    r15 = t23;

    // 0x141774d9d: xor r15b, r12b
    r15 = t24;

    // 0x141774da0: xor r13, rbx
    r13 = t25;

    // 0x141774da3: imul r13, rax
    r13 = t26;

    // 0x141774db1: mov rbx, rsi
    rbx = v3148;

    // 0x141774db4: xor rbx, rax
    rbx = t27;

    // 0x141774db7: imul rbx, rax
    rbx = t28;

    // 0x141774dbb: mov rcx, rbx
    rcx = v3265;

    // 0x141774dbe: shr rcx, 0x3c
    rcx = t29;

    // 0x141774dc2: mov r12, rbx
    r12 = v3265;

    // 0x141774dc5: shr r12, 0x20
    r12 = t30;

    // 0x141774dc9: shr r12, cl
    r12 = t31;

    // 0x141774dcc: xor r12, rbx
    r12 = t32;

    // 0x141774dcf: imul r12, rax
    r12 = t33;

    // 0x141774dd3: xor r13, r12
    r13 = t34;

    // 0x141774de0: mov rdx, rsi
    rdx = v3148;

    // 0x141774de3: xor rdx, rbx
    rdx = t35;

    // 0x141774de6: imul rdx, rbx
    rdx = t36;

    // 0x141774dea: mov rcx, rdx
    rcx = v3323;

    // 0x141774ded: shr rcx, 0x3c
    rcx = t37;

    // 0x141774df1: mov rax, rdx
    rax = v3323;

    // 0x141774df4: shr rax, 0x20
    rax = t38;

    // 0x141774df8: shr rax, cl
    rax = t39;

    // 0x141774e05: xor rdi, r13
    rdi = t40;

    // 0x141774e08: xor rax, rdx
    rax = t41;

    // 0x141774e0b: imul rax, rbx
    rax = t42;

    // 0x141774e0f: xor rax, r12
    rax = t43;

    // 0x141774e1c: xor rsi, rdx
    rsi = t44;

    // 0x141774e1f: imul rsi, rdx
    rsi = t45;

    // 0x141774e23: mov rcx, rsi
    rcx = v3388;

    // 0x141774e26: shr rcx, 0x3c
    rcx = t46;

    // 0x141774e2a: mov rbx, rsi
    rbx = v3388;

    // 0x141774e2d: shr rbx, 0x20
    rbx = t47;

    // 0x141774e31: shr rbx, cl
    rbx = t48;

    // 0x141774e3e: xor rcx, rax
    rcx = t49;

    // 0x141774e41: or rcx, rdi
    rcx = t50;

    // 0x141774e44: xor rbx, rsi
    rbx = t51;

    // 0x141774e47: imul rbx, rdx
    rbx = t52;

    // 0x141774e4b: xor rbx, r12
    rbx = t53;

    // 0x141774e58: xor rax, rbx
    rax = t54;

    // 0x141774e5b: or rax, rcx
    rax = t55;

    // 0x141774e5e: setne al
    rax = t56;

    // 0x141774e61: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2940;

    // 0x141774e75: not r15b
    r15 = t57;

    // 0x141774e78: and al, r15b
    rax = t58;

    // 0x141774e7b: and r14b, al
    r14 = t59;

    // 0x141774e7e: xor r14b, al
    r14 = t60;

    // 0x141774e81: movzx eax, r14b
    rax = t61;

    // 0x141774e85: imul r9, rax
    r9 = t62;

    // 0x141774e89: mov rsi, rax
    rsi = v3514;

    // 0x141774e8c: add rcx, r9
    rcx = t63;

    // 0x141774e8f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2854;

    // 0x141774e93: imul rcx, r10
    rcx = v3522;

    // 0x141774ecc: sub rax, rcx
    rax = t64;

    // 0x141774ed9: add rdx, rax
    rdx = t65;

    // 0x141774edc: imul rdx, r13
    rdx = v3596;

    // 0x141774ee7: lea rbx, [rcx + r15]
    rbx = t66;

    // 0x141774eeb: add rbx, rdx
    rbx = t67;

    // 0x141774f23: sub rax, rcx
    rax = t68;

    // 0x141774f26: sub rax, rdx
    rax = t69;

    // 0x141774f33: add rcx, rax
    rcx = t70;

    // 0x141774f36: imul rcx, r12
    rcx = v3688;

    // 0x141774f3a: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x141774f3e: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x141774f45: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x141774f50: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x141774f63: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x141774f6e: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x141774f7c: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x141774f8a: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x141774f98: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x141774fa6: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x141774fb4: mov r9, qword ptr [rax + 0x150]
    r9 = v2403;

    // 0x141774fbb: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x141774fd4: mov r14, rax
    r14 = v3847;

    // 0x141774fda: sub r11, rax
    r11 = v2880;

    // 0x141774fe1: imul r11, rsi
    r11 = t71;

    // 0x141774fe5: add r11, r14
    r11 = t72;

    // 0x141774fe8: imul r11, r10
    r11 = v3893;

    // 0x141774fec: sub r14, r11
    r14 = t73;

    // 0x141774fef: imul r14, r13
    r14 = v3905;

    // 0x141774ff3: add r14, r11
    r14 = t74;

    // 0x141775007: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2884;

    // 0x14177502b: imul rcx, rsi
    rcx = t75;

    // 0x14177502f: add rdx, rcx
    rdx = t76;

    // 0x141775042: imul rdx, r10
    rdx = v3987;

    // 0x141775046: sub rax, rdx
    rax = t77;

    // 0x141775053: add rcx, rax
    rcx = t78;

    // 0x141775056: sub r9, r15
    r9 = t79;

    // 0x141775059: lea rax, [rdx + r15]
    rax = t80;

    // 0x14177505d: sub r9, rdx
    r9 = t81;

    // 0x141775060: imul rcx, r13
    rcx = v4026;

    // 0x141775064: add rax, rcx
    rax = t82;

    // 0x141775067: sub r9, rcx
    r9 = t83;

    // 0x141775074: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3834;

    // 0x14177507b: mov rdx, r11
    rdx = v4074;

    // 0x14177507e: xor rdx, rsi
    rdx = t84;

    // 0x141775081: imul rdx, rsi
    rdx = t85;

    // 0x141775085: mov rcx, rdx
    rcx = v4085;

    // 0x141775088: shr rcx, 0x3c
    rcx = t86;

    // 0x14177508c: mov rdi, rdx
    rdi = v4085;

    // 0x14177508f: shr rdi, 0x20
    rdi = t87;

    // 0x141775093: shr rdi, cl
    rdi = t88;

    // 0x141775096: xor rdi, rdx
    rdi = t89;

    // 0x1417750a3: mov r8, r11
    r8 = v4074;

    // 0x1417750a6: mov rbx, r11
    rbx = v4074;

    // 0x1417750a9: xor r8, rdx
    r8 = t90;

    // 0x1417750ac: imul r8, rdx
    r8 = t91;

    // 0x1417750b0: mov rcx, r8
    rcx = v4134;

    // 0x1417750b3: shr rcx, 0x3c
    rcx = t92;

    // 0x1417750b7: mov r11, r8
    r11 = v4134;

    // 0x1417750ba: shr r11, 0x20
    r11 = t93;

    // 0x1417750be: shr r11, cl
    r11 = t94;

    // 0x1417750c1: imul rdi, rsi
    rdi = t95;

    // 0x1417750c5: xor r11, r8
    r11 = t96;

    // 0x1417750c8: imul r11, rdx
    r11 = t97;

    // 0x1417750cc: xor r11, rdi
    r11 = t98;

    // 0x1417750d9: mov rsi, rbx
    rsi = v4125;

    // 0x1417750dc: mov r15, rbx
    r15 = v4125;

    // 0x1417750df: xor rsi, rdx
    rsi = t99;

    // 0x1417750e2: imul rsi, rdx
    rsi = t100;

    // 0x1417750e6: mov rcx, rsi
    rcx = v4198;

    // 0x1417750e9: shr rcx, 0x3c
    rcx = t101;

    // 0x1417750ed: mov rbx, rsi
    rbx = v4198;

    // 0x1417750f0: shr rbx, 0x20
    rbx = t102;

    // 0x1417750f4: shr rbx, cl
    rbx = t103;

    // 0x141775101: add r8, r11
    r8 = t104;

    // 0x141775104: xor rbx, rsi
    rbx = t105;

    // 0x141775107: imul rbx, rdx
    rbx = t106;

    // 0x14177510b: xor rbx, rdi
    rbx = t107;

    // 0x141775118: xor rsi, rbx
    rsi = t108;

    // 0x141775125: mov r11, r15
    r11 = v4189;

    // 0x141775128: xor r11, rdx
    r11 = t109;

    // 0x14177512b: imul r11, rdx
    r11 = t110;

    // 0x14177512f: mov rcx, r11
    rcx = v4275;

    // 0x141775132: shr rcx, 0x3c
    rcx = t111;

    // 0x141775136: mov rbx, r11
    rbx = v4275;

    // 0x141775139: shr rbx, 0x20
    rbx = t112;

    // 0x14177513d: shr rbx, cl
    rbx = t113;

    // 0x141775140: xor rbx, r11
    rbx = t114;

    // 0x141775143: imul rbx, rdx
    rbx = t115;

    // 0x141775147: xor rbx, rdi
    rbx = t116;

    // 0x141775154: xor rcx, rbx
    rcx = t117;

    // 0x141775157: lea r11, [r14 + rbp]
    r11 = t118;

    // 0x14177515b: add r11, -0xd0
    r11 = t119;

    // 0x141775162: neg r14
    r14 = t120;

    // 0x141775169: imul r14, r12
    r14 = v4341;

    // 0x14177516d: imul r9, r12
    r9 = v4064;

    // 0x141775173: or rcx, rsi
    rcx = t121;

    // 0x141775176: sete bl
    rbx = t122;

    // 0x141775183: mov rsi, r15
    rsi = v4189;

    // 0x141775186: xor rsi, rdx
    rsi = t123;

    // 0x141775189: imul rsi, rdx
    rsi = t124;

    // 0x14177518d: mov rcx, rsi
    rcx = v4395;

    // 0x141775190: shr rcx, 0x3c
    rcx = t125;

    // 0x141775194: mov r12, rsi
    r12 = v4395;

    // 0x141775197: shr r12, 0x20
    r12 = t126;

    // 0x14177519b: shr r12, cl
    r12 = t127;

    // 0x14177519e: xor r12, rsi
    r12 = t128;

    // 0x1417751a1: imul r12, rdx
    r12 = t129;

    // 0x1417751a5: xor r12, rdi
    r12 = t130;

    // 0x1417751c3: sete dil
    rdi = t131;

    // 0x1417751d1: mov r9, qword ptr [rbp - 0x30]
    r9 = v2998;

    // 0x1417751d5: mov rsi, r9
    rsi = v4478;

    // 0x1417751d8: xor rsi, rdx
    rsi = v4476;

    // 0x1417751df: mov rcx, rsi
    rcx = v4489;

    // 0x1417751e6: mov rax, rsi
    rax = v4489;

    // 0x1417751f0: and edi, ebx
    rdi = t132;

    // 0x1417751f2: imul rdi, r8
    rdi = t133;

    // 0x141775207: mov rsi, r9
    rsi = v4478;

    // 0x14177520a: mov rbx, r9
    rbx = v4478;

    // 0x14177520d: xor rsi, rdx
    rsi = v4541;

    // 0x141775214: mov rcx, rsi
    rcx = v4554;

    // 0x14177521b: mov r9, rsi
    r9 = v4554;

    // 0x141775236: sub r8, rdi
    r8 = t134;

    // 0x141775239: mov r14, rdi
    r14 = v4526;

    // 0x141775240: add r8, 0xe45ad
    r8 = t135;

    // 0x14177526a: mov rsi, rbx
    rsi = v4545;

    // 0x14177526d: xor rsi, rdx
    rsi = v4661;

    // 0x141775274: mov rcx, rsi
    rcx = v4672;

    // 0x14177527b: mov r9, rsi
    r9 = v4672;

    // 0x1417752a6: mov r9, rbx
    r9 = v4545;

    // 0x1417752a9: xor r9, rsi
    r9 = v4728;

    // 0x1417752b0: mov rcx, r9
    rcx = v4739;

    // 0x1417752b3: mov rbx, r9
    rbx = v4739;

    // 0x1417752f3: mov rsi, r11
    rsi = v4472;

    // 0x1417752f6: xor rsi, rdx
    rsi = v4829;

    // 0x1417752fd: mov rcx, rsi
    rcx = v4840;

    // 0x141775304: mov rbx, rsi
    rbx = v4840;

    // 0x14177531f: mov rsi, r11
    rsi = v4472;

    // 0x141775322: mov r12, r11
    r12 = v4472;

    // 0x141775325: xor rsi, rdx
    rsi = v4880;

    // 0x14177532c: mov rcx, rsi
    rcx = v4893;

    // 0x141775333: mov r11, rsi
    r11 = v4893;

    // 0x141775344: mov rax, qword ptr [rbp - 0x18]
    rax = v2854;

    // 0x14177534f: imul r8, r9
    r8 = v4617;

    // 0x141775353: lea r15, [r14 + r8]
    r15 = t136;

    // 0x141775361: sub rsi, r15
    rsi = t137;

    // 0x141775364: and al, byte ptr [rbp - 0x28]
    rax = t138;

    // 0x141775367: movzx eax, al
    rax = t139;

    // 0x141775371: imul rsi, rax
    rsi = t140;

    // 0x141775375: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x141775379: mov r10, r13
    r10 = v3567;

    // 0x141775383: lea rdi, [r15 + rsi]
    rdi = t141;

    // 0x141775391: sub r9, rdi
    r9 = t142;

    // 0x141775394: neg rdi
    rdi = t143;

    // 0x141775397: imul r9, rax
    r9 = v5021;

    // 0x1417753b9: mov rax, r12
    rax = v4884;

    // 0x1417753bc: xor r12, rbx
    r12 = v5061;

    // 0x1417753c3: mov rcx, r12
    rcx = v5072;

    // 0x1417753ca: mov r13, r12
    r13 = v5072;

    // 0x1417753ff: mov r12, rax
    r12 = v5063;

    // 0x141775402: mov rdx, rax
    rdx = v5063;

    // 0x141775409: xor r12, r14
    r12 = v5141;

    // 0x141775410: mov rcx, r12
    rcx = v5165;

    // 0x141775417: mov r13, r12
    r13 = v5165;

    // 0x14177544d: mov r14, rax
    r14 = v5239;

    // 0x14177545e: mov rbx, rdx
    rbx = v5145;

    // 0x141775461: xor rbx, r10
    rbx = v5259;

    // 0x141775468: mov rcx, rbx
    rcx = v5270;

    // 0x14177546f: mov rax, rbx
    rax = v5270;

    // 0x141775476: shr rax, cl
    rax = v5285;

    // 0x14177548a: mov rcx, rax
    rcx = v5310;

    // 0x14177548d: sub rcx, r15
    rcx = t144;

    // 0x141775490: sub rcx, rsi
    rcx = t145;

    // 0x141775493: sub rcx, r9
    rcx = t146;

    // 0x1417754a0: add r12, rcx
    r12 = t147;

    // 0x1417754a7: lea r13, [r9 + r12]
    r13 = v5037;

    // 0x1417754ab: sub rdi, r13
    rdi = t148;

    // 0x1417754b8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3741;

    // 0x1417754bc: mov r14, rdx
    r14 = v5380;

    // 0x1417754c6: mov rcx, r14
    rcx = v5391;

    // 0x1417754cd: mov r10, r14
    r10 = v5391;

    // 0x1417754e1: add rbx, rdi
    rbx = t149;

    // 0x1417754f5: mov r14, rdx
    r14 = v5380;

    // 0x1417754ff: mov rcx, r14
    rcx = v5452;

    // 0x141775506: mov rdi, r14
    rdi = v5452;

    // 0x141775524: mov rax, rdx
    rax = v5380;

    // 0x14177552e: mov rcx, rax
    rcx = v5510;

    // 0x141775535: mov r14, rax
    r14 = v5510;

    // 0x141775570: mov r11, rdx
    r11 = v5380;

    // 0x14177557a: mov rcx, r11
    rcx = v5593;

    // 0x141775581: mov r14, r11
    r14 = v5593;

    // 0x1417755a2: mov r11, qword ptr [rbp - 0x38]
    r11 = v3651;

    // 0x1417755b3: imul rbx, rcx
    rbx = v5422;

    // 0x1417755c5: mov r11, rax
    r11 = v5688;

    // 0x1417755d9: mov rcx, rdx
    rcx = v5706;

    // 0x1417755e0: mov r14, rdx
    r14 = v5706;

    // 0x1417755fb: mov rax, r14
    rax = v5746;

    // 0x1417755fe: sub rax, r15
    rax = t150;

    // 0x141775601: sub rax, rsi
    rax = t151;

    // 0x141775604: sub rax, r9
    rax = t152;

    // 0x141775607: sub rax, r12
    rax = v5782;

    // 0x14177560a: sub rax, rbx
    rax = t153;

    // 0x141775617: add rcx, rax
    rcx = t154;

    // 0x14177561a: mov rax, qword ptr [rbp - 0x48]
    rax = v4526;

    // 0x14177561e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3702;

    // 0x141775622: add rax, rdx
    rax = t155;

    // 0x14177562c: add r8, rax
    r8 = t156;

    // 0x14177562f: add r8, rsi
    r8 = t157;

    // 0x141775632: add r8, r13
    r8 = t158;

    // 0x141775635: add r8, rbx
    r8 = t159;

    // 0x141775642: add rax, r8
    rax = t160;

    // 0x141775649: add rax, rcx
    rax = v5873;

    // 0x14177564c: mov r12, rax
    r12 = v5885;

    // 0x141775660: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4459;

    // 0x141775680: mov r8, qword ptr [rbp - 0x10]
    r8 = v4648;

    // 0x141775695: mov rdi, r8
    rdi = v5939;

    // 0x141775698: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4978;

    // 0x14177569f: or rdi, r9
    rdi = v5954;

    // 0x1417756a6: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2824;

    // 0x1417756ad: or rdi, r14
    rdi = v5956;

    // 0x1417756b0: mov r15, qword ptr [rbp - 0x88]
    r15 = v3715;

    // 0x1417756b7: lea rax, [rdx + r15]
    rax = v5983;

    // 0x1417756bb: imul rdi, rax
    rdi = t161;

    // 0x1417756bf: sub rsi, rdi
    rsi = t162;

    // 0x1417756c2: mov r10, qword ptr [rbp - 0x60]
    r10 = v4999;

    // 0x1417756c6: imul rsi, r10
    rsi = v5991;

    // 0x1417756ca: add rsi, rdi
    rsi = t163;

    // 0x1417756d7: imul rdi, r15
    rdi = t164;

    // 0x1417756e5: imul r8, r15
    r8 = t165;

    // 0x1417756e9: add rcx, rsi
    rcx = v6005;

    // 0x1417756ec: sub rdi, rsi
    rdi = t166;

    // 0x1417756ef: sub rax, rsi
    rax = t167;

    // 0x1417756f2: sub r8, rsi
    r8 = t168;

    // 0x1417756f5: add rdi, rdx
    rdi = v6033;

    // 0x1417756f8: add r8, rdx
    r8 = v6049;

    // 0x1417756fb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5239;

    // 0x141775703: add rcx, rdi
    rcx = v6025;

    // 0x141775706: sub rax, rdi
    rax = v6041;

    // 0x141775709: sub r8, rdi
    r8 = v6065;

    // 0x14177570c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5660;

    // 0x141775710: imul rax, rdx
    rax = v6087;

    // 0x141775714: add rcx, rax
    rcx = t169;

    // 0x141775717: sub r8, rax
    r8 = t170;

    // 0x141775722: add r8, rcx
    r8 = v6109;

    // 0x141775725: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x141775730: mov rax, r11
    rax = v5695;

    // 0x141775733: or rax, rdx
    rax = v6103;

    // 0x141775736: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4935;

    // 0x14177573a: mov rdx, rdi
    rdx = v6181;

    // 0x14177573d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3834;

    // 0x141775744: imul rdx, rcx
    rdx = v6185;

    // 0x141775759: imul r8, rcx
    r8 = t171;

    // 0x141775767: imul r15, rdx
    r15 = t172;

    // 0x14177576b: add r8, r15
    r8 = t173;

    // 0x14177576e: imul r8, r9
    r8 = t174;

    // 0x141775776: sub r15, r8
    r15 = t175;

    // 0x141775779: mov r8, r15
    r8 = v6237;

    // 0x14177577c: imul r8, r10
    r8 = v6245;

    // 0x14177578e: imul r11, rcx
    r11 = t176;

    // 0x141775792: add r11, r15
    r11 = t177;

    // 0x141775795: sub r11, r8
    r11 = t178;

    // 0x1417757a3: sub r15, r8
    r15 = t179;

    // 0x1417757a6: sub r15, r11
    r15 = v6299;

    // 0x1417757a9: imul r15, rax
    r15 = v6307;

    // 0x1417757b7: mov r11, r10
    r11 = v5999;

    // 0x1417757ba: or rax, rbx
    rax = v6330;

    // 0x1417757c4: or r14, rax
    r14 = v6339;

    // 0x1417757c7: mov rax, qword ptr [rbp - 0x28]
    rax = v3520;

    // 0x1417757cb: xor al, 1
    rax = t180;

    // 0x1417757cd: movzx eax, al
    rax = t181;

    // 0x1417757d0: or rax, r14
    rax = t182;

    // 0x1417757d7: or r14, qword ptr [rbp - 0x10]
    r14 = t183;

    // 0x1417757db: mov rax, qword ptr [rbp - 0x90]
    rax = v3780;

    // 0x1417757e2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5063;

    // 0x1417757e6: sub rax, rsi
    rax = v6402;

    // 0x1417757e9: imul r14, rax
    r14 = t184;

    // 0x1417757f7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2867;

    // 0x1417757fe: imul rcx, rax
    rcx = t185;

    // 0x141775802: add rax, rcx
    rax = t186;

    // 0x141775805: inc rax
    rax = t187;

    // 0x141775808: add r14, rsi
    r14 = v6414;

    // 0x141775812: imul rax, rdi
    rax = v6434;

    // 0x14177582b: mov rax, qword ptr [rbp - 0x20]
    rax = v3702;

    // 0x141775843: imul r12, rdi
    r12 = v6507;

    // 0x141775851: imul r15, rdi
    r15 = v6519;

    // 0x14177585f: imul r10, rdi
    r10 = v6525;

    // 0x141775863: mov rax, rdi
    rax = v6181;

    // 0x141775866: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2976;

    // 0x141775894: add rdi, r8
    rdi = v6558;

    // 0x141775897: mov rdx, r9
    rdx = v5954;

    // 0x14177589e: sub r8, rdi
    r8 = v6558;

    // 0x1417758a1: mov r9, r8
    r9 = v6576;

    // 0x1417758a4: sub r9, rcx
    r9 = v6584;

    // 0x1417758a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3847;

    // 0x1417758b6: add r9, rsi
    r9 = v6404;

    // 0x1417758b9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3728;

    // 0x1417758c0: sub rsi, rcx
    rsi = t188;

    // 0x1417758c3: imul rsi, r11
    rsi = v6619;

    // 0x1417758c7: mov rax, r11
    rax = v6337;

    // 0x1417758d4: imul r11, rcx
    r11 = t189;

    // 0x1417758d8: sub r11, rsi
    r11 = t190;

    // 0x1417758df: add r11, rsi
    r11 = v6627;

    // 0x1417758ec: imul rsi, rcx
    rsi = t191;

    // 0x1417758f0: lea rbx, [r11 + rcx]
    rbx = t192;

    // 0x1417758f4: sub rsi, r11
    rsi = t193;

    // 0x1417758f7: neg r11
    r11 = t194;

    // 0x1417758fa: imul r11, qword ptr [rbp - 0x18]
    r11 = v6675;

    // 0x1417758ff: add rbx, r11
    rbx = t195;

    // 0x141775902: sub rsi, r11
    rsi = t196;

    // 0x14177590a: add rsi, rbx
    rsi = v6687;

    // 0x14177590d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x14177591f: imul rsi, qword ptr [rbp - 0x28]
    rsi = t197;

    // 0x14177592e: add r11, rsi
    r11 = t198;

    // 0x141775931: imul r11, qword ptr [rbp - 0x40]
    r11 = t199;

    // 0x14177593a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6486;

    // 0x141775955: imul rcx, rdx
    rcx = t200;

    // 0x141775960: sub rsi, rcx
    rsi = t201;

    // 0x14177596d: add r13, rsi
    r13 = t202;

    // 0x141775970: imul r13, rax
    r13 = v6823;

    // 0x141775974: add r12, rcx
    r12 = t203;

    // 0x141775981: sub rcx, r12
    rcx = t204;

    // 0x141775984: sub rcx, r13
    rcx = t205;

    // 0x141775987: mov r14, qword ptr [rbp - 0x30]
    r14 = v5239;

    // 0x141775996: add rcx, r13
    rcx = v6831;

    // 0x14177599d: sub rsi, rcx
    rsi = t206;

    // 0x1417759aa: add rcx, rsi
    rcx = t207;

    // 0x1417759ad: mov r11, rcx
    r11 = v6907;

    // 0x1417759b0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6596;

    // 0x1417759bc: mov rcx, rax
    rcx = v6631;

    // 0x1417759c9: mov rax, r10
    rax = v6527;

    // 0x1417759cf: imul rsi, rdx
    rsi = t208;

    // 0x1417759d7: sub rax, rsi
    rax = t209;

    // 0x1417759e4: add rsi, rax
    rsi = t210;

    // 0x1417759e7: imul rsi, rcx
    rsi = v6973;

    // 0x1417759f2: sub r8, rbx
    r8 = v6576;

    // 0x1417759f5: mov r10, r8
    r10 = v6996;

    // 0x1417759fc: sub r9, rbx
    r9 = v6609;

    // 0x1417759ff: sub r9, r10
    r9 = v7010;

    // 0x141775a02: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5660;

    // 0x141775a0a: imul r11, rcx
    r11 = v6915;

    // 0x141775a15: sub rax, rsi
    rax = t211;

    // 0x141775a22: add rsi, rax
    rsi = t212;

    // 0x141775a2d: sub rax, rsi
    rax = v7047;

    // 0x141775a3a: add rdx, rax
    rdx = t213;

    // 0x141775a3d: mov r14, rax
    r14 = v7080;

    // 0x141775a40: imul rdx, rcx
    rdx = v7090;

    // 0x141775a66: mov r11, qword ptr [rbp - 0x130]
    r11 = v3754;

    // 0x141775a6d: imul rsi, r11
    rsi = t214;

    // 0x141775a74: mov rax, rdx
    rax = v7157;

    // 0x141775a77: imul rax, r11
    rax = v7151;

    // 0x141775a85: imul rcx, rax
    rcx = t215;

    // 0x141775a89: add rcx, rsi
    rcx = t216;

    // 0x141775a96: imul rsi, r11
    rsi = t217;

    // 0x141775a9a: imul rax, rbx
    rax = t218;

    // 0x141775a9e: add rax, rsi
    rax = t219;

    // 0x141775aa1: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5695;

    // 0x141775aa9: add rax, rcx
    rax = v7171;

    // 0x141775aac: mov r11, qword ptr [rbp - 0x58]
    r11 = v2673;

    // 0x141775ab4: or rdx, rbx
    rdx = v7157;

    // 0x141775ac1: imul rax, rdx
    rax = v7231;

    // 0x141775ad2: imul rcx, qword ptr [rbp - 0x158]
    rcx = v2792;

    // 0x141775ae1: mov rax, qword ptr [rbp - 0xa8]
    rax = v6441;

    // 0x141775b01: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2976;

    // 0x141775b08: add rax, rsi
    rax = v7281;

    // 0x141775b0b: add rdi, rax
    rdi = v7283;

    // 0x141775b0e: add rdi, qword ptr [rbp - 0x10]
    rdi = v6919;

    // 0x141775b12: sub r8, r10
    r8 = v6996;

    // 0x141775b15: add rdi, r10
    rdi = v7006;

    // 0x141775b18: sub r8, r9
    r8 = v7307;

    // 0x141775b1b: add rdi, r9
    rdi = v7028;

    // 0x141775b22: add rdi, r8
    rdi = v7339;

    // 0x141775b36: imul rax, qword ptr [rbp - 0x28]
    rax = t220;

    // 0x141775b45: add rcx, rax
    rcx = t221;

    // 0x141775b48: imul rcx, qword ptr [rbp - 0x138]
    rcx = t222;

    // 0x141775b57: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x141775b60: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3806;

    // 0x141775b67: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3847;

    // 0x141775b6e: sub rcx, rdx
    rcx = v7404;

    // 0x141775b77: or rax, rbx
    rax = v7197;

    // 0x141775b7e: add rcx, rdx
    rcx = v7406;

    // 0x141775b88: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3819;

    // 0x141775b8f: sub rcx, rsi
    rcx = v7455;

    // 0x141775b96: add rcx, rsi
    rcx = v7281;

    // 0x141775baa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2867;

    // 0x141775bb1: mov rcx, rdx
    rcx = v7490;

    // 0x141775bb4: imul rcx, rax
    rcx = t223;

    // 0x141775bb8: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6460;

    // 0x141775bbf: sub rcx, rdi
    rcx = t224;

    // 0x141775bc2: add rax, rcx
    rax = t225;

    // 0x141775bc5: inc rax
    rax = t226;

    // 0x141775bc8: imul rax, qword ptr [rbp - 0xb0]
    rax = t227;

    // 0x141775bd0: add rax, rdi
    rax = t228;

    // 0x141775bd3: add rdx, rax
    rdx = t229;

    // 0x141775bd6: neg rax
    rax = t230;

    // 0x141775bd9: imul rax, qword ptr [rbp - 0x100]
    rax = v7543;

    // 0x141775be1: add rax, rdx
    rax = t231;

    // 0x141775bf5: imul rax, qword ptr [rbp - 0x88]
    rax = t232;

    // 0x141775bfd: add rax, qword ptr [rbp - 0xa0]
    rax = t233;

    // 0x141775c04: add rax, qword ptr [rbp - 0x70]
    rax = t234;

    // 0x141775c08: add rax, qword ptr [rbp - 0x68]
    rax = t235;

    // 0x141775c0c: add rax, qword ptr [rbp - 0x108]
    rax = v7596;

    // 0x141775c13: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6315;

    // 0x141775c1a: add rcx, rax
    rcx = t236;

    // 0x141775c24: mov rax, qword ptr [rbp - 0x20]
    rax = v6761;

    // 0x141775c2f: sub rax, qword ptr [rbp - 0xe8]
    rax = t237;

    // 0x141775c36: sub rax, r13
    rax = t238;

    // 0x141775c39: sub rax, qword ptr [rbp - 0xf8]
    rax = v7651;

    // 0x141775c40: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7032;

    // 0x141775c47: sub rax, rdx
    rax = t239;

    // 0x141775c4a: mov rcx, rax
    rcx = v7669;

    // 0x141775c57: add rax, rcx
    rax = t240;

    // 0x141775c5a: add r12, qword ptr [rbp - 0x78]
    r12 = t241;

    // 0x141775c5e: add r12, rdx
    r12 = t242;

    // 0x141775c6b: add rcx, r12
    rcx = t243;

    // 0x141775c72: add rcx, rax
    rcx = v7707;

    // 0x141775c7c: mov rax, qword ptr [rbp - 0x128]
    rax = v5310;

    // 0x141775c83: sub rax, qword ptr [rbp - 0x48]
    rax = t244;

    // 0x141775c87: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3767;

    // 0x141775c8e: sub rax, rcx
    rax = t245;

    // 0x141775c91: mov rdx, rax
    rdx = v7750;

    // 0x141775c9e: add rax, rdx
    rax = t246;

    // 0x141775ca6: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5820;

    // 0x141775cad: add rdi, rcx
    rdi = t247;

    // 0x141775cb0: mov rdx, rcx
    rdx = v7748;

    // 0x141775cbd: add rcx, rdi
    rcx = t248;

    // 0x141775cc0: add rcx, rax
    rcx = v7788;

    // 0x141775cca: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7100;

    // 0x141775cce: sub r14, rcx
    r14 = t249;

    // 0x141775cdb: add rax, r14
    rax = t250;

    // 0x141775ce5: add r15, qword ptr [rbp - 0x40]
    r15 = t251;

    // 0x141775ce9: add r15, qword ptr [rbp - 0x98]
    r15 = t252;

    // 0x141775cf0: add r15, qword ptr [rbp - 0x80]
    r15 = v7855;

    // 0x141775cf4: add r15, rcx
    r15 = t253;

    // 0x141775cf7: add r15, rax
    r15 = v7871;

    // 0x141775d04: add rax, r15
    rax = t254;

    // 0x141775d07: add rax, qword ptr [rbp - 0x110]
    rax = t255;

    // 0x141775d0e: mov r12, r11
    r12 = v7211;

    // 0x141775d18: pop rbp
    rbp = v2057;

    // 0x140660e2b: mov rbp, rsp
    rbp = v7920;

    // 0x140660e35: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140660e44: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v7343;

    // 0x140660e4c: mov r8, qword ptr [r12 + 0x198]
    r8 = v7719;

    // 0x140660e5e: xor rdx, r8
    rdx = t256;

    // 0x140660e70: setb dil
    rdi = t257;

    // 0x140660e8a: seta dil
    rdi = t258;

    // 0x140660e9c: mov rax, rcx
    rax = v8028;

    // 0x140660e9f: mov r13, rcx
    r13 = v8028;

    // 0x140660ea5: sub rax, rdx
    rax = t259;

    // 0x140660eb2: add rcx, rax
    rcx = t260;

    // 0x140660eb5: imul rcx, rdi
    rcx = t261;

    // 0x140660eb9: add rdx, rsi
    rdx = t262;

    // 0x140660ebc: add rdx, rcx
    rdx = t263;

    // 0x140660ec9: xor rax, r8
    rax = t264;

    // 0x140660ed6: add rsi, rax
    rsi = t265;

    // 0x140660edd: mov ecx, r8d
    rcx = t266;

    // 0x140660ee0: mov r14, r8
    r14 = v7957;

    // 0x140660ee7: xor cl, 0xf
    rcx = t267;

    // 0x140660eea: add cl, 0x5c
    rcx = t268;

    // 0x140660ef0: mov rdi, rbx
    rdi = v7955;

    // 0x140660f14: add rax, rsi
    rax = v8185;

    // 0x140660f17: add rax, rdi
    rax = v8167;

    // 0x140660f24: mov rcx, rax
    rcx = v8197;

    // 0x140660f2a: add rcx, rcx
    rcx = v8209;

    // 0x140660f2d: mov rsi, rax
    rsi = v8197;

    // 0x140660f30: sub rsi, rcx
    rsi = v8224;

    // 0x140660f3d: mov r10, rax
    r10 = v8197;

    // 0x140660f4d: add rcx, rsi
    rcx = v8245;

    // 0x140660f53: mov r9, rax
    r9 = v8197;

    // 0x140660f5a: mov r11, rax
    r11 = v8197;

    // 0x140660f68: add rax, rdi
    rax = v8205;

    // 0x140660f78: add rsi, rdi
    rsi = v8205;

    // 0x140660fab: xor rax, r14
    rax = t269;

    // 0x140660fb8: add r9, rax
    r9 = t270;

    // 0x140660fbb: imul r9, qword ptr [r12 + 0x150]
    r9 = t271;

    // 0x140660fc4: mov r14, rbx
    r14 = v7955;

    // 0x140660fc7: mov rax, rbx
    rax = v7955;

    // 0x140660fec: or rdi, rcx
    rdi = v8442;

    // 0x140660ff9: mov rbx, r9
    rbx = v8423;

    // 0x140660ffc: mov rcx, r9
    rcx = v8423;

    // 0x140660fff: and rcx, r11
    rcx = t272;

    // 0x140661002: add r9, r14
    r9 = v8423;

    // 0x140661009: and r9, r11
    r9 = t273;

    // 0x14066100c: shr rbx, 0x23
    rbx = t274;

    // 0x140661013: adc ebx, eax
    rbx = t275;

    // 0x140661015: shl rbx, 0x23
    rbx = t276;

    // 0x140661019: or rbx, r9
    rbx = t277;

    // 0x140661026: mov r11, rbx
    r11 = v8567;

    // 0x140661029: xor r11, r10
    r11 = t278;

    // 0x14066102c: imul r11, r10
    r11 = t279;

    // 0x140661030: mov rcx, r11
    rcx = v8585;

    // 0x140661033: shr rcx, 0x3c
    rcx = t280;

    // 0x140661037: mov r9, r11
    r9 = v8585;

    // 0x14066103a: shr r9, 0x20
    r9 = t281;

    // 0x14066103e: shr r9, cl
    r9 = t282;

    // 0x140661041: mov rcx, qword ptr [r12]
    rcx = v5893;

    // 0x14066104c: mov rcx, qword ptr [r12 + 8]
    rcx = v6140;

    // 0x140661058: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6707;

    // 0x140661064: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7203;

    // 0x140661070: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14066107c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v7247;

    // 0x14066108b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7436;

    // 0x140661097: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7469;

    // 0x1406610a3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7614;

    // 0x1406610c0: xor r9, r11
    r9 = t283;

    // 0x1406610c3: imul r9, r10
    r9 = t284;

    // 0x1406610d1: mov r8, rbx
    r8 = v8567;

    // 0x1406610d4: xor r8, rdx
    r8 = t285;

    // 0x1406610d7: imul r8, rdx
    r8 = t286;

    // 0x1406610db: mov rcx, r8
    rcx = v8766;

    // 0x1406610de: shr rcx, 0x3c
    rcx = t287;

    // 0x1406610e2: mov r10, r8
    r10 = v8766;

    // 0x1406610e5: shr r10, 0x20
    r10 = t288;

    // 0x1406610e9: shr r10, cl
    r10 = t289;

    // 0x1406610ec: xor r10, r8
    r10 = t290;

    // 0x1406610ef: imul r10, rdx
    r10 = t291;

    // 0x1406610f3: xor r9, r10
    r9 = t292;

    // 0x1406610f6: mov r11, r10
    r11 = v8802;

    // 0x140661103: xor r8, r9
    r8 = t293;

    // 0x140661110: mov r9, rbx
    r9 = v8567;

    // 0x14066111a: xor r9, rdx
    r9 = t294;

    // 0x14066111d: imul r9, rdx
    r9 = t295;

    // 0x140661121: mov rcx, r9
    rcx = v8846;

    // 0x140661124: shr rcx, 0x3c
    rcx = t296;

    // 0x140661128: mov r10, r9
    r10 = v8846;

    // 0x14066112b: shr r10, 0x20
    r10 = t297;

    // 0x14066112f: shr r10, cl
    r10 = t298;

    // 0x140661132: xor r10, r9
    r10 = t299;

    // 0x140661135: imul r10, rdx
    r10 = t300;

    // 0x140661140: xor r10, r11
    r10 = t301;

    // 0x14066114d: xor rcx, r10
    rcx = t302;

    // 0x140661152: or rcx, r8
    rcx = t303;

    // 0x140661155: sete dl
    rdx = t304;

    // 0x140661162: mov r9, rbx
    r9 = v8567;

    // 0x140661165: xor r9, r8
    r9 = t305;

    // 0x140661168: imul r9, r8
    r9 = t306;

    // 0x14066116c: mov rcx, r9
    rcx = v8940;

    // 0x14066116f: shr rcx, 0x3c
    rcx = t307;

    // 0x140661173: mov r10, r9
    r10 = v8940;

    // 0x140661176: shr r10, 0x20
    r10 = t308;

    // 0x14066117a: shr r10, cl
    r10 = t309;

    // 0x14066117d: xor r10, r9
    r10 = t310;

    // 0x140661180: imul r10, r8
    r10 = t311;

    // 0x140661184: xor r10, r11
    r10 = t312;

    // 0x14066119a: sete r13b
    r13 = t313;

    // 0x14066119e: and r13d, edx
    r13 = t314;

    // 0x1406611a1: imul rsi, r13
    rsi = t315;

    // 0x1406611a9: add rsi, rdi
    rsi = t316;

    // 0x1406611ac: mov r15, qword ptr [rbp - 0xa8]
    r15 = v8015;

    // 0x1406611b3: imul rsi, r15
    rsi = t317;

    // 0x1406611c1: xor rdx, qword ptr [rbp - 0x40]
    rdx = t318;

    // 0x1406611e1: or rax, rcx
    rax = v9051;

    // 0x1406611eb: mov r11, qword ptr [rsi + rcx]
    r11 = v7065;

    // 0x1406611f6: mov rcx, r11
    rcx = v9090;

    // 0x1406611fc: mov r9, qword ptr [rbp - 0x20]
    r9 = v8692;

    // 0x140661200: mov rdi, r9
    rdi = v9111;

    // 0x140661209: mov r8, r11
    r8 = v9090;

    // 0x14066120c: sub r8, r9
    r8 = v9130;

    // 0x140661230: or r11, r8
    r11 = v9178;

    // 0x14066123d: mov r8, r11
    r8 = v9208;

    // 0x140661240: mov rbx, r11
    rbx = v9208;

    // 0x140661243: xor r8, rdi
    r8 = v9215;

    // 0x14066124a: mov rcx, r8
    rcx = v9228;

    // 0x140661251: mov r14, r8
    r14 = v9228;

    // 0x140661265: mov r10, r11
    r10 = v9208;

    // 0x140661268: xor r10, r9
    r10 = v9257;

    // 0x14066126f: mov rcx, r10
    rcx = v9268;

    // 0x140661276: mov r11, r10
    r11 = v9268;

    // 0x1406612b3: mov r9, rbx
    r9 = v9219;

    // 0x1406612b6: xor r9, rdi
    r9 = v9339;

    // 0x1406612bd: mov rcx, r9
    rcx = v9361;

    // 0x1406612c4: mov r10, r9
    r10 = v9361;

    // 0x1406612ed: or rdi, r8
    rdi = v9328;

    // 0x1406612fa: mov r9, rbx
    r9 = v9219;

    // 0x1406612fd: xor r9, r8
    r9 = v9439;

    // 0x140661304: mov rcx, r9
    rcx = v9450;

    // 0x14066130b: mov r10, r9
    r10 = v9450;

    // 0x140661312: shr r10, cl
    r10 = v9465;

    // 0x14066133a: or rcx, rdi
    rcx = v9432;

    // 0x140661341: or r9, r13
    r9 = v9002;

    // 0x140661344: imul r9, rsi
    r9 = t319;

    // 0x140661348: mov r8, qword ptr [rbp - 0x98]
    r8 = v7942;

    // 0x14066134f: add rdx, r8
    rdx = t320;

    // 0x140661352: sub rax, rdx
    rax = t321;

    // 0x14066135f: add r14, rax
    r14 = t322;

    // 0x140661362: add r14, r9
    r14 = t323;

    // 0x140661365: imul r14, r15
    r14 = t324;

    // 0x140661373: mov r9, qword ptr [rbp - 0x68]
    r9 = v8427;

    // 0x140661377: mov rdi, r9
    rdi = v9588;

    // 0x14066137a: xor rdi, rsi
    rdi = v9586;

    // 0x140661381: mov rcx, rdi
    rcx = v9599;

    // 0x140661388: mov rax, rdi
    rax = v9599;

    // 0x140661392: add r14, rdx
    r14 = t325;

    // 0x1406613a6: mov rsi, r9
    rsi = v9588;

    // 0x1406613a9: mov r10, r9
    r10 = v9588;

    // 0x1406613ac: xor rsi, rdx
    rsi = v9647;

    // 0x1406613b3: mov rcx, rsi
    rcx = v9660;

    // 0x1406613ba: mov rdi, rsi
    rdi = v9660;

    // 0x1406613ce: mov r9, rdi
    r9 = v9696;

    // 0x1406613de: mov rdi, rcx
    rdi = v9711;

    // 0x1406613f2: mov rdx, r10
    rdx = v9651;

    // 0x1406613f5: mov r15, r10
    r15 = v9651;

    // 0x1406613f8: xor rdx, rax
    rdx = v9731;

    // 0x1406613ff: mov rcx, rdx
    rcx = v9744;

    // 0x140661406: mov rsi, rdx
    rsi = v9744;

    // 0x14066141a: mov r13, r9
    r13 = v9707;

    // 0x14066143f: xor r10, qword ptr [rbp - 0x40]
    r10 = t326;

    // 0x140661458: sub rax, r10
    rax = t327;

    // 0x14066145b: mov rbx, rax
    rbx = v9847;

    // 0x140661460: or rcx, rdi
    rcx = v9718;

    // 0x140661470: mov rax, r15
    rax = v9735;

    // 0x140661473: mov r11, r15
    r11 = v9735;

    // 0x140661476: xor rax, rdi
    rax = v9873;

    // 0x14066147d: mov rcx, rax
    rcx = v9886;

    // 0x140661484: mov r15, rax
    r15 = v9886;

    // 0x140661498: mov r9, qword ptr [rcx + r14]
    r9 = v7065;

    // 0x1406614bf: mov r8, rax
    r8 = v9964;

    // 0x1406614cc: mov rdi, r9
    rdi = v9917;

    // 0x1406614cf: xor rdi, rax
    rdi = v9968;

    // 0x1406614d6: mov rcx, rdi
    rcx = v9979;

    // 0x1406614dd: mov r15, rdi
    r15 = v9979;

    // 0x1406614ff: mov rdx, r9
    rdx = v9917;

    // 0x140661502: xor rdx, rax
    rdx = v10037;

    // 0x140661509: mov rcx, rdx
    rcx = v10048;

    // 0x140661510: mov rdi, rdx
    rdi = v10048;

    // 0x14066153b: mov rdi, r9
    rdi = v9917;

    // 0x14066153e: xor rdi, rdx
    rdi = v10104;

    // 0x140661545: mov rcx, rdi
    rcx = v10115;

    // 0x14066154c: mov r14, rdi
    r14 = v10115;

    // 0x140661586: mov rdi, r9
    rdi = v9917;

    // 0x140661589: xor rdi, rax
    rdi = v10198;

    // 0x140661590: mov rcx, rdi
    rcx = v10209;

    // 0x140661597: mov r14, rdi
    r14 = v10209;

    // 0x1406615d1: or rax, r8
    rax = v10008;

    // 0x1406615d8: imul rbx, rax
    rbx = v9855;

    // 0x1406615e7: sub rdx, r11
    rdx = v10338;

    // 0x1406615ea: mov rbx, r11
    rbx = v9877;

    // 0x1406615f1: mov rax, r9
    rax = v9917;

    // 0x140661601: mov r11, qword ptr [rbp - 0x10]
    r11 = v8705;

    // 0x140661605: mov rcx, r11
    rcx = v10372;

    // 0x14066160e: mov rdi, r9
    rdi = v9917;

    // 0x140661611: sub rdi, r11
    rdi = v10391;

    // 0x140661635: or r9, rdi
    r9 = v10439;

    // 0x140661642: mov r11, r9
    r11 = v10469;

    // 0x140661645: xor r11, rdi
    r11 = v10476;

    // 0x14066164c: mov rcx, r11
    rcx = v10487;

    // 0x140661653: mov r13, r11
    r13 = v10487;

    // 0x140661667: mov r8, r9
    r8 = v10469;

    // 0x14066166a: xor r8, rax
    r8 = v10516;

    // 0x140661671: mov rcx, r8
    rcx = v10527;

    // 0x140661678: mov r14, r8
    r14 = v10527;

    // 0x1406616ae: mov r8, r9
    r8 = v10469;

    // 0x1406616b1: xor r8, rax
    r8 = v10597;

    // 0x1406616b8: mov rcx, r8
    rcx = v10608;

    // 0x1406616bf: mov r11, r8
    r11 = v10608;

    // 0x1406616ee: mov r8, r9
    r8 = v10469;

    // 0x1406616f1: xor r8, rax
    r8 = v10667;

    // 0x1406616f8: mov rcx, r8
    rcx = v10678;

    // 0x1406616ff: mov r14, r8
    r14 = v10678;

    // 0x140661738: mov r11, rcx
    r11 = v10762;

    // 0x140661749: mov r12, qword ptr [rbp - 0x40]
    r12 = v7957;

    // 0x14066174d: xor rax, r12
    rax = t328;

    // 0x140661750: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8679;

    // 0x140661757: mov rcx, r8
    rcx = v10793;

    // 0x14066175a: sub rcx, rbx
    rcx = v10795;

    // 0x14066175d: add rcx, rax
    rcx = t329;

    // 0x140661760: imul rdx, r11
    rdx = v10340;

    // 0x140661764: sub rcx, rdx
    rcx = t330;

    // 0x140661771: add rax, rcx
    rax = t331;

    // 0x140661774: add rsi, rbx
    rsi = v9835;

    // 0x140661777: sub rsi, r10
    rsi = t332;

    // 0x14066177a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10323;

    // 0x140661781: sub rsi, rcx
    rsi = t333;

    // 0x140661784: add rsi, rdx
    rsi = t334;

    // 0x140661787: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9002;

    // 0x14066178b: imul rax, rdx
    rax = t335;

    // 0x14066178f: add rsi, rax
    rsi = t336;

    // 0x140661792: mov r11, qword ptr [rbp - 0x98]
    r11 = v7942;

    // 0x140661799: add r10, r11
    r10 = t337;

    // 0x14066179c: add r10, rcx
    r10 = t338;

    // 0x14066179f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8015;

    // 0x1406617a6: imul rsi, r14
    rsi = t339;

    // 0x1406617aa: add r10, rsi
    r10 = t340;

    // 0x1406617c5: xor rax, r12
    rax = t341;

    // 0x1406617c8: mov rbx, r12
    rbx = v10784;

    // 0x1406617cb: mov rcx, r8
    rcx = v10793;

    // 0x1406617d5: add rcx, rax
    rcx = t342;

    // 0x1406617e2: add rax, rcx
    rax = t343;

    // 0x1406617e5: mov r10, rax
    r10 = v10952;

    // 0x1406617f2: mov r12, rsi
    r12 = v10917;

    // 0x1406617f9: mov rax, rsi
    rax = v10917;

    // 0x1406617fc: mov rcx, qword ptr [rbp - 8]
    rcx = v8091;

    // 0x140661803: mov r8, qword ptr [rbp - 0x30]
    r8 = v8666;

    // 0x140661807: and rcx, r8
    rcx = t344;

    // 0x14066180a: mov rsi, rcx
    rsi = v10998;

    // 0x14066180d: mov cl, byte ptr [rbp - 0x28]
    rcx = t345;

    // 0x140661810: shr r8, cl
    r8 = t346;

    // 0x140661813: imul r10, rdx
    r10 = t347;

    // 0x140661817: add r10, rdi
    r10 = t348;

    // 0x140661829: add r8, rax
    r8 = v11050;

    // 0x140661836: add r12, r8
    r12 = v11054;

    // 0x140661843: xor rsi, rbx
    rsi = t349;

    // 0x140661850: mov r8, r12
    r8 = v11080;

    // 0x140661853: xor r8, rdi
    r8 = v11097;

    // 0x14066185a: mov rcx, r8
    rcx = v11108;

    // 0x140661861: mov rdx, r8
    rdx = v11108;

    // 0x140661878: add rax, rsi
    rax = t350;

    // 0x140661893: mov rdi, r12
    rdi = v11080;

    // 0x140661896: xor rdi, rsi
    rdi = v11177;

    // 0x14066189d: mov rcx, rdi
    rcx = v11188;

    // 0x1406618a4: mov rax, rdi
    rax = v11188;

    // 0x1406618b8: mov r10, r12
    r10 = v11080;

    // 0x1406618bb: xor r10, r8
    r10 = v11217;

    // 0x1406618c2: mov rcx, r10
    rcx = v11228;

    // 0x1406618c9: mov r11, r10
    r11 = v11228;

    // 0x1406618f1: mov r10, rcx
    r10 = v11288;

    // 0x140661905: mov rdi, r12
    rdi = v11080;

    // 0x140661908: xor rdi, rsi
    rdi = v11308;

    // 0x14066190f: mov rcx, rdi
    rcx = v11319;

    // 0x140661916: mov r8, rdi
    r8 = v11319;

    // 0x14066193e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11020;

    // 0x140661942: imul rcx, r14
    rcx = t351;

    // 0x140661963: mov rcx, r11
    rcx = v11368;

    // 0x140661977: mov r10, r12
    r10 = v11080;

    // 0x14066197a: xor r10, r8
    r10 = v11449;

    // 0x140661981: mov rcx, r10
    rcx = v11460;

    // 0x140661988: mov r11, r10
    r11 = v11460;

    // 0x1406619c1: mov r8, qword ptr [rbp - 0x68]
    r8 = v8427;

    // 0x1406619c5: xor r8, rdx
    r8 = v11536;

    // 0x1406619cc: mov rcx, r8
    rcx = v11547;

    // 0x1406619d3: mov rax, r8
    rax = v11547;

    // 0x1406619fa: mov rdi, rax
    rdi = v11605;

    // 0x1406619fd: sub rdi, rsi
    rdi = v11627;

    // 0x140661a0a: mov r10, qword ptr [rbp - 0x58]
    r10 = v9917;

    // 0x140661a0e: xor r10, r8
    r10 = v11637;

    // 0x140661a15: mov rcx, r10
    rcx = v11648;

    // 0x140661a1c: mov rax, r10
    rax = v11648;

    // 0x140661a44: imul rdx, qword ptr [rbp - 0x78]
    rdx = v11679;

    // 0x140661a49: add rdx, rsi
    rdx = v11716;

    // 0x140661a4c: mov rdi, rax
    rdi = v11698;

    // 0x140661a5c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9219;

    // 0x140661a63: xor rsi, r8
    rsi = v11738;

    // 0x140661a6a: mov rcx, rsi
    rcx = v11749;

    // 0x140661a71: mov rax, rsi
    rax = v11749;

    // 0x140661a74: mov r10, rsi
    r10 = v11749;

    // 0x140661a96: mov r11, rax
    r11 = v11801;

    // 0x140661aaa: xor r9, r8
    r9 = v11821;

    // 0x140661ab1: mov rcx, r9
    rcx = v11830;

    // 0x140661ab8: mov rax, r9
    rax = v11830;

    // 0x140661acc: mov r9, rax
    r9 = v11870;

    // 0x140661ad4: mov ecx, ebx
    rcx = t352;

    // 0x140661ad6: mov rdi, r14
    rdi = v10901;

    // 0x140661ad9: and ecx, edi
    rcx = t353;

    // 0x140661adb: mov r8, rcx
    r8 = v11889;

    // 0x140661ae2: lea rcx, [rdx + rsi]
    rcx = v11720;

    // 0x140661af7: mov ecx, ebx
    rcx = t354;

    // 0x140661af9: xor ecx, 0xd
    rcx = t355;

    // 0x140661afc: add ecx, 0xf464368b
    rcx = t356;

    // 0x140661b0c: imul r10, r8
    r10 = t357;

    // 0x140661b10: mov rcx, r11
    rcx = v11808;

    // 0x140661b19: sub rcx, rsi
    rcx = v11981;

    // 0x140661b1c: sub rcx, r10
    rcx = t358;

    // 0x140661b29: add r13, rcx
    r13 = t359;

    // 0x140661b36: mov r11, qword ptr [rbp - 0x20]
    r11 = v8692;

    // 0x140661b3a: mov rbx, r11
    rbx = v12017;

    // 0x140661b3d: xor rbx, r9
    rbx = v12015;

    // 0x140661b44: mov rcx, rbx
    rcx = v12028;

    // 0x140661b4b: mov r8, rbx
    r8 = v12028;

    // 0x140661b5f: mov rax, r11
    rax = v12017;

    // 0x140661b62: xor rax, r14
    rax = v12057;

    // 0x140661b69: mov rcx, rax
    rcx = v12068;

    // 0x140661b70: mov r15, rax
    r15 = v12068;

    // 0x140661b77: shr r15, cl
    r15 = v12083;

    // 0x140661ba2: mov rbx, r11
    rbx = v12017;

    // 0x140661ba5: xor rbx, r9
    rbx = v12135;

    // 0x140661bac: mov rcx, rbx
    rcx = v12146;

    // 0x140661bb3: mov r14, rbx
    r14 = v12146;

    // 0x140661bba: shr r14, cl
    r14 = v12161;

    // 0x140661bd4: mov r9, qword ptr [rbp - 0x10]
    r9 = v10762;

    // 0x140661bd8: and r9d, edi
    r9 = t360;

    // 0x140661bdf: imul r13, r9
    r13 = t361;

    // 0x140661bf3: mov rbx, r11
    rbx = v12017;

    // 0x140661bf6: xor rbx, r9
    rbx = v12236;

    // 0x140661bfd: mov rcx, rbx
    rcx = v12247;

    // 0x140661c04: mov r14, rbx
    r14 = v12247;

    // 0x140661c15: mov ecx, edi
    rcx = t362;

    // 0x140661c17: and cl, al
    rcx = t363;

    // 0x140661c39: mov r14, r9
    r14 = v12320;

    // 0x140661c46: mov r9, r11
    r9 = v12017;

    // 0x140661c49: xor r9, rax
    r9 = v12329;

    // 0x140661c50: mov rcx, r9
    rcx = v12340;

    // 0x140661c57: mov r15, r9
    r15 = v12340;

    // 0x140661c6b: mov rax, r15
    rax = v12380;

    // 0x140661c71: sub rax, rsi
    rax = v12389;

    // 0x140661c74: sub rax, r10
    rax = t364;

    // 0x140661c77: sub rax, r13
    rax = t365;

    // 0x140661c84: add r8, rax
    r8 = t366;

    // 0x140661c91: mov rbx, qword ptr [rbp - 0x108]
    rbx = v8567;

    // 0x140661c98: xor rbx, rax
    rbx = t367;

    // 0x140661c9b: imul rbx, rax
    rbx = t368;

    // 0x140661c9f: mov rcx, rbx
    rcx = v12442;

    // 0x140661ca2: shr rcx, 0x3c
    rcx = t369;

    // 0x140661ca6: mov r9, rbx
    r9 = v12442;

    // 0x140661ca9: shr r9, 0x20
    r9 = t370;

    // 0x140661cad: shr r9, cl
    r9 = t371;

    // 0x140661cb0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9002;

    // 0x140661cb4: and ecx, edi
    rcx = t372;

    // 0x140661cb6: xor r9, rbx
    r9 = t373;

    // 0x140661cb9: imul r9, rax
    r9 = t374;

    // 0x140661cbd: xor r9, qword ptr [rbp - 0x110]
    r9 = t375;

    // 0x140661cc4: sub r9, rdx
    r9 = t376;

    // 0x140661cc7: sub r9, rsi
    r9 = v12499;

    // 0x140661cd2: sub r9, r10
    r9 = t377;

    // 0x140661cd5: sub r9, r13
    r9 = t378;

    // 0x140661cd8: sub r9, r8
    r9 = v12538;

    // 0x140661ce5: add rax, r9
    rax = t379;

    // 0x140661ce8: mov rdx, qword ptr [rbp - 8]
    rdx = v11909;

    // 0x140661cec: add rdx, qword ptr [rbp - 0xb8]
    rdx = t380;

    // 0x140661cf3: add rdx, r10
    rdx = t381;

    // 0x140661cf6: add rdx, r13
    rdx = t382;

    // 0x140661cf9: add rdx, r8
    rdx = v12582;

    // 0x140661cfc: imul rax, rcx
    rax = t383;

    // 0x140661d04: add rdx, rax
    rdx = t384;

    // 0x140661d0b: mov rax, qword ptr [rbp - 0x38]
    rax = v10305;

    // 0x140661d0f: mov r10, qword ptr [rbp - 0x28]
    r10 = v11576;

    // 0x140661d13: or rax, r10
    rax = v12632;

    // 0x140661d1a: mov r11, qword ptr [rbp - 0x58]
    r11 = v9917;

    // 0x140661d3e: add rsi, r11
    rsi = v12654;

    // 0x140661d41: sub r8, r11
    r8 = v12668;

    // 0x140661d44: mov rax, qword ptr [rbp - 0x130]
    rax = v8627;

    // 0x140661d4b: add rax, r8
    rax = v12688;

    // 0x140661d4e: or r14, qword ptr [rbp - 0x50]
    r14 = v11889;

    // 0x140661d52: or r14, qword ptr [rbp - 0x10]
    r14 = t385;

    // 0x140661d5a: imul rax, r14
    rax = t386;

    // 0x140661d5e: add rsi, rax
    rsi = v12723;

    // 0x140661d61: add r8, qword ptr [rbp - 0x60]
    r8 = v10917;

    // 0x140661d65: sub r8, rax
    r8 = t387;

    // 0x140661d68: imul r8, rcx
    r8 = t388;

    // 0x140661d76: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8427;

    // 0x140661d7a: mov r9, rdi
    r9 = v12757;

    // 0x140661d7d: xor r9, rax
    r9 = v12755;

    // 0x140661d84: mov rcx, r9
    rcx = v12768;

    // 0x140661d8b: mov rdx, r9
    rdx = v12768;

    // 0x140661d95: add r8, rsi
    r8 = t389;

    // 0x140661da9: mov rsi, rdi
    rsi = v12757;

    // 0x140661dac: xor rsi, rax
    rsi = v12816;

    // 0x140661db3: mov rcx, rsi
    rcx = v12827;

    // 0x140661dba: mov r13, rsi
    r13 = v12827;

    // 0x140661dd8: xor rax, qword ptr [rbp - 0x40]
    rax = t390;

    // 0x140661de6: sub rsi, rax
    rsi = t391;

    // 0x140661ded: add rsi, rax
    rsi = v12876;

    // 0x140661e0b: sub rax, rsi
    rax = t392;

    // 0x140661e18: add r9, rax
    r9 = t393;

    // 0x140661e25: mov r10, r11
    r10 = v12654;

    // 0x140661e28: xor r10, rax
    r10 = v12938;

    // 0x140661e2f: mov rcx, r10
    rcx = v12949;

    // 0x140661e36: mov r14, r10
    r14 = v12949;

    // 0x140661e51: mov rdi, r11
    rdi = v12654;

    // 0x140661e54: xor rdi, rax
    rdi = v12989;

    // 0x140661e5b: mov rcx, rdi
    rcx = v13000;

    // 0x140661e62: mov r10, rdi
    r10 = v13000;

    // 0x140661e87: imul r9, qword ptr [rbp - 0x78]
    r9 = v12930;

    // 0x140661e8c: lea rcx, [rsi + r9]
    rcx = t394;

    // 0x140661e90: sub rax, rcx
    rax = t395;

    // 0x140661e9d: add rdx, rax
    rdx = t396;

    // 0x140661ea0: mov rax, qword ptr [rbp - 0x140]
    rax = v8640;

    // 0x140661ea7: sub rax, rsi
    rax = t397;

    // 0x140661eaa: sub rax, r9
    rax = t398;

    // 0x140661ead: mov r11, qword ptr [rbp - 0x70]
    r11 = v10280;

    // 0x140661eb5: sub rax, rdx
    rax = v13094;

    // 0x140661eb8: mov rsi, rax
    rsi = v13108;

    // 0x140661ec5: add rax, rsi
    rax = t399;

    // 0x140661ec8: add rdx, rcx
    rdx = v13064;

    // 0x140661ed5: add r9, rdx
    r9 = t400;

    // 0x140661ed8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12705;

    // 0x140661edc: or rbx, qword ptr [rbp - 0x18]
    rbx = t401;

    // 0x140661ee0: imul rax, rbx
    rax = t402;

    // 0x140661ee4: add r9, rax
    r9 = t403;

    // 0x140661ee7: mov rax, r12
    rax = v11080;

    // 0x140661f01: add rcx, r12
    rcx = v13178;

    // 0x140661f11: mov rdx, qword ptr [rbp - 8]
    rdx = v12613;

    // 0x140661f15: lea rsi, [r14 + rdx]
    rsi = t404;

    // 0x140661f19: add rsi, 0xc13d8
    rsi = t405;

    // 0x140661f24: add rdx, r14
    rdx = t406;

    // 0x140661f40: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11388;

    // 0x140661f44: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v11147;

    // 0x140661f60: mov rdx, r12
    rdx = v13286;

    // 0x140661f6a: mov rcx, rdx
    rcx = v13304;

    // 0x140661f71: mov rax, rdx
    rax = v13304;

    // 0x140661f93: mov rcx, r12
    rcx = v13353;

    // 0x140661f9a: mov rsi, r12
    rsi = v13353;

    // 0x140661fc9: mov rsi, qword ptr [rbp - 0x148]
    rsi = v8653;

    // 0x140661fd0: sub rax, rsi
    rax = t407;

    // 0x140661fdd: add rcx, rax
    rcx = t408;

    // 0x140661ff6: add rsi, rcx
    rsi = v13415;

    // 0x140661ff9: sub rax, rsi
    rax = t409;

    // 0x140662006: add rdx, rax
    rdx = t410;

    // 0x14066201a: imul rdx, qword ptr [rbp - 0x78]
    rdx = v13470;

    // 0x14066201f: add rsi, rdx
    rsi = t411;

    // 0x140662022: sub r12, rsi
    r12 = t412;

    // 0x14066202f: add rax, r12
    rax = t413;

    // 0x140662032: add rdx, rcx
    rdx = v13491;

    // 0x140662039: add rdx, rax
    rdx = v13521;

    // 0x14066203c: add rax, rsi
    rax = v13495;

    // 0x14066203f: neg rdx
    rdx = t414;

    // 0x140662042: imul rdx, rbx
    rdx = t415;

    // 0x140662046: add rax, rdx
    rax = t416;

    // 0x140662049: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9946;

    // 0x140662050: or rcx, qword ptr [rbp - 0x120]
    rcx = v9711;

    // 0x140662057: or rcx, qword ptr [rbp - 0x128]
    rcx = v9806;

    // 0x140662061: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10258;

    // 0x140662072: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11516;

    // 0x14066208b: mov r12, qword ptr [rbp - 0x138]
    r12 = v7905;

    // 0x140662092: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13201;

    // 0x1406620b1: or rax, rbx
    rax = v13148;

    // 0x1406620be: imul rcx, rax
    rcx = t417;

    // 0x1406620cc: add rax, rcx
    rax = t418;

    // 0x1406620cf: imul rax, qword ptr [rbp - 0xb0]
    rax = t419;

    // 0x1406620e9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7957;

    // 0x1406620ed: xor rax, rcx
    rax = t420;

    // 0x1406620f0: not cl
    rcx = t421;

    // 0x1406620f2: movzx ecx, cl
    rcx = t422;

    // 0x1406620f5: and ecx, 1
    rcx = t423;

    // 0x1406620f8: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7985;

    // 0x1406620ff: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12474;

    // 0x140662103: or rdx, rdi
    rdx = t424;

    // 0x140662106: or rdx, rcx
    rdx = t425;

    // 0x140662109: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8427;

    // 0x14066210d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10917;

    // 0x140662111: sub rcx, rsi
    rcx = v13768;

    // 0x140662114: or rdx, qword ptr [rbp - 0x48]
    rdx = v13761;

    // 0x140662118: mov r11, qword ptr [rbp - 0x10]
    r11 = v12205;

    // 0x14066211c: or rdx, r11
    rdx = t426;

    // 0x140662123: add rdx, rsi
    rdx = v13770;

    // 0x140662138: mov r9, qword ptr [rbp - 0x150]
    r9 = v8718;

    // 0x14066213f: sub rcx, r9
    rcx = t427;

    // 0x140662162: add r9, rcx
    r9 = v13821;

    // 0x140662165: sub rdx, r9
    rdx = t428;

    // 0x140662172: add r8, rdx
    r8 = t429;

    // 0x140662186: mov rbx, qword ptr [rbp - 0x78]
    rbx = v10008;

    // 0x14066218a: imul r8, rbx
    r8 = v13868;

    // 0x14066218e: lea rsi, [r9 + r8]
    rsi = t430;

    // 0x140662192: mov r10, r9
    r10 = v13850;

    // 0x140662195: sub rdx, rsi
    rdx = t431;

    // 0x1406621a2: add r9, rdx
    r9 = t432;

    // 0x1406621aa: add rcx, r8
    rcx = v13891;

    // 0x1406621ad: add rcx, r9
    rcx = v13921;

    // 0x1406621b0: neg rcx
    rcx = t433;

    // 0x1406621b3: imul rcx, qword ptr [rbp - 0x20]
    rcx = t434;

    // 0x1406621b8: sub rax, r10
    rax = t435;

    // 0x1406621bb: sub rax, r8
    rax = t436;

    // 0x1406621be: sub rax, r9
    rax = v13957;

    // 0x1406621c1: sub rax, rcx
    rax = t437;

    // 0x1406621ce: add rdx, rax
    rdx = t438;

    // 0x1406621d1: add r9, rsi
    r9 = v13895;

    // 0x1406621d4: add r9, rcx
    r9 = t439;

    // 0x1406621d7: imul rdx, rdi
    rdx = t440;

    // 0x1406621db: add r9, rdx
    r9 = t441;

    // 0x1406621f0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8614;

    // 0x1406621f7: sub rax, r9
    rax = t442;

    // 0x1406621fa: mov r13, qword ptr [rbp - 0x38]
    r13 = v12636;

    // 0x1406621fe: imul rax, r13
    rax = v14034;

    // 0x14066220c: sub rcx, rax
    rcx = t443;

    // 0x14066220f: mov r10, qword ptr [rbp - 0x50]
    r10 = v11889;

    // 0x140662213: imul rcx, r10
    rcx = t444;

    // 0x140662217: lea rdx, [rax + rcx]
    rdx = t445;

    // 0x140662225: sub r8, rdx
    r8 = t446;

    // 0x140662228: sub r8, r9
    r8 = t447;

    // 0x14066222b: sub r15, rdx
    r15 = t448;

    // 0x14066222e: imul r8, r11
    r8 = t449;

    // 0x140662232: sub r15, r8
    r15 = t450;

    // 0x14066223f: add rdx, r15
    rdx = t451;

    // 0x140662242: add rax, r9
    rax = t452;

    // 0x140662245: add rax, rcx
    rax = t453;

    // 0x140662248: add rax, r8
    rax = t454;

    // 0x140662255: add rcx, rax
    rcx = t455;

    // 0x140662258: mov r8, qword ptr [rbp - 0x48]
    r8 = v12327;

    // 0x140662260: add rcx, rdx
    rcx = v14140;

    // 0x14066226b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11403;

    // 0x140662272: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11605;

    // 0x140662289: imul rax, rbx
    rax = v14187;

    // 0x140662290: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11698;

    // 0x1406622ac: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11801;

    // 0x1406622bd: sub rdx, rcx
    rdx = v14241;

    // 0x1406622c0: mov rsi, rdx
    rsi = v14249;

    // 0x1406622d0: add rax, r9
    rax = t456;

    // 0x1406622d3: add rax, rcx
    rax = v14269;

    // 0x1406622e0: add rcx, rax
    rcx = t457;

    // 0x1406622e3: imul rdx, r11
    rdx = t458;

    // 0x1406622e7: add rcx, rdx
    rcx = t459;

    // 0x1406622fc: mov rdx, r13
    rdx = v14042;

    // 0x1406622ff: imul rax, r13
    rax = v14318;

    // 0x140662306: imul r14, r10
    r14 = t460;

    // 0x140662314: imul rdx, rcx
    rdx = v14338;

    // 0x140662318: sub rax, r14
    rax = t461;

    // 0x14066231b: add rcx, rax
    rcx = t462;

    // 0x14066231e: imul rcx, r11
    rcx = t463;

    // 0x140662322: sub rax, rcx
    rax = t464;

    // 0x14066232f: add rsi, rax
    rsi = t465;

    // 0x140662336: sub rax, rsi
    rax = v14364;

    // 0x140662343: add r8, rax
    r8 = t466;

    // 0x140662346: imul r8, qword ptr [rbp - 0x18]
    r8 = t467;

    // 0x14066234b: mov rax, qword ptr [rbp - 0x98]
    rax = v7942;

    // 0x140662352: mov rdi, qword ptr [rbp - 8]
    rdi = v13220;

    // 0x140662356: add rax, rdi
    rax = t468;

    // 0x140662359: add rax, 0xc13d8
    rax = t469;

    // 0x14066235f: add r14, rdx
    r14 = t470;

    // 0x140662362: add r14, rcx
    r14 = t471;

    // 0x140662365: add r14, rsi
    r14 = v14436;

    // 0x140662368: add r14, r8
    r14 = t472;

    // 0x140662375: add rcx, r14
    rcx = t473;

    // 0x140662378: add rcx, rax
    rcx = t474;

    // 0x140662382: pop rbp
    rbp = v7915;

    // 0x1403ad7af: mov rsp, r12
    rsp = v13628;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12797;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13159;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6744;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13561;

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
    r9 = v7262;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13800;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7378;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7436;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7469;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7555;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14011;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14560;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14504;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14504;

    // 0x1401b0898: imul rdx, rax
    rdx = t475;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14634;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t476;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14634;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t477;

    // 0x1401b08aa: shr rbx, cl
    rbx = t478;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t479;

    // 0x1401b08b0: imul rbx, rax
    rbx = t480;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t481;

    // 0x1401b08c1: imul rax, rbx
    rax = t482;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t483;

    // 0x1401b08d2: xor rcx, rax
    rcx = t484;

    // 0x1401b08df: imul rax, rbx
    rax = t485;

    // 0x1401b08ed: xor r8, rax
    r8 = t486;

    // 0x1401b08fa: imul rax, rbx
    rax = t487;

    // 0x1401b0905: sub r9, rax
    r9 = t488;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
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
    *(uint8_t*)0x7fff001fee77 = t496;
    *(uint8_t*)0x7fff001fee76 = t497;
    *(uint8_t*)0x7fff001fee75 = t498;
    *(uint8_t*)0x7fff001fee74 = t499;
    *(uint8_t*)0x7fff001fee73 = t500;
    *(uint8_t*)0x7fff001fee72 = t501;
    *(uint8_t*)0x7fff001fee71 = t502;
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
    *(uint8_t*)0x7fff001fee97 = t503;
    *(uint8_t*)0x7fff001fee96 = t504;
    *(uint8_t*)0x7fff001fee95 = t505;
    *(uint8_t*)0x7fff001fee94 = t506;
    *(uint8_t*)0x7fff001fee93 = t507;
    *(uint8_t*)0x7fff001fee92 = t508;
    *(uint8_t*)0x7fff001fee91 = t509;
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
    *(uint8_t*)0x7fff001feecf = t510;
    *(uint8_t*)0x7fff001feece = t511;
    *(uint8_t*)0x7fff001feecd = t512;
    *(uint8_t*)0x7fff001feecc = t513;
    *(uint8_t*)0x7fff001feecb = t514;
    *(uint8_t*)0x7fff001feeca = t515;
    *(uint8_t*)0x7fff001feec9 = t516;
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
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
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
    *(uint8_t*)0x7fff001fef2f = t524;
    *(uint8_t*)0x7fff001fef2e = t525;
    *(uint8_t*)0x7fff001fef2d = t526;
    *(uint8_t*)0x7fff001fef2c = t527;
    *(uint8_t*)0x7fff001fef2b = t528;
    *(uint8_t*)0x7fff001fef2a = t529;
    *(uint8_t*)0x7fff001fef29 = t530;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t531;
    *(uint8_t*)0x7fff001fef3e = t532;
    *(uint8_t*)0x7fff001fef3d = t533;
    *(uint8_t*)0x7fff001fef3c = t534;
    *(uint8_t*)0x7fff001fef3b = t535;
    *(uint8_t*)0x7fff001fef3a = t536;
    *(uint8_t*)0x7fff001fef39 = t537;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t538;
    *(uint8_t*)0x7fff001fef46 = t539;
    *(uint8_t*)0x7fff001fef45 = t540;
    *(uint8_t*)0x7fff001fef44 = t541;
    *(uint8_t*)0x7fff001fef43 = t542;
    *(uint8_t*)0x7fff001fef42 = t543;
    *(uint8_t*)0x7fff001fef41 = t544;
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
    *(uint8_t*)0x7fff001fef67 = t545;
    *(uint8_t*)0x7fff001fef66 = t546;
    *(uint8_t*)0x7fff001fef65 = t547;
    *(uint8_t*)0x7fff001fef64 = t548;
    *(uint8_t*)0x7fff001fef63 = t549;
    *(uint8_t*)0x7fff001fef62 = t550;
    *(uint8_t*)0x7fff001fef61 = t551;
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
    *(uint8_t*)0x7fff001fef97 = t552;
    *(uint8_t*)0x7fff001fef96 = t553;
    *(uint8_t*)0x7fff001fef95 = t554;
    *(uint8_t*)0x7fff001fef94 = t555;
    *(uint8_t*)0x7fff001fef93 = t556;
    *(uint8_t*)0x7fff001fef92 = t557;
    *(uint8_t*)0x7fff001fef91 = t558;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t559;
    *(uint8_t*)0x7fff001fef9e = t560;
    *(uint8_t*)0x7fff001fef9d = t561;
    *(uint8_t*)0x7fff001fef9c = t562;
    *(uint8_t*)0x7fff001fef9b = t563;
    *(uint8_t*)0x7fff001fef9a = t564;
    *(uint8_t*)0x7fff001fef99 = t565;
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
    *(uint8_t*)0x7fff001fefb7 = t566;
    *(uint8_t*)0x7fff001fefb6 = t567;
    *(uint8_t*)0x7fff001fefb5 = t568;
    *(uint8_t*)0x7fff001fefb4 = t569;
    *(uint8_t*)0x7fff001fefb3 = t570;
    *(uint8_t*)0x7fff001fefb2 = t571;
    *(uint8_t*)0x7fff001fefb1 = t572;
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

    // 0x14039a8f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bba270: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bba281: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141774c1d: push rbp
    *(uint8_t*)0x7fff001fee37 = t545;
    *(uint8_t*)0x7fff001fee36 = t546;
    *(uint8_t*)0x7fff001fee35 = t547;
    *(uint8_t*)0x7fff001fee34 = t548;
    *(uint8_t*)0x7fff001fee33 = t549;
    *(uint8_t*)0x7fff001fee32 = t550;
    *(uint8_t*)0x7fff001fee31 = t551;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141774c30: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x141774c4b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8fc70cf0a510ea2f;

    // 0x141774c51: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2824;

    // 0x141774c64: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8fc70cf0a510ea30;

    // 0x141774c6a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x141774c97: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2884;

    // 0x141774cc8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2940;

    // 0x141774cd3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t573;
    *(uint8_t*)0x7fff001fed6e = t574;
    *(uint8_t*)0x7fff001fed6d = t575;
    *(uint8_t*)0x7fff001fed6c = t576;
    *(uint8_t*)0x7fff001fed6b = t577;
    *(uint8_t*)0x7fff001fed6a = t578;
    *(uint8_t*)0x7fff001fed69 = t579;
    *(uint64_t*)0x7fff001fed68 = v2867;

    // 0x141774ce2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2976;

    // 0x141774cfa: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2998;

    // 0x141774d24: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141774d2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141774d35: cmp rax, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x141774d38: lea esi, [r12 + r15]
    *(bytes<0>*)<sym> = t581;

    // 0x141774d3c: adc r12d, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x141774d63: dec r12d
    *(bytes<0>*)<sym> = t583;

    // 0x141774d66: shr r12d, 0x1d
    *(bytes<0>*)<sym> = t584;

    // 0x141774d6a: and r12d, 1
    *(bytes<0>*)<sym> = t585;

    // 0x141774d97: mov r15d, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x141774e81: movzx eax, r14b
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x141774ea1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6341ddcbedbb465f;

    // 0x141774eb5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6341ddcbedbb4660;

    // 0x141774ef8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5574e28b6da70461;

    // 0x141774f0c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5574e28b6da70462;

    // 0x141774f41: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3702;

    // 0x141774f49: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t589;
    *(uint8_t*)0x7fff001fedae = t590;
    *(uint8_t*)0x7fff001fedad = t591;
    *(uint8_t*)0x7fff001fedac = t592;
    *(uint8_t*)0x7fff001fedab = t593;
    *(uint8_t*)0x7fff001fedaa = t594;
    *(uint8_t*)0x7fff001feda9 = t595;
    *(uint64_t*)0x7fff001feda8 = v3715;

    // 0x141774f54: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t596;
    *(uint8_t*)0x7fff001fed9e = t597;
    *(uint8_t*)0x7fff001fed9d = t598;
    *(uint8_t*)0x7fff001fed9c = t599;
    *(uint8_t*)0x7fff001fed9b = t600;
    *(uint8_t*)0x7fff001fed9a = t601;
    *(uint8_t*)0x7fff001fed99 = t602;
    *(uint64_t*)0x7fff001fed98 = v3728;

    // 0x141774f5f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3741;

    // 0x141774f67: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t603;
    *(uint8_t*)0x7fff001fed06 = t604;
    *(uint8_t*)0x7fff001fed05 = t605;
    *(uint8_t*)0x7fff001fed04 = t606;
    *(uint8_t*)0x7fff001fed03 = t607;
    *(uint8_t*)0x7fff001fed02 = t608;
    *(uint8_t*)0x7fff001fed01 = t609;
    *(uint64_t*)0x7fff001fed00 = v3754;

    // 0x141774f75: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3767;

    // 0x141774f83: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t610;
    *(uint8_t*)0x7fff001feda6 = t611;
    *(uint8_t*)0x7fff001feda5 = t612;
    *(uint8_t*)0x7fff001feda4 = t613;
    *(uint8_t*)0x7fff001feda3 = t614;
    *(uint8_t*)0x7fff001feda2 = t615;
    *(uint8_t*)0x7fff001feda1 = t616;
    *(uint64_t*)0x7fff001feda0 = v3780;

    // 0x141774f91: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t617;
    *(uint8_t*)0x7fff001fecfe = t618;
    *(uint8_t*)0x7fff001fecfd = t619;
    *(uint8_t*)0x7fff001fecfc = t620;
    *(uint8_t*)0x7fff001fecfb = t621;
    *(uint8_t*)0x7fff001fecfa = t622;
    *(uint8_t*)0x7fff001fecf9 = t623;
    *(uint64_t*)0x7fff001fecf8 = v3793;

    // 0x141774f9f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t624;
    *(uint8_t*)0x7fff001fecf6 = t625;
    *(uint8_t*)0x7fff001fecf5 = t626;
    *(uint8_t*)0x7fff001fecf4 = t627;
    *(uint8_t*)0x7fff001fecf3 = t628;
    *(uint8_t*)0x7fff001fecf2 = t629;
    *(uint8_t*)0x7fff001fecf1 = t630;
    *(uint64_t*)0x7fff001fecf0 = v3806;

    // 0x141774fad: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t631;
    *(uint8_t*)0x7fff001fecee = t632;
    *(uint8_t*)0x7fff001feced = t633;
    *(uint8_t*)0x7fff001fecec = t634;
    *(uint8_t*)0x7fff001feceb = t635;
    *(uint8_t*)0x7fff001fecea = t636;
    *(uint8_t*)0x7fff001fece9 = t637;
    *(uint64_t*)0x7fff001fece8 = v3819;

    // 0x141774fc2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t638;
    *(uint8_t*)0x7fff001fed96 = t639;
    *(uint8_t*)0x7fff001fed95 = t640;
    *(uint8_t*)0x7fff001fed94 = t641;
    *(uint8_t*)0x7fff001fed93 = t642;
    *(uint8_t*)0x7fff001fed92 = t643;
    *(uint8_t*)0x7fff001fed91 = t644;
    *(uint64_t*)0x7fff001fed90 = v3834;

    // 0x141774fcd: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3847;

    // 0x141774fdd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t645;
    *(uint8_t*)0x7fff001fee0e = t646;
    *(uint8_t*)0x7fff001fee0d = t647;
    *(uint8_t*)0x7fff001fee0c = t648;
    *(uint8_t*)0x7fff001fee0b = t649;
    *(uint8_t*)0x7fff001fee0a = t650;
    *(uint8_t*)0x7fff001fee09 = t651;
    *(uint64_t*)0x7fff001fee08 = v3520;

    // 0x141775000: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141775165: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3651;

    // 0x1417751b4: cmp r12, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x1417751bb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4459;

    // 0x1417751f0: and edi, ebx
    *(bytes<0>*)<sym> = t653;

    // 0x14177523c: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t654;
    *(uint8_t*)0x7fff001fedee = t655;
    *(uint8_t*)0x7fff001feded = t656;
    *(uint8_t*)0x7fff001fedec = t657;
    *(uint8_t*)0x7fff001fedeb = t658;
    *(uint8_t*)0x7fff001fedea = t659;
    *(uint8_t*)0x7fff001fede9 = t660;
    *(uint64_t*)0x7fff001fede8 = v4526;

    // 0x14177525c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4648;

    // 0x1417752db: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4795;

    // 0x14177534b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4935;

    // 0x141775367: movzx eax, al
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x14177536a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t663;
    *(uint8_t*)0x7fff001fed86 = t664;
    *(uint8_t*)0x7fff001fed85 = t665;
    *(uint8_t*)0x7fff001fed84 = t666;
    *(uint8_t*)0x7fff001fed83 = t667;
    *(uint8_t*)0x7fff001fed82 = t668;
    *(uint8_t*)0x7fff001fed81 = t669;
    *(uint64_t*)0x7fff001fed80 = v4978;

    // 0x14177537f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4999;

    // 0x141775405: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5063;

    // 0x141775438: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x32782d66a745c9d6;

    // 0x141775450: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5239;

    // 0x141775483: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5310;

    // 0x1417755af: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5660;

    // 0x1417755f4: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v5746;

    // 0x141775625: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t670;
    *(uint8_t*)0x7fff001fed16 = t671;
    *(uint8_t*)0x7fff001fed15 = t672;
    *(uint8_t*)0x7fff001fed14 = t673;
    *(uint8_t*)0x7fff001fed13 = t674;
    *(uint8_t*)0x7fff001fed12 = t675;
    *(uint8_t*)0x7fff001fed11 = t676;
    *(uint64_t*)0x7fff001fed10 = v5820;

    // 0x14177564f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t677;
    *(uint8_t*)0x7fff001fed26 = t678;
    *(uint8_t*)0x7fff001fed25 = t679;
    *(uint8_t*)0x7fff001fed24 = t680;
    *(uint8_t*)0x7fff001fed23 = t681;
    *(uint8_t*)0x7fff001fed22 = t682;
    *(uint8_t*)0x7fff001fed21 = t683;
    *(uint64_t*)0x7fff001fed20 = v5885;

    // 0x141775678: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v4795;

    // 0x1417756a2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t684;
    *(uint8_t*)0x7fff001fee26 = t685;
    *(uint8_t*)0x7fff001fee25 = t686;
    *(uint8_t*)0x7fff001fee24 = t687;
    *(uint8_t*)0x7fff001fee23 = t667;
    *(uint8_t*)0x7fff001fee22 = t668;
    *(uint8_t*)0x7fff001fee21 = t669;
    *(uint64_t*)0x7fff001fee20 = v5956;

    // 0x14177571a: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5695;

    // 0x141775729: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t688;
    *(uint8_t*)0x7fff001fee46 = t689;
    *(uint8_t*)0x7fff001fee45 = t690;
    *(uint8_t*)0x7fff001fee44 = t691;
    *(uint8_t*)0x7fff001fee43 = t692;
    *(uint8_t*)0x7fff001fee42 = t693;
    *(uint8_t*)0x7fff001fee41 = t694;
    *(uint64_t*)0x7fff001fee40 = v5893;

    // 0x14177572c: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t695;
    *(uint8_t*)0x7fff001fee4e = t696;
    *(uint8_t*)0x7fff001fee4d = t697;
    *(uint8_t*)0x7fff001fee4c = t698;
    *(uint8_t*)0x7fff001fee4b = t699;
    *(uint8_t*)0x7fff001fee4a = t700;
    *(uint8_t*)0x7fff001fee49 = t701;
    *(uint64_t*)0x7fff001fee48 = v6140;

    // 0x141775748: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t702;
    *(uint8_t*)0x7fff001fedae = t703;
    *(uint8_t*)0x7fff001fedad = t704;
    *(uint8_t*)0x7fff001fedac = t705;
    *(uint8_t*)0x7fff001fedab = t706;
    *(uint8_t*)0x7fff001fedaa = t707;
    *(uint8_t*)0x7fff001feda9 = t708;
    *(uint64_t*)0x7fff001feda8 = v6187;

    // 0x141775772: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t709;
    *(uint8_t*)0x7fff001fedc6 = t710;
    *(uint8_t*)0x7fff001fedc5 = t711;
    *(uint8_t*)0x7fff001fedc4 = t712;
    *(uint8_t*)0x7fff001fedc3 = t713;
    *(uint8_t*)0x7fff001fedc2 = t714;
    *(uint8_t*)0x7fff001fedc1 = t715;
    *(uint64_t*)0x7fff001fedc0 = v6222;

    // 0x141775780: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t716;
    *(uint8_t*)0x7fff001fedce = t717;
    *(uint8_t*)0x7fff001fedcd = t718;
    *(uint8_t*)0x7fff001fedcc = t719;
    *(uint8_t*)0x7fff001fedcb = t720;
    *(uint8_t*)0x7fff001fedca = t721;
    *(uint8_t*)0x7fff001fedc9 = t722;
    *(uint64_t*)0x7fff001fedc8 = v6247;

    // 0x14177579c: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v6284;

    // 0x1417757ad: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t723;
    *(uint8_t*)0x7fff001fed56 = t724;
    *(uint8_t*)0x7fff001fed55 = t725;
    *(uint8_t*)0x7fff001fed54 = t726;
    *(uint8_t*)0x7fff001fed53 = t727;
    *(uint8_t*)0x7fff001fed52 = t728;
    *(uint8_t*)0x7fff001fed51 = t729;
    *(uint64_t*)0x7fff001fed50 = v6315;

    // 0x1417757bd: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6339;

    // 0x1417757cd: movzx eax, al
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x1417757d3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t732;
    *(uint8_t*)0x7fff001fee0e = t733;
    *(uint8_t*)0x7fff001fee0d = t734;
    *(uint8_t*)0x7fff001fee0c = t735;
    *(uint8_t*)0x7fff001fee0b = t736;
    *(uint8_t*)0x7fff001fee0a = t737;
    *(uint8_t*)0x7fff001fee09 = t738;
    *(uint64_t*)0x7fff001fee08 = v6377;

    // 0x14177580b: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t739;
    *(uint8_t*)0x7fff001fed8e = t740;
    *(uint8_t*)0x7fff001fed8d = t741;
    *(uint8_t*)0x7fff001fed8c = t742;
    *(uint8_t*)0x7fff001fed8b = t743;
    *(uint8_t*)0x7fff001fed8a = t744;
    *(uint8_t*)0x7fff001fed89 = t745;
    *(uint64_t*)0x7fff001fed88 = v6441;

    // 0x141775816: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t746;
    *(uint8_t*)0x7fff001feda6 = t747;
    *(uint8_t*)0x7fff001feda5 = t748;
    *(uint8_t*)0x7fff001feda4 = t749;
    *(uint8_t*)0x7fff001feda3 = t750;
    *(uint8_t*)0x7fff001feda2 = t751;
    *(uint8_t*)0x7fff001feda1 = t752;
    *(uint64_t*)0x7fff001feda0 = v6460;

    // 0x141775832: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6486;

    // 0x141775871: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6535;

    // 0x1417758b2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6596;

    // 0x141775911: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t753;
    *(uint8_t*)0x7fff001fee76 = t754;
    *(uint8_t*)0x7fff001fee75 = t755;
    *(uint8_t*)0x7fff001fee74 = t756;
    *(uint8_t*)0x7fff001fee73 = t757;
    *(uint8_t*)0x7fff001fee72 = t758;
    *(uint8_t*)0x7fff001fee71 = t759;
    *(uint64_t*)0x7fff001fee70 = v6707;

    // 0x141775936: mov qword ptr [rcx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t760;
    *(uint8_t*)0x7fff001fee8e = t761;
    *(uint8_t*)0x7fff001fee8d = t762;
    *(uint8_t*)0x7fff001fee8c = t763;
    *(uint8_t*)0x7fff001fee8b = t764;
    *(uint8_t*)0x7fff001fee8a = t765;
    *(uint8_t*)0x7fff001fee89 = t766;
    *(uint64_t*)0x7fff001fee88 = v6744;

    // 0x141775941: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6761;

    // 0x141775959: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t767;
    *(uint8_t*)0x7fff001fed4e = t768;
    *(uint8_t*)0x7fff001fed4d = t769;
    *(uint8_t*)0x7fff001fed4c = t770;
    *(uint8_t*)0x7fff001fed4b = t771;
    *(uint8_t*)0x7fff001fed4a = t772;
    *(uint8_t*)0x7fff001fed49 = t773;
    *(uint64_t*)0x7fff001fed48 = v6798;

    // 0x14177598f: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6863;

    // 0x141775999: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t774;
    *(uint8_t*)0x7fff001fedbe = t775;
    *(uint8_t*)0x7fff001fedbd = t776;
    *(uint8_t*)0x7fff001fedbc = t777;
    *(uint8_t*)0x7fff001fedbb = t778;
    *(uint8_t*)0x7fff001fedba = t779;
    *(uint8_t*)0x7fff001fedb9 = t780;
    *(uint64_t*)0x7fff001fedb8 = v6878;

    // 0x1417759b8: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6919;

    // 0x1417759d3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t781;
    *(uint8_t*)0x7fff001fedf6 = t782;
    *(uint8_t*)0x7fff001fedf5 = t783;
    *(uint8_t*)0x7fff001fedf4 = t784;
    *(uint8_t*)0x7fff001fedf3 = t785;
    *(uint8_t*)0x7fff001fedf2 = t786;
    *(uint8_t*)0x7fff001fedf1 = t787;
    *(uint64_t*)0x7fff001fedf0 = v6948;

    // 0x1417759eb: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t788;
    *(uint8_t*)0x7fff001fed9e = t789;
    *(uint8_t*)0x7fff001fed9d = t790;
    *(uint8_t*)0x7fff001fed9c = t791;
    *(uint8_t*)0x7fff001fed9b = t792;
    *(uint8_t*)0x7fff001fed9a = t793;
    *(uint8_t*)0x7fff001fed99 = t794;
    *(uint64_t*)0x7fff001fed98 = v6981;

    // 0x141775a0e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t795;
    *(uint8_t*)0x7fff001fed5e = t796;
    *(uint8_t*)0x7fff001fed5d = t797;
    *(uint8_t*)0x7fff001fed5c = t798;
    *(uint8_t*)0x7fff001fed5b = t799;
    *(uint8_t*)0x7fff001fed5a = t800;
    *(uint8_t*)0x7fff001fed59 = t801;
    *(uint64_t*)0x7fff001fed58 = v7032;

    // 0x141775a29: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7065;

    // 0x141775a44: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t802;
    *(uint8_t*)0x7fff001fedd6 = t803;
    *(uint8_t*)0x7fff001fedd5 = t804;
    *(uint8_t*)0x7fff001fedd4 = t805;
    *(uint8_t*)0x7fff001fedd3 = t806;
    *(uint8_t*)0x7fff001fedd2 = t807;
    *(uint8_t*)0x7fff001fedd1 = t808;
    *(uint64_t*)0x7fff001fedd0 = v7100;

    // 0x141775ab0: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t809;
    *(uint8_t*)0x7fff001fee96 = t810;
    *(uint8_t*)0x7fff001fee95 = t811;
    *(uint8_t*)0x7fff001fee94 = t812;
    *(uint8_t*)0x7fff001fee93 = t813;
    *(uint8_t*)0x7fff001fee92 = t814;
    *(uint8_t*)0x7fff001fee91 = t815;
    *(uint64_t*)0x7fff001fee90 = v7203;

    // 0x141775ada: mov qword ptr [r11 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v7247;

    // 0x141775ae8: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t816;
    *(uint8_t*)0x7fff001fef2e = t817;
    *(uint8_t*)0x7fff001fef2d = t818;
    *(uint8_t*)0x7fff001fef2c = t819;
    *(uint8_t*)0x7fff001fef2b = t820;
    *(uint8_t*)0x7fff001fef2a = t821;
    *(uint8_t*)0x7fff001fef29 = t822;
    *(uint64_t*)0x7fff001fef28 = v7262;

    // 0x141775b25: mov qword ptr [r11 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7343;

    // 0x141775b50: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t823;
    *(uint8_t*)0x7fff001fef3e = t824;
    *(uint8_t*)0x7fff001fef3d = t825;
    *(uint8_t*)0x7fff001fef3c = t826;
    *(uint8_t*)0x7fff001fef3b = t827;
    *(uint8_t*)0x7fff001fef3a = t828;
    *(uint8_t*)0x7fff001fef39 = t829;
    *(uint64_t*)0x7fff001fef38 = v7378;

    // 0x141775b81: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7436;

    // 0x141775b99: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7469;

    // 0x141775be4: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t830;
    *(uint8_t*)0x7fff001fef9e = t831;
    *(uint8_t*)0x7fff001fef9d = t832;
    *(uint8_t*)0x7fff001fef9c = t833;
    *(uint8_t*)0x7fff001fef9b = t834;
    *(uint8_t*)0x7fff001fef9a = t835;
    *(uint8_t*)0x7fff001fef99 = t836;
    *(uint64_t*)0x7fff001fef98 = v7555;

    // 0x141775c1d: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t837;
    *(uint8_t*)0x7fff001fefb6 = t838;
    *(uint8_t*)0x7fff001fefb5 = t839;
    *(uint8_t*)0x7fff001fefb4 = t840;
    *(uint8_t*)0x7fff001fefb3 = t841;
    *(uint8_t*)0x7fff001fefb2 = t842;
    *(uint8_t*)0x7fff001fefb1 = t843;
    *(uint64_t*)0x7fff001fefb0 = v7614;

    // 0x141775c75: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t844;
    *(uint8_t*)0x7fff001fefde = t845;
    *(uint8_t*)0x7fff001fefdd = t846;
    *(uint8_t*)0x7fff001fefdc = t847;
    *(uint8_t*)0x7fff001fefdb = t848;
    *(uint8_t*)0x7fff001fefda = t849;
    *(uint8_t*)0x7fff001fefd9 = t850;
    *(uint64_t*)0x7fff001fefd8 = v7719;

    // 0x141775cc3: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t851;
    *(uint8_t*)0x7fff001fefe6 = t852;
    *(uint8_t*)0x7fff001fefe5 = t853;
    *(uint8_t*)0x7fff001fefe4 = t854;
    *(uint8_t*)0x7fff001fefe3 = t855;
    *(uint8_t*)0x7fff001fefe2 = t856;
    *(uint8_t*)0x7fff001fefe1 = t857;
    *(uint64_t*)0x7fff001fefe0 = v7796;

    // 0x140660e2a: push rbp
    *(uint8_t*)0x7fff001fee37 = t858;
    *(uint8_t*)0x7fff001fee36 = t859;
    *(uint8_t*)0x7fff001fee35 = t860;
    *(uint8_t*)0x7fff001fee34 = t861;
    *(uint8_t*)0x7fff001fee33 = t862;
    *(uint8_t*)0x7fff001fee32 = t863;
    *(uint8_t*)0x7fff001fee31 = t864;
    *(uint64_t*)0x7fff001fee30 = v7915;

    // 0x140660e3d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v7942;

    // 0x140660e6d: cmp r8, rax
    *(bytes<0>*)<sym> = t865;

    // 0x140660e74: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7985;

    // 0x140660e87: cmp r8, rax
    *(bytes<0>*)<sym> = t866;

    // 0x140660e8e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8015;

    // 0x140660ed9: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t867;
    *(uint8_t*)0x7fff001fee2e = t868;
    *(uint8_t*)0x7fff001fee2d = t869;
    *(uint8_t*)0x7fff001fee2c = t870;
    *(uint8_t*)0x7fff001fee2b = t871;
    *(uint8_t*)0x7fff001fee2a = t872;
    *(uint8_t*)0x7fff001fee29 = t873;
    *(uint64_t*)0x7fff001fee28 = v8091;

    // 0x140660edd: mov ecx, r8d
    *(bytes<0>*)<sym> = t874;

    // 0x140660ee3: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t875;
    *(uint8_t*)0x7fff001fedf6 = t876;
    *(uint8_t*)0x7fff001fedf5 = t877;
    *(uint8_t*)0x7fff001fedf4 = t878;
    *(uint8_t*)0x7fff001fedf3 = t879;
    *(uint8_t*)0x7fff001fedf2 = t880;
    *(uint8_t*)0x7fff001fedf1 = t881;
    *(uint64_t*)0x7fff001fedf0 = v7957;

    // 0x140660f71: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfffffff851a9b4dd;

    // 0x140660f80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140660f8a: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x3aeaf6ced;

    // 0x140660fdf: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140661005: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8427;

    // 0x140661010: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140661013: adc ebx, eax
    *(bytes<0>*)<sym> = t882;

    // 0x140661045: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t883;
    *(uint8_t*)0x7fff001fed7e = t884;
    *(uint8_t*)0x7fff001fed7d = t885;
    *(uint8_t*)0x7fff001fed7c = t886;
    *(uint8_t*)0x7fff001fed7b = t887;
    *(uint8_t*)0x7fff001fed7a = t888;
    *(uint8_t*)0x7fff001fed79 = t889;
    *(uint64_t*)0x7fff001fed78 = v8614;

    // 0x140661051: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t890;
    *(uint8_t*)0x7fff001fed06 = t891;
    *(uint8_t*)0x7fff001fed05 = t892;
    *(uint8_t*)0x7fff001fed04 = t893;
    *(uint8_t*)0x7fff001fed03 = t894;
    *(uint8_t*)0x7fff001fed02 = t895;
    *(uint8_t*)0x7fff001fed01 = t896;
    *(uint64_t*)0x7fff001fed00 = v8627;

    // 0x14066105d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t897;
    *(uint8_t*)0x7fff001fecf6 = t898;
    *(uint8_t*)0x7fff001fecf5 = t899;
    *(uint8_t*)0x7fff001fecf4 = t900;
    *(uint8_t*)0x7fff001fecf3 = t901;
    *(uint8_t*)0x7fff001fecf2 = t902;
    *(uint8_t*)0x7fff001fecf1 = t903;
    *(uint64_t*)0x7fff001fecf0 = v8640;

    // 0x140661069: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t904;
    *(uint8_t*)0x7fff001fecee = t905;
    *(uint8_t*)0x7fff001feced = t906;
    *(uint8_t*)0x7fff001fecec = t907;
    *(uint8_t*)0x7fff001feceb = t908;
    *(uint8_t*)0x7fff001fecea = t909;
    *(uint8_t*)0x7fff001fece9 = t910;
    *(uint64_t*)0x7fff001fece8 = v8653;

    // 0x140661078: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t911;
    *(uint8_t*)0x7fff001fee06 = t912;
    *(uint8_t*)0x7fff001fee05 = t913;
    *(uint8_t*)0x7fff001fee04 = t914;
    *(uint8_t*)0x7fff001fee03 = t915;
    *(uint8_t*)0x7fff001fee02 = t916;
    *(uint8_t*)0x7fff001fee01 = t917;
    *(uint64_t*)0x7fff001fee00 = v8666;

    // 0x140661084: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v8679;

    // 0x140661093: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8692;

    // 0x14066109f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8705;

    // 0x1406610ab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t918;
    *(uint8_t*)0x7fff001fece6 = t919;
    *(uint8_t*)0x7fff001fece5 = t920;
    *(uint8_t*)0x7fff001fece4 = t921;
    *(uint8_t*)0x7fff001fece3 = t922;
    *(uint8_t*)0x7fff001fece2 = t923;
    *(uint8_t*)0x7fff001fece1 = t924;
    *(uint64_t*)0x7fff001fece0 = v8718;

    // 0x1406610bc: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fed97 = 0x7d;
    *(uint8_t*)0x7fff001fed96 = 0x32;
    *(uint8_t*)0x7fff001fed95 = 0x3b;
    *(uint8_t*)0x7fff001fed94 = 0xbb;
    *(uint8_t*)0x7fff001fed93 = 0x5d;
    *(uint8_t*)0x7fff001fed92 = 0x5;
    *(uint8_t*)0x7fff001fed91 = 0xb8;
    *(uint64_t*)0x7fff001fed90 = v8397;

    // 0x140661113: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t925;
    *(uint8_t*)0x7fff001fed2e = t926;
    *(uint8_t*)0x7fff001fed2d = t927;
    *(uint8_t*)0x7fff001fed2c = t928;
    *(uint8_t*)0x7fff001fed2b = t929;
    *(uint8_t*)0x7fff001fed2a = t930;
    *(uint8_t*)0x7fff001fed29 = t931;
    *(uint64_t*)0x7fff001fed28 = v8567;

    // 0x140661139: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t932;
    *(uint8_t*)0x7fff001fed26 = t933;
    *(uint8_t*)0x7fff001fed25 = t934;
    *(uint8_t*)0x7fff001fed24 = t935;
    *(uint8_t*)0x7fff001fed23 = t936;
    *(uint8_t*)0x7fff001fed22 = t937;
    *(uint8_t*)0x7fff001fed21 = t938;
    *(uint64_t*)0x7fff001fed20 = v8813;

    // 0x140661191: cmp r10, rcx
    *(bytes<0>*)<sym> = t939;

    // 0x14066119e: and r13d, edx
    *(bytes<0>*)<sym> = t940;

    // 0x1406611a5: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t941;
    *(uint8_t*)0x7fff001fee1e = t942;
    *(uint8_t*)0x7fff001fee1d = t943;
    *(uint8_t*)0x7fff001fee1c = t944;
    *(uint8_t*)0x7fff001fee1b = t945;
    *(uint8_t*)0x7fff001fee1a = t946;
    *(uint8_t*)0x7fff001fee19 = t947;
    *(uint64_t*)0x7fff001fee18 = v9002;

    // 0x1406611d6: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140661217: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140661225: cmp r8, rcx
    *(bytes<0>*)<sym> = v9178;

    // 0x1406612ac: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v9219;

    // 0x1406612d5: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v9304;

    // 0x14066132c: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v7905;

    // 0x1406613e1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9711;

    // 0x14066141d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9707;

    // 0x14066142e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9806;

    // 0x1406614b5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9946;

    // 0x1406614ea: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10008;

    // 0x140661572: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xfc;
    *(uint8_t*)0x7fff001fed36 = 0xbf;
    *(uint8_t*)0x7fff001fed35 = 0xe7;
    *(uint8_t*)0x7fff001fed34 = 0x6e;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0x7b;
    *(uint64_t*)0x7fff001fed30 = v10178;

    // 0x1406615b8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xa1;
    *(uint8_t*)0x7fff001fed3e = 0x14;
    *(uint8_t*)0x7fff001fed3d = 0x4d;
    *(uint8_t*)0x7fff001fed3c = 0x66;
    *(uint8_t*)0x7fff001fed3b = 0xe0;
    *(uint8_t*)0x7fff001fed3a = 0x11;
    *(uint8_t*)0x7fff001fed39 = 0xd3;
    *(uint64_t*)0x7fff001fed38 = v10258;

    // 0x1406615c9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10280;

    // 0x1406615d4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10305;

    // 0x1406615dc: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t948;
    *(uint8_t*)0x7fff001feda6 = t949;
    *(uint8_t*)0x7fff001feda5 = t950;
    *(uint8_t*)0x7fff001feda4 = t951;
    *(uint8_t*)0x7fff001feda3 = t952;
    *(uint8_t*)0x7fff001feda2 = t953;
    *(uint8_t*)0x7fff001feda1 = t954;
    *(uint64_t*)0x7fff001feda0 = v10323;

    // 0x1406615ed: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9917;

    // 0x14066161c: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14066162a: cmp rdi, rax
    *(bytes<0>*)<sym> = v10439;

    // 0x14066169d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406616dd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14066171d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14066173b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10762;

    // 0x1406617f5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10917;

    // 0x14066181a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t955;
    *(uint8_t*)0x7fff001fee06 = t956;
    *(uint8_t*)0x7fff001fee05 = t957;
    *(uint8_t*)0x7fff001fee04 = t958;
    *(uint8_t*)0x7fff001fee03 = t959;
    *(uint8_t*)0x7fff001fee02 = t960;
    *(uint8_t*)0x7fff001fee01 = t961;
    *(uint64_t*)0x7fff001fee00 = v11020;

    // 0x14066187b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t962;
    *(uint8_t*)0x7fff001fed76 = t963;
    *(uint8_t*)0x7fff001fed75 = t964;
    *(uint8_t*)0x7fff001fed74 = t965;
    *(uint8_t*)0x7fff001fed73 = t966;
    *(uint8_t*)0x7fff001fed72 = t967;
    *(uint8_t*)0x7fff001fed71 = t968;
    *(uint64_t*)0x7fff001fed70 = v11147;

    // 0x1406618f4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x45;
    *(uint8_t*)0x7fff001fed66 = 0xa8;
    *(uint8_t*)0x7fff001fed65 = 0x8e;
    *(uint8_t*)0x7fff001fed64 = 0x8d;
    *(uint8_t*)0x7fff001fed63 = 0x59;
    *(uint8_t*)0x7fff001fed62 = 0xdb;
    *(uint8_t*)0x7fff001fed61 = 0x21;
    *(uint64_t*)0x7fff001fed60 = v11288;

    // 0x140661937: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x29;
    *(uint8_t*)0x7fff001fed5e = 0x90;
    *(uint8_t*)0x7fff001fed5d = 0xf5;
    *(uint8_t*)0x7fff001fed5c = 0xda;
    *(uint8_t*)0x7fff001fed5b = 0x5c;
    *(uint8_t*)0x7fff001fed5a = 0xa1;
    *(uint8_t*)0x7fff001fed59 = 0x88;
    *(uint64_t*)0x7fff001fed58 = v11368;

    // 0x140661946: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t969;
    *(uint8_t*)0x7fff001fee06 = t970;
    *(uint8_t*)0x7fff001fee05 = t971;
    *(uint8_t*)0x7fff001fee04 = t972;
    *(uint8_t*)0x7fff001fee03 = t973;
    *(uint8_t*)0x7fff001fee02 = t974;
    *(uint8_t*)0x7fff001fee01 = t975;
    *(uint64_t*)0x7fff001fee00 = v11388;

    // 0x14066194d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x21;
    *(uint8_t*)0x7fff001feda6 = 0x55;
    *(uint8_t*)0x7fff001feda5 = 0x5a;
    *(uint8_t*)0x7fff001feda4 = 0x7b;
    *(uint8_t*)0x7fff001feda3 = 0x4d;
    *(uint8_t*)0x7fff001feda2 = 0x69;
    *(uint8_t*)0x7fff001feda1 = 0xc2;
    *(uint64_t*)0x7fff001feda0 = v11403;

    // 0x1406619ac: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0xb5;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0x88;
    *(uint8_t*)0x7fff001fed6b = 0x6c;
    *(uint8_t*)0x7fff001fed6a = 0x51;
    *(uint8_t*)0x7fff001fed69 = 0x30;
    *(uint64_t*)0x7fff001fed68 = v11516;

    // 0x1406619e0: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11576;

    // 0x1406619ef: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xfa;
    *(uint8_t*)0x7fff001fed46 = 0xc8;
    *(uint8_t*)0x7fff001fed45 = 0x19;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0x16;
    *(uint8_t*)0x7fff001fed42 = 0xe8;
    *(uint8_t*)0x7fff001fed41 = 0x38;
    *(uint64_t*)0x7fff001fed40 = v11605;

    // 0x140661a3d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc5;
    *(uint8_t*)0x7fff001fed4e = 0xd;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0xf7;
    *(uint8_t*)0x7fff001fed4b = 0x3d;
    *(uint8_t*)0x7fff001fed4a = 0xd3;
    *(uint8_t*)0x7fff001fed49 = 0x74;
    *(uint64_t*)0x7fff001fed48 = v11698;

    // 0x140661a99: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x80;
    *(uint8_t*)0x7fff001fedae = 0xd1;
    *(uint8_t*)0x7fff001fedad = 0x9b;
    *(uint8_t*)0x7fff001fedac = 0x3a;
    *(uint8_t*)0x7fff001fedab = 0xd9;
    *(uint8_t*)0x7fff001fedaa = 0xd5;
    *(uint8_t*)0x7fff001feda9 = 0xf2;
    *(uint64_t*)0x7fff001feda8 = v11801;

    // 0x140661ad4: mov ecx, ebx
    *(bytes<0>*)<sym> = t976;

    // 0x140661ad9: and ecx, edi
    *(bytes<0>*)<sym> = t977;

    // 0x140661ade: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t978;
    *(uint8_t*)0x7fff001fede6 = t979;
    *(uint8_t*)0x7fff001fede5 = t980;
    *(uint8_t*)0x7fff001fede4 = t981;
    *(uint8_t*)0x7fff001fede3 = t982;
    *(uint8_t*)0x7fff001fede2 = t983;
    *(uint8_t*)0x7fff001fede1 = t984;
    *(uint64_t*)0x7fff001fede0 = v11889;

    // 0x140661ae6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v11909;

    // 0x140661af7: mov ecx, ebx
    *(bytes<0>*)<sym> = t976;

    // 0x140661af9: xor ecx, 0xd
    *(bytes<0>*)<sym> = t985;

    // 0x140661afc: add ecx, 0xf464368b
    *(bytes<0>*)<sym> = t986;

    // 0x140661b05: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x41;
    *(uint8_t*)0x7fff001fed56 = 0x14;
    *(uint8_t*)0x7fff001fed55 = 0x4f;
    *(uint8_t*)0x7fff001fed54 = 0x16;
    *(uint8_t*)0x7fff001fed53 = 0x83;
    *(uint8_t*)0x7fff001fed52 = 0x17;
    *(uint8_t*)0x7fff001fed51 = 0x7a;
    *(uint64_t*)0x7fff001fed50 = v11952;

    // 0x140661bd8: and r9d, edi
    *(bytes<0>*)<sym> = t987;

    // 0x140661bdb: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t988;
    *(uint8_t*)0x7fff001fee26 = t989;
    *(uint8_t*)0x7fff001fee25 = t990;
    *(uint8_t*)0x7fff001fee24 = t991;
    *(uint8_t*)0x7fff001fee23 = t992;
    *(uint8_t*)0x7fff001fee22 = t993;
    *(uint8_t*)0x7fff001fee21 = t994;
    *(uint64_t*)0x7fff001fee20 = v12205;

    // 0x140661c15: mov ecx, edi
    *(bytes<0>*)<sym> = t995;

    // 0x140661c26: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd8901799e71593fb;

    // 0x140661cb4: and ecx, edi
    *(bytes<0>*)<sym> = t996;

    // 0x140661cca: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12327;

    // 0x140661d00: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t997;
    *(uint8_t*)0x7fff001fee1e = t998;
    *(uint8_t*)0x7fff001fee1d = t999;
    *(uint8_t*)0x7fff001fee1c = t1000;
    *(uint8_t*)0x7fff001fee1b = t1001;
    *(uint8_t*)0x7fff001fee1a = t1002;
    *(uint8_t*)0x7fff001fee19 = t1003;
    *(uint64_t*)0x7fff001fee18 = v12474;

    // 0x140661d07: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t1004;
    *(uint8_t*)0x7fff001fee2e = t1005;
    *(uint8_t*)0x7fff001fee2d = t1006;
    *(uint8_t*)0x7fff001fee2c = t1007;
    *(uint8_t*)0x7fff001fee2b = t1008;
    *(uint8_t*)0x7fff001fee2a = t1009;
    *(uint8_t*)0x7fff001fee29 = t1010;
    *(uint64_t*)0x7fff001fee28 = v12613;

    // 0x140661d16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12636;

    // 0x140661d56: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t1011;
    *(uint8_t*)0x7fff001fee16 = t1012;
    *(uint8_t*)0x7fff001fee15 = t1013;
    *(uint8_t*)0x7fff001fee14 = t1014;
    *(uint8_t*)0x7fff001fee13 = t1015;
    *(uint8_t*)0x7fff001fee12 = t1016;
    *(uint8_t*)0x7fff001fee11 = t1017;
    *(uint64_t*)0x7fff001fee10 = v12705;

    // 0x140661f20: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t1018;
    *(uint8_t*)0x7fff001fedde = t1019;
    *(uint8_t*)0x7fff001feddd = t1020;
    *(uint8_t*)0x7fff001feddc = t1021;
    *(uint8_t*)0x7fff001feddb = t1022;
    *(uint8_t*)0x7fff001fedda = t1023;
    *(uint8_t*)0x7fff001fedd9 = t1024;
    *(uint64_t*)0x7fff001fedd8 = v13201;

    // 0x140661f27: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t1025;
    *(uint8_t*)0x7fff001fee2e = t1026;
    *(uint8_t*)0x7fff001fee2d = t1027;
    *(uint8_t*)0x7fff001fee2c = t1028;
    *(uint8_t*)0x7fff001fee2b = t1029;
    *(uint8_t*)0x7fff001fee2a = t1030;
    *(uint8_t*)0x7fff001fee29 = t1031;
    *(uint64_t*)0x7fff001fee28 = v13220;

    // 0x140661f2f: cmp rcx, rax
    *(bytes<0>*)<sym> = v13188;

    // 0x140661f4b: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = t1032;
    *(uint8_t*)0x7fff001ff00e = t1033;
    *(uint8_t*)0x7fff001ff00d = t1034;
    *(uint8_t*)0x7fff001ff00c = t1035;
    *(uint8_t*)0x7fff001ff00b = t1036;
    *(uint8_t*)0x7fff001ff00a = t1037;
    *(uint8_t*)0x7fff001ff009 = t1038;
    *(uint64_t*)0x7fff001ff008 = v13266;

    // 0x140662096: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t1039;
    *(uint8_t*)0x7fff001fee46 = t1040;
    *(uint8_t*)0x7fff001fee45 = t1041;
    *(uint8_t*)0x7fff001fee44 = t1042;
    *(uint8_t*)0x7fff001fee43 = t1043;
    *(uint8_t*)0x7fff001fee42 = t1044;
    *(uint8_t*)0x7fff001fee41 = t1045;
    *(uint64_t*)0x7fff001fee40 = v13630;

    // 0x14066209a: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1046;
    *(uint8_t*)0x7fff001fee4e = t1047;
    *(uint8_t*)0x7fff001fee4d = t1048;
    *(uint8_t*)0x7fff001fee4c = t1049;
    *(uint8_t*)0x7fff001fee4b = t1050;
    *(uint8_t*)0x7fff001fee4a = t1051;
    *(uint8_t*)0x7fff001fee49 = t1052;
    *(uint64_t*)0x7fff001fee48 = v12797;

    // 0x14066209f: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t1053;
    *(uint8_t*)0x7fff001fee76 = t1054;
    *(uint8_t*)0x7fff001fee75 = t1055;
    *(uint8_t*)0x7fff001fee74 = t1056;
    *(uint8_t*)0x7fff001fee73 = t1057;
    *(uint8_t*)0x7fff001fee72 = t1058;
    *(uint8_t*)0x7fff001fee71 = t1059;
    *(uint64_t*)0x7fff001fee70 = v13159;

    // 0x1406620a4: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t1060;
    *(uint8_t*)0x7fff001fee96 = t1061;
    *(uint8_t*)0x7fff001fee95 = t1062;
    *(uint8_t*)0x7fff001fee94 = t1063;
    *(uint8_t*)0x7fff001fee93 = t1064;
    *(uint8_t*)0x7fff001fee92 = t1065;
    *(uint8_t*)0x7fff001fee91 = t1066;
    *(uint64_t*)0x7fff001fee90 = v13561;

    // 0x1406620d7: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t1067;
    *(uint8_t*)0x7fff001feeee = t1068;
    *(uint8_t*)0x7fff001feeed = t1069;
    *(uint8_t*)0x7fff001feeec = t1070;
    *(uint8_t*)0x7fff001feeeb = t1071;
    *(uint8_t*)0x7fff001feeea = t1072;
    *(uint8_t*)0x7fff001feee9 = t1073;
    *(uint64_t*)0x7fff001feee8 = v13710;

    // 0x1406620f2: movzx ecx, cl
    *(bytes<0>*)<sym> = t1074;
    *(bytes<0>*)<sym> = t1075;

    // 0x1406620f5: and ecx, 1
    *(bytes<0>*)<sym> = t1076;

    // 0x140662126: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13800;

    // 0x1406621de: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t1077;
    *(uint8_t*)0x7fff001fefb6 = t1078;
    *(uint8_t*)0x7fff001fefb5 = t1079;
    *(uint8_t*)0x7fff001fefb4 = t1080;
    *(uint8_t*)0x7fff001fefb3 = t1081;
    *(uint8_t*)0x7fff001fefb2 = t1082;
    *(uint8_t*)0x7fff001fefb1 = t1083;
    *(uint64_t*)0x7fff001fefb0 = v14011;

    // 0x140662263: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1084;
    *(uint8_t*)0x7fff001fefde = t1085;
    *(uint8_t*)0x7fff001fefdd = t1086;
    *(uint8_t*)0x7fff001fefdc = t1087;
    *(uint8_t*)0x7fff001fefdb = t1088;
    *(uint8_t*)0x7fff001fefda = t1089;
    *(uint8_t*)0x7fff001fefd9 = t1090;
    *(uint64_t*)0x7fff001fefd8 = v14154;

    // 0x1406622ea: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1091;
    *(uint8_t*)0x7fff001fefe6 = t1092;
    *(uint8_t*)0x7fff001fefe5 = t1093;
    *(uint8_t*)0x7fff001fefe4 = t1094;
    *(uint8_t*)0x7fff001fefe3 = t1095;
    *(uint8_t*)0x7fff001fefe2 = t1096;
    *(uint8_t*)0x7fff001fefe1 = t1097;
    *(uint64_t*)0x7fff001fefe0 = v14299;

    // 0x1403ad7b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad7b7;

    // 0x1403ad7bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ad7c3;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1098;
    *(uint8_t*)0x7fff001feff6 = t1099;
    *(uint8_t*)0x7fff001feff5 = t1100;
    *(uint8_t*)0x7fff001feff4 = t1101;
    *(uint8_t*)0x7fff001feff3 = t1102;
    *(uint8_t*)0x7fff001feff2 = t1103;
    *(uint8_t*)0x7fff001feff1 = t1104;
    *(uint64_t*)0x7fff001feff0 = v14524;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1105;
    *(uint8_t*)0x7fff001fefee = t1106;
    *(uint8_t*)0x7fff001fefed = t1107;
    *(uint8_t*)0x7fff001fefec = t1108;
    *(uint8_t*)0x7fff001fefeb = t1109;
    *(uint8_t*)0x7fff001fefea = t1110;
    *(uint8_t*)0x7fff001fefe9 = t1111;
    *(uint64_t*)0x7fff001fefe8 = v14556;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1112;
    *(uint8_t*)0x7fff001fefe6 = t1113;
    *(uint8_t*)0x7fff001fefe5 = t1114;
    *(uint8_t*)0x7fff001fefe4 = t1115;
    *(uint8_t*)0x7fff001fefe3 = t1116;
    *(uint8_t*)0x7fff001fefe2 = t1117;
    *(uint8_t*)0x7fff001fefe1 = t1118;
    *(uint64_t*)0x7fff001fefe0 = v14554;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;
```
