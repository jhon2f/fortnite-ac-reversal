# Devirtualized pseudocode — chain driver_140392751

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140392751` |
| seed | `0x3952d85dffb29476` |
| insns_emulated | `4394` |
| expected_insns | `1941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafdfcb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1730 |
| raw mem_writes | 6998 |
| stmts after lifting | 4026 |
| constant-only writes before fold | 1688 |
| constant-only writes after fold  | 1688 |
| byte-stores coalesced | 214 |
| stmts killed by DCE | 1059 |
| CSE duplicate RHS avoided | 89 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafdfcd
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = (v2829 * v2794)
    t4 = zext<?>(v2835)
    t5 = zext<?>(v2838)
    t6 = (v2846 >> 0x18)
    t7 = zext<?>(v2868)
    t8 = zext<?>(v2884)
    t9 = (v2901 >> 0x18)
   t10 = concat(0x0, (((~(v2919) & ~(v2923)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2927)
   t12 = zext<?>(v2936)
   t13 = zext<?>(v2941)
   t14 = (v2937 << 0x18)
   t15 = (v2839 | v2949)
   t16 = (v2963 >> 0x30)
   t17 = (v2831 >> 0x30)
   t18 = zext<?>(v2990)
   t19 = concat(0x0, (((~(v3008) & ~(v3012)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3028 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3032)
   t22 = zext<?>(v3042)
   t23 = zext<?>(v3050)
   t24 = (v3051 << 0x30)
   t25 = (v2956 & v3066)
   t26 = (v3068 | v3059)
   t27 = (v3132 - v3075)
   t28 = (v3075 * v3157)
   t29 = (v3174 + v3159)
   t30 = (v3210 & v3208)
   t31 = (0x1c + v3195)
   t32 = (v3230 & v3208)
   t33 = (v3195 >> 0x24)
   t34 = zext<?>(v3265)
   t35 = (v3266 << 0x24)
   t36 = (v3274 | v3232)
   t37 = (v3333 * v3320)
   t38 = (v3335 >> 0x3f)
   t39 = zext<?>(v3366)
   t40 = (v3374 * v3320)
   t41 = (v3388 >> 0x3f)
   t42 = concat(0x0, extract<7:0>(v3390))
   t43 = (v3408 ^ v3406)
   t44 = (v3410 * v3406)
   t45 = (v3421 >> 0x3c)
   t46 = (v3430 >> 0x20)
   t47 = (v3432 >> (zext<64>(extract<7:0>(v3423)) & 0x3f))
   t48 = concat(0x0, (extract<7:0>(v3390) & extract<7:0>(v3350)))
   t49 = concat(0x0, ((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390)))
   t50 = (v3439 ^ v3417)
   t51 = (v3460 * v3406)
   t52 = (v3473 ^ v3471)
   t53 = (v3475 * v3471)
   t54 = (v3486 >> 0x3c)
   t55 = (v3495 >> 0x20)
   t56 = (v3497 >> (zext<64>(extract<7:0>(v3488)) & 0x3f))
   t57 = (v3504 ^ v3482)
   t58 = (v3511 * v3471)
   t59 = (v3518 ^ v3467)
   t60 = (v3531 ^ v3529)
   t61 = (v3533 * v3529)
   t62 = (v3544 >> 0x3c)
   t63 = (v3553 >> 0x20)
   t64 = (v3555 >> (zext<64>(extract<7:0>(v3546)) & 0x3f))
   t65 = (v3571 ^ v3522)
   t66 = (v3562 ^ v3540)
   t67 = (v3580 * v3529)
   t68 = (v3587 ^ v3467)
   t69 = (v3380 ^ v3598)
   t70 = (v3600 * v3598)
   t71 = (v3611 >> 0x3c)
   t72 = (v3620 >> 0x20)
   t73 = (v3622 >> (zext<64>(extract<7:0>(v3613)) & 0x3f))
   t74 = (v3636 ^ v3591)
   t75 = (v3638 | v3573)
   t76 = (v3629 ^ v3607)
   t77 = (v3652 * v3598)
   t78 = (v3659 ^ v3467)
   t79 = (v3670 ^ v3663)
   t80 = (v3679 - v3281)
   t81 = (v3672 | v3645)
   t82 = concat(0x0, ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390))))
   t83 = concat(extract<63:8>(v3689), ((v3694 == 0) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v3689), (((v3694 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390)))))
   t85 = concat(0x0, (((v3694 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390)))))
   t86 = concat(0x0, ((((v3694 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390)))) & extract<7:0>(v3350)))
   t87 = concat(0x0, (((((v3694 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390)))) & extract<7:0>(v3350)) ^ (((v3694 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390))))))
   t88 = zext<?>(v3729)
   t89 = (v3681 * v3730)
   t90 = (v3779 - v3281)
   t91 = (v3281 + v3743)
   t92 = (v3781 - v3743)
   t93 = (v4401 + 0x20)
   t94 = (v4403 & v4411)
   t95 = zext<?>(v4430)
   t96 = (v4431 << 0x24)
   t97 = (v4439 | v4413)
   t98 = (v4453 - v4446)
   t99 = (v4455 * v3730)
  t100 = (v4467 - v4446)
  t101 = (v4446 + v4463)
  t102 = (v4469 - v4463)
  t103 = (v5739 * v2794)
  t104 = zext<?>(v5747)
  t105 = zext<?>(v5750)
  t106 = zext<?>(v5760)
  t107 = zext<?>(v5778)
  t108 = zext<?>(v5821)
  t109 = zext<?>(v5849)
  t110 = zext<?>(v5867)
  t111 = zext<?>(v5875)
  t112 = zext<?>(v5887)
  t113 = zext<?>(v5894)
  t114 = zext<?>(v5902)
  t115 = zext<?>(v5913)
  t116 = zext<?>(v5924)
  t117 = zext<?>(v5934)
  t118 = zext<?>(v5937)
  t119 = zext<?>(v5956)
  t120 = zext<?>(v5959)
  t121 = zext<?>(v5968)
  t122 = (v5987 >> 0x18)
  t123 = zext<?>(v5996)
  t124 = zext<?>(v6001)
  t125 = zext<?>(v6009)
  t126 = zext<?>(v6028)
  t127 = zext<?>(v6057)
  t128 = zext<?>(v6120)
  t129 = zext<?>(v6143)
  t130 = zext<?>(v6173)
  t131 = zext<?>(v6187)
  t132 = zext<?>(v6208)
  t133 = zext<?>(v6222)
  t134 = zext<?>(v6241)
  t135 = zext<?>(v6255)
  t136 = zext<?>(v6265)
  t137 = zext<?>(v6284)
  t138 = zext<?>(v6299)
  t139 = zext<?>(v6313)
  t140 = zext<?>(v6334)
  t141 = concat(0x0, (((~(v6351) & ~(v6355)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6359)
  t143 = zext<?>(v6364)
  t144 = concat(0x0, (((~(v6381) & ~(v6385)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6389)
  t146 = concat(0x0, (((~(v6403) & ~(v6407)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6415)
  t148 = zext<?>(v6426)
  t149 = zext<?>(v6435)
  t150 = zext<?>(v6438)
  t151 = zext<?>(v6447)
  t152 = zext<?>(v6456)
  t153 = zext<?>(v6465)
  t154 = zext<?>(v6474)
  t155 = zext<?>(v6492)
  t156 = zext<?>(v6510)
  t157 = zext<?>(v6519)
  t158 = zext<?>(v6545)
  t159 = concat(0x0, ((v6564 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6572)
  t161 = (v6581 << 0x18)
  t162 = (v6560 | v6583)
  t163 = concat(0x0, (((~(v6617) & ~(v6621)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6627)
  t165 = zext<?>(v6630)
  t166 = zext<?>(v6639)
  t167 = zext<?>(v6648)
  t168 = zext<?>(v6657)
  t169 = zext<?>(v6666)
  t170 = zext<?>(v6675)
  t171 = zext<?>(v6688)
  t172 = zext<?>(v6703)
  t173 = concat(0x0, ((v6724 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6728)
  t175 = zext<?>(v6736)
  t176 = zext<?>(v6744)
  t177 = concat(0x0, ((v6765 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6769)
  t179 = (v6790 >> 0x30)
  t180 = zext<?>(v6799)
  t181 = zext<?>(v6804)
  t182 = zext<?>(v6816)
  t183 = zext<?>(v6841)
  t184 = zext<?>(v6850)
  t185 = zext<?>(v6868)
  t186 = zext<?>(v6916)
  t187 = zext<?>(v6942)
  t188 = zext<?>(v6978)
  t189 = zext<?>(v6983)
  t190 = zext<?>(v7002)
  t191 = zext<?>(v7014)
  t192 = zext<?>(v7035)
  t193 = zext<?>(v7040)
  t194 = zext<?>(v7051)
  t195 = zext<?>(v7064)
  t196 = concat(0x0, (((~(v7081) & ~(v7085)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7096)
  t198 = zext<?>(v7107)
  t199 = zext<?>(v7118)
  t200 = zext<?>(v7128)
  t201 = zext<?>(v7131)
  t202 = zext<?>(v7139)
  t203 = concat(0x0, (((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7166)
  t205 = zext<?>(v7175)
  t206 = zext<?>(v7184)
  t207 = zext<?>(v7193)
  t208 = zext<?>(v7202)
  t209 = zext<?>(v7211)
  t210 = zext<?>(v7222)
  t211 = concat(0x0, (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7249)
  t213 = zext<?>(v7258)
  t214 = zext<?>(v7267)
  t215 = zext<?>(v7276)
  t216 = zext<?>(v7285)
  t217 = zext<?>(v7294)
  t218 = zext<?>(v7303)
  t219 = zext<?>(v7312)
  t220 = zext<?>(v7315)
  t221 = zext<?>(v7324)
  t222 = zext<?>(v7333)
  t223 = zext<?>(v7336)
  t224 = zext<?>(v7345)
  t225 = zext<?>(v7354)
  t226 = zext<?>(v7363)
  t227 = zext<?>(v7372)
  t228 = zext<?>(v7388)
  t229 = zext<?>(v7405)
  t230 = zext<?>(v7414)
  t231 = zext<?>(v7431)
  t232 = zext<?>(v7440)
  t233 = zext<?>(v7462)
  t234 = (v7463 << 0x30)
  t235 = (v7482 & v7480)
  t236 = (v7484 - v7491)
  t237 = (v7493 + v7478)
  t238 = (v7546 * v7572)
  t239 = (v7564 + v7574)
  t240 = (v7598 + v7590)
  t241 = (v7639 + v7643)
  t242 = (v7631 - v7643)
  t243 = (v7695 * v7572)
  t244 = (v7727 + v7735)
  t245 = (v7713 + v7766)
  t246 = (v7758 - v7766)
  t247 = (v7797 + v7789)
  t248 = (v8309 + v8311)
  t249 = (v8313 & v8321)
  t250 = (v8311 >> 0x24)
  t251 = zext<?>(v8345)
  t252 = (v8346 << 0x24)
  t253 = (v8323 - v8361)
  t254 = (v8363 + v8354)
  t255 = (v8371 * v8379)
  t256 = (v8361 + v8381)
  t257 = (v8404 - v8381)
  t258 = (v8748 ^ v8744)
  t259 = (v8750 * v8744)
  t260 = (v8761 >> 0x3c)
  t261 = (v8770 >> 0x20)
  t262 = (v8772 >> (zext<64>(extract<7:0>(v8763)) & 0x3f))
  t263 = (v8779 ^ v8757)
  t264 = (v8806 * v8744)
  t265 = (v8819 ^ v8817)
  t266 = (v8823 * v8817)
  t267 = (v8834 >> 0x3c)
  t268 = (v8843 >> 0x20)
  t269 = (v8845 >> (zext<64>(extract<7:0>(v8836)) & 0x3f))
  t270 = (v8852 ^ v8830)
  t271 = (v8859 * v8817)
  t272 = (v8866 ^ v8813)
  t273 = (v8877 ^ v8870)
  t274 = (v8888 ^ v8886)
  t275 = (v8892 * v8886)
  t276 = (v8903 >> 0x3c)
  t277 = (v8912 >> 0x20)
  t278 = (v8914 >> (zext<64>(extract<7:0>(v8905)) & 0x3f))
  t279 = (v8921 ^ v8899)
  t280 = (v8928 * v8886)
  t281 = (v8935 ^ v8813)
  t282 = (v8946 ^ v8939)
  t283 = (v8948 | v8879)
  t284 = concat(0x0, ((v8981 == 1) ? 0x1 : 0x0))
  t285 = (v8987 ^ v8985)
  t286 = (v8989 * v8985)
  t287 = (v9000 >> 0x3c)
  t288 = (v9009 >> 0x20)
  t289 = (v9011 >> (zext<64>(extract<7:0>(v9002)) & 0x3f))
  t290 = (v9018 ^ v8996)
  t291 = (v9025 * v8985)
  t292 = (v9032 ^ v8813)
  t293 = concat(0x0, ((v9051 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v9057)
  t295 = (v9080 ^ v9078)
  t296 = (v9082 * v9078)
  t297 = (v9093 >> 0x3c)
  t298 = (v9102 >> 0x20)
  t299 = (v9104 >> (zext<64>(extract<7:0>(v9095)) & 0x3f))
  t300 = (v9111 ^ v9089)
  t301 = (v9118 * v9078)
  t302 = (v9125 ^ v8813)
  t303 = (v9157 + v9149)
  t304 = (v9159 * v9065)
  t305 = (v9429 - v9171)
  t306 = concat(extract<63:8>(v9443), (v3728 & 0x1))
  t307 = zext<?>(v9455)
  t308 = (v9171 + v9439)
  t309 = (v9471 - v9469)
  t310 = (v9473 * v9456)
  t311 = (v9700 - v9171)
  t312 = (v9702 - v9439)
  t313 = (v9710 - v9492)
  t314 = (v9726 + v9718)
  t315 = (v9742 - v9740)
  t316 = (v9744 - v9469)
  t317 = (v10145 - v9171)
  t318 = (v10147 - v9439)
  t319 = (v10155 - v9492)
  t320 = (v10171 - v9975)
  t321 = (v10187 + v10179)
  t322 = (v10197 + v3827)
  t323 = (v10199 + v9740)
  t324 = (v10207 + v9975)
  t325 = (v10215 + v10227)
  t326 = zext<?>(v10304)
  t327 = -(v10305)
  t328 = (v10307 + v10286)
  t329 = (v10323 - v10305)
  t330 = concat(extract<63:8>(v9171), 0x0)
  t331 = (v10366 * v10325)
  t332 = (v10305 + v10373)
  t333 = (v10315 - v10373)
  t334 = (v10325 - v10373)
  t335 = (v10377 + v10405)
  t336 = (v10401 - v10405)
  t337 = (v10302 - v10457)
  t338 = (v10527 | v10359)
  t339 = (v10534 | v9058)
  t340 = (v10552 | v5352)
  t341 = (v10559 | v10513)
  t342 = (v10573 - v10457)
  t343 = (v10566 * v10575)
  t344 = concat(0x0, (0x12 | v9454))
  t345 = concat(0x0, ((0x12 | v9454) & 0x1))
  t346 = zext<?>(v10609)
  t347 = (v10610 | v10489)
  t348 = (v10619 * v10612)
  t349 = (v10621 + v10457)
  t350 = (v10583 + v10457)
  t351 = (v10663 * v10612)
  t352 = (v10682 + v10665)
  t353 = (v10684 * v3879)
  t354 = (v10716 - v10709)
  t355 = (v10726 + v10718)
  t356 = (v10728 * v10669)
  t357 = (v10738 + v10746)
  t358 = (v10788 * v10790)
  t359 = (v10807 * v10790)
  t360 = zext<?>(v10839)
  t361 = zext<?>(v10848)
  t362 = zext<?>(v10855)
  t363 = zext<?>(v10863)
  t364 = zext<?>(v10881)
  t365 = zext<?>(v10897)
  t366 = zext<?>(v10905)
  t367 = zext<?>(v10916)
  t368 = zext<?>(v10924)
  t369 = zext<?>(v10975)
  t370 = zext<?>(v10991)
  t371 = zext<?>(v11009)
  t372 = zext<?>(v11027)
  t373 = zext<?>(v11041)
  t374 = zext<?>(v11078)
  t375 = zext<?>(v11092)
  t376 = zext<?>(v11111)
  t377 = zext<?>(v11119)
  t378 = zext<?>(v11133)
  t379 = zext<?>(v11143)
  t380 = zext<?>(v11150)
  t381 = zext<?>(v11160)
  t382 = concat(0x0, (((~(v11188) & ~(v11192)) == 1) ? 0x1 : 0x0))
  t383 = concat(0x0, (((~(v11212) & ~(v11216)) == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v11231)
  t385 = zext<?>(v11234)
  t386 = zext<?>(v11245)
  t387 = zext<?>(v11254)
  t388 = zext<?>(v11263)
  t389 = zext<?>(v11266)
  t390 = zext<?>(v11275)
  t391 = zext<?>(v11284)
  t392 = zext<?>(v11293)
  t393 = zext<?>(v11302)
  t394 = (v11303 << 0x18)
  t395 = (v10925 | v11318)
  t396 = zext<?>(v11336)
  t397 = zext<?>(v11350)
  t398 = zext<?>(v11364)
  t399 = zext<?>(v11369)
  t400 = zext<?>(v11381)
  t401 = zext<?>(v11402)
  t402 = zext<?>(v11418)
  t403 = zext<?>(v11434)
  t404 = zext<?>(v11462)
  t405 = zext<?>(v11498)
  t406 = zext<?>(v11518)
  t407 = zext<?>(v11537)
  t408 = zext<?>(v11542)
  t409 = zext<?>(v11553)
  t410 = zext<?>(v11570)
  t411 = zext<?>(v11581)
  t412 = concat(0x0, (((~(v11598) & ~(v11602)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v11606)
  t414 = zext<?>(v11617)
  t415 = zext<?>(v11620)
  t416 = zext<?>(v11628)
  t417 = concat(0x0, (((~(v11645) & ~(v11649)) == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v11653)
  t419 = zext<?>(v11662)
  t420 = zext<?>(v11671)
  t421 = zext<?>(v11680)
  t422 = zext<?>(v11689)
  t423 = zext<?>(v11698)
  t424 = zext<?>(v11709)
  t425 = concat(0x0, (((~(v11726) & ~(v11730)) == 1) ? 0x1 : 0x0))
  t426 = zext<?>(v11734)
  t427 = zext<?>(v11743)
  t428 = zext<?>(v11754)
  t429 = zext<?>(v11763)
  t430 = zext<?>(v11772)
  t431 = zext<?>(v11781)
  t432 = zext<?>(v11790)
  t433 = zext<?>(v11799)
  t434 = zext<?>(v11802)
  t435 = zext<?>(v11811)
  t436 = zext<?>(v11820)
  t437 = zext<?>(v11829)
  t438 = zext<?>(v11838)
  t439 = zext<?>(v11847)
  t440 = zext<?>(v11856)
  t441 = zext<?>(v11874)
  t442 = zext<?>(v11891)
  t443 = zext<?>(v11900)
  t444 = zext<?>(v11984)
  t445 = (v11985 << 0x30)
  t446 = (v11325 & v12013)
  t447 = (v12015 + v10809)
  t448 = (v12022 + v12006)
  t449 = (v12054 * v12056)
  t450 = (v12062 * v12084)
  t451 = (v12046 + v12086)
  t452 = (v12100 - v12086)
  t453 = (v12080 + v12070)
  t454 = (v12124 - v12086)
  t455 = (v12132 - v12120)
  t456 = (v12140 * v9456)
  t457 = (v12120 + v12148)
  t458 = (v12090 + v12152)
  t459 = (v12118 - v12152)
  t460 = (v12170 + v12070)
  t461 = (v12172 - v12086)
  t462 = (v12180 - v12086)
  t463 = (v12204 - v12120)
  t464 = (v12196 - v12120)
  t465 = (v12206 - v12148)
  t466 = (v12214 - v12148)
  t467 = (v12244 + v12268)
  t468 = (v12260 - v12268)
  t469 = (v12317 * v12325)
  t470 = (v12350 << 0x18)
  t471 = (v12359 | v12352)
  t472 = (v12361 & v12013)
  t473 = (v12368 + v3159)
  t474 = (v12383 << 0x30)
  t475 = (v12375 + v12385)
  t476 = (v12400 * v12402)
  t477 = (v12410 * v12402)
  t478 = (v12433 * v12084)
  t479 = (v12425 + v12451)
  t480 = (v12443 - v12451)
  t481 = (v12463 * v12325)
  t482 = (v12471 + v12455)
  t483 = (v12525 * v12500)
  t484 = (v12531 + v12527)
  t485 = (v12556 * v12056)
  t486 = (v12558 * v12325)
  t487 = (v12562 + v5741)
  t488 = (v12311 - v12585)
  t489 = (v12603 * v12084)
  t490 = -(v12611)
  t491 = (v12623 + v12615)
  t492 = (v12585 + v12639)
  t493 = (v12651 - v12639)
  t494 = (v12653 * v12661)
  t495 = (v12639 + v12663)
  t496 = (v12587 - v12667)
  t497 = -(v12687)
  t498 = (v12663 + v12643)
  t499 = (v12715 + v12703)
  t500 = (v12779 * v12084)
  t501 = (v12801 - v12793)
  t502 = (v12803 * v12661)
  t503 = (v12815 - v12793)
  t504 = (v12817 - v12811)
  t505 = (v12833 + v12825)
  t506 = (v12843 - v12793)
  t507 = (v12845 - v12811)
  t508 = (v12873 + v12865)
  t509 = (v12787 + v12775)
  t510 = (v12883 + v12811)
  t511 = (v12907 + v12899)
  t512 = (v12968 * v12791)
  t513 = (v13000 + v12976)
  t514 = (v13044 + v9129)
  t515 = (v12615 - v12635)
  t516 = (v13085 + v13077)
  t517 = (v13087 + 0x4f819)
  t518 = (v13095 * v12661)
  t519 = (v13077 - v13103)
  t520 = (v13115 + v13107)
  t521 = (v13137 + v13129)
  t522 = (v13129 - v13147)
  t523 = (v13159 + v13151)
  t524 = (v13173 + v12611)
  t525 = (v13181 + v12635)
  t526 = (v13189 + v13103)
  t527 = (v13205 + v13147)
  t528 = (v13229 + v13221)
  t529 = (v13231 + v10237)
  t530 = extract<63:56>(v2048)
  t531 = extract<55:48>(v2048)
  t532 = extract<47:40>(v2048)
  t533 = extract<39:32>(v2048)
  t534 = extract<31:24>(v2048)
  t535 = extract<23:16>(v2048)
  t536 = extract<15:8>(v2048)
  t537 = extract<63:56>(v2050)
  t538 = extract<55:48>(v2050)
  t539 = extract<47:40>(v2050)
  t540 = extract<39:32>(v2050)
  t541 = extract<31:24>(v2050)
  t542 = extract<23:16>(v2050)
  t543 = extract<15:8>(v2050)
  t544 = extract<63:56>(v2054)
  t545 = extract<55:48>(v2054)
  t546 = extract<47:40>(v2054)
  t547 = extract<39:32>(v2054)
  t548 = extract<31:24>(v2054)
  t549 = extract<23:16>(v2054)
  t550 = extract<15:8>(v2054)
  t551 = extract<63:56>(v2058)
  t552 = extract<55:48>(v2058)
  t553 = extract<47:40>(v2058)
  t554 = extract<39:32>(v2058)
  t555 = extract<31:24>(v2058)
  t556 = extract<23:16>(v2058)
  t557 = extract<15:8>(v2058)
  t558 = extract<63:56>(v2056)
  t559 = extract<55:48>(v2056)
  t560 = extract<47:40>(v2056)
  t561 = extract<39:32>(v2056)
  t562 = extract<31:24>(v2056)
  t563 = extract<23:16>(v2056)
  t564 = extract<15:8>(v2056)
  t565 = extract<63:56>(v2051)
  t566 = extract<55:48>(v2051)
  t567 = extract<47:40>(v2051)
  t568 = extract<39:32>(v2051)
  t569 = extract<31:24>(v2051)
  t570 = extract<23:16>(v2051)
  t571 = extract<15:8>(v2051)
  t572 = extract<63:56>(v2053)
  t573 = extract<55:48>(v2053)
  t574 = extract<47:40>(v2053)
  t575 = extract<39:32>(v2053)
  t576 = extract<31:24>(v2053)
  t577 = extract<23:16>(v2053)
  t578 = extract<15:8>(v2053)
  t579 = extract<63:56>(v2055)
  t580 = extract<55:48>(v2055)
  t581 = extract<47:40>(v2055)
  t582 = extract<39:32>(v2055)
  t583 = extract<31:24>(v2055)
  t584 = extract<23:16>(v2055)
  t585 = extract<15:8>(v2055)
  t586 = extract<63:56>(v2057)
  t587 = extract<55:48>(v2057)
  t588 = extract<47:40>(v2057)
  t589 = extract<39:32>(v2057)
  t590 = extract<31:24>(v2057)
  t591 = extract<23:16>(v2057)
  t592 = extract<15:8>(v2057)
  t593 = extract<63:56>(v2403)
  t594 = extract<55:48>(v2403)
  t595 = extract<47:40>(v2403)
  t596 = extract<39:32>(v2403)
  t597 = extract<31:24>(v2403)
  t598 = extract<23:16>(v2403)
  t599 = extract<15:8>(v2403)
  t600 = extract<63:56>(v2059)
  t601 = extract<55:48>(v2059)
  t602 = extract<47:40>(v2059)
  t603 = extract<39:32>(v2059)
  t604 = extract<31:24>(v2059)
  t605 = extract<23:16>(v2059)
  t606 = extract<15:8>(v2059)
  t607 = extract<63:56>(v2049)
  t608 = extract<55:48>(v2049)
  t609 = extract<47:40>(v2049)
  t610 = extract<39:32>(v2049)
  t611 = extract<31:24>(v2049)
  t612 = extract<23:16>(v2049)
  t613 = extract<15:8>(v2049)
  t614 = extract<63:56>(v2794)
  t615 = extract<55:48>(v2794)
  t616 = extract<47:40>(v2794)
  t617 = extract<39:32>(v2794)
  t618 = extract<31:24>(v2794)
  t619 = extract<23:16>(v2794)
  t620 = extract<15:8>(v2794)
  t621 = extract<31:0>(v2792)
  t622 = (v2809 & 0xffffff)
  t623 = extract<31:24>(v2812)
  t624 = extract<23:16>(v2812)
  t625 = extract<15:8>(v2812)
  t626 = extract<31:0>((v2831 + v2792))
  t627 = (v2835 & 0xffffff)
  t628 = extract<63:56>(v2792)
  t629 = extract<55:48>(v2792)
  t630 = extract<47:40>(v2792)
  t631 = extract<39:32>(v2792)
  t632 = extract<31:24>(v2792)
  t633 = extract<23:16>(v2792)
  t634 = extract<15:8>(v2792)
  t635 = extract<31:0>(v2861)
  t636 = extract<63:56>(v2861)
  t637 = extract<55:48>(v2861)
  t638 = extract<47:40>(v2861)
  t639 = extract<39:32>(v2861)
  t640 = extract<31:24>(v2861)
  t641 = extract<23:16>(v2861)
  t642 = extract<15:8>(v2861)
  t643 = (v2868 & 0xffffff)
  t644 = extract<31:24>(v2884)
  t645 = extract<23:16>(v2884)
  t646 = extract<15:8>(v2884)
  t647 = (v2812 - v2838)
  t648 = (extract<31:0>(v2903) + extract<31:0>(v2925))
  t649 = extract<31:0>((v2928 + v2871))
  t650 = (v2936 & 0xffffff)
  t651 = extract<63:56>(v2965)
  t652 = extract<55:48>(v2965)
  t653 = extract<47:40>(v2965)
  t654 = extract<39:32>(v2965)
  t655 = extract<31:24>(v2965)
  t656 = extract<23:16>(v2965)
  t657 = extract<15:8>(v2965)
  t658 = (extract<31:0>(v2983) + extract<31:0>(v2965))
  t659 = (v2884 - v2941)
  t660 = (v2927 & 0xffffff)
  t661 = (extract<31:0>(v3030) & extract<31:0>(v2925))
  t662 = (v3032 | extract<31:0>(v3014))
  t663 = (v3042 + v2990)
  t664 = extract<63:56>(v3075)
  t665 = extract<55:48>(v3075)
  t666 = extract<47:40>(v3075)
  t667 = extract<39:32>(v3075)
  t668 = extract<31:24>(v3075)
  t669 = extract<23:16>(v3075)
  t670 = extract<15:8>(v3075)
  t671 = extract<63:56>(v3159)
  t672 = extract<55:48>(v3159)
  t673 = extract<47:40>(v3159)
  t674 = extract<39:32>(v3159)
  t675 = extract<31:24>(v3159)
  t676 = extract<23:16>(v3159)
  t677 = extract<15:8>(v3159)
  t678 = extract<63:56>(v3176)
  t679 = extract<55:48>(v3176)
  t680 = extract<47:40>(v3176)
  t681 = extract<39:32>(v3176)
  t682 = extract<31:24>(v3176)
  t683 = extract<23:16>(v3176)
  t684 = extract<15:8>(v3176)
  t685 = extract<63:56>(v3195)
  t686 = extract<55:48>(v3195)
  t687 = extract<47:40>(v3195)
  t688 = extract<39:32>(v3195)
  t689 = extract<31:24>(v3195)
  t690 = extract<23:16>(v3195)
  t691 = extract<15:8>(v3195)
  t692 = extract<63:56>(v3212)
  t693 = extract<55:48>(v3212)
  t694 = extract<47:40>(v3212)
  t695 = extract<39:32>(v3212)
  t696 = extract<31:24>(v3212)
  t697 = extract<23:16>(v3212)
  t698 = extract<15:8>(v3212)
  t699 = extract<63:56>(v3239)
  t700 = extract<55:48>(v3239)
  t701 = extract<47:40>(v3239)
  t702 = extract<39:32>(v3239)
  t703 = extract<31:24>(v3239)
  t704 = extract<23:16>(v3239)
  t705 = extract<15:8>(v3239)
  t706 = (v3232 - v3212)
  t707 = (extract<31:0>(v3239) + zext<?>(v3259))
  t708 = extract<63:56>(v3320)
  t709 = extract<55:48>(v3320)
  t710 = extract<47:40>(v3320)
  t711 = extract<39:32>(v3320)
  t712 = extract<31:24>(v3320)
  t713 = extract<23:16>(v3320)
  t714 = extract<15:8>(v3320)
  t715 = extract<63:56>(v3335)
  t716 = extract<55:48>(v3335)
  t717 = extract<47:40>(v3335)
  t718 = extract<39:32>(v3335)
  t719 = extract<31:24>(v3335)
  t720 = extract<23:16>(v3335)
  t721 = extract<15:8>(v3335)
  t722 = extract<31:0>(v3350)
  t723 = (((((v3694 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390)))) & extract<7:0>(v3350)) ^ (((v3694 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3390) & extract<7:0>(v3350)) ^ extract<7:0>(v3390)))))
  t724 = zext<?>(v3728)
  t725 = extract<63:56>(v3730)
  t726 = extract<55:48>(v3730)
  t727 = extract<47:40>(v3730)
  t728 = extract<39:32>(v3730)
  t729 = extract<31:24>(v3729)
  t730 = extract<23:16>(v3729)
  t731 = extract<15:8>(v3729)
  t732 = extract<63:56>(v3789)
  t733 = extract<55:48>(v3789)
  t734 = extract<47:40>(v3789)
  t735 = extract<39:32>(v3789)
  t736 = extract<31:24>(v3789)
  t737 = extract<23:16>(v3789)
  t738 = extract<15:8>(v3789)
  t739 = extract<63:56>(v3840)
  t740 = extract<55:48>(v3840)
  t741 = extract<47:40>(v3840)
  t742 = extract<39:32>(v3840)
  t743 = extract<31:24>(v3840)
  t744 = extract<23:16>(v3840)
  t745 = extract<15:8>(v3840)
  t746 = extract<63:56>(v3853)
  t747 = extract<55:48>(v3853)
  t748 = extract<47:40>(v3853)
  t749 = extract<39:32>(v3853)
  t750 = extract<31:24>(v3853)
  t751 = extract<23:16>(v3853)
  t752 = extract<15:8>(v3853)
  t753 = extract<63:56>(v3879)
  t754 = extract<55:48>(v3879)
  t755 = extract<47:40>(v3879)
  t756 = extract<39:32>(v3879)
  t757 = extract<31:24>(v3879)
  t758 = extract<23:16>(v3879)
  t759 = extract<15:8>(v3879)
  t760 = extract<63:56>(v3918)
  t761 = extract<55:48>(v3918)
  t762 = extract<47:40>(v3918)
  t763 = extract<39:32>(v3918)
  t764 = extract<31:24>(v3918)
  t765 = extract<23:16>(v3918)
  t766 = extract<15:8>(v3918)
  t767 = (v4413 - v3212)
  t768 = (extract<31:0>(v4428) + zext<?>(v4422))
  t769 = extract<63:56>(v4477)
  t770 = extract<55:48>(v4477)
  t771 = extract<47:40>(v4477)
  t772 = extract<39:32>(v4477)
  t773 = extract<31:24>(v4477)
  t774 = extract<23:16>(v4477)
  t775 = extract<15:8>(v4477)
  t776 = extract<63:56>(v4504)
  t777 = extract<55:48>(v4504)
  t778 = extract<47:40>(v4504)
  t779 = extract<39:32>(v4504)
  t780 = extract<31:24>(v4504)
  t781 = extract<23:16>(v4504)
  t782 = extract<15:8>(v4504)
  t783 = extract<31:0>(v5741)
  t784 = (v5747 & 0xfff000)
  t785 = extract<63:56>(v5741)
  t786 = extract<55:48>(v5741)
  t787 = extract<47:40>(v5741)
  t788 = extract<39:32>(v5741)
  t789 = extract<31:24>(v5741)
  t790 = extract<23:16>(v5741)
  t791 = extract<15:8>(v5741)
  t792 = (v5760 & 0xfff)
  t793 = (0x12d * v5778)
  t794 = extract<31:24>(v5821)
  t795 = extract<23:16>(v5821)
  t796 = extract<15:8>(v5821)
  t797 = (0xeb8 * v5778)
  t798 = extract<63:56>(v5850)
  t799 = extract<55:48>(v5850)
  t800 = extract<47:40>(v5850)
  t801 = extract<39:32>(v5850)
  t802 = extract<31:24>(v5849)
  t803 = extract<23:16>(v5849)
  t804 = extract<15:8>(v5849)
  t805 = (v5849 << 0xc)
  t806 = (v5750 >> 0xc)
  t807 = (0x12d * v5875)
  t808 = (v5887 << 0xc)
  t809 = (v5894 + v5821)
  t810 = (v5902 + v5867)
  t811 = (v5902 & 0xffffff)
  t812 = extract<31:0>((v5914 + v5932))
  t813 = (v5934 & 0xffffff)
  t814 = extract<63:56>(v5938)
  t815 = extract<55:48>(v5938)
  t816 = extract<47:40>(v5938)
  t817 = extract<39:32>(v5938)
  t818 = extract<31:24>(v5937)
  t819 = extract<23:16>(v5937)
  t820 = extract<15:8>(v5937)
  t821 = extract<31:0>((v5932 + v5914))
  t822 = (v5956 + 0x8)
  t823 = (v5959 & 0xffffff)
  t824 = extract<63:56>(v5969)
  t825 = extract<55:48>(v5969)
  t826 = extract<47:40>(v5969)
  t827 = extract<39:32>(v5969)
  t828 = extract<31:24>(v5968)
  t829 = extract<23:16>(v5968)
  t830 = extract<15:8>(v5968)
  t831 = extract<31:0>(v5989)
  t832 = (v5996 & 0xfff000)
  t833 = (extract<31:0>(v5989) & 0xfff)
  t834 = (0x12d * v6009)
  t835 = extract<63:56>(v6029)
  t836 = extract<55:48>(v6029)
  t837 = extract<47:40>(v6029)
  t838 = extract<39:32>(v6029)
  t839 = extract<31:24>(v6028)
  t840 = extract<23:16>(v6028)
  t841 = extract<15:8>(v6028)
  t842 = extract<63:56>(v6010)
  t843 = extract<55:48>(v6010)
  t844 = extract<47:40>(v6010)
  t845 = extract<39:32>(v6010)
  t846 = extract<31:24>(v6009)
  t847 = extract<23:16>(v6009)
  t848 = extract<15:8>(v6009)
  t849 = (extract<31:0>(v6055) + v6028)
  t850 = extract<31:24>(v5778)
  t851 = extract<23:16>(v5778)
  t852 = extract<15:8>(v5778)
  t853 = extract<7:0>(v5778)
  t854 = (0xc5d * v5778)
  t855 = extract<31:24>(v6120)
  t856 = extract<23:16>(v6120)
  t857 = extract<15:8>(v6120)
  t858 = extract<31:24>(v5875)
  t859 = extract<23:16>(v5875)
  t860 = extract<15:8>(v5875)
  t861 = (0xeb8 * v5875)
  t862 = extract<63:56>(v6144)
  t863 = extract<55:48>(v6144)
  t864 = extract<47:40>(v6144)
  t865 = extract<39:32>(v6144)
  t866 = extract<31:24>(v6143)
  t867 = extract<23:16>(v6143)
  t868 = extract<15:8>(v6143)
  t869 = (0x258 * v5778)
  t870 = extract<31:24>(v6173)
  t871 = extract<23:16>(v6173)
  t872 = extract<15:8>(v6173)
  t873 = (v6173 << 0xc)
  t874 = extract<63:56>(v6188)
  t875 = extract<55:48>(v6188)
  t876 = extract<47:40>(v6188)
  t877 = extract<39:32>(v6188)
  t878 = extract<31:24>(v6187)
  t879 = extract<23:16>(v6187)
  t880 = extract<15:8>(v6187)
  t881 = (0xeb8 * v6009)
  t882 = extract<31:24>(v6208)
  t883 = extract<23:16>(v6208)
  t884 = extract<15:8>(v6208)
  t885 = (v6208 << 0xc)
  t886 = extract<63:56>(v6223)
  t887 = extract<55:48>(v6223)
  t888 = extract<47:40>(v6223)
  t889 = extract<39:32>(v6223)
  t890 = extract<31:24>(v6222)
  t891 = extract<23:16>(v6222)
  t892 = extract<15:8>(v6222)
  t893 = (0xc5d * v5875)
  t894 = extract<31:24>(v6241)
  t895 = extract<23:16>(v6241)
  t896 = extract<15:8>(v6241)
  t897 = (v6241 << 0xc)
  t898 = (v5849 >> 0xc)
  t899 = extract<63:56>(v6266)
  t900 = extract<55:48>(v6266)
  t901 = extract<47:40>(v6266)
  t902 = extract<39:32>(v6266)
  t903 = extract<31:24>(v6265)
  t904 = extract<23:16>(v6265)
  t905 = extract<15:8>(v6265)
  t906 = (v6001 >> 0xc)
  t907 = extract<31:24>(v6284)
  t908 = extract<23:16>(v6284)
  t909 = extract<15:8>(v6284)
  t910 = (0x12d * v6284)
  t911 = extract<31:24>(v6299)
  t912 = extract<23:16>(v6299)
  t913 = extract<15:8>(v6299)
  t914 = extract<7:0>(v6299)
  t915 = (v6299 << 0xc)
  t916 = extract<63:56>(v6314)
  t917 = extract<55:48>(v6314)
  t918 = extract<47:40>(v6314)
  t919 = extract<39:32>(v6314)
  t920 = extract<31:24>(v6313)
  t921 = extract<23:16>(v6313)
  t922 = extract<15:8>(v6313)
  t923 = (v5887 >> 0xc)
  t924 = (v5821 - v5924)
  t925 = extract<31:0>(v6357)
  t926 = (v5913 & 0xffffff)
  t927 = (v5924 - v6364)
  t928 = extract<31:0>(v6387)
  t929 = (v2812 - v5937)
  t930 = (v6057 + v6143)
  t931 = (v6415 + v6120)
  t932 = extract<31:0>((v6223 + v6266))
  t933 = (v6426 + v6435)
  t934 = (v6313 + v6334)
  t935 = (v6447 + v6187)
  t936 = (v6438 + v6456)
  t937 = (v6465 + v6255)
  t938 = (((~(v6351) & ~(v6355)) == 1) ? 0x1 : 0x0)
  t939 = (v6474 + v6359)
  t940 = (((~(v6381) & ~(v6385)) == 1) ? 0x1 : 0x0)
  t941 = (v6492 + v6389)
  t942 = (v6510 + extract<31:0>(v6409))
  t943 = extract<63:56>(v6520)
  t944 = extract<55:48>(v6520)
  t945 = extract<47:40>(v6520)
  t946 = extract<39:32>(v6520)
  t947 = extract<31:24>(v6519)
  t948 = extract<23:16>(v6519)
  t949 = extract<15:8>(v6519)
  t950 = (v6519 & 0xffffff)
  t951 = (v5968 - 0x8)
  t952 = (v6519 + extract<31:0>(v6570))
  t953 = extract<63:56>(v6590)
  t954 = extract<55:48>(v6590)
  t955 = extract<47:40>(v6590)
  t956 = extract<39:32>(v6590)
  t957 = extract<31:24>(v6590)
  t958 = extract<23:16>(v6590)
  t959 = extract<15:8>(v6590)
  t960 = (v2884 - v6545)
  t961 = extract<31:0>((v6413 + v6625))
  t962 = (v6627 + v6120)
  t963 = (v6630 + v6435)
  t964 = (v6639 + v6456)
  t965 = (v6648 + v6255)
  t966 = (v6657 + v6359)
  t967 = (v6666 + v6389)
  t968 = (v6675 & 0xffffff)
  t969 = extract<31:24>(v6688)
  t970 = extract<23:16>(v6688)
  t971 = extract<15:8>(v6688)
  t972 = (v6675 + extract<31:0>(v6409))
  t973 = (v6703 & 0xffffff)
  t974 = (extract<31:0>(v6726) & extract<31:0>(v6409))
  t975 = (v6728 | extract<31:0>(v6623))
  t976 = (v6736 + extract<31:0>(v2965))
  t977 = (v6572 & 0xffffff)
  t978 = (extract<31:0>(v6767) & extract<31:0>(v6570))
  t979 = extract<63:56>(v6770)
  t980 = extract<55:48>(v6770)
  t981 = extract<47:40>(v6770)
  t982 = extract<39:32>(v6770)
  t983 = extract<31:24>(v6769)
  t984 = extract<23:16>(v6769)
  t985 = extract<15:8>(v6769)
  t986 = extract<31:0>(v6792)
  t987 = (v6799 & 0xfff)
  t988 = (0x12d * v6804)
  t989 = extract<31:24>(v6816)
  t990 = extract<23:16>(v6816)
  t991 = extract<15:8>(v6816)
  t992 = extract<7:0>(v6816)
  t993 = extract<31:24>(v6804)
  t994 = extract<23:16>(v6804)
  t995 = extract<15:8>(v6804)
  t996 = (0xeb8 * v6284)
  t997 = (0xc5d * v6009)
  t998 = extract<31:24>(v6850)
  t999 = extract<23:16>(v6850)
  t1000 = extract<15:8>(v6850)
  t1001 = (0x258 * v5875)
  t1002 = extract<31:24>(v6868)
  t1003 = extract<23:16>(v6868)
  t1004 = extract<15:8>(v6868)
  t1005 = extract<7:0>(v6868)
  t1006 = extract<31:24>((v6173 >> 0xc))
  t1007 = extract<23:16>((v6173 >> 0xc))
  t1008 = extract<15:8>((v6173 >> 0xc))
  t1009 = (v6173 >> 0xc)
  t1010 = extract<31:24>((v6241 >> 0xc))
  t1011 = extract<23:16>((v6241 >> 0xc))
  t1012 = extract<15:8>((v6241 >> 0xc))
  t1013 = (v6241 >> 0xc)
  t1014 = extract<31:24>((v6208 >> 0xc))
  t1015 = extract<23:16>((v6208 >> 0xc))
  t1016 = extract<15:8>((v6208 >> 0xc))
  t1017 = (v6208 >> 0xc)
  t1018 = (0xeb8 * v6804)
  t1019 = extract<31:24>(v6916)
  t1020 = extract<23:16>(v6916)
  t1021 = extract<15:8>(v6916)
  t1022 = extract<31:24>((v6299 >> 0xc))
  t1023 = extract<23:16>((v6299 >> 0xc))
  t1024 = extract<15:8>((v6299 >> 0xc))
  t1025 = extract<7:0>((v6299 >> 0xc))
  t1026 = (v6299 >> 0xc)
  t1027 = (0x3d258c5d * v6284)
  t1028 = extract<63:56>(v6943)
  t1029 = extract<55:48>(v6943)
  t1030 = extract<47:40>(v6943)
  t1031 = extract<39:32>(v6943)
  t1032 = extract<31:24>(v6942)
  t1033 = extract<23:16>(v6942)
  t1034 = extract<15:8>(v6942)
  t1035 = (0xf3d * v5778)
  t1036 = (extract<31:0>(v6792) >> 0xc)
  t1037 = extract<63:56>(v6984)
  t1038 = extract<55:48>(v6984)
  t1039 = extract<47:40>(v6984)
  t1040 = extract<39:32>(v6984)
  t1041 = extract<31:24>(v6983)
  t1042 = extract<23:16>(v6983)
  t1043 = extract<15:8>(v6983)
  t1044 = (0x12d * v6983)
  t1045 = extract<31:24>(v7002)
  t1046 = extract<23:16>(v7002)
  t1047 = extract<15:8>(v7002)
  t1048 = (0x258 * v6009)
  t1049 = extract<31:24>(v7014)
  t1050 = extract<23:16>(v7014)
  t1051 = extract<15:8>(v7014)
  t1052 = (0x8 * extract<31:0>(v6788))
  t1053 = (0x8f3d * v5875)
  t1054 = (v6313 + v6028)
  t1055 = (v7051 & 0xffffff)
  t1056 = (v6028 - v7064)
  t1057 = extract<31:0>(v7087)
  t1058 = (v7051 + v6222)
  t1059 = (v6255 + v6120)
  t1060 = (v7107 & 0xffffff)
  t1061 = extract<31:0>((v7108 + v7126))
  t1062 = (v7128 & 0xffffff)
  t1063 = (v7096 & 0xffffff)
  t1064 = (v7064 - v7139)
  t1065 = (v6265 + v6143)
  t1066 = (v7166 + v7107)
  t1067 = (v6334 + v6187)
  t1068 = (v7184 + v7175)
  t1069 = (v7193 + v6359)
  t1070 = (v7202 + v6389)
  t1071 = (v7211 & 0xffffff)
  t1072 = (v7131 - v7222)
  t1073 = (v7002 + v6916)
  t1074 = (v7249 + v7014)
  t1075 = (v7035 + v6942)
  t1076 = (v7267 + v7040)
  t1077 = (v7276 + v7258)
  t1078 = (v6841 + v6816)
  t1079 = (v7294 + v6850)
  t1080 = (v7312 + v6868)
  t1081 = (v7315 + v7303)
  t1082 = (v7333 + (v6173 >> 0xc))
  t1083 = (v7336 + v7324)
  t1084 = (v6978 + (v6241 >> 0xc))
  t1085 = (v7354 + v7345)
  t1086 = (v7285 << 0xc)
  t1087 = (v7118 - v6120)
  t1088 = ((v7363 + extract<31:0>(v7087)) + zext<?>(v7382))
  t1089 = (v7131 - v7118)
  t1090 = ((extract<31:0>(v7162) + v7388) + zext<?>(v7399))
  t1091 = (v7405 + v7372)
  t1092 = (v6688 - v7139)
  t1093 = ((v7414 + extract<31:0>(v7245)) + zext<?>(v7425))
  t1094 = (v7431 + v6744)
  t1095 = extract<63:56>(v7441)
  t1096 = extract<55:48>(v7441)
  t1097 = extract<47:40>(v7441)
  t1098 = extract<39:32>(v7441)
  t1099 = extract<31:24>(v7440)
  t1100 = extract<23:16>(v7440)
  t1101 = extract<15:8>(v7440)
  t1102 = (v6769 + v7440)
  t1103 = extract<63:56>(v7647)
  t1104 = extract<55:48>(v7647)
  t1105 = extract<47:40>(v7647)
  t1106 = extract<39:32>(v7647)
  t1107 = extract<31:24>(v7647)
  t1108 = extract<23:16>(v7647)
  t1109 = extract<15:8>(v7647)
  t1110 = extract<63:56>(v7770)
  t1111 = extract<55:48>(v7770)
  t1112 = extract<47:40>(v7770)
  t1113 = extract<39:32>(v7770)
  t1114 = extract<31:24>(v7770)
  t1115 = extract<23:16>(v7770)
  t1116 = extract<15:8>(v7770)
  t1117 = extract<63:56>(v8007)
  t1118 = extract<55:48>(v8007)
  t1119 = extract<47:40>(v8007)
  t1120 = extract<39:32>(v8007)
  t1121 = extract<31:24>(v8007)
  t1122 = extract<23:16>(v8007)
  t1123 = extract<15:8>(v8007)
  t1124 = (v8323 - v3212)
  t1125 = ((extract<31:0>(v8330) + extract<31:0>(v3239)) + zext<?>(v8339))
  t1126 = extract<63:56>(v8385)
  t1127 = extract<55:48>(v8385)
  t1128 = extract<47:40>(v8385)
  t1129 = extract<39:32>(v8385)
  t1130 = extract<31:24>(v8385)
  t1131 = extract<23:16>(v8385)
  t1132 = extract<15:8>(v8385)
  t1133 = extract<63:56>(v8414)
  t1134 = extract<55:48>(v8414)
  t1135 = extract<47:40>(v8414)
  t1136 = extract<39:32>(v8414)
  t1137 = extract<31:24>(v8414)
  t1138 = extract<23:16>(v8414)
  t1139 = extract<15:8>(v8414)
  t1140 = (v9036 - v9043)
  t1141 = (extract<31:0>(v9055) & extract<31:0>(v8983))
  t1142 = extract<63:56>(v9058)
  t1143 = extract<55:48>(v9058)
  t1144 = extract<47:40>(v9058)
  t1145 = extract<39:32>(v9058)
  t1146 = extract<31:24>(v9057)
  t1147 = extract<23:16>(v9057)
  t1148 = extract<15:8>(v9057)
  t1149 = extract<63:56>(v9129)
  t1150 = extract<55:48>(v9129)
  t1151 = extract<47:40>(v9129)
  t1152 = extract<39:32>(v9129)
  t1153 = extract<31:24>(v9129)
  t1154 = extract<23:16>(v9129)
  t1155 = extract<15:8>(v9129)
  t1156 = (v3728 & 0x1)
  t1157 = zext<?>(v9454)
  t1158 = extract<63:56>(v9456)
  t1159 = extract<55:48>(v9456)
  t1160 = extract<47:40>(v9456)
  t1161 = extract<39:32>(v9456)
  t1162 = extract<31:24>(v9455)
  t1163 = extract<23:16>(v9455)
  t1164 = extract<15:8>(v9455)
  t1165 = extract<63:56>(v9469)
  t1166 = extract<55:48>(v9469)
  t1167 = extract<47:40>(v9469)
  t1168 = extract<39:32>(v9469)
  t1169 = extract<31:24>(v9469)
  t1170 = extract<23:16>(v9469)
  t1171 = extract<15:8>(v9469)
  t1172 = extract<63:56>(v10237)
  t1173 = extract<55:48>(v10237)
  t1174 = extract<47:40>(v10237)
  t1175 = extract<39:32>(v10237)
  t1176 = extract<31:24>(v10237)
  t1177 = extract<23:16>(v10237)
  t1178 = extract<15:8>(v10237)
  t1179 = extract<31:0>(v10302)
  t1180 = extract<63:56>(v10429)
  t1181 = extract<55:48>(v10429)
  t1182 = extract<47:40>(v10429)
  t1183 = extract<39:32>(v10429)
  t1184 = extract<31:24>(v10429)
  t1185 = extract<23:16>(v10429)
  t1186 = extract<15:8>(v10429)
  t1187 = extract<63:56>(v10534)
  t1188 = extract<55:48>(v10534)
  t1189 = extract<47:40>(v10534)
  t1190 = extract<39:32>(v10534)
  t1191 = extract<31:24>(v10534)
  t1192 = extract<23:16>(v10534)
  t1193 = extract<15:8>(v10534)
  t1194 = ((0x12 | v9454) & 0x1)
  t1195 = zext<?>(v10608)
  t1196 = extract<63:56>(v10625)
  t1197 = extract<55:48>(v10625)
  t1198 = extract<47:40>(v10625)
  t1199 = extract<39:32>(v10625)
  t1200 = extract<31:24>(v10625)
  t1201 = extract<23:16>(v10625)
  t1202 = extract<15:8>(v10625)
  t1203 = extract<63:56>(v10644)
  t1204 = extract<55:48>(v10644)
  t1205 = extract<47:40>(v10644)
  t1206 = extract<39:32>(v10644)
  t1207 = extract<31:24>(v10644)
  t1208 = extract<23:16>(v10644)
  t1209 = extract<15:8>(v10644)
  t1210 = extract<63:56>(v10612)
  t1211 = extract<55:48>(v10612)
  t1212 = extract<47:40>(v10612)
  t1213 = extract<39:32>(v10612)
  t1214 = extract<31:24>(v10612)
  t1215 = extract<23:16>(v10612)
  t1216 = extract<15:8>(v10612)
  t1217 = extract<63:56>(v10692)
  t1218 = extract<55:48>(v10692)
  t1219 = extract<47:40>(v10692)
  t1220 = extract<39:32>(v10692)
  t1221 = extract<31:24>(v10692)
  t1222 = extract<23:16>(v10692)
  t1223 = extract<15:8>(v10692)
  t1224 = extract<63:56>(v10750)
  t1225 = extract<55:48>(v10750)
  t1226 = extract<47:40>(v10750)
  t1227 = extract<39:32>(v10750)
  t1228 = extract<31:24>(v10750)
  t1229 = extract<23:16>(v10750)
  t1230 = extract<15:8>(v10750)
  t1231 = extract<63:56>(v10792)
  t1232 = extract<55:48>(v10792)
  t1233 = extract<47:40>(v10792)
  t1234 = extract<39:32>(v10792)
  t1235 = extract<31:24>(v10792)
  t1236 = extract<23:16>(v10792)
  t1237 = extract<15:8>(v10792)
  t1238 = (0x1ee * v5778)
  t1239 = (0x1ee * v5875)
  t1240 = (v10848 << 0xc)
  t1241 = (v10855 + v10839)
  t1242 = (0x188 * v5778)
  t1243 = extract<63:56>(v10882)
  t1244 = extract<55:48>(v10882)
  t1245 = extract<47:40>(v10882)
  t1246 = extract<39:32>(v10882)
  t1247 = extract<31:24>(v10881)
  t1248 = extract<23:16>(v10881)
  t1249 = extract<15:8>(v10881)
  t1250 = (v10881 << 0xc)
  t1251 = (v10897 + v10863)
  t1252 = (v10863 & 0xffffff)
  t1253 = (v10905 & 0xffffff)
  t1254 = (0x26e * v5778)
  t1255 = extract<31:24>(v10975)
  t1256 = extract<23:16>(v10975)
  t1257 = extract<15:8>(v10975)
  t1258 = (0x1ee * v6009)
  t1259 = extract<63:56>(v10992)
  t1260 = extract<55:48>(v10992)
  t1261 = extract<47:40>(v10992)
  t1262 = extract<39:32>(v10992)
  t1263 = extract<31:24>(v10991)
  t1264 = extract<23:16>(v10991)
  t1265 = extract<15:8>(v10991)
  t1266 = (0x188 * v5875)
  t1267 = extract<63:56>(v11010)
  t1268 = extract<55:48>(v11010)
  t1269 = extract<47:40>(v11010)
  t1270 = extract<39:32>(v11010)
  t1271 = extract<31:24>(v11009)
  t1272 = extract<23:16>(v11009)
  t1273 = extract<15:8>(v11009)
  t1274 = (0x188 * v6009)
  t1275 = extract<31:24>(v11027)
  t1276 = extract<23:16>(v11027)
  t1277 = extract<15:8>(v11027)
  t1278 = (v11027 << 0xc)
  t1279 = extract<63:56>(v11042)
  t1280 = extract<55:48>(v11042)
  t1281 = extract<47:40>(v11042)
  t1282 = extract<39:32>(v11042)
  t1283 = extract<31:24>(v11041)
  t1284 = extract<23:16>(v11041)
  t1285 = extract<15:8>(v11041)
  t1286 = (0xe59 * v5778)
  t1287 = extract<31:24>(v11078)
  t1288 = extract<23:16>(v11078)
  t1289 = extract<15:8>(v11078)
  t1290 = extract<7:0>(v11078)
  t1291 = (v11078 << 0xc)
  t1292 = extract<63:56>(v11093)
  t1293 = extract<55:48>(v11093)
  t1294 = extract<47:40>(v11093)
  t1295 = extract<39:32>(v11093)
  t1296 = extract<31:24>(v11092)
  t1297 = extract<23:16>(v11092)
  t1298 = extract<15:8>(v11092)
  t1299 = (v10848 >> 0xc)
  t1300 = (0x26e * v5875)
  t1301 = extract<31:24>(v11119)
  t1302 = extract<23:16>(v11119)
  t1303 = extract<15:8>(v11119)
  t1304 = (v11119 << 0xc)
  t1305 = (0x1ee * v6284)
  t1306 = (v11143 << 0xc)
  t1307 = (v10881 >> 0xc)
  t1308 = extract<63:56>(v11161)
  t1309 = extract<55:48>(v11161)
  t1310 = extract<47:40>(v11161)
  t1311 = extract<39:32>(v11161)
  t1312 = extract<31:24>(v11160)
  t1313 = extract<23:16>(v11160)
  t1314 = extract<15:8>(v11160)
  t1315 = (v10839 - v10916)
  t1316 = (((~(v11188) & ~(v11192)) == 1) ? 0x1 : 0x0)
  t1317 = extract<31:0>(v11194)
  t1318 = (v10916 - v10924)
  t1319 = extract<31:0>(v11218)
  t1320 = extract<31:0>((v11227 + v11229))
  t1321 = (v11231 + v10975)
  t1322 = (v11234 + v11041)
  t1323 = (v11245 + v11111)
  t1324 = extract<31:0>((v11151 + v11161))
  t1325 = (v11263 + v11092)
  t1326 = (v11266 + v11254)
  t1327 = (v11275 + v11133)
  t1328 = (v11284 + extract<31:0>(v11194))
  t1329 = (v11293 + extract<31:0>(v11218))
  t1330 = extract<31:24>(v11302)
  t1331 = extract<23:16>(v11302)
  t1332 = extract<15:8>(v11302)
  t1333 = (0x1ee * v6804)
  t1334 = extract<31:24>(v11336)
  t1335 = extract<23:16>(v11336)
  t1336 = extract<15:8>(v11336)
  t1337 = (0x188 * v6804)
  t1338 = extract<31:24>(v11350)
  t1339 = extract<23:16>(v11350)
  t1340 = extract<15:8>(v11350)
  t1341 = (0x188 * v6284)
  t1342 = (v6284 * 0xc0e5926e)
  t1343 = extract<31:24>(v11369)
  t1344 = extract<23:16>(v11369)
  t1345 = extract<15:8>(v11369)
  t1346 = (0x1ee * v6983)
  t1347 = (0xc0 * v5778)
  t1348 = extract<31:24>(v11402)
  t1349 = extract<23:16>(v11402)
  t1350 = extract<15:8>(v11402)
  t1351 = extract<7:0>(v11402)
  t1352 = (0x26e * v6009)
  t1353 = extract<31:24>(v11418)
  t1354 = extract<23:16>(v11418)
  t1355 = extract<15:8>(v11418)
  t1356 = (0xe59 * v6009)
  t1357 = extract<31:24>(v11434)
  t1358 = extract<23:16>(v11434)
  t1359 = extract<15:8>(v11434)
  t1360 = extract<31:24>((v11302 & 0xffffff))
  t1361 = extract<23:16>((v11302 & 0xffffff))
  t1362 = extract<15:8>((v11302 & 0xffffff))
  t1363 = (v11302 & 0xffffff)
  t1364 = (0xe59 * v5875)
  t1365 = extract<31:24>(v11462)
  t1366 = extract<23:16>(v11462)
  t1367 = extract<15:8>(v11462)
  t1368 = extract<31:24>((v11027 >> 0xc))
  t1369 = extract<23:16>((v11027 >> 0xc))
  t1370 = extract<15:8>((v11027 >> 0xc))
  t1371 = (v11027 >> 0xc)
  t1372 = extract<31:24>((v11078 >> 0xc))
  t1373 = extract<23:16>((v11078 >> 0xc))
  t1374 = extract<15:8>((v11078 >> 0xc))
  t1375 = extract<7:0>((v11078 >> 0xc))
  t1376 = (v11078 >> 0xc)
  t1377 = (v11143 >> 0xc)
  t1378 = extract<31:24>((v11119 >> 0xc))
  t1379 = extract<23:16>((v11119 >> 0xc))
  t1380 = extract<15:8>((v11119 >> 0xc))
  t1381 = (v11119 >> 0xc)
  t1382 = (v5875 * 0x70c0)
  t1383 = extract<31:24>(v11518)
  t1384 = extract<23:16>(v11518)
  t1385 = extract<15:8>(v11518)
  t1386 = (0x7 * extract<31:0>(v5741))
  t1387 = (v11133 + v10975)
  t1388 = (v11542 & 0xffffff)
  t1389 = extract<31:24>(v11553)
  t1390 = extract<23:16>(v11553)
  t1391 = extract<15:8>(v11553)
  t1392 = (v11150 + v10991)
  t1393 = (v11570 & 0xffffff)
  t1394 = (v10991 - v11581)
  t1395 = (v11570 + v11041)
  t1396 = extract<31:0>((v11543 + v11615))
  t1397 = (v11617 & 0xffffff)
  t1398 = (v11606 & 0xffffff)
  t1399 = (v11581 - v11628)
  t1400 = (v11111 + v11009)
  t1401 = (v11653 + v11160)
  t1402 = (v11662 + v11542)
  t1403 = (v11671 + v11092)
  t1404 = (v11680 + extract<31:0>(v11194))
  t1405 = (v11689 + extract<31:0>(v11218))
  t1406 = (v11698 & 0xffffff)
  t1407 = (v11620 - v11709)
  t1408 = (v11381 + v11350)
  t1409 = (v11734 + v11434)
  t1410 = (v11518 + v11369)
  t1411 = (v11754 + v11537)
  t1412 = (v11763 + v11743)
  t1413 = (v11364 + v11336)
  t1414 = (v11781 + v11418)
  t1415 = (v11799 + v11462)
  t1416 = (v11802 + v11790)
  t1417 = (v11498 + v11402)
  t1418 = (v11820 + (v11078 >> 0xc))
  t1419 = (v11829 + v11811)
  t1420 = (v11838 + (v11119 >> 0xc))
  t1421 = (v11772 << 0xc)
  t1422 = (v11553 - v10975)
  t1423 = ((extract<31:0>(v11604) + v11847) + zext<?>(v11868))
  t1424 = (v11620 - v11553)
  t1425 = ((extract<31:0>(v11651) + v11874) + zext<?>(v11885))
  t1426 = (v11891 + v11856)
  t1427 = ((v11302 & 0xffffff) - v11628)
  t1428 = extract<63:56>(v11919)
  t1429 = extract<55:48>(v11919)
  t1430 = extract<47:40>(v11919)
  t1431 = extract<39:32>(v11919)
  t1432 = extract<31:24>(v11919)
  t1433 = extract<23:16>(v11919)
  t1434 = extract<15:8>(v11919)
  t1435 = extract<63:56>(v11932)
  t1436 = extract<55:48>(v11932)
  t1437 = extract<47:40>(v11932)
  t1438 = extract<39:32>(v11932)
  t1439 = extract<31:24>(v11932)
  t1440 = extract<23:16>(v11932)
  t1441 = extract<15:8>(v11932)
  t1442 = extract<63:56>(v11945)
  t1443 = extract<55:48>(v11945)
  t1444 = extract<47:40>(v11945)
  t1445 = extract<39:32>(v11945)
  t1446 = extract<31:24>(v11945)
  t1447 = extract<23:16>(v11945)
  t1448 = extract<15:8>(v11945)
  t1449 = extract<63:56>(v11958)
  t1450 = extract<55:48>(v11958)
  t1451 = extract<47:40>(v11958)
  t1452 = extract<39:32>(v11958)
  t1453 = extract<31:24>(v11958)
  t1454 = extract<23:16>(v11958)
  t1455 = extract<15:8>(v11958)
  t1456 = extract<63:56>(v11971)
  t1457 = extract<55:48>(v11971)
  t1458 = extract<47:40>(v11971)
  t1459 = extract<39:32>(v11971)
  t1460 = extract<31:24>(v11971)
  t1461 = extract<23:16>(v11971)
  t1462 = extract<15:8>(v11971)
  t1463 = ((v11900 + extract<31:0>(v11732)) + zext<?>(v11911))
  t1464 = extract<63:56>(v11993)
  t1465 = extract<55:48>(v11993)
  t1466 = extract<47:40>(v11993)
  t1467 = extract<39:32>(v11993)
  t1468 = extract<31:24>(v11993)
  t1469 = extract<23:16>(v11993)
  t1470 = extract<15:8>(v11993)
  t1471 = extract<63:56>(v12292)
  t1472 = extract<55:48>(v12292)
  t1473 = extract<47:40>(v12292)
  t1474 = extract<39:32>(v12292)
  t1475 = extract<31:24>(v12292)
  t1476 = extract<23:16>(v12292)
  t1477 = extract<15:8>(v12292)
  t1478 = extract<63:56>(v12331)
  t1479 = extract<55:48>(v12331)
  t1480 = extract<47:40>(v12331)
  t1481 = extract<39:32>(v12331)
  t1482 = extract<31:24>(v12331)
  t1483 = extract<23:16>(v12331)
  t1484 = extract<15:8>(v12331)
  t1485 = extract<63:56>(v12475)
  t1486 = extract<55:48>(v12475)
  t1487 = extract<47:40>(v12475)
  t1488 = extract<39:32>(v12475)
  t1489 = extract<31:24>(v12475)
  t1490 = extract<23:16>(v12475)
  t1491 = extract<15:8>(v12475)
  t1492 = extract<63:56>(v12566)
  t1493 = extract<55:48>(v12566)
  t1494 = extract<47:40>(v12566)
  t1495 = extract<39:32>(v12566)
  t1496 = extract<31:24>(v12566)
  t1497 = extract<23:16>(v12566)
  t1498 = extract<15:8>(v12566)
  t1499 = extract<63:56>(v12723)
  t1500 = extract<55:48>(v12723)
  t1501 = extract<47:40>(v12723)
  t1502 = extract<39:32>(v12723)
  t1503 = extract<31:24>(v12723)
  t1504 = extract<23:16>(v12723)
  t1505 = extract<15:8>(v12723)
  t1506 = extract<63:56>(v12923)
  t1507 = extract<55:48>(v12923)
  t1508 = extract<47:40>(v12923)
  t1509 = extract<39:32>(v12923)
  t1510 = extract<31:24>(v12923)
  t1511 = extract<23:16>(v12923)
  t1512 = extract<15:8>(v12923)
  t1513 = extract<63:56>(v13008)
  t1514 = extract<55:48>(v13008)
  t1515 = extract<47:40>(v13008)
  t1516 = extract<39:32>(v13008)
  t1517 = extract<31:24>(v13008)
  t1518 = extract<23:16>(v13008)
  t1519 = extract<15:8>(v13008)
  t1520 = extract<63:56>(v13052)
  t1521 = extract<55:48>(v13052)
  t1522 = extract<47:40>(v13052)
  t1523 = extract<39:32>(v13052)
  t1524 = extract<31:24>(v13052)
  t1525 = extract<23:16>(v13052)
  t1526 = extract<15:8>(v13052)
  t1527 = extract<7:0>(v13305)
  t1528 = (0x2 * extract<7:0>(v13305))
  t1529 = (0x3 * extract<7:0>(v13305))
  t1530 = (0x4 * extract<7:0>(v13305))
  t1531 = (0x5 * extract<7:0>(v13305))
  t1532 = (0x6 * extract<7:0>(v13305))
  t1533 = (0x7 * extract<7:0>(v13305))
  t1534 = (0x8 * extract<7:0>(v13305))
  t1535 = (0x9 * extract<7:0>(v13305))
  t1536 = (0xa * extract<7:0>(v13305))
  t1537 = (0xb * extract<7:0>(v13305))
  t1538 = (0xc * extract<7:0>(v13305))
  t1539 = (0xd * extract<7:0>(v13305))
  t1540 = (0xe * extract<7:0>(v13305))
  t1541 = (0xf * extract<7:0>(v13305))
  t1542 = (0x10 * extract<7:0>(v13305))
  t1543 = (0x11 * extract<7:0>(v13305))
  t1544 = (0x12 * extract<7:0>(v13305))
  t1545 = (0x13 * extract<7:0>(v13305))
  t1546 = (0x14 * extract<7:0>(v13305))
  t1547 = (0x15 * extract<7:0>(v13305))
  t1548 = (0x16 * extract<7:0>(v13305))
  t1549 = (0x17 * extract<7:0>(v13305))
  t1550 = (0x18 * extract<7:0>(v13305))
  t1551 = (0x19 * extract<7:0>(v13305))
  t1552 = (0x1a * extract<7:0>(v13305))
  t1553 = (0x1b * extract<7:0>(v13305))
  t1554 = (0x1c * extract<7:0>(v13305))
  t1555 = (0x1d * extract<7:0>(v13305))
  t1556 = (0x1e * extract<7:0>(v13305))
  t1557 = (0x1f * extract<7:0>(v13305))
  t1558 = (0x20 * extract<7:0>(v13305))
  t1559 = (0x21 * extract<7:0>(v13305))
  t1560 = (0x22 * extract<7:0>(v13305))
  t1561 = (0x23 * extract<7:0>(v13305))
  t1562 = (0x24 * extract<7:0>(v13305))
  t1563 = (0x25 * extract<7:0>(v13305))
  t1564 = (0x26 * extract<7:0>(v13305))
  t1565 = (0x27 * extract<7:0>(v13305))
  t1566 = (0x28 * extract<7:0>(v13305))
  t1567 = (0x29 * extract<7:0>(v13305))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142097208: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cf862e: mov rbp, rsp
    rbp = v2770;

    // 0x141cf8638: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141cf863d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141cf8652: mov eax, edi
    rax = t1;

    // 0x141cf8654: and eax, r10d
    rax = t2;

    // 0x141cf8657: mov esi, eax
    rsi = t2;

    // 0x141cf8669: imul rax, rcx
    rax = t3;

    // 0x141cf866d: lea r8d, [rax + rdi]
    r8 = t4;

    // 0x141cf8671: and r8d, r10d
    r8 = t5;

    // 0x141cf8674: mov rdx, rdi
    rdx = v2792;

    // 0x141cf8677: mov r9, rdi
    r9 = v2792;

    // 0x141cf8681: shr rdx, 0x18
    rdx = t6;

    // 0x141cf8685: mov ecx, edx
    rcx = t7;

    // 0x141cf8687: mov rdi, rdx
    rdi = v2861;

    // 0x141cf8691: and ecx, r10d
    rcx = t8;

    // 0x141cf8694: mov ebx, ecx
    rbx = t8;

    // 0x141cf869c: mov rdx, rax
    rdx = v2831;

    // 0x141cf869f: shr rdx, 0x18
    rdx = t9;

    // 0x141cf86a8: seta cl
    rcx = t10;

    // 0x141cf86ab: add edx, ecx
    rdx = t11;

    // 0x141cf86ad: lea esi, [rdx + rdi]
    rsi = t12;

    // 0x141cf86b0: mov edi, esi
    rdi = t12;

    // 0x141cf86b2: and edi, r10d
    rdi = t13;

    // 0x141cf86b5: shl rsi, 0x18
    rsi = t14;

    // 0x141cf86b9: or r8, rsi
    r8 = t15;

    // 0x141cf86bc: mov rsi, r9
    rsi = v2848;

    // 0x141cf86bf: shr rsi, 0x30
    rsi = t16;

    // 0x141cf86ca: shr rax, 0x30
    rax = t17;

    // 0x141cf86ce: add eax, esi
    rax = t18;

    // 0x141cf86d4: seta sil
    rsi = t19;

    // 0x141cf86e0: sete dil
    rdi = t20;

    // 0x141cf86e4: and edi, ecx
    rdi = t21;

    // 0x141cf86e6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141cf86ee: or edi, esi
    rdi = t22;

    // 0x141cf86f0: add edi, eax
    rdi = t23;

    // 0x141cf86f2: shl rdi, 0x30
    rdi = t24;

    // 0x141cf8700: and r8, rax
    r8 = t25;

    // 0x141cf8703: or r8, rdi
    r8 = t26;

    // 0x141cf8748: sub rax, r8
    rax = t27;

    // 0x141cf874b: imul rax, rcx
    rax = v3145;

    // 0x141cf8759: imul r8, rcx
    r8 = t28;

    // 0x141cf8764: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141cf876c: add rcx, r8
    rcx = t29;

    // 0x141cf8776: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141cf878f: mov rsi, rdx
    rsi = v3195;

    // 0x141cf8792: and rsi, rdi
    rsi = t30;

    // 0x141cf8799: lea rcx, [rdx + 0x1c]
    rcx = t31;

    // 0x141cf879d: and rcx, rdi
    rcx = t32;

    // 0x141cf87a0: shr rdx, 0x24
    rdx = t33;

    // 0x141cf87ae: adc edx, 0
    rdx = t34;

    // 0x141cf87b1: shl rdx, 0x24
    rdx = t35;

    // 0x141cf87b5: or rdx, rcx
    rdx = t36;

    // 0x141cf87d5: mov r10, rsi
    r10 = v3303;

    // 0x141cf87df: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141cf87f8: imul rcx, r9
    rcx = t37;

    // 0x141cf8803: shr rcx, 0x3f
    rcx = t38;

    // 0x141cf880d: xor edi, ecx
    rdi = t39;

    // 0x141cf8819: imul r8, r9
    r8 = t40;

    // 0x141cf881d: add r8, r10
    r8 = v3376;

    // 0x141cf8820: mov r10, r8
    r10 = v3380;

    // 0x141cf8823: shr r10, 0x3f
    r10 = t41;

    // 0x141cf8829: xor bl, r10b
    rbx = t42;

    // 0x141cf8836: mov r14, r8
    r14 = v3380;

    // 0x141cf8839: xor r14, r11
    r14 = t43;

    // 0x141cf883c: imul r14, r11
    r14 = t44;

    // 0x141cf8840: mov rcx, r14
    rcx = v3417;

    // 0x141cf8843: shr rcx, 0x3c
    rcx = t45;

    // 0x141cf8847: mov r9, r14
    r9 = v3417;

    // 0x141cf884a: shr r9, 0x20
    r9 = t46;

    // 0x141cf884e: shr r9, cl
    r9 = t47;

    // 0x141cf8851: and bl, dil
    rbx = t48;

    // 0x141cf8854: xor bl, r10b
    rbx = t49;

    // 0x141cf8857: xor r9, r14
    r9 = t50;

    // 0x141cf885a: imul r9, r11
    r9 = t51;

    // 0x141cf8868: mov r14, r8
    r14 = v3380;

    // 0x141cf886b: xor r14, r10
    r14 = t52;

    // 0x141cf886e: imul r14, r10
    r14 = t53;

    // 0x141cf8872: mov rcx, r14
    rcx = v3482;

    // 0x141cf8875: shr rcx, 0x3c
    rcx = t54;

    // 0x141cf8879: mov r11, r14
    r11 = v3482;

    // 0x141cf887c: shr r11, 0x20
    r11 = t55;

    // 0x141cf8880: shr r11, cl
    r11 = t56;

    // 0x141cf8883: xor r11, r14
    r11 = t57;

    // 0x141cf8886: imul r11, r10
    r11 = t58;

    // 0x141cf888a: xor r11, r9
    r11 = t59;

    // 0x141cf8897: mov r15, r8
    r15 = v3380;

    // 0x141cf889a: xor r15, r14
    r15 = t60;

    // 0x141cf889d: imul r15, r14
    r15 = t61;

    // 0x141cf88a1: mov rcx, r15
    rcx = v3540;

    // 0x141cf88a4: shr rcx, 0x3c
    rcx = t62;

    // 0x141cf88a8: mov r10, r15
    r10 = v3540;

    // 0x141cf88ab: shr r10, 0x20
    r10 = t63;

    // 0x141cf88af: shr r10, cl
    r10 = t64;

    // 0x141cf88b2: mov r13, r12
    r13 = v2673;

    // 0x141cf88bf: xor r12, r11
    r12 = t65;

    // 0x141cf88c2: xor r10, r15
    r10 = t66;

    // 0x141cf88c5: imul r10, r14
    r10 = t67;

    // 0x141cf88c9: xor r10, r9
    r10 = t68;

    // 0x141cf88d6: xor r8, r11
    r8 = t69;

    // 0x141cf88d9: imul r8, r11
    r8 = t70;

    // 0x141cf88dd: mov rcx, r8
    rcx = v3607;

    // 0x141cf88e0: shr rcx, 0x3c
    rcx = t71;

    // 0x141cf88e4: mov r14, r8
    r14 = v3607;

    // 0x141cf88e7: shr r14, 0x20
    r14 = t72;

    // 0x141cf88eb: shr r14, cl
    r14 = t73;

    // 0x141cf88f8: xor r15, r10
    r15 = t74;

    // 0x141cf88fb: or r15, r12
    r15 = t75;

    // 0x141cf88fe: xor r14, r8
    r14 = t76;

    // 0x141cf8901: imul r14, r11
    r14 = t77;

    // 0x141cf8905: xor r14, r9
    r14 = t78;

    // 0x141cf8912: xor r8, r14
    r8 = t79;

    // 0x141cf891c: sub rcx, rdx
    rcx = t80;

    // 0x141cf891f: or r8, r15
    r8 = t81;

    // 0x141cf8922: not bl
    rbx = t82;

    // 0x141cf8924: setne r8b
    r8 = t83;

    // 0x141cf8928: and r8b, bl
    r8 = t84;

    // 0x141cf892b: xor sil, r8b
    rsi = t85;

    // 0x141cf892e: and sil, dil
    rsi = t86;

    // 0x141cf8931: xor sil, r8b
    rsi = t87;

    // 0x141cf8934: movzx esi, sil
    rsi = t88;

    // 0x141cf893c: imul rcx, rsi
    rcx = t89;

    // 0x141cf8957: mov r8, rdi
    r8 = v3764;

    // 0x141cf8968: sub rsi, rdx
    rsi = t90;

    // 0x141cf896b: add rdx, rcx
    rdx = t91;

    // 0x141cf8972: sub rsi, rcx
    rsi = t92;

    // 0x141cf897c: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141cf8987: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141cf8992: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141cf89a5: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x141cf89b3: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x141cf89c1: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x141cf89cf: mov rdi, qword ptr [r13 + 0xe8]
    rdi = v2051;

    // 0x141cf89dd: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x141cf89f9: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v3075;

    // 0x141cf8a18: imul rsi, rax
    rsi = v3808;

    // 0x141cf8a35: mov rcx, rax
    rcx = v4000;

    // 0x141cf8b19: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3789;

    // 0x141cf8b20: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3195;

    // 0x141cf8b27: add rax, 0x20
    rax = t93;

    // 0x141cf8b35: and rax, rcx
    rax = t94;

    // 0x141cf8b3c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3239;

    // 0x141cf8b43: adc edx, 0
    rdx = t95;

    // 0x141cf8b46: shl rdx, 0x24
    rdx = t96;

    // 0x141cf8b4a: or rdx, rax
    rdx = t97;

    // 0x141cf8b54: sub rax, rdx
    rax = t98;

    // 0x141cf8b57: imul rax, qword ptr [rbp - 0x70]
    rax = t99;

    // 0x141cf8b63: sub rcx, rdx
    rcx = t100;

    // 0x141cf8b66: add rdx, rax
    rdx = t101;

    // 0x141cf8b70: sub rcx, rax
    rcx = t102;

    // 0x141cf8b73: imul rcx, qword ptr [rbp - 0x60]
    rcx = v4496;

    // 0x141cf8b84: mov r13, qword ptr [rbp - 0x80]
    r13 = v3866;

    // 0x141cf8c5e: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3959;

    // 0x141cf8c7c: mov r8, rax
    r8 = v4884;

    // 0x141cf8c7f: mov r11, rax
    r11 = v4884;

    // 0x141cf8c8b: mov rdx, r13
    rdx = v4523;

    // 0x141cf8cc1: mov r8, r11
    r8 = v4926;

    // 0x141cf8ccc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3040;

    // 0x141cf8d3f: mov rdx, r14
    rdx = v5218;

    // 0x141cf8d49: mov rcx, rdx
    rcx = v5236;

    // 0x141cf8d50: mov rsi, rdx
    rsi = v5236;

    // 0x141cf8d5d: mov r8, rsi
    r8 = v5265;

    // 0x141cf8d6a: mov rsi, r14
    rsi = v5218;

    // 0x141cf8d74: mov rcx, rsi
    rcx = v5285;

    // 0x141cf8d7b: mov rdi, rsi
    rdi = v5285;

    // 0x141cf8db6: mov rsi, r14
    rsi = v5218;

    // 0x141cf8dc0: mov rcx, rsi
    rcx = v5376;

    // 0x141cf8dc7: mov rdi, rsi
    rdi = v5376;

    // 0x141cf8e0d: mov rsi, r14
    rsi = v5218;

    // 0x141cf8e17: mov rcx, rsi
    rcx = v5490;

    // 0x141cf8e1e: mov rdi, rsi
    rdi = v5490;

    // 0x141cf8e66: mov r8, r14
    r8 = v5218;

    // 0x141cf8e70: mov rsi, r14
    rsi = v5218;

    // 0x141cf8e7a: mov rcx, rsi
    rcx = v5613;

    // 0x141cf8e81: mov rdx, rsi
    rdx = v5613;

    // 0x141cf8e9c: mov rcx, r8
    rcx = v5651;

    // 0x141cf8ea3: mov r9, r8
    r9 = v5651;

    // 0x141cf8ee9: imul rax, qword ptr [rbp - 0x1a0]
    rax = t103;

    // 0x141cf8ef6: mov edx, eax
    rdx = t104;

    // 0x141cf8ef8: and edx, ecx
    rdx = t105;

    // 0x141cf8efa: mov ebx, edx
    rbx = t105;

    // 0x141cf8efc: mov r14d, eax
    r14 = t106;

    // 0x141cf8eff: mov r10, rax
    r10 = v5741;

    // 0x141cf8f0e: and r14d, eax
    r14 = t107;

    // 0x141cf8f2c: imul edi, r14d
    rdi = t108;

    // 0x141cf8f3e: imul ecx, r14d
    rcx = t109;

    // 0x141cf8f46: mov esi, ecx
    rsi = t109;

    // 0x141cf8f48: shl esi, 0xc
    rsi = t110;

    // 0x141cf8f4b: shr ebx, 0xc
    rbx = t111;

    // 0x141cf8f53: imul r13d, ebx
    r13 = t112;

    // 0x141cf8f57: mov ecx, r13d
    rcx = t112;

    // 0x141cf8f5a: shl ecx, 0xc
    rcx = t113;

    // 0x141cf8f5d: add ecx, edi
    rcx = t114;

    // 0x141cf8f5f: mov r15d, ecx
    r15 = t114;

    // 0x141cf8f62: add ecx, esi
    rcx = t115;

    // 0x141cf8f6a: and r15d, r9d
    r15 = t116;

    // 0x141cf8f6d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2792;

    // 0x141cf8f74: lea eax, [rcx + rsi]
    rax = t117;

    // 0x141cf8f77: and eax, r9d
    rax = t118;

    // 0x141cf8f81: lea eax, [rsi + rcx]
    rax = t119;

    // 0x141cf8f84: add eax, 8
    rax = t120;

    // 0x141cf8f87: and eax, r9d
    rax = t121;

    // 0x141cf8f8e: mov r9, r10
    r9 = v5763;

    // 0x141cf8f91: shr r9, 0x18
    r9 = t122;

    // 0x141cf8f95: mov r10d, r9d
    r10 = t123;

    // 0x141cf8f9d: and r10d, esi
    r10 = t124;

    // 0x141cf8fa0: and r9d, r11d
    r9 = t125;

    // 0x141cf8faa: imul eax, r9d
    rax = t126;

    // 0x141cf8fbc: mov r12, qword ptr [rbp - 0x188]
    r12 = v2861;

    // 0x141cf8fc3: add r12d, eax
    r12 = t127;

    // 0x141cf8fde: mov r8d, r14d
    r8 = t107;

    // 0x141cf8fe5: imul eax, r14d
    rax = t128;

    // 0x141cf8ff9: imul eax, ebx
    rax = t129;

    // 0x141cf9009: imul edx, r8d
    rdx = t130;

    // 0x141cf9010: mov r11d, edx
    r11 = t130;

    // 0x141cf9013: shl r11d, 0xc
    r11 = t131;

    // 0x141cf9021: imul r8d, r9d
    r8 = t132;

    // 0x141cf902c: mov edx, r8d
    rdx = t132;

    // 0x141cf902f: shl edx, 0xc
    rdx = t133;

    // 0x141cf9039: imul esi, ebx
    rsi = t134;

    // 0x141cf903f: mov r14d, esi
    r14 = t134;

    // 0x141cf9042: shl r14d, 0xc
    r14 = t135;

    // 0x141cf9046: mov r8, qword ptr [rbp - 0x38]
    r8 = v5850;

    // 0x141cf904a: shr r8d, 0xc
    r8 = t136;

    // 0x141cf9052: shr r10d, 0xc
    r10 = t137;

    // 0x141cf905a: imul edi, r10d
    rdi = t138;

    // 0x141cf9061: mov eax, edi
    rax = t138;

    // 0x141cf9063: shl eax, 0xc
    rax = t139;

    // 0x141cf9066: mov rdi, rax
    rdi = v6314;

    // 0x141cf9070: shr r13d, 0xc
    r13 = t140;

    // 0x141cf907d: seta al
    rax = t141;

    // 0x141cf9080: mov esi, eax
    rsi = t142;

    // 0x141cf9087: and ecx, eax
    rcx = t143;

    // 0x141cf908e: seta al
    rax = t144;

    // 0x141cf9091: mov r10d, eax
    r10 = t145;

    // 0x141cf9096: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v5938;

    // 0x141cf90a3: seta al
    rax = t146;

    // 0x141cf90a6: mov rcx, r12
    rcx = v6058;

    // 0x141cf90a9: mov r12, qword ptr [rbp - 0xf0]
    r12 = v6144;

    // 0x141cf90b0: add ecx, r12d
    rcx = t147;

    // 0x141cf90b3: mov ebx, dword ptr [rbp - 0xe8]
    rbx = t128;

    // 0x141cf90b9: add ecx, ebx
    rcx = t148;

    // 0x141cf90bb: lea r15d, [rdx + r8]
    r15 = t149;

    // 0x141cf90bf: add ecx, r15d
    rcx = t150;

    // 0x141cf90c2: add edi, r13d
    rdi = t151;

    // 0x141cf90c5: add edi, r11d
    rdi = t152;

    // 0x141cf90c8: add ecx, edi
    rcx = t153;

    // 0x141cf90ca: add ecx, r14d
    rcx = t154;

    // 0x141cf90cd: mov r11d, esi
    r11 = t142;

    // 0x141cf90d6: add ecx, esi
    rcx = t155;

    // 0x141cf90d8: mov edx, r10d
    rdx = t145;

    // 0x141cf90e2: add ecx, r10d
    rcx = t156;

    // 0x141cf90e5: add ecx, eax
    rcx = t157;

    // 0x141cf90e7: mov r10d, ecx
    r10 = t157;

    // 0x141cf90ea: mov rsi, rcx
    rsi = v6520;

    // 0x141cf90f9: and r10d, ecx
    r10 = t158;

    // 0x141cf90fe: mov r9, qword ptr [rbp - 8]
    r9 = v5969;

    // 0x141cf9106: setb cl
    rcx = t159;

    // 0x141cf9109: add esi, ecx
    rsi = t160;

    // 0x141cf910b: mov r8, rsi
    r8 = v6573;

    // 0x141cf910e: shl r8, 0x18
    r8 = t161;

    // 0x141cf9112: or r9, r8
    r9 = t162;

    // 0x141cf9123: seta r8b
    r8 = t163;

    // 0x141cf9127: mov r9, qword ptr [rbp - 0x88]
    r9 = v6029;

    // 0x141cf912e: lea r10d, [r12 + r9]
    r10 = t164;

    // 0x141cf9132: add r10d, ebx
    r10 = t165;

    // 0x141cf9135: add r10d, r15d
    r10 = t166;

    // 0x141cf9138: add r10d, edi
    r10 = t167;

    // 0x141cf913b: add r10d, r14d
    r10 = t168;

    // 0x141cf913e: add r10d, r11d
    r10 = t169;

    // 0x141cf9141: add r10d, edx
    r10 = t170;

    // 0x141cf9144: mov edx, r10d
    rdx = t170;

    // 0x141cf914c: and edx, edi
    rdx = t171;

    // 0x141cf9154: add r10d, eax
    r10 = t172;

    // 0x141cf9161: sete r12b
    r12 = t173;

    // 0x141cf9165: and r12d, eax
    r12 = t174;

    // 0x141cf9168: or r12d, r8d
    r12 = t175;

    // 0x141cf916b: add r12d, dword ptr [rbp - 0xa8]
    r12 = t176;

    // 0x141cf917a: sete al
    rax = t177;

    // 0x141cf917d: and eax, ecx
    rax = t178;

    // 0x141cf9186: mov r9, qword ptr [rbp - 0x180]
    r9 = v5741;

    // 0x141cf918d: mov rcx, r9
    rcx = v6788;

    // 0x141cf9190: shr rcx, 0x30
    rcx = t179;

    // 0x141cf9194: mov edx, ecx
    rdx = t180;

    // 0x141cf919b: and edx, eax
    rdx = t181;

    // 0x141cf91a4: imul eax, edx
    rax = t182;

    // 0x141cf91ba: mov r11d, dword ptr [rbp - 0x80]
    r11 = t137;

    // 0x141cf91be: imul ebx, r11d
    rbx = t183;

    // 0x141cf91c2: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6010;

    // 0x141cf91cc: imul edi, r8d
    rdi = t184;

    // 0x141cf91d8: mov edi, dword ptr [rbp - 0x78]
    rdi = t111;

    // 0x141cf91db: imul eax, edi
    rax = t185;

    // 0x141cf91f3: imul r10d, edx
    r10 = t186;

    // 0x141cf91ff: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6066;

    // 0x141cf9203: imul edx, r11d
    rdx = t187;

    // 0x141cf920b: mov r11, qword ptr [rbp - 0x108]
    r11 = v5731;

    // 0x141cf9220: imul edx, dword ptr [rbp - 0x1c]
    rdx = t188;

    // 0x141cf9224: shr ecx, 0xc
    rcx = t189;

    // 0x141cf922e: imul r15d, ecx
    r15 = t190;

    // 0x141cf9236: imul esi, r8d
    rsi = t191;

    // 0x141cf9243: imul eax, r9d
    rax = t192;

    // 0x141cf9247: imul r11d, edi
    r11 = t193;

    // 0x141cf924b: mov r8, r11
    r8 = v7041;

    // 0x141cf924e: mov rdi, qword ptr [rbp - 0x208]
    rdi = v6314;

    // 0x141cf9255: mov r9, qword ptr [rbp - 0x88]
    r9 = v6029;

    // 0x141cf925c: add edi, r9d
    rdi = t194;

    // 0x141cf925f: mov ecx, edi
    rcx = t194;

    // 0x141cf9267: and ecx, r11d
    rcx = t195;

    // 0x141cf926f: seta sil
    rsi = t196;

    // 0x141cf9279: add edi, dword ptr [rbp - 0x218]
    rdi = t197;

    // 0x141cf927f: mov r15d, dword ptr [rbp - 0xe8]
    r15 = t128;

    // 0x141cf9286: add r14d, r15d
    r14 = t198;

    // 0x141cf9289: mov r10d, r14d
    r10 = t198;

    // 0x141cf928c: and r10d, r11d
    r10 = t199;

    // 0x141cf928f: mov rsi, qword ptr [rbp - 0x210]
    rsi = v6188;

    // 0x141cf9296: lea r9d, [r14 + rsi]
    r9 = t200;

    // 0x141cf929a: and r9d, r11d
    r9 = t201;

    // 0x141cf929d: and edi, r11d
    rdi = t202;

    // 0x141cf92a5: seta r11b
    r11 = t203;

    // 0x141cf92a9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6266;

    // 0x141cf92ad: add ecx, dword ptr [rbp - 0xf0]
    rcx = t204;

    // 0x141cf92b3: add ecx, r14d
    rcx = t205;

    // 0x141cf92b6: add r13d, esi
    r13 = t206;

    // 0x141cf92b9: add r13d, ecx
    r13 = t207;

    // 0x141cf92bc: add r13d, dword ptr [rbp - 0x1c8]
    r13 = t208;

    // 0x141cf92c3: add r13d, dword ptr [rbp - 0x1c4]
    r13 = t209;

    // 0x141cf92cf: and r13d, ecx
    r13 = t210;

    // 0x141cf92d8: seta r14b
    r14 = t211;

    // 0x141cf92dc: mov ecx, dword ptr [rbp - 0x28]
    rcx = t190;

    // 0x141cf92df: add ecx, dword ptr [rbp - 0x10]
    rcx = t212;

    // 0x141cf92e2: add ecx, dword ptr [rbp - 0x30]
    rcx = t213;

    // 0x141cf92e5: add eax, dword ptr [rbp - 0x48]
    rax = t214;

    // 0x141cf92e8: add eax, r8d
    rax = t215;

    // 0x141cf92eb: add eax, ecx
    rax = t216;

    // 0x141cf92ed: add ebx, dword ptr [rbp - 0x1c0]
    rbx = t217;

    // 0x141cf92f3: add ebx, dword ptr [rbp - 0x40]
    rbx = t218;

    // 0x141cf92f6: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t219;

    // 0x141cf92fc: add ecx, dword ptr [rbp - 0x1bc]
    rcx = t220;

    // 0x141cf9302: add ecx, ebx
    rcx = t221;

    // 0x141cf9304: mov r8d, dword ptr [rbp - 0x14]
    r8 = t222;

    // 0x141cf9308: add r8d, dword ptr [rbp - 0x58]
    r8 = t223;

    // 0x141cf930c: add r8d, ecx
    r8 = t224;

    // 0x141cf930f: add edx, dword ptr [rbp - 0x50]
    rdx = t225;

    // 0x141cf9312: add edx, r8d
    rdx = t226;

    // 0x141cf9315: shl eax, 0xc
    rax = t227;

    // 0x141cf931b: adc edx, dword ptr [rbp - 0x88]
    rdx = t228;

    // 0x141cf9324: adc r11d, edx
    r11 = t229;

    // 0x141cf9327: add r11d, eax
    r11 = t230;

    // 0x141cf9330: adc r11d, r14d
    r11 = t231;

    // 0x141cf9333: add r11d, r12d
    r11 = t232;

    // 0x141cf933d: mov rax, qword ptr [rbp - 0x100]
    rax = v6770;

    // 0x141cf9344: add eax, r11d
    rax = t233;

    // 0x141cf9347: shl rax, 0x30
    rax = t234;

    // 0x141cf934b: mov rcx, rax
    rcx = v7471;

    // 0x141cf9358: mov rbx, qword ptr [rbp - 8]
    rbx = v6590;

    // 0x141cf935c: and rbx, rax
    rbx = t235;

    // 0x141cf9366: sub rbx, rdx
    rbx = t236;

    // 0x141cf9369: add rbx, rcx
    rbx = t237;

    // 0x141cf9376: mov r10, qword ptr [rbp - 0x90]
    r10 = v3040;

    // 0x141cf9380: mov rax, rdx
    rax = v7491;

    // 0x141cf9383: mov rdi, rdx
    rdi = v7491;

    // 0x141cf9386: mov r11, qword ptr [rbp - 0x128]
    r11 = v3892;

    // 0x141cf9390: mov rdx, rax
    rdx = v7526;

    // 0x141cf93a3: mov rdx, r11
    rdx = v7524;

    // 0x141cf93ac: mov r8, qword ptr [rbp - 0x70]
    r8 = v3730;

    // 0x141cf93b0: imul rsi, r8
    rsi = t238;

    // 0x141cf93b4: add rdx, rsi
    rdx = t239;

    // 0x141cf93bf: sub rdx, rbx
    rdx = v7578;

    // 0x141cf93cc: add rcx, rdx
    rcx = t240;

    // 0x141cf93d6: mov r15, r9
    r15 = v7608;

    // 0x141cf93e0: sub r15, rbx
    r15 = v7612;

    // 0x141cf93e3: lea rsi, [rbx + rdi]
    rsi = v7522;

    // 0x141cf93e7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3119;

    // 0x141cf93ee: imul rcx, rdi
    rcx = v7600;

    // 0x141cf93f2: add rsi, rcx
    rsi = t241;

    // 0x141cf93f9: sub r15, rcx
    r15 = t242;

    // 0x141cf9406: mov rsi, r10
    rsi = v7511;

    // 0x141cf941c: mov rax, r11
    rax = v7524;

    // 0x141cf9422: mov r10, r9
    r10 = v7608;

    // 0x141cf9428: mov r9, rax
    r9 = v7705;

    // 0x141cf9438: imul rdx, r8
    rdx = t243;

    // 0x141cf943c: add rax, rdx
    rax = t244;

    // 0x141cf944c: mov r13, rsi
    r13 = v7676;

    // 0x141cf9452: imul rax, rdi
    rax = v7739;

    // 0x141cf9456: add r10, rax
    r10 = t245;

    // 0x141cf945d: sub rcx, rax
    rcx = t246;

    // 0x141cf946a: add rax, rcx
    rax = t247;

    // 0x141cf946d: mov r14, rax
    r14 = v7799;

    // 0x141cf9475: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3931;

    // 0x141cf947c: mov r8, rdx
    r8 = v7811;

    // 0x141cf9482: mov r9, rdx
    r9 = v7811;

    // 0x141cf9485: mov rsi, rdx
    rsi = v7811;

    // 0x141cf9496: mov rdx, rdi
    rdx = v7840;

    // 0x141cf94a4: add rdx, r11
    rdx = v7853;

    // 0x141cf94ae: mov rax, r12
    rax = v7865;

    // 0x141cf94b5: add rax, rdx
    rax = v7857;

    // 0x141cf94c5: add rbx, rbx
    rbx = v7888;

    // 0x141cf94d2: add rcx, rax
    rcx = v7903;

    // 0x141cf94d9: mov r10, rcx
    r10 = v7905;

    // 0x141cf94dc: sub rcx, rbx
    rcx = v7905;

    // 0x141cf94ed: add r9, r8
    r9 = v7934;

    // 0x141cf94f4: mov r8, rsi
    r8 = v7824;

    // 0x141cf9502: add r8, r12
    r8 = v7950;

    // 0x141cf9505: add r8, r9
    r8 = v7942;

    // 0x141cf950c: add rdi, r8
    rdi = v7978;

    // 0x141cf950f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3764;

    // 0x141cf9516: imul r15, r8
    r15 = v7666;

    // 0x141cf951a: imul r14, r8
    r14 = v7807;

    // 0x141cf9522: mov r14, r8
    r14 = v8001;

    // 0x141cf9532: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v3905;

    // 0x141cf9539: mov r9, rbx
    r9 = v8033;

    // 0x141cf953f: mov r13, r9
    r13 = v8037;

    // 0x141cf9566: mov rsi, r9
    rsi = v8067;

    // 0x141cf95bc: mov rax, rsi
    rax = v8231;

    // 0x141cf95c6: mov rcx, r13
    rcx = v8045;

    // 0x141cf95ec: imul rdx, r14
    rdx = v8289;

    // 0x141cf95f3: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3195;

    // 0x141cf95fa: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3335;

    // 0x141cf9601: add rcx, rdi
    rcx = t248;

    // 0x141cf960e: and rcx, rdx
    rcx = t249;

    // 0x141cf9611: shr rdi, 0x24
    rdi = t250;

    // 0x141cf9619: adc edi, dword ptr [rbp - 0xd8]
    rdi = t251;

    // 0x141cf961f: shl rdi, 0x24
    rdi = t252;

    // 0x141cf962a: sub rcx, rax
    rcx = t253;

    // 0x141cf962d: add rcx, rdi
    rcx = t254;

    // 0x141cf9630: mov r12, qword ptr [rbp - 0x70]
    r12 = v3730;

    // 0x141cf9634: imul rcx, r12
    rcx = t255;

    // 0x141cf9638: add rax, rcx
    rax = t256;

    // 0x141cf963f: mov rax, qword ptr [rbp - 8]
    rax = v7612;

    // 0x141cf9643: sub rax, rcx
    rax = t257;

    // 0x141cf9646: imul rax, qword ptr [rbp - 0x60]
    rax = v8406;

    // 0x141cf964f: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4017;

    // 0x141cf9678: add rdi, rdx
    rdi = v8442;

    // 0x141cf967b: mov rcx, rdi
    rcx = v8459;

    // 0x141cf96dd: mov rax, qword ptr [rbp - 0x138]
    rax = v4477;

    // 0x141cf96e4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4504;

    // 0x141cf96fe: mov rax, qword ptr [rbp - 0x110]
    rax = v5218;

    // 0x141cf970c: mov rcx, rax
    rcx = v8672;

    // 0x141cf9713: mov rdi, rax
    rdi = v8672;

    // 0x141cf971d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7647;

    // 0x141cf9729: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7770;

    // 0x141cf972d: mov r8, qword ptr [rbp - 0x40]
    r8 = v8007;

    // 0x141cf973c: mov r8, rdi
    r8 = v8738;

    // 0x141cf9749: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3879;

    // 0x141cf9750: mov rsi, rdi
    rsi = v8746;

    // 0x141cf9753: xor rsi, rdx
    rsi = t258;

    // 0x141cf9756: imul rsi, rdx
    rsi = t259;

    // 0x141cf975a: mov rcx, rsi
    rcx = v8757;

    // 0x141cf975d: shr rcx, 0x3c
    rcx = t260;

    // 0x141cf9761: mov rax, rsi
    rax = v8757;

    // 0x141cf9764: shr rax, 0x20
    rax = t261;

    // 0x141cf9768: shr rax, cl
    rax = t262;

    // 0x141cf9772: mov r9, r8
    r9 = v8786;

    // 0x141cf977c: xor rax, rsi
    rax = t263;

    // 0x141cf977f: imul rax, rdx
    rax = t264;

    // 0x141cf978d: mov rsi, rdi
    rsi = v8746;

    // 0x141cf9790: mov r8, rdi
    r8 = v8746;

    // 0x141cf9793: xor rsi, rdx
    rsi = t265;

    // 0x141cf9796: imul rsi, rdx
    rsi = t266;

    // 0x141cf979a: mov rcx, rsi
    rcx = v8830;

    // 0x141cf979d: shr rcx, 0x3c
    rcx = t267;

    // 0x141cf97a1: mov rdi, rsi
    rdi = v8830;

    // 0x141cf97a4: shr rdi, 0x20
    rdi = t268;

    // 0x141cf97a8: shr rdi, cl
    rdi = t269;

    // 0x141cf97ab: xor rdi, rsi
    rdi = t270;

    // 0x141cf97ae: imul rdi, rdx
    rdi = t271;

    // 0x141cf97b2: xor rdi, rax
    rdi = t272;

    // 0x141cf97bf: xor rdx, rdi
    rdx = t273;

    // 0x141cf97cc: mov rdi, r8
    rdi = v8821;

    // 0x141cf97cf: mov r10, r8
    r10 = v8821;

    // 0x141cf97d2: xor rdi, rsi
    rdi = t274;

    // 0x141cf97d5: imul rdi, rsi
    rdi = t275;

    // 0x141cf97d9: mov rcx, rdi
    rcx = v8899;

    // 0x141cf97dc: shr rcx, 0x3c
    rcx = t276;

    // 0x141cf97e0: mov r8, rdi
    r8 = v8899;

    // 0x141cf97e3: shr r8, 0x20
    r8 = t277;

    // 0x141cf97e7: shr r8, cl
    r8 = t278;

    // 0x141cf97ea: xor r8, rdi
    r8 = t279;

    // 0x141cf97ed: imul r8, rsi
    r8 = t280;

    // 0x141cf97f1: xor r8, rax
    r8 = t281;

    // 0x141cf97fe: xor rcx, r8
    rcx = t282;

    // 0x141cf9818: or rcx, rdx
    rcx = t283;

    // 0x141cf981b: sete dil
    rdi = t284;

    // 0x141cf9829: mov r8, r10
    r8 = v8890;

    // 0x141cf982c: xor r8, rdx
    r8 = t285;

    // 0x141cf982f: imul r8, rdx
    r8 = t286;

    // 0x141cf9833: mov rcx, r8
    rcx = v8996;

    // 0x141cf9836: shr rcx, 0x3c
    rcx = t287;

    // 0x141cf983a: mov r9, r8
    r9 = v8996;

    // 0x141cf983d: shr r9, 0x20
    r9 = t288;

    // 0x141cf9841: shr r9, cl
    r9 = t289;

    // 0x141cf9844: xor r9, r8
    r9 = t290;

    // 0x141cf9847: imul r9, rdx
    r9 = t291;

    // 0x141cf984b: xor r9, rax
    r9 = t292;

    // 0x141cf9860: sete cl
    rcx = t293;

    // 0x141cf9863: and ecx, edi
    rcx = t294;

    // 0x141cf9865: mov r9, rcx
    r9 = v9058;

    // 0x141cf9879: mov rdi, r10
    rdi = v8890;

    // 0x141cf987c: xor rdi, rdx
    rdi = t295;

    // 0x141cf987f: imul rdi, rdx
    rdi = t296;

    // 0x141cf9883: mov rcx, rdi
    rcx = v9089;

    // 0x141cf9886: shr rcx, 0x3c
    rcx = t297;

    // 0x141cf988a: mov r8, rdi
    r8 = v9089;

    // 0x141cf988d: shr r8, 0x20
    r8 = t298;

    // 0x141cf9891: shr r8, cl
    r8 = t299;

    // 0x141cf9894: xor r8, rdi
    r8 = t300;

    // 0x141cf9897: imul r8, rdx
    r8 = t301;

    // 0x141cf989b: xor r8, rax
    r8 = t302;

    // 0x141cf98a5: mov rax, r8
    rax = v9129;

    // 0x141cf98a8: sub rax, rsi
    rax = v9147;

    // 0x141cf98b5: add rbx, rax
    rbx = t303;

    // 0x141cf98b8: imul rbx, r9
    rbx = t304;

    // 0x141cf98bc: add rbx, rsi
    rbx = v9167;

    // 0x141cf98c9: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4004;

    // 0x141cf98d0: mov rax, rdi
    rax = v9181;

    // 0x141cf98d3: xor rax, rsi
    rax = v9179;

    // 0x141cf98da: mov rcx, rax
    rcx = v9192;

    // 0x141cf98e1: mov r11, rax
    r11 = v9192;

    // 0x141cf98f5: mov r8, rdi
    r8 = v9181;

    // 0x141cf98f8: xor r8, rdx
    r8 = v9221;

    // 0x141cf98ff: mov rcx, r8
    rcx = v9232;

    // 0x141cf9906: mov r9, r8
    r9 = v9232;

    // 0x141cf992e: mov r8, rax
    r8 = v9292;

    // 0x141cf993f: mov rdx, rdi
    rdx = v9181;

    // 0x141cf9942: xor rdx, rax
    rdx = v9312;

    // 0x141cf9949: mov rcx, rdx
    rcx = v9323;

    // 0x141cf9950: mov rsi, rdx
    rsi = v9323;

    // 0x141cf9971: mov rdx, rax
    rdx = v9372;

    // 0x141cf9978: mov rax, qword ptr [rbp - 0x90]
    rax = v3040;

    // 0x141cf9989: mov rax, qword ptr [rbp - 0xc0]
    rax = v3119;

    // 0x141cf99a0: sub r10, rbx
    r10 = t305;

    // 0x141cf99a3: imul r10, rcx
    r10 = v9431;

    // 0x141cf99a7: mov rcx, r12
    rcx = v8379;

    // 0x141cf99aa: and cl, al
    rcx = t306;

    // 0x141cf99ac: mov rsi, rax
    rsi = v9409;

    // 0x141cf99af: movzx eax, cl
    rax = t307;

    // 0x141cf99b6: lea r14, [rbx + r10]
    r14 = t308;

    // 0x141cf99c4: sub r12, r14
    r12 = t309;

    // 0x141cf99cb: imul r12, rax
    r12 = t310;

    // 0x141cf99cf: mov rax, r8
    rax = v9299;

    // 0x141cf99e3: mov rdx, rdi
    rdx = v9181;

    // 0x141cf99e6: xor rdx, rax
    rdx = v9507;

    // 0x141cf99ed: mov rcx, rdx
    rcx = v9518;

    // 0x141cf99f4: mov r15, rdx
    r15 = v9518;

    // 0x141cf99fe: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8385;

    // 0x141cf9a02: mov r8, qword ptr [rbp - 8]
    r8 = v8414;

    // 0x141cf9a2d: mov rsi, rax
    rsi = v9607;

    // 0x141cf9a3a: mov rdx, rdi
    rdx = v9181;

    // 0x141cf9a3d: xor rdx, rax
    rdx = v9611;

    // 0x141cf9a44: mov rcx, rdx
    rcx = v9622;

    // 0x141cf9a4b: mov rdi, rdx
    rdi = v9622;

    // 0x141cf9a70: mov rax, rdi
    rax = v9682;

    // 0x141cf9a73: sub rax, rbx
    rax = t311;

    // 0x141cf9a76: sub rax, r10
    rax = t312;

    // 0x141cf9a79: sub rax, r12
    rax = t313;

    // 0x141cf9a86: add r11, rax
    r11 = t314;

    // 0x141cf9a8d: lea r15, [r12 + r11]
    r15 = v9492;

    // 0x141cf9a9b: sub r9, r15
    r9 = t315;

    // 0x141cf9a9e: sub r9, r14
    r9 = t316;

    // 0x141cf9aab: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3931;

    // 0x141cf9ab2: mov rax, rsi
    rax = v9762;

    // 0x141cf9ab5: xor rax, r8
    rax = v9760;

    // 0x141cf9abc: mov rcx, rax
    rcx = v9773;

    // 0x141cf9ac3: mov r13, rax
    r13 = v9773;

    // 0x141cf9ad7: mov r14, rsi
    r14 = v9762;

    // 0x141cf9ada: xor r14, rdi
    r14 = v9802;

    // 0x141cf9ae1: mov rcx, r14
    rcx = v9813;

    // 0x141cf9ae8: mov rdx, r14
    rdx = v9813;

    // 0x141cf9b1a: mov rdi, rsi
    rdi = v9762;

    // 0x141cf9b1d: mov r13, rsi
    r13 = v9762;

    // 0x141cf9b20: xor rdi, r8
    rdi = v9880;

    // 0x141cf9b27: mov rcx, rdi
    rcx = v9893;

    // 0x141cf9b2e: mov r14, rdi
    r14 = v9893;

    // 0x141cf9b4f: mov r8, qword ptr [rbp - 0x90]
    r8 = v3040;

    // 0x141cf9b59: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3764;

    // 0x141cf9b6b: imul r9, rsi
    r9 = v9752;

    // 0x141cf9b82: mov rdi, r13
    rdi = v9884;

    // 0x141cf9b85: xor rdi, rsi
    rdi = v9995;

    // 0x141cf9b8c: mov rcx, rdi
    rcx = v10006;

    // 0x141cf9b93: mov r14, rdi
    r14 = v10006;

    // 0x141cf9bc1: mov r14, rcx
    r14 = v10069;

    // 0x141cf9bce: xor r13, rax
    r13 = v10078;

    // 0x141cf9bd5: mov rcx, r13
    rcx = v10087;

    // 0x141cf9bdc: mov rdi, r13
    rdi = v10087;

    // 0x141cf9bf7: mov rax, rdi
    rax = v10127;

    // 0x141cf9bfa: sub rax, rbx
    rax = t317;

    // 0x141cf9bfd: sub rax, r10
    rax = t318;

    // 0x141cf9c00: sub rax, r12
    rax = t319;

    // 0x141cf9c03: sub rax, r11
    rax = v10163;

    // 0x141cf9c06: sub rax, r9
    rax = t320;

    // 0x141cf9c13: add rcx, rax
    rcx = t321;

    // 0x141cf9c16: mov rax, qword ptr [rbp - 0x10]
    rax = v9469;

    // 0x141cf9c1a: add rax, qword ptr [rbp - 0x200]
    rax = t322;

    // 0x141cf9c21: add rax, r15
    rax = t323;

    // 0x141cf9c24: add rax, r9
    rax = t324;

    // 0x141cf9c35: add rax, rdx
    rax = t325;

    // 0x141cf9c38: add rax, rcx
    rax = v10229;

    // 0x141cf9c50: mov r15, r8
    r15 = v9949;

    // 0x141cf9c62: or rcx, rax
    rcx = v10284;

    // 0x141cf9c65: mov r11, qword ptr [rbp - 0x30]
    r11 = v8117;

    // 0x141cf9c6d: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3853;

    // 0x141cf9c74: mov edx, edi
    rdx = t326;

    // 0x141cf9c76: sub r11, rdx
    r11 = t327;

    // 0x141cf9c79: add r11, rcx
    r11 = t328;

    // 0x141cf9c7c: mov r9, qword ptr [rbp - 0x198]
    r9 = v3840;

    // 0x141cf9c83: sub r9, rdx
    r9 = t329;

    // 0x141cf9c86: mov bl, byte ptr [rbp - 0x18]
    rbx = t330;

    // 0x141cf9c96: mov r10, qword ptr [rbp - 0x40]
    r10 = v9456;

    // 0x141cf9c9a: mov rcx, r10
    rcx = v10355;

    // 0x141cf9c9d: or rcx, qword ptr [rbp - 0x68]
    rcx = v10357;

    // 0x141cf9ca1: or rsi, rcx
    rsi = v10359;

    // 0x141cf9ca4: imul rsi, r9
    rsi = t331;

    // 0x141cf9ca8: add rdx, rsi
    rdx = t332;

    // 0x141cf9cab: sub r11, rsi
    r11 = t333;

    // 0x141cf9cae: sub r9, rsi
    r9 = t334;

    // 0x141cf9cb1: mov rsi, r9
    rsi = v10393;

    // 0x141cf9cb4: mov r9, qword ptr [rbp - 0x70]
    r9 = v9962;

    // 0x141cf9cb8: imul r11, r9
    r11 = v10385;

    // 0x141cf9cbc: add rdx, r11
    rdx = t335;

    // 0x141cf9cbf: sub rsi, r11
    rsi = t336;

    // 0x141cf9cc6: add rsi, rdx
    rsi = v10409;

    // 0x141cf9cd0: mov r12, qword ptr [rbp - 8]
    r12 = v9589;

    // 0x141cf9cd8: mov r11, qword ptr [rbp - 0x28]
    r11 = v8703;

    // 0x141cf9cdc: sub rdi, r11
    rdi = t337;

    // 0x141cf9cdf: mov rsi, rdi
    rsi = v10459;

    // 0x141cf9ce2: mov rdx, r14
    rdx = v10076;

    // 0x141cf9cec: or rdx, r9
    rdx = v10403;

    // 0x141cf9cef: mov r8, rdx
    r8 = v10482;

    // 0x141cf9d00: mov rdi, qword ptr [rbp - 0x160]
    rdi = v5450;

    // 0x141cf9d12: or r9, r14
    r9 = v10520;

    // 0x141cf9d15: or r9, rcx
    r9 = t338;

    // 0x141cf9d1f: or r9, qword ptr [rbp - 0xd8]
    r9 = t339;

    // 0x141cf9d26: or r9, qword ptr [rbp - 0x168]
    r9 = t340;

    // 0x141cf9d2d: or r9, rdi
    r9 = t341;

    // 0x141cf9d30: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2792;

    // 0x141cf9d37: sub rcx, r11
    rcx = t342;

    // 0x141cf9d3a: imul r9, rcx
    r9 = t343;

    // 0x141cf9d40: or al, r10b
    rax = t344;

    // 0x141cf9d43: and al, dl
    rax = t345;

    // 0x141cf9d45: movzx ecx, al
    rcx = t346;

    // 0x141cf9d48: or rcx, r8
    rcx = t347;

    // 0x141cf9d4b: mov rax, rsi
    rax = v10467;

    // 0x141cf9d4e: imul rax, rcx
    rax = t348;

    // 0x141cf9d52: add rax, r11
    rax = t349;

    // 0x141cf9d5c: add r9, r11
    r9 = t350;

    // 0x141cf9d70: imul rax, rcx
    rax = t351;

    // 0x141cf9d74: mov rsi, rcx
    rsi = v10612;

    // 0x141cf9d88: add rcx, rax
    rcx = t352;

    // 0x141cf9d8b: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t353;

    // 0x141cf9da7: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3918;

    // 0x141cf9dae: sub rdx, rax
    rdx = t354;

    // 0x141cf9dbb: add rcx, rdx
    rcx = t355;

    // 0x141cf9dcb: imul rcx, rsi
    rcx = t356;

    // 0x141cf9dcf: add rdx, rcx
    rdx = t357;

    // 0x141cf9e01: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2794;

    // 0x141cf9e08: imul rcx, rax
    rcx = t358;

    // 0x141cf9e1d: imul r15, rax
    r15 = t359;

    // 0x141cf9e3b: mov r13d, dword ptr [rbp - 0x1c]
    r13 = t107;

    // 0x141cf9e3f: imul ebx, r13d
    rbx = t360;

    // 0x141cf9e46: mov r9d, dword ptr [rbp - 0x78]
    r9 = t111;

    // 0x141cf9e4a: imul ecx, r9d
    rcx = t361;

    // 0x141cf9e4e: mov r11d, ecx
    r11 = t361;

    // 0x141cf9e51: shl r11d, 0xc
    r11 = t362;

    // 0x141cf9e55: add r11d, ebx
    r11 = t363;

    // 0x141cf9e5d: imul edx, r13d
    rdx = t364;

    // 0x141cf9e65: shl edx, 0xc
    rdx = t365;

    // 0x141cf9e68: add edx, r11d
    rdx = t366;

    // 0x141cf9e70: and r11d, eax
    r11 = t367;

    // 0x141cf9e73: and edx, eax
    rdx = t368;

    // 0x141cf9e75: mov rax, r12
    rax = v10780;

    // 0x141cf9e8d: imul esi, r13d
    rsi = t369;

    // 0x141cf9e97: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6010;

    // 0x141cf9e9e: imul r14d, esi
    r14 = t370;

    // 0x141cf9eac: imul r14d, r9d
    r14 = t371;

    // 0x141cf9eba: imul r14d, esi
    r14 = t372;

    // 0x141cf9ec5: mov esi, r14d
    rsi = t372;

    // 0x141cf9ec8: shl esi, 0xc
    rsi = t373;

    // 0x141cf9edb: imul r10d, r13d
    r10 = t374;

    // 0x141cf9ee3: mov esi, r10d
    rsi = t374;

    // 0x141cf9ee6: shl esi, 0xc
    rsi = t375;

    // 0x141cf9eed: shr ecx, 0xc
    rcx = t376;

    // 0x141cf9ef0: imul eax, r9d
    rax = t377;

    // 0x141cf9efa: mov r14d, eax
    r14 = t377;

    // 0x141cf9efd: shl r14d, 0xc
    r14 = t378;

    // 0x141cf9f04: imul esi, dword ptr [rbp - 0x80]
    rsi = t379;

    // 0x141cf9f08: mov r9d, esi
    r9 = t379;

    // 0x141cf9f0b: shl r9d, 0xc
    r9 = t380;

    // 0x141cf9f0f: mov rax, qword ptr [rbp - 0x30]
    rax = v10882;

    // 0x141cf9f13: shr eax, 0xc
    rax = t381;

    // 0x141cf9f20: seta r10b
    r10 = t382;

    // 0x141cf9f2e: seta r13b
    r13 = t383;

    // 0x141cf9f39: mov r10, qword ptr [rbp - 0xb8]
    r10 = v11010;

    // 0x141cf9f40: mov r11, qword ptr [rbp - 0xb0]
    r11 = v10992;

    // 0x141cf9f47: lea ebx, [r10 + r11]
    rbx = t384;

    // 0x141cf9f4b: add ebx, dword ptr [rbp - 0x38]
    rbx = t385;

    // 0x141cf9f4e: mov r10, qword ptr [rbp - 0x58]
    r10 = v11042;

    // 0x141cf9f52: add ebx, r10d
    rbx = t386;

    // 0x141cf9f55: add ebx, ecx
    rbx = t387;

    // 0x141cf9f57: lea r11d, [r9 + rax]
    r11 = t388;

    // 0x141cf9f5b: add r11d, dword ptr [rbp - 0x50]
    r11 = t389;

    // 0x141cf9f5f: add r11d, ebx
    r11 = t390;

    // 0x141cf9f62: add r11d, r14d
    r11 = t391;

    // 0x141cf9f65: add r11d, dword ptr [rbp - 0x14]
    r11 = t392;

    // 0x141cf9f69: add r11d, r13d
    r11 = t393;

    // 0x141cf9f70: shl r11, 0x18
    r11 = t394;

    // 0x141cf9f74: or rdx, r11
    rdx = t395;

    // 0x141cf9f7a: mov r10d, dword ptr [rbp - 0xa8]
    r10 = t181;

    // 0x141cf9f81: imul eax, r10d
    rax = t396;

    // 0x141cf9f8d: imul edi, r10d
    rdi = t397;

    // 0x141cf9f97: mov eax, dword ptr [rbp - 0x80]
    rax = t137;

    // 0x141cf9f9a: imul ebx, eax
    rbx = t398;

    // 0x141cf9f9d: imul eax, dword ptr [rbp - 0x108]
    rax = t399;

    // 0x141cf9fa7: imul r8d, dword ptr [rbp - 0xa0]
    r8 = t400;

    // 0x141cf9fbb: imul eax, dword ptr [rbp - 0x1c]
    rax = t401;

    // 0x141cf9fc5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6010;

    // 0x141cf9fcc: imul eax, edi
    rax = t402;

    // 0x141cf9fd8: imul eax, edi
    rax = t403;

    // 0x141cf9fe8: mov eax, dword ptr [rbp - 0x78]
    rax = t111;

    // 0x141cf9feb: imul r10d, eax
    r10 = t404;

    // 0x141cfa001: shr esi, 0xc
    rsi = t405;

    // 0x141cfa00b: imul eax, r12d
    rax = t406;

    // 0x141cfa016: imul r12d, dword ptr [rbp - 0x180]
    r12 = t407;

    // 0x141cfa01e: add r14d, dword ptr [rbp - 0x38]
    r14 = t408;

    // 0x141cfa022: mov eax, r14d
    rax = t408;

    // 0x141cfa025: and eax, r13d
    rax = t409;

    // 0x141cfa02e: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10992;

    // 0x141cfa035: add r9d, edi
    r9 = t410;

    // 0x141cfa038: mov eax, r9d
    rax = t410;

    // 0x141cfa03b: and eax, r13d
    rax = t411;

    // 0x141cfa043: seta r10b
    r10 = t412;

    // 0x141cfa047: add r9d, dword ptr [rbp - 0x58]
    r9 = t413;

    // 0x141cfa04b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11093;

    // 0x141cfa04f: lea r11d, [r14 + rdi]
    r11 = t414;

    // 0x141cfa053: and r11d, r13d
    r11 = t415;

    // 0x141cfa056: and r9d, r13d
    r9 = t416;

    // 0x141cfa05f: seta r13b
    r13 = t417;

    // 0x141cfa063: add ecx, dword ptr [rbp - 0xb8]
    rcx = t418;

    // 0x141cfa069: add ecx, dword ptr [rbp - 0x30]
    rcx = t419;

    // 0x141cfa06c: add ecx, r14d
    rcx = t420;

    // 0x141cfa06f: add ecx, edi
    rcx = t421;

    // 0x141cfa071: add ecx, dword ptr [rbp - 0x14]
    rcx = t422;

    // 0x141cfa074: add ecx, dword ptr [rbp - 0x110]
    rcx = t423;

    // 0x141cfa07f: and ecx, eax
    rcx = t424;

    // 0x141cfa086: seta al
    rax = t425;

    // 0x141cfa089: add r8d, dword ptr [rbp - 0xa8]
    r8 = t426;

    // 0x141cfa090: add r8d, dword ptr [rbp - 0x28]
    r8 = t427;

    // 0x141cfa094: mov ecx, dword ptr [rbp - 0x78]
    rcx = t406;

    // 0x141cfa097: add ecx, dword ptr [rbp - 0x80]
    rcx = t428;

    // 0x141cfa09a: add ecx, r12d
    rcx = t429;

    // 0x141cfa09d: add ecx, r8d
    rcx = t430;

    // 0x141cfa0a0: add ebx, dword ptr [rbp - 0x118]
    rbx = t431;

    // 0x141cfa0a6: add ebx, dword ptr [rbp - 8]
    rbx = t432;

    // 0x141cfa0a9: mov r8d, dword ptr [rbp - 0xd0]
    r8 = t433;

    // 0x141cfa0b0: add r8d, dword ptr [rbp - 0xe0]
    r8 = t434;

    // 0x141cfa0b7: add r8d, ebx
    r8 = t435;

    // 0x141cfa0ba: add esi, dword ptr [rbp - 0x1c]
    rsi = t436;

    // 0x141cfa0bd: add esi, dword ptr [rbp - 0x18]
    rsi = t437;

    // 0x141cfa0c0: add esi, r8d
    rsi = t438;

    // 0x141cfa0c3: add esi, dword ptr [rbp - 0xc8]
    rsi = t439;

    // 0x141cfa0c9: shl ecx, 0xc
    rcx = t440;

    // 0x141cfa0cc: mov edi, dword ptr [rbp - 0xa0]
    rdi = t409;

    // 0x141cfa0d5: adc r10d, esi
    r10 = t441;

    // 0x141cfa0db: adc r13d, r10d
    r13 = t442;

    // 0x141cfa0de: add r13d, ecx
    r13 = t443;

    // 0x141cfa0e5: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v3569;

    // 0x141cfa0ec: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10237;

    // 0x141cfa0f4: mov rcx, qword ptr [rbp - 0x198]
    rcx = v10429;

    // 0x141cfa100: mov rcx, qword ptr [rbp - 0x190]
    rcx = v10625;

    // 0x141cfa10c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v10644;

    // 0x141cfa118: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10692;

    // 0x141cfa127: adc r13d, eax
    r13 = t444;

    // 0x141cfa12a: mov rax, qword ptr [rbp - 0x170]
    rax = v10750;

    // 0x141cfa139: shl r13, 0x30
    r13 = t445;

    // 0x141cfa147: and rdx, r11
    rdx = t446;

    // 0x141cfa14a: add rdx, r15
    rdx = t447;

    // 0x141cfa14d: add rdx, r13
    rdx = t448;

    // 0x141cfa150: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5571;

    // 0x141cfa15b: mov r9, qword ptr [rbp - 0x158]
    r9 = v10792;

    // 0x141cfa162: add r9, rdx
    r9 = v12044;

    // 0x141cfa16f: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v2794;

    // 0x141cfa176: imul rax, r14
    rax = t449;

    // 0x141cfa17a: sub rax, rdx
    rax = v12058;

    // 0x141cfa17d: sub r15, rdx
    r15 = v10809;

    // 0x141cfa192: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9058;

    // 0x141cfa199: imul rax, r10
    rax = t450;

    // 0x141cfa19d: add r9, rax
    r9 = t451;

    // 0x141cfa1a0: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v4017;

    // 0x141cfa1a7: add rdx, r15
    rdx = v12070;

    // 0x141cfa1aa: sub rdx, rax
    rdx = t452;

    // 0x141cfa1ad: mov rsi, rdx
    rsi = v12108;

    // 0x141cfa1b0: mov r8, rdx
    r8 = v12108;

    // 0x141cfa1b3: imul rsi, qword ptr [rbp - 0x48]
    rsi = v12116;

    // 0x141cfa1b8: add rcx, r15
    rcx = t453;

    // 0x141cfa1bb: sub rcx, rax
    rcx = t454;

    // 0x141cfa1be: sub rcx, rsi
    rcx = t455;

    // 0x141cfa1c1: imul rcx, qword ptr [rbp - 0x40]
    rcx = t456;

    // 0x141cfa1c6: lea rdx, [rsi + rcx]
    rdx = t457;

    // 0x141cfa1ca: add r9, rdx
    r9 = t458;

    // 0x141cfa1cd: sub r8, rdx
    r8 = t459;

    // 0x141cfa1d0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8231;

    // 0x141cfa1d7: add rdx, r15
    rdx = t460;

    // 0x141cfa1da: add r15, qword ptr [rbp - 0x178]
    r15 = v12070;

    // 0x141cfa1e1: sub rdx, rax
    rdx = t461;

    // 0x141cfa1e4: sub r15, rax
    r15 = t462;

    // 0x141cfa1e7: mov rax, rdx
    rax = v12188;

    // 0x141cfa1ea: sub rax, rsi
    rax = t463;

    // 0x141cfa1ed: sub r15, rsi
    r15 = t464;

    // 0x141cfa1f0: sub rax, rcx
    rax = t465;

    // 0x141cfa1f3: sub r15, rcx
    r15 = t466;

    // 0x141cfa1f6: mov r13, qword ptr [rbp - 0x68]
    r13 = v9653;

    // 0x141cfa1fe: add r9, r8
    r9 = v12154;

    // 0x141cfa201: sub rax, r8
    rax = v12222;

    // 0x141cfa204: sub r15, r8
    r15 = v12230;

    // 0x141cfa207: imul rax, qword ptr [rbp - 0x70]
    rax = v12252;

    // 0x141cfa20c: add r9, rax
    r9 = t467;

    // 0x141cfa20f: sub r15, rax
    r15 = t468;

    // 0x141cfa21a: add r15, r9
    r15 = v12272;

    // 0x141cfa225: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3195;

    // 0x141cfa22c: mov rax, r8
    rax = v12311;

    // 0x141cfa22f: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3959;

    // 0x141cfa236: sub rax, rcx
    rax = v12313;

    // 0x141cfa239: mov rdi, qword ptr [rbp - 0x160]
    rdi = v10534;

    // 0x141cfa240: imul rax, rdi
    rax = t469;

    // 0x141cfa244: add rax, rcx
    rax = v12327;

    // 0x141cfa24f: mov rax, qword ptr [rbp - 0x188]
    rax = v6520;

    // 0x141cfa256: shl rax, 0x18
    rax = t470;

    // 0x141cfa25a: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v5938;

    // 0x141cfa261: or rsi, rax
    rsi = t471;

    // 0x141cfa264: and rsi, r11
    rsi = t472;

    // 0x141cfa267: add rsi, qword ptr [rbp - 0x230]
    rsi = t473;

    // 0x141cfa26e: mov rax, qword ptr [rbp - 0x88]
    rax = v7441;

    // 0x141cfa275: shl rax, 0x30
    rax = t474;

    // 0x141cfa279: add rsi, rax
    rsi = t475;

    // 0x141cfa286: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3075;

    // 0x141cfa28d: imul rax, rcx
    rax = t476;

    // 0x141cfa29e: imul rdx, rcx
    rdx = t477;

    // 0x141cfa2a6: add rax, rsi
    rax = v12404;

    // 0x141cfa2a9: sub rdx, rsi
    rdx = v12417;

    // 0x141cfa2ac: mov rcx, qword ptr [rbp - 0x248]
    rcx = v3176;

    // 0x141cfa2b3: sub rcx, rsi
    rcx = v12441;

    // 0x141cfa2b6: imul rdx, r10
    rdx = t478;

    // 0x141cfa2ba: add rax, rdx
    rax = t479;

    // 0x141cfa2bd: sub rcx, rdx
    rcx = t480;

    // 0x141cfa2c0: imul rcx, rdi
    rcx = t481;

    // 0x141cfa2c4: add rcx, rax
    rcx = t482;

    // 0x141cfa2e1: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10612;

    // 0x141cfa2ec: add rax, qword ptr [rbp - 0x228]
    rax = v3303;

    // 0x141cfa305: imul rax, rcx
    rax = t483;

    // 0x141cfa313: add rcx, rax
    rcx = t484;

    // 0x141cfa330: imul rax, r14
    rax = t485;

    // 0x141cfa334: imul rax, rdi
    rax = t486;

    // 0x141cfa338: add rax, qword ptr [rbp - 0x180]
    rax = t487;

    // 0x141cfa347: mov r9, qword ptr [rbp - 0x240]
    r9 = v3320;

    // 0x141cfa34e: sub r8, r9
    r8 = t488;

    // 0x141cfa369: add r14, rcx
    r14 = v12601;

    // 0x141cfa36c: imul r14, r10
    r14 = t489;

    // 0x141cfa370: sub rcx, r14
    rcx = t490;

    // 0x141cfa37d: add rdx, rcx
    rdx = t491;

    // 0x141cfa380: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9411;

    // 0x141cfa384: imul rdx, rsi
    rdx = v12625;

    // 0x141cfa388: imul rsi, r8
    rsi = v12587;

    // 0x141cfa38c: add r9, rsi
    r9 = t492;

    // 0x141cfa399: sub rdi, rsi
    rdi = t493;

    // 0x141cfa39c: mov r15, qword ptr [rbp - 0x40]
    r15 = v9456;

    // 0x141cfa3a0: imul rdi, r15
    rdi = t494;

    // 0x141cfa3a4: add rsi, rdi
    rsi = t495;

    // 0x141cfa3a7: sub r8, rsi
    r8 = t496;

    // 0x141cfa3ae: add rsi, r8
    rsi = v12667;

    // 0x141cfa3b1: neg rsi
    rsi = t497;

    // 0x141cfa3b4: imul rsi, qword ptr [rbp - 0x130]
    rsi = v12695;

    // 0x141cfa3bc: add rdi, r9
    rdi = t498;

    // 0x141cfa3bf: add rdi, r8
    rdi = v12707;

    // 0x141cfa3c2: add rdi, rsi
    rdi = t499;

    // 0x141cfa3de: mov r11, qword ptr [rbp - 0x200]
    r11 = v3827;

    // 0x141cfa3f9: lea rsi, [r11 + rdi]
    rsi = v12751;

    // 0x141cfa40a: imul r8, r10
    r8 = t500;

    // 0x141cfa40e: mov r12, r10
    r12 = v12084;

    // 0x141cfa411: add rdi, r8
    rdi = v12787;

    // 0x141cfa41e: sub r9, rdi
    r9 = t501;

    // 0x141cfa421: imul r9, r15
    r9 = t502;

    // 0x141cfa425: mov rax, qword ptr [rbp - 0x148]
    rax = v9682;

    // 0x141cfa42c: sub rax, rdi
    rax = t503;

    // 0x141cfa42f: sub rax, r9
    rax = t504;

    // 0x141cfa43c: add r10, rax
    r10 = t505;

    // 0x141cfa43f: mov rax, qword ptr [rbp - 0x138]
    rax = v10127;

    // 0x141cfa446: sub rax, rdi
    rax = t506;

    // 0x141cfa44d: sub rax, r9
    rax = t507;

    // 0x141cfa450: sub rax, r10
    rax = v12857;

    // 0x141cfa45d: add rdi, rax
    rdi = t508;

    // 0x141cfa460: add r8, rsi
    r8 = t509;

    // 0x141cfa463: add r8, r9
    r8 = t510;

    // 0x141cfa466: add r8, r10
    r8 = v12891;

    // 0x141cfa473: add rsi, r8
    rsi = t511;

    // 0x141cfa476: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10076;

    // 0x141cfa481: add rsi, rdi
    rsi = v12909;

    // 0x141cfa484: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3569;

    // 0x141cfa492: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8037;

    // 0x141cfa49c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8786;

    // 0x141cfa4a6: mov rdi, rsi
    rdi = v12956;

    // 0x141cfa4b6: imul rsi, r12
    rsi = t512;

    // 0x141cfa4ba: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3905;

    // 0x141cfa4d4: add rdi, rsi
    rdi = t513;

    // 0x141cfa4d7: mov r12, r9
    r12 = v12931;

    // 0x141cfa4ff: add rsi, qword ptr [rbp - 0x140]
    rsi = t514;

    // 0x141cfa51f: sub rcx, rdx
    rcx = t515;

    // 0x141cfa52c: add rdi, rcx
    rdi = t516;

    // 0x141cfa52f: add rdi, 0x4f819
    rdi = t517;

    // 0x141cfa536: imul rdi, r15
    rdi = t518;

    // 0x141cfa53a: sub rcx, rdi
    rcx = t519;

    // 0x141cfa547: add r8, rcx
    r8 = t520;

    // 0x141cfa54e: sub rcx, r8
    rcx = v13107;

    // 0x141cfa55b: add r9, rcx
    r9 = t521;

    // 0x141cfa55e: imul r9, qword ptr [rbp - 0x70]
    r9 = v13139;

    // 0x141cfa563: sub rcx, r9
    rcx = t522;

    // 0x141cfa570: add r10, rcx
    r10 = t523;

    // 0x141cfa577: add rsi, rax
    rsi = v12980;

    // 0x141cfa57a: add rsi, r14
    rsi = t524;

    // 0x141cfa57d: add rsi, rdx
    rsi = t525;

    // 0x141cfa580: add rsi, rdi
    rsi = t526;

    // 0x141cfa583: add rsi, r8
    rsi = v13197;

    // 0x141cfa586: add rsi, r9
    rsi = t527;

    // 0x141cfa589: add rsi, r10
    rsi = v13213;

    // 0x141cfa596: add rax, rsi
    rax = t528;

    // 0x141cfa599: add rax, qword ptr [rbp - 0x10]
    rax = t529;

    // 0x141cfa5a4: pop rbp
    rbp = v2057;

    // 0x1403d05e6: mov rsp, r12
    rsp = v13016;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11932;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11945;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11958;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11971;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11993;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12292;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12331;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12475;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12506;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12541;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12566;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12723;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d05f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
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
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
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
    *(uint8_t*)0x7fff001fee97 = t544;
    *(uint8_t*)0x7fff001fee96 = t545;
    *(uint8_t*)0x7fff001fee95 = t546;
    *(uint8_t*)0x7fff001fee94 = t547;
    *(uint8_t*)0x7fff001fee93 = t548;
    *(uint8_t*)0x7fff001fee92 = t549;
    *(uint8_t*)0x7fff001fee91 = t550;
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
    *(uint8_t*)0x7fff001feecf = t551;
    *(uint8_t*)0x7fff001feece = t552;
    *(uint8_t*)0x7fff001feecd = t553;
    *(uint8_t*)0x7fff001feecc = t554;
    *(uint8_t*)0x7fff001feecb = t555;
    *(uint8_t*)0x7fff001feeca = t556;
    *(uint8_t*)0x7fff001feec9 = t557;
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
    *(uint8_t*)0x7fff001fee27 = t558;
    *(uint8_t*)0x7fff001fee26 = t559;
    *(uint8_t*)0x7fff001fee25 = t560;
    *(uint8_t*)0x7fff001fee24 = t561;
    *(uint8_t*)0x7fff001fee23 = t562;
    *(uint8_t*)0x7fff001fee22 = t563;
    *(uint8_t*)0x7fff001fee21 = t564;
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
    *(uint8_t*)0x7fff001fef2f = t565;
    *(uint8_t*)0x7fff001fef2e = t566;
    *(uint8_t*)0x7fff001fef2d = t567;
    *(uint8_t*)0x7fff001fef2c = t568;
    *(uint8_t*)0x7fff001fef2b = t569;
    *(uint8_t*)0x7fff001fef2a = t570;
    *(uint8_t*)0x7fff001fef29 = t571;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t572;
    *(uint8_t*)0x7fff001fef3e = t573;
    *(uint8_t*)0x7fff001fef3d = t574;
    *(uint8_t*)0x7fff001fef3c = t575;
    *(uint8_t*)0x7fff001fef3b = t576;
    *(uint8_t*)0x7fff001fef3a = t577;
    *(uint8_t*)0x7fff001fef39 = t578;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t579;
    *(uint8_t*)0x7fff001fef46 = t580;
    *(uint8_t*)0x7fff001fef45 = t581;
    *(uint8_t*)0x7fff001fef44 = t582;
    *(uint8_t*)0x7fff001fef43 = t583;
    *(uint8_t*)0x7fff001fef42 = t584;
    *(uint8_t*)0x7fff001fef41 = t585;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t586;
    *(uint8_t*)0x7fff001fef66 = t587;
    *(uint8_t*)0x7fff001fef65 = t588;
    *(uint8_t*)0x7fff001fef64 = t589;
    *(uint8_t*)0x7fff001fef63 = t590;
    *(uint8_t*)0x7fff001fef62 = t591;
    *(uint8_t*)0x7fff001fef61 = t592;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t593;
    *(uint8_t*)0x7fff001fef96 = t594;
    *(uint8_t*)0x7fff001fef95 = t595;
    *(uint8_t*)0x7fff001fef94 = t596;
    *(uint8_t*)0x7fff001fef93 = t597;
    *(uint8_t*)0x7fff001fef92 = t598;
    *(uint8_t*)0x7fff001fef91 = t599;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t600;
    *(uint8_t*)0x7fff001fef9e = t601;
    *(uint8_t*)0x7fff001fef9d = t602;
    *(uint8_t*)0x7fff001fef9c = t603;
    *(uint8_t*)0x7fff001fef9b = t604;
    *(uint8_t*)0x7fff001fef9a = t605;
    *(uint8_t*)0x7fff001fef99 = t606;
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
    *(uint8_t*)0x7fff001fefb7 = t607;
    *(uint8_t*)0x7fff001fefb6 = t608;
    *(uint8_t*)0x7fff001fefb5 = t609;
    *(uint8_t*)0x7fff001fefb4 = t610;
    *(uint8_t*)0x7fff001fefb3 = t611;
    *(uint8_t*)0x7fff001fefb2 = t612;
    *(uint8_t*)0x7fff001fefb1 = t613;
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

    // 0x140392768: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142097219: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14209722a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cf862d: push rbp
    *(uint8_t*)0x7fff001fee37 = t586;
    *(uint8_t*)0x7fff001fee36 = t587;
    *(uint8_t*)0x7fff001fee35 = t588;
    *(uint8_t*)0x7fff001fee34 = t589;
    *(uint8_t*)0x7fff001fee33 = t590;
    *(uint8_t*)0x7fff001fee32 = t591;
    *(uint8_t*)0x7fff001fee31 = t592;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cf8645: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t614;
    *(uint8_t*)0x7fff001fec96 = t615;
    *(uint8_t*)0x7fff001fec95 = t616;
    *(uint8_t*)0x7fff001fec94 = t617;
    *(uint8_t*)0x7fff001fec93 = t618;
    *(uint8_t*)0x7fff001fec92 = t619;
    *(uint8_t*)0x7fff001fec91 = t620;
    *(uint64_t*)0x7fff001fec90 = v2794;

    // 0x141cf8652: mov eax, edi
    *(bytes<0>*)<sym> = t621;

    // 0x141cf8654: and eax, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x141cf8659: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t623;
    *(uint8_t*)0x7fff001fed9a = t624;
    *(uint8_t*)0x7fff001fed99 = t625;
    *(uint32_t*)0x7fff001fed98 = v2812;

    // 0x141cf866d: lea r8d, [rax + rdi]
    *(bytes<0>*)<sym> = t626;

    // 0x141cf8671: and r8d, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x141cf867a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t628;
    *(uint8_t*)0x7fff001fed66 = t629;
    *(uint8_t*)0x7fff001fed65 = t630;
    *(uint8_t*)0x7fff001fed64 = t631;
    *(uint8_t*)0x7fff001fed63 = t632;
    *(uint8_t*)0x7fff001fed62 = t633;
    *(uint8_t*)0x7fff001fed61 = t634;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141cf8685: mov ecx, edx
    *(bytes<0>*)<sym> = t635;

    // 0x141cf868a: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t636;
    *(uint8_t*)0x7fff001fecae = t637;
    *(uint8_t*)0x7fff001fecad = t638;
    *(uint8_t*)0x7fff001fecac = t639;
    *(uint8_t*)0x7fff001fecab = t640;
    *(uint8_t*)0x7fff001fecaa = t641;
    *(uint8_t*)0x7fff001feca9 = t642;
    *(uint64_t*)0x7fff001feca8 = v2861;

    // 0x141cf8691: and ecx, r10d
    *(bytes<0>*)<sym> = t643;

    // 0x141cf8696: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = t644;
    *(uint8_t*)0x7fff001fed92 = t645;
    *(uint8_t*)0x7fff001fed91 = t646;
    *(uint32_t*)0x7fff001fed90 = v2884;

    // 0x141cf86a5: cmp esi, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x141cf86ab: add edx, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x141cf86ad: lea esi, [rdx + rdi]
    *(bytes<0>*)<sym> = t649;

    // 0x141cf86b2: and edi, r10d
    *(bytes<0>*)<sym> = t650;

    // 0x141cf86c3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t651;
    *(uint8_t*)0x7fff001fed8e = t652;
    *(uint8_t*)0x7fff001fed8d = t653;
    *(uint8_t*)0x7fff001fed8c = t654;
    *(uint8_t*)0x7fff001fed8b = t655;
    *(uint8_t*)0x7fff001fed8a = t656;
    *(uint8_t*)0x7fff001fed89 = t657;
    *(uint64_t*)0x7fff001fed88 = v2965;

    // 0x141cf86ce: add eax, esi
    *(bytes<0>*)<sym> = t658;

    // 0x141cf86d2: cmp ebx, edi
    *(bytes<0>*)<sym> = t659;

    // 0x141cf86da: test edx, 0xffffff
    *(bytes<0>*)<sym> = t660;

    // 0x141cf86e4: and edi, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x141cf86ee: or edi, esi
    *(bytes<0>*)<sym> = t662;

    // 0x141cf86f0: add edi, eax
    *(bytes<0>*)<sym> = t663;

    // 0x141cf8710: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa7;
    *(uint8_t*)0x7fff001feda6 = 0xf5;
    *(uint8_t*)0x7fff001feda5 = 0xa3;
    *(uint8_t*)0x7fff001feda4 = 0x32;
    *(uint8_t*)0x7fff001feda3 = 0x3e;
    *(uint8_t*)0x7fff001feda2 = 0xf9;
    *(uint8_t*)0x7fff001feda1 = 0x94;
    *(uint64_t*)0x7fff001feda0 = v3040;

    // 0x141cf8717: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x6e90f3bb6c464931;

    // 0x141cf8728: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x6e90f3bb6c464932;

    // 0x141cf8733: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3119;

    // 0x141cf8741: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = t664;
    *(uint8_t*)0x7fff001fec3e = t665;
    *(uint8_t*)0x7fff001fec3d = t666;
    *(uint8_t*)0x7fff001fec3c = t667;
    *(uint8_t*)0x7fff001fec3b = t668;
    *(uint8_t*)0x7fff001fec3a = t669;
    *(uint8_t*)0x7fff001fec39 = t670;
    *(uint64_t*)0x7fff001fec38 = v3075;

    // 0x141cf875d: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = t671;
    *(uint8_t*)0x7fff001fec06 = t672;
    *(uint8_t*)0x7fff001fec05 = t673;
    *(uint8_t*)0x7fff001fec04 = t674;
    *(uint8_t*)0x7fff001fec03 = t675;
    *(uint8_t*)0x7fff001fec02 = t676;
    *(uint8_t*)0x7fff001fec01 = t677;
    *(uint64_t*)0x7fff001fec00 = v3159;

    // 0x141cf876f: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t678;
    *(uint8_t*)0x7fff001febee = t679;
    *(uint8_t*)0x7fff001febed = t680;
    *(uint8_t*)0x7fff001febec = t681;
    *(uint8_t*)0x7fff001febeb = t682;
    *(uint8_t*)0x7fff001febea = t683;
    *(uint8_t*)0x7fff001febe9 = t684;
    *(uint64_t*)0x7fff001febe8 = v3176;

    // 0x141cf877e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t685;
    *(uint8_t*)0x7fff001fec8e = t686;
    *(uint8_t*)0x7fff001fec8d = t687;
    *(uint8_t*)0x7fff001fec8c = t688;
    *(uint8_t*)0x7fff001fec8b = t689;
    *(uint8_t*)0x7fff001fec8a = t690;
    *(uint8_t*)0x7fff001fec89 = t691;
    *(uint64_t*)0x7fff001fec88 = v3195;

    // 0x141cf8795: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t692;
    *(uint8_t*)0x7fff001fedce = t693;
    *(uint8_t*)0x7fff001fedcd = t694;
    *(uint8_t*)0x7fff001fedcc = t695;
    *(uint8_t*)0x7fff001fedcb = t696;
    *(uint8_t*)0x7fff001fedca = t697;
    *(uint8_t*)0x7fff001fedc9 = t698;
    *(uint64_t*)0x7fff001fedc8 = v3212;

    // 0x141cf87a4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t699;
    *(uint8_t*)0x7fff001fed5e = t700;
    *(uint8_t*)0x7fff001fed5d = t701;
    *(uint8_t*)0x7fff001fed5c = t702;
    *(uint8_t*)0x7fff001fed5b = t703;
    *(uint8_t*)0x7fff001fed5a = t704;
    *(uint8_t*)0x7fff001fed59 = t705;
    *(uint64_t*)0x7fff001fed58 = v3239;

    // 0x141cf87ab: cmp rcx, rsi
    *(bytes<0>*)<sym> = t706;

    // 0x141cf87ae: adc edx, 0
    *(bytes<0>*)<sym> = t707;

    // 0x141cf87c0: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3288;

    // 0x141cf87d8: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3303;

    // 0x141cf87e7: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = t708;
    *(uint8_t*)0x7fff001febf6 = t709;
    *(uint8_t*)0x7fff001febf5 = t710;
    *(uint8_t*)0x7fff001febf4 = t711;
    *(uint8_t*)0x7fff001febf3 = t712;
    *(uint8_t*)0x7fff001febf2 = t713;
    *(uint8_t*)0x7fff001febf1 = t714;
    *(uint64_t*)0x7fff001febf0 = v3320;

    // 0x141cf87fc: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t715;
    *(uint8_t*)0x7fff001fecf6 = t716;
    *(uint8_t*)0x7fff001fecf5 = t717;
    *(uint8_t*)0x7fff001fecf4 = t718;
    *(uint8_t*)0x7fff001fecf3 = t719;
    *(uint8_t*)0x7fff001fecf2 = t720;
    *(uint8_t*)0x7fff001fecf1 = t721;
    *(uint64_t*)0x7fff001fecf0 = v3335;

    // 0x141cf880d: xor edi, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x141cf8934: movzx esi, sil
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x141cf8938: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t725;
    *(uint8_t*)0x7fff001fedc6 = t726;
    *(uint8_t*)0x7fff001fedc5 = t727;
    *(uint8_t*)0x7fff001fedc4 = t728;
    *(uint8_t*)0x7fff001fedc3 = t729;
    *(uint8_t*)0x7fff001fedc2 = t730;
    *(uint8_t*)0x7fff001fedc1 = t731;
    *(uint64_t*)0x7fff001fedc0 = v3730;

    // 0x141cf894c: cmp qword ptr [rbp - 0x90], rsi
    *(bytes<0>*)<sym> = 0xee3813ad330e4fc;

    // 0x141cf895a: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3764;

    // 0x141cf896e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t732;
    *(uint8_t*)0x7fff001fedbe = t733;
    *(uint8_t*)0x7fff001fedbd = t734;
    *(uint8_t*)0x7fff001fedbc = t735;
    *(uint8_t*)0x7fff001fedbb = t736;
    *(uint8_t*)0x7fff001fedba = t737;
    *(uint8_t*)0x7fff001fedb9 = t738;
    *(uint64_t*)0x7fff001fedb8 = v3789;

    // 0x141cf8975: mov qword ptr [rbp - 0x1f0], r13
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v3569;

    // 0x141cf8980: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0xdf;
    *(uint8_t*)0x7fff001fec36 = 0xc4;
    *(uint8_t*)0x7fff001fec35 = 0xb3;
    *(uint8_t*)0x7fff001fec34 = 0xd4;
    *(uint8_t*)0x7fff001fec33 = 0x1f;
    *(uint8_t*)0x7fff001fec32 = 0x69;
    *(uint8_t*)0x7fff001fec31 = 0x93;
    *(uint64_t*)0x7fff001fec30 = v3827;

    // 0x141cf898b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t739;
    *(uint8_t*)0x7fff001fec9e = t740;
    *(uint8_t*)0x7fff001fec9d = t741;
    *(uint8_t*)0x7fff001fec9c = t742;
    *(uint8_t*)0x7fff001fec9b = t743;
    *(uint8_t*)0x7fff001fec9a = t744;
    *(uint8_t*)0x7fff001fec99 = t745;
    *(uint64_t*)0x7fff001fec98 = v3840;

    // 0x141cf8996: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t746;
    *(uint8_t*)0x7fff001feca6 = t747;
    *(uint8_t*)0x7fff001feca5 = t748;
    *(uint8_t*)0x7fff001feca4 = t749;
    *(uint8_t*)0x7fff001feca3 = t750;
    *(uint8_t*)0x7fff001feca2 = t751;
    *(uint8_t*)0x7fff001feca1 = t752;
    *(uint64_t*)0x7fff001feca0 = v3853;

    // 0x141cf89a1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3866;

    // 0x141cf89ac: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t753;
    *(uint8_t*)0x7fff001fed6e = t754;
    *(uint8_t*)0x7fff001fed6d = t755;
    *(uint8_t*)0x7fff001fed6c = t756;
    *(uint8_t*)0x7fff001fed6b = t757;
    *(uint8_t*)0x7fff001fed6a = t758;
    *(uint8_t*)0x7fff001fed69 = t759;
    *(uint64_t*)0x7fff001fed68 = v3879;

    // 0x141cf89ba: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3892;

    // 0x141cf89c8: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x3d;
    *(uint64_t*)0x7fff001fec58 = v3905;

    // 0x141cf89d6: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t760;
    *(uint8_t*)0x7fff001fecc6 = t761;
    *(uint8_t*)0x7fff001fecc5 = t762;
    *(uint8_t*)0x7fff001fecc4 = t763;
    *(uint8_t*)0x7fff001fecc3 = t764;
    *(uint8_t*)0x7fff001fecc2 = t765;
    *(uint8_t*)0x7fff001fecc1 = t766;
    *(uint64_t*)0x7fff001fecc0 = v3918;

    // 0x141cf89e4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3931;

    // 0x141cf89f2: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3944;

    // 0x141cf8a04: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3959;

    // 0x141cf8a14: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3981;

    // 0x141cf8a55: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v4004;

    // 0x141cf8a68: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4017;

    // 0x141cf8a7f: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8a89: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8abc: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8ac7: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8ad8: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8ae6: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8b38: cmp rax, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t767;

    // 0x141cf8b43: adc edx, 0
    *(bytes<0>*)<sym> = t768;

    // 0x141cf8b69: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t769;
    *(uint8_t*)0x7fff001fecfe = t770;
    *(uint8_t*)0x7fff001fecfd = t771;
    *(uint8_t*)0x7fff001fecfc = t772;
    *(uint8_t*)0x7fff001fecfb = t773;
    *(uint8_t*)0x7fff001fecfa = t774;
    *(uint8_t*)0x7fff001fecf9 = t775;
    *(uint64_t*)0x7fff001fecf8 = v4477;

    // 0x141cf8b78: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t776;
    *(uint8_t*)0x7fff001fed06 = t777;
    *(uint8_t*)0x7fff001fed05 = t778;
    *(uint8_t*)0x7fff001fed04 = t779;
    *(uint8_t*)0x7fff001fed03 = t780;
    *(uint8_t*)0x7fff001fed02 = t781;
    *(uint8_t*)0x7fff001fed01 = t782;
    *(uint64_t*)0x7fff001fed00 = v4504;

    // 0x141cf8bc9: cmp di, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8bd3: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8c08: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8c13: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8c24: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8c30: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf8c57: mov dword ptr [rbp - 0x120], r12d
    *(uint32_t*)0x7fff001fed10 = 0x400;

    // 0x141cf8c94: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0xfffc00;

    // 0x141cf8c9f: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xff000400;

    // 0x141cf8ce4: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xff600001;

    // 0x141cf8cf1: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x9fffff;

    // 0x141cf8d03: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x9fffff;

    // 0x141cf8da5: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v5352;

    // 0x141cf8ddb: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xde;
    *(uint8_t*)0x7fff001fed1e = 0x26;
    *(uint8_t*)0x7fff001fed1d = 0x49;
    *(uint8_t*)0x7fff001fed1c = 0xdf;
    *(uint64_t*)0x7fff001fed18 = v5314;

    // 0x141cf8df4: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v5450;

    // 0x141cf8e3e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf87796014ef4a140;

    // 0x141cf8e44: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v5554;

    // 0x141cf8e55: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5571;

    // 0x141cf8e69: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x90;
    *(uint8_t*)0x7fff001fed26 = 0x9b;
    *(uint8_t*)0x7fff001fed25 = 0x9f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v5218;

    // 0x141cf8ebe: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v5702;

    // 0x141cf8ef6: mov edx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x141cf8ef8: and edx, ecx
    *(bytes<0>*)<sym> = t784;

    // 0x141cf8efc: mov r14d, eax
    *(bytes<0>*)<sym> = t783;

    // 0x141cf8f02: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t785;
    *(uint8_t*)0x7fff001fecb6 = t786;
    *(uint8_t*)0x7fff001fecb5 = t787;
    *(uint8_t*)0x7fff001fecb4 = t788;
    *(uint8_t*)0x7fff001fecb3 = t789;
    *(uint8_t*)0x7fff001fecb2 = t790;
    *(uint8_t*)0x7fff001fecb1 = t791;
    *(uint64_t*)0x7fff001fecb0 = v5741;

    // 0x141cf8f0e: and r14d, eax
    *(bytes<0>*)<sym> = t792;

    // 0x141cf8f19: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v5731;

    // 0x141cf8f2c: imul edi, r14d
    *(bytes<0>*)<sym> = t793;

    // 0x141cf8f30: mov dword ptr [rbp - 0x100], edi
    *(uint8_t*)0x7fff001fed33 = t794;
    *(uint8_t*)0x7fff001fed32 = t795;
    *(uint8_t*)0x7fff001fed31 = t796;
    *(uint32_t*)0x7fff001fed30 = v5821;

    // 0x141cf8f3e: imul ecx, r14d
    *(bytes<0>*)<sym> = t797;

    // 0x141cf8f42: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t798;
    *(uint8_t*)0x7fff001fedfe = t799;
    *(uint8_t*)0x7fff001fedfd = t800;
    *(uint8_t*)0x7fff001fedfc = t801;
    *(uint8_t*)0x7fff001fedfb = t802;
    *(uint8_t*)0x7fff001fedfa = t803;
    *(uint8_t*)0x7fff001fedf9 = t804;
    *(uint64_t*)0x7fff001fedf8 = v5850;

    // 0x141cf8f48: shl esi, 0xc
    *(bytes<0>*)<sym> = t805;

    // 0x141cf8f4b: shr ebx, 0xc
    *(bytes<0>*)<sym> = t806;

    // 0x141cf8f53: imul r13d, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x141cf8f5a: shl ecx, 0xc
    *(bytes<0>*)<sym> = t808;

    // 0x141cf8f5d: add ecx, edi
    *(bytes<0>*)<sym> = t809;

    // 0x141cf8f62: add ecx, esi
    *(bytes<0>*)<sym> = t810;

    // 0x141cf8f6a: and r15d, r9d
    *(bytes<0>*)<sym> = t811;

    // 0x141cf8f74: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t812;

    // 0x141cf8f77: and eax, r9d
    *(bytes<0>*)<sym> = t813;

    // 0x141cf8f7a: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t814;
    *(uint8_t*)0x7fff001fec56 = t815;
    *(uint8_t*)0x7fff001fec55 = t816;
    *(uint8_t*)0x7fff001fec54 = t817;
    *(uint8_t*)0x7fff001fec53 = t818;
    *(uint8_t*)0x7fff001fec52 = t819;
    *(uint8_t*)0x7fff001fec51 = t820;
    *(uint64_t*)0x7fff001fec50 = v5938;

    // 0x141cf8f81: lea eax, [rsi + rcx]
    *(bytes<0>*)<sym> = t821;

    // 0x141cf8f84: add eax, 8
    *(bytes<0>*)<sym> = t822;

    // 0x141cf8f87: and eax, r9d
    *(bytes<0>*)<sym> = t823;

    // 0x141cf8f8a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t824;
    *(uint8_t*)0x7fff001fee2e = t825;
    *(uint8_t*)0x7fff001fee2d = t826;
    *(uint8_t*)0x7fff001fee2c = t827;
    *(uint8_t*)0x7fff001fee2b = t828;
    *(uint8_t*)0x7fff001fee2a = t829;
    *(uint8_t*)0x7fff001fee29 = t830;
    *(uint64_t*)0x7fff001fee28 = v5969;

    // 0x141cf8f95: mov r10d, r9d
    *(bytes<0>*)<sym> = t831;

    // 0x141cf8f9d: and r10d, esi
    *(bytes<0>*)<sym> = t832;

    // 0x141cf8fa0: and r9d, r11d
    *(bytes<0>*)<sym> = t833;

    // 0x141cf8faa: imul eax, r9d
    *(bytes<0>*)<sym> = t834;

    // 0x141cf8fae: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t835;
    *(uint8_t*)0x7fff001fedae = t836;
    *(uint8_t*)0x7fff001fedad = t837;
    *(uint8_t*)0x7fff001fedac = t838;
    *(uint8_t*)0x7fff001fedab = t839;
    *(uint8_t*)0x7fff001fedaa = t840;
    *(uint8_t*)0x7fff001feda9 = t841;
    *(uint64_t*)0x7fff001feda8 = v6029;

    // 0x141cf8fb5: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t842;
    *(uint8_t*)0x7fff001fed56 = t843;
    *(uint8_t*)0x7fff001fed55 = t844;
    *(uint8_t*)0x7fff001fed54 = t845;
    *(uint8_t*)0x7fff001fed53 = t846;
    *(uint8_t*)0x7fff001fed52 = t847;
    *(uint8_t*)0x7fff001fed51 = t848;
    *(uint64_t*)0x7fff001fed50 = v6010;

    // 0x141cf8fc3: add r12d, eax
    *(bytes<0>*)<sym> = t849;

    // 0x141cf8fca: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6066;

    // 0x141cf8fe1: mov dword ptr [rbp - 0x1c], r14d
    *(uint8_t*)0x7fff001fee17 = t850;
    *(uint8_t*)0x7fff001fee16 = t851;
    *(uint8_t*)0x7fff001fee15 = t852;
    *(uint8_t*)0x7fff001fee14 = t853;
    *(uint32_t*)0x7fff001fee14 = v5778;

    // 0x141cf8fe5: imul eax, r14d
    *(bytes<0>*)<sym> = t854;

    // 0x141cf8fe9: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = t855;
    *(uint8_t*)0x7fff001fed4a = t856;
    *(uint8_t*)0x7fff001fed49 = t857;
    *(uint32_t*)0x7fff001fed48 = v6120;

    // 0x141cf8ff6: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = t858;
    *(uint8_t*)0x7fff001fedba = t859;
    *(uint8_t*)0x7fff001fedb9 = t860;
    *(uint32_t*)0x7fff001fedb8 = v5875;

    // 0x141cf8ff9: imul eax, ebx
    *(bytes<0>*)<sym> = t861;

    // 0x141cf8ffc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t862;
    *(uint8_t*)0x7fff001fed46 = t863;
    *(uint8_t*)0x7fff001fed45 = t864;
    *(uint8_t*)0x7fff001fed44 = t865;
    *(uint8_t*)0x7fff001fed43 = t866;
    *(uint8_t*)0x7fff001fed42 = t867;
    *(uint8_t*)0x7fff001fed41 = t868;
    *(uint64_t*)0x7fff001fed40 = v6144;

    // 0x141cf9009: imul edx, r8d
    *(bytes<0>*)<sym> = t869;

    // 0x141cf900d: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = t870;
    *(uint8_t*)0x7fff001fedda = t871;
    *(uint8_t*)0x7fff001fedd9 = t872;
    *(uint32_t*)0x7fff001fedd8 = v6173;

    // 0x141cf9013: shl r11d, 0xc
    *(bytes<0>*)<sym> = t873;

    // 0x141cf9017: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = t874;
    *(uint8_t*)0x7fff001fec26 = t875;
    *(uint8_t*)0x7fff001fec25 = t876;
    *(uint8_t*)0x7fff001fec24 = t877;
    *(uint8_t*)0x7fff001fec23 = t878;
    *(uint8_t*)0x7fff001fec22 = t879;
    *(uint8_t*)0x7fff001fec21 = t880;
    *(uint64_t*)0x7fff001fec20 = v6188;

    // 0x141cf9021: imul r8d, r9d
    *(bytes<0>*)<sym> = t881;

    // 0x141cf9025: mov dword ptr [rbp - 0xb0], r8d
    *(uint8_t*)0x7fff001fed83 = t882;
    *(uint8_t*)0x7fff001fed82 = t883;
    *(uint8_t*)0x7fff001fed81 = t884;
    *(uint32_t*)0x7fff001fed80 = v6208;

    // 0x141cf902f: shl edx, 0xc
    *(bytes<0>*)<sym> = t885;

    // 0x141cf9032: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t886;
    *(uint8_t*)0x7fff001fec1e = t887;
    *(uint8_t*)0x7fff001fec1d = t888;
    *(uint8_t*)0x7fff001fec1c = t889;
    *(uint8_t*)0x7fff001fec1b = t890;
    *(uint8_t*)0x7fff001fec1a = t891;
    *(uint8_t*)0x7fff001fec19 = t892;
    *(uint64_t*)0x7fff001fec18 = v6223;

    // 0x141cf9039: imul esi, ebx
    *(bytes<0>*)<sym> = t893;

    // 0x141cf903c: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = t894;
    *(uint8_t*)0x7fff001fede2 = t895;
    *(uint8_t*)0x7fff001fede1 = t896;
    *(uint32_t*)0x7fff001fede0 = v6241;

    // 0x141cf9042: shl r14d, 0xc
    *(bytes<0>*)<sym> = t897;

    // 0x141cf904a: shr r8d, 0xc
    *(bytes<0>*)<sym> = t898;

    // 0x141cf904e: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t899;
    *(uint8_t*)0x7fff001fedfe = t900;
    *(uint8_t*)0x7fff001fedfd = t901;
    *(uint8_t*)0x7fff001fedfc = t902;
    *(uint8_t*)0x7fff001fedfb = t903;
    *(uint8_t*)0x7fff001fedfa = t904;
    *(uint8_t*)0x7fff001fedf9 = t905;
    *(uint64_t*)0x7fff001fedf8 = v6266;

    // 0x141cf9052: shr r10d, 0xc
    *(bytes<0>*)<sym> = t906;

    // 0x141cf9056: mov dword ptr [rbp - 0x80], r10d
    *(uint8_t*)0x7fff001fedb3 = t907;
    *(uint8_t*)0x7fff001fedb2 = t908;
    *(uint8_t*)0x7fff001fedb1 = t909;
    *(uint32_t*)0x7fff001fedb0 = v6284;

    // 0x141cf905a: imul edi, r10d
    *(bytes<0>*)<sym> = t910;

    // 0x141cf905e: mov dword ptr [rbp - 0x14], edi
    *(uint8_t*)0x7fff001fee1f = t911;
    *(uint8_t*)0x7fff001fee1e = t912;
    *(uint8_t*)0x7fff001fee1d = t913;
    *(uint8_t*)0x7fff001fee1c = t914;
    *(uint32_t*)0x7fff001fee1c = v6299;

    // 0x141cf9063: shl eax, 0xc
    *(bytes<0>*)<sym> = t915;

    // 0x141cf9069: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t916;
    *(uint8_t*)0x7fff001fec2e = t917;
    *(uint8_t*)0x7fff001fec2d = t918;
    *(uint8_t*)0x7fff001fec2c = t919;
    *(uint8_t*)0x7fff001fec2b = t920;
    *(uint8_t*)0x7fff001fec2a = t921;
    *(uint8_t*)0x7fff001fec29 = t922;
    *(uint64_t*)0x7fff001fec28 = v6314;

    // 0x141cf9070: shr r13d, 0xc
    *(bytes<0>*)<sym> = t923;

    // 0x141cf9076: cmp dword ptr [rbp - 0x100], r15d
    *(bytes<0>*)<sym> = t924;

    // 0x141cf9080: mov esi, eax
    *(bytes<0>*)<sym> = t925;

    // 0x141cf9087: and ecx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x141cf908b: cmp r15d, ecx
    *(bytes<0>*)<sym> = t927;

    // 0x141cf9091: mov r10d, eax
    *(bytes<0>*)<sym> = t928;

    // 0x141cf909d: cmp dword ptr [rbp - 0x98], ecx
    *(bytes<0>*)<sym> = t929;

    // 0x141cf90b0: add ecx, r12d
    *(bytes<0>*)<sym> = t930;

    // 0x141cf90b9: add ecx, ebx
    *(bytes<0>*)<sym> = t931;

    // 0x141cf90bb: lea r15d, [rdx + r8]
    *(bytes<0>*)<sym> = t932;

    // 0x141cf90bf: add ecx, r15d
    *(bytes<0>*)<sym> = t933;

    // 0x141cf90c2: add edi, r13d
    *(bytes<0>*)<sym> = t934;

    // 0x141cf90c5: add edi, r11d
    *(bytes<0>*)<sym> = t935;

    // 0x141cf90c8: add ecx, edi
    *(bytes<0>*)<sym> = t936;

    // 0x141cf90ca: add ecx, r14d
    *(bytes<0>*)<sym> = t937;

    // 0x141cf90d0: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = t938;
    *(uint32_t*)0x7fff001fec68 = v6359;

    // 0x141cf90d6: add ecx, esi
    *(bytes<0>*)<sym> = t939;

    // 0x141cf90db: mov dword ptr [rbp - 0x1c4], r10d
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = t940;
    *(uint32_t*)0x7fff001fec6c = v6389;

    // 0x141cf90e2: add ecx, r10d
    *(bytes<0>*)<sym> = t941;

    // 0x141cf90e5: add ecx, eax
    *(bytes<0>*)<sym> = t942;

    // 0x141cf90ed: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t943;
    *(uint8_t*)0x7fff001fecae = t944;
    *(uint8_t*)0x7fff001fecad = t945;
    *(uint8_t*)0x7fff001fecac = t946;
    *(uint8_t*)0x7fff001fecab = t947;
    *(uint8_t*)0x7fff001fecaa = t948;
    *(uint8_t*)0x7fff001feca9 = t949;
    *(uint64_t*)0x7fff001feca8 = v6520;

    // 0x141cf90f9: and r10d, ecx
    *(bytes<0>*)<sym> = t950;

    // 0x141cf9102: cmp r9d, 8
    *(bytes<0>*)<sym> = t951;

    // 0x141cf9109: add esi, ecx
    *(bytes<0>*)<sym> = t952;

    // 0x141cf9115: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t953;
    *(uint8_t*)0x7fff001fee2e = t954;
    *(uint8_t*)0x7fff001fee2d = t955;
    *(uint8_t*)0x7fff001fee2c = t956;
    *(uint8_t*)0x7fff001fee2b = t957;
    *(uint8_t*)0x7fff001fee2a = t958;
    *(uint8_t*)0x7fff001fee29 = t959;
    *(uint64_t*)0x7fff001fee28 = v6590;

    // 0x141cf911c: cmp dword ptr [rbp - 0xa0], r10d
    *(bytes<0>*)<sym> = t960;

    // 0x141cf912e: lea r10d, [r12 + r9]
    *(bytes<0>*)<sym> = t961;

    // 0x141cf9132: add r10d, ebx
    *(bytes<0>*)<sym> = t962;

    // 0x141cf9135: add r10d, r15d
    *(bytes<0>*)<sym> = t963;

    // 0x141cf9138: add r10d, edi
    *(bytes<0>*)<sym> = t964;

    // 0x141cf913b: add r10d, r14d
    *(bytes<0>*)<sym> = t965;

    // 0x141cf913e: add r10d, r11d
    *(bytes<0>*)<sym> = t966;

    // 0x141cf9141: add r10d, edx
    *(bytes<0>*)<sym> = t967;

    // 0x141cf914c: and edx, edi
    *(bytes<0>*)<sym> = t968;

    // 0x141cf914e: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = t969;
    *(uint8_t*)0x7fff001fed9a = t970;
    *(uint8_t*)0x7fff001fed99 = t971;
    *(uint32_t*)0x7fff001fed98 = v6688;

    // 0x141cf9154: add r10d, eax
    *(bytes<0>*)<sym> = t972;

    // 0x141cf915a: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t973;

    // 0x141cf9165: and r12d, eax
    *(bytes<0>*)<sym> = t974;

    // 0x141cf9168: or r12d, r8d
    *(bytes<0>*)<sym> = t975;

    // 0x141cf916b: add r12d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t976;

    // 0x141cf9174: test esi, 0xffffff
    *(bytes<0>*)<sym> = t977;

    // 0x141cf917d: and eax, ecx
    *(bytes<0>*)<sym> = t978;

    // 0x141cf917f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t979;
    *(uint8_t*)0x7fff001fed36 = t980;
    *(uint8_t*)0x7fff001fed35 = t981;
    *(uint8_t*)0x7fff001fed34 = t982;
    *(uint8_t*)0x7fff001fed33 = t983;
    *(uint8_t*)0x7fff001fed32 = t984;
    *(uint8_t*)0x7fff001fed31 = t985;
    *(uint64_t*)0x7fff001fed30 = v6770;

    // 0x141cf9194: mov edx, ecx
    *(bytes<0>*)<sym> = t986;

    // 0x141cf919b: and edx, eax
    *(bytes<0>*)<sym> = t987;

    // 0x141cf91a4: imul eax, edx
    *(bytes<0>*)<sym> = t988;

    // 0x141cf91a7: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = t989;
    *(uint8_t*)0x7fff001fec72 = t990;
    *(uint8_t*)0x7fff001fec71 = t991;
    *(uint8_t*)0x7fff001fec70 = t992;
    *(uint32_t*)0x7fff001fec70 = v6816;

    // 0x141cf91ad: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = t993;
    *(uint8_t*)0x7fff001fed8a = t994;
    *(uint8_t*)0x7fff001fed89 = t995;
    *(uint32_t*)0x7fff001fed88 = v6804;

    // 0x141cf91be: imul ebx, r11d
    *(bytes<0>*)<sym> = t996;

    // 0x141cf91cc: imul edi, r8d
    *(bytes<0>*)<sym> = t997;

    // 0x141cf91d0: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = t998;
    *(uint8_t*)0x7fff001fedf2 = t999;
    *(uint8_t*)0x7fff001fedf1 = t1000;
    *(uint32_t*)0x7fff001fedf0 = v6850;

    // 0x141cf91db: imul eax, edi
    *(bytes<0>*)<sym> = t1001;

    // 0x141cf91de: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = t1002;
    *(uint8_t*)0x7fff001fec76 = t1003;
    *(uint8_t*)0x7fff001fec75 = t1004;
    *(uint8_t*)0x7fff001fec74 = t1005;
    *(uint32_t*)0x7fff001fec74 = v6868;

    // 0x141cf91e4: shr dword ptr [rbp - 0x58], 0xc
    *(uint8_t*)0x7fff001feddb = t1006;
    *(uint8_t*)0x7fff001fedda = t1007;
    *(uint8_t*)0x7fff001fedd9 = t1008;
    *(uint32_t*)0x7fff001fedd8 = t1009;

    // 0x141cf91e8: shr dword ptr [rbp - 0x50], 0xc
    *(uint8_t*)0x7fff001fede3 = t1010;
    *(uint8_t*)0x7fff001fede2 = t1011;
    *(uint8_t*)0x7fff001fede1 = t1012;
    *(uint32_t*)0x7fff001fede0 = t1013;

    // 0x141cf91ec: shr dword ptr [rbp - 0xb0], 0xc
    *(uint8_t*)0x7fff001fed83 = t1014;
    *(uint8_t*)0x7fff001fed82 = t1015;
    *(uint8_t*)0x7fff001fed81 = t1016;
    *(uint32_t*)0x7fff001fed80 = t1017;

    // 0x141cf91f3: imul r10d, edx
    *(bytes<0>*)<sym> = t1018;

    // 0x141cf91f7: mov dword ptr [rbp - 0x10], r10d
    *(uint8_t*)0x7fff001fee23 = t1019;
    *(uint8_t*)0x7fff001fee22 = t1020;
    *(uint8_t*)0x7fff001fee21 = t1021;
    *(uint32_t*)0x7fff001fee20 = v6916;

    // 0x141cf91fb: shr dword ptr [rbp - 0x14], 0xc
    *(uint8_t*)0x7fff001fee1f = t1022;
    *(uint8_t*)0x7fff001fee1e = t1023;
    *(uint8_t*)0x7fff001fee1d = t1024;
    *(uint8_t*)0x7fff001fee1c = t1025;
    *(uint32_t*)0x7fff001fee1c = t1026;

    // 0x141cf9203: imul edx, r11d
    *(bytes<0>*)<sym> = t1027;

    // 0x141cf9207: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1028;
    *(uint8_t*)0x7fff001fedee = t1029;
    *(uint8_t*)0x7fff001feded = t1030;
    *(uint8_t*)0x7fff001fedec = t1031;
    *(uint8_t*)0x7fff001fedeb = t1032;
    *(uint8_t*)0x7fff001fedea = t1033;
    *(uint8_t*)0x7fff001fede9 = t1034;
    *(uint64_t*)0x7fff001fede8 = v6943;

    // 0x141cf9220: imul edx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t1035;

    // 0x141cf9224: shr ecx, 0xc
    *(bytes<0>*)<sym> = t1036;

    // 0x141cf9227: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t1037;
    *(uint8_t*)0x7fff001fed96 = t1038;
    *(uint8_t*)0x7fff001fed95 = t1039;
    *(uint8_t*)0x7fff001fed94 = t1040;
    *(uint8_t*)0x7fff001fed93 = t1041;
    *(uint8_t*)0x7fff001fed92 = t1042;
    *(uint8_t*)0x7fff001fed91 = t1043;
    *(uint64_t*)0x7fff001fed90 = v6984;

    // 0x141cf922e: imul r15d, ecx
    *(bytes<0>*)<sym> = t1044;

    // 0x141cf9232: mov dword ptr [rbp - 0x28], r15d
    *(uint8_t*)0x7fff001fee0b = t1045;
    *(uint8_t*)0x7fff001fee0a = t1046;
    *(uint8_t*)0x7fff001fee09 = t1047;
    *(uint32_t*)0x7fff001fee08 = v7002;

    // 0x141cf9236: imul esi, r8d
    *(bytes<0>*)<sym> = t1048;

    // 0x141cf923a: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t1049;
    *(uint8_t*)0x7fff001fee02 = t1050;
    *(uint8_t*)0x7fff001fee01 = t1051;
    *(uint32_t*)0x7fff001fee00 = v7014;

    // 0x141cf9243: imul eax, r9d
    *(bytes<0>*)<sym> = t1052;

    // 0x141cf9247: imul r11d, edi
    *(bytes<0>*)<sym> = t1053;

    // 0x141cf925c: add edi, r9d
    *(bytes<0>*)<sym> = t1054;

    // 0x141cf9267: and ecx, r11d
    *(bytes<0>*)<sym> = t1055;

    // 0x141cf926c: cmp r9d, ecx
    *(bytes<0>*)<sym> = t1056;

    // 0x141cf9273: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = t1057;

    // 0x141cf9279: add edi, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t1058;

    // 0x141cf9286: add r14d, r15d
    *(bytes<0>*)<sym> = t1059;

    // 0x141cf928c: and r10d, r11d
    *(bytes<0>*)<sym> = t1060;

    // 0x141cf9296: lea r9d, [r14 + rsi]
    *(bytes<0>*)<sym> = t1061;

    // 0x141cf929a: and r9d, r11d
    *(bytes<0>*)<sym> = t1062;

    // 0x141cf929d: and edi, r11d
    *(bytes<0>*)<sym> = t1063;

    // 0x141cf92a3: cmp ecx, edi
    *(bytes<0>*)<sym> = t1064;

    // 0x141cf92ad: add ecx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t1065;

    // 0x141cf92b3: add ecx, r14d
    *(bytes<0>*)<sym> = t1066;

    // 0x141cf92b6: add r13d, esi
    *(bytes<0>*)<sym> = t1067;

    // 0x141cf92b9: add r13d, ecx
    *(bytes<0>*)<sym> = t1068;

    // 0x141cf92bc: add r13d, dword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = t1069;

    // 0x141cf92c3: add r13d, dword ptr [rbp - 0x1c4]
    *(bytes<0>*)<sym> = t1070;

    // 0x141cf92cf: and r13d, ecx
    *(bytes<0>*)<sym> = t1071;

    // 0x141cf92d5: cmp r9d, r13d
    *(bytes<0>*)<sym> = t1072;

    // 0x141cf92df: add ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1073;

    // 0x141cf92e2: add ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1074;

    // 0x141cf92e5: add eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1075;

    // 0x141cf92e8: add eax, r8d
    *(bytes<0>*)<sym> = t1076;

    // 0x141cf92eb: add eax, ecx
    *(bytes<0>*)<sym> = t1077;

    // 0x141cf92ed: add ebx, dword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = t1078;

    // 0x141cf92f3: add ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1079;

    // 0x141cf92f6: mov ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t1017;

    // 0x141cf92fc: add ecx, dword ptr [rbp - 0x1bc]
    *(bytes<0>*)<sym> = t1080;

    // 0x141cf9302: add ecx, ebx
    *(bytes<0>*)<sym> = t1081;

    // 0x141cf9304: mov r8d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t1026;

    // 0x141cf9308: add r8d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1082;

    // 0x141cf930c: add r8d, ecx
    *(bytes<0>*)<sym> = t1083;

    // 0x141cf930f: add edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1084;

    // 0x141cf9312: add edx, r8d
    *(bytes<0>*)<sym> = t1085;

    // 0x141cf9315: shl eax, 0xc
    *(bytes<0>*)<sym> = t1086;

    // 0x141cf9318: cmp r10d, r15d
    *(bytes<0>*)<sym> = t1087;

    // 0x141cf931b: adc edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1088;

    // 0x141cf9321: cmp r9d, r10d
    *(bytes<0>*)<sym> = t1089;

    // 0x141cf9324: adc r11d, edx
    *(bytes<0>*)<sym> = t1090;

    // 0x141cf9327: add r11d, eax
    *(bytes<0>*)<sym> = t1091;

    // 0x141cf932a: cmp dword ptr [rbp - 0x98], edi
    *(bytes<0>*)<sym> = t1092;

    // 0x141cf9330: adc r11d, r14d
    *(bytes<0>*)<sym> = t1093;

    // 0x141cf9333: add r11d, r12d
    *(bytes<0>*)<sym> = t1094;

    // 0x141cf9336: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t1095;
    *(uint8_t*)0x7fff001fedae = t1096;
    *(uint8_t*)0x7fff001fedad = t1097;
    *(uint8_t*)0x7fff001fedac = t1098;
    *(uint8_t*)0x7fff001fedab = t1099;
    *(uint8_t*)0x7fff001fedaa = t1100;
    *(uint8_t*)0x7fff001feda9 = t1101;
    *(uint64_t*)0x7fff001feda8 = v7441;

    // 0x141cf9344: add eax, r11d
    *(bytes<0>*)<sym> = t1102;

    // 0x141cf93dc: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v7612;

    // 0x141cf93f5: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t1103;
    *(uint8_t*)0x7fff001fee26 = t1104;
    *(uint8_t*)0x7fff001fee25 = t1105;
    *(uint8_t*)0x7fff001fee24 = t1106;
    *(uint8_t*)0x7fff001fee23 = t1107;
    *(uint8_t*)0x7fff001fee22 = t1108;
    *(uint8_t*)0x7fff001fee21 = t1109;
    *(uint64_t*)0x7fff001fee20 = v7647;

    // 0x141cf9459: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t1110;
    *(uint8_t*)0x7fff001fedee = t1111;
    *(uint8_t*)0x7fff001feded = t1112;
    *(uint8_t*)0x7fff001fedec = t1113;
    *(uint8_t*)0x7fff001fedeb = t1114;
    *(uint8_t*)0x7fff001fedea = t1115;
    *(uint8_t*)0x7fff001fede9 = t1116;
    *(uint64_t*)0x7fff001fede8 = v7770;

    // 0x141cf94d5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7878;

    // 0x141cf951e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t1117;
    *(uint8_t*)0x7fff001fedf6 = t1118;
    *(uint8_t*)0x7fff001fedf5 = t1119;
    *(uint8_t*)0x7fff001fedf4 = t1120;
    *(uint8_t*)0x7fff001fedf3 = t1121;
    *(uint8_t*)0x7fff001fedf2 = t1122;
    *(uint8_t*)0x7fff001fedf1 = t1123;
    *(uint64_t*)0x7fff001fedf0 = v8007;

    // 0x141cf9542: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xfe;
    *(uint8_t*)0x7fff001fed43 = 0xbf;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xc2;
    *(uint64_t*)0x7fff001fed40 = v8037;

    // 0x141cf956f: cmp r11, rdx
    *(bytes<0>*)<sym> = v7853;

    // 0x141cf9575: cmp r9, rdx
    *(bytes<0>*)<sym> = v8067;

    // 0x141cf957b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8117;

    // 0x141cf95a1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf95a9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cf95bf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xaf;
    *(uint8_t*)0x7fff001fed9e = 0x80;
    *(uint8_t*)0x7fff001fed9d = 0x68;
    *(uint8_t*)0x7fff001fed9c = 0x9b;
    *(uint8_t*)0x7fff001fed9b = 0x3e;
    *(uint8_t*)0x7fff001fed9a = 0xaf;
    *(uint8_t*)0x7fff001fed99 = 0xcd;
    *(uint64_t*)0x7fff001fed98 = v8231;

    // 0x141cf9615: cmp rcx, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t1124;

    // 0x141cf9619: adc edi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t1125;

    // 0x141cf963b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1126;
    *(uint8_t*)0x7fff001fedce = t1127;
    *(uint8_t*)0x7fff001fedcd = t1128;
    *(uint8_t*)0x7fff001fedcc = t1129;
    *(uint8_t*)0x7fff001fedcb = t1130;
    *(uint8_t*)0x7fff001fedca = t1131;
    *(uint8_t*)0x7fff001fedc9 = t1132;
    *(uint64_t*)0x7fff001fedc8 = v8385;

    // 0x141cf964b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t1133;
    *(uint8_t*)0x7fff001fee2e = t1134;
    *(uint8_t*)0x7fff001fee2d = t1135;
    *(uint8_t*)0x7fff001fee2c = t1136;
    *(uint8_t*)0x7fff001fee2b = t1137;
    *(uint8_t*)0x7fff001fee2a = t1138;
    *(uint8_t*)0x7fff001fee29 = t1139;
    *(uint64_t*)0x7fff001fee28 = v8414;

    // 0x141cf969e: cmp di, r8w
    *(bytes<0>*)<sym> = 0xfb7;

    // 0x141cf96ad: cmp bx, dx
    *(bytes<0>*)<sym> = 0x1b1b;

    // 0x141cf96c7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x4f;
    *(uint8_t*)0x7fff001fed0a = 0x63;
    *(uint8_t*)0x7fff001fed09 = 0x6f;
    *(uint64_t*)0x7fff001fed08 = v8599;

    // 0x141cf96f1: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x4;
    *(uint32_t*)0x7fff001fec78 = 0x400;

    // 0x141cf9725: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8703;

    // 0x141cf9731: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v8301;

    // 0x141cf9775: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x10;
    *(uint8_t*)0x7fff001fed4e = 0x27;
    *(uint8_t*)0x7fff001fed4d = 0x75;
    *(uint8_t*)0x7fff001fed4c = 0x26;
    *(uint8_t*)0x7fff001fed4b = 0xfb;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v8786;

    // 0x141cf9858: cmp r9, rcx
    *(bytes<0>*)<sym> = t1140;

    // 0x141cf9863: and ecx, edi
    *(bytes<0>*)<sym> = t1141;

    // 0x141cf9868: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1142;
    *(uint8_t*)0x7fff001fed5e = t1143;
    *(uint8_t*)0x7fff001fed5d = t1144;
    *(uint8_t*)0x7fff001fed5c = t1145;
    *(uint8_t*)0x7fff001fed5b = t1146;
    *(uint8_t*)0x7fff001fed5a = t1147;
    *(uint8_t*)0x7fff001fed59 = t1148;
    *(uint64_t*)0x7fff001fed58 = v9058;

    // 0x141cf989e: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t1149;
    *(uint8_t*)0x7fff001fecf6 = t1150;
    *(uint8_t*)0x7fff001fecf5 = t1151;
    *(uint8_t*)0x7fff001fecf4 = t1152;
    *(uint8_t*)0x7fff001fecf3 = t1153;
    *(uint8_t*)0x7fff001fecf2 = t1154;
    *(uint8_t*)0x7fff001fecf1 = t1155;
    *(uint64_t*)0x7fff001fecf0 = v9129;

    // 0x141cf9931: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x7e;
    *(uint8_t*)0x7fff001fedd6 = 0xc;
    *(uint8_t*)0x7fff001fedd5 = 0x6;
    *(uint8_t*)0x7fff001fedd4 = 0x89;
    *(uint64_t*)0x7fff001fedd0 = v9292;

    // 0x141cf9974: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9372;

    // 0x141cf9992: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9411;

    // 0x141cf99af: movzx eax, cl
    *(bytes<0>*)<sym> = t1156;
    *(bytes<0>*)<sym> = t1157;

    // 0x141cf99b2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1158;
    *(uint8_t*)0x7fff001fedf6 = t1159;
    *(uint8_t*)0x7fff001fedf5 = t1160;
    *(uint8_t*)0x7fff001fedf4 = t1161;
    *(uint8_t*)0x7fff001fedf3 = t1162;
    *(uint8_t*)0x7fff001fedf2 = t1163;
    *(uint8_t*)0x7fff001fedf1 = t1164;
    *(uint64_t*)0x7fff001fedf0 = v9456;

    // 0x141cf99c7: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t1165;
    *(uint8_t*)0x7fff001fee26 = t1166;
    *(uint8_t*)0x7fff001fee25 = t1167;
    *(uint8_t*)0x7fff001fee24 = t1168;
    *(uint8_t*)0x7fff001fee23 = t1169;
    *(uint8_t*)0x7fff001fee22 = t1170;
    *(uint8_t*)0x7fff001fee21 = t1171;
    *(uint64_t*)0x7fff001fee20 = v9469;

    // 0x141cf9a06: mov byte ptr [r8 + rcx], r13b
    *(uint8_t*)0x7fff001fec78 = 0xb7;

    // 0x141cf9a26: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x6;
    *(uint8_t*)0x7fff001fee2e = 0xe9;
    *(uint8_t*)0x7fff001fee2d = 0x7e;
    *(uint8_t*)0x7fff001fee2c = 0xf3;
    *(uint64_t*)0x7fff001fee28 = v9589;

    // 0x141cf9a5b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9653;

    // 0x141cf9a69: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x61;
    *(uint8_t*)0x7fff001fecee = 0xa7;
    *(uint8_t*)0x7fff001feced = 0xe;
    *(uint8_t*)0x7fff001fecec = 0xe8;
    *(uint8_t*)0x7fff001feceb = 0x12;
    *(uint8_t*)0x7fff001fecea = 0x69;
    *(uint8_t*)0x7fff001fece9 = 0xd7;
    *(uint64_t*)0x7fff001fece8 = v9682;

    // 0x141cf9b67: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9962;

    // 0x141cf9bb1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdb44d57a2a325eac;

    // 0x141cf9bf0: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x9b;
    *(uint8_t*)0x7fff001fecfe = 0xce;
    *(uint8_t*)0x7fff001fecfd = 0x9d;
    *(uint8_t*)0x7fff001fecfc = 0xfc;
    *(uint8_t*)0x7fff001fecfb = 0x2;
    *(uint8_t*)0x7fff001fecfa = 0x33;
    *(uint8_t*)0x7fff001fecf9 = 0x85;
    *(uint64_t*)0x7fff001fecf8 = v10127;

    // 0x141cf9c3b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1172;
    *(uint8_t*)0x7fff001fee26 = t1173;
    *(uint8_t*)0x7fff001fee25 = t1174;
    *(uint8_t*)0x7fff001fee24 = t1175;
    *(uint8_t*)0x7fff001fee23 = t1176;
    *(uint8_t*)0x7fff001fee22 = t1177;
    *(uint8_t*)0x7fff001fee21 = t1178;
    *(uint64_t*)0x7fff001fee20 = v10237;

    // 0x141cf9c74: mov edx, edi
    *(bytes<0>*)<sym> = t1179;

    // 0x141cf9cc9: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t1180;
    *(uint8_t*)0x7fff001fec9e = t1181;
    *(uint8_t*)0x7fff001fec9d = t1182;
    *(uint8_t*)0x7fff001fec9c = t1183;
    *(uint8_t*)0x7fff001fec9b = t1184;
    *(uint8_t*)0x7fff001fec9a = t1185;
    *(uint8_t*)0x7fff001fec99 = t1186;
    *(uint64_t*)0x7fff001fec98 = v10429;

    // 0x141cf9ce5: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10076;

    // 0x141cf9cf2: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10482;

    // 0x141cf9d18: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t1187;
    *(uint8_t*)0x7fff001fecd6 = t1188;
    *(uint8_t*)0x7fff001fecd5 = t1189;
    *(uint8_t*)0x7fff001fecd4 = t1190;
    *(uint8_t*)0x7fff001fecd3 = t1191;
    *(uint8_t*)0x7fff001fecd2 = t1192;
    *(uint8_t*)0x7fff001fecd1 = t1193;
    *(uint64_t*)0x7fff001fecd0 = v10534;

    // 0x141cf9d45: movzx ecx, al
    *(bytes<0>*)<sym> = t1194;
    *(bytes<0>*)<sym> = t1195;

    // 0x141cf9d55: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t1196;
    *(uint8_t*)0x7fff001feca6 = t1197;
    *(uint8_t*)0x7fff001feca5 = t1198;
    *(uint8_t*)0x7fff001feca4 = t1199;
    *(uint8_t*)0x7fff001feca3 = t1200;
    *(uint8_t*)0x7fff001feca2 = t1201;
    *(uint8_t*)0x7fff001feca1 = t1202;
    *(uint64_t*)0x7fff001feca0 = v10625;

    // 0x141cf9d5f: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t1203;
    *(uint8_t*)0x7fff001fece6 = t1204;
    *(uint8_t*)0x7fff001fece5 = t1205;
    *(uint8_t*)0x7fff001fece4 = t1206;
    *(uint8_t*)0x7fff001fece3 = t1207;
    *(uint8_t*)0x7fff001fece2 = t1208;
    *(uint8_t*)0x7fff001fece1 = t1209;
    *(uint64_t*)0x7fff001fece0 = v10644;

    // 0x141cf9d77: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t1210;
    *(uint8_t*)0x7fff001fecce = t1211;
    *(uint8_t*)0x7fff001feccd = t1212;
    *(uint8_t*)0x7fff001feccc = t1213;
    *(uint8_t*)0x7fff001feccb = t1214;
    *(uint8_t*)0x7fff001fecca = t1215;
    *(uint8_t*)0x7fff001fecc9 = t1216;
    *(uint64_t*)0x7fff001fecc8 = v10612;

    // 0x141cf9d93: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1217;
    *(uint8_t*)0x7fff001fed16 = t1218;
    *(uint8_t*)0x7fff001fed15 = t1219;
    *(uint8_t*)0x7fff001fed14 = t1220;
    *(uint8_t*)0x7fff001fed13 = t1221;
    *(uint8_t*)0x7fff001fed12 = t1222;
    *(uint8_t*)0x7fff001fed11 = t1223;
    *(uint64_t*)0x7fff001fed10 = v10692;

    // 0x141cf9dd2: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t1224;
    *(uint8_t*)0x7fff001fecc6 = t1225;
    *(uint8_t*)0x7fff001fecc5 = t1226;
    *(uint8_t*)0x7fff001fecc4 = t1227;
    *(uint8_t*)0x7fff001fecc3 = t1228;
    *(uint8_t*)0x7fff001fecc2 = t1229;
    *(uint8_t*)0x7fff001fecc1 = t1230;
    *(uint64_t*)0x7fff001fecc0 = v10750;

    // 0x141cf9e0c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t1231;
    *(uint8_t*)0x7fff001fecde = t1232;
    *(uint8_t*)0x7fff001fecdd = t1233;
    *(uint8_t*)0x7fff001fecdc = t1234;
    *(uint8_t*)0x7fff001fecdb = t1235;
    *(uint8_t*)0x7fff001fecda = t1236;
    *(uint8_t*)0x7fff001fecd9 = t1237;
    *(uint64_t*)0x7fff001fecd8 = v10792;

    // 0x141cf9e3f: imul ebx, r13d
    *(bytes<0>*)<sym> = t1238;

    // 0x141cf9e4a: imul ecx, r9d
    *(bytes<0>*)<sym> = t1239;

    // 0x141cf9e51: shl r11d, 0xc
    *(bytes<0>*)<sym> = t1240;

    // 0x141cf9e55: add r11d, ebx
    *(bytes<0>*)<sym> = t1241;

    // 0x141cf9e5d: imul edx, r13d
    *(bytes<0>*)<sym> = t1242;

    // 0x141cf9e61: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1243;
    *(uint8_t*)0x7fff001fee06 = t1244;
    *(uint8_t*)0x7fff001fee05 = t1245;
    *(uint8_t*)0x7fff001fee04 = t1246;
    *(uint8_t*)0x7fff001fee03 = t1247;
    *(uint8_t*)0x7fff001fee02 = t1248;
    *(uint8_t*)0x7fff001fee01 = t1249;
    *(uint64_t*)0x7fff001fee00 = v10882;

    // 0x141cf9e65: shl edx, 0xc
    *(bytes<0>*)<sym> = t1250;

    // 0x141cf9e68: add edx, r11d
    *(bytes<0>*)<sym> = t1251;

    // 0x141cf9e70: and r11d, eax
    *(bytes<0>*)<sym> = t1252;

    // 0x141cf9e73: and edx, eax
    *(bytes<0>*)<sym> = t1253;

    // 0x141cf9e7c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x70;
    *(uint8_t*)0x7fff001fed2b = 0xc0;
    *(uint8_t*)0x7fff001fed2a = 0xe5;
    *(uint8_t*)0x7fff001fed29 = 0x92;
    *(uint64_t*)0x7fff001fed28 = v10934;

    // 0x141cf9e8d: imul esi, r13d
    *(bytes<0>*)<sym> = t1254;

    // 0x141cf9e91: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = t1255;
    *(uint8_t*)0x7fff001fedfa = t1256;
    *(uint8_t*)0x7fff001fedf9 = t1257;
    *(uint32_t*)0x7fff001fedf8 = v10975;

    // 0x141cf9e9e: imul r14d, esi
    *(bytes<0>*)<sym> = t1258;

    // 0x141cf9ea2: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t1259;
    *(uint8_t*)0x7fff001fed86 = t1260;
    *(uint8_t*)0x7fff001fed85 = t1261;
    *(uint8_t*)0x7fff001fed84 = t1262;
    *(uint8_t*)0x7fff001fed83 = t1263;
    *(uint8_t*)0x7fff001fed82 = t1264;
    *(uint8_t*)0x7fff001fed81 = t1265;
    *(uint64_t*)0x7fff001fed80 = v10992;

    // 0x141cf9eac: imul r14d, r9d
    *(bytes<0>*)<sym> = t1266;

    // 0x141cf9eb0: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t1267;
    *(uint8_t*)0x7fff001fed7e = t1268;
    *(uint8_t*)0x7fff001fed7d = t1269;
    *(uint8_t*)0x7fff001fed7c = t1270;
    *(uint8_t*)0x7fff001fed7b = t1271;
    *(uint8_t*)0x7fff001fed7a = t1272;
    *(uint8_t*)0x7fff001fed79 = t1273;
    *(uint64_t*)0x7fff001fed78 = v11010;

    // 0x141cf9eba: imul r14d, esi
    *(bytes<0>*)<sym> = t1274;

    // 0x141cf9ebe: mov dword ptr [rbp - 0xd0], r14d
    *(uint8_t*)0x7fff001fed63 = t1275;
    *(uint8_t*)0x7fff001fed62 = t1276;
    *(uint8_t*)0x7fff001fed61 = t1277;
    *(uint32_t*)0x7fff001fed60 = v11027;

    // 0x141cf9ec8: shl esi, 0xc
    *(bytes<0>*)<sym> = t1278;

    // 0x141cf9ecb: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t1279;
    *(uint8_t*)0x7fff001fedde = t1280;
    *(uint8_t*)0x7fff001feddd = t1281;
    *(uint8_t*)0x7fff001feddc = t1282;
    *(uint8_t*)0x7fff001feddb = t1283;
    *(uint8_t*)0x7fff001fedda = t1284;
    *(uint8_t*)0x7fff001fedd9 = t1285;
    *(uint64_t*)0x7fff001fedd8 = v11042;

    // 0x141cf9edb: imul r10d, r13d
    *(bytes<0>*)<sym> = t1286;

    // 0x141cf9edf: mov dword ptr [rbp - 0x18], r10d
    *(uint8_t*)0x7fff001fee1b = t1287;
    *(uint8_t*)0x7fff001fee1a = t1288;
    *(uint8_t*)0x7fff001fee19 = t1289;
    *(uint8_t*)0x7fff001fee18 = t1290;
    *(uint32_t*)0x7fff001fee18 = v11078;

    // 0x141cf9ee6: shl esi, 0xc
    *(bytes<0>*)<sym> = t1291;

    // 0x141cf9ee9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t1292;
    *(uint8_t*)0x7fff001fede6 = t1293;
    *(uint8_t*)0x7fff001fede5 = t1294;
    *(uint8_t*)0x7fff001fede4 = t1295;
    *(uint8_t*)0x7fff001fede3 = t1296;
    *(uint8_t*)0x7fff001fede2 = t1297;
    *(uint8_t*)0x7fff001fede1 = t1298;
    *(uint64_t*)0x7fff001fede0 = v11093;

    // 0x141cf9eed: shr ecx, 0xc
    *(bytes<0>*)<sym> = t1299;

    // 0x141cf9ef0: imul eax, r9d
    *(bytes<0>*)<sym> = t1300;

    // 0x141cf9ef4: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = t1301;
    *(uint8_t*)0x7fff001fed6a = t1302;
    *(uint8_t*)0x7fff001fed69 = t1303;
    *(uint32_t*)0x7fff001fed68 = v11119;

    // 0x141cf9efd: shl r14d, 0xc
    *(bytes<0>*)<sym> = t1304;

    // 0x141cf9f04: imul esi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1305;

    // 0x141cf9f0b: shl r9d, 0xc
    *(bytes<0>*)<sym> = t1306;

    // 0x141cf9f13: shr eax, 0xc
    *(bytes<0>*)<sym> = t1307;

    // 0x141cf9f16: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1308;
    *(uint8_t*)0x7fff001fee06 = t1309;
    *(uint8_t*)0x7fff001fee05 = t1310;
    *(uint8_t*)0x7fff001fee04 = t1311;
    *(uint8_t*)0x7fff001fee03 = t1312;
    *(uint8_t*)0x7fff001fee02 = t1313;
    *(uint8_t*)0x7fff001fee01 = t1314;
    *(uint64_t*)0x7fff001fee00 = v11161;

    // 0x141cf9f1d: cmp ebx, r11d
    *(bytes<0>*)<sym> = t1315;

    // 0x141cf9f24: mov dword ptr [rbp - 0x14], r10d
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = t1316;
    *(uint32_t*)0x7fff001fee1c = t1317;

    // 0x141cf9f2b: cmp r11d, edx
    *(bytes<0>*)<sym> = t1318;

    // 0x141cf9f32: mov dword ptr [rbp - 0x110], r13d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = t1319;

    // 0x141cf9f47: lea ebx, [r10 + r11]
    *(bytes<0>*)<sym> = t1320;

    // 0x141cf9f4b: add ebx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1321;

    // 0x141cf9f52: add ebx, r10d
    *(bytes<0>*)<sym> = t1322;

    // 0x141cf9f55: add ebx, ecx
    *(bytes<0>*)<sym> = t1323;

    // 0x141cf9f57: lea r11d, [r9 + rax]
    *(bytes<0>*)<sym> = t1324;

    // 0x141cf9f5b: add r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1325;

    // 0x141cf9f5f: add r11d, ebx
    *(bytes<0>*)<sym> = t1326;

    // 0x141cf9f62: add r11d, r14d
    *(bytes<0>*)<sym> = t1327;

    // 0x141cf9f65: add r11d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t1328;

    // 0x141cf9f69: add r11d, r13d
    *(bytes<0>*)<sym> = t1329;

    // 0x141cf9f6c: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = t1330;
    *(uint8_t*)0x7fff001fedd2 = t1331;
    *(uint8_t*)0x7fff001fedd1 = t1332;
    *(uint32_t*)0x7fff001fedd0 = v11302;

    // 0x141cf9f81: imul eax, r10d
    *(bytes<0>*)<sym> = t1333;

    // 0x141cf9f85: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = t1334;
    *(uint8_t*)0x7fff001fed1a = t1335;
    *(uint8_t*)0x7fff001fed19 = t1336;
    *(uint32_t*)0x7fff001fed18 = v11336;

    // 0x141cf9f8d: imul edi, r10d
    *(bytes<0>*)<sym> = t1337;

    // 0x141cf9f91: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = t1338;
    *(uint8_t*)0x7fff001fed8a = t1339;
    *(uint8_t*)0x7fff001fed89 = t1340;
    *(uint32_t*)0x7fff001fed88 = v11350;

    // 0x141cf9f9a: imul ebx, eax
    *(bytes<0>*)<sym> = t1341;

    // 0x141cf9f9d: imul eax, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t1342;

    // 0x141cf9fa4: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t1343;
    *(uint8_t*)0x7fff001fedb2 = t1344;
    *(uint8_t*)0x7fff001fedb1 = t1345;
    *(uint32_t*)0x7fff001fedb0 = v11369;

    // 0x141cf9fa7: imul r8d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t1346;

    // 0x141cf9fbb: imul eax, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t1347;

    // 0x141cf9fbf: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = t1348;
    *(uint8_t*)0x7fff001fee16 = t1349;
    *(uint8_t*)0x7fff001fee15 = t1350;
    *(uint8_t*)0x7fff001fee14 = t1351;
    *(uint32_t*)0x7fff001fee14 = v11402;

    // 0x141cf9fcc: imul eax, edi
    *(bytes<0>*)<sym> = t1352;

    // 0x141cf9fcf: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t1353;
    *(uint8_t*)0x7fff001fee2a = t1354;
    *(uint8_t*)0x7fff001fee29 = t1355;
    *(uint32_t*)0x7fff001fee28 = v11418;

    // 0x141cf9fd8: imul eax, edi
    *(bytes<0>*)<sym> = t1356;

    // 0x141cf9fdb: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t1357;
    *(uint8_t*)0x7fff001fee0a = t1358;
    *(uint8_t*)0x7fff001fee09 = t1359;
    *(uint32_t*)0x7fff001fee08 = v11434;

    // 0x141cf9fe4: and dword ptr [rbp - 0x60], r13d
    *(uint8_t*)0x7fff001fedd3 = t1360;
    *(uint8_t*)0x7fff001fedd2 = t1361;
    *(uint8_t*)0x7fff001fedd1 = t1362;
    *(uint32_t*)0x7fff001fedd0 = t1363;

    // 0x141cf9feb: imul r10d, eax
    *(bytes<0>*)<sym> = t1364;

    // 0x141cf9fef: mov dword ptr [rbp - 0xe0], r10d
    *(uint8_t*)0x7fff001fed53 = t1365;
    *(uint8_t*)0x7fff001fed52 = t1366;
    *(uint8_t*)0x7fff001fed51 = t1367;
    *(uint32_t*)0x7fff001fed50 = v11462;

    // 0x141cf9ff6: shr dword ptr [rbp - 0xd0], 0xc
    *(uint8_t*)0x7fff001fed63 = t1368;
    *(uint8_t*)0x7fff001fed62 = t1369;
    *(uint8_t*)0x7fff001fed61 = t1370;
    *(uint32_t*)0x7fff001fed60 = t1371;

    // 0x141cf9ffd: shr dword ptr [rbp - 0x18], 0xc
    *(uint8_t*)0x7fff001fee1b = t1372;
    *(uint8_t*)0x7fff001fee1a = t1373;
    *(uint8_t*)0x7fff001fee19 = t1374;
    *(uint8_t*)0x7fff001fee18 = t1375;
    *(uint32_t*)0x7fff001fee18 = t1376;

    // 0x141cfa001: shr esi, 0xc
    *(bytes<0>*)<sym> = t1377;

    // 0x141cfa004: shr dword ptr [rbp - 0xc8], 0xc
    *(uint8_t*)0x7fff001fed6b = t1378;
    *(uint8_t*)0x7fff001fed6a = t1379;
    *(uint8_t*)0x7fff001fed69 = t1380;
    *(uint32_t*)0x7fff001fed68 = t1381;

    // 0x141cfa00b: imul eax, r12d
    *(bytes<0>*)<sym> = t1382;

    // 0x141cfa00f: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t1383;
    *(uint8_t*)0x7fff001fedba = t1384;
    *(uint8_t*)0x7fff001fedb9 = t1385;
    *(uint32_t*)0x7fff001fedb8 = v11518;

    // 0x141cfa016: imul r12d, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t1386;

    // 0x141cfa01e: add r14d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1387;

    // 0x141cfa025: and eax, r13d
    *(bytes<0>*)<sym> = t1388;

    // 0x141cfa028: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t1389;
    *(uint8_t*)0x7fff001fed92 = t1390;
    *(uint8_t*)0x7fff001fed91 = t1391;
    *(uint32_t*)0x7fff001fed90 = v11553;

    // 0x141cfa035: add r9d, edi
    *(bytes<0>*)<sym> = t1392;

    // 0x141cfa03b: and eax, r13d
    *(bytes<0>*)<sym> = t1393;

    // 0x141cfa041: cmp edi, eax
    *(bytes<0>*)<sym> = t1394;

    // 0x141cfa047: add r9d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1395;

    // 0x141cfa04f: lea r11d, [r14 + rdi]
    *(bytes<0>*)<sym> = t1396;

    // 0x141cfa053: and r11d, r13d
    *(bytes<0>*)<sym> = t1397;

    // 0x141cfa056: and r9d, r13d
    *(bytes<0>*)<sym> = t1398;

    // 0x141cfa05c: cmp eax, r9d
    *(bytes<0>*)<sym> = t1399;

    // 0x141cfa063: add ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t1400;

    // 0x141cfa069: add ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1401;

    // 0x141cfa06c: add ecx, r14d
    *(bytes<0>*)<sym> = t1402;

    // 0x141cfa06f: add ecx, edi
    *(bytes<0>*)<sym> = t1403;

    // 0x141cfa071: add ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t1404;

    // 0x141cfa074: add ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t1405;

    // 0x141cfa07f: and ecx, eax
    *(bytes<0>*)<sym> = t1406;

    // 0x141cfa083: cmp r11d, ecx
    *(bytes<0>*)<sym> = t1407;

    // 0x141cfa089: add r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t1408;

    // 0x141cfa090: add r8d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t1409;

    // 0x141cfa097: add ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1410;

    // 0x141cfa09a: add ecx, r12d
    *(bytes<0>*)<sym> = t1411;

    // 0x141cfa09d: add ecx, r8d
    *(bytes<0>*)<sym> = t1412;

    // 0x141cfa0a0: add ebx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t1413;

    // 0x141cfa0a6: add ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1414;

    // 0x141cfa0a9: mov r8d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1371;

    // 0x141cfa0b0: add r8d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t1415;

    // 0x141cfa0b7: add r8d, ebx
    *(bytes<0>*)<sym> = t1416;

    // 0x141cfa0ba: add esi, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t1417;

    // 0x141cfa0bd: add esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1418;

    // 0x141cfa0c0: add esi, r8d
    *(bytes<0>*)<sym> = t1419;

    // 0x141cfa0c3: add esi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t1420;

    // 0x141cfa0c9: shl ecx, 0xc
    *(bytes<0>*)<sym> = t1421;

    // 0x141cfa0d2: cmp edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1422;

    // 0x141cfa0d5: adc r10d, esi
    *(bytes<0>*)<sym> = t1423;

    // 0x141cfa0d8: cmp r11d, edi
    *(bytes<0>*)<sym> = t1424;

    // 0x141cfa0db: adc r13d, r10d
    *(bytes<0>*)<sym> = t1425;

    // 0x141cfa0de: add r13d, ecx
    *(bytes<0>*)<sym> = t1426;

    // 0x141cfa0e1: cmp dword ptr [rbp - 0x60], r9d
    *(bytes<0>*)<sym> = t1427;

    // 0x141cfa0f0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t1428;
    *(uint8_t*)0x7fff001fee46 = t1429;
    *(uint8_t*)0x7fff001fee45 = t1430;
    *(uint8_t*)0x7fff001fee44 = t1431;
    *(uint8_t*)0x7fff001fee43 = t1432;
    *(uint8_t*)0x7fff001fee42 = t1433;
    *(uint8_t*)0x7fff001fee41 = t1434;
    *(uint64_t*)0x7fff001fee40 = v11919;

    // 0x141cfa0fb: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1435;
    *(uint8_t*)0x7fff001fee4e = t1436;
    *(uint8_t*)0x7fff001fee4d = t1437;
    *(uint8_t*)0x7fff001fee4c = t1438;
    *(uint8_t*)0x7fff001fee4b = t1439;
    *(uint8_t*)0x7fff001fee4a = t1440;
    *(uint8_t*)0x7fff001fee49 = t1441;
    *(uint64_t*)0x7fff001fee48 = v11932;

    // 0x141cfa107: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1442;
    *(uint8_t*)0x7fff001fee76 = t1443;
    *(uint8_t*)0x7fff001fee75 = t1444;
    *(uint8_t*)0x7fff001fee74 = t1445;
    *(uint8_t*)0x7fff001fee73 = t1446;
    *(uint8_t*)0x7fff001fee72 = t1447;
    *(uint8_t*)0x7fff001fee71 = t1448;
    *(uint64_t*)0x7fff001fee70 = v11945;

    // 0x141cfa113: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t1449;
    *(uint8_t*)0x7fff001fee96 = t1450;
    *(uint8_t*)0x7fff001fee95 = t1451;
    *(uint8_t*)0x7fff001fee94 = t1452;
    *(uint8_t*)0x7fff001fee93 = t1453;
    *(uint8_t*)0x7fff001fee92 = t1454;
    *(uint8_t*)0x7fff001fee91 = t1455;
    *(uint64_t*)0x7fff001fee90 = v11958;

    // 0x141cfa11f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t1456;
    *(uint8_t*)0x7fff001feece = t1457;
    *(uint8_t*)0x7fff001feecd = t1458;
    *(uint8_t*)0x7fff001feecc = t1459;
    *(uint8_t*)0x7fff001feecb = t1460;
    *(uint8_t*)0x7fff001feeca = t1461;
    *(uint8_t*)0x7fff001feec9 = t1462;
    *(uint64_t*)0x7fff001feec8 = v11971;

    // 0x141cfa127: adc r13d, eax
    *(bytes<0>*)<sym> = t1463;

    // 0x141cfa131: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1464;
    *(uint8_t*)0x7fff001fef2e = t1465;
    *(uint8_t*)0x7fff001fef2d = t1466;
    *(uint8_t*)0x7fff001fef2c = t1467;
    *(uint8_t*)0x7fff001fef2b = t1468;
    *(uint8_t*)0x7fff001fef2a = t1469;
    *(uint8_t*)0x7fff001fef29 = t1470;
    *(uint64_t*)0x7fff001fef28 = v11993;

    // 0x141cfa21d: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t1471;
    *(uint8_t*)0x7fff001fef36 = t1472;
    *(uint8_t*)0x7fff001fef35 = t1473;
    *(uint8_t*)0x7fff001fef34 = t1474;
    *(uint8_t*)0x7fff001fef33 = t1475;
    *(uint8_t*)0x7fff001fef32 = t1476;
    *(uint8_t*)0x7fff001fef31 = t1477;
    *(uint64_t*)0x7fff001fef30 = v12292;

    // 0x141cfa247: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1478;
    *(uint8_t*)0x7fff001fef3e = t1479;
    *(uint8_t*)0x7fff001fef3d = t1480;
    *(uint8_t*)0x7fff001fef3c = t1481;
    *(uint8_t*)0x7fff001fef3b = t1482;
    *(uint8_t*)0x7fff001fef3a = t1483;
    *(uint8_t*)0x7fff001fef39 = t1484;
    *(uint64_t*)0x7fff001fef38 = v12331;

    // 0x141cfa2c7: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1485;
    *(uint8_t*)0x7fff001fef46 = t1486;
    *(uint8_t*)0x7fff001fef45 = t1487;
    *(uint8_t*)0x7fff001fef44 = t1488;
    *(uint8_t*)0x7fff001fef43 = t1489;
    *(uint8_t*)0x7fff001fef42 = t1490;
    *(uint8_t*)0x7fff001fef41 = t1491;
    *(uint64_t*)0x7fff001fef40 = v12475;

    // 0x141cfa2f3: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12506;

    // 0x141cfa31e: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12541;

    // 0x141cfa33f: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1492;
    *(uint8_t*)0x7fff001fef9e = t1493;
    *(uint8_t*)0x7fff001fef9d = t1494;
    *(uint8_t*)0x7fff001fef9c = t1495;
    *(uint8_t*)0x7fff001fef9b = t1496;
    *(uint8_t*)0x7fff001fef9a = t1497;
    *(uint8_t*)0x7fff001fef99 = t1498;
    *(uint64_t*)0x7fff001fef98 = v12566;

    // 0x141cfa3c5: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1499;
    *(uint8_t*)0x7fff001fefb6 = t1500;
    *(uint8_t*)0x7fff001fefb5 = t1501;
    *(uint8_t*)0x7fff001fefb4 = t1502;
    *(uint8_t*)0x7fff001fefb3 = t1503;
    *(uint8_t*)0x7fff001fefb2 = t1504;
    *(uint8_t*)0x7fff001fefb1 = t1505;
    *(uint64_t*)0x7fff001fefb0 = v12723;

    // 0x141cfa48b: mov qword ptr [r9 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1506;
    *(uint8_t*)0x7fff001fefde = t1507;
    *(uint8_t*)0x7fff001fefdd = t1508;
    *(uint8_t*)0x7fff001fefdc = t1509;
    *(uint8_t*)0x7fff001fefdb = t1510;
    *(uint8_t*)0x7fff001fefda = t1511;
    *(uint8_t*)0x7fff001fefd9 = t1512;
    *(uint64_t*)0x7fff001fefd8 = v12923;

    // 0x141cfa4da: mov qword ptr [r9 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t1513;
    *(uint8_t*)0x7fff001fefe6 = t1514;
    *(uint8_t*)0x7fff001fefe5 = t1515;
    *(uint8_t*)0x7fff001fefe4 = t1516;
    *(uint8_t*)0x7fff001fefe3 = t1517;
    *(uint8_t*)0x7fff001fefe2 = t1518;
    *(uint8_t*)0x7fff001fefe1 = t1519;
    *(uint64_t*)0x7fff001fefe0 = v13008;

    // 0x141cfa4eb: mov qword ptr [r9 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0xef;
    *(uint8_t*)0x7fff001fefee = 0xa4;
    *(uint8_t*)0x7fff001fefed = 0x26;
    *(uint8_t*)0x7fff001fefec = 0x51;
    *(uint8_t*)0x7fff001fefeb = 0xea;
    *(uint8_t*)0x7fff001fefea = 0xd4;
    *(uint8_t*)0x7fff001fefe9 = 0x2b;
    *(uint64_t*)0x7fff001fefe8 = v13029;

    // 0x141cfa506: mov qword ptr [r9 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = t1520;
    *(uint8_t*)0x7fff001feff6 = t1521;
    *(uint8_t*)0x7fff001feff5 = t1522;
    *(uint8_t*)0x7fff001feff4 = t1523;
    *(uint8_t*)0x7fff001feff3 = t1524;
    *(uint8_t*)0x7fff001feff2 = t1525;
    *(uint8_t*)0x7fff001feff1 = t1526;
    *(uint64_t*)0x7fff001feff0 = v13052;

    // 0x1403d05e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1403d05ee;

    // 0x1403d05f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1403d05fa;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1527;
    *(uint8_t*)0xaf80689b3eafcd1d = t1527;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1528;
    *(uint8_t*)0xaf80689b3eafcd1d = t1528;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1529;
    *(uint8_t*)0xaf80689b3eafcd1d = t1529;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1530;
    *(uint8_t*)0xaf80689b3eafcd1d = t1530;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1531;
    *(uint8_t*)0xaf80689b3eafcd1d = t1531;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1532;
    *(uint8_t*)0xaf80689b3eafcd1d = t1532;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1533;
    *(uint8_t*)0xaf80689b3eafcd1d = t1533;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1534;
    *(uint8_t*)0xaf80689b3eafcd1d = t1534;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1535;
    *(uint8_t*)0xaf80689b3eafcd1d = t1535;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1536;
    *(uint8_t*)0xaf80689b3eafcd1d = t1536;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1537;
    *(uint8_t*)0xaf80689b3eafcd1d = t1537;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1538;
    *(uint8_t*)0xaf80689b3eafcd1d = t1538;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1539;
    *(uint8_t*)0xaf80689b3eafcd1d = t1539;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1540;
    *(uint8_t*)0xaf80689b3eafcd1d = t1540;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1541;
    *(uint8_t*)0xaf80689b3eafcd1d = t1541;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1542;
    *(uint8_t*)0xaf80689b3eafcd1d = t1542;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1543;
    *(uint8_t*)0xaf80689b3eafcd1d = t1543;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1544;
    *(uint8_t*)0xaf80689b3eafcd1d = t1544;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1545;
    *(uint8_t*)0xaf80689b3eafcd1d = t1545;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1546;
    *(uint8_t*)0xaf80689b3eafcd1d = t1546;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1547;
    *(uint8_t*)0xaf80689b3eafcd1d = t1547;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1548;
    *(uint8_t*)0xaf80689b3eafcd1d = t1548;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1549;
    *(uint8_t*)0xaf80689b3eafcd1d = t1549;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1550;
    *(uint8_t*)0xaf80689b3eafcd1d = t1550;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1551;
    *(uint8_t*)0xaf80689b3eafcd1d = t1551;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1552;
    *(uint8_t*)0xaf80689b3eafcd1d = t1552;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1553;
    *(uint8_t*)0xaf80689b3eafcd1d = t1553;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1554;
    *(uint8_t*)0xaf80689b3eafcd1d = t1554;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1555;
    *(uint8_t*)0xaf80689b3eafcd1d = t1555;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1556;
    *(uint8_t*)0xaf80689b3eafcd1d = t1556;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1557;
    *(uint8_t*)0xaf80689b3eafcd1d = t1557;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1558;
    *(uint8_t*)0xaf80689b3eafcd1d = t1558;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1559;
    *(uint8_t*)0xaf80689b3eafcd1d = t1559;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1560;
    *(uint8_t*)0xaf80689b3eafcd1d = t1560;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1561;
    *(uint8_t*)0xaf80689b3eafcd1d = t1561;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1562;
    *(uint8_t*)0xaf80689b3eafcd1d = t1562;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1563;
    *(uint8_t*)0xaf80689b3eafcd1d = t1563;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1564;
    *(uint8_t*)0xaf80689b3eafcd1d = t1564;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1565;
    *(uint8_t*)0xaf80689b3eafcd1d = t1565;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1566;
    *(uint8_t*)0xaf80689b3eafcd1d = t1566;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t1567;
    *(uint8_t*)0xaf80689b3eafcd1d = t1567;
```
