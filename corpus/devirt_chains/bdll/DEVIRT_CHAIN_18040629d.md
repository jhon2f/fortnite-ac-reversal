# Devirtualized pseudocode — chain bdll_18040629d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040629d` |
| seed | `0xcce23812b31d8f29` |
| insns_emulated | `4000` |
| expected_insns | `1518` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4ff1a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1451 |
| raw mem_writes | 6413 |
| stmts after lifting | 3192 |
| constant-only writes before fold | 1328 |
| constant-only writes after fold  | 1328 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 881 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4ff1a9
```

## CSE common sub-expressions

```
    t1 = (v2792 + v2820)
    t2 = (v2792 >> 0x23)
    t3 = (v2822 & v2831)
    t4 = zext<?>(v2848)
    t5 = (v2849 << 0x23)
    t6 = (v2857 | v2833)
    t7 = (v3186 - v2871)
    t8 = (v3379 ^ v3377)
    t9 = (v3381 * v3377)
   t10 = (v3392 >> 0x3c)
   t11 = (v3401 >> 0x20)
   t12 = (v3403 >> (zext<64>(extract<7:0>(v3394)) & 0x3f))
   t13 = (v3410 ^ v3388)
   t14 = (v3417 * v3377)
   t15 = (v3430 ^ v3428)
   t16 = (v3432 * v3428)
   t17 = (v3443 >> 0x3c)
   t18 = (v3452 >> 0x20)
   t19 = (v3454 >> (zext<64>(extract<7:0>(v3445)) & 0x3f))
   t20 = (v3461 ^ v3439)
   t21 = (v3468 * v3428)
   t22 = (v3475 ^ v3424)
   t23 = (v3486 ^ v3479)
   t24 = (v3497 ^ v3495)
   t25 = (v3499 * v3495)
   t26 = (v3510 >> 0x3c)
   t27 = (v3519 >> 0x20)
   t28 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t29 = (v3528 ^ v3506)
   t30 = (v3535 * v3495)
   t31 = (v3542 ^ v3424)
   t32 = (v3553 ^ v3546)
   t33 = (v3573 - v3198)
   t34 = (v3555 | v3488)
   t35 = concat(0x0, ((v3641 == 1) ? 0x1 : 0x0))
   t36 = (v3647 ^ v3645)
   t37 = (v3649 * v3645)
   t38 = (v3660 >> 0x3c)
   t39 = (v3669 >> 0x20)
   t40 = (v3671 >> (zext<64>(extract<7:0>(v3662)) & 0x3f))
   t41 = (v3678 ^ v3656)
   t42 = (v3685 * v3645)
   t43 = (v3692 ^ v3424)
   t44 = concat(0x0, ((v3711 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3717)
   t46 = (v3753 * v3751)
   t47 = (v3766 + v2234)
   t48 = (v3827 - v3575)
   t49 = (v3850 + v3840)
   t50 = (v3865 + v3857)
   t51 = (v3879 + v3840)
   t52 = (v3894 + v3886)
   t53 = (v3180 ^ v3915)
   t54 = (v3917 * v3915)
   t55 = (v3928 >> 0x3c)
   t56 = (v3937 >> 0x20)
   t57 = (v3939 >> (zext<64>(extract<7:0>(v3930)) & 0x3f))
   t58 = (v3946 ^ v3924)
   t59 = (v3974 * v3915)
   t60 = (v3981 ^ v3424)
   t61 = (v4032 + v3985)
   t62 = (v4034 * v3725)
   t63 = (v4046 - v4042)
   t64 = (v4392 - v4091)
   t65 = (v4621 - v4091)
   t66 = (v4652 + v4631)
   t67 = (v4666 ^ v4664)
   t68 = (v4668 * v4664)
   t69 = (v4679 >> 0x3c)
   t70 = (v4688 >> 0x20)
   t71 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
   t72 = (v4706 ^ v4704)
   t73 = (v4708 * v4704)
   t74 = (v4719 >> 0x3c)
   t75 = (v4728 >> 0x20)
   t76 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t77 = (v4697 ^ v4675)
   t78 = (v4744 * v4664)
   t79 = (v4737 ^ v4715)
   t80 = (v4755 * v4704)
   t81 = (v4762 ^ v4751)
   t82 = (v4773 ^ v4766)
   t83 = (v4784 ^ v4782)
   t84 = (v4786 * v4782)
   t85 = (v4797 >> 0x3c)
   t86 = (v4806 >> 0x20)
   t87 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
   t88 = (v4815 ^ v4793)
   t89 = (v4822 * v4782)
   t90 = (v4829 ^ v4751)
   t91 = (v4840 ^ v4833)
   t92 = (v4876 - v4868)
   t93 = (v4842 | v4775)
   t94 = concat(0x0, ((v4908 == 1) ? 0x1 : 0x0))
   t95 = (v5068 ^ v5066)
   t96 = (v5070 * v5066)
   t97 = (v5081 >> 0x3c)
   t98 = (v5090 >> 0x20)
   t99 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
  t100 = (v5099 ^ v5077)
  t101 = (v5128 * v5066)
  t102 = (v5135 ^ v4751)
  t103 = concat(0x0, ((v5161 == 1) ? 0x1 : 0x0))
  t104 = (v4662 ^ v5167)
  t105 = (v5169 * v5167)
  t106 = (v5180 >> 0x3c)
  t107 = (v5189 >> 0x20)
  t108 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
  t109 = (v5198 ^ v5176)
  t110 = (v5214 * v5167)
  t111 = (v5221 ^ v4751)
  t112 = (v5225 - v4091)
  t113 = (v5264 + v5256)
  t114 = (v4868 + v4918)
  t115 = (v5290 + v5282)
  t116 = -(v5430)
  t117 = zext<?>(v5454)
  t118 = (v5457 | v5338)
  t119 = -(v5459)
  t120 = (v5455 + v5466)
  t121 = (v5474 + 0x1ff)
  t122 = (v5455 + v5338)
  t123 = concat(0x0, ((v5501 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5517)
  t125 = (v5476 & v5421)
  t126 = (v5518 << 0x23)
  t127 = (v5526 - v5542)
  t128 = (v5550 + v5533)
  t129 = (v5574 - v5576)
  t130 = (v5610 + v5578)
  t131 = (v5572 - v5542)
  t132 = -(v5740)
  t133 = -(v5576)
  t134 = (v5873 + v5854)
  t135 = -(v5977)
  t136 = (v5993 >> 0x3)
  t137 = (v6004 - v6002)
  t138 = -(v6002)
  t139 = -(v6092)
  t140 = (v5995 - v6092)
  t141 = (v5977 - v6175)
  t142 = (v6319 - v6321)
  t143 = (v6331 + v6323)
  t144 = concat(extract<63:8>(v6084), 0x1)
  t145 = (v6493 + v6487)
  t146 = (v6520 * v6522)
  t147 = (v6528 + v6524)
  t148 = (v6564 - v6544)
  t149 = (v6631 + v3985)
  t150 = (v6633 * v6522)
  t151 = (v6645 - v6641)
  t152 = (v6655 + v6647)
  t153 = (v6679 - v6671)
  t154 = (v6671 + v4918)
  t155 = (v6697 + v6689)
  t156 = (v6740 + v6732)
  t157 = (v6762 + v6754)
  t158 = (v6786 + v6776)
  t159 = (v6808 + v6800)
  t160 = (v6862 + v6854)
  t161 = (v6864 + v5315)
  t162 = concat(0x0, (((~(v6945) & ~(v6949)) == 1) ? 0x1 : 0x0))
  t163 = (v6966 ^ v6932)
  t164 = (v6968 + v6977)
  t165 = (v6993 + v6985)
  t166 = (v6995 * v6953)
  t167 = concat(0x0, (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0))
  t168 = (v6930 ^ v7051)
  t169 = (v7055 * v7051)
  t170 = (v7066 >> 0x3c)
  t171 = (v7075 >> 0x20)
  t172 = (v7077 >> (zext<64>(extract<7:0>(v7068)) & 0x3f))
  t173 = (v7093 ^ v7091)
  t174 = (v7095 * v7091)
  t175 = (v7106 >> 0x3c)
  t176 = (v7115 >> 0x20)
  t177 = (v7117 >> (zext<64>(extract<7:0>(v7108)) & 0x3f))
  t178 = (v7084 ^ v7062)
  t179 = (v7131 * v7051)
  t180 = (v7124 ^ v7102)
  t181 = (v7142 * v7091)
  t182 = (v7149 ^ v7138)
  t183 = (v7160 ^ v7153)
  t184 = (v7182 ^ v7169)
  t185 = (v7184 * v7169)
  t186 = (v7195 >> 0x3c)
  t187 = (v7204 >> 0x20)
  t188 = (v7206 >> (zext<64>(extract<7:0>(v7197)) & 0x3f))
  t189 = (v7213 ^ v7191)
  t190 = (v7220 * v7169)
  t191 = (v7227 ^ v7138)
  t192 = (v7249 ^ v7242)
  t193 = (v7251 | v7162)
  t194 = concat(0x0, ((v7270 == 1) ? 0x1 : 0x0))
  t195 = (v7276 ^ v7274)
  t196 = (v7278 * v7274)
  t197 = (v7289 >> 0x3c)
  t198 = (v7298 >> 0x20)
  t199 = (v7300 >> (zext<64>(extract<7:0>(v7291)) & 0x3f))
  t200 = (v7307 ^ v7285)
  t201 = (v7314 * v7274)
  t202 = (v7321 ^ v7138)
  t203 = concat(0x0, ((v7340 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7346)
  t205 = (v7360 ^ v7358)
  t206 = (v7362 * v7358)
  t207 = (v7373 >> 0x3c)
  t208 = (v7382 >> 0x20)
  t209 = (v7384 >> (zext<64>(extract<7:0>(v7375)) & 0x3f))
  t210 = (v7411 ^ v7398)
  t211 = (v7413 * v7398)
  t212 = (v7424 >> 0x3c)
  t213 = (v7433 >> 0x20)
  t214 = (v7435 >> (zext<64>(extract<7:0>(v7426)) & 0x3f))
  t215 = (v7391 ^ v7369)
  t216 = (v7449 * v7358)
  t217 = (v7442 ^ v7420)
  t218 = (v7460 * v7398)
  t219 = (v7456 ^ v7467)
  t220 = (v7478 ^ v7471)
  t221 = (v7489 ^ v7487)
  t222 = (v7491 * v7487)
  t223 = (v7502 >> 0x3c)
  t224 = (v7511 >> 0x20)
  t225 = (v7513 >> (zext<64>(extract<7:0>(v7504)) & 0x3f))
  t226 = (v7520 ^ v7498)
  t227 = (v7527 * v7487)
  t228 = (v7534 ^ v7467)
  t229 = (v7545 ^ v7538)
  t230 = zext<?>(v7554)
  t231 = concat(extract<63:8>(v7555), (extract<7:0>(v6932) ^ 0x1))
  t232 = (v7547 | v7480)
  t233 = concat(extract<63:8>(v7480), ((v7573 == 1) ? 0x1 : 0x0))
  t234 = (v7579 ^ v7577)
  t235 = (v7581 * v7577)
  t236 = (v7592 >> 0x3c)
  t237 = (v7601 >> 0x20)
  t238 = (v7603 >> (zext<64>(extract<7:0>(v7594)) & 0x3f))
  t239 = (v7610 ^ v7588)
  t240 = (v7617 * v7577)
  t241 = concat(extract<63:8>(v7480), (((v7573 == 1) ? 0x1 : 0x0) & (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0)))
  t242 = (v7624 ^ v7467)
  t243 = concat(0x0, ((v7652 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v7659)
  t245 = zext<?>(v7662)
  t246 = (v7683 ^ v6932)
  t247 = (v7685 + v6977)
  t248 = (v7700 + v7692)
  t249 = (v7710 * v7354)
  t250 = (v7723 + v2234)
  t251 = (v7702 * v7858)
  t252 = (v7877 ^ v6932)
  t253 = (v7890 - v7881)
  t254 = (v7906 + v7898)
  t255 = concat(extract<63:8>(v6932), ((v7011 == 1) ? 0x1 : 0x0))
  t256 = concat(extract<63:8>(v6932), (((v7011 == 1) ? 0x1 : 0x0) | (extract<7:0>(v6932) ^ 0x1)))
  t257 = zext<?>(v7926)
  t258 = zext<?>(v7929)
  t259 = (v7930 | v7670)
  t260 = (v7955 * v7763)
  t261 = (v7985 * v7763)
  t262 = (v7993 * v7991)
  t263 = (v7987 + v7995)
  t264 = (v7843 + v8010)
  t265 = (v7908 * v7628)
  t266 = concat(0x0, (((~(v8079) & ~(v8083)) == 1) ? 0x1 : 0x0))
  t267 = (v8050 + v7881)
  t268 = (v8095 ^ v7879)
  t269 = (v8097 - v8087)
  t270 = (v8112 + v8104)
  t271 = (v8114 * v8085)
  t272 = (v8126 ^ v7879)
  t273 = (v8128 - v8087)
  t274 = (v8137 - v8122)
  t275 = (v8153 + v8145)
  t276 = (v8087 + v7888)
  t277 = (v8163 + v8122)
  t278 = (v8181 ^ v8179)
  t279 = (v8183 * v8179)
  t280 = (v8194 >> 0x3c)
  t281 = (v8203 >> 0x20)
  t282 = (v8205 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t283 = (v8155 * v7858)
  t284 = (v8171 + v8219)
  t285 = (v8212 ^ v8190)
  t286 = (v8231 * v8179)
  t287 = (v8238 ^ v7138)
  t288 = (v7356 ^ v8260)
  t289 = (v8262 * v8260)
  t290 = (v8273 >> 0x3c)
  t291 = (v8282 >> 0x20)
  t292 = (v8284 >> (zext<64>(extract<7:0>(v8275)) & 0x3f))
  t293 = (v8291 ^ v8269)
  t294 = (v8298 * v8260)
  t295 = (v8305 ^ v7467)
  t296 = (v8329 + v8242)
  t297 = (v8331 * v7354)
  t298 = zext<?>(v8345)
  t299 = (v8364 - v8339)
  t300 = (v8366 * v8346)
  t301 = (v8374 + v8339)
  t302 = (v8386 - v8378)
  t303 = (v8396 + v8388)
  t304 = (v8398 * v7663)
  t305 = (v8412 ^ v8410)
  t306 = (v8414 * v8410)
  t307 = (v8425 >> 0x3c)
  t308 = (v8434 >> 0x20)
  t309 = (v8436 >> (zext<64>(extract<7:0>(v8427)) & 0x3f))
  t310 = (v8406 + v8378)
  t311 = (v8443 ^ v8421)
  t312 = (v8458 * v8410)
  t313 = (v8471 ^ v8469)
  t314 = (v8473 * v8469)
  t315 = (v8484 >> 0x3c)
  t316 = (v8493 >> 0x20)
  t317 = (v8495 >> (zext<64>(extract<7:0>(v8486)) & 0x3f))
  t318 = (v8502 ^ v8480)
  t319 = (v8509 * v8469)
  t320 = (v8516 ^ v8465)
  t321 = (v8527 ^ v8520)
  t322 = (v8538 ^ v8536)
  t323 = (v8540 * v8536)
  t324 = (v8551 >> 0x3c)
  t325 = (v8560 >> 0x20)
  t326 = (v8562 >> (zext<64>(extract<7:0>(v8553)) & 0x3f))
  t327 = (v8569 ^ v8547)
  t328 = (v8576 * v8536)
  t329 = (v8583 ^ v8465)
  t330 = (v8596 ^ v8594)
  t331 = (v8598 * v8594)
  t332 = (v8609 >> 0x3c)
  t333 = (v8618 >> 0x20)
  t334 = (v8620 >> (zext<64>(extract<7:0>(v8611)) & 0x3f))
  t335 = (v8634 ^ v8587)
  t336 = (v8636 | v8529)
  t337 = (v8627 ^ v8605)
  t338 = (v8650 * v8594)
  t339 = (v8657 ^ v8465)
  t340 = (v8668 ^ v8661)
  t341 = zext<?>(v8677)
  t342 = concat(extract<63:8>(v8678), ((((~(v8079) & ~(v8083)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8680)))
  t343 = (v8700 - v8450)
  t344 = zext<?>(v8711)
  t345 = (v8702 * v8712)
  t346 = (v8670 | v8643)
  t347 = concat(0x0, ((v8741 == 1) ? 0x1 : 0x0))
  t348 = (v7761 ^ v8749)
  t349 = (v8751 * v8749)
  t350 = (v8762 >> 0x3c)
  t351 = (v8771 >> 0x20)
  t352 = (v8773 >> (zext<64>(extract<7:0>(v8764)) & 0x3f))
  t353 = zext<?>(v8787)
  t354 = (v8780 ^ v8758)
  t355 = (v8795 * v8749)
  t356 = (v8802 ^ v8465)
  t357 = (v8806 - v8450)
  t358 = (v8813 - v8725)
  t359 = (v8882 + v8821)
  t360 = (v8884 * v8788)
  t361 = zext<?>(v9041)
  t362 = concat(extract<63:8>(v9042), (extract<7:0>(v8680) & (((~(v6945) & ~(v6949)) == 1) ? 0x1 : 0x0)))
  t363 = (v8725 + v9037)
  t364 = (v9053 + v8450)
  t365 = (v9063 - v9055)
  t366 = zext<?>(v9074)
  t367 = (v9065 * v9075)
  t368 = concat(extract<63:8>(v9075), 0x0)
  t369 = (v9055 + v9284)
  t370 = (v9294 + v9284)
  t371 = (v9296 * v9304)
  t372 = (v9321 + v9284)
  t373 = (v9284 - v9306)
  t374 = (v9350 + v9342)
  t375 = (v9342 + v9277)
  t376 = (v9277 - v8450)
  t377 = (v9390 - v8725)
  t378 = (v9398 - v9037)
  t379 = (v9406 - v9088)
  t380 = (v9422 + v9414)
  t381 = (v9286 + v9088)
  t382 = (v9440 + v9432)
  t383 = (v9488 * v9495)
  t384 = (v9501 * v9503)
  t385 = (v9505 + v9497)
  t386 = (v9517 * v9519)
  t387 = (v9525 + v9521)
  t388 = (v9527 * v9304)
  t389 = (v9521 - v9535)
  t390 = (v9547 + v9539)
  t391 = (v9549 * v9557)
  t392 = (v9539 - v9559)
  t393 = (v9582 + v9574)
  t394 = (v9584 * v9592)
  t395 = (v9574 - v9594)
  t396 = (v9617 + v9609)
  t397 = (v9619 * v8788)
  t398 = (v9642 | v9592)
  t399 = (v9495 * v9503)
  t400 = (v9655 * v9644)
  t401 = (v9661 - v9657)
  t402 = (v9663 + v9651)
  t403 = (v8010 + v8842)
  t404 = (v9679 - v9657)
  t405 = (v9657 + v9509)
  t406 = (v9681 * v9075)
  t407 = (v9671 - v9697)
  t408 = (v9689 + v9697)
  t409 = (v9753 * v9755)
  t410 = (v9755 - v9761)
  t411 = (v9771 * v9763)
  t412 = (v9761 + v9773)
  t413 = (v9757 - v9777)
  t414 = (v9785 * v9304)
  t415 = (v9793 | v9519)
  t416 = (v9799 | v9557)
  t417 = (v9829 * v9810)
  t418 = (v9840 ^ v9842)
  t419 = (v9855 - v9851)
  t420 = (v9857 + v9844)
  t421 = -(v9851)
  t422 = (v9875 * v9644)
  t423 = (v9865 - v9883)
  t424 = (v9895 + v9887)
  t425 = (v9836 + v9883)
  t426 = (v9913 - v9905)
  t427 = (v9883 + v9851)
  t428 = (v9897 * v9931)
  t429 = (v9915 - v9933)
  t430 = (v9923 + v9933)
  t431 = (v9773 + v9795)
  t432 = (v9763 - v9978)
  t433 = (v9994 ^ v9842)
  t434 = (v9853 - v9777)
  t435 = (v10003 + v9996)
  t436 = (v10019 * v7663)
  t437 = (v10011 - v9795)
  t438 = (v10025 - v10021)
  t439 = (v10041 + v10033)
  t440 = (v10043 * v9644)
  t441 = (v10055 - v9777)
  t442 = (v10057 - v9795)
  t443 = (v10065 - v10021)
  t444 = (v10073 - v10051)
  t445 = (v10051 + v10021)
  t446 = (v9795 + v9777)
  t447 = (v9986 - v10089)
  t448 = (v10097 + v10089)
  t449 = (v10081 * v9931)
  t450 = (v10105 - v10121)
  t451 = (v10113 + v10121)
  t452 = (v10170 * v10172)
  t453 = (v10178 * v10172)
  t454 = (v10186 * v10184)
  t455 = (v10188 + v10174)
  t456 = (v10180 * v10168)
  t457 = (v9644 | v9931)
  t458 = (v10211 * v10172)
  t459 = (v10219 + v10200)
  t460 = (v10227 * v10204)
  t461 = (v10172 * v10184)
  t462 = (v10239 + v10200)
  t463 = (v10192 + v10235)
  t464 = (v10243 - v10235)
  t465 = concat(extract<63:8>(v10235), (extract<7:0>(v6932) ^ 0x1))
  t466 = concat(extract<63:8>(v10174), ((v8058 == 1) ? 0x1 : 0x0))
  t467 = concat(extract<63:8>(v10235), ((extract<7:0>(v6932) ^ 0x1) | ((v8058 == 1) ? 0x1 : 0x0)))
  t468 = concat(0x545226aa0c9aa3, ((v8741 == 0) ? 0x1 : 0x0))
  t469 = concat(0x545226aa0c9aa3, (((v8741 == 0) ? 0x1 : 0x0) | ((v8058 == 1) ? 0x1 : 0x0)))
  t470 = concat(0x545226aa0c9aa3, ((((v8741 == 0) ? 0x1 : 0x0) | ((v8058 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v6932) ^ 0x1) | ((v8058 == 1) ? 0x1 : 0x0))))
  t471 = (v9609 - v10319)
  t472 = (v10329 + v10321)
  t473 = (v10331 * v9931)
  t474 = concat(extract<63:8>(v10339), (v9073 | ((((v8741 == 0) ? 0x1 : 0x0) | ((v8058 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v6932) ^ 0x1) | ((v8058 == 1) ? 0x1 : 0x0)))))
  t475 = zext<?>(v10363)
  t476 = (v10366 * v10354)
  t477 = (v10396 + v8309)
  t478 = (v10398 * v7663)
  t479 = (v10410 - v10406)
  t480 = (v10420 + v10412)
  t481 = (v10406 + v9306)
  t482 = (v10440 + v10438)
  t483 = (v10473 + v8242)
  t484 = (v10321 - v10341)
  t485 = (v10502 + v10494)
  t486 = (v9535 + v7729)
  t487 = (v10516 + v9559)
  t488 = (v10524 + v9594)
  t489 = (v10532 + v10319)
  t490 = (v10540 + v10341)
  t491 = (v10564 + v10556)
  t492 = (v10566 + v9467)
  t493 = (v10758 * v10756)
  t494 = (v10764 >> 0x20)
  t495 = (v10773 >> 0x3c)
  t496 = (v10766 >> (zext<64>(extract<7:0>(v10775)) & 0x3f))
  t497 = (v10782 ^ v10760)
  t498 = (v10791 * v10756)
  t499 = (v10798 ^ v10754)
  t500 = (v10809 * v10802)
  t501 = -(v10811)
  t502 = (v10827 * v10802)
  t503 = -(v10829)
  t504 = (v10845 * v10802)
  t505 = -(v10847)
  t506 = (v10863 * v10802)
  t507 = (v10869 ^ v10754)
  t508 = (v10871 ^ v10865)
  t509 = (v10885 * v10802)
  t510 = (v10891 - v10887)
  t511 = extract<63:56>(v2059)
  t512 = extract<55:48>(v2059)
  t513 = extract<47:40>(v2059)
  t514 = extract<39:32>(v2059)
  t515 = extract<31:24>(v2059)
  t516 = extract<23:16>(v2059)
  t517 = extract<15:8>(v2059)
  t518 = extract<63:56>(v2050)
  t519 = extract<55:48>(v2050)
  t520 = extract<47:40>(v2050)
  t521 = extract<39:32>(v2050)
  t522 = extract<31:24>(v2050)
  t523 = extract<23:16>(v2050)
  t524 = extract<15:8>(v2050)
  t525 = extract<63:56>(v2056)
  t526 = extract<55:48>(v2056)
  t527 = extract<47:40>(v2056)
  t528 = extract<39:32>(v2056)
  t529 = extract<31:24>(v2056)
  t530 = extract<23:16>(v2056)
  t531 = extract<15:8>(v2056)
  t532 = extract<63:56>(v2048)
  t533 = extract<55:48>(v2048)
  t534 = extract<47:40>(v2048)
  t535 = extract<39:32>(v2048)
  t536 = extract<31:24>(v2048)
  t537 = extract<23:16>(v2048)
  t538 = extract<15:8>(v2048)
  t539 = extract<63:56>(v2049)
  t540 = extract<55:48>(v2049)
  t541 = extract<47:40>(v2049)
  t542 = extract<39:32>(v2049)
  t543 = extract<31:24>(v2049)
  t544 = extract<23:16>(v2049)
  t545 = extract<15:8>(v2049)
  t546 = extract<63:56>(v2055)
  t547 = extract<55:48>(v2055)
  t548 = extract<47:40>(v2055)
  t549 = extract<39:32>(v2055)
  t550 = extract<31:24>(v2055)
  t551 = extract<23:16>(v2055)
  t552 = extract<15:8>(v2055)
  t553 = extract<63:56>(v2054)
  t554 = extract<55:48>(v2054)
  t555 = extract<47:40>(v2054)
  t556 = extract<39:32>(v2054)
  t557 = extract<31:24>(v2054)
  t558 = extract<23:16>(v2054)
  t559 = extract<15:8>(v2054)
  t560 = extract<63:56>(v2051)
  t561 = extract<55:48>(v2051)
  t562 = extract<47:40>(v2051)
  t563 = extract<39:32>(v2051)
  t564 = extract<31:24>(v2051)
  t565 = extract<23:16>(v2051)
  t566 = extract<15:8>(v2051)
  t567 = extract<63:56>(v2247)
  t568 = extract<55:48>(v2247)
  t569 = extract<47:40>(v2247)
  t570 = extract<39:32>(v2247)
  t571 = extract<31:24>(v2247)
  t572 = extract<23:16>(v2247)
  t573 = extract<15:8>(v2247)
  t574 = extract<63:56>(v2058)
  t575 = extract<55:48>(v2058)
  t576 = extract<47:40>(v2058)
  t577 = extract<39:32>(v2058)
  t578 = extract<31:24>(v2058)
  t579 = extract<23:16>(v2058)
  t580 = extract<15:8>(v2058)
  t581 = extract<63:56>(v2053)
  t582 = extract<55:48>(v2053)
  t583 = extract<47:40>(v2053)
  t584 = extract<39:32>(v2053)
  t585 = extract<31:24>(v2053)
  t586 = extract<23:16>(v2053)
  t587 = extract<15:8>(v2053)
  t588 = extract<63:56>(v2057)
  t589 = extract<55:48>(v2057)
  t590 = extract<47:40>(v2057)
  t591 = extract<39:32>(v2057)
  t592 = extract<31:24>(v2057)
  t593 = extract<23:16>(v2057)
  t594 = extract<15:8>(v2057)
  t595 = extract<63:56>(v2792)
  t596 = extract<55:48>(v2792)
  t597 = extract<47:40>(v2792)
  t598 = extract<39:32>(v2792)
  t599 = extract<31:24>(v2792)
  t600 = extract<23:16>(v2792)
  t601 = extract<15:8>(v2792)
  t602 = (v2833 - v2820)
  t603 = ((extract<31:0>(v2824) + 0xffffffff) + zext<?>(v2842))
  t604 = extract<63:56>(v2871)
  t605 = extract<55:48>(v2871)
  t606 = extract<47:40>(v2871)
  t607 = extract<39:32>(v2871)
  t608 = extract<31:24>(v2871)
  t609 = extract<23:16>(v2871)
  t610 = extract<15:8>(v2871)
  t611 = extract<63:56>(v3614)
  t612 = extract<55:48>(v3614)
  t613 = extract<47:40>(v3614)
  t614 = extract<39:32>(v3614)
  t615 = extract<31:24>(v3614)
  t616 = extract<23:16>(v3614)
  t617 = extract<15:8>(v3614)
  t618 = (v3696 - v3703)
  t619 = (extract<31:0>(v3715) & extract<31:0>(v3643))
  t620 = extract<63:56>(v3725)
  t621 = extract<55:48>(v3725)
  t622 = extract<47:40>(v3725)
  t623 = extract<39:32>(v3725)
  t624 = extract<31:24>(v3717)
  t625 = extract<23:16>(v3717)
  t626 = extract<15:8>(v3717)
  t627 = extract<63:56>(v3770)
  t628 = extract<55:48>(v3770)
  t629 = extract<47:40>(v3770)
  t630 = extract<39:32>(v3770)
  t631 = extract<31:24>(v3770)
  t632 = extract<23:16>(v3770)
  t633 = extract<15:8>(v3770)
  t634 = extract<63:56>(v3827)
  t635 = extract<55:48>(v3827)
  t636 = extract<47:40>(v3827)
  t637 = extract<39:32>(v3827)
  t638 = extract<31:24>(v3827)
  t639 = extract<23:16>(v3827)
  t640 = extract<15:8>(v3827)
  t641 = extract<63:56>(v3985)
  t642 = extract<55:48>(v3985)
  t643 = extract<47:40>(v3985)
  t644 = extract<39:32>(v3985)
  t645 = extract<31:24>(v3985)
  t646 = extract<23:16>(v3985)
  t647 = extract<15:8>(v3985)
  t648 = extract<63:56>(v4931)
  t649 = extract<55:48>(v4931)
  t650 = extract<47:40>(v4931)
  t651 = extract<39:32>(v4931)
  t652 = extract<31:24>(v4931)
  t653 = extract<23:16>(v4931)
  t654 = extract<15:8>(v4931)
  t655 = extract<63:56>(v4944)
  t656 = extract<55:48>(v4944)
  t657 = extract<47:40>(v4944)
  t658 = extract<39:32>(v4944)
  t659 = extract<31:24>(v4944)
  t660 = extract<23:16>(v4944)
  t661 = extract<15:8>(v4944)
  t662 = extract<63:56>(v4957)
  t663 = extract<55:48>(v4957)
  t664 = extract<47:40>(v4957)
  t665 = extract<39:32>(v4957)
  t666 = extract<31:24>(v4957)
  t667 = extract<23:16>(v4957)
  t668 = extract<15:8>(v4957)
  t669 = extract<63:56>(v4970)
  t670 = extract<55:48>(v4970)
  t671 = extract<47:40>(v4970)
  t672 = extract<39:32>(v4970)
  t673 = extract<31:24>(v4970)
  t674 = extract<23:16>(v4970)
  t675 = extract<15:8>(v4970)
  t676 = extract<63:56>(v4983)
  t677 = extract<55:48>(v4983)
  t678 = extract<47:40>(v4983)
  t679 = extract<39:32>(v4983)
  t680 = extract<31:24>(v4983)
  t681 = extract<23:16>(v4983)
  t682 = extract<15:8>(v4983)
  t683 = extract<63:56>(v4996)
  t684 = extract<55:48>(v4996)
  t685 = extract<47:40>(v4996)
  t686 = extract<39:32>(v4996)
  t687 = extract<31:24>(v4996)
  t688 = extract<23:16>(v4996)
  t689 = extract<15:8>(v4996)
  t690 = (v5139 - v5146)
  t691 = extract<63:56>(v5315)
  t692 = extract<55:48>(v5315)
  t693 = extract<47:40>(v5315)
  t694 = extract<39:32>(v5315)
  t695 = extract<31:24>(v5315)
  t696 = extract<23:16>(v5315)
  t697 = extract<15:8>(v5315)
  t698 = extract<31:0>(v2792)
  t699 = (v5484 - v5338)
  t700 = (v5484 - v5476)
  t701 = (extract<31:0>(v5507) - zext<?>(v5511))
  t702 = extract<63:56>(v5721)
  t703 = extract<55:48>(v5721)
  t704 = extract<47:40>(v5721)
  t705 = extract<39:32>(v5721)
  t706 = extract<31:24>(v5721)
  t707 = extract<23:16>(v5721)
  t708 = extract<15:8>(v5721)
  t709 = extract<63:56>(v6368)
  t710 = extract<55:48>(v6368)
  t711 = extract<47:40>(v6368)
  t712 = extract<39:32>(v6368)
  t713 = extract<31:24>(v6368)
  t714 = extract<23:16>(v6368)
  t715 = extract<15:8>(v6368)
  t716 = extract<63:56>(v6381)
  t717 = extract<55:48>(v6381)
  t718 = extract<47:40>(v6381)
  t719 = extract<39:32>(v6381)
  t720 = extract<31:24>(v6381)
  t721 = extract<23:16>(v6381)
  t722 = extract<15:8>(v6381)
  t723 = extract<63:56>(v5808)
  t724 = extract<55:48>(v5808)
  t725 = extract<47:40>(v5808)
  t726 = extract<39:32>(v5808)
  t727 = extract<31:24>(v5808)
  t728 = extract<23:16>(v5808)
  t729 = extract<15:8>(v5808)
  t730 = extract<63:56>(v5921)
  t731 = extract<55:48>(v5921)
  t732 = extract<47:40>(v5921)
  t733 = extract<39:32>(v5921)
  t734 = extract<31:24>(v5921)
  t735 = extract<23:16>(v5921)
  t736 = extract<15:8>(v5921)
  t737 = extract<63:56>(v6084)
  t738 = extract<55:48>(v6084)
  t739 = extract<47:40>(v6084)
  t740 = extract<39:32>(v6084)
  t741 = extract<31:24>(v6084)
  t742 = extract<23:16>(v6084)
  t743 = extract<15:8>(v6084)
  t744 = extract<63:56>(v6167)
  t745 = extract<55:48>(v6167)
  t746 = extract<47:40>(v6167)
  t747 = extract<39:32>(v6167)
  t748 = extract<31:24>(v6167)
  t749 = extract<23:16>(v6167)
  t750 = extract<15:8>(v6167)
  t751 = extract<63:56>(v6241)
  t752 = extract<55:48>(v6241)
  t753 = extract<47:40>(v6241)
  t754 = extract<39:32>(v6241)
  t755 = extract<31:24>(v6241)
  t756 = extract<23:16>(v6241)
  t757 = extract<15:8>(v6241)
  t758 = extract<63:56>(v6501)
  t759 = extract<55:48>(v6501)
  t760 = extract<47:40>(v6501)
  t761 = extract<39:32>(v6501)
  t762 = extract<31:24>(v6501)
  t763 = extract<23:16>(v6501)
  t764 = extract<15:8>(v6501)
  t765 = extract<63:56>(v6612)
  t766 = extract<55:48>(v6612)
  t767 = extract<47:40>(v6612)
  t768 = extract<39:32>(v6612)
  t769 = extract<31:24>(v6612)
  t770 = extract<23:16>(v6612)
  t771 = extract<15:8>(v6612)
  t772 = extract<63:56>(v6713)
  t773 = extract<55:48>(v6713)
  t774 = extract<47:40>(v6713)
  t775 = extract<39:32>(v6713)
  t776 = extract<31:24>(v6713)
  t777 = extract<23:16>(v6713)
  t778 = extract<15:8>(v6713)
  t779 = extract<63:56>(v6890)
  t780 = extract<55:48>(v6890)
  t781 = extract<47:40>(v6890)
  t782 = extract<39:32>(v6890)
  t783 = extract<31:24>(v6890)
  t784 = extract<23:16>(v6890)
  t785 = extract<15:8>(v6890)
  t786 = (v6932 - v6934)
  t787 = (v6932 - v7007)
  t788 = (v6932 - v7021)
  t789 = extract<63:56>(v7053)
  t790 = extract<55:48>(v7053)
  t791 = extract<47:40>(v7053)
  t792 = extract<39:32>(v7053)
  t793 = extract<31:24>(v7053)
  t794 = extract<23:16>(v7053)
  t795 = extract<15:8>(v7053)
  t796 = extract<63:56>(v7138)
  t797 = extract<55:48>(v7138)
  t798 = extract<47:40>(v7138)
  t799 = extract<39:32>(v7138)
  t800 = extract<31:24>(v7138)
  t801 = extract<23:16>(v7138)
  t802 = extract<15:8>(v7138)
  t803 = (v7325 - v7332)
  t804 = (extract<31:0>(v7344) & extract<31:0>(v7272))
  t805 = extract<31:0>(v6932)
  t806 = (extract<7:0>(v6932) ^ 0x1)
  t807 = (v7637 - v7644)
  t808 = (((v7573 == 1) ? 0x1 : 0x0) & (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0))
  t809 = zext<?>(v7658)
  t810 = (extract<31:0>(v7656) & v7659)
  t811 = extract<63:56>(v7663)
  t812 = extract<55:48>(v7663)
  t813 = extract<47:40>(v7663)
  t814 = extract<39:32>(v7663)
  t815 = extract<31:24>(v7662)
  t816 = extract<23:16>(v7662)
  t817 = extract<15:8>(v7662)
  t818 = extract<63:56>(v7354)
  t819 = extract<55:48>(v7354)
  t820 = extract<47:40>(v7354)
  t821 = extract<39:32>(v7354)
  t822 = extract<31:24>(v7346)
  t823 = extract<23:16>(v7346)
  t824 = extract<15:8>(v7346)
  t825 = extract<63:56>(v7729)
  t826 = extract<55:48>(v7729)
  t827 = extract<47:40>(v7729)
  t828 = extract<39:32>(v7729)
  t829 = extract<31:24>(v7729)
  t830 = extract<23:16>(v7729)
  t831 = extract<15:8>(v7729)
  t832 = extract<63:56>(v7748)
  t833 = extract<55:48>(v7748)
  t834 = extract<47:40>(v7748)
  t835 = extract<39:32>(v7748)
  t836 = extract<31:24>(v7748)
  t837 = extract<23:16>(v7748)
  t838 = extract<15:8>(v7748)
  t839 = extract<63:56>(v7765)
  t840 = extract<55:48>(v7765)
  t841 = extract<47:40>(v7765)
  t842 = extract<39:32>(v7765)
  t843 = extract<31:24>(v7765)
  t844 = extract<23:16>(v7765)
  t845 = extract<15:8>(v7765)
  t846 = extract<63:56>(v7778)
  t847 = extract<55:48>(v7778)
  t848 = extract<47:40>(v7778)
  t849 = extract<39:32>(v7778)
  t850 = extract<31:24>(v7778)
  t851 = extract<23:16>(v7778)
  t852 = extract<15:8>(v7778)
  t853 = extract<63:56>(v7791)
  t854 = extract<55:48>(v7791)
  t855 = extract<47:40>(v7791)
  t856 = extract<39:32>(v7791)
  t857 = extract<31:24>(v7791)
  t858 = extract<23:16>(v7791)
  t859 = extract<15:8>(v7791)
  t860 = extract<63:56>(v7804)
  t861 = extract<55:48>(v7804)
  t862 = extract<47:40>(v7804)
  t863 = extract<39:32>(v7804)
  t864 = extract<31:24>(v7804)
  t865 = extract<23:16>(v7804)
  t866 = extract<15:8>(v7804)
  t867 = (((v7011 == 1) ? 0x1 : 0x0) | (extract<7:0>(v6932) ^ 0x1))
  t868 = zext<?>(v7925)
  t869 = (v7926 & 0x1)
  t870 = extract<63:56>(v7937)
  t871 = extract<55:48>(v7937)
  t872 = extract<47:40>(v7937)
  t873 = extract<39:32>(v7937)
  t874 = extract<31:24>(v7937)
  t875 = extract<23:16>(v7937)
  t876 = extract<15:8>(v7937)
  t877 = extract<63:56>(v7763)
  t878 = extract<55:48>(v7763)
  t879 = extract<47:40>(v7763)
  t880 = extract<39:32>(v7763)
  t881 = extract<31:24>(v7763)
  t882 = extract<23:16>(v7763)
  t883 = extract<15:8>(v7763)
  t884 = extract<63:56>(v7968)
  t885 = extract<55:48>(v7968)
  t886 = extract<47:40>(v7968)
  t887 = extract<39:32>(v7968)
  t888 = extract<31:24>(v7968)
  t889 = extract<23:16>(v7968)
  t890 = extract<15:8>(v7968)
  t891 = extract<63:56>(v7995)
  t892 = extract<55:48>(v7995)
  t893 = extract<47:40>(v7995)
  t894 = extract<39:32>(v7995)
  t895 = extract<31:24>(v7995)
  t896 = extract<23:16>(v7995)
  t897 = extract<15:8>(v7995)
  t898 = extract<63:56>(v8010)
  t899 = extract<55:48>(v8010)
  t900 = extract<47:40>(v8010)
  t901 = extract<39:32>(v8010)
  t902 = extract<31:24>(v8010)
  t903 = extract<23:16>(v8010)
  t904 = extract<15:8>(v8010)
  t905 = extract<63:56>(v8029)
  t906 = extract<55:48>(v8029)
  t907 = extract<47:40>(v8029)
  t908 = extract<39:32>(v8029)
  t909 = extract<31:24>(v8029)
  t910 = extract<23:16>(v8029)
  t911 = extract<15:8>(v8029)
  t912 = (v7879 - v8054)
  t913 = ((v8058 == 1) ? 0x1 : 0x0)
  t914 = (v7879 - v8068)
  t915 = extract<63:56>(v8242)
  t916 = extract<55:48>(v8242)
  t917 = extract<47:40>(v8242)
  t918 = extract<39:32>(v8242)
  t919 = extract<31:24>(v8242)
  t920 = extract<23:16>(v8242)
  t921 = extract<15:8>(v8242)
  t922 = extract<63:56>(v8309)
  t923 = extract<55:48>(v8309)
  t924 = extract<47:40>(v8309)
  t925 = extract<39:32>(v8309)
  t926 = extract<31:24>(v8309)
  t927 = extract<23:16>(v8309)
  t928 = extract<15:8>(v8309)
  t929 = (extract<31:0>(v8343) & extract<31:0>(v8135))
  t930 = extract<63:56>(v8346)
  t931 = extract<55:48>(v8346)
  t932 = extract<47:40>(v8346)
  t933 = extract<39:32>(v8346)
  t934 = extract<31:24>(v8345)
  t935 = extract<23:16>(v8345)
  t936 = extract<15:8>(v8345)
  t937 = extract<31:0>(v8085)
  t938 = extract<63:56>(v8135)
  t939 = extract<55:48>(v8135)
  t940 = extract<47:40>(v8135)
  t941 = extract<39:32>(v8135)
  t942 = extract<31:24>(v8135)
  t943 = extract<23:16>(v8135)
  t944 = extract<15:8>(v8135)
  t945 = ((((~(v8079) & ~(v8083)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8680))
  t946 = zext<?>(v8710)
  t947 = extract<63:56>(v8712)
  t948 = extract<55:48>(v8712)
  t949 = extract<47:40>(v8712)
  t950 = extract<39:32>(v8712)
  t951 = extract<31:24>(v8711)
  t952 = extract<23:16>(v8711)
  t953 = extract<15:8>(v8711)
  t954 = ((v8741 == 0) ? 0x1 : 0x0)
  t955 = (extract<31:0>(v8743) & extract<31:0>(v8085))
  t956 = extract<63:56>(v8725)
  t957 = extract<55:48>(v8725)
  t958 = extract<47:40>(v8725)
  t959 = extract<39:32>(v8725)
  t960 = extract<31:24>(v8725)
  t961 = extract<23:16>(v8725)
  t962 = extract<15:8>(v8725)
  t963 = extract<31:0>(v8680)
  t964 = (extract<7:0>(v8680) & (((~(v6945) & ~(v6949)) == 1) ? 0x1 : 0x0))
  t965 = zext<?>(v9073)
  t966 = extract<63:56>(v9075)
  t967 = extract<55:48>(v9075)
  t968 = extract<47:40>(v9075)
  t969 = extract<39:32>(v9075)
  t970 = extract<31:24>(v9074)
  t971 = extract<23:16>(v9074)
  t972 = extract<15:8>(v9074)
  t973 = extract<63:56>((v8010 + v8842))
  t974 = extract<55:48>((v8010 + v8842))
  t975 = extract<47:40>((v8010 + v8842))
  t976 = extract<39:32>((v8010 + v8842))
  t977 = extract<31:24>((v8010 + v8842))
  t978 = extract<23:16>((v8010 + v8842))
  t979 = extract<15:8>((v8010 + v8842))
  t980 = extract<63:56>(v9306)
  t981 = extract<55:48>(v9306)
  t982 = extract<47:40>(v9306)
  t983 = extract<39:32>(v9306)
  t984 = extract<31:24>(v9306)
  t985 = extract<23:16>(v9306)
  t986 = extract<15:8>(v9306)
  t987 = extract<63:56>(v9323)
  t988 = extract<55:48>(v9323)
  t989 = extract<47:40>(v9323)
  t990 = extract<39:32>(v9323)
  t991 = extract<31:24>(v9323)
  t992 = extract<23:16>(v9323)
  t993 = extract<15:8>(v9323)
  t994 = extract<63:56>(v9352)
  t995 = extract<55:48>(v9352)
  t996 = extract<47:40>(v9352)
  t997 = extract<39:32>(v9352)
  t998 = extract<31:24>(v9352)
  t999 = extract<23:16>(v9352)
  t1000 = extract<15:8>(v9352)
  t1001 = extract<63:56>(v9371)
  t1002 = extract<55:48>(v9371)
  t1003 = extract<47:40>(v9371)
  t1004 = extract<39:32>(v9371)
  t1005 = extract<31:24>(v9371)
  t1006 = extract<23:16>(v9371)
  t1007 = extract<15:8>(v9371)
  t1008 = extract<63:56>(v9467)
  t1009 = extract<55:48>(v9467)
  t1010 = extract<47:40>(v9467)
  t1011 = extract<39:32>(v9467)
  t1012 = extract<31:24>(v9467)
  t1013 = extract<23:16>(v9467)
  t1014 = extract<15:8>(v9467)
  t1015 = extract<63:56>(v9559)
  t1016 = extract<55:48>(v9559)
  t1017 = extract<47:40>(v9559)
  t1018 = extract<39:32>(v9559)
  t1019 = extract<31:24>(v9559)
  t1020 = extract<23:16>(v9559)
  t1021 = extract<15:8>(v9559)
  t1022 = extract<63:56>(v9594)
  t1023 = extract<55:48>(v9594)
  t1024 = extract<47:40>(v9594)
  t1025 = extract<39:32>(v9594)
  t1026 = extract<31:24>(v9594)
  t1027 = extract<23:16>(v9594)
  t1028 = extract<15:8>(v9594)
  t1029 = extract<63:56>(v9627)
  t1030 = extract<55:48>(v9627)
  t1031 = extract<47:40>(v9627)
  t1032 = extract<39:32>(v9627)
  t1033 = extract<31:24>(v9627)
  t1034 = extract<23:16>(v9627)
  t1035 = extract<15:8>(v9627)
  t1036 = extract<63:56>(v9721)
  t1037 = extract<55:48>(v9721)
  t1038 = extract<47:40>(v9721)
  t1039 = extract<39:32>(v9721)
  t1040 = extract<31:24>(v9721)
  t1041 = extract<23:16>(v9721)
  t1042 = extract<15:8>(v9721)
  t1043 = extract<63:56>(v9810)
  t1044 = extract<55:48>(v9810)
  t1045 = extract<47:40>(v9810)
  t1046 = extract<39:32>(v9810)
  t1047 = extract<31:24>(v9810)
  t1048 = extract<23:16>(v9810)
  t1049 = extract<15:8>(v9810)
  t1050 = extract<63:56>(v9957)
  t1051 = extract<55:48>(v9957)
  t1052 = extract<47:40>(v9957)
  t1053 = extract<39:32>(v9957)
  t1054 = extract<31:24>(v9957)
  t1055 = extract<23:16>(v9957)
  t1056 = extract<15:8>(v9957)
  t1057 = extract<63:56>(v10147)
  t1058 = extract<55:48>(v10147)
  t1059 = extract<47:40>(v10147)
  t1060 = extract<39:32>(v10147)
  t1061 = extract<31:24>(v10147)
  t1062 = extract<23:16>(v10147)
  t1063 = extract<15:8>(v10147)
  t1064 = extract<63:56>(v10273)
  t1065 = extract<55:48>(v10273)
  t1066 = extract<47:40>(v10273)
  t1067 = extract<39:32>(v10273)
  t1068 = extract<31:24>(v10273)
  t1069 = extract<23:16>(v10273)
  t1070 = extract<15:8>(v10273)
  t1071 = (v9073 | ((((v8741 == 0) ? 0x1 : 0x0) | ((v8058 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v6932) ^ 0x1) | ((v8058 == 1) ? 0x1 : 0x0))))
  t1072 = zext<?>(v10362)
  t1073 = extract<63:56>(v10377)
  t1074 = extract<55:48>(v10377)
  t1075 = extract<47:40>(v10377)
  t1076 = extract<39:32>(v10377)
  t1077 = extract<31:24>(v10377)
  t1078 = extract<23:16>(v10377)
  t1079 = extract<15:8>(v10377)
  t1080 = extract<63:56>(v10454)
  t1081 = extract<55:48>(v10454)
  t1082 = extract<47:40>(v10454)
  t1083 = extract<39:32>(v10454)
  t1084 = extract<31:24>(v10454)
  t1085 = extract<23:16>(v10454)
  t1086 = extract<15:8>(v10454)
  t1087 = extract<63:56>(v10475)
  t1088 = extract<55:48>(v10475)
  t1089 = extract<47:40>(v10475)
  t1090 = extract<39:32>(v10475)
  t1091 = extract<31:24>(v10475)
  t1092 = extract<23:16>(v10475)
  t1093 = extract<15:8>(v10475)
  t1094 = extract<63:56>(v10634)
  t1095 = extract<55:48>(v10634)
  t1096 = extract<47:40>(v10634)
  t1097 = extract<39:32>(v10634)
  t1098 = extract<31:24>(v10634)
  t1099 = extract<23:16>(v10634)
  t1100 = extract<15:8>(v10634)
  t1101 = extract<63:56>(v10650)
  t1102 = extract<55:48>(v10650)
  t1103 = extract<47:40>(v10650)
  t1104 = extract<39:32>(v10650)
  t1105 = extract<31:24>(v10650)
  t1106 = extract<23:16>(v10650)
  t1107 = extract<15:8>(v10650)
  t1108 = extract<63:56>(v10608)
  t1109 = extract<55:48>(v10608)
  t1110 = extract<47:40>(v10608)
  t1111 = extract<39:32>(v10608)
  t1112 = extract<31:24>(v10608)
  t1113 = extract<23:16>(v10608)
  t1114 = extract<15:8>(v10608)
  t1115 = extract<63:56>(v10664)
  t1116 = extract<55:48>(v10664)
  t1117 = extract<47:40>(v10664)
  t1118 = extract<39:32>(v10664)
  t1119 = extract<31:24>(v10664)
  t1120 = extract<23:16>(v10664)
  t1121 = extract<15:8>(v10664)
  t1122 = extract<63:56>(v10642)
  t1123 = extract<55:48>(v10642)
  t1124 = extract<47:40>(v10642)
  t1125 = extract<39:32>(v10642)
  t1126 = extract<31:24>(v10642)
  t1127 = extract<23:16>(v10642)
  t1128 = extract<15:8>(v10642)
  t1129 = extract<7:0>(v10887)
  t1130 = (0x2 * extract<7:0>(v10887))
  t1131 = (0x3 * extract<7:0>(v10887))
  t1132 = (0x4 * extract<7:0>(v10887))
  t1133 = (0x5 * extract<7:0>(v10887))
  t1134 = (0x6 * extract<7:0>(v10887))
  t1135 = (0x7 * extract<7:0>(v10887))
  t1136 = (0x8 * extract<7:0>(v10887))
  t1137 = (0x9 * extract<7:0>(v10887))
  t1138 = (0xa * extract<7:0>(v10887))
  t1139 = (0xb * extract<7:0>(v10887))
  t1140 = (0xc * extract<7:0>(v10887))
  t1141 = (0xd * extract<7:0>(v10887))
  t1142 = (0xe * extract<7:0>(v10887))
  t1143 = (0xf * extract<7:0>(v10887))
  t1144 = (0x10 * extract<7:0>(v10887))
  t1145 = (0x11 * extract<7:0>(v10887))
  t1146 = (0x12 * extract<7:0>(v10887))
  t1147 = (0x13 * extract<7:0>(v10887))
  t1148 = (0x14 * extract<7:0>(v10887))
  t1149 = (0x15 * extract<7:0>(v10887))
  t1150 = (0x16 * extract<7:0>(v10887))
  t1151 = (0x17 * extract<7:0>(v10887))
  t1152 = (0x18 * extract<7:0>(v10887))
  t1153 = (0x19 * extract<7:0>(v10887))
  t1154 = (0x1a * extract<7:0>(v10887))
  t1155 = (0x1b * extract<7:0>(v10887))
  t1156 = (0x1c * extract<7:0>(v10887))
  t1157 = (0x1d * extract<7:0>(v10887))
  t1158 = (0x1e * extract<7:0>(v10887))
  t1159 = (0x1f * extract<7:0>(v10887))
  t1160 = (0x20 * extract<7:0>(v10887))
  t1161 = (0x21 * extract<7:0>(v10887))
  t1162 = (0x22 * extract<7:0>(v10887))
  t1163 = (0x23 * extract<7:0>(v10887))
  t1164 = (0x24 * extract<7:0>(v10887))
  t1165 = (0x25 * extract<7:0>(v10887))
  t1166 = (0x26 * extract<7:0>(v10887))
  t1167 = (0x27 * extract<7:0>(v10887))
  t1168 = (0x28 * extract<7:0>(v10887))
  t1169 = (0x29 * extract<7:0>(v10887))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811899b7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180acff25: mov rbp, rsp
    rbp = v2770;

    // 0x180acff2f: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180acff46: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180acff5c: lea rcx, [rdi + rax]
    rcx = t1;

    // 0x180acff60: shr rdi, 0x23
    rdi = t2;

    // 0x180acff6e: and rcx, rdx
    rcx = t3;

    // 0x180acff74: adc edi, -1
    rdi = t4;

    // 0x180acff77: shl rdi, 0x23
    rdi = t5;

    // 0x180acff7b: or rdi, rcx
    rdi = t6;

    // 0x180acff7e: mov r13, rdi
    r13 = v2864;

    // 0x180acff8a: mov rax, rsi
    rax = v2805;

    // 0x180acffb1: mov r9, rsi
    r9 = v2918;

    // 0x180acffbb: mov rcx, r9
    rcx = v2954;

    // 0x180acffc2: mov rdi, r9
    rdi = v2954;

    // 0x180acffd6: mov r11, rsi
    r11 = v2918;

    // 0x180acffe0: mov rcx, r11
    rcx = v2994;

    // 0x180acffe7: mov rbx, r11
    rbx = v2994;

    // 0x180ad0019: mov r10, rsi
    r10 = v2918;

    // 0x180ad0023: mov rcx, r10
    rcx = v3072;

    // 0x180ad002a: mov r11, r10
    r11 = v3072;

    // 0x180ad0031: shr r11, cl
    r11 = v3087;

    // 0x180ad005f: mov rcx, rsi
    rcx = v3144;

    // 0x180ad0066: mov r10, rsi
    r10 = v3144;

    // 0x180ad0073: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180ad0083: sub rcx, r13
    rcx = t7;

    // 0x180ad0086: mov rsi, rcx
    rsi = v3188;

    // 0x180ad0089: mov r12, r13
    r12 = v2871;

    // 0x180ad00ba: mov rdi, rsi
    rdi = v3277;

    // 0x180ad00cb: mov r13, r15
    r13 = v2807;

    // 0x180ad010e: mov rsi, rdx
    rsi = v3362;

    // 0x180ad0122: mov r10, r14
    r10 = v3180;

    // 0x180ad0125: xor r10, r9
    r10 = t8;

    // 0x180ad0128: imul r10, r9
    r10 = t9;

    // 0x180ad012c: mov rcx, r10
    rcx = v3388;

    // 0x180ad012f: shr rcx, 0x3c
    rcx = t10;

    // 0x180ad0133: mov rdx, r10
    rdx = v3388;

    // 0x180ad0136: shr rdx, 0x20
    rdx = t11;

    // 0x180ad013a: shr rdx, cl
    rdx = t12;

    // 0x180ad013d: xor rdx, r10
    rdx = t13;

    // 0x180ad0140: imul rdx, r9
    rdx = t14;

    // 0x180ad014e: mov r10, r14
    r10 = v3180;

    // 0x180ad0151: xor r10, r9
    r10 = t15;

    // 0x180ad0154: imul r10, r9
    r10 = t16;

    // 0x180ad0158: mov rcx, r10
    rcx = v3439;

    // 0x180ad015b: shr rcx, 0x3c
    rcx = t17;

    // 0x180ad015f: mov r11, r10
    r11 = v3439;

    // 0x180ad0162: shr r11, 0x20
    r11 = t18;

    // 0x180ad0166: shr r11, cl
    r11 = t19;

    // 0x180ad0169: xor r11, r10
    r11 = t20;

    // 0x180ad016c: imul r11, r9
    r11 = t21;

    // 0x180ad0170: xor r11, rdx
    r11 = t22;

    // 0x180ad017d: xor rbx, r11
    rbx = t23;

    // 0x180ad018a: mov r10, r14
    r10 = v3180;

    // 0x180ad018d: xor r10, r9
    r10 = t24;

    // 0x180ad0190: imul r10, r9
    r10 = t25;

    // 0x180ad0194: mov rcx, r10
    rcx = v3506;

    // 0x180ad0197: shr rcx, 0x3c
    rcx = t26;

    // 0x180ad019b: mov r11, r10
    r11 = v3506;

    // 0x180ad019e: shr r11, 0x20
    r11 = t27;

    // 0x180ad01a2: shr r11, cl
    r11 = t28;

    // 0x180ad01a5: xor r11, r10
    r11 = t29;

    // 0x180ad01a8: imul r11, r9
    r11 = t30;

    // 0x180ad01ac: xor r11, rdx
    r11 = t31;

    // 0x180ad01b9: xor rcx, r11
    rcx = t32;

    // 0x180ad01c9: mov r11, rsi
    r11 = v3571;

    // 0x180ad01cc: mov rax, rsi
    rax = v3571;

    // 0x180ad01cf: sub r11, r12
    r11 = t33;

    // 0x180ad01d2: sub r11, rdi
    r11 = v3577;

    // 0x180ad01e2: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x180ad01f2: imul r11, r10
    r11 = v3585;

    // 0x180ad01fd: or rcx, rbx
    rcx = t34;

    // 0x180ad0200: sete r11b
    r11 = t35;

    // 0x180ad020e: mov rsi, r14
    rsi = v3180;

    // 0x180ad0211: xor rsi, rbx
    rsi = t36;

    // 0x180ad0214: imul rsi, rbx
    rsi = t37;

    // 0x180ad0218: mov rcx, rsi
    rcx = v3656;

    // 0x180ad021b: shr rcx, 0x3c
    rcx = t38;

    // 0x180ad021f: mov r15, rsi
    r15 = v3656;

    // 0x180ad0222: shr r15, 0x20
    r15 = t39;

    // 0x180ad0226: shr r15, cl
    r15 = t40;

    // 0x180ad0229: xor r15, rsi
    r15 = t41;

    // 0x180ad022c: imul r15, rbx
    r15 = t42;

    // 0x180ad0230: xor r15, rdx
    r15 = t43;

    // 0x180ad0245: sete cl
    rcx = t44;

    // 0x180ad0248: and ecx, r11d
    rcx = t45;

    // 0x180ad024b: mov r11, rcx
    r11 = v3718;

    // 0x180ad024e: mov rcx, rax
    rcx = v3575;

    // 0x180ad0261: imul rdi, r10
    rdi = v3739;

    // 0x180ad026f: mov rcx, r11
    rcx = v3725;

    // 0x180ad0279: imul rcx, rsi
    rcx = t46;

    // 0x180ad027d: add rcx, qword ptr [r12 + 0x50]
    rcx = t47;

    // 0x180ad02a2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180ad02b1: sub rcx, rax
    rcx = t48;

    // 0x180ad02c1: add rsi, rcx
    rsi = t49;

    // 0x180ad02ce: add rax, rsi
    rax = t50;

    // 0x180ad02d1: mov rdi, rax
    rdi = v3867;

    // 0x180ad02e1: add rsi, rcx
    rsi = t51;

    // 0x180ad02ee: add rax, rsi
    rax = t52;

    // 0x180ad02f1: mov r15, rax
    r15 = v3896;

    // 0x180ad030b: xor r14, r9
    r14 = t53;

    // 0x180ad030e: imul r14, r9
    r14 = t54;

    // 0x180ad0312: mov rcx, r14
    rcx = v3924;

    // 0x180ad0315: shr rcx, 0x3c
    rcx = t55;

    // 0x180ad0319: mov r10, r14
    r10 = v3924;

    // 0x180ad031c: shr r10, 0x20
    r10 = t56;

    // 0x180ad0320: shr r10, cl
    r10 = t57;

    // 0x180ad0334: xor r10, r14
    r10 = t58;

    // 0x180ad0337: imul r10, r9
    r10 = t59;

    // 0x180ad033b: xor r10, rdx
    r10 = t60;

    // 0x180ad034b: mov rdx, rcx
    rdx = v4005;

    // 0x180ad0363: add rax, r10
    rax = t61;

    // 0x180ad0366: imul rax, r11
    rax = t62;

    // 0x180ad0374: sub r12, rax
    r12 = t63;

    // 0x180ad0382: or rcx, rdx
    rcx = v4012;

    // 0x180ad0390: add r12, rax
    r12 = v4042;

    // 0x180ad0393: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x180ad0397: mov rax, qword ptr [r11 + 0x170]
    rax = v2411;

    // 0x180ad03a8: mov rsi, rax
    rsi = v4101;

    // 0x180ad03ab: mov r10, rax
    r10 = v4101;

    // 0x180ad03ae: xor rsi, rdx
    rsi = v4103;

    // 0x180ad03b5: mov rcx, rsi
    rcx = v4116;

    // 0x180ad03bc: mov rax, rsi
    rax = v4116;

    // 0x180ad03d3: mov r9, r10
    r9 = v4107;

    // 0x180ad03d6: xor r9, r8
    r9 = v4152;

    // 0x180ad03dd: mov rcx, r9
    rcx = v4163;

    // 0x180ad03e4: mov rsi, r9
    rsi = v4163;

    // 0x180ad0406: mov r8, r10
    r8 = v4107;

    // 0x180ad0409: xor r8, rdx
    r8 = v4214;

    // 0x180ad0410: mov rcx, r8
    rcx = v4225;

    // 0x180ad0417: mov r9, r8
    r9 = v4225;

    // 0x180ad041e: shr r9, cl
    r9 = v4240;

    // 0x180ad042e: mov rsi, rcx
    rsi = v4256;

    // 0x180ad044f: mov rdx, rcx
    rdx = v4296;

    // 0x180ad048f: sub rdi, r12
    rdi = t64;

    // 0x180ad049d: mov r14, rdi
    r14 = v4415;

    // 0x180ad04a0: mov rcx, rsi
    rcx = v4263;

    // 0x180ad04b7: mov r8, r10
    r8 = v4107;

    // 0x180ad04ba: xor r8, rsi
    r8 = v4432;

    // 0x180ad04c1: mov rcx, r8
    rcx = v4454;

    // 0x180ad04c8: mov r9, r8
    r9 = v4454;

    // 0x180ad050d: mov rsi, r10
    rsi = v4107;

    // 0x180ad0510: xor rsi, rdx
    rsi = v4552;

    // 0x180ad0517: mov rcx, rsi
    rcx = v4563;

    // 0x180ad051e: mov rdi, rsi
    rdi = v4563;

    // 0x180ad0539: mov rax, rdi
    rax = v4603;

    // 0x180ad053c: sub rax, r12
    rax = t65;

    // 0x180ad053f: sub rax, r14
    rax = v4623;

    // 0x180ad0542: mov r13, r14
    r13 = v4419;

    // 0x180ad0556: add r15, rax
    r15 = t66;

    // 0x180ad0559: mov r8, qword ptr [r11 + 0x120]
    r8 = v2058;

    // 0x180ad056a: mov rdi, r8
    rdi = v4662;

    // 0x180ad056d: xor rdi, r10
    rdi = t67;

    // 0x180ad0570: imul rdi, r10
    rdi = t68;

    // 0x180ad0574: mov rcx, rdi
    rcx = v4675;

    // 0x180ad0577: shr rcx, 0x3c
    rcx = t69;

    // 0x180ad057b: mov rax, rdi
    rax = v4675;

    // 0x180ad057e: shr rax, 0x20
    rax = t70;

    // 0x180ad0582: shr rax, cl
    rax = t71;

    // 0x180ad058f: mov rsi, r8
    rsi = v4662;

    // 0x180ad0592: xor rsi, rdx
    rsi = t72;

    // 0x180ad0595: imul rsi, rdx
    rsi = t73;

    // 0x180ad0599: mov rcx, rsi
    rcx = v4715;

    // 0x180ad059c: shr rcx, 0x3c
    rcx = t74;

    // 0x180ad05a0: mov r14, rsi
    r14 = v4715;

    // 0x180ad05a3: shr r14, 0x20
    r14 = t75;

    // 0x180ad05a7: shr r14, cl
    r14 = t76;

    // 0x180ad05aa: xor rax, rdi
    rax = t77;

    // 0x180ad05ad: imul rax, r10
    rax = t78;

    // 0x180ad05b1: xor r14, rsi
    r14 = t79;

    // 0x180ad05b4: imul r14, rdx
    r14 = t80;

    // 0x180ad05b8: xor r14, rax
    r14 = t81;

    // 0x180ad05c5: xor rdi, r14
    rdi = t82;

    // 0x180ad05d2: mov rsi, r8
    rsi = v4662;

    // 0x180ad05d5: xor rsi, rdx
    rsi = t83;

    // 0x180ad05d8: imul rsi, rdx
    rsi = t84;

    // 0x180ad05dc: mov rcx, rsi
    rcx = v4793;

    // 0x180ad05df: shr rcx, 0x3c
    rcx = t85;

    // 0x180ad05e3: mov r10, rsi
    r10 = v4793;

    // 0x180ad05e6: shr r10, 0x20
    r10 = t86;

    // 0x180ad05ea: shr r10, cl
    r10 = t87;

    // 0x180ad05ed: xor r10, rsi
    r10 = t88;

    // 0x180ad05f0: imul r10, rdx
    r10 = t89;

    // 0x180ad05f4: xor r10, rax
    r10 = t90;

    // 0x180ad0601: xor rcx, r10
    rcx = t91;

    // 0x180ad0608: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3296;

    // 0x180ad060f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3825;

    // 0x180ad061d: add rdx, r12
    rdx = v4091;

    // 0x180ad062a: sub rsi, rdx
    rsi = t92;

    // 0x180ad0639: or rcx, rdi
    rcx = t93;

    // 0x180ad063c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2871;

    // 0x180ad0640: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3277;

    // 0x180ad0644: lea rcx, [rdi + rcx]
    rcx = v4910;

    // 0x180ad0650: mov rdi, qword ptr [r11]
    rdi = v2710;

    // 0x180ad0657: mov rdi, qword ptr [r11 + 0x38]
    rdi = v2050;

    // 0x180ad0662: mov rdi, qword ptr [r11 + 0x78]
    rdi = v2048;

    // 0x180ad066a: mov rdi, qword ptr [r11 + 0x80]
    rdi = v2049;

    // 0x180ad0678: mov rdi, qword ptr [r11 + 0xc8]
    rdi = v2051;

    // 0x180ad0686: mov rdi, qword ptr [r11 + 0x138]
    rdi = v2053;

    // 0x180ad0691: mov rdi, qword ptr [r11 + 0x178]
    rdi = v2057;

    // 0x180ad069f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3614;

    // 0x180ad06b8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3789;

    // 0x180ad06cb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4327;

    // 0x180ad06d4: sete bl
    rbx = t94;

    // 0x180ad06e1: mov r10, r8
    r10 = v4662;

    // 0x180ad06e4: xor r10, rdi
    r10 = t95;

    // 0x180ad06e7: imul r10, rdi
    r10 = t96;

    // 0x180ad06eb: mov rcx, r10
    rcx = v5077;

    // 0x180ad06ee: shr rcx, 0x3c
    rcx = t97;

    // 0x180ad06f2: mov r13, r10
    r13 = v5077;

    // 0x180ad06f5: shr r13, 0x20
    r13 = t98;

    // 0x180ad06f9: shr r13, cl
    r13 = t99;

    // 0x180ad06fc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3955;

    // 0x180ad0700: mov r14, qword ptr [rbp - 0x40]
    r14 = v4342;

    // 0x180ad070b: xor r13, r10
    r13 = t100;

    // 0x180ad070e: imul r13, rdi
    r13 = t101;

    // 0x180ad0712: xor r13, rax
    r13 = t102;

    // 0x180ad0724: sete dil
    rdi = t103;

    // 0x180ad0728: mov r13, rdi
    r13 = v5163;

    // 0x180ad0735: xor r8, rdi
    r8 = t104;

    // 0x180ad0738: imul r8, rdi
    r8 = t105;

    // 0x180ad073c: mov rcx, r8
    rcx = v5176;

    // 0x180ad073f: shr rcx, 0x3c
    rcx = t106;

    // 0x180ad0743: mov r10, r8
    r10 = v5176;

    // 0x180ad0746: shr r10, 0x20
    r10 = t107;

    // 0x180ad074a: shr r10, cl
    r10 = t108;

    // 0x180ad0753: xor r10, r8
    r10 = t109;

    // 0x180ad0756: imul r10, rdi
    r10 = t110;

    // 0x180ad075a: xor r10, rax
    r10 = t111;

    // 0x180ad075d: sub r10, r12
    r10 = t112;

    // 0x180ad0760: sub r10, qword ptr [rbp - 0x98]
    r10 = v5232;

    // 0x180ad0767: sub r10, r15
    r10 = v5240;

    // 0x180ad076a: sub r10, rsi
    r10 = v5248;

    // 0x180ad0777: add rax, r10
    rax = t113;

    // 0x180ad077a: add rdx, qword ptr [rbp - 0x30]
    rdx = t114;

    // 0x180ad077e: add rdx, rsi
    rdx = v5274;

    // 0x180ad078b: add rcx, rdx
    rcx = t115;

    // 0x180ad0796: add rcx, rax
    rcx = v5292;

    // 0x180ad079d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5011;

    // 0x180ad07ac: mov rcx, rdx
    rcx = v5336;

    // 0x180ad07af: or rcx, rax
    rcx = v5338;

    // 0x180ad07b5: add rcx, rdx
    rcx = v5349;

    // 0x180ad07bf: add rdx, rax
    rdx = v5338;

    // 0x180ad07e2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4931;

    // 0x180ad07e9: sub rcx, r11
    rcx = t116;

    // 0x180ad07ec: add rcx, rsi
    rcx = v5432;

    // 0x180ad07ef: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4005;

    // 0x180ad07fa: mov esi, dword ptr [rbp - 0x90]
    rsi = t117;

    // 0x180ad0800: mov rdx, rsi
    rdx = v5455;

    // 0x180ad0803: or rdx, rax
    rdx = t118;

    // 0x180ad0806: neg rdx
    rdx = t119;

    // 0x180ad0809: lea r10, [rsi + rdx]
    r10 = t120;

    // 0x180ad080d: add r10, 0x1ff
    r10 = t121;

    // 0x180ad0814: add rsi, rax
    rsi = t122;

    // 0x180ad081c: setb dil
    rdi = t123;

    // 0x180ad0823: sbb edi, 0
    rdi = t124;

    // 0x180ad0826: and r10, r8
    r10 = t125;

    // 0x180ad0829: shl rdi, 0x23
    rdi = t126;

    // 0x180ad082d: mov rdx, r11
    rdx = v5430;

    // 0x180ad0830: add rdx, rcx
    rdx = v5540;

    // 0x180ad0833: sub r10, rdx
    r10 = t127;

    // 0x180ad0836: add r10, rdi
    r10 = t128;

    // 0x180ad0839: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4056;

    // 0x180ad0844: mov r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x180ad0848: mov rdi, r8
    rdi = v5572;

    // 0x180ad084b: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4957;

    // 0x180ad0852: sub rdi, r11
    rdi = t129;

    // 0x180ad085f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3296;

    // 0x180ad0877: lea rax, [r12 + rdi]
    rax = t130;

    // 0x180ad0882: sub r8, rdx
    r8 = t131;

    // 0x180ad0885: sub r8, r10
    r8 = v5639;

    // 0x180ad0888: add rcx, r10
    rcx = v5568;

    // 0x180ad088b: add r10, rdx
    r10 = v5542;

    // 0x180ad088e: mov r12, qword ptr [rbp - 0x10]
    r12 = v4534;

    // 0x180ad0892: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4402;

    // 0x180ad0896: or r12, rdx
    r12 = v5673;

    // 0x180ad089d: add rcx, r8
    rcx = v5682;

    // 0x180ad08a0: add r10, r8
    r10 = v5663;

    // 0x180ad08a3: or r13, qword ptr [rbp - 0x80]
    r13 = v4886;

    // 0x180ad08ae: add r10, rcx
    r10 = v5694;

    // 0x180ad08b5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4944;

    // 0x180ad08b9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5028;

    // 0x180ad08bd: sub rdx, rcx
    rdx = t132;

    // 0x180ad08c0: mov r10, qword ptr [rbp - 0x88]
    r10 = v4069;

    // 0x180ad08cb: mov r8, qword ptr [rbp - 0x78]
    r8 = v4107;

    // 0x180ad08cf: sub r8, rcx
    r8 = t132;

    // 0x180ad08d2: sub r8, rdx
    r8 = v5760;

    // 0x180ad08d9: add r8, rdx
    r8 = v5754;

    // 0x180ad08dc: add rcx, r8
    rcx = v5740;

    // 0x180ad08e6: add r8, rcx
    r8 = v5788;

    // 0x180ad08e9: mov rdx, r9
    rdx = v5448;

    // 0x180ad08f0: sub rdi, rax
    rdi = v5578;

    // 0x180ad08f7: lea rcx, [rax + r11]
    rcx = v5576;

    // 0x180ad08fb: add rax, rdi
    rax = v5830;

    // 0x180ad0901: mov r9, rax
    r9 = v5844;

    // 0x180ad0904: sub r9, r11
    r9 = t133;

    // 0x180ad0921: add r15, r9
    r15 = t134;

    // 0x180ad0924: add rdi, rcx
    rdi = v5834;

    // 0x180ad092b: sub rax, r15
    rax = v5844;

    // 0x180ad092e: add rdi, r15
    rdi = v5889;

    // 0x180ad0935: add rdi, rax
    rdi = v5909;

    // 0x180ad0942: mov rax, rbx
    rax = v5588;

    // 0x180ad0957: mov r11, r14
    r11 = v5968;

    // 0x180ad095a: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x180ad0961: sub r11, rax
    r11 = t135;

    // 0x180ad0968: mov rbx, rdx
    rbx = v5816;

    // 0x180ad096b: mov r9, rax
    r9 = v5977;

    // 0x180ad096e: shr r9, cl
    r9 = t136;

    // 0x180ad0971: lea r15, [r11 + rax]
    r15 = v5977;

    // 0x180ad0975: mov rcx, r9
    rcx = v5995;

    // 0x180ad0978: sub rcx, r15
    rcx = t137;

    // 0x180ad097f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4107;

    // 0x180ad0983: sub rdx, r15
    rdx = t138;

    // 0x180ad0986: add r15, rcx
    r15 = v6002;

    // 0x180ad0989: sub rdx, rcx
    rdx = v6020;

    // 0x180ad098c: add rcx, r11
    rcx = v5987;

    // 0x180ad0993: add r15, rdx
    r15 = v6028;

    // 0x180ad0996: add rcx, rdx
    rcx = v6052;

    // 0x180ad09a0: add rcx, r15
    rcx = v6056;

    // 0x180ad09a3: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4970;

    // 0x180ad09aa: sub r14, r11
    r14 = t139;

    // 0x180ad09b1: sub r9, r11
    r9 = t140;

    // 0x180ad09b4: sub r9, r14
    r9 = v6106;

    // 0x180ad09bb: mov rdx, rsi
    rdx = v5566;

    // 0x180ad09be: add r9, r14
    r9 = v6102;

    // 0x180ad09c1: add r11, r9
    r11 = v6092;

    // 0x180ad09c4: mov rsi, r11
    rsi = v6136;

    // 0x180ad09c7: mov r11, r13
    r11 = v5702;

    // 0x180ad09ca: or r11, r12
    r11 = v5675;

    // 0x180ad09d4: add r9, rsi
    r9 = v6144;

    // 0x180ad09d7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3827;

    // 0x180ad09f0: add r15, rsi
    r15 = v6175;

    // 0x180ad09f3: sub rax, rsi
    rax = t141;

    // 0x180ad0a04: add rax, r11
    rax = v6195;

    // 0x180ad0a0b: add r15, rax
    r15 = v6187;

    // 0x180ad0a0e: sub r11, rax
    r11 = v6205;

    // 0x180ad0a15: add r11, r15
    r11 = v6221;

    // 0x180ad0a31: or r15, qword ptr [rbp - 0x118]
    r15 = v3362;

    // 0x180ad0a38: or r15, qword ptr [rbp - 0x18]
    r15 = v6270;

    // 0x180ad0a3c: or r15, qword ptr [rbp - 0x10]
    r15 = v6277;

    // 0x180ad0a40: or r15, r13
    r15 = v6284;

    // 0x180ad0a43: or r15, rdx
    r15 = v6291;

    // 0x180ad0a46: imul r15, r14
    r15 = v6251;

    // 0x180ad0a4a: mov rax, qword ptr [rbp - 0x38]
    rax = v5620;

    // 0x180ad0a51: mov r15, qword ptr [rbp - 0x28]
    r15 = v4983;

    // 0x180ad0a55: mov r10, qword ptr [rbp - 0x58]
    r10 = v5933;

    // 0x180ad0a59: sub r15, r10
    r15 = t142;

    // 0x180ad0a66: add r14, r15
    r14 = t143;

    // 0x180ad0a69: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4510;

    // 0x180ad0a84: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x180ad0a88: mov r15, qword ptr [rbp - 0x20]
    r15 = v5315;

    // 0x180ad0a8f: mov r15, qword ptr [rbp - 0x60]
    r15 = v5721;

    // 0x180ad0abe: mov r11, rdx
    r11 = v6366;

    // 0x180ad0ac1: setne cl
    rcx = t144;

    // 0x180ad0ac4: or cl, bl
    rcx = t144;

    // 0x180ad0ac6: and cl, sil
    rcx = t144;

    // 0x180ad0acc: or rcx, r13
    rcx = v6478;

    // 0x180ad0acf: imul rcx, r14
    rcx = v6333;

    // 0x180ad0ae0: add rdx, rcx
    rdx = t145;

    // 0x180ad0af4: mov r8, qword ptr [rbp - 0x108]
    r8 = v3725;

    // 0x180ad0afb: imul rcx, r8
    rcx = t146;

    // 0x180ad0b09: add rax, rcx
    rax = t147;

    // 0x180ad0b0c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4069;

    // 0x180ad0b17: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4996;

    // 0x180ad0b30: add rsi, rdi
    rsi = v6544;

    // 0x180ad0b33: mov r9, qword ptr [rbp - 0x28]
    r9 = v4983;

    // 0x180ad0b37: sub r9, rdi
    r9 = t148;

    // 0x180ad0b48: add r9, rdi
    r9 = v6566;

    // 0x180ad0b4f: add rsi, r9
    rsi = v6556;

    // 0x180ad0b52: sub rdi, r9
    rdi = v6576;

    // 0x180ad0b59: add rdi, rsi
    rdi = v6592;

    // 0x180ad0b6d: add rdx, qword ptr [rbp - 0x110]
    rdx = t149;

    // 0x180ad0b74: imul rdx, r8
    rdx = t150;

    // 0x180ad0b78: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4603;

    // 0x180ad0b7f: sub rdi, rdx
    rdi = t151;

    // 0x180ad0b8c: add rsi, rdi
    rsi = t152;

    // 0x180ad0b8f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4534;

    // 0x180ad0b97: add rsi, rdx
    rsi = v6641;

    // 0x180ad0ba4: sub rdx, rsi
    rdx = t153;

    // 0x180ad0ba7: add rsi, qword ptr [rbp - 0x30]
    rsi = t154;

    // 0x180ad0bb5: add rdi, rsi
    rdi = t155;

    // 0x180ad0bb8: mov r9, qword ptr [rbp - 0x80]
    r9 = v4886;

    // 0x180ad0bc0: add rdi, rdx
    rdi = v6699;

    // 0x180ad0bca: sub rcx, rax
    rcx = v6524;

    // 0x180ad0bd7: add rdx, rcx
    rdx = t156;

    // 0x180ad0bdf: sub rcx, rdx
    rcx = v6732;

    // 0x180ad0bec: add rsi, rcx
    rsi = t157;

    // 0x180ad0bf3: sub rcx, rsi
    rcx = v6754;

    // 0x180ad0bf6: mov r8, rsi
    r8 = v6772;

    // 0x180ad0c03: add rsi, rcx
    rsi = t158;

    // 0x180ad0c0a: sub rcx, rsi
    rcx = v6776;

    // 0x180ad0c17: add rdi, rcx
    rdi = t159;

    // 0x180ad0c1f: add rax, qword ptr [rbp - 0x120]
    rax = v3770;

    // 0x180ad0c26: add rax, rdx
    rax = v6822;

    // 0x180ad0c29: add rax, r8
    rax = v6830;

    // 0x180ad0c2c: add rax, rsi
    rax = v6838;

    // 0x180ad0c2f: add rax, rdi
    rax = v6846;

    // 0x180ad0c3c: add rcx, rax
    rcx = t160;

    // 0x180ad0c3f: add rcx, qword ptr [rbp - 0x20]
    rcx = t161;

    // 0x180ad0c43: mov r12, r11
    r12 = v6460;

    // 0x180ad0c4d: pop rbp
    rbp = v2057;

    // 0x18134ccb2: mov rbp, rsp
    rbp = v6895;

    // 0x18134ccbc: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18134ccc8: mov r11, qword ptr [r12 + 0x178]
    r11 = v6612;

    // 0x18134ccd0: mov r9, qword ptr [r12 + 0x198]
    r9 = v6713;

    // 0x18134cce7: seta cl
    rcx = t162;

    // 0x18134ccea: mov rdx, rcx
    rdx = v6951;

    // 0x18134ccfb: xor rcx, r9
    rcx = t163;

    // 0x18134cd08: add rcx, rdi
    rcx = t164;

    // 0x18134cd15: add rax, rcx
    rax = t165;

    // 0x18134cd18: imul rax, rdx
    rax = t166;

    // 0x18134cd3c: seta dl
    rdx = t167;

    // 0x18134cd4d: mov rdx, r11
    rdx = v6930;

    // 0x18134cd50: xor r11, r8
    r11 = t168;

    // 0x18134cd53: imul r11, r8
    r11 = t169;

    // 0x18134cd57: mov rcx, r11
    rcx = v7062;

    // 0x18134cd5a: shr rcx, 0x3c
    rcx = t170;

    // 0x18134cd5e: mov rsi, r11
    rsi = v7062;

    // 0x18134cd61: shr rsi, 0x20
    rsi = t171;

    // 0x18134cd65: shr rsi, cl
    rsi = t172;

    // 0x18134cd72: mov r14, rdx
    r14 = v7053;

    // 0x18134cd75: xor r14, rbx
    r14 = t173;

    // 0x18134cd78: imul r14, rbx
    r14 = t174;

    // 0x18134cd7c: mov rcx, r14
    rcx = v7102;

    // 0x18134cd7f: shr rcx, 0x3c
    rcx = t175;

    // 0x18134cd83: mov r15, r14
    r15 = v7102;

    // 0x18134cd86: shr r15, 0x20
    r15 = t176;

    // 0x18134cd8a: shr r15, cl
    r15 = t177;

    // 0x18134cd8d: xor rsi, r11
    rsi = t178;

    // 0x18134cd90: imul rsi, r8
    rsi = t179;

    // 0x18134cd94: xor r15, r14
    r15 = t180;

    // 0x18134cd97: imul r15, rbx
    r15 = t181;

    // 0x18134cd9b: xor r15, rsi
    r15 = t182;

    // 0x18134cda8: xor r8, r15
    r8 = t183;

    // 0x18134cdb9: mov rbx, rdx
    rbx = v7053;

    // 0x18134cdbc: xor rbx, r11
    rbx = t184;

    // 0x18134cdbf: imul rbx, r11
    rbx = t185;

    // 0x18134cdc3: mov rcx, rbx
    rcx = v7191;

    // 0x18134cdc6: shr rcx, 0x3c
    rcx = t186;

    // 0x18134cdca: mov r14, rbx
    r14 = v7191;

    // 0x18134cdcd: shr r14, 0x20
    r14 = t187;

    // 0x18134cdd1: shr r14, cl
    r14 = t188;

    // 0x18134cdd4: xor r14, rbx
    r14 = t189;

    // 0x18134cdd7: imul r14, r11
    r14 = t190;

    // 0x18134cddf: xor r14, rsi
    r14 = t191;

    // 0x18134cdec: xor rcx, r14
    rcx = t192;

    // 0x18134cdf1: or rcx, r8
    rcx = t193;

    // 0x18134cdf4: sete bl
    rbx = t194;

    // 0x18134ce01: mov r11, rdx
    r11 = v7053;

    // 0x18134ce04: xor r11, r8
    r11 = t195;

    // 0x18134ce07: imul r11, r8
    r11 = t196;

    // 0x18134ce0b: mov rcx, r11
    rcx = v7285;

    // 0x18134ce0e: shr rcx, 0x3c
    rcx = t197;

    // 0x18134ce12: mov r14, r11
    r14 = v7285;

    // 0x18134ce15: shr r14, 0x20
    r14 = t198;

    // 0x18134ce19: shr r14, cl
    r14 = t199;

    // 0x18134ce1c: xor r14, r11
    r14 = t200;

    // 0x18134ce1f: imul r14, r8
    r14 = t201;

    // 0x18134ce23: xor r14, rsi
    r14 = t202;

    // 0x18134ce38: sete cl
    rcx = t203;

    // 0x18134ce3b: and ecx, ebx
    rcx = t204;

    // 0x18134ce3d: mov rsi, rcx
    rsi = v7347;

    // 0x18134ce40: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x18134ce52: mov r14, r13
    r14 = v7356;

    // 0x18134ce55: xor r14, rbx
    r14 = t205;

    // 0x18134ce58: imul r14, rbx
    r14 = t206;

    // 0x18134ce5c: mov rcx, r14
    rcx = v7369;

    // 0x18134ce5f: shr rcx, 0x3c
    rcx = t207;

    // 0x18134ce63: mov r11, r14
    r11 = v7369;

    // 0x18134ce66: shr r11, 0x20
    r11 = t208;

    // 0x18134ce6a: shr r11, cl
    r11 = t209;

    // 0x18134ce7b: mov r12, r13
    r12 = v7356;

    // 0x18134ce7e: xor r12, r15
    r12 = t210;

    // 0x18134ce81: imul r12, r15
    r12 = t211;

    // 0x18134ce85: mov rcx, r12
    rcx = v7420;

    // 0x18134ce88: shr rcx, 0x3c
    rcx = t212;

    // 0x18134ce8c: mov r8, r12
    r8 = v7420;

    // 0x18134ce8f: shr r8, 0x20
    r8 = t213;

    // 0x18134ce93: shr r8, cl
    r8 = t214;

    // 0x18134ce96: xor r11, r14
    r11 = t215;

    // 0x18134ce99: imul r11, rbx
    r11 = t216;

    // 0x18134ce9d: xor r8, r12
    r8 = t217;

    // 0x18134cea0: imul r8, r15
    r8 = t218;

    // 0x18134cea4: xor r11, r8
    r11 = t219;

    // 0x18134ceb1: xor rbx, r11
    rbx = t220;

    // 0x18134cebe: mov r14, r13
    r14 = v7356;

    // 0x18134cec1: xor r14, r11
    r14 = t221;

    // 0x18134cec4: imul r14, r11
    r14 = t222;

    // 0x18134cec8: mov rcx, r14
    rcx = v7498;

    // 0x18134cecb: shr rcx, 0x3c
    rcx = t223;

    // 0x18134cecf: mov r15, r14
    r15 = v7498;

    // 0x18134ced2: shr r15, 0x20
    r15 = t224;

    // 0x18134ced6: shr r15, cl
    r15 = t225;

    // 0x18134ced9: xor r15, r14
    r15 = t226;

    // 0x18134cedc: imul r15, r11
    r15 = t227;

    // 0x18134cee0: xor r15, r8
    r15 = t228;

    // 0x18134ceed: xor rcx, r15
    rcx = t229;

    // 0x18134cef0: mov edx, r9d
    rdx = t230;

    // 0x18134cef3: xor dl, 1
    rdx = t231;

    // 0x18134cef9: or rcx, rbx
    rcx = t232;

    // 0x18134cefc: sete bl
    rbx = t233;

    // 0x18134cf09: mov r14, r13
    r14 = v7356;

    // 0x18134cf0c: xor r14, r11
    r14 = t234;

    // 0x18134cf0f: imul r14, r11
    r14 = t235;

    // 0x18134cf13: mov rcx, r14
    rcx = v7588;

    // 0x18134cf16: shr rcx, 0x3c
    rcx = t236;

    // 0x18134cf1a: mov r15, r14
    r15 = v7588;

    // 0x18134cf1d: shr r15, 0x20
    r15 = t237;

    // 0x18134cf21: shr r15, cl
    r15 = t238;

    // 0x18134cf24: xor r15, r14
    r15 = t239;

    // 0x18134cf27: imul r15, r11
    r15 = t240;

    // 0x18134cf2b: mov r12, qword ptr [rbp - 0x58]
    r12 = v7038;

    // 0x18134cf2f: and bl, r12b
    rbx = t241;

    // 0x18134cf32: xor r15, r8
    r15 = t242;

    // 0x18134cf48: sete r11b
    r11 = t243;

    // 0x18134cf4c: movzx ecx, bl
    rcx = t244;

    // 0x18134cf4f: and r11d, ecx
    r11 = t245;

    // 0x18134cf52: mov r15, r11
    r15 = v7663;

    // 0x18134cf63: xor rcx, r9
    rcx = t246;

    // 0x18134cf66: add rcx, rdi
    rcx = t247;

    // 0x18134cf73: add r11, rcx
    r11 = t248;

    // 0x18134cf84: imul rdi, rsi
    rdi = t249;

    // 0x18134cf88: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6880;

    // 0x18134cf8c: add rdi, qword ptr [rcx + 0x50]
    rdi = t250;

    // 0x18134cf97: mov rdx, qword ptr [rcx]
    rdx = v6368;

    // 0x18134cf9e: mov rdi, qword ptr [rcx + 8]
    rdi = v2059;

    // 0x18134cfa2: mov rdx, qword ptr [rcx + 0x38]
    rdx = v6381;

    // 0x18134cfa6: mov rbx, qword ptr [rcx + 0x78]
    rbx = v5808;

    // 0x18134cfae: mov rbx, qword ptr [rcx + 0x80]
    rbx = v5921;

    // 0x18134cfbc: mov rbx, qword ptr [rcx + 0xa0]
    rbx = v2055;

    // 0x18134cfca: mov rbx, qword ptr [rcx + 0xc8]
    rbx = v6167;

    // 0x18134cfd8: mov rbx, qword ptr [rcx + 0xf8]
    rbx = v6311;

    // 0x18134cfe6: mov rbx, qword ptr [rcx + 0x170]
    rbx = v2411;

    // 0x18134cff4: mov rsi, qword ptr [rcx + 0xb8]
    rsi = v6084;

    // 0x18134cffb: mov rax, qword ptr [rax + r10]
    rax = v3362;

    // 0x18134d006: mov r14, qword ptr [rbp - 0x10]
    r14 = v6951;

    // 0x18134d00a: imul r11, r14
    r11 = t251;

    // 0x18134d00e: mov rax, qword ptr [r11 + r10]
    rax = v3362;

    // 0x18134d020: mov r11, r9
    r11 = v6932;

    // 0x18134d023: xor rcx, r9
    rcx = t252;

    // 0x18134d026: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6917;

    // 0x18134d02d: sub r10, rcx
    r10 = t253;

    // 0x18134d03a: add rax, r10
    rax = t254;

    // 0x18134d03d: mov r9b, byte ptr [rbp - 0x28]
    r9 = t255;

    // 0x18134d041: or r9b, byte ptr [rbp - 1]
    r9 = t256;

    // 0x18134d045: movzx r9d, r9b
    r9 = t257;

    // 0x18134d049: and r9d, 1
    r9 = t258;

    // 0x18134d04d: or r9, r15
    r9 = t259;

    // 0x18134d057: mov r10, r9
    r10 = v7937;

    // 0x18134d061: imul r10, rdx
    r10 = t260;

    // 0x18134d077: imul r15, rdx
    r15 = t261;

    // 0x18134d085: mov rdx, r10
    rdx = v7968;

    // 0x18134d088: imul rdx, r9
    rdx = t262;

    // 0x18134d093: add r15, rdx
    r15 = t263;

    // 0x18134d09a: add rsi, r15
    rsi = t264;

    // 0x18134d0a4: mov r15, r12
    r15 = v7628;

    // 0x18134d0a7: imul rax, r12
    rax = t265;

    // 0x18134d0cc: seta r9b
    r9 = t266;

    // 0x18134d0d0: add rax, rcx
    rax = t267;

    // 0x18134d0dd: xor rcx, r11
    rcx = t268;

    // 0x18134d0e0: sub rcx, rax
    rcx = t269;

    // 0x18134d0ed: add r10, rcx
    r10 = t270;

    // 0x18134d0f0: imul r10, r9
    r10 = t271;

    // 0x18134d0fe: xor rcx, r11
    rcx = t272;

    // 0x18134d101: mov r12, r11
    r12 = v7879;

    // 0x18134d104: sub rcx, rax
    rcx = t273;

    // 0x18134d107: sub rcx, r10
    rcx = t274;

    // 0x18134d114: add r11, rcx
    r11 = t275;

    // 0x18134d117: add rax, rbx
    rax = t276;

    // 0x18134d11a: add rax, r10
    rax = t277;

    // 0x18134d127: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7053;

    // 0x18134d12b: xor rdx, r10
    rdx = t278;

    // 0x18134d12e: imul rdx, r10
    rdx = t279;

    // 0x18134d132: mov rcx, rdx
    rcx = v8190;

    // 0x18134d135: shr rcx, 0x3c
    rcx = t280;

    // 0x18134d139: mov rbx, rdx
    rbx = v8190;

    // 0x18134d13c: shr rbx, 0x20
    rbx = t281;

    // 0x18134d140: shr rbx, cl
    rbx = t282;

    // 0x18134d143: imul r11, r14
    r11 = t283;

    // 0x18134d147: add rax, r11
    rax = t284;

    // 0x18134d14a: xor rbx, rdx
    rbx = t285;

    // 0x18134d14d: imul rbx, r10
    rbx = t286;

    // 0x18134d151: xor rbx, qword ptr [rbp - 0x20]
    rbx = t287;

    // 0x18134d163: xor r13, rdx
    r13 = t288;

    // 0x18134d166: imul r13, rdx
    r13 = t289;

    // 0x18134d16a: mov rcx, r13
    rcx = v8269;

    // 0x18134d16d: shr rcx, 0x3c
    rcx = t290;

    // 0x18134d171: mov rsi, r13
    rsi = v8269;

    // 0x18134d174: shr rsi, 0x20
    rsi = t291;

    // 0x18134d178: shr rsi, cl
    rsi = t292;

    // 0x18134d17b: xor rsi, r13
    rsi = t293;

    // 0x18134d17e: imul rsi, rdx
    rsi = t294;

    // 0x18134d182: xor rsi, r8
    rsi = t295;

    // 0x18134d185: mov r8, rsi
    r8 = v8309;

    // 0x18134d199: add rcx, rbx
    rcx = t296;

    // 0x18134d19c: imul rcx, qword ptr [rbp - 0x70]
    rcx = t297;

    // 0x18134d1a1: mov rdx, r15
    rdx = v8048;

    // 0x18134d1a4: and edx, r12d
    rdx = t298;

    // 0x18134d1b5: sub rsi, rcx
    rsi = t299;

    // 0x18134d1b8: imul rsi, rdx
    rsi = t300;

    // 0x18134d1bc: add rsi, rcx
    rsi = t301;

    // 0x18134d1bf: mov rcx, r8
    rcx = v8316;

    // 0x18134d1c2: sub rcx, rsi
    rcx = t302;

    // 0x18134d1cf: add r15, rcx
    r15 = t303;

    // 0x18134d1d2: imul r15, qword ptr [rbp - 0x30]
    r15 = t304;

    // 0x18134d1e1: mov r10, rdi
    r10 = v7761;

    // 0x18134d1e4: xor r10, r8
    r10 = t305;

    // 0x18134d1e7: imul r10, r8
    r10 = t306;

    // 0x18134d1eb: mov rcx, r10
    rcx = v8421;

    // 0x18134d1ee: shr rcx, 0x3c
    rcx = t307;

    // 0x18134d1f2: mov rdx, r10
    rdx = v8421;

    // 0x18134d1f5: shr rdx, 0x20
    rdx = t308;

    // 0x18134d1f9: shr rdx, cl
    rdx = t309;

    // 0x18134d1fc: add r15, rsi
    r15 = t310;

    // 0x18134d1ff: xor rdx, r10
    rdx = t311;

    // 0x18134d202: imul rdx, r8
    rdx = t312;

    // 0x18134d210: mov r8, rdi
    r8 = v7761;

    // 0x18134d213: xor r8, rsi
    r8 = t313;

    // 0x18134d216: imul r8, rsi
    r8 = t314;

    // 0x18134d21a: mov rcx, r8
    rcx = v8480;

    // 0x18134d21d: shr rcx, 0x3c
    rcx = t315;

    // 0x18134d221: mov r10, r8
    r10 = v8480;

    // 0x18134d224: shr r10, 0x20
    r10 = t316;

    // 0x18134d228: shr r10, cl
    r10 = t317;

    // 0x18134d22b: xor r10, r8
    r10 = t318;

    // 0x18134d22e: imul r10, rsi
    r10 = t319;

    // 0x18134d232: xor r10, rdx
    r10 = t320;

    // 0x18134d23f: xor rsi, r10
    rsi = t321;

    // 0x18134d24c: mov rbx, rdi
    rbx = v7761;

    // 0x18134d24f: xor rbx, r10
    rbx = t322;

    // 0x18134d252: imul rbx, r10
    rbx = t323;

    // 0x18134d256: mov rcx, rbx
    rcx = v8547;

    // 0x18134d259: shr rcx, 0x3c
    rcx = t324;

    // 0x18134d25d: mov r8, rbx
    r8 = v8547;

    // 0x18134d260: shr r8, 0x20
    r8 = t325;

    // 0x18134d264: shr r8, cl
    r8 = t326;

    // 0x18134d267: xor r8, rbx
    r8 = t327;

    // 0x18134d26a: imul r8, r10
    r8 = t328;

    // 0x18134d26e: xor r8, rdx
    r8 = t329;

    // 0x18134d27b: mov rbx, rdi
    rbx = v7761;

    // 0x18134d27e: xor rbx, r10
    rbx = t330;

    // 0x18134d281: imul rbx, r10
    rbx = t331;

    // 0x18134d285: mov rcx, rbx
    rcx = v8605;

    // 0x18134d288: shr rcx, 0x3c
    rcx = t332;

    // 0x18134d28c: mov r14, rbx
    r14 = v8605;

    // 0x18134d28f: shr r14, 0x20
    r14 = t333;

    // 0x18134d293: shr r14, cl
    r14 = t334;

    // 0x18134d2a0: xor rcx, r8
    rcx = t335;

    // 0x18134d2a3: or rcx, rsi
    rcx = t336;

    // 0x18134d2a6: xor r14, rbx
    r14 = t337;

    // 0x18134d2a9: imul r14, r10
    r14 = t338;

    // 0x18134d2ad: xor r14, rdx
    r14 = t339;

    // 0x18134d2ba: xor rsi, r14
    rsi = t340;

    // 0x18134d2bd: mov ebx, r9d
    rbx = t341;

    // 0x18134d2c0: mov r14, r12
    r14 = v8135;

    // 0x18134d2ca: and bl, r14b
    rbx = t342;

    // 0x18134d2d7: sub r10, r15
    r10 = t343;

    // 0x18134d2da: movzx r8d, bl
    r8 = t344;

    // 0x18134d2e5: imul r10, r8
    r10 = t345;

    // 0x18134d2ec: or rsi, rcx
    rsi = t346;

    // 0x18134d2ef: sete r13b
    r13 = t347;

    // 0x18134d301: xor rdi, r8
    rdi = t348;

    // 0x18134d304: imul rdi, r8
    rdi = t349;

    // 0x18134d308: mov rcx, rdi
    rcx = v8758;

    // 0x18134d30b: shr rcx, 0x3c
    rcx = t350;

    // 0x18134d30f: mov rsi, rdi
    rsi = v8758;

    // 0x18134d312: shr rsi, 0x20
    rsi = t351;

    // 0x18134d316: shr rsi, cl
    rsi = t352;

    // 0x18134d319: and r13d, r9d
    r13 = t353;

    // 0x18134d31c: xor rsi, rdi
    rsi = t354;

    // 0x18134d31f: imul rsi, r8
    rsi = t355;

    // 0x18134d323: xor rsi, rdx
    rsi = t356;

    // 0x18134d326: sub rsi, r15
    rsi = t357;

    // 0x18134d329: sub rsi, r10
    rsi = t358;

    // 0x18134d33a: mov r11, qword ptr [rbp - 0x18]
    r11 = v7864;

    // 0x18134d33e: mov rdi, r11
    rdi = v8842;

    // 0x18134d348: mov rcx, rdi
    rcx = v8853;

    // 0x18134d34f: mov r8, rdi
    r8 = v8853;

    // 0x18134d363: add r12, rsi
    r12 = t359;

    // 0x18134d377: mov rsi, r11
    rsi = v8842;

    // 0x18134d381: mov rcx, rsi
    rcx = v8914;

    // 0x18134d388: mov rdi, rsi
    rdi = v8914;

    // 0x18134d3b3: mov r8, r11
    r8 = v8842;

    // 0x18134d3bd: mov rcx, r8
    rcx = v8981;

    // 0x18134d3c4: mov r9, r8
    r9 = v8981;

    // 0x18134d3e5: imul r12, r13
    r12 = t360;

    // 0x18134d3e9: mov ebx, r14d
    rbx = t361;

    // 0x18134d3ec: mov r14, qword ptr [rbp - 0x10]
    r14 = v6951;

    // 0x18134d3f0: and bl, r14b
    rbx = t362;

    // 0x18134d3f3: lea rsi, [r10 + r12]
    rsi = t363;

    // 0x18134d3f7: add rsi, r15
    rsi = t364;

    // 0x18134d404: sub r10, rsi
    r10 = t365;

    // 0x18134d407: movzx r8d, bl
    r8 = t366;

    // 0x18134d40f: imul r10, r8
    r10 = t367;

    // 0x18134d416: sete r8b
    r8 = t368;

    // 0x18134d424: mov r9, r11
    r9 = v8842;

    // 0x18134d42e: mov rcx, r9
    rcx = v9112;

    // 0x18134d435: mov rbx, r9
    rbx = v9112;

    // 0x18134d43f: and r8b, r14b
    r8 = t368;

    // 0x18134d470: mov r14, rdx
    r14 = v9198;

    // 0x18134d488: mov rcx, r11
    rcx = v9228;

    // 0x18134d48f: mov rax, r11
    rax = v9228;

    // 0x18134d4aa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7748;

    // 0x18134d4ae: add rsi, rcx
    rsi = t369;

    // 0x18134d4bb: add rdx, rcx
    rdx = t370;

    // 0x18134d4be: mov r9, qword ptr [rbp - 0x58]
    r9 = v8346;

    // 0x18134d4c2: imul rdx, r9
    rdx = t371;

    // 0x18134d4d7: add rdi, rcx
    rdi = t372;

    // 0x18134d4e1: sub rcx, rdx
    rcx = t373;

    // 0x18134d4ee: add rdx, rcx
    rdx = t374;

    // 0x18134d4f8: add rcx, rax
    rcx = t375;

    // 0x18134d4ff: sub rax, r15
    rax = t376;

    // 0x18134d502: sub rax, qword ptr [rbp - 0x38]
    rax = t377;

    // 0x18134d506: sub rax, r12
    rax = t378;

    // 0x18134d509: sub rax, r10
    rax = t379;

    // 0x18134d516: add rcx, rax
    rcx = t380;

    // 0x18134d519: add rsi, r10
    rsi = t381;

    // 0x18134d526: add rbx, rsi
    rbx = t382;

    // 0x18134d529: mov r15, r14
    r15 = v9259;

    // 0x18134d534: add rbx, rcx
    rbx = v9442;

    // 0x18134d54b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7763;

    // 0x18134d552: imul rax, r8
    rax = t383;

    // 0x18134d556: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7968;

    // 0x18134d564: imul rdx, rcx
    rdx = t384;

    // 0x18134d568: add rdx, rax
    rdx = t385;

    // 0x18134d575: mov rax, qword ptr [rbp - 0x70]
    rax = v7354;

    // 0x18134d579: imul r10, rax
    r10 = t386;

    // 0x18134d587: add r11, r10
    r11 = t387;

    // 0x18134d58a: imul r11, r9
    r11 = t388;

    // 0x18134d58e: sub r10, r11
    r10 = t389;

    // 0x18134d59b: add rdi, r10
    rdi = t390;

    // 0x18134d59e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7663;

    // 0x18134d5a2: imul rdi, rsi
    rdi = t391;

    // 0x18134d5aa: sub r10, rdi
    r10 = t392;

    // 0x18134d5b7: add r14, r10
    r14 = t393;

    // 0x18134d5ba: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8712;

    // 0x18134d5c1: imul r14, rdi
    r14 = t394;

    // 0x18134d5c9: sub r10, r14
    r10 = t395;

    // 0x18134d5d6: add r12, r10
    r12 = t396;

    // 0x18134d5d9: imul r12, r13
    r12 = t397;

    // 0x18134d5e1: mov r14, r13
    r14 = v8788;

    // 0x18134d5e4: or r14, rdi
    r14 = t398;

    // 0x18134d5e7: imul r8, rcx
    r8 = t399;

    // 0x18134d5eb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8029;

    // 0x18134d5f2: imul rcx, r14
    rcx = t400;

    // 0x18134d5f6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7995;

    // 0x18134d5fd: sub rdi, rcx
    rdi = t401;

    // 0x18134d600: add rdi, r8
    rdi = t402;

    // 0x18134d603: mov r8, qword ptr [rbp - 0x28]
    r8 = t403;

    // 0x18134d607: sub r8, rcx
    r8 = t404;

    // 0x18134d60a: add rcx, rdx
    rcx = t405;

    // 0x18134d60d: imul r8, qword ptr [rbp - 0x20]
    r8 = t406;

    // 0x18134d612: sub rdi, r8
    rdi = t407;

    // 0x18134d615: add rcx, r8
    rcx = t408;

    // 0x18134d61c: add rcx, rdi
    rcx = v9709;

    // 0x18134d61f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6880;

    // 0x18134d634: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7778;

    // 0x18134d63b: imul r15, rdi
    r15 = t409;

    // 0x18134d63f: mov r13, qword ptr [rbp - 0xe0]
    r13 = v7791;

    // 0x18134d646: sub rdi, r13
    rdi = t410;

    // 0x18134d649: mov r8, rax
    r8 = v9519;

    // 0x18134d64c: imul r8, rdi
    r8 = t411;

    // 0x18134d650: add r13, r8
    r13 = t412;

    // 0x18134d653: sub r15, r13
    r15 = t413;

    // 0x18134d656: mov rcx, r9
    rcx = v9304;

    // 0x18134d659: imul r15, r9
    r15 = t414;

    // 0x18134d65d: or rcx, rax
    rcx = t415;

    // 0x18134d660: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7765;

    // 0x18134d664: mov rax, qword ptr [rbp - 0x10]
    rax = v9185;

    // 0x18134d668: sub rdx, rax
    rdx = v9806;

    // 0x18134d66f: or rcx, rsi
    rcx = t416;

    // 0x18134d672: imul rcx, rdx
    rcx = t417;

    // 0x18134d680: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8135;

    // 0x18134d687: xor rsi, r12
    rsi = t418;

    // 0x18134d68a: lea r9, [rax + rcx]
    r9 = v9836;

    // 0x18134d68e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6917;

    // 0x18134d692: mov rdx, rbx
    rdx = v9853;

    // 0x18134d695: sub rdx, r9
    rdx = t419;

    // 0x18134d698: add rdx, rsi
    rdx = t420;

    // 0x18134d69b: mov rax, qword ptr [rbp - 0xe8]
    rax = v7830;

    // 0x18134d6a2: sub rax, r9
    rax = t421;

    // 0x18134d6a5: imul rax, r14
    rax = t422;

    // 0x18134d6a9: sub rdx, rax
    rdx = t423;

    // 0x18134d6b6: add rsi, rdx
    rsi = t424;

    // 0x18134d6b9: add rcx, rax
    rcx = t425;

    // 0x18134d6bc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9810;

    // 0x18134d6c0: sub rdx, rcx
    rdx = t426;

    // 0x18134d6c3: add rax, r9
    rax = t427;

    // 0x18134d6c6: mov r9, qword ptr [rbp - 0x20]
    r9 = v9075;

    // 0x18134d6ca: imul rsi, r9
    rsi = t428;

    // 0x18134d6ce: sub rdx, rsi
    rdx = t429;

    // 0x18134d6d1: add rax, rsi
    rax = t430;

    // 0x18134d6d9: add rax, rdx
    rax = v9945;

    // 0x18134d6dc: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6880;

    // 0x18134d6e4: add r8, r15
    r8 = t431;

    // 0x18134d6e7: sub rdi, r8
    rdi = t432;

    // 0x18134d6f4: xor rax, r12
    rax = t433;

    // 0x18134d6f7: sub rbx, r13
    rbx = t434;

    // 0x18134d6fa: add rbx, rax
    rbx = t435;

    // 0x18134d6fd: mov rax, rdi
    rax = v9986;

    // 0x18134d700: imul rax, qword ptr [rbp - 0x30]
    rax = t436;

    // 0x18134d705: sub rbx, r15
    rbx = t437;

    // 0x18134d708: sub rbx, rax
    rbx = t438;

    // 0x18134d715: add rcx, rbx
    rcx = t439;

    // 0x18134d718: imul rcx, r14
    rcx = t440;

    // 0x18134d71c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7845;

    // 0x18134d723: sub rsi, r13
    rsi = t441;

    // 0x18134d726: sub rsi, r15
    rsi = t442;

    // 0x18134d729: sub rsi, rax
    rsi = t443;

    // 0x18134d72c: sub rsi, rcx
    rsi = t444;

    // 0x18134d72f: add rcx, rax
    rcx = t445;

    // 0x18134d732: add r15, r13
    r15 = t446;

    // 0x18134d735: sub rdi, rcx
    rdi = t447;

    // 0x18134d738: add r15, rcx
    r15 = t448;

    // 0x18134d73b: imul rsi, r9
    rsi = t449;

    // 0x18134d73f: sub rdi, rsi
    rdi = t450;

    // 0x18134d742: add r15, rsi
    r15 = t451;

    // 0x18134d745: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9259;

    // 0x18134d74d: add r15, rdi
    r15 = v10133;

    // 0x18134d757: mov r12, rdx
    r12 = v9965;

    // 0x18134d768: mov rdi, qword ptr [rbp - 0x100]
    rdi = v7804;

    // 0x18134d76f: imul rcx, rdi
    rcx = t452;

    // 0x18134d773: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7937;

    // 0x18134d77a: imul r8, rdi
    r8 = t453;

    // 0x18134d788: mov rsi, r8
    rsi = v10180;

    // 0x18134d78b: imul rsi, rdx
    rsi = t454;

    // 0x18134d78f: add rsi, rcx
    rsi = t455;

    // 0x18134d792: imul r8, rax
    r8 = t456;

    // 0x18134d796: or r14, r9
    r14 = t457;

    // 0x18134d79d: imul rax, rdi
    rax = t458;

    // 0x18134d7a1: mov r15, qword ptr [rbp - 0x10]
    r15 = v9185;

    // 0x18134d7a5: add rax, r15
    rax = v10213;

    // 0x18134d7a8: add rax, r8
    rax = t459;

    // 0x18134d7ab: imul rax, r14
    rax = t460;

    // 0x18134d7af: imul rdi, rdx
    rdi = t461;

    // 0x18134d7b3: add rdi, r8
    rdi = t462;

    // 0x18134d7b6: add rsi, rax
    rsi = t463;

    // 0x18134d7b9: sub rdi, rax
    rdi = t464;

    // 0x18134d7c0: mov r8, rbx
    r8 = v10141;

    // 0x18134d7c3: add rdi, rsi
    rdi = v10251;

    // 0x18134d7ce: mov al, byte ptr [rbp - 1]
    rax = t465;

    // 0x18134d7d1: mov cl, byte ptr [rbp - 3]
    rcx = t466;

    // 0x18134d7d4: or al, cl
    rax = t467;

    // 0x18134d7d6: mov dl, byte ptr [rbp - 2]
    rdx = t468;

    // 0x18134d7d9: or dl, cl
    rdx = t469;

    // 0x18134d7db: and dl, al
    rdx = t470;

    // 0x18134d7dd: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9627;

    // 0x18134d7e1: sub r10, rbx
    r10 = t471;

    // 0x18134d7ee: add rax, r10
    rax = t472;

    // 0x18134d7f1: mov rcx, r9
    rcx = v9931;

    // 0x18134d7f4: imul rax, r9
    rax = t473;

    // 0x18134d7f8: or cl, dl
    rcx = t474;

    // 0x18134d7fa: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7817;

    // 0x18134d801: sub rdx, r15
    rdx = v10352;

    // 0x18134d804: movzx ecx, cl
    rcx = t475;

    // 0x18134d807: or rcx, r8
    rcx = v10364;

    // 0x18134d80a: imul rcx, rdx
    rcx = t476;

    // 0x18134d80e: add rcx, r15
    rcx = v10373;

    // 0x18134d819: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9352;

    // 0x18134d820: add rdx, qword ptr [rbp - 0xd0]
    rdx = t477;

    // 0x18134d827: imul rdx, qword ptr [rbp - 0x30]
    rdx = t478;

    // 0x18134d82c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9371;

    // 0x18134d830: sub rdi, rdx
    rdi = t479;

    // 0x18134d83d: add rcx, rdi
    rcx = t480;

    // 0x18134d840: add rdx, qword ptr [rbp - 0x98]
    rdx = t481;

    // 0x18134d847: mov rdi, rdx
    rdi = v10430;

    // 0x18134d854: add rdx, rdi
    rdx = t482;

    // 0x18134d85b: add rdx, rcx
    rdx = v10442;

    // 0x18134d866: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9323;

    // 0x18134d86d: add rcx, qword ptr [rbp - 0x50]
    rcx = t483;

    // 0x18134d879: sub r10, rax
    r10 = t484;

    // 0x18134d886: add rcx, r10
    rcx = t485;

    // 0x18134d88d: add r11, qword ptr [rbp - 0x110]
    r11 = t486;

    // 0x18134d894: add r11, qword ptr [rbp - 0x48]
    r11 = t487;

    // 0x18134d898: add r11, qword ptr [rbp - 0x38]
    r11 = t488;

    // 0x18134d89c: add r11, rbx
    r11 = t489;

    // 0x18134d89f: add r11, rax
    r11 = t490;

    // 0x18134d8a2: add r11, rcx
    r11 = v10548;

    // 0x18134d8af: add rax, r11
    rax = t491;

    // 0x18134d8b2: add rax, qword ptr [rbp - 0x88]
    rax = t492;

    // 0x18134d8c0: pop rbp
    rbp = v6890;

    // 0x1804021bc: mov rsp, r12
    rsp = v10166;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9721;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9957;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10147;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6084;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10273;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6241;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10377;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6501;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6612;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v10622;

    // 0x18019f210: mov r8, rcx
    r8 = v10622;

    // 0x18019f213: imul r8, rax
    r8 = t493;

    // 0x18019f217: mov r14, r8
    r14 = v10760;

    // 0x18019f21a: shr r14, 0x20
    r14 = t494;

    // 0x18019f21e: mov rcx, r8
    rcx = v10760;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t495;

    // 0x18019f225: shr r14, cl
    r14 = t496;

    // 0x18019f228: mov rsi, rdx
    rsi = v10624;

    // 0x18019f22b: xor r14, r8
    r14 = t497;

    // 0x18019f22e: imul r14, rax
    r14 = t498;

    // 0x18019f232: xor r14, rdi
    r14 = t499;

    // 0x18019f23f: imul rax, r14
    rax = t500;

    // 0x18019f24a: neg rax
    rax = t501;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t502;

    // 0x18019f266: neg rax
    rax = t503;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t504;

    // 0x18019f282: neg rax
    rax = t505;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t506;

    // 0x18019f2a1: xor r8, rdi
    r8 = t507;

    // 0x18019f2a4: xor r8, rax
    r8 = t508;

    // 0x18019f2b1: imul rax, r14
    rax = t509;

    // 0x18019f2bc: sub r9, rax
    r9 = t510;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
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
    *(uint8_t*)0x7fff001fee7f = t518;
    *(uint8_t*)0x7fff001fee7e = t519;
    *(uint8_t*)0x7fff001fee7d = t520;
    *(uint8_t*)0x7fff001fee7c = t521;
    *(uint8_t*)0x7fff001fee7b = t522;
    *(uint8_t*)0x7fff001fee7a = t523;
    *(uint8_t*)0x7fff001fee79 = t524;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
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
    *(uint8_t*)0x7fff001feebf = t532;
    *(uint8_t*)0x7fff001feebe = t533;
    *(uint8_t*)0x7fff001feebd = t534;
    *(uint8_t*)0x7fff001feebc = t535;
    *(uint8_t*)0x7fff001feebb = t536;
    *(uint8_t*)0x7fff001feeba = t537;
    *(uint8_t*)0x7fff001feeb9 = t538;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t539;
    *(uint8_t*)0x7fff001feec6 = t540;
    *(uint8_t*)0x7fff001feec5 = t541;
    *(uint8_t*)0x7fff001feec4 = t542;
    *(uint8_t*)0x7fff001feec3 = t543;
    *(uint8_t*)0x7fff001feec2 = t544;
    *(uint8_t*)0x7fff001feec1 = t545;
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
    *(uint8_t*)0x7fff001feee7 = t546;
    *(uint8_t*)0x7fff001feee6 = t547;
    *(uint8_t*)0x7fff001feee5 = t548;
    *(uint8_t*)0x7fff001feee4 = t549;
    *(uint8_t*)0x7fff001feee3 = t550;
    *(uint8_t*)0x7fff001feee2 = t551;
    *(uint8_t*)0x7fff001feee1 = t552;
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
    *(uint8_t*)0x7fff001feeff = t553;
    *(uint8_t*)0x7fff001feefe = t554;
    *(uint8_t*)0x7fff001feefd = t555;
    *(uint8_t*)0x7fff001feefc = t556;
    *(uint8_t*)0x7fff001feefb = t557;
    *(uint8_t*)0x7fff001feefa = t558;
    *(uint8_t*)0x7fff001feef9 = t559;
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
    *(uint8_t*)0x7fff001fef0f = t560;
    *(uint8_t*)0x7fff001fef0e = t561;
    *(uint8_t*)0x7fff001fef0d = t562;
    *(uint8_t*)0x7fff001fef0c = t563;
    *(uint8_t*)0x7fff001fef0b = t564;
    *(uint8_t*)0x7fff001fef0a = t565;
    *(uint8_t*)0x7fff001fef09 = t566;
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
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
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
    *(uint8_t*)0x7fff001fef67 = t574;
    *(uint8_t*)0x7fff001fef66 = t575;
    *(uint8_t*)0x7fff001fef65 = t576;
    *(uint8_t*)0x7fff001fef64 = t577;
    *(uint8_t*)0x7fff001fef63 = t578;
    *(uint8_t*)0x7fff001fef62 = t579;
    *(uint8_t*)0x7fff001fef61 = t580;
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
    *(uint8_t*)0x7fff001fef7f = t581;
    *(uint8_t*)0x7fff001fef7e = t582;
    *(uint8_t*)0x7fff001fef7d = t583;
    *(uint8_t*)0x7fff001fef7c = t584;
    *(uint8_t*)0x7fff001fef7b = t585;
    *(uint8_t*)0x7fff001fef7a = t586;
    *(uint8_t*)0x7fff001fef79 = t587;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t588;
    *(uint8_t*)0x7fff001fefbe = t589;
    *(uint8_t*)0x7fff001fefbd = t590;
    *(uint8_t*)0x7fff001fefbc = t591;
    *(uint8_t*)0x7fff001fefbb = t592;
    *(uint8_t*)0x7fff001fefba = t593;
    *(uint8_t*)0x7fff001fefb9 = t594;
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

    // 0x1804062b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811899c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811899d9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180acff24: push rbp
    *(uint8_t*)0x7fff001fee37 = t588;
    *(uint8_t*)0x7fff001fee36 = t589;
    *(uint8_t*)0x7fff001fee35 = t590;
    *(uint8_t*)0x7fff001fee34 = t591;
    *(uint8_t*)0x7fff001fee33 = t592;
    *(uint8_t*)0x7fff001fee32 = t593;
    *(uint8_t*)0x7fff001fee31 = t594;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180acff37: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t595;
    *(uint8_t*)0x7fff001feda6 = t596;
    *(uint8_t*)0x7fff001feda5 = t597;
    *(uint8_t*)0x7fff001feda4 = t598;
    *(uint8_t*)0x7fff001feda3 = t599;
    *(uint8_t*)0x7fff001feda2 = t600;
    *(uint8_t*)0x7fff001feda1 = t601;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180acff4e: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180acff71: cmp rcx, rax
    *(bytes<0>*)<sym> = t602;

    // 0x180acff74: adc edi, -1
    *(bytes<0>*)<sym> = t603;

    // 0x180acff8d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180ad008c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t604;
    *(uint8_t*)0x7fff001fee06 = t605;
    *(uint8_t*)0x7fff001fee05 = t606;
    *(uint8_t*)0x7fff001fee04 = t607;
    *(uint8_t*)0x7fff001fee03 = t608;
    *(uint8_t*)0x7fff001fee02 = t609;
    *(uint8_t*)0x7fff001fee01 = t610;
    *(uint64_t*)0x7fff001fee00 = v2871;

    // 0x180ad00b2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3264;

    // 0x180ad00bd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3277;

    // 0x180ad00ce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xccf1ea124ea3febb;

    // 0x180ad00df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xccf1ea124ea3febc;

    // 0x180ad00f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe4cf89c2c5e0463e;

    // 0x180ad0108: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe4cf89c2c5e0463d;

    // 0x180ad0111: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3362;

    // 0x180ad01f6: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t611;
    *(uint8_t*)0x7fff001fee16 = t612;
    *(uint8_t*)0x7fff001fee15 = t613;
    *(uint8_t*)0x7fff001fee14 = t614;
    *(uint8_t*)0x7fff001fee13 = t615;
    *(uint8_t*)0x7fff001fee12 = t616;
    *(uint8_t*)0x7fff001fee11 = t617;
    *(uint64_t*)0x7fff001fee10 = v3614;

    // 0x180ad023d: cmp r15, rcx
    *(bytes<0>*)<sym> = t618;

    // 0x180ad0248: and ecx, r11d
    *(bytes<0>*)<sym> = t619;

    // 0x180ad0272: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t620;
    *(uint8_t*)0x7fff001fed2e = t621;
    *(uint8_t*)0x7fff001fed2d = t622;
    *(uint8_t*)0x7fff001fed2c = t623;
    *(uint8_t*)0x7fff001fed2b = t624;
    *(uint8_t*)0x7fff001fed2a = t625;
    *(uint8_t*)0x7fff001fed29 = t626;
    *(uint64_t*)0x7fff001fed28 = v3725;

    // 0x180ad0282: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t627;
    *(uint8_t*)0x7fff001fed16 = t628;
    *(uint8_t*)0x7fff001fed15 = t629;
    *(uint8_t*)0x7fff001fed14 = t630;
    *(uint8_t*)0x7fff001fed13 = t631;
    *(uint8_t*)0x7fff001fed12 = t632;
    *(uint8_t*)0x7fff001fed11 = t633;
    *(uint64_t*)0x7fff001fed10 = v3770;

    // 0x180ad028c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3789;

    // 0x180ad029c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x988a24ee2408111e;

    // 0x180ad02aa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t634;
    *(uint8_t*)0x7fff001fed36 = t635;
    *(uint8_t*)0x7fff001fed35 = t636;
    *(uint8_t*)0x7fff001fed34 = t637;
    *(uint8_t*)0x7fff001fed33 = t638;
    *(uint8_t*)0x7fff001fed32 = t639;
    *(uint8_t*)0x7fff001fed31 = t640;
    *(uint64_t*)0x7fff001fed30 = v3827;

    // 0x180ad0330: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3955;

    // 0x180ad033e: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t641;
    *(uint8_t*)0x7fff001fed26 = t642;
    *(uint8_t*)0x7fff001fed25 = t643;
    *(uint8_t*)0x7fff001fed24 = t644;
    *(uint8_t*)0x7fff001fed23 = t645;
    *(uint8_t*)0x7fff001fed22 = t646;
    *(uint8_t*)0x7fff001fed21 = t647;
    *(uint64_t*)0x7fff001fed20 = v3985;

    // 0x180ad034e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4005;

    // 0x180ad037b: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4056;

    // 0x180ad0385: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4069;

    // 0x180ad0431: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4256;

    // 0x180ad0452: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4296;

    // 0x180ad0459: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3825;

    // 0x180ad0464: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4327;

    // 0x180ad046c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4342;

    // 0x180ad0470: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3296;

    // 0x180ad0495: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4402;

    // 0x180ad04b3: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4107;

    // 0x180ad04eb: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4510;

    // 0x180ad04ff: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4534;

    // 0x180ad0532: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4603;

    // 0x180ad0545: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4419;

    // 0x180ad0631: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4886;

    // 0x180ad0653: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4918;

    // 0x180ad065b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t648;
    *(uint8_t*)0x7fff001fed8e = t649;
    *(uint8_t*)0x7fff001fed8d = t650;
    *(uint8_t*)0x7fff001fed8c = t651;
    *(uint8_t*)0x7fff001fed8b = t652;
    *(uint8_t*)0x7fff001fed8a = t653;
    *(uint8_t*)0x7fff001fed89 = t654;
    *(uint64_t*)0x7fff001fed88 = v4931;

    // 0x180ad0666: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t655;
    *(uint8_t*)0x7fff001fedde = t656;
    *(uint8_t*)0x7fff001feddd = t657;
    *(uint8_t*)0x7fff001feddc = t658;
    *(uint8_t*)0x7fff001feddb = t659;
    *(uint8_t*)0x7fff001fedda = t660;
    *(uint8_t*)0x7fff001fedd9 = t661;
    *(uint64_t*)0x7fff001fedd8 = v4944;

    // 0x180ad0671: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t662;
    *(uint8_t*)0x7fff001fed7e = t663;
    *(uint8_t*)0x7fff001fed7d = t664;
    *(uint8_t*)0x7fff001fed7c = t665;
    *(uint8_t*)0x7fff001fed7b = t666;
    *(uint8_t*)0x7fff001fed7a = t667;
    *(uint8_t*)0x7fff001fed79 = t668;
    *(uint64_t*)0x7fff001fed78 = v4957;

    // 0x180ad067f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t669;
    *(uint8_t*)0x7fff001fed66 = t670;
    *(uint8_t*)0x7fff001fed65 = t671;
    *(uint8_t*)0x7fff001fed64 = t672;
    *(uint8_t*)0x7fff001fed63 = t673;
    *(uint8_t*)0x7fff001fed62 = t674;
    *(uint8_t*)0x7fff001fed61 = t675;
    *(uint64_t*)0x7fff001fed60 = v4970;

    // 0x180ad068d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t676;
    *(uint8_t*)0x7fff001fee0e = t677;
    *(uint8_t*)0x7fff001fee0d = t678;
    *(uint8_t*)0x7fff001fee0c = t679;
    *(uint8_t*)0x7fff001fee0b = t680;
    *(uint8_t*)0x7fff001fee0a = t681;
    *(uint8_t*)0x7fff001fee09 = t682;
    *(uint64_t*)0x7fff001fee08 = v4983;

    // 0x180ad0698: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t683;
    *(uint8_t*)0x7fff001fed5e = t684;
    *(uint8_t*)0x7fff001fed5d = t685;
    *(uint8_t*)0x7fff001fed5c = t686;
    *(uint8_t*)0x7fff001fed5b = t687;
    *(uint8_t*)0x7fff001fed5a = t688;
    *(uint8_t*)0x7fff001fed59 = t689;
    *(uint64_t*)0x7fff001fed58 = v4996;

    // 0x180ad06a7: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5011;

    // 0x180ad06c0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5028;

    // 0x180ad06cf: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x180ad0704: mov qword ptr [r14 + r11], rcx
    *(uint8_t*)0x7fff001fed07 = 0x7a;
    *(uint8_t*)0x7fff001fed06 = 0xbf;
    *(uint8_t*)0x7fff001fed05 = 0xc2;
    *(uint8_t*)0x7fff001fed04 = 0x4f;
    *(uint8_t*)0x7fff001fed03 = 0x83;
    *(uint8_t*)0x7fff001fed02 = 0xda;
    *(uint8_t*)0x7fff001fed01 = 0x65;
    *(uint64_t*)0x7fff001fed00 = v5106;

    // 0x180ad0721: cmp r13, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x180ad0792: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v5207;

    // 0x180ad0799: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t691;
    *(uint8_t*)0x7fff001fee16 = t692;
    *(uint8_t*)0x7fff001fee15 = t693;
    *(uint8_t*)0x7fff001fee14 = t694;
    *(uint8_t*)0x7fff001fee13 = t695;
    *(uint8_t*)0x7fff001fee12 = t696;
    *(uint8_t*)0x7fff001fee11 = t697;
    *(uint64_t*)0x7fff001fee10 = v5315;

    // 0x180ad07c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad07cb: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5373;

    // 0x180ad07fa: mov esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t698;

    // 0x180ad0819: cmp rsi, rax
    *(bytes<0>*)<sym> = t699;

    // 0x180ad0820: cmp rsi, r10
    *(bytes<0>*)<sym> = t700;

    // 0x180ad0823: sbb edi, 0
    *(bytes<0>*)<sym> = t701;

    // 0x180ad0866: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5590;

    // 0x180ad087e: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5620;

    // 0x180ad08b1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t702;
    *(uint8_t*)0x7fff001fedd6 = t703;
    *(uint8_t*)0x7fff001fedd5 = t704;
    *(uint8_t*)0x7fff001fedd4 = t705;
    *(uint8_t*)0x7fff001fedd3 = t706;
    *(uint8_t*)0x7fff001fedd2 = t707;
    *(uint8_t*)0x7fff001fedd1 = t708;
    *(uint64_t*)0x7fff001fedd0 = v5721;

    // 0x180ad0948: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5933;

    // 0x180ad0a8c: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v6368;

    // 0x180ad0a93: mov qword ptr [rdx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t716;
    *(uint8_t*)0x7fff001fee7e = t717;
    *(uint8_t*)0x7fff001fee7d = t718;
    *(uint8_t*)0x7fff001fee7c = t719;
    *(uint8_t*)0x7fff001fee7b = t720;
    *(uint8_t*)0x7fff001fee7a = t721;
    *(uint8_t*)0x7fff001fee79 = t722;
    *(uint64_t*)0x7fff001fee78 = v6381;

    // 0x180ad0a97: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t723;
    *(uint8_t*)0x7fff001feebe = t724;
    *(uint8_t*)0x7fff001feebd = t725;
    *(uint8_t*)0x7fff001feebc = t726;
    *(uint8_t*)0x7fff001feebb = t727;
    *(uint8_t*)0x7fff001feeba = t728;
    *(uint8_t*)0x7fff001feeb9 = t729;
    *(uint64_t*)0x7fff001feeb8 = v5808;

    // 0x180ad0a9b: mov qword ptr [rdx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t730;
    *(uint8_t*)0x7fff001feec6 = t731;
    *(uint8_t*)0x7fff001feec5 = t732;
    *(uint8_t*)0x7fff001feec4 = t733;
    *(uint8_t*)0x7fff001feec3 = t734;
    *(uint8_t*)0x7fff001feec2 = t735;
    *(uint8_t*)0x7fff001feec1 = t736;
    *(uint64_t*)0x7fff001feec0 = v5921;

    // 0x180ad0aa2: mov qword ptr [rdx + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t737;
    *(uint8_t*)0x7fff001feefe = t738;
    *(uint8_t*)0x7fff001feefd = t739;
    *(uint8_t*)0x7fff001feefc = t740;
    *(uint8_t*)0x7fff001feefb = t741;
    *(uint8_t*)0x7fff001feefa = t742;
    *(uint8_t*)0x7fff001feef9 = t743;
    *(uint64_t*)0x7fff001feef8 = v6084;

    // 0x180ad0aa9: mov qword ptr [rdx + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t744;
    *(uint8_t*)0x7fff001fef0e = t745;
    *(uint8_t*)0x7fff001fef0d = t746;
    *(uint8_t*)0x7fff001fef0c = t747;
    *(uint8_t*)0x7fff001fef0b = t748;
    *(uint8_t*)0x7fff001fef0a = t749;
    *(uint8_t*)0x7fff001fef09 = t750;
    *(uint64_t*)0x7fff001fef08 = v6167;

    // 0x180ad0ab0: mov qword ptr [rdx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t751;
    *(uint8_t*)0x7fff001fef36 = t752;
    *(uint8_t*)0x7fff001fef35 = t753;
    *(uint8_t*)0x7fff001fef34 = t754;
    *(uint8_t*)0x7fff001fef33 = t755;
    *(uint8_t*)0x7fff001fef32 = t756;
    *(uint8_t*)0x7fff001fef31 = t757;
    *(uint64_t*)0x7fff001fef30 = v6241;

    // 0x180ad0ab7: mov qword ptr [rdx + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v6311;

    // 0x180ad0ae3: mov qword ptr [r11 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t758;
    *(uint8_t*)0x7fff001fef7e = t759;
    *(uint8_t*)0x7fff001fef7d = t760;
    *(uint8_t*)0x7fff001fef7c = t761;
    *(uint8_t*)0x7fff001fef7b = t762;
    *(uint8_t*)0x7fff001fef7a = t763;
    *(uint8_t*)0x7fff001fef79 = t764;
    *(uint64_t*)0x7fff001fef78 = v6501;

    // 0x180ad0b5c: mov qword ptr [r11 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t765;
    *(uint8_t*)0x7fff001fefbe = t766;
    *(uint8_t*)0x7fff001fefbd = t767;
    *(uint8_t*)0x7fff001fefbc = t768;
    *(uint8_t*)0x7fff001fefbb = t769;
    *(uint8_t*)0x7fff001fefba = t770;
    *(uint8_t*)0x7fff001fefb9 = t771;
    *(uint64_t*)0x7fff001fefb8 = v6612;

    // 0x180ad0bc3: mov qword ptr [r11 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t772;
    *(uint8_t*)0x7fff001fefde = t773;
    *(uint8_t*)0x7fff001fefdd = t774;
    *(uint8_t*)0x7fff001fefdc = t775;
    *(uint8_t*)0x7fff001fefdb = t776;
    *(uint8_t*)0x7fff001fefda = t777;
    *(uint8_t*)0x7fff001fefd9 = t778;
    *(uint64_t*)0x7fff001fefd8 = v6713;

    // 0x18134ccb1: push rbp
    *(uint8_t*)0x7fff001fee37 = t779;
    *(uint8_t*)0x7fff001fee36 = t780;
    *(uint8_t*)0x7fff001fee35 = t781;
    *(uint8_t*)0x7fff001fee34 = t782;
    *(uint8_t*)0x7fff001fee33 = t783;
    *(uint8_t*)0x7fff001fee32 = t784;
    *(uint8_t*)0x7fff001fee31 = t785;
    *(uint64_t*)0x7fff001fee30 = v6890;

    // 0x18134ccc4: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v6917;

    // 0x18134cce4: cmp r9, rax
    *(bytes<0>*)<sym> = t786;

    // 0x18134cced: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6951;

    // 0x18134cd26: cmp r9, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x18134cd39: cmp r9, rcx
    *(bytes<0>*)<sym> = t788;

    // 0x18134cd3f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7038;

    // 0x18134cdb5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t789;
    *(uint8_t*)0x7fff001fede6 = t790;
    *(uint8_t*)0x7fff001fede5 = t791;
    *(uint8_t*)0x7fff001fede4 = t792;
    *(uint8_t*)0x7fff001fede3 = t793;
    *(uint8_t*)0x7fff001fede2 = t794;
    *(uint8_t*)0x7fff001fede1 = t795;
    *(uint64_t*)0x7fff001fede0 = v7053;

    // 0x18134cddb: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t796;
    *(uint8_t*)0x7fff001fee16 = t797;
    *(uint8_t*)0x7fff001fee15 = t798;
    *(uint8_t*)0x7fff001fee14 = t799;
    *(uint8_t*)0x7fff001fee13 = t800;
    *(uint8_t*)0x7fff001fee12 = t801;
    *(uint8_t*)0x7fff001fee11 = t802;
    *(uint64_t*)0x7fff001fee10 = v7138;

    // 0x18134ce30: cmp r14, rcx
    *(bytes<0>*)<sym> = t803;

    // 0x18134ce3b: and ecx, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x18134ce77: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v6880;

    // 0x18134cef0: mov edx, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x18134cef6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t806;
    *(uint8_t*)0x7fff001fee2f = t806;

    // 0x18134cf3f: cmp r15, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x18134cf4c: movzx ecx, bl
    *(bytes<0>*)<sym> = t808;
    *(bytes<0>*)<sym> = t809;

    // 0x18134cf4f: and r11d, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x18134cf55: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t811;
    *(uint8_t*)0x7fff001fee06 = t812;
    *(uint8_t*)0x7fff001fee05 = t813;
    *(uint8_t*)0x7fff001fee04 = t814;
    *(uint8_t*)0x7fff001fee03 = t815;
    *(uint8_t*)0x7fff001fee02 = t816;
    *(uint8_t*)0x7fff001fee01 = t817;
    *(uint64_t*)0x7fff001fee00 = v7663;

    // 0x18134cf80: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t818;
    *(uint8_t*)0x7fff001fedc6 = t819;
    *(uint8_t*)0x7fff001fedc5 = t820;
    *(uint8_t*)0x7fff001fedc4 = t821;
    *(uint8_t*)0x7fff001fedc3 = t822;
    *(uint8_t*)0x7fff001fedc2 = t823;
    *(uint8_t*)0x7fff001fedc1 = t824;
    *(uint64_t*)0x7fff001fedc0 = v7354;

    // 0x18134cf90: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t825;
    *(uint8_t*)0x7fff001fed26 = t826;
    *(uint8_t*)0x7fff001fed25 = t827;
    *(uint8_t*)0x7fff001fed24 = t828;
    *(uint8_t*)0x7fff001fed23 = t829;
    *(uint8_t*)0x7fff001fed22 = t830;
    *(uint8_t*)0x7fff001fed21 = t831;
    *(uint64_t*)0x7fff001fed20 = v7729;

    // 0x18134cf9a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t832;
    *(uint8_t*)0x7fff001fedf6 = t833;
    *(uint8_t*)0x7fff001fedf5 = t834;
    *(uint8_t*)0x7fff001fedf4 = t835;
    *(uint8_t*)0x7fff001fedf3 = t836;
    *(uint8_t*)0x7fff001fedf2 = t837;
    *(uint8_t*)0x7fff001fedf1 = t838;
    *(uint64_t*)0x7fff001fedf0 = v7748;

    // 0x18134cfaa: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t839;
    *(uint8_t*)0x7fff001fedce = t840;
    *(uint8_t*)0x7fff001fedcd = t841;
    *(uint8_t*)0x7fff001fedcc = t842;
    *(uint8_t*)0x7fff001fedcb = t843;
    *(uint8_t*)0x7fff001fedca = t844;
    *(uint8_t*)0x7fff001fedc9 = t845;
    *(uint64_t*)0x7fff001fedc8 = v7765;

    // 0x18134cfb5: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t846;
    *(uint8_t*)0x7fff001fed5e = t847;
    *(uint8_t*)0x7fff001fed5d = t848;
    *(uint8_t*)0x7fff001fed5c = t849;
    *(uint8_t*)0x7fff001fed5b = t850;
    *(uint8_t*)0x7fff001fed5a = t851;
    *(uint8_t*)0x7fff001fed59 = t852;
    *(uint64_t*)0x7fff001fed58 = v7778;

    // 0x18134cfc3: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t853;
    *(uint8_t*)0x7fff001fed56 = t854;
    *(uint8_t*)0x7fff001fed55 = t855;
    *(uint8_t*)0x7fff001fed54 = t856;
    *(uint8_t*)0x7fff001fed53 = t857;
    *(uint8_t*)0x7fff001fed52 = t858;
    *(uint8_t*)0x7fff001fed51 = t859;
    *(uint64_t*)0x7fff001fed50 = v7791;

    // 0x18134cfd1: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t860;
    *(uint8_t*)0x7fff001fed36 = t861;
    *(uint8_t*)0x7fff001fed35 = t862;
    *(uint8_t*)0x7fff001fed34 = t863;
    *(uint8_t*)0x7fff001fed33 = t864;
    *(uint8_t*)0x7fff001fed32 = t865;
    *(uint8_t*)0x7fff001fed31 = t866;
    *(uint64_t*)0x7fff001fed30 = v7804;

    // 0x18134cfdf: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v7817;

    // 0x18134cfed: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7830;

    // 0x18134cfff: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7845;

    // 0x18134d012: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7864;

    // 0x18134d045: movzx r9d, r9b
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x18134d049: and r9d, 1
    *(bytes<0>*)<sym> = t869;

    // 0x18134d050: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t870;
    *(uint8_t*)0x7fff001fed46 = t871;
    *(uint8_t*)0x7fff001fed45 = t872;
    *(uint8_t*)0x7fff001fed44 = t873;
    *(uint8_t*)0x7fff001fed43 = t874;
    *(uint8_t*)0x7fff001fed42 = t875;
    *(uint8_t*)0x7fff001fed41 = t876;
    *(uint64_t*)0x7fff001fed40 = v7937;

    // 0x18134d05a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t877;
    *(uint8_t*)0x7fff001fed7e = t878;
    *(uint8_t*)0x7fff001fed7d = t879;
    *(uint8_t*)0x7fff001fed7c = t880;
    *(uint8_t*)0x7fff001fed7b = t881;
    *(uint8_t*)0x7fff001fed7a = t882;
    *(uint8_t*)0x7fff001fed79 = t883;
    *(uint64_t*)0x7fff001fed78 = v7763;

    // 0x18134d065: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t884;
    *(uint8_t*)0x7fff001fedee = t885;
    *(uint8_t*)0x7fff001feded = t886;
    *(uint8_t*)0x7fff001fedec = t887;
    *(uint8_t*)0x7fff001fedeb = t888;
    *(uint8_t*)0x7fff001fedea = t889;
    *(uint8_t*)0x7fff001fede9 = t890;
    *(uint64_t*)0x7fff001fede8 = v7968;

    // 0x18134d08c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t891;
    *(uint8_t*)0x7fff001fed6e = t892;
    *(uint8_t*)0x7fff001fed6d = t893;
    *(uint8_t*)0x7fff001fed6c = t894;
    *(uint8_t*)0x7fff001fed6b = t895;
    *(uint8_t*)0x7fff001fed6a = t896;
    *(uint8_t*)0x7fff001fed69 = t897;
    *(uint64_t*)0x7fff001fed68 = v7995;

    // 0x18134d096: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t898;
    *(uint8_t*)0x7fff001fee0e = t899;
    *(uint8_t*)0x7fff001fee0d = t900;
    *(uint8_t*)0x7fff001fee0c = t901;
    *(uint8_t*)0x7fff001fee0b = t902;
    *(uint8_t*)0x7fff001fee0a = t903;
    *(uint8_t*)0x7fff001fee09 = t904;
    *(uint64_t*)0x7fff001fee08 = v8010;

    // 0x18134d09d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t905;
    *(uint8_t*)0x7fff001fed76 = t906;
    *(uint8_t*)0x7fff001fed75 = t907;
    *(uint8_t*)0x7fff001fed74 = t908;
    *(uint8_t*)0x7fff001fed73 = t909;
    *(uint8_t*)0x7fff001fed72 = t910;
    *(uint8_t*)0x7fff001fed71 = t911;
    *(uint64_t*)0x7fff001fed70 = v8029;

    // 0x18134d0b5: cmp r11, r9
    *(bytes<0>*)<sym> = t912;

    // 0x18134d0b8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t913;
    *(uint8_t*)0x7fff001fee2d = t913;

    // 0x18134d0c9: cmp r11, r10
    *(bytes<0>*)<sym> = t914;

    // 0x18134d155: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t915;
    *(uint8_t*)0x7fff001fede6 = t916;
    *(uint8_t*)0x7fff001fede5 = t917;
    *(uint8_t*)0x7fff001fede4 = t918;
    *(uint8_t*)0x7fff001fede3 = t919;
    *(uint8_t*)0x7fff001fede2 = t920;
    *(uint8_t*)0x7fff001fede1 = t921;
    *(uint64_t*)0x7fff001fede0 = v8242;

    // 0x18134d188: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t922;
    *(uint8_t*)0x7fff001fed66 = t923;
    *(uint8_t*)0x7fff001fed65 = t924;
    *(uint8_t*)0x7fff001fed64 = t925;
    *(uint8_t*)0x7fff001fed63 = t926;
    *(uint8_t*)0x7fff001fed62 = t927;
    *(uint8_t*)0x7fff001fed61 = t928;
    *(uint64_t*)0x7fff001fed60 = v8309;

    // 0x18134d1a4: and edx, r12d
    *(bytes<0>*)<sym> = t929;

    // 0x18134d1a7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t930;
    *(uint8_t*)0x7fff001fedde = t931;
    *(uint8_t*)0x7fff001feddd = t932;
    *(uint8_t*)0x7fff001feddc = t933;
    *(uint8_t*)0x7fff001feddb = t934;
    *(uint8_t*)0x7fff001fedda = t935;
    *(uint8_t*)0x7fff001fedd9 = t936;
    *(uint64_t*)0x7fff001fedd8 = v8346;

    // 0x18134d2bd: mov ebx, r9d
    *(bytes<0>*)<sym> = t937;

    // 0x18134d2c3: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t938;
    *(uint8_t*)0x7fff001fed8e = t939;
    *(uint8_t*)0x7fff001fed8d = t940;
    *(uint8_t*)0x7fff001fed8c = t941;
    *(uint8_t*)0x7fff001fed8b = t942;
    *(uint8_t*)0x7fff001fed8a = t943;
    *(uint8_t*)0x7fff001fed89 = t944;
    *(uint64_t*)0x7fff001fed88 = v8135;

    // 0x18134d2da: movzx r8d, bl
    *(bytes<0>*)<sym> = t945;
    *(bytes<0>*)<sym> = t946;

    // 0x18134d2de: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t947;
    *(uint8_t*)0x7fff001fed86 = t948;
    *(uint8_t*)0x7fff001fed85 = t949;
    *(uint8_t*)0x7fff001fed84 = t950;
    *(uint8_t*)0x7fff001fed83 = t951;
    *(uint8_t*)0x7fff001fed82 = t952;
    *(uint8_t*)0x7fff001fed81 = t953;
    *(uint64_t*)0x7fff001fed80 = v8712;

    // 0x18134d2f3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t954;
    *(uint8_t*)0x7fff001fee2e = t954;

    // 0x18134d319: and r13d, r9d
    *(bytes<0>*)<sym> = t955;

    // 0x18134d32c: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t956;
    *(uint8_t*)0x7fff001fedfe = t957;
    *(uint8_t*)0x7fff001fedfd = t958;
    *(uint8_t*)0x7fff001fedfc = t959;
    *(uint8_t*)0x7fff001fedfb = t960;
    *(uint8_t*)0x7fff001fedfa = t961;
    *(uint8_t*)0x7fff001fedf9 = t962;
    *(uint64_t*)0x7fff001fedf8 = v8725;

    // 0x18134d3e9: mov ebx, r14d
    *(bytes<0>*)<sym> = t963;

    // 0x18134d407: movzx r8d, bl
    *(bytes<0>*)<sym> = t964;
    *(bytes<0>*)<sym> = t965;

    // 0x18134d40b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t966;
    *(uint8_t*)0x7fff001fee16 = t967;
    *(uint8_t*)0x7fff001fee15 = t968;
    *(uint8_t*)0x7fff001fee14 = t969;
    *(uint8_t*)0x7fff001fee13 = t970;
    *(uint8_t*)0x7fff001fee12 = t971;
    *(uint8_t*)0x7fff001fee11 = t972;
    *(uint64_t*)0x7fff001fee10 = v9075;

    // 0x18134d458: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4d532d8c53312c37;

    // 0x18134d469: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9185;

    // 0x18134d473: add qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t973;
    *(uint8_t*)0x7fff001fee0e = t974;
    *(uint8_t*)0x7fff001fee0d = t975;
    *(uint8_t*)0x7fff001fee0c = t976;
    *(uint8_t*)0x7fff001fee0b = t977;
    *(uint8_t*)0x7fff001fee0a = t978;
    *(uint8_t*)0x7fff001fee09 = t979;
    *(uint64_t*)0x7fff001fee08 = t403;

    // 0x18134d4c6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t980;
    *(uint8_t*)0x7fff001fed9e = t981;
    *(uint8_t*)0x7fff001fed9d = t982;
    *(uint8_t*)0x7fff001fed9c = t983;
    *(uint8_t*)0x7fff001fed9b = t984;
    *(uint8_t*)0x7fff001fed9a = t985;
    *(uint8_t*)0x7fff001fed99 = t986;
    *(uint64_t*)0x7fff001fed98 = v9306;

    // 0x18134d4da: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t987;
    *(uint8_t*)0x7fff001fed96 = t988;
    *(uint8_t*)0x7fff001fed95 = t989;
    *(uint8_t*)0x7fff001fed94 = t990;
    *(uint8_t*)0x7fff001fed93 = t991;
    *(uint8_t*)0x7fff001fed92 = t992;
    *(uint8_t*)0x7fff001fed91 = t993;
    *(uint64_t*)0x7fff001fed90 = v9323;

    // 0x18134d4f1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t994;
    *(uint8_t*)0x7fff001feda6 = t995;
    *(uint8_t*)0x7fff001feda5 = t996;
    *(uint8_t*)0x7fff001feda4 = t997;
    *(uint8_t*)0x7fff001feda3 = t998;
    *(uint8_t*)0x7fff001feda2 = t999;
    *(uint8_t*)0x7fff001feda1 = t1000;
    *(uint64_t*)0x7fff001feda0 = v9352;

    // 0x18134d4fb: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1001;
    *(uint8_t*)0x7fff001fedf6 = t1002;
    *(uint8_t*)0x7fff001fedf5 = t1003;
    *(uint8_t*)0x7fff001fedf4 = t1004;
    *(uint8_t*)0x7fff001fedf3 = t1005;
    *(uint8_t*)0x7fff001fedf2 = t1006;
    *(uint8_t*)0x7fff001fedf1 = t1007;
    *(uint64_t*)0x7fff001fedf0 = v9371;

    // 0x18134d52c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9259;

    // 0x18134d537: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t1008;
    *(uint8_t*)0x7fff001fedae = t1009;
    *(uint8_t*)0x7fff001fedad = t1010;
    *(uint8_t*)0x7fff001fedac = t1011;
    *(uint8_t*)0x7fff001fedab = t1012;
    *(uint8_t*)0x7fff001fedaa = t1013;
    *(uint8_t*)0x7fff001feda9 = t1014;
    *(uint64_t*)0x7fff001feda8 = v9467;

    // 0x18134d5a6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t1015;
    *(uint8_t*)0x7fff001fedee = t1016;
    *(uint8_t*)0x7fff001feded = t1017;
    *(uint8_t*)0x7fff001fedec = t1018;
    *(uint8_t*)0x7fff001fedeb = t1019;
    *(uint8_t*)0x7fff001fedea = t1020;
    *(uint8_t*)0x7fff001fede9 = t1021;
    *(uint64_t*)0x7fff001fede8 = v9559;

    // 0x18134d5c5: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t1022;
    *(uint8_t*)0x7fff001fedfe = t1023;
    *(uint8_t*)0x7fff001fedfd = t1024;
    *(uint8_t*)0x7fff001fedfc = t1025;
    *(uint8_t*)0x7fff001fedfb = t1026;
    *(uint8_t*)0x7fff001fedfa = t1027;
    *(uint8_t*)0x7fff001fedf9 = t1028;
    *(uint64_t*)0x7fff001fedf8 = v9594;

    // 0x18134d5dd: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t1029;
    *(uint8_t*)0x7fff001fedb6 = t1030;
    *(uint8_t*)0x7fff001fedb5 = t1031;
    *(uint8_t*)0x7fff001fedb4 = t1032;
    *(uint8_t*)0x7fff001fedb3 = t1033;
    *(uint8_t*)0x7fff001fedb2 = t1034;
    *(uint8_t*)0x7fff001fedb1 = t1035;
    *(uint64_t*)0x7fff001fedb0 = v9627;

    // 0x18134d623: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t1008;
    *(uint8_t*)0x7fff001fee46 = t1009;
    *(uint8_t*)0x7fff001fee45 = t1010;
    *(uint8_t*)0x7fff001fee44 = t1011;
    *(uint8_t*)0x7fff001fee43 = t1012;
    *(uint8_t*)0x7fff001fee42 = t1013;
    *(uint8_t*)0x7fff001fee41 = t1014;
    *(uint64_t*)0x7fff001fee40 = v9467;

    // 0x18134d626: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1036;
    *(uint8_t*)0x7fff001fee7e = t1037;
    *(uint8_t*)0x7fff001fee7d = t1038;
    *(uint8_t*)0x7fff001fee7c = t1039;
    *(uint8_t*)0x7fff001fee7b = t1040;
    *(uint8_t*)0x7fff001fee7a = t1041;
    *(uint8_t*)0x7fff001fee79 = t1042;
    *(uint64_t*)0x7fff001fee78 = v9721;

    // 0x18134d66b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t1043;
    *(uint8_t*)0x7fff001fedce = t1044;
    *(uint8_t*)0x7fff001fedcd = t1045;
    *(uint8_t*)0x7fff001fedcc = t1046;
    *(uint8_t*)0x7fff001fedcb = t1047;
    *(uint8_t*)0x7fff001fedca = t1048;
    *(uint8_t*)0x7fff001fedc9 = t1049;
    *(uint64_t*)0x7fff001fedc8 = v9810;

    // 0x18134d6e0: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t1050;
    *(uint8_t*)0x7fff001feebe = t1051;
    *(uint8_t*)0x7fff001feebd = t1052;
    *(uint8_t*)0x7fff001feebc = t1053;
    *(uint8_t*)0x7fff001feebb = t1054;
    *(uint8_t*)0x7fff001feeba = t1055;
    *(uint8_t*)0x7fff001feeb9 = t1056;
    *(uint64_t*)0x7fff001feeb8 = v9957;

    // 0x18134d750: mov qword ptr [rdx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t1057;
    *(uint8_t*)0x7fff001feec6 = t1058;
    *(uint8_t*)0x7fff001feec5 = t1059;
    *(uint8_t*)0x7fff001feec4 = t1060;
    *(uint8_t*)0x7fff001feec3 = t1061;
    *(uint8_t*)0x7fff001feec2 = t1062;
    *(uint8_t*)0x7fff001feec1 = t1063;
    *(uint64_t*)0x7fff001feec0 = v10147;

    // 0x18134d7c6: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t1064;
    *(uint8_t*)0x7fff001fef0e = t1065;
    *(uint8_t*)0x7fff001fef0d = t1066;
    *(uint8_t*)0x7fff001fef0c = t1067;
    *(uint8_t*)0x7fff001fef0b = t1068;
    *(uint8_t*)0x7fff001fef0a = t1069;
    *(uint8_t*)0x7fff001fef09 = t1070;
    *(uint64_t*)0x7fff001fef08 = v10273;

    // 0x18134d804: movzx ecx, cl
    *(bytes<0>*)<sym> = t1071;
    *(bytes<0>*)<sym> = t1072;

    // 0x18134d811: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1073;
    *(uint8_t*)0x7fff001fef3e = t1074;
    *(uint8_t*)0x7fff001fef3d = t1075;
    *(uint8_t*)0x7fff001fef3c = t1076;
    *(uint8_t*)0x7fff001fef3b = t1077;
    *(uint8_t*)0x7fff001fef3a = t1078;
    *(uint8_t*)0x7fff001fef39 = t1079;
    *(uint64_t*)0x7fff001fef38 = v10377;

    // 0x18134d85e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1080;
    *(uint8_t*)0x7fff001fefde = t1081;
    *(uint8_t*)0x7fff001fefdd = t1082;
    *(uint8_t*)0x7fff001fefdc = t1083;
    *(uint8_t*)0x7fff001fefdb = t1084;
    *(uint8_t*)0x7fff001fefda = t1085;
    *(uint8_t*)0x7fff001fefd9 = t1086;
    *(uint64_t*)0x7fff001fefd8 = v10454;

    // 0x18134d871: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1087;
    *(uint8_t*)0x7fff001fefe6 = t1088;
    *(uint8_t*)0x7fff001fefe5 = t1089;
    *(uint8_t*)0x7fff001fefe4 = t1090;
    *(uint8_t*)0x7fff001fefe3 = t1091;
    *(uint8_t*)0x7fff001fefe2 = t1092;
    *(uint8_t*)0x7fff001fefe1 = t1093;
    *(uint64_t*)0x7fff001fefe0 = v10475;

    // 0x1804021bf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1804021c4;

    // 0x1804021cc: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x1804021d1;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t1094;
    *(uint8_t*)0x7fff001feff6 = t1095;
    *(uint8_t*)0x7fff001feff5 = t1096;
    *(uint8_t*)0x7fff001feff4 = t1097;
    *(uint8_t*)0x7fff001feff3 = t1098;
    *(uint8_t*)0x7fff001feff2 = t1099;
    *(uint8_t*)0x7fff001feff1 = t1100;
    *(uint64_t*)0x7fff001feff0 = v10634;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t1101;
    *(uint8_t*)0x7fff001fefee = t1102;
    *(uint8_t*)0x7fff001fefed = t1103;
    *(uint8_t*)0x7fff001fefec = t1104;
    *(uint8_t*)0x7fff001fefeb = t1105;
    *(uint8_t*)0x7fff001fefea = t1106;
    *(uint8_t*)0x7fff001fefe9 = t1107;
    *(uint64_t*)0x7fff001fefe8 = v10650;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1108;
    *(uint8_t*)0x7fff001fefe6 = t1109;
    *(uint8_t*)0x7fff001fefe5 = t1110;
    *(uint8_t*)0x7fff001fefe4 = t1111;
    *(uint8_t*)0x7fff001fefe3 = t1112;
    *(uint8_t*)0x7fff001fefe2 = t1113;
    *(uint8_t*)0x7fff001fefe1 = t1114;
    *(uint64_t*)0x7fff001fefe0 = v10608;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t1115;
    *(uint8_t*)0x7fff001fefde = t1116;
    *(uint8_t*)0x7fff001fefdd = t1117;
    *(uint8_t*)0x7fff001fefdc = t1118;
    *(uint8_t*)0x7fff001fefdb = t1119;
    *(uint8_t*)0x7fff001fefda = t1120;
    *(uint8_t*)0x7fff001fefd9 = t1121;
    *(uint64_t*)0x7fff001fefd8 = v10664;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1122;
    *(uint8_t*)0x7fff001fefd6 = t1123;
    *(uint8_t*)0x7fff001fefd5 = t1124;
    *(uint8_t*)0x7fff001fefd4 = t1125;
    *(uint8_t*)0x7fff001fefd3 = t1126;
    *(uint8_t*)0x7fff001fefd2 = t1127;
    *(uint8_t*)0x7fff001fefd1 = t1128;
    *(uint64_t*)0x7fff001fefd0 = v10642;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fdf17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x8292ba29dc4fdf19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x8292ba29dc4fdf1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x8292ba29dc4fdf1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x8292ba29dc4fdf1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x8292ba29dc4fdf21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x8292ba29dc4fdf23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x8292ba29dc4fdf25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x8292ba29dc4fdf27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x8292ba29dc4fdf29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x8292ba29dc4fdf2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x8292ba29dc4fdf2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x8292ba29dc4fdf2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x8292ba29dc4fdf31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x8292ba29dc4fdf33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x8292ba29dc4fdf35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x8292ba29dc4fdf37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x8292ba29dc4fdf39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x8292ba29dc4fdf3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x8292ba29dc4fdf3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x8292ba29dc4fdf3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x8292ba29dc4fdf41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x8292ba29dc4fdf43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x8292ba29dc4fdf45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x8292ba29dc4fdf47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x8292ba29dc4fdf49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x8292ba29dc4fdf4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x8292ba29dc4fdf4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x8292ba29dc4fdf4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x8292ba29dc4fdf51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x8292ba29dc4fdf53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x8292ba29dc4fdf55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x8292ba29dc4fdf57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x8292ba29dc4fdf59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x8292ba29dc4fdf5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x8292ba29dc4fdf5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x8292ba29dc4fdf5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x8292ba29dc4fdf61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x8292ba29dc4fdf63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x8292ba29dc4fdf65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x8292ba29dc4fdf67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;
```
