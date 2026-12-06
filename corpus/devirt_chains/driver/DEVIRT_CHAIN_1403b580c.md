# Devirtualized pseudocode — chain driver_1403b580c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b580c` |
| seed | `0x7c64921de1d41e7c` |
| insns_emulated | `4000` |
| expected_insns | `1636` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa88d56fbbea797c5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1525 |
| raw mem_writes | 6006 |
| stmts after lifting | 7531 |
| constant-only writes before fold | 6098 |
| constant-only writes after fold  | 6098 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 5484 |
| CSE duplicate RHS avoided | 47 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xa88d56fbbea785c9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa88d56fbbea797c7
```

## CSE common sub-expressions

```
    t1 = (v2958 + v2939)
    t2 = (v3135 * v3096)
    t3 = zext<?>(v3141)
    t4 = zext<?>(v3144)
    t5 = (v3170 >> 0x1f)
    t6 = concat(0x0, (((~(v3188) & ~(v3192)) == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v3196)
    t8 = (v3199 << 0x1f)
    t9 = (v3145 | v3209)
   t10 = zext<?>(v3223)
   t11 = (v3238 >> 0x3e)
   t12 = concat(0x0, extract<7:0>(v3240))
   t13 = concat(0x0, (((~(v3257) & ~(v3261)) == 1) ? 0x1 : 0x0))
   t14 = concat(extract<63:8>(v3209), ((v3270 == 1) ? 0x1 : 0x0))
   t15 = concat(0x0, ((((~(v3188) & ~(v3192)) == 1) ? 0x1 : 0x0) & ((v3270 == 1) ? 0x1 : 0x0)))
   t16 = concat(0x0, (((((~(v3188) & ~(v3192)) == 1) ? 0x1 : 0x0) & ((v3270 == 1) ? 0x1 : 0x0)) | (((~(v3257) & ~(v3261)) == 1) ? 0x1 : 0x0)))
   t17 = concat(0x0, ((((((~(v3188) & ~(v3192)) == 1) ? 0x1 : 0x0) & ((v3270 == 1) ? 0x1 : 0x0)) | (((~(v3257) & ~(v3261)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3240)))
   t18 = zext<?>(v3297)
   t19 = (v3298 << 0x3e)
   t20 = (v3216 & v3307)
   t21 = (v3309 - v3316)
   t22 = (v3318 + v3300)
   t23 = zext<?>(v3395)
   t24 = zext<?>(v3398)
   t25 = concat(0x0, (((~(v3435) & ~(v3439)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3443)
   t27 = (v3452 << 0x1f)
   t28 = (v3399 | v3462)
   t29 = zext<?>(v3491)
   t30 = concat(extract<63:8>(v3492), (((~(v3501) & ~(v3505)) == 1) ? 0x1 : 0x0))
   t31 = concat(extract<63:8>(v3444), ((v3514 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((((~(v3435) & ~(v3439)) == 1) ? 0x1 : 0x0) & ((v3514 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, (((((~(v3435) & ~(v3439)) == 1) ? 0x1 : 0x0) & ((v3514 == 1) ? 0x1 : 0x0)) | (((~(v3501) & ~(v3505)) == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, ((((((~(v3435) & ~(v3439)) == 1) ? 0x1 : 0x0) & ((v3514 == 1) ? 0x1 : 0x0)) | (((~(v3501) & ~(v3505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3240)))
   t35 = zext<?>(v3541)
   t36 = (v3542 << 0x3e)
   t37 = (v3469 & v3307)
   t38 = (v3551 - v3316)
   t39 = (v3558 + v3544)
   t40 = zext<?>(v3574)
   t41 = zext<?>(v3653)
   t42 = zext<?>(v3661)
   t43 = zext<?>(v3669)
   t44 = zext<?>(v3701)
   t45 = zext<?>(v3711)
   t46 = zext<?>(v3790)
   t47 = zext<?>(v3798)
   t48 = zext<?>(v3806)
   t49 = zext<?>(v3814)
   t50 = zext<?>(v3844)
   t51 = zext<?>(v3860)
   t52 = zext<?>(v4034)
   t53 = zext<?>(v4058)
   t54 = zext<?>(v4066)
   t55 = zext<?>(v4074)
   t56 = zext<?>(v4082)
   t57 = zext<?>(v4101)
   t58 = concat(extract<63:8>(v3861), 0x0)
   t59 = concat(extract<63:8>(v4102), extract<7:0>(v4101))
   t60 = zext<?>(v4280)
   t61 = zext<?>(v4283)
   t62 = zext<?>(v4291)
   t63 = zext<?>(v4299)
   t64 = (v4353 * v3096)
   t65 = (v4361 ^ v4359)
   t66 = (v4365 * v4359)
   t67 = (v4376 >> 0x3c)
   t68 = (v4385 >> 0x20)
   t69 = (v4387 >> (zext<64>(extract<7:0>(v4378)) & 0x3f))
   t70 = (v4394 ^ v4372)
   t71 = (v4411 * v4359)
   t72 = (v4424 ^ v4422)
   t73 = (v4426 * v4422)
   t74 = (v4437 >> 0x3c)
   t75 = (v4446 >> 0x20)
   t76 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t77 = (v4455 ^ v4433)
   t78 = (v4462 * v4422)
   t79 = (v4418 ^ v4469)
   t80 = (v4484 ^ v4482)
   t81 = (v4497 * v4482)
   t82 = (v4508 >> 0x3c)
   t83 = (v4517 >> 0x20)
   t84 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t85 = (v4533 ^ v4473)
   t86 = (v4526 ^ v4504)
   t87 = (v4555 * v4482)
   t88 = (v4562 ^ v4480)
   t89 = (v4584 ^ v4566)
   t90 = (v4586 | v4542)
   t91 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
   t92 = (v4634 ^ v4632)
   t93 = (v4636 * v4632)
   t94 = (v4647 >> 0x3c)
   t95 = (v4656 >> 0x20)
   t96 = (v4658 >> (zext<64>(extract<7:0>(v4649)) & 0x3f))
   t97 = (v4665 ^ v4643)
   t98 = (v4681 * v4632)
   t99 = (v4688 ^ v4480)
  t100 = (v4699 ^ v4692)
  t101 = concat(0x0, ((v4706 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4723)
  t103 = (v4403 * v4724)
  t104 = (v4731 + v4608)
  t105 = (v4803 * v4735)
  t106 = (v4608 + v4811)
  t107 = (v4933 + v4731)
  t108 = (v4994 * v2979)
  t109 = (v5000 & v4981)
  t110 = (v4979 + v4996)
  t111 = (v5020 & v4981)
  t112 = (v5038 >> 0x25)
  t113 = zext<?>(v5047)
  t114 = concat(0x0, (((~(v5065) & ~(v5069)) == 1) ? 0x1 : 0x0))
  t115 = (v5073 + 0x10)
  t116 = (v5075 & v4981)
  t117 = zext<?>(v5098)
  t118 = (v5099 << 0x25)
  t119 = (v5107 | v5083)
  t120 = (v4872 - v5114)
  t121 = (v5133 - v5114)
  t122 = (v5135 - v5129)
  t123 = (v5129 + v5114)
  t124 = (v5304 * v5312)
  t125 = (v5314 + v5143)
  t126 = (v5375 + v4811)
  t127 = zext<?>(v5434)
  t128 = (v5423 + v4996)
  t129 = (v5454 & v5456)
  t130 = concat(0x0, (((~(v5474) & ~(v5478)) == 1) ? 0x1 : 0x0))
  t131 = (v5482 + 0x10)
  t132 = (v5484 & v5456)
  t133 = zext<?>(v5507)
  t134 = (v5508 << 0x25)
  t135 = (v5516 | v5492)
  t136 = (v5541 - v5523)
  t137 = (v5566 - v5523)
  t138 = (v5568 - v5551)
  t139 = (v5706 * v5312)
  t140 = (v5714 + v5576)
  t141 = (v6227 - v6229)
  t142 = (v6243 + v6231)
  t143 = (v6262 ^ v6258)
  t144 = (v6264 * v6258)
  t145 = (v6275 >> 0x3c)
  t146 = (v6284 >> 0x20)
  t147 = (v6286 >> (zext<64>(extract<7:0>(v6277)) & 0x3f))
  t148 = (v6300 + v6250)
  t149 = (v6293 ^ v6271)
  t150 = (v6310 * v6258)
  t151 = (v6323 ^ v6321)
  t152 = (v6325 * v6321)
  t153 = (v6336 >> 0x3c)
  t154 = (v6345 >> 0x20)
  t155 = (v6347 >> (zext<64>(extract<7:0>(v6338)) & 0x3f))
  t156 = (v6354 ^ v6332)
  t157 = (v6361 * v6321)
  t158 = (v6317 ^ v6368)
  t159 = (v6381 ^ v6372)
  t160 = (v6392 ^ v6390)
  t161 = (v6394 * v6390)
  t162 = (v6405 >> 0x3c)
  t163 = (v6414 >> 0x20)
  t164 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t165 = (v6423 ^ v6401)
  t166 = (v6430 * v6390)
  t167 = (v6437 ^ v6379)
  t168 = (v6459 ^ v6441)
  t169 = (v6461 | v6383)
  t170 = concat(0x0, ((v6480 == 1) ? 0x1 : 0x0))
  t171 = (v6497 ^ v6495)
  t172 = (v6499 * v6495)
  t173 = (v6510 >> 0x3c)
  t174 = (v6519 >> 0x20)
  t175 = (v6521 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
  t176 = (v6535 + v6537)
  t177 = (v6528 ^ v6506)
  t178 = (v6551 * v6495)
  t179 = (v6558 ^ v6379)
  t180 = (v6569 ^ v6562)
  t181 = concat(0x0, ((v6576 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6593)
  t183 = (v6302 * v6594)
  t184 = (v6617 - v6611)
  t185 = (v6629 + v6611)
  t186 = (v6643 + v6231)
  t187 = (v6658 + v6650)
  t188 = (v6660 * v6668)
  t189 = (v6670 - v6633)
  t190 = (v6633 + v2782)
  t191 = (v6682 + 0xffffffffffffffc8)
  t192 = (v6719 + v6231)
  t193 = (v6734 + v6726)
  t194 = (v6736 * v6615)
  t195 = (v6748 - v6744)
  t196 = (v6758 + v6744)
  t197 = (v6772 + v6231)
  t198 = (v6787 + v6779)
  t199 = (v6789 * v6668)
  t200 = (v6797 - v6762)
  t201 = (v6762 + v2782)
  t202 = (v6809 + 0xffffffffffffffc8)
  t203 = (v6863 * v6615)
  t204 = (v6886 - v6882)
  t205 = (v6896 + v6882)
  t206 = (v6967 * v6615)
  t207 = (v6988 - v6975)
  t208 = (v7004 + v6996)
  t209 = (v7014 + v6975)
  t210 = (v6938 * v7156)
  t211 = (v7158 - v6900)
  t212 = (v7068 * v7156)
  t213 = (v7174 - v7026)
  t214 = (v7605 + v2782)
  t215 = (v7607 + 0xffffffffffffffc8)
  t216 = (v8058 ^ v8054)
  t217 = (v8060 * v8054)
  t218 = (v8071 >> 0x3c)
  t219 = (v8080 >> 0x20)
  t220 = (v8082 >> (zext<64>(extract<7:0>(v8073)) & 0x3f))
  t221 = (v8089 ^ v8067)
  t222 = (v8104 * v8054)
  t223 = (v8117 ^ v8115)
  t224 = (v8119 * v8115)
  t225 = (v8130 >> 0x3c)
  t226 = (v8139 >> 0x20)
  t227 = (v8141 >> (zext<64>(extract<7:0>(v8132)) & 0x3f))
  t228 = (v8148 ^ v8126)
  t229 = (v8166 ^ v8164)
  t230 = (v8168 * v8164)
  t231 = (v8179 >> 0x3c)
  t232 = (v8188 >> 0x20)
  t233 = (v8190 >> (zext<64>(extract<7:0>(v8181)) & 0x3f))
  t234 = (v8162 * v8115)
  t235 = (v8197 ^ v8175)
  t236 = (v8208 * v8164)
  t237 = (v8215 ^ v8111)
  t238 = (v8228 ^ v8226)
  t239 = (v8230 * v8226)
  t240 = (v8241 >> 0x3c)
  t241 = (v8250 >> 0x20)
  t242 = (v8252 >> (zext<64>(extract<7:0>(v8243)) & 0x3f))
  t243 = (v8266 ^ v8219)
  t244 = (v8259 ^ v8237)
  t245 = (v8275 * v8226)
  t246 = (v8282 ^ v8111)
  t247 = (v8293 ^ v8286)
  t248 = (v8204 ^ v8111)
  t249 = (v8320 + v8302)
  t250 = (v8295 | v8268)
  t251 = concat(0x0, ((v8342 == 1) ? 0x1 : 0x0))
  t252 = (v8348 ^ v8346)
  t253 = (v8350 * v8346)
  t254 = (v8361 >> 0x3c)
  t255 = (v8357 >> 0x20)
  t256 = (v8372 >> (zext<64>(extract<7:0>(v8365)) & 0x3f))
  t257 = (v8379 ^ v8363)
  t258 = (v8386 * v8346)
  t259 = (v8393 ^ v8111)
  t260 = (0xffffffffffffffc8 + (v2782 + v8421))
  t261 = concat(0x0, ((v8419 == 1) ? 0x1 : 0x0))
  t262 = (v8429 ^ v8427)
  t263 = (v8431 * v8427)
  t264 = (v8442 >> 0x3c)
  t265 = (v8451 >> 0x20)
  t266 = (v8453 >> (zext<64>(extract<7:0>(v8444)) & 0x3f))
  t267 = zext<?>(v8480)
  t268 = (v8460 ^ v8438)
  t269 = (v8499 * v8427)
  t270 = (v8506 ^ v6379)
  t271 = (v8322 * v8481)
  t272 = (v8510 - v8517)
  t273 = (v8529 + v8521)
  t274 = (v8531 * v6615)
  t275 = (v8539 + v8517)
  t276 = (v8747 - v8543)
  t277 = (v8940 - v8543)
  t278 = (v8947 - v8770)
  t279 = (v8963 + v8955)
  t280 = (v8975 ^ v8973)
  t281 = (v8977 * v8973)
  t282 = (v8988 >> 0x3c)
  t283 = (v8997 >> 0x20)
  t284 = (v8999 >> (zext<64>(extract<7:0>(v8990)) & 0x3f))
  t285 = (v9006 ^ v8984)
  t286 = (v9013 * v8973)
  t287 = (v9020 ^ v4480)
  t288 = (v8543 + v9035)
  t289 = (v9037 + v9039)
  t290 = (v9039 + v8543)
  t291 = -(v9058)
  t292 = (v9024 - v8543)
  t293 = (v9091 - v8770)
  t294 = (v9123 + v9115)
  t295 = (v9137 ^ v9133)
  t296 = (v9139 * v9133)
  t297 = (v9150 >> 0x3c)
  t298 = (v9159 >> 0x20)
  t299 = (v9161 >> (zext<64>(extract<7:0>(v9152)) & 0x3f))
  t300 = (v9168 ^ v9146)
  t301 = (v9184 ^ v9182)
  t302 = (v9186 * v9182)
  t303 = (v9197 >> 0x3c)
  t304 = (v9206 >> 0x20)
  t305 = (v9208 >> (zext<64>(extract<7:0>(v9199)) & 0x3f))
  t306 = (v9175 * v9133)
  t307 = (v9215 ^ v9193)
  t308 = (v9226 * v9182)
  t309 = (v9222 ^ v9233)
  t310 = (v9246 ^ v9244)
  t311 = (v9248 * v9244)
  t312 = (v9259 >> 0x3c)
  t313 = (v9268 >> 0x20)
  t314 = (v9270 >> (zext<64>(extract<7:0>(v9261)) & 0x3f))
  t315 = (v9284 ^ v9237)
  t316 = (v9277 ^ v9255)
  t317 = (v9293 * v9244)
  t318 = (v9300 ^ v9233)
  t319 = (v9311 ^ v9304)
  t320 = (v9313 | v9286)
  t321 = (v9329 ^ v9327)
  t322 = (v9331 * v9327)
  t323 = (v9342 >> 0x3c)
  t324 = (v9351 >> 0x20)
  t325 = (v9353 >> (zext<64>(extract<7:0>(v9344)) & 0x3f))
  t326 = (v9360 ^ v9338)
  t327 = (v9367 * v9327)
  t328 = (v9374 ^ v9233)
  t329 = (v9385 ^ v9378)
  t330 = (v9387 | v9320)
  t331 = concat(0x0, ((v9441 == 1) ? 0x1 : 0x0))
  t332 = (v9469 ^ v9467)
  t333 = (v9471 * v9467)
  t334 = (v9482 >> 0x3c)
  t335 = (v9491 >> 0x20)
  t336 = (v9493 >> (zext<64>(extract<7:0>(v9484)) & 0x3f))
  t337 = (v9500 ^ v9478)
  t338 = (v9507 * v9467)
  t339 = (v9514 ^ v9233)
  t340 = (v9536 - v8543)
  t341 = (v9538 - v8770)
  t342 = (v9578 + v9570)
  t343 = zext<?>(v9611)
  t344 = zext<?>(v9619)
  t345 = zext<?>(v9646)
  t346 = zext<?>(v9677)
  t347 = (v9687 * v9685)
  t348 = (v9689 + v9693)
  t349 = (v9695 * v8481)
  t350 = (v9685 + v9703)
  t351 = (v9718 - v9716)
  t352 = zext<?>(v9747)
  t353 = (v9755 + v9720)
  t354 = zext<?>(v9765)
  t355 = zext<?>(v9790)
  t356 = (v9795 * v9791)
  t357 = (v9757 * v6615)
  t358 = (v9703 + v9801)
  t359 = (v9693 - v9805)
  t360 = (v9821 - v9685)
  t361 = (v9823 + v9831)
  t362 = (v9813 - v9837)
  t363 = (v9849 * v9685)
  t364 = (v9851 + v9841)
  t365 = (v9823 - v9837)
  t366 = (v9879 + v9797)
  t367 = (v9805 + v9685)
  t368 = (v9905 - v9895)
  t369 = (v9923 - v9837)
  t370 = (v9961 + v9953)
  t371 = (v9801 + v9716)
  t372 = (v9971 + v9837)
  t373 = (v10041 + v10033)
  t374 = (v10065 | v6475)
  t375 = concat(extract<63:8>(v10067), ((v10072 == 0) ? 0x1 : 0x0))
  t376 = concat(0x0, (0x1 | ((v10072 == 0) ? 0x1 : 0x0)))
  t377 = zext<?>(v10086)
  t378 = (v10114 * v10116)
  t379 = (v10126 - v10118)
  t380 = (v10116 - v10118)
  t381 = (v10118 + v10164)
  t382 = (v10240 * v10221)
  t383 = (v10253 + v10247)
  t384 = (v10269 | v4535)
  t385 = (v10278 - v10280)
  t386 = (v10271 | v4586)
  t387 = concat(extract<63:8>(v10261), ((v10295 == 0) ? 0x1 : 0x0))
  t388 = concat(extract<63:8>(v10261), (((v10295 == 0) ? 0x1 : 0x0) | 0x1))
  t389 = zext<?>(v10355)
  t390 = zext<?>(v10358)
  t391 = (v10373 * v10366)
  t392 = (v10375 + v10280)
  t393 = (v10432 ^ v10428)
  t394 = (v10434 * v10428)
  t395 = (v10445 >> 0x3c)
  t396 = (v10454 >> 0x20)
  t397 = (v10456 >> (zext<64>(extract<7:0>(v10447)) & 0x3f))
  t398 = (v10430 ^ v10476)
  t399 = (v10478 * v10476)
  t400 = (v10489 >> 0x3c)
  t401 = (v10498 >> 0x20)
  t402 = (v10500 >> (zext<64>(extract<7:0>(v10491)) & 0x3f))
  t403 = zext<?>(v10514)
  t404 = zext<?>(v10522)
  t405 = zext<?>(v10527)
  t406 = zext<?>(v10535)
  t407 = zext<?>(v10540)
  t408 = concat(extract<63:8>(v10541), (extract<7:0>(v10540) ^ 0x74))
  t409 = concat(extract<63:8>(v10541), ((extract<7:0>(v10540) ^ 0x74) + 0x1d))
  t410 = zext<?>(v10595)
  t411 = (v10637 * v10558)
  t412 = (v10643 + v10639)
  t413 = (v10645 * v10615)
  t414 = (v10639 - v10653)
  t415 = (v10683 + v10675)
  t416 = (v10675 - v10693)
  t417 = (v10705 + v10697)
  t418 = (v10884 - v10882)
  t419 = (v10894 + v10886)
  t420 = (v10896 * v10089)
  t421 = (v10886 - v10904)
  t422 = (v10918 + v10916)
  t423 = (v10930 - v10904)
  t424 = (v10958 + v10950)
  t425 = (v10968 + v2939)
  t426 = (v10970 - v10904)
  t427 = (v10904 + v10164)
  t428 = (v11053 - v11055)
  t429 = (v11057 * v10366)
  t430 = (v11065 + v11055)
  t431 = (v11088 + v8302)
  t432 = (v11090 * v11098)
  t433 = (v11104 - v11100)
  t434 = (v11120 - v11100)
  t435 = (v11140 + v11138)
  t436 = (v11100 + v2792)
  t437 = (v11166 + v11158)
  t438 = (v11199 * v11098)
  t439 = (v11229 + v11219)
  t440 = (v11251 + v11243)
  t441 = (v11201 + v3031)
  t442 = (v11265 + v10653)
  t443 = (v11273 + v10693)
  t444 = (v11321 + v11313)
  t445 = (v11323 + v9658)
  t446 = extract<63:56>(v2048)
  t447 = extract<55:48>(v2048)
  t448 = extract<47:40>(v2048)
  t449 = extract<39:32>(v2048)
  t450 = extract<31:24>(v2048)
  t451 = extract<23:16>(v2048)
  t452 = extract<15:8>(v2048)
  t453 = extract<63:56>(v2050)
  t454 = extract<55:48>(v2050)
  t455 = extract<47:40>(v2050)
  t456 = extract<39:32>(v2050)
  t457 = extract<31:24>(v2050)
  t458 = extract<23:16>(v2050)
  t459 = extract<15:8>(v2050)
  t460 = extract<63:56>(v2054)
  t461 = extract<55:48>(v2054)
  t462 = extract<47:40>(v2054)
  t463 = extract<39:32>(v2054)
  t464 = extract<31:24>(v2054)
  t465 = extract<23:16>(v2054)
  t466 = extract<15:8>(v2054)
  t467 = extract<63:56>(v2058)
  t468 = extract<55:48>(v2058)
  t469 = extract<47:40>(v2058)
  t470 = extract<39:32>(v2058)
  t471 = extract<31:24>(v2058)
  t472 = extract<23:16>(v2058)
  t473 = extract<15:8>(v2058)
  t474 = extract<63:56>(v2056)
  t475 = extract<55:48>(v2056)
  t476 = extract<47:40>(v2056)
  t477 = extract<39:32>(v2056)
  t478 = extract<31:24>(v2056)
  t479 = extract<23:16>(v2056)
  t480 = extract<15:8>(v2056)
  t481 = extract<63:56>(v2051)
  t482 = extract<55:48>(v2051)
  t483 = extract<47:40>(v2051)
  t484 = extract<39:32>(v2051)
  t485 = extract<31:24>(v2051)
  t486 = extract<23:16>(v2051)
  t487 = extract<15:8>(v2051)
  t488 = extract<63:56>(v2053)
  t489 = extract<55:48>(v2053)
  t490 = extract<47:40>(v2053)
  t491 = extract<39:32>(v2053)
  t492 = extract<31:24>(v2053)
  t493 = extract<23:16>(v2053)
  t494 = extract<15:8>(v2053)
  t495 = extract<63:56>(v2055)
  t496 = extract<55:48>(v2055)
  t497 = extract<47:40>(v2055)
  t498 = extract<39:32>(v2055)
  t499 = extract<31:24>(v2055)
  t500 = extract<23:16>(v2055)
  t501 = extract<15:8>(v2055)
  t502 = extract<63:56>(v2057)
  t503 = extract<55:48>(v2057)
  t504 = extract<47:40>(v2057)
  t505 = extract<39:32>(v2057)
  t506 = extract<31:24>(v2057)
  t507 = extract<23:16>(v2057)
  t508 = extract<15:8>(v2057)
  t509 = extract<63:56>(v2403)
  t510 = extract<55:48>(v2403)
  t511 = extract<47:40>(v2403)
  t512 = extract<39:32>(v2403)
  t513 = extract<31:24>(v2403)
  t514 = extract<23:16>(v2403)
  t515 = extract<15:8>(v2403)
  t516 = extract<63:56>(v2059)
  t517 = extract<55:48>(v2059)
  t518 = extract<47:40>(v2059)
  t519 = extract<39:32>(v2059)
  t520 = extract<31:24>(v2059)
  t521 = extract<23:16>(v2059)
  t522 = extract<15:8>(v2059)
  t523 = extract<63:56>(v2049)
  t524 = extract<55:48>(v2049)
  t525 = extract<47:40>(v2049)
  t526 = extract<39:32>(v2049)
  t527 = extract<31:24>(v2049)
  t528 = extract<23:16>(v2049)
  t529 = extract<15:8>(v2049)
  t530 = extract<63:56>(v2960)
  t531 = extract<55:48>(v2960)
  t532 = extract<47:40>(v2960)
  t533 = extract<39:32>(v2960)
  t534 = extract<31:24>(v2960)
  t535 = extract<23:16>(v2960)
  t536 = extract<15:8>(v2960)
  t537 = extract<63:56>(v2979)
  t538 = extract<55:48>(v2979)
  t539 = extract<47:40>(v2979)
  t540 = extract<39:32>(v2979)
  t541 = extract<31:24>(v2979)
  t542 = extract<23:16>(v2979)
  t543 = extract<15:8>(v2979)
  t544 = extract<63:56>(v3005)
  t545 = extract<55:48>(v3005)
  t546 = extract<47:40>(v3005)
  t547 = extract<39:32>(v3005)
  t548 = extract<31:24>(v3005)
  t549 = extract<23:16>(v3005)
  t550 = extract<15:8>(v3005)
  t551 = extract<63:56>(v3018)
  t552 = extract<55:48>(v3018)
  t553 = extract<47:40>(v3018)
  t554 = extract<39:32>(v3018)
  t555 = extract<31:24>(v3018)
  t556 = extract<23:16>(v3018)
  t557 = extract<15:8>(v3018)
  t558 = extract<63:56>(v3044)
  t559 = extract<55:48>(v3044)
  t560 = extract<47:40>(v3044)
  t561 = extract<39:32>(v3044)
  t562 = extract<31:24>(v3044)
  t563 = extract<23:16>(v3044)
  t564 = extract<15:8>(v3044)
  t565 = extract<63:56>(v3070)
  t566 = extract<55:48>(v3070)
  t567 = extract<47:40>(v3070)
  t568 = extract<39:32>(v3070)
  t569 = extract<31:24>(v3070)
  t570 = extract<23:16>(v3070)
  t571 = extract<15:8>(v3070)
  t572 = extract<63:56>(v3083)
  t573 = extract<55:48>(v3083)
  t574 = extract<47:40>(v3083)
  t575 = extract<39:32>(v3083)
  t576 = extract<31:24>(v3083)
  t577 = extract<23:16>(v3083)
  t578 = extract<15:8>(v3083)
  t579 = extract<63:56>(v3096)
  t580 = extract<55:48>(v3096)
  t581 = extract<47:40>(v3096)
  t582 = extract<39:32>(v3096)
  t583 = extract<31:24>(v3096)
  t584 = extract<23:16>(v3096)
  t585 = extract<15:8>(v3096)
  t586 = extract<63:56>(v3109)
  t587 = extract<55:48>(v3109)
  t588 = extract<47:40>(v3109)
  t589 = extract<39:32>(v3109)
  t590 = extract<31:24>(v3109)
  t591 = extract<23:16>(v3109)
  t592 = extract<15:8>(v3109)
  t593 = extract<31:0>(v3137)
  t594 = (v3141 & 0x7fffffff)
  t595 = -(v3144)
  t596 = extract<31:0>((v3194 + v3172))
  t597 = (v3196 & 0x7fffffff)
  t598 = -(v3223)
  t599 = ((((((~(v3188) & ~(v3192)) == 1) ? 0x1 : 0x0) & ((v3270 == 1) ? 0x1 : 0x0)) | (((~(v3257) & ~(v3261)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3240))
  t600 = zext<?>(v3296)
  t601 = (v3395 & 0x7fffffff)
  t602 = -(v3398)
  t603 = (extract<31:0>(v3172) + extract<31:0>(v3441))
  t604 = (v3443 & 0x7fffffff)
  t605 = -(v3491)
  t606 = ((((((~(v3435) & ~(v3439)) == 1) ? 0x1 : 0x0) & ((v3514 == 1) ? 0x1 : 0x0)) | (((~(v3501) & ~(v3505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3240))
  t607 = zext<?>(v3540)
  t608 = (extract<31:0>(v2979) * 0x64d921d9)
  t609 = (v3574 & 0x3ff)
  t610 = extract<63:56>(v3649)
  t611 = extract<55:48>(v3649)
  t612 = extract<47:40>(v3649)
  t613 = extract<39:32>(v3649)
  t614 = extract<31:24>(v3574)
  t615 = extract<23:16>(v3574)
  t616 = extract<15:8>(v3574)
  t617 = (v3574 >> 0xa)
  t618 = (v3701 & 0x3ff)
  t619 = (v3701 << 0xa)
  t620 = (v3790 | v3669)
  t621 = (v3574 >> 0x14)
  t622 = (v3844 & 0x3ff)
  t623 = (0x3ff & v3844)
  t624 = (v3844 << 0x14)
  t625 = (v3798 & 0xfffff)
  t626 = (v4074 | v4066)
  t627 = (v3574 >> 0x1e)
  t628 = extract<7:0>(v4101)
  t629 = zext<?>(v4279)
  t630 = (v4280 << 0x1e)
  t631 = (v4082 & 0x3fffffff)
  t632 = (v4291 | v4283)
  t633 = extract<63:56>(v4363)
  t634 = extract<55:48>(v4363)
  t635 = extract<47:40>(v4363)
  t636 = extract<39:32>(v4363)
  t637 = extract<31:24>(v4363)
  t638 = extract<23:16>(v4363)
  t639 = extract<15:8>(v4363)
  t640 = extract<63:56>(v4535)
  t641 = extract<55:48>(v4535)
  t642 = extract<47:40>(v4535)
  t643 = extract<39:32>(v4535)
  t644 = extract<31:24>(v4535)
  t645 = extract<23:16>(v4535)
  t646 = extract<15:8>(v4535)
  t647 = extract<63:56>(v4480)
  t648 = extract<55:48>(v4480)
  t649 = extract<47:40>(v4480)
  t650 = extract<39:32>(v4480)
  t651 = extract<31:24>(v4480)
  t652 = extract<23:16>(v4480)
  t653 = extract<15:8>(v4480)
  t654 = extract<63:56>(v4586)
  t655 = extract<55:48>(v4586)
  t656 = extract<47:40>(v4586)
  t657 = extract<39:32>(v4586)
  t658 = extract<31:24>(v4586)
  t659 = extract<23:16>(v4586)
  t660 = extract<15:8>(v4586)
  t661 = extract<31:24>(v4299)
  t662 = extract<23:16>(v4299)
  t663 = extract<15:8>(v4299)
  t664 = extract<63:56>(v4701)
  t665 = extract<55:48>(v4701)
  t666 = extract<47:40>(v4701)
  t667 = extract<39:32>(v4701)
  t668 = extract<31:24>(v4701)
  t669 = extract<23:16>(v4701)
  t670 = extract<15:8>(v4701)
  t671 = (extract<31:0>(v4721) & extract<31:0>(v4630))
  t672 = extract<63:56>(v4724)
  t673 = extract<55:48>(v4724)
  t674 = extract<47:40>(v4724)
  t675 = extract<39:32>(v4724)
  t676 = extract<31:24>(v4723)
  t677 = extract<23:16>(v4723)
  t678 = extract<15:8>(v4723)
  t679 = extract<63:56>(v5002)
  t680 = extract<55:48>(v5002)
  t681 = extract<47:40>(v5002)
  t682 = extract<39:32>(v5002)
  t683 = extract<31:24>(v5002)
  t684 = extract<23:16>(v5002)
  t685 = extract<15:8>(v5002)
  t686 = (0x300 + extract<31:0>(v5040))
  t687 = (v4985 - v5022)
  t688 = (v5083 - 0x10)
  t689 = ((extract<31:0>(v5071) + v5047) + zext<?>(v5092))
  t690 = extract<63:56>(v4996)
  t691 = extract<55:48>(v4996)
  t692 = extract<47:40>(v4996)
  t693 = extract<39:32>(v4996)
  t694 = extract<31:24>(v4996)
  t695 = extract<23:16>(v4996)
  t696 = extract<15:8>(v4996)
  t697 = (v5002 - v5458)
  t698 = (v5492 - 0x10)
  t699 = ((extract<31:0>(v5480) + v5434) + zext<?>(v5501))
  t700 = extract<63:56>(v5523)
  t701 = extract<55:48>(v5523)
  t702 = extract<47:40>(v5523)
  t703 = extract<39:32>(v5523)
  t704 = extract<31:24>(v5523)
  t705 = extract<23:16>(v5523)
  t706 = extract<15:8>(v5523)
  t707 = extract<63:56>(v5551)
  t708 = extract<55:48>(v5551)
  t709 = extract<47:40>(v5551)
  t710 = extract<39:32>(v5551)
  t711 = extract<31:24>(v5551)
  t712 = extract<23:16>(v5551)
  t713 = extract<15:8>(v5551)
  t714 = extract<63:56>(v6379)
  t715 = extract<55:48>(v6379)
  t716 = extract<47:40>(v6379)
  t717 = extract<39:32>(v6379)
  t718 = extract<31:24>(v6379)
  t719 = extract<23:16>(v6379)
  t720 = extract<15:8>(v6379)
  t721 = extract<63:56>(v6475)
  t722 = extract<55:48>(v6475)
  t723 = extract<47:40>(v6475)
  t724 = extract<39:32>(v6475)
  t725 = extract<31:24>(v6475)
  t726 = extract<23:16>(v6475)
  t727 = extract<15:8>(v6475)
  t728 = extract<63:56>(v6571)
  t729 = extract<55:48>(v6571)
  t730 = extract<47:40>(v6571)
  t731 = extract<39:32>(v6571)
  t732 = extract<31:24>(v6571)
  t733 = extract<23:16>(v6571)
  t734 = extract<15:8>(v6571)
  t735 = (extract<31:0>(v6591) & extract<31:0>(v6493))
  t736 = extract<63:56>(v6615)
  t737 = extract<55:48>(v6615)
  t738 = extract<47:40>(v6615)
  t739 = extract<39:32>(v6615)
  t740 = extract<31:24>(v6593)
  t741 = extract<23:16>(v6593)
  t742 = extract<15:8>(v6593)
  t743 = extract<63:56>(v6900)
  t744 = extract<55:48>(v6900)
  t745 = extract<47:40>(v6900)
  t746 = extract<39:32>(v6900)
  t747 = extract<31:24>(v6900)
  t748 = extract<23:16>(v6900)
  t749 = extract<15:8>(v6900)
  t750 = extract<63:56>(v7018)
  t751 = extract<55:48>(v7018)
  t752 = extract<47:40>(v7018)
  t753 = extract<39:32>(v7018)
  t754 = extract<31:24>(v7018)
  t755 = extract<23:16>(v7018)
  t756 = extract<15:8>(v7018)
  t757 = extract<63:56>(v7623)
  t758 = extract<55:48>(v7623)
  t759 = extract<47:40>(v7623)
  t760 = extract<39:32>(v7623)
  t761 = extract<31:24>(v7623)
  t762 = extract<23:16>(v7623)
  t763 = extract<15:8>(v7623)
  t764 = extract<63:56>(v8302)
  t765 = extract<55:48>(v8302)
  t766 = extract<47:40>(v8302)
  t767 = extract<39:32>(v8302)
  t768 = extract<31:24>(v8302)
  t769 = extract<23:16>(v8302)
  t770 = extract<15:8>(v8302)
  t771 = (v8397 - v8404)
  t772 = (extract<31:0>(v8425) & extract<31:0>(v8344))
  t773 = extract<63:56>(v8481)
  t774 = extract<55:48>(v8481)
  t775 = extract<47:40>(v8481)
  t776 = extract<39:32>(v8481)
  t777 = extract<31:24>(v8480)
  t778 = extract<23:16>(v8480)
  t779 = extract<15:8>(v8480)
  t780 = extract<63:56>(v9518)
  t781 = extract<55:48>(v9518)
  t782 = extract<47:40>(v9518)
  t783 = extract<39:32>(v9518)
  t784 = extract<31:24>(v9518)
  t785 = extract<23:16>(v9518)
  t786 = extract<15:8>(v9518)
  t787 = (v3574 << 0x1)
  t788 = (v9611 ^ v3574)
  t789 = (v9619 >> 0x5)
  t790 = extract<63:56>(v9658)
  t791 = extract<55:48>(v9658)
  t792 = extract<47:40>(v9658)
  t793 = extract<39:32>(v9658)
  t794 = extract<31:24>(v9658)
  t795 = extract<23:16>(v9658)
  t796 = extract<15:8>(v9658)
  t797 = (v9646 ^ v9619)
  t798 = (v9677 << 0x19)
  t799 = (v9747 ^ v9677)
  t800 = (v9765 * 0xfd8ce4cb)
  t801 = (0x1 | ((v10072 == 0) ? 0x1 : 0x0))
  t802 = zext<?>(v10085)
  t803 = extract<63:56>(v10089)
  t804 = extract<55:48>(v10089)
  t805 = extract<47:40>(v10089)
  t806 = extract<39:32>(v10089)
  t807 = extract<31:24>(v10086)
  t808 = extract<23:16>(v10086)
  t809 = extract<15:8>(v10086)
  t810 = extract<63:56>(v10299)
  t811 = extract<55:48>(v10299)
  t812 = extract<47:40>(v10299)
  t813 = extract<39:32>(v10299)
  t814 = extract<31:24>(v10299)
  t815 = extract<23:16>(v10299)
  t816 = extract<15:8>(v10299)
  t817 = extract<63:56>(v10057)
  t818 = extract<55:48>(v10057)
  t819 = extract<47:40>(v10057)
  t820 = extract<39:32>(v10057)
  t821 = extract<31:24>(v10057)
  t822 = extract<23:16>(v10057)
  t823 = extract<15:8>(v10057)
  t824 = extract<63:56>(v10203)
  t825 = extract<55:48>(v10203)
  t826 = extract<47:40>(v10203)
  t827 = extract<39:32>(v10203)
  t828 = extract<31:24>(v10203)
  t829 = extract<23:16>(v10203)
  t830 = extract<15:8>(v10203)
  t831 = extract<63:56>(v10261)
  t832 = extract<55:48>(v10261)
  t833 = extract<47:40>(v10261)
  t834 = extract<39:32>(v10261)
  t835 = extract<31:24>(v10261)
  t836 = extract<23:16>(v10261)
  t837 = extract<15:8>(v10261)
  t838 = (((v10295 == 0) ? 0x1 : 0x0) | 0x1)
  t839 = zext<?>(v10354)
  t840 = (v10355 & v10086)
  t841 = extract<63:56>(v10387)
  t842 = extract<55:48>(v10387)
  t843 = extract<47:40>(v10387)
  t844 = extract<39:32>(v10387)
  t845 = extract<31:24>(v10387)
  t846 = extract<23:16>(v10387)
  t847 = extract<15:8>(v10387)
  t848 = (extract<31:0>(v10441) ^ extract<31:0>(v10463))
  t849 = (0x54651447 * v10514)
  t850 = (extract<31:0>(v10485) ^ extract<31:0>(v10507))
  t851 = (0xe3699b69 * v10527)
  t852 = (v10535 ^ v10522)
  t853 = extract<31:0>(v10587)
  t854 = extract<63:56>(v11034)
  t855 = extract<55:48>(v11034)
  t856 = extract<47:40>(v11034)
  t857 = extract<39:32>(v11034)
  t858 = extract<31:24>(v11034)
  t859 = extract<23:16>(v11034)
  t860 = extract<15:8>(v11034)
  t861 = extract<63:56>(v11069)
  t862 = extract<55:48>(v11069)
  t863 = extract<47:40>(v11069)
  t864 = extract<39:32>(v11069)
  t865 = extract<31:24>(v11069)
  t866 = extract<23:16>(v11069)
  t867 = extract<15:8>(v11069)
  t868 = extract<63:56>(v11180)
  t869 = extract<55:48>(v11180)
  t870 = extract<47:40>(v11180)
  t871 = extract<39:32>(v11180)
  t872 = extract<31:24>(v11180)
  t873 = extract<23:16>(v11180)
  t874 = extract<15:8>(v11180)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f33264: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14167f52f: mov rbp, rsp
    rbp = v2770;

    // 0x14167f539: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14167f544: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14167f571: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14167f591: mov rcx, rdx
    rcx = v2840;

    // 0x14167f598: mov r15, rdx
    r15 = v2840;

    // 0x14167f5dd: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14167f5e2: add rax, rsi
    rax = t1;

    // 0x14167f5ec: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14167f601: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14167f60a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14167f619: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14167f628: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14167f637: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14167f643: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14167f652: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14167f65e: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14167f66d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14167f693: imul rsi, r8
    rsi = t2;

    // 0x14167f697: lea r10d, [rax + rsi]
    r10 = t3;

    // 0x14167f69b: and r10d, ecx
    r10 = t4;

    // 0x14167f69e: mov r9, rax
    r9 = v3122;

    // 0x14167f6aa: mov rdx, rsi
    rdx = v3137;

    // 0x14167f6ad: shr rdx, 0x1f
    rdx = t5;

    // 0x14167f6b7: seta r8b
    r8 = t6;

    // 0x14167f6bb: lea r11d, [r8 + rdx]
    r11 = t7;

    // 0x14167f6bf: add r9d, r11d
    r9 = t7;

    // 0x14167f6c2: mov r14d, r9d
    r14 = t7;

    // 0x14167f6c5: shl r9, 0x1f
    r9 = t8;

    // 0x14167f6c9: or r10, r9
    r10 = t9;

    // 0x14167f6cc: and r14d, ecx
    r14 = t10;

    // 0x14167f6d3: mov rdi, rsi
    rdi = v3137;

    // 0x14167f6d6: shr rdi, 0x3e
    rdi = t11;

    // 0x14167f6da: add al, dil
    rax = t12;

    // 0x14167f6e0: seta bl
    rbx = t13;

    // 0x14167f6ea: sete r9b
    r9 = t14;

    // 0x14167f6ee: and r8b, r9b
    r8 = t15;

    // 0x14167f6f1: or r8b, bl
    r8 = t16;

    // 0x14167f6f4: add r8b, al
    r8 = t17;

    // 0x14167f6f7: movzx eax, r8b
    rax = t18;

    // 0x14167f6fb: shl rax, 0x3e
    rax = t19;

    // 0x14167f709: and r10, r9
    r10 = t20;

    // 0x14167f713: sub r10, r14
    r10 = t21;

    // 0x14167f716: add r10, rax
    r10 = t22;

    // 0x14167f754: lea r11d, [rax + rsi]
    r11 = t23;

    // 0x14167f758: and r11d, ecx
    r11 = t24;

    // 0x14167f75b: mov rsi, rax
    rsi = v3382;

    // 0x14167f773: seta cl
    rcx = t25;

    // 0x14167f776: add edx, ecx
    rdx = t26;

    // 0x14167f778: add esi, edx
    rsi = t26;

    // 0x14167f77a: mov ebx, esi
    rbx = t26;

    // 0x14167f77c: shl rsi, 0x1f
    rsi = t27;

    // 0x14167f780: or r11, rsi
    r11 = t28;

    // 0x14167f787: add al, dil
    rax = t12;

    // 0x14167f78a: and ebx, r10d
    rbx = t29;

    // 0x14167f790: seta bl
    rbx = t30;

    // 0x14167f799: sete dl
    rdx = t31;

    // 0x14167f79c: and cl, dl
    rcx = t32;

    // 0x14167f79e: or cl, bl
    rcx = t33;

    // 0x14167f7a0: add cl, al
    rcx = t34;

    // 0x14167f7a2: movzx eax, cl
    rax = t35;

    // 0x14167f7a5: shl rax, 0x3e
    rax = t36;

    // 0x14167f7a9: and r11, r9
    r11 = t37;

    // 0x14167f7ac: sub r11, r14
    r11 = t38;

    // 0x14167f7af: add r11, rax
    r11 = t39;

    // 0x14167f7b2: imul edx, dword ptr [rbp - 0x68], 0x64d921d9
    rdx = t40;

    // 0x14167f7be: lea eax, [r15 + rdx]
    rax = t40;

    // 0x14167f7c6: mov edi, eax
    rdi = t40;

    // 0x14167f7c8: mov r10, rsi
    r10 = v3581;

    // 0x14167f7cf: sub eax, esi
    rax = t40;

    // 0x14167f7d1: sub eax, esi
    rax = t40;

    // 0x14167f7e1: mov rcx, rdx
    rcx = v3575;

    // 0x14167f7e4: mov r9d, ecx
    r9 = t40;

    // 0x14167f7e7: and r9d, r8d
    r9 = t41;

    // 0x14167f7ea: and edi, r8d
    rdi = t42;

    // 0x14167f7ed: and eax, r8d
    rax = t43;

    // 0x14167f7f6: mov esi, ecx
    rsi = t40;

    // 0x14167f7f8: mov r13, rcx
    r13 = v3649;

    // 0x14167f7ff: shr esi, 0xa
    rsi = t44;

    // 0x14167f802: lea ebx, [rdx + rsi]
    rbx = t44;

    // 0x14167f805: and esi, r8d
    rsi = t45;

    // 0x14167f823: add ebx, r14d
    rbx = t44;

    // 0x14167f826: mov r10d, ebx
    r10 = t44;

    // 0x14167f829: sub ebx, ecx
    rbx = t44;

    // 0x14167f82b: sub ebx, r15d
    rbx = t44;

    // 0x14167f82e: mov r11d, ebx
    r11 = t44;

    // 0x14167f831: shl ebx, 0xa
    rbx = t46;

    // 0x14167f834: or ebx, eax
    rbx = t47;

    // 0x14167f836: and r10d, r8d
    r10 = t48;

    // 0x14167f839: and r11d, r8d
    r11 = t49;

    // 0x14167f83c: mov rax, qword ptr [rbp - 0x48]
    rax = v3365;

    // 0x14167f84a: mov r9d, r13d
    r9 = t40;

    // 0x14167f84d: shr r9d, 0x14
    r9 = t50;

    // 0x14167f851: add eax, r9d
    rax = t50;

    // 0x14167f854: and r9d, r8d
    r9 = t51;

    // 0x14167f857: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3581;

    // 0x14167f8b2: add eax, edx
    rax = t50;

    // 0x14167f8b4: mov r10d, eax
    r10 = t50;

    // 0x14167f8b7: and r10d, r8d
    r10 = t52;

    // 0x14167f8ba: sub eax, dword ptr [rbp - 0x18]
    rax = t50;

    // 0x14167f8bd: sub eax, ecx
    rax = t50;

    // 0x14167f8bf: and r8d, eax
    r8 = t53;

    // 0x14167f8c2: shl eax, 0x14
    rax = t54;

    // 0x14167f8c5: and ebx, 0xfffff
    rbx = t55;

    // 0x14167f8cb: or ebx, eax
    rbx = t56;

    // 0x14167f8cd: mov r11, qword ptr [rbp - 0x48]
    r11 = v3365;

    // 0x14167f8d5: mov rax, qword ptr [rbp - 0x80]
    rax = v3649;

    // 0x14167f8d9: shr eax, 0x1e
    rax = t57;

    // 0x14167f8dc: mov r15, qword ptr [rbp - 0x10]
    r15 = v3581;

    // 0x14167f8ec: seta r9b
    r9 = t58;

    // 0x14167f931: add al, r11b
    rax = t59;

    // 0x14167f934: add al, dl
    rax = t59;

    // 0x14167f936: sub al, cl
    rax = t59;

    // 0x14167f938: movzx eax, al
    rax = t60;

    // 0x14167f93b: shl eax, 0x1e
    rax = t61;

    // 0x14167f93e: and ebx, 0x3fffffff
    rbx = t62;

    // 0x14167f944: or ebx, eax
    rbx = t63;

    // 0x14167f950: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x14167f95b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2840;

    // 0x14167f95f: mov rax, r15
    rax = v4320;

    // 0x14167f968: mov r14, rax
    r14 = v4324;

    // 0x14167f979: imul rax, qword ptr [rbp - 0xc8]
    rax = t64;

    // 0x14167f98b: mov rdi, rax
    rdi = v4355;

    // 0x14167f98e: mov r8, rax
    r8 = v4355;

    // 0x14167f991: xor rdi, rsi
    rdi = t65;

    // 0x14167f994: imul rdi, rsi
    rdi = t66;

    // 0x14167f998: mov rcx, rdi
    rcx = v4372;

    // 0x14167f99b: shr rcx, 0x3c
    rcx = t67;

    // 0x14167f99f: mov rax, rdi
    rax = v4372;

    // 0x14167f9a2: shr rax, 0x20
    rax = t68;

    // 0x14167f9a6: shr rax, cl
    rax = t69;

    // 0x14167f9b6: xor rax, rdi
    rax = t70;

    // 0x14167f9b9: imul rax, rsi
    rax = t71;

    // 0x14167f9c7: mov rsi, r8
    rsi = v4363;

    // 0x14167f9ca: xor rsi, rdx
    rsi = t72;

    // 0x14167f9cd: imul rsi, rdx
    rsi = t73;

    // 0x14167f9d1: mov rcx, rsi
    rcx = v4433;

    // 0x14167f9d4: shr rcx, 0x3c
    rcx = t74;

    // 0x14167f9d8: mov rdi, rsi
    rdi = v4433;

    // 0x14167f9db: shr rdi, 0x20
    rdi = t75;

    // 0x14167f9df: shr rdi, cl
    rdi = t76;

    // 0x14167f9e2: xor rdi, rsi
    rdi = t77;

    // 0x14167f9e5: imul rdi, rdx
    rdi = t78;

    // 0x14167f9e9: xor rax, rdi
    rax = t79;

    // 0x14167f9ec: mov r10, rdi
    r10 = v4469;

    // 0x14167f9f9: mov rsi, r8
    rsi = v4363;

    // 0x14167fa03: xor rsi, rdx
    rsi = t80;

    // 0x14167fa06: imul rsi, rdx
    rsi = t81;

    // 0x14167fa0a: mov rcx, rsi
    rcx = v4504;

    // 0x14167fa0d: shr rcx, 0x3c
    rcx = t82;

    // 0x14167fa11: mov rdi, rsi
    rdi = v4504;

    // 0x14167fa14: shr rdi, 0x20
    rdi = t83;

    // 0x14167fa18: shr rdi, cl
    rdi = t84;

    // 0x14167fa25: xor rcx, rax
    rcx = t85;

    // 0x14167fa28: mov r9, rcx
    r9 = v4535;

    // 0x14167fa32: xor rdi, rsi
    rdi = t86;

    // 0x14167fa35: imul rdi, rdx
    rdi = t87;

    // 0x14167fa39: xor rdi, r10
    rdi = t88;

    // 0x14167fa4a: xor rcx, rdi
    rcx = t89;

    // 0x14167fa54: mov rax, r13
    rax = v4318;

    // 0x14167fa63: or rcx, r9
    rcx = t90;

    // 0x14167fa66: sete dl
    rdx = t91;

    // 0x14167fa73: mov rdi, r8
    rdi = v4363;

    // 0x14167fa76: xor rdi, rsi
    rdi = t92;

    // 0x14167fa79: imul rdi, rsi
    rdi = t93;

    // 0x14167fa7d: mov rcx, rdi
    rcx = v4643;

    // 0x14167fa80: shr rcx, 0x3c
    rcx = t94;

    // 0x14167fa84: mov r8, rdi
    r8 = v4643;

    // 0x14167fa87: shr r8, 0x20
    r8 = t95;

    // 0x14167fa8b: shr r8, cl
    r8 = t96;

    // 0x14167fa8e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3632;

    // 0x14167fa96: xor r8, rdi
    r8 = t97;

    // 0x14167fa99: imul r8, rsi
    r8 = t98;

    // 0x14167fa9d: xor r8, r10
    r8 = t99;

    // 0x14167faaa: xor rcx, r8
    rcx = t100;

    // 0x14167fab9: sete cl
    rcx = t101;

    // 0x14167fabc: and ecx, edx
    rcx = t102;

    // 0x14167fabe: imul r11, rcx
    r11 = t103;

    // 0x14167fac2: mov r8, rcx
    r8 = v4724;

    // 0x14167fac9: lea rcx, [r11 + rax]
    rcx = t104;

    // 0x14167facd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2838;

    // 0x14167fb0c: imul r10, r8
    r10 = t105;

    // 0x14167fb10: add rax, r10
    rax = t106;

    // 0x14167fb17: mov r8, rsi
    r8 = v4750;

    // 0x14167fb1a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2992;

    // 0x14167fb45: mov r14, r13
    r14 = v4606;

    // 0x14167fb48: mov r9, r13
    r9 = v4606;

    // 0x14167fb4b: mov rdi, r15
    rdi = v4320;

    // 0x14167fb62: imul rdx, rsi
    rdx = v4894;

    // 0x14167fb66: mov r15, rsi
    r15 = v4868;

    // 0x14167fb71: mov r13, rbx
    r13 = v4913;

    // 0x14167fb7d: add rcx, r11
    rcx = t107;

    // 0x14167fb8a: add rax, rcx
    rax = v4957;

    // 0x14167fb97: mov r8, qword ptr [rcx + rax]
    r8 = v4829;

    // 0x14167fba5: mov rcx, r8
    rcx = v4979;

    // 0x14167fbb9: imul r11, qword ptr [rbp - 0x68]
    r11 = t108;

    // 0x14167fbbe: mov rsi, r11
    rsi = v4996;

    // 0x14167fbc1: and rsi, r12
    rsi = t109;

    // 0x14167fbc8: lea rsi, [r8 + r11]
    rsi = t110;

    // 0x14167fbcc: and rsi, r12
    rsi = t111;

    // 0x14167fbcf: mov rdi, r8
    rdi = v4979;

    // 0x14167fbd6: mov rdx, r11
    rdx = v4996;

    // 0x14167fbd9: shr rdx, 0x25
    rdx = t112;

    // 0x14167fbdd: add edi, edx
    rdi = t113;

    // 0x14167fbe4: seta al
    rax = t114;

    // 0x14167fbe7: lea rcx, [r8 + r11]
    rcx = t110;

    // 0x14167fbeb: add rcx, 0x10
    rcx = t115;

    // 0x14167fbef: and rcx, r12
    rcx = t116;

    // 0x14167fbf6: adc eax, edi
    rax = t117;

    // 0x14167fbf8: shl rax, 0x25
    rax = t118;

    // 0x14167fbfc: or rax, rcx
    rax = t119;

    // 0x14167fbff: sub r9, rax
    r9 = t120;

    // 0x14167fc02: imul r9, r15
    r9 = v5121;

    // 0x14167fc06: mov rcx, rbx
    rcx = v4913;

    // 0x14167fc09: sub rcx, rax
    rcx = t121;

    // 0x14167fc0c: sub rcx, r9
    rcx = t122;

    // 0x14167fc0f: mov rdi, r8
    rdi = v4979;

    // 0x14167fc29: mov r12, rdi
    r12 = v5151;

    // 0x14167fc4e: mov rdi, r12
    rdi = v5181;

    // 0x14167fc58: lea rax, [r9 + rax]
    rax = t123;

    // 0x14167fc7c: add r8, rsi
    r8 = v5296;

    // 0x14167fc7f: mov r12, qword ptr [rbp - 0x10]
    r12 = v4724;

    // 0x14167fc83: imul r8, r12
    r8 = t124;

    // 0x14167fc87: add r8, rcx
    r8 = t125;

    // 0x14167fc8a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2838;

    // 0x14167fcb7: mov r8, qword ptr [rbp - 0x20]
    r8 = v4868;

    // 0x14167fcbb: imul r14, r8
    r14 = v5353;

    // 0x14167fcc2: add rcx, r10
    rcx = t126;

    // 0x14167fcd0: mov r14, rsi
    r14 = v5326;

    // 0x14167fcd3: add rax, rcx
    rax = v5399;

    // 0x14167fce0: mov rbx, qword ptr [rcx + rax]
    rbx = v4829;

    // 0x14167fce4: mov rax, rbx
    rax = v5423;

    // 0x14167fceb: add eax, edx
    rax = t127;

    // 0x14167fcf1: lea rcx, [rbx + r11]
    rcx = t128;

    // 0x14167fcff: and rcx, rsi
    rcx = t129;

    // 0x14167fd08: seta dl
    rdx = t130;

    // 0x14167fd0b: lea rcx, [rbx + r11]
    rcx = t128;

    // 0x14167fd0f: add rcx, 0x10
    rcx = t131;

    // 0x14167fd13: and rcx, rsi
    rcx = t132;

    // 0x14167fd1a: adc edx, eax
    rdx = t133;

    // 0x14167fd1c: shl rdx, 0x25
    rdx = t134;

    // 0x14167fd20: or rdx, rcx
    rdx = t135;

    // 0x14167fd2e: sub rcx, rdx
    rcx = t136;

    // 0x14167fd31: imul rcx, r8
    rcx = v5543;

    // 0x14167fd3c: mov rax, r9
    rax = v5294;

    // 0x14167fd3f: sub rax, rdx
    rax = t137;

    // 0x14167fd42: sub rax, rcx
    rax = t138;

    // 0x14167fd57: mov rdx, rbx
    rdx = v5423;

    // 0x14167fd8a: add r10, rcx
    r10 = v5698;

    // 0x14167fd8d: imul r10, r12
    r10 = t139;

    // 0x14167fd91: add r10, rax
    r10 = t140;

    // 0x14167feb1: mov r13, qword ptr [rbp - 0x30]
    r13 = v2838;

    // 0x14167feba: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3070;

    // 0x14167fec5: sub rbx, r12
    rbx = t141;

    // 0x14167fed2: mov r15, qword ptr [rbp - 0x50]
    r15 = v2805;

    // 0x14167fed9: add rdi, rbx
    rdi = t142;

    // 0x14167fee6: mov r11, qword ptr [rbp - 0x48]
    r11 = v4996;

    // 0x14167feea: mov r9, r11
    r9 = v6260;

    // 0x14167feed: xor r9, r8
    r9 = t143;

    // 0x14167fef0: imul r9, r8
    r9 = t144;

    // 0x14167fef4: mov rcx, r9
    rcx = v6271;

    // 0x14167fef7: shr rcx, 0x3c
    rcx = t145;

    // 0x14167fefb: mov rsi, r9
    rsi = v6271;

    // 0x14167fefe: shr rsi, 0x20
    rsi = t146;

    // 0x14167ff02: shr rsi, cl
    rsi = t147;

    // 0x14167ff0f: add rdx, rdi
    rdx = t148;

    // 0x14167ff12: xor rsi, r9
    rsi = t149;

    // 0x14167ff15: imul rsi, r8
    rsi = t150;

    // 0x14167ff23: mov r8, r11
    r8 = v6260;

    // 0x14167ff26: xor r8, rdi
    r8 = t151;

    // 0x14167ff29: imul r8, rdi
    r8 = t152;

    // 0x14167ff2d: mov rcx, r8
    rcx = v6332;

    // 0x14167ff30: shr rcx, 0x3c
    rcx = t153;

    // 0x14167ff34: mov r9, r8
    r9 = v6332;

    // 0x14167ff37: shr r9, 0x20
    r9 = t154;

    // 0x14167ff3b: shr r9, cl
    r9 = t155;

    // 0x14167ff3e: xor r9, r8
    r9 = t156;

    // 0x14167ff41: imul r9, rdi
    r9 = t157;

    // 0x14167ff45: xor rsi, r9
    rsi = t158;

    // 0x14167ff48: mov r14, r9
    r14 = v6368;

    // 0x14167ff55: xor rdi, rsi
    rdi = t159;

    // 0x14167ff62: mov r8, r11
    r8 = v6260;

    // 0x14167ff65: xor r8, rsi
    r8 = t160;

    // 0x14167ff68: imul r8, rsi
    r8 = t161;

    // 0x14167ff6c: mov rcx, r8
    rcx = v6401;

    // 0x14167ff6f: shr rcx, 0x3c
    rcx = t162;

    // 0x14167ff73: mov r9, r8
    r9 = v6401;

    // 0x14167ff76: shr r9, 0x20
    r9 = t163;

    // 0x14167ff7a: shr r9, cl
    r9 = t164;

    // 0x14167ff7d: xor r9, r8
    r9 = t165;

    // 0x14167ff80: imul r9, rsi
    r9 = t166;

    // 0x14167ff84: xor r9, r14
    r9 = t167;

    // 0x14167ff98: xor rcx, r9
    rcx = t168;

    // 0x14167ff9d: or rcx, rdi
    rcx = t169;

    // 0x14167ffa7: sete sil
    rsi = t170;

    // 0x14167ffb5: mov r8, r11
    r8 = v6260;

    // 0x14167ffb8: xor r8, rdi
    r8 = t171;

    // 0x14167ffbb: imul r8, rdi
    r8 = t172;

    // 0x14167ffbf: mov rcx, r8
    rcx = v6506;

    // 0x14167ffc2: shr rcx, 0x3c
    rcx = t173;

    // 0x14167ffc6: mov r9, r8
    r9 = v6506;

    // 0x14167ffc9: shr r9, 0x20
    r9 = t174;

    // 0x14167ffcd: shr r9, cl
    r9 = t175;

    // 0x14167ffd0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5523;

    // 0x14167ffd4: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5551;

    // 0x14167ffdb: add rcx, r11
    rcx = t176;

    // 0x14167ffe2: xor r9, r8
    r9 = t177;

    // 0x14167ffe5: imul r9, rdi
    r9 = t178;

    // 0x14167ffe9: xor r9, r14
    r9 = t179;

    // 0x14167fff6: xor rax, r9
    rax = t180;

    // 0x141680005: sete al
    rax = t181;

    // 0x141680008: and eax, esi
    rax = t182;

    // 0x141680014: imul rdx, rax
    rdx = t183;

    // 0x141680018: mov rsi, rax
    rsi = v6594;

    // 0x14168001b: mov rax, r8
    rax = v6603;

    // 0x14168001e: sub rax, rdx
    rax = t184;

    // 0x141680021: mov r10, qword ptr [rbp - 0x20]
    r10 = v4868;

    // 0x141680025: imul rax, r10
    rax = v6619;

    // 0x141680029: add rax, rdx
    rax = t185;

    // 0x141680039: add rcx, rbx
    rcx = t186;

    // 0x141680046: add rdx, rcx
    rdx = t187;

    // 0x141680049: mov r9, qword ptr [rbp - 0x10]
    r9 = v4724;

    // 0x14168004d: imul rdx, r9
    rdx = t188;

    // 0x141680051: sub rdx, rax
    rdx = t189;

    // 0x141680054: add rax, rbp
    rax = t190;

    // 0x141680057: add rax, -0x38
    rax = t191;

    // 0x14168005b: mov r14, r13
    r14 = v6213;

    // 0x141680079: add rax, rbx
    rax = t192;

    // 0x141680086: add rcx, rax
    rcx = t193;

    // 0x141680089: imul rcx, rsi
    rcx = t194;

    // 0x14168008d: mov rax, r8
    rax = v6603;

    // 0x141680090: sub rax, rcx
    rax = t195;

    // 0x141680093: imul rax, r10
    rax = v6750;

    // 0x141680097: add rax, rcx
    rax = t196;

    // 0x1416800a7: add rcx, rbx
    rcx = t197;

    // 0x1416800b4: add rdx, rcx
    rdx = t198;

    // 0x1416800b7: imul rdx, r9
    rdx = t199;

    // 0x1416800bb: sub rdx, rax
    rdx = t200;

    // 0x1416800be: add rax, rbp
    rax = t201;

    // 0x1416800c1: add rax, -0x38
    rax = t202;

    // 0x1416800e1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4324;

    // 0x1416800f9: imul rcx, rsi
    rcx = t203;

    // 0x1416800fd: mov rbx, r8
    rbx = v6603;

    // 0x141680100: sub rbx, rcx
    rbx = t204;

    // 0x141680103: imul rbx, r10
    rbx = v6888;

    // 0x141680107: add rbx, rcx
    rbx = t205;

    // 0x14168013b: mov rdx, r15
    rdx = v6241;

    // 0x14168014e: imul rcx, rsi
    rcx = t206;

    // 0x141680162: sub rax, rcx
    rax = t207;

    // 0x14168016f: add rsi, rax
    rsi = t208;

    // 0x141680172: imul rsi, r10
    rsi = v7006;

    // 0x141680176: add rsi, rcx
    rsi = t209;

    // 0x141680179: mov r15, rsi
    r15 = v7018;

    // 0x141680190: mov r12, rdx
    r12 = v6955;

    // 0x1416801a3: mov rsi, rcx
    rsi = v7060;

    // 0x1416801ab: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3057;

    // 0x1416801af: mov r11, rcx
    r11 = v7072;

    // 0x1416801c3: mov rax, r13
    rax = v7097;

    // 0x1416801d1: mov r10, r8
    r10 = v7110;

    // 0x1416801e6: add r10, rdx
    r10 = v7123;

    // 0x1416801e9: mov rdi, r10
    rdi = v7138;

    // 0x1416801ec: add r10, rax
    r10 = v7103;

    // 0x1416801ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4724;

    // 0x1416801f3: imul r9, rdx
    r9 = t210;

    // 0x1416801f7: sub r9, rbx
    r9 = t211;

    // 0x1416801fe: imul rsi, rdx
    rsi = t212;

    // 0x141680202: sub rsi, r15
    rsi = t213;

    // 0x141680261: mov rsi, rax
    rsi = v7241;

    // 0x1416802ed: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3057;

    // 0x14168030a: mov r11, rax
    r11 = v7241;

    // 0x141680313: mov r13, qword ptr [rbp - 0x108]
    r13 = v7223;

    // 0x14168032a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6900;

    // 0x141680331: add r8, rbp
    r8 = t214;

    // 0x141680334: add r8, -0x38
    r8 = t215;

    // 0x141680338: mov r13, qword ptr [rbp - 0x70]
    r13 = v3083;

    // 0x1416803bd: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x141680405: mov rcx, r10
    rcx = v7780;

    // 0x141680408: btr rcx, 0x3f
    rcx = v7936;

    // 0x141680417: mov rax, qword ptr [rbp - 0xf8]
    rax = v3031;

    // 0x14168041e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7203;

    // 0x141680448: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4868;

    // 0x14168044c: imul rsi, rbx
    rsi = v7981;

    // 0x141680470: mov r14, qword ptr [rbp - 0x30]
    r14 = v2838;

    // 0x141680482: mov r10, qword ptr [rbp - 0x78]
    r10 = v3005;

    // 0x141680486: mov r8, r10
    r8 = v8056;

    // 0x141680489: xor r8, rsi
    r8 = t216;

    // 0x14168048c: imul r8, rsi
    r8 = t217;

    // 0x141680490: mov rcx, r8
    rcx = v8067;

    // 0x141680493: shr rcx, 0x3c
    rcx = t218;

    // 0x141680497: mov rax, r8
    rax = v8067;

    // 0x14168049a: shr rax, 0x20
    rax = t219;

    // 0x14168049e: shr rax, cl
    rax = t220;

    // 0x1416804a1: add rdx, rdi
    rdx = v8040;

    // 0x1416804a4: xor rax, r8
    rax = t221;

    // 0x1416804a7: imul rax, rsi
    rax = t222;

    // 0x1416804b5: mov rdi, r10
    rdi = v8056;

    // 0x1416804b8: xor rdi, rsi
    rdi = t223;

    // 0x1416804bb: imul rdi, rsi
    rdi = t224;

    // 0x1416804bf: mov rcx, rdi
    rcx = v8126;

    // 0x1416804c2: shr rcx, 0x3c
    rcx = t225;

    // 0x1416804c6: mov r8, rdi
    r8 = v8126;

    // 0x1416804c9: shr r8, 0x20
    r8 = t226;

    // 0x1416804cd: shr r8, cl
    r8 = t227;

    // 0x1416804d0: xor r8, rdi
    r8 = t228;

    // 0x1416804d3: mov r11, r8
    r11 = v8155;

    // 0x1416804e0: mov r9, r10
    r9 = v8056;

    // 0x1416804e3: xor r9, r8
    r9 = t229;

    // 0x1416804e6: imul r9, r8
    r9 = t230;

    // 0x1416804ea: mov rcx, r9
    rcx = v8175;

    // 0x1416804ed: shr rcx, 0x3c
    rcx = t231;

    // 0x1416804f1: mov rdi, r9
    rdi = v8175;

    // 0x1416804f4: shr rdi, 0x20
    rdi = t232;

    // 0x1416804f8: shr rdi, cl
    rdi = t233;

    // 0x1416804fb: imul r11, rsi
    r11 = t234;

    // 0x1416804ff: xor rdi, r9
    rdi = t235;

    // 0x141680502: imul rdi, r8
    rdi = t236;

    // 0x141680506: xor rdi, rax
    rdi = t237;

    // 0x141680513: mov r8, r10
    r8 = v8056;

    // 0x141680516: xor r8, rsi
    r8 = t238;

    // 0x141680519: imul r8, rsi
    r8 = t239;

    // 0x14168051d: mov rcx, r8
    rcx = v8237;

    // 0x141680520: shr rcx, 0x3c
    rcx = t240;

    // 0x141680524: mov r9, r8
    r9 = v8237;

    // 0x141680527: shr r9, 0x20
    r9 = t241;

    // 0x14168052b: shr r9, cl
    r9 = t242;

    // 0x141680538: xor rcx, rdi
    rcx = t243;

    // 0x14168053b: xor r9, r8
    r9 = t244;

    // 0x14168053e: imul r9, rsi
    r9 = t245;

    // 0x141680542: xor r9, rax
    r9 = t246;

    // 0x14168054f: xor r8, r9
    r8 = t247;

    // 0x141680552: xor r11, rax
    r11 = t248;

    // 0x141680566: add rsi, r11
    rsi = t249;

    // 0x14168056b: or r8, rcx
    r8 = t250;

    // 0x14168056e: sete dil
    rdi = t251;

    // 0x14168057c: mov r9, r10
    r9 = v8056;

    // 0x14168057f: xor r9, r8
    r9 = t252;

    // 0x141680582: imul r9, r8
    r9 = t253;

    // 0x141680586: mov rcx, r9
    rcx = v8357;

    // 0x141680589: mov r10, r9
    r10 = v8357;

    // 0x14168058c: shr rcx, 0x3c
    rcx = t254;

    // 0x141680590: shr r9, 0x20
    r9 = t255;

    // 0x141680594: shr r9, cl
    r9 = t256;

    // 0x141680597: xor r9, r10
    r9 = t257;

    // 0x14168059a: imul r9, r8
    r9 = t258;

    // 0x14168059e: xor r9, rax
    r9 = t259;

    // 0x1416805b1: mov rax, qword ptr [rbp - 0x118]
    rax = v7018;

    // 0x1416805b8: lea rax, [rbp + rax - 0x38]
    rax = t260;

    // 0x1416805bd: sete r10b
    r10 = t261;

    // 0x1416805cb: mov r9, qword ptr [rbp - 0x48]
    r9 = v4996;

    // 0x1416805cf: xor r9, r8
    r9 = t262;

    // 0x1416805d2: imul r9, r8
    r9 = t263;

    // 0x1416805d6: mov rcx, r9
    rcx = v8438;

    // 0x1416805d9: shr rcx, 0x3c
    rcx = t264;

    // 0x1416805dd: mov r11, r9
    r11 = v8438;

    // 0x1416805e0: shr r11, 0x20
    r11 = t265;

    // 0x1416805e4: shr r11, cl
    r11 = t266;

    // 0x1416805e7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7186;

    // 0x1416805ef: and r10d, edi
    r10 = t267;

    // 0x1416805f6: xor r11, r9
    r11 = t268;

    // 0x1416805f9: imul r11, r8
    r11 = t269;

    // 0x1416805fd: xor r11, qword ptr [rbp - 0x120]
    r11 = t270;

    // 0x141680604: imul rsi, r10
    rsi = t271;

    // 0x141680608: sub r11, rsi
    r11 = t272;

    // 0x141680615: add rax, r11
    rax = t273;

    // 0x141680618: imul rax, qword ptr [rbp - 0x28]
    rax = t274;

    // 0x14168061d: add rax, rsi
    rax = t275;

    // 0x14168062a: mov r10, qword ptr [rbp - 0x58]
    r10 = v3057;

    // 0x14168062e: mov rdi, r10
    rdi = v8553;

    // 0x141680631: xor rdi, rsi
    rdi = v8551;

    // 0x141680638: mov rcx, rdi
    rcx = v8564;

    // 0x14168063f: mov rdx, rdi
    rdx = v8564;

    // 0x141680656: mov r9, r10
    r9 = v8553;

    // 0x141680659: xor r9, r8
    r9 = v8600;

    // 0x141680660: mov rcx, r9
    rcx = v8611;

    // 0x141680667: mov rdi, r9
    rdi = v8611;

    // 0x141680689: mov r8, r10
    r8 = v8553;

    // 0x14168068c: xor r8, rsi
    r8 = v8662;

    // 0x141680693: mov rcx, r8
    rcx = v8673;

    // 0x14168069a: mov r9, r8
    r9 = v8673;

    // 0x1416806c8: mov r8, rbx
    r8 = v8006;

    // 0x1416806d8: sub rsi, rax
    rsi = t276;

    // 0x1416806e3: imul rsi, r9
    rsi = v8749;

    // 0x1416806fa: mov r8, r10
    r8 = v8553;

    // 0x1416806fd: xor r8, rdi
    r8 = v8790;

    // 0x141680704: mov rcx, r8
    rcx = v8801;

    // 0x14168070b: mov r9, r8
    r9 = v8801;

    // 0x141680732: mov r11, rdi
    r11 = v8865;

    // 0x14168073f: mov r8, r10
    r8 = v8553;

    // 0x141680742: xor r8, rdi
    r8 = v8869;

    // 0x141680749: mov rcx, r8
    rcx = v8880;

    // 0x141680750: mov r9, r8
    r9 = v8880;

    // 0x14168076e: sub r9, rax
    r9 = t277;

    // 0x141680771: sub r9, rsi
    r9 = t278;

    // 0x14168077e: add r8, r9
    r8 = t279;

    // 0x14168078b: mov r9, qword ptr [rbp - 0x88]
    r9 = v4363;

    // 0x141680792: xor r9, rdx
    r9 = t280;

    // 0x141680795: imul r9, rdx
    r9 = t281;

    // 0x141680799: mov rcx, r9
    rcx = v8984;

    // 0x14168079c: shr rcx, 0x3c
    rcx = t282;

    // 0x1416807a0: mov rdi, r9
    rdi = v8984;

    // 0x1416807a3: shr rdi, 0x20
    rdi = t283;

    // 0x1416807a7: shr rdi, cl
    rdi = t284;

    // 0x1416807aa: xor rdi, r9
    rdi = t285;

    // 0x1416807ad: imul rdi, rdx
    rdi = t286;

    // 0x1416807b1: xor rdi, qword ptr [rbp - 0x40]
    rdi = t287;

    // 0x1416807b9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2792;

    // 0x1416807c0: lea rdx, [rax + rcx]
    rdx = t288;

    // 0x1416807c4: lea rbx, [rsi + r8]
    rbx = v8770;

    // 0x1416807c8: add rdx, rbx
    rdx = t289;

    // 0x1416807d1: add rbx, rax
    rbx = t290;

    // 0x1416807d4: neg rbx
    rbx = t291;

    // 0x1416807e2: sub rdi, rax
    rdi = t292;

    // 0x1416807e5: sub rdi, rsi
    rdi = t293;

    // 0x1416807e8: sub rdi, r8
    rdi = v9099;

    // 0x1416807eb: sub rdi, rbx
    rdi = v9107;

    // 0x1416807f8: add r11, rdi
    r11 = t294;

    // 0x141680805: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3018;

    // 0x14168080c: mov r14, r10
    r14 = v9135;

    // 0x14168080f: xor r14, r15
    r14 = t295;

    // 0x141680812: imul r14, r15
    r14 = t296;

    // 0x141680816: mov rcx, r14
    rcx = v9146;

    // 0x141680819: shr rcx, 0x3c
    rcx = t297;

    // 0x14168081d: mov rdi, r14
    rdi = v9146;

    // 0x141680820: shr rdi, 0x20
    rdi = t298;

    // 0x141680824: shr rdi, cl
    rdi = t299;

    // 0x141680827: xor rdi, r14
    rdi = t300;

    // 0x141680834: mov r13, r10
    r13 = v9135;

    // 0x141680837: xor r13, r12
    r13 = t301;

    // 0x14168083a: imul r13, r12
    r13 = t302;

    // 0x14168083e: mov rcx, r13
    rcx = v9193;

    // 0x141680841: shr rcx, 0x3c
    rcx = t303;

    // 0x141680845: mov r14, r13
    r14 = v9193;

    // 0x141680848: shr r14, 0x20
    r14 = t304;

    // 0x14168084c: shr r14, cl
    r14 = t305;

    // 0x14168084f: imul rdi, r15
    rdi = t306;

    // 0x141680853: xor r14, r13
    r14 = t307;

    // 0x141680856: imul r14, r12
    r14 = t308;

    // 0x14168085a: xor rdi, r14
    rdi = t309;

    // 0x141680867: mov r12, r10
    r12 = v9135;

    // 0x14168086a: xor r12, r15
    r12 = t310;

    // 0x14168086d: imul r12, r15
    r12 = t311;

    // 0x141680871: mov rcx, r12
    rcx = v9255;

    // 0x141680874: shr rcx, 0x3c
    rcx = t312;

    // 0x141680878: mov r13, r12
    r13 = v9255;

    // 0x14168087b: shr r13, 0x20
    r13 = t313;

    // 0x14168087f: shr r13, cl
    r13 = t314;

    // 0x14168088c: xor rcx, rdi
    rcx = t315;

    // 0x14168088f: xor r13, r12
    r13 = t316;

    // 0x141680892: imul r13, r15
    r13 = t317;

    // 0x141680896: xor r13, r14
    r13 = t318;

    // 0x1416808a3: xor rdi, r13
    rdi = t319;

    // 0x1416808a6: or rdi, rcx
    rdi = t320;

    // 0x1416808b3: mov r12, r10
    r12 = v9135;

    // 0x1416808b6: xor r12, r15
    r12 = t321;

    // 0x1416808b9: imul r12, r15
    r12 = t322;

    // 0x1416808bd: mov rcx, r12
    rcx = v9338;

    // 0x1416808c0: shr rcx, 0x3c
    rcx = t323;

    // 0x1416808c4: mov r13, r12
    r13 = v9338;

    // 0x1416808c7: shr r13, 0x20
    r13 = t324;

    // 0x1416808cb: shr r13, cl
    r13 = t325;

    // 0x1416808ce: xor r13, r12
    r13 = t326;

    // 0x1416808d1: imul r13, r15
    r13 = t327;

    // 0x1416808d5: xor r13, r14
    r13 = t328;

    // 0x1416808e2: xor rcx, r13
    rcx = t329;

    // 0x1416808e5: add rdx, rbx
    rdx = v9041;

    // 0x1416808e8: mov r9, qword ptr [rbp - 0x10]
    r9 = v4724;

    // 0x1416808ec: mov r15, qword ptr [rbp - 0x30]
    r15 = v2838;

    // 0x1416808fb: add rdx, r11
    rdx = v9394;

    // 0x1416808fe: or rcx, rdi
    rcx = t330;

    // 0x141680906: sete cl
    rcx = t331;

    // 0x14168090c: mov r12, rcx
    r12 = v9447;

    // 0x14168091d: mov rdi, r10
    rdi = v9135;

    // 0x141680920: xor rdi, r15
    rdi = t332;

    // 0x141680923: imul rdi, r15
    rdi = t333;

    // 0x141680927: mov rcx, rdi
    rcx = v9478;

    // 0x14168092a: shr rcx, 0x3c
    rcx = t334;

    // 0x14168092e: mov r9, rdi
    r9 = v9478;

    // 0x141680931: shr r9, 0x20
    r9 = t335;

    // 0x141680935: shr r9, cl
    r9 = t336;

    // 0x141680938: xor r9, rdi
    r9 = t337;

    // 0x14168093b: imul r9, r15
    r9 = t338;

    // 0x14168093f: xor r9, r14
    r9 = t339;

    // 0x141680949: mov rcx, r9
    rcx = v9518;

    // 0x14168094c: sub rcx, rax
    rcx = t340;

    // 0x14168094f: sub rcx, rsi
    rcx = t341;

    // 0x141680952: sub rcx, r8
    rcx = v9546;

    // 0x141680955: sub rcx, rbx
    rcx = v9554;

    // 0x141680958: sub rcx, r11
    rcx = v9562;

    // 0x141680965: add rdi, rcx
    rdi = t342;

    // 0x141680968: mov r9, qword ptr [rbp - 0x50]
    r9 = v2805;

    // 0x141680975: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3649;

    // 0x141680979: mov eax, esi
    rax = t40;

    // 0x14168097b: shl eax, cl
    rax = t343;

    // 0x14168097d: xor eax, esi
    rax = t344;

    // 0x141680988: mov r8d, eax
    r8 = t344;

    // 0x14168098b: shr r8d, cl
    r8 = t345;

    // 0x141680992: add rdi, rdx
    rdi = v9428;

    // 0x141680999: xor r8d, eax
    r8 = t346;

    // 0x14168099c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2979;

    // 0x1416809aa: imul rdx, rbx
    rdx = t347;

    // 0x1416809b8: add rdx, rsi
    rdx = t348;

    // 0x1416809bb: imul rdx, qword ptr [rbp - 0x18]
    rdx = t349;

    // 0x1416809cd: lea r13, [rbx + rdx]
    r13 = t350;

    // 0x1416809d1: mov r11, r10
    r11 = v9709;

    // 0x1416809d4: sub r11, r13
    r11 = t351;

    // 0x1416809e0: mov r14d, r8d
    r14 = t346;

    // 0x1416809e3: shl r14d, cl
    r14 = t352;

    // 0x1416809f0: add rcx, r11
    rcx = t353;

    // 0x1416809f3: xor r14d, r8d
    r14 = t354;

    // 0x141680a07: imul r14d, r8d
    r14 = t355;

    // 0x141680a15: imul r15, r14
    r15 = t356;

    // 0x141680a19: imul rcx, qword ptr [rbp - 0x28]
    rcx = t357;

    // 0x141680a1e: add rdx, rcx
    rdx = t358;

    // 0x141680a21: sub rsi, rdx
    rsi = t359;

    // 0x141680a24: mov r8, rsi
    r8 = v9813;

    // 0x141680a27: sub r8, rbx
    r8 = t360;

    // 0x141680a2a: mov rax, qword ptr [rbp - 0xc8]
    rax = v3096;

    // 0x141680a31: lea r11, [r8 + rax]
    r11 = t361;

    // 0x141680a35: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8757;

    // 0x141680a39: imul r11, rdi
    r11 = v9833;

    // 0x141680a3d: sub rsi, r11
    rsi = t362;

    // 0x141680a4a: imul r14, rbx
    r14 = t363;

    // 0x141680a4e: add r14, rsi
    r14 = t364;

    // 0x141680a51: mov r12, rsi
    r12 = v9841;

    // 0x141680a54: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8911;

    // 0x141680a5c: sub r8, r11
    r8 = t365;

    // 0x141680a5f: sub r8, r12
    r8 = v9871;

    // 0x141680a62: add r8, r15
    r8 = t366;

    // 0x141680a65: add rdx, rbx
    rdx = t367;

    // 0x141680a79: sub r15, rdx
    r15 = t368;

    // 0x141680a7c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9074;

    // 0x141680a84: sub r15, r11
    r15 = t369;

    // 0x141680a87: sub r15, r12
    r15 = v9937;

    // 0x141680a8a: sub r15, r8
    r15 = v9945;

    // 0x141680a97: add rax, r15
    rax = t370;

    // 0x141680a9a: add rcx, r13
    rcx = t371;

    // 0x141680a9d: add rcx, r11
    rcx = t372;

    // 0x141680aa0: sub r14, r12
    r14 = v9855;

    // 0x141680aa3: add rcx, r12
    rcx = v9979;

    // 0x141680aa6: sub r14, r8
    r14 = v9987;

    // 0x141680aa9: add rcx, r8
    rcx = v9995;

    // 0x141680aac: mov r12, qword ptr [rbp - 0x10]
    r12 = v9406;

    // 0x141680ab4: sub r14, rax
    r14 = v10003;

    // 0x141680ab7: add rcx, rax
    rcx = v10011;

    // 0x141680ac4: add rdx, rcx
    rdx = t373;

    // 0x141680ac7: mov r15, qword ptr [rbp - 0x70]
    r15 = v9447;

    // 0x141680acf: add rdx, r14
    rdx = v10043;

    // 0x141680ad2: mov rax, qword ptr [rbp - 0xa8]
    rax = v6571;

    // 0x141680ad9: or rax, qword ptr [rbp - 0x130]
    rax = t374;

    // 0x141680ae0: setne al
    rax = t375;

    // 0x141680ae5: or cl, al
    rcx = t376;

    // 0x141680ae7: movzx ecx, cl
    rcx = t377;

    // 0x141680aea: or rcx, rsi
    rcx = v10087;

    // 0x141680af1: or rcx, rbx
    rcx = v10089;

    // 0x141680af4: mov r8, rcx
    r8 = v10107;

    // 0x141680af7: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2960;

    // 0x141680afe: imul r8, r11
    r8 = t378;

    // 0x141680b02: mov rax, qword ptr [rbp - 0xf0]
    rax = v2939;

    // 0x141680b09: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2992;

    // 0x141680b13: sub rax, r8
    rax = t379;

    // 0x141680b1a: sub r11, r8
    r11 = t380;

    // 0x141680b1d: sub r11, rax
    r11 = v10146;

    // 0x141680b38: add r8, rdi
    r8 = t381;

    // 0x141680b3b: add r8, rax
    r8 = v10183;

    // 0x141680b42: add r8, r11
    r8 = v10191;

    // 0x141680b55: mov r11, r15
    r11 = v10051;

    // 0x141680b58: mov r14, r15
    r14 = v10051;

    // 0x141680b5b: or r11, r12
    r11 = v10019;

    // 0x141680b5e: or r11, rcx
    r11 = v10107;

    // 0x141680b61: imul r11, rax
    r11 = t382;

    // 0x141680b72: add rax, r11
    rax = t383;

    // 0x141680b75: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4701;

    // 0x141680b7c: or rdi, qword ptr [rbp - 0x148]
    rdi = t384;

    // 0x141680b83: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3044;

    // 0x141680b8a: mov r11, qword ptr [rbp - 0x128]
    r11 = v6829;

    // 0x141680b91: sub rsi, r11
    rsi = t385;

    // 0x141680b94: or rdi, qword ptr [rbp - 0x150]
    rdi = t386;

    // 0x141680b9b: mov rbx, qword ptr [rbp - 0x160]
    rbx = v2673;

    // 0x141680ba2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9658;

    // 0x141680bb5: setne al
    rax = t387;

    // 0x141680bb8: or al, byte ptr [rbp - 1]
    rax = t388;

    // 0x141680bbb: movzx r8d, al
    r8 = t389;

    // 0x141680bbf: and r8d, ecx
    r8 = t390;

    // 0x141680bc2: or r8d, r14d
    r8 = t390;

    // 0x141680bc5: mov rax, rsi
    rax = v10282;

    // 0x141680bc8: imul rax, r8
    rax = t391;

    // 0x141680bcc: add rax, r11
    rax = t392;

    // 0x141680bcf: mov rdx, rax
    rdx = v10379;

    // 0x141680bd6: mov r13, qword ptr [rbp - 0x138]
    r13 = v5728;

    // 0x141680bec: mov r14, rbx
    r14 = v10297;

    // 0x141680c07: mov r9, qword ptr [rbp - 0x48]
    r9 = v4996;

    // 0x141680c0b: mov r12, r9
    r12 = v10430;

    // 0x141680c0e: xor r12, r15
    r12 = t393;

    // 0x141680c11: imul r12, r15
    r12 = t394;

    // 0x141680c15: mov rcx, r12
    rcx = v10441;

    // 0x141680c18: shr rcx, 0x3c
    rcx = t395;

    // 0x141680c1c: mov rdi, r12
    rdi = v10441;

    // 0x141680c1f: shr rdi, 0x20
    rdi = t396;

    // 0x141680c23: shr rdi, cl
    rdi = t397;

    // 0x141680c3e: xor r9, rax
    r9 = t398;

    // 0x141680c41: imul r9, rax
    r9 = t399;

    // 0x141680c45: mov rcx, r9
    rcx = v10485;

    // 0x141680c48: shr rcx, 0x3c
    rcx = t400;

    // 0x141680c4c: mov rdx, r9
    rdx = v10485;

    // 0x141680c4f: shr rdx, 0x20
    rdx = t401;

    // 0x141680c53: shr rdx, cl
    rdx = t402;

    // 0x141680c56: xor r12d, edi
    r12 = t403;

    // 0x141680c59: imul r15d, r12d
    r15 = t404;

    // 0x141680c5d: xor r9d, edx
    r9 = t405;

    // 0x141680c60: imul eax, r9d
    rax = t406;

    // 0x141680c64: xor eax, r15d
    rax = t407;

    // 0x141680c67: mov rcx, r13
    rcx = v10396;

    // 0x141680c6a: add rcx, rsi
    rcx = v10472;

    // 0x141680c6d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8481;

    // 0x141680c75: add r11, rcx
    r11 = v10560;

    // 0x141680c78: sub rsi, rcx
    rsi = v10472;

    // 0x141680c7b: xor al, 0x74
    rax = t408;

    // 0x141680c7d: add al, 0x1d
    rax = t409;

    // 0x141680c7f: mov ecx, eax
    rcx = t410;

    // 0x141680c81: mov rax, r13
    rax = v10396;

    // 0x141680c86: add rax, rsi
    rax = v10572;

    // 0x141680c89: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6615;

    // 0x141680c91: add r11, rax
    r11 = v10617;

    // 0x141680c94: sub rsi, rax
    rsi = v10572;

    // 0x141680ca1: imul rcx, rdi
    rcx = t411;

    // 0x141680caf: add rbx, rcx
    rbx = t412;

    // 0x141680cb2: imul rbx, rdx
    rbx = t413;

    // 0x141680cb6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7941;

    // 0x141680cbd: add rdx, rsi
    rdx = v10657;

    // 0x141680cc0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8757;

    // 0x141680cc4: imul rdx, rdi
    rdx = v10659;

    // 0x141680cc8: mov r13, rdx
    r13 = v10669;

    // 0x141680ccb: sub rcx, rbx
    rcx = t414;

    // 0x141680cd8: add r15, rcx
    r15 = t415;

    // 0x141680cdb: imul r15, rdi
    r15 = v10685;

    // 0x141680cdf: sub rcx, r15
    rcx = t416;

    // 0x141680cec: add r12, rcx
    r12 = t417;

    // 0x141680cef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8911;

    // 0x141680cf7: mov r10, qword ptr [rbp - 0x40]
    r10 = v9074;

    // 0x141680cfb: or rdx, r10
    rdx = v10721;

    // 0x141680cfe: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3057;

    // 0x141680d02: add rdi, rsi
    rdi = v10629;

    // 0x141680d0c: mov r9, qword ptr [rbp - 0x158]
    r9 = v5151;

    // 0x141680d1a: add r9, rsi
    r9 = v10754;

    // 0x141680d24: add rsi, qword ptr [rbp - 0x168]
    rsi = v4758;

    // 0x141680d2b: add r11, r13
    r11 = v10673;

    // 0x141680d34: add r11, rdi
    r11 = v10787;

    // 0x141680d37: sub r9, rdi
    r9 = v10795;

    // 0x141680d3a: sub rsi, rdi
    rsi = v10803;

    // 0x141680d3d: mov r13, qword ptr [rbp - 0x10]
    r13 = v9406;

    // 0x141680d45: add r11, r9
    r11 = v10811;

    // 0x141680d48: sub rsi, r9
    rsi = v10827;

    // 0x141680d4b: mov rax, qword ptr [rbp - 0x70]
    rax = v9447;

    // 0x141680d53: add rsi, r11
    rsi = v10841;

    // 0x141680d5d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2918;

    // 0x141680d64: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3096;

    // 0x141680d6b: sub rdx, rsi
    rdx = t418;

    // 0x141680d78: add rdi, rdx
    rdi = t419;

    // 0x141680d7b: imul rdi, qword ptr [rbp - 0x80]
    rdi = t420;

    // 0x141680d80: sub rdx, rdi
    rdx = t421;

    // 0x141680d83: mov r11, rdx
    r11 = v10908;

    // 0x141680d90: add rdx, r11
    rdx = t422;

    // 0x141680d93: mov r9, qword ptr [rbp - 0x68]
    r9 = v9905;

    // 0x141680d9e: sub r9, rdi
    r9 = t423;

    // 0x141680da1: sub r9, rdx
    r9 = v10942;

    // 0x141680dae: add rsi, r9
    rsi = t424;

    // 0x141680db1: mov r9, qword ptr [rbp - 0x88]
    r9 = v4363;

    // 0x141680db8: add r9, qword ptr [rbp - 0xf0]
    r9 = t425;

    // 0x141680dbf: sub r9, rdi
    r9 = t426;

    // 0x141680dc2: add rdi, qword ptr [rbp - 0xc0]
    rdi = t427;

    // 0x141680dc9: sub r9, rdx
    r9 = v10978;

    // 0x141680dcc: add rdi, rdx
    rdi = v10986;

    // 0x141680dd3: sub r9, rsi
    r9 = v10994;

    // 0x141680dd6: add rdi, rsi
    rdi = v11002;

    // 0x141680ddd: add rdi, r9
    rdi = v11022;

    // 0x141680de7: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3109;

    // 0x141680dee: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6704;

    // 0x141680df5: sub rdx, rsi
    rdx = t428;

    // 0x141680df8: imul rdx, r8
    rdx = t429;

    // 0x141680dfc: add rdx, rsi
    rdx = t430;

    // 0x141680e10: add rdx, qword ptr [rbp - 0x98]
    rdx = t431;

    // 0x141680e17: mov r8, qword ptr [rbp - 0x18]
    r8 = v8481;

    // 0x141680e1b: imul rdx, r8
    rdx = t432;

    // 0x141680e29: sub rsi, rdx
    rsi = t433;

    // 0x141680e30: mov r9, r10
    r9 = v10721;

    // 0x141680e33: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9518;

    // 0x141680e3a: sub rdi, rdx
    rdi = t434;

    // 0x141680e3d: sub rdi, rsi
    rdi = v11122;

    // 0x141680e40: mov r10, rdi
    r10 = v11130;

    // 0x141680e4d: add rdi, r10
    rdi = t435;

    // 0x141680e50: add rdx, qword ptr [rbp - 0x100]
    rdx = t436;

    // 0x141680e57: add rdx, rsi
    rdx = v11150;

    // 0x141680e64: add rsi, rdx
    rsi = t437;

    // 0x141680e6b: add rsi, rdi
    rsi = v11168;

    // 0x141680e7f: imul rdx, r8
    rdx = t438;

    // 0x141680e83: sub rcx, r12
    rcx = v10697;

    // 0x141680e86: mov rsi, r9
    rsi = v11118;

    // 0x141680e8d: sub rcx, rsi
    rcx = v11205;

    // 0x141680e90: mov r8, rsi
    r8 = v11215;

    // 0x141680e9d: add rsi, rcx
    rsi = t439;

    // 0x141680ea5: sub rcx, rsi
    rcx = v11219;

    // 0x141680eb2: add rdi, rcx
    rdi = t440;

    // 0x141680eb9: add rdx, qword ptr [rbp - 0xf8]
    rdx = t441;

    // 0x141680ec0: add rdx, rbx
    rdx = t442;

    // 0x141680ec3: add rdx, r15
    rdx = t443;

    // 0x141680ec6: add rdx, r12
    rdx = v11281;

    // 0x141680ec9: add rdx, r8
    rdx = v11289;

    // 0x141680ecc: add rdx, rsi
    rdx = v11297;

    // 0x141680ecf: add rdx, rdi
    rdx = v11305;

    // 0x141680edc: add rax, rdx
    rax = t444;

    // 0x141680edf: add rax, qword ptr [rbp - 0x30]
    rax = t445;

    // 0x141680ee3: mov r12, r14
    r12 = v10420;

    // 0x141680eed: pop rbp
    rbp = v2057;

    // 0x14049b01a: mov rsp, r12
    rsp = v11339;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10057;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10203;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10261;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v10387;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10863;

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
    rbx = v11034;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11069;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049b02a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t446;
    *(uint8_t*)0x7fff001fee4e = t447;
    *(uint8_t*)0x7fff001fee4d = t448;
    *(uint8_t*)0x7fff001fee4c = t449;
    *(uint8_t*)0x7fff001fee4b = t450;
    *(uint8_t*)0x7fff001fee4a = t451;
    *(uint8_t*)0x7fff001fee49 = t452;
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
    *(uint8_t*)0x7fff001fee77 = t453;
    *(uint8_t*)0x7fff001fee76 = t454;
    *(uint8_t*)0x7fff001fee75 = t455;
    *(uint8_t*)0x7fff001fee74 = t456;
    *(uint8_t*)0x7fff001fee73 = t457;
    *(uint8_t*)0x7fff001fee72 = t458;
    *(uint8_t*)0x7fff001fee71 = t459;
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
    *(uint8_t*)0x7fff001fee97 = t460;
    *(uint8_t*)0x7fff001fee96 = t461;
    *(uint8_t*)0x7fff001fee95 = t462;
    *(uint8_t*)0x7fff001fee94 = t463;
    *(uint8_t*)0x7fff001fee93 = t464;
    *(uint8_t*)0x7fff001fee92 = t465;
    *(uint8_t*)0x7fff001fee91 = t466;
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
    *(uint8_t*)0x7fff001feecf = t467;
    *(uint8_t*)0x7fff001feece = t468;
    *(uint8_t*)0x7fff001feecd = t469;
    *(uint8_t*)0x7fff001feecc = t470;
    *(uint8_t*)0x7fff001feecb = t471;
    *(uint8_t*)0x7fff001feeca = t472;
    *(uint8_t*)0x7fff001feec9 = t473;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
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
    *(uint8_t*)0x7fff001fef2f = t481;
    *(uint8_t*)0x7fff001fef2e = t482;
    *(uint8_t*)0x7fff001fef2d = t483;
    *(uint8_t*)0x7fff001fef2c = t484;
    *(uint8_t*)0x7fff001fef2b = t485;
    *(uint8_t*)0x7fff001fef2a = t486;
    *(uint8_t*)0x7fff001fef29 = t487;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t488;
    *(uint8_t*)0x7fff001fef3e = t489;
    *(uint8_t*)0x7fff001fef3d = t490;
    *(uint8_t*)0x7fff001fef3c = t491;
    *(uint8_t*)0x7fff001fef3b = t492;
    *(uint8_t*)0x7fff001fef3a = t493;
    *(uint8_t*)0x7fff001fef39 = t494;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t495;
    *(uint8_t*)0x7fff001fef46 = t496;
    *(uint8_t*)0x7fff001fef45 = t497;
    *(uint8_t*)0x7fff001fef44 = t498;
    *(uint8_t*)0x7fff001fef43 = t499;
    *(uint8_t*)0x7fff001fef42 = t500;
    *(uint8_t*)0x7fff001fef41 = t501;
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
    *(uint8_t*)0x7fff001fef67 = t502;
    *(uint8_t*)0x7fff001fef66 = t503;
    *(uint8_t*)0x7fff001fef65 = t504;
    *(uint8_t*)0x7fff001fef64 = t505;
    *(uint8_t*)0x7fff001fef63 = t506;
    *(uint8_t*)0x7fff001fef62 = t507;
    *(uint8_t*)0x7fff001fef61 = t508;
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
    *(uint8_t*)0x7fff001fef97 = t509;
    *(uint8_t*)0x7fff001fef96 = t510;
    *(uint8_t*)0x7fff001fef95 = t511;
    *(uint8_t*)0x7fff001fef94 = t512;
    *(uint8_t*)0x7fff001fef93 = t513;
    *(uint8_t*)0x7fff001fef92 = t514;
    *(uint8_t*)0x7fff001fef91 = t515;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t516;
    *(uint8_t*)0x7fff001fef9e = t517;
    *(uint8_t*)0x7fff001fef9d = t518;
    *(uint8_t*)0x7fff001fef9c = t519;
    *(uint8_t*)0x7fff001fef9b = t520;
    *(uint8_t*)0x7fff001fef9a = t521;
    *(uint8_t*)0x7fff001fef99 = t522;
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
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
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

    // 0x1403b5823: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f33275: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f33286: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14167f52e: push rbp
    *(uint8_t*)0x7fff001fee37 = t502;
    *(uint8_t*)0x7fff001fee36 = t503;
    *(uint8_t*)0x7fff001fee35 = t504;
    *(uint8_t*)0x7fff001fee34 = t505;
    *(uint8_t*)0x7fff001fee33 = t506;
    *(uint8_t*)0x7fff001fee32 = t507;
    *(uint8_t*)0x7fff001fee31 = t508;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14167f53d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x85;
    *(uint8_t*)0x7fff001fed36 = 0x54;
    *(uint8_t*)0x7fff001fed35 = 0x2b;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0x52;
    *(uint8_t*)0x7fff001fed32 = 0x86;
    *(uint8_t*)0x7fff001fed31 = 0xa5;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14167f556: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfe4cc94d2e80cf91;

    // 0x14167f559: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14167f56a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfe4cc94d2e80cf92;

    // 0x14167f586: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x58;
    *(uint8_t*)0x7fff001fede6 = 0x59;
    *(uint8_t*)0x7fff001fede5 = 0x1f;
    *(uint8_t*)0x7fff001fede4 = 0xbe;
    *(uint8_t*)0x7fff001fede3 = 0xfb;
    *(uint8_t*)0x7fff001fede2 = 0x2;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x14167f594: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2840;

    // 0x14167f5c2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xa8;
    *(uint8_t*)0x7fff001fed4e = 0xb;
    *(uint8_t*)0x7fff001fed4d = 0x83;
    *(uint8_t*)0x7fff001fed4c = 0x5e;
    *(uint8_t*)0x7fff001fed4b = 0x1f;
    *(uint8_t*)0x7fff001fed4a = 0xed;
    *(uint8_t*)0x7fff001fed49 = 0xba;
    *(uint64_t*)0x7fff001fed48 = v2918;

    // 0x14167f5d6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x45;
    *(uint8_t*)0x7fff001fed46 = 0x28;
    *(uint8_t*)0x7fff001fed45 = 0x37;
    *(uint8_t*)0x7fff001fed44 = 0x37;
    *(uint8_t*)0x7fff001fed43 = 0xcc;
    *(uint8_t*)0x7fff001fed42 = 0xc9;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v2939;

    // 0x14167f5e5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t530;
    *(uint8_t*)0x7fff001fed76 = t531;
    *(uint8_t*)0x7fff001fed75 = t532;
    *(uint8_t*)0x7fff001fed74 = t533;
    *(uint8_t*)0x7fff001fed73 = t534;
    *(uint8_t*)0x7fff001fed72 = t535;
    *(uint8_t*)0x7fff001fed71 = t536;
    *(uint64_t*)0x7fff001fed70 = v2960;

    // 0x14167f5f1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t537;
    *(uint8_t*)0x7fff001fedce = t538;
    *(uint8_t*)0x7fff001fedcd = t539;
    *(uint8_t*)0x7fff001fedcc = t540;
    *(uint8_t*)0x7fff001fedcb = t541;
    *(uint8_t*)0x7fff001fedca = t542;
    *(uint8_t*)0x7fff001fedc9 = t543;
    *(uint64_t*)0x7fff001fedc8 = v2979;

    // 0x14167f5fa: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v2992;

    // 0x14167f606: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t544;
    *(uint8_t*)0x7fff001fedbe = t545;
    *(uint8_t*)0x7fff001fedbd = t546;
    *(uint8_t*)0x7fff001fedbc = t547;
    *(uint8_t*)0x7fff001fedbb = t548;
    *(uint8_t*)0x7fff001fedba = t549;
    *(uint8_t*)0x7fff001fedb9 = t550;
    *(uint64_t*)0x7fff001fedb8 = v3005;

    // 0x14167f612: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t551;
    *(uint8_t*)0x7fff001fed7e = t552;
    *(uint8_t*)0x7fff001fed7d = t553;
    *(uint8_t*)0x7fff001fed7c = t554;
    *(uint8_t*)0x7fff001fed7b = t555;
    *(uint8_t*)0x7fff001fed7a = t556;
    *(uint8_t*)0x7fff001fed79 = t557;
    *(uint64_t*)0x7fff001fed78 = v3018;

    // 0x14167f621: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3031;

    // 0x14167f630: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t558;
    *(uint8_t*)0x7fff001fecc6 = t559;
    *(uint8_t*)0x7fff001fecc5 = t560;
    *(uint8_t*)0x7fff001fecc4 = t561;
    *(uint8_t*)0x7fff001fecc3 = t562;
    *(uint8_t*)0x7fff001fecc2 = t563;
    *(uint8_t*)0x7fff001fecc1 = t564;
    *(uint64_t*)0x7fff001fecc0 = v3044;

    // 0x14167f63f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3057;

    // 0x14167f64b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t565;
    *(uint8_t*)0x7fff001fed86 = t566;
    *(uint8_t*)0x7fff001fed85 = t567;
    *(uint8_t*)0x7fff001fed84 = t568;
    *(uint8_t*)0x7fff001fed83 = t569;
    *(uint8_t*)0x7fff001fed82 = t570;
    *(uint8_t*)0x7fff001fed81 = t571;
    *(uint64_t*)0x7fff001fed80 = v3070;

    // 0x14167f65a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t572;
    *(uint8_t*)0x7fff001fedc6 = t573;
    *(uint8_t*)0x7fff001fedc5 = t574;
    *(uint8_t*)0x7fff001fedc4 = t575;
    *(uint8_t*)0x7fff001fedc3 = t576;
    *(uint8_t*)0x7fff001fedc2 = t577;
    *(uint8_t*)0x7fff001fedc1 = t578;
    *(uint64_t*)0x7fff001fedc0 = v3083;

    // 0x14167f666: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t579;
    *(uint8_t*)0x7fff001fed6e = t580;
    *(uint8_t*)0x7fff001fed6d = t581;
    *(uint8_t*)0x7fff001fed6c = t582;
    *(uint8_t*)0x7fff001fed6b = t583;
    *(uint8_t*)0x7fff001fed6a = t584;
    *(uint8_t*)0x7fff001fed69 = t585;
    *(uint64_t*)0x7fff001fed68 = v3096;

    // 0x14167f675: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t586;
    *(uint8_t*)0x7fff001fecbe = t587;
    *(uint8_t*)0x7fff001fecbd = t588;
    *(uint8_t*)0x7fff001fecbc = t589;
    *(uint8_t*)0x7fff001fecbb = t590;
    *(uint8_t*)0x7fff001fecba = t591;
    *(uint8_t*)0x7fff001fecb9 = t592;
    *(uint64_t*)0x7fff001fecb8 = v3109;

    // 0x14167f697: lea r10d, [rax + rsi]
    *(bytes<0>*)<sym> = t593;

    // 0x14167f69b: and r10d, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x14167f6b4: cmp edi, r10d
    *(bytes<0>*)<sym> = t595;

    // 0x14167f6bb: lea r11d, [r8 + rdx]
    *(bytes<0>*)<sym> = t596;

    // 0x14167f6cc: and r14d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x14167f6dd: cmp ebx, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x14167f6e3: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t597;

    // 0x14167f6f7: movzx eax, r8b
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x14167f743: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2838;

    // 0x14167f754: lea r11d, [rax + rsi]
    *(bytes<0>*)<sym> = t593;

    // 0x14167f758: and r11d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x14167f770: cmp ebx, r11d
    *(bytes<0>*)<sym> = t602;

    // 0x14167f776: add edx, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x14167f78a: and ebx, r10d
    *(bytes<0>*)<sym> = t604;

    // 0x14167f78d: cmp r8d, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x14167f793: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t604;

    // 0x14167f7a2: movzx eax, cl
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x14167f7b2: imul edx, dword ptr [rbp - 0x68], 0x64d921d9
    *(bytes<0>*)<sym> = t608;

    // 0x14167f7c2: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3365;

    // 0x14167f7cb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3581;

    // 0x14167f7d7: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3632;

    // 0x14167f7e7: and r9d, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x14167f7ea: and edi, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x14167f7ed: and eax, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x14167f7fb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t610;
    *(uint8_t*)0x7fff001fedb6 = t611;
    *(uint8_t*)0x7fff001fedb5 = t612;
    *(uint8_t*)0x7fff001fedb4 = t613;
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint64_t*)0x7fff001fedb0 = v3649;

    // 0x14167f7ff: shr esi, 0xa
    *(bytes<0>*)<sym> = t617;

    // 0x14167f805: and esi, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x14167f811: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f81c: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f831: shl ebx, 0xa
    *(bytes<0>*)<sym> = t619;

    // 0x14167f834: or ebx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x14167f836: and r10d, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x14167f839: and r11d, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x14167f843: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3824;

    // 0x14167f84d: shr r9d, 0x14
    *(bytes<0>*)<sym> = t621;

    // 0x14167f854: and r9d, r8d
    *(bytes<0>*)<sym> = t622;

    // 0x14167f85e: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14167f864: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f871: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f883: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x14167f88d: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f895: mov dword ptr [rbp - 0x40], r15d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14167f8a0: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f8b7: and r10d, r8d
    *(bytes<0>*)<sym> = t622;

    // 0x14167f8bf: and r8d, eax
    *(bytes<0>*)<sym> = t623;

    // 0x14167f8c2: shl eax, 0x14
    *(bytes<0>*)<sym> = t624;

    // 0x14167f8c5: and ebx, 0xfffff
    *(bytes<0>*)<sym> = t625;

    // 0x14167f8cb: or ebx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x14167f8d9: shr eax, 0x1e
    *(bytes<0>*)<sym> = t627;

    // 0x14167f8e4: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4111;

    // 0x14167f8e8: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f8fc: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f90b: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f91f: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167f938: movzx eax, al
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x14167f93b: shl eax, 0x1e
    *(bytes<0>*)<sym> = t630;

    // 0x14167f93e: and ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t631;

    // 0x14167f944: or ebx, eax
    *(bytes<0>*)<sym> = t632;

    // 0x14167f96b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4324;

    // 0x14167f9fc: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t633;
    *(uint8_t*)0x7fff001fedae = t634;
    *(uint8_t*)0x7fff001fedad = t635;
    *(uint8_t*)0x7fff001fedac = t636;
    *(uint8_t*)0x7fff001fedab = t637;
    *(uint8_t*)0x7fff001fedaa = t638;
    *(uint8_t*)0x7fff001feda9 = t639;
    *(uint64_t*)0x7fff001feda8 = v4363;

    // 0x14167fa2b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t640;
    *(uint8_t*)0x7fff001fecee = t641;
    *(uint8_t*)0x7fff001feced = t642;
    *(uint8_t*)0x7fff001fecec = t643;
    *(uint8_t*)0x7fff001feceb = t644;
    *(uint8_t*)0x7fff001fecea = t645;
    *(uint8_t*)0x7fff001fece9 = t646;
    *(uint64_t*)0x7fff001fece8 = v4535;

    // 0x14167fa3c: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t647;
    *(uint8_t*)0x7fff001fedf6 = t648;
    *(uint8_t*)0x7fff001fedf5 = t649;
    *(uint8_t*)0x7fff001fedf4 = t650;
    *(uint8_t*)0x7fff001fedf3 = t651;
    *(uint8_t*)0x7fff001fedf2 = t652;
    *(uint8_t*)0x7fff001fedf1 = t653;
    *(uint64_t*)0x7fff001fedf0 = v4480;

    // 0x14167fa4d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t654;
    *(uint8_t*)0x7fff001fece6 = t655;
    *(uint8_t*)0x7fff001fece5 = t656;
    *(uint8_t*)0x7fff001fece4 = t657;
    *(uint8_t*)0x7fff001fece3 = t658;
    *(uint8_t*)0x7fff001fece2 = t659;
    *(uint8_t*)0x7fff001fece1 = t660;
    *(uint64_t*)0x7fff001fece0 = v4586;

    // 0x14167fa92: mov dword ptr [rcx + r13], ebx
    *(uint8_t*)0x7fff001feda3 = t661;
    *(uint8_t*)0x7fff001feda2 = t662;
    *(uint8_t*)0x7fff001feda1 = t663;
    *(uint32_t*)0x7fff001feda0 = v4299;

    // 0x14167faad: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t664;
    *(uint8_t*)0x7fff001fecf6 = t665;
    *(uint8_t*)0x7fff001fecf5 = t666;
    *(uint8_t*)0x7fff001fecf4 = t667;
    *(uint8_t*)0x7fff001fecf3 = t668;
    *(uint8_t*)0x7fff001fecf2 = t669;
    *(uint8_t*)0x7fff001fecf1 = t670;
    *(uint64_t*)0x7fff001fecf0 = v4701;

    // 0x14167fabc: and ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x14167fac5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t672;
    *(uint8_t*)0x7fff001fee26 = t673;
    *(uint8_t*)0x7fff001fee25 = t674;
    *(uint8_t*)0x7fff001fee24 = t675;
    *(uint8_t*)0x7fff001fee23 = t676;
    *(uint8_t*)0x7fff001fee22 = t677;
    *(uint8_t*)0x7fff001fee21 = t678;
    *(uint64_t*)0x7fff001fee20 = v4724;

    // 0x14167fae4: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4758;

    // 0x14167faeb: mov qword ptr [rcx + r13], rdx
    *(uint64_t*)0x7fff001feda0 = v4758;

    // 0x14167fb21: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001feda0 = v4829;

    // 0x14167fb3e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x29cf5754539679ae;

    // 0x14167fb69: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4868;

    // 0x14167fbc4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t679;
    *(uint8_t*)0x7fff001fedd6 = t680;
    *(uint8_t*)0x7fff001fedd5 = t681;
    *(uint8_t*)0x7fff001fedd4 = t682;
    *(uint8_t*)0x7fff001fedd3 = t683;
    *(uint8_t*)0x7fff001fedd2 = t684;
    *(uint8_t*)0x7fff001fedd1 = t685;
    *(uint64_t*)0x7fff001fedd0 = v5002;

    // 0x14167fbdd: add edi, edx
    *(bytes<0>*)<sym> = t686;

    // 0x14167fbe1: cmp rcx, rsi
    *(bytes<0>*)<sym> = t687;

    // 0x14167fbf2: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t688;

    // 0x14167fbf6: adc eax, edi
    *(bytes<0>*)<sym> = t689;

    // 0x14167fc2c: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v5151;

    // 0x14167fc3d: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x14;

    // 0x14167fc55: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fceb: add eax, edx
    *(bytes<0>*)<sym> = t686;

    // 0x14167fced: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t690;
    *(uint8_t*)0x7fff001fedee = t691;
    *(uint8_t*)0x7fff001feded = t692;
    *(uint8_t*)0x7fff001fedec = t693;
    *(uint8_t*)0x7fff001fedeb = t694;
    *(uint8_t*)0x7fff001fedea = t695;
    *(uint8_t*)0x7fff001fede9 = t696;
    *(uint64_t*)0x7fff001fede8 = v4996;

    // 0x14167fd04: cmp qword ptr [rbp - 0x60], rcx
    *(bytes<0>*)<sym> = t697;

    // 0x14167fd16: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t698;

    // 0x14167fd1a: adc edx, eax
    *(bytes<0>*)<sym> = t699;

    // 0x14167fd23: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t700;
    *(uint8_t*)0x7fff001fee0e = t701;
    *(uint8_t*)0x7fff001fee0d = t702;
    *(uint8_t*)0x7fff001fee0c = t703;
    *(uint8_t*)0x7fff001fee0b = t704;
    *(uint8_t*)0x7fff001fee0a = t705;
    *(uint8_t*)0x7fff001fee09 = t706;
    *(uint64_t*)0x7fff001fee08 = v5523;

    // 0x14167fd35: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t707;
    *(uint8_t*)0x7fff001fed8e = t708;
    *(uint8_t*)0x7fff001fed8d = t709;
    *(uint8_t*)0x7fff001fed8c = t710;
    *(uint8_t*)0x7fff001fed8b = t711;
    *(uint8_t*)0x7fff001fed8a = t712;
    *(uint8_t*)0x7fff001fed89 = t713;
    *(uint64_t*)0x7fff001fed88 = v5551;

    // 0x14167fd63: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x14;

    // 0x14167fd77: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fde2: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fded: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fe18: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5728;

    // 0x14167fe37: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fe3f: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fe4d: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fe5d: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fe8e: cmp bl, 0xf
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167fe99: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167ff87: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t714;
    *(uint8_t*)0x7fff001fed16 = t715;
    *(uint8_t*)0x7fff001fed15 = t716;
    *(uint8_t*)0x7fff001fed14 = t717;
    *(uint8_t*)0x7fff001fed13 = t718;
    *(uint8_t*)0x7fff001fed12 = t719;
    *(uint8_t*)0x7fff001fed11 = t720;
    *(uint64_t*)0x7fff001fed10 = v6379;

    // 0x14167ffa0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t721;
    *(uint8_t*)0x7fff001fed06 = t722;
    *(uint8_t*)0x7fff001fed05 = t723;
    *(uint8_t*)0x7fff001fed04 = t724;
    *(uint8_t*)0x7fff001fed03 = t725;
    *(uint8_t*)0x7fff001fed02 = t726;
    *(uint8_t*)0x7fff001fed01 = t727;
    *(uint64_t*)0x7fff001fed00 = v6475;

    // 0x14167fff9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t728;
    *(uint8_t*)0x7fff001fed8e = t729;
    *(uint8_t*)0x7fff001fed8d = t730;
    *(uint8_t*)0x7fff001fed8c = t731;
    *(uint8_t*)0x7fff001fed8b = t732;
    *(uint8_t*)0x7fff001fed8a = t733;
    *(uint8_t*)0x7fff001fed89 = t734;
    *(uint64_t*)0x7fff001fed88 = v6571;

    // 0x141680008: and eax, esi
    *(bytes<0>*)<sym> = t735;

    // 0x141680065: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v6704;

    // 0x1416800cd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v6829;

    // 0x1416800f5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t736;
    *(uint8_t*)0x7fff001fee0e = t737;
    *(uint8_t*)0x7fff001fee0d = t738;
    *(uint8_t*)0x7fff001fee0c = t739;
    *(uint8_t*)0x7fff001fee0b = t740;
    *(uint8_t*)0x7fff001fee0a = t741;
    *(uint8_t*)0x7fff001fee09 = t742;
    *(uint64_t*)0x7fff001fee08 = v6615;

    // 0x14168010a: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t743;
    *(uint8_t*)0x7fff001fed96 = t744;
    *(uint8_t*)0x7fff001fed95 = t745;
    *(uint8_t*)0x7fff001fed94 = t746;
    *(uint8_t*)0x7fff001fed93 = t747;
    *(uint8_t*)0x7fff001fed92 = t748;
    *(uint8_t*)0x7fff001fed91 = t749;
    *(uint64_t*)0x7fff001fed90 = v6900;

    // 0x14168017c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t750;
    *(uint8_t*)0x7fff001fed1e = t751;
    *(uint8_t*)0x7fff001fed1d = t752;
    *(uint8_t*)0x7fff001fed1c = t753;
    *(uint8_t*)0x7fff001fed1b = t754;
    *(uint8_t*)0x7fff001fed1a = t755;
    *(uint8_t*)0x7fff001fed19 = t756;
    *(uint64_t*)0x7fff001fed18 = v7018;

    // 0x1416801df: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7123;

    // 0x141680209: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7186;

    // 0x14168021a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7203;

    // 0x14168022e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7223;

    // 0x141680276: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168027e: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141680286: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14168028f: mov dword ptr [rbp - 0xd4], r12d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1416802b4: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x17;
    *(uint8_t*)0x7fff001fed65 = 0xdd;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint32_t*)0x7fff001fed64 = 0x17ddf5;

    // 0x1416802bc: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416802d3: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168031a: cmp qword ptr [rbp - 0x110], r13
    *(bytes<0>*)<sym> = v7123;

    // 0x141680324: cmp rax, r13
    *(bytes<0>*)<sym> = v7241;

    // 0x14168033c: mov qword ptr [r9 + r8], r13
    *(uint8_t*)0x7fff001feda7 = t757;
    *(uint8_t*)0x7fff001feda6 = t758;
    *(uint8_t*)0x7fff001feda5 = t759;
    *(uint8_t*)0x7fff001feda4 = t760;
    *(uint8_t*)0x7fff001feda3 = t761;
    *(uint8_t*)0x7fff001feda2 = t762;
    *(uint8_t*)0x7fff001feda1 = t763;
    *(uint64_t*)0x7fff001feda0 = v7623;

    // 0x141680358: cmp dword ptr [rbp - 0xcc], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141680370: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416803c4: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416803d2: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416803dd: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416803ee: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141680410: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa8;
    *(uint8_t*)0x7fff001fed96 = 0x8d;
    *(uint8_t*)0x7fff001fed95 = 0x56;
    *(uint8_t*)0x7fff001fed94 = 0xfb;
    *(uint8_t*)0x7fff001fed93 = 0xbe;
    *(uint8_t*)0x7fff001fed92 = 0xa7;
    *(uint8_t*)0x7fff001fed91 = 0x85;
    *(uint64_t*)0x7fff001fed90 = v7941;

    // 0x141680555: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t764;
    *(uint8_t*)0x7fff001fed9e = t765;
    *(uint8_t*)0x7fff001fed9d = t766;
    *(uint8_t*)0x7fff001fed9c = t767;
    *(uint8_t*)0x7fff001fed9b = t768;
    *(uint8_t*)0x7fff001fed9a = t769;
    *(uint8_t*)0x7fff001fed99 = t770;
    *(uint64_t*)0x7fff001fed98 = v8302;

    // 0x1416805ae: cmp r9, rax
    *(bytes<0>*)<sym> = t771;

    // 0x1416805eb: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0xa8;
    *(uint8_t*)0x7fff001ff00e = 0x8d;
    *(uint8_t*)0x7fff001ff00d = 0x56;
    *(uint8_t*)0x7fff001ff00c = 0xfb;
    *(uint8_t*)0x7fff001ff00b = 0xbe;
    *(uint8_t*)0x7fff001ff00a = 0xa7;
    *(uint8_t*)0x7fff001ff009 = 0x85;
    *(uint64_t*)0x7fff001ff008 = v8096;

    // 0x1416805ef: and r10d, edi
    *(bytes<0>*)<sym> = t772;

    // 0x1416805f2: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t773;
    *(uint8_t*)0x7fff001fee1e = t774;
    *(uint8_t*)0x7fff001fee1d = t775;
    *(uint8_t*)0x7fff001fee1c = t776;
    *(uint8_t*)0x7fff001fee1b = t777;
    *(uint8_t*)0x7fff001fee1a = t778;
    *(uint8_t*)0x7fff001fee19 = t779;
    *(uint64_t*)0x7fff001fee18 = v8481;

    // 0x1416806df: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8757;

    // 0x14168072b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ba15c2a732539c8;

    // 0x141680760: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8911;

    // 0x1416807da: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9074;

    // 0x1416808f3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9406;

    // 0x14168090f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9447;

    // 0x141680942: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t780;
    *(uint8_t*)0x7fff001fed7e = t781;
    *(uint8_t*)0x7fff001fed7d = t782;
    *(uint8_t*)0x7fff001fed7c = t783;
    *(uint8_t*)0x7fff001fed7b = t784;
    *(uint8_t*)0x7fff001fed7a = t785;
    *(uint8_t*)0x7fff001fed79 = t786;
    *(uint64_t*)0x7fff001fed78 = v9518;

    // 0x14168097b: shl eax, cl
    *(bytes<0>*)<sym> = t787;

    // 0x14168097d: xor eax, esi
    *(bytes<0>*)<sym> = t788;

    // 0x14168098b: shr r8d, cl
    *(bytes<0>*)<sym> = t789;

    // 0x141680995: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t790;
    *(uint8_t*)0x7fff001fee06 = t791;
    *(uint8_t*)0x7fff001fee05 = t792;
    *(uint8_t*)0x7fff001fee04 = t793;
    *(uint8_t*)0x7fff001fee03 = t794;
    *(uint8_t*)0x7fff001fee02 = t795;
    *(uint8_t*)0x7fff001fee01 = t796;
    *(uint64_t*)0x7fff001fee00 = v9658;

    // 0x141680999: xor r8d, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1416809e3: shl r14d, cl
    *(bytes<0>*)<sym> = t798;

    // 0x1416809f3: xor r14d, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x141680a07: imul r14d, r8d
    *(bytes<0>*)<sym> = t800;

    // 0x141680a75: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x4c;
    *(uint8_t*)0x7fff001fedce = 0x49;
    *(uint8_t*)0x7fff001fedcd = 0xfb;
    *(uint8_t*)0x7fff001fedcc = 0xd1;
    *(uint8_t*)0x7fff001fedcb = 0xad;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0x82;
    *(uint64_t*)0x7fff001fedc8 = v9905;

    // 0x141680ae7: movzx ecx, cl
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x141680aed: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t803;
    *(uint8_t*)0x7fff001fedb6 = t804;
    *(uint8_t*)0x7fff001fedb5 = t805;
    *(uint8_t*)0x7fff001fedb4 = t806;
    *(uint8_t*)0x7fff001fedb3 = t807;
    *(uint8_t*)0x7fff001fedb2 = t808;
    *(uint8_t*)0x7fff001fedb1 = t809;
    *(uint64_t*)0x7fff001fedb0 = v10089;

    // 0x141680b31: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xba;
    *(uint8_t*)0x7fff001fed76 = 0xd7;
    *(uint8_t*)0x7fff001fed75 = 0xc8;
    *(uint8_t*)0x7fff001fed74 = 0xc8;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0x36;
    *(uint8_t*)0x7fff001fed71 = 0xd5;
    *(uint64_t*)0x7fff001fed70 = v10164;

    // 0x141680ba6: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t810;
    *(uint8_t*)0x7fff001fee46 = t811;
    *(uint8_t*)0x7fff001fee45 = t812;
    *(uint8_t*)0x7fff001fee44 = t813;
    *(uint8_t*)0x7fff001fee43 = t814;
    *(uint8_t*)0x7fff001fee42 = t815;
    *(uint8_t*)0x7fff001fee41 = t816;
    *(uint64_t*)0x7fff001fee40 = v10299;

    // 0x141680ba9: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t817;
    *(uint8_t*)0x7fff001fee4e = t818;
    *(uint8_t*)0x7fff001fee4d = t819;
    *(uint8_t*)0x7fff001fee4c = t820;
    *(uint8_t*)0x7fff001fee4b = t821;
    *(uint8_t*)0x7fff001fee4a = t822;
    *(uint8_t*)0x7fff001fee49 = t823;
    *(uint64_t*)0x7fff001fee48 = v10057;

    // 0x141680bad: mov qword ptr [rbx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t824;
    *(uint8_t*)0x7fff001fee76 = t825;
    *(uint8_t*)0x7fff001fee75 = t826;
    *(uint8_t*)0x7fff001fee74 = t827;
    *(uint8_t*)0x7fff001fee73 = t828;
    *(uint8_t*)0x7fff001fee72 = t829;
    *(uint8_t*)0x7fff001fee71 = t830;
    *(uint64_t*)0x7fff001fee70 = v10203;

    // 0x141680bb1: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t831;
    *(uint8_t*)0x7fff001fee8e = t832;
    *(uint8_t*)0x7fff001fee8d = t833;
    *(uint8_t*)0x7fff001fee8c = t834;
    *(uint8_t*)0x7fff001fee8b = t835;
    *(uint8_t*)0x7fff001fee8a = t836;
    *(uint8_t*)0x7fff001fee89 = t837;
    *(uint64_t*)0x7fff001fee88 = v10261;

    // 0x141680bbb: movzx r8d, al
    *(bytes<0>*)<sym> = t838;
    *(bytes<0>*)<sym> = t839;

    // 0x141680bbf: and r8d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x141680be5: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t841;
    *(uint8_t*)0x7fff001fef2e = t842;
    *(uint8_t*)0x7fff001fef2d = t843;
    *(uint8_t*)0x7fff001fef2c = t844;
    *(uint8_t*)0x7fff001fef2b = t845;
    *(uint8_t*)0x7fff001fef2a = t846;
    *(uint8_t*)0x7fff001fef29 = t847;
    *(uint64_t*)0x7fff001fef28 = v10387;

    // 0x141680c56: xor r12d, edi
    *(bytes<0>*)<sym> = t848;

    // 0x141680c59: imul r15d, r12d
    *(bytes<0>*)<sym> = t849;

    // 0x141680c5d: xor r9d, edx
    *(bytes<0>*)<sym> = t850;

    // 0x141680c60: imul eax, r9d
    *(bytes<0>*)<sym> = t851;

    // 0x141680c64: xor eax, r15d
    *(bytes<0>*)<sym> = t852;

    // 0x141680c7f: mov ecx, eax
    *(bytes<0>*)<sym> = t853;

    // 0x141680d56: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xa8;
    *(uint8_t*)0x7fff001fef36 = 0x8d;
    *(uint8_t*)0x7fff001fef35 = 0x56;
    *(uint8_t*)0x7fff001fef34 = 0xfb;
    *(uint8_t*)0x7fff001fef33 = 0xbe;
    *(uint8_t*)0x7fff001fef32 = 0xa7;
    *(uint8_t*)0x7fff001fef31 = 0x85;
    *(uint64_t*)0x7fff001fef30 = v10863;

    // 0x141680de0: mov qword ptr [r14 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t854;
    *(uint8_t*)0x7fff001fef96 = t855;
    *(uint8_t*)0x7fff001fef95 = t856;
    *(uint8_t*)0x7fff001fef94 = t857;
    *(uint8_t*)0x7fff001fef93 = t858;
    *(uint8_t*)0x7fff001fef92 = t859;
    *(uint8_t*)0x7fff001fef91 = t860;
    *(uint64_t*)0x7fff001fef90 = v11034;

    // 0x141680dff: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t861;
    *(uint8_t*)0x7fff001fefb6 = t862;
    *(uint8_t*)0x7fff001fefb5 = t863;
    *(uint8_t*)0x7fff001fefb4 = t864;
    *(uint8_t*)0x7fff001fefb3 = t865;
    *(uint8_t*)0x7fff001fefb2 = t866;
    *(uint8_t*)0x7fff001fefb1 = t867;
    *(uint64_t*)0x7fff001fefb0 = v11069;

    // 0x141680e6e: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t868;
    *(uint8_t*)0x7fff001fefde = t869;
    *(uint8_t*)0x7fff001fefdd = t870;
    *(uint8_t*)0x7fff001fefdc = t871;
    *(uint8_t*)0x7fff001fefdb = t872;
    *(uint8_t*)0x7fff001fefda = t873;
    *(uint8_t*)0x7fff001fefd9 = t874;
    *(uint64_t*)0x7fff001fefd8 = v11180;

    // 0x14049b01d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14049b022;

    // 0x14049b02a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x14049b02e;

    // 0xa88d56fbbea797c5: add byte ptr [rax], al
    *(uint8_t*)0xa88d56fbbea785c9 = 0x37;
```
