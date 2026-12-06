# Devirtualized pseudocode — chain bdll_1803d6465

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d6465` |
| seed | `0x9b45eeebc8c42223` |
| insns_emulated | `1379` |
| expected_insns | `1278` |
| halt_reason | `cpu_fault=3 (disasm='loopne 0x52' va=0x50)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1216 |
| raw mem_writes | 1314 |
| stmts after lifting | 2530 |
| constant-only writes before fold | 1123 |
| constant-only writes after fold  | 1123 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 690 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x50
   rcx = 0x0
   rdx = 0x7fff001ff120
   r12 = 0x600000000400
   r13 = 0x7fff001ff030
   rsp = 0x7fff001feff8
   rip = 0x50
```

## CSE common sub-expressions

```
    t1 = (v3339 ^ v3337)
    t2 = (v3341 * v3337)
    t3 = (v3352 >> 0x3c)
    t4 = (v3361 >> 0x20)
    t5 = (v3363 >> (zext<64>(extract<7:0>(v3354)) & 0x3f))
    t6 = (v3370 ^ v3348)
    t7 = (v3386 ^ v3384)
    t8 = (v3388 * v3384)
    t9 = (v3399 >> 0x3c)
   t10 = (v3408 >> 0x20)
   t11 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
   t12 = (v3377 * v3337)
   t13 = (v3417 ^ v3395)
   t14 = (v3428 * v3384)
   t15 = (v3424 ^ v3435)
   t16 = (v3448 ^ v3446)
   t17 = (v3450 * v3446)
   t18 = (v3461 >> 0x3c)
   t19 = (v3470 >> 0x20)
   t20 = (v3472 >> (zext<64>(extract<7:0>(v3463)) & 0x3f))
   t21 = (v3486 ^ v3439)
   t22 = (v3479 ^ v3457)
   t23 = (v3495 * v3446)
   t24 = (v3502 ^ v3435)
   t25 = (v3513 ^ v3506)
   t26 = (v3515 | v3488)
   t27 = concat(extract<63:8>(v3562), ((v3567 == 1) ? 0x1 : 0x0))
   t28 = (v3573 ^ v3571)
   t29 = (v3575 * v3571)
   t30 = (v3586 >> 0x3c)
   t31 = (v3597 >> 0x20)
   t32 = (v3599 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t33 = concat(extract<63:8>(v3562), (((v3567 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v3606 ^ v3582)
   t35 = (v3620 * v3571)
   t36 = (v3627 ^ v3435)
   t37 = concat(0x0, ((v3653 == 1) ? 0x1 : 0x0))
   t38 = (v3335 ^ v3659)
   t39 = (v3661 * v3659)
   t40 = (v3672 >> 0x3c)
   t41 = (v3681 >> 0x20)
   t42 = (v3683 >> (zext<64>(extract<7:0>(v3674)) & 0x3f))
   t43 = zext<?>(v3698)
   t44 = zext<?>(v3701)
   t45 = (v3690 ^ v3668)
   t46 = (v3720 * v3659)
   t47 = (v3727 ^ v3435)
   t48 = (v3757 - v3749)
   t49 = (v3767 + v3759)
   t50 = (v3769 * v3702)
   t51 = (v3783 - v3777)
   t52 = (v3803 ^ v3801)
   t53 = (v3805 * v3801)
   t54 = (v3816 >> 0x3c)
   t55 = (v3825 >> 0x20)
   t56 = (v3827 >> (zext<64>(extract<7:0>(v3818)) & 0x3f))
   t57 = (v3834 ^ v3812)
   t58 = (v3850 ^ v3848)
   t59 = (v3852 * v3848)
   t60 = (v3863 >> 0x3c)
   t61 = (v3872 >> 0x20)
   t62 = (v3874 >> (zext<64>(extract<7:0>(v3865)) & 0x3f))
   t63 = (v3841 * v3801)
   t64 = (v3881 ^ v3859)
   t65 = (v3892 * v3848)
   t66 = (v3888 ^ v3899)
   t67 = (v3912 ^ v3910)
   t68 = (v3914 * v3910)
   t69 = (v3925 >> 0x3c)
   t70 = (v3934 >> 0x20)
   t71 = (v3936 >> (zext<64>(extract<7:0>(v3927)) & 0x3f))
   t72 = (v3950 ^ v3903)
   t73 = (v3943 ^ v3921)
   t74 = (v3959 * v3910)
   t75 = (v3966 ^ v3899)
   t76 = (v3977 ^ v3970)
   t77 = (v3979 | v3952)
   t78 = (v3995 ^ v3993)
   t79 = (v3997 * v3993)
   t80 = (v4008 >> 0x3c)
   t81 = (v4017 >> 0x20)
   t82 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t83 = (v4026 ^ v4004)
   t84 = (v4033 * v3993)
   t85 = (v4040 ^ v3899)
   t86 = (v4051 ^ v4044)
   t87 = (v4053 | v3986)
   t88 = concat(0x0, ((v4100 == 1) ? 0x1 : 0x0))
   t89 = (v4106 ^ v4104)
   t90 = (v4108 * v4104)
   t91 = (v4119 >> 0x3c)
   t92 = (v4128 >> 0x20)
   t93 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t94 = (v4137 ^ v4115)
   t95 = (v4144 * v4104)
   t96 = (v4151 ^ v3899)
   t97 = (v4162 - v3749)
   t98 = (v4164 - v3777)
   t99 = (v4172 - v4084)
  t100 = (v4188 + v4180)
  t101 = (v4211 + v3777)
  t102 = (v4219 + v4084)
  t103 = (v4235 + v4227)
  t104 = zext<?>(v4247)
  t105 = (v4190 * v4248)
  t106 = (v4237 + v4255)
  t107 = (v4299 + v4259)
  t108 = (v4326 - v3799)
  t109 = (v4269 - v3799)
  t110 = (v4549 | v4556)
  t111 = (v4558 | v4538)
  t112 = (v4565 * v4519)
  t113 = (v4572 + v3799)
  t114 = (v4622 - v4618)
  t115 = (v4671 * v4556)
  t116 = (v4646 + v4679)
  t117 = (v4693 - v4685)
  t118 = (v4155 - v4685)
  t119 = (v4703 - v4713)
  t120 = (v4725 + v4717)
  t121 = (v4727 * v4248)
  t122 = (v4739 | v4711)
  t123 = (v4780 * v4683)
  t124 = (v4683 | v4741)
  t125 = (v4638 * v4792)
  t126 = (v4799 + v4630)
  t127 = (v4848 - v4510)
  t128 = (v4850 - v4844)
  t129 = (v4866 + v4858)
  t130 = (v4868 * v4792)
  t131 = (v4890 + v4876)
  t132 = (v4926 * v4919)
  t133 = (v4932 + v4928)
  t134 = (v4934 * v4286)
  t135 = (v4679 + v4650)
  t136 = (v4957 + v4713)
  t137 = (v4973 + v4965)
  t138 = (v4975 + v4735)
  t139 = (v5004 + v3731)
  t140 = (v4770 - v4788)
  t141 = (v5045 + v5037)
  t142 = (v5047 * v4741)
  t143 = (v5059 + v4788)
  t144 = (v5067 + v5055)
  t145 = (v5083 + v5075)
  t146 = (v5085 + v4307)
  t147 = (v5146 - v5140)
  t148 = concat(0x0, ((v5178 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0))
  t150 = (v5218 ^ v5216)
  t151 = (v5220 * v5216)
  t152 = (v5231 >> 0x3c)
  t153 = (v5240 >> 0x20)
  t154 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
  t155 = (v5148 * v5214)
  t156 = (v5249 ^ v5227)
  t157 = (v5260 * v5216)
  t158 = (v5273 ^ v5271)
  t159 = (v5275 * v5271)
  t160 = (v5286 >> 0x3c)
  t161 = (v5295 >> 0x20)
  t162 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
  t163 = (v5304 ^ v5282)
  t164 = (v5311 * v5271)
  t165 = (v5318 ^ v5267)
  t166 = (v5329 ^ v5322)
  t167 = (v5340 ^ v5338)
  t168 = (v5342 * v5338)
  t169 = (v5353 >> 0x3c)
  t170 = (v5362 >> 0x20)
  t171 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
  t172 = (v5371 ^ v5349)
  t173 = (v5378 * v5338)
  t174 = (v5385 ^ v5267)
  t175 = (v5396 ^ v5389)
  t176 = (v5398 | v5331)
  t177 = concat(0x0, ((v5417 == 1) ? 0x1 : 0x0))
  t178 = (v5423 ^ v5421)
  t179 = (v5425 * v5421)
  t180 = (v5436 >> 0x3c)
  t181 = (v5445 >> 0x20)
  t182 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
  t183 = (v5454 ^ v5432)
  t184 = (v5461 * v5421)
  t185 = (v5468 ^ v5267)
  t186 = concat(0x0, ((v5487 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v5495)
  t188 = (v5516 ^ v5142)
  t189 = (v5535 - v5518)
  t190 = (v5545 + v5537)
  t191 = (v5547 * v5214)
  t192 = (v5518 + v5489)
  t193 = (v5559 + v5555)
  t194 = (v5575 * v5503)
  t195 = (v5577 + v2234)
  t196 = (v5734 - v5693)
  t197 = concat(0x0, (((~(v5768) & ~(v5772)) == 1) ? 0x1 : 0x0))
  t198 = (v5776 | v5774)
  t199 = (v5778 * v5738)
  t200 = zext<?>(v5789)
  t201 = zext<?>(v5792)
  t202 = zext<?>(v5800)
  t203 = (v5816 ^ v5142)
  t204 = (v5825 ^ v5142)
  t205 = (v5827 - v5818)
  t206 = (v5853 + v5845)
  t207 = (v5855 * v5214)
  t208 = (v5527 - v5818)
  t209 = (v5867 - v5863)
  t210 = (v5883 + v5875)
  t211 = (v5818 + v5489)
  t212 = (v5904 + v5863)
  t213 = (v5885 * v5774)
  t214 = (v5912 + v5920)
  t215 = (v5932 ^ v5142)
  t216 = (v5934 - v5138)
  t217 = (v5949 + v5941)
  t218 = (v5959 ^ v5142)
  t219 = (v5665 - v5736)
  t220 = (v5968 + v5961)
  t221 = (v5984 + v5976)
  t222 = (v6004 ^ v5142)
  t223 = (v5996 + v6006)
  t224 = (v5986 * v5214)
  t225 = (v6013 - v6021)
  t226 = (v6033 + v6025)
  t227 = (v6035 * v5774)
  t228 = (v6043 + v6021)
  t229 = (v5951 * v5214)
  t230 = (v6055 + v5138)
  t231 = concat(0x0, (((~(v6078) & ~(v6082)) == 1) ? 0x1 : 0x0))
  t232 = (v5138 ^ v6110)
  t233 = (v6112 * v6110)
  t234 = (v6123 >> 0x3c)
  t235 = (v6132 >> 0x20)
  t236 = (v6134 >> (zext<64>(extract<7:0>(v6125)) & 0x3f))
  t237 = (v6141 ^ v6119)
  t238 = (v6148 * v6110)
  t239 = (v6155 ^ v5267)
  t240 = (v6183 ^ v6179)
  t241 = (v6185 * v6179)
  t242 = (v6196 >> 0x3c)
  t243 = (v6205 >> 0x20)
  t244 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
  t245 = (v6214 ^ v6192)
  t246 = (v6230 ^ v6228)
  t247 = (v6232 * v6228)
  t248 = (v6243 >> 0x3c)
  t249 = (v6252 >> 0x20)
  t250 = (v6254 >> (zext<64>(extract<7:0>(v6245)) & 0x3f))
  t251 = (v6221 * v6179)
  t252 = (v6261 ^ v6239)
  t253 = (v6272 * v6228)
  t254 = (v6268 ^ v6279)
  t255 = (v6292 ^ v6290)
  t256 = (v6294 * v6290)
  t257 = (v6305 >> 0x3c)
  t258 = (v6314 >> 0x20)
  t259 = (v6316 >> (zext<64>(extract<7:0>(v6307)) & 0x3f))
  t260 = (v6330 ^ v6283)
  t261 = (v6323 ^ v6301)
  t262 = (v6339 * v6290)
  t263 = (v6346 ^ v6279)
  t264 = (v6357 ^ v6350)
  t265 = (v6359 | v6332)
  t266 = (v6375 ^ v6373)
  t267 = (v6379 * v6373)
  t268 = (v6390 >> 0x3c)
  t269 = (v6399 >> 0x20)
  t270 = (v6401 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
  t271 = (v6408 ^ v6386)
  t272 = (v6415 * v6373)
  t273 = (v6422 ^ v6279)
  t274 = (v6433 ^ v6426)
  t275 = (v6047 + v5128)
  t276 = (v6442 + 0xffffffffffffff10)
  t277 = -(v6047)
  t278 = (v6452 * v6084)
  t279 = (v6464 + v6166)
  t280 = (v6466 * v5496)
  t281 = zext<?>(v6478)
  t282 = concat(extract<63:8>(v6479), ((((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0) & extract<7:0>(v5142)))
  t283 = (v6488 - v6474)
  t284 = zext<?>(v6499)
  t285 = (v6490 * v6500)
  t286 = (v6435 | v6366)
  t287 = concat(0x0, ((v6522 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v6545)
  t289 = (v6568 ^ v6566)
  t290 = (v6570 * v6566)
  t291 = (v6581 >> 0x3c)
  t292 = (v6590 >> 0x20)
  t293 = (v6592 >> (zext<64>(extract<7:0>(v6583)) & 0x3f))
  t294 = (v6599 ^ v6577)
  t295 = (v6606 * v6566)
  t296 = (v6613 ^ v6279)
  t297 = (v6513 + v6474)
  t298 = (v6617 - v6624)
  t299 = (v6640 + v6632)
  t300 = (v6642 * v6553)
  t301 = (v6650 + v6624)
  t302 = zext<?>(v6849)
  t303 = concat(extract<63:8>(v6850), (extract<7:0>(v5142) & (((~(v5768) & ~(v5772)) == 1) ? 0x1 : 0x0)))
  t304 = (v6859 - v6654)
  t305 = zext<?>(v6870)
  t306 = (v6861 * v6871)
  t307 = (v7060 - v6654)
  t308 = (v7067 - v6884)
  t309 = (v7125 + v7075)
  t310 = zext<?>(v7286)
  t311 = concat(extract<63:8>(v7287), (extract<7:0>(v7284) ^ 0x1))
  t312 = zext<?>(v7300)
  t313 = concat(extract<63:8>(v7301), (extract<7:0>(v7284) & (((~(v6078) & ~(v6082)) == 1) ? 0x1 : 0x0)))
  t314 = (v7323 + v6654)
  t315 = (v7333 - v7325)
  t316 = zext<?>(v7344)
  t317 = (v7335 * v7345)
  t318 = concat(extract<63:8>(v7301), 0x0)
  t319 = (v7513 - v6654)
  t320 = (v7520 - v6884)
  t321 = (v7536 - v7358)
  t322 = (v7552 + v7544)
  t323 = (v7325 + v5600)
  t324 = (v7562 + v7358)
  t325 = (v7578 + v7570)
  t326 = (v7622 ^ v7284)
  t327 = (v7631 * v7633)
  t328 = (v7639 + v7624)
  t329 = (v7651 - v7641)
  t330 = (v7635 + v7653)
  t331 = (v7661 * v5496)
  t332 = (v7624 + v7669)
  t333 = (v7681 - v7673)
  t334 = (v7691 + v7683)
  t335 = (v7693 * v6500)
  t336 = (v7633 - v7641)
  t337 = (v7705 - v7669)
  t338 = (v7713 - v7701)
  t339 = (v7721 + v7649)
  t340 = (v7739 - v7669)
  t341 = (v7669 + v7641)
  t342 = (v7747 - v7701)
  t343 = (v7755 + v7701)
  t344 = (v7779 * v6546)
  t345 = (v7763 - v7781)
  t346 = (v7729 - v7781)
  t347 = (v7771 + v7781)
  t348 = (v7785 * v7811)
  t349 = (v7793 - v7829)
  t350 = (v7801 + v7829)
  t351 = (v7849 + v7841)
  t352 = (v7833 * v7859)
  t353 = (v7851 + v7877)
  t354 = zext<?>(v7893)
  t355 = zext<?>(v7896)
  t356 = zext<?>(v7904)
  t357 = zext<?>(v7913)
  t358 = zext<?>(v7918)
  t359 = zext<?>(v7926)
  t360 = zext<?>(v7935)
  t361 = zext<?>(v7938)
  t362 = zext<?>(v7947)
  t363 = (v7955 >> 0x19)
  t364 = (v7964 >> 0x18)
  t365 = zext<?>(v7973)
  t366 = concat(0x0, ((v7990 == 1) ? 0x1 : 0x0))
  t367 = concat(0x0, (((~(v8007) & ~(v8011)) == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v8015)
  t369 = zext<?>(v8026)
  t370 = zext<?>(v8031)
  t371 = zext<?>(v8039)
  t372 = zext<?>(v8048)
  t373 = zext<?>(v8059)
  t374 = (v8049 << 0x19)
  t375 = (v8067 | v7948)
  t376 = (v8081 >> 0x32)
  t377 = (v7891 >> 0x31)
  t378 = zext<?>(v8097)
  t379 = concat(0x0, ((v8114 == 1) ? 0x1 : 0x0))
  t380 = concat(0x0, ((v8134 == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v8138)
  t382 = zext<?>(v8146)
  t383 = concat(0x0, (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v8204)
  t385 = concat(0x0, ((v8210 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v8214)
  t387 = zext<?>(v8222)
  t388 = zext<?>(v8230)
  t389 = zext<?>(v8239)
  t390 = zext<?>(v8248)
  t391 = (v8257 & v8074)
  t392 = zext<?>(v8266)
  t393 = (v8267 << 0x32)
  t394 = (v8259 | v8275)
  t395 = (v8289 - v8282)
  t396 = (v8299 * v8301)
  t397 = (v8282 + v8303)
  t398 = -(v8307)
  t399 = (v8317 * v8325)
  t400 = (v8303 + v8327)
  t401 = (v8291 - v8331)
  t402 = (v8349 ^ v8351)
  t403 = (v8362 - v8307)
  t404 = (v8364 + v8353)
  t405 = (v8307 + v8339)
  t406 = (v8372 - v8339)
  t407 = (v8396 * v8398)
  t408 = (v8388 - v8400)
  t409 = (v8412 + v8404)
  t410 = (v8380 + v8400)
  t411 = (v8430 - v8400)
  t412 = (v8414 * v8440)
  t413 = (v8422 + v8442)
  t414 = (v8432 - v8442)
  t415 = (v8454 * v8462)
  t416 = (v8464 + v8446)
  t417 = (v8487 ^ v8351)
  t418 = (v8496 + v8489)
  t419 = (v8506 - v8360)
  t420 = (v8510 - v8518)
  t421 = (v8518 + v8508)
  t422 = (v8550 * v8542)
  t423 = (v8508 - v8556)
  t424 = (v8498 + v8564)
  t425 = (v8572 * v8325)
  t426 = (v8552 + v8580)
  t427 = (v8542 - v8584)
  t428 = -(v8556)
  t429 = (v8556 + v8580)
  t430 = (v8602 - v8580)
  t431 = (v8620 * v8398)
  t432 = (v8610 + v8622)
  t433 = (v8612 - v8622)
  t434 = (v8592 - v8622)
  t435 = (v8634 * v8440)
  t436 = (v8626 + v8650)
  t437 = (v8642 - v8650)
  t438 = (v8662 * v8462)
  t439 = (v8670 + v8654)
  t440 = (v8693 * v8301)
  t441 = (v8695 * v8705)
  t442 = (v8719 - v8713)
  t443 = (v8705 - v8713)
  t444 = (v8751 * v8325)
  t445 = (v8727 + v8753)
  t446 = (v8743 - v8753)
  t447 = (v8735 - v8753)
  t448 = (v8783 * v8398)
  t449 = (v8775 - v8785)
  t450 = (v8789 * v8440)
  t451 = (v8759 + v8785)
  t452 = (v8767 - v8785)
  t453 = (v8801 + v8797)
  t454 = (v8809 - v8797)
  t455 = (v8825 * v8462)
  t456 = (v8833 + v8817)
  t457 = zext<?>(v8857)
  t458 = concat(extract<63:8>(v8858), (v8856 | ((v5178 == 1) ? 0x1 : 0x0)))
  t459 = concat(extract<63:8>(v8797), ((v6522 == 0) ? 0x1 : 0x0))
  t460 = concat(extract<63:8>(v8797), (((v6522 == 0) ? 0x1 : 0x0) | ((v5178 == 1) ? 0x1 : 0x0)))
  t461 = concat(extract<63:8>(v8797), ((((v6522 == 0) ? 0x1 : 0x0) | ((v5178 == 1) ? 0x1 : 0x0)) & (v8856 | ((v5178 == 1) ? 0x1 : 0x0))))
  t462 = zext<?>(v8887)
  t463 = zext<?>(v8890)
  t464 = (v8891 | v8862)
  t465 = (v8898 | v8905)
  t466 = (v8907 | v8398)
  t467 = (v8914 | v8462)
  t468 = (v8462 | v8905)
  t469 = zext<?>(v8938)
  t470 = (v8930 | v8939)
  t471 = (v8957 * v8950)
  t472 = (v8963 + v8959)
  t473 = (v8965 * v5680)
  t474 = (v8988 + v8520)
  t475 = (v8998 * v8990)
  t476 = (v9009 + v8528)
  t477 = (v9011 + v9005)
  t478 = (v9038 - v9040)
  t479 = (v9040 + v5600)
  t480 = (v9060 + v9058)
  t481 = (v9042 * v9070)
  t482 = (v9062 + v9072)
  t483 = (v9095 + v8697)
  t484 = (v9097 * v8757)
  t485 = (v8697 - v9105)
  t486 = (v9117 + v9109)
  t487 = (v9119 * v8921)
  t488 = (v9109 - v9127)
  t489 = (v9139 + v9131)
  t490 = (v9141 * v8905)
  t491 = (v9131 - v9149)
  t492 = (v9161 + v9153)
  t493 = (v9183 + v9175)
  t494 = (v9185 * v9070)
  t495 = (v9175 - v9193)
  t496 = (v9205 + v9197)
  t497 = (v9105 + v5581)
  t498 = (v9219 + v9127)
  t499 = (v9227 + v9149)
  t500 = (v9243 + v9193)
  t501 = (v9267 + v9259)
  t502 = (v9269 + v7603)
  t503 = extract<63:56>(v2059)
  t504 = extract<55:48>(v2059)
  t505 = extract<47:40>(v2059)
  t506 = extract<39:32>(v2059)
  t507 = extract<31:24>(v2059)
  t508 = extract<23:16>(v2059)
  t509 = extract<15:8>(v2059)
  t510 = extract<63:56>(v2050)
  t511 = extract<55:48>(v2050)
  t512 = extract<47:40>(v2050)
  t513 = extract<39:32>(v2050)
  t514 = extract<31:24>(v2050)
  t515 = extract<23:16>(v2050)
  t516 = extract<15:8>(v2050)
  t517 = extract<63:56>(v2056)
  t518 = extract<55:48>(v2056)
  t519 = extract<47:40>(v2056)
  t520 = extract<39:32>(v2056)
  t521 = extract<31:24>(v2056)
  t522 = extract<23:16>(v2056)
  t523 = extract<15:8>(v2056)
  t524 = extract<63:56>(v2048)
  t525 = extract<55:48>(v2048)
  t526 = extract<47:40>(v2048)
  t527 = extract<39:32>(v2048)
  t528 = extract<31:24>(v2048)
  t529 = extract<23:16>(v2048)
  t530 = extract<15:8>(v2048)
  t531 = extract<63:56>(v2049)
  t532 = extract<55:48>(v2049)
  t533 = extract<47:40>(v2049)
  t534 = extract<39:32>(v2049)
  t535 = extract<31:24>(v2049)
  t536 = extract<23:16>(v2049)
  t537 = extract<15:8>(v2049)
  t538 = extract<63:56>(v2055)
  t539 = extract<55:48>(v2055)
  t540 = extract<47:40>(v2055)
  t541 = extract<39:32>(v2055)
  t542 = extract<31:24>(v2055)
  t543 = extract<23:16>(v2055)
  t544 = extract<15:8>(v2055)
  t545 = extract<63:56>(v2054)
  t546 = extract<55:48>(v2054)
  t547 = extract<47:40>(v2054)
  t548 = extract<39:32>(v2054)
  t549 = extract<31:24>(v2054)
  t550 = extract<23:16>(v2054)
  t551 = extract<15:8>(v2054)
  t552 = extract<63:56>(v2051)
  t553 = extract<55:48>(v2051)
  t554 = extract<47:40>(v2051)
  t555 = extract<39:32>(v2051)
  t556 = extract<31:24>(v2051)
  t557 = extract<23:16>(v2051)
  t558 = extract<15:8>(v2051)
  t559 = extract<63:56>(v2247)
  t560 = extract<55:48>(v2247)
  t561 = extract<47:40>(v2247)
  t562 = extract<39:32>(v2247)
  t563 = extract<31:24>(v2247)
  t564 = extract<23:16>(v2247)
  t565 = extract<15:8>(v2247)
  t566 = extract<63:56>(v2058)
  t567 = extract<55:48>(v2058)
  t568 = extract<47:40>(v2058)
  t569 = extract<39:32>(v2058)
  t570 = extract<31:24>(v2058)
  t571 = extract<23:16>(v2058)
  t572 = extract<15:8>(v2058)
  t573 = extract<63:56>(v2053)
  t574 = extract<55:48>(v2053)
  t575 = extract<47:40>(v2053)
  t576 = extract<39:32>(v2053)
  t577 = extract<31:24>(v2053)
  t578 = extract<23:16>(v2053)
  t579 = extract<15:8>(v2053)
  t580 = extract<63:56>(v2057)
  t581 = extract<55:48>(v2057)
  t582 = extract<47:40>(v2057)
  t583 = extract<39:32>(v2057)
  t584 = extract<31:24>(v2057)
  t585 = extract<23:16>(v2057)
  t586 = extract<15:8>(v2057)
  t587 = (v3631 - v3638)
  t588 = (((v3567 == 1) ? 0x1 : 0x0) & 0x1)
  t589 = zext<?>(v3697)
  t590 = (extract<31:0>(v3657) & v3698)
  t591 = extract<63:56>(v3702)
  t592 = extract<55:48>(v3702)
  t593 = extract<47:40>(v3702)
  t594 = extract<39:32>(v3702)
  t595 = extract<31:24>(v3701)
  t596 = extract<23:16>(v3701)
  t597 = extract<15:8>(v3701)
  t598 = extract<63:56>(v3731)
  t599 = extract<55:48>(v3731)
  t600 = extract<47:40>(v3731)
  t601 = extract<39:32>(v3731)
  t602 = extract<31:24>(v3731)
  t603 = extract<23:16>(v3731)
  t604 = extract<15:8>(v3731)
  t605 = (extract<31:0>(v4102) & 0x1)
  t606 = extract<63:56>(v4273)
  t607 = extract<55:48>(v4273)
  t608 = extract<47:40>(v4273)
  t609 = extract<39:32>(v4273)
  t610 = extract<31:24>(v4273)
  t611 = extract<23:16>(v4273)
  t612 = extract<15:8>(v4273)
  t613 = extract<63:56>(v4307)
  t614 = extract<55:48>(v4307)
  t615 = extract<47:40>(v4307)
  t616 = extract<39:32>(v4307)
  t617 = extract<31:24>(v4307)
  t618 = extract<23:16>(v4307)
  t619 = extract<15:8>(v4307)
  t620 = extract<63:56>(v4259)
  t621 = extract<55:48>(v4259)
  t622 = extract<47:40>(v4259)
  t623 = extract<39:32>(v4259)
  t624 = extract<31:24>(v4259)
  t625 = extract<23:16>(v4259)
  t626 = extract<15:8>(v4259)
  t627 = extract<63:56>(v4576)
  t628 = extract<55:48>(v4576)
  t629 = extract<47:40>(v4576)
  t630 = extract<39:32>(v4576)
  t631 = extract<31:24>(v4576)
  t632 = extract<23:16>(v4576)
  t633 = extract<15:8>(v4576)
  t634 = extract<63:56>(v4803)
  t635 = extract<55:48>(v4803)
  t636 = extract<47:40>(v4803)
  t637 = extract<39:32>(v4803)
  t638 = extract<31:24>(v4803)
  t639 = extract<23:16>(v4803)
  t640 = extract<15:8>(v4803)
  t641 = extract<63:56>(v4898)
  t642 = extract<55:48>(v4898)
  t643 = extract<47:40>(v4898)
  t644 = extract<39:32>(v4898)
  t645 = extract<31:24>(v4898)
  t646 = extract<23:16>(v4898)
  t647 = extract<15:8>(v4898)
  t648 = extract<63:56>(v4942)
  t649 = extract<55:48>(v4942)
  t650 = extract<47:40>(v4942)
  t651 = extract<39:32>(v4942)
  t652 = extract<31:24>(v4942)
  t653 = extract<23:16>(v4942)
  t654 = extract<15:8>(v4942)
  t655 = extract<63:56>(v4983)
  t656 = extract<55:48>(v4983)
  t657 = extract<47:40>(v4983)
  t658 = extract<39:32>(v4983)
  t659 = extract<31:24>(v4983)
  t660 = extract<23:16>(v4983)
  t661 = extract<15:8>(v4983)
  t662 = extract<63:56>(v5012)
  t663 = extract<55:48>(v5012)
  t664 = extract<47:40>(v5012)
  t665 = extract<39:32>(v5012)
  t666 = extract<31:24>(v5012)
  t667 = extract<23:16>(v5012)
  t668 = extract<15:8>(v5012)
  t669 = extract<63:56>(v5111)
  t670 = extract<55:48>(v5111)
  t671 = extract<47:40>(v5111)
  t672 = extract<39:32>(v5111)
  t673 = extract<31:24>(v5111)
  t674 = extract<23:16>(v5111)
  t675 = extract<15:8>(v5111)
  t676 = extract<63:56>(v5140)
  t677 = extract<55:48>(v5140)
  t678 = extract<47:40>(v5140)
  t679 = extract<39:32>(v5140)
  t680 = extract<31:24>(v5140)
  t681 = extract<23:16>(v5140)
  t682 = extract<15:8>(v5140)
  t683 = (v5142 - v5167)
  t684 = (v5142 - v5197)
  t685 = (v5472 - v5479)
  t686 = (extract<31:0>(v5493) & extract<31:0>(v5419))
  t687 = extract<63:56>(v5496)
  t688 = extract<55:48>(v5496)
  t689 = extract<47:40>(v5496)
  t690 = extract<39:32>(v5496)
  t691 = extract<31:24>(v5495)
  t692 = extract<23:16>(v5495)
  t693 = extract<15:8>(v5495)
  t694 = extract<63:56>(v5581)
  t695 = extract<55:48>(v5581)
  t696 = extract<47:40>(v5581)
  t697 = extract<39:32>(v5581)
  t698 = extract<31:24>(v5581)
  t699 = extract<23:16>(v5581)
  t700 = extract<15:8>(v5581)
  t701 = extract<63:56>(v5600)
  t702 = extract<55:48>(v5600)
  t703 = extract<47:40>(v5600)
  t704 = extract<39:32>(v5600)
  t705 = extract<31:24>(v5600)
  t706 = extract<23:16>(v5600)
  t707 = extract<15:8>(v5600)
  t708 = extract<63:56>(v5613)
  t709 = extract<55:48>(v5613)
  t710 = extract<47:40>(v5613)
  t711 = extract<39:32>(v5613)
  t712 = extract<31:24>(v5613)
  t713 = extract<23:16>(v5613)
  t714 = extract<15:8>(v5613)
  t715 = extract<63:56>(v5626)
  t716 = extract<55:48>(v5626)
  t717 = extract<47:40>(v5626)
  t718 = extract<39:32>(v5626)
  t719 = extract<31:24>(v5626)
  t720 = extract<23:16>(v5626)
  t721 = extract<15:8>(v5626)
  t722 = extract<63:56>(v5639)
  t723 = extract<55:48>(v5639)
  t724 = extract<47:40>(v5639)
  t725 = extract<39:32>(v5639)
  t726 = extract<31:24>(v5639)
  t727 = extract<23:16>(v5639)
  t728 = extract<15:8>(v5639)
  t729 = extract<63:56>(v5652)
  t730 = extract<55:48>(v5652)
  t731 = extract<47:40>(v5652)
  t732 = extract<39:32>(v5652)
  t733 = extract<31:24>(v5652)
  t734 = extract<23:16>(v5652)
  t735 = extract<15:8>(v5652)
  t736 = extract<63:56>(v5667)
  t737 = extract<55:48>(v5667)
  t738 = extract<47:40>(v5667)
  t739 = extract<39:32>(v5667)
  t740 = extract<31:24>(v5667)
  t741 = extract<23:16>(v5667)
  t742 = extract<15:8>(v5667)
  t743 = extract<63:56>(v5680)
  t744 = extract<55:48>(v5680)
  t745 = extract<47:40>(v5680)
  t746 = extract<39:32>(v5680)
  t747 = extract<31:24>(v5680)
  t748 = extract<23:16>(v5680)
  t749 = extract<15:8>(v5680)
  t750 = extract<63:56>(v5665)
  t751 = extract<55:48>(v5665)
  t752 = extract<47:40>(v5665)
  t753 = extract<39:32>(v5665)
  t754 = extract<31:24>(v5665)
  t755 = extract<23:16>(v5665)
  t756 = extract<15:8>(v5665)
  t757 = extract<63:56>(v5693)
  t758 = extract<55:48>(v5693)
  t759 = extract<47:40>(v5693)
  t760 = extract<39:32>(v5693)
  t761 = extract<31:24>(v5693)
  t762 = extract<23:16>(v5693)
  t763 = extract<15:8>(v5693)
  t764 = (v5142 - v5757)
  t765 = extract<31:0>(v5142)
  t766 = (v5789 ^ 0x1d1ead8f)
  t767 = (v5792 + 0x606004e)
  t768 = extract<31:24>(v5800)
  t769 = extract<23:16>(v5800)
  t770 = extract<15:8>(v5800)
  t771 = extract<7:0>(v5800)
  t772 = extract<63:56>(v5827)
  t773 = extract<55:48>(v5827)
  t774 = extract<47:40>(v5827)
  t775 = extract<39:32>(v5827)
  t776 = extract<31:24>(v5827)
  t777 = extract<23:16>(v5827)
  t778 = extract<15:8>(v5827)
  t779 = (v5142 - v6067)
  t780 = extract<63:56>(v6059)
  t781 = extract<55:48>(v6059)
  t782 = extract<47:40>(v6059)
  t783 = extract<39:32>(v6059)
  t784 = extract<31:24>(v6059)
  t785 = extract<23:16>(v6059)
  t786 = extract<15:8>(v6059)
  t787 = extract<63:56>(v6159)
  t788 = extract<55:48>(v6159)
  t789 = extract<47:40>(v6159)
  t790 = extract<39:32>(v6159)
  t791 = extract<31:24>(v6159)
  t792 = extract<23:16>(v6159)
  t793 = extract<15:8>(v6159)
  t794 = extract<31:0>(v5214)
  t795 = ((((~(v5208) & ~(v5212)) == 1) ? 0x1 : 0x0) & extract<7:0>(v5142))
  t796 = zext<?>(v6498)
  t797 = extract<63:56>(v6500)
  t798 = extract<55:48>(v6500)
  t799 = extract<47:40>(v6500)
  t800 = extract<39:32>(v6500)
  t801 = extract<31:24>(v6499)
  t802 = extract<23:16>(v6499)
  t803 = extract<15:8>(v6499)
  t804 = ((v6522 == 0) ? 0x1 : 0x0)
  t805 = (extract<31:0>(v6539) & extract<31:0>(v5214))
  t806 = extract<63:56>(v6546)
  t807 = extract<55:48>(v6546)
  t808 = extract<47:40>(v6546)
  t809 = extract<39:32>(v6546)
  t810 = extract<31:24>(v6545)
  t811 = extract<23:16>(v6545)
  t812 = extract<15:8>(v6545)
  t813 = (extract<7:0>(v5142) & (((~(v5768) & ~(v5772)) == 1) ? 0x1 : 0x0))
  t814 = zext<?>(v6869)
  t815 = extract<63:56>(v6871)
  t816 = extract<55:48>(v6871)
  t817 = extract<47:40>(v6871)
  t818 = extract<39:32>(v6871)
  t819 = extract<31:24>(v6870)
  t820 = extract<23:16>(v6870)
  t821 = extract<15:8>(v6870)
  t822 = extract<31:0>(v7284)
  t823 = (extract<7:0>(v7284) ^ 0x1)
  t824 = extract<63:56>(v5142)
  t825 = extract<55:48>(v5142)
  t826 = extract<47:40>(v5142)
  t827 = extract<39:32>(v5142)
  t828 = extract<31:24>(v5142)
  t829 = extract<23:16>(v5142)
  t830 = extract<15:8>(v5142)
  t831 = (extract<7:0>(v7284) & (((~(v6078) & ~(v6082)) == 1) ? 0x1 : 0x0))
  t832 = zext<?>(v7343)
  t833 = extract<63:56>(v7345)
  t834 = extract<55:48>(v7345)
  t835 = extract<47:40>(v7345)
  t836 = extract<39:32>(v7345)
  t837 = extract<31:24>(v7344)
  t838 = extract<23:16>(v7344)
  t839 = extract<15:8>(v7344)
  t840 = extract<63:56>(v7603)
  t841 = extract<55:48>(v7603)
  t842 = extract<47:40>(v7603)
  t843 = extract<39:32>(v7603)
  t844 = extract<31:24>(v7603)
  t845 = extract<23:16>(v7603)
  t846 = extract<15:8>(v7603)
  t847 = extract<63:56>(v7811)
  t848 = extract<55:48>(v7811)
  t849 = extract<47:40>(v7811)
  t850 = extract<39:32>(v7811)
  t851 = extract<63:56>(v7859)
  t852 = extract<55:48>(v7859)
  t853 = extract<47:40>(v7859)
  t854 = extract<39:32>(v7859)
  t855 = extract<31:0>(v7891)
  t856 = (v7893 & 0x2fc5d5)
  t857 = (v7896 + v7896)
  t858 = extract<31:0>((v7891 + v7889))
  t859 = (v7913 & 0x1ffffff)
  t860 = -(v7904)
  t861 = extract<31:0>((v7891 + v7927))
  t862 = (v7935 + 0x2fc5d5)
  t863 = (v7938 & 0x1ffffff)
  t864 = (extract<31:0>(v7966) & 0x4ddf56)
  t865 = (v7918 - 0x2fc5d5)
  t866 = (v7947 - v7918)
  t867 = (extract<31:0>(v7957) + extract<31:0>(v7996))
  t868 = extract<31:0>((v8016 + v8024))
  t869 = (v8026 & 0x1ffffff)
  t870 = (v8026 - v7973)
  t871 = (v8039 - extract<31:0>(v8013))
  t872 = (v8048 & 0x1ffffff)
  t873 = (extract<31:0>(v8090) & 0x15fd)
  t874 = (v8031 - 0x126efab)
  t875 = (v8015 & 0x1ffffff)
  t876 = (extract<31:0>(v8136) & extract<31:0>(v7996))
  t877 = (v8138 | extract<31:0>(v8120))
  t878 = (v8059 - v8031)
  t879 = extract<63:56>(v8171)
  t880 = extract<55:48>(v8171)
  t881 = extract<47:40>(v8171)
  t882 = extract<39:32>(v8171)
  t883 = extract<31:24>(v8171)
  t884 = extract<23:16>(v8171)
  t885 = extract<15:8>(v8171)
  t886 = extract<63:56>(v7881)
  t887 = extract<55:48>(v7881)
  t888 = extract<47:40>(v7881)
  t889 = extract<39:32>(v7881)
  t890 = extract<31:24>(v7881)
  t891 = extract<23:16>(v7881)
  t892 = extract<15:8>(v7881)
  t893 = (v7973 | extract<31:0>(v8013))
  t894 = (extract<31:0>(v8212) & extract<31:0>(v8013))
  t895 = (v8214 | extract<31:0>(v8195))
  t896 = (v8222 + v8097)
  t897 = (v8146 + extract<31:0>(v8083))
  t898 = (v8239 - v8230)
  t899 = (v8248 + 0xafe)
  t900 = extract<63:56>(v8468)
  t901 = extract<55:48>(v8468)
  t902 = extract<47:40>(v8468)
  t903 = extract<39:32>(v8468)
  t904 = extract<31:24>(v8468)
  t905 = extract<23:16>(v8468)
  t906 = extract<15:8>(v8468)
  t907 = extract<63:56>(v8674)
  t908 = extract<55:48>(v8674)
  t909 = extract<47:40>(v8674)
  t910 = extract<39:32>(v8674)
  t911 = extract<31:24>(v8674)
  t912 = extract<23:16>(v8674)
  t913 = extract<15:8>(v8674)
  t914 = extract<63:56>(v8837)
  t915 = extract<55:48>(v8837)
  t916 = extract<47:40>(v8837)
  t917 = extract<39:32>(v8837)
  t918 = extract<31:24>(v8837)
  t919 = extract<23:16>(v8837)
  t920 = extract<15:8>(v8837)
  t921 = zext<?>(v8856)
  t922 = extract<31:0>(v8880)
  t923 = (v8857 & 0x1)
  t924 = ((((v6522 == 0) ? 0x1 : 0x0) | ((v5178 == 1) ? 0x1 : 0x0)) & (v8856 | ((v5178 == 1) ? 0x1 : 0x0)))
  t925 = zext<?>(v8937)
  t926 = extract<63:56>(v8973)
  t927 = extract<55:48>(v8973)
  t928 = extract<47:40>(v8973)
  t929 = extract<39:32>(v8973)
  t930 = extract<31:24>(v8973)
  t931 = extract<23:16>(v8973)
  t932 = extract<15:8>(v8973)
  t933 = extract<63:56>(v9019)
  t934 = extract<55:48>(v9019)
  t935 = extract<47:40>(v9019)
  t936 = extract<39:32>(v9019)
  t937 = extract<31:24>(v9019)
  t938 = extract<23:16>(v9019)
  t939 = extract<15:8>(v9019)
  t940 = extract<63:56>(v9076)
  t941 = extract<55:48>(v9076)
  t942 = extract<47:40>(v9076)
  t943 = extract<39:32>(v9076)
  t944 = extract<31:24>(v9076)
  t945 = extract<23:16>(v9076)
  t946 = extract<15:8>(v9076)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ad4fad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a52718: mov rbp, rsp
    rbp = v2770;

    // 0x180a52722: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180a5272e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180a5276b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180a52791: imul rsi, rax
    rsi = v2898;

    // 0x180a527bf: mov rdi, rdx
    rdi = v2865;

    // 0x180a527c2: xor rdi, rsi
    rdi = v2963;

    // 0x180a527c9: mov rcx, rdi
    rcx = v2974;

    // 0x180a527d0: mov r8, rdi
    r8 = v2974;

    // 0x180a527e1: mov r10, r8
    r10 = v3010;

    // 0x180a527ee: mov r8, rdx
    r8 = v2865;

    // 0x180a527f1: xor r8, rsi
    r8 = v3016;

    // 0x180a527f8: mov rcx, r8
    rcx = v3027;

    // 0x180a527ff: mov rdi, r8
    rdi = v3027;

    // 0x180a52816: mov r14, rdx
    r14 = v2865;

    // 0x180a52819: xor r14, r9
    r14 = v3063;

    // 0x180a52820: mov rcx, r14
    rcx = v3074;

    // 0x180a52827: mov r8, r14
    r8 = v3074;

    // 0x180a52849: mov r9, rdx
    r9 = v2865;

    // 0x180a5284c: xor r9, rsi
    r9 = v3125;

    // 0x180a52853: mov rcx, r9
    rcx = v3136;

    // 0x180a5285a: mov r14, r9
    r14 = v3136;

    // 0x180a528b0: xor rdx, r9
    rdx = v3245;

    // 0x180a528b7: mov rcx, rdx
    rcx = v3254;

    // 0x180a528be: mov r14, rdx
    r14 = v3254;

    // 0x180a528ea: mov r10, rcx
    r10 = v3315;

    // 0x180a528f1: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180a52903: mov r8, rdi
    r8 = v3335;

    // 0x180a52906: xor r8, r9
    r8 = t1;

    // 0x180a52909: imul r8, r9
    r8 = t2;

    // 0x180a5290d: mov rcx, r8
    rcx = v3348;

    // 0x180a52910: shr rcx, 0x3c
    rcx = t3;

    // 0x180a52914: mov rdx, r8
    rdx = v3348;

    // 0x180a52917: shr rdx, 0x20
    rdx = t4;

    // 0x180a5291b: shr rdx, cl
    rdx = t5;

    // 0x180a5291e: xor rdx, r8
    rdx = t6;

    // 0x180a5292b: mov r15, rdi
    r15 = v3335;

    // 0x180a5292e: xor r15, r14
    r15 = t7;

    // 0x180a52931: imul r15, r14
    r15 = t8;

    // 0x180a52935: mov rcx, r15
    rcx = v3395;

    // 0x180a52938: shr rcx, 0x3c
    rcx = t9;

    // 0x180a5293c: mov r8, r15
    r8 = v3395;

    // 0x180a5293f: shr r8, 0x20
    r8 = t10;

    // 0x180a52943: shr r8, cl
    r8 = t11;

    // 0x180a52946: imul rdx, r9
    rdx = t12;

    // 0x180a5294a: xor r8, r15
    r8 = t13;

    // 0x180a5294d: imul r8, r14
    r8 = t14;

    // 0x180a52951: xor rdx, r8
    rdx = t15;

    // 0x180a5295e: mov r14, rdi
    r14 = v3335;

    // 0x180a52961: xor r14, r9
    r14 = t16;

    // 0x180a52964: imul r14, r9
    r14 = t17;

    // 0x180a52968: mov rcx, r14
    rcx = v3457;

    // 0x180a5296b: shr rcx, 0x3c
    rcx = t18;

    // 0x180a5296f: mov r15, r14
    r15 = v3457;

    // 0x180a52972: shr r15, 0x20
    r15 = t19;

    // 0x180a52976: shr r15, cl
    r15 = t20;

    // 0x180a52983: xor rcx, rdx
    rcx = t21;

    // 0x180a52986: xor r15, r14
    r15 = t22;

    // 0x180a52989: imul r15, r9
    r15 = t23;

    // 0x180a5298d: xor r15, r8
    r15 = t24;

    // 0x180a5299a: xor r9, r15
    r9 = t25;

    // 0x180a529b1: sub rdx, rsi
    rdx = v3535;

    // 0x180a529bc: imul rdx, r10
    rdx = v3537;

    // 0x180a529c0: or r9, rcx
    r9 = t26;

    // 0x180a529c3: sete r9b
    r9 = t27;

    // 0x180a529d1: mov r15, rdi
    r15 = v3335;

    // 0x180a529d4: xor r15, r14
    r15 = t28;

    // 0x180a529d7: imul r15, r14
    r15 = t29;

    // 0x180a529db: mov rcx, r15
    rcx = v3582;

    // 0x180a529de: shr rcx, 0x3c
    rcx = t30;

    // 0x180a529e2: mov r10, r12
    r10 = v2673;

    // 0x180a529e5: mov r12, r15
    r12 = v3582;

    // 0x180a529e8: shr r12, 0x20
    r12 = t31;

    // 0x180a529ec: shr r12, cl
    r12 = t32;

    // 0x180a529ef: and r9b, al
    r9 = t33;

    // 0x180a529f2: xor r12, r15
    r12 = t34;

    // 0x180a529f5: imul r12, r14
    r12 = t35;

    // 0x180a529f9: xor r12, r8
    r12 = t36;

    // 0x180a52a0b: sete cl
    rcx = t37;

    // 0x180a52a0e: mov r15, rcx
    r15 = v3655;

    // 0x180a52a1b: xor rdi, rax
    rdi = t38;

    // 0x180a52a1e: imul rdi, rax
    rdi = t39;

    // 0x180a52a22: mov rcx, rdi
    rcx = v3668;

    // 0x180a52a25: shr rcx, 0x3c
    rcx = t40;

    // 0x180a52a29: mov r14, rdi
    r14 = v3668;

    // 0x180a52a2c: shr r14, 0x20
    r14 = t41;

    // 0x180a52a30: shr r14, cl
    r14 = t42;

    // 0x180a52a33: movzx ecx, r9b
    rcx = t43;

    // 0x180a52a37: and r15d, ecx
    r15 = t44;

    // 0x180a52a3e: xor r14, rdi
    r14 = t45;

    // 0x180a52a41: imul r14, rax
    r14 = t46;

    // 0x180a52a45: xor r14, r8
    r14 = t47;

    // 0x180a52a4c: add rdx, rsi
    rdx = v3558;

    // 0x180a52a4f: mov rax, r14
    rax = v3731;

    // 0x180a52a52: sub rax, rdx
    rax = t48;

    // 0x180a52a5f: add rsi, rax
    rsi = t49;

    // 0x180a52a62: imul rsi, r15
    rsi = t50;

    // 0x180a52a73: sub rdi, rsi
    rdi = t51;

    // 0x180a52a76: mov r13, qword ptr [r10 + 8]
    r13 = v2059;

    // 0x180a52a84: mov r9, r13
    r9 = v3799;

    // 0x180a52a87: xor r9, r8
    r9 = t52;

    // 0x180a52a8a: imul r9, r8
    r9 = t53;

    // 0x180a52a8e: mov rcx, r9
    rcx = v3812;

    // 0x180a52a91: shr rcx, 0x3c
    rcx = t54;

    // 0x180a52a95: mov rax, r9
    rax = v3812;

    // 0x180a52a98: shr rax, 0x20
    rax = t55;

    // 0x180a52a9c: shr rax, cl
    rax = t56;

    // 0x180a52a9f: xor rax, r9
    rax = t57;

    // 0x180a52aac: mov r12, r13
    r12 = v3799;

    // 0x180a52aaf: xor r12, r9
    r12 = t58;

    // 0x180a52ab2: imul r12, r9
    r12 = t59;

    // 0x180a52ab6: mov rcx, r12
    rcx = v3859;

    // 0x180a52ab9: shr rcx, 0x3c
    rcx = t60;

    // 0x180a52abd: mov r14, r12
    r14 = v3859;

    // 0x180a52ac0: shr r14, 0x20
    r14 = t61;

    // 0x180a52ac4: shr r14, cl
    r14 = t62;

    // 0x180a52ac7: imul rax, r8
    rax = t63;

    // 0x180a52acb: xor r14, r12
    r14 = t64;

    // 0x180a52ace: imul r14, r9
    r14 = t65;

    // 0x180a52ad2: xor rax, r14
    rax = t66;

    // 0x180a52adf: mov r9, r13
    r9 = v3799;

    // 0x180a52ae2: xor r9, r8
    r9 = t67;

    // 0x180a52ae5: imul r9, r8
    r9 = t68;

    // 0x180a52ae9: mov rcx, r9
    rcx = v3921;

    // 0x180a52aec: shr rcx, 0x3c
    rcx = t69;

    // 0x180a52af0: mov r12, r9
    r12 = v3921;

    // 0x180a52af3: shr r12, 0x20
    r12 = t70;

    // 0x180a52af7: shr r12, cl
    r12 = t71;

    // 0x180a52b04: xor rcx, rax
    rcx = t72;

    // 0x180a52b07: xor r12, r9
    r12 = t73;

    // 0x180a52b0a: imul r12, r8
    r12 = t74;

    // 0x180a52b0e: xor r12, r14
    r12 = t75;

    // 0x180a52b1b: xor rax, r12
    rax = t76;

    // 0x180a52b1e: or rax, rcx
    rax = t77;

    // 0x180a52b2b: mov r9, r13
    r9 = v3799;

    // 0x180a52b2e: xor r9, r8
    r9 = t78;

    // 0x180a52b31: imul r9, r8
    r9 = t79;

    // 0x180a52b35: mov rcx, r9
    rcx = v4004;

    // 0x180a52b38: shr rcx, 0x3c
    rcx = t80;

    // 0x180a52b3c: mov r12, r9
    r12 = v4004;

    // 0x180a52b3f: shr r12, 0x20
    r12 = t81;

    // 0x180a52b43: shr r12, cl
    r12 = t82;

    // 0x180a52b46: xor r12, r9
    r12 = t83;

    // 0x180a52b49: imul r12, r8
    r12 = t84;

    // 0x180a52b4d: xor r12, r14
    r12 = t85;

    // 0x180a52b5a: xor rcx, r12
    rcx = t86;

    // 0x180a52b6f: imul rdi, r8
    rdi = v3791;

    // 0x180a52b76: or rcx, rax
    rcx = t87;

    // 0x180a52b79: sete r9b
    r9 = t88;

    // 0x180a52b87: mov r12, r13
    r12 = v3799;

    // 0x180a52b8a: xor r12, r8
    r12 = t89;

    // 0x180a52b8d: imul r12, r8
    r12 = t90;

    // 0x180a52b91: mov rcx, r12
    rcx = v4115;

    // 0x180a52b94: shr rcx, 0x3c
    rcx = t91;

    // 0x180a52b98: mov rax, r12
    rax = v4115;

    // 0x180a52b9b: shr rax, 0x20
    rax = t92;

    // 0x180a52b9f: shr rax, cl
    rax = t93;

    // 0x180a52ba2: xor rax, r12
    rax = t94;

    // 0x180a52ba5: imul rax, r8
    rax = t95;

    // 0x180a52ba9: xor rax, r14
    rax = t96;

    // 0x180a52bac: mov rcx, rax
    rcx = v4155;

    // 0x180a52baf: sub rcx, rdx
    rcx = t97;

    // 0x180a52bb2: sub rcx, rsi
    rcx = t98;

    // 0x180a52bb5: sub rcx, rdi
    rcx = t99;

    // 0x180a52bc2: add r8, rcx
    r8 = t100;

    // 0x180a52bc5: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x180a52bcf: add rdx, rsi
    rdx = t101;

    // 0x180a52bd2: add rdx, rdi
    rdx = t102;

    // 0x180a52bdf: add rdi, rdx
    rdi = t103;

    // 0x180a52be5: and r9d, r15d
    r9 = t104;

    // 0x180a52be8: imul r8, r9
    r8 = t105;

    // 0x180a52bec: add rdi, r8
    rdi = t106;

    // 0x180a52bef: mov rsi, r10
    rsi = v3595;

    // 0x180a52bf2: mov r11, qword ptr [r10 + 0x38]
    r11 = v2050;

    // 0x180a52bf6: mov r8, qword ptr [r10 + 0x78]
    r8 = v2048;

    // 0x180a52bfa: mov rcx, qword ptr [r10 + 0x80]
    rcx = v2049;

    // 0x180a52c10: mov r12, qword ptr [r10 + 0x50]
    r12 = v2234;

    // 0x180a52c1e: mov rdx, qword ptr [rbp - 8]
    rdx = v2918;

    // 0x180a52c26: add r12, rdi
    r12 = t107;

    // 0x180a52c34: sub rcx, r13
    rcx = t108;

    // 0x180a52c4f: mov r15, qword ptr [rbp - 0x48]
    r15 = v2833;

    // 0x180a52c5c: imul rcx, rdx
    rcx = v4328;

    // 0x180a52c82: mov rcx, rbx
    rcx = v2805;

    // 0x180a52c85: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2792;

    // 0x180a52c90: mov r14, qword ptr [rbp - 0x10]
    r14 = v2869;

    // 0x180a52ca4: imul r12, rdx
    r12 = v4451;

    // 0x180a52cd9: sub r11, r13
    r11 = t109;

    // 0x180a52ce6: or r12, r9
    r12 = v4248;

    // 0x180a52ce9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4071;

    // 0x180a52ced: mov rcx, r15
    rcx = v4366;

    // 0x180a52cf0: or rcx, rbx
    rcx = v4545;

    // 0x180a52cf3: mov r15, qword ptr [rbp - 0x68]
    r15 = v3702;

    // 0x180a52cf7: or rcx, r15
    rcx = t110;

    // 0x180a52cfa: or rcx, r12
    rcx = t111;

    // 0x180a52cfd: imul rcx, r11
    rcx = t112;

    // 0x180a52d01: add rcx, r13
    rcx = t113;

    // 0x180a52d0f: sub rdx, r10
    rdx = v4606;

    // 0x180a52d12: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3545;

    // 0x180a52d16: imul rdx, rdi
    rdx = v4608;

    // 0x180a52d1a: sub r8, r10
    r8 = v4271;

    // 0x180a52d1d: add r10, rdx
    r10 = v4618;

    // 0x180a52d20: sub r8, rdx
    r8 = t114;

    // 0x180a52d23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3201;

    // 0x180a52d27: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4198;

    // 0x180a52d3f: imul rsi, r15
    rsi = t115;

    // 0x180a52d43: mov r13, r15
    r13 = v4556;

    // 0x180a52d46: add rcx, rsi
    rcx = t116;

    // 0x180a52d53: sub r11, rcx
    r11 = t117;

    // 0x180a52d56: sub rax, rcx
    rax = t118;

    // 0x180a52d59: mov rcx, rbx
    rcx = v4545;

    // 0x180a52d5c: imul r11, rbx
    r11 = v4695;

    // 0x180a52d60: sub rax, r11
    rax = t119;

    // 0x180a52d6d: add rbx, rax
    rbx = t120;

    // 0x180a52d70: imul rbx, r9
    rbx = t121;

    // 0x180a52d74: mov r15, r9
    r15 = v4248;

    // 0x180a52d77: or r15, rcx
    r15 = t122;

    // 0x180a52d93: add rcx, rdx
    rcx = v4754;

    // 0x180a52d96: mov rax, rdi
    rax = v4616;

    // 0x180a52d99: imul rcx, rdi
    rcx = v4756;

    // 0x180a52dad: imul rdi, r13
    rdi = t123;

    // 0x180a52db1: or r13, r15
    r13 = t124;

    // 0x180a52db4: imul r8, r13
    r8 = t125;

    // 0x180a52db8: add r8, r10
    r8 = t126;

    // 0x180a52dbb: mov r9, qword ptr [rbp - 0x40]
    r9 = v4267;

    // 0x180a52dc3: mov r10, qword ptr [rbp - 0x18]
    r10 = v4420;

    // 0x180a52dd7: imul r8, rax
    r8 = v4836;

    // 0x180a52ddb: mov r10, qword ptr [rbp - 0x60]
    r10 = v4273;

    // 0x180a52ddf: sub r10, r14
    r10 = t127;

    // 0x180a52de2: sub r10, r8
    r10 = t128;

    // 0x180a52def: add rax, r10
    rax = t129;

    // 0x180a52df2: imul rax, r13
    rax = t130;

    // 0x180a52e06: add r14, rax
    r14 = t131;

    // 0x180a52e10: mov r8, qword ptr [rbp - 0x58]
    r8 = v4353;

    // 0x180a52e14: or r8, r12
    r8 = v4538;

    // 0x180a52e21: imul rax, r8
    rax = t132;

    // 0x180a52e2f: add r8, rax
    r8 = t133;

    // 0x180a52e32: imul r8, qword ptr [rbp - 0x28]
    r8 = t134;

    // 0x180a52e3e: add rsi, qword ptr [rbp - 0x10]
    rsi = t135;

    // 0x180a52e42: add rsi, r11
    rsi = t136;

    // 0x180a52e4f: add rax, rsi
    rax = t137;

    // 0x180a52e52: add rax, rbx
    rax = t138;

    // 0x180a52e6a: add rax, qword ptr [rbp - 0x78]
    rax = t139;

    // 0x180a52e84: sub rdx, rdi
    rdx = t140;

    // 0x180a52e91: add rsi, rdx
    rsi = t141;

    // 0x180a52e94: imul rsi, r15
    rsi = t142;

    // 0x180a52e98: add rcx, rax
    rcx = v4766;

    // 0x180a52e9b: add rcx, rdi
    rcx = t143;

    // 0x180a52e9e: add rcx, rsi
    rcx = t144;

    // 0x180a52eab: add rax, rcx
    rax = t145;

    // 0x180a52eae: add rax, qword ptr [rbp - 8]
    rax = t146;

    // 0x180a52eb2: mov r12, r9
    r12 = v4811;

    // 0x180a52ebc: pop rbp
    rbp = v2057;

    // 0x1812b3309: mov rbp, rsp
    rbp = v5116;

    // 0x1812b3313: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1812b331b: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x1812b3323: mov r13, qword ptr [r12 + 0x198]
    r13 = v4983;

    // 0x1812b3332: mov r8, r10
    r8 = v5144;

    // 0x1812b3335: sub r8, r11
    r8 = t147;

    // 0x1812b334e: setb cl
    rcx = t148;

    // 0x1812b3365: seta r15b
    r15 = t149;

    // 0x1812b3373: mov rdx, r14
    rdx = v5138;

    // 0x1812b3376: xor rdx, rax
    rdx = t150;

    // 0x1812b3379: imul rdx, rax
    rdx = t151;

    // 0x1812b337d: mov rcx, rdx
    rcx = v5227;

    // 0x1812b3380: shr rcx, 0x3c
    rcx = t152;

    // 0x1812b3384: mov rsi, rdx
    rsi = v5227;

    // 0x1812b3387: shr rsi, 0x20
    rsi = t153;

    // 0x1812b338b: shr rsi, cl
    rsi = t154;

    // 0x1812b338e: imul r8, r15
    r8 = t155;

    // 0x1812b3392: xor rsi, rdx
    rsi = t156;

    // 0x1812b3395: imul rsi, rax
    rsi = t157;

    // 0x1812b33a3: mov rdx, r14
    rdx = v5138;

    // 0x1812b33a6: xor rdx, rax
    rdx = t158;

    // 0x1812b33a9: imul rdx, rax
    rdx = t159;

    // 0x1812b33ad: mov rcx, rdx
    rcx = v5282;

    // 0x1812b33b0: shr rcx, 0x3c
    rcx = t160;

    // 0x1812b33b4: mov rdi, rdx
    rdi = v5282;

    // 0x1812b33b7: shr rdi, 0x20
    rdi = t161;

    // 0x1812b33bb: shr rdi, cl
    rdi = t162;

    // 0x1812b33be: xor rdi, rdx
    rdi = t163;

    // 0x1812b33c1: imul rdi, rax
    rdi = t164;

    // 0x1812b33c5: xor rdi, rsi
    rdi = t165;

    // 0x1812b33d2: xor rdx, rdi
    rdx = t166;

    // 0x1812b33df: mov rdi, r14
    rdi = v5138;

    // 0x1812b33e2: xor rdi, rax
    rdi = t167;

    // 0x1812b33e5: imul rdi, rax
    rdi = t168;

    // 0x1812b33e9: mov rcx, rdi
    rcx = v5349;

    // 0x1812b33ec: shr rcx, 0x3c
    rcx = t169;

    // 0x1812b33f0: mov r9, rdi
    r9 = v5349;

    // 0x1812b33f3: shr r9, 0x20
    r9 = t170;

    // 0x1812b33f7: shr r9, cl
    r9 = t171;

    // 0x1812b33fa: xor r9, rdi
    r9 = t172;

    // 0x1812b33fd: imul r9, rax
    r9 = t173;

    // 0x1812b3401: xor r9, rsi
    r9 = t174;

    // 0x1812b340e: xor rcx, r9
    rcx = t175;

    // 0x1812b3413: or rcx, rdx
    rcx = t176;

    // 0x1812b3416: sete al
    rax = t177;

    // 0x1812b3423: mov rdi, r14
    rdi = v5138;

    // 0x1812b3426: xor rdi, rdx
    rdi = t178;

    // 0x1812b3429: imul rdi, rdx
    rdi = t179;

    // 0x1812b342d: mov rcx, rdi
    rcx = v5432;

    // 0x1812b3430: shr rcx, 0x3c
    rcx = t180;

    // 0x1812b3434: mov r9, rdi
    r9 = v5432;

    // 0x1812b3437: shr r9, 0x20
    r9 = t181;

    // 0x1812b343b: shr r9, cl
    r9 = t182;

    // 0x1812b343e: xor r9, rdi
    r9 = t183;

    // 0x1812b3441: imul r9, rdx
    r9 = t184;

    // 0x1812b3445: xor r9, rsi
    r9 = t185;

    // 0x1812b3455: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1812b3462: sete cl
    rcx = t186;

    // 0x1812b3465: and ecx, eax
    rcx = t187;

    // 0x1812b3467: mov r9, rcx
    r9 = v5496;

    // 0x1812b3478: xor rcx, r13
    rcx = t188;

    // 0x1812b347b: mov rax, r10
    rax = v5144;

    // 0x1812b3481: mov rdx, rax
    rdx = v5527;

    // 0x1812b3484: sub rdx, rcx
    rdx = t189;

    // 0x1812b3491: add rdi, rdx
    rdi = t190;

    // 0x1812b3494: imul rdi, r15
    rdi = t191;

    // 0x1812b3498: add rcx, rbx
    rcx = t192;

    // 0x1812b349b: add rcx, rdi
    rcx = t193;

    // 0x1812b34a8: imul rdx, r9
    rdx = t194;

    // 0x1812b34ac: add rdx, qword ptr [r12 + 0x50]
    rdx = t195;

    // 0x1812b34b8: mov rdx, qword ptr [r12]
    rdx = v4259;

    // 0x1812b34c0: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1812b34c9: mov rdx, qword ptr [r12 + 0x38]
    rdx = v4576;

    // 0x1812b34d2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v4803;

    // 0x1812b34de: mov rdx, qword ptr [r12 + 0x80]
    rdx = v4898;

    // 0x1812b34ed: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1812b34f5: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x1812b3504: mov r9, qword ptr [r12 + 0xf8]
    r9 = v4942;

    // 0x1812b3513: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1812b351b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1812b3540: mov rcx, r10
    rcx = v5144;

    // 0x1812b3543: mov rdi, r10
    rdi = v5144;

    // 0x1812b3546: sub rcx, r9
    rcx = t196;

    // 0x1812b3560: seta r10b
    r10 = t197;

    // 0x1812b3564: mov r8, qword ptr [rbp - 0x70]
    r8 = v5184;

    // 0x1812b3568: or r8, r10
    r8 = t198;

    // 0x1812b356b: imul r8, rcx
    r8 = t199;

    // 0x1812b356f: mov ecx, r13d
    rcx = t200;

    // 0x1812b3572: xor ecx, 0x1d1ead8f
    rcx = t201;

    // 0x1812b3578: add ecx, 0x606004e
    rcx = t202;

    // 0x1812b358c: xor rcx, r13
    rcx = t203;

    // 0x1812b3599: xor r8, r13
    r8 = t204;

    // 0x1812b35a0: sub r8, rcx
    r8 = t205;

    // 0x1812b35ad: add r9, r8
    r9 = t206;

    // 0x1812b35b0: imul r9, r15
    r9 = t207;

    // 0x1812b35b4: sub rax, rcx
    rax = t208;

    // 0x1812b35b7: sub rax, r9
    rax = t209;

    // 0x1812b35c4: add r8, rax
    r8 = t210;

    // 0x1812b35cb: add rcx, rbx
    rcx = t211;

    // 0x1812b35ce: add rcx, r9
    rcx = t212;

    // 0x1812b35d1: imul r8, r10
    r8 = t213;

    // 0x1812b35d5: add rcx, r8
    rcx = t214;

    // 0x1812b35e2: xor rax, r13
    rax = t215;

    // 0x1812b35e5: sub rax, r14
    rax = t216;

    // 0x1812b35f2: add r8, rax
    r8 = t217;

    // 0x1812b35ff: xor rax, r13
    rax = t218;

    // 0x1812b3602: sub rdx, rdi
    rdx = t219;

    // 0x1812b3605: add rdx, rax
    rdx = t220;

    // 0x1812b3612: add r9, rdx
    r9 = t221;

    // 0x1812b3615: mov rdx, rbx
    rdx = v5489;

    // 0x1812b3625: xor rax, r13
    rax = t222;

    // 0x1812b3628: add rdx, rax
    rdx = t223;

    // 0x1812b362b: imul r9, r15
    r9 = t224;

    // 0x1812b362f: sub rdx, r9
    rdx = t225;

    // 0x1812b363c: add rax, rdx
    rax = t226;

    // 0x1812b363f: imul rax, r10
    rax = t227;

    // 0x1812b3643: add rax, r9
    rax = t228;

    // 0x1812b3646: imul r8, r15
    r8 = t229;

    // 0x1812b364a: add r8, r14
    r8 = t230;

    // 0x1812b365c: seta dil
    rdi = t231;

    // 0x1812b367c: xor r14, rdx
    r14 = t232;

    // 0x1812b367f: imul r14, rdx
    r14 = t233;

    // 0x1812b3683: mov rcx, r14
    rcx = v6119;

    // 0x1812b3686: shr rcx, 0x3c
    rcx = t234;

    // 0x1812b368a: mov r8, r14
    r8 = v6119;

    // 0x1812b368d: shr r8, 0x20
    r8 = t235;

    // 0x1812b3691: shr r8, cl
    r8 = t236;

    // 0x1812b3694: xor r8, r14
    r8 = t237;

    // 0x1812b3697: imul r8, rdx
    r8 = t238;

    // 0x1812b369b: xor r8, rsi
    r8 = t239;

    // 0x1812b369e: mov r11, r8
    r11 = v6159;

    // 0x1812b36b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5613;

    // 0x1812b36b6: mov r8, rbx
    r8 = v6181;

    // 0x1812b36b9: xor r8, rsi
    r8 = t240;

    // 0x1812b36bc: imul r8, rsi
    r8 = t241;

    // 0x1812b36c0: mov rcx, r8
    rcx = v6192;

    // 0x1812b36c3: shr rcx, 0x3c
    rcx = t242;

    // 0x1812b36c7: mov rdx, r8
    rdx = v6192;

    // 0x1812b36ca: shr rdx, 0x20
    rdx = t243;

    // 0x1812b36ce: shr rdx, cl
    rdx = t244;

    // 0x1812b36d1: xor rdx, r8
    rdx = t245;

    // 0x1812b36de: mov r9, rbx
    r9 = v6181;

    // 0x1812b36e1: xor r9, r8
    r9 = t246;

    // 0x1812b36e4: imul r9, r8
    r9 = t247;

    // 0x1812b36e8: mov rcx, r9
    rcx = v6239;

    // 0x1812b36eb: shr rcx, 0x3c
    rcx = t248;

    // 0x1812b36ef: mov r14, r9
    r14 = v6239;

    // 0x1812b36f2: shr r14, 0x20
    r14 = t249;

    // 0x1812b36f6: shr r14, cl
    r14 = t250;

    // 0x1812b36f9: imul rdx, rsi
    rdx = t251;

    // 0x1812b36fd: xor r14, r9
    r14 = t252;

    // 0x1812b3700: imul r14, r8
    r14 = t253;

    // 0x1812b3704: xor rdx, r14
    rdx = t254;

    // 0x1812b3711: mov r8, rbx
    r8 = v6181;

    // 0x1812b3714: xor r8, rsi
    r8 = t255;

    // 0x1812b3717: imul r8, rsi
    r8 = t256;

    // 0x1812b371b: mov rcx, r8
    rcx = v6301;

    // 0x1812b371e: shr rcx, 0x3c
    rcx = t257;

    // 0x1812b3722: mov r9, r8
    r9 = v6301;

    // 0x1812b3725: shr r9, 0x20
    r9 = t258;

    // 0x1812b3729: shr r9, cl
    r9 = t259;

    // 0x1812b3736: xor rcx, rdx
    rcx = t260;

    // 0x1812b3739: xor r9, r8
    r9 = t261;

    // 0x1812b373c: imul r9, rsi
    r9 = t262;

    // 0x1812b3740: xor r9, r14
    r9 = t263;

    // 0x1812b374d: xor rsi, r9
    rsi = t264;

    // 0x1812b3750: or rsi, rcx
    rsi = t265;

    // 0x1812b375d: mov r8, rbx
    r8 = v6181;

    // 0x1812b3760: mov rdi, rbx
    rdi = v6181;

    // 0x1812b3763: xor r8, rdx
    r8 = t266;

    // 0x1812b3766: imul r8, rdx
    r8 = t267;

    // 0x1812b376a: mov rcx, r8
    rcx = v6386;

    // 0x1812b376d: shr rcx, 0x3c
    rcx = t268;

    // 0x1812b3771: mov r9, r8
    r9 = v6386;

    // 0x1812b3774: shr r9, 0x20
    r9 = t269;

    // 0x1812b3778: shr r9, cl
    r9 = t270;

    // 0x1812b377b: xor r9, r8
    r9 = t271;

    // 0x1812b377e: imul r9, rdx
    r9 = t272;

    // 0x1812b3782: xor r9, r14
    r9 = t273;

    // 0x1812b378f: xor rcx, r9
    rcx = t274;

    // 0x1812b3792: lea r8, [rax + rbp]
    r8 = t275;

    // 0x1812b3796: add r8, -0xf0
    r8 = t276;

    // 0x1812b379d: neg rax
    rax = t277;

    // 0x1812b37a0: imul rax, qword ptr [rbp - 0x10]
    rax = t278;

    // 0x1812b37af: add r9, r11
    r9 = t279;

    // 0x1812b37b2: imul r9, qword ptr [rbp - 0x20]
    r9 = t280;

    // 0x1812b37b7: mov ebx, r15d
    rbx = t281;

    // 0x1812b37ba: and bl, r13b
    rbx = t282;

    // 0x1812b37c7: sub rdx, r9
    rdx = t283;

    // 0x1812b37ca: movzx r11d, bl
    r11 = t284;

    // 0x1812b37d2: imul rdx, r11
    rdx = t285;

    // 0x1812b37d6: or rcx, rsi
    rcx = t286;

    // 0x1812b37e9: sete al
    rax = t287;

    // 0x1812b37f0: and eax, r15d
    rax = t288;

    // 0x1812b37f3: mov r8, rax
    r8 = v6546;

    // 0x1812b3804: mov rsi, rdi
    rsi = v6377;

    // 0x1812b3807: xor rsi, rax
    rsi = t289;

    // 0x1812b380a: imul rsi, rax
    rsi = t290;

    // 0x1812b380e: mov rcx, rsi
    rcx = v6577;

    // 0x1812b3811: shr rcx, 0x3c
    rcx = t291;

    // 0x1812b3815: mov r11, rsi
    r11 = v6577;

    // 0x1812b3818: shr r11, 0x20
    r11 = t292;

    // 0x1812b381c: shr r11, cl
    r11 = t293;

    // 0x1812b381f: xor r11, rsi
    r11 = t294;

    // 0x1812b3822: imul r11, rax
    r11 = t295;

    // 0x1812b3826: xor r11, r14
    r11 = t296;

    // 0x1812b3829: add rdx, r9
    rdx = t297;

    // 0x1812b382c: sub r11, rdx
    r11 = t298;

    // 0x1812b3839: add rsi, r11
    rsi = t299;

    // 0x1812b383c: imul rsi, r8
    rsi = t300;

    // 0x1812b3840: add rsi, rdx
    rsi = t301;

    // 0x1812b384d: mov rdi, rbx
    rdi = v6535;

    // 0x1812b3850: mov rdx, rbx
    rdx = v6535;

    // 0x1812b3853: xor rdx, rax
    rdx = v6662;

    // 0x1812b385a: mov rcx, rdx
    rcx = v6675;

    // 0x1812b3861: mov r14, rdx
    r14 = v6675;

    // 0x1812b3875: mov r11, rbx
    r11 = v6535;

    // 0x1812b3878: xor r11, r9
    r11 = v6704;

    // 0x1812b387f: mov rcx, r11
    rcx = v6715;

    // 0x1812b3886: mov rbx, r11
    rbx = v6715;

    // 0x1812b388d: shr rbx, cl
    rbx = v6730;

    // 0x1812b38b8: mov r9, rdi
    r9 = v6664;

    // 0x1812b38bb: xor r9, rdx
    r9 = v6782;

    // 0x1812b38c2: mov rcx, r9
    rcx = v6793;

    // 0x1812b38c9: mov r11, r9
    r11 = v6793;

    // 0x1812b38ea: mov edx, r13d
    rdx = t302;

    // 0x1812b38ed: and dl, r10b
    rdx = t303;

    // 0x1812b38fa: sub r15, rsi
    r15 = t304;

    // 0x1812b38fd: movzx edx, dl
    rdx = t305;

    // 0x1812b3904: imul r15, rdx
    r15 = t306;

    // 0x1812b3918: mov r9, rdi
    r9 = v6664;

    // 0x1812b3922: xor r9, rdx
    r9 = v6897;

    // 0x1812b3929: mov rcx, r9
    rcx = v6919;

    // 0x1812b3930: mov r11, r9
    r11 = v6919;

    // 0x1812b3961: mov rbx, rcx
    rbx = v6989;

    // 0x1812b3972: mov r9, rdi
    r9 = v6664;

    // 0x1812b3975: xor r9, rdx
    r9 = v7009;

    // 0x1812b397c: mov rcx, r9
    rcx = v7020;

    // 0x1812b3983: mov rax, r9
    rax = v7020;

    // 0x1812b3997: sub rax, rsi
    rax = t307;

    // 0x1812b399a: sub rax, r15
    rax = t308;

    // 0x1812b39a7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5695;

    // 0x1812b39ab: mov r10, rdi
    r10 = v7085;

    // 0x1812b39ae: xor r10, r9
    r10 = v7083;

    // 0x1812b39b5: mov rcx, r10
    rcx = v7096;

    // 0x1812b39bc: mov rdx, r10
    rdx = v7096;

    // 0x1812b39d0: add r14, rax
    r14 = t309;

    // 0x1812b39e4: mov r10, rdi
    r10 = v7085;

    // 0x1812b39e7: xor r10, r9
    r10 = v7146;

    // 0x1812b39ee: mov rcx, r10
    rcx = v7157;

    // 0x1812b39f5: mov rax, r10
    rax = v7157;

    // 0x1812b3a13: mov r10, rdi
    r10 = v7085;

    // 0x1812b3a16: xor r10, r9
    r10 = v7204;

    // 0x1812b3a1d: mov rcx, r10
    rcx = v7215;

    // 0x1812b3a24: mov r11, r10
    r11 = v7215;

    // 0x1812b3a56: mov r12, r13
    r12 = v5142;

    // 0x1812b3a59: mov edx, r12d
    rdx = t310;

    // 0x1812b3a5c: xor dl, 1
    rdx = t311;

    // 0x1812b3a62: mov ebx, r12d
    rbx = t312;

    // 0x1812b3a6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v6084;

    // 0x1812b3a70: and bl, r11b
    rbx = t313;

    // 0x1812b3a73: lea rdx, [r15 + r14]
    rdx = v6884;

    // 0x1812b3a77: add rdx, rsi
    rdx = t314;

    // 0x1812b3a84: sub r10, rdx
    r10 = t315;

    // 0x1812b3a87: movzx r8d, bl
    r8 = t316;

    // 0x1812b3a8f: imul r10, r8
    r10 = t317;

    // 0x1812b3a96: sete bl
    rbx = t318;

    // 0x1812b3a99: and bl, r11b
    rbx = t318;

    // 0x1812b3aa6: mov r13, rdi
    r13 = v7085;

    // 0x1812b3aa9: xor r13, r9
    r13 = v7378;

    // 0x1812b3ab0: mov rcx, r13
    rcx = v7389;

    // 0x1812b3ab7: mov r11, r13
    r11 = v7389;

    // 0x1812b3ae9: xor rdi, r9
    rdi = v7455;

    // 0x1812b3af0: mov rcx, rdi
    rcx = v7464;

    // 0x1812b3af7: mov r13, rdi
    r13 = v7464;

    // 0x1812b3b11: sub r13, rsi
    r13 = t319;

    // 0x1812b3b14: sub r13, r15
    r13 = t320;

    // 0x1812b3b17: sub r13, r14
    r13 = v7528;

    // 0x1812b3b1a: sub r13, r10
    r13 = t321;

    // 0x1812b3b27: add rax, r13
    rax = t322;

    // 0x1812b3b2a: add rdx, qword ptr [rbp - 0x78]
    rdx = t323;

    // 0x1812b3b2e: add rdx, r10
    rdx = t324;

    // 0x1812b3b3b: add rcx, rdx
    rcx = t325;

    // 0x1812b3b49: add rcx, rax
    rcx = v7580;

    // 0x1812b3b5a: xor rsi, r12
    rsi = t326;

    // 0x1812b3b67: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5626;

    // 0x1812b3b6b: imul rcx, rdi
    rcx = t327;

    // 0x1812b3b6f: mov rax, qword ptr [rbp - 0x60]
    rax = v5489;

    // 0x1812b3b73: add rax, rsi
    rax = t328;

    // 0x1812b3b80: mov rdx, r9
    rdx = v7649;

    // 0x1812b3b83: sub rdx, rax
    rdx = t329;

    // 0x1812b3b86: add rcx, rdx
    rcx = t330;

    // 0x1812b3b89: imul rcx, qword ptr [rbp - 0x20]
    rcx = t331;

    // 0x1812b3b8e: add rsi, rcx
    rsi = t332;

    // 0x1812b3b91: mov r10, qword ptr [rbp - 0x68]
    r10 = v5827;

    // 0x1812b3b95: sub r10, rsi
    r10 = t333;

    // 0x1812b3ba2: add rsi, r10
    rsi = t334;

    // 0x1812b3ba5: imul rsi, qword ptr [rbp - 0x40]
    rsi = t335;

    // 0x1812b3baa: sub rdi, rax
    rdi = t336;

    // 0x1812b3bad: sub rdi, rcx
    rdi = t337;

    // 0x1812b3bb0: sub rdi, rsi
    rdi = t338;

    // 0x1812b3bb3: add rdi, r9
    rdi = t339;

    // 0x1812b3bb6: mov r12, qword ptr [rbp - 0x90]
    r12 = v6664;

    // 0x1812b3bbd: add rdx, r12
    rdx = v7653;

    // 0x1812b3bc0: sub rdx, rcx
    rdx = t340;

    // 0x1812b3bc3: add rcx, rax
    rcx = t341;

    // 0x1812b3bc6: sub rdx, rsi
    rdx = t342;

    // 0x1812b3bc9: add rcx, rsi
    rcx = t343;

    // 0x1812b3bcc: mov rax, rdi
    rax = v7729;

    // 0x1812b3bcf: imul rax, qword ptr [rbp - 0x38]
    rax = t344;

    // 0x1812b3bd4: sub rdx, rax
    rdx = t345;

    // 0x1812b3bd7: sub rdi, rax
    rdi = t346;

    // 0x1812b3bda: add rcx, rax
    rcx = t347;

    // 0x1812b3bdd: mov rax, qword ptr [rbp - 0x48]
    rax = v6989;

    // 0x1812b3be1: or rax, qword ptr [rbp - 0x58]
    rax = v6871;

    // 0x1812b3be9: imul rdx, rax
    rdx = t348;

    // 0x1812b3bed: sub rdi, rdx
    rdi = t349;

    // 0x1812b3bf0: add rcx, rdx
    rcx = t350;

    // 0x1812b3bfd: add r11, rcx
    r11 = t351;

    // 0x1812b3c00: or r8, qword ptr [rbp - 0x50]
    r8 = v7345;

    // 0x1812b3c08: imul rdi, r8
    rdi = t352;

    // 0x1812b3c0c: add r11, rdi
    r11 = t353;

    // 0x1812b3c14: mov r8, qword ptr [rbp - 0x28]
    r8 = v5613;

    // 0x1812b3c18: mov ecx, r8d
    rcx = t354;

    // 0x1812b3c1b: and ecx, eax
    rcx = t355;

    // 0x1812b3c1d: add ecx, ecx
    rcx = t356;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    rsi = t357;

    // 0x1812b3c28: and esi, ebx
    rsi = t358;

    // 0x1812b3c2a: neg ecx
    rcx = t359;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    r9 = t360;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    r9 = t361;

    // 0x1812b3c37: and r9d, ebx
    r9 = t362;

    // 0x1812b3c3a: mov r14, r8
    r14 = v7891;

    // 0x1812b3c3d: shr r14, 0x19
    r14 = t363;

    // 0x1812b3c41: mov rdi, r8
    rdi = v7891;

    // 0x1812b3c44: shr rdi, 0x18
    rdi = t364;

    // 0x1812b3c48: and edi, 0x4ddf56
    rdi = t365;

    // 0x1812b3c53: setb r15b
    r15 = t366;

    // 0x1812b3c5d: seta r10b
    r10 = t367;

    // 0x1812b3c61: add r14d, r15d
    r14 = t368;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    rsi = t369;

    // 0x1812b3c6e: mov ecx, esi
    rcx = t369;

    // 0x1812b3c70: and ecx, ebx
    rcx = t370;

    // 0x1812b3c72: sub esi, edi
    rsi = t371;

    // 0x1812b3c74: sub esi, r10d
    rsi = t372;

    // 0x1812b3c77: mov edx, esi
    rdx = t372;

    // 0x1812b3c79: and edx, ebx
    rdx = t373;

    // 0x1812b3c7b: shl rsi, 0x19
    rsi = t374;

    // 0x1812b3c7f: or rsi, r9
    rsi = t375;

    // 0x1812b3c82: mov r9, r8
    r9 = v7891;

    // 0x1812b3c85: shr r9, 0x32
    r9 = t376;

    // 0x1812b3c89: shr r8, 0x31
    r8 = t377;

    // 0x1812b3c8d: and r8d, 0x15fd
    r8 = t378;

    // 0x1812b3c99: setb al
    rax = t379;

    // 0x1812b3ca5: sete bl
    rbx = t380;

    // 0x1812b3ca8: and ebx, r15d
    rbx = t381;

    // 0x1812b3cab: or ebx, eax
    rbx = t382;

    // 0x1812b3cb1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5101;

    // 0x1812b3cb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7603;

    // 0x1812b3cc3: seta al
    rax = t383;

    // 0x1812b3cc8: or edi, r10d
    rdi = t384;

    // 0x1812b3ccb: sete cl
    rcx = t385;

    // 0x1812b3cce: and ecx, r10d
    rcx = t386;

    // 0x1812b3cd1: or ecx, eax
    rcx = t387;

    // 0x1812b3cd3: add ecx, r8d
    rcx = t388;

    // 0x1812b3cd6: add ebx, r9d
    rbx = t389;

    // 0x1812b3cd9: sub ebx, ecx
    rbx = t390;

    // 0x1812b3ce5: and rax, rsi
    rax = t391;

    // 0x1812b3ce8: add ebx, 0xafe
    rbx = t392;

    // 0x1812b3cee: shl rbx, 0x32
    rbx = t393;

    // 0x1812b3cf2: or rax, rbx
    rax = t394;

    // 0x1812b3cf5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5639;

    // 0x1812b3cfc: sub rdi, rax
    rdi = t395;

    // 0x1812b3cff: mov rcx, rdi
    rcx = v8291;

    // 0x1812b3d02: mov r8, qword ptr [rbp - 0x20]
    r8 = v5496;

    // 0x1812b3d06: imul rcx, r8
    rcx = t396;

    // 0x1812b3d0a: add rax, rcx
    rax = t397;

    // 0x1812b3d0d: mov rdx, r12
    rdx = v7737;

    // 0x1812b3d10: sub rdx, rax
    rdx = t398;

    // 0x1812b3d13: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6500;

    // 0x1812b3d17: imul rdx, rbx
    rdx = t399;

    // 0x1812b3d1b: add rcx, rdx
    rcx = t400;

    // 0x1812b3d1e: mov rsi, rdx
    rsi = v8327;

    // 0x1812b3d21: sub rdi, rcx
    rdi = t401;

    // 0x1812b3d2e: mov r10, qword ptr [rbp - 0x88]
    r10 = v5142;

    // 0x1812b3d35: xor rcx, r10
    rcx = t402;

    // 0x1812b3d38: mov r9, qword ptr [rbp - 0x60]
    r9 = v5489;

    // 0x1812b3d3c: mov rdx, r9
    rdx = v8360;

    // 0x1812b3d3f: sub rdx, rax
    rdx = t403;

    // 0x1812b3d42: add rdx, rcx
    rdx = t404;

    // 0x1812b3d45: add rax, rsi
    rax = t405;

    // 0x1812b3d48: sub rdx, rsi
    rdx = t406;

    // 0x1812b3d4b: mov rcx, rdi
    rcx = v8341;

    // 0x1812b3d4e: mov r11, qword ptr [rbp - 0x38]
    r11 = v6546;

    // 0x1812b3d52: imul rcx, r11
    rcx = t407;

    // 0x1812b3d56: sub rdx, rcx
    rdx = t408;

    // 0x1812b3d63: add rsi, rdx
    rsi = t409;

    // 0x1812b3d66: add rax, rcx
    rax = t410;

    // 0x1812b3d69: mov rdx, rdi
    rdx = v8341;

    // 0x1812b3d6c: sub rdx, rcx
    rdx = t411;

    // 0x1812b3d6f: mov r12, qword ptr [rbp - 0x18]
    r12 = v7811;

    // 0x1812b3d73: imul rsi, r12
    rsi = t412;

    // 0x1812b3d77: add rax, rsi
    rax = t413;

    // 0x1812b3d7a: sub rdx, rsi
    rdx = t414;

    // 0x1812b3d7d: mov r13, qword ptr [rbp - 0x80]
    r13 = v7859;

    // 0x1812b3d81: imul rdx, r13
    rdx = t415;

    // 0x1812b3d85: add rdx, rax
    rdx = t416;

    // 0x1812b3d96: xor rax, r10
    rax = t417;

    // 0x1812b3da3: add rdx, rax
    rdx = t418;

    // 0x1812b3da6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5140;

    // 0x1812b3dad: mov rax, r9
    rax = v8360;

    // 0x1812b3db0: sub rdi, r9
    rdi = t419;

    // 0x1812b3db3: mov r9, qword ptr [rbp - 0x68]
    r9 = v5827;

    // 0x1812b3db7: sub rdi, r9
    rdi = t420;

    // 0x1812b3dba: add r9, rax
    r9 = t421;

    // 0x1812b3dbd: mov r15, qword ptr [rbp - 0x30]
    r15 = v5695;

    // 0x1812b3dc4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5652;

    // 0x1812b3dcb: sub r10, rcx
    r10 = v8540;

    // 0x1812b3dce: mov rsi, r8
    rsi = v8301;

    // 0x1812b3dd1: imul rsi, r10
    rsi = t422;

    // 0x1812b3dd5: add rcx, rsi
    rcx = v8552;

    // 0x1812b3dd8: sub rax, rcx
    rax = t423;

    // 0x1812b3ddb: add rdx, rax
    rdx = t424;

    // 0x1812b3dde: imul rdx, rbx
    rdx = t425;

    // 0x1812b3de2: add rsi, rdx
    rsi = t426;

    // 0x1812b3de5: sub r10, rsi
    r10 = t427;

    // 0x1812b3de8: mov rsi, r15
    rsi = v8536;

    // 0x1812b3deb: sub rsi, rcx
    rsi = t428;

    // 0x1812b3dee: lea rax, [rcx + rdx]
    rax = t429;

    // 0x1812b3df2: sub rsi, rdx
    rsi = t430;

    // 0x1812b3df5: mov rcx, r10
    rcx = v8592;

    // 0x1812b3df8: imul rcx, r11
    rcx = t431;

    // 0x1812b3dfc: add rax, rcx
    rax = t432;

    // 0x1812b3dff: sub rsi, rcx
    rsi = t433;

    // 0x1812b3e02: sub r10, rcx
    r10 = t434;

    // 0x1812b3e05: imul rsi, r12
    rsi = t435;

    // 0x1812b3e09: add rax, rsi
    rax = t436;

    // 0x1812b3e0c: sub r10, rsi
    r10 = t437;

    // 0x1812b3e0f: imul r10, r13
    r10 = t438;

    // 0x1812b3e13: add r10, rax
    r10 = t439;

    // 0x1812b3e27: mov rax, r8
    rax = v8301;

    // 0x1812b3e2a: imul rdx, r8
    rdx = t440;

    // 0x1812b3e2e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5667;

    // 0x1812b3e35: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5708;

    // 0x1812b3e3c: sub rsi, rcx
    rsi = v8701;

    // 0x1812b3e3f: imul rax, rsi
    rax = t441;

    // 0x1812b3e43: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5693;

    // 0x1812b3e4a: sub r8, rcx
    r8 = v8717;

    // 0x1812b3e4d: add rcx, rax
    rcx = v8713;

    // 0x1812b3e50: sub r8, rax
    r8 = t442;

    // 0x1812b3e53: sub rsi, rax
    rsi = t443;

    // 0x1812b3e56: mov rax, r8
    rax = v8735;

    // 0x1812b3e59: imul rax, rbx
    rax = t444;

    // 0x1812b3e5d: mov r10, rbx
    r10 = v8325;

    // 0x1812b3e60: add rcx, rax
    rcx = t445;

    // 0x1812b3e63: sub rsi, rax
    rsi = t446;

    // 0x1812b3e66: sub r8, rax
    r8 = t447;

    // 0x1812b3e69: mov rax, rsi
    rax = v8767;

    // 0x1812b3e6c: imul rax, r11
    rax = t448;

    // 0x1812b3e70: sub r8, rax
    r8 = t449;

    // 0x1812b3e73: imul r8, r12
    r8 = t450;

    // 0x1812b3e77: add rcx, rax
    rcx = t451;

    // 0x1812b3e7a: sub rsi, rax
    rsi = t452;

    // 0x1812b3e7d: add rcx, r8
    rcx = t453;

    // 0x1812b3e80: sub rsi, r8
    rsi = t454;

    // 0x1812b3e83: imul rsi, r13
    rsi = t455;

    // 0x1812b3e87: add rsi, rcx
    rsi = t456;

    // 0x1812b3e91: movzx eax, byte ptr [rbp - 1]
    rax = t457;

    // 0x1812b3e95: mov ecx, eax
    rcx = t457;

    // 0x1812b3e97: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5184;

    // 0x1812b3e9b: or al, sil
    rax = t458;

    // 0x1812b3e9e: mov r8b, byte ptr [rbp - 2]
    r8 = t459;

    // 0x1812b3ea2: or r8b, sil
    r8 = t460;

    // 0x1812b3ea5: and r8b, al
    r8 = t461;

    // 0x1812b3ea8: mov eax, r8d
    rax = t462;

    // 0x1812b3eab: and ecx, 1
    rcx = t463;

    // 0x1812b3eae: or rcx, rsi
    rcx = t464;

    // 0x1812b3eb1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6871;

    // 0x1812b3eb5: or rcx, rbx
    rcx = t465;

    // 0x1812b3eb8: or rcx, r11
    rcx = t466;

    // 0x1812b3ebb: mov r8, r11
    r8 = v8398;

    // 0x1812b3ebe: or rcx, r13
    rcx = t467;

    // 0x1812b3ec1: or r13, rbx
    r13 = t468;

    // 0x1812b3ec4: movzx eax, al
    rax = t469;

    // 0x1812b3ec7: or r13, rax
    r13 = t470;

    // 0x1812b3eca: mov r11, qword ptr [rbp - 0x48]
    r11 = v6989;

    // 0x1812b3ece: or r13, r11
    r13 = v8941;

    // 0x1812b3edb: imul rax, r13
    rax = t471;

    // 0x1812b3ee9: add rsi, rax
    rsi = t472;

    // 0x1812b3eec: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t473;

    // 0x1812b3f05: add rax, rdi
    rax = t474;

    // 0x1812b3f08: or rcx, r11
    rcx = v8923;

    // 0x1812b3f0b: imul rcx, rax
    rcx = t475;

    // 0x1812b3f19: add rax, r9
    rax = t476;

    // 0x1812b3f1c: add rax, rcx
    rax = t477;

    // 0x1812b3f30: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6159;

    // 0x1812b3f37: sub rax, rcx
    rax = t478;

    // 0x1812b3f3a: add rcx, qword ptr [rbp - 0x78]
    rcx = t479;

    // 0x1812b3f3e: mov rsi, rcx
    rsi = v9050;

    // 0x1812b3f4b: add rcx, rsi
    rcx = t480;

    // 0x1812b3f4e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7345;

    // 0x1812b3f52: imul rax, r9
    rax = t481;

    // 0x1812b3f56: add rcx, rax
    rcx = t482;

    // 0x1812b3f6a: add rax, rdx
    rax = t483;

    // 0x1812b3f6d: imul rax, r10
    rax = t484;

    // 0x1812b3f71: sub rdx, rax
    rdx = t485;

    // 0x1812b3f7e: add rcx, rdx
    rcx = t486;

    // 0x1812b3f81: imul rcx, r8
    rcx = t487;

    // 0x1812b3f85: sub rdx, rcx
    rdx = t488;

    // 0x1812b3f92: add rsi, rdx
    rsi = t489;

    // 0x1812b3f95: imul rsi, rbx
    rsi = t490;

    // 0x1812b3f99: sub rdx, rsi
    rdx = t491;

    // 0x1812b3fa6: add rdi, rdx
    rdi = t492;

    // 0x1812b3fad: sub rdx, rdi
    rdx = v9153;

    // 0x1812b3fba: add r8, rdx
    r8 = t493;

    // 0x1812b3fbd: imul r8, r9
    r8 = t494;

    // 0x1812b3fc1: sub rdx, r8
    rdx = t495;

    // 0x1812b3fce: add r9, rdx
    r9 = t496;

    // 0x1812b3fd9: add rax, qword ptr [rbp - 0xe8]
    rax = t497;

    // 0x1812b3fe0: add rax, rcx
    rax = t498;

    // 0x1812b3fe3: add rax, rsi
    rax = t499;

    // 0x1812b3fe6: add rax, rdi
    rax = v9235;

    // 0x1812b3fe9: add rax, r8
    rax = t500;

    // 0x1812b3fec: add rax, r9
    rax = v9251;

    // 0x1812b3ff9: add rcx, rax
    rcx = t501;

    // 0x1812b3ffc: add rcx, qword ptr [rbp - 0x10]
    rcx = t502;

    // 0x1812b4000: mov r12, r14
    r12 = v8169;

    // 0x1812b400a: pop rbp
    rbp = v5111;

    // 0x18039c30e: mov rsp, r12
    rsp = v9285;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7881;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8468;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8674;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8837;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8973;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9019;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039c31e: call qword ptr [rip - 0x6b50c]
    rsp = 0x7fff001feff8;

    // 0x2: add al, 0
    rax = 0x50;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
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
    *(uint8_t*)0x7fff001fee7f = t510;
    *(uint8_t*)0x7fff001fee7e = t511;
    *(uint8_t*)0x7fff001fee7d = t512;
    *(uint8_t*)0x7fff001fee7c = t513;
    *(uint8_t*)0x7fff001fee7b = t514;
    *(uint8_t*)0x7fff001fee7a = t515;
    *(uint8_t*)0x7fff001fee79 = t516;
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
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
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
    *(uint8_t*)0x7fff001feebf = t524;
    *(uint8_t*)0x7fff001feebe = t525;
    *(uint8_t*)0x7fff001feebd = t526;
    *(uint8_t*)0x7fff001feebc = t527;
    *(uint8_t*)0x7fff001feebb = t528;
    *(uint8_t*)0x7fff001feeba = t529;
    *(uint8_t*)0x7fff001feeb9 = t530;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t531;
    *(uint8_t*)0x7fff001feec6 = t532;
    *(uint8_t*)0x7fff001feec5 = t533;
    *(uint8_t*)0x7fff001feec4 = t534;
    *(uint8_t*)0x7fff001feec3 = t535;
    *(uint8_t*)0x7fff001feec2 = t536;
    *(uint8_t*)0x7fff001feec1 = t537;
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
    *(uint8_t*)0x7fff001feee7 = t538;
    *(uint8_t*)0x7fff001feee6 = t539;
    *(uint8_t*)0x7fff001feee5 = t540;
    *(uint8_t*)0x7fff001feee4 = t541;
    *(uint8_t*)0x7fff001feee3 = t542;
    *(uint8_t*)0x7fff001feee2 = t543;
    *(uint8_t*)0x7fff001feee1 = t544;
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
    *(uint8_t*)0x7fff001feeff = t545;
    *(uint8_t*)0x7fff001feefe = t546;
    *(uint8_t*)0x7fff001feefd = t547;
    *(uint8_t*)0x7fff001feefc = t548;
    *(uint8_t*)0x7fff001feefb = t549;
    *(uint8_t*)0x7fff001feefa = t550;
    *(uint8_t*)0x7fff001feef9 = t551;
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
    *(uint8_t*)0x7fff001fef0f = t552;
    *(uint8_t*)0x7fff001fef0e = t553;
    *(uint8_t*)0x7fff001fef0d = t554;
    *(uint8_t*)0x7fff001fef0c = t555;
    *(uint8_t*)0x7fff001fef0b = t556;
    *(uint8_t*)0x7fff001fef0a = t557;
    *(uint8_t*)0x7fff001fef09 = t558;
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
    *(uint8_t*)0x7fff001fef37 = t559;
    *(uint8_t*)0x7fff001fef36 = t560;
    *(uint8_t*)0x7fff001fef35 = t561;
    *(uint8_t*)0x7fff001fef34 = t562;
    *(uint8_t*)0x7fff001fef33 = t563;
    *(uint8_t*)0x7fff001fef32 = t564;
    *(uint8_t*)0x7fff001fef31 = t565;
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
    *(uint8_t*)0x7fff001fef67 = t566;
    *(uint8_t*)0x7fff001fef66 = t567;
    *(uint8_t*)0x7fff001fef65 = t568;
    *(uint8_t*)0x7fff001fef64 = t569;
    *(uint8_t*)0x7fff001fef63 = t570;
    *(uint8_t*)0x7fff001fef62 = t571;
    *(uint8_t*)0x7fff001fef61 = t572;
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
    *(uint8_t*)0x7fff001fef7f = t573;
    *(uint8_t*)0x7fff001fef7e = t574;
    *(uint8_t*)0x7fff001fef7d = t575;
    *(uint8_t*)0x7fff001fef7c = t576;
    *(uint8_t*)0x7fff001fef7b = t577;
    *(uint8_t*)0x7fff001fef7a = t578;
    *(uint8_t*)0x7fff001fef79 = t579;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t580;
    *(uint8_t*)0x7fff001fefbe = t581;
    *(uint8_t*)0x7fff001fefbd = t582;
    *(uint8_t*)0x7fff001fefbc = t583;
    *(uint8_t*)0x7fff001fefbb = t584;
    *(uint8_t*)0x7fff001fefba = t585;
    *(uint8_t*)0x7fff001fefb9 = t586;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d647c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ad4fbe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ad4fcf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a52717: push rbp
    *(uint8_t*)0x7fff001fee37 = t580;
    *(uint8_t*)0x7fff001fee36 = t581;
    *(uint8_t*)0x7fff001fee35 = t582;
    *(uint8_t*)0x7fff001fee34 = t583;
    *(uint8_t*)0x7fff001fee33 = t584;
    *(uint8_t*)0x7fff001fee32 = t585;
    *(uint8_t*)0x7fff001fee31 = t586;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a5272a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180a5274f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa457a430ae68a1ab;

    // 0x180a52755: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x180a52765: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa457a430ae68a1ac;

    // 0x180a5277d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x180a5279b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2918;

    // 0x180a527ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3f290c0a2512615a;

    // 0x180a527b2: mov dword ptr [rbp - 0x1c], esi
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x180a5288b: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3201;

    // 0x180a528dc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf3d8e7279ee94b50;

    // 0x180a528ed: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3315;

    // 0x180a529b8: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3545;

    // 0x180a52a08: cmp r12, rax
    *(bytes<0>*)<sym> = t587;

    // 0x180a52a33: movzx ecx, r9b
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x180a52a37: and r15d, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x180a52a3a: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t591;
    *(uint8_t*)0x7fff001fedce = t592;
    *(uint8_t*)0x7fff001fedcd = t593;
    *(uint8_t*)0x7fff001fedcc = t594;
    *(uint8_t*)0x7fff001fedcb = t595;
    *(uint8_t*)0x7fff001fedca = t596;
    *(uint8_t*)0x7fff001fedc9 = t597;
    *(uint64_t*)0x7fff001fedc8 = v3702;

    // 0x180a52a48: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t598;
    *(uint8_t*)0x7fff001fedbe = t599;
    *(uint8_t*)0x7fff001fedbd = t600;
    *(uint8_t*)0x7fff001fedbc = t601;
    *(uint8_t*)0x7fff001fedbb = t602;
    *(uint8_t*)0x7fff001fedba = t603;
    *(uint8_t*)0x7fff001fedb9 = t604;
    *(uint64_t*)0x7fff001fedb8 = v3731;

    // 0x180a52b6b: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4071;

    // 0x180a52bc8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4198;

    // 0x180a52be5: and r9d, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x180a52c01: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t606;
    *(uint8_t*)0x7fff001fedd6 = t607;
    *(uint8_t*)0x7fff001fedd5 = t608;
    *(uint8_t*)0x7fff001fedd4 = t609;
    *(uint8_t*)0x7fff001fedd3 = t610;
    *(uint8_t*)0x7fff001fedd2 = t611;
    *(uint8_t*)0x7fff001fedd1 = t612;
    *(uint64_t*)0x7fff001fedd0 = v4273;

    // 0x180a52c0c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4286;

    // 0x180a52c29: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t613;
    *(uint8_t*)0x7fff001fee2e = t614;
    *(uint8_t*)0x7fff001fee2d = t615;
    *(uint8_t*)0x7fff001fee2c = t616;
    *(uint8_t*)0x7fff001fee2b = t617;
    *(uint8_t*)0x7fff001fee2a = t618;
    *(uint8_t*)0x7fff001fee29 = t619;
    *(uint64_t*)0x7fff001fee28 = v4307;

    // 0x180a52c44: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x3f290c0a25126159;

    // 0x180a52c4b: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4353;

    // 0x180a52c8c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4420;

    // 0x180a52cc3: mov dword ptr [rbx + r12], edx
    *(uint32_t*)0x7fff001feda8 = 0xc1dd265c;

    // 0x180a52cc7: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v4259;

    // 0x180a52d04: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4267;

    // 0x180a52d08: mov qword ptr [rsi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t627;
    *(uint8_t*)0x7fff001fee7e = t628;
    *(uint8_t*)0x7fff001fee7d = t629;
    *(uint8_t*)0x7fff001fee7c = t630;
    *(uint8_t*)0x7fff001fee7b = t631;
    *(uint8_t*)0x7fff001fee7a = t632;
    *(uint8_t*)0x7fff001fee79 = t633;
    *(uint64_t*)0x7fff001fee78 = v4576;

    // 0x180a52d2e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4650;

    // 0x180a52dbf: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t634;
    *(uint8_t*)0x7fff001feebe = t635;
    *(uint8_t*)0x7fff001feebd = t636;
    *(uint8_t*)0x7fff001feebc = t637;
    *(uint8_t*)0x7fff001feebb = t638;
    *(uint8_t*)0x7fff001feeba = t639;
    *(uint8_t*)0x7fff001feeb9 = t640;
    *(uint64_t*)0x7fff001feeb8 = v4803;

    // 0x180a52e09: mov qword ptr [r9 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t641;
    *(uint8_t*)0x7fff001feec6 = t642;
    *(uint8_t*)0x7fff001feec5 = t643;
    *(uint8_t*)0x7fff001feec4 = t644;
    *(uint8_t*)0x7fff001feec3 = t645;
    *(uint8_t*)0x7fff001feec2 = t646;
    *(uint8_t*)0x7fff001feec1 = t647;
    *(uint64_t*)0x7fff001feec0 = v4898;

    // 0x180a52e37: mov qword ptr [r9 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t648;
    *(uint8_t*)0x7fff001fef3e = t649;
    *(uint8_t*)0x7fff001fef3d = t650;
    *(uint8_t*)0x7fff001fef3c = t651;
    *(uint8_t*)0x7fff001fef3b = t652;
    *(uint8_t*)0x7fff001fef3a = t653;
    *(uint8_t*)0x7fff001fef39 = t654;
    *(uint64_t*)0x7fff001fef38 = v4942;

    // 0x180a52e55: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v4983;

    // 0x180a52e6e: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v5012;

    // 0x1812b3308: push rbp
    *(uint8_t*)0x7fff001fee37 = t669;
    *(uint8_t*)0x7fff001fee36 = t670;
    *(uint8_t*)0x7fff001fee35 = t671;
    *(uint8_t*)0x7fff001fee34 = t672;
    *(uint8_t*)0x7fff001fee33 = t673;
    *(uint8_t*)0x7fff001fee32 = t674;
    *(uint8_t*)0x7fff001fee31 = t675;
    *(uint64_t*)0x7fff001fee30 = v5111;

    // 0x1812b3338: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t676;
    *(uint8_t*)0x7fff001fed7e = t677;
    *(uint8_t*)0x7fff001fed7d = t678;
    *(uint8_t*)0x7fff001fed7c = t679;
    *(uint8_t*)0x7fff001fed7b = t680;
    *(uint8_t*)0x7fff001fed7a = t681;
    *(uint8_t*)0x7fff001fed79 = t682;
    *(uint64_t*)0x7fff001fed78 = v5140;

    // 0x1812b334b: cmp r13, rax
    *(bytes<0>*)<sym> = t683;

    // 0x1812b3351: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5184;

    // 0x1812b3362: cmp r13, rax
    *(bytes<0>*)<sym> = t684;

    // 0x1812b3452: cmp r9, rcx
    *(bytes<0>*)<sym> = t685;

    // 0x1812b3465: and ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x1812b346a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t687;
    *(uint8_t*)0x7fff001fee16 = t688;
    *(uint8_t*)0x7fff001fee15 = t689;
    *(uint8_t*)0x7fff001fee14 = t690;
    *(uint8_t*)0x7fff001fee13 = t691;
    *(uint8_t*)0x7fff001fee12 = t692;
    *(uint8_t*)0x7fff001fee11 = t693;
    *(uint64_t*)0x7fff001fee10 = v5496;

    // 0x1812b34b1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t694;
    *(uint8_t*)0x7fff001fed4e = t695;
    *(uint8_t*)0x7fff001fed4d = t696;
    *(uint8_t*)0x7fff001fed4c = t697;
    *(uint8_t*)0x7fff001fed4b = t698;
    *(uint8_t*)0x7fff001fed4a = t699;
    *(uint8_t*)0x7fff001fed49 = t700;
    *(uint64_t*)0x7fff001fed48 = v5581;

    // 0x1812b34bc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t701;
    *(uint8_t*)0x7fff001fedbe = t702;
    *(uint8_t*)0x7fff001fedbd = t703;
    *(uint8_t*)0x7fff001fedbc = t704;
    *(uint8_t*)0x7fff001fedbb = t705;
    *(uint8_t*)0x7fff001fedba = t706;
    *(uint8_t*)0x7fff001fedb9 = t707;
    *(uint64_t*)0x7fff001fedb8 = v5600;

    // 0x1812b34c5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t708;
    *(uint8_t*)0x7fff001fee0e = t709;
    *(uint8_t*)0x7fff001fee0d = t710;
    *(uint8_t*)0x7fff001fee0c = t711;
    *(uint8_t*)0x7fff001fee0b = t712;
    *(uint8_t*)0x7fff001fee0a = t713;
    *(uint8_t*)0x7fff001fee09 = t714;
    *(uint64_t*)0x7fff001fee08 = v5613;

    // 0x1812b34ce: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t715;
    *(uint8_t*)0x7fff001fee1e = t716;
    *(uint8_t*)0x7fff001fee1d = t717;
    *(uint8_t*)0x7fff001fee1c = t718;
    *(uint8_t*)0x7fff001fee1b = t719;
    *(uint8_t*)0x7fff001fee1a = t720;
    *(uint8_t*)0x7fff001fee19 = t721;
    *(uint64_t*)0x7fff001fee18 = v5626;

    // 0x1812b34d7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t722;
    *(uint8_t*)0x7fff001fed8e = t723;
    *(uint8_t*)0x7fff001fed8d = t724;
    *(uint8_t*)0x7fff001fed8c = t725;
    *(uint8_t*)0x7fff001fed8b = t726;
    *(uint8_t*)0x7fff001fed8a = t727;
    *(uint8_t*)0x7fff001fed89 = t728;
    *(uint64_t*)0x7fff001fed88 = v5639;

    // 0x1812b34e6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t729;
    *(uint8_t*)0x7fff001fed76 = t730;
    *(uint8_t*)0x7fff001fed75 = t731;
    *(uint8_t*)0x7fff001fed74 = t732;
    *(uint8_t*)0x7fff001fed73 = t733;
    *(uint8_t*)0x7fff001fed72 = t734;
    *(uint8_t*)0x7fff001fed71 = t735;
    *(uint64_t*)0x7fff001fed70 = v5652;

    // 0x1812b34fd: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t736;
    *(uint8_t*)0x7fff001fed5e = t737;
    *(uint8_t*)0x7fff001fed5d = t738;
    *(uint8_t*)0x7fff001fed5c = t739;
    *(uint8_t*)0x7fff001fed5b = t740;
    *(uint8_t*)0x7fff001fed5a = t741;
    *(uint8_t*)0x7fff001fed59 = t742;
    *(uint64_t*)0x7fff001fed58 = v5667;

    // 0x1812b350c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t743;
    *(uint8_t*)0x7fff001fed56 = t744;
    *(uint8_t*)0x7fff001fed55 = t745;
    *(uint8_t*)0x7fff001fed54 = t746;
    *(uint8_t*)0x7fff001fed53 = t747;
    *(uint8_t*)0x7fff001fed52 = t748;
    *(uint8_t*)0x7fff001fed51 = t749;
    *(uint64_t*)0x7fff001fed50 = v5680;

    // 0x1812b3523: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5695;

    // 0x1812b352b: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5708;

    // 0x1812b353c: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001fed47 = t750;
    *(uint8_t*)0x7fff001fed46 = t751;
    *(uint8_t*)0x7fff001fed45 = t752;
    *(uint8_t*)0x7fff001fed44 = t753;
    *(uint8_t*)0x7fff001fed43 = t754;
    *(uint8_t*)0x7fff001fed42 = t755;
    *(uint8_t*)0x7fff001fed41 = t756;
    *(uint64_t*)0x7fff001fed40 = v5665;

    // 0x1812b3549: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t757;
    *(uint8_t*)0x7fff001fed6e = t758;
    *(uint8_t*)0x7fff001fed6d = t759;
    *(uint8_t*)0x7fff001fed6c = t760;
    *(uint8_t*)0x7fff001fed6b = t761;
    *(uint8_t*)0x7fff001fed6a = t762;
    *(uint8_t*)0x7fff001fed69 = t763;
    *(uint64_t*)0x7fff001fed68 = v5693;

    // 0x1812b355d: cmp r13, r8
    *(bytes<0>*)<sym> = t764;

    // 0x1812b356f: mov ecx, r13d
    *(bytes<0>*)<sym> = t765;

    // 0x1812b3572: xor ecx, 0x1d1ead8f
    *(bytes<0>*)<sym> = t766;

    // 0x1812b3578: add ecx, 0x606004e
    *(bytes<0>*)<sym> = t767;

    // 0x1812b357e: mov dword ptr [r8 + r9], ecx
    *(uint8_t*)0x3 = t768;
    *(uint8_t*)0x2 = t769;
    *(uint8_t*)0x1 = t770;
    *(uint8_t*)0x0 = t771;
    *(uint32_t*)0x0 = v5800;

    // 0x1812b359c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t772;
    *(uint8_t*)0x7fff001fedce = t773;
    *(uint8_t*)0x7fff001fedcd = t774;
    *(uint8_t*)0x7fff001fedcc = t775;
    *(uint8_t*)0x7fff001fedcb = t776;
    *(uint8_t*)0x7fff001fedca = t777;
    *(uint8_t*)0x7fff001fedc9 = t778;
    *(uint64_t*)0x7fff001fedc8 = v5827;

    // 0x1812b35c7: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v5489;

    // 0x1812b3659: cmp r13, rdx
    *(bytes<0>*)<sym> = t779;

    // 0x1812b3660: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6084;

    // 0x1812b366e: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff037 = t780;
    *(uint8_t*)0x7fff001ff036 = t781;
    *(uint8_t*)0x7fff001ff035 = t782;
    *(uint8_t*)0x7fff001ff034 = t783;
    *(uint8_t*)0x7fff001ff033 = t784;
    *(uint8_t*)0x7fff001ff032 = t785;
    *(uint8_t*)0x7fff001ff031 = t786;
    *(uint64_t*)0x7fff001ff030 = v6059;

    // 0x1812b36a1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t787;
    *(uint8_t*)0x7fff001fed86 = t788;
    *(uint8_t*)0x7fff001fed85 = t789;
    *(uint8_t*)0x7fff001fed84 = t790;
    *(uint8_t*)0x7fff001fed83 = t791;
    *(uint8_t*)0x7fff001fed82 = t792;
    *(uint8_t*)0x7fff001fed81 = t793;
    *(uint64_t*)0x7fff001fed80 = v6159;

    // 0x1812b37b7: mov ebx, r15d
    *(bytes<0>*)<sym> = t794;

    // 0x1812b37ca: movzx r11d, bl
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x1812b37ce: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t797;
    *(uint8_t*)0x7fff001fedf6 = t798;
    *(uint8_t*)0x7fff001fedf5 = t799;
    *(uint8_t*)0x7fff001fedf4 = t800;
    *(uint8_t*)0x7fff001fedf3 = t801;
    *(uint8_t*)0x7fff001fedf2 = t802;
    *(uint8_t*)0x7fff001fedf1 = t803;
    *(uint64_t*)0x7fff001fedf0 = v6500;

    // 0x1812b37d9: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v5101;

    // 0x1812b37ec: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t804;
    *(uint8_t*)0x7fff001fee2e = t804;

    // 0x1812b37f0: and eax, r15d
    *(bytes<0>*)<sym> = t805;

    // 0x1812b37f6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t806;
    *(uint8_t*)0x7fff001fedfe = t807;
    *(uint8_t*)0x7fff001fedfd = t808;
    *(uint8_t*)0x7fff001fedfc = t809;
    *(uint8_t*)0x7fff001fedfb = t810;
    *(uint8_t*)0x7fff001fedfa = t811;
    *(uint8_t*)0x7fff001fedf9 = t812;
    *(uint64_t*)0x7fff001fedf8 = v6546;

    // 0x1812b38ea: mov edx, r13d
    *(bytes<0>*)<sym> = t765;

    // 0x1812b38fd: movzx edx, dl
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x1812b3900: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t815;
    *(uint8_t*)0x7fff001fedde = t816;
    *(uint8_t*)0x7fff001feddd = t817;
    *(uint8_t*)0x7fff001feddc = t818;
    *(uint8_t*)0x7fff001feddb = t819;
    *(uint8_t*)0x7fff001fedda = t820;
    *(uint8_t*)0x7fff001fedd9 = t821;
    *(uint64_t*)0x7fff001fedd8 = v6871;

    // 0x1812b391b: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6664;

    // 0x1812b3951: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x749489f0c82a1817;

    // 0x1812b3964: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6989;

    // 0x1812b3a59: mov edx, r12d
    *(bytes<0>*)<sym> = t822;

    // 0x1812b3a5f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t823;
    *(uint8_t*)0x7fff001fee2f = t823;

    // 0x1812b3a62: mov ebx, r12d
    *(bytes<0>*)<sym> = t822;

    // 0x1812b3a65: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t824;
    *(uint8_t*)0x7fff001fedae = t825;
    *(uint8_t*)0x7fff001fedad = t826;
    *(uint8_t*)0x7fff001fedac = t827;
    *(uint8_t*)0x7fff001fedab = t828;
    *(uint8_t*)0x7fff001fedaa = t829;
    *(uint8_t*)0x7fff001feda9 = t830;
    *(uint64_t*)0x7fff001feda8 = v5142;

    // 0x1812b3a87: movzx r8d, bl
    *(bytes<0>*)<sym> = t831;
    *(bytes<0>*)<sym> = t832;

    // 0x1812b3a8b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t833;
    *(uint8_t*)0x7fff001fede6 = t834;
    *(uint8_t*)0x7fff001fede5 = t835;
    *(uint8_t*)0x7fff001fede4 = t836;
    *(uint8_t*)0x7fff001fede3 = t837;
    *(uint8_t*)0x7fff001fede2 = t838;
    *(uint8_t*)0x7fff001fede1 = t839;
    *(uint64_t*)0x7fff001fede0 = v7345;

    // 0x1812b3ad8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x343cf2bffb07ed49;

    // 0x1812b3b42: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7495;

    // 0x1812b3b4c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t840;
    *(uint8_t*)0x7fff001fee26 = t841;
    *(uint8_t*)0x7fff001fee25 = t842;
    *(uint8_t*)0x7fff001fee24 = t843;
    *(uint8_t*)0x7fff001fee23 = t844;
    *(uint8_t*)0x7fff001fee22 = t845;
    *(uint8_t*)0x7fff001fee21 = t846;
    *(uint64_t*)0x7fff001fee20 = v7603;

    // 0x1812b3be5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t847;
    *(uint8_t*)0x7fff001fee1e = t848;
    *(uint8_t*)0x7fff001fee1d = t849;
    *(uint8_t*)0x7fff001fee1c = t850;
    *(uint8_t*)0x7fff001fee1b = t819;
    *(uint8_t*)0x7fff001fee1a = t820;
    *(uint8_t*)0x7fff001fee19 = t821;
    *(uint64_t*)0x7fff001fee18 = v7811;

    // 0x1812b3c04: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t851;
    *(uint8_t*)0x7fff001fedb6 = t852;
    *(uint8_t*)0x7fff001fedb5 = t853;
    *(uint8_t*)0x7fff001fedb4 = t854;
    *(uint8_t*)0x7fff001fedb3 = t837;
    *(uint8_t*)0x7fff001fedb2 = t838;
    *(uint8_t*)0x7fff001fedb1 = t839;
    *(uint64_t*)0x7fff001fedb0 = v7859;

    // 0x1812b3c18: mov ecx, r8d
    *(bytes<0>*)<sym> = t855;

    // 0x1812b3c1b: and ecx, eax
    *(bytes<0>*)<sym> = t856;

    // 0x1812b3c1d: add ecx, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t858;

    // 0x1812b3c28: and esi, ebx
    *(bytes<0>*)<sym> = t859;

    // 0x1812b3c2a: neg ecx
    *(bytes<0>*)<sym> = t860;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    *(bytes<0>*)<sym> = t861;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    *(bytes<0>*)<sym> = t862;

    // 0x1812b3c37: and r9d, ebx
    *(bytes<0>*)<sym> = t863;

    // 0x1812b3c48: and edi, 0x4ddf56
    *(bytes<0>*)<sym> = t864;

    // 0x1812b3c51: cmp esi, eax
    *(bytes<0>*)<sym> = t865;

    // 0x1812b3c5a: cmp r9d, esi
    *(bytes<0>*)<sym> = t866;

    // 0x1812b3c61: add r14d, r15d
    *(bytes<0>*)<sym> = t867;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t868;

    // 0x1812b3c70: and ecx, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x1812b3c72: sub esi, edi
    *(bytes<0>*)<sym> = t870;

    // 0x1812b3c74: sub esi, r10d
    *(bytes<0>*)<sym> = t871;

    // 0x1812b3c79: and edx, ebx
    *(bytes<0>*)<sym> = t872;

    // 0x1812b3c8d: and r8d, 0x15fd
    *(bytes<0>*)<sym> = t873;

    // 0x1812b3c96: cmp ecx, r13d
    *(bytes<0>*)<sym> = t874;

    // 0x1812b3c9e: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t875;

    // 0x1812b3ca8: and ebx, r15d
    *(bytes<0>*)<sym> = t876;

    // 0x1812b3cab: or ebx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x1812b3caf: cmp edx, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x1812b3cbc: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t879;
    *(uint8_t*)0x7fff001fee46 = t880;
    *(uint8_t*)0x7fff001fee45 = t881;
    *(uint8_t*)0x7fff001fee44 = t882;
    *(uint8_t*)0x7fff001fee43 = t883;
    *(uint8_t*)0x7fff001fee42 = t884;
    *(uint8_t*)0x7fff001fee41 = t885;
    *(uint64_t*)0x7fff001fee40 = v8171;

    // 0x1812b3cbf: mov qword ptr [r14 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t886;
    *(uint8_t*)0x7fff001fee7e = t887;
    *(uint8_t*)0x7fff001fee7d = t888;
    *(uint8_t*)0x7fff001fee7c = t889;
    *(uint8_t*)0x7fff001fee7b = t890;
    *(uint8_t*)0x7fff001fee7a = t891;
    *(uint8_t*)0x7fff001fee79 = t892;
    *(uint64_t*)0x7fff001fee78 = v7881;

    // 0x1812b3cc8: or edi, r10d
    *(bytes<0>*)<sym> = t893;

    // 0x1812b3cce: and ecx, r10d
    *(bytes<0>*)<sym> = t894;

    // 0x1812b3cd1: or ecx, eax
    *(bytes<0>*)<sym> = t895;

    // 0x1812b3cd3: add ecx, r8d
    *(bytes<0>*)<sym> = t896;

    // 0x1812b3cd6: add ebx, r9d
    *(bytes<0>*)<sym> = t897;

    // 0x1812b3cd9: sub ebx, ecx
    *(bytes<0>*)<sym> = t898;

    // 0x1812b3ce8: add ebx, 0xafe
    *(bytes<0>*)<sym> = t899;

    // 0x1812b3d88: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t900;
    *(uint8_t*)0x7fff001feebe = t901;
    *(uint8_t*)0x7fff001feebd = t902;
    *(uint8_t*)0x7fff001feebc = t903;
    *(uint8_t*)0x7fff001feebb = t904;
    *(uint8_t*)0x7fff001feeba = t905;
    *(uint8_t*)0x7fff001feeb9 = t906;
    *(uint64_t*)0x7fff001feeb8 = v8468;

    // 0x1812b3e16: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t907;
    *(uint8_t*)0x7fff001feec6 = t908;
    *(uint8_t*)0x7fff001feec5 = t909;
    *(uint8_t*)0x7fff001feec4 = t910;
    *(uint8_t*)0x7fff001feec3 = t911;
    *(uint8_t*)0x7fff001feec2 = t912;
    *(uint8_t*)0x7fff001feec1 = t913;
    *(uint64_t*)0x7fff001feec0 = v8674;

    // 0x1812b3e8a: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t914;
    *(uint8_t*)0x7fff001fef0e = t915;
    *(uint8_t*)0x7fff001fef0d = t916;
    *(uint8_t*)0x7fff001fef0c = t917;
    *(uint8_t*)0x7fff001fef0b = t918;
    *(uint8_t*)0x7fff001fef0a = t919;
    *(uint8_t*)0x7fff001fef09 = t920;
    *(uint64_t*)0x7fff001fef08 = v8837;

    // 0x1812b3e91: movzx eax, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t921;

    // 0x1812b3ea8: mov eax, r8d
    *(bytes<0>*)<sym> = t922;

    // 0x1812b3eab: and ecx, 1
    *(bytes<0>*)<sym> = t923;

    // 0x1812b3ec4: movzx eax, al
    *(bytes<0>*)<sym> = t924;
    *(bytes<0>*)<sym> = t925;

    // 0x1812b3ef4: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t926;
    *(uint8_t*)0x7fff001fef3e = t927;
    *(uint8_t*)0x7fff001fef3d = t928;
    *(uint8_t*)0x7fff001fef3c = t929;
    *(uint8_t*)0x7fff001fef3b = t930;
    *(uint8_t*)0x7fff001fef3a = t931;
    *(uint8_t*)0x7fff001fef39 = t932;
    *(uint64_t*)0x7fff001fef38 = v8973;

    // 0x1812b3f1f: mov qword ptr [r14 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t933;
    *(uint8_t*)0x7fff001fef7e = t934;
    *(uint8_t*)0x7fff001fef7d = t935;
    *(uint8_t*)0x7fff001fef7c = t936;
    *(uint8_t*)0x7fff001fef7b = t937;
    *(uint8_t*)0x7fff001fef7a = t938;
    *(uint8_t*)0x7fff001fef79 = t939;
    *(uint64_t*)0x7fff001fef78 = v9019;

    // 0x1812b3f59: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t940;
    *(uint8_t*)0x7fff001fefde = t941;
    *(uint8_t*)0x7fff001fefdd = t942;
    *(uint8_t*)0x7fff001fefdc = t943;
    *(uint8_t*)0x7fff001fefdb = t944;
    *(uint8_t*)0x7fff001fefda = t945;
    *(uint8_t*)0x7fff001fefd9 = t946;
    *(uint64_t*)0x7fff001fefd8 = v9076;

    // 0x18039c311: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x18039c316;

    // 0x18039c31e: call qword ptr [rip - 0x6b50c]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x18039c324;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x50 = 0xe0;
```
