# Devirtualized pseudocode — chain driver_1403fee6b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fee6b` |
| seed | `0xd797db0bf51f2602` |
| insns_emulated | `4000` |
| expected_insns | `1545` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbaca876031bc28fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1401 |
| raw mem_writes | 6672 |
| stmts after lifting | 3431 |
| constant-only writes before fold | 1598 |
| constant-only writes after fold  | 1598 |
| byte-stores coalesced | 196 |
| stmts killed by DCE | 1126 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0xd4a5bcf87450c4aa
   rcx = 0xd27d5d85b149c97f
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef50
   rip = 0xbaca876031bc28fc
```

## CSE common sub-expressions

```
    t1 = (v3562 & v3475)
    t2 = (0x10 + v3373)
    t3 = (v3582 & v3475)
    t4 = (v3593 >> 0x28)
    t5 = zext<?>(v3612)
    t6 = zext<?>(v3626)
    t7 = (v3627 << 0x28)
    t8 = (v3642 | v3584)
    t9 = (v3656 - v3649)
   t10 = (v3696 - v3649)
   t11 = (v3698 - v3692)
   t12 = (v3692 + v3649)
   t13 = concat(0x0, 0x0, 0x0, 0x0, v3636, v3637, v3638, v3639)
   t14 = (v3750 - v3737)
   t15 = (v3766 - v3737)
   t16 = (v3768 - v3762)
   t17 = (v3762 + v3737)
   t18 = -(v3830)
   t19 = (v3832 & v3591)
   t20 = (v3847 - v3595)
   t21 = (v3807 >> 0x28)
   t22 = zext<?>(v3872)
   t23 = zext<?>(v3881)
   t24 = (v3849 & v3591)
   t25 = zext<?>(v3905)
   t26 = (v3906 << 0x28)
   t27 = (v3914 | v3890)
   t28 = (v3930 ^ v3928)
   t29 = (v3934 * v3928)
   t30 = (v3945 >> 0x3c)
   t31 = (v3954 >> 0x20)
   t32 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t33 = (v3963 ^ v3941)
   t34 = (v3970 * v3928)
   t35 = (v3983 ^ v3981)
   t36 = (v3985 * v3981)
   t37 = (v3996 >> 0x3c)
   t38 = (v4005 >> 0x20)
   t39 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t40 = (v4014 ^ v3992)
   t41 = (v4021 * v3981)
   t42 = (v3977 ^ v4028)
   t43 = (v4043 ^ v4041)
   t44 = (v4045 * v4041)
   t45 = (v4056 >> 0x3c)
   t46 = (v4065 >> 0x20)
   t47 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t48 = (v4081 ^ v4032)
   t49 = (v4074 ^ v4052)
   t50 = (v4090 * v4041)
   t51 = (v4097 ^ v4039)
   t52 = (v4121 ^ v4119)
   t53 = (v4123 * v4119)
   t54 = (v4134 >> 0x3c)
   t55 = (v4143 >> 0x20)
   t56 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t57 = (v4159 ^ v4101)
   t58 = (v4152 ^ v4130)
   t59 = (v4168 * v4119)
   t60 = (v4175 ^ v4039)
   t61 = concat(0x0, ((v4208 == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v4208 == 0) ? 0x1 : 0x0))
   t63 = (v4161 | v4083)
   t64 = concat(0x0, ((v4255 == 0) ? 0x1 : 0x0))
   t65 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t66 = (v4292 ^ v4279)
   t67 = (v4294 * v4279)
   t68 = (v4305 >> 0x3c)
   t69 = (v4314 >> 0x20)
   t70 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t71 = (v3932 ^ v4330)
   t72 = (v4332 * v4330)
   t73 = (v4343 >> 0x3c)
   t74 = (v4352 >> 0x20)
   t75 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t76 = (v4323 ^ v4301)
   t77 = (v4368 * v4279)
   t78 = (v4361 ^ v4339)
   t79 = (v4379 * v4330)
   t80 = (v4386 ^ v4375)
   t81 = (v4397 ^ v4390)
   t82 = (v4406 + v4399)
   t83 = (v4416 | v4418)
   t84 = (v4420 | v4257)
   t85 = (v3811 * v4427)
   t86 = (v4444 - v4434)
   t87 = (v4472 & v4474)
   t88 = (v4408 + v4483)
   t89 = (v4485 & v4474)
   t90 = (v4408 >> 0x28)
   t91 = zext<?>(v4509)
   t92 = (v4510 << 0x28)
   t93 = (v4518 | v4487)
   t94 = (v4599 * v4427)
   t95 = (v4607 + v4588)
   t96 = (v4613 - v4607)
   t97 = (v3752 * v4427)
   t98 = (v4652 - v4648)
   t99 = (v4648 + v4635)
  t100 = (v4685 * v4427)
  t101 = (v3649 + v4687)
  t102 = (v4699 - v4687)
  t103 = (v4726 - v4483)
  t104 = (v4730 * v4427)
  t105 = (v4742 - v4483)
  t106 = (v4744 - v4738)
  t107 = (v4738 + v4483)
  t108 = zext<?>(v4943)
  t109 = zext<?>(v5075)
  t110 = (v4933 * v5076)
  t111 = (v5011 * v5076)
  t112 = (v5038 * v5076)
  t113 = (v5065 * v5076)
  t114 = (v5111 - v5083)
  t115 = (v5083 + v4910)
  t116 = (v5129 - v5087)
  t117 = (v5087 + v4910)
  t118 = (v5147 - v5091)
  t119 = (v5091 + v5099)
  t120 = (v5099 + v5095)
  t121 = (v5103 - v5095)
  t122 = (v5223 ^ v5219)
  t123 = (v5225 * v5219)
  t124 = (v5236 >> 0x3c)
  t125 = (v5245 >> 0x20)
  t126 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
  t127 = (v5263 ^ v5261)
  t128 = (v5265 * v5261)
  t129 = (v5276 >> 0x3c)
  t130 = (v5285 >> 0x20)
  t131 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
  t132 = (v5254 ^ v5232)
  t133 = (v5301 * v5219)
  t134 = (v5294 ^ v5272)
  t135 = (v5312 * v5261)
  t136 = (v5319 ^ v5308)
  t137 = (v5330 + v5323)
  t138 = (v5342 ^ v5340)
  t139 = (v5344 * v5340)
  t140 = (v5355 >> 0x3c)
  t141 = (v5364 >> 0x20)
  t142 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
  t143 = (v5373 ^ v5351)
  t144 = (v5380 * v5340)
  t145 = (v5387 ^ v5308)
  t146 = (v5398 ^ v5391)
  t147 = (v5409 ^ v5407)
  t148 = (v5411 * v5407)
  t149 = (v5422 >> 0x3c)
  t150 = (v5431 >> 0x20)
  t151 = (v5433 >> (zext<64>(extract<7:0>(v5424)) & 0x3f))
  t152 = (v5440 ^ v5418)
  t153 = (v5447 * v5407)
  t154 = (v5454 ^ v5308)
  t155 = (v5465 ^ v5458)
  t156 = (v5467 | v5400)
  t157 = concat(0x0, ((v5486 == 1) ? 0x1 : 0x0))
  t158 = (v5221 ^ v5490)
  t159 = (v5492 * v5490)
  t160 = (v5503 >> 0x3c)
  t161 = (v5512 >> 0x20)
  t162 = (v5514 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
  t163 = (v5521 ^ v5499)
  t164 = (v5541 * v5490)
  t165 = (v5548 ^ v5308)
  t166 = concat(0x0, ((v5567 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v5588)
  t168 = (v5589 * v5332)
  t169 = (v5604 ^ v5602)
  t170 = (v5606 * v5602)
  t171 = (v5617 >> 0x3c)
  t172 = (v5626 >> 0x20)
  t173 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
  t174 = (v5635 ^ v5613)
  t175 = (v5642 * v5602)
  t176 = (v5649 ^ v4039)
  t177 = (v5693 - v5600)
  t178 = (v5706 + 0x1ad96)
  t179 = (v5653 - v5726)
  t180 = (v5784 + v5734)
  t181 = (v5855 - v5847)
  t182 = (v5865 + v5857)
  t183 = (v6269 - v6276)
  t184 = (v6328 + v6278)
  t185 = (v6508 - v6500)
  t186 = (v6677 - v5847)
  t187 = (v6716 + v6708)
  t188 = (v6500 + v3347)
  t189 = (v6742 + v6734)
  t190 = (v6768 - v6775)
  t191 = (v6785 + v6777)
  t192 = (v6801 - v6775)
  t193 = (v7184 - v7186)
  t194 = (v7208 - v7210)
  t195 = concat(extract<63:8>(v7200), 0x0)
  t196 = concat(0x0, (((v4208 == 0) ? 0x1 : 0x0) | 0x1))
  t197 = concat(0x0, (((v4255 == 0) ? 0x1 : 0x0) | (((v4208 == 0) ? 0x1 : 0x0) | 0x1)))
  t198 = concat(extract<63:8>(v7200), 0x1)
  t199 = zext<?>(v7309)
  t200 = zext<?>(v7314)
  t201 = (v7329 * v7322)
  t202 = (v7331 + v7210)
  t203 = (v7354 - v7356)
  t204 = (v7358 * v7322)
  t205 = (v7366 + v7356)
  t206 = (v7389 + 0x8)
  t207 = (v7391 & v7399)
  t208 = zext<?>(v7418)
  t209 = (v7419 << 0x28)
  t210 = (v7427 | v7401)
  t211 = (v7434 - v7441)
  t212 = (v7467 - v7459)
  t213 = (v7718 - v7726)
  t214 = (v7736 + v7728)
  t215 = (v7726 + v7617)
  t216 = (v7754 + v7746)
  t217 = (v7789 - v7787)
  t218 = (v7799 + v7791)
  t219 = (v7617 + v7787)
  t220 = (v7821 + v7813)
  t221 = (v7956 + v6756)
  t222 = zext<?>(v8019)
  t223 = zext<?>(v8134)
  t224 = zext<?>(v8211)
  t225 = zext<?>(v8326)
  t226 = zext<?>(v8555)
  t227 = zext<?>(v8594)
  t228 = zext<?>(v8633)
  t229 = zext<?>(v8710)
  t230 = zext<?>(v8825)
  t231 = zext<?>(v8902)
  t232 = (v9038 + v9036)
  t233 = (v9059 + v9036)
  t234 = (v9040 + 0x140003dc3)
  t235 = (v9088 + v9080)
  t236 = concat(0x0, (((~(v9164) & ~(v9168)) == 1) ? 0x1 : 0x0))
  t237 = (v9172 ^ v9137)
  t238 = (v9174 + v9185)
  t239 = (v9201 + v9193)
  t240 = (v9213 ^ v9211)
  t241 = (v9215 * v9211)
  t242 = (v9226 >> 0x3c)
  t243 = (v9235 >> 0x20)
  t244 = (v9237 >> (zext<64>(extract<7:0>(v9228)) & 0x3f))
  t245 = (v9244 ^ v9222)
  t246 = (v9260 ^ v9258)
  t247 = (v9262 * v9258)
  t248 = (v9273 >> 0x3c)
  t249 = (v9282 >> 0x20)
  t250 = (v9284 >> (zext<64>(extract<7:0>(v9275)) & 0x3f))
  t251 = (v9251 * v9211)
  t252 = (v9291 ^ v9269)
  t253 = (v9302 * v9258)
  t254 = (v9298 ^ v9309)
  t255 = (v9322 ^ v9320)
  t256 = (v9324 * v9320)
  t257 = (v9335 >> 0x3c)
  t258 = (v9344 >> 0x20)
  t259 = (v9346 >> (zext<64>(extract<7:0>(v9337)) & 0x3f))
  t260 = (v9360 + v9313)
  t261 = (v9353 ^ v9331)
  t262 = (v9370 * v9320)
  t263 = (v9377 ^ v9309)
  t264 = (v9388 ^ v9381)
  t265 = (v9399 ^ v9397)
  t266 = (v9412 * v9397)
  t267 = (v9423 >> 0x3c)
  t268 = (v9432 >> 0x20)
  t269 = (v9434 >> (zext<64>(extract<7:0>(v9425)) & 0x3f))
  t270 = (v9441 ^ v9419)
  t271 = (v9448 * v9397)
  t272 = (v9455 ^ v9309)
  t273 = (v9466 ^ v9459)
  t274 = (v9203 * v9170)
  t275 = (v9468 | v9390)
  t276 = concat(0x0, ((v9491 == 1) ? 0x1 : 0x0))
  t277 = (v9497 ^ v9495)
  t278 = (v9499 * v9495)
  t279 = (v9510 >> 0x3c)
  t280 = (v9519 >> 0x20)
  t281 = (v9521 >> (zext<64>(extract<7:0>(v9512)) & 0x3f))
  t282 = (v9528 ^ v9506)
  t283 = (v9535 * v9495)
  t284 = (v9542 ^ v9309)
  t285 = concat(0x0, ((v9568 == 1) ? 0x1 : 0x0))
  t286 = (v9691 ^ v9137)
  t287 = (v9693 + v9185)
  t288 = (v9708 + v9700)
  t289 = (v9710 * v9170)
  t290 = (v9733 ^ v9137)
  t291 = (v9735 + v9185)
  t292 = (v9750 + v9742)
  t293 = (v9752 * v9170)
  t294 = (v9775 ^ v9137)
  t295 = (v9788 + v9777)
  t296 = (v9804 ^ v9137)
  t297 = (v9813 + v9806)
  t298 = (v9823 - v9676)
  t299 = (v9825 * v9170)
  t300 = (v9848 ^ v9137)
  t301 = (v9870 + v9850)
  t302 = (v9886 + v9878)
  t303 = (v9888 * v9170)
  t304 = zext<?>(v9911)
  t305 = (v9912 * v9362)
  t306 = (v9923 ^ v9137)
  t307 = (v9934 ^ v9137)
  t308 = (v9936 - v9927)
  t309 = (v9951 + v9943)
  t310 = (v9927 + v9786)
  t311 = (v9953 * v9170)
  t312 = (v9961 + v9969)
  t313 = (v9981 ^ v9137)
  t314 = (v9990 ^ v9137)
  t315 = (v9992 - v9983)
  t316 = (v10018 + v10010)
  t317 = (v9983 + v9609)
  t318 = (v10036 + v10028)
  t319 = (v10020 * v9170)
  t320 = (v10038 + v10046)
  t321 = (v10075 ^ v10071)
  t322 = (v10077 * v10071)
  t323 = (v10088 >> 0x3c)
  t324 = (v10097 >> 0x20)
  t325 = (v10099 >> (zext<64>(extract<7:0>(v10090)) & 0x3f))
  t326 = (v10106 ^ v10084)
  t327 = (v10120 ^ v10122)
  t328 = (v10124 * v10122)
  t329 = (v10135 >> 0x3c)
  t330 = (v10144 >> 0x20)
  t331 = (v10146 >> (zext<64>(extract<7:0>(v10137)) & 0x3f))
  t332 = (v10113 * v10071)
  t333 = (v10153 ^ v10131)
  t334 = (v10164 * v10122)
  t335 = (v10171 ^ v10160)
  t336 = (v10182 ^ v10184)
  t337 = (v10186 * v10184)
  t338 = (v10197 >> 0x3c)
  t339 = (v10206 >> 0x20)
  t340 = (v10208 >> (zext<64>(extract<7:0>(v10199)) & 0x3f))
  t341 = (v10222 ^ v10175)
  t342 = (v10215 ^ v10193)
  t343 = (v10231 * v10184)
  t344 = (v10238 ^ v10160)
  t345 = (v10249 ^ v10242)
  t346 = (v10251 | v10224)
  t347 = (v10265 ^ v10267)
  t348 = (v10269 * v10267)
  t349 = (v10280 >> 0x3c)
  t350 = (v10289 >> 0x20)
  t351 = (v10291 >> (zext<64>(extract<7:0>(v10282)) & 0x3f))
  t352 = (v10298 ^ v10276)
  t353 = (v10305 * v10267)
  t354 = (v10312 ^ v10160)
  t355 = (v10323 ^ v10316)
  t356 = (v10332 + v9919)
  t357 = zext<?>(v10342)
  t358 = zext<?>(v10347)
  t359 = (v10355 - v9919)
  t360 = (v10357 + 0x10c77)
  t361 = (v10365 * v10348)
  t362 = (v10325 | v10258)
  t363 = concat(0x0, ((v10389 == 1) ? 0x1 : 0x0))
  t364 = (v10073 ^ v10393)
  t365 = (v10395 * v10393)
  t366 = (v10406 >> 0x3c)
  t367 = (v10415 >> 0x20)
  t368 = (v10417 >> (zext<64>(extract<7:0>(v10408)) & 0x3f))
  t369 = zext<?>(v10431)
  t370 = (v10424 ^ v10402)
  t371 = (v10439 * v10393)
  t372 = (v10446 ^ v10160)
  t373 = (v10450 - v9919)
  t374 = (v10457 - v10373)
  t375 = (v10473 + v10465)
  t376 = (v10373 + v10334)
  t377 = (v10491 + v10483)
  t378 = (v10475 * v10432)
  t379 = (v10493 + v10501)
  t380 = (v10517 & v10513)
  t381 = (v10519 + v10519)
  t382 = (v10513 + v10515)
  t383 = (v10534 - v10526)
  t384 = (v10554 & v10552)
  t385 = (v10542 & v10552)
  t386 = (v10544 & v10552)
  t387 = (v10348 | v10432)
  t388 = (v10584 >> 0x27)
  t389 = (v10593 >> 0x26)
  t390 = zext<?>(v10602)
  t391 = concat(0x0, (((~(v10619) & ~(v10623)) == 1) ? 0x1 : 0x0))
  t392 = zext<?>(v10627)
  t393 = zext<?>(v10643)
  t394 = zext<?>(v10667)
  t395 = zext<?>(v10676)
  t396 = (v10677 << 0x27)
  t397 = (v10570 - v10692)
  t398 = (v10694 + v10685)
  t399 = (v10702 * v10577)
  t400 = (v10721 + v10692)
  t401 = (v10746 - v10744)
  t402 = (v10748 * v10577)
  t403 = (v10756 + v10744)
  t404 = (v10781 * v10577)
  t405 = zext<?>(v10812)
  t406 = (v10813 - v10815)
  t407 = (v10817 * v10577)
  t408 = (v10825 + v10815)
  t409 = zext<?>(v10848)
  t410 = (v10849 - v10851)
  t411 = (v10853 * v10577)
  t412 = (v10861 + v10851)
  t413 = (v10884 ^ v10886)
  t414 = (v10888 - v10515)
  t415 = (v10903 + v10895)
  t416 = (v10905 * v10577)
  t417 = (v10913 + v10515)
  t418 = zext<?>(v10936)
  t419 = concat(extract<63:8>(v10937), ~(extract<7:0>(v10886)))
  t420 = concat(extract<63:8>(v10937), (~(extract<7:0>(v10886)) | ((v9143 == 1) ? 0x1 : 0x0)))
  t421 = zext<?>(v10949)
  t422 = zext<?>(v10952)
  t423 = (v10953 | v10432)
  t424 = (v10960 * v10967)
  t425 = (v10969 + v9609)
  t426 = (v10981 + v10973)
  t427 = (v10983 + v10505)
  t428 = (v11153 * v11151)
  t429 = (v11159 >> 0x20)
  t430 = (v11168 >> 0x3c)
  t431 = (v11161 >> (zext<64>(extract<7:0>(v11170)) & 0x3f))
  t432 = (v11177 ^ v11155)
  t433 = (v11184 * v11151)
  t434 = (v11191 ^ v11149)
  t435 = (v11202 * v11195)
  t436 = (v11208 ^ v11149)
  t437 = (v11210 ^ v11204)
  t438 = (v11224 * v11195)
  t439 = (v11230 ^ v11226)
  t440 = (v11239 * v11195)
  t441 = (v11245 - v11241)
  t442 = extract<63:56>(v2048)
  t443 = extract<55:48>(v2048)
  t444 = extract<47:40>(v2048)
  t445 = extract<39:32>(v2048)
  t446 = extract<31:24>(v2048)
  t447 = extract<23:16>(v2048)
  t448 = extract<15:8>(v2048)
  t449 = extract<63:56>(v2050)
  t450 = extract<55:48>(v2050)
  t451 = extract<47:40>(v2050)
  t452 = extract<39:32>(v2050)
  t453 = extract<31:24>(v2050)
  t454 = extract<23:16>(v2050)
  t455 = extract<15:8>(v2050)
  t456 = extract<63:56>(v2054)
  t457 = extract<55:48>(v2054)
  t458 = extract<47:40>(v2054)
  t459 = extract<39:32>(v2054)
  t460 = extract<31:24>(v2054)
  t461 = extract<23:16>(v2054)
  t462 = extract<15:8>(v2054)
  t463 = extract<63:56>(v2058)
  t464 = extract<55:48>(v2058)
  t465 = extract<47:40>(v2058)
  t466 = extract<39:32>(v2058)
  t467 = extract<31:24>(v2058)
  t468 = extract<23:16>(v2058)
  t469 = extract<15:8>(v2058)
  t470 = extract<63:56>(v2056)
  t471 = extract<55:48>(v2056)
  t472 = extract<47:40>(v2056)
  t473 = extract<39:32>(v2056)
  t474 = extract<31:24>(v2056)
  t475 = extract<23:16>(v2056)
  t476 = extract<15:8>(v2056)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2053)
  t485 = extract<55:48>(v2053)
  t486 = extract<47:40>(v2053)
  t487 = extract<39:32>(v2053)
  t488 = extract<31:24>(v2053)
  t489 = extract<23:16>(v2053)
  t490 = extract<15:8>(v2053)
  t491 = extract<63:56>(v2055)
  t492 = extract<55:48>(v2055)
  t493 = extract<47:40>(v2055)
  t494 = extract<39:32>(v2055)
  t495 = extract<31:24>(v2055)
  t496 = extract<23:16>(v2055)
  t497 = extract<15:8>(v2055)
  t498 = extract<63:56>(v2057)
  t499 = extract<55:48>(v2057)
  t500 = extract<47:40>(v2057)
  t501 = extract<39:32>(v2057)
  t502 = extract<31:24>(v2057)
  t503 = extract<23:16>(v2057)
  t504 = extract<15:8>(v2057)
  t505 = extract<63:56>(v2403)
  t506 = extract<55:48>(v2403)
  t507 = extract<47:40>(v2403)
  t508 = extract<39:32>(v2403)
  t509 = extract<31:24>(v2403)
  t510 = extract<23:16>(v2403)
  t511 = extract<15:8>(v2403)
  t512 = extract<63:56>(v2059)
  t513 = extract<55:48>(v2059)
  t514 = extract<47:40>(v2059)
  t515 = extract<39:32>(v2059)
  t516 = extract<31:24>(v2059)
  t517 = extract<23:16>(v2059)
  t518 = extract<15:8>(v2059)
  t519 = extract<63:56>(v2049)
  t520 = extract<55:48>(v2049)
  t521 = extract<47:40>(v2049)
  t522 = extract<39:32>(v2049)
  t523 = extract<31:24>(v2049)
  t524 = extract<23:16>(v2049)
  t525 = extract<15:8>(v2049)
  t526 = extract<63:56>(v3360)
  t527 = extract<55:48>(v3360)
  t528 = extract<47:40>(v3360)
  t529 = extract<39:32>(v3360)
  t530 = extract<31:24>(v3360)
  t531 = extract<23:16>(v3360)
  t532 = extract<15:8>(v3360)
  t533 = extract<63:56>(v3401)
  t534 = extract<55:48>(v3401)
  t535 = extract<47:40>(v3401)
  t536 = extract<39:32>(v3401)
  t537 = extract<31:24>(v3401)
  t538 = extract<23:16>(v3401)
  t539 = extract<15:8>(v3401)
  t540 = extract<63:56>(v3414)
  t541 = extract<55:48>(v3414)
  t542 = extract<47:40>(v3414)
  t543 = extract<39:32>(v3414)
  t544 = extract<31:24>(v3414)
  t545 = extract<23:16>(v3414)
  t546 = extract<15:8>(v3414)
  t547 = extract<63:56>(v3427)
  t548 = extract<55:48>(v3427)
  t549 = extract<47:40>(v3427)
  t550 = extract<39:32>(v3427)
  t551 = extract<31:24>(v3427)
  t552 = extract<23:16>(v3427)
  t553 = extract<15:8>(v3427)
  t554 = extract<31:0>(v3414)
  t555 = extract<63:56>(v3564)
  t556 = extract<55:48>(v3564)
  t557 = extract<47:40>(v3564)
  t558 = extract<39:32>(v3564)
  t559 = extract<31:24>(v3564)
  t560 = extract<23:16>(v3564)
  t561 = extract<15:8>(v3564)
  t562 = (v3584 - v3564)
  t563 = extract<31:0>(v3597)
  t564 = extract<63:56>(v3597)
  t565 = extract<55:48>(v3597)
  t566 = extract<47:40>(v3597)
  t567 = extract<39:32>(v3597)
  t568 = extract<31:24>(v3597)
  t569 = extract<23:16>(v3597)
  t570 = extract<15:8>(v3597)
  t571 = (v3612 + zext<?>(v3606))
  t572 = extract<31:0>(v3401)
  t573 = extract<63:56>(v3658)
  t574 = extract<55:48>(v3658)
  t575 = extract<47:40>(v3658)
  t576 = extract<39:32>(v3658)
  t577 = extract<31:24>(v3658)
  t578 = extract<23:16>(v3658)
  t579 = extract<15:8>(v3658)
  t580 = extract<63:56>(v3698)
  t581 = extract<55:48>(v3698)
  t582 = extract<47:40>(v3698)
  t583 = extract<39:32>(v3698)
  t584 = extract<31:24>(v3698)
  t585 = extract<23:16>(v3698)
  t586 = extract<15:8>(v3698)
  t587 = extract<63:56>(v3768)
  t588 = extract<55:48>(v3768)
  t589 = extract<47:40>(v3768)
  t590 = extract<39:32>(v3768)
  t591 = extract<31:24>(v3768)
  t592 = extract<23:16>(v3768)
  t593 = extract<15:8>(v3768)
  t594 = extract<63:56>(v3595)
  t595 = extract<55:48>(v3595)
  t596 = extract<47:40>(v3595)
  t597 = extract<39:32>(v3595)
  t598 = extract<31:24>(v3595)
  t599 = extract<23:16>(v3595)
  t600 = extract<15:8>(v3595)
  t601 = (v3840 - 0x1)
  t602 = ((extract<31:0>(v3857) + 0xffffffff) + zext<?>(v3866))
  t603 = (v3872 - extract<31:0>(v3597))
  t604 = (v3890 - v3840)
  t605 = (v3881 + zext<?>(v3899))
  t606 = extract<63:56>(v4039)
  t607 = extract<55:48>(v4039)
  t608 = extract<47:40>(v4039)
  t609 = extract<39:32>(v4039)
  t610 = extract<31:24>(v4039)
  t611 = extract<23:16>(v4039)
  t612 = extract<15:8>(v4039)
  t613 = (v4179 - v4186)
  t614 = extract<31:0>(v4270)
  t615 = extract<63:56>(v3932)
  t616 = extract<55:48>(v3932)
  t617 = extract<47:40>(v3932)
  t618 = extract<39:32>(v3932)
  t619 = extract<31:24>(v3932)
  t620 = extract<23:16>(v3932)
  t621 = extract<15:8>(v3932)
  t622 = (v4487 - v4476)
  t623 = ((extract<31:0>(v4494) + extract<31:0>(v3597)) + zext<?>(v4503))
  t624 = extract<63:56>(v4525)
  t625 = extract<55:48>(v4525)
  t626 = extract<47:40>(v4525)
  t627 = extract<39:32>(v4525)
  t628 = extract<31:24>(v4525)
  t629 = extract<23:16>(v4525)
  t630 = extract<15:8>(v4525)
  t631 = (extract<31:0>(v4941) & extract<31:0>(v4270))
  t632 = extract<63:56>(v4944)
  t633 = extract<55:48>(v4944)
  t634 = extract<47:40>(v4944)
  t635 = extract<39:32>(v4944)
  t636 = extract<31:24>(v4943)
  t637 = extract<23:16>(v4943)
  t638 = extract<15:8>(v4943)
  t639 = (v4943 | 0x1)
  t640 = extract<63:56>(v5165)
  t641 = extract<55:48>(v5165)
  t642 = extract<47:40>(v5165)
  t643 = extract<39:32>(v5165)
  t644 = extract<31:24>(v5165)
  t645 = extract<23:16>(v5165)
  t646 = extract<15:8>(v5165)
  t647 = extract<63:56>(v5204)
  t648 = extract<55:48>(v5204)
  t649 = extract<47:40>(v5204)
  t650 = extract<39:32>(v5204)
  t651 = extract<31:24>(v5204)
  t652 = extract<23:16>(v5204)
  t653 = extract<15:8>(v5204)
  t654 = (v5552 - v5559)
  t655 = (extract<31:0>(v5586) & extract<31:0>(v5488))
  t656 = extract<63:56>(v5653)
  t657 = extract<55:48>(v5653)
  t658 = extract<47:40>(v5653)
  t659 = extract<39:32>(v5653)
  t660 = extract<31:24>(v5653)
  t661 = extract<23:16>(v5653)
  t662 = extract<15:8>(v5653)
  t663 = extract<63:56>(v5600)
  t664 = extract<55:48>(v5600)
  t665 = extract<47:40>(v5600)
  t666 = extract<39:32>(v5600)
  t667 = extract<31:24>(v5600)
  t668 = extract<23:16>(v5600)
  t669 = extract<15:8>(v5600)
  t670 = extract<63:56>(v6756)
  t671 = extract<55:48>(v6756)
  t672 = extract<47:40>(v6756)
  t673 = extract<39:32>(v6756)
  t674 = extract<31:24>(v6756)
  t675 = extract<23:16>(v6756)
  t676 = extract<15:8>(v6756)
  t677 = extract<63:56>(v6924)
  t678 = extract<55:48>(v6924)
  t679 = extract<47:40>(v6924)
  t680 = extract<39:32>(v6924)
  t681 = extract<31:24>(v6924)
  t682 = extract<23:16>(v6924)
  t683 = extract<15:8>(v6924)
  t684 = extract<63:56>(v7200)
  t685 = extract<55:48>(v7200)
  t686 = extract<47:40>(v7200)
  t687 = extract<39:32>(v7200)
  t688 = extract<31:24>(v7200)
  t689 = extract<23:16>(v7200)
  t690 = extract<15:8>(v7200)
  t691 = (((v4255 == 0) ? 0x1 : 0x0) | (((v4208 == 0) ? 0x1 : 0x0) | 0x1))
  t692 = zext<?>(v7308)
  t693 = (0x1 & v7309)
  t694 = extract<63:56>(v7335)
  t695 = extract<55:48>(v7335)
  t696 = extract<47:40>(v7335)
  t697 = extract<39:32>(v7335)
  t698 = extract<31:24>(v7335)
  t699 = extract<23:16>(v7335)
  t700 = extract<15:8>(v7335)
  t701 = extract<63:56>(v7370)
  t702 = extract<55:48>(v7370)
  t703 = extract<47:40>(v7370)
  t704 = extract<39:32>(v7370)
  t705 = extract<31:24>(v7370)
  t706 = extract<23:16>(v7370)
  t707 = extract<15:8>(v7370)
  t708 = (v7401 - v3564)
  t709 = (extract<31:0>(v7416) + zext<?>(v7410))
  t710 = extract<63:56>(v7573)
  t711 = extract<55:48>(v7573)
  t712 = extract<47:40>(v7573)
  t713 = extract<39:32>(v7573)
  t714 = extract<31:24>(v7573)
  t715 = extract<23:16>(v7573)
  t716 = extract<15:8>(v7573)
  t717 = extract<63:56>(v7768)
  t718 = extract<55:48>(v7768)
  t719 = extract<47:40>(v7768)
  t720 = extract<39:32>(v7768)
  t721 = extract<31:24>(v7768)
  t722 = extract<23:16>(v7768)
  t723 = extract<15:8>(v7768)
  t724 = extract<63:56>(v7831)
  t725 = extract<55:48>(v7831)
  t726 = extract<47:40>(v7831)
  t727 = extract<39:32>(v7831)
  t728 = extract<31:24>(v7831)
  t729 = extract<23:16>(v7831)
  t730 = extract<15:8>(v7831)
  t731 = concat(v7247, v7248, v7249, v7250, v7251, v7252, v7253, v7254, v7236, v7237, v7238, v7239, v7240, v7241, v7242, v7243)
  t732 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t733 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t734 = concat(v7258, v7259, v7260, v7261, v7262, v7263, v7264, v7265, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t735 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t736 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7269, v7270, v7271, v7272, v7273, v7274, v7275, v7276)
  t737 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t738 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t739 = concat(v7379, v7380, v7381, v7382, v7383, v7384, v7385, v7386, v7344, v7345, v7346, v7347, v7348, v7349, v7350, v7351)
  t740 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7582, v7583, v7584, v7585, v7586, v7587, v7588, v7589)
  t741 = extract<63:56>(v9040)
  t742 = extract<55:48>(v9040)
  t743 = extract<47:40>(v9040)
  t744 = extract<39:32>(v9040)
  t745 = extract<31:24>(v9040)
  t746 = extract<23:16>(v9040)
  t747 = extract<15:8>(v9040)
  t748 = extract<63:56>(v9061)
  t749 = extract<55:48>(v9061)
  t750 = extract<47:40>(v9061)
  t751 = extract<39:32>(v9061)
  t752 = extract<31:24>(v9061)
  t753 = extract<23:16>(v9061)
  t754 = extract<15:8>(v9061)
  t755 = extract<63:56>(v7982)
  t756 = extract<55:48>(v7982)
  t757 = extract<47:40>(v7982)
  t758 = extract<39:32>(v7982)
  t759 = extract<31:24>(v7982)
  t760 = extract<23:16>(v7982)
  t761 = extract<15:8>(v7982)
  t762 = (v9137 - v9139)
  t763 = ((v9143 == 1) ? 0x1 : 0x0)
  t764 = (v9137 - v9153)
  t765 = extract<63:56>(v9135)
  t766 = extract<55:48>(v9135)
  t767 = extract<47:40>(v9135)
  t768 = extract<39:32>(v9135)
  t769 = extract<31:24>(v9135)
  t770 = extract<23:16>(v9135)
  t771 = extract<15:8>(v9135)
  t772 = (v9546 - v9553)
  t773 = extract<63:56>(v9570)
  t774 = extract<55:48>(v9570)
  t775 = extract<47:40>(v9570)
  t776 = extract<39:32>(v9570)
  t777 = extract<31:24>(v9570)
  t778 = extract<23:16>(v9570)
  t779 = extract<15:8>(v9570)
  t780 = extract<63:56>(v9583)
  t781 = extract<55:48>(v9583)
  t782 = extract<47:40>(v9583)
  t783 = extract<39:32>(v9583)
  t784 = extract<31:24>(v9583)
  t785 = extract<23:16>(v9583)
  t786 = extract<15:8>(v9583)
  t787 = extract<63:56>(v9596)
  t788 = extract<55:48>(v9596)
  t789 = extract<47:40>(v9596)
  t790 = extract<39:32>(v9596)
  t791 = extract<31:24>(v9596)
  t792 = extract<23:16>(v9596)
  t793 = extract<15:8>(v9596)
  t794 = extract<63:56>(v9611)
  t795 = extract<55:48>(v9611)
  t796 = extract<47:40>(v9611)
  t797 = extract<39:32>(v9611)
  t798 = extract<31:24>(v9611)
  t799 = extract<23:16>(v9611)
  t800 = extract<15:8>(v9611)
  t801 = extract<63:56>(v9637)
  t802 = extract<55:48>(v9637)
  t803 = extract<47:40>(v9637)
  t804 = extract<39:32>(v9637)
  t805 = extract<31:24>(v9637)
  t806 = extract<23:16>(v9637)
  t807 = extract<15:8>(v9637)
  t808 = extract<63:56>(v9650)
  t809 = extract<55:48>(v9650)
  t810 = extract<47:40>(v9650)
  t811 = extract<39:32>(v9650)
  t812 = extract<31:24>(v9650)
  t813 = extract<23:16>(v9650)
  t814 = extract<15:8>(v9650)
  t815 = extract<63:56>(v9663)
  t816 = extract<55:48>(v9663)
  t817 = extract<47:40>(v9663)
  t818 = extract<39:32>(v9663)
  t819 = extract<31:24>(v9663)
  t820 = extract<23:16>(v9663)
  t821 = extract<15:8>(v9663)
  t822 = extract<63:56>(v9815)
  t823 = extract<55:48>(v9815)
  t824 = extract<47:40>(v9815)
  t825 = extract<39:32>(v9815)
  t826 = extract<31:24>(v9815)
  t827 = extract<23:16>(v9815)
  t828 = extract<15:8>(v9815)
  t829 = extract<63:56>(v9796)
  t830 = extract<55:48>(v9796)
  t831 = extract<47:40>(v9796)
  t832 = extract<39:32>(v9796)
  t833 = extract<31:24>(v9796)
  t834 = extract<23:16>(v9796)
  t835 = extract<15:8>(v9796)
  t836 = (extract<31:0>(v9689) & extract<31:0>(v9493))
  t837 = extract<63:56>(v9137)
  t838 = extract<55:48>(v9137)
  t839 = extract<47:40>(v9137)
  t840 = extract<39:32>(v9137)
  t841 = extract<31:24>(v9137)
  t842 = extract<23:16>(v9137)
  t843 = extract<15:8>(v9137)
  t844 = extract<63:56>(v10052)
  t845 = extract<55:48>(v10052)
  t846 = extract<47:40>(v10052)
  t847 = extract<39:32>(v10052)
  t848 = extract<31:24>(v10052)
  t849 = extract<23:16>(v10052)
  t850 = extract<15:8>(v10052)
  t851 = extract<31:0>(v9925)
  t852 = (v10342 & extract<31:0>(v10345))
  t853 = (extract<31:0>(v10391) & extract<31:0>(v10345))
  t854 = (extract<31:0>(v10595) & 0x1a52d4c)
  t855 = (v10570 - v10563)
  t856 = (extract<31:0>(v10625) | v10602)
  t857 = (v10563 - v10556)
  t858 = (extract<31:0>(v10586) + zext<?>(v10637))
  t859 = extract<63:56>(v10654)
  t860 = extract<55:48>(v10654)
  t861 = extract<47:40>(v10654)
  t862 = extract<39:32>(v10654)
  t863 = extract<31:24>(v10654)
  t864 = extract<23:16>(v10654)
  t865 = extract<15:8>(v10654)
  t866 = (v10643 - v10627)
  t867 = (v10667 + 0xd296a6)
  t868 = extract<63:56>(v10505)
  t869 = extract<55:48>(v10505)
  t870 = extract<47:40>(v10505)
  t871 = extract<39:32>(v10505)
  t872 = extract<31:24>(v10505)
  t873 = extract<23:16>(v10505)
  t874 = extract<15:8>(v10505)
  t875 = extract<63:56>(v10725)
  t876 = extract<55:48>(v10725)
  t877 = extract<47:40>(v10725)
  t878 = extract<39:32>(v10725)
  t879 = extract<31:24>(v10725)
  t880 = extract<23:16>(v10725)
  t881 = extract<15:8>(v10725)
  t882 = extract<63:56>(v10760)
  t883 = extract<55:48>(v10760)
  t884 = extract<47:40>(v10760)
  t885 = extract<39:32>(v10760)
  t886 = extract<31:24>(v10760)
  t887 = extract<23:16>(v10760)
  t888 = extract<15:8>(v10760)
  t889 = extract<63:56>(v10793)
  t890 = extract<55:48>(v10793)
  t891 = extract<47:40>(v10793)
  t892 = extract<39:32>(v10793)
  t893 = extract<31:24>(v10793)
  t894 = extract<23:16>(v10793)
  t895 = extract<15:8>(v10793)
  t896 = extract<31:0>(v10692)
  t897 = extract<63:56>(v10829)
  t898 = extract<55:48>(v10829)
  t899 = extract<47:40>(v10829)
  t900 = extract<39:32>(v10829)
  t901 = extract<31:24>(v10829)
  t902 = extract<23:16>(v10829)
  t903 = extract<15:8>(v10829)
  t904 = extract<31:0>(v9583)
  t905 = extract<63:56>(v10865)
  t906 = extract<55:48>(v10865)
  t907 = extract<47:40>(v10865)
  t908 = extract<39:32>(v10865)
  t909 = extract<31:24>(v10865)
  t910 = extract<23:16>(v10865)
  t911 = extract<15:8>(v10865)
  t912 = extract<63:56>(v10917)
  t913 = extract<55:48>(v10917)
  t914 = extract<47:40>(v10917)
  t915 = extract<39:32>(v10917)
  t916 = extract<31:24>(v10917)
  t917 = extract<23:16>(v10917)
  t918 = extract<15:8>(v10917)
  t919 = extract<31:0>(v10886)
  t920 = (~(extract<7:0>(v10886)) | ((v9143 == 1) ? 0x1 : 0x0))
  t921 = zext<?>(v10948)
  t922 = (v10949 & 0x1)
  t923 = extract<63:56>(v11045)
  t924 = extract<55:48>(v11045)
  t925 = extract<47:40>(v11045)
  t926 = extract<39:32>(v11045)
  t927 = extract<31:24>(v11045)
  t928 = extract<23:16>(v11045)
  t929 = extract<15:8>(v11045)
  t930 = extract<63:56>(v11077)
  t931 = extract<55:48>(v11077)
  t932 = extract<47:40>(v11077)
  t933 = extract<39:32>(v11077)
  t934 = extract<31:24>(v11077)
  t935 = extract<23:16>(v11077)
  t936 = extract<15:8>(v11077)
  t937 = extract<63:56>(v11075)
  t938 = extract<55:48>(v11075)
  t939 = extract<47:40>(v11075)
  t940 = extract<39:32>(v11075)
  t941 = extract<31:24>(v11075)
  t942 = extract<23:16>(v11075)
  t943 = extract<15:8>(v11075)
  t944 = extract<7:0>(v11241)
  t945 = (0x2 * extract<7:0>(v11241))
  t946 = (0x3 * extract<7:0>(v11241))
  t947 = (0x4 * extract<7:0>(v11241))
  t948 = (0x5 * extract<7:0>(v11241))
  t949 = (0x6 * extract<7:0>(v11241))
  t950 = (0x7 * extract<7:0>(v11241))
  t951 = (0x8 * extract<7:0>(v11241))
  t952 = (0x9 * extract<7:0>(v11241))
  t953 = (0xa * extract<7:0>(v11241))
  t954 = (0xb * extract<7:0>(v11241))
  t955 = (0xc * extract<7:0>(v11241))
  t956 = (0xd * extract<7:0>(v11241))
  t957 = (0xe * extract<7:0>(v11241))
  t958 = (0xf * extract<7:0>(v11241))
  t959 = (0x10 * extract<7:0>(v11241))
  t960 = (0x11 * extract<7:0>(v11241))
  t961 = (0x12 * extract<7:0>(v11241))
  t962 = (0x13 * extract<7:0>(v11241))
  t963 = (0x14 * extract<7:0>(v11241))
  t964 = (0x15 * extract<7:0>(v11241))
  t965 = (0x16 * extract<7:0>(v11241))
  t966 = (0x17 * extract<7:0>(v11241))
  t967 = (0x18 * extract<7:0>(v11241))
  t968 = (0x19 * extract<7:0>(v11241))
  t969 = (0x1a * extract<7:0>(v11241))
  t970 = (0x1b * extract<7:0>(v11241))
  t971 = (0x1c * extract<7:0>(v11241))
  t972 = (0x1d * extract<7:0>(v11241))
  t973 = (0x1e * extract<7:0>(v11241))
  t974 = (0x1f * extract<7:0>(v11241))
  t975 = (0x20 * extract<7:0>(v11241))
  t976 = (0x21 * extract<7:0>(v11241))
  t977 = (0x22 * extract<7:0>(v11241))
  t978 = (0x23 * extract<7:0>(v11241))
  t979 = (0x24 * extract<7:0>(v11241))
  t980 = (0x25 * extract<7:0>(v11241))
  t981 = (0x26 * extract<7:0>(v11241))
  t982 = (0x27 * extract<7:0>(v11241))
  t983 = (0x28 * extract<7:0>(v11241))
  t984 = (0x29 * extract<7:0>(v11241))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413b2db0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401a7b03: mov rbp, rsp
    rbp = v2783;

    // 0x1401a7b0d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1401a7b1f: mov r13, rcx
    r13 = v2805;

    // 0x1401a7b29: mov r11, r12
    r11 = v2673;

    // 0x1401a7b2c: mov rdi, rcx
    rdi = v2805;

    // 0x1401a7b3c: mov r12, rdi
    r12 = v2824;

    // 0x1401a7b54: mov r9, rcx
    r9 = v2805;

    // 0x1401a7b57: mov rax, rcx
    rax = v2805;

    // 0x1401a7b5a: xor r9, r8
    r9 = v2876;

    // 0x1401a7b61: mov rcx, r9
    rcx = v2889;

    // 0x1401a7b68: mov rdi, r9
    rdi = v2889;

    // 0x1401a7b72: or rdx, rsi
    rdx = v2831;

    // 0x1401a7b89: mov r10, rax
    r10 = v2880;

    // 0x1401a7b8c: xor r10, r9
    r10 = v2934;

    // 0x1401a7b93: mov rcx, r10
    rcx = v2945;

    // 0x1401a7b9a: mov rbx, r10
    rbx = v2945;

    // 0x1401a7ba1: mov rsi, r14
    rsi = v2925;

    // 0x1401a7bc5: mov r10, rcx
    r10 = v3008;

    // 0x1401a7bd9: mov r8, rax
    r8 = v2880;

    // 0x1401a7bdc: xor r8, rdi
    r8 = v3028;

    // 0x1401a7be3: mov rcx, r8
    rcx = v3039;

    // 0x1401a7bea: mov r9, r8
    r9 = v3039;

    // 0x1401a7c18: or rcx, r10
    rcx = v3015;

    // 0x1401a7c29: mov r9, rax
    r9 = v2880;

    // 0x1401a7c2c: xor r9, r8
    r9 = v3133;

    // 0x1401a7c33: mov rcx, r9
    rcx = v3144;

    // 0x1401a7c3a: mov r10, r9
    r10 = v3144;

    // 0x1401a7c6f: imul rsi, r15
    rsi = v2976;

    // 0x1401a7c73: mov rdi, qword ptr [r11 + 0x1a0]
    rdi = v2744;

    // 0x1401a7cd2: imul rcx, r10
    rcx = v3315;

    // 0x1401a7cdd: mov rsi, qword ptr [r11]
    rsi = v2710;

    // 0x1401a7ce7: mov rsi, qword ptr [r11 + 8]
    rsi = v2048;

    // 0x1401a7cef: mov rdi, qword ptr [r11 + 0x88]
    rdi = v2058;

    // 0x1401a7cf6: mov rsi, qword ptr [r11 + 0xa8]
    rsi = v2315;

    // 0x1401a7d01: mov rsi, qword ptr [r11 + 0xc0]
    rsi = v2390;

    // 0x1401a7d0f: mov r9, qword ptr [r11 + 0x150]
    r9 = v2403;

    // 0x1401a7d1d: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x1401a7d2b: mov rsi, qword ptr [r11 + 0x170]
    rsi = v2049;

    // 0x1401a7d39: mov rsi, qword ptr [r11 + 0x198]
    rsi = v2729;

    // 0x1401a7d4b: mov rbx, rax
    rbx = v2880;

    // 0x1401a7d70: or rax, rcx
    rax = v3477;

    // 0x1401a7d73: mov rcx, r14
    rcx = v2925;

    // 0x1401a7d79: imul rcx, r15
    rcx = v3518;

    // 0x1401a7d84: mov rdx, r11
    rdx = v3530;

    // 0x1401a7d90: imul rdx, r10
    rdx = v3550;

    // 0x1401a7d94: mov rsi, rdi
    rsi = v3373;

    // 0x1401a7d97: and rsi, r8
    rsi = t1;

    // 0x1401a7da1: lea rcx, [rdi + 0x10]
    rcx = t2;

    // 0x1401a7da5: and rcx, r8
    rcx = t3;

    // 0x1401a7da8: mov r13, r8
    r13 = v3475;

    // 0x1401a7dab: mov r8, rdi
    r8 = v3373;

    // 0x1401a7dae: mov r12, rdi
    r12 = v3373;

    // 0x1401a7db1: shr r8, 0x28
    r8 = t4;

    // 0x1401a7db8: mov esi, r8d
    rsi = t5;

    // 0x1401a7dc2: adc esi, 0
    rsi = t6;

    // 0x1401a7dc9: shl rsi, 0x28
    rsi = t7;

    // 0x1401a7dcd: or rsi, rcx
    rsi = t8;

    // 0x1401a7dd0: mov rcx, r14
    rcx = v2925;

    // 0x1401a7dd3: sub rcx, rsi
    rcx = t9;

    // 0x1401a7dda: mov rdi, r15
    rdi = v3215;

    // 0x1401a7de1: mov rax, r15
    rax = v3215;

    // 0x1401a7de4: imul rax, rcx
    rax = v3658;

    // 0x1401a7de8: mov rcx, r11
    rcx = v3530;

    // 0x1401a7deb: sub rcx, rsi
    rcx = t10;

    // 0x1401a7df2: sub rcx, rax
    rcx = t11;

    // 0x1401a7df5: add rax, rsi
    rax = t12;

    // 0x1401a7df8: imul rcx, r10
    rcx = v3717;

    // 0x1401a7dfc: mov rdx, qword ptr [rcx + rax]
    rdx = t13;

    // 0x1401a7e07: mov r15, r14
    r15 = v2925;

    // 0x1401a7e0a: sub r15, rdx
    r15 = t14;

    // 0x1401a7e0d: mov rax, rdi
    rax = v3677;

    // 0x1401a7e10: imul rax, r15
    rax = v3752;

    // 0x1401a7e14: mov rcx, r11
    rcx = v3530;

    // 0x1401a7e17: sub rcx, rdx
    rcx = t15;

    // 0x1401a7e1e: sub rcx, rax
    rcx = t16;

    // 0x1401a7e21: add rax, rdx
    rax = t17;

    // 0x1401a7e24: imul rcx, r10
    rcx = v3787;

    // 0x1401a7e28: mov rdi, qword ptr [rcx + rax]
    rdi = t13;

    // 0x1401a7e2c: mov r9, r14
    r9 = v2925;

    // 0x1401a7e2f: sub r9, rbx
    r9 = v3809;

    // 0x1401a7e39: mov rax, r12
    rax = v3595;

    // 0x1401a7e3c: neg rax
    rax = t18;

    // 0x1401a7e3f: and rax, r13
    rax = t19;

    // 0x1401a7e42: mov rcx, rdi
    rcx = v3807;

    // 0x1401a7e45: sub rcx, r12
    rcx = t20;

    // 0x1401a7e48: shr rdi, 0x28
    rdi = t21;

    // 0x1401a7e50: adc edi, -1
    rdi = t22;

    // 0x1401a7e53: sub edi, r8d
    rdi = t23;

    // 0x1401a7e56: and rcx, r13
    rcx = t24;

    // 0x1401a7e5c: adc edi, 0
    rdi = t25;

    // 0x1401a7e5f: shl rdi, 0x28
    rdi = t26;

    // 0x1401a7e63: or rdi, rcx
    rdi = t27;

    // 0x1401a7e70: mov rdx, rdi
    rdx = v3921;

    // 0x1401a7e73: mov r14, rdi
    r14 = v3921;

    // 0x1401a7e76: xor rdx, rax
    rdx = t28;

    // 0x1401a7e79: imul rdx, rax
    rdx = t29;

    // 0x1401a7e7d: mov rcx, rdx
    rcx = v3941;

    // 0x1401a7e80: shr rcx, 0x3c
    rcx = t30;

    // 0x1401a7e84: mov rdi, rdx
    rdi = v3941;

    // 0x1401a7e87: shr rdi, 0x20
    rdi = t31;

    // 0x1401a7e8b: shr rdi, cl
    rdi = t32;

    // 0x1401a7e8e: xor rdi, rdx
    rdi = t33;

    // 0x1401a7e91: imul rdi, rax
    rdi = t34;

    // 0x1401a7e9f: mov rdx, r14
    rdx = v3932;

    // 0x1401a7ea2: xor rdx, rax
    rdx = t35;

    // 0x1401a7ea5: imul rdx, rax
    rdx = t36;

    // 0x1401a7ea9: mov rcx, rdx
    rcx = v3992;

    // 0x1401a7eac: shr rcx, 0x3c
    rcx = t37;

    // 0x1401a7eb0: mov r11, rdx
    r11 = v3992;

    // 0x1401a7eb3: shr r11, 0x20
    r11 = t38;

    // 0x1401a7eb7: shr r11, cl
    r11 = t39;

    // 0x1401a7eba: xor r11, rdx
    r11 = t40;

    // 0x1401a7ebd: imul r11, rax
    r11 = t41;

    // 0x1401a7ec1: xor rdi, r11
    rdi = t42;

    // 0x1401a7ec4: mov rbx, r11
    rbx = v4028;

    // 0x1401a7ed1: mov r11, r14
    r11 = v3932;

    // 0x1401a7ed4: xor r11, rdx
    r11 = t43;

    // 0x1401a7ed7: imul r11, rdx
    r11 = t44;

    // 0x1401a7edb: mov rcx, r11
    rcx = v4052;

    // 0x1401a7ede: shr rcx, 0x3c
    rcx = t45;

    // 0x1401a7ee2: mov r13, r11
    r13 = v4052;

    // 0x1401a7ee5: shr r13, 0x20
    r13 = t46;

    // 0x1401a7ee9: shr r13, cl
    r13 = t47;

    // 0x1401a7ef6: xor rax, rdi
    rax = t48;

    // 0x1401a7ef9: xor r13, r11
    r13 = t49;

    // 0x1401a7efc: imul r13, rdx
    r13 = t50;

    // 0x1401a7f00: xor r13, rbx
    r13 = t51;

    // 0x1401a7f11: mov rdi, r14
    rdi = v3932;

    // 0x1401a7f14: xor rdi, rdx
    rdi = t52;

    // 0x1401a7f17: imul rdi, rdx
    rdi = t53;

    // 0x1401a7f1b: mov rcx, rdi
    rcx = v4130;

    // 0x1401a7f1e: shr rcx, 0x3c
    rcx = t54;

    // 0x1401a7f22: mov r11, rdi
    r11 = v4130;

    // 0x1401a7f25: shr r11, 0x20
    r11 = t55;

    // 0x1401a7f29: shr r11, cl
    r11 = t56;

    // 0x1401a7f36: xor rcx, r13
    rcx = t57;

    // 0x1401a7f39: xor r11, rdi
    r11 = t58;

    // 0x1401a7f3c: imul r11, rdx
    r11 = t59;

    // 0x1401a7f40: xor r11, rbx
    r11 = t60;

    // 0x1401a7f55: sete bl
    rbx = t61;

    // 0x1401a7f5c: setne r12b
    r12 = t62;

    // 0x1401a7f6b: or rcx, rax
    rcx = t63;

    // 0x1401a7f6e: setne bl
    rbx = t64;

    // 0x1401a7f78: sete dil
    rdi = t65;

    // 0x1401a7f8d: mov rdx, r14
    rdx = v3932;

    // 0x1401a7f90: xor rdx, rax
    rdx = t66;

    // 0x1401a7f93: imul rdx, rax
    rdx = t67;

    // 0x1401a7f97: mov rcx, rdx
    rcx = v4301;

    // 0x1401a7f9a: shr rcx, 0x3c
    rcx = t68;

    // 0x1401a7f9e: mov rdi, rdx
    rdi = v4301;

    // 0x1401a7fa1: shr rdi, 0x20
    rdi = t69;

    // 0x1401a7fa5: shr rdi, cl
    rdi = t70;

    // 0x1401a7fb2: xor r14, r11
    r14 = t71;

    // 0x1401a7fb5: imul r14, r11
    r14 = t72;

    // 0x1401a7fb9: mov rcx, r14
    rcx = v4339;

    // 0x1401a7fbc: shr rcx, 0x3c
    rcx = t73;

    // 0x1401a7fc0: mov r8, r14
    r8 = v4339;

    // 0x1401a7fc3: shr r8, 0x20
    r8 = t74;

    // 0x1401a7fc7: shr r8, cl
    r8 = t75;

    // 0x1401a7fca: xor rdi, rdx
    rdi = t76;

    // 0x1401a7fcd: imul rdi, rax
    rdi = t77;

    // 0x1401a7fd1: xor r8, r14
    r8 = t78;

    // 0x1401a7fd4: imul r8, r11
    r8 = t79;

    // 0x1401a7fd8: xor r8, rdi
    r8 = t80;

    // 0x1401a7fe5: xor rax, r8
    rax = t81;

    // 0x1401a7ff2: add r11, rax
    r11 = t82;

    // 0x1401a7ff5: mov rcx, r12
    rcx = v4223;

    // 0x1401a7ff8: mov r13, qword ptr [rbp - 0x20]
    r13 = v3215;

    // 0x1401a7ffc: or rcx, r13
    rcx = t83;

    // 0x1401a7fff: or rcx, rbx
    rcx = t84;

    // 0x1401a8002: imul r9, rcx
    r9 = t85;

    // 0x1401a800d: mov rax, r12
    rax = v4438;

    // 0x1401a8010: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2880;

    // 0x1401a8014: sub rax, rbx
    rax = v4440;

    // 0x1401a8017: sub rax, r9
    rax = t86;

    // 0x1401a801a: add r9, rbx
    r9 = v4434;

    // 0x1401a801d: imul rax, r10
    rax = v4452;

    // 0x1401a8021: mov rdx, r11
    rdx = v4408;

    // 0x1401a802e: and rdx, rdi
    rdx = t87;

    // 0x1401a8031: mov r14, qword ptr [rbp - 0x90]
    r14 = v3595;

    // 0x1401a8038: lea r8, [r11 + r14]
    r8 = t88;

    // 0x1401a803c: and r8, rdi
    r8 = t89;

    // 0x1401a803f: shr r11, 0x28
    r11 = t90;

    // 0x1401a8046: adc r11d, dword ptr [rbp - 0xa0]
    r11 = t91;

    // 0x1401a804d: shl r11, 0x28
    r11 = t92;

    // 0x1401a8051: or r11, r8
    r11 = t93;

    // 0x1401a806a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2824;

    // 0x1401a8075: or rdi, rax
    rdi = v4556;

    // 0x1401a807f: mov rax, r9
    rax = v4595;

    // 0x1401a8085: imul rax, rcx
    rax = t94;

    // 0x1401a8089: mov rdx, r12
    rdx = v4438;

    // 0x1401a808f: lea r8, [rax + rdi]
    r8 = t95;

    // 0x1401a8093: sub rdx, rax
    rdx = t96;

    // 0x1401a8096: imul rdx, r10
    rdx = v4623;

    // 0x1401a809a: mov rax, qword ptr [rbp - 0x88]
    rax = v3737;

    // 0x1401a80a5: imul r15, rcx
    r15 = t97;

    // 0x1401a80a9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3768;

    // 0x1401a80ad: sub rdx, r15
    rdx = t98;

    // 0x1401a80b0: add r15, rax
    r15 = t99;

    // 0x1401a80b3: imul rdx, r10
    rdx = v4654;

    // 0x1401a80bb: mov rax, qword ptr [rbp - 0x48]
    rax = v3658;

    // 0x1401a80bf: imul rax, rcx
    rax = t100;

    // 0x1401a80c3: add rsi, rax
    rsi = t101;

    // 0x1401a80c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3698;

    // 0x1401a80ca: sub rdx, rax
    rdx = t102;

    // 0x1401a80cd: imul rdx, r10
    rdx = v4701;

    // 0x1401a80d1: mov r15, r10
    r15 = v3330;

    // 0x1401a80d8: mov rax, r9
    rax = v4595;

    // 0x1401a80db: mov r11, r9
    r11 = v4595;

    // 0x1401a80de: sub rax, r14
    rax = t103;

    // 0x1401a80e1: imul rax, rcx
    rax = t104;

    // 0x1401a80e5: mov rcx, r12
    rcx = v4438;

    // 0x1401a80e8: sub rcx, r14
    rcx = t105;

    // 0x1401a80eb: sub rcx, rax
    rcx = t106;

    // 0x1401a80ee: add rax, r14
    rax = t107;

    // 0x1401a80f1: imul rcx, r10
    rcx = v4752;

    // 0x1401a813e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3375;

    // 0x1401a8145: mov r8, r11
    r8 = v4728;

    // 0x1401a8152: mov rax, qword ptr [rbp - 0x30]
    rax = v3226;

    // 0x1401a8169: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4210;

    // 0x1401a816d: and edx, dword ptr [rbp - 0x38]
    rdx = t108;

    // 0x1401a81e9: mov ecx, edx
    rcx = t108;

    // 0x1401a81eb: or ecx, r13d
    rcx = t109;

    // 0x1401a81ee: imul r11, rcx
    r11 = t110;

    // 0x1401a81f2: imul rsi, rcx
    rsi = t111;

    // 0x1401a81f6: imul r9, rcx
    r9 = t112;

    // 0x1401a81fa: imul r10, rcx
    r10 = t113;

    // 0x1401a81fe: mov rax, r8
    rax = v4910;

    // 0x1401a8201: mov rcx, r12
    rcx = v4438;

    // 0x1401a8207: mov rdi, rcx
    rdi = v5103;

    // 0x1401a820a: sub rdi, r11
    rdi = t114;

    // 0x1401a820d: add r11, r8
    r11 = t115;

    // 0x1401a8210: mov rbx, rcx
    rbx = v5103;

    // 0x1401a8213: sub rbx, rsi
    rbx = t116;

    // 0x1401a8216: add rsi, r8
    rsi = t117;

    // 0x1401a8219: mov r8, rcx
    r8 = v5103;

    // 0x1401a821c: sub r8, r9
    r8 = t118;

    // 0x1401a821f: add r9, rax
    r9 = t119;

    // 0x1401a8222: add rax, r10
    rax = t120;

    // 0x1401a8229: sub rcx, r10
    rcx = t121;

    // 0x1401a822c: imul rdi, r15
    rdi = v5113;

    // 0x1401a8230: imul rbx, r15
    rbx = v5131;

    // 0x1401a8234: imul r8, r15
    r8 = v5149;

    // 0x1401a8238: imul rcx, r15
    rcx = v5184;

    // 0x1401a824a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3360;

    // 0x1401a824e: mov r15, rdx
    r15 = v5221;

    // 0x1401a8251: xor r15, r12
    r15 = t122;

    // 0x1401a8254: imul r15, r12
    r15 = t123;

    // 0x1401a8258: mov rcx, r15
    rcx = v5232;

    // 0x1401a825b: shr rcx, 0x3c
    rcx = t124;

    // 0x1401a825f: mov r10, r15
    r10 = v5232;

    // 0x1401a8262: shr r10, 0x20
    r10 = t125;

    // 0x1401a8266: shr r10, cl
    r10 = t126;

    // 0x1401a8273: mov rax, rdx
    rax = v5221;

    // 0x1401a8276: xor rax, r14
    rax = t127;

    // 0x1401a8279: imul rax, r14
    rax = t128;

    // 0x1401a827d: mov rcx, rax
    rcx = v5272;

    // 0x1401a8280: shr rcx, 0x3c
    rcx = t129;

    // 0x1401a8284: mov r13, rax
    r13 = v5272;

    // 0x1401a8287: shr r13, 0x20
    r13 = t130;

    // 0x1401a828b: shr r13, cl
    r13 = t131;

    // 0x1401a828e: xor r10, r15
    r10 = t132;

    // 0x1401a8291: imul r10, r12
    r10 = t133;

    // 0x1401a8295: xor r13, rax
    r13 = t134;

    // 0x1401a8298: imul r13, r14
    r13 = t135;

    // 0x1401a829c: xor r13, r10
    r13 = t136;

    // 0x1401a82a9: add rax, r13
    rax = t137;

    // 0x1401a82b6: mov r15, rdx
    r15 = v5221;

    // 0x1401a82b9: xor r15, r14
    r15 = t138;

    // 0x1401a82bc: imul r15, r14
    r15 = t139;

    // 0x1401a82c0: mov rcx, r15
    rcx = v5351;

    // 0x1401a82c3: shr rcx, 0x3c
    rcx = t140;

    // 0x1401a82c7: mov r12, r15
    r12 = v5351;

    // 0x1401a82ca: shr r12, 0x20
    r12 = t141;

    // 0x1401a82ce: shr r12, cl
    r12 = t142;

    // 0x1401a82d1: xor r12, r15
    r12 = t143;

    // 0x1401a82d4: imul r12, r14
    r12 = t144;

    // 0x1401a82d8: xor r12, r10
    r12 = t145;

    // 0x1401a82e5: xor r14, r12
    r14 = t146;

    // 0x1401a82f2: mov r12, rdx
    r12 = v5221;

    // 0x1401a82f5: xor r12, r15
    r12 = t147;

    // 0x1401a82f8: imul r12, r15
    r12 = t148;

    // 0x1401a82fc: mov rcx, r12
    rcx = v5418;

    // 0x1401a82ff: shr rcx, 0x3c
    rcx = t149;

    // 0x1401a8303: mov r13, r12
    r13 = v5418;

    // 0x1401a8306: shr r13, 0x20
    r13 = t150;

    // 0x1401a830a: shr r13, cl
    r13 = t151;

    // 0x1401a830d: xor r13, r12
    r13 = t152;

    // 0x1401a8310: imul r13, r15
    r13 = t153;

    // 0x1401a8314: xor r13, r10
    r13 = t154;

    // 0x1401a8321: xor rcx, r13
    rcx = t155;

    // 0x1401a8327: or rcx, r14
    rcx = t156;

    // 0x1401a832a: sete r12b
    r12 = t157;

    // 0x1401a8338: xor rdx, r14
    rdx = t158;

    // 0x1401a833b: imul rdx, r14
    rdx = t159;

    // 0x1401a833f: mov rcx, rdx
    rcx = v5499;

    // 0x1401a8342: shr rcx, 0x3c
    rcx = t160;

    // 0x1401a8346: mov r13, rdx
    r13 = v5499;

    // 0x1401a8349: shr r13, 0x20
    r13 = t161;

    // 0x1401a834d: shr r13, cl
    r13 = t162;

    // 0x1401a8350: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4973;

    // 0x1401a8358: xor r13, rdx
    r13 = t163;

    // 0x1401a835b: imul r13, r14
    r13 = t164;

    // 0x1401a835f: xor r13, r10
    r13 = t165;

    // 0x1401a836f: mov rcx, qword ptr [rbx + rsi]
    rcx = v5528;

    // 0x1401a8377: mov r8, qword ptr [r8 + r9]
    r8 = v5528;

    // 0x1401a8380: sete cl
    rcx = t166;

    // 0x1401a8383: and ecx, r12d
    rcx = t167;

    // 0x1401a8386: imul rcx, rax
    rcx = t168;

    // 0x1401a838a: mov rdx, rcx
    rdx = v5596;

    // 0x1401a8397: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3932;

    // 0x1401a839b: xor rdi, rax
    rdi = t169;

    // 0x1401a839e: imul rdi, rax
    rdi = t170;

    // 0x1401a83a2: mov rcx, rdi
    rcx = v5613;

    // 0x1401a83a5: shr rcx, 0x3c
    rcx = t171;

    // 0x1401a83a9: mov rsi, rdi
    rsi = v5613;

    // 0x1401a83ac: shr rsi, 0x20
    rsi = t172;

    // 0x1401a83b0: shr rsi, cl
    rsi = t173;

    // 0x1401a83b3: xor rsi, rdi
    rsi = t174;

    // 0x1401a83b6: imul rsi, rax
    rsi = t175;

    // 0x1401a83ba: xor rsi, qword ptr [rbp - 0x28]
    rsi = t176;

    // 0x1401a83c2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3226;

    // 0x1401a83dd: sub rax, rdx
    rax = t177;

    // 0x1401a83e0: add rax, 0x1ad96
    rax = t178;

    // 0x1401a83ea: add rax, rdx
    rax = v5600;

    // 0x1401a83ed: sub rsi, rax
    rsi = t179;

    // 0x1401a83fa: mov r9, qword ptr [rbp - 0x78]
    r9 = v2880;

    // 0x1401a83fe: mov r10, r9
    r10 = v5744;

    // 0x1401a8401: xor r10, rdi
    r10 = v5742;

    // 0x1401a8408: mov rcx, r10
    rcx = v5755;

    // 0x1401a840f: mov rdx, r10
    rdx = v5755;

    // 0x1401a8423: add r12, rsi
    r12 = t180;

    // 0x1401a8435: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4944;

    // 0x1401a8443: add r12, rax
    r12 = v5726;

    // 0x1401a8446: mov rax, rdx
    rax = v5805;

    // 0x1401a8449: sub rax, r12
    rax = t181;

    // 0x1401a8456: add r11, rax
    r11 = t182;

    // 0x1401a8463: mov r10, r8
    r10 = v5582;

    // 0x1401a846d: mov rcx, r10
    rcx = v5886;

    // 0x1401a8474: mov rsi, r10
    rsi = v5886;

    // 0x1401a8488: mov r14, r8
    r14 = v5582;

    // 0x1401a8492: mov rcx, r14
    rcx = v5926;

    // 0x1401a8499: mov r15, r14
    r15 = v5926;

    // 0x1401a84cb: mov r10, r8
    r10 = v5582;

    // 0x1401a84d5: mov rcx, r10
    rcx = v6004;

    // 0x1401a84dc: mov r14, r10
    r14 = v6004;

    // 0x1401a84fd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3215;

    // 0x1401a851f: mov r10, r8
    r10 = v5582;

    // 0x1401a852d: mov rcx, r10
    rcx = v6126;

    // 0x1401a8534: mov r14, r10
    r14 = v6126;

    // 0x1401a8566: mov rbx, rdx
    rbx = v6198;

    // 0x1401a8577: mov r10, r8
    r10 = v5582;

    // 0x1401a8581: mov rcx, r10
    rcx = v6229;

    // 0x1401a8588: mov rax, r10
    rax = v6229;

    // 0x1401a859c: lea r10, [r12 + r11]
    r10 = v5847;

    // 0x1401a85a0: sub rax, r10
    rax = t183;

    // 0x1401a85ad: mov rdx, r9
    rdx = v5744;

    // 0x1401a85b0: mov rdi, r9
    rdi = v5744;

    // 0x1401a85b3: xor rdi, rsi
    rdi = v6286;

    // 0x1401a85ba: mov rcx, rdi
    rcx = v6299;

    // 0x1401a85c1: mov r15, rdi
    r15 = v6299;

    // 0x1401a85d5: add r14, rax
    r14 = t184;

    // 0x1401a85e9: mov rdi, r9
    rdi = v5744;

    // 0x1401a85ec: xor rdi, rsi
    rdi = v6349;

    // 0x1401a85f3: mov rcx, rdi
    rcx = v6360;

    // 0x1401a85fa: mov rax, rdi
    rax = v6360;

    // 0x1401a8618: mov rdi, r9
    rdi = v5744;

    // 0x1401a861b: xor rdi, rsi
    rdi = v6407;

    // 0x1401a8622: mov rcx, rdi
    rcx = v6418;

    // 0x1401a8629: mov r13, rdi
    r13 = v6418;

    // 0x1401a8662: mov r11, qword ptr [rbp - 0x30]
    r11 = v3226;

    // 0x1401a8669: add r10, r14
    r10 = v6276;

    // 0x1401a8676: sub r8, r10
    r8 = t185;

    // 0x1401a8692: mov rbx, rdx
    rbx = v6288;

    // 0x1401a8695: xor rdx, r13
    rdx = v6533;

    // 0x1401a869c: mov rcx, rdx
    rcx = v6544;

    // 0x1401a86a3: mov rax, rdx
    rax = v6544;

    // 0x1401a86aa: shr rax, cl
    rax = v6559;

    // 0x1401a86df: mov rdx, rbx
    rdx = v6535;

    // 0x1401a86e2: xor rdx, rax
    rdx = v6626;

    // 0x1401a86e9: mov rcx, rdx
    rcx = v6637;

    // 0x1401a86f0: mov rdi, rdx
    rdi = v6637;

    // 0x1401a8704: sub rdi, r12
    rdi = t186;

    // 0x1401a8707: sub rdi, qword ptr [rbp - 0x38]
    rdi = v6684;

    // 0x1401a870b: sub rdi, r14
    rdi = v6692;

    // 0x1401a870e: sub rdi, r8
    rdi = v6700;

    // 0x1401a871b: add rax, rdi
    rax = t187;

    // 0x1401a871e: add r10, qword ptr [rbp - 0x98]
    r10 = t188;

    // 0x1401a8725: add r10, r8
    r10 = v6726;

    // 0x1401a8732: add r14, r10
    r14 = t189;

    // 0x1401a8739: add r14, rax
    r14 = v6744;

    // 0x1401a8746: mov r8, r11
    r8 = v6491;

    // 0x1401a874c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3360;

    // 0x1401a8750: sub rcx, rdx
    rcx = t190;

    // 0x1401a875d: add rax, rcx
    rax = t191;

    // 0x1401a8760: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5675;

    // 0x1401a8768: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3737;

    // 0x1401a876f: sub rdi, rdx
    rdi = t192;

    // 0x1401a8772: sub rdi, rcx
    rdi = v6803;

    // 0x1401a8775: mov r12, qword ptr [rbp - 0x18]
    r12 = v5825;

    // 0x1401a877d: sub rax, rcx
    rax = v6787;

    // 0x1401a8784: sub rax, rdi
    rax = v6825;

    // 0x1401a8787: or r13, rsi
    r13 = v6518;

    // 0x1401a878a: add rdx, r10
    rdx = v6775;

    // 0x1401a8790: mov rcx, r10
    rcx = v6858;

    // 0x1401a8793: mov r11, qword ptr [rbp - 0x20]
    r11 = v6062;

    // 0x1401a879b: add rdx, rcx
    rdx = v6850;

    // 0x1401a879e: sub rax, rcx
    rax = v6835;

    // 0x1401a87a1: sub r10, rcx
    r10 = v6858;

    // 0x1401a87a4: mov r9, qword ptr [rbp - 0x68]
    r9 = v6198;

    // 0x1401a87ac: add rdx, rax
    rdx = v6874;

    // 0x1401a87af: sub r10, rax
    r10 = v6890;

    // 0x1401a87b6: add r10, rdx
    r10 = v6904;

    // 0x1401a87c2: mov rax, rbx
    rax = v6535;

    // 0x1401a87cb: sub rax, rbx
    rax = v6951;

    // 0x1401a87d8: mov r8, rbx
    r8 = v6535;

    // 0x1401a87db: xor r8, rdi
    r8 = v6966;

    // 0x1401a87e2: mov rcx, r8
    rcx = v6977;

    // 0x1401a87e9: mov rsi, r8
    rsi = v6977;

    // 0x1401a87f6: add rax, rcx
    rax = v7006;

    // 0x1401a880a: mov rdi, rbx
    rdi = v6535;

    // 0x1401a880d: xor rdi, rdx
    rdi = v7027;

    // 0x1401a8814: mov rcx, rdi
    rcx = v7038;

    // 0x1401a881b: mov r8, rdi
    r8 = v7038;

    // 0x1401a8822: shr r8, cl
    r8 = v7053;

    // 0x1401a8840: sub rcx, rbx
    rcx = v7087;

    // 0x1401a8843: sub rcx, rax
    rcx = v7098;

    // 0x1401a8857: add rsi, rax
    rsi = v7094;

    // 0x1401a885a: add rbx, rsi
    rbx = v7128;

    // 0x1401a885d: mov rax, r9
    rax = v6898;

    // 0x1401a8860: mov r11, r9
    r11 = v6898;

    // 0x1401a8863: or rax, r13
    rax = v6843;

    // 0x1401a886d: add rsi, rbx
    rsi = v7136;

    // 0x1401a8870: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3193;

    // 0x1401a8877: or rcx, qword ptr [rbp - 0x100]
    rcx = v3008;

    // 0x1401a887e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3440;

    // 0x1401a8885: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3595;

    // 0x1401a888c: sub rdx, rbx
    rdx = t193;

    // 0x1401a8893: add rdx, rbx
    rdx = v7186;

    // 0x1401a8896: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3401;

    // 0x1401a889d: mov r9, qword ptr [rbp - 0x48]
    r9 = v5569;

    // 0x1401a88a1: sub r8, r9
    r8 = t194;

    // 0x1401a88a4: or rcx, qword ptr [rbp - 0x108]
    rcx = v3099;

    // 0x1401a88ab: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5165;

    // 0x1401a88af: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5204;

    // 0x1401a88b3: mov rcx, qword ptr [rdi + rcx]
    rcx = v5528;

    // 0x1401a88b7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2820;

    // 0x1401a88d3: setne dl
    rdx = t195;

    // 0x1401a88da: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4223;

    // 0x1401a88e1: or r10b, sil
    r10 = t196;

    // 0x1401a88e4: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4257;

    // 0x1401a88eb: or r15b, r10b
    r15 = t197;

    // 0x1401a88ee: or dl, sil
    rdx = t198;

    // 0x1401a88f1: movzx esi, r15b
    rsi = t199;

    // 0x1401a88f8: and edx, esi
    rdx = t200;

    // 0x1401a88fa: or rdx, rax
    rdx = v7315;

    // 0x1401a88fd: mov rax, r8
    rax = v7212;

    // 0x1401a8900: imul rax, rdx
    rax = t201;

    // 0x1401a8904: add rax, r9
    rax = t202;

    // 0x1401a890e: mov rax, qword ptr [rbp - 0xe8]
    rax = v3414;

    // 0x1401a8915: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5582;

    // 0x1401a8919: sub rax, rsi
    rax = t203;

    // 0x1401a891c: imul rax, rdx
    rax = t204;

    // 0x1401a8920: add rax, rsi
    rax = t205;

    // 0x1401a892a: mov rax, rbx
    rax = v7186;

    // 0x1401a892d: add rax, 8
    rax = t206;

    // 0x1401a893b: and rax, rdx
    rax = t207;

    // 0x1401a8945: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3597;

    // 0x1401a894c: adc esi, 0
    rsi = t208;

    // 0x1401a894f: shl rsi, 0x28
    rsi = t209;

    // 0x1401a8953: or rsi, rax
    rsi = t210;

    // 0x1401a8956: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3427;

    // 0x1401a895d: sub rsi, rdx
    rsi = t211;

    // 0x1401a8960: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5675;

    // 0x1401a8964: mov rax, rbx
    rax = v7451;

    // 0x1401a896b: add rdx, rax
    rdx = v7441;

    // 0x1401a896e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4525;

    // 0x1401a8975: sub r8, rdx
    r8 = t212;

    // 0x1401a8978: mov r9, r12
    r9 = v6819;

    // 0x1401a897f: add rdx, r8
    rdx = v7459;

    // 0x1401a8982: add r8, rax
    r8 = v7455;

    // 0x1401a8985: sub rsi, r8
    rsi = v7443;

    // 0x1401a898b: mov rax, r8
    rax = v7507;

    // 0x1401a898e: mov r15, qword ptr [rbp - 0x20]
    r15 = v6062;

    // 0x1401a8996: add rdx, rax
    rdx = v7483;

    // 0x1401a8999: sub rsi, rax
    rsi = v7499;

    // 0x1401a899c: sub r8, rax
    r8 = v7507;

    // 0x1401a89a3: mov r12, r11
    r12 = v7146;

    // 0x1401a89a6: add rdx, rsi
    rdx = v7523;

    // 0x1401a89a9: sub r8, rsi
    r8 = v7539;

    // 0x1401a89b0: add r8, rdx
    r8 = v7553;

    // 0x1401a89c4: mov r11, qword ptr [rbp - 0x30]
    r11 = v3226;

    // 0x1401a89cb: mov r8, qword ptr [rbp - 0x110]
    r8 = v3388;

    // 0x1401a89d2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3347;

    // 0x1401a89dc: mov rdx, rsi
    rdx = v7607;

    // 0x1401a89df: mov r10, rsi
    r10 = v7607;

    // 0x1401a89f6: add rsi, rax
    rsi = v7596;

    // 0x1401a8a16: mov rsi, r9
    rsi = v7477;

    // 0x1401a8a19: or rsi, r15
    rsi = v7517;

    // 0x1401a8a20: add rcx, rax
    rcx = v7669;

    // 0x1401a8a3a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5600;

    // 0x1401a8a3e: sub rax, rdx
    rax = t213;

    // 0x1401a8a4b: add rcx, rax
    rcx = t214;

    // 0x1401a8a4e: add rdx, r10
    rdx = t215;

    // 0x1401a8a5b: add rax, rdx
    rax = t216;

    // 0x1401a8a62: add rax, rcx
    rax = v7756;

    // 0x1401a8a6c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5653;

    // 0x1401a8a70: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5805;

    // 0x1401a8a74: sub rdx, rcx
    rdx = t217;

    // 0x1401a8a81: add rax, rdx
    rax = t218;

    // 0x1401a8a88: add r10, rcx
    r10 = t219;

    // 0x1401a8a95: add rcx, r10
    rcx = t220;

    // 0x1401a8a98: add rcx, rax
    rcx = v7823;

    // 0x1401a8aac: mov r9, rbx
    r9 = v7451;

    // 0x1401a8acb: add rcx, r9
    rcx = v7864;

    // 0x1401a8ad2: sub r9, rcx
    r9 = v7860;

    // 0x1401a8adf: add rdx, r9
    rdx = v7886;

    // 0x1401a8ae6: sub r9, rdx
    r9 = v7878;

    // 0x1401a8af3: add rsi, r9
    rsi = v7908;

    // 0x1401a8afa: add rax, r8
    rax = v7603;

    // 0x1401a8afd: add rax, rcx
    rax = v7922;

    // 0x1401a8b00: add rax, rdx
    rax = v7930;

    // 0x1401a8b03: add rax, rsi
    rax = v7938;

    // 0x1401a8b13: add rcx, r14
    rcx = t221;

    // 0x1401a8b16: mov r12, rdi
    r12 = v7233;

    // 0x1401a8b20: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v7690;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7768;

    // 0x14038d534: mov rsp, r12
    rsp = v7972;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;
    zmm0 = t231;

    // 0x14038d56b: mov r12, rsp
    r12 = v8004;

    // 0x1414a177c: mov rax, qword ptr [r12]
    rax = v6756;

    // 0x1414a178a: add rcx, rax
    rcx = t232;

    // 0x1414a179b: add rdx, rax
    rdx = t233;

    // 0x1414a17a6: add rcx, qword ptr [r12 + 0xc0]
    rcx = t234;

    // 0x1414a17b8: add rax, rcx
    rax = t235;

    // 0x140215718: mov rbp, rsp
    rbp = v9100;

    // 0x14021572b: mov r11, qword ptr [r12 + 0x170]
    r11 = v7573;

    // 0x140215733: mov r8, qword ptr [r12 + 0x198]
    r8 = v9061;

    // 0x14021575c: seta r14b
    r14 = t236;

    // 0x14021576a: xor rcx, r8
    rcx = t237;

    // 0x140215771: mov rax, rdx
    rax = v9122;

    // 0x140215777: add rcx, rax
    rcx = t238;

    // 0x140215784: add r10, rcx
    r10 = t239;

    // 0x140215791: mov rdx, r11
    rdx = v9135;

    // 0x140215794: xor rdx, rdi
    rdx = t240;

    // 0x140215797: imul rdx, rdi
    rdx = t241;

    // 0x14021579b: mov rcx, rdx
    rcx = v9222;

    // 0x14021579e: shr rcx, 0x3c
    rcx = t242;

    // 0x1402157a2: mov rsi, rdx
    rsi = v9222;

    // 0x1402157a5: shr rsi, 0x20
    rsi = t243;

    // 0x1402157a9: shr rsi, cl
    rsi = t244;

    // 0x1402157ac: xor rsi, rdx
    rsi = t245;

    // 0x1402157b9: mov rbx, r11
    rbx = v9135;

    // 0x1402157bc: xor rbx, r9
    rbx = t246;

    // 0x1402157bf: imul rbx, r9
    rbx = t247;

    // 0x1402157c3: mov rcx, rbx
    rcx = v9269;

    // 0x1402157c6: shr rcx, 0x3c
    rcx = t248;

    // 0x1402157ca: mov rdx, rbx
    rdx = v9269;

    // 0x1402157cd: shr rdx, 0x20
    rdx = t249;

    // 0x1402157d1: shr rdx, cl
    rdx = t250;

    // 0x1402157d4: imul rsi, rdi
    rsi = t251;

    // 0x1402157d8: xor rdx, rbx
    rdx = t252;

    // 0x1402157db: imul rdx, r9
    rdx = t253;

    // 0x1402157df: xor rsi, rdx
    rsi = t254;

    // 0x1402157ec: mov r13, r11
    r13 = v9135;

    // 0x1402157ef: xor r13, rdi
    r13 = t255;

    // 0x1402157f2: imul r13, rdi
    r13 = t256;

    // 0x1402157f6: mov rcx, r13
    rcx = v9331;

    // 0x1402157f9: shr rcx, 0x3c
    rcx = t257;

    // 0x1402157fd: mov rbx, r13
    rbx = v9331;

    // 0x140215800: shr rbx, 0x20
    rbx = t258;

    // 0x140215804: shr rbx, cl
    rbx = t259;

    // 0x140215811: add r15, rsi
    r15 = t260;

    // 0x140215814: xor rbx, r13
    rbx = t261;

    // 0x140215817: imul rbx, rdi
    rbx = t262;

    // 0x14021581b: xor rbx, rdx
    rbx = t263;

    // 0x140215828: xor rsi, rbx
    rsi = t264;

    // 0x140215835: mov rbx, r11
    rbx = v9135;

    // 0x14021583c: xor rbx, rdi
    rbx = t265;

    // 0x14021583f: imul rbx, rdi
    rbx = t266;

    // 0x140215843: mov rcx, rbx
    rcx = v9419;

    // 0x140215846: shr rcx, 0x3c
    rcx = t267;

    // 0x14021584a: mov r13, rbx
    r13 = v9419;

    // 0x14021584d: shr r13, 0x20
    r13 = t268;

    // 0x140215851: shr r13, cl
    r13 = t269;

    // 0x140215854: xor r13, rbx
    r13 = t270;

    // 0x140215857: imul r13, rdi
    r13 = t271;

    // 0x14021585b: xor r13, rdx
    r13 = t272;

    // 0x140215868: xor rcx, r13
    rcx = t273;

    // 0x14021586b: imul r10, r14
    r10 = t274;

    // 0x140215871: or rcx, rsi
    rcx = t275;

    // 0x140215874: sete bl
    rbx = t276;

    // 0x140215881: mov rdi, r11
    rdi = v9135;

    // 0x140215884: xor rdi, rsi
    rdi = t277;

    // 0x140215887: imul rdi, rsi
    rdi = t278;

    // 0x14021588b: mov rcx, rdi
    rcx = v9506;

    // 0x14021588e: shr rcx, 0x3c
    rcx = t279;

    // 0x140215892: mov r13, rdi
    r13 = v9506;

    // 0x140215895: shr r13, 0x20
    r13 = t280;

    // 0x140215899: shr r13, cl
    r13 = t281;

    // 0x14021589c: xor r13, rdi
    r13 = t282;

    // 0x14021589f: imul r13, rsi
    r13 = t283;

    // 0x1402158a3: xor r13, rdx
    r13 = t284;

    // 0x1402158b6: mov rcx, qword ptr [r12 + 8]
    rcx = v6924;

    // 0x1402158bf: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1402158c8: mov rdx, qword ptr [r12 + 0x88]
    rdx = v7200;

    // 0x1402158dc: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1402158f4: mov rsi, qword ptr [r12 + 0x150]
    rsi = v7335;

    // 0x140215900: mov rdi, qword ptr [r12 + 0x158]
    rdi = v7370;

    // 0x14021590c: mov rcx, qword ptr [r12]
    rcx = v9040;

    // 0x14021591c: sete r11b
    r11 = t285;

    // 0x14021592a: xor rcx, r8
    rcx = t286;

    // 0x14021592d: add rcx, rax
    rcx = t287;

    // 0x14021593a: add rdx, rcx
    rdx = t288;

    // 0x14021593d: imul rdx, r14
    rdx = t289;

    // 0x14021594f: xor rcx, r8
    rcx = t290;

    // 0x140215952: add rcx, rax
    rcx = t291;

    // 0x14021595f: add rax, rcx
    rax = t292;

    // 0x140215962: imul rax, r14
    rax = t293;

    // 0x140215974: xor rax, r8
    rax = t294;

    // 0x140215981: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9122;

    // 0x140215988: add r10, rax
    r10 = t295;

    // 0x140215995: xor rax, r8
    rax = t296;

    // 0x1402159a2: add rcx, rax
    rcx = t297;

    // 0x1402159a5: mov rax, r10
    rax = v9796;

    // 0x1402159a8: sub rax, r13
    rax = t298;

    // 0x1402159ab: imul rax, r14
    rax = t299;

    // 0x1402159bd: xor rax, r8
    rax = t300;

    // 0x1402159c0: mov rcx, r9
    rcx = v9609;

    // 0x1402159ca: add rcx, rax
    rcx = t301;

    // 0x1402159d7: add rax, rcx
    rax = t302;

    // 0x1402159da: imul rax, r14
    rax = t303;

    // 0x1402159e2: and r11d, ebx
    r11 = t304;

    // 0x1402159e5: imul r11, r15
    r11 = t305;

    // 0x1402159f3: mov r13, r8
    r13 = v9137;

    // 0x1402159f6: xor rbx, r8
    rbx = t306;

    // 0x140215a03: xor rax, r8
    rax = t307;

    // 0x140215a06: sub rax, rbx
    rax = t308;

    // 0x140215a13: add rcx, rax
    rcx = t309;

    // 0x140215a16: add rbx, rdx
    rbx = t310;

    // 0x140215a19: imul rcx, r14
    rcx = t311;

    // 0x140215a1d: add rbx, rcx
    rbx = t312;

    // 0x140215a2a: xor rax, r8
    rax = t313;

    // 0x140215a37: xor rcx, r8
    rcx = t314;

    // 0x140215a3e: sub rcx, rax
    rcx = t315;

    // 0x140215a4b: add rdx, rcx
    rdx = t316;

    // 0x140215a4e: add rax, r9
    rax = t317;

    // 0x140215a5b: add rcx, rax
    rcx = t318;

    // 0x140215a5e: imul rdx, r14
    rdx = t319;

    // 0x140215a62: mov r9, r14
    r9 = v9170;

    // 0x140215a65: add rcx, rdx
    rcx = t320;

    // 0x140215a76: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9583;

    // 0x140215a7a: mov r8, rdx
    r8 = v10073;

    // 0x140215a7d: xor r8, rax
    r8 = t321;

    // 0x140215a80: imul r8, rax
    r8 = t322;

    // 0x140215a84: mov rcx, r8
    rcx = v10084;

    // 0x140215a87: shr rcx, 0x3c
    rcx = t323;

    // 0x140215a8b: mov rsi, r8
    rsi = v10084;

    // 0x140215a8e: shr rsi, 0x20
    rsi = t324;

    // 0x140215a92: shr rsi, cl
    rsi = t325;

    // 0x140215a95: xor rsi, r8
    rsi = t326;

    // 0x140215a98: mov r14, rdx
    r14 = v10073;

    // 0x140215aa5: xor r14, r15
    r14 = t327;

    // 0x140215aa8: imul r14, r15
    r14 = t328;

    // 0x140215aac: mov rcx, r14
    rcx = v10131;

    // 0x140215aaf: shr rcx, 0x3c
    rcx = t329;

    // 0x140215ab3: mov r8, r14
    r8 = v10131;

    // 0x140215ab6: shr r8, 0x20
    r8 = t330;

    // 0x140215aba: shr r8, cl
    r8 = t331;

    // 0x140215abd: imul rsi, rax
    rsi = t332;

    // 0x140215ac1: xor r8, r14
    r8 = t333;

    // 0x140215ac4: imul r8, r15
    r8 = t334;

    // 0x140215ac8: xor r8, rsi
    r8 = t335;

    // 0x140215acb: mov rax, rdx
    rax = v10073;

    // 0x140215ad8: xor rax, r14
    rax = t336;

    // 0x140215adb: imul rax, r14
    rax = t337;

    // 0x140215adf: mov rcx, rax
    rcx = v10193;

    // 0x140215ae2: shr rcx, 0x3c
    rcx = t338;

    // 0x140215ae6: mov r15, rax
    r15 = v10193;

    // 0x140215ae9: shr r15, 0x20
    r15 = t339;

    // 0x140215aed: shr r15, cl
    r15 = t340;

    // 0x140215afa: xor rcx, r8
    rcx = t341;

    // 0x140215afd: xor r15, rax
    r15 = t342;

    // 0x140215b00: imul r15, r14
    r15 = t343;

    // 0x140215b04: xor r15, rsi
    r15 = t344;

    // 0x140215b11: xor rax, r15
    rax = t345;

    // 0x140215b14: or rax, rcx
    rax = t346;

    // 0x140215b17: mov r8, rdx
    r8 = v10073;

    // 0x140215b24: xor r8, r14
    r8 = t347;

    // 0x140215b27: imul r8, r14
    r8 = t348;

    // 0x140215b2b: mov rcx, r8
    rcx = v10276;

    // 0x140215b2e: shr rcx, 0x3c
    rcx = t349;

    // 0x140215b32: mov r15, r8
    r15 = v10276;

    // 0x140215b35: shr r15, 0x20
    r15 = t350;

    // 0x140215b39: shr r15, cl
    r15 = t351;

    // 0x140215b3c: xor r15, r8
    r15 = t352;

    // 0x140215b3f: imul r15, r14
    r15 = t353;

    // 0x140215b43: xor r15, rsi
    r15 = t354;

    // 0x140215b50: xor rcx, r15
    rcx = t355;

    // 0x140215b53: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9663;

    // 0x140215b57: add rdi, r11
    rdi = t356;

    // 0x140215b5a: mov r8d, r13d
    r8 = t357;

    // 0x140215b5d: mov r13, r9
    r13 = v10050;

    // 0x140215b60: and r8d, r13d
    r8 = t358;

    // 0x140215b6d: sub r14, r11
    r14 = t359;

    // 0x140215b70: add r14, 0x10c77
    r14 = t360;

    // 0x140215b77: imul r14, r8
    r14 = t361;

    // 0x140215b7e: or rcx, rax
    rcx = t362;

    // 0x140215b81: sete r15b
    r15 = t363;

    // 0x140215b8f: xor rdx, r9
    rdx = t364;

    // 0x140215b92: imul rdx, r9
    rdx = t365;

    // 0x140215b96: mov rcx, rdx
    rcx = v10402;

    // 0x140215b99: shr rcx, 0x3c
    rcx = t366;

    // 0x140215b9d: mov rax, rdx
    rax = v10402;

    // 0x140215ba0: shr rax, 0x20
    rax = t367;

    // 0x140215ba4: shr rax, cl
    rax = t368;

    // 0x140215ba7: and r15d, r13d
    r15 = t369;

    // 0x140215baa: xor rax, rdx
    rax = t370;

    // 0x140215bad: imul rax, r9
    rax = t371;

    // 0x140215bb1: xor rax, rsi
    rax = t372;

    // 0x140215bb4: sub rax, r11
    rax = t373;

    // 0x140215bb7: sub rax, r14
    rax = t374;

    // 0x140215bc4: add rdx, rax
    rdx = t375;

    // 0x140215bc7: add r14, rdi
    r14 = t376;

    // 0x140215bd4: add rdi, r14
    rdi = t377;

    // 0x140215bd7: imul rdx, r15
    rdx = t378;

    // 0x140215bdb: add rdi, rdx
    rdi = t379;

    // 0x140215be8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9135;

    // 0x140215bec: mov rsi, rcx
    rsi = v10515;

    // 0x140215bef: and rsi, rax
    rsi = t380;

    // 0x140215bf2: add rsi, rsi
    rsi = t381;

    // 0x140215bf5: add rax, rcx
    rax = t382;

    // 0x140215bf8: mov rdx, rax
    rdx = v10534;

    // 0x140215bfb: sub rax, rsi
    rax = t383;

    // 0x140215c08: mov r9, rcx
    r9 = v10515;

    // 0x140215c0b: and r9, rsi
    r9 = t384;

    // 0x140215c0e: and rdx, rsi
    rdx = t385;

    // 0x140215c11: and rax, rsi
    rax = t386;

    // 0x140215c14: or r8, r15
    r8 = t387;

    // 0x140215c17: mov rsi, rcx
    rsi = v10515;

    // 0x140215c1a: shr rsi, 0x27
    rsi = t388;

    // 0x140215c1e: mov r14, rcx
    r14 = v10515;

    // 0x140215c21: shr r14, 0x26
    r14 = t389;

    // 0x140215c25: and r14d, 0x1a52d4c
    r14 = t390;

    // 0x140215c32: seta r13b
    r13 = t391;

    // 0x140215c36: or r13d, r14d
    r13 = t392;

    // 0x140215c3c: adc esi, 0
    rsi = t393;

    // 0x140215c49: mov r9, qword ptr [rbp - 0x10]
    r9 = v10052;

    // 0x140215c51: sub esi, r13d
    rsi = t394;

    // 0x140215c54: add esi, 0xd296a6
    rsi = t395;

    // 0x140215c5a: shl rsi, 0x27
    rsi = t396;

    // 0x140215c5e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9570;

    // 0x140215c62: sub rax, rdx
    rax = t397;

    // 0x140215c65: add rax, rsi
    rax = t398;

    // 0x140215c6c: imul rax, r8
    rax = t399;

    // 0x140215c70: add rax, rdx
    rax = t400;

    // 0x140215c78: mov rax, qword ptr [rbp - 0x48]
    rax = v9596;

    // 0x140215c7c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9611;

    // 0x140215c80: sub rsi, rax
    rsi = t401;

    // 0x140215c83: imul rsi, r8
    rsi = t402;

    // 0x140215c87: add rsi, rax
    rsi = t403;

    // 0x140215c92: mov rax, qword ptr [rbp - 0x68]
    rax = v9624;

    // 0x140215c96: sub r10, rax
    r10 = v9796;

    // 0x140215c99: imul r10, r8
    r10 = t404;

    // 0x140215c9d: add r10, rax
    r10 = v10789;

    // 0x140215ca8: mov eax, edx
    rax = t405;

    // 0x140215caa: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9637;

    // 0x140215cae: sub rax, rdx
    rax = t406;

    // 0x140215cb1: imul rax, r8
    rax = t407;

    // 0x140215cb5: add rax, rdx
    rax = t408;

    // 0x140215cc0: mov eax, dword ptr [rbp - 0x18]
    rax = t409;

    // 0x140215cc3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9650;

    // 0x140215cc7: sub rax, rdx
    rax = t410;

    // 0x140215cca: imul rax, r8
    rax = t411;

    // 0x140215cce: add rax, rdx
    rax = t412;

    // 0x140215ce3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9137;

    // 0x140215ce7: xor rax, rsi
    rax = t413;

    // 0x140215cea: sub rax, rcx
    rax = t414;

    // 0x140215cf7: add rdx, rax
    rdx = t415;

    // 0x140215cfa: imul rdx, r8
    rdx = t416;

    // 0x140215cfe: add rdx, rcx
    rdx = t417;

    // 0x140215d09: mov eax, esi
    rax = t418;

    // 0x140215d0b: not al
    rax = t419;

    // 0x140215d0d: or al, byte ptr [rbp - 1]
    rax = t420;

    // 0x140215d10: movzx eax, al
    rax = t421;

    // 0x140215d13: and eax, 1
    rax = t422;

    // 0x140215d16: or rax, r15
    rax = t423;

    // 0x140215d23: imul rax, rcx
    rax = t424;

    // 0x140215d27: add rax, qword ptr [rbp - 0x30]
    rax = t425;

    // 0x140215d35: add rdx, rax
    rdx = t426;

    // 0x140215d38: add rdx, rdi
    rdx = t427;

    // 0x140215d3f: pop rbp
    rbp = v7982;

    // 0x1403c5f46: mov rsp, r12
    rsp = v9017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10725;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10760;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10793;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10829;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10865;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10917;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v11081;

    // 0x1401b0888: mov rdi, rcx
    rdi = v11025;

    // 0x1401b0895: mov rdx, rcx
    rdx = v11025;

    // 0x1401b0898: imul rdx, rax
    rdx = t428;

    // 0x1401b089c: mov rbx, rdx
    rbx = v11155;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t429;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v11155;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t430;

    // 0x1401b08aa: shr rbx, cl
    rbx = t431;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t432;

    // 0x1401b08b0: imul rbx, rax
    rbx = t433;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t434;

    // 0x1401b08c1: imul rax, rbx
    rax = t435;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t436;

    // 0x1401b08d2: xor rcx, rax
    rcx = t437;

    // 0x1401b08df: imul rax, rbx
    rax = t438;

    // 0x1401b08ed: xor r8, rax
    r8 = t439;

    // 0x1401b08fa: imul rax, rbx
    rax = t440;

    // 0x1401b0905: sub r9, rax
    r9 = t441;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fef50;

    // 0x1403fee73: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x1403fee78;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t484;
    *(uint8_t*)0x7fff001fef3e = t485;
    *(uint8_t*)0x7fff001fef3d = t486;
    *(uint8_t*)0x7fff001fef3c = t487;
    *(uint8_t*)0x7fff001fef3b = t488;
    *(uint8_t*)0x7fff001fef3a = t489;
    *(uint8_t*)0x7fff001fef39 = t490;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t491;
    *(uint8_t*)0x7fff001fef46 = t492;
    *(uint8_t*)0x7fff001fef45 = t493;
    *(uint8_t*)0x7fff001fef44 = t494;
    *(uint8_t*)0x7fff001fef43 = t495;
    *(uint8_t*)0x7fff001fef42 = t496;
    *(uint8_t*)0x7fff001fef41 = t497;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t498;
    *(uint8_t*)0x7fff001fef66 = t499;
    *(uint8_t*)0x7fff001fef65 = t500;
    *(uint8_t*)0x7fff001fef64 = t501;
    *(uint8_t*)0x7fff001fef63 = t502;
    *(uint8_t*)0x7fff001fef62 = t503;
    *(uint8_t*)0x7fff001fef61 = t504;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t505;
    *(uint8_t*)0x7fff001fef96 = t506;
    *(uint8_t*)0x7fff001fef95 = t507;
    *(uint8_t*)0x7fff001fef94 = t508;
    *(uint8_t*)0x7fff001fef93 = t509;
    *(uint8_t*)0x7fff001fef92 = t510;
    *(uint8_t*)0x7fff001fef91 = t511;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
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

    // 0x1403fee82: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413b2dc1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413b2dcf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1413b2de4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1401a7b02: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401a7b36: cmp rsi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401a7b3f: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2824;

    // 0x1401a7bc8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3008;

    // 0x1401a7bfe: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2995;

    // 0x1401a7c0f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3099;

    // 0x1401a7c5b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3193;

    // 0x1401a7c7a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3226;

    // 0x1401a7c88: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9d07dc86ec802a28;

    // 0x1401a7c9f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfe8dfa33fdbf8566;

    // 0x1401a7ca5: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1401a7cb2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfe8dfa33fdbf8565;

    // 0x1401a7cd6: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v2820;

    // 0x1401a7ce0: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3347;

    // 0x1401a7ceb: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t526;
    *(uint8_t*)0x7fff001fedb6 = t527;
    *(uint8_t*)0x7fff001fedb5 = t528;
    *(uint8_t*)0x7fff001fedb4 = t529;
    *(uint8_t*)0x7fff001fedb3 = t530;
    *(uint8_t*)0x7fff001fedb2 = t531;
    *(uint8_t*)0x7fff001fedb1 = t532;
    *(uint64_t*)0x7fff001fedb0 = v3360;

    // 0x1401a7cfd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3375;

    // 0x1401a7d08: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3388;

    // 0x1401a7d16: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t533;
    *(uint8_t*)0x7fff001fed6e = t534;
    *(uint8_t*)0x7fff001fed6d = t535;
    *(uint8_t*)0x7fff001fed6c = t536;
    *(uint8_t*)0x7fff001fed6b = t537;
    *(uint8_t*)0x7fff001fed6a = t538;
    *(uint8_t*)0x7fff001fed69 = t539;
    *(uint64_t*)0x7fff001fed68 = v3401;

    // 0x1401a7d24: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t540;
    *(uint8_t*)0x7fff001fed4e = t541;
    *(uint8_t*)0x7fff001fed4d = t542;
    *(uint8_t*)0x7fff001fed4c = t543;
    *(uint8_t*)0x7fff001fed4b = t544;
    *(uint8_t*)0x7fff001fed4a = t545;
    *(uint8_t*)0x7fff001fed49 = t546;
    *(uint64_t*)0x7fff001fed48 = v3414;

    // 0x1401a7d32: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t547;
    *(uint8_t*)0x7fff001fed3e = t548;
    *(uint8_t*)0x7fff001fed3d = t549;
    *(uint8_t*)0x7fff001fed3c = t550;
    *(uint8_t*)0x7fff001fed3b = t551;
    *(uint8_t*)0x7fff001fed3a = t552;
    *(uint8_t*)0x7fff001fed39 = t553;
    *(uint64_t*)0x7fff001fed38 = v3427;

    // 0x1401a7d40: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3440;

    // 0x1401a7d47: mov dword ptr [rcx + rdx], r8d
    *(uint8_t*)0x7fff001fed8b = t544;
    *(uint8_t*)0x7fff001fed8a = t545;
    *(uint8_t*)0x7fff001fed89 = t546;
    *(uint32_t*)0x7fff001fed88 = t554;

    // 0x1401a7d4e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2880;

    // 0x1401a7d63: cmp rcx, r13
    *(bytes<0>*)<sym> = v3477;

    // 0x1401a7d9a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t555;
    *(uint8_t*)0x7fff001fed56 = t556;
    *(uint8_t*)0x7fff001fed55 = t557;
    *(uint8_t*)0x7fff001fed54 = t558;
    *(uint8_t*)0x7fff001fed53 = t559;
    *(uint8_t*)0x7fff001fed52 = t560;
    *(uint8_t*)0x7fff001fed51 = t561;
    *(uint64_t*)0x7fff001fed50 = v3564;

    // 0x1401a7db5: cmp rcx, rsi
    *(bytes<0>*)<sym> = t562;

    // 0x1401a7db8: mov esi, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x1401a7dbb: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t564;
    *(uint8_t*)0x7fff001fed96 = t565;
    *(uint8_t*)0x7fff001fed95 = t566;
    *(uint8_t*)0x7fff001fed94 = t567;
    *(uint8_t*)0x7fff001fed93 = t568;
    *(uint8_t*)0x7fff001fed92 = t569;
    *(uint8_t*)0x7fff001fed91 = t570;
    *(uint64_t*)0x7fff001fed90 = v3597;

    // 0x1401a7dc2: adc esi, 0
    *(bytes<0>*)<sym> = t571;

    // 0x1401a7dc5: mov dword ptr [rdx + rax], r9d
    *(uint8_t*)0x7fff001fed8b = t537;
    *(uint8_t*)0x7fff001fed8a = t538;
    *(uint8_t*)0x7fff001fed89 = t539;
    *(uint32_t*)0x7fff001fed88 = t572;

    // 0x1401a7dd6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t573;
    *(uint8_t*)0x7fff001fedee = t574;
    *(uint8_t*)0x7fff001feded = t575;
    *(uint8_t*)0x7fff001fedec = t576;
    *(uint8_t*)0x7fff001fedeb = t577;
    *(uint8_t*)0x7fff001fedea = t578;
    *(uint8_t*)0x7fff001fede9 = t579;
    *(uint64_t*)0x7fff001fede8 = v3658;

    // 0x1401a7ddd: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3215;

    // 0x1401a7dee: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t580;
    *(uint8_t*)0x7fff001fee26 = t581;
    *(uint8_t*)0x7fff001fee25 = t582;
    *(uint8_t*)0x7fff001fee24 = t583;
    *(uint8_t*)0x7fff001fee23 = t584;
    *(uint8_t*)0x7fff001fee22 = t585;
    *(uint8_t*)0x7fff001fee21 = t586;
    *(uint64_t*)0x7fff001fee20 = v3698;

    // 0x1401a7e00: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedab = v3636;
    *(uint8_t*)0x7fff001fedaa = v3637;
    *(uint8_t*)0x7fff001feda9 = v3638;
    *(uint64_t*)0x7fff001feda8 = v3737;

    // 0x1401a7e1a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t587;
    *(uint8_t*)0x7fff001fedf6 = t588;
    *(uint8_t*)0x7fff001fedf5 = t589;
    *(uint8_t*)0x7fff001fedf4 = t590;
    *(uint8_t*)0x7fff001fedf3 = t591;
    *(uint8_t*)0x7fff001fedf2 = t592;
    *(uint8_t*)0x7fff001fedf1 = t593;
    *(uint64_t*)0x7fff001fedf0 = v3768;

    // 0x1401a7e32: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t594;
    *(uint8_t*)0x7fff001feda6 = t595;
    *(uint8_t*)0x7fff001feda5 = t596;
    *(uint8_t*)0x7fff001feda4 = t597;
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint64_t*)0x7fff001feda0 = v3595;

    // 0x1401a7e4c: cmp rax, 1
    *(bytes<0>*)<sym> = t601;

    // 0x1401a7e50: adc edi, -1
    *(bytes<0>*)<sym> = t602;

    // 0x1401a7e53: sub edi, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x1401a7e59: cmp rcx, rax
    *(bytes<0>*)<sym> = t604;

    // 0x1401a7e5c: adc edi, 0
    *(bytes<0>*)<sym> = t605;

    // 0x1401a7f03: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t606;
    *(uint8_t*)0x7fff001fee0e = t607;
    *(uint8_t*)0x7fff001fee0d = t608;
    *(uint8_t*)0x7fff001fee0c = t609;
    *(uint8_t*)0x7fff001fee0b = t610;
    *(uint8_t*)0x7fff001fee0a = t611;
    *(uint8_t*)0x7fff001fee09 = t612;
    *(uint64_t*)0x7fff001fee08 = v4039;

    // 0x1401a7f52: cmp r11, rdx
    *(bytes<0>*)<sym> = t613;

    // 0x1401a7f58: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4210;

    // 0x1401a7f60: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v4223;

    // 0x1401a7f71: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v4257;

    // 0x1401a7f7c: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = t614;

    // 0x1401a7f89: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t615;
    *(uint8_t*)0x7fff001fede6 = t616;
    *(uint8_t*)0x7fff001fede5 = t617;
    *(uint8_t*)0x7fff001fede4 = t618;
    *(uint8_t*)0x7fff001fede3 = t619;
    *(uint8_t*)0x7fff001fede2 = t620;
    *(uint8_t*)0x7fff001fede1 = t621;
    *(uint64_t*)0x7fff001fede0 = v3932;

    // 0x1401a8043: cmp r8, rdx
    *(bytes<0>*)<sym> = t622;

    // 0x1401a8046: adc r11d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t623;

    // 0x1401a8054: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t624;
    *(uint8_t*)0x7fff001fed86 = t625;
    *(uint8_t*)0x7fff001fed85 = t626;
    *(uint8_t*)0x7fff001fed84 = t627;
    *(uint8_t*)0x7fff001fed83 = t628;
    *(uint8_t*)0x7fff001fed82 = t629;
    *(uint8_t*)0x7fff001fed81 = t630;
    *(uint64_t*)0x7fff001fed80 = v4525;

    // 0x1401a805b: mov qword ptr [rax + r9], r11
    *(uint8_t*)0x7fff001fed8f = t624;
    *(uint8_t*)0x7fff001fed8e = t625;
    *(uint8_t*)0x7fff001fed8d = t626;
    *(uint8_t*)0x7fff001fed8c = t627;
    *(uint8_t*)0x7fff001fed8b = t628;
    *(uint8_t*)0x7fff001fed8a = t629;
    *(uint8_t*)0x7fff001fed89 = t630;
    *(uint64_t*)0x7fff001fed88 = v4525;

    // 0x1401a8066: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401a80a1: mov qword ptr [rdx + r8], rax
    *(uint8_t*)0x7fff001fed8b = v3636;
    *(uint8_t*)0x7fff001fed8a = v3637;
    *(uint8_t*)0x7fff001fed89 = v3638;
    *(uint64_t*)0x7fff001fed88 = v4635;

    // 0x1401a80b7: mov qword ptr [rdx + r15], rbx
    *(uint64_t*)0x7fff001fed88 = v4442;

    // 0x1401a80d4: mov qword ptr [rdx + rsi], rbx
    *(uint64_t*)0x7fff001fed88 = v4442;

    // 0x1401a8115: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401a8128: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401a813b: mov dword ptr [rcx + rax], ebx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1401a816d: and edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t631;

    // 0x1401a8170: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t632;
    *(uint8_t*)0x7fff001fee1e = t633;
    *(uint8_t*)0x7fff001fee1d = t634;
    *(uint8_t*)0x7fff001fee1c = t635;
    *(uint8_t*)0x7fff001fee1b = t636;
    *(uint8_t*)0x7fff001fee1a = t637;
    *(uint8_t*)0x7fff001fee19 = t638;
    *(uint64_t*)0x7fff001fee18 = v4944;

    // 0x1401a818e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4973;

    // 0x1401a81eb: or ecx, r13d
    *(bytes<0>*)<sym> = t639;

    // 0x1401a8225: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t640;
    *(uint8_t*)0x7fff001fedd6 = t641;
    *(uint8_t*)0x7fff001fedd5 = t642;
    *(uint8_t*)0x7fff001fedd4 = t643;
    *(uint8_t*)0x7fff001fedd3 = t644;
    *(uint8_t*)0x7fff001fedd2 = t645;
    *(uint8_t*)0x7fff001fedd1 = t646;
    *(uint64_t*)0x7fff001fedd0 = v5165;

    // 0x1401a823c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t647;
    *(uint8_t*)0x7fff001fedde = t648;
    *(uint8_t*)0x7fff001feddd = t649;
    *(uint8_t*)0x7fff001feddc = t650;
    *(uint8_t*)0x7fff001feddb = t651;
    *(uint8_t*)0x7fff001fedda = t652;
    *(uint8_t*)0x7fff001fedd9 = t653;
    *(uint64_t*)0x7fff001fedd8 = v5204;

    // 0x1401a8354: mov qword ptr [rdi + r11], rcx
    *(uint64_t*)0x7fff001fed88 = v5528;

    // 0x1401a836c: cmp r13, rcx
    *(bytes<0>*)<sym> = t654;

    // 0x1401a8373: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5569;

    // 0x1401a8383: and ecx, r12d
    *(bytes<0>*)<sym> = t655;

    // 0x1401a83be: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t656;
    *(uint8_t*)0x7fff001fede6 = t657;
    *(uint8_t*)0x7fff001fede5 = t658;
    *(uint8_t*)0x7fff001fede4 = t659;
    *(uint8_t*)0x7fff001fede3 = t660;
    *(uint8_t*)0x7fff001fede2 = t661;
    *(uint8_t*)0x7fff001fede1 = t662;
    *(uint64_t*)0x7fff001fede0 = v5653;

    // 0x1401a83cb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5675;

    // 0x1401a83d9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t663;
    *(uint8_t*)0x7fff001fee26 = t664;
    *(uint8_t*)0x7fff001fee25 = t665;
    *(uint8_t*)0x7fff001fee24 = t666;
    *(uint8_t*)0x7fff001fee23 = t667;
    *(uint8_t*)0x7fff001fee22 = t668;
    *(uint8_t*)0x7fff001fee21 = t669;
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x1401a8431: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5805;

    // 0x1401a843b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5825;

    // 0x1401a8503: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6062;

    // 0x1401a850b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6080;

    // 0x1401a8522: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5582;

    // 0x1401a8556: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8a887a906b169fd0;

    // 0x1401a8569: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6198;

    // 0x1401a86c7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4061c4292eac4f31;

    // 0x1401a88be: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = t670;
    *(uint8_t*)0x7fff001fee46 = t671;
    *(uint8_t*)0x7fff001fee45 = t672;
    *(uint8_t*)0x7fff001fee44 = t673;
    *(uint8_t*)0x7fff001fee43 = t674;
    *(uint8_t*)0x7fff001fee42 = t675;
    *(uint8_t*)0x7fff001fee41 = t676;
    *(uint64_t*)0x7fff001fee40 = v6756;

    // 0x1401a88c1: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t677;
    *(uint8_t*)0x7fff001fee4e = t678;
    *(uint8_t*)0x7fff001fee4d = t679;
    *(uint8_t*)0x7fff001fee4c = t680;
    *(uint8_t*)0x7fff001fee4b = t681;
    *(uint8_t*)0x7fff001fee4a = t682;
    *(uint8_t*)0x7fff001fee49 = t683;
    *(uint64_t*)0x7fff001fee48 = v6924;

    // 0x1401a88c5: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t684;
    *(uint8_t*)0x7fff001feece = t685;
    *(uint8_t*)0x7fff001feecd = t686;
    *(uint8_t*)0x7fff001feecc = t687;
    *(uint8_t*)0x7fff001feecb = t688;
    *(uint8_t*)0x7fff001feeca = t689;
    *(uint8_t*)0x7fff001feec9 = t690;
    *(uint64_t*)0x7fff001feec8 = v7200;

    // 0x1401a88cc: mov qword ptr [rdi + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7167;

    // 0x1401a88f1: movzx esi, r15b
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x1401a88f8: and edx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x1401a8907: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t694;
    *(uint8_t*)0x7fff001fef96 = t695;
    *(uint8_t*)0x7fff001fef95 = t696;
    *(uint8_t*)0x7fff001fef94 = t697;
    *(uint8_t*)0x7fff001fef93 = t698;
    *(uint8_t*)0x7fff001fef92 = t699;
    *(uint8_t*)0x7fff001fef91 = t700;
    *(uint64_t*)0x7fff001fef90 = v7335;

    // 0x1401a8923: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t701;
    *(uint8_t*)0x7fff001fef9e = t702;
    *(uint8_t*)0x7fff001fef9d = t703;
    *(uint8_t*)0x7fff001fef9c = t704;
    *(uint8_t*)0x7fff001fef9b = t705;
    *(uint8_t*)0x7fff001fef9a = t706;
    *(uint8_t*)0x7fff001fef99 = t707;
    *(uint64_t*)0x7fff001fef98 = v7370;

    // 0x1401a893e: cmp rax, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t708;

    // 0x1401a894c: adc esi, 0
    *(bytes<0>*)<sym> = t709;

    // 0x1401a89b3: mov qword ptr [rdi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t710;
    *(uint8_t*)0x7fff001fefb6 = t711;
    *(uint8_t*)0x7fff001fefb5 = t712;
    *(uint8_t*)0x7fff001fefb4 = t713;
    *(uint8_t*)0x7fff001fefb3 = t714;
    *(uint8_t*)0x7fff001fefb2 = t715;
    *(uint8_t*)0x7fff001fefb1 = t716;
    *(uint64_t*)0x7fff001fefb0 = v7573;

    // 0x1401a8a23: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v7690;

    // 0x1401a8a65: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t717;
    *(uint8_t*)0x7fff001fefe6 = t718;
    *(uint8_t*)0x7fff001fefe5 = t719;
    *(uint8_t*)0x7fff001fefe4 = t720;
    *(uint8_t*)0x7fff001fefe3 = t721;
    *(uint8_t*)0x7fff001fefe2 = t722;
    *(uint8_t*)0x7fff001fefe1 = t723;
    *(uint64_t*)0x7fff001fefe0 = v7768;

    // 0x1401a8a9b: mov qword ptr [rdi + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t724;
    *(uint8_t*)0x7fff001fefee = t725;
    *(uint8_t*)0x7fff001fefed = t726;
    *(uint8_t*)0x7fff001fefec = t727;
    *(uint8_t*)0x7fff001fefeb = t728;
    *(uint8_t*)0x7fff001fefea = t729;
    *(uint8_t*)0x7fff001fefe9 = t730;
    *(uint64_t*)0x7fff001fefe8 = v7831;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v7986;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t731;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = v7247;
    *(uint8_t*)0x7fff001fede6 = v7248;
    *(uint8_t*)0x7fff001fede5 = v7249;
    *(uint8_t*)0x7fff001fede4 = v7250;
    *(uint8_t*)0x7fff001fede3 = v7251;
    *(uint8_t*)0x7fff001fede2 = v7252;
    *(uint8_t*)0x7fff001fede1 = v7253;
    *(uint8_t*)0x7fff001feddf = v7236;
    *(uint8_t*)0x7fff001fedde = v7237;
    *(uint8_t*)0x7fff001feddd = v7238;
    *(uint8_t*)0x7fff001feddc = v7239;
    *(uint8_t*)0x7fff001feddb = v7240;
    *(uint8_t*)0x7fff001fedda = v7241;
    *(uint8_t*)0x7fff001fedd9 = v7242;
    *(uint128_t*)0x7fff001fedd8 = v8019;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t732;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2143;
    *(uint8_t*)0x7fff001fee16 = v2144;
    *(uint8_t*)0x7fff001fee15 = v2145;
    *(uint8_t*)0x7fff001fee14 = v2146;
    *(uint8_t*)0x7fff001fee13 = v2147;
    *(uint8_t*)0x7fff001fee12 = v2148;
    *(uint8_t*)0x7fff001fee11 = v2149;
    *(uint8_t*)0x7fff001fee0f = v2124;
    *(uint8_t*)0x7fff001fee0e = v2125;
    *(uint8_t*)0x7fff001fee0d = v2126;
    *(uint8_t*)0x7fff001fee0c = v2127;
    *(uint8_t*)0x7fff001fee0b = v2128;
    *(uint8_t*)0x7fff001fee0a = v2129;
    *(uint8_t*)0x7fff001fee09 = v2130;
    *(uint128_t*)0x7fff001fee08 = v8134;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t733;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v2184;
    *(uint8_t*)0x7fff001fee36 = v2185;
    *(uint8_t*)0x7fff001fee35 = v2186;
    *(uint8_t*)0x7fff001fee34 = v2187;
    *(uint8_t*)0x7fff001fee33 = v2188;
    *(uint8_t*)0x7fff001fee32 = v2189;
    *(uint8_t*)0x7fff001fee31 = v2190;
    *(uint8_t*)0x7fff001fee2f = v2165;
    *(uint8_t*)0x7fff001fee2e = v2166;
    *(uint8_t*)0x7fff001fee2d = v2167;
    *(uint8_t*)0x7fff001fee2c = v2168;
    *(uint8_t*)0x7fff001fee2b = v2169;
    *(uint8_t*)0x7fff001fee2a = v2170;
    *(uint8_t*)0x7fff001fee29 = v2171;
    *(uint128_t*)0x7fff001fee28 = v8211;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t734;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = v7258;
    *(uint8_t*)0x7fff001fee66 = v7259;
    *(uint8_t*)0x7fff001fee65 = v7260;
    *(uint8_t*)0x7fff001fee64 = v7261;
    *(uint8_t*)0x7fff001fee63 = v7262;
    *(uint8_t*)0x7fff001fee62 = v7263;
    *(uint8_t*)0x7fff001fee61 = v7264;
    *(uint8_t*)0x7fff001fee5f = v2214;
    *(uint8_t*)0x7fff001fee5e = v2215;
    *(uint8_t*)0x7fff001fee5d = v2216;
    *(uint8_t*)0x7fff001fee5c = v2217;
    *(uint8_t*)0x7fff001fee5b = v2218;
    *(uint8_t*)0x7fff001fee5a = v2219;
    *(uint8_t*)0x7fff001fee59 = v2220;
    *(uint128_t*)0x7fff001fee58 = v8326;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xf0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x3d;
    *(uint128_t*)0x7fff001fee98 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t735;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v2450;
    *(uint8_t*)0x7fff001feec6 = v2451;
    *(uint8_t*)0x7fff001feec5 = v2452;
    *(uint8_t*)0x7fff001feec4 = v2453;
    *(uint8_t*)0x7fff001feec3 = v2454;
    *(uint8_t*)0x7fff001feec2 = v2455;
    *(uint8_t*)0x7fff001feec1 = v2456;
    *(uint8_t*)0x7fff001feec0 = v2457;
    *(uint8_t*)0x7fff001feebf = v2431;
    *(uint8_t*)0x7fff001feebe = v2432;
    *(uint8_t*)0x7fff001feebd = v2433;
    *(uint8_t*)0x7fff001feebc = v2434;
    *(uint8_t*)0x7fff001feebb = v2435;
    *(uint8_t*)0x7fff001feeba = v2436;
    *(uint8_t*)0x7fff001feeb9 = v2437;
    *(uint128_t*)0x7fff001feeb8 = v8555;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t736;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = v2472;
    *(uint8_t*)0x7fff001feed6 = v2473;
    *(uint8_t*)0x7fff001feed5 = v2474;
    *(uint8_t*)0x7fff001feed4 = v2475;
    *(uint8_t*)0x7fff001feed3 = v2476;
    *(uint8_t*)0x7fff001feed2 = v2477;
    *(uint8_t*)0x7fff001feed1 = v2478;
    *(uint8_t*)0x7fff001feecf = v7269;
    *(uint8_t*)0x7fff001feece = v7270;
    *(uint8_t*)0x7fff001feecd = v7271;
    *(uint8_t*)0x7fff001feecc = v7272;
    *(uint8_t*)0x7fff001feecb = v7273;
    *(uint8_t*)0x7fff001feeca = v7274;
    *(uint8_t*)0x7fff001feec9 = v7275;
    *(uint128_t*)0x7fff001feec8 = v8594;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t737;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2494;
    *(uint8_t*)0x7fff001feee6 = v2495;
    *(uint8_t*)0x7fff001feee5 = v2496;
    *(uint8_t*)0x7fff001feee4 = v2497;
    *(uint8_t*)0x7fff001feee3 = v2498;
    *(uint8_t*)0x7fff001feee2 = v2499;
    *(uint8_t*)0x7fff001feee1 = v2500;
    *(uint8_t*)0x7fff001feee0 = v2501;
    *(uint8_t*)0x7fff001feedf = v2483;
    *(uint8_t*)0x7fff001feede = v2484;
    *(uint8_t*)0x7fff001feedd = v2485;
    *(uint8_t*)0x7fff001feedc = v2486;
    *(uint8_t*)0x7fff001feedb = v2487;
    *(uint8_t*)0x7fff001feeda = v2488;
    *(uint8_t*)0x7fff001feed9 = v2489;
    *(uint128_t*)0x7fff001feed8 = v8633;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t738;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v2535;
    *(uint8_t*)0x7fff001fef06 = v2536;
    *(uint8_t*)0x7fff001fef05 = v2537;
    *(uint8_t*)0x7fff001fef04 = v2538;
    *(uint8_t*)0x7fff001fef03 = v2539;
    *(uint8_t*)0x7fff001fef02 = v2540;
    *(uint8_t*)0x7fff001fef01 = v2541;
    *(uint8_t*)0x7fff001feeff = v2524;
    *(uint8_t*)0x7fff001feefe = v2525;
    *(uint8_t*)0x7fff001feefd = v2526;
    *(uint8_t*)0x7fff001feefc = v2527;
    *(uint8_t*)0x7fff001feefb = v2528;
    *(uint8_t*)0x7fff001feefa = v2529;
    *(uint8_t*)0x7fff001feef9 = v2530;
    *(uint128_t*)0x7fff001feef8 = v8710;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t739;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = v7379;
    *(uint8_t*)0x7fff001fef36 = v7380;
    *(uint8_t*)0x7fff001fef35 = v7381;
    *(uint8_t*)0x7fff001fef34 = v7382;
    *(uint8_t*)0x7fff001fef33 = v7383;
    *(uint8_t*)0x7fff001fef32 = v7384;
    *(uint8_t*)0x7fff001fef31 = v7385;
    *(uint8_t*)0x7fff001fef2f = v7344;
    *(uint8_t*)0x7fff001fef2e = v7345;
    *(uint8_t*)0x7fff001fef2d = v7346;
    *(uint8_t*)0x7fff001fef2c = v7347;
    *(uint8_t*)0x7fff001fef2b = v7348;
    *(uint8_t*)0x7fff001fef2a = v7349;
    *(uint8_t*)0x7fff001fef29 = v7350;
    *(uint128_t*)0x7fff001fef28 = v8825;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t740;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v2644;
    *(uint8_t*)0x7fff001fef56 = v2645;
    *(uint8_t*)0x7fff001fef55 = v2646;
    *(uint8_t*)0x7fff001fef54 = v2647;
    *(uint8_t*)0x7fff001fef53 = v2648;
    *(uint8_t*)0x7fff001fef52 = v2649;
    *(uint8_t*)0x7fff001fef51 = v2650;
    *(uint8_t*)0x7fff001fef4f = v7582;
    *(uint8_t*)0x7fff001fef4e = v7583;
    *(uint8_t*)0x7fff001fef4d = v7584;
    *(uint8_t*)0x7fff001fef4c = v7585;
    *(uint8_t*)0x7fff001fef4b = v7586;
    *(uint8_t*)0x7fff001fef4a = v7587;
    *(uint8_t*)0x7fff001fef49 = v7588;
    *(uint128_t*)0x7fff001fef48 = v8902;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0xffffffffffffff980000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a178d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feddf = t741;
    *(uint8_t*)0x7fff001fedde = t742;
    *(uint8_t*)0x7fff001feddd = t743;
    *(uint8_t*)0x7fff001feddc = t744;
    *(uint8_t*)0x7fff001feddb = t745;
    *(uint8_t*)0x7fff001fedda = t746;
    *(uint8_t*)0x7fff001fedd9 = t747;
    *(uint64_t*)0x7fff001fedd8 = v9040;

    // 0x1414a179e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef77 = t748;
    *(uint8_t*)0x7fff001fef76 = t749;
    *(uint8_t*)0x7fff001fef75 = t750;
    *(uint8_t*)0x7fff001fef74 = t751;
    *(uint8_t*)0x7fff001fef73 = t752;
    *(uint8_t*)0x7fff001fef72 = t753;
    *(uint8_t*)0x7fff001fef71 = t754;
    *(uint64_t*)0x7fff001fef70 = v9061;

    // 0x140215717: push rbp
    *(uint8_t*)0x7fff001fedc7 = t755;
    *(uint8_t*)0x7fff001fedc6 = t756;
    *(uint8_t*)0x7fff001fedc5 = t757;
    *(uint8_t*)0x7fff001fedc4 = t758;
    *(uint8_t*)0x7fff001fedc3 = t759;
    *(uint8_t*)0x7fff001fedc2 = t760;
    *(uint8_t*)0x7fff001fedc1 = t761;
    *(uint64_t*)0x7fff001fedc0 = v7982;

    // 0x140215727: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fedb0 = v9122;

    // 0x140215745: cmp r8, rax
    *(bytes<0>*)<sym> = t762;

    // 0x140215748: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fedbf = t763;
    *(uint8_t*)0x7fff001fedbf = t763;

    // 0x140215759: cmp r8, rax
    *(bytes<0>*)<sym> = t764;

    // 0x140215838: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fed8f = t765;
    *(uint8_t*)0x7fff001fed8e = t766;
    *(uint8_t*)0x7fff001fed8d = t767;
    *(uint8_t*)0x7fff001fed8c = t768;
    *(uint8_t*)0x7fff001fed8b = t769;
    *(uint8_t*)0x7fff001fed8a = t770;
    *(uint8_t*)0x7fff001fed89 = t771;
    *(uint64_t*)0x7fff001fed88 = v9135;

    // 0x1402158b3: cmp r13, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x1402158bb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fed77 = t773;
    *(uint8_t*)0x7fff001fed76 = t774;
    *(uint8_t*)0x7fff001fed75 = t775;
    *(uint8_t*)0x7fff001fed74 = t776;
    *(uint8_t*)0x7fff001fed73 = t777;
    *(uint8_t*)0x7fff001fed72 = t778;
    *(uint8_t*)0x7fff001fed71 = t779;
    *(uint64_t*)0x7fff001fed70 = v9570;

    // 0x1402158c4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fedaf = t780;
    *(uint8_t*)0x7fff001fedae = t781;
    *(uint8_t*)0x7fff001fedad = t782;
    *(uint8_t*)0x7fff001fedac = t783;
    *(uint8_t*)0x7fff001fedab = t784;
    *(uint8_t*)0x7fff001fedaa = t785;
    *(uint8_t*)0x7fff001feda9 = t786;
    *(uint64_t*)0x7fff001feda8 = v9583;

    // 0x1402158d0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fed7f = t787;
    *(uint8_t*)0x7fff001fed7e = t788;
    *(uint8_t*)0x7fff001fed7d = t789;
    *(uint8_t*)0x7fff001fed7c = t790;
    *(uint8_t*)0x7fff001fed7b = t791;
    *(uint8_t*)0x7fff001fed7a = t792;
    *(uint8_t*)0x7fff001fed79 = t793;
    *(uint64_t*)0x7fff001fed78 = v9596;

    // 0x1402158e4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fed67 = t794;
    *(uint8_t*)0x7fff001fed66 = t795;
    *(uint8_t*)0x7fff001fed65 = t796;
    *(uint8_t*)0x7fff001fed64 = t797;
    *(uint8_t*)0x7fff001fed63 = t798;
    *(uint8_t*)0x7fff001fed62 = t799;
    *(uint8_t*)0x7fff001fed61 = t800;
    *(uint64_t*)0x7fff001fed60 = v9611;

    // 0x1402158f0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9624;

    // 0x1402158fc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fed87 = t801;
    *(uint8_t*)0x7fff001fed86 = t802;
    *(uint8_t*)0x7fff001fed85 = t803;
    *(uint8_t*)0x7fff001fed84 = t804;
    *(uint8_t*)0x7fff001fed83 = t805;
    *(uint8_t*)0x7fff001fed82 = t806;
    *(uint8_t*)0x7fff001fed81 = t807;
    *(uint64_t*)0x7fff001fed80 = v9637;

    // 0x140215908: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fed6f = t808;
    *(uint8_t*)0x7fff001fed6e = t809;
    *(uint8_t*)0x7fff001fed6d = t810;
    *(uint8_t*)0x7fff001fed6c = t811;
    *(uint8_t*)0x7fff001fed6b = t812;
    *(uint8_t*)0x7fff001fed6a = t813;
    *(uint8_t*)0x7fff001fed69 = t814;
    *(uint64_t*)0x7fff001fed68 = v9650;

    // 0x140215910: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fed9f = t815;
    *(uint8_t*)0x7fff001fed9e = t816;
    *(uint8_t*)0x7fff001fed9d = t817;
    *(uint8_t*)0x7fff001fed9c = t818;
    *(uint8_t*)0x7fff001fed9b = t819;
    *(uint8_t*)0x7fff001fed9a = t820;
    *(uint8_t*)0x7fff001fed99 = t821;
    *(uint64_t*)0x7fff001fed98 = v9663;

    // 0x140215918: mov qword ptr [r10 + r13], rdx
    *(uint8_t*)0x7fff001fefff = t787;
    *(uint8_t*)0x7fff001feffe = t788;
    *(uint8_t*)0x7fff001feffd = t789;
    *(uint8_t*)0x7fff001feffc = t790;
    *(uint8_t*)0x7fff001feffb = t791;
    *(uint8_t*)0x7fff001feffa = t792;
    *(uint8_t*)0x7fff001feff9 = t793;
    *(uint64_t*)0x7fff001feff8 = v9596;

    // 0x140215941: mov qword ptr [rdx + r13], rdi
    *(uint8_t*)0x7fff001feff7 = t808;
    *(uint8_t*)0x7fff001feff6 = t809;
    *(uint8_t*)0x7fff001feff5 = t810;
    *(uint8_t*)0x7fff001feff4 = t811;
    *(uint8_t*)0x7fff001feff3 = t812;
    *(uint8_t*)0x7fff001feff2 = t813;
    *(uint8_t*)0x7fff001feff1 = t814;
    *(uint64_t*)0x7fff001feff0 = v9650;

    // 0x140215966: mov qword ptr [rax + r13], rsi
    *(uint8_t*)0x7fff001fefef = t801;
    *(uint8_t*)0x7fff001fefee = t802;
    *(uint8_t*)0x7fff001fefed = t803;
    *(uint8_t*)0x7fff001fefec = t804;
    *(uint8_t*)0x7fff001fefeb = t805;
    *(uint8_t*)0x7fff001fefea = t806;
    *(uint8_t*)0x7fff001fefe9 = t807;
    *(uint64_t*)0x7fff001fefe8 = v9637;

    // 0x1402159af: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001fefe7 = t822;
    *(uint8_t*)0x7fff001fefe6 = t823;
    *(uint8_t*)0x7fff001fefe5 = t824;
    *(uint8_t*)0x7fff001fefe4 = t825;
    *(uint8_t*)0x7fff001fefe3 = t826;
    *(uint8_t*)0x7fff001fefe2 = t827;
    *(uint8_t*)0x7fff001fefe1 = t828;
    *(uint64_t*)0x7fff001fefe0 = v9815;

    // 0x1402159c3: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v9609;

    // 0x1402159de: mov qword ptr [rax + r13], r10
    *(uint8_t*)0x140377d1f = t829;
    *(uint8_t*)0x140377d1e = t830;
    *(uint8_t*)0x140377d1d = t831;
    *(uint8_t*)0x140377d1c = t832;
    *(uint8_t*)0x140377d1b = t833;
    *(uint8_t*)0x140377d1a = t834;
    *(uint8_t*)0x140377d19 = t835;
    *(uint64_t*)0x140377d18 = v9796;

    // 0x1402159e2: and r11d, ebx
    *(bytes<0>*)<sym> = t836;

    // 0x140215a3a: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001feda7 = t837;
    *(uint8_t*)0x7fff001feda6 = t838;
    *(uint8_t*)0x7fff001feda5 = t839;
    *(uint8_t*)0x7fff001feda4 = t840;
    *(uint8_t*)0x7fff001feda3 = t841;
    *(uint8_t*)0x7fff001feda2 = t842;
    *(uint8_t*)0x7fff001feda1 = t843;
    *(uint64_t*)0x7fff001feda0 = v9137;

    // 0x140215a68: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t844;
    *(uint8_t*)0x7fff001fedb6 = t845;
    *(uint8_t*)0x7fff001fedb5 = t846;
    *(uint8_t*)0x7fff001fedb4 = t847;
    *(uint8_t*)0x7fff001fedb3 = t848;
    *(uint8_t*)0x7fff001fedb2 = t849;
    *(uint8_t*)0x7fff001fedb1 = t850;
    *(uint64_t*)0x7fff001fedb0 = v10052;

    // 0x140215b5a: mov r8d, r13d
    *(bytes<0>*)<sym> = t851;

    // 0x140215b60: and r8d, r13d
    *(bytes<0>*)<sym> = t852;

    // 0x140215ba7: and r15d, r13d
    *(bytes<0>*)<sym> = t853;

    // 0x140215c25: and r14d, 0x1a52d4c
    *(bytes<0>*)<sym> = t854;

    // 0x140215c2f: cmp rax, rdx
    *(bytes<0>*)<sym> = t855;

    // 0x140215c36: or r13d, r14d
    *(bytes<0>*)<sym> = t856;

    // 0x140215c39: cmp rdx, r9
    *(bytes<0>*)<sym> = t857;

    // 0x140215c3c: adc esi, 0
    *(bytes<0>*)<sym> = t858;

    // 0x140215c4d: mov qword ptr [rdx + rbx], r9
    *(uint8_t*)0x7fff001fefa7 = t859;
    *(uint8_t*)0x7fff001fefa6 = t860;
    *(uint8_t*)0x7fff001fefa5 = t861;
    *(uint8_t*)0x7fff001fefa4 = t862;
    *(uint8_t*)0x7fff001fefa3 = t863;
    *(uint8_t*)0x7fff001fefa2 = t864;
    *(uint8_t*)0x7fff001fefa1 = t865;
    *(uint64_t*)0x7fff001fefa0 = v10654;

    // 0x140215c51: sub esi, r13d
    *(bytes<0>*)<sym> = t866;

    // 0x140215c54: add esi, 0xd296a6
    *(bytes<0>*)<sym> = t867;

    // 0x140215c68: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001feddf = t868;
    *(uint8_t*)0x7fff001fedde = t869;
    *(uint8_t*)0x7fff001feddd = t870;
    *(uint8_t*)0x7fff001feddc = t871;
    *(uint8_t*)0x7fff001feddb = t872;
    *(uint8_t*)0x7fff001fedda = t873;
    *(uint8_t*)0x7fff001fedd9 = t874;
    *(uint64_t*)0x7fff001fedd8 = v10505;

    // 0x140215c73: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fede7 = t875;
    *(uint8_t*)0x7fff001fede6 = t876;
    *(uint8_t*)0x7fff001fede5 = t877;
    *(uint8_t*)0x7fff001fede4 = t878;
    *(uint8_t*)0x7fff001fede3 = t879;
    *(uint8_t*)0x7fff001fede2 = t880;
    *(uint8_t*)0x7fff001fede1 = t881;
    *(uint64_t*)0x7fff001fede0 = v10725;

    // 0x140215c8a: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001fee67 = t882;
    *(uint8_t*)0x7fff001fee66 = t883;
    *(uint8_t*)0x7fff001fee65 = t884;
    *(uint8_t*)0x7fff001fee64 = t885;
    *(uint8_t*)0x7fff001fee63 = t886;
    *(uint8_t*)0x7fff001fee62 = t887;
    *(uint8_t*)0x7fff001fee61 = t888;
    *(uint64_t*)0x7fff001fee60 = v10760;

    // 0x140215ca0: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001feecf = t889;
    *(uint8_t*)0x7fff001feece = t890;
    *(uint8_t*)0x7fff001feecd = t891;
    *(uint8_t*)0x7fff001feecc = t892;
    *(uint8_t*)0x7fff001feecb = t893;
    *(uint8_t*)0x7fff001feeca = t894;
    *(uint8_t*)0x7fff001feec9 = t895;
    *(uint64_t*)0x7fff001feec8 = v10793;

    // 0x140215ca8: mov eax, edx
    *(bytes<0>*)<sym> = t896;

    // 0x140215cb8: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef2f = t897;
    *(uint8_t*)0x7fff001fef2e = t898;
    *(uint8_t*)0x7fff001fef2d = t899;
    *(uint8_t*)0x7fff001fef2c = t900;
    *(uint8_t*)0x7fff001fef2b = t901;
    *(uint8_t*)0x7fff001fef2a = t902;
    *(uint8_t*)0x7fff001fef29 = t903;
    *(uint64_t*)0x7fff001fef28 = v10829;

    // 0x140215cc0: mov eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t904;

    // 0x140215cd1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef37 = t905;
    *(uint8_t*)0x7fff001fef36 = t906;
    *(uint8_t*)0x7fff001fef35 = t907;
    *(uint8_t*)0x7fff001fef34 = t908;
    *(uint8_t*)0x7fff001fef33 = t909;
    *(uint8_t*)0x7fff001fef32 = t910;
    *(uint8_t*)0x7fff001fef31 = t911;
    *(uint64_t*)0x7fff001fef30 = v10865;

    // 0x140215d01: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fef4f = t912;
    *(uint8_t*)0x7fff001fef4e = t913;
    *(uint8_t*)0x7fff001fef4d = t914;
    *(uint8_t*)0x7fff001fef4c = t915;
    *(uint8_t*)0x7fff001fef4b = t916;
    *(uint8_t*)0x7fff001fef4a = t917;
    *(uint8_t*)0x7fff001fef49 = t918;
    *(uint64_t*)0x7fff001fef48 = v10917;

    // 0x140215d09: mov eax, esi
    *(bytes<0>*)<sym> = t919;

    // 0x140215d10: movzx eax, al
    *(bytes<0>*)<sym> = t920;
    *(bytes<0>*)<sym> = t921;

    // 0x140215d13: and eax, 1
    *(bytes<0>*)<sym> = t922;

    // 0x1403c5f49: call 0x14038d18e
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x3c;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = 0x1403c5f4e;

    // 0x1403c5f56: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x40;
    *(uint8_t*)0x7fff001fef92 = 0x3c;
    *(uint8_t*)0x7fff001fef91 = 0x5f;
    *(uint64_t*)0x7fff001fef90 = 0x1403c5f5a;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fef8f = t923;
    *(uint8_t*)0x7fff001fef8e = t924;
    *(uint8_t*)0x7fff001fef8d = t925;
    *(uint8_t*)0x7fff001fef8c = t926;
    *(uint8_t*)0x7fff001fef8b = t927;
    *(uint8_t*)0x7fff001fef8a = t928;
    *(uint8_t*)0x7fff001fef89 = t929;
    *(uint64_t*)0x7fff001fef88 = v11045;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fef87 = t930;
    *(uint8_t*)0x7fff001fef86 = t931;
    *(uint8_t*)0x7fff001fef85 = t932;
    *(uint8_t*)0x7fff001fef84 = t933;
    *(uint8_t*)0x7fff001fef83 = t934;
    *(uint8_t*)0x7fff001fef82 = t935;
    *(uint8_t*)0x7fff001fef81 = t936;
    *(uint64_t*)0x7fff001fef80 = v11077;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fef7f = t937;
    *(uint8_t*)0x7fff001fef7e = t938;
    *(uint8_t*)0x7fff001fef7d = t939;
    *(uint8_t*)0x7fff001fef7c = t940;
    *(uint8_t*)0x7fff001fef7b = t941;
    *(uint8_t*)0x7fff001fef7a = t942;
    *(uint8_t*)0x7fff001fef79 = t943;
    *(uint64_t*)0x7fff001fef78 = v11075;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x1;
    *(uint8_t*)0x7fff001fef53 = 0x40;
    *(uint8_t*)0x7fff001fef52 = 0x1b;
    *(uint8_t*)0x7fff001fef51 = 0x9;
    *(uint64_t*)0x7fff001fef50 = 0x1401b090d;

    // 0xbaca876031bc1688: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t944;
    *(uint8_t*)0xd4a5bcf87450c4aa = t944;

    // 0xbaca876031bc168a: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t945;
    *(uint8_t*)0xd4a5bcf87450c4aa = t945;

    // 0xbaca876031bc168c: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t946;
    *(uint8_t*)0xd4a5bcf87450c4aa = t946;

    // 0xbaca876031bc168e: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t947;
    *(uint8_t*)0xd4a5bcf87450c4aa = t947;

    // 0xbaca876031bc1690: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t948;
    *(uint8_t*)0xd4a5bcf87450c4aa = t948;

    // 0xbaca876031bc1692: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t949;
    *(uint8_t*)0xd4a5bcf87450c4aa = t949;

    // 0xbaca876031bc1694: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t950;
    *(uint8_t*)0xd4a5bcf87450c4aa = t950;

    // 0xbaca876031bc1696: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t951;
    *(uint8_t*)0xd4a5bcf87450c4aa = t951;

    // 0xbaca876031bc1698: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t952;
    *(uint8_t*)0xd4a5bcf87450c4aa = t952;

    // 0xbaca876031bc169a: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t953;
    *(uint8_t*)0xd4a5bcf87450c4aa = t953;

    // 0xbaca876031bc169c: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t954;
    *(uint8_t*)0xd4a5bcf87450c4aa = t954;

    // 0xbaca876031bc169e: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t955;
    *(uint8_t*)0xd4a5bcf87450c4aa = t955;

    // 0xbaca876031bc16a0: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t956;
    *(uint8_t*)0xd4a5bcf87450c4aa = t956;

    // 0xbaca876031bc16a2: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t957;
    *(uint8_t*)0xd4a5bcf87450c4aa = t957;

    // 0xbaca876031bc16a4: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t958;
    *(uint8_t*)0xd4a5bcf87450c4aa = t958;

    // 0xbaca876031bc16a6: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t959;
    *(uint8_t*)0xd4a5bcf87450c4aa = t959;

    // 0xbaca876031bc16a8: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t960;
    *(uint8_t*)0xd4a5bcf87450c4aa = t960;

    // 0xbaca876031bc16aa: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t961;
    *(uint8_t*)0xd4a5bcf87450c4aa = t961;

    // 0xbaca876031bc16ac: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t962;
    *(uint8_t*)0xd4a5bcf87450c4aa = t962;

    // 0xbaca876031bc16ae: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t963;
    *(uint8_t*)0xd4a5bcf87450c4aa = t963;

    // 0xbaca876031bc16b0: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t964;
    *(uint8_t*)0xd4a5bcf87450c4aa = t964;

    // 0xbaca876031bc16b2: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t965;
    *(uint8_t*)0xd4a5bcf87450c4aa = t965;

    // 0xbaca876031bc16b4: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t966;
    *(uint8_t*)0xd4a5bcf87450c4aa = t966;

    // 0xbaca876031bc16b6: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t967;
    *(uint8_t*)0xd4a5bcf87450c4aa = t967;

    // 0xbaca876031bc16b8: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t968;
    *(uint8_t*)0xd4a5bcf87450c4aa = t968;

    // 0xbaca876031bc16ba: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t969;
    *(uint8_t*)0xd4a5bcf87450c4aa = t969;

    // 0xbaca876031bc16bc: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t970;
    *(uint8_t*)0xd4a5bcf87450c4aa = t970;

    // 0xbaca876031bc16be: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t971;
    *(uint8_t*)0xd4a5bcf87450c4aa = t971;

    // 0xbaca876031bc16c0: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t972;
    *(uint8_t*)0xd4a5bcf87450c4aa = t972;

    // 0xbaca876031bc16c2: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t973;
    *(uint8_t*)0xd4a5bcf87450c4aa = t973;

    // 0xbaca876031bc16c4: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t974;
    *(uint8_t*)0xd4a5bcf87450c4aa = t974;

    // 0xbaca876031bc16c6: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t975;
    *(uint8_t*)0xd4a5bcf87450c4aa = t975;

    // 0xbaca876031bc16c8: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t976;
    *(uint8_t*)0xd4a5bcf87450c4aa = t976;

    // 0xbaca876031bc16ca: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t977;
    *(uint8_t*)0xd4a5bcf87450c4aa = t977;

    // 0xbaca876031bc16cc: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t978;
    *(uint8_t*)0xd4a5bcf87450c4aa = t978;

    // 0xbaca876031bc16ce: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t979;
    *(uint8_t*)0xd4a5bcf87450c4aa = t979;

    // 0xbaca876031bc16d0: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t980;
    *(uint8_t*)0xd4a5bcf87450c4aa = t980;

    // 0xbaca876031bc16d2: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t981;
    *(uint8_t*)0xd4a5bcf87450c4aa = t981;

    // 0xbaca876031bc16d4: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t982;
    *(uint8_t*)0xd4a5bcf87450c4aa = t982;

    // 0xbaca876031bc16d6: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t983;
    *(uint8_t*)0xd4a5bcf87450c4aa = t983;

    // 0xbaca876031bc16d8: add byte ptr [rax], al
    *(uint8_t*)0xd4a5bcf87450c4aa = t984;
    *(uint8_t*)0xd4a5bcf87450c4aa = t984;
```
