# Devirtualized pseudocode — chain bdll_1803a1484

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a1484` |
| seed | `0x22784865d108d3a5` |
| insns_emulated | `3960` |
| expected_insns | `2940` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x50ab8a1ddaf70f5a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1537 |
| raw mem_writes | 6042 |
| stmts after lifting | 3103 |
| constant-only writes before fold | 1436 |
| constant-only writes after fold  | 1436 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 793 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x2f965d4f2641098
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x50ab8a1ddaf70f5c
```

## CSE common sub-expressions

```
    t1 = (v3084 + v2055)
    t2 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t3 = (v3516 - v3510)
    t4 = (v3526 >> 0x26)
    t5 = (v3548 & v3546)
    t6 = (v3610 & v3546)
    t7 = zext<?>(v3629)
    t8 = zext<?>(v3645)
    t9 = zext<?>(v3662)
   t10 = (v3589 + 0x1c)
   t11 = (v3679 & v3619)
   t12 = zext<?>(v3704)
   t13 = zext<?>(v3713)
   t14 = zext<?>(v3721)
   t15 = -(v3729)
   t16 = (v3731 & v3619)
   t17 = -(v3587)
   t18 = (v3748 & v3619)
   t19 = zext<?>(v3782)
   t20 = zext<?>(v3799)
   t21 = zext<?>(v3808)
   t22 = zext<?>(v3830)
   t23 = zext<?>(v3838)
   t24 = concat(extract<63:8>(v3846), (extract<7:0>(v3838) & extract<7:0>(v3721)))
   t25 = concat(extract<63:8>(v3846), ((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721)))
   t26 = (v3671 << 0x26)
   t27 = (v3862 | v3612)
   t28 = (v3878 ^ v3876)
   t29 = (v3880 * v3876)
   t30 = (v3891 >> 0x3c)
   t31 = (v3900 >> 0x20)
   t32 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t33 = (v3918 ^ v3916)
   t34 = (v3920 * v3916)
   t35 = (v3931 >> 0x3c)
   t36 = (v3940 >> 0x20)
   t37 = (v3942 >> (zext<64>(extract<7:0>(v3933)) & 0x3f))
   t38 = (v3909 ^ v3887)
   t39 = (v3956 * v3876)
   t40 = (v3949 ^ v3927)
   t41 = (v3967 * v3916)
   t42 = (v3974 ^ v3963)
   t43 = (v3985 ^ v3978)
   t44 = (v3996 ^ v3994)
   t45 = (v3998 * v3994)
   t46 = (v4009 >> 0x3c)
   t47 = (v4018 >> 0x20)
   t48 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t49 = (v4027 ^ v4005)
   t50 = (v4034 * v3994)
   t51 = (v4041 ^ v3963)
   t52 = (v4052 ^ v4045)
   t53 = (v4054 | v3987)
   t54 = (v3869 ^ v4068)
   t55 = (v4070 * v4068)
   t56 = (v4081 >> 0x3c)
   t57 = (v4090 >> 0x20)
   t58 = (v4092 >> (zext<64>(extract<7:0>(v4083)) & 0x3f))
   t59 = (v4099 ^ v4077)
   t60 = (v4106 * v4068)
   t61 = (v4113 ^ v3963)
   t62 = (v4124 ^ v4117)
   t63 = (v4126 | v4061)
   t64 = concat(extract<63:8>(v3846), ~(((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721))))
   t65 = concat(extract<63:8>(v4133), ((v4138 == 0) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v4133), (((v4138 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721)))))
   t67 = concat(extract<63:8>(v3839), (extract<7:0>(v3838) & (((v4138 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721))))))
   t68 = concat(extract<63:8>(v3839), ((extract<7:0>(v3838) & (((v4138 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721))))) ^ (((v4138 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721))))))
   t69 = zext<?>(v4166)
   t70 = (v4167 | v3302)
   t71 = (v3518 * v4180)
   t72 = (v4204 - v3587)
   t73 = (v4217 - v4187)
   t74 = (v4187 + v3587)
   t75 = (0x4 + v3587)
   t76 = (v4247 & v4249)
   t77 = zext<?>(v4270)
   t78 = zext<?>(v4273)
   t79 = (v4274 << 0x26)
   t80 = (v4282 | v4251)
   t81 = (v4398 - v4329)
   t82 = (v4650 | v4444)
   t83 = (v4661 | v4652)
   t84 = (v4668 * v4400)
   t85 = (v4679 - v4329)
   t86 = (v4675 + v4329)
   t87 = (v4681 - v4675)
   t88 = (v4703 + 0x18)
   t89 = (v4705 & v4713)
   t90 = zext<?>(v4730)
   t91 = zext<?>(v4733)
   t92 = (v4734 << 0x26)
   t93 = (v4811 | v4715)
   t94 = (v4887 - v4818)
   t95 = (v5141 | v5123)
   t96 = (v5143 * v4889)
   t97 = (v5222 - v4818)
   t98 = (v5224 - v5150)
   t99 = (v5150 + v4818)
  t100 = (v5867 ^ v5863)
  t101 = (v5869 * v5863)
  t102 = (v5880 >> 0x3c)
  t103 = (v5889 >> 0x20)
  t104 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
  t105 = (v5907 ^ v5905)
  t106 = (v5911 * v5905)
  t107 = (v5922 >> 0x3c)
  t108 = (v5931 >> 0x20)
  t109 = (v5933 >> (zext<64>(extract<7:0>(v5924)) & 0x3f))
  t110 = (v5898 ^ v5876)
  t111 = (v5947 * v5863)
  t112 = (v5940 ^ v5918)
  t113 = (v5958 * v5905)
  t114 = (v5954 ^ v5965)
  t115 = (v5976 ^ v5969)
  t116 = (v5989 ^ v5985)
  t117 = (v5991 * v5985)
  t118 = (v6002 >> 0x3c)
  t119 = (v6011 >> 0x20)
  t120 = (v6013 >> (zext<64>(extract<7:0>(v6004)) & 0x3f))
  t121 = (v6020 ^ v5998)
  t122 = (v6027 * v5985)
  t123 = (v6034 ^ v5965)
  t124 = (v6045 ^ v6038)
  t125 = (v6047 | v5978)
  t126 = concat(0x0, ((v6105 == 1) ? 0x1 : 0x0))
  t127 = (v6120 ^ v6122)
  t128 = (v6124 * v6122)
  t129 = (v6135 >> 0x3c)
  t130 = (v6144 >> 0x20)
  t131 = (v6146 >> (zext<64>(extract<7:0>(v6137)) & 0x3f))
  t132 = (v6153 ^ v6131)
  t133 = (v6160 * v6122)
  t134 = (v6167 ^ v5965)
  t135 = (v6178 ^ v6171)
  t136 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
  t137 = (v5987 ^ v6209)
  t138 = (v6211 * v6209)
  t139 = (v6222 >> 0x3c)
  t140 = (v6231 >> 0x20)
  t141 = (v6233 >> (zext<64>(extract<7:0>(v6224)) & 0x3f))
  t142 = zext<?>(v6247)
  t143 = (v6240 ^ v6218)
  t144 = (v6268 * v6209)
  t145 = (v6275 ^ v5965)
  t146 = (v6306 + v6298)
  t147 = zext<?>(v6389)
  t148 = (v6316 * v6390)
  t149 = (v6435 - v6408)
  t150 = (v6451 + v6443)
  t151 = (v6831 - v6408)
  t152 = (v6852 - v6648)
  t153 = (v6885 + v6871)
  t154 = (v6881 + v6288)
  t155 = (v6918 - v6839)
  t156 = (v6928 - v6648)
  t157 = (v6956 ^ v6952)
  t158 = (v6958 * v6952)
  t159 = (v6969 >> 0x3c)
  t160 = (v6978 >> 0x20)
  t161 = (v6980 >> (zext<64>(extract<7:0>(v6971)) & 0x3f))
  t162 = (v6994 + v6944)
  t163 = (v6987 ^ v6965)
  t164 = (v7004 * v6952)
  t165 = (v7017 ^ v7015)
  t166 = (v7019 * v7015)
  t167 = (v7030 >> 0x3c)
  t168 = (v7039 >> 0x20)
  t169 = (v7041 >> (zext<64>(extract<7:0>(v7032)) & 0x3f))
  t170 = (v7048 ^ v7026)
  t171 = (v7055 * v7015)
  t172 = (v7011 ^ v7062)
  t173 = (v7073 ^ v7066)
  t174 = (v7084 ^ v7082)
  t175 = (v7088 * v7082)
  t176 = (v7099 >> 0x3c)
  t177 = (v7108 >> 0x20)
  t178 = (v7110 >> (zext<64>(extract<7:0>(v7101)) & 0x3f))
  t179 = (v7117 ^ v7095)
  t180 = (v7124 * v7082)
  t181 = (v7131 ^ v7062)
  t182 = (v6954 ^ v7142)
  t183 = (v7144 * v7142)
  t184 = (v7155 >> 0x3c)
  t185 = (v7164 >> 0x20)
  t186 = (v7166 >> (zext<64>(extract<7:0>(v7157)) & 0x3f))
  t187 = (v7180 ^ v7135)
  t188 = (v7182 | v7075)
  t189 = (v7173 ^ v7151)
  t190 = (v7196 * v7142)
  t191 = (v7203 ^ v7062)
  t192 = (v7214 ^ v7207)
  t193 = zext<?>(v7225)
  t194 = (v6996 * v7226)
  t195 = -(v7274)
  t196 = (v7287 - v7295)
  t197 = (v7307 - v7244)
  t198 = (v7323 + v7315)
  t199 = (v7216 | v7189)
  t200 = concat(0x0, ((v7366 == 1) ? 0x1 : 0x0))
  t201 = (v7394 ^ v7392)
  t202 = (v7396 * v7392)
  t203 = (v7407 >> 0x3c)
  t204 = (v7416 >> 0x20)
  t205 = (v7418 >> (zext<64>(extract<7:0>(v7409)) & 0x3f))
  t206 = (v7425 ^ v7403)
  t207 = (v7432 * v7392)
  t208 = (v7439 ^ v7062)
  t209 = (v7471 - v7272)
  t210 = (v7479 - v7295)
  t211 = (v7495 - v7244)
  t212 = (v7521 + v7513)
  t213 = (v7572 + v7564)
  t214 = (v7586 ^ v7582)
  t215 = (v7588 * v7582)
  t216 = (v7599 >> 0x3c)
  t217 = (v7608 >> 0x20)
  t218 = (v7610 >> (zext<64>(extract<7:0>(v7601)) & 0x3f))
  t219 = (v7617 ^ v7595)
  t220 = (v7633 ^ v7631)
  t221 = (v7635 * v7631)
  t222 = (v7646 >> 0x3c)
  t223 = (v7655 >> 0x20)
  t224 = (v7657 >> (zext<64>(extract<7:0>(v7648)) & 0x3f))
  t225 = (v7624 * v7582)
  t226 = (v7664 ^ v7642)
  t227 = (v7675 * v7631)
  t228 = (v7682 ^ v7671)
  t229 = (v7695 ^ v7693)
  t230 = (v7697 * v7693)
  t231 = (v7708 >> 0x3c)
  t232 = (v7717 >> 0x20)
  t233 = (v7719 >> (zext<64>(extract<7:0>(v7710)) & 0x3f))
  t234 = (v7733 ^ v7686)
  t235 = (v7726 ^ v7704)
  t236 = (v7742 * v7693)
  t237 = (v7749 ^ v7671)
  t238 = (v7760 ^ v7753)
  t239 = (v7762 | v7735)
  t240 = (v7778 ^ v7776)
  t241 = (v7780 * v7776)
  t242 = (v7791 >> 0x3c)
  t243 = (v7800 >> 0x20)
  t244 = (v7802 >> (zext<64>(extract<7:0>(v7793)) & 0x3f))
  t245 = (v7809 ^ v7787)
  t246 = (v7816 * v7776)
  t247 = (v7823 ^ v7671)
  t248 = (v7834 ^ v7827)
  t249 = (v7836 | v7769)
  t250 = concat(0x0, ((v7883 == 1) ? 0x1 : 0x0))
  t251 = (v7584 ^ v7887)
  t252 = (v7889 * v7887)
  t253 = (v7900 >> 0x3c)
  t254 = (v7909 >> 0x20)
  t255 = (v7911 >> (zext<64>(extract<7:0>(v7902)) & 0x3f))
  t256 = (v7918 ^ v7896)
  t257 = (v7932 * v7887)
  t258 = (v7939 ^ v7671)
  t259 = (v7966 - v6408)
  t260 = (v7974 - v7982)
  t261 = (v7994 - v7244)
  t262 = (v8034 + v8026)
  t263 = (v8046 + v7274)
  t264 = (v8054 + v7982)
  t265 = (v8070 + v7244)
  t266 = (v8112 + v8110)
  t267 = (v8215 ^ v8211)
  t268 = (v8217 * v8211)
  t269 = (v8228 >> 0x3c)
  t270 = (v8237 >> 0x20)
  t271 = (v8239 >> (zext<64>(extract<7:0>(v8230)) & 0x3f))
  t272 = (v8246 ^ v8224)
  t273 = (v8271 * v8211)
  t274 = (v8284 ^ v8282)
  t275 = (v8286 * v8282)
  t276 = (v8297 >> 0x3c)
  t277 = (v8306 >> 0x20)
  t278 = (v8308 >> (zext<64>(extract<7:0>(v8299)) & 0x3f))
  t279 = (v8315 ^ v8293)
  t280 = (v8322 * v8282)
  t281 = (v8329 ^ v8278)
  t282 = (v8340 ^ v8333)
  t283 = (v8342 + v8360)
  t284 = (v8370 & v8372)
  t285 = (v8374 + v8374)
  t286 = (v8362 + v8372)
  t287 = (v8389 - v8381)
  t288 = (v8401 >> 0x25)
  t289 = (v8362 >> 0x25)
  t290 = zext<?>(v8421)
  t291 = (v8441 | v7226)
  t292 = (v8443 | v8450)
  t293 = (v8433 * v8461)
  t294 = (v8504 - v8502)
  t295 = (v8514 | v5123)
  t296 = (v8506 + v8530)
  t297 = (v8532 * v8523)
  t298 = (v8540 & v8542)
  t299 = (v8391 & v8542)
  t300 = (v8403 >> 0x26)
  t301 = (v8412 >> 0x26)
  t302 = zext<?>(v8580)
  t303 = (v8393 & v8542)
  t304 = zext<?>(v8604)
  t305 = (v8605 << 0x26)
  t306 = (v8613 | v8589)
  t307 = (v8502 + v8536)
  t308 = (v8620 - v8638)
  t309 = (v8640 + v8530)
  t310 = (v8648 * v6390)
  t311 = (v8534 - v8536)
  t312 = (v8654 - v8650)
  t313 = (v8662 + v8530)
  t314 = (v8530 - v8731)
  t315 = (v8640 + v8735)
  t316 = (v8662 + v8735)
  t317 = (v8735 - v8502)
  t318 = (v8690 ^ v3497)
  t319 = (v8759 + v8767)
  t320 = (v8774 - v8536)
  t321 = (v8743 - v8650)
  t322 = (v8782 - v8650)
  t323 = (v8650 + v8638)
  t324 = (v8806 + v8731)
  t325 = (v8790 * v8822)
  t326 = (v8828 - v8824)
  t327 = (v8798 - v8824)
  t328 = (v8814 + v8824)
  t329 = (v8894 + v8886)
  t330 = (0x1c + v8927)
  t331 = (v8929 & v8931)
  t332 = zext<?>(v8950)
  t333 = (v8951 << 0x26)
  t334 = (v8959 | v8933)
  t335 = (v8973 - v8966)
  t336 = (v8523 * v8975)
  t337 = (v8987 - v8966)
  t338 = (v8989 - v8983)
  t339 = (v8975 - v8983)
  t340 = (v8983 + v8966)
  t341 = (v9023 * v8997)
  t342 = (v9013 + v9025)
  t343 = (v9005 - v9025)
  t344 = (v8997 - v9025)
  t345 = (v9029 + v9055)
  t346 = (v9045 - v9055)
  t347 = (v9037 - v9055)
  t348 = (v9083 * v8822)
  t349 = (v9059 + v9085)
  t350 = (v9075 - v9085)
  t351 = (v9067 - v9085)
  t352 = (v9149 - v8927)
  t353 = (v9168 | v6100)
  t354 = concat(0x0, ((v9175 == 0) ? 0x1 : 0x0))
  t355 = concat(0x0, ((v9200 == 0) ? 0x1 : 0x0))
  t356 = (v9317 ^ v3497)
  t357 = (v9332 - v9325)
  t358 = (v9334 * v8461)
  t359 = (v9342 + v9325)
  t360 = (v9367 - v9374)
  t361 = (v9384 + v9376)
  t362 = (v9444 ^ v8333)
  t363 = (v9455 | v9462)
  t364 = (v9464 * v9386)
  t365 = (v9446 - v9374)
  t366 = (v9475 - v9471)
  t367 = (v9491 + v9483)
  t368 = (v9501 * v9021)
  t369 = (v9386 - v9471)
  t370 = (v9507 - v9503)
  t371 = (v9471 + v9503)
  t372 = (v9493 - v9503)
  t373 = (v9523 + v9539)
  t374 = (v9531 - v9539)
  t375 = (v9374 + v9543)
  t376 = -(v9543)
  t377 = (v9591 * v9607)
  t378 = (v9583 + v9609)
  t379 = (v9599 - v9609)
  t380 = (v9784 + v9776)
  t381 = (v9786 & v9794)
  t382 = (v8966 - v9803)
  t383 = zext<?>(v9842)
  t384 = (v9843 << 0x26)
  t385 = (v9851 | v9796)
  t386 = (v9865 * v9858)
  t387 = (v9867 - v9819)
  t388 = (v9906 | v4180)
  t389 = zext<?>(v9951)
  t390 = concat(extract<63:8>(v9959), ~(v4165))
  t391 = zext<?>(v9964)
  t392 = zext<?>(v9967)
  t393 = zext<?>(v9975)
  t394 = (v9983 - v9985)
  t395 = (v9995 * v9987)
  t396 = (v8767 - v9985)
  t397 = (v10006 - v10002)
  t398 = (v10026 + v9985)
  t399 = (v10055 << 0x26)
  t400 = (v10057 + v3756)
  t401 = (v10074 * v10072)
  t402 = (v10064 * v10098)
  t403 = (v10141 + v10139)
  t404 = (v10143 + v10129)
  t405 = (v10114 + v8690)
  t406 = (v10195 + v10139)
  t407 = (v10213 + v10221)
  t408 = (v10319 * v6390)
  t409 = (v10285 + v10321)
  t410 = (v10293 - v10321)
  t411 = (v10301 - v10321)
  t412 = (v10223 - v10321)
  t413 = (v10311 - v10321)
  t414 = (v10325 + v10367)
  t415 = (v10341 - v10367)
  t416 = (v10349 - v10367)
  t417 = (v10357 - v10367)
  t418 = (v10417 * v7226)
  t419 = (v10409 + v10441)
  t420 = (v10425 - v10441)
  t421 = (v10433 - v10441)
  t422 = (v10530 | v10189)
  t423 = (v10532 * v10522)
  t424 = (v10545 - v10539)
  t425 = (v10565 + v10563)
  t426 = (v10588 - v10561)
  t427 = (v10596 - v10584)
  t428 = (v10606 - v10604)
  t429 = (v10622 + v10614)
  t430 = (v10632 + v10561)
  t431 = (v10640 + v10584)
  t432 = (v10656 + v10648)
  t433 = (v10689 + v7443)
  t434 = (v10782 * v6390)
  t435 = -(v10784)
  t436 = (v10788 - v10798)
  t437 = (v10810 + v10802)
  t438 = (v10824 + v10780)
  t439 = (v10832 * v7226)
  t440 = (v10824 - v10834)
  t441 = (v10846 + v10838)
  t442 = (v10860 + v10780)
  t443 = (v10896 + v10784)
  t444 = (v10904 + v10798)
  t445 = (v10920 + v10834)
  t446 = (v10952 + v10944)
  t447 = (v10954 + v8137)
  t448 = (v11146 * v11144)
  t449 = (v11152 >> 0x20)
  t450 = (v11161 >> 0x3c)
  t451 = (v11154 >> (zext<64>(extract<7:0>(v11163)) & 0x3f))
  t452 = (v11170 ^ v11148)
  t453 = (v11179 * v11144)
  t454 = (v11186 ^ v11142)
  t455 = (v11197 * v11190)
  t456 = -(v11199)
  t457 = (v11215 * v11190)
  t458 = -(v11217)
  t459 = (v11233 * v11190)
  t460 = -(v11235)
  t461 = (v11251 * v11190)
  t462 = (v11257 ^ v11142)
  t463 = (v11259 ^ v11253)
  t464 = (v11273 * v11190)
  t465 = (v11279 - v11275)
  t466 = extract<63:56>(v2059)
  t467 = extract<55:48>(v2059)
  t468 = extract<47:40>(v2059)
  t469 = extract<39:32>(v2059)
  t470 = extract<31:24>(v2059)
  t471 = extract<23:16>(v2059)
  t472 = extract<15:8>(v2059)
  t473 = extract<63:56>(v2050)
  t474 = extract<55:48>(v2050)
  t475 = extract<47:40>(v2050)
  t476 = extract<39:32>(v2050)
  t477 = extract<31:24>(v2050)
  t478 = extract<23:16>(v2050)
  t479 = extract<15:8>(v2050)
  t480 = extract<63:56>(v2056)
  t481 = extract<55:48>(v2056)
  t482 = extract<47:40>(v2056)
  t483 = extract<39:32>(v2056)
  t484 = extract<31:24>(v2056)
  t485 = extract<23:16>(v2056)
  t486 = extract<15:8>(v2056)
  t487 = extract<63:56>(v2048)
  t488 = extract<55:48>(v2048)
  t489 = extract<47:40>(v2048)
  t490 = extract<39:32>(v2048)
  t491 = extract<31:24>(v2048)
  t492 = extract<23:16>(v2048)
  t493 = extract<15:8>(v2048)
  t494 = extract<63:56>(v2049)
  t495 = extract<55:48>(v2049)
  t496 = extract<47:40>(v2049)
  t497 = extract<39:32>(v2049)
  t498 = extract<31:24>(v2049)
  t499 = extract<23:16>(v2049)
  t500 = extract<15:8>(v2049)
  t501 = extract<63:56>(v2055)
  t502 = extract<55:48>(v2055)
  t503 = extract<47:40>(v2055)
  t504 = extract<39:32>(v2055)
  t505 = extract<31:24>(v2055)
  t506 = extract<23:16>(v2055)
  t507 = extract<15:8>(v2055)
  t508 = extract<63:56>(v2054)
  t509 = extract<55:48>(v2054)
  t510 = extract<47:40>(v2054)
  t511 = extract<39:32>(v2054)
  t512 = extract<31:24>(v2054)
  t513 = extract<23:16>(v2054)
  t514 = extract<15:8>(v2054)
  t515 = extract<63:56>(v2051)
  t516 = extract<55:48>(v2051)
  t517 = extract<47:40>(v2051)
  t518 = extract<39:32>(v2051)
  t519 = extract<31:24>(v2051)
  t520 = extract<23:16>(v2051)
  t521 = extract<15:8>(v2051)
  t522 = extract<63:56>(v2247)
  t523 = extract<55:48>(v2247)
  t524 = extract<47:40>(v2247)
  t525 = extract<39:32>(v2247)
  t526 = extract<31:24>(v2247)
  t527 = extract<23:16>(v2247)
  t528 = extract<15:8>(v2247)
  t529 = extract<63:56>(v2058)
  t530 = extract<55:48>(v2058)
  t531 = extract<47:40>(v2058)
  t532 = extract<39:32>(v2058)
  t533 = extract<31:24>(v2058)
  t534 = extract<23:16>(v2058)
  t535 = extract<15:8>(v2058)
  t536 = extract<63:56>(v2053)
  t537 = extract<55:48>(v2053)
  t538 = extract<47:40>(v2053)
  t539 = extract<39:32>(v2053)
  t540 = extract<31:24>(v2053)
  t541 = extract<23:16>(v2053)
  t542 = extract<15:8>(v2053)
  t543 = extract<63:56>(v2057)
  t544 = extract<55:48>(v2057)
  t545 = extract<47:40>(v2057)
  t546 = extract<39:32>(v2057)
  t547 = extract<31:24>(v2057)
  t548 = extract<23:16>(v2057)
  t549 = extract<15:8>(v2057)
  t550 = extract<63:56>(v3102)
  t551 = extract<55:48>(v3102)
  t552 = extract<47:40>(v3102)
  t553 = extract<39:32>(v3102)
  t554 = extract<31:24>(v3102)
  t555 = extract<23:16>(v3102)
  t556 = extract<15:8>(v3102)
  t557 = extract<63:56>(v3393)
  t558 = extract<55:48>(v3393)
  t559 = extract<47:40>(v3393)
  t560 = extract<39:32>(v3393)
  t561 = extract<31:24>(v3393)
  t562 = extract<23:16>(v3393)
  t563 = extract<15:8>(v3393)
  t564 = extract<63:56>(v3406)
  t565 = extract<55:48>(v3406)
  t566 = extract<47:40>(v3406)
  t567 = extract<39:32>(v3406)
  t568 = extract<31:24>(v3406)
  t569 = extract<23:16>(v3406)
  t570 = extract<15:8>(v3406)
  t571 = extract<63:56>(v3432)
  t572 = extract<55:48>(v3432)
  t573 = extract<47:40>(v3432)
  t574 = extract<39:32>(v3432)
  t575 = extract<31:24>(v3432)
  t576 = extract<23:16>(v3432)
  t577 = extract<15:8>(v3432)
  t578 = extract<63:56>(v3445)
  t579 = extract<55:48>(v3445)
  t580 = extract<47:40>(v3445)
  t581 = extract<39:32>(v3445)
  t582 = extract<31:24>(v3445)
  t583 = extract<23:16>(v3445)
  t584 = extract<15:8>(v3445)
  t585 = extract<63:56>(v3458)
  t586 = extract<55:48>(v3458)
  t587 = extract<47:40>(v3458)
  t588 = extract<39:32>(v3458)
  t589 = extract<31:24>(v3458)
  t590 = extract<23:16>(v3458)
  t591 = extract<15:8>(v3458)
  t592 = extract<63:56>(v3471)
  t593 = extract<55:48>(v3471)
  t594 = extract<47:40>(v3471)
  t595 = extract<39:32>(v3471)
  t596 = extract<31:24>(v3471)
  t597 = extract<23:16>(v3471)
  t598 = extract<15:8>(v3471)
  t599 = extract<63:56>(v3484)
  t600 = extract<55:48>(v3484)
  t601 = extract<47:40>(v3484)
  t602 = extract<39:32>(v3484)
  t603 = extract<31:24>(v3484)
  t604 = extract<23:16>(v3484)
  t605 = extract<15:8>(v3484)
  t606 = extract<63:56>(v3497)
  t607 = extract<55:48>(v3497)
  t608 = extract<47:40>(v3497)
  t609 = extract<39:32>(v3497)
  t610 = extract<31:24>(v3497)
  t611 = extract<23:16>(v3497)
  t612 = extract<15:8>(v3497)
  t613 = extract<63:56>(v3550)
  t614 = extract<55:48>(v3550)
  t615 = extract<47:40>(v3550)
  t616 = extract<39:32>(v3550)
  t617 = extract<31:24>(v3550)
  t618 = extract<23:16>(v3550)
  t619 = extract<15:8>(v3550)
  t620 = (v3612 - v3550)
  t621 = extract<31:0>(v3535)
  t622 = extract<63:56>(v3535)
  t623 = extract<55:48>(v3535)
  t624 = extract<47:40>(v3535)
  t625 = extract<39:32>(v3535)
  t626 = extract<31:24>(v3535)
  t627 = extract<23:16>(v3535)
  t628 = extract<15:8>(v3535)
  t629 = (v3629 + zext<?>(v3623))
  t630 = ((v3645 + 0xffffffff) + 0x1)
  t631 = (v3687 - v3612)
  t632 = (v3662 + zext<?>(v3696))
  t633 = (v3704 >> 0x19)
  t634 = (v3713 & 0x1)
  t635 = extract<63:56>(v3756)
  t636 = extract<55:48>(v3756)
  t637 = extract<47:40>(v3756)
  t638 = extract<39:32>(v3756)
  t639 = extract<31:24>(v3756)
  t640 = extract<23:16>(v3756)
  t641 = extract<15:8>(v3756)
  t642 = (v3756 - v3739)
  t643 = zext<?>(v3776)
  t644 = (v3739 - 0x1)
  t645 = ((v3782 + 0xffffffff) + zext<?>(v3793))
  t646 = (v3799 - extract<31:0>(v3632))
  t647 = extract<63:56>(v3809)
  t648 = extract<55:48>(v3809)
  t649 = extract<47:40>(v3809)
  t650 = extract<39:32>(v3809)
  t651 = extract<31:24>(v3808)
  t652 = extract<23:16>(v3808)
  t653 = extract<15:8>(v3808)
  t654 = (v3808 >> 0x19)
  t655 = (v3830 & 0x1)
  t656 = ((extract<7:0>(v3838) & (((v4138 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721))))) ^ (((v4138 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3838) & extract<7:0>(v3721)) ^ extract<7:0>(v3721)))))
  t657 = zext<?>(v4165)
  t658 = extract<63:56>(v4167)
  t659 = extract<55:48>(v4167)
  t660 = extract<47:40>(v4167)
  t661 = extract<39:32>(v4167)
  t662 = extract<31:24>(v4166)
  t663 = extract<23:16>(v4166)
  t664 = extract<15:8>(v4166)
  t665 = extract<63:56>(v4180)
  t666 = extract<55:48>(v4180)
  t667 = extract<47:40>(v4180)
  t668 = extract<39:32>(v4180)
  t669 = extract<31:24>(v4180)
  t670 = extract<23:16>(v4180)
  t671 = extract<15:8>(v4180)
  t672 = (v4251 - v4258)
  t673 = extract<31:0>(v4268)
  t674 = (v4270 + zext<?>(v4262))
  t675 = (v4715 - v4258)
  t676 = (v4730 + zext<?>(v4724))
  t677 = extract<63:56>(v6100)
  t678 = extract<55:48>(v6100)
  t679 = extract<47:40>(v6100)
  t680 = extract<39:32>(v6100)
  t681 = extract<31:24>(v6100)
  t682 = extract<23:16>(v6100)
  t683 = extract<15:8>(v6100)
  t684 = extract<63:56>(v6187)
  t685 = extract<55:48>(v6187)
  t686 = extract<47:40>(v6187)
  t687 = extract<39:32>(v6187)
  t688 = extract<31:24>(v6187)
  t689 = extract<23:16>(v6187)
  t690 = extract<15:8>(v6187)
  t691 = (extract<31:0>(v6207) & extract<31:0>(v6118))
  t692 = extract<63:56>(v6248)
  t693 = extract<55:48>(v6248)
  t694 = extract<47:40>(v6248)
  t695 = extract<39:32>(v6248)
  t696 = extract<31:24>(v6247)
  t697 = extract<23:16>(v6247)
  t698 = extract<15:8>(v6247)
  t699 = (v4166 & v6247)
  t700 = extract<63:56>(v6390)
  t701 = extract<55:48>(v6390)
  t702 = extract<47:40>(v6390)
  t703 = extract<39:32>(v6390)
  t704 = extract<31:24>(v6389)
  t705 = extract<23:16>(v6389)
  t706 = extract<15:8>(v6389)
  t707 = extract<63:56>(v6408)
  t708 = extract<55:48>(v6408)
  t709 = extract<47:40>(v6408)
  t710 = extract<39:32>(v6408)
  t711 = extract<31:24>(v6408)
  t712 = extract<23:16>(v6408)
  t713 = extract<15:8>(v6408)
  t714 = extract<63:56>(v6648)
  t715 = extract<55:48>(v6648)
  t716 = extract<47:40>(v6648)
  t717 = extract<39:32>(v6648)
  t718 = extract<31:24>(v6648)
  t719 = extract<23:16>(v6648)
  t720 = extract<15:8>(v6648)
  t721 = (v6247 & 0x1)
  t722 = extract<63:56>(v7226)
  t723 = extract<55:48>(v7226)
  t724 = extract<47:40>(v7226)
  t725 = extract<39:32>(v7226)
  t726 = extract<31:24>(v7225)
  t727 = extract<23:16>(v7225)
  t728 = extract<15:8>(v7225)
  t729 = extract<63:56>(v7274)
  t730 = extract<55:48>(v7274)
  t731 = extract<47:40>(v7274)
  t732 = extract<39:32>(v7274)
  t733 = extract<31:24>(v7274)
  t734 = extract<23:16>(v7274)
  t735 = extract<15:8>(v7274)
  t736 = extract<63:56>(v7443)
  t737 = extract<55:48>(v7443)
  t738 = extract<47:40>(v7443)
  t739 = extract<39:32>(v7443)
  t740 = extract<31:24>(v7443)
  t741 = extract<23:16>(v7443)
  t742 = extract<15:8>(v7443)
  t743 = extract<63:56>(v8137)
  t744 = extract<55:48>(v8137)
  t745 = extract<47:40>(v8137)
  t746 = extract<39:32>(v8137)
  t747 = extract<31:24>(v8137)
  t748 = extract<23:16>(v8137)
  t749 = extract<15:8>(v8137)
  t750 = extract<63:56>(v8342)
  t751 = extract<55:48>(v8342)
  t752 = extract<47:40>(v8342)
  t753 = extract<39:32>(v8342)
  t754 = extract<31:24>(v8342)
  t755 = extract<23:16>(v8342)
  t756 = extract<15:8>(v8342)
  t757 = (extract<31:0>(v8405) & extract<31:0>(v8414))
  t758 = extract<63:56>(v8461)
  t759 = extract<55:48>(v8461)
  t760 = extract<47:40>(v8461)
  t761 = extract<39:32>(v8461)
  t762 = extract<31:24>(v8461)
  t763 = extract<23:16>(v8461)
  t764 = extract<15:8>(v8461)
  t765 = extract<63:56>(v8483)
  t766 = extract<55:48>(v8483)
  t767 = extract<47:40>(v8483)
  t768 = extract<39:32>(v8483)
  t769 = extract<31:24>(v8483)
  t770 = extract<23:16>(v8483)
  t771 = extract<15:8>(v8483)
  t772 = (v8551 - v8544)
  t773 = ((extract<31:0>(v8565) + extract<31:0>(v8558)) + zext<?>(v8574))
  t774 = (v8551 - v8589)
  t775 = (v8580 - (v8421 + zext<?>(v8598)))
  t776 = extract<63:56>(v8620)
  t777 = extract<55:48>(v8620)
  t778 = extract<47:40>(v8620)
  t779 = extract<39:32>(v8620)
  t780 = extract<31:24>(v8620)
  t781 = extract<23:16>(v8620)
  t782 = extract<15:8>(v8620)
  t783 = (v8933 - v3550)
  t784 = (extract<31:0>(v8948) + zext<?>(v8942))
  t785 = extract<63:56>(v9204)
  t786 = extract<55:48>(v9204)
  t787 = extract<47:40>(v9204)
  t788 = extract<39:32>(v9204)
  t789 = extract<31:24>(v9204)
  t790 = extract<23:16>(v9204)
  t791 = extract<15:8>(v9204)
  t792 = extract<63:56>(v9217)
  t793 = extract<55:48>(v9217)
  t794 = extract<47:40>(v9217)
  t795 = extract<39:32>(v9217)
  t796 = extract<31:24>(v9217)
  t797 = extract<23:16>(v9217)
  t798 = extract<15:8>(v9217)
  t799 = extract<63:56>(v8919)
  t800 = extract<55:48>(v8919)
  t801 = extract<47:40>(v8919)
  t802 = extract<39:32>(v8919)
  t803 = extract<31:24>(v8919)
  t804 = extract<23:16>(v8919)
  t805 = extract<15:8>(v8919)
  t806 = extract<63:56>(v9147)
  t807 = extract<55:48>(v9147)
  t808 = extract<47:40>(v9147)
  t809 = extract<39:32>(v9147)
  t810 = extract<31:24>(v9147)
  t811 = extract<23:16>(v9147)
  t812 = extract<15:8>(v9147)
  t813 = extract<31:0>(v9254)
  t814 = extract<63:56>(v9346)
  t815 = extract<55:48>(v9346)
  t816 = extract<47:40>(v9346)
  t817 = extract<39:32>(v9346)
  t818 = extract<31:24>(v9346)
  t819 = extract<23:16>(v9346)
  t820 = extract<15:8>(v9346)
  t821 = extract<63:56>(v9677)
  t822 = extract<55:48>(v9677)
  t823 = extract<47:40>(v9677)
  t824 = extract<39:32>(v9677)
  t825 = extract<31:24>(v9677)
  t826 = extract<23:16>(v9677)
  t827 = extract<15:8>(v9677)
  t828 = (v9796 - v3550)
  t829 = (extract<31:0>(v3535) + zext<?>(v9836))
  t830 = (extract<31:0>(v9177) | 0x1)
  t831 = ~(v4165)
  t832 = zext<?>(v9963)
  t833 = (v9964 | v9951)
  t834 = (v9967 & extract<31:0>(v9254))
  t835 = extract<63:56>(v10034)
  t836 = extract<55:48>(v10034)
  t837 = extract<47:40>(v10034)
  t838 = extract<39:32>(v10034)
  t839 = extract<31:24>(v10034)
  t840 = extract<23:16>(v10034)
  t841 = extract<15:8>(v10034)
  t842 = extract<63:56>(v10497)
  t843 = extract<55:48>(v10497)
  t844 = extract<47:40>(v10497)
  t845 = extract<39:32>(v10497)
  t846 = extract<31:24>(v10497)
  t847 = extract<23:16>(v10497)
  t848 = extract<15:8>(v10497)
  t849 = extract<63:56>(v10670)
  t850 = extract<55:48>(v10670)
  t851 = extract<47:40>(v10670)
  t852 = extract<39:32>(v10670)
  t853 = extract<31:24>(v10670)
  t854 = extract<23:16>(v10670)
  t855 = extract<15:8>(v10670)
  t856 = extract<63:56>(v11018)
  t857 = extract<55:48>(v11018)
  t858 = extract<47:40>(v11018)
  t859 = extract<39:32>(v11018)
  t860 = extract<31:24>(v11018)
  t861 = extract<23:16>(v11018)
  t862 = extract<15:8>(v11018)
  t863 = extract<63:56>(v11038)
  t864 = extract<55:48>(v11038)
  t865 = extract<47:40>(v11038)
  t866 = extract<39:32>(v11038)
  t867 = extract<31:24>(v11038)
  t868 = extract<23:16>(v11038)
  t869 = extract<15:8>(v11038)
  t870 = extract<63:56>(v10996)
  t871 = extract<55:48>(v10996)
  t872 = extract<47:40>(v10996)
  t873 = extract<39:32>(v10996)
  t874 = extract<31:24>(v10996)
  t875 = extract<23:16>(v10996)
  t876 = extract<15:8>(v10996)
  t877 = extract<63:56>(v11030)
  t878 = extract<55:48>(v11030)
  t879 = extract<47:40>(v11030)
  t880 = extract<39:32>(v11030)
  t881 = extract<31:24>(v11030)
  t882 = extract<23:16>(v11030)
  t883 = extract<15:8>(v11030)
  t884 = extract<7:0>(v11275)
  t885 = (0x2 * extract<7:0>(v11275))
  t886 = (0x3 * extract<7:0>(v11275))
  t887 = (0x4 * extract<7:0>(v11275))
  t888 = (0x5 * extract<7:0>(v11275))
  t889 = (0x6 * extract<7:0>(v11275))
  t890 = (0x7 * extract<7:0>(v11275))
  t891 = (0x8 * extract<7:0>(v11275))
  t892 = (0x9 * extract<7:0>(v11275))
  t893 = (0xa * extract<7:0>(v11275))
  t894 = (0xb * extract<7:0>(v11275))
  t895 = (0xc * extract<7:0>(v11275))
  t896 = (0xd * extract<7:0>(v11275))
  t897 = (0xe * extract<7:0>(v11275))
  t898 = (0xf * extract<7:0>(v11275))
  t899 = (0x10 * extract<7:0>(v11275))
  t900 = (0x11 * extract<7:0>(v11275))
  t901 = (0x12 * extract<7:0>(v11275))
  t902 = (0x13 * extract<7:0>(v11275))
  t903 = (0x14 * extract<7:0>(v11275))
  t904 = (0x15 * extract<7:0>(v11275))
  t905 = (0x16 * extract<7:0>(v11275))
  t906 = (0x17 * extract<7:0>(v11275))
  t907 = (0x18 * extract<7:0>(v11275))
  t908 = (0x19 * extract<7:0>(v11275))
  t909 = (0x1a * extract<7:0>(v11275))
  t910 = (0x1b * extract<7:0>(v11275))
  t911 = (0x1c * extract<7:0>(v11275))
  t912 = (0x1d * extract<7:0>(v11275))
  t913 = (0x1e * extract<7:0>(v11275))
  t914 = (0x1f * extract<7:0>(v11275))
  t915 = (0x20 * extract<7:0>(v11275))
  t916 = (0x21 * extract<7:0>(v11275))
  t917 = (0x22 * extract<7:0>(v11275))
  t918 = (0x23 * extract<7:0>(v11275))
  t919 = (0x24 * extract<7:0>(v11275))
  t920 = (0x25 * extract<7:0>(v11275))
  t921 = (0x26 * extract<7:0>(v11275))
  t922 = (0x27 * extract<7:0>(v11275))
  t923 = (0x28 * extract<7:0>(v11275))
  t924 = (0x29 * extract<7:0>(v11275))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808f2e2b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18067820f: mov rbp, rsp
    rbp = v2770;

    // 0x180678219: mov r10, r12
    r10 = v2673;

    // 0x180678224: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180678233: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18067825e: mov rsi, rax
    rsi = v2841;

    // 0x180678261: mov r11, rax
    r11 = v2841;

    // 0x180678264: xor rsi, rdx
    rsi = v2843;

    // 0x18067826b: mov rcx, rsi
    rcx = v2856;

    // 0x180678272: mov rax, rsi
    rax = v2856;

    // 0x180678286: mov r8, r11
    r8 = v2847;

    // 0x180678289: mov r15, r11
    r15 = v2847;

    // 0x18067828c: xor r8, rdi
    r8 = v2885;

    // 0x180678293: mov rcx, r8
    rcx = v2898;

    // 0x18067829a: mov r11, r8
    r11 = v2898;

    // 0x1806782bc: mov r8, r11
    r8 = v2947;

    // 0x1806782cc: mov r11, rcx
    r11 = v2962;

    // 0x1806782e0: mov rsi, r15
    rsi = v2889;

    // 0x1806782e3: mov r13, r15
    r13 = v2889;

    // 0x1806782ea: xor rsi, rdx
    rsi = v2982;

    // 0x1806782f1: mov rcx, rsi
    rcx = v3006;

    // 0x1806782f8: mov rdi, rsi
    rdi = v3006;

    // 0x1806782ff: mov rax, r14
    rax = v2920;

    // 0x180678308: mov r15, r9
    r15 = v2794;

    // 0x180678312: mov r12, qword ptr [rbp - 8]
    r12 = v2828;

    // 0x180678335: add rcx, qword ptr [r10 + 0xa0]
    rcx = t1;

    // 0x18067834a: mov r14, r8
    r14 = v2958;

    // 0x180678372: mov rdi, qword ptr [r10 + 0xc0]
    rdi = v2398;

    // 0x180678395: or rcx, r11
    rcx = v2969;

    // 0x1806783a5: mov r10, r13
    r10 = v2986;

    // 0x1806783a8: xor r10, r9
    r10 = v3220;

    // 0x1806783af: mov rcx, r10
    rcx = v3231;

    // 0x1806783b6: mov r11, r10
    r11 = v3231;

    // 0x1806783fb: imul r8, r13
    r8 = v3196;

    // 0x18067840d: add rdx, rsi
    rdx = v3358;

    // 0x180678410: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2792;

    // 0x180678417: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180678421: mov rcx, qword ptr [r14 + 8]
    rcx = v2059;

    // 0x18067842c: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x180678434: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x18067843f: mov rcx, qword ptr [r14 + 0x78]
    rcx = v2048;

    // 0x18067844a: mov rcx, qword ptr [r14 + 0x80]
    rcx = v2049;

    // 0x180678458: mov rcx, qword ptr [r14 + 0xb8]
    rcx = v2054;

    // 0x180678466: mov rcx, qword ptr [r14 + 0xc8]
    rcx = v2051;

    // 0x180678474: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v2247;

    // 0x180678482: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2058;

    // 0x180678490: mov rcx, qword ptr [rax + r15]
    rcx = t2;

    // 0x1806784a9: sub rdx, rcx
    rdx = t3;

    // 0x1806784ac: mov rax, rcx
    rax = v3510;

    // 0x1806784af: shr rax, 0x26
    rax = t4;

    // 0x1806784b3: mov r9, rax
    r9 = v3528;

    // 0x1806784b6: mov r8, r11
    r8 = v3514;

    // 0x1806784c7: mov rax, rcx
    rax = v3510;

    // 0x1806784ca: and rax, r10
    rax = t5;

    // 0x1806784d4: mov rsi, r11
    rsi = v3514;

    // 0x1806784dd: mov rdi, rcx
    rdi = v3510;

    // 0x1806784e0: mov r14, rcx
    r14 = v3510;

    // 0x1806784e3: sub rdi, r11
    rdi = v3585;

    // 0x1806784e6: mov rbx, r11
    rbx = v3514;

    // 0x1806784ed: mov rcx, rdi
    rcx = v3589;

    // 0x1806784f0: and rcx, r10
    rcx = t6;

    // 0x1806784f3: mov r11, r10
    r11 = v3546;

    // 0x1806784f9: mov eax, r9d
    rax = t7;

    // 0x1806784fc: mov r10, r9
    r10 = v3535;

    // 0x180678506: adc eax, 0
    rax = t8;

    // 0x18067850d: adc eax, -1
    rax = t9;

    // 0x180678510: sub eax, r8d
    rax = t9;

    // 0x180678513: add rdi, 0x1c
    rdi = t10;

    // 0x180678517: and rdi, r11
    rdi = t11;

    // 0x18067851d: mov edi, eax
    rdi = t9;

    // 0x18067851f: adc edi, 0
    rdi = t12;

    // 0x180678522: shr edi, 0x19
    rdi = t13;

    // 0x180678525: and edi, 1
    rdi = t14;

    // 0x180678528: mov rsi, r14
    rsi = v3587;

    // 0x18067852b: neg rsi
    rsi = t15;

    // 0x18067852e: and rsi, r11
    rsi = t16;

    // 0x180678531: mov r9, rbx
    r9 = v3597;

    // 0x180678534: sub r9, r14
    r9 = t17;

    // 0x180678537: and r9, r11
    r9 = t18;

    // 0x180678544: adc r8d, 0
    r8 = t19;

    // 0x18067854c: adc r8d, -1
    r8 = t20;

    // 0x180678550: sub r8d, r10d
    r8 = t21;

    // 0x18067855a: mov esi, r8d
    rsi = t21;

    // 0x18067855d: shr esi, 0x19
    rsi = t22;

    // 0x180678560: and esi, 1
    rsi = t23;

    // 0x180678563: mov ebx, esi
    rbx = t23;

    // 0x180678565: and bl, dil
    rbx = t24;

    // 0x180678568: xor bl, dil
    rbx = t25;

    // 0x18067856b: shl rax, 0x26
    rax = t26;

    // 0x18067856f: or rax, rcx
    rax = t27;

    // 0x18067857c: mov r9, rax
    r9 = v3869;

    // 0x18067857f: xor r9, r8
    r9 = t28;

    // 0x180678582: imul r9, r8
    r9 = t29;

    // 0x180678586: mov rcx, r9
    rcx = v3887;

    // 0x180678589: shr rcx, 0x3c
    rcx = t30;

    // 0x18067858d: mov rdi, r9
    rdi = v3887;

    // 0x180678590: shr rdi, 0x20
    rdi = t31;

    // 0x180678594: shr rdi, cl
    rdi = t32;

    // 0x1806785a1: mov r11, rax
    r11 = v3869;

    // 0x1806785a4: xor r11, r10
    r11 = t33;

    // 0x1806785a7: imul r11, r10
    r11 = t34;

    // 0x1806785ab: mov rcx, r11
    rcx = v3927;

    // 0x1806785ae: shr rcx, 0x3c
    rcx = t35;

    // 0x1806785b2: mov r15, r11
    r15 = v3927;

    // 0x1806785b5: shr r15, 0x20
    r15 = t36;

    // 0x1806785b9: shr r15, cl
    r15 = t37;

    // 0x1806785bc: xor rdi, r9
    rdi = t38;

    // 0x1806785bf: imul rdi, r8
    rdi = t39;

    // 0x1806785c3: xor r15, r11
    r15 = t40;

    // 0x1806785c6: imul r15, r10
    r15 = t41;

    // 0x1806785ca: xor r15, rdi
    r15 = t42;

    // 0x1806785d7: xor r8, r15
    r8 = t43;

    // 0x1806785e4: mov r9, rax
    r9 = v3869;

    // 0x1806785e7: xor r9, r11
    r9 = t44;

    // 0x1806785ea: imul r9, r11
    r9 = t45;

    // 0x1806785ee: mov rcx, r9
    rcx = v4005;

    // 0x1806785f1: shr rcx, 0x3c
    rcx = t46;

    // 0x1806785f5: mov r10, r9
    r10 = v4005;

    // 0x1806785f8: shr r10, 0x20
    r10 = t47;

    // 0x1806785fc: shr r10, cl
    r10 = t48;

    // 0x1806785ff: xor r10, r9
    r10 = t49;

    // 0x180678602: imul r10, r11
    r10 = t50;

    // 0x180678606: xor r10, rdi
    r10 = t51;

    // 0x180678613: xor r9, r10
    r9 = t52;

    // 0x180678616: or r9, r8
    r9 = t53;

    // 0x180678623: xor rax, r8
    rax = t54;

    // 0x180678626: imul rax, r8
    rax = t55;

    // 0x18067862a: mov rcx, rax
    rcx = v4077;

    // 0x18067862d: shr rcx, 0x3c
    rcx = t56;

    // 0x180678631: mov r10, rax
    r10 = v4077;

    // 0x180678634: shr r10, 0x20
    r10 = t57;

    // 0x180678638: shr r10, cl
    r10 = t58;

    // 0x18067863b: xor r10, rax
    r10 = t59;

    // 0x18067863e: imul r10, r8
    r10 = t60;

    // 0x180678642: xor r10, rdi
    r10 = t61;

    // 0x18067864f: xor rax, r10
    rax = t62;

    // 0x180678652: or rax, r9
    rax = t63;

    // 0x180678655: not bl
    rbx = t64;

    // 0x180678657: setne al
    rax = t65;

    // 0x18067865a: and al, bl
    rax = t66;

    // 0x18067865c: and sil, al
    rsi = t67;

    // 0x18067865f: xor sil, al
    rsi = t68;

    // 0x180678662: movzx eax, sil
    rax = t69;

    // 0x18067866d: or rax, r13
    rax = t70;

    // 0x180678670: imul rdx, rax
    rdx = t71;

    // 0x180678674: mov r11, rax
    r11 = v4180;

    // 0x180678689: sub rax, r14
    rax = t72;

    // 0x18067868c: sub rax, rdx
    rax = t73;

    // 0x18067868f: add rdx, r14
    rdx = t74;

    // 0x180678699: lea rdx, [r14 + 4]
    rdx = t75;

    // 0x1806786a7: and rdx, rax
    rdx = t76;

    // 0x1806786aa: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3550;

    // 0x1806786b4: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3535;

    // 0x1806786bb: mov eax, r10d
    rax = t77;

    // 0x1806786be: adc eax, 0
    rax = t78;

    // 0x1806786c1: shl rax, 0x26
    rax = t79;

    // 0x1806786cf: mov r8, rbx
    r8 = v4245;

    // 0x1806786d2: xor r8, rdi
    r8 = v4289;

    // 0x1806786d9: mov rcx, r8
    rcx = v4300;

    // 0x1806786e0: mov rsi, r8
    rsi = v4300;

    // 0x1806786ea: or rax, rdx
    rax = t80;

    // 0x1806786fe: mov rdi, rbx
    rdi = v4245;

    // 0x180678701: xor rdi, rdx
    rdi = v4347;

    // 0x180678708: mov rcx, rdi
    rcx = v4358;

    // 0x18067870f: mov r12, rdi
    r12 = v4358;

    // 0x180678727: sub r9, rax
    r9 = t81;

    // 0x180678743: mov r15, rcx
    r15 = v4442;

    // 0x180678757: mov rdi, rbx
    rdi = v4245;

    // 0x18067875a: xor rdi, rsi
    rdi = v4457;

    // 0x180678761: mov rcx, rdi
    rcx = v4468;

    // 0x180678768: mov r8, rdi
    r8 = v4468;

    // 0x180678792: mov rdx, rcx
    rdx = v4542;

    // 0x1806787a6: mov rdi, rbx
    rdi = v4245;

    // 0x1806787ad: xor rdi, rsi
    rdi = v4557;

    // 0x1806787b4: mov rcx, rdi
    rcx = v4579;

    // 0x1806787bb: mov r8, rdi
    r8 = v4579;

    // 0x1806787ec: mov rcx, r11
    rcx = v4191;

    // 0x1806787ef: or rcx, r15
    rcx = t82;

    // 0x1806787f2: mov rsi, rdx
    rsi = v4544;

    // 0x1806787f8: or rsi, rcx
    rsi = t83;

    // 0x1806787fb: imul rsi, r9
    rsi = t84;

    // 0x180678806: sub rcx, rax
    rcx = t85;

    // 0x180678809: lea rdx, [rsi + rax]
    rdx = t86;

    // 0x18067880d: sub rcx, rsi
    rcx = t87;

    // 0x180678815: mov rax, qword ptr [rbp - 0x68]
    rax = v3587;

    // 0x180678819: add rax, 0x18
    rax = t88;

    // 0x180678827: and rax, rsi
    rax = t89;

    // 0x18067882d: mov r13d, r10d
    r13 = t90;

    // 0x180678830: adc r13d, 0
    r13 = t91;

    // 0x18067883b: mov r10, rbx
    r10 = v4245;

    // 0x180678842: or r10, rcx
    r10 = v4742;

    // 0x18067884f: mov r8, r10
    r8 = v4764;

    // 0x180678852: xor r8, rdi
    r8 = v4771;

    // 0x180678859: mov rcx, r8
    rcx = v4782;

    // 0x180678860: mov rdx, r8
    rdx = v4782;

    // 0x18067886a: shl r13, 0x26
    r13 = t92;

    // 0x18067886e: or r13, rax
    r13 = t93;

    // 0x180678882: mov rdi, r10
    rdi = v4764;

    // 0x180678885: xor rdi, rax
    rdi = v4836;

    // 0x18067888c: mov rcx, rdi
    rcx = v4847;

    // 0x180678893: mov r11, rdi
    r11 = v4847;

    // 0x1806788ab: sub r8, r13
    r8 = t94;

    // 0x1806788d6: mov rdi, r10
    rdi = v4764;

    // 0x1806788d9: xor rdi, rax
    rdi = v4933;

    // 0x1806788e0: mov rcx, rdi
    rcx = v4944;

    // 0x1806788e7: mov r11, rdi
    r11 = v4944;

    // 0x18067891e: mov r15, r10
    r15 = v4764;

    // 0x180678921: xor r15, rsi
    r15 = v5020;

    // 0x180678928: mov rcx, r15
    rcx = v5031;

    // 0x18067892f: mov r11, r15
    r11 = v5031;

    // 0x180678940: mov rsi, rax
    rsi = v5007;

    // 0x18067895b: mov r15, rcx
    r15 = v5104;

    // 0x18067896d: or rsi, rax
    rsi = v5073;

    // 0x180678977: mov rax, qword ptr [rbp - 0xf8]
    rax = v4180;

    // 0x18067897e: or rax, rsi
    rax = t95;

    // 0x180678981: imul rax, r8
    rax = t96;

    // 0x18067898f: xor r10, r11
    r10 = v5154;

    // 0x180678996: mov rcx, r10
    rcx = v5163;

    // 0x18067899d: mov rsi, r10
    rsi = v5163;

    // 0x1806789be: mov r9, rcx
    r9 = v5212;

    // 0x1806789c8: sub rcx, r13
    rcx = t97;

    // 0x1806789cb: sub rcx, rax
    rcx = t98;

    // 0x1806789d8: lea rax, [rax + r13]
    rax = t99;

    // 0x1806789ed: add rax, qword ptr [rbp - 0x80]
    rax = v4742;

    // 0x1806789fb: mov r8, rax
    r8 = v5282;

    // 0x1806789fe: xor r8, rdi
    r8 = v5290;

    // 0x180678a05: mov rcx, r8
    rcx = v5301;

    // 0x180678a0c: mov rsi, r8
    rsi = v5301;

    // 0x180678a35: mov rdi, rax
    rdi = v5282;

    // 0x180678a38: xor rdi, rdx
    rdi = v5366;

    // 0x180678a3f: mov rcx, rdi
    rcx = v5377;

    // 0x180678a46: mov r8, rdi
    r8 = v5377;

    // 0x180678a5b: mov rbx, r9
    rbx = v5417;

    // 0x180678a84: mov r8, rax
    r8 = v5282;

    // 0x180678a87: xor r8, rdi
    r8 = v5459;

    // 0x180678a8e: mov rcx, r8
    rcx = v5470;

    // 0x180678a95: mov r10, r8
    r10 = v5470;

    // 0x180678acc: mov r10, rax
    r10 = v5282;

    // 0x180678acf: xor r10, r8
    r10 = v5546;

    // 0x180678ad6: mov rcx, r10
    rcx = v5557;

    // 0x180678add: mov r11, r10
    r11 = v5557;

    // 0x180678b25: mov r10, r9
    r10 = v5673;

    // 0x180678b36: xor rax, rdi
    rax = v5693;

    // 0x180678b3d: mov rcx, rax
    rcx = v5702;

    // 0x180678b44: mov rdx, rax
    rdx = v5702;

    // 0x180678b5b: mov r9, qword ptr [rbp - 0x28]
    r9 = v4245;

    // 0x180678b5f: xor r9, rax
    r9 = v5738;

    // 0x180678b66: mov rcx, r9
    rcx = v5749;

    // 0x180678b6d: mov r8, r9
    r8 = v5749;

    // 0x180678b95: mov rax, r8
    rax = v5811;

    // 0x180678b98: mov r11, rbx
    r11 = v5421;

    // 0x180678ba2: sub rax, rbx
    rax = v5830;

    // 0x180678bbc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3587;

    // 0x180678bc0: mov rdi, rdx
    rdi = v5865;

    // 0x180678bc3: xor rdi, rsi
    rdi = t100;

    // 0x180678bc6: imul rdi, rsi
    rdi = t101;

    // 0x180678bca: mov rcx, rdi
    rcx = v5876;

    // 0x180678bcd: shr rcx, 0x3c
    rcx = t102;

    // 0x180678bd1: mov rax, rdi
    rax = v5876;

    // 0x180678bd4: shr rax, 0x20
    rax = t103;

    // 0x180678bd8: shr rax, cl
    rax = t104;

    // 0x180678be5: mov r9, rdx
    r9 = v5865;

    // 0x180678be8: mov rbx, rdx
    rbx = v5865;

    // 0x180678beb: xor r9, r8
    r9 = t105;

    // 0x180678bee: imul r9, r8
    r9 = t106;

    // 0x180678bf2: mov rcx, r9
    rcx = v5918;

    // 0x180678bf5: shr rcx, 0x3c
    rcx = t107;

    // 0x180678bf9: mov rdx, r9
    rdx = v5918;

    // 0x180678bfc: shr rdx, 0x20
    rdx = t108;

    // 0x180678c00: shr rdx, cl
    rdx = t109;

    // 0x180678c03: xor rax, rdi
    rax = t110;

    // 0x180678c06: imul rax, rsi
    rax = t111;

    // 0x180678c0a: xor rdx, r9
    rdx = t112;

    // 0x180678c0d: imul rdx, r8
    rdx = t113;

    // 0x180678c11: xor rax, rdx
    rax = t114;

    // 0x180678c1e: xor rsi, rax
    rsi = t115;

    // 0x180678c2b: mov r9, rbx
    r9 = v5909;

    // 0x180678c2e: mov rdi, rbx
    rdi = v5909;

    // 0x180678c31: xor rdi, rax
    rdi = t116;

    // 0x180678c34: imul rdi, rax
    rdi = t117;

    // 0x180678c38: mov rcx, rdi
    rcx = v5998;

    // 0x180678c3b: shr rcx, 0x3c
    rcx = t118;

    // 0x180678c3f: mov r8, rdi
    r8 = v5998;

    // 0x180678c42: shr r8, 0x20
    r8 = t119;

    // 0x180678c46: shr r8, cl
    r8 = t120;

    // 0x180678c49: xor r8, rdi
    r8 = t121;

    // 0x180678c4c: imul r8, rax
    r8 = t122;

    // 0x180678c50: xor r8, rdx
    r8 = t123;

    // 0x180678c5d: xor rax, r8
    rax = t124;

    // 0x180678c6f: mov r13, rcx
    r13 = v6069;

    // 0x180678c72: mov rdi, rcx
    rdi = v6069;

    // 0x180678c78: mov r10, qword ptr [rbp - 0x88]
    r10 = v4167;

    // 0x180678c7f: mov rcx, r10
    rcx = v6083;

    // 0x180678c86: mov r12, rcx
    r12 = v6087;

    // 0x180678c8b: or rax, rsi
    rax = t125;

    // 0x180678c95: sete bl
    rbx = t126;

    // 0x180678c98: mov rsi, r9
    rsi = v5987;

    // 0x180678ca5: xor rsi, rax
    rsi = t127;

    // 0x180678ca8: imul rsi, rax
    rsi = t128;

    // 0x180678cac: mov rcx, rsi
    rcx = v6131;

    // 0x180678caf: shr rcx, 0x3c
    rcx = t129;

    // 0x180678cb3: mov r8, rsi
    r8 = v6131;

    // 0x180678cb6: shr r8, 0x20
    r8 = t130;

    // 0x180678cba: shr r8, cl
    r8 = t131;

    // 0x180678cbd: xor r8, rsi
    r8 = t132;

    // 0x180678cc0: imul r8, rax
    r8 = t133;

    // 0x180678cc4: xor r8, rdx
    r8 = t134;

    // 0x180678cd3: xor rax, r8
    rax = t135;

    // 0x180678cdd: sete cl
    rcx = t136;

    // 0x180678ce0: mov rax, rcx
    rax = v6205;

    // 0x180678ced: xor r9, r8
    r9 = t137;

    // 0x180678cf0: imul r9, r8
    r9 = t138;

    // 0x180678cf4: mov rcx, r9
    rcx = v6218;

    // 0x180678cf7: shr rcx, 0x3c
    rcx = t139;

    // 0x180678cfb: mov rsi, r9
    rsi = v6218;

    // 0x180678cfe: shr rsi, 0x20
    rsi = t140;

    // 0x180678d02: shr rsi, cl
    rsi = t141;

    // 0x180678d05: and eax, ebx
    rax = t142;

    // 0x180678d07: mov r11, rax
    r11 = v6248;

    // 0x180678d0e: xor rsi, r9
    rsi = t143;

    // 0x180678d11: imul rsi, r8
    rsi = t144;

    // 0x180678d15: xor rsi, rdx
    rsi = t145;

    // 0x180678d18: mov r9, rdi
    r9 = v6073;

    // 0x180678d1b: sub rsi, rdi
    rsi = v6279;

    // 0x180678d1e: mov rcx, rsi
    rcx = v6288;

    // 0x180678d21: sub rcx, r12
    rcx = v6296;

    // 0x180678d2e: add rax, rcx
    rax = t146;

    // 0x180678d31: mov rdi, rax
    rdi = v6308;

    // 0x180678d3e: mov rax, qword ptr [rbp - 0x18]
    rax = v2889;

    // 0x180678d42: xor rax, rdx
    rax = v6318;

    // 0x180678d49: mov rcx, rax
    rcx = v6329;

    // 0x180678d50: mov r8, rax
    r8 = v6329;

    // 0x180678d69: mov eax, r10d
    rax = t69;

    // 0x180678d6c: and eax, r11d
    rax = t147;

    // 0x180678d73: imul rdi, rax
    rdi = t148;

    // 0x180678d77: mov rcx, r8
    rcx = v6369;

    // 0x180678d7a: sub rcx, r9
    rcx = v6412;

    // 0x180678d7d: mov r14, r9
    r14 = v6286;

    // 0x180678d84: sub rcx, r12
    rcx = v6414;

    // 0x180678d87: sub rcx, rdi
    rcx = t149;

    // 0x180678d94: add rax, rcx
    rax = t150;

    // 0x180678da1: mov r15, qword ptr [rbp - 0x60]
    r15 = v3514;

    // 0x180678da5: mov r9, r15
    r9 = v6463;

    // 0x180678da8: xor r9, r8
    r9 = v6461;

    // 0x180678daf: mov rcx, r9
    rcx = v6474;

    // 0x180678db6: mov rdx, r9
    rdx = v6474;

    // 0x180678dbd: shr rdx, cl
    rdx = v6489;

    // 0x180678dca: mov r11, r15
    r11 = v6463;

    // 0x180678dcd: xor r11, r10
    r11 = v6503;

    // 0x180678dd4: mov rcx, r11
    rcx = v6514;

    // 0x180678ddb: mov rbx, r11
    rbx = v6514;

    // 0x180678e0d: mov r10, r15
    r10 = v6463;

    // 0x180678e10: xor r10, r9
    r10 = v6581;

    // 0x180678e17: mov rcx, r10
    rcx = v6592;

    // 0x180678e1e: mov r11, r10
    r11 = v6592;

    // 0x180678e3f: imul rax, qword ptr [rbp - 0x38]
    rax = v6453;

    // 0x180678e56: mov r9, r15
    r9 = v6463;

    // 0x180678e59: xor r9, r8
    r9 = v6668;

    // 0x180678e60: mov rcx, r9
    rcx = v6679;

    // 0x180678e67: mov r10, r9
    r10 = v6679;

    // 0x180678e8f: mov r10, r8
    r10 = v6743;

    // 0x180678e9c: mov r8, r15
    r8 = v6463;

    // 0x180678e9f: xor r8, r9
    r8 = v6747;

    // 0x180678ea6: mov rcx, r8
    rcx = v6758;

    // 0x180678ea9: mov r15, r8
    r15 = v6758;

    // 0x180678ec8: sub r8, r14
    r8 = v6816;

    // 0x180678ecb: sub r8, r12
    r8 = v6823;

    // 0x180678ece: mov rcx, rdi
    rcx = v6408;

    // 0x180678ed5: sub r8, rdi
    r8 = t151;

    // 0x180678edc: sub r8, rax
    r8 = t152;

    // 0x180678edf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6369;

    // 0x180678ef0: add rdi, r8
    rdi = t153;

    // 0x180678ef3: add rdx, rsi
    rdx = t154;

    // 0x180678efe: sub rdx, r12
    rdx = v6895;

    // 0x180678f01: mov r15, r12
    r15 = v6091;

    // 0x180678f04: sub rdx, rcx
    rdx = t155;

    // 0x180678f07: sub rdx, rax
    rdx = t156;

    // 0x180678f0a: sub rdx, rdi
    rdx = v6936;

    // 0x180678f17: mov rax, qword ptr [rbp - 0x30]
    rax = v3406;

    // 0x180678f1b: mov r9, rax
    r9 = v6954;

    // 0x180678f1e: xor r9, rsi
    r9 = t157;

    // 0x180678f21: imul r9, rsi
    r9 = t158;

    // 0x180678f25: mov rcx, r9
    rcx = v6965;

    // 0x180678f28: shr rcx, 0x3c
    rcx = t159;

    // 0x180678f2c: mov r8, r9
    r8 = v6965;

    // 0x180678f2f: shr r8, 0x20
    r8 = t160;

    // 0x180678f33: shr r8, cl
    r8 = t161;

    // 0x180678f40: add r12, rdx
    r12 = t162;

    // 0x180678f43: xor r8, r9
    r8 = t163;

    // 0x180678f46: imul r8, rsi
    r8 = t164;

    // 0x180678f54: mov r9, rax
    r9 = v6954;

    // 0x180678f57: xor r9, rsi
    r9 = t165;

    // 0x180678f5a: imul r9, rsi
    r9 = t166;

    // 0x180678f5e: mov rcx, r9
    rcx = v7026;

    // 0x180678f61: shr rcx, 0x3c
    rcx = t167;

    // 0x180678f65: mov r11, r9
    r11 = v7026;

    // 0x180678f68: shr r11, 0x20
    r11 = t168;

    // 0x180678f6c: shr r11, cl
    r11 = t169;

    // 0x180678f6f: xor r11, r9
    r11 = t170;

    // 0x180678f72: imul r11, rsi
    r11 = t171;

    // 0x180678f76: xor r8, r11
    r8 = t172;

    // 0x180678f83: xor rsi, r8
    rsi = t173;

    // 0x180678f90: mov rbx, rax
    rbx = v6954;

    // 0x180678f93: mov r10, rax
    r10 = v6954;

    // 0x180678f96: xor rbx, r9
    rbx = t174;

    // 0x180678f99: imul rbx, r9
    rbx = t175;

    // 0x180678f9d: mov rcx, rbx
    rcx = v7095;

    // 0x180678fa0: shr rcx, 0x3c
    rcx = t176;

    // 0x180678fa4: mov r8, rbx
    r8 = v7095;

    // 0x180678fa7: shr r8, 0x20
    r8 = t177;

    // 0x180678fab: shr r8, cl
    r8 = t178;

    // 0x180678fae: xor r8, rbx
    r8 = t179;

    // 0x180678fb1: imul r8, r9
    r8 = t180;

    // 0x180678fb5: xor r8, r11
    r8 = t181;

    // 0x180678fc2: xor rax, r9
    rax = t182;

    // 0x180678fc5: imul rax, r9
    rax = t183;

    // 0x180678fc9: mov rcx, rax
    rcx = v7151;

    // 0x180678fcc: shr rcx, 0x3c
    rcx = t184;

    // 0x180678fd0: mov rbx, rax
    rbx = v7151;

    // 0x180678fd3: shr rbx, 0x20
    rbx = t185;

    // 0x180678fd7: shr rbx, cl
    rbx = t186;

    // 0x180678fe4: xor rdx, r8
    rdx = t187;

    // 0x180678fe7: or rdx, rsi
    rdx = t188;

    // 0x180678fea: xor rbx, rax
    rbx = t189;

    // 0x180678fed: imul rbx, r9
    rbx = t190;

    // 0x180678ff1: xor rbx, r11
    rbx = t191;

    // 0x180678ffe: xor rcx, rbx
    rcx = t192;

    // 0x180679001: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6248;

    // 0x180679005: and esi, dword ptr [rbp - 0x38]
    rsi = t193;

    // 0x18067900c: imul r12, rsi
    r12 = t194;

    // 0x180679010: mov r8, qword ptr [rbp - 8]
    r8 = v2828;

    // 0x180679017: mov r14, qword ptr [rbp - 0x70]
    r14 = v2809;

    // 0x180679025: mov r9, qword ptr [rbp - 0x48]
    r9 = v6408;

    // 0x180679029: lea rdi, [r15 + r9]
    rdi = v7272;

    // 0x180679034: sub r13, rdi
    r13 = t195;

    // 0x180679037: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6648;

    // 0x18067903b: sub r13, rdi
    r13 = t196;

    // 0x18067903e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6903;

    // 0x180679042: sub r13, rbx
    r13 = v7297;

    // 0x180679045: sub r13, r12
    r13 = t197;

    // 0x180679052: add rax, r13
    rax = t198;

    // 0x180679068: or rcx, rdx
    rcx = t199;

    // 0x180679070: sete al
    rax = t200;

    // 0x180679076: mov r8, rax
    r8 = v7372;

    // 0x180679087: mov rsi, r10
    rsi = v7086;

    // 0x18067908a: xor rsi, rax
    rsi = t201;

    // 0x18067908d: imul rsi, rax
    rsi = t202;

    // 0x180679091: mov rcx, rsi
    rcx = v7403;

    // 0x180679094: shr rcx, 0x3c
    rcx = t203;

    // 0x180679098: mov r10, rsi
    r10 = v7403;

    // 0x18067909b: shr r10, 0x20
    r10 = t204;

    // 0x18067909f: shr r10, cl
    r10 = t205;

    // 0x1806790a2: xor r10, rsi
    r10 = t206;

    // 0x1806790a5: imul r10, rax
    r10 = t207;

    // 0x1806790a9: xor r10, r11
    r10 = t208;

    // 0x1806790b3: mov rax, r10
    rax = v7443;

    // 0x1806790b6: sub rax, qword ptr [rbp - 0x50]
    rax = v7461;

    // 0x1806790ba: sub rax, r15
    rax = v7463;

    // 0x1806790bd: sub rax, r9
    rax = t209;

    // 0x1806790c0: sub rax, rdi
    rax = t210;

    // 0x1806790c3: sub rax, rbx
    rax = v7487;

    // 0x1806790c6: sub rax, r12
    rax = t211;

    // 0x1806790c9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7346;

    // 0x1806790d0: sub rax, rcx
    rax = v7503;

    // 0x1806790dd: add r10, rax
    r10 = t212;

    // 0x1806790f8: sub r13, rcx
    r13 = v7315;

    // 0x1806790fb: mov r14, rcx
    r14 = v7511;

    // 0x1806790fe: sub r13, r10
    r13 = v7554;

    // 0x18067910b: add r11, r13
    r11 = t213;

    // 0x180679118: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3393;

    // 0x18067911f: mov rax, rsi
    rax = v7584;

    // 0x180679122: xor rax, r9
    rax = t214;

    // 0x180679125: imul rax, r9
    rax = t215;

    // 0x180679129: mov rcx, rax
    rcx = v7595;

    // 0x18067912c: shr rcx, 0x3c
    rcx = t216;

    // 0x180679130: mov r8, rax
    r8 = v7595;

    // 0x180679133: shr r8, 0x20
    r8 = t217;

    // 0x180679137: shr r8, cl
    r8 = t218;

    // 0x18067913a: xor r8, rax
    r8 = t219;

    // 0x180679147: mov rdx, rsi
    rdx = v7584;

    // 0x18067914a: xor rdx, rdi
    rdx = t220;

    // 0x18067914d: imul rdx, rdi
    rdx = t221;

    // 0x180679151: mov rcx, rdx
    rcx = v7642;

    // 0x180679154: shr rcx, 0x3c
    rcx = t222;

    // 0x180679158: mov rax, rdx
    rax = v7642;

    // 0x18067915b: shr rax, 0x20
    rax = t223;

    // 0x18067915f: shr rax, cl
    rax = t224;

    // 0x180679162: imul r8, r9
    r8 = t225;

    // 0x180679166: xor rax, rdx
    rax = t226;

    // 0x180679169: imul rax, rdi
    rax = t227;

    // 0x18067916d: xor rax, r8
    rax = t228;

    // 0x18067917a: mov rdi, rsi
    rdi = v7584;

    // 0x18067917d: xor rdi, rdx
    rdi = t229;

    // 0x180679180: imul rdi, rdx
    rdi = t230;

    // 0x180679184: mov rcx, rdi
    rcx = v7704;

    // 0x180679187: shr rcx, 0x3c
    rcx = t231;

    // 0x18067918b: mov r9, rdi
    r9 = v7704;

    // 0x18067918e: shr r9, 0x20
    r9 = t232;

    // 0x180679192: shr r9, cl
    r9 = t233;

    // 0x18067919f: xor rcx, rax
    rcx = t234;

    // 0x1806791a2: xor r9, rdi
    r9 = t235;

    // 0x1806791a5: imul r9, rdx
    r9 = t236;

    // 0x1806791a9: xor r9, r8
    r9 = t237;

    // 0x1806791b6: xor rax, r9
    rax = t238;

    // 0x1806791b9: or rax, rcx
    rax = t239;

    // 0x1806791c6: mov rdi, rsi
    rdi = v7584;

    // 0x1806791c9: xor rdi, rdx
    rdi = t240;

    // 0x1806791cc: imul rdi, rdx
    rdi = t241;

    // 0x1806791d0: mov rcx, rdi
    rcx = v7787;

    // 0x1806791d3: shr rcx, 0x3c
    rcx = t242;

    // 0x1806791d7: mov r9, rdi
    r9 = v7787;

    // 0x1806791da: shr r9, 0x20
    r9 = t243;

    // 0x1806791de: shr r9, cl
    r9 = t244;

    // 0x1806791e1: xor r9, rdi
    r9 = t245;

    // 0x1806791e4: imul r9, rdx
    r9 = t246;

    // 0x1806791e8: xor r9, r8
    r9 = t247;

    // 0x1806791f5: xor rcx, r9
    rcx = t248;

    // 0x1806791f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2809;

    // 0x180679206: mov rbx, rdx
    rbx = v7852;

    // 0x180679212: or rcx, rax
    rcx = t249;

    // 0x180679215: sete dl
    rdx = t250;

    // 0x180679222: xor rsi, rdi
    rsi = t251;

    // 0x180679225: imul rsi, rdi
    rsi = t252;

    // 0x180679229: mov rcx, rsi
    rcx = v7896;

    // 0x18067922c: shr rcx, 0x3c
    rcx = t253;

    // 0x180679230: mov rax, rsi
    rax = v7896;

    // 0x180679233: shr rax, 0x20
    rax = t254;

    // 0x180679237: shr rax, cl
    rax = t255;

    // 0x18067923d: xor rax, rsi
    rax = t256;

    // 0x180679240: imul rax, rdi
    rax = t257;

    // 0x180679244: xor rax, r8
    rax = t258;

    // 0x180679247: sub rax, qword ptr [rbp - 0x128]
    rax = v7943;

    // 0x18067924e: sub rax, qword ptr [rbp - 0x130]
    rax = v7950;

    // 0x180679255: sub rax, qword ptr [rbp - 0x110]
    rax = v7958;

    // 0x18067925c: sub rax, qword ptr [rbp - 0x48]
    rax = t259;

    // 0x180679260: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6648;

    // 0x180679264: sub rax, rdx
    rax = t260;

    // 0x180679267: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6903;

    // 0x18067926b: sub rax, rsi
    rax = v7984;

    // 0x18067926e: sub rax, r12
    rax = t261;

    // 0x180679271: sub rax, r14
    rax = v8002;

    // 0x180679274: sub rax, r10
    rax = v8010;

    // 0x180679277: sub rax, r11
    rax = v8018;

    // 0x180679284: add rcx, rax
    rcx = t262;

    // 0x180679287: mov rax, qword ptr [rbp - 0x50]
    rax = v6286;

    // 0x18067928b: add rax, qword ptr [rbp - 0x100]
    rax = v3380;

    // 0x180679292: add rax, qword ptr [rbp - 0x120]
    rax = t263;

    // 0x180679299: add rax, rdx
    rax = t264;

    // 0x18067929c: add rax, rsi
    rax = v8062;

    // 0x18067929f: add rax, r12
    rax = t265;

    // 0x1806792a2: add rax, r14
    rax = v8078;

    // 0x1806792a5: add rax, r10
    rax = v8086;

    // 0x1806792a8: add rax, r11
    rax = v8094;

    // 0x1806792ab: mov rdx, rax
    rdx = v8102;

    // 0x1806792b8: add rax, rdx
    rax = t266;

    // 0x1806792c3: add rax, rcx
    rax = v8114;

    // 0x1806792ca: mov rax, rbx
    rax = v7858;

    // 0x1806792cd: or rax, qword ptr [rbp - 0x18]
    rax = v7333;

    // 0x1806792d1: or rax, r15
    rax = v7925;

    // 0x1806792d4: or rax, qword ptr [rbp - 0x60]
    rax = v7372;

    // 0x1806792dc: or rax, qword ptr [rbp - 0x38]
    rax = v3302;

    // 0x1806792e0: or rax, qword ptr [rbp - 0x20]
    rax = v8190;

    // 0x1806792f5: mov r8, qword ptr [rbp - 0x68]
    r8 = v3587;

    // 0x1806792f9: mov rdi, r8
    rdi = v8213;

    // 0x1806792fc: xor rdi, rsi
    rdi = t267;

    // 0x1806792ff: imul rdi, rsi
    rdi = t268;

    // 0x180679303: mov rcx, rdi
    rcx = v8224;

    // 0x180679306: shr rcx, 0x3c
    rcx = t269;

    // 0x18067930a: mov rdx, rdi
    rdx = v8224;

    // 0x18067930d: shr rdx, 0x20
    rdx = t270;

    // 0x180679311: shr rdx, cl
    rdx = t271;

    // 0x180679314: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5007;

    // 0x180679322: or rcx, rax
    rcx = v8255;

    // 0x180679325: mov r11, rcx
    r11 = v8262;

    // 0x180679328: xor rdx, rdi
    rdx = t272;

    // 0x18067932b: imul rdx, rsi
    rdx = t273;

    // 0x180679339: mov rdi, r8
    rdi = v8213;

    // 0x18067933c: xor rdi, rsi
    rdi = t274;

    // 0x18067933f: imul rdi, rsi
    rdi = t275;

    // 0x180679343: mov rcx, rdi
    rcx = v8293;

    // 0x180679346: shr rcx, 0x3c
    rcx = t276;

    // 0x18067934a: mov r10, rdi
    r10 = v8293;

    // 0x18067934d: shr r10, 0x20
    r10 = t277;

    // 0x180679351: shr r10, cl
    r10 = t278;

    // 0x180679354: xor r10, rdi
    r10 = t279;

    // 0x180679357: imul r10, rsi
    r10 = t280;

    // 0x18067935b: xor r10, rdx
    r10 = t281;

    // 0x180679368: xor rcx, r10
    rcx = t282;

    // 0x180679379: add rcx, rax
    rcx = t283;

    // 0x18067937c: mov r9, rcx
    r9 = v8362;

    // 0x18067937f: mov rax, qword ptr [rbp - 0x90]
    rax = v3497;

    // 0x180679386: and r9, rax
    r9 = t284;

    // 0x180679389: add r9, r9
    r9 = t285;

    // 0x18067938c: lea rdx, [rcx + rax]
    rdx = t286;

    // 0x180679390: mov rdi, rdx
    rdi = v8389;

    // 0x180679393: sub rdx, r9
    rdx = t287;

    // 0x180679396: mov rbx, rax
    rbx = v8372;

    // 0x180679399: mov r15, rax
    r15 = v8372;

    // 0x18067939c: shr rbx, 0x25
    rbx = t288;

    // 0x1806793a0: mov r12, rcx
    r12 = v8362;

    // 0x1806793a3: shr rcx, 0x25
    rcx = t289;

    // 0x1806793a7: and ebx, ecx
    rbx = t290;

    // 0x1806793a9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3406;

    // 0x1806793ad: mov rax, qword ptr [rbp - 0xe0]
    rax = v5260;

    // 0x1806793b4: sub rcx, rax
    rcx = v8429;

    // 0x1806793b7: mov rsi, r11
    rsi = v8269;

    // 0x1806793ba: or rsi, qword ptr [rbp - 0x10]
    rsi = t291;

    // 0x1806793be: mov r8, qword ptr [rbp - 0x88]
    r8 = v4167;

    // 0x1806793c5: or rsi, r8
    rsi = t292;

    // 0x1806793c8: mov r11, qword ptr [rbp - 0x58]
    r11 = v5673;

    // 0x1806793cc: or rsi, r11
    rsi = v8452;

    // 0x1806793d6: imul rcx, rsi
    rcx = t293;

    // 0x1806793da: add rcx, rax
    rcx = v8479;

    // 0x1806793e1: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3102;

    // 0x1806793e8: mov rax, qword ptr [rbp - 0xa8]
    rax = v3432;

    // 0x1806793ef: sub rax, rsi
    rax = t294;

    // 0x1806793f2: mov rcx, r8
    rcx = v8450;

    // 0x1806793f5: or rcx, qword ptr [rbp - 0xf0]
    rcx = t295;

    // 0x1806793fc: or rcx, r11
    rcx = v8516;

    // 0x180679409: lea r14, [rax + r9]
    r14 = t296;

    // 0x18067940d: mov r8, rax
    r8 = v8506;

    // 0x180679410: imul r14, rcx
    r14 = t297;

    // 0x180679414: mov r11, r15
    r11 = v8403;

    // 0x180679421: and r11, rax
    r11 = t298;

    // 0x180679424: and rdi, rax
    rdi = t299;

    // 0x180679427: shr r15, 0x26
    r15 = t300;

    // 0x18067942b: shr r12, 0x26
    r12 = t301;

    // 0x180679432: adc r12d, r15d
    r12 = t302;

    // 0x180679435: and rdx, rax
    rdx = t303;

    // 0x18067943b: sbb r12d, ebx
    r12 = t304;

    // 0x18067943e: shl r12, 0x26
    r12 = t305;

    // 0x180679442: or r12, rdx
    r12 = t306;

    // 0x18067944c: lea rdx, [rsi + r14]
    rdx = t307;

    // 0x180679450: sub r12, rdx
    r12 = t308;

    // 0x180679453: lea rbx, [r12 + r9]
    rbx = t309;

    // 0x180679457: imul rbx, qword ptr [rbp - 0x28]
    rbx = t310;

    // 0x18067945c: sub r8, r14
    r8 = t311;

    // 0x18067945f: sub r8, rbx
    r8 = t312;

    // 0x180679462: mov rax, qword ptr [rbp - 8]
    rax = v7925;

    // 0x180679466: or rax, qword ptr [rbp - 0x118]
    rax = v7852;

    // 0x18067948f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6787;

    // 0x180679493: or rdi, qword ptr [rbp - 0x38]
    rdi = v3302;

    // 0x18067949b: lea r11, [r8 + r9]
    r11 = t313;

    // 0x18067949f: imul r11, rdi
    r11 = v8729;

    // 0x1806794a3: sub r9, r11
    r9 = t314;

    // 0x1806794a6: add r12, r9
    r12 = t315;

    // 0x1806794a9: add r8, r9
    r8 = t316;

    // 0x1806794ac: sub r9, rsi
    r9 = t317;

    // 0x1806794af: xor r13, qword ptr [rbp - 0x90]
    r13 = t318;

    // 0x1806794b6: add r9, r13
    r9 = t319;

    // 0x1806794b9: sub r9, r14
    r9 = t320;

    // 0x1806794bc: sub r12, rbx
    r12 = t321;

    // 0x1806794bf: sub r9, rbx
    r9 = t322;

    // 0x1806794c2: add rbx, rdx
    rbx = t323;

    // 0x1806794c5: add rbx, r11
    rbx = t324;

    // 0x1806794c8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7226;

    // 0x1806794cc: imul r12, rdi
    r12 = t325;

    // 0x1806794d0: mov rdx, r8
    rdx = v8751;

    // 0x1806794d3: sub rdx, r12
    rdx = t326;

    // 0x1806794d6: sub r9, r12
    r9 = t327;

    // 0x1806794d9: add rbx, r12
    rbx = t328;

    // 0x1806794dc: mov r8, qword ptr [rbp - 0x18]
    r8 = v7333;

    // 0x1806794e0: or r8, qword ptr [rbp - 0x60]
    r8 = v7372;

    // 0x1806794ec: sub r9, rdx
    r9 = v8838;

    // 0x1806794ef: add rbx, rdx
    rbx = v8846;

    // 0x1806794fc: add r14, rbx
    r14 = t329;

    // 0x180679507: add r14, r9
    r14 = v8896;

    // 0x18067950a: mov r12, qword ptr [rbp - 0x68]
    r12 = v3587;

    // 0x18067950e: lea rdx, [r12 + 0x1c]
    rdx = t330;

    // 0x18067951d: and rdx, rsi
    rdx = t331;

    // 0x180679527: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3535;

    // 0x18067952e: adc r9d, 0
    r9 = t332;

    // 0x180679532: shl r9, 0x26
    r9 = t333;

    // 0x180679536: or r9, rdx
    r9 = t334;

    // 0x180679539: mov r11, qword ptr [rbp - 0x198]
    r11 = v3445;

    // 0x180679540: sub r11, r9
    r11 = t335;

    // 0x180679543: imul rcx, r11
    rcx = t336;

    // 0x180679547: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3393;

    // 0x18067954e: sub rsi, r9
    rsi = t337;

    // 0x180679551: sub rsi, rcx
    rsi = t338;

    // 0x180679554: sub r11, rcx
    r11 = t339;

    // 0x180679557: add rcx, r9
    rcx = t340;

    // 0x18067955a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6390;

    // 0x18067955e: mov rdx, rbx
    rdx = v9021;

    // 0x180679561: imul rdx, rsi
    rdx = t341;

    // 0x180679565: add rcx, rdx
    rcx = t342;

    // 0x180679568: sub r11, rdx
    r11 = t343;

    // 0x18067956b: sub rsi, rdx
    rsi = t344;

    // 0x18067956e: mov rdx, r11
    rdx = v9037;

    // 0x180679571: imul rdx, qword ptr [rbp - 0x40]
    rdx = v9053;

    // 0x180679576: add rcx, rdx
    rcx = t345;

    // 0x180679579: sub rsi, rdx
    rsi = t346;

    // 0x18067957c: sub r11, rdx
    r11 = t347;

    // 0x18067957f: mov rdx, rsi
    rdx = v9067;

    // 0x180679582: imul rdx, rdi
    rdx = t348;

    // 0x180679586: add rcx, rdx
    rcx = t349;

    // 0x180679589: sub r11, rdx
    r11 = t350;

    // 0x18067958c: sub rsi, rdx
    rsi = t351;

    // 0x180679593: add rcx, r11
    rcx = v9089;

    // 0x180679596: mov rdx, rsi
    rdx = v9105;

    // 0x180679599: sub rdx, r11
    rdx = v9125;

    // 0x1806795a0: add rdx, rcx
    rdx = v9117;

    // 0x1806795a3: mov rsi, rdx
    rsi = v9139;

    // 0x1806795a6: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3458;

    // 0x1806795ad: mov rdi, r12
    rdi = v8927;

    // 0x1806795b0: sub rdx, r12
    rdx = t352;

    // 0x1806795b6: mov rax, qword ptr [rbp - 0x138]
    rax = v6187;

    // 0x1806795bd: or rax, qword ptr [rbp - 0x140]
    rax = t353;

    // 0x1806795c4: setne r15b
    r15 = t354;

    // 0x1806795c8: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3280;

    // 0x1806795cf: or rcx, qword ptr [rbp - 0x1c0]
    rcx = v2962;

    // 0x1806795d6: or rcx, qword ptr [rbp - 0x1c8]
    rcx = v3147;

    // 0x1806795dd: or rcx, rax
    rcx = v9170;

    // 0x1806795e0: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2792;

    // 0x1806795e7: mov rax, qword ptr [rbp - 0x50]
    rax = v8137;

    // 0x1806795ef: mov rax, qword ptr [rbp - 0x30]
    rax = v8483;

    // 0x18067960a: setne al
    rax = t355;

    // 0x180679610: mov r11, qword ptr [rbp - 0x20]
    r11 = v6787;

    // 0x180679619: or rcx, qword ptr [rbp - 0x48]
    rcx = v8172;

    // 0x180679621: add rcx, rdi
    rcx = v9151;

    // 0x180679636: mov rax, qword ptr [rbp - 0x70]
    rax = v2809;

    // 0x18067964a: xor rdx, qword ptr [rbp - 0x90]
    rdx = t356;

    // 0x180679651: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3471;

    // 0x180679658: sub rcx, rdx
    rcx = t357;

    // 0x18067965b: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t358;

    // 0x180679663: add rcx, rdx
    rcx = t359;

    // 0x18067967b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3484;

    // 0x180679682: sub rdx, rdi
    rdx = t360;

    // 0x18067968f: add rcx, rdx
    rcx = t361;

    // 0x180679692: mov rax, qword ptr [rbp - 0x160]
    rax = v5533;

    // 0x1806796a0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4542;

    // 0x1806796ae: or r14, qword ptr [rbp - 0x178]
    r14 = v9405;

    // 0x1806796bc: or r14, rax
    r14 = v9419;

    // 0x1806796d0: xor rdx, r10
    rdx = t362;

    // 0x1806796d3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5123;

    // 0x1806796dd: mov r12, qword ptr [rbp - 0x88]
    r12 = v4167;

    // 0x1806796e4: or r8, r12
    r8 = t363;

    // 0x1806796e7: imul r8, rcx
    r8 = t364;

    // 0x1806796eb: sub rdx, rdi
    rdx = t365;

    // 0x1806796ee: sub rdx, r8
    rdx = t366;

    // 0x1806796fb: add rax, rdx
    rax = t367;

    // 0x1806796fe: mov rdx, rax
    rdx = v9493;

    // 0x180679701: imul rdx, rbx
    rdx = t368;

    // 0x180679705: sub rcx, r8
    rcx = t369;

    // 0x180679708: sub rcx, rdx
    rcx = t370;

    // 0x18067970b: add r8, rdx
    r8 = t371;

    // 0x18067970e: sub rax, rdx
    rax = t372;

    // 0x180679711: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9515;

    // 0x180679716: add r8, rcx
    r8 = t373;

    // 0x180679719: sub rax, rcx
    rax = t374;

    // 0x18067971c: add rdi, r8
    rdi = t375;

    // 0x18067971f: neg r8
    r8 = t376;

    // 0x180679722: mov rcx, r8
    rcx = v9567;

    // 0x180679725: mov rbx, r11
    rbx = v9263;

    // 0x18067972c: add rdi, rcx
    rdi = v9559;

    // 0x18067972f: sub rax, rcx
    rax = v9551;

    // 0x180679732: sub r8, rcx
    r8 = v9567;

    // 0x180679735: mov r10, qword ptr [rbp - 0x10]
    r10 = v7226;

    // 0x180679739: imul rax, r10
    rax = t377;

    // 0x18067973d: add rdi, rax
    rdi = t378;

    // 0x180679740: sub r8, rax
    r8 = t379;

    // 0x180679743: mov r14, qword ptr [rbp - 0x48]
    r14 = v8172;

    // 0x180679755: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5260;

    // 0x18067975c: mov r11, rsi
    r11 = v9637;

    // 0x18067975f: xor r11, rax
    r11 = v9635;

    // 0x180679766: mov rcx, r11
    rcx = v9648;

    // 0x18067976d: mov rdx, r11
    rdx = v9648;

    // 0x180679777: add r8, rdi
    r8 = v9613;

    // 0x18067977a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x180679799: xor rsi, r11
    rsi = v9709;

    // 0x1806797a0: mov rcx, rsi
    rcx = v9718;

    // 0x1806797a7: mov rax, rsi
    rax = v9718;

    // 0x1806797d5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3587;

    // 0x1806797d9: add rcx, rdx
    rcx = t380;

    // 0x1806797e6: and rcx, rsi
    rcx = t381;

    // 0x1806797e9: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v2794;

    // 0x1806797f0: sub r9, r11
    r9 = t382;

    // 0x1806797f3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5330;

    // 0x1806797fe: add r11, r9
    r11 = v9803;

    // 0x18067980c: adc edx, dword ptr [rbp - 0xc8]
    rdx = t383;

    // 0x180679812: shl rdx, 0x26
    rdx = t384;

    // 0x180679816: or rdx, rcx
    rdx = t385;

    // 0x180679823: imul rcx, rdx
    rcx = t386;

    // 0x180679827: sub rcx, r11
    rcx = t387;

    // 0x18067982f: add r11, rcx
    r11 = v9819;

    // 0x180679832: add rcx, r9
    rcx = v9815;

    // 0x180679835: or r14, rbx
    r14 = v9577;

    // 0x180679838: or r14, r10
    r14 = v9607;

    // 0x18067983b: or r14, qword ptr [rbp - 0xf8]
    r14 = t388;

    // 0x180679849: add r14, r11
    r14 = v9883;

    // 0x180679853: or r15d, dword ptr [rbp - 0x40]
    r15 = t389;

    // 0x180679857: mov ecx, r12d
    rcx = t69;

    // 0x18067985a: not cl
    rcx = t390;

    // 0x18067985c: movzx ecx, cl
    rcx = t391;

    // 0x18067985f: or ecx, r15d
    rcx = t392;

    // 0x180679862: and ecx, dword ptr [rbp - 0x30]
    rcx = t393;

    // 0x180679865: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3497;

    // 0x18067986c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8620;

    // 0x180679873: sub rdx, r8
    rdx = t394;

    // 0x180679876: or rcx, qword ptr [rbp - 0x18]
    rcx = v9976;

    // 0x18067987a: imul rcx, rdx
    rcx = t395;

    // 0x18067987e: sub r13, r8
    r13 = t396;

    // 0x180679881: sub r13, rcx
    r13 = t397;

    // 0x180679889: add r13, rcx
    r13 = v10002;

    // 0x18067988c: add r13, r8
    r13 = t398;

    // 0x180679896: mov r12, rdi
    r12 = v9685;

    // 0x180679899: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v3809;

    // 0x1806798a0: shl rbx, 0x26
    rbx = t399;

    // 0x1806798a4: add rbx, qword ptr [rbp - 0x1e0]
    rbx = t400;

    // 0x1806798b5: mov rdx, rbx
    rdx = v10064;

    // 0x1806798b8: imul rdx, rcx
    rdx = t401;

    // 0x1806798c6: mov r10, rsi
    r10 = v9813;

    // 0x1806798f1: add r9, rdx
    r9 = v10076;

    // 0x1806798f4: imul rbx, r11
    rbx = t402;

    // 0x18067991b: lea rax, [rdx + rbx]
    rax = v10114;

    // 0x180679929: add r10, rax
    r10 = t403;

    // 0x18067992c: add r10, r11
    r10 = t404;

    // 0x18067992f: add rbx, qword ptr [rbp - 0xa8]
    rbx = t405;

    // 0x180679936: mov r14, qword ptr [rbp - 0x58]
    r14 = v5673;

    // 0x18067993e: add rbx, rdx
    rbx = v10159;

    // 0x180679941: sub rdx, r10
    rdx = v10135;

    // 0x180679944: mov r15, qword ptr [rbp - 0x88]
    r15 = v4167;

    // 0x18067994f: mov r13, qword ptr [rbp - 0x78]
    r13 = v8342;

    // 0x180679953: add r13, rax
    r13 = t406;

    // 0x180679956: sub r13, r10
    r13 = v10197;

    // 0x180679959: sub r13, rdx
    r13 = v10205;

    // 0x180679966: add r13, rsi
    r13 = t407;

    // 0x180679969: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v2796;

    // 0x180679974: add rcx, rax
    rcx = v10139;

    // 0x180679977: add rax, r11
    rax = v10139;

    // 0x18067997a: add r9, r10
    r9 = v10106;

    // 0x18067997d: sub rcx, r10
    rcx = v10237;

    // 0x180679980: sub rax, r10
    rax = v10245;

    // 0x180679983: sub rbx, r10
    rbx = v10173;

    // 0x180679986: add r9, rdx
    r9 = v10253;

    // 0x180679989: sub rcx, rdx
    rcx = v10261;

    // 0x18067998c: sub rax, rdx
    rax = v10269;

    // 0x18067998f: mov r10, rbx
    r10 = v10277;

    // 0x180679992: sub r10, rdx
    r10 = v10309;

    // 0x180679995: mov rdx, r13
    rdx = v10223;

    // 0x180679998: imul rdx, qword ptr [rbp - 0x28]
    rdx = t408;

    // 0x18067999d: add r9, rdx
    r9 = t409;

    // 0x1806799a0: sub rcx, rdx
    rcx = t410;

    // 0x1806799a3: sub rax, rdx
    rax = t411;

    // 0x1806799a6: sub r13, rdx
    r13 = t412;

    // 0x1806799a9: sub r10, rdx
    r10 = t413;

    // 0x1806799ac: mov r11, qword ptr [rbp - 0x38]
    r11 = v3302;

    // 0x1806799b0: imul rcx, r11
    rcx = v10333;

    // 0x1806799b4: add r9, rcx
    r9 = t414;

    // 0x1806799b7: sub rax, rcx
    rax = t415;

    // 0x1806799ba: sub r13, rcx
    r13 = t416;

    // 0x1806799bd: sub r10, rcx
    r10 = t417;

    // 0x1806799c0: mov rcx, rax
    rcx = v10379;

    // 0x1806799c8: add r9, rcx
    r9 = v10371;

    // 0x1806799cb: sub r13, rcx
    r13 = v10387;

    // 0x1806799ce: sub rax, rcx
    rax = v10379;

    // 0x1806799d1: sub r10, rcx
    r10 = v10395;

    // 0x1806799d4: imul r13, qword ptr [rbp - 0x10]
    r13 = t418;

    // 0x1806799d9: add r9, r13
    r9 = t419;

    // 0x1806799dc: sub rax, r13
    rax = t420;

    // 0x1806799df: sub r10, r13
    r10 = t421;

    // 0x1806799e2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8856;

    // 0x1806799ea: add r9, rax
    r9 = v10445;

    // 0x1806799ed: sub r10, rax
    r10 = v10461;

    // 0x1806799f0: mov r13, qword ptr [rbp - 8]
    r13 = v8672;

    // 0x1806799f8: add r10, r9
    r10 = v10475;

    // 0x1806799fb: mov rsi, r12
    rsi = v10053;

    // 0x180679a10: mov r10, qword ptr [rbp - 0x188]
    r10 = v5811;

    // 0x180679a1a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9426;

    // 0x180679a21: or rcx, r15
    rcx = t422;

    // 0x180679a24: imul rcx, rax
    rcx = t423;

    // 0x180679a28: mov rax, qword ptr [rbp - 0x80]
    rax = v6369;

    // 0x180679a2f: sub rax, rcx
    rax = t424;

    // 0x180679a32: mov r12, rcx
    r12 = v10539;

    // 0x180679a35: mov rcx, rax
    rcx = v10553;

    // 0x180679a42: add rax, rcx
    rax = t425;

    // 0x180679a53: imul rax, r11
    rax = v10567;

    // 0x180679a5a: sub rcx, r12
    rcx = t426;

    // 0x180679a5d: mov r9, qword ptr [rbp - 0x100]
    r9 = v3380;

    // 0x180679a64: sub rcx, rax
    rcx = t427;

    // 0x180679a67: sub rcx, r9
    rcx = t428;

    // 0x180679a74: add rdx, rcx
    rdx = t429;

    // 0x180679a7a: add r10, r12
    r10 = t430;

    // 0x180679a7d: add r10, rax
    r10 = t431;

    // 0x180679a8a: add rax, r10
    rax = t432;

    // 0x180679a91: add rax, rdx
    rax = v10658;

    // 0x180679aa5: add rax, qword ptr [rbp - 0x150]
    rax = t433;

    // 0x180679ab1: mov rbx, qword ptr [rbp - 0x1e8]
    rbx = v3419;

    // 0x180679ac8: add rcx, rax
    rcx = v10715;

    // 0x180679ad2: mov r12, rsi
    r12 = v10505;

    // 0x180679adf: add rax, r8
    rax = v10744;

    // 0x180679ae6: sub r8, rax
    r8 = v10090;

    // 0x180679ae9: mov r14, r15
    r14 = v10189;

    // 0x180679af0: sub r8, r14
    r8 = v10758;

    // 0x180679afd: lea rcx, [r8 + r9]
    rcx = v10780;

    // 0x180679b01: imul rcx, qword ptr [rbp - 0x28]
    rcx = t434;

    // 0x180679b06: sub r8, rcx
    r8 = t435;

    // 0x180679b09: mov rdx, r8
    rdx = v10788;

    // 0x180679b0c: imul rdx, r11
    rdx = v10796;

    // 0x180679b10: sub r8, rdx
    r8 = t436;

    // 0x180679b1d: add rsi, r8
    rsi = t437;

    // 0x180679b25: sub r8, rsi
    r8 = v10802;

    // 0x180679b28: lea r10, [r8 + r9]
    r10 = t438;

    // 0x180679b2c: imul r10, qword ptr [rbp - 0x10]
    r10 = t439;

    // 0x180679b31: sub r8, r10
    r8 = t440;

    // 0x180679b3e: add r11, r8
    r11 = t441;

    // 0x180679b46: sub r8, r11
    r8 = v10838;

    // 0x180679b49: add r8, r9
    r8 = t442;

    // 0x180679b50: add rdi, rbx
    rdi = v10703;

    // 0x180679b53: add rdi, rax
    rdi = v10880;

    // 0x180679b56: add rdi, r14
    rdi = v10888;

    // 0x180679b59: add rdi, rcx
    rdi = t443;

    // 0x180679b5c: add rdi, rdx
    rdi = t444;

    // 0x180679b5f: add rdi, rsi
    rdi = v10912;

    // 0x180679b62: add rdi, r10
    rdi = t445;

    // 0x180679b65: add rdi, r11
    rdi = v10928;

    // 0x180679b68: add rdi, r8
    rdi = v10936;

    // 0x180679b75: add rax, rdi
    rax = t446;

    // 0x180679b78: add rax, qword ptr [rbp - 0x50]
    rax = t447;

    // 0x180679b83: pop rbp
    rbp = v2057;

    // 0x1803c802b: mov rsp, r12
    rsp = v10742;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9217;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8919;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9147;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9285;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9346;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9677;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9932;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10034;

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
    rax = v10497;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v11010;

    // 0x180198970: mov r8, rcx
    r8 = v11010;

    // 0x180198973: imul r8, rax
    r8 = t448;

    // 0x180198977: mov r14, r8
    r14 = v11148;

    // 0x18019897a: shr r14, 0x20
    r14 = t449;

    // 0x18019897e: mov rcx, r8
    rcx = v11148;

    // 0x180198981: shr rcx, 0x3c
    rcx = t450;

    // 0x180198985: shr r14, cl
    r14 = t451;

    // 0x180198988: mov rsi, rdx
    rsi = v11012;

    // 0x18019898b: xor r14, r8
    r14 = t452;

    // 0x18019898e: imul r14, rax
    r14 = t453;

    // 0x180198992: xor r14, rdi
    r14 = t454;

    // 0x18019899f: imul rax, r14
    rax = t455;

    // 0x1801989aa: neg rax
    rax = t456;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t457;

    // 0x1801989c6: neg rax
    rax = t458;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t459;

    // 0x1801989e2: neg rax
    rax = t460;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t461;

    // 0x180198a01: xor r8, rdi
    r8 = t462;

    // 0x180198a04: xor r8, rax
    r8 = t463;

    // 0x180198a11: imul rax, r14
    rax = t464;

    // 0x180198a1c: sub r9, rax
    r9 = t465;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t466;
    *(uint8_t*)0x7fff001fee4e = t467;
    *(uint8_t*)0x7fff001fee4d = t468;
    *(uint8_t*)0x7fff001fee4c = t469;
    *(uint8_t*)0x7fff001fee4b = t470;
    *(uint8_t*)0x7fff001fee4a = t471;
    *(uint8_t*)0x7fff001fee49 = t472;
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
    *(uint8_t*)0x7fff001fee7f = t473;
    *(uint8_t*)0x7fff001fee7e = t474;
    *(uint8_t*)0x7fff001fee7d = t475;
    *(uint8_t*)0x7fff001fee7c = t476;
    *(uint8_t*)0x7fff001fee7b = t477;
    *(uint8_t*)0x7fff001fee7a = t478;
    *(uint8_t*)0x7fff001fee79 = t479;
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
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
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
    *(uint8_t*)0x7fff001feebf = t487;
    *(uint8_t*)0x7fff001feebe = t488;
    *(uint8_t*)0x7fff001feebd = t489;
    *(uint8_t*)0x7fff001feebc = t490;
    *(uint8_t*)0x7fff001feebb = t491;
    *(uint8_t*)0x7fff001feeba = t492;
    *(uint8_t*)0x7fff001feeb9 = t493;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t494;
    *(uint8_t*)0x7fff001feec6 = t495;
    *(uint8_t*)0x7fff001feec5 = t496;
    *(uint8_t*)0x7fff001feec4 = t497;
    *(uint8_t*)0x7fff001feec3 = t498;
    *(uint8_t*)0x7fff001feec2 = t499;
    *(uint8_t*)0x7fff001feec1 = t500;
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
    *(uint8_t*)0x7fff001feee7 = t501;
    *(uint8_t*)0x7fff001feee6 = t502;
    *(uint8_t*)0x7fff001feee5 = t503;
    *(uint8_t*)0x7fff001feee4 = t504;
    *(uint8_t*)0x7fff001feee3 = t505;
    *(uint8_t*)0x7fff001feee2 = t506;
    *(uint8_t*)0x7fff001feee1 = t507;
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
    *(uint8_t*)0x7fff001feeff = t508;
    *(uint8_t*)0x7fff001feefe = t509;
    *(uint8_t*)0x7fff001feefd = t510;
    *(uint8_t*)0x7fff001feefc = t511;
    *(uint8_t*)0x7fff001feefb = t512;
    *(uint8_t*)0x7fff001feefa = t513;
    *(uint8_t*)0x7fff001feef9 = t514;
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
    *(uint8_t*)0x7fff001fef0f = t515;
    *(uint8_t*)0x7fff001fef0e = t516;
    *(uint8_t*)0x7fff001fef0d = t517;
    *(uint8_t*)0x7fff001fef0c = t518;
    *(uint8_t*)0x7fff001fef0b = t519;
    *(uint8_t*)0x7fff001fef0a = t520;
    *(uint8_t*)0x7fff001fef09 = t521;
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
    *(uint8_t*)0x7fff001fef37 = t522;
    *(uint8_t*)0x7fff001fef36 = t523;
    *(uint8_t*)0x7fff001fef35 = t524;
    *(uint8_t*)0x7fff001fef34 = t525;
    *(uint8_t*)0x7fff001fef33 = t526;
    *(uint8_t*)0x7fff001fef32 = t527;
    *(uint8_t*)0x7fff001fef31 = t528;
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
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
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
    *(uint8_t*)0x7fff001fef7f = t536;
    *(uint8_t*)0x7fff001fef7e = t537;
    *(uint8_t*)0x7fff001fef7d = t538;
    *(uint8_t*)0x7fff001fef7c = t539;
    *(uint8_t*)0x7fff001fef7b = t540;
    *(uint8_t*)0x7fff001fef7a = t541;
    *(uint8_t*)0x7fff001fef79 = t542;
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
    *(uint8_t*)0x7fff001fefbf = t543;
    *(uint8_t*)0x7fff001fefbe = t544;
    *(uint8_t*)0x7fff001fefbd = t545;
    *(uint8_t*)0x7fff001fefbc = t546;
    *(uint8_t*)0x7fff001fefbb = t547;
    *(uint8_t*)0x7fff001fefba = t548;
    *(uint8_t*)0x7fff001fefb9 = t549;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x1803a149b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808f2e3c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808f2e4d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18067820e: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18067822c: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v2796;

    // 0x180678247: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8e75b125f0f9d604;

    // 0x18067824d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2828;

    // 0x1806782cf: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v2962;

    // 0x1806782e6: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2889;

    // 0x18067830b: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x60;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x4;
    *(uint64_t*)0x7fff001fec60 = v2794;

    // 0x180678327: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x11;
    *(uint8_t*)0x7fff001fedc6 = 0x9a;
    *(uint8_t*)0x7fff001fedc5 = 0x47;
    *(uint8_t*)0x7fff001fedc4 = 0x2b;
    *(uint8_t*)0x7fff001fedc3 = 0x85;
    *(uint8_t*)0x7fff001fedc2 = 0xb2;
    *(uint8_t*)0x7fff001fedc1 = 0x7b;
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x18067832e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x18067833c: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t550;
    *(uint8_t*)0x7fff001feca6 = t551;
    *(uint8_t*)0x7fff001feca5 = t552;
    *(uint8_t*)0x7fff001feca4 = t553;
    *(uint8_t*)0x7fff001feca3 = t554;
    *(uint8_t*)0x7fff001feca2 = t555;
    *(uint8_t*)0x7fff001feca1 = t556;
    *(uint64_t*)0x7fff001feca0 = v3102;

    // 0x18067834d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2958;

    // 0x18067835e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3147;

    // 0x1806783d7: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3280;

    // 0x1806783ff: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3302;

    // 0x18067841a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe3;
    *(uint8_t*)0x7fff001fed36 = 0xe4;
    *(uint8_t*)0x7fff001fed35 = 0x40;
    *(uint8_t*)0x7fff001fed34 = 0xaa;
    *(uint8_t*)0x7fff001fed33 = 0x4d;
    *(uint8_t*)0x7fff001fed32 = 0x33;
    *(uint8_t*)0x7fff001fed31 = 0x58;
    *(uint64_t*)0x7fff001fed30 = v3380;

    // 0x180678425: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t557;
    *(uint8_t*)0x7fff001fed4e = t558;
    *(uint8_t*)0x7fff001fed4d = t559;
    *(uint8_t*)0x7fff001fed4c = t560;
    *(uint8_t*)0x7fff001fed4b = t561;
    *(uint8_t*)0x7fff001fed4a = t562;
    *(uint8_t*)0x7fff001fed49 = t563;
    *(uint64_t*)0x7fff001fed48 = v3393;

    // 0x180678430: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t564;
    *(uint8_t*)0x7fff001fee06 = t565;
    *(uint8_t*)0x7fff001fee05 = t566;
    *(uint8_t*)0x7fff001fee04 = t567;
    *(uint8_t*)0x7fff001fee03 = t568;
    *(uint8_t*)0x7fff001fee02 = t569;
    *(uint8_t*)0x7fff001fee01 = t570;
    *(uint64_t*)0x7fff001fee00 = v3406;

    // 0x180678438: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x7f;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0xb6;
    *(uint64_t*)0x7fff001fec48 = v3419;

    // 0x180678443: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t571;
    *(uint8_t*)0x7fff001fed8e = t572;
    *(uint8_t*)0x7fff001fed8d = t573;
    *(uint8_t*)0x7fff001fed8c = t574;
    *(uint8_t*)0x7fff001fed8b = t575;
    *(uint8_t*)0x7fff001fed8a = t576;
    *(uint8_t*)0x7fff001fed89 = t577;
    *(uint64_t*)0x7fff001fed88 = v3432;

    // 0x180678451: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t578;
    *(uint8_t*)0x7fff001fec9e = t579;
    *(uint8_t*)0x7fff001fec9d = t580;
    *(uint8_t*)0x7fff001fec9c = t581;
    *(uint8_t*)0x7fff001fec9b = t582;
    *(uint8_t*)0x7fff001fec9a = t583;
    *(uint8_t*)0x7fff001fec99 = t584;
    *(uint64_t*)0x7fff001fec98 = v3445;

    // 0x18067845f: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t585;
    *(uint8_t*)0x7fff001fec96 = t586;
    *(uint8_t*)0x7fff001fec95 = t587;
    *(uint8_t*)0x7fff001fec94 = t588;
    *(uint8_t*)0x7fff001fec93 = t589;
    *(uint8_t*)0x7fff001fec92 = t590;
    *(uint8_t*)0x7fff001fec91 = t591;
    *(uint64_t*)0x7fff001fec90 = v3458;

    // 0x18067846d: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t592;
    *(uint8_t*)0x7fff001fec8e = t593;
    *(uint8_t*)0x7fff001fec8d = t594;
    *(uint8_t*)0x7fff001fec8c = t595;
    *(uint8_t*)0x7fff001fec8b = t596;
    *(uint8_t*)0x7fff001fec8a = t597;
    *(uint8_t*)0x7fff001fec89 = t598;
    *(uint64_t*)0x7fff001fec88 = v3471;

    // 0x18067847b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t599;
    *(uint8_t*)0x7fff001fec7e = t600;
    *(uint8_t*)0x7fff001fec7d = t601;
    *(uint8_t*)0x7fff001fec7c = t602;
    *(uint8_t*)0x7fff001fec7b = t603;
    *(uint8_t*)0x7fff001fec7a = t604;
    *(uint8_t*)0x7fff001fec79 = t605;
    *(uint64_t*)0x7fff001fec78 = v3484;

    // 0x180678489: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t606;
    *(uint8_t*)0x7fff001feda6 = t607;
    *(uint8_t*)0x7fff001feda5 = t608;
    *(uint8_t*)0x7fff001feda4 = t609;
    *(uint8_t*)0x7fff001feda3 = t610;
    *(uint8_t*)0x7fff001feda2 = t611;
    *(uint8_t*)0x7fff001feda1 = t612;
    *(uint64_t*)0x7fff001feda0 = v3497;

    // 0x1806784cd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t613;
    *(uint8_t*)0x7fff001fed76 = t614;
    *(uint8_t*)0x7fff001fed75 = t615;
    *(uint8_t*)0x7fff001fed74 = t616;
    *(uint8_t*)0x7fff001fed73 = t617;
    *(uint8_t*)0x7fff001fed72 = t618;
    *(uint8_t*)0x7fff001fed71 = t619;
    *(uint64_t*)0x7fff001fed70 = v3550;

    // 0x1806784e9: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3514;

    // 0x1806784f6: cmp rcx, rax
    *(bytes<0>*)<sym> = t620;

    // 0x1806784f9: mov eax, r9d
    *(bytes<0>*)<sym> = t621;

    // 0x1806784ff: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t622;
    *(uint8_t*)0x7fff001fed6e = t623;
    *(uint8_t*)0x7fff001fed6d = t624;
    *(uint8_t*)0x7fff001fed6c = t625;
    *(uint8_t*)0x7fff001fed6b = t626;
    *(uint8_t*)0x7fff001fed6a = t627;
    *(uint8_t*)0x7fff001fed69 = t628;
    *(uint64_t*)0x7fff001fed68 = v3535;

    // 0x180678506: adc eax, 0
    *(bytes<0>*)<sym> = t629;

    // 0x180678509: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18067850d: adc eax, -1
    *(bytes<0>*)<sym> = t630;

    // 0x18067851a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x18067851f: adc edi, 0
    *(bytes<0>*)<sym> = t632;

    // 0x180678522: shr edi, 0x19
    *(bytes<0>*)<sym> = t633;

    // 0x180678525: and edi, 1
    *(bytes<0>*)<sym> = t634;

    // 0x18067853a: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = t635;
    *(uint8_t*)0x7fff001fec56 = t636;
    *(uint8_t*)0x7fff001fec55 = t637;
    *(uint8_t*)0x7fff001fec54 = t638;
    *(uint8_t*)0x7fff001fec53 = t639;
    *(uint8_t*)0x7fff001fec52 = t640;
    *(uint8_t*)0x7fff001fec51 = t641;
    *(uint64_t*)0x7fff001fec50 = v3756;

    // 0x180678541: cmp r9, rsi
    *(bytes<0>*)<sym> = t642;

    // 0x180678544: adc r8d, 0
    *(bytes<0>*)<sym> = t643;

    // 0x180678548: cmp rsi, 1
    *(bytes<0>*)<sym> = t644;

    // 0x18067854c: adc r8d, -1
    *(bytes<0>*)<sym> = t645;

    // 0x180678550: sub r8d, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x180678553: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = t647;
    *(uint8_t*)0x7fff001fec5e = t648;
    *(uint8_t*)0x7fff001fec5d = t649;
    *(uint8_t*)0x7fff001fec5c = t650;
    *(uint8_t*)0x7fff001fec5b = t651;
    *(uint8_t*)0x7fff001fec5a = t652;
    *(uint8_t*)0x7fff001fec59 = t653;
    *(uint64_t*)0x7fff001fec58 = v3809;

    // 0x18067855d: shr esi, 0x19
    *(bytes<0>*)<sym> = t654;

    // 0x180678560: and esi, 1
    *(bytes<0>*)<sym> = t655;

    // 0x180678662: movzx eax, sil
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x180678666: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t658;
    *(uint8_t*)0x7fff001fedae = t659;
    *(uint8_t*)0x7fff001fedad = t660;
    *(uint8_t*)0x7fff001fedac = t661;
    *(uint8_t*)0x7fff001fedab = t662;
    *(uint8_t*)0x7fff001fedaa = t663;
    *(uint8_t*)0x7fff001feda9 = t664;
    *(uint64_t*)0x7fff001feda8 = v4167;

    // 0x180678677: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t665;
    *(uint8_t*)0x7fff001fed3e = t666;
    *(uint8_t*)0x7fff001fed3d = t667;
    *(uint8_t*)0x7fff001fed3c = t668;
    *(uint8_t*)0x7fff001fed3b = t669;
    *(uint8_t*)0x7fff001fed3a = t670;
    *(uint8_t*)0x7fff001fed39 = t671;
    *(uint64_t*)0x7fff001fed38 = v4180;

    // 0x180678685: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = v1039;
    *(uint8_t*)0x7fff001fedce = v1037;
    *(uint8_t*)0x7fff001fedcd = v1035;
    *(uint8_t*)0x7fff001fedcc = v1033;
    *(uint8_t*)0x7fff001fedcb = v1031;
    *(uint8_t*)0x7fff001fedca = v1029;
    *(uint8_t*)0x7fff001fedc9 = v1027;
    *(uint64_t*)0x7fff001fedc8 = v3587;

    // 0x1806786b1: cmp rdx, r13
    *(bytes<0>*)<sym> = t672;

    // 0x1806786bb: mov eax, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x1806786be: adc eax, 0
    *(bytes<0>*)<sym> = t674;

    // 0x18067873c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4424;

    // 0x180678746: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4442;

    // 0x18067878b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4524;

    // 0x180678795: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4542;

    // 0x1806787a9: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4245;

    // 0x1806787e5: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4637;

    // 0x18067882a: cmp rax, r13
    *(bytes<0>*)<sym> = t675;

    // 0x18067882d: mov r13d, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x180678830: adc r13d, 0
    *(bytes<0>*)<sym> = t676;

    // 0x180678837: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4742;

    // 0x1806788c5: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4920;

    // 0x18067890d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5007;

    // 0x180678955: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb60a556e0343225f;

    // 0x180678966: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5110;

    // 0x180678970: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5123;

    // 0x1806789df: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5260;

    // 0x180678a19: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5330;

    // 0x180678a73: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5446;

    // 0x180678abb: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5533;

    // 0x180678b01: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf80029cb294fd9ca;

    // 0x180678b08: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5628;

    // 0x180678b28: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5673;

    // 0x180678b8e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x8f;
    *(uint8_t*)0x7fff001fecae = 0x5f;
    *(uint8_t*)0x7fff001fecad = 0xa;
    *(uint8_t*)0x7fff001fecac = 0xab;
    *(uint8_t*)0x7fff001fecab = 0x6c;
    *(uint8_t*)0x7fff001fecaa = 0x4e;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v5811;

    // 0x180678b9b: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5421;

    // 0x180678c64: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6054;

    // 0x180678c8e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t677;
    *(uint8_t*)0x7fff001fecf6 = t678;
    *(uint8_t*)0x7fff001fecf5 = t679;
    *(uint8_t*)0x7fff001fecf4 = t680;
    *(uint8_t*)0x7fff001fecf3 = t681;
    *(uint8_t*)0x7fff001fecf2 = t682;
    *(uint8_t*)0x7fff001fecf1 = t683;
    *(uint64_t*)0x7fff001fecf0 = v6100;

    // 0x180678cd6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t684;
    *(uint8_t*)0x7fff001fecfe = t685;
    *(uint8_t*)0x7fff001fecfd = t686;
    *(uint8_t*)0x7fff001fecfc = t687;
    *(uint8_t*)0x7fff001fecfb = t688;
    *(uint8_t*)0x7fff001fecfa = t689;
    *(uint8_t*)0x7fff001fecf9 = t690;
    *(uint64_t*)0x7fff001fecf8 = v6187;

    // 0x180678d05: and eax, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x180678d0a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t692;
    *(uint8_t*)0x7fff001fee26 = t693;
    *(uint8_t*)0x7fff001fee25 = t694;
    *(uint8_t*)0x7fff001fee24 = t695;
    *(uint8_t*)0x7fff001fee23 = t696;
    *(uint8_t*)0x7fff001fee22 = t697;
    *(uint8_t*)0x7fff001fee21 = t698;
    *(uint64_t*)0x7fff001fee20 = v6248;

    // 0x180678d65: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x19;
    *(uint8_t*)0x7fff001fedb6 = 0x3c;
    *(uint8_t*)0x7fff001fedb5 = 0x70;
    *(uint8_t*)0x7fff001fedb4 = 0x2e;
    *(uint8_t*)0x7fff001fedb3 = 0x79;
    *(uint8_t*)0x7fff001fedb2 = 0x35;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v6369;

    // 0x180678d6c: and eax, r11d
    *(bytes<0>*)<sym> = t699;

    // 0x180678d6f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t700;
    *(uint8_t*)0x7fff001fee0e = t701;
    *(uint8_t*)0x7fff001fee0d = t702;
    *(uint8_t*)0x7fff001fee0c = t703;
    *(uint8_t*)0x7fff001fee0b = t704;
    *(uint8_t*)0x7fff001fee0a = t705;
    *(uint8_t*)0x7fff001fee09 = t706;
    *(uint64_t*)0x7fff001fee08 = v6390;

    // 0x180678d80: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6286;

    // 0x180678e88: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6c12de4fef9e19b0;

    // 0x180678eba: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6787;

    // 0x180678ed1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t707;
    *(uint8_t*)0x7fff001fedee = t708;
    *(uint8_t*)0x7fff001feded = t709;
    *(uint8_t*)0x7fff001fedec = t710;
    *(uint8_t*)0x7fff001fedeb = t711;
    *(uint8_t*)0x7fff001fedea = t712;
    *(uint8_t*)0x7fff001fede9 = t713;
    *(uint64_t*)0x7fff001fede8 = v6408;

    // 0x180678ed8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t714;
    *(uint8_t*)0x7fff001fedf6 = t715;
    *(uint8_t*)0x7fff001fedf5 = t716;
    *(uint8_t*)0x7fff001fedf4 = t717;
    *(uint8_t*)0x7fff001fedf3 = t718;
    *(uint8_t*)0x7fff001fedf2 = t719;
    *(uint8_t*)0x7fff001fedf1 = t720;
    *(uint64_t*)0x7fff001fedf0 = v6648;

    // 0x180678efa: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6903;

    // 0x180679005: and esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t721;

    // 0x180679008: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t722;
    *(uint8_t*)0x7fff001fee26 = t723;
    *(uint8_t*)0x7fff001fee25 = t724;
    *(uint8_t*)0x7fff001fee24 = t725;
    *(uint8_t*)0x7fff001fee23 = t726;
    *(uint8_t*)0x7fff001fee22 = t727;
    *(uint8_t*)0x7fff001fee21 = t728;
    *(uint64_t*)0x7fff001fee20 = v7226;

    // 0x18067901e: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6926;

    // 0x18067902d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t729;
    *(uint8_t*)0x7fff001fed16 = t730;
    *(uint8_t*)0x7fff001fed15 = t731;
    *(uint8_t*)0x7fff001fed14 = t732;
    *(uint8_t*)0x7fff001fed13 = t733;
    *(uint8_t*)0x7fff001fed12 = t734;
    *(uint8_t*)0x7fff001fed11 = t735;
    *(uint64_t*)0x7fff001fed10 = v7274;

    // 0x180679059: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7333;

    // 0x180679061: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7346;

    // 0x180679079: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7372;

    // 0x1806790ac: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t736;
    *(uint8_t*)0x7fff001fece6 = t737;
    *(uint8_t*)0x7fff001fece5 = t738;
    *(uint8_t*)0x7fff001fece4 = t739;
    *(uint8_t*)0x7fff001fece3 = t740;
    *(uint8_t*)0x7fff001fece2 = t741;
    *(uint8_t*)0x7fff001fece1 = t742;
    *(uint64_t*)0x7fff001fece0 = v7443;

    // 0x1806790f1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x44ac6dd10f0c385e;

    // 0x180679209: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7852;

    // 0x1806792bb: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v7925;

    // 0x1806792c6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t743;
    *(uint8_t*)0x7fff001fede6 = t744;
    *(uint8_t*)0x7fff001fede5 = t745;
    *(uint8_t*)0x7fff001fede4 = t746;
    *(uint8_t*)0x7fff001fede3 = t747;
    *(uint8_t*)0x7fff001fede2 = t748;
    *(uint8_t*)0x7fff001fede1 = t749;
    *(uint64_t*)0x7fff001fede0 = v8137;

    // 0x1806792d8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8172;

    // 0x18067936b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t750;
    *(uint8_t*)0x7fff001fedbe = t751;
    *(uint8_t*)0x7fff001fedbd = t752;
    *(uint8_t*)0x7fff001fedbc = t753;
    *(uint8_t*)0x7fff001fedbb = t754;
    *(uint8_t*)0x7fff001fedba = t755;
    *(uint8_t*)0x7fff001fedb9 = t756;
    *(uint64_t*)0x7fff001fedb8 = v8342;

    // 0x1806793a7: and ebx, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x1806793cf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t758;
    *(uint8_t*)0x7fff001fed86 = t759;
    *(uint8_t*)0x7fff001fed85 = t760;
    *(uint8_t*)0x7fff001fed84 = t761;
    *(uint8_t*)0x7fff001fed83 = t762;
    *(uint8_t*)0x7fff001fed82 = t763;
    *(uint8_t*)0x7fff001fed81 = t764;
    *(uint64_t*)0x7fff001fed80 = v8461;

    // 0x1806793dd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t765;
    *(uint8_t*)0x7fff001fee06 = t766;
    *(uint8_t*)0x7fff001fee05 = t767;
    *(uint8_t*)0x7fff001fee04 = t768;
    *(uint8_t*)0x7fff001fee03 = t769;
    *(uint8_t*)0x7fff001fee02 = t770;
    *(uint8_t*)0x7fff001fee01 = t771;
    *(uint64_t*)0x7fff001fee00 = v8483;

    // 0x18067942f: cmp rdi, r11
    *(bytes<0>*)<sym> = t772;

    // 0x180679432: adc r12d, r15d
    *(bytes<0>*)<sym> = t773;

    // 0x180679438: cmp rdi, rdx
    *(bytes<0>*)<sym> = t774;

    // 0x18067943b: sbb r12d, ebx
    *(bytes<0>*)<sym> = t775;

    // 0x180679445: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t776;
    *(uint8_t*)0x7fff001fed96 = t777;
    *(uint8_t*)0x7fff001fed95 = t778;
    *(uint8_t*)0x7fff001fed94 = t779;
    *(uint8_t*)0x7fff001fed93 = t780;
    *(uint8_t*)0x7fff001fed92 = t781;
    *(uint8_t*)0x7fff001fed91 = t782;
    *(uint64_t*)0x7fff001fed90 = v8620;

    // 0x180679488: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x82;
    *(uint8_t*)0x7fff001fed8e = 0x29;
    *(uint8_t*)0x7fff001fed8d = 0x19;
    *(uint8_t*)0x7fff001fed8c = 0x99;
    *(uint8_t*)0x7fff001fed8b = 0x4d;
    *(uint8_t*)0x7fff001fed8a = 0x79;
    *(uint8_t*)0x7fff001fed89 = 0x41;
    *(uint64_t*)0x7fff001fed88 = v8690;

    // 0x180679497: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8711;

    // 0x1806794e8: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8856;

    // 0x1806794ff: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8672;

    // 0x180679520: cmp rdx, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t783;

    // 0x18067952e: adc r9d, 0
    *(bytes<0>*)<sym> = t784;

    // 0x1806795eb: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t785;
    *(uint8_t*)0x7fff001fee46 = t786;
    *(uint8_t*)0x7fff001fee45 = t787;
    *(uint8_t*)0x7fff001fee44 = t788;
    *(uint8_t*)0x7fff001fee43 = t789;
    *(uint8_t*)0x7fff001fee42 = t790;
    *(uint8_t*)0x7fff001fee41 = t791;
    *(uint64_t*)0x7fff001fee40 = v9204;

    // 0x1806795f3: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t792;
    *(uint8_t*)0x7fff001fee7e = t793;
    *(uint8_t*)0x7fff001fee7d = t794;
    *(uint8_t*)0x7fff001fee7c = t795;
    *(uint8_t*)0x7fff001fee7b = t796;
    *(uint8_t*)0x7fff001fee7a = t797;
    *(uint8_t*)0x7fff001fee79 = t798;
    *(uint64_t*)0x7fff001fee78 = v9217;

    // 0x1806795f8: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t799;
    *(uint8_t*)0x7fff001feebe = t800;
    *(uint8_t*)0x7fff001feebd = t801;
    *(uint8_t*)0x7fff001feebc = t802;
    *(uint8_t*)0x7fff001feebb = t803;
    *(uint8_t*)0x7fff001feeba = t804;
    *(uint8_t*)0x7fff001feeb9 = t805;
    *(uint64_t*)0x7fff001feeb8 = v8919;

    // 0x1806795fd: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t806;
    *(uint8_t*)0x7fff001feec6 = t807;
    *(uint8_t*)0x7fff001feec5 = t808;
    *(uint8_t*)0x7fff001feec4 = t809;
    *(uint8_t*)0x7fff001feec3 = t810;
    *(uint8_t*)0x7fff001feec2 = t811;
    *(uint8_t*)0x7fff001feec1 = t812;
    *(uint64_t*)0x7fff001feec0 = v9147;

    // 0x18067960d: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t813;

    // 0x180679624: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = v1039;
    *(uint8_t*)0x7fff001feefe = v1037;
    *(uint8_t*)0x7fff001feefd = v1035;
    *(uint8_t*)0x7fff001feefc = v1033;
    *(uint8_t*)0x7fff001feefb = v1031;
    *(uint8_t*)0x7fff001feefa = v1029;
    *(uint8_t*)0x7fff001feef9 = v1027;
    *(uint64_t*)0x7fff001feef8 = v9285;

    // 0x180679666: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t814;
    *(uint8_t*)0x7fff001fef0e = t815;
    *(uint8_t*)0x7fff001fef0d = t816;
    *(uint8_t*)0x7fff001fef0c = t817;
    *(uint8_t*)0x7fff001fef0b = t818;
    *(uint8_t*)0x7fff001fef0a = t819;
    *(uint8_t*)0x7fff001fef09 = t820;
    *(uint64_t*)0x7fff001fef08 = v9346;

    // 0x1806796bf: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9426;

    // 0x180679781: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t821;
    *(uint8_t*)0x7fff001fef36 = t822;
    *(uint8_t*)0x7fff001fef35 = t823;
    *(uint8_t*)0x7fff001fef34 = t824;
    *(uint8_t*)0x7fff001fef33 = t825;
    *(uint8_t*)0x7fff001fef32 = t826;
    *(uint8_t*)0x7fff001fef31 = t827;
    *(uint64_t*)0x7fff001fef30 = v9677;

    // 0x180679805: cmp rcx, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t828;

    // 0x18067980c: adc edx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t829;

    // 0x18067984c: mov qword ptr [rdi + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9932;

    // 0x180679853: or r15d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t830;

    // 0x18067985c: movzx ecx, cl
    *(bytes<0>*)<sym> = t831;
    *(bytes<0>*)<sym> = t832;

    // 0x18067985f: or ecx, r15d
    *(bytes<0>*)<sym> = t833;

    // 0x180679862: and ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t834;

    // 0x18067988f: mov qword ptr [rdi + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t835;
    *(uint8_t*)0x7fff001fef66 = t836;
    *(uint8_t*)0x7fff001fef65 = t837;
    *(uint8_t*)0x7fff001fef64 = t838;
    *(uint8_t*)0x7fff001fef63 = t839;
    *(uint8_t*)0x7fff001fef62 = t840;
    *(uint8_t*)0x7fff001fef61 = t841;
    *(uint64_t*)0x7fff001fef60 = v10034;

    // 0x1806799fe: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t842;
    *(uint8_t*)0x7fff001fefb6 = t843;
    *(uint8_t*)0x7fff001fefb5 = t844;
    *(uint8_t*)0x7fff001fefb4 = t845;
    *(uint8_t*)0x7fff001fefb3 = t846;
    *(uint8_t*)0x7fff001fefb2 = t847;
    *(uint8_t*)0x7fff001fefb1 = t848;
    *(uint64_t*)0x7fff001fefb0 = v10497;

    // 0x180679a94: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t849;
    *(uint8_t*)0x7fff001fefde = t850;
    *(uint8_t*)0x7fff001fefdd = t851;
    *(uint8_t*)0x7fff001fefdc = t852;
    *(uint8_t*)0x7fff001fefdb = t853;
    *(uint8_t*)0x7fff001fefda = t854;
    *(uint8_t*)0x7fff001fefd9 = t855;
    *(uint64_t*)0x7fff001fefd8 = v10670;

    // 0x180679acb: mov qword ptr [rsi + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10723;

    // 0x1803c802e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8033;

    // 0x1803c803b: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x1803c8040;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t856;
    *(uint8_t*)0x7fff001feff6 = t857;
    *(uint8_t*)0x7fff001feff5 = t858;
    *(uint8_t*)0x7fff001feff4 = t859;
    *(uint8_t*)0x7fff001feff3 = t860;
    *(uint8_t*)0x7fff001feff2 = t861;
    *(uint8_t*)0x7fff001feff1 = t862;
    *(uint64_t*)0x7fff001feff0 = v11018;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = v1039;
    *(uint8_t*)0x7fff001fefee = v1037;
    *(uint8_t*)0x7fff001fefed = v1035;
    *(uint8_t*)0x7fff001fefec = v1033;
    *(uint8_t*)0x7fff001fefeb = v1031;
    *(uint8_t*)0x7fff001fefea = v1029;
    *(uint8_t*)0x7fff001fefe9 = v1027;
    *(uint64_t*)0x7fff001fefe8 = v11022;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t863;
    *(uint8_t*)0x7fff001fefe6 = t864;
    *(uint8_t*)0x7fff001fefe5 = t865;
    *(uint8_t*)0x7fff001fefe4 = t866;
    *(uint8_t*)0x7fff001fefe3 = t867;
    *(uint8_t*)0x7fff001fefe2 = t868;
    *(uint8_t*)0x7fff001fefe1 = t869;
    *(uint64_t*)0x7fff001fefe0 = v11038;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t870;
    *(uint8_t*)0x7fff001fefde = t871;
    *(uint8_t*)0x7fff001fefdd = t872;
    *(uint8_t*)0x7fff001fefdc = t873;
    *(uint8_t*)0x7fff001fefdb = t874;
    *(uint8_t*)0x7fff001fefda = t875;
    *(uint8_t*)0x7fff001fefd9 = t876;
    *(uint64_t*)0x7fff001fefd8 = v10996;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t877;
    *(uint8_t*)0x7fff001fefd6 = t878;
    *(uint8_t*)0x7fff001fefd5 = t879;
    *(uint8_t*)0x7fff001fefd4 = t880;
    *(uint8_t*)0x7fff001fefd3 = t881;
    *(uint8_t*)0x7fff001fefd2 = t882;
    *(uint8_t*)0x7fff001fefd1 = t883;
    *(uint64_t*)0x7fff001fefd0 = v11030;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x50ab8a1ddaf6fd8e: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t884;
    *(uint8_t*)0x2f965d4f2641098 = t884;

    // 0x50ab8a1ddaf6fd90: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t885;
    *(uint8_t*)0x2f965d4f2641098 = t885;

    // 0x50ab8a1ddaf6fd92: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t886;
    *(uint8_t*)0x2f965d4f2641098 = t886;

    // 0x50ab8a1ddaf6fd94: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t887;
    *(uint8_t*)0x2f965d4f2641098 = t887;

    // 0x50ab8a1ddaf6fd96: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t888;
    *(uint8_t*)0x2f965d4f2641098 = t888;

    // 0x50ab8a1ddaf6fd98: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t889;
    *(uint8_t*)0x2f965d4f2641098 = t889;

    // 0x50ab8a1ddaf6fd9a: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t890;
    *(uint8_t*)0x2f965d4f2641098 = t890;

    // 0x50ab8a1ddaf6fd9c: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t891;
    *(uint8_t*)0x2f965d4f2641098 = t891;

    // 0x50ab8a1ddaf6fd9e: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t892;
    *(uint8_t*)0x2f965d4f2641098 = t892;

    // 0x50ab8a1ddaf6fda0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t893;
    *(uint8_t*)0x2f965d4f2641098 = t893;

    // 0x50ab8a1ddaf6fda2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t894;
    *(uint8_t*)0x2f965d4f2641098 = t894;

    // 0x50ab8a1ddaf6fda4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t895;
    *(uint8_t*)0x2f965d4f2641098 = t895;

    // 0x50ab8a1ddaf6fda6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t896;
    *(uint8_t*)0x2f965d4f2641098 = t896;

    // 0x50ab8a1ddaf6fda8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t897;
    *(uint8_t*)0x2f965d4f2641098 = t897;

    // 0x50ab8a1ddaf6fdaa: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t898;
    *(uint8_t*)0x2f965d4f2641098 = t898;

    // 0x50ab8a1ddaf6fdac: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t899;
    *(uint8_t*)0x2f965d4f2641098 = t899;

    // 0x50ab8a1ddaf6fdae: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t900;
    *(uint8_t*)0x2f965d4f2641098 = t900;

    // 0x50ab8a1ddaf6fdb0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t901;
    *(uint8_t*)0x2f965d4f2641098 = t901;

    // 0x50ab8a1ddaf6fdb2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t902;
    *(uint8_t*)0x2f965d4f2641098 = t902;

    // 0x50ab8a1ddaf6fdb4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t903;
    *(uint8_t*)0x2f965d4f2641098 = t903;

    // 0x50ab8a1ddaf6fdb6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t904;
    *(uint8_t*)0x2f965d4f2641098 = t904;

    // 0x50ab8a1ddaf6fdb8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t905;
    *(uint8_t*)0x2f965d4f2641098 = t905;

    // 0x50ab8a1ddaf6fdba: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t906;
    *(uint8_t*)0x2f965d4f2641098 = t906;

    // 0x50ab8a1ddaf6fdbc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t907;
    *(uint8_t*)0x2f965d4f2641098 = t907;

    // 0x50ab8a1ddaf6fdbe: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t908;
    *(uint8_t*)0x2f965d4f2641098 = t908;

    // 0x50ab8a1ddaf6fdc0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t909;
    *(uint8_t*)0x2f965d4f2641098 = t909;

    // 0x50ab8a1ddaf6fdc2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t910;
    *(uint8_t*)0x2f965d4f2641098 = t910;

    // 0x50ab8a1ddaf6fdc4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t911;
    *(uint8_t*)0x2f965d4f2641098 = t911;

    // 0x50ab8a1ddaf6fdc6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t912;
    *(uint8_t*)0x2f965d4f2641098 = t912;

    // 0x50ab8a1ddaf6fdc8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t913;
    *(uint8_t*)0x2f965d4f2641098 = t913;

    // 0x50ab8a1ddaf6fdca: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t914;
    *(uint8_t*)0x2f965d4f2641098 = t914;

    // 0x50ab8a1ddaf6fdcc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t915;
    *(uint8_t*)0x2f965d4f2641098 = t915;

    // 0x50ab8a1ddaf6fdce: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t916;
    *(uint8_t*)0x2f965d4f2641098 = t916;

    // 0x50ab8a1ddaf6fdd0: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t917;
    *(uint8_t*)0x2f965d4f2641098 = t917;

    // 0x50ab8a1ddaf6fdd2: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t918;
    *(uint8_t*)0x2f965d4f2641098 = t918;

    // 0x50ab8a1ddaf6fdd4: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t919;
    *(uint8_t*)0x2f965d4f2641098 = t919;

    // 0x50ab8a1ddaf6fdd6: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t920;
    *(uint8_t*)0x2f965d4f2641098 = t920;

    // 0x50ab8a1ddaf6fdd8: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t921;
    *(uint8_t*)0x2f965d4f2641098 = t921;

    // 0x50ab8a1ddaf6fdda: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t922;
    *(uint8_t*)0x2f965d4f2641098 = t922;

    // 0x50ab8a1ddaf6fddc: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t923;
    *(uint8_t*)0x2f965d4f2641098 = t923;

    // 0x50ab8a1ddaf6fdde: add byte ptr [rax], al
    *(uint8_t*)0x2f965d4f2641098 = t924;
    *(uint8_t*)0x2f965d4f2641098 = t924;
```
