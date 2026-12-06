# Devirtualized pseudocode — chain bdll_1803d0331

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d0331` |
| seed | `0x963275357d99ea54` |
| insns_emulated | `4000` |
| expected_insns | `1325` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x89e5e8b12d22de55` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1287 |
| raw mem_writes | 6504 |
| stmts after lifting | 2737 |
| constant-only writes before fold | 1238 |
| constant-only writes after fold  | 1238 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 653 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0xf8acd178af2d14d4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x89e5e8b12d22de57
```

## CSE common sub-expressions

```
    t1 = (v2972 ^ v2970)
    t2 = (v2974 * v2970)
    t3 = (v2985 >> 0x3c)
    t4 = (v2994 >> 0x20)
    t5 = (v2996 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
    t6 = (v3003 ^ v2981)
    t7 = (v3019 ^ v3017)
    t8 = (v3021 * v3017)
    t9 = (v3032 >> 0x3c)
   t10 = (v3041 >> 0x20)
   t11 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
   t12 = (v3010 * v2970)
   t13 = (v3050 ^ v3028)
   t14 = (v3061 * v3017)
   t15 = (v3068 ^ v3057)
   t16 = (v3081 ^ v3079)
   t17 = (v3083 * v3079)
   t18 = (v3094 >> 0x3c)
   t19 = (v3103 >> 0x20)
   t20 = (v3105 >> (zext<64>(extract<7:0>(v3096)) & 0x3f))
   t21 = (v3119 ^ v3072)
   t22 = (v3112 ^ v3090)
   t23 = (v3128 * v3079)
   t24 = (v3135 ^ v3057)
   t25 = (v3146 ^ v3139)
   t26 = (v3148 | v3121)
   t27 = concat(0x0, ((v3171 == 1) ? 0x1 : 0x0))
   t28 = (v3177 ^ v3175)
   t29 = (v3179 * v3175)
   t30 = (v3190 >> 0x3c)
   t31 = (v3199 >> 0x20)
   t32 = (v3201 >> (zext<64>(extract<7:0>(v3192)) & 0x3f))
   t33 = (v3208 ^ v3186)
   t34 = (v3215 * v3175)
   t35 = (v3222 ^ v3057)
   t36 = concat(0x0, ((v3241 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3247)
   t38 = (v3248 * v3266)
   t39 = (v3268 + v2234)
   t40 = (v3395 ^ v3391)
   t41 = (v3397 * v3391)
   t42 = (v3408 >> 0x3c)
   t43 = (v3417 >> 0x20)
   t44 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t45 = (v3426 ^ v3404)
   t46 = (v3443 * v3391)
   t47 = (v3456 ^ v3454)
   t48 = (v3458 * v3454)
   t49 = (v3469 >> 0x3c)
   t50 = (v3478 >> 0x20)
   t51 = (v3480 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t52 = (v3487 ^ v3465)
   t53 = (v3494 * v3454)
   t54 = (v3450 ^ v3501)
   t55 = (v3512 ^ v3505)
   t56 = (v3523 ^ v3521)
   t57 = (v3525 * v3521)
   t58 = (v3536 >> 0x3c)
   t59 = (v3545 >> 0x20)
   t60 = (v3547 >> (zext<64>(extract<7:0>(v3538)) & 0x3f))
   t61 = (v3554 ^ v3532)
   t62 = (v3561 * v3521)
   t63 = (v3568 ^ v3501)
   t64 = (v3590 ^ v3572)
   t65 = (v3592 | v3514)
   t66 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
   t67 = (v3617 ^ v3615)
   t68 = (v3619 * v3615)
   t69 = (v3630 >> 0x3c)
   t70 = (v3639 >> 0x20)
   t71 = (v3641 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t72 = (v3648 ^ v3626)
   t73 = (v3655 * v3615)
   t74 = (v3662 ^ v3501)
   t75 = concat(0x0, ((v3681 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3821)
   t77 = (v3822 * v3435)
   t78 = (v3854 + v3840)
   t79 = (v3936 & v3932)
   t80 = (v3945 + v3934)
   t81 = (v3947 & v3932)
   t82 = (v3962 >> 0x27)
   t83 = zext<?>(v3981)
   t84 = zext<?>(v3984)
   t85 = (v3985 << 0x27)
   t86 = (v3993 | v3955)
   t87 = (v4007 - v4000)
   t88 = (v4068 & v3932)
   t89 = zext<?>(v4085)
   t90 = zext<?>(v4088)
   t91 = zext<?>(v4105)
   t92 = (v4047 + 0x1000)
   t93 = (v4122 & v3932)
   t94 = zext<?>(v4147)
   t95 = zext<?>(v4156)
   t96 = zext<?>(v4164)
   t97 = -(v4183)
   t98 = (v4185 & v3932)
   t99 = -(v3964)
  t100 = (v4232 & v3932)
  t101 = concat(0x0, (((~(v4261) & ~(v4265)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4288)
  t103 = zext<?>(v4297)
  t104 = zext<?>(v4317)
  t105 = zext<?>(v4333)
  t106 = zext<?>(v4341)
  t107 = concat(extract<63:8>(v4349), (extract<7:0>(v4341) & extract<7:0>(v4164)))
  t108 = concat(extract<63:8>(v4349), ((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164)))
  t109 = (v4114 << 0x27)
  t110 = (v4365 | v4070)
  t111 = (v4381 ^ v4379)
  t112 = (v4383 * v4379)
  t113 = (v4394 >> 0x3c)
  t114 = (v4403 >> 0x20)
  t115 = (v4405 >> (zext<64>(extract<7:0>(v4396)) & 0x3f))
  t116 = (v4421 ^ v4419)
  t117 = (v4423 * v4419)
  t118 = (v4434 >> 0x3c)
  t119 = (v4443 >> 0x20)
  t120 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
  t121 = (v4412 ^ v4390)
  t122 = (v4459 * v4379)
  t123 = (v4452 ^ v4430)
  t124 = (v4470 * v4419)
  t125 = (v4477 ^ v4466)
  t126 = (v4488 ^ v4481)
  t127 = (v4499 ^ v4497)
  t128 = (v4501 * v4497)
  t129 = (v4512 >> 0x3c)
  t130 = (v4521 >> 0x20)
  t131 = (v4523 >> (zext<64>(extract<7:0>(v4514)) & 0x3f))
  t132 = (v4530 ^ v4508)
  t133 = (v4537 * v4497)
  t134 = (v4544 ^ v4466)
  t135 = (v4555 ^ v4548)
  t136 = (v4557 | v4490)
  t137 = (v4372 ^ v4571)
  t138 = (v4573 * v4571)
  t139 = (v4584 >> 0x3c)
  t140 = (v4593 >> 0x20)
  t141 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
  t142 = (v4602 ^ v4580)
  t143 = (v4609 * v4571)
  t144 = (v4616 ^ v4466)
  t145 = (v4627 ^ v4620)
  t146 = (v4629 | v4564)
  t147 = concat(extract<63:8>(v4564), ((v4641 == 0) ? 0x1 : 0x0))
  t148 = (v4000 - v4645)
  t149 = concat(extract<63:8>(v4349), ~(((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164))))
  t150 = concat(extract<63:8>(v4564), (((v4641 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164)))))
  t151 = concat(extract<63:8>(v4342), (extract<7:0>(v4341) & (((v4641 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164))))))
  t152 = concat(extract<63:8>(v4342), ((extract<7:0>(v4341) & (((v4641 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164))))) ^ (((v4641 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164))))))
  t153 = zext<?>(v4695)
  t154 = (v4009 * v4696)
  t155 = (v4663 + v4709)
  t156 = (v4731 ^ v4727)
  t157 = (v4733 * v4727)
  t158 = (v4744 >> 0x3c)
  t159 = (v4753 >> 0x20)
  t160 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
  t161 = (v4762 ^ v4740)
  t162 = (v4769 * v4727)
  t163 = (v4776 ^ v3057)
  t164 = (v4798 + v4780)
  t165 = (v4800 * v3248)
  t166 = (v4832 - v4808)
  t167 = (v4848 & v4846)
  t168 = (v4886 >> 0x24)
  t169 = (v4878 & v4846)
  t170 = zext<?>(v4930)
  t171 = zext<?>(v4947)
  t172 = (v4956 << 0x24)
  t173 = (v4964 | v4915)
  t174 = (v4980 ^ v4978)
  t175 = (v4982 * v4978)
  t176 = (v4993 >> 0x3c)
  t177 = (v5002 >> 0x20)
  t178 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
  t179 = (v5011 ^ v4989)
  t180 = (v5027 ^ v5025)
  t181 = (v5029 * v5025)
  t182 = (v5040 >> 0x3c)
  t183 = (v5049 >> 0x20)
  t184 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t185 = (v5018 * v4978)
  t186 = (v5058 ^ v5036)
  t187 = (v5069 * v5025)
  t188 = (v5076 ^ v5065)
  t189 = (v5106 - v5080)
  t190 = (v5118 ^ v5116)
  t191 = (v5120 * v5116)
  t192 = (v5131 >> 0x3c)
  t193 = (v5140 >> 0x20)
  t194 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t195 = (v5156 + v5108)
  t196 = (v5149 ^ v5127)
  t197 = (v5166 * v5116)
  t198 = (v5179 ^ v5177)
  t199 = (v5181 * v5177)
  t200 = (v5192 >> 0x3c)
  t201 = (v5201 >> 0x20)
  t202 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t203 = (v5210 ^ v5188)
  t204 = (v5217 * v5177)
  t205 = (v5173 ^ v5224)
  t206 = (v5235 ^ v5228)
  t207 = (v5246 ^ v5244)
  t208 = (v5248 * v5244)
  t209 = (v5259 >> 0x3c)
  t210 = (v5268 >> 0x20)
  t211 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t212 = (v5277 ^ v5255)
  t213 = (v5284 * v5244)
  t214 = (v5291 ^ v5224)
  t215 = (v5302 ^ v5295)
  t216 = concat(0x0, ((v5316 == 1) ? 0x1 : 0x0))
  t217 = (v5329 ^ v5327)
  t218 = (v5331 * v5327)
  t219 = (v5342 >> 0x3c)
  t220 = (v5351 >> 0x20)
  t221 = (v5353 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
  t222 = (v5360 ^ v5338)
  t223 = (v5367 * v5327)
  t224 = (v5374 ^ v5224)
  t225 = (v5385 ^ v5378)
  t226 = (v5387 | v5237)
  t227 = (v5311 | v5394)
  t228 = concat(extract<63:8>(v5237), ((v5417 == 0) ? 0x1 : 0x0))
  t229 = (v5423 ^ v5421)
  t230 = (v5425 * v5421)
  t231 = (v5436 >> 0x3c)
  t232 = (v5445 >> 0x20)
  t233 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
  t234 = (v5454 ^ v5432)
  t235 = (v5461 * v5421)
  t236 = concat(extract<63:8>(v5237), 0x0)
  t237 = (v5468 ^ v5065)
  t238 = concat(0x0, ((v5503 == 0) ? 0x1 : 0x0))
  t239 = concat(0xee5ed0fbe2b91f, ((v5503 == 1) ? 0x1 : 0x0))
  t240 = (v5518 ^ v5516)
  t241 = (v5520 * v5516)
  t242 = (v5531 >> 0x3c)
  t243 = (v5540 >> 0x20)
  t244 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
  t245 = (v5549 ^ v5527)
  t246 = (v5556 * v5516)
  t247 = (v5563 ^ v5065)
  t248 = concat(0x0, ((v5596 == 0) ? 0x1 : 0x0))
  t249 = concat(0x0, ((v5596 == 1) ? 0x1 : 0x0))
  t250 = (v4971 ^ v5609)
  t251 = (v5611 * v5609)
  t252 = (v5622 >> 0x3c)
  t253 = (v5631 >> 0x20)
  t254 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
  t255 = (v5640 ^ v5618)
  t256 = (v5647 * v5609)
  t257 = (v5654 ^ v5065)
  t258 = concat(0x0, ((v5687 == 0) ? 0x1 : 0x0))
  t259 = concat(0x0, ((v5687 == 1) ? 0x1 : 0x0))
  t260 = (v4729 ^ v5744)
  t261 = (v5746 * v5744)
  t262 = (v5757 >> 0x3c)
  t263 = (v5766 >> 0x20)
  t264 = (v5768 >> (zext<64>(extract<7:0>(v5759)) & 0x3f))
  t265 = (v5775 ^ v5753)
  t266 = (v5782 * v5744)
  t267 = (v5789 ^ v3501)
  t268 = (v5823 - v5815)
  t269 = (v5833 + v5825)
  t270 = (v5898 - v5847)
  t271 = (v6385 - v5847)
  t272 = (v6447 + v6397)
  t273 = (v6790 - v5847)
  t274 = (v6816 + v6808)
  t275 = concat(extract<63:8>(v7124), 0x0)
  t276 = (v7190 - v7149)
  t277 = (v7149 + v3698)
  t278 = (v7232 - v7251)
  t279 = (v7251 >> 0x39)
  t280 = (v7271 + v7391)
  t281 = (v7524 - v7531)
  t282 = (0xfffffffffffa716d + (v7660 + v7212))
  t283 = -(v7707)
  t284 = zext<?>(v7751)
  t285 = (v7754 | v7592)
  t286 = -(v7756)
  t287 = (v7763 + v7752)
  t288 = (v7771 + 0x1ff)
  t289 = (v7752 + v7592)
  t290 = concat(0x0, ((v7804 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v7820)
  t292 = (v7821 << 0x27)
  t293 = (v7779 & v7722)
  t294 = (v7836 - v7707)
  t295 = (v7843 + v7829)
  t296 = (v7911 ^ v7938)
  t297 = (v7930 ^ v7938)
  t298 = (v7965 - v7940)
  t299 = (v8021 - v7981)
  t300 = (v8063 - v7981)
  t301 = (v8116 ^ v7938)
  t302 = (v8118 - v7981)
  t303 = (v8220 + v8218)
  t304 = (v8222 & v8224)
  t305 = zext<?>(v8243)
  t306 = (v8244 << 0x24)
  t307 = (v8226 - v8220)
  t308 = (v8259 + v8252)
  t309 = (v8316 * v8318)
  t310 = (v8289 + v8318)
  t311 = (v8320 + v8289)
  t312 = (v8308 ^ v8136)
  t313 = (v8387 >> 0x12)
  t314 = (v8401 + 0x27)
  t315 = (v8403 & v8411)
  t316 = (v8394 + v8289)
  t317 = zext<?>(v8490)
  t318 = (v8491 << 0x27)
  t319 = (v8413 + v8289)
  t320 = (v8521 + v8512)
  t321 = (v8519 + v4234)
  t322 = (v8545 << 0x27)
  t323 = (v8537 + v8547)
  t324 = concat(0x0, ((v8734 == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v8738)
  t326 = zext<?>(v8741)
  t327 = zext<?>(v8749)
  t328 = zext<?>(v8757)
  t329 = zext<?>(v8760)
  t330 = zext<?>(v8768)
  t331 = zext<?>(v8771)
  t332 = zext<?>(v8779)
  t333 = zext<?>(v8789)
  t334 = (v8804 * v3248)
  t335 = (v8810 + v8806)
  t336 = zext<?>(v8824)
  t337 = (v8860 + v8852)
  t338 = (v8895 + v8887)
  t339 = (v8919 + v8911)
  t340 = (v8963 * v3750)
  t341 = zext<?>(v9037)
  t342 = (v9038 ^ v9027)
  t343 = (v9040 & v9008)
  t344 = (v9047 - v9054)
  t345 = -(v9068)
  t346 = (v9092 - v9068)
  t347 = (v9178 - v9180)
  t348 = (v9190 + v9180)
  t349 = (v9213 - v9035)
  t350 = (v9287 - v9285)
  t351 = (v9297 + v9289)
  t352 = (v9313 - v9311)
  t353 = -(v9311)
  t354 = (v9331 - v9333)
  t355 = (v9343 + v9335)
  t356 = (v9359 + v9367)
  t357 = (v9405 + v9397)
  t358 = (v9285 + v9333)
  t359 = (v9447 + v9439)
  t360 = (v9484 + v5793)
  t361 = (v9519 + v9511)
  t362 = (v9543 + v9533)
  t363 = (v9567 + v9557)
  t364 = (v9637 + v9629)
  t365 = (v9639 + v7662)
  t366 = (v9833 * v9831)
  t367 = (v9839 >> 0x20)
  t368 = (v9848 >> 0x3c)
  t369 = (v9841 >> (zext<64>(extract<7:0>(v9850)) & 0x3f))
  t370 = (v9857 ^ v9835)
  t371 = (v9866 * v9831)
  t372 = (v9873 ^ v9829)
  t373 = (v9884 * v9877)
  t374 = -(v9886)
  t375 = (v9902 * v9877)
  t376 = -(v9904)
  t377 = (v9920 * v9877)
  t378 = -(v9922)
  t379 = (v9938 * v9877)
  t380 = (v9944 ^ v9829)
  t381 = (v9946 ^ v9940)
  t382 = (v9960 * v9877)
  t383 = (v9966 - v9962)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2050)
  t392 = extract<55:48>(v2050)
  t393 = extract<47:40>(v2050)
  t394 = extract<39:32>(v2050)
  t395 = extract<31:24>(v2050)
  t396 = extract<23:16>(v2050)
  t397 = extract<15:8>(v2050)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2054)
  t427 = extract<55:48>(v2054)
  t428 = extract<47:40>(v2054)
  t429 = extract<39:32>(v2054)
  t430 = extract<31:24>(v2054)
  t431 = extract<23:16>(v2054)
  t432 = extract<15:8>(v2054)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2247)
  t441 = extract<55:48>(v2247)
  t442 = extract<47:40>(v2247)
  t443 = extract<39:32>(v2247)
  t444 = extract<31:24>(v2247)
  t445 = extract<23:16>(v2247)
  t446 = extract<15:8>(v2247)
  t447 = extract<63:56>(v2058)
  t448 = extract<55:48>(v2058)
  t449 = extract<47:40>(v2058)
  t450 = extract<39:32>(v2058)
  t451 = extract<31:24>(v2058)
  t452 = extract<23:16>(v2058)
  t453 = extract<15:8>(v2058)
  t454 = extract<63:56>(v2053)
  t455 = extract<55:48>(v2053)
  t456 = extract<47:40>(v2053)
  t457 = extract<39:32>(v2053)
  t458 = extract<31:24>(v2053)
  t459 = extract<23:16>(v2053)
  t460 = extract<15:8>(v2053)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = (v3226 - v3233)
  t469 = (extract<31:0>(v3245) & extract<31:0>(v3173))
  t470 = extract<63:56>(v3248)
  t471 = extract<55:48>(v3248)
  t472 = extract<47:40>(v3248)
  t473 = extract<39:32>(v3248)
  t474 = extract<31:24>(v3247)
  t475 = extract<23:16>(v3247)
  t476 = extract<15:8>(v3247)
  t477 = extract<63:56>(v3272)
  t478 = extract<55:48>(v3272)
  t479 = extract<47:40>(v3272)
  t480 = extract<39:32>(v3272)
  t481 = extract<31:24>(v3272)
  t482 = extract<23:16>(v3272)
  t483 = extract<15:8>(v3272)
  t484 = extract<63:56>(v3501)
  t485 = extract<55:48>(v3501)
  t486 = extract<47:40>(v3501)
  t487 = extract<39:32>(v3501)
  t488 = extract<31:24>(v3501)
  t489 = extract<23:16>(v3501)
  t490 = extract<15:8>(v3501)
  t491 = (v3666 - v3673)
  t492 = extract<63:56>(v3711)
  t493 = extract<55:48>(v3711)
  t494 = extract<47:40>(v3711)
  t495 = extract<39:32>(v3711)
  t496 = extract<31:24>(v3711)
  t497 = extract<23:16>(v3711)
  t498 = extract<15:8>(v3711)
  t499 = extract<63:56>(v3724)
  t500 = extract<55:48>(v3724)
  t501 = extract<47:40>(v3724)
  t502 = extract<39:32>(v3724)
  t503 = extract<31:24>(v3724)
  t504 = extract<23:16>(v3724)
  t505 = extract<15:8>(v3724)
  t506 = extract<63:56>(v3737)
  t507 = extract<55:48>(v3737)
  t508 = extract<47:40>(v3737)
  t509 = extract<39:32>(v3737)
  t510 = extract<31:24>(v3737)
  t511 = extract<23:16>(v3737)
  t512 = extract<15:8>(v3737)
  t513 = extract<63:56>(v3750)
  t514 = extract<55:48>(v3750)
  t515 = extract<47:40>(v3750)
  t516 = extract<39:32>(v3750)
  t517 = extract<31:24>(v3750)
  t518 = extract<23:16>(v3750)
  t519 = extract<15:8>(v3750)
  t520 = extract<63:56>(v3763)
  t521 = extract<55:48>(v3763)
  t522 = extract<47:40>(v3763)
  t523 = extract<39:32>(v3763)
  t524 = extract<31:24>(v3763)
  t525 = extract<23:16>(v3763)
  t526 = extract<15:8>(v3763)
  t527 = extract<63:56>(v3776)
  t528 = extract<55:48>(v3776)
  t529 = extract<47:40>(v3776)
  t530 = extract<39:32>(v3776)
  t531 = extract<31:24>(v3776)
  t532 = extract<23:16>(v3776)
  t533 = extract<15:8>(v3776)
  t534 = extract<63:56>(v3789)
  t535 = extract<55:48>(v3789)
  t536 = extract<47:40>(v3789)
  t537 = extract<39:32>(v3789)
  t538 = extract<31:24>(v3789)
  t539 = extract<23:16>(v3789)
  t540 = extract<15:8>(v3789)
  t541 = (extract<31:0>(v3819) & extract<31:0>(v3613))
  t542 = extract<63:56>(v3822)
  t543 = extract<55:48>(v3822)
  t544 = extract<47:40>(v3822)
  t545 = extract<39:32>(v3822)
  t546 = extract<31:24>(v3821)
  t547 = extract<23:16>(v3821)
  t548 = extract<15:8>(v3821)
  t549 = (v3955 - v3938)
  t550 = extract<31:0>(v3966)
  t551 = ((v3981 + 0xffffffff) + zext<?>(v3975))
  t552 = (v4070 - v3938)
  t553 = (v4085 + zext<?>(v4079))
  t554 = ((v4088 + 0xffffffff) + 0x1)
  t555 = (v4130 - v4070)
  t556 = (v4105 + zext<?>(v4139))
  t557 = (v4147 >> 0x18)
  t558 = (v4156 & 0x1)
  t559 = extract<63:56>(v3964)
  t560 = extract<55:48>(v3964)
  t561 = extract<47:40>(v3964)
  t562 = extract<39:32>(v3964)
  t563 = extract<31:24>(v3964)
  t564 = extract<23:16>(v3964)
  t565 = extract<15:8>(v3964)
  t566 = extract<63:56>(v4185)
  t567 = extract<55:48>(v4185)
  t568 = extract<47:40>(v4185)
  t569 = extract<39:32>(v4185)
  t570 = extract<31:24>(v4185)
  t571 = extract<23:16>(v4185)
  t572 = extract<15:8>(v4185)
  t573 = extract<63:56>(v4213)
  t574 = extract<55:48>(v4213)
  t575 = extract<47:40>(v4213)
  t576 = extract<39:32>(v4213)
  t577 = extract<31:24>(v4213)
  t578 = extract<23:16>(v4213)
  t579 = extract<15:8>(v4213)
  t580 = extract<63:56>(v4234)
  t581 = extract<55:48>(v4234)
  t582 = extract<47:40>(v4234)
  t583 = extract<39:32>(v4234)
  t584 = extract<31:24>(v4234)
  t585 = extract<23:16>(v4234)
  t586 = extract<15:8>(v4234)
  t587 = (v4204 - v4234)
  t588 = (v4204 - 0x1)
  t589 = (0xffffffff + zext<?>(v4282))
  t590 = (v4288 - extract<31:0>(v3966))
  t591 = extract<63:56>(v4298)
  t592 = extract<55:48>(v4298)
  t593 = extract<47:40>(v4298)
  t594 = extract<39:32>(v4298)
  t595 = extract<31:24>(v4297)
  t596 = extract<23:16>(v4297)
  t597 = extract<15:8>(v4297)
  t598 = extract<31:0>((v4298 + v4267))
  t599 = extract<63:56>(v4318)
  t600 = extract<55:48>(v4318)
  t601 = extract<47:40>(v4318)
  t602 = extract<39:32>(v4318)
  t603 = extract<31:24>((v4298 + v4267))
  t604 = extract<23:16>((v4298 + v4267))
  t605 = extract<15:8>((v4298 + v4267))
  t606 = (v4317 >> 0x18)
  t607 = (v4333 & 0x1)
  t608 = ((extract<7:0>(v4341) & (((v4641 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164))))) ^ (((v4641 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4341) & extract<7:0>(v4164)) ^ extract<7:0>(v4164)))))
  t609 = zext<?>(v4694)
  t610 = extract<63:56>(v4696)
  t611 = extract<55:48>(v4696)
  t612 = extract<47:40>(v4696)
  t613 = extract<39:32>(v4696)
  t614 = extract<31:24>(v4695)
  t615 = extract<23:16>(v4695)
  t616 = extract<15:8>(v4695)
  t617 = extract<63:56>(v4780)
  t618 = extract<55:48>(v4780)
  t619 = extract<47:40>(v4780)
  t620 = extract<39:32>(v4780)
  t621 = extract<31:24>(v4780)
  t622 = extract<23:16>(v4780)
  t623 = extract<15:8>(v4780)
  t624 = extract<63:56>(v4888)
  t625 = extract<55:48>(v4888)
  t626 = extract<47:40>(v4888)
  t627 = extract<39:32>(v4888)
  t628 = extract<31:24>(v4888)
  t629 = extract<23:16>(v4888)
  t630 = extract<15:8>(v4888)
  t631 = (v4915 - v4850)
  t632 = (extract<31:0>(v4888) + zext<?>(v4924))
  t633 = ((v4930 + 0xffffffff) + 0x1)
  t634 = extract<63:56>(v5088)
  t635 = extract<55:48>(v5088)
  t636 = extract<47:40>(v5088)
  t637 = extract<39:32>(v5088)
  t638 = extract<31:24>(v5088)
  t639 = extract<23:16>(v5088)
  t640 = extract<15:8>(v5088)
  t641 = ((v5316 == 1) ? 0x1 : 0x0)
  t642 = extract<31:0>(v5318)
  t643 = extract<63:56>(v5394)
  t644 = extract<55:48>(v5394)
  t645 = extract<47:40>(v5394)
  t646 = extract<39:32>(v5394)
  t647 = extract<31:24>(v5394)
  t648 = extract<23:16>(v5394)
  t649 = extract<15:8>(v5394)
  t650 = (v5481 - v5488)
  t651 = ((v5503 == 0) ? 0x1 : 0x0)
  t652 = extract<31:0>(v5505)
  t653 = (v5574 - v5581)
  t654 = ((v5596 == 0) ? 0x1 : 0x0)
  t655 = extract<31:0>(v5598)
  t656 = (v5658 - v5672)
  t657 = ((v5687 == 0) ? 0x1 : 0x0)
  t658 = extract<31:0>(v5689)
  t659 = extract<63:56>(v5793)
  t660 = extract<55:48>(v5793)
  t661 = extract<47:40>(v5793)
  t662 = extract<39:32>(v5793)
  t663 = extract<31:24>(v5793)
  t664 = extract<23:16>(v5793)
  t665 = extract<15:8>(v5793)
  t666 = extract<63:56>(v7391)
  t667 = extract<55:48>(v7391)
  t668 = extract<47:40>(v7391)
  t669 = extract<39:32>(v7391)
  t670 = extract<31:24>(v7391)
  t671 = extract<23:16>(v7391)
  t672 = extract<15:8>(v7391)
  t673 = extract<63:56>(v7662)
  t674 = extract<55:48>(v7662)
  t675 = extract<47:40>(v7662)
  t676 = extract<39:32>(v7662)
  t677 = extract<31:24>(v7662)
  t678 = extract<23:16>(v7662)
  t679 = extract<15:8>(v7662)
  t680 = extract<63:56>(v7488)
  t681 = extract<55:48>(v7488)
  t682 = extract<47:40>(v7488)
  t683 = extract<39:32>(v7488)
  t684 = extract<31:24>(v7488)
  t685 = extract<23:16>(v7488)
  t686 = extract<15:8>(v7488)
  t687 = extract<31:0>(v3964)
  t688 = (v7787 - v7592)
  t689 = (v7787 - v7779)
  t690 = (extract<31:0>(v7810) - zext<?>(v7814))
  t691 = extract<63:56>(v7879)
  t692 = extract<55:48>(v7879)
  t693 = extract<47:40>(v7879)
  t694 = extract<39:32>(v7879)
  t695 = extract<31:24>(v7879)
  t696 = extract<23:16>(v7879)
  t697 = extract<15:8>(v7879)
  t698 = extract<63:56>(v7947)
  t699 = extract<55:48>(v7947)
  t700 = extract<47:40>(v7947)
  t701 = extract<39:32>(v7947)
  t702 = extract<31:24>(v7947)
  t703 = extract<23:16>(v7947)
  t704 = extract<15:8>(v7947)
  t705 = extract<63:56>(v8118)
  t706 = extract<55:48>(v8118)
  t707 = extract<47:40>(v8118)
  t708 = extract<39:32>(v8118)
  t709 = extract<31:24>(v8118)
  t710 = extract<23:16>(v8118)
  t711 = extract<15:8>(v8118)
  t712 = (v8226 - v8218)
  t713 = (extract<31:0>(v8241) + zext<?>(v8235))
  t714 = (v8413 - 0x27)
  t715 = ((v4297 + concat(v4274, v4275, v4276, v4277)) + zext<?>(v8482))
  t716 = extract<63:56>(v8210)
  t717 = extract<55:48>(v8210)
  t718 = extract<47:40>(v8210)
  t719 = extract<39:32>(v8210)
  t720 = extract<31:24>(v8210)
  t721 = extract<23:16>(v8210)
  t722 = extract<15:8>(v8210)
  t723 = extract<63:56>(v8654)
  t724 = extract<55:48>(v8654)
  t725 = extract<47:40>(v8654)
  t726 = extract<39:32>(v8654)
  t727 = extract<31:24>(v8654)
  t728 = extract<23:16>(v8654)
  t729 = extract<15:8>(v8654)
  t730 = (v8738 & extract<31:0>(v8736))
  t731 = (v8741 | 0x1)
  t732 = (v8757 | v8749)
  t733 = (v8768 | extract<31:0>(v5598))
  t734 = (v8771 | v8760)
  t735 = (0x55 & v8779)
  t736 = (v8789 & 0x1)
  t737 = extract<63:56>(v8974)
  t738 = extract<55:48>(v8974)
  t739 = extract<47:40>(v8974)
  t740 = extract<39:32>(v8974)
  t741 = extract<31:24>(v8974)
  t742 = extract<23:16>(v8974)
  t743 = extract<15:8>(v8974)
  t744 = extract<31:0>(v9035)
  t745 = extract<63:56>(v9122)
  t746 = extract<55:48>(v9122)
  t747 = extract<47:40>(v9122)
  t748 = extract<39:32>(v9122)
  t749 = extract<31:24>(v9122)
  t750 = extract<23:16>(v9122)
  t751 = extract<15:8>(v9122)
  t752 = extract<63:56>(v9194)
  t753 = extract<55:48>(v9194)
  t754 = extract<47:40>(v9194)
  t755 = extract<39:32>(v9194)
  t756 = extract<31:24>(v9194)
  t757 = extract<23:16>(v9194)
  t758 = extract<15:8>(v9194)
  t759 = extract<63:56>(v9229)
  t760 = extract<55:48>(v9229)
  t761 = extract<47:40>(v9229)
  t762 = extract<39:32>(v9229)
  t763 = extract<31:24>(v9229)
  t764 = extract<23:16>(v9229)
  t765 = extract<15:8>(v9229)
  t766 = extract<63:56>(v9463)
  t767 = extract<55:48>(v9463)
  t768 = extract<47:40>(v9463)
  t769 = extract<39:32>(v9463)
  t770 = extract<31:24>(v9463)
  t771 = extract<23:16>(v9463)
  t772 = extract<15:8>(v9463)
  t773 = extract<63:56>(v9492)
  t774 = extract<55:48>(v9492)
  t775 = extract<47:40>(v9492)
  t776 = extract<39:32>(v9492)
  t777 = extract<31:24>(v9492)
  t778 = extract<23:16>(v9492)
  t779 = extract<15:8>(v9492)
  t780 = extract<63:56>(v9709)
  t781 = extract<55:48>(v9709)
  t782 = extract<47:40>(v9709)
  t783 = extract<39:32>(v9709)
  t784 = extract<31:24>(v9709)
  t785 = extract<23:16>(v9709)
  t786 = extract<15:8>(v9709)
  t787 = extract<63:56>(v9725)
  t788 = extract<55:48>(v9725)
  t789 = extract<47:40>(v9725)
  t790 = extract<39:32>(v9725)
  t791 = extract<31:24>(v9725)
  t792 = extract<23:16>(v9725)
  t793 = extract<15:8>(v9725)
  t794 = extract<63:56>(v9683)
  t795 = extract<55:48>(v9683)
  t796 = extract<47:40>(v9683)
  t797 = extract<39:32>(v9683)
  t798 = extract<31:24>(v9683)
  t799 = extract<23:16>(v9683)
  t800 = extract<15:8>(v9683)
  t801 = extract<63:56>(v9739)
  t802 = extract<55:48>(v9739)
  t803 = extract<47:40>(v9739)
  t804 = extract<39:32>(v9739)
  t805 = extract<31:24>(v9739)
  t806 = extract<23:16>(v9739)
  t807 = extract<15:8>(v9739)
  t808 = extract<63:56>(v9717)
  t809 = extract<55:48>(v9717)
  t810 = extract<47:40>(v9717)
  t811 = extract<39:32>(v9717)
  t812 = extract<31:24>(v9717)
  t813 = extract<23:16>(v9717)
  t814 = extract<15:8>(v9717)
  t815 = extract<7:0>(v9962)
  t816 = (0x2 * extract<7:0>(v9962))
  t817 = (0x3 * extract<7:0>(v9962))
  t818 = (0x4 * extract<7:0>(v9962))
  t819 = (0x5 * extract<7:0>(v9962))
  t820 = (0x6 * extract<7:0>(v9962))
  t821 = (0x7 * extract<7:0>(v9962))
  t822 = (0x8 * extract<7:0>(v9962))
  t823 = (0x9 * extract<7:0>(v9962))
  t824 = (0xa * extract<7:0>(v9962))
  t825 = (0xb * extract<7:0>(v9962))
  t826 = (0xc * extract<7:0>(v9962))
  t827 = (0xd * extract<7:0>(v9962))
  t828 = (0xe * extract<7:0>(v9962))
  t829 = (0xf * extract<7:0>(v9962))
  t830 = (0x10 * extract<7:0>(v9962))
  t831 = (0x11 * extract<7:0>(v9962))
  t832 = (0x12 * extract<7:0>(v9962))
  t833 = (0x13 * extract<7:0>(v9962))
  t834 = (0x14 * extract<7:0>(v9962))
  t835 = (0x15 * extract<7:0>(v9962))
  t836 = (0x16 * extract<7:0>(v9962))
  t837 = (0x17 * extract<7:0>(v9962))
  t838 = (0x18 * extract<7:0>(v9962))
  t839 = (0x19 * extract<7:0>(v9962))
  t840 = (0x1a * extract<7:0>(v9962))
  t841 = (0x1b * extract<7:0>(v9962))
  t842 = (0x1c * extract<7:0>(v9962))
  t843 = (0x1d * extract<7:0>(v9962))
  t844 = (0x1e * extract<7:0>(v9962))
  t845 = (0x1f * extract<7:0>(v9962))
  t846 = (0x20 * extract<7:0>(v9962))
  t847 = (0x21 * extract<7:0>(v9962))
  t848 = (0x22 * extract<7:0>(v9962))
  t849 = (0x23 * extract<7:0>(v9962))
  t850 = (0x24 * extract<7:0>(v9962))
  t851 = (0x25 * extract<7:0>(v9962))
  t852 = (0x26 * extract<7:0>(v9962))
  t853 = (0x27 * extract<7:0>(v9962))
  t854 = (0x28 * extract<7:0>(v9962))
  t855 = (0x29 * extract<7:0>(v9962))
  t856 = (0x2a * extract<7:0>(v9962))
  t857 = (0x2b * extract<7:0>(v9962))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c25145: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18124cea6: mov rbp, rsp
    rbp = v2770;

    // 0x18124ceb0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18124ceb8: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18124ceee: mov r10, rcx
    r10 = v2792;

    // 0x18124cef1: mov r15, rcx
    r15 = v2792;

    // 0x18124cf33: mov r13, rax
    r13 = v2918;

    // 0x18124cf4a: sub rcx, rsi
    rcx = v2942;

    // 0x18124cf5a: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18124cf69: mov r9, rax
    r9 = v2968;

    // 0x18124cf6c: xor r9, rdx
    r9 = t1;

    // 0x18124cf6f: imul r9, rdx
    r9 = t2;

    // 0x18124cf73: mov rcx, r9
    rcx = v2981;

    // 0x18124cf76: shr rcx, 0x3c
    rcx = t3;

    // 0x18124cf7a: mov r11, r9
    r11 = v2981;

    // 0x18124cf7d: shr r11, 0x20
    r11 = t4;

    // 0x18124cf81: shr r11, cl
    r11 = t5;

    // 0x18124cf84: xor r11, r9
    r11 = t6;

    // 0x18124cf91: mov r14, rax
    r14 = v2968;

    // 0x18124cf94: xor r14, rbx
    r14 = t7;

    // 0x18124cf97: imul r14, rbx
    r14 = t8;

    // 0x18124cf9b: mov rcx, r14
    rcx = v3028;

    // 0x18124cf9e: shr rcx, 0x3c
    rcx = t9;

    // 0x18124cfa2: mov r9, r14
    r9 = v3028;

    // 0x18124cfa5: shr r9, 0x20
    r9 = t10;

    // 0x18124cfa9: shr r9, cl
    r9 = t11;

    // 0x18124cfac: imul r11, rdx
    r11 = t12;

    // 0x18124cfb0: xor r9, r14
    r9 = t13;

    // 0x18124cfb3: imul r9, rbx
    r9 = t14;

    // 0x18124cfb7: xor r9, r11
    r9 = t15;

    // 0x18124cfc4: mov rbx, rax
    rbx = v2968;

    // 0x18124cfc7: xor rbx, rdx
    rbx = t16;

    // 0x18124cfca: imul rbx, rdx
    rbx = t17;

    // 0x18124cfce: mov rcx, rbx
    rcx = v3090;

    // 0x18124cfd1: shr rcx, 0x3c
    rcx = t18;

    // 0x18124cfd5: mov r14, rbx
    r14 = v3090;

    // 0x18124cfd8: shr r14, 0x20
    r14 = t19;

    // 0x18124cfdc: shr r14, cl
    r14 = t20;

    // 0x18124cfe9: xor rcx, r9
    rcx = t21;

    // 0x18124cfec: xor r14, rbx
    r14 = t22;

    // 0x18124cfef: imul r14, rdx
    r14 = t23;

    // 0x18124cff3: xor r14, r11
    r14 = t24;

    // 0x18124d000: xor r9, r14
    r9 = t25;

    // 0x18124d009: or r9, rcx
    r9 = t26;

    // 0x18124d00c: sete dl
    rdx = t27;

    // 0x18124d019: mov rbx, rax
    rbx = v2968;

    // 0x18124d01c: xor rbx, r9
    rbx = t28;

    // 0x18124d01f: imul rbx, r9
    rbx = t29;

    // 0x18124d023: mov rcx, rbx
    rcx = v3186;

    // 0x18124d026: shr rcx, 0x3c
    rcx = t30;

    // 0x18124d02a: mov r14, rbx
    r14 = v3186;

    // 0x18124d02d: shr r14, 0x20
    r14 = t31;

    // 0x18124d031: shr r14, cl
    r14 = t32;

    // 0x18124d034: xor r14, rbx
    r14 = t33;

    // 0x18124d037: imul r14, r9
    r14 = t34;

    // 0x18124d03b: xor r14, r11
    r14 = t35;

    // 0x18124d050: sete cl
    rcx = t36;

    // 0x18124d053: and ecx, edx
    rcx = t37;

    // 0x18124d066: imul rcx, rdx
    rcx = t38;

    // 0x18124d06a: add rcx, qword ptr [r12 + 0x50]
    rcx = t39;

    // 0x18124d0d2: mov r8, r12
    r8 = v2673;

    // 0x18124d0d5: mov r12, rax
    r12 = v2968;

    // 0x18124d0d8: xor r12, r15
    r12 = t40;

    // 0x18124d0db: imul r12, r15
    r12 = t41;

    // 0x18124d0df: mov rcx, r12
    rcx = v3404;

    // 0x18124d0e2: shr rcx, 0x3c
    rcx = t42;

    // 0x18124d0e6: mov r14, r12
    r14 = v3404;

    // 0x18124d0e9: shr r14, 0x20
    r14 = t43;

    // 0x18124d0ed: shr r14, cl
    r14 = t44;

    // 0x18124d0fd: xor r14, r12
    r14 = t45;

    // 0x18124d100: imul r14, r15
    r14 = t46;

    // 0x18124d10e: mov r12, rax
    r12 = v2968;

    // 0x18124d111: xor r12, r15
    r12 = t47;

    // 0x18124d114: imul r12, r15
    r12 = t48;

    // 0x18124d118: mov rcx, r12
    rcx = v3465;

    // 0x18124d11b: shr rcx, 0x3c
    rcx = t49;

    // 0x18124d11f: mov r9, r12
    r9 = v3465;

    // 0x18124d122: shr r9, 0x20
    r9 = t50;

    // 0x18124d126: shr r9, cl
    r9 = t51;

    // 0x18124d129: xor r9, r12
    r9 = t52;

    // 0x18124d12c: imul r9, r15
    r9 = t53;

    // 0x18124d130: xor r14, r9
    r14 = t54;

    // 0x18124d13d: xor r15, r14
    r15 = t55;

    // 0x18124d14a: mov r12, rax
    r12 = v2968;

    // 0x18124d14d: xor r12, r14
    r12 = t56;

    // 0x18124d150: imul r12, r14
    r12 = t57;

    // 0x18124d154: mov rcx, r12
    rcx = v3532;

    // 0x18124d157: shr rcx, 0x3c
    rcx = t58;

    // 0x18124d15b: mov r13, r12
    r13 = v3532;

    // 0x18124d15e: shr r13, 0x20
    r13 = t59;

    // 0x18124d162: shr r13, cl
    r13 = t60;

    // 0x18124d165: xor r13, r12
    r13 = t61;

    // 0x18124d168: imul r13, r14
    r13 = t62;

    // 0x18124d16c: xor r13, r9
    r13 = t63;

    // 0x18124d17d: xor rcx, r13
    rcx = t64;

    // 0x18124d183: or rcx, r15
    rcx = t65;

    // 0x18124d186: sete r14b
    r14 = t66;

    // 0x18124d194: mov r12, rax
    r12 = v2968;

    // 0x18124d197: xor r12, r15
    r12 = t67;

    // 0x18124d19a: imul r12, r15
    r12 = t68;

    // 0x18124d19e: mov rcx, r12
    rcx = v3626;

    // 0x18124d1a1: shr rcx, 0x3c
    rcx = t69;

    // 0x18124d1a5: mov r13, r12
    r13 = v3626;

    // 0x18124d1a8: shr r13, 0x20
    r13 = t70;

    // 0x18124d1ac: shr r13, cl
    r13 = t71;

    // 0x18124d1af: xor r13, r12
    r13 = t72;

    // 0x18124d1b2: imul r13, r15
    r13 = t73;

    // 0x18124d1b6: xor r13, r9
    r13 = t74;

    // 0x18124d1cd: lea rcx, [rsi + r9]
    rcx = v3683;

    // 0x18124d1d8: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x18124d1e2: mov rsi, qword ptr [r8 + 0x38]
    rsi = v2050;

    // 0x18124d1ea: mov rsi, qword ptr [r8 + 0x78]
    rsi = v2048;

    // 0x18124d1f2: mov rsi, qword ptr [r8 + 0x80]
    rsi = v2049;

    // 0x18124d200: mov rsi, qword ptr [r8 + 0xb8]
    rsi = v2054;

    // 0x18124d20e: mov rsi, qword ptr [r8 + 0xc8]
    rsi = v2051;

    // 0x18124d21c: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2247;

    // 0x18124d22a: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2058;

    // 0x18124d238: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2411;

    // 0x18124d24f: sete cl
    rcx = t75;

    // 0x18124d252: and ecx, r14d
    rcx = t76;

    // 0x18124d259: imul rcx, rdx
    rcx = t77;

    // 0x18124d26d: add rdx, rcx
    rdx = t78;

    // 0x18124d286: add r9, rdx
    r9 = v3683;

    // 0x18124d28d: sub rcx, rdx
    rcx = v3879;

    // 0x18124d2ac: mov rcx, rax
    rcx = v2968;

    // 0x18124d2af: mov rdx, rax
    rdx = v2968;

    // 0x18124d2b2: and rdx, r8
    rdx = t79;

    // 0x18124d2bf: add rax, rcx
    rax = t80;

    // 0x18124d2c2: and rax, r8
    rax = t81;

    // 0x18124d2c5: mov rdi, rcx
    rdi = v3934;

    // 0x18124d2c8: mov r9, rcx
    r9 = v3934;

    // 0x18124d2cb: shr rdi, 0x27
    rdi = t82;

    // 0x18124d2d2: mov r14d, edi
    r14 = t83;

    // 0x18124d2d5: adc r14d, -1
    r14 = t84;

    // 0x18124d2d9: shl r14, 0x27
    r14 = t85;

    // 0x18124d2dd: or r14, rax
    r14 = t86;

    // 0x18124d2e7: sub r15, r14
    r15 = t87;

    // 0x18124d2ea: mov rcx, r12
    rcx = v3815;

    // 0x18124d2ed: mov rax, r12
    rax = v3815;

    // 0x18124d2f4: mov rbx, r12
    rbx = v3815;

    // 0x18124d2fd: mov r12, r9
    r12 = v3964;

    // 0x18124d300: sub r12, rcx
    r12 = v4045;

    // 0x18124d303: mov r13, rcx
    r13 = v4017;

    // 0x18124d30a: mov rcx, r12
    rcx = v4047;

    // 0x18124d30d: and rcx, r8
    rcx = t88;

    // 0x18124d313: mov esi, edi
    rsi = t89;

    // 0x18124d315: adc esi, 0
    rsi = t90;

    // 0x18124d31c: adc esi, -1
    rsi = t91;

    // 0x18124d31f: sub esi, eax
    rsi = t91;

    // 0x18124d321: add r12, 0x1000
    r12 = t92;

    // 0x18124d328: and r12, r8
    r12 = t93;

    // 0x18124d32e: mov edx, esi
    rdx = t91;

    // 0x18124d330: adc edx, 0
    rdx = t94;

    // 0x18124d333: shr edx, 0x18
    rdx = t95;

    // 0x18124d336: and edx, 1
    rdx = t96;

    // 0x18124d33d: mov rbx, r9
    rbx = v3964;

    // 0x18124d340: neg rbx
    rbx = t97;

    // 0x18124d34a: and rbx, r8
    rbx = t98;

    // 0x18124d34d: mov r12, r13
    r12 = v4055;

    // 0x18124d350: sub r12, r9
    r12 = t99;

    // 0x18124d35a: mov r9, r12
    r9 = v4213;

    // 0x18124d35d: and r9, r8
    r9 = t100;

    // 0x18124d36d: seta r8b
    r8 = t101;

    // 0x18124d37c: adc eax, -1
    rax = t102;

    // 0x18124d37f: sub eax, edi
    rax = t103;

    // 0x18124d388: lea edi, [rax + r8]
    rdi = t104;

    // 0x18124d393: mov r13d, edi
    r13 = t104;

    // 0x18124d396: shr r13d, 0x18
    r13 = t105;

    // 0x18124d39a: and r13d, 1
    r13 = t106;

    // 0x18124d39e: mov ebx, r13d
    rbx = t106;

    // 0x18124d3a1: and bl, dl
    rbx = t107;

    // 0x18124d3a3: xor bl, dl
    rbx = t108;

    // 0x18124d3a5: shl rsi, 0x27
    rsi = t109;

    // 0x18124d3a9: or rsi, rcx
    rsi = t110;

    // 0x18124d3b6: mov r12, rsi
    r12 = v4372;

    // 0x18124d3b9: xor r12, r9
    r12 = t111;

    // 0x18124d3bc: imul r12, r9
    r12 = t112;

    // 0x18124d3c0: mov rcx, r12
    rcx = v4390;

    // 0x18124d3c3: shr rcx, 0x3c
    rcx = t113;

    // 0x18124d3c7: mov rdx, r12
    rdx = v4390;

    // 0x18124d3ca: shr rdx, 0x20
    rdx = t114;

    // 0x18124d3ce: shr rdx, cl
    rdx = t115;

    // 0x18124d3db: mov rdi, rsi
    rdi = v4372;

    // 0x18124d3de: xor rdi, r8
    rdi = t116;

    // 0x18124d3e1: imul rdi, r8
    rdi = t117;

    // 0x18124d3e5: mov rcx, rdi
    rcx = v4430;

    // 0x18124d3e8: shr rcx, 0x3c
    rcx = t118;

    // 0x18124d3ec: mov rax, rdi
    rax = v4430;

    // 0x18124d3ef: shr rax, 0x20
    rax = t119;

    // 0x18124d3f3: shr rax, cl
    rax = t120;

    // 0x18124d3f6: xor rdx, r12
    rdx = t121;

    // 0x18124d3f9: imul rdx, r9
    rdx = t122;

    // 0x18124d3fd: xor rax, rdi
    rax = t123;

    // 0x18124d400: imul rax, r8
    rax = t124;

    // 0x18124d404: xor rax, rdx
    rax = t125;

    // 0x18124d411: xor rdi, rax
    rdi = t126;

    // 0x18124d41e: mov r8, rsi
    r8 = v4372;

    // 0x18124d421: xor r8, rax
    r8 = t127;

    // 0x18124d424: imul r8, rax
    r8 = t128;

    // 0x18124d428: mov rcx, r8
    rcx = v4508;

    // 0x18124d42b: shr rcx, 0x3c
    rcx = t129;

    // 0x18124d42f: mov r9, r8
    r9 = v4508;

    // 0x18124d432: shr r9, 0x20
    r9 = t130;

    // 0x18124d436: shr r9, cl
    r9 = t131;

    // 0x18124d439: xor r9, r8
    r9 = t132;

    // 0x18124d43c: imul r9, rax
    r9 = t133;

    // 0x18124d440: xor r9, rdx
    r9 = t134;

    // 0x18124d44d: xor rax, r9
    rax = t135;

    // 0x18124d450: or rax, rdi
    rax = t136;

    // 0x18124d45d: xor rsi, rdi
    rsi = t137;

    // 0x18124d460: imul rsi, rdi
    rsi = t138;

    // 0x18124d464: mov rcx, rsi
    rcx = v4580;

    // 0x18124d467: shr rcx, 0x3c
    rcx = t139;

    // 0x18124d46b: mov r8, rsi
    r8 = v4580;

    // 0x18124d46e: shr r8, 0x20
    r8 = t140;

    // 0x18124d472: shr r8, cl
    r8 = t141;

    // 0x18124d475: xor r8, rsi
    r8 = t142;

    // 0x18124d478: imul r8, rdi
    r8 = t143;

    // 0x18124d47c: xor r8, rdx
    r8 = t144;

    // 0x18124d489: xor rcx, r8
    rcx = t145;

    // 0x18124d48c: or rcx, rax
    rcx = t146;

    // 0x18124d48f: setne al
    rax = t147;

    // 0x18124d492: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3891;

    // 0x18124d496: sub r14, rcx
    r14 = t148;

    // 0x18124d499: add rcx, r10
    rcx = v4645;

    // 0x18124d49c: sub r14, r10
    r14 = v4647;

    // 0x18124d49f: not bl
    rbx = t149;

    // 0x18124d4a1: and al, bl
    rax = t150;

    // 0x18124d4a3: and r13b, al
    r13 = t151;

    // 0x18124d4a6: xor r13b, al
    r13 = t152;

    // 0x18124d4a9: movzx eax, r13b
    rax = t153;

    // 0x18124d4b1: imul r15, rax
    r15 = t154;

    // 0x18124d4b5: add r14, r15
    r14 = t155;

    // 0x18124d4cb: mov r14, qword ptr [rbp - 0x18]
    r14 = v3964;

    // 0x18124d4cf: mov rdx, r14
    rdx = v4729;

    // 0x18124d4d2: xor rdx, rax
    rdx = t156;

    // 0x18124d4d5: imul rdx, rax
    rdx = t157;

    // 0x18124d4d9: mov rcx, rdx
    rcx = v4740;

    // 0x18124d4dc: shr rcx, 0x3c
    rcx = t158;

    // 0x18124d4e0: mov rsi, rdx
    rsi = v4740;

    // 0x18124d4e3: shr rsi, 0x20
    rsi = t159;

    // 0x18124d4e7: shr rsi, cl
    rsi = t160;

    // 0x18124d4ea: xor rsi, rdx
    rsi = t161;

    // 0x18124d4ed: imul rsi, rax
    rsi = t162;

    // 0x18124d4f1: xor rsi, r11
    rsi = t163;

    // 0x18124d505: add rax, rsi
    rax = t164;

    // 0x18124d508: imul rax, qword ptr [rbp - 0xd8]
    rax = t165;

    // 0x18124d510: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x18124d525: sub r11, rax
    r11 = t166;

    // 0x18124d536: mov rcx, r14
    rcx = v4729;

    // 0x18124d539: and rcx, r9
    rcx = t167;

    // 0x18124d53c: mov r8, r13
    r8 = v4725;

    // 0x18124d542: mov rdx, r8
    rdx = v4859;

    // 0x18124d548: mov rsi, r14
    rsi = v4729;

    // 0x18124d54b: sub rsi, r13
    rsi = v4876;

    // 0x18124d54e: mov rbx, r14
    rbx = v4729;

    // 0x18124d551: shr rbx, 0x24
    rbx = t168;

    // 0x18124d55c: mov rdi, r13
    rdi = v4725;

    // 0x18124d563: and rsi, r9
    rsi = t169;

    // 0x18124d569: adc ebx, 0
    rbx = t170;

    // 0x18124d570: adc ebx, -1
    rbx = t171;

    // 0x18124d573: sub ebx, edi
    rbx = t171;

    // 0x18124d575: shl rbx, 0x24
    rbx = t172;

    // 0x18124d579: or rbx, rsi
    rbx = t173;

    // 0x18124d586: mov rsi, rbx
    rsi = v4971;

    // 0x18124d589: xor rsi, rdx
    rsi = t174;

    // 0x18124d58c: imul rsi, rdx
    rsi = t175;

    // 0x18124d590: mov rcx, rsi
    rcx = v4989;

    // 0x18124d593: shr rcx, 0x3c
    rcx = t176;

    // 0x18124d597: mov r12, rsi
    r12 = v4989;

    // 0x18124d59a: shr r12, 0x20
    r12 = t177;

    // 0x18124d59e: shr r12, cl
    r12 = t178;

    // 0x18124d5a1: xor r12, rsi
    r12 = t179;

    // 0x18124d5ae: mov rdi, rbx
    rdi = v4971;

    // 0x18124d5b1: xor rdi, rsi
    rdi = t180;

    // 0x18124d5b4: imul rdi, rsi
    rdi = t181;

    // 0x18124d5b8: mov rcx, rdi
    rcx = v5036;

    // 0x18124d5bb: shr rcx, 0x3c
    rcx = t182;

    // 0x18124d5bf: mov r9, rdi
    r9 = v5036;

    // 0x18124d5c2: shr r9, 0x20
    r9 = t183;

    // 0x18124d5c6: shr r9, cl
    r9 = t184;

    // 0x18124d5c9: imul r12, rdx
    r12 = t185;

    // 0x18124d5cd: xor r9, rdi
    r9 = t186;

    // 0x18124d5d0: imul r9, rsi
    r9 = t187;

    // 0x18124d5d4: add r11, rax
    r11 = v4808;

    // 0x18124d5d7: xor r9, r12
    r9 = t188;

    // 0x18124d5e1: mov rax, r9
    rax = v5088;

    // 0x18124d5e4: sub rax, r11
    rax = t189;

    // 0x18124d5f1: mov rsi, r14
    rsi = v4729;

    // 0x18124d5f4: xor rsi, rdx
    rsi = t190;

    // 0x18124d5f7: imul rsi, rdx
    rsi = t191;

    // 0x18124d5fb: mov rcx, rsi
    rcx = v5127;

    // 0x18124d5fe: shr rcx, 0x3c
    rcx = t192;

    // 0x18124d602: mov rdi, rsi
    rdi = v5127;

    // 0x18124d605: shr rdi, 0x20
    rdi = t193;

    // 0x18124d609: shr rdi, cl
    rdi = t194;

    // 0x18124d616: add r15, rax
    r15 = t195;

    // 0x18124d619: xor rdi, rsi
    rdi = t196;

    // 0x18124d61c: imul rdi, rdx
    rdi = t197;

    // 0x18124d62a: mov rsi, r14
    rsi = v4729;

    // 0x18124d62d: xor rsi, rdx
    rsi = t198;

    // 0x18124d630: imul rsi, rdx
    rsi = t199;

    // 0x18124d634: mov rcx, rsi
    rcx = v5188;

    // 0x18124d637: shr rcx, 0x3c
    rcx = t200;

    // 0x18124d63b: mov rax, rsi
    rax = v5188;

    // 0x18124d63e: shr rax, 0x20
    rax = t201;

    // 0x18124d642: shr rax, cl
    rax = t202;

    // 0x18124d645: xor rax, rsi
    rax = t203;

    // 0x18124d648: imul rax, rdx
    rax = t204;

    // 0x18124d64c: xor rdi, rax
    rdi = t205;

    // 0x18124d659: xor rdx, rdi
    rdx = t206;

    // 0x18124d666: mov rdi, r14
    rdi = v4729;

    // 0x18124d669: xor rdi, rsi
    rdi = t207;

    // 0x18124d66c: imul rdi, rsi
    rdi = t208;

    // 0x18124d670: mov rcx, rdi
    rcx = v5255;

    // 0x18124d673: shr rcx, 0x3c
    rcx = t209;

    // 0x18124d677: mov r9, rdi
    r9 = v5255;

    // 0x18124d67a: shr r9, 0x20
    r9 = t210;

    // 0x18124d67e: shr r9, cl
    r9 = t211;

    // 0x18124d681: xor r9, rdi
    r9 = t212;

    // 0x18124d684: imul r9, rsi
    r9 = t213;

    // 0x18124d688: xor r9, rax
    r9 = t214;

    // 0x18124d697: xor rdi, r9
    rdi = t215;

    // 0x18124d69a: sete cl
    rcx = t216;

    // 0x18124d6ad: mov r9, r14
    r9 = v4729;

    // 0x18124d6b0: xor r9, rsi
    r9 = t217;

    // 0x18124d6b3: imul r9, rsi
    r9 = t218;

    // 0x18124d6b7: mov rcx, r9
    rcx = v5338;

    // 0x18124d6ba: shr rcx, 0x3c
    rcx = t219;

    // 0x18124d6be: mov r10, r9
    r10 = v5338;

    // 0x18124d6c1: shr r10, 0x20
    r10 = t220;

    // 0x18124d6c5: shr r10, cl
    r10 = t221;

    // 0x18124d6c8: xor r10, r9
    r10 = t222;

    // 0x18124d6cb: imul r10, rsi
    r10 = t223;

    // 0x18124d6cf: xor r10, rax
    r10 = t224;

    // 0x18124d6dc: xor rax, r10
    rax = t225;

    // 0x18124d6df: or rax, rdx
    rax = t226;

    // 0x18124d6e9: or rdi, rax
    rdi = t227;

    // 0x18124d6ec: setne dl
    rdx = t228;

    // 0x18124d6f9: mov rsi, rbx
    rsi = v4971;

    // 0x18124d6fc: xor rsi, rax
    rsi = t229;

    // 0x18124d6ff: imul rsi, rax
    rsi = t230;

    // 0x18124d703: mov rcx, rsi
    rcx = v5432;

    // 0x18124d706: shr rcx, 0x3c
    rcx = t231;

    // 0x18124d70a: mov rdi, rsi
    rdi = v5432;

    // 0x18124d70d: shr rdi, 0x20
    rdi = t232;

    // 0x18124d711: shr rdi, cl
    rdi = t233;

    // 0x18124d714: xor rdi, rsi
    rdi = t234;

    // 0x18124d717: imul rdi, rax
    rdi = t235;

    // 0x18124d71b: mov r10, qword ptr [rbp - 8]
    r10 = v3349;

    // 0x18124d71f: and dl, r10b
    rdx = t236;

    // 0x18124d722: xor rdi, r12
    rdi = t237;

    // 0x18124d734: setne cl
    rcx = t238;

    // 0x18124d73d: sete al
    rax = t239;

    // 0x18124d74a: mov rdi, rbx
    rdi = v4971;

    // 0x18124d74d: xor rdi, rsi
    rdi = t240;

    // 0x18124d750: imul rdi, rsi
    rdi = t241;

    // 0x18124d754: mov rcx, rdi
    rcx = v5527;

    // 0x18124d757: shr rcx, 0x3c
    rcx = t242;

    // 0x18124d75b: mov r9, rdi
    r9 = v5527;

    // 0x18124d75e: shr r9, 0x20
    r9 = t243;

    // 0x18124d762: shr r9, cl
    r9 = t244;

    // 0x18124d765: xor r9, rdi
    r9 = t245;

    // 0x18124d768: imul r9, rsi
    r9 = t246;

    // 0x18124d76e: xor r9, r12
    r9 = t247;

    // 0x18124d780: setne dl
    rdx = t248;

    // 0x18124d789: sete dl
    rdx = t249;

    // 0x18124d796: xor rbx, rsi
    rbx = t250;

    // 0x18124d799: imul rbx, rsi
    rbx = t251;

    // 0x18124d79d: mov rcx, rbx
    rcx = v5618;

    // 0x18124d7a0: shr rcx, 0x3c
    rcx = t252;

    // 0x18124d7a4: mov rdi, rbx
    rdi = v5618;

    // 0x18124d7a7: shr rdi, 0x20
    rdi = t253;

    // 0x18124d7ab: shr rdi, cl
    rdi = t254;

    // 0x18124d7ae: xor rdi, rbx
    rdi = t255;

    // 0x18124d7b1: imul rdi, rsi
    rdi = t256;

    // 0x18124d7b5: xor rdi, r12
    rdi = t257;

    // 0x18124d7c9: setne cl
    rcx = t258;

    // 0x18124d7d7: sete cl
    rcx = t259;

    // 0x18124d7df: mov r9, rcx
    r9 = v5704;

    // 0x18124d7e9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3822;

    // 0x18124d7fe: xor r14, rax
    r14 = t260;

    // 0x18124d801: imul r14, rax
    r14 = t261;

    // 0x18124d805: mov rcx, r14
    rcx = v5753;

    // 0x18124d808: shr rcx, 0x3c
    rcx = t262;

    // 0x18124d80c: mov rdi, r14
    rdi = v5753;

    // 0x18124d80f: shr rdi, 0x20
    rdi = t263;

    // 0x18124d813: shr rdi, cl
    rdi = t264;

    // 0x18124d816: xor rdi, r14
    rdi = t265;

    // 0x18124d819: imul rdi, rax
    rdi = t266;

    // 0x18124d81d: xor rdi, qword ptr [rbp - 0x40]
    rdi = t267;

    // 0x18124d82c: add r15, r11
    r15 = v5080;

    // 0x18124d82f: mov rax, rdi
    rax = v5793;

    // 0x18124d832: sub rax, r15
    rax = t268;

    // 0x18124d83f: add r9, rax
    r9 = t269;

    // 0x18124d846: add r9, r15
    r9 = v5815;

    // 0x18124d856: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4017;

    // 0x18124d85a: mov rcx, rbx
    rcx = v5864;

    // 0x18124d85d: mov r15, r13
    r15 = v4725;

    // 0x18124d860: sub rcx, r13
    rcx = v5866;

    // 0x18124d866: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x18124d86c: mov r12, qword ptr [rbp - 0x10]
    r12 = v2827;

    // 0x18124d87d: sub rsi, r9
    rsi = t270;

    // 0x18124d88e: mov r13, rsi
    r13 = v5921;

    // 0x18124d895: mov rdx, r15
    rdx = v5868;

    // 0x18124d8af: or rbx, rcx
    rbx = v5878;

    // 0x18124d8bc: mov rdi, rbx
    rdi = v5990;

    // 0x18124d8bf: xor rdi, rsi
    rdi = v5997;

    // 0x18124d8c6: mov rcx, rdi
    rcx = v6008;

    // 0x18124d8cd: mov rdx, rdi
    rdx = v6008;

    // 0x18124d8e8: mov rdi, rbx
    rdi = v5990;

    // 0x18124d8eb: xor rdi, rsi
    rdi = v6048;

    // 0x18124d8f2: mov rcx, rdi
    rcx = v6059;

    // 0x18124d8f9: mov r11, rdi
    r11 = v6059;

    // 0x18124d92b: mov rsi, rbx
    rsi = v5990;

    // 0x18124d92e: xor rsi, rdx
    rsi = v6126;

    // 0x18124d935: mov rcx, rsi
    rcx = v6137;

    // 0x18124d93c: mov rdi, rsi
    rdi = v6137;

    // 0x18124d961: mov rcx, rax
    rcx = v6108;

    // 0x18124d964: or rcx, rdx
    rcx = v6186;

    // 0x18124d974: mov rdi, rbx
    rdi = v5990;

    // 0x18124d977: xor rdi, rsi
    rdi = v6215;

    // 0x18124d97e: mov rcx, rdi
    rcx = v6226;

    // 0x18124d985: mov r10, rdi
    r10 = v6226;

    // 0x18124d9c1: xor rbx, rsi
    rbx = v6309;

    // 0x18124d9c8: mov rcx, rbx
    rcx = v6318;

    // 0x18124d9cf: mov r10, rbx
    r10 = v6318;

    // 0x18124d9f0: mov rdx, r10
    rdx = v6367;

    // 0x18124d9f3: sub rdx, r9
    rdx = t271;

    // 0x18124d9f6: mov r14, r13
    r14 = v5925;

    // 0x18124d9f9: sub rdx, r13
    rdx = v6387;

    // 0x18124da06: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3802;

    // 0x18124da0d: mov rdi, r10
    rdi = v6407;

    // 0x18124da10: xor rdi, rsi
    rdi = v6405;

    // 0x18124da17: mov rcx, rdi
    rcx = v6418;

    // 0x18124da1e: mov rbx, rdi
    rbx = v6418;

    // 0x18124da32: add r13, rdx
    r13 = t272;

    // 0x18124da46: mov rsi, r10
    rsi = v6407;

    // 0x18124da49: xor rsi, rdx
    rsi = v6468;

    // 0x18124da50: mov rcx, rsi
    rcx = v6479;

    // 0x18124da57: mov rdi, rsi
    rdi = v6479;

    // 0x18124da82: mov rdi, r10
    rdi = v6407;

    // 0x18124da85: mov r11, r10
    r11 = v6407;

    // 0x18124da88: xor rdi, rsi
    rdi = v6535;

    // 0x18124da8f: mov rcx, rdi
    rcx = v6548;

    // 0x18124da96: mov r10, rdi
    r10 = v6548;

    // 0x18124dacf: mov rdi, r11
    rdi = v6539;

    // 0x18124dad2: xor rdi, rsi
    rdi = v6628;

    // 0x18124dad9: mov rcx, rdi
    rcx = v6639;

    // 0x18124dae0: mov r10, rdi
    r10 = v6639;

    // 0x18124db13: mov rdi, r11
    rdi = v6539;

    // 0x18124db16: xor rdi, rsi
    rdi = v6712;

    // 0x18124db1d: mov rcx, rdi
    rcx = v6723;

    // 0x18124db24: mov r10, rdi
    r10 = v6723;

    // 0x18124db44: mov rcx, r10
    rcx = v6772;

    // 0x18124db47: sub rcx, r9
    rcx = t273;

    // 0x18124db4a: sub rcx, r14
    rcx = v6792;

    // 0x18124db4d: sub rcx, r13
    rcx = v6800;

    // 0x18124db5a: add rbx, rcx
    rbx = t274;

    // 0x18124db67: mov rsi, r15
    rsi = v5868;

    // 0x18124db6a: xor rsi, rdi
    rsi = v6826;

    // 0x18124db71: mov rcx, rsi
    rcx = v6837;

    // 0x18124db78: mov rdx, rsi
    rdx = v6837;

    // 0x18124db8f: mov r10, r15
    r10 = v5868;

    // 0x18124db92: xor r10, rsi
    r10 = v6873;

    // 0x18124db99: mov rcx, r10
    rcx = v6884;

    // 0x18124dba0: mov r11, r10
    r11 = v6884;

    // 0x18124dbc2: mov rdi, r15
    rdi = v5868;

    // 0x18124dbc5: xor rdi, rsi
    rdi = v6935;

    // 0x18124dbcc: mov rcx, rdi
    rcx = v6946;

    // 0x18124dbd3: mov r10, rdi
    r10 = v6946;

    // 0x18124dc0e: mov r10, r15
    r10 = v5868;

    // 0x18124dc11: xor r10, rsi
    r10 = v7018;

    // 0x18124dc18: mov rcx, r10
    rcx = v7029;

    // 0x18124dc1f: mov r11, r10
    r11 = v7029;

    // 0x18124dc40: mov rsi, rax
    rsi = v6754;

    // 0x18124dc56: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2918;

    // 0x18124dc5c: mov rdx, rax
    rdx = v7115;

    // 0x18124dc5f: mov rax, qword ptr [rbp - 0x60]
    rax = v4696;

    // 0x18124dc63: and al, cl
    rax = t275;

    // 0x18124dc65: add r13, r14
    r13 = v6395;

    // 0x18124dc68: add r13, r9
    r13 = v5847;

    // 0x18124dc6b: add r13, rbx
    r13 = v7141;

    // 0x18124dc75: or rcx, rdx
    rcx = v7122;

    // 0x18124dc7c: mov r14, rdx
    r14 = v7122;

    // 0x18124dc89: sub rax, r13
    rax = t276;

    // 0x18124dc90: add r13, qword ptr [rbp - 0xd0]
    r13 = t277;

    // 0x18124dc97: add r13, rax
    r13 = v7204;

    // 0x18124dc9a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2792;

    // 0x18124dcb3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3964;

    // 0x18124dcb7: sub rdx, rbx
    rdx = t278;

    // 0x18124dcba: mov rcx, rdx
    rcx = v7253;

    // 0x18124dcbd: mov r12, qword ptr [rbp - 0x100]
    r12 = v5908;

    // 0x18124dcc8: mov rax, qword ptr [rbp - 0xb8]
    rax = v4185;

    // 0x18124dccf: sub rax, rcx
    rax = v7269;

    // 0x18124dcd2: mov r11, qword ptr [rbp - 0x38]
    r11 = v4017;

    // 0x18124dcd6: add r11, rax
    r11 = v7271;

    // 0x18124dcdd: lea rdi, [rcx + rbx]
    rdi = v7251;

    // 0x18124dce1: add rcx, r11
    rcx = v7289;

    // 0x18124dce4: sub rdx, rcx
    rdx = v7253;

    // 0x18124dceb: mov r10, qword ptr [rbp - 0x30]
    r10 = v2794;

    // 0x18124dcf8: mov r8, r15
    r8 = v5868;

    // 0x18124dd02: mov rsi, r15
    rsi = v5868;

    // 0x18124dd0c: add rsi, rax
    rsi = v7271;

    // 0x18124dd0f: sub rsi, rdx
    rsi = v7367;

    // 0x18124dd12: sub rsi, r11
    rsi = v7375;

    // 0x18124dd15: shr rbx, cl
    rbx = t279;

    // 0x18124dd1c: add rax, rbx
    rax = t280;

    // 0x18124dd1f: sub rax, rdx
    rax = v7409;

    // 0x18124dd22: mov r15, r11
    r15 = v7289;

    // 0x18124dd25: sub rax, r11
    rax = v7417;

    // 0x18124dd28: add r15, rdi
    r15 = v7293;

    // 0x18124dd2b: add r15, rdx
    r15 = v7435;

    // 0x18124dd39: sub rax, rsi
    rax = v7427;

    // 0x18124dd3c: add r15, rsi
    r15 = v7443;

    // 0x18124dd3f: mov r9, qword ptr [rbp - 0x28]
    r9 = v7157;

    // 0x18124dd47: add r15, rax
    r15 = v7474;

    // 0x18124dd64: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6289;

    // 0x18124dd6b: or rcx, qword ptr [rbp - 0xf8]
    rcx = v6108;

    // 0x18124dd76: mov r11, qword ptr [rbp - 0x68]
    r11 = v3711;

    // 0x18124dd7a: sub rax, r11
    rax = t281;

    // 0x18124dd7d: or rcx, qword ptr [rbp - 0x58]
    rcx = v6186;

    // 0x18124dd8d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6754;

    // 0x18124dda3: mov rcx, rsi
    rcx = v7590;

    // 0x18124dda6: or rcx, rdx
    rcx = v7592;

    // 0x18124ddac: add rcx, rsi
    rcx = v7603;

    // 0x18124ddb6: add rsi, rdx
    rsi = v7592;

    // 0x18124ddcf: lea r8, [rsi + r13 - 0x58e93]
    r8 = t282;

    // 0x18124dddb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3393;

    // 0x18124ddec: add rax, r11
    rax = v7531;

    // 0x18124de00: sub rcx, rax
    rcx = t283;

    // 0x18124de03: add rcx, rdi
    rcx = v7731;

    // 0x18124de0a: mov esi, dword ptr [rbp - 0x18]
    rsi = t284;

    // 0x18124de0d: mov rdi, rsi
    rdi = v7752;

    // 0x18124de10: or rdi, rdx
    rdi = t285;

    // 0x18124de13: neg rdi
    rdi = t286;

    // 0x18124de16: add rdi, rsi
    rdi = t287;

    // 0x18124de19: add rdi, 0x1ff
    rdi = t288;

    // 0x18124de20: add rsi, rdx
    rsi = t289;

    // 0x18124de29: setb r8b
    r8 = t290;

    // 0x18124de30: sbb r8d, 0
    r8 = t291;

    // 0x18124de34: shl r8, 0x27
    r8 = t292;

    // 0x18124de38: and rdi, r11
    rdi = t293;

    // 0x18124de3b: sub rdi, rax
    rdi = t294;

    // 0x18124de3e: add rdi, r8
    rdi = t295;

    // 0x18124de41: sub rdi, rcx
    rdi = v7851;

    // 0x18124de44: add rcx, rax
    rcx = v7707;

    // 0x18124de4b: add rcx, rdi
    rcx = v7867;

    // 0x18124de5c: mov r15, r10
    r15 = v7315;

    // 0x18124de89: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3789;

    // 0x18124de90: xor rcx, rbx
    rcx = t296;

    // 0x18124de93: xor rdx, rbx
    rdx = t297;

    // 0x18124de9a: mov rax, rdx
    rax = v7947;

    // 0x18124de9d: sub rax, rcx
    rax = t298;

    // 0x18124dea0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4814;

    // 0x18124dea8: add rax, rcx
    rax = v7940;

    // 0x18124dec5: mov r14, rdx
    r14 = v8000;

    // 0x18124decc: mov r8, qword ptr [rbp - 0x70]
    r8 = v3724;

    // 0x18124ded0: sub r8, rax
    r8 = t299;

    // 0x18124ded3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5704;

    // 0x18124deda: mov rdx, r10
    rdx = v8031;

    // 0x18124dedd: mov r11, qword ptr [rbp - 0x50]
    r11 = v5726;

    // 0x18124dee1: or rdx, r11
    rdx = v8035;

    // 0x18124deed: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7232;

    // 0x18124def8: sub rsi, rax
    rsi = t300;

    // 0x18124defb: sub rsi, rdx
    rsi = v8074;

    // 0x18124defe: mov r13, r12
    r13 = v7263;

    // 0x18124df09: sub r8, rcx
    r8 = v8023;

    // 0x18124df0c: mov r9, r8
    r9 = v8098;

    // 0x18124df0f: add rcx, rax
    rcx = v7981;

    // 0x18124df12: mov r8, r14
    r8 = v8008;

    // 0x18124df15: xor r8, rbx
    r8 = t301;

    // 0x18124df1c: mov r12, rbx
    r12 = v7938;

    // 0x18124df1f: sub r8, rax
    r8 = t302;

    // 0x18124df22: sub r8, rdx
    r8 = v8138;

    // 0x18124df25: sub r8, rsi
    r8 = v8146;

    // 0x18124df28: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6349;

    // 0x18124df2c: or rdx, qword ptr [rbp - 0x10]
    rdx = v6754;

    // 0x18124df30: mov rax, r9
    rax = v8106;

    // 0x18124df37: mov r9, rdx
    r9 = v8164;

    // 0x18124df3e: add rcx, rax
    rcx = v8108;

    // 0x18124df41: sub r8, rax
    r8 = v8154;

    // 0x18124df49: add r8, rcx
    r8 = v8190;

    // 0x18124df51: mov r14, qword ptr [rbp - 0x18]
    r14 = v3964;

    // 0x18124df55: lea rcx, [r14 + rax]
    rcx = t303;

    // 0x18124df63: and rcx, rdx
    rcx = t304;

    // 0x18124df69: mov rax, qword ptr [rbp - 0x118]
    rax = v4888;

    // 0x18124df70: adc eax, 0
    rax = t305;

    // 0x18124df73: shl rax, 0x24
    rax = t306;

    // 0x18124df77: sub rcx, r14
    rcx = t307;

    // 0x18124df7a: add rcx, rax
    rcx = t308;

    // 0x18124df81: add r14, rcx
    r14 = v8220;

    // 0x18124df84: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4185;

    // 0x18124df8b: sub rbx, rcx
    rbx = v8287;

    // 0x18124dfb2: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3737;

    // 0x18124dfb9: imul rax, rcx
    rax = t309;

    // 0x18124dfbd: lea rdx, [rbx + rcx]
    rdx = t310;

    // 0x18124dfc1: mov rdi, r10
    rdi = v8031;

    // 0x18124dfc8: add rax, rbx
    rax = t311;

    // 0x18124dfcb: sub rax, rdi
    rax = v8332;

    // 0x18124dfd6: add r14, rcx
    r14 = v8279;

    // 0x18124dfd9: sub rdx, rcx
    rdx = v8324;

    // 0x18124dfe5: xor rsi, r12
    rsi = t312;

    // 0x18124dfe8: shr rsi, cl
    rsi = t313;

    // 0x18124dfeb: mov r10, qword ptr [rbp - 0x140]
    r10 = v4213;

    // 0x18124dff2: add r10, 0x27
    r10 = t314;

    // 0x18124e000: and r10, rcx
    r10 = t315;

    // 0x18124e003: add rsi, rbx
    rsi = t316;

    // 0x18124e006: sub rsi, rdi
    rsi = v8420;

    // 0x18124e009: sub rsi, rax
    rsi = v8428;

    // 0x18124e010: mov r12, r13
    r12 = v8090;

    // 0x18124e013: mov rcx, r14
    rcx = v8354;

    // 0x18124e016: add rcx, rsi
    rcx = v8450;

    // 0x18124e019: sub rdx, rsi
    rdx = v8362;

    // 0x18124e020: add rcx, rdx
    rcx = v8452;

    // 0x18124e027: mov r14, qword ptr [rbp - 0x130]
    r14 = v4298;

    // 0x18124e02e: adc r14d, dword ptr [rbp - 0x138]
    r14 = t317;

    // 0x18124e035: mov r13, qword ptr [rbp - 0x88]
    r13 = v3393;

    // 0x18124e040: shl r14, 0x27
    r14 = t318;

    // 0x18124e044: mov r8, rbx
    r8 = v8289;

    // 0x18124e047: add r10, rbx
    r10 = t319;

    // 0x18124e04a: add r10, r14
    r10 = t320;

    // 0x18124e04d: add r8, qword ptr [rbp - 0x150]
    r8 = t321;

    // 0x18124e054: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4318;

    // 0x18124e05b: shl rbx, 0x27
    rbx = t322;

    // 0x18124e05f: add r8, rbx
    r8 = t323;

    // 0x18124e062: sub r10, rdi
    r10 = v8529;

    // 0x18124e065: sub r8, rdi
    r8 = v8554;

    // 0x18124e068: sub r10, rax
    r10 = v8562;

    // 0x18124e06b: sub r8, rax
    r8 = v8570;

    // 0x18124e06e: sub r10, rsi
    r10 = v8578;

    // 0x18124e071: sub r8, rsi
    r8 = v8586;

    // 0x18124e074: sub r10, rdx
    r10 = v8594;

    // 0x18124e077: sub r8, rdx
    r8 = v8602;

    // 0x18124e07a: mov r11, qword ptr [rbp - 0xe0]
    r11 = v7188;

    // 0x18124e085: add rcx, r10
    rcx = v8472;

    // 0x18124e088: sub r8, r10
    r8 = v8618;

    // 0x18124e08b: mov r9, qword ptr [rbp - 0x28]
    r9 = v7157;

    // 0x18124e093: add r8, rcx
    r8 = v8632;

    // 0x18124e09d: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5868;

    // 0x18124e0b8: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3319;

    // 0x18124e0cb: sete dl
    rdx = t324;

    // 0x18124e0ce: mov esi, dword ptr [rbp - 0xa0]
    rsi = t325;

    // 0x18124e0d4: and esi, edx
    rsi = t326;

    // 0x18124e0d6: or esi, ebx
    rsi = t327;

    // 0x18124e0d8: mov edx, dword ptr [rbp - 0x9c]
    rdx = t328;

    // 0x18124e0de: or edx, esi
    rdx = t329;

    // 0x18124e0e0: mov esi, dword ptr [rbp - 0x94]
    rsi = t330;

    // 0x18124e0e6: or esi, dword ptr [rbp - 0x98]
    rsi = t331;

    // 0x18124e0ec: or esi, edx
    rsi = t332;

    // 0x18124e0f1: and eax, esi
    rax = t333;

    // 0x18124e0f3: or rbx, rcx
    rbx = v8712;

    // 0x18124e100: imul rdi, qword ptr [rbp - 0xd8]
    rdi = t334;

    // 0x18124e112: add rdx, rdi
    rdx = t335;

    // 0x18124e11a: and eax, 1
    rax = t336;

    // 0x18124e11d: mov r8, r12
    r8 = v8448;

    // 0x18124e120: or rbx, r12
    rbx = v8797;

    // 0x18124e12a: sub rdi, rdx
    rdi = v8806;

    // 0x18124e137: add rcx, rdi
    rcx = t337;

    // 0x18124e13a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5704;

    // 0x18124e149: sub rdi, rcx
    rdi = v8852;

    // 0x18124e156: add r12, rdi
    r12 = t338;

    // 0x18124e159: mov r10, qword ptr [rbp - 0x50]
    r10 = v5726;

    // 0x18124e161: sub rdi, r12
    rdi = v8887;

    // 0x18124e16e: add r14, rdi
    r14 = t339;

    // 0x18124e175: or r8, r10
    r8 = v8905;

    // 0x18124e178: or r8, r11
    r8 = v8626;

    // 0x18124e17b: mov r15, qword ptr [rbp - 0x70]
    r15 = v8164;

    // 0x18124e17f: or r8, r15
    r8 = v8947;

    // 0x18124e182: or rax, r9
    rax = v8825;

    // 0x18124e185: or rax, r8
    rax = v8956;

    // 0x18124e188: imul rax, qword ptr [rbp - 0xc8]
    rax = t340;

    // 0x18124e190: add rax, r13
    rax = v8970;

    // 0x18124e193: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3393;

    // 0x18124e1ab: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x18124e1d9: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3789;

    // 0x18124e1e0: mov eax, r13d
    rax = t341;

    // 0x18124e1e3: xor rax, rcx
    rax = t342;

    // 0x18124e1e6: and rax, r8
    rax = t343;

    // 0x18124e1e9: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3763;

    // 0x18124e1f0: sub rax, rcx
    rax = t344;

    // 0x18124e1f8: add rax, rcx
    rax = v9054;

    // 0x18124e1fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7349;

    // 0x18124e1ff: sub rcx, rax
    rcx = t345;

    // 0x18124e202: mov r8, r11
    r8 = v8626;

    // 0x18124e209: mov r11, qword ptr [rbp - 0x60]
    r11 = v7391;

    // 0x18124e20d: sub r11, rax
    r11 = t346;

    // 0x18124e210: sub r11, rcx
    r11 = v9094;

    // 0x18124e213: add rcx, rax
    rcx = v9068;

    // 0x18124e21a: add rcx, r11
    rcx = v9110;

    // 0x18124e224: mov rax, qword ptr [rbp - 0x90]
    rax = v8834;

    // 0x18124e22b: or rax, r10
    rax = v9141;

    // 0x18124e22e: or rax, r8
    rax = v9143;

    // 0x18124e231: or rax, rbx
    rax = v9150;

    // 0x18124e234: or rax, r15
    rax = v9157;

    // 0x18124e237: or rax, r9
    rax = v9164;

    // 0x18124e23a: mov r8, qword ptr [rbp - 0x178]
    r8 = v3776;

    // 0x18124e241: mov r9, qword ptr [rbp - 0x68]
    r9 = v7947;

    // 0x18124e245: sub r8, r9
    r8 = t347;

    // 0x18124e248: imul rax, r8
    rax = v9182;

    // 0x18124e24c: add rax, r9
    rax = t348;

    // 0x18124e256: mov r9, qword ptr [rbp - 0x20]
    r9 = v8118;

    // 0x18124e25a: sub r9, r13
    r9 = t349;

    // 0x18124e25d: mov r8, qword ptr [rbp - 8]
    r8 = v7170;

    // 0x18124e265: add r9, r13
    r9 = v9035;

    // 0x18124e26f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3802;

    // 0x18124e276: mov r9, qword ptr [rbp - 0x58]
    r9 = v8000;

    // 0x18124e27a: sub r9, rax
    r9 = v9250;

    // 0x18124e281: add r9, rax
    r9 = v9248;

    // 0x18124e28b: mov r13, rsi
    r13 = v8982;

    // 0x18124e28e: mov r15, qword ptr [rbp - 0x168]
    r15 = v4780;

    // 0x18124e295: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5088;

    // 0x18124e29c: sub rcx, r15
    rcx = t350;

    // 0x18124e2a9: add rax, rcx
    rax = t351;

    // 0x18124e2b0: lea rcx, [r15 + rax]
    rcx = v9285;

    // 0x18124e2b4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6772;

    // 0x18124e2bb: sub rsi, rcx
    rsi = t352;

    // 0x18124e2be: neg rcx
    rcx = t353;

    // 0x18124e2c1: mov r8, rcx
    r8 = v9323;

    // 0x18124e2c4: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3698;

    // 0x18124e2cb: sub r8, rbx
    r8 = t354;

    // 0x18124e2d8: add r11, r8
    r11 = t355;

    // 0x18124e2f0: sub rcx, r11
    rcx = v9323;

    // 0x18124e2f3: add r8, rcx
    r8 = t356;

    // 0x18124e2f6: mov r9, qword ptr [rbp - 0x40]
    r9 = v6349;

    // 0x18124e2fe: sub rsi, r11
    rsi = v9315;

    // 0x18124e301: sub rsi, r8
    rsi = v9389;

    // 0x18124e30e: add rcx, rsi
    rcx = t357;

    // 0x18124e311: add r15, rbx
    r15 = t358;

    // 0x18124e314: add r15, rax
    r15 = v9415;

    // 0x18124e317: add r15, r11
    r15 = v9423;

    // 0x18124e31a: add r15, r8
    r15 = v9431;

    // 0x18124e327: add rax, r15
    rax = t359;

    // 0x18124e32a: mov r8, qword ptr [rbp - 0x10]
    r8 = v6754;

    // 0x18124e332: add rax, rcx
    rax = v9449;

    // 0x18124e349: add rax, qword ptr [rbp - 0x128]
    rax = t360;

    // 0x18124e357: sub rdi, r14
    rdi = v8911;

    // 0x18124e364: add rax, rdi
    rax = t361;

    // 0x18124e36b: sub rdi, rax
    rdi = v9511;

    // 0x18124e36e: mov rsi, rax
    rsi = v9529;

    // 0x18124e37b: add rax, rdi
    rax = t362;

    // 0x18124e382: sub rdi, rax
    rdi = v9533;

    // 0x18124e385: mov rcx, rax
    rcx = v9553;

    // 0x18124e392: add rax, rdi
    rax = t363;

    // 0x18124e39a: add rdx, qword ptr [rbp - 0x180]
    rdx = v3272;

    // 0x18124e3a1: add rdx, qword ptr [rbp - 0x18]
    rdx = v9581;

    // 0x18124e3a5: add rdx, r12
    rdx = v9589;

    // 0x18124e3a8: add rdx, r14
    rdx = v9597;

    // 0x18124e3ab: add rdx, rsi
    rdx = v9605;

    // 0x18124e3ae: add rdx, rcx
    rdx = v9613;

    // 0x18124e3b1: add rdx, rax
    rdx = v9621;

    // 0x18124e3be: add rax, rdx
    rax = t364;

    // 0x18124e3c1: add rax, qword ptr [rbp - 0x38]
    rax = t365;

    // 0x18124e3c5: mov r12, r13
    r12 = v9283;

    // 0x18124e3cf: pop rbp
    rbp = v2057;

    // 0x180392a13: mov rsp, r12
    rsp = v9655;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7488;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7879;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8210;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8654;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8974;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9122;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9194;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9229;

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
    rax = v9264;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v9697;

    // 0x18019f210: mov r8, rcx
    r8 = v9697;

    // 0x18019f213: imul r8, rax
    r8 = t366;

    // 0x18019f217: mov r14, r8
    r14 = v9835;

    // 0x18019f21a: shr r14, 0x20
    r14 = t367;

    // 0x18019f21e: mov rcx, r8
    rcx = v9835;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t368;

    // 0x18019f225: shr r14, cl
    r14 = t369;

    // 0x18019f228: mov rsi, rdx
    rsi = v9699;

    // 0x18019f22b: xor r14, r8
    r14 = t370;

    // 0x18019f22e: imul r14, rax
    r14 = t371;

    // 0x18019f232: xor r14, rdi
    r14 = t372;

    // 0x18019f23f: imul rax, r14
    rax = t373;

    // 0x18019f24a: neg rax
    rax = t374;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t375;

    // 0x18019f266: neg rax
    rax = t376;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t377;

    // 0x18019f282: neg rax
    rax = t378;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t379;

    // 0x18019f2a1: xor r8, rdi
    r8 = t380;

    // 0x18019f2a4: xor r8, rax
    r8 = t381;

    // 0x18019f2b1: imul rax, r14
    rax = t382;

    // 0x18019f2bc: sub r9, rax
    r9 = t383;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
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
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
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
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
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
    *(uint8_t*)0x7fff001feebf = t405;
    *(uint8_t*)0x7fff001feebe = t406;
    *(uint8_t*)0x7fff001feebd = t407;
    *(uint8_t*)0x7fff001feebc = t408;
    *(uint8_t*)0x7fff001feebb = t409;
    *(uint8_t*)0x7fff001feeba = t410;
    *(uint8_t*)0x7fff001feeb9 = t411;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t412;
    *(uint8_t*)0x7fff001feec6 = t413;
    *(uint8_t*)0x7fff001feec5 = t414;
    *(uint8_t*)0x7fff001feec4 = t415;
    *(uint8_t*)0x7fff001feec3 = t416;
    *(uint8_t*)0x7fff001feec2 = t417;
    *(uint8_t*)0x7fff001feec1 = t418;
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
    *(uint8_t*)0x7fff001feee7 = t419;
    *(uint8_t*)0x7fff001feee6 = t420;
    *(uint8_t*)0x7fff001feee5 = t421;
    *(uint8_t*)0x7fff001feee4 = t422;
    *(uint8_t*)0x7fff001feee3 = t423;
    *(uint8_t*)0x7fff001feee2 = t424;
    *(uint8_t*)0x7fff001feee1 = t425;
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
    *(uint8_t*)0x7fff001feeff = t426;
    *(uint8_t*)0x7fff001feefe = t427;
    *(uint8_t*)0x7fff001feefd = t428;
    *(uint8_t*)0x7fff001feefc = t429;
    *(uint8_t*)0x7fff001feefb = t430;
    *(uint8_t*)0x7fff001feefa = t431;
    *(uint8_t*)0x7fff001feef9 = t432;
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
    *(uint8_t*)0x7fff001fef0f = t433;
    *(uint8_t*)0x7fff001fef0e = t434;
    *(uint8_t*)0x7fff001fef0d = t435;
    *(uint8_t*)0x7fff001fef0c = t436;
    *(uint8_t*)0x7fff001fef0b = t437;
    *(uint8_t*)0x7fff001fef0a = t438;
    *(uint8_t*)0x7fff001fef09 = t439;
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
    *(uint8_t*)0x7fff001fef37 = t440;
    *(uint8_t*)0x7fff001fef36 = t441;
    *(uint8_t*)0x7fff001fef35 = t442;
    *(uint8_t*)0x7fff001fef34 = t443;
    *(uint8_t*)0x7fff001fef33 = t444;
    *(uint8_t*)0x7fff001fef32 = t445;
    *(uint8_t*)0x7fff001fef31 = t446;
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
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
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
    *(uint8_t*)0x7fff001fef7f = t454;
    *(uint8_t*)0x7fff001fef7e = t455;
    *(uint8_t*)0x7fff001fef7d = t456;
    *(uint8_t*)0x7fff001fef7c = t457;
    *(uint8_t*)0x7fff001fef7b = t458;
    *(uint8_t*)0x7fff001fef7a = t459;
    *(uint8_t*)0x7fff001fef79 = t460;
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
    *(uint8_t*)0x7fff001fefbf = t461;
    *(uint8_t*)0x7fff001fefbe = t462;
    *(uint8_t*)0x7fff001fefbd = t463;
    *(uint8_t*)0x7fff001fefbc = t464;
    *(uint8_t*)0x7fff001fefbb = t465;
    *(uint8_t*)0x7fff001fefba = t466;
    *(uint8_t*)0x7fff001fefb9 = t467;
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

    // 0x1803d0348: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c25156: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c25167: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18124cea5: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18124ceca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5dbc641429931887;

    // 0x18124cedd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5dbc641429931888;

    // 0x18124cee3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2827;

    // 0x18124cef4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x18124cf08: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2867;

    // 0x18124cf2d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x33d263a58442ad66;

    // 0x18124cf36: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2918;

    // 0x18124d048: cmp r14, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x18124d053: and ecx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x18124d055: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t470;
    *(uint8_t*)0x7fff001fed5e = t471;
    *(uint8_t*)0x7fff001fed5d = t472;
    *(uint8_t*)0x7fff001fed5c = t473;
    *(uint8_t*)0x7fff001fed5b = t474;
    *(uint8_t*)0x7fff001fed5a = t475;
    *(uint8_t*)0x7fff001fed59 = t476;
    *(uint64_t*)0x7fff001fed58 = v3248;

    // 0x18124d06f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t477;
    *(uint8_t*)0x7fff001fecb6 = t478;
    *(uint8_t*)0x7fff001fecb5 = t479;
    *(uint8_t*)0x7fff001fecb4 = t480;
    *(uint8_t*)0x7fff001fecb3 = t481;
    *(uint8_t*)0x7fff001fecb2 = t482;
    *(uint8_t*)0x7fff001fecb1 = t483;
    *(uint64_t*)0x7fff001fecb0 = v3272;

    // 0x18124d082: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xb;
    *(uint8_t*)0x7fff001fee06 = 0x4;
    *(uint8_t*)0x7fff001fee05 = 0x69;
    *(uint8_t*)0x7fff001fee04 = 0xd1;
    *(uint8_t*)0x7fff001fee03 = 0x29;
    *(uint8_t*)0x7fff001fee02 = 0x83;
    *(uint8_t*)0x7fff001fee01 = 0x6f;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x18124d086: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb87ca30185ff0a5d;

    // 0x18124d08c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3319;

    // 0x18124d09f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb87ca30185ff0a5e;

    // 0x18124d0a5: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3349;

    // 0x18124d16f: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t484;
    *(uint8_t*)0x7fff001fedf6 = t485;
    *(uint8_t*)0x7fff001fedf5 = t486;
    *(uint8_t*)0x7fff001fedf4 = t487;
    *(uint8_t*)0x7fff001fedf3 = t488;
    *(uint8_t*)0x7fff001fedf2 = t489;
    *(uint8_t*)0x7fff001fedf1 = t490;
    *(uint64_t*)0x7fff001fedf0 = v3501;

    // 0x18124d1c3: cmp r13, rcx
    *(bytes<0>*)<sym> = t491;

    // 0x18124d1d1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v3393;

    // 0x18124d1db: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x10;
    *(uint8_t*)0x7fff001fed66 = 0x49;
    *(uint8_t*)0x7fff001fed65 = 0xe9;
    *(uint8_t*)0x7fff001fed64 = 0x10;
    *(uint8_t*)0x7fff001fed63 = 0x3a;
    *(uint8_t*)0x7fff001fed62 = 0x2;
    *(uint8_t*)0x7fff001fed61 = 0x3f;
    *(uint64_t*)0x7fff001fed60 = v3698;

    // 0x18124d1e6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t492;
    *(uint8_t*)0x7fff001fedce = t493;
    *(uint8_t*)0x7fff001fedcd = t494;
    *(uint8_t*)0x7fff001fedcc = t495;
    *(uint8_t*)0x7fff001fedcb = t496;
    *(uint8_t*)0x7fff001fedca = t497;
    *(uint8_t*)0x7fff001fedc9 = t498;
    *(uint64_t*)0x7fff001fedc8 = v3711;

    // 0x18124d1ee: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t499;
    *(uint8_t*)0x7fff001fedc6 = t500;
    *(uint8_t*)0x7fff001fedc5 = t501;
    *(uint8_t*)0x7fff001fedc4 = t502;
    *(uint8_t*)0x7fff001fedc3 = t503;
    *(uint8_t*)0x7fff001fedc2 = t504;
    *(uint8_t*)0x7fff001fedc1 = t505;
    *(uint64_t*)0x7fff001fedc0 = v3724;

    // 0x18124d1f9: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t506;
    *(uint8_t*)0x7fff001fecde = t507;
    *(uint8_t*)0x7fff001fecdd = t508;
    *(uint8_t*)0x7fff001fecdc = t509;
    *(uint8_t*)0x7fff001fecdb = t510;
    *(uint8_t*)0x7fff001fecda = t511;
    *(uint8_t*)0x7fff001fecd9 = t512;
    *(uint64_t*)0x7fff001fecd8 = v3737;

    // 0x18124d207: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t513;
    *(uint8_t*)0x7fff001fed6e = t514;
    *(uint8_t*)0x7fff001fed6d = t515;
    *(uint8_t*)0x7fff001fed6c = t516;
    *(uint8_t*)0x7fff001fed6b = t517;
    *(uint8_t*)0x7fff001fed6a = t518;
    *(uint8_t*)0x7fff001fed69 = t519;
    *(uint64_t*)0x7fff001fed68 = v3750;

    // 0x18124d215: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t520;
    *(uint8_t*)0x7fff001fecc6 = t521;
    *(uint8_t*)0x7fff001fecc5 = t522;
    *(uint8_t*)0x7fff001fecc4 = t523;
    *(uint8_t*)0x7fff001fecc3 = t524;
    *(uint8_t*)0x7fff001fecc2 = t525;
    *(uint8_t*)0x7fff001fecc1 = t526;
    *(uint64_t*)0x7fff001fecc0 = v3763;

    // 0x18124d223: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t527;
    *(uint8_t*)0x7fff001fecbe = t528;
    *(uint8_t*)0x7fff001fecbd = t529;
    *(uint8_t*)0x7fff001fecbc = t530;
    *(uint8_t*)0x7fff001fecbb = t531;
    *(uint8_t*)0x7fff001fecba = t532;
    *(uint8_t*)0x7fff001fecb9 = t533;
    *(uint64_t*)0x7fff001fecb8 = v3776;

    // 0x18124d231: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t534;
    *(uint8_t*)0x7fff001fed76 = t535;
    *(uint8_t*)0x7fff001fed75 = t536;
    *(uint8_t*)0x7fff001fed74 = t537;
    *(uint8_t*)0x7fff001fed73 = t538;
    *(uint8_t*)0x7fff001fed72 = t539;
    *(uint8_t*)0x7fff001fed71 = t540;
    *(uint64_t*)0x7fff001fed70 = v3789;

    // 0x18124d23f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3802;

    // 0x18124d252: and ecx, r14d
    *(bytes<0>*)<sym> = t541;

    // 0x18124d255: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t542;
    *(uint8_t*)0x7fff001fede6 = t543;
    *(uint8_t*)0x7fff001fede5 = t544;
    *(uint8_t*)0x7fff001fede4 = t545;
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint64_t*)0x7fff001fede0 = v3822;

    // 0x18124d289: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3891;

    // 0x18124d2cf: cmp rax, rdx
    *(bytes<0>*)<sym> = t549;

    // 0x18124d2d2: mov r14d, edi
    *(bytes<0>*)<sym> = t550;

    // 0x18124d2d5: adc r14d, -1
    *(bytes<0>*)<sym> = t551;

    // 0x18124d306: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4017;

    // 0x18124d310: cmp rcx, rdx
    *(bytes<0>*)<sym> = t552;

    // 0x18124d313: mov esi, edi
    *(bytes<0>*)<sym> = t550;

    // 0x18124d315: adc esi, 0
    *(bytes<0>*)<sym> = t553;

    // 0x18124d318: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18124d31c: adc esi, -1
    *(bytes<0>*)<sym> = t554;

    // 0x18124d32b: cmp r12, rcx
    *(bytes<0>*)<sym> = t555;

    // 0x18124d330: adc edx, 0
    *(bytes<0>*)<sym> = t556;

    // 0x18124d333: shr edx, 0x18
    *(bytes<0>*)<sym> = t557;

    // 0x18124d336: and edx, 1
    *(bytes<0>*)<sym> = t558;

    // 0x18124d339: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t559;
    *(uint8_t*)0x7fff001fee1e = t560;
    *(uint8_t*)0x7fff001fee1d = t561;
    *(uint8_t*)0x7fff001fee1c = t562;
    *(uint8_t*)0x7fff001fee1b = t563;
    *(uint8_t*)0x7fff001fee1a = t564;
    *(uint8_t*)0x7fff001fee19 = t565;
    *(uint64_t*)0x7fff001fee18 = v3964;

    // 0x18124d343: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t566;
    *(uint8_t*)0x7fff001fed7e = t567;
    *(uint8_t*)0x7fff001fed7d = t568;
    *(uint8_t*)0x7fff001fed7c = t569;
    *(uint8_t*)0x7fff001fed7b = t570;
    *(uint8_t*)0x7fff001fed7a = t571;
    *(uint8_t*)0x7fff001fed79 = t572;
    *(uint64_t*)0x7fff001fed78 = v4185;

    // 0x18124d353: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = t573;
    *(uint8_t*)0x7fff001fecf6 = t574;
    *(uint8_t*)0x7fff001fecf5 = t575;
    *(uint8_t*)0x7fff001fecf4 = t576;
    *(uint8_t*)0x7fff001fecf3 = t577;
    *(uint8_t*)0x7fff001fecf2 = t578;
    *(uint8_t*)0x7fff001fecf1 = t579;
    *(uint64_t*)0x7fff001fecf0 = v4213;

    // 0x18124d360: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t580;
    *(uint8_t*)0x7fff001fece6 = t581;
    *(uint8_t*)0x7fff001fece5 = t582;
    *(uint8_t*)0x7fff001fece4 = t583;
    *(uint8_t*)0x7fff001fece3 = t584;
    *(uint8_t*)0x7fff001fece2 = t585;
    *(uint8_t*)0x7fff001fece1 = t586;
    *(uint64_t*)0x7fff001fece0 = v4234;

    // 0x18124d36a: cmp rbx, r9
    *(bytes<0>*)<sym> = t587;

    // 0x18124d371: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4267;

    // 0x18124d378: cmp rbx, 1
    *(bytes<0>*)<sym> = t588;

    // 0x18124d37c: adc eax, -1
    *(bytes<0>*)<sym> = t589;

    // 0x18124d37f: sub eax, edi
    *(bytes<0>*)<sym> = t590;

    // 0x18124d381: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t591;
    *(uint8_t*)0x7fff001fed06 = t592;
    *(uint8_t*)0x7fff001fed05 = t593;
    *(uint8_t*)0x7fff001fed04 = t594;
    *(uint8_t*)0x7fff001fed03 = t595;
    *(uint8_t*)0x7fff001fed02 = t596;
    *(uint8_t*)0x7fff001fed01 = t597;
    *(uint64_t*)0x7fff001fed00 = v4298;

    // 0x18124d388: lea edi, [rax + r8]
    *(bytes<0>*)<sym> = t598;

    // 0x18124d38c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t599;
    *(uint8_t*)0x7fff001fecee = t600;
    *(uint8_t*)0x7fff001feced = t601;
    *(uint8_t*)0x7fff001fecec = t602;
    *(uint8_t*)0x7fff001feceb = t603;
    *(uint8_t*)0x7fff001fecea = t604;
    *(uint8_t*)0x7fff001fece9 = t605;
    *(uint64_t*)0x7fff001fece8 = v4318;

    // 0x18124d396: shr r13d, 0x18
    *(bytes<0>*)<sym> = t606;

    // 0x18124d39a: and r13d, 1
    *(bytes<0>*)<sym> = t607;

    // 0x18124d4a9: movzx eax, r13b
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x18124d4ad: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t610;
    *(uint8_t*)0x7fff001fedd6 = t611;
    *(uint8_t*)0x7fff001fedd5 = t612;
    *(uint8_t*)0x7fff001fedd4 = t613;
    *(uint8_t*)0x7fff001fedd3 = t614;
    *(uint8_t*)0x7fff001fedd2 = t615;
    *(uint8_t*)0x7fff001fedd1 = t616;
    *(uint64_t*)0x7fff001fedd0 = v4696;

    // 0x18124d4f4: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t617;
    *(uint8_t*)0x7fff001fecce = t618;
    *(uint8_t*)0x7fff001feccd = t619;
    *(uint8_t*)0x7fff001feccc = t620;
    *(uint8_t*)0x7fff001feccb = t621;
    *(uint8_t*)0x7fff001fecca = t622;
    *(uint8_t*)0x7fff001fecc9 = t623;
    *(uint64_t*)0x7fff001fecc8 = v4780;

    // 0x18124d517: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4814;

    // 0x18124d555: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t624;
    *(uint8_t*)0x7fff001fed1e = t625;
    *(uint8_t*)0x7fff001fed1d = t626;
    *(uint8_t*)0x7fff001fed1c = t627;
    *(uint8_t*)0x7fff001fed1b = t628;
    *(uint8_t*)0x7fff001fed1a = t629;
    *(uint8_t*)0x7fff001fed19 = t630;
    *(uint64_t*)0x7fff001fed18 = v4888;

    // 0x18124d566: cmp rsi, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x18124d569: adc ebx, 0
    *(bytes<0>*)<sym> = t632;

    // 0x18124d56c: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18124d570: adc ebx, -1
    *(bytes<0>*)<sym> = t633;

    // 0x18124d5da: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t634;
    *(uint8_t*)0x7fff001fecd6 = t635;
    *(uint8_t*)0x7fff001fecd5 = t636;
    *(uint8_t*)0x7fff001fecd4 = t637;
    *(uint8_t*)0x7fff001fecd3 = t638;
    *(uint8_t*)0x7fff001fecd2 = t639;
    *(uint8_t*)0x7fff001fecd1 = t640;
    *(uint64_t*)0x7fff001fecd0 = v5088;

    // 0x18124d69d: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t641;
    *(uint32_t*)0x7fff001fed90 = t642;

    // 0x18124d6e2: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t643;
    *(uint8_t*)0x7fff001fed16 = t644;
    *(uint8_t*)0x7fff001fed15 = t645;
    *(uint8_t*)0x7fff001fed14 = t646;
    *(uint8_t*)0x7fff001fed13 = t647;
    *(uint8_t*)0x7fff001fed12 = t648;
    *(uint8_t*)0x7fff001fed11 = t649;
    *(uint64_t*)0x7fff001fed10 = v5394;

    // 0x18124d731: cmp rdi, rax
    *(bytes<0>*)<sym> = t650;

    // 0x18124d737: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t651;
    *(uint32_t*)0x7fff001fed94 = t652;

    // 0x18124d77d: cmp r9, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x18124d783: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t654;
    *(uint32_t*)0x7fff001fed98 = t655;

    // 0x18124d7c6: cmp rdi, rax
    *(bytes<0>*)<sym> = t656;

    // 0x18124d7cc: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t657;
    *(uint32_t*)0x7fff001fed9c = t658;

    // 0x18124d7e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5704;

    // 0x18124d7f0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5726;

    // 0x18124d821: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t659;
    *(uint8_t*)0x7fff001fed0e = t660;
    *(uint8_t*)0x7fff001fed0d = t661;
    *(uint8_t*)0x7fff001fed0c = t662;
    *(uint8_t*)0x7fff001fed0b = t663;
    *(uint8_t*)0x7fff001fed0a = t664;
    *(uint8_t*)0x7fff001fed09 = t665;
    *(uint64_t*)0x7fff001fed08 = v5793;

    // 0x18124d883: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5908;

    // 0x18124d89c: cmp rcx, r8
    *(bytes<0>*)<sym> = v5878;

    // 0x18124d8a2: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18124d91a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6108;

    // 0x18124d95d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6186;

    // 0x18124d9ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6289;

    // 0x18124d9e9: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x2f;
    *(uint8_t*)0x7fff001fed26 = 0xad;
    *(uint8_t*)0x7fff001fed25 = 0x4c;
    *(uint8_t*)0x7fff001fed24 = 0x8e;
    *(uint8_t*)0x7fff001fed23 = 0x38;
    *(uint8_t*)0x7fff001fed22 = 0x2c;
    *(uint8_t*)0x7fff001fed21 = 0xdf;
    *(uint64_t*)0x7fff001fed20 = v6367;

    // 0x18124dabb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6349;

    // 0x18124db03: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3ff00bea12eedd65;

    // 0x18124db3d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x5e;
    *(uint8_t*)0x7fff001fed2e = 0xfb;
    *(uint8_t*)0x7fff001fed2d = 0x65;
    *(uint8_t*)0x7fff001fed2c = 0xb;
    *(uint8_t*)0x7fff001fed2b = 0x8c;
    *(uint8_t*)0x7fff001fed2a = 0x4e;
    *(uint8_t*)0x7fff001fed29 = 0x33;
    *(uint64_t*)0x7fff001fed28 = v6772;

    // 0x18124dc43: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6754;

    // 0x18124dc71: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7157;

    // 0x18124dc78: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7170;

    // 0x18124dcaf: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7232;

    // 0x18124dcfb: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5868;

    // 0x18124dd08: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7349;

    // 0x18124dd18: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t666;
    *(uint8_t*)0x7fff001fedd6 = t667;
    *(uint8_t*)0x7fff001fedd5 = t668;
    *(uint8_t*)0x7fff001fedd4 = t669;
    *(uint8_t*)0x7fff001fedd3 = t670;
    *(uint8_t*)0x7fff001fedd2 = t671;
    *(uint8_t*)0x7fff001fedd1 = t672;
    *(uint64_t*)0x7fff001fedd0 = v7391;

    // 0x18124dd2e: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7188;

    // 0x18124dd93: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7568;

    // 0x18124ddbb: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124ddc2: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7627;

    // 0x18124ddd7: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t673;
    *(uint8_t*)0x7fff001fedfe = t674;
    *(uint8_t*)0x7fff001fedfd = t675;
    *(uint8_t*)0x7fff001fedfc = t676;
    *(uint8_t*)0x7fff001fedfb = t677;
    *(uint8_t*)0x7fff001fedfa = t678;
    *(uint8_t*)0x7fff001fedf9 = t679;
    *(uint64_t*)0x7fff001fedf8 = v7662;

    // 0x18124dde2: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = t673;
    *(uint8_t*)0x7fff001fee46 = t674;
    *(uint8_t*)0x7fff001fee45 = t675;
    *(uint8_t*)0x7fff001fee44 = t676;
    *(uint8_t*)0x7fff001fee43 = t677;
    *(uint8_t*)0x7fff001fee42 = t678;
    *(uint8_t*)0x7fff001fee41 = t679;
    *(uint64_t*)0x7fff001fee40 = v7662;

    // 0x18124dde8: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t680;
    *(uint8_t*)0x7fff001fee4e = t681;
    *(uint8_t*)0x7fff001fee4d = t682;
    *(uint8_t*)0x7fff001fee4c = t683;
    *(uint8_t*)0x7fff001fee4b = t684;
    *(uint8_t*)0x7fff001fee4a = t685;
    *(uint8_t*)0x7fff001fee49 = t686;
    *(uint64_t*)0x7fff001fee48 = v7488;

    // 0x18124de0a: mov esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t687;

    // 0x18124de26: cmp rsi, rdx
    *(bytes<0>*)<sym> = t688;

    // 0x18124de2d: cmp rsi, rdi
    *(bytes<0>*)<sym> = t689;

    // 0x18124de30: sbb r8d, 0
    *(bytes<0>*)<sym> = t690;

    // 0x18124de4e: mov qword ptr [rbx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t691;
    *(uint8_t*)0x7fff001fee7e = t692;
    *(uint8_t*)0x7fff001fee7d = t693;
    *(uint8_t*)0x7fff001fee7c = t694;
    *(uint8_t*)0x7fff001fee7b = t695;
    *(uint8_t*)0x7fff001fee7a = t696;
    *(uint8_t*)0x7fff001fee79 = t697;
    *(uint64_t*)0x7fff001fee78 = v7879;

    // 0x18124de96: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t698;
    *(uint8_t*)0x7fff001fedce = t699;
    *(uint8_t*)0x7fff001fedcd = t700;
    *(uint8_t*)0x7fff001fedcc = t701;
    *(uint8_t*)0x7fff001fedcb = t702;
    *(uint8_t*)0x7fff001fedca = t703;
    *(uint8_t*)0x7fff001fedc9 = t704;
    *(uint64_t*)0x7fff001fedc8 = v7947;

    // 0x18124dec8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x49;
    *(uint8_t*)0x7fff001fedde = 0xd1;
    *(uint8_t*)0x7fff001feddd = 0x20;
    *(uint8_t*)0x7fff001feddc = 0x35;
    *(uint8_t*)0x7fff001feddb = 0x48;
    *(uint8_t*)0x7fff001fedda = 0xb9;
    *(uint8_t*)0x7fff001fedd9 = 0x43;
    *(uint64_t*)0x7fff001fedd8 = v8000;

    // 0x18124df18: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v8118;

    // 0x18124df3a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8164;

    // 0x18124df66: cmp rcx, rax
    *(bytes<0>*)<sym> = t712;

    // 0x18124df70: adc eax, 0
    *(bytes<0>*)<sym> = t713;

    // 0x18124e023: cmp r10, 0x27
    *(bytes<0>*)<sym> = t714;

    // 0x18124e02e: adc r14d, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t715;

    // 0x18124e03c: mov qword ptr [r13 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t716;
    *(uint8_t*)0x7fff001feebe = t717;
    *(uint8_t*)0x7fff001feebd = t718;
    *(uint8_t*)0x7fff001feebc = t719;
    *(uint8_t*)0x7fff001feebb = t720;
    *(uint8_t*)0x7fff001feeba = t721;
    *(uint8_t*)0x7fff001feeb9 = t722;
    *(uint64_t*)0x7fff001feeb8 = v8210;

    // 0x18124e096: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t723;
    *(uint8_t*)0x7fff001feec6 = t724;
    *(uint8_t*)0x7fff001feec5 = t725;
    *(uint8_t*)0x7fff001feec4 = t726;
    *(uint8_t*)0x7fff001feec3 = t727;
    *(uint8_t*)0x7fff001feec2 = t728;
    *(uint8_t*)0x7fff001feec1 = t729;
    *(uint64_t*)0x7fff001feec0 = v8654;

    // 0x18124e0a4: sub qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t513;
    *(uint8_t*)0x7fff001fed6e = t514;
    *(uint8_t*)0x7fff001fed6d = t515;
    *(uint8_t*)0x7fff001fed6c = t516;
    *(uint8_t*)0x7fff001fed6b = t517;
    *(uint8_t*)0x7fff001fed6a = t518;
    *(uint8_t*)0x7fff001fed69 = t519;
    *(uint64_t*)0x7fff001fed68 = v3750;

    // 0x18124e0c3: cmp qword ptr [rbp - 0x120], 0
    *(bytes<0>*)<sym> = v5394;

    // 0x18124e0ce: mov esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t642;

    // 0x18124e0d4: and esi, edx
    *(bytes<0>*)<sym> = t730;

    // 0x18124e0d6: or esi, ebx
    *(bytes<0>*)<sym> = t731;

    // 0x18124e0d8: mov edx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t652;

    // 0x18124e0de: or edx, esi
    *(bytes<0>*)<sym> = t732;

    // 0x18124e0e0: mov esi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t658;

    // 0x18124e0e6: or esi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t733;

    // 0x18124e0ec: or esi, edx
    *(bytes<0>*)<sym> = t734;

    // 0x18124e0f1: and eax, esi
    *(bytes<0>*)<sym> = t735;

    // 0x18124e11a: and eax, 1
    *(bytes<0>*)<sym> = t736;

    // 0x18124e123: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8834;

    // 0x18124e145: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8872;

    // 0x18124e19a: mov qword ptr [rsi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t737;
    *(uint8_t*)0x7fff001feefe = t738;
    *(uint8_t*)0x7fff001feefd = t739;
    *(uint8_t*)0x7fff001feefc = t740;
    *(uint8_t*)0x7fff001feefb = t741;
    *(uint8_t*)0x7fff001feefa = t742;
    *(uint8_t*)0x7fff001feef9 = t743;
    *(uint64_t*)0x7fff001feef8 = v8974;

    // 0x18124e1e0: mov eax, r13d
    *(bytes<0>*)<sym> = t744;

    // 0x18124e21d: mov qword ptr [rsi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t745;
    *(uint8_t*)0x7fff001fef0e = t746;
    *(uint8_t*)0x7fff001fef0d = t747;
    *(uint8_t*)0x7fff001fef0c = t748;
    *(uint8_t*)0x7fff001fef0b = t749;
    *(uint8_t*)0x7fff001fef0a = t750;
    *(uint8_t*)0x7fff001fef09 = t751;
    *(uint64_t*)0x7fff001fef08 = v9122;

    // 0x18124e24f: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t752;
    *(uint8_t*)0x7fff001fef36 = t753;
    *(uint8_t*)0x7fff001fef35 = t754;
    *(uint8_t*)0x7fff001fef34 = t755;
    *(uint8_t*)0x7fff001fef33 = t756;
    *(uint8_t*)0x7fff001fef32 = t757;
    *(uint8_t*)0x7fff001fef31 = t758;
    *(uint64_t*)0x7fff001fef30 = v9194;

    // 0x18124e268: mov qword ptr [rsi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t759;
    *(uint8_t*)0x7fff001fef66 = t760;
    *(uint8_t*)0x7fff001fef65 = t761;
    *(uint8_t*)0x7fff001fef64 = t762;
    *(uint8_t*)0x7fff001fef63 = t763;
    *(uint8_t*)0x7fff001fef62 = t764;
    *(uint8_t*)0x7fff001fef61 = t765;
    *(uint64_t*)0x7fff001fef60 = v9229;

    // 0x18124e284: mov qword ptr [rsi + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9264;

    // 0x18124e335: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t766;
    *(uint8_t*)0x7fff001fefde = t767;
    *(uint8_t*)0x7fff001fefdd = t768;
    *(uint8_t*)0x7fff001fefdc = t769;
    *(uint8_t*)0x7fff001fefdb = t770;
    *(uint8_t*)0x7fff001fefda = t771;
    *(uint8_t*)0x7fff001fefd9 = t772;
    *(uint64_t*)0x7fff001fefd8 = v9463;

    // 0x18124e350: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t773;
    *(uint8_t*)0x7fff001fefe6 = t774;
    *(uint8_t*)0x7fff001fefe5 = t775;
    *(uint8_t*)0x7fff001fefe4 = t776;
    *(uint8_t*)0x7fff001fefe3 = t777;
    *(uint8_t*)0x7fff001fefe2 = t778;
    *(uint8_t*)0x7fff001fefe1 = t779;
    *(uint64_t*)0x7fff001fefe0 = v9492;

    // 0x180392a16: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x180392a1b;

    // 0x180392a23: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x180392a28;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t780;
    *(uint8_t*)0x7fff001feff6 = t781;
    *(uint8_t*)0x7fff001feff5 = t782;
    *(uint8_t*)0x7fff001feff4 = t783;
    *(uint8_t*)0x7fff001feff3 = t784;
    *(uint8_t*)0x7fff001feff2 = t785;
    *(uint8_t*)0x7fff001feff1 = t786;
    *(uint64_t*)0x7fff001feff0 = v9709;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t787;
    *(uint8_t*)0x7fff001fefee = t788;
    *(uint8_t*)0x7fff001fefed = t789;
    *(uint8_t*)0x7fff001fefec = t790;
    *(uint8_t*)0x7fff001fefeb = t791;
    *(uint8_t*)0x7fff001fefea = t792;
    *(uint8_t*)0x7fff001fefe9 = t793;
    *(uint64_t*)0x7fff001fefe8 = v9725;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t794;
    *(uint8_t*)0x7fff001fefe6 = t795;
    *(uint8_t*)0x7fff001fefe5 = t796;
    *(uint8_t*)0x7fff001fefe4 = t797;
    *(uint8_t*)0x7fff001fefe3 = t798;
    *(uint8_t*)0x7fff001fefe2 = t799;
    *(uint8_t*)0x7fff001fefe1 = t800;
    *(uint64_t*)0x7fff001fefe0 = v9683;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t801;
    *(uint8_t*)0x7fff001fefde = t802;
    *(uint8_t*)0x7fff001fefdd = t803;
    *(uint8_t*)0x7fff001fefdc = t804;
    *(uint8_t*)0x7fff001fefdb = t805;
    *(uint8_t*)0x7fff001fefda = t806;
    *(uint8_t*)0x7fff001fefd9 = t807;
    *(uint64_t*)0x7fff001fefd8 = v9739;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t808;
    *(uint8_t*)0x7fff001fefd6 = t809;
    *(uint8_t*)0x7fff001fefd5 = t810;
    *(uint8_t*)0x7fff001fefd4 = t811;
    *(uint8_t*)0x7fff001fefd3 = t812;
    *(uint8_t*)0x7fff001fefd2 = t813;
    *(uint8_t*)0x7fff001fefd1 = t814;
    *(uint64_t*)0x7fff001fefd0 = v9717;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x89e5e8b12d22ca43: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t815;
    *(uint8_t*)0xf8acd178af2d14d4 = t815;

    // 0x89e5e8b12d22ca45: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t816;
    *(uint8_t*)0xf8acd178af2d14d4 = t816;

    // 0x89e5e8b12d22ca47: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t817;
    *(uint8_t*)0xf8acd178af2d14d4 = t817;

    // 0x89e5e8b12d22ca49: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t818;
    *(uint8_t*)0xf8acd178af2d14d4 = t818;

    // 0x89e5e8b12d22ca4b: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t819;
    *(uint8_t*)0xf8acd178af2d14d4 = t819;

    // 0x89e5e8b12d22ca4d: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t820;
    *(uint8_t*)0xf8acd178af2d14d4 = t820;

    // 0x89e5e8b12d22ca4f: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t821;
    *(uint8_t*)0xf8acd178af2d14d4 = t821;

    // 0x89e5e8b12d22ca51: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t822;
    *(uint8_t*)0xf8acd178af2d14d4 = t822;

    // 0x89e5e8b12d22ca53: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t823;
    *(uint8_t*)0xf8acd178af2d14d4 = t823;

    // 0x89e5e8b12d22ca55: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t824;
    *(uint8_t*)0xf8acd178af2d14d4 = t824;

    // 0x89e5e8b12d22ca57: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t825;
    *(uint8_t*)0xf8acd178af2d14d4 = t825;

    // 0x89e5e8b12d22ca59: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t826;
    *(uint8_t*)0xf8acd178af2d14d4 = t826;

    // 0x89e5e8b12d22ca5b: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t827;
    *(uint8_t*)0xf8acd178af2d14d4 = t827;

    // 0x89e5e8b12d22ca5d: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t828;
    *(uint8_t*)0xf8acd178af2d14d4 = t828;

    // 0x89e5e8b12d22ca5f: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t829;
    *(uint8_t*)0xf8acd178af2d14d4 = t829;

    // 0x89e5e8b12d22ca61: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t830;
    *(uint8_t*)0xf8acd178af2d14d4 = t830;

    // 0x89e5e8b12d22ca63: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t831;
    *(uint8_t*)0xf8acd178af2d14d4 = t831;

    // 0x89e5e8b12d22ca65: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t832;
    *(uint8_t*)0xf8acd178af2d14d4 = t832;

    // 0x89e5e8b12d22ca67: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t833;
    *(uint8_t*)0xf8acd178af2d14d4 = t833;

    // 0x89e5e8b12d22ca69: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t834;
    *(uint8_t*)0xf8acd178af2d14d4 = t834;

    // 0x89e5e8b12d22ca6b: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t835;
    *(uint8_t*)0xf8acd178af2d14d4 = t835;

    // 0x89e5e8b12d22ca6d: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t836;
    *(uint8_t*)0xf8acd178af2d14d4 = t836;

    // 0x89e5e8b12d22ca6f: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t837;
    *(uint8_t*)0xf8acd178af2d14d4 = t837;

    // 0x89e5e8b12d22ca71: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t838;
    *(uint8_t*)0xf8acd178af2d14d4 = t838;

    // 0x89e5e8b12d22ca73: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t839;
    *(uint8_t*)0xf8acd178af2d14d4 = t839;

    // 0x89e5e8b12d22ca75: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t840;
    *(uint8_t*)0xf8acd178af2d14d4 = t840;

    // 0x89e5e8b12d22ca77: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t841;
    *(uint8_t*)0xf8acd178af2d14d4 = t841;

    // 0x89e5e8b12d22ca79: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t842;
    *(uint8_t*)0xf8acd178af2d14d4 = t842;

    // 0x89e5e8b12d22ca7b: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t843;
    *(uint8_t*)0xf8acd178af2d14d4 = t843;

    // 0x89e5e8b12d22ca7d: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t844;
    *(uint8_t*)0xf8acd178af2d14d4 = t844;

    // 0x89e5e8b12d22ca7f: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t845;
    *(uint8_t*)0xf8acd178af2d14d4 = t845;

    // 0x89e5e8b12d22ca81: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t846;
    *(uint8_t*)0xf8acd178af2d14d4 = t846;

    // 0x89e5e8b12d22ca83: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t847;
    *(uint8_t*)0xf8acd178af2d14d4 = t847;

    // 0x89e5e8b12d22ca85: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t848;
    *(uint8_t*)0xf8acd178af2d14d4 = t848;

    // 0x89e5e8b12d22ca87: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t849;
    *(uint8_t*)0xf8acd178af2d14d4 = t849;

    // 0x89e5e8b12d22ca89: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t850;
    *(uint8_t*)0xf8acd178af2d14d4 = t850;

    // 0x89e5e8b12d22ca8b: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t851;
    *(uint8_t*)0xf8acd178af2d14d4 = t851;

    // 0x89e5e8b12d22ca8d: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t852;
    *(uint8_t*)0xf8acd178af2d14d4 = t852;

    // 0x89e5e8b12d22ca8f: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t853;
    *(uint8_t*)0xf8acd178af2d14d4 = t853;

    // 0x89e5e8b12d22ca91: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t854;
    *(uint8_t*)0xf8acd178af2d14d4 = t854;

    // 0x89e5e8b12d22ca93: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t855;
    *(uint8_t*)0xf8acd178af2d14d4 = t855;

    // 0x89e5e8b12d22ca95: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t856;
    *(uint8_t*)0xf8acd178af2d14d4 = t856;

    // 0x89e5e8b12d22ca97: add byte ptr [rax], al
    *(uint8_t*)0xf8acd178af2d14d4 = t857;
    *(uint8_t*)0xf8acd178af2d14d4 = t857;
```
