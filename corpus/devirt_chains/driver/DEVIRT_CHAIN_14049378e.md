# Devirtualized pseudocode — chain driver_14049378e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049378e` |
| seed | `0x760a8058f5244340` |
| insns_emulated | `4000` |
| expected_insns | `6826` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1428e6d61` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3705 |
| raw mem_writes | 2218 |
| stmts after lifting | 5923 |
| constant-only writes before fold | 3803 |
| constant-only writes after fold  | 3803 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 2814 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xe83010ed5df19643
   rcx = 0x0
   rdx = 0xba64a4689a2bae97
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fecc8
   rip = 0x1428e6d64
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3002)
    t2 = zext<?>(v3005)
    t3 = zext<?>(v3013)
    t4 = zext<?>(v3016)
    t5 = (v3024 >> 0x1f)
    t6 = zext<?>(v3033)
    t7 = zext<?>(v3036)
    t8 = zext<?>(v3052)
    t9 = (v3053 << 0x1f)
   t10 = (v3017 | v3063)
   t11 = zext<?>(v3077)
   t12 = (v3085 >> 0x3e)
   t13 = concat(extract<63:8>(v3087), (extract<7:0>(v3087) + zext<?>(v3096)))
   t14 = zext<?>(v3111)
   t15 = (v3112 << 0x3e)
   t16 = (v3070 & v3121)
   t17 = (v3123 - v3130)
   t18 = (v3132 + v3114)
   t19 = (v3150 ^ v3148)
   t20 = (v3152 * v3148)
   t21 = (v3163 >> 0x3c)
   t22 = (v3172 >> 0x20)
   t23 = (v3174 >> (zext<64>(extract<7:0>(v3165)) & 0x3f))
   t24 = (v3181 ^ v3159)
   t25 = (v3210 ^ v3195)
   t26 = (v3212 * v3195)
   t27 = (v3223 >> 0x3c)
   t28 = (v3232 >> 0x20)
   t29 = (v3234 >> (zext<64>(extract<7:0>(v3225)) & 0x3f))
   t30 = (v3188 * v3148)
   t31 = (v3241 ^ v3219)
   t32 = (v3252 * v3195)
   t33 = (v3259 ^ v3248)
   t34 = (v3272 ^ v3270)
   t35 = (v3274 * v3270)
   t36 = (v3285 >> 0x3c)
   t37 = (v3294 >> 0x20)
   t38 = (v3296 >> (zext<64>(extract<7:0>(v3287)) & 0x3f))
   t39 = (v3310 ^ v3263)
   t40 = (v3303 ^ v3281)
   t41 = (v3319 * v3270)
   t42 = (v3326 ^ v3248)
   t43 = (v3337 ^ v3330)
   t44 = (v3339 | v3312)
   t45 = (v2794 ^ v3353)
   t46 = (v3355 * v3353)
   t47 = (v3366 >> 0x3c)
   t48 = (v3375 >> 0x20)
   t49 = (v3377 >> (zext<64>(extract<7:0>(v3368)) & 0x3f))
   t50 = (v3384 ^ v3362)
   t51 = (v3391 * v3353)
   t52 = (v3398 ^ v3248)
   t53 = (v3409 ^ v3402)
   t54 = (v3411 | v3346)
   t55 = concat(extract<63:8>(v3362), ((v3423 == 0) ? 0x1 : 0x0))
   t56 = zext<?>(v3440)
   t57 = (v3445 ^ v3443)
   t58 = (v3447 * v3443)
   t59 = (v3458 >> 0x3c)
   t60 = (v3467 >> 0x20)
   t61 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
   t62 = (v3476 ^ v3454)
   t63 = (v3483 * v3443)
   t64 = (v3496 ^ v3494)
   t65 = (v3498 * v3494)
   t66 = (v3509 >> 0x3c)
   t67 = (v3518 >> 0x20)
   t68 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t69 = (v3527 ^ v3505)
   t70 = (v3534 * v3494)
   t71 = (v3490 ^ v3541)
   t72 = (v3552 ^ v3545)
   t73 = (v3563 ^ v3561)
   t74 = (v3565 * v3561)
   t75 = (v3576 >> 0x3c)
   t76 = (v3585 >> 0x20)
   t77 = (v3587 >> (zext<64>(extract<7:0>(v3578)) & 0x3f))
   t78 = (v3594 ^ v3572)
   t79 = (v3601 * v3561)
   t80 = (v3608 ^ v3541)
   t81 = (v3619 ^ v3612)
   t82 = (v3441 ^ v3628)
   t83 = (v3630 * v3628)
   t84 = (v3641 >> 0x3c)
   t85 = (v3650 >> 0x20)
   t86 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t87 = (v3621 | v3554)
   t88 = (v3659 ^ v3637)
   t89 = (v3673 * v3628)
   t90 = (v3680 ^ v3541)
   t91 = (v3691 ^ v3684)
   t92 = (v3693 | v3666)
   t93 = concat(extract<63:8>(v3700), ((v3705 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v3709)
   t95 = concat(extract<63:8>(v3700), (((v3705 == 1) ? 0x1 : 0x0) | ((v3423 == 0) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v3719), (extract<7:0>((v3438 + v3707)) - (((v3705 == 1) ? 0x1 : 0x0) | ((v3423 == 0) ? 0x1 : 0x0))))
   t97 = concat(extract<63:8>(v3700), (((~(v3735) & ~(v3739)) == 1) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v3700), ((((~(v3735) & ~(v3739)) == 1) ? 0x1 : 0x0) - zext<?>(v3745)))
   t99 = concat(extract<63:8>(v3700), (((((~(v3735) & ~(v3739)) == 1) ? 0x1 : 0x0) - zext<?>(v3745)) << 0x5))
  t100 = zext<?>(v3770)
  t101 = concat(extract<63:8>(v3771), ((extract<7:0>((v3438 + v3707)) - (((v3705 == 1) ? 0x1 : 0x0) | ((v3423 == 0) ? 0x1 : 0x0))) & 0x1f))
  t102 = concat(extract<63:8>(v3771), (((extract<7:0>((v3438 + v3707)) - (((v3705 == 1) ? 0x1 : 0x0) | ((v3423 == 0) ? 0x1 : 0x0))) & 0x1f) | (((((~(v3735) & ~(v3739)) == 1) ? 0x1 : 0x0) - zext<?>(v3745)) << 0x5)))
  t103 = zext<?>(v3788)
  t104 = (v3793 ^ v3791)
  t105 = (v3797 * v3791)
  t106 = (v3808 >> 0x3c)
  t107 = (v3817 >> 0x20)
  t108 = (v3819 >> (zext<64>(extract<7:0>(v3810)) & 0x3f))
  t109 = (v3835 ^ v3833)
  t110 = (v3837 * v3833)
  t111 = (v3848 >> 0x3c)
  t112 = (v3857 >> 0x20)
  t113 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
  t114 = (v3826 ^ v3804)
  t115 = (v3873 * v3791)
  t116 = (v3866 ^ v3844)
  t117 = (v3884 * v3833)
  t118 = (v3891 ^ v3880)
  t119 = concat(extract<63:8>(v3844), ((v3910 == 1) ? 0x1 : 0x0))
  t120 = (v3931 ^ v3918)
  t121 = (v3933 * v3918)
  t122 = (v3944 >> 0x3c)
  t123 = (v3953 >> 0x20)
  t124 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
  t125 = (v3962 ^ v3940)
  t126 = (v3969 * v3918)
  t127 = (v3976 ^ v3880)
  t128 = concat(0x0, ((v4013 == 1) ? 0x1 : 0x0))
  t129 = (v4032 ^ v4030)
  t130 = (v4034 * v4030)
  t131 = (v4045 >> 0x3c)
  t132 = (v4054 >> 0x20)
  t133 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
  t134 = (v4063 ^ v4041)
  t135 = (v4070 * v4030)
  t136 = zext<?>(v4081)
  t137 = concat(extract<63:8>(v4082), (((v4013 == 1) ? 0x1 : 0x0) & ((v3910 == 1) ? 0x1 : 0x0)))
  t138 = (v4077 ^ v3880)
  t139 = concat(0x0, ((v4106 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4341)
  t141 = zext<?>(v4344)
  t142 = (v3140 * v4345)
  t143 = (v4332 - v4363)
  t144 = (v4375 + v4367)
  t145 = (v4363 + v4322)
  t146 = (v4449 & v4436)
  t147 = (0x152 + v4214)
  t148 = (v4469 & v4436)
  t149 = (v4214 >> 0x25)
  t150 = zext<?>(v4504)
  t151 = (v4505 << 0x25)
  t152 = (v4513 | v4471)
  t153 = (v4322 - v4520)
  t154 = (v4520 - v4296)
  t155 = (0x14e + v8899)
  t156 = (v8901 & v7875)
  t157 = zext<?>(v8924)
  t158 = zext<?>(v8927)
  t159 = (v8928 << 0x25)
  t160 = (v8936 | v8905)
  t161 = (v8952 - v8943)
  t162 = (v8943 - v8962)
  t163 = (0x14c + v8899)
  t164 = (v8999 & v8903)
  t165 = zext<?>(v9018)
  t166 = (v9019 << 0x25)
  t167 = (v9027 | v9001)
  t168 = (v8950 - v9034)
  t169 = (v9034 - v8962)
  t170 = (v9496 ^ v9494)
  t171 = (v9498 * v9494)
  t172 = (v9509 >> 0x3c)
  t173 = (v9518 >> 0x20)
  t174 = (v9520 >> (zext<64>(extract<7:0>(v9511)) & 0x3f))
  t175 = (v9527 ^ v9505)
  t176 = (v9534 * v9494)
  t177 = (v9541 ^ v3880)
  t178 = (v9577 + v9569)
  t179 = zext<?>(v9588)
  t180 = (v9589 << 0x20)
  t181 = zext<?>(v9607)
  t182 = (v9608 << 0x25)
  t183 = (v9598 & v9617)
  t184 = (v9619 | v9610)
  t185 = (v9626 & v9633)
  t186 = (v9644 ^ v9642)
  t187 = (v9646 * v9642)
  t188 = (v9657 >> 0x3c)
  t189 = (v9666 >> 0x20)
  t190 = (v9668 >> (zext<64>(extract<7:0>(v9659)) & 0x3f))
  t191 = (v9675 ^ v9653)
  t192 = (v9691 ^ v9689)
  t193 = (v9693 * v9689)
  t194 = (v9704 >> 0x3c)
  t195 = (v9713 >> 0x20)
  t196 = (v9715 >> (zext<64>(extract<7:0>(v9706)) & 0x3f))
  t197 = (v9682 * v9642)
  t198 = (v9722 ^ v9700)
  t199 = (v9733 * v9689)
  t200 = (v9579 * v4345)
  t201 = (v9729 ^ v9740)
  t202 = (v9755 ^ v9748)
  t203 = concat(extract<63:8>(v9335), ((v9762 == 1) ? 0x1 : 0x0))
  t204 = (v9783 ^ v9781)
  t205 = (v9785 * v9781)
  t206 = (v9796 >> 0x3c)
  t207 = (v9805 >> 0x20)
  t208 = (v9807 >> (zext<64>(extract<7:0>(v9798)) & 0x3f))
  t209 = (v9814 ^ v9792)
  t210 = (v9821 * v9781)
  t211 = (v9828 ^ v9740)
  t212 = (v9839 ^ v9832)
  t213 = concat(0x0, ((v9853 == 1) ? 0x1 : 0x0))
  t214 = (v9883 ^ v9881)
  t215 = (v9885 * v9881)
  t216 = (v9896 >> 0x3c)
  t217 = (v9905 >> 0x20)
  t218 = (v9907 >> (zext<64>(extract<7:0>(v9898)) & 0x3f))
  t219 = (v9914 ^ v9892)
  t220 = (v9921 * v9881)
  t221 = zext<?>(v9932)
  t222 = concat(extract<63:8>(v9933), (((v9853 == 1) ? 0x1 : 0x0) & ((v9762 == 1) ? 0x1 : 0x0)))
  t223 = (v9928 ^ v9740)
  t224 = (v9949 ^ v9942)
  t225 = concat(0x0, ((v9963 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v10004)
  t227 = (v9635 ^ v10014)
  t228 = (v10016 * v10014)
  t229 = (v10027 >> 0x3c)
  t230 = (v10036 >> 0x20)
  t231 = (v10038 >> (zext<64>(extract<7:0>(v10029)) & 0x3f))
  t232 = (v10045 ^ v10023)
  t233 = (v10063 * v10014)
  t234 = (v10070 ^ v9740)
  t235 = zext<?>(v10319)
  t236 = zext<?>(v10322)
  t237 = (v10081 - v10094)
  t238 = (v10341 + v10349)
  t239 = (v10351 * v10323)
  t240 = (v10359 + v10094)
  t241 = (v10193 - v10363)
  t242 = (v10419 + v10384)
  t243 = (v10446 + v10427)
  t244 = (v11526 - v11524)
  t245 = (v11578 + v11528)
  t246 = (v11948 + v11524)
  t247 = (v11950 + v11782)
  t248 = (v11960 - v11952)
  t249 = (v11970 + v11962)
  t250 = -(v11952)
  t251 = (v12020 + v12012)
  t252 = (v12030 + v4110)
  t253 = (v12032 + v11524)
  t254 = (v12040 + v11782)
  t255 = zext<?>(v12464)
  t256 = concat(extract<63:8>(v12465), (((v9963 == 1) ? 0x1 : 0x0) & ((v9762 == 1) ? 0x1 : 0x0)))
  t257 = zext<?>(v12475)
  t258 = zext<?>(v12480)
  t259 = zext<?>(v12526)
  t260 = concat(extract<63:8>(v12527), (((v4106 == 1) ? 0x1 : 0x0) & ((v3910 == 1) ? 0x1 : 0x0)))
  t261 = zext<?>(v12537)
  t262 = zext<?>(v12542)
  t263 = (v12543 | v12513)
  t264 = (v12550 | v12481)
  t265 = (v14589 * v3425)
  t266 = (v14614 * v14616)
  t267 = (v14624 | v14622)
  t268 = (v14626 | v10323)
  t269 = (v14633 * v14616)
  t270 = (v14646 * v14644)
  t271 = (v14650 + v14618)
  t272 = (v14648 * v14612)
  t273 = (v14666 * v14616)
  t274 = (v14616 * v14644)
  t275 = (v14668 + v14662)
  t276 = (v14672 + v14662)
  t277 = (v14684 - v14696)
  t278 = (v14654 + v14696)
  t279 = (v14676 - v14696)
  t280 = (v14725 + v14721)
  t281 = (v14733 - v14721)
  t282 = (v14782 | v9757)
  t283 = (v14784 | v9848)
  t284 = concat(0x0, ((v14821 == 0) ? 0x1 : 0x0))
  t285 = zext<?>(v14825)
  t286 = (v14826 | v14840)
  t287 = (v14854 * v14847)
  t288 = (v14860 + v14856)
  t289 = (v14885 * v14847)
  t290 = (v14891 + v14887)
  t291 = (v14893 * v4201)
  t292 = zext<?>(v14929)
  t293 = zext<?>(v14942)
  t294 = zext<?>(v14947)
  t295 = zext<?>(v14955)
  t296 = zext<?>(v14963)
  t297 = (v14971 >> 0x1f)
  t298 = zext<?>(v14980)
  t299 = zext<?>(v14983)
  t300 = zext<?>(v15002)
  t301 = zext<?>(v15056)
  t302 = zext<?>(v15080)
  t303 = (v15072 << 0x1f)
  t304 = (v14964 | v15088)
  t305 = (v15102 >> 0x3e)
  t306 = concat(extract<63:8>(v14984), 0x0)
  t307 = concat(0x0, extract<7:0>(v15104))
  t308 = (v15095 & v15219)
  t309 = zext<?>(v15273)
  t310 = (v15274 << 0x3e)
  t311 = (v15221 | v15276)
  t312 = (v15290 * v15283)
  t313 = (v15296 * v15283)
  t314 = (v15302 * v15283)
  t315 = (v15332 * v4345)
  t316 = (v15318 + v15340)
  t317 = -(v15340)
  t318 = (v15360 + v14920)
  t319 = (v15362 + v15352)
  t320 = (v15352 * v10323)
  t321 = (v15344 + v15378)
  t322 = (v15370 - v15378)
  t323 = (v15398 + v15382)
  t324 = concat(extract<63:8>(v14984), 0x1)
  t325 = concat(extract<63:8>(v14984), 0xff)
  t326 = (v20742 + v20740)
  t327 = (v20744 + 0x2c878)
  t328 = -(v21125)
  t329 = (v21139 - v21135)
  t330 = (v21155 + v21135)
  t331 = (v21159 + v21125)
  t332 = (v21125 * v21109)
  t333 = (v21169 - v21159)
  t334 = -(v21159)
  t335 = (v22014 + v22006)
  t336 = (v22016 * v22024)
  t337 = (v22038 - v22030)
  t338 = (v22040 + v22048)
  t339 = (v22050 * v22058)
  t340 = (v22060 + v22030)
  t341 = (v22072 - v22064)
  t342 = (v22074 + v10384)
  t343 = (v22090 + v22082)
  t344 = (v22082 - v22102)
  t345 = (v22116 + v22114)
  t346 = (v22064 + v22102)
  t347 = (v22130 + v22126)
  t348 = (v22140 - v22132)
  t349 = (v22150 + v22142)
  t350 = -(v22132)
  t351 = (v22180 + v22172)
  t352 = (v22064 + v4110)
  t353 = (v22190 + v22102)
  t354 = (v22198 + v22126)
  t355 = (v22222 + v22214)
  t356 = (v22279 * v22024)
  t357 = -(v22287)
  t358 = (v22299 * v22291)
  t359 = (v22291 - v22301)
  t360 = (v22305 + v22315)
  t361 = (v22305 - v22319)
  t362 = (v22331 + v22323)
  t363 = (v22323 - v22341)
  t364 = (v22353 + v22345)
  t365 = (v22367 + v22315)
  t366 = (v22287 + v22263)
  t367 = (v22387 + v22313)
  t368 = (v22395 + v22319)
  t369 = (v22403 + v22341)
  t370 = (v22435 + v22427)
  t371 = (v22437 + v20752)
  t372 = concat(0x0, ((v22516 == 1) ? 0x1 : 0x0))
  t373 = concat(0x0, (((~(v22546) & ~(v22550)) == 1) ? 0x1 : 0x0))
  t374 = (v22568 ^ v22503)
  t375 = (v22570 + v22560)
  t376 = (v22585 + v22577)
  t377 = (v22587 * v22554)
  t378 = concat(0x0, (((~(v22637) & ~(v22641)) == 1) ? 0x1 : 0x0))
  t379 = (v22647 ^ v22503)
  t380 = (v22649 + v22560)
  t381 = (v22656 - v22595)
  t382 = (v22672 + v22664)
  t383 = (v22674 * v22645)
  t384 = (v22682 + v22595)
  t385 = concat(0x0, (((~(v22707) & ~(v22711)) == 1) ? 0x1 : 0x0))
  t386 = (v22688 + v22478)
  t387 = (v22925 + 0xffffffffffffff10)
  t388 = -(v22688)
  t389 = (v22946 * v22715)
  t390 = zext<?>(v23078)
  t391 = concat(extract<63:8>(v23079), 0x0)
  t392 = zext<?>(v23258)
  t393 = concat(extract<63:8>(v23259), ((((~(v22637) & ~(v22641)) == 1) ? 0x1 : 0x0) & extract<7:0>(v23261)))
  t394 = extract<63:56>(v2048)
  t395 = extract<55:48>(v2048)
  t396 = extract<47:40>(v2048)
  t397 = extract<39:32>(v2048)
  t398 = extract<31:24>(v2048)
  t399 = extract<23:16>(v2048)
  t400 = extract<15:8>(v2048)
  t401 = extract<63:56>(v2050)
  t402 = extract<55:48>(v2050)
  t403 = extract<47:40>(v2050)
  t404 = extract<39:32>(v2050)
  t405 = extract<31:24>(v2050)
  t406 = extract<23:16>(v2050)
  t407 = extract<15:8>(v2050)
  t408 = extract<63:56>(v2054)
  t409 = extract<55:48>(v2054)
  t410 = extract<47:40>(v2054)
  t411 = extract<39:32>(v2054)
  t412 = extract<31:24>(v2054)
  t413 = extract<23:16>(v2054)
  t414 = extract<15:8>(v2054)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2056)
  t423 = extract<55:48>(v2056)
  t424 = extract<47:40>(v2056)
  t425 = extract<39:32>(v2056)
  t426 = extract<31:24>(v2056)
  t427 = extract<23:16>(v2056)
  t428 = extract<15:8>(v2056)
  t429 = extract<63:56>(v2051)
  t430 = extract<55:48>(v2051)
  t431 = extract<47:40>(v2051)
  t432 = extract<39:32>(v2051)
  t433 = extract<31:24>(v2051)
  t434 = extract<23:16>(v2051)
  t435 = extract<15:8>(v2051)
  t436 = extract<63:56>(v2053)
  t437 = extract<55:48>(v2053)
  t438 = extract<47:40>(v2053)
  t439 = extract<39:32>(v2053)
  t440 = extract<31:24>(v2053)
  t441 = extract<23:16>(v2053)
  t442 = extract<15:8>(v2053)
  t443 = extract<63:56>(v2055)
  t444 = extract<55:48>(v2055)
  t445 = extract<47:40>(v2055)
  t446 = extract<39:32>(v2055)
  t447 = extract<31:24>(v2055)
  t448 = extract<23:16>(v2055)
  t449 = extract<15:8>(v2055)
  t450 = extract<63:56>(v2057)
  t451 = extract<55:48>(v2057)
  t452 = extract<47:40>(v2057)
  t453 = extract<39:32>(v2057)
  t454 = extract<31:24>(v2057)
  t455 = extract<23:16>(v2057)
  t456 = extract<15:8>(v2057)
  t457 = extract<63:56>(v2403)
  t458 = extract<55:48>(v2403)
  t459 = extract<47:40>(v2403)
  t460 = extract<39:32>(v2403)
  t461 = extract<31:24>(v2403)
  t462 = extract<23:16>(v2403)
  t463 = extract<15:8>(v2403)
  t464 = extract<63:56>(v2059)
  t465 = extract<55:48>(v2059)
  t466 = extract<47:40>(v2059)
  t467 = extract<39:32>(v2059)
  t468 = extract<31:24>(v2059)
  t469 = extract<23:16>(v2059)
  t470 = extract<15:8>(v2059)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<31:0>(v2794)
  t479 = (v3002 & 0x7fffffff)
  t480 = extract<31:0>((0x4 + v2794))
  t481 = (v3013 & 0x7fffffff)
  t482 = extract<31:0>(v3026)
  t483 = (v3033 & 0x7fffffff)
  t484 = (v3016 - v3005)
  t485 = (extract<31:0>(v3026) + zext<?>(v3046))
  t486 = (v3052 & 0x7fffffff)
  t487 = (v3077 - v3036)
  t488 = (extract<7:0>(v3087) + zext<?>(v3096))
  t489 = zext<?>(v3110)
  t490 = extract<63:56>(v3425)
  t491 = extract<55:48>(v3425)
  t492 = extract<47:40>(v3425)
  t493 = extract<39:32>(v3425)
  t494 = extract<31:24>(v3425)
  t495 = extract<23:16>(v3425)
  t496 = extract<15:8>(v3425)
  t497 = extract<31:0>(v3425)
  t498 = extract<31:0>((v3438 + v3707))
  t499 = (((v3423 == 0) ? 0x1 : 0x0) - extract<7:0>((v3438 + v3707)))
  t500 = (extract<7:0>((v3438 + v3707)) - (extract<7:0>((v3438 + v3707)) - (((v3705 == 1) ? 0x1 : 0x0) | ((v3423 == 0) ? 0x1 : 0x0))))
  t501 = extract<31:0>(v3721)
  t502 = (((extract<7:0>((v3438 + v3707)) - (((v3705 == 1) ? 0x1 : 0x0) | ((v3423 == 0) ? 0x1 : 0x0))) & 0x1f) | (((((~(v3735) & ~(v3739)) == 1) ? 0x1 : 0x0) - zext<?>(v3745)) << 0x5))
  t503 = zext<?>(v3787)
  t504 = (v3895 - v3902)
  t505 = extract<63:56>(v3795)
  t506 = extract<55:48>(v3795)
  t507 = extract<47:40>(v3795)
  t508 = extract<39:32>(v3795)
  t509 = extract<31:24>(v3788)
  t510 = extract<23:16>(v3788)
  t511 = extract<15:8>(v3788)
  t512 = extract<63:56>(v3880)
  t513 = extract<55:48>(v3880)
  t514 = extract<47:40>(v3880)
  t515 = extract<39:32>(v3880)
  t516 = extract<31:24>(v3880)
  t517 = extract<23:16>(v3880)
  t518 = extract<15:8>(v3880)
  t519 = (v3980 - v3998)
  t520 = extract<31:0>(v4017)
  t521 = (v4091 - v4098)
  t522 = extract<63:56>(v4123)
  t523 = extract<55:48>(v4123)
  t524 = extract<47:40>(v4123)
  t525 = extract<39:32>(v4123)
  t526 = extract<31:24>(v4123)
  t527 = extract<23:16>(v4123)
  t528 = extract<15:8>(v4123)
  t529 = extract<63:56>(v4175)
  t530 = extract<55:48>(v4175)
  t531 = extract<47:40>(v4175)
  t532 = extract<39:32>(v4175)
  t533 = extract<31:24>(v4175)
  t534 = extract<23:16>(v4175)
  t535 = extract<15:8>(v4175)
  t536 = extract<63:56>(v4201)
  t537 = extract<55:48>(v4201)
  t538 = extract<47:40>(v4201)
  t539 = extract<39:32>(v4201)
  t540 = extract<31:24>(v4201)
  t541 = extract<23:16>(v4201)
  t542 = extract<15:8>(v4201)
  t543 = extract<63:56>(v4242)
  t544 = extract<55:48>(v4242)
  t545 = extract<47:40>(v4242)
  t546 = extract<39:32>(v4242)
  t547 = extract<31:24>(v4242)
  t548 = extract<23:16>(v4242)
  t549 = extract<15:8>(v4242)
  t550 = extract<31:0>(v4302)
  t551 = (((v4013 == 1) ? 0x1 : 0x0) & ((v3910 == 1) ? 0x1 : 0x0))
  t552 = zext<?>(v4340)
  t553 = (v4341 & extract<31:0>(v4302))
  t554 = extract<63:56>(v4345)
  t555 = extract<55:48>(v4345)
  t556 = extract<47:40>(v4345)
  t557 = extract<39:32>(v4345)
  t558 = extract<31:24>(v4344)
  t559 = extract<23:16>(v4344)
  t560 = extract<15:8>(v4344)
  t561 = extract<63:56>(v4214)
  t562 = extract<55:48>(v4214)
  t563 = extract<47:40>(v4214)
  t564 = extract<39:32>(v4214)
  t565 = extract<31:24>(v4214)
  t566 = extract<23:16>(v4214)
  t567 = extract<15:8>(v4214)
  t568 = extract<63:56>(v4451)
  t569 = extract<55:48>(v4451)
  t570 = extract<47:40>(v4451)
  t571 = extract<39:32>(v4451)
  t572 = extract<31:24>(v4451)
  t573 = extract<23:16>(v4451)
  t574 = extract<15:8>(v4451)
  t575 = extract<63:56>(v4478)
  t576 = extract<55:48>(v4478)
  t577 = extract<47:40>(v4478)
  t578 = extract<39:32>(v4478)
  t579 = extract<31:24>(v4478)
  t580 = extract<23:16>(v4478)
  t581 = extract<15:8>(v4478)
  t582 = (v4471 - v4451)
  t583 = (extract<31:0>(v4478) + zext<?>(v4498))
  t584 = extract<63:56>(v4531)
  t585 = extract<55:48>(v4531)
  t586 = extract<47:40>(v4531)
  t587 = extract<39:32>(v4531)
  t588 = extract<31:24>(v4531)
  t589 = extract<23:16>(v4531)
  t590 = extract<15:8>(v4531)
  t591 = extract<63:56>(v4550)
  t592 = extract<55:48>(v4550)
  t593 = extract<47:40>(v4550)
  t594 = extract<39:32>(v4550)
  t595 = extract<31:24>(v4550)
  t596 = extract<23:16>(v4550)
  t597 = extract<15:8>(v4550)
  t598 = extract<63:56>(v8884)
  t599 = extract<55:48>(v8884)
  t600 = extract<47:40>(v8884)
  t601 = extract<39:32>(v8884)
  t602 = extract<31:24>(v8884)
  t603 = extract<23:16>(v8884)
  t604 = extract<15:8>(v8884)
  t605 = (v8905 - v8912)
  t606 = extract<31:0>(v8922)
  t607 = (v8924 + zext<?>(v8916))
  t608 = (v9001 - v8912)
  t609 = (extract<31:0>(v9016) + zext<?>(v9010))
  t610 = extract<63:56>(v9335)
  t611 = extract<55:48>(v9335)
  t612 = extract<47:40>(v9335)
  t613 = extract<39:32>(v9335)
  t614 = extract<31:24>(v9335)
  t615 = extract<23:16>(v9335)
  t616 = extract<15:8>(v9335)
  t617 = extract<63:56>(v9545)
  t618 = extract<55:48>(v9545)
  t619 = extract<47:40>(v9545)
  t620 = extract<39:32>(v9545)
  t621 = extract<31:24>(v9545)
  t622 = extract<23:16>(v9545)
  t623 = extract<15:8>(v9545)
  t624 = (extract<7:0>((v3438 + v3707)) - (((v3705 == 1) ? 0x1 : 0x0) | ((v3423 == 0) ? 0x1 : 0x0)))
  t625 = zext<?>(v9587)
  t626 = ((((~(v3735) & ~(v3739)) == 1) ? 0x1 : 0x0) - zext<?>(v3745))
  t627 = zext<?>(v9606)
  t628 = extract<63:56>(v9757)
  t629 = extract<55:48>(v9757)
  t630 = extract<47:40>(v9757)
  t631 = extract<39:32>(v9757)
  t632 = extract<31:24>(v9757)
  t633 = extract<23:16>(v9757)
  t634 = extract<15:8>(v9757)
  t635 = ((v9762 == 1) ? 0x1 : 0x0)
  t636 = extract<63:56>(v9848)
  t637 = extract<55:48>(v9848)
  t638 = extract<47:40>(v9848)
  t639 = extract<39:32>(v9848)
  t640 = extract<31:24>(v9848)
  t641 = extract<23:16>(v9848)
  t642 = extract<15:8>(v9848)
  t643 = extract<31:0>(v9868)
  t644 = extract<63:56>(v9958)
  t645 = extract<55:48>(v9958)
  t646 = extract<47:40>(v9958)
  t647 = extract<39:32>(v9958)
  t648 = extract<31:24>(v9958)
  t649 = extract<23:16>(v9958)
  t650 = extract<15:8>(v9958)
  t651 = extract<31:0>(v10002)
  t652 = ((v9963 == 1) ? 0x1 : 0x0)
  t653 = extract<63:56>(v10074)
  t654 = extract<55:48>(v10074)
  t655 = extract<47:40>(v10074)
  t656 = extract<39:32>(v10074)
  t657 = extract<31:24>(v10074)
  t658 = extract<23:16>(v10074)
  t659 = extract<15:8>(v10074)
  t660 = (((v9853 == 1) ? 0x1 : 0x0) & ((v9762 == 1) ? 0x1 : 0x0))
  t661 = zext<?>(v10318)
  t662 = (v10319 & v10004)
  t663 = extract<63:56>(v10323)
  t664 = extract<55:48>(v10323)
  t665 = extract<47:40>(v10323)
  t666 = extract<39:32>(v10323)
  t667 = extract<31:24>(v10322)
  t668 = extract<23:16>(v10322)
  t669 = extract<15:8>(v10322)
  t670 = extract<63:56>(v10363)
  t671 = extract<55:48>(v10363)
  t672 = extract<47:40>(v10363)
  t673 = extract<39:32>(v10363)
  t674 = extract<31:24>(v10363)
  t675 = extract<23:16>(v10363)
  t676 = extract<15:8>(v10363)
  t677 = extract<63:56>(v10427)
  t678 = extract<55:48>(v10427)
  t679 = extract<47:40>(v10427)
  t680 = extract<39:32>(v10427)
  t681 = extract<31:24>(v10427)
  t682 = extract<23:16>(v10427)
  t683 = extract<15:8>(v10427)
  t684 = extract<63:56>(v10456)
  t685 = extract<55:48>(v10456)
  t686 = extract<47:40>(v10456)
  t687 = extract<39:32>(v10456)
  t688 = extract<31:24>(v10456)
  t689 = extract<23:16>(v10456)
  t690 = extract<15:8>(v10456)
  t691 = extract<63:56>(v12092)
  t692 = extract<55:48>(v12092)
  t693 = extract<47:40>(v12092)
  t694 = extract<39:32>(v12092)
  t695 = extract<31:24>(v12092)
  t696 = extract<23:16>(v12092)
  t697 = extract<15:8>(v12092)
  t698 = (((v9963 == 1) ? 0x1 : 0x0) & ((v9762 == 1) ? 0x1 : 0x0))
  t699 = zext<?>(v12474)
  t700 = (extract<31:0>(v12478) & v12475)
  t701 = (((v4106 == 1) ? 0x1 : 0x0) & ((v3910 == 1) ? 0x1 : 0x0))
  t702 = zext<?>(v12536)
  t703 = (extract<31:0>(v12540) & v12537)
  t704 = extract<63:56>(v12557)
  t705 = extract<55:48>(v12557)
  t706 = extract<47:40>(v12557)
  t707 = extract<39:32>(v12557)
  t708 = extract<31:24>(v12557)
  t709 = extract<23:16>(v12557)
  t710 = extract<15:8>(v12557)
  t711 = extract<63:56>(v14597)
  t712 = extract<55:48>(v14597)
  t713 = extract<47:40>(v14597)
  t714 = extract<39:32>(v14597)
  t715 = extract<31:24>(v14597)
  t716 = extract<23:16>(v14597)
  t717 = extract<15:8>(v14597)
  t718 = extract<63:56>(v14763)
  t719 = extract<55:48>(v14763)
  t720 = extract<47:40>(v14763)
  t721 = extract<39:32>(v14763)
  t722 = extract<31:24>(v14763)
  t723 = extract<23:16>(v14763)
  t724 = extract<15:8>(v14763)
  t725 = (extract<31:0>(v14823) & v4344)
  t726 = extract<63:56>(v14901)
  t727 = extract<55:48>(v14901)
  t728 = extract<47:40>(v14901)
  t729 = extract<39:32>(v14901)
  t730 = extract<31:24>(v14901)
  t731 = extract<23:16>(v14901)
  t732 = extract<15:8>(v14901)
  t733 = extract<31:0>(v14920)
  t734 = (v14942 & 0x7fffffff)
  t735 = (v14929 & 0x7fffffff)
  t736 = extract<31:0>(v14973)
  t737 = (v14980 & 0x7fffffff)
  t738 = (v15002 & 0x7fffffff)
  t739 = (0x7fffffff & v15002)
  t740 = extract<7:0>(v15104)
  t741 = zext<?>(v15272)
  t742 = extract<63:56>(v15402)
  t743 = extract<55:48>(v15402)
  t744 = extract<47:40>(v15402)
  t745 = extract<39:32>(v15402)
  t746 = extract<31:24>(v15402)
  t747 = extract<23:16>(v15402)
  t748 = extract<15:8>(v15402)
  t749 = extract<63:56>(v20752)
  t750 = extract<55:48>(v20752)
  t751 = extract<47:40>(v20752)
  t752 = extract<39:32>(v20752)
  t753 = extract<31:24>(v20752)
  t754 = extract<23:16>(v20752)
  t755 = extract<15:8>(v20752)
  t756 = extract<63:56>(v21213)
  t757 = extract<55:48>(v21213)
  t758 = extract<47:40>(v21213)
  t759 = extract<39:32>(v21213)
  t760 = extract<31:24>(v21213)
  t761 = extract<23:16>(v21213)
  t762 = extract<15:8>(v21213)
  t763 = extract<63:56>(v21494)
  t764 = extract<55:48>(v21494)
  t765 = extract<47:40>(v21494)
  t766 = extract<39:32>(v21494)
  t767 = extract<31:24>(v21494)
  t768 = extract<23:16>(v21494)
  t769 = extract<15:8>(v21494)
  t770 = extract<63:56>(v21534)
  t771 = extract<55:48>(v21534)
  t772 = extract<47:40>(v21534)
  t773 = extract<39:32>(v21534)
  t774 = extract<31:24>(v21534)
  t775 = extract<23:16>(v21534)
  t776 = extract<15:8>(v21534)
  t777 = extract<63:56>(v21779)
  t778 = extract<55:48>(v21779)
  t779 = extract<47:40>(v21779)
  t780 = extract<39:32>(v21779)
  t781 = extract<31:24>(v21779)
  t782 = extract<23:16>(v21779)
  t783 = extract<15:8>(v21779)
  t784 = extract<63:56>(v21850)
  t785 = extract<55:48>(v21850)
  t786 = extract<47:40>(v21850)
  t787 = extract<39:32>(v21850)
  t788 = extract<31:24>(v21850)
  t789 = extract<23:16>(v21850)
  t790 = extract<15:8>(v21850)
  t791 = extract<63:56>(v21935)
  t792 = extract<55:48>(v21935)
  t793 = extract<47:40>(v21935)
  t794 = extract<39:32>(v21935)
  t795 = extract<31:24>(v21935)
  t796 = extract<23:16>(v21935)
  t797 = extract<15:8>(v21935)
  t798 = extract<63:56>(v22238)
  t799 = extract<55:48>(v22238)
  t800 = extract<47:40>(v22238)
  t801 = extract<39:32>(v22238)
  t802 = extract<31:24>(v22238)
  t803 = extract<23:16>(v22238)
  t804 = extract<15:8>(v22238)
  t805 = extract<63:56>(v22461)
  t806 = extract<55:48>(v22461)
  t807 = extract<47:40>(v22461)
  t808 = extract<39:32>(v22461)
  t809 = extract<31:24>(v22461)
  t810 = extract<23:16>(v22461)
  t811 = extract<15:8>(v22461)
  t812 = (v22503 - v22505)
  t813 = (v22503 - v22535)
  t814 = (v22503 - v22612)
  t815 = (v22503 - v22626)
  t816 = (v22503 - v22696)
  t817 = extract<63:56>(v22927)
  t818 = extract<55:48>(v22927)
  t819 = extract<47:40>(v22927)
  t820 = extract<39:32>(v22927)
  t821 = extract<31:24>(v22927)
  t822 = extract<23:16>(v22927)
  t823 = extract<15:8>(v22927)
  t824 = extract<63:56>(v22954)
  t825 = extract<55:48>(v22954)
  t826 = extract<47:40>(v22954)
  t827 = extract<39:32>(v22954)
  t828 = extract<31:24>(v22954)
  t829 = extract<23:16>(v22954)
  t830 = extract<15:8>(v22954)
  t831 = extract<31:0>(v22599)
  t832 = extract<31:0>(v22686)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016c3ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423f2c33: mov rbp, rsp
    rbp = v2770;

    // 0x1423f2c3d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1423f2c45: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1423f2c4d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1423f2c82: mov rdi, rsi
    rdi = v2845;

    // 0x1423f2c9c: mov rdx, rsi
    rdx = v2866;

    // 0x1423f2c9f: mov r8, rsi
    r8 = v2866;

    // 0x1423f2cb2: imul rsi, rdi
    rsi = v2882;

    // 0x1423f2cc3: mov r11, r9
    r11 = v2796;

    // 0x1423f2ccd: mov rdx, rax
    rdx = v2792;

    // 0x1423f2ce3: imul r9, rdi
    r9 = v2944;

    // 0x1423f2ce7: mov r8, rdi
    r8 = v2847;

    // 0x1423f2d0b: imul rdi, r8
    rdi = v2988;

    // 0x1423f2d15: mov ecx, r10d
    rcx = t1;

    // 0x1423f2d18: and ecx, r14d
    rcx = t2;

    // 0x1423f2d1b: lea r8d, [r10 + 4]
    r8 = t3;

    // 0x1423f2d1f: and r8d, r14d
    r8 = t4;

    // 0x1423f2d22: mov r11, r10
    r11 = v2794;

    // 0x1423f2d25: shr r11, 0x1f
    r11 = t5;

    // 0x1423f2d29: mov ebx, r11d
    rbx = t6;

    // 0x1423f2d2c: and ebx, r14d
    rbx = t7;

    // 0x1423f2d32: adc r11d, 0
    r11 = t8;

    // 0x1423f2d36: mov ecx, r11d
    rcx = t8;

    // 0x1423f2d39: shl r11, 0x1f
    r11 = t9;

    // 0x1423f2d3d: or r8, r11
    r8 = t10;

    // 0x1423f2d40: and ecx, r14d
    rcx = t11;

    // 0x1423f2d43: mov r11, r10
    r11 = v2794;

    // 0x1423f2d46: shr r11, 0x3e
    r11 = t12;

    // 0x1423f2d4c: adc r11b, 0
    r11 = t13;

    // 0x1423f2d50: movzx ecx, r11b
    rcx = t14;

    // 0x1423f2d54: shl rcx, 0x3e
    rcx = t15;

    // 0x1423f2d62: and r8, r11
    r8 = t16;

    // 0x1423f2d6c: sub r8, r11
    r8 = t17;

    // 0x1423f2d6f: add r8, rcx
    r8 = t18;

    // 0x1423f2d7c: mov r14, r10
    r14 = v2794;

    // 0x1423f2d7f: xor r14, rbx
    r14 = t19;

    // 0x1423f2d82: imul r14, rbx
    r14 = t20;

    // 0x1423f2d86: mov rcx, r14
    rcx = v3159;

    // 0x1423f2d89: shr rcx, 0x3c
    rcx = t21;

    // 0x1423f2d8d: mov r11, r14
    r11 = v3159;

    // 0x1423f2d90: shr r11, 0x20
    r11 = t22;

    // 0x1423f2d94: shr r11, cl
    r11 = t23;

    // 0x1423f2d97: xor r11, r14
    r11 = t24;

    // 0x1423f2da4: mov r13, r12
    r13 = v2673;

    // 0x1423f2dae: mov r12, r10
    r12 = v2794;

    // 0x1423f2db1: xor r12, r15
    r12 = t25;

    // 0x1423f2db4: imul r12, r15
    r12 = t26;

    // 0x1423f2db8: mov rcx, r12
    rcx = v3219;

    // 0x1423f2dbb: shr rcx, 0x3c
    rcx = t27;

    // 0x1423f2dbf: mov r14, r12
    r14 = v3219;

    // 0x1423f2dc2: shr r14, 0x20
    r14 = t28;

    // 0x1423f2dc6: shr r14, cl
    r14 = t29;

    // 0x1423f2dc9: imul r11, rbx
    r11 = t30;

    // 0x1423f2dcd: xor r14, r12
    r14 = t31;

    // 0x1423f2dd0: imul r14, r15
    r14 = t32;

    // 0x1423f2dd4: xor r14, r11
    r14 = t33;

    // 0x1423f2de1: mov r15, r10
    r15 = v2794;

    // 0x1423f2de4: xor r15, rbx
    r15 = t34;

    // 0x1423f2de7: imul r15, rbx
    r15 = t35;

    // 0x1423f2deb: mov rcx, r15
    rcx = v3281;

    // 0x1423f2dee: shr rcx, 0x3c
    rcx = t36;

    // 0x1423f2df2: mov r12, r15
    r12 = v3281;

    // 0x1423f2df5: shr r12, 0x20
    r12 = t37;

    // 0x1423f2df9: shr r12, cl
    r12 = t38;

    // 0x1423f2e06: xor rcx, r14
    rcx = t39;

    // 0x1423f2e09: xor r12, r15
    r12 = t40;

    // 0x1423f2e0c: imul r12, rbx
    r12 = t41;

    // 0x1423f2e10: xor r12, r11
    r12 = t42;

    // 0x1423f2e1d: xor rbx, r12
    rbx = t43;

    // 0x1423f2e20: or rbx, rcx
    rbx = t44;

    // 0x1423f2e2d: xor r10, r14
    r10 = t45;

    // 0x1423f2e30: imul r10, r14
    r10 = t46;

    // 0x1423f2e34: mov rcx, r10
    rcx = v3362;

    // 0x1423f2e37: shr rcx, 0x3c
    rcx = t47;

    // 0x1423f2e3b: mov r15, r10
    r15 = v3362;

    // 0x1423f2e3e: shr r15, 0x20
    r15 = t48;

    // 0x1423f2e42: shr r15, cl
    r15 = t49;

    // 0x1423f2e45: xor r15, r10
    r15 = t50;

    // 0x1423f2e48: imul r15, r14
    r15 = t51;

    // 0x1423f2e4c: xor r15, r11
    r15 = t52;

    // 0x1423f2e59: xor rcx, r15
    rcx = t53;

    // 0x1423f2e5c: or rcx, rbx
    rcx = t54;

    // 0x1423f2e5f: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x1423f2e6d: setne r10b
    r10 = t55;

    // 0x1423f2e71: mov r11d, ecx
    r11 = t56;

    // 0x1423f2e7e: mov r14, r11
    r14 = v3441;

    // 0x1423f2e81: xor r14, rbx
    r14 = t57;

    // 0x1423f2e84: imul r14, rbx
    r14 = t58;

    // 0x1423f2e88: mov rcx, r14
    rcx = v3454;

    // 0x1423f2e8b: shr rcx, 0x3c
    rcx = t59;

    // 0x1423f2e8f: mov r15, r14
    r15 = v3454;

    // 0x1423f2e92: shr r15, 0x20
    r15 = t60;

    // 0x1423f2e96: shr r15, cl
    r15 = t61;

    // 0x1423f2e99: xor r15, r14
    r15 = t62;

    // 0x1423f2e9c: imul r15, rbx
    r15 = t63;

    // 0x1423f2eaa: mov r12, r11
    r12 = v3441;

    // 0x1423f2ead: xor r12, r14
    r12 = t64;

    // 0x1423f2eb0: imul r12, r14
    r12 = t65;

    // 0x1423f2eb4: mov rcx, r12
    rcx = v3505;

    // 0x1423f2eb7: shr rcx, 0x3c
    rcx = t66;

    // 0x1423f2ebb: mov rbx, r12
    rbx = v3505;

    // 0x1423f2ebe: shr rbx, 0x20
    rbx = t67;

    // 0x1423f2ec2: shr rbx, cl
    rbx = t68;

    // 0x1423f2ec5: xor rbx, r12
    rbx = t69;

    // 0x1423f2ec8: imul rbx, r14
    rbx = t70;

    // 0x1423f2ecc: xor r15, rbx
    r15 = t71;

    // 0x1423f2ed9: xor r14, r15
    r14 = t72;

    // 0x1423f2ee6: mov r12, r11
    r12 = v3441;

    // 0x1423f2ee9: xor r12, r15
    r12 = t73;

    // 0x1423f2eec: imul r12, r15
    r12 = t74;

    // 0x1423f2ef0: mov rcx, r12
    rcx = v3572;

    // 0x1423f2ef3: shr rcx, 0x3c
    rcx = t75;

    // 0x1423f2ef7: mov r13, r12
    r13 = v3572;

    // 0x1423f2efa: shr r13, 0x20
    r13 = t76;

    // 0x1423f2efe: shr r13, cl
    r13 = t77;

    // 0x1423f2f01: xor r13, r12
    r13 = t78;

    // 0x1423f2f04: imul r13, r15
    r13 = t79;

    // 0x1423f2f08: xor r13, rbx
    r13 = t80;

    // 0x1423f2f15: xor r15, r13
    r15 = t81;

    // 0x1423f2f22: xor r11, r12
    r11 = t82;

    // 0x1423f2f25: imul r11, r12
    r11 = t83;

    // 0x1423f2f29: mov rcx, r11
    rcx = v3637;

    // 0x1423f2f2c: shr rcx, 0x3c
    rcx = t84;

    // 0x1423f2f30: mov r13, r11
    r13 = v3637;

    // 0x1423f2f33: shr r13, 0x20
    r13 = t85;

    // 0x1423f2f37: shr r13, cl
    r13 = t86;

    // 0x1423f2f3a: or r15, r14
    r15 = t87;

    // 0x1423f2f3d: xor r13, r11
    r13 = t88;

    // 0x1423f2f40: imul r13, r12
    r13 = t89;

    // 0x1423f2f44: xor r13, rbx
    r13 = t90;

    // 0x1423f2f51: xor rcx, r13
    rcx = t91;

    // 0x1423f2f54: or rcx, r15
    rcx = t92;

    // 0x1423f2f57: sete cl
    rcx = t93;

    // 0x1423f2f5a: lea ebx, [r10 + rcx]
    rbx = t94;

    // 0x1423f2f5e: or cl, r10b
    rcx = t95;

    // 0x1423f2f61: mov r11d, ebx
    r11 = t94;

    // 0x1423f2f64: sub r11b, cl
    r11 = t96;

    // 0x1423f2f6e: seta cl
    rcx = t97;

    // 0x1423f2f74: sbb cl, 0
    rcx = t98;

    // 0x1423f2f7a: shl cl, 5
    rcx = t99;

    // 0x1423f2f7d: mov ebx, r11d
    rbx = t100;

    // 0x1423f2f80: and bl, 0x1f
    rbx = t101;

    // 0x1423f2f83: or bl, cl
    rbx = t102;

    // 0x1423f2f85: movzx ecx, bl
    rcx = t103;

    // 0x1423f2f92: mov r11, rcx
    r11 = v3789;

    // 0x1423f2f95: mov r13, rcx
    r13 = v3789;

    // 0x1423f2f98: xor r11, r10
    r11 = t104;

    // 0x1423f2f9b: imul r11, r10
    r11 = t105;

    // 0x1423f2f9f: mov rcx, r11
    rcx = v3804;

    // 0x1423f2fa2: shr rcx, 0x3c
    rcx = t106;

    // 0x1423f2fa6: mov r12, r11
    r12 = v3804;

    // 0x1423f2fa9: shr r12, 0x20
    r12 = t107;

    // 0x1423f2fad: shr r12, cl
    r12 = t108;

    // 0x1423f2fba: mov r14, r13
    r14 = v3795;

    // 0x1423f2fbd: xor r14, rbx
    r14 = t109;

    // 0x1423f2fc0: imul r14, rbx
    r14 = t110;

    // 0x1423f2fc4: mov rcx, r14
    rcx = v3844;

    // 0x1423f2fc7: shr rcx, 0x3c
    rcx = t111;

    // 0x1423f2fcb: mov r15, r14
    r15 = v3844;

    // 0x1423f2fce: shr r15, 0x20
    r15 = t112;

    // 0x1423f2fd2: shr r15, cl
    r15 = t113;

    // 0x1423f2fd5: xor r12, r11
    r12 = t114;

    // 0x1423f2fd8: imul r12, r10
    r12 = t115;

    // 0x1423f2fdc: xor r15, r14
    r15 = t116;

    // 0x1423f2fdf: imul r15, rbx
    r15 = t117;

    // 0x1423f2fe3: xor r15, r12
    r15 = t118;

    // 0x1423f2ff3: sete r14b
    r14 = t119;

    // 0x1423f300c: mov r11, r13
    r11 = v3795;

    // 0x1423f300f: xor r11, r10
    r11 = t120;

    // 0x1423f3012: imul r11, r10
    r11 = t121;

    // 0x1423f3016: mov rcx, r11
    rcx = v3940;

    // 0x1423f3019: shr rcx, 0x3c
    rcx = t122;

    // 0x1423f301d: mov rbx, r11
    rbx = v3940;

    // 0x1423f3020: shr rbx, 0x20
    rbx = t123;

    // 0x1423f3024: shr rbx, cl
    rbx = t124;

    // 0x1423f3027: xor rbx, r11
    rbx = t125;

    // 0x1423f302a: imul rbx, r10
    rbx = t126;

    // 0x1423f302e: xor rbx, r12
    rbx = t127;

    // 0x1423f3048: sete r10b
    r10 = t128;

    // 0x1423f304c: mov r15, r10
    r15 = v4015;

    // 0x1423f3060: mov r11, r13
    r11 = v3795;

    // 0x1423f3063: xor r11, r10
    r11 = t129;

    // 0x1423f3066: imul r11, r10
    r11 = t130;

    // 0x1423f306a: mov rcx, r11
    rcx = v4041;

    // 0x1423f306d: shr rcx, 0x3c
    rcx = t131;

    // 0x1423f3071: mov rbx, r11
    rbx = v4041;

    // 0x1423f3074: shr rbx, 0x20
    rbx = t132;

    // 0x1423f3078: shr rbx, cl
    rbx = t133;

    // 0x1423f307b: xor rbx, r11
    rbx = t134;

    // 0x1423f307e: imul rbx, r10
    rbx = t135;

    // 0x1423f3082: mov ecx, r15d
    rcx = t136;

    // 0x1423f3085: and cl, r14b
    rcx = t137;

    // 0x1423f3088: xor rbx, r12
    rbx = t138;

    // 0x1423f3098: mov r10, qword ptr [rbp - 0x150]
    r10 = v2673;

    // 0x1423f309f: mov r11, qword ptr [r10]
    r11 = v2710;

    // 0x1423f30a9: mov r11, qword ptr [r10 + 8]
    r11 = v2048;

    // 0x1423f30c4: mov r11, qword ptr [r10 + 0xc0]
    r11 = v2390;

    // 0x1423f30d2: mov r11, qword ptr [r10 + 0xe8]
    r11 = v2051;

    // 0x1423f30e0: mov r11, qword ptr [r10 + 0xf0]
    r11 = v2406;

    // 0x1423f30eb: mov r11, qword ptr [r10 + 0x120]
    r11 = v2057;

    // 0x1423f30f9: mov rbx, qword ptr [r10 + 0x158]
    rbx = v2059;

    // 0x1423f311c: mov r11, qword ptr [r10 + 0x170]
    r11 = v2049;

    // 0x1423f3162: movdqu xmm0, xmmword ptr [r9 + r14]
    zmm0 = 0x0;

    // 0x1423f316e: sete r9b
    r9 = t139;

    // 0x1423f3183: mov r10, qword ptr [rbp - 0x80]
    r10 = v2796;

    // 0x1423f3197: movzx ecx, cl
    rcx = t140;

    // 0x1423f319a: and ecx, r9d
    rcx = t141;

    // 0x1423f31a4: imul r8, rcx
    r8 = t142;

    // 0x1423f31a8: sub rax, r8
    rax = t143;

    // 0x1423f31b5: add rcx, rax
    rcx = t144;

    // 0x1423f31bc: add r8, r11
    r8 = t145;

    // 0x1423f31bf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2847;

    // 0x1423f31c3: imul rcx, rsi
    rcx = v4377;

    // 0x1423f31e8: imul rcx, rsi
    rcx = v4422;

    // 0x1423f31ec: movdqu xmm1, xmmword ptr [rcx + r14]
    zmm1 = 0x0;

    // 0x1423f3203: mov rdx, rbx
    rdx = v4214;

    // 0x1423f3206: and rdx, rcx
    rdx = t146;

    // 0x1423f320d: lea rax, [rbx + 0x152]
    rax = t147;

    // 0x1423f3214: and rax, rcx
    rax = t148;

    // 0x1423f3217: shr rbx, 0x25
    rbx = t149;

    // 0x1423f3222: adc ebx, 0
    rbx = t150;

    // 0x1423f3225: shl rbx, 0x25
    rbx = t151;

    // 0x1423f3229: or rbx, rax
    rbx = t152;

    // 0x1423f322c: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1423f3231: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1423f3236: sub r11, rbx
    r11 = t153;

    // 0x1423f323d: sub rbx, r14
    rbx = t154;

    // 0x1423f324c: mov rcx, r12
    rcx = v4569;

    // 0x1423f3258: mov rdx, r9
    rdx = v4580;

    // 0x1423f3266: mov rax, r12
    rax = v4569;

    // 0x1423f326d: mov rsi, r9
    rsi = v4580;

    // 0x1423f329a: mov rcx, rdx
    rcx = v4709;

    // 0x1423f329d: mov r10, rdx
    r10 = v4709;

    // 0x1423f32b2: mov rsi, r14
    rsi = v4742;

    // 0x1423f32da: mov rax, r10
    rax = v4713;

    // 0x1423f32e1: mov rcx, r14
    rcx = v4742;

    // 0x1423f3311: mov rcx, r12
    rcx = v4569;

    // 0x1423f3318: mov rdx, r9
    rdx = v4580;

    // 0x1423f333f: mov rcx, r12
    rcx = v4569;

    // 0x1423f3346: mov rsi, r9
    rsi = v4580;

    // 0x1423f33df: mov rcx, r11
    rcx = v5128;

    // 0x1423f33f0: mov rsi, rcx
    rsi = v5248;

    // 0x1423f33f3: mov r11, rcx
    r11 = v5248;

    // 0x1423f33f6: xor rsi, rdx
    rsi = v5255;

    // 0x1423f33fd: mov rcx, rsi
    rcx = v5268;

    // 0x1423f3404: mov rax, rsi
    rax = v5268;

    // 0x1423f341b: mov r10, r11
    r10 = v5259;

    // 0x1423f341e: mov r15, r11
    r15 = v5259;

    // 0x1423f3421: xor r10, rsi
    r10 = v5304;

    // 0x1423f3428: mov rcx, r10
    rcx = v5317;

    // 0x1423f342f: mov r11, r10
    r11 = v5317;

    // 0x1423f3451: mov rsi, r15
    rsi = v5308;

    // 0x1423f345b: xor rsi, rdx
    rsi = v5368;

    // 0x1423f3462: mov rcx, rsi
    rcx = v5390;

    // 0x1423f3469: mov r10, rsi
    r10 = v5390;

    // 0x1423f34b3: mov rdx, r15
    rdx = v5308;

    // 0x1423f34b6: xor rdx, rax
    rdx = v5488;

    // 0x1423f34bd: mov rcx, rdx
    rcx = v5499;

    // 0x1423f34c4: mov rsi, rdx
    rsi = v5499;

    // 0x1423f35ea: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4709;

    // 0x1423f364a: mov rcx, rdi
    rcx = v6023;

    // 0x1423f3651: mov rax, r14
    rax = v4742;

    // 0x1423f365d: mov rcx, rsi
    rcx = v6212;

    // 0x1423f3664: or r11, rcx
    r11 = v6216;

    // 0x1423f366b: mov rcx, rdi
    rcx = v6023;

    // 0x1423f3672: mov rdx, r14
    rdx = v4742;

    // 0x1423f36aa: or r11, rax
    r11 = v6326;

    // 0x1423f36ad: mov rcx, r12
    rcx = v4569;

    // 0x1423f36b4: mov rdx, r9
    rdx = v4580;

    // 0x1423f36c3: mov rcx, r10
    rcx = v6377;

    // 0x1423f36d7: or r11, rcx
    r11 = v6381;

    // 0x1423f36e1: mov rcx, r12
    rcx = v4569;

    // 0x1423f36e8: mov rsi, r9
    rsi = v4580;

    // 0x1423f3721: or r11, rax
    r11 = v6507;

    // 0x1423f3724: mov rdx, r14
    rdx = v4742;

    // 0x1423f372b: mov rcx, rdi
    rcx = v6023;

    // 0x1423f373a: mov rdx, r10
    rdx = v6558;

    // 0x1423f374e: or r11, rdx
    r11 = v6562;

    // 0x1423f3751: mov rdx, r12
    rdx = v4569;

    // 0x1423f3761: mov r15, r9
    r15 = v4580;

    // 0x1423f376d: mov rdx, r14
    rdx = v4742;

    // 0x1423f3774: mov rsi, r12
    rsi = v4569;

    // 0x1423f3782: mov rsi, rdi
    rsi = v6023;

    // 0x1423f3789: mov rdi, r9
    rdi = v4580;

    // 0x1423f37d0: or r11, rax
    r11 = v6761;

    // 0x1423f37e4: mov rcx, rsi
    rcx = v6810;

    // 0x1423f37f8: or r11, rcx
    r11 = v6814;

    // 0x1423f37ff: mov rcx, r9
    rcx = v4580;

    // 0x1423f3806: mov rdx, r12
    rdx = v4569;

    // 0x1423f383e: or r11, rax
    r11 = v6933;

    // 0x1423f384b: mov rdx, r11
    rdx = v6949;

    // 0x1423f384e: xor rdx, rax
    rdx = v6956;

    // 0x1423f3855: mov rcx, rdx
    rcx = v6967;

    // 0x1423f385c: mov rsi, rdx
    rsi = v6967;

    // 0x1423f386d: mov rdi, rsi
    rdi = v7003;

    // 0x1423f387e: mov rdx, r11
    rdx = v6949;

    // 0x1423f3881: xor rdx, rax
    rdx = v7020;

    // 0x1423f3888: mov rcx, rdx
    rcx = v7031;

    // 0x1423f388f: mov rsi, rdx
    rsi = v7031;

    // 0x1423f38bd: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4385;

    // 0x1423f38fd: mov rsi, rdi
    rsi = v7101;

    // 0x1423f395a: mov r13, qword ptr [rbp - 0x40]
    r13 = v4709;

    // 0x1423f3a17: mov rcx, r14
    rcx = v4742;

    // 0x1423f3a1e: mov rdi, r13
    rdi = v7391;

    // 0x1423f3a21: mov rdx, r13
    rdx = v7391;

    // 0x1423f3a30: mov rcx, r9
    rcx = v7747;

    // 0x1423f3a37: or r10, rcx
    r10 = v7751;

    // 0x1423f3a41: mov rcx, r14
    rcx = v4742;

    // 0x1423f3a48: mov rsi, r13
    rsi = v7391;

    // 0x1423f3a81: or r10, rax
    r10 = v7868;

    // 0x1423f3a84: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6587;

    // 0x1423f3a93: mov rcx, rdx
    rcx = v7903;

    // 0x1423f3aa7: or r10, rcx
    r10 = v7907;

    // 0x1423f3ab6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6647;

    // 0x1423f3aed: or r10, rax
    r10 = v8026;

    // 0x1423f3b03: mov rcx, r9
    rcx = v8068;

    // 0x1423f3b17: or r10, rcx
    r10 = v8072;

    // 0x1423f3b21: mov rcx, r14
    rcx = v4742;

    // 0x1423f3b28: mov rsi, r13
    rsi = v7391;

    // 0x1423f3b61: or r10, rax
    r10 = v8207;

    // 0x1423f3b83: mov rax, rsi
    rax = v8258;

    // 0x1423f3b8a: or r10, rax
    r10 = v8262;

    // 0x1423f3b99: mov rax, r13
    rax = v7391;

    // 0x1423f3bd3: or r10, rax
    r10 = v8386;

    // 0x1423f3be0: mov rdx, r10
    rdx = v8393;

    // 0x1423f3be3: xor rdx, rax
    rdx = v8400;

    // 0x1423f3bea: mov rcx, rdx
    rcx = v8411;

    // 0x1423f3bf1: mov r9, rdx
    r9 = v8411;

    // 0x1423f3c05: mov rdi, r10
    rdi = v8393;

    // 0x1423f3c08: xor rdi, rsi
    rdi = v8440;

    // 0x1423f3c0f: mov rcx, rdi
    rcx = v8451;

    // 0x1423f3c16: mov r8, rdi
    r8 = v8451;

    // 0x1423f3c48: mov rsi, r11
    rsi = v6949;

    // 0x1423f3c4b: xor rsi, rdx
    rsi = v8518;

    // 0x1423f3c52: mov rcx, rsi
    rcx = v8529;

    // 0x1423f3c59: mov r8, rsi
    r8 = v8529;

    // 0x1423f3c6a: mov r15, qword ptr [rbp - 0x38]
    r15 = v7003;

    // 0x1423f3c88: mov r8, r10
    r8 = v8393;

    // 0x1423f3c8b: xor r8, rsi
    r8 = v8587;

    // 0x1423f3c92: mov rcx, r8
    rcx = v8598;

    // 0x1423f3c99: mov rdx, r8
    rdx = v8598;

    // 0x1423f3cad: mov r13, r9
    r13 = v8487;

    // 0x1423f3cc1: mov r9, r11
    r9 = v6949;

    // 0x1423f3cc4: xor r9, rsi
    r9 = v8658;

    // 0x1423f3ccb: mov rcx, r9
    rcx = v8669;

    // 0x1423f3cd2: mov r14, r9
    r14 = v8669;

    // 0x1423f3d0e: mov rsi, r10
    rsi = v8393;

    // 0x1423f3d11: xor rsi, rdx
    rsi = v8737;

    // 0x1423f3d18: mov rcx, rsi
    rcx = v8748;

    // 0x1423f3d1f: mov r14, rsi
    r14 = v8748;

    // 0x1423f3d40: or rcx, rax
    rcx = v8511;

    // 0x1423f3d43: mov rax, qword ptr [rbp - 0x140]
    rax = v5470;

    // 0x1423f3d4a: or rax, qword ptr [rbp - 0x148]
    rax = v5421;

    // 0x1423f3d51: or rax, qword ptr [rbp - 0x88]
    rax = v5548;

    // 0x1423f3d58: or rax, r8
    rax = v8700;

    // 0x1423f3d5b: or rax, rcx
    rax = v8804;

    // 0x1423f3d5e: or rax, rdi
    rax = v8580;

    // 0x1423f3d72: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4531;

    // 0x1423f3d7a: mov r8, rax
    r8 = v8864;

    // 0x1423f3d7d: add rcx, qword ptr [rbp - 0xb8]
    rcx = v4550;

    // 0x1423f3d84: mov r12, qword ptr [rbp - 0x30]
    r12 = v2847;

    // 0x1423f3d88: imul rcx, r12
    rcx = v8874;

    // 0x1423f3d90: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4214;

    // 0x1423f3d97: lea rax, [rdx + 0x14e]
    rax = t155;

    // 0x1423f3d9e: mov rdi, rbx
    rdi = v7875;

    // 0x1423f3da1: and rax, rbx
    rax = t156;

    // 0x1423f3da4: mov r15, qword ptr [rbp - 0x20]
    r15 = v4451;

    // 0x1423f3dab: mov r14, qword ptr [rbp - 0x10]
    r14 = v4478;

    // 0x1423f3daf: mov ecx, r14d
    rcx = t157;

    // 0x1423f3db2: adc ecx, 0
    rcx = t158;

    // 0x1423f3db5: shl rcx, 0x25
    rcx = t159;

    // 0x1423f3db9: or rcx, rax
    rcx = t160;

    // 0x1423f3dc3: mov r13, rbx
    r13 = v8950;

    // 0x1423f3dc6: sub r13, rcx
    r13 = t161;

    // 0x1423f3dd0: sub rcx, rax
    rcx = t162;

    // 0x1423f3ddb: add r13, rcx
    r13 = v8964;

    // 0x1423f3dde: imul r13, r12
    r13 = v8987;

    // 0x1423f3de2: lea rcx, [rdx + 0x14c]
    rcx = t163;

    // 0x1423f3de9: and rcx, rdi
    rcx = t164;

    // 0x1423f3def: mov rdx, r14
    rdx = v8922;

    // 0x1423f3df2: adc edx, 0
    rdx = t165;

    // 0x1423f3df5: shl rdx, 0x25
    rdx = t166;

    // 0x1423f3df9: or rdx, rcx
    rdx = t167;

    // 0x1423f3dfc: sub rbx, rdx
    rbx = t168;

    // 0x1423f3dff: sub rdx, rax
    rdx = t169;

    // 0x1423f3e02: mov r15, rdx
    r15 = v9049;

    // 0x1423f3e0f: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4283;

    // 0x1423f3e16: mov rsi, rax
    rsi = v9061;

    // 0x1423f3e19: xor rsi, rdx
    rsi = v9059;

    // 0x1423f3e20: mov rcx, rsi
    rcx = v9072;

    // 0x1423f3e27: mov rdi, rsi
    rdi = v9072;

    // 0x1423f3e2e: shr rdi, cl
    rdi = v9087;

    // 0x1423f3e35: add rbx, r15
    rbx = v9057;

    // 0x1423f3e3f: mov r15, rdi
    r15 = v9120;

    // 0x1423f3e4c: mov r8, rax
    r8 = v9061;

    // 0x1423f3e4f: xor r8, rdx
    r8 = v9126;

    // 0x1423f3e56: mov rcx, r8
    rcx = v9137;

    // 0x1423f3e5d: mov rdi, r8
    rdi = v9137;

    // 0x1423f3e71: mov r9, rax
    r9 = v9061;

    // 0x1423f3e74: xor r9, rsi
    r9 = v9166;

    // 0x1423f3e7b: mov rcx, r9
    rcx = v9177;

    // 0x1423f3e82: mov r14, r9
    r14 = v9177;

    // 0x1423f3eaa: mov r9, rcx
    r9 = v9237;

    // 0x1423f3ebe: mov rsi, rax
    rsi = v9061;

    // 0x1423f3ec1: xor rsi, rdx
    rsi = v9257;

    // 0x1423f3ec8: mov rcx, rsi
    rcx = v9268;

    // 0x1423f3ecf: mov r8, rsi
    r8 = v9268;

    // 0x1423f3ef7: imul rbx, r12
    rbx = v9105;

    // 0x1423f3f2b: xor rax, rsi
    rax = v9394;

    // 0x1423f3f32: mov rcx, rax
    rcx = v9403;

    // 0x1423f3f39: mov r9, rax
    r9 = v9403;

    // 0x1423f3f6b: mov rax, rcx
    rax = v9474;

    // 0x1423f3f7f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3795;

    // 0x1423f3f86: xor rsi, rdx
    rsi = t170;

    // 0x1423f3f89: imul rsi, rdx
    rsi = t171;

    // 0x1423f3f8d: mov rcx, rsi
    rcx = v9505;

    // 0x1423f3f90: shr rcx, 0x3c
    rcx = t172;

    // 0x1423f3f94: mov rdi, rsi
    rdi = v9505;

    // 0x1423f3f97: shr rdi, 0x20
    rdi = t173;

    // 0x1423f3f9b: shr rdi, cl
    rdi = t174;

    // 0x1423f3f9e: xor rdi, rsi
    rdi = t175;

    // 0x1423f3fa1: imul rdi, rdx
    rdi = t176;

    // 0x1423f3fa5: xor rdi, qword ptr [rbp - 0x90]
    rdi = t177;

    // 0x1423f3fb7: mov rcx, rdi
    rcx = v9545;

    // 0x1423f3fba: sub rcx, r14
    rcx = v9567;

    // 0x1423f3fc7: add r9, rcx
    r9 = t178;

    // 0x1423f3fca: movzx r15d, byte ptr [rbp - 0x50]
    r15 = t179;

    // 0x1423f3fcf: shl r15, 0x20
    r15 = t180;

    // 0x1423f3fd3: add r15, qword ptr [rbp - 0x120]
    r15 = v9591;

    // 0x1423f3fda: movzx ecx, byte ptr [rbp - 0x58]
    rcx = t181;

    // 0x1423f3fde: shl rcx, 0x25
    rcx = t182;

    // 0x1423f3fec: and r15, rax
    r15 = t183;

    // 0x1423f3fef: or r15, rcx
    r15 = t184;

    // 0x1423f3ffc: and r15, rax
    r15 = t185;

    // 0x1423f4009: mov rsi, r15
    rsi = v9635;

    // 0x1423f400c: xor rsi, r8
    rsi = t186;

    // 0x1423f400f: imul rsi, r8
    rsi = t187;

    // 0x1423f4013: mov rcx, rsi
    rcx = v9653;

    // 0x1423f4016: shr rcx, 0x3c
    rcx = t188;

    // 0x1423f401a: mov rdx, rsi
    rdx = v9653;

    // 0x1423f401d: shr rdx, 0x20
    rdx = t189;

    // 0x1423f4021: shr rdx, cl
    rdx = t190;

    // 0x1423f4024: xor rdx, rsi
    rdx = t191;

    // 0x1423f4031: mov r12, r15
    r12 = v9635;

    // 0x1423f4034: xor r12, rsi
    r12 = t192;

    // 0x1423f4037: imul r12, rsi
    r12 = t193;

    // 0x1423f403b: mov rcx, r12
    rcx = v9700;

    // 0x1423f403e: shr rcx, 0x3c
    rcx = t194;

    // 0x1423f4042: mov rdi, r12
    rdi = v9700;

    // 0x1423f4045: shr rdi, 0x20
    rdi = t195;

    // 0x1423f4049: shr rdi, cl
    rdi = t196;

    // 0x1423f404c: imul rdx, r8
    rdx = t197;

    // 0x1423f4050: xor rdi, r12
    rdi = t198;

    // 0x1423f4053: imul rdi, rsi
    rdi = t199;

    // 0x1423f4057: imul r9, qword ptr [rbp - 0xd0]
    r9 = t200;

    // 0x1423f405f: xor rdx, rdi
    rdx = t201;

    // 0x1423f406c: xor rax, rdx
    rax = t202;

    // 0x1423f4076: sete bl
    rbx = t203;

    // 0x1423f4086: mov rsi, r15
    rsi = v9635;

    // 0x1423f4089: xor rsi, rdx
    rsi = t204;

    // 0x1423f408c: imul rsi, rdx
    rsi = t205;

    // 0x1423f4090: mov rcx, rsi
    rcx = v9792;

    // 0x1423f4093: shr rcx, 0x3c
    rcx = t206;

    // 0x1423f4097: mov r8, rsi
    r8 = v9792;

    // 0x1423f409a: shr r8, 0x20
    r8 = t207;

    // 0x1423f409e: shr r8, cl
    r8 = t208;

    // 0x1423f40a1: xor r8, rsi
    r8 = t209;

    // 0x1423f40a4: imul r8, rdx
    r8 = t210;

    // 0x1423f40a8: xor r8, rdi
    r8 = t211;

    // 0x1423f40b7: xor rax, r8
    rax = t212;

    // 0x1423f40c1: sete cl
    rcx = t213;

    // 0x1423f40c4: mov rax, rcx
    rax = v9866;

    // 0x1423f40d8: mov rsi, r15
    rsi = v9635;

    // 0x1423f40db: xor rsi, rdx
    rsi = t214;

    // 0x1423f40de: imul rsi, rdx
    rsi = t215;

    // 0x1423f40e2: mov rcx, rsi
    rcx = v9892;

    // 0x1423f40e5: shr rcx, 0x3c
    rcx = t216;

    // 0x1423f40e9: mov r8, rsi
    r8 = v9892;

    // 0x1423f40ec: shr r8, 0x20
    r8 = t217;

    // 0x1423f40f0: shr r8, cl
    r8 = t218;

    // 0x1423f40f3: xor r8, rsi
    r8 = t219;

    // 0x1423f40f6: imul r8, rdx
    r8 = t220;

    // 0x1423f40fa: mov r12d, eax
    r12 = t221;

    // 0x1423f40fd: and r12b, bl
    r12 = t222;

    // 0x1423f4100: xor r8, rdi
    r8 = t223;

    // 0x1423f410f: xor rax, r8
    rax = t224;

    // 0x1423f4120: mov rax, qword ptr [rbp - 0x18]
    rax = v8884;

    // 0x1423f4135: sete dl
    rdx = t225;

    // 0x1423f4138: mov r13d, edx
    r13 = t226;

    // 0x1423f414b: xor r15, rax
    r15 = t227;

    // 0x1423f414e: imul r15, rax
    r15 = t228;

    // 0x1423f4152: mov rcx, r15
    rcx = v10023;

    // 0x1423f4155: shr rcx, 0x3c
    rcx = t229;

    // 0x1423f4159: mov rdx, r15
    rdx = v10023;

    // 0x1423f415c: shr rdx, 0x20
    rdx = t230;

    // 0x1423f4160: shr rdx, cl
    rdx = t231;

    // 0x1423f4163: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9335;

    // 0x1423f4171: xor rdx, r15
    rdx = t232;

    // 0x1423f4174: imul rdx, rax
    rdx = t233;

    // 0x1423f4178: xor rdx, rdi
    rdx = t234;

    // 0x1423f417b: mov rdi, rdx
    rdi = v10074;

    // 0x1423f4185: add r9, r14
    r9 = v9744;

    // 0x1423f4192: xor r10, rax
    r10 = v10102;

    // 0x1423f4199: mov rcx, r10
    rcx = v10111;

    // 0x1423f41a0: mov rdx, r10
    rdx = v10111;

    // 0x1423f41ad: mov r8, rdx
    r8 = v10140;

    // 0x1423f41ba: mov r10, qword ptr [rbp - 0x128]
    r10 = v5308;

    // 0x1423f41c1: xor r10, rsi
    r10 = v10149;

    // 0x1423f41c8: mov rcx, r10
    rcx = v10160;

    // 0x1423f41cf: mov rdx, r10
    rdx = v10160;

    // 0x1423f41f6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2796;

    // 0x1423f4213: xor r11, rsi
    r11 = v10254;

    // 0x1423f421a: mov rcx, r11
    rcx = v10263;

    // 0x1423f4221: mov r10, r11
    r10 = v10263;

    // 0x1423f4239: movzx ecx, r12b
    rcx = t235;

    // 0x1423f423d: and ecx, r13d
    rcx = t236;

    // 0x1423f4247: sub rdi, r9
    rdi = t237;

    // 0x1423f4254: add rdi, rdx
    rdi = t238;

    // 0x1423f4257: imul rdi, rcx
    rdi = t239;

    // 0x1423f425b: add rdi, r9
    rdi = t240;

    // 0x1423f427a: sub r8, rdi
    r8 = t241;

    // 0x1423f427d: add r8, r10
    r8 = t242;

    // 0x1423f428e: add rcx, r8
    rcx = t243;

    // 0x1423f4291: imul rcx, rax
    rcx = v10448;

    // 0x1423f4303: mov r13, r8
    r13 = v10620;

    // 0x1423f4322: mov r14, qword ptr [rbp - 0x20]
    r14 = v9980;

    // 0x1423f442a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2796;

    // 0x1423f4446: mov r15, rdi
    r15 = v11142;

    // 0x1423f4466: mov rdi, r10
    rdi = v11212;

    // 0x1423f4469: xor rdi, rsi
    rdi = v11219;

    // 0x1423f4470: mov rcx, rdi
    rcx = v11230;

    // 0x1423f4477: mov rax, rdi
    rax = v11230;

    // 0x1423f4492: mov rdi, r10
    rdi = v11212;

    // 0x1423f4495: xor rdi, rsi
    rdi = v11270;

    // 0x1423f449c: mov rcx, rdi
    rcx = v11281;

    // 0x1423f44a3: mov r8, rdi
    r8 = v11281;

    // 0x1423f44ce: mov r8, r10
    r8 = v11212;

    // 0x1423f44d1: xor r8, rdi
    r8 = v11337;

    // 0x1423f44d8: mov rcx, r8
    rcx = v11348;

    // 0x1423f44df: mov r9, r8
    r9 = v11348;

    // 0x1423f450a: xor r10, r8
    r10 = v11404;

    // 0x1423f4511: mov rcx, r10
    rcx = v11413;

    // 0x1423f4518: mov r9, r10
    r9 = v11413;

    // 0x1423f4556: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v10456;

    // 0x1423f455d: mov r9, qword ptr [rbp - 0x50]
    r9 = v10427;

    // 0x1423f4561: sub r9, r12
    r9 = t244;

    // 0x1423f456e: mov r10, qword ptr [rbp - 0x68]
    r10 = v4188;

    // 0x1423f4572: mov rdi, r10
    rdi = v11538;

    // 0x1423f4575: xor rdi, rsi
    rdi = v11536;

    // 0x1423f457c: mov rcx, rdi
    rcx = v11549;

    // 0x1423f4583: mov r8, rdi
    r8 = v11549;

    // 0x1423f4597: add rdx, r9
    rdx = t245;

    // 0x1423f45ab: mov r9, r10
    r9 = v11538;

    // 0x1423f45ae: xor r9, rdi
    r9 = v11599;

    // 0x1423f45b5: mov rcx, r9
    rcx = v11610;

    // 0x1423f45bc: mov rsi, r9
    rsi = v11610;

    // 0x1423f45e7: mov r9, r10
    r9 = v11538;

    // 0x1423f45ea: mov r11, r10
    r11 = v11538;

    // 0x1423f45ed: xor r9, r8
    r9 = v11666;

    // 0x1423f45f4: mov rcx, r9
    rcx = v11679;

    // 0x1423f45fb: mov r10, r9
    r10 = v11679;

    // 0x1423f4602: shr r10, cl
    r10 = v11694;

    // 0x1423f462d: mov r10, qword ptr [rbp - 0x30]
    r10 = v2847;

    // 0x1423f4638: imul rdx, r8
    rdx = v11580;

    // 0x1423f464c: mov r8, r11
    r8 = v11670;

    // 0x1423f464f: xor r8, rdi
    r8 = v11795;

    // 0x1423f4656: mov rcx, r8
    rcx = v11806;

    // 0x1423f465d: mov r9, r8
    r9 = v11806;

    // 0x1423f4692: mov r8, r11
    r8 = v11670;

    // 0x1423f4695: xor r8, rdi
    r8 = v11879;

    // 0x1423f469c: mov rcx, r8
    rcx = v11890;

    // 0x1423f46a3: mov r9, r8
    r9 = v11890;

    // 0x1423f46be: mov r8, qword ptr [rbp - 0x58]
    r8 = v10363;

    // 0x1423f46c2: lea rsi, [r8 + r12]
    rsi = t246;

    // 0x1423f46c6: add rsi, rdx
    rsi = t247;

    // 0x1423f46c9: mov rdi, r9
    rdi = v11930;

    // 0x1423f46cc: sub rdi, rsi
    rdi = t248;

    // 0x1423f46d9: add rcx, rdi
    rcx = t249;

    // 0x1423f46ea: neg rsi
    rsi = t250;

    // 0x1423f46ed: sub rsi, rcx
    rsi = v12004;

    // 0x1423f46fa: add rdi, rsi
    rdi = t251;

    // 0x1423f46fd: mov rsi, r8
    rsi = v11948;

    // 0x1423f4700: add rsi, qword ptr [rbp - 0x1c8]
    rsi = t252;

    // 0x1423f4707: add rsi, r12
    rsi = t253;

    // 0x1423f470a: add rsi, rdx
    rsi = t254;

    // 0x1423f470d: add rsi, rcx
    rsi = v12048;

    // 0x1423f4710: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8872;

    // 0x1423f471e: mov r9, rcx
    r9 = v12073;

    // 0x1423f4725: add rsi, rdi
    rsi = v12056;

    // 0x1423f472c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10509;

    // 0x1423f4744: mov r8, rcx
    r8 = v12136;

    // 0x1423f474b: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v10620;

    // 0x1423f4769: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9980;

    // 0x1423f4773: mov r11, rsi
    r11 = v12196;

    // 0x1423f477a: sub rsi, rcx
    rsi = v12209;

    // 0x1423f477d: mov rdi, rdx
    rdi = v12198;

    // 0x1423f4780: sub rdi, rcx
    rdi = v12219;

    // 0x1423f4786: mov rcx, rsi
    rcx = v12211;

    // 0x1423f4789: sub rcx, r8
    rcx = v12236;

    // 0x1423f47bc: or rcx, r8
    rcx = v12321;

    // 0x1423f47db: add rsi, qword ptr [rbp - 0x110]
    rsi = v4123;

    // 0x1423f47e2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2815;

    // 0x1423f47e9: or rcx, r14
    rcx = v11982;

    // 0x1423f47f1: or rcx, r9
    rcx = v12079;

    // 0x1423f47f4: or rcx, rax
    rcx = v12371;

    // 0x1423f4802: add rsi, rdx
    rsi = v12337;

    // 0x1423f4816: mov rax, qword ptr [rbp - 0x70]
    rax = v4149;

    // 0x1423f481a: mov rdi, rax
    rdi = v12423;

    // 0x1423f482b: mov r11, rax
    r11 = v12423;

    // 0x1423f4831: mov rcx, rax
    rcx = v12435;

    // 0x1423f4834: add rdx, rdi
    rdx = v12427;

    // 0x1423f4837: mov r8, qword ptr [rbp - 0x78]
    r8 = v4136;

    // 0x1423f483f: add rsi, rdx
    rsi = v12442;

    // 0x1423f4842: mov eax, dword ptr [rbp - 0x160]
    rax = t255;

    // 0x1423f4848: and al, byte ptr [rbp - 1]
    rax = t256;

    // 0x1423f484b: movzx eax, al
    rax = t257;

    // 0x1423f484e: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v9866;

    // 0x1423f4855: and edx, eax
    rdx = t258;

    // 0x1423f4857: mov rax, qword ptr [rbp - 0x200]
    rax = v9452;

    // 0x1423f4872: mov r9, rdi
    r9 = v12511;

    // 0x1423f487c: mov eax, dword ptr [rbp - 0x100]
    rax = t259;

    // 0x1423f4882: and al, byte ptr [rbp - 0x28]
    rax = t260;

    // 0x1423f4885: movzx eax, al
    rax = t261;

    // 0x1423f4888: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4015;

    // 0x1423f488f: and edi, eax
    rdi = t262;

    // 0x1423f4891: or rdi, r9
    rdi = t263;

    // 0x1423f4894: or rdi, rdx
    rdi = t264;

    // 0x1423f489e: mov rax, rdi
    rax = v12557;

    // 0x1423f48a4: mov rbx, rdx
    rbx = v12578;

    // 0x1423f48ab: or rbx, rdi
    rbx = v12584;

    // 0x1423f48b8: mov rdi, rax
    rdi = v12577;

    // 0x1423f48c9: mov r13, rax
    r13 = v12577;

    // 0x1423f48cf: add rdx, rdi
    rdx = v12599;

    // 0x1423f48d2: mov rdi, rbx
    rdi = v12588;

    // 0x1423f48d9: add rdx, rdi
    rdx = v12622;

    // 0x1423f48dc: add rax, rcx
    rax = v12440;

    // 0x1423f48f7: mov rax, r11
    rax = v12433;

    // 0x1423f490c: add rdx, r9
    rdx = v12692;

    // 0x1423f4913: add rcx, rdx
    rcx = v12707;

    // 0x1423f4933: mov rdi, rax
    rdi = v12755;

    // 0x1423f4936: xor rdi, rsi
    rdi = v12757;

    // 0x1423f493d: mov rcx, rdi
    rcx = v12768;

    // 0x1423f4944: mov rdx, rdi
    rdx = v12768;

    // 0x1423f4958: mov r11, rax
    r11 = v12755;

    // 0x1423f495b: xor r11, r9
    r11 = v12797;

    // 0x1423f4962: mov rcx, r11
    rcx = v12808;

    // 0x1423f4969: mov r14, r11
    r14 = v12808;

    // 0x1423f499b: mov r9, rax
    r9 = v12755;

    // 0x1423f499e: xor r9, rsi
    r9 = v12875;

    // 0x1423f49a5: mov rcx, r9
    rcx = v12886;

    // 0x1423f49ac: mov r11, r9
    r11 = v12886;

    // 0x1423f49cd: or rsi, rdi
    rsi = v12868;

    // 0x1423f49da: xor rax, rdi
    rax = v12949;

    // 0x1423f49e1: mov rcx, rax
    rcx = v12958;

    // 0x1423f49e8: mov r9, rax
    r9 = v12958;

    // 0x1423f4a0c: mov r10, r15
    r10 = v11186;

    // 0x1423f4a15: or rax, rsi
    rax = v12942;

    // 0x1423f4a37: mov rdi, rdx
    rdi = v13055;

    // 0x1423f4a3a: xor rdi, rsi
    rdi = v13057;

    // 0x1423f4a41: mov rcx, rdi
    rcx = v13068;

    // 0x1423f4a48: mov r9, rdi
    r9 = v13068;

    // 0x1423f4a63: mov r11, rdx
    r11 = v13055;

    // 0x1423f4a66: xor r11, rdi
    r11 = v13108;

    // 0x1423f4a6d: mov rcx, r11
    rcx = v13119;

    // 0x1423f4a74: mov rsi, r11
    rsi = v13119;

    // 0x1423f4a9f: mov r11, rdx
    r11 = v13055;

    // 0x1423f4aa2: xor r11, r9
    r11 = v13175;

    // 0x1423f4aa9: mov rcx, r11
    rcx = v13186;

    // 0x1423f4ab0: mov r14, r11
    r14 = v13186;

    // 0x1423f4adb: xor rdx, r11
    rdx = v13242;

    // 0x1423f4ae2: mov rcx, rdx
    rcx = v13251;

    // 0x1423f4ae9: mov r14, rdx
    r14 = v13251;

    // 0x1423f4af3: or r9, rdi
    r9 = v13168;

    // 0x1423f4b11: or rcx, r9
    rcx = v13280;

    // 0x1423f4b3d: mov rdi, rax
    rdi = v13372;

    // 0x1423f4b40: xor rdi, rsi
    rdi = v13374;

    // 0x1423f4b47: mov rcx, rdi
    rcx = v13385;

    // 0x1423f4b4e: mov rdx, rdi
    rdx = v13385;

    // 0x1423f4b62: mov r14, rax
    r14 = v13372;

    // 0x1423f4b65: xor r14, r9
    r14 = v13414;

    // 0x1423f4b6c: mov rcx, r14
    rcx = v13425;

    // 0x1423f4b73: mov r15, r14
    r15 = v13425;

    // 0x1423f4ba5: mov r9, rax
    r9 = v13372;

    // 0x1423f4ba8: xor r9, rsi
    r9 = v13492;

    // 0x1423f4baf: mov rcx, r9
    rcx = v13503;

    // 0x1423f4bb6: mov r14, r9
    r14 = v13503;

    // 0x1423f4bd7: or rsi, rdi
    rsi = v13485;

    // 0x1423f4be4: xor rax, rdi
    rax = v13566;

    // 0x1423f4beb: mov rcx, rax
    rcx = v13575;

    // 0x1423f4bf2: mov r9, rax
    r9 = v13575;

    // 0x1423f4c15: or rax, rsi
    rax = v13559;

    // 0x1423f4c29: mov r11, r8
    r11 = v13663;

    // 0x1423f4c36: mov r8, qword ptr [rbp - 0x220]
    r8 = v7266;

    // 0x1423f4c3d: mov rsi, r8
    rsi = v13675;

    // 0x1423f4c40: xor rsi, rdx
    rsi = v13673;

    // 0x1423f4c47: mov rcx, rsi
    rcx = v13686;

    // 0x1423f4c4e: mov rax, rsi
    rax = v13686;

    // 0x1423f4c65: mov r9, r8
    r9 = v13675;

    // 0x1423f4c68: xor r9, rdi
    r9 = v13722;

    // 0x1423f4c6f: mov rcx, r9
    rcx = v13733;

    // 0x1423f4c76: mov rsi, r9
    rsi = v13733;

    // 0x1423f4c98: mov rdi, r8
    rdi = v13675;

    // 0x1423f4c9b: xor rdi, rdx
    rdi = v13784;

    // 0x1423f4ca2: mov rcx, rdi
    rcx = v13795;

    // 0x1423f4ca9: mov r9, rdi
    r9 = v13795;

    // 0x1423f4cd7: or rdx, rcx
    rdx = v13826;

    // 0x1423f4ce4: xor r8, rsi
    r8 = v13867;

    // 0x1423f4ceb: mov rcx, r8
    rcx = v13876;

    // 0x1423f4cf2: mov rdi, r8
    rdi = v13876;

    // 0x1423f4d15: or rax, rdx
    rax = v13860;

    // 0x1423f4d75: mov rax, r9
    rax = v14037;

    // 0x1423f4d7b: mov r8, rax
    r8 = v14048;

    // 0x1423f4da4: mov rdi, r13
    rdi = v12605;

    // 0x1423f4da7: mov rax, r13
    rax = v12605;

    // 0x1423f4dad: mov rsi, rax
    rsi = v14091;

    // 0x1423f4db0: mov r13, rdx
    r13 = v14092;

    // 0x1423f4db7: add r13, r12
    r13 = v14100;

    // 0x1423f4dba: add r13, rbx
    r13 = v14083;

    // 0x1423f4dbd: mov rax, qword ptr [rbp - 0x20]
    rax = v12676;

    // 0x1423f4dc1: add rax, rsi
    rax = v14096;

    // 0x1423f4dc8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12719;

    // 0x1423f4dd3: add r8, rax
    r8 = v14053;

    // 0x1423f4ddd: adc r14, rcx
    r14 = v14073;

    // 0x1423f4deb: mov rbx, r14
    rbx = v14181;

    // 0x1423f4dee: imul rbx, rax
    rbx = v14202;

    // 0x1423f4df2: mov rdi, r8
    rdi = v14162;

    // 0x1423f4df5: imul rdi, rax
    rdi = v14208;

    // 0x1423f4df9: mov r10, qword ptr [rbp - 0x10]
    r10 = v12634;

    // 0x1423f4dfd: add r10, rdi
    r10 = v14210;

    // 0x1423f4e00: mov r12, qword ptr [rbp - 0xe0]
    r12 = v12653;

    // 0x1423f4e07: adc r12, rbx
    r12 = v14204;

    // 0x1423f4e26: mov rax, r9
    rax = v14037;

    // 0x1423f4e2c: mov r9, rax
    r9 = v14248;

    // 0x1423f4e35: mov r8, rdi
    r8 = v14210;

    // 0x1423f4e44: add r9, qword ptr [rbp - 0x20]
    r9 = v14253;

    // 0x1423f4e48: adc r15, qword ptr [rbp - 0x28]
    r15 = v14263;

    // 0x1423f4e52: mov rax, qword ptr [rbp - 0x18]
    rax = v11764;

    // 0x1423f4e56: imul r15, rax
    r15 = v14315;

    // 0x1423f4e5a: imul r9, rax
    r9 = v14307;

    // 0x1423f4e68: mov rax, qword ptr [rbp - 0x70]
    rax = v4149;

    // 0x1423f4e79: add rdx, qword ptr [rbp - 0x100]
    rdx = v12692;

    // 0x1423f4e80: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4136;

    // 0x1423f4e88: add rcx, rdx
    rcx = v14369;

    // 0x1423f4e91: add rsi, rax
    rsi = v14391;

    // 0x1423f4e94: adc r13, rcx
    r13 = v14399;

    // 0x1423f4e9d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11982;

    // 0x1423f4ea9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14333;

    // 0x1423f4ead: add rcx, rsi
    rcx = v14449;

    // 0x1423f4eb0: adc r12, r13
    r12 = v14352;

    // 0x1423f4eb3: mov rax, qword ptr [rbp - 0x40]
    rax = v8872;

    // 0x1423f4eca: sub r8, rsi
    r8 = v14492;

    // 0x1423f4ecd: sbb r11, r13
    r11 = v14500;

    // 0x1423f4edc: add r8, rcx
    r8 = v14451;

    // 0x1423f4ee3: adc r11, r12
    r11 = v14459;

    // 0x1423f4f06: add rcx, rax
    rcx = v14587;

    // 0x1423f4f09: imul rcx, qword ptr [rbp - 0x260]
    rcx = t265;

    // 0x1423f4f23: mov r8, qword ptr [rbp - 0x250]
    r8 = v4175;

    // 0x1423f4f2a: imul rdx, r8
    rdx = t266;

    // 0x1423f4f2e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4345;

    // 0x1423f4f35: mov r9, qword ptr [rbp - 0xe8]
    r9 = v12511;

    // 0x1423f4f3c: or r9, rdi
    r9 = t267;

    // 0x1423f4f3f: or r9, qword ptr [rbp - 0x90]
    r9 = t268;

    // 0x1423f4f46: imul r9, r8
    r9 = t269;

    // 0x1423f4f54: mov rax, r9
    rax = v14640;

    // 0x1423f4f57: mov r10, r9
    r10 = v14640;

    // 0x1423f4f5a: imul rax, rsi
    rax = t270;

    // 0x1423f4f5e: add rax, rdx
    rax = t271;

    // 0x1423f4f61: imul r10, rcx
    r10 = t272;

    // 0x1423f4f6f: imul r9, r8
    r9 = t273;

    // 0x1423f4f73: imul r8, rsi
    r8 = t274;

    // 0x1423f4f77: add r9, r10
    r9 = t275;

    // 0x1423f4f7a: add r8, r10
    r8 = t276;

    // 0x1423f4f7d: mov rcx, r9
    rcx = v14676;

    // 0x1423f4f80: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10401;

    // 0x1423f4f87: imul rcx, rsi
    rcx = v14692;

    // 0x1423f4f8b: sub r8, rcx
    r8 = t277;

    // 0x1423f4f8e: mov r10, qword ptr [rbp - 0x18]
    r10 = v11764;

    // 0x1423f4f92: mov rdx, r10
    rdx = v14708;

    // 0x1423f4f95: mov r11, rbx
    r11 = v14439;

    // 0x1423f4f98: or rdx, rbx
    rdx = v14710;

    // 0x1423f4f9b: imul rdx, r8
    rdx = v14700;

    // 0x1423f4f9f: add rax, rcx
    rax = t278;

    // 0x1423f4fa2: sub r9, rcx
    r9 = t279;

    // 0x1423f4fa5: add rax, rdx
    rax = t280;

    // 0x1423f4fa8: sub r9, rdx
    r9 = t281;

    // 0x1423f4fab: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12073;

    // 0x1423f4fb3: add r9, rax
    r9 = v14741;

    // 0x1423f4fba: mov r8, qword ptr [rbp - 0x208]
    r8 = v9958;

    // 0x1423f4fc1: or r8, qword ptr [rbp - 0x218]
    r8 = t282;

    // 0x1423f4fc8: or r11, rsi
    r11 = v14694;

    // 0x1423f4fcb: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9474;

    // 0x1423f4fd5: or eax, edi
    rax = t141;

    // 0x1423f4fd9: or r8, qword ptr [rbp - 0x210]
    r8 = t283;

    // 0x1423f4fe0: setne dl
    rdx = t284;

    // 0x1423f4fe3: and edx, eax
    rdx = t285;

    // 0x1423f4fe5: or r11, rcx
    r11 = v14791;

    // 0x1423f4feb: or rdx, r11
    rdx = t286;

    // 0x1423f4ff8: imul rax, rdx
    rax = t287;

    // 0x1423f5006: add rcx, rax
    rcx = t288;

    // 0x1423f501c: imul rax, rdx
    rax = t289;

    // 0x1423f502a: add rcx, rax
    rcx = t290;

    // 0x1423f502d: imul rcx, qword ptr [rbp - 0x258]
    rcx = t291;

    // 0x1423f503c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4283;

    // 0x1423f5045: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4214;

    // 0x1423f504f: lea edx, [rcx + r13]
    rdx = t292;

    // 0x1423f5053: mov r9d, edx
    r9 = t292;

    // 0x1423f5056: sub edx, eax
    rdx = t292;

    // 0x1423f5058: mov eax, r13d
    rax = t293;

    // 0x1423f5060: and eax, esi
    rax = t294;

    // 0x1423f5062: and r9d, esi
    r9 = t295;

    // 0x1423f5065: and edx, esi
    rdx = t296;

    // 0x1423f5067: mov rdi, r13
    rdi = v14920;

    // 0x1423f506a: shr rdi, 0x1f
    rdi = t297;

    // 0x1423f506e: mov ebx, edi
    rbx = t298;

    // 0x1423f5070: and ebx, esi
    rbx = t299;

    // 0x1423f5078: mov r8, rcx
    r8 = v14916;

    // 0x1423f507f: lea r10d, [r8 + rdi]
    r10 = t300;

    // 0x1423f5097: add r10d, esi
    r10 = t300;

    // 0x1423f509a: mov r14d, r10d
    r14 = t300;

    // 0x1423f509d: and r14d, r12d
    r14 = t301;

    // 0x1423f50a0: sub r10d, edi
    r10 = t300;

    // 0x1423f50a3: sub r10d, eax
    r10 = t300;

    // 0x1423f50a6: and r12d, r10d
    r12 = t302;

    // 0x1423f50a9: shl r10, 0x1f
    r10 = t303;

    // 0x1423f50ad: or rdx, r10
    rdx = t304;

    // 0x1423f50b0: mov r10, r13
    r10 = v14920;

    // 0x1423f50b3: shr r10, 0x3e
    r10 = t305;

    // 0x1423f50c4: seta bl
    rbx = t306;

    // 0x1423f50de: seta bl
    rbx = t306;

    // 0x1423f50ef: add cl, r10b
    rcx = t307;

    // 0x1423f50f2: add cl, sil
    rcx = t307;

    // 0x1423f50ff: and rdx, rsi
    rdx = t308;

    // 0x1423f510a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2796;

    // 0x1423f5114: add cl, al
    rcx = t307;

    // 0x1423f5116: movzx eax, cl
    rax = t309;

    // 0x1423f5119: shl rax, 0x3e
    rax = t310;

    // 0x1423f511d: or rdx, rax
    rdx = t311;

    // 0x1423f512a: imul rax, rdx
    rax = t312;

    // 0x1423f5138: imul rsi, rdx
    rsi = t313;

    // 0x1423f5146: imul rcx, rdx
    rcx = t314;

    // 0x1423f515c: add rdi, rax
    rdi = v15292;

    // 0x1423f516d: add rsi, rax
    rsi = v15298;

    // 0x1423f5170: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t315;

    // 0x1423f5178: add rdi, rsi
    rdi = t316;

    // 0x1423f517b: sub rax, rsi
    rax = t317;

    // 0x1423f517e: mov rdx, rcx
    rdx = v15304;

    // 0x1423f5181: add rdx, r13
    rdx = t318;

    // 0x1423f5184: add rdx, rax
    rdx = t319;

    // 0x1423f5187: imul rax, qword ptr [rbp - 0x90]
    rax = t320;

    // 0x1423f518f: add rdi, rax
    rdi = t321;

    // 0x1423f5192: sub rdx, rax
    rdx = t322;

    // 0x1423f5195: imul rdx, r11
    rdx = v15390;

    // 0x1423f5199: add rdx, rdi
    rdx = t323;

    // 0x1423f51cd: mov r8, rax
    r8 = v15447;

    // 0x1423f51d0: xor r8, rdi
    r8 = v15449;

    // 0x1423f51d7: mov rcx, r8
    rcx = v15460;

    // 0x1423f51de: mov rdx, r8
    rdx = v15460;

    // 0x1423f51f5: mov r10, rax
    r10 = v15447;

    // 0x1423f51f8: xor r10, r9
    r10 = v15496;

    // 0x1423f51ff: mov rcx, r10
    rcx = v15507;

    // 0x1423f5206: mov r8, r10
    r8 = v15507;

    // 0x1423f5228: mov r9, rax
    r9 = v15447;

    // 0x1423f522b: xor r9, rdi
    r9 = v15558;

    // 0x1423f5232: mov rcx, r9
    rcx = v15569;

    // 0x1423f5239: mov r10, r9
    r10 = v15569;

    // 0x1423f5267: or r8, rcx
    r8 = v15600;

    // 0x1423f5274: xor rax, rdi
    rax = v15641;

    // 0x1423f527b: mov rcx, rax
    rcx = v15650;

    // 0x1423f5282: mov r9, rax
    r9 = v15650;

    // 0x1423f52ad: mov rdx, rsi
    rdx = v15423;

    // 0x1423f52b3: or rax, r8
    rax = v15634;

    // 0x1423f52b6: sete bl
    rbx = t324;

    // 0x1423f52d6: mov r10, r8
    r10 = v15743;

    // 0x1423f52d9: xor r10, rax
    r10 = v15745;

    // 0x1423f52e0: mov rcx, r10
    rcx = v15756;

    // 0x1423f52e7: mov r9, r10
    r9 = v15756;

    // 0x1423f5302: mov r10, r8
    r10 = v15743;

    // 0x1423f5305: xor r10, rax
    r10 = v15796;

    // 0x1423f530c: mov rcx, r10
    rcx = v15807;

    // 0x1423f5313: mov r11, r10
    r11 = v15807;

    // 0x1423f5331: mov r14, r8
    r14 = v15743;

    // 0x1423f5334: xor r14, rax
    r14 = v15854;

    // 0x1423f533b: mov rcx, r14
    rcx = v15865;

    // 0x1423f5342: mov r10, r14
    r10 = v15865;

    // 0x1423f536d: xor r8, rax
    r8 = v15921;

    // 0x1423f5374: mov rcx, r8
    rcx = v15930;

    // 0x1423f537b: mov r11, r8
    r11 = v15930;

    // 0x1423f5382: shr r11, cl
    r11 = v15945;

    // 0x1423f5392: or rcx, r15
    rcx = v15896;

    // 0x1423f53ac: neg bl
    rbx = t325;

    // 0x1423f53b1: or rax, rcx
    rax = v15968;

    // 0x1423f53b8: mov rax, qword ptr [rbp - 0x228]
    rax = v8373;

    // 0x1423f53da: mov r11, r9
    r11 = v16050;

    // 0x1423f53dd: xor r11, rax
    r11 = v16052;

    // 0x1423f53e4: mov rcx, r11
    rcx = v16063;

    // 0x1423f53eb: mov r14, r11
    r14 = v16063;

    // 0x1423f540d: mov r11, r9
    r11 = v16050;

    // 0x1423f5410: xor r11, rax
    r11 = v16113;

    // 0x1423f5417: mov rcx, r11
    rcx = v16124;

    // 0x1423f541e: mov r10, r11
    r10 = v16124;

    // 0x1423f5449: mov rbx, r9
    rbx = v16050;

    // 0x1423f544c: xor rbx, rax
    rbx = v16180;

    // 0x1423f5453: mov rcx, rbx
    rcx = v16191;

    // 0x1423f545a: mov r14, rbx
    r14 = v16191;

    // 0x1423f5485: xor r9, rax
    r9 = v16247;

    // 0x1423f548c: mov rcx, r9
    rcx = v16256;

    // 0x1423f5493: mov r14, r9
    r14 = v16256;

    // 0x1423f549d: or rbx, r11
    rbx = v16173;

    // 0x1423f54b9: or rax, rbx
    rax = v16285;

    // 0x1423f54cd: mov rax, qword ptr [rbp - 0x238]
    rax = v8194;

    // 0x1423f54eb: mov rax, r9
    rax = v16376;

    // 0x1423f54ee: xor rax, rbx
    rax = v16378;

    // 0x1423f54f5: mov rcx, rax
    rcx = v16389;

    // 0x1423f54fc: mov r11, rax
    r11 = v16389;

    // 0x1423f5513: mov r14, r9
    r14 = v16376;

    // 0x1423f5516: xor r14, rax
    r14 = v16425;

    // 0x1423f551d: mov rcx, r14
    rcx = v16436;

    // 0x1423f5524: mov r10, r14
    r10 = v16436;

    // 0x1423f5546: mov rbx, r9
    rbx = v16376;

    // 0x1423f5549: xor rbx, rax
    rbx = v16487;

    // 0x1423f5550: mov rcx, rbx
    rcx = v16498;

    // 0x1423f5557: mov r14, rbx
    r14 = v16498;

    // 0x1423f555e: shr r14, cl
    r14 = v16513;

    // 0x1423f5585: or r11, rcx
    r11 = v16529;

    // 0x1423f5592: xor r9, rax
    r9 = v16570;

    // 0x1423f5599: mov rcx, r9
    rcx = v16579;

    // 0x1423f55a0: mov rbx, r9
    rbx = v16579;

    // 0x1423f55c3: or rax, r11
    rax = v16563;

    // 0x1423f55ea: mov r11, r9
    r11 = v16692;

    // 0x1423f55ed: xor r11, rdi
    r11 = v15641;

    // 0x1423f55f4: mov rcx, r11
    rcx = v16703;

    // 0x1423f55fb: mov r10, r11
    r10 = v16703;

    // 0x1423f560f: mov rbx, r9
    rbx = v16692;

    // 0x1423f5612: xor rbx, rax
    rbx = v16732;

    // 0x1423f5619: mov rcx, rbx
    rcx = v16743;

    // 0x1423f5620: mov r14, rbx
    r14 = v16743;

    // 0x1423f5652: mov r11, r9
    r11 = v16692;

    // 0x1423f5655: xor r11, rdi
    r11 = v16810;

    // 0x1423f565c: mov rcx, r11
    rcx = v16821;

    // 0x1423f5663: mov rbx, r11
    rbx = v16821;

    // 0x1423f5684: or rdi, rax
    rdi = v16803;

    // 0x1423f5691: xor r9, rax
    r9 = v16884;

    // 0x1423f5698: mov rcx, r9
    rcx = v16893;

    // 0x1423f569f: mov r11, r9
    r11 = v16893;

    // 0x1423f56c3: or rax, rdi
    rax = v16877;

    // 0x1423f56ca: mov rax, qword ptr [rbp - 0x268]
    rax = v6313;

    // 0x1423f56ea: mov r11, rdi
    r11 = v16990;

    // 0x1423f56ed: xor r11, rax
    r11 = v16992;

    // 0x1423f56f4: mov rcx, r11
    rcx = v17003;

    // 0x1423f56fb: mov r9, r11
    r9 = v17003;

    // 0x1423f571d: mov r10, rdi
    r10 = v16990;

    // 0x1423f5720: xor r10, rax
    r10 = v17057;

    // 0x1423f5727: mov rcx, r10
    rcx = v17068;

    // 0x1423f572e: mov r11, r10
    r11 = v17068;

    // 0x1423f574c: mov rbx, rdi
    rbx = v16990;

    // 0x1423f574f: xor rbx, rax
    rbx = v17115;

    // 0x1423f5756: mov rcx, rbx
    rcx = v17126;

    // 0x1423f575d: mov r10, rbx
    r10 = v17126;

    // 0x1423f5788: xor rdi, rax
    rdi = v17182;

    // 0x1423f578f: mov rcx, rdi
    rcx = v17191;

    // 0x1423f5796: mov r11, rdi
    r11 = v17191;

    // 0x1423f57ad: or rcx, r14
    rcx = v17157;

    // 0x1423f57ca: or rax, rcx
    rax = v17229;

    // 0x1423f57d1: mov rax, qword ptr [rbp - 0x240]
    rax = v7855;

    // 0x1423f57e1: mov rcx, rax
    rcx = v17288;

    // 0x1423f57f5: and r8, rax
    r8 = v17313;

    // 0x1423f5805: mov r10, rdi
    r10 = v17322;

    // 0x1423f5808: xor r10, rax
    r10 = v17324;

    // 0x1423f580f: mov rcx, r10
    rcx = v17335;

    // 0x1423f5816: mov r11, r10
    r11 = v17335;

    // 0x1423f5834: mov r10, rdi
    r10 = v17322;

    // 0x1423f5837: xor r10, rax
    r10 = v17382;

    // 0x1423f583e: mov rcx, r10
    rcx = v17393;

    // 0x1423f5845: mov r9, r10
    r9 = v17393;

    // 0x1423f5870: mov r11, rdi
    r11 = v17322;

    // 0x1423f5873: xor r11, rax
    r11 = v17449;

    // 0x1423f587a: mov rcx, r11
    rcx = v17460;

    // 0x1423f5881: mov rbx, r11
    rbx = v17460;

    // 0x1423f58ac: xor rdi, rax
    rdi = v17516;

    // 0x1423f58b3: mov rcx, rdi
    rcx = v17525;

    // 0x1423f58ba: mov rbx, rdi
    rbx = v17525;

    // 0x1423f58c4: or r11, r10
    r11 = v17442;

    // 0x1423f58e0: or rax, r11
    rax = v17554;

    // 0x1423f58f0: and r8, rax
    r8 = v17604;

    // 0x1423f5905: mov rax, qword ptr [rbp - 0x278]
    rax = v6748;

    // 0x1423f5923: mov r10, r9
    r10 = v17663;

    // 0x1423f5926: xor r10, rax
    r10 = v17665;

    // 0x1423f592d: mov rcx, r10
    rcx = v17676;

    // 0x1423f5934: mov r11, r10
    r11 = v17676;

    // 0x1423f593e: mov r13, rdi
    r13 = v17637;

    // 0x1423f5955: mov r10, r9
    r10 = v17663;

    // 0x1423f5958: xor r10, rax
    r10 = v17726;

    // 0x1423f595f: mov rcx, r10
    rcx = v17737;

    // 0x1423f5966: mov r8, r10
    r8 = v17737;

    // 0x1423f5991: mov r11, r9
    r11 = v17663;

    // 0x1423f5994: xor r11, rax
    r11 = v17793;

    // 0x1423f599b: mov rcx, r11
    rcx = v17804;

    // 0x1423f59a2: mov r14, r11
    r14 = v17804;

    // 0x1423f59cd: xor r9, rax
    r9 = v17860;

    // 0x1423f59d4: mov rcx, r9
    rcx = v17869;

    // 0x1423f59db: mov r14, r9
    r14 = v17869;

    // 0x1423f59e5: or r11, r10
    r11 = v17786;

    // 0x1423f5a06: or rax, r11
    rax = v17898;

    // 0x1423f5a24: mov r14, qword ptr [rbp - 0x290]
    r14 = v5725;

    // 0x1423f5a2b: mov rax, r14
    rax = v17989;

    // 0x1423f5a2e: xor rax, r10
    rax = v17987;

    // 0x1423f5a35: mov rcx, rax
    rcx = v18000;

    // 0x1423f5a3c: mov r9, rax
    r9 = v18000;

    // 0x1423f5a53: mov rbx, r14
    rbx = v17989;

    // 0x1423f5a56: xor rbx, rax
    rbx = v18036;

    // 0x1423f5a5d: mov rcx, rbx
    rcx = v18047;

    // 0x1423f5a64: mov r11, rbx
    r11 = v18047;

    // 0x1423f5a86: mov r10, r14
    r10 = v17989;

    // 0x1423f5a89: xor r10, rax
    r10 = v18098;

    // 0x1423f5a90: mov rcx, r10
    rcx = v18109;

    // 0x1423f5a97: mov rbx, r10
    rbx = v18109;

    // 0x1423f5ac5: or r10, rcx
    r10 = v18140;

    // 0x1423f5ad2: mov rbx, r14
    rbx = v17989;

    // 0x1423f5ad5: xor rbx, rax
    rbx = v18181;

    // 0x1423f5adc: mov rcx, rbx
    rcx = v18192;

    // 0x1423f5ae3: mov r11, rbx
    r11 = v18192;

    // 0x1423f5b06: or rax, r10
    rax = v18174;

    // 0x1423f5b33: mov r11, r9
    r11 = v18295;

    // 0x1423f5b36: xor r11, rax
    r11 = v18297;

    // 0x1423f5b3d: mov rcx, r11
    rcx = v18308;

    // 0x1423f5b44: mov r10, r11
    r10 = v18308;

    // 0x1423f5b62: mov r11, r9
    r11 = v18295;

    // 0x1423f5b65: xor r11, rax
    r11 = v18356;

    // 0x1423f5b6c: mov rcx, r11
    rcx = v18367;

    // 0x1423f5b73: mov rbx, r11
    rbx = v18367;

    // 0x1423f5b9e: mov rbx, r9
    rbx = v18295;

    // 0x1423f5ba1: xor rbx, rax
    rbx = v18423;

    // 0x1423f5ba8: mov rcx, rbx
    rcx = v18434;

    // 0x1423f5baf: mov r14, rbx
    r14 = v18434;

    // 0x1423f5bda: xor r9, rax
    r9 = v18490;

    // 0x1423f5be1: mov rcx, r9
    rcx = v18499;

    // 0x1423f5be8: mov r14, r9
    r14 = v18499;

    // 0x1423f5bf2: or rbx, r11
    rbx = v18416;

    // 0x1423f5c0e: or rax, rbx
    rax = v18528;

    // 0x1423f5c3e: mov rax, r9
    rax = v18617;

    // 0x1423f5c41: xor rax, r11
    rax = v18619;

    // 0x1423f5c48: mov rcx, rax
    rcx = v18630;

    // 0x1423f5c4f: mov r10, rax
    r10 = v18630;

    // 0x1423f5c66: mov r14, r9
    r14 = v18617;

    // 0x1423f5c69: xor r14, rax
    r14 = v18666;

    // 0x1423f5c70: mov rcx, r14
    rcx = v18677;

    // 0x1423f5c77: mov rbx, r14
    rbx = v18677;

    // 0x1423f5c99: mov r11, r9
    r11 = v18617;

    // 0x1423f5c9c: xor r11, rax
    r11 = v18728;

    // 0x1423f5ca3: mov rcx, r11
    rcx = v18739;

    // 0x1423f5caa: mov r14, r11
    r14 = v18739;

    // 0x1423f5cd8: or r11, rcx
    r11 = v18770;

    // 0x1423f5ce5: xor r9, rax
    r9 = v18811;

    // 0x1423f5cec: mov rcx, r9
    rcx = v18820;

    // 0x1423f5cf3: mov rbx, r9
    rbx = v18820;

    // 0x1423f5d17: or rax, r11
    rax = v18804;

    // 0x1423f5d1e: mov rax, qword ptr [rbp - 0x288]
    rax = v6920;

    // 0x1423f5d43: mov rbx, r9
    rbx = v18924;

    // 0x1423f5d46: xor rbx, rax
    rbx = v18926;

    // 0x1423f5d4d: mov rcx, rbx
    rcx = v18937;

    // 0x1423f5d54: mov r11, rbx
    r11 = v18937;

    // 0x1423f5d79: mov rbx, r9
    rbx = v18924;

    // 0x1423f5d7c: xor rbx, rax
    rbx = v18991;

    // 0x1423f5d83: mov rcx, rbx
    rcx = v19002;

    // 0x1423f5d8a: mov r10, rbx
    r10 = v19002;

    // 0x1423f5da8: mov r14, r9
    r14 = v18924;

    // 0x1423f5dab: xor r14, rax
    r14 = v19049;

    // 0x1423f5db2: mov rcx, r14
    rcx = v19060;

    // 0x1423f5db9: mov rbx, r14
    rbx = v19060;

    // 0x1423f5de4: xor r9, rax
    r9 = v19116;

    // 0x1423f5deb: mov rcx, r9
    rcx = v19125;

    // 0x1423f5df2: mov r11, r9
    r11 = v19125;

    // 0x1423f5e09: or rcx, r15
    rcx = v19091;

    // 0x1423f5e26: or rax, rcx
    rax = v19163;

    // 0x1423f5e4e: mov r14, qword ptr [rbp - 0x2b0]
    r14 = v4787;

    // 0x1423f5e55: mov rax, r14
    rax = v19246;

    // 0x1423f5e58: xor rax, r11
    rax = v19244;

    // 0x1423f5e5f: mov rcx, rax
    rcx = v19257;

    // 0x1423f5e66: mov r10, rax
    r10 = v19257;

    // 0x1423f5e7d: mov rbx, r14
    rbx = v19246;

    // 0x1423f5e80: xor rbx, rax
    rbx = v19293;

    // 0x1423f5e87: mov rcx, rbx
    rcx = v19304;

    // 0x1423f5e8e: mov r8, rbx
    r8 = v19304;

    // 0x1423f5eb0: mov r11, r14
    r11 = v19246;

    // 0x1423f5eb3: xor r11, rax
    r11 = v19355;

    // 0x1423f5eba: mov rcx, r11
    rcx = v19366;

    // 0x1423f5ec1: mov rbx, r11
    rbx = v19366;

    // 0x1423f5ec8: shr rbx, cl
    rbx = v19381;

    // 0x1423f5eef: or r10, rcx
    r10 = v19397;

    // 0x1423f5efc: mov rbx, r14
    rbx = v19246;

    // 0x1423f5eff: xor rbx, rax
    rbx = v19438;

    // 0x1423f5f06: mov rcx, rbx
    rcx = v19449;

    // 0x1423f5f0d: mov r11, rbx
    r11 = v19449;

    // 0x1423f5f30: or rax, r10
    rax = v19431;

    // 0x1423f5f40: and r10, r9
    r10 = v19521;

    // 0x1423f5f54: mov rsi, r12
    rsi = v15706;

    // 0x1423f5f57: and rdi, r12
    rdi = v17707;

    // 0x1423f5f6f: mov r14, rax
    r14 = v19608;

    // 0x1423f5f72: mov r9, rax
    r9 = v19608;

    // 0x1423f5f9c: mov r13, rdi
    r13 = v19662;

    // 0x1423f5f9f: xor r13, r12
    r13 = v19664;

    // 0x1423f5fa6: mov rcx, r13
    rcx = v19675;

    // 0x1423f5fad: mov r15, r13
    r15 = v19675;

    // 0x1423f5fc1: mov r11, rdi
    r11 = v19662;

    // 0x1423f5fc4: xor r11, rdx
    r11 = v19704;

    // 0x1423f5fcb: mov rcx, r11
    rcx = v19715;

    // 0x1423f5fd2: mov rax, r11
    rax = v19715;

    // 0x1423f6004: mov r15, rdi
    r15 = v19662;

    // 0x1423f6007: xor r15, r11
    r15 = v19782;

    // 0x1423f600e: mov rcx, r15
    rcx = v19793;

    // 0x1423f6015: mov r12, r15
    r12 = v19793;

    // 0x1423f6036: or r15, rdx
    r15 = v19775;

    // 0x1423f6043: xor rdi, rdx
    rdi = v19856;

    // 0x1423f604a: mov rcx, rdi
    rcx = v19865;

    // 0x1423f6051: mov r11, rdi
    r11 = v19865;

    // 0x1423f6072: and r14, rsi
    r14 = v19569;

    // 0x1423f6079: or rax, r15
    rax = v19849;

    // 0x1423f6080: mov rax, qword ptr [rbp - 0x2a0]
    rax = v6494;

    // 0x1423f609d: mov r15, rdx
    r15 = v19961;

    // 0x1423f60a0: xor r15, r13
    r15 = v19963;

    // 0x1423f60a7: mov rcx, r15
    rcx = v19974;

    // 0x1423f60ae: mov r12, r15
    r12 = v19974;

    // 0x1423f60c2: mov r11, rdx
    r11 = v19961;

    // 0x1423f60c5: xor r11, rsi
    r11 = v20003;

    // 0x1423f60cc: mov rcx, r11
    rcx = v20014;

    // 0x1423f60d3: mov rax, r11
    rax = v20014;

    // 0x1423f60da: shr rax, cl
    rax = v20029;

    // 0x1423f6105: mov r15, rdx
    r15 = v19961;

    // 0x1423f6108: xor r15, r11
    r15 = v20081;

    // 0x1423f610f: mov rcx, r15
    rcx = v20092;

    // 0x1423f6116: mov r13, r15
    r13 = v20092;

    // 0x1423f6137: or r12, rsi
    r12 = v20074;

    // 0x1423f6144: xor rdx, rsi
    rdx = v20155;

    // 0x1423f614b: mov rcx, rdx
    rcx = v20164;

    // 0x1423f6152: mov r11, rdx
    r11 = v20164;

    // 0x1423f6178: or rax, r12
    rax = v20148;

    // 0x1423f6187: mov rax, qword ptr [rbp - 0x130]
    rax = v8013;

    // 0x1423f61a5: mov rax, r15
    rax = v20278;

    // 0x1423f61a8: xor rax, r11
    rax = v20280;

    // 0x1423f61af: mov rcx, rax
    rcx = v20291;

    // 0x1423f61b6: mov r12, rax
    r12 = v20291;

    // 0x1423f61cd: mov rdx, r15
    rdx = v20278;

    // 0x1423f61d0: xor rdx, rax
    rdx = v20327;

    // 0x1423f61d7: mov rcx, rdx
    rcx = v20338;

    // 0x1423f61de: mov r13, rdx
    r13 = v20338;

    // 0x1423f6200: mov rdx, r15
    rdx = v20278;

    // 0x1423f6203: xor rdx, rax
    rdx = v20389;

    // 0x1423f620a: mov rcx, rdx
    rcx = v20400;

    // 0x1423f6211: mov rsi, rdx
    rsi = v20400;

    // 0x1423f623f: or rax, rcx
    rax = v20431;

    // 0x1423f624c: xor r15, rdx
    r15 = v20472;

    // 0x1423f6253: mov rcx, r15
    rcx = v20481;

    // 0x1423f625a: mov rsi, r15
    rsi = v20481;

    // 0x1423f627d: or rcx, rax
    rcx = v20465;

    // 0x1423f62a0: and rax, rdx
    rax = v20586;

    // 0x1423f62e8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v19627;

    // 0x1423f62fa: mov rax, rsi
    rax = v20703;

    // 0x1423f6300: mov rdi, rax
    rdi = v20713;

    // 0x1423f6317: mov rax, qword ptr [rbp - 0x58]
    rax = v12092;

    // 0x1423f631b: add rax, rcx
    rax = t326;

    // 0x1423f631e: add rax, 0x2c878
    rax = t327;

    // 0x1423f6328: mov r15, qword ptr [rbp - 0x150]
    r15 = v2673;

    // 0x1423f6332: mov r13, qword ptr [rbp - 0x2b8]
    r13 = v4229;

    // 0x1423f6339: sub rdi, r13
    rdi = v20718;

    // 0x1423f633c: mov r12, qword ptr [rbp - 0x2c0]
    r12 = v4216;

    // 0x1423f6343: sbb r8, r12
    r8 = v20732;

    // 0x1423f6346: mov r11, r8
    r11 = v20796;

    // 0x1423f6349: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14189;

    // 0x1423f6350: imul r11, rdx
    r11 = v20804;

    // 0x1423f6354: mov r14, rdi
    r14 = v20786;

    // 0x1423f6357: imul r14, rdx
    r14 = v20812;

    // 0x1423f635b: mov r10, r14
    r10 = v20814;

    // 0x1423f635e: add r10, r13
    r10 = v20818;

    // 0x1423f6361: mov rbx, r11
    rbx = v20808;

    // 0x1423f6364: adc rbx, r12
    rbx = v20828;

    // 0x1423f6367: mov rax, qword ptr [rbp - 0x110]
    rax = v12402;

    // 0x1423f638a: mov rax, rsi
    rax = v20703;

    // 0x1423f639a: sub rax, r13
    rax = v20861;

    // 0x1423f639d: sbb r9, r12
    r9 = v20878;

    // 0x1423f63a0: mov r12, r14
    r12 = v20814;

    // 0x1423f63b4: mov r11, qword ptr [rbp - 0x18]
    r11 = v11764;

    // 0x1423f63b8: imul r9, r11
    r9 = v20930;

    // 0x1423f63bc: imul rax, r11
    rax = v20922;

    // 0x1423f63c6: mov r13, qword ptr [rbp - 0x150]
    r13 = v2673;

    // 0x1423f63cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14543;

    // 0x1423f63d8: mov rcx, rsi
    rcx = v20914;

    // 0x1423f63de: mov rax, qword ptr [rbp - 0x28]
    rax = v14562;

    // 0x1423f63e6: mov rax, rcx
    rax = v20989;

    // 0x1423f63e9: mov r9, qword ptr [rbp - 0x48]
    r9 = v11982;

    // 0x1423f63f1: mov rdx, r12
    rdx = v20979;

    // 0x1423f63f8: add r10, rdx
    r10 = v20948;

    // 0x1423f63fb: adc rbx, rax
    rbx = v20956;

    // 0x1423f6404: sub r12, rdx
    r12 = v21040;

    // 0x1423f6407: sbb rcx, rax
    rcx = v21048;

    // 0x1423f640a: mov rax, qword ptr [rbp - 0x40]
    rax = v14469;

    // 0x1423f6416: add r12, r10
    r12 = v21024;

    // 0x1423f6419: adc rcx, rbx
    rcx = v21032;

    // 0x1423f642e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12136;

    // 0x1423f6444: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4242;

    // 0x1423f644b: sub rdx, rcx
    rdx = t328;

    // 0x1423f644e: imul rdx, qword ptr [rbp - 0x98]
    rdx = v21127;

    // 0x1423f6456: sub rsi, rcx
    rsi = t328;

    // 0x1423f6459: sub rsi, rdx
    rsi = t329;

    // 0x1423f645c: imul rsi, r11
    rsi = v21147;

    // 0x1423f6460: add rsi, rdx
    rsi = t330;

    // 0x1423f6463: lea rdx, [rsi + rcx]
    rdx = t331;

    // 0x1423f6467: imul rcx, rax
    rcx = t332;

    // 0x1423f646b: sub rcx, rsi
    rcx = t333;

    // 0x1423f646e: neg rsi
    rsi = t334;

    // 0x1423f6475: add rdx, rsi
    rdx = v21167;

    // 0x1423f6478: sub rcx, rsi
    rcx = v21173;

    // 0x1423f6480: add rcx, rdx
    rcx = v21193;

    // 0x1423f6494: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4268;

    // 0x1423f649b: mov rdi, rax
    rdi = v21234;

    // 0x1423f64ac: mov r8, rax
    r8 = v21234;

    // 0x1423f64b6: add rdx, rdi
    rdx = v21238;

    // 0x1423f64b9: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v4255;

    // 0x1423f64c4: add rcx, rdx
    rcx = v21262;

    // 0x1423f64cb: mov r11, qword ptr [rbp - 0xa8]
    r11 = v12557;

    // 0x1423f64d2: mov rbx, r11
    rbx = v21295;

    // 0x1423f64e3: mov rax, r11
    rax = v21299;

    // 0x1423f64fa: mov rax, r11
    rax = v21299;

    // 0x1423f6501: add rdx, rax
    rdx = v21327;

    // 0x1423f6508: mov rax, rbx
    rax = v21339;

    // 0x1423f650f: add rax, rdx
    rax = v21331;

    // 0x1423f6520: mov rax, r8
    rax = v21244;

    // 0x1423f6526: mov r15, rax
    r15 = v21372;

    // 0x1423f6531: add rdx, rcx
    rdx = v21379;

    // 0x1423f6538: add r14, rdx
    r14 = v21394;

    // 0x1423f6545: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v4385;

    // 0x1423f655a: mov rax, r10
    rax = v21416;

    // 0x1423f6560: mov rcx, rax
    rcx = v21426;

    // 0x1423f6563: mov r9, rdx
    r9 = v21427;

    // 0x1423f6566: add r9, rdi
    r9 = v21418;

    // 0x1423f6577: mov rax, r11
    rax = v21299;

    // 0x1423f657d: mov rdi, rax
    rdi = v21451;

    // 0x1423f6580: add rdx, rsi
    rdx = v21443;

    // 0x1423f6587: add rbx, rdx
    rbx = v21458;

    // 0x1423f658a: add r15, rax
    r15 = v21451;

    // 0x1423f6590: mov rax, qword ptr [rbp - 0x30]
    rax = v14597;

    // 0x1423f659b: add rcx, r15
    rcx = v21478;

    // 0x1423f65a5: mov rax, qword ptr [rbp - 0x10]
    rax = v14763;

    // 0x1423f65c8: mov rax, r10
    rax = v21416;

    // 0x1423f65ce: mov r11, rax
    r11 = v21557;

    // 0x1423f65d1: mov r8, rdx
    r8 = v21558;

    // 0x1423f65d4: add r8, rsi
    r8 = v21549;

    // 0x1423f65d7: mov rsi, r9
    rsi = v21526;

    // 0x1423f65da: mov rax, qword ptr [rbp - 0xc0]
    rax = v14189;

    // 0x1423f65e9: mov r10, rax
    r10 = v21582;

    // 0x1423f65ec: mov rcx, rax
    rcx = v21582;

    // 0x1423f65f9: add r11, r15
    r11 = v21478;

    // 0x1423f65ff: mov rax, qword ptr [rbp - 0x20]
    rax = v14870;

    // 0x1423f660a: sub r11, rcx
    r11 = v21615;

    // 0x1423f660d: sbb r8, rsi
    r8 = v21623;

    // 0x1423f6610: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4268;

    // 0x1423f6624: add rdx, qword ptr [rbp - 0x68]
    rdx = v21379;

    // 0x1423f6628: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v4255;

    // 0x1423f6633: add r14, rdx
    r14 = v21669;

    // 0x1423f6636: mov r15, qword ptr [rbp - 0x18]
    r15 = v11764;

    // 0x1423f6642: sub rdi, rcx
    rdi = v21456;

    // 0x1423f6645: sbb rbx, rsi
    rbx = v21470;

    // 0x1423f6648: add rdi, rax
    rdi = v21664;

    // 0x1423f664e: sub rdi, r11
    rdi = v21717;

    // 0x1423f6651: sbb rbx, r8
    rbx = v21725;

    // 0x1423f6654: mov r14, qword ptr [rbp - 0x48]
    r14 = v11982;

    // 0x1423f6660: sub r10, r11
    r10 = v21590;

    // 0x1423f666a: sbb rdx, r8
    rdx = v21767;

    // 0x1423f666d: mov rax, r13
    rax = v20964;

    // 0x1423f6670: mov r13, qword ptr [rbp - 0xa0]
    r13 = v14901;

    // 0x1423f667e: add r10, qword ptr [rbp - 0x30]
    r10 = v21507;

    // 0x1423f6685: sub r10, rdi
    r10 = v21792;

    // 0x1423f6688: sbb rdx, rbx
    rdx = v21800;

    // 0x1423f668b: mov r9, qword ptr [rbp - 0x40]
    r9 = v14469;

    // 0x1423f6697: add rcx, qword ptr [rbp - 0x38]
    rcx = v21246;

    // 0x1423f669f: mov r9, qword ptr [rbp - 0x80]
    r9 = v15402;

    // 0x1423f66aa: add rcx, qword ptr [rbp - 0xa8]
    rcx = v21307;

    // 0x1423f66bc: add rcx, r11
    rcx = v21697;

    // 0x1423f66c2: mov r8, qword ptr [rbp - 0x28]
    r8 = v21090;

    // 0x1423f66cd: add rcx, rdi
    rcx = v21755;

    // 0x1423f66d3: mov rdi, qword ptr [rbp - 0x158]
    rdi = v21213;

    // 0x1423f66e1: add rcx, r10
    rcx = v21830;

    // 0x1423f66f5: mov r12, rax
    r12 = v21777;

    // 0x1423f6709: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9474;

    // 0x1423f6714: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9545;

    // 0x1423f671b: sub rdx, rax
    rdx = v22004;

    // 0x1423f6728: add rcx, rdx
    rcx = t335;

    // 0x1423f672b: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4345;

    // 0x1423f6732: imul rcx, r13
    rcx = t336;

    // 0x1423f6736: add rcx, rax
    rcx = v22026;

    // 0x1423f6739: mov r9, qword ptr [rbp - 0x88]
    r9 = v10074;

    // 0x1423f6740: sub r9, rcx
    r9 = t337;

    // 0x1423f674d: add r9, rax
    r9 = t338;

    // 0x1423f6750: mov r10, qword ptr [rbp - 0x90]
    r10 = v10323;

    // 0x1423f6757: imul r9, r10
    r9 = t339;

    // 0x1423f675b: add r9, rcx
    r9 = t340;

    // 0x1423f675e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10193;

    // 0x1423f6765: sub rcx, r9
    rcx = t341;

    // 0x1423f6768: add rcx, qword ptr [rbp - 0x120]
    rcx = t342;

    // 0x1423f6779: add rax, rcx
    rax = t343;

    // 0x1423f677c: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10401;

    // 0x1423f6783: imul rax, rbx
    rax = v22092;

    // 0x1423f6787: sub rcx, rax
    rcx = t344;

    // 0x1423f678a: mov rdx, rcx
    rdx = v22106;

    // 0x1423f6797: add rcx, rdx
    rcx = t345;

    // 0x1423f679a: imul rcx, r15
    rcx = v22118;

    // 0x1423f679e: lea rdx, [r9 + rax]
    rdx = t346;

    // 0x1423f67a2: add rdx, rcx
    rdx = t347;

    // 0x1423f67a5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11930;

    // 0x1423f67ac: sub rdi, rdx
    rdi = t348;

    // 0x1423f67b9: add rsi, rdi
    rsi = t349;

    // 0x1423f67c0: neg rdx
    rdx = t350;

    // 0x1423f67c3: sub rdx, rsi
    rdx = v22164;

    // 0x1423f67d0: add rdi, rdx
    rdi = t351;

    // 0x1423f67d3: add r9, qword ptr [rbp - 0x1c8]
    r9 = t352;

    // 0x1423f67da: add r9, rax
    r9 = t353;

    // 0x1423f67dd: add r9, rcx
    r9 = t354;

    // 0x1423f67e0: add r9, rsi
    r9 = v22206;

    // 0x1423f67ed: add rax, r9
    rax = t355;

    // 0x1423f67f0: mov r11, qword ptr [rbp - 0x50]
    r11 = v12073;

    // 0x1423f67f8: add rax, rdi
    rax = v22224;

    // 0x1423f6811: add rdx, qword ptr [rbp - 0x2c8]
    rdx = v4162;

    // 0x1423f6830: add rax, rcx
    rax = v22277;

    // 0x1423f6833: imul rax, r13
    rax = t356;

    // 0x1423f6837: sub rcx, rax
    rcx = t357;

    // 0x1423f683a: mov rsi, r10
    rsi = v22058;

    // 0x1423f683d: imul rsi, rcx
    rsi = t358;

    // 0x1423f6841: sub rcx, rsi
    rcx = t359;

    // 0x1423f6844: mov r9, rsi
    r9 = v22301;

    // 0x1423f6851: lea rdi, [rcx + rsi]
    rdi = t360;

    // 0x1423f6855: imul rdi, rbx
    rdi = v22317;

    // 0x1423f6859: sub rcx, rdi
    rcx = t361;

    // 0x1423f6866: add r8, rcx
    r8 = t362;

    // 0x1423f6869: imul r8, r15
    r8 = v22333;

    // 0x1423f686d: sub rcx, r8
    rcx = t363;

    // 0x1423f687a: add r10, rcx
    r10 = t364;

    // 0x1423f6881: sub rcx, r10
    rcx = v22345;

    // 0x1423f6884: add rcx, rsi
    rcx = t365;

    // 0x1423f688b: add rax, rdx
    rax = t366;

    // 0x1423f688e: add rax, r9
    rax = t367;

    // 0x1423f6891: add rax, rdi
    rax = t368;

    // 0x1423f6894: add rax, r8
    rax = t369;

    // 0x1423f6897: add rax, r10
    rax = v22411;

    // 0x1423f689a: add rax, rcx
    rax = v22419;

    // 0x1423f68a7: add rcx, rax
    rcx = t370;

    // 0x1423f68aa: add rcx, qword ptr [rbp - 0x58]
    rcx = t371;

    // 0x1423f68b5: pop rbp
    rbp = v2057;

    // 0x1428e6ab3: mov rbp, rsp
    rbp = v22466;

    // 0x1428e6ab6: sub rsp, 0x168
    rsp = 0x7fff001fecc8;

    // 0x1428e6abd: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1428e6ac9: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v21631;

    // 0x1428e6ad1: mov rbx, qword ptr [r12 + 0x198]
    rbx = v22238;

    // 0x1428e6ae8: setb dl
    rdx = t372;

    // 0x1428e6b01: seta dl
    rdx = t373;

    // 0x1428e6b04: mov r8, rdx
    r8 = v22552;

    // 0x1428e6b0e: mov rax, rcx
    rax = v22488;

    // 0x1428e6b1e: xor rcx, rbx
    rcx = t374;

    // 0x1428e6b21: add rcx, rax
    rcx = t375;

    // 0x1428e6b2e: add rdx, rcx
    rdx = t376;

    // 0x1428e6b31: imul rdx, r8
    rdx = t377;

    // 0x1428e6b35: mov r10, r8
    r10 = v22554;

    // 0x1428e6b60: seta r8b
    r8 = t378;

    // 0x1428e6b64: mov r9, r8
    r9 = v22643;

    // 0x1428e6b71: xor rcx, rbx
    rcx = t379;

    // 0x1428e6b74: add rcx, rax
    rcx = t380;

    // 0x1428e6b77: sub rcx, rdx
    rcx = t381;

    // 0x1428e6b84: add r8, rcx
    r8 = t382;

    // 0x1428e6b87: imul r8, r9
    r8 = t383;

    // 0x1428e6b8b: mov r14, r9
    r14 = v22645;

    // 0x1428e6b8e: add r8, rdx
    r8 = t384;

    // 0x1428e6ba0: seta cl
    rcx = t385;

    // 0x1428e6ba3: mov r15, rcx
    r15 = v22713;

    // 0x1428e6bb4: mov rsi, rdi
    rsi = v22501;

    // 0x1428e6bb7: mov rdx, rdi
    rdx = v22501;

    // 0x1428e6bba: xor rdx, rax
    rdx = v22728;

    // 0x1428e6bc1: mov rcx, rdx
    rcx = v22741;

    // 0x1428e6bc8: mov rdi, rdx
    rdi = v22741;

    // 0x1428e6bcf: shr rdi, cl
    rdi = v22756;

    // 0x1428e6bd9: mov r9, rdi
    r9 = v22777;

    // 0x1428e6be6: mov rdx, rsi
    rdx = v22730;

    // 0x1428e6be9: xor rdx, rax
    rdx = v22783;

    // 0x1428e6bf0: mov rcx, rdx
    rcx = v22794;

    // 0x1428e6bf7: mov rdi, rdx
    rdi = v22794;

    // 0x1428e6c18: mov r11, rax
    r11 = v22843;

    // 0x1428e6c2c: mov rdx, rsi
    rdx = v22730;

    // 0x1428e6c36: xor rdx, rax
    rdx = v22863;

    // 0x1428e6c3d: mov rcx, rdx
    rcx = v22885;

    // 0x1428e6c44: mov rdi, rdx
    rdi = v22885;

    // 0x1428e6c55: lea rax, [r8 + rbp]
    rax = t386;

    // 0x1428e6c59: add rax, -0xf0
    rax = t387;

    // 0x1428e6c66: neg r8
    r8 = t388;

    // 0x1428e6c69: imul r8, r15
    r8 = t389;

    // 0x1428e6c74: mov r8, r9
    r8 = v22781;

    // 0x1428e6ca4: mov rdi, rsi
    rdi = v22730;

    // 0x1428e6ca7: xor rdi, rdx
    rdi = v23027;

    // 0x1428e6cae: mov rcx, rdi
    rcx = v23038;

    // 0x1428e6cb5: mov r9, rdi
    r9 = v23038;

    // 0x1428e6cc6: mov ecx, r10d
    rcx = t390;

    // 0x1428e6cc9: and cl, al
    rcx = t391;

    // 0x1428e6cce: xor r9, r8
    r9 = 0xfad899410329eeb4;

    // 0x1428e6cfd: mov rdi, rax
    rdi = v23139;

    // 0x1428e6d00: mov rsi, rax
    rsi = v23139;

    // 0x1428e6d0a: mov rcx, rdi
    rcx = v23154;

    // 0x1428e6d11: mov rax, rdi
    rax = v23154;

    // 0x1428e6d22: movabs rdx, 0xba64a4689a2bae97
    rdx = 0xba64a4689a2bae97;

    // 0x1428e6d2c: mov rdi, rsi
    rdi = v23145;

    // 0x1428e6d2f: mov r8, rsi
    r8 = v23145;

    // 0x1428e6d35: imul rdi, rdx
    rdi = 0x4d4125c91b114111;

    // 0x1428e6d39: mov rcx, rdi
    rcx = v23207;

    // 0x1428e6d40: mov rsi, rdi
    rsi = v23207;

    // 0x1428e6d4d: imul rsi, rdx
    rsi = 0xfc9c32c32bf1786b;

    // 0x1428e6d55: mov ecx, r14d
    rcx = t392;

    // 0x1428e6d58: mov r15, rbx
    r15 = v22503;

    // 0x1428e6d5b: and cl, r15b
    rcx = t393;

    // 0x1428e6d61: xor rax, rsi
    rax = 0xe83010ed5df19643;

    // 0x140493796: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x14049379b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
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
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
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
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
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
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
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
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t443;
    *(uint8_t*)0x7fff001fef46 = t444;
    *(uint8_t*)0x7fff001fef45 = t445;
    *(uint8_t*)0x7fff001fef44 = t446;
    *(uint8_t*)0x7fff001fef43 = t447;
    *(uint8_t*)0x7fff001fef42 = t448;
    *(uint8_t*)0x7fff001fef41 = t449;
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
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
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
    *(uint8_t*)0x7fff001fef97 = t457;
    *(uint8_t*)0x7fff001fef96 = t458;
    *(uint8_t*)0x7fff001fef95 = t459;
    *(uint8_t*)0x7fff001fef94 = t460;
    *(uint8_t*)0x7fff001fef93 = t461;
    *(uint8_t*)0x7fff001fef92 = t462;
    *(uint8_t*)0x7fff001fef91 = t463;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t464;
    *(uint8_t*)0x7fff001fef9e = t465;
    *(uint8_t*)0x7fff001fef9d = t466;
    *(uint8_t*)0x7fff001fef9c = t467;
    *(uint8_t*)0x7fff001fef9b = t468;
    *(uint8_t*)0x7fff001fef9a = t469;
    *(uint8_t*)0x7fff001fef99 = t470;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1404937a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016c3df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016c3f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423f2c32: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423f2c61: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1aaef50b0c2c6b19;

    // 0x1423f2c68: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2815;

    // 0x1423f2c7b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1aaef50b0c2c6b1a;

    // 0x1423f2cc6: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x1423f2cea: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2847;

    // 0x1423f2d15: mov ecx, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1423f2d18: and ecx, r14d
    *(bytes<0>*)<sym> = t479;

    // 0x1423f2d1b: lea r8d, [r10 + 4]
    *(bytes<0>*)<sym> = t480;

    // 0x1423f2d1f: and r8d, r14d
    *(bytes<0>*)<sym> = t481;

    // 0x1423f2d29: mov ebx, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x1423f2d2c: and ebx, r14d
    *(bytes<0>*)<sym> = t483;

    // 0x1423f2d2f: cmp r8d, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1423f2d32: adc r11d, 0
    *(bytes<0>*)<sym> = t485;

    // 0x1423f2d40: and ecx, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x1423f2d4a: cmp ecx, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x1423f2d50: movzx ecx, r11b
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x1423f2da7: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x1423f2e66: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t490;
    *(uint8_t*)0x7fff001febd6 = t491;
    *(uint8_t*)0x7fff001febd5 = t492;
    *(uint8_t*)0x7fff001febd4 = t493;
    *(uint8_t*)0x7fff001febd3 = t494;
    *(uint8_t*)0x7fff001febd2 = t495;
    *(uint8_t*)0x7fff001febd1 = t496;
    *(uint64_t*)0x7fff001febd0 = v3425;

    // 0x1423f2e71: mov r11d, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1423f2f5a: lea ebx, [r10 + rcx]
    *(bytes<0>*)<sym> = t498;

    // 0x1423f2f6b: cmp r10b, bl
    *(bytes<0>*)<sym> = t499;

    // 0x1423f2f71: cmp bl, r11b
    *(bytes<0>*)<sym> = t500;

    // 0x1423f2f7d: mov ebx, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x1423f2f85: movzx ecx, bl
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x1423f2ff0: cmp r15, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x1423f3005: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t505;
    *(uint8_t*)0x7fff001fed9e = t506;
    *(uint8_t*)0x7fff001fed9d = t507;
    *(uint8_t*)0x7fff001fed9c = t508;
    *(uint8_t*)0x7fff001fed9b = t509;
    *(uint8_t*)0x7fff001fed9a = t510;
    *(uint8_t*)0x7fff001fed99 = t511;
    *(uint64_t*)0x7fff001fed98 = v3795;

    // 0x1423f3031: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t512;
    *(uint8_t*)0x7fff001feda6 = t513;
    *(uint8_t*)0x7fff001feda5 = t514;
    *(uint8_t*)0x7fff001feda4 = t515;
    *(uint8_t*)0x7fff001feda3 = t516;
    *(uint8_t*)0x7fff001feda2 = t517;
    *(uint8_t*)0x7fff001feda1 = t518;
    *(uint64_t*)0x7fff001feda0 = v3880;

    // 0x1423f3045: cmp rbx, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x1423f304f: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v4015;

    // 0x1423f3082: mov ecx, r15d
    *(bytes<0>*)<sym> = t520;

    // 0x1423f3095: cmp rbx, r10
    *(bytes<0>*)<sym> = t521;

    // 0x1423f30a2: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x38;
    *(uint8_t*)0x7fff001fec6e = 0x72;
    *(uint8_t*)0x7fff001fec6d = 0xf;
    *(uint8_t*)0x7fff001fec6c = 0x6c;
    *(uint8_t*)0x7fff001fec6b = 0x9f;
    *(uint8_t*)0x7fff001fec6a = 0xc;
    *(uint8_t*)0x7fff001fec69 = 0xcd;
    *(uint64_t*)0x7fff001fec68 = v4110;

    // 0x1423f30ad: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t522;
    *(uint8_t*)0x7fff001fed26 = t523;
    *(uint8_t*)0x7fff001fed25 = t524;
    *(uint8_t*)0x7fff001fed24 = t525;
    *(uint8_t*)0x7fff001fed23 = t526;
    *(uint8_t*)0x7fff001fed22 = t527;
    *(uint8_t*)0x7fff001fed21 = t528;
    *(uint64_t*)0x7fff001fed20 = v4123;

    // 0x1423f30b8: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4136;

    // 0x1423f30c0: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4149;

    // 0x1423f30cb: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint8_t*)0x7fff001feb6b = 0x40;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x3d;
    *(uint64_t*)0x7fff001feb68 = v4162;

    // 0x1423f30d9: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = t529;
    *(uint8_t*)0x7fff001febe6 = t530;
    *(uint8_t*)0x7fff001febe5 = t531;
    *(uint8_t*)0x7fff001febe4 = t532;
    *(uint8_t*)0x7fff001febe3 = t533;
    *(uint8_t*)0x7fff001febe2 = t534;
    *(uint8_t*)0x7fff001febe1 = t535;
    *(uint64_t*)0x7fff001febe0 = v4175;

    // 0x1423f30e7: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4188;

    // 0x1423f30f2: mov qword ptr [rbp - 0x258], r11
    *(uint8_t*)0x7fff001febdf = t536;
    *(uint8_t*)0x7fff001febde = t537;
    *(uint8_t*)0x7fff001febdd = t538;
    *(uint8_t*)0x7fff001febdc = t539;
    *(uint8_t*)0x7fff001febdb = t540;
    *(uint8_t*)0x7fff001febda = t541;
    *(uint8_t*)0x7fff001febd9 = t542;
    *(uint64_t*)0x7fff001febd8 = v4201;

    // 0x1423f3107: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v4216;

    // 0x1423f3115: mov qword ptr [rbp - 0x2b8], r11
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v4229;

    // 0x1423f3123: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t543;
    *(uint8_t*)0x7fff001fecde = t544;
    *(uint8_t*)0x7fff001fecdd = t545;
    *(uint8_t*)0x7fff001fecdc = t546;
    *(uint8_t*)0x7fff001fecdb = t547;
    *(uint8_t*)0x7fff001fecda = t548;
    *(uint8_t*)0x7fff001fecd9 = t549;
    *(uint64_t*)0x7fff001fecd8 = v4242;

    // 0x1423f3131: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4255;

    // 0x1423f313f: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4268;

    // 0x1423f3154: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4283;

    // 0x1423f3172: mov dword ptr [rbp - 0x100], r9d
    *(uint32_t*)0x7fff001fed30 = t550;

    // 0x1423f3197: movzx ecx, cl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x1423f319a: and ecx, r9d
    *(bytes<0>*)<sym> = t553;

    // 0x1423f319d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t554;
    *(uint8_t*)0x7fff001fed66 = t555;
    *(uint8_t*)0x7fff001fed65 = t556;
    *(uint8_t*)0x7fff001fed64 = t557;
    *(uint8_t*)0x7fff001fed63 = t558;
    *(uint8_t*)0x7fff001fed62 = t559;
    *(uint8_t*)0x7fff001fed61 = t560;
    *(uint64_t*)0x7fff001fed60 = v4345;

    // 0x1423f31fc: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t561;
    *(uint8_t*)0x7fff001fec8e = t562;
    *(uint8_t*)0x7fff001fec8d = t563;
    *(uint8_t*)0x7fff001fec8c = t564;
    *(uint8_t*)0x7fff001fec8b = t565;
    *(uint8_t*)0x7fff001fec8a = t566;
    *(uint8_t*)0x7fff001fec89 = t567;
    *(uint64_t*)0x7fff001fec88 = v4214;

    // 0x1423f3209: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t568;
    *(uint8_t*)0x7fff001fee16 = t569;
    *(uint8_t*)0x7fff001fee15 = t570;
    *(uint8_t*)0x7fff001fee14 = t571;
    *(uint8_t*)0x7fff001fee13 = t572;
    *(uint8_t*)0x7fff001fee12 = t573;
    *(uint8_t*)0x7fff001fee11 = t574;
    *(uint64_t*)0x7fff001fee10 = v4451;

    // 0x1423f321b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v4478;

    // 0x1423f321f: cmp rax, rdx
    *(bytes<0>*)<sym> = t582;

    // 0x1423f3222: adc ebx, 0
    *(bytes<0>*)<sym> = t583;

    // 0x1423f3239: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t584;
    *(uint8_t*)0x7fff001fee1e = t585;
    *(uint8_t*)0x7fff001fee1d = t586;
    *(uint8_t*)0x7fff001fee1c = t587;
    *(uint8_t*)0x7fff001fee1b = t588;
    *(uint8_t*)0x7fff001fee1a = t589;
    *(uint8_t*)0x7fff001fee19 = t590;
    *(uint64_t*)0x7fff001fee18 = v4531;

    // 0x1423f3240: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t591;
    *(uint8_t*)0x7fff001fed7e = t592;
    *(uint8_t*)0x7fff001fed7d = t593;
    *(uint8_t*)0x7fff001fed7c = t594;
    *(uint8_t*)0x7fff001fed7b = t595;
    *(uint8_t*)0x7fff001fed7a = t596;
    *(uint8_t*)0x7fff001fed79 = t597;
    *(uint64_t*)0x7fff001fed78 = v4550;

    // 0x1423f3283: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f328c: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f32a0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4709;

    // 0x1423f32d0: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v4787;

    // 0x1423f32eb: mov dword ptr [rbp - 0x184], ebx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1423f32f1: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f32f5: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f32fd: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1423f334d: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3357: mov dword ptr [rbp - 0x194], r10d
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1423f335e: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3367: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1423f33bb: mov dword ptr [rbp - 0xc8], r10d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1423f33c2: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f33c8: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f33d1: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1423f3454: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v5308;

    // 0x1423f3480: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v5421;

    // 0x1423f3491: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5357;

    // 0x1423f34a2: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5470;

    // 0x1423f34e5: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5548;

    // 0x1423f3507: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3510: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3542: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v5725;

    // 0x1423f355c: mov dword ptr [rbp - 0x18c], r10d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1423f3563: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3568: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3570: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1423f358a: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4385;

    // 0x1423f35c5: mov dword ptr [rbp - 0xf8], r10d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1423f35cc: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f35d2: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f35db: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1423f3622: mov dword ptr [rbp - 0x174], ebx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x1423f3628: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f362d: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3636: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1423f367d: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v6263;

    // 0x1423f3684: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f368a: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3692: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6313;

    // 0x1423f36ef: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f36f9: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v6460;

    // 0x1423f3700: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3709: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6494;

    // 0x1423f3758: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6587;

    // 0x1423f377b: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v6647;

    // 0x1423f3790: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v6676;

    // 0x1423f3797: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f37a8: mov qword ptr [rbp - 0x280], r10
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v6714;

    // 0x1423f37af: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f37b8: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v6748;

    // 0x1423f3811: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v6870;

    // 0x1423f3818: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f381e: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3826: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6920;

    // 0x1423f3870: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7003;

    // 0x1423f38ad: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f38de: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f38e2: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f38f6: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v4401;

    // 0x1423f3917: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7266;

    // 0x1423f3930: mov dword ptr [rbp - 0x5c], edi
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1423f3933: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3938: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3948: mov dword ptr [rbp - 0x164], eax
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x1423f399d: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f39a6: mov dword ptr [rbp - 0x16c], edi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1423f39ac: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f39bd: mov dword ptr [rbp - 0x168], eax
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1423f39ed: mov dword ptr [rbp - 0x17c], edx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1423f39f3: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f39f9: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3a0b: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1423f3a4f: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3a59: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v7821;

    // 0x1423f3a60: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3a69: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7855;

    // 0x1423f3ab3: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3ac6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7970;

    // 0x1423f3acd: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3ae2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8013;

    // 0x1423f3b2f: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3b39: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8151;

    // 0x1423f3b40: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3b56: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8194;

    // 0x1423f3b9f: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3ba9: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v8330;

    // 0x1423f3bb0: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3bc8: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8373;

    // 0x1423f3cb0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x71;
    *(uint8_t*)0x7fff001fed5e = 0x4b;
    *(uint8_t*)0x7fff001fed5d = 0xce;
    *(uint8_t*)0x7fff001fed5c = 0xbb;
    *(uint64_t*)0x7fff001fed58 = v8487;

    // 0x1423f3cfd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f3d8c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t598;
    *(uint8_t*)0x7fff001fee1e = t599;
    *(uint8_t*)0x7fff001fee1d = t600;
    *(uint8_t*)0x7fff001fee1c = t601;
    *(uint8_t*)0x7fff001fee1b = t602;
    *(uint8_t*)0x7fff001fee1a = t603;
    *(uint8_t*)0x7fff001fee19 = t604;
    *(uint64_t*)0x7fff001fee18 = v8884;

    // 0x1423f3da8: cmp rax, r15
    *(bytes<0>*)<sym> = t605;

    // 0x1423f3daf: mov ecx, r14d
    *(bytes<0>*)<sym> = t606;

    // 0x1423f3db2: adc ecx, 0
    *(bytes<0>*)<sym> = t607;

    // 0x1423f3dd7: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v8872;

    // 0x1423f3dec: cmp rcx, r15
    *(bytes<0>*)<sym> = t608;

    // 0x1423f3df2: adc edx, 0
    *(bytes<0>*)<sym> = t609;

    // 0x1423f3ead: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v9237;

    // 0x1423f3ef0: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v9317;

    // 0x1423f3efb: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t610;
    *(uint8_t*)0x7fff001fedae = t611;
    *(uint8_t*)0x7fff001fedad = t612;
    *(uint8_t*)0x7fff001fedac = t613;
    *(uint8_t*)0x7fff001fedab = t614;
    *(uint8_t*)0x7fff001fedaa = t615;
    *(uint8_t*)0x7fff001feda9 = t616;
    *(uint64_t*)0x7fff001feda8 = v9335;

    // 0x1423f3f05: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x23;
    *(uint8_t*)0x7fff001fecee = 0x26;
    *(uint8_t*)0x7fff001feced = 0xa1;
    *(uint8_t*)0x7fff001fecec = 0x95;
    *(uint8_t*)0x7fff001feceb = 0xa7;
    *(uint8_t*)0x7fff001fecea = 0x7;
    *(uint8_t*)0x7fff001fece9 = 0x7b;
    *(uint64_t*)0x7fff001fece8 = v9350;

    // 0x1423f3f5a: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x62;
    *(uint8_t*)0x7fff001fec36 = 0x30;
    *(uint8_t*)0x7fff001fec35 = 0x80;
    *(uint8_t*)0x7fff001fec34 = 0xec;
    *(uint8_t*)0x7fff001fec33 = 0xcb;
    *(uint8_t*)0x7fff001fec32 = 0x91;
    *(uint8_t*)0x7fff001fec31 = 0x1a;
    *(uint64_t*)0x7fff001fec30 = v9452;

    // 0x1423f3f6e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9474;

    // 0x1423f3fac: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t617;
    *(uint8_t*)0x7fff001fecf6 = t618;
    *(uint8_t*)0x7fff001fecf5 = t619;
    *(uint8_t*)0x7fff001fecf4 = t620;
    *(uint8_t*)0x7fff001fecf3 = t621;
    *(uint8_t*)0x7fff001fecf2 = t622;
    *(uint8_t*)0x7fff001fecf1 = t623;
    *(uint64_t*)0x7fff001fecf0 = v9545;

    // 0x1423f3fca: movzx r15d, byte ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x1423f3fda: movzx ecx, byte ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x1423f406f: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t628;
    *(uint8_t*)0x7fff001fec1e = t629;
    *(uint8_t*)0x7fff001fec1d = t630;
    *(uint8_t*)0x7fff001fec1c = t631;
    *(uint8_t*)0x7fff001fec1b = t632;
    *(uint8_t*)0x7fff001fec1a = t633;
    *(uint8_t*)0x7fff001fec19 = t634;
    *(uint64_t*)0x7fff001fec18 = v9757;

    // 0x1423f4079: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t635;
    *(uint8_t*)0x7fff001fee2f = t635;

    // 0x1423f40ba: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t636;
    *(uint8_t*)0x7fff001fec26 = t637;
    *(uint8_t*)0x7fff001fec25 = t638;
    *(uint8_t*)0x7fff001fec24 = t639;
    *(uint8_t*)0x7fff001fec23 = t640;
    *(uint8_t*)0x7fff001fec22 = t641;
    *(uint8_t*)0x7fff001fec21 = t642;
    *(uint64_t*)0x7fff001fec20 = v9848;

    // 0x1423f40c7: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9866;

    // 0x1423f40fa: mov r12d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x1423f4112: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t644;
    *(uint8_t*)0x7fff001fec2e = t645;
    *(uint8_t*)0x7fff001fec2d = t646;
    *(uint8_t*)0x7fff001fec2c = t647;
    *(uint8_t*)0x7fff001fec2b = t648;
    *(uint8_t*)0x7fff001fec2a = t649;
    *(uint8_t*)0x7fff001fec29 = t650;
    *(uint64_t*)0x7fff001fec28 = v9958;

    // 0x1423f4128: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9980;

    // 0x1423f4138: mov r13d, edx
    *(bytes<0>*)<sym> = t651;

    // 0x1423f413b: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = t652;
    *(uint32_t*)0x7fff001fecd0 = t651;

    // 0x1423f416e: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1423f417e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t653;
    *(uint8_t*)0x7fff001fedae = t654;
    *(uint8_t*)0x7fff001fedad = t655;
    *(uint8_t*)0x7fff001fedac = t656;
    *(uint8_t*)0x7fff001fedab = t657;
    *(uint8_t*)0x7fff001fedaa = t658;
    *(uint8_t*)0x7fff001feda9 = t659;
    *(uint64_t*)0x7fff001feda8 = v10074;

    // 0x1423f41e4: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x58;
    *(uint8_t*)0x7fff001fed0e = 0x1a;
    *(uint8_t*)0x7fff001fed0d = 0x16;
    *(uint8_t*)0x7fff001fed0c = 0x92;
    *(uint8_t*)0x7fff001fed0b = 0x7;
    *(uint8_t*)0x7fff001fed0a = 0x4b;
    *(uint8_t*)0x7fff001fed09 = 0x8a;
    *(uint64_t*)0x7fff001fed08 = v10193;

    // 0x1423f4239: movzx ecx, r12b
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x1423f423d: and ecx, r13d
    *(bytes<0>*)<sym> = t662;

    // 0x1423f4240: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t663;
    *(uint8_t*)0x7fff001feda6 = t664;
    *(uint8_t*)0x7fff001feda5 = t665;
    *(uint8_t*)0x7fff001feda4 = t666;
    *(uint8_t*)0x7fff001feda3 = t667;
    *(uint8_t*)0x7fff001feda2 = t668;
    *(uint8_t*)0x7fff001feda1 = t669;
    *(uint64_t*)0x7fff001feda0 = v10323;

    // 0x1423f425e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t670;
    *(uint8_t*)0x7fff001fedde = t671;
    *(uint8_t*)0x7fff001feddd = t672;
    *(uint8_t*)0x7fff001feddc = t673;
    *(uint8_t*)0x7fff001feddb = t674;
    *(uint8_t*)0x7fff001fedda = t675;
    *(uint8_t*)0x7fff001fedd9 = t676;
    *(uint64_t*)0x7fff001fedd8 = v10363;

    // 0x1423f4267: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xc7;
    *(uint8_t*)0x7fff001fed16 = 0xd5;
    *(uint8_t*)0x7fff001fed15 = 0xc9;
    *(uint8_t*)0x7fff001fed14 = 0x19;
    *(uint8_t*)0x7fff001fed13 = 0xf3;
    *(uint8_t*)0x7fff001fed12 = 0x54;
    *(uint8_t*)0x7fff001fed11 = 0x3b;
    *(uint64_t*)0x7fff001fed10 = v10384;

    // 0x1423f4273: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10401;

    // 0x1423f4280: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t677;
    *(uint8_t*)0x7fff001fede6 = t678;
    *(uint8_t*)0x7fff001fede5 = t679;
    *(uint8_t*)0x7fff001fede4 = t680;
    *(uint8_t*)0x7fff001fede3 = t681;
    *(uint8_t*)0x7fff001fede2 = t682;
    *(uint8_t*)0x7fff001fede1 = t683;
    *(uint64_t*)0x7fff001fede0 = v10427;

    // 0x1423f4295: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t684;
    *(uint8_t*)0x7fff001fec4e = t685;
    *(uint8_t*)0x7fff001fec4d = t686;
    *(uint8_t*)0x7fff001fec4c = t687;
    *(uint8_t*)0x7fff001fec4b = t688;
    *(uint8_t*)0x7fff001fec4a = t689;
    *(uint8_t*)0x7fff001fec49 = t690;
    *(uint64_t*)0x7fff001fec48 = v10456;

    // 0x1423f42b6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10509;

    // 0x1423f42bf: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f42e3: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1423f42ee: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1423f42ff: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4306: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v10620;

    // 0x1423f4313: mov dword ptr [rbp - 0x15c], ecx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1423f4355: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1423f4367: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4380: test r13w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f439b: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43a5: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43bb: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43d1: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f43d7: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4409: cmp dx, di
    *(bytes<0>*)<sym> = 0x31d;

    // 0x1423f4419: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f4433: cmp cx, si
    *(bytes<0>*)<sym> = 0xfc4;

    // 0x1423f4634: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11764;

    // 0x1423f4681: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x99737f2a91568685;

    // 0x1423f46b7: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x75;
    *(uint8_t*)0x7fff001fed1e = 0x1c;
    *(uint8_t*)0x7fff001fed1d = 0x18;
    *(uint8_t*)0x7fff001fed1c = 0xda;
    *(uint8_t*)0x7fff001fed1b = 0x1b;
    *(uint8_t*)0x7fff001fed1a = 0xe5;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v11930;

    // 0x1423f46e6: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v11982;

    // 0x1423f4721: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12073;

    // 0x1423f4728: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t691;
    *(uint8_t*)0x7fff001fedde = t692;
    *(uint8_t*)0x7fff001feddd = t693;
    *(uint8_t*)0x7fff001feddc = t694;
    *(uint8_t*)0x7fff001feddb = t695;
    *(uint8_t*)0x7fff001fedda = t696;
    *(uint8_t*)0x7fff001fedd9 = t697;
    *(uint64_t*)0x7fff001fedd8 = v12092;

    // 0x1423f4747: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12136;

    // 0x1423f478f: cmp rdi, rsi
    *(bytes<0>*)<sym> = v12221;

    // 0x1423f4798: cmp rcx, rsi
    *(bytes<0>*)<sym> = v12238;

    // 0x1423f479e: cmp rdx, r11
    *(bytes<0>*)<sym> = v12198;

    // 0x1423f47a5: cmp rdx, rdi
    *(bytes<0>*)<sym> = v12198;

    // 0x1423f47f7: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v12380;

    // 0x1423f4805: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12402;

    // 0x1423f4842: mov eax, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t651;

    // 0x1423f484b: movzx eax, al
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x1423f4855: and edx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x1423f4875: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12511;

    // 0x1423f487c: mov eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t550;

    // 0x1423f4885: movzx eax, al
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x1423f488f: and edi, eax
    *(bytes<0>*)<sym> = t703;

    // 0x1423f4897: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t704;
    *(uint8_t*)0x7fff001fed8e = t705;
    *(uint8_t*)0x7fff001fed8d = t706;
    *(uint8_t*)0x7fff001fed8c = t707;
    *(uint8_t*)0x7fff001fed8b = t708;
    *(uint8_t*)0x7fff001fed8a = t709;
    *(uint8_t*)0x7fff001fed89 = t710;
    *(uint64_t*)0x7fff001fed88 = v12557;

    // 0x1423f48df: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12634;

    // 0x1423f48e6: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v12653;

    // 0x1423f48fd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12676;

    // 0x1423f4905: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12692;

    // 0x1423f4916: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12719;

    // 0x1423f4d29: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v13964;

    // 0x1423f4dc4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14122;

    // 0x1423f4dcf: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14143;

    // 0x1423f4dd6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x9;
    *(uint8_t*)0x7fff001fed46 = 0xb4;
    *(uint8_t*)0x7fff001fed45 = 0xd5;
    *(uint8_t*)0x7fff001fed44 = 0x97;
    *(uint8_t*)0x7fff001fed43 = 0x75;
    *(uint8_t*)0x7fff001fed42 = 0x19;
    *(uint8_t*)0x7fff001fed41 = 0x94;
    *(uint64_t*)0x7fff001fed40 = v14162;

    // 0x1423f4de4: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v14189;

    // 0x1423f4e61: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v14333;

    // 0x1423f4ed0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14469;

    // 0x1423f4edf: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v14543;

    // 0x1423f4ee6: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v14562;

    // 0x1423f4f11: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t711;
    *(uint8_t*)0x7fff001fee06 = t712;
    *(uint8_t*)0x7fff001fee05 = t713;
    *(uint8_t*)0x7fff001fee04 = t714;
    *(uint8_t*)0x7fff001fee03 = t715;
    *(uint8_t*)0x7fff001fee02 = t716;
    *(uint8_t*)0x7fff001fee01 = t717;
    *(uint64_t*)0x7fff001fee00 = v14597;

    // 0x1423f4fb6: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t718;
    *(uint8_t*)0x7fff001fee26 = t719;
    *(uint8_t*)0x7fff001fee25 = t720;
    *(uint8_t*)0x7fff001fee24 = t721;
    *(uint8_t*)0x7fff001fee23 = t722;
    *(uint8_t*)0x7fff001fee22 = t723;
    *(uint8_t*)0x7fff001fee21 = t724;
    *(uint64_t*)0x7fff001fee20 = v14763;

    // 0x1423f4fe3: and edx, eax
    *(bytes<0>*)<sym> = t725;

    // 0x1423f500e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14870;

    // 0x1423f5035: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t726;
    *(uint8_t*)0x7fff001fed96 = t727;
    *(uint8_t*)0x7fff001fed95 = t728;
    *(uint8_t*)0x7fff001fed94 = t729;
    *(uint8_t*)0x7fff001fed93 = t730;
    *(uint8_t*)0x7fff001fed92 = t731;
    *(uint8_t*)0x7fff001fed91 = t732;
    *(uint64_t*)0x7fff001fed90 = v14901;

    // 0x1423f504f: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t733;

    // 0x1423f5058: mov eax, r13d
    *(bytes<0>*)<sym> = t733;

    // 0x1423f5060: and eax, esi
    *(bytes<0>*)<sym> = t734;

    // 0x1423f5062: and r9d, esi
    *(bytes<0>*)<sym> = t735;

    // 0x1423f5065: and edx, esi
    *(bytes<0>*)<sym> = t735;

    // 0x1423f506e: mov ebx, edi
    *(bytes<0>*)<sym> = t736;

    // 0x1423f5070: and ebx, esi
    *(bytes<0>*)<sym> = t737;

    // 0x1423f507f: lea r10d, [r8 + rdi]
    *(bytes<0>*)<sym> = t736;

    // 0x1423f5088: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f5091: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f509d: and r14d, r12d
    *(bytes<0>*)<sym> = t738;

    // 0x1423f50a6: and r12d, r10d
    *(bytes<0>*)<sym> = t739;

    // 0x1423f50c1: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f50ca: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f50db: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f50e5: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f5116: movzx eax, cl
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x1423f519c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t742;
    *(uint8_t*)0x7fff001fedb6 = t743;
    *(uint8_t*)0x7fff001fedb5 = t744;
    *(uint8_t*)0x7fff001fedb4 = t745;
    *(uint8_t*)0x7fff001fedb3 = t746;
    *(uint8_t*)0x7fff001fedb2 = t747;
    *(uint8_t*)0x7fff001fedb1 = t748;
    *(uint64_t*)0x7fff001fedb0 = v15402;

    // 0x1423f5f4e: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x1;

    // 0x1423f5f5d: cmp rdi, r13
    *(bytes<0>*)<sym> = 0x1;

    // 0x1423f5f68: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v19595;

    // 0x1423f5f7c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v19627;

    // 0x1423f62a5: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f62ad: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v19595;

    // 0x1423f62bb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f6324: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t749;
    *(uint8_t*)0x7fff001fedde = t750;
    *(uint8_t*)0x7fff001feddd = t751;
    *(uint8_t*)0x7fff001feddc = t752;
    *(uint8_t*)0x7fff001feddb = t753;
    *(uint8_t*)0x7fff001fedda = t754;
    *(uint8_t*)0x7fff001fedd9 = t755;
    *(uint64_t*)0x7fff001fedd8 = v20752;

    // 0x1423f632f: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t749;
    *(uint8_t*)0x7fff001fee46 = t750;
    *(uint8_t*)0x7fff001fee45 = t751;
    *(uint8_t*)0x7fff001fee44 = t752;
    *(uint8_t*)0x7fff001fee43 = t753;
    *(uint8_t*)0x7fff001fee42 = t754;
    *(uint8_t*)0x7fff001fee41 = t755;
    *(uint64_t*)0x7fff001fee40 = v20752;

    // 0x1423f636e: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v20838;

    // 0x1423f63d1: mov qword ptr [r13 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x15;
    *(uint8_t*)0x7fff001fee56 = 0xbe;
    *(uint8_t*)0x7fff001fee55 = 0x9a;
    *(uint8_t*)0x7fff001fee54 = 0x5f;
    *(uint8_t*)0x7fff001fee53 = 0x16;
    *(uint8_t*)0x7fff001fee52 = 0x91;
    *(uint8_t*)0x7fff001fee51 = 0xb;
    *(uint64_t*)0x7fff001fee50 = v20966;

    // 0x1423f63e2: mov qword ptr [r13 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x5d;
    *(uint8_t*)0x7fff001fee5e = 0xa5;
    *(uint8_t*)0x7fff001fee5d = 0xcb;
    *(uint8_t*)0x7fff001fee5c = 0x41;
    *(uint8_t*)0x7fff001fee5b = 0x32;
    *(uint8_t*)0x7fff001fee5a = 0x7d;
    *(uint8_t*)0x7fff001fee59 = 0x2e;
    *(uint64_t*)0x7fff001fee58 = v20997;

    // 0x1423f641c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xf;
    *(uint8_t*)0x7fff001fee0e = 0x19;
    *(uint8_t*)0x7fff001fee0d = 0x68;
    *(uint8_t*)0x7fff001fee0c = 0x1a;
    *(uint8_t*)0x7fff001fee0b = 0x21;
    *(uint8_t*)0x7fff001fee0a = 0x49;
    *(uint8_t*)0x7fff001fee09 = 0xc3;
    *(uint64_t*)0x7fff001fee08 = v21090;

    // 0x1423f6483: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t756;
    *(uint8_t*)0x7fff001fecde = t757;
    *(uint8_t*)0x7fff001fecdd = t758;
    *(uint8_t*)0x7fff001fecdc = t759;
    *(uint8_t*)0x7fff001fecdb = t760;
    *(uint8_t*)0x7fff001fecda = t761;
    *(uint8_t*)0x7fff001fecd9 = t762;
    *(uint64_t*)0x7fff001fecd8 = v21213;

    // 0x1423f64b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21246;

    // 0x1423f64c7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21276;

    // 0x1423f64e9: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v21307;

    // 0x1423f6512: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21349;

    // 0x1423f652d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21379;

    // 0x1423f6594: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t763;
    *(uint8_t*)0x7fff001feece = t764;
    *(uint8_t*)0x7fff001feecd = t765;
    *(uint8_t*)0x7fff001feecc = t766;
    *(uint8_t*)0x7fff001feecb = t767;
    *(uint8_t*)0x7fff001feeca = t768;
    *(uint8_t*)0x7fff001feec9 = t769;
    *(uint64_t*)0x7fff001feec8 = v21494;

    // 0x1423f659e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21507;

    // 0x1423f65a9: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t770;
    *(uint8_t*)0x7fff001fef2e = t771;
    *(uint8_t*)0x7fff001fef2d = t772;
    *(uint8_t*)0x7fff001fef2c = t773;
    *(uint8_t*)0x7fff001fef2b = t774;
    *(uint8_t*)0x7fff001fef2a = t775;
    *(uint8_t*)0x7fff001fef29 = t776;
    *(uint64_t*)0x7fff001fef28 = v21534;

    // 0x1423f65f2: sbb qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = 0x0;

    // 0x1423f6603: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21631;

    // 0x1423f6677: mov qword ptr [rax + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t777;
    *(uint8_t*)0x7fff001fef66 = t778;
    *(uint8_t*)0x7fff001fef65 = t779;
    *(uint8_t*)0x7fff001fef64 = t780;
    *(uint8_t*)0x7fff001fef63 = t781;
    *(uint8_t*)0x7fff001fef62 = t782;
    *(uint8_t*)0x7fff001fef61 = t783;
    *(uint64_t*)0x7fff001fef60 = v21779;

    // 0x1423f66a3: mov qword ptr [rax + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t784;
    *(uint8_t*)0x7fff001fef9e = t785;
    *(uint8_t*)0x7fff001fef9d = t786;
    *(uint8_t*)0x7fff001fef9c = t787;
    *(uint8_t*)0x7fff001fef9b = t788;
    *(uint8_t*)0x7fff001fef9a = t789;
    *(uint8_t*)0x7fff001fef99 = t790;
    *(uint64_t*)0x7fff001fef98 = v21850;

    // 0x1423f66b5: mov qword ptr [rax + 0x160], r12
    *(uint8_t*)0x7fff001fefa7 = 0x71;
    *(uint8_t*)0x7fff001fefa6 = 0x44;
    *(uint8_t*)0x7fff001fefa5 = 0x9e;
    *(uint8_t*)0x7fff001fefa4 = 0xfb;
    *(uint8_t*)0x7fff001fefa3 = 0x86;
    *(uint8_t*)0x7fff001fefa2 = 0x15;
    *(uint8_t*)0x7fff001fefa1 = 0x61;
    *(uint64_t*)0x7fff001fefa0 = v21082;

    // 0x1423f66c6: mov qword ptr [rax + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0xf;
    *(uint8_t*)0x7fff001fefae = 0x19;
    *(uint8_t*)0x7fff001fefad = 0x68;
    *(uint8_t*)0x7fff001fefac = 0x1a;
    *(uint8_t*)0x7fff001fefab = 0x21;
    *(uint8_t*)0x7fff001fefaa = 0x49;
    *(uint8_t*)0x7fff001fefa9 = 0xc3;
    *(uint64_t*)0x7fff001fefa8 = v21906;

    // 0x1423f66da: mov qword ptr [rax + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t791;
    *(uint8_t*)0x7fff001fefb6 = t792;
    *(uint8_t*)0x7fff001fefb5 = t793;
    *(uint8_t*)0x7fff001fefb4 = t794;
    *(uint8_t*)0x7fff001fefb3 = t795;
    *(uint8_t*)0x7fff001fefb2 = t796;
    *(uint8_t*)0x7fff001fefb1 = t797;
    *(uint64_t*)0x7fff001fefb0 = v21935;

    // 0x1423f66e7: mov qword ptr [rax + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v21948;

    // 0x1423f66ee: mov qword ptr [rax + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v21956;

    // 0x1423f67fb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t798;
    *(uint8_t*)0x7fff001fefde = t799;
    *(uint8_t*)0x7fff001fefdd = t800;
    *(uint8_t*)0x7fff001fefdc = t801;
    *(uint8_t*)0x7fff001fefdb = t802;
    *(uint8_t*)0x7fff001fefda = t803;
    *(uint8_t*)0x7fff001fefd9 = t804;
    *(uint64_t*)0x7fff001fefd8 = v22238;

    // 0x1428e6ab2: push rbp
    *(uint8_t*)0x7fff001fee37 = t805;
    *(uint8_t*)0x7fff001fee36 = t806;
    *(uint8_t*)0x7fff001fee35 = t807;
    *(uint8_t*)0x7fff001fee34 = t808;
    *(uint8_t*)0x7fff001fee33 = t809;
    *(uint8_t*)0x7fff001fee32 = t810;
    *(uint8_t*)0x7fff001fee31 = t811;
    *(uint64_t*)0x7fff001fee30 = v22461;

    // 0x1428e6ac5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v22488;

    // 0x1428e6ae5: cmp rbx, rax
    *(bytes<0>*)<sym> = t812;

    // 0x1428e6aeb: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22522;

    // 0x1428e6afe: cmp rbx, rax
    *(bytes<0>*)<sym> = t813;

    // 0x1428e6b38: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22554;

    // 0x1428e6b46: cmp rbx, rcx
    *(bytes<0>*)<sym> = t814;

    // 0x1428e6b5d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t815;

    // 0x1428e6b9d: cmp rbx, rax
    *(bytes<0>*)<sym> = t816;

    // 0x1428e6ba6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22713;

    // 0x1428e6c1b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x8c;
    *(uint8_t*)0x7fff001fed86 = 0x96;
    *(uint8_t*)0x7fff001fed85 = 0x55;
    *(uint8_t*)0x7fff001fed84 = 0xa4;
    *(uint8_t*)0x7fff001fed83 = 0x9d;
    *(uint8_t*)0x7fff001fed82 = 0x42;
    *(uint8_t*)0x7fff001fed81 = 0x7c;
    *(uint64_t*)0x7fff001fed80 = v22843;

    // 0x1428e6c2f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22730;

    // 0x1428e6c5f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t817;
    *(uint8_t*)0x7fff001fed76 = t818;
    *(uint8_t*)0x7fff001fed75 = t819;
    *(uint8_t*)0x7fff001fed74 = t820;
    *(uint8_t*)0x7fff001fed73 = t821;
    *(uint8_t*)0x7fff001fed72 = t822;
    *(uint8_t*)0x7fff001fed71 = t823;
    *(uint64_t*)0x7fff001fed70 = v22927;

    // 0x1428e6c6d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t824;
    *(uint8_t*)0x7fff001fecce = t825;
    *(uint8_t*)0x7fff001feccd = t826;
    *(uint8_t*)0x7fff001feccc = t827;
    *(uint8_t*)0x7fff001feccb = t828;
    *(uint8_t*)0x7fff001fecca = t829;
    *(uint8_t*)0x7fff001fecc9 = t830;
    *(uint64_t*)0x7fff001fecc8 = v22954;

    // 0x1428e6c77: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x5;
    *(uint8_t*)0x7fff001fedee = 0xd6;
    *(uint8_t*)0x7fff001feded = 0x88;
    *(uint8_t*)0x7fff001fedec = 0x3b;
    *(uint8_t*)0x7fff001fedeb = 0xd7;
    *(uint8_t*)0x7fff001fedea = 0xd6;
    *(uint8_t*)0x7fff001fede9 = 0x59;
    *(uint64_t*)0x7fff001fede8 = v22781;

    // 0x1428e6c90: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23005;

    // 0x1428e6cc6: mov ecx, r10d
    *(bytes<0>*)<sym> = t831;

    // 0x1428e6ce0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xe3;
    *(uint8_t*)0x7fff001fed8e = 0xc1;
    *(uint8_t*)0x7fff001fed8d = 0x90;
    *(uint8_t*)0x7fff001fed8c = 0x47;
    *(uint8_t*)0x7fff001fed8b = 0x70;
    *(uint8_t*)0x7fff001fed8a = 0xb6;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v23108;

    // 0x1428e6cea: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23126;

    // 0x1428e6d51: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22686;

    // 0x1428e6d55: mov ecx, r14d
    *(bytes<0>*)<sym> = t832;
```
