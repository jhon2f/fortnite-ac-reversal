# Devirtualized pseudocode — chain bdll_1803efa5c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803efa5c` |
| seed | `0x2887b0e716614c91` |
| insns_emulated | `4000` |
| expected_insns | `1571` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed394871a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1526 |
| raw mem_writes | 6236 |
| stmts after lifting | 3238 |
| constant-only writes before fold | 1413 |
| constant-only writes after fold  | 1413 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 903 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed394871c
```

## CSE common sub-expressions

```
    t1 = (v3436 ^ v3434)
    t2 = (v3440 * v3434)
    t3 = (v3451 >> 0x3c)
    t4 = (v3460 >> 0x20)
    t5 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
    t6 = (v3478 ^ v3476)
    t7 = (v3480 * v3476)
    t8 = (v3491 >> 0x3c)
    t9 = (v3502 >> 0x20)
   t10 = (v3504 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t11 = (v3469 ^ v3447)
   t12 = (v3518 * v3434)
   t13 = (v3511 ^ v3487)
   t14 = (v3529 * v3476)
   t15 = (v3536 ^ v3525)
   t16 = (v3547 ^ v3540)
   t17 = (v3558 ^ v3556)
   t18 = (v3560 * v3556)
   t19 = (v3571 >> 0x3c)
   t20 = (v3580 >> 0x20)
   t21 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t22 = (v3589 ^ v3567)
   t23 = (v3596 * v3556)
   t24 = (v3603 ^ v3525)
   t25 = (v3614 ^ v3607)
   t26 = (v3616 | v3549)
   t27 = concat(0x0, ((v3635 == 1) ? 0x1 : 0x0))
   t28 = (v3641 ^ v3639)
   t29 = (v3645 * v3639)
   t30 = (v3656 >> 0x3c)
   t31 = (v3665 >> 0x20)
   t32 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
   t33 = (v3674 ^ v3652)
   t34 = (v3681 * v3639)
   t35 = (v3688 ^ v3525)
   t36 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3713)
   t38 = (v3721 * v3714)
   t39 = (v3723 + v2234)
   t40 = (v3938 ^ v3936)
   t41 = (v3942 * v3936)
   t42 = (v3953 >> 0x3c)
   t43 = (v3962 >> 0x20)
   t44 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t45 = (v3971 ^ v3949)
   t46 = (v3978 * v3936)
   t47 = (v3985 ^ v3525)
   t48 = (v3996 + v3989)
   t49 = (v3998 * v3727)
   t50 = (v4325 - v4297)
   t51 = (v4335 + v4297)
   t52 = (v4466 - v4458)
   t53 = (v4476 + v4468)
   t54 = (v4486 + v4458)
   t55 = (v4500 ^ v4498)
   t56 = (v4502 * v4498)
   t57 = (v4513 >> 0x3c)
   t58 = (v4522 >> 0x20)
   t59 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
   t60 = (v4540 ^ v4538)
   t61 = (v4542 * v4538)
   t62 = (v4553 >> 0x3c)
   t63 = (v4562 >> 0x20)
   t64 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t65 = (v4531 ^ v4509)
   t66 = (v4578 * v4498)
   t67 = (v4571 ^ v4549)
   t68 = (v4589 * v4538)
   t69 = (v4596 ^ v4585)
   t70 = (v4607 ^ v4600)
   t71 = (v4618 ^ v4616)
   t72 = (v4620 * v4616)
   t73 = (v4631 >> 0x3c)
   t74 = (v4640 >> 0x20)
   t75 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t76 = (v4649 ^ v4627)
   t77 = (v4656 * v4616)
   t78 = (v4663 ^ v4585)
   t79 = (v4674 ^ v4667)
   t80 = (v4685 ^ v4683)
   t81 = (v4687 * v4683)
   t82 = (v4698 >> 0x3c)
   t83 = (v4707 >> 0x20)
   t84 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t85 = (v4676 | v4609)
   t86 = (v4716 ^ v4694)
   t87 = (v4730 * v4683)
   t88 = (v4737 ^ v4585)
   t89 = (v4748 ^ v4741)
   t90 = (v4768 - v4490)
   t91 = (v4750 | v4723)
   t92 = concat(0x0, ((v4807 == 1) ? 0x1 : 0x0))
   t93 = (v4833 ^ v4831)
   t94 = (v4835 * v4831)
   t95 = (v4846 >> 0x3c)
   t96 = (v4855 >> 0x20)
   t97 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t98 = (v4864 ^ v4842)
   t99 = (v4871 * v4831)
  t100 = (v4878 ^ v4585)
  t101 = (v4882 - v4490)
  t102 = (v4905 + v4897)
  t103 = (v4917 ^ v4915)
  t104 = (v4919 * v4915)
  t105 = (v4930 >> 0x3c)
  t106 = (v4939 >> 0x20)
  t107 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t108 = (v4948 ^ v4926)
  t109 = (v4964 ^ v4962)
  t110 = (v4966 * v4962)
  t111 = (v4977 >> 0x3c)
  t112 = (v4986 >> 0x20)
  t113 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
  t114 = (v4955 * v4915)
  t115 = (v4995 ^ v4973)
  t116 = (v5006 * v4962)
  t117 = (v5002 ^ v5013)
  t118 = (v5026 ^ v5024)
  t119 = (v5028 * v5024)
  t120 = (v5039 >> 0x3c)
  t121 = (v5048 >> 0x20)
  t122 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
  t123 = (v5064 ^ v5017)
  t124 = (v5057 ^ v5035)
  t125 = (v5073 * v5024)
  t126 = (v5080 ^ v5013)
  t127 = (v5091 ^ v5084)
  t128 = (v5093 | v5066)
  t129 = (v5109 ^ v5107)
  t130 = (v5111 * v5107)
  t131 = (v5122 >> 0x3c)
  t132 = (v5131 >> 0x20)
  t133 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
  t134 = (v5140 ^ v5118)
  t135 = (v5147 * v5107)
  t136 = (v5154 ^ v5013)
  t137 = (v5165 ^ v5158)
  t138 = (v5199 - v5191)
  t139 = (v5167 | v5100)
  t140 = concat(0x0, ((v5238 == 1) ? 0x1 : 0x0))
  t141 = (v3940 ^ v5242)
  t142 = (v5244 * v5242)
  t143 = (v5255 >> 0x3c)
  t144 = (v5264 >> 0x20)
  t145 = (v5268 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
  t146 = (v5275 ^ v5266)
  t147 = (v5295 * v5242)
  t148 = (v5302 ^ v5013)
  t149 = (v5324 - v4490)
  t150 = (v5358 + v5350)
  t151 = (v5191 + v3770)
  t152 = (v5384 + v5376)
  t153 = (v5495 - v5482)
  t154 = (v5610 + v5482)
  t155 = (v5648 - v5646)
  t156 = (v5660 * v5650)
  t157 = (v5646 + v5662)
  t158 = (v5747 - v5666)
  t159 = (v5662 + v5764)
  t160 = (v5650 - v5768)
  t161 = (v5786 - v5666)
  t162 = (v5666 + v5764)
  t163 = (v5788 - v5764)
  t164 = (v5796 + v5808)
  t165 = (v5798 - v5808)
  t166 = (v5776 - v5808)
  t167 = (v5934 ^ v5936)
  t168 = (v5945 - v5938)
  t169 = (v5955 * v5658)
  t170 = (v5938 + v5957)
  t171 = (v5971 - v5961)
  t172 = (v5926 + v5973)
  t173 = (v5957 + v5989)
  t174 = (v5947 - v5993)
  t175 = (v6034 ^ v5936)
  t176 = (v6036 - v5961)
  t177 = (v6043 - v5989)
  t178 = (v6051 - v6020)
  t179 = (v5961 + v5989)
  t180 = (v6071 + v6073)
  t181 = (v6001 - v6073)
  t182 = (v6091 ^ v5936)
  t183 = (v6093 - v5961)
  t184 = (v6100 - v5989)
  t185 = (v6108 - v6020)
  t186 = (v6207 & v5936)
  t187 = (v6209 + v6209)
  t188 = (v6224 + v5936)
  t189 = (v6226 - v6216)
  t190 = (v6244 & v6246)
  t191 = (v6234 & v6246)
  t192 = (v6262 >> 0x23)
  t193 = (v5936 >> 0x22)
  t194 = zext<?>(v6278)
  t195 = zext<?>(v6294)
  t196 = (v6236 & v6246)
  t197 = zext<?>(v6318)
  t198 = zext<?>(v6327)
  t199 = (v6328 << 0x23)
  t200 = (v6336 | v6303)
  t201 = (v6350 - v6343)
  t202 = (v6360 + v6343)
  t203 = (v6383 - v6385)
  t204 = -(v6385)
  t205 = (v6412 - v6404)
  t206 = (v6404 + v6385)
  t207 = (v6548 - v6544)
  t208 = (v6527 - v6572)
  t209 = (v5969 - v6556)
  t210 = (v6670 - v6668)
  t211 = (v6680 + v6672)
  t212 = (v6735 * v3714)
  t213 = (v6741 + v6737)
  t214 = (v6737 - v6751)
  t215 = (v6755 + v6763)
  t216 = (v6755 - v6767)
  t217 = (v6779 + v6771)
  t218 = (v6801 + v6793)
  t219 = (v6823 + v6815)
  t220 = (v6837 + v6763)
  t221 = (v6751 + v3751)
  t222 = (v6857 + v6767)
  t223 = (v6905 + v6897)
  t224 = (v6907 + v5409)
  t225 = zext<?>(v7232)
  t226 = (v7248 & v7235)
  t227 = (0x2 + v6973)
  t228 = (v7257 & v7235)
  t229 = (v6973 >> 0x2a)
  t230 = zext<?>(v7281)
  t231 = (v7282 << 0x2a)
  t232 = (v7290 | v7259)
  t233 = (v7306 ^ v7304)
  t234 = (v7308 * v7304)
  t235 = (v7319 >> 0x3c)
  t236 = (v7328 >> 0x20)
  t237 = (v7330 >> (zext<64>(extract<7:0>(v7321)) & 0x3f))
  t238 = (v7346 ^ v7344)
  t239 = (v7350 * v7344)
  t240 = (v7361 >> 0x3c)
  t241 = (v7370 >> 0x20)
  t242 = (v7372 >> (zext<64>(extract<7:0>(v7363)) & 0x3f))
  t243 = (v7337 ^ v7315)
  t244 = (v7386 * v7304)
  t245 = (v7379 ^ v7357)
  t246 = (v7397 * v7344)
  t247 = (v7410 - v7297)
  t248 = (v7404 ^ v7393)
  t249 = (v7449 ^ v7442)
  t250 = concat(0x0, ((v7463 == 0) ? 0x1 : 0x0))
  t251 = (v7480 ^ v7478)
  t252 = (v7484 * v7478)
  t253 = (v7495 >> 0x3c)
  t254 = (v7504 >> 0x20)
  t255 = (v7506 >> (zext<64>(extract<7:0>(v7497)) & 0x3f))
  t256 = (v7513 ^ v7491)
  t257 = (v7520 * v7478)
  t258 = (v7527 ^ v7393)
  t259 = (v7538 ^ v7531)
  t260 = concat(0x0, ((v7552 == 0) ? 0x1 : 0x0))
  t261 = (v7547 | v7458)
  t262 = concat(0x0, ((v7579 == 1) ? 0x1 : 0x0))
  t263 = (v7585 ^ v7583)
  t264 = (v7598 * v7583)
  t265 = (v7609 >> 0x3c)
  t266 = (v7618 >> 0x20)
  t267 = (v7620 >> (zext<64>(extract<7:0>(v7611)) & 0x3f))
  t268 = (v7627 ^ v7605)
  t269 = (v7634 * v7583)
  t270 = (v7641 ^ v7393)
  t271 = concat(0x0, ((v7674 == 0) ? 0x1 : 0x0))
  t272 = concat(0x0, ((v7674 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7691)
  t274 = (v7728 * v7692)
  t275 = (v7753 - v7730)
  t276 = (v7769 + v7730)
  t277 = (v7827 * v7692)
  t278 = (v7835 - v7843)
  t279 = (v7855 + v7843)
  t280 = (v7482 ^ v7894)
  t281 = (v7896 * v7894)
  t282 = (v7907 >> 0x3c)
  t283 = (v7916 >> 0x20)
  t284 = (v7918 >> (zext<64>(extract<7:0>(v7909)) & 0x3f))
  t285 = (v7925 ^ v7903)
  t286 = (v7932 * v7894)
  t287 = (v7939 ^ v7393)
  t288 = (v7950 + v7943)
  t289 = (v7964 ^ v7960)
  t290 = (v7966 * v7960)
  t291 = (v7977 >> 0x3c)
  t292 = (v7986 >> 0x20)
  t293 = (v7988 >> (zext<64>(extract<7:0>(v7979)) & 0x3f))
  t294 = (v8002 ^ v8004)
  t295 = (v8006 * v8004)
  t296 = (v8017 >> 0x3c)
  t297 = (v8026 >> 0x20)
  t298 = (v8028 >> (zext<64>(extract<7:0>(v8019)) & 0x3f))
  t299 = (v7995 ^ v7973)
  t300 = (v8042 * v7960)
  t301 = (v8035 ^ v8013)
  t302 = (v8053 * v8004)
  t303 = (v8060 ^ v8049)
  t304 = (v8071 ^ v8064)
  t305 = (v8080 ^ v8082)
  t306 = (v8084 * v8082)
  t307 = (v8095 >> 0x3c)
  t308 = (v8104 >> 0x20)
  t309 = (v8106 >> (zext<64>(extract<7:0>(v8097)) & 0x3f))
  t310 = (v8113 ^ v8091)
  t311 = (v8120 * v8082)
  t312 = (v8127 ^ v8049)
  t313 = (v8138 ^ v8131)
  t314 = (v8158 * v7692)
  t315 = (v8175 - v7297)
  t316 = (v8177 - v8160)
  t317 = (v7952 * v7692)
  t318 = (v8234 - v8208)
  t319 = (v8140 | v8073)
  t320 = concat(extract<63:8>(v8248), ((v8253 == 1) ? 0x1 : 0x0))
  t321 = (v8268 ^ v8270)
  t322 = (v8272 * v8270)
  t323 = (v8283 >> 0x3c)
  t324 = (v8292 >> 0x20)
  t325 = (v8294 >> (zext<64>(extract<7:0>(v8285)) & 0x3f))
  t326 = (v8301 ^ v8279)
  t327 = (v8308 * v8270)
  t328 = (v8315 ^ v8049)
  t329 = (v8333 ^ v8326)
  t330 = concat(0x0, ((v8340 == 1) ? 0x1 : 0x0))
  t331 = (v8379 ^ v8381)
  t332 = (v8383 * v8381)
  t333 = (v8394 >> 0x3c)
  t334 = (v8403 >> 0x20)
  t335 = (v8405 >> (zext<64>(extract<7:0>(v8396)) & 0x3f))
  t336 = (v8412 ^ v8390)
  t337 = (v8419 * v8381)
  t338 = (v8426 ^ v8049)
  t339 = (v8430 - v8437)
  t340 = (v8453 + v8445)
  t341 = concat(extract<63:8>(v7962), 0x0)
  t342 = (v8711 - v8521)
  t343 = (v8824 + v8822)
  t344 = (v8920 - v8521)
  t345 = (v8943 + v8935)
  t346 = (v8996 ^ v8992)
  t347 = (v8998 * v8992)
  t348 = (v9009 >> 0x3c)
  t349 = (v9018 >> 0x20)
  t350 = (v9020 >> (zext<64>(extract<7:0>(v9011)) & 0x3f))
  t351 = (v9027 ^ v9005)
  t352 = (v9049 * v8992)
  t353 = (v9062 ^ v9060)
  t354 = (v9064 * v9060)
  t355 = (v9075 >> 0x3c)
  t356 = (v9084 >> 0x20)
  t357 = (v9086 >> (zext<64>(extract<7:0>(v9077)) & 0x3f))
  t358 = (v9093 ^ v9071)
  t359 = (v9100 * v9060)
  t360 = (v9107 ^ v9056)
  t361 = (v9120 ^ v9118)
  t362 = (v9122 * v9118)
  t363 = (v9133 >> 0x3c)
  t364 = (v9142 >> 0x20)
  t365 = (v9144 >> (zext<64>(extract<7:0>(v9135)) & 0x3f))
  t366 = (v9158 ^ v9111)
  t367 = (v9151 ^ v9129)
  t368 = (v9167 * v9118)
  t369 = (v9174 ^ v9056)
  t370 = (v9185 ^ v9178)
  t371 = (v9187 | v9160)
  t372 = (v9203 ^ v9201)
  t373 = (v9205 * v9201)
  t374 = (v9216 >> 0x3c)
  t375 = (v9225 >> 0x20)
  t376 = (v9227 >> (zext<64>(extract<7:0>(v9218)) & 0x3f))
  t377 = (v9234 ^ v9212)
  t378 = (v9241 * v9201)
  t379 = (v9248 ^ v9056)
  t380 = (v9259 ^ v9252)
  t381 = (v9289 - v9281)
  t382 = (v9261 | v9194)
  t383 = concat(0x0, ((v9328 == 1) ? 0x1 : 0x0))
  t384 = (v9343 ^ v9341)
  t385 = (v9345 * v9341)
  t386 = (v9356 >> 0x3c)
  t387 = (v9365 >> 0x20)
  t388 = (v9367 >> (zext<64>(extract<7:0>(v9358)) & 0x3f))
  t389 = (v9374 ^ v9352)
  t390 = (v9381 * v9341)
  t391 = (v9388 ^ v9056)
  t392 = (v9410 - v8521)
  t393 = (v9444 + v9436)
  t394 = (v9281 + v6960)
  t395 = (v9513 - v9515)
  t396 = (v9517 - v9506)
  t397 = (v9533 + v9525)
  t398 = (v9535 * v9623)
  t399 = (v9613 + v9630)
  t400 = (v9655 & 0xffffffffffffff00)
  t401 = (v9657 + v7348)
  t402 = (v9672 - v9664)
  t403 = (v9682 * v9674)
  t404 = (v9653 - v9664)
  t405 = (v9664 + v9684)
  t406 = (v9688 - v9684)
  t407 = (v9674 - v9684)
  t408 = (v9837 & v9839)
  t409 = (v9841 + v9841)
  t410 = (v9835 + v9839)
  t411 = (v9856 - v9848)
  t412 = (v9868 >> 0x29)
  t413 = (v9877 >> 0x29)
  t414 = zext<?>(v9886)
  t415 = (v9894 & v9896)
  t416 = (v9858 & v9896)
  t417 = (v9912 >> 0x2a)
  t418 = (v9921 >> 0x2a)
  t419 = zext<?>(v9938)
  t420 = (v9860 & v9896)
  t421 = zext<?>(v9962)
  t422 = (v9963 << 0x2a)
  t423 = (v9982 | v9947)
  t424 = (v9996 - v9998)
  t425 = (v10000 * v7692)
  t426 = (v10008 + v9998)
  t427 = (v10020 - v10012)
  t428 = (v10038 ^ v9839)
  t429 = (v10047 - v10012)
  t430 = (v9998 - v10115)
  t431 = (v10136 | v8248)
  t432 = (0x2df56 + (v10145 + v10147))
  t433 = concat(extract<63:8>(v10107), ((v10143 == 0) ? 0x1 : 0x0))
  t434 = concat(extract<63:8>(v10107), (((v10143 == 0) ? 0x1 : 0x0) | 0x1))
  t435 = concat(extract<63:8>(v10107), ((((v10143 == 0) ? 0x1 : 0x0) | 0x1) & 0xd1))
  t436 = zext<?>(v10240)
  t437 = (v10252 * v10117)
  t438 = (v10259 + v10115)
  t439 = zext<?>(v10282)
  t440 = (v10285 - v10283)
  t441 = (v10287 * v9623)
  t442 = (v10295 + v10283)
  t443 = (v10318 | v7676)
  t444 = (v10329 | v10320)
  t445 = (v10343 - v9989)
  t446 = (v10336 * v10345)
  t447 = (v10040 - v9989)
  t448 = (v10353 + v9989)
  t449 = (v10357 - v10353)
  t450 = (v10345 - v10353)
  t451 = (v10602 - v10604)
  t452 = (v10618 + v10604)
  t453 = (v10647 + v10604)
  t454 = (v10649 + v9392)
  t455 = (v10680 * v10460)
  t456 = (v10688 * v10676)
  t457 = (v10694 + v6988)
  t458 = (v10706 + v10690)
  t459 = (v10676 + v10720)
  t460 = (v10748 + v10740)
  t461 = (v10762 + v10770)
  t462 = (v10816 + v10808)
  t463 = (v10818 + v10149)
  t464 = (v11062 * v11060)
  t465 = (v11068 >> 0x20)
  t466 = (v11077 >> 0x3c)
  t467 = (v11070 >> (zext<64>(extract<7:0>(v11079)) & 0x3f))
  t468 = (v11086 ^ v11064)
  t469 = (v11097 * v11060)
  t470 = (v11106 ^ v11044)
  t471 = (v11104 * v11110)
  t472 = (v11095 ^ v11044)
  t473 = (v11140 ^ v11136)
  t474 = (v11093 * v11110)
  t475 = (v11052 ^ v11044)
  t476 = (v11158 ^ v11154)
  t477 = (v11050 * v11110)
  t478 = (v11172 ^ v11048)
  t479 = (v11058 * v11110)
  t480 = -(v11183)
  t481 = (v11199 * v11110)
  t482 = -(v11201)
  t483 = (v11217 * v11110)
  t484 = -(v11219)
  t485 = (v11056 * v11110)
  t486 = -(v11235)
  t487 = (v11054 * v11110)
  t488 = (v11255 - v11251)
  t489 = extract<63:56>(v2059)
  t490 = extract<55:48>(v2059)
  t491 = extract<47:40>(v2059)
  t492 = extract<39:32>(v2059)
  t493 = extract<31:24>(v2059)
  t494 = extract<23:16>(v2059)
  t495 = extract<15:8>(v2059)
  t496 = extract<63:56>(v2050)
  t497 = extract<55:48>(v2050)
  t498 = extract<47:40>(v2050)
  t499 = extract<39:32>(v2050)
  t500 = extract<31:24>(v2050)
  t501 = extract<23:16>(v2050)
  t502 = extract<15:8>(v2050)
  t503 = extract<63:56>(v2056)
  t504 = extract<55:48>(v2056)
  t505 = extract<47:40>(v2056)
  t506 = extract<39:32>(v2056)
  t507 = extract<31:24>(v2056)
  t508 = extract<23:16>(v2056)
  t509 = extract<15:8>(v2056)
  t510 = extract<63:56>(v2048)
  t511 = extract<55:48>(v2048)
  t512 = extract<47:40>(v2048)
  t513 = extract<39:32>(v2048)
  t514 = extract<31:24>(v2048)
  t515 = extract<23:16>(v2048)
  t516 = extract<15:8>(v2048)
  t517 = extract<63:56>(v2049)
  t518 = extract<55:48>(v2049)
  t519 = extract<47:40>(v2049)
  t520 = extract<39:32>(v2049)
  t521 = extract<31:24>(v2049)
  t522 = extract<23:16>(v2049)
  t523 = extract<15:8>(v2049)
  t524 = extract<63:56>(v2055)
  t525 = extract<55:48>(v2055)
  t526 = extract<47:40>(v2055)
  t527 = extract<39:32>(v2055)
  t528 = extract<31:24>(v2055)
  t529 = extract<23:16>(v2055)
  t530 = extract<15:8>(v2055)
  t531 = extract<63:56>(v2054)
  t532 = extract<55:48>(v2054)
  t533 = extract<47:40>(v2054)
  t534 = extract<39:32>(v2054)
  t535 = extract<31:24>(v2054)
  t536 = extract<23:16>(v2054)
  t537 = extract<15:8>(v2054)
  t538 = extract<63:56>(v2051)
  t539 = extract<55:48>(v2051)
  t540 = extract<47:40>(v2051)
  t541 = extract<39:32>(v2051)
  t542 = extract<31:24>(v2051)
  t543 = extract<23:16>(v2051)
  t544 = extract<15:8>(v2051)
  t545 = extract<63:56>(v2247)
  t546 = extract<55:48>(v2247)
  t547 = extract<47:40>(v2247)
  t548 = extract<39:32>(v2247)
  t549 = extract<31:24>(v2247)
  t550 = extract<23:16>(v2247)
  t551 = extract<15:8>(v2247)
  t552 = extract<63:56>(v2058)
  t553 = extract<55:48>(v2058)
  t554 = extract<47:40>(v2058)
  t555 = extract<39:32>(v2058)
  t556 = extract<31:24>(v2058)
  t557 = extract<23:16>(v2058)
  t558 = extract<15:8>(v2058)
  t559 = extract<63:56>(v2053)
  t560 = extract<55:48>(v2053)
  t561 = extract<47:40>(v2053)
  t562 = extract<39:32>(v2053)
  t563 = extract<31:24>(v2053)
  t564 = extract<23:16>(v2053)
  t565 = extract<15:8>(v2053)
  t566 = extract<63:56>(v2057)
  t567 = extract<55:48>(v2057)
  t568 = extract<47:40>(v2057)
  t569 = extract<39:32>(v2057)
  t570 = extract<31:24>(v2057)
  t571 = extract<23:16>(v2057)
  t572 = extract<15:8>(v2057)
  t573 = (v3692 - v3699)
  t574 = (extract<31:0>(v3711) & extract<31:0>(v3637))
  t575 = extract<63:56>(v3714)
  t576 = extract<55:48>(v3714)
  t577 = extract<47:40>(v3714)
  t578 = extract<39:32>(v3714)
  t579 = extract<31:24>(v3713)
  t580 = extract<23:16>(v3713)
  t581 = extract<15:8>(v3713)
  t582 = extract<63:56>(v3751)
  t583 = extract<55:48>(v3751)
  t584 = extract<47:40>(v3751)
  t585 = extract<39:32>(v3751)
  t586 = extract<31:24>(v3751)
  t587 = extract<23:16>(v3751)
  t588 = extract<15:8>(v3751)
  t589 = extract<63:56>(v3783)
  t590 = extract<55:48>(v3783)
  t591 = extract<47:40>(v3783)
  t592 = extract<39:32>(v3783)
  t593 = extract<31:24>(v3783)
  t594 = extract<23:16>(v3783)
  t595 = extract<15:8>(v3783)
  t596 = extract<63:56>(v3796)
  t597 = extract<55:48>(v3796)
  t598 = extract<47:40>(v3796)
  t599 = extract<39:32>(v3796)
  t600 = extract<31:24>(v3796)
  t601 = extract<23:16>(v3796)
  t602 = extract<15:8>(v3796)
  t603 = extract<63:56>(v3809)
  t604 = extract<55:48>(v3809)
  t605 = extract<47:40>(v3809)
  t606 = extract<39:32>(v3809)
  t607 = extract<31:24>(v3809)
  t608 = extract<23:16>(v3809)
  t609 = extract<15:8>(v3809)
  t610 = extract<63:56>(v3822)
  t611 = extract<55:48>(v3822)
  t612 = extract<47:40>(v3822)
  t613 = extract<39:32>(v3822)
  t614 = extract<31:24>(v3822)
  t615 = extract<23:16>(v3822)
  t616 = extract<15:8>(v3822)
  t617 = extract<63:56>(v3835)
  t618 = extract<55:48>(v3835)
  t619 = extract<47:40>(v3835)
  t620 = extract<39:32>(v3835)
  t621 = extract<31:24>(v3835)
  t622 = extract<23:16>(v3835)
  t623 = extract<15:8>(v3835)
  t624 = extract<63:56>(v3848)
  t625 = extract<55:48>(v3848)
  t626 = extract<47:40>(v3848)
  t627 = extract<39:32>(v3848)
  t628 = extract<31:24>(v3848)
  t629 = extract<23:16>(v3848)
  t630 = extract<15:8>(v3848)
  t631 = extract<63:56>(v3861)
  t632 = extract<55:48>(v3861)
  t633 = extract<47:40>(v3861)
  t634 = extract<39:32>(v3861)
  t635 = extract<31:24>(v3861)
  t636 = extract<23:16>(v3861)
  t637 = extract<15:8>(v3861)
  t638 = extract<63:56>(v3874)
  t639 = extract<55:48>(v3874)
  t640 = extract<47:40>(v3874)
  t641 = extract<39:32>(v3874)
  t642 = extract<31:24>(v3874)
  t643 = extract<23:16>(v3874)
  t644 = extract<15:8>(v3874)
  t645 = extract<63:56>(v5306)
  t646 = extract<55:48>(v5306)
  t647 = extract<47:40>(v5306)
  t648 = extract<39:32>(v5306)
  t649 = extract<31:24>(v5306)
  t650 = extract<23:16>(v5306)
  t651 = extract<15:8>(v5306)
  t652 = extract<63:56>(v5409)
  t653 = extract<55:48>(v5409)
  t654 = extract<47:40>(v5409)
  t655 = extract<39:32>(v5409)
  t656 = extract<31:24>(v5409)
  t657 = extract<23:16>(v5409)
  t658 = extract<15:8>(v5409)
  t659 = extract<63:56>(v5417)
  t660 = extract<55:48>(v5417)
  t661 = extract<47:40>(v5417)
  t662 = extract<39:32>(v5417)
  t663 = extract<31:24>(v5417)
  t664 = extract<23:16>(v5417)
  t665 = extract<15:8>(v5417)
  t666 = extract<63:56>(v5614)
  t667 = extract<55:48>(v5614)
  t668 = extract<47:40>(v5614)
  t669 = extract<39:32>(v5614)
  t670 = extract<31:24>(v5614)
  t671 = extract<23:16>(v5614)
  t672 = extract<15:8>(v5614)
  t673 = extract<63:56>(v5892)
  t674 = extract<55:48>(v5892)
  t675 = extract<47:40>(v5892)
  t676 = extract<39:32>(v5892)
  t677 = extract<31:24>(v5892)
  t678 = extract<23:16>(v5892)
  t679 = extract<15:8>(v5892)
  t680 = extract<63:56>(v6188)
  t681 = extract<55:48>(v6188)
  t682 = extract<47:40>(v6188)
  t683 = extract<39:32>(v6188)
  t684 = extract<31:24>(v6188)
  t685 = extract<23:16>(v6188)
  t686 = extract<15:8>(v6188)
  t687 = (extract<31:0>(v6271) & 0x1e9be74f)
  t688 = (v6255 - v6248)
  t689 = (extract<31:0>(v6264) + zext<?>(v6288))
  t690 = (v6255 - v6303)
  t691 = (v6294 - (v6278 + zext<?>(v6312)))
  t692 = (v6318 + 0x1f4df3a7)
  t693 = extract<63:56>(v6364)
  t694 = extract<55:48>(v6364)
  t695 = extract<47:40>(v6364)
  t696 = extract<39:32>(v6364)
  t697 = extract<31:24>(v6364)
  t698 = extract<23:16>(v6364)
  t699 = extract<15:8>(v6364)
  t700 = extract<63:56>(v6442)
  t701 = extract<55:48>(v6442)
  t702 = extract<47:40>(v6442)
  t703 = extract<39:32>(v6442)
  t704 = extract<31:24>(v6442)
  t705 = extract<23:16>(v6442)
  t706 = extract<15:8>(v6442)
  t707 = extract<63:56>(v6636)
  t708 = extract<55:48>(v6636)
  t709 = extract<47:40>(v6636)
  t710 = extract<39:32>(v6636)
  t711 = extract<31:24>(v6636)
  t712 = extract<23:16>(v6636)
  t713 = extract<15:8>(v6636)
  t714 = extract<63:56>(v6933)
  t715 = extract<55:48>(v6933)
  t716 = extract<47:40>(v6933)
  t717 = extract<39:32>(v6933)
  t718 = extract<31:24>(v6933)
  t719 = extract<23:16>(v6933)
  t720 = extract<15:8>(v6933)
  t721 = extract<63:56>(v6960)
  t722 = extract<55:48>(v6960)
  t723 = extract<47:40>(v6960)
  t724 = extract<39:32>(v6960)
  t725 = extract<31:24>(v6960)
  t726 = extract<23:16>(v6960)
  t727 = extract<15:8>(v6960)
  t728 = extract<63:56>(v6975)
  t729 = extract<55:48>(v6975)
  t730 = extract<47:40>(v6975)
  t731 = extract<39:32>(v6975)
  t732 = extract<31:24>(v6975)
  t733 = extract<23:16>(v6975)
  t734 = extract<15:8>(v6975)
  t735 = extract<63:56>(v7064)
  t736 = extract<55:48>(v7064)
  t737 = extract<47:40>(v7064)
  t738 = extract<39:32>(v7064)
  t739 = extract<31:24>(v7064)
  t740 = extract<23:16>(v7064)
  t741 = extract<15:8>(v7064)
  t742 = extract<63:56>(v7099)
  t743 = extract<55:48>(v7099)
  t744 = extract<47:40>(v7099)
  t745 = extract<39:32>(v7099)
  t746 = extract<31:24>(v7099)
  t747 = extract<23:16>(v7099)
  t748 = extract<15:8>(v7099)
  t749 = extract<63:56>(v7124)
  t750 = extract<55:48>(v7124)
  t751 = extract<47:40>(v7124)
  t752 = extract<39:32>(v7124)
  t753 = extract<31:24>(v7124)
  t754 = extract<23:16>(v7124)
  t755 = extract<15:8>(v7124)
  t756 = extract<63:56>(v7137)
  t757 = extract<55:48>(v7137)
  t758 = extract<47:40>(v7137)
  t759 = extract<39:32>(v7137)
  t760 = extract<31:24>(v7137)
  t761 = extract<23:16>(v7137)
  t762 = extract<15:8>(v7137)
  t763 = extract<63:56>(v7152)
  t764 = extract<55:48>(v7152)
  t765 = extract<47:40>(v7152)
  t766 = extract<39:32>(v7152)
  t767 = extract<31:24>(v7152)
  t768 = extract<23:16>(v7152)
  t769 = extract<15:8>(v7152)
  t770 = extract<63:56>(v7165)
  t771 = extract<55:48>(v7165)
  t772 = extract<47:40>(v7165)
  t773 = extract<39:32>(v7165)
  t774 = extract<31:24>(v7165)
  t775 = extract<23:16>(v7165)
  t776 = extract<15:8>(v7165)
  t777 = extract<63:56>(v7178)
  t778 = extract<55:48>(v7178)
  t779 = extract<47:40>(v7178)
  t780 = extract<39:32>(v7178)
  t781 = extract<31:24>(v7178)
  t782 = extract<23:16>(v7178)
  t783 = extract<15:8>(v7178)
  t784 = extract<63:56>(v7204)
  t785 = extract<55:48>(v7204)
  t786 = extract<47:40>(v7204)
  t787 = extract<39:32>(v7204)
  t788 = extract<31:24>(v7204)
  t789 = extract<23:16>(v7204)
  t790 = extract<15:8>(v7204)
  t791 = zext<?>(vip_ctx_20e)
  t792 = extract<63:56>(v6973)
  t793 = extract<55:48>(v6973)
  t794 = extract<47:40>(v6973)
  t795 = extract<39:32>(v6973)
  t796 = extract<31:24>(v6973)
  t797 = extract<23:16>(v6973)
  t798 = extract<15:8>(v6973)
  t799 = (v7259 - v7250)
  t800 = (extract<31:0>(v7266) + zext<?>(v7275))
  t801 = extract<63:56>(v7297)
  t802 = extract<55:48>(v7297)
  t803 = extract<47:40>(v7297)
  t804 = extract<39:32>(v7297)
  t805 = extract<31:24>(v7297)
  t806 = extract<23:16>(v7297)
  t807 = extract<15:8>(v7297)
  t808 = extract<63:56>(v7412)
  t809 = extract<55:48>(v7412)
  t810 = extract<47:40>(v7412)
  t811 = extract<39:32>(v7412)
  t812 = extract<31:24>(v7412)
  t813 = extract<23:16>(v7412)
  t814 = extract<15:8>(v7412)
  t815 = extract<63:56>(v7348)
  t816 = extract<55:48>(v7348)
  t817 = extract<47:40>(v7348)
  t818 = extract<39:32>(v7348)
  t819 = extract<31:24>(v7232)
  t820 = extract<23:16>(v7232)
  t821 = extract<15:8>(v7232)
  t822 = (v7645 - v7652)
  t823 = (extract<31:0>(v7689) & extract<31:0>(v7581))
  t824 = extract<63:56>(v7875)
  t825 = extract<55:48>(v7875)
  t826 = extract<47:40>(v7875)
  t827 = extract<39:32>(v7875)
  t828 = extract<31:24>(v7875)
  t829 = extract<23:16>(v7875)
  t830 = extract<15:8>(v7875)
  t831 = extract<63:56>(v7692)
  t832 = extract<55:48>(v7692)
  t833 = extract<47:40>(v7692)
  t834 = extract<39:32>(v7692)
  t835 = extract<31:24>(v7691)
  t836 = extract<23:16>(v7691)
  t837 = extract<15:8>(v7691)
  t838 = extract<63:56>(v8160)
  t839 = extract<55:48>(v8160)
  t840 = extract<47:40>(v8160)
  t841 = extract<39:32>(v8160)
  t842 = extract<31:24>(v8160)
  t843 = extract<23:16>(v8160)
  t844 = extract<15:8>(v8160)
  t845 = extract<63:56>(v8248)
  t846 = extract<55:48>(v8248)
  t847 = extract<47:40>(v8248)
  t848 = extract<39:32>(v8248)
  t849 = extract<31:24>(v8248)
  t850 = extract<23:16>(v8248)
  t851 = extract<15:8>(v8248)
  t852 = extract<63:56>(v8335)
  t853 = extract<55:48>(v8335)
  t854 = extract<47:40>(v8335)
  t855 = extract<39:32>(v8335)
  t856 = extract<31:24>(v8335)
  t857 = extract<23:16>(v8335)
  t858 = extract<15:8>(v8335)
  t859 = extract<63:56>(v9036)
  t860 = extract<55:48>(v9036)
  t861 = extract<47:40>(v9036)
  t862 = extract<39:32>(v9036)
  t863 = extract<31:24>(v9036)
  t864 = extract<23:16>(v9036)
  t865 = extract<15:8>(v9036)
  t866 = extract<63:56>(v9392)
  t867 = extract<55:48>(v9392)
  t868 = extract<47:40>(v9392)
  t869 = extract<39:32>(v9392)
  t870 = extract<31:24>(v9392)
  t871 = extract<23:16>(v9392)
  t872 = extract<15:8>(v9392)
  t873 = extract<63:56>(v9485)
  t874 = extract<55:48>(v9485)
  t875 = extract<47:40>(v9485)
  t876 = extract<39:32>(v9485)
  t877 = extract<31:24>(v9485)
  t878 = extract<23:16>(v9485)
  t879 = extract<15:8>(v9485)
  t880 = extract<63:56>(v9634)
  t881 = extract<55:48>(v9634)
  t882 = extract<47:40>(v9634)
  t883 = extract<39:32>(v9634)
  t884 = extract<31:24>(v9634)
  t885 = extract<23:16>(v9634)
  t886 = extract<15:8>(v9634)
  t887 = extract<63:56>(v9816)
  t888 = extract<55:48>(v9816)
  t889 = extract<47:40>(v9816)
  t890 = extract<39:32>(v9816)
  t891 = extract<31:24>(v9816)
  t892 = extract<23:16>(v9816)
  t893 = extract<15:8>(v9816)
  t894 = (extract<31:0>(v9879) & extract<31:0>(v9870))
  t895 = (v9905 - v9898)
  t896 = ((extract<31:0>(v9923) + extract<31:0>(v9914)) + zext<?>(v9932))
  t897 = (v9905 - v9947)
  t898 = (v9938 - (v9886 + zext<?>(v9956)))
  t899 = extract<63:56>(v10149)
  t900 = extract<55:48>(v10149)
  t901 = extract<47:40>(v10149)
  t902 = extract<39:32>(v10149)
  t903 = extract<31:24>(v10149)
  t904 = extract<23:16>(v10149)
  t905 = extract<15:8>(v10149)
  t906 = extract<63:56>(v10175)
  t907 = extract<55:48>(v10175)
  t908 = extract<47:40>(v10175)
  t909 = extract<39:32>(v10175)
  t910 = extract<31:24>(v10175)
  t911 = extract<23:16>(v10175)
  t912 = extract<15:8>(v10175)
  t913 = extract<63:56>(v10188)
  t914 = extract<55:48>(v10188)
  t915 = extract<47:40>(v10188)
  t916 = extract<39:32>(v10188)
  t917 = extract<31:24>(v10188)
  t918 = extract<23:16>(v10188)
  t919 = extract<15:8>(v10188)
  t920 = extract<63:56>(v10107)
  t921 = extract<55:48>(v10107)
  t922 = extract<47:40>(v10107)
  t923 = extract<39:32>(v10107)
  t924 = extract<31:24>(v10107)
  t925 = extract<23:16>(v10107)
  t926 = extract<15:8>(v10107)
  t927 = ((((v10143 == 0) ? 0x1 : 0x0) | 0x1) & 0xd1)
  t928 = zext<?>(v10239)
  t929 = extract<63:56>(v10263)
  t930 = extract<55:48>(v10263)
  t931 = extract<47:40>(v10263)
  t932 = extract<39:32>(v10263)
  t933 = extract<31:24>(v10263)
  t934 = extract<23:16>(v10263)
  t935 = extract<15:8>(v10263)
  t936 = extract<31:0>(v7165)
  t937 = extract<63:56>(v10299)
  t938 = extract<55:48>(v10299)
  t939 = extract<47:40>(v10299)
  t940 = extract<39:32>(v10299)
  t941 = extract<31:24>(v10299)
  t942 = extract<23:16>(v10299)
  t943 = extract<15:8>(v10299)
  t944 = extract<63:56>(v10409)
  t945 = extract<55:48>(v10409)
  t946 = extract<47:40>(v10409)
  t947 = extract<39:32>(v10409)
  t948 = extract<31:24>(v10409)
  t949 = extract<23:16>(v10409)
  t950 = extract<15:8>(v10409)
  t951 = extract<63:56>(v10587)
  t952 = extract<55:48>(v10587)
  t953 = extract<47:40>(v10587)
  t954 = extract<39:32>(v10587)
  t955 = extract<31:24>(v10587)
  t956 = extract<23:16>(v10587)
  t957 = extract<15:8>(v10587)
  t958 = extract<63:56>(v10628)
  t959 = extract<55:48>(v10628)
  t960 = extract<47:40>(v10628)
  t961 = extract<39:32>(v10628)
  t962 = extract<31:24>(v10628)
  t963 = extract<23:16>(v10628)
  t964 = extract<15:8>(v10628)
  t965 = extract<63:56>(v10657)
  t966 = extract<55:48>(v10657)
  t967 = extract<47:40>(v10657)
  t968 = extract<39:32>(v10657)
  t969 = extract<31:24>(v10657)
  t970 = extract<23:16>(v10657)
  t971 = extract<15:8>(v10657)
  t972 = extract<63:56>(v10884)
  t973 = extract<55:48>(v10884)
  t974 = extract<47:40>(v10884)
  t975 = extract<39:32>(v10884)
  t976 = extract<31:24>(v10884)
  t977 = extract<23:16>(v10884)
  t978 = extract<15:8>(v10884)
  t979 = extract<63:56>(v10888)
  t980 = extract<55:48>(v10888)
  t981 = extract<47:40>(v10888)
  t982 = extract<39:32>(v10888)
  t983 = extract<31:24>(v10888)
  t984 = extract<23:16>(v10888)
  t985 = extract<15:8>(v10888)
  t986 = extract<63:56>(v10908)
  t987 = extract<55:48>(v10908)
  t988 = extract<47:40>(v10908)
  t989 = extract<39:32>(v10908)
  t990 = extract<31:24>(v10908)
  t991 = extract<23:16>(v10908)
  t992 = extract<15:8>(v10908)
  t993 = extract<63:56>(v10904)
  t994 = extract<55:48>(v10904)
  t995 = extract<47:40>(v10904)
  t996 = extract<39:32>(v10904)
  t997 = extract<31:24>(v10904)
  t998 = extract<23:16>(v10904)
  t999 = extract<15:8>(v10904)
  t1000 = extract<63:56>(v10862)
  t1001 = extract<55:48>(v10862)
  t1002 = extract<47:40>(v10862)
  t1003 = extract<39:32>(v10862)
  t1004 = extract<31:24>(v10862)
  t1005 = extract<23:16>(v10862)
  t1006 = extract<15:8>(v10862)
  t1007 = extract<63:56>(v10918)
  t1008 = extract<55:48>(v10918)
  t1009 = extract<47:40>(v10918)
  t1010 = extract<39:32>(v10918)
  t1011 = extract<31:24>(v10918)
  t1012 = extract<23:16>(v10918)
  t1013 = extract<15:8>(v10918)
  t1014 = extract<63:56>(v10896)
  t1015 = extract<55:48>(v10896)
  t1016 = extract<47:40>(v10896)
  t1017 = extract<39:32>(v10896)
  t1018 = extract<31:24>(v10896)
  t1019 = extract<23:16>(v10896)
  t1020 = extract<15:8>(v10896)
  t1021 = extract<63:56>(v11046)
  t1022 = extract<55:48>(v11046)
  t1023 = extract<47:40>(v11046)
  t1024 = extract<39:32>(v11046)
  t1025 = extract<31:24>(v11046)
  t1026 = extract<23:16>(v11046)
  t1027 = extract<15:8>(v11046)
  t1028 = extract<7:0>(v11257)
  t1029 = (0x2 * extract<7:0>(v11257))
  t1030 = (0x3 * extract<7:0>(v11257))
  t1031 = (0x4 * extract<7:0>(v11257))
  t1032 = (0x5 * extract<7:0>(v11257))
  t1033 = (0x6 * extract<7:0>(v11257))
  t1034 = (0x7 * extract<7:0>(v11257))
  t1035 = (0x8 * extract<7:0>(v11257))
  t1036 = (0x9 * extract<7:0>(v11257))
  t1037 = (0xa * extract<7:0>(v11257))
  t1038 = (0xb * extract<7:0>(v11257))
  t1039 = (0xc * extract<7:0>(v11257))
  t1040 = (0xd * extract<7:0>(v11257))
  t1041 = (0xe * extract<7:0>(v11257))
  t1042 = (0xf * extract<7:0>(v11257))
  t1043 = (0x10 * extract<7:0>(v11257))
  t1044 = (0x11 * extract<7:0>(v11257))
  t1045 = (0x12 * extract<7:0>(v11257))
  t1046 = (0x13 * extract<7:0>(v11257))
  t1047 = (0x14 * extract<7:0>(v11257))
  t1048 = (0x15 * extract<7:0>(v11257))
  t1049 = (0x16 * extract<7:0>(v11257))
  t1050 = (0x17 * extract<7:0>(v11257))
  t1051 = (0x18 * extract<7:0>(v11257))
  t1052 = (0x19 * extract<7:0>(v11257))
  t1053 = (0x1a * extract<7:0>(v11257))
  t1054 = (0x1b * extract<7:0>(v11257))
  t1055 = (0x1c * extract<7:0>(v11257))
  t1056 = (0x1d * extract<7:0>(v11257))
  t1057 = (0x1e * extract<7:0>(v11257))
  t1058 = (0x1f * extract<7:0>(v11257))
  t1059 = (0x20 * extract<7:0>(v11257))
  t1060 = (0x21 * extract<7:0>(v11257))
  t1061 = (0x22 * extract<7:0>(v11257))
  t1062 = (0x23 * extract<7:0>(v11257))
  t1063 = (0x24 * extract<7:0>(v11257))
  t1064 = (0x25 * extract<7:0>(v11257))
  t1065 = (0x26 * extract<7:0>(v11257))
  t1066 = (0x27 * extract<7:0>(v11257))
  t1067 = (0x28 * extract<7:0>(v11257))
  t1068 = (0x29 * extract<7:0>(v11257))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815d430d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180638719: mov rbp, rsp
    rbp = v2770;

    // 0x180638723: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18063872b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18063873a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180638771: mov r10, r13
    r10 = v2830;

    // 0x180638774: xor r10, rdx
    r10 = v2832;

    // 0x18063877b: mov rcx, r10
    rcx = v2843;

    // 0x180638782: mov r9, r10
    r9 = v2843;

    // 0x1806387a4: mov r11, r13
    r11 = v2830;

    // 0x1806387a7: xor r11, r10
    r11 = v2893;

    // 0x1806387ae: mov rcx, r11
    rcx = v2904;

    // 0x1806387b5: mov rdx, r11
    rdx = v2904;

    // 0x1806387e5: mov r10, r13
    r10 = v2830;

    // 0x1806387e8: xor r10, r9
    r10 = v2970;

    // 0x1806387ef: mov rcx, r10
    rcx = v2981;

    // 0x1806387f6: mov r11, r10
    r11 = v2981;

    // 0x180638830: mov r10, r13
    r10 = v2830;

    // 0x180638833: xor r10, r9
    r10 = v3058;

    // 0x18063883a: mov rcx, r10
    rcx = v3069;

    // 0x180638841: mov r11, r10
    r11 = v3069;

    // 0x180638873: imul r15, r10
    r15 = v2874;

    // 0x1806388a6: mov rdi, r9
    rdi = v3197;

    // 0x18063892a: sub rcx, rsi
    rcx = v3378;

    // 0x18063893d: add r15, rsi
    r15 = v3404;

    // 0x180638944: add r15, r8
    r15 = v3412;

    // 0x180638947: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180638956: mov r11, rax
    r11 = v3432;

    // 0x180638959: mov rdi, rax
    rdi = v3432;

    // 0x18063895c: xor r11, rsi
    r11 = t1;

    // 0x18063895f: imul r11, rsi
    r11 = t2;

    // 0x180638963: mov rcx, r11
    rcx = v3447;

    // 0x180638966: shr rcx, 0x3c
    rcx = t3;

    // 0x18063896a: mov rax, r11
    rax = v3447;

    // 0x18063896d: shr rax, 0x20
    rax = t4;

    // 0x180638971: shr rax, cl
    rax = t5;

    // 0x18063897e: mov r8, rdi
    r8 = v3438;

    // 0x180638981: xor r8, r14
    r8 = t6;

    // 0x180638984: imul r8, r14
    r8 = t7;

    // 0x180638988: mov rcx, r8
    rcx = v3487;

    // 0x18063898b: shr rcx, 0x3c
    rcx = t8;

    // 0x18063898f: mov r9, r12
    r9 = v2673;

    // 0x180638992: mov r12, r8
    r12 = v3487;

    // 0x180638995: shr r12, 0x20
    r12 = t9;

    // 0x180638999: shr r12, cl
    r12 = t10;

    // 0x18063899c: xor rax, r11
    rax = t11;

    // 0x18063899f: imul rax, rsi
    rax = t12;

    // 0x1806389a3: xor r12, r8
    r12 = t13;

    // 0x1806389a6: imul r12, r14
    r12 = t14;

    // 0x1806389aa: xor r12, rax
    r12 = t15;

    // 0x1806389b7: xor r8, r12
    r8 = t16;

    // 0x1806389c4: mov r11, rdi
    r11 = v3438;

    // 0x1806389c7: xor r11, rsi
    r11 = t17;

    // 0x1806389ca: imul r11, rsi
    r11 = t18;

    // 0x1806389ce: mov rcx, r11
    rcx = v3567;

    // 0x1806389d1: shr rcx, 0x3c
    rcx = t19;

    // 0x1806389d5: mov r14, r11
    r14 = v3567;

    // 0x1806389d8: shr r14, 0x20
    r14 = t20;

    // 0x1806389dc: shr r14, cl
    r14 = t21;

    // 0x1806389df: xor r14, r11
    r14 = t22;

    // 0x1806389e2: imul r14, rsi
    r14 = t23;

    // 0x1806389e6: xor r14, rax
    r14 = t24;

    // 0x1806389f3: xor rcx, r14
    rcx = t25;

    // 0x1806389f8: or rcx, r8
    rcx = t26;

    // 0x1806389fb: sete sil
    rsi = t27;

    // 0x180638a09: mov r11, rdi
    r11 = v3438;

    // 0x180638a0c: mov r12, rdi
    r12 = v3438;

    // 0x180638a0f: xor r11, r8
    r11 = t28;

    // 0x180638a12: imul r11, r8
    r11 = t29;

    // 0x180638a16: mov rcx, r11
    rcx = v3652;

    // 0x180638a19: shr rcx, 0x3c
    rcx = t30;

    // 0x180638a1d: mov r14, r11
    r14 = v3652;

    // 0x180638a20: shr r14, 0x20
    r14 = t31;

    // 0x180638a24: shr r14, cl
    r14 = t32;

    // 0x180638a27: xor r14, r11
    r14 = t33;

    // 0x180638a2a: imul r14, r8
    r14 = t34;

    // 0x180638a2e: xor r14, rax
    r14 = t35;

    // 0x180638a44: sete r8b
    r8 = t36;

    // 0x180638a48: and r8d, esi
    r8 = t37;

    // 0x180638a55: imul rcx, r8
    rcx = t38;

    // 0x180638a59: mov r11, r8
    r11 = v3714;

    // 0x180638a67: add rcx, qword ptr [r9 + 0x50]
    rcx = t39;

    // 0x180638a72: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x180638a79: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x180638a81: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180638a8c: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180638a9a: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180638aa8: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x180638ab6: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x180638ac4: mov rcx, qword ptr [r9 + 0x138]
    rcx = v2053;

    // 0x180638ad2: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x180638af2: sub rdi, r15
    rdi = v3891;

    // 0x180638af5: imul rdi, r10
    rdi = v3893;

    // 0x180638af9: sub rbx, r15
    rbx = v3288;

    // 0x180638b12: mov r8, r12
    r8 = v3643;

    // 0x180638b15: mov r14, r12
    r14 = v3643;

    // 0x180638b18: xor r8, rsi
    r8 = t40;

    // 0x180638b1b: imul r8, rsi
    r8 = t41;

    // 0x180638b1f: mov rcx, r8
    rcx = v3949;

    // 0x180638b22: shr rcx, 0x3c
    rcx = t42;

    // 0x180638b26: mov r9, r8
    r9 = v3949;

    // 0x180638b29: shr r9, 0x20
    r9 = t43;

    // 0x180638b2d: shr r9, cl
    r9 = t44;

    // 0x180638b30: xor r9, r8
    r9 = t45;

    // 0x180638b33: imul r9, rsi
    r9 = t46;

    // 0x180638b37: xor r9, rax
    r9 = t47;

    // 0x180638b44: add r10, r9
    r10 = t48;

    // 0x180638b51: mov rax, r15
    rax = v3889;

    // 0x180638b54: xor r15, rsi
    r15 = v4006;

    // 0x180638b5b: mov rcx, r15
    rcx = v4017;

    // 0x180638b62: mov r9, r15
    r9 = v4017;

    // 0x180638b76: mov r12, rax
    r12 = v4008;

    // 0x180638b79: mov rbx, rax
    rbx = v4008;

    // 0x180638b7c: xor r12, r8
    r12 = v4046;

    // 0x180638b83: mov rcx, r12
    rcx = v4059;

    // 0x180638b8a: mov rax, r12
    rax = v4059;

    // 0x180638b91: shr rax, cl
    rax = v4074;

    // 0x180638bbc: mov r9, rbx
    r9 = v4050;

    // 0x180638bbf: xor r9, r8
    r9 = v4126;

    // 0x180638bc6: mov rcx, r9
    rcx = v4137;

    // 0x180638bcd: mov r15, r9
    r15 = v4137;

    // 0x180638bf8: mov r15, rbx
    r15 = v4050;

    // 0x180638bff: xor r15, r8
    r15 = v4193;

    // 0x180638c06: mov rcx, r15
    rcx = v4215;

    // 0x180638c0d: mov r12, r15
    r12 = v4215;

    // 0x180638c31: add rdi, rbx
    rdi = v3901;

    // 0x180638c38: imul r10, r11
    r10 = t49;

    // 0x180638c3c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x180638c57: sub rax, r10
    rax = t50;

    // 0x180638c5a: imul rax, rsi
    rax = v4327;

    // 0x180638c67: mov rdi, rsi
    rdi = v4353;

    // 0x180638c7b: xor r13, rsi
    r13 = v4366;

    // 0x180638c82: mov rcx, r13
    rcx = v4375;

    // 0x180638c89: mov r8, r13
    r8 = v4375;

    // 0x180638caf: add rax, r10
    rax = t51;

    // 0x180638cb2: mov rcx, r8
    rcx = v4440;

    // 0x180638cb5: sub rcx, rax
    rcx = t52;

    // 0x180638cc2: add r11, rcx
    r11 = t53;

    // 0x180638cc5: imul r11, rdi
    r11 = v4478;

    // 0x180638cc9: add r11, rax
    r11 = t54;

    // 0x180638cd6: mov rsi, r14
    rsi = v3940;

    // 0x180638cd9: xor rsi, rdx
    rsi = t55;

    // 0x180638cdc: imul rsi, rdx
    rsi = t56;

    // 0x180638ce0: mov rcx, rsi
    rcx = v4509;

    // 0x180638ce3: shr rcx, 0x3c
    rcx = t57;

    // 0x180638ce7: mov rax, rsi
    rax = v4509;

    // 0x180638cea: shr rax, 0x20
    rax = t58;

    // 0x180638cee: shr rax, cl
    rax = t59;

    // 0x180638cfb: mov r9, r14
    r9 = v3940;

    // 0x180638cfe: xor r9, rdi
    r9 = t60;

    // 0x180638d01: imul r9, rdi
    r9 = t61;

    // 0x180638d05: mov rcx, r9
    rcx = v4549;

    // 0x180638d08: shr rcx, 0x3c
    rcx = t62;

    // 0x180638d0c: mov r10, r9
    r10 = v4549;

    // 0x180638d0f: shr r10, 0x20
    r10 = t63;

    // 0x180638d13: shr r10, cl
    r10 = t64;

    // 0x180638d16: xor rax, rsi
    rax = t65;

    // 0x180638d19: imul rax, rdx
    rax = t66;

    // 0x180638d1d: xor r10, r9
    r10 = t67;

    // 0x180638d20: imul r10, rdi
    r10 = t68;

    // 0x180638d24: xor r10, rax
    r10 = t69;

    // 0x180638d31: xor rdx, r10
    rdx = t70;

    // 0x180638d3e: mov rdi, r14
    rdi = v3940;

    // 0x180638d41: xor rdi, rsi
    rdi = t71;

    // 0x180638d44: imul rdi, rsi
    rdi = t72;

    // 0x180638d48: mov rcx, rdi
    rcx = v4627;

    // 0x180638d4b: shr rcx, 0x3c
    rcx = t73;

    // 0x180638d4f: mov r9, rdi
    r9 = v4627;

    // 0x180638d52: shr r9, 0x20
    r9 = t74;

    // 0x180638d56: shr r9, cl
    r9 = t75;

    // 0x180638d59: xor r9, rdi
    r9 = t76;

    // 0x180638d5c: imul r9, rsi
    r9 = t77;

    // 0x180638d60: xor r9, rax
    r9 = t78;

    // 0x180638d6d: xor rsi, r9
    rsi = t79;

    // 0x180638d7a: mov r9, r14
    r9 = v3940;

    // 0x180638d7d: xor r9, rdi
    r9 = t80;

    // 0x180638d80: imul r9, rdi
    r9 = t81;

    // 0x180638d84: mov rcx, r9
    rcx = v4694;

    // 0x180638d87: shr rcx, 0x3c
    rcx = t82;

    // 0x180638d8b: mov r10, r9
    r10 = v4694;

    // 0x180638d8e: shr r10, 0x20
    r10 = t83;

    // 0x180638d92: shr r10, cl
    r10 = t84;

    // 0x180638d95: or rsi, rdx
    rsi = t85;

    // 0x180638d98: xor r10, r9
    r10 = t86;

    // 0x180638d9b: imul r10, rdi
    r10 = t87;

    // 0x180638d9f: xor r10, rax
    r10 = t88;

    // 0x180638dac: xor rcx, r10
    rcx = t89;

    // 0x180638db1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3197;

    // 0x180638dc2: sub r8, r11
    r8 = t90;

    // 0x180638dd2: or rcx, rsi
    rcx = t91;

    // 0x180638dd5: sete dl
    rdx = t92;

    // 0x180638ddb: mov rdi, r9
    rdi = v4811;

    // 0x180638dec: mov rsi, r14
    rsi = v3940;

    // 0x180638def: xor rsi, rdx
    rsi = t93;

    // 0x180638df2: imul rsi, rdx
    rsi = t94;

    // 0x180638df6: mov rcx, rsi
    rcx = v4842;

    // 0x180638df9: shr rcx, 0x3c
    rcx = t95;

    // 0x180638dfd: mov r9, rsi
    r9 = v4842;

    // 0x180638e00: shr r9, 0x20
    r9 = t96;

    // 0x180638e04: shr r9, cl
    r9 = t97;

    // 0x180638e07: xor r9, rsi
    r9 = t98;

    // 0x180638e0a: imul r9, rdx
    r9 = t99;

    // 0x180638e0e: xor r9, rax
    r9 = t100;

    // 0x180638e11: sub r9, r11
    r9 = t101;

    // 0x180638e14: sub r9, r8
    r9 = v4889;

    // 0x180638e21: add r13, r9
    r13 = t102;

    // 0x180638e2e: mov rdx, r14
    rdx = v3940;

    // 0x180638e31: xor rdx, rsi
    rdx = t103;

    // 0x180638e34: imul rdx, rsi
    rdx = t104;

    // 0x180638e38: mov rcx, rdx
    rcx = v4926;

    // 0x180638e3b: shr rcx, 0x3c
    rcx = t105;

    // 0x180638e3f: mov rax, rdx
    rax = v4926;

    // 0x180638e42: shr rax, 0x20
    rax = t106;

    // 0x180638e46: shr rax, cl
    rax = t107;

    // 0x180638e49: xor rax, rdx
    rax = t108;

    // 0x180638e56: mov r10, r14
    r10 = v3940;

    // 0x180638e59: xor r10, r9
    r10 = t109;

    // 0x180638e5c: imul r10, r9
    r10 = t110;

    // 0x180638e60: mov rcx, r10
    rcx = v4973;

    // 0x180638e63: shr rcx, 0x3c
    rcx = t111;

    // 0x180638e67: mov rdx, r10
    rdx = v4973;

    // 0x180638e6a: shr rdx, 0x20
    rdx = t112;

    // 0x180638e6e: shr rdx, cl
    rdx = t113;

    // 0x180638e71: imul rax, rsi
    rax = t114;

    // 0x180638e75: xor rdx, r10
    rdx = t115;

    // 0x180638e78: imul rdx, r9
    rdx = t116;

    // 0x180638e7c: xor rax, rdx
    rax = t117;

    // 0x180638e89: mov r9, r14
    r9 = v3940;

    // 0x180638e8c: xor r9, rsi
    r9 = t118;

    // 0x180638e8f: imul r9, rsi
    r9 = t119;

    // 0x180638e93: mov rcx, r9
    rcx = v5035;

    // 0x180638e96: shr rcx, 0x3c
    rcx = t120;

    // 0x180638e9a: mov r10, r9
    r10 = v5035;

    // 0x180638e9d: shr r10, 0x20
    r10 = t121;

    // 0x180638ea1: shr r10, cl
    r10 = t122;

    // 0x180638eae: xor rcx, rax
    rcx = t123;

    // 0x180638eb1: xor r10, r9
    r10 = t124;

    // 0x180638eb4: imul r10, rsi
    r10 = t125;

    // 0x180638eb8: xor r10, rdx
    r10 = t126;

    // 0x180638ec5: xor r9, r10
    r9 = t127;

    // 0x180638ec8: or r9, rcx
    r9 = t128;

    // 0x180638ed5: mov rsi, r14
    rsi = v3940;

    // 0x180638ed8: xor rsi, rax
    rsi = t129;

    // 0x180638edb: imul rsi, rax
    rsi = t130;

    // 0x180638edf: mov rcx, rsi
    rcx = v5118;

    // 0x180638ee2: shr rcx, 0x3c
    rcx = t131;

    // 0x180638ee6: mov r10, rsi
    r10 = v5118;

    // 0x180638ee9: shr r10, 0x20
    r10 = t132;

    // 0x180638eed: shr r10, cl
    r10 = t133;

    // 0x180638ef0: xor r10, rsi
    r10 = t134;

    // 0x180638ef3: imul r10, rax
    r10 = t135;

    // 0x180638ef7: xor r10, rdx
    r10 = t136;

    // 0x180638f04: xor rcx, r10
    rcx = t137;

    // 0x180638f0b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3348;

    // 0x180638f19: add rax, r11
    rax = v4490;

    // 0x180638f26: sub rsi, rax
    rsi = t138;

    // 0x180638f38: or rcx, r9
    rcx = t139;

    // 0x180638f3b: sete r10b
    r10 = t140;

    // 0x180638f49: xor r14, r12
    r14 = t141;

    // 0x180638f4c: imul r14, r12
    r14 = t142;

    // 0x180638f50: mov rcx, r14
    rcx = v5251;

    // 0x180638f53: shr rcx, 0x3c
    rcx = t143;

    // 0x180638f57: mov r15, r14
    r15 = v5251;

    // 0x180638f5a: mov r9, r14
    r9 = v5251;

    // 0x180638f5d: shr r15, 0x20
    r15 = t144;

    // 0x180638f61: shr r15, cl
    r15 = t145;

    // 0x180638f64: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3921;

    // 0x180638f68: mov r14, qword ptr [rbp - 0x40]
    r14 = v4278;

    // 0x180638f74: xor r15, r9
    r15 = t146;

    // 0x180638f77: imul r15, r12
    r15 = t147;

    // 0x180638f7b: xor r15, rdx
    r15 = t148;

    // 0x180638f82: mov rcx, r15
    rcx = v5306;

    // 0x180638f85: sub rcx, r11
    rcx = t149;

    // 0x180638f88: sub rcx, r8
    rcx = v5326;

    // 0x180638f8b: sub rcx, r13
    rcx = v5334;

    // 0x180638f8e: sub rcx, rsi
    rcx = v5342;

    // 0x180638f9b: add rdx, rcx
    rdx = t150;

    // 0x180638f9e: add rax, qword ptr [rbp - 0x78]
    rax = t151;

    // 0x180638fa2: add rax, rsi
    rax = v5368;

    // 0x180638faf: add rcx, rax
    rcx = t152;

    // 0x180638fba: add rcx, rdx
    rcx = v5386;

    // 0x180638fbd: mov rdi, rcx
    rdi = v5409;

    // 0x180638fce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4050;

    // 0x180638fd2: mov rax, rcx
    rax = v5432;

    // 0x180638fed: or rcx, rdx
    rcx = v5445;

    // 0x180638ff0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2807;

    // 0x180638ff8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3783;

    // 0x180638ffc: sub rdx, rcx
    rdx = t153;

    // 0x18063900c: or r10, rbx
    r10 = v5209;

    // 0x180639013: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3266;

    // 0x180639017: or rbx, rax
    rbx = v5507;

    // 0x18063901e: mov r9, qword ptr [rbp - 0x18]
    r9 = v4778;

    // 0x180639022: or rbx, r9
    rbx = v5563;

    // 0x180639025: mov r15, qword ptr [rbp - 0x38]
    r15 = v4811;

    // 0x180639029: or rbx, r15
    rbx = v5572;

    // 0x18063902c: or r10, rbx
    r10 = v5574;

    // 0x18063902f: mov r12, qword ptr [rbp - 8]
    r12 = v4411;

    // 0x180639033: or r10, r12
    r10 = v5588;

    // 0x18063903a: mov rax, rdx
    rax = v5497;

    // 0x18063903d: imul rax, r10
    rax = v5608;

    // 0x180639041: add rax, rcx
    rax = t154;

    // 0x180639044: mov r13, qword ptr [rbp - 0x98]
    r13 = v3500;

    // 0x180639053: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3835;

    // 0x18063905a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3796;

    // 0x180639061: sub rdi, r8
    rdi = t155;

    // 0x180639064: mov r11, qword ptr [rbp - 0x68]
    r11 = v3714;

    // 0x180639068: mov rdx, r11
    rdx = v5658;

    // 0x18063906b: imul rdx, rdi
    rdx = t156;

    // 0x18063906f: add r8, rdx
    r8 = t157;

    // 0x180639084: add rax, r14
    rax = v5691;

    // 0x1806390a6: sub rsi, r8
    rsi = t158;

    // 0x1806390a9: mov r14, qword ptr [rbp - 0x30]
    r14 = v4307;

    // 0x1806390ad: imul rsi, r14
    rsi = v5754;

    // 0x1806390b1: add rdx, rsi
    rdx = t159;

    // 0x1806390b4: sub rdi, rdx
    rdi = t160;

    // 0x1806390b7: mov r10, qword ptr [rbp - 0x70]
    r10 = v3874;

    // 0x1806390bb: mov rcx, r10
    rcx = v5784;

    // 0x1806390be: sub rcx, r8
    rcx = t161;

    // 0x1806390c1: lea rdx, [r8 + rsi]
    rdx = t162;

    // 0x1806390c5: sub rcx, rsi
    rcx = t163;

    // 0x1806390c8: mov rax, r12
    rax = v5588;

    // 0x1806390cb: imul rax, rdi
    rax = v5776;

    // 0x1806390cf: add rdx, rax
    rdx = t164;

    // 0x1806390d2: sub rcx, rax
    rcx = t165;

    // 0x1806390d5: sub rdi, rax
    rdi = t166;

    // 0x1806390d8: mov rax, rcx
    rax = v5820;

    // 0x1806390df: mov r12, r9
    r12 = v5563;

    // 0x1806390e2: add rdx, rax
    rdx = v5812;

    // 0x1806390e5: sub rdi, rax
    rdi = v5828;

    // 0x1806390e8: sub rcx, rax
    rcx = v5820;

    // 0x1806390ef: add rdx, rdi
    rdx = v5844;

    // 0x1806390f2: sub rcx, rdi
    rcx = v5860;

    // 0x1806390fa: add rcx, rdx
    rcx = v5872;

    // 0x1806390fd: mov r15, r13
    r15 = v5622;

    // 0x18063910e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x180639122: mov rsi, r10
    rsi = v5784;

    // 0x180639125: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3848;

    // 0x18063912c: xor rsi, r9
    rsi = t167;

    // 0x18063912f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3809;

    // 0x180639136: sub rdx, rsi
    rdx = t168;

    // 0x180639139: mov rax, rdx
    rax = v5947;

    // 0x18063913c: imul rax, r11
    rax = t169;

    // 0x180639140: add rsi, rax
    rsi = t170;

    // 0x180639143: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3861;

    // 0x18063914a: mov rcx, r13
    rcx = v5969;

    // 0x18063914d: sub rcx, rsi
    rcx = t171;

    // 0x180639150: add r8, rcx
    r8 = t172;

    // 0x180639153: imul r8, r14
    r8 = v5981;

    // 0x180639157: add rax, r8
    rax = t173;

    // 0x18063915a: sub rdx, rax
    rdx = t174;

    // 0x18063916a: mov r14, qword ptr [rbp - 8]
    r14 = v4411;

    // 0x18063916e: imul r14, rdx
    r14 = v6001;

    // 0x18063917f: mov rcx, rdi
    rcx = v6026;

    // 0x180639182: xor rcx, r9
    rcx = t175;

    // 0x180639185: sub rcx, rsi
    rcx = t176;

    // 0x180639188: sub rcx, r8
    rcx = t177;

    // 0x18063918b: sub rcx, r14
    rcx = t178;

    // 0x180639192: lea r10, [rsi + r8]
    r10 = t179;

    // 0x180639196: lea rax, [r14 + rcx]
    rax = v6020;

    // 0x18063919a: add r10, rax
    r10 = t180;

    // 0x18063919d: sub rdx, rax
    rdx = t181;

    // 0x1806391a0: mov rax, r13
    rax = v5969;

    // 0x1806391a3: xor rax, r9
    rax = t182;

    // 0x1806391a6: sub rax, rsi
    rax = t183;

    // 0x1806391a9: sub rax, r8
    rax = t184;

    // 0x1806391ac: sub rax, r14
    rax = t185;

    // 0x1806391af: sub rax, rcx
    rax = v6116;

    // 0x1806391b2: mov rcx, rdx
    rcx = v6083;

    // 0x1806391b5: mov r14, qword ptr [rbp - 0x38]
    r14 = v4811;

    // 0x1806391bd: add r10, rcx
    r10 = v6075;

    // 0x1806391c0: sub rax, rcx
    rax = v6124;

    // 0x1806391c3: sub rdx, rcx
    rdx = v6083;

    // 0x1806391cb: add r10, rax
    r10 = v6140;

    // 0x1806391ce: sub rdx, rax
    rdx = v6156;

    // 0x1806391d6: add rdx, r10
    rdx = v6168;

    // 0x1806391ea: and rax, r9
    rax = t186;

    // 0x1806391ed: add rax, rax
    rax = t187;

    // 0x1806391fa: add rsi, r9
    rsi = t188;

    // 0x1806391fd: mov rcx, rsi
    rcx = v6226;

    // 0x180639200: sub rsi, rax
    rsi = t189;

    // 0x180639203: mov rax, r9
    rax = v5936;

    // 0x180639210: and rax, rdx
    rax = t190;

    // 0x180639213: and rcx, rdx
    rcx = t191;

    // 0x180639216: mov r8, r9
    r8 = v5936;

    // 0x180639219: shr r8, 0x23
    r8 = t192;

    // 0x18063921d: shr r9, 0x22
    r9 = t193;

    // 0x180639221: and r9d, 0x1e9be74f
    r9 = t194;

    // 0x18063922b: adc r8d, 0
    r8 = t195;

    // 0x18063922f: and rsi, rdx
    rsi = t196;

    // 0x180639235: sbb r8d, r9d
    r8 = t197;

    // 0x180639238: add r8d, 0x1f4df3a7
    r8 = t198;

    // 0x18063923f: shl r8, 0x23
    r8 = t199;

    // 0x180639243: or r8, rsi
    r8 = t200;

    // 0x180639246: mov rax, qword ptr [rbp - 0xc8]
    rax = v3822;

    // 0x18063924d: sub rax, r8
    rax = t201;

    // 0x180639250: imul rax, qword ptr [rbp - 0x80]
    rax = v6352;

    // 0x180639255: add rax, r8
    rax = t202;

    // 0x18063925f: mov rax, r13
    rax = v5969;

    // 0x180639262: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3874;

    // 0x180639266: sub rax, rsi
    rax = t203;

    // 0x180639269: mov r8, qword ptr [rbp - 8]
    r8 = v4411;

    // 0x18063926d: or rbx, r8
    rbx = v6395;

    // 0x180639270: imul rbx, rax
    rbx = v6387;

    // 0x180639274: mov r10, qword ptr [rbp - 0x60]
    r10 = v4050;

    // 0x180639278: mov rax, r10
    rax = v6408;

    // 0x18063927b: sub rax, rsi
    rax = t204;

    // 0x18063927e: sub rax, rbx
    rax = t205;

    // 0x180639281: add rbx, rsi
    rbx = t206;

    // 0x180639284: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5525;

    // 0x18063928c: add rax, rbx
    rax = v6428;

    // 0x180639296: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2794;

    // 0x1806392ad: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3167;

    // 0x1806392b4: or rcx, qword ptr [rbp - 0x88]
    rcx = v6481;

    // 0x1806392bb: or rcx, r14
    rcx = v6483;

    // 0x1806392be: or rcx, rdx
    rcx = v6490;

    // 0x1806392c1: imul rcx, rax
    rcx = v6473;

    // 0x1806392cf: sub rsi, r10
    rsi = v6385;

    // 0x1806392d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5545;

    // 0x1806392d6: or rcx, r8
    rcx = v6395;

    // 0x1806392d9: imul rcx, rsi
    rcx = v6527;

    // 0x1806392dd: sub rdi, r10
    rdi = v6026;

    // 0x1806392e0: lea rax, [rcx + r10]
    rax = v6544;

    // 0x1806392e4: sub rdi, rcx
    rdi = t207;

    // 0x1806392e7: mov r11, qword ptr [rbp - 0x18]
    r11 = v4778;

    // 0x1806392ef: add rcx, rdi
    rcx = v6544;

    // 0x1806392f2: sub rsi, rcx
    rsi = t208;

    // 0x1806392f5: sub r13, rax
    r13 = t209;

    // 0x1806392f8: add rax, rdi
    rax = v6556;

    // 0x1806392fb: sub r13, rdi
    r13 = v6588;

    // 0x180639302: add rax, rsi
    rax = v6596;

    // 0x180639305: sub r13, rsi
    r13 = v6604;

    // 0x18063930c: add r13, rax
    r13 = v6616;

    // 0x180639327: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4440;

    // 0x18063932e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5306;

    // 0x180639332: sub rdx, rcx
    rdx = t210;

    // 0x18063933f: add rax, rdx
    rax = t211;

    // 0x180639346: mov rdx, rcx
    rdx = v6690;

    // 0x180639356: mov r10, qword ptr [rbp - 0x20]
    r10 = v5288;

    // 0x18063935e: add rcx, rax
    rcx = v6702;

    // 0x180639372: imul rcx, qword ptr [rbp - 0x68]
    rcx = t212;

    // 0x180639381: add rax, rcx
    rax = t213;

    // 0x180639384: imul rax, qword ptr [rbp - 0x30]
    rax = v6743;

    // 0x180639389: sub rcx, rax
    rcx = t214;

    // 0x180639396: lea rdx, [rcx + rdi]
    rdx = t215;

    // 0x18063939a: imul rdx, r8
    rdx = v6765;

    // 0x18063939e: sub rcx, rdx
    rcx = t216;

    // 0x1806393ab: add rsi, rcx
    rsi = t217;

    // 0x1806393b2: sub rcx, rsi
    rcx = v6771;

    // 0x1806393bf: add r8, rcx
    r8 = t218;

    // 0x1806393c6: sub rcx, r8
    rcx = v6793;

    // 0x1806393d3: add r9, rcx
    r9 = t219;

    // 0x1806393db: sub rcx, r9
    rcx = v6815;

    // 0x1806393de: add rcx, rdi
    rcx = t220;

    // 0x1806393e5: add rax, qword ptr [rbp - 0xd0]
    rax = t221;

    // 0x1806393ec: add rax, rdx
    rax = t222;

    // 0x1806393ef: add rax, rsi
    rax = v6865;

    // 0x1806393f2: add rax, r8
    rax = v6873;

    // 0x1806393f5: add rax, r9
    rax = v6881;

    // 0x1806393f8: add rax, rcx
    rax = v6889;

    // 0x180639405: add rcx, rax
    rcx = t223;

    // 0x180639408: add rcx, qword ptr [rbp - 0x48]
    rcx = t224;

    // 0x18063940c: mov r12, r15
    r12 = v5900;

    // 0x180639416: pop rbp
    rbp = v2057;

    // 0x180c6ca02: mov rbp, rsp
    rbp = v6938;

    // 0x180c6ca0c: mov rax, qword ptr [r12]
    rax = v5417;

    // 0x180c6ca17: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180c6ca1c: mov rax, qword ptr [r12 + 0x38]
    rax = v5614;

    // 0x180c6ca25: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c6ca31: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v6716;

    // 0x180c6ca77: mov rax, qword ptr [r12 + 0x78]
    rax = v5892;

    // 0x180c6ca87: mov rsi, rdx
    rsi = v7077;

    // 0x180c6ca9a: mov rax, qword ptr [r12 + 0x80]
    rax = v6188;

    // 0x180c6caad: add rdi, rcx
    rdi = v7056;

    // 0x180c6cab0: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180c6cabf: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180c6cacb: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180c6cad3: mov rax, qword ptr [r12 + 0xc8]
    rax = v6364;

    // 0x180c6cae2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c6caee: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c6cafd: mov rax, qword ptr [r12 + 0x170]
    rax = v6508;

    // 0x180c6cb09: mov rcx, qword ptr [r12 + 0x178]
    rcx = v6636;

    // 0x180c6cb15: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6655;

    // 0x180c6cb2e: movzx r14d, byte ptr [rcx + rdi]
    r14 = t225;

    // 0x180c6cb41: mov rcx, r11
    rcx = v6973;

    // 0x180c6cb44: and rcx, r9
    rcx = t226;

    // 0x180c6cb47: lea rsi, [r11 + 2]
    rsi = t227;

    // 0x180c6cb4b: and rsi, r9
    rsi = t228;

    // 0x180c6cb4e: shr r11, 0x2a
    r11 = t229;

    // 0x180c6cb55: adc r11d, 0
    r11 = t230;

    // 0x180c6cb59: shl r11, 0x2a
    r11 = t231;

    // 0x180c6cb5d: or r11, rsi
    r11 = t232;

    // 0x180c6cb6a: mov r8, r14
    r8 = v7233;

    // 0x180c6cb6d: xor r8, rdi
    r8 = t233;

    // 0x180c6cb70: imul r8, rdi
    r8 = t234;

    // 0x180c6cb74: mov rcx, r8
    rcx = v7315;

    // 0x180c6cb77: shr rcx, 0x3c
    rcx = t235;

    // 0x180c6cb7b: mov rsi, r8
    rsi = v7315;

    // 0x180c6cb7e: shr rsi, 0x20
    rsi = t236;

    // 0x180c6cb82: shr rsi, cl
    rsi = t237;

    // 0x180c6cb8f: mov rbx, r14
    rbx = v7233;

    // 0x180c6cb92: mov r13, r14
    r13 = v7233;

    // 0x180c6cb95: xor rbx, r9
    rbx = t238;

    // 0x180c6cb98: imul rbx, r9
    rbx = t239;

    // 0x180c6cb9c: mov rcx, rbx
    rcx = v7357;

    // 0x180c6cb9f: shr rcx, 0x3c
    rcx = t240;

    // 0x180c6cba3: mov r14, rbx
    r14 = v7357;

    // 0x180c6cba6: shr r14, 0x20
    r14 = t241;

    // 0x180c6cbaa: shr r14, cl
    r14 = t242;

    // 0x180c6cbad: xor rsi, r8
    rsi = t243;

    // 0x180c6cbb0: imul rsi, rdi
    rsi = t244;

    // 0x180c6cbb4: xor r14, rbx
    r14 = t245;

    // 0x180c6cbb7: imul r14, r9
    r14 = t246;

    // 0x180c6cbc2: mov rax, rdi
    rax = v7408;

    // 0x180c6cbc5: sub rax, r11
    rax = t247;

    // 0x180c6cbd0: xor r14, rsi
    r14 = t248;

    // 0x180c6cbdf: xor r8, r14
    r8 = t249;

    // 0x180c6cbe2: setne cl
    rcx = t250;

    // 0x180c6cbf6: mov rbx, r13
    rbx = v7348;

    // 0x180c6cbf9: mov rax, r13
    rax = v7348;

    // 0x180c6cbfc: xor rbx, r9
    rbx = t251;

    // 0x180c6cbff: imul rbx, r9
    rbx = t252;

    // 0x180c6cc03: mov rcx, rbx
    rcx = v7491;

    // 0x180c6cc06: shr rcx, 0x3c
    rcx = t253;

    // 0x180c6cc0a: mov r14, rbx
    r14 = v7491;

    // 0x180c6cc0d: shr r14, 0x20
    r14 = t254;

    // 0x180c6cc11: shr r14, cl
    r14 = t255;

    // 0x180c6cc14: xor r14, rbx
    r14 = t256;

    // 0x180c6cc17: imul r14, r9
    r14 = t257;

    // 0x180c6cc1b: xor r14, rsi
    r14 = t258;

    // 0x180c6cc2b: xor rcx, r14
    rcx = t259;

    // 0x180c6cc2e: setne r9b
    r9 = t260;

    // 0x180c6cc3b: or rcx, r8
    rcx = t261;

    // 0x180c6cc3e: sete bl
    rbx = t262;

    // 0x180c6cc4b: mov r9, r13
    r9 = v7348;

    // 0x180c6cc55: xor r9, r8
    r9 = t263;

    // 0x180c6cc58: imul r9, r8
    r9 = t264;

    // 0x180c6cc5c: mov rcx, r9
    rcx = v7605;

    // 0x180c6cc5f: shr rcx, 0x3c
    rcx = t265;

    // 0x180c6cc63: mov r14, r9
    r14 = v7605;

    // 0x180c6cc66: shr r14, 0x20
    r14 = t266;

    // 0x180c6cc6a: shr r14, cl
    r14 = t267;

    // 0x180c6cc6d: xor r14, r9
    r14 = t268;

    // 0x180c6cc70: imul r14, r8
    r14 = t269;

    // 0x180c6cc74: xor r14, rsi
    r14 = t270;

    // 0x180c6cc8a: setne r8b
    r8 = t271;

    // 0x180c6cc95: sete r9b
    r9 = t272;

    // 0x180c6cc99: and r9d, ebx
    r9 = t273;

    // 0x180c6cca6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7001;

    // 0x180c6ccc1: imul r8, r9
    r8 = t274;

    // 0x180c6cccf: sub rcx, r8
    rcx = t275;

    // 0x180c6ccdc: add r13, r8
    r13 = t276;

    // 0x180c6cce3: add r13, rcx
    r13 = v7788;

    // 0x180c6cd06: imul rdi, r9
    rdi = t277;

    // 0x180c6cd0a: sub rcx, rdi
    rcx = t278;

    // 0x180c6cd10: add r8, rdi
    r8 = t279;

    // 0x180c6cd17: add r8, rcx
    r8 = v7863;

    // 0x180c6cd2b: xor rax, rdx
    rax = t280;

    // 0x180c6cd2e: imul rax, rdx
    rax = t281;

    // 0x180c6cd32: mov rcx, rax
    rcx = v7903;

    // 0x180c6cd35: shr rcx, 0x3c
    rcx = t282;

    // 0x180c6cd39: mov r8, rax
    r8 = v7903;

    // 0x180c6cd3c: shr r8, 0x20
    r8 = t283;

    // 0x180c6cd40: shr r8, cl
    r8 = t284;

    // 0x180c6cd43: xor r8, rax
    r8 = t285;

    // 0x180c6cd46: imul r8, rdx
    r8 = t286;

    // 0x180c6cd4a: xor r8, rsi
    r8 = t287;

    // 0x180c6cd57: add rdx, r8
    rdx = t288;

    // 0x180c6cd64: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7165;

    // 0x180c6cd68: mov r8, rbx
    r8 = v7962;

    // 0x180c6cd6b: xor r8, rdi
    r8 = t289;

    // 0x180c6cd6e: imul r8, rdi
    r8 = t290;

    // 0x180c6cd72: mov rcx, r8
    rcx = v7973;

    // 0x180c6cd75: shr rcx, 0x3c
    rcx = t291;

    // 0x180c6cd79: mov rsi, r8
    rsi = v7973;

    // 0x180c6cd7c: shr rsi, 0x20
    rsi = t292;

    // 0x180c6cd80: shr rsi, cl
    rsi = t293;

    // 0x180c6cd83: mov rax, rbx
    rax = v7962;

    // 0x180c6cd90: xor rax, r15
    rax = t294;

    // 0x180c6cd93: imul rax, r15
    rax = t295;

    // 0x180c6cd97: mov rcx, rax
    rcx = v8013;

    // 0x180c6cd9a: shr rcx, 0x3c
    rcx = t296;

    // 0x180c6cd9e: mov r14, rax
    r14 = v8013;

    // 0x180c6cda1: shr r14, 0x20
    r14 = t297;

    // 0x180c6cda5: shr r14, cl
    r14 = t298;

    // 0x180c6cda8: xor rsi, r8
    rsi = t299;

    // 0x180c6cdab: imul rsi, rdi
    rsi = t300;

    // 0x180c6cdaf: xor r14, rax
    r14 = t301;

    // 0x180c6cdb2: imul r14, r15
    r14 = t302;

    // 0x180c6cdb6: xor r14, rsi
    r14 = t303;

    // 0x180c6cdc3: xor r8, r14
    r8 = t304;

    // 0x180c6cdc6: mov rax, rbx
    rax = v7962;

    // 0x180c6cdd3: xor rax, rdi
    rax = t305;

    // 0x180c6cdd6: imul rax, rdi
    rax = t306;

    // 0x180c6cdda: mov rcx, rax
    rcx = v8091;

    // 0x180c6cddd: shr rcx, 0x3c
    rcx = t307;

    // 0x180c6cde1: mov r14, rax
    r14 = v8091;

    // 0x180c6cde4: shr r14, 0x20
    r14 = t308;

    // 0x180c6cde8: shr r14, cl
    r14 = t309;

    // 0x180c6cdeb: xor r14, rax
    r14 = t310;

    // 0x180c6cdee: imul r14, rdi
    r14 = t311;

    // 0x180c6cdf2: xor r14, rsi
    r14 = t312;

    // 0x180c6cdff: xor rax, r14
    rax = t313;

    // 0x180c6ce06: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7412;

    // 0x180c6ce0a: imul rcx, r9
    rcx = t314;

    // 0x180c6ce12: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7077;

    // 0x180c6ce16: sub rdi, r11
    rdi = t315;

    // 0x180c6ce19: sub rdi, rcx
    rdi = t316;

    // 0x180c6ce24: imul rdx, r9
    rdx = t317;

    // 0x180c6ce28: mov r11, qword ptr [rbp - 0x20]
    r11 = v7001;

    // 0x180c6ce40: sub rdi, rdx
    rdi = t318;

    // 0x180c6ce47: or rax, r8
    rax = t319;

    // 0x180c6ce51: sete al
    rax = t320;

    // 0x180c6ce54: mov r8, rbx
    r8 = v7962;

    // 0x180c6ce61: xor r8, r14
    r8 = t321;

    // 0x180c6ce64: imul r8, r14
    r8 = t322;

    // 0x180c6ce68: mov rcx, r8
    rcx = v8279;

    // 0x180c6ce6b: shr rcx, 0x3c
    rcx = t323;

    // 0x180c6ce6f: mov r15, r8
    r15 = v8279;

    // 0x180c6ce72: shr r15, 0x20
    r15 = t324;

    // 0x180c6ce76: shr r15, cl
    r15 = t325;

    // 0x180c6ce79: xor r15, r8
    r15 = t326;

    // 0x180c6ce7c: imul r15, r14
    r15 = t327;

    // 0x180c6ce83: xor r15, rsi
    r15 = t328;

    // 0x180c6ce90: xor rax, r15
    rax = t329;

    // 0x180c6ce9f: sete cl
    rcx = t330;

    // 0x180c6cea8: mov r9, rcx
    r9 = v8359;

    // 0x180c6ceaf: mov rax, rbx
    rax = v7962;

    // 0x180c6cebc: xor rax, r8
    rax = t331;

    // 0x180c6cebf: imul rax, r8
    rax = t332;

    // 0x180c6cec3: mov rcx, rax
    rcx = v8390;

    // 0x180c6cec6: shr rcx, 0x3c
    rcx = t333;

    // 0x180c6ceca: mov r10, rax
    r10 = v8390;

    // 0x180c6cecd: shr r10, 0x20
    r10 = t334;

    // 0x180c6ced1: shr r10, cl
    r10 = t335;

    // 0x180c6ced4: xor r10, rax
    r10 = t336;

    // 0x180c6ced7: imul r10, r8
    r10 = t337;

    // 0x180c6cedb: xor r10, rsi
    r10 = t338;

    // 0x180c6cede: add rdi, rdx
    rdi = v8208;

    // 0x180c6cee1: sub r10, rdi
    r10 = t339;

    // 0x180c6ceee: add rsi, r10
    rsi = t340;

    // 0x180c6cf02: seta bl
    rbx = t341;

    // 0x180c6cf0f: mov rax, qword ptr [rbp - 0x70]
    rax = v7191;

    // 0x180c6cf13: mov r10, rax
    r10 = v8481;

    // 0x180c6cf16: xor r10, rdx
    r10 = v8479;

    // 0x180c6cf1d: mov rcx, r10
    rcx = v8492;

    // 0x180c6cf24: mov r8, r10
    r8 = v8492;

    // 0x180c6cf2e: add rsi, rdi
    rsi = v8437;

    // 0x180c6cf42: mov r10, rax
    r10 = v8481;

    // 0x180c6cf45: xor r10, rdi
    r10 = v8540;

    // 0x180c6cf4c: mov rcx, r10
    rcx = v8551;

    // 0x180c6cf53: mov rdx, r10
    rdx = v8551;

    // 0x180c6cf7e: mov r8, rax
    r8 = v8481;

    // 0x180c6cf81: mov r9, rax
    r9 = v8481;

    // 0x180c6cf84: xor r8, rdi
    r8 = v8607;

    // 0x180c6cf8b: mov rcx, r8
    rcx = v8620;

    // 0x180c6cf92: mov r10, r8
    r10 = v8620;

    // 0x180c6cfbe: mov r8, r11
    r8 = v8212;

    // 0x180c6cfd5: sub rdi, rsi
    rdi = t342;

    // 0x180c6cff5: mov rax, r9
    rax = v8611;

    // 0x180c6cff8: xor rax, r10
    rax = v8747;

    // 0x180c6cfff: mov rcx, rax
    rcx = v8758;

    // 0x180c6d006: mov r15, rax
    r15 = v8758;

    // 0x180c6d02a: mov rax, qword ptr [rbp - 0x28]
    rax = v7297;

    // 0x180c6d02e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8160;

    // 0x180c6d032: lea rax, [rcx + rax]
    rax = t343;

    // 0x180c6d036: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8193;

    // 0x180c6d050: mov rbx, rcx
    rbx = v8849;

    // 0x180c6d061: mov r10, r9
    r10 = v8611;

    // 0x180c6d064: xor r10, rax
    r10 = v8869;

    // 0x180c6d06b: mov rcx, r10
    rcx = v8880;

    // 0x180c6d072: mov r11, r10
    r11 = v8880;

    // 0x180c6d086: sub r11, rsi
    r11 = t344;

    // 0x180c6d089: sub r11, rdi
    r11 = v8927;

    // 0x180c6d096: add rdx, r11
    rdx = t345;

    // 0x180c6d0c0: mov r10, rcx
    r10 = v8988;

    // 0x180c6d0cd: mov r15, qword ptr [rbp - 0x30]
    r15 = v6973;

    // 0x180c6d0d1: mov rbx, r15
    rbx = v8994;

    // 0x180c6d0d4: xor rbx, r11
    rbx = t346;

    // 0x180c6d0d7: imul rbx, r11
    rbx = t347;

    // 0x180c6d0db: mov rcx, rbx
    rcx = v9005;

    // 0x180c6d0de: shr rcx, 0x3c
    rcx = t348;

    // 0x180c6d0e2: mov rax, rbx
    rax = v9005;

    // 0x180c6d0e5: shr rax, 0x20
    rax = t349;

    // 0x180c6d0e9: shr rax, cl
    rax = t350;

    // 0x180c6d0f6: mov r9, qword ptr [rbp - 0x38]
    r9 = v7137;

    // 0x180c6d0fe: xor rax, rbx
    rax = t351;

    // 0x180c6d101: imul rax, r11
    rax = t352;

    // 0x180c6d10f: mov rbx, r15
    rbx = v8994;

    // 0x180c6d112: xor rbx, r11
    rbx = t353;

    // 0x180c6d115: imul rbx, r11
    rbx = t354;

    // 0x180c6d119: mov rcx, rbx
    rcx = v9071;

    // 0x180c6d11c: shr rcx, 0x3c
    rcx = t355;

    // 0x180c6d120: mov r9, rbx
    r9 = v9071;

    // 0x180c6d123: shr r9, 0x20
    r9 = t356;

    // 0x180c6d127: shr r9, cl
    r9 = t357;

    // 0x180c6d12a: xor r9, rbx
    r9 = t358;

    // 0x180c6d12d: imul r9, r11
    r9 = t359;

    // 0x180c6d131: xor r9, rax
    r9 = t360;

    // 0x180c6d13e: mov rbx, r15
    rbx = v8994;

    // 0x180c6d141: xor rbx, r11
    rbx = t361;

    // 0x180c6d144: imul rbx, r11
    rbx = t362;

    // 0x180c6d148: mov rcx, rbx
    rcx = v9129;

    // 0x180c6d14b: shr rcx, 0x3c
    rcx = t363;

    // 0x180c6d14f: mov r14, rbx
    r14 = v9129;

    // 0x180c6d152: shr r14, 0x20
    r14 = t364;

    // 0x180c6d156: shr r14, cl
    r14 = t365;

    // 0x180c6d163: xor rcx, r9
    rcx = t366;

    // 0x180c6d166: xor r14, rbx
    r14 = t367;

    // 0x180c6d169: imul r14, r11
    r14 = t368;

    // 0x180c6d16d: xor r14, rax
    r14 = t369;

    // 0x180c6d17a: xor r13, r14
    r13 = t370;

    // 0x180c6d17d: or r13, rcx
    r13 = t371;

    // 0x180c6d18a: mov r11, r15
    r11 = v8994;

    // 0x180c6d18d: xor r11, r9
    r11 = t372;

    // 0x180c6d190: imul r11, r9
    r11 = t373;

    // 0x180c6d194: mov rcx, r11
    rcx = v9212;

    // 0x180c6d197: shr rcx, 0x3c
    rcx = t374;

    // 0x180c6d19b: mov rbx, r11
    rbx = v9212;

    // 0x180c6d19e: shr rbx, 0x20
    rbx = t375;

    // 0x180c6d1a2: shr rbx, cl
    rbx = t376;

    // 0x180c6d1a5: xor rbx, r11
    rbx = t377;

    // 0x180c6d1a8: imul rbx, r9
    rbx = t378;

    // 0x180c6d1ac: xor rbx, rax
    rbx = t379;

    // 0x180c6d1b9: xor rcx, rbx
    rcx = t380;

    // 0x180c6d1bf: mov r9, r10
    r9 = v8990;

    // 0x180c6d1c9: add r12, rsi
    r12 = v8521;

    // 0x180c6d1d6: sub rbx, r12
    rbx = t381;

    // 0x180c6d1eb: or rcx, r13
    rcx = t382;

    // 0x180c6d1ee: sete r11b
    r11 = t383;

    // 0x180c6d1f5: mov r13, r9
    r13 = v9332;

    // 0x180c6d202: mov r14, r15
    r14 = v8994;

    // 0x180c6d205: xor r14, r11
    r14 = t384;

    // 0x180c6d208: imul r14, r11
    r14 = t385;

    // 0x180c6d20c: mov rcx, r14
    rcx = v9352;

    // 0x180c6d20f: shr rcx, 0x3c
    rcx = t386;

    // 0x180c6d213: mov r9, r14
    r9 = v9352;

    // 0x180c6d216: shr r9, 0x20
    r9 = t387;

    // 0x180c6d21a: shr r9, cl
    r9 = t388;

    // 0x180c6d21d: xor r9, r14
    r9 = t389;

    // 0x180c6d220: imul r9, r11
    r9 = t390;

    // 0x180c6d224: xor r9, rax
    r9 = t391;

    // 0x180c6d22b: mov rax, r9
    rax = v9392;

    // 0x180c6d22e: sub rax, rsi
    rax = t392;

    // 0x180c6d231: sub rax, rdi
    rax = v9412;

    // 0x180c6d234: sub rax, rdx
    rax = v9420;

    // 0x180c6d237: sub rax, rbx
    rax = v9428;

    // 0x180c6d244: add rcx, rax
    rcx = t393;

    // 0x180c6d247: add r12, qword ptr [rbp - 0x90]
    r12 = t394;

    // 0x180c6d24e: add r12, rbx
    r12 = v9454;

    // 0x180c6d25c: add r12, rcx
    r12 = v9462;

    // 0x180c6d273: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6975;

    // 0x180c6d277: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7150;

    // 0x180c6d27e: sub rcx, rdx
    rcx = t395;

    // 0x180c6d281: sub rcx, rax
    rcx = t396;

    // 0x180c6d28e: add rdi, rcx
    rdi = t397;

    // 0x180c6d291: mov r8, qword ptr [rbp - 0x60]
    r8 = v8721;

    // 0x180c6d295: mov r9, r8
    r9 = v9543;

    // 0x180c6d298: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8216;

    // 0x180c6d29c: or r9, rbx
    r9 = v9547;

    // 0x180c6d29f: or r13, r10
    r13 = v9299;

    // 0x180c6d2a2: mov rsi, r13
    rsi = v9556;

    // 0x180c6d2ac: or rsi, r9
    rsi = v9549;

    // 0x180c6d2af: mov r11, qword ptr [rbp - 0x68]
    r11 = v8359;

    // 0x180c6d2b3: mov r12, r11
    r12 = v9583;

    // 0x180c6d2b6: mov r14, qword ptr [rbp - 0x10]
    r14 = v8849;

    // 0x180c6d2ba: or r12, r14
    r12 = v9587;

    // 0x180c6d2bd: or r12, rsi
    r12 = v9576;

    // 0x180c6d2d0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7692;

    // 0x180c6d2d4: or r12, rsi
    r12 = v9621;

    // 0x180c6d2d7: imul rdi, r12
    rdi = t398;

    // 0x180c6d2db: add rcx, rdi
    rcx = t399;

    // 0x180c6d2e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7064;

    // 0x180c6d2e6: mov rax, rcx
    rax = v9653;

    // 0x180c6d2e9: and rax, 0xffffffffffffff00
    rax = t400;

    // 0x180c6d2ef: add rax, qword ptr [rbp - 0xd0]
    rax = t401;

    // 0x180c6d2f6: mov rdx, r15
    rdx = v8994;

    // 0x180c6d2f9: sub rdx, rax
    rdx = t402;

    // 0x180c6d2fc: mov rdi, rsi
    rdi = v9621;

    // 0x180c6d2ff: imul rdi, rdx
    rdi = t403;

    // 0x180c6d303: sub rcx, rax
    rcx = t404;

    // 0x180c6d306: add rax, rdi
    rax = t405;

    // 0x180c6d309: sub rcx, rdi
    rcx = t406;

    // 0x180c6d30c: sub rdx, rdi
    rdx = t407;

    // 0x180c6d30f: mov rsi, rbx
    rsi = v9547;

    // 0x180c6d312: or rsi, r11
    rsi = v9583;

    // 0x180c6d319: mov rdi, rcx
    rdi = v9704;

    // 0x180c6d320: add rax, rdi
    rax = v9696;

    // 0x180c6d323: sub rdx, rdi
    rdx = v9712;

    // 0x180c6d326: sub rcx, rdi
    rcx = v9704;

    // 0x180c6d329: mov rsi, r14
    rsi = v9587;

    // 0x180c6d32c: or rsi, r8
    rsi = v9543;

    // 0x180c6d333: mov r14, rsi
    r14 = v9772;

    // 0x180c6d33a: add rax, rdx
    rax = v9746;

    // 0x180c6d33d: sub rcx, rdx
    rcx = v9762;

    // 0x180c6d344: add rcx, rax
    rcx = v9796;

    // 0x180c6d34b: mov r8, qword ptr [rbp - 0x80]
    r8 = v7204;

    // 0x180c6d34f: mov r11, r8
    r11 = v9835;

    // 0x180c6d352: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7178;

    // 0x180c6d359: and r11, rbx
    r11 = t408;

    // 0x180c6d35c: add r11, r11
    r11 = t409;

    // 0x180c6d35f: lea rdi, [r8 + rbx]
    rdi = t410;

    // 0x180c6d363: mov rdx, rdi
    rdx = v9856;

    // 0x180c6d366: sub rdi, r11
    rdi = t411;

    // 0x180c6d369: mov r11, rbx
    r11 = v9839;

    // 0x180c6d36c: shr r11, 0x29
    r11 = t412;

    // 0x180c6d370: mov r15, r8
    r15 = v9835;

    // 0x180c6d373: shr r15, 0x29
    r15 = t413;

    // 0x180c6d377: and r15d, r11d
    r15 = t414;

    // 0x180c6d37a: mov rcx, r8
    rcx = v9835;

    // 0x180c6d387: and rcx, rsi
    rcx = t415;

    // 0x180c6d38a: and rdx, rsi
    rdx = t416;

    // 0x180c6d38d: mov rax, r8
    rax = v9835;

    // 0x180c6d390: shr rax, 0x2a
    rax = t417;

    // 0x180c6d394: mov r11, rbx
    r11 = v9839;

    // 0x180c6d397: shr r11, 0x2a
    r11 = t418;

    // 0x180c6d39e: adc r11d, eax
    r11 = t419;

    // 0x180c6d3a1: and rdi, rsi
    rdi = t420;

    // 0x180c6d3a7: sbb r11d, r15d
    r11 = t421;

    // 0x180c6d3b4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7875;

    // 0x180c6d3bb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8830;

    // 0x180c6d3c3: shl r11, 0x2a
    r11 = t422;

    // 0x180c6d3c7: or r11, rdi
    r11 = t423;

    // 0x180c6d3ca: mov rcx, r11
    rcx = v9989;

    // 0x180c6d3cd: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7124;

    // 0x180c6d3d4: sub rcx, r10
    rcx = t424;

    // 0x180c6d3d7: imul rcx, qword ptr [rbp - 0x50]
    rcx = t425;

    // 0x180c6d3dc: add rcx, r10
    rcx = t426;

    // 0x180c6d3df: mov r15, qword ptr [rbp - 0x108]
    r15 = v7099;

    // 0x180c6d3e6: sub r15, rcx
    r15 = t427;

    // 0x180c6d3e9: mov r13, qword ptr [rbp - 0x48]
    r13 = v9722;

    // 0x180c6d3ed: mov rax, r13
    rax = v10030;

    // 0x180c6d3f4: mov rdi, r8
    rdi = v9835;

    // 0x180c6d3f7: xor rdi, rbx
    rdi = t428;

    // 0x180c6d3fa: mov rdx, rdi
    rdx = v10040;

    // 0x180c6d3fd: sub rdx, rcx
    rdx = t429;

    // 0x180c6d400: sub rdx, rax
    rdx = v10049;

    // 0x180c6d403: sub r15, rax
    r15 = v10022;

    // 0x180c6d406: add rax, rcx
    rax = v10012;

    // 0x180c6d40d: sub r15, rdx
    r15 = v10065;

    // 0x180c6d410: add rax, rdx
    rax = v10073;

    // 0x180c6d413: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9556;

    // 0x180c6d41e: add rax, r15
    rax = v10093;

    // 0x180c6d421: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7217;

    // 0x180c6d428: sub r10, rsi
    r10 = t430;

    // 0x180c6d435: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8335;

    // 0x180c6d43c: or r14, qword ptr [rbp - 0xd8]
    r14 = t431;

    // 0x180c6d44d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9485;

    // 0x180c6d454: lea r8, [r8 + r14 + 0x2df56]
    r8 = t432;

    // 0x180c6d460: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6923;

    // 0x180c6d46a: mov r8, qword ptr [rbp - 0x40]
    r8 = v9634;

    // 0x180c6d472: mov r8, qword ptr [rbp - 0x58]
    r8 = v9816;

    // 0x180c6d481: setne al
    rax = t433;

    // 0x180c6d484: or al, r15b
    rax = t434;

    // 0x180c6d487: and al, cl
    rax = t435;

    // 0x180c6d489: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8721;

    // 0x180c6d48d: or rcx, rdx
    rcx = v10101;

    // 0x180c6d490: mov r15, rdx
    r15 = v10101;

    // 0x180c6d493: movzx eax, al
    rax = t436;

    // 0x180c6d496: mov r8, qword ptr [rbp - 0x10]
    r8 = v8849;

    // 0x180c6d49a: or rax, r8
    rax = v10241;

    // 0x180c6d49d: or rax, rcx
    rax = v10245;

    // 0x180c6d4a0: imul rax, r10
    rax = t437;

    // 0x180c6d4a4: add rax, rsi
    rax = t438;

    // 0x180c6d4ae: mov eax, dword ptr [rbp - 0x78]
    rax = t439;

    // 0x180c6d4b1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7152;

    // 0x180c6d4b8: sub rcx, rax
    rcx = t440;

    // 0x180c6d4bb: imul rcx, r12
    rcx = t441;

    // 0x180c6d4bf: add rcx, rax
    rcx = t442;

    // 0x180c6d4c9: mov rax, qword ptr [rbp - 0xf0]
    rax = v7554;

    // 0x180c6d4d0: or rax, qword ptr [rbp - 0xe8]
    rax = t443;

    // 0x180c6d4d7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7465;

    // 0x180c6d4de: or rdx, r13
    rdx = v10327;

    // 0x180c6d4e1: or rdx, rax
    rdx = t444;

    // 0x180c6d4e4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7178;

    // 0x180c6d4eb: sub rcx, r11
    rcx = t445;

    // 0x180c6d4ee: imul rdx, rcx
    rdx = t446;

    // 0x180c6d4f2: sub rdi, r11
    rdi = t447;

    // 0x180c6d4f5: lea rax, [rdx + r11]
    rax = t448;

    // 0x180c6d4f9: sub rdi, rdx
    rdi = t449;

    // 0x180c6d4fc: sub rcx, rdx
    rcx = t450;

    // 0x180c6d4ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v9772;

    // 0x180c6d507: add rax, rdi
    rax = v10365;

    // 0x180c6d50a: sub rcx, rdi
    rcx = v10375;

    // 0x180c6d511: add rcx, rax
    rcx = v10389;

    // 0x180c6d51b: or r9, r8
    r9 = v10243;

    // 0x180c6d51e: or r9, qword ptr [rbp - 0x68]
    r9 = v8359;

    // 0x180c6d52c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7191;

    // 0x180c6d534: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8830;

    // 0x180c6d538: sub rcx, rdx
    rcx = v10444;

    // 0x180c6d53b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7692;

    // 0x180c6d53f: or r9, rdi
    r9 = v10460;

    // 0x180c6d546: sub rax, rdx
    rax = v10446;

    // 0x180c6d54d: sub rax, r9
    rax = v10473;

    // 0x180c6d550: sub rcx, r9
    rcx = v10452;

    // 0x180c6d553: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9299;

    // 0x180c6d55e: add rsi, rax
    rsi = v10501;

    // 0x180c6d561: sub rcx, rax
    rcx = v10491;

    // 0x180c6d564: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9339;

    // 0x180c6d56f: add rcx, rsi
    rcx = v10505;

    // 0x180c6d585: or rax, r8
    rax = v10557;

    // 0x180c6d592: imul rcx, rax
    rcx = v10571;

    // 0x180c6d5a3: imul rax, qword ptr [rbp - 0x80]
    rax = v7204;

    // 0x180c6d5b9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6960;

    // 0x180c6d5c0: sub rax, rsi
    rax = t451;

    // 0x180c6d5d1: add rcx, rsi
    rcx = t452;

    // 0x180c6d5d4: add rcx, rax
    rcx = v10620;

    // 0x180c6d5e8: add rax, rsi
    rax = t453;

    // 0x180c6d5eb: add rax, qword ptr [rbp - 0x38]
    rax = t454;

    // 0x180c6d611: mov rsi, rdi
    rsi = v10460;

    // 0x180c6d614: imul rdx, rdi
    rdx = t455;

    // 0x180c6d618: imul rsi, rcx
    rsi = t456;

    // 0x180c6d61c: add rsi, qword ptr [rbp - 0x120]
    rsi = t457;

    // 0x180c6d62d: add rax, rdx
    rax = t458;

    // 0x180c6d634: sub rdx, rax
    rdx = v10690;

    // 0x180c6d637: add rcx, rdx
    rcx = t459;

    // 0x180c6d63e: sub rdx, rcx
    rdx = v10720;

    // 0x180c6d64b: add rdi, rdx
    rdi = t460;

    // 0x180c6d652: sub rdx, rdi
    rdx = v10740;

    // 0x180c6d65f: add rdx, r9
    rdx = t461;

    // 0x180c6d666: add rax, rsi
    rax = v10698;

    // 0x180c6d669: add rax, rcx
    rax = v10784;

    // 0x180c6d66c: add rax, rdi
    rax = v10792;

    // 0x180c6d66f: add rax, rdx
    rax = v10800;

    // 0x180c6d67c: add rcx, rax
    rcx = t462;

    // 0x180c6d67f: add rcx, qword ptr [rbp - 0x20]
    rcx = t463;

    // 0x180c6d683: mov r12, r14
    r12 = v10162;

    // 0x180c6d68d: pop rbp
    rbp = v6933;

    // 0x180397223: mov rsp, r12
    rsp = v10834;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10175;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10188;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10107;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10263;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10299;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10409;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6442;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10527;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10587;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v10878;

    // 0x180185c2c: mov r8, rcx
    r8 = v10876;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v11044;

    // 0x180185c78: imul rax, rdx
    rax = t464;

    // 0x180185c7c: mov rbp, rax
    rbp = v11064;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t465;

    // 0x180185c83: mov rcx, rax
    rcx = v11064;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t466;

    // 0x180185c8a: shr rbp, cl
    rbp = t467;

    // 0x180185ca1: xor rbp, rax
    rbp = t468;

    // 0x180185cae: imul rbp, rdx
    rbp = t469;

    // 0x180185cb2: xor rbp, r15
    rbp = t470;

    // 0x180185e2a: imul rax, rbp
    rax = t471;

    // 0x180185e2e: xor r14, r15
    r14 = t472;

    // 0x180185e31: xor r14, rax
    r14 = t473;

    // 0x180185e34: imul rsi, rbp
    rsi = t474;

    // 0x180185e38: xor rbx, r15
    rbx = t475;

    // 0x180185e3b: xor rbx, rsi
    rbx = t476;

    // 0x180185e3e: imul rdi, rbp
    rdi = t477;

    // 0x180185e42: xor rdi, r10
    rdi = t478;

    // 0x180185e45: imul r12, rbp
    r12 = t479;

    // 0x180185e50: neg r12
    r12 = t480;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t481;

    // 0x180185e6c: neg rax
    rax = t482;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t483;

    // 0x180185e88: neg rax
    rax = t484;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t485;

    // 0x180185e9a: neg r13
    r13 = t486;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t487;

    // 0x180185eac: sub rax, r9
    rax = t488;

    // 0x180185eaf: mov r8, r14
    r8 = v11147;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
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
    *(uint8_t*)0x7fff001fee7f = t496;
    *(uint8_t*)0x7fff001fee7e = t497;
    *(uint8_t*)0x7fff001fee7d = t498;
    *(uint8_t*)0x7fff001fee7c = t499;
    *(uint8_t*)0x7fff001fee7b = t500;
    *(uint8_t*)0x7fff001fee7a = t501;
    *(uint8_t*)0x7fff001fee79 = t502;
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
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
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
    *(uint8_t*)0x7fff001feebf = t510;
    *(uint8_t*)0x7fff001feebe = t511;
    *(uint8_t*)0x7fff001feebd = t512;
    *(uint8_t*)0x7fff001feebc = t513;
    *(uint8_t*)0x7fff001feebb = t514;
    *(uint8_t*)0x7fff001feeba = t515;
    *(uint8_t*)0x7fff001feeb9 = t516;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t517;
    *(uint8_t*)0x7fff001feec6 = t518;
    *(uint8_t*)0x7fff001feec5 = t519;
    *(uint8_t*)0x7fff001feec4 = t520;
    *(uint8_t*)0x7fff001feec3 = t521;
    *(uint8_t*)0x7fff001feec2 = t522;
    *(uint8_t*)0x7fff001feec1 = t523;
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
    *(uint8_t*)0x7fff001feee7 = t524;
    *(uint8_t*)0x7fff001feee6 = t525;
    *(uint8_t*)0x7fff001feee5 = t526;
    *(uint8_t*)0x7fff001feee4 = t527;
    *(uint8_t*)0x7fff001feee3 = t528;
    *(uint8_t*)0x7fff001feee2 = t529;
    *(uint8_t*)0x7fff001feee1 = t530;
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
    *(uint8_t*)0x7fff001feeff = t531;
    *(uint8_t*)0x7fff001feefe = t532;
    *(uint8_t*)0x7fff001feefd = t533;
    *(uint8_t*)0x7fff001feefc = t534;
    *(uint8_t*)0x7fff001feefb = t535;
    *(uint8_t*)0x7fff001feefa = t536;
    *(uint8_t*)0x7fff001feef9 = t537;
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
    *(uint8_t*)0x7fff001fef0f = t538;
    *(uint8_t*)0x7fff001fef0e = t539;
    *(uint8_t*)0x7fff001fef0d = t540;
    *(uint8_t*)0x7fff001fef0c = t541;
    *(uint8_t*)0x7fff001fef0b = t542;
    *(uint8_t*)0x7fff001fef0a = t543;
    *(uint8_t*)0x7fff001fef09 = t544;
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
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t559;
    *(uint8_t*)0x7fff001fef7e = t560;
    *(uint8_t*)0x7fff001fef7d = t561;
    *(uint8_t*)0x7fff001fef7c = t562;
    *(uint8_t*)0x7fff001fef7b = t563;
    *(uint8_t*)0x7fff001fef7a = t564;
    *(uint8_t*)0x7fff001fef79 = t565;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t566;
    *(uint8_t*)0x7fff001fefbe = t567;
    *(uint8_t*)0x7fff001fefbd = t568;
    *(uint8_t*)0x7fff001fefbc = t569;
    *(uint8_t*)0x7fff001fefbb = t570;
    *(uint8_t*)0x7fff001fefba = t571;
    *(uint8_t*)0x7fff001fefb9 = t572;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803efa73: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815d431e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815d432f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180638718: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180638733: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x1806387d5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180638814: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180638823: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x18063885f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063886a: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180638884: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf308bb5575594e31;

    // 0x18063888b: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x18063889f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf308bb5575594e32;

    // 0x1806388a9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3197;

    // 0x1806388b9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x50e99dceb96b6120;

    // 0x1806388bf: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1806388cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x50e99dceb96b611f;

    // 0x1806388d2: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1806388da: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3266;

    // 0x1806388f7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3314;

    // 0x18063890c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe3863a965a368606;

    // 0x180638913: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3348;

    // 0x180638a3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x180638a48: and r8d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x180638a5c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t575;
    *(uint8_t*)0x7fff001fedce = t576;
    *(uint8_t*)0x7fff001fedcd = t577;
    *(uint8_t*)0x7fff001fedcc = t578;
    *(uint8_t*)0x7fff001fedcb = t579;
    *(uint8_t*)0x7fff001fedca = t580;
    *(uint8_t*)0x7fff001fedc9 = t581;
    *(uint64_t*)0x7fff001fedc8 = v3714;

    // 0x180638a60: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3500;

    // 0x180638a6b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t582;
    *(uint8_t*)0x7fff001fed66 = t583;
    *(uint8_t*)0x7fff001fed65 = t584;
    *(uint8_t*)0x7fff001fed64 = t585;
    *(uint8_t*)0x7fff001fed63 = t586;
    *(uint8_t*)0x7fff001fed62 = t587;
    *(uint8_t*)0x7fff001fed61 = t588;
    *(uint64_t*)0x7fff001fed60 = v3751;

    // 0x180638a75: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3770;

    // 0x180638a7d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t589;
    *(uint8_t*)0x7fff001fee26 = t590;
    *(uint8_t*)0x7fff001fee25 = t591;
    *(uint8_t*)0x7fff001fee24 = t592;
    *(uint8_t*)0x7fff001fee23 = t593;
    *(uint8_t*)0x7fff001fee22 = t594;
    *(uint8_t*)0x7fff001fee21 = t595;
    *(uint64_t*)0x7fff001fee20 = v3783;

    // 0x180638a85: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t596;
    *(uint8_t*)0x7fff001feda6 = t597;
    *(uint8_t*)0x7fff001feda5 = t598;
    *(uint8_t*)0x7fff001feda4 = t599;
    *(uint8_t*)0x7fff001feda3 = t600;
    *(uint8_t*)0x7fff001feda2 = t601;
    *(uint8_t*)0x7fff001feda1 = t602;
    *(uint64_t*)0x7fff001feda0 = v3796;

    // 0x180638a93: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t603;
    *(uint8_t*)0x7fff001fed86 = t604;
    *(uint8_t*)0x7fff001fed85 = t605;
    *(uint8_t*)0x7fff001fed84 = t606;
    *(uint8_t*)0x7fff001fed83 = t607;
    *(uint8_t*)0x7fff001fed82 = t608;
    *(uint8_t*)0x7fff001fed81 = t609;
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x180638aa1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t610;
    *(uint8_t*)0x7fff001fed6e = t611;
    *(uint8_t*)0x7fff001fed6d = t612;
    *(uint8_t*)0x7fff001fed6c = t613;
    *(uint8_t*)0x7fff001fed6b = t614;
    *(uint8_t*)0x7fff001fed6a = t615;
    *(uint8_t*)0x7fff001fed69 = t616;
    *(uint64_t*)0x7fff001fed68 = v3822;

    // 0x180638aaf: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t617;
    *(uint8_t*)0x7fff001fed96 = t618;
    *(uint8_t*)0x7fff001fed95 = t619;
    *(uint8_t*)0x7fff001fed94 = t620;
    *(uint8_t*)0x7fff001fed93 = t621;
    *(uint8_t*)0x7fff001fed92 = t622;
    *(uint8_t*)0x7fff001fed91 = t623;
    *(uint64_t*)0x7fff001fed90 = v3835;

    // 0x180638abd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t624;
    *(uint8_t*)0x7fff001fed8e = t625;
    *(uint8_t*)0x7fff001fed8d = t626;
    *(uint8_t*)0x7fff001fed8c = t627;
    *(uint8_t*)0x7fff001fed8b = t628;
    *(uint8_t*)0x7fff001fed8a = t629;
    *(uint8_t*)0x7fff001fed89 = t630;
    *(uint64_t*)0x7fff001fed88 = v3848;

    // 0x180638acb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t631;
    *(uint8_t*)0x7fff001fed7e = t632;
    *(uint8_t*)0x7fff001fed7d = t633;
    *(uint8_t*)0x7fff001fed7c = t634;
    *(uint8_t*)0x7fff001fed7b = t635;
    *(uint8_t*)0x7fff001fed7a = t636;
    *(uint8_t*)0x7fff001fed79 = t637;
    *(uint64_t*)0x7fff001fed78 = v3861;

    // 0x180638ad9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t638;
    *(uint8_t*)0x7fff001fedc6 = t639;
    *(uint8_t*)0x7fff001fedc5 = t640;
    *(uint8_t*)0x7fff001fedc4 = t641;
    *(uint8_t*)0x7fff001fedc3 = t642;
    *(uint8_t*)0x7fff001fedc2 = t643;
    *(uint8_t*)0x7fff001fedc1 = t644;
    *(uint64_t*)0x7fff001fedc0 = v3874;

    // 0x180638b04: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3921;

    // 0x180638bfb: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4050;

    // 0x180638c34: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4278;

    // 0x180638c49: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4307;

    // 0x180638c9a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4411;

    // 0x180638ca8: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4440;

    // 0x180638dc8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4778;

    // 0x180638dde: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4811;

    // 0x180638f31: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5209;

    // 0x180638f7e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t645;
    *(uint8_t*)0x7fff001fedf6 = t646;
    *(uint8_t*)0x7fff001fedf5 = t647;
    *(uint8_t*)0x7fff001fedf4 = t648;
    *(uint8_t*)0x7fff001fedf3 = t649;
    *(uint8_t*)0x7fff001fedf2 = t650;
    *(uint8_t*)0x7fff001fedf1 = t651;
    *(uint64_t*)0x7fff001fedf0 = v5306;

    // 0x180638fb2: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5288;

    // 0x180638fc0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t652;
    *(uint8_t*)0x7fff001fedee = t653;
    *(uint8_t*)0x7fff001feded = t654;
    *(uint8_t*)0x7fff001fedec = t655;
    *(uint8_t*)0x7fff001fedeb = t656;
    *(uint8_t*)0x7fff001fedea = t657;
    *(uint8_t*)0x7fff001fede9 = t658;
    *(uint64_t*)0x7fff001fede8 = v5409;

    // 0x180638fe3: cmp rdx, rax
    *(bytes<0>*)<sym> = v5445;

    // 0x180639005: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5507;

    // 0x18063900f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5525;

    // 0x18063901a: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5545;

    // 0x180639036: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5590;

    // 0x18063904b: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t659;
    *(uint8_t*)0x7fff001fee46 = t660;
    *(uint8_t*)0x7fff001fee45 = t661;
    *(uint8_t*)0x7fff001fee44 = t662;
    *(uint8_t*)0x7fff001fee43 = t663;
    *(uint8_t*)0x7fff001fee42 = t664;
    *(uint8_t*)0x7fff001fee41 = t665;
    *(uint64_t*)0x7fff001fee40 = v5417;

    // 0x18063904f: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t666;
    *(uint8_t*)0x7fff001fee7e = t667;
    *(uint8_t*)0x7fff001fee7d = t668;
    *(uint8_t*)0x7fff001fee7c = t669;
    *(uint8_t*)0x7fff001fee7b = t670;
    *(uint8_t*)0x7fff001fee7a = t671;
    *(uint8_t*)0x7fff001fee79 = t672;
    *(uint64_t*)0x7fff001fee78 = v5614;

    // 0x180639096: cmp rax, r14
    *(bytes<0>*)<sym> = v5703;

    // 0x180639100: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t673;
    *(uint8_t*)0x7fff001feebe = t674;
    *(uint8_t*)0x7fff001feebd = t675;
    *(uint8_t*)0x7fff001feebc = t676;
    *(uint8_t*)0x7fff001feebb = t677;
    *(uint8_t*)0x7fff001feeba = t678;
    *(uint8_t*)0x7fff001feeb9 = t679;
    *(uint64_t*)0x7fff001feeb8 = v5892;

    // 0x1806391d9: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t680;
    *(uint8_t*)0x7fff001feec6 = t681;
    *(uint8_t*)0x7fff001feec5 = t682;
    *(uint8_t*)0x7fff001feec4 = t683;
    *(uint8_t*)0x7fff001feec3 = t684;
    *(uint8_t*)0x7fff001feec2 = t685;
    *(uint8_t*)0x7fff001feec1 = t686;
    *(uint64_t*)0x7fff001feec0 = v6188;

    // 0x180639221: and r9d, 0x1e9be74f
    *(bytes<0>*)<sym> = t687;

    // 0x180639228: cmp rcx, rax
    *(bytes<0>*)<sym> = t688;

    // 0x18063922b: adc r8d, 0
    *(bytes<0>*)<sym> = t689;

    // 0x180639232: cmp rcx, rsi
    *(bytes<0>*)<sym> = t690;

    // 0x180639235: sbb r8d, r9d
    *(bytes<0>*)<sym> = t691;

    // 0x180639238: add r8d, 0x1f4df3a7
    *(bytes<0>*)<sym> = t692;

    // 0x180639258: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t693;
    *(uint8_t*)0x7fff001fef0e = t694;
    *(uint8_t*)0x7fff001fef0d = t695;
    *(uint8_t*)0x7fff001fef0c = t696;
    *(uint8_t*)0x7fff001fef0b = t697;
    *(uint8_t*)0x7fff001fef0a = t698;
    *(uint8_t*)0x7fff001fef09 = t699;
    *(uint64_t*)0x7fff001fef08 = v6364;

    // 0x18063928f: mov qword ptr [r15 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t700;
    *(uint8_t*)0x7fff001fef7e = t701;
    *(uint8_t*)0x7fff001fef7d = t702;
    *(uint8_t*)0x7fff001fef7c = t703;
    *(uint8_t*)0x7fff001fef7b = t704;
    *(uint8_t*)0x7fff001fef7a = t705;
    *(uint8_t*)0x7fff001fef79 = t706;
    *(uint64_t*)0x7fff001fef78 = v6442;

    // 0x1806392c8: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6508;

    // 0x18063930f: mov qword ptr [r15 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t707;
    *(uint8_t*)0x7fff001fefbe = t708;
    *(uint8_t*)0x7fff001fefbd = t709;
    *(uint8_t*)0x7fff001fefbc = t710;
    *(uint8_t*)0x7fff001fefbb = t711;
    *(uint8_t*)0x7fff001fefba = t712;
    *(uint8_t*)0x7fff001fefb9 = t713;
    *(uint64_t*)0x7fff001fefb8 = v6636;

    // 0x180639320: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6655;

    // 0x180639361: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6716;

    // 0x180c6ca01: push rbp
    *(uint8_t*)0x7fff001fee37 = t714;
    *(uint8_t*)0x7fff001fee36 = t715;
    *(uint8_t*)0x7fff001fee35 = t716;
    *(uint8_t*)0x7fff001fee34 = t717;
    *(uint8_t*)0x7fff001fee33 = t718;
    *(uint8_t*)0x7fff001fee32 = t719;
    *(uint8_t*)0x7fff001fee31 = t720;
    *(uint64_t*)0x7fff001fee30 = v6933;

    // 0x180c6ca10: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t721;
    *(uint8_t*)0x7fff001feda6 = t722;
    *(uint8_t*)0x7fff001feda5 = t723;
    *(uint8_t*)0x7fff001feda4 = t724;
    *(uint8_t*)0x7fff001feda3 = t725;
    *(uint8_t*)0x7fff001feda2 = t726;
    *(uint8_t*)0x7fff001feda1 = t727;
    *(uint64_t*)0x7fff001feda0 = v6960;

    // 0x180c6ca21: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t728;
    *(uint8_t*)0x7fff001fedf6 = t729;
    *(uint8_t*)0x7fff001fedf5 = t730;
    *(uint8_t*)0x7fff001fedf4 = t731;
    *(uint8_t*)0x7fff001fedf3 = t732;
    *(uint8_t*)0x7fff001fedf2 = t733;
    *(uint8_t*)0x7fff001fedf1 = t734;
    *(uint64_t*)0x7fff001fedf0 = v6975;

    // 0x180c6ca2a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v6988;

    // 0x180c6ca39: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7001;

    // 0x180c6ca54: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf926067adb9a2bcb;

    // 0x180c6ca57: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180c6ca68: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf926067adb9a2bcc;

    // 0x180c6ca7c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t735;
    *(uint8_t*)0x7fff001fedde = t736;
    *(uint8_t*)0x7fff001feddd = t737;
    *(uint8_t*)0x7fff001feddc = t738;
    *(uint8_t*)0x7fff001feddb = t739;
    *(uint8_t*)0x7fff001fedda = t740;
    *(uint8_t*)0x7fff001fedd9 = t741;
    *(uint64_t*)0x7fff001fedd8 = v7064;

    // 0x180c6caa2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t742;
    *(uint8_t*)0x7fff001fed2e = t743;
    *(uint8_t*)0x7fff001fed2d = t744;
    *(uint8_t*)0x7fff001fed2c = t745;
    *(uint8_t*)0x7fff001fed2b = t746;
    *(uint8_t*)0x7fff001fed2a = t747;
    *(uint8_t*)0x7fff001fed29 = t748;
    *(uint64_t*)0x7fff001fed28 = v7099;

    // 0x180c6cab8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t749;
    *(uint8_t*)0x7fff001fed3e = t750;
    *(uint8_t*)0x7fff001fed3d = t751;
    *(uint8_t*)0x7fff001fed3c = t752;
    *(uint8_t*)0x7fff001fed3b = t753;
    *(uint8_t*)0x7fff001fed3a = t754;
    *(uint8_t*)0x7fff001fed39 = t755;
    *(uint64_t*)0x7fff001fed38 = v7124;

    // 0x180c6cac7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t756;
    *(uint8_t*)0x7fff001fedfe = t757;
    *(uint8_t*)0x7fff001fedfd = t758;
    *(uint8_t*)0x7fff001fedfc = t759;
    *(uint8_t*)0x7fff001fedfb = t760;
    *(uint8_t*)0x7fff001fedfa = t761;
    *(uint8_t*)0x7fff001fedf9 = t762;
    *(uint64_t*)0x7fff001fedf8 = v7137;

    // 0x180c6cadb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t763;
    *(uint8_t*)0x7fff001fed1e = t764;
    *(uint8_t*)0x7fff001fed1d = t765;
    *(uint8_t*)0x7fff001fed1c = t766;
    *(uint8_t*)0x7fff001fed1b = t767;
    *(uint8_t*)0x7fff001fed1a = t768;
    *(uint8_t*)0x7fff001fed19 = t769;
    *(uint64_t*)0x7fff001fed18 = v7152;

    // 0x180c6caea: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t770;
    *(uint8_t*)0x7fff001fedbe = t771;
    *(uint8_t*)0x7fff001fedbd = t772;
    *(uint8_t*)0x7fff001fedbc = t773;
    *(uint8_t*)0x7fff001fedbb = t774;
    *(uint8_t*)0x7fff001fedba = t775;
    *(uint8_t*)0x7fff001fedb9 = t776;
    *(uint64_t*)0x7fff001fedb8 = v7165;

    // 0x180c6caf6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t777;
    *(uint8_t*)0x7fff001fedae = t778;
    *(uint8_t*)0x7fff001fedad = t779;
    *(uint8_t*)0x7fff001fedac = t780;
    *(uint8_t*)0x7fff001fedab = t781;
    *(uint8_t*)0x7fff001fedaa = t782;
    *(uint8_t*)0x7fff001feda9 = t783;
    *(uint64_t*)0x7fff001feda8 = v7178;

    // 0x180c6cb05: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7191;

    // 0x180c6cb11: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t784;
    *(uint8_t*)0x7fff001fedb6 = t785;
    *(uint8_t*)0x7fff001fedb5 = t786;
    *(uint8_t*)0x7fff001fedb4 = t787;
    *(uint8_t*)0x7fff001fedb3 = t788;
    *(uint8_t*)0x7fff001fedb2 = t789;
    *(uint8_t*)0x7fff001fedb1 = t790;
    *(uint64_t*)0x7fff001fedb0 = v7204;

    // 0x180c6cb1d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xba;
    *(uint8_t*)0x7fff001fed26 = 0x77;
    *(uint8_t*)0x7fff001fed25 = 0x8f;
    *(uint8_t*)0x7fff001fed24 = 0xe6;
    *(uint8_t*)0x7fff001fed23 = 0xc2;
    *(uint8_t*)0x7fff001fed22 = 0x7;
    *(uint8_t*)0x7fff001fed21 = 0x31;
    *(uint64_t*)0x7fff001fed20 = v7217;

    // 0x180c6cb2e: movzx r14d, byte ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t791;

    // 0x180c6cb3d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t792;
    *(uint8_t*)0x7fff001fee06 = t793;
    *(uint8_t*)0x7fff001fee05 = t794;
    *(uint8_t*)0x7fff001fee04 = t795;
    *(uint8_t*)0x7fff001fee03 = t796;
    *(uint8_t*)0x7fff001fee02 = t797;
    *(uint8_t*)0x7fff001fee01 = t798;
    *(uint64_t*)0x7fff001fee00 = v6973;

    // 0x180c6cb52: cmp rsi, rcx
    *(bytes<0>*)<sym> = t799;

    // 0x180c6cb55: adc r11d, 0
    *(bytes<0>*)<sym> = t800;

    // 0x180c6cbc8: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t801;
    *(uint8_t*)0x7fff001fee0e = t802;
    *(uint8_t*)0x7fff001fee0d = t803;
    *(uint8_t*)0x7fff001fee0c = t804;
    *(uint8_t*)0x7fff001fee0b = t805;
    *(uint8_t*)0x7fff001fee0a = t806;
    *(uint8_t*)0x7fff001fee09 = t807;
    *(uint64_t*)0x7fff001fee08 = v7297;

    // 0x180c6cbcc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t808;
    *(uint8_t*)0x7fff001fee1e = t809;
    *(uint8_t*)0x7fff001fee1d = t810;
    *(uint8_t*)0x7fff001fee1c = t811;
    *(uint8_t*)0x7fff001fee1b = t812;
    *(uint8_t*)0x7fff001fee1a = t813;
    *(uint8_t*)0x7fff001fee19 = t814;
    *(uint64_t*)0x7fff001fee18 = v7412;

    // 0x180c6cbe5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7465;

    // 0x180c6cc32: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7554;

    // 0x180c6cc4e: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t815;
    *(uint8_t*)0x7fff001fed66 = t816;
    *(uint8_t*)0x7fff001fed65 = t817;
    *(uint8_t*)0x7fff001fed64 = t818;
    *(uint8_t*)0x7fff001fed63 = t819;
    *(uint8_t*)0x7fff001fed62 = t820;
    *(uint8_t*)0x7fff001fed61 = t821;
    *(uint64_t*)0x7fff001fed60 = v7348;

    // 0x180c6cc87: cmp r14, rcx
    *(bytes<0>*)<sym> = t822;

    // 0x180c6cc8e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7676;

    // 0x180c6cc99: and r9d, ebx
    *(bytes<0>*)<sym> = t823;

    // 0x180c6ccc5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7077;

    // 0x180c6ccd5: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v7150;

    // 0x180c6cd1a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t824;
    *(uint8_t*)0x7fff001fed56 = t825;
    *(uint8_t*)0x7fff001fed55 = t826;
    *(uint8_t*)0x7fff001fed54 = t827;
    *(uint8_t*)0x7fff001fed53 = t828;
    *(uint8_t*)0x7fff001fed52 = t829;
    *(uint8_t*)0x7fff001fed51 = t830;
    *(uint64_t*)0x7fff001fed50 = v7875;

    // 0x180c6ce02: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t831;
    *(uint8_t*)0x7fff001fede6 = t832;
    *(uint8_t*)0x7fff001fede5 = t833;
    *(uint8_t*)0x7fff001fede4 = t834;
    *(uint8_t*)0x7fff001fede3 = t835;
    *(uint8_t*)0x7fff001fede2 = t836;
    *(uint8_t*)0x7fff001fede1 = t837;
    *(uint64_t*)0x7fff001fede0 = v7692;

    // 0x180c6ce0e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t838;
    *(uint8_t*)0x7fff001fee1e = t839;
    *(uint8_t*)0x7fff001fee1d = t840;
    *(uint8_t*)0x7fff001fee1c = t841;
    *(uint8_t*)0x7fff001fee1b = t842;
    *(uint8_t*)0x7fff001fee1a = t843;
    *(uint8_t*)0x7fff001fee19 = t844;
    *(uint64_t*)0x7fff001fee18 = v8160;

    // 0x180c6ce20: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8193;

    // 0x180c6ce32: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8216;

    // 0x180c6ce4a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t845;
    *(uint8_t*)0x7fff001fed5e = t846;
    *(uint8_t*)0x7fff001fed5d = t847;
    *(uint8_t*)0x7fff001fed5c = t848;
    *(uint8_t*)0x7fff001fed5b = t849;
    *(uint8_t*)0x7fff001fed5a = t850;
    *(uint8_t*)0x7fff001fed59 = t851;
    *(uint64_t*)0x7fff001fed58 = v8248;

    // 0x180c6ce93: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t852;
    *(uint8_t*)0x7fff001fed6e = t853;
    *(uint8_t*)0x7fff001fed6d = t854;
    *(uint8_t*)0x7fff001fed6c = t855;
    *(uint8_t*)0x7fff001fed6b = t856;
    *(uint8_t*)0x7fff001fed6a = t857;
    *(uint8_t*)0x7fff001fed69 = t858;
    *(uint64_t*)0x7fff001fed68 = v8335;

    // 0x180c6ceab: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8359;

    // 0x180c6ceff: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe164bf7274fff16c;

    // 0x180c6cfb8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xd0;

    // 0x180c6cfc4: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v6923;

    // 0x180c6cfdc: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8721;

    // 0x180c6d027: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb2baff75a3dd8d83;

    // 0x180c6d03e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8830;

    // 0x180c6d053: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8849;

    // 0x180c6d0a7: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb22c5d23f1503bd7;

    // 0x180c6d0ba: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb22c5d23f1503bd8;

    // 0x180c6d0fa: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001fed0f = t859;
    *(uint8_t*)0x7fff001fed0e = t860;
    *(uint8_t*)0x7fff001fed0d = t861;
    *(uint8_t*)0x7fff001fed0c = t862;
    *(uint8_t*)0x7fff001fed0b = t863;
    *(uint8_t*)0x7fff001fed0a = t864;
    *(uint8_t*)0x7fff001fed09 = t865;
    *(uint64_t*)0x7fff001fed08 = v9036;

    // 0x180c6d1e1: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9299;

    // 0x180c6d227: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t866;
    *(uint8_t*)0x7fff001fedfe = t867;
    *(uint8_t*)0x7fff001fedfd = t868;
    *(uint8_t*)0x7fff001fedfc = t869;
    *(uint8_t*)0x7fff001fedfb = t870;
    *(uint8_t*)0x7fff001fedfa = t871;
    *(uint8_t*)0x7fff001fedf9 = t872;
    *(uint64_t*)0x7fff001fedf8 = v9392;

    // 0x180c6d251: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9339;

    // 0x180c6d25f: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t873;
    *(uint8_t*)0x7fff001fed96 = t874;
    *(uint8_t*)0x7fff001fed95 = t875;
    *(uint8_t*)0x7fff001fed94 = t876;
    *(uint8_t*)0x7fff001fed93 = t877;
    *(uint8_t*)0x7fff001fed92 = t878;
    *(uint8_t*)0x7fff001fed91 = t879;
    *(uint64_t*)0x7fff001fed90 = v9485;

    // 0x180c6d2a5: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9556;

    // 0x180c6d2de: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t880;
    *(uint8_t*)0x7fff001fedf6 = t881;
    *(uint8_t*)0x7fff001fedf5 = t882;
    *(uint8_t*)0x7fff001fedf4 = t883;
    *(uint8_t*)0x7fff001fedf3 = t884;
    *(uint8_t*)0x7fff001fedf2 = t885;
    *(uint8_t*)0x7fff001fedf1 = t886;
    *(uint64_t*)0x7fff001fedf0 = v9634;

    // 0x180c6d315: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9722;

    // 0x180c6d336: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9772;

    // 0x180c6d347: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t887;
    *(uint8_t*)0x7fff001fedde = t888;
    *(uint8_t*)0x7fff001feddd = t889;
    *(uint8_t*)0x7fff001feddc = t890;
    *(uint8_t*)0x7fff001feddb = t891;
    *(uint8_t*)0x7fff001fedda = t892;
    *(uint8_t*)0x7fff001fedd9 = t893;
    *(uint64_t*)0x7fff001fedd8 = v9816;

    // 0x180c6d377: and r15d, r11d
    *(bytes<0>*)<sym> = t894;

    // 0x180c6d39b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t895;

    // 0x180c6d39e: adc r11d, eax
    *(bytes<0>*)<sym> = t896;

    // 0x180c6d3a4: cmp rdx, rdi
    *(bytes<0>*)<sym> = t897;

    // 0x180c6d3a7: sbb r11d, r15d
    *(bytes<0>*)<sym> = t898;

    // 0x180c6d3bf: mov word ptr [rax + rcx], dx
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint16_t*)0x7fff001fed08 = 0x0;

    // 0x180c6d45c: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t899;
    *(uint8_t*)0x7fff001fee16 = t900;
    *(uint8_t*)0x7fff001fee15 = t901;
    *(uint8_t*)0x7fff001fee14 = t902;
    *(uint8_t*)0x7fff001fee13 = t903;
    *(uint8_t*)0x7fff001fee12 = t904;
    *(uint8_t*)0x7fff001fee11 = t905;
    *(uint64_t*)0x7fff001fee10 = v10149;

    // 0x180c6d467: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t899;
    *(uint8_t*)0x7fff001fee46 = t900;
    *(uint8_t*)0x7fff001fee45 = t901;
    *(uint8_t*)0x7fff001fee44 = t902;
    *(uint8_t*)0x7fff001fee43 = t903;
    *(uint8_t*)0x7fff001fee42 = t904;
    *(uint8_t*)0x7fff001fee41 = t905;
    *(uint64_t*)0x7fff001fee40 = v10149;

    // 0x180c6d46e: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t906;
    *(uint8_t*)0x7fff001fee7e = t907;
    *(uint8_t*)0x7fff001fee7d = t908;
    *(uint8_t*)0x7fff001fee7c = t909;
    *(uint8_t*)0x7fff001fee7b = t910;
    *(uint8_t*)0x7fff001fee7a = t911;
    *(uint8_t*)0x7fff001fee79 = t912;
    *(uint64_t*)0x7fff001fee78 = v10175;

    // 0x180c6d476: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t913;
    *(uint8_t*)0x7fff001feebe = t914;
    *(uint8_t*)0x7fff001feebd = t915;
    *(uint8_t*)0x7fff001feebc = t916;
    *(uint8_t*)0x7fff001feebb = t917;
    *(uint8_t*)0x7fff001feeba = t918;
    *(uint8_t*)0x7fff001feeb9 = t919;
    *(uint64_t*)0x7fff001feeb8 = v10188;

    // 0x180c6d47a: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t920;
    *(uint8_t*)0x7fff001feec6 = t921;
    *(uint8_t*)0x7fff001feec5 = t922;
    *(uint8_t*)0x7fff001feec4 = t923;
    *(uint8_t*)0x7fff001feec3 = t924;
    *(uint8_t*)0x7fff001feec2 = t925;
    *(uint8_t*)0x7fff001feec1 = t926;
    *(uint64_t*)0x7fff001feec0 = v10107;

    // 0x180c6d493: movzx eax, al
    *(bytes<0>*)<sym> = t927;
    *(bytes<0>*)<sym> = t928;

    // 0x180c6d4a7: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t929;
    *(uint8_t*)0x7fff001feee6 = t930;
    *(uint8_t*)0x7fff001feee5 = t931;
    *(uint8_t*)0x7fff001feee4 = t932;
    *(uint8_t*)0x7fff001feee3 = t933;
    *(uint8_t*)0x7fff001feee2 = t934;
    *(uint8_t*)0x7fff001feee1 = t935;
    *(uint64_t*)0x7fff001feee0 = v10263;

    // 0x180c6d4ae: mov eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t936;

    // 0x180c6d4c2: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t937;
    *(uint8_t*)0x7fff001fef0e = t938;
    *(uint8_t*)0x7fff001fef0d = t939;
    *(uint8_t*)0x7fff001fef0c = t940;
    *(uint8_t*)0x7fff001fef0b = t941;
    *(uint8_t*)0x7fff001fef0a = t942;
    *(uint8_t*)0x7fff001fef09 = t943;
    *(uint64_t*)0x7fff001fef08 = v10299;

    // 0x180c6d514: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t944;
    *(uint8_t*)0x7fff001fef66 = t945;
    *(uint8_t*)0x7fff001fef65 = t946;
    *(uint8_t*)0x7fff001fef64 = t947;
    *(uint8_t*)0x7fff001fef63 = t948;
    *(uint8_t*)0x7fff001fef62 = t949;
    *(uint8_t*)0x7fff001fef61 = t950;
    *(uint64_t*)0x7fff001fef60 = v10409;

    // 0x180c6d572: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10527;

    // 0x180c6d5a8: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t951;
    *(uint8_t*)0x7fff001fefbe = t952;
    *(uint8_t*)0x7fff001fefbd = t953;
    *(uint8_t*)0x7fff001fefbc = t954;
    *(uint8_t*)0x7fff001fefbb = t955;
    *(uint8_t*)0x7fff001fefba = t956;
    *(uint8_t*)0x7fff001fefb9 = t957;
    *(uint64_t*)0x7fff001fefb8 = v10587;

    // 0x180c6d5d7: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t958;
    *(uint8_t*)0x7fff001fefde = t959;
    *(uint8_t*)0x7fff001fefdd = t960;
    *(uint8_t*)0x7fff001fefdc = t961;
    *(uint8_t*)0x7fff001fefdb = t962;
    *(uint8_t*)0x7fff001fefda = t963;
    *(uint8_t*)0x7fff001fefd9 = t964;
    *(uint64_t*)0x7fff001fefd8 = v10628;

    // 0x180c6d5ef: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t965;
    *(uint8_t*)0x7fff001fefe6 = t966;
    *(uint8_t*)0x7fff001fefe5 = t967;
    *(uint8_t*)0x7fff001fefe4 = t968;
    *(uint8_t*)0x7fff001fefe3 = t969;
    *(uint8_t*)0x7fff001fefe2 = t970;
    *(uint8_t*)0x7fff001fefe1 = t971;
    *(uint64_t*)0x7fff001fefe0 = v10657;

    // 0x180397226: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x18039722b;

    // 0x180397233: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x180397238;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t972;
    *(uint8_t*)0x7fff001feff6 = t973;
    *(uint8_t*)0x7fff001feff5 = t974;
    *(uint8_t*)0x7fff001feff4 = t975;
    *(uint8_t*)0x7fff001feff3 = t976;
    *(uint8_t*)0x7fff001feff2 = t977;
    *(uint8_t*)0x7fff001feff1 = t978;
    *(uint64_t*)0x7fff001feff0 = v10884;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t979;
    *(uint8_t*)0x7fff001fefee = t980;
    *(uint8_t*)0x7fff001fefed = t981;
    *(uint8_t*)0x7fff001fefec = t982;
    *(uint8_t*)0x7fff001fefeb = t983;
    *(uint8_t*)0x7fff001fefea = t984;
    *(uint8_t*)0x7fff001fefe9 = t985;
    *(uint64_t*)0x7fff001fefe8 = v10888;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t986;
    *(uint8_t*)0x7fff001fefe6 = t987;
    *(uint8_t*)0x7fff001fefe5 = t988;
    *(uint8_t*)0x7fff001fefe4 = t989;
    *(uint8_t*)0x7fff001fefe3 = t990;
    *(uint8_t*)0x7fff001fefe2 = t991;
    *(uint8_t*)0x7fff001fefe1 = t992;
    *(uint64_t*)0x7fff001fefe0 = v10908;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10898;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t993;
    *(uint8_t*)0x7fff001fefd6 = t994;
    *(uint8_t*)0x7fff001fefd5 = t995;
    *(uint8_t*)0x7fff001fefd4 = t996;
    *(uint8_t*)0x7fff001fefd3 = t997;
    *(uint8_t*)0x7fff001fefd2 = t998;
    *(uint8_t*)0x7fff001fefd1 = t999;
    *(uint64_t*)0x7fff001fefd0 = v10904;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t1000;
    *(uint8_t*)0x7fff001fefce = t1001;
    *(uint8_t*)0x7fff001fefcd = t1002;
    *(uint8_t*)0x7fff001fefcc = t1003;
    *(uint8_t*)0x7fff001fefcb = t1004;
    *(uint8_t*)0x7fff001fefca = t1005;
    *(uint8_t*)0x7fff001fefc9 = t1006;
    *(uint64_t*)0x7fff001fefc8 = v10862;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1007;
    *(uint8_t*)0x7fff001fefc6 = t1008;
    *(uint8_t*)0x7fff001fefc5 = t1009;
    *(uint8_t*)0x7fff001fefc4 = t1010;
    *(uint8_t*)0x7fff001fefc3 = t1011;
    *(uint8_t*)0x7fff001fefc2 = t1012;
    *(uint8_t*)0x7fff001fefc1 = t1013;
    *(uint64_t*)0x7fff001fefc0 = v10918;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t1014;
    *(uint8_t*)0x7fff001fefbe = t1015;
    *(uint8_t*)0x7fff001fefbd = t1016;
    *(uint8_t*)0x7fff001fefbc = t1017;
    *(uint8_t*)0x7fff001fefbb = t1018;
    *(uint8_t*)0x7fff001fefba = t1019;
    *(uint8_t*)0x7fff001fefb9 = t1020;
    *(uint64_t*)0x7fff001fefb8 = v10896;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v11046;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t1021;
    *(uint8_t*)0x7fff001fef9e = t1022;
    *(uint8_t*)0x7fff001fef9d = t1023;
    *(uint8_t*)0x7fff001fef9c = t1024;
    *(uint8_t*)0x7fff001fef9b = t1025;
    *(uint8_t*)0x7fff001fef9a = t1026;
    *(uint8_t*)0x7fff001fef99 = t1027;
    *(uint64_t*)0x7fff001fef98 = v11046;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1028;
    *(uint8_t*)0xa7a9e26ed394751e = t1028;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1029;
    *(uint8_t*)0xa7a9e26ed394751e = t1029;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1030;
    *(uint8_t*)0xa7a9e26ed394751e = t1030;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1031;
    *(uint8_t*)0xa7a9e26ed394751e = t1031;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1032;
    *(uint8_t*)0xa7a9e26ed394751e = t1032;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1033;
    *(uint8_t*)0xa7a9e26ed394751e = t1033;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1034;
    *(uint8_t*)0xa7a9e26ed394751e = t1034;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1035;
    *(uint8_t*)0xa7a9e26ed394751e = t1035;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1036;
    *(uint8_t*)0xa7a9e26ed394751e = t1036;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1037;
    *(uint8_t*)0xa7a9e26ed394751e = t1037;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1038;
    *(uint8_t*)0xa7a9e26ed394751e = t1038;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1039;
    *(uint8_t*)0xa7a9e26ed394751e = t1039;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1040;
    *(uint8_t*)0xa7a9e26ed394751e = t1040;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1041;
    *(uint8_t*)0xa7a9e26ed394751e = t1041;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1042;
    *(uint8_t*)0xa7a9e26ed394751e = t1042;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1043;
    *(uint8_t*)0xa7a9e26ed394751e = t1043;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1044;
    *(uint8_t*)0xa7a9e26ed394751e = t1044;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1045;
    *(uint8_t*)0xa7a9e26ed394751e = t1045;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1046;
    *(uint8_t*)0xa7a9e26ed394751e = t1046;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1047;
    *(uint8_t*)0xa7a9e26ed394751e = t1047;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1048;
    *(uint8_t*)0xa7a9e26ed394751e = t1048;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1049;
    *(uint8_t*)0xa7a9e26ed394751e = t1049;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1050;
    *(uint8_t*)0xa7a9e26ed394751e = t1050;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1051;
    *(uint8_t*)0xa7a9e26ed394751e = t1051;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1052;
    *(uint8_t*)0xa7a9e26ed394751e = t1052;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1053;
    *(uint8_t*)0xa7a9e26ed394751e = t1053;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1054;
    *(uint8_t*)0xa7a9e26ed394751e = t1054;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1055;
    *(uint8_t*)0xa7a9e26ed394751e = t1055;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1056;
    *(uint8_t*)0xa7a9e26ed394751e = t1056;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1057;
    *(uint8_t*)0xa7a9e26ed394751e = t1057;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1058;
    *(uint8_t*)0xa7a9e26ed394751e = t1058;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1059;
    *(uint8_t*)0xa7a9e26ed394751e = t1059;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1060;
    *(uint8_t*)0xa7a9e26ed394751e = t1060;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1061;
    *(uint8_t*)0xa7a9e26ed394751e = t1061;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1062;
    *(uint8_t*)0xa7a9e26ed394751e = t1062;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1063;
    *(uint8_t*)0xa7a9e26ed394751e = t1063;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1064;
    *(uint8_t*)0xa7a9e26ed394751e = t1064;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1065;
    *(uint8_t*)0xa7a9e26ed394751e = t1065;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1066;
    *(uint8_t*)0xa7a9e26ed394751e = t1066;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1067;
    *(uint8_t*)0xa7a9e26ed394751e = t1067;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1068;
    *(uint8_t*)0xa7a9e26ed394751e = t1068;
```
