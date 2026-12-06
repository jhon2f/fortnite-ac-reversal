# Devirtualized pseudocode — chain driver_14038e153

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e153` |
| seed | `0xf323ca376505318b` |
| insns_emulated | `4178` |
| expected_insns | `1665` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ee` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1592 |
| raw mem_writes | 6536 |
| stmts after lifting | 3380 |
| constant-only writes before fold | 1640 |
| constant-only writes after fold  | 1640 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1063 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258f0
```

## CSE common sub-expressions

```
    t1 = (v3045 ^ v3043)
    t2 = (v3047 * v3043)
    t3 = (v3058 >> 0x3c)
    t4 = (v3067 >> 0x20)
    t5 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
    t6 = (v3076 ^ v3054)
    t7 = (v3083 * v3043)
    t8 = (v3096 ^ v3094)
    t9 = (v3100 * v3094)
   t10 = (v3111 >> 0x3c)
   t11 = (v3120 >> 0x20)
   t12 = (v3122 >> (zext<64>(extract<7:0>(v3113)) & 0x3f))
   t13 = (v3129 ^ v3107)
   t14 = (v3136 * v3094)
   t15 = (v3090 ^ v3143)
   t16 = (v3174 ^ v3167)
   t17 = concat(0x0, ((v3188 == 0) ? 0x1 : 0x0))
   t18 = (v3229 ^ v3216)
   t19 = (v3231 * v3216)
   t20 = (v3242 >> 0x3c)
   t21 = (v3251 >> 0x20)
   t22 = (v3253 >> (zext<64>(extract<7:0>(v3244)) & 0x3f))
   t23 = (v3260 ^ v3238)
   t24 = (v3267 * v3216)
   t25 = (v3274 ^ v3143)
   t26 = (v3298 ^ v3278)
   t27 = concat(0x0, ((v3312 == 0) ? 0x1 : 0x0))
   t28 = (v3329 ^ v3327)
   t29 = (v3331 * v3327)
   t30 = (v3342 >> 0x3c)
   t31 = (v3351 >> 0x20)
   t32 = (v3353 >> (zext<64>(extract<7:0>(v3344)) & 0x3f))
   t33 = (v3360 ^ v3338)
   t34 = (v3367 * v3327)
   t35 = (v3374 ^ v3285)
   t36 = concat(0x0, ((v3407 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3407 == 0) ? 0x1 : 0x0))
   t38 = (v3325 | v4092)
   t39 = (v4163 | v3203)
   t40 = (v4165 | v3422)
   t41 = (v4193 * v4186)
   t42 = (v4199 + v4195)
   t43 = (v4209 * v2051)
   t44 = (v4512 ^ v4508)
   t45 = (v4514 * v4508)
   t46 = (v4525 >> 0x3c)
   t47 = (v4534 >> 0x20)
   t48 = (v4536 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
   t49 = (v4543 ^ v4521)
   t50 = (v4564 * v4508)
   t51 = (v4577 ^ v4575)
   t52 = (v4579 * v4575)
   t53 = (v4590 >> 0x3c)
   t54 = (v4599 >> 0x20)
   t55 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t56 = (v4608 ^ v4586)
   t57 = (v4615 * v4575)
   t58 = (v4571 ^ v4622)
   t59 = (v4635 ^ v4633)
   t60 = (v4637 * v4633)
   t61 = (v4648 >> 0x3c)
   t62 = (v4657 >> 0x20)
   t63 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t64 = (v4673 + v4626)
   t65 = (v4666 ^ v4644)
   t66 = (v4683 * v4633)
   t67 = (v4690 ^ v4622)
   t68 = (v4703 ^ v4701)
   t69 = (v4705 * v4701)
   t70 = (v4716 >> 0x3c)
   t71 = (v4725 >> 0x20)
   t72 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
   t73 = (v4741 ^ v4694)
   t74 = (v4734 ^ v4712)
   t75 = (v4750 * v4701)
   t76 = (v4757 ^ v4622)
   t77 = (v4768 ^ v4761)
   t78 = (v4770 | v4743)
   t79 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
   t80 = (v4506 ^ v4879)
   t81 = (v4881 * v4879)
   t82 = (v4892 >> 0x3c)
   t83 = (v4901 >> 0x20)
   t84 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t85 = (v4910 ^ v4888)
   t86 = (v4928 * v4879)
   t87 = (v4935 ^ v4622)
   t88 = concat(0x0, ((v4961 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4965)
   t90 = (v4966 * v4675)
   t91 = (v4979 - v4973)
   t92 = (v4993 | v3183)
   t93 = concat(extract<63:8>(v4894), ((v5000 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (0x1 & ((v5000 == 1) ? 0x1 : 0x0)))
   t95 = zext<?>(v5014)
   t96 = zext<?>(v5019)
   t97 = (v5038 * v4186)
   t98 = (v5044 + v5040)
   t99 = (v5046 * v5054)
  t100 = (v5054 ^ v5071)
  t101 = (v5073 * v5071)
  t102 = (v5084 >> 0x3c)
  t103 = (v5093 >> 0x20)
  t104 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
  t105 = (v5102 ^ v5080)
  t106 = (v5109 * v5071)
  t107 = (v5116 ^ v3143)
  t108 = (v4989 + v4973)
  t109 = (v5135 + v5120)
  t110 = (v5120 - v5127)
  t111 = (v5164 + v5156)
  t112 = (v5166 * v5020)
  t113 = (v5174 + v5127)
  t114 = (v5266 - v5178)
  t115 = (v5282 - v5178)
  t116 = (v5284 - v5278)
  t117 = (v5340 + v5292)
  t118 = (v5374 + v5178)
  t119 = (v5361 - v5178)
  t120 = (v5384 - v5278)
  t121 = (v5408 - v5376)
  t122 = (v5430 + v5422)
  t123 = (v5376 + v4808)
  t124 = (v5456 + v5448)
  t125 = (v5478 | v3422)
  t126 = (v5480 | v4094)
  t127 = (v5496 * v5498)
  t128 = (v5504 * v5498)
  t129 = (v5517 * v5511)
  t130 = (v5519 + v5500)
  t131 = (v5498 * v5515)
  t132 = (v5511 * v5494)
  t133 = (v5535 + v5541)
  t134 = (v5698 * v5696)
  t135 = (v4808 + v5700)
  t136 = (v5710 - v5706)
  t137 = (v5740 * v5696)
  t138 = (v5734 - v5748)
  t139 = (v5760 + v5752)
  t140 = (v5788 | v5696)
  t141 = (v5804 - v5802)
  t142 = (v5795 * v5806)
  t143 = (v5814 + v5802)
  t144 = (v5259 - v5708)
  t145 = (v5850 - v5720)
  t146 = (v5866 + v5858)
  t147 = (v5720 + v5706)
  t148 = (v5884 + v5876)
  t149 = (v5752 - v5770)
  t150 = (v5946 + v5938)
  t151 = (v5968 + v5960)
  t152 = (v5990 + v5982)
  t153 = (v5748 + v4306)
  t154 = (v6004 + v5770)
  t155 = (v6044 + v6036)
  t156 = (v6046 + v5470)
  t157 = zext<?>(v6913)
  t158 = zext<?>(v6921)
  t159 = (v6931 ^ v6929)
  t160 = (v6933 * v6929)
  t161 = (v6944 >> 0x3c)
  t162 = (v6953 >> 0x20)
  t163 = (v6955 >> (zext<64>(extract<7:0>(v6946)) & 0x3f))
  t164 = (v6962 ^ v6940)
  t165 = (v6978 ^ v6976)
  t166 = (v6980 * v6976)
  t167 = (v6991 >> 0x3c)
  t168 = (v7000 >> 0x20)
  t169 = (v7002 >> (zext<64>(extract<7:0>(v6993)) & 0x3f))
  t170 = (v6969 * v6929)
  t171 = (v7009 ^ v6987)
  t172 = (v7020 * v6976)
  t173 = (v7016 ^ v7027)
  t174 = (v7040 ^ v7038)
  t175 = (v7042 * v7038)
  t176 = (v7053 >> 0x3c)
  t177 = (v7062 >> 0x20)
  t178 = (v7064 >> (zext<64>(extract<7:0>(v7055)) & 0x3f))
  t179 = (v7078 ^ v7031)
  t180 = (v7071 ^ v7049)
  t181 = (v7087 * v7038)
  t182 = (v7094 ^ v7027)
  t183 = (v7105 ^ v7098)
  t184 = (v7107 | v7080)
  t185 = concat(0x0, ((v7184 == 1) ? 0x1 : 0x0))
  t186 = (v7203 ^ v7201)
  t187 = (v7205 * v7201)
  t188 = (v7216 >> 0x3c)
  t189 = (v7225 >> 0x20)
  t190 = (v7227 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
  t191 = (v7234 ^ v7212)
  t192 = (v7405 * v7201)
  t193 = (v7412 ^ v7027)
  t194 = (v7423 ^ v7416)
  t195 = concat(0x0, ((v7430 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7447)
  t197 = (v6892 * v7455)
  t198 = (v7513 - v7521)
  t199 = (v7533 + v7525)
  t200 = (v7560 + v7521)
  t201 = (v7552 - v7521)
  t202 = (v7562 + v7580)
  t203 = (v7570 - v7580)
  t204 = (v7611 + v7603)
  t205 = (v7764 ^ v7762)
  t206 = (v7766 * v7762)
  t207 = (v7777 >> 0x3c)
  t208 = (v7786 >> 0x20)
  t209 = (v7788 >> (zext<64>(extract<7:0>(v7779)) & 0x3f))
  t210 = (v7795 ^ v7773)
  t211 = (v7813 ^ v7811)
  t212 = (v7815 * v7811)
  t213 = (v7826 >> 0x3c)
  t214 = (v7835 >> 0x20)
  t215 = (v7837 >> (zext<64>(extract<7:0>(v7828)) & 0x3f))
  t216 = (v7809 * v7762)
  t217 = (v7844 ^ v7822)
  t218 = (v7855 * v7811)
  t219 = (v7868 ^ v7866)
  t220 = (v7870 * v7866)
  t221 = (v7881 >> 0x3c)
  t222 = (v7890 >> 0x20)
  t223 = (v7892 >> (zext<64>(extract<7:0>(v7883)) & 0x3f))
  t224 = (v7899 ^ v7877)
  t225 = (v7906 * v7866)
  t226 = (v7913 ^ v7862)
  t227 = (v7924 ^ v7917)
  t228 = (v7935 ^ v7933)
  t229 = (v7948 * v7933)
  t230 = (v7959 >> 0x3c)
  t231 = (v7968 >> 0x20)
  t232 = (v7970 >> (zext<64>(extract<7:0>(v7961)) & 0x3f))
  t233 = (v7977 ^ v7955)
  t234 = (v7984 * v7933)
  t235 = (v7991 ^ v7862)
  t236 = (v8002 ^ v7995)
  t237 = (v7851 ^ v7862)
  t238 = (v8044 + v8026)
  t239 = (v8004 | v7926)
  t240 = concat(0x0, ((v8066 == 1) ? 0x1 : 0x0))
  t241 = (v8083 ^ v8081)
  t242 = (v8085 * v8081)
  t243 = (v8096 >> 0x3c)
  t244 = (v8105 >> 0x20)
  t245 = (v8107 >> (zext<64>(extract<7:0>(v8098)) & 0x3f))
  t246 = (v8114 ^ v8092)
  t247 = (v8134 * v8081)
  t248 = (v8141 ^ v7862)
  t249 = (v8152 ^ v8145)
  t250 = concat(0x0, ((v8166 == 1) ? 0x1 : 0x0))
  t251 = (v6922 ^ v8181)
  t252 = (v8183 * v8181)
  t253 = (v8194 >> 0x3c)
  t254 = (v8203 >> 0x20)
  t255 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t256 = zext<?>(v8219)
  t257 = (v8212 ^ v8190)
  t258 = (v8238 * v8181)
  t259 = (v8245 ^ v7027)
  t260 = (v8046 * v8220)
  t261 = (v8249 - v8256)
  t262 = (v8268 + v8260)
  t263 = (v8270 * v7448)
  t264 = (v8318 + v8256)
  t265 = (v8345 ^ v8341)
  t266 = (v8347 * v8341)
  t267 = (v8358 >> 0x3c)
  t268 = (v8367 >> 0x20)
  t269 = (v8369 >> (zext<64>(extract<7:0>(v8360)) & 0x3f))
  t270 = (v8376 ^ v8354)
  t271 = (v8403 * v8341)
  t272 = (v8416 ^ v8414)
  t273 = (v8420 * v8414)
  t274 = (v8431 >> 0x3c)
  t275 = (v8440 >> 0x20)
  t276 = (v8442 >> (zext<64>(extract<7:0>(v8433)) & 0x3f))
  t277 = (v8449 ^ v8427)
  t278 = (v8456 * v8414)
  t279 = (v8463 ^ v8410)
  t280 = (v8474 ^ v8467)
  t281 = (v8343 ^ v8483)
  t282 = (v8485 * v8483)
  t283 = (v8496 >> 0x3c)
  t284 = (v8505 >> 0x20)
  t285 = (v8507 >> (zext<64>(extract<7:0>(v8498)) & 0x3f))
  t286 = (v8514 ^ v8492)
  t287 = (v8521 * v8483)
  t288 = (v8528 ^ v8410)
  t289 = (v8541 ^ v8539)
  t290 = (v8543 * v8539)
  t291 = (v8554 >> 0x3c)
  t292 = (v8563 >> 0x20)
  t293 = (v8565 >> (zext<64>(extract<7:0>(v8556)) & 0x3f))
  t294 = (v8579 ^ v8532)
  t295 = (v8581 | v8476)
  t296 = (v8572 ^ v8550)
  t297 = (v8595 * v8539)
  t298 = (v8602 ^ v8410)
  t299 = (v8613 ^ v8606)
  t300 = (v8635 - v8322)
  t301 = (v8684 - v8322)
  t302 = (v8686 - v8658)
  t303 = (v8694 + v8702)
  t304 = (v8615 | v8588)
  t305 = concat(0x0, ((v8721 == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v8727)
  t307 = (v8750 ^ v8748)
  t308 = (v8752 * v8748)
  t309 = (v8763 >> 0x3c)
  t310 = (v8772 >> 0x20)
  t311 = (v8774 >> (zext<64>(extract<7:0>(v8765)) & 0x3f))
  t312 = (v8781 ^ v8759)
  t313 = (v8788 * v8748)
  t314 = (v8795 ^ v8410)
  t315 = (v8799 - v8322)
  t316 = (v8806 - v8658)
  t317 = (v8827 - v8712)
  t318 = (v8843 + v8835)
  t319 = (v8845 * v8735)
  t320 = (v8814 + v8712)
  t321 = (v8857 + v8322)
  t322 = (v8870 + v8853)
  t323 = (v8922 - v8872)
  t324 = (v9291 - v8322)
  t325 = (v9298 - v8658)
  t326 = (v9306 - v8712)
  t327 = (v9314 - v8853)
  t328 = (v9322 - v9175)
  t329 = (v9338 + v9330)
  t330 = (v8322 + v7252)
  t331 = (v9348 + v8857)
  t332 = (v9356 + v8853)
  t333 = (v9364 + v9175)
  t334 = (v9380 + v9372)
  t335 = (v9413 * v9415)
  t336 = (v9423 * v9421)
  t337 = (v9429 * v9415)
  t338 = (v9483 | v8220)
  t339 = (v9464 + v9425)
  t340 = (v9492 * v9485)
  t341 = (v9511 - v9494)
  t342 = (v9494 + v9531)
  t343 = (v9425 - v9561)
  t344 = (v9494 + v9417)
  t345 = (v9579 + v9531)
  t346 = (v9436 - v9561)
  t347 = -(v9561)
  t348 = (v9595 - v9613)
  t349 = (v9571 - v9613)
  t350 = (v9587 + v9613)
  t351 = (v9641 * v9643)
  t352 = (v9625 - v9645)
  t353 = (v9617 - v9645)
  t354 = (v9633 + v9645)
  t355 = (v9657 - v9675)
  t356 = (v9665 + v9675)
  t357 = (v9709 - v9716)
  t358 = (v9726 + v9718)
  t359 = (v9728 * v9498)
  t360 = (v9751 + v9736)
  t361 = (v9742 - v9753)
  t362 = (v9771 + v9761)
  t363 = (v9736 + v9781)
  t364 = (v9793 - v9769)
  t365 = (v9795 - v9781)
  t366 = (v9781 + v9769)
  t367 = (v9819 | v9643)
  t368 = -(v9785)
  t369 = (v9847 * v9821)
  t370 = (v9803 - v9849)
  t371 = (v9839 - v9849)
  t372 = (v9811 + v9849)
  t373 = (v9861 - v9877)
  t374 = (v9869 + v9877)
  t375 = (v9976 & v9974)
  t376 = (v9964 & v9974)
  t377 = (v9992 >> 0x2a)
  t378 = zext<?>(v10012)
  t379 = zext<?>(v10028)
  t380 = zext<?>(v10052)
  t381 = (v10053 << 0x2a)
  t382 = (v9994 - v10068)
  t383 = (v10146 * v10148)
  t384 = zext<?>(v10178)
  t385 = (v10195 * v10148)
  t386 = (v10208 * v10206)
  t387 = (v10210 + v10150)
  t388 = (v10202 * v10144)
  t389 = (v10226 * v10148)
  t390 = (v10228 + v10068)
  t391 = (v10148 * v10206)
  t392 = (v10232 + v10222)
  t393 = (v10240 + v10222)
  t394 = (v10214 + v10262)
  t395 = (v10260 - v10262)
  t396 = -(v6900)
  t397 = (v10324 | v8061)
  t398 = concat(0x0, ((v10331 == 0) ? 0x1 : 0x0))
  t399 = (v10342 | v7179)
  t400 = concat(0x0, ((v10349 == 0) ? 0x1 : 0x0))
  t401 = zext<?>(v10423)
  t402 = (v10471 ^ v7356)
  t403 = (v10479 - v10486)
  t404 = (v10488 * v9485)
  t405 = (v10486 + v10496)
  t406 = (v10540 * v10542)
  t407 = (v10544 + v10548)
  t408 = (v10548 - v10527)
  t409 = (v10511 + v10558)
  t410 = (v10574 * v10542)
  t411 = (v10580 + v10576)
  t412 = (v10582 * v7448)
  t413 = (v10596 | v10603)
  t414 = (v10603 | v10594)
  t415 = (v10576 - v10590)
  t416 = (v10637 + v10629)
  t417 = (v10653 | v10612)
  t418 = (v10660 | v10424)
  t419 = (v10667 * v10298)
  t420 = (v10674 + v6900)
  t421 = (v10605 | v10651)
  t422 = (v10709 * v10701)
  t423 = (v10891 - v10879)
  t424 = (v10893 - v10903)
  t425 = (v10917 + v10915)
  t426 = (v10919 * v10612)
  t427 = (v10496 + v10625)
  t428 = -(v10976)
  t429 = (v10980 - v10625)
  t430 = (v10625 + v10976)
  t431 = -(v10968)
  t432 = (v11012 * v11004)
  t433 = (v10988 - v11014)
  t434 = (v11004 - v11014)
  t435 = (v10996 + v11014)
  t436 = (v11026 - v11044)
  t437 = (v11034 + v11044)
  t438 = (v11089 + v8026)
  t439 = (v11091 * v8220)
  t440 = (v11103 - v11099)
  t441 = (v11105 + v11113)
  t442 = (v11099 + v7252)
  t443 = (v11131 + v11123)
  t444 = (v11133 + v11143)
  t445 = (v10629 - v10647)
  t446 = (v11166 - v11174)
  t447 = (v11188 + v11178)
  t448 = (v11190 * v8728)
  t449 = (v11178 - v11198)
  t450 = (v11210 + v11202)
  t451 = (v11202 - v11220)
  t452 = (v11232 + v11224)
  t453 = (v10550 + v10590)
  t454 = (v11246 + v10647)
  t455 = (v11254 + v11186)
  t456 = (v11262 + v11198)
  t457 = (v11270 + v11220)
  t458 = (v11294 + v11286)
  t459 = (v11296 + v9394)
  t460 = (v11478 * v11476)
  t461 = (v11484 >> 0x20)
  t462 = (v11493 >> 0x3c)
  t463 = (v11486 >> (zext<64>(extract<7:0>(v11495)) & 0x3f))
  t464 = (v11502 ^ v11480)
  t465 = (v11511 * v11476)
  t466 = (v11518 ^ v11472)
  t467 = (v11474 << 0x30)
  t468 = (v11529 | v11368)
  t469 = (v11543 * v11522)
  t470 = -(v11545)
  t471 = (v11561 * v11522)
  t472 = (v11567 ^ v11472)
  t473 = (v11569 ^ v11563)
  t474 = (v11583 * v11522)
  t475 = (v11589 - v11585)
  t476 = extract<63:56>(v2048)
  t477 = extract<55:48>(v2048)
  t478 = extract<47:40>(v2048)
  t479 = extract<39:32>(v2048)
  t480 = extract<31:24>(v2048)
  t481 = extract<23:16>(v2048)
  t482 = extract<15:8>(v2048)
  t483 = extract<63:56>(v2050)
  t484 = extract<55:48>(v2050)
  t485 = extract<47:40>(v2050)
  t486 = extract<39:32>(v2050)
  t487 = extract<31:24>(v2050)
  t488 = extract<23:16>(v2050)
  t489 = extract<15:8>(v2050)
  t490 = extract<63:56>(v2054)
  t491 = extract<55:48>(v2054)
  t492 = extract<47:40>(v2054)
  t493 = extract<39:32>(v2054)
  t494 = extract<31:24>(v2054)
  t495 = extract<23:16>(v2054)
  t496 = extract<15:8>(v2054)
  t497 = extract<63:56>(v2058)
  t498 = extract<55:48>(v2058)
  t499 = extract<47:40>(v2058)
  t500 = extract<39:32>(v2058)
  t501 = extract<31:24>(v2058)
  t502 = extract<23:16>(v2058)
  t503 = extract<15:8>(v2058)
  t504 = extract<63:56>(v2056)
  t505 = extract<55:48>(v2056)
  t506 = extract<47:40>(v2056)
  t507 = extract<39:32>(v2056)
  t508 = extract<31:24>(v2056)
  t509 = extract<23:16>(v2056)
  t510 = extract<15:8>(v2056)
  t511 = extract<63:56>(v2051)
  t512 = extract<55:48>(v2051)
  t513 = extract<47:40>(v2051)
  t514 = extract<39:32>(v2051)
  t515 = extract<31:24>(v2051)
  t516 = extract<23:16>(v2051)
  t517 = extract<15:8>(v2051)
  t518 = extract<63:56>(v2053)
  t519 = extract<55:48>(v2053)
  t520 = extract<47:40>(v2053)
  t521 = extract<39:32>(v2053)
  t522 = extract<31:24>(v2053)
  t523 = extract<23:16>(v2053)
  t524 = extract<15:8>(v2053)
  t525 = extract<63:56>(v2055)
  t526 = extract<55:48>(v2055)
  t527 = extract<47:40>(v2055)
  t528 = extract<39:32>(v2055)
  t529 = extract<31:24>(v2055)
  t530 = extract<23:16>(v2055)
  t531 = extract<15:8>(v2055)
  t532 = extract<63:56>(v2057)
  t533 = extract<55:48>(v2057)
  t534 = extract<47:40>(v2057)
  t535 = extract<39:32>(v2057)
  t536 = extract<31:24>(v2057)
  t537 = extract<23:16>(v2057)
  t538 = extract<15:8>(v2057)
  t539 = extract<63:56>(v2403)
  t540 = extract<55:48>(v2403)
  t541 = extract<47:40>(v2403)
  t542 = extract<39:32>(v2403)
  t543 = extract<31:24>(v2403)
  t544 = extract<23:16>(v2403)
  t545 = extract<15:8>(v2403)
  t546 = extract<63:56>(v2059)
  t547 = extract<55:48>(v2059)
  t548 = extract<47:40>(v2059)
  t549 = extract<39:32>(v2059)
  t550 = extract<31:24>(v2059)
  t551 = extract<23:16>(v2059)
  t552 = extract<15:8>(v2059)
  t553 = extract<63:56>(v2049)
  t554 = extract<55:48>(v2049)
  t555 = extract<47:40>(v2049)
  t556 = extract<39:32>(v2049)
  t557 = extract<31:24>(v2049)
  t558 = extract<23:16>(v2049)
  t559 = extract<15:8>(v2049)
  t560 = extract<63:56>(v3183)
  t561 = extract<55:48>(v3183)
  t562 = extract<47:40>(v3183)
  t563 = extract<39:32>(v3183)
  t564 = extract<31:24>(v3183)
  t565 = extract<23:16>(v3183)
  t566 = extract<15:8>(v3183)
  t567 = extract<63:56>(v3098)
  t568 = extract<55:48>(v3098)
  t569 = extract<47:40>(v3098)
  t570 = extract<39:32>(v3098)
  t571 = extract<31:24>(v3098)
  t572 = extract<23:16>(v3098)
  t573 = extract<15:8>(v3098)
  t574 = extract<63:56>(v3143)
  t575 = extract<55:48>(v3143)
  t576 = extract<47:40>(v3143)
  t577 = extract<39:32>(v3143)
  t578 = extract<31:24>(v3143)
  t579 = extract<23:16>(v3143)
  t580 = extract<15:8>(v3143)
  t581 = extract<63:56>(v3307)
  t582 = extract<55:48>(v3307)
  t583 = extract<47:40>(v3307)
  t584 = extract<39:32>(v3307)
  t585 = extract<31:24>(v3307)
  t586 = extract<23:16>(v3307)
  t587 = extract<15:8>(v3307)
  t588 = (v3378 - v3385)
  t589 = extract<63:56>(v4094)
  t590 = extract<55:48>(v4094)
  t591 = extract<47:40>(v4094)
  t592 = extract<39:32>(v4094)
  t593 = extract<31:24>(v4094)
  t594 = extract<23:16>(v4094)
  t595 = extract<15:8>(v4094)
  t596 = extract<63:56>(v4285)
  t597 = extract<55:48>(v4285)
  t598 = extract<47:40>(v4285)
  t599 = extract<39:32>(v4285)
  t600 = extract<31:24>(v4285)
  t601 = extract<23:16>(v4285)
  t602 = extract<15:8>(v4285)
  t603 = extract<63:56>(v4810)
  t604 = extract<55:48>(v4810)
  t605 = extract<47:40>(v4810)
  t606 = extract<39:32>(v4810)
  t607 = extract<31:24>(v4810)
  t608 = extract<23:16>(v4810)
  t609 = extract<15:8>(v4810)
  t610 = extract<63:56>(v4823)
  t611 = extract<55:48>(v4823)
  t612 = extract<47:40>(v4823)
  t613 = extract<39:32>(v4823)
  t614 = extract<31:24>(v4823)
  t615 = extract<23:16>(v4823)
  t616 = extract<15:8>(v4823)
  t617 = extract<63:56>(v4836)
  t618 = extract<55:48>(v4836)
  t619 = extract<47:40>(v4836)
  t620 = extract<39:32>(v4836)
  t621 = extract<31:24>(v4836)
  t622 = extract<23:16>(v4836)
  t623 = extract<15:8>(v4836)
  t624 = (v4939 - v4946)
  t625 = (extract<31:0>(v4963) & extract<31:0>(v4877))
  t626 = (0x1 & ((v5000 == 1) ? 0x1 : 0x0))
  t627 = zext<?>(v5013)
  t628 = (extract<31:0>(v5017) & v5014)
  t629 = extract<63:56>(v5020)
  t630 = extract<55:48>(v5020)
  t631 = extract<47:40>(v5020)
  t632 = extract<39:32>(v5020)
  t633 = extract<31:24>(v5019)
  t634 = extract<23:16>(v5019)
  t635 = extract<15:8>(v5019)
  t636 = extract<63:56>(v5056)
  t637 = extract<55:48>(v5056)
  t638 = extract<47:40>(v5056)
  t639 = extract<39:32>(v5056)
  t640 = extract<31:24>(v5056)
  t641 = extract<23:16>(v5056)
  t642 = extract<15:8>(v5056)
  t643 = extract<63:56>(v5137)
  t644 = extract<55:48>(v5137)
  t645 = extract<47:40>(v5137)
  t646 = extract<39:32>(v5137)
  t647 = extract<31:24>(v5137)
  t648 = extract<23:16>(v5137)
  t649 = extract<15:8>(v5137)
  t650 = extract<63:56>(v5470)
  t651 = extract<55:48>(v5470)
  t652 = extract<47:40>(v5470)
  t653 = extract<39:32>(v5470)
  t654 = extract<31:24>(v5470)
  t655 = extract<23:16>(v5470)
  t656 = extract<15:8>(v5470)
  t657 = extract<63:56>(v5563)
  t658 = extract<55:48>(v5563)
  t659 = extract<47:40>(v5563)
  t660 = extract<39:32>(v5563)
  t661 = extract<31:24>(v5563)
  t662 = extract<23:16>(v5563)
  t663 = extract<15:8>(v5563)
  t664 = extract<63:56>(v5672)
  t665 = extract<55:48>(v5672)
  t666 = extract<47:40>(v5672)
  t667 = extract<39:32>(v5672)
  t668 = extract<31:24>(v5672)
  t669 = extract<23:16>(v5672)
  t670 = extract<15:8>(v5672)
  t671 = extract<63:56>(v5818)
  t672 = extract<55:48>(v5818)
  t673 = extract<47:40>(v5818)
  t674 = extract<39:32>(v5818)
  t675 = extract<31:24>(v5818)
  t676 = extract<23:16>(v5818)
  t677 = extract<15:8>(v5818)
  t678 = extract<63:56>(v5837)
  t679 = extract<55:48>(v5837)
  t680 = extract<47:40>(v5837)
  t681 = extract<39:32>(v5837)
  t682 = extract<31:24>(v5837)
  t683 = extract<23:16>(v5837)
  t684 = extract<15:8>(v5837)
  t685 = extract<63:56>(v5898)
  t686 = extract<55:48>(v5898)
  t687 = extract<47:40>(v5898)
  t688 = extract<39:32>(v5898)
  t689 = extract<31:24>(v5898)
  t690 = extract<23:16>(v5898)
  t691 = extract<15:8>(v5898)
  t692 = extract<63:56>(v6070)
  t693 = extract<55:48>(v6070)
  t694 = extract<47:40>(v6070)
  t695 = extract<39:32>(v6070)
  t696 = extract<31:24>(v6070)
  t697 = extract<23:16>(v6070)
  t698 = extract<15:8>(v6070)
  t699 = extract<63:56>(v6900)
  t700 = extract<55:48>(v6900)
  t701 = extract<47:40>(v6900)
  t702 = extract<39:32>(v6900)
  t703 = extract<31:24>(v6900)
  t704 = extract<23:16>(v6900)
  t705 = extract<15:8>(v6900)
  t706 = (extract<31:0>(v6900) >> 0x1)
  t707 = (v6913 & 0x7f)
  t708 = extract<63:56>(v7179)
  t709 = extract<55:48>(v7179)
  t710 = extract<47:40>(v7179)
  t711 = extract<39:32>(v7179)
  t712 = extract<31:24>(v7179)
  t713 = extract<23:16>(v7179)
  t714 = extract<15:8>(v7179)
  t715 = extract<63:56>(v7252)
  t716 = extract<55:48>(v7252)
  t717 = extract<47:40>(v7252)
  t718 = extract<39:32>(v7252)
  t719 = extract<31:24>(v7252)
  t720 = extract<23:16>(v7252)
  t721 = extract<15:8>(v7252)
  t722 = extract<63:56>(v7265)
  t723 = extract<55:48>(v7265)
  t724 = extract<47:40>(v7265)
  t725 = extract<39:32>(v7265)
  t726 = extract<31:24>(v7265)
  t727 = extract<23:16>(v7265)
  t728 = extract<15:8>(v7265)
  t729 = extract<63:56>(v7278)
  t730 = extract<55:48>(v7278)
  t731 = extract<47:40>(v7278)
  t732 = extract<39:32>(v7278)
  t733 = extract<31:24>(v7278)
  t734 = extract<23:16>(v7278)
  t735 = extract<15:8>(v7278)
  t736 = extract<63:56>(v7317)
  t737 = extract<55:48>(v7317)
  t738 = extract<47:40>(v7317)
  t739 = extract<39:32>(v7317)
  t740 = extract<31:24>(v7317)
  t741 = extract<23:16>(v7317)
  t742 = extract<15:8>(v7317)
  t743 = extract<63:56>(v7330)
  t744 = extract<55:48>(v7330)
  t745 = extract<47:40>(v7330)
  t746 = extract<39:32>(v7330)
  t747 = extract<31:24>(v7330)
  t748 = extract<23:16>(v7330)
  t749 = extract<15:8>(v7330)
  t750 = extract<63:56>(v7343)
  t751 = extract<55:48>(v7343)
  t752 = extract<47:40>(v7343)
  t753 = extract<39:32>(v7343)
  t754 = extract<31:24>(v7343)
  t755 = extract<23:16>(v7343)
  t756 = extract<15:8>(v7343)
  t757 = extract<63:56>(v7356)
  t758 = extract<55:48>(v7356)
  t759 = extract<47:40>(v7356)
  t760 = extract<39:32>(v7356)
  t761 = extract<31:24>(v7356)
  t762 = extract<23:16>(v7356)
  t763 = extract<15:8>(v7356)
  t764 = extract<63:56>(v7371)
  t765 = extract<55:48>(v7371)
  t766 = extract<47:40>(v7371)
  t767 = extract<39:32>(v7371)
  t768 = extract<31:24>(v7371)
  t769 = extract<23:16>(v7371)
  t770 = extract<15:8>(v7371)
  t771 = extract<63:56>(v7425)
  t772 = extract<55:48>(v7425)
  t773 = extract<47:40>(v7425)
  t774 = extract<39:32>(v7425)
  t775 = extract<31:24>(v7425)
  t776 = extract<23:16>(v7425)
  t777 = extract<15:8>(v7425)
  t778 = (extract<31:0>(v7445) & extract<31:0>(v7199))
  t779 = extract<63:56>(v7448)
  t780 = extract<55:48>(v7448)
  t781 = extract<47:40>(v7448)
  t782 = extract<39:32>(v7448)
  t783 = extract<31:24>(v7447)
  t784 = extract<23:16>(v7447)
  t785 = extract<15:8>(v7447)
  t786 = extract<63:56>(v7584)
  t787 = extract<55:48>(v7584)
  t788 = extract<47:40>(v7584)
  t789 = extract<39:32>(v7584)
  t790 = extract<31:24>(v7584)
  t791 = extract<23:16>(v7584)
  t792 = extract<15:8>(v7584)
  t793 = extract<63:56>(v7369)
  t794 = extract<55:48>(v7369)
  t795 = extract<47:40>(v7369)
  t796 = extract<39:32>(v7369)
  t797 = extract<31:24>(v7369)
  t798 = extract<23:16>(v7369)
  t799 = extract<15:8>(v7369)
  t800 = extract<63:56>(v8011)
  t801 = extract<55:48>(v8011)
  t802 = extract<47:40>(v8011)
  t803 = extract<39:32>(v8011)
  t804 = extract<31:24>(v8011)
  t805 = extract<23:16>(v8011)
  t806 = extract<15:8>(v8011)
  t807 = extract<63:56>(v8026)
  t808 = extract<55:48>(v8026)
  t809 = extract<47:40>(v8026)
  t810 = extract<39:32>(v8026)
  t811 = extract<31:24>(v8026)
  t812 = extract<23:16>(v8026)
  t813 = extract<15:8>(v8026)
  t814 = extract<63:56>(v8061)
  t815 = extract<55:48>(v8061)
  t816 = extract<47:40>(v8061)
  t817 = extract<39:32>(v8061)
  t818 = extract<31:24>(v8061)
  t819 = extract<23:16>(v8061)
  t820 = extract<15:8>(v8061)
  t821 = extract<63:56>(v8161)
  t822 = extract<55:48>(v8161)
  t823 = extract<47:40>(v8161)
  t824 = extract<39:32>(v8161)
  t825 = extract<31:24>(v8161)
  t826 = extract<23:16>(v8161)
  t827 = extract<15:8>(v8161)
  t828 = (extract<31:0>(v8179) & extract<31:0>(v8079))
  t829 = extract<63:56>(v8220)
  t830 = extract<55:48>(v8220)
  t831 = extract<47:40>(v8220)
  t832 = extract<39:32>(v8220)
  t833 = extract<31:24>(v8219)
  t834 = extract<23:16>(v8219)
  t835 = extract<15:8>(v8219)
  t836 = (extract<31:0>(v8725) & 0x1)
  t837 = extract<63:56>(v8728)
  t838 = extract<55:48>(v8728)
  t839 = extract<47:40>(v8728)
  t840 = extract<39:32>(v8728)
  t841 = extract<31:24>(v8727)
  t842 = extract<23:16>(v8727)
  t843 = extract<15:8>(v8727)
  t844 = extract<63:56>(v8658)
  t845 = extract<55:48>(v8658)
  t846 = extract<47:40>(v8658)
  t847 = extract<39:32>(v8658)
  t848 = extract<31:24>(v8658)
  t849 = extract<23:16>(v8658)
  t850 = extract<15:8>(v8658)
  t851 = extract<63:56>(v8857)
  t852 = extract<55:48>(v8857)
  t853 = extract<47:40>(v8857)
  t854 = extract<39:32>(v8857)
  t855 = extract<31:24>(v8857)
  t856 = extract<23:16>(v8857)
  t857 = extract<15:8>(v8857)
  t858 = extract<63:56>(v9394)
  t859 = extract<55:48>(v9394)
  t860 = extract<47:40>(v9394)
  t861 = extract<39:32>(v9394)
  t862 = extract<31:24>(v9394)
  t863 = extract<23:16>(v9394)
  t864 = extract<15:8>(v9394)
  t865 = extract<63:56>(v9485)
  t866 = extract<55:48>(v9485)
  t867 = extract<47:40>(v9485)
  t868 = extract<39:32>(v9485)
  t869 = extract<31:24>(v9485)
  t870 = extract<23:16>(v9485)
  t871 = extract<15:8>(v9485)
  t872 = extract<63:56>(v9821)
  t873 = extract<55:48>(v9821)
  t874 = extract<47:40>(v9821)
  t875 = extract<39:32>(v9821)
  t876 = extract<31:24>(v9821)
  t877 = extract<23:16>(v9821)
  t878 = extract<15:8>(v9821)
  t879 = extract<31:0>(v9996)
  t880 = (v9985 - v9978)
  t881 = (extract<31:0>(v9996) + zext<?>(v10022))
  t882 = (v10028 - (v10012 + zext<?>(v10046)))
  t883 = (0x1 | extract<31:0>(v9485))
  t884 = extract<63:56>(v10298)
  t885 = extract<55:48>(v10298)
  t886 = extract<47:40>(v10298)
  t887 = extract<39:32>(v10298)
  t888 = extract<31:24>(v10298)
  t889 = extract<23:16>(v10298)
  t890 = extract<15:8>(v10298)
  t891 = extract<63:56>(v10353)
  t892 = extract<55:48>(v10353)
  t893 = extract<47:40>(v10353)
  t894 = extract<39:32>(v10353)
  t895 = extract<31:24>(v10353)
  t896 = extract<23:16>(v10353)
  t897 = extract<15:8>(v10353)
  t898 = extract<63:56>(v9699)
  t899 = extract<55:48>(v9699)
  t900 = extract<47:40>(v9699)
  t901 = extract<39:32>(v9699)
  t902 = extract<31:24>(v9699)
  t903 = extract<23:16>(v9699)
  t904 = extract<15:8>(v9699)
  t905 = extract<63:56>(v9903)
  t906 = extract<55:48>(v9903)
  t907 = extract<47:40>(v9903)
  t908 = extract<39:32>(v9903)
  t909 = extract<31:24>(v9903)
  t910 = extract<23:16>(v9903)
  t911 = extract<15:8>(v9903)
  t912 = extract<63:56>(v10136)
  t913 = extract<55:48>(v10136)
  t914 = extract<47:40>(v10136)
  t915 = extract<39:32>(v10136)
  t916 = extract<31:24>(v10136)
  t917 = extract<23:16>(v10136)
  t918 = extract<15:8>(v10136)
  t919 = extract<63:56>(v10294)
  t920 = extract<55:48>(v10294)
  t921 = extract<47:40>(v10294)
  t922 = extract<39:32>(v10294)
  t923 = extract<31:24>(v10294)
  t924 = extract<23:16>(v10294)
  t925 = extract<15:8>(v10294)
  t926 = (extract<31:0>(v10421) & extract<31:0>(v10333))
  t927 = extract<63:56>(v10519)
  t928 = extract<55:48>(v10519)
  t929 = extract<47:40>(v10519)
  t930 = extract<39:32>(v10519)
  t931 = extract<31:24>(v10519)
  t932 = extract<23:16>(v10519)
  t933 = extract<15:8>(v10519)
  t934 = extract<63:56>(v10678)
  t935 = extract<55:48>(v10678)
  t936 = extract<47:40>(v10678)
  t937 = extract<39:32>(v10678)
  t938 = extract<31:24>(v10678)
  t939 = extract<23:16>(v10678)
  t940 = extract<15:8>(v10678)
  t941 = extract<63:56>(v10720)
  t942 = extract<55:48>(v10720)
  t943 = extract<47:40>(v10720)
  t944 = extract<39:32>(v10720)
  t945 = extract<31:24>(v10720)
  t946 = extract<23:16>(v10720)
  t947 = extract<15:8>(v10720)
  t948 = extract<63:56>(v10947)
  t949 = extract<55:48>(v10947)
  t950 = extract<47:40>(v10947)
  t951 = extract<39:32>(v10947)
  t952 = extract<31:24>(v10947)
  t953 = extract<23:16>(v10947)
  t954 = extract<15:8>(v10947)
  t955 = extract<63:56>(v11070)
  t956 = extract<55:48>(v11070)
  t957 = extract<47:40>(v11070)
  t958 = extract<39:32>(v11070)
  t959 = extract<31:24>(v11070)
  t960 = extract<23:16>(v11070)
  t961 = extract<15:8>(v11070)
  t962 = extract<63:56>(v11147)
  t963 = extract<55:48>(v11147)
  t964 = extract<47:40>(v11147)
  t965 = extract<39:32>(v11147)
  t966 = extract<31:24>(v11147)
  t967 = extract<23:16>(v11147)
  t968 = extract<15:8>(v11147)
  t969 = extract<63:56>(v11358)
  t970 = extract<55:48>(v11358)
  t971 = extract<47:40>(v11358)
  t972 = extract<39:32>(v11358)
  t973 = extract<31:24>(v11358)
  t974 = extract<23:16>(v11358)
  t975 = extract<15:8>(v11358)
  t976 = extract<63:56>(v11390)
  t977 = extract<55:48>(v11390)
  t978 = extract<47:40>(v11390)
  t979 = extract<39:32>(v11390)
  t980 = extract<31:24>(v11390)
  t981 = extract<23:16>(v11390)
  t982 = extract<15:8>(v11390)
  t983 = extract<63:56>(v11388)
  t984 = extract<55:48>(v11388)
  t985 = extract<47:40>(v11388)
  t986 = extract<39:32>(v11388)
  t987 = extract<31:24>(v11388)
  t988 = extract<23:16>(v11388)
  t989 = extract<15:8>(v11388)
  t990 = extract<7:0>(v11536)
  t991 = (0x2 * extract<7:0>(v11536))
  t992 = (0x3 * extract<7:0>(v11536))
  t993 = (0x4 * extract<7:0>(v11536))
  t994 = (0x5 * extract<7:0>(v11536))
  t995 = (0x6 * extract<7:0>(v11536))
  t996 = (0x7 * extract<7:0>(v11536))
  t997 = (0x8 * extract<7:0>(v11536))
  t998 = (0x9 * extract<7:0>(v11536))
  t999 = (0xa * extract<7:0>(v11536))
  t1000 = (0xb * extract<7:0>(v11536))
  t1001 = (0xc * extract<7:0>(v11536))
  t1002 = (0xd * extract<7:0>(v11536))
  t1003 = (0xe * extract<7:0>(v11536))
  t1004 = (0xf * extract<7:0>(v11536))
  t1005 = (0x10 * extract<7:0>(v11536))
  t1006 = (0x11 * extract<7:0>(v11536))
  t1007 = (0x12 * extract<7:0>(v11536))
  t1008 = (0x13 * extract<7:0>(v11536))
  t1009 = (0x14 * extract<7:0>(v11536))
  t1010 = (0x15 * extract<7:0>(v11536))
  t1011 = (0x16 * extract<7:0>(v11536))
  t1012 = (0x17 * extract<7:0>(v11536))
  t1013 = (0x18 * extract<7:0>(v11536))
  t1014 = (0x19 * extract<7:0>(v11536))
  t1015 = (0x1a * extract<7:0>(v11536))
  t1016 = (0x1b * extract<7:0>(v11536))
  t1017 = (0x1c * extract<7:0>(v11536))
  t1018 = (0x1d * extract<7:0>(v11536))
  t1019 = (0x1e * extract<7:0>(v11536))
  t1020 = (0x1f * extract<7:0>(v11536))
  t1021 = (0x20 * extract<7:0>(v11536))
  t1022 = (0x21 * extract<7:0>(v11536))
  t1023 = (0x22 * extract<7:0>(v11536))
  t1024 = (0x23 * extract<7:0>(v11536))
  t1025 = (0x24 * extract<7:0>(v11536))
  t1026 = (0x25 * extract<7:0>(v11536))
  t1027 = (0x26 * extract<7:0>(v11536))
  t1028 = (0x27 * extract<7:0>(v11536))
  t1029 = (0x28 * extract<7:0>(v11536))
  t1030 = (0x29 * extract<7:0>(v11536))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016cf51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413be727: mov rbp, rsp
    rbp = v2783;

    // 0x1413be731: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1413be739: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1413be799: imul rax, rdi
    rax = v2898;

    // 0x1413be7b7: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1413be817: mov r10, r11
    r10 = v2951;

    // 0x1413be81a: xor r10, r9
    r10 = t1;

    // 0x1413be81d: imul r10, r9
    r10 = t2;

    // 0x1413be821: mov rcx, r10
    rcx = v3054;

    // 0x1413be824: shr rcx, 0x3c
    rcx = t3;

    // 0x1413be828: mov r8, r10
    r8 = v3054;

    // 0x1413be82b: shr r8, 0x20
    r8 = t4;

    // 0x1413be82f: shr r8, cl
    r8 = t5;

    // 0x1413be832: xor r8, r10
    r8 = t6;

    // 0x1413be835: imul r8, r9
    r8 = t7;

    // 0x1413be843: mov r10, r11
    r10 = v2951;

    // 0x1413be846: mov r14, r11
    r14 = v2951;

    // 0x1413be849: xor r10, r9
    r10 = t8;

    // 0x1413be84c: imul r10, r9
    r10 = t9;

    // 0x1413be850: mov rcx, r10
    rcx = v3107;

    // 0x1413be853: shr rcx, 0x3c
    rcx = t10;

    // 0x1413be857: mov rsi, r10
    rsi = v3107;

    // 0x1413be85a: shr rsi, 0x20
    rsi = t11;

    // 0x1413be85e: shr rsi, cl
    rsi = t12;

    // 0x1413be861: xor rsi, r10
    rsi = t13;

    // 0x1413be864: imul rsi, r9
    rsi = t14;

    // 0x1413be870: xor r8, rsi
    r8 = t15;

    // 0x1413be87f: xor rcx, r8
    rcx = t16;

    // 0x1413be889: setne al
    rax = t17;

    // 0x1413be88c: mov r11, rax
    r11 = v3201;

    // 0x1413be8a4: mov r9, r14
    r9 = v3098;

    // 0x1413be8a7: xor r9, r8
    r9 = t18;

    // 0x1413be8aa: imul r9, r8
    r9 = t19;

    // 0x1413be8ae: mov rcx, r9
    rcx = v3238;

    // 0x1413be8b1: shr rcx, 0x3c
    rcx = t20;

    // 0x1413be8b5: mov r10, r9
    r10 = v3238;

    // 0x1413be8b8: shr r10, 0x20
    r10 = t21;

    // 0x1413be8bc: shr r10, cl
    r10 = t22;

    // 0x1413be8bf: xor r10, r9
    r10 = t23;

    // 0x1413be8c2: imul r10, r8
    r10 = t24;

    // 0x1413be8c6: xor r10, rsi
    r10 = t25;

    // 0x1413be8c9: mov r15, rsi
    r15 = v3143;

    // 0x1413be8df: xor rax, r10
    rax = t26;

    // 0x1413be8e9: setne sil
    rsi = t27;

    // 0x1413be8f7: mov r9, r14
    r9 = v3098;

    // 0x1413be8fa: xor r9, r8
    r9 = t28;

    // 0x1413be8fd: imul r9, r8
    r9 = t29;

    // 0x1413be901: mov rcx, r9
    rcx = v3338;

    // 0x1413be904: shr rcx, 0x3c
    rcx = t30;

    // 0x1413be908: mov r10, r9
    r10 = v3338;

    // 0x1413be90b: shr r10, 0x20
    r10 = t31;

    // 0x1413be90f: shr r10, cl
    r10 = t32;

    // 0x1413be912: xor r10, r9
    r10 = t33;

    // 0x1413be915: imul r10, r8
    r10 = t34;

    // 0x1413be919: xor r10, r15
    r10 = t35;

    // 0x1413be92e: sete al
    rax = t36;

    // 0x1413be935: setne r9b
    r9 = t37;

    // 0x1413be93d: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1413be94f: mov r10, r13
    r10 = v3435;

    // 0x1413be952: xor r10, r9
    r10 = v3437;

    // 0x1413be959: mov rcx, r10
    rcx = v3448;

    // 0x1413be960: mov r8, r10
    r8 = v3448;

    // 0x1413be974: mov rax, r13
    rax = v3435;

    // 0x1413be977: xor rax, r14
    rax = v3477;

    // 0x1413be97e: mov rcx, rax
    rcx = v3488;

    // 0x1413be985: mov r15, rax
    r15 = v3488;

    // 0x1413be9b7: mov r10, r13
    r10 = v3435;

    // 0x1413be9ba: xor r10, r8
    r10 = v3555;

    // 0x1413be9c1: mov rcx, r10
    rcx = v3566;

    // 0x1413be9c8: mov r14, r10
    r14 = v3566;

    // 0x1413bea09: mov r10, r13
    r10 = v3435;

    // 0x1413bea0c: xor r10, r9
    r10 = v3655;

    // 0x1413bea13: mov rcx, r10
    rcx = v3666;

    // 0x1413bea1a: mov r14, r10
    r14 = v3666;

    // 0x1413bea4d: mov r14, rdi
    r14 = v3736;

    // 0x1413bea66: mov r8, rax
    r8 = v3756;

    // 0x1413bea69: mov r10, rax
    r10 = v3756;

    // 0x1413bea73: mov rcx, r8
    rcx = v3771;

    // 0x1413bea7a: mov rax, r8
    rax = v3771;

    // 0x1413bea87: mov r15, rax
    r15 = v3800;

    // 0x1413bea94: mov rax, r10
    rax = v3762;

    // 0x1413bea9e: mov rcx, r10
    rcx = v3820;

    // 0x1413beaa5: mov r8, r10
    r8 = v3820;

    // 0x1413beac7: mov r9, rax
    r9 = v3811;

    // 0x1413bead8: mov rcx, r9
    rcx = v3893;

    // 0x1413beadf: mov r10, r9
    r10 = v3893;

    // 0x1413beae6: shr r10, cl
    r10 = v3908;

    // 0x1413beb21: mov r9, rax
    r9 = v3811;

    // 0x1413beb2b: mov rcx, r9
    rcx = v3987;

    // 0x1413beb32: mov r10, r9
    r10 = v3987;

    // 0x1413beb53: mov r10, qword ptr [rbp - 0x18]
    r10 = v2938;

    // 0x1413beb5a: mov r9, rbx
    r9 = v2807;

    // 0x1413beb77: or rsi, rcx
    rsi = t38;

    // 0x1413beb84: mov rdx, r10
    rdx = v4043;

    // 0x1413beb93: or rax, rcx
    rax = v4132;

    // 0x1413beb9a: mov rbx, rsi
    rbx = v4094;

    // 0x1413beb9d: or rbx, r11
    rbx = t39;

    // 0x1413beba0: or rbx, qword ptr [rbp - 0x68]
    rbx = t40;

    // 0x1413beba4: or rbx, r14
    rbx = v4172;

    // 0x1413beba7: or rbx, rax
    rbx = v4179;

    // 0x1413bebb4: imul rcx, rbx
    rcx = t41;

    // 0x1413bebc2: add rax, rcx
    rax = t42;

    // 0x1413bebc5: mov r10, rax
    r10 = v4201;

    // 0x1413bebf1: mov rcx, r13
    rcx = v3435;

    // 0x1413bec02: mov rax, rcx
    rax = v4255;

    // 0x1413bec08: mov rsi, rax
    rsi = v4266;

    // 0x1413bec10: imul r10, qword ptr [r12 + 0xe8]
    r10 = t43;

    // 0x1413bec27: imul rax, qword ptr [rbp - 0x48]
    rax = v4300;

    // 0x1413bec4f: mov rax, r13
    rax = v4327;

    // 0x1413bec55: mov r11, rdx
    r11 = v4339;

    // 0x1413bec58: add rax, rsi
    rax = v4271;

    // 0x1413bec68: lea rsi, [rax + r10]
    rsi = v4361;

    // 0x1413bec6f: add r10, r10
    r10 = v4365;

    // 0x1413bec72: mov rdi, rsi
    rdi = v4363;

    // 0x1413bec75: sub rsi, r10
    rsi = v4363;

    // 0x1413bec78: mov r10, rax
    r10 = v4345;

    // 0x1413bec86: mov r10, rax
    r10 = v4345;

    // 0x1413becb6: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1413becc8: mov r15, r12
    r15 = v2673;

    // 0x1413beccb: mov r12, rdx
    r12 = v4506;

    // 0x1413becce: xor r12, rdi
    r12 = t44;

    // 0x1413becd1: imul r12, rdi
    r12 = t45;

    // 0x1413becd5: mov rcx, r12
    rcx = v4521;

    // 0x1413becd8: shr rcx, 0x3c
    rcx = t46;

    // 0x1413becdc: mov r10, r12
    r10 = v4521;

    // 0x1413becdf: shr r10, 0x20
    r10 = t47;

    // 0x1413bece3: shr r10, cl
    r10 = t48;

    // 0x1413beced: xor r10, r12
    r10 = t49;

    // 0x1413becf0: imul r10, rdi
    r10 = t50;

    // 0x1413becfe: mov r12, rdx
    r12 = v4506;

    // 0x1413bed01: xor r12, rdi
    r12 = t51;

    // 0x1413bed04: imul r12, rdi
    r12 = t52;

    // 0x1413bed08: mov rcx, r12
    rcx = v4586;

    // 0x1413bed0b: shr rcx, 0x3c
    rcx = t53;

    // 0x1413bed0f: mov rsi, r12
    rsi = v4586;

    // 0x1413bed12: shr rsi, 0x20
    rsi = t54;

    // 0x1413bed16: shr rsi, cl
    rsi = t55;

    // 0x1413bed19: xor rsi, r12
    rsi = t56;

    // 0x1413bed1c: imul rsi, rdi
    rsi = t57;

    // 0x1413bed20: xor r10, rsi
    r10 = t58;

    // 0x1413bed2d: mov rax, rdx
    rax = v4506;

    // 0x1413bed30: xor rax, r13
    rax = t59;

    // 0x1413bed33: imul rax, r13
    rax = t60;

    // 0x1413bed37: mov rcx, rax
    rcx = v4644;

    // 0x1413bed3a: shr rcx, 0x3c
    rcx = t61;

    // 0x1413bed3e: mov r12, rax
    r12 = v4644;

    // 0x1413bed41: shr r12, 0x20
    r12 = t62;

    // 0x1413bed45: shr r12, cl
    r12 = t63;

    // 0x1413bed52: add rdi, r10
    rdi = t64;

    // 0x1413bed55: xor r12, rax
    r12 = t65;

    // 0x1413bed58: imul r12, r13
    r12 = t66;

    // 0x1413bed5c: xor r12, rsi
    r12 = t67;

    // 0x1413bed69: mov r10, rdx
    r10 = v4506;

    // 0x1413bed6c: xor r10, rax
    r10 = t68;

    // 0x1413bed6f: imul r10, rax
    r10 = t69;

    // 0x1413bed73: mov rcx, r10
    rcx = v4712;

    // 0x1413bed76: shr rcx, 0x3c
    rcx = t70;

    // 0x1413bed7a: mov r13, r10
    r13 = v4712;

    // 0x1413bed7d: shr r13, 0x20
    r13 = t71;

    // 0x1413bed81: shr r13, cl
    r13 = t72;

    // 0x1413bed8e: xor rcx, r12
    rcx = t73;

    // 0x1413bed91: xor r13, r10
    r13 = t74;

    // 0x1413bed94: imul r13, rax
    r13 = t75;

    // 0x1413bed98: xor r13, rsi
    r13 = t76;

    // 0x1413beda5: xor rax, r13
    rax = t77;

    // 0x1413bedab: or rax, rcx
    rax = t78;

    // 0x1413bedb5: mov rax, qword ptr [rbp - 0x28]
    rax = v2906;

    // 0x1413bedc1: mov r10, qword ptr [r15]
    r10 = v2710;

    // 0x1413bedc4: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x1413bedcc: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x1413bedd4: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x1413beddf: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x1413beded: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2988;

    // 0x1413bedf9: sete r12b
    r12 = t79;

    // 0x1413bee07: xor rdx, rax
    rdx = t80;

    // 0x1413bee0a: imul rdx, rax
    rdx = t81;

    // 0x1413bee0e: mov rcx, rdx
    rcx = v4888;

    // 0x1413bee11: shr rcx, 0x3c
    rcx = t82;

    // 0x1413bee15: mov r13, rdx
    r13 = v4888;

    // 0x1413bee18: shr r13, 0x20
    r13 = t83;

    // 0x1413bee1c: shr r13, cl
    r13 = t84;

    // 0x1413bee23: xor r13, rdx
    r13 = t85;

    // 0x1413bee26: imul r13, rax
    r13 = t86;

    // 0x1413bee2a: xor r13, rsi
    r13 = t87;

    // 0x1413bee3d: sete r8b
    r8 = t88;

    // 0x1413bee41: and r8d, r12d
    r8 = t89;

    // 0x1413bee44: imul r8, rdi
    r8 = t90;

    // 0x1413bee52: mov rsi, r14
    rsi = v4977;

    // 0x1413bee55: sub rsi, r8
    rsi = t91;

    // 0x1413bee58: imul rsi, qword ptr [rbp - 0x48]
    rsi = v4981;

    // 0x1413bee5d: mov rax, qword ptr [rbp - 0x98]
    rax = v3307;

    // 0x1413bee64: or rax, qword ptr [rbp - 0xa8]
    rax = t92;

    // 0x1413bee6b: sete cl
    rcx = t93;

    // 0x1413bee71: and al, cl
    rax = t94;

    // 0x1413bee73: movzx ecx, al
    rcx = t95;

    // 0x1413bee76: mov rax, qword ptr [rbp - 0x50]
    rax = v3409;

    // 0x1413bee7a: and eax, ecx
    rax = t96;

    // 0x1413bee8a: imul rcx, rbx
    rcx = t97;

    // 0x1413bee98: add rdi, rcx
    rdi = t98;

    // 0x1413bee9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3098;

    // 0x1413bee9f: imul rdi, rdx
    rdi = t99;

    // 0x1413beeb1: xor rdx, rdi
    rdx = t100;

    // 0x1413beeb4: imul rdx, rdi
    rdx = t101;

    // 0x1413beeb8: mov rcx, rdx
    rcx = v5080;

    // 0x1413beebb: shr rcx, 0x3c
    rcx = t102;

    // 0x1413beebf: mov rbx, rdx
    rbx = v5080;

    // 0x1413beec2: shr rbx, 0x20
    rbx = t103;

    // 0x1413beec6: shr rbx, cl
    rbx = t104;

    // 0x1413beec9: xor rbx, rdx
    rbx = t105;

    // 0x1413beecc: imul rbx, rdi
    rbx = t106;

    // 0x1413beed0: xor rbx, qword ptr [rbp - 0xe0]
    rbx = t107;

    // 0x1413beed7: add rsi, r8
    rsi = t108;

    // 0x1413beee4: add rcx, rbx
    rcx = t109;

    // 0x1413beeeb: sub rbx, rsi
    rbx = t110;

    // 0x1413beef8: add r8, rbx
    r8 = t111;

    // 0x1413beefb: imul r8, rax
    r8 = t112;

    // 0x1413beeff: add r8, rsi
    r8 = t113;

    // 0x1413bef02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3435;

    // 0x1413bef09: sub r11, rdx
    r11 = v4557;

    // 0x1413bef0c: mov r12, qword ptr [rbp - 0x58]
    r12 = v4145;

    // 0x1413bef14: add r11, rdx
    r11 = v5186;

    // 0x1413bef21: xor rdx, rbx
    rdx = v5210;

    // 0x1413bef28: mov rcx, rdx
    rcx = v5219;

    // 0x1413bef2f: mov rsi, rdx
    rsi = v5219;

    // 0x1413bef51: sub rdx, r8
    rdx = t114;

    // 0x1413bef58: imul rdx, rbx
    rdx = v5268;

    // 0x1413bef5c: mov r13, rsi
    r13 = v5259;

    // 0x1413bef5f: sub r13, r8
    r13 = t115;

    // 0x1413bef62: sub r13, rdx
    r13 = t116;

    // 0x1413bef6f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3811;

    // 0x1413bef7d: mov rcx, rdi
    rcx = v5311;

    // 0x1413bef84: mov rax, rdi
    rax = v5311;

    // 0x1413bef98: add rcx, r13
    rcx = t117;

    // 0x1413befa9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3736;

    // 0x1413befb4: lea rdi, [rdx + rcx]
    rdi = v5278;

    // 0x1413befb8: add rdi, r8
    rdi = t118;

    // 0x1413befbb: sub rax, r8
    rax = t119;

    // 0x1413befbe: sub rax, rdx
    rax = t120;

    // 0x1413befc1: sub rax, rcx
    rax = v5392;

    // 0x1413befce: sub rcx, rdi
    rcx = t121;

    // 0x1413befd6: sub rax, rcx
    rax = v5400;

    // 0x1413befe3: add rdx, rax
    rdx = t122;

    // 0x1413befe6: add rdi, r10
    rdi = t123;

    // 0x1413befe9: add rdi, rcx
    rdi = v5440;

    // 0x1413beff6: add r15, rdi
    r15 = t124;

    // 0x1413beffe: add r15, rdx
    r15 = v5458;

    // 0x1413bf001: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3201;

    // 0x1413bf008: or r9, qword ptr [rbp - 0x68]
    r9 = t125;

    // 0x1413bf00c: or r9, qword ptr [rbp - 0xc0]
    r9 = t126;

    // 0x1413bf021: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4810;

    // 0x1413bf025: imul rdx, rcx
    rdx = t127;

    // 0x1413bf029: or r9, r13
    r9 = v5487;

    // 0x1413bf02c: imul r9, rcx
    r9 = t128;

    // 0x1413bf03e: imul r8, r9
    r8 = t129;

    // 0x1413bf042: add r8, rdx
    r8 = t130;

    // 0x1413bf045: imul rcx, rdi
    rcx = t131;

    // 0x1413bf049: imul r9, rax
    r9 = t132;

    // 0x1413bf04d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4864;

    // 0x1413bf051: add rcx, rdi
    rcx = v5531;

    // 0x1413bf054: add r9, rcx
    r9 = t133;

    // 0x1413bf057: mov rcx, r12
    rcx = v5196;

    // 0x1413bf05e: add r9, r8
    r9 = v5523;

    // 0x1413bf061: mov r12, qword ptr [rbp - 0x78]
    r12 = v4510;

    // 0x1413bf08a: add rdx, qword ptr [rbp - 0x80]
    rdx = v4823;

    // 0x1413bf08e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2807;

    // 0x1413bf09f: or rdi, qword ptr [rbp - 0xe8]
    rdi = v2826;

    // 0x1413bf0a6: or rdi, r13
    rdi = v5368;

    // 0x1413bf0a9: or rdi, rcx
    rdi = v5557;

    // 0x1413bf0b0: add rdi, rax
    rdi = v5597;

    // 0x1413bf0b8: mov rax, qword ptr [rbp - 0x18]
    rax = v4285;

    // 0x1413bf0cc: mov r9, qword ptr [rbp - 0x50]
    r9 = v5020;

    // 0x1413bf0d0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5137;

    // 0x1413bf0d4: imul rdx, r9
    rdx = t134;

    // 0x1413bf0d8: mov rcx, r10
    rcx = v4808;

    // 0x1413bf0db: lea rax, [r10 + rdx]
    rax = t135;

    // 0x1413bf0df: mov r10, rdx
    r10 = v5700;

    // 0x1413bf0ec: sub r8, rax
    r8 = t136;

    // 0x1413bf0ef: imul r8, rbx
    r8 = v5712;

    // 0x1413bf0fa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3149;

    // 0x1413bf0fe: imul r14, rdi
    r14 = v5724;

    // 0x1413bf10f: imul rdx, r9
    rdx = t137;

    // 0x1413bf113: sub r14, rdx
    r14 = t138;

    // 0x1413bf120: add r11, r14
    r11 = t139;

    // 0x1413bf123: imul r11, rbx
    r11 = v5762;

    // 0x1413bf12a: or rbx, r13
    rbx = v5774;

    // 0x1413bf12d: or rbx, qword ptr [rbp - 0x58]
    rbx = v5781;

    // 0x1413bf131: or rbx, r9
    rbx = t140;

    // 0x1413bf134: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4849;

    // 0x1413bf13b: mov r9, qword ptr [rbp - 0x28]
    r9 = v4836;

    // 0x1413bf13f: sub r9, rdi
    r9 = t141;

    // 0x1413bf142: imul rbx, r9
    rbx = t142;

    // 0x1413bf146: add rbx, rdi
    rbx = t143;

    // 0x1413bf151: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5056;

    // 0x1413bf15d: sub rsi, r10
    rsi = t144;

    // 0x1413bf160: sub rsi, r8
    rsi = t145;

    // 0x1413bf16d: add rdi, rsi
    rdi = t146;

    // 0x1413bf170: add r8, rax
    r8 = t147;

    // 0x1413bf17d: add rax, r8
    rax = t148;

    // 0x1413bf184: add rax, rdi
    rax = v5886;

    // 0x1413bf1a4: sub r14, r11
    r14 = t149;

    // 0x1413bf1b1: add rax, r14
    rax = t150;

    // 0x1413bf1b8: sub r14, rax
    r14 = v5938;

    // 0x1413bf1c5: add rsi, r14
    rsi = t151;

    // 0x1413bf1cd: sub r14, rsi
    r14 = v5960;

    // 0x1413bf1da: add rdi, r14
    rdi = t152;

    // 0x1413bf1e2: add rdx, qword ptr [rbp - 0x38]
    rdx = t153;

    // 0x1413bf1e6: add rdx, r11
    rdx = t154;

    // 0x1413bf1e9: add rdx, rax
    rdx = v6012;

    // 0x1413bf1ec: add rdx, rsi
    rdx = v6020;

    // 0x1413bf1ef: add rdx, rdi
    rdx = v6028;

    // 0x1413bf1fc: add rax, rdx
    rax = t155;

    // 0x1413bf1ff: add rax, r15
    rax = t156;

    // 0x1413bf209: pop rbp
    rbp = v2057;

    // 0x1422843ef: mov rbp, rsp
    rbp = v6075;

    // 0x1422843f9: mov r13, r12
    r13 = v5571;

    // 0x1422843fc: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142284404: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v5202;

    // 0x14228440c: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v5919;

    // 0x14228442b: mov r15, rax
    r15 = v6116;

    // 0x14228443b: mov r11, rcx
    r11 = v6107;

    // 0x142284448: mov rsi, rdi
    rsi = v6101;

    // 0x14228444b: xor rsi, rdx
    rsi = v6138;

    // 0x142284452: mov rcx, rsi
    rcx = v6149;

    // 0x142284459: mov r8, rsi
    r8 = v6149;

    // 0x142284466: mov rbx, r8
    rbx = v6178;

    // 0x142284473: mov r8, rdi
    r8 = v6101;

    // 0x142284476: xor r8, rsi
    r8 = v6187;

    // 0x14228447d: mov rcx, r8
    rcx = v6198;

    // 0x142284484: mov r9, r8
    r9 = v6198;

    // 0x1422844b3: mov r9, rcx
    r9 = v6270;

    // 0x1422844ce: mov rsi, rdi
    rsi = v6101;

    // 0x1422844d1: xor rsi, rdx
    rsi = v6290;

    // 0x1422844d8: mov rcx, rsi
    rcx = v6312;

    // 0x1422844df: mov r8, rsi
    r8 = v6312;

    // 0x14228450d: or rcx, r9
    rcx = v6277;

    // 0x14228451d: mov r8, rdi
    r8 = v6101;

    // 0x142284520: xor r8, rsi
    r8 = v6406;

    // 0x142284527: mov rcx, r8
    rcx = v6417;

    // 0x14228452e: mov r9, r8
    r9 = v6417;

    // 0x142284568: imul rdx, rcx
    rdx = v6506;

    // 0x14228456c: mov rbx, rcx
    rbx = v6488;

    // 0x1422845d3: or rcx, rdi
    rcx = v6572;

    // 0x1422845dd: mov rsi, r8
    rsi = v6636;

    // 0x1422845e0: mov r9, r8
    r9 = v6636;

    // 0x1422845ec: imul rax, rcx
    rax = v6658;

    // 0x142284617: imul r8, rbx
    r8 = v6705;

    // 0x14228461e: imul rax, rcx
    rax = v6719;

    // 0x14228462f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1422846aa: mov r11, qword ptr [r13 + 0x198]
    r11 = v5898;

    // 0x1422846b8: shr r11d, 1
    r11 = t157;

    // 0x1422846bb: and r11d, 0x7f
    r11 = t158;

    // 0x1422846c9: mov rsi, r11
    rsi = v6922;

    // 0x1422846cc: xor rsi, r10
    rsi = t159;

    // 0x1422846cf: imul rsi, r10
    rsi = t160;

    // 0x1422846d3: mov rcx, rsi
    rcx = v6940;

    // 0x1422846d6: shr rcx, 0x3c
    rcx = t161;

    // 0x1422846da: mov r8, rsi
    r8 = v6940;

    // 0x1422846dd: shr r8, 0x20
    r8 = t162;

    // 0x1422846e1: shr r8, cl
    r8 = t163;

    // 0x1422846e4: xor r8, rsi
    r8 = t164;

    // 0x1422846f1: mov rbx, r11
    rbx = v6922;

    // 0x1422846f4: xor rbx, rsi
    rbx = t165;

    // 0x1422846f7: imul rbx, rsi
    rbx = t166;

    // 0x1422846fb: mov rcx, rbx
    rcx = v6987;

    // 0x1422846fe: shr rcx, 0x3c
    rcx = t167;

    // 0x142284702: mov r14, rbx
    r14 = v6987;

    // 0x142284705: shr r14, 0x20
    r14 = t168;

    // 0x142284709: shr r14, cl
    r14 = t169;

    // 0x14228470c: imul r8, r10
    r8 = t170;

    // 0x142284710: xor r14, rbx
    r14 = t171;

    // 0x142284713: imul r14, rsi
    r14 = t172;

    // 0x142284717: xor r8, r14
    r8 = t173;

    // 0x142284724: mov r10, r11
    r10 = v6922;

    // 0x142284727: xor r10, rsi
    r10 = t174;

    // 0x14228472a: imul r10, rsi
    r10 = t175;

    // 0x14228472e: mov rcx, r10
    rcx = v7049;

    // 0x142284731: shr rcx, 0x3c
    rcx = t176;

    // 0x142284735: mov rbx, r10
    rbx = v7049;

    // 0x142284738: shr rbx, 0x20
    rbx = t177;

    // 0x14228473c: shr rbx, cl
    rbx = t178;

    // 0x142284749: xor rcx, r8
    rcx = t179;

    // 0x14228474c: xor rbx, r10
    rbx = t180;

    // 0x14228474f: imul rbx, rsi
    rbx = t181;

    // 0x142284753: xor rbx, r14
    rbx = t182;

    // 0x142284760: xor rax, rbx
    rax = t183;

    // 0x142284763: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6103;

    // 0x142284778: imul r12, rdi
    r12 = v6806;

    // 0x142284780: imul r15, rdi
    r15 = v6844;

    // 0x142284788: mov r12, rdi
    r12 = v6572;

    // 0x14228478e: or rax, rcx
    rax = t184;

    // 0x1422847a0: sete r8b
    r8 = t185;

    // 0x1422847ae: mov rdi, r11
    rdi = v6922;

    // 0x1422847b1: xor rdi, rsi
    rdi = t186;

    // 0x1422847b4: imul rdi, rsi
    rdi = t187;

    // 0x1422847b8: mov rcx, rdi
    rcx = v7212;

    // 0x1422847bb: shr rcx, 0x3c
    rcx = t188;

    // 0x1422847bf: mov rax, rdi
    rax = v7212;

    // 0x1422847c2: shr rax, 0x20
    rax = t189;

    // 0x1422847c6: shr rax, cl
    rax = t190;

    // 0x1422847d0: mov rcx, qword ptr [r13]
    rcx = v5470;

    // 0x1422847db: mov rcx, qword ptr [r13 + 8]
    rcx = v5563;

    // 0x1422847e3: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x1422847f3: mov rcx, qword ptr [r13 + 0x50]
    rcx = v5653;

    // 0x1422847fb: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x142284809: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v5672;

    // 0x142284817: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x142284825: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x142284833: mov r10, qword ptr [r13 + 0x158]
    r10 = v5837;

    // 0x14228483a: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x142284856: xor rax, rdi
    rax = t191;

    // 0x142284859: imul rax, rsi
    rax = t192;

    // 0x14228485d: xor rax, r14
    rax = t193;

    // 0x14228486a: xor rcx, rax
    rcx = t194;

    // 0x142284879: sete al
    rax = t195;

    // 0x14228487c: and eax, r8d
    rax = t196;

    // 0x14228487f: mov rdx, rax
    rdx = v7448;

    // 0x142284893: mov r15, rbx
    r15 = v7114;

    // 0x142284899: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6124;

    // 0x1422848ad: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7491;

    // 0x1422848b2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6854;

    // 0x1422848bc: imul r9, rdx
    r9 = t197;

    // 0x1422848c0: sub rax, r9
    rax = t198;

    // 0x1422848cd: add rcx, rax
    rcx = t199;

    // 0x1422848e7: add rdx, r9
    rdx = t200;

    // 0x1422848ea: sub rax, r9
    rax = t201;

    // 0x1422848ed: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6591;

    // 0x1422848f1: imul rcx, rsi
    rcx = v7535;

    // 0x1422848f5: add rdx, rcx
    rdx = t202;

    // 0x1422848fc: sub rax, rcx
    rax = t203;

    // 0x142284909: add rbx, rax
    rbx = t204;

    // 0x142284926: mov rdi, r15
    rdi = v7470;

    // 0x142284939: imul rdx, rsi
    rdx = v7651;

    // 0x14228493d: mov r15, rsi
    r15 = v7578;

    // 0x14228494d: mov r13, rdi
    r13 = v7639;

    // 0x142284981: imul rsi, r12
    rsi = v7694;

    // 0x142284996: mov rax, r10
    rax = v7369;

    // 0x142284999: xor rax, rdx
    rax = t205;

    // 0x14228499c: imul rax, rdx
    rax = t206;

    // 0x1422849a0: mov rcx, rax
    rcx = v7773;

    // 0x1422849a3: shr rcx, 0x3c
    rcx = t207;

    // 0x1422849a7: mov rdi, rax
    rdi = v7773;

    // 0x1422849aa: shr rdi, 0x20
    rdi = t208;

    // 0x1422849ae: shr rdi, cl
    rdi = t209;

    // 0x1422849b1: xor rdi, rax
    rdi = t210;

    // 0x1422849b4: mov r8, rdi
    r8 = v7802;

    // 0x1422849c1: mov rdi, r10
    rdi = v7369;

    // 0x1422849c4: xor rdi, rax
    rdi = t211;

    // 0x1422849c7: imul rdi, rax
    rdi = t212;

    // 0x1422849cb: mov rcx, rdi
    rcx = v7822;

    // 0x1422849ce: shr rcx, 0x3c
    rcx = t213;

    // 0x1422849d2: mov rsi, rdi
    rsi = v7822;

    // 0x1422849d5: shr rsi, 0x20
    rsi = t214;

    // 0x1422849d9: shr rsi, cl
    rsi = t215;

    // 0x1422849dc: imul r8, rdx
    r8 = t216;

    // 0x1422849e0: xor rsi, rdi
    rsi = t217;

    // 0x1422849e3: imul rsi, rax
    rsi = t218;

    // 0x1422849f1: mov rdx, r10
    rdx = v7369;

    // 0x1422849f4: xor rdx, rax
    rdx = t219;

    // 0x1422849f7: imul rdx, rax
    rdx = t220;

    // 0x1422849fb: mov rcx, rdx
    rcx = v7877;

    // 0x1422849fe: shr rcx, 0x3c
    rcx = t221;

    // 0x142284a02: mov rdi, rdx
    rdi = v7877;

    // 0x142284a05: shr rdi, 0x20
    rdi = t222;

    // 0x142284a09: shr rdi, cl
    rdi = t223;

    // 0x142284a0c: xor rdi, rdx
    rdi = t224;

    // 0x142284a0f: imul rdi, rax
    rdi = t225;

    // 0x142284a13: xor rdi, rsi
    rdi = t226;

    // 0x142284a20: xor r9, rdi
    r9 = t227;

    // 0x142284a2d: mov rdx, r10
    rdx = v7369;

    // 0x142284a37: xor rdx, rax
    rdx = t228;

    // 0x142284a3a: imul rdx, rax
    rdx = t229;

    // 0x142284a3e: mov rcx, rdx
    rcx = v7955;

    // 0x142284a41: shr rcx, 0x3c
    rcx = t230;

    // 0x142284a45: mov rdi, rdx
    rdi = v7955;

    // 0x142284a48: shr rdi, 0x20
    rdi = t231;

    // 0x142284a4c: shr rdi, cl
    rdi = t232;

    // 0x142284a4f: xor rdi, rdx
    rdi = t233;

    // 0x142284a52: imul rdi, rax
    rdi = t234;

    // 0x142284a56: xor rdi, rsi
    rdi = t235;

    // 0x142284a63: xor rax, rdi
    rax = t236;

    // 0x142284a66: imul rbx, r12
    rbx = v7613;

    // 0x142284a71: xor r8, rsi
    r8 = t237;

    // 0x142284a82: add rdx, r8
    rdx = t238;

    // 0x142284a88: or rax, r9
    rax = t239;

    // 0x142284a92: sete r8b
    r8 = t240;

    // 0x142284aa0: mov rdi, r10
    rdi = v7369;

    // 0x142284aa3: xor rdi, rax
    rdi = t241;

    // 0x142284aa6: imul rdi, rax
    rdi = t242;

    // 0x142284aaa: mov rcx, rdi
    rcx = v8092;

    // 0x142284aad: shr rcx, 0x3c
    rcx = t243;

    // 0x142284ab1: mov r9, rdi
    r9 = v8092;

    // 0x142284ab4: shr r9, 0x20
    r9 = t244;

    // 0x142284ab8: shr r9, cl
    r9 = t245;

    // 0x142284ac5: mov r10, qword ptr [rbp - 0x28]
    r10 = v6747;

    // 0x142284ad0: xor r9, rdi
    r9 = t246;

    // 0x142284ad3: imul r9, rax
    r9 = t247;

    // 0x142284ad7: xor r9, rsi
    r9 = t248;

    // 0x142284ae6: xor rax, r9
    rax = t249;

    // 0x142284af0: sete sil
    rsi = t250;

    // 0x142284afe: xor r11, rax
    r11 = t251;

    // 0x142284b01: imul r11, rax
    r11 = t252;

    // 0x142284b05: mov rcx, r11
    rcx = v8190;

    // 0x142284b08: shr rcx, 0x3c
    rcx = t253;

    // 0x142284b0c: mov rdi, r11
    rdi = v8190;

    // 0x142284b0f: shr rdi, 0x20
    rdi = t254;

    // 0x142284b13: shr rdi, cl
    rdi = t255;

    // 0x142284b16: and esi, r8d
    rsi = t256;

    // 0x142284b1d: xor rdi, r11
    rdi = t257;

    // 0x142284b20: imul rdi, rax
    rdi = t258;

    // 0x142284b24: xor rdi, r14
    rdi = t259;

    // 0x142284b27: imul rdx, rsi
    rdx = t260;

    // 0x142284b2b: sub rdi, rdx
    rdi = t261;

    // 0x142284b38: add r14, rdi
    r14 = t262;

    // 0x142284b45: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6101;

    // 0x142284b4c: xor rdi, rax
    rdi = v8278;

    // 0x142284b53: mov rcx, rdi
    rcx = v8289;

    // 0x142284b5a: mov r8, rdi
    r8 = v8289;

    // 0x142284b64: imul r14, qword ptr [rbp - 0x88]
    r14 = t263;

    // 0x142284b6c: add r14, rdx
    r14 = t264;

    // 0x142284b80: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7317;

    // 0x142284b87: mov rdi, r9
    rdi = v8343;

    // 0x142284b8a: xor rdi, rax
    rdi = t265;

    // 0x142284b8d: imul rdi, rax
    rdi = t266;

    // 0x142284b91: mov rcx, rdi
    rcx = v8354;

    // 0x142284b94: shr rcx, 0x3c
    rcx = t267;

    // 0x142284b98: mov rdx, rdi
    rdx = v8354;

    // 0x142284b9b: shr rdx, 0x20
    rdx = t268;

    // 0x142284b9f: shr rdx, cl
    rdx = t269;

    // 0x142284ba6: mov r10, r8
    r10 = v8383;

    // 0x142284bad: xor rdx, rdi
    rdx = t270;

    // 0x142284bb0: imul rdx, rax
    rdx = t271;

    // 0x142284bbe: mov rdi, r9
    rdi = v8343;

    // 0x142284bc1: mov rsi, r9
    rsi = v8343;

    // 0x142284bc4: xor rdi, rax
    rdi = t272;

    // 0x142284bc7: imul rdi, rax
    rdi = t273;

    // 0x142284bcb: mov rcx, rdi
    rcx = v8427;

    // 0x142284bce: shr rcx, 0x3c
    rcx = t274;

    // 0x142284bd2: mov r8, rdi
    r8 = v8427;

    // 0x142284bd5: shr r8, 0x20
    r8 = t275;

    // 0x142284bd9: shr r8, cl
    r8 = t276;

    // 0x142284bdc: xor r8, rdi
    r8 = t277;

    // 0x142284bdf: imul r8, rax
    r8 = t278;

    // 0x142284be3: xor r8, rdx
    r8 = t279;

    // 0x142284bf0: xor rax, r8
    rax = t280;

    // 0x142284bfd: xor r9, r8
    r9 = t281;

    // 0x142284c00: imul r9, r8
    r9 = t282;

    // 0x142284c04: mov rcx, r9
    rcx = v8492;

    // 0x142284c07: shr rcx, 0x3c
    rcx = t283;

    // 0x142284c0b: mov rdi, r9
    rdi = v8492;

    // 0x142284c0e: shr rdi, 0x20
    rdi = t284;

    // 0x142284c12: shr rdi, cl
    rdi = t285;

    // 0x142284c15: xor rdi, r9
    rdi = t286;

    // 0x142284c18: imul rdi, r8
    rdi = t287;

    // 0x142284c1c: xor rdi, rdx
    rdi = t288;

    // 0x142284c29: mov r9, rsi
    r9 = v8418;

    // 0x142284c2c: xor r9, r8
    r9 = t289;

    // 0x142284c2f: imul r9, r8
    r9 = t290;

    // 0x142284c33: mov rcx, r9
    rcx = v8550;

    // 0x142284c36: shr rcx, 0x3c
    rcx = t291;

    // 0x142284c3a: mov r11, r9
    r11 = v8550;

    // 0x142284c3d: shr r11, 0x20
    r11 = t292;

    // 0x142284c41: shr r11, cl
    r11 = t293;

    // 0x142284c4e: xor rcx, rdi
    rcx = t294;

    // 0x142284c51: or rcx, rax
    rcx = t295;

    // 0x142284c54: xor r11, r9
    r11 = t296;

    // 0x142284c57: imul r11, r8
    r11 = t297;

    // 0x142284c5b: xor r11, rdx
    r11 = t298;

    // 0x142284c68: xor rax, r11
    rax = t299;

    // 0x142284c6b: mov r8, r15
    r8 = v7663;

    // 0x142284c74: mov r15, r13
    r15 = v7674;

    // 0x142284c81: sub r9, r14
    r9 = t300;

    // 0x142284c8b: imul r9, rdi
    r9 = v8637;

    // 0x142284c8f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6488;

    // 0x142284c9a: mov r11, r8
    r11 = v8622;

    // 0x142284c9d: mov rbx, r10
    rbx = v8390;

    // 0x142284ca0: sub rbx, r14
    rbx = t301;

    // 0x142284ca3: sub rbx, r9
    rbx = t302;

    // 0x142284cb0: add rbx, r8
    rbx = t303;

    // 0x142284cb3: imul rbx, rdi
    rbx = v8704;

    // 0x142284cb7: or rax, rcx
    rax = t304;

    // 0x142284cbf: sete al
    rax = t305;

    // 0x142284cc2: and eax, r11d
    rax = t306;

    // 0x142284cc5: mov r8, rax
    r8 = v8728;

    // 0x142284cd6: mov rdi, rsi
    rdi = v8418;

    // 0x142284cd9: xor rdi, rax
    rdi = t307;

    // 0x142284cdc: imul rdi, rax
    rdi = t308;

    // 0x142284ce0: mov rcx, rdi
    rcx = v8759;

    // 0x142284ce3: shr rcx, 0x3c
    rcx = t309;

    // 0x142284ce7: mov r11, rdi
    r11 = v8759;

    // 0x142284cea: shr r11, 0x20
    r11 = t310;

    // 0x142284cee: shr r11, cl
    r11 = t311;

    // 0x142284cf1: xor r11, rdi
    r11 = t312;

    // 0x142284cf4: imul r11, rax
    r11 = t313;

    // 0x142284cf8: xor r11, rdx
    r11 = t314;

    // 0x142284cfb: sub r11, r14
    r11 = t315;

    // 0x142284cfe: mov rax, r9
    rax = v8658;

    // 0x142284d08: sub r11, r9
    r11 = t316;

    // 0x142284d0b: sub r11, rbx
    r11 = t317;

    // 0x142284d18: add r9, r11
    r9 = t318;

    // 0x142284d1b: imul r9, r8
    r9 = t319;

    // 0x142284d1f: lea rcx, [rax + rbx]
    rcx = t320;

    // 0x142284d2a: lea rdi, [rcx + r14]
    rdi = t321;

    // 0x142284d2e: add rdi, r9
    rdi = t322;

    // 0x142284d3b: mov r13, qword ptr [rbp - 0x50]
    r13 = v7291;

    // 0x142284d3f: mov r12, r13
    r12 = v8882;

    // 0x142284d49: mov rcx, r12
    rcx = v8893;

    // 0x142284d50: mov rax, r12
    rax = v8893;

    // 0x142284d64: sub r8, rdi
    r8 = t323;

    // 0x142284d78: mov r12, r13
    r12 = v8882;

    // 0x142284d82: mov rcx, r12
    rcx = v8954;

    // 0x142284d89: mov rdi, r12
    rdi = v8954;

    // 0x142284da7: mov r10, r13
    r10 = v8882;

    // 0x142284db1: mov rcx, r10
    rcx = v9012;

    // 0x142284db8: mov r12, r10
    r12 = v9012;

    // 0x142284df3: mov r11, r13
    r11 = v8882;

    // 0x142284dfd: mov rcx, r11
    rcx = v9095;

    // 0x142284e04: mov r12, r11
    r12 = v9095;

    // 0x142284e25: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7170;

    // 0x142284e3a: imul r8, rdx
    r8 = v8924;

    // 0x142284e4b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7140;

    // 0x142284e53: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7155;

    // 0x142284e77: mov rcx, r13
    rcx = v9225;

    // 0x142284e7a: mov rdx, r13
    rdx = v9225;

    // 0x142284e81: mov r11, r13
    r11 = v9225;

    // 0x142284e8b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7584;

    // 0x142284e8f: mov r13, qword ptr [rbp - 0x58]
    r13 = v7743;

    // 0x142284e93: mov r15, qword ptr [rbp - 0xe8]
    r15 = v8011;

    // 0x142284eab: sub r11, r14
    r11 = t324;

    // 0x142284eae: sub r11, qword ptr [rbp - 0xd0]
    r11 = t325;

    // 0x142284eb5: sub r11, rbx
    r11 = t326;

    // 0x142284eb8: sub r11, r9
    r11 = t327;

    // 0x142284ebb: sub r11, r8
    r11 = t328;

    // 0x142284ec8: add rax, r11
    rax = t329;

    // 0x142284ecb: add r14, qword ptr [rbp - 0xc0]
    r14 = t330;

    // 0x142284ed2: add r14, qword ptr [rbp - 0xd8]
    r14 = t331;

    // 0x142284ed9: add r14, r9
    r14 = t332;

    // 0x142284edc: add r14, r8
    r14 = t333;

    // 0x142284ee9: add rcx, r14
    rcx = t334;

    // 0x142284ef0: add rcx, rax
    rcx = v9382;

    // 0x142284f01: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7265;

    // 0x142284f05: imul r9, rcx
    r9 = t335;

    // 0x142284f13: mov rsi, rcx
    rsi = v9415;

    // 0x142284f16: imul rsi, rax
    rsi = t336;

    // 0x142284f1d: imul rax, rcx
    rax = t337;

    // 0x142284f2b: mov r15, qword ptr [rbp - 0x80]
    r15 = v6103;

    // 0x142284f47: mov r8, qword ptr [rbp - 0x88]
    r8 = v7448;

    // 0x142284f4e: or r8, qword ptr [rbp - 0x28]
    r8 = t338;

    // 0x142284f52: lea rdx, [rcx + rsi]
    rdx = t339;

    // 0x142284f56: imul rdx, r8
    rdx = t340;

    // 0x142284f5a: mov r14, r8
    r14 = v9485;

    // 0x142284f61: mov r10, rsi
    r10 = v9425;

    // 0x142284f64: sub r10, rdx
    r10 = t341;

    // 0x142284f67: add r10, qword ptr [rbp - 0x40]
    r10 = v9513;

    // 0x142284f6b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8645;

    // 0x142284f6f: imul r10, rbx
    r10 = v9521;

    // 0x142284f7c: mov r11, rdi
    r11 = v9197;

    // 0x142284f82: lea rcx, [rdx + r10]
    rcx = t342;

    // 0x142284f86: sub rsi, rcx
    rsi = t343;

    // 0x142284f89: add rsi, r11
    rsi = v9563;

    // 0x142284f8c: add rdx, r9
    rdx = t344;

    // 0x142284f8f: add rdx, r10
    rdx = t345;

    // 0x142284f92: sub rax, rcx
    rax = t346;

    // 0x142284f95: neg rcx
    rcx = t347;

    // 0x142284f98: mov r10, qword ptr [rbp - 0x10]
    r10 = v8664;

    // 0x142284f9c: imul rcx, r10
    rcx = v9603;

    // 0x142284fa0: sub rax, rcx
    rax = t348;

    // 0x142284fa3: sub rsi, rcx
    rsi = t349;

    // 0x142284fa6: add rdx, rcx
    rdx = t350;

    // 0x142284fa9: mov rcx, rax
    rcx = v9617;

    // 0x142284fac: mov r11, qword ptr [rbp - 8]
    r11 = v8728;

    // 0x142284fb0: imul rcx, r11
    rcx = t351;

    // 0x142284fb4: sub rsi, rcx
    rsi = t352;

    // 0x142284fb7: sub rax, rcx
    rax = t353;

    // 0x142284fba: add rdx, rcx
    rdx = t354;

    // 0x142284fbd: mov r8, qword ptr [rbp - 0x20]
    r8 = v9162;

    // 0x142284fc1: imul rsi, r8
    rsi = v9649;

    // 0x142284fc5: sub rax, rsi
    rax = t355;

    // 0x142284fc8: add rdx, rsi
    rdx = t356;

    // 0x142284fcf: add rdx, rax
    rdx = v9687;

    // 0x142284fdf: mov r9, qword ptr [rbp - 0x68]
    r9 = v7278;

    // 0x142284fe3: sub rax, r9
    rax = t357;

    // 0x142284ff0: add rcx, rax
    rcx = t358;

    // 0x142284ff3: imul rcx, r14
    rcx = t359;

    // 0x142285004: mov r13, r15
    r13 = v9442;

    // 0x142285007: mov rax, r9
    rax = v9716;

    // 0x14228500a: add rax, rcx
    rax = t360;

    // 0x14228500d: sub rsi, rax
    rsi = t361;

    // 0x142285010: mov r9, rax
    r9 = v9753;

    // 0x14228501d: add rax, rsi
    rax = t362;

    // 0x142285020: imul rax, rbx
    rax = v9773;

    // 0x142285024: add rcx, rax
    rcx = t363;

    // 0x142285027: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7356;

    // 0x14228502e: sub rsi, r9
    rsi = t364;

    // 0x142285031: sub rsi, rax
    rsi = t365;

    // 0x142285034: add rax, r9
    rax = t366;

    // 0x142285037: mov rbx, r10
    rbx = v9611;

    // 0x14228503a: or rbx, r11
    rbx = t367;

    // 0x142285041: neg rcx
    rcx = t368;

    // 0x142285044: mov r9, rcx
    r9 = v9839;

    // 0x142285047: imul r9, rbx
    r9 = t369;

    // 0x14228504b: sub rsi, r9
    rsi = t370;

    // 0x14228504e: sub rcx, r9
    rcx = t371;

    // 0x142285051: add rax, r9
    rax = t372;

    // 0x142285054: imul rsi, r8
    rsi = v9853;

    // 0x142285058: sub rcx, rsi
    rcx = t373;

    // 0x14228505b: add rax, rsi
    rax = t374;

    // 0x14228505e: mov r15, r12
    r15 = v9273;

    // 0x142285065: add rax, rcx
    rax = v9889;

    // 0x142285068: mov r10, r12
    r10 = v9273;

    // 0x14228506b: or r10, r8
    r10 = v9673;

    // 0x14228507c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7304;

    // 0x142285088: add rcx, rsi
    rcx = v9933;

    // 0x14228508b: mov rsi, rdi
    rsi = v9197;

    // 0x14228508e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7317;

    // 0x142285095: or rsi, r8
    rsi = v9953;

    // 0x142285098: lea r9, [rdi + r8]
    r9 = v9953;

    // 0x14228509c: mov r10, r9
    r10 = v9962;

    // 0x1422850ac: mov r11, r8
    r11 = v9953;

    // 0x1422850af: and r11, rsi
    r11 = t375;

    // 0x1422850b2: and r10, rsi
    r10 = t376;

    // 0x1422850b5: mov rbx, r8
    rbx = v9953;

    // 0x1422850b8: mov r14, r8
    r14 = v9953;

    // 0x1422850bb: shr rbx, 0x2a
    rbx = t377;

    // 0x1422850c6: or r12d, ebx
    r12 = t378;

    // 0x1422850cc: adc edi, ebx
    rdi = t379;

    // 0x1422850d4: sbb edi, r12d
    rdi = t380;

    // 0x1422850d7: shl rdi, 0x2a
    rdi = t381;

    // 0x1422850db: or rdi, r9
    rdi = v10061;

    // 0x1422850de: sub r14, rdi
    r14 = t382;

    // 0x1422850ee: mov r8, qword ptr [rbp - 0x128]
    r8 = v6542;

    // 0x1422850f5: or r8, r13
    r8 = v10089;

    // 0x1422850f8: or r8, r15
    r8 = v9897;

    // 0x142285103: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6466;

    // 0x14228510a: or rsi, qword ptr [rbp - 0x140]
    rsi = v6372;

    // 0x142285111: add r8, rdi
    r8 = v10068;

    // 0x142285122: mov r12, qword ptr [rbp - 0x108]
    r12 = v7330;

    // 0x142285129: imul r11, r12
    r11 = t383;

    // 0x14228512d: or rsi, qword ptr [rbp - 0x148]
    rsi = v6270;

    // 0x142285137: mov r14, qword ptr [rbp - 0x130]
    r14 = v6616;

    // 0x142285144: mov r9, qword ptr [rbp - 0x18]
    r9 = v8645;

    // 0x14228514b: or ebx, dword ptr [rbp - 0x30]
    rbx = t384;

    // 0x142285154: or esi, dword ptr [rbp - 8]
    rsi = t306;

    // 0x142285157: imul rsi, r12
    rsi = t385;

    // 0x142285165: mov r9, rsi
    r9 = v10202;

    // 0x142285168: imul r9, rbx
    r9 = t386;

    // 0x14228516c: add r9, r11
    r9 = t387;

    // 0x14228516f: imul rsi, r10
    rsi = t388;

    // 0x142285177: imul r10, r12
    r10 = t389;

    // 0x14228517b: add r10, rdi
    r10 = t390;

    // 0x14228517e: imul r12, rbx
    r12 = t391;

    // 0x142285182: add r10, rsi
    r10 = t392;

    // 0x142285185: add r12, rsi
    r12 = t393;

    // 0x142285188: mov rsi, r12
    rsi = v10252;

    // 0x14228518b: imul r10, qword ptr [rbp - 0x20]
    r10 = v10244;

    // 0x142285190: add r9, r10
    r9 = t394;

    // 0x142285193: sub rsi, r10
    rsi = t395;

    // 0x14228519a: add rsi, r9
    rsi = v10266;

    // 0x14228519d: mov r9, rsi
    r9 = v10286;

    // 0x1422851a0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6101;

    // 0x1422851a7: sub rsi, qword ptr [rbp - 0xb8]
    rsi = t396;

    // 0x1422851b4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8161;

    // 0x1422851bb: or rdi, qword ptr [rbp - 0x100]
    rdi = t397;

    // 0x1422851c2: setne sil
    rsi = t398;

    // 0x1422851c9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v7425;

    // 0x1422851d0: or rdi, qword ptr [rbp - 0x118]
    rdi = t399;

    // 0x1422851d7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6097;

    // 0x1422851de: mov r10, qword ptr [rbp - 0x48]
    r10 = v9394;

    // 0x1422851ff: setne r12b
    r12 = t400;

    // 0x142285203: and r12d, esi
    r12 = t401;

    // 0x142285206: or r13, r14
    r13 = v10163;

    // 0x142285209: mov rax, qword ptr [rbp - 0x150]
    rax = v6227;

    // 0x14228522b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6103;

    // 0x14228523f: xor r10, qword ptr [rbp - 0xb0]
    r10 = t402;

    // 0x142285246: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7371;

    // 0x14228524d: sub r10, rcx
    r10 = t403;

    // 0x142285250: imul r10, qword ptr [rbp - 0x30]
    r10 = t404;

    // 0x14228526f: add rcx, r10
    rcx = t405;

    // 0x142285272: mov rdx, rcx
    rdx = v10519;

    // 0x142285286: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8220;

    // 0x14228528a: imul rdi, rcx
    rdi = t406;

    // 0x14228528e: mov rax, qword ptr [rbp - 0xc8]
    rax = v6766;

    // 0x142285295: add rdi, rax
    rdi = t407;

    // 0x142285298: sub rax, rdx
    rax = t408;

    // 0x14228529b: add rsi, rax
    rsi = t409;

    // 0x1422852a8: imul r9, rcx
    r9 = t410;

    // 0x1422852b6: add rbx, r9
    rbx = t411;

    // 0x1422852b9: imul rbx, qword ptr [rbp - 0x88]
    rbx = t412;

    // 0x1422852c1: mov rax, qword ptr [rbp - 8]
    rax = v8728;

    // 0x1422852c5: or r13, rax
    r13 = v10594;

    // 0x1422852c8: mov r8, qword ptr [rbp - 0x58]
    r8 = v9913;

    // 0x1422852cc: or r13, r8
    r13 = t413;

    // 0x1422852cf: or r8, rax
    r8 = t414;

    // 0x1422852d2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8645;

    // 0x1422852d6: imul r14, rcx
    r14 = v10450;

    // 0x1422852da: imul rsi, rcx
    rsi = v10566;

    // 0x1422852de: sub r9, rbx
    r9 = t415;

    // 0x1422852eb: add r11, r9
    r11 = t416;

    // 0x1422852ee: imul r11, rcx
    r11 = v10639;

    // 0x1422852f2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8664;

    // 0x1422852f6: or rcx, rdx
    rcx = v10619;

    // 0x1422852f9: or rcx, r8
    rcx = t417;

    // 0x1422852fc: or rcx, r12
    rcx = t418;

    // 0x1422852ff: imul rcx, qword ptr [rbp - 0x40]
    rcx = t419;

    // 0x142285304: add rcx, qword ptr [rbp - 0xb8]
    rcx = t420;

    // 0x142285312: mov rax, qword ptr [rbp - 0x90]
    rax = v6101;

    // 0x142285319: mov rcx, qword ptr [rbp - 0x158]
    rcx = v7343;

    // 0x142285320: sub rcx, rax
    rcx = v10699;

    // 0x142285323: or r13, rdx
    r13 = t421;

    // 0x142285326: imul r13, rcx
    r13 = t422;

    // 0x14228532a: add r13, rax
    r13 = v10716;

    // 0x14228533e: mov r12, rax
    r12 = v10697;

    // 0x142285341: xor r12, r15
    r12 = v10739;

    // 0x142285348: mov rcx, r12
    rcx = v10750;

    // 0x14228534f: mov r13, r12
    r13 = v10750;

    // 0x142285366: xor rax, r12
    rax = v10786;

    // 0x14228536d: mov rcx, rax
    rcx = v10795;

    // 0x142285370: mov rdx, rax
    rdx = v10795;

    // 0x14228537b: shr rax, cl
    rax = v10810;

    // 0x1422853a7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9444;

    // 0x1422853b1: mov rdx, rcx
    rdx = v10863;

    // 0x1422853c1: mov rax, qword ptr [rbp - 0x120]
    rax = v7369;

    // 0x1422853c8: sub rax, rdx
    rax = t423;

    // 0x1422853cb: mov r15, qword ptr [rbp - 0x10]
    r15 = v8664;

    // 0x1422853cf: imul rcx, r15
    rcx = v10883;

    // 0x1422853d3: sub rax, rcx
    rax = t424;

    // 0x1422853d6: mov rdx, rax
    rdx = v10907;

    // 0x1422853e3: add rax, rdx
    rax = t425;

    // 0x1422853e6: imul rax, r8
    rax = t426;

    // 0x1422853f1: add r14, rax
    r14 = v10927;

    // 0x1422853f4: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6097;

    // 0x142285403: add r10, rsi
    r10 = t427;

    // 0x142285406: mov rax, qword ptr [rbp - 0x98]
    rax = v10519;

    // 0x14228540d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9201;

    // 0x142285414: sub rcx, rax
    rcx = t428;

    // 0x142285417: sub rcx, rsi
    rcx = t429;

    // 0x14228541a: add rsi, rax
    rsi = t430;

    // 0x14228541d: neg r10
    r10 = t431;

    // 0x142285420: mov rax, qword ptr [rbp - 0x68]
    rax = v9821;

    // 0x142285424: imul rax, r10
    rax = t432;

    // 0x142285428: sub rcx, rax
    rcx = t433;

    // 0x14228542b: sub r10, rax
    r10 = t434;

    // 0x14228542e: add rsi, rax
    rsi = t435;

    // 0x142285431: mov r14, qword ptr [rbp - 0x20]
    r14 = v9162;

    // 0x142285435: imul rcx, r14
    rcx = v11018;

    // 0x142285439: sub r10, rcx
    r10 = t436;

    // 0x14228543c: add rsi, rcx
    rsi = t437;

    // 0x14228543f: mov r8, qword ptr [rbp - 0x50]
    r8 = v9897;

    // 0x142285447: add rsi, r10
    rsi = v11056;

    // 0x14228545c: add rax, qword ptr [rbp - 0x78]
    rax = t438;

    // 0x142285460: imul rax, qword ptr [rbp - 0x28]
    rax = t439;

    // 0x142285465: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8383;

    // 0x142285469: sub rdx, rax
    rdx = t440;

    // 0x142285476: add rdx, rcx
    rdx = t441;

    // 0x142285479: add rax, qword ptr [rbp - 0xc0]
    rax = t442;

    // 0x14228548a: add rcx, rax
    rcx = t443;

    // 0x14228548d: mov rax, r15
    rax = v10901;

    // 0x142285490: imul rdx, r15
    rdx = v11115;

    // 0x142285494: add rcx, rdx
    rcx = t444;

    // 0x14228549f: sub r9, r11
    r9 = t445;

    // 0x1422854a2: imul rax, r9
    rax = v11166;

    // 0x1422854a6: sub r9, rax
    r9 = t446;

    // 0x1422854a9: mov rsi, rax
    rsi = v11174;

    // 0x1422854b6: add rax, r9
    rax = t447;

    // 0x1422854b9: imul rax, qword ptr [rbp - 8]
    rax = t448;

    // 0x1422854be: sub r9, rax
    r9 = t449;

    // 0x1422854cb: add rcx, r9
    rcx = t450;

    // 0x1422854ce: imul rcx, r14
    rcx = v11212;

    // 0x1422854d2: sub r9, rcx
    r9 = t451;

    // 0x1422854df: add rdx, r9
    rdx = t452;

    // 0x1422854e6: add rdi, rbx
    rdi = t453;

    // 0x1422854e9: add rdi, r11
    rdi = t454;

    // 0x1422854ec: add rdi, rsi
    rdi = t455;

    // 0x1422854ef: add rdi, rax
    rdi = t456;

    // 0x1422854f2: add rdi, rcx
    rdi = t457;

    // 0x1422854f5: add rdi, rdx
    rdi = v11278;

    // 0x142285502: add rax, rdi
    rax = t458;

    // 0x142285505: add rax, qword ptr [rbp - 0x48]
    rax = t459;

    // 0x142285510: pop rbp
    rbp = v6070;

    // 0x1403a4208: mov rsp, r12
    rsp = v10955;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9699;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9903;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9943;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10136;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10294;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10678;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10720;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5818;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10947;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11070;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11344;

    // 0x14014ff7b: mov rax, rcx
    rax = v11338;

    // 0x14014ff88: mov r10, rsi
    r10 = v11472;

    // 0x14014ff8b: imul r10, r8
    r10 = t460;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11480;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t461;

    // 0x14014ff96: mov rcx, r10
    rcx = v11480;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t462;

    // 0x14014ff9d: shr rbx, cl
    rbx = t463;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11394;

    // 0x14014ffa3: xor rbx, r10
    rbx = t464;

    // 0x14014ffa6: imul rbx, r8
    rbx = t465;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t466;

    // 0x14014ffad: shl rax, 0x30
    rax = t467;

    // 0x14014ffb1: or rax, r9
    rax = t468;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t469;

    // 0x14014ffc9: neg rcx
    rcx = t470;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t471;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t472;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t473;

    // 0x14014fff8: imul rdx, rbx
    rdx = t474;

    // 0x140150003: sub r9, rdx
    r9 = t475;

    // 0x140150006: mov rdx, rax
    rdx = v11536;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t476;
    *(uint8_t*)0x7fff001fee4e = t477;
    *(uint8_t*)0x7fff001fee4d = t478;
    *(uint8_t*)0x7fff001fee4c = t479;
    *(uint8_t*)0x7fff001fee4b = t480;
    *(uint8_t*)0x7fff001fee4a = t481;
    *(uint8_t*)0x7fff001fee49 = t482;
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
    *(uint8_t*)0x7fff001fee77 = t483;
    *(uint8_t*)0x7fff001fee76 = t484;
    *(uint8_t*)0x7fff001fee75 = t485;
    *(uint8_t*)0x7fff001fee74 = t486;
    *(uint8_t*)0x7fff001fee73 = t487;
    *(uint8_t*)0x7fff001fee72 = t488;
    *(uint8_t*)0x7fff001fee71 = t489;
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
    *(uint8_t*)0x7fff001fee97 = t490;
    *(uint8_t*)0x7fff001fee96 = t491;
    *(uint8_t*)0x7fff001fee95 = t492;
    *(uint8_t*)0x7fff001fee94 = t493;
    *(uint8_t*)0x7fff001fee93 = t494;
    *(uint8_t*)0x7fff001fee92 = t495;
    *(uint8_t*)0x7fff001fee91 = t496;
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
    *(uint8_t*)0x7fff001feecf = t497;
    *(uint8_t*)0x7fff001feece = t498;
    *(uint8_t*)0x7fff001feecd = t499;
    *(uint8_t*)0x7fff001feecc = t500;
    *(uint8_t*)0x7fff001feecb = t501;
    *(uint8_t*)0x7fff001feeca = t502;
    *(uint8_t*)0x7fff001feec9 = t503;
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
    *(uint8_t*)0x7fff001fee27 = t504;
    *(uint8_t*)0x7fff001fee26 = t505;
    *(uint8_t*)0x7fff001fee25 = t506;
    *(uint8_t*)0x7fff001fee24 = t507;
    *(uint8_t*)0x7fff001fee23 = t508;
    *(uint8_t*)0x7fff001fee22 = t509;
    *(uint8_t*)0x7fff001fee21 = t510;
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
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t518;
    *(uint8_t*)0x7fff001fef3e = t519;
    *(uint8_t*)0x7fff001fef3d = t520;
    *(uint8_t*)0x7fff001fef3c = t521;
    *(uint8_t*)0x7fff001fef3b = t522;
    *(uint8_t*)0x7fff001fef3a = t523;
    *(uint8_t*)0x7fff001fef39 = t524;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t525;
    *(uint8_t*)0x7fff001fef46 = t526;
    *(uint8_t*)0x7fff001fef45 = t527;
    *(uint8_t*)0x7fff001fef44 = t528;
    *(uint8_t*)0x7fff001fef43 = t529;
    *(uint8_t*)0x7fff001fef42 = t530;
    *(uint8_t*)0x7fff001fef41 = t531;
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
    *(uint8_t*)0x7fff001fef67 = t532;
    *(uint8_t*)0x7fff001fef66 = t533;
    *(uint8_t*)0x7fff001fef65 = t534;
    *(uint8_t*)0x7fff001fef64 = t535;
    *(uint8_t*)0x7fff001fef63 = t536;
    *(uint8_t*)0x7fff001fef62 = t537;
    *(uint8_t*)0x7fff001fef61 = t538;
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
    *(uint8_t*)0x7fff001fef97 = t539;
    *(uint8_t*)0x7fff001fef96 = t540;
    *(uint8_t*)0x7fff001fef95 = t541;
    *(uint8_t*)0x7fff001fef94 = t542;
    *(uint8_t*)0x7fff001fef93 = t543;
    *(uint8_t*)0x7fff001fef92 = t544;
    *(uint8_t*)0x7fff001fef91 = t545;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t546;
    *(uint8_t*)0x7fff001fef9e = t547;
    *(uint8_t*)0x7fff001fef9d = t548;
    *(uint8_t*)0x7fff001fef9c = t549;
    *(uint8_t*)0x7fff001fef9b = t550;
    *(uint8_t*)0x7fff001fef9a = t551;
    *(uint8_t*)0x7fff001fef99 = t552;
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
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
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

    // 0x14038e16a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016cf62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016cf70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14016cf85: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1413be726: push rbp
    *(uint8_t*)0x7fff001fee37 = t532;
    *(uint8_t*)0x7fff001fee36 = t533;
    *(uint8_t*)0x7fff001fee35 = t534;
    *(uint8_t*)0x7fff001fee34 = t535;
    *(uint8_t*)0x7fff001fee33 = t536;
    *(uint8_t*)0x7fff001fee32 = t537;
    *(uint8_t*)0x7fff001fee31 = t538;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413be74d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1806b93e87ccf0ad;

    // 0x1413be754: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2826;

    // 0x1413be767: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1806b93e87ccf0ae;

    // 0x1413be788: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2869;

    // 0x1413be79d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2906;

    // 0x1413be7ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfe5dea8581d6b93e;

    // 0x1413be7b3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2938;

    // 0x1413be7e3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2988;

    // 0x1413be7f1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x58d5c3f1213c5e4d;

    // 0x1413be804: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x58d5c3f1213c5e4e;

    // 0x1413be80a: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1413be86c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3149;

    // 0x1413be882: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t560;
    *(uint8_t*)0x7fff001fed8e = t561;
    *(uint8_t*)0x7fff001fed8d = t562;
    *(uint8_t*)0x7fff001fed8c = t563;
    *(uint8_t*)0x7fff001fed8b = t564;
    *(uint8_t*)0x7fff001fed8a = t565;
    *(uint8_t*)0x7fff001fed89 = t566;
    *(uint64_t*)0x7fff001fed88 = v3183;

    // 0x1413be88f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3201;

    // 0x1413be8a0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t567;
    *(uint8_t*)0x7fff001fedf6 = t568;
    *(uint8_t*)0x7fff001fedf5 = t569;
    *(uint8_t*)0x7fff001fedf4 = t570;
    *(uint8_t*)0x7fff001fedf3 = t571;
    *(uint8_t*)0x7fff001fedf2 = t572;
    *(uint8_t*)0x7fff001fedf1 = t573;
    *(uint64_t*)0x7fff001fedf0 = v3098;

    // 0x1413be8cc: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t574;
    *(uint8_t*)0x7fff001fed56 = t575;
    *(uint8_t*)0x7fff001fed55 = t576;
    *(uint8_t*)0x7fff001fed54 = t577;
    *(uint8_t*)0x7fff001fed53 = t578;
    *(uint8_t*)0x7fff001fed52 = t579;
    *(uint8_t*)0x7fff001fed51 = t580;
    *(uint64_t*)0x7fff001fed50 = v3143;

    // 0x1413be8e2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t581;
    *(uint8_t*)0x7fff001fed9e = t582;
    *(uint8_t*)0x7fff001fed9d = t583;
    *(uint8_t*)0x7fff001fed9c = t584;
    *(uint8_t*)0x7fff001fed9b = t585;
    *(uint8_t*)0x7fff001fed9a = t586;
    *(uint8_t*)0x7fff001fed99 = t587;
    *(uint64_t*)0x7fff001fed98 = v3307;

    // 0x1413be92b: cmp r10, rcx
    *(bytes<0>*)<sym> = t588;

    // 0x1413be931: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3409;

    // 0x1413be939: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3422;

    // 0x1413be9dc: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3535;

    // 0x1413bea3b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xea803beea2728c48;

    // 0x1413bea50: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3736;

    // 0x1413beaca: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3811;

    // 0x1413beafd: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3849;

    // 0x1413beb5d: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x1413beb7a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t589;
    *(uint8_t*)0x7fff001fed76 = t590;
    *(uint8_t*)0x7fff001fed75 = t591;
    *(uint8_t*)0x7fff001fed74 = t592;
    *(uint8_t*)0x7fff001fed73 = t593;
    *(uint8_t*)0x7fff001fed72 = t594;
    *(uint8_t*)0x7fff001fed71 = t595;
    *(uint64_t*)0x7fff001fed70 = v4094;

    // 0x1413beb87: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4112;

    // 0x1413beb8f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4132;

    // 0x1413beb96: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4145;

    // 0x1413bebea: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3435;

    // 0x1413bec19: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t596;
    *(uint8_t*)0x7fff001fee1e = t597;
    *(uint8_t*)0x7fff001fee1d = t598;
    *(uint8_t*)0x7fff001fee1c = t599;
    *(uint8_t*)0x7fff001fee1b = t600;
    *(uint8_t*)0x7fff001fee1a = t601;
    *(uint8_t*)0x7fff001fee19 = t602;
    *(uint64_t*)0x7fff001fee18 = v4285;

    // 0x1413bec34: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4306;

    // 0x1413bec9d: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413beca5: cmp rdi, r10
    *(bytes<0>*)<sym> = v4422;

    // 0x1413bedbd: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4510;

    // 0x1413bedc8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t603;
    *(uint8_t*)0x7fff001fedc6 = t604;
    *(uint8_t*)0x7fff001fedc5 = t605;
    *(uint8_t*)0x7fff001fedc4 = t606;
    *(uint8_t*)0x7fff001fedc3 = t607;
    *(uint8_t*)0x7fff001fedc2 = t608;
    *(uint8_t*)0x7fff001fedc1 = t609;
    *(uint64_t*)0x7fff001fedc0 = v4810;

    // 0x1413bedd0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t610;
    *(uint8_t*)0x7fff001fedb6 = t611;
    *(uint8_t*)0x7fff001fedb5 = t612;
    *(uint8_t*)0x7fff001fedb4 = t613;
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint64_t*)0x7fff001fedb0 = v4823;

    // 0x1413beddb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t617;
    *(uint8_t*)0x7fff001fee0e = t618;
    *(uint8_t*)0x7fff001fee0d = t619;
    *(uint8_t*)0x7fff001fee0c = t620;
    *(uint8_t*)0x7fff001fee0b = t621;
    *(uint8_t*)0x7fff001fee0a = t622;
    *(uint8_t*)0x7fff001fee09 = t623;
    *(uint64_t*)0x7fff001fee08 = v4836;

    // 0x1413bede6: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4849;

    // 0x1413bedf5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4864;

    // 0x1413bee1f: mov qword ptr [r8 + r9], r11
    *(uint64_t*)0x7fff001fed40 = v4557;

    // 0x1413bee3a: cmp r13, rax
    *(bytes<0>*)<sym> = t624;

    // 0x1413bee41: and r8d, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x1413bee73: movzx ecx, al
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x1413bee7a: and eax, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x1413bee7c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t629;
    *(uint8_t*)0x7fff001fede6 = t630;
    *(uint8_t*)0x7fff001fede5 = t631;
    *(uint8_t*)0x7fff001fede4 = t632;
    *(uint8_t*)0x7fff001fede3 = t633;
    *(uint8_t*)0x7fff001fede2 = t634;
    *(uint8_t*)0x7fff001fede1 = t635;
    *(uint64_t*)0x7fff001fede0 = v5020;

    // 0x1413beea3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t636;
    *(uint8_t*)0x7fff001fee16 = t637;
    *(uint8_t*)0x7fff001fee15 = t638;
    *(uint8_t*)0x7fff001fee14 = t639;
    *(uint8_t*)0x7fff001fee13 = t640;
    *(uint8_t*)0x7fff001fee12 = t641;
    *(uint8_t*)0x7fff001fee11 = t642;
    *(uint64_t*)0x7fff001fee10 = v5056;

    // 0x1413beee7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t643;
    *(uint8_t*)0x7fff001fedf6 = t644;
    *(uint8_t*)0x7fff001fedf5 = t645;
    *(uint8_t*)0x7fff001fedf4 = t646;
    *(uint8_t*)0x7fff001fedf3 = t647;
    *(uint8_t*)0x7fff001fedf2 = t648;
    *(uint8_t*)0x7fff001fedf1 = t649;
    *(uint64_t*)0x7fff001fedf0 = v5137;

    // 0x1413bf065: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t650;
    *(uint8_t*)0x7fff001fee46 = t651;
    *(uint8_t*)0x7fff001fee45 = t652;
    *(uint8_t*)0x7fff001fee44 = t653;
    *(uint8_t*)0x7fff001fee43 = t654;
    *(uint8_t*)0x7fff001fee42 = t655;
    *(uint8_t*)0x7fff001fee41 = t656;
    *(uint64_t*)0x7fff001fee40 = v5470;

    // 0x1413bf069: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t657;
    *(uint8_t*)0x7fff001fee4e = t658;
    *(uint8_t*)0x7fff001fee4d = t659;
    *(uint8_t*)0x7fff001fee4c = t660;
    *(uint8_t*)0x7fff001fee4b = t661;
    *(uint8_t*)0x7fff001fee4a = t662;
    *(uint8_t*)0x7fff001fee49 = t663;
    *(uint64_t*)0x7fff001fee48 = v5563;

    // 0x1413bf0b3: mov qword ptr [r12 + 0x50], rdi
    *(uint64_t*)0x7fff001fee90 = v5653;

    // 0x1413bf0bc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t664;
    *(uint8_t*)0x7fff001fef2e = t665;
    *(uint8_t*)0x7fff001fef2d = t666;
    *(uint8_t*)0x7fff001fef2c = t667;
    *(uint8_t*)0x7fff001fef2b = t668;
    *(uint8_t*)0x7fff001fef2a = t669;
    *(uint8_t*)0x7fff001fef29 = t670;
    *(uint64_t*)0x7fff001fef28 = v5672;

    // 0x1413bf0c4: mov qword ptr [r12 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v5202;

    // 0x1413bf149: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t671;
    *(uint8_t*)0x7fff001fef46 = t672;
    *(uint8_t*)0x7fff001fef45 = t673;
    *(uint8_t*)0x7fff001fef44 = t674;
    *(uint8_t*)0x7fff001fef43 = t675;
    *(uint8_t*)0x7fff001fef42 = t676;
    *(uint8_t*)0x7fff001fef41 = t677;
    *(uint64_t*)0x7fff001fef40 = v5818;

    // 0x1413bf155: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t678;
    *(uint8_t*)0x7fff001fef9e = t679;
    *(uint8_t*)0x7fff001fef9d = t680;
    *(uint8_t*)0x7fff001fef9c = t681;
    *(uint8_t*)0x7fff001fef9b = t682;
    *(uint8_t*)0x7fff001fef9a = t683;
    *(uint8_t*)0x7fff001fef99 = t684;
    *(uint64_t*)0x7fff001fef98 = v5837;

    // 0x1413bf187: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t685;
    *(uint8_t*)0x7fff001fefde = t686;
    *(uint8_t*)0x7fff001fefdd = t687;
    *(uint8_t*)0x7fff001fefdc = t688;
    *(uint8_t*)0x7fff001fefdb = t689;
    *(uint8_t*)0x7fff001fefda = t690;
    *(uint8_t*)0x7fff001fefd9 = t691;
    *(uint64_t*)0x7fff001fefd8 = v5898;

    // 0x1413bf19c: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5919;

    // 0x1422843ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t692;
    *(uint8_t*)0x7fff001fee36 = t693;
    *(uint8_t*)0x7fff001fee35 = t694;
    *(uint8_t*)0x7fff001fee34 = t695;
    *(uint8_t*)0x7fff001fee33 = t696;
    *(uint8_t*)0x7fff001fee32 = t697;
    *(uint8_t*)0x7fff001fee31 = t698;
    *(uint64_t*)0x7fff001fee30 = v6070;

    // 0x142284491: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x25;
    *(uint8_t*)0x7fff001fece6 = 0x81;
    *(uint8_t*)0x7fff001fece5 = 0x63;
    *(uint8_t*)0x7fff001fece4 = 0xa;
    *(uint8_t*)0x7fff001fece3 = 0x78;
    *(uint8_t*)0x7fff001fece2 = 0x1;
    *(uint8_t*)0x7fff001fece1 = 0x30;
    *(uint64_t*)0x7fff001fece0 = v6227;

    // 0x1422844b6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6270;

    // 0x1422844c7: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6101;

    // 0x1422844f3: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6246;

    // 0x142284504: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6372;

    // 0x14228454f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6466;

    // 0x142284560: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v6124;

    // 0x14228456f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6488;

    // 0x14228457f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6f737ae01af26f3;

    // 0x142284586: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6542;

    // 0x142284599: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6f737ae01af26f4;

    // 0x1422845ac: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18ae73e78ec978f4;

    // 0x1422845b3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6591;

    // 0x1422845c1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18ae73e78ec978f3;

    // 0x1422845cc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6616;

    // 0x14228462b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6747;

    // 0x142284637: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v6766;

    // 0x14228466b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xf4;
    *(uint8_t*)0x7fff001fedb6 = 0x3c;
    *(uint8_t*)0x7fff001fedb5 = 0xd1;
    *(uint8_t*)0x7fff001fedb4 = 0x5b;
    *(uint8_t*)0x7fff001fedb3 = 0xba;
    *(uint8_t*)0x7fff001fedb2 = 0x31;
    *(uint8_t*)0x7fff001fedb1 = 0x1c;
    *(uint64_t*)0x7fff001fedb0 = v6103;

    // 0x142284689: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v6854;

    // 0x1422846b1: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t699;
    *(uint8_t*)0x7fff001fed7e = t700;
    *(uint8_t*)0x7fff001fed7d = t701;
    *(uint8_t*)0x7fff001fed7c = t702;
    *(uint8_t*)0x7fff001fed7b = t703;
    *(uint8_t*)0x7fff001fed7a = t704;
    *(uint8_t*)0x7fff001fed79 = t705;
    *(uint64_t*)0x7fff001fed78 = v6900;

    // 0x1422846b8: shr r11d, 1
    *(bytes<0>*)<sym> = t706;

    // 0x1422846bb: and r11d, 0x7f
    *(bytes<0>*)<sym> = t707;

    // 0x142284775: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0xa6516f8d;

    // 0x14228477c: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v7140;

    // 0x142284784: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v7155;

    // 0x142284791: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t708;
    *(uint8_t*)0x7fff001fed1e = t709;
    *(uint8_t*)0x7fff001fed1d = t710;
    *(uint8_t*)0x7fff001fed1c = t711;
    *(uint8_t*)0x7fff001fed1b = t712;
    *(uint8_t*)0x7fff001fed1a = t713;
    *(uint8_t*)0x7fff001fed19 = t714;
    *(uint64_t*)0x7fff001fed18 = v7179;

    // 0x1422847c9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v6097;

    // 0x1422847d4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t715;
    *(uint8_t*)0x7fff001fed76 = t716;
    *(uint8_t*)0x7fff001fed75 = t717;
    *(uint8_t*)0x7fff001fed74 = t718;
    *(uint8_t*)0x7fff001fed73 = t719;
    *(uint8_t*)0x7fff001fed72 = t720;
    *(uint8_t*)0x7fff001fed71 = t721;
    *(uint64_t*)0x7fff001fed70 = v7252;

    // 0x1422847df: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t722;
    *(uint8_t*)0x7fff001fedfe = t723;
    *(uint8_t*)0x7fff001fedfd = t724;
    *(uint8_t*)0x7fff001fedfc = t725;
    *(uint8_t*)0x7fff001fedfb = t726;
    *(uint8_t*)0x7fff001fedfa = t727;
    *(uint8_t*)0x7fff001fedf9 = t728;
    *(uint64_t*)0x7fff001fedf8 = v7265;

    // 0x1422847e7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t729;
    *(uint8_t*)0x7fff001fedce = t730;
    *(uint8_t*)0x7fff001fedcd = t731;
    *(uint8_t*)0x7fff001fedcc = t732;
    *(uint8_t*)0x7fff001fedcb = t733;
    *(uint8_t*)0x7fff001fedca = t734;
    *(uint8_t*)0x7fff001fedc9 = t735;
    *(uint64_t*)0x7fff001fedc8 = v7278;

    // 0x1422847ef: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7291;

    // 0x1422847f7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7304;

    // 0x142284802: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t736;
    *(uint8_t*)0x7fff001fed96 = t737;
    *(uint8_t*)0x7fff001fed95 = t738;
    *(uint8_t*)0x7fff001fed94 = t739;
    *(uint8_t*)0x7fff001fed93 = t740;
    *(uint8_t*)0x7fff001fed92 = t741;
    *(uint8_t*)0x7fff001fed91 = t742;
    *(uint64_t*)0x7fff001fed90 = v7317;

    // 0x142284810: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t743;
    *(uint8_t*)0x7fff001fed2e = t744;
    *(uint8_t*)0x7fff001fed2d = t745;
    *(uint8_t*)0x7fff001fed2c = t746;
    *(uint8_t*)0x7fff001fed2b = t747;
    *(uint8_t*)0x7fff001fed2a = t748;
    *(uint8_t*)0x7fff001fed29 = t749;
    *(uint64_t*)0x7fff001fed28 = v7330;

    // 0x14228481e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t750;
    *(uint8_t*)0x7fff001fecde = t751;
    *(uint8_t*)0x7fff001fecdd = t752;
    *(uint8_t*)0x7fff001fecdc = t753;
    *(uint8_t*)0x7fff001fecdb = t754;
    *(uint8_t*)0x7fff001fecda = t755;
    *(uint8_t*)0x7fff001fecd9 = t756;
    *(uint64_t*)0x7fff001fecd8 = v7343;

    // 0x14228482c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t757;
    *(uint8_t*)0x7fff001fed86 = t758;
    *(uint8_t*)0x7fff001fed85 = t759;
    *(uint8_t*)0x7fff001fed84 = t760;
    *(uint8_t*)0x7fff001fed83 = t761;
    *(uint8_t*)0x7fff001fed82 = t762;
    *(uint8_t*)0x7fff001fed81 = t763;
    *(uint64_t*)0x7fff001fed80 = v7356;

    // 0x142284841: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t764;
    *(uint8_t*)0x7fff001fed9e = t765;
    *(uint8_t*)0x7fff001fed9d = t766;
    *(uint8_t*)0x7fff001fed9c = t767;
    *(uint8_t*)0x7fff001fed9b = t768;
    *(uint8_t*)0x7fff001fed9a = t769;
    *(uint8_t*)0x7fff001fed99 = t770;
    *(uint64_t*)0x7fff001fed98 = v7371;

    // 0x142284852: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14228486d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t771;
    *(uint8_t*)0x7fff001fed26 = t772;
    *(uint8_t*)0x7fff001fed25 = t773;
    *(uint8_t*)0x7fff001fed24 = t774;
    *(uint8_t*)0x7fff001fed23 = t775;
    *(uint8_t*)0x7fff001fed22 = t776;
    *(uint8_t*)0x7fff001fed21 = t777;
    *(uint64_t*)0x7fff001fed20 = v7425;

    // 0x14228487c: and eax, r8d
    *(bytes<0>*)<sym> = t778;

    // 0x142284882: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t779;
    *(uint8_t*)0x7fff001fedae = t780;
    *(uint8_t*)0x7fff001fedad = t781;
    *(uint8_t*)0x7fff001fedac = t782;
    *(uint8_t*)0x7fff001fedab = t783;
    *(uint8_t*)0x7fff001fedaa = t784;
    *(uint8_t*)0x7fff001feda9 = t785;
    *(uint64_t*)0x7fff001feda8 = v7448;

    // 0x1422848f8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t786;
    *(uint8_t*)0x7fff001fedd6 = t787;
    *(uint8_t*)0x7fff001fedd5 = t788;
    *(uint8_t*)0x7fff001fedd4 = t789;
    *(uint8_t*)0x7fff001fedd3 = t790;
    *(uint8_t*)0x7fff001fedd2 = t791;
    *(uint8_t*)0x7fff001fedd1 = t792;
    *(uint64_t*)0x7fff001fedd0 = v7584;

    // 0x14228497a: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7170;

    // 0x142284988: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7743;

    // 0x142284a30: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t793;
    *(uint8_t*)0x7fff001fed16 = t794;
    *(uint8_t*)0x7fff001fed15 = t795;
    *(uint8_t*)0x7fff001fed14 = t796;
    *(uint8_t*)0x7fff001fed13 = t797;
    *(uint8_t*)0x7fff001fed12 = t798;
    *(uint8_t*)0x7fff001fed11 = t799;
    *(uint64_t*)0x7fff001fed10 = v7369;

    // 0x142284a6a: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t800;
    *(uint8_t*)0x7fff001fed4e = t801;
    *(uint8_t*)0x7fff001fed4d = t802;
    *(uint8_t*)0x7fff001fed4c = t803;
    *(uint8_t*)0x7fff001fed4b = t804;
    *(uint8_t*)0x7fff001fed4a = t805;
    *(uint8_t*)0x7fff001fed49 = t806;
    *(uint64_t*)0x7fff001fed48 = v8011;

    // 0x142284a74: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t807;
    *(uint8_t*)0x7fff001fedbe = t808;
    *(uint8_t*)0x7fff001fedbd = t809;
    *(uint8_t*)0x7fff001fedbc = t810;
    *(uint8_t*)0x7fff001fedbb = t811;
    *(uint8_t*)0x7fff001fedba = t812;
    *(uint8_t*)0x7fff001fedb9 = t813;
    *(uint64_t*)0x7fff001fedb8 = v8026;

    // 0x142284a8b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t814;
    *(uint8_t*)0x7fff001fed36 = t815;
    *(uint8_t*)0x7fff001fed35 = t816;
    *(uint8_t*)0x7fff001fed34 = t817;
    *(uint8_t*)0x7fff001fed33 = t818;
    *(uint8_t*)0x7fff001fed32 = t819;
    *(uint8_t*)0x7fff001fed31 = t820;
    *(uint64_t*)0x7fff001fed30 = v8061;

    // 0x142284acc: mov dword ptr [rcx + r10], ebx
    *(uint8_t*)0x7fff001fecb3 = 0xa6;
    *(uint8_t*)0x7fff001fecb2 = 0x51;
    *(uint8_t*)0x7fff001fecb1 = 0x6f;
    *(uint32_t*)0x7fff001fecb0 = 0xa6516f8d;

    // 0x142284ae9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t821;
    *(uint8_t*)0x7fff001fed3e = t822;
    *(uint8_t*)0x7fff001fed3d = t823;
    *(uint8_t*)0x7fff001fed3c = t824;
    *(uint8_t*)0x7fff001fed3b = t825;
    *(uint8_t*)0x7fff001fed3a = t826;
    *(uint8_t*)0x7fff001fed39 = t827;
    *(uint64_t*)0x7fff001fed38 = v8161;

    // 0x142284b16: and esi, r8d
    *(bytes<0>*)<sym> = t828;

    // 0x142284b19: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t829;
    *(uint8_t*)0x7fff001fee0e = t830;
    *(uint8_t*)0x7fff001fee0d = t831;
    *(uint8_t*)0x7fff001fee0c = t832;
    *(uint8_t*)0x7fff001fee0b = t833;
    *(uint8_t*)0x7fff001fee0a = t834;
    *(uint8_t*)0x7fff001fee09 = t835;
    *(uint64_t*)0x7fff001fee08 = v8220;

    // 0x142284ba9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xd0;
    *(uint8_t*)0x7fff001fedc6 = 0x75;
    *(uint8_t*)0x7fff001fedc5 = 0xdd;
    *(uint8_t*)0x7fff001fedc4 = 0x10;
    *(uint8_t*)0x7fff001fedc3 = 0x3f;
    *(uint8_t*)0x7fff001fedc2 = 0xab;
    *(uint8_t*)0x7fff001fedc1 = 0x98;
    *(uint64_t*)0x7fff001fedc0 = v8383;

    // 0x142284c87: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8645;

    // 0x142284c96: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8664;

    // 0x142284cc2: and eax, r11d
    *(bytes<0>*)<sym> = t836;

    // 0x142284cc8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t837;
    *(uint8_t*)0x7fff001fee2e = t838;
    *(uint8_t*)0x7fff001fee2d = t839;
    *(uint8_t*)0x7fff001fee2c = t840;
    *(uint8_t*)0x7fff001fee2b = t841;
    *(uint8_t*)0x7fff001fee2a = t842;
    *(uint8_t*)0x7fff001fee29 = t843;
    *(uint64_t*)0x7fff001fee28 = v8728;

    // 0x142284d01: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t844;
    *(uint8_t*)0x7fff001fed66 = t845;
    *(uint8_t*)0x7fff001fed65 = t846;
    *(uint8_t*)0x7fff001fed64 = t847;
    *(uint8_t*)0x7fff001fed63 = t848;
    *(uint8_t*)0x7fff001fed62 = t849;
    *(uint8_t*)0x7fff001fed61 = t850;
    *(uint64_t*)0x7fff001fed60 = v8658;

    // 0x142284d23: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t851;
    *(uint8_t*)0x7fff001fed5e = t852;
    *(uint8_t*)0x7fff001fed5d = t853;
    *(uint8_t*)0x7fff001fed5c = t854;
    *(uint8_t*)0x7fff001fed5b = t855;
    *(uint8_t*)0x7fff001fed5a = t856;
    *(uint8_t*)0x7fff001fed59 = t857;
    *(uint64_t*)0x7fff001fed58 = v8857;

    // 0x142284e36: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9162;

    // 0x142284e5b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9201;

    // 0x142284e9a: mov qword ptr [r15 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9258;

    // 0x142284ef3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t858;
    *(uint8_t*)0x7fff001fedee = t859;
    *(uint8_t*)0x7fff001feded = t860;
    *(uint8_t*)0x7fff001fedec = t861;
    *(uint8_t*)0x7fff001fedeb = t862;
    *(uint8_t*)0x7fff001fedea = t863;
    *(uint8_t*)0x7fff001fede9 = t864;
    *(uint64_t*)0x7fff001fede8 = v9394;

    // 0x142284f32: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x93;
    *(uint8_t*)0x7fff001fedfe = 0x50;
    *(uint8_t*)0x7fff001fedfd = 0xea;
    *(uint8_t*)0x7fff001fedfc = 0x3e;
    *(uint8_t*)0x7fff001fedfb = 0xfb;
    *(uint8_t*)0x7fff001fedfa = 0xdf;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v9444;

    // 0x142284f43: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x8f;
    *(uint8_t*)0x7fff001fedd6 = 0x9f;
    *(uint8_t*)0x7fff001fedd5 = 0xd0;
    *(uint8_t*)0x7fff001fedd4 = 0xe2;
    *(uint8_t*)0x7fff001fedd3 = 0x91;
    *(uint8_t*)0x7fff001fedd2 = 0x69;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v9464;

    // 0x142284f5d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t865;
    *(uint8_t*)0x7fff001fee06 = t866;
    *(uint8_t*)0x7fff001fee05 = t867;
    *(uint8_t*)0x7fff001fee04 = t868;
    *(uint8_t*)0x7fff001fee03 = t869;
    *(uint8_t*)0x7fff001fee02 = t870;
    *(uint8_t*)0x7fff001fee01 = t871;
    *(uint64_t*)0x7fff001fee00 = v9485;

    // 0x14228503d: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t872;
    *(uint8_t*)0x7fff001fedce = t873;
    *(uint8_t*)0x7fff001fedcd = t874;
    *(uint8_t*)0x7fff001fedcc = t875;
    *(uint8_t*)0x7fff001fedcb = t876;
    *(uint8_t*)0x7fff001fedca = t877;
    *(uint8_t*)0x7fff001fedc9 = t878;
    *(uint64_t*)0x7fff001fedc8 = v9821;

    // 0x14228506e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9913;

    // 0x1422850c6: or r12d, ebx
    *(bytes<0>*)<sym> = t879;

    // 0x1422850c9: cmp r10, r11
    *(bytes<0>*)<sym> = t880;

    // 0x1422850cc: adc edi, ebx
    *(bytes<0>*)<sym> = t881;

    // 0x1422850d1: cmp r10, r9
    *(bytes<0>*)<sym> = v9985;

    // 0x1422850d4: sbb edi, r12d
    *(bytes<0>*)<sym> = t882;

    // 0x1422850fb: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9897;

    // 0x14228514b: or ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t883;

    // 0x1422851ae: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t884;
    *(uint8_t*)0x7fff001fedf6 = t885;
    *(uint8_t*)0x7fff001fedf5 = t886;
    *(uint8_t*)0x7fff001fedf4 = t887;
    *(uint8_t*)0x7fff001fedf3 = t888;
    *(uint8_t*)0x7fff001fedf2 = t889;
    *(uint8_t*)0x7fff001fedf1 = t890;
    *(uint64_t*)0x7fff001fedf0 = v10298;

    // 0x1422851e2: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t891;
    *(uint8_t*)0x7fff001fee46 = t892;
    *(uint8_t*)0x7fff001fee45 = t893;
    *(uint8_t*)0x7fff001fee44 = t894;
    *(uint8_t*)0x7fff001fee43 = t895;
    *(uint8_t*)0x7fff001fee42 = t896;
    *(uint8_t*)0x7fff001fee41 = t897;
    *(uint64_t*)0x7fff001fee40 = v10353;

    // 0x1422851e5: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t898;
    *(uint8_t*)0x7fff001fee4e = t899;
    *(uint8_t*)0x7fff001fee4d = t900;
    *(uint8_t*)0x7fff001fee4c = t901;
    *(uint8_t*)0x7fff001fee4b = t902;
    *(uint8_t*)0x7fff001fee4a = t903;
    *(uint8_t*)0x7fff001fee49 = t904;
    *(uint64_t*)0x7fff001fee48 = v9699;

    // 0x1422851e9: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t905;
    *(uint8_t*)0x7fff001fee76 = t906;
    *(uint8_t*)0x7fff001fee75 = t907;
    *(uint8_t*)0x7fff001fee74 = t908;
    *(uint8_t*)0x7fff001fee73 = t909;
    *(uint8_t*)0x7fff001fee72 = t910;
    *(uint8_t*)0x7fff001fee71 = t911;
    *(uint64_t*)0x7fff001fee70 = v9903;

    // 0x1422851ed: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9943;

    // 0x1422851f1: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t912;
    *(uint8_t*)0x7fff001feece = t913;
    *(uint8_t*)0x7fff001feecd = t914;
    *(uint8_t*)0x7fff001feecc = t915;
    *(uint8_t*)0x7fff001feecb = t916;
    *(uint8_t*)0x7fff001feeca = t917;
    *(uint8_t*)0x7fff001feec9 = t918;
    *(uint64_t*)0x7fff001feec8 = v10136;

    // 0x1422851f8: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t919;
    *(uint8_t*)0x7fff001fef2e = t920;
    *(uint8_t*)0x7fff001fef2d = t921;
    *(uint8_t*)0x7fff001fef2c = t922;
    *(uint8_t*)0x7fff001fef2b = t923;
    *(uint8_t*)0x7fff001fef2a = t924;
    *(uint8_t*)0x7fff001fef29 = t925;
    *(uint64_t*)0x7fff001fef28 = v10294;

    // 0x142285203: and r12d, esi
    *(bytes<0>*)<sym> = t926;

    // 0x142285275: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t927;
    *(uint8_t*)0x7fff001fed9e = t928;
    *(uint8_t*)0x7fff001fed9d = t929;
    *(uint8_t*)0x7fff001fed9c = t930;
    *(uint8_t*)0x7fff001fed9b = t931;
    *(uint8_t*)0x7fff001fed9a = t932;
    *(uint8_t*)0x7fff001fed99 = t933;
    *(uint64_t*)0x7fff001fed98 = v10519;

    // 0x14228530b: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t934;
    *(uint8_t*)0x7fff001fef36 = t935;
    *(uint8_t*)0x7fff001fef35 = t936;
    *(uint8_t*)0x7fff001fef34 = t937;
    *(uint8_t*)0x7fff001fef33 = t938;
    *(uint8_t*)0x7fff001fef32 = t939;
    *(uint8_t*)0x7fff001fef31 = t940;
    *(uint64_t*)0x7fff001fef30 = v10678;

    // 0x14228532d: mov qword ptr [r15 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t941;
    *(uint8_t*)0x7fff001fef3e = t942;
    *(uint8_t*)0x7fff001fef3d = t943;
    *(uint8_t*)0x7fff001fef3c = t944;
    *(uint8_t*)0x7fff001fef3b = t945;
    *(uint8_t*)0x7fff001fef3a = t946;
    *(uint8_t*)0x7fff001fef39 = t947;
    *(uint64_t*)0x7fff001fef38 = v10720;

    // 0x1422853fb: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t948;
    *(uint8_t*)0x7fff001fef9e = t949;
    *(uint8_t*)0x7fff001fef9d = t950;
    *(uint8_t*)0x7fff001fef9c = t951;
    *(uint8_t*)0x7fff001fef9b = t952;
    *(uint8_t*)0x7fff001fef9a = t953;
    *(uint8_t*)0x7fff001fef99 = t954;
    *(uint64_t*)0x7fff001fef98 = v10947;

    // 0x14228544a: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t955;
    *(uint8_t*)0x7fff001fefb6 = t956;
    *(uint8_t*)0x7fff001fefb5 = t957;
    *(uint8_t*)0x7fff001fefb4 = t958;
    *(uint8_t*)0x7fff001fefb3 = t959;
    *(uint8_t*)0x7fff001fefb2 = t960;
    *(uint8_t*)0x7fff001fefb1 = t961;
    *(uint64_t*)0x7fff001fefb0 = v11070;

    // 0x142285497: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t962;
    *(uint8_t*)0x7fff001fefde = t963;
    *(uint8_t*)0x7fff001fefdd = t964;
    *(uint8_t*)0x7fff001fefdc = t965;
    *(uint8_t*)0x7fff001fefdb = t966;
    *(uint8_t*)0x7fff001fefda = t967;
    *(uint8_t*)0x7fff001fefd9 = t968;
    *(uint64_t*)0x7fff001fefd8 = v11147;

    // 0x1403a420b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4210;

    // 0x1403a4218: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1403a421c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v11350;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t969;
    *(uint8_t*)0x7fff001fefee = t970;
    *(uint8_t*)0x7fff001fefed = t971;
    *(uint8_t*)0x7fff001fefec = t972;
    *(uint8_t*)0x7fff001fefeb = t973;
    *(uint8_t*)0x7fff001fefea = t974;
    *(uint8_t*)0x7fff001fefe9 = t975;
    *(uint64_t*)0x7fff001fefe8 = v11358;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t976;
    *(uint8_t*)0x7fff001fefe6 = t977;
    *(uint8_t*)0x7fff001fefe5 = t978;
    *(uint8_t*)0x7fff001fefe4 = t979;
    *(uint8_t*)0x7fff001fefe3 = t980;
    *(uint8_t*)0x7fff001fefe2 = t981;
    *(uint8_t*)0x7fff001fefe1 = t982;
    *(uint64_t*)0x7fff001fefe0 = v11390;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t983;
    *(uint8_t*)0x7fff001fefde = t984;
    *(uint8_t*)0x7fff001fefdd = t985;
    *(uint8_t*)0x7fff001fefdc = t986;
    *(uint8_t*)0x7fff001fefdb = t987;
    *(uint8_t*)0x7fff001fefda = t988;
    *(uint8_t*)0x7fff001fefd9 = t989;
    *(uint64_t*)0x7fff001fefd8 = v11388;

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
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;
```
