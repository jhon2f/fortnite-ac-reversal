# Devirtualized pseudocode — chain bdll_1803a7aaf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a7aaf` |
| seed | `0xc85eef17ce5e5ddc` |
| insns_emulated | `4285` |
| expected_insns | `1918` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db68184f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1830 |
| raw mem_writes | 6505 |
| stmts after lifting | 3947 |
| constant-only writes before fold | 1810 |
| constant-only writes after fold  | 1810 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 1388 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681851
```

## CSE common sub-expressions

```
    t1 = (v2923 ^ v2921)
    t2 = (v2925 * v2921)
    t3 = (v2936 >> 0x3c)
    t4 = (v2945 >> 0x20)
    t5 = (v2947 >> (zext<64>(extract<7:0>(v2938)) & 0x3f))
    t6 = (v2954 ^ v2932)
    t7 = (v2969 * v2921)
    t8 = (v2984 ^ v2982)
    t9 = (v2988 * v2982)
   t10 = (v2999 >> 0x3c)
   t11 = (v3008 >> 0x20)
   t12 = (v3010 >> (zext<64>(extract<7:0>(v3001)) & 0x3f))
   t13 = (v3017 ^ v2995)
   t14 = (v3033 ^ v3031)
   t15 = (v3046 * v3031)
   t16 = (v3057 >> 0x3c)
   t17 = (v3066 >> 0x20)
   t18 = (v3068 >> (zext<64>(extract<7:0>(v3059)) & 0x3f))
   t19 = (v3024 * v2982)
   t20 = (v3075 ^ v3053)
   t21 = (v3086 * v3031)
   t22 = (v3099 ^ v3097)
   t23 = (v3101 * v3097)
   t24 = (v3112 >> 0x3c)
   t25 = (v3121 >> 0x20)
   t26 = (v3123 >> (zext<64>(extract<7:0>(v3114)) & 0x3f))
   t27 = (v3130 ^ v3108)
   t28 = (v3137 * v3097)
   t29 = (v3182 + v3169)
   t30 = (v3082 ^ v2980)
   t31 = (v3093 ^ v2980)
   t32 = (v3144 ^ v2980)
   t33 = concat(0x0, ((v3248 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3248 == 1) ? 0x1 : 0x0))
   t35 = (v3265 ^ v3212)
   t36 = concat(0x0, ((v3279 == 0) ? 0x1 : 0x0))
   t37 = (v3294 ^ v3205)
   t38 = concat(0x0, ((v3308 == 0) ? 0x1 : 0x0))
   t39 = (v3303 | v3274)
   t40 = concat(0x0, ((v3335 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3339)
   t42 = (v3358 * v3340)
   t43 = (v3360 + v2234)
   t44 = (v3571 - v3192)
   t45 = (v3573 - v3532)
   t46 = (v3589 + v3581)
   t47 = (v3532 + v3192)
   t48 = (v3612 + v3608)
   t49 = (v3643 - v3192)
   t50 = (v3666 - v3634)
   t51 = (v3718 + v3668)
   t52 = (v3914 - v3916)
   t53 = (v3634 + v3918)
   t54 = (v4034 - v3912)
   t55 = (v4052 + v4044)
   t56 = (v4105 - v4076)
   t57 = (v4076 + v4146)
   t58 = (v3645 - v4190)
   t59 = (v4256 + v4208)
   t60 = (v3918 + v4190)
   t61 = (v4786 - v4487)
   t62 = (v4802 + v4794)
   t63 = (v4826 - v4820)
   t64 = (v4842 + v4834)
   t65 = (v4854 + v4820)
   t66 = (v4862 + v4870)
   t67 = (v5716 ^ v5714)
   t68 = (v5718 * v5714)
   t69 = (v5729 >> 0x3c)
   t70 = (v5738 >> 0x20)
   t71 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t72 = (v5747 ^ v5725)
   t73 = (v5794 * v5714)
   t74 = (v5801 ^ v2980)
   t75 = (v5881 + v5845)
   t76 = (v5883 * v3340)
   t77 = (v5874 - v5891)
   t78 = (v5903 + v5895)
   t79 = (v5913 + v5891)
   t80 = (v6188 * v3446)
   t81 = (v6194 - v6196)
   t82 = (v6208 + v6196)
   t83 = (v6237 - v5917)
   t84 = (v6424 - v5917)
   t85 = (v6426 - v6420)
   t86 = (v6455 + v6434)
   t87 = (v5917 + v6469)
   t88 = (v6471 + v6473)
   t89 = (v6473 + v5917)
   t90 = (v6533 - v6483)
   t91 = (v6475 + v6712)
   t92 = (v6924 - v5917)
   t93 = (v6926 - v6420)
   t94 = (v6942 - v6712)
   t95 = (v6958 + v6950)
   t96 = (v6995 | v3250)
   t97 = (v7004 | v6997)
   t98 = (v7006 | v7022)
   t99 = (v7024 | v7015)
  t100 = (v7053 | v7060)
  t101 = (v7091 * v7071)
  t102 = (v7110 + v7093)
  t103 = (v7112 * v3407)
  t104 = (v7148 - v7150)
  t105 = (v7164 - v7150)
  t106 = (v7166 - v7160)
  t107 = (v7184 + v7160)
  t108 = (v7150 + v7188)
  t109 = -(v7188)
  t110 = (v7223 + v7204)
  t111 = (v7246 * v7097)
  t112 = (v7252 + v7248)
  t113 = -(v7268)
  t114 = (v7254 * v7282)
  t115 = (v7282 - v7268)
  t116 = (v7288 - v7278)
  t117 = (v7304 + v7278)
  t118 = (v7268 + v7308)
  t119 = -(v7308)
  t120 = (v7332 + v7316)
  t121 = (v7365 + v7369)
  t122 = (v7371 * v7373)
  t123 = (v7359 + v7375)
  t124 = (v7365 - v7375)
  t125 = (v7395 * v7369)
  t126 = (v7401 + v7387)
  t127 = (v7379 + v7411)
  t128 = (v7423 + v7425)
  t129 = (v7427 + v7387)
  t130 = (v6190 + v7387)
  t131 = (v7397 + v7387)
  t132 = (v7387 + v7467)
  t133 = (v7469 - v7411)
  t134 = (v7435 - v7411)
  t135 = (v7443 - v7411)
  t136 = (v7451 - v7411)
  t137 = (v7459 - v7411)
  t138 = (v7415 + v7517)
  t139 = (v7485 - v7517)
  t140 = (v7493 - v7517)
  t141 = (v7501 - v7517)
  t142 = (v7509 - v7517)
  t143 = (v7529 + v7561)
  t144 = (v7615 + v7639)
  t145 = (v7631 - v7639)
  t146 = (v7699 * v7701)
  t147 = (v7062 * v7701)
  t148 = (v7711 * v7707)
  t149 = (v7713 + v7703)
  t150 = (v7725 * v7701)
  t151 = (v7707 * v7697)
  t152 = (v7731 + v7727)
  t153 = (v7935 + v7939)
  t154 = (v7941 + v7954)
  t155 = (v7956 * v7373)
  t156 = (v7954 - v7968)
  t157 = (v7935 + v8020)
  t158 = (v7909 + v8028)
  t159 = (v8036 + v8013)
  t160 = (v8054 * v7939)
  t161 = (v8078 + v4190)
  t162 = (v8086 - v8072)
  t163 = (v8094 + v8102)
  t164 = (v8184 * v7981)
  t165 = (v8182 + v8192)
  t166 = (v8215 - v8196)
  t167 = (v8239 - v8231)
  t168 = (v8249 - v8231)
  t169 = (v8251 - v8261)
  t170 = (v8284 + v8276)
  t171 = (v8305 * v7981)
  t172 = (v8328 + v8307)
  t173 = (v8056 + v8028)
  t174 = (v8028 + v8350)
  t175 = (v8352 - v8313)
  t176 = (v8307 - v8338)
  t177 = (v8376 + v8368)
  t178 = (v8368 - v8386)
  t179 = (v8398 + v8390)
  t180 = (v8420 + v8412)
  t181 = (v8412 - v8430)
  t182 = (v8442 + v8434)
  t183 = (v8020 + v7941)
  t184 = (v8342 - v8512)
  t185 = (v8514 - v8364)
  t186 = (v8504 - v8512)
  t187 = (v8536 - v8364)
  t188 = (v8564 + v7918)
  t189 = (v8566 + v8512)
  t190 = (v8574 + v8364)
  t191 = (v8600 + v8598)
  t192 = (v8602 + v8560)
  t193 = (v8631 * v8633)
  t194 = (v8639 + v8635)
  t195 = (v8641 * v3485)
  t196 = (v8664 * v8633)
  t197 = (v8670 + v8666)
  t198 = (v8672 * v3169)
  t199 = (v8743 + v8261)
  t200 = (v8759 + v8751)
  t201 = (v8844 - v8842)
  t202 = (v8854 + v8846)
  t203 = (v8842 + v3394)
  t204 = (v8878 + v8876)
  t205 = (v8338 + v3375)
  t206 = (v8907 + v8386)
  t207 = (v8923 + v8430)
  t208 = (v8947 + v8939)
  t209 = (v8949 + v6974)
  t210 = (v9008 ^ v9006)
  t211 = concat(0x0, (((~(v9028) & ~(v9032)) == 1) ? 0x1 : 0x0))
  t212 = (v9059 - v9010)
  t213 = (v9069 + v9061)
  t214 = (v9071 * v9036)
  t215 = concat(0x0, (((~(v9108) & ~(v9112)) == 1) ? 0x1 : 0x0))
  t216 = (v9004 + v8680)
  t217 = (v9148 ^ v9006)
  t218 = (v9079 + v9010)
  t219 = (v9002 + v9157)
  t220 = (v9167 + v9150)
  t221 = (v9177 - v9165)
  t222 = (v9169 + v9179)
  t223 = (v9187 * v9116)
  t224 = concat(0x0, (((~(v9224) & ~(v9228)) == 1) ? 0x1 : 0x0))
  t225 = (v9243 ^ v9006)
  t226 = (v9245 - v9157)
  t227 = (v9252 - v9195)
  t228 = (v9268 + v9260)
  t229 = (v9195 + v9165)
  t230 = (v9270 * v9230)
  t231 = (v9294 ^ v9292)
  t232 = (v9296 * v9292)
  t233 = (v9307 >> 0x3c)
  t234 = (v9316 >> 0x20)
  t235 = (v9318 >> (zext<64>(extract<7:0>(v9309)) & 0x3f))
  t236 = (v9278 + v9288)
  t237 = (v9325 ^ v9303)
  t238 = (v9340 * v9292)
  t239 = (v9353 ^ v9351)
  t240 = (v9355 * v9351)
  t241 = (v9366 >> 0x3c)
  t242 = (v9375 >> 0x20)
  t243 = (v9377 >> (zext<64>(extract<7:0>(v9368)) & 0x3f))
  t244 = (v9384 ^ v9362)
  t245 = (v9391 * v9351)
  t246 = (v9398 ^ v9347)
  t247 = (v9409 ^ v9402)
  t248 = (v9420 ^ v9418)
  t249 = (v9422 * v9418)
  t250 = (v9433 >> 0x3c)
  t251 = (v9442 >> 0x20)
  t252 = (v9444 >> (zext<64>(extract<7:0>(v9435)) & 0x3f))
  t253 = (v9451 ^ v9429)
  t254 = (v9458 * v9418)
  t255 = (v9465 ^ v9347)
  t256 = (v9476 ^ v9469)
  t257 = (v9478 | v9411)
  t258 = concat(0x0, ((v9497 == 1) ? 0x1 : 0x0))
  t259 = (v9503 ^ v9501)
  t260 = (v9516 * v9501)
  t261 = (v9527 >> 0x3c)
  t262 = (v9536 >> 0x20)
  t263 = (v9538 >> (zext<64>(extract<7:0>(v9529)) & 0x3f))
  t264 = (v9545 ^ v9523)
  t265 = (v9552 * v9501)
  t266 = (v9559 ^ v9347)
  t267 = concat(0x0, ((v9578 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v9584)
  t269 = (v9603 * v9585)
  t270 = (v9605 + v2234)
  t271 = (v9751 ^ v9006)
  t272 = (v9051 - v9753)
  t273 = (v9768 + v9760)
  t274 = concat(0x0, ((v9087 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, (((v9087 == 1) ? 0x1 : 0x0) | (((~(v9224) & ~(v9228)) == 1) ? 0x1 : 0x0)))
  t276 = zext<?>(v9790)
  t277 = (v9770 * v9791)
  t278 = (v9753 + v9002)
  t279 = (v9797 + v9793)
  t280 = (v9826 ^ v9006)
  t281 = (v9828 + v9837)
  t282 = (v9853 + v9845)
  t283 = (v9863 ^ v9006)
  t284 = (v9865 + v9837)
  t285 = (v9855 * v9114)
  t286 = (v9835 + v9880)
  t287 = (v9872 - v9880)
  t288 = (v9911 + v9903)
  t289 = (v9932 ^ v9006)
  t290 = (v9941 - v9934)
  t291 = (v9951 + v9943)
  t292 = (v9961 + v9934)
  t293 = (v9953 * v9780)
  t294 = (v9286 ^ v9977)
  t295 = (v9979 * v9977)
  t296 = (v9990 >> 0x3c)
  t297 = (v9999 >> 0x20)
  t298 = (v10001 >> (zext<64>(extract<7:0>(v9992)) & 0x3f))
  t299 = (v9963 + v9971)
  t300 = (v10008 ^ v9986)
  t301 = (v10023 * v9977)
  t302 = (v10030 ^ v9347)
  t303 = (v10081 + v10034)
  t304 = (v10236 * v9654)
  t305 = (v9734 + v10238)
  t306 = (v10272 * v9975)
  t307 = (v10083 * v9585)
  t308 = zext<?>(v10295)
  t309 = concat(extract<63:8>(v10296), (extract<7:0>(v10293) ^ 0x1))
  t310 = zext<?>(v10309)
  t311 = zext<?>(v10314)
  t312 = (v10333 - v10289)
  t313 = (v10335 * v10315)
  t314 = (v10343 + v10289)
  t315 = (v10539 - v10531)
  t316 = (v10549 + v10541)
  t317 = zext<?>(v10758)
  t318 = concat(extract<63:8>(v10759), (extract<7:0>(v10293) & (((~(v9108) & ~(v9112)) == 1) ? 0x1 : 0x0)))
  t319 = (v10770 - v10571)
  t320 = zext<?>(v10781)
  t321 = (v10772 * v10782)
  t322 = concat(extract<63:8>(v10759), 0x0)
  t323 = (v11002 - v10571)
  t324 = (v11004 - v10795)
  t325 = (v11044 + v11036)
  t326 = zext<?>(v11269)
  t327 = concat(extract<63:8>(v11270), (extract<7:0>(v10293) & (((~(v9224) & ~(v9228)) == 1) ? 0x1 : 0x0)))
  t328 = (v11292 + v11012)
  t329 = (v11313 - v11294)
  t330 = zext<?>(v11324)
  t331 = (v11315 * v11325)
  t332 = (v11463 ^ v10293)
  t333 = (v11465 + v9129)
  t334 = (v11509 * v11495)
  t335 = (v11520 - v11516)
  t336 = (v11538 + v11530)
  t337 = concat(extract<63:8>(v11530), (extract<7:0>(v10293) ^ 0x1))
  t338 = concat(extract<63:8>(v11530), ((extract<7:0>(v10293) ^ 0x1) | ((v9087 == 1) ? 0x1 : 0x0)))
  t339 = zext<?>(v11567)
  t340 = zext<?>(v11570)
  t341 = (v11540 * v11587)
  t342 = (v11587 | v11507)
  t343 = (v11611 | v11580)
  t344 = (v11495 - v11516)
  t345 = (v11647 - v11589)
  t346 = (v11655 * v11640)
  t347 = (v11640 | v11571)
  t348 = (v11699 * v9585)
  t349 = (v11783 + v11701)
  t350 = (v11785 * v11507)
  t351 = (v11701 - v11793)
  t352 = (v11805 + v11797)
  t353 = (v11838 + v11830)
  t354 = (v11840 * v10782)
  t355 = (v11874 - v10571)
  t356 = (v11881 - v10795)
  t357 = (v11897 - v11905)
  t358 = (v11915 + v11907)
  t359 = (v11925 + v9628)
  t360 = (v11927 + v11905)
  t361 = (v11935 + v11947)
  t362 = (v11976 * v11507)
  t363 = (v11982 + v11978)
  t364 = (v11984 + v10513)
  t365 = (v11978 + v10984)
  t366 = (v12020 + v12012)
  t367 = (v11830 - v11848)
  t368 = (v12036 + v11947)
  t369 = (v12044 + 0x1e252)
  t370 = (v12076 - v12078)
  t371 = zext<?>(v12089)
  t372 = zext<?>(v12092)
  t373 = zext<?>(v12100)
  t374 = (v12080 * v12108)
  t375 = (v12115 + v12078)
  t376 = (v12151 * v12153)
  t377 = (v12159 * v12161)
  t378 = (v12155 + v12163)
  t379 = (v12175 - v12163)
  t380 = (v12161 - v12163)
  t381 = (v12195 * v12197)
  t382 = (v12167 + v12199)
  t383 = (v12193 - v12199)
  t384 = (v12244 - v12242)
  t385 = (v12069 * v12246)
  t386 = (v12258 - v12242)
  t387 = (v12260 - v12254)
  t388 = (v12246 - v12254)
  t389 = (v12254 + v12242)
  t390 = (v12268 * v12197)
  t391 = (v12284 + v12286)
  t392 = (v12298 - v12286)
  t393 = (v12242 - v12333)
  t394 = (v12335 * v12345)
  t395 = (v12354 + v12333)
  t396 = (v12381 - v12379)
  t397 = (v12383 * v12108)
  t398 = (v12391 + v12379)
  t399 = (v12414 ^ v10293)
  t400 = (v12333 - v12416)
  t401 = (v12433 + v12431)
  t402 = (v12435 * v12358)
  t403 = (v12447 + v12416)
  t404 = (v12449 + v12443)
  t405 = (v12476 + v11589)
  t406 = (v12486 + v12478)
  t407 = (v12520 * v10315)
  t408 = (v12522 + v9628)
  t409 = (v12542 + v12534)
  t410 = (v12581 + v12573)
  t411 = (v12583 * v12197)
  t412 = (v12573 - v12591)
  t413 = (v12603 + v12595)
  t414 = (v11793 + v9609)
  t415 = (v12625 + v11848)
  t416 = (v12641 + v12591)
  t417 = (v12665 + v12657)
  t418 = (v12667 + v11957)
  t419 = (v12901 * v12899)
  t420 = (v12907 >> 0x20)
  t421 = (v12916 >> 0x3c)
  t422 = (v12909 >> (zext<64>(extract<7:0>(v12918)) & 0x3f))
  t423 = (v12903 ^ v12925)
  t424 = (v12963 * v12899)
  t425 = (v12970 ^ v12737)
  t426 = (v13025 * v12974)
  t427 = (v13031 ^ v13027)
  t428 = zext<?>(v13053)
  t429 = (v13063 * v12974)
  t430 = (v13069 ^ v13065)
  t431 = (((v13097 | v13101) == 1) ? v13015 : v13087)
  t432 = (((~(v13118) & ~(v13122)) == 1) ? v13071 : v13114)
  t433 = (v13126 * v12974)
  t434 = (v13132 ^ v12737)
  t435 = (v13145 ^ v13128)
  t436 = (v13159 * v12974)
  t437 = (v13165 - v13161)
  t438 = extract<63:56>(v2059)
  t439 = extract<55:48>(v2059)
  t440 = extract<47:40>(v2059)
  t441 = extract<39:32>(v2059)
  t442 = extract<31:24>(v2059)
  t443 = extract<23:16>(v2059)
  t444 = extract<15:8>(v2059)
  t445 = extract<63:56>(v2050)
  t446 = extract<55:48>(v2050)
  t447 = extract<47:40>(v2050)
  t448 = extract<39:32>(v2050)
  t449 = extract<31:24>(v2050)
  t450 = extract<23:16>(v2050)
  t451 = extract<15:8>(v2050)
  t452 = extract<63:56>(v2056)
  t453 = extract<55:48>(v2056)
  t454 = extract<47:40>(v2056)
  t455 = extract<39:32>(v2056)
  t456 = extract<31:24>(v2056)
  t457 = extract<23:16>(v2056)
  t458 = extract<15:8>(v2056)
  t459 = extract<63:56>(v2048)
  t460 = extract<55:48>(v2048)
  t461 = extract<47:40>(v2048)
  t462 = extract<39:32>(v2048)
  t463 = extract<31:24>(v2048)
  t464 = extract<23:16>(v2048)
  t465 = extract<15:8>(v2048)
  t466 = extract<63:56>(v2049)
  t467 = extract<55:48>(v2049)
  t468 = extract<47:40>(v2049)
  t469 = extract<39:32>(v2049)
  t470 = extract<31:24>(v2049)
  t471 = extract<23:16>(v2049)
  t472 = extract<15:8>(v2049)
  t473 = extract<63:56>(v2055)
  t474 = extract<55:48>(v2055)
  t475 = extract<47:40>(v2055)
  t476 = extract<39:32>(v2055)
  t477 = extract<31:24>(v2055)
  t478 = extract<23:16>(v2055)
  t479 = extract<15:8>(v2055)
  t480 = extract<63:56>(v2054)
  t481 = extract<55:48>(v2054)
  t482 = extract<47:40>(v2054)
  t483 = extract<39:32>(v2054)
  t484 = extract<31:24>(v2054)
  t485 = extract<23:16>(v2054)
  t486 = extract<15:8>(v2054)
  t487 = extract<63:56>(v2051)
  t488 = extract<55:48>(v2051)
  t489 = extract<47:40>(v2051)
  t490 = extract<39:32>(v2051)
  t491 = extract<31:24>(v2051)
  t492 = extract<23:16>(v2051)
  t493 = extract<15:8>(v2051)
  t494 = extract<63:56>(v2247)
  t495 = extract<55:48>(v2247)
  t496 = extract<47:40>(v2247)
  t497 = extract<39:32>(v2247)
  t498 = extract<31:24>(v2247)
  t499 = extract<23:16>(v2247)
  t500 = extract<15:8>(v2247)
  t501 = extract<63:56>(v2058)
  t502 = extract<55:48>(v2058)
  t503 = extract<47:40>(v2058)
  t504 = extract<39:32>(v2058)
  t505 = extract<31:24>(v2058)
  t506 = extract<23:16>(v2058)
  t507 = extract<15:8>(v2058)
  t508 = extract<63:56>(v2053)
  t509 = extract<55:48>(v2053)
  t510 = extract<47:40>(v2053)
  t511 = extract<39:32>(v2053)
  t512 = extract<31:24>(v2053)
  t513 = extract<23:16>(v2053)
  t514 = extract<15:8>(v2053)
  t515 = extract<63:56>(v2057)
  t516 = extract<55:48>(v2057)
  t517 = extract<47:40>(v2057)
  t518 = extract<39:32>(v2057)
  t519 = extract<31:24>(v2057)
  t520 = extract<23:16>(v2057)
  t521 = extract<15:8>(v2057)
  t522 = extract<63:56>(v2986)
  t523 = extract<55:48>(v2986)
  t524 = extract<47:40>(v2986)
  t525 = extract<39:32>(v2986)
  t526 = extract<31:24>(v2986)
  t527 = extract<23:16>(v2986)
  t528 = extract<15:8>(v2986)
  t529 = extract<63:56>(v3169)
  t530 = extract<55:48>(v3169)
  t531 = extract<47:40>(v3169)
  t532 = extract<39:32>(v3169)
  t533 = extract<31:24>(v3169)
  t534 = extract<23:16>(v3169)
  t535 = extract<15:8>(v3169)
  t536 = extract<63:56>(v2980)
  t537 = extract<55:48>(v2980)
  t538 = extract<47:40>(v2980)
  t539 = extract<39:32>(v2980)
  t540 = extract<31:24>(v2980)
  t541 = extract<23:16>(v2980)
  t542 = extract<15:8>(v2980)
  t543 = (v3219 - v3226)
  t544 = (extract<31:0>(v3263) & extract<31:0>(v3337))
  t545 = extract<63:56>(v3340)
  t546 = extract<55:48>(v3340)
  t547 = extract<47:40>(v3340)
  t548 = extract<39:32>(v3340)
  t549 = extract<31:24>(v3339)
  t550 = extract<23:16>(v3339)
  t551 = extract<15:8>(v3339)
  t552 = extract<63:56>(v3375)
  t553 = extract<55:48>(v3375)
  t554 = extract<47:40>(v3375)
  t555 = extract<39:32>(v3375)
  t556 = extract<31:24>(v3375)
  t557 = extract<23:16>(v3375)
  t558 = extract<15:8>(v3375)
  t559 = extract<63:56>(v3407)
  t560 = extract<55:48>(v3407)
  t561 = extract<47:40>(v3407)
  t562 = extract<39:32>(v3407)
  t563 = extract<31:24>(v3407)
  t564 = extract<23:16>(v3407)
  t565 = extract<15:8>(v3407)
  t566 = extract<63:56>(v3420)
  t567 = extract<55:48>(v3420)
  t568 = extract<47:40>(v3420)
  t569 = extract<39:32>(v3420)
  t570 = extract<31:24>(v3420)
  t571 = extract<23:16>(v3420)
  t572 = extract<15:8>(v3420)
  t573 = extract<63:56>(v3433)
  t574 = extract<55:48>(v3433)
  t575 = extract<47:40>(v3433)
  t576 = extract<39:32>(v3433)
  t577 = extract<31:24>(v3433)
  t578 = extract<23:16>(v3433)
  t579 = extract<15:8>(v3433)
  t580 = extract<63:56>(v3446)
  t581 = extract<55:48>(v3446)
  t582 = extract<47:40>(v3446)
  t583 = extract<39:32>(v3446)
  t584 = extract<31:24>(v3446)
  t585 = extract<23:16>(v3446)
  t586 = extract<15:8>(v3446)
  t587 = extract<63:56>(v3459)
  t588 = extract<55:48>(v3459)
  t589 = extract<47:40>(v3459)
  t590 = extract<39:32>(v3459)
  t591 = extract<31:24>(v3459)
  t592 = extract<23:16>(v3459)
  t593 = extract<15:8>(v3459)
  t594 = extract<63:56>(v3472)
  t595 = extract<55:48>(v3472)
  t596 = extract<47:40>(v3472)
  t597 = extract<39:32>(v3472)
  t598 = extract<31:24>(v3472)
  t599 = extract<23:16>(v3472)
  t600 = extract<15:8>(v3472)
  t601 = extract<63:56>(v3485)
  t602 = extract<55:48>(v3485)
  t603 = extract<47:40>(v3485)
  t604 = extract<39:32>(v3485)
  t605 = extract<31:24>(v3485)
  t606 = extract<23:16>(v3485)
  t607 = extract<15:8>(v3485)
  t608 = extract<63:56>(v3192)
  t609 = extract<55:48>(v3192)
  t610 = extract<47:40>(v3192)
  t611 = extract<39:32>(v3192)
  t612 = extract<31:24>(v3192)
  t613 = extract<23:16>(v3192)
  t614 = extract<15:8>(v3192)
  t615 = extract<63:56>(v5845)
  t616 = extract<55:48>(v5845)
  t617 = extract<47:40>(v5845)
  t618 = extract<39:32>(v5845)
  t619 = extract<31:24>(v5845)
  t620 = extract<23:16>(v5845)
  t621 = extract<15:8>(v5845)
  t622 = extract<63:56>(v6420)
  t623 = extract<55:48>(v6420)
  t624 = extract<47:40>(v6420)
  t625 = extract<39:32>(v6420)
  t626 = extract<31:24>(v6420)
  t627 = extract<23:16>(v6420)
  t628 = extract<15:8>(v6420)
  t629 = extract<63:56>(v6716)
  t630 = extract<55:48>(v6716)
  t631 = extract<47:40>(v6716)
  t632 = extract<39:32>(v6716)
  t633 = extract<31:24>(v6716)
  t634 = extract<23:16>(v6716)
  t635 = extract<15:8>(v6716)
  t636 = extract<63:56>(v6212)
  t637 = extract<55:48>(v6212)
  t638 = extract<47:40>(v6212)
  t639 = extract<39:32>(v6212)
  t640 = extract<31:24>(v6212)
  t641 = extract<23:16>(v6212)
  t642 = extract<15:8>(v6212)
  t643 = extract<63:56>(v6974)
  t644 = extract<55:48>(v6974)
  t645 = extract<47:40>(v6974)
  t646 = extract<39:32>(v6974)
  t647 = extract<31:24>(v6974)
  t648 = extract<23:16>(v6974)
  t649 = extract<15:8>(v6974)
  t650 = extract<63:56>(v7071)
  t651 = extract<55:48>(v7071)
  t652 = extract<47:40>(v7071)
  t653 = extract<39:32>(v7071)
  t654 = extract<31:24>(v7071)
  t655 = extract<23:16>(v7071)
  t656 = extract<15:8>(v7071)
  t657 = extract<63:56>(v6982)
  t658 = extract<55:48>(v6982)
  t659 = extract<47:40>(v6982)
  t660 = extract<39:32>(v6982)
  t661 = extract<31:24>(v6982)
  t662 = extract<23:16>(v6982)
  t663 = extract<15:8>(v6982)
  t664 = extract<63:56>(v7120)
  t665 = extract<55:48>(v7120)
  t666 = extract<47:40>(v7120)
  t667 = extract<39:32>(v7120)
  t668 = extract<31:24>(v7120)
  t669 = extract<23:16>(v7120)
  t670 = extract<15:8>(v7120)
  t671 = extract<63:56>(v7227)
  t672 = extract<55:48>(v7227)
  t673 = extract<47:40>(v7227)
  t674 = extract<39:32>(v7227)
  t675 = extract<31:24>(v7227)
  t676 = extract<23:16>(v7227)
  t677 = extract<15:8>(v7227)
  t678 = extract<63:56>(v7336)
  t679 = extract<55:48>(v7336)
  t680 = extract<47:40>(v7336)
  t681 = extract<39:32>(v7336)
  t682 = extract<31:24>(v7336)
  t683 = extract<23:16>(v7336)
  t684 = extract<15:8>(v7336)
  t685 = extract<63:56>(v7665)
  t686 = extract<55:48>(v7665)
  t687 = extract<47:40>(v7665)
  t688 = extract<39:32>(v7665)
  t689 = extract<31:24>(v7665)
  t690 = extract<23:16>(v7665)
  t691 = extract<15:8>(v7665)
  t692 = extract<63:56>(v7284)
  t693 = extract<55:48>(v7284)
  t694 = extract<47:40>(v7284)
  t695 = extract<39:32>(v7284)
  t696 = extract<31:24>(v7284)
  t697 = extract<23:16>(v7284)
  t698 = extract<15:8>(v7284)
  t699 = extract<63:56>(v7747)
  t700 = extract<55:48>(v7747)
  t701 = extract<47:40>(v7747)
  t702 = extract<39:32>(v7747)
  t703 = extract<31:24>(v7747)
  t704 = extract<23:16>(v7747)
  t705 = extract<15:8>(v7747)
  t706 = extract<63:56>(v7941)
  t707 = extract<55:48>(v7941)
  t708 = extract<47:40>(v7941)
  t709 = extract<39:32>(v7941)
  t710 = extract<31:24>(v7941)
  t711 = extract<23:16>(v7941)
  t712 = extract<15:8>(v7941)
  t713 = extract<63:56>(v7964)
  t714 = extract<55:48>(v7964)
  t715 = extract<47:40>(v7964)
  t716 = extract<39:32>(v7964)
  t717 = extract<31:24>(v7964)
  t718 = extract<23:16>(v7964)
  t719 = extract<15:8>(v7964)
  t720 = extract<63:56>(v8196)
  t721 = extract<55:48>(v8196)
  t722 = extract<47:40>(v8196)
  t723 = extract<39:32>(v8196)
  t724 = extract<31:24>(v8196)
  t725 = extract<23:16>(v8196)
  t726 = extract<15:8>(v8196)
  t727 = extract<63:56>(v8261)
  t728 = extract<55:48>(v8261)
  t729 = extract<47:40>(v8261)
  t730 = extract<39:32>(v8261)
  t731 = extract<31:24>(v8261)
  t732 = extract<23:16>(v8261)
  t733 = extract<15:8>(v8261)
  t734 = extract<63:56>(v8286)
  t735 = extract<55:48>(v8286)
  t736 = extract<47:40>(v8286)
  t737 = extract<39:32>(v8286)
  t738 = extract<31:24>(v8286)
  t739 = extract<23:16>(v8286)
  t740 = extract<15:8>(v8286)
  t741 = extract<63:56>(v8313)
  t742 = extract<55:48>(v8313)
  t743 = extract<47:40>(v8313)
  t744 = extract<39:32>(v8313)
  t745 = extract<31:24>(v8313)
  t746 = extract<23:16>(v8313)
  t747 = extract<15:8>(v8313)
  t748 = extract<63:56>(v8610)
  t749 = extract<55:48>(v8610)
  t750 = extract<47:40>(v8610)
  t751 = extract<39:32>(v8610)
  t752 = extract<31:24>(v8610)
  t753 = extract<23:16>(v8610)
  t754 = extract<15:8>(v8610)
  t755 = extract<63:56>(v8649)
  t756 = extract<55:48>(v8649)
  t757 = extract<47:40>(v8649)
  t758 = extract<39:32>(v8649)
  t759 = extract<31:24>(v8649)
  t760 = extract<23:16>(v8649)
  t761 = extract<15:8>(v8649)
  t762 = extract<63:56>(v8680)
  t763 = extract<55:48>(v8680)
  t764 = extract<47:40>(v8680)
  t765 = extract<39:32>(v8680)
  t766 = extract<31:24>(v8680)
  t767 = extract<23:16>(v8680)
  t768 = extract<15:8>(v8680)
  t769 = extract<63:56>(v8769)
  t770 = extract<55:48>(v8769)
  t771 = extract<47:40>(v8769)
  t772 = extract<39:32>(v8769)
  t773 = extract<31:24>(v8769)
  t774 = extract<23:16>(v8769)
  t775 = extract<15:8>(v8769)
  t776 = extract<63:56>(v8888)
  t777 = extract<55:48>(v8888)
  t778 = extract<47:40>(v8888)
  t779 = extract<39:32>(v8888)
  t780 = extract<31:24>(v8888)
  t781 = extract<23:16>(v8888)
  t782 = extract<15:8>(v8888)
  t783 = extract<63:56>(v8975)
  t784 = extract<55:48>(v8975)
  t785 = extract<47:40>(v8975)
  t786 = extract<39:32>(v8975)
  t787 = extract<31:24>(v8975)
  t788 = extract<23:16>(v8975)
  t789 = extract<15:8>(v8975)
  t790 = (v9006 - v9017)
  t791 = (v9006 - v9083)
  t792 = (v9006 - v9097)
  t793 = extract<63:56>(v9129)
  t794 = extract<55:48>(v9129)
  t795 = extract<47:40>(v9129)
  t796 = extract<39:32>(v9129)
  t797 = extract<31:24>(v9129)
  t798 = extract<23:16>(v9129)
  t799 = extract<15:8>(v9129)
  t800 = (v9006 - v9199)
  t801 = ((v9203 == 1) ? 0x1 : 0x0)
  t802 = (v9006 - v9213)
  t803 = extract<63:56>(v9286)
  t804 = extract<55:48>(v9286)
  t805 = extract<47:40>(v9286)
  t806 = extract<39:32>(v9286)
  t807 = extract<31:24>(v9286)
  t808 = extract<23:16>(v9286)
  t809 = extract<15:8>(v9286)
  t810 = (v9563 - v9570)
  t811 = (extract<31:0>(v9582) & extract<31:0>(v9499))
  t812 = extract<63:56>(v9585)
  t813 = extract<55:48>(v9585)
  t814 = extract<47:40>(v9585)
  t815 = extract<39:32>(v9585)
  t816 = extract<31:24>(v9584)
  t817 = extract<23:16>(v9584)
  t818 = extract<15:8>(v9584)
  t819 = extract<63:56>(v9609)
  t820 = extract<55:48>(v9609)
  t821 = extract<47:40>(v9609)
  t822 = extract<39:32>(v9609)
  t823 = extract<31:24>(v9609)
  t824 = extract<23:16>(v9609)
  t825 = extract<15:8>(v9609)
  t826 = extract<63:56>(v9628)
  t827 = extract<55:48>(v9628)
  t828 = extract<47:40>(v9628)
  t829 = extract<39:32>(v9628)
  t830 = extract<31:24>(v9628)
  t831 = extract<23:16>(v9628)
  t832 = extract<15:8>(v9628)
  t833 = extract<63:56>(v9641)
  t834 = extract<55:48>(v9641)
  t835 = extract<47:40>(v9641)
  t836 = extract<39:32>(v9641)
  t837 = extract<31:24>(v9641)
  t838 = extract<23:16>(v9641)
  t839 = extract<15:8>(v9641)
  t840 = extract<63:56>(v9654)
  t841 = extract<55:48>(v9654)
  t842 = extract<47:40>(v9654)
  t843 = extract<39:32>(v9654)
  t844 = extract<31:24>(v9654)
  t845 = extract<23:16>(v9654)
  t846 = extract<15:8>(v9654)
  t847 = extract<63:56>(v9667)
  t848 = extract<55:48>(v9667)
  t849 = extract<47:40>(v9667)
  t850 = extract<39:32>(v9667)
  t851 = extract<31:24>(v9667)
  t852 = extract<23:16>(v9667)
  t853 = extract<15:8>(v9667)
  t854 = extract<63:56>(v9680)
  t855 = extract<55:48>(v9680)
  t856 = extract<47:40>(v9680)
  t857 = extract<39:32>(v9680)
  t858 = extract<31:24>(v9680)
  t859 = extract<23:16>(v9680)
  t860 = extract<15:8>(v9680)
  t861 = extract<63:56>(v9693)
  t862 = extract<55:48>(v9693)
  t863 = extract<47:40>(v9693)
  t864 = extract<39:32>(v9693)
  t865 = extract<31:24>(v9693)
  t866 = extract<23:16>(v9693)
  t867 = extract<15:8>(v9693)
  t868 = extract<63:56>(v9719)
  t869 = extract<55:48>(v9719)
  t870 = extract<47:40>(v9719)
  t871 = extract<39:32>(v9719)
  t872 = extract<31:24>(v9719)
  t873 = extract<23:16>(v9719)
  t874 = extract<15:8>(v9719)
  t875 = (((v9087 == 1) ? 0x1 : 0x0) | (((~(v9224) & ~(v9228)) == 1) ? 0x1 : 0x0))
  t876 = zext<?>(v9789)
  t877 = extract<63:56>(v9884)
  t878 = extract<55:48>(v9884)
  t879 = extract<47:40>(v9884)
  t880 = extract<39:32>(v9884)
  t881 = extract<31:24>(v9884)
  t882 = extract<23:16>(v9884)
  t883 = extract<15:8>(v9884)
  t884 = extract<63:56>(v9913)
  t885 = extract<55:48>(v9913)
  t886 = extract<47:40>(v9913)
  t887 = extract<39:32>(v9913)
  t888 = extract<31:24>(v9913)
  t889 = extract<23:16>(v9913)
  t890 = extract<15:8>(v9913)
  t891 = extract<63:56>(v10238)
  t892 = extract<55:48>(v10238)
  t893 = extract<47:40>(v10238)
  t894 = extract<39:32>(v10238)
  t895 = extract<31:24>(v10238)
  t896 = extract<23:16>(v10238)
  t897 = extract<15:8>(v10238)
  t898 = extract<63:56>(v10253)
  t899 = extract<55:48>(v10253)
  t900 = extract<47:40>(v10253)
  t901 = extract<39:32>(v10253)
  t902 = extract<31:24>(v10253)
  t903 = extract<23:16>(v10253)
  t904 = extract<15:8>(v10253)
  t905 = extract<63:56>(v10274)
  t906 = extract<55:48>(v10274)
  t907 = extract<47:40>(v10274)
  t908 = extract<39:32>(v10274)
  t909 = extract<31:24>(v10274)
  t910 = extract<23:16>(v10274)
  t911 = extract<15:8>(v10274)
  t912 = extract<31:0>(v10293)
  t913 = (v10309 & extract<31:0>(v10312))
  t914 = extract<63:56>(v10315)
  t915 = extract<55:48>(v10315)
  t916 = extract<47:40>(v10315)
  t917 = extract<39:32>(v10315)
  t918 = extract<31:24>(v10314)
  t919 = extract<23:16>(v10314)
  t920 = extract<15:8>(v10314)
  t921 = (extract<7:0>(v10293) & (((~(v9108) & ~(v9112)) == 1) ? 0x1 : 0x0))
  t922 = zext<?>(v10780)
  t923 = extract<63:56>(v10782)
  t924 = extract<55:48>(v10782)
  t925 = extract<47:40>(v10782)
  t926 = extract<39:32>(v10782)
  t927 = extract<31:24>(v10781)
  t928 = extract<23:16>(v10781)
  t929 = extract<15:8>(v10781)
  t930 = extract<63:56>(v10015)
  t931 = extract<55:48>(v10015)
  t932 = extract<47:40>(v10015)
  t933 = extract<39:32>(v10015)
  t934 = extract<31:24>(v10015)
  t935 = extract<23:16>(v10015)
  t936 = extract<15:8>(v10015)
  t937 = extract<63:56>(v10571)
  t938 = extract<55:48>(v10571)
  t939 = extract<47:40>(v10571)
  t940 = extract<39:32>(v10571)
  t941 = extract<31:24>(v10571)
  t942 = extract<23:16>(v10571)
  t943 = extract<15:8>(v10571)
  t944 = extract<63:56>(v10795)
  t945 = extract<55:48>(v10795)
  t946 = extract<47:40>(v10795)
  t947 = extract<39:32>(v10795)
  t948 = extract<31:24>(v10795)
  t949 = extract<23:16>(v10795)
  t950 = extract<15:8>(v10795)
  t951 = extract<63:56>(v10293)
  t952 = extract<55:48>(v10293)
  t953 = extract<47:40>(v10293)
  t954 = extract<39:32>(v10293)
  t955 = extract<31:24>(v10293)
  t956 = extract<23:16>(v10293)
  t957 = extract<15:8>(v10293)
  t958 = extract<63:56>(v11294)
  t959 = extract<55:48>(v11294)
  t960 = extract<47:40>(v11294)
  t961 = extract<39:32>(v11294)
  t962 = extract<31:24>(v11294)
  t963 = extract<23:16>(v11294)
  t964 = extract<15:8>(v11294)
  t965 = (extract<7:0>(v10293) & (((~(v9224) & ~(v9228)) == 1) ? 0x1 : 0x0))
  t966 = zext<?>(v11323)
  t967 = extract<63:56>(v11327)
  t968 = extract<55:48>(v11327)
  t969 = extract<47:40>(v11327)
  t970 = extract<39:32>(v11327)
  t971 = extract<31:24>(v11327)
  t972 = extract<23:16>(v11327)
  t973 = extract<15:8>(v11327)
  t974 = extract<63:56>(v11325)
  t975 = extract<55:48>(v11325)
  t976 = extract<47:40>(v11325)
  t977 = extract<39:32>(v11325)
  t978 = extract<31:24>(v11324)
  t979 = extract<23:16>(v11324)
  t980 = extract<15:8>(v11324)
  t981 = extract<63:56>(v11480)
  t982 = extract<55:48>(v11480)
  t983 = extract<47:40>(v11480)
  t984 = extract<39:32>(v11480)
  t985 = extract<31:24>(v11480)
  t986 = extract<23:16>(v11480)
  t987 = extract<15:8>(v11480)
  t988 = (((v9203 == 1) ? 0x1 : 0x0) | (extract<7:0>(v10293) ^ 0x1))
  t989 = ((extract<7:0>(v10293) ^ 0x1) | ((v9087 == 1) ? 0x1 : 0x0))
  t990 = zext<?>(v11566)
  t991 = (v11567 & 0x1)
  t992 = extract<63:56>(v11589)
  t993 = extract<55:48>(v11589)
  t994 = extract<47:40>(v11589)
  t995 = extract<39:32>(v11589)
  t996 = extract<31:24>(v11589)
  t997 = extract<23:16>(v11589)
  t998 = extract<15:8>(v11589)
  t999 = extract<63:56>(v11620)
  t1000 = extract<55:48>(v11620)
  t1001 = extract<47:40>(v11620)
  t1002 = extract<39:32>(v11620)
  t1003 = extract<31:24>(v11620)
  t1004 = extract<23:16>(v11620)
  t1005 = extract<15:8>(v11620)
  t1006 = extract<63:56>(v11663)
  t1007 = extract<55:48>(v11663)
  t1008 = extract<47:40>(v11663)
  t1009 = extract<39:32>(v11663)
  t1010 = extract<31:24>(v11663)
  t1011 = extract<23:16>(v11663)
  t1012 = extract<15:8>(v11663)
  t1013 = extract<63:56>(v11722)
  t1014 = extract<55:48>(v11722)
  t1015 = extract<47:40>(v11722)
  t1016 = extract<39:32>(v11722)
  t1017 = extract<31:24>(v11722)
  t1018 = extract<23:16>(v11722)
  t1019 = extract<15:8>(v11722)
  t1020 = extract<63:56>(v11848)
  t1021 = extract<55:48>(v11848)
  t1022 = extract<47:40>(v11848)
  t1023 = extract<39:32>(v11848)
  t1024 = extract<31:24>(v11848)
  t1025 = extract<23:16>(v11848)
  t1026 = extract<15:8>(v11848)
  t1027 = extract<63:56>(v11957)
  t1028 = extract<55:48>(v11957)
  t1029 = extract<47:40>(v11957)
  t1030 = extract<39:32>(v11957)
  t1031 = extract<31:24>(v11957)
  t1032 = extract<23:16>(v11957)
  t1033 = extract<15:8>(v11957)
  t1034 = zext<?>(v12088)
  t1035 = (v12089 & v11570)
  t1036 = (v12092 & 0x1)
  t1037 = extract<63:56>(v12119)
  t1038 = extract<55:48>(v12119)
  t1039 = extract<47:40>(v12119)
  t1040 = extract<39:32>(v12119)
  t1041 = extract<31:24>(v12119)
  t1042 = extract<23:16>(v12119)
  t1043 = extract<15:8>(v12119)
  t1044 = extract<63:56>(v12223)
  t1045 = extract<55:48>(v12223)
  t1046 = extract<47:40>(v12223)
  t1047 = extract<39:32>(v12223)
  t1048 = extract<31:24>(v12223)
  t1049 = extract<23:16>(v12223)
  t1050 = extract<15:8>(v12223)
  t1051 = extract<63:56>(v12312)
  t1052 = extract<55:48>(v12312)
  t1053 = extract<47:40>(v12312)
  t1054 = extract<39:32>(v12312)
  t1055 = extract<31:24>(v12312)
  t1056 = extract<23:16>(v12312)
  t1057 = extract<15:8>(v12312)
  t1058 = extract<63:56>(v12360)
  t1059 = extract<55:48>(v12360)
  t1060 = extract<47:40>(v12360)
  t1061 = extract<39:32>(v12360)
  t1062 = extract<31:24>(v12360)
  t1063 = extract<23:16>(v12360)
  t1064 = extract<15:8>(v12360)
  t1065 = extract<63:56>(v12395)
  t1066 = extract<55:48>(v12395)
  t1067 = extract<47:40>(v12395)
  t1068 = extract<39:32>(v12395)
  t1069 = extract<31:24>(v12395)
  t1070 = extract<23:16>(v12395)
  t1071 = extract<15:8>(v12395)
  t1072 = extract<63:56>(v12457)
  t1073 = extract<55:48>(v12457)
  t1074 = extract<47:40>(v12457)
  t1075 = extract<39:32>(v12457)
  t1076 = extract<31:24>(v12457)
  t1077 = extract<23:16>(v12457)
  t1078 = extract<15:8>(v12457)
  t1079 = extract<63:56>(v12488)
  t1080 = extract<55:48>(v12488)
  t1081 = extract<47:40>(v12488)
  t1082 = extract<39:32>(v12488)
  t1083 = extract<31:24>(v12488)
  t1084 = extract<23:16>(v12488)
  t1085 = extract<15:8>(v12488)
  t1086 = extract<63:56>(v12552)
  t1087 = extract<55:48>(v12552)
  t1088 = extract<47:40>(v12552)
  t1089 = extract<39:32>(v12552)
  t1090 = extract<31:24>(v12552)
  t1091 = extract<23:16>(v12552)
  t1092 = extract<15:8>(v12552)
  t1093 = extract<63:56>(v12731)
  t1094 = extract<55:48>(v12731)
  t1095 = extract<47:40>(v12731)
  t1096 = extract<39:32>(v12731)
  t1097 = extract<31:24>(v12731)
  t1098 = extract<23:16>(v12731)
  t1099 = extract<15:8>(v12731)
  t1100 = extract<63:56>(v12735)
  t1101 = extract<55:48>(v12735)
  t1102 = extract<47:40>(v12735)
  t1103 = extract<39:32>(v12735)
  t1104 = extract<31:24>(v12735)
  t1105 = extract<23:16>(v12735)
  t1106 = extract<15:8>(v12735)
  t1107 = extract<63:56>(v12755)
  t1108 = extract<55:48>(v12755)
  t1109 = extract<47:40>(v12755)
  t1110 = extract<39:32>(v12755)
  t1111 = extract<31:24>(v12755)
  t1112 = extract<23:16>(v12755)
  t1113 = extract<15:8>(v12755)
  t1114 = extract<63:56>(v12745)
  t1115 = extract<55:48>(v12745)
  t1116 = extract<47:40>(v12745)
  t1117 = extract<39:32>(v12745)
  t1118 = extract<31:24>(v12745)
  t1119 = extract<23:16>(v12745)
  t1120 = extract<15:8>(v12745)
  t1121 = extract<63:56>(v12751)
  t1122 = extract<55:48>(v12751)
  t1123 = extract<47:40>(v12751)
  t1124 = extract<39:32>(v12751)
  t1125 = extract<31:24>(v12751)
  t1126 = extract<23:16>(v12751)
  t1127 = extract<15:8>(v12751)
  t1128 = extract<63:56>(v12709)
  t1129 = extract<55:48>(v12709)
  t1130 = extract<47:40>(v12709)
  t1131 = extract<39:32>(v12709)
  t1132 = extract<31:24>(v12709)
  t1133 = extract<23:16>(v12709)
  t1134 = extract<15:8>(v12709)
  t1135 = extract<63:56>(v12765)
  t1136 = extract<55:48>(v12765)
  t1137 = extract<47:40>(v12765)
  t1138 = extract<39:32>(v12765)
  t1139 = extract<31:24>(v12765)
  t1140 = extract<23:16>(v12765)
  t1141 = extract<15:8>(v12765)
  t1142 = extract<63:56>(v12743)
  t1143 = extract<55:48>(v12743)
  t1144 = extract<47:40>(v12743)
  t1145 = extract<39:32>(v12743)
  t1146 = extract<31:24>(v12743)
  t1147 = extract<23:16>(v12743)
  t1148 = extract<15:8>(v12743)
  t1149 = extract<63:56>(v12891)
  t1150 = extract<55:48>(v12891)
  t1151 = extract<47:40>(v12891)
  t1152 = extract<39:32>(v12891)
  t1153 = extract<31:24>(v12891)
  t1154 = extract<23:16>(v12891)
  t1155 = extract<15:8>(v12891)
  t1156 = extract<63:56>(v12893)
  t1157 = extract<55:48>(v12893)
  t1158 = extract<47:40>(v12893)
  t1159 = extract<39:32>(v12893)
  t1160 = extract<31:24>(v12893)
  t1161 = extract<23:16>(v12893)
  t1162 = extract<15:8>(v12893)
  t1163 = extract<31:0>(v13033)
  t1164 = -(v13015)
  t1165 = extract<63:56>(v13015)
  t1166 = extract<55:48>(v13015)
  t1167 = extract<47:40>(v13015)
  t1168 = extract<39:32>(v13015)
  t1169 = extract<31:24>(v13015)
  t1170 = extract<23:16>(v13015)
  t1171 = extract<15:8>(v13015)
  t1172 = -(v13080)
  t1173 = extract<63:56>(v12737)
  t1174 = extract<55:48>(v12737)
  t1175 = extract<47:40>(v12737)
  t1176 = extract<39:32>(v12737)
  t1177 = extract<31:24>(v12737)
  t1178 = extract<23:16>(v12737)
  t1179 = extract<15:8>(v12737)
  t1180 = extract<7:0>(v13161)
  t1181 = (0x2 * extract<7:0>(v13161))
  t1182 = (0x3 * extract<7:0>(v13161))
  t1183 = (0x4 * extract<7:0>(v13161))
  t1184 = (0x5 * extract<7:0>(v13161))
  t1185 = (0x6 * extract<7:0>(v13161))
  t1186 = (0x7 * extract<7:0>(v13161))
  t1187 = (0x8 * extract<7:0>(v13161))
  t1188 = (0x9 * extract<7:0>(v13161))
  t1189 = (0xa * extract<7:0>(v13161))
  t1190 = (0xb * extract<7:0>(v13161))
  t1191 = (0xc * extract<7:0>(v13161))
  t1192 = (0xd * extract<7:0>(v13161))
  t1193 = (0xe * extract<7:0>(v13161))
  t1194 = (0xf * extract<7:0>(v13161))
  t1195 = (0x10 * extract<7:0>(v13161))
  t1196 = (0x11 * extract<7:0>(v13161))
  t1197 = (0x12 * extract<7:0>(v13161))
  t1198 = (0x13 * extract<7:0>(v13161))
  t1199 = (0x14 * extract<7:0>(v13161))
  t1200 = (0x15 * extract<7:0>(v13161))
  t1201 = (0x16 * extract<7:0>(v13161))
  t1202 = (0x17 * extract<7:0>(v13161))
  t1203 = (0x18 * extract<7:0>(v13161))
  t1204 = (0x19 * extract<7:0>(v13161))
  t1205 = (0x1a * extract<7:0>(v13161))
  t1206 = (0x1b * extract<7:0>(v13161))
  t1207 = (0x1c * extract<7:0>(v13161))
  t1208 = (0x1d * extract<7:0>(v13161))
  t1209 = (0x1e * extract<7:0>(v13161))
  t1210 = (0x1f * extract<7:0>(v13161))
  t1211 = (0x20 * extract<7:0>(v13161))
  t1212 = (0x21 * extract<7:0>(v13161))
  t1213 = (0x22 * extract<7:0>(v13161))
  t1214 = (0x23 * extract<7:0>(v13161))
  t1215 = (0x24 * extract<7:0>(v13161))
  t1216 = (0x25 * extract<7:0>(v13161))
  t1217 = (0x26 * extract<7:0>(v13161))
  t1218 = (0x27 * extract<7:0>(v13161))
  t1219 = (0x28 * extract<7:0>(v13161))
  t1220 = (0x29 * extract<7:0>(v13161))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e6a010: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18175e3d4: mov rbp, rsp
    rbp = v2770;

    // 0x18175e3de: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x18175e3e6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18175e3ee: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18175e427: mov r9, r8
    r9 = v2836;

    // 0x18175e435: mov rax, rdi
    rax = v2851;

    // 0x18175e438: mov r13, rdi
    r13 = v2851;

    // 0x18175e43b: mov r8, rcx
    r8 = v2794;

    // 0x18175e449: mov rcx, rax
    rcx = v2870;

    // 0x18175e45c: imul rdi, r9
    rdi = v2901;

    // 0x18175e46d: mov r9, r10
    r9 = v2792;

    // 0x18175e470: xor r9, r8
    r9 = t1;

    // 0x18175e473: imul r9, r8
    r9 = t2;

    // 0x18175e477: mov rcx, r9
    rcx = v2932;

    // 0x18175e47a: shr rcx, 0x3c
    rcx = t3;

    // 0x18175e47e: mov r11, r9
    r11 = v2932;

    // 0x18175e481: shr r11, 0x20
    r11 = t4;

    // 0x18175e485: shr r11, cl
    r11 = t5;

    // 0x18175e48b: xor r11, r9
    r11 = t6;

    // 0x18175e48e: imul r11, r8
    r11 = t7;

    // 0x18175e492: mov r15, r11
    r15 = v2976;

    // 0x18175e49f: mov r8, r10
    r8 = v2792;

    // 0x18175e4a2: mov rbx, r10
    rbx = v2792;

    // 0x18175e4a5: xor r8, r9
    r8 = t8;

    // 0x18175e4a8: imul r8, r9
    r8 = t9;

    // 0x18175e4ac: mov rcx, r8
    rcx = v2995;

    // 0x18175e4af: shr rcx, 0x3c
    rcx = t10;

    // 0x18175e4b3: mov rdi, r8
    rdi = v2995;

    // 0x18175e4b6: shr rdi, 0x20
    rdi = t11;

    // 0x18175e4ba: shr rdi, cl
    rdi = t12;

    // 0x18175e4bd: xor rdi, r8
    rdi = t13;

    // 0x18175e4ca: mov r11, rbx
    r11 = v2986;

    // 0x18175e4d4: xor r11, r10
    r11 = t14;

    // 0x18175e4d7: imul r11, r10
    r11 = t15;

    // 0x18175e4db: mov rcx, r11
    rcx = v3053;

    // 0x18175e4de: shr rcx, 0x3c
    rcx = t16;

    // 0x18175e4e2: mov r8, r11
    r8 = v3053;

    // 0x18175e4e5: shr r8, 0x20
    r8 = t17;

    // 0x18175e4e9: shr r8, cl
    r8 = t18;

    // 0x18175e4ec: imul rdi, r9
    rdi = t19;

    // 0x18175e4f0: xor r8, r11
    r8 = t20;

    // 0x18175e4f3: imul r8, r10
    r8 = t21;

    // 0x18175e501: mov r10, rbx
    r10 = v2986;

    // 0x18175e504: xor r10, r9
    r10 = t22;

    // 0x18175e507: imul r10, r9
    r10 = t23;

    // 0x18175e50b: mov rcx, r10
    rcx = v3108;

    // 0x18175e50e: shr rcx, 0x3c
    rcx = t24;

    // 0x18175e512: mov r11, r10
    r11 = v3108;

    // 0x18175e515: shr r11, 0x20
    r11 = t25;

    // 0x18175e519: shr r11, cl
    r11 = t26;

    // 0x18175e51c: xor r11, r10
    r11 = t27;

    // 0x18175e51f: imul r11, r9
    r11 = t28;

    // 0x18175e52d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18175e53c: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x18175e544: add r9, rcx
    r9 = t29;

    // 0x18175e547: mov r10, r9
    r10 = v3184;

    // 0x18175e54e: xor rdi, r15
    rdi = t30;

    // 0x18175e551: xor r8, r15
    r8 = t31;

    // 0x18175e554: xor r11, r15
    r11 = t32;

    // 0x18175e569: setne bl
    rbx = t33;

    // 0x18175e573: sete r9b
    r9 = t34;

    // 0x18175e584: xor rcx, r8
    rcx = t35;

    // 0x18175e587: setne r11b
    r11 = t36;

    // 0x18175e59f: xor r8, rdi
    r8 = t37;

    // 0x18175e5a2: setne r11b
    r11 = t38;

    // 0x18175e5af: or r8, rcx
    r8 = t39;

    // 0x18175e5b2: sete dil
    rdi = t40;

    // 0x18175e5b6: and r9d, edi
    r9 = t41;

    // 0x18175e5c7: imul rcx, r9
    rcx = t42;

    // 0x18175e5d2: add rcx, qword ptr [r12 + 0x50]
    rcx = t43;

    // 0x18175e5de: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18175e5e9: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18175e5f5: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18175e601: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18175e60d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18175e619: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18175e628: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18175e637: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18175e646: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18175e68e: mov rax, rdi
    rax = v3556;

    // 0x18175e695: mov rsi, r13
    rsi = v2855;

    // 0x18175e698: sub rsi, r10
    rsi = t44;

    // 0x18175e69b: sub rsi, rcx
    rsi = t45;

    // 0x18175e6a8: add rdi, rsi
    rdi = t46;

    // 0x18175e6b0: imul rdi, rdx
    rdi = v3591;

    // 0x18175e6b4: add rcx, r10
    rcx = t47;

    // 0x18175e6b7: add rcx, rdi
    rcx = t48;

    // 0x18175e6d5: mov r13, r14
    r13 = v2796;

    // 0x18175e6df: sub rdi, r10
    rdi = t49;

    // 0x18175e6e2: mov rbx, r10
    rbx = v3192;

    // 0x18175e6e9: mov rsi, rdi
    rsi = v3645;

    // 0x18175e6ec: sub rsi, r8
    rsi = t50;

    // 0x18175e6f9: mov r11, rcx
    r11 = v3630;

    // 0x18175e6fc: mov r14, rcx
    r14 = v3630;

    // 0x18175e706: mov rcx, r11
    rcx = v3689;

    // 0x18175e70d: mov rdx, r11
    rdx = v3689;

    // 0x18175e721: add r9, rsi
    r9 = t51;

    // 0x18175e735: mov r10, r14
    r10 = v3680;

    // 0x18175e738: mov r15, r14
    r15 = v3680;

    // 0x18175e742: mov rcx, r10
    rcx = v3752;

    // 0x18175e749: mov r11, r10
    r11 = v3752;

    // 0x18175e75d: mov r14, r11
    r14 = v3788;

    // 0x18175e777: mov rsi, r15
    rsi = v3743;

    // 0x18175e77a: mov rax, r15
    rax = v3743;

    // 0x18175e78b: mov rcx, rsi
    rcx = v3834;

    // 0x18175e792: mov r11, rsi
    r11 = v3834;

    // 0x18175e7a3: mov rdx, r14
    rdx = v3799;

    // 0x18175e7ca: mov r12, rsi
    r12 = v3905;

    // 0x18175e7cd: mov rsi, rbx
    rsi = v3653;

    // 0x18175e7d0: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x18175e7d4: sub rsi, r15
    rsi = t52;

    // 0x18175e7e9: mov r11, rax
    r11 = v3814;

    // 0x18175e7f3: mov rcx, r11
    rcx = v3953;

    // 0x18175e7fa: mov r14, r11
    r14 = v3953;

    // 0x18175e825: mov rdx, rcx
    rdx = v4014;

    // 0x18175e82c: add r8, rsi
    r8 = t53;

    // 0x18175e82f: mov rax, r12
    rax = v3912;

    // 0x18175e832: sub r8, r12
    r8 = t54;

    // 0x18175e83f: add rcx, r8
    rcx = t55;

    // 0x18175e846: add rcx, r9
    rcx = v4054;

    // 0x18175e849: mov r12, qword ptr [rbp - 0x40]
    r12 = v2836;

    // 0x18175e84d: imul rcx, r12
    rcx = v4066;

    // 0x18175e851: mov r8, qword ptr [rbp - 0x28]
    r8 = v2870;

    // 0x18175e858: mov rdx, rax
    rdx = v4042;

    // 0x18175e873: sub r8, rcx
    r8 = t56;

    // 0x18175e876: imul r8, qword ptr [rbp - 8]
    r8 = v4124;

    // 0x18175e88f: add rcx, rax
    rcx = t57;

    // 0x18175e8a0: mov rax, r13
    rax = v3641;

    // 0x18175e8ae: sub rdi, rcx
    rdi = t58;

    // 0x18175e8bb: mov r11, rdx
    r11 = v4173;

    // 0x18175e8c5: mov rcx, r11
    rcx = v4227;

    // 0x18175e8cc: mov r9, r11
    r9 = v4227;

    // 0x18175e8e0: add r8, rdi
    r8 = t59;

    // 0x18175e8f4: mov r10, rdx
    r10 = v4173;

    // 0x18175e8fe: mov rcx, r10
    rcx = v4288;

    // 0x18175e905: mov r11, r10
    r11 = v4288;

    // 0x18175e930: mov rbx, rdx
    rbx = v4173;

    // 0x18175e93a: mov rcx, rbx
    rcx = v4355;

    // 0x18175e941: mov r10, rbx
    r10 = v4355;

    // 0x18175e95f: mov rbx, rdx
    rbx = v4173;

    // 0x18175e969: mov rcx, rbx
    rcx = v4413;

    // 0x18175e970: mov r15, rbx
    r15 = v4413;

    // 0x18175e9b5: mov r9, rdx
    r9 = v4173;

    // 0x18175e9bc: mov r10, rdx
    r10 = v4173;

    // 0x18175ea29: mov r9, rdx
    r9 = v4173;

    // 0x18175ea50: mov r13, qword ptr [rbp - 0x38]
    r13 = v4014;

    // 0x18175ea54: or rdi, r13
    rdi = v4773;

    // 0x18175ea5b: add rsi, qword ptr [rbp - 0x30]
    rsi = t60;

    // 0x18175ea5f: sub rsi, rcx
    rsi = t61;

    // 0x18175ea6c: add r8, rsi
    r8 = t62;

    // 0x18175ea6f: add r8, rdi
    r8 = v4804;

    // 0x18175ea72: imul r8, r12
    r8 = v4812;

    // 0x18175ea76: mov rax, qword ptr [rbp - 0x28]
    rax = v2870;

    // 0x18175ea7d: sub rax, r8
    rax = t63;

    // 0x18175ea8a: add rsi, rax
    rsi = t64;

    // 0x18175ea8d: mov r12, qword ptr [rbp - 0x48]
    r12 = v2794;

    // 0x18175ea94: add rcx, r8
    rcx = t65;

    // 0x18175ea97: imul rsi, qword ptr [rbp - 8]
    rsi = v4844;

    // 0x18175ea9c: add rcx, rsi
    rcx = t66;

    // 0x18175eabb: mov rsi, rax
    rsi = v4897;

    // 0x18175eabe: mov r14, rax
    r14 = v4897;

    // 0x18175eac1: mov rdi, rdx
    rdi = v4173;

    // 0x18175ead8: mov r15, rdx
    r15 = v4173;

    // 0x18175eade: mov rax, r8
    rax = v4884;

    // 0x18175eae7: mov rcx, rdx
    rcx = v4173;

    // 0x18175eb0e: or rdx, rcx
    rdx = v4976;

    // 0x18175eb1b: mov r9, rdx
    r9 = v5032;

    // 0x18175eb1e: xor r9, rax
    r9 = v5039;

    // 0x18175eb25: mov rcx, r9
    rcx = v5050;

    // 0x18175eb2c: mov r8, r9
    r8 = v5050;

    // 0x18175eb47: mov r10, rdx
    r10 = v5032;

    // 0x18175eb4a: xor r10, r9
    r10 = v5090;

    // 0x18175eb51: mov rcx, r10
    rcx = v5101;

    // 0x18175eb58: mov rax, r10
    rax = v5101;

    // 0x18175eb83: mov r10, rdx
    r10 = v5032;

    // 0x18175eb8a: xor r10, r8
    r10 = v5157;

    // 0x18175eb91: mov rcx, r10
    rcx = v5179;

    // 0x18175eb98: mov r11, r10
    r11 = v5179;

    // 0x18175ebbb: or rcx, r9
    rcx = v5150;

    // 0x18175ebcb: mov r9, rdx
    r9 = v5032;

    // 0x18175ebce: xor r9, r8
    r9 = v5251;

    // 0x18175ebd5: mov rcx, r9
    rcx = v5262;

    // 0x18175ebdc: mov r10, r9
    r10 = v5262;

    // 0x18175ebe3: shr r10, cl
    r10 = v5277;

    // 0x18175ec07: mov rdx, rcx
    rdx = v5323;

    // 0x18175ec0a: mov rcx, r14
    rcx = v4901;

    // 0x18175ec0d: mov r10, r12
    r10 = v4852;

    // 0x18175ec13: mov rbx, rcx
    rbx = v5336;

    // 0x18175ec16: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4042;

    // 0x18175ec37: mov r14, qword ptr [rbp - 0x18]
    r14 = v3641;

    // 0x18175ec55: add r8, r9
    r8 = v5395;

    // 0x18175ec58: mov r13, rdx
    r13 = v5330;

    // 0x18175ec5b: imul rbx, rdx
    rbx = v5358;

    // 0x18175ec6f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4105;

    // 0x18175ec7a: mov r11, qword ptr [rbp - 0x40]
    r11 = v2836;

    // 0x18175ec7e: imul rcx, r11
    rcx = v5431;

    // 0x18175ec8f: imul rsi, r13
    rsi = v4916;

    // 0x18175ec9a: mov rcx, r9
    rcx = v5494;

    // 0x18175ec9d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4173;

    // 0x18175ecad: imul rcx, r11
    rcx = v5508;

    // 0x18175ecb1: imul rdx, qword ptr [rbp - 8]
    rdx = v5463;

    // 0x18175ecdc: or rdi, rdx
    rdi = v5547;

    // 0x18175ece3: mov rcx, r10
    rcx = v5334;

    // 0x18175ed24: imul rdi, r13
    rdi = v5632;

    // 0x18175ed33: mov rcx, r9
    rcx = v5494;

    // 0x18175ed39: imul rcx, r11
    rcx = v5684;

    // 0x18175ed40: mov r10, rcx
    r10 = v5692;

    // 0x18175ed50: mov r8, qword ptr [rbp - 0x88]
    r8 = v2986;

    // 0x18175ed57: xor r8, rdi
    r8 = t67;

    // 0x18175ed5a: imul r8, rdi
    r8 = t68;

    // 0x18175ed5e: mov rcx, r8
    rcx = v5725;

    // 0x18175ed61: shr rcx, 0x3c
    rcx = t69;

    // 0x18175ed65: mov r9, r8
    r9 = v5725;

    // 0x18175ed68: shr r9, 0x20
    r9 = t70;

    // 0x18175ed6c: shr r9, cl
    r9 = t71;

    // 0x18175ed8a: xor r9, r8
    r9 = t72;

    // 0x18175ed8d: imul r9, rdi
    r9 = t73;

    // 0x18175ed9b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5032;

    // 0x18175ed9f: xor rsi, rdx
    rsi = v5805;

    // 0x18175eda6: mov rcx, rsi
    rcx = v5816;

    // 0x18175edad: mov rdi, rsi
    rdi = v5816;

    // 0x18175edb7: xor r9, qword ptr [rbp - 0x50]
    r9 = t74;

    // 0x18175edd6: add rax, r9
    rax = t75;

    // 0x18175edd9: imul rax, qword ptr [rbp - 0x80]
    rax = t76;

    // 0x18175edde: sub rdi, rax
    rdi = t77;

    // 0x18175edeb: add r15, rdi
    r15 = t78;

    // 0x18175edee: imul r15, r13
    r15 = v5905;

    // 0x18175edf2: add r15, rax
    r15 = t79;

    // 0x18175edff: mov rax, qword ptr [rbp - 0xd0]
    rax = v3743;

    // 0x18175ee06: mov rdi, rax
    rdi = v5927;

    // 0x18175ee10: mov rcx, rdi
    rcx = v5938;

    // 0x18175ee17: mov rsi, rdi
    rsi = v5938;

    // 0x18175ee2b: mov r9, rax
    r9 = v5927;

    // 0x18175ee2e: mov r10, rax
    r10 = v5927;

    // 0x18175ee38: mov rcx, r9
    rcx = v5980;

    // 0x18175ee3f: mov rax, r9
    rax = v5980;

    // 0x18175ee71: mov rdi, r10
    rdi = v5971;

    // 0x18175ee7b: mov rcx, rdi
    rcx = v6058;

    // 0x18175ee82: mov r8, rdi
    r8 = v6058;

    // 0x18175eead: mov r8, r10
    r8 = v5971;

    // 0x18175eeb7: mov rcx, r8
    rcx = v6125;

    // 0x18175eebe: mov r9, r8
    r9 = v6125;

    // 0x18175eeec: imul r12, qword ptr [rbp - 0x78]
    r12 = t80;

    // 0x18175eef1: mov rbx, r12
    rbx = v6190;

    // 0x18175eef4: mov r14, qword ptr [rbp - 0x58]
    r14 = v5583;

    // 0x18175eef8: sub rbx, r14
    rbx = t81;

    // 0x18175eefb: mov rdx, r11
    rdx = v5457;

    // 0x18175eefe: imul rbx, r11
    rbx = v6198;

    // 0x18175ef02: add rbx, r14
    rbx = t82;

    // 0x18175ef05: mov rax, qword ptr [rbp - 0x10]
    rax = v5756;

    // 0x18175ef09: imul rax, qword ptr [rbp - 8]
    rax = v6220;

    // 0x18175ef1c: sub r14, r15
    r14 = t83;

    // 0x18175ef21: mov r13, qword ptr [rbp - 0x18]
    r13 = v3641;

    // 0x18175ef2e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4760;

    // 0x18175ef3e: mov r9, rcx
    r9 = v6278;

    // 0x18175ef48: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4014;

    // 0x18175ef5c: mov rsi, r10
    rsi = v5971;

    // 0x18175ef66: mov rcx, rsi
    rcx = v6329;

    // 0x18175ef6d: mov r8, rsi
    r8 = v6329;

    // 0x18175ef93: mov rax, r9
    rax = v6285;

    // 0x18175ef96: or rax, rcx
    rax = v6387;

    // 0x18175ef9d: imul r14, rax
    r14 = v6239;

    // 0x18175efa1: mov rax, r8
    rax = v6369;

    // 0x18175efa4: sub rax, r15
    rax = t84;

    // 0x18175efa7: sub rax, r14
    rax = t85;

    // 0x18175efaa: mov rcx, r14
    rcx = v6420;

    // 0x18175efbe: add r14, rax
    r14 = t86;

    // 0x18175efc5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3394;

    // 0x18175efcc: lea r11, [r15 + rax]
    r11 = t87;

    // 0x18175efd0: lea rsi, [rcx + r14]
    rsi = v6442;

    // 0x18175efd4: add r11, rsi
    r11 = t88;

    // 0x18175efd7: add rsi, r15
    rsi = t89;

    // 0x18175efe4: mov r9, qword ptr [rbp - 0x68]
    r9 = v3498;

    // 0x18175efe8: mov rax, r9
    rax = v6493;

    // 0x18175efeb: xor rax, rdi
    rax = v6491;

    // 0x18175eff2: mov rcx, rax
    rcx = v6504;

    // 0x18175eff9: mov rdx, rax
    rdx = v6504;

    // 0x18175f00d: sub r10, rsi
    r10 = t90;

    // 0x18175f021: mov rsi, r9
    rsi = v6493;

    // 0x18175f024: xor rsi, rax
    rsi = v6554;

    // 0x18175f02b: mov rcx, rsi
    rcx = v6565;

    // 0x18175f032: mov rdi, rsi
    rdi = v6565;

    // 0x18175f050: mov rax, r9
    rax = v6493;

    // 0x18175f053: xor rax, r8
    rax = v6612;

    // 0x18175f05a: mov rcx, rax
    rcx = v6623;

    // 0x18175f061: mov rsi, rax
    rsi = v6623;

    // 0x18175f08f: mov rdx, qword ptr [rbp - 8]
    rdx = v3556;

    // 0x18175f093: mov rsi, r13
    rsi = v6249;

    // 0x18175f0a1: imul r10, rsi
    r10 = v6535;

    // 0x18175f0a5: add r11, r10
    r11 = t91;

    // 0x18175f0bc: mov rsi, r9
    rsi = v6493;

    // 0x18175f0bf: mov r8, r9
    r8 = v6493;

    // 0x18175f0c2: xor rsi, r11
    rsi = v6744;

    // 0x18175f0c9: mov rcx, rsi
    rcx = v6757;

    // 0x18175f0d0: mov r9, rsi
    r9 = v6757;

    // 0x18175f0da: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5471;

    // 0x18175f0e1: mov r13, qword ptr [rbp - 0x20]
    r13 = v5528;

    // 0x18175f103: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6222;

    // 0x18175f107: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5775;

    // 0x18175f11f: mov r11, rcx
    r11 = v6848;

    // 0x18175f12c: xor r8, rax
    r8 = v6857;

    // 0x18175f133: mov rcx, r8
    rcx = v6866;

    // 0x18175f13a: mov r9, r8
    r9 = v6866;

    // 0x18175f152: mov rax, r9
    rax = v6906;

    // 0x18175f155: sub rax, r15
    rax = t92;

    // 0x18175f158: sub rax, qword ptr [rbp - 0xf8]
    rax = t93;

    // 0x18175f15f: sub rax, r14
    rax = v6934;

    // 0x18175f162: sub rax, r10
    rax = t94;

    // 0x18175f16f: add rcx, rax
    rcx = t95;

    // 0x18175f172: mov rdi, r11
    rdi = v6855;

    // 0x18175f179: add rcx, qword ptr [rbp - 0x18]
    rcx = v6716;

    // 0x18175f17d: mov rdx, rcx
    rdx = v6974;

    // 0x18175f184: mov rax, qword ptr [rbp - 0x118]
    rax = v3281;

    // 0x18175f18b: or rax, qword ptr [rbp - 0xa8]
    rax = t96;

    // 0x18175f192: mov r10, qword ptr [rbp - 0x110]
    r10 = v3310;

    // 0x18175f199: or r10, rax
    r10 = t97;

    // 0x18175f19c: mov rax, qword ptr [rbp - 0x38]
    rax = v6300;

    // 0x18175f1a0: or rax, qword ptr [rbp - 0x28]
    rax = v6699;

    // 0x18175f1a4: mov r11, qword ptr [rbp - 0x50]
    r11 = v6387;

    // 0x18175f1a8: or r10, r11
    r10 = t98;

    // 0x18175f1ab: or r10, rax
    r10 = t99;

    // 0x18175f1ae: mov r8, rax
    r8 = v7015;

    // 0x18175f1b8: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6278;

    // 0x18175f1bf: or r10, rbx
    r10 = v7031;

    // 0x18175f1c2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5415;

    // 0x18175f1c9: or r10, r13
    r10 = t100;

    // 0x18175f1cc: mov rcx, r10
    rcx = v7062;

    // 0x18175f1cf: or rcx, rdi
    rcx = v7069;

    // 0x18175f1d2: mov r15, rdi
    r15 = v6968;

    // 0x18175f1e3: imul rax, rcx
    rax = t101;

    // 0x18175f1e7: mov rdi, rcx
    rdi = v7071;

    // 0x18175f1f8: add rcx, rax
    rcx = t102;

    // 0x18175f1fb: imul rcx, qword ptr [rbp - 0x120]
    rcx = t103;

    // 0x18175f203: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2673;

    // 0x18175f211: mov rax, qword ptr [rbp - 0xb0]
    rax = v3485;

    // 0x18175f218: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3420;

    // 0x18175f21f: sub rax, rcx
    rax = t104;

    // 0x18175f222: imul rax, r13
    rax = v7152;

    // 0x18175f226: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3743;

    // 0x18175f22d: sub rdx, rcx
    rdx = t105;

    // 0x18175f230: sub rdx, rax
    rdx = t106;

    // 0x18175f233: mov r9, qword ptr [rbp - 0x40]
    r9 = v6402;

    // 0x18175f237: imul rdx, r9
    rdx = v7174;

    // 0x18175f23b: add rdx, rax
    rdx = t107;

    // 0x18175f23e: add rcx, rdx
    rcx = t108;

    // 0x18175f241: mov rax, rcx
    rax = v7196;

    // 0x18175f244: mov rcx, r8
    rcx = v7038;

    // 0x18175f247: or rcx, r15
    rcx = v7206;

    // 0x18175f24a: neg rdx
    rdx = t109;

    // 0x18175f24d: imul rdx, rcx
    rdx = v7215;

    // 0x18175f251: add rdx, rax
    rdx = t110;

    // 0x18175f262: imul rdx, rdi
    rdx = t111;

    // 0x18175f270: add rax, rdx
    rax = t112;

    // 0x18175f281: mov r8, qword ptr [rbp - 0x130]
    r8 = v3433;

    // 0x18175f288: sub rsi, r8
    rsi = t113;

    // 0x18175f28b: imul rsi, r13
    rsi = v7270;

    // 0x18175f28f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3459;

    // 0x18175f296: imul rax, rdi
    rax = t114;

    // 0x18175f29a: sub rdi, r8
    rdi = t115;

    // 0x18175f29d: sub rdi, rsi
    rdi = t116;

    // 0x18175f2a0: imul rdi, r9
    rdi = v7296;

    // 0x18175f2a4: add rdi, rsi
    rdi = t117;

    // 0x18175f2a7: add r8, rdi
    r8 = t118;

    // 0x18175f2aa: neg rdi
    rdi = t119;

    // 0x18175f2ad: imul rdi, rcx
    rdi = v7324;

    // 0x18175f2b1: add rdi, r8
    rdi = t120;

    // 0x18175f2c2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5583;

    // 0x18175f2d8: mov r8, qword ptr [rbp - 0x78]
    r8 = v3446;

    // 0x18175f2dc: lea rsi, [rdi + r8]
    rsi = t121;

    // 0x18175f2e0: mov r9, qword ptr [rbp - 0x80]
    r9 = v3340;

    // 0x18175f2e4: imul rsi, r9
    rsi = t122;

    // 0x18175f2e8: add rcx, rsi
    rcx = t123;

    // 0x18175f2eb: sub rdi, rsi
    rdi = t124;

    // 0x18175f2f8: imul rsi, r8
    rsi = t125;

    // 0x18175f2fc: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4173;

    // 0x18175f303: add r15, rdi
    r15 = t126;

    // 0x18175f306: imul r15, r13
    r15 = v7403;

    // 0x18175f30a: add rcx, r15
    rcx = t127;

    // 0x18175f30d: mov r8, qword ptr [rbp - 0x70]
    r8 = v3192;

    // 0x18175f311: mov r13, qword ptr [rbp - 0x30]
    r13 = v4190;

    // 0x18175f315: add r8, r13
    r8 = t128;

    // 0x18175f318: add r8, rdi
    r8 = t129;

    // 0x18175f31b: add r12, rdi
    r12 = t130;

    // 0x18175f31e: add rdx, rdi
    rdx = v7387;

    // 0x18175f321: add rsi, rdi
    rsi = t131;

    // 0x18175f324: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4884;

    // 0x18175f32b: add rdi, r13
    rdi = t132;

    // 0x18175f32e: sub rdi, r15
    rdi = t133;

    // 0x18175f331: sub r8, r15
    r8 = t134;

    // 0x18175f334: sub r12, r15
    r12 = t135;

    // 0x18175f337: sub rdx, r15
    rdx = t136;

    // 0x18175f33a: sub rsi, r15
    rsi = t137;

    // 0x18175f33d: imul rdi, r11
    rdi = v7477;

    // 0x18175f341: add rcx, rdi
    rcx = t138;

    // 0x18175f344: sub r8, rdi
    r8 = t139;

    // 0x18175f347: sub r12, rdi
    r12 = t140;

    // 0x18175f34a: sub rdx, rdi
    rdx = t141;

    // 0x18175f34d: sub rsi, rdi
    rsi = t142;

    // 0x18175f35a: add r8, rdi
    r8 = t143;

    // 0x18175f361: mov r11, rbx
    r11 = v7051;

    // 0x18175f364: add rcx, r8
    rcx = v7521;

    // 0x18175f367: sub r12, r8
    r12 = v7537;

    // 0x18175f36a: sub rdx, r8
    rdx = v7545;

    // 0x18175f36d: sub rsi, r8
    rsi = v7553;

    // 0x18175f370: mov r15, qword ptr [rbp - 0x38]
    r15 = v6300;

    // 0x18175f378: add rcx, r12
    rcx = v7577;

    // 0x18175f37b: sub rdx, r12
    rdx = v7593;

    // 0x18175f37e: sub rsi, r12
    rsi = v7601;

    // 0x18175f381: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7623;

    // 0x18175f386: add rcx, rdx
    rcx = t144;

    // 0x18175f389: sub rsi, rdx
    rsi = t145;

    // 0x18175f38c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6968;

    // 0x18175f394: add rsi, rcx
    rsi = v7643;

    // 0x18175f3a5: mov r12, r14
    r12 = v7124;

    // 0x18175f3b6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2986;

    // 0x18175f3bd: imul rcx, rsi
    rcx = t146;

    // 0x18175f3c1: imul r10, rsi
    r10 = t147;

    // 0x18175f3cf: imul rdx, r10
    rdx = t148;

    // 0x18175f3d3: add rdx, rcx
    rdx = t149;

    // 0x18175f3e0: imul rcx, rsi
    rcx = t150;

    // 0x18175f3e4: imul r10, rax
    r10 = t151;

    // 0x18175f3e8: add r10, rcx
    r10 = t152;

    // 0x18175f3ef: add r10, rdx
    r10 = v7717;

    // 0x18175f3fc: mov r14, qword ptr [rbp - 0x60]
    r14 = v5032;

    // 0x18175f400: mov rsi, r14
    rsi = v7757;

    // 0x18175f403: xor rsi, rax
    rsi = v7755;

    // 0x18175f40a: mov rcx, rsi
    rcx = v7768;

    // 0x18175f411: mov rdx, rsi
    rdx = v7768;

    // 0x18175f42d: xor r14, rdi
    r14 = v7808;

    // 0x18175f434: mov rcx, r14
    rcx = v7817;

    // 0x18175f43b: mov r8, r14
    r8 = v7817;

    // 0x18175f470: mov rcx, rax
    rcx = v7886;

    // 0x18175f480: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x18175f4ae: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3472;

    // 0x18175f4b5: lea rdx, [r10 + rdi]
    rdx = t153;

    // 0x18175f4c7: add rdx, r8
    rdx = t154;

    // 0x18175f4ca: imul rdx, r9
    rdx = t155;

    // 0x18175f4ce: mov rbx, rdx
    rbx = v7964;

    // 0x18175f4d5: mov rdx, r9
    rdx = v7373;

    // 0x18175f4e9: sub r8, rbx
    r8 = t156;

    // 0x18175f4ec: add r10, r8
    r10 = t157;

    // 0x18175f4ef: add r14, r10
    r14 = t158;

    // 0x18175f4f2: add r14, rax
    r14 = t159;

    // 0x18175f4f5: mov r12, r14
    r12 = v8044;

    // 0x18175f502: imul r9, rdi
    r9 = t160;

    // 0x18175f506: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3498;

    // 0x18175f50a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4884;

    // 0x18175f511: sub rsi, rcx
    rsi = v8062;

    // 0x18175f514: imul rsi, qword ptr [rbp - 0x50]
    rsi = v8064;

    // 0x18175f519: mov rax, qword ptr [rbp - 0x70]
    rax = v3192;

    // 0x18175f51d: sub rax, rcx
    rax = v8076;

    // 0x18175f520: add rax, qword ptr [rbp - 0x30]
    rax = t161;

    // 0x18175f524: sub rax, rsi
    rax = t162;

    // 0x18175f531: add rax, rdi
    rax = t163;

    // 0x18175f538: add rax, rsi
    rax = v8072;

    // 0x18175f549: add rcx, rax
    rcx = v8116;

    // 0x18175f556: imul rax, qword ptr [rbp - 0xa8]
    rax = v8157;

    // 0x18175f56c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3394;

    // 0x18175f576: imul rax, rdx
    rax = t164;

    // 0x18175f57a: add rcx, rax
    rcx = t165;

    // 0x18175f58b: sub r11, rcx
    r11 = t166;

    // 0x18175f58e: mov rsi, r15
    rsi = v7609;

    // 0x18175f595: add rax, r11
    rax = v8192;

    // 0x18175f5a2: sub r14, rax
    r14 = t167;

    // 0x18175f5a5: mov rcx, qword ptr [rbp - 8]
    rcx = v6906;

    // 0x18175f5a9: sub rcx, rax
    rcx = t168;

    // 0x18175f5ac: mov r15, qword ptr [rbp - 0x28]
    r15 = v6699;

    // 0x18175f5b0: imul r14, r15
    r14 = v8241;

    // 0x18175f5b8: sub rcx, r14
    rcx = t169;

    // 0x18175f5c5: add rax, rcx
    rax = t170;

    // 0x18175f5d6: imul rax, rdx
    rax = t171;

    // 0x18175f5da: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5415;

    // 0x18175f5e1: imul r12, rcx
    r12 = v8052;

    // 0x18175f5f3: add r14, rax
    r14 = t172;

    // 0x18175f5f6: imul r14, rcx
    r14 = v8330;

    // 0x18175f5fa: add r9, r10
    r9 = t173;

    // 0x18175f5fd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3485;

    // 0x18175f604: lea rdx, [r10 + rcx]
    rdx = t174;

    // 0x18175f608: sub rdx, r12
    rdx = t175;

    // 0x18175f60b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6402;

    // 0x18175f60f: imul rdx, rcx
    rdx = v8354;

    // 0x18175f613: sub rax, r14
    rax = t176;

    // 0x18175f620: add r10, rax
    r10 = t177;

    // 0x18175f623: imul r10, rcx
    r10 = v8378;

    // 0x18175f627: sub rax, r10
    rax = t178;

    // 0x18175f634: add r12, rax
    r12 = t179;

    // 0x18175f63b: sub rax, r12
    rax = v8390;

    // 0x18175f648: add rsi, rax
    rsi = t180;

    // 0x18175f64b: imul rsi, r15
    rsi = v8422;

    // 0x18175f64f: sub rax, rsi
    rax = t181;

    // 0x18175f65c: add rdi, rax
    rdi = t182;

    // 0x18175f663: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6968;

    // 0x18175f681: mov r13, qword ptr [rbp - 8]
    r13 = v8286;

    // 0x18175f691: or rcx, r15
    rcx = v8259;

    // 0x18175f694: add r8, qword ptr [rbp - 0x78]
    r8 = t183;

    // 0x18175f698: mov r15, qword ptr [rbp - 0x80]
    r15 = v8313;

    // 0x18175f69c: sub r9, r15
    r9 = t184;

    // 0x18175f69f: sub r9, rdx
    r9 = t185;

    // 0x18175f6a2: mov r13, qword ptr [rbp - 0x38]
    r13 = v6300;

    // 0x18175f6aa: sub r8, r15
    r8 = t186;

    // 0x18175f6ad: sub r8, rdx
    r8 = t187;

    // 0x18175f6b0: sub r8, r9
    r8 = v8544;

    // 0x18175f6b3: imul r8, rcx
    r8 = v8552;

    // 0x18175f6b7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7964;

    // 0x18175f6bb: add rcx, qword ptr [rbp - 0x88]
    rcx = t188;

    // 0x18175f6c2: add rcx, r15
    rcx = t189;

    // 0x18175f6c5: add rcx, rdx
    rcx = t190;

    // 0x18175f6c8: add rcx, r9
    rcx = v8582;

    // 0x18175f6cb: mov rdx, rcx
    rdx = v8590;

    // 0x18175f6d8: add rcx, rdx
    rcx = t191;

    // 0x18175f6db: add rcx, r8
    rcx = t192;

    // 0x18175f6de: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2673;

    // 0x18175f6f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v7071;

    // 0x18175f6fa: imul rcx, r9
    rcx = t193;

    // 0x18175f708: add rdx, rcx
    rdx = t194;

    // 0x18175f70b: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t195;

    // 0x18175f724: imul rcx, r9
    rcx = t196;

    // 0x18175f732: add rdx, rcx
    rdx = t197;

    // 0x18175f735: imul rdx, qword ptr [rbp - 0x150]
    rdx = t198;

    // 0x18175f744: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8130;

    // 0x18175f74c: add rbx, rcx
    rbx = v8697;

    // 0x18175f756: add rax, qword ptr [rbp - 0xf0]
    rax = v3511;

    // 0x18175f764: add r11, qword ptr [rbp - 0x70]
    r11 = v8196;

    // 0x18175f768: add r11, qword ptr [rbp - 0x68]
    r11 = t199;

    // 0x18175f776: add rax, r11
    rax = t200;

    // 0x18175f779: add rax, qword ptr [rbp - 8]
    rax = v8761;

    // 0x18175f79c: add rcx, rax
    rcx = v8794;

    // 0x18175f7be: add rcx, rax
    rcx = v8821;

    // 0x18175f7c8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5845;

    // 0x18175f7cf: mov r9, qword ptr [rbp - 0x98]
    r9 = v6369;

    // 0x18175f7d6: sub r9, rcx
    r9 = t201;

    // 0x18175f7e3: add rax, r9
    rax = t202;

    // 0x18175f7ea: add rcx, qword ptr [rbp - 0xb8]
    rcx = t203;

    // 0x18175f7f1: mov rdx, rcx
    rdx = v8868;

    // 0x18175f7fe: add rcx, rdx
    rcx = t204;

    // 0x18175f801: add rcx, rax
    rcx = v8880;

    // 0x18175f80b: add r14, qword ptr [rbp - 0x148]
    r14 = t205;

    // 0x18175f812: add r14, r10
    r14 = t206;

    // 0x18175f815: add r14, r12
    r14 = v8915;

    // 0x18175f818: add r14, rsi
    r14 = t207;

    // 0x18175f81b: add r14, rdi
    r14 = v8931;

    // 0x18175f828: add rax, r14
    rax = t208;

    // 0x18175f82b: add rax, qword ptr [rbp - 0x10]
    rax = t209;

    // 0x18175f82f: mov r12, r8
    r12 = v8618;

    // 0x18175f839: pop rbp
    rbp = v2057;

    // 0x180eaf061: mov rbp, rsp
    rbp = v8980;

    // 0x180eaf06b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180eaf073: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180eaf07b: mov r14, qword ptr [r12 + 0x198]
    r14 = v8769;

    // 0x180eaf08d: xor rdi, r14
    rdi = t210;

    // 0x180eaf09f: seta sil
    rsi = t211;

    // 0x180eaf0a3: mov r9, rsi
    r9 = v9034;

    // 0x180eaf0b4: mov r8, rsi
    r8 = v9051;

    // 0x180eaf0b7: sub r8, rdi
    r8 = t212;

    // 0x180eaf0c4: add rcx, r8
    rcx = t213;

    // 0x180eaf0c7: imul rcx, r9
    rcx = t214;

    // 0x180eaf0ec: seta r9b
    r9 = t215;

    // 0x180eaf0f0: mov r10, r9
    r10 = v9114;

    // 0x180eaf0f7: add rax, qword ptr [r12 + 0x120]
    rax = t216;

    // 0x180eaf10d: xor r9, r14
    r9 = t217;

    // 0x180eaf110: add rcx, rdi
    rcx = t218;

    // 0x180eaf113: lea rdi, [rdx + rcx]
    rdi = t219;

    // 0x180eaf121: add r8, r9
    r8 = t220;

    // 0x180eaf124: mov r9, rax
    r9 = v9129;

    // 0x180eaf127: sub r9, rdi
    r9 = t221;

    // 0x180eaf12a: add r8, r9
    r8 = t222;

    // 0x180eaf12d: imul r8, r10
    r8 = t223;

    // 0x180eaf151: seta al
    rax = t224;

    // 0x180eaf162: xor r9, r14
    r9 = t225;

    // 0x180eaf165: sub r9, rcx
    r9 = t226;

    // 0x180eaf168: sub r9, r8
    r9 = t227;

    // 0x180eaf175: add r10, r9
    r10 = t228;

    // 0x180eaf178: add r8, rdi
    r8 = t229;

    // 0x180eaf17b: mov r13, qword ptr [r12 + 0xb8]
    r13 = v7747;

    // 0x180eaf183: imul r10, rax
    r10 = t230;

    // 0x180eaf191: mov r11, r13
    r11 = v9286;

    // 0x180eaf194: xor r11, r9
    r11 = t231;

    // 0x180eaf197: imul r11, r9
    r11 = t232;

    // 0x180eaf19b: mov rcx, r11
    rcx = v9303;

    // 0x180eaf19e: shr rcx, 0x3c
    rcx = t233;

    // 0x180eaf1a2: mov rdi, r11
    rdi = v9303;

    // 0x180eaf1a5: shr rdi, 0x20
    rdi = t234;

    // 0x180eaf1a9: shr rdi, cl
    rdi = t235;

    // 0x180eaf1ac: add r8, r10
    r8 = t236;

    // 0x180eaf1af: xor rdi, r11
    rdi = t237;

    // 0x180eaf1b2: imul rdi, r9
    rdi = t238;

    // 0x180eaf1c0: mov r10, r13
    r10 = v9286;

    // 0x180eaf1c3: xor r10, r9
    r10 = t239;

    // 0x180eaf1c6: imul r10, r9
    r10 = t240;

    // 0x180eaf1ca: mov rcx, r10
    rcx = v9362;

    // 0x180eaf1cd: shr rcx, 0x3c
    rcx = t241;

    // 0x180eaf1d1: mov r11, r10
    r11 = v9362;

    // 0x180eaf1d4: shr r11, 0x20
    r11 = t242;

    // 0x180eaf1d8: shr r11, cl
    r11 = t243;

    // 0x180eaf1db: xor r11, r10
    r11 = t244;

    // 0x180eaf1de: imul r11, r9
    r11 = t245;

    // 0x180eaf1e2: xor r11, rdi
    r11 = t246;

    // 0x180eaf1ef: xor r9, r11
    r9 = t247;

    // 0x180eaf1fc: mov r11, r13
    r11 = v9286;

    // 0x180eaf1ff: xor r11, r10
    r11 = t248;

    // 0x180eaf202: imul r11, r10
    r11 = t249;

    // 0x180eaf206: mov rcx, r11
    rcx = v9429;

    // 0x180eaf209: shr rcx, 0x3c
    rcx = t250;

    // 0x180eaf20d: mov rbx, r11
    rbx = v9429;

    // 0x180eaf210: shr rbx, 0x20
    rbx = t251;

    // 0x180eaf214: shr rbx, cl
    rbx = t252;

    // 0x180eaf217: xor rbx, r11
    rbx = t253;

    // 0x180eaf21a: imul rbx, r10
    rbx = t254;

    // 0x180eaf21e: xor rbx, rdi
    rbx = t255;

    // 0x180eaf22b: xor rcx, rbx
    rcx = t256;

    // 0x180eaf230: or rcx, r9
    rcx = t257;

    // 0x180eaf233: sete bl
    rbx = t258;

    // 0x180eaf240: mov r10, r13
    r10 = v9286;

    // 0x180eaf24a: xor r10, r9
    r10 = t259;

    // 0x180eaf24d: imul r10, r9
    r10 = t260;

    // 0x180eaf251: mov rcx, r10
    rcx = v9523;

    // 0x180eaf254: shr rcx, 0x3c
    rcx = t261;

    // 0x180eaf258: mov r11, r10
    r11 = v9523;

    // 0x180eaf25b: shr r11, 0x20
    r11 = t262;

    // 0x180eaf25f: shr r11, cl
    r11 = t263;

    // 0x180eaf262: xor r11, r10
    r11 = t264;

    // 0x180eaf265: imul r11, r9
    r11 = t265;

    // 0x180eaf269: xor r11, rdi
    r11 = t266;

    // 0x180eaf27e: sete al
    rax = t267;

    // 0x180eaf281: and eax, ebx
    rax = t268;

    // 0x180eaf291: imul rcx, rax
    rcx = t269;

    // 0x180eaf295: add rcx, qword ptr [r12 + 0x50]
    rcx = t270;

    // 0x180eaf2a1: mov rcx, qword ptr [r12]
    rcx = v6982;

    // 0x180eaf2ac: mov rax, qword ptr [r12 + 0x38]
    rax = v7227;

    // 0x180eaf2b8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7665;

    // 0x180eaf2c4: mov r9, qword ptr [r12 + 0xa0]
    r9 = v7284;

    // 0x180eaf2d3: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8610;

    // 0x180eaf2e2: mov rax, qword ptr [r12 + 0xf0]
    rax = v8649;

    // 0x180eaf300: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180eaf30c: mov r15, qword ptr [r12 + 0x170]
    r15 = v8705;

    // 0x180eaf314: mov rax, qword ptr [r12 + 0x78]
    rax = v7336;

    // 0x180eaf338: xor rcx, r14
    rcx = t271;

    // 0x180eaf33b: sub rsi, rcx
    rsi = t272;

    // 0x180eaf348: add r8, rsi
    r8 = t273;

    // 0x180eaf34b: mov bl, byte ptr [rbp - 0x38]
    rbx = t274;

    // 0x180eaf34e: mov r10, qword ptr [rbp - 0x20]
    r10 = v9230;

    // 0x180eaf352: or bl, r10b
    rbx = t275;

    // 0x180eaf355: movzx esi, bl
    rsi = t276;

    // 0x180eaf358: imul r8, rsi
    r8 = t277;

    // 0x180eaf35c: add rcx, rdx
    rcx = t278;

    // 0x180eaf35f: add rcx, r8
    rcx = t279;

    // 0x180eaf37a: xor rcx, r14
    rcx = t280;

    // 0x180eaf387: add rcx, rdx
    rcx = t281;

    // 0x180eaf394: add rsi, rcx
    rsi = t282;

    // 0x180eaf3a1: xor rcx, r14
    rcx = t283;

    // 0x180eaf3a4: add rcx, rdx
    rcx = t284;

    // 0x180eaf3a7: imul rsi, qword ptr [rbp - 0x28]
    rsi = t285;

    // 0x180eaf3ac: add r8, rsi
    r8 = t286;

    // 0x180eaf3b3: sub rcx, rsi
    rcx = t287;

    // 0x180eaf3c0: add rdx, rcx
    rdx = t288;

    // 0x180eaf3d1: xor rcx, r14
    rcx = t289;

    // 0x180eaf3d4: mov rsi, r9
    rsi = v9667;

    // 0x180eaf3d7: sub rsi, rcx
    rsi = t290;

    // 0x180eaf3e4: add r8, rsi
    r8 = t291;

    // 0x180eaf3f1: add rsi, rcx
    rsi = t292;

    // 0x180eaf3f4: imul r8, r10
    r8 = t293;

    // 0x180eaf3f8: mov rdx, r10
    rdx = v9780;

    // 0x180eaf405: xor r13, r10
    r13 = t294;

    // 0x180eaf408: imul r13, r10
    r13 = t295;

    // 0x180eaf40c: mov rcx, r13
    rcx = v9986;

    // 0x180eaf40f: shr rcx, 0x3c
    rcx = t296;

    // 0x180eaf413: mov r9, r13
    r9 = v9986;

    // 0x180eaf416: shr r9, 0x20
    r9 = t297;

    // 0x180eaf41a: shr r9, cl
    r9 = t298;

    // 0x180eaf41d: add rsi, r8
    rsi = t299;

    // 0x180eaf420: xor r9, r13
    r9 = t300;

    // 0x180eaf423: imul r9, r10
    r9 = t301;

    // 0x180eaf427: xor r9, rdi
    r9 = t302;

    // 0x180eaf434: mov r11, r15
    r11 = v9732;

    // 0x180eaf437: xor r11, r10
    r11 = v10041;

    // 0x180eaf43e: mov rcx, r11
    rcx = v10052;

    // 0x180eaf445: mov rdi, r11
    rdi = v10052;

    // 0x180eaf459: add r8, r9
    r8 = t303;

    // 0x180eaf46d: mov r11, r15
    r11 = v9732;

    // 0x180eaf470: xor r11, r10
    r11 = v10102;

    // 0x180eaf477: mov rcx, r11
    rcx = v10113;

    // 0x180eaf47e: mov r9, r11
    r9 = v10113;

    // 0x180eaf485: shr r9, cl
    r9 = v10128;

    // 0x180eaf49c: mov r11, r15
    r11 = v9732;

    // 0x180eaf49f: xor r11, r10
    r11 = v10160;

    // 0x180eaf4a6: mov rcx, r11
    rcx = v10171;

    // 0x180eaf4ad: mov rbx, r11
    rbx = v10171;

    // 0x180eaf4e5: imul r9, qword ptr [rbp - 0x80]
    r9 = t304;

    // 0x180eaf4ee: add rax, r9
    rax = t305;

    // 0x180eaf4f8: mov rax, qword ptr [rbp - 0x10]
    rax = v9913;

    // 0x180eaf4fc: imul rax, rdx
    rax = t306;

    // 0x180eaf504: imul r8, qword ptr [rbp - 0x30]
    r8 = t307;

    // 0x180eaf509: mov r13, r14
    r13 = v9006;

    // 0x180eaf50c: mov eax, r13d
    rax = t308;

    // 0x180eaf50f: xor al, 1
    rax = t309;

    // 0x180eaf514: mov eax, r13d
    rax = t310;

    // 0x180eaf517: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9034;

    // 0x180eaf51b: and eax, edx
    rax = t311;

    // 0x180eaf52b: sub r9, r8
    r9 = t312;

    // 0x180eaf52e: imul r9, rax
    r9 = t313;

    // 0x180eaf542: mov r11, r15
    r11 = v9732;

    // 0x180eaf545: xor r11, r10
    r11 = v10356;

    // 0x180eaf54c: mov rcx, r11
    rcx = v10367;

    // 0x180eaf553: mov r14, r11
    r14 = v10367;

    // 0x180eaf57b: mov rbx, rax
    rbx = v10438;

    // 0x180eaf588: mov r11, r15
    r11 = v9732;

    // 0x180eaf58b: xor r11, r10
    r11 = v10442;

    // 0x180eaf592: mov rcx, r11
    rcx = v10453;

    // 0x180eaf599: mov r14, r11
    r14 = v10453;

    // 0x180eaf5bd: add r9, r8
    r9 = t314;

    // 0x180eaf5c0: mov rax, r14
    rax = v10513;

    // 0x180eaf5c3: sub rax, r9
    rax = t315;

    // 0x180eaf5d0: add rcx, rax
    rcx = t316;

    // 0x180eaf5d7: add rcx, r9
    rcx = v10531;

    // 0x180eaf5da: mov r14, rcx
    r14 = v10563;

    // 0x180eaf5e7: mov r9, r15
    r9 = v9732;

    // 0x180eaf5ea: xor r9, r8
    r9 = v10573;

    // 0x180eaf5f1: mov rcx, r9
    rcx = v10584;

    // 0x180eaf5f8: mov rdi, r9
    rdi = v10584;

    // 0x180eaf60c: mov r11, r15
    r11 = v9732;

    // 0x180eaf60f: xor r11, r10
    r11 = v10613;

    // 0x180eaf616: mov rcx, r11
    rcx = v10624;

    // 0x180eaf61d: mov rax, r11
    rax = v10624;

    // 0x180eaf64f: mov r9, r15
    r9 = v9732;

    // 0x180eaf652: xor r9, rdi
    r9 = v10691;

    // 0x180eaf659: mov rcx, r9
    rcx = v10702;

    // 0x180eaf660: mov r10, r9
    r10 = v10702;

    // 0x180eaf681: mov ebx, r13d
    rbx = t317;

    // 0x180eaf684: mov r10, qword ptr [rbp - 0x28]
    r10 = v9114;

    // 0x180eaf688: and bl, r10b
    rbx = t318;

    // 0x180eaf695: sub r11, r14
    r11 = t319;

    // 0x180eaf698: movzx edx, bl
    rdx = t320;

    // 0x180eaf69f: imul r11, rdx
    r11 = t321;

    // 0x180eaf6a6: sete bl
    rbx = t322;

    // 0x180eaf6b3: mov r8, r15
    r8 = v9732;

    // 0x180eaf6ba: xor r8, rdi
    r8 = v10808;

    // 0x180eaf6c1: mov rcx, r8
    rcx = v10830;

    // 0x180eaf6c8: mov r9, r8
    r9 = v10830;

    // 0x180eaf6d2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9884;

    // 0x180eaf6d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10274;

    // 0x180eaf6de: and bl, r10b
    rbx = t322;

    // 0x180eaf705: mov r9, rdx
    r9 = v10915;

    // 0x180eaf712: xor r15, rdx
    r15 = v10924;

    // 0x180eaf719: mov rcx, r15
    rcx = v10933;

    // 0x180eaf724: mov rdi, r15
    rdi = v10933;

    // 0x180eaf73c: mov rax, rdi
    rax = v10984;

    // 0x180eaf73f: sub rax, r14
    rax = t323;

    // 0x180eaf742: mov r10, r14
    r10 = v10571;

    // 0x180eaf753: sub rax, r11
    rax = t324;

    // 0x180eaf760: add rbx, rax
    rbx = t325;

    // 0x180eaf76d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v9738;

    // 0x180eaf774: mov rdx, r8
    rdx = v11056;

    // 0x180eaf777: xor rdx, rax
    rdx = v11054;

    // 0x180eaf77e: mov rcx, rdx
    rcx = v11067;

    // 0x180eaf785: mov r15, rdx
    r15 = v11067;

    // 0x180eaf79c: mov rdi, r8
    rdi = v11056;

    // 0x180eaf79f: xor rdi, rsi
    rdi = v11103;

    // 0x180eaf7a6: mov rcx, rdi
    rcx = v11114;

    // 0x180eaf7ad: mov rdx, rdi
    rdx = v11114;

    // 0x180eaf7cf: mov rsi, r8
    rsi = v11056;

    // 0x180eaf7d2: xor rsi, rax
    rsi = v11165;

    // 0x180eaf7d9: mov rcx, rsi
    rcx = v11176;

    // 0x180eaf7e0: mov rdi, rsi
    rdi = v11176;

    // 0x180eaf819: mov r14, r9
    r14 = v10922;

    // 0x180eaf823: mov edx, r13d
    rdx = t326;

    // 0x180eaf82d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9230;

    // 0x180eaf831: and dl, sil
    rdx = t327;

    // 0x180eaf834: lea r9, [r11 + rbx]
    r9 = v10795;

    // 0x180eaf838: add r9, r10
    r9 = t328;

    // 0x180eaf849: sub rdi, r9
    rdi = t329;

    // 0x180eaf84c: movzx edx, dl
    rdx = t330;

    // 0x180eaf84f: imul rdi, rdx
    rdi = t331;

    // 0x180eaf85a: mov r11, rdx
    r11 = v11325;

    // 0x180eaf877: mov rsi, r8
    rsi = v11056;

    // 0x180eaf87a: xor rsi, rdx
    rsi = v11371;

    // 0x180eaf881: mov rcx, rsi
    rcx = v11382;

    // 0x180eaf888: mov rdi, rsi
    rdi = v11382;

    // 0x180eaf88f: shr rdi, cl
    rdi = v11397;

    // 0x180eaf8c4: xor rax, r13
    rax = t332;

    // 0x180eaf8c7: add rax, qword ptr [rbp - 0x60]
    rax = t333;

    // 0x180eaf8cb: mov r9, qword ptr [rbp - 0x68]
    r9 = v9719;

    // 0x180eaf8d3: mov rsi, r8
    rsi = v11056;

    // 0x180eaf8d6: sub r9, r8
    r9 = v11480;

    // 0x180eaf8d9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10484;

    // 0x180eaf8e0: mov rcx, r8
    rcx = v11503;

    // 0x180eaf8e3: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10315;

    // 0x180eaf8e7: or rcx, rbx
    rcx = v11507;

    // 0x180eaf8ea: imul rcx, r9
    rcx = t334;

    // 0x180eaf8ee: sub rax, rsi
    rax = v11472;

    // 0x180eaf8f1: mov rdx, rsi
    rdx = v11493;

    // 0x180eaf8f4: sub rax, rcx
    rax = t335;

    // 0x180eaf901: add rsi, rax
    rsi = t336;

    // 0x180eaf904: mov al, byte ptr [rbp - 0x50]
    rax = t337;

    // 0x180eaf90a: or al, byte ptr [rbp - 0x38]
    rax = t338;

    // 0x180eaf90d: movzx r13d, al
    r13 = t339;

    // 0x180eaf911: and r13d, 1
    r13 = t340;

    // 0x180eaf915: mov r10, r14
    r10 = v11256;

    // 0x180eaf918: or r10, r11
    r10 = v11342;

    // 0x180eaf91b: mov rax, qword ptr [rbp - 0x18]
    rax = v10782;

    // 0x180eaf91f: imul rsi, rax
    rsi = t341;

    // 0x180eaf927: or rax, rbx
    rax = t342;

    // 0x180eaf92a: or rax, r8
    rax = v11604;

    // 0x180eaf92d: mov r14, r8
    r14 = v11503;

    // 0x180eaf930: or rax, r10
    rax = t343;

    // 0x180eaf937: mov r12, qword ptr [rbp - 0x20]
    r12 = v11445;

    // 0x180eaf93b: or r10, r12
    r10 = v11580;

    // 0x180eaf93e: sub r9, rcx
    r9 = t344;

    // 0x180eaf941: sub r9, rsi
    r9 = t345;

    // 0x180eaf944: imul r9, r10
    r9 = t346;

    // 0x180eaf94c: mov rax, qword ptr [rbp - 0x40]
    rax = v9732;

    // 0x180eaf950: sub rax, rdx
    rax = v11678;

    // 0x180eaf953: or r10, r13
    r10 = t347;

    // 0x180eaf964: imul rdi, qword ptr [rbp - 0x30]
    rdi = t348;

    // 0x180eaf96d: lea rax, [rcx + rdx]
    rax = v11516;

    // 0x180eaf975: add r10, rdx
    r10 = v11528;

    // 0x180eaf978: mov rax, rdx
    rax = v11528;

    // 0x180eaf985: xor rax, r11
    rax = v11745;

    // 0x180eaf98c: mov rcx, rax
    rcx = v11754;

    // 0x180eaf993: mov rdx, rax
    rdx = v11754;

    // 0x180eaf9a7: add r9, rdi
    r9 = t349;

    // 0x180eaf9aa: imul r9, rbx
    r9 = t350;

    // 0x180eaf9ae: sub rdi, r9
    rdi = t351;

    // 0x180eaf9bb: add rcx, rdi
    rcx = t352;

    // 0x180eaf9c6: sub rdi, rcx
    rdi = v11797;

    // 0x180eaf9d3: add r8, rdi
    r8 = t353;

    // 0x180eaf9d6: imul r8, qword ptr [rbp - 0x18]
    r8 = t354;

    // 0x180eaf9e9: sub rdx, qword ptr [rbp - 0xb0]
    rdx = t355;

    // 0x180eaf9f0: sub rdx, qword ptr [rbp - 0xb8]
    rdx = t356;

    // 0x180eaf9f7: sub rdx, qword ptr [rbp - 0xc0]
    rdx = v11889;

    // 0x180eaf9fe: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11327;

    // 0x180eafa05: sub rdx, r11
    rdx = t357;

    // 0x180eafa12: add rax, rdx
    rax = t358;

    // 0x180eafa15: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11294;

    // 0x180eafa19: add rsi, qword ptr [rbp - 0x88]
    rsi = t359;

    // 0x180eafa20: add rsi, r11
    rsi = t360;

    // 0x180eafa31: add rsi, rdx
    rsi = t361;

    // 0x180eafa34: add rsi, rax
    rsi = v11949;

    // 0x180eafa45: imul rax, rbx
    rax = t362;

    // 0x180eafa53: add r11, rax
    r11 = t363;

    // 0x180eafa56: add r11, qword ptr [rbp - 0x58]
    r11 = t364;

    // 0x180eafa5e: add rax, qword ptr [rbp - 0x48]
    rax = t365;

    // 0x180eafa62: sub rax, r11
    rax = v12004;

    // 0x180eafa6f: add r15, rax
    r15 = t366;

    // 0x180eafa72: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10922;

    // 0x180eafa7d: sub rdi, r8
    rdi = t367;

    // 0x180eafa80: lea rax, [rdi + rdx]
    rax = t368;

    // 0x180eafa84: add rax, 0x1e252
    rax = t369;

    // 0x180eafa92: or rcx, r13
    rcx = v11571;

    // 0x180eafa95: mov rax, qword ptr [rbp - 0xf8]
    rax = v9641;

    // 0x180eafa9c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9693;

    // 0x180eafaa3: sub rax, rdx
    rax = t370;

    // 0x180eafaa6: movzx r14d, byte ptr [rbp - 1]
    r14 = t371;

    // 0x180eafaab: and r14d, ecx
    r14 = t372;

    // 0x180eafaae: and r14d, 1
    r14 = t373;

    // 0x180eafab2: or r14d, r12d
    r14 = t373;

    // 0x180eafab5: imul rax, r14
    rax = t374;

    // 0x180eafab9: add rax, rdx
    rax = t375;

    // 0x180eafabc: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8965;

    // 0x180eafad1: mov r8, qword ptr [rbp - 0x80]
    r8 = v9654;

    // 0x180eafad5: imul r13, r8
    r13 = t376;

    // 0x180eafad9: mov rax, rcx
    rax = v12069;

    // 0x180eafadc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10253;

    // 0x180eafae3: imul rax, rdx
    rax = t377;

    // 0x180eafae7: add r13, rax
    r13 = t378;

    // 0x180eafaea: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10238;

    // 0x180eafaee: sub rsi, rax
    rsi = t379;

    // 0x180eafaf1: sub rdx, rax
    rdx = t380;

    // 0x180eafaf4: mov rax, rdx
    rax = v12185;

    // 0x180eafaf7: mov rdx, rsi
    rdx = v12177;

    // 0x180eafafa: mov rsi, qword ptr [rbp - 0x98]
    rsi = v11325;

    // 0x180eafb01: imul rdx, rsi
    rdx = t381;

    // 0x180eafb05: add r13, rdx
    r13 = t382;

    // 0x180eafb08: sub rax, rdx
    rax = t383;

    // 0x180eafb0f: add rax, r13
    rax = v12203;

    // 0x180eafb16: mov r13, qword ptr [rbp - 0xe0]
    r13 = v9667;

    // 0x180eafb1d: mov rdx, r8
    rdx = v12153;

    // 0x180eafb20: sub rdx, r13
    rdx = t384;

    // 0x180eafb23: imul rcx, rdx
    rcx = t385;

    // 0x180eafb27: mov r8, qword ptr [rbp - 0x60]
    r8 = v11480;

    // 0x180eafb2b: sub r8, r13
    r8 = t386;

    // 0x180eafb2e: sub r8, rcx
    r8 = t387;

    // 0x180eafb31: sub rdx, rcx
    rdx = t388;

    // 0x180eafb34: lea rax, [rcx + r13]
    rax = t389;

    // 0x180eafb38: imul r8, rsi
    r8 = t390;

    // 0x180eafb3c: add rax, r8
    rax = t391;

    // 0x180eafb3f: mov rcx, rdx
    rcx = v12276;

    // 0x180eafb42: sub rcx, r8
    rcx = t392;

    // 0x180eafb49: add rcx, rax
    rcx = v12290;

    // 0x180eafb4c: mov rdx, rbx
    rdx = v12127;

    // 0x180eafb56: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9706;

    // 0x180eafb5d: sub r13, rcx
    r13 = t393;

    // 0x180eafb60: mov rax, qword ptr [rbp - 0x50]
    rax = v11620;

    // 0x180eafb64: or rax, r12
    rax = v12343;

    // 0x180eafb67: mov rbx, r12
    rbx = v11638;

    // 0x180eafb6a: imul r13, rax
    r13 = t394;

    // 0x180eafb6e: mov r8, rax
    r8 = v12345;

    // 0x180eafb71: add r13, rcx
    r13 = t395;

    // 0x180eafb7b: mov rax, qword ptr [rbp - 0xe8]
    rax = v9286;

    // 0x180eafb82: mov r12, qword ptr [rbp - 0x108]
    r12 = v9680;

    // 0x180eafb89: sub r12, rax
    r12 = t396;

    // 0x180eafb8c: imul r12, r14
    r12 = t397;

    // 0x180eafb90: add r12, rax
    r12 = t398;

    // 0x180eafba4: xor rax, qword ptr [rbp - 0xa0]
    rax = t399;

    // 0x180eafbab: sub rcx, rax
    rcx = t400;

    // 0x180eafbae: mov r14, rcx
    r14 = v12423;

    // 0x180eafbbb: add rcx, r14
    rcx = t401;

    // 0x180eafbbe: imul rcx, r8
    rcx = t402;

    // 0x180eafbcc: add r8, rax
    r8 = t403;

    // 0x180eafbcf: add r8, rcx
    r8 = t404;

    // 0x180eafbd9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11722;

    // 0x180eafbdd: add rcx, qword ptr [rbp - 0x38]
    rcx = t405;

    // 0x180eafbe1: mov rax, qword ptr [rbp - 0x68]
    rax = v11663;

    // 0x180eafbe5: add rax, rcx
    rax = t406;

    // 0x180eafbf6: mov r12, rdx
    r12 = v12320;

    // 0x180eafc03: imul rax, qword ptr [rbp - 0x70]
    rax = t407;

    // 0x180eafc08: add rax, qword ptr [rbp - 0x88]
    rax = t408;

    // 0x180eafc0f: add rax, r11
    rax = v12526;

    // 0x180eafc1c: add rcx, rax
    rcx = t409;

    // 0x180eafc1f: add rcx, r15
    rcx = v12544;

    // 0x180eafc29: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12054;

    // 0x180eafc2d: sub rdi, rdx
    rdi = v12036;

    // 0x180eafc3a: add rax, rdi
    rax = t410;

    // 0x180eafc3d: imul rax, rsi
    rax = t411;

    // 0x180eafc41: sub rdi, rax
    rdi = t412;

    // 0x180eafc4e: add rcx, rdi
    rcx = t413;

    // 0x180eafc55: add r9, qword ptr [rbp - 0x110]
    r9 = t414;

    // 0x180eafc5c: add r9, qword ptr [rbp - 0x30]
    r9 = v12617;

    // 0x180eafc60: add r9, qword ptr [rbp - 0x18]
    r9 = t415;

    // 0x180eafc64: add r9, rdx
    r9 = v12633;

    // 0x180eafc67: add r9, rax
    r9 = t416;

    // 0x180eafc6a: add r9, rcx
    r9 = v12649;

    // 0x180eafc77: add rax, r9
    rax = t417;

    // 0x180eafc7a: add rax, qword ptr [rbp - 0x10]
    rax = t418;

    // 0x180eafc85: pop rbp
    rbp = v8975;

    // 0x18039e541: mov rsp, r12
    rsp = v12518;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7120;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12119;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12223;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12312;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12360;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7747;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12395;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8649;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12457;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8680;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12488;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11735;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8724;

    // 0x180019c50: mov r15, r8
    r15 = v12715;

    // 0x180019c53: mov rbp, rdx
    rbp = v12725;

    // 0x180019c56: mov rsi, rcx
    rsi = v12723;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v10015;

    // 0x180019c6b: mov rdi, r9
    rdi = v12737;

    // 0x180019c6e: imul rdi, rdx
    rdi = t419;

    // 0x180019c72: mov r8, rdi
    r8 = v12903;

    // 0x180019c75: shr r8, 0x20
    r8 = t420;

    // 0x180019c79: mov rcx, rdi
    rcx = v12903;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t421;

    // 0x180019c80: shr r8, cl
    r8 = t422;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v12942;

    // 0x180019c97: sub rcx, r12
    rcx = v12944;

    // 0x180019ca3: xor rdi, r8
    rdi = t423;

    // 0x180019ca6: imul rdi, rdx
    rdi = t424;

    // 0x180019caa: xor rdi, r9
    rdi = t425;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v12940;

    // 0x180019cb8: sub rcx, r13
    rcx = v12994;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v12897;

    // 0x180019cc4: sub rax, r13
    rax = v12942;

    // 0x180019cd1: imul rcx, rdi
    rcx = t426;

    // 0x180019cdf: xor r15, rcx
    r15 = t427;

    // 0x180019ce7: mov rbp, rax
    rbp = v13017;

    // 0x180019cea: mov ecx, r15d
    rcx = t428;

    // 0x180019cfa: imul rcx, rdi
    rcx = t429;

    // 0x180019d08: xor rdx, rcx
    rdx = t430;

    // 0x180019d0b: mov rcx, rdx
    rcx = v13071;

    // 0x180019d0e: xor rcx, rbp
    rcx = v13078;

    // 0x180019d11: add rbp, rax
    rbp = v13017;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t431;

    // 0x180019d23: cmova rbp, rdx
    rbp = t432;

    // 0x180019d31: imul rax, rdi
    rax = t433;

    // 0x180019d44: xor rcx, r9
    rcx = t434;

    // 0x180019d47: xor rcx, rax
    rcx = t435;

    // 0x180019d54: imul rax, rdi
    rax = t436;

    // 0x180019d5f: sub r8, rax
    r8 = t437;

    // 0x180019d62: mov rdx, rbp
    rdx = v13124;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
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
    *(uint8_t*)0x7fff001fee7f = t445;
    *(uint8_t*)0x7fff001fee7e = t446;
    *(uint8_t*)0x7fff001fee7d = t447;
    *(uint8_t*)0x7fff001fee7c = t448;
    *(uint8_t*)0x7fff001fee7b = t449;
    *(uint8_t*)0x7fff001fee7a = t450;
    *(uint8_t*)0x7fff001fee79 = t451;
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
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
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
    *(uint8_t*)0x7fff001feebf = t459;
    *(uint8_t*)0x7fff001feebe = t460;
    *(uint8_t*)0x7fff001feebd = t461;
    *(uint8_t*)0x7fff001feebc = t462;
    *(uint8_t*)0x7fff001feebb = t463;
    *(uint8_t*)0x7fff001feeba = t464;
    *(uint8_t*)0x7fff001feeb9 = t465;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t466;
    *(uint8_t*)0x7fff001feec6 = t467;
    *(uint8_t*)0x7fff001feec5 = t468;
    *(uint8_t*)0x7fff001feec4 = t469;
    *(uint8_t*)0x7fff001feec3 = t470;
    *(uint8_t*)0x7fff001feec2 = t471;
    *(uint8_t*)0x7fff001feec1 = t472;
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
    *(uint8_t*)0x7fff001feee7 = t473;
    *(uint8_t*)0x7fff001feee6 = t474;
    *(uint8_t*)0x7fff001feee5 = t475;
    *(uint8_t*)0x7fff001feee4 = t476;
    *(uint8_t*)0x7fff001feee3 = t477;
    *(uint8_t*)0x7fff001feee2 = t478;
    *(uint8_t*)0x7fff001feee1 = t479;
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
    *(uint8_t*)0x7fff001feeff = t480;
    *(uint8_t*)0x7fff001feefe = t481;
    *(uint8_t*)0x7fff001feefd = t482;
    *(uint8_t*)0x7fff001feefc = t483;
    *(uint8_t*)0x7fff001feefb = t484;
    *(uint8_t*)0x7fff001feefa = t485;
    *(uint8_t*)0x7fff001feef9 = t486;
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
    *(uint8_t*)0x7fff001fef0f = t487;
    *(uint8_t*)0x7fff001fef0e = t488;
    *(uint8_t*)0x7fff001fef0d = t489;
    *(uint8_t*)0x7fff001fef0c = t490;
    *(uint8_t*)0x7fff001fef0b = t491;
    *(uint8_t*)0x7fff001fef0a = t492;
    *(uint8_t*)0x7fff001fef09 = t493;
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
    *(uint8_t*)0x7fff001fef37 = t494;
    *(uint8_t*)0x7fff001fef36 = t495;
    *(uint8_t*)0x7fff001fef35 = t496;
    *(uint8_t*)0x7fff001fef34 = t497;
    *(uint8_t*)0x7fff001fef33 = t498;
    *(uint8_t*)0x7fff001fef32 = t499;
    *(uint8_t*)0x7fff001fef31 = t500;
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
    *(uint8_t*)0x7fff001fef67 = t501;
    *(uint8_t*)0x7fff001fef66 = t502;
    *(uint8_t*)0x7fff001fef65 = t503;
    *(uint8_t*)0x7fff001fef64 = t504;
    *(uint8_t*)0x7fff001fef63 = t505;
    *(uint8_t*)0x7fff001fef62 = t506;
    *(uint8_t*)0x7fff001fef61 = t507;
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
    *(uint8_t*)0x7fff001fef7f = t508;
    *(uint8_t*)0x7fff001fef7e = t509;
    *(uint8_t*)0x7fff001fef7d = t510;
    *(uint8_t*)0x7fff001fef7c = t511;
    *(uint8_t*)0x7fff001fef7b = t512;
    *(uint8_t*)0x7fff001fef7a = t513;
    *(uint8_t*)0x7fff001fef79 = t514;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t515;
    *(uint8_t*)0x7fff001fefbe = t516;
    *(uint8_t*)0x7fff001fefbd = t517;
    *(uint8_t*)0x7fff001fefbc = t518;
    *(uint8_t*)0x7fff001fefbb = t519;
    *(uint8_t*)0x7fff001fefba = t520;
    *(uint8_t*)0x7fff001fefb9 = t521;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a7ac6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e6a021: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e6a032: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18175e3d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t515;
    *(uint8_t*)0x7fff001fee36 = t516;
    *(uint8_t*)0x7fff001fee35 = t517;
    *(uint8_t*)0x7fff001fee34 = t518;
    *(uint8_t*)0x7fff001fee33 = t519;
    *(uint8_t*)0x7fff001fee32 = t520;
    *(uint8_t*)0x7fff001fee31 = t521;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18175e40d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x82d2eaaab4a3675d;

    // 0x18175e420: cmp r14, rax
    *(bytes<0>*)<sym> = 0x82d2eaaab4a3675e;

    // 0x18175e42a: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2836;

    // 0x18175e43e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x18175e445: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2870;

    // 0x18175e4cd: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t522;
    *(uint8_t*)0x7fff001fedae = t523;
    *(uint8_t*)0x7fff001fedad = t524;
    *(uint8_t*)0x7fff001fedac = t525;
    *(uint8_t*)0x7fff001fedab = t526;
    *(uint8_t*)0x7fff001fedaa = t527;
    *(uint8_t*)0x7fff001feda9 = t528;
    *(uint64_t*)0x7fff001feda8 = v2986;

    // 0x18175e535: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t529;
    *(uint8_t*)0x7fff001fece6 = t530;
    *(uint8_t*)0x7fff001fece5 = t531;
    *(uint8_t*)0x7fff001fece4 = t532;
    *(uint8_t*)0x7fff001fece3 = t533;
    *(uint8_t*)0x7fff001fece2 = t534;
    *(uint8_t*)0x7fff001fece1 = t535;
    *(uint64_t*)0x7fff001fece0 = v3169;

    // 0x18175e54a: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t536;
    *(uint8_t*)0x7fff001fede6 = t537;
    *(uint8_t*)0x7fff001fede5 = t538;
    *(uint8_t*)0x7fff001fede4 = t539;
    *(uint8_t*)0x7fff001fede3 = t540;
    *(uint8_t*)0x7fff001fede2 = t541;
    *(uint8_t*)0x7fff001fede1 = t542;
    *(uint64_t*)0x7fff001fede0 = v2980;

    // 0x18175e566: cmp r11, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x18175e56c: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3250;

    // 0x18175e58b: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3281;

    // 0x18175e5a6: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v3310;

    // 0x18175e5b6: and r9d, edi
    *(bytes<0>*)<sym> = t544;

    // 0x18175e5b9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t545;
    *(uint8_t*)0x7fff001fedb6 = t546;
    *(uint8_t*)0x7fff001fedb5 = t547;
    *(uint8_t*)0x7fff001fedb4 = t548;
    *(uint8_t*)0x7fff001fedb3 = t549;
    *(uint8_t*)0x7fff001fedb2 = t550;
    *(uint8_t*)0x7fff001fedb1 = t551;
    *(uint64_t*)0x7fff001fedb0 = v3340;

    // 0x18175e5cb: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x18175e5d7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t552;
    *(uint8_t*)0x7fff001fecee = t553;
    *(uint8_t*)0x7fff001feced = t554;
    *(uint8_t*)0x7fff001fecec = t555;
    *(uint8_t*)0x7fff001feceb = t556;
    *(uint8_t*)0x7fff001fecea = t557;
    *(uint8_t*)0x7fff001fece9 = t558;
    *(uint64_t*)0x7fff001fece8 = v3375;

    // 0x18175e5e2: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3394;

    // 0x18175e5ee: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t559;
    *(uint8_t*)0x7fff001fed16 = t560;
    *(uint8_t*)0x7fff001fed15 = t561;
    *(uint8_t*)0x7fff001fed14 = t562;
    *(uint8_t*)0x7fff001fed13 = t563;
    *(uint8_t*)0x7fff001fed12 = t564;
    *(uint8_t*)0x7fff001fed11 = t565;
    *(uint64_t*)0x7fff001fed10 = v3407;

    // 0x18175e5fa: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t566;
    *(uint8_t*)0x7fff001fed0e = t567;
    *(uint8_t*)0x7fff001fed0d = t568;
    *(uint8_t*)0x7fff001fed0c = t569;
    *(uint8_t*)0x7fff001fed0b = t570;
    *(uint8_t*)0x7fff001fed0a = t571;
    *(uint8_t*)0x7fff001fed09 = t572;
    *(uint64_t*)0x7fff001fed08 = v3420;

    // 0x18175e606: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t573;
    *(uint8_t*)0x7fff001fed06 = t574;
    *(uint8_t*)0x7fff001fed05 = t575;
    *(uint8_t*)0x7fff001fed04 = t576;
    *(uint8_t*)0x7fff001fed03 = t577;
    *(uint8_t*)0x7fff001fed02 = t578;
    *(uint8_t*)0x7fff001fed01 = t579;
    *(uint64_t*)0x7fff001fed00 = v3433;

    // 0x18175e615: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t580;
    *(uint8_t*)0x7fff001fedbe = t581;
    *(uint8_t*)0x7fff001fedbd = t582;
    *(uint8_t*)0x7fff001fedbc = t583;
    *(uint8_t*)0x7fff001fedbb = t584;
    *(uint8_t*)0x7fff001fedba = t585;
    *(uint8_t*)0x7fff001fedb9 = t586;
    *(uint64_t*)0x7fff001fedb8 = v3446;

    // 0x18175e621: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t587;
    *(uint8_t*)0x7fff001fecfe = t588;
    *(uint8_t*)0x7fff001fecfd = t589;
    *(uint8_t*)0x7fff001fecfc = t590;
    *(uint8_t*)0x7fff001fecfb = t591;
    *(uint8_t*)0x7fff001fecfa = t592;
    *(uint8_t*)0x7fff001fecf9 = t593;
    *(uint64_t*)0x7fff001fecf8 = v3459;

    // 0x18175e630: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t594;
    *(uint8_t*)0x7fff001fecf6 = t595;
    *(uint8_t*)0x7fff001fecf5 = t596;
    *(uint8_t*)0x7fff001fecf4 = t597;
    *(uint8_t*)0x7fff001fecf3 = t598;
    *(uint8_t*)0x7fff001fecf2 = t599;
    *(uint8_t*)0x7fff001fecf1 = t600;
    *(uint64_t*)0x7fff001fecf0 = v3472;

    // 0x18175e63f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t601;
    *(uint8_t*)0x7fff001fed86 = t602;
    *(uint8_t*)0x7fff001fed85 = t603;
    *(uint8_t*)0x7fff001fed84 = t604;
    *(uint8_t*)0x7fff001fed83 = t605;
    *(uint8_t*)0x7fff001fed82 = t606;
    *(uint8_t*)0x7fff001fed81 = t607;
    *(uint64_t*)0x7fff001fed80 = v3485;

    // 0x18175e64e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3498;

    // 0x18175e65a: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3511;

    // 0x18175e687: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x407f77bc3b0eb92;

    // 0x18175e691: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3556;

    // 0x18175e6e5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t608;
    *(uint8_t*)0x7fff001fedc6 = t609;
    *(uint8_t*)0x7fff001fedc5 = t610;
    *(uint8_t*)0x7fff001fedc4 = t611;
    *(uint8_t*)0x7fff001fedc3 = t612;
    *(uint8_t*)0x7fff001fedc2 = t613;
    *(uint8_t*)0x7fff001fedc1 = t614;
    *(uint64_t*)0x7fff001fedc0 = v3192;

    // 0x18175e77d: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v3743;

    // 0x18175e7a6: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3799;

    // 0x18175e818: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x89ff33b0d2cd4382;

    // 0x18175e828: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4014;

    // 0x18175e85b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4042;

    // 0x18175e86f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4105;

    // 0x18175e88b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4146;

    // 0x18175e8a3: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3641;

    // 0x18175e8aa: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4190;

    // 0x18175e9ef: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x10;

    // 0x18175ea02: test r15d, r15d
    *(bytes<0>*)<sym> = 0x1ffffff;

    // 0x18175ea16: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175ea49: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4760;

    // 0x18175eaad: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v4884;

    // 0x18175eac4: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4173;

    // 0x18175eaf8: cmp rcx, r15
    *(bytes<0>*)<sym> = 0xffffffffffffff0e;

    // 0x18175eb00: cmp rax, 1
    *(bytes<0>*)<sym> = 0x1ffffff0d;

    // 0x18175eb86: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5032;

    // 0x18175ebfa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175ec88: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v5471;

    // 0x18175ecb6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5528;

    // 0x18175eccc: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x1;

    // 0x18175ecdf: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5583;

    // 0x18175ed1d: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v5415;

    // 0x18175ed7c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5756;

    // 0x18175ed83: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v5775;

    // 0x18175edbb: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t615;
    *(uint8_t*)0x7fff001fed96 = t616;
    *(uint8_t*)0x7fff001fed95 = t617;
    *(uint8_t*)0x7fff001fed94 = t618;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v5845;

    // 0x18175ef0e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6222;

    // 0x18175ef41: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6278;

    // 0x18175ef4e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6300;

    // 0x18175ef85: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v6369;

    // 0x18175ef8f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6387;

    // 0x18175ef99: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6402;

    // 0x18175efad: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t622;
    *(uint8_t*)0x7fff001fed3e = t623;
    *(uint8_t*)0x7fff001fed3d = t624;
    *(uint8_t*)0x7fff001fed3c = t625;
    *(uint8_t*)0x7fff001fed3b = t626;
    *(uint8_t*)0x7fff001fed3a = t627;
    *(uint8_t*)0x7fff001fed39 = t628;
    *(uint64_t*)0x7fff001fed38 = v6420;

    // 0x18175f09d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6699;

    // 0x18175f0a8: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t629;
    *(uint8_t*)0x7fff001fee1e = t630;
    *(uint8_t*)0x7fff001fee1d = t631;
    *(uint8_t*)0x7fff001fee1c = t632;
    *(uint8_t*)0x7fff001fee1b = t633;
    *(uint8_t*)0x7fff001fee1a = t634;
    *(uint8_t*)0x7fff001fee19 = t635;
    *(uint64_t*)0x7fff001fee18 = v6716;

    // 0x18175f0e5: mov qword ptr [r13 + rcx], rbx
    *(uint8_t*)0x7fff001fecdf = t636;
    *(uint8_t*)0x7fff001fecde = t637;
    *(uint8_t*)0x7fff001fecdd = t638;
    *(uint8_t*)0x7fff001fecdc = t639;
    *(uint8_t*)0x7fff001fecdb = t640;
    *(uint8_t*)0x7fff001fecda = t641;
    *(uint8_t*)0x7fff001fecd9 = t642;
    *(uint64_t*)0x7fff001fecd8 = v6212;

    // 0x18175f100: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd52375ea4a847834;

    // 0x18175f14e: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6906;

    // 0x18175f180: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v6974;

    // 0x18175f1b1: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7015;

    // 0x18175f1d5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6968;

    // 0x18175f1ea: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t650;
    *(uint8_t*)0x7fff001fee1e = t651;
    *(uint8_t*)0x7fff001fee1d = t652;
    *(uint8_t*)0x7fff001fee1c = t653;
    *(uint8_t*)0x7fff001fee1b = t654;
    *(uint8_t*)0x7fff001fee1a = t655;
    *(uint8_t*)0x7fff001fee19 = t656;
    *(uint64_t*)0x7fff001fee18 = v7071;

    // 0x18175f20a: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t657;
    *(uint8_t*)0x7fff001fee46 = t658;
    *(uint8_t*)0x7fff001fee45 = t659;
    *(uint8_t*)0x7fff001fee44 = t660;
    *(uint8_t*)0x7fff001fee43 = t661;
    *(uint8_t*)0x7fff001fee42 = t662;
    *(uint8_t*)0x7fff001fee41 = t663;
    *(uint64_t*)0x7fff001fee40 = v6982;

    // 0x18175f20d: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v7120;

    // 0x18175f254: mov qword ptr [r14 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t671;
    *(uint8_t*)0x7fff001fee7e = t672;
    *(uint8_t*)0x7fff001fee7d = t673;
    *(uint8_t*)0x7fff001fee7c = t674;
    *(uint8_t*)0x7fff001fee7b = t675;
    *(uint8_t*)0x7fff001fee7a = t676;
    *(uint8_t*)0x7fff001fee79 = t677;
    *(uint64_t*)0x7fff001fee78 = v7227;

    // 0x18175f2b4: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t678;
    *(uint8_t*)0x7fff001feebe = t679;
    *(uint8_t*)0x7fff001feebd = t680;
    *(uint8_t*)0x7fff001feebc = t681;
    *(uint8_t*)0x7fff001feebb = t682;
    *(uint8_t*)0x7fff001feeba = t683;
    *(uint8_t*)0x7fff001feeb9 = t684;
    *(uint64_t*)0x7fff001feeb8 = v7336;

    // 0x18175f397: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t685;
    *(uint8_t*)0x7fff001feec6 = t686;
    *(uint8_t*)0x7fff001feec5 = t687;
    *(uint8_t*)0x7fff001feec4 = t688;
    *(uint8_t*)0x7fff001feec3 = t689;
    *(uint8_t*)0x7fff001feec2 = t690;
    *(uint8_t*)0x7fff001feec1 = t691;
    *(uint64_t*)0x7fff001feec0 = v7665;

    // 0x18175f39e: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t692;
    *(uint8_t*)0x7fff001feee6 = t693;
    *(uint8_t*)0x7fff001feee5 = t694;
    *(uint8_t*)0x7fff001feee4 = t695;
    *(uint8_t*)0x7fff001feee3 = t696;
    *(uint8_t*)0x7fff001feee2 = t697;
    *(uint8_t*)0x7fff001feee1 = t698;
    *(uint64_t*)0x7fff001feee0 = v7284;

    // 0x18175f41b: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t699;
    *(uint8_t*)0x7fff001feefe = t700;
    *(uint8_t*)0x7fff001feefd = t701;
    *(uint8_t*)0x7fff001feefc = t702;
    *(uint8_t*)0x7fff001feefb = t703;
    *(uint8_t*)0x7fff001feefa = t704;
    *(uint8_t*)0x7fff001feef9 = t705;
    *(uint64_t*)0x7fff001feef8 = v7747;

    // 0x18175f499: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7918;

    // 0x18175f4b9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t706;
    *(uint8_t*)0x7fff001fedbe = t707;
    *(uint8_t*)0x7fff001fedbd = t708;
    *(uint8_t*)0x7fff001fedbc = t709;
    *(uint8_t*)0x7fff001fedbb = t710;
    *(uint8_t*)0x7fff001fedba = t711;
    *(uint8_t*)0x7fff001fedb9 = t712;
    *(uint64_t*)0x7fff001fedb8 = v7941;

    // 0x18175f4d1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t713;
    *(uint8_t*)0x7fff001fedd6 = t714;
    *(uint8_t*)0x7fff001fedd5 = t715;
    *(uint8_t*)0x7fff001fedd4 = t716;
    *(uint8_t*)0x7fff001fedd3 = t717;
    *(uint8_t*)0x7fff001fedd2 = t718;
    *(uint8_t*)0x7fff001fedd1 = t719;
    *(uint64_t*)0x7fff001fedd0 = v7964;

    // 0x18175f4e0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x18175f54c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8130;

    // 0x18175f55e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8165;

    // 0x18175f57d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t720;
    *(uint8_t*)0x7fff001fedc6 = t721;
    *(uint8_t*)0x7fff001fedc5 = t722;
    *(uint8_t*)0x7fff001fedc4 = t723;
    *(uint8_t*)0x7fff001fedc3 = t724;
    *(uint8_t*)0x7fff001fedc2 = t725;
    *(uint8_t*)0x7fff001fedc1 = t726;
    *(uint64_t*)0x7fff001fedc0 = v8196;

    // 0x18175f5b4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t727;
    *(uint8_t*)0x7fff001fedce = t728;
    *(uint8_t*)0x7fff001fedcd = t729;
    *(uint8_t*)0x7fff001fedcc = t730;
    *(uint8_t*)0x7fff001fedcb = t731;
    *(uint8_t*)0x7fff001fedca = t732;
    *(uint8_t*)0x7fff001fedc9 = t733;
    *(uint64_t*)0x7fff001fedc8 = v8261;

    // 0x18175f5c8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t734;
    *(uint8_t*)0x7fff001fee2e = t735;
    *(uint8_t*)0x7fff001fee2d = t736;
    *(uint8_t*)0x7fff001fee2c = t737;
    *(uint8_t*)0x7fff001fee2b = t738;
    *(uint8_t*)0x7fff001fee2a = t739;
    *(uint8_t*)0x7fff001fee29 = t740;
    *(uint64_t*)0x7fff001fee28 = v8286;

    // 0x18175f5e5: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t741;
    *(uint8_t*)0x7fff001fedb6 = t742;
    *(uint8_t*)0x7fff001fedb5 = t743;
    *(uint8_t*)0x7fff001fedb4 = t744;
    *(uint8_t*)0x7fff001fedb3 = t745;
    *(uint8_t*)0x7fff001fedb2 = t746;
    *(uint8_t*)0x7fff001fedb1 = t747;
    *(uint64_t*)0x7fff001fedb0 = v8313;

    // 0x18175f689: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8478;

    // 0x18175f6e5: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t748;
    *(uint8_t*)0x7fff001fef0e = t749;
    *(uint8_t*)0x7fff001fef0d = t750;
    *(uint8_t*)0x7fff001fef0c = t751;
    *(uint8_t*)0x7fff001fef0b = t752;
    *(uint8_t*)0x7fff001fef0a = t753;
    *(uint8_t*)0x7fff001fef09 = t754;
    *(uint64_t*)0x7fff001fef08 = v8610;

    // 0x18175f713: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t755;
    *(uint8_t*)0x7fff001fef36 = t756;
    *(uint8_t*)0x7fff001fef35 = t757;
    *(uint8_t*)0x7fff001fef34 = t758;
    *(uint8_t*)0x7fff001fef33 = t759;
    *(uint8_t*)0x7fff001fef32 = t760;
    *(uint8_t*)0x7fff001fef31 = t761;
    *(uint64_t*)0x7fff001fef30 = v8649;

    // 0x18175f73d: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t762;
    *(uint8_t*)0x7fff001fef66 = t763;
    *(uint8_t*)0x7fff001fef65 = t764;
    *(uint8_t*)0x7fff001fef64 = t765;
    *(uint8_t*)0x7fff001fef63 = t766;
    *(uint8_t*)0x7fff001fef62 = t767;
    *(uint8_t*)0x7fff001fef61 = t768;
    *(uint64_t*)0x7fff001fef60 = v8680;

    // 0x18175f74f: mov qword ptr [r8 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v8705;

    // 0x18175f75d: mov qword ptr [r8 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8724;

    // 0x18175f77d: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v8769;

    // 0x18175f79f: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8796;

    // 0x18175f7c1: mov qword ptr [r8 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8823;

    // 0x18175f804: mov qword ptr [r8 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t776;
    *(uint8_t*)0x7fff001feff6 = t777;
    *(uint8_t*)0x7fff001feff5 = t778;
    *(uint8_t*)0x7fff001feff4 = t779;
    *(uint8_t*)0x7fff001feff3 = t780;
    *(uint8_t*)0x7fff001feff2 = t781;
    *(uint8_t*)0x7fff001feff1 = t782;
    *(uint64_t*)0x7fff001feff0 = v8888;

    // 0x180eaf060: push rbp
    *(uint8_t*)0x7fff001fee37 = t783;
    *(uint8_t*)0x7fff001fee36 = t784;
    *(uint8_t*)0x7fff001fee35 = t785;
    *(uint8_t*)0x7fff001fee34 = t786;
    *(uint8_t*)0x7fff001fee33 = t787;
    *(uint8_t*)0x7fff001fee32 = t788;
    *(uint8_t*)0x7fff001fee31 = t789;
    *(uint64_t*)0x7fff001fee30 = v8975;

    // 0x180eaf09c: cmp r14, rcx
    *(bytes<0>*)<sym> = t790;

    // 0x180eaf0a6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9034;

    // 0x180eaf0d5: cmp r14, r8
    *(bytes<0>*)<sym> = t791;

    // 0x180eaf0e9: cmp r14, r8
    *(bytes<0>*)<sym> = t792;

    // 0x180eaf0f3: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9114;

    // 0x180eaf0ff: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t793;
    *(uint8_t*)0x7fff001fedd6 = t794;
    *(uint8_t*)0x7fff001fedd5 = t795;
    *(uint8_t*)0x7fff001fedd4 = t796;
    *(uint8_t*)0x7fff001fedd3 = t797;
    *(uint8_t*)0x7fff001fedd2 = t798;
    *(uint8_t*)0x7fff001fedd1 = t799;
    *(uint64_t*)0x7fff001fedd0 = v9129;

    // 0x180eaf13b: cmp r14, r9
    *(bytes<0>*)<sym> = t800;

    // 0x180eaf13e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t801;
    *(uint8_t*)0x7fff001fee2f = t801;

    // 0x180eaf14e: cmp r14, r9
    *(bytes<0>*)<sym> = t802;

    // 0x180eaf154: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9230;

    // 0x180eaf243: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t803;
    *(uint8_t*)0x7fff001fed4e = t804;
    *(uint8_t*)0x7fff001fed4d = t805;
    *(uint8_t*)0x7fff001fed4c = t806;
    *(uint8_t*)0x7fff001fed4b = t807;
    *(uint8_t*)0x7fff001fed4a = t808;
    *(uint8_t*)0x7fff001fed49 = t809;
    *(uint64_t*)0x7fff001fed48 = v9286;

    // 0x180eaf276: cmp r11, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x180eaf281: and eax, ebx
    *(bytes<0>*)<sym> = t811;

    // 0x180eaf283: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t812;
    *(uint8_t*)0x7fff001fee06 = t813;
    *(uint8_t*)0x7fff001fee05 = t814;
    *(uint8_t*)0x7fff001fee04 = t815;
    *(uint8_t*)0x7fff001fee03 = t816;
    *(uint8_t*)0x7fff001fee02 = t817;
    *(uint8_t*)0x7fff001fee01 = t818;
    *(uint64_t*)0x7fff001fee00 = v9585;

    // 0x180eaf29a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t819;
    *(uint8_t*)0x7fff001fed26 = t820;
    *(uint8_t*)0x7fff001fed25 = t821;
    *(uint8_t*)0x7fff001fed24 = t822;
    *(uint8_t*)0x7fff001fed23 = t823;
    *(uint8_t*)0x7fff001fed22 = t824;
    *(uint8_t*)0x7fff001fed21 = t825;
    *(uint64_t*)0x7fff001fed20 = v9609;

    // 0x180eaf2a5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t826;
    *(uint8_t*)0x7fff001fedae = t827;
    *(uint8_t*)0x7fff001fedad = t828;
    *(uint8_t*)0x7fff001fedac = t829;
    *(uint8_t*)0x7fff001fedab = t830;
    *(uint8_t*)0x7fff001fedaa = t831;
    *(uint8_t*)0x7fff001feda9 = t832;
    *(uint64_t*)0x7fff001feda8 = v9628;

    // 0x180eaf2b1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t833;
    *(uint8_t*)0x7fff001fed3e = t834;
    *(uint8_t*)0x7fff001fed3d = t835;
    *(uint8_t*)0x7fff001fed3c = t836;
    *(uint8_t*)0x7fff001fed3b = t837;
    *(uint8_t*)0x7fff001fed3a = t838;
    *(uint8_t*)0x7fff001fed39 = t839;
    *(uint64_t*)0x7fff001fed38 = v9641;

    // 0x180eaf2c0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t840;
    *(uint8_t*)0x7fff001fedb6 = t841;
    *(uint8_t*)0x7fff001fedb5 = t842;
    *(uint8_t*)0x7fff001fedb4 = t843;
    *(uint8_t*)0x7fff001fedb3 = t844;
    *(uint8_t*)0x7fff001fedb2 = t845;
    *(uint8_t*)0x7fff001fedb1 = t846;
    *(uint64_t*)0x7fff001fedb0 = v9654;

    // 0x180eaf2cc: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t847;
    *(uint8_t*)0x7fff001fed56 = t848;
    *(uint8_t*)0x7fff001fed55 = t849;
    *(uint8_t*)0x7fff001fed54 = t850;
    *(uint8_t*)0x7fff001fed53 = t851;
    *(uint8_t*)0x7fff001fed52 = t852;
    *(uint8_t*)0x7fff001fed51 = t853;
    *(uint64_t*)0x7fff001fed50 = v9667;

    // 0x180eaf2db: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t854;
    *(uint8_t*)0x7fff001fed2e = t855;
    *(uint8_t*)0x7fff001fed2d = t856;
    *(uint8_t*)0x7fff001fed2c = t857;
    *(uint8_t*)0x7fff001fed2b = t858;
    *(uint8_t*)0x7fff001fed2a = t859;
    *(uint8_t*)0x7fff001fed29 = t860;
    *(uint64_t*)0x7fff001fed28 = v9680;

    // 0x180eaf2ea: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t861;
    *(uint8_t*)0x7fff001fed46 = t862;
    *(uint8_t*)0x7fff001fed45 = t863;
    *(uint8_t*)0x7fff001fed44 = t864;
    *(uint8_t*)0x7fff001fed43 = t865;
    *(uint8_t*)0x7fff001fed42 = t866;
    *(uint8_t*)0x7fff001fed41 = t867;
    *(uint64_t*)0x7fff001fed40 = v9693;

    // 0x180eaf2f9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v9706;

    // 0x180eaf308: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t868;
    *(uint8_t*)0x7fff001fedce = t869;
    *(uint8_t*)0x7fff001fedcd = t870;
    *(uint8_t*)0x7fff001fedcc = t871;
    *(uint8_t*)0x7fff001fedcb = t872;
    *(uint8_t*)0x7fff001fedca = t873;
    *(uint8_t*)0x7fff001fedc9 = t874;
    *(uint64_t*)0x7fff001fedc8 = v9719;

    // 0x180eaf327: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9738;

    // 0x180eaf355: movzx esi, bl
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x180eaf36c: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v9738;

    // 0x180eaf3af: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t877;
    *(uint8_t*)0x7fff001fedee = t878;
    *(uint8_t*)0x7fff001feded = t879;
    *(uint8_t*)0x7fff001fedec = t880;
    *(uint8_t*)0x7fff001fedeb = t881;
    *(uint8_t*)0x7fff001fedea = t882;
    *(uint8_t*)0x7fff001fede9 = t883;
    *(uint64_t*)0x7fff001fede8 = v9884;

    // 0x180eaf3c3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t884;
    *(uint8_t*)0x7fff001fee26 = t885;
    *(uint8_t*)0x7fff001fee25 = t886;
    *(uint8_t*)0x7fff001fee24 = t887;
    *(uint8_t*)0x7fff001fee23 = t888;
    *(uint8_t*)0x7fff001fee22 = t889;
    *(uint8_t*)0x7fff001fee21 = t890;
    *(uint64_t*)0x7fff001fee20 = v9913;

    // 0x180eaf4ea: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t891;
    *(uint8_t*)0x7fff001fedbe = t892;
    *(uint8_t*)0x7fff001fedbd = t893;
    *(uint8_t*)0x7fff001fedbc = t894;
    *(uint8_t*)0x7fff001fedbb = t895;
    *(uint8_t*)0x7fff001fedba = t896;
    *(uint8_t*)0x7fff001fedb9 = t897;
    *(uint64_t*)0x7fff001fedb8 = v10238;

    // 0x180eaf4f1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t898;
    *(uint8_t*)0x7fff001fed5e = t899;
    *(uint8_t*)0x7fff001fed5d = t900;
    *(uint8_t*)0x7fff001fed5c = t901;
    *(uint8_t*)0x7fff001fed5b = t902;
    *(uint8_t*)0x7fff001fed5a = t903;
    *(uint8_t*)0x7fff001fed59 = t904;
    *(uint64_t*)0x7fff001fed58 = v10253;

    // 0x180eaf500: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t905;
    *(uint8_t*)0x7fff001fee26 = t906;
    *(uint8_t*)0x7fff001fee25 = t907;
    *(uint8_t*)0x7fff001fee24 = t908;
    *(uint8_t*)0x7fff001fee23 = t909;
    *(uint8_t*)0x7fff001fee22 = t910;
    *(uint8_t*)0x7fff001fee21 = t911;
    *(uint64_t*)0x7fff001fee20 = v10274;

    // 0x180eaf50c: mov eax, r13d
    *(bytes<0>*)<sym> = t912;

    // 0x180eaf514: mov eax, r13d
    *(bytes<0>*)<sym> = t912;

    // 0x180eaf51b: and eax, edx
    *(bytes<0>*)<sym> = t913;

    // 0x180eaf51d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t914;
    *(uint8_t*)0x7fff001fedc6 = t915;
    *(uint8_t*)0x7fff001fedc5 = t916;
    *(uint8_t*)0x7fff001fedc4 = t917;
    *(uint8_t*)0x7fff001fedc3 = t918;
    *(uint8_t*)0x7fff001fedc2 = t919;
    *(uint8_t*)0x7fff001fedc1 = t920;
    *(uint64_t*)0x7fff001fedc0 = v10315;

    // 0x180eaf575: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2bfd1030361c156b;

    // 0x180eaf5a8: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10484;

    // 0x180eaf5b9: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v10513;

    // 0x180eaf681: mov ebx, r13d
    *(bytes<0>*)<sym> = t912;

    // 0x180eaf698: movzx edx, bl
    *(bytes<0>*)<sym> = t921;
    *(bytes<0>*)<sym> = t922;

    // 0x180eaf69b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t923;
    *(uint8_t*)0x7fff001fee1e = t924;
    *(uint8_t*)0x7fff001fee1d = t925;
    *(uint8_t*)0x7fff001fee1c = t926;
    *(uint8_t*)0x7fff001fee1b = t927;
    *(uint8_t*)0x7fff001fee1a = t928;
    *(uint8_t*)0x7fff001fee19 = t929;
    *(uint64_t*)0x7fff001fee18 = v10782;

    // 0x180eaf6b6: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v9732;

    // 0x180eaf6da: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = t930;
    *(uint8_t*)0x7fff001ff026 = t931;
    *(uint8_t*)0x7fff001ff025 = t932;
    *(uint8_t*)0x7fff001ff024 = t933;
    *(uint8_t*)0x7fff001ff023 = t934;
    *(uint8_t*)0x7fff001ff022 = t935;
    *(uint8_t*)0x7fff001ff021 = t936;
    *(uint64_t*)0x7fff001ff020 = v10015;

    // 0x180eaf6f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e82a76069d90d88;

    // 0x180eaf720: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v8965;

    // 0x180eaf738: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xc6;
    *(uint8_t*)0x7fff001fedee = 0x5d;
    *(uint8_t*)0x7fff001feded = 0xcb;
    *(uint8_t*)0x7fff001fedec = 0x58;
    *(uint8_t*)0x7fff001fedeb = 0x8b;
    *(uint8_t*)0x7fff001fedea = 0xdb;
    *(uint8_t*)0x7fff001fede9 = 0x90;
    *(uint64_t*)0x7fff001fede8 = v10984;

    // 0x180eaf745: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t937;
    *(uint8_t*)0x7fff001fed86 = t938;
    *(uint8_t*)0x7fff001fed85 = t939;
    *(uint8_t*)0x7fff001fed84 = t940;
    *(uint8_t*)0x7fff001fed83 = t941;
    *(uint8_t*)0x7fff001fed82 = t942;
    *(uint8_t*)0x7fff001fed81 = t943;
    *(uint64_t*)0x7fff001fed80 = v10571;

    // 0x180eaf74c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t944;
    *(uint8_t*)0x7fff001fed7e = t945;
    *(uint8_t*)0x7fff001fed7d = t946;
    *(uint8_t*)0x7fff001fed7c = t947;
    *(uint8_t*)0x7fff001fed7b = t948;
    *(uint8_t*)0x7fff001fed7a = t949;
    *(uint8_t*)0x7fff001fed79 = t950;
    *(uint64_t*)0x7fff001fed78 = v10795;

    // 0x180eaf812: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11241;

    // 0x180eaf81c: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10922;

    // 0x180eaf823: mov edx, r13d
    *(bytes<0>*)<sym> = t912;

    // 0x180eaf826: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t951;
    *(uint8_t*)0x7fff001fed96 = t952;
    *(uint8_t*)0x7fff001fed95 = t953;
    *(uint8_t*)0x7fff001fed94 = t954;
    *(uint8_t*)0x7fff001fed93 = t955;
    *(uint8_t*)0x7fff001fed92 = t956;
    *(uint8_t*)0x7fff001fed91 = t957;
    *(uint64_t*)0x7fff001fed90 = v10293;

    // 0x180eaf83b: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t958;
    *(uint8_t*)0x7fff001fee26 = t959;
    *(uint8_t*)0x7fff001fee25 = t960;
    *(uint8_t*)0x7fff001fee24 = t961;
    *(uint8_t*)0x7fff001fee23 = t962;
    *(uint8_t*)0x7fff001fee22 = t963;
    *(uint8_t*)0x7fff001fee21 = t964;
    *(uint64_t*)0x7fff001fee20 = v11294;

    // 0x180eaf84c: movzx edx, dl
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x180eaf853: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t967;
    *(uint8_t*)0x7fff001fed8e = t968;
    *(uint8_t*)0x7fff001fed8d = t969;
    *(uint8_t*)0x7fff001fed8c = t970;
    *(uint8_t*)0x7fff001fed8b = t971;
    *(uint8_t*)0x7fff001fed8a = t972;
    *(uint8_t*)0x7fff001fed89 = t973;
    *(uint64_t*)0x7fff001fed88 = v11327;

    // 0x180eaf85d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t974;
    *(uint8_t*)0x7fff001fed9e = t975;
    *(uint8_t*)0x7fff001fed9d = t976;
    *(uint8_t*)0x7fff001fed9c = t977;
    *(uint8_t*)0x7fff001fed9b = t978;
    *(uint8_t*)0x7fff001fed9a = t979;
    *(uint8_t*)0x7fff001fed99 = t980;
    *(uint64_t*)0x7fff001fed98 = v11325;

    // 0x180eaf8a6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3a8d1598d8caba63;

    // 0x180eaf8b6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11445;

    // 0x180eaf8cf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t981;
    *(uint8_t*)0x7fff001fedd6 = t982;
    *(uint8_t*)0x7fff001fedd5 = t983;
    *(uint8_t*)0x7fff001fedd4 = t984;
    *(uint8_t*)0x7fff001fedd3 = t985;
    *(uint8_t*)0x7fff001fedd2 = t986;
    *(uint8_t*)0x7fff001fedd1 = t987;
    *(uint64_t*)0x7fff001fedd0 = v11480;

    // 0x180eaf907: or byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t988;
    *(uint8_t*)0x7fff001fee2f = t988;

    // 0x180eaf90d: movzx r13d, al
    *(bytes<0>*)<sym> = t989;
    *(bytes<0>*)<sym> = t990;

    // 0x180eaf911: and r13d, 1
    *(bytes<0>*)<sym> = t991;

    // 0x180eaf923: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t992;
    *(uint8_t*)0x7fff001fedfe = t993;
    *(uint8_t*)0x7fff001fedfd = t994;
    *(uint8_t*)0x7fff001fedfc = t995;
    *(uint8_t*)0x7fff001fedfb = t996;
    *(uint8_t*)0x7fff001fedfa = t997;
    *(uint8_t*)0x7fff001fedf9 = t998;
    *(uint64_t*)0x7fff001fedf8 = v11589;

    // 0x180eaf933: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t999;
    *(uint8_t*)0x7fff001fede6 = t1000;
    *(uint8_t*)0x7fff001fede5 = t1001;
    *(uint8_t*)0x7fff001fede4 = t1002;
    *(uint8_t*)0x7fff001fede3 = t1003;
    *(uint8_t*)0x7fff001fede2 = t1004;
    *(uint8_t*)0x7fff001fede1 = t1005;
    *(uint64_t*)0x7fff001fede0 = v11620;

    // 0x180eaf948: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t1006;
    *(uint8_t*)0x7fff001fedce = t1007;
    *(uint8_t*)0x7fff001fedcd = t1008;
    *(uint8_t*)0x7fff001fedcc = t1009;
    *(uint8_t*)0x7fff001fedcb = t1010;
    *(uint8_t*)0x7fff001fedca = t1011;
    *(uint8_t*)0x7fff001fedc9 = t1012;
    *(uint64_t*)0x7fff001fedc8 = v11663;

    // 0x180eaf969: add qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t891;
    *(uint8_t*)0x7fff001fedbe = t892;
    *(uint8_t*)0x7fff001fedbd = t893;
    *(uint8_t*)0x7fff001fedbc = t894;
    *(uint8_t*)0x7fff001fedbb = t895;
    *(uint8_t*)0x7fff001fedba = t896;
    *(uint8_t*)0x7fff001fedb9 = t897;
    *(uint64_t*)0x7fff001fedb8 = v10238;

    // 0x180eaf971: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1013;
    *(uint8_t*)0x7fff001fedf6 = t1014;
    *(uint8_t*)0x7fff001fedf5 = t1015;
    *(uint8_t*)0x7fff001fedf4 = t1016;
    *(uint8_t*)0x7fff001fedf3 = t1017;
    *(uint8_t*)0x7fff001fedf2 = t1018;
    *(uint8_t*)0x7fff001fedf1 = t1019;
    *(uint64_t*)0x7fff001fedf0 = v11722;

    // 0x180eaf9c2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11815;

    // 0x180eaf9db: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t1020;
    *(uint8_t*)0x7fff001fee1e = t1021;
    *(uint8_t*)0x7fff001fee1d = t1022;
    *(uint8_t*)0x7fff001fee1c = t1023;
    *(uint8_t*)0x7fff001fee1b = t1024;
    *(uint8_t*)0x7fff001fee1a = t1025;
    *(uint8_t*)0x7fff001fee19 = t1026;
    *(uint64_t*)0x7fff001fee18 = v11848;

    // 0x180eafa37: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t1027;
    *(uint8_t*)0x7fff001fee26 = t1028;
    *(uint8_t*)0x7fff001fee25 = t1029;
    *(uint8_t*)0x7fff001fee24 = t1030;
    *(uint8_t*)0x7fff001fee23 = t1031;
    *(uint8_t*)0x7fff001fee22 = t1032;
    *(uint8_t*)0x7fff001fee21 = t1033;
    *(uint64_t*)0x7fff001fee20 = v11957;

    // 0x180eafa8e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12054;

    // 0x180eafaa6: movzx r14d, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t988;
    *(bytes<0>*)<sym> = t1034;

    // 0x180eafaab: and r14d, ecx
    *(bytes<0>*)<sym> = t1035;

    // 0x180eafaae: and r14d, 1
    *(bytes<0>*)<sym> = t1036;

    // 0x180eafac0: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t1027;
    *(uint8_t*)0x7fff001fee46 = t1028;
    *(uint8_t*)0x7fff001fee45 = t1029;
    *(uint8_t*)0x7fff001fee44 = t1030;
    *(uint8_t*)0x7fff001fee43 = t1031;
    *(uint8_t*)0x7fff001fee42 = t1032;
    *(uint8_t*)0x7fff001fee41 = t1033;
    *(uint64_t*)0x7fff001fee40 = v11957;

    // 0x180eafac3: mov qword ptr [rbx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t1037;
    *(uint8_t*)0x7fff001fee7e = t1038;
    *(uint8_t*)0x7fff001fee7d = t1039;
    *(uint8_t*)0x7fff001fee7c = t1040;
    *(uint8_t*)0x7fff001fee7b = t1041;
    *(uint8_t*)0x7fff001fee7a = t1042;
    *(uint8_t*)0x7fff001fee79 = t1043;
    *(uint64_t*)0x7fff001fee78 = v12119;

    // 0x180eafb12: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t1044;
    *(uint8_t*)0x7fff001feebe = t1045;
    *(uint8_t*)0x7fff001feebd = t1046;
    *(uint8_t*)0x7fff001feebc = t1047;
    *(uint8_t*)0x7fff001feebb = t1048;
    *(uint8_t*)0x7fff001feeba = t1049;
    *(uint8_t*)0x7fff001feeb9 = t1050;
    *(uint64_t*)0x7fff001feeb8 = v12223;

    // 0x180eafb4f: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1051;
    *(uint8_t*)0x7fff001feec6 = t1052;
    *(uint8_t*)0x7fff001feec5 = t1053;
    *(uint8_t*)0x7fff001feec4 = t1054;
    *(uint8_t*)0x7fff001feec3 = t1055;
    *(uint8_t*)0x7fff001feec2 = t1056;
    *(uint8_t*)0x7fff001feec1 = t1057;
    *(uint64_t*)0x7fff001feec0 = v12312;

    // 0x180eafb74: mov qword ptr [rdx + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t1058;
    *(uint8_t*)0x7fff001feee6 = t1059;
    *(uint8_t*)0x7fff001feee5 = t1060;
    *(uint8_t*)0x7fff001feee4 = t1061;
    *(uint8_t*)0x7fff001feee3 = t1062;
    *(uint8_t*)0x7fff001feee2 = t1063;
    *(uint8_t*)0x7fff001feee1 = t1064;
    *(uint64_t*)0x7fff001feee0 = v12360;

    // 0x180eafb93: mov qword ptr [rdx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t1065;
    *(uint8_t*)0x7fff001fef0e = t1066;
    *(uint8_t*)0x7fff001fef0d = t1067;
    *(uint8_t*)0x7fff001fef0c = t1068;
    *(uint8_t*)0x7fff001fef0b = t1069;
    *(uint8_t*)0x7fff001fef0a = t1070;
    *(uint8_t*)0x7fff001fef09 = t1071;
    *(uint64_t*)0x7fff001fef08 = v12395;

    // 0x180eafbd2: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t1072;
    *(uint8_t*)0x7fff001fef3e = t1073;
    *(uint8_t*)0x7fff001fef3d = t1074;
    *(uint8_t*)0x7fff001fef3c = t1075;
    *(uint8_t*)0x7fff001fef3b = t1076;
    *(uint8_t*)0x7fff001fef3a = t1077;
    *(uint8_t*)0x7fff001fef39 = t1078;
    *(uint64_t*)0x7fff001fef38 = v12457;

    // 0x180eafbe8: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t1079;
    *(uint8_t*)0x7fff001fef7e = t1080;
    *(uint8_t*)0x7fff001fef7d = t1081;
    *(uint8_t*)0x7fff001fef7c = t1082;
    *(uint8_t*)0x7fff001fef7b = t1083;
    *(uint8_t*)0x7fff001fef7a = t1084;
    *(uint8_t*)0x7fff001fef79 = t1085;
    *(uint64_t*)0x7fff001fef78 = v12488;

    // 0x180eafbef: mov qword ptr [rdx + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v11735;

    // 0x180eafc22: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1086;
    *(uint8_t*)0x7fff001fefde = t1087;
    *(uint8_t*)0x7fff001fefdd = t1088;
    *(uint8_t*)0x7fff001fefdc = t1089;
    *(uint8_t*)0x7fff001fefdb = t1090;
    *(uint8_t*)0x7fff001fefda = t1091;
    *(uint8_t*)0x7fff001fefd9 = t1092;
    *(uint64_t*)0x7fff001fefd8 = v12552;

    // 0x18039e544: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x18039e549;

    // 0x18039e551: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x18039e556;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1093;
    *(uint8_t*)0x7fff001feff6 = t1094;
    *(uint8_t*)0x7fff001feff5 = t1095;
    *(uint8_t*)0x7fff001feff4 = t1096;
    *(uint8_t*)0x7fff001feff3 = t1097;
    *(uint8_t*)0x7fff001feff2 = t1098;
    *(uint8_t*)0x7fff001feff1 = t1099;
    *(uint64_t*)0x7fff001feff0 = v12731;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1100;
    *(uint8_t*)0x7fff001fefee = t1101;
    *(uint8_t*)0x7fff001fefed = t1102;
    *(uint8_t*)0x7fff001fefec = t1103;
    *(uint8_t*)0x7fff001fefeb = t1104;
    *(uint8_t*)0x7fff001fefea = t1105;
    *(uint8_t*)0x7fff001fefe9 = t1106;
    *(uint64_t*)0x7fff001fefe8 = v12735;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1107;
    *(uint8_t*)0x7fff001fefe6 = t1108;
    *(uint8_t*)0x7fff001fefe5 = t1109;
    *(uint8_t*)0x7fff001fefe4 = t1110;
    *(uint8_t*)0x7fff001fefe3 = t1111;
    *(uint8_t*)0x7fff001fefe2 = t1112;
    *(uint8_t*)0x7fff001fefe1 = t1113;
    *(uint64_t*)0x7fff001fefe0 = v12755;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t1114;
    *(uint8_t*)0x7fff001fefde = t1115;
    *(uint8_t*)0x7fff001fefdd = t1116;
    *(uint8_t*)0x7fff001fefdc = t1117;
    *(uint8_t*)0x7fff001fefdb = t1118;
    *(uint8_t*)0x7fff001fefda = t1119;
    *(uint8_t*)0x7fff001fefd9 = t1120;
    *(uint64_t*)0x7fff001fefd8 = v12745;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1121;
    *(uint8_t*)0x7fff001fefd6 = t1122;
    *(uint8_t*)0x7fff001fefd5 = t1123;
    *(uint8_t*)0x7fff001fefd4 = t1124;
    *(uint8_t*)0x7fff001fefd3 = t1125;
    *(uint8_t*)0x7fff001fefd2 = t1126;
    *(uint8_t*)0x7fff001fefd1 = t1127;
    *(uint64_t*)0x7fff001fefd0 = v12751;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1128;
    *(uint8_t*)0x7fff001fefce = t1129;
    *(uint8_t*)0x7fff001fefcd = t1130;
    *(uint8_t*)0x7fff001fefcc = t1131;
    *(uint8_t*)0x7fff001fefcb = t1132;
    *(uint8_t*)0x7fff001fefca = t1133;
    *(uint8_t*)0x7fff001fefc9 = t1134;
    *(uint64_t*)0x7fff001fefc8 = v12709;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1135;
    *(uint8_t*)0x7fff001fefc6 = t1136;
    *(uint8_t*)0x7fff001fefc5 = t1137;
    *(uint8_t*)0x7fff001fefc4 = t1138;
    *(uint8_t*)0x7fff001fefc3 = t1139;
    *(uint8_t*)0x7fff001fefc2 = t1140;
    *(uint8_t*)0x7fff001fefc1 = t1141;
    *(uint64_t*)0x7fff001fefc0 = v12765;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1142;
    *(uint8_t*)0x7fff001fefbe = t1143;
    *(uint8_t*)0x7fff001fefbd = t1144;
    *(uint8_t*)0x7fff001fefbc = t1145;
    *(uint8_t*)0x7fff001fefbb = t1146;
    *(uint8_t*)0x7fff001fefba = t1147;
    *(uint8_t*)0x7fff001fefb9 = t1148;
    *(uint64_t*)0x7fff001fefb8 = v12743;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v12897;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v12897;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1149;
    *(uint8_t*)0x7fff001fefb6 = t1150;
    *(uint8_t*)0x7fff001fefb5 = t1151;
    *(uint8_t*)0x7fff001fefb4 = t1152;
    *(uint8_t*)0x7fff001fefb3 = t1153;
    *(uint8_t*)0x7fff001fefb2 = t1154;
    *(uint8_t*)0x7fff001fefb1 = t1155;
    *(uint64_t*)0x7fff001fefb0 = v12891;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12996;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1156;
    *(uint8_t*)0x7fff001fef86 = t1157;
    *(uint8_t*)0x7fff001fef85 = t1158;
    *(uint8_t*)0x7fff001fef84 = t1159;
    *(uint8_t*)0x7fff001fef83 = t1160;
    *(uint8_t*)0x7fff001fef82 = t1161;
    *(uint8_t*)0x7fff001fef81 = t1162;
    *(uint64_t*)0x7fff001fef80 = v12893;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1163;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t1164;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1165;
    *(uint8_t*)0x7fff001fefae = t1166;
    *(uint8_t*)0x7fff001fefad = t1167;
    *(uint8_t*)0x7fff001fefac = t1168;
    *(uint8_t*)0x7fff001fefab = t1169;
    *(uint8_t*)0x7fff001fefaa = t1170;
    *(uint8_t*)0x7fff001fefa9 = t1171;
    *(uint64_t*)0x7fff001fefa8 = v13015;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1172;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1173;
    *(uint8_t*)0x7fff001fefa6 = t1174;
    *(uint8_t*)0x7fff001fefa5 = t1175;
    *(uint8_t*)0x7fff001fefa4 = t1176;
    *(uint8_t*)0x7fff001fefa3 = t1177;
    *(uint8_t*)0x7fff001fefa2 = t1178;
    *(uint8_t*)0x7fff001fefa1 = t1179;
    *(uint64_t*)0x7fff001fefa0 = v12737;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1188;
    *(uint8_t*)0x0 = t1188;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1189;
    *(uint8_t*)0x0 = t1189;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1190;
    *(uint8_t*)0x0 = t1190;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1191;
    *(uint8_t*)0x0 = t1191;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1192;
    *(uint8_t*)0x0 = t1192;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1193;
    *(uint8_t*)0x0 = t1193;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1194;
    *(uint8_t*)0x0 = t1194;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1195;
    *(uint8_t*)0x0 = t1195;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1196;
    *(uint8_t*)0x0 = t1196;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1197;
    *(uint8_t*)0x0 = t1197;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1198;
    *(uint8_t*)0x0 = t1198;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1199;
    *(uint8_t*)0x0 = t1199;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1200;
    *(uint8_t*)0x0 = t1200;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1201;
    *(uint8_t*)0x0 = t1201;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1202;
    *(uint8_t*)0x0 = t1202;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1203;
    *(uint8_t*)0x0 = t1203;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1204;
    *(uint8_t*)0x0 = t1204;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1205;
    *(uint8_t*)0x0 = t1205;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1206;
    *(uint8_t*)0x0 = t1206;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1207;
    *(uint8_t*)0x0 = t1207;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1208;
    *(uint8_t*)0x0 = t1208;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1209;
    *(uint8_t*)0x0 = t1209;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1210;
    *(uint8_t*)0x0 = t1210;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1211;
    *(uint8_t*)0x0 = t1211;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1212;
    *(uint8_t*)0x0 = t1212;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1213;
    *(uint8_t*)0x0 = t1213;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1214;
    *(uint8_t*)0x0 = t1214;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1215;
    *(uint8_t*)0x0 = t1215;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1216;
    *(uint8_t*)0x0 = t1216;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1217;
    *(uint8_t*)0x0 = t1217;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1218;
    *(uint8_t*)0x0 = t1218;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1219;
    *(uint8_t*)0x0 = t1219;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1220;
    *(uint8_t*)0x0 = t1220;
```
